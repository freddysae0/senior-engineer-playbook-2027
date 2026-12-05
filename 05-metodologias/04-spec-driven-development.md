# 04 · Spec-Driven Development (SDD)

*Spec-Driven Development* es la metodología nueva de la era de los agentes. La idea: antes de pedirle código a un agente, se escribe (con su ayuda) una **especificación estructurada** de qué construir y por qué; de ahí sale un plan técnico, de ahí una lista de tareas, y el agente implementa contra todo eso. En 2025 aparecieron las herramientas que le dieron nombre (GitHub Spec Kit, AWS Kiro, Tessl) y en 2026 la práctica se ha extendido, con bastante debate sobre cuándo compensa.

Este archivo refleja el estado a diciembre de 2026. Las herramientas cambian cada pocas semanas: comprueba siempre el README o la documentación oficial antes de usar un comando concreto.

---

### Qué es SDD y sus tres niveles `Mid`

**Qué es.** Un enfoque en el que la especificación, escrita en lenguaje natural estructurado (Markdown), es la **fuente de verdad** compartida entre el humano y el agente, y el código se deriva de ella. Birgitta Böckeler (Thoughtworks), en su análisis publicado en martinfowler.com en octubre de 2025, distingue tres niveles:
- **Spec-first**: escribes una spec antes de la tarea; cuando termina, la spec se olvida.
- **Spec-anchored**: la spec se mantiene después y se usa para evolucionar la funcionalidad.
- **Spec-as-source**: la spec es el artefacto principal; los humanos solo editan la spec y el código se regenera.

La mayoría de herramientas se quedan en spec-first; pocas llegan a spec-anchored y casi ninguna a spec-as-source.

**Por qué importa.** Ataca el problema principal del *vibe coding*: el agente adivina la intención, decide la arquitectura sobre la marcha y deja decisiones sin documentar. Separar **qué** (spec) de **cómo** (plan) y de **en qué orden** (tareas) da puntos de revisión baratos antes de que exista código. El trade-off: mucho Markdown que revisar y un proceso pesado para cambios pequeños.

**El flujo genérico.**
1. **Principios del proyecto** (opcional, una vez): reglas que no se negocian (stack, estándares, testing). Spec Kit lo llama *constitution*; Kiro, *steering*.
2. **Specify**: qué y por qué. Historias de usuario, criterios de aceptación, casos borde. Sin tecnología.
3. **Clarify** (opcional): el agente pregunta por lo que queda ambiguo.
4. **Plan**: cómo. Arquitectura, modelo de datos, contratos, decisiones técnicas.
5. **Tasks**: lista de tareas pequeñas, ordenadas, cada una verificable por separado.
6. **Implement**: el agente ejecuta las tareas, con tests y revisión humana.
7. **Verificar y mantener**: comprobar que el código cumple la spec y actualizar la spec cuando cambie el comportamiento (si no, se pudre como cualquier documento).

**Cuándo sí y cuándo no.** Sí: funcionalidades medianas o grandes con requisitos que se pueden discutir, trabajo largo delegado a agentes, equipos donde varias personas (o agentes) tocan la misma funcionalidad, sistemas existentes donde la intención no está clara. No: bugs pequeños, cambios de una línea, exploración (primero un prototipo), o cuando nadie va a leer las specs.

**Cómo reconocerlo en el repo.** Carpetas como `specs/`, `.specify/` o `.kiro/specs/<funcionalidad>/` con ficheros `spec.md`/`requirements.md`, `plan.md`/`design.md` y `tasks.md`. Un fichero de principios (`constitution.md`, `.kiro/steering/`). PRs que enlazan a la spec que implementan.

**Lo que te preguntan.**
- *¿Qué es Spec-Driven Development y en qué se diferencia de escribir un PRD?* El PRD es para humanos y suele quedarse fuera del repo. En SDD la spec vive en el repo, tiene una estructura que el agente consume, y de ella se derivan plan, tareas y tests.
- *¿Spec-first, spec-anchored o spec-as-source?* Explica los tres y defiende que en 2026 lo realista es spec-anchored para funcionalidades importantes.

