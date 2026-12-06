# Diccionario · W

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*%w* → [Error envuelto](E.md#error-envuelto)

### W3C

*World Wide Web Consortium*

Organización que crea los estándares de la web, como HTML, CSS, WCAG o ARIA. Sus Community Groups publican informes que no son estándares formales.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*W3C Trace Context* → [traceparent](T.md#traceparent)

### WAF

*Web Application Firewall*

Cortafuegos que filtra el tráfico HTTP con reglas para bloquear ataques antes de que lleguen a la aplicación.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*WAI-ARIA* → [ARIA](A.md#aria)

*WaitGroup* → [sync.WaitGroup](S.md#syncwaitgroup)

*warm-up* → [Calentamiento](C.md#calentamiento)

*waste* → [Desperdicio](D.md#desperdicio)

### Watch

También: expresión watch

Expresión que el debugger recalcula y muestra en cada paso de la ejecución.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*waterfall* → [Cascada](C.md#cascada)

### WCAG

*Web Content Accessibility Guidelines* · También: WCAG 2.2

Estándar del W3C para accesibilidad web, con cuatro principios (perceptible, operable, comprensible, robusto) y criterios de éxito en niveles A, AA y AAA. La versión vigente es la 2.2 (2023) y el objetivo habitual es AA.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### WCAG 3

También: WCAG 3.0

Siguiente versión de las pautas de accesibilidad del W3C, todavía en borrador en 2026. Su dirección: resultados medibles y más peso de la experiencia real. No sustituye a WCAG 2 por ahora.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*weak typing* → [Tipado fuerte](T.md#tipado-fuerte)

### Web Components

También: custom elements, elementos personalizados

Estándar del navegador para crear elementos HTML propios (`<s-button>`) que funcionan con cualquier framework o sin ninguno. Ganan portabilidad a cambio de peor integración con el SSR y las herramientas de cada framework.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### Web crawler

También: crawler, araña web

Programa que recorre la web descargando páginas, extrayendo sus enlaces y encolándolos para descargar después.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · System design](../06-system-design/README.md)

*Web Vitals* → [Core Web Vitals](C.md#core-web-vitals)

### Web Worker

También: Web Workers

Hilo de JavaScript en segundo plano, separado del hilo principal, para cálculos pesados sin congelar la interfaz. No puede tocar el DOM directamente.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*web-vitals* → [Core Web Vitals](C.md#core-web-vitals)

### WebAIM Million

También: WebAIM

Informe anual de WebAIM que analiza la accesibilidad de las páginas de inicio del millón de webs más visitadas. El bajo contraste aparece como el fallo más frecuente.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### WebAuthn

*Web Authentication* · También: Web Authentication API, navigator.credentials

Estándar del W3C y API del navegador (`navigator.credentials.create()/get()`) para registrar y usar passkeys y llaves de seguridad.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Webhook

También: webhooks

Petición HTTP que un servicio externo envía a tu sistema para avisarte de un evento (por ejemplo, un pago confirmado). Puede llegar repetida o desordenada, así que se procesa de forma idempotente.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

*WebP* → [AVIF](A.md#avif)

### webpack

Empaquetador (bundler) de JavaScript muy extendido, extensible con plugins.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### WebRTC

*Web Real-Time Communication*

Tecnología del navegador para comunicación en tiempo real de audio, vídeo y datos, normalmente directa entre usuarios y sobre UDP.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

### WebSocket

También: WebSockets, wss://, ws

Protocolo (RFC 6455) que mantiene una conexión bidireccional y persistente sobre TCP, iniciada como una petición HTTP con `Upgrade`. Permite que servidor y cliente se envíen mensajes en cualquier momento (chat, juegos).

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### WebTransport

API web moderna sobre HTTP/3 para enviar datos en ambos sentidos entre navegador y servidor, con flujos fiables y no fiables.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*Well-Architected* → [AWS Well-Architected](A.md#aws-well-architected)

### Well-Architected Framework

También: AWS Well-Architected, Reliability pillar

Guía de buenas prácticas de AWS (y equivalentes en Google Cloud) organizada en pilares como fiabilidad, seguridad y coste.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### WHERE

También: cláusula WHERE

Cláusula de SQL que filtra qué filas devuelve o modifica una consulta. Si las columnas del filtro tienen índice, la base de datos no tiene que recorrer toda la tabla.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*whitelist* → [Lista blanca](L.md#lista-blanca)

*wide column* → [Cassandra](C.md#cassandra)

### Wide events

También: eventos anchos, eventos estructurados anchos

Eventos de telemetría con muchos campos de contexto (usuario, versión, feature flag, tamaño del pedido...) que permiten filtrar y hacer preguntas nuevas después.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

### Wide-column

También: columna ancha, wide column

Tipo de base de datos que organiza los datos por clave de partición y columnas flexibles, pensada para escrituras masivas y consultas diseñadas de antemano. Ejemplos: Cassandra, ScyllaDB, Bigtable.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

*windowing* → [Virtualización de listas](V.md#virtualización-de-listas)

*Windsurf* → [Devin Desktop](D.md#devin-desktop)

### WIP

*Work In Progress* · También: trabajo en curso, límite de WIP

Trabajo empezado y aún no terminado. Kanban pone límites de WIP por columna porque empezar menos cosas hace que se terminen antes y destapa los cuellos de botella.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

### with

También: with open, gestor de contexto, context manager

Bloque de Python (`with open(...) as f:`) que garantiza que un recurso se cierra al salir, aunque haya un error.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*with lock:* → [synchronized](S.md#synchronized)

### WITH RECURSIVE

También: CTE recursiva, consulta recursiva

Construcción de SQL que permite consultas recursivas, por ejemplo recorrer hasta el final una jerarquía guardada con parent_id.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Work item age

También: edad del elemento

Cuánto tiempo lleva abierto un elemento que todavía no ha terminado. Ayuda a detectar trabajo atascado.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*Workday* → [ATS](A.md#ats)

### Worker

También: workers, trabajador

Proceso que corre aparte del servidor web y hace trabajo en segundo plano: consume mensajes de una cola (enviar un email, generar un PDF) para que el usuario no tenga que esperar.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### Worker threads

También: worker, workers, hilos de trabajo

Hilos o procesos auxiliares que hacen trabajo en segundo plano. En Node.js, los worker threads ejecutan JavaScript pesado en paralelo sin bloquear el event loop.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

### Workflow

También: flujo de trabajo, workflows

Tiene dos sentidos aquí. En CI, archivo que define qué jobs se ejecutan y cuándo (por ejemplo, en GitHub Actions). En productos con LLM, sistema en el que el modelo y las herramientas siguen pasos fijados en código, frente a un agente que decide sus pasos.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### Workflow duradero

También: durable workflow, motor de workflows, durable execution

Motor que ejecuta procesos de varios pasos guardando su estado, para reanudarlos tras fallos o esperas largas. Ejemplos: Temporal, AWS Step Functions.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*workflow_dispatch* → [Evento de workflow](E.md#evento-de-workflow)

*workflows* → [GitHub Actions](G.md#github-actions)

*workload identity* → [Identidad de carga de trabajo](I.md#identidad-de-carga-de-trabajo)

*workspaces* → [package.json](P.md#packagejson)

*worktree* → [git worktree](G.md#git-worktree)

*worktrees* → [git worktree](G.md#git-worktree)

*worm* → [Gusano](G.md#gusano)

*worst case* → [Caso peor](C.md#caso-peor)

*Wrangler* → [Cloudflare Workers](C.md#cloudflare-workers)

*wrangler.toml* → [Cloudflare Workers](C.md#cloudflare-workers)

*wrapped error* → [Error envuelto](E.md#error-envuelto)

### Write skew

Anomalía de concurrencia en la que dos transacciones leen los mismos datos, deciden por separado y escriben en filas distintas, dejando un estado que ninguna habría permitido sola. Ejemplo: dos médicos se quitan de guardia a la vez y no queda ninguno.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Write-ahead log

*Write-Ahead Log* · También: WAL

Registro donde se anota cada cambio antes de aplicarlo, para recuperar el estado tras una caída.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Write-back

También: write-behind

Patrón de caché en el que se escribe solo en la caché y se vuelca a la base de datos después. Es rápido, pero si la caché cae antes del volcado se pierden datos.

Aparece en: [03 · Caché](../03-backend/09-cache.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Write-through

Estrategia de caché en la que cada escritura va a la caché y a la base de datos a la vez. La caché siempre está al día, a costa de escrituras más lentas.

Aparece en: [03 · Caché](../03-backend/09-cache.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*ws* → [Socket.IO](S.md#socketio)

### WWW-Authenticate

Cabecera que acompaña a un 401 e indica qué tipo de autenticación espera el servidor.

Aparece en: [03 · HTTP](../03-backend/02-http.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
