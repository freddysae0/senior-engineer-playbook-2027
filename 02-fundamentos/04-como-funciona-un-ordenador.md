# 04 · Cómo funciona un ordenador

La IA no sabe en qué máquina va a correr su código. Tú sí tienes que saberlo: por qué un bucle que recorre un array es 10 veces más rápido que otro que salta por punteros, por qué un servicio se queda sin descriptores de fichero, por qué leer del disco en cada petición hunde la latencia. Este archivo cubre lo mínimo de arquitectura y sistemas operativos para razonar sobre rendimiento y fallos.

---

### Memoria, caché de CPU y localidad `Mid`

**Qué es.** La CPU no lee directamente de la RAM en cada instrucción: entre medias hay varias cachés (L1, L2, L3), cada una más grande y más lenta. La memoria se mueve en bloques llamados líneas de caché (típicamente 64 bytes). Si accedes a datos contiguos, una línea trae los siguientes "gratis" (localidad espacial); si reutilizas los mismos datos pronto, siguen en caché (localidad temporal). Un fallo de caché que llega hasta la RAM cuesta del orden de 100 veces más que un acierto en L1.

**Por qué importa.** Explica por qué los arrays ganan a las listas enlazadas en la práctica, por qué recorrer una matriz por filas o por columnas cambia mucho el tiempo, y por qué las bases de datos y los formatos columnares (Parquet) se organizan como lo hacen. También explica el *false sharing*: dos hilos que escriben variables distintas en la misma línea de caché se estorban.

**Cómo reconocerlo en el código.** Estructuras de objetos pequeños enlazados por punteros en un bucle caliente; recorridos de matrices en el orden "equivocado"; arrays de objetos donde solo se usa un campo (frente a arrays por campo). En lenguajes con recolector de basura, millones de objetos pequeños también presionan al GC.

**Lo que te preguntan.**
- "¿Por qué iterar un array es más rápido que una lista enlazada si ambos son `O(n)`?" → Localidad: el array aprovecha líneas de caché y el *prefetching*; la lista provoca un fallo de caché por nodo.
- "¿Qué es la memoria virtual?" → Cada proceso ve un espacio de direcciones propio; el sistema operativo y la MMU lo traducen a memoria física por páginas, lo que aísla procesos y permite paginar a disco.

