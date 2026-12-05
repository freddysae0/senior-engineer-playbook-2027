# 10 · Stateless, stateful y escalado horizontal

Escalar un backend casi siempre se reduce a una pregunta: ¿dónde vive el estado? Si cualquier instancia puede atender cualquier petición, añadir máquinas es fácil. Si no, cada máquina nueva trae un problema. Este archivo cubre lo que se pregunta en una entrevista de backend; el diseño a gran escala está en [06-system-design](../06-system-design/).

---

### Stateless frente a stateful `Junior`

**Qué es.** Un servicio **stateless** no guarda nada entre peticiones en su memoria local: todo lo que necesita viene en la petición (un token) o en un almacén compartido (base de datos, Redis, S3). Un servicio **stateful** guarda estado en el propio proceso: sesiones en memoria, conexiones WebSocket, partidas en curso, ficheros subidos al disco local.

**Por qué importa.** Con servicios *stateless* puedes añadir o quitar instancias, reiniciarlas y desplegar sin perder nada: el balanceador manda cada petición a cualquiera. Con estado en memoria, un reinicio o un despliegue lo borra, y escalar exige que cada usuario vuelva siempre a la misma instancia. El estado no desaparece: se mueve a un sitio diseñado para guardarlo. Algunos sistemas son *stateful* por naturaleza (tiempo real, juegos, colaboración); ahí la decisión es cómo particionarlo.

**Cómo reconocerlo en el código.** Variables globales tipo `const rooms = new Map()` o `sessions = {}` en el proceso web; ficheros escritos en `/tmp` o `./uploads` que otra petición leerá después; `setTimeout` para acciones de negocio que deben ocurrir aunque el proceso se reinicie.

**Lo que te preguntan.**
- *"¿Qué significa que una API sea stateless?"* Que cada petición lleva todo lo necesario para procesarla y ninguna instancia depende de lo que pasó en peticiones anteriores en esa misma instancia.
- *"Subimos fotos al disco del servidor y, tras añadir una segunda instancia, la mitad de las fotos dan 404. ¿Por qué?"* Cada instancia tiene su disco. Los ficheros van a un almacenamiento compartido (S3 o equivalente).

**Dónde estudiarlo.**
- [The Twelve-Factor App: Processes](https://12factor.net/processes): el principio de procesos sin estado y "nada compartido", en una página. También [en español](https://12factor.net/es/).

---

### Sesiones al escalar horizontalmente `Mid`

**Qué es.** Tres formas de que la sesión sobreviva cuando hay varias instancias: **sesiones pegajosas** (*sticky sessions*: el balanceador manda siempre al mismo usuario a la misma instancia), **almacén de sesiones compartido** (Redis o base de datos) o **tokens autocontenidos** (JWT, el estado viaja con el cliente).

**Por qué importa.** Las sesiones pegajosas son un parche: si esa instancia cae o se despliega, el usuario pierde la sesión, y la carga se reparte peor. El almacén compartido es la opción más común: las instancias son intercambiables y la sesión se puede revocar. Los JWT evitan el almacén pero complican la revocación (ver [04-autenticacion-y-autorizacion.md](04-autenticacion-y-autorizacion.md)).

**Cómo reconocerlo en el código.** `express-session` con `RedisStore`, `SESSION_ENGINE` de Django apuntando a caché o base de datos, configuración de afinidad (*cookie-based affinity*) en el balanceador.

**Lo que te preguntan.**
- *"Pasamos de 1 a 3 servidores y los usuarios pierden la sesión al azar. ¿Por qué?"* Las sesiones estaban en memoria del proceso. Moverlas a Redis (o similar) para que cualquier instancia las lea.

**Dónde estudiarlo.**
- [OWASP: Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html): almacenamiento, caducidad y rotación de sesiones, también en arquitecturas distribuidas.

---

### Estado en memoria y afinidad: cuándo es la decisión correcta `Senior`

**Qué es.** Hay sistemas en los que guardar el estado en memoria es lo correcto: un servidor de juego, una sala de chat, un documento colaborativo. El proceso es el árbitro único de esa unidad (la partida, la sala) y responde en microsegundos. Escalar significa **particionar**: todas las conexiones de una misma unidad tienen que llegar al mismo proceso (*sharding* por clave, normalmente con *hash* consistente), y el resto del sistema sigue siendo *stateless*.

**Por qué importa.** Es donde se distingue a quien repite "más servidores" de quien entiende el problema. Lo que tienes que saber contar:
- **Afinidad por clave**: para enrutar, la clave (id de sala) tiene que estar en algo que el balanceador lea, como la URL de conexión, no dentro del primer mensaje.
- **Supervivencia**: un *snapshot* serializable del estado en un almacén externo (Redis para el estado vivo, una base de datos para el histórico) para que un despliegue o una caída no borren las partidas.
- **Temporizadores**: si la lógica depende de `setTimeout` en memoria, al mover la sala a otra instancia hay que reconstruirlos desde plazos absolutos guardados.
- **Reconexión masiva**: tras una caída, todos los clientes reconectan a la vez; *backoff* con *jitter* en el cliente.
- **Escala real**: 10 000 usuarios concurrentes con mensajes pequeños a ritmo humano caben en una máquina (el límite son descriptores de fichero y memoria por conexión, no CPU); el problema a esa escala es el punto único de fallo. A un millón ya necesitas particionar.

**Cómo reconocerlo en el código.** Un `Map` de salas en el proceso; *heartbeats* que recorren todas las conexiones; manejadores de `SIGTERM` que vuelcan estado antes de salir; configuración de *hash* consistente en el proxy.

**Lo que te preguntan.**
- *"Un juego multijugador por turnos guarda cada partida en memoria de un único proceso Node. ¿Qué pasa con 10 000 usuarios concurrentes? ¿Y con un millón?"* Con 10 000 aguanta una máquina si revisas límites de conexiones; los riesgos reales son que una excepción no capturada tumbe el proceso con todas las partidas y que cada despliegue las borre. Con un millón: particionar por id de partida con afinidad, persistir el estado vivo, reconstruir temporizadores y planificar la reconexión masiva. El detalle de esta pregunta está en [06-system-design](../06-system-design/).
- *"¿Partirías ese juego en microservicios?"* No el motor de reglas: la partida es una unidad de consistencia y su árbitro debe ser uno. Se separa por responsabilidad y perfil de escala (*gateway* de conexiones, histórico y estadísticas, administración). Con poco tráfico, un monolito modular.
- *"Hoy no se guarda nada y cada reinicio borra las partidas. ¿Primeros pasos para persistir?"* Separar estado vivo (se escribe en cada jugada, caduca) de histórico (se escribe una vez, se consulta). Hacer el estado serializable con un esquema versionado, guardarlo tras cada cambio sin bloquear la respuesta, cargarlo bajo demanda y volcarlo en el apagado limpio.

**Dónde estudiarlo.**
- [Martin Fowler: Patterns of Distributed Systems](https://martinfowler.com/articles/patterns-of-distributed-systems/): catálogo de patrones (líder y seguidores, particiones, *leases*) para razonar sobre estado distribuido.
- [Nginx: Using nginx as HTTP load balancer](https://nginx.org/en/docs/http/load_balancing.html): incluye la persistencia de sesión y el balanceo por *hash*.
- [Designing Data-Intensive Applications](https://dataintensive.net/): los capítulos de particionado y replicación son la base teórica (de pago).
