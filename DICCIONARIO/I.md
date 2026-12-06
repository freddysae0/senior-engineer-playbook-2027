# Diccionario · I

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*I/O* → [E/S](E.md#es)

*I/O-bound* → [Limitado por CPU o por E/S](L.md#limitado-por-cpu-o-por-es)

### i18n

*internationalization* · También: internacionalización

Preparar una aplicación para varios idiomas y regiones: textos en archivos de traducción con claves (`actions.save`), formatos de fecha y número, dirección del texto. El número 18 son las letras entre la i y la n.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### IA generativa

También: generative AI, GenAI

IA que crea contenido nuevo (texto, código, imágenes) en lugar de solo clasificar o predecir. ChatGPT o Claude son ejemplos.

Aparece en: [10 · El mercado laboral de 2026 con IA](../10-carrera-y-entrevistas/09-mercado-laboral-2026.md)

### IAM

*Identity and Access Management*

Sistema de identidades y permisos de una nube: define quién (persona, servicio, pipeline) puede hacer qué sobre qué recursos. Las políticas con "Action": "*" son una señal de alarma.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### IANA Time Zone Database

También: tz database, tzdata, zona IANA

Base de datos oficial con las reglas históricas y actuales de todas las zonas horarias (Europe/Madrid, America/Bogota). La usan todos los sistemas y se actualiza varias veces al año.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### IBAN

*International Bank Account Number*

Número internacional de cuenta bancaria. Es un ejemplo de dato que hay que cifrar (no hashear) porque necesitas leerlo después.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

### IC

*Individual contributor* · También: contribuidor individual

Ingeniero que crece en la carrera técnica sin gestionar personas (Senior, Staff, Principal). Es el camino paralelo al de manager. También es el prefijo de los niveles en algunas empresas (IC4, IC5).

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*IC3* → [Nivel](N.md#nivel)

*IC4* → [Nivel](N.md#nivel)

*IC5* → [Nivel](N.md#nivel)

*ice cream cone* → [Cono de helado](C.md#cono-de-helado)

*ID de 64 bits* → [Snowflake ID](S.md#snowflake-id)

*ID de correlación* → [Trace ID](T.md#trace-id)

*id de petición* → [Request ID](R.md#request-id)

### Id monotónico

También: monotonic id, secuencia

Identificador que siempre crece dentro de un ámbito (por ejemplo, por conversación), de modo que sirve para ordenar sin depender de relojes.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*id opaco* → [Token opaco](T.md#token-opaco)

*[id]* → [Segmento dinámico](S.md#segmento-dinámico)

### id_token

También: ID token

JWT que entrega OIDC con la identidad del usuario. Hay que verificar su firma, emisor (`iss`) y audiencia (`aud`).

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### IDE

*Integrated Development Environment* · También: IDEs, entorno de desarrollo, editor

Programa para escribir código que integra editor, depurador, terminal y otras herramientas, como VS Code o los de JetBrains. Muchos agentes de IA funcionan dentro de un IDE.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

*ideal days* → [Días ideales](D.md#días-ideales)

### Idempotencia

También: idempotency, idempotente, no idempotente, idempotentes, clave de idempotencia, idempotency key

Propiedad de una operación que deja el mismo resultado aunque se ejecute varias veces. Es lo que permite reintentar una petición, un job o un webhook sin cobrar ni enviar dos veces.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*idempotency key* → [Clave de idempotencia](C.md#clave-de-idempotencia)

*idempotency keys* → [Clave de idempotencia](C.md#clave-de-idempotencia)

*Idempotency-Key* → [Clave de idempotencia](C.md#clave-de-idempotencia)

*idempotent producer* → [Productor idempotente](P.md#productor-idempotente)

### Identidad de carga de trabajo

También: workload identity, identidades de carga de trabajo

Identidad propia de un servicio o pipeline que la nube reconoce para emitirle credenciales temporales, sin guardar claves de larga vida.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Identificador de correlación

También: correlation ID, request ID

Id único que acompaña a una petición por todos los servicios y logs, para poder juntar todo lo que pasó con ella.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

*identificador de petición* → [Request ID](R.md#request-id)

*identificador de traza* → [Trace ID](T.md#trace-id)

### Identity and Privilege Abuse

También: abuso de identidad y privilegios, ASI03

Riesgo agéntico en el que se aprovechan las credenciales o permisos del agente para hacer cosas que el usuario no podría o no quería hacer.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

*identity provider* → [Proveedor de identidad](P.md#proveedor-de-identidad)

### idFromName

Método de Cloudflare Durable Objects que obtiene siempre el mismo id de objeto a partir de un nombre (por ejemplo, el id de una sala), garantizando que todas las peticiones van al mismo objeto.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Idiomático

También: código idiomático, idioms

Escrito como lo haría la comunidad de ese lenguaje, usando sus convenciones y construcciones propias en vez de traducir de otro.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### IDOR

*Insecure Direct Object Reference*

Otro nombre de BOLA: acceder a datos ajenos cambiando el id de la URL porque el servidor no comprueba la propiedad del recurso.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*IdP* → [Proveedor de identidad](P.md#proveedor-de-identidad)

*Idris* → [Tipos dependientes](T.md#tipos-dependientes)

### IEEE 754

Estándar que define cómo se guardan y operan los números de coma flotante (float y double) en casi todos los lenguajes y procesadores.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### IETF

*Internet Engineering Task Force*

Organismo que crea los estándares de Internet (HTTP, TLS, OAuth) y los publica como RFC. Antes de ser RFC, una propuesta es un 'borrador' (draft).

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*If-Match* → [ETag](E.md#etag)

*If-Modified-Since* → [Last-Modified](L.md#last-modified)

*If-None-Match* → [ETag](E.md#etag)

*--ignore-revs-file* → [.git-blame-ignore-revs](G.md#git-blame-ignore-revs)

*ignore-scripts* → [Scripts de instalación](S.md#scripts-de-instalación)

### Igualdad de valor y de referencia

También: ===, ==, equals, is

Comparar valores (¿tienen el mismo contenido?) frente a comparar referencias (¿son el mismo objeto en memoria?). `===` en JS y `==` en Java comparan referencias en objetos; `.equals()` o `==` en Python comparan valor.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Igualdad por valor

También: value equality

Criterio por el que dos objetos se consideran iguales si tienen los mismos valores, aunque sean instancias distintas en memoria. Es lo propio de los value objects.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*-ilities* → [Atributos de calidad](A.md#atributos-de-calidad)

### Imagen base

También: base image, FROM

Imagen de partida sobre la que se construye la tuya, indicada con FROM en el Dockerfile (por ejemplo node:22-slim). Conviene que sea mínima y esté fijada por digest.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Imagen de contenedor

También: imagen, imagen base, image, imágenes

Plantilla de solo lectura de la que nace un contenedor: una pila de capas con el sistema de ficheros, la aplicación y sus dependencias, más la configuración de arranque.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### Imagen hero

También: hero

Imagen grande y destacada en la parte superior de una página. Suele ser el elemento LCP.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*imágenes responsivas* → [srcset](S.md#srcset)

*immutable* → [Cache-Control](C.md#cache-control)

*imperativo* → [Declarativo](D.md#declarativo)

*implementaciones* → [Go to implementation](G.md#go-to-implementation)

*implicit flow* → [Flujo implicit](F.md#flujo-implicit)

*@import "tailwindcss"* → [@config](C.md#config)

*import 'server-only'* → [server-only](S.md#server-only)

### import() dinámico

También: dynamic import, React.lazy

Cargar un módulo bajo demanda con `import('./x')`, que devuelve una promesa. `React.lazy` y `next/dynamic` lo usan para cargar componentes solo cuando se necesitan.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### import-linter

Herramienta de Python que define contratos sobre qué paquetes pueden importar a cuáles y los comprueba en CI.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*import/export* → [ESM](E.md#esm)

### Importación circular

También: imports circulares, dependencia circular

Cuando el módulo A importa B y B importa A (directa o indirectamente). Provoca errores de carga y es señal de capas mal separadas.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### !important

Marca CSS que fuerza a una declaración a ganar sobre otras sin importar la especificidad. Usarla a menudo indica peleas de estilos; las cascade layers lo evitan.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### Importar recursos

También: terraform import, import

Incorporar al estado y al código de Terraform un recurso que se creó fuera de la herramienta, para que pase a gestionarlo.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*imports de barril* → [Barrel import](B.md#barrel-import)

### Improper Output Handling

También: manejo inadecuado de la salida, LLM10

Riesgo de usar la salida del modelo sin validarla, insertándola en HTML, SQL o una shell. Reabre XSS, inyección SQL o ejecución remota de código.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

*in place* → [En el sitio](E.md#en-el-sitio)

*in-order* → [Recorrido in-order](R.md#recorrido-in-order)

*in-place* → [En el sitio](E.md#en-el-sitio)

### Inbox

También: tabla de mensajes procesados

Tabla en el consumidor donde se anotan los mensajes ya procesados para descartar duplicados. Pareja del outbox.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Inbox (patrón)

También: inbox, tabla inbox

Tabla donde el consumidor guarda los ids de los mensajes o eventos ya recibidos, para descartar duplicados.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

### Incident Commander

También: IC, comandante de incidente

Rol que coordina la respuesta a un incidente y toma las decisiones, sin ponerse a depurar. Delega en operaciones y comunicación.

Aparece en: [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

*incident.io* → [PagerDuty](P.md#pagerduty)

### Incidente

También: incident, incidentes

Fallo en producción que afecta a usuarios o al negocio y requiere una respuesta coordinada; después suele escribirse un post-mortem.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*include* → [Eager loading](E.md#eager-loading)

*incógnitas desconocidas* → [Unknown unknowns](U.md#unknown-unknowns)

*incorporación* → [Onboarding](O.md#onboarding)

### INCR

Comando de Redis que suma 1 a un contador de forma atómica. Con una caducidad es la base de un rate limiter simple.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### INCR / EXPIRE

También: INCR, EXPIRE

Comandos de Redis: `INCR` suma 1 a un contador de forma atómica y `EXPIRE` le pone caducidad. Juntos son la base de un rate limiter de ventana fija.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Incremento

También: increment

En Scrum, la versión del producto que cumple la Definition of Done al final del trabajo de un sprint y que podría entregarse.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*@@index* → [Prisma](P.md#prisma)

*index* → [Staging area](S.md#staging-area)

### Index Scan

También: Index Only Scan, Bitmap Heap Scan

Nodos de un plan de PostgreSQL que usan un índice: `Index Scan` busca en el índice y luego en la tabla, `Index Only Scan` responde solo con el índice y `Bitmap Heap Scan` reúne muchas coincidencias del índice antes de leer la tabla.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Índice

También: index, índices, índice de base de datos, CREATE INDEX

Estructura auxiliar (normalmente un B-tree) que una base de datos mantiene sobre una o varias columnas para encontrar filas sin recorrer la tabla entera. Acelera lecturas pero ralentiza cada escritura.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md)

### Índice (base de datos)

También: index, índices

Estructura auxiliar que permite encontrar filas por un campo sin recorrer toda la tabla. Acelera lecturas a cambio de ocupar espacio y encarecer escrituras.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Índice B-tree

También: B-tree, LIKE '%texto'

Tipo de índice por defecto en la mayoría de bases de datos, ordenado como un árbol. Sirve para igualdades, rangos y prefijos, pero no para `LIKE '%texto'` (comodín al principio).

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Índice compuesto

También: índice multicolumna, composite index

Índice sobre varias columnas, ordenado por la primera y luego por la siguiente. Por eso un índice (pais, ciudad) sirve para filtrar por pais, o por pais y ciudad, pero no solo por ciudad.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Índice de expresión

También: expression index

Índice sobre el resultado de una función, como `lower(email)`, para que las consultas que filtran por esa expresión lo puedan usar.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Índice funcional

También: functional index, expression index

Índice sobre el resultado de una expresión, como `lower(email)`, para que las consultas que filtran por esa expresión puedan usarlo.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Índice geoespacial

También: índice espacial, geospatial index

Estructura que permite buscar rápido elementos cercanos a un punto del mapa dividiendo el espacio en celdas (geohash, quadtree, H3).

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

*índice hash* → [GIN](G.md#gin)

### Índice invertido

También: inverted index

Estructura que guarda, para cada término, la lista de documentos que lo contienen. Es lo que permite a un buscador encontrar textos por palabras en milisegundos.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Índice parcial

También: partial index

Índice que solo incluye las filas que cumplen una condición, como `WHERE deleted_at IS NULL`.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Índice secundario global

También: global secondary index, GSI

Copia de los datos particionada por un campo distinto de la clave principal, para poder buscar por él. Cuesta una escritura extra y suele ser eventualmente consistente.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*índice único* → [UNIQUE](U.md#unique)

*índice vectorial* → [Base de datos vectorial](B.md#base-de-datos-vectorial)

### inert

Atributo HTML que hace que una parte de la página no reciba foco, clics ni sea leída por el lector de pantalla. Se pone al contenido de fondo mientras hay un modal abierto.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### Inferencia

También: inference

Ejecutar un modelo ya entrenado para obtener una respuesta. Es la parte que pagas en cada llamada.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [06 · System design](../06-system-design/README.md)

### Inferencia de tipos

También: type inference, inferencia

Capacidad del compilador para deducir el tipo de algo sin que lo escribas: const x = 5 es number.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Inflación de instrucciones

También: instruction bloat

Crecimiento descontrolado de las instrucciones y el contexto de un agente (constitución, reglas) hasta que empeoran su rendimiento en lugar de mejorarlo.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

*influencia sin autoridad* → [Liderar sin autoridad](L.md#liderar-sin-autoridad)

*influir sin autoridad* → [Liderar sin autoridad](L.md#liderar-sin-autoridad)

### InfluxDB

Base de datos de series temporales open source.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*info* → [Nivel de log](N.md#nivel-de-log)

*Information disclosure* → [STRIDE](S.md#stride)

*informe DORA* → [DORA](D.md#dora)

### Infraestructura como código

*Infrastructure as Code* · También: IaC

Describir servidores, redes, bases de datos y permisos en ficheros versionados, y que una herramienta los cree y modifique. Así la infraestructura se revisa en PRs y se puede reproducir.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*ingeniería agéntica* → [Vibe engineering](V.md#vibe-engineering)

*ingeniería de contexto* → [Context engineering](C.md#context-engineering)

*ingeniería de fiabilidad* → [SRE](S.md#sre)

*ingeniería de IA* → [AI engineering](A.md#ai-engineering)

*ingeniería de prompts* → [Prompt engineering](P.md#prompt-engineering)

*ingeniero de IA* → [AI engineering](A.md#ai-engineering)

*ingeniero senior* → [Senior](S.md#senior)

*ingeniero staff* → [Staff engineer](S.md#staff-engineer)

### Ingress

Recurso de Kubernetes que enruta tráfico HTTP externo hacia Services según el dominio o la ruta. Está siendo sustituido por Gateway API.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### ingress-nginx

También: Ingress NGINX

Controlador comunitario de Ingress basado en NGINX, durante años el más usado en Kubernetes. Quedó retirado en marzo de 2026 y ya no recibe parches de seguridad.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*inheritance* → [Herencia](H.md#herencia)

### Inicialización perezosa

También: lazy initialization, activación perezosa

Crear un recurso solo cuando se necesita por primera vez, no al arrancar, para iniciar antes.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*Iniciar sesión con Google* → [OIDC](O.md#oidc)

### Inline Function

También: Inline Class, Collapse Hierarchy

Refactorings para deshacer abstracciones de más: *Inline Function* sustituye una función por su cuerpo, *Inline Class* funde una clase en otra y *Collapse Hierarchy* une una clase hija con su padre.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*inmersión* → [Deep dive](D.md#deep-dive)

### Inmutable

También: immutability, immutable

Que no se puede modificar después de crearse: para "cambiarlo" creas un objeto nuevo. Hace que compartirlo sea seguro, porque nadie puede alterarlo a tus espaldas.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*INNER JOIN* → [Join](J.md#join)

### innerHTML

También: v-html, {@html}

Formas de insertar HTML crudo en la página: `dangerouslySetInnerHTML` en React, `v-html` en Vue, `{@html}` en Svelte e `innerHTML` en el DOM. Son vías de XSS si el contenido no se sanea antes.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*InnoDB* → [MySQL](M.md#mysql)

### Inodo

También: inode, inodos, dentry

Estructura del sistema de ficheros de Unix que guarda los metadatos de un fichero (tamaño, permisos, dónde están sus bloques), pero no su nombre. El nombre vive en el directorio, que apunta al inodo.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*inorden* → [Recorrido in-order](R.md#recorrido-in-order)

### INP

*Interaction to Next Paint*

Latencia entre una interacción (clic, tecla, toque) y el siguiente pintado, considerando todas las de la visita. Bueno: 200 ms o menos. Lo empeoran los manejadores lentos y el exceso de JavaScript; sustituyó a FID en 2024.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

*input validation* → [Validación de entrada](V.md#validación-de-entrada)

*inquilino* → [Tenant](T.md#tenant)

*insecure deserialization* → [Deserialización insegura](D.md#deserialización-insegura)

### Insecure Design

También: diseño inseguro, A06

Categoría A06 del OWASP Top 10:2025: fallos de diseño que ninguna implementación perfecta arregla, como no limitar intentos en un flujo de recuperación de contraseña. Se detectan con threat modeling.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*InsecureSkipVerify* → [verify=False](V.md#verifyfalse)

*--inspect* → [node --inspect](N.md#node---inspect)

*install scripts* → [Scripts de instalación](S.md#scripts-de-instalación)

*instanceof* → [typeof](T.md#typeof)

### Instancia

También: instancias, réplica de la app

Cada copia en ejecución de tu aplicación. Con varias instancias detrás de un balanceador se reparte la carga.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*instantánea* → [Snapshot](S.md#snapshot)

*instante* → [Timestamp](T.md#timestamp)

*instrucción* → [Prompt](P.md#prompt)

*instrucciones de sistema* → [Prompt de sistema](P.md#prompt-de-sistema)

### Instrumentación

También: instrumentar, instrumentation, instrumentación automática

Código que hace que una aplicación emita telemetría (logs, métricas, trazas). La automática la añaden librerías que envuelven frameworks comunes sin que toques tu código.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*integer overflow* → [Desbordamiento de enteros](D.md#desbordamiento-de-enteros)

*integración continua* → [CI](C.md#ci)

*integration event* → [Evento de integración](E.md#evento-de-integración)

*integration test* → [Test de integración](T.md#test-de-integración)

*IntelliJ* → [JetBrains](J.md#jetbrains)

*interaction test* → [Prueba de interacción](P.md#prueba-de-interacción)

*interbloqueo* → [Deadlock](D.md#deadlock)

*intercambio de claves* → [Diffie-Hellman](D.md#diffie-hellman)

*intercambio de claves híbrido* → [X25519MLKEM768](X.md#x25519mlkem768)

### Interceptor

También: interceptors

Función que se ejecuta alrededor de cada petición o respuesta para modificarla o reaccionar: renovar el token tras un 401 en el cliente, o transformar respuestas en NestJS.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

*interface* → [type vs interface](T.md#type-vs-interface)

### Interface Segregation

*Interface Segregation Principle* · También: ISP, principio de segregación de interfaces

Principio de SOLID: mejor varias interfaces pequeñas y específicas que una gigante, para que ningún cliente dependa de métodos que no usa.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md)

### Interfaz

También: interface, implements

Contrato que define qué métodos o campos debe tener un tipo, sin decir cómo se implementan.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*interfaz de programación* → [API](A.md#api)

### Interfaz fluida

También: fluent interface

Estilo de API en el que los métodos se encadenan porque cada uno devuelve el propio objeto: db.select().from(users).where(...).

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

*interletrado* → [Tracking](T.md#tracking)

### Interlineado

También: line-height, lineHeight

Altura de cada línea de texto. En DTCG `lineHeight` es un número que multiplica el tamaño de fuente.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*intermediario* → [Middle Man](M.md#middle-man)

*internal developer platform* → [Plataforma interna](P.md#plataforma-interna)

*intérprete* → [Compilador](C.md#compilador)

*intérprete de comandos* → [Shell](S.md#shell)

*interruptor de emergencia* → [Kill switch](K.md#kill-switch)

*interruptor de funcionalidad* → [Feature flag](F.md#feature-flag)

*intersección* → [Tipo intersección](T.md#tipo-intersección)

*intersecciones* → [Tipo intersección](T.md#tipo-intersección)

### Intervalo de confianza

También: IC, confidence interval

Rango de valores en el que probablemente está el efecto real según los datos. Si incluye el cero, el estudio no puede asegurar que haya efecto.

Aparece en: [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md)

### interviewing.io

Plataforma de entrevistas de práctica anónimas con ingenieros de empresas grandes, que publica guías y estudios sobre cómo funcionan los procesos de selección.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### Intl

API nativa de JavaScript para formatear fechas, números y monedas según el idioma. Evita añadir librerías pesadas de fechas.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### Intl.Segmenter

API de JavaScript que divide un texto en grafemas, palabras o frases según las reglas del idioma. Sirve para contar los caracteres visibles de verdad.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### Introduce Parameter Object

Refactoring: agrupar parámetros que viajan juntos en un objeto propio (`street, city, zip` → `Address`).

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Introsort

Algoritmo de ordenación híbrido que empieza con quicksort y cambia a heapsort si la recursión se hace demasiado profunda, para evitar el peor caso O(n²). Lo usan muchas implementaciones de C++.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### Invalidación de caché

También: cache invalidation, invalidar, invalidación, invalidación por eventos

Borrar o actualizar un dato de la caché cuando cambia el original. "Por eventos" significa que se hace al recibir un aviso de que el dato cambió, en vez de esperar a que caduque.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [03 · Caché](../03-backend/09-cache.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Invariante

También: invariant, invariantes

Condición que siempre debe ser cierta en un sistema o estructura de datos, por ejemplo que el saldo nunca sea negativo o que una lista ordenada siga ordenada. Es buen candidato a propiedad en property-based testing.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md)

*inverse Conway maneuver* → [Maniobra inversa de Conway](M.md#maniobra-inversa-de-conway)

*inversión de dependencias* → [DIP](D.md#dip)

### Inyección

También: injection, A05

Fallo en el que datos que controla el atacante se interpretan como código o comandos: SQL, comandos del sistema, NoSQL, plantillas, HTML/JavaScript (XSS). Se evita separando datos de código.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Inyección de comandos

También: command injection, child_process.exec

Inyección en la que la entrada del usuario acaba dentro de un comando del sistema ejecutado por un shell (exec, child_process.exec). Se evita usando APIs que no pasan por un shell.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Inyección de dependencias

*Dependency Injection* · También: DI, dependencias inyectables, inyectar dependencias

Técnica de diseño en la que una función o clase recibe desde fuera lo que necesita (un reloj, un cliente HTTP, un generador aleatorio) en lugar de crearlo dentro. Facilita sustituirlo por una versión controlada en los tests.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### Inyección de expresiones

También: script injection, expression injection

Vulnerabilidad de GitHub Actions en la que un dato del usuario (como el título de un PR) se interpola con `${{ }}` dentro de un `run:` y acaba ejecutándose como comando.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Inyección de prompt

También: inyección de instrucciones

Ataque en el que texto controlado por un tercero (un issue, una web, un PDF, la salida de una herramienta) llega al modelo y este lo obedece como si fueran instrucciones. Hoy no tiene defensa completa: se limita el daño.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

### Inyección SQL

También: SQL injection, inyección, SQLi

Ataque en el que se mete código SQL en un dato de entrada que la aplicación concatena en una consulta, para leer o modificar la base de datos. Prompt injection toma su nombre por analogía.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### IoC

*Inversion of Control* · También: inversión de control

Idea general de que el framework llama a tu código en vez de que tu código lo controle todo («no nos llames, te llamamos»). La inyección de dependencias es una forma de aplicarla.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md)

### ioredis

También: redis-py

Clientes de Redis: ioredis para Node.js, redis-py para Python.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### IP

*Internet Protocol* · También: IPv4, IPv6, dirección IP

Protocolo que entrega paquetes entre máquinas identificadas por direcciones (IPv4 como 192.0.2.1, o IPv6, más largas), sin garantías: pueden perderse, duplicarse o llegar desordenados.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*IPO* → [Salida a bolsa](S.md#salida-a-bolsa)

*ir a la definición* → [Go to definition](G.md#go-to-definition)

### IS NULL

También: IS NOT NULL

Forma correcta de comprobar en SQL si un valor es nulo; `x = NULL` nunca es verdadero.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Is TDD dead?

También: TDD is dead

Debate de 2014 iniciado por DHH (creador de Rails) contra el dogma de "test primero siempre", seguido de conversaciones con Kent Beck y Martin Fowler. Conclusión útil: lo que importa es tener feedback rápido y confianza para cambiar código.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Islands architecture

También: arquitectura de islas, islas

La página es HTML estático y solo ciertas "islas" interactivas cargan JavaScript, cada una por su cuenta y con su estrategia (al cargar, al ser visibles, en reposo). Envía mucho menos JavaScript que hidratar toda la página.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### ISO 8601

También: RFC 3339

Estándares de formato de texto para fechas y horas, como 2026-12-06T10:30:00+01:00. RFC 3339 es el perfil de ISO 8601 recomendado para APIs.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

*ISO-8859-1* → [Latin-1](L.md#latin-1)

### ISO/IEC 25010

También: ISO 25010

Norma internacional que define un modelo de calidad de producto software: una taxonomía de atributos como fiabilidad, seguridad o mantenibilidad.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

*isolation* → [Aislamiento](A.md#aislamiento)

*isolation level* → [Nivel de aislamiento](N.md#nivel-de-aislamiento)

*isolation levels* → [Niveles de aislamiento](N.md#niveles-de-aislamiento)

### ISR

*Incremental Static Regeneration*

Páginas estáticas que se regeneran en segundo plano pasado un tiempo o bajo demanda, sin reconstruir todo el sitio. Punto medio entre SSG y SSR.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*iss* → [Claims](C.md#claims)

### Issue

También: issues, ticket, tickets

Tarea, bug o propuesta registrada en un gestor como GitHub Issues. Un issue público puede contener texto malicioso que un agente lea.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*issue (blocking)* → [Conventional Comments](C.md#conventional-comments)

### Istio

También: ambient mode, modo ambient

Service mesh de código abierto basado en Envoy. Su modo ambient evita un sidecar por pod usando proxies por nodo y proxies de capa 7 opcionales.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*it.skip* → [Skip](S.md#skip)

### itertools.groupby

También: defaultdict

Herramientas de Python para agrupar: `itertools.groupby` agrupa elementos consecutivos (hay que ordenar antes) y `defaultdict` es un diccionario con valor por defecto.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### IV

*Initialization Vector* · También: nonce, vector de inicialización

Valor que se añade a cada cifrado para que el mismo mensaje cifrado dos veces dé resultados distintos. Si es fijo o se reutiliza con la misma clave, el cifrado se puede romper.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### IVFFlat

*Inverted File (Flat)* · También: IVF

Algoritmo de índice vectorial que agrupa los vectores en clústeres y solo busca en los más cercanos a la consulta. Ocupa menos que HNSW pero es algo menos preciso.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
