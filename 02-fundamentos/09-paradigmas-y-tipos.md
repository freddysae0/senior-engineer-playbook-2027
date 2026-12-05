# 09 · Paradigmas de programación y sistemas de tipos

La IA mezcla estilos sin criterio: una clase con herencia de tres niveles en un sitio, una cadena de `map/filter/reduce` ilegible en otro, mutación de estado compartido en medio. Tu trabajo al revisar es decidir qué estilo encaja con el problema y con el resto del código, y usar el sistema de tipos para que el compilador cace los errores antes que tú.

---

### Programación orientada a objetos `Junior`

**Qué es.** Organiza el código en objetos que agrupan datos y el comportamiento que opera sobre ellos. Sus ideas centrales: encapsulación (ocultar el estado interno detrás de una interfaz), polimorfismo (tratar distintos tipos a través de una interfaz común) y herencia (reutilizar comportamiento de una clase padre). La práctica moderna prefiere composición a herencia.

**Por qué importa.** Domina en Java, C#, Kotlin, Python y buena parte de TypeScript, y en los frameworks que los usan. La encapsulación permite cambiar la implementación sin romper a quien te usa; el polimorfismo elimina cadenas de `if tipo == ...`. El abuso es igual de común: jerarquías profundas donde un cambio en la base rompe a todas las hijas, clases "Manager" o "Helper" que hacen de todo y patrones de diseño aplicados sin un problema que los justifique.

**Cómo reconocerlo en el código.** Herencia de más de dos niveles; clases con decenas de métodos y responsabilidades mezcladas; *getters* y *setters* para todos los campos (encapsulación solo de nombre); `switch` sobre el tipo de un objeto que pide polimorfismo.

**Lo que te preguntan.**
- "¿Composición o herencia?" → Composición por defecto: menos acoplamiento y puedes cambiar piezas en tiempo de ejecución. Herencia cuando hay una relación "es un" estable y quieres compartir comportamiento de verdad.
- "Explica polimorfismo con un ejemplo" → Una interfaz `Notificador` con implementaciones de email, SMS y push; quien la usa no sabe cuál recibe.

