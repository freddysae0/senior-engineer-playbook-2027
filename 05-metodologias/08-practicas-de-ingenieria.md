# 08 · Prácticas de ingeniería

Son las prácticas del día a día que hacen que un equipo grande pueda cambiar código rápido sin romper producción: cómo se ramifica, cómo se activa una funcionalidad, cómo se nombran commits y versiones, cómo se revisa, cómo se toman y documentan decisiones, y cómo se decide qué es "terminado". Con agentes generando gran parte del código, estas prácticas son las **barandillas**: definen qué entra, cómo se revisa y cómo se deshace.

---

### Trunk-based development vs GitFlow `Mid`

**Qué es.** **Trunk-based development (TBD)**: todos integran en una única rama principal (`main`) con mucha frecuencia, como mínimo a diario, mediante ramas muy cortas (horas, uno o dos días) o directamente. Lo que no está terminado se oculta con *feature flags*. **GitFlow** (Vincent Driessen, 2010): ramas de larga duración (`develop`, `main`) más ramas de *feature*, *release* y *hotfix*. **GitHub flow** es un punto intermedio simple: ramas cortas desde `main`, PR y merge.

**Por qué importa.** Las ramas largas acumulan divergencia y acaban en *merges* dolorosos e integración tardía de errores. DORA identifica el trunk-based development como una de las capacidades que predicen alto rendimiento. El propio Driessen añadió en 2020 una nota a su artículo: para software que se entrega de forma continua (como las aplicaciones web) recomienda algo más simple como GitHub flow; GitFlow tiene sentido para software con varias versiones mantenidas a la vez (aplicaciones instalables, librerías con ramas de soporte).

**Cuándo sí y cuándo no.** TBD: equipos con CI sólida, buenos tests y despliegue continuo. GitFlow: productos con versiones numeradas mantenidas en paralelo. TBD sin tests automáticos fiables es peligroso; empieza por los tests.

**Con agentes de IA.** Los agentes trabajan mejor con ramas cortas y cambios pequeños: menos conflictos, revisiones más fáciles. Varios agentes trabajando en paralelo sobre ramas largas generan conflictos que nadie quiere resolver. Integrar a menudo en `main`, cada cambio detrás de un flag si hace falta, es la configuración más segura.

**Cómo reconocerlo en el repo.** TBD: ramas que viven horas, PRs pequeños, `main` siempre desplegable, flags en el código. GitFlow: ramas `develop`, `release/x.y`, `hotfix/...`.

**Lo que te preguntan.**
- *¿Trunk-based o GitFlow?* Para un servicio web con despliegue continuo, trunk-based con feature flags. GitFlow solo si mantienes varias versiones publicadas a la vez.
- *¿Cómo integras a diario algo que tarda tres semanas?* Partiéndolo en cambios pequeños que no rompen nada, ocultos tras un feature flag o con *branch by abstraction*.

