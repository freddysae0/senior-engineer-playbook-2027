# Diccionario · P

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*P3* → [Display P3](D.md#display-p3)

### p99

También: percentil 99, p50, percentil, latencia p99, p95, percentiles

Percentil 99: el valor por debajo del cual queda el 99 % de las mediciones. Un p99 de 200 ms significa que solo 1 de cada 100 peticiones tarda más; refleja mejor la experiencia real que la media.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### PaaS

*Platform as a Service*

Plataforma como servicio: subes tu código o contenedor y el proveedor se encarga de servidores, escalado y red (Heroku, Render, App Engine).

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### PACELC

*Partition: Availability or Consistency; Else: Latency or Consistency*

Extensión de CAP: si hay partición (P), eliges entre disponibilidad (A) y consistencia (C); si no (Else), entre latencia (L) y consistencia (C), porque mantener copias sincronizadas siempre cuesta esperar.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · System design](../06-system-design/README.md)

*package-lock.json* → [Lockfile](L.md#lockfile)

### package.json

También: scripts, workspaces, engines

Archivo de un proyecto JavaScript que declara su nombre, versión, dependencias y scripts. Revisarlo dice qué framework y versiones usa el proyecto y qué dependencias añade un PR.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

### Packwerk

Herramienta de Shopify para Rails que divide un monolito en paquetes y bloquea dependencias no permitidas entre ellos.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Pact

También: Pact Broker, broker

Herramienta de referencia para consumer-driven contracts: genera el contrato desde los tests del consumidor, lo publica en un broker y el proveedor lo verifica contra su servicio real.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*Pact Broker* → [Broker](B.md#broker)

*page cache* → [Caché de páginas](C.md#caché-de-páginas)

### PagerDuty

También: Opsgenie, incident.io

Herramientas para gestionar guardias, enviar alertas a quien esté de turno y coordinar la respuesta a incidentes.

Aparece en: [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### Página

También: page, página de disco, páginas

Bloque de tamaño fijo (por ejemplo 4 u 8 KB) en el que el sistema operativo o la base de datos leen y escriben memoria o disco. Se lee la página entera aunque necesites un solo dato.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Página de estado

También: status page

Web pública donde una empresa informa a sus clientes del estado de sus servicios y de los incidentes en curso.

Aparece en: [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### Paginación

También: pagination, paginar, paginar a disco, swap

Mover páginas de memoria poco usadas de la RAM al disco (y traerlas de vuelta al necesitarlas) para que los procesos puedan usar más memoria de la que hay. Si ocurre mucho, todo se vuelve muy lento.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

*paginación con OFFSET* → [OFFSET](O.md#offset)

### Paginación por cursor

También: cursor, keyset, keyset pagination, cursor pagination, paginación por offset

Forma de pedir resultados por páginas usando el último id o timestamp visto en vez de un número de salto (offset). Es más rápida en tablas grandes y no repite ni salta elementos cuando llegan datos nuevos.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Paginación por offset

También: offset, LIMIT/OFFSET

Pedir páginas con `?limit=20&offset=40`. Permite saltar a cualquier página, pero la base de datos recorre y descarta todas las filas anteriores, así que las páginas altas son lentas e inestables.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Paint

También: pintado, repintado

Fase del navegador que rellena los píxeles de cada caja (colores, textos, bordes, sombras) tras el layout.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

### Pair programming

También: programación en pareja, pairing, emparejarse

Dos personas trabajando juntas en el mismo código a la vez: una escribe y la otra revisa y piensa en voz alta. Es una forma habitual de mentoring.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

*panal* → [Testing honeycomb](T.md#testing-honeycomb)

### Panda CSS

Solución de CSS-in-JS sin runtime que genera el CSS en build y una carpeta `styled-system/` con utilidades tipadas.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

*panel* → [Dashboard](D.md#dashboard)

*panel Performance* → [DevTools](D.md#devtools)

*paneles de métricas* → [Observabilidad](O.md#observabilidad)

### Panic

También: panic:

En Go, error grave que detiene la ejecución normal y, si nadie lo recupera, termina el programa imprimiendo la pila de cada goroutine.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Paper

También: papers, artículo académico

Artículo académico o técnico que presenta un sistema o una idea (Dynamo, Raft, Spanner). Los clásicos definieron las bases de los sistemas distribuidos actuales.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md), [06 · System design](../06-system-design/README.md)

### Paquete

También: packet, paquetes

Unidad de datos que viaja por la red, con una cabecera (origen, destino) y un trozo de la información.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*paquete alucinado* → [Dependencia inventada](D.md#dependencia-inventada)

*paquete con scope* → [Scope de npm](S.md#scope-de-npm)

*paquete JS* → [Bundle](B.md#bundle)

*paquetes alucinados* → [Alucinación](A.md#alucinación)

*paquetes inexistentes* → [Dependencia inventada](D.md#dependencia-inventada)

### Paralelismo

También: parallelism, paralelo

Ejecutar varias cosas literalmente al mismo tiempo en varios núcleos de CPU. Es lo que acelera el trabajo de cálculo; la concurrencia, en cambio, ayuda con la espera de E/S.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*parallel change* → [Expand/contract](E.md#expandcontract)

### Parallelization

También: paralelización

Patrón de workflow con LLM: lanzar varias llamadas a la vez, ya sea por secciones de una tarea o repitiendo la misma para votar el resultado.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*parameterized query* → [Consulta parametrizada](C.md#consulta-parametrizada)

### parametrize

También: tests parametrizados

Función de pytest que ejecuta el mismo test con varios juegos de datos, como una tabla de casos, sin duplicar código.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Parámetro state

También: state

Valor aleatorio que tu app envía al iniciar OAuth y comprueba al volver. Evita ataques CSRF en el callback.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*parámetros* → [Consulta parametrizada](C.md#consulta-parametrizada)

*parent selector* → [:has()](H.md#has)

### parent_id

Columna habitual que guarda el identificador del elemento padre de una fila, para representar jerarquías (categorías, comentarios anidados) en una tabla.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### Parquet

También: Apache Parquet, formato columnar

Formato de fichero columnar: guarda juntos los valores de cada columna en lugar de fila a fila, lo que acelera las consultas analíticas que leen pocas columnas de muchas filas.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Parse, don't validate

También: parsear, no validar

Principio de convertir los datos no fiables, una sola vez en la frontera, en tipos que garantizan su validez, en lugar de validarlos una y otra vez por el código.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

### parseFloat

Función de JavaScript que convierte un texto en número de coma flotante. En código de pagos es una señal de alarma.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### Parser

También: analizador sintáctico, parsear, parsing

Programa que lee un texto (código, JSON, una fecha) y lo convierte en una estructura de datos que el programa entiende. Parsear es hacer esa conversión.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### Parsing (4.1.1)

También: 4.1.1

Antiguo criterio de WCAG que exigía HTML bien formado. WCAG 2.2 lo declaró obsoleto porque los navegadores y lectores de pantalla ya corrigen esos errores.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*partes interesadas* → [Stakeholder](S.md#stakeholder)

*Partial* → [Tipos utilitarios](T.md#tipos-utilitarios)

*partial index* → [Índice parcial](I.md#índice-parcial)

### Partición

También: particiones, partition

Trozo de un topic de Kafka (o de un conjunto de datos). El orden solo se garantiza dentro de una partición; por eso se usa una clave, como el id de cliente, para decidir dónde va cada evento.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md)

### Partición (Kafka)

También: partition, particiones de Kafka

Subdivisión ordenada de un topic de Kafka. Más particiones permiten más consumidores en paralelo, pero el orden solo se garantiza dentro de cada partición.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*partición caliente* → [Hot key](H.md#hot-key)

### Partición de red

También: network partition

Fallo en el que la red separa los nodos en grupos que no pueden comunicarse entre sí, aunque cada uno siga funcionando.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Particionado por rango

También: range partitioning, particionado por hash, hash partitioning

Por rango: cada nodo guarda un intervalo de claves (A-M), fácil de escanear pero con puntos calientes en claves secuenciales. Por hash: se reparte según el hash de la clave, equilibrado pero sin rangos.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*particionar* → [Sharding](S.md#sharding)

*particiones* → [Sharding](S.md#sharding)

*participación* → [Equity](E.md#equity)

*partition key* → [Clave de partición](C.md#clave-de-partición)

*partitioning* → [Sharding](S.md#sharding)

### Partnership

Patrón de context mapping en el que dos equipos dependen el uno del otro y coordinan sus cambios y entregas juntos.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*pasarela de API* → [API gateway](A.md#api-gateway)

*paso* → [Step](S.md#step)

*paso a paso* → [Step into](S.md#step-into)

### pass@k

Métrica que mide la probabilidad de acertar al menos una vez en k intentos. Sirve cuando basta con un buen resultado.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### pass^k

Métrica que mide la probabilidad de acertar en los k intentos seguidos. Sirve para agentes de cara al cliente, que deben ser consistentes.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Passkey

También: passkeys, llave de acceso, WebAuthn

Credencial sin contraseña basada en clave pública: el dispositivo guarda la clave privada y el servidor solo la pública. Resiste el phishing porque va ligada al dominio.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*password grant* → [Flujo implicit](F.md#flujo-implicit)

*password hashing* → [Hashing de contraseñas](H.md#hashing-de-contraseñas)

*@patch* → [Mock](M.md#mock)

*PATCH* → [Método HTTP](M.md#método-http)

### Path traversal

También: ../, recorrido de directorios

Ataque que usa rutas como ../../ en un nombre de fichero para leer o escribir fuera de la carpeta permitida.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Patrón

También: pattern, patrones de diseño

Solución reutilizable a un problema de varios pasos que combina componentes, como un formulario de registro, un estado vacío o una confirmación antes de borrar. Decide qué componentes usar y en qué orden.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

*patrón adapter* → [Adapter](A.md#adapter)

*patrón builder* → [Builder](B.md#builder)

### Patrón de acceso

También: access pattern

Forma concreta en que la aplicación lee y escribe los datos (por qué campo, con qué frecuencia). Debe guiar la elección de base de datos y del modelo de datos.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Patrón de diseño

También: patrones de diseño, design pattern, Strategy, Builder

Solución con nombre a un problema de diseño recurrente (Strategy, Factory, Builder, Observer). Útiles como vocabulario; aplicados a un `if` de dos ramas son sobreingeniería.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*patrón decorator* → [Decorador](D.md#decorador)

*patrón estrangulador* → [Strangler Fig](S.md#strangler-fig)

*patrón facade* → [Facade](F.md#facade)

*patrón observer* → [Observer](O.md#observer)

### Patrón outbox

También: outbox, transactional outbox, outbox transaccional

Técnica para publicar eventos de forma fiable: guardas el evento en una tabla dentro de la misma transacción que el cambio de datos y un proceso aparte lo publica. Evita guardar sin publicar o publicar sin guardar.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Patrón repositorio

También: repository, repositorio (capa), repos/

Capa que encapsula el acceso a la base de datos detrás de métodos como `save` o `findById`, para que el resto del código no escriba SQL.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

*patrón Repository* → [Repositorio](R.md#repositorio)

*patrón saga* → [Saga](S.md#saga)

*patrón singleton* → [Singleton](S.md#singleton)

*patrón strategy* → [Strategy](S.md#strategy)

*patrones GoF* → [GoF](G.md#gof)

### Payload

También: carga útil

El contenido útil de un mensaje: el cuerpo de un webhook o la parte de datos de un JWT. En un JWT va en base64, no cifrado.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

*Payload Too Large* → [413 Content Too Large](0-9.md#413-content-too-large)

*payment system* → [Sistema de pagos](S.md#sistema-de-pagos)

### PaymentIntent

También: PaymentIntents, Payment Intents API

Objeto de Stripe que representa la intención de cobrar un importe y recorre estados (`requires_action`, `processing`, `succeeded`). Lo crea el backend con el importe calculado en el servidor.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*PBKDF2* → [bcrypt](B.md#bcrypt)

### PCI DSS

*Payment Card Industry Data Security Standard* · También: PCI

Estándar de seguridad que exigen las marcas de tarjetas a quien almacena, procesa o transmite datos de tarjeta. Versión vigente: 4.0.1. Cuanto menos toques tarjetas, menos requisitos.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### PCRE

*Perl Compatible Regular Expressions*

Variante de regex compatible con Perl, muy extendida (PHP, muchos editores). Cada motor (JS, Python, Go, PCRE) tiene pequeñas diferencias.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### pdb

También: breakpoint()

Debugger estándar de Python. La función `breakpoint()` detiene el programa y lo abre.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Peek

También: vistazo, Alt+F12

Ver la definición de algo en una ventana flotante sin salir del archivo en el que estás.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Peeking

Error en tests A/B de mirar los resultados antes de tiempo y parar en cuanto parecen significativos. Produce conclusiones falsas.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*pegamento* → [Glue work](G.md#glue-work)

*Pekko* → [Akka](A.md#akka)

### Pensar en voz alta

También: think aloud, razonar en voz alta

Narrar tu razonamiento mientras resuelves un problema: qué consideras, qué descartas y por qué. En 2026 es la señal principal de que entiendes lo que haces.

Aparece en: [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*peor caso* → [Caso peor](C.md#caso-peor)

### PEP

*Python Enhancement Proposal*

Documento de propuesta de cambios para el lenguaje Python, un ejemplo público de RFC.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md)

### Percentil 75

También: p75

Valor por debajo del cual queda el 75 % de las mediciones. Las Core Web Vitals se juzgan en él para reflejar la experiencia de la mayoría, incluidos usuarios lentos.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### perf

Herramienta de Linux para medir rendimiento: muestra en qué funciones gasta CPU un programa y cuenta eventos del hardware.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*periodo de espera* → [Cooldown](C.md#cooldown)

*periodo de obsolescencia* → [Deprecación](D.md#deprecación)

### Permisos

También: permissions, reglas de permisos

Reglas que definen qué herramientas, comandos y rutas puede usar un agente sin preguntar, cuáles requieren aprobación y cuáles están prohibidas (por ejemplo, leer .env).

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

*permisos mínimos* → [Mínimo privilegio](M.md#mínimo-privilegio)

*permisos por rol* → [RBAC](R.md#rbac)

### Permisos Unix

También: rwx, chmod, chown, chmod 777

Sistema que controla quién puede leer (r), escribir (w) y ejecutar (x) un fichero: el propietario, el grupo y los demás. chmod cambia los permisos y chown el propietario; chmod 777 da todo a todos y es un mal arreglo.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Permission toggle

También: permission toggles

Tipo de feature flag de vida larga que activa funcionalidades según el cliente o el plan contratado.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*permissions* → [GITHUB_TOKEN](G.md#github_token)

*persistent data structures* → [Estructuras persistentes](E.md#estructuras-persistentes)

*pessimistic locking* → [Bloqueo pesimista](B.md#bloqueo-pesimista)

### Petición HTTP

También: request, petición

Mensaje que un cliente envía a un servidor: método, ruta, cabeceras y, a veces, cuerpo. El servidor devuelve una respuesta con código de estado, cabeceras y cuerpo.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · HTTP](../03-backend/02-http.md)

*peticiones por minuto* → [Tokens por minuto](T.md#tokens-por-minuto)

*peticiones por segundo* → [QPS](Q.md#qps)

*:pg* → [Horde](H.md#horde)

### pg_stat_statements

Extensión de PostgreSQL que acumula estadísticas de todas las consultas ejecutadas (veces, tiempo total, media) para encontrar las más caras.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### pg_trgm

También: trigramas

Extensión de Postgres que compara textos por trigramas (grupos de tres letras) y permite búsquedas aproximadas y con `LIKE` rápidas.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### PgBouncer

También: RDS Proxy

Proceso que hace de pool de conexiones delante de Postgres, para que muchas instancias compartan pocas conexiones reales. RDS Proxy es el equivalente gestionado de AWS.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### pgvector

También: vectores, búsqueda vectorial

Extensión de Postgres que añade un tipo `vector` e índices (HNSW, IVFFlat) para búsqueda por similitud. Es la forma más simple de añadir búsqueda semántica si ya usas Postgres.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*phantom read* → [Lectura fantasma](L.md#lectura-fantasma)

### Phishing

Engaño para que la víctima introduzca sus credenciales en una web falsa que imita a la real.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Phoenix Channels

Abstracción de tiempo real del framework Phoenix (Elixir) sobre WebSocket, con canales y presencia.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*phone screen* → [Ronda de cribado](R.md#ronda-de-cribado)

### PHP-FPM

*PHP FastCGI Process Manager*

Gestor que ejecuta código PHP para un servidor web, con un pool de procesos que atienden las peticiones.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*Pick* → [Tipos utilitarios](T.md#tipos-utilitarios)

### Pickaxe

También: git log -S

Nombre de la búsqueda `git log -S "texto"`: encuentra los commits que añadieron o eliminaron ese texto. Responde "¿cuándo desapareció esta validación?".

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md)

### pickle

También: yaml.load

pickle es el formato de serialización nativo de Python, capaz de reconstruir objetos arbitrarios. Deserializar con él (o con yaml.load sin cargador seguro) datos no confiables permite ejecutar código malicioso.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### PII

*Personally Identifiable Information* · También: datos personales

Datos que identifican a una persona (nombre, email, DNI, dirección). No deberían salir hacia herramientas de IA no aprobadas, y los guardrails suelen detectarlos.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

### Pila

También: stack

Estructura LIFO (el último que entra es el primero que sale), con operaciones push y pop. Se usa en deshacer/rehacer, parsers, validar paréntesis y DFS iterativo.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### Pila de llamadas

También: marco, frame, marco de pila, stack frame, stack

Zona de memoria donde el programa guarda un marco por cada función en curso, con sus variables locales y a dónde volver. Una recursión demasiado profunda la llena y provoca un stack overflow.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md), [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*pin* → [Fijar a SHA](F.md#fijar-a-sha)

*pin por SHA* → [Fijar por SHA](F.md#fijar-por-sha)

*ping/pong* → [Heartbeat](H.md#heartbeat)

### Pinia

Librería oficial de estado global (stores) para Vue.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*pinning* → [Fijar por SHA](F.md#fijar-por-sha)

### Pino

También: structlog

Librerías de logs estructurados: Pino en Node.js, structlog en Python.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### pip install

También: pip, PyPI

Comando que instala paquetes de Python desde PyPI. Mismo riesgo que npm install si lo ejecuta un agente sin control.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### pip-audit

Herramienta que busca vulnerabilidades conocidas en las dependencias de un proyecto Python.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### pipdeptree

Herramienta que muestra en árbol las dependencias instaladas en un entorno de Python.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

### Pipe

También: pipes

En NestJS, componente que valida y transforma los datos de entrada antes de llegar al controlador.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### Pipeline

También: pipelines

Secuencia automatizada de pasos (compilar, testear, escanear, desplegar) definida como código en el repositorio, que se ejecuta con cada cambio.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*pipeline de CI* → [CI](C.md#ci)

### Pipeline de tokens

También: pipeline

Cadena de pasos que lleva un token de Figma a producción: exportar a JSON, PR, validación en CI, generar salidas por plataforma, publicar versión y actualizar la dependencia en cada app.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### Pipes & filters

También: tuberías y filtros, pipes and filters

Estilo en el que los datos pasan por filtros independientes encadenados por tuberías; cada uno transforma y pasa el resultado. Como cat | grep | sort en la shell.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Pirámide de tests

También: test pyramid, test unitario, test de integración, end-to-end, E2E, practical test pyramid, pirámide

Modelo de reparto del esfuerzo de testing: muchos tests unitarios en la base, menos de integración en medio y muy pocos end-to-end arriba. Encaja bien cuando el riesgo está en la lógica del código.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*pirámide invertida* → [Cono de helado](C.md#cono-de-helado)

### PIT

También: pitest

Herramienta de mutation testing para Java y la JVM.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Pitch

También: pitches, elevator pitch, autopresentación, háblame de ti

Presentación breve de ti mismo (60-90 segundos): quién eres, tu proyecto más relevante para el puesto con un resultado concreto y por qué te interesa esa empresa ahora.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

*PK* → [Clave primaria](C.md#clave-primaria)

### PKCE

*Proof Key for Code Exchange* · También: code_verifier, code_challenge

Extensión de OAuth en la que el cliente genera un secreto (`code_verifier`) y envía su hash al iniciar el flujo. Así, aunque alguien intercepte el código de autorización, no puede canjearlo.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Placeholder

Texto de ejemplo dentro de un input vacío que desaparece al escribir. No debe sustituir a la etiqueta: desaparece y suele tener bajo contraste.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*plan B* → [Fallback](F.md#fallback)

*plan de despliegue* → [Despliegue](D.md#despliegue)

*plan de ejecución* → [EXPLAIN](E.md#explain)

### Plan de Terraform

También: plan, terraform plan

Resultado de comparar código, estado y realidad: lista qué se va a crear (+), modificar (~), destruir (-) o reemplazar (-/+). Leerlo es la revisión más importante de un cambio de infraestructura.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*plan mode* → [Modo plan](M.md#modo-plan)

### Planificador

También: query planner, optimizador de consultas, estadísticas, scheduler

Parte de la base de datos que decide cómo ejecutar cada consulta según estadísticas de las tablas. Si las estadísticas están desactualizadas, elige mal.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### Planning poker

Técnica de estimación en la que cada persona elige a la vez una carta con su estimación y se discuten las diferencias.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### Plano de control

También: control plane

Parte de Kubernetes que toma las decisiones y guarda el estado del clúster (API, planificador, controladores), separada de los nodos que ejecutan las aplicaciones.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*plantillas* → [Atomic design](A.md#atomic-design)

### PlantUML

También: C4-PlantUML

Herramienta que genera diagramas UML y de otros tipos a partir de texto (.puml).

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md)

### Plataforma cloud

También: nube, cloud, AWS, GCP, Google Cloud, Azure

Proveedor que alquila infraestructura por uso a través de internet. Los tres grandes son AWS (Amazon), Google Cloud (GCP) y Azure (Microsoft); ofrecen las mismas piezas con nombres distintos.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### Plataforma gestionada de contenedores

También: managed container platform

Servicio en la nube que ejecuta tus contenedores sin que gestiones un clúster: Cloud Run, ECS/Fargate, Azure Container Apps. Suele bastar para productos con pocos servicios.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### Plataforma interna

También: internal developer platform, plataforma de desarrollo interna

Conjunto de herramientas y servicios que un equipo de plataforma ofrece a los demás desarrolladores (despliegue, entornos, observabilidad) para que trabajen sin reinventarlo.

Aparece en: [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md)

*platform team* → [Equipo de plataforma](E.md#equipo-de-plataforma)

*platform types* → [Tipos de plataforma](T.md#tipos-de-plataforma)

*Playground* → [TypeScript Playground](T.md#typescript-playground)

### Playwright

También: toHaveScreenshot, maxDiffPixels

Framework de Microsoft para tests end-to-end en navegadores reales. `expect(page).toHaveScreenshot()` hace comparaciones visuales con imágenes de referencia en el repo; `maxDiffPixels` fija cuántos píxeles distintos se toleran.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Plugin

También: plugins

Módulo que añade funcionalidad a un framework. En Fastify, además, encapsula rutas y hooks para que no afecten al resto.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

*plugins* → [Arquitectura de plugins](A.md#arquitectura-de-plugins)

### pnpm

Gestor de paquetes de JavaScript, alternativa a npm, más rápido y eficiente en disco.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### PocketBase

Backend completo en un único binario de Go: base de datos SQLite, autenticación y API.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### Pod

También: pods

Unidad mínima de Kubernetes: uno o varios contenedores que comparten red y volúmenes. Es efímero y no se crea a mano en producción; lo gestionan Deployments u otros controladores.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*poison message* → [Mensaje envenenado](M.md#mensaje-envenenado)

### Polaris

También: @shopify/polaris

Design system de Shopify para su panel de administración y las apps de terceros. Migró de React a web components (`<s-button>`) para servir a frameworks distintos.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Polimorfismo

También: polymorphism, polimórfico

Tratar objetos de tipos distintos a través de una interfaz común, de modo que cada uno responde a su manera. Ejemplo: un Notificador que puede ser email, SMS o push sin que quien lo usa sepa cuál.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*polite* → [aria-live](A.md#aria-live)

### Política de error budget

También: error budget policy

Acuerdo previo entre producto e ingeniería sobre qué pasa cuando se agota el error budget, por ejemplo congelar lanzamientos hasta recuperarlo.

Aparece en: [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### Política de expulsión

También: eviction policy, LRU, política de desalojo

Regla que decide qué elemento sale de una caché llena. La más común es LRU (least recently used): se expulsa el que lleva más tiempo sin usarse.

Aparece en: [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

*política del mismo origen* → [Same-origin policy](S.md#same-origin-policy)

*políticas de red* → [Network policy](N.md#network-policy)

### Poller

También: sondeador

Proceso que revisa periódicamente una tabla o estructura (por ejemplo, filas con `run_at` vencido) para ejecutar lo pendiente.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Polling

También: sondeo

Preguntar al servidor cada cierto tiempo si hay novedades. Es simple, pero desperdicia peticiones si los cambios son raros.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

*polling largo* → [Long polling](L.md#long-polling)

### Polly

Librería .NET de resiliencia con retry, circuit breaker, timeout y bulkhead.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Polyfill

Código que implementa una función moderna del lenguaje o del navegador para entornos que aún no la tienen.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

*pom.xml* → [Manifiesto](M.md#manifiesto)

*POO* → [OOP](O.md#oop)

*pool* → [Connection pooling](C.md#connection-pooling)

### Pool de conexiones

También: connection pool, pools, pool de hilos, thread pool, pool

Conjunto de conexiones abiertas (a una base de datos, por ejemplo) que se reutilizan entre peticiones. Si se agota, las peticiones esperan en cola y la latencia se dispara.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### Pool de hilos

También: thread pool, ThreadPool

Conjunto fijo de hilos reutilizables a los que se les van dando tareas, para no pagar el coste de crear un hilo por cada una.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*pooler* → [Connection pooling](C.md#connection-pooling)

### Popover

También: popovers

Panel flotante que aparece junto a un elemento al activarlo (un menú, un selector de fecha) y se superpone al resto del contenido.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

*por lotes* → [Batch](B.md#batch)

### Portal

También: portales

Técnica que renderiza un componente (un modal, un menú) en otro punto del DOM, normalmente al final de `<body>`, para que no lo recorte el contenedor padre.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Portfolio

También: portafolio

Conjunto de proyectos propios públicos que enseñan cómo trabajas. En 2026 vale por las decisiones documentadas, los tests y lo medido, no por la cantidad de código.

Aparece en: [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*ports & adapters* → [Arquitectura hexagonal](A.md#arquitectura-hexagonal)

*posicionamiento* → [SEO](S.md#seo)

*POST* → [Método HTTP](M.md#método-http)

### Post-cuántico

También: criptografía post-cuántica, post-quantum, PQC

Criptografía diseñada para resistir ataques de futuros ordenadores cuánticos, que romperían RSA y las curvas elípticas actuales. Ya se usa en TLS en modo híbrido.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

### PostgreSQL

También: Postgres

Base de datos relacional open source, la opción por defecto en la mayoría de casos. Incluye JSON, búsqueda de texto y, con pgvector, vectores.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*postinstall* → [Scripts de instalación](S.md#scripts-de-instalación)

### Postman

Aplicación para probar APIs enviando peticiones a mano. Como no es un navegador, no aplica CORS.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

### Postmortem

También: análisis post-incidente, postmortems, postmortem sin culpables, blameless postmortem

Documento que se escribe tras un incidente para explicar qué pasó, por qué y qué se cambiará para que no se repita. "Sin culpables" significa que busca fallos del sistema, no personas a las que señalar.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### Power of two choices

También: dos opciones aleatorias

Algoritmo de balanceo que elige dos instancias al azar y envía la petición a la menos cargada. Casi tan bueno como mirar todas, y mucho más barato.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*PowerShell* → [Shell](S.md#shell)

*Powersort* → [Timsort](T.md#timsort)

### pprof

Herramienta de Google para recoger y visualizar perfiles, estándar en Go, donde los servicios exponen /debug/pprof.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### PR

*Pull Request* · También: PRs, merge request, CL, changelist, pull requests, MR

Propuesta de cambio en un repositorio (normalmente en GitHub) que muestra el diff de una rama para que otras personas lo revisen y lo aprueben antes de fusionarlo con la rama principal.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

*PR description* → [Descripción de PR](D.md#descripción-de-pr)

### Práctica deliberada

También: deliberate practice

Entrenamiento con un objetivo concreto, límite de tiempo y comprobación del resultado, en vez de solo repetir.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

*praise* → [Conventional Comments](C.md#conventional-comments)

### PRD

*Product Requirements Document*

Documento de requisitos de producto escrito para humanos, que suele vivir fuera del repo. En SDD la spec lo sustituye dentro del repo.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### Preact

Alternativa ligera a React con API casi compatible, que también ofrece signals.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*precio de ejercicio* → [Strike](S.md#strike)

### prefers-color-scheme

Media query CSS que detecta si el usuario configuró su sistema en modo claro u oscuro, para aplicar el tema adecuado por defecto.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

### Prefetch

También: precarga

Cuando el navegador pide por adelantado páginas o recursos que cree que vas a visitar. Por eso un `GET` nunca debe cambiar datos.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

*prefetch_related* → [Eager loading](E.md#eager-loading)

### Prefetching

También: precarga

Mecanismo por el que la CPU adivina qué datos vas a necesitar (por ejemplo, los siguientes de un array) y los trae a la caché antes de que los pidas.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Prefijo acumulado

También: prefix sum, suma de prefijos

Array donde cada posición guarda la suma de todos los elementos anteriores. Permite calcular la suma de cualquier tramo en O(1) restando dos valores.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*prefix tree* → [Trie](T.md#trie)

### Preflight

También: petición preflight, OPTIONS preflight

Petición `OPTIONS` que el navegador envía antes de una petición CORS 'no simple' (JSON, cabeceras propias, `PUT`/`DELETE`) para preguntar si está permitida.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

*preguntas behavioral* → [Behavioral](B.md#behavioral)

*preguntas de comportamiento* → [Behavioral](B.md#behavioral)

*preHandler* → [Hook (Fastify)](H.md#hook-fastify)

### preload

También: `<link rel="preload">`

Indicación al navegador (`<link rel="preload">`) para que descargue pronto un recurso crítico, como una fuente o la imagen principal.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*premature abstraction* → [Abstracción prematura](A.md#abstracción-prematura)

### Preocupaciones transversales

También: cross-cutting concerns, aspectos transversales

Funciones que afectan a muchas partes del sistema y no a una sola regla de negocio: logging, autenticación, caché, métricas, reintentos. Se suelen resolver con decoradores o middleware.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

*preparar/actuar/comprobar* → [Arrange/Act/Assert](A.md#arrangeactassert)

*prepared statement* → [Consulta parametrizada](C.md#consulta-parametrizada)

*preproducción* → [Staging](S.md#staging)

### Prerelease

También: versión preliminar

Sufijo de SemVer para versiones aún no estables, como `1.0.0-beta.1`.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*prerender* → [revalidate](R.md#revalidate)

### Presencia

También: presence, online/offline

Saber qué usuarios están conectados en este momento. Con WebSocket, la propia conexión abierta indica que el usuario está presente.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*presencial* → [Trabajo híbrido](T.md#trabajo-híbrido)

*presigned URL* → [URL prefirmada](U.md#url-prefirmada)

*préstamo* → [Ownership](O.md#ownership)

### Presubmit

También: postsubmit

Tests que se ejecutan antes de integrar un cambio (presubmit) frente a los que se ejecutan después de integrarlo (postsubmit). Términos usados en el CI de Google.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*presupuesto de errores* → [Error budget](E.md#error-budget)

*presupuesto de reintentos* → [Retry budget](R.md#retry-budget)

### Presupuesto de rendimiento

También: performance budget, presupuestos de rendimiento

Límite explícito que el equipo se compromete a no superar (tamaño del bundle, LCP, latencia p95 por endpoint), comprobado automáticamente en CI.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### prevent_destroy

También: lifecycle

Opción de Terraform que hace fallar cualquier plan que intente destruir un recurso marcado, como protección para bases de datos críticas.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### Previsión probabilística

También: probabilistic forecasting

Previsión basada en datos históricos que se expresa como probabilidad ("85 % de terminar antes del día X") en lugar de una fecha única.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### Prima de microservicios

También: microservice premium

Expresión de Martin Fowler para el coste extra que pagas desde el primer día con microservicios; solo compensa por encima de cierta complejidad.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

*primario-réplica* → [Líder-seguidor](L.md#líder-seguidor)

*primary key* → [Clave primaria](C.md#clave-primaria)

*'primary' | 'secondary'* → [Unión de literales](U.md#unión-de-literales)

### Primer

También: @primer/react, Primer Primitives

Design system de GitHub con componentes en React y Rails y un paquete de tokens público (Primer Primitives) que muestra fuente, build y salidas, incluidos temas de alto contraste y para daltonismo.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### Primera regla de ARIA

También: first rule of ARIA

Si existe un elemento HTML nativo con la semántica y el comportamiento que necesitas, úsalo en lugar de añadir ARIA a otro elemento. Un `<button>` ya es enfocable, se activa con Enter y Espacio y se anuncia como botón.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Primitive Obsession

También: obsesión por los primitivos

Code smell: usar tipos básicos para conceptos del dominio, como dinero en `number`, emails en `string` o estados como texto libre, en vez de tipos propios con sus reglas.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*primitivos* → [Token primitivo](T.md#token-primitivo)

### Principal engineer

También: Principal

Nivel técnico por encima de Staff, con influencia sobre la estrategia técnica de toda una organización o empresa.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md)

*principio abierto/cerrado* → [Open/Closed](O.md#openclosed)

*principio de mínimo privilegio* → [Mínimo privilegio](M.md#mínimo-privilegio)

*principio de responsabilidad única* → [SRP](S.md#srp)

### Principios de diseño

También: principios

Frases cortas que resuelven discusiones cuando la guía no cubre un caso, como "claridad antes que densidad" o "accesible por defecto". Son la capa más alta de un design system.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

*principios SOLID* → [SOLID](S.md#solid)

*priority queue* → [Heap](H.md#heap)

*PriorityQueue* → [Cola de prioridad](C.md#cola-de-prioridad)

### Prisma

También: schema.prisma, prisma.$transaction, @@index

ORM para Node.js/TypeScript que define el modelo de datos en un archivo `schema.prisma` y genera un cliente tipado.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Caché](../03-backend/09-cache.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*private* → [Cache-Control](C.md#cache-control)

*private key* → [Clave privada](C.md#clave-privada)

*private registry* → [Registro interno de paquetes](R.md#registro-interno-de-paquetes)

*privilege escalation* → [Escalada de privilegios](E.md#escalada-de-privilegios)

### privileged

También: privileged: true, contenedor privilegiado

Opción que da a un contenedor casi todos los permisos del anfitrión. Rara vez es necesaria y anula buena parte del aislamiento.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*probabilistic data structures* → [Estructuras probabilísticas](E.md#estructuras-probabilísticas)

*probabilistic early expiration* → [Refresco anticipado](R.md#refresco-anticipado)

*probar el código* → [Testing](T.md#testing)

### Probe

También: probes, sonda, health check

Comprobación periódica que Kubernetes hace sobre un contenedor (normalmente una petición HTTP a /ready o /healthz) para saber si está vivo o listo.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*Problem Details* → [RFC 9457](R.md#rfc-9457)

*problema N+1* → [Consulta N+1](C.md#consulta-n1)

### Procedencia

También: provenance, procedencia verificable

Información verificable sobre cómo, dónde y desde qué código se construyó un artefacto. Permite comprobar que un paquete salió del repositorio y pipeline esperados y no de la máquina de un atacante.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*procedencia de npm* → [npm provenance](N.md#npm-provenance)

### Procedimiento almacenado

También: stored procedure, procedimientos almacenados

Función guardada y ejecutada dentro de la base de datos.

Aparece en: [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

*procesador* → [CPU](C.md#cpu)

### Procesamiento de streams

También: stream processing, procesadores de streams

Procesar eventos de forma continua a medida que llegan (filtrar, agregar por ventanas) en lugar de en lotes periódicos. Ejemplo: Apache Flink.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*procesamiento en streaming* → [Streaming](S.md#streaming)

*procesamiento por lotes* → [Batch](B.md#batch)

### Proceso

También: procesos, process

Programa en ejecución con su propia memoria, descriptores de fichero y recursos, aislado de los demás. Un fallo en un proceso no corrompe la memoria de otro.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Proceso de asesoramiento

También: advice process

Modelo en el que cualquiera puede tomar una decisión de arquitectura si antes consulta a los afectados y expertos y deja un ADR.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md)

*proceso de pago* → [Checkout](C.md#checkout)

*process.env* → [Variables de entorno](V.md#variables-de-entorno)

*process.nextTick* → [setTimeout](S.md#settimeout)

### Procfile

Fichero que declara qué procesos tiene una app (por ejemplo `web` y `worker`) y con qué comando arrancar cada uno.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

### Producción

También: production, prod

El entorno real donde funciona el sistema que usan los clientes. Un bug "en producción" afecta a usuarios de verdad.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Product Backlog

También: backlog

Lista ordenada de todo lo que podría hacerse en un producto, mantenida por el Product Owner.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Product Goal

También: objetivo del producto

Objetivo a largo plazo del producto en Scrum, compromiso asociado al Product Backlog.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Product manager

También: PM, producto, gestor de producto

Persona que decide qué se construye y por qué, a partir de las necesidades de usuarios y negocio. "Producto" en el playbook suele referirse a este rol.

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · Los primeros 90 días en una empresa grande](../10-carrera-y-entrevistas/07-primeros-90-dias.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

### Product Owner

También: PO

Responsable en Scrum de maximizar el valor del producto y de ordenar el Product Backlog.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*producto mínimo viable* → [MVP](M.md#mvp)

### Productor idempotente

También: idempotent producer

Productor de Kafka que numera sus envíos para que el broker descarte duplicados si reintenta, evitando escribir el mismo mensaje dos veces.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Productor y consumidor

También: producer, consumer, productor, consumidor

En una cola o stream, el productor es quien publica mensajes y el consumidor quien los lee y procesa.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Profiler de muestreo

También: sampling profiler, muestreo

Profiler que captura la pila de llamadas cada pocos milisegundos en lugar de registrar cada llamada. Tiene poco coste, así que puede usarse en producción.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Profiling

También: profiler, perfil, perfilado, profiles

Medir en qué funciones gasta tiempo (CPU, espera) o memoria un programa mientras se ejecuta. El resultado, el perfil, señala dónde está de verdad el cuello de botella.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Profiling continuo

También: continuous profiling, Pyroscope, Parca

Guardar perfiles de producción todo el tiempo (con Grafana Pyroscope, Parca o el proveedor de observabilidad) para comparar el rendimiento entre versiones.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Profiling de Node.js

También: --cpu-prof, --inspect

Opciones de Node.js para perfilar: --cpu-prof guarda un perfil de CPU al terminar y --inspect permite conectar Chrome DevTools al proceso.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

*programación asistida por IA* → [Ronda con IA permitida](R.md#ronda-con-ia-permitida)

*programación aumentada* → [Augmented coding](A.md#augmented-coding)

*programación defensiva* → [Código defensivo](C.md#código-defensivo)

### Programación dinámica

También: DP, dynamic programming

Técnica para problemas cuyo resultado se compone de subproblemas que se repiten: guardas cada resultado intermedio para no recalcularlo, con memoización o con una tabla. Convierte soluciones exponenciales en polinómicas.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

*programación extrema* → [XP](X.md#xp)

### Programación funcional

También: funcional, functional programming, FP

Estilo basado en funciones puras, datos inmutables y funciones como valores (map, filter, reduce). Se puede aplicar en lenguajes no funcionales como JavaScript o Python.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*programación orientada a objetos* → [OOP](O.md#oop)

*programming by coincidence* → [Debugging por coincidencia](D.md#debugging-por-coincidencia)

*progressive delivery* → [Despliegue progresivo](D.md#despliegue-progresivo)

*progressive enhancement* → [Mejora progresiva](M.md#mejora-progresiva)

*projection* → [Read model](R.md#read-model)

*projections* → [Read model](R.md#read-model)

### Promesa

También: Promise, promesas, future, await

Objeto de JavaScript que representa un resultado asíncrono futuro; se espera con `await`. Si nadie la espera ni gestiona su error, el fallo pasa desapercibido.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*promesa flotante* → [Floating promise](F.md#floating-promise)

*promesa no capturada* → [unhandledRejection](U.md#unhandledrejection)

*promesa no manejada* → [Unhandled rejection](U.md#unhandled-rejection)

*promesas sin await* → [Floating promise](F.md#floating-promise)

### Prometheus

Sistema open source de métricas de la CNCF que recoge series temporales de los servicios y permite consultarlas y definir alertas. Muy sensible a la alta cardinalidad.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### Promise.all

También: asyncio.gather, Promise.allSettled, Promise.race, Promise.any

Funciones de JS para esperar varias promesas a la vez: all falla al primer error, allSettled espera a todas y da cada resultado, race se queda con la primera que termine y any con la primera que salga bien.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

### Promo packet

También: paquete de promoción, promo packets

Documento con la evidencia (proyectos, impacto, feedback) que se presenta para justificar el ascenso de un ingeniero al siguiente nivel.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md)

### Promoción de artefactos

También: build once, deploy many, construir una vez

Práctica de construir un artefacto una sola vez y desplegar ese mismo artefacto, identificado por versión o digest, en cada entorno, en vez de recompilar. Así lo que llega a producción es exactamente lo que se probó.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

### Prompt

También: prompts, instrucción

Texto que le das a un modelo de lenguaje para pedirle algo. En un agente es solo una parte de lo que ve el modelo; el resto es contexto (archivos, historial, herramientas).

Aparece en: [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### Prompt caching

También: caché de prompts

Función del proveedor que reutiliza el procesamiento de un prefijo del prompt que se repite (instrucciones, documentos largos). No evita la llamada, pero abarata y acelera esos tokens.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [06 · System design](../06-system-design/README.md)

### Prompt chaining

También: encadenamiento de prompts

Patrón de workflow con LLM: dividir una tarea en pasos fijos, donde la salida de una llamada es la entrada de la siguiente.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Prompt de sistema

También: system prompt, mensaje de sistema, instrucciones de sistema

Instrucciones fijas que se envían al modelo antes de la conversación para definir su papel, reglas y formato. Los mensajes de usuario y de asistente vienen después.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Prompt engineering

También: ingeniería de prompts

Buscar la redacción exacta de las instrucciones que da mejores respuestas de un modelo. Ha perdido peso frente al context engineering.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

*prompt injection* → [Inyección de prompt](I.md#inyección-de-prompt)

*prompt versioning* → [Versionado de prompts](V.md#versionado-de-prompts)

### Propagación de contexto

También: context propagation

Pasar el trace ID y el span actual de un servicio a otro (normalmente en la cabecera traceparent) para que la traza no se corte en dos.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Property-based testing

También: tests basados en propiedades, fuzzing, PBT, testing basado en propiedades

Técnica en la que describes una propiedad que debe cumplirse para cualquier entrada (por ejemplo, decode(encode(x)) == x) y la herramienta genera cientos de entradas aleatorias para intentar romperla. Encuentra casos límite en los que nadie pensó.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*propiedad (Rust)* → [Ownership](O.md#ownership)

### Propiedad colectiva del código

También: collective code ownership

Práctica de XP en la que cualquier persona del equipo puede cambiar cualquier parte del código, en vez de que cada parte tenga un único dueño.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*propiedad en Rust* → [Ownership](O.md#ownership)

*propiedades personalizadas* → [Variables CSS](V.md#variables-css)

*propietario único* → [Nodo propietario](N.md#nodo-propietario)

### Props

También: prop, propiedades

Parámetros que recibe un componente para configurarse, por ejemplo `variant="primary"` en un botón. Su tipo define qué usos son válidos.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md)

### proptest

Librería de property-based testing para Rust.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Protección de ramas

También: branch protection, rulesets, ruleset, checks obligatorios

Reglas del repositorio que impiden hacer merge a main si no se cumplen condiciones: CI en verde, aprobaciones, conversaciones resueltas, commits firmados. En GitHub se configuran con rulesets.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Protobuf

También: Protocol Buffers, .proto

Formato binario de serialización de Google con esquema en ficheros .proto: cada campo tiene un número y se genera código para cada lenguaje. Los mensajes son más pequeños y rápidos que en JSON.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*prototype chain* → [Cadena de prototipos](C.md#cadena-de-prototipos)

### Proveedor de identidad

También: IdP, Auth0, Clerk, Keycloak, Cognito, Entra ID, identity provider

Servicio especializado que gestiona el login y emite tokens de identidad (Auth0, Okta, Entra ID, Keycloak), para que no implementes autenticación desde cero.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Proveedor de Terraform

También: provider, proveedores

Plugin que permite a Terraform u OpenTofu hablar con una nube o servicio concreto (AWS, Cloudflare, GitHub) y gestionar sus recursos.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*provisioned concurrency* → [Concurrencia aprovisionada](C.md#concurrencia-aprovisionada)

### Proxy

También: reverse proxy, proxy inverso

Servidor que recibe las peticiones de Internet en nombre de tu aplicación y se las reenvía. Suele descifrar HTTPS, servir estáticos, comprimir, limitar tamaños y aplicar timeouts. Ejemplos: Nginx, Caddy.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Redes](../02-fundamentos/06-redes.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Caché](../03-backend/09-cache.md)

*proxy de paquetes* → [Registro con lista de permitidos](R.md#registro-con-lista-de-permitidos)

*proxy de salida* → [Forward proxy](F.md#forward-proxy)

### Proxy de Spring

Objeto envoltorio que Spring crea alrededor de tus clases para añadir comportamiento (transacciones, seguridad) al llamarlas desde fuera.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### proxy.ts

También: middleware.ts, middleware

Archivo de Next.js 16 (antes `middleware.ts`) con lógica que corre antes de resolver una ruta, como redirecciones o comprobar la sesión.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### proxy_pass

Directiva de Nginx que indica a qué servidor de detrás se reenvía una petición. Si la ves en un bloque `location`, Nginx está haciendo de reverse proxy.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

*proxy_read_timeout* → [client_max_body_size](C.md#client_max_body_size)

*ProxyHeadersMiddleware* → [trust proxy](T.md#trust-proxy)

*proyección* → [Read model](R.md#read-model)

*proyecto open source* → [Open source](O.md#open-source)

*PRs pequeños* → [CL pequeño](C.md#cl-pequeño)

### Prueba de carga

También: pruebas de carga, load testing, load test, test de carga

Prueba que simula muchos usuarios o peticiones a la vez para ver cuánto aguanta un sistema y dónde empieza a fallar.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md)

### Prueba de interacción

También: interaction test

Test que simula acciones del usuario sobre un componente (clic, escribir, tabular) y comprueba el resultado. Storybook las ejecuta sobre sus historias.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

*prueba de rendimiento* → [Benchmark](B.md#benchmark)

*prueba para casa* → [Ejercicio para casa](E.md#ejercicio-para-casa)

*prueba técnica* → [OA](O.md#oa)

*prueba técnica online* → [OA](O.md#oa)

*pruebas* → [Testing](T.md#testing)

*pruebas de contrato* → [Tests de contrato](T.md#tests-de-contrato)

*pruebas de mutación* → [Mutation testing](M.md#mutation-testing)

*pruebas para casa* → [Ejercicio para casa](E.md#ejercicio-para-casa)

*pruebas visuales* → [Regresión visual](R.md#regresión-visual)

### ps

También: top, htop

Comandos para ver los procesos en marcha: ps los lista y top o htop los muestran en vivo con su consumo de CPU y memoria.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### PSP

*Payment Service Provider* · También: proveedor de pagos

Empresa que procesa pagos con tarjeta y otros métodos en tu nombre, como Stripe o Adyen.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · System design](../06-system-design/README.md)

### Pub/sub

También: publish/subscribe, Redis pub/sub, publicar/suscribir, publicación-suscripción

Patrón de mensajería en el que un evento ('pedido creado') lo reciben todos los suscriptores interesados, cada uno por su lado. El emisor no sabe quién escucha.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*public key* → [Clave privada](C.md#clave-privada)

*publicación de confianza* → [Trusted publishing](T.md#trusted-publishing)

*publish token* → [Token de publicación](T.md#token-de-publicación)

### Published Language

También: lenguaje publicado

Formato de intercambio documentado y compartido (un esquema JSON, un estándar del sector) que usan varios contextos para comunicarse. Suele ir junto a un Open Host Service.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Puerta lógica

También: puertas lógicas, NAND

Circuito electrónico básico que hace una operación lógica (AND, OR, NOT, NAND) sobre bits. Combinando puertas se construyen la CPU y la memoria.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*puertas de dos sentidos* → [Decisiones reversibles e irreversibles](D.md#decisiones-reversibles-e-irreversibles)

*puertas de entrada* → [Entrypoint](E.md#entrypoint)

*puertas de un sentido* → [Decisiones reversibles e irreversibles](D.md#decisiones-reversibles-e-irreversibles)

### Puerto

También: port, puertos

En hexagonal, interfaz que define la propia aplicación en sus términos para hablar con el exterior, como OrderRepository o PaymentGateway.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*puertos y adaptadores* → [Arquitectura hexagonal](A.md#arquitectura-hexagonal)

*pull_request* → [Evento de workflow](E.md#evento-de-workflow)

### pull_request_target

Evento de GitHub Actions que se ejecuta con los permisos y secretos del repositorio base aunque el PR venga de un fork. Combinado con hacer checkout del código del PR es una vulnerabilidad conocida.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

### Pulumi

Herramienta de infraestructura como código que usa lenguajes de programación generales (TypeScript, Python, Go, C#) en lugar de un lenguaje propio.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Puntero

También: pointer, punteros

Variable que guarda la dirección de memoria donde está otro dato, en lugar del dato mismo. Las listas enlazadas y los árboles se construyen enlazando nodos con punteros.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*punteros rápido y lento* → [Algoritmo de Floyd](A.md#algoritmo-de-floyd)

*punto de acceso* → [Endpoint](E.md#endpoint)

*punto de código* → [Code point](C.md#code-point)

*punto de control* → [Checkpoint](C.md#checkpoint)

### Punto de entrada

También: entry point

Primera función que se ejecuta al arrancar un programa, como main.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*punto de ruptura* → [Breakpoint](B.md#breakpoint)

### Punto de sensibilidad

También: sensitivity point

En ATAM, decisión de diseño que afecta mucho a un atributo de calidad.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

### Punto de trade-off

También: tradeoff point

En ATAM, decisión que afecta a varios atributos de calidad en direcciones opuestas.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

*punto flotante* → [Coma flotante](C.md#coma-flotante)

### Punto único de fallo

También: single point of failure, SPOF

Componente cuya caída tumba todo el sistema porque no tiene repuesto. Se elimina con redundancia.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*puntos* → [Story points](S.md#story-points)

*puntos calientes* → [Hotspot](H.md#hotspot)

*puntos de control* → [Checkpoint](C.md#checkpoint)

*puntos de historia* → [Story points](S.md#story-points)

*pure function* → [Función pura](F.md#función-pura)

### Pureza

También: función pura, pure

Propiedad de una función o componente que, con las mismas entradas, devuelve siempre lo mismo y no tiene efectos secundarios. React la exige para renderizar correctamente.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### Purga de caché

También: purgar, purge

Borrar a propósito entradas de la caché (por ejemplo, de la CDN tras publicar) para que se sirva el contenido nuevo.

Aparece en: [03 · Caché](../03-backend/09-cache.md)

### Push

También: server push

Que el servidor envíe datos al cliente por iniciativa propia, sin que el cliente pregunte. WebSocket y SSE permiten push.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### Push CDN / Pull CDN

También: pull CDN, push CDN

En una pull CDN, la CDN pide el contenido a tu origen la primera vez que alguien lo solicita; en una push CDN, tú subes el contenido a la CDN de antemano.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*push notification* → [Notificación push](N.md#notificación-push)

### Push protection

También: bloqueo en el push

Función de GitHub que bloquea un push si detecta un secreto en los commits, antes de que llegue al repositorio.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*PUT* → [Método HTTP](M.md#método-http)

### PUT frente a PATCH

También: PUT vs PATCH

`PUT` reemplaza el recurso entero con lo que envías y es idempotente; `PATCH` aplica cambios parciales y no es idempotente por definición.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

### py-spy

Profiler de muestreo para Python que se engancha a un proceso en marcha sin reiniciarlo ni modificar el código.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

*py_webauthn* → [SimpleWebAuthn](S.md#simplewebauthn)

### Pydantic

También: BaseModel

Librería estándar de validación de datos en Python con type hints. FastAPI la usa para validar entradas y generar OpenAPI.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

### PyPI

*Python Package Index* · También: pip

Registro público de paquetes de Python, desde el que instala `pip`.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### pyproject.toml

Archivo estándar de configuración de un proyecto Python: metadatos, dependencias, scripts de consola y configuración de herramientas (linters, tests).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

*pyright* → [Servidor de lenguaje](S.md#servidor-de-lenguaje)

### pytest

El framework de testing más usado en Python. Destaca por sus fixtures para preparar estado y por parametrize para ejecutar un test con una tabla de casos.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### pytest-benchmark

También: vitest bench

Extensiones para escribir benchmarks dentro de la suite de tests: pytest-benchmark en Python y vitest bench en JavaScript/TypeScript.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

*@pytest.mark.parametrize* → [Test parametrizado](T.md#test-parametrizado)

*@pytest.mark.skip* → [Skip](S.md#skip)

### Python

Lenguaje de programación interpretado y de tipado dinámico, muy usado en backend, datos, scripts e IA. Sus anotaciones de tipo son opcionales.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
