# 02 · Algoritmos y patrones que siguen saliendo

No vas a escribir un BFS a mano en tu día a día: lo escribirá la IA o lo traerá una librería. Pero vas a tener que reconocer cuándo un problema *es* un BFS, revisar si la implementación generada se deja el conjunto de visitados y explicar en una entrevista por qué tu solución es `O(n)` y no `O(n²)`. Estos son los patrones que cubren la mayoría de los problemas reales y de entrevista.

---

### Búsqueda binaria `Junior`

**Qué es.** Sobre datos ordenados, compara con el elemento central y descarta la mitad en cada paso: `O(log n)`. La versión útil va más allá de "encontrar un valor": sirve para buscar el primer elemento que cumple una condición monótona (falso, falso, ..., verdadero, verdadero).

**Por qué importa.** Está dentro de los índices de bases de datos, de `git bisect` (búsqueda binaria sobre el historial para encontrar el commit que rompió algo) y de cualquier "busca el umbral": la capacidad mínima que cumple un SLA, la primera versión que falla. Sus bugs típicos (bucle infinito, `off-by-one`, desbordamiento en `(lo + hi) / 2` con enteros de tamaño fijo) son justo lo que tienes que cazar al revisar.

**Cómo reconocerlo en el código.** Un recorrido lineal sobre un array que ya está ordenado. Condiciones `lo < hi` frente a `lo <= hi` mezcladas con `hi = mid` frente a `hi = mid - 1`: ahí suelen estar los bugs.

**Lo que te preguntan.**
- "Busca en un array ordenado y rotado" → Búsqueda binaria decidiendo en cada paso qué mitad está ordenada.
- "Capacidad mínima para enviar paquetes en D días" → Búsqueda binaria sobre la respuesta, con una función que comprueba si una capacidad es suficiente.

