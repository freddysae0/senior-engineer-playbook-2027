# 06 · Webhooks y pagos

Los webhooks son la forma en que otro sistema te avisa de que algo pasó: un pago confirmado, una suscripción cancelada, un envío entregado. Parecen un endpoint más, pero llegan duplicados, desordenados, con retraso o falsificados si no los verificas. El flujo de pago con Stripe es la pregunta de ejemplo perfecta porque lo junta todo.

---

### Recibir un webhook correctamente `Mid`

**Qué es.** Un webhook es una petición HTTP (normalmente `POST` con JSON) que un proveedor envía a una URL tuya cuando ocurre un evento. Recibirlo bien significa: verificar que viene de quien dice, responder rápido con 2xx y procesar después.

**Por qué importa.** La URL es pública: cualquiera puede mandarte un `POST` diciendo "pago completado". Por eso el proveedor firma cada envío con un secreto compartido (HMAC sobre el cuerpo y una marca de tiempo; en Stripe, la cabecera `Stripe-Signature`). Tres detalles que la IA suele fallar:
1. La firma se calcula sobre el **cuerpo crudo**: si tu framework ya lo parseó a JSON y lo vuelves a serializar, la verificación falla. Hay que leer el *raw body* en esa ruta.
2. La comparación de firmas debe ser en tiempo constante, y hay que rechazar marcas de tiempo antiguas (las librerías de Stripe usan 5 minutos de tolerancia) para evitar *replay attacks*.
3. Hay que responder 2xx **antes** de hacer trabajo pesado: si tardas, el proveedor da el envío por fallido y lo reintenta. Lo habitual es guardar el evento o encolarlo y contestar.

**Cómo reconocerlo en el código.**

```ts
app.post('/webhooks/stripe', express.raw({ type: 'application/json' }), async (req, res) => {
  let event;
  try {
    event = stripe.webhooks.constructEvent(req.body, req.header('stripe-signature'), WHSEC);
  } catch {
    return res.sendStatus(400);               // firma inválida: ni se procesa
  }
  await inbox.saveIfNew(event.id, event);     // idempotente por event.id
  await queue.add('stripe-event', { id: event.id });
  res.sendStatus(200);                        // contestar rápido; el worker hace el resto
});
```

**Lo que te preguntan.**
- *"¿Cómo sabes que un webhook viene realmente de Stripe?"* Verificando la firma HMAC de la cabecera con el secreto del endpoint, sobre el cuerpo crudo, y comprobando que la marca de tiempo es reciente.
- *"Tu handler tarda 40 segundos y Stripe dice que fallan los envíos. ¿Qué cambias?"* Responder 200 tras guardar el evento y pasar el procesamiento a una cola.

