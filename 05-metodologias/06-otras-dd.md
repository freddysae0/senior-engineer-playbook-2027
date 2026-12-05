# 06 · Otras "-Driven Development"

Hay una "-DD" para casi todo. Algunas son metodologías completas; otras, un principio con nombre pegadizo. Lo que comparten: **elegir qué artefacto se escribe primero y guía el resto** (el contrato, el tipo, el dato, la documentación). Con agentes de IA esto pesa más, porque ese primer artefacto es justo lo que le das al agente como especificación.

---

### API-first / contract-first (OpenAPI) `Mid`

**Qué es.** Diseñar y acordar el **contrato de la API** (endpoints, esquemas, errores, autenticación) antes de implementarla, normalmente en una especificación legible por máquinas: **OpenAPI** para HTTP/REST, AsyncAPI para mensajería, Protobuf para gRPC, un esquema SDL para GraphQL. El contrato es la fuente de verdad: de él se generan documentación, clientes, *stubs* de servidor, mocks y validaciones.

**Por qué importa.** Permite que frontend, backend y equipos externos trabajen en paralelo contra un mock desde el primer día, y obliga a pensar en la API como producto (nombres, paginación, versionado, errores) antes de que el diseño quede atado a la implementación. El trade-off: el contrato es un artefacto más que mantener, y si se genera "desde el código" pierdes buena parte del beneficio.

**El flujo.**
1. Redacta el contrato (`openapi.yaml`) y revísalo como un PR más, con los consumidores.
2. Valida y aplica un linter (convenciones de nombres, errores estándar).
3. Genera mocks para que los consumidores empiecen ya.
4. Implementa el servidor; valida en CI que la implementación cumple el contrato.
5. Detecta cambios incompatibles automáticamente al modificar el contrato.

**Cuándo sí y cuándo no.** Sí: APIs públicas o consumidas por varios equipos, integraciones con partners, microservicios. Menos necesario: un backend usado solo por su propio frontend en el mismo repo (ahí un tipado compartido de extremo a extremo puede bastar).

**Con agentes de IA.** Un contrato OpenAPI es una especificación ideal para un agente: estructurada, sin ambigüedad y verificable. Añadir en las instrucciones del agente que "cada endpoint nuevo necesita su entrada en `openapi.yaml`" y comprobarlo en CI evita que el agente invente endpoints fuera del contrato.

**Cómo reconocerlo en el repo.** Un `openapi.yaml` (o `.proto`, `schema.graphql`) en la raíz o en `api/`, código generado a partir de él, un paso de CI que valida el contrato y detecta *breaking changes*.

**Lo que te preguntan.**
- *¿Qué es un breaking change en una API?* Eliminar o renombrar un campo o endpoint, hacer obligatorio un campo opcional, cambiar tipos o semántica. Añadir campos opcionales no suele romper.
- *¿Code-first o contract-first?* Contract-first cuando hay varios consumidores o equipos; code-first puede bastar en una API interna pequeña.

