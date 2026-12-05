# 11 · Robustez: validación, errores, logs y límites

Un backend no se rompe con el caso feliz: se rompe con el JSON inesperado, la dependencia que no responde, el cliente que reintenta en bucle o el error que nadie registró. Este archivo reúne las defensas que tienes que exigir en cualquier código, lo haya escrito una persona o un agente.

---

### Validación en el borde `Junior`

**Qué es.** Todo dato que entra desde fuera (cuerpo, *query*, cabeceras, mensajes de WebSocket, webhooks, colas, ficheros) se valida contra un esquema **en tiempo de ejecución** antes de llegar a la lógica. En TypeScript, con Zod, Valibot o ArkType; en Python, con Pydantic; en Java, con Bean Validation; en Go, con *structs* y validadores.

**Por qué importa.** Los tipos de TypeScript desaparecen al compilar: `JSON.parse(raw) as Order` no comprueba nada, solo le dice al compilador "confía en mí". Si llega otra cosa, el código sigue con datos imposibles. Un clásico de JavaScript: comprobar que una clave es válida con `if (key in HANDLERS)` acepta también `"constructor"` o `"toString"`, porque `in` mira la cadena de prototipos, y el código sigue adelante con un objeto que no es el que esperaba. Con `Object.hasOwn` o, mejor, un esquema con una lista cerrada de valores, ese dato ni siquiera llega a la lógica. Validar en el borde también protege de la asignación masiva (*mass assignment*: el cliente manda `isAdmin: true` y el ORM lo guarda).

**Cómo reconocerlo en el código.**

```ts
const CreateOrder = z.object({
  productId: z.string().uuid(),
  quantity: z.number().int().min(1).max(100),
});
type CreateOrder = z.infer<typeof CreateOrder>;   // el tipo sale del esquema

app.post('/orders', async (c) => {
  const parsed = CreateOrder.safeParse(await c.req.json());
  if (!parsed.success) return c.json(toProblem(parsed.error), 400);
  return c.json(await orders.create(c.get('user'), parsed.data), 201);
});
```

Señales de alarma: `as` sobre datos de red, `req.body` pasado tal cual al ORM, validaciones solo en el front.

**Lo que te preguntan.**
- *"Si uso TypeScript, ¿por qué tengo que validar?"* Porque TypeScript solo existe en compilación. En ejecución puede llegar cualquier JSON. El esquema da a la vez el tipo estático (`z.infer`) y la comprobación real.
- *"¿Dónde validas: front, controlador o base de datos?"* En el front, para la experiencia de usuario; en el borde del servidor, para la seguridad (obligatorio); en la base de datos, con restricciones (`NOT NULL`, `UNIQUE`, `CHECK`), como última red.

