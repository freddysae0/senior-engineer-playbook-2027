# 07 · Leer código en lenguajes que no dominas

Con agentes que escriben en cualquier lenguaje, es normal tener que revisar un script de Python, un servicio en Go o una consulta SQL compleja aunque tu día a día sea TypeScript. No necesitas escribir esos lenguajes con fluidez para leerlos con criterio: los programas resuelven siempre los mismos problemas (entrada, errores, ausencia de valor, colecciones, concurrencia, recursos) y cada lenguaje tiene una forma reconocible de hacerlo. Aprende a buscar esas formas y las trampas propias de cada uno.

---

### Los patrones que se repiten en todos los lenguajes `Mid`

**Qué es.** Una lista corta de preguntas que haces a cualquier código, en cualquier lenguaje, y que te permiten orientarte sin conocer la sintaxis a fondo.

**Por qué importa.** Cuando lees un lenguaje nuevo, la tentación es traducir línea a línea. Es lento y te pierde en detalles. Si en cambio buscas "¿cómo maneja los errores?", "¿cómo representa la ausencia de valor?", "¿cómo hace concurrencia?", en media hora tienes un mapa útil y sabes dónde buscar bugs.

**Cómo reconocerlo en el código.** Las ocho preguntas:
1. **Entrada:** ¿dónde empieza (`main`, decoradores de rutas, handlers)?
2. **Errores:** ¿excepciones, valores de error devueltos, `Result`? ¿Qué pasa si se ignoran?
3. **Ausencia de valor:** ¿`null`, `None`, `nil`, `Optional`, tipos anulables? ¿El compilador obliga a comprobarlo?
4. **Colecciones:** ¿cómo se recorren, filtran y transforman? ¿Son mutables?
5. **Concurrencia:** ¿hilos, `async/await`, goroutines, corrutinas? ¿Qué se comparte?
6. **Módulos y visibilidad:** ¿qué es público y qué privado? (`export`, `_nombre`, mayúscula inicial en Go, `public`/`private`.)
7. **Recursos:** ¿cómo se cierran archivos, conexiones y locks? (`finally`, `with`, `defer`, `try-with-resources`, `use`.)
8. **Igualdad y copia:** ¿se comparan valores o referencias? ¿Al pasar un objeto se copia?

**Lo que te preguntan.**
- *"Tienes que revisar un PR en Go y nunca has usado Go. ¿Cómo lo abordas?"* → Las ocho preguntas aplicadas a Go (errores como valores, `nil`, goroutines y canales, `defer`), un repaso rápido del tour oficial, y revisión centrada en lógica y errores; lo idiomático lo delego en quien domina el lenguaje y en el linter.

