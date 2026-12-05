# 05 · "ODD" y Eval-Driven Development

"ODD" es una sigla ambigua. Si alguien la usa en una reunión o en una oferta de empleo, **pregunta qué quiere decir**. Este archivo cubre las dos acepciones que más vas a encontrar (Observability-Driven y Outcome-Driven) y añade Eval-Driven Development, la práctica que se ha vuelto imprescindible para construir sistemas con LLMs.

---

### La ambigüedad de "ODD" `Mid`

**Qué es.** Bajo la misma sigla conviven varias ideas sin relación entre sí:
- **Observability-Driven Development**: instrumentar el código mientras lo escribes y validar en producción. Asociada a Charity Majors y Honeycomb. Es la acepción más común en ingeniería.
- **Outcome-Driven Development**: medir el éxito por el cambio que produce el software en usuarios y negocio, no por la cantidad que se entrega. Más propia de producto y gestión.
- No la confundas con *Outcome-Driven Innovation*, un método de investigación de producto basado en los "trabajos" que el cliente quiere resolver. Cualquier otra lectura de la sigla suele ser jerga de una empresa concreta.

**Por qué importa.** Confundirlas en una conversación lleva a malentendidos caros: alguien pide "hacer ODD" y uno pone OpenTelemetry mientras el otro esperaba OKRs. Las dos ideas principales, además, se complementan: la observabilidad es la forma de medir los resultados (*outcomes*) en producción.

**Lo que te preguntan.**
- *¿Qué entiendes por ODD?* Aclara que hay dos acepciones, explica ambas en una frase y cómo se relacionan.

**Dónde estudiarlo.**
- Los recursos de cada acepción están en los temas siguientes.

---

### Observability-Driven Development `Senior`

**Qué es.** Una práctica, impulsada por Charity Majors (cofundadora de Honeycomb), que extiende la idea de TDD a producción: igual que escribes el test antes del código, te preguntas **"¿cómo sabré que esto funciona en producción?"** antes de escribirlo, e instrumentas el código para poder responderlo. Después de desplegar, miras la telemetría para confirmar que se comporta como esperabas.

**Por qué importa.** Los tests comprueban lo que se te ocurrió comprobar. Producción tiene datos, cargas y combinaciones que nunca previste (*unknown unknowns*). ODD acorta el ciclo de feedback hasta producción y hace que el equipo que escribe el código sea el que entiende cómo se comporta. Majors defiende que con LLMs esto es aún más necesario: si el código lo generó un agente, nadie lo "entiende" por haberlo escrito, y solo observándolo en ejecución sabes si hace lo que esperabas.

**El flujo.**
1. Antes de programar: define qué señal te dirá que funciona (latencia, tasa de error, un evento de negocio).
2. Mientras programas: añade trazas y eventos estructurados "anchos" (con muchos campos de contexto: usuario, versión, *feature flag*, tamaño del pedido...).
3. Despliega pequeño y detrás de un *feature flag*, a un porcentaje de usuarios.
4. Mira tu cambio en producción justo después de desplegar. No des el trabajo por terminado hasta verlo funcionar ahí.
5. Lo que aprendas vuelve al diseño, a los tests y a los SLOs.

**Cuándo sí y cuándo no.** Sí: servicios en producción con usuarios reales, sistemas distribuidos, cualquier cosa generada en gran parte por agentes. Menos útil: librerías, herramientas internas sin tráfico, o cuando no tienes ninguna plataforma de observabilidad (empieza por ahí).

**Con agentes de IA.** Pide al agente que instrumente como parte de la tarea (spans de OpenTelemetry, atributos con contexto), no como un extra. Revisa que no registre datos personales. Y usa la telemetría para decidir: si el agente propone una optimización, la evidencia está en las trazas, no en su explicación.

**Cómo reconocerlo en el código.** Spans y atributos de OpenTelemetry en el código de negocio, no solo en el framework. Logs estructurados (JSON) con identificadores de correlación. *Feature flags* en los cambios nuevos. Dashboards o consultas guardadas enlazadas en la descripción del PR. Señal de que falta: `console.log("aquí")` y métricas solo de CPU.

**Lo que te preguntan.**
- *¿Diferencia entre monitorización y observabilidad?* La monitorización vigila problemas conocidos con métricas y alertas predefinidas. La observabilidad te permite hacer preguntas nuevas sobre comportamientos que no anticipaste, gracias a datos ricos en contexto.
- *¿Cómo validas un cambio en producción?* Despliegue progresivo con *feature flag*, comparación de las señales clave entre la versión nueva y la anterior, y *rollback* rápido si se degradan.

