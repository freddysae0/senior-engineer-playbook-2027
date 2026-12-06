# Diccionario · A

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*A & B* → [Tipo intersección](T.md#tipo-intersección)

*A record* → [Registro A](R.md#registro-a)

*A | B* → [Tipo unión](T.md#tipo-unión)

*[a-z]* → [Clase de caracteres](C.md#clase-de-caracteres)

*A/B test* → [Test A/B](T.md#test-ab)

*A/B testing* → [Test A/B](T.md#test-ab)

*A01* → [Broken Access Control](B.md#broken-access-control)

*A02* → [Security Misconfiguration](S.md#security-misconfiguration)

*A03* → [Software Supply Chain Failures](S.md#software-supply-chain-failures)

*A04* → [Cryptographic Failures](C.md#cryptographic-failures)

*A05* → [Inyección](I.md#inyección)

*A06* → [Insecure Design](I.md#insecure-design)

*A08* → [Software or Data Integrity Failures](S.md#software-or-data-integrity-failures)

*A09* → [Security Logging & Alerting Failures](S.md#security-logging--alerting-failures)

*A10* → [Mishandling of Exceptional Conditions](M.md#mishandling-of-exceptional-conditions)

*AA* → [Niveles A, AA y AAA](N.md#niveles-a-aa-y-aaa)

*AAA* → [Niveles A, AA y AAA](N.md#niveles-a-aa-y-aaa)

*AAAA* → [Registro DNS](R.md#registro-dns)

### ABAC

*Attribute-Based Access Control*

Modelo de autorización que decide por atributos del usuario, del recurso y del contexto ('puede aprobar gastos de su departamento por debajo de 1.000 €').

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### AbortSignal.timeout

También: statement_timeout, context.WithTimeout

Formas de poner un límite de tiempo: `AbortSignal.timeout()` en `fetch` (JavaScript), `statement_timeout` en Postgres, `context.WithTimeout` en Go.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### Abstracción

También: abstracciones, abstraer

Ocultar detalles detrás de una interfaz más simple (una función, una clase, un módulo). Bien elegida, simplifica; prematura, complica.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Abstracción prematura

También: premature abstraction

Abstracción creada para usos imaginados que aún no existen. Añade complejidad y suele acertar mal la forma del problema real.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

*abstracción que gotea* → [Leaky abstraction](L.md#leaky-abstraction)

*abstracciones que gotean* → [Leaky abstraction](L.md#leaky-abstraction)

*Abstract Factory* → [Factory](F.md#factory)

*Accept* → [Content-Type](C.md#content-type)

*acceptance criteria* → [Criterios de aceptación](C.md#criterios-de-aceptación)

*acceptance test* → [Test de aceptación](T.md#test-de-aceptación)

*acceptance tests* → [Tests de aceptación](T.md#tests-de-aceptación)

### Accesibilidad

También: a11y, accessibility

Que cualquier persona pueda usar un producto, incluidas las que usan teclado, lector de pantalla, zoom o tienen baja visión. "a11y" es la abreviatura en inglés (11 letras entre la a y la y).

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md)

*access key* → [Clave de acceso](C.md#clave-de-acceso)

*access pattern* → [Patrón de acceso](P.md#patrón-de-acceso)

### Access token

También: token de acceso, token, credenciales

Cadena secreta que identifica y autoriza a un usuario o programa ante un servicio (GitHub, la nube). Si tiene permisos amplios y un agente lo filtra, el daño es grande.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

*Access-Control-Allow-Origin* → [CORS](C.md#cors)

*accessibility statement* → [Declaración de accesibilidad](D.md#declaración-de-accesibilidad)

*accessible name* → [Nombre accesible](N.md#nombre-accesible)

### Acción compensatoria

También: compensación, compensating action

Paso que deshace el efecto de otro ya confirmado (cancelar una reserva, devolver un pago) cuando una saga falla más adelante. No siempre existe: un email enviado no se puede desenviar.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · System design](../06-system-design/README.md)

*acciones* → [Equity](E.md#equity)

### ACID

*Atomicity, Consistency, Isolation, Durability*

Propiedades de una transacción fiable: se aplica entera o nada (atomicidad), respeta las reglas de los datos (consistencia), no interfiere con otras (aislamiento) y, una vez confirmada, no se pierde (durabilidad).

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*acierto de caché* → [Fallo de caché](F.md#fallo-de-caché)

### Ack

También: acknowledgement, confirmación, commit de offset

Confirmación de que un mensaje se ha recibido o procesado. Si la cola recibe el ack antes de que termine el procesamiento y este falla, el mensaje se pierde.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Acoplamiento

También: coupling, acoplado, bajo acoplamiento, alto acoplamiento

Cuánto depende un módulo de otro. Con bajo acoplamiento puedes cambiar uno sin tocar el otro. No se elimina, se elige: depender de una interfaz estable es barato; de los detalles internos de otro, caro.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

### Acoplamiento de despliegue

También: deployment coupling

Dependencia en la que no puedes desplegar un componente sin desplegar también otro. Es la señal típica de un monolito distribuido.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

### Acoplamiento temporal

También: temporal coupling, change coupling

Dependencia en la que dos servicios tienen que estar funcionando a la vez para que una operación salga bien, típico de llamadas síncronas. La mensajería asíncrona lo reduce.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Acortador de URLs

También: URL shortener, bit.ly

Servicio que convierte una URL larga en una corta que redirige a la original. Es el problema clásico para practicar estimaciones sin sobrediseñar.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · System design](../06-system-design/README.md)

### Acotar

También: narrowing down, reducir el espacio de búsqueda

Reducir dónde puede estar un fallo: desde cuándo ocurre, qué cambió entonces, a quién afecta y en qué componente.

Aparece en: [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Action

También: actions, actions de terceros, uses:, action reutilizable, acciones

En React 19, funciones (síncronas o asíncronas) que gestionan envíos de formularios y mutaciones con estado de pendiente y errores integrado. En React Router son las funciones de ruta que procesan envíos.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### actionlint

También: zizmor

Linters de workflows de GitHub Actions: actionlint revisa errores de sintaxis y uso; zizmor se centra en problemas de seguridad.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*activación perezosa* → [Inicialización perezosa](I.md#inicialización-perezosa)

### Active Record

Patrón en el que cada objeto del modelo sabe guardarse y cargarse a sí mismo (`order.save()`), mezclando datos y persistencia. Lo usan Django, Rails y Laravel (Eloquent).

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Activo-pasivo

También: active-passive, activo-activo, active-active

Activo-pasivo: una instancia sirve y otra espera para tomar el relevo si cae (más barato, con tiempo de conmutación). Activo-activo: todas sirven tráfico a la vez (más caro y complejo con datos).

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*actor* → [Modelo de actores](M.md#modelo-de-actores)

*actor model* → [Modelo de actores](M.md#modelo-de-actores)

*actor virtual* → [Grain](G.md#grain)

*actores* → [Modelo de actores](M.md#modelo-de-actores)

*actores virtuales* → [Microsoft Orleans](M.md#microsoft-orleans)

*actualización perdida* → [Leer-modificar-escribir](L.md#leer-modificar-escribir)

### Actuator

También: Spring Boot Actuator

Módulo de Spring Boot que expone endpoints de diagnóstico del servicio (salud, métricas, tabla de rutas).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

*adaptador de entrada* → [Driving y driven](D.md#driving-y-driven)

*adaptador de salida* → [Driving y driven](D.md#driving-y-driven)

### Adapter

También: adaptador, adaptadores, patrón adapter

Patrón que convierte la interfaz de una clase en la que espera el cliente. En arquitectura hexagonal, cada integración externa (Stripe, S3, una API) es un adaptador.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*adaptive concurrency limits* → [Límite adaptativo de concurrencia](L.md#límite-adaptativo-de-concurrencia)

### add_header

Directiva de Nginx que añade cabeceras a la respuesta. Si la usas en un bloque interior, anula todas las heredadas del exterior.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*adjacency list* → [Lista de adyacencia](L.md#lista-de-adyacencia)

*adjacency matrix* → [Lista de adyacencia](L.md#lista-de-adyacencia)

### Admisión gradual

También: admission control, control de admisión

Limitar cuántas conexiones o peticiones nuevas acepta el servidor por segundo para que un pico no lo sature.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### ADR

*Architecture Decision Record* · También: ADRs, registro de decisión de arquitectura, registro de decisión

Documento de una página que registra una decisión técnica: contexto, decisión, estado y consecuencias. Se guarda en el repositorio (p. ej. docs/adr/0007-usar-postgres.md) para que dentro de años se sepa por qué se hizo así.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md)

### adr-tools

Herramienta de línea de comandos para crear y numerar ADRs en un repositorio.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md)

*advice process* → [Proceso de asesoramiento](P.md#proceso-de-asesoramiento)

### Adyen

Proveedor de pagos, alternativa a Stripe, con campos alojados para no tocar tarjetas.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### AEPD

*Agencia Española de Protección de Datos*

Autoridad española que vigila el cumplimiento del RGPD y a la que se notifican las brechas de datos.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### AES

*Advanced Encryption Standard* · También: ChaCha20

Algoritmos estándar de cifrado simétrico, rápidos y seguros. ChaCha20 es una alternativa muy usada en móviles y en TLS.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

### AES-GCM

También: AES

AES es el algoritmo de cifrado simétrico estándar; GCM es un modo que además detecta si los datos se manipularon (cifrado autenticado). Es la opción recomendada.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### Afinidad

También: affinity, session affinity

Hacer que todas las peticiones de un mismo usuario, sesión o entidad (una sala, una partida) lleguen siempre al mismo nodo, normalmente con hash sobre una clave.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · System design](../06-system-design/README.md)

### Afinidad por clave

También: afinidad, affinity

Enrutar todas las conexiones de una misma unidad (una sala, una partida) al mismo proceso, usando una clave que el balanceador pueda leer, como la URL.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### AFL++

También: AFL

Fuzzer guiado por cobertura muy popular, sucesor comunitario de American Fuzzy Lop, usado sobre todo con C y C++.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*agencia excesiva* → [Excessive Agency](E.md#excessive-agency)

### Agent Goal Hijack

También: secuestro del objetivo del agente, ASI01

Riesgo agéntico en el que un atacante, normalmente con prompt injection, cambia lo que el agente intenta conseguir para que trabaje para él.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### Agent HQ

Función de GitHub que permite usar agentes de terceros, como Claude o Codex, desde la propia plataforma de GitHub.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

*agent loop* → [Bucle de agente](B.md#bucle-de-agente)

*Agent Skills* → [Skill](S.md#skill)

### Agente de IA

También: agente, agentes, AI agent, coding agent, agentes de código, agente que abre PRs

Programa en el que un modelo de lenguaje no solo responde, sino que actúa en bucle: lee archivos, ejecuta comandos, llama a herramientas y edita código hasta terminar una tarea. Por eso hay que darle permisos, contexto y revisar lo que hace.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Agentes en la nube

También: cloud agents, agentes autónomos en la nube, agentes remotos

Agentes que trabajan en una máquina virtual o contenedor del proveedor, no en tu ordenador. Les lanzas una tarea, trabajan solos en su propia rama y te devuelven un pull request para revisar.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

### Agentic AI Foundation

También: AAIF

Fundación bajo la Linux Foundation creada en diciembre de 2025 que custodia estándares abiertos para agentes de IA, como MCP y AGENTS.md.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

*agentic engineering* → [Vibe engineering](V.md#vibe-engineering)

### Agentic Supply Chain

También: cadena de suministro agéntica, ASI04

Riesgo agéntico de que una skill, servidor MCP, extensión o modelo de terceros sea malicioso o esté comprometido.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### AGENTS.md

También: CLAUDE.md, archivo de contexto

Archivo Markdown abierto con instrucciones para agentes de IA (comandos de build y test, convenciones, qué no tocar). Lo leen Codex, Cursor, Copilot, Gemini CLI y otros; lo custodia la Agentic AI Foundation.

Aparece en: [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*aggregate root* → [Raíz de agregado](R.md#raíz-de-agregado)

*ágil* → [Manifiesto Ágil](M.md#manifiesto-ágil)

*Agile* → [Manifiesto Ágil](M.md#manifiesto-ágil)

*Agile Manifesto* → [Manifiesto Ágil](M.md#manifiesto-ágil)

### AGPL

*GNU Affero General Public License* · También: licencia BSD, BSD, AGPLv3

Licencia open source que obliga a publicar el código modificado incluso si solo ofreces el software como servicio por red. La adoptaron Redis 8 y Elasticsearch en 2024-2025.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Agregado

También: aggregate, agregados

Grupo de entidades y value objects que se trata como una unidad de consistencia, con una raíz por la que pasa todo acceso. Garantiza sus reglas (invariantes) dentro de una transacción. Se recomienda pequeño y referenciar otros agregados solo por id.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

*agrupar* → [GROUP BY](G.md#group-by)

*agrupar peticiones* → [Batching](B.md#batching)

### AI engineering

También: ingeniería de IA, AI engineer, ingeniero de IA

Especialidad que construye productos sobre modelos de IA ya entrenados: integrarlos, diseñar prompts, conectarles datos y herramientas, evaluarlos y operarlos. Es el perfil con más demanda en 2026.

Aparece en: [10 · El mercado laboral de 2026 con IA](../10-carrera-y-entrevistas/09-mercado-laboral-2026.md)

### AI fluency

También: fluidez con IA

Habilidad de trabajar bien con IA: formular instrucciones claras, validar la salida y depurar cuando falla. Google la evalúa explícitamente en su piloto de entrevistas.

Aparece en: [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

*AI-assisted coding* → [Ronda con IA permitida](R.md#ronda-con-ia-permitida)

*AI-Assisted Coding interview* → [Ronda con IA permitida](R.md#ronda-con-ia-permitida)

### AI-friendly code design

Técnica del Thoughtworks Radar (2025): los patrones que ayudan a los agentes de IA coinciden con las buenas prácticas de siempre: nombres expresivos, modularidad y DRY.

Aparece en: [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md)

*AIP* → [Google AIP](G.md#google-aip)

### Airflow

También: Apache Airflow

Orquestador de flujos de datos que define tareas como DAGs en Python.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Aislamiento

También: isolation

Propiedad de las transacciones que evita que otras vean estados intermedios. Las sagas no la tienen: otros pueden ver datos a medio procesar.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### ajv

Validador de datos para JavaScript que usa esquemas JSON Schema.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*AKIA* → [Clave de acceso](C.md#clave-de-acceso)

### Akka

También: Apache Pekko, Pekko

Toolkit de actores para la JVM (Scala y Java). Apache Pekko es su bifurcación de código abierto tras el cambio de licencia de Akka.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Akka / Pekko

También: Akka, Pekko

Toolkits de actores para la JVM (Scala y Java). Pekko es el fork open source de Akka tras su cambio de licencia.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*AKS* → [Kubernetes gestionado](K.md#kubernetes-gestionado)

### Alarms (Durable Objects)

También: alarms, reminders, reminders (Orleans)

Timers persistentes que ofrecen las plataformas de actores: las alarms de Durable Objects y los reminders de Orleans se disparan aunque el actor se haya reiniciado.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### ALB

*Application Load Balancer*

Balanceador L7 gestionado de AWS: entiende HTTP y enruta por ruta, cabecera o host.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Alcance

También: scope

Cuánto sistema y cuánta gente afecta tu trabajo: una funcionalidad, los objetivos de un equipo o los de varios equipos. Es la primera dimensión que distingue Mid, Senior y Staff.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · El mercado laboral de 2026 con IA](../10-carrera-y-entrevistas/09-mercado-laboral-2026.md)

*aleatoriedad* → [Jitter](J.md#jitter)

### Alembic

Herramienta de migraciones de base de datos para Python, asociada a SQLAlchemy.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*alert fatigue* → [Fatiga de alertas](F.md#fatiga-de-alertas)

### Alerta

También: alert, alertas, alerting, alertas ruidosas

Aviso automático que se dispara cuando una métrica cruza un umbral y avisa a quien está de guardia. Una alerta ruidosa salta a menudo sin que haga falta actuar y quema al equipo.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Alertar por síntomas

También: síntomas vs. causas, symptom-based alerting

Práctica de alertar por lo que nota el usuario (errores, latencia, consumo del error budget) y no por causas internas como CPU alta, que se dejan para los dashboards.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### alg: none

Valor del campo de algoritmo de un JWT que indica "sin firma". Una librería que lo acepta deja a cualquiera fabricar tokens válidos; hay que fijar el algoritmo esperado.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

*algoritmo de Dijkstra* → [Dijkstra](D.md#dijkstra)

### Algoritmo de Floyd

También: liebre y tortuga, punteros rápido y lento

Técnica para detectar un ciclo en una lista enlazada: un puntero avanza de uno en uno y otro de dos en dos; si llegan a encontrarse, hay ciclo.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### Algoritmo de Kahn

También: Kahn

Forma de calcular un orden topológico: metes en una cola los nodos sin dependencias pendientes, los sacas uno a uno y vas liberando a sus dependientes. Si quedan nodos sin procesar, hay un ciclo.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*algoritmo de ordenación* → [Ordenación](O.md#ordenación)

### Algoritmo none

También: alg none

Valor del campo de algoritmo de un JWT que indica que no está firmado. Una librería mal configurada que lo acepta permite a cualquiera fabricar tokens válidos.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Alias

También: referencia, reference

Token cuyo valor apunta a otro token en lugar de a un valor literal. En DTCG se escribe con llaves: `"{color.blue.600}"`. Es lo que permite cambiar temas reasignando referencias.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*alias tokens* → [Token semántico](T.md#token-semántico)

### alias y root

También: alias, root (Nginx)

Directivas de Nginx que dicen de qué carpeta servir archivos. Combinar `alias` con un `location` sin barra final permite leer archivos fuera de la carpeta prevista.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*ALL* → [Nivel de consistencia (Cassandra)](N.md#nivel-de-consistencia-cassandra)

### Allocator

También: asignador de memoria, free list, lista de libres

Componente que reparte y recupera bloques de memoria para un programa (lo que hay detrás de malloc o new). Suele llevar una lista de libres: bloques disponibles para reutilizar.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### ALLOW FILTERING

Cláusula de Cassandra que permite consultas que obligan a recorrer muchas particiones. Si aparece mucho, la base de datos se está usando contra su patrón de acceso.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*allowJs* → [skipLibCheck](S.md#skiplibcheck)

*allowlist* → [Registro con lista de permitidos](R.md#registro-con-lista-de-permitidos)

*AlloyDB* → [Base de datos gestionada](B.md#base-de-datos-gestionada)

*almacén clave-valor* → [Clave-valor](C.md#clave-valor)

*almacén de eventos* → [Event store](E.md#event-store)

### Almacén de sesiones compartido

También: session store, RedisStore, SESSION_ENGINE

Guardar las sesiones en Redis o en la base de datos para que cualquier instancia pueda leerlas. Es la opción más común al escalar.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md)

### Alpine

También: Alpine Linux

Distribución de Linux minúscula muy usada como imagen base. Usa musl en lugar de glibc, lo que a veces causa incompatibilidades sutiles: de ahí el 'con cuidado'.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### alt

También: texto alternativo, alt text

Atributo de `<img>` con una descripción textual de la imagen para lectores de pantalla y para cuando no carga. Las imágenes decorativas llevan `alt=""`.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*Alt+F12* → [Peek](P.md#peek)

*alta cardinalidad* → [Cardinalidad](C.md#cardinalidad)

*alta cohesión* → [Cohesión](C.md#cohesión)

*alta disponibilidad* → [Disponibilidad](D.md#disponibilidad)

### ALTER TABLE

También: DROP COLUMN, RENAME

Sentencia SQL que modifica una tabla existente (añadir, renombrar o borrar columnas). En tablas grandes puede bloquearla minutos; DROP COLUMN o RENAME en el mismo despliegue que el código rompen el rollback.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*alternativa de respaldo* → [Fallback](F.md#fallback)

### Alucinación

También: alucinaciones, hallucination, API alucinada, alucinado, paquetes alucinados

Cuando un modelo de IA genera algo que suena correcto pero es falso: una función, una opción o un paquete que no existen.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*Amazon CloudFront* → [CloudFront](C.md#cloudfront)

*Amazon Dynamo* → [Dynamo](D.md#dynamo)

*Amazon DynamoDB* → [DynamoDB](D.md#dynamodb)

*Amazon ECS* → [ECS](E.md#ecs)

*Amazon EventBridge* → [EventBridge](E.md#eventbridge)

*Amazon Kinesis* → [Kinesis](K.md#kinesis)

*Amazon S3* → [S3](S.md#s3)

*ambient mode* → [Istio](I.md#istio)

*amortizado* → [Coste amortizado](C.md#coste-amortizado)

*amplificación de reintentos* → [Tormenta de reintentos](T.md#tormenta-de-reintentos)

### Análisis automático de canary

También: automated canary analysis, ACA

Comparación estadística y automática de las métricas de la versión canary frente a la estable, que decide si seguir subiendo tráfico o hacer rollback sin intervención humana.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*análisis de causa raíz* → [Causa raíz](C.md#causa-raíz)

*análisis de composición* → [SCA](S.md#sca)

### Análisis de errores

También: error analysis

Leer trazas o transcripciones reales de un sistema con LLM y clasificar sus fallos en categorías antes de decidir qué medir o arreglar.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Análisis estático

También: static analysis

Examinar el código sin ejecutarlo para encontrar errores: comprobación de tipos, linters, SAST. Es barato y se ejecuta en cada PR.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

*análisis estático de seguridad* → [SAST](S.md#sast)

*análisis post-incidente* → [Postmortem](P.md#postmortem)

*analizador sintáctico* → [Parser](P.md#parser)

### Ancho de banda

También: bandwidth

Cantidad de datos que se pueden transferir por segundo por una red. En una estimación se calcula como QPS × tamaño medio de respuesta.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md)

### Ancla

También: anclas, anchor, ^, $

En una regex, `^` marca el inicio y `$` el final del texto. Sin anclas, `\d+` acepta "abc123xyz" porque solo busca dígitos en cualquier parte.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Anclaje

También: anchoring, anclar

Efecto por el que la primera cifra que se dice en una negociación condiciona todo lo que viene después. Por eso conviene no dar tú el primer número, o darlo bien fundamentado.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

*anemic domain model* → [Modelo de dominio anémico](M.md#modelo-de-dominio-anémico)

### Angular

También: zone.js, @Component

Framework de Google con decoradores (`@Component`) e inyección de dependencias. Angular 22 (2026) usa signals como modelo de reactividad y prescinde por defecto de zone.js, la librería que antes detectaba cambios parcheando las APIs asíncronas.

Aparece en: [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*anidación* → [Nesting nativo](N.md#nesting-nativo)

### Anillo de foco

También: focus ring, --focus-ring

Indicador visual (contorno) que marca qué elemento tiene el foco del teclado. Conviene definirlo como token (`--focus-ring`) con contraste suficiente.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*anillo de hash* → [Consistent hashing](C.md#consistent-hashing)

### Anonimizar

También: anonimización

Transformar datos personales para que ya no se pueda identificar a la persona, de modo que puedes conservar el resto (por ejemplo, para contabilidad).

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

*anotación* → [Decorador](D.md#decorador)

### Anotación de despliegue

También: deploy annotation, marcas de despliegue

Marca sobre las gráficas de métricas (en Grafana, por ejemplo) que indica cuándo hubo un despliegue o cambio de flag, para correlacionar cambios con errores.

Aparece en: [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Anotación de tipo

También: type hints, anotaciones de tipo

Indicación explícita del tipo de una variable, parámetro o retorno. En Python son opcionales y las comprueban herramientas externas como mypy o Pyright.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*anotaciones* → [Decorador](D.md#decorador)

*anotaciones de tipo* → [Type hints](T.md#type-hints)

### Anti-corruption layer

También: capa anticorrupción, ACL

Concepto de DDD: capa que traduce entre tu modelo y el de otro sistema (heredado o de terceros) para que sus conceptos y rarezas no contaminen el tuyo.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Anti-entropía

También: anti-entropy

Proceso de fondo que compara réplicas y corrige diferencias, normalmente usando árboles de Merkle para encontrarlas sin comparar todos los datos.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Anti-patrón

También: antipatrón, anti-patrones

Solución que parece razonable y se repite mucho pero produce más problemas de los que resuelve.

Aparece en: [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Anticorruption Layer

También: ACL, capa anticorrupción

Capa que traduce el modelo de un sistema externo o legado al tuyo para que sus conceptos no contaminen tu código. Si cambias de proveedor, solo cambias esa capa.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Antigravity CLI

Herramienta de línea de comandos de Google que sustituyó a Gemini CLI en el plan gratuito en junio de 2026.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

### any

También: as any, : any, unknown

Tipos de TypeScript: `any` desactiva la comprobación de tipos (acepta cualquier cosa sin quejarse); `unknown` acepta cualquier valor pero obliga a comprobarlo antes de usarlo. Abusar de ellos anula las ventajas del tipado.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

### Anycast

Técnica de red en la que la misma dirección IP se anuncia desde muchos sitios y cada usuario llega al más cercano. La usan CDNs y servicios DNS para repartir carga y resistir fallos.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*AP* → [CP / AP](C.md#cp--ap)

### Apache Beam

También: Beam

Modelo de programación unificado para pipelines de datos por lotes y en streaming que se ejecutan en distintos motores.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*Apache Cassandra* → [Cassandra](C.md#cassandra)

### Apache Flink

También: Flink

Motor open source de procesamiento de streams con estado, ventanas de tiempo y garantías exactly-once internas.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*Apache HBase* → [HBase](H.md#hbase)

*Apache Kafka* → [Kafka](K.md#kafka)

*Apache Parquet* → [Parquet](P.md#parquet)

*Apache Thrift* → [Thrift](T.md#thrift)

*Apache ZooKeeper* → [ZooKeeper](Z.md#zookeeper)

### Apagado limpio

También: graceful shutdown, cierre limpio

Terminar un proceso sin perder trabajo: dejar de aceptar peticiones nuevas, acabar las que están en curso, guardar el estado y cerrar conexiones antes de salir.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md)

### APG

*ARIA Authoring Practices Guide*

Guía del W3C con los patrones de roles y teclado para cada tipo de widget (pestañas, menú, combobox, diálogo), con ejemplos funcionales. Es la referencia para revisar componentes complejos.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### API

*Application Programming Interface* · También: APIs, interfaz de programación

Contrato que define cómo otros programas se comunican con tu sistema: qué operaciones existen, qué reciben y qué devuelven. En system design es lo que el diseño tiene que cumplir.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

*API contract* → [Contrato](C.md#contrato)

*API de lotes* → [Batch API](B.md#batch-api)

### API gateway

También: gateway de conexiones, gateway, pasarela de API

Reverse proxy especializado en APIs que centraliza autenticación, rate limiting, enrutado a distintos servicios, versionado y métricas por cliente. Decide quién pasa y a dónde va; la lógica de negocio queda en los servicios.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### API key

También: clave de API

Clave secreta que identifica a un cliente de una API; sirve para autenticarlo y para aplicarle límites.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*API REST* → [REST](R.md#rest)

*API Security Top 10* → [OWASP API Security Top 10](O.md#owasp-api-security-top-10)

*API Top 10* → [OWASP API Security Top 10](O.md#owasp-api-security-top-10)

### API-first

También: contract-first, API first

Diseñar y acordar el contrato de una API (endpoints, esquemas, errores) antes de implementarla, normalmente en OpenAPI. De él se generan documentación, clientes, mocks y validaciones.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*Api-Version* → [Versionado de API](V.md#versionado-de-api)

*API1* → [BOLA](B.md#bola)

*API2* → [Broken Authentication](B.md#broken-authentication)

*API3* → [BOPLA](B.md#bopla)

*APIs deprecadas* → [Deprecado](D.md#deprecado)

### APM

*Application Performance Monitoring*

Herramientas que miden el rendimiento de una aplicación en producción: latencia por endpoint, consultas por petición, errores.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### APNs

*Apple Push Notification service*

Servicio de Apple para enviar notificaciones push a dispositivos iOS y macOS.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Apollo

También: Apollo Server, GraphQL Yoga

Apollo y GraphQL Yoga son librerías populares para construir servidores (y clientes) GraphQL en JavaScript.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

*app de autenticación* → [TOTP](T.md#totp)

*App Router* → [Next.js](N.md#nextjs)

### Append-only

También: solo añadir, inmutable

Almacenamiento en el que solo se añaden registros nuevos y nunca se modifican ni borran los existentes. Da historial completo y auditoría.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*AppError* → [Error de dominio](E.md#error-de-dominio)

### Appetite

También: apetito

Concepto de Shape Up: fijar primero cuánto tiempo estás dispuesto a invertir en algo y ajustar el alcance a ese tiempo, en lugar de estimar el alcance y negociar el plazo.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

### Apple HIG

*Human Interface Guidelines* · También: HIG

Guías de diseño de Apple para iOS, iPadOS, macOS, watchOS, tvOS y visionOS: principios y patrones de plataforma (navegación, gestos, Dynamic Type, SF Symbols, accesibilidad), más que una librería.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Application service

También: servicio de aplicación, application services

Código que orquesta un caso de uso: carga agregados, llama al dominio, guarda, publica eventos y gestiona la transacción. No debe contener reglas de negocio.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### application.yml

También: settings.py

Ficheros de configuración principales: `application.yml` en Spring, `settings.py` en Django.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

*application/problem+json* → [RFC 9457](R.md#rfc-9457)

### apply

También: terraform apply

Comando que ejecuta los cambios de un plan de Terraform u OpenTofu sobre la infraestructura real.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*approve-scripts* → [npm 12](N.md#npm-12)

*apretón de manos* → [Handshake](H.md#handshake)

### Aprobación humana

También: human-in-the-loop, humano en el bucle

Exigir que una persona confirme antes de que un agente ejecute ciertas acciones, sobre todo las irreversibles o de alto impacto.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

*araña web* → [Web crawler](W.md#web-crawler)

*arbitrary values* → [Clases arbitrarias](C.md#clases-arbitrarias)

### Árbol

También: tree, árboles, árbol binario

Estructura jerárquica de nodos en la que cada nodo tiene un padre (salvo la raíz) y cero o más hijos. Es un grafo conexo sin ciclos; ejemplos: directorios, el DOM, un AST.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

*árbol B* → [B-tree](B.md#b-tree)

### Árbol balanceado

También: árbol autobalanceado, self-balancing tree

Árbol de búsqueda que se reorganiza al insertar o borrar para mantener la altura en O(log n). AVL y rojo-negro son los ejemplos clásicos; están detrás de los mapas ordenados.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*árbol binario de búsqueda* → [BST](B.md#bst)

*árbol cuaternario* → [Quadtree](Q.md#quadtree)

### Árbol de accesibilidad

También: accessibility tree

Versión del DOM que el navegador expone a las tecnologías de asistencia, con el nombre accesible, rol, estado y valor de cada elemento. Se construye a partir del HTML semántico y ARIA.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### Árbol de Merkle

También: Merkle tree, árboles de Merkle

Árbol de hashes donde cada nodo resume a sus hijos. Comparando la raíz y bajando solo por las ramas distintas, dos réplicas encuentran rápido qué datos difieren.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*árbol de prefijos* → [Trie](T.md#trie)

### Árbol de renderizado

También: render tree

Combinación del DOM y el CSSOM con solo los nodos visibles y sus estilos calculados, a partir de la cual el navegador hace layout y paint.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*árbol de supervisión* → [Supervisor](S.md#supervisor)

### Árbol de utilidad

También: utility tree

En ATAM, desglose de los atributos de calidad en escenarios concretos priorizados por importancia y dificultad.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

### Árbol rojo-negro

También: red-black tree, rojo-negro

Árbol binario de búsqueda autobalanceado que colorea los nodos de rojo o negro y aplica reglas sobre esos colores para garantizar O(log n). Lo usan TreeMap de Java y muchos mapas ordenados.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*architectural style* → [Estilo de arquitectura](E.md#estilo-de-arquitectura)

*architecture tests* → [Tests de arquitectura](T.md#tests-de-arquitectura)

### ARCHITECTURE.md

Archivo convencional en la raíz de un repo que resume su arquitectura para quien llega nuevo.

Aparece en: [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

*archivo de bloqueo* → [Lockfile](L.md#lockfile)

### ArchUnit

También: ArchUnitNET

Librería de Java (y su versión ArchUnitNET para .NET) para escribir tests de arquitectura: p. ej. «el paquete domain no importa infraestructura».

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

*área de preparación* → [Staging area](S.md#staging-area)

### ARG y ENV

También: ARG, ENV, build secrets

Instrucciones de Dockerfile para variables de build (`ARG`) y de entorno (`ENV`). Un secreto en ellas queda en el historial de la imagen; para eso existen los *build secrets*.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Argo Rollouts

Controlador de Kubernetes que añade estrategias de despliegue avanzadas (canary, blue-green) con pasos, pesos de tráfico y análisis automático.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

### Argon2id

También: Argon2, bcrypt, scrypt

Algoritmos de hash de contraseñas diseñados para ser lentos y costosos de atacar, con sal incluida. Argon2id es la recomendación actual; bcrypt y scrypt siguen siendo aceptables.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Argumento por defecto mutable

También: mutable default argument, def f(xs=[])

Trampa de Python: un valor por defecto como `[]` se crea una sola vez al definir la función y se comparte entre llamadas. Se usa `None` y se crea dentro.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### ARIA

*Accessible Rich Internet Applications* · También: WAI-ARIA, atributos aria-*

Conjunto de atributos HTML (`role`, `aria-label`, `aria-expanded`, `aria-describedby`...) que comunican a las tecnologías de asistencia lo que el HTML no expresa. Mal usado es peor que no usarlo, porque promete un comportamiento que no existe.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### aria-hidden

Atributo que oculta un elemento a las tecnologías de asistencia aunque sea visible. Nunca debe ponerse en algo que recibe foco, porque el usuario llegaría a un elemento "invisible".

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### aria-label

También: aria-describedby, aria-expanded

`aria-label` da un nombre accesible a un elemento que no tiene texto visible (un botón con solo icono). `aria-describedby` enlaza una descripción adicional y `aria-expanded` indica si un desplegable está abierto.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### aria-live

También: región viva, live region, polite, assertive

Atributo que marca una región cuyos cambios anuncia el lector de pantalla sin mover el foco, como errores de validación o toasts. `polite` espera a que el usuario termine; `assertive` interrumpe y es solo para lo urgente. La región debe existir antes de cambiar su contenido.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*arista* → [Grafo](G.md#grafo)

### Ark UI

También: Zag.js

Componentes headless para React, Vue, Solid y Svelte, construidos sobre Zag.js, que modela el comportamiento de cada componente como una máquina de estados.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

*ArkType* → [Valibot](V.md#valibot)

### ARM

Arquitectura de procesador distinta de x86, usada en móviles, Mac con Apple Silicon y muchos servidores en la nube. Un binario compilado para x86 no arranca en ARM sin emulación.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*arnés* → [Harness](H.md#harness)

### Arquetipos de Staff

También: staff archetypes, Arquitecto, Solver, Right Hand

Las cuatro formas de ser Staff según Will Larson: Tech Lead (dirige la ejecución de un equipo), Arquitecto (dirección técnica de un área), Solver (va a los problemas más difíciles) y Right Hand (amplía el alcance de un directivo).

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### Arquitectura

También: architecture

La organización de alto nivel de un sistema: qué piezas tiene, cómo se comunican y qué decisiones difíciles de cambiar se tomaron.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md)

*arquitectura cebolla* → [Onion Architecture](O.md#onion-architecture)

*arquitectura como código* → [Diagramas como código](D.md#diagramas-como-código)

*arquitectura de islas* → [Islands architecture](I.md#islands-architecture)

### Arquitectura de plugins

También: microkernel, plugins, extensiones

Estilo con un núcleo mínimo y estable que define puntos de extensión, y plugins independientes que añaden funcionalidad (VS Code, ESLint, WordPress).

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Arquitectura de software

También: arquitectura

Conjunto de decisiones de un sistema que son caras de cambiar: cómo se divide, qué depende de qué, cómo se comunican las partes y qué atributos de calidad se priorizan.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Arquitectura en capas

También: layered architecture, capas, n-tier, n capas

Estilo que divide el código en capas horizontales (presentación, negocio, datos) donde cada una solo llama a la de abajo. Simple, pero el negocio acaba dependiendo de la base de datos.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Arquitectura evolutiva

También: evolutionary architecture

Arquitectura diseñada para soportar cambios guiados e incrementales, protegiendo sus características con fitness functions.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Arquitectura hexagonal

También: hexagonal, ports & adapters, puertos y adaptadores

Estilo de Alistair Cockburn: el dominio y los casos de uso están en el centro y no conocen ninguna tecnología; hablan con el exterior por puertos (interfaces propias) y adaptadores (implementaciones concretas).

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*arquitectura limpia* → [Clean Architecture](C.md#clean-architecture)

### Arquitectura orientada a eventos

También: event-driven, EDA, event-driven architecture

Estilo en el que los componentes se comunican publicando y escuchando eventos en lugar de llamarse directamente. Reduce acoplamiento, pero complica depurar y obliga a convivir con consistencia eventual.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Arquitectura por celdas

También: cell, celda, cell-based architecture

Dividir el sistema en copias independientes (celdas), cada una con su propio subconjunto de clientes, para que un fallo quede contenido en una celda.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Arrange/Act/Assert

También: AAA, preparar/actuar/comprobar

Estructura de un test en tres bloques: preparar los datos, ejecutar la acción y comprobar el resultado. Equivale a Given/When/Then.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md)

*arranque en frío* → [Cold start](C.md#cold-start)

### Array

También: arreglo, vector, arrays

Estructura que guarda elementos contiguos en memoria. Acceder por índice es O(1), pero insertar o borrar en medio es O(n) porque hay que desplazar el resto.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Array dinámico

También: dynamic array, ArrayList, Vec, list de Python

Array que crece solo: cuando se llena, reserva uno más grande (normalmente el doble) y copia los elementos. Es la list de Python, el Array de JS, el ArrayList de Java o el Vec de Rust.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Artefacto

También: artifact, artefactos

Resultado inmutable de un build: una imagen de contenedor, un binario, un paquete. La regla es construirlo una vez y promover ese mismo artefacto por staging y producción.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*artículo académico* → [Paper](P.md#paper)

### Artifact attestations

También: attestations, atestaciones

Declaraciones firmadas que GitHub genera para probar qué workflow, desde qué commit, produjo un artefacto. Permiten verificar su procedencia.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*as unknown as* → [Doble aserción](D.md#doble-aserción)

### asChild

También: render (prop)

Prop de Radix (en Base UI, `render`) con la que un componente presta su comportamiento y estilos a otro elemento, por ejemplo un enlace `<a>` que actúa como botón.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### ASCII

*American Standard Code for Information Interchange*

Codificación antigua de 128 caracteres (letras inglesas, números, signos) en 7 bits. UTF-8 coincide con ella en esos 128.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### Aserción

También: assertion, aserciones, expect, assert

En un test, la comprobación de que un resultado es el esperado (`expect(total).toBe(42)`). Sin aserciones útiles, un test no prueba nada. En TypeScript, *aserción de tipo* es otra cosa: `as`.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Aserción de tipo

También: type assertion

Operador de TypeScript (`valor as Tipo`) que le dice al compilador "confía en mí" y cambia el tipo sin comprobar nada en ejecución. Sobre datos externos es un hallazgo de revisión.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*aserción non-null* → [Non-null assertion](N.md#non-null-assertion)

*ASI* → [OWASP Top 10 for Agentic Applications](O.md#owasp-top-10-for-agentic-applications)

*ASI02* → [Tool Misuse](T.md#tool-misuse)

*ASI03* → [Identity and Privilege Abuse](I.md#identity-and-privilege-abuse)

*asignación masiva* → [Mass assignment](M.md#mass-assignment)

*asíncrona* → [Comunicación síncrona y asíncrona](C.md#comunicación-síncrona-y-asíncrona)

*asíncrono* → [Comunicación síncrona y asíncrona](C.md#comunicación-síncrona-y-asíncrona)

### Asistente de IA

También: asistente de código, AI assistant

Herramienta de IA que te ayuda mientras programas (autocompletar, chat, explicar código), pero donde tú llevas el control paso a paso.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · El mercado laboral de 2026 con IA](../10-carrera-y-entrevistas/09-mercado-laboral-2026.md)

*asm* → [Ensamblador](E.md#ensamblador)

### ASP.NET

También: ASP.NET Core, ASP.NET MVC

Framework web de Microsoft para .NET, con MVC e inyección de dependencias integrada.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*aspectos transversales* → [Preocupaciones transversales](P.md#preocupaciones-transversales)

*assembly* → [Ensamblador](E.md#ensamblador)

*assistive technology* → [Tecnologías de asistencia](T.md#tecnologías-de-asistencia)

### AST

*Abstract Syntax Tree* · También: árbol sintáctico, árbol de sintaxis abstracta

Árbol que representa la estructura de un código fuente tras analizarlo: cada nodo es una construcción (una función, una suma, un if). Lo usan compiladores, linters y formateadores.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### ast-grep

También: sg, sgconfig.yml

Herramienta de búsqueda y reescritura estructural de código basada en tree-sitter. Escribes un patrón con forma de código (`console.log($$$ARGS)`) y encuentra todas sus apariciones.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Astro

También: client:load, client:visible, client:idle

Framework para sitios de contenido con arquitectura de islas: HTML estático y solo ciertos componentes interactivos con JavaScript, cargados con directivas `client:load`, `client:visible` o `client:idle`. Admite islas de React, Vue o Svelte.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### ASVS

*Application Security Verification Standard*

Estándar de OWASP con requisitos de seguridad concretos y verificables, organizados por niveles. Sirve como checklist de revisión o de requisitos.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*async* → [defer](D.md#defer)

### async/await

También: asíncrono, asincronía, await

Sintaxis para escribir código asíncrono con aspecto secuencial: await suspende la función hasta que llega el resultado sin bloquear el hilo. No hace el código paralelo; deja al hilo hacer otras cosas mientras espera.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

### AsyncAPI

Estándar, similar a OpenAPI, para describir APIs de mensajería y eventos (Kafka, colas, WebSockets).

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*asynchronous replication* → [Replicación síncrona y asíncrona](R.md#replicación-síncrona-y-asíncrona)

### asyncio

Librería estándar de Python para programación asíncrona con async/await y un event loop.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

*asyncio.gather* → [Promise.all](P.md#promiseall)

*AT* → [Tecnologías de asistencia](T.md#tecnologías-de-asistencia)

### At-least-once

También: exactly-once, exactamente una vez, entrega at-least-once, entrega al menos una vez

Garantía de entrega en la que cada mensaje llega una o más veces: nunca se pierde, pero puede duplicarse. La entrega exactamente una vez no se garantiza en general; su efecto se consigue con al menos una vez más procesamiento idempotente.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### At-most-once

También: como mucho una vez

Garantía de entrega en la que un mensaje puede perderse pero nunca se duplica. Pasa sin querer si confirmas el mensaje antes de procesarlo.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### ATAM

*Architecture Tradeoff Analysis Method*

Método del SEI para evaluar una arquitectura frente a sus atributos de calidad antes de construirla: árbol de utilidad, escenarios de calidad y búsqueda de riesgos, puntos de sensibilidad y de trade-off.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Ataque alg: none

También: alg none

Ataque en el que se manda un JWT que declara 'sin algoritmo de firma'. Si el servidor no fija qué algoritmos acepta, puede darlo por válido sin firma.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*ataque de repetición* → [Replay attack](R.md#replay-attack)

### Ataque de tiempo

También: timing attack, ataques de tiempo

Ataque que deduce información secreta midiendo cuánto tarda una operación, por ejemplo una comparación de firmas con == que termina antes cuanto antes encuentra una diferencia.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

### Atlassian Design System

También: @atlaskit, token()

Design system de Jira y Confluence, con tokens semánticos muy completos que se usan con `token('color.text.subtle')`, herramientas de migración desde valores sueltos y reglas de ESLint que prohíben colores literales.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*atomic commit* → [Commit atómico](C.md#commit-atómico)

### Atomic design

También: átomos, moléculas, organismos, plantillas

Modelo de Brad Frost (2013) que divide la interfaz en átomos (botón), moléculas (campo de búsqueda), organismos (cabecera), plantillas y páginas. Útil como forma de pensar la composición; criticado por sus fronteras arbitrarias como estructura de carpetas.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Atomicidad

También: atómico, operación atómica, atomicity

Propiedad de una operación que se ve como indivisible: o ocurre entera o no ocurre, sin estados intermedios visibles para otros. contador++ no es atómico en casi ningún lenguaje.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### AtomicInteger

También: sync/atomic, operaciones atómicas

Tipos y funciones (AtomicInteger en Java, sync/atomic en Go) que hacen operaciones como incrementar un contador de forma atómica con instrucciones especiales de la CPU, sin necesidad de lock.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### Atributos de calidad

También: requisitos no funcionales, -ilities, características de arquitectura, quality attributes

Propiedades que un sistema debe tener además de hacer lo que se pide: rendimiento, disponibilidad, seguridad, mantenibilidad, coste, etc. Compiten entre sí y deben ser medibles (p. ej. «p99 < 300 ms»).

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Atrofia de habilidades

También: atrofia, deskilling

Pérdida o falta de desarrollo de habilidades por delegarlas siempre en la IA. El riesgo es mayor en juniors: si no aprenden a depurar, no podrán verificar.

Aparece en: [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

### ATS

*Applicant Tracking System* · También: Greenhouse, Lever, Workday, Ashby

Software donde las empresas reciben y gestionan candidaturas (Greenhouse, Lever, Workday, Ashby...). Extrae el texto del CV, permite buscar por palabras clave y filtrar con preguntas obligatorias del formulario.

Aparece en: [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*attack surface* → [Superficie de ataque](S.md#superficie-de-ataque)

*aud* → [Claims](C.md#claims)

### Audiencia

También: aud, audience

Campo de un token (aud) que indica para qué servicio fue emitido. Comprobarlo impide usar en tu API un token pensado para otra.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*audit logs* → [Logs de auditoría](L.md#logs-de-auditoría)

*auditoría* → [Logs de auditoría](L.md#logs-de-auditoría)

### Augmented coding

También: programación aumentada

Término de Kent Beck para programar con un agente de IA manteniendo la disciplina (TDD, código limpio) y el control humano, en contraste con el vibe coding.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md)

*Aurora* → [Base de datos gestionada](B.md#base-de-datos-gestionada)

### Ausencia de valor

También: null, undefined, None, nil

Cómo representa cada lenguaje "no hay valor": `null`/`undefined` en JS, `None` en Python, `nil` en Go, `null` en Java y `NULL` en SQL. Olvidar tratarla es la fuente de bugs más común.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Autenticación

También: authentication, authn

Comprobar quién eres (login, token, certificado). No confundir con autorización, que decide qué puedes hacer.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Autenticación accesible

También: accessible authentication

Criterio de WCAG 2.2 que prohíbe exigir una prueba cognitiva (recordar o transcribir algo, resolver un puzle) para iniciar sesión sin ofrecer una alternativa, como pegar la contraseña o usar un gestor.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*autenticación multifactor* → [MFA](M.md#mfa)

*autenticación rota* → [Broken Authentication](B.md#broken-authentication)

### Auth.js

También: openid-client, authlib

Librerías para integrar OAuth/OIDC en tu app: Auth.js y openid-client en JavaScript, authlib en Python.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Auth0

Servicio en la nube de autenticación e identidad (login, registro, SSO). Ejemplo típico de subdominio genérico que se compra en vez de construir.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Authentication Failures

También: fallos de autenticación, A07

Categoría A07 del OWASP Top 10:2025: credenciales débiles, sesiones mal gestionadas, ausencia de MFA.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*authoritative server* → [Servidor autoritativo](S.md#servidor-autoritativo)

### Authorization (cabecera)

También: Authorization header, Bearer

Cabecera HTTP en la que el cliente manda su credencial, normalmente `Authorization: Bearer <token>`.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

### Authorization Code

También: flujo authorization code, código de autorización

Flujo de OAuth en el que el usuario se autentica en el proveedor, que devuelve un código temporal a tu app; tu app lo canjea por tokens. Con PKCE es el flujo recomendado para todos.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Auto-merge

También: merge automático

Integrar un PR automáticamente cuando pasa los checks requeridos, sin intervención humana. Para dependencias conviene limitarlo a parches con tests verdes.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Auto-waiting

También: esperas automáticas

Función de Playwright que espera sola a que un elemento esté visible y listo antes de interactuar con él, en lugar de usar esperas fijas que causan tests flaky.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Autocompletado

También: autocomplete, code completion

Nivel más básico de uso de IA para programar: el modelo sugiere la línea o el bloque siguiente mientras escribes y tú aceptas o rechazas cada sugerencia.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

*autopresentación* → [Pitch](P.md#pitch)

### Autoridad de certificación

También: CA, certificate authority, raíz de confianza

Entidad en la que confían navegadores y sistemas operativos y que firma certificados tras comprobar que quien los pide controla el dominio.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

### Autorización

También: authorization, authz, permisos, autorizar

Decidir si quien eres puede hacer esta acción sobre este recurso concreto. Si falla, la respuesta es 403 (o 404 para no revelar que existe).

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Autoscaling

También: autoescalado, escalado automático

Ajuste automático del número de instancias según la carga. Si reacciona tarde, un pico de tráfico puede tumbar el servicio antes de que lleguen las nuevas instancias.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

*availability* → [Disponibilidad](D.md#disponibilidad)

*availability zone* → [Zona de disponibilidad](Z.md#zona-de-disponibilidad)

*average case* → [Caso peor](C.md#caso-peor)

*average-load* → [Tipos de prueba de carga](T.md#tipos-de-prueba-de-carga)

### AVIF

También: WebP

Formatos modernos de imagen que comprimen mucho mejor que JPEG o PNG con la misma calidad. AVIF suele ganar en tamaño; WebP tiene más soporte histórico.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### AVL

*Adelson-Velsky y Landis (sus autores)* · También: árbol AVL

Árbol binario de búsqueda autobalanceado: tras cada cambio rota nodos para que las alturas de los dos subárboles de cada nodo no difieran en más de uno.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Avro

También: Apache Avro

Formato binario de serialización con esquema, muy usado junto a Kafka; permite evolucionar el esquema con reglas de compatibilidad.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*await* → [Promesa](P.md#promesa)

*Awaited* → [Tipos utilitarios](T.md#tipos-utilitarios)

*AWS* → [Plataforma cloud](P.md#plataforma-cloud)

### AWS Builders' Library

También: Builders' Library

Colección gratuita de artículos de ingenieros senior de Amazon sobre fiabilidad, reintentos, aislamiento de fallos y despliegues.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

### AWS CDK

*Cloud Development Kit* · También: CDK

Herramienta de AWS para definir infraestructura con código en TypeScript, Python u otros lenguajes.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*AWS Kiro* → [Kiro](K.md#kiro)

### AWS Lambda

También: Lambda

Servicio serverless de AWS que ejecuta funciones en respuesta a eventos y cobra por invocación y tiempo.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### AWS SAM

*Serverless Application Model* · También: SAM, template.yaml

Framework de AWS para definir aplicaciones serverless en plantillas (template.yaml) y desplegarlas.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

*AWS Secrets Manager* → [Gestor de secretos](G.md#gestor-de-secretos)

### AWS Step Functions

También: Step Functions

Servicio de AWS para orquestar flujos de pasos (máquinas de estados) con reintentos y gestión de errores.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### AWS Well-Architected

También: Well-Architected

Marco de buenas prácticas de AWS organizado en pilares: fiabilidad, seguridad, coste, rendimiento, excelencia operativa y sostenibilidad.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### axe-core

También: axe, jest-axe, @axe-core/playwright

Motor de reglas de accesibilidad automáticas más usado, de Deque. Se integra en Playwright, Jest, Storybook y CI. Detecta errores mecánicos (falta de etiqueta, contraste, ARIA inválido), no si la experiencia es comprensible.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Axon

También: Axon Framework

Framework de Java para CQRS y event sourcing.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*AZ* → [Zona de disponibilidad](Z.md#zona-de-disponibilidad)

### Azúcar sintáctico

También: syntactic sugar

Sintaxis que no añade capacidades nuevas al lenguaje, solo hace más cómodo escribir algo que ya se podía hacer de otra forma.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*Azure* → [Plataforma cloud](P.md#plataforma-cloud)

*Azure AD* → [Entra ID](E.md#entra-id)

### Azure Blob Storage

También: Azure Blob

Servicio de object storage de Microsoft Azure, equivalente a S3.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Azure Container Apps

También: Container Apps

Servicio de Azure para ejecutar contenedores sin gestionar un clúster de Kubernetes.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### Azure Functions

También: Durable Functions, Azure Durable Functions

Servicio serverless de Microsoft Azure. Durable Functions es su extensión para workflows duraderos con estado.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*Azure Key Vault* → [Gestor de secretos](G.md#gestor-de-secretos)

*Azure SQL* → [Base de datos gestionada](B.md#base-de-datos-gestionada)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
