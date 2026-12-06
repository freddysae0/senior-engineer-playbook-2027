# Diccionario · L

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*-L* → [git log](G.md#git-log)

*L1* → [Caché de CPU](C.md#caché-de-cpu)

*L2* → [Caché de CPU](C.md#caché-de-cpu)

*L3* → [Caché de CPU](C.md#caché-de-cpu)

### L4

También: capa 4, capa de transporte, balanceador L4

Capa de transporte del modelo OSI (TCP/UDP). Un balanceador L4 decide solo con IP y puerto, sin mirar el contenido: es muy rápido y sirve para cualquier protocolo.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · System design](../06-system-design/README.md)

*L7* → [Capa 4 y capa 7](C.md#capa-4-y-capa-7)

*la lección amarga* → [Bitter lesson](B.md#bitter-lesson)

*lab data* → [Datos de laboratorio y de campo](D.md#datos-de-laboratorio-y-de-campo)

*label* → [Etiqueta de métrica](E.md#etiqueta-de-métrica)

*labels* → [Etiquetas y selectores](E.md#etiquetas-y-selectores)

*ladder* → [Career ladder](C.md#career-ladder)

### Lag de replicación

También: replication lag, retraso de replicación

Retraso con el que una réplica recibe las escrituras del líder. Provoca que, al leer de una réplica, veas datos viejos justo después de escribir.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*Lambda* → [Serverless](S.md#serverless)

*Lamport clocks* → [Relojes lógicos](R.md#relojes-lógicos)

*lanzamiento* → [Release](R.md#release)

*lanzamiento oscuro* → [Dark launch](D.md#dark-launch)

*lanzamiento progresivo* → [Despliegue progresivo](D.md#despliegue-progresivo)

### Laravel

También: Rails, Ruby on Rails

Frameworks con opiniones y Active Record: Laravel en PHP, Rails en Ruby.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Large Class

También: clase grande, god class

Code smell: una clase con decenas de campos y métodos de responsabilidades distintas.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*last responsible moment* → [Último momento responsable](U.md#último-momento-responsable)

### Last-Event-ID

Cabecera que el navegador envía al reconectar un SSE con el id del último evento recibido, para que el servidor continúe desde ahí.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### Last-Modified

También: If-Modified-Since

Cabecera con la fecha de última modificación de un recurso. El cliente la devuelve en `If-Modified-Since` para validar su caché y recibir un 304 si no cambió.

Aparece en: [03 · Caché](../03-backend/09-cache.md)

### Last-write-wins

También: LWW, la última escritura gana

Estrategia de resolución de conflictos que se queda con la escritura de timestamp más reciente y descarta las demás. Es simple, pero pierde datos en silencio.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Latencia

También: latency, latencias

Tiempo que tarda una operación desde que se pide hasta que se recibe la respuesta. Se mide en ms o µs y se suele reportar por percentiles (p50, p99).

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Latencia de cola

También: tail latency, cola lenta

Latencia de las peticiones más lentas (p99 y superiores). Afecta a muchos usuarios reales aunque la media parezca buena.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

*latencia p99* → [p99](P.md#p99)

*lateral movement* → [Movimiento lateral](M.md#movimiento-lateral)

### latest

También: etiqueta latest, :latest

Etiqueta que por convención apunta a la versión más reciente de una imagen o paquete. En producción es una mala práctica: no sabes qué versión corre ni puedes volver atrás de forma fiable.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*latido* → [Heartbeat](H.md#heartbeat)

### Latin-1

También: ISO-8859-1

Codificación antigua de un byte por carácter para idiomas de Europa occidental. Leer UTF-8 como Latin-1 produce mojibake.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### LaunchDarkly

También: Unleash, Flagsmith, GrowthBook

Plataformas de gestión de feature flags: LaunchDarkly es comercial; Unleash, Flagsmith y GrowthBook tienen versiones open source.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*Lax* → [SameSite](S.md#samesite)

*layer* → [Capa](C.md#capa)

*@layer* → [Cascade layers](C.md#cascade-layers)

*layer 4* → [Capa 4 y capa 7](C.md#capa-4-y-capa-7)

*layer 7* → [Capa 4 y capa 7](C.md#capa-4-y-capa-7)

*layer token* → [Token de capa](T.md#token-de-capa)

*$layer-01* → [Token de capa](T.md#token-de-capa)

*layered architecture* → [Arquitectura en capas](A.md#arquitectura-en-capas)

### Layout

También: reflow, maquetación

Fase del navegador que calcula la posición y el tamaño de cada caja. Cambiar propiedades como `width` o `top` la dispara de nuevo, lo que es costoso.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

### Layout thrashing

Alternar lecturas y escrituras de layout en bucle (leer `offsetHeight`, cambiar un estilo, volver a leer), lo que obliga al navegador a recalcular el layout una y otra vez.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

### Layouts anidados

También: nested layouts, layout

Estructuras de página (cabecera, menú) definidas por ruta que se conservan al navegar entre subrutas, sin volver a renderizarse.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*lazy initialization* → [Inicialización perezosa](I.md#inicialización-perezosa)

### Lazy loading

También: carga perezosa, lazy querysets, loading="lazy", carga diferida

Cargar datos relacionados solo cuando se accede a ellos. En un ORM oculta consultas tras un acceso a propiedad y provoca el N+1. En caché, otro nombre de cache-aside.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Caché](../03-backend/09-cache.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md), [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md)

*lazy loading (caché)* → [Cache-aside](C.md#cache-aside)

### LCP

*Largest Contentful Paint*

Core Web Vital que mide cuánto tarda en verse el elemento de contenido principal de la página. Bueno: menos de 2,5 s.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

*LCS* → [Subsecuencia común más larga](S.md#subsecuencia-común-más-larga)

### Lead time

También: lead time de cambios, lead time for changes

Tiempo que pasa desde que se hace un cambio (commit) hasta que está en producción. Una de las métricas DORA.

Aparece en: [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md)

### Leaderboard

También: ranking, clasificación, ranking de jugadores

Tabla ordenada por puntuación (los mejores jugadores, los más vistos). Se implementa a menudo con sorted sets de Redis.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*leaderless* → [Replicación sin líder](R.md#replicación-sin-líder)

### Leadership Principles

También: principios de liderazgo de Amazon

Los 16 valores escritos de Amazon (p. ej. ownership o customer obsession). De ellos salen sus preguntas behavioral, presentes en todas las rondas de su proceso.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md)

### Leaky abstraction

También: abstracción que gotea, abstracciones que gotean, leaky abstractions

Idea de Joel Spolsky: toda abstracción no trivial deja escapar los detalles que esconde. Un ORM oculta SQL hasta que una consulta N+1 tumba la base de datos.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Leaky bucket

También: cubo con fugas, cubo agujereado

Algoritmo de rate limiting en el que las peticiones entran en una cola que se vacía a ritmo constante. Suaviza el tráfico de salida y no permite ráfagas.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · System design](../06-system-design/README.md)

### Lean

También: Lean software development

Adaptación al software de las ideas de producción de Toyota: eliminar desperdicio, entregar rápido, aplazar compromisos y optimizar el flujo completo de la idea a producción.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Learn Git Branching

Web interactiva gratuita que dibuja el grafo de commits mientras practicas comandos de Git.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Learn X in Y minutes

Web con un archivo por lenguaje que resume toda la sintaxis básica con comentarios, ideal para leer un lenguaje nuevo rápido.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Lease

También: leases

Permiso temporal con caducidad que un cliente obtiene sobre un recurso, por ejemplo para ser el único que recalcula una clave de caché. Si el cliente muere, el lease expira solo.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Least connections

También: least_conn, least outstanding requests, least request

Algoritmo de balanceo que envía cada petición a la instancia con menos conexiones o peticiones en curso. Funciona mejor que round robin con peticiones largas o heterogéneas.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*least privilege* → [Mínimo privilegio](M.md#mínimo-privilegio)

### Lector de pantalla

También: screen reader, NVDA, JAWS, VoiceOver, TalkBack

Software que lee en voz o braille lo que hay en pantalla a partir del árbol de accesibilidad. Los principales: NVDA y JAWS en Windows, VoiceOver en Apple y TalkBack en Android.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Lectura fantasma

También: phantom read

Repetir una consulta en la misma transacción y que aparezcan o desaparezcan filas porque otra transacción insertó o borró.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Lectura no repetible

También: non-repeatable read

Leer la misma fila dos veces en una transacción y obtener valores distintos porque otra la modificó entre medias.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Lectura sucia

También: dirty read

Leer datos que otra transacción aún no ha confirmado y que quizá deshaga.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*lecturas monótonas* → [Monotonic reads](M.md#monotonic-reads)

*leer tus escrituras* → [Read-your-writes](R.md#read-your-writes)

### Leer-modificar-escribir

También: read-modify-write, lost update, actualización perdida

Patrón en el que lees un valor, lo cambias en memoria y lo vuelves a escribir. Si dos procesos lo hacen a la vez, uno pisa el cambio del otro (actualización perdida).

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### LeetCode

Web con miles de problemas de algoritmos al estilo de las entrevistas. "Problema de LeetCode" se usa como sinónimo de ejercicio clásico de algoritmos.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

*LEFT JOIN* → [Join](J.md#join)

### Legacy

También: código legacy, sistema legacy, heredado, código legado, código heredado

Sistema o código antiguo que sigue en uso, a menudo mal documentado y difícil de cambiar, pero del que depende el negocio.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Legado

También: sistema legado, legacy

Sistema antiguo que sigue en uso y que cuesta o no se puede cambiar. Integrarse con él suele pedir una anticorruption layer.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Lenguaje máquina

También: código máquina

Instrucciones binarias que la CPU ejecuta directamente. Todo programa acaba traducido a esto.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*lenguaje publicado* → [Published Language](P.md#published-language)

### Lenguaje ubicuo

También: ubiquitous language

Vocabulario común entre negocio e ingeniería que se usa igual en conversaciones, documentos, tests y código. Si negocio dice "póliza suspendida", el código tiene `Policy.suspend()`. Vale dentro de un bounded context, no para toda la empresa.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Let it crash

También: déjalo fallar

Filosofía de Erlang: en vez de prever cada error, dejas que el actor falle y su supervisor lo reinicia en un estado limpio.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Let's Encrypt

Autoridad de certificación gratuita que emite y renueva certificados TLS de forma automática.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### Lethal trifecta

También: trifecta letal

Modelo de Simon Willison: un agente puede ser usado para robar datos si combina acceso a datos privados, exposición a contenido no confiable y capacidad de comunicarse hacia fuera. La defensa es cortar una de las tres patas.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

*letterSpacing* → [Tracking](T.md#tracking)

*level* → [Nivel](N.md#nivel)

### Leveling

También: nivelación, decidir el nivel

Proceso por el que una empresa decide a qué nivel te contrata, comparando las señales del loop con su career ladder. Pesan sobre todo las rondas de system design y behavioral.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### levels.fyi

Web con datos de compensación en tecnología reportados por usuarios (nivel, empresa, ubicación, desglose del TC) y un comparador de niveles entre empresas. Datos autodeclarados y sesgados hacia EE. UU.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*Lever* → [ATS](A.md#ats)

### Ley de Conway

También: Conway's Law

Observación de Melvin Conway (1968): las organizaciones producen sistemas que copian su estructura de comunicación. Los límites entre servicios acaban siguiendo los límites entre equipos.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Ley de Goodhart

También: Goodhart's Law

"Cuando una medida se convierte en objetivo, deja de ser una buena medida": si premias desplegar mucho, aparecen despliegues vacíos.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Ley de Hyrum

También: Hyrum's Law

Con suficientes usuarios de una API, cualquier comportamiento observable (orden de una lista, texto de un error, latencia) acabará siendo una dependencia de alguien, lo prometa o no el contrato.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Ley de Little

También: Little's Law

Relación de teoría de colas: tiempo de ciclo medio = trabajo en curso / throughput. A igual throughput, más WIP significa que todo tarda más.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### LGTM

*Looks Good To Me*

Abreviatura con la que se aprueba un cambio en una revisión. "LGTM sin leer" es la señal de revisión de mentira.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### libFuzzer

Motor de fuzzing guiado por cobertura integrado en el compilador LLVM/Clang. El código se prueba a través de la función LLVMFuzzerTestOneInput.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*library analytics* → [Figma Library Analytics](F.md#figma-library-analytics)

### Librería de componentes

También: component library

Paquete de componentes de UI reutilizables (botón, input, diálogo). Por sí sola no es un design system: le faltan tokens, reglas de uso, criterios de accesibilidad y gobernanza.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Libro contable de doble entrada

También: double-entry ledger, ledger, libro contable

Registro inmutable en el que cada movimiento de dinero se anota dos veces (cargo en una cuenta y abono en otra), de modo que la suma siempre es cero. Permite auditar y detectar errores.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · System design](../06-system-design/README.md)

### libsodium

También: Tink

Librerías de criptografía de alto nivel, diseñadas para ser difíciles de usar mal. Son la opción recomendada en lugar de implementar criptografía a mano.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

### libuv

Librería en C que usa Node.js para hacer la E/S asíncrona (red, ficheros, temporizadores) con el sistema operativo y un pool de hilos, y avisar al event loop cuando termina.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

*licencia BSD* → [AGPL](A.md#agpl)

### Licencia BSL

*Business Source License* · También: BSL

Licencia de código visible pero no open source: restringe ciertos usos comerciales competidores. HashiCorp la adoptó para Terraform en 2023.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*licencia MIT* → [MIT](M.md#mit)

### Licencia MPL

*Mozilla Public License* · También: MPL

Licencia open source que usa OpenTofu: permite usar y modificar el código, exigiendo publicar los cambios en los ficheros de la propia licencia.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*líder técnico* → [Tech Lead](T.md#tech-lead)

### Líder y seguidores

También: leader and followers, líder-seguidor

Patrón de replicación en el que un nodo líder acepta escrituras y los seguidores copian sus cambios.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Líder-seguidor

También: leader-follower, primario-réplica, master-slave

Modelo de replicación en el que todas las escrituras van a un nodo líder, que las propaga a los seguidores; las lecturas pueden ir a cualquiera. Lo usan Postgres, MySQL y MongoDB.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · System design](../06-system-design/README.md)

### Liderar sin autoridad

También: influir sin autoridad, influencia sin autoridad

Conseguir que otros (otro equipo, gente que no depende de ti) hagan algo convenciéndoles con datos y argumentos, sin poder ordenárselo. Es una de las familias de preguntas behavioral más comunes.

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

*liebre y tortuga* → [Algoritmo de Floyd](A.md#algoritmo-de-floyd)

*lifecycle* → [prevent_destroy](P.md#prevent_destroy)

### LIFO

*Last In, First Out*

Orden en el que sale primero el último elemento que entró, como una pila de platos. Es el comportamiento de una pila (stack).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### light-dark()

Función CSS que devuelve uno de dos valores según el esquema de color activo: `color: light-dark(#111, #eee)`.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

### Lighthouse

Herramienta de auditoría de Google integrada en Chrome que puntúa rendimiento, accesibilidad, SEO y buenas prácticas. Da datos de laboratorio: un 100 no garantiza buena experiencia real.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### Lighthouse CI

También: Lighthouse, budgets.json

Versión para CI de Lighthouse, la herramienta de Google que audita rendimiento web; con budgets.json falla el build si se superan los presupuestos.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### LIKE

También: LIKE '%texto'

Operador de SQL para buscar por patrón de texto. LIKE 'abc%' puede usar un índice porque fija el principio; LIKE '%abc' no, porque el B-tree está ordenado desde el primer carácter.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*LIKE '%texto'* → [Índice B-tree](I.md#índice-b-tree)

### LikeC4

Herramienta de código abierto de arquitectura como código inspirada en C4, con archivos .c4.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md)

*LIMIT/OFFSET* → [Paginación por offset](P.md#paginación-por-offset)

*limit_req* → [express-rate-limit](E.md#express-rate-limit)

*limitación de ritmo* → [Rate limiting](R.md#rate-limiting)

*limitación de tasa* → [Rate limiting](R.md#rate-limiting)

### Limitado por CPU o por E/S

También: CPU-bound, limitado por E/S, I/O-bound

Un trabajo limitado por CPU pasa el tiempo calculando (comprimir, procesar imágenes) y necesita paralelismo; uno limitado por E/S pasa el tiempo esperando (red, disco) y se beneficia de concurrencia.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*limitador de tasa* → [Rate limiting](R.md#rate-limiting)

### Límite adaptativo de concurrencia

También: adaptive concurrency limits

Límite de peticiones simultáneas que se ajusta solo según la latencia observada: baja cuando el servicio se ralentiza y sube cuando va holgado.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*límite de peticiones* → [Rate limiting](R.md#rate-limiting)

*límite de ritmo* → [Rate limiting](R.md#rate-limiting)

*límite de tasa* → [Rate limiting](R.md#rate-limiting)

*límite de WIP* → [WIP](W.md#wip)

*límites de recursos* → [Requests y limits](R.md#requests-y-limits)

*limits* → [Requests y limits](R.md#requests-y-limits)

*line-height* → [Interlineado](I.md#interlineado)

### Línea base

También: baseline

Medida inicial con la versión más simple del sistema, contra la que comparas cada mejora.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

### Línea de caché

También: cache line

Bloque mínimo (normalmente 64 bytes) que se mueve entre la RAM y la caché. Si lees un dato, también se traen los contiguos.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*línea de comandos* → [Shell](S.md#shell)

*lineal* → [O(n)](O.md#on)

*linealítmica* → [O(n log n)](O.md#on-log-n)

*linealizabilidad* → [Consistencia fuerte](C.md#consistencia-fuerte)

*linealizable* → [Consistencia fuerte](C.md#consistencia-fuerte)

*linearizability* → [Consistencia fuerte](C.md#consistencia-fuerte)

*lineHeight* → [Interlineado](I.md#interlineado)

*`<link rel="preload">`* → [preload](P.md#preload)

### LinkedIn

Red social profesional donde publicas tu perfil y experiencia. Es el principal canal por el que los recruiters buscan candidatos.

Aparece en: [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### Linkerd

Service mesh de código abierto ligero, con proxy propio escrito en Rust.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Linter

También: linters, reglas de lint, linting

Análisis automático del código que detecta errores o incumplimientos de reglas sin ejecutarlo, por ejemplo colores literales donde debería haber un token. Un linter es la herramienta que lo hace.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Linux

Sistema operativo de código abierto en el que corre la gran mayoría de servidores y contenedores.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md)

### Liquid Glass

Material visual translúcido que Apple presentó en junio de 2025 y que unificó el diseño de todos sus sistemas operativos.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### Liskov Substitution

*Liskov Substitution Principle* · También: LSP, principio de sustitución de Liskov

Principio de SOLID: un subtipo debe poder usarse donde se espera el tipo base sin romper nada. Una subclase que lanza «no implementado» en un método heredado lo viola.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md)

*list de Python* → [Array dinámico](A.md#array-dinámico)

### Lista blanca

También: allowlist, whitelist, lista de permitidos

Lista cerrada de valores permitidos; todo lo demás se rechaza. Se usa para campos de orden o filtro que llegan del cliente y no pueden ir como parámetro SQL.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### Lista de adyacencia

También: adjacency list, matriz de adyacencia, adjacency matrix

Forma de guardar un grafo como un map de cada nodo a la lista de sus vecinos; es la habitual. La matriz de adyacencia es una tabla n×n que marca qué pares están conectados, útil si el grafo es denso.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*lista de bloques* → [Blocklist](B.md#blocklist)

*lista de libres* → [Allocator](A.md#allocator)

*lista de revocación* → [Revocación](R.md#revocación)

### Lista de tests

También: test list

Primer paso de Canon TDD: anotar los comportamientos que quieres cubrir, sin decidir la implementación, y convertirlos en tests uno a uno.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md)

### Lista enlazada

También: linked list, lista doblemente enlazada, doubly linked list

Estructura de nodos donde cada uno guarda un valor y un puntero al siguiente (y al anterior, si es doblemente enlazada). Insertar o borrar con el nodo en la mano es O(1), pero llegar a la posición i es O(n).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Lista permitida

También: allowlist, lista blanca, lista prohibida, denylist, lista negra

Validar aceptando solo valores explícitamente permitidos (allowlist) en vez de bloquear los peligrosos conocidos (denylist). La lista prohibida siempre olvida alguna codificación.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*literal type* → [Tipo literal](T.md#tipo-literal)

*literal()* → [ORM](O.md#orm)

*live coding* → [Coding en vivo](C.md#coding-en-vivo)

*live region* → [aria-live](A.md#aria-live)

### Liveness

También: liveness probe

Comprobación de que el proceso sigue vivo. Si falla, la plataforma lo reinicia.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### Liveness probe

También: livenessProbe, sonda de vida

Comprobación periódica que decide si hay que reiniciar un contenedor porque se ha quedado colgado. Si comprueba dependencias como la base de datos, puede reiniciar todos los Pods en cascada.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*living documentation* → [Documentación viva](D.md#documentación-viva)

*llamada a herramientas* → [Tool use](T.md#tool-use)

*llamada a procedimiento remoto* → [RPC](R.md#rpc)

*llamada al sistema* → [Syscall](S.md#syscall)

*llamada inicial* → [Screening](S.md#screening)

*llamada síncrona* → [Síncrono y asíncrono](S.md#síncrono-y-asíncrono)

*llamadas síncronas* → [Síncrono y asíncrono](S.md#síncrono-y-asíncrono)

*llave de acceso* → [Passkey](P.md#passkey)

### Llave de seguridad

También: llave física, security key, YubiKey

Dispositivo USB o NFC que guarda claves privadas y firma retos de login. Junto con las passkeys, es el factor más fuerte.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### LLM

*Large Language Model* · También: modelo de lenguaje, LLMs

Modelo de IA entrenado con enormes cantidades de texto que genera texto a partir de un texto de entrada. Es el motor de los chatbots y de los agentes de programación.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [02 · Redes](../02-fundamentos/06-redes.md)

### LLM como juez

También: LLM-juez, LLM-as-a-judge

Usar otro modelo de lenguaje para puntuar las respuestas de un sistema cuando no se pueden comprobar con código. Hay que calibrarlo comparando sus notas con las de personas.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*LLM Top 10* → [OWASP Top 10 for LLM Applications](O.md#owasp-top-10-for-llm-applications)

### LLM-as-judge

También: LLM como juez

Usar un modelo de lenguaje para puntuar las respuestas de otro según criterios dados. Tiene sesgos (posición, longitud, su propio estilo), así que hay que calibrarlo con etiquetas humanas.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

*LLM01-LLM10* → [OWASP Top 10 for LLM Applications](O.md#owasp-top-10-for-llm-applications)

*LLM02* → [Sensitive Information Disclosure](S.md#sensitive-information-disclosure)

*LLM03* → [Excessive Agency](E.md#excessive-agency)

*LLM05* → [Data and Model Poisoning](D.md#data-and-model-poisoning)

*LLM06* → [Unbounded Consumption](U.md#unbounded-consumption)

*LLM07* → [Misinformation](M.md#misinformation)

*LLM08* → [Hidden Context Exposure](H.md#hidden-context-exposure)

*LLM09* → [Vector and Embedding Weaknesses](V.md#vector-and-embedding-weaknesses)

*LLM10* → [Improper Output Handling](I.md#improper-output-handling)

*load balancer* → [Balanceador de carga](B.md#balanceador-de-carga)

*load factor* → [Factor de carga](F.md#factor-de-carga)

### Load shedding

También: descarte de carga

Descartar a propósito parte de la carga (la menos prioritaria) para servir bien el resto. Es mejor rechazar rápido un 10 % que responder tarde al 100 %.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*load test* → [Prueba de carga](P.md#prueba-de-carga)

*load testing* → [Prueba de carga](P.md#prueba-de-carga)

### Loader

También: loaders

Función de una ruta que carga sus datos en el servidor antes de pintarla. La usan React Router, SvelteKit y otros meta-frameworks.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*local state* → [Estado local](E.md#estado-local)

*LOCAL_QUORUM* → [Nivel de consistencia (Cassandra)](N.md#nivel-de-consistencia-cassandra)

### Localidad

También: localidad espacial, localidad temporal, locality

Tendencia de los programas a usar datos cercanos en memoria (espacial) o los mismos datos poco después (temporal). Aprovecharla hace que casi todo se sirva desde la caché, mucho más rápida.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*localizador de servicios* → [Service locator](S.md#service-locator)

### localStorage

Almacén del navegador accesible desde cualquier JavaScript de la página. No es buen sitio para tokens de sesión porque un XSS los puede leer.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [03 · HTTP](../03-backend/02-http.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Location

También: server, bloque location, cabecera Location

Bloque de configuración de Nginx que decide qué hacer con las URLs que coinciden con un patrón. Gana la coincidencia exacta (`=`), luego el prefijo más largo, salvo que coincida una regex.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · HTTP](../03-backend/02-http.md)

### Lock

También: locks, cerrojo, mutex, bloqueo exclusivo, bloqueos

Mecanismo de la base de datos que impide que otras operaciones toquen una tabla o fila mientras se modifica. Un bloqueo largo en una tabla crítica deja la aplicación esperando.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*lock contention* → [Contención de locks](C.md#contención-de-locks)

### Lock de lectura/escritura

También: read-write lock, RWLock

Lock que permite muchos lectores a la vez pero un solo escritor, y ningún lector mientras alguien escribe.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### Lock distribuido

También: distributed lock, lock, locks, bloqueo distribuido

Mecanismo para que, entre varias instancias, solo una haga algo a la vez (por ejemplo, con `SET key value NX EX` en Redis). No da garantías fuertes ante fallos de red o pausas largas.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Caché](../03-backend/09-cache.md)

### lock_timeout

Ajuste de PostgreSQL que limita cuánto espera una operación para conseguir un bloqueo; si no lo consigue, falla en vez de dejar la cola de peticiones esperando.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Lockfile

También: lockfiles, package-lock.json, archivo de bloqueo, fichero de bloqueo

Archivo que fija la versión exacta de cada dependencia instalada (como package-lock.json o poetry.lock) para que todas las instalaciones sean iguales y los cambios se vean en el diff.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### lodash

Librería de utilidades de JavaScript. Importarla entera (`import _ from 'lodash'`) para usar una función infla el bundle.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*log* → [Stream](S.md#stream)

### Log de eventos

También: event log, registro de eventos

Lista ordenada e inmutable de todo lo que ha pasado en una entidad (jugadas, cambios). Permite reconstruir el estado aplicando los eventos en orden.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*log de ventana deslizante* → [Sliding window log](S.md#sliding-window-log)

### Log distribuido

También: distributed log, log particionado

Registro de eventos en el que solo se añaden datos al final, repartido entre varias máquinas. Los consumidores lo leen en orden; es la idea base de Kafka.

Aparece en: [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

### Log estructurado

También: logs estructurados, structured logging

Registro de un evento como JSON con campos (`level`, `msg`, `requestId`, `durationMs`) en vez de una frase libre. Permite buscar y cruzar logs fácilmente.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

*log level* → [Nivel de log](N.md#nivel-de-log)

### Log replicado

También: replicated log

Lista ordenada de operaciones que todos los nodos de un clúster de consenso aplican en el mismo orden, de modo que todos llegan al mismo estado.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*logarítmica* → [O(log n)](O.md#olog-n)

### Lógica de tres valores

También: three-valued logic, lógica de 3 valores

En SQL, una comparación puede ser verdadera, falsa o desconocida (cuando interviene `NULL`). Por eso `NULL = NULL` no es verdadero y se usa `IS NULL`.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Logpoint

También: logpoints

Punto del debugger que imprime un mensaje cuando la ejecución pasa por esa línea, sin pararla y sin tocar el código.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Logs

También: log, registros, logging

Mensajes que un programa escribe mientras funciona para dejar constancia de lo que pasa. Son la forma principal de saber qué ocurrió en producción.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Logs de auditoría

También: audit logs, auditoría

Registros de quién hizo qué y cuándo en un sistema. Tras una filtración permiten ver qué hizo el atacante con la credencial.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*London school* → [Escuela de Londres](E.md#escuela-de-londres)

### Long Function

También: función larga

Code smell: una función tan larga que necesita comentarios de sección para entenderse. Se arregla con *Extract Function*.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Long Parameter List

También: lista larga de parámetros

Code smell: funciones con muchos parámetros (6 o más, varios booleanos), difíciles de llamar bien. Se suele arreglar con *Introduce Parameter Object*.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Long polling

También: polling largo

Técnica en la que el cliente pide datos y el servidor retiene la respuesta hasta que hay algo nuevo; después el cliente vuelve a pedir. Simula el push con HTTP normal; se usa como fallback.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Long task

También: tarea larga, long tasks

Tarea que ocupa el hilo principal más de 50 ms. Durante ella la página no responde, y empeora el INP.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*longest common subsequence* → [Subsecuencia común más larga](S.md#subsecuencia-común-más-larga)

### Longest prefix match

También: coincidencia de prefijo más largo

Regla que elige, entre varias entradas que encajan, la que comparte el prefijo más largo con lo buscado. La usan los routers IP y algunos enrutadores HTTP.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Loop

También: loop de entrevistas, onsite

Bloque de tres a cinco entrevistas seguidas (código, diseño, behavioral...) que se hace tras pasar los primeros filtros. Con las señales de todo el loop se decide si te contratan y a qué nivel.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

*los K mayores* → [Top K](T.md#top-k)

*los nueves* → [Nueves](N.md#nueves)

### Lost update

También: actualización perdida

Anomalía en la que dos transacciones leen un valor, lo modifican y escriben, y una de las dos escrituras se pierde.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*lotes* → [Batch](B.md#batch)

### Lotes pequeños

También: small batches, trabajar en lotes pequeños

Práctica de entregar el trabajo en cambios pequeños y frecuentes en vez de grandes y espaciados. Facilita revisar, detectar errores y deshacer.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md)

*LRU* → [Caché LRU](C.md#caché-lru)

### @lru_cache

También: @cache, functools.cache

Decoradores de Python que memoizan una función: guardan el resultado para cada combinación de argumentos y lo devuelven sin recalcular.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### lsof

Comando de Unix que lista los ficheros, sockets y puertos abiertos por los procesos. Sirve para encontrar fugas de descriptores o quién usa un puerto (lsof -i :8080).

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### LSP

*Language Server Protocol* · También: language server

Estándar con el que un editor habla con un servidor que entiende un lenguaje (tsserver, gopls, pyright...). Gracias a él cualquier editor ofrece ir a la definición, buscar referencias o renombrar con significado, no solo como texto.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

*Lua* → [Script Lua](S.md#script-lua)

### Lua (scripts en Redis)

También: Lua, script Lua

Lenguaje de scripting que Redis ejecuta de forma atómica: un script Lua puede leer, calcular y escribir en una sola llamada, sin condiciones de carrera.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
