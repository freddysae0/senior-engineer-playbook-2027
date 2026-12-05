# 09 · Code smells y refactoring como vocabulario

Leer bien también es saber *nombrar* lo que ves. "Esto no me gusta" no es un comentario de revisión; "esta función tiene *feature envy* sobre `Invoice`: usa cinco campos suyos y ninguno propio, ¿la movemos?" sí lo es. El catálogo de *code smells* y refactorings de Martin Fowler es el vocabulario común del sector para describir problemas de diseño y su solución. Con agentes que pueden aplicar un refactoring en segundos si se lo pides con precisión, conocer los nombres es todavía más útil.

---

### Code smells: los síntomas con nombre `Mid`

**Qué es.** Un *code smell* es una característica superficial del código que suele indicar un problema de diseño más profundo. No es un bug ni una regla: es una señal para mirar con más atención. El término lo popularizaron Kent Beck y Martin Fowler en el libro *Refactoring*.

**Por qué importa.** Te da categorías para reconocer problemas rápido al leer y un lenguaje compartido para explicarlos en una revisión o una entrevista. También te ayuda a priorizar: no todos los smells merecen arreglarse, y saber su nombre te permite discutir el coste con precisión.

**Cómo reconocerlo en el código.** Los más frecuentes (nombre original en inglés, que es como se usan):

| Smell | Qué ves |
|---|---|
| *Long Function* | Una función que necesita comentarios de sección para entenderse |
| *Large Class* | Una clase con decenas de campos y métodos de responsabilidades distintas |
| *Long Parameter List* | Funciones con 6+ parámetros, varios booleanos |
| *Duplicated Code* | La misma lógica en varios sitios, a veces con pequeñas diferencias |
| *Feature Envy* | Un método que usa más datos de otra clase que de la suya |
| *Data Clumps* | Los mismos 3-4 datos viajando juntos (`street, city, zip`) sin ser un tipo |
| *Primitive Obsession* | Dinero como `number`, emails como `string`, estados como texto libre |
| *Repeated Switches* | El mismo `switch` sobre un tipo repetido en varios archivos |
| *Shotgun Surgery* | Un cambio pequeño obliga a tocar muchos archivos |
| *Divergent Change* | Un archivo que cambia por muchos motivos distintos |
| *Speculative Generality* | Abstracciones para casos futuros que no existen (típico del código generado) |
| *Message Chains* | `a.getB().getC().getD().value` |
| *Middle Man* | Una clase que solo delega en otra |
| *Mutable Data* / *Global Data* | Estado compartido que cualquiera puede cambiar |
| *Comments* (como desodorante) | Comentarios que explican código confuso en vez de aclararlo |

**Lo que te preguntan.**
- *"¿Qué code smells ves en este fragmento y cuál arreglarías primero?"* → Nombrar dos o tres con la evidencia concreta, y priorizar por riesgo y frecuencia de cambio, no por estética.

