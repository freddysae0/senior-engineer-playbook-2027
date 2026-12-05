# 09 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal

Una metodología es una herramienta para un problema concreto. Si no tienes ese problema, solo pagas su coste. Usa esta tabla para decidir, para revisar cómo trabaja tu equipo o para preparar la pregunta de entrevista "¿por qué usáis X?".

### Mapa de metodologías `Senior`

**Qué es.** Un resumen de una línea por metodología: el problema que resuelve, lo que cuesta y la señal más clara de que se está aplicando mal.

**Por qué importa.** Un senior no defiende metodologías por identidad ("somos un equipo TDD"), sino por el problema que resuelven aquí y ahora. La columna de señales es la más útil en el trabajo real: te permite detectar procesos que se han convertido en ritual.

#### Modos de desarrollo

| Metodología | Problema que resuelve | Coste | Señal de que la estás usando mal |
|---|---|---|---|
| DDD estratégico | Un mismo concepto significa cosas distintas en cada área; sistemas que nadie sabe partir | Tiempo con expertos de negocio; talleres de modelado | Bounded contexts trazados por capas técnicas o por tablas, no por lenguaje y negocio |
| DDD táctico | Reglas de negocio complejas dispersas y sin proteger | Más capas y abstracciones; curva de aprendizaje | Agregados, repositorios y eventos en un CRUD; entidades anémicas con "domain services" que solo llaman al repositorio |
| TDD | Código sin red de seguridad; diseño acoplado; regresiones | Más lento al principio; disciplina | Tests escritos después que replican la implementación; mocks de todo; tests que se rompen con cada refactor |
| TDD con agentes | El agente "parece" terminar sin cumplir lo pedido | Escribir y revisar los tests antes | El agente modifica o borra tests para pasar; tests y código generados en el mismo paso sin revisión |
| BDD | Malentendidos entre negocio e ingeniería | Reuniones de descubrimiento; mantener *step definitions* | Ficheros `.feature` que solo escribe y lee el desarrollador; escenarios llenos de clics de UI |
| Specification by Example | Requisitos ambiguos | Pensar casos concretos y límites | Ejemplos triviales que no tocan los casos borde |
| Spec-Driven Development | El agente adivina intención y arquitectura | Mucho Markdown que revisar y mantener | Specs largas que nadie lee; spec completa para un bug de una línea; spec y código que ya no coinciden |
| Observability-Driven | No sabes qué hace tu código en producción | Instrumentar; plataforma de observabilidad | Telemetría añadida solo tras un incidente; nadie mira producción después de desplegar |
| Outcome-Driven | Equipos que entregan mucho sin mover nada | Definir métricas de resultado; paciencia | Se celebra el número de funcionalidades lanzadas; las métricas "de resultado" son de actividad |
| Eval-Driven | Cambiar prompts o modelos a ciegas | Construir y mantener datasets y evaluadores | Se valida "probando a mano unos cuantos prompts"; LLM-as-judge sin calibrar con humanos |
| API-first / contract-first | Equipos bloqueados esperando APIs; contratos que cambian sin aviso | Mantener el contrato como artefacto | El `openapi.yaml` se genera del código después y nadie lo revisa |
| Consumer-driven contracts | Romper a otros servicios sin enterarte | Broker, disciplina en consumidores y proveedor | Contratos que nadie verifica en el CI del proveedor; se mantienen además todos los tests end-to-end |
| Type-Driven | Estados imposibles y errores de datos en tiempo de ejecución | Tipos más elaborados; curva de aprendizaje | `any`/`unknown` por todas partes; tipos tan complejos que nadie los entiende |
| Data-Driven | Decisiones por opinión | Instrumentación y rigor estadístico | Parar el test A/B en cuanto "sale bien"; elegir la métrica después de ver los datos |
| README/Docs-Driven | Interfaces confusas descubiertas tarde | Escribir antes de programar | README escrito al final que no coincide con la API real |

#### Procesos de equipo

