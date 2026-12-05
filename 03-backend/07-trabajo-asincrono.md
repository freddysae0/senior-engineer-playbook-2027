# 07 · Trabajo asíncrono

No todo cabe en el ciclo petición-respuesta. Enviar un email, generar un PDF, procesar un vídeo o sincronizar con un tercero se hace "por detrás". Aquí la pregunta de fondo es siempre la misma: ¿qué pasa cuando algo falla a medias?

---

### Async/await y el event loop `Junior`

**Qué es.** En Node.js (y en Python con `asyncio`) un solo hilo ejecuta tu código y delega la E/S (red, disco, base de datos) al sistema. Mientras espera una respuesta, atiende otras peticiones. `async`/`await` es la sintaxis para escribir ese código asíncrono como si fuera secuencial; por debajo son promesas (o corrutinas).

**Por qué importa.** Es lo que permite a un proceso Node atender miles de conexiones. Su debilidad: una operación de CPU larga (parsear un JSON enorme, cifrar, un bucle pesado) bloquea el hilo y **todas** las peticiones esperan. Errores típicos en código generado: `await` dentro de un bucle cuando las llamadas son independientes (se podrían lanzar en paralelo con `Promise.all`), promesas sin `await` cuyos errores se pierden, y trabajo pesado en el hilo principal en vez de en un *worker*.

**Cómo reconocerlo en el código.**

```ts
// secuencial: 3 llamadas independientes, tiempo = suma
for (const id of ids) results.push(await fetchUser(id));

// en paralelo: tiempo ≈ la más lenta (vigila no saturar al servicio remoto)
const results = await Promise.all(ids.map(fetchUser));
```

**Lo que te preguntan.**
- *"¿Node es multihilo?"* Tu JavaScript corre en un hilo; la librería libuv usa un *pool* de hilos para algunas operaciones (disco, DNS, cripto) y el sistema operativo para la red. Para CPU intensiva existen los *worker threads* o procesos aparte.
- *"¿Qué pasa si haces un cálculo de 2 segundos dentro de una petición?"* Que durante esos 2 segundos el proceso no atiende a nadie más.

