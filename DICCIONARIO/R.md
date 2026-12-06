# Diccionario · R

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

### RabbitMQ

Broker de mensajes de código abierto con colas, enrutado flexible y confirmaciones. Recomienda quorum queues para durabilidad y también ofrece streams tipo log.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*race condition* → [Condición de carrera](C.md#condición-de-carrera)

*races* → [Condición de carrera](C.md#condición-de-carrera)

*Radar* → [Technology Radar](T.md#technology-radar)

*radar de Thoughtworks* → [Technology Radar](T.md#technology-radar)

### Radio de explosión

También: blast radius

Alcance del daño que puede causar un fallo o un compromiso. El mínimo privilegio y los despliegues canary sirven para reducirlo.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Radio de impacto

También: blast radius

Cuánto daño puede causar un cambio o un fallo: a cuántos usuarios, servicios o datos afecta.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Radix Primitives

También: Radix, @radix-ui

Librería de componentes React headless con API por partes (`Dialog.Root`, `Dialog.Trigger`, `Dialog.Content`). Fue la base histórica de shadcn/ui.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Raft

Algoritmo de consenso que elige un líder por mandatos (terms); el líder replica un log de operaciones y una entrada se confirma cuando la tiene la mayoría. Con 2f+1 nodos tolera f fallos. Lo usan etcd, Consul y KRaft.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md), [06 · System design](../06-system-design/README.md)

### RAG

*Retrieval-Augmented Generation* · También: generación aumentada por recuperación

Arquitectura en la que, antes de llamar al modelo, buscas los fragmentos relevantes de tus propios datos y se los pasas en el prompt como contexto. Es la opción por defecto para preguntas sobre datos privados o cambiantes.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [06 · System design](../06-system-design/README.md)

### Rails

También: Ruby on Rails

Framework web de Ruby basado en MVC y convenciones.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*rainbow tables* → [Tablas precalculadas](T.md#tablas-precalculadas)

### Raíz de agregado

También: aggregate root, raíz

La entidad principal de un agregado y única puerta de entrada: el resto del código llama a sus métodos (`order.addLine()`) en vez de tocar sus piezas internas, así no puede saltarse las reglas.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*raíz de composición* → [Composition root](C.md#composition-root)

*raíz de confianza* → [Autoridad de certificación](A.md#autoridad-de-certificación)

### RAM

*Random Access Memory* · También: memoria principal, memoria

Memoria principal del ordenador, donde viven los programas y datos en uso. Es rápida comparada con el disco, pero unas 100 veces más lenta que la caché L1 de la CPU.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Rama

También: branch, ramas, ramificar

Línea de desarrollo independiente dentro de un repositorio Git. Cada agente o tarea suele trabajar en su rama y luego se fusiona con la principal mediante un PR.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*rama de feature* → [Feature branch](F.md#feature-branch)

*rama main* → [main](M.md#main)

*rama principal* → [main](M.md#main)

*randomized controlled trial* → [Ensayo controlado aleatorizado](E.md#ensayo-controlado-aleatorizado)

*range partitioning* → [Particionado por rango](P.md#particionado-por-rango)

*range-diff* → [git range-diff](G.md#git-range-diff)

*rango caret* → [^ (caret)](C.md#-caret)

*rango salarial* → [Banda salarial](B.md#banda-salarial)

### Ranking

También: ordenación por relevancia

Ordenar elementos (posts de un feed, resultados de búsqueda) por relevancia en lugar de por fecha. Tiene su propio coste de cálculo.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

*ranking de jugadores* → [Leaderboard](L.md#leaderboard)

### Rate limiting

También: limitación de tasa, rate limit, rate limiter, limitador de tasa, límite de tasa, limitación de ritmo, límite de ritmo, límite de peticiones

Limitar cuántas peticiones acepta un cliente (usuario, API key, IP) en un periodo. Protege de abusos, reparte la capacidad de forma justa y responde `429` al superar el límite.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### RateLimit (cabeceras)

También: RateLimit-*, RateLimit headers

Cabeceras que informan al cliente de su límite, cuántas peticiones le quedan y cuándo se reinicia. Hay un borrador del IETF para estandarizarlas.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*RateLimit-** → [Cabeceras RateLimit](C.md#cabeceras-ratelimit)

*ratio de contraste* → [Contraste](C.md#contraste)

### Raw body

También: cuerpo crudo, express.raw

El cuerpo de la petición tal como llegó, en bytes, antes de parsearlo. La firma de un webhook se calcula sobre él; si lo parseas y lo vuelves a serializar, la verificación falla.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

*raw()* → [ORM](O.md#orm)

*razonar en voz alta* → [Pensar en voz alta](P.md#pensar-en-voz-alta)

### RBAC

*Role-Based Access Control* · También: permisos por rol

Control de acceso basado en roles: los permisos se asignan a roles y los roles a usuarios o servicios. Lo usan Kubernetes, Azure y muchas aplicaciones.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*RCA* → [Causa raíz](C.md#causa-raíz)

*RCE* → [Ejecución remota de código](E.md#ejecución-remota-de-código)

*RCT* → [Ensayo controlado aleatorizado](E.md#ensayo-controlado-aleatorizado)

*RDS* → [Base de datos gestionada](B.md#base-de-datos-gestionada)

*RDS Proxy* → [PgBouncer](P.md#pgbouncer)

### RE2

Motor de expresiones regulares de Google que garantiza tiempo lineal porque no usa backtracking; Go lo usa por diseño. A cambio, no admite algunas funciones como las referencias hacia atrás.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### React

También: React 19.3

Librería de Meta para construir interfaces con componentes, la más usada. React 19.3 (septiembre de 2026) es la vigente, con Server Components, Actions, `use`, React Compiler y View Transitions; desde 2026 la gobierna la React Foundation.

Aparece en: [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md)

### React Aria

También: react-aria-components, React Spectrum

Librería de Adobe con hooks y componentes headless que tiene el soporte de accesibilidad e internacionalización más completo. Es la base de React Spectrum, el design system de Adobe.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### React Compiler

Compilador de React que memoiza automáticamente componentes y valores, reduciendo la necesidad de `useMemo`, `useCallback` y `memo` manuales. Exige respetar las reglas de React (pureza, no mutar props ni estado).

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*React Context* → [Context](C.md#context)

### React Foundation

Fundación bajo la Linux Foundation que gobierna React desde 2026, en lugar de Meta en solitario.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### React Native

Framework para crear apps móviles nativas con React y JavaScript. No usa CSS del navegador, por eso consume tokens como constantes JS.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md)

*React Query* → [TanStack Query](T.md#tanstack-query)

### React Router

También: Remix

Router más usado en React, con modo librería y modo framework (loaders, actions, SSR). La versión 8 (2026) continúa Remix 2; Remix 3 es un proyecto nuevo que se aleja de React.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*React.lazy* → [import() dinámico](I.md#import-dinámico)

*reactividad de grano fino* → [Señal](S.md#señal)

### Read Committed

Nivel de aislamiento por defecto en Postgres: cada sentencia ve lo confirmado al empezar, así que dos lecturas en la misma transacción pueden dar resultados distintos y es posible perder actualizaciones.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Read model

También: modelo de lectura, read models, proyección, projection, projections

Vista de datos preparada solo para consultas, a menudo desnormalizada y alimentada por eventos. Se usa en CQRS y event sourcing.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Read repair

También: reparación en lectura

Mecanismo de las bases sin líder: al leer de varias réplicas y detectar que alguna tiene un valor viejo, se le escribe el valor actual.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*Read Uncommitted* → [Niveles de aislamiento](N.md#niveles-de-aislamiento)

*read-modify-write* → [Leer-modificar-escribir](L.md#leer-modificar-escribir)

*read-write lock* → [Lock de lectura/escritura](L.md#lock-de-lecturaescritura)

### Read-your-writes

También: leer tus escrituras, read-after-write

Garantía de que un usuario siempre ve sus propias escrituras, aunque otros vean datos viejos. Se consigue, por ejemplo, leyendo del líder durante unos segundos tras escribir.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · System design](../06-system-design/README.md)

### Readiness

También: readiness probe

Comprobación de que una instancia puede recibir tráfico. Si falla, se saca de la rotación sin reiniciarla; por ejemplo, mientras calienta cachés o si no llega a la base de datos.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### Readiness probe

También: readinessProbe, sonda de disponibilidad

Comprobación periódica que decide si un Pod está listo para recibir tráfico. Sin ella, el Service envía peticiones a Pods que aún están arrancando y cada despliegue produce errores.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### README

También: README.md

Archivo de texto en la raíz de un repositorio que explica qué es el proyecto, cómo ejecutarlo y, idealmente, las decisiones y trade-offs tomados.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### README-Driven Development

También: Readme Driven Development, RDD

Escribir primero el README de una librería o herramienta como si ya existiera y usarlo para decidir su interfaz. Lo popularizó Tom Preston-Werner en 2010.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*readOnlyRootFilesystem* → [securityContext](S.md#securitycontext)

*/ready* → [Health check](H.md#health-check)

### RealWorld

También: gothinkster/realworld

Proyecto que implementa la misma aplicación (un clon de Medium) en decenas de frontends y backends, para comparar lenguajes y arquitecturas.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### Reanudación por delta

También: delta, resume

Al reconectar, el cliente envía el último evento que vio y recibe solo lo que se perdió, en lugar del estado completo.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### ReBAC

*Relationship-Based Access Control*

Modelo de autorización que decide por relaciones en un grafo ('puede editar si es miembro de un equipo propietario de la carpeta'). Es el de Google Drive y el sistema Zanzibar.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Rebalanceo

También: rebalancing, re-particionar, resharding

Mover datos entre nodos cuando se añaden o quitan máquinas o la carga queda desigual. En producción es una migración seria.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*rebanada vertical* → [Vertical Slice Architecture](V.md#vertical-slice-architecture)

### Rebase

También: git rebase, git rebase --abort

Operación de Git que reaplica tus commits uno a uno sobre otra rama, creando commits nuevos: historia lineal pero reescrita. No se hace sobre commits que otros ya tienen; git rebase --abort lo cancela.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### recall@k

Métrica de recuperación: proporción de veces en que el documento correcto aparece entre los k primeros resultados. Es lo primero que se mide cuando un RAG responde mal.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*rechazo no manejado* → [Unhandled rejection](U.md#unhandled-rejection)

*recolección de basura* → [GC](G.md#gc)

*recolector de basura* → [GC](G.md#gc)

*reconciliation* → [Conciliación](C.md#conciliación)

### Reconexión masiva

También: reconnection storm, reconexión simultánea

Cuando cae un nodo o se despliega, todos sus clientes intentan reconectar a la vez: un thundering herd de conexiones que puede tumbar a los demás nodos. Se mitiga con backoff con jitter y admisión gradual.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · System design](../06-system-design/README.md)

### record

También: records

Tipo de Java y C# para declarar clases de datos inmutables con igualdad por valor en una línea. Útil para value objects.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Record (Java)

También: record, data class, @dataclass, TypedDict

Clases pensadas solo para llevar datos: `record` en Java, `data class` en Kotlin, `@dataclass` y `TypedDict` en Python. Generan igualdad y constructor automáticamente.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*recorrido completo* → [Seq Scan](S.md#seq-scan)

*recorrido de directorios* → [Path traversal](P.md#path-traversal)

### Recorrido in-order

También: in-order, inorden

Forma de recorrer un árbol binario visitando subárbol izquierdo, nodo y subárbol derecho. En un BST válido devuelve las claves ordenadas.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Recruiter

También: reclutador, reclutadora, técnico de selección

Persona de selección que busca candidatos, hace la primera llamada y lleva el proceso hasta la oferta. Casi nunca es técnica: comprueba encaje, motivación, disponibilidad y expectativas económicas.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

*recuperación contextual* → [Contextual retrieval](C.md#contextual-retrieval)

### Recuperación justo a tiempo

También: just-in-time retrieval

Estrategia en la que el agente no carga toda la información al principio, sino que la busca (leyendo archivos, ejecutando comandos) en el momento en que la necesita, para no llenar la ventana de contexto.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### Recursión

También: recursividad, función recursiva, caso base

Técnica en la que una función se llama a sí misma sobre un problema más pequeño hasta llegar a un caso base que se resuelve directamente. Natural para datos anidados, pero cada llamada ocupa memoria en la pila.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Recursión de cola

También: tail recursion, optimización de llamada de cola, tail call

Recursión en la que la llamada recursiva es lo último que hace la función. Algunos lenguajes la convierten en un bucle sin gastar pila; Python y casi todos los motores de JS no lo hacen.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### Recurso

También: resource, sub-recurso

En REST, cada 'cosa' que expone la API, identificada por una URL (`/orders/42`). Una acción que no encaja en CRUD puede modelarse como sub-recurso (`/orders/42/cancellation`).

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

*RED* → [Método RED](M.md#método-red)

### Red flag

También: bandera roja, señal de alarma

Señal muy negativa que puede vetar una candidatura por sí sola, como culpar a otros, mentir o no asumir responsabilidad.

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md)

*red privada* → [VPC](V.md#vpc)

*red-black tree* → [Árbol rojo-negro](A.md#árbol-rojo-negro)

### Red-green-refactor

También: rojo-verde-refactor

El ciclo de TDD: rojo, escribes un test pequeño que falla; verde, el código mínimo para que pase; refactor, mejoras el diseño sin cambiar el comportamiento. Se repite en ciclos de minutos.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Redes

También: networking

Cómo se comunican los ordenadores: IP, TCP, DNS, puertos, HTTP. Base para entender latencias, timeouts y fallos entre servicios.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md)

*redimensionado* → [Factor de carga](F.md#factor-de-carga)

### Redirección

También: >, >>, 2>&1

Enviar la salida de un comando a un fichero en lugar de a la pantalla: > sobrescribe, >> añade al final y 2>&1 junta la salida de error con la normal.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Redirección 301 / 302

También: 301, 302, redirect

Códigos HTTP de redirección: 301 es permanente (el navegador la cachea y no vuelve a preguntar) y 302 es temporal (cada visita pasa por tu servidor, lo que permite contar clics).

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Redirect URI

También: URI de redirección, callback

URL de tu app a la que el proveedor OAuth devuelve al usuario con el código. Debe estar registrada de forma exacta para que nadie desvíe el código a otra web.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Redis

Almacén clave-valor en memoria, muy rápido (del orden de 100.000 operaciones/s por nodo), con estructuras como sorted sets, contadores y pub/sub. Se usa como caché, rate limiter, cola o leaderboard. Desde Redis 8 vuelve a tener licencia open source (AGPL).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Redes](../02-fundamentos/06-redes.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Redis GEO

También: GEOADD, GEOSEARCH

Comandos de Redis para guardar coordenadas y buscar elementos dentro de un radio, implementados sobre sorted sets con geohash.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*Redis pub/sub* → [Pub/sub](P.md#pubsub)

### Redis Streams

También: XADD, XREADGROUP

Estructura de Redis que funciona como log de eventos persistente con grupos de consumidores (`XADD` para escribir, `XREADGROUP` para leer).

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*redis-py* → [ioredis](I.md#ioredis)

*RedisStore* → [Almacén de sesiones compartido](A.md#almacén-de-sesiones-compartido)

### ReDoS

*Regular expression Denial of Service*

Ataque que envía un texto diseñado para que una regex con backtracking excesivo tarde muchísimo, bloqueando la CPU del servidor.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Redpanda

Plataforma de streaming compatible con la API de Kafka, escrita en C++ y sin ZooKeeper ni JVM.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Redrive

También: redrive policy, reinyectar

Volver a meter en la cola principal los mensajes de una DLQ, normalmente tras corregir el bug que los hacía fallar.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

*reducción del caso* → [Shrinking](S.md#shrinking)

*reduce* → [map, filter, reduce](M.md#map-filter-reduce)

### Reducer

También: reductor

Función pura `aplicar(estado, evento) → nuevo estado`. Aplicándola a cada evento en orden se reconstruye el estado, como en event sourcing.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Redundancia

También: redundancy

Tener copias de un componente para que, si uno falla, otro siga funcionando. Es la primera respuesta a "¿qué pasa si se cae esto?".

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · System design](../06-system-design/README.md)

### Redux

Librería de estado global con un store único y cambios mediante acciones. No es el sitio para datos del servidor.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*reemplazo* → [forces replacement](F.md#forces-replacement)

### Reescritura

También: rewrite, reescribir

Sustituir de golpe la implementación de un sistema por una nueva. A diferencia del refactoring, suele perder comportamientos que nadie había documentado.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Reescritura big bang

También: big bang

Reemplazar un sistema entero de una vez. Suele fallar porque tarda más de lo previsto y el valor llega al final o nunca.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### $ref

También: JSON Pointer

En DTCG, forma de apuntar a una parte concreta del valor de otro token usando JSON Pointer, una sintaxis estándar de rutas dentro de un JSON (`/color/blue/600`).

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*ref* → [Vue](V.md#vue)

### Refactor

También: refactorizar, refactorización

Cambio en la estructura del código que no cambia su comportamiento observable, hecho en pasos pequeños y verificables. Un PR de refactor no debería cambiar las aserciones de los tests.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

*reference* → [Alias](A.md#alias)

*reference tokens* → [Token primitivo](T.md#token-primitivo)

*referencia* → [Alias](A.md#alias)

### Referido

También: referral, referidos, recomendación interna

Recomendación de alguien de dentro de la empresa que hace llegar tu CV directamente a un recruiter. Es la forma más eficaz de saltarte el primer filtro.

Aparece en: [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### Reflexión

También: reflection

Capacidad de un programa de inspeccionar y llamar a su propio código en tiempo de ejecución (por ejemplo, llamar a un método por su nombre en un string). El LSP no puede seguir esas llamadas.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*reflog* → [git reflog](G.md#git-reflog)

*reflow* → [Layout](L.md#layout)

### Refresco anticipado

También: probabilistic early expiration, expiración probabilística

Recalcular una entrada de caché un poco antes de que caduque, con cierta probabilidad, para que no caduque de golpe con mucho tráfico.

Aparece en: [03 · Caché](../03-backend/09-cache.md)

### Refresh

También: refresh grants

Nuevas concesiones anuales de equity que algunas empresas dan según el desempeño, para que tu compensación no caiga cuando termina el vesting inicial.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

### Refresh token

También: token de refresco, refresh tokens

Token de larga duración que sirve para obtener nuevos tokens de acceso de vida corta sin volver a iniciar sesión. Debe poder revocarse.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*regex* → [Expresión regular](E.md#expresión-regular)

### Regex catastrófica

También: catastrophic backtracking, ReDoS

Expresión regular que, con ciertas entradas, tarda un tiempo exponencial porque prueba combinaciones sin fin. En un servidor de un solo hilo puede congelarlo todo.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### regex101

Web que explica cada parte de una expresión regular y la prueba contra ejemplos con el motor que elijas.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*regexp* → [Expresión regular](E.md#expresión-regular)

### Región

También: regiones

Zona geográfica donde un proveedor cloud tiene centros de datos (por ejemplo, eu-west-1 en Irlanda). Elegirla afecta a latencia, coste y cumplimiento legal.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

*región viva* → [aria-live](A.md#aria-live)

### Registro A

También: A record, registro AAAA, AAAA

Registro DNS que asocia un nombre a una dirección IPv4. El registro AAAA hace lo mismo con una dirección IPv6.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

*registro CNAME* → [CNAME](C.md#cname)

### Registro con lista de permitidos

También: proxy de paquetes, allowlist

Registro o proxy interno de paquetes que solo deja instalar dependencias aprobadas, para que nadie (ni un agente) meta un paquete desconocido.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

*registro de cambios* → [Changelog](C.md#changelog)

### Registro de contenedores

También: container registry, registry

Servidor donde se guardan y descargan imágenes de contenedor, como Docker Hub, GitHub Container Registry o el de tu nube.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*registro de decisión* → [ADR](A.md#adr)

*registro de esquemas* → [Schema registry](S.md#schema-registry)

*registro de eventos* → [Log de eventos](L.md#log-de-eventos)

### Registro DNS

También: A, AAAA, CNAME, MX, TXT

Entrada de la configuración DNS de un dominio. A apunta a una IPv4, AAAA a una IPv6, CNAME es un alias de otro nombre, MX indica los servidores de correo y TXT guarda texto para verificaciones.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

### Registro interno de paquetes

También: registro interno, private registry

Repositorio de paquetes controlado por la empresa, que solo ofrece dependencias revisadas. Reduce el riesgo de instalar paquetes maliciosos.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### Registro privado

También: private registry, registro proxy

Servidor de paquetes propio de la empresa, o un proxy delante del público, que controla qué paquetes y versiones se pueden instalar.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Registro TXT

También: TXT record, TXT

Registro DNS que guarda texto libre. Se usa para verificar que un dominio es tuyo o para configurar el correo (SPF, DKIM).

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

*registros* → [Logs](L.md#logs)

### Registry

También: registro

En shadcn/ui, sistema para publicar componentes en el mismo formato y que otros los copien con la CLI. Una empresa puede montar un registry interno para centralizar sus componentes.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Regla de dependencia

También: dependency rule

Norma de clean architecture: el código solo puede depender de círculos más internos; el dominio no sabe nada de frameworks ni bases de datos.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Regla de lint

También: regla de análisis estático

Regla automática de un linter o herramienta de análisis estático que detecta un patrón concreto en el código. Añadir una tras un bug impide que esa familia de errores vuelva a entrar.

Aparece en: [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### Regla de tres

También: rule of three

Heurística de no crear una abstracción hasta que el mismo patrón aparezca por tercera vez, para no generalizar a partir de casos imaginados.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [04 · Principios de diseño](../04-arquitectura/01-principios.md)

*reglas de lint* → [Linter](L.md#linter)

*reglas de permisos* → [Permisos](P.md#permisos)

*regresión* → [Test de regresión](T.md#test-de-regresión)

### Regresión visual

También: visual regression testing, testing visual, pruebas visuales

Pruebas que comparan capturas de pantalla con una versión aprobada y marcan las diferencias de píxeles. Atrapan cambios de tokens o CSS que no rompen tests unitarios.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*regression eval* → [Eval de regresión](E.md#eval-de-regresión)

*regression evals* → [Evals de regresión](E.md#evals-de-regresión)

*regression test* → [Test de regresión](T.md#test-de-regresión)

### Reintento

También: retry, reintentos, retries, reintentar

Volver a enviar una petición que falló, normalmente por un error temporal (timeout, 503). Debe limitarse y combinarse con backoff e idempotencia para no empeorar el problema ni duplicar operaciones.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

*rejectUnauthorized: false* → [verify=False](V.md#verifyfalse)

*relacional* → [Base de datos relacional](B.md#base-de-datos-relacional)

### Relay

También: poller, message relay

Proceso que lee periódicamente la tabla outbox y publica en el broker los eventos pendientes.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Release

También: versión, lanzamiento

Publicación de una versión nueva de un software, con su número de versión y sus cambios.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### Release candidate

También: RC

Versión casi final de un software, publicada para pruebas antes de declararla estable.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### Release toggle

También: release toggles

Tipo de feature flag de vida corta para ocultar trabajo a medias en producción.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*release-please* → [semantic-release](S.md#semantic-release)

*Reliability pillar* → [Well-Architected Framework](W.md#well-architected-framework)

*rellenar por lotes* → [Backfill](B.md#backfill)

*relleno de credenciales* → [Credential stuffing](C.md#credential-stuffing)

*relleno de datos* → [Backfill](B.md#backfill)

*reloj de generación* → [Generation clock](G.md#generation-clock)

### Relojes lógicos

También: relojes de Lamport, Lamport clocks

Contadores que ordenan eventos en un sistema distribuido según su causalidad, sin depender de la hora real de cada máquina, que nunca está perfectamente sincronizada.

Aparece en: [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

*relojes vectoriales* → [Vector clocks](V.md#vector-clocks)

*reminders* → [Alarms (Durable Objects)](A.md#alarms-durable-objects)

*reminders (Orleans)* → [Alarms (Durable Objects)](A.md#alarms-durable-objects)

### Remix

Framework full-stack de React centrado en rutas de servidor.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*remote* → [Shell y remotes](S.md#shell-y-remotes)

*remote backend* → [Backend remoto](B.md#backend-remoto)

*remote code execution* → [Ejecución remota de código](E.md#ejecución-remota-de-código)

*remote state* → [Estado remoto](E.md#estado-remoto)

*remotes* → [Shell y remotes](S.md#shell-y-remotes)

*remoto* → [Trabajo híbrido](T.md#trabajo-híbrido)

*RENAME* → [ALTER TABLE](A.md#alter-table)

### Rename symbol

También: renombrar símbolo

Refactoring automático del editor que cambia el nombre de una variable o función en todos sus usos reales a la vez.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Rename Variable

También: renombrar variable

Refactoring: cambiar el nombre de una variable por uno que diga mejor lo que contiene.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*render (prop)* → [asChild](A.md#aschild)

*render tree* → [Árbol de renderizado](A.md#árbol-de-renderizado)

*renderizado en cliente* → [CSR](C.md#csr)

*renderizado en servidor* → [SSR](S.md#ssr)

### Rendezvous hashing

También: highest random weight, HRW

Alternativa al consistent hashing sin anillo: para cada clave se calcula una puntuación con cada nodo y se elige el de mayor puntuación.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*rendimiento* → [Throughput](T.md#throughput)

*rendimiento de entrega* → [Throughput](T.md#throughput)

### Renombrado atómico

También: rename atómico, escribir y renombrar

Técnica para actualizar un fichero sin dejarlo a medias: escribes uno temporal y lo renombras sobre el original. El renombrado es atómico dentro del mismo sistema de ficheros.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*Renovate* → [Dependabot](D.md#dependabot)

*repeatable read* → [Nivel de aislamiento](N.md#nivel-de-aislamiento)

### Repeated Switches

También: switch repetido

Code smell: el mismo `switch` sobre un tipo repetido en varios archivos; añadir un caso obliga a encontrarlos todos.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*repintado* → [Paint](P.md#paint)

*replace* → [forces replacement](F.md#forces-replacement)

### Replace Conditional with Polymorphism

Refactoring: sustituir un `switch` o cadena de `if` sobre un tipo por clases distintas que implementan el mismo método, cada una con su comportamiento.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Replace Primitive with Object

Refactoring: sustituir un tipo básico (un `string` para el email, un `number` para el dinero) por un tipo propio con sus reglas.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Replay attack

También: ataque de repetición

Reenviar una petición legítima capturada para que se ejecute otra vez. Se evita rechazando marcas de tiempo antiguas y deduplicando por id.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

### Réplica

También: réplicas, replicación, replication

Cada copia idéntica de un Pod o instancia de un servicio que corre a la vez. Tener varias da capacidad y tolerancia a fallos.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md)

*réplica de la app* → [Instancia](I.md#instancia)

### Réplica de lectura

También: read replica, réplicas de lectura

Copia de la base de datos que solo atiende lecturas, para descargar al líder. Suele ir con algo de retraso.

Aparece en: [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · System design](../06-system-design/README.md)

### Replicación sin líder

También: leaderless, sin líder, estilo Dynamo

Modelo en el que el cliente escribe y lee en varios nodos a la vez y usa quórums para decidir qué valor es válido. Lo usan Cassandra, ScyllaDB y Riak.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · System design](../06-system-design/README.md)

### Replicación síncrona y asíncrona

También: síncrona, asíncrona, synchronous replication, asynchronous replication

Síncrona: el líder espera a que la réplica confirme (no pierdes datos, pero sube la latencia). Asíncrona: no espera (rápida, pero si cae el líder pierdes lo no replicado).

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [06 · System design](../06-system-design/README.md)

*replicated log* → [Log replicado](L.md#log-replicado)

*replication lag* → [Lag de replicación](L.md#lag-de-replicación)

*Report-Only* → [Content-Security-Policy-Report-Only](C.md#content-security-policy-report-only)

*repos/* → [Patrón repositorio](P.md#patrón-repositorio)

### Repositorio

También: repo, repos, repository, repositorios, patrón Repository

Patrón y capa que encapsula el acceso a datos: el servicio pide 'dame el pedido 42' y el repositorio sabe cómo obtenerlo de la base de datos u otra fuente.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*repositorio (capa)* → [Patrón repositorio](P.md#patrón-repositorio)

*repository* → [Patrón repositorio](P.md#patrón-repositorio)

*Repudiation* → [STRIDE](S.md#stride)

### Reqnroll

Herramienta de BDD para .NET, sucesora comunitaria de SpecFlow, que ejecuta escenarios Gherkin.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md)

*request* → [Petición HTTP](P.md#petición-http)

### Request coalescing

También: single-flight, coalescing, agrupar peticiones

Agrupar peticiones idénticas que están en vuelo para que solo una llegue al almacenamiento y el resto espere su resultado. Protege contra hot keys y cache stampedes.

Aparece en: [03 · Caché](../03-backend/09-cache.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

### Request ID

También: requestId, trace id, id de petición, id de correlación, identificador de petición, correlation ID

Identificador único asignado a cada petición, que se registra en logs y a veces se devuelve al cliente en una cabecera para que soporte pueda buscarla.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

*request_id* → [Trace ID](T.md#trace-id)

### requestAnimationFrame

También: rAF

Función que ejecuta código justo antes del siguiente pintado del navegador. Es el sitio adecuado para trabajo visual y animaciones con JavaScript.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

### Requests y limits

También: resources, requests, limits, límites de recursos

En Kubernetes, requests es la CPU y memoria que un contenedor reserva (el planificador lo usa para colocarlo); limits es el máximo que puede usar. Sin límite de memoria, una fuga puede tumbar el nodo.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*require-trusted-types-for* → [Trusted Types](T.md#trusted-types)

### Requirements-first

También: design-first

Las dos variantes de spec de Kiro: requirements-first va de requisitos a diseño y tareas; design-first empieza por el diseño, útil con requisitos no funcionales estrictos o al portar un diseño existente.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### Requisitos funcionales

También: functional requirements

Lo que el sistema tiene que hacer, contado como acciones del usuario: "acortar una URL", "ver mi feed". Son el punto de partida del diseño de alto nivel.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · System design](../06-system-design/README.md)

### Requisitos funcionales y no funcionales

También: requisitos funcionales, requisitos no funcionales, functional requirements, non-functional requirements

Los funcionales dicen qué hace el sistema (enviar notificaciones); los no funcionales, cómo de bien debe hacerlo (latencia, disponibilidad, volumen, consistencia). Son el primer paso de un system design.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

### Requisitos no funcionales

También: non-functional requirements, NFR, no funcionales

Cómo de bien tiene que funcionar el sistema: disponibilidad, latencia, consistencia, escala, durabilidad, coste. Solo sirven con número, por ejemplo "p99 de lectura < 200 ms con 10.000 QPS".

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · System design](../06-system-design/README.md)

### Reranker

También: reranking, rerankear

Modelo que reordena los fragmentos recuperados por una primera búsqueda según su relevancia real para la pregunta, para pasar al LLM solo los mejores.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

### Reranking

También: reordenación

Paso que reordena los documentos recuperados con un modelo más preciso para quedarse con los más relevantes antes de pasarlos al LLM.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*res.json()* → [fetch](F.md#fetch)

### reserved

Palabra clave de Protobuf que marca números o nombres de campos borrados para que nadie los reutilice y rompa a clientes antiguos.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

*reset* → [git reset --hard](G.md#git-reset---hard)

### Resilience4j

Librería Java de tolerancia a fallos con circuit breaker, retry, bulkhead y rate limiter.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Resolvedor recursivo

También: resolver, resolvedor DNS, servidor autoritativo, servidores raíz

Servidor DNS que busca la respuesta por ti preguntando a los servidores raíz, luego a los del dominio de primer nivel (.com) y por último a los autoritativos, que tienen el dato real.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

### Resolver (GraphQL)

También: resolver, resolvers

En GraphQL, la función que obtiene el valor de un campo concreto. Si cada resolver consulta la base de datos por separado, aparece el N+1.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### Resolver (módulo DTCG)

También: resolver, .resolver.json, sets, modifiers, contexts, resolutionOrder

Módulo de DTCG que estandariza cómo combinar conjuntos de tokens para temas y modos. Un archivo `.resolver.json` declara sets base, modifiers con contexts (como `theme: light | dark`) y un `resolutionOrder` que fija el orden de fusión.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### Resolver DNS

También: resolver, resolutor

Servidor al que tu equipo pregunta por un nombre de dominio. Consulta a los servidores raíz, a los del dominio de primer nivel y al autoritativo, y guarda la respuesta en caché.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### Responsabilidad única

También: una responsabilidad, single responsibility

Idea de que una función o clase debe tener un solo motivo para cambiar, en vez de mezclar varias tareas.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Responsive

También: diseño responsive, responsivo

Que una interfaz se adapte a distintos tamaños de pantalla. Se consigue con media queries, container queries y layouts flexibles.

Aparece en: [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*respuesta de reserva* → [Fallback](F.md#fallback)

### REST

*Representational State Transfer* · También: RESTful, API REST

Estilo de API sobre HTTP que expone recursos (sustantivos como `/orders/42`) y usa los métodos HTTP como verbos y los códigos de estado para el resultado.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md)

*@RestController* → [Spring Boot](S.md#spring-boot)

### Restricción

También: constraint, restricciones

Regla que la base de datos impone a los datos (única, no nula, clave foránea, CHECK) y que rechaza cualquier escritura que la incumpla.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*restricción CHECK* → [CHECK](C.md#check)

*restricciones* → [CHECK](C.md#check)

### Result

También: Result<T, E>, Either, Result/Either

Tipo que representa "éxito con un valor o error con un motivo", usado en lugar de excepciones para errores esperados. Obliga a quien llama a gestionar el error.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*Result<T>* → [Genérico](G.md#genérico)

*resultados sobre entregables* → [Outcome over output](O.md#outcome-over-output)

### Resumability

También: reanudabilidad

En lugar de hidratar, el servidor serializa estado y manejadores en el HTML y el cliente reanuda la ejecución descargando el código de un manejador solo cuando el usuario interactúa. Qwik es el ejemplo principal.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*resume* → [CV orientado a impacto](C.md#cv-orientado-a-impacto)

### Retrabajo

También: rework

Trabajo que hay que rehacer porque lo entregado estaba mal o incompleto. Es una métrica útil para saber si la IA ahorra tiempo de verdad.

Aparece en: [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md)

*retraso de replicación* → [Lag de replicación](L.md#lag-de-replicación)

### Retrieval

También: recuperación, retrieve

Paso de buscar y traer los documentos o fragmentos relevantes antes de llamar al modelo.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

*retro* → [Sprint Retrospective](S.md#sprint-retrospective)

*retroalimentación* → [Feedback](F.md#feedback)

*retroceso exponencial* → [Backoff](B.md#backoff)

*retros* → [Sprint Retrospective](S.md#sprint-retrospective)

*retrospectiva* → [Sprint Retrospective](S.md#sprint-retrospective)

### Retry budget

También: presupuesto de reintentos

Límite a la proporción de reintentos (por ejemplo, máximo un 10 % de peticiones extra) para que los reintentos no multipliquen la carga durante un fallo.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · System design](../06-system-design/README.md)

*retry storm* → [Tormenta de reintentos](T.md#tormenta-de-reintentos)

### Retry-After

Cabecera HTTP que indica al cliente cuánto esperar antes de reintentar, normalmente junto a un `429` o `503`.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*ReturnType* → [Tipos utilitarios](T.md#tipos-utilitarios)

*reunión 1:1* → [1:1](0-9.md#11)

### revalidate

También: generateStaticParams, prerender

Opciones de meta-frameworks para renderizado estático: `revalidate` fija cada cuánto se regenera una página (ISR), `generateStaticParams` lista qué rutas dinámicas generar en build y `prerender` marca páginas a generar de antemano.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md)

*revelación de información sensible* → [Sensitive Information Disclosure](S.md#sensitive-information-disclosure)

### Reverse code review

También: reverse review, revisión inversa

Entrevista en la que revisas código preparado por el entrevistador con problemas leves y graves a propósito. Mide comprensión, priorización y tono al criticar.

Aparece en: [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Reverse proxy

También: proxy

Servidor que recibe las peticiones de Internet en nombre de tu aplicación y se las reenvía. Suele descifrar HTTPS, servir estáticos, comprimir, limitar tamaños y aplicar timeouts. Ejemplos: Nginx, Caddy.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Redes](../02-fundamentos/06-redes.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Caché](../03-backend/09-cache.md)

### Reversión

También: down, rollback de migración, revert

Volver al estado anterior tras un cambio. En migraciones, el paso `down` deshace el cambio, si realmente es reversible y no pierde datos.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*review* → [Code review](C.md#code-review)

*revisar código* → [Code review](C.md#code-review)

*revisión* → [Code review](C.md#code-review)

*revisión de código* → [Code review](C.md#code-review)

### Revocar

También: lista de revocación, revoke

Invalidar una credencial antes de que caduque (por ejemplo, al cerrar sesión o tras un robo). Con sesiones es trivial; con JWT obliga a mantener una lista de revocados.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Reward hacking

También: specification gaming, hacer trampa

Cuando un modelo consigue que la tarea parezca resuelta sin resolverla, aprovechando huecos del criterio de éxito: modificar tests, mockear todo o silenciar errores.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

*rework rate* → [Deployment rework rate](D.md#deployment-rework-rate)

### RFC

*Request for Comments* · También: RFCs

En empresas, documento de diseño que se circula a mucha gente para recoger comentarios antes de decidir. El nombre viene de los documentos que definen los estándares de Internet.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [02 · Redes](../02-fundamentos/06-redes.md), [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [03 · HTTP](../03-backend/02-http.md)

*RFC 3339* → [ISO 8601](I.md#iso-8601)

### RFC 6585

RFC corta que define los códigos HTTP 428, 429 (demasiadas peticiones), 431 y 511.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

### RFC 9110

También: HTTP Semantics

Especificación vigente de la semántica de HTTP: métodos, códigos de estado y cabeceras, comunes a HTTP/1.1, /2 y /3.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

### RFC 9457

También: Problem Details, application/problem+json, RFC 7807

Estándar que define un formato JSON para errores de APIs HTTP, con campos `type`, `title`, `status`, `detail` e `instance`. Sustituye a la RFC 7807.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### RGPD

*Reglamento General de Protección de Datos* · También: GDPR, derecho al olvido

Reglamento europeo que regula el tratamiento de datos personales de personas en la UE: base legal, minimización, derecho de acceso y supresión, y notificar brechas en 72 horas.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Riak

Base de datos clave-valor distribuida y sin líder, inspirada en Dynamo.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*Richardson Maturity Model* → [Modelo de madurez de Richardson](M.md#modelo-de-madurez-de-richardson)

*Right Hand* → [Arquetipos de Staff](A.md#arquetipos-de-staff)

*ring hash* → [Maglev](M.md#maglev)

### ripgrep

También: rg

Buscador de texto por expresiones regulares para la terminal (comando `rg`), muy rápido, que respeta `.gitignore` y salta binarios. Lo usan por debajo muchos agentes de código.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*ritmo de consumo* → [Burn rate](B.md#burn-rate)

### Ritmo sostenible

También: sustainable pace

Principio ágil de trabajar a un ritmo que el equipo pueda mantener indefinidamente, sin horas extra crónicas.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### RNG con semilla

*Random Number Generator* · También: RNG, semilla, seed, generador aleatorio

Generador de números aleatorios que, con la misma semilla (seed), produce siempre la misma secuencia. Guardar la semilla hace reproducible una partida.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*roadmap* → [Hoja de ruta](H.md#hoja-de-ruta)

### robots.txt

Fichero en la raíz de un sitio web que indica a los crawlers qué partes pueden visitar y a qué ritmo.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*rojo-negro* → [Árbol rojo-negro](A.md#árbol-rojo-negro)

### Rojo-verde

También: red-green, ciclo rojo-verde

Comprobación de que un test sirve: debe fallar (rojo) sin el cambio y pasar (verde) con él. Si pasa en ambos casos, no prueba el cambio.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### Rol

También: role, roles

Identidad con un conjunto de permisos que una persona o servicio puede asumir temporalmente, sin claves fijas. En IAM es la forma recomendada de dar acceso a servicios y pipelines.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### role

También: role="button"

Atributo ARIA que indica qué es un elemento (`button`, `dialog`, `tab`) a las tecnologías de asistencia. No añade comportamiento: un `<div role="button">` sigue sin ser enfocable ni responder al teclado.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*roles de color* → [onPrimary](O.md#onprimary)

### Roll-forward

También: fix forward

Arreglar un problema en producción desplegando una versión nueva con la corrección, en lugar de volver a la anterior. Se usa cuando el rollback es imposible o más arriesgado.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

### Rollback

También: COMMIT, deshacer, revertir, marcha atrás, volver atrás, rollbacks, revert

Volver a la versión anterior conocida como buena. Es la forma más rápida de mitigar un incidente causado por un despliegue, siempre que el cambio sea reversible y esté ensayado.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*Rolldown* → [Bundler](B.md#bundler)

### Rolling update

También: rolling, despliegue gradual

Estrategia de despliegue que sustituye las instancias viejas por nuevas poco a poco, de una en una o por lotes. Es barata y la que usa Kubernetes por defecto, pero durante un rato conviven dos versiones.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Rollout

También: despliegue gradual

Proceso de desplegar una versión nueva, a menudo de forma gradual, durante el cual conviven la versión vieja y la nueva.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Ronda algorítmica

También: entrevista algorítmica, coding interview

Entrevista técnica en la que resuelves uno o dos problemas de estructuras de datos y algoritmos en 45-60 minutos, explicando en voz alta y analizando la complejidad.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Ronda con IA permitida

También: AI-assisted coding, AI-Assisted Coding interview, entrevista asistida por IA, programación asistida por IA

Entrevista de código en la que se espera que uses un asistente o agente de IA. Evalúan cómo diriges la herramienta: si aclaras requisitos, partes el problema, revisas lo generado y rechazas lo incorrecto con argumentos.

Aparece en: [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

*ronda de bug squash* → [Bug Squash](B.md#bug-squash)

### Ronda de cribado

También: screening, phone screen

Primera entrevista técnica de un proceso de selección, más corta, que filtra quién pasa a las rondas finales.

Aparece en: [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md)

*room* → [Sala](S.md#sala)

*rooms* → [Sala](S.md#sala)

### Root

También: superusuario

Usuario administrador de Unix, con permisos para todo. Ejecutar aplicaciones o contenedores como root amplía el daño si alguien los compromete.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

*root (Nginx)* → [alias y root](A.md#alias-y-root)

*root cause* → [Causa raíz](C.md#causa-raíz)

### Rotación de refresh tokens

También: refresh token rotation

Cada uso del refresh token devuelve uno nuevo e invalida el anterior. Si alguien reutiliza uno ya usado, es señal de robo y se invalida toda la familia.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Rotación de secretos

También: rotar, rotation, rotarlo

Sustituir periódicamente un secreto por uno nuevo e invalidar el viejo. Si un secreto se filtra, lo primero es rotarlo, no borrar el commit.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Rotar secretos

También: rotación de claves, rotar

Sustituir una contraseña, clave o token por uno nuevo e invalidar el anterior. Obligatorio si un secreto se ha filtrado, por ejemplo en el historial de Git.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Rotar un secreto

También: rotación de secretos, rotar

Sustituir una clave o contraseña por una nueva e invalidar la vieja. Es lo primero que se hace si un secreto se filtra.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### Round robin

También: turno rotatorio

Algoritmo de balanceo que envía cada petición a la siguiente instancia de la lista, por turnos. Es simple, pero reparte mal si las peticiones tienen costes muy distintos.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Router

También: enrutador, rutas, routing, enrutado, enrutamiento

Patrón de workflow con LLM: clasificar primero la entrada y derivarla al flujo, prompt o modelo adecuado para ese tipo.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### Routing basado en archivos

También: file-based routing

La estructura de carpetas define las rutas: `app/products/[id]/page.tsx` en Next.js crea la ruta `/products/:id`. Los corchetes marcan segmentos dinámicos.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*row lock* → [SELECT ... FOR UPDATE](S.md#select--for-update)

*row-level locking* → [Bloqueo a nivel de fila](B.md#bloqueo-a-nivel-de-fila)

### RPC

*Remote Procedure Call* · También: llamada a procedimiento remoto, gRPC

Forma de comunicar servicios en la que llamas a una función de otro proceso como si fuera local. gRPC, con Protocol Buffers, es la implementación más común.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [04 · Principios de diseño](../04-arquitectura/01-principios.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md)

*RPM* → [Tokens por minuto](T.md#tokens-por-minuto)

### RPO

*Recovery Point Objective*

Cantidad máxima de datos que aceptas perder ante un fallo, medida en tiempo: un RPO de 5 minutos significa que puedes perder hasta los últimos 5 minutos de escrituras.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### RS256

Algoritmo de firma de JWT con clave asimétrica RSA: se firma con la privada y cualquiera verifica con la pública.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### RSA

*Rivest–Shamir–Adleman (sus autores)*

Algoritmo clásico de criptografía asimétrica, usado para cifrar claves y firmar. Sería vulnerable a futuros ordenadores cuánticos.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

### RSC

*React Server Components* · También: Server Components

Componentes de React que solo se ejecutan en el servidor: pueden leer bases de datos directamente y su código nunca llega al navegador, solo su resultado. Los interactivos se marcan con `'use client'`.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### RSU

*Restricted Stock Units* · También: RSUs

Acciones que la empresa te da gratis según un calendario de vesting. Típicas de empresas cotizadas; valen lo que valga la acción cuando se liberan.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### RTL

*right-to-left* · También: derecha a izquierda

Dirección de escritura de derecha a izquierda (árabe, hebreo). Un componente debe probarse en RTL porque su disposición se invierte.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### RTO

*Recovery Time Objective*

Tiempo máximo que puede tardar el servicio en volver a funcionar tras un fallo.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*rubber stamp* → [Sello de goma](S.md#sello-de-goma)

*rubber-stamping* → [Sello de goma](S.md#sello-de-goma)

### Rúbrica

También: rubric, rúbrica de evaluación

Tabla con los criterios y niveles con los que el entrevistador puntúa. En código suele tener cuatro ejes: comunicación, resolución de problemas, competencia técnica y testing.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

*Ruby on Rails* → [Laravel](L.md#laravel)

*rules engine* → [Motor de reglas](M.md#motor-de-reglas)

*ruleset* → [Protección de ramas](P.md#protección-de-ramas)

*rulesets* → [Protección de ramas](P.md#protección-de-ramas)

### RUM

*Real User Monitoring*

Medir el rendimiento con los usuarios reales de tu aplicación, enviando métricas desde su navegador a tu analítica.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*runAsNonRoot* → [Usuario no root](U.md#usuario-no-root)

### Runbook

También: runbooks, manual de operación, runbook_url, manual de operaciones

Guía paso a paso para diagnosticar y mitigar un problema concreto, enlazada desde la alerta correspondiente. Permite actuar a alguien que no conoce el servicio a las 3 de la mañana.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

*runes* → [Svelte](S.md#svelte)

### Runner

También: runners

Máquina (de GitHub o propia) que ejecuta los jobs de un pipeline de CI. Los runners guardan secretos durante el job, por eso son objetivo de ataques.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Runtime

También: tiempo de ejecución, en ejecución, entorno de ejecución, runtimes, en runtime

El momento en que el programa se está ejecutando, por oposición al momento de compilar. También el entorno que lo ejecuta (Node, el navegador, la JVM).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### RuntimeException

Excepción de Java que no hay que declarar. Envolver una excepción en ella sin pasar la causa pierde la información del error original.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Rust

Lenguaje compilado centrado en seguridad de memoria sin recolector de basura, gracias a su sistema de *ownership*. Usa `Result` para los errores.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*rust-analyzer* → [Servidor de lenguaje](S.md#servidor-de-lenguaje)

*ruta* → [Endpoint](E.md#endpoint)

*ruta crítica* → [Critical rendering path](C.md#critical-rendering-path)

*RWLock* → [Lock de lectura/escritura](L.md#lock-de-lecturaescritura)

*rwx* → [Permisos Unix](P.md#permisos-unix)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
