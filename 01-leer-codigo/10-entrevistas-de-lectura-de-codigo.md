# 10 · Entrevistas basadas en leer código

Las entrevistas técnicas se están moviendo hacia lo que pide el trabajo real: entender código que no escribiste, encontrar el bug, revisar un PR, auditar lo que produjo una IA. Cuando un asistente resuelve en segundos un problema clásico de algoritmos, esa prueba mide poco; leer, depurar y decidir sigue diciendo mucho. Este archivo recoge los formatos documentados públicamente o reportados por candidatos, qué evalúan y cómo prepararlos.

Una advertencia sobre las fuentes: casi todo lo que hay sobre formatos concretos son experiencias de candidatos en foros y webs de preparación, no descripciones oficiales de las empresas. Los formatos cambian por equipo y por año. Úsalos para practicar el tipo de ejercicio, no como guion exacto, y confirma el formato con quien te entreviste.

---

### Revisión de código contra un design doc `Mid`

**Qué es.** Te dan un documento de diseño y el código que supuestamente lo implementa, y tienes que revisarlo como si fuera un PR: escribir comentarios, sin modificar el código. En una ronda presencial reportada en MongoDB, el material eran unas 200 líneas de TypeScript, y se evaluaba el manejo de `null`/`undefined`, la calidad de las interfaces, los bugs de lógica de negocio comparando con el documento y si los tests eran razonables.

**Por qué importa.** Es el trabajo diario de un senior con agentes: tienes una especificación (el issue, el design doc) y un código que dice cumplirla. La habilidad clave no es encontrar errores de estilo, sino detectar dónde el código *no hace lo que el documento pide* o hace algo que el documento no contempla.

**Cómo reconocerlo en el código.** Cómo abordarlo:
1. Lee el design doc primero y extrae una lista numerada de requisitos y reglas (incluidos los casos borde que menciona).
2. Recorre el código buscando cada requisito; marca los que faltan, los que están mal y los que sobran.
3. Pasa la checklist de corrección de [04-code-review.md](04-code-review.md): nulls, límites, errores, concurrencia.
4. Revisa los tipos/interfaces: ¿permiten estados inválidos? ¿Hay campos opcionales que deberían ser una unión discriminada? (Ver [06-leer-tipos-typescript.md](06-leer-tipos-typescript.md).)
5. Revisa los tests contra los requisitos: ¿qué regla del documento no tiene test?
6. Prioriza y etiqueta los comentarios (bloqueante, sugerencia, pregunta). Empieza por los más graves.

**Lo que te preguntan.**
- *"¿Cuál es el problema más grave que has encontrado y por qué?"* → El que rompe un requisito del documento o corrompe datos, con el escenario concreto que lo dispara.
- *"¿Qué tests añadirías?"* → Uno por cada requisito sin cubrir y por cada bug que encontraste, empezando por los casos borde del documento.