**Dónde estudiarlo.**
- [Node.js: The Node.js Event Loop](https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick): explicación oficial de las fases del *event loop*.
- [MDN: How to use promises](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Async_JS/Promises): promesas y `async`/`await` desde cero.
- [Python: asyncio](https://docs.python.org/3/library/asyncio.html): el equivalente en Python, documentación oficial.

---

### Tareas programadas (cron) `Junior`

**Qué es.** Trabajos que se ejecutan en horarios fijos: limpiar sesiones caducadas, mandar el resumen diario, generar facturas a fin de mes. La sintaxis cron (`0 3 * * *` = todos los días a las 3:00) es el estándar.

**Por qué importa.** Con una sola máquina es trivial. Con varias instancias, si cada una ejecuta el cron, el trabajo corre N veces (N facturas). Hay que garantizar que lo ejecuta una sola: un programador externo (cron del proveedor cloud, Kubernetes `CronJob`), un *lock* distribuido, o que el cron solo **encole** el trabajo y los *workers* lo procesen de forma idempotente. Otros detalles: zona horaria (UTC siempre en servidor), qué pasa si una ejecución tarda más que el intervalo y cómo te enteras si un cron deja de ejecutarse (monitorización de "latido").

**Cómo reconocerlo en el código.** `node-cron` o `setInterval` dentro del proceso web (peligroso al escalar), `CronJob` en manifiestos de Kubernetes, *schedulers* de BullMQ o Celery beat, `@Cron()` en NestJS.

**Lo que te preguntan.**
- *"Tenemos 3 réplicas y el email diario llega 3 veces. ¿Por qué y cómo lo arreglas?"* El cron corre en cada réplica. Sacarlo a un programador único o usar un *lock*, y hacer el envío idempotente (registrar que el resumen de ese día ya se envió).

**Dónde estudiarlo.**
- [crontab.guru](https://crontab.guru/): editor que traduce expresiones cron a lenguaje natural. Para leer y comprobar expresiones.

---

### Colas y workers `Mid`

**Qué es.** El proceso web publica un mensaje ("generar factura 991") en una cola y responde al usuario; uno o varios *workers* consumen la cola y hacen el trabajo. Herramientas: Redis con BullMQ (Node) o Celery/RQ (Python), RabbitMQ, Amazon SQS, Google Pub/Sub, y para flujos largos con muchos pasos, motores de *workflows* duraderos como Temporal.

**Por qué importa.** Desacopla la latencia del usuario del trabajo lento, absorbe picos (la cola crece y los *workers* van a su ritmo) y permite escalar *workers* aparte. A cambio, introduce entrega *at-least-once*: un *worker* puede morir tras hacer el trabajo pero antes de confirmarlo, y el mensaje se reprocesa. Por eso los *jobs* tienen que ser idempotentes. También hay que decidir qué pasa con el orden, la prioridad y la visibilidad (¿cómo ve el usuario que su exportación sigue en curso?).

**Cómo reconocerlo en el código.** `queue.add('send-email', payload)` en el controlador y un `Worker` o `@celery.task` en otro proceso; un `Procfile` o `docker-compose` con servicios `web` y `worker`. Señal de alarma: meter en el mensaje objetos enormes o datos sensibles en vez de un id.

**Lo que te preguntan.**
- *"El registro tarda 4 segundos porque manda un email. ¿Qué haces?"* Encolar el envío y responder ya. Si el email falla, se reintenta en el *worker* sin afectar al registro.
- *"¿Qué pasa si el worker se cae a mitad de un job?"* El mensaje no se confirmó, así que vuelve a la cola tras el *timeout* de visibilidad y otro *worker* lo repite. El *job* tiene que tolerar ejecutarse dos veces.

**Dónde estudiarlo.**
- [RabbitMQ Tutorials](https://www.rabbitmq.com/tutorials): tutoriales oficiales cortos de colas de trabajo, *pub/sub* y enrutado; los conceptos sirven para cualquier sistema de colas.
- [BullMQ](https://docs.bullmq.io/): documentación de la librería de colas más usada en Node, con secciones claras de reintentos y concurrencia.
- [Celery](https://docs.celeryq.dev/): el equivalente en Python.

---

### Reintentos con backoff y dead letter queues `Mid`

**Qué es.** Un *job* que falla se reintenta, pero no inmediatamente ni para siempre. **Backoff exponencial**: esperar 1 s, 2 s, 4 s, 8 s... **Jitter**: añadir aleatoriedad a esas esperas para que miles de clientes no reintenten a la vez. **Dead letter queue (DLQ)**: cola a la que van los mensajes que agotan los reintentos, para revisarlos a mano.

**Por qué importa.** Reintentar sin espera contra un servicio caído lo mantiene caído (te conviertes en tu propio ataque). Sin DLQ, un mensaje imposible de procesar (*poison message*) bloquea la cola o se pierde en silencio. Distingue errores transitorios (*timeout*, 503: reintentar) de permanentes (400, datos inválidos: no reintentar, a la DLQ). Y vigila la DLQ con una alerta: si nadie la mira, es un cementerio.

**Cómo reconocerlo en el código.** Opciones `attempts: 5, backoff: { type: 'exponential', delay: 1000 }` en BullMQ, `maxReceiveCount` y *redrive policy* en SQS, `autoretry_for` y `retry_backoff` en Celery.

**Lo que te preguntan.**
- *"¿Por qué jitter?"* Porque si muchos clientes fallan a la vez y reintentan con la misma secuencia exacta, vuelven a llegar a la vez y provocan otro pico. La aleatoriedad reparte la carga.
- *"¿Qué haces con los mensajes de la DLQ?"* Alertar, investigar la causa, arreglar y reinyectarlos (*redrive*) cuando el bug esté corregido.

**Dónde estudiarlo.**
- [AWS Builders' Library: Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/): el artículo de referencia sobre reintentos en sistemas reales.
- [AWS Architecture Blog: Exponential Backoff And Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/): compara estrategias de *jitter* con simulaciones.
- [Amazon SQS: dead-letter queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html): cómo funciona una DLQ y cuándo usarla.

---

### Pub/sub y streams de eventos `Mid`

**Qué es.** En una **cola de trabajo**, cada mensaje lo procesa un solo consumidor. En **pub/sub**, un evento ("pedido creado") lo reciben todos los suscriptores interesados (facturación, emails, analítica), cada uno por su lado. Los **streams** (Kafka, Redis Streams, Kinesis) guardan los eventos en un log ordenado y persistente que cada consumidor lee a su ritmo y puede releer.

**Por qué importa.** Pub/sub desacopla: el servicio de pedidos no sabe quién escucha, y añadir un consumidor no requiere tocarlo. El precio: el flujo deja de ser visible en el código (¿quién reacciona a este evento?), la consistencia pasa a ser eventual y depurar exige trazas entre servicios. Redis Pub/Sub simple es "dispara y olvida": si un suscriptor no está conectado, pierde el mensaje; si necesitas durabilidad, usa streams o un *broker* con persistencia.

**Cómo reconocerlo en el código.** `publish('order.created', ...)`, *topics* y *consumer groups* en Kafka, `XADD`/`XREADGROUP` en Redis, *event emitters* en el propio proceso (pub/sub local, que no sobrevive a un reinicio).

**Lo que te preguntan.**
- *"¿Cola o pub/sub?"* Cola cuando hay un trabajo que debe hacerse una vez. Pub/sub cuando un hecho interesa a varios consumidores independientes.
- *"¿Qué garantiza Kafka respecto al orden?"* Orden dentro de una partición, no entre particiones. Si necesitas orden por cliente, usas el id del cliente como clave de partición.

**Dónde estudiarlo.**
- [Apache Kafka: Introduction](https://kafka.apache.org/intro): conceptos oficiales de *topics*, particiones y consumidores.
- [Redis: Streams](https://redis.io/docs/latest/develop/data-types/streams/): cómo funcionan los streams y los grupos de consumidores en Redis.
- [Enterprise Integration Patterns](https://www.enterpriseintegrationpatterns.com/): el catálogo clásico de patrones de mensajería (Hohpe y Woolf).

---

### Patrón outbox `Senior`

**Qué es.** Para guardar algo en la base de datos **y** publicar un evento sin que uno ocurra sin el otro, escribes el evento en una tabla `outbox` dentro de la **misma transacción** que el cambio de negocio. Un proceso aparte lee la `outbox` y publica en el *broker*, marcando lo enviado. Variante: leer el log de la base de datos con *change data capture* (Debezium).

**Por qué importa.** El problema de la "doble escritura": si haces `INSERT` y luego `publish`, puede caerse el proceso entre ambos (pedido sin evento) o fallar el commit tras publicar (evento de un pedido que no existe). No hay transacción distribuida barata entre Postgres y Kafka; la *outbox* convierte el problema en uno local. La publicación sigue siendo *at-least-once*, así que los consumidores deduplican (a veces con una tabla *inbox*).

**Cómo reconocerlo en el código.**

```sql
BEGIN;
  INSERT INTO orders (id, user_id, total) VALUES ($1, $2, $3);
  INSERT INTO outbox (id, topic, payload) VALUES (gen_random_uuid(), 'order.created', $4);
COMMIT;
-- otro proceso: SELECT ... FROM outbox WHERE sent_at IS NULL
--   ORDER BY created_at LIMIT 100 FOR UPDATE SKIP LOCKED; publica; marca sent_at
```

**Lo que te preguntan.**
- *"Guardas el pedido y publicas 'pedido creado' en la cola. A veces los consumidores reciben eventos de pedidos que no existen. ¿Por qué?"* Doble escritura sin atomicidad: se publicó y luego falló el commit (o al revés). Solución: *outbox* transaccional.

**Dónde estudiarlo.**
- [microservices.io: Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html): descripción del patrón por Chris Richardson.
- [AWS Prescriptive Guidance: Transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html): el mismo patrón con un ejemplo de implementación y sus trade-offs.
