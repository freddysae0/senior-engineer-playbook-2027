# 01 · Complejidad y estructuras de datos

La IA elige una estructura de datos en cada función que escribe, y casi siempre elige la que vio más veces en su entrenamiento, no la que necesita tu caso. Cuando revisas su código, la pregunta no es "¿funciona?", sino "¿qué pasa con 10 millones de filas?". Para contestarla necesitas leer la complejidad a ojo y saber qué coste tiene cada operación de cada estructura.

---

### Complejidad algorítmica (Big-O, tiempo y memoria) `Junior`

**Qué es.** Big-O describe cómo crece el coste de un algoritmo (tiempo o memoria) cuando crece el tamaño de la entrada `n`, ignorando constantes. Las clases que ves a diario: `O(1)` constante, `O(log n)` logarítmica, `O(n)` lineal, `O(n log n)` (ordenar bien), `O(n²)` cuadrática y `O(2ⁿ)` exponencial. Se habla de caso peor, caso medio y coste amortizado (una operación cara de vez en cuando, repartida entre muchas baratas, como el `push` de un array dinámico).

**Por qué importa.** Con 1.000 elementos casi todo es rápido; con 1.000.000, un `O(n²)` son 10¹² operaciones y tu endpoint deja de responder. La memoria cuenta igual: un algoritmo que copia la entrada en cada paso puede tumbar un contenedor de 512 MB. El trade-off clásico es gastar memoria (un índice, una caché, un hash set) para bajar tiempo. Las constantes sí importan en la práctica: un `O(n)` que recorre memoria contigua puede ganar a un `O(log n)` que salta por punteros, para `n` pequeños.

**Cómo reconocerlo en el código.**
- Bucle dentro de bucle sobre la misma colección: `O(n²)`. Ojo con el bucle oculto: `list.includes()`, `indexOf`, `x in lista` (Python) o `.filter()` dentro de un `.map()` también recorren todo.
- Consulta a base de datos o llamada HTTP dentro de un bucle (el problema N+1): no cambia la Big-O del código, pero multiplica la latencia por `n`. Es el fallo más común en código generado por IA.
- Concatenar strings en un bucle en lenguajes donde son inmutables: puede ser `O(n²)` en copias.
- Recursión que se llama dos veces por nivel sin memoización: exponencial.
- Ordenar dentro de un bucle: `O(n · n log n)`.

```python
# O(n·m): por cada pedido, recorre toda la lista de clientes
for pedido in pedidos:
    cliente = next(c for c in clientes if c.id == pedido.cliente_id)

# O(n + m): un diccionario construido una vez
por_id = {c.id: c for c in clientes}
for pedido in pedidos:
    cliente = por_id[pedido.cliente_id]
```

**Lo que te preguntan.**
- "¿Cuál es la complejidad de este código?" → Recorre el código bucle a bucle, nombra las llamadas ocultas y da tiempo y memoria por separado.
- "¿Se puede hacer mejor?" → Casi siempre la respuesta es cambiar la estructura de datos (hash map, heap, ordenar primero) o evitar trabajo repetido.
- "¿Qué es el coste amortizado?" → Ejemplo del array dinámico que duplica capacidad: algún `push` cuesta `O(n)`, pero la media es `O(1)`.