**Dónde estudiarlo.**
- [Stripe: Receive Stripe events in your webhook endpoint](https://docs.stripe.com/webhooks): guía oficial completa: firma, reintentos, orden, duplicados y buenas prácticas. Es la referencia del tema.
- [Standard Webhooks](https://www.standardwebhooks.com/): especificación abierta (impulsada por varias empresas del sector) de cómo firmar y enviar webhooks de forma consistente.

---

### Duplicados, reintentos y orden `Mid`

**Qué es.** Los proveedores entregan *al menos una vez* (*at-least-once*): si no reciben un 2xx, reintentan. Stripe, en modo real, reintenta durante un máximo de tres días con *backoff* exponencial. Y no garantiza el orden: puedes recibir `invoice.paid` antes que `customer.subscription.created`.

**Por qué importa.** Tu procesamiento tiene que ser **idempotente**: recibir el mismo evento dos veces no puede enviar dos emails ni sumar dos veces el saldo. Se consigue guardando los ids de evento ya procesados (con una restricción `UNIQUE`) y haciendo las operaciones de forma que repetirlas no cambie el resultado. Para el orden: no te fíes de la secuencia de llegada ni de la marca de tiempo; cuando el evento llega, consulta el estado actual del objeto en la API del proveedor o guarda transiciones de estado que no puedan ir hacia atrás.

**Cómo reconocerlo en el código.** Una tabla `processed_events(event_id PRIMARY KEY, ...)` o un `INSERT ... ON CONFLICT DO NOTHING` antes de procesar; manejadores que llaman a `retrieve` del objeto en vez de confiar ciegamente en el *payload*; máquinas de estado en el modelo (`pending → paid → refunded`).

**Lo que te preguntan.**
- *"Un cliente recibió dos emails de 'pago confirmado'. ¿Qué pasó?"* El webhook se entregó dos veces (un reintento tras un *timeout*, por ejemplo) y el procesamiento no era idempotente. Arreglo: deduplicar por id de evento dentro de la misma transacción que el efecto.
- *"¿Qué haces si llega 'pago reembolsado' antes que 'pago completado'?"* Diseñar transiciones que no retrocedan (un pedido reembolsado no vuelve a "pagado") o consultar el estado real al proveedor al procesar.

**Dónde estudiarlo.**
- [Stripe: Receive Stripe events in your webhook endpoint](https://docs.stripe.com/webhooks): las secciones de reintentos automáticos, orden de eventos y eventos duplicados.
- [AWS Builders' Library: Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/): cómo diseña Amazon la idempotencia para que los reintentos sean seguros.

---

### Flujo de pago con Stripe `Mid`

**Qué es.** El patrón moderno con **PaymentIntents**: el backend crea un `PaymentIntent` con el importe (nunca lo decide el cliente), el front confirma el pago con los componentes de Stripe usando el `client_secret` (el número de tarjeta va del navegador a Stripe, no a tu servidor), Stripe gestiona la autenticación del banco (3D Secure) si hace falta, y el resultado definitivo te llega por webhook (`payment_intent.succeeded` o `payment_intent.payment_failed`). Si usas Stripe Checkout (página alojada), el evento clave es `checkout.session.completed`.

**Por qué importa.** El error clásico es dar el pedido por pagado cuando el navegador vuelve a tu página de "gracias": el usuario puede cerrar la pestaña antes, o falsear la redirección. **La fuente de verdad es el webhook** (o una consulta al servidor de Stripe), no el cliente. Otros detalles de criterio: crear el `PaymentIntent` con *idempotency key* para no duplicarlo si el cliente reintenta, guardar su id junto al pedido, y tratar los estados intermedios (`processing`, `requires_action`), porque algunos métodos de pago tardan días en confirmar.

```text
1. Front  → Backend : "quiero pagar el carrito 77"
2. Backend→ Stripe  : crea PaymentIntent(importe calculado en servidor, metadata.order=77)
3. Backend→ Front   : client_secret
4. Front  → Stripe  : confirma con Elements (+ 3D Secure si el banco lo pide)
5. Stripe → Backend : webhook payment_intent.succeeded  ← aquí se marca "pagado"
6. Backend          : pedido pagado, email, stock (de forma idempotente)
```

**Cómo reconocerlo en el código.** `stripe.paymentIntents.create({ amount, currency, metadata })` en el backend; `stripe.confirmPayment()` en el front; un manejador de webhooks con un `switch (event.type)`. Señal de alarma: el importe llega en el cuerpo de la petición del cliente, o el pedido se marca pagado en la ruta de redirección.

**Lo que te preguntan.**
- *"Explícame el flujo de pago de una tienda con Stripe."* Los seis pasos de arriba, insistiendo en importe calculado en servidor, `client_secret`, 3D Secure y webhook como confirmación.
- *"El usuario paga, cierra el navegador antes de volver a tu web. ¿Se queda el pedido sin marcar?"* No, si confirmas por webhook: Stripe te avisa igual, aunque el navegador no vuelva.

**Dónde estudiarlo.**
- [Stripe: The Payment Intents API](https://docs.stripe.com/payments/payment-intents): cómo funciona el objeto central de los pagos.
- [Stripe: How PaymentIntents work](https://docs.stripe.com/payments/paymentintents/lifecycle): los estados del ciclo de vida, de `requires_payment_method` a `succeeded`.
- [Stripe: Idempotent requests](https://docs.stripe.com/api/idempotent_requests): cómo usar la cabecera `Idempotency-Key` al crear objetos.

---

### Enviar webhooks tú `Senior`

**Qué es.** El lado contrario: tu plataforma avisa a sistemas de tus clientes. Implica firmar cada envío, reintentar con *backoff*, permitir reenviar eventos, desactivar endpoints que fallan siempre y documentar el formato.

**Por qué importa.** Es un sistema distribuido en pequeño. Decisiones: si envías el objeto completo o un evento "ligero" con el id para que el receptor consulte el estado actual (Stripe recomienda ya los eventos ligeros, *thin events*, para integraciones nuevas, en parte por los problemas de orden y datos obsoletos); cómo protegerte de SSRF (un cliente registra `http://169.254.169.254/...` como URL y tu servidor hace la petición desde dentro de tu red); y cómo garantizar que un evento se envía si y solo si la transacción que lo originó se confirmó (patrón *outbox*, ver [07-trabajo-asincrono.md](07-trabajo-asincrono.md)).

**Cómo reconocerlo en el código.** Una tabla de entregas (`webhook_deliveries` con estado, intentos y próxima fecha), un worker que las procesa, un secreto por endpoint, validación de URLs de destino contra rangos internos.

**Lo que te preguntan.**
- *"Diseña un sistema de webhooks para tu API."* Registro de endpoints con secreto, eventos en una *outbox*, worker con reintentos y *backoff* con *jitter*, firma HMAC con marca de tiempo, panel de entregas con reenvío manual, desactivación automática tras fallos continuados y protección SSRF.

**Dónde estudiarlo.**
- [Standard Webhooks](https://www.standardwebhooks.com/): especificación y librerías para firmar y verificar de forma estándar; útil como plantilla de diseño.
- [Stripe: How events work](https://docs.stripe.com/events/how-events-work): destinos de eventos y diferencia entre eventos completos (*snapshot*) y ligeros (*thin*), con cuándo usar cada uno.
