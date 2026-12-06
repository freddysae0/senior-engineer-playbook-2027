# Diccionario · N

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*n capas* → [Arquitectura en capas](A.md#arquitectura-en-capas)

*N+1* → [Consulta N+1](C.md#consulta-n1)

### N+1 (redundancia)

También: N+2, N+1 por zona

Tener una (o dos) instancias más de las necesarias para aguantar la carga, de modo que la caída de una no deje el sistema sin capacidad.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*n-tier* → [Arquitectura en capas](A.md#arquitectura-en-capas)

### Namespaces

También: namespace

Mecanismo del kernel de Linux que da a un proceso su propia vista aislada de recursos (procesos, red, ficheros, usuarios). Junto con los cgroups es la base de los contenedores. En Kubernetes, namespace también significa un espacio lógico dentro del clúster.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*NAND* → [Puerta lógica](P.md#puerta-lógica)

### Nand to Tetris

También: nand2tetris

Curso gratuito en el que construyes un ordenador completo desde puertas NAND hasta un sistema operativo sencillo.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Narrowing

También: acotar, estrechamiento de tipos

Proceso por el que TypeScript reduce un tipo amplio a uno concreto según el flujo del código: tras `if (typeof x === "string")`, dentro del bloque `x` es string.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

*narrowing down* → [Acotar](A.md#acotar)

### NAT

*Network Address Translation*

Técnica de los routers que traduce las direcciones IP privadas de una red local a una pública compartida. Muchos dispositivos de este tipo solo dejan pasar bien TCP y UDP.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*native extension* → [Extensión nativa](E.md#extensión-nativa)

*natural key* → [Clave natural](C.md#clave-natural)

*navegante* → [Driver](D.md#driver)

*navigator* → [Driver](D.md#driver)

*navigator.credentials* → [WebAuthn](W.md#webauthn)

### NeetCode

También: NeetCode 150, NeetCode Roadmap

Lista curada de problemas de algoritmos (la más conocida, de 150) organizada por patrones, con vídeo-solución para cada uno. Muy usada para preparar entrevistas.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

### Neo4j

También: base de datos de grafos

Base de datos de grafos más conocida, con su propio lenguaje de consulta (Cypher).

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*Neon* → [Supabase](S.md#supabase)

### Neovim

También: Zed

Editores de código alternativos: Neovim (sucesor de Vim, en terminal) y Zed (editor moderno y rápido). Ambos usan LSP.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*nested layouts* → [Layouts anidados](L.md#layouts-anidados)

### Nested Loop

También: Hash Join, Merge Join

Estrategias de join de un plan: `Nested Loop` recorre una tabla por cada fila de la otra (bien con pocas filas), `Hash Join` construye una tabla hash con una de ellas y `Merge Join` une dos entradas ordenadas.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Nesting nativo

También: CSS nesting, anidación

Anidar reglas CSS dentro de otras (`.card { & .title { ... } }`) directamente en CSS, como en Sass, sin preprocesador.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### NestJS

También: @nestjs/core, Nest

Framework de backend para Node.js en TypeScript, inspirado en Angular, que organiza el código en módulos, controladores (`@Controller`) y servicios con inyección de dependencias.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### .NET

También: dotnet

Plataforma de desarrollo de Microsoft (lenguaje C# principalmente) para aplicaciones web, de escritorio y servicios.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*net/http* → [Go](G.md#go)

*network partition* → [Partición de red](P.md#partición-de-red)

### Network policy

También: network policies, políticas de red

Regla de Kubernetes que limita qué Pods pueden hablar con cuáles por red. Por defecto todo puede hablar con todo.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*networking* → [Redes](R.md#redes)

### never

Tipo de TypeScript que no tiene ningún valor posible. Se usa para comprobar exhaustividad: si llega algo a una variable `never`, es que falta un caso.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

*new Function* → [Eval](E.md#eval)

### News feed

También: feed, timeline

Lista de publicaciones recientes de las cuentas que sigue un usuario. Es el ejemplo canónico de fan-out en escritura frente a fan-out en lectura.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### NewSQL

También: SQL distribuido

Bases de datos que ofrecen SQL y transacciones ACID como una relacional, pero particionan y replican automáticamente entre muchos nodos. Ejemplos: Spanner, CockroachDB, YugabyteDB.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*newtype* → [Tipos branded](T.md#tipos-branded)

*newtypes* → [Tipos branded](T.md#tipos-branded)

### Next.js

También: Next, App Router, next/dynamic, next/image

Meta-framework de React de Vercel, el más usado. Su App Router implementa Server Components, streaming y routing por archivos; en diciembre de 2026 va por la 16.5.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*NFR* → [Requisitos no funcionales](R.md#requisitos-no-funcionales)

### NGINX

Servidor web y proxy inverso muy usado delante de aplicaciones. Su configuración define qué peticiones atiende (`server`), cómo las enruta (`location`) y a dónde las reenvía (`proxy_pass`).

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · HTTP](../03-backend/02-http.md)

*nil* → [Ausencia de valor](A.md#ausencia-de-valor)

### NIST

*National Institute of Standards and Technology*

Instituto de estándares de EE. UU. que publica estándares criptográficos como AES, SHA o ML-KEM.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

### NIST SP 800-63B-4

También: NIST, SP 800-63B

Guía de autenticación del instituto de estándares de EE. UU. (NIST), revisión de 2025: contraseñas largas sin reglas absurdas, comprobación contra listas filtradas, MFA y passkeys.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*nit* → [Conventional Comments](C.md#conventional-comments)

### Nitpick

También: nit, Nit:

Comentario de revisión sobre un detalle menor (un nombre, un espacio) que no bloquea la aprobación.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

### Nivel

También: level, niveles, IC3, IC4, IC5

Escalón de la carrera de ingeniería en una empresa (Junior, Mid, Senior, Staff, Principal), a menudo con códigos como IC4 o E5. Fija tus responsabilidades y tu banda salarial; los títulos no equivalen entre empresas.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md), [10 · El mercado laboral de 2026 con IA](../10-carrera-y-entrevistas/09-mercado-laboral-2026.md)

### Nivel de aislamiento

También: isolation level, aislamiento, read committed, repeatable read, serializable

Configuración de una base de datos que decide cuánto ve una transacción de los cambios de otras simultáneas. De menos a más estricto: read committed, repeatable read y serializable; más estricto significa menos anomalías y más esperas o reintentos.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### Nivel de consistencia (Cassandra)

También: QUORUM, ONE, LOCAL_QUORUM, ALL

Parámetro por consulta en Cassandra/ScyllaDB que fija cuántas réplicas deben responder: `ONE` (una), `QUORUM` (mayoría), `LOCAL_QUORUM` (mayoría en el datacenter local), `ALL` (todas).

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Nivel de log

También: niveles de log, log level, error, info

Gravedad de un mensaje de log (`debug`, `info`, `warn`, `error`). `error` debería reservarse para lo que alguien tiene que mirar.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*nivel medio* → [Mid](M.md#mid)

*nivelación* → [Leveling](L.md#leveling)

*niveles* → [Junior, Mid, Senior](J.md#junior-mid-senior)

### Niveles A, AA y AAA

También: AA, AAA, nivel AA

Niveles de conformidad de WCAG, de menos a más exigente. AA es el objetivo de empresas y leyes; AAA es muy estricto y rara vez se exige entero.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### Niveles de aislamiento

También: isolation levels, Read Uncommitted, Repeatable Read

Cuánto se protegen entre sí las transacciones concurrentes. De menos a más: Read Uncommitted, Read Committed, Repeatable Read y Serializable. Más aislamiento, menos anomalías y más conflictos.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*niveles de severidad* → [Severidad](S.md#severidad)

### NLB

*Network Load Balancer*

Balanceador L4 gestionado de AWS: reparte conexiones TCP/UDP con muy poca latencia.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*no bloqueante* → [Bloqueante](B.md#bloqueante)

*no determinismo* → [Test determinista](T.md#test-determinista)

*no determinista* → [Determinista](D.md#determinista)

*no funcionales* → [Requisitos no funcionales](R.md#requisitos-no-funcionales)

*no idempotente* → [Idempotencia](I.md#idempotencia)

### No objetivos

También: non-goals

Sección de un design doc que deja claro qué no se pretende resolver, para acotar el alcance.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md)

### No repudio

También: non-repudiation

Propiedad de seguridad que impide a alguien negar de forma creíble que realizó una acción, gracias a registros o firmas fiables.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### no-explicit-any

También: no-non-null-assertion

Reglas de typescript-eslint que prohíben usar `any` y el operador `!`. Un PR que las desactiva merece atención.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### No-objetivos

También: non-goals

Sección de un design doc que dice explícitamente qué queda fuera del alcance. Evita discusiones infinitas.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*no-store* → [Cache-Control](C.md#cache-control)

### --no-verify

También: --force

Opciones de git que se saltan los hooks de verificación (`--no-verify`) o fuerzan una operación peligrosa como sobrescribir el historial remoto (`--force`).

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### node --inspect

También: --inspect

Opción de Node.js que abre un puerto de depuración para conectar Chrome DevTools o VS Code y usar breakpoints.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### node-cron

También: setInterval

`node-cron` y `setInterval` ejecutan tareas periódicas dentro del propio proceso Node. Peligroso al escalar: cada réplica las ejecuta.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

### Node.js

También: Node

Entorno para ejecutar JavaScript fuera del navegador, normalmente en servidores. Usa un event loop en un solo hilo con E/S asíncrona.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md)

*NODE_TLS_REJECT_UNAUTHORIZED=0* → [verify=False](V.md#verifyfalse)

### Nodo

También: node, nodos

Cada máquina (física o virtual) de un clúster que ejecuta contenedores.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### Nodo propietario

También: owner node, propietario único

Nodo al que se asigna en exclusiva una entidad con estado (sala, partida, documento); mantiene su estado en memoria y procesa sus eventos en orden.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Nodos virtuales

También: vnodes, virtual nodes

En consistent hashing, cada máquina física ocupa muchos puntos del anillo. Así la carga se reparte mejor y se puede dar más peso a máquinas más grandes.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### #NoEstimates

También: NoEstimates

Movimiento que cuestiona estimar cada tarea y propone partir el trabajo en piezas pequeñas de tamaño parecido y contarlas, usando el throughput histórico para prever.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### noImplicitAny

Opción de TypeScript que da error cuando el compilador no puede inferir un tipo y usaría `any` sin avisar.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Nombre accesible

También: accessible name

Texto con el que una tecnología de asistencia anuncia un elemento: el contenido de un botón, su `<label>` o su `aria-label`.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*nominal typing* → [Tipado nominal](T.md#tipado-nominal)

*non-blocking* → [Bloqueante](B.md#bloqueante)

*non-determinism* → [Determinista](D.md#determinista)

*non-functional requirements* → [Requisitos no funcionales](R.md#requisitos-no-funcionales)

### Non-null assertion

También: operador !, !, aserción non-null

Operador `!` de TypeScript (`user!.name`) que afirma que un valor no es `null` ni `undefined` sin comprobarlo. Si te equivocas, falla en ejecución.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*non-repeatable read* → [Lectura no repetible](L.md#lectura-no-repetible)

*non-root* → [Usuario no root](U.md#usuario-no-root)

*nonce* → [IV](I.md#iv)

*None* → [Ausencia de valor](A.md#ausencia-de-valor)

*noqa* → [eslint-disable](E.md#eslint-disable)

### Normalización

También: normalizar, desnormalización, desnormalizar

Normalizar es guardar cada dato en un solo sitio y relacionarlo con claves; desnormalizar es duplicarlo a propósito para leer más rápido a costa de escrituras más complejas.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Normalización de URL

También: URL normalization

Convertir variantes de una misma URL (mayúsculas, barra final, parámetros reordenados) a una forma canónica para detectar duplicados.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Normalización Unicode

También: NFC, normalizar

Convertir un texto a una forma canónica para que caracteres que se ven iguales tengan los mismos bytes (é precompuesta frente a e + tilde combinante). NFC es la forma más usada; hay que aplicarla antes de comparar.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

*nosniff* → [X-Content-Type-Options](X.md#x-content-type-options)

### NoSQL

También: base de datos NoSQL

Familia de bases de datos que no usan el modelo relacional de tablas y SQL: documentos (MongoDB), clave-valor, columnas o grafos. Suelen dar esquema flexible y escalado horizontal a cambio de menos garantías.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

### NOT IN

También: NOT EXISTS

`NOT IN` en SQL devuelve cero filas si la subconsulta contiene algún `NULL`; `NOT EXISTS` no tiene ese problema y es la alternativa segura.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### NOT NULL

Restricción de base de datos que impide guardar una fila sin valor en esa columna.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### NOT VALID

También: VALIDATE CONSTRAINT

Opción de PostgreSQL para añadir una restricción sin comprobar las filas existentes; se valida después en otro paso que bloquea menos.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*not-null assertion* → [!! (Kotlin)](K.md#-kotlin)

*notación O* → [Complejidad algorítmica](C.md#complejidad-algorítmica)

### Notación O grande

También: O(1), Big O, complejidad, O(n), O(n²), complejidad algorítmica

Forma de expresar cómo crece el tiempo o la memoria de un algoritmo según el tamaño de la entrada. O(n) crece en proporción a n; O(n²), con su cuadrado. En entrevistas te piden la complejidad en tiempo y en espacio.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

### Notas persistentes

También: notas en archivos

Dejar el plan, el progreso o las decisiones de una tarea en un archivo fuera de la conversación, para que el agente las relea en otra sesión o tras compactar sin depender del historial.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### Notificación de eventos

También: event notification

Variante event-driven en la que el evento solo avisa de que algo pasó, con pocos datos; quien lo necesite pide el detalle.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Notificación push

También: push notification, push

Mensaje que un servidor envía a un móvil o navegador aunque la app no esté abierta, a través del servicio del sistema operativo (APNs, FCM).

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*notificación toast* → [Toast](T.md#toast)

### noUncheckedIndexedAccess

Opción de TypeScript que hace que `arr[i]` o `obj[key]` sean `T | undefined`, obligándote a comprobar que el elemento existe.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*novelty effect* → [Efecto novedad](E.md#efecto-novedad)

### npm

*Node Package Manager* · También: npm install, npm ci, npm view, npm audit

Gestor de paquetes y registro público de Node.js. `npm ci` instala exactamente lo del lockfile, `npm view` muestra datos de un paquete y `npm audit` busca vulnerabilidades conocidas.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### npm 12

También: npm approve-scripts, approve-scripts

Versión de npm (verano de 2026) que por defecto ya no ejecuta los scripts de instalación de las dependencias ni resuelve dependencias desde git o URLs, salvo que el proyecto los apruebe con npm approve-scripts.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### npm ci

Comando de npm que instala exactamente lo que dice el lockfile, sin actualizar nada, y falla si no coincide con package.json. Es el que debe usarse en CI.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### npm provenance

También: procedencia de npm

Declaración firmada que vincula un paquete de npm con el repositorio, commit y pipeline de CI que lo publicó.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*npm token* → [Token de publicación](T.md#token-de-publicación)

### npx

Comando de npm que ejecuta un paquete sin instalarlo de forma permanente, por ejemplo `npx shadcn add button`.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

*nube* → [Plataforma cloud](P.md#plataforma-cloud)

*núcleo* → [CPU](C.md#cpu)

*núcleo compartido* → [Shared Kernel](S.md#shared-kernel)

*núcleo del sistema operativo* → [Kernel](K.md#kernel)

### Nueves

También: los nueves, cinco nueves, 11 nueves, 99,9%, tres nueves, cuatro nueves

Forma de hablar de disponibilidad: 99,9% (tres nueves) permite unos 43 minutos de caída al mes; 99,99% (cuatro nueves), unos 4. Cada nueve extra cuesta mucho más que el anterior.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · System design](../06-system-design/README.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### null

También: undefined

Valor que representa "no hay nada". No tratarlo provoca errores en ejecución; los sistemas de tipos modernos obligan a comprobarlo.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

### Nullable

También: NULL, NOT NULL

Columna que admite valores vacíos (NULL). Añadir una columna nullable es seguro; añadir una NOT NULL sin valor por defecto en una tabla de millones de filas puede bloquearla o fallar.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### Nullish coalescing

También: ??, operador ??

Operador `??` de JavaScript: `a ?? b` devuelve `b` solo si `a` es `null` o `undefined`, a diferencia de `||`, que también salta con `0` o `""`.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Number.MAX_SAFE_INTEGER

También: entero seguro

Mayor entero que JavaScript puede representar sin perder precisión: 2⁵³ − 1. Los IDs de 64 bits lo superan y se redondean al parsear JSON.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

*NUMERIC* → [Decimal](D.md#decimal)

### Número de secuencia

También: sequence number, números de secuencia

Contador que TCP asigna a los bytes enviados para que el receptor pueda ordenarlos y detectar lo que falta.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

### Nunjucks

Motor de plantillas para JavaScript (de Mozilla) que genera HTML en el servidor. Lo usa GOV.UK Frontend.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### Nuxt

Meta-framework de Vue con routing por archivos, renderizado en servidor y generación estática. Versión 4 en 2026.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*NVDA* → [Lector de pantalla](L.md#lector-de-pantalla)

### .nvmrc

También: .tool-versions

Archivos que fijan la versión del runtime de un proyecto: `.nvmrc` la de Node (para nvm) y `.tool-versions` la de varias herramientas (para asdf o mise).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

*NX* → [SET NX EX](S.md#set-nx-ex)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
