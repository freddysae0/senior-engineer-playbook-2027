# 11 · Plan de práctica

Leer código se aprende leyendo código, igual que escribir se aprende escribiendo. La diferencia es que casi nadie lo practica a propósito: lo hacemos solo cuando un bug nos obliga. Este archivo te da material (repos buenos de distintos tamaños), un plan de ocho semanas con ejercicios concretos y los libros que vale la pena leer.

---

### Repos open source para practicar lectura `Junior`

**Qué es.** Una selección de repositorios bien escritos, ordenados por tamaño, para practicar el método de [01-entrar-en-un-repo-desconocido.md](01-entrar-en-un-repo-desconocido.md). Empieza por los pequeños: terminar un repo entero da más confianza que perderse en uno enorme.

**Por qué importa.** Leer buen código calibra tu criterio: sabes cómo se ve un proyecto cuidado y reconoces antes lo que falla en el tuyo. Leer código de distintos lenguajes y estilos te prepara para revisar lo que un agente genere en cualquiera de ellos.

**Cómo reconocerlo en el código.**

| Tamaño | Repo | Lenguaje | Para qué sirve |
|---|---|---|---|
| Muy pequeño | [vercel/ms](https://github.com/vercel/ms) | TypeScript | Muy poco código y tests claros. Ideal para tu primera lectura completa |
| Pequeño | [sindresorhus/ky](https://github.com/sindresorhus/ky) | TypeScript | Cliente HTTP sobre `fetch`: reintentos, hooks, tipos cuidados |
| Pequeño | [go-chi/chi](https://github.com/go-chi/chi) | Go | Router HTTP idiomático; middlewares y árbol de rutas |
| Pequeño | [spf13/cobra](https://github.com/spf13/cobra) | Go | Librería de CLIs; cómo se estructura una API pública en Go |
| Mediano | [expressjs/express](https://github.com/expressjs/express) | JavaScript | El framework web clásico; seguir una petición por los middlewares |
| Mediano | [pallets/flask](https://github.com/pallets/flask) | Python | Microframework con código y tests muy legibles |
| Mediano | [encode/httpx](https://github.com/encode/httpx) | Python | Cliente HTTP síncrono y asíncrono, con tipos |
| Mediano | [honojs/hono](https://github.com/honojs/hono) | TypeScript | Framework web moderno multi-runtime; tipos avanzados |
| Mediano | [colinhacks/zod](https://github.com/colinhacks/zod) | TypeScript | Validación con inferencia de tipos; ver cómo se construyen tipos complejos |
| Mediano | [fastapi/fastapi](https://github.com/fastapi/fastapi) | Python | Framework sobre tipos de Python; buena documentación enlazada al código |
| Grande | [pocketbase/pocketbase](https://github.com/pocketbase/pocketbase) | Go | Backend completo en un binario: base de datos, auth, API |
| Grande | [caddyserver/caddy](https://github.com/caddyserver/caddy) | Go | Servidor web con arquitectura de módulos |
| Grande | [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | TypeScript | Aplicación React compleja con estado y renderizado en canvas |
| Grande | [redis/redis](https://github.com/redis/redis) | C | Código C de referencia; estructuras de datos y bucle de eventos |
| Muy grande | [calcom/cal.com](https://github.com/calcom/cal.com) | TypeScript | Monorepo de producto real; ideal para "seguir una petición" |
| Muy grande | [twentyhq/twenty](https://github.com/twentyhq/twenty) | TypeScript | CRM open source: NestJS, GraphQL, React, modelo de datos rico |
| Muy grande | [django/django](https://github.com/django/django) | Python | Proyecto maduro con historial y discusiones de PR ejemplares |
| Muy grande | [microsoft/vscode](https://github.com/microsoft/vscode) | TypeScript | Para practicar navegación en un monorepo enorme con LSP |
| Comparativa | [gothinkster/realworld](https://github.com/gothinkster/realworld) | Varios | La misma app en decenas de stacks: compara lenguajes y arquitecturas |

**Lo que te preguntan.**
- *"¿Qué código has leído últimamente que te haya parecido bien escrito y por qué?"* → Ten una respuesta preparada con un repo de esta lista y dos decisiones concretas que te gustaron.

**Dónde estudiarlo.**
- [The Architecture of Open Source Applications](https://aosabook.org/en/): explicaciones de arquitectura de proyectos open source escritas por sus autores; léelo junto al código (gratis).
- [Good First Issue](https://goodfirstissue.dev/): issues abiertos para pasar de leer a contribuir (gratis).

---

### Plan de ocho semanas `Mid`

**Qué es.** Un plan de 3-4 horas por semana que recorre todo el capítulo con ejercicios concretos y un entregable cada semana. Puedes hacerlo solo, pero rinde el doble en pareja: cada uno revisa los entregables del otro.

**Por qué importa.** La lectura de código mejora con práctica deliberada: ejercicios con un objetivo, límite de tiempo y comprobación. Sin plan, solo lees cuando algo falla, y nunca entrenas las partes difíciles.

**Cómo reconocerlo en el código.**

| Semana | Tema | Ejercicio | Entregable |
|---|---|---|---|
| 1 | Método de entrada | Aplica el método de 90 minutos a `vercel/ms` y después a `go-chi/chi` | Dos mapas: entrypoints, datos y un camino entero con archivo:línea |
| 2 | Herramientas | En `express`, responde solo con LSP, `rg` y ast-grep: ¿dónde se registran las rutas? ¿quién llama a `next()`? ¿cuántos `catch` vacíos hay? | Lista de preguntas con el comando o atajo que las respondió |
| 3 | Debugger y stack traces | En `flask`, pon un breakpoint en el despacho de rutas y sigue una petición entera con *step into*. Rompe algo a propósito y lee el traceback | Diagrama de secuencia de una petición |
| 4 | Arqueología con git | En `django`, elige 3 líneas raras; con `blame -w -C`, `log -S` y el PR, explica por qué existen. Haz un `bisect` sobre un bug que tú mismo introduzcas en un repo de práctica | Tres "porqués" con enlaces al commit y al PR |
| 5 | Code review | Elige 3 PRs ya fusionados de `cal.com` o `twenty`. Revísalos sin mirar los comentarios; después compara con los de los revisores reales | Tus comentarios con Conventional Comments y qué se te escapó |
| 6 | Código de IA | Pide a un agente una funcionalidad pequeña en un repo que ya conozcas. Revísala con la checklist de [05](05-leer-codigo-generado-por-ia.md): dependencias, tests, errores silenciados, cambios fuera del alcance, afirmaciones | Informe de revisión con cada hallazgo clasificado |
| 7 | Tipos y otros lenguajes | Lee los tipos públicos de `zod` o `hono` y explica tres. Lee la implementación de RealWorld en un lenguaje que no conozcas | Tu fila de la chuleta para ese lenguaje y tres tipos explicados |
| 8 | Infra y simulacro | Revisa el Dockerfile, un workflow de CI y una migración de un repo grande. Haz un simulacro de Bug Squash de 45 minutos en voz alta | Lista de riesgos de infraestructura y grabación o notas del simulacro |

Hábitos para después del plan:
- **Diario:** 15 minutos leyendo un PR de un proyecto open source que uses.
- **Semanal:** un repo nuevo con el método de 90 minutos, alternando lenguajes.
- **Siempre:** cada vez que un agente te entregue código, escribe en una frase qué hace antes de aceptarlo.

**Lo que te preguntan.**
- *"¿Cómo has mejorado tu capacidad para trabajar con código ajeno?"* → Describe una práctica concreta y regular (como este plan) y un resultado: un bug encontrado, un onboarding más rápido, una revisión que evitó un incidente.

**Dónde estudiarlo.**
- [Exercism](https://exercism.org/): para la semana 7, ejercicios con soluciones de la comunidad que leer en el lenguaje nuevo (gratis).
- [Google Engineering Practices: Code Review](https://google.github.io/eng-practices/review/): referencia de la semana 5 (gratis).

---

### Libros `Mid`

**Qué es.** Los libros que mejor cubren la lectura y comprensión de código, del más directo al más general.

**Por qué importa.** Los artículos dan trucos; los libros dan modelos mentales. Estos cuatro o cinco cubren casi todo lo que hay detrás de este capítulo.

**Cómo reconocerlo en el código.** Orden recomendado:
1. **The Programmer's Brain** (Felienne Hermans): cómo procesa el código la memoria, por qué cuesta leer código ajeno y ejercicios concretos para mejorar. El más directo para este capítulo.
2. **Working Effectively with Legacy Code** (Michael Feathers): entender y cambiar código sin tests; seams y tests de caracterización.
3. **Refactoring, 2.ª ed.** (Martin Fowler): el vocabulario de smells y refactorings, con ejemplos en JavaScript.
4. **Code Reading** (Diomidis Spinellis): el clásico sobre leer código open source real. Es de 2003 y sus ejemplos están en C, pero las técnicas siguen vigentes.
5. **A Philosophy of Software Design** (John Ousterhout): criterio para juzgar diseño y complejidad, útil para comentarios de revisión.
6. **Your Code as a Crime Scene** y **Software Design X-Rays** (Adam Tornhill): leer el historial de git para entender un sistema.
7. **Software Engineering at Google** (varios autores): capítulos de code review, testing y la ley de Hyrum. Gratis online.

**Lo que te preguntan.**
- *"¿Qué libro técnico te ha cambiado la forma de trabajar?"* → Elige uno que hayas leído de verdad y una práctica concreta que adoptaste por él.

**Dónde estudiarlo.**
- [The Programmer's Brain (Manning)](https://www.manning.com/books/the-programmers-brain) (de pago).
- [Working Effectively with Legacy Code (InformIT)](https://www.informit.com/store/working-effectively-with-legacy-code-9780131177055) (de pago).
- [Refactoring, 2.ª ed. (martinfowler.com)](https://martinfowler.com/books/refactoring.html) (de pago).
- [Code Reading (página del autor)](https://www.spinellis.gr/codereading/) (de pago).
- [A Philosophy of Software Design (Stanford)](https://web.stanford.edu/~ouster/cgi-bin/book.php) (de pago).
- [Your Code as a Crime Scene, 2.ª ed. (Pragmatic Bookshelf)](https://pragprog.com/titles/atcrime2/your-code-as-a-crime-scene-second-edition/) y [Software Design X-Rays (Pragmatic Bookshelf)](https://pragprog.com/titles/atevol/software-design-x-rays/) (de pago).
- [Software Engineering at Google (abseil.io)](https://abseil.io/resources/swe-book) (gratis).
