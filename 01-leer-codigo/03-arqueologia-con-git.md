# 03 · Arqueología con git: leer el porqué

El código te dice *qué* hace el sistema. El historial te dice *por qué* está así: qué bug obligó a ese `if` raro, qué incidente explica ese reintento, qué decisión se descartó. Antes de borrar algo que parece absurdo, pregúntale a git. Esto es lo que separa a quien "limpia" código y rompe producción de quien entiende la valla antes de quitarla.

---

### git blame bien usado `Junior`

**Qué es.** `git blame` muestra, para cada línea de un archivo, el último commit que la modificó, su autor y su fecha. Es el punto de partida para llegar al commit, al PR y a la conversación que explican una línea.

**Por qué importa.** El blame "ingenuo" engaña: un commit que reformatea todo el archivo o que mueve una función a otro archivo aparece como autor de todo, y escondes la historia real. Las opciones correctas te llevan al cambio que de verdad introdujo la lógica.

**Cómo reconocerlo en el código.**

```bash
git blame -w -C -C -C -L 120,150 src/billing/invoice.ts
#   -w        ignora cambios de espacios
#   -C        detecta líneas movidas o copiadas desde otros archivos
#             (repetido: busca en más commits; tres veces = en cualquier commit)
#   -L a,b    solo ese rango de líneas
git blame --ignore-revs-file .git-blame-ignore-revs archivo.ts
```

- El archivo `.git-blame-ignore-revs` lista commits de formateo masivo para que blame los salte. GitHub lo respeta automáticamente en su vista de blame si está en la raíz del repo. Configúralo en local con `git config blame.ignoreRevsFile .git-blame-ignore-revs`.
- En la vista de blame de GitHub o del IDE, el botón de "ver blame antes de este cambio" te deja saltar hacia atrás commit a commit.

**Lo que te preguntan.**
- *"Encuentras una condición que parece innecesaria. ¿La quitas?"* → No sin antes ver con blame el commit que la añadió, su mensaje, el PR y el issue. Si no hay explicación, escribo un test que capture el comportamiento actual antes de cambiarlo.

