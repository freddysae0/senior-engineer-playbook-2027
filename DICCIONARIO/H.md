# Diccionario · H

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

### H3

Sistema de índice geoespacial de Uber que divide el mundo en celdas hexagonales jerárquicas.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*háblame de ti* → [Pitch](P.md#pitch)

*hacer commit* → [Commit](C.md#commit)

*hacer merge* → [Merge](M.md#merge)

*hacer trampa* → [Reward hacking](R.md#reward-hacking)

### HackerRank

Plataforma web para pruebas técnicas cronometradas: el candidato resuelve problemas de código y unos tests automáticos lo corrigen. Muy usada en online assessments.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

### hadolint

Linter de Dockerfiles que detecta malas prácticas como versiones sin fijar o ejecutar como root.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*half-open* → [Semiabierto](S.md#semiabierto)

*hallucination* → [Alucinación](A.md#alucinación)

### Handler

También: manejador, handlers

Función que se ejecuta para atender un evento o una petición concreta, por ejemplo la que responde a POST /pagos.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Handshake

También: handshake de tres pasos, SYN, SYN-ACK, ACK, saludo, apretón de manos, saludo inicial

Intercambio inicial en el que dos partes acuerdan cómo comunicarse antes de enviar datos. Hay handshake en TLS y al abrir un WebSocket; ahí es donde se autentica la conexión.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*handshake TLS* → [TLS](T.md#tls)

*happy path* → [Camino feliz](C.md#camino-feliz)

### HAProxy

Balanceador de carga y proxy de alto rendimiento, muy usado delante de servidores TCP y HTTP.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Harness

También: arnés, harness engineering

Marco de Birgitta Böckeler (2026) para lo que rodea a un agente y lo hace fiable: specs, contexto, tests y sensores (typecheck, linters) que le dan feedback.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### :has()

También: selector padre, parent selector

Selector CSS que elige un elemento según lo que contiene: `form:has(input:invalid)` estiliza el formulario si algún input es inválido. Elimina mucho JavaScript que solo añadía clases al padre.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Hash

También: hash function, hashear, hashing, hash rápido, hash de la contraseña

Función que convierte una entrada de cualquier tamaño en un valor de tamaño fijo. En estructuras de datos decide dónde se guarda una clave; las criptográficas, además, hacen inviable volver atrás o encontrar dos entradas con el mismo resultado.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

*hash collision* → [Colisión](C.md#colisión)

*hash consistente* → [Consistent hashing](C.md#consistent-hashing)

*Hash Join* → [Nested Loop](N.md#nested-loop)

### Hash map

También: hash table, tabla hash, diccionario, dict, Map, mapa hash

Estructura que asocia claves a valores calculando con una función hash en qué posición (cubo) va cada clave. Buscar, insertar y borrar es O(1) de media; es la herramienta que más veces convierte un O(n²) en O(n).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

*hash partitioning* → [Particionado por rango](P.md#particionado-por-rango)

### Hash set

También: set, conjunto

Como un hash map pero solo con claves, sin valor. Sirve para responder rápido a "¿ya he visto esto?", por ejemplo para deduplicar o llevar los nodos visitados de un grafo.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*hashCode* → [equals y hashCode](E.md#equals-y-hashcode)

*HashiCorp Consul* → [Consul](C.md#consul)

*HashiCorp Vault* → [Gestor de secretos](G.md#gestor-de-secretos)

### Hashing

También: hash criptográfico, hashear

Aplicar una función hash: convierte cualquier entrada en un resumen de tamaño fijo, de un solo sentido (no se puede recuperar la entrada). Se usa para contraseñas, integridad y firmas.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*hashing consistente* → [Consistent hashing](C.md#consistent-hashing)

### Hashing de contraseñas

También: password hashing

Guardar las contraseñas pasadas por una función de hash lenta y con sal (Argon2id, bcrypt) en vez de en claro o cifradas. Al hacer login se recalcula y se compara.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### HBase

También: Apache HBase

Base de datos wide-column open source sobre Hadoop, inspirada en Bigtable.

Aparece en: [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

### HCL

*HashiCorp Configuration Language*

Lenguaje declarativo de HashiCorp usado por Terraform y OpenTofu para describir infraestructura. Limitado a propósito, lo que lo hace fácil de leer y revisar.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### HEAD

Referencia de Git que apunta a la rama (o al commit) en el que estás trabajando ahora.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

*head-of-line blocking* → [Bloqueo de cabeza de línea](B.md#bloqueo-de-cabeza-de-línea)

*header* → [Cabecera HTTP](C.md#cabecera-http)

*headers* → [Cabecera HTTP](C.md#cabecera-http)

### Headless

También: componente headless, unstyled, sin estilos, sin interfaz

Componente que implementa comportamiento y accesibilidad (foco, teclado, ARIA, posicionamiento, cierre con Escape) sin imponer estilos; tú pones el CSS con tus tokens. Radix, React Aria, Base UI y Ark UI son ejemplos.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md), [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

### Health check

También: comprobación de salud, /health, /ready, health checks, /healthz

Petición periódica (como `/healthz`) que un balanceador u orquestador hace a una instancia para saber si está sana y puede recibir tráfico. Un check profundo verifica también sus dependencias.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Heap

También: montículo, heap binario, min-heap, max-heap, cola de prioridad, priority queue

Árbol casi completo guardado en un array en el que cada padre es menor (min-heap) o mayor (max-heap) que sus hijos. Ver el mínimo es O(1) e insertar o extraer O(log n); implementa las colas de prioridad.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### heapq

Módulo de la librería estándar de Python que implementa un min-heap sobre una lista normal.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Heapsort

Algoritmo de ordenación que construye un heap y extrae el máximo repetidamente. Es O(n log n) garantizado y en el sitio, pero no estable.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### Heartbeat

También: latido, ping/pong

Mensaje periódico ('ping' y respuesta 'pong') para comprobar que una conexión o un proceso siguen vivos. También se usa para vigilar que un cron se ejecuta.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md)

*heavy hitters* → [Top K](T.md#top-k)

### Helm

También: helm rollback, chart

Gestor de paquetes de Kubernetes: agrupa manifiestos en plantillas reutilizables llamadas charts. helm rollback vuelve a una versión anterior de una instalación.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### helmet

Librería de Node que añade de una vez las cabeceras de seguridad recomendadas (HSTS, CSP, nosniff...) a las respuestas de Express.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

### Helper

También: helpers, función auxiliar, helper central

Función auxiliar reutilizable. Un helper central (por ejemplo, para comprobar que un recurso pertenece al usuario) evita repetir la lógica, y el bug, en cada endpoint.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

*heredado* → [Legacy](L.md#legacy)

### Herencia

También: inheritance

Mecanismo de la OOP por el que una clase hija reutiliza y extiende el comportamiento de una clase padre. Las jerarquías profundas son frágiles.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*hero* → [Imagen hero](I.md#imagen-hero)

### Hex

También: hexadecimal, #2563eb

Forma de escribir un color con seis dígitos hexadecimales (`#2563eb`). Verlo suelto en componentes suele indicar un valor mágico que debería ser un token.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md)

*hexagonal* → [Arquitectura hexagonal](A.md#arquitectura-hexagonal)

### Hibernate

ORM de referencia en Java; es lo que usa por debajo Spring Data JPA.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Hibernation

También: hibernación

Función de Durable Objects que mantiene abiertos los WebSockets mientras el objeto está inactivo sin cobrar por ese tiempo; se despierta al llegar un mensaje.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*híbrido* → [Modelo centralizado, federado e híbrido](M.md#modelo-centralizado-federado-e-híbrido)

### Hidden Context Exposure

También: LLM08

Riesgo del OWASP LLM Top 10 2026: que salga a la luz contexto que el usuario no debería ver, como el prompt de sistema, instrucciones internas o datos cargados en segundo plano. Nunca pongas secretos en ese contexto.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### Hidratación

También: hydration, hidratar

Volver a ejecutar en el navegador el código de los componentes para conectar eventos y estado al HTML que llegó del servidor. Hasta que termina, la página se ve pero no responde.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*HIG* → [Apple HIG](A.md#apple-hig)

### High Scalability

Blog histórico que recopila arquitecturas reales de grandes sistemas; útil para ver cómo evolucionan.

Aparece en: [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

*high-level design* → [Diseño de alto nivel](D.md#diseño-de-alto-nivel)

*higher-order function* → [Función de orden superior](F.md#función-de-orden-superior)

*highest random weight* → [Rendezvous hashing](R.md#rendezvous-hashing)

*higuera estranguladora* → [Strangler Fig](S.md#strangler-fig)

### Hill chart

También: hill charts

Gráfico de Shape Up con forma de colina que muestra si cada parte del trabajo está aún en fase de descubrir (subida) o ya en ejecución (bajada).

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Hilo

También: thread, hilos, threads, multihilo

Línea de ejecución dentro de un proceso. Los hilos de un mismo proceso comparten memoria, lo que abarata la comunicación pero abre la puerta a race conditions.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

### Hilo principal

También: main thread

Único hilo del navegador donde se ejecuta JavaScript y también el layout, el pintado y los eventos. Si un código lo ocupa mucho tiempo, la página se congela.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*hilos de trabajo* → [Worker threads](W.md#worker-threads)

### Hilos ligeros

También: green threads, hilos de usuario

Hilos gestionados por el runtime del lenguaje en lugar del sistema operativo: son baratos de crear y permiten miles o millones a la vez. Ejemplos: goroutines y hilos virtuales de Java.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### Hilos virtuales

También: virtual threads, JEP 444

Hilos ligeros de Java (desde JDK 21, JEP 444) que gestiona la JVM. Permiten millones de tareas que esperan E/S sin ocupar un hilo del sistema operativo cada una.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Hinted handoff

Cuando una réplica está caída, otro nodo guarda temporalmente sus escrituras con una "pista" y se las entrega cuando vuelve.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Hipermedia

También: hypermedia, HATEOAS

Que las respuestas de la API incluyan enlaces a las acciones posibles, de modo que el cliente navega sin conocer las URLs de antemano. Es el nivel 3 de REST y se usa poco.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### Hipótesis

También: hipótesis de depuración

Al depurar, explicación concreta y comprobable de la causa de un fallo ("creo que falla al parsear X porque el error dice Y"), que confirmas o descartas con una prueba.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md)

*hiring committee* → [Comité de contratación](C.md#comité-de-contratación)

*hiring funnel* → [Embudo de contratación](E.md#embudo-de-contratación)

### Hiring manager

También: manager de contratación

La persona que será tu jefe directo si te contratan. Suele tener la última palabra en la decisión y defiende tu nivel ante el comité.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### Histograma

También: histogram, histogramas

Tipo de métrica que cuenta cuántas mediciones caen en cada rango (bucket) de valores. Permite calcular percentiles de latencia correctamente.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### Historia (Storybook)

También: story, stories, *.stories.tsx

En Storybook, un estado concreto de un componente (`Primary`, `Disabled`, `Loading`) definido en un archivo `*.stories.tsx`. Funcionan como especificación ejecutable del componente.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Historia de usuario

También: user story, historias de usuario, historia

Descripción breve de una funcionalidad desde el punto de vista de quien la usa ("como cliente quiero... para..."), normalmente con criterios de aceptación.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*historial de commits* → [Commit](C.md#commit)

*historial de Git* → [Commit](C.md#commit)

*hit* → [Cache hit](C.md#cache-hit)

*hit rate* → [Tasa de aciertos](T.md#tasa-de-aciertos)

*hit ratio* → [Tasa de aciertos](T.md#tasa-de-aciertos)

*HLD* → [Diseño de alto nivel](D.md#diseño-de-alto-nivel)

### HMAC

*Hash-based Message Authentication Code* · También: firma HMAC

Código que combina un hash con una clave secreta para demostrar que un mensaje no se ha alterado y viene de quien tiene la clave. Se usa para verificar webhooks y en los JWT HS256.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

*hmac.compare_digest* → [Comparación en tiempo constante](C.md#comparación-en-tiempo-constante)

### HNSW

*Hierarchical Navigable Small World*

Algoritmo de índice vectorial basado en grafos por capas que encuentra vecinos aproximados muy rápido; es el más usado en pgvector y bases vectoriales.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

### Hoja de ruta

También: roadmap

Plan de qué se va a construir y en qué orden en los próximos meses.

Aparece en: [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

*HOL blocking* → [Bloqueo de cabeza de línea](B.md#bloqueo-de-cabeza-de-línea)

### Honeycomb

Plataforma de observabilidad cofundada por Charity Majors, centrada en eventos anchos y trazas.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

### Hono

También: honojs/hono

Framework web pequeño basado en estándares web (`Request`/`Response`) que corre igual en Node, Bun, Deno y Cloudflare Workers.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · HTTP](../03-backend/02-http.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### Hook

También: use*, hooks

Script que la herramienta del agente ejecuta automáticamente en ciertos momentos (antes de usar una herramienta, al terminar). Sirve para hacer cumplir reglas de forma determinista, por ejemplo bloquear la edición de tests.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### Hook (Fastify)

También: hooks, onRequest, preHandler

Función que Fastify ejecuta en un momento concreto del ciclo de vida de la petición (`onRequest`, `preHandler`...).

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### Horario de verano

También: DST, daylight saving time, cambio de hora

Adelanto de la hora en verano en algunos países. Crea horas que no existen y horas que ocurren dos veces, lo que rompe cálculos y tareas programadas.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### Horde

También: :pg

Horde es una librería de Elixir para registrar y supervisar procesos repartidos por un clúster; `:pg` es el módulo de Erlang para grupos de procesos distribuidos.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*horizontal scaling* → [Escalado horizontal](E.md#escalado-horizontal)

### Horizonte temporal de tareas

También: time horizon, horizonte temporal

Medida de METR: duración, en tiempo humano, de las tareas que un agente completa con un 50 % de éxito. Sirve para seguir cómo crece el tamaño de trabajo que se puede delegar.

Aparece en: [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

*Host* → [Cabecera HTTP](C.md#cabecera-http)

### Hot key

También: hot keys, hot partition, clave caliente, partición caliente

Clave o partición que recibe muchísima más carga que el resto (el tuit de una celebridad, un producto en oferta) y satura su nodo, rompiendo el reparto uniforme del hash.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

*hot path* → [Camino crítico](C.md#camino-crítico)

### Hotfix

Corrección urgente que se despliega en producción fuera del ciclo normal.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### Hotspot

También: hotspots, zona caliente, zonas calientes, puntos calientes

Archivo que es a la vez grande o complejo y cambia mucho. Concentra el riesgo y se detecta con el historial de git.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### HPA

*Horizontal Pod Autoscaler*

Recurso de Kubernetes que sube o baja el número de réplicas de un Deployment según CPU, memoria u otras métricas. Sin requests de CPU definidos, el escalado por CPU no funciona.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*HRW* → [Rendezvous hashing](R.md#rendezvous-hashing)

### HS256

También: RS256, ES256

Algoritmos de firma de JWT. HS256 usa HMAC con un secreto compartido (quien verifica también puede emitir); RS256 y ES256 usan firma asimétrica: solo el emisor firma y muchos servicios verifican con la clave pública.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*HSTS* → [Strict-Transport-Security](S.md#strict-transport-security)

### HTML semántico

También: semantic HTML

Usar cada elemento HTML para lo que significa (`<button>`, `<nav>`, `<main>`, `<label>`, encabezados en orden) en lugar de `div` genéricos. Da accesibilidad y comportamiento gratis.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*{@html}* → [dangerouslySetInnerHTML](D.md#dangerouslysetinnerhtml)

*htop* → [ps](P.md#ps)

### HTTP

*Hypertext Transfer Protocol* · También: HTTPS, HTTP/1.1

Protocolo de petición y respuesta de la web: el cliente envía un método (GET, POST...), una ruta y cabeceras, y el servidor devuelve un código de estado y un cuerpo. HTTP/1.1 es texto y atiende una petición a la vez por conexión.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### HTTP 503 y 504

También: 503, 504, Service Unavailable, Gateway Timeout

Códigos de error HTTP de servidor: 503 significa que el servicio no está disponible temporalmente (p. ej. saturado) y 504 que un intermediario no recibió respuesta a tiempo del servidor. Suelen merecer un reintento.

Aparece en: [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

*HTTP header* → [Cabecera HTTP](C.md#cabecera-http)

*HTTP Semantics* → [RFC 9110](R.md#rfc-9110)

*HTTP upgrade* → [Upgrade](U.md#upgrade)

### HTTP/1.1

Versión de HTTP en texto sobre TCP que atiende una petición por conexión a la vez.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

### HTTP/2

También: http2

Versión binaria de HTTP que multiplexa muchas peticiones en una sola conexión TCP y comprime cabeceras. Si se pierde un paquete TCP, se paran todas.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · HTTP](../03-backend/02-http.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### HTTP/3

También: QUIC

Versión de HTTP que funciona sobre QUIC (UDP) en vez de TCP, de modo que un paquete perdido no bloquea todas las peticiones de la conexión. Mejora la latencia en móviles.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · HTTP](../03-backend/02-http.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### HttpOnly

Atributo de cookie que impide que JavaScript la lea. Así un ataque XSS no puede robar la sesión.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

*HTTPRoute* → [Gateway API](G.md#gateway-api)

*HTTPS* → [TLS](T.md#tls)

### httpx

También: encode/httpx

Cliente HTTP de Python con API síncrona y asíncrona.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

*huecos* → [Slots](S.md#slots)

*human-in-the-loop* → [Aprobación humana](A.md#aprobación-humana)

*humano en el bucle* → [Aprobación humana](A.md#aprobación-humana)

*huso horario* → [Zona horaria](Z.md#zona-horaria)

*hybrid* → [Trabajo híbrido](T.md#trabajo-híbrido)

*hybrid search* → [Búsqueda híbrida](B.md#búsqueda-híbrida)

### HyperLogLog

También: HLL

Estructura probabilística que estima cuántos elementos distintos hay (por ejemplo, usuarios únicos) con unos pocos KB y alrededor de un 1 % de error.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Hyperpolyglot

Web con tablas que comparan la misma operación en varios lenguajes, lado a lado.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Hypothesis

Librería de referencia en Python para property-based testing. Genera entradas a partir de estrategias (st.text(), st.integers()) declaradas con el decorador @given.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*Hyrum's Law* → [Ley de Hyrum](L.md#ley-de-hyrum)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
