# 02 · Bloques de construcción

Casi cualquier sistema se arma con las mismas diez o doce piezas. Un agente de IA te genera la configuración de un balanceador o el consumidor de una cola en segundos; lo que no hace bien es decidir si esa pieza hacía falta, ni prever cómo falla. Este archivo es para eso: qué hace cada bloque, cuándo meterlo y qué te cuesta.

---

### Escalado vertical y horizontal `Junior`

**Qué es.** Escalar en vertical es poner una máquina más grande (más CPU, RAM, disco). Escalar en horizontal es añadir más máquinas y repartir el trabajo entre ellas. El horizontal exige que el servicio sea *stateless* (sin estado propio entre peticiones) o que el estado esté particionado.

**Por qué importa.** El vertical es más simple y en 2026 llega muy lejos: una máquina con cientos de núcleos y varios TB de RAM aguanta cargas que hace diez años pedían un clúster. Su límite es el techo del hardware y que esa máquina es un punto único de fallo. El horizontal da redundancia y crecimiento casi lineal, a cambio de red, coordinación y consistencia. La respuesta senior: servicios stateless en horizontal desde el principio (es barato), base de datos en vertical con réplicas hasta que los números obliguen a particionar.

**Cómo reconocerlo en el código.** Sesiones guardadas en memoria del proceso, ficheros subidos al disco local o cachés locales sin invalidación son señales de que el servicio no puede escalar en horizontal sin cambios.

**Lo que te preguntan.**
- *"¿Cómo haces stateless un servicio con sesiones?"* Mueves la sesión a un token firmado (JWT) o a un almacén compartido (Redis/Valkey), y los ficheros a object storage.