**Dónde estudiarlo.**
- [Operating Systems: Three Easy Pieces (OSTEP)](https://pages.cs.wisc.edu/~remzi/OSTEP/): el libro de sistemas operativos más recomendado; capítulos gratuitos sobre memoria virtual, procesos, concurrencia y persistencia. (gratis en la web)
- [What Every Programmer Should Know About Memory (Ulrich Drepper, PDF)](https://akkadia.org/drepper/cpumemory.pdf): el texto clásico y profundo sobre cachés y RAM. Largo; lee las secciones de caché. (gratis)

---

### Procesos e hilos `Junior`

**Qué es.** Un proceso es un programa en ejecución con su propio espacio de memoria, descriptores de fichero y recursos, aislado de los demás. Un hilo es una línea de ejecución dentro de un proceso: los hilos de un mismo proceso comparten memoria. Cambiar de hilo o proceso (*context switch*) tiene coste. Muchos runtimes añaden hilos ligeros gestionados por el propio lenguaje: goroutines en Go, hilos virtuales en Java 21+, tareas de un runtime asíncrono.

**Por qué importa.** Decide cómo escala un servicio: procesos (más aislamiento, más memoria; modelo de Gunicorn o PHP-FPM), hilos (memoria compartida, riesgo de *race conditions*) o un *event loop* con un solo hilo (Node.js). En Python, el GIL impedía que los hilos ejecutasen bytecode en paralelo; desde Python 3.14 la versión *free-threaded* (sin GIL) tiene soporte oficial, aunque sigue siendo opcional. En Java, los hilos virtuales (JEP 444, JDK 21) permiten millones de tareas bloqueantes sin un hilo del sistema por cada una.

**Cómo reconocerlo en el código.** `fork`, `multiprocessing`, `child_process`, *worker threads*, pools de hilos con tamaño fijo, `go func()`, `Executors.newVirtualThreadPerTaskExecutor()`. Señales de alarma: estado global mutable compartido entre hilos sin protección; un pool de hilos con tamaño "porque sí".

**Lo que te preguntan.**
- "¿Diferencia entre proceso e hilo?" → Memoria propia frente a compartida; aislamiento frente a comunicación barata; coste de creación y de cambio de contexto.
- "¿Cuándo usarías procesos en vez de hilos?" → Trabajo de CPU en lenguajes con GIL, aislamiento de fallos, código no seguro entre hilos.

**Dónde estudiarlo.**
- [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/): parte de virtualización (procesos, planificación) y de concurrencia (hilos). (gratis)
- [Python: Python support for free threading](https://docs.python.org/3/howto/free-threading-python.html): guía oficial de la versión sin GIL y su estado. (gratis)
- [JEP 444: Virtual Threads](https://openjdk.org/jeps/444): especificación de los hilos virtuales de Java, con la motivación explicada. (gratis)

---

### Syscalls y sistema de ficheros `Mid`

**Qué es.** Una llamada al sistema (*syscall*) es la puerta por la que un programa pide algo al kernel: abrir y leer ficheros (`open`, `read`, `write`), crear procesos (`fork`, `execve`), usar la red (`socket`, `connect`), reservar memoria (`mmap`). En Unix "todo es un fichero": ficheros, sockets y tuberías se manejan con descriptores de fichero. El sistema de ficheros organiza bloques del disco en directorios e inodos; el kernel mantiene una caché de páginas en RAM, y `write` no garantiza que el dato esté en disco hasta un `fsync`.

**Por qué importa.** Cada syscall cruza a modo kernel y cuesta más que una llamada normal; leer byte a byte sin buffer es un clásico de rendimiento. Los límites de descriptores abiertos (`ulimit -n`) tumban servidores con muchas conexiones. Y la durabilidad depende de `fsync`: una base de datos que no lo hace puede perder datos confirmados si se va la luz. Herramientas como `strace` te dejan ver qué está haciendo un proceso cuando no hay logs.

**Cómo reconocerlo en el código.** Ficheros o conexiones que se abren y no se cierran (sin `with`, `try-with-resources`, `defer` o `using`): fuga de descriptores. Escrituras sin buffer en bucles. Escribir un fichero de configuración "en el sitio" en lugar de escribir uno temporal y renombrar (el renombrado es atómico en el mismo sistema de ficheros).

**Lo que te preguntan.**
- "¿Qué pasa cuando llamas a `read()`?" → Cambio a modo kernel, el kernel busca en la caché de páginas o pide al disco, copia al buffer del usuario y vuelve.
- "Un servicio da 'too many open files'. ¿Qué miras?" → Fugas de descriptores (sockets o ficheros sin cerrar), el límite configurado y `lsof` sobre el proceso.

**Dónde estudiarlo.**
- [syscalls(2), Linux man-pages](https://www.man7.org/linux/man-pages/man2/syscalls.2.html): lista oficial de syscalls de Linux, con enlaces a cada una. (gratis)
- [Linux kernel: Overview of the Virtual File System](https://www.kernel.org/doc/html/latest/filesystems/vfs.html): cómo abstrae Linux los sistemas de ficheros (inodos, dentries, ficheros). Avanzado. (gratis)
- [Brendan Gregg: Linux Performance](https://www.brendangregg.com/linuxperf.html): mapa de herramientas de observabilidad de Linux (`strace`, `perf`, eBPF) y por dónde empezar. (gratis)

---

### Latencias que todo ingeniero debe conocer `Junior`

**Qué es.** Una tabla de órdenes de magnitud, popularizada por Jeff Dean y Peter Norvig, que compara el coste de operaciones típicas. Los números exactos cambian con el hardware; las proporciones son lo que hay que recordar:

| Operación | Orden aproximado |
|---|---|
| Referencia a caché L1 | ~1 ns |
| Referencia a memoria principal (RAM) | ~100 ns |
| Leer 1 MB secuencial de RAM | microsegundos |
| Lectura aleatoria en SSD | decenas de µs |
| Ida y vuelta dentro del mismo centro de datos | ~0,5 ms |
| *Seek* en disco mecánico | milisegundos |
| Paquete California → Países Bajos → California | ~150 ms |

**Por qué importa.** Te da intuición para diseñar sin medir todo: una llamada de red dentro del centro de datos cuesta lo mismo que miles de accesos a memoria, así que diez llamadas en serie a otro servicio pesan más que cualquier optimización de CPU. Es la base de decisiones de caché, de agrupar peticiones (*batching*) y de dónde colocar los datos respecto a los usuarios.

**Cómo reconocerlo en el código.** Llamadas de red o consultas en serie que podrían ir en paralelo o en una sola petición; lecturas de disco por petición que podrían cachearse; servicios que se llaman entre continentes en cada operación.

**Lo que te preguntan.**
- "¿Merece la pena cachear esto en memoria?" → Compara el coste de la fuente (red, disco, cómputo) con el de la caché y la tasa de aciertos esperada; recuerda la invalidación.
- "Estima cuánto tarda este endpoint" → Suma las latencias de cada salto (base de datos, servicios externos, serialización) usando órdenes de magnitud.

**Dónde estudiarlo.**
- [Latency Numbers Every Programmer Should Know (interactivo, Colin Scott)](https://colin-scott.github.io/personal_website/research/interactive_latency.html): la tabla con un selector de año que muestra cómo han evolucionado. (gratis)
- [Latency numbers, gist de Jonas Bonér](https://gist.github.com/jboner/2841832): la versión en texto de 2012, la más citada; los números de disco y red ya son antiguos, las proporciones siguen valiendo. (gratis)

---

### De la puerta lógica al programa: la visión completa `Senior`

**Qué es.** Entender la cadena completa: puertas lógicas → CPU → lenguaje máquina → ensamblador → compilador o intérprete → sistema operativo → tu programa. No para trabajar en cada capa, sino para que ninguna sea magia.

**Por qué importa.** Cuando algo falla en una capa que no controlas (un *segfault* en una extensión nativa, un contenedor que muere por memoria, un binario que no arranca en ARM), quien entiende las capas de abajo diagnostica en minutos lo que otros tardan días. Es también lo que te permite evaluar si una optimización propuesta por la IA tiene sentido físico.

**Lo que te preguntan.**
- "¿Qué pasa desde que ejecutas `./programa` hasta que imprime algo?" → El shell hace `fork` + `execve`, el kernel carga el binario y sus bibliotecas, crea el espacio de memoria, salta al punto de entrada y la salida acaba en una syscall `write` sobre el descriptor 1.

**Dónde estudiarlo.**
- [Nand to Tetris](https://www.nand2tetris.org/): construyes un ordenador desde puertas NAND hasta un sistema operativo sencillo, en proyectos guiados. (gratis)
- [CS50x (Harvard)](https://cs50.harvard.edu/x/): introducción a la computación con C, memoria, punteros y estructuras de datos; ideal si no vienes de informática. (gratis)
- [Teach Yourself Computer Science](https://teachyourselfcs.com/): plan de estudio autodidacta con un libro y un curso recomendados por materia (arquitectura, SO, redes, bases de datos...). (gratis)
- [roadmap.sh: Computer Science](https://roadmap.sh/computer-science): mapa visual de los temas de informática con recursos por nodo. (gratis)
