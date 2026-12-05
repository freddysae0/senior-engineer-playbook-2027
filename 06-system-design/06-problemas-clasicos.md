# 06 · Problemas clásicos resueltos en resumen

Diez enunciados que aparecen una y otra vez en entrevistas. Para cada uno: requisitos clave, decisiones principales y la trampa típica. No son soluciones para memorizar: son el esqueleto que te permite razonar en voz alta y detectar lo que una solución generada por IA pasa por alto. Practícalos en voz alta y con reloj, y después contrasta con las soluciones completas enlazadas.

---

### Acortador de URLs (tipo bit.ly) `Junior`

**Qué es.** Dada una URL larga, devolver una corta (`sho.rt/aZ3k9Q`) que redirige a la original. Requisitos clave: redirección muy rápida (p99 < 100 ms), alta disponibilidad, lecturas ~100 veces más frecuentes que escrituras, alias personalizados y caducidad opcionales, códigos que no se puedan adivinar si son privados.

**Por qué importa.** Es el problema para demostrar que sabes estimar y no sobrediseñar.
- **Decisiones principales**: generar el código con un contador global (en lotes por servidor para evitar coordinación) codificado en base62, o con hash truncado y comprobación de colisión. 7 caracteres base62 dan ~3,5 billones de combinaciones. Tabla clave-valor `código → URL`, caché delante (las URLs populares se repiten mucho) y CDN o caché en el borde para las más calientes. Redirección `302` si quieres contar clics, `301` si prefieres que la cachee el navegador.
- **Trampa típica**: proponer sharding y Cassandra para 40 escrituras por segundo. O usar un contador secuencial sin ofuscar, que permite enumerar todas las URLs.

**Lo que te preguntan.**
- *"¿Cómo generas códigos únicos con varios servidores sin coordinarlos en cada petición?"* Cada servidor reserva un rango de ids (por ejemplo, de 1.000 en 1.000) a un contador central y los consume localmente.