**Dónde estudiarlo.**
- [Code Smell (martinfowler.com)](https://martinfowler.com/bliki/CodeSmell.html): definición corta del concepto por el propio Fowler (gratis).
- [Refactoring Guru: Code Smells](https://refactoring.guru/refactoring/smells): catálogo ilustrado de smells con ejemplos y refactorings asociados (gratis).
- [Refactoring, 2.ª ed. (Martin Fowler)](https://martinfowler.com/books/refactoring.html): el libro de referencia, con ejemplos en JavaScript (de pago).

---

### Refactorings con nombre `Mid`

**Qué es.** Un refactoring es un cambio en la estructura del código que no cambia su comportamiento observable. Fowler los cataloga con nombre, motivación y pasos: *Extract Function*, *Inline Function*, *Rename Variable*, *Move Function*, *Replace Conditional with Polymorphism*, *Introduce Parameter Object*, *Replace Primitive with Object*, *Split Phase*, entre otros.

**Por qué importa.** Saber el nombre te permite proponer una solución en una línea ("*Introduce Parameter Object* para `street, city, zip`"), pedirle a un agente un cambio preciso y revisar si un "refactor" en un PR realmente es solo un refactor. Un PR etiquetado como refactor que cambia comportamiento es una de las fuentes clásicas de bugs.

**Cómo reconocerlo en el código.**
- En revisión: un PR de refactor no debería cambiar tests (salvo nombres o firmas). Si cambia aserciones, cambia comportamiento.
- Mejor commits separados: primero refactor (tests intactos y en verde), después el cambio funcional.
- Los IDE aplican muchos refactorings de forma segura (renombrar, extraer, mover); si el diff muestra un renombrado hecho a mano con errores, pregunta por qué no se usó la herramienta.

**Lo que te preguntan.**
- *"¿Cómo refactorizas código sin tests?"* → Primero escribir tests de caracterización que fijen el comportamiento actual, después refactorizar en pasos pequeños con esos tests en verde.
- *"¿Cuál es la diferencia entre refactorizar y reescribir?"* → El refactor mantiene el comportamiento en pasos pequeños y verificables; la reescritura cambia la implementación de golpe y pierde, a menudo, comportamientos que nadie documentó.

**Dónde estudiarlo.**
- [Refactoring: catálogo online](https://refactoring.com/catalog/): todos los refactorings del libro con su nombre y un resumen (gratis).
- [refactoring.com](https://refactoring.com/): la página del libro, con material complementario (gratis).

---

### Leer código legacy: seams y tests de caracterización `Senior`

**Qué es.** Michael Feathers define el código legacy como código sin tests. Su libro propone técnicas para entenderlo y cambiarlo con seguridad: los *tests de caracterización* (tests que documentan lo que el código hace hoy, sea correcto o no) y los *seams* (puntos donde puedes cambiar el comportamiento sin editar el código en ese lugar, por ejemplo sustituyendo una dependencia).

**Por qué importa.** La mayor parte del trabajo real es sobre código existente, y cada vez más sobre código generado que nadie del equipo escribió línea a línea. Antes de cambiar algo que no entiendes del todo, fijar su comportamiento con tests te protege y, de paso, es una de las mejores técnicas de lectura: escribir un test te obliga a entender las entradas y salidas.

**Cómo reconocerlo en el código.**
- Dependencias creadas dentro de la función (`new Date()`, `new HttpClient()`, acceso directo a la base de datos) que hacen imposible probarla aislada: ahí hace falta un seam (inyectar la dependencia).
- Funciones enormes con efectos secundarios mezclados: técnica de *sprout method* (escribir lo nuevo en una función nueva y probada, y llamarla desde el código viejo).
- Para leer: escribe un test con una entrada, pon como valor esperado algo absurdo, ejecútalo y copia el valor real que sale. Repite con casos borde. Ahora tienes documentación ejecutable.

**Lo que te preguntan.**
- *"Tienes que cambiar una función de 800 líneas sin tests. ¿Cómo empiezas?"* → Tests de caracterización sobre las entradas que importan, buscar o crear un seam para aislar dependencias, cambios pequeños con los tests en verde, y extraer el código nuevo en funciones probadas.

**Dónde estudiarlo.**
- [Working Effectively with Legacy Code (InformIT)](https://www.informit.com/store/working-effectively-with-legacy-code-9780131177055): el libro de referencia sobre cómo entender y cambiar código sin tests (de pago).
- [Strangler Fig Application (Martin Fowler)](https://martinfowler.com/bliki/StranglerFigApplication.html): sustituir un sistema legacy poco a poco en lugar de reescribirlo (gratis).

---

### Cuándo no tocar lo que lees `Senior`

**Qué es.** Saber reconocer cuándo un código raro tiene una razón, o cuándo cambiarlo cuesta más de lo que aporta. Dos ideas útiles: la *valla de Chesterton* (no quites una valla sin saber por qué alguien la puso) y la *ley de Hyrum* (con suficientes usuarios, cualquier comportamiento observable de tu sistema, documentado o no, tendrá a alguien que dependa de él).

**Por qué importa.** Los agentes "limpian" con mucha facilidad: simplifican un `if` raro, cambian el orden de un resultado, normalizan un formato. Cada uno de esos cambios puede romper un caso que alguien arregló a propósito o un consumidor que dependía de un detalle. Un senior distingue entre deuda que molesta y deuda que importa, y no mezcla limpiezas con cambios funcionales.

**Cómo reconocerlo en el código.**
- Código extraño con un comentario de "no tocar" o un enlace a un issue: lee el issue (ver [03-arqueologia-con-git.md](03-arqueologia-con-git.md)).
- APIs públicas o formatos de salida (orden de campos JSON, mensajes de error, códigos de estado): cambios aparentemente inocuos que rompen clientes.
- PRs de limpieza amplia en módulos que casi no cambian: riesgo sin beneficio.

**Lo que te preguntan.**
- *"Ves código feo pero estable en un módulo que nadie toca. ¿Lo refactorizas?"* → No por estética. Lo refactorizo cuando tenga que cambiarlo, empezando por tests, o si los datos de hotspots muestran que frena al equipo.

**Dónde estudiarlo.**
- [Hyrum's Law](https://www.hyrumslaw.com/): la formulación original, de una línea, con su contexto (gratis).
- [Software Engineering at Google, libro online](https://abseil.io/resources/swe-book): el primer capítulo desarrolla la ley de Hyrum y el coste de cambiar código a lo largo del tiempo (gratis).
