# 04 · Code review: leer para decidir

Revisar código es leer con una decisión al final: aprobar, pedir cambios o bloquear. En 2026 la mayoría de los PRs que revisas los ha escrito, total o parcialmente, un agente, y el volumen de código por revisar ha crecido mucho más que el número de revisores. Revisar bien, rápido y en el orden correcto es hoy una de las habilidades centrales del puesto.

---

### El estándar de una revisión `Junior`

**Qué es.** El criterio con el que apruebas o no un cambio. La guía de Google lo resume así: aprueba cuando el cambio mejora claramente la salud general del código, aunque no sea perfecto. El objetivo es mejora continua, no perfección; y el revisor es responsable de lo que aprueba tanto como el autor.

**Por qué importa.** Sin un estándar explícito, las revisiones oscilan entre el sello de goma ("LGTM" sin leer) y el bloqueo eterno por gustos personales. Las dos cosas son caras. Con código generado por IA el riesgo es el sello de goma: el diff "parece" bien porque está bien formateado y tiene tests. Tu aprobación significa "he leído esto y respondo por ello".

**Cómo reconocerlo en el código.** Señales de una cultura de revisión sana: PRs pequeños, descripción con contexto y cómo se probó, comentarios que explican el porqué, distinción entre bloqueante y opcional, tiempos de respuesta cortos. Señales de una enferma: PRs de 3.000 líneas aprobados en 4 minutos, hilos de 40 comentarios sobre estilo, nadie revisa los tests.

**Lo que te preguntan.**
- *"¿Cuándo apruebas un PR que no es como tú lo habrías escrito?"* → Cuando mejora el código, es correcto, se puede mantener y la diferencia es de preferencia, no de calidad. Dejo la preferencia como comentario no bloqueante.
- *"¿Para qué sirve el code review además de encontrar bugs?"* → Compartir conocimiento, mantener consistencia, que al menos dos personas entiendan cada cambio. Los estudios con equipos grandes muestran que la transferencia de conocimiento es uno de sus resultados principales.

