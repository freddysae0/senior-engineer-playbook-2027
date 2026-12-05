# 05 · Sistemas con estado en tiempo real

La mayoría de guías de system design asumen servicios stateless detrás de un balanceador. Chats, juegos multijugador, editores colaborativos o subastas en directo rompen esa suposición: el estado vive en memoria, cerca de las conexiones, y todos los participantes de una misma "sala" tienen que llegar al nodo que lo tiene. Es una de las áreas donde más se nota la diferencia entre saber pedir código a una IA y saber diseñar.

---

### Conexiones WebSocket a escala `Senior`

**Qué es.** WebSocket (RFC 6455) es una conexión bidireccional y persistente sobre TCP que empieza como una petición HTTP con `Upgrade`. Alternativas: *Server-Sent Events* (solo servidor → cliente, sobre HTTP normal), *long polling* (compatible con todo, más costoso) y WebTransport (sobre HTTP/3, todavía con soporte desigual).

**Por qué importa.** Una conexión persistente cambia las reglas del escalado:
- **Memoria y descriptores**: cada conexión ocupa memoria y un descriptor de fichero; un servidor bien configurado aguanta decenas o cientos de miles, pero hay que subir límites del sistema operativo y vigilar la memoria por conexión.
- **Balanceo**: el balanceador reparte en la conexión, no en cada mensaje. Una instancia nueva no recibe carga hasta que llegan conexiones nuevas, y una que se reinicia expulsa a todos sus clientes a la vez.
- **Despliegues**: hay que drenar conexiones de forma gradual (avisar al cliente para que reconecte a otra instancia) en lugar de matar el proceso.
- **Fan-out**: un mensaje a una sala tiene que llegar a conexiones que pueden estar en otros nodos; necesitas enrutado por sala o un bus (pub/sub de Redis/Valkey, NATS).
- **Separar capas**: es común dividir *gateways* de conexión (mantienen sockets, sin lógica) de los servidores que tienen el estado de la sala.

**Cómo reconocerlo en el código.** Servidores de WebSocket (`ws`, Socket.IO, Phoenix Channels, SignalR), heartbeats y `ping/pong`, lógica de reconexión en el cliente, suscripciones a canales de pub/sub. Señal de alarma: un `Map` global de conexiones en un servicio que se despliega con varias réplicas sin enrutado ni bus.

**Lo que te preguntan.**
- *"¿WebSocket, SSE o polling para notificaciones en vivo?"* SSE si solo empuja el servidor (más simple, funciona con HTTP/2 y proxies); WebSocket si el cliente también envía con frecuencia (chat, juego).
- *"¿Cómo envías un mensaje a un usuario conectado a otro servidor?"* Registro de "usuario → gateway" (en Redis o similar) y envío dirigido, o pub/sub por canal de usuario o sala.