**Dónde estudiarlo.**
- [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/): clases sobre búsqueda y ordenación con análisis formal. (gratis)
- [Missing Semester: Version Control (Git)](https://missing.csail.mit.edu/2020/version-control/): la clase de Git menciona `git bisect` como aplicación directa de la búsqueda binaria. (gratis)

---

### Ordenación `Junior`

**Qué es.** Los algoritmos de comparación eficientes (merge sort, quicksort, heapsort) son `O(n log n)`, que es el límite inferior para ordenar comparando. Los lenguajes usan híbridos: Timsort o Powersort en Python y Java (para objetos), introsort en las implementaciones habituales de C++. Importa si el orden es estable (mantiene el orden relativo de elementos iguales) y si ordena en el sitio.

**Por qué importa.** Casi nunca implementas uno, pero ordenar primero es la llave de muchas soluciones (dos punteros, fusionar intervalos, detectar duplicados). Y debes saber cuándo no ordenar: si solo necesitas el top K, un heap; si los valores son enteros en un rango pequeño, *counting sort* `O(n + k)`. Ordenar en la base de datos con un índice suele ser mejor que traer todo y ordenar en memoria.

**Cómo reconocerlo en el código.** `sort()` dentro de un bucle. Comparadores que no son consistentes (por ejemplo, devolver un booleano en JS donde se espera un número negativo, cero o positivo): resultados que cambian según el motor. Ordenar strings con números (`"10" < "9"`).

**Lo que te preguntan.**
- "¿Merge sort o quicksort?" → Merge sort es estable y `O(n log n)` garantizado, pero usa memoria extra; quicksort es en el sitio y rápido en la práctica, con peor caso `O(n²)` que se mitiga con pivote aleatorio.
- "Fusiona intervalos solapados" → Ordena por inicio y recorre fusionando con el último.

**Dónde estudiarlo.**
- [Algorithms, 4th Edition: ordenación](https://algs4.cs.princeton.edu/home/): capítulo 2 con elementales, mergesort, quicksort y colas de prioridad. (gratis la web)
- [Algorithms, Part I (Princeton, Coursera)](https://www.coursera.org/learn/algorithms-part1): el curso en vídeo de Sedgewick y Wayne sobre esos mismos capítulos. (gratis)

---

### Dos punteros y ventana deslizante `Junior`

**Qué es.** Dos punteros: dos índices que recorren una secuencia (desde los extremos hacia dentro, o uno rápido y otro lento) para evitar el doble bucle. Ventana deslizante: dos punteros que delimitan un subarray contiguo; amplías por la derecha y encoges por la izquierda manteniendo un resumen (suma, conteo de caracteres) en lugar de recalcularlo.

**Por qué importa.** Son la forma estándar de bajar problemas de subarrays y substrings de `O(n²)` a `O(n)`. En sistemas reales, la ventana deslizante es la base del *rate limiting* (contar peticiones en los últimos 60 segundos) y de métricas en tiempo real.

**Cómo reconocerlo en el código.** Doble bucle `for i ... for j > i` que calcula algo sobre `arr[i..j]`: casi siempre hay una ventana o un prefijo acumulado escondido.

**Lo que te preguntan.**
- "Substring más largo sin caracteres repetidos" → Ventana con un set o un map de última posición; encoges al encontrar un repetido.
- "¿Tiene ciclo esta lista enlazada?" → Punteros rápido y lento (Floyd): si se encuentran, hay ciclo.
- "Dos números que suman X en un array ordenado" → Un puntero en cada extremo; mueves según la suma sea mayor o menor.

**Dónde estudiarlo.**
- [Grokking the Coding Interview (Design Gurus)](https://www.designgurus.io/course/grokking-the-coding-interview): el curso que popularizó enseñar por patrones (dos punteros, ventana, intervalos, top K...). (de pago, con lecciones gratis)
- [LeetCode Patterns (Sean Prashad)](https://seanprashad.com/leetcode-patterns/): lista de problemas filtrable por patrón y empresa. (gratis)

---

### Recorridos de grafos: BFS y DFS `Mid`

**Qué es.** BFS (*breadth-first search*) explora por niveles usando una cola: encuentra el camino más corto en número de aristas en grafos sin peso. DFS (*depth-first search*) baja hasta el fondo antes de retroceder, con recursión o pila: sirve para detectar ciclos, componentes conexas, orden topológico y *backtracking*. Ambos son `O(V + E)`. Con pesos positivos, el camino mínimo lo da Dijkstra (BFS con un heap).

**Por qué importa.** Árboles de directorios, dependencias, árboles DOM, menús anidados, grafos de permisos, rastreadores web: todo se recorre con uno de los dos. El error clásico, también en código generado, es olvidar marcar visitados, o marcarlos al sacar de la cola en lugar de al meter (procesas nodos varias veces).

**Cómo reconocerlo en el código.** Recursión sobre `children` o `parent_id`. Un `while queue:` con `queue.pop(0)` (BFS correcto pero lento; usa `deque`). Recursión profunda sobre datos de usuario: riesgo de desbordar la pila.

**Lo que te preguntan.**
- "Camino más corto en un laberinto" → BFS desde el origen guardando distancia por celda.
- "Clona un grafo" → DFS o BFS con un map de nodo original a copia, que hace también de conjunto de visitados.
- "¿Cuándo BFS y cuándo DFS?" → BFS para distancias mínimas sin peso; DFS para explorar todo, ciclos, orden topológico y cuando la memoria de la cola sería demasiado grande.

**Dónde estudiarlo.**
- [Hello Interview: DSA con visualizaciones](https://www.hellointerview.com/learn/code): guía visual por patrones (BFS, DFS, grafos, backtracking, DP...). (parte gratis, parte premium)
- [cp-algorithms: grafos](https://cp-algorithms.com/): BFS, DFS, Dijkstra y orden topológico con implementación. (gratis)

---

### Recursión y backtracking `Mid`

**Qué es.** Una función recursiva se llama a sí misma sobre un problema más pequeño hasta llegar a un caso base. El *backtracking* es recursión que construye una solución paso a paso y deshace el último paso cuando no lleva a ninguna parte: permutaciones, subconjuntos, sudoku, N reinas.

**Por qué importa.** Los datos anidados (JSON, ASTs, árboles de componentes, directorios) se procesan de forma natural con recursión. El coste oculto es la pila: cada llamada ocupa memoria, y lenguajes como Python (límite por defecto de unas 1.000 llamadas) o JS no optimizan la recursión de cola, así que una entrada profunda revienta con *stack overflow*.

**Cómo reconocerlo en el código.** Una función que se llama a sí misma sin un caso base claro o con uno que no siempre se alcanza. Recursión sobre datos que controla el usuario sin límite de profundidad: vector de denegación de servicio.

**Lo que te preguntan.**
- "Genera todos los subconjuntos" → Por cada elemento, dos ramas (lo incluyes o no): `O(2ⁿ)` soluciones.
- "¿Qué pasa en memoria con una recursión?" → Cada llamada añade un marco a la pila con sus variables locales; profundidad `d` implica `O(d)` memoria.

**Dónde estudiarlo.**
- [How to Design Programs](https://htdp.org/): enseña a diseñar funciones recursivas a partir de la forma de los datos. (gratis)
- [Algorithms, de Jeff Erickson](https://jeffe.cs.illinois.edu/teaching/algorithms/): capítulos de recursión y backtracking muy claros. (gratis)

---

### Programación dinámica básica `Senior`

**Qué es.** La programación dinámica (DP) resuelve problemas cuyo resultado se compone de subproblemas que se repiten. Guardas cada resultado intermedio para no recalcularlo: de arriba abajo con memoización (recursión + caché) o de abajo arriba con una tabla. Convierte soluciones exponenciales en polinómicas.

**Por qué importa.** En el trabajo aparece menos de lo que sugieren las entrevistas, pero está detrás de `diff` y el control de versiones (subsecuencia común más larga), la distancia de edición (correctores, búsqueda difusa), el ajuste de texto en párrafos y la optimización de recursos. La lección que sí usas a diario es la memoización: no recalcular lo que ya sabes.

**Cómo reconocerlo en el código.** Recursión que se llama dos o más veces con argumentos que se repiten (Fibonacci ingenuo). Un decorador `@cache`/`@lru_cache` o una tabla `dp[i][j]`.

**Lo que te preguntan.**
- "Subir escaleras de 1 o 2 en 2: ¿de cuántas formas?" → `f(n) = f(n-1) + f(n-2)`; con tabla o dos variables, `O(n)` tiempo y `O(1)` memoria.
- "Mínimo de monedas para un importe" → `dp[x] = 1 + min(dp[x - moneda])`; explica estado, transición y caso base.

**Dónde estudiarlo.**
- [MIT 6.006 Introduction to Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/): bloque de programación dinámica con el método SRTBOT para plantear subproblemas. (gratis)
- [CSES Problem Set](https://cses.fi/problemset/): problemas graduados con una sección entera de DP. (gratis)

---

### Cómo practicar: listas y recursos `Junior`

**Qué es.** Practicar algoritmos hoy significa aprender patrones, no memorizar problemas. Las listas curadas agrupan 75-150 problemas que cubren los patrones de arriba y se resuelven en semanas, no en años.

**Por qué importa.** Si una empresa mantiene rondas algorítmicas (la mayoría de las grandes lo hace, ver [03 · Entrevistas algorítmicas en 2026](03-entrevistas-algoritmicas-2026.md)), necesitas resolver un problema medio en 30-40 minutos explicando en voz alta. La forma de practicar con IA que sí funciona: resuelve tú primero y usa el asistente después para que critique tu solución, proponga casos límite o te explique otra aproximación. Pedirle la solución de entrada no entrena nada.

**Lo que te preguntan.** La pregunta aquí es para ti: "¿reconozco el patrón en los primeros cinco minutos?". Si no, vuelve a la lista por patrones en lugar de hacer problemas al azar.

**Dónde estudiarlo.**
- [NeetCode Roadmap](https://neetcode.io/roadmap): el NeetCode 150 organizado por patrones como un árbol de dependencias, con vídeo-solución por problema. (lista y vídeos gratis; NeetCode Pro de pago)
- [Grind 75 (Tech Interview Handbook)](https://www.techinterviewhandbook.org/grind75/): plan semanal ajustable a las horas que tienes. (gratis)
- [Tech Interview Handbook](https://www.techinterviewhandbook.org/): guía completa de preparación (algoritmos, comportamiento, negociación). (gratis)
- [Competitive Programmer's Handbook (Antti Laaksonen)](https://cses.fi/book/book.pdf): libro breve y denso de técnicas algorítmicas, compañero del CSES Problem Set. (gratis)