**Dónde estudiarlo.**
- [Zod](https://zod.dev/): documentación de la librería de validación más usada en TypeScript (versión 4 desde 2025).
- [Valibot](https://valibot.dev/): alternativa modular y muy ligera, útil en el borde y en el navegador.
- [Pydantic](https://docs.pydantic.dev/latest/): el estándar en Python; es lo que usa FastAPI.
- [Standard Schema](https://standardschema.dev/): interfaz común que implementan Zod, Valibot, ArkType y otros, para que los frameworks acepten cualquiera.
- [OWASP: Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) y [Mass Assignment Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html): qué validar y por qué listas blancas.

---

### Manejo de errores `Mid`

**Qué es.** Distinguir dos clases de error. **Esperados** (de dominio): "no hay stock", "pedido ya enviado"; tienen un código estable y se devuelven al cliente con un 4xx. **Inesperados** (bugs, caídas): se registran con todo el contexto y al cliente se le devuelve un 500 genérico sin detalles internos. Se centraliza en un manejador de errores, no en un `try/catch` por ruta.

**Por qué importa.** Si todo es un 500, las alertas no distinguen un bug de un usuario que se equivocó. Si los errores internos llegan al cliente, filtras información. Y hay un detalle que se ve mucho en revisiones: un error que salta **después** de haber mutado el estado lo deja a medias. Por eso se valida y se calcula todo antes de modificar nada, o se usa una transacción. En Node, además, una excepción no capturada dentro de un `setTimeout` o un *callback* fuera del flujo de la petición tumba el proceso entero.

**Cómo reconocerlo en el código.** Una clase base (`DomainError`, `AppError`) con `code` y `status`; un manejador global que hace `instanceof` y traduce a *problem details* (ver [03-diseno-de-apis.md](03-diseno-de-apis.md)); `process.on('unhandledRejection')` registrando y saliendo de forma controlada. Señal de alarma: `catch (e) {}` vacío, o `res.status(500).json(e)`.

**Lo que te preguntan.**
- *"¿Por qué crear una clase de error propia en vez de lanzar `Error`?"* Para que el manejador central distinga lo esperado (se manda al cliente con un código estable que el front puede traducir) de lo inesperado (se registra y se responde genérico).
- *"Un usuario reporta que vio un error de servidor y desde entonces un dato de su cuenta sale corrupto. ¿Qué haces, paso a paso?"* Acotar (qué usuario, cuándo), mirar el estado real y los logs de esa hora, formular una hipótesis desde los datos, **reproducirla con un test** antes de tocar nada, arreglar, dejar el test de regresión, desplegar y verificar. Puntos extra: preguntarte si fue malicioso y buscar el mismo patrón en otras partes del código.

**Dónde estudiarlo.**
- [OWASP: Error Handling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html): manejo centralizado y qué no revelar.

---

### Logs estructurados y observabilidad `Mid`

**Qué es.** Un **log estructurado** es un evento en JSON con campos (`level`, `msg`, `requestId`, `userId`, `durationMs`) en vez de una frase libre. Junto a las **métricas** (números agregados: latencia, errores por segundo) y las **trazas** (el recorrido de una petición entre servicios), forman la observabilidad. OpenTelemetry es el estándar abierto para instrumentar las tres.

**Por qué importa.** Con texto libre no puedes buscar "todos los errores del usuario 812 en la última hora" ni cruzar logs de varios servicios. Con un `requestId` (o *trace id*) propagado en cada log y en las llamadas salientes, reconstruyes una petición entera. Las reglas: niveles con criterio (`error` es algo que alguien debe mirar), nunca datos sensibles (contraseñas, tokens, tarjetas, datos personales innecesarios), logs a la salida estándar y que la plataforma los recoja, y alertas sobre métricas, no sobre leer logs.

**Cómo reconocerlo en el código.** Librerías como Pino (Node) o structlog (Python), un middleware que genera el id de petición, `logger.info({ orderId, durationMs }, 'order created')`, SDK de OpenTelemetry al arrancar. Señal de alarma: `console.log(req.body)` (puede contener contraseñas) o `console.log('error')` sin contexto.

**Lo que te preguntan.**
- *"¿Qué pondrías en un log de una petición?"* Id de petición, método, ruta, código, duración, id de usuario (no su email), y en errores la traza. Nada sensible.
- *"¿Diferencia entre logs, métricas y trazas?"* Logs: eventos individuales con detalle. Métricas: agregados baratos para alertar y ver tendencias. Trazas: el camino de una petición entre componentes, para encontrar dónde se va el tiempo.

**Dónde estudiarlo.**
- [OpenTelemetry: What is OpenTelemetry?](https://opentelemetry.io/docs/what-is-opentelemetry/): el estándar de observabilidad y sus señales.
- [The Twelve-Factor App: Logs](https://12factor.net/logs): logs como flujo de eventos a la salida estándar.
- [OWASP: Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html): qué registrar y qué no, desde la seguridad.
- [Pino](https://pino.js.org/): el *logger* estructurado más usado en Node; su documentación muestra el formato típico.

---

### Timeouts `Mid`

**Qué es.** Un límite de tiempo para cada operación que sale de tu proceso: llamadas HTTP a terceros, consultas a la base de datos, adquirir una conexión del *pool*, operaciones de Redis. También en la entrada: el proxy y el servidor cortan peticiones que tardan demasiado.

**Por qué importa.** Muchas librerías no tienen *timeout* por defecto (o es de minutos). Si un proveedor externo se queda colgado, tus peticiones esperan, se agotan las conexiones y los hilos, y tu servicio cae aunque el fallo no fuera tuyo: es un **fallo en cascada**. Los *timeouts* tienen que ser coherentes de fuera hacia dentro: si el proxy corta a 30 s, no tiene sentido que la app espere 60 s a una dependencia. El paso siguiente es el *circuit breaker*: tras muchos fallos seguidos, dejar de llamar un tiempo y fallar rápido.

**Cómo reconocerlo en el código.** `fetch(url, { signal: AbortSignal.timeout(3000) })`, `timeout=` en `httpx`/`requests`, `statement_timeout` en Postgres, `context.WithTimeout` en Go. Señal de alarma: llamadas a terceros sin ningún límite.

**Lo que te preguntan.**
- *"Un proveedor de envíos tarda 2 minutos en responder y se cae toda nuestra web. ¿Por qué y cómo lo evitas?"* Las peticiones bloqueadas agotan conexiones y recursos. *Timeouts* cortos, *circuit breaker*, mover la llamada a una cola si no hace falta en la respuesta y degradar (mostrar "calculando envío").

**Dónde estudiarlo.**
- [AWS Builders' Library: Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/): cómo elegir *timeouts* y por qué van juntos con los reintentos.
- [Google SRE Book: Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/): cómo se propagan los fallos y cómo se cortan (gratis online).

---

### Reintentos e idempotency keys `Senior`

**Qué es.** Reintentar una operación fallida es necesario (las redes fallan), pero solo es seguro si la operación es idempotente. Para operaciones que no lo son por naturaleza (crear un pago, un pedido), el cliente genera una **idempotency key** única (un UUID) y la manda en la cabecera `Idempotency-Key`; el servidor guarda la clave con el resultado y, si recibe la misma clave otra vez, devuelve el resultado guardado en vez de repetir la operación.

**Por qué importa.** Sin ella, un *timeout* en el cliente es ambiguo: ¿se cobró o no? Si reintenta, puede cobrar dos veces; si no, puede quedarse sin cobrar. La implementación tiene detalles: guardar la clave de forma atómica con una restricción `UNIQUE` (dos reintentos simultáneos no pueden pasar los dos), asociarla a los parámetros (misma clave con otro cuerpo es un error), caducarla (Stripe permite purgarlas pasadas 24 horas) y decidir qué hacer si la primera petición sigue en curso (responder 409 para que el cliente espere). Hay un borrador del IETF que estandariza la cabecera, aún no es RFC a finales de 2026. Reglas de los reintentos: solo errores transitorios, con *backoff* y *jitter*, con un máximo, y reintentar en una sola capa (si reintentan el cliente, el *gateway* y el servicio, 3 × 3 × 3 = 27 intentos).

**Cómo reconocerlo en el código.** Una tabla `idempotency_keys(key PRIMARY KEY, request_hash, response, status, created_at)`; un middleware que la consulta en rutas `POST` críticas; clientes que generan la clave **una vez** por operación lógica y la reutilizan en cada reintento.

**Lo que te preguntan.**
- *"El cliente hace un pago, la respuesta se pierde por la red y reintenta. ¿Cómo evitas el doble cobro?"* *Idempotency key* generada por el cliente, guardada atómicamente en el servidor junto al resultado; el reintento devuelve el mismo resultado.
- *"¿Por qué reintentar en varias capas es peligroso?"* Porque los intentos se multiplican y, cuando el servicio de abajo ya está sufriendo, lo terminas de hundir.

**Dónde estudiarlo.**
- [Stripe: Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency): por qué Stripe introdujo las claves y cómo razonar sobre fallos de red.
- [Brandur Leach: Implementing Stripe-like Idempotency Keys in Postgres](https://brandur.org/idempotency-keys): implementación detallada con Postgres, de un ex ingeniero de Stripe.
- [IETF: The Idempotency-Key HTTP Header Field (borrador)](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/): el estado actual de la estandarización.

---

### Rate limiting `Mid`

**Qué es.** Limitar cuántas peticiones puede hacer un cliente (por IP, usuario, clave de API u organización) en un periodo. Algoritmos: **ventana fija** (100 por minuto natural; simple, con picos en el cambio de ventana), **ventana deslizante** (más justa), ***token bucket*** (se rellenan *tokens* a ritmo constante; permite ráfagas controladas) y ***leaky bucket*** (salida a ritmo constante). Al superar el límite se responde **429** con `Retry-After`.

**Por qué importa.** Protege de abusos (fuerza bruta en el login, *scraping*), de clientes con bugs que llaman en bucle, y reparte la capacidad de forma justa entre clientes. Con varias instancias, el contador tiene que ser compartido (Redis) o el límite real se multiplica por el número de instancias. Distinto pero relacionado: el *load shedding*, que rechaza trabajo cuando el servidor entero está saturado, sea quien sea el cliente.

**Cómo reconocerlo en el código.** Middlewares como `express-rate-limit` o `slowapi`, reglas en el *gateway*, la CDN o Nginx (`limit_req`), claves en Redis tipo `rl:user:42:202612061530` con `INCR` y caducidad, cabeceras `RateLimit-*` en las respuestas.

**Lo que te preguntan.**
- *"Diseña un rate limiter para una API pública."* Clave por API key, *token bucket* en Redis con operación atómica (un *script* Lua), 429 + `Retry-After`, límites por plan, y qué hacer si Redis falla (normalmente dejar pasar y alertar).
- *"¿Por qué el rate limit por IP no basta?"* Muchos usuarios legítimos comparten IP (NAT, oficinas, redes móviles) y un atacante puede rotar IPs. Se combina con límites por usuario o cuenta.

**Dónde estudiarlo.**
- [Stripe: Scaling your API with rate limiters](https://stripe.com/blog/rate-limiters): los cuatro tipos de limitadores que usa Stripe y por qué.
- [Cloudflare Learning: What is rate limiting?](https://www.cloudflare.com/learning/bots/what-is-rate-limiting/): introducción breve.
- [IETF: RateLimit header fields for HTTP (borrador)](https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/): la propuesta de cabeceras estándar para comunicar el límite.

---

### Testear un backend sin tests frágiles `Mid`

**Qué es.** Un test determinista da siempre el mismo resultado. En backend, lo que rompe el determinismo es el azar (barajar, ids aleatorios), el reloj, la red y el orden de ejecución. La técnica es la **inyección de dependencias**: la función recibe el generador aleatorio, el reloj o el cliente HTTP como parámetro, y en los tests le pasas uno controlado.

**Por qué importa.** Con agentes generando código y tests, un test que falla una vez de cada veinte destruye la confianza en toda la batería. La pirámide de tests sigue valiendo: muchos unitarios rápidos sobre la lógica pura, integración contra una base de datos real (en contenedor, no un mock que miente), y pocos *end-to-end*. Para lógica con muchas combinaciones, generar miles de casos aleatorios con semilla fija (*property-based testing* o *fuzzing*) y comprobar invariantes ("la partida siempre termina en un estado coherente").

**Cómo reconocerlo en el código.** Constructores con `rng = Math.random` o `clock = Date.now` como parámetro por defecto; `vi.useFakeTimers()`/`freezegun`; Testcontainers levantando Postgres; tests de regresión con el nombre del bug que reproducen.

**Lo que te preguntan.**
- *"¿Cómo testearías una regla que depende de barajar cartas?"* Inyectando el generador aleatorio: en producción es `Math.random`, en el test uno con semilla o una secuencia fija.
- *"¿Mock de la base de datos o base de datos real en los tests?"* Real (en contenedor) para los tests de repositorio e integración: los mocks no detectan SQL incorrecto ni restricciones violadas. Mocks para dependencias externas lentas o de pago.

**Dónde estudiarlo.**
- [Martin Fowler: The Practical Test Pyramid](https://martinfowler.com/articles/practical-test-pyramid.html): qué tipo de test escribir para cada capa, con ejemplos.
- [Testcontainers](https://testcontainers.com/): bases de datos y servicios reales en contenedores desechables para tests de integración, en muchos lenguajes.