**Dónde estudiarlo.**
- [PracHub: Code review of TypeScript against a design doc](https://prachub.com/interview-questions/code-review-of-typescript-against-a-design-doc-nulls-interfaces-logic-bugs-tests): descripción reportada de la ronda de MongoDB (gratis, contenido aportado por candidatos).
- [Google: What to Look For in a Code Review](https://google.github.io/eng-practices/review/reviewer/looking-for.html): la lista de qué mirar, que sirve de esqueleto para la respuesta (gratis).

---

### Revisar y mejorar PRs hechos con IA `Senior`

**Qué es.** Te dan varios pull requests, algunos asistidos por IA, y tienes que entenderlos, revisarlos y mejorar algo. En una ronda presencial reportada en Anthropic (categoría de fundamentos de ingeniería), se pedía revisar cuatro PRs de TypeScript: explicar la intención de cada uno, rastrear el código de alrededor para entender el contexto, escribir comentarios de revisión respaldados por evidencia, elegir una mejora de alto valor e implementarla con una verificación enfocada, y auditar cualquier afirmación o cambio generado por IA antes de presentar el resultado.

**Por qué importa.** Es literalmente la tesis de este playbook convertida en entrevista: el código lo escribe una máquina y el candidato tiene que leerlo, decidir qué importa y responder por ello. Evalúa juicio (qué mejora eliges y por qué), rigor (evidencia en cada comentario) y escepticismo sano ante lo que dice la IA.

**Cómo reconocerlo en el código.** Cómo abordarlo:
1. Para cada PR, escribe en una frase su intención. Si no puedes, ese es tu primer comentario.
2. Sal del diff: *find references* y lectura de los llamadores para ver el impacto (ver [05-leer-codigo-generado-por-ia.md](05-leer-codigo-generado-por-ia.md), cambios fuera del diff).
3. Cada comentario con evidencia: archivo, línea, escenario que falla, y si puedes, un test que lo demuestre.
4. Audita las afirmaciones: si la descripción dice "añade validación y tests", comprueba ambas cosas.
5. Elige *una* mejora con el mejor ratio impacto/riesgo y justifícala; impleméntala con un test que falle antes y pase después.
6. Si usas IA durante la entrevista, verifica en voz alta lo que te devuelve.

**Lo que te preguntan.**
- *"De todo lo que has visto, ¿qué arreglarías primero y por qué?"* → El fallo con mayor impacto y probabilidad (seguridad, corrupción de datos, contrato roto), no el más fácil.
- *"El PR dice que está probado. ¿Lo está?"* → Respuesta con evidencia: qué tests existen, si prueban el comportamiento, si fallan sin el cambio.

**Dónde estudiarlo.**
- [PracHub: Review and improve four AI-assisted TypeScript pull requests](https://prachub.com/interview-questions/review-and-improve-four-ai-assisted-typescript-pull-requests): descripción reportada de la ronda de Anthropic (gratis, contenido aportado por candidatos).
- [Claude Code: best practices (Anthropic)](https://www.anthropic.com/engineering/claude-code-best-practices): cómo trabaja la propia empresa con agentes; útil para entender qué esperan de la verificación (gratis).

---

### Bug Squash (Stripe) y entrevistas de debugging `Mid`

**Qué es.** En las entrevistas de debugging no escribes código desde cero: recibes un código existente con un fallo y tienes que entenderlo, formular hipótesis y arreglarlo. La ronda más conocida es la de Stripe, que los candidatos llaman *Bug Squash* (también aparece como *Bug Bash*): entre 45 y 60 minutos en un repositorio desconocido y bien escrito, a menudo un proyecto open source conocido, con un test que falla o un issue abierto. Según varias fuentes, se valora el método y el diagnóstico más que llegar a arreglarlo todo. Otras empresas tienen formatos parecidos: guías de preparación describen rondas de depuración de un codebase en Meta y de revisión de código o análisis de causa raíz en Google.

**Por qué importa.** Mide exactamente lo que el trabajo exige: entrar en código ajeno, navegar con herramientas, leer stack traces y tests, y razonar en voz alta. Es difícil de preparar memorizando, y fácil de preparar practicando el método de [01-entrar-en-un-repo-desconocido.md](01-entrar-en-un-repo-desconocido.md) y las herramientas de [02-herramientas-de-lectura.md](02-herramientas-de-lectura.md).

**Cómo reconocerlo en el código.** Guion de trabajo durante la ronda:
1. **Reproduce:** ejecuta el test que falla y lee el error completo.
2. **Orienta:** README, estructura, dónde vive el código que el test ejercita (dos minutos, no veinte).
3. **Hipótesis en voz alta** antes de buscar: "creo que el problema está en cómo se parsea X, porque el error dice Y".
4. **Comprueba** con la herramienta adecuada: breakpoint, un `print` dirigido, `rg` del mensaje, `git log` del archivo.
5. **Acota:** si la hipótesis falla, dilo y formula otra. El entrevistador evalúa cómo reaccionas.
6. **Arregla lo mínimo** y ejecuta el test, y después los de alrededor para no romper otra cosa.
7. **Explica** la causa raíz y qué test añadirías para que no vuelva.

**Lo que te preguntan.**
- *"¿Qué estás pensando ahora mismo?"* (te lo preguntarán varias veces) → Ten siempre una hipótesis explícita y el siguiente paso para comprobarla.
- *"¿Cómo sabes que tu arreglo no rompe nada más?"* → Tests de alrededor, *find references* del código tocado, y un test nuevo para el caso.

**Dónde estudiarlo.**
- [Blind: Stripe bug squash interview](https://www.teamblind.com/post/stripe-bug-squash-interview-gyamarmf): hilo de candidatos sobre la ronda (puede requerir cuenta para leerlo completo).
- [Blind: why isn't Stripe's bug squash style more widely used?](https://www.teamblind.com/post/why-isnt-stripes-bug-squash-debugging-interview-style-more-widely-used-hkzsddkz): discusión sobre por qué este formato predice mejor el trabajo real (puede requerir cuenta).
- [Guía de entrevistas de Stripe (aced.io, antes Exponent)](https://www.aced.io/guides/stripe-software-engineer-interview): describe la ronda de Bug Bash, la de integración y el resto del proceso (gratis).
- [Debugging interviews (aced.io, antes Exponent)](https://www.aced.io/courses/practical-coding-interviews/debugging-interviews): los tres formatos habituales (debugging, revisión "encuentra el bug" y causa raíz) con ejemplos de empresas (parte del contenido puede ser de pago).

---

### Reverse code review y defender tu propio código `Mid`

**Qué es.** Dos formatos emparentados. En la *reverse code review* el candidato revisa código que le da el entrevistador, que contiene a propósito problemas leves y graves; puede ser por escrito (un PR asíncrono) o en vivo. En el formato inverso, el candidato entrega código (un ejercicio para casa o una muestra propia) y la entrevista consiste en preguntas sobre ese código: por qué tomó cada decisión, qué cambiaría, cómo lo probó, cómo escalaría.

**Por qué importa.** El primero mide comprensión de código y comunicación, sobre todo el tono al criticar. El segundo mide si entiendes y puedes defender lo que entregas. Con IA, este segundo formato gana valor: si un agente escribió tu ejercicio y no sabes explicar por qué está hecho así, se nota en cinco minutos.

**Cómo reconocerlo en el código.**
- **Reverse review:** sigue el orden de [04-code-review.md](04-code-review.md), separa claramente lo grave de lo menor, propone soluciones y cuida el tono (comenta el código, no a la persona). Reconoce también lo que está bien.
- **Defender tu código:** antes de la entrevista, relee tu entrega como si fuera de otro y prepara respuestas a: decisiones de diseño, partes difíciles, qué probaste y qué no, alternativas descartadas, qué harías con más tiempo o con 100 veces más datos. Los ejercicios para casa suelen evaluar también la calidad de los commits y el lint, como el ejercicio público de silverorange para desarrolladores Node/React.

**Lo que te preguntan.**
- *"¿Por qué elegiste esta estructura y no otra?"* → Una decisión concreta con su trade-off, y qué te haría cambiarla.
- *"¿Qué es lo peor de este código?"* → Responder con honestidad y criterio; decir "nada" es mala señal.

**Dónde estudiarlo.**
- [Work sample tests: reverse code review (Jacob Kaplan-Moss)](https://jacobian.org/2021/dec/15/wst-reverse-review/): cómo diseñar y evaluar una revisión inversa como prueba de selección; útil para entender qué se espera del candidato (gratis).
- [18F: guía de la entrevista de code review (archivo en GitHub)](https://github.com/18F/eng-hiring/blob/main/_guide/_pages/interviews/code-review.md): el formato en el que el candidato defiende su propio código, con las preguntas estándar que se hacían. El repositorio está archivado; la web original ya no está en línea (gratis).
- [silverorange: exercise-node-react-developer](https://github.com/silverorange/exercise-node-react-developer): ejemplo público de ejercicio para casa (API en Node + cliente React) que evalúa también commits y calidad del código (gratis).

---

### Rondas con IA permitida u obligatoria `Mid`

**Qué es.** Rondas de código donde el candidato puede, o debe, usar un asistente de IA. Canva lo anunció en junio de 2025: espera que los candidatos de backend, machine learning y frontend usen herramientas como Copilot, Cursor o Claude, y sustituyó su prueba de fundamentos de informática por una de "programación asistida por IA". Según guías de preparación, Meta sustituyó una de sus rondas de código presenciales por una de 60 minutos con un asistente integrado, sobre un proyecto pequeño de varios archivos ya existente.

**Por qué importa.** Lo que se evalúa en estas rondas es justo leer y decidir: Canva dice valorar que el candidato aclare requisitos, use la IA para lo rutinario, revise todo lo que genera y explique sus decisiones, y penaliza delegar la solución entera en la IA o correr a añadir funcionalidades. En la práctica, son entrevistas de lectura de código con un generador de código al lado.

**Cómo reconocerlo en el código.** Cómo abordarlas:
- Entiende el código existente antes de pedir nada al asistente (método de entrada en 5 minutos).
- Pide tareas pequeñas y bien definidas; lee cada respuesta antes de aceptarla y dilo en voz alta ("esto usa un método que no existe en esta versión; lo cambio").
- Ejecuta y prueba cada paso; no acumules código sin verificar.
- Explica tus decisiones como si el asistente no existiera: el entrevistador evalúa tu criterio, no el del modelo.

**Lo que te preguntan.**
- *"¿Por qué has aceptado esa sugerencia?"* → Porque la has leído, entiendes qué hace, encaja con el código existente y la has probado. Si no puedes decir eso, no la aceptes.

**Dónde estudiarlo.**
- [Canva: Yes, you can use AI in our interviews](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/): el anuncio oficial y el razonamiento detrás del cambio (gratis).
- [Canva: AI interview success](https://www.canva.dev/blog/engineering/ai-interview-success/): qué evalúan y qué distingue a quien aprueba de quien no (gratis).
- [interviewing.io: Meta's AI-assisted coding interview](https://interviewing.io/blog/how-to-use-ai-in-meta-s-ai-assisted-coding-interview-with-real-prompts-and-examples): descripción del formato de Meta con ejemplos de uso del asistente (gratis).

---

### Cómo practicar las entrevistas de lectura `Junior`

**Qué es.** Un plan para entrenar estos formatos con material público, sin depender de bancos de preguntas.

**Por qué importa.** Leer código bajo presión y en voz alta es una habilidad distinta de leerlo tranquilo. Se mejora con repeticiones cortas y cronometradas, grabándote o con alguien que haga de entrevistador.

**Cómo reconocerlo en el código.** Ejercicios:
- **Bug Squash casero:** elige un repo de [11-plan-de-practica.md](11-plan-de-practica.md), pide a alguien (o a un agente, en una rama) que introduzca un bug sutil y rompa un test; tienes 45 minutos para encontrarlo hablando en voz alta.
- **Review contra spec:** coge un issue cerrado de un proyecto open source, lee solo el issue, escribe qué esperas ver, y después revisa el PR que lo cerró. Compara tus comentarios con los de los revisores reales.
- **PR de IA:** pide a un agente que implemente una funcionalidad pequeña en un repo que conozcas y revisa el resultado con la checklist de [05-leer-codigo-generado-por-ia.md](05-leer-codigo-generado-por-ia.md). Anota cuántos problemas encontraste y de qué tipo.
- **Defensa:** explica en cinco minutos el último código que hayas entregado: decisiones, trade-offs, qué probaste.

**Lo que te preguntan.**
- *"Cuéntame la última vez que encontraste un bug importante en una revisión."* → Prepara una historia concreta: el contexto, cómo lo detectaste (qué te hizo sospechar), el impacto que habría tenido y qué cambiaste en el proceso.

**Dónde estudiarlo.**
- [GitHub: About pull request reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews): para practicar revisiones reales en proyectos open source (gratis).
- [Good First Issue](https://goodfirstissue.dev/): issues sencillos de proyectos open source, útiles para el ejercicio de "review contra spec" y para contribuir (gratis).
