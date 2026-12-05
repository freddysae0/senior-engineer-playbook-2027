# 03 · Datos distribuidos

En cuanto los datos viven en más de una máquina aparecen preguntas que no tienen respuesta gratis: ¿qué copia es la buena?, ¿qué pasa si la red se parte?, ¿cuánto esperas para confirmar una escritura? Una IA te escribe el cliente de la base de datos; decidir el modelo de replicación y de consistencia, y explicar qué datos se pueden perder, es tu trabajo.

---

### Replicación: líder-seguidor, multi-líder y sin líder `Mid`

**Qué es.** Mantener copias del mismo dato en varios nodos.
- **Líder-seguidor** (Postgres, MySQL, MongoDB): todas las escrituras van a un líder que las propaga a los seguidores; las lecturas pueden ir a cualquiera.
- **Multi-líder**: varios nodos aceptan escrituras (típico entre regiones o en apps offline) y se sincronizan entre sí; hay que resolver conflictos.
- **Sin líder** (estilo Dynamo: Cassandra, ScyllaDB, Riak): el cliente escribe y lee en varios nodos a la vez y usa quórums.

**Por qué importa.** La replicación puede ser **síncrona** (el líder espera a la réplica: no pierdes datos, pero la latencia sube y una réplica lenta bloquea) o **asíncrona** (rápida, pero si el líder cae pierdes lo que no se había replicado y las réplicas van con retraso). Multi-líder da escrituras locales en cada región a cambio de conflictos: *last-write-wins* pierde datos en silencio; los CRDTs o la resolución en aplicación son más seguros pero más complejos. La respuesta por defecto: líder-seguidor con una réplica síncrona y el resto asíncronas.

**Cómo reconocerlo en el código.** Dos cadenas de conexión (una de escritura, otra de lectura), lecturas que van a réplicas, configuraciones como `synchronous_commit` en Postgres. Señal de alarma: leer de una réplica justo después de escribir y asumir que el dato ya está.

**Lo que te preguntan.**
- *"El usuario actualiza su perfil y al recargar ve el antiguo. ¿Por qué?"* Lag de replicación: la lectura fue a una réplica atrasada. Solución: read-your-writes (ver abajo).
- *"¿Qué pasa en un failover con replicación asíncrona?"* Se pierden las últimas escrituras no replicadas, y si el antiguo líder vuelve creyéndose líder tienes *split brain*; hace falta *fencing*.

