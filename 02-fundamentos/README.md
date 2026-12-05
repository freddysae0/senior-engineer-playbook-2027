# 02 · Fundamentos de computación que sigues necesitando

Si la IA escribe casi todo el código, ¿para qué estudiar estructuras de datos, cachés de CPU o TCP? Porque sin ellos no puedes juzgar lo que escribe. El agente no sabe que esa tabla tendrá 50 millones de filas, que ese endpoint recibe reintentos, que el importe no puede ir en `float` o que el `await` dentro del bucle multiplica la latencia por mil. Esta carpeta cubre los fundamentos desde ese ángulo: no para recitarlos, sino para leer un diff y ver en segundos la consulta en bucle, la *race condition* o la fecha sin zona horaria, y poder defender en una revisión o en una entrevista por qué lo cambias.

## Índice

| Archivo | Qué cubre |
|---|---|
| [01 · Complejidad y estructuras de datos](01-complejidad-y-estructuras-de-datos.md) | Big-O leído en código, arrays, hash maps, pilas y colas, árboles y B-trees, heaps, grafos, tries |
| [02 · Algoritmos y patrones](02-algoritmos-y-patrones.md) | Búsqueda binaria, ordenación, dos punteros, ventana deslizante, BFS/DFS, recursión, programación dinámica, cómo practicar |
| [03 · Entrevistas algorítmicas en 2026](03-entrevistas-algoritmicas-2026.md) | Qué sigue en Big Tech, la respuesta al *cheating* con IA, rondas con IA permitida (Meta, Google, Canva), cómo preparar |
| [04 · Cómo funciona un ordenador](04-como-funciona-un-ordenador.md) | Memoria y caché, procesos e hilos, syscalls y ficheros, latencias, la pila completa |
| [05 · Concurrencia](05-concurrencia.md) | Concurrencia frente a paralelismo, *race conditions*, locks y deadlocks, event loop, async/await, idempotencia |
| [06 · Redes](06-redes.md) | IP, TCP y UDP, DNS, TLS, HTTP/1.1, 2 y 3, qué pasa al escribir una URL, WebSockets |
| [07 · Representación de datos](07-representacion-de-datos.md) | Unicode y UTF-8, coma flotante y dinero, fechas y zonas horarias, JSON y Protobuf |
| [08 · Terminal, Linux y Git](08-terminal-linux-y-git.md) | Shell, Linux básico, Git por dentro, rebase frente a merge |
| [09 · Paradigmas y tipos](09-paradigmas-y-tipos.md) | OOP, funcional e inmutabilidad, tipado estático y dinámico, estructural y nominal, inferencia |
| [10 · Fundamentos de criptografía](10-seguridad-fundamentos.md) | Hashing frente a cifrado, simétrico frente a asimétrico |

## Si solo tienes una semana, estudia esto

1. **Día 1 · Complejidad leída en código.** Los temas de Big-O y hash maps de [01](01-complejidad-y-estructuras-de-datos.md). Abre un repositorio tuyo y busca bucles anidados y consultas dentro de bucles.
2. **Día 2 · Árboles y B-trees.** El tema de árboles de [01](01-complejidad-y-estructuras-de-datos.md) y la anatomía del índice de *Use The Index, Luke*. Ejecuta `EXPLAIN` en tres consultas reales.
3. **Día 3 · Concurrencia.** *Race conditions*, async/await e idempotencia en [05](05-concurrencia.md). Son los bugs más caros que se cuelan en código generado.
4. **Día 4 · Representación de datos.** Coma flotante y fechas en [07](07-representacion-de-datos.md). Revisa cómo guarda importes y fechas tu proyecto actual.
5. **Día 5 · Redes.** TCP, TLS, HTTP y "qué pasa cuando escribes una URL" en [06](06-redes.md), y la tabla de latencias de [04](04-como-funciona-un-ordenador.md).
6. **Día 6 · Git por dentro.** Objetos, ramas y rebase en [08](08-terminal-linux-y-git.md). Practica en *Learn Git Branching*.
7. **Día 7 · Entrevistas.** Lee [03](03-entrevistas-algoritmicas-2026.md) y resuelve cinco problemas de dos punteros y ventana deslizante de la lista de NeetCode, explicando en voz alta.

