# 06 · System design

Un agente de IA te escribe en minutos el servicio, el consumidor de la cola y la configuración del balanceador. Lo que no decide bien por ti es si hacía falta la cola, qué pasa cuando el mensaje llega dos veces, por qué nodo tienen que pasar todos los jugadores de una partida o cuánto cuesta añadir un nueve de disponibilidad. Este capítulo cubre esa parte: el framework de la entrevista de system design, los bloques con los que se construye casi cualquier sistema, los datos distribuidos (replicación, particionado, consistencia, consenso), la fiabilidad (SLOs, reintentos, idempotencia, rate limiting), los sistemas con estado en tiempo real, diez problemas clásicos resueltos en resumen y lo básico de diseñar con LLMs. El hilo conductor es siempre el mismo: cada pieza se justifica por un requisito y cada decisión se defiende diciendo qué sacrifica.

Complementa a [03 · Backend](../03-backend/) (HTTP, APIs, caché y trabajo asíncrono desde el punto de vista de un servicio), [04 · Arquitectura](../04-arquitectura/) (estilos y patrones), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md) (SRE y observabilidad en el día a día) y [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/) (cómo es el proceso completo).

## Índice

| Archivo | Temas |
|---|---|
| [01-framework-de-la-entrevista.md](01-framework-de-la-entrevista.md) | Requisitos funcionales y no funcionales, estimaciones back-of-the-envelope con números de referencia, entidades / API / modelo de datos, diseño de alto nivel, deep dives y trade-offs, qué distingue una respuesta senior/staff |
| [02-bloques-de-construccion.md](02-bloques-de-construccion.md) | Escalado vertical y horizontal, balanceadores L4 vs L7 y algoritmos, reverse proxy y API gateway, caché en capas, CDN, colas y streams (Kafka, SQS, RabbitMQ; at-least-once vs exactly-once), object storage, búsqueda (Elasticsearch / OpenSearch), tipos de bases de datos |
| [03-datos-distribuidos.md](03-datos-distribuidos.md) | Replicación (líder-seguidor, multi-líder, sin líder), sharding, consistent hashing, hot keys, CAP y PACELC, modelos de consistencia, quórum, consenso (Raft), 2PC vs sagas |
| [04-fiabilidad.md](04-fiabilidad.md) | SLA / SLO / SLI y los nueves, redundancia y failover, timeouts / retries / backoff / jitter, circuit breaker, bulkhead, back-pressure y load shedding, thundering herd, idempotencia, rate limiting (token bucket, leaky bucket, sliding window), degradación elegante |
| [05-sistemas-con-estado-en-tiempo-real.md](05-sistemas-con-estado-en-tiempo-real.md) | WebSockets a escala, afinidad y sharding por sala o entidad, timers distribuidos, reconexión masiva, actores con estado (Durable Objects, Orleans), caso práctico: juego por turnos de 10.000 a 1.000.000 de usuarios |
| [06-problemas-clasicos.md](06-problemas-clasicos.md) | Acortador de URLs, rate limiter, chat, news feed, notificaciones, Uber / proximidad, almacenamiento tipo Dropbox, top-K / contador distribuido, web crawler, sistema de pagos |
| [07-disenar-sistemas-con-llms.md](07-disenar-sistemas-con-llms.md) | RAG, colas para inferencia, caché semántica y prompt caching, costes y límites |
| [08-recursos.md](08-recursos.md) | Libros (DDIA 2.ª ed., Alex Xu), guías y cursos, blogs de ingeniería, papers clásicos |

## Si solo tienes una semana

