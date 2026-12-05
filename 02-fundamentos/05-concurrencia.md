# 05 · Concurrencia

Los bugs de concurrencia son los que la IA introduce con más facilidad y los que peor se ven en una revisión rápida: el código parece correcto, pasa los tests y falla una vez de cada mil en producción, con carga. Leer código concurrente exige preguntarse en cada línea "¿qué pasa si otro hilo, otra petición u otro worker hace esto mismo a la vez?".

---

### Concurrencia frente a paralelismo `Junior`

**Qué es.** Concurrencia es estructurar un programa para gestionar varias tareas que progresan de forma intercalada (por ejemplo, mil peticiones esperando a la base de datos). Paralelismo es ejecutar varias cosas literalmente al mismo tiempo en varios núcleos. Puedes tener concurrencia sin paralelismo (Node.js en un hilo) y paralelismo sin mucha concurrencia (un cálculo numérico repartido en 8 núcleos).

**Por qué importa.** Elige la herramienta: el trabajo limitado por E/S (red, disco, base de datos) se beneficia de concurrencia (async, hilos ligeros); el limitado por CPU (compresión, imágenes, cálculo) necesita paralelismo real (procesos, hilos sin GIL, *workers*). Aplicar async a un problema de CPU no lo acelera; bloquea el *event loop*.

**Cómo reconocerlo en el código.** Cálculos pesados dentro de un handler `async` de Node.js o de FastAPI: bloquean a todas las demás peticiones. `ThreadPool` en Python para trabajo de CPU (con GIL no paraleliza).

**Lo que te preguntan.**
- "¿Diferencia entre concurrencia y paralelismo?" → La frase de Rob Pike: concurrencia es *tratar* con muchas cosas a la vez; paralelismo es *hacer* muchas cosas a la vez. Pon un ejemplo de cada una.

