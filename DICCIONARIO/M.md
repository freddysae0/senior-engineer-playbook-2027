# Diccionario · M

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

### M3 Expressive

También: Material 3 Expressive

Evolución de Material 3 presentada en 2025 con más variedad de formas, movimiento basado en físicas, tipografía más flexible y componentes nuevos.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*MAANG* → [FAANG](F.md#faang)

*macrotarea* → [Tarea](T.md#tarea)

*madge* → [dependency-cruiser](D.md#dependency-cruiser)

### MADR

*Markdown Any Decision Records*

Plantilla popular en Markdown para escribir ADRs.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md)

*magic number* → [Valor mágico](V.md#valor-mágico)

*magic value* → [Valor mágico](V.md#valor-mágico)

### Maglev

También: ring hash

Algoritmo de hash consistente de Google para balanceadores, disponible en Envoy junto al `ring_hash`. Reparte de forma muy uniforme y mueve pocas conexiones al cambiar los nodos.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### main

También: func main, __main__, rama principal, master, trunk, rama main

La rama del repositorio que representa el código integrado y listo (normalmente main). Las ramas cortas que se integran pronto en ella evitan conflictos grandes.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*main thread* → [Hilo principal](H.md#hilo-principal)

*major* → [Versionado semántico](V.md#versionado-semántico)

### Make illegal states unrepresentable

También: estados ilegales irrepresentables

Principio de diseñar los tipos para que una combinación inválida de datos (un pedido enviado sin dirección) ni siquiera compile.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

### Makefile

También: make

Archivo con tareas con nombre (`make test`, `make build`) que ejecuta la herramienta `make`. Suele resumir cómo se construye y prueba un proyecto.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

*makeStyles* → [Fluent 2](F.md#fluent-2)

*mal uso de herramientas* → [Tool Misuse](T.md#tool-misuse)

*mala configuración de seguridad* → [Security Misconfiguration](S.md#security-misconfiguration)

*malla de servicios* → [Service mesh](S.md#service-mesh)

### Malware

También: código malicioso

Software diseñado para causar daño: robar secretos, abrir accesos o cifrar datos.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

*mamparo* → [Bulkhead](B.md#bulkhead)

*manada atronadora* → [Thundering herd](T.md#thundering-herd)

*managed container platform* → [Plataforma gestionada de contenedores](P.md#plataforma-gestionada-de-contenedores)

*manager de contratación* → [Hiring manager](H.md#hiring-manager)

*manager de ingeniería* → [Engineering Manager](E.md#engineering-manager)

*mandato* → [Term](T.md#term)

*manejador* → [Handler](H.md#handler)

### Manejador de errores central

También: error handler, manejador global

Un único punto que captura las excepciones y las traduce a respuestas HTTP (dominio → 4xx, inesperado → 500 genérico), en vez de un `try/catch` en cada ruta.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### Manifiesto

También: manifiestos, manifest, package.json, go.mod, pyproject.toml, Cargo.toml, pom.xml, build.gradle.kts

Archivo que declara las dependencias, versiones y scripts de un proyecto: `package.json` en Node, `go.mod` en Go, `pyproject.toml` en Python, `Cargo.toml` en Rust, `pom.xml` o `build.gradle.kts` en Java/Kotlin.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Manifiesto Ágil

También: Agile Manifesto, Agile, ágil

Documento de 2001 con cuatro valores (personas, software funcionando, colaboración con el cliente, responder al cambio) y doce principios. Es el origen común de Scrum, XP y casi todo lo que se llama ágil.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Maniobra inversa de Conway

También: inverse Conway maneuver

Usar la Ley de Conway a propósito: organizar los equipos según la arquitectura que quieres obtener, para que el sistema evolucione hacia ella.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Mantenedor

También: maintainer

Persona con permiso para publicar versiones de un paquete open source. Comprometer su cuenta permite publicar versiones maliciosas.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Mantenibilidad

También: maintainability, mantener

Facilidad con la que el código puede entenderse y cambiarse en el futuro sin romper cosas.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Mantisa

También: exponente

En coma flotante, la mantisa guarda los dígitos significativos del número y el exponente indica dónde va la coma, como en la notación científica pero en binario.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

*manual de operación* → [Runbook](R.md#runbook)

*manual de operaciones* → [Runbook](R.md#runbook)

*Map* → [Hash map](H.md#hash-map)

### map, filter, reduce

También: map, filter, reduce

Funciones clásicas para transformar colecciones: map aplica una función a cada elemento, filter se queda con los que cumplen una condición y reduce los combina en un único valor.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*mapa de contexto* → [Context mapping](C.md#context-mapping)

*mapa de contextos* → [Context mapping](C.md#context-mapping)

*mapa hash* → [Hash map](H.md#hash-map)

### Mapa ordenado

También: TreeMap, BTreeMap, sorted map

Diccionario que mantiene las claves ordenadas, normalmente con un árbol balanceado. Buscar es O(log n) y permite recorrer en orden o pedir rangos de claves.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*mapeador objeto-relacional* → [ORM](O.md#orm)

### Mapped type

También: mapped types, tipo mapeado

Tipo de TypeScript que crea uno nuevo recorriendo las claves de otro (`{ [K in keyof T]: ... }`). Así se construyen `Partial` o `Readonly`.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Mapping

También: mappings

En Elasticsearch u OpenSearch, definición del esquema de un índice: qué campos tiene cada documento, de qué tipo son y cómo se analizan para buscar.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*maquetación* → [Layout](L.md#layout)

### Máquina de estados

También: state machine, máquinas de estados, transiciones de estado

Modelo en el que algo está siempre en un estado de una lista cerrada y solo puede pasar a otros por transiciones permitidas (pendiente → pagado, nunca cancelado → pagado).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Máquina virtual

*Virtual Machine* · También: VM, máquinas virtuales

Ordenador simulado por software que virtualiza el hardware y lleva su propio sistema operativo y kernel. Aísla más que un contenedor, pero es más pesada y arranca más despacio.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*marca de tiempo* → [Timestamp](T.md#timestamp)

*marcas de despliegue* → [Anotación de despliegue](A.md#anotación-de-despliegue)

*marcha atrás* → [Rollback](R.md#rollback)

*marco* → [Pila de llamadas](P.md#pila-de-llamadas)

*marco de pila* → [Pila de llamadas](P.md#pila-de-llamadas)

*marco de trabajo* → [Framework](F.md#framework)

### Markdown

Formato de texto plano con marcas sencillas (# para títulos, * para listas) que se convierte en documento con formato. Los archivos de instrucciones para agentes se escriben en Markdown.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### Marten

Librería .NET que usa PostgreSQL como base de documentos y almacén de eventos.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Mass assignment

También: asignación masiva

Fallo en el que el cliente manda campos extra (`isAdmin: true`) y el ORM los guarda porque se pasó `req.body` tal cual. Se evita validando con una lista cerrada de campos.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*master-slave* → [Líder-seguidor](L.md#líder-seguidor)

### Matchmaking

También: emparejamiento de jugadores

Componente que agrupa jugadores en partidas según criterios (nivel, región). Suele ser una cola global y escala distinto que las partidas.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Material Design 3

También: M3, Material 3

Design system de Google para Android, web y Flutter. Organiza los tokens en referencia, sistema y componente (`md.ref`, `md.sys`, `md.comp`) y popularizó el color dinámico. Es el sistema por defecto de Jetpack Compose.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Material UI

También: MUI

Librería de componentes React con estilos que implementa Material Design. Rápida de usar si aceptas su apariencia.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

*matriz de adyacencia* → [Lista de adyacencia](L.md#lista-de-adyacencia)

*matriz de carrera* → [Career ladder](C.md#career-ladder)

### Matriz de CI

También: matrix, matriz del CI

Configuración de CI que ejecuta el mismo trabajo con varias combinaciones (versiones del lenguaje, sistemas operativos). Te dice qué versiones soporta el proyecto.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

### Matriz de decisión

También: decision matrix

Tabla que puntúa opciones según criterios con peso, para comparar alternativas de forma explícita.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

*max-age* → [Cache-Control](C.md#cache-control)

*max-heap* → [Heap](H.md#heap)

*maxDiffPixels* → [Playwright](P.md#playwright)

### Máximo de tokens

También: max tokens, max_tokens

Parámetro que limita cuántos tokens puede generar el modelo en una respuesta. Si se alcanza, la respuesta queda cortada.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### maxSurge

También: maxUnavailable

Parámetros de un rolling update en Kubernetes: maxSurge indica cuántos Pods extra pueden crearse por encima de las réplicas deseadas; maxUnavailable, cuántos pueden faltar a la vez.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

### Mayoría

También: majority

Más de la mitad de los nodos de un clúster de consenso. Sin mayoría no se pueden confirmar escrituras; por eso un clúster de 4 nodos no tolera más fallos que uno de 3.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### MCP

*Model Context Protocol* · También: servidor MCP

Protocolo abierto para que un agente de IA se conecte a herramientas y fuentes de datos externas a través de un "servidor MCP". Figma y Storybook ofrecen servidores MCP para que el agente lea diseños, componentes y documentación.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md)

*MCP server* → [Servidor MCP](S.md#servidor-mcp)

### .mcp.json

Archivo de configuración en el repositorio que declara qué servidores MCP usa el agente y con qué parámetros. Conviene revisar los tokens que contiene: si tienen demasiados permisos, son un riesgo.

Aparece en: [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### MD5

También: SHA-1, SHA-256, SHA256

MD5 y SHA-256 son funciones de hash rápidas por diseño. Sirven para verificar integridad, pero no para contraseñas: con GPU se prueban miles de millones por segundo.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### MDX

También: .mdx

Formato que mezcla Markdown con componentes JSX. En Storybook se usa para escribir páginas de documentación con ejemplos vivos de los componentes.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

### Media queries

También: @media

Reglas CSS que aplican estilos según características de la ventana o el dispositivo (ancho, modo oscuro). Siguen sirviendo para el layout global de la página.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### Mediator

También: mediador, MediatR

Patrón en el que los objetos se comunican a través de un intermediario en vez de directamente. MediatR es una librería .NET que envía cada comando o consulta a su manejador.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Mejora progresiva

También: progressive enhancement

Construir primero una versión que funciona con HTML básico y añadir CSS y JavaScript como capas que mejoran la experiencia sin ser imprescindibles.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### Memcached

Caché clave-valor en memoria, simple y rápida, sin estructuras de datos avanzadas ni persistencia.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

### Memoización

También: memoization, memoizar, useMemo, useCallback, memo

Técnica que guarda el resultado de una función para unos argumentos y lo reutiliza si vuelven a pedírtelo, en lugar de recalcularlo. Convierte recursiones exponenciales como Fibonacci ingenuo en lineales.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*memoria* → [RAM](R.md#ram)

*memoria de trabajo* → [Carga cognitiva](C.md#carga-cognitiva)

*memoria principal* → [RAM](R.md#ram)

### Memoria virtual

También: virtual memory

Mecanismo por el que cada proceso ve su propio espacio de direcciones, que el sistema operativo y la MMU traducen a memoria física por páginas. Aísla procesos y permite mover páginas a disco.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*memory leak* → [Fuga de memoria](F.md#fuga-de-memoria)

### Mensaje de commit

También: commit message, mensajes de commit

Texto que explica qué hace un commit y por qué. Los buenos mensajes, con enlaces a issues, son la memoria del proyecto; "fix" y "wip" no dicen nada.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md)

*mensaje de sistema* → [Prompt de sistema](P.md#prompt-de-sistema)

### Mensaje envenenado

También: poison message

Mensaje que provoca un fallo cada vez que se procesa; si no se aparta (a una DLQ), bloquea la cola en reintentos infinitos.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Mentoring

También: mentorizar, mentoría, mentor

Ayudar a otros ingenieros a crecer: trabajar con ellos, revisar su código explicando el porqué, darles retos con red de seguridad y feedback concreto. Es parte explícita del nivel senior.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md), [10 · El mercado laboral de 2026 con IA](../10-carrera-y-entrevistas/09-mercado-laboral-2026.md)

*mercado secundario* → [Venta secundaria](V.md#venta-secundaria)

### Merge

También: merges, fusionar, git merge, commit de merge, fusión, hacer merge

Integrar los cambios de una rama en otra, normalmente al aprobar un PR. La CI y la revisión deben pasar antes del merge.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

*merge automático* → [Auto-merge](A.md#auto-merge)

*merge conflict* → [Conflicto](C.md#conflicto)

*Merge Join* → [Nested Loop](N.md#nested-loop)

### Merge queue

También: cola de merge

Cola que prueba cada PR combinado con el estado real de main (y con los PRs que van delante) antes de integrarlo, para que main nunca quede roto por dos cambios que por separado pasaban.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*merge request* → [PR](P.md#pr)

### Merge sort

También: ordenación por mezcla, mergesort

Algoritmo de ordenación que divide la lista en mitades, ordena cada una y las mezcla. Es estable y siempre O(n log n), pero usa memoria extra.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### merge_group

Evento de GitHub Actions que se dispara cuando un PR entra en la merge queue, para probarlo contra el estado real de main antes de integrarlo.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*Merkle tree* → [Árbol de Merkle](A.md#árbol-de-merkle)

### Mermaid

Lenguaje de texto para diagramas (flujo, secuencia, C4…) que GitHub, GitLab y muchas wikis renderizan directamente en Markdown.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*mesa de apuestas* → [Betting table](B.md#betting-table)

*Message Batches API* → [Batch API](B.md#batch-api)

*message broker* → [Broker](B.md#broker)

### Message Chains

También: cadena de mensajes, train wreck

Code smell: cadenas de llamadas como `a.getB().getC().getD().value`, que atan el código a toda la estructura interna de otros objetos.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*message queue* → [Cola de mensajes](C.md#cola-de-mensajes)

*message relay* → [Relay](R.md#relay)

### MessagePack

También: CBOR

Formatos binarios de serialización con una estructura parecida a JSON, pero más compactos y rápidos de procesar.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### Meta-framework

También: metaframework

Framework construido sobre una librería de UI que añade routing, renderizado en servidor, carga de datos y build: Next.js sobre React, Nuxt sobre Vue, SvelteKit sobre Svelte.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### Metadata

También: metadatos

Datos sobre los datos: nombre, tamaño, propietario o lista de bloques de un fichero. Van en la base de datos, mientras los bytes van a object storage.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Metaestabilidad

También: metastability, fallo metaestable

Estado en el que un sistema sigue caído aunque la causa original haya desaparecido, porque la propia carga extra (reintentos, reconexiones) lo mantiene saturado.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Metavariable

También: metavariables, $X, $$$X

Comodín en un patrón de búsqueda estructural: en ast-grep `$X` captura un nodo y `$$$X` cero o más nodos.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Método hipotético-deductivo

También: hipótesis

Forma de depurar que parte de los datos para formular una hipótesis que explique todos los síntomas, deduce una predicción comprobable y la verifica antes de dar nada por cierto.

Aparece en: [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### Método HTTP

También: verbo HTTP, GET, POST, PUT, PATCH, DELETE, HEAD, OPTIONS

La acción de una petición: `GET` lee, `POST` crea o ejecuta, `PUT` reemplaza, `PATCH` modifica en parte, `DELETE` borra. `HEAD` y `OPTIONS` piden solo metadatos.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Método RED

*Rate, Errors, Duration* · También: RED

Método de Tom Wilkie para medir servicios: tasa de peticiones por segundo, peticiones fallidas y distribución de la duración (latencia). Dice si los usuarios sufren.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Método seguro

También: safe method

Método HTTP que no cambia el estado del servidor: `GET`, `HEAD`, `OPTIONS`. Cachés y navegadores asumen que puedes llamarlo sin efectos, por eso un `GET /logout` es un bug.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

*método STAR* → [STAR](S.md#star)

### Método USE

*Utilization, Saturation, Errors* · También: USE

Método de Brendan Gregg para medir recursos (CPU, memoria, disco, pools): cuánto tiempo están ocupados, cuánto trabajo espera en cola y cuántos errores dan. Señala el cuello de botella.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Métodos HTTP

También: GET, POST, PUT, DELETE

Verbos que indican la acción de una petición HTTP: GET lee, POST crea, PUT reemplaza, DELETE borra. GET, PUT y DELETE son idempotentes por definición; POST no.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### METR

Organización de investigación que mide qué pueden hacer los modelos de IA. Conocida por su estudio de 2025 sobre productividad de desarrolladores con IA y por medir el horizonte temporal de tareas de los agentes.

Aparece en: [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md)

### Métricas

También: metrics, métrica

Valores numéricos agregados en el tiempo: peticiones por segundo, latencia p99, uso de memoria. Son baratas de guardar y la base de alertas y dashboards; dicen que algo va mal.

Aparece en: [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*métricas DORA* → [DORA](D.md#dora)

### MFA

*Multi-Factor Authentication* · También: 2FA, autenticación multifactor, doble factor

Autenticación que exige dos o más pruebas distintas (contraseña más un código o una llave física). Frena la mayoría de robos de cuentas por contraseña filtrada.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Micro-frontends

También: micro-frontend

Dividir el frontend en partes de equipos distintos que se desarrollan y despliegan por separado y se componen en una sola interfaz. Resuelve un problema organizativo con coste en consistencia y tamaño.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Microbenchmark

También: microbenchmarks, macrobenchmark

Benchmark de una función aislada (frente al macrobenchmark, que mide el sistema completo). Engaña con facilidad por el JIT, las cachés o la eliminación de código muerto.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Microcopy

También: UX writing, textos de interfaz

Textos cortos de la interfaz: etiquetas de botones, mensajes de error, placeholders, confirmaciones. El UX writing es la disciplina de escribirlos claros y consistentes según la guía de contenido.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

*microkernel* → [Arquitectura de plugins](A.md#arquitectura-de-plugins)

*microservice premium* → [Prima de microservicios](P.md#prima-de-microservicios)

### Microservicios

También: microservices, microservice

Arquitectura en la que el sistema se divide en servicios pequeños que se despliegan por separado y se comunican por red. Dan independencia a los equipos a cambio de latencia, fallos parciales y complejidad operativa.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Microservicios prematuros

Adoptar microservicios antes de tener los problemas que resuelven: equipo pequeño, producto sin encaje o dominio sin límites claros.

Aparece en: [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Microsoft Orleans

También: Orleans, Grain, actores virtuales

Framework .NET de actores virtuales (grains): el runtime los activa en algún nodo del clúster cuando reciben un mensaje y los desactiva si están inactivos.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · System design](../06-system-design/README.md)

*Microsoft Threat Modeling Tool* → [Threat Dragon](T.md#threat-dragon)

### Microtarea

También: microtask, cola de microtareas, queueMicrotask

En JavaScript, tarea de alta prioridad (como el callback de una promesa) que se ejecuta justo al terminar el código actual, antes de pasar a la siguiente tarea como un setTimeout.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

### Mid

También: mid-level, nivel medio

Nivel intermedio de ingeniería: entrega con calidad funcionalidades o componentes definidos, pregunta cuando se atasca y necesita revisión en los diseños.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · El mercado laboral de 2026 con IA](../10-carrera-y-entrevistas/09-mercado-laboral-2026.md)

### Middle Man

También: intermediario

Code smell: una clase que solo delega en otra sin aportar nada.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Middleware

También: middlewares

Función que se ejecuta en cadena antes (o después) del manejador de una ruta: parsear el cuerpo, autenticar, registrar logs, aplicar CORS. Su orden de registro importa.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

*middleware.ts* → [proxy.ts](P.md#proxyts)

### Migración

También: migraciones, migration, migrations, migración de base de datos, migrations/, migrar, migración de datos, schema migration

Pasar datos, código o usuarios de un sistema a otro (p. ej. de una base de datos a otra) sin romper lo que funciona. Es un proyecto típico de historias senior y de diseños de nivel staff.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*migración de datos* → [Backfill](B.md#backfill)

*min-heap* → [Heap](H.md#heap)

### Minificar

También: minificado, minificación

Reducir el tamaño del código eliminando espacios y acortando nombres. El resultado es ilegible sin source maps.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Minimalista (framework)

También: micro-framework, minimalista

Framework que solo da lo básico (rutas y middlewares) y deja que elijas el resto: Express, Hono, Flask, `net/http` de Go.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### Minimización de datos

También: minimización

Principio del RGPD: recoger y guardar solo los datos personales imprescindibles para la finalidad declarada.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### Mínimo privilegio

También: least privilege, permisos mínimos, principio de mínimo privilegio

Principio por el que cada identidad (persona, servicio, pipeline, agente de IA) recibe solo los permisos imprescindibles, sobre los recursos concretos y durante el tiempo necesario. Limita el daño si algo se compromete.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### MinIO

Object storage de código abierto compatible con la API de S3, que puedes alojar tú mismo.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*minor* → [Versionado semántico](V.md#versionado-semántico)

### Mishandling of Exceptional Conditions

También: A10, manejo de condiciones excepcionales

Categoría A10, nueva en el OWASP Top 10:2025: errores mal gestionados, sistemas que fallan abiertos o que quedan en estados inconsistentes. El código generado por IA flojea aquí.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Misinformation

También: desinformación, LLM07

Riesgo de que el modelo genere información falsa pero convincente y que usuarios o sistemas la acepten sin verificar.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

*miss* → [Cache hit](C.md#cache-hit)

### MIT

También: licencia MIT

Licencia open source muy permisiva: permite usar, modificar y vender el código siempre que se mantenga el aviso de copyright.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### Mitigar

También: mitigación, mitigar antes que entender, mitigate

Reducir o detener el impacto de un problema en los usuarios (rollback, apagar un flag, desviar tráfico) antes de entender su causa. La causa raíz se investiga después, con calma.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Mixin

También: mixins

Bloque de estilos reutilizable (típico de Sass) que se inserta en varias reglas. Se usa para aplicar de una vez todas las propiedades de un token de tipografía.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

### ML-KEM

*Module-Lattice-Based Key-Encapsulation Mechanism* · También: FIPS 203, Kyber

Algoritmo post-cuántico de intercambio de claves estandarizado por el NIST en 2024 (FIPS 203). Navegadores y CDNs ya lo usan en modo híbrido en TLS.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

### mmap

Syscall que reserva memoria o mapea un fichero en el espacio de memoria del proceso, para leerlo como si fuera un array.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### MMU

*Memory Management Unit*

Pieza del hardware que traduce las direcciones virtuales que usa un proceso a direcciones físicas de la RAM.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Mob programming

También: ensemble programming, software teaming, mob

Todo el equipo trabaja en lo mismo, al mismo tiempo, con un solo teclado que rota cada pocos minutos. Lo popularizó Woody Zuill.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Mock

También: mocks, mockear, mockeado, doble de prueba, sobremockear, @patch

Doble de test que verifica que se le llamó de cierta forma (qué método, con qué argumentos). Útil en fronteras como red o terceros; abusar de ellos da tests frágiles que comprueban la implementación.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*mock interview* → [Simulacro](S.md#simulacro)

*mockear de más* → [Sobremockear](S.md#sobremockear)

*mockist* → [Escuela de Londres](E.md#escuela-de-londres)

*modal* → [`<dialog>`](D.md#dialog)

*model routing* → [Enrutado de modelos](E.md#enrutado-de-modelos)

### Model-Driven Development

También: MDD, desarrollo dirigido por modelos

Enfoque de los 2000 que generaba código a partir de modelos (diagramas UML, por ejemplo). Fracasó en aplicaciones de negocio por rígido; se usa como aviso para spec-as-source.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

*modelado de amenazas* → [Threat modeling](T.md#threat-modeling)

### Modelado de datos

También: data modeling

Decidir qué entidades guarda un sistema, sus campos y cómo se relacionan, por ejemplo en tablas de una base de datos.

Aparece en: [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

### Modelo anémico

También: anemic domain model, entidades anémicas

Antipatrón en el que las entidades son solo bolsas de datos con getters y setters y toda la lógica vive en servicios. Las reglas acaban repartidas y sin proteger.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

*modelo C4* → [C4](C.md#c4)

### Modelo centralizado, federado e híbrido

También: centralizado, federado, híbrido

Formas de organizar el equipo de un design system. Centralizado: un equipo dedicado lo hace todo (consistente pero cuello de botella). Federado: contribuyen varios equipos de producto. Híbrido: un núcleo pequeño cura las contribuciones de los demás.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

### Modelo de actores

También: actor model, actores, actor

Modelo de concurrencia en el que cada actor encapsula su estado y procesa los mensajes que recibe de uno en uno, sin compartir memoria ni usar locks.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Modelo de amenazas

También: threat modeling, modelado de amenazas

Análisis sistemático de quién podría atacar un sistema, por dónde y con qué impacto, para decidir qué defensas poner.

Aparece en: [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

### Modelo de consistencia

También: consistency model, modelos de consistencia

Contrato sobre qué valor puede devolver una lectura en un sistema con varias copias: desde fuerte (siempre el último) hasta eventual (puede ser viejo un tiempo).

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · System design](../06-system-design/README.md)

### Modelo de datos

También: data model, esquema

Decisión de qué tabla o colección guarda cada entidad, cuál es su clave primaria y por qué campos se consulta. Debe diseñarse según cómo se leen los datos, no solo según cómo "son".

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Modelo de dominio anémico

También: anemic domain model, dominio anémico, modelo anémico

Objetos de dominio que solo tienen datos (getters y setters) mientras toda la lógica vive en servicios. Fowler lo considera anti-patrón; en CRUDs o estilo funcional puede ser válido.

Aparece en: [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Modelo de frontera

También: modelos de frontera, frontier model

Los modelos de IA más avanzados disponibles en cada momento, de laboratorios como Anthropic, OpenAI o Google.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### Modelo de IA

También: modelo, LLM, modelo de lenguaje

Programa entrenado con enormes cantidades de datos que genera texto o código a partir de una petición. Los asistentes y agentes de IA funcionan sobre uno.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md)

*modelo de lectura* → [Read model](R.md#read-model)

*modelo de lenguaje* → [LLM](L.md#llm)

### Modelo de madurez de Richardson

También: Richardson Maturity Model

Escala que mide cuánto se acerca una API a REST: nivel 0, un endpoint para todo; 1, recursos; 2, métodos y códigos HTTP correctos; 3, hipermedia.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### Modelo de responsabilidad compartida

También: shared responsibility model

Reparto de la seguridad en la nube: el proveedor protege la infraestructura física y sus servicios; tú, tu configuración, tus datos y tus permisos.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### Modelo fundacional

También: foundation model

Modelo grande entrenado con datos muy generales que sirve de base para muchas aplicaciones distintas, como los LLM actuales.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Modelos abiertos

También: open-weight, modelos de pesos abiertos

Modelos de IA cuyos pesos se publican para que cualquiera los descargue y ejecute, frente a los comerciales que solo se usan por API.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### Modes (Figma)

También: modos, modes

En Figma, valores alternativos de una colección de variables (por ejemplo claro y oscuro). Es el equivalente en diseño a los temas de los tokens.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*modifiers* → [Resolver (módulo DTCG)](R.md#resolver-módulo-dtcg)

*modo ambient* → [Istio](I.md#istio)

*modo de aprendizaje* → [Output styles](O.md#output-styles)

### Modo ECB

*Electronic Codebook* · También: ECB

Modo de uso de AES que cifra cada bloque por separado con la misma clave, de modo que bloques iguales dan resultados iguales y se ven patrones. No debe usarse.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

*modo estricto* → [strict](S.md#strict)

*modo explicativo* → [Output styles](O.md#output-styles)

### Modo JSON

También: JSON mode

Opción de algunos proveedores que garantiza que el modelo devuelve JSON válido, pero no que cumpla tu esquema.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Modo kernel

También: kernel mode, espacio de usuario, user space, modo usuario

Modo privilegiado del procesador en el que ejecuta el kernel, con acceso total al hardware. Los programas normales corren en espacio de usuario y cruzan a modo kernel mediante syscalls.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Redes](../02-fundamentos/06-redes.md)

### Modo oscuro

También: dark mode, tema oscuro

Tema con fondos oscuros y texto claro. Con tokens se implementa reasignando los semánticos a otros primitivos; no basta con invertir colores, hay que revisar el contraste.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Modo plan

También: plan mode

Modo de algunas herramientas de IA en el que el agente puede leer e investigar pero no editar hasta que apruebas su plan.

Aparece en: [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md)

*modo solo reporte* → [Content-Security-Policy-Report-Only](C.md#content-security-policy-report-only)

### Module Federation

Función de webpack (y otros bundlers) que permite a una aplicación cargar en ejecución código expuesto por otra desplegada aparte. Base habitual de micro-frontends.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

*.module.css* → [CSS Modules](C.md#css-modules)

### Módulo de Terraform

También: modules, módulo

Conjunto reutilizable de ficheros de Terraform que agrupa recursos relacionados (una red completa, un clúster) y se invoca con parámetros.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*módulo nativo* → [Extensión nativa](E.md#extensión-nativa)

### Módulo profundo

También: deep module, módulos profundos, módulo superficial

Idea de John Ousterhout: un buen módulo esconde mucha funcionalidad detrás de una interfaz pequeña. Uno superficial tiene una interfaz casi tan compleja como lo que hace.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### Mojibake

Texto corrupto que aparece cuando se escribe con una codificación y se lee con otra, como "JosÃ©" en lugar de "José".

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

*moléculas* → [Atomic design](A.md#atomic-design)

### MongoDB

También: Mongo

Base de datos NoSQL que guarda documentos tipo JSON con esquema flexible. Cómoda para datos variables, aunque las operaciones que tocan varios documentos a la vez exigen más cuidado.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md)

### Monitorización

También: monitoring, monitorizar

Vigilar un sistema con preguntas conocidas de antemano (¿está caído?, ¿la CPU está alta?) mediante métricas, dashboards y alertas. Es una parte de la observabilidad.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### Monolito

También: monolith, monolítico

Aplicación que se despliega como una sola unidad. Para un equipo pequeño suele ser más rápido de desarrollar y operar que varios servicios, y se puede dividir después.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md)

### Monolito distribuido

También: distributed monolith

Servicios que se despliegan por separado pero no se pueden cambiar ni desplegar de forma independiente: comparten base de datos, se llaman en cadena y exigen coordinación. Costes de microservicios y problemas de monolito.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Monolito modular

También: monolito, modular monolith

Aplicación que se despliega como una sola pieza pero está dividida internamente en módulos con fronteras claras y APIs internas. Da muchas ventajas de los microservicios sin su coste operativo.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

### Monorepo

También: monorepos

Un único repositorio que contiene varios proyectos o paquetes relacionados. En un monorepo puede haber un AGENTS.md por subcarpeta y manda el más cercano al archivo editado.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*monotonic id* → [Id monotónico](I.md#id-monotónico)

### Monotonic reads

También: lecturas monótonas

Garantía de que un usuario no ve datos "retroceder en el tiempo" entre dos lecturas, como ocurriría si la segunda va a una réplica más atrasada.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*montículo* → [Heap](H.md#heap)

### Motor de políticas

También: OpenFGA, Cerbos, Oso, OPA, Open Policy Agent

Servicio o librería que centraliza las reglas de autorización para que se puedan testear y auditar, en vez de repartirlas en `if` por el código. Ejemplos: OpenFGA, Cerbos, Oso, OPA.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Motor de reglas

También: rules engine

Componente que ejecuta reglas de negocio definidas como datos (tablas, configuración) en lugar de escritas en el código.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*motor de workflows* → [Workflow duradero](W.md#workflow-duradero)

### Move Function

También: mover función

Refactoring: llevar una función al módulo o clase cuyos datos usa más.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*moved* → [Bloque moved](B.md#bloque-moved)

### Movimiento lateral

También: lateral movement

Técnica de un atacante que, tras comprometer un sistema, usa sus permisos o credenciales para saltar a otros.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*MPL* → [Licencia MPL](L.md#licencia-mpl)

*MR* → [PR](P.md#pr)

### ms (vercel/ms)

También: vercel/ms

Librería diminuta de TypeScript que convierte textos como "2 days" a milisegundos y viceversa; ideal para una primera lectura completa.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### mTLS

*mutual TLS*

TLS en el que cliente y servidor se autentican mutuamente con certificados. Asegura que solo servicios de confianza se hablan.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*MTTR* → [Tiempo de recuperación](T.md#tiempo-de-recuperación)

*muda* → [Desperdicio](D.md#desperdicio)

*muestreo* → [Profiler de muestreo](P.md#profiler-de-muestreo)

*multi-AZ* → [Zona de disponibilidad](Z.md#zona-de-disponibilidad)

### Multi-líder

También: multi-leader, multi-master

Modelo de replicación en el que varios nodos aceptan escrituras y se sincronizan entre sí. Da escrituras locales en cada región a cambio de tener que resolver conflictos.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · System design](../06-system-design/README.md)

### Multi-región

Desplegar el sistema en varias regiones geográficas para sobrevivir a la caída de una entera o acercarse a los usuarios. Obliga a decidir qué pasa con las escrituras entre regiones.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Multi-stage build

También: multi-stage, build multietapa

Dockerfile con varias etapas FROM: una con compiladores y herramientas para construir, y otra final mínima que solo copia el resultado. La imagen final es más pequeña y con menos vulnerabilidades.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Multi-tenancy

También: multi-tenant, tenant_id, multitenencia, multiinquilino

Diseño en el que una misma aplicación sirve a varios clientes (tenants) separando sus datos, normalmente con una columna como `tenant_id` u `organization_id` en cada tabla.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*multi-tenant* → [Tenant](T.md#tenant)

*multihilo* → [Hilo](H.md#hilo)

### Multimarca

También: multi-brand

Usar el mismo design system para varias marcas: cada una tiene su paleta de primitivos y su mapeo semántico, y los componentes no cambian.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Multipart upload

También: subida multiparte

Subida de un fichero grande en partes independientes que se pueden enviar en paralelo y reintentar por separado; al final el servicio las une. Permite subidas reanudables.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Multiplexación

También: multiplexar, multiplexa, multiplexing

Enviar varias peticiones y respuestas intercaladas por una misma conexión, sin esperar a que termine cada una. Es la mejora principal de HTTP/2.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · HTTP](../03-backend/02-http.md)

### Multiplicar a otros

También: force multiplier, multiplicador, subir el nivel del equipo

Hacer que el equipo rinda más gracias a ti, no solo producir tú más: mentoring, revisiones que enseñan, documentación, mejores herramientas y procesos.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### Mutable Data

También: Global Data, datos globales, datos mutables

Code smells: estado compartido que cualquier parte del código puede cambiar, lo que hace difícil saber quién lo modificó y cuándo.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*mutable default argument* → [Argumento por defecto mutable](A.md#argumento-por-defecto-mutable)

### Mutación

También: mutation, mutar

Operación que cambia datos (crear, editar, borrar). En estado de servidor va seguida de invalidar la caché; en React, mutar props o estado directamente rompe sus reglas.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### Mutante

También: mutant, mutantes

Copia del código con un pequeño cambio introducido por el mutation testing. Si ningún test falla con él, el mutante 'sobrevive' y señala un comportamiento que la suite no vigila.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Mutation testing

También: tests de mutación, pruebas de mutación

Técnica que introduce pequeños cambios en el código (cambiar > por >=, borrar una línea) y comprueba si algún test falla. Responde a la pregunta clave: ¿mis tests detectarían un bug aquí?

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*mutex* → [Lock](L.md#lock)

### mutmut

Herramienta de mutation testing para Python.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### MVC

*Model-View-Controller* · También: Modelo-Vista-Controlador

Versión de las capas para aplicaciones con interfaz: el controlador recibe la petición, el modelo tiene datos y reglas y la vista presenta. Es el estilo por defecto de Rails, Django o Laravel.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### MVCC

*Multi-Version Concurrency Control*

Técnica con la que Postgres guarda varias versiones de cada fila para que las lecturas no bloqueen a las escrituras ni al revés.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### MVP

*Minimum Viable Product* · También: producto mínimo viable

Primera versión de un producto con lo mínimo imprescindible para lanzarlo y aprender de los usuarios reales.

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md)

*MX* → [Registro DNS](R.md#registro-dns)

### mypy

También: Pyright

Comprobadores de tipos estáticos para Python: leen las anotaciones de tipo y avisan de errores sin ejecutar el código.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

### MySQL

También: InnoDB, SQLite

Base de datos relacional de código abierto muy extendida en web. InnoDB es su motor de almacenamiento por defecto, con transacciones e índices B-tree.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