**Dónde estudiarlo.**
- [Google Engineering Practices: Code Review](https://google.github.io/eng-practices/review/): la guía pública de Google para autores y revisores; la referencia más citada (gratis).
- [Google: The Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html): el criterio de aprobación y cómo resolver desacuerdos (gratis).
- [Software Engineering at Google, cap. 9 "Code Review"](https://abseil.io/resources/swe-book/html/ch09.html): por qué y cómo revisan en Google a escala (gratis).
- [Expectations, Outcomes, and Challenges of Modern Code Review (Microsoft Research)](https://www.microsoft.com/en-us/research/publication/expectations-outcomes-and-challenges-of-modern-code-review/): estudio empírico sobre qué se consigue realmente con las revisiones (gratis).

---

### En qué orden leer un PR `Mid`

**Qué es.** Un orden de lectura que va de lo general a lo particular, para no gastar atención en detalles de un cambio que quizá no debería existir. Google lo propone en tres pasos: vista general, partes principales, y el resto en orden lógico.

**Por qué importa.** Si empiezas por el primer archivo alfabético, te pasas diez minutos en un helper antes de descubrir que el diseño entero está mal. Revisando primero el diseño ahorras tiempo al autor (recibe el comentario importante pronto) y a ti.

**Cómo reconocerlo en el código.** El orden:
1. **Descripción e issue.** ¿Qué problema resuelve? ¿Hace falta? Si no puedes explicarlo en una frase, pide contexto antes de leer código.
2. **Forma del diff.** Lista de archivos y tamaños: ¿toca cosas que no debería (config, CI, lockfile, migraciones, otros módulos)?
3. **Diseño.** El archivo central del cambio. ¿Encaja con la arquitectura? ¿Está en la capa correcta? ¿Hay una forma más simple?
4. **Tests.** Antes de la implementación: te dicen qué cree el autor que hace el código, y revelas huecos.
5. **Implementación línea a línea.** Corrección, errores, seguridad (ver el siguiente tema).
6. **Detalles.** Nombres, comentarios, estilo que el linter no cubre.
7. **Ejecútalo** si el cambio es delicado: rama en local, prueba manual, test que debería fallar sin el cambio.

**Lo que te preguntan.**
- *"Te llega un PR de 600 líneas. ¿Cómo lo revisas?"* → Contexto y forma primero, después el diseño en el archivo central, tests antes que implementación, y si el diseño no convence, paro y lo comento antes de entrar en detalles.

**Dónde estudiarlo.**
- [Google: Navigating a CL in Review](https://google.github.io/eng-practices/review/reviewer/navigate.html): los tres pasos de lectura y qué hacer si el diseño falla (gratis).
- [Google: What to Look For in a Code Review](https://google.github.io/eng-practices/review/reviewer/looking-for.html): diseño, funcionalidad, complejidad, tests, nombres, comentarios y contexto (gratis).

---

### Checklist de corrección: nulls, límites, errores, concurrencia y seguridad `Mid`

**Qué es.** Las categorías de bugs que aparecen una y otra vez y que un revisor busca de forma sistemática, línea a línea, en el código que cambia.

**Por qué importa.** El linter y el compilador cubren el estilo y parte de los tipos; los tests cubren lo que el autor pensó. Lo que queda (el caso que nadie pensó) es el trabajo del revisor. Tener la lista interiorizada hace que la revisión sea rápida y reproducible, y es exactamente lo que evalúan las entrevistas de code review.

**Cómo reconocerlo en el código.**

| Categoría | Qué buscar |
|---|---|
| Nulls y vacíos | `!` o `?.` que esconden un caso no pensado; listas vacías; `find` que devuelve `undefined`; strings vacíos tratados como válidos |
| Límites | *off-by-one*, paginación, fechas y zonas horarias, dinero en `float`, división por cero, enteros que desbordan |
| Errores | `catch` vacíos o que solo registran; promesas sin `await`; errores convertidos en `null` sin avisar; reintentos sin límite ni backoff |
| Concurrencia | *check-then-act* (leer, decidir, escribir sin bloqueo ni transacción); estado compartido mutable; operaciones no idempotentes reintentadas; carreras entre peticiones del mismo usuario |
| Transacciones | efectos externos (emails, eventos, pagos) dentro o fuera de la transacción sin pensar qué pasa si falla una parte |
| Seguridad | entrada sin validar; SQL o comandos construidos con strings; autorización ausente (¿este usuario puede ver *este* recurso?); secretos en código o logs; SSRF en URLs que da el usuario |
| Rendimiento | consultas N+1, bucles con llamadas de red, cargar tablas enteras en memoria, falta de índices para las consultas nuevas |
| Compatibilidad | cambios de contrato de API, migraciones que bloquean tablas, eventos con formato nuevo que los consumidores viejos no entienden |

**Lo que te preguntan.**
- *"¿Qué es lo primero que buscas en un endpoint nuevo?"* → Autenticación y autorización a nivel de recurso, validación de entrada, y qué pasa con errores y reintentos.
- *"Ves `if (!user) return null` en un servicio. ¿Qué preguntas?"* → Quién recibe ese `null` y qué hace con él; si debería ser un error explícito (404, excepción de dominio) en vez de un valor que se propaga en silencio.

**Dónde estudiarlo.**
- [OWASP Code Review Guide](https://owasp.org/www-project-code-review-guide/): guía para revisar código con foco en seguridad (gratis).
- [OWASP Top 10:2025](https://owasp.org/Top10/2025/): las categorías de riesgo web más frecuentes en su edición vigente (gratis).
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/): fichas cortas por tema (inyección, autorización, logging) para comprobar un patrón concreto (gratis).
- [A Code Review Checklist (Michaela Greiler)](https://www.michaelagreiler.com/code-review-checklist-2/): lista de preguntas por área, pensada para equipos (gratis).

---

### Tests que no prueban nada `Mid`

**Qué es.** Tests que pasan siempre, independientemente de si el código funciona: sin aserciones, con aserciones triviales, que comprueban el mock en vez del comportamiento, o que repiten la implementación dentro del test. Dan una falsa sensación de cobertura.

**Por qué importa.** Un 90 % de cobertura con tests vacíos es peor que un 60 % con tests reales, porque nadie desconfía. Los agentes de IA generan este tipo de tests con frecuencia, sobre todo cuando se les pide "añade tests hasta que pase el CI". Revisar los tests es revisar la red de seguridad de todo lo demás.

**Cómo reconocerlo en el código.**
- `expect(result).toBeDefined()` o `assert response is not None` como única aserción.
- El test mockea la función que dice probar: `jest.mock("./priceCalculator")` en `priceCalculator.test.ts`.
- El valor esperado se calcula con la misma lógica que el código (`expect(total).toBe(items.reduce(...))`): si la lógica está mal, el test también.
- Snapshot enormes que nadie lee, actualizados en el mismo PR que cambia el comportamiento.
- Tests con `try/catch` que se tragan el fallo, o `async` sin `await` (terminan antes de comprobar nada).
- Solo el camino feliz; ningún test de error, borde o permiso.

Prueba rápida: rompe a propósito la implementación (cambia un `>` por `>=`) y ejecuta los tests. Si siguen en verde, no protegen nada. Las herramientas de *mutation testing* automatizan esta idea.

**Lo que te preguntan.**
- *"Este PR trae 15 tests nuevos. ¿Cómo sabes si son buenos?"* → Leo qué comportamiento comprueba cada uno, busco mocks del sujeto bajo prueba y aserciones triviales, y rompo la implementación para ver si fallan.

**Dónde estudiarlo.**
- [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html): diferencias entre dobles de prueba y cuándo un mock prueba la implementación en vez del comportamiento (gratis).
- [Testing on the Toilet: Don't Overuse Mocks (Google)](https://testing.googleblog.com/2013/05/testing-on-toilet-dont-overuse-mocks.html): ficha corta sobre tests que se rompen o no prueban nada por exceso de mocks (gratis).
- [Stryker Mutator](https://stryker-mutator.io/): mutation testing para JS/TS, C# y Scala; mide si los tests detectan cambios en el código (gratis).
- [PIT](https://pitest.org/): mutation testing para Java y la JVM (gratis).

---

### Nombres, legibilidad y diseño `Mid`

**Qué es.** Lo que hace que el código se pueda leer y cambiar dentro de un año: nombres que dicen lo que hacen, funciones con una responsabilidad, abstracciones en la capa correcta, complejidad proporcional al problema.

**Por qué importa.** El código se lee muchas más veces de las que se escribe, y ahora lo escribe una máquina en segundos: lo caro es leerlo. Un nombre engañoso (`getUser` que también crea el usuario si no existe) es un bug latente. El diseño es el comentario de revisión con más impacto y el que menos herramientas automáticas detectan.

**Cómo reconocerlo en el código.**
- Nombres: verbos para funciones con efectos, sustantivos para datos, booleanos que se leen como pregunta (`isExpired`, no `flag`). Nombres que mienten tras un cambio.
- Funciones que hacen varias cosas separadas por comentarios de sección.
- Abstracciones con una sola implementación y sin perspectiva de otra (sobreingeniería), o lógica de negocio copiada en tres sitios (falta abstracción).
- Lógica de dominio en el controlador o en la consulta SQL; detalles de infraestructura filtrándose al dominio.
- Comentarios que explican *qué* (sobran si el código es claro) frente a los que explican *por qué* (valiosos).

**Lo que te preguntan.**
- *"¿Cómo das feedback de diseño sin que parezca una opinión personal?"* → Lo ligo a un coste concreto (este acoplamiento obliga a tocar tres módulos para añadir un método de pago), propongo una alternativa y distingo si es bloqueante.

**Dónde estudiarlo.**
- [A Philosophy of Software Design (Stanford)](https://web.stanford.edu/~ouster/cgi-bin/book.php): complejidad, módulos profundos y nombres; vocabulario preciso para comentarios de diseño (de pago).
- [Google: What to Look For in a Code Review](https://google.github.io/eng-practices/review/reviewer/looking-for.html): secciones de diseño, complejidad, nombres y comentarios (gratis).

---

### Priorizar y redactar comentarios: Conventional Comments `Mid`

**Qué es.** La forma de escribir los comentarios para que el autor sepa qué es obligatorio, qué es una sugerencia y qué es una pregunta. Conventional Comments propone un formato con etiqueta y decoración: `issue (blocking): ...`, `suggestion (non-blocking): ...`, `nitpick: ...`, `question: ...`, `praise: ...`. Google usa prefijos parecidos: `Nit:`, `Optional:`/`Consider:`, `FYI:`.

**Por qué importa.** El mismo comentario sin etiqueta puede leerse como orden o como idea al aire, y genera discusiones o cambios innecesarios. Etiquetar te obliga a priorizar: si todo es bloqueante, nada lo es. El tono importa: comenta el código, no a la persona, y explica el porqué.

**Cómo reconocerlo en el código.** Ejemplos:

```text
issue (blocking): si `applyCoupon` falla después de cobrar, el pago queda
hecho sin pedido. ¿Movemos el cobro al final o lo hacemos idempotente?

suggestion (non-blocking): `getActiveUsers` filtra en memoria; con el índice
de `status` se podría filtrar en la consulta.

question: ¿por qué 3 reintentos aquí y 5 en `syncInvoices`? ¿Es intencional?

nitpick: `data2` -> `pendingInvoices`.

praise: el test de concurrencia con dos peticiones simultáneas está muy bien.
```

Prioridad al revisar: corrección y seguridad > diseño y mantenibilidad > tests > legibilidad > estilo. El estilo que pueda comprobar un linter, que lo compruebe el linter.

**Lo que te preguntan.**
- *"¿Cómo redactas un comentario sobre un problema grave a alguien más senior que tú?"* → Igual que a cualquiera: concreto, con el escenario que falla, una pregunta o propuesta, y etiquetado como bloqueante. Los hechos no dependen de la jerarquía.

**Dónde estudiarlo.**
- [Conventional Comments](https://conventionalcomments.org/): el formato completo con etiquetas, decoraciones y ejemplos (gratis).
- [Google: How to Write Code Review Comments](https://google.github.io/eng-practices/review/reviewer/comments.html): tono, explicar el porqué y marcar la severidad (gratis).

---

### Revisar un PR grande `Senior`

**Qué es.** Estrategias para revisar cambios de cientos o miles de líneas sin perder calidad: pedir que se dividan, revisar por commits, separar lo mecánico de lo sustancial, y revisar en local cuando el diff no basta.

**Por qué importa.** La calidad de una revisión cae en picado con el tamaño: en un diff gigante, la atención se agota y los bugs pasan. Los agentes producen PRs grandes con facilidad. Un senior sabe cuándo revisar y cuándo devolver el PR pidiendo que se parta, y lo justifica.

**Cómo reconocerlo en el código.**
- **Pide dividir** si mezcla refactor + feature + formateo. La guía de Google sobre CLs pequeños da los argumentos.
- **Revisa por commits** si el autor los ha hecho atómicos y con buenos mensajes.
- **Filtra archivos** en GitHub por extensión o carpeta; marca como vistos los generados (lockfiles, snapshots, código generado de OpenAPI/protobuf) tras comprobar que vienen de un cambio de fuente legítimo.
- **Separa lo mecánico:** un renombrado masivo se revisa comprobando el comando que lo produjo, no las 400 líneas.
- **Revisa en local:** `gh pr checkout 1234`, ejecuta los tests, navega con el LSP; el diff web no tiene *go to definition* completo.
- **Haz dos pasadas:** una de diseño (comentario temprano si no convence) y otra de detalle.
- **Re-revisión:** tras cambios, mira solo los commits nuevos o usa `git range-diff` si se reescribió la historia.

**Lo que te preguntan.**
- *"Un compañero abre un PR de 2.500 líneas generado con un agente y tiene prisa. ¿Qué haces?"* → Reviso la descripción y el diseño primero; si es divisible, propongo cómo partirlo (con la prisa como argumento: varios PRs pequeños se revisan antes que uno enorme); si no lo es, reviso por capas y en local, y dejo claro qué he revisado a fondo y qué no.

**Dónde estudiarlo.**
- [Google: Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html): por qué los cambios pequeños se revisan mejor y cómo dividirlos (gratis).
- [GitHub: filtrar archivos en un pull request](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/filtering-files-in-a-pull-request): filtrar por tipo y ocultar archivos ya vistos (gratis).
- [GitHub: About pull request reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews): tipos de revisión, comentarios y aprobaciones (gratis).

---

### Revisores de IA y revisión humana en 2026 `Senior`

**Qué es.** Hoy es habitual que un bot de IA haga una primera pasada sobre cada PR (GitHub Copilot code review y herramientas similares) y que los propios agentes de código abran PRs. El revisor humano no desaparece: cambia de foco hacia lo que la máquina no puede juzgar.

**Por qué importa.** Los revisores automáticos son buenos encontrando patrones locales (un null sin comprobar, una variable sin usar) y malos juzgando si el cambio es el correcto para el negocio, si encaja con la arquitectura o si rompe un supuesto que vive en otro servicio. Además, generan ruido: si aceptas todos sus comentarios, el PR crece y se desvía. Tu trabajo es decidir qué comentarios del bot importan y revisar lo que el bot no ve: intención, diseño, riesgo.

**Cómo reconocerlo en el código.**
- Comentarios del bot resueltos con un "fixed" automático por otro agente sin que nadie lo compruebe.
- PRs abiertos por un agente: lee la descripción como una afirmación a verificar (ver [05-leer-codigo-generado-por-ia.md](05-leer-codigo-generado-por-ia.md)).
- Reglas de repo que exigen aprobación humana para rutas sensibles (`CODEOWNERS` en auth, pagos, infraestructura).

**Lo que te preguntan.**
- *"Si ya hay una IA que revisa los PRs, ¿qué aporta un revisor humano?"* → Juicio sobre intención y diseño, contexto de negocio y de otros sistemas, decisión de riesgo, y responsabilidad: alguien tiene que responder por lo que se despliega.

**Dónde estudiarlo.**
- [GitHub Copilot coding agent](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent): cómo funciona un agente que abre PRs y qué controles de revisión propone GitHub (gratis).
- [Software Engineering at Google, cap. 9 "Code Review"](https://abseil.io/resources/swe-book/html/ch09.html): los objetivos de la revisión que siguen vigentes aunque cambie quién escribe el código (gratis).