**Dónde estudiarlo.**
- [OpenAPI Specification (última versión)](https://spec.openapis.org/oas/latest.html): la especificación oficial. (gratis)
- [OpenAPI Initiative](https://www.openapis.org/): la organización que mantiene el estándar, con guías y herramientas. (gratis)

---

### Consumer-driven contracts con Pact `Senior`

**Qué es.** Un tipo de test de contrato en el que **cada consumidor** de una API declara qué partes usa y qué respuestas espera, y el **proveedor** verifica en su CI que cumple todos esos contratos. **Pact** es la herramienta de referencia: el contrato se genera al ejecutar los tests del consumidor contra un mock, se publica en un *broker* y el proveedor lo verifica contra su implementación real.

**Por qué importa.** Resuelve el problema de los tests end-to-end entre microservicios: lentos, frágiles y caros de mantener. Con contratos, cada servicio se prueba por separado y aun así sabes si un cambio rompe a alguien. El proveedor sabe exactamente qué campos usa cada consumidor, así que puede cambiar lo que nadie usa. El trade-off: requiere disciplina de los dos lados y una pieza de infraestructura (el broker); no sustituye a todos los tests de integración.

**El flujo.**
1. El consumidor escribe un test describiendo la petición y la respuesta mínima que necesita.
2. Pact ejecuta el test contra un mock y genera el fichero de contrato.
3. El contrato se publica en el broker.
4. El proveedor, en su CI, reproduce las peticiones del contrato contra su servicio real y comprueba las respuestas.
5. Antes de desplegar, se consulta si la versión es compatible con lo que hay en producción (*can-i-deploy*).

**Cuándo sí y cuándo no.** Sí: varios equipos con microservicios que se llaman entre sí y despliegan por separado. No: un monolito, APIs públicas con consumidores desconocidos (ahí manda el contrato OpenAPI y el versionado), o un único equipo que controla ambos lados y despliega a la vez.

**Con agentes de IA.** Los contratos detectan lo que un agente no ve: que el campo que acaba de renombrar lo usa otro equipo en otro repo.

**Cómo reconocerlo en el repo.** Tests con `pact` en el consumidor, ficheros JSON de contrato, verificación del proveedor en CI y un paso `can-i-deploy` en el pipeline.

**Lo que te preguntan.**
- *¿Cómo evitas romper a otros servicios sin tests end-to-end?* Tests de contrato dirigidos por el consumidor, verificados en el CI del proveedor antes de desplegar.

**Dónde estudiarlo.**
- [Documentación de Pact](https://docs.pact.io/): qué es, cuándo usarlo y guías por lenguaje. (gratis)
- [How Pact works](https://docs.pact.io/getting_started/how_pact_works): el flujo consumidor-broker-proveedor con diagramas. (gratis)
- [Consumer-Driven Contracts, Ian Robinson (martinfowler.com)](https://martinfowler.com/articles/consumerDrivenContracts.html): el artículo que definió el patrón. (gratis)
- [Contract Test, Martin Fowler](https://martinfowler.com/bliki/ContractTest.html): definición breve y su papel frente a los tests de integración.

---

### Type-Driven Development `Mid`

**Qué es.** Usar el **sistema de tipos** como herramienta principal de diseño: primero modelas los datos y los estados con tipos precisos y luego escribes funciones que el compilador guía. Su versión extrema viene de lenguajes con tipos dependientes (Idris), pero la idea práctica se aplica en TypeScript, Rust, Kotlin, Scala, Haskell o F#: **hacer que los estados ilegales no se puedan representar** y "parsear, no validar" (convertir datos no fiables en tipos que garantizan su validez en la frontera, una sola vez).

**Por qué importa.** Elimina categorías enteras de bugs en tiempo de compilación: nulos inesperados, estados imposibles (un pedido "enviado" sin dirección), mezclar identificadores de distintas entidades. El compilador se convierte en un revisor incansable. El trade-off: curva de aprendizaje, tipos complejos que cuestan de leer y, en lenguajes dinámicos, menos garantías.

**Con agentes de IA.** Los tipos estrictos son de los mejores "sensores" para un agente: el typecheck le da feedback inmediato y determinista sobre si su código encaja. Un agente trabaja mucho mejor en un proyecto con `strict: true` y tipos de dominio que en uno lleno de `any`.

**Cómo reconocerlo en el código.** Uniones discriminadas para estados (`type Order = Draft | Paid | Shipped`), tipos *branded* o *newtypes* (`UserId`, `Email`), `Result`/`Either` en vez de excepciones para errores esperados, validación con esquemas (Zod, Pydantic) solo en las fronteras.

**Lo que te preguntan.**
- *¿Qué significa "make illegal states unrepresentable"?* Diseñar los tipos para que una combinación inválida de datos no compile, en lugar de comprobarla en tiempo de ejecución en muchos sitios.

**Dónde estudiarlo.**
- [Parse, don't validate, Alexis King](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/): el artículo de referencia sobre usar tipos para garantizar validez. (gratis)
- [Narrowing (TypeScript Handbook)](https://www.typescriptlang.org/docs/handbook/2/narrowing.html): uniones discriminadas y comprobación exhaustiva en el lenguaje más usado. (gratis)
- [Type-Driven Development with Idris, Edwin Brady (Manning)](https://www.manning.com/books/type-driven-development-with-idris): el libro que dio nombre a la práctica, para ir al fondo. (de pago)

---

### Data-Driven Development `Mid`

**Qué es.** Término con dos usos. En **producto**, tomar decisiones con datos y experimentos (tests A/B, métricas de uso) en lugar de opiniones. En **código**, *data-driven programming*: describir el comportamiento con datos (tablas, configuración, reglas) en lugar de con lógica condicional, como un motor de reglas o tests parametrizados por tablas.

**Por qué importa.** En producto, evita construir por intuición del jefe y conecta con Outcome-Driven ([05](05-odd-y-eval-driven.md)). Requiere rigor estadístico: un test A/B mal diseñado (muestras pequeñas, mirar resultados antes de tiempo, demasiadas métricas) da conclusiones falsas con apariencia científica. En código, separar datos de lógica facilita cambios sin desplegar, pero lleva el riesgo de crear un "lenguaje de configuración" sin tests ni tipos.

**Con agentes de IA.** Un agente puede montar un experimento en una tarde; no puede decidir si la métrica elegida es la correcta ni si el resultado es estadísticamente sólido.

**Cómo reconocerlo en el repo.** *Feature flags* con variantes y métricas, eventos de analítica bien definidos, tablas de reglas o configuración en lugar de cadenas de `if`.

**Lo que te preguntan.**
- *¿Qué puede salir mal en un test A/B?* Parar en cuanto parece significativo (*peeking*), muestras insuficientes, efecto novedad, comparar muchas métricas y quedarte con la que sale bien.

**Dónde estudiarlo.**
- [Trustworthy Online Controlled Experiments, Kohavi, Tang y Xu](https://experimentguide.com/): el libro de referencia sobre experimentación, escrito por quienes la escalaron en Microsoft, Google y LinkedIn. (de pago)

---

### Feature-Driven Development (FDD) `Junior`

**Qué es.** Una metodología ágil de finales de los 90, creada por Jeff De Luca para un gran proyecto bancario en Singapur y publicada con Peter Coad. Organiza el trabajo en cinco actividades: desarrollar un modelo general del dominio, construir una lista de funcionalidades (*features*) pequeñas expresadas en lenguaje de cliente, planificar por funcionalidad, diseñar por funcionalidad y construir por funcionalidad, con propietarios de clases e inspecciones de código.

**Por qué importa.** Hoy casi nadie dice "hacemos FDD", pero sus ideas siguen vivas: modelar el dominio al principio (como DDD), partir el trabajo en funcionalidades pequeñas con valor para el cliente y entregarlas en ciclos cortos. Conocerlo sirve sobre todo para contexto histórico y para reconocer el término.

**Lo que te preguntan.**
- Rara vez sale; si sale, basta con saber las cinco actividades y que priorizaba un modelo de dominio previo y funcionalidades pequeñas.

**Dónde estudiarlo.**
- [Feature-driven development (Wikipedia)](https://en.wikipedia.org/wiki/Feature-driven_development): resumen de las cinco actividades y su historia. (gratis)

---

### Documentation-Driven y README-Driven Development `Mid`

**Qué es.** Escribir la documentación **antes** que el código. Tom Preston-Werner (cofundador de GitHub) lo popularizó en 2010 como *README-Driven Development*: escribe primero el README de la librería o herramienta, como si ya existiera, y usa ese texto para decidir la interfaz. *Docs-as-code* es la práctica complementaria: la documentación vive en el repo, se revisa en PRs y se publica desde CI.

**Por qué importa.** Escribir cómo se usa algo antes de construirlo destapa interfaces confusas cuando cambiarlas aún es gratis. Es un punto medio entre no diseñar nada y una especificación enorme. También es la base de los design docs y RFCs ([08](08-practicas-de-ingenieria.md)).

**Con agentes de IA.** Esta idea ha vuelto con fuerza: un README o un documento de uso escrito por ti es una especificación compacta para un agente, y ficheros como `AGENTS.md` o `CLAUDE.md` son, en la práctica, documentación escrita *para* el agente. SDD ([04](04-spec-driven-development.md)) es en parte "documentation-first" llevado al extremo.

**Cómo reconocerlo en el repo.** README con ejemplos de uso que coinciden con la API real, documentación en `docs/` revisada en los mismos PRs que el código, ejemplos del README ejecutados como tests.

**Lo que te preguntan.**
- *¿Cómo diseñarías la interfaz de una librería nueva?* Empezaría por el README: ejemplos de uso de los casos principales, revisados con usuarios potenciales, antes de implementar.

**Dónde estudiarlo.**
- [Readme Driven Development, Tom Preston-Werner](https://tom.preston-werner.com/2010/08/23/readme-driven-development.html): el artículo original, corto y muy citado. (gratis)
- [Docs as Code (Write the Docs)](https://www.writethedocs.org/guide/docs-as-code/): qué significa tratar la documentación como código y con qué herramientas. (gratis)