| Metodología | Problema que resuelve | Coste | Señal de que la estás usando mal |
|---|---|---|---|
| Scrum | Falta de ritmo e inspección regular con stakeholders | Ceremonias fijas; roles | Daily como informe de estado al jefe; retros sin cambios; velocidad como objetivo |
| Kanban | Trabajo continuo e interrumpible; cuellos de botella ocultos | Disciplina con los límites de WIP | Tablero sin límites de WIP; nadie mira *cycle time* ni elementos atascados |
| XP | Calidad técnica baja; integración tardía | Disciplina técnica alta; pairing | "Hacemos CI" con ramas que viven semanas; refactor aplazado a "un sprint técnico" |
| Pair / mob programming | Silos de conocimiento; revisiones lentas | Dos o más personas en una tarea | Uno escribe y el otro mira el móvil; sesiones de ocho horas sin rotación |
| Shape Up | Backlogs infinitos; estimaciones convertidas en compromisos | Seniors con tiempo para dar forma al trabajo | Ciclos que se alargan siempre; *pitches* sin appetite ni riesgos resueltos |
| Lean | Esperas y desperdicio a lo largo del flujo | Mirar el sistema completo, no solo tu parte | Optimizar a cada persona mientras el trabajo espera días en colas |
| DevOps | Traspasos entre desarrollo y operaciones | Guardias; automatización | Un "equipo DevOps" que recibe los tickets de despliegue de todos |
| Métricas DORA | Hablar de rendimiento de entrega sin datos | Instrumentar pipeline e incidentes | Usarlas como objetivo individual o para comparar equipos; medir solo velocidad |
| SPACE | Medir productividad con una sola métrica | Encuestas y varias fuentes de datos | Elegir solo métricas de actividad (commits, PRs, líneas) |

#### Prácticas de ingeniería

| Práctica | Problema que resuelve | Coste | Señal de que la estás usando mal |
|---|---|---|---|
| Trunk-based development | Merges dolorosos; integración tardía | Tests fiables y feature flags | `main` roto a menudo; "ramas cortas" que viven semanas |
| GitFlow | Mantener varias versiones publicadas a la vez | Muchas ramas y merges | Usarlo para un servicio web con un único entorno de producción |
| Feature flags | Acoplar despliegue y lanzamiento | Complejidad y combinaciones en el código | Cientos de flags sin dueño ni fecha de caducidad |
| Conventional Commits | Historial ilegible; changelogs manuales | Disciplina (o un linter) | Todo es `chore:` o `fix:`; nadie usa el formato para automatizar nada |
| SemVer | Actualizaciones que rompen sin aviso | Pensar qué es compatible | Cambios incompatibles publicados como *minor* o *patch* |
| Code review | Errores y silos de conocimiento | Tiempo de revisores; esperas | PRs de miles de líneas; días esperando; "LGTM" sin leer, sobre todo en código generado |
| Design docs / RFCs | Decisiones grandes tomadas sin pensar ni consultar | Tiempo de escritura y revisión | RFCs sin plazo ni persona que decide; documentos para cambios triviales |
| ADRs | Nadie recuerda por qué se decidió algo | Unos minutos por decisión | ADRs escritos meses después o que nadie enlaza ni lee |
| Definition of Done | "Terminado" significa cosas distintas | Acordarla y cumplirla | Existe en una wiki pero nada la comprueba automáticamente |
| Story points | Planificar cuánto cabe en un ciclo | Sesiones de estimación | Convertir puntos a horas; comparar velocidades entre equipos |
| #NoEstimates | Coste de estimar sin que cambie ninguna decisión | Partir el trabajo en piezas pequeñas y parecidas | Usarlo como excusa para no dar ninguna previsión |

**Lo que te preguntan.**
- *¿Qué metodología usarías en este proyecto?* Empieza por el problema (dominio complejo, equipos bloqueados, regresiones, LLMs no deterministas...) y elige la herramienta que lo ataca, diciendo su coste y cómo sabrías que no está funcionando.

**Dónde estudiarlo.**
- [DORA capabilities (dora.dev)](https://dora.dev/capabilities/): la evidencia de qué prácticas técnicas, de proceso y culturales mejoran de verdad el rendimiento de un equipo. (gratis)