**Dónde estudiarlo.**
- [RFC 6455: The WebSocket Protocol](https://datatracker.ietf.org/doc/html/rfc6455) (gratis): la especificación, útil para entender el handshake y los frames de control.
- [Hello Interview: Real-time updates pattern](https://www.hellointerview.com/learn/system-design/patterns/realtime-updates) (gratis): polling, SSE y WebSocket comparados, y cómo enrutar mensajes entre servidores.
- [Slack: Real-time Messaging](https://slack.engineering/real-time-messaging/) (gratis): gateways con estado, channel servers y anillo de hash consistente en producción.

---

### Afinidad y sharding por sala o entidad `Senior`

**Qué es.** Asignar cada entidad con estado (una sala, una partida, un documento, un canal) a un único nodo propietario, y hacer que todo el tráfico de esa entidad llegue a ese nodo. El nodo mantiene el estado en memoria y procesa los eventos en orden, sin locks distribuidos.

**Por qué importa.** Es el patrón que usan Discord (un proceso por servidor de chat, localizado con un anillo de hash), Slack (channel servers) y Figma (un proceso por documento). Ventajas: latencia mínima, orden natural, lógica sencilla. Retos:
- **Enrutado**: la clave de la entidad tiene que estar visible para el balanceador, normalmente en la URL (`/rooms/{roomId}/ws`), y el balanceador hace hash consistente sobre ella. Si va dentro del primer mensaje, el gateway tiene que leerlo y reenviar.
- **Descubrimiento**: alternativa al hash: un directorio (en Redis o en un servicio de consenso) que dice qué nodo tiene cada sala.
- **Fallo del nodo**: sus salas se reasignan; el nuevo propietario tiene que reconstruir el estado (snapshot + log de eventos).
- **Entidades calientes**: una sala enorme no se puede repartir entre nodos sin perder la ventaja; se limita su tamaño o se divide el fan-out.

**Cómo reconocerlo en el código.** El id de la entidad en la ruta del WebSocket, configuración de hash por ruta o cabecera en el balanceador, un "room manager" en cada nodo, procesos o actores por entidad.

**Lo que te preguntan.**
- *"Dos jugadores de la misma partida acaban en servidores distintos. ¿Cómo lo evitas?"* Id de partida en la URL y hash consistente en el balanceador, o un directorio de propietarios con redirección.

**Dónde estudiarlo.**
- [How Discord scaled Elixir to 5,000,000 concurrent users](https://discord.com/blog/how-discord-scaled-elixir-to-5-000-000-concurrent-users) (gratis): procesos por guild y por sesión, anillo de hash y fan-out entre nodos.
- [How Figma's multiplayer technology works](https://www.figma.com/blog/how-figmas-multiplayer-technology-works/) (gratis): servidor autoritativo con un proceso por documento.
- [Figma: Making multiplayer more reliable](https://www.figma.com/blog/making-multiplayer-more-reliable/) (gratis): cómo añadieron un log de cambios para no perder estado cuando cae el proceso de un documento.

---

### Timers distribuidos `Senior`

**Qué es.** Acciones que tienen que ocurrir en un momento futuro: el turno de un jugador caduca a los 30 segundos, una reserva se libera a los 10 minutos, un recordatorio se envía mañana. En un solo proceso es un `setTimeout`; en un sistema distribuido, ese timer muere si el proceso muere.

**Por qué importa.** Opciones, de más simple a más robusta:
- **Timer en memoria del nodo propietario** + deadline persistido junto al estado: si el nodo cae, el nuevo propietario lee el deadline y re-arma el timer (o lo ejecuta si ya venció).
- **Cola con retraso** (mensajes con *delay* en SQS, colas diferidas): bueno para plazos cortos.
- **Sorted set por tiempo** en Redis/Valkey o tabla indexada por `run_at` que un *poller* revisa: escala bien para millones de timers.
- **Durable execution** (Temporal) o alarmas de actores (las *alarms* de Durable Objects, los *reminders* de Orleans): el sistema garantiza que el timer sobrevive.

Detalles senior: el timer puede dispararse dos veces o tarde, así que el manejador tiene que ser idempotente y comprobar que el estado sigue siendo el esperado ("¿sigue siendo el turno 14?"). No uses el reloj del cliente como autoridad.

**Cómo reconocerlo en el código.** `setTimeout`/`asyncio.sleep` para lógica de negocio en servicios con varias réplicas (señal de alarma), columnas `expires_at`, `ZADD` con timestamp como score, workflows con `sleep` durable.

**Lo que te preguntan.**
- *"¿Cómo implementas el temporizador de turno si el servidor puede reiniciarse?"* Deadline guardado con el estado de la partida, timer local en el propietario, re-armado al recuperar, y manejador idempotente que verifica el número de turno.

**Dónde estudiarlo.**
- [Redis: sorted sets](https://redis.io/docs/latest/develop/data-types/sorted-sets/) (gratis): la estructura que se usa para colas de timers por tiempo y para leaderboards.
- [Temporal: documentación](https://docs.temporal.io/) (gratis): timers duraderos que sobreviven a reinicios.

---

### Reconexión masiva `Senior`

**Qué es.** Cuando cae un nodo de WebSocket, se despliega una versión nueva o se recupera la red, todos sus clientes intentan reconectar a la vez. Es un *thundering herd* aplicado a conexiones.

**Por qué importa.** Un nodo con 100.000 conexiones que cae manda 100.000 handshakes (TLS incluido, que es caro en CPU) y 100.000 cargas de estado inicial a los nodos restantes en segundos, y puede tumbarlos en cadena. Mitigaciones:
- **Cliente**: backoff exponencial con jitter desde el primer intento, también tras un cierre limpio.
- **Servidor**: admisión gradual de conexiones (rate limit de handshakes), respuestas que indican cuándo reintentar.
- **Despliegues**: drenar por lotes y pedir a los clientes que reconecten repartidos en una ventana de tiempo.
- **Reanudación barata**: el cliente envía el último evento que vio y recibe solo el delta, en lugar del estado completo.
- **Capacidad de reserva**: los demás nodos deben poder absorber la carga de uno caído.

**Cómo reconocerlo en el código.** Reconexión con intervalo fijo (`setInterval(connect, 1000)`) es la señal clásica de problema; también la ausencia de un "último id visto" en el protocolo.

**Lo que te preguntan.**
- *"Despliegas el servicio de chat y la latencia se dispara durante 5 minutos. ¿Por qué?"* Reconexión simultánea de todos los clientes del nodo reiniciado; solución con drenado gradual, jitter y reanudación por delta.

**Dónde estudiarlo.**
- [AWS Builders' Library: Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) (gratis): el razonamiento de jitter, aplicable tal cual a reconexiones.
- [Marc Brooker: Metastability and distributed systems](https://brooker.co.za/blog/2021/05/24/metastable.html) (gratis): por qué estas oleadas pueden mantener un sistema caído.

---

### Actores con estado: Durable Objects y Orleans `Senior`

**Qué es.** El modelo de actores encapsula estado y comportamiento en una entidad que procesa mensajes de uno en uno. Las plataformas modernas lo ofrecen como servicio:
- **Cloudflare Durable Objects**: cada objeto tiene un id único en el mundo, se ejecuta en un solo hilo en un único lugar, tiene almacenamiento propio transaccional, puede mantener WebSockets (con *hibernation* para no pagar mientras están inactivos) y programar *alarms*.
- **Microsoft Orleans**: "actores virtuales" (*grains*) en .NET que siempre existen conceptualmente; el runtime los activa en algún nodo del clúster cuando reciben un mensaje y los desactiva cuando están inactivos.
- Otros: Akka/Pekko (JVM), procesos de Erlang/Elixir con Horde o `:pg`, Dapr actors.

**Por qué importa.** Te dan resuelto el problema de "todos los participantes deben llegar al nodo que tiene el estado": la plataforma enruta por id, garantiza un único propietario y recupera el estado tras un fallo. A cambio: dependencia de un proveedor o runtime, un actor es un cuello de botella por diseño (un hilo), y la latencia depende de dónde se colocó el actor respecto a los usuarios.

**Cómo reconocerlo en el código.** Clases que extienden `DurableObject` con `idFromName(roomId)`, interfaces `IGrainWithStringKey` en Orleans, procesos `GenServer` registrados por id.

**Lo que te preguntan.**
- *"¿Redis compartido o actores para el estado de una partida?"* Redis: cualquier nodo puede servir, pero cada jugada es un viaje de red y necesitas control de concurrencia (transacciones o scripts Lua). Actores: estado en memoria con un único escritor, más rápido y simple de razonar, pero hay que gestionar colocación y recuperación (o delegarlo en la plataforma).

**Dónde estudiarlo.**
- [Cloudflare Durable Objects: documentación](https://developers.cloudflare.com/durable-objects/) (gratis): modelo, almacenamiento, alarms y límites.
- [Durable Objects: usar WebSockets](https://developers.cloudflare.com/durable-objects/best-practices/websockets/) (gratis): WebSockets por objeto y la API de hibernación.
- [Cloudflare: Durable Objects: Easy, Fast, Correct — Choose three](https://blog.cloudflare.com/durable-objects-easy-fast-correct-choose-three/) (gratis): cómo garantizan consistencia sin sacrificar latencia.
- [Microsoft Orleans: overview](https://learn.microsoft.com/en-us/dotnet/orleans/overview) (gratis): actores virtuales, activación y ubicación de grains.

---

### Caso práctico: juego multijugador por turnos, de 10.000 a 1.000.000 de usuarios `Senior`

**Qué es.** Un juego por turnos (cartas, tablero) con salas de 2-8 jugadores. El estado de cada sala vive en memoria del servidor. Hoy tiene 10.000 usuarios registrados; el objetivo es llegar a 1.000.000. Pregunta de entrevista: ¿qué cambia?

**Por qué importa.** Obliga a juntar casi todo el capítulo: enrutado por entidad, hash consistente, timers, reconexión, estado vivo frente a histórico y cuándo dividir en servicios. La respuesta razonada:

**Con 10.000 usuarios.** Con un 10-20 % conectados a la vez son 1.000-2.000 WebSockets y unos cientos de salas: cabe de sobra en un solo proceso. Diseño: un **monolito modular** (módulos de cuentas, matchmaking, partida e historial con fronteras claras), salas en memoria, Postgres para cuentas e historial, y una segunda instancia en espera para failover. Si se cae el proceso, las partidas en curso se recuperan del log de eventos. No hace falta Redis, Kafka ni microservicios.

**Con 1.000.000 de usuarios.** Con 100.000-200.000 conexiones simultáneas y decenas de miles de salas ya necesitas varios nodos, y aparece el problema central: **todos los jugadores de una sala tienen que llegar al nodo que tiene su estado**.
1. **Sala en la URL para enrutar.** El cliente conecta a `/rooms/{roomId}/ws`. El balanceador L7 lee la ruta y hace **hash consistente** sobre `roomId` (con nodos virtuales y, si puede, carga acotada). Añadir un nodo solo mueve ~1/N de las salas. Alternativa: un directorio `roomId → nodo` y redirección.
2. **Dónde vive el estado: Redis frente a actores.** Opción A: nodos stateless y estado en Redis/Valkey; simple de escalar, pero cada jugada es un viaje de red, necesitas atomicidad (scripts Lua o transacciones) y pub/sub para avisar a los jugadores conectados en otros nodos. Opción B: un único propietario en memoria por sala (procesos propios, Orleans, Durable Objects); más rápido y con orden natural, pero hay que resolver colocación y recuperación. Para un juego por turnos ambas valen; el propietario único suele dar código más simple.
3. **Event sourcing con RNG con semilla.** Cada sala guarda un log de eventos (jugadas) y la semilla del generador aleatorio. Con eso, el estado es reproducible: si un nodo cae, otro reconstruye la partida aplicando los eventos; también sirve para auditar trampas, depurar y repetir partidas. Snapshots cada N eventos para no reprocesar todo.
4. **Timers de turno.** Deadline guardado con el estado; timer local en el nodo propietario; al recuperar la sala se re-arma. Manejador idempotente que comprueba el número de turno.
5. **Reconexión masiva.** Backoff exponencial con jitter en el cliente, drenado gradual en despliegues, admisión limitada de handshakes y reanudación por "último evento visto".
6. **Separar estado vivo de histórico.** El estado de partidas en curso es pequeño, caliente y efímero (memoria o Redis con TTL). El histórico (partidas terminadas, estadísticas, rankings) va a Postgres u object storage, escrito de forma asíncrona a través de una cola, sin bloquear el bucle de juego.
7. **Monolito modular antes que microservicios.** Lo primero que merece separarse es lo que escala distinto: la capa de conexiones (gateways) y el matchmaking, que es una cola global. El resto puede seguir siendo un despliegue hasta que el equipo o la carga lo pidan.
8. **Lo que no cambia.** Servidor autoritativo (el cliente nunca decide el resultado), rate limiting por conexión, validación de cada jugada.

**Cómo reconocerlo en el código.** `roomId` en la ruta del WebSocket, un tipo `RoomEvent` y un *reducer* `aplicar(estado, evento)`, la semilla guardada en la tabla de partidas, configuración de hash en el balanceador.

**Lo que te preguntan.**
- *"Se cae un nodo con 5.000 salas. ¿Qué ven los jugadores?"* Una desconexión breve; reconectan con jitter, el hash los manda al nuevo propietario, que reconstruye cada sala desde snapshot + eventos y re-arma los timers. Se pierde como mucho la jugada en vuelo, que el cliente reenvía con su id de idempotencia.
- *"¿Por qué no microservicios desde el principio?"* Porque con 10.000 usuarios añaden red, despliegues y fallos parciales sin resolver ningún problema real; un monolito modular se divide después por las costuras que la carga revele.

**Dónde estudiarlo.**
- [Martin Fowler: Event Sourcing](https://martinfowler.com/eaaDev/EventSourcing.html) (gratis): el patrón de reconstruir estado a partir de eventos, con sus ventajas y costes.
- [Microsoft: Event Sourcing pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing) (gratis): consideraciones prácticas (snapshots, versionado de eventos).
- [Martin Fowler: MonolithFirst](https://martinfowler.com/bliki/MonolithFirst.html) (gratis): el argumento para empezar con monolito y dividir después.
- [How Discord scaled Elixir to 5,000,000 concurrent users](https://discord.com/blog/how-discord-scaled-elixir-to-5-000-000-concurrent-users) (gratis): el mismo patrón (entidad con estado por proceso, anillo de hash) a gran escala.
