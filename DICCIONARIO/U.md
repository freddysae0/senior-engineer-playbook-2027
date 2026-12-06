# Diccionario · U

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*ubiquitous language* → [Lenguaje ubicuo](L.md#lenguaje-ubicuo)

### UDP

*User Datagram Protocol*

Protocolo sobre IP sin conexión, sin orden y sin retransmisiones, pero sin esperas. Se usa donde llegar tarde es como no llegar (voz, vídeo, juegos) y como base de QUIC.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · HTTP](../03-backend/02-http.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### UI kit

También: kit de UI

Archivo de diseño (normalmente en Figma) con componentes visuales listos para usar. Si esos componentes no existen igual en código, diseño y producción divergen.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

*UIColor* → [Swift](S.md#swift)

### ulimit

También: ulimit -n

Comando de Unix que muestra o cambia los límites de recursos de un proceso; ulimit -n es el número máximo de descriptores de fichero abiertos.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*última valoración* → [Valoración](V.md#valoración)

### Último momento responsable

También: last responsible moment

Principio Lean de aplazar una decisión hasta justo antes de que no tomarla cueste caro, para decidir con más información.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*umbral* → [Threshold](T.md#threshold)

### Umbral de similitud

También: similarity threshold

Valor mínimo de parecido entre dos embeddings para considerarlos equivalentes, por ejemplo en una caché semántica. Cuanto más alto, menos aciertos pero menos errores.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

*umbrales* → [Threshold](T.md#threshold)

*una responsabilidad* → [Responsabilidad única](R.md#responsabilidad-única)

### Unbounded Consumption

También: consumo sin límites, LLM06

Riesgo de que un sistema con LLM gaste recursos sin control (tokens, dinero, cómputo), por abuso o por un bucle de agente sin límite. Se mitiga con límites de gasto, de iteraciones y de tasa.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*undefined* → [Ausencia de valor](A.md#ausencia-de-valor)

### Unhandled rejection

También: promesa no manejada, rechazo no manejado

Ocurre cuando una promesa falla y nadie la espera con await ni le pone .catch(): el error se pierde o, en Node.js reciente, tumba el proceso.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### unhandledRejection

También: promesa no capturada

Evento de Node.js que se dispara cuando una promesa falla y nadie captura el error. Conviene registrarlo y salir de forma controlada.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*unhappy path* → [Camino triste](C.md#camino-triste)

### Unicode

Estándar que asigna un número (code point) a cada carácter de casi todos los sistemas de escritura, más emojis y símbolos. Es el catálogo; UTF-8 es una forma de guardarlo en bytes.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*unidad desplegable* → [Desplegable](D.md#desplegable)

*unión* → [Tipo unión](T.md#tipo-unión)

### Unión de literales

También: union type, 'primary' | 'secondary'

Tipo de TypeScript que solo admite unos valores concretos: `variant: 'primary' | 'secondary'`. Documenta las opciones y evita valores inventados.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Unión discriminada

También: discriminated union, uniones discriminadas, tagged union

Tipo que puede ser una de varias variantes, distinguidas por un campo común: `type Order = Draft | Paid | Shipped`. El compilador obliga a tratar cada caso.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*union type* → [Tipo unión](T.md#tipo-unión)

*uniones* → [Tipo unión](T.md#tipo-unión)

### UNIQUE

También: unique constraint, índice único

Regla de la base de datos que impide guardar dos filas con el mismo valor en una columna o combinación. Es la defensa más fiable contra duplicados creados por peticiones simultáneas.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Unit of Work

También: unidad de trabajo, UoW

Patrón que registra los cambios de una operación de negocio y los confirma o deshace juntos, normalmente en una transacción. El DbContext de Entity Framework es uno.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*unit test* → [Test unitario](T.md#test-unitario)

*unit tests* → [Test unitario](T.md#test-unitario)

*unitario* → [Test unitario](T.md#test-unitario)

*unittest.mock.patch* → [jest.mock](J.md#jestmock)

### unknown

Tipo de TypeScript para un valor del que no sabes nada: el compilador te obliga a comprobar qué es antes de usarlo. Es la alternativa segura a `any`.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Unknown unknowns

También: incógnitas desconocidas

Problemas que ni sabías que podían ocurrir, por lo que ningún test ni alerta los cubre. La observabilidad sirve para descubrirlos.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

*Unleash* → [LaunchDarkly](L.md#launchdarkly)

*uno a uno* → [1:1](0-9.md#11)

*Unprocessable Entity* → [422 Unprocessable Content](0-9.md#422-unprocessable-content)

### unsafe-inline

También: 'unsafe-inline', 'unsafe-eval'

Valores de CSP que permiten scripts en línea (`'unsafe-inline'`) o `eval` (`'unsafe-eval'`). Su presencia en `script-src` anula buena parte de la protección.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*unstyled* → [Headless](H.md#headless)

### Upcaster

También: upcasters

Función que transforma un evento guardado con un esquema antiguo a la versión actual al leerlo, porque los eventos guardados no se modifican.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*updated_by* → [Campos de auditoría](C.md#campos-de-auditoría)

### Upgrade

También: HTTP upgrade

Mecanismo de HTTP para cambiar una conexión a otro protocolo. WebSocket empieza como una petición HTTP normal que pide el upgrade.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Upgrade (cabecera)

También: Upgrade, Connection

Cabecera con la que el cliente pide cambiar de HTTP a otro protocolo (WebSocket). El proxy debe reenviarla junto con `Connection` o los WebSockets no funcionan.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

*upsert* → [ON CONFLICT DO NOTHING](O.md#on-conflict-do-nothing)

### upstream

También: upstream (NGINX)

En NGINX, bloque de configuración que lista los servidores de destino y el algoritmo de reparto (`least_conn`, `hash`). En general, "upstream" es el servicio al que reenvías la petición.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*uptime* → [Disponibilidad](D.md#disponibilidad)

*URI de redirección* → [Redirect URI](R.md#redirect-uri)

### URL

*Uniform Resource Locator*

Dirección de un recurso en la web, con protocolo, dominio, ruta y parámetros (https://ejemplo.com/ruta?x=1).

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### URL frontier

También: frontera de URLs

Componente de un crawler que guarda las URLs pendientes, con colas por dominio para aplicar cortesía (no saturar un sitio) y prioridades.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### URL javascript:

También: javascript: URL

Enlace cuyo `href` empieza por `javascript:` y ejecuta código al pulsarlo. Poner una URL del usuario en `href` sin validarla abre un XSS.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*URL normalization* → [Normalización de URL](N.md#normalización-de-url)

### URL prefirmada

También: presigned URL, URLs prefirmadas

URL temporal y firmada que permite al cliente subir o descargar un objeto directamente del bucket, sin que los bytes pasen por tus servidores.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*URL shortener* → [Acortador de URLs](A.md#acortador-de-urls)

### use

También: use()

API de React 19 que lee el valor de una promesa o un Context dentro de un componente, suspendiéndolo mientras la promesa se resuelve.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### 'use cache'

También: Cache Components

Directiva de Next.js 16 que marca un componente o función para cachear su resultado. Forma parte del modelo Cache Components.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*use case* → [Caso de uso](C.md#caso-de-uso)

### 'use client'

También: use client

Directiva al inicio de un archivo que marca un componente como de cliente: se envía al navegador y se hidrata. Marca la frontera con los Server Components.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*'use server'* → [Server Functions](S.md#server-functions)

*.use {}* → [try-with-resources](T.md#try-with-resources)

*use** → [Hook](H.md#hook)

*useCallback* → [Memoización](M.md#memoización)

*usecases* → [Caso de uso](C.md#caso-de-uso)

*useDeferredValue* → [startTransition](S.md#starttransition)

### useEffect

Hook de React para ejecutar efectos secundarios tras renderizar. Usarlo con `fetch` + `setState` para datos de servidor provoca condiciones de carrera y datos obsoletos.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*useFakeTimers* → [Fake timers](F.md#fake-timers)

*useMemo* → [Memoización](M.md#memoización)

*useQuery* → [TanStack Query](T.md#tanstack-query)

*user enumeration* → [Enumeración de usuarios](E.md#enumeración-de-usuarios)

*user space* → [Modo kernel](M.md#modo-kernel)

*user story* → [Historia de usuario](H.md#historia-de-usuario)

### :user-invalid

Pseudoclase CSS que marca un campo inválido solo después de que el usuario haya interactuado con él, para no mostrar errores antes de tiempo.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

*uses:* → [Action](A.md#action)

### useState

Hook de React para guardar estado local en un componente; al cambiarlo, el componente se vuelve a renderizar.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

*using* → [try-with-resources](T.md#try-with-resources)

*uso de herramientas* → [Tool use](T.md#tool-use)

### Usuario no root

También: non-root, USER, runAsNonRoot, root

Ejecutar el proceso del contenedor con un usuario sin privilegios en vez de root (administrador). Si alguien compromete la aplicación, tiene mucho menos poder. En el Dockerfile se indica con USER.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Usuario root

También: root, USER

Usuario con todos los permisos del sistema. Ejecutar un contenedor como root amplía el daño de cualquier vulnerabilidad; por eso se usa `USER` para cambiar a uno sin privilegios.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### UTC

*Coordinated Universal Time* · También: Tiempo Universal Coordinado

Tiempo universal coordinado: la referencia horaria mundial, sin horario de verano. Los instantes se guardan en UTC y se convierten a la zona del usuario al mostrarlos.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

*UTC offset* → [Desfase horario](D.md#desfase-horario)

### UTF-16

*Unicode Transformation Format, 16 bits*

Codificación de Unicode con 2 o 4 bytes por carácter. La usan internamente JavaScript, Java y Windows; por eso "👍🏽".length da 4 en JS.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### UTF-8

*Unicode Transformation Format, 8 bits*

Codificación que convierte los code points de Unicode en 1 a 4 bytes. Es compatible con ASCII y es la codificación estándar de la web.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### utf8mb4

Codificación UTF-8 completa de MySQL (hasta 4 bytes por carácter). El utf8 antiguo de MySQL solo admite 3 bytes y no puede guardar emojis.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

*utilidades* → [Clases utilitarias](C.md#clases-utilitarias)

*utility classes* → [Clases utilitarias](C.md#clases-utilitarias)

*utility tree* → [Árbol de utilidad](A.md#árbol-de-utilidad)

*utility types* → [Tipos utilitarios](T.md#tipos-utilitarios)

*utility-first* → [Clases utilitarias](C.md#clases-utilitarias)

### Utilización

También: utilization

Proporción de tiempo que un recurso está ocupado trabajando. En el método USE se mira junto a la saturación y los errores.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### UUID

*Universally Unique Identifier* · También: UUIDs, UUID v4, gen_random_uuid, uuid4

Identificador de 128 bits prácticamente único sin coordinarse con nadie (`550e8400-e29b-...`). El v4 es aleatorio. Más difícil de adivinar que un número, pero no sustituye a comprobar permisos.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### UUID v7

También: uuidv7()

Versión de UUID ordenada por tiempo. Como clave primaria inserta en orden en el índice B-tree y evita la dispersión de los UUID v4 aleatorios. Postgres 18 trae `uuidv7()` nativo.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*UX writing* → [Microcopy](M.md#microcopy)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