**Dónde estudiarlo.**
- [LLMs Demand Observability-Driven Development, Charity Majors (Honeycomb)](https://www.honeycomb.io/blog/llms-demand-observability-driven-development): por qué ODD es más necesaria cuando el código lo genera una IA. (gratis)
- [Observability-Driven Development (InfoQ)](https://www.infoq.com/articles/observability-driven-development/): artículo que resume la práctica y su relación con los ciclos de feedback de DevOps. (gratis)
- [charity.wtf](https://charity.wtf/): el blog de Charity Majors, con años de textos sobre observabilidad y cultura de producción. (gratis)

---

### Outcome-Driven Development `Mid`

**Qué es.** Orientar el trabajo a **resultados** (*outcomes*: cambios medibles en el comportamiento de usuarios o en el negocio) en vez de a **entregables** (*output*: funcionalidades, puntos de historia, líneas de código). Martin Fowler lo resume como "outcome over output" y lo relaciona con las raíces de XP.

**Por qué importa.** Un equipo puede entregar mucho y no mejorar nada. Con agentes de IA, el *output* se dispara (más código, más PRs) y es más tentador que nunca medir actividad. Un senior pregunta qué métrica de usuario debería moverse y cómo lo sabremos. El trade-off: los resultados tardan en verse, dependen de factores externos y son más difíciles de atribuir a un equipo; y la salud técnica (deuda, calidad interna) no se refleja bien en ellos, así que no basta con medir solo resultados.

**El flujo.**
1. Define el resultado buscado y su métrica ("reducir un 20 % los tickets de soporte sobre facturación").
2. Formula hipótesis de qué cambios lo pueden mover.
3. Entrega en pequeño, detrás de *feature flags*, midiendo.
4. Decide con los datos: seguir, ajustar o abandonar.

**Cuándo sí y cuándo no.** Sí: producto con usuarios y métricas disponibles. Menos aplicable: trabajo regulatorio o contractual donde el entregable es la obligación, o plataformas internas cuyo resultado es indirecto.

**Con agentes de IA.** Al delegar trabajo a un agente, describe el resultado que buscas además de la tarea. Un agente optimiza la tarea literal; tú respondes del resultado.

**Cómo reconocerlo en un equipo.** Roadmaps con objetivos medibles en vez de listas de funcionalidades. Experimentos y *feature flags* con métricas asociadas. Revisiones donde se pregunta "¿movió la métrica?" y no solo "¿se entregó?".

**Lo que te preguntan.**
- *¿Cómo mides el éxito de tu equipo?* Por resultados para usuarios y negocio, con métricas de entrega (DORA) como salud del proceso, y nunca por actividad individual.

**Dónde estudiarlo.**
- [Outcome Over Output, Martin Fowler](https://martinfowler.com/bliki/OutcomeOverOutput.html): por qué medir output es engañoso y qué alternativa hay. (gratis)
- [Outcome-driven development (Atlassian)](https://www.atlassian.com/software-development/practices/outcome-driven-development): guía práctica de cómo cambian las métricas y el proceso. (gratis)

---

### Eval-Driven Development (sistemas con LLMs) `Senior`

**Qué es.** El equivalente de TDD para software que usa modelos de lenguaje. Como la salida de un LLM no es determinista y no se puede comprobar con un `assertEquals`, se construye primero un conjunto de **evals**: casos con entradas reales y criterios de éxito, evaluados por código, por otro modelo (*LLM-as-judge*) o por personas. Luego se itera sobre prompts, modelos, herramientas o arquitectura midiendo contra ese conjunto.

**Por qué importa.** Sin evals, cambiar un prompt o actualizar el modelo es una apuesta: arreglas un caso y rompes otros diez sin enterarte. Con evals tienes una red de regresión y una forma objetiva de comparar opciones (incluido si un modelo más barato basta). Es lo que separa una demo de un producto con IA.

**El flujo.**
1. Reúne casos reales (al principio bastan 20-50, sacados de fallos reales o de usuarios), con lo que sería una respuesta correcta para cada uno.
2. Elige el evaluador para cada criterio: **código** cuando se puede (JSON válido, llamada a la herramienta correcta, test que pasa), **modelo** para lo abierto (calibrado contra juicio humano), **humano** para lo subjetivo y para calibrar.
3. Mide una línea base con el sistema más simple.
4. Itera: cada cambio se evalúa contra el conjunto completo.
5. Separa **evals de capacidad** (lo que aún no hace bien; empiezan con tasas bajas) de **evals de regresión** (lo que ya funciona; deben estar cerca del 100 %).
6. Mételos en CI y añade casos nuevos a partir de fallos en producción (aquí conecta con la observabilidad).

**Cuándo sí y cuándo no.** Sí: cualquier funcionalidad con LLMs que llegue a usuarios, agentes, RAG, clasificación, extracción. No hace falta para un script personal o un prototipo de una tarde, pero en cuanto otra persona dependa de él, sí.

**Con agentes de IA.** Para agentes, la métrica importa: *pass@k* (al menos un éxito en k intentos) sirve para herramientas donde basta un buen resultado; *pass^k* (todos los intentos correctos) para agentes de cara al cliente que deben ser consistentes. Lee las trazas de las ejecuciones, no solo la nota final: un agente puede "aprobar" por el motivo equivocado.

**Cómo reconocerlo en el repo.** Carpetas `evals/` con datasets versionados (JSONL), scripts o herramientas de evaluación, umbrales en CI que bloquean un cambio de prompt si la calidad baja, prompts versionados en el repo y no pegados en una consola.

**Lo que te preguntan.**
- *¿Cómo testeas una funcionalidad basada en un LLM?* Con un conjunto de evals representativo, evaluadores por código donde se pueda y LLM-as-judge calibrado donde no, ejecutado en CI y ampliado con fallos de producción.
- *¿Qué problemas tiene LLM-as-judge?* Sesgos (posición, longitud, preferencia por su propio estilo) y no determinismo. Hay que calibrarlo con etiquetas humanas y darle criterios concretos.

**Dónde estudiarlo.**
- [Demystifying evals for AI agents (Anthropic Engineering)](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): tipos de evaluadores, evals de capacidad frente a regresión, pass@k y pass^k, y cómo empezar. (gratis)
- [Evaluation-driven development (web.dev)](https://web.dev/learn/ai/evaluation-driven-development): introducción de Google al enfoque, con ejemplos para aplicaciones web. (gratis)
- [Your AI Product Needs Evals, Hamel Husain](https://hamel.dev/blog/posts/evals/): el artículo práctico más citado sobre cómo montar evals en un producto real. (gratis)
- [Define success criteria and build evaluations (documentación de Claude)](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests): cómo diseñar criterios y casos de evaluación. (gratis)