**Dónde estudiarlo.**
- [Learn X in Y minutes](https://learnxinyminutes.com/): un archivo por lenguaje con toda la sintaxis básica comentada, ideal para leer antes de una revisión (gratis).
- [Hyperpolyglot](https://hyperpolyglot.org/): tablas que comparan la misma operación en varios lenguajes, lado a lado (gratis).

---

### Chuleta de equivalencias `Mid`

**Qué es.** Una tabla para traducir mentalmente las construcciones más comunes entre TypeScript/JavaScript, Python, Go, Java/Kotlin y SQL.

**Por qué importa.** Te permite reconocer de un vistazo qué hace una línea en un lenguaje que no es el tuyo y centrar la atención en la lógica.

**Cómo reconocerlo en el código.**

| Concepto | TS/JS | Python | Go | Java / Kotlin | SQL |
|---|---|---|---|---|---|
| Ausencia de valor | `null`, `undefined`, `T \| null` | `None`, `Optional[T]` / `T \| None` | `nil` (punteros, slices, maps, interfaces) | `null`, `Optional<T>` / `T?` | `NULL` (lógica de 3 valores) |
| Acceso seguro | `a?.b ?? x` | `a.b if a else x`, `getattr(a, "b", x)` | `if a != nil { ... }` | `Optional.map` / `a?.b ?: x` | `COALESCE(a, x)` |
| Errores | `throw` / `try-catch`, promesas rechazadas | `raise` / `try-except` | `return val, err` + `if err != nil` | excepciones; Kotlin sin *checked* | `RAISE`, códigos de error, `ROLLBACK` |
| Limpieza de recursos | `finally`, `using` (nuevo) | `with open(...) as f` | `defer f.Close()` | `try-with-resources` / `.use {}` | transacción y `COMMIT` |
| Transformar lista | `xs.map(f).filter(g)` | `[f(x) for x in xs if g(x)]` | bucle `for _, x := range xs` | `stream().map().filter()` / `xs.map{}.filter{}` | `SELECT f(x) FROM t WHERE g(x)` |
| Agrupar | `Object.groupBy(xs, f)` | `itertools.groupby` (requiere ordenar), `defaultdict` | `map[K][]V` en bucle | `groupingBy` / `groupBy {}` | `GROUP BY` |
| Asíncrono | `async/await`, `Promise.all` | `async/await`, `asyncio.gather` | goroutines `go f()`, canales, `sync.WaitGroup` | hilos, `CompletableFuture` / corrutinas `suspend` | (no aplica) |
| Público / privado | `export` | convención `_nombre` | Mayúscula = exportado | `public` / `private`, Kotlin público por defecto | permisos `GRANT` |
| Tipo de dato | `type`, `interface` | `class`, `@dataclass`, `TypedDict` | `struct`, `interface` (implícitas) | `class`, `record` / `data class` | `CREATE TABLE` |
| Igualdad de valor | `===` (referencia en objetos) | `==` valor, `is` identidad | `==` (structs comparables) | `.equals()` / `==` en Kotlin | `=`, pero `NULL = NULL` no es verdadero |

**Lo que te preguntan.**
- *"¿Cómo se maneja un error en Go frente a Java?"* → Go devuelve el error como valor y obliga a comprobarlo explícitamente (o a ignorarlo explícitamente con `_`); Java lanza excepciones que suben por la pila hasta que alguien las captura.

**Dónde estudiarlo.**
- [A Tour of Go](https://go.dev/tour/): recorrido interactivo oficial, se completa en una tarde (gratis).
- [The Python Tutorial](https://docs.python.org/3/tutorial/): tutorial oficial; los capítulos de estructuras de datos y errores bastan para leer (gratis).
- [Kotlin: Null safety](https://kotlinlang.org/docs/null-safety.html): tipos anulables, `?.`, `?:` y `!!` (gratis).
- [JEP 395: Records (OpenJDK)](https://openjdk.org/jeps/395): los `record` de Java, que verás en todo código Java moderno (gratis).

---

### Trampas propias de cada lenguaje `Mid`

**Qué es.** Comportamientos que sorprenden a quien viene de otro lenguaje y que provocan bugs que el compilador no siempre detecta. Son lo primero que buscar cuando revisas código en un lenguaje que no es el tuyo.

**Por qué importa.** Un revisor que solo conoce TypeScript no verá un argumento por defecto mutable en Python ni un error de Go ignorado con `_`. Estas trampas son pocas y conocidas: aprenderlas da mucho rendimiento por hora invertida.

**Cómo reconocerlo en el código.**
- **JavaScript/TypeScript:** `==` con coerción; promesas sin `await` (*floating promises*); `this` perdido al pasar métodos como callback; números como `float` de 64 bits (dinero en céntimos o con decimales exactos); `forEach` con `async` no espera; `sort()` sin comparador ordena como strings.
- **Python:** argumentos por defecto mutables (`def f(xs=[])` comparte la lista entre llamadas); closures en bucles capturan la variable, no el valor; `is` frente a `==`; excepciones capturadas con `except Exception` demasiado amplias; mezclar código bloqueante dentro de `async`.
- **Go:** errores ignorados (`x, _ := f()`); una interfaz que contiene un puntero `nil` no es `nil`; goroutines que nunca terminan (fugas) por canales sin cerrar o sin `context`; acceso concurrente a `map` sin lock; *shadowing* de `err` con `:=` dentro de un bloque. Desde Go 1.22 cada iteración del bucle tiene su propia variable, así que el bug clásico de capturar la variable del bucle solo aparece en módulos con versión anterior en `go.mod`.
- **Java/Kotlin:** `equals` sin `hashCode`; `==` compara referencias en Java; tipos de plataforma en Kotlin al llamar a Java (pueden ser `null` aunque no lo parezca); `!!` en Kotlin es el equivalente al `!` de TS; excepciones *checked* envueltas y relanzadas como `RuntimeException` sin causa.
- **SQL:** `NULL` no es igual a nada, ni a `NULL` (`WHERE x = NULL` nunca es verdadero; usa `IS NULL`); `NOT IN` con una subconsulta que devuelve algún `NULL` no devuelve filas; `LEFT JOIN` convertido en `INNER` por una condición en el `WHERE`; `COUNT(columna)` no cuenta nulos.

**Lo que te preguntan.**
- *"¿Qué problema tiene `def add_item(item, items=[])` en Python?"* → La lista por defecto se crea una sola vez al definir la función y se comparte entre llamadas. Se usa `items=None` y se crea dentro.
- *"¿Por qué esta consulta con `NOT IN` no devuelve nada?"* → Si la subconsulta contiene `NULL`, la comparación es desconocida para todas las filas. Se usa `NOT EXISTS`.

**Dónde estudiarlo.**
- [Effective Go](https://go.dev/doc/effective_go): los idiomas de Go, incluidos errores, `defer` y concurrencia (gratis).
- [Python: typing](https://docs.python.org/3/library/typing.html): para leer las anotaciones de tipos del Python moderno (gratis).
- [Modern SQL](https://modern-sql.com/): explicaciones claras de SQL estándar y diferencias entre motores, incluido el manejo de `NULL` (gratis).

---

### Leer un lenguaje nuevo en un fin de semana `Junior`

**Qué es.** Un plan corto para pasar de "no entiendo nada" a "puedo revisar la lógica" en un lenguaje desconocido, sin pretender escribirlo con fluidez.

**Por qué importa.** Tu valor como revisor no depende de dominar la sintaxis de cinco lenguajes, sino de poder entrar en cualquiera rápido. Además, comparar la misma aplicación escrita en dos lenguajes es el ejercicio más eficaz para entender qué es esencial y qué es sintaxis.

**Cómo reconocerlo en el código.** El plan:
1. **Sábado por la mañana:** el tutorial oficial o *Learn X in Y minutes* del lenguaje. Solo leer y ejecutar ejemplos.
2. **Sábado por la tarde:** una implementación de RealWorld en ese lenguaje. Aplica el método de [01-entrar-en-un-repo-desconocido.md](01-entrar-en-un-repo-desconocido.md) y compárala con la de un stack que conoces.
3. **Domingo:** resuelve 3-4 ejercicios en Exercism y lee las soluciones de la comunidad: verás cómo escribe el código idiomático la gente que domina el lenguaje.
4. **Cierre:** escribe tu propia fila de la chuleta de arriba para ese lenguaje.

**Lo que te preguntan.**
- *"¿Cómo te pones al día en un stack que no conoces cuando cambias de equipo?"* → Tutorial oficial, una aplicación de ejemplo pequeña, leer el código del equipo con el método de entrada, y pedir revisión de mis primeros PRs a alguien que domine el lenguaje.

**Dónde estudiarlo.**
- [RealWorld](https://github.com/gothinkster/realworld): la misma aplicación (un clon de Medium) en decenas de frontends y backends (gratis).
- [Exercism](https://exercism.org/): ejercicios en más de 70 lenguajes con soluciones de la comunidad para leer y mentoría (gratis).
- [Rust Book](https://doc.rust-lang.org/book/): si te toca leer Rust, el libro oficial explica *ownership* y `Result`, lo que más cuesta al principio (gratis).