**Dónde estudiarlo.**
- [Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl, Birgitta Böckeler (martinfowler.com)](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html): la comparación más rigurosa de las tres herramientas, con los tres niveles y críticas concretas. (gratis)
- [Spec-driven development (Thoughtworks Technology Radar)](https://www.thoughtworks.com/radar/techniques/spec-driven-development): la técnica en "Assess" (noviembre de 2025), con sus advertencias. (gratis)

---

### GitHub Spec Kit `Mid`

**Qué es.** El toolkit open source de GitHub para SDD (licencia MIT), lanzado en septiembre de 2025. Es una CLI llamada `specify` que prepara el repo con plantillas, scripts y comandos (*slash commands*) para el agente que uses: Copilot, Claude Code, Gemini CLI, Codex y unas cuarenta integraciones más, con una opción genérica para el resto. Llegó a la versión 1.0 en 2026 y en diciembre de 2026 su última versión es la 1.4.8.

**Por qué importa.** Es la herramienta de SDD más adoptada y agnóstica del agente: no te ata a un IDE. Su concepto más útil es la **constitución**, un documento de principios del proyecto que se aplica a todas las specs.

**El flujo (versión 1.x).**
1. `/speckit-constitution`: principios del proyecto, una vez.
2. `/speckit-specify`: qué construir y por qué.
3. `/speckit-plan`: decisiones técnicas (stack, almacenamiento, contratos).
4. `/speckit-tasks`: desglose en tareas.
5. `/speckit-implement`: el agente construye.
6. `/speckit-converge`: comprueba el resultado contra la spec; se repiten implement y converge hasta que informa de que ha convergido.

Hay pasos opcionales de calidad (aclarar ambigüedades, checklists de requisitos y análisis de consistencia entre artefactos) y extensiones para corregir bugs (*assess, fix, test*) y para evaluar si una idea merece inversión antes de especificarla. La sintaxis de los comandos ha cambiado entre versiones (`/specify`, `/speckit.specify`, `/speckit-specify`); fíate solo del README de la versión que instales.

**Cuándo sí y cuándo no.** Sí: quieres un proceso SDD completo y portable entre agentes, o un equipo con varios agentes distintos. No: cambios pequeños, o si no vas a revisar los artefactos que genera.

**Con agentes de IA.** El radar de Thoughtworks (abril de 2026) recoge la experiencia de sus equipos: funciona sobre todo en sistemas existentes porque saca a la luz la intención y las restricciones antes; los problemas fueron la **inflación de instrucciones** (la constitución y el contexto crecen hasta degradar al agente, *context rot*), comprobaciones defensivas innecesarias y Markdown muy verboso. Los que más partido le sacan son ingenieros con buenas prácticas de código limpio y arquitectura.

**Lo que te preguntan.**
- *¿Qué pondrías en una constitución?* Alcance, contexto de dominio, versiones de tecnología, estándares de código y testing, estructura del repo. Corta: si crece mucho, mueve guías reutilizables a *skills* o documentos que el agente cargue solo cuando los necesite.

**Dónde estudiarlo.**
- [github/spec-kit](https://github.com/github/spec-kit): repositorio oficial, con el README actualizado de comandos. (gratis)
- [Documentación de Spec Kit](https://github.github.com/spec-kit/): guía oficial de instalación, flujo y proyectos existentes. (gratis)
- [Anuncio de Spec Kit (GitHub Blog)](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/): el porqué del enfoque, contado por GitHub en el lanzamiento. (gratis)
- [GitHub Spec Kit (Thoughtworks Technology Radar)](https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit): experiencia real de equipos, con problemas y soluciones. (gratis)

---

### AWS Kiro `Mid`

**Qué es.** El IDE agéntico de AWS (basado en Code OSS), lanzado en julio de 2025 y disponible de forma general desde noviembre de 2025, con una CLI para la terminal. Su rasgo distintivo son las **specs** integradas en el IDE: por cada funcionalidad genera tres ficheros en `.kiro/specs/<nombre>/`: `requirements.md` (historias de usuario y criterios de aceptación), `design.md` (arquitectura, diagramas de secuencia, manejo de errores, estrategia de test) y `tasks.md` (tareas ejecutables con estado).

**Por qué importa.** Es el ejemplo más claro de SDD con puertas de aprobación: revisas requisitos antes del diseño y diseño antes de las tareas. Introduce dos ideas que merece la pena conocer aunque no uses Kiro:
- **Notación EARS** (*Easy Approach to Requirements Syntax*) para requisitos: `WHEN [condición] THE SYSTEM SHALL [comportamiento]`. Cada requisito es comprobable y se convierte en caso de test.
- **Property-based testing** a partir de la spec: Kiro extrae propiedades que el sistema debe cumplir siempre y genera muchas entradas para comprobarlas, en lugar de unos pocos ejemplos.

**El flujo.** Dos variantes para funcionalidades: **requirements-first** (requisitos → diseño → tareas; para trabajo guiado por producto) y **design-first** (diseño → requisitos → tareas; para requisitos no funcionales estrictos como latencia o cumplimiento normativo, o para portar diseños existentes). Hay **bugfix specs** (comportamiento actual, esperado y lo que no debe cambiar) y una *quick spec* que genera los tres ficheros sin puertas de aprobación. Al ejecutar todas las tareas, Kiro construye un grafo de dependencias y ejecuta en paralelo las independientes. El contexto permanente del proyecto va en ficheros de *steering* (`.kiro/steering/`) y las automatizaciones, en *hooks*.

**Cuándo sí y cuándo no.** Sí: equipos en AWS que quieren SDD integrado con poca configuración. No: si tu equipo no va a usar ese IDE o esa CLI; las ideas (EARS, propiedades) se pueden aplicar con cualquier agente.

**Lo que te preguntan.**
- *¿Qué es EARS y por qué ayuda?* Una plantilla de requisitos que fuerza condición y respuesta explícitas. Elimina ambigüedad y hace que cada requisito sea testeable.

**Dónde estudiarlo.**
- [Specs (documentación de Kiro)](https://kiro.dev/docs/specs/): tipos de spec, ficheros y ejecución de tareas. (gratis)
- [Feature Specs (documentación de Kiro)](https://kiro.dev/docs/specs/feature-specs/): requirements-first frente a design-first y la notación EARS. (gratis)
- [Spec correctness (documentación de Kiro)](https://kiro.dev/docs/specs/correctness/): cómo usa property-based testing para comprobar que el código cumple la spec. (gratis)
- [Kiro is generally available (blog de Kiro)](https://kiro.dev/blog/general-availability/): anuncio de la disponibilidad general, con CLI y tests basados en propiedades. (gratis)

---

### Tessl, OpenSpec y el nivel "spec-as-source" `Senior`

**Qué es.** **Tessl** fue la apuesta más radical: spec-as-source, donde la spec es el artefacto que se mantiene y el código se regenera (presentó su framework en beta cerrada y un registro de specs de librerías en septiembre de 2025). En 2026 se ha reposicionado como plataforma para gestionar el contexto de los agentes (*skills* versionadas y evaluadas), lo que dice mucho de lo difícil que es spec-as-source en la práctica. **OpenSpec** es un framework ligero y open source que trabaja con *deltas*: cada cambio es una propuesta contra una spec persistente que se archiva al aplicarla. Thoughtworks lo subió a "Trial" en su radar de noviembre de 2026 por funcionar bien en código existente y ser *spec-anchored*.

**Por qué importa.** Te permite situar cualquier herramienta nueva en el mapa: ¿la spec se tira, se mantiene o sustituye al código? Böckeler compara spec-as-source con el *Model-Driven Development* de los 2000, que fracasó en aplicaciones de negocio por rigidez y sobrecarga, y advierte del riesgo de juntar esa rigidez con el no determinismo de los LLMs.

**Con agentes de IA.** La lección de 2026: lo que funciona es especificar **cambios** (deltas) sobre una spec viva y pequeña, no regenerar sistemas enteros desde documentos.

**Lo que te preguntan.**
- *¿Crees que el código dejará de ser el artefacto principal?* Respuesta matizada: para partes concretas y bien acotadas, quizá; en general, el código sigue siendo la verdad que se ejecuta, y la spec es la verdad sobre la intención. Hay que mantener las dos alineadas.

**Dónde estudiarlo.**
- [OpenSpec (Thoughtworks Technology Radar)](https://www.thoughtworks.com/radar/tools/openspec): por qué pasó a "Trial" y sus límites. (gratis)
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec): repositorio oficial. (gratis)
- [Tessl launches spec-driven framework and registry (blog de Tessl)](https://tessl.io/blog/tessl-launches-spec-driven-framework-and-registry/): el planteamiento original de spec-as-source. (gratis)

---

### Críticas a SDD y cómo usarlo sin dogma `Senior`

**Qué es.** Las objeciones principales, recogidas por Böckeler y por el radar de Thoughtworks:
- **Sobrecarga de revisión**: specs largas, repetitivas y verbosas; a veces revisar el código es más rápido.
- **Talla única**: un bug pequeño convertido en varias historias de usuario con decenas de criterios de aceptación.
- **Falsa sensación de control**: el agente ignora partes de la spec (por ejemplo, duplica código que la spec decía reutilizar) o aplica reglas de la constitución donde no tocan.
- **Frontera difusa** entre requisitos funcionales y diseño técnico.
- **Specs que se pudren**: si no se actualizan con el código, mienten.
- **La "bitter lesson"**: escribir reglas detalladas a mano para la IA podría no escalar a medida que los modelos mejoran.

**Por qué importa.** En una entrevista o en un equipo, adoptar SDD sin criterio es tan malo como rechazarlo. El valor real está en el **pensamiento previo** (qué, por qué, casos borde, restricciones), no en el número de ficheros generados.

**Cómo usarlo bien.**
- Escala el proceso al tamaño del cambio: spec completa para funcionalidades, una issue con criterios de aceptación para lo pequeño.
- Lee y recorta lo que genera el agente. Una spec que nadie ha leído no especifica nada.
- Convierte los criterios de aceptación en tests ([02](02-tdd.md)) o en propiedades: es lo que de verdad ata al agente.
- Mantén la constitución corta y versionada.
- Revisa el diff contra la spec, no solo contra los tests.

**Lo que te preguntan.**
- *¿Cuándo no usarías SDD?* Cambios pequeños, exploración, problemas donde la spec sería más larga que el código, o equipos sin disciplina para mantenerla.
- *¿Cómo evitas que la spec y el código diverjan?* Specs como parte del PR, revisión de ambos a la vez, criterios convertidos en tests, y specs por funcionalidad pequeñas en lugar de un documento gigante.

**Dónde estudiarlo.**
- [Spec-driven development: unpacking one of 2025's key new AI-assisted engineering practices (Thoughtworks)](https://www.thoughtworks.com/insights/blog/agile-engineering-practices/spec-driven-development-unpacking-2025-new-engineering-practices): visión equilibrada de qué aporta y qué riesgos tiene. (gratis)
- [Harness engineering for coding agent users, Birgitta Böckeler (martinfowler.com)](https://www.martinfowler.com/articles/exploring-gen-ai/harness-engineering.html): el marco más amplio de 2026: specs, contexto, tests y sensores como el "arnés" que hace fiable a un agente. (gratis)