**Dónde estudiarlo.**
- [Crafting Interpreters (Robert Nystrom)](https://craftinginterpreters.com/): construyes un lenguaje con clases, herencia y cierres; entiendes los paradigmas desde dentro. (gratis en la web)

---

### Programación funcional e inmutabilidad `Mid`

**Qué es.** Un estilo basado en funciones puras (mismo resultado para la misma entrada y sin efectos secundarios), datos inmutables (no se modifican; se crean versiones nuevas) y funciones como valores (`map`, `filter`, `reduce`, cierres, composición). No hace falta un lenguaje funcional: JavaScript, Python, Java, Kotlin y Rust permiten aplicar estas ideas.

**Por qué importa.** Las funciones puras son fáciles de probar y de razonar: no dependen de nada oculto. La inmutabilidad elimina una clase entera de bugs (alguien modifica un objeto que tú también usabas) y hace segura la concurrencia, porque lo que no cambia no tiene *race conditions*. React se basa en ella: si mutas el estado en lugar de reemplazarlo, la interfaz no se actualiza. El coste: copias extra (mitigado con estructuras persistentes) y, si se abusa, cadenas de funciones difíciles de depurar.

**Cómo reconocerlo en el código.** Funciones que modifican sus argumentos (`lista.sort()` sobre una lista recibida, `obj.campo = x` dentro de un helper); estado global mutable; `reduce` anidados que nadie entiende y que un bucle haría más legible; en React, `state.items.push(x)` en lugar de crear un array nuevo.

**Lo que te preguntan.**
- "¿Qué es una función pura y por qué importa?" → Sin efectos secundarios y determinista; se prueba sin mocks, se puede cachear (memoización) y paralelizar.
- "¿Cómo manejas efectos (base de datos, red) en un estilo funcional?" → Los empujas a los bordes: núcleo puro con la lógica y una capa fina que hace E/S.

**Dónde estudiarlo.**
- [How to Design Programs](https://htdp.org/): enseña diseño de programas con un enfoque funcional y sistemático. (gratis)
- [The Rust Book: Understanding Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html): una forma distinta de controlar la mutación, con préstamos verificados por el compilador. (gratis)

---

### Sistemas de tipos: estático y dinámico, fuerte y débil `Junior`

**Qué es.** Con tipado estático (Java, Go, Rust, TypeScript) los tipos se comprueban antes de ejecutar; con tipado dinámico (Python, JavaScript, Ruby) se comprueban en ejecución. Fuerte o débil es otro eje, menos preciso: cuánto convierte el lenguaje tipos de forma implícita (`"5" * 2` da `10` en JS; en Python es `"55"`, y `"5" + 2` lanza error). Python y Ruby admiten anotaciones de tipo opcionales comprobadas por herramientas externas (mypy, Pyright).

**Por qué importa.** Con la IA escribiendo mucho código, los tipos son una red de seguridad barata: el compilador detecta campos inexistentes, `null` sin tratar y llamadas con argumentos equivocados antes de que llegue a revisión. Por eso TypeScript y Python tipado se han convertido en norma en equipos que usan agentes. El trade-off: más ceremonia y tipos complejos que a veces cuesta leer más que el propio código.

**Cómo reconocerlo en el código.** `any` en TypeScript o `# type: ignore` repartidos para callar al compilador (frecuentes en código generado); validación de datos externos ausente porque "ya hay tipos" (los tipos no existen en ejecución: un JSON de la red hay que validarlo con Zod, Pydantic o similar).

**Lo que te preguntan.**
- "¿Estático o dinámico para un proyecto nuevo?" → Depende de tamaño, equipo y vida esperada; para código que mantendrán varias personas (y agentes), estático o con anotaciones comprobadas en CI.
- "¿Los tipos de TypeScript validan los datos que llegan de una API?" → No: desaparecen al compilar. Hay que validar en ejecución en las fronteras.

**Dónde estudiarlo.**
- [TypeScript Handbook: Type Inference](https://www.typescriptlang.org/docs/handbook/type-inference.html): cómo deduce tipos el compilador sin anotaciones. (gratis)
- [Crafting Interpreters](https://craftinginterpreters.com/): muestra en la práctica la diferencia entre comprobar en compilación y en ejecución. (gratis)

---

### Tipado estructural frente a nominal, e inferencia `Mid`

**Qué es.** En el tipado nominal (Java, C#, Rust) dos tipos son compatibles si se declaran relacionados por nombre (`implements`, herencia). En el estructural (TypeScript, y las interfaces de Go) basta con que tengan la forma correcta: si un objeto tiene los campos y métodos que pide la interfaz, encaja, se haya declarado o no. La inferencia de tipos permite que el compilador deduzca tipos sin anotarlos (`const x = 5` es `number`).

**Por qué importa.** El tipado estructural es cómodo pero permite confusiones: un `UserId` y un `OrderId` que son ambos `string` son intercambiables sin que el compilador avise. Se evita con *branded types* o tipos nominales simulados. La inferencia reduce ruido, pero en las fronteras (funciones públicas, respuestas de API) conviene anotar explícitamente para que el contrato sea visible y los errores salgan donde toca.

**Cómo reconocerlo en el código.** Funciones que reciben varios `string` o `number` del mismo tipo base con significados distintos (`transfer(from: string, to: string, amount: number)`): candidatos a tipos más específicos. Funciones exportadas sin tipo de retorno cuyo tipo inferido cambia sin que nadie lo note.

**Lo que te preguntan.**
- "¿Qué es el *duck typing* y cómo se relaciona con el tipado estructural?" → "Si camina como un pato...": en ejecución en lenguajes dinámicos, en compilación en los estructurales.
- "¿Cómo evitas mezclar dos IDs que son strings en TypeScript?" → *Branded types*: `type UserId = string & { readonly __brand: "UserId" }`.

**Dónde estudiarlo.**
- [TypeScript Handbook: Type Compatibility](https://www.typescriptlang.org/docs/handbook/type-compatibility.html): explicación oficial del tipado estructural y sus diferencias con el nominal. (gratis)
- [TypeScript Handbook: Type Inference](https://www.typescriptlang.org/docs/handbook/type-inference.html): reglas de inferencia, incluida la contextual. (gratis)
