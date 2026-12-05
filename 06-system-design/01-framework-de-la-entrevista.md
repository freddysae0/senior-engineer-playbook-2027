# 01 · El framework de la entrevista de system design

Una entrevista de system design dura 45-60 minutos y evalúa una cosa: si sabes convertir un enunciado vago en un sistema defendible, explicando qué sacrificas en cada decisión. Con la IA generando el código, esto es lo que queda del trabajo senior en el día a día: decidir la forma del sistema antes de que nadie (persona o agente) escriba una línea.

El orden que sigue este archivo es el que recomiendan casi todas las guías (Hello Interview, Alex Xu, System Design Primer): requisitos, estimaciones, entidades y API, diseño de alto nivel, deep dives. Los tiempos son orientativos.

| Fase | Tiempo aproximado | Qué entregas |
|---|---|---|
| Requisitos | ~5 min | 3-5 requisitos funcionales y 3-5 no funcionales con números |
| Estimaciones | 2-5 min (solo si cambian el diseño) | QPS, almacenamiento, ancho de banda |
| Entidades y API | ~5-7 min | Sustantivos del sistema y endpoints |
| Diseño de alto nivel | 10-15 min | Diagrama que cumple los requisitos funcionales |
| Deep dives | ~10-15 min | El diseño ajustado a los no funcionales, cuellos de botella, trade-offs |

---

### Requisitos funcionales y no funcionales `Junior`

**Qué es.** Los requisitos funcionales dicen *qué* hace el sistema ("los usuarios pueden acortar una URL", "ver su feed"). Los no funcionales dicen *cómo de bien* lo hace: disponibilidad, latencia, consistencia, escala, durabilidad, seguridad, coste. Un no funcional sin número ("que escale") no sirve; uno con número ("p99 de lectura < 200 ms con 10.000 QPS") guía todo el diseño.

**Por qué importa.** Cada decisión posterior se justifica contra un requisito. Si no fijaste "la redirección debe tardar menos de 100 ms", no puedes defender por qué pones una caché. También acotas el alcance: decir en voz alta qué queda fuera ("no diseñamos analítica ni autenticación") evita que el entrevistador te lleve a terrenos que no has preparado y demuestra criterio.

**Cómo reconocerlo en el código.** En un repositorio real, los no funcionales viven en SLOs, alertas, timeouts configurados, límites de tasa y tests de carga. Si nada de eso existe, nadie ha escrito los requisitos.

**Lo que te preguntan.**
- *"Diseña Twitter."* La respuesta senior empieza preguntando: ¿qué parte? ¿publicar, el timeline, la búsqueda? ¿cuántos usuarios activos? ¿el timeline tiene que estar al segundo o vale con unos segundos de retraso?
- *"¿Qué priorizas, consistencia o disponibilidad?"* Depende del dato: el saldo de una cuenta pide consistencia; el contador de likes tolera ser eventual. Dilo por entidad, no para todo el sistema.