## Recursos que atraviesan toda la carpeta

- [Teach Yourself Computer Science](https://teachyourselfcs.com/): el plan de referencia para aprender informática por tu cuenta, con un libro y un curso por materia. Úsalo como mapa de largo plazo. (gratis)
- [The Missing Semester of Your CS Education (MIT)](https://missing.csail.mit.edu/): shell, Git, depuración y herramientas; lo más rentable si nunca te lo enseñaron. (gratis)
- [CS50x (Harvard)](https://cs50.harvard.edu/x/): la mejor introducción si no vienes de informática: C, memoria, estructuras de datos, web. (gratis)
- [MIT 6.006 Introduction to Algorithms (OCW)](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/): el curso universitario de algoritmos con vídeos y apuntes. (gratis)
- [roadmap.sh: Computer Science](https://roadmap.sh/computer-science): mapa visual de qué estudiar y en qué orden. (gratis)
- [Latency Numbers Every Programmer Should Know](https://colin-scott.github.io/personal_website/research/interactive_latency.html): la tabla de órdenes de magnitud que conviene tener en la cabeza. (gratis)

## Autoevaluación

Si puedes responder a estas preguntas sin mirar, en voz alta y con un ejemplo, dominas la carpeta.

1. Te pasan una función que, para cada pedido, busca su cliente con `clientes.find(...)`. ¿Cuál es su complejidad, por qué es un problema con 100.000 pedidos y cómo la reescribes?
2. ¿Por qué las bases de datos usan B-trees en sus índices y no árboles binarios? ¿Por qué un índice `(pais, ciudad)` no ayuda a filtrar solo por `ciudad`?
3. Necesitas los 10 productos más vendidos de un flujo de millones de ventas. ¿Qué estructuras usas y qué complejidad obtienes?
4. ¿Cuándo usarías BFS y cuándo DFS? ¿Qué bug introduce olvidar el conjunto de visitados?
5. ¿Qué ha cambiado en las entrevistas técnicas de 2025-2026 con la IA y qué no? Cita al menos dos empresas con rondas de IA permitida y qué evalúan.
6. ¿Por qué recorrer un array es más rápido que recorrer una lista enlazada, si ambos son `O(n)`?
7. Ordena de más rápido a más lento: lectura de RAM, ida y vuelta en el mismo centro de datos, referencia a caché L1, lectura aleatoria en SSD, paquete entre continentes. ¿Qué decisión de diseño te inspira esa tabla?
8. Dos peticiones simultáneas compran la última unidad de un producto. Escribe (o describe) el código con la *race condition* y dos formas de arreglarlo.
9. ¿En qué orden se ejecutan un `console.log` síncrono, un `setTimeout(..., 0)` y un `Promise.resolve().then(...)`? ¿Por qué un cálculo pesado en un handler de Node.js afecta a todas las peticiones?
10. Un cliente reintenta un `POST /pagos` tras un timeout. ¿Cómo evitas el doble cobro?
11. ¿Qué problema de HTTP/2 resuelve HTTP/3 y por qué QUIC va sobre UDP?
12. ¿Por qué `0.1 + 0.2 != 0.3` y cómo guardarías importes de dinero? ¿Qué le pasa a un ID de 64 bits al parsearlo en JavaScript?
13. ¿Cómo guardarías una reunión semanal a las 9:00 en Bogotá? ¿Y el instante en que se hizo un pago?
14. ¿Qué es un commit en Git a nivel de objetos? Hiciste `git reset --hard` por error: ¿cómo recuperas el trabajo?
15. ¿Por qué no se cifran las contraseñas? ¿Qué diferencia hay entre firmar un JWT con HS256 y con RS256?