1. **Día 1: el framework.** Lee el [Delivery Framework de Hello Interview](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery) y [01-framework-de-la-entrevista.md](01-framework-de-la-entrevista.md). Memoriza la tabla de números de referencia y haz la estimación del acortador de URLs sin mirar.
2. **Día 2: bloques.** Lee [02-bloques-de-construccion.md](02-bloques-de-construccion.md) y [Scale from zero to millions of users](https://bytebytego.com/courses/system-design-interview/scale-from-zero-to-millions-of-users). Ten clara la diferencia entre cola y stream, y por qué "exactly-once" en la práctica es at-least-once + idempotencia.
3. **Día 3: datos distribuidos.** Lee [03-datos-distribuidos.md](03-datos-distribuidos.md), la página de [modelos de consistencia de Jepsen](https://jepsen.io/consistency) y juega con la [animación de Raft](https://thesecretlivesofdata.com/raft/).
4. **Día 4: fiabilidad.** Lee [04-fiabilidad.md](04-fiabilidad.md), el artículo de [timeouts, retries y jitter de AWS](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) y el de [idempotencia de Stripe](https://stripe.com/blog/idempotency).
5. **Día 5: tiempo real.** Lee [05-sistemas-con-estado-en-tiempo-real.md](05-sistemas-con-estado-en-tiempo-real.md) y [How Discord scaled Elixir](https://discord.com/blog/how-discord-scaled-elixir-to-5-000-000-concurrent-users). Explica en voz alta el caso del juego por turnos en 10 minutos.
6. **Día 6: problemas.** Resuelve con reloj (45 minutos cada uno) el acortador de URLs y el chat, y contrasta con las soluciones de [06-problemas-clasicos.md](06-problemas-clasicos.md).
7. **Día 7: simulacro.** Resuelve el news feed o Uber en voz alta, grabándote o con alguien que haga de entrevistador. Revisa qué trade-offs no dijiste.

## Autoevaluación

Si puedes responder a estas preguntas en voz alta, con números y sin mirar, dominas el capítulo.

1. Te dicen "diseña Instagram". ¿Qué preguntas haces en los primeros cinco minutos y qué tres requisitos no funcionales escribirías con su número?
2. 200 millones de usuarios activos diarios, cada uno sube 2 fotos al día de 2 MB de media. Calcula QPS de escritura medio y de pico, almacenamiento al año y qué implica para el diseño.
3. ¿Cuándo eliges un balanceador L4 y cuándo uno L7? ¿Qué algoritmo usarías para peticiones de duración muy variable y cuál para salas con estado en un nodo?
4. Explica cache-aside, qué es un cache stampede y tres formas de evitarlo.
5. Kafka, SQS o RabbitMQ: elige para tres casos distintos y justifica. ¿Por qué el "exactly-once" de Kafka no te protege al escribir en una base de datos externa, y qué haces en su lugar?
6. Compara replicación líder-seguidor síncrona y asíncrona: qué pierdes en cada una si cae el líder. ¿Cómo garantizas read-your-writes con réplicas de lectura?
7. ¿Por qué `hash(clave) % N` es mala idea para repartir una caché, y cómo lo resuelve el consistent hashing? ¿Qué problema añade una hot key y cómo la mitigas en lectura y en escritura?
8. Explica CAP y PACELC con un ejemplo de dato que debe ser consistente y otro que puede ser eventual en el mismo sistema.
9. Con N = 3 réplicas, ¿qué W y R eliges y por qué? ¿Por qué un clúster de etcd tiene 3 o 5 nodos y no 4?
10. Reserva de vuelo + hotel + coche en tres servicios distintos: ¿2PC o saga? Diseña las compensaciones y explica qué pasa si falla el paso del coche.
11. ¿Cuántos minutos de caída al mes permite un SLO de 99,9 %? Si dependes en serie de tres servicios al 99,9 %, ¿cuál es tu techo?
12. Cinco capas de servicios reintentan tres veces cada una. ¿Qué carga puede recibir la base de datos en un fallo? ¿Cómo lo arreglas con timeouts, retry budgets, jitter y circuit breakers?
13. Compara token bucket, leaky bucket, fixed window y sliding window counter. ¿Qué pasa si se cae el Redis de tu rate limiter?
14. Juego por turnos con salas en memoria: ¿qué cambia de 10.000 a 1.000.000 de usuarios? Cubre enrutado, dónde vive el estado, timers, reconexión, histórico y si dividirías en microservicios.
15. El PSP no responde a un cobro. ¿Se ha cobrado? Diseña el flujo para que nunca se cobre dos veces ni se pierda un pago, incluyendo libro contable y conciliación.