**Dónde estudiarlo.**
- [Hello Interview: Delivery Framework](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery) (gratis): los pasos y tiempos de la entrevista, con ejemplos de requisitos bien y mal planteados.
- [System Design Primer](https://github.com/donnemartin/system-design-primer) (gratis): sección "How to approach a system design interview question".

---

### Estimaciones back-of-the-envelope `Mid`

**Qué es.** Cálculos rápidos de orden de magnitud para saber cuántas peticiones por segundo (QPS), cuánto almacenamiento y cuánto ancho de banda necesita el sistema. No buscas precisión, buscas saber si cabe en una máquina o necesitas cien.

**Por qué importa.** La estimación decide la arquitectura. 50 QPS de escritura caben en un Postgres sin despeinarse; 500.000 QPS de escritura obligan a particionar. Calcula solo lo que cambie una decisión: los entrevistadores de 2026 penalizan cinco minutos de aritmética que no llevan a ningún sitio.

**Números de referencia** (redondeados para hacer cuentas de cabeza):

| Concepto | Valor útil |
|---|---|
| Segundos en un día | 86.400 ≈ 10⁵ |
| 1 millón de peticiones/día | ≈ 12 QPS de media |
| Pico respecto a la media | ×2 a ×10 según el producto |
| Lectura de memoria (RAM) | ~100 ns |
| Lectura aleatoria en SSD | ~100 µs |
| Ida y vuelta dentro del mismo datacenter | ~0,5 ms |
| Ida y vuelta entre continentes | ~100-150 ms |
| Un nodo de Redis/Valkey | del orden de 100.000 operaciones simples/s |
| Un Postgres bien dimensionado | miles a decenas de miles de consultas simples/s |
| Una conexión WebSocket inactiva | decenas de KB de memoria; un servidor aguanta decenas o cientos de miles |

**Ejemplo (acortador de URLs).** 100 millones de URLs nuevas al mes → 100M / 2,6M segundos ≈ 40 escrituras/s. Con 100 lecturas por escritura, ≈ 4.000 lecturas/s de media y ~20.000 en pico. Si cada fila ocupa 500 bytes: 50 GB/mes, ~3 TB en cinco años. Conclusión: las escrituras son triviales, las lecturas piden caché, y el almacenamiento cabe en una base de datos con réplicas. No hace falta sharding el primer día.

**Lo que te preguntan.**
- *"¿Cuántos servidores necesitas?"* Divide el QPS de pico entre lo que aguanta un nodo, añade margen (×2) y redundancia (N+1 o N+2 por zona).
- *"¿Cuánto ancho de banda de salida?"* QPS × tamaño medio de respuesta. Si da gigabits por segundo de contenido estático, la respuesta es una CDN.

**Dónde estudiarlo.**
- [Latency numbers every programmer should know](https://gist.github.com/jboner/2841832) (gratis): la tabla clásica de latencias, para memorizar órdenes de magnitud.
- [Latencias interactivas por año](https://colin-scott.github.io/personal_website/research/interactive_latency.html) (gratis): la misma tabla actualizada según el año del hardware.
- [ByteByteGo: Back-of-the-envelope estimation](https://bytebytego.com/courses/system-design-interview/back-of-the-envelope-estimation) (de pago, con capítulos gratis): capítulo del libro de Alex Xu con ejemplos y tabla de disponibilidad.

---

### Entidades, API y modelo de datos `Mid`

**Qué es.** Antes de dibujar cajas, nombra los sustantivos del sistema (Usuario, URL, Mensaje, Sala) y define la interfaz: endpoints REST, mensajes de WebSocket o RPC. Después decides el modelo de datos: qué tabla o colección guarda cada entidad, cuál es su clave primaria y por qué campo vas a consultarla.

**Por qué importa.** La API es el contrato que el diseño tiene que cumplir. El modelo de datos decide qué base de datos encaja y cómo vas a particionar: la clave por la que más consultas es la candidata natural a clave de partición. Un error típico es diseñar la tabla por cómo "es" el dato y no por cómo se lee.

**Cómo reconocerlo en el código.** Busca la especificación OpenAPI o los `.proto`, las migraciones y los índices. Un índice que nadie usa o una consulta frecuente sin índice te dicen que el modelo no se diseñó para el patrón de acceso real.

**Lo que te preguntan.**
- *"¿Paginación por offset o por cursor?"* Por cursor (último id o timestamp visto) en feeds grandes: el offset se degrada con el tamaño y salta o repite elementos si llegan datos nuevos.
- *"¿Por qué no metes el userId en el cuerpo de la petición?"* Porque la identidad sale del token de autenticación, no de un campo que el cliente controla.

**Dónde estudiarlo.**
- [Hello Interview: Delivery Framework](https://www.hellointerview.com/learn/system-design/in-a-hurry/delivery) (gratis): cómo pasar de entidades a API sin perder tiempo.
- [Designing Data-Intensive Applications, 2.ª ed.](https://dataintensive.net/) (de pago): capítulos sobre modelos de datos y almacenamiento, el mejor fundamento para elegir base de datos.

---

### Diseño de alto nivel `Mid`

**Qué es.** El diagrama con los componentes principales (cliente, balanceador, servicios, bases de datos, cachés, colas) y el recorrido de cada petición de la API a través de ellos. Su objetivo es cumplir los requisitos *funcionales* con el diseño más simple posible.

**Por qué importa.** Empezar simple y escalar después es lo que hacen los equipos reales y lo que esperan los entrevistadores. Si arrancas con Kafka, Cassandra y diez microservicios para 40 escrituras por segundo, demuestras lo contrario de criterio. La complejidad se añade en los deep dives, cada pieza justificada por un requisito no funcional.

**Lo que te preguntan.**
- *"Recórreme una petición de lectura de principio a fin."* Nombra cada salto: DNS, CDN o balanceador, servicio, caché, base de datos, y qué pasa si falla cada uno.
- *"¿Por qué un monolito?"* Porque un equipo pequeño entrega más rápido, no hay red entre módulos y se puede dividir después por los límites que el uso real revele.

**Dónde estudiarlo.**
- [ByteByteGo: Scale from zero to millions of users](https://bytebytego.com/courses/system-design-interview/scale-from-zero-to-millions-of-users) (gratis): la evolución paso a paso de un servidor único a un sistema distribuido.

---

### Deep dives, cuellos de botella y trade-offs `Senior`

**Qué es.** La segunda mitad de la entrevista: tomas el diseño simple y lo ajustas a los no funcionales. Identificas el cuello de botella (la base de datos de escritura, un hot key, el fan-out), propones dos o tres alternativas, eliges una y dices qué pierdes.

**Por qué importa.** Aquí se decide el nivel. Mid describe componentes. Senior compara opciones con números y elige. Staff además anticipa la operación: cómo se despliega, cómo se migra sin parar, qué alerta salta, cuánto cuesta al mes, qué equipo lo mantiene.

**Qué distingue una respuesta senior/staff.**
- Lleva la conversación: propone los deep dives en lugar de esperar preguntas.
- Habla en trade-offs explícitos: "con fan-out en escritura la lectura es O(1), pero un usuario con 50 millones de seguidores genera 50 millones de escrituras; para esos uso fan-out en lectura".
- Cuantifica: latencias, QPS por nodo, coste aproximado.
- Piensa en fallos antes de que se los pregunten: qué pasa si cae la caché, si se duplica un mensaje, si una zona entera desaparece.
- Elige tecnología aburrida y probada salvo que un requisito lo impida, y sabe nombrar el límite de cada una.
- Sabe decir "no lo sé, pero lo mediría así".

**Lo que te preguntan.**
- *"¿Qué pasa si este componente se cae?"* Respuesta con redundancia, detección (health checks), failover y qué datos se pierden (RPO) y cuánto tarda en volver (RTO).
- *"¿Y si el tráfico se multiplica por 10?"* Señala qué se rompe primero según tus estimaciones, no "añado más servidores".

**Dónde estudiarlo.**
- [Hello Interview: System Design in a Hurry](https://www.hellointerview.com/learn/system-design/in-a-hurry/introduction) (gratis): introducción al formato y a la diferencia entre un candidato mid y uno senior; cada problema resuelto de la web detalla además qué se espera por nivel.
- [Hello Interview: Key Technologies](https://www.hellointerview.com/learn/system-design/in-a-hurry/key-technologies) (gratis): qué tecnología concreta nombrar para cada problema y sus límites.