**Dónde estudiarlo.**
- [Hello Interview: Design a URL shortener (Bitly)](https://www.hellointerview.com/learn/system-design/problem-breakdowns/bitly) (gratis): solución completa con deep dives de generación de códigos y escalado de lecturas.
- [ByteByteGo: Design a URL shortener](https://bytebytego.com/courses/system-design-interview/design-a-url-shortener) (de pago, con capítulos gratis): capítulo del libro de Alex Xu.

---

### Rate limiter distribuido `Mid`

**Qué es.** Un servicio que limita peticiones por cliente (usuario, API key, IP) en un sistema con muchos servidores. Requisitos clave: añadir muy poca latencia (< 1-2 ms), precisión razonable entre nodos, reglas configurables por cliente o endpoint, comportamiento definido si el propio limitador falla.

**Por qué importa.** Mezcla algoritmos, estado compartido y decisiones de fallo.
- **Decisiones principales**: algoritmo (token bucket por defecto; sliding window counter si quieres ventanas suaves); estado en Redis/Valkey con operaciones atómicas (script Lua que lee, recalcula y escribe en una sola llamada); dónde se aplica (gateway); claves particionadas por cliente para repartir entre nodos de Redis; respuestas `429` con `Retry-After`.
- **Trampa típica**: leer el contador y escribirlo en dos llamadas separadas (condición de carrera), o no decidir qué pasa si Redis no responde. También olvidar que un contador por nodo con N nodos deja pasar N veces el límite.

**Lo que te preguntan.**
- *"¿Cómo reduces la latencia de consultar Redis en cada petición?"* Contadores locales que se sincronizan por lotes con el central, aceptando un pequeño error.

**Dónde estudiarlo.**
- [Hello Interview: Distributed rate limiter](https://www.hellointerview.com/learn/system-design/problem-breakdowns/distributed-rate-limiter) (gratis): solución con algoritmos, Redis y escalado.
- [Stripe: Scaling your API with rate limiters](https://stripe.com/blog/rate-limiters) (gratis): cómo lo hace una empresa real, incluidos limitadores de concurrencia y load shedding.

---

### Chat (tipo WhatsApp o Slack) `Senior`

**Qué es.** Mensajes 1 a 1 y en grupo, entrega en tiempo real, historial persistente, estado de entrega (enviado, entregado, leído), presencia y soporte para usuarios desconectados. Requisitos clave: latencia baja de entrega, orden dentro de cada conversación, ningún mensaje perdido, muchas conexiones simultáneas.

**Por qué importa.** Combina conexiones persistentes, enrutado, almacenamiento de escritura intensiva y notificaciones.
- **Decisiones principales**: WebSocket con servidores de conexión (gateways) y un registro `usuario → gateway`; enrutado de mensajes por conversación o canal a un propietario (hash consistente) o vía pub/sub; mensajes guardados antes de confirmar al emisor, particionados por `conversation_id` y ordenados por un id monotónico por conversación; cola de pendientes por dispositivo para quien está desconectado, con notificación push; id de mensaje generado por el cliente para deduplicar reintentos.
- **Trampa típica**: confiar en timestamps del cliente para ordenar, o en el reloj de varios servidores. También diseñar grupos enormes igual que chats de dos personas (el fan-out de un grupo de 100.000 miembros necesita otro tratamiento).

**Lo que te preguntan.**
- *"¿Cómo garantizas que un mensaje no se pierde si el receptor está desconectado?"* Persistencia antes del ack al emisor, bandeja de pendientes por dispositivo y confirmación del receptor que la vacía.

**Dónde estudiarlo.**
- [Hello Interview: Design WhatsApp](https://www.hellointerview.com/learn/system-design/problem-breakdowns/whatsapp) (gratis): conexiones, enrutado entre servidores y entrega offline.
- [ByteByteGo: Design a chat system](https://bytebytego.com/courses/system-design-interview/design-a-chat-system) (de pago, con capítulos gratis): capítulo del libro con presencia y sincronización multidispositivo.
- [Slack: Real-time Messaging](https://slack.engineering/real-time-messaging/) (gratis): la arquitectura real de Slack.

---

### News feed (tipo Facebook o X) `Senior`

**Qué es.** Cada usuario ve un feed con las publicaciones recientes de quienes sigue. Requisitos clave: feed en < 200-500 ms, tolerancia a unos segundos de retraso (consistencia eventual), escala de cientos de millones de usuarios, distribución de seguidores muy desigual.

**Por qué importa.** Es el ejemplo canónico de **fan-out en escritura frente a fan-out en lectura**.
- **Decisiones principales**: *fan-out on write* (al publicar, se inserta el id del post en el feed precalculado de cada seguidor; lectura O(1), escritura cara); *fan-out on read* (al leer, se juntan los posts recientes de quienes sigues; escritura barata, lectura cara). Solución híbrida: on write para la mayoría y on read para cuentas con millones de seguidores, mezclando al leer. Feeds en caché (listas de ids en Redis), datos de posts en otra caché, paginación por cursor.
- **Trampa típica**: aplicar fan-out on write a una celebridad con 100 millones de seguidores, o ignorar el ranking (en la práctica el feed no es cronológico y el ranking tiene su propio coste).

**Lo que te preguntan.**
- *"Un usuario sigue a 5.000 cuentas. ¿Cómo generas su feed?"* Feed precalculado para la mayoría de sus cuentas seguidas, más una consulta al vuelo de las pocas celebridades que sigue.

**Dónde estudiarlo.**
- [Hello Interview: Design Facebook's news feed](https://www.hellointerview.com/learn/system-design/problem-breakdowns/fb-news-feed) (gratis): fan-out, celebridades y caché del feed.
- [ByteByteGo: Design a news feed system](https://bytebytego.com/courses/system-design-interview/design-a-news-feed-system) (de pago, con capítulos gratis): capítulo del libro.
- [Meta: TAO, the power of the graph](https://engineering.fb.com/2013/06/25/core-infra/tao-the-power-of-the-graph/) (gratis): el almacén de grafo social con caché que sirve las lecturas de Facebook.

---

### Sistema de notificaciones `Mid`

**Qué es.** Enviar notificaciones push (APNs, FCM), email y SMS desde muchos servicios internos. Requisitos clave: no perder notificaciones, no duplicarlas (o minimizarlo), respetar preferencias del usuario y horarios, soportar picos (una campaña a millones), reintentos ante proveedores externos que fallan o limitan.

**Por qué importa.** Es un ejercicio de colas, idempotencia y rate limiting hacia terceros.
- **Decisiones principales**: API interna que valida y encola; colas separadas por canal (push, email, SMS) para que un proveedor lento no bloquee a los demás (bulkhead); workers que aplican preferencias, plantillas y límites por usuario; reintentos con backoff y DLQ; clave de idempotencia por notificación; registro de estado para auditoría; prioridades (un código de verificación no espera detrás de una campaña de marketing).
- **Trampa típica**: enviar directamente desde el servicio que genera el evento (si el proveedor tarda, ese servicio se degrada) o no limitar la tasa hacia el proveedor y quedar bloqueado.

**Lo que te preguntan.**
- *"¿Cómo envías 10 millones de notificaciones de una campaña sin afectar a las transaccionales?"* Cola de baja prioridad separada, consumo limitado, y capacidad reservada para la cola transaccional.

**Dónde estudiarlo.**
- [ByteByteGo: Design a notification system](https://bytebytego.com/courses/system-design-interview/design-a-notification-system) (de pago, con capítulos gratis): capítulo del libro con componentes, reintentos y preferencias.

---

### Uber / servicio de proximidad `Senior`

**Qué es.** Encontrar conductores cercanos a un pasajero y emparejarlos. Requisitos clave: los conductores envían su posición cada pocos segundos (escrituras masivas de datos efímeros), búsqueda de cercanos en < 1 s, un conductor no puede recibir dos viajes a la vez, consistencia fuerte en el emparejamiento y eventual en las posiciones.

**Por qué importa.** Introduce indexación geoespacial y datos de altísima frecuencia de escritura.
- **Decisiones principales**: índice espacial (geohash, quadtree o celdas hexagonales H3) para buscar en celdas vecinas; posiciones en memoria (Redis GEO o un servicio en memoria particionado por región/celda), sin guardar cada actualización en la base de datos principal; emparejamiento con un lock o reserva con expiración sobre el conductor para que no reciba dos ofertas; particionado geográfico por ciudad o región.
- **Trampa típica**: guardar cada actualización de posición en Postgres con un índice tradicional, o hacer `SELECT ... ORDER BY distancia` sobre todos los conductores.

**Lo que te preguntan.**
- *"¿Geohash o quadtree?"* Geohash es sencillo de guardar y consultar por prefijo; el quadtree se adapta a la densidad (más subdivisión en el centro de la ciudad). Para datos que cambian cada segundo, celdas fijas (geohash o H3) en memoria suelen ser más prácticas.

**Dónde estudiarlo.**
- [Hello Interview: Design Uber](https://www.hellointerview.com/learn/system-design/problem-breakdowns/uber) (gratis): índices geoespaciales, actualizaciones de posición y emparejamiento consistente.
- [ByteByteGo: Proximity service](https://bytebytego.com/courses/system-design-interview/proximity-service) (de pago, con capítulos gratis): geohash, quadtree y comparación de opciones.
- [H3](https://h3geo.org/) (gratis): el sistema de índice hexagonal que publicó Uber.

---

### Almacenamiento tipo Dropbox / Google Drive `Senior`

**Qué es.** Subir, descargar y sincronizar ficheros entre dispositivos, con compartición y versiones. Requisitos clave: ficheros de hasta varios GB, subidas reanudables, sincronización rápida de cambios, durabilidad muy alta, gestión de conflictos cuando dos dispositivos editan a la vez.

**Por qué importa.** Separa claramente **metadatos** (base de datos) y **bloques** (object storage).
- **Decisiones principales**: dividir ficheros en bloques (Dropbox usa bloques de 4 MB identificados por su hash SHA-256); subir solo los bloques que cambian y deduplicar por hash; subida directa a object storage con URLs prefirmadas; base de datos de metadatos con la lista de bloques de cada versión; notificaciones de cambios a los otros dispositivos (long polling o WebSocket) y sincronización por cursor; conflictos resueltos creando una "copia en conflicto" en lugar de sobrescribir.
- **Trampa típica**: pasar los bytes de los ficheros por tus servidores de aplicación, o subir el fichero entero cada vez que cambia una línea.

**Lo que te preguntan.**
- *"¿Cómo sincronizas un fichero de 2 GB en el que cambió un párrafo?"* Troceado en bloques, comparación de hashes y subida solo de los bloques distintos.

**Dónde estudiarlo.**
- [Hello Interview: Design Dropbox](https://www.hellointerview.com/learn/system-design/problem-breakdowns/dropbox) (gratis): metadatos vs bloques, URLs prefirmadas y sincronización.
- [ByteByteGo: Design Google Drive](https://bytebytego.com/courses/system-design-interview/design-google-drive) (de pago, con capítulos gratis): capítulo del libro.
- [Dropbox: Streaming file synchronization](https://dropbox.tech/infrastructure/streaming-file-synchronization) (gratis): bloques, *blocklists* y cómo aceleraron la sincronización.

---

### Top-K y contador distribuido `Senior`

**Qué es.** Calcular los K elementos más frecuentes (vídeos más vistos, hashtags del momento) o contar eventos (vistas, clics) a gran escala, en ventanas de tiempo (última hora, último día). Requisitos clave: millones de eventos por segundo, resultados con pocos segundos o minutos de retraso, decidir si hace falta exactitud o basta aproximación.

**Por qué importa.** Obliga a elegir entre exactitud, latencia y coste.
- **Decisiones principales**: ingesta a un stream (Kafka) particionado por id del elemento; agregación por ventanas en procesadores de streams (Flink o consumidores propios) con contadores en memoria que se vuelcan periódicamente; para aproximado barato, estructuras probabilísticas (Count-Min Sketch para frecuencias, HyperLogLog para únicos) y un heap de tamaño K por partición que se fusiona al final; para exacto, recuento por lotes (batch) que corrige al aproximado; leaderboards con sorted sets de Redis cuando el número de elementos es manejable.
- **Trampa típica**: incrementar una fila de base de datos por cada evento (contención brutal en elementos virales), o no preguntar si el resultado tiene que ser exacto.

**Lo que te preguntan.**
- *"¿Cómo cuentas usuarios únicos al día con poca memoria?"* HyperLogLog: unos KB por contador con ~1 % de error.

**Dónde estudiarlo.**
- [Hello Interview: Top-K](https://www.hellointerview.com/learn/system-design/problem-breakdowns/top-k) (gratis): ventanas, agregación en streams y opciones exactas vs aproximadas.
- [ByteByteGo: Ad click event aggregation](https://bytebytego.com/courses/system-design-interview/ad-click-event-aggregation) (de pago, con capítulos gratis): agregación de eventos a gran escala con exactitud.
- [Redis: HyperLogLog](https://redis.io/docs/latest/develop/data-types/probabilistic/hyperloglogs/) y [Count-Min Sketch](https://redis.io/docs/latest/develop/data-types/probabilistic/count-min-sketch/) (gratis): las estructuras probabilísticas listas para usar.

---

### Web crawler `Mid`

**Qué es.** Descargar y procesar miles de millones de páginas web: partir de URLs semilla, descargar, extraer enlaces, encolarlos y repetir. Requisitos clave: alto throughput, cortesía (respetar `robots.txt` y no saturar un mismo dominio), tolerancia a fallos, evitar duplicados y trampas (calendarios infinitos).

**Por qué importa.** Es un problema de colas, deduplicación y control de tasa por dominio.
- **Decisiones principales**: *URL frontier* con colas por dominio para aplicar cortesía y prioridades; workers sin estado que descargan y guardan el HTML en object storage; extracción de enlaces en una etapa separada; deduplicación de URLs (normalización + Bloom filter o almacén clave-valor) y de contenido (hash); caché de DNS; reintentos con backoff y DLQ; límite de profundidad para evitar trampas.
- **Trampa típica**: una sola cola global (un dominio lento o con muchas URLs bloquea al resto o recibe miles de peticiones por segundo) o hacer todo en un solo paso, de forma que un fallo en el parseo obliga a descargar otra vez.

**Lo que te preguntan.**
- *"¿Cómo evitas descargar dos veces la misma página?"* Normalizar la URL y consultar un Bloom filter o un set distribuido antes de encolar; además, hash del contenido para detectar páginas idénticas con distinta URL.

**Dónde estudiarlo.**
- [Hello Interview: Web crawler](https://www.hellointerview.com/learn/system-design/problem-breakdowns/web-crawler) (gratis): etapas, cortesía y tolerancia a fallos.
- [ByteByteGo: Design a web crawler](https://bytebytego.com/courses/system-design-interview/design-a-web-crawler) (de pago, con capítulos gratis): capítulo del libro con el URL frontier.

---

### Sistema de pagos `Senior`

**Qué es.** Procesar cobros a través de un proveedor (PSP, como Stripe o Adyen), registrar el dinero en un libro contable y conciliar con el proveedor y el banco. Requisitos clave: nunca cobrar dos veces ni perder un cobro, exactitud contable, auditoría completa, resistencia a fallos del proveedor y a respuestas que no llegan.

**Por qué importa.** Aquí la consistencia y la idempotencia no son opcionales.
- **Decisiones principales**: clave de idempotencia de extremo a extremo (cliente → tu servicio → PSP); máquina de estados explícita del pago (`created`, `pending`, `succeeded`, `failed`) con transiciones validadas; **libro contable de doble entrada** inmutable (append-only, cada movimiento con su contrapartida, la suma siempre cero); webhooks del PSP procesados de forma idempotente; **conciliación** periódica con los informes del proveedor para detectar discrepancias; cantidades en enteros (céntimos) o decimales, nunca en coma flotante; outbox para publicar eventos.
- **Trampa típica**: tratar un timeout del PSP como fallo y reintentar sin clave de idempotencia (doble cobro), o actualizar un campo `saldo` en lugar de registrar movimientos.

**Lo que te preguntan.**
- *"El PSP no responde: ¿se cobró o no?"* Estado desconocido: el pago queda `pending`, se consulta al PSP con la misma clave de idempotencia o se espera al webhook, y la conciliación lo confirma.

**Dónde estudiarlo.**
- [Hello Interview: Payment system](https://www.hellointerview.com/learn/system-design/problem-breakdowns/payment-system) (de pago, solo la introducción es gratis): solución completa con deep dives de durabilidad, auditoría y seguridad transaccional.
- [ByteByteGo: Payment system](https://bytebytego.com/courses/system-design-interview/payment-system) (de pago): capítulo del volumen 2 de Alex Xu, con libro contable y conciliación.
- [Stripe: Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency) (gratis): la base para no cobrar dos veces.