**Dónde estudiarlo.**
- [Designing Data-Intensive Applications, 2.ª ed.](https://dataintensive.net/) (de pago): el capítulo de replicación es la mejor explicación disponible de los tres modelos y sus anomalías.
- [PostgreSQL: alta disponibilidad y replicación](https://www.postgresql.org/docs/current/high-availability.html) (gratis): las opciones reales de un motor relacional.

---

### Sharding y particionado `Mid`

**Qué es.** Dividir los datos en trozos (*shards* o particiones) repartidos entre nodos, para que ninguno tenga que guardar o servir todo. Se particiona **por rango** (de la A a la M en un nodo) o **por hash** de la clave.

**Por qué importa.** Es la forma de escalar escrituras y almacenamiento más allá de una máquina, y es caro: las consultas que cruzan particiones se vuelven lentas, las transacciones entre particiones son difíciles y re-particionar en producción es una migración seria. La elección de la clave lo decide todo: debe repartir carga de forma uniforme y coincidir con la consulta principal (por ejemplo, `user_id` para "mis pedidos"). Por rango facilita escanear intervalos pero crea puntos calientes con claves secuenciales (timestamps); por hash reparte bien pero pierde los rangos.

**Cómo reconocerlo en el código.** Una función que calcula el shard a partir de la clave, ids con el shard embebido, tablas `orders_00` ... `orders_63`, o una base de datos distribuida (Vitess, Citus, DynamoDB, Cassandra) con clave de partición explícita.

**Lo que te preguntan.**
- *"¿Por qué no particionas por fecha?"* Porque todas las escrituras de hoy irían al mismo nodo.
- *"¿Cómo buscas por un campo que no es la clave de partición?"* Índice secundario global (otra tabla particionada por ese campo), con su coste de escritura doble y consistencia eventual.

**Dónde estudiarlo.**
- [Designing Data-Intensive Applications, 2.ª ed.](https://dataintensive.net/) (de pago): capítulo de particionado, con índices secundarios y rebalanceo.
- [System Design Primer](https://github.com/donnemartin/system-design-primer) (gratis): secciones de sharding, federación y desnormalización.

---

### Consistent hashing `Senior`

**Qué es.** Con `hash(clave) % N`, al cambiar N casi todas las claves cambian de nodo. El *consistent hashing* coloca nodos y claves en un anillo; cada clave pertenece al primer nodo que encuentra en sentido horario. Al añadir o quitar un nodo solo se mueve ~1/N de las claves. Se usan **nodos virtuales** (cada nodo físico ocupa muchos puntos del anillo) para repartir mejor y para dar más peso a máquinas más grandes.

**Por qué importa.** Aparece en cachés distribuidas, bases de datos sin líder (Dynamo, Cassandra) y, muy a menudo, en el enrutado de entidades con estado: todas las conexiones de una sala deben llegar al mismo nodo. Variantes que conviene conocer: *rendezvous hashing* (más simple, sin anillo), *jump hash* y *consistent hashing with bounded loads*, que limita cuánto puede cargarse un nodo y evita que una clave popular lo sature.

**Cómo reconocerlo en el código.** Un anillo con nodos virtuales, `hash` en el balanceador (`ring_hash` o `maglev` en Envoy, `hash ... consistent` en NGINX), librerías cliente de cachés que reparten claves entre nodos.

**Lo que te preguntan.**
- *"Tienes 10 servidores de caché y añades uno. ¿Qué pasa con módulo y con hash consistente?"* Con módulo se invalida ~90 % de la caché; con hash consistente, ~9 %.

**Dónde estudiarlo.**
- [Karger et al., Consistent Hashing and Random Trees (1997)](https://www.cs.princeton.edu/courses/archive/fall09/cos518/papers/chash.pdf) (gratis): el paper original.
- [Google Research: Consistent hashing with bounded loads](https://research.google/blog/consistent-hashing-with-bounded-loads/) (gratis): la variante que limita la carga por nodo, usada en producción.
- [Hello Interview: Consistent hashing](https://www.hellointerview.com/learn/system-design/core-concepts/consistent-hashing) (gratis): explicación orientada a entrevista.
- [ByteByteGo: Design consistent hashing](https://bytebytego.com/courses/system-design-interview/design-consistent-hashing) (de pago, con capítulos gratis): capítulo del libro de Alex Xu.

---

### Hot keys y hot partitions `Senior`

**Qué es.** Una clave o partición que recibe muchísima más carga que el resto: el tuit de una celebridad, el producto en oferta, la sala con 100.000 espectadores. Rompe la suposición de que el hash reparte la carga de forma uniforme.

**Por qué importa.** Un solo nodo saturado degrada todo lo que comparte con él. Mitigaciones según el caso:
- **Lecturas**: caché local en cada servidor de aplicación con TTL corto, réplicas de lectura de esa clave, CDN.
- **Escrituras**: dividir la clave (*key splitting*: `likes:post123:0..15`) y sumar al leer; acumular en memoria y escribir en lotes.
- **Coalescing**: agrupar peticiones idénticas en vuelo para que solo una llegue al almacenamiento.
- **Tratamiento especial**: detectar las claves calientes y enrutarlas por otro camino (el caso clásico del fan-out de celebridades).

**Cómo reconocerlo en el código.** Métricas por partición desiguales, contadores en una sola fila con mucha contención de locks, alertas de throttling en DynamoDB en una sola partición.

**Lo que te preguntan.**
- *"¿Cómo cuentas los likes de un post viral?"* Contadores fragmentados o agregación en memoria con volcado periódico; la cifra exacta en tiempo real no es un requisito real.

**Dónde estudiarlo.**
- [How Discord stores trillions of messages](https://discord.com/blog/how-discord-stores-trillions-of-messages) (gratis): hot partitions en Cassandra y cómo las resolvieron con *request coalescing* en un servicio intermedio.
- [Scaling Memcache at Facebook (NSDI 2013)](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala) (gratis): claves calientes, *leases* y réplicas de caché.

---

### CAP y PACELC `Mid`

**Qué es.** **CAP**: cuando hay una partición de red (P), un sistema distribuido debe elegir entre consistencia (C, todos ven el último valor o reciben error) y disponibilidad (A, todos reciben respuesta aunque sea vieja). **PACELC** completa la idea: si hay partición (P), eliges entre A y C; si no la hay (*Else*), eliges entre latencia (L) y consistencia (C), porque mantener copias sincronizadas siempre cuesta esperar.

**Por qué importa.** CAP se cita mal a menudo: las particiones no se eligen, ocurren, así que la elección real es qué hacer cuando pasan. PACELC es más útil en el día a día porque el 99,9 % del tiempo no hay partición y lo que pagas es latencia. Ejemplos: Spanner es PC/EC (consistente, paga latencia); Cassandra con quórums bajos es PA/EL. En entrevista, decide por dato: inventario y pagos piden C; feed, likes y presencia aceptan A.

**Lo que te preguntan.**
- *"¿Tu sistema es CP o AP?"* Mejor respuesta: "El servicio de reservas es CP: prefiero rechazar una reserva a vender dos veces el mismo asiento. El catálogo es AP: mostrar un precio de hace unos segundos es aceptable".

**Dónde estudiarlo.**
- [Abadi, Consistency Tradeoffs in Modern Distributed Database System Design (2012)](https://www.cs.umd.edu/~abadi/papers/abadi-pacelc.pdf) (gratis): el artículo que propone PACELC.
- [Hello Interview: CAP theorem](https://www.hellointerview.com/learn/system-design/core-concepts/cap-theorem) (gratis): cómo usar CAP en una entrevista sin recitarlo.

---

### Modelos de consistencia: fuerte, eventual, read-your-writes `Senior`

**Qué es.** El contrato sobre qué valor puede devolver una lectura:
- **Fuerte / linealizable**: el sistema se comporta como si hubiera una sola copia; una lectura ve siempre la última escritura confirmada.
- **Eventual**: si dejan de llegar escrituras, todas las copias acaban convergiendo; mientras tanto puedes leer valores viejos.
- **Read-your-writes**: un usuario siempre ve sus propias escrituras, aunque otros puedan ver datos viejos.
- **Monotonic reads**: un usuario no ve el tiempo ir "hacia atrás" entre dos lecturas.
- **Causal**: si una operación depende de otra (una respuesta a un comentario), todos las ven en ese orden.

**Por qué importa.** La consistencia fuerte simplifica el código pero cuesta latencia y disponibilidad. La eventual es barata pero produce bugs sutiles que un agente de IA no detecta leyendo el código. Muchas veces el punto medio resuelve el problema real: read-your-writes se consigue leyendo del líder durante unos segundos tras escribir, o enviando con la petición la versión mínima que el cliente necesita ver.

**Cómo reconocerlo en el código.** Parámetros como `ConsistentRead=true` en DynamoDB, niveles de consistencia (`QUORUM`, `ONE`) en Cassandra, enrutado "pegajoso" al líder tras una escritura.

**Lo que te preguntan.**
- *"¿Qué modelo necesita un chat?"* Causal dentro de una conversación (orden de mensajes) y read-your-writes para el autor; eventual para indicadores como "visto" o "escribiendo".

**Dónde estudiarlo.**
- [Jepsen: Consistency models](https://jepsen.io/consistency) (gratis): mapa de los modelos de consistencia con definiciones precisas.
- [Werner Vogels: Eventually Consistent](https://www.allthingsdistributed.com/2008/12/eventually_consistent.html) (gratis): el artículo clásico del CTO de Amazon con read-your-writes, monotonic reads y quórums.

---

### Quorum `Senior`

**Qué es.** En un sistema con N réplicas, una escritura se confirma cuando la aceptan W nodos y una lectura consulta R nodos. Si **W + R > N**, cada lectura solapa con al menos un nodo que tiene la última escritura. Con N = 3, lo típico es W = 2, R = 2.

**Por qué importa.** Es un mando para elegir entre latencia, durabilidad y consistencia por operación: W = 1 escribe rápido pero arriesga datos; R = 1 lee rápido pero puede leer viejo. Matiz senior: W + R > N no garantiza linealizabilidad por sí solo (escrituras concurrentes, *sloppy quorums*, relojes); para eso hace falta consenso. Mecanismos que acompañan: *read repair*, *hinted handoff* y anti-entropía con árboles de Merkle.

**Cómo reconocerlo en el código.** Niveles de consistencia por consulta en Cassandra/ScyllaDB (`ONE`, `QUORUM`, `LOCAL_QUORUM`, `ALL`).

**Lo que te preguntan.**
- *"Con N = 5, ¿qué W y R eliges para un sistema de lectura intensiva?"* Por ejemplo W = 4, R = 2: lecturas baratas, escrituras más lentas, y sigue cumpliéndose W + R > N.

**Dónde estudiarlo.**
- [Dynamo: Amazon's Highly Available Key-value Store (2007)](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) (gratis): el paper que popularizó quórums, hinted handoff y vector clocks.
- [Cassandra: arquitectura Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html) (gratis): cómo lo aplica una base de datos en producción.

---

### Consenso y Raft `Senior`

**Qué es.** El consenso permite que varios nodos se pongan de acuerdo en un valor (quién es el líder, el orden de un log) aunque alguno falle. **Raft** lo hace eligiendo un líder por mandatos (*terms*); el líder replica un log de operaciones y una entrada se confirma cuando la tiene la mayoría. Con 2f + 1 nodos tolera f fallos: 3 nodos aguantan 1 caída, 5 aguantan 2.

**Por qué importa.** No vas a implementar Raft, pero lo usas a diario: etcd (y por tanto Kubernetes), Consul, CockroachDB, las quorum queues de RabbitMQ y KRaft en Kafka. Saber cómo funciona te dice qué esperar: sin mayoría no hay escrituras; un clúster de consenso repartido entre regiones paga la latencia entre ellas en cada escritura; los clústeres pares (4 nodos) no toleran más fallos que los impares de uno menos.

**Lo que te preguntan.**
- *"¿Por qué un clúster de etcd de 3 o 5 nodos y no de 2 o 4?"* Por la mayoría: 2 nodos no toleran ninguna caída y 4 toleran la misma que 3.
- *"¿Para qué necesitas un lock distribuido y cómo lo haces seguro?"* Para elegir un único ejecutor (líder de un job); se hace con un sistema de consenso y *fencing tokens*, no con un lock de Redis sin más.

**Dónde estudiarlo.**
- [The Raft Consensus Algorithm](https://raft.github.io/) (gratis): web oficial con visualización interactiva y lista de implementaciones.
- [In Search of an Understandable Consensus Algorithm (paper de Raft)](https://raft.github.io/raft.pdf) (gratis): el paper, escrito para entenderse.
- [The Secret Lives of Data: Raft](https://thesecretlivesofdata.com/raft/) (gratis): animación paso a paso de elección de líder y replicación.
- [Martin Fowler / Unmesh Joshi: Patterns of Distributed Systems](https://martinfowler.com/articles/patterns-of-distributed-systems/) (gratis): catálogo de patrones (líder y seguidores, quórum, log replicado, generation clock) con ejemplos.

---

### Transacciones distribuidas: 2PC vs sagas `Senior`

**Qué es.** Cómo mantener la consistencia cuando una operación toca varios servicios o bases de datos.
- **Two-phase commit (2PC)**: un coordinador pregunta a todos si pueden confirmar (fase de preparación) y, si todos dicen que sí, ordena confirmar. Da atomicidad real, pero bloquea recursos y, si el coordinador cae a mitad, los participantes se quedan esperando.
- **Saga**: la operación se divide en pasos locales, cada uno con su transacción y con una **acción compensatoria** que lo deshace (cancelar reserva, devolver pago). Se coordina por *orquestación* (un coordinador central) o *coreografía* (cada servicio reacciona a eventos).

**Por qué importa.** Entre microservicios, 2PC casi nunca es viable (acopla disponibilidad y latencia de todos). Las sagas son el estándar, a cambio de aceptar estados intermedios visibles y de diseñar compensaciones, que no siempre existen (un email enviado no se "desenvía"). Muchas veces la respuesta senior es evitar el problema: si dos datos tienen que cambiar juntos de forma atómica, quizá deberían vivir en la misma base de datos. Los motores de *durable execution* (Temporal y similares) se usan mucho en 2026 para orquestar sagas con reintentos y estado persistente.

**Cómo reconocerlo en el código.** Estados como `PENDING`, `RESERVED`, `COMPENSATING` en las entidades; workflows de Temporal o Step Functions; consumidores que publican eventos de compensación.

**Lo que te preguntan.**
- *"Reserva de viaje: vuelo, hotel y coche. ¿Cómo garantizas que o se reserva todo o nada?"* Saga orquestada: reservas en orden, y si falla el coche, compensas hotel y vuelo. Cada paso idempotente para poder reintentar.

**Dónde estudiarlo.**
- [microservices.io: Saga](https://microservices.io/patterns/data/saga.html) (gratis): orquestación vs coreografía con ejemplos, de Chris Richardson.
- [Microsoft: Saga pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga) (gratis): problemas típicos (aislamiento, compensaciones) y cuándo no usarlo.
- [Temporal: documentación](https://docs.temporal.io/) (gratis): durable execution, la herramienta habitual para orquestar sagas largas.