**Dónde estudiarlo.**
- [git blame (documentación oficial)](https://git-scm.com/docs/git-blame): todas las opciones, incluidas `-C`, `-M` e `--ignore-revs-file` (gratis).
- [GitHub: ver y entender archivos](https://docs.github.com/en/repositories/working-with-files/using-files/viewing-and-understanding-files): la vista de blame de GitHub y cómo ignorar commits con `.git-blame-ignore-revs` (gratis).

---

### git log como buscador: -p, -S, -G, -L y --follow `Mid`

**Qué es.** `git log` no solo lista commits: puede buscar en el contenido de los cambios. `-S` (*pickaxe*) encuentra commits que añadieron o quitaron un texto; `-G` los que tocaron líneas que cumplen una regex; `-L` sigue la historia de una función o de un rango de líneas; `--follow` sigue un archivo a través de renombrados; `-p` muestra el diff de cada commit.

**Por qué importa.** Responde preguntas que blame no puede: "¿cuándo desapareció esta validación?" (blame solo ve lo que existe), "¿cómo ha evolucionado esta función en dos años?", "¿quién introdujo por primera vez esta feature flag?". Es arqueología dirigida en lugar de leer cientos de commits.

**Cómo reconocerlo en el código.**

```bash
git log -S "validateCoupon" --oneline          # cuándo apareció o desapareció
git log -G "retry\(\s*\d+" -p -- src/           # cambios en líneas que cumplen la regex
git log -L :calculateTotal:src/cart.ts          # historia de una función
git log -L 40,80:src/cart.ts                    # historia de un rango
git log --follow -p -- src/utils/money.ts       # a través de renombrados
git log --since="2 weeks ago" --stat main       # qué ha cambiado y cuánto
git log --first-parent main                     # solo merges/squash en main
```

Lee bien los mensajes de commit: un repo con mensajes descriptivos (y enlaces a issues) es un repo que se puede mantener. Uno lleno de "fix" y "wip" es una señal de lo que te espera.

**Lo que te preguntan.**
- *"Una validación que existía ya no está. ¿Cómo averiguas cuándo y por qué se quitó?"* → `git log -S "<nombre>"` para encontrar el commit que la eliminó, después su PR y la discusión.

**Dónde estudiarlo.**
- [git log (documentación oficial)](https://git-scm.com/docs/git-log): opciones de búsqueda `-S`, `-G`, `-L` y filtros (gratis).
- [Pro Git, capítulo "Debugging with Git"](https://git-scm.com/book/en/v2/Git-Tools-Debugging-with-Git): blame y bisect explicados con ejemplos (gratis).

---

### git bisect: encontrar el commit que lo rompió `Mid`

**Qué es.** `git bisect` hace una búsqueda binaria en el historial. Le dices un commit bueno y uno malo; git va probando el punto medio y tú (o un script) dices si ese commit está bien o mal. Con 1.000 commits de por medio, encuentras el culpable en unos 10 pasos.

**Por qué importa.** Cuando algo "funcionaba la semana pasada" y nadie sabe qué cambió, bisect te da el commit exacto en minutos, sin leer todo el historial. Con agentes que generan muchos commits pequeños, es todavía más útil. Y obliga a una disciplina sana: necesitas una forma reproducible de decir "bien" o "mal".

**Cómo reconocerlo en el código.**

```bash
git bisect start
git bisect bad HEAD
git bisect good v2.3.0
git bisect run npm test -- tests/checkout.test.ts
# código de salida 0 = bueno, 125 = saltar este commit, 1-127 (salvo 125) = malo
git bisect reset
```

Requisitos para que funcione bien: commits que compilan uno a uno (por eso importan los commits atómicos), un test o script que reproduzca el fallo, y cuidado con cambios de esquema o de datos entre commits.

**Lo que te preguntan.**
- *"Rendimiento degradado entre dos releases con 300 commits. ¿Cómo encuentras la causa?"* → Script que mide y devuelve 0/1 según un umbral, `git bisect run`, y después leer el diff del commit culpable para explicar por qué.

**Dónde estudiarlo.**
- [git bisect (documentación oficial)](https://git-scm.com/docs/git-bisect): incluye `bisect run`, términos personalizados (`old`/`new`) y cómo saltar commits (gratis).
- [Pro Git, capítulo "Debugging with Git"](https://git-scm.com/book/en/v2/Git-Tools-Debugging-with-Git): un recorrido completo de bisect (gratis).

---

### Del commit al PR y al issue: reconstruir la decisión `Senior`

**Qué es.** El commit es el qué; la conversación del *pull request*, el issue enlazado y los documentos de diseño o ADRs son el porqué. Reconstruir una decisión es ir del blame al commit, del commit al PR, y del PR a la discusión, las alternativas descartadas y los comentarios de revisión.

**Por qué importa.** Un senior responde por decisiones, no solo por líneas. Si vas a revertir o rediseñar algo, necesitas saber qué restricción lo motivó (un cliente concreto, un incidente, un límite de un proveedor). Leer historiales de PR también te enseña cómo revisa el equipo: qué se considera bloqueante, qué estilo de comentario se usa, quién decide.

**Cómo reconocerlo en el código.**

```bash
# ¿en qué PR entró este commit? (GitHub CLI)
gh pr list --state merged --search "<sha>"
gh pr view 1234 --comments
# comparar dos versiones de una misma serie de commits (p. ej. tras un rebase)
git range-diff main feature-v1 feature-v2
```

- La página de un commit en GitHub enlaza al PR que lo introdujo.
- Busca ADRs (`docs/adr/0007-usar-colas.md`), RFCs internos o design docs enlazados en la descripción.
- Señales de una buena cultura de historial: PRs con descripción (problema, solución, cómo se probó), enlaces a issues, revisiones con comentarios sustantivos.

**Lo que te preguntan.**
- *"¿Cómo entiendes por qué se tomó una decisión de arquitectura si quien la tomó ya no está?"* → Historial: blame, PR, issue, ADR; después hablar con quien revisó el PR; y documentar lo aprendido en un ADR si no existía.

**Dónde estudiarlo.**
- [GitHub CLI: gh pr list](https://cli.github.com/manual/gh_pr_list): filtros y búsqueda de PRs desde la terminal (gratis).
- [GitHub CLI: gh pr view](https://cli.github.com/manual/gh_pr_view): leer la descripción y los comentarios de un PR sin salir de la terminal (gratis).
- [git range-diff](https://git-scm.com/docs/git-range-diff): comparar dos iteraciones de una serie de commits, útil al re-revisar un PR reescrito (gratis).

---

### El historial como mapa: hotspots y acoplamiento temporal `Senior`

**Qué es.** Analizar el historial completo, no un commit: qué archivos cambian más, cuáles cambian siempre juntos (acoplamiento temporal), cuántas personas tocan cada módulo. Son métricas de comportamiento del equipo sobre el código, no del código en sí.

**Por qué importa.** Dos archivos que siempre cambian juntos sin importarse entre sí delatan una dependencia oculta (un contrato duplicado, una regla de negocio repartida). Un módulo con un único autor es un riesgo de conocimiento. Estas señales guían dónde revisar con más cuidado y qué refactorizar primero, y te dan argumentos con datos en una discusión de arquitectura.

**Cómo reconocerlo en el código.**

```bash
# archivos que más cambian (último año)
git log --since="1 year ago" --format= --name-only | sort | uniq -c | sort -rn | head
# cuántos autores distintos por archivo
git log --format='%an' -- src/billing/ | sort -u | wc -l
```

Para acoplamiento temporal y análisis más finos hay herramientas dedicadas (code-maat y similares, descritas en los libros de abajo).

**Lo que te preguntan.**
- *"¿Cómo priorizarías la deuda técnica en un sistema de diez años?"* → Hotspots (cambio × complejidad), acoplamiento temporal y conocimiento concentrado; atacar lo que más frena el trabajo de hoy, no lo más feo.

**Dónde estudiarlo.**
- [Software Design X-Rays (Pragmatic Bookshelf)](https://pragprog.com/titles/atevol/software-design-x-rays/): análisis del historial para priorizar deuda técnica y detectar acoplamientos (de pago).
- [Your Code as a Crime Scene, 2.ª ed. (Pragmatic Bookshelf)](https://pragprog.com/titles/atcrime2/your-code-as-a-crime-scene-second-edition/): introducción práctica a hotspots y análisis forense de repos (de pago).