**Dónde estudiarlo.**
- [Concurrency is not Parallelism (Rob Pike, blog de Go)](https://go.dev/blog/waza-talk): la charla de referencia, con vídeo y diapositivas. (gratis)

---

### Race conditions y atomicidad `Mid`

**Qué es.** Una *race condition* ocurre cuando el resultado depende del orden en que se intercalan operaciones concurrentes. El caso típico es "leer, modificar, escribir": dos hilos leen `saldo = 100`, ambos suman 10 y ambos escriben 110; se perdió una actualización. Una operación es atómica cuando se ve como indivisible: o ha ocurrido entera o no ha ocurrido. `contador++` no es atómico en casi ningún lenguaje.

**Por qué importa.** No solo pasa con hilos: dos peticiones HTTP, dos instancias de un servicio o dos workers de una cola compiten igual por la misma fila de la base de datos. La solución se elige según dónde viva el estado: operaciones atómicas de la CPU (`AtomicInteger`, `sync/atomic`), locks en memoria, actualizaciones atómicas en SQL (`UPDATE ... SET saldo = saldo + 10`), bloqueo de filas (`SELECT ... FOR UPDATE`), control optimista con versión, o restricciones únicas en la base de datos.

**Cómo reconocerlo en el código.**

```python
# Race condition: dos peticiones simultáneas venden la misma última unidad
producto = db.get(id)
if producto.stock > 0:
    producto.stock -= 1
    db.save(producto)

# Atómico en la base de datos: la condición y el cambio van juntos
filas = db.execute(
    "UPDATE productos SET stock = stock - 1 WHERE id = %s AND stock > 0", [id])
if filas == 0:
    raise SinStock()
```

Otras señales: comprobar si existe y luego crear (*check-then-act*) sin restricción única; cachés en memoria compartidas entre hilos sin protección; variables globales mutables en servidores multihilo.

**Lo que te preguntan.**
- "¿Cómo evitas vender más stock del que hay?" → Actualización condicional atómica, bloqueo de fila o control optimista; explica el trade-off de cada una bajo contención alta.
- "¿Qué es un nivel de aislamiento?" → Cuánto ven las transacciones de los cambios de otras (*read committed*, *repeatable read*, *serializable*) y qué anomalías permite cada uno.

**Dónde estudiarlo.**
- [PostgreSQL: Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html): los niveles de aislamiento y sus anomalías, explicados con precisión. (gratis)
- [Designing Data-Intensive Applications (Martin Kleppmann)](https://dataintensive.net/): el capítulo de transacciones es la mejor explicación de *lost updates*, *write skew* y aislamiento. (de pago)

---

### Locks, deadlocks y otras primitivas `Mid`

**Qué es.** Un *lock* o *mutex* garantiza que solo un hilo a la vez ejecuta una sección crítica. Un *deadlock* (interbloqueo) ocurre cuando dos o más hilos esperan cada uno un recurso que tiene otro: A tiene X y espera Y; B tiene Y y espera X. Otras primitivas: semáforos (limitan a N accesos simultáneos), variables de condición, locks de lectura/escritura y canales (Go) que comunican en lugar de compartir memoria.

**Por qué importa.** Los locks resuelven *races* pero traen contención (el sistema se serializa) y riesgo de deadlock. Las reglas prácticas: secciones críticas pequeñas, adquirir varios locks siempre en el mismo orden, timeouts al esperar y no hacer E/S lenta con un lock tomado. En bases de datos pasa igual: dos transacciones que actualizan las mismas filas en orden distinto se interbloquean, y Postgres aborta una de ellas.

**Cómo reconocerlo en el código.** Llamadas de red dentro de un bloque `synchronized` o `with lock:`; locks anidados adquiridos en distinto orden en distintas funciones; locks distribuidos (Redis, por ejemplo) sin expiración ni *fencing token*.

**Lo que te preguntan.**
- "¿Cuáles son las condiciones para un deadlock?" → Exclusión mutua, retener y esperar, no expropiación y espera circular (condiciones de Coffman). Romper una lo evita; lo habitual es el orden global de locks.
- "¿Mutex o semáforo?" → Mutex para exclusión de uno; semáforo para limitar concurrencia a N (por ejemplo, conexiones a un servicio externo).

**Dónde estudiarlo.**
- [The Little Book of Semaphores (Allen Downey)](https://greenteapress.com/wp/semaphores/): problemas clásicos de sincronización resueltos paso a paso. (gratis)
- [The Rust Book: Fearless Concurrency](https://doc.rust-lang.org/book/ch16-00-concurrency.html): cómo un sistema de tipos impide *data races* en compilación; buena lectura aunque no uses Rust. (gratis)
- [The Go Memory Model](https://go.dev/ref/mem): qué garantiza un lenguaje sobre la visibilidad de escrituras entre goroutines. Avanzado. (gratis)

---

### El event loop de JavaScript y Node.js `Mid`

**Qué es.** JavaScript ejecuta tu código en un solo hilo. El *event loop* va sacando trabajo de colas: tras cada tarea (un callback de temporizador, un evento de E/S) vacía la cola de microtareas (callbacks de promesas, `queueMicrotask`) antes de seguir. En Node.js, la E/S la hace libuv por debajo (con el sistema operativo y un pool de hilos) y avisa al loop cuando termina. Nada se ejecuta en paralelo con tu código salvo que uses *worker threads*.

**Por qué importa.** Un solo cálculo síncrono largo (un `JSON.parse` de 200 MB, un bucle pesado, una regex catastrófica) congela todas las peticiones del servidor o la interfaz del navegador. Entender el orden de ejecución (síncrono → microtareas → siguiente tarea) explica bugs de "esto se ejecuta antes de lo que pensaba".

**Cómo reconocerlo en el código.** Funciones `*Sync` (`readFileSync`, `execSync`) en código de servidor; bucles grandes sin troceo; promesas creadas sin `await` ni `.catch()` (errores perdidos, *unhandled rejection*).

**Lo que te preguntan.**
- "¿En qué orden se imprimen `setTimeout(0)`, `Promise.resolve().then()` y un `console.log` síncrono?" → Síncrono, luego la promesa (microtarea), luego el timeout (tarea).
- "¿Por qué Node aguanta miles de conexiones con un hilo?" → Porque casi todo es espera de E/S, que no ocupa el hilo; el loop solo ejecuta callbacks cortos.

**Dónde estudiarlo.**
- [Node.js: The Node.js Event Loop](https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick): fases del loop, `setImmediate` y `process.nextTick`, en la documentación oficial. (gratis)
- [MDN: JavaScript execution model](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model): agentes, pila, colas de tareas y microtareas, explicado con rigor. (gratis)
- [Jake Archibald: Tasks, microtasks, queues and schedules](https://jakearchibald.com/2015/tasks-microtasks-queues-and-schedules/): artículo interactivo que muestra el orden paso a paso. (gratis)
- [Philip Roberts: What the heck is the event loop anyway? (JSConf EU)](https://www.youtube.com/watch?v=8aGhZQkoFbQ): la charla visual más vista sobre el tema. (gratis)

---

### Promesas y async/await `Junior`

**Qué es.** Una promesa (o *future*) representa un resultado que llegará más tarde: pendiente, cumplida o rechazada. `async/await` es azúcar sintáctico para escribir código asíncrono con aspecto secuencial: `await` suspende la función hasta que la promesa se resuelve, sin bloquear el hilo. Existe en JS, Python (`asyncio`), C#, Rust y Kotlin (con matices).

**Por qué importa.** Es fácil escribir código asíncrono que funciona pero es lento o pierde errores. Las dos decisiones que revisas siempre: ¿estas operaciones pueden ir en paralelo? ¿Qué pasa si una falla?

**Cómo reconocerlo en el código.**

```js
// Secuencial sin necesidad: tarda la suma de las tres
const user = await getUser(id);
const orders = await getOrders(id);
const prefs = await getPrefs(id);

// En paralelo: tarda lo que la más lenta
const [user2, orders2, prefs2] = await Promise.all([
  getUser(id), getOrders(id), getPrefs(id),
]);
```

Otras señales: `await` dentro de un `for` sobre cientos de elementos (en serie) o, al revés, `Promise.all` sobre 10.000 elementos (satura el servicio de destino; hace falta limitar concurrencia); `forEach` con callback `async` (no espera a nada); promesas sin `await` ni manejo de error.

**Lo que te preguntan.**
- "¿Diferencia entre `Promise.all`, `allSettled`, `race` y `any`?" → `all` falla al primer rechazo; `allSettled` espera a todas y te da cada resultado; `race` se queda con la primera que termine; `any` con la primera que se cumpla.
- "¿`async` hace que el código sea paralelo?" → No: permite que el hilo haga otras cosas mientras espera E/S.

**Dónde estudiarlo.**
- [MDN: Using promises](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises): guía oficial con encadenamiento, errores y composición. (gratis)
- [Jake Archibald: el event loop del navegador (JSConf)](https://www.youtube.com/watch?v=cCOL7MC4Pl0): cómo encajan tareas, microtareas y renderizado en el navegador. (gratis)

---

### Idempotencia `Senior`

**Qué es.** Una operación es idempotente si ejecutarla varias veces tiene el mismo efecto que ejecutarla una. `GET`, `PUT` y `DELETE` son idempotentes por definición en HTTP; `POST` no. Para operaciones no idempotentes (cobrar, enviar un email) se usa una clave de idempotencia: el cliente manda un identificador único y el servidor guarda el resultado de la primera ejecución para devolverlo en los reintentos.

**Por qué importa.** En sistemas distribuidos los mensajes se duplican y los reintentos son inevitables: el cliente no sabe si una petición que hizo *timeout* llegó o no. Las colas suelen garantizar entrega "al menos una vez", así que los consumidores deben tolerar duplicados. Sin idempotencia, cada reintento puede cobrar dos veces o crear dos pedidos. Es una de las primeras cosas que debes buscar al revisar código que integra pagos, webhooks o colas.

**Cómo reconocerlo en el código.** Reintentos automáticos (librerías HTTP, SDKs, colas) sobre operaciones que crean cosas; handlers de webhooks que no guardan el ID del evento procesado; `INSERT` sin restricción única sobre una clave natural.

**Lo que te preguntan.**
- "¿Cómo garantizas que un pago no se cobra dos veces si el cliente reintenta?" → Clave de idempotencia enviada por el cliente, guardada con restricción única junto al resultado; los reintentos devuelven la respuesta guardada.
- "¿Exactly-once existe?" → La entrega exactamente una vez no está garantizada en general; se consigue el efecto con entrega al menos una vez más procesamiento idempotente.

**Dónde estudiarlo.**
- [Stripe: Designing robust and predictable APIs with idempotency](https://stripe.com/blog/idempotency): el artículo de referencia sobre claves de idempotencia y reintentos. (gratis)
- [Designing Data-Intensive Applications](https://dataintensive.net/): capítulos de sistemas distribuidos y procesamiento de flujos, con la discusión de "exactly-once". (de pago)