**Dónde estudiarlo.**
- [ByteByteGo: Scale from zero to millions of users](https://bytebytego.com/courses/system-design-interview/scale-from-zero-to-millions-of-users) (gratis): el paso de vertical a horizontal con diagramas.
- [System Design Primer](https://github.com/donnemartin/system-design-primer) (gratis): secciones de escalabilidad, balanceadores y replicación.

---

### Balanceadores de carga: L4 vs L7 y algoritmos `Mid`

**Qué es.** Un balanceador reparte el tráfico entre varias instancias y saca de rotación las que fallan los *health checks*. Un balanceador **L4** (capa de transporte) decide con IP y puerto, sin mirar el contenido: es muy rápido y sirve para cualquier protocolo TCP/UDP. Uno **L7** (capa de aplicación) entiende HTTP: enruta por ruta, cabecera o cookie, termina TLS, reescribe peticiones y puede hacer reintentos.

**Por qué importa.** El algoritmo cambia el comportamiento bajo carga:
- **Round robin**: simple; malo si las peticiones tienen costes muy distintos.
- **Least connections / least outstanding requests**: mejor para peticiones largas o heterogéneas.
- **Power of two choices**: elige dos instancias al azar y se queda con la menos cargada; casi tan bueno como mirar todas y mucho más barato.
- **Hash (IP, cabecera, ruta)**: afinidad. Imprescindible cuando el estado vive en un nodo concreto (salas, sesiones de juego). Con **hash consistente** (ver [03](03-datos-distribuidos.md)) añadir o quitar nodos mueve pocas claves.

L4 cuando necesitas rendimiento bruto o protocolos que no son HTTP; L7 cuando necesitas enrutar por contenido. En AWS, por ejemplo, el NLB es L4 y el ALB es L7.

**Cómo reconocerlo en el código.** Configuración de NGINX, Envoy, HAProxy o del balanceador del proveedor cloud; `upstream` con `least_conn` o `hash`; endpoints `/healthz` o `/ready` en los servicios.

**Lo que te preguntan.**
- *"¿El balanceador no es un punto único de fallo?"* Se despliega en pareja activo-pasivo o como servicio gestionado distribuido, con DNS o anycast delante.
- *"¿Sticky sessions sí o no?"* Solo si el estado está en el nodo y no puedes moverlo; preferible enrutar por una clave de negocio (id de sala) con hash consistente.

**Dónde estudiarlo.**
- [NGINX: HTTP load balancing](https://nginx.org/en/docs/http/load_balancing.html) (gratis): round robin, least_conn, ip_hash y health checks en la documentación oficial.
- [Envoy: load balancing](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/load_balancing/load_balancing) (gratis): los algoritmos modernos (least request, ring hash, Maglev) explicados por un proxy de producción.
- [AWS: cómo funciona Elastic Load Balancing](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/how-elastic-load-balancing-works.html) (gratis): diferencias prácticas entre balanceadores L4 y L7 gestionados.

---

### Reverse proxy y API gateway `Mid`

**Qué es.** Un *reverse proxy* se coloca delante de tus servidores y recibe las peticiones en su nombre: termina TLS, comprime, cachea, oculta la topología interna. Un *API gateway* es un reverse proxy especializado en APIs: autenticación, rate limiting, enrutado a distintos servicios, transformación de peticiones, versionado y métricas por cliente.

**Por qué importa.** Centraliza preocupaciones transversales para que cada servicio no las reimplemente. El riesgo es convertirlo en un cuello de botella o en un sitio donde se esconde lógica de negocio. Regla útil: el gateway decide *quién* puede pasar y *a dónde* va; *qué* se hace con la petición lo decide el servicio.

**Cómo reconocerlo en el código.** Configuración de Kong, Envoy Gateway, AWS API Gateway, Cloudflare o NGINX con reglas de autenticación y límites; servicios internos que confían en cabeceras inyectadas por el gateway (`X-User-Id`). Comprueba que esos servicios no son accesibles saltándose el gateway.

**Lo que te preguntan.**
- *"¿Dónde pones el rate limiting?"* En el gateway para proteger por cliente o IP; en el servicio si el límite depende de lógica de negocio.

**Dónde estudiarlo.**
- [Microsoft: Gateway Routing pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-routing) (gratis): cuándo enrutar a varios servicios desde un único punto y sus problemas.

---

### Caché en capas `Mid`

**Qué es.** Guardar el resultado de una operación cara cerca de quien la pide. Hay capas: navegador o app, CDN, gateway, caché distribuida (Redis, Valkey, Memcached), caché en memoria del proceso y la propia caché de la base de datos. Los patrones de escritura son *cache-aside* (la app lee de la caché y, si falla, de la base de datos y rellena), *write-through* (escribe en ambas a la vez) y *write-back* (escribe en caché y vuelca después, con riesgo de pérdida).

**Por qué importa.** Una caché con un 95 % de aciertos divide por 20 la carga de la base de datos. A cambio introduces datos obsoletos y nuevos modos de fallo: si la caché cae, toda la carga golpea la base de datos de golpe; si expira una clave muy popular, mil peticiones la recalculan a la vez (*cache stampede*, ver [04](04-fiabilidad.md)). Decide siempre el TTL, la estrategia de invalidación y qué pasa con la caché fría.

**Cómo reconocerlo en el código.** Llamadas `get` / `set` con TTL alrededor de consultas, decoradores de memoización, cabeceras `Cache-Control` y `ETag`. Señal de alarma: invalidaciones dispersas por el código o TTL "infinito".

**Lo que te preguntan.**
- *"¿Cómo invalidas?"* TTL corto para datos tolerantes; borrar la clave al escribir (no actualizarla, para evitar carreras); para consistencia fuerte, no caches o versiona la clave.
- *"Redis o Memcached?"* Memcached para caché pura y simple; Redis/Valkey si necesitas estructuras (sorted sets, contadores, pub/sub) o persistencia.

**Dónde estudiarlo.**
- [Microsoft: Cache-Aside pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) (gratis): el patrón más común con sus problemas de consistencia.
- [Scaling Memcache at Facebook (NSDI 2013)](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala) (gratis): paper clásico sobre caché a escala, *leases* contra stampedes e invalidación entre regiones.
- [Hello Interview: Redis deep dive](https://www.hellointerview.com/learn/system-design/deep-dives/redis) (gratis): usos de Redis en entrevistas (caché, rate limiter, leaderboard, locks) y sus límites.

---

### CDN `Junior`

**Qué es.** Una *Content Delivery Network* es una red de servidores repartidos por el mundo que cachean tu contenido cerca del usuario. Sirve estáticos (imágenes, vídeo, JS) y cada vez más contenido dinámico y lógica en el borde (*edge functions*).

**Por qué importa.** Reduce latencia (de 150 ms a 10-20 ms para un usuario lejano), descarga tu origen y absorbe picos y ataques DDoS. Trade-offs: invalidar es lento o caro, el contenido personalizado no se cachea bien y pagas por GB servido. En entrevista, cualquier sistema con ficheros grandes (vídeo, imágenes, descargas) lleva CDN delante del object storage.

**Cómo reconocerlo en el código.** URLs de estáticos con hash en el nombre (`app.3f9a1c.js`) para invalidar cambiando el nombre, cabeceras `Cache-Control: public, max-age=...`, configuración de CloudFront, Cloudflare o Fastly.

**Lo que te preguntan.**
- *"¿Push o pull CDN?"* Pull (la CDN pide al origen la primera vez) para la mayoría; push si controlas exactamente qué se publica y cuándo.

**Dónde estudiarlo.**
- [System Design Primer](https://github.com/donnemartin/system-design-primer) (gratis): sección "Content delivery network", con push vs pull y sus desventajas.

---

### Colas y streams: Kafka, SQS, RabbitMQ `Mid`

**Qué es.** Una cola desacopla a quien produce trabajo de quien lo procesa: el productor deja un mensaje y sigue; el consumidor lo procesa a su ritmo. Hay dos familias:
- **Colas de mensajes** (SQS, RabbitMQ): cada mensaje lo procesa un consumidor y se borra al confirmarlo. Ideal para tareas (enviar email, procesar vídeo).
- **Logs o streams** (Kafka, Kinesis, Redpanda): los mensajes se guardan en orden dentro de particiones durante un tiempo configurable; cada grupo de consumidores lleva su propio *offset* y puede releer. Ideal para eventos que consumen varios sistemas y para reprocesar.

Estado a finales de 2026: Kafka 4.x funciona solo con KRaft (ZooKeeper se eliminó en 4.0) y desde Kafka 4.2 (febrero de 2026) las *share groups* ("Queues for Kafka", KIP-932) están listas para producción, lo que permite usar Kafka como cola con confirmación por mensaje. RabbitMQ recomienda *quorum queues* (replicadas con Raft) y ofrece *streams* tipo log.

**Por qué importa.** Las garantías de entrega deciden tu código:
- **At-most-once**: puede perderse, nunca se duplica.
- **At-least-once**: nunca se pierde, puede duplicarse. Es lo normal (SQS estándar, Kafka por defecto, RabbitMQ con confirmaciones).
- **Exactly-once**: existe dentro de un sistema acotado (transacciones de Kafka de topic a topic, deduplicación de SQS FIFO en una ventana de 5 minutos), pero en cuanto tocas un sistema externo (una base de datos, una API de pagos) lo que consigues es *at-least-once + consumidor idempotente*. Esa es la respuesta que quieren oír.

Otros trade-offs: el orden solo se garantiza dentro de una partición (Kafka) o un grupo de mensajes (SQS FIFO); más particiones dan más paralelismo pero el orden global se pierde. Un mensaje que falla siempre necesita una *dead-letter queue*.

**Cómo reconocerlo en el código.** Productores y consumidores, `ack`/`commit` de offsets, configuración de reintentos y DLQ. Busca dónde se confirma el mensaje: si se confirma antes de procesarlo, tienes at-most-once sin saberlo.

**Lo que te preguntan.**
- *"¿Kafka o SQS?"* SQS para una cola de tareas gestionada sin operar nada; Kafka si varios consumidores leen el mismo flujo, necesitas releer o el volumen es muy alto.
- *"¿Cómo evitas procesar dos veces?"* Clave de idempotencia por mensaje y una tabla de "ya procesado" en la misma transacción que el efecto.
- *"¿Cómo publicas un evento y escribes en la base de datos sin perder ninguno?"* Patrón *transactional outbox*: escribes el evento en una tabla dentro de la misma transacción y otro proceso lo publica.

**Dónde estudiarlo.**
- [Kafka: semántica de entrega](https://kafka.apache.org/documentation/#semantics) (gratis): documentación oficial sobre at-most, at-least y exactly-once.
- [Confluent: Exactly-once semantics in Kafka](https://www.confluent.io/blog/exactly-once-semantics-are-possible-heres-how-apache-kafka-does-it/) (gratis): cómo funcionan productores idempotentes y transacciones, y dónde acaba la garantía.
- [Apache Kafka 4.2.0: anuncio](https://kafka.apache.org/blog/2026/02/17/apache-kafka-4.2.0-release-announcement/) (gratis): novedades vigentes, incluidas las share groups.
- [AWS SQS: entrega at-least-once](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html) y [SQS FIFO: exactly-once processing](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) (gratis): las dos garantías explicadas por el proveedor.
- [RabbitMQ: reliability guide](https://www.rabbitmq.com/docs/reliability) y [quorum queues](https://www.rabbitmq.com/docs/quorum-queues) (gratis): confirmaciones, durabilidad y colas replicadas.
- [microservices.io: Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html) (gratis): el patrón para publicar eventos de forma fiable.
- [Hello Interview: Kafka deep dive](https://www.hellointerview.com/learn/system-design/deep-dives/kafka) (gratis): particiones, consumer groups y cuándo usarlo en una entrevista.

---

### Object storage `Junior`

**Qué es.** Almacenamiento de ficheros (objetos) por clave a través de una API HTTP: Amazon S3, Google Cloud Storage, Azure Blob, Cloudflare R2, MinIO. Barato, prácticamente ilimitado y muy duradero (S3 declara 11 nueves de durabilidad), pero con latencia de decenas de milisegundos y sin modificar objetos por partes.

**Por qué importa.** Los ficheros grandes no van en la base de datos: van a object storage y la base de datos guarda la clave y los metadatos. El patrón estándar es la *URL prefirmada*: el cliente sube o descarga directamente del bucket, sin pasar los bytes por tus servidores. S3 ofrece consistencia fuerte de lectura tras escritura desde diciembre de 2020, así que ya no hace falta diseñar alrededor de lecturas obsoletas.

**Cómo reconocerlo en el código.** SDKs de S3, generación de URLs prefirmadas, *multipart upload* para ficheros grandes. Señal de alarma: un endpoint que recibe el fichero entero en memoria para reenviarlo al bucket.

**Lo que te preguntan.**
- *"¿Cómo subes un vídeo de 5 GB?"* Multipart upload con URLs prefirmadas por parte, reanudable, y un evento del bucket que dispara el procesamiento.

**Dónde estudiarlo.**
- [Amazon S3: guía de usuario](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) (gratis): conceptos, URLs prefirmadas, multipart y clases de almacenamiento.
- [Amazon S3: consistencia fuerte](https://aws.amazon.com/s3/consistency/) (gratis): qué garantiza S3 desde 2020.

---

### Búsqueda: Elasticsearch y OpenSearch `Mid`

**Qué es.** Motores de búsqueda basados en un **índice invertido**: para cada término, la lista de documentos que lo contienen. Permiten búsqueda de texto completo con relevancia, filtros, agregaciones y, cada vez más, búsqueda vectorial e híbrida. OpenSearch es el fork de Elasticsearch que nació en 2021 y desde 2024 depende de la OpenSearch Software Foundation (Linux Foundation); Elasticsearch volvió a ofrecer una licencia open source (AGPL) en agosto de 2024.

**Por qué importa.** No son tu fuente de verdad: se alimentan de la base de datos principal (normalmente con *change data capture* o eventos) y van con segundos de retraso. Esa consistencia eventual es el trade-off a mencionar. Para búsquedas sencillas, el texto completo de Postgres (`tsvector`) o `pg_trgm` evita operar otro clúster.

**Cómo reconocerlo en el código.** Un indexador que escucha cambios y escribe en el índice, *mappings* definidos, consultas `match`/`bool`. Señal de alarma: escribir en la base de datos y en el índice desde la petición sin outbox, que deja ambos desincronizados al primer fallo.

**Lo que te preguntan.**
- *"¿Cómo mantienes el índice sincronizado?"* CDC (por ejemplo Debezium) o outbox hacia una cola y un indexador idempotente; reindexado completo como plan de recuperación.

**Dónde estudiarlo.**
- [Hello Interview: Elasticsearch deep dive](https://www.hellointerview.com/learn/system-design/deep-dives/elasticsearch) (gratis): índice invertido, shards, réplicas y cuándo usarlo.
- [OpenSearch: documentación](https://docs.opensearch.org/latest/) (gratis): referencia oficial del fork abierto.
- [Elastic: Elasticsearch is open source again](https://www.elastic.co/blog/elasticsearch-is-open-source-again) (gratis): el anuncio del cambio de licencia de 2024.

---

### Tipos de bases de datos y cuándo elegir cada una `Mid`

**Qué es.** Las familias principales:
- **Relacionales** (Postgres, MySQL): transacciones ACID, joins, esquema. La opción por defecto.
- **Clave-valor** (Redis/Valkey, DynamoDB): acceso por clave en milisegundos o menos, escala horizontal sencilla.
- **Wide-column** (Cassandra, ScyllaDB, Bigtable): escrituras masivas, particionado por clave, consultas diseñadas de antemano.
- **Documentales** (MongoDB): documentos JSON flexibles, buen encaje para agregados que se leen enteros.
- **Grafos** (Neo4j): relaciones de varios saltos.
- **Series temporales** (TimescaleDB, InfluxDB, Prometheus): métricas y eventos con tiempo.
- **Vectoriales** (pgvector, OpenSearch k-NN, bases dedicadas): búsqueda por similitud de embeddings.
- **NewSQL / SQL distribuido** (Spanner, CockroachDB, YugabyteDB): SQL y transacciones con particionado automático.

**Por qué importa.** Elige por patrón de acceso, no por moda. Postgres cubre la mayoría de casos hasta volúmenes grandes y hoy incluye JSON, búsqueda de texto y vectores (pgvector). Pasa a otra cosa cuando un requisito lo justifique: volumen de escritura que no cabe en un nodo, latencia por clave muy baja, esquema que cambia por cliente. Contexto de licencias: Redis 8 volvió a ofrecer una licencia open source (AGPL) en mayo de 2025, y Valkey es el fork mantenido bajo la Linux Foundation; ambos se usan en producción.

**Cómo reconocerlo en el código.** Un MongoDB con todos los datos normalizados y "joins" en la aplicación, o un Cassandra con consultas `ALLOW FILTERING`, indican una base de datos elegida contra su patrón de acceso.

**Lo que te preguntan.**
- *"¿SQL o NoSQL para este sistema?"* Responde por entidad: usuarios y pagos en relacional; mensajes de chat en wide-column si el volumen lo pide; sesiones en clave-valor.
- *"¿Por qué no DynamoDB para todo?"* Porque las consultas que no previste en el diseño de claves son caras o imposibles.

**Dónde estudiarlo.**
- [Designing Data-Intensive Applications, 2.ª ed.](https://dataintensive.net/) (de pago): la referencia para entender modelos de datos, motores de almacenamiento y sus trade-offs.
- [PostgreSQL: documentación](https://www.postgresql.org/docs/current/) (gratis): la base de datos por defecto, con alta disponibilidad y réplicas documentadas.
- [pgvector](https://github.com/pgvector/pgvector) (gratis): extensión de vectores para Postgres, la forma más simple de añadir búsqueda semántica.
- [Redis is now available under AGPLv3](https://redis.io/blog/agplv3/) y [Valkey](https://valkey.io/) (gratis): el estado de las licencias de Redis y su fork.
- [How Discord stores trillions of messages](https://discord.com/blog/how-discord-stores-trillions-of-messages) (gratis): migración de Cassandra a ScyllaDB, hot partitions y servicios de datos intermedios.
