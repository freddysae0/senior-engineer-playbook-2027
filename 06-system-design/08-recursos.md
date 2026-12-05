# 08 · Recursos para estudiar system design

Los recursos de cada tema están enlazados en su archivo. Aquí van los generales, ordenados por para qué sirve cada uno. Con dos o tres de esta lista bien trabajados basta: system design se aprende diseñando en voz alta y leyendo cómo lo resolvieron otros, no acumulando cursos.

---

### Libros de referencia `Mid`

**Qué es.** Los dos libros que casi todo el mundo usa: uno para entender los fundamentos y otro para preparar el formato de la entrevista.

**Por qué importa.** *Designing Data-Intensive Applications* (DDIA) explica *por qué* funcionan las cosas (replicación, particionado, transacciones, consistencia, streams), que es lo que te permite defender decisiones ante preguntas que no habías preparado. La **2.ª edición**, de Martin Kleppmann y Chris Riccomini, salió en O'Reilly a finales de febrero o en marzo de 2026 (las fuentes dan fechas un poco distintas) y actualiza la primera (2017) con servicios cloud, arquitecturas modernas y tendencias actuales. *System Design Interview* de Alex Xu (vol. 1, 2020; vol. 2 con Sahn Lam, 2022) va al grano: problemas resueltos con diagramas en el formato de la entrevista.

**Lo que te preguntan.**
- Nadie te pregunta por un libro, pero las preguntas de "¿y si...?" en los deep dives salen casi siempre de temas que DDIA cubre.

**Dónde estudiarlo.**
- [Designing Data-Intensive Applications (web del libro)](https://dataintensive.net/) (de pago): web oficial con información de la 2.ª edición y dónde comprarla.
- [Martin Kleppmann: anuncio de la 2.ª edición](https://martin.kleppmann.com/2026/03/24/designing-data-intensive-applications-2e.html) (gratis): qué cambia respecto a la primera edición.
- [ByteByteGo](https://bytebytego.com/) (de pago, con capítulos gratis): la versión en curso online de los libros de Alex Xu, actualizada y ampliada.

---

### Guías y cursos online `Junior`

**Qué es.** Material estructurado, en su mayoría gratuito, para recorrer el temario de forma ordenada y practicar problemas.

**Por qué importa.** Son el camino más rápido para aprender el formato de la entrevista y el vocabulario. Hello Interview está escrito por exentrevistadores de grandes tecnológicas y es la referencia más actualizada en 2026 para el formato; el System Design Primer es el repositorio clásico y gratuito; roadmap.sh ordena los temas.

**Dónde estudiarlo.**
- [Hello Interview: System Design in a Hurry](https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction) (gratis, con partes premium): framework, conceptos, tecnologías clave, patrones y problemas resueltos.
- [System Design Primer](https://github.com/donnemartin/system-design-primer) (gratis): el repositorio de referencia en GitHub, con temario completo, ejercicios y tarjetas de repaso.
- [ByteByteGo: system-design-101](https://github.com/ByteByteGoHq/system-design-101) (gratis): explicaciones visuales cortas de conceptos y sistemas.
- [ByteByteGo en YouTube](https://www.youtube.com/@ByteByteGo) (gratis): vídeos animados de pocos minutos sobre cada concepto.
- [ByteByteGo Newsletter](https://blog.bytebytego.com/) (gratis, con artículos de pago): casos reales de arquitectura resumidos cada semana.
- [roadmap.sh: System Design](https://roadmap.sh/system-design) (gratis): mapa de temas para planificar el estudio.

---

### Blogs de ingeniería `Senior`

**Qué es.** Artículos en los que las empresas explican cómo resolvieron sus problemas de escala, con números reales y errores incluidos.

**Por qué importa.** Te dan ejemplos concretos para citar en una entrevista ("Discord resolvió las hot partitions con coalescing de peticiones") y te enseñan qué problemas aparecen de verdad en producción, que no siempre son los de los libros.

**Dónde estudiarlo.**
- [Netflix Tech Blog](https://netflixtechblog.com/) (gratis): resiliencia, streaming de datos, microservicios a gran escala.
- [Uber Engineering](https://www.uber.com/blog/engineering/) (gratis): geoespacial, plataformas de datos, sistemas en tiempo real.
- [Discord: engineering](https://discord.com/category/engineering) (gratis): conexiones en tiempo real, Elixir, almacenamiento de mensajes.
- [Stripe: engineering](https://stripe.com/blog/engineering) (gratis): APIs, idempotencia, fiabilidad en pagos.
- [Cloudflare Blog](https://blog.cloudflare.com/) (gratis): redes, edge, rate limiting, Durable Objects y post-mortems detallados.
- [Slack Engineering](https://slack.engineering/) (gratis): mensajería en tiempo real, migraciones grandes y fiabilidad.
- [AWS Builders' Library](https://aws.amazon.com/builders-library/) (gratis): artículos de ingenieros senior de Amazon sobre fiabilidad, despliegues y aislamiento de fallos.
- [High Scalability](https://highscalability.com/) (gratis): archivo histórico de arquitecturas reales; útil para ver cómo evolucionan los sistemas.

---

### Papers clásicos `Senior`

**Qué es.** Los artículos académicos e industriales que definieron las ideas que hoy usa cualquier base de datos distribuida.

**Por qué importa.** No hace falta leerlos enteros antes de una entrevista, pero leer la introducción y el diseño de cuatro o cinco te da criterio propio y vocabulario preciso. Están escritos para entenderse y casi todos son gratuitos.

**Dónde estudiarlo.**
- [Dynamo: Amazon's Highly Available Key-value Store (2007)](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) (gratis): consistent hashing, quórums, vector clocks y consistencia eventual en producción.
- [Bigtable: A Distributed Storage System for Structured Data (2006)](https://research.google/pubs/bigtable-a-distributed-storage-system-for-structured-data/) (gratis): el modelo wide-column que inspiró HBase y Cassandra.
- [Spanner: Google's Globally-Distributed Database (2012)](https://research.google/pubs/spanner-googles-globally-distributed-database-2/) (gratis): transacciones globales con relojes sincronizados (TrueTime).
- [Raft: In Search of an Understandable Consensus Algorithm (2014)](https://raft.github.io/raft.pdf) (gratis): el algoritmo de consenso que usan etcd, Consul y Kafka KRaft.
- [The Google File System (2003)](https://research.google/pubs/the-google-file-system/) (gratis): almacenamiento distribuido de ficheros grandes con un maestro único.
- [Scaling Memcache at Facebook (2013)](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala) (gratis): caché a escala de miles de millones de peticiones.
- [Lamport: Time, Clocks, and the Ordering of Events (1978)](https://lamport.azurewebsites.net/pubs/time-clocks.pdf) (gratis): por qué no puedes fiarte de los relojes y qué es el orden causal.