**Dónde estudiarlo.**
- [Big-O Cheat Sheet](https://www.bigocheatsheet.com/): tabla de costes de estructuras y algoritmos de ordenación; útil para repasar antes de una entrevista. (gratis)
- [MIT 6.006 Introduction to Algorithms (2020)](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/): el curso de referencia, con clases en vídeo y apuntes; las primeras clases cubren análisis asintótico. (gratis)
- [Algorithms, de Jeff Erickson](https://jeffe.cs.illinois.edu/teaching/algorithms/): libro universitario completo y riguroso, descargable. (gratis)

---

### Arrays y listas enlazadas `Junior`

**Qué es.** Un array guarda los elementos contiguos en memoria: acceso por índice `O(1)`, insertar o borrar en medio `O(n)` porque hay que desplazar. Los arrays dinámicos (`list` de Python, `Array` de JS, `ArrayList` de Java, `Vec` de Rust) crecen duplicando capacidad. Una lista enlazada guarda nodos con punteros al siguiente: insertar o borrar con el nodo en la mano es `O(1)`, pero llegar a la posición `i` es `O(n)`.

**Por qué importa.** En la práctica el array gana casi siempre, porque la memoria contigua aprovecha la caché de la CPU (ver [04 · Cómo funciona un ordenador](04-como-funciona-un-ordenador.md)). La lista enlazada sobrevive dentro de otras estructuras: cachés LRU, colas del kernel, listas de libres de un allocator.

**Cómo reconocerlo en el código.** `array.shift()` o `list.pop(0)` en un bucle: cada llamada es `O(n)`; si se usa como cola, toca `deque`. `splice` o `insert(0, x)` repetidos son la misma señal.

**Lo que te preguntan.**
- "¿Cuándo usarías una lista enlazada?" → Cuando necesitas insertar y borrar en medio con la referencia al nodo, como en una caché LRU (hash map + lista doblemente enlazada).
- "Invierte una lista enlazada" → Clásico de punteros: tres variables (`anterior`, `actual`, `siguiente`), `O(n)` tiempo, `O(1)` memoria.

**Dónde estudiarlo.**
- [VisuAlgo](https://visualgo.net/en): animaciones de arrays, listas, pilas, colas, árboles y grafos paso a paso. (gratis)
- [Open Data Structures](https://opendatastructures.org/): libro abierto que implementa cada estructura y analiza sus costes. (gratis)

---

### Hash maps y hash sets `Junior`

**Qué es.** Un hash map asocia claves a valores aplicando una función hash a la clave para saber en qué "cubo" está. Búsqueda, inserción y borrado son `O(1)` de media y `O(n)` en el peor caso (muchas colisiones). Un hash set es lo mismo sin valor: sirve para preguntar "¿ya he visto esto?". No mantienen orden de claves por diseño (aunque `dict` de Python y `Map` de JS conservan el orden de inserción).

**Por qué importa.** Es la herramienta que más veces convierte un `O(n²)` en `O(n)`: deduplicar, contar frecuencias, agrupar, hacer *joins* en memoria. El precio es memoria extra. Si la clave es un objeto mutable o su `hash`/`equals` están mal definidos, el map "pierde" elementos: bug difícil de ver en revisión. Si las claves vienen de un usuario, un hash predecible permite ataques de colisiones (por eso muchos lenguajes aleatorizan la semilla).

**Cómo reconocerlo en el código.** Búsquedas lineales repetidas (`find`, `includes`, `in lista`) sobre la misma colección dentro de un bucle: señal de que falta un map o set. Al revés: un map usado solo para recorrerlo en orden, donde bastaba un array.

**Lo que te preguntan.**
- "Two Sum" → Un hash map de valor a índice; por cada número miras si existe `objetivo - número`. `O(n)`.
- "¿Cómo funciona un hash map por dentro?" → Función hash, array de cubos, resolución de colisiones (encadenamiento o direccionamiento abierto), factor de carga y redimensionado.

**Dónde estudiarlo.**
- [Algorithms, 4th Edition (Sedgewick y Wayne), web del libro](https://algs4.cs.princeton.edu/home/): capítulo de tablas de símbolos con hashing, con código y explicaciones. (gratis la web; el libro es de pago)
- [VisuAlgo: Hash Table](https://visualgo.net/en): visualiza encadenamiento y direccionamiento abierto. (gratis)

---

### Pilas y colas `Junior`

**Qué es.** Una pila (*stack*) es LIFO: el último que entra sale primero (`push`/`pop`). Una cola (*queue*) es FIFO: el primero que entra sale primero. Una *deque* permite ambos extremos en `O(1)`. Las colas de prioridad son otra cosa (ver heaps).

**Por qué importa.** La pila está en la pila de llamadas de tu programa, en deshacer/rehacer, en parsers y en DFS iterativo. La cola está en BFS, en buffers y, a escala de sistema, en las colas de mensajes (SQS, Kafka, RabbitMQ), que son la misma idea con persistencia.

**Cómo reconocerlo en el código.** Recursión muy profunda que podría desbordar la pila: se reescribe con una pila explícita. Una "cola" implementada con `array.shift()`: funciona, pero es `O(n)` por operación.

**Lo que te preguntan.**
- "Valida paréntesis balanceados" → Pila: apilas aperturas y al cerrar compruebas que coincide la cima.
- "Implementa una cola con dos pilas" → Una pila de entrada, otra de salida; vuelcas cuando la de salida está vacía. `O(1)` amortizado.

**Dónde estudiarlo.**
- [Open Data Structures](https://opendatastructures.org/): capítulo de implementaciones con arrays (pilas, colas, deques). (gratis)

---

### Árboles: BST, árboles balanceados y B-trees `Mid`

**Qué es.** Un árbol binario de búsqueda (BST) mantiene a la izquierda las claves menores y a la derecha las mayores: buscar, insertar y borrar son `O(altura)`. Si no se balancea, degenera en una lista (`O(n)`); los árboles autobalanceados (AVL, rojo-negro) garantizan `O(log n)`. Un B-tree (y su variante B+tree) es un árbol con muchos hijos por nodo, pensado para que cada nodo ocupe una página de disco: pocos niveles, pocas lecturas.

**Por qué importa.** Los índices de casi todas las bases de datos relacionales (PostgreSQL, MySQL/InnoDB, SQLite) son B-trees. Entenderlo te explica por qué un índice acelera `WHERE`, `ORDER BY` y rangos, por qué un índice compuesto `(a, b)` no sirve para filtrar solo por `b`, por qué `LIKE '%texto'` no usa el índice y por qué cada índice extra ralentiza las escrituras. Los mapas ordenados (`TreeMap` en Java, `BTreeMap` en Rust) son árboles balanceados: los usas cuando necesitas recorrer en orden o buscar rangos.

**Cómo reconocerlo en el código.** Consultas que filtran u ordenan por columnas sin índice (lo verás con `EXPLAIN`: *Seq Scan* en tablas grandes). Migraciones que añaden índices sin pensar en el coste de escritura. Código que ordena un array entero cada vez que inserta un elemento, donde un mapa ordenado o un heap lo resolverían.

**Lo que te preguntan.**
- "¿Por qué las bases de datos usan B-trees y no árboles binarios?" → Porque minimizan lecturas de disco: cada nodo es una página con cientos de claves, así que un árbol de 3-4 niveles indexa millones de filas.
- "Valida si un árbol es un BST" → Recorrido con rango permitido (mínimo, máximo) que se estrecha en cada nivel, o recorrido *in-order* que debe salir ordenado.
- "¿Por qué el orden de columnas importa en un índice compuesto?" → El B-tree ordena por la primera columna y luego por la segunda; sin la primera no puedes navegarlo.

**Dónde estudiarlo.**
- [Use The Index, Luke: anatomía del índice](https://use-the-index-luke.com/sql/anatomy/the-tree): explica el B-tree desde el punto de vista del desarrollador que escribe SQL; también existe en español. (gratis)
- [PostgreSQL: B-Tree Indexes](https://www.postgresql.org/docs/current/btree.html): documentación oficial de cómo Postgres implementa y usa sus B-trees. (gratis)
- [Visualizaciones de David Galles (USFCA)](https://www.cs.usfca.edu/~galles/visualization/Algorithms.html): animaciones interactivas de BST, AVL, rojo-negro y B-trees. (gratis)

---

### Heaps y colas de prioridad `Mid`

**Qué es.** Un heap binario es un árbol casi completo, guardado en un array, donde cada padre es menor (min-heap) o mayor (max-heap) que sus hijos. Ver el mínimo es `O(1)`; insertar y extraer son `O(log n)`; construirlo desde un array es `O(n)`. Es la implementación habitual de una cola de prioridad.

**Por qué importa.** Aparece cuando necesitas "el siguiente más urgente" de forma repetida: planificadores de tareas, temporizadores, Dijkstra, fusionar k listas ordenadas, "top K" sobre un flujo de datos. Para top K sobre `n` elementos, un heap de tamaño K da `O(n log K)` frente a `O(n log n)` de ordenar todo.

**Cómo reconocerlo en el código.** Un array que se reordena entero tras cada inserción para sacar el mínimo: es un heap mal hecho. En Python, `heapq` sobre una lista; en Java, `PriorityQueue`.

**Lo que te preguntan.**
- "Los K elementos más frecuentes" → Contar con hash map y mantener un min-heap de tamaño K.
- "Mediana de un flujo de números" → Dos heaps: un max-heap con la mitad baja y un min-heap con la alta.

**Dónde estudiarlo.**
- [Python: heapq](https://docs.python.org/3/library/heapq.html): documentación oficial con la teoría del heap explicada al final. (gratis)
- [VisuAlgo: Binary Heap](https://visualgo.net/en): animación de inserción, extracción y construcción. (gratis)

---

### Grafos `Mid`

**Qué es.** Un grafo es un conjunto de nodos conectados por aristas, dirigidas o no, con peso o sin él. Se representa con lista de adyacencia (map de nodo a vecinos; lo normal) o matriz de adyacencia (útil si el grafo es denso). Los árboles son un caso particular: grafos conexos sin ciclos.

**Por qué importa.** Muchos problemas de producto son grafos disfrazados: dependencias entre paquetes o tareas (orden topológico), redes sociales, rutas, permisos heredados, detección de ciclos en migraciones o en un *workflow*. Saber reconocerlo te permite usar un algoritmo conocido en lugar de inventar uno con bugs.

**Cómo reconocerlo en el código.** Tablas con `parent_id` o relaciones muchos a muchos recorridas con recursión (o con `WITH RECURSIVE` en SQL). Recorridos sin conjunto de "visitados": bucle infinito en cuanto aparece un ciclo.

**Lo que te preguntan.**
- "Número de islas en una matriz" → BFS o DFS desde cada celda de tierra no visitada.
- "¿En qué orden instalo estos paquetes?" → Orden topológico (algoritmo de Kahn con cola de nodos sin dependencias pendientes); si no puedes terminar, hay un ciclo.

**Dónde estudiarlo.**
- [Algorithms, 4th Edition: grafos](https://algs4.cs.princeton.edu/home/): capítulo 4, con grafos dirigidos, no dirigidos, caminos mínimos y árboles de expansión. (gratis la web)
- [cp-algorithms](https://cp-algorithms.com/): referencia de algoritmos de grafos con explicación e implementación. (gratis)

---

### Tries `Senior`

**Qué es.** Un trie (árbol de prefijos) guarda strings carácter a carácter: cada camino desde la raíz deletrea un prefijo. Buscar o insertar una palabra cuesta `O(longitud de la palabra)`, independiente de cuántas haya.

**Por qué importa.** Autocompletado, corrección ortográfica, enrutadores HTTP que casan rutas por prefijo, tablas de enrutamiento IP (*longest prefix match*). En producción a menudo lo resuelve otra pieza (un índice de texto de la base de datos, un motor de búsqueda), pero reconocer el patrón te ayuda a juzgar si la solución que propone la IA escala.

**Cómo reconocerlo en el código.** `startsWith` aplicado sobre una lista enorme en cada pulsación de teclado: candidato a trie o a un índice de prefijos.

**Lo que te preguntan.**
- "Implementa autocompletado" → Trie con un flag de fin de palabra; buscas el nodo del prefijo y recorres su subárbol. Para "top sugerencias", guardas contadores o los K mejores en cada nodo.

**Dónde estudiarlo.**
- [Algorithms, 4th Edition: tries](https://algs4.cs.princeton.edu/home/): sección 5.2 sobre tries, con variantes que ahorran memoria. (gratis la web)
- [roadmap.sh: Data Structures & Algorithms](https://roadmap.sh/datastructures-and-algorithms): mapa de qué estructuras aprender y en qué orden. (gratis)