**Dónde estudiarlo.**
- [Trunk Based Development](https://trunkbaseddevelopment.com/): la referencia completa, con variantes según el tamaño del equipo. (gratis)
- [Patterns for Managing Source Code Branches, Martin Fowler](https://martinfowler.com/articles/branching-patterns.html): análisis profundo de todas las estrategias de ramas y sus trade-offs. (gratis)
- [A successful Git branching model, Vincent Driessen](https://nvie.com/posts/a-successful-git-branching-model/): el artículo original de GitFlow, con la nota de 2020 de su autor. (gratis)
- [Trunk-based development (dora.dev)](https://dora.dev/capabilities/trunk-based-development/): la capacidad según la investigación de DORA. (gratis)

---

### Feature flags `Mid`

**Qué es.** Condiciones en el código que activan o desactivan comportamiento sin desplegar de nuevo. Pete Hodgson distingue cuatro tipos por propósito y duración: **release toggles** (ocultar trabajo a medias; vida corta), **experiment toggles** (tests A/B), **ops toggles** (apagar algo costoso en un incidente, *kill switch*) y **permission toggles** (funcionalidades por cliente o plan; vida larga).

**Por qué importa.** Separan **desplegar** (poner el código en producción) de **lanzar** (activarlo para usuarios). Esto permite trunk-based development, lanzamientos progresivos (1 %, 10 %, 100 %), probar en producción con usuarios internos y desactivar algo en segundos sin *rollback*. El coste: cada flag es una rama en el código y multiplica las combinaciones posibles. Los flags que no se retiran se convierten en deuda técnica.

**Con agentes de IA.** Ideal para lanzar código generado de forma controlada: activas para un porcentaje pequeño, observas ([05](05-odd-y-eval-driven.md)) y amplías. Pide también al agente que elimine flags viejos: es un trabajo mecánico que hace bien.

**Cómo reconocerlo en el código.** Llamadas como `flags.isEnabled("new-checkout", user)`, un servicio de flags (LaunchDarkly, Unleash, Flagsmith o propio) y, en equipos maduros, fecha de caducidad o responsable por flag. El estándar abierto OpenFeature define una API común para no atarse a un proveedor.

**Lo que te preguntan.**
- *¿Qué riesgos tienen los feature flags?* Combinaciones no probadas, flags olvidados que nadie se atreve a quitar, lógica dispersa. Mitigación: tipos de flag claros, caducidad y limpieza como parte de la Definition of Done.

**Dónde estudiarlo.**
- [Feature Toggles (aka Feature Flags), Pete Hodgson (martinfowler.com)](https://martinfowler.com/articles/feature-toggles.html): el artículo de referencia, con los cuatro tipos y cómo gestionarlos. (gratis)
- [OpenFeature](https://openfeature.dev/): el estándar abierto (proyecto de la CNCF) para APIs de feature flags. (gratis)

---

### Conventional Commits `Junior`

**Qué es.** Una convención para los mensajes de commit: `tipo(ámbito opcional): descripción`. Los tipos básicos son `feat` (funcionalidad nueva) y `fix` (corrección); se usan también `docs`, `refactor`, `test`, `chore`, `ci`, `perf`, etc. Un cambio incompatible se marca con `!` tras el tipo o con un pie `BREAKING CHANGE:`. La versión vigente de la especificación es la 1.0.0.

**Por qué importa.** Un historial legible y, sobre todo, **automatizable**: herramientas como semantic-release o release-please calculan la siguiente versión SemVer y generan el *changelog* a partir de los commits (`fix` → *patch*, `feat` → *minor*, *breaking* → *major*).

**Con agentes de IA.** Los agentes siguen esta convención con mucha fiabilidad si está en sus instrucciones, y un linter de commits en CI (commitlint) lo garantiza. Kent Beck propone además separar en commits distintos los cambios estructurales (refactor) de los de comportamiento, algo que también puedes pedir a un agente.

```text
feat(billing): permitir pago fraccionado en 3 cuotas
fix(auth): renovar token antes de que expire la sesión
feat(api)!: eliminar el endpoint /v1/orders
```

**Lo que te preguntan.**
- *¿Por qué importa el formato de los commits?* Legibilidad del historial, revisión más fácil y versionado y changelogs automáticos.

**Dónde estudiarlo.**
- [Conventional Commits 1.0.0 (en español)](https://www.conventionalcommits.org/es/v1.0.0/): la especificación oficial traducida. (gratis)
- [release-please (Google)](https://github.com/googleapis/release-please): herramienta que genera versiones y changelogs a partir de Conventional Commits. (gratis)

---

### Semantic Versioning (SemVer) `Junior`

**Qué es.** Un esquema de versiones `MAYOR.MENOR.PARCHE` (la especificación vigente es la 2.0.0). Incrementas **MAYOR** cuando haces cambios incompatibles en la API, **MENOR** cuando añades funcionalidad compatible y **PARCHE** cuando corriges errores compatibles. Las versiones `0.y.z` son de desarrollo inicial: cualquier cosa puede cambiar. Admite sufijos de prerelease (`1.0.0-beta.1`).

**Por qué importa.** Es un contrato con quienes dependen de tu librería o API: les dice qué actualizaciones son seguras. Los gestores de paquetes se apoyan en él (`^1.2.3` acepta `1.x` compatibles). El problema real es que "incompatible" es más amplio de lo que parece: cualquier comportamiento observable acabará teniendo a alguien que dependa de él (la ley de Hyrum).

**Con agentes de IA.** Al actualizar dependencias con agentes o bots, SemVer te dice qué revisar con lupa (las *major*). Y al publicar, un agente puede romper la compatibilidad sin darse cuenta; herramientas que detectan cambios en la API pública en CI lo evitan.

**Lo que te preguntan.**
- *¿Qué versión publicas si cambias el tipo de retorno de una función pública?* Mayor, porque rompe a los consumidores.
- *¿Qué dice la ley de Hyrum?* Con suficientes usuarios, todo comportamiento observable de tu sistema tendrá a alguien que dependa de él, esté documentado o no.

**Dónde estudiarlo.**
- [Versionado Semántico 2.0.0 (en español)](https://semver.org/lang/es/): la especificación oficial traducida. (gratis)
- [Hyrum's Law](https://www.hyrumslaw.com/): la ley explicada por su autor, en una página. (gratis)

---

### Cultura de code review `Mid`

**Qué es.** La práctica de que otra persona revise cada cambio antes de integrarlo, y las normas de equipo sobre cómo hacerlo: qué se revisa (diseño, corrección, tests, legibilidad, seguridad), cuánto se tarda en responder, cómo se escriben los comentarios y cuándo se aprueba. La guía pública de Google lo resume en un criterio: aprobar cuando el cambio **mejora claramente la salud del código**, aunque no sea perfecto.

**Por qué importa.** La revisión detecta errores, reparte conocimiento y mantiene la coherencia del código. Mal hecha, es el mayor cuello de botella de un equipo: PRs enormes, días esperando, discusiones de estilo que debería resolver un linter, o aprobaciones automáticas sin leer.

**Con agentes de IA.** Este es el tema que más ha cambiado. Con agentes, el volumen de código a revisar se multiplica y **la revisión se convierte en el trabajo principal del ingeniero**. Prácticas que ayudan:
- PRs pequeños (de nuevo, lotes pequeños). Pide al agente cambios acotados.
- La descripción del PR explica el porqué y enlaza a la issue o spec. Exige que el autor (humano) entienda y defienda cada línea, aunque la escribiera un agente.
- Automatiza lo automatizable: formato, lint, tipos, tests, y revisores de IA como primer filtro. Pero la aprobación final y la responsabilidad son humanas.
- Revisa con más cuidado lo que los agentes hacen mal: seguridad, manejo de errores, concurrencia, tests que no comprueban nada, duplicación de código existente.
- Modelos como "Ship / Show / Ask" ayudan a decidir qué cambios necesitan revisión previa y cuáles no.

**Cómo reconocerlo en un equipo.** Tiempo de primera respuesta medido en horas, PRs de menos de unos cientos de líneas, comentarios etiquetados por importancia (por ejemplo, con *Conventional Comments*: `nit:`, `suggestion:`, `issue:`), CODEOWNERS para las partes sensibles.

**Lo que te preguntan.**
- *¿Qué buscas cuando revisas un PR?* Primero diseño y si resuelve el problema correcto; después corrección, tests, casos borde y seguridad; al final legibilidad. El estilo lo resuelve el linter.
- *¿Cómo revisas código generado por IA?* Igual que el humano, pero sin presumir intención: compruebo que hace lo que pide la issue, que los tests prueban comportamiento real, que no duplica utilidades existentes y que el manejo de errores y la seguridad son correctos. El autor del PR responde por él.

**Dónde estudiarlo.**
- [Google Engineering Practices: Code Review](https://google.github.io/eng-practices/review/): las guías públicas de Google para revisores y autores. (gratis)
- [Ship / Show / Ask, Rouan Wilsenach (martinfowler.com)](https://martinfowler.com/articles/ship-show-ask.html): un modelo para decidir qué cambios necesitan revisión previa. (gratis)
- [Conventional Comments](https://conventionalcomments.org/): formato para que los comentarios de revisión indiquen su intención y su prioridad. (gratis)

---

### Design docs y RFCs (Google, Uber) `Senior`

**Qué es.** Documentos escritos **antes** de construir algo importante, para pensar el diseño y recoger feedback de forma asíncrona. En Google, un *design doc* típico incluye contexto y alcance, objetivos y **no-objetivos**, el diseño propuesto (APIs, datos, diagramas), **alternativas consideradas** y aspectos transversales (seguridad, privacidad, observabilidad). En Uber y muchas otras empresas el formato se llama **RFC** (*Request for Comments*) y circula para comentarios antes de decidir.

**Por qué importa.** Escribir obliga a pensar con precisión, y los errores de diseño son baratos de corregir en un documento y carísimos en producción. En empresas grandes es **la forma en que se toman y se defienden decisiones técnicas** y una vía principal para demostrar seniority (promociones a Staff se apoyan mucho en estos documentos). El coste: tiempo; no todo cambio lo merece. Uber aprendió que, al crecer, el proceso necesita niveles (más o menos revisión según el impacto) y herramientas para encontrar los documentos.

**El flujo.**
1. Problema y contexto: por qué ahora, qué pasa si no se hace.
2. Objetivos y no-objetivos (estos evitan discusiones infinitas).
3. Diseño propuesto, al nivel de detalle necesario para decidir.
4. Alternativas con sus trade-offs, incluida "no hacer nada".
5. Riesgos, plan de despliegue, métricas de éxito.
6. Revisión con un plazo y una persona que decide. Sin ambas cosas, el documento no cierra nunca.

**Cuándo sí y cuándo no.** Sí: cambios que afectan a varios equipos, decisiones difíciles de revertir, sistemas nuevos, migraciones. No: cambios pequeños y reversibles, donde es más rápido construir un prototipo.

**Con agentes de IA.** Un agente puede ayudarte a escribir un design doc (explorar el código, redactar alternativas, buscar casos borde), pero las decisiones y los trade-offs deben ser tuyos. A la inversa, un design doc aprobado es un contexto excelente para el agente que va a implementar.

**Lo que te preguntan.**
- *Cuéntame un design doc que hayas escrito.* Problema, alternativas que consideraste, por qué elegiste una, qué objeciones recibiste y qué pasó después. Es una pregunta de comportamiento muy frecuente en entrevistas senior.
- *¿Qué hace bueno a un design doc?* Que deje claro el problema, los no-objetivos y las alternativas con sus trade-offs, y que sea lo bastante corto para que lo lean.

**Dónde estudiarlo.**
- [Design Docs at Google, Malte Ubl](https://www.industrialempathy.com/posts/design-docs-at-google/): estructura, ciclo de vida y cuándo no merece la pena escribir uno. (gratis)
- [Scaling Engineering Teams via RFCs, Gergely Orosz](https://blog.pragmaticengineer.com/scaling-engineering-teams-via-writing-things-down-rfcs/): cómo funcionaba el proceso de RFCs en Uber y por qué escribir escala. (gratis)

---

### ADRs (Architecture Decision Records) `Mid`

**Qué es.** Documentos cortos que registran **una** decisión de arquitectura: contexto, decisión, alternativas y consecuencias. Michael Nygard propuso el formato en 2011. Viven en el repo (por ejemplo, `docs/adr/0007-usar-postgres.md`), son inmutables y, si una decisión cambia, se escribe otro ADR que sustituye al anterior.

**Por qué importa.** Responden a la pregunta que todo el mundo hace meses después: "¿por qué está hecho así?". Son más ligeros que un design doc y quedan junto al código.

**Con agentes de IA.** Un agente que lee los ADRs del repo no "arregla" decisiones deliberadas creyendo que son errores. Inclúyelos en el contexto del agente.

**Lo que te preguntan.**
- *¿Diferencia entre un ADR y un design doc?* El design doc explora y propone antes de decidir; el ADR registra una decisión tomada, de forma breve y permanente.

**Dónde estudiarlo.**
- Este tema se desarrolla en el capítulo de arquitectura: [04-arquitectura](../04-arquitectura/).
- [Documenting Architecture Decisions, Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions): el artículo que propuso el formato. (gratis)
- [adr.github.io](https://adr.github.io/): plantillas y herramientas de la comunidad. (gratis)

---

### Definition of Done `Junior`

**Qué es.** La lista compartida de condiciones que debe cumplir cualquier trabajo para considerarse **terminado**. En Scrum es el compromiso asociado al Incremento. Ejemplo: código revisado, tests automáticos en verde, documentación actualizada, desplegado en producción detrás de un flag, métricas y alertas configuradas, flag antiguo eliminado.

**Por qué importa.** Sin ella, "terminado" significa cosas distintas para cada persona y el trabajo pendiente se esconde ("está hecho, solo falta probarlo"). Una DoD exigente es una forma de proteger la calidad. Distínguela de los **criterios de aceptación**, que son específicos de cada historia.

**Con agentes de IA.** Un agente da el trabajo por terminado cuando "parece" terminado. Una DoD explícita y, sobre todo, **automatizada** (CI, checks, hooks, instrucciones del agente que le exigen evidencia) es lo que le hace terminar de verdad. Añade puntos específicos: "el autor humano ha leído y entiende el diff", "no se han modificado tests para que pasen".

**Lo que te preguntan.**
- *¿Diferencia entre Definition of Done y criterios de aceptación?* La DoD aplica a todo el trabajo y es de calidad; los criterios de aceptación son funcionales y propios de cada historia.

**Dónde estudiarlo.**
- [What is a Definition of Done? (Scrum.org)](https://www.scrum.org/resources/what-definition-done): explicación oficial y ejemplos. (gratis)

---

### Estimación: story points y #NoEstimates `Mid`

**Qué es.** Los **story points** son una estimación relativa de tamaño (esfuerzo, complejidad, incertidumbre), a menudo con la serie de Fibonacci y técnicas como *planning poker*. La **velocidad** es cuántos puntos completa un equipo por sprint. **#NoEstimates** es un movimiento (Woody Zuill, Vasco Duarte, Neil Killick, en torno a 2012) que cuestiona el valor de estimar cada tarea y propone partir el trabajo en piezas pequeñas de tamaño parecido y **contarlas**, usando datos históricos de throughput para prever.

**Por qué importa.** Las estimaciones se piden siempre; el problema es usarlas mal: como compromisos, para comparar equipos o para medir personas. Ron Jeffries, a quien se atribuye la invención de los story points en XP, escribió en 2019 que, si los inventó, lo siente un poco: la idea original era solo un apaño para hablar de "días ideales" sin confundir a los stakeholders, y desaconseja usarlos para predecir fechas o comparar equipos. Para un senior, lo importante es entender **para qué** se estima (decidir prioridades, coordinar con otros, ver si algo cabe en un plazo) y elegir el método más barato que sirva a ese fin.

**Con agentes de IA.** Las estimaciones de esfuerzo de implementación pierden sentido cuando un agente escribe el código en minutos; lo que sigue siendo incierto es entender el problema, decidir, revisar, integrar y desplegar. Por eso las previsiones basadas en flujo real (throughput, cycle time) y el *appetite* de Shape Up envejecen mejor que los puntos.

**Cómo reconocerlo en un equipo.** Planning poker y gráficos de velocidad (story points); o historias partidas a un tamaño similar, previsiones probabilísticas ("85 % de probabilidad de terminar antes del día X") y conversación sobre alcance en vez de sobre horas (#NoEstimates y Kanban).

**Lo que te preguntan.**
- *¿Por qué no convertir story points en horas?* Porque son relativos y del equipo; convertirlos los transforma en compromisos de tiempo y pierden su función.
- *Te piden una fecha para algo grande e incierto. ¿Qué haces?* Pregunto para qué decisión se necesita la fecha, parto el trabajo, doy un rango con nivel de confianza basado en datos, y propongo ajustar el alcance para cumplir la fecha en lugar de inflar la estimación.

**Dónde estudiarlo.**
- [Story Points Revisited, Ron Jeffries](https://ronjeffries.com/articles/019-01ff/story-points/Index.html): el origen de los story points y por qué su posible inventor desaconseja usarlos mal. (gratis)
- [Purpose of Estimation, Martin Fowler](https://martinfowler.com/bliki/PurposeOfEstimation.html): estimar solo cuando sirve para tomar una decisión. (gratis)
- [What Are Story Points?, Mike Cohn (Mountain Goat Software)](https://www.mountaingoatsoftware.com/blog/what-are-story-points): explicación clásica de los puntos por uno de sus mayores divulgadores. (gratis)
- [NoEstimates, Vasco Duarte](https://oikosofyseries.com/no-estimates-book-order): el libro de referencia del movimiento. (de pago)
