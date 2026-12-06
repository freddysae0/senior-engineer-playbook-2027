# Diccionario · E

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

### E/S

*Entrada/Salida* · También: I/O, IO

Operaciones que leen o escriben fuera de la CPU y la memoria: disco, red, base de datos. El trabajo limitado por E/S pasa casi todo el tiempo esperando.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*E2E* → [Test end-to-end](T.md#test-end-to-end)

*E2EE* → [Cifrado de extremo a extremo](C.md#cifrado-de-extremo-a-extremo)

### Eager loading

También: carga ansiosa, select_related, prefetch_related, include, JOIN FETCH

Pedir los datos relacionados por adelantado en la misma consulta o en una segunda agrupada (`select_related`, `include`, `JOIN FETCH`). Es la solución al N+1.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### EARS

*Easy Approach to Requirements Syntax*

Plantilla para escribir requisitos sin ambigüedad: `WHEN [condición] THE SYSTEM SHALL [comportamiento]`. Cada requisito queda comprobable y se convierte en caso de test.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### eBPF

*extended Berkeley Packet Filter* · También: BPF

Tecnología de Linux que permite ejecutar pequeños programas verificados dentro del kernel para observar y medir el sistema (red, syscalls, rendimiento) sin reiniciarlo ni cambiar el kernel.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### EC2

*Elastic Compute Cloud* · También: Compute Engine

Servicio de máquinas virtuales de AWS. Su equivalente en Google Cloud es Compute Engine y en Azure, Virtual Machines.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*ECB* → [Modo ECB](M.md#modo-ecb)

*ECC* → [Curvas elípticas](C.md#curvas-elípticas)

### ECS

*Elastic Container Service* · También: Amazon ECS, Fargate

Orquestador de contenedores gestionado de AWS. Con Fargate ni siquiera gestionas las máquinas: solo defines el contenedor y AWS lo ejecuta.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*Ed25519* → [Curvas elípticas](C.md#curvas-elípticas)

*EDA* → [Arquitectura orientada a eventos](A.md#arquitectura-orientada-a-eventos)

*edad del elemento* → [Work item age](W.md#work-item-age)

*edge* → [CDN](C.md#cdn)

*edge case* → [Caso límite](C.md#caso-límite)

### Edge functions

También: edge computing, computación en el borde, borde

Código que se ejecuta en los servidores de la CDN, cerca del usuario, en lugar de en tu servidor central. Permite lógica y contenido dinámico con poca latencia.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*edge validation* → [Validación en el borde](V.md#validación-en-el-borde)

*edit distance* → [Distancia de edición](D.md#distancia-de-edición)

*editor* → [IDE](I.md#ide)

### Efecto de selección

También: sesgo de selección, selection bias

Distorsión que aparece cuando los casos estudiados no son representativos, por ejemplo si los participantes evitan enviar las tareas que no quieren hacer sin IA.

Aparece en: [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md)

### Efecto novedad

También: novelty effect

Mejora temporal en las métricas solo porque algo es nuevo y llama la atención, que desaparece con el tiempo.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

### Efecto secundario

También: side effect, efectos secundarios, efectos externos

Algo que hace un código además de devolver un valor: modificar una variable global, escribir en el DOM, hacer una petición. Un módulo con efectos al importarse no se puede eliminar con tree shaking.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*$effect* → [Svelte](S.md#svelte)

*Either* → [Result](R.md#result)

*ejecución duradera* → [Durable execution](D.md#durable-execution)

### Ejecución remota de código

También: RCE, remote code execution

Vulnerabilidad que permite a un atacante ejecutar sus propios comandos en tu servidor o máquina. Puede ocurrir si pasas la salida de un modelo a una shell sin validar.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

*ejecutable* → [Binario](B.md#binario)

*ejecutar .ts en Node* → [Type stripping](T.md#type-stripping)

*ejecutor de tests* → [Test runner](T.md#test-runner)

### Ejercer

También: ejercer opciones, exercise

Usar una opción sobre acciones: pagar el precio de strike y convertirla en acciones reales. Muchas empresas dan un plazo limitado para hacerlo si te vas.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

### Ejercicio para casa

También: take-home, prueba para casa, pruebas para casa

Proyecto pequeño que haces en casa (de 2 a 8 horas) y luego defiendes en una entrevista. Con IA, el código demuestra poco; lo que cuenta es explicar tus decisiones y ampliarlo en vivo.

Aparece en: [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

*EKS* → [Kubernetes gestionado](K.md#kubernetes-gestionado)

*el ejemplo como especificación* → [Specification by Example](S.md#specification-by-example)

### Elasticsearch

También: OpenSearch

Motor de búsqueda y analítica basado en un índice invertido, con búsqueda de texto completo, filtros, agregaciones y búsqueda vectorial. Desde agosto de 2024 vuelve a ofrecer licencia open source (AGPL).

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · System design](../06-system-design/README.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*elementos personalizados* → [Web Components](W.md#web-components)

*elementos terminados* → [Throughput](T.md#throughput)

*Elements* → [Stripe Elements](S.md#stripe-elements)

*Elevation of privilege* → [STRIDE](S.md#stride)

*elevator pitch* → [Pitch](P.md#pitch)

### Eliminación de código muerto

También: dead code elimination

Optimización del compilador que borra código cuyo resultado no se usa. En un benchmark mal escrito puede eliminar justo lo que querías medir.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Elixir

Lenguaje funcional que corre sobre la máquina virtual de Erlang y usa su modelo de actores.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Eloquent

ORM de Laravel (PHP), basado en el patrón Active Record.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Embedding

También: embeddings, vector de embedding, vector semántico

Lista de números que representa el significado de un texto (o imagen) de forma que textos parecidos tienen vectores cercanos. Es la base de la búsqueda semántica y del RAG.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

### Embudo de contratación

También: embudo, hiring funnel, funnel

La secuencia de filtros entre enviar el CV y recibir la oferta (recruiter, prueba técnica, loop, hiring manager, oferta). Se llama embudo porque en cada paso queda menos gente.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*Emotion* → [CSS-in-JS](C.md#css-in-js)

*empaquetador* → [Bundler](B.md#bundler)

*emparejamiento de jugadores* → [Matchmaking](M.md#matchmaking)

*emparejarse* → [Pair programming](P.md#pair-programming)

### EN 301 549

Norma técnica europea de accesibilidad para productos y servicios TIC que da presunción de conformidad con el EAA. Remite a WCAG; su versión 4.1.1 (2026) se alinea con WCAG 2.2 AA.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*en build* → [Build](B.md#build)

*en ejecución* → [Runtime](R.md#runtime)

### En el sitio

También: in-place, in place

Algoritmo que trabaja sobre los propios datos sin copiarlos a otra estructura, usando solo una memoria extra mínima.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*en local* → [On-premise](O.md#on-premise)

*en lotes* → [Batch](B.md#batch)

*en runtime* → [Runtime](R.md#runtime)

*en streaming* → [Streaming](S.md#streaming)

### Encadenamiento

También: chaining, separate chaining

Forma de resolver colisiones en un hash map: cada cubo guarda una pequeña lista con todas las claves que caen en él.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*encadenamiento de prompts* → [Prompt chaining](P.md#prompt-chaining)

*encadenamiento opcional* → [Optional chaining](O.md#optional-chaining)

### Encapsulación

También: encapsulamiento

Ocultar el estado interno de un objeto detrás de una interfaz pública, para poder cambiar la implementación sin romper a quien lo usa.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*encode/httpx* → [httpx](H.md#httpx)

*encoger* → [Shrinking](S.md#shrinking)

**_encrypted* → [Cifrado a nivel de campo](C.md#cifrado-a-nivel-de-campo)

*encryption* → [Cifrado](C.md#cifrado)

*encryption at rest* → [Cifrado en reposo](C.md#cifrado-en-reposo)

*encryption in transit* → [Cifrado en tránsito](C.md#cifrado-en-tránsito)

*encuesta de Stack Overflow* → [Stack Overflow Developer Survey](S.md#stack-overflow-developer-survey)

*end of life* → [Fin de vida](F.md#fin-de-vida)

*end-to-end* → [Test end-to-end](T.md#test-end-to-end)

*end-to-end encryption* → [Cifrado de extremo a extremo](C.md#cifrado-de-extremo-a-extremo)

### Endpoint

También: endpoints, punto de acceso, ruta

Una dirección concreta de una API (método + ruta, como `GET /orders/42`) que atiende un tipo de petición. También se llama así a la URL donde recibes webhooks.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Engineering Manager

También: EM, manager de ingeniería

Persona que dirige a un equipo de ingenieros: contratación, desarrollo de carrera, prioridades y salud del equipo. Mide su éxito por el del equipo, no por su código.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md)

*engines* → [package.json](P.md#packagejson)

*enrutado* → [Router](R.md#router)

### Enrutado de modelos

También: model routing, enrutado por dificultad

Elegir un modelo distinto según la tarea: uno pequeño y barato para lo fácil, uno grande para lo difícil, para reducir coste sin perder calidad.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

*enrutador* → [Router](R.md#router)

*enrutamiento* → [Router](R.md#router)

### Ensamblador

También: assembly, asm

Lenguaje de bajo nivel que representa las instrucciones de la CPU con nombres legibles (mov, add) en lugar de números binarios.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Ensayo controlado aleatorizado

También: RCT, ensayo aleatorizado, randomized controlled trial

Experimento en el que se reparte al azar a los participantes o las tareas entre un grupo que recibe el tratamiento (por ejemplo, usar IA) y otro que no. Es el diseño que mejor permite hablar de causa y efecto.

Aparece en: [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

*ensemble programming* → [Mob programming](M.md#mob-programming)

*entero seguro* → [Number.MAX_SAFE_INTEGER](N.md#numbermax_safe_integer)

### Entidad

También: entidades, entity

Cada "sustantivo" del sistema que guarda datos: Usuario, URL, Mensaje, Sala. Nombrarlas antes de dibujar ayuda a definir la API y el modelo de datos.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*entidades anémicas* → [Modelo anémico](M.md#modelo-anémico)

### Entity Framework

También: EF, DbContext

ORM oficial de .NET. Su DbContext actúa como unidad de trabajo que rastrea cambios y los guarda juntos.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

*entorno aislado* → [Sandbox](S.md#sandbox)

*entorno de desarrollo* → [IDE](I.md#ide)

*entorno de ejecución* → [Runtime](R.md#runtime)

*entorno de staging* → [Staging](S.md#staging)

*entornos edge* → [Cloudflare Workers](C.md#cloudflare-workers)

### Entra ID

También: Azure AD

Servicio de identidad de Microsoft (antes Azure Active Directory) que, junto con RBAC, gestiona usuarios y permisos en Azure.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*entrega at-least-once* → [At-least-once](A.md#at-least-once)

### Entrega continua

También: continuous delivery, CD

Práctica en la que cada cambio que pasa el pipeline queda listo para producción, y desplegar es una decisión que se toma con un botón.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*entrevista algorítmica* → [Ronda algorítmica](R.md#ronda-algorítmica)

*entrevista asistida por IA* → [Ronda con IA permitida](R.md#ronda-con-ia-permitida)

*entrevista behavioral* → [Behavioral](B.md#behavioral)

### Entrevista con IA permitida

También: AI-Assisted Coding, AI-assisted coding interview

Ronda de entrevista técnica en la que el candidato trabaja con un asistente de IA. Se evalúa cómo descompone el problema, qué pide a la IA y cómo verifica lo que devuelve.

Aparece en: [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

*entrevista conductual* → [Behavioral](B.md#behavioral)

*entrevista de código* → [Coding en vivo](C.md#coding-en-vivo)

*entrevista de práctica* → [Simulacro](S.md#simulacro)

*entrevista de system design* → [System design](S.md#system-design)

### Entrevista estructurada

También: structured interviewing

Entrevista en la que todos los candidatos reciben las mismas preguntas y se puntúan con la misma rúbrica, para que la comparación sea más justa y menos subjetiva.

Aparece en: [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

*entry point* → [Punto de entrada](P.md#punto-de-entrada)

### Entrypoint

También: entrypoints, punto de entrada, puertas de entrada

Punto donde el sistema empieza a ejecutar tu código: `main`, el arranque del servidor, el registro de rutas, el consumidor de una cola, un comando de CLI o un cron.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Enum

También: enums, enumeración

Tipo con una lista cerrada de valores posibles, como `status` con `pending`, `paid` o `cancelled`. Evita valores inventados.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

### Enumeración de usuarios

También: user enumeration

Fallo en el que la aplicación revela si un email o usuario existe (por mensajes de error distintos), lo que ayuda a preparar ataques.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*env* → [Variables de entorno](V.md#variables-de-entorno)

*env var* → [Variable de entorno](V.md#variable-de-entorno)

*.env.example* → [Variables de entorno](V.md#variables-de-entorno)

### Envelope encryption

También: cifrado de sobre, cifrado envolvente

Técnica en la que cifras los datos con una clave de datos y esa clave, a su vez, se cifra con una clave maestra del KMS. Así la clave maestra nunca sale del KMS.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

*envenenamiento de datos* → [Data and Model Poisoning](D.md#data-and-model-poisoning)

*envidia de funcionalidad* → [Feature Envy](F.md#feature-envy)

### Environment

También: entorno, environment: production

En GitHub Actions, entorno de despliegue (staging, production) que puede exigir aprobación de revisores y tener sus propios secretos. Un environment con revisores convierte el despliegue en entrega continua.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*environment variable* → [Variable de entorno](V.md#variable-de-entorno)

*environment variables* → [Variables de entorno](V.md#variables-de-entorno)

### Envoy

También: Envoy proxy

Proxy L4/L7 de alto rendimiento, base de muchos service mesh (como Istio) y gateways. Ofrece algoritmos de balanceo avanzados (least request, ring hash, Maglev) y outlier detection.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Envoy Gateway

Proyecto que usa Envoy como API gateway para Kubernetes, configurado con la Gateway API estándar.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*EOL* → [Fin de vida](F.md#fin-de-vida)

*epoch* → [Timestamp](T.md#timestamp)

*epsilon* → [Tolerancia](T.md#tolerancia)

*equals* → [Igualdad de valor y de referencia](I.md#igualdad-de-valor-y-de-referencia)

### equals y hashCode

También: hashCode, equals

Métodos de Java para la igualdad de objetos. Si redefines `equals` sin `hashCode`, los objetos fallan en `HashMap` y `HashSet`.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Equipo de plataforma

También: platform team, plataforma interna, grupo de plataforma

Equipo que construye y mantiene la infraestructura interna (CI/CD, Kubernetes, observabilidad) que usan los demás equipos de producto.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*equipo de selección* → [Talent acquisition](T.md#talent-acquisition)

### Equity

También: acciones, participación

Parte de la compensación en acciones de la empresa (RSUs u opciones). Puede ser la mayor parte del paquete y también la más incierta.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### Erlang / Elixir

También: Erlang, Elixir, BEAM

Lenguajes que corren sobre la máquina virtual BEAM, diseñados para millones de procesos ligeros aislados que se comunican por mensajes. Discord y WhatsApp los usan para tiempo real.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md), [06 · System design](../06-system-design/README.md)

### Erlang/OTP

También: Erlang, OTP

Lenguaje y conjunto de librerías para sistemas concurrentes y tolerantes a fallos, basados en actores y supervisores. Nació en telecomunicaciones.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### ERP

*Enterprise Resource Planning*

Software de gestión empresarial que integra contabilidad, compras, inventario, RR. HH., etc. (SAP, por ejemplo). Ejemplo clásico de sistema legado con el que integrarse.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*error* → [Nivel de log](N.md#nivel-de-log)

*error analysis* → [Análisis de errores](A.md#análisis-de-errores)

### Error budget

También: presupuesto de errores, error budgets

Cantidad de fallo que el SLO permite en un periodo: con un SLO del 99,9%, el 0,1% de las peticiones. Si queda, el equipo puede arriesgar; si se agota, la prioridad pasa a ser fiabilidad.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*error budget policy* → [Política de error budget](P.md#política-de-error-budget)

### Error de dominio

También: DomainError, AppError, error esperado

Error previsto de la lógica de negocio ('no hay stock') con un código estable que se devuelve al cliente con un 4xx. Se distingue de los errores inesperados (bugs), que dan 500.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### Error envuelto

También: %w, errors.Is, errors.As, wrapped error

En Go, error que contiene a otro (`fmt.Errorf("...: %w", err)`). `errors.Is` y `errors.As` buscan dentro de la cadena un error concreto o de un tipo concreto.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*error handler* → [Manejador de errores central](M.md#manejador-de-errores-central)

*error por uno* → [Off-by-one](O.md#off-by-one)

### Error silenciado

También: errores silenciados, swallowed error, tragarse el error

Error que el código captura y oculta (catch vacío, devolver `null` o `[]`) en vez de propagarlo o registrarlo. Convierte un fallo claro en datos corruptos o comportamientos raros.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### Error transitorio

También: error permanente, transient error

Fallo pasajero (un timeout puntual, un `503`) que probablemente desaparezca si se reintenta. Es el único tipo de error que conviene reintentar.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*error.cause* → [Causa encadenada](C.md#causa-encadenada)

### Errores 5xx

También: 5xx, error 500

Códigos de estado HTTP del 500 al 599, que indican un fallo del servidor (no del cliente). Su proporción es un SLI de disponibilidad típico.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

*errores silenciados* → [catch vacío](C.md#catch-vacío)

*ES256* → [HS256](H.md#hs256)

### Escalabilidad

También: scalability, escalar

Capacidad de un sistema para atender más carga añadiendo recursos.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

### Escalada de privilegios

También: elevation of privilege, privilege escalation, escalar privilegios

Conseguir más permisos de los que se tienen legítimamente, por ejemplo pasar de usuario normal a administrador.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Escalado

También: escalar un sistema, escalabilidad, scaling

Capacidad de un sistema de soportar más carga añadiendo recursos, ya sea máquinas más grandes (vertical) o más máquinas (horizontal).

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### Escalado (de incidentes)

También: escalation, escalar

Pasar un problema a otra persona o equipo con más conocimiento o autoridad cuando quien está de guardia no puede resolverlo.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*escalado automático* → [Autoscaling](A.md#autoscaling)

### Escalado horizontal

También: escalar horizontalmente, horizontal scaling, scale out

Hacer crecer un sistema añadiendo más máquinas y repartiendo el trabajo entre ellas. Da redundancia y crecimiento casi lineal, pero exige servicios sin estado o datos particionados.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Escalado vertical

También: scale up, vertical scaling

Hacer crecer un sistema poniendo una máquina más grande (más CPU, RAM o disco). Es simple, pero tiene techo de hardware y esa máquina es un punto único de fallo.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · System design](../06-system-design/README.md)

### Escalar a cero

También: scale to zero

Capacidad de no tener ninguna instancia en marcha (ni coste) cuando no hay tráfico.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Escalar un incidente

También: escalation, escalar a otro equipo

Avisar e implicar a otras personas o equipos con más conocimiento o autoridad cuando no puedes resolver un problema solo. No confundir con escalar un sistema.

Aparece en: [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

*escalera de carrera* → [Career ladder](C.md#career-ladder)

### Escaneo de dependencias

También: dependency scanning, SCA

Comprobación automática de las librerías de un proyecto para detectar versiones con vulnerabilidades conocidas o paquetes sospechosos.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### Escaneo de secretos

También: secret scanning, Gitleaks, TruffleHog

Comprobación automática que busca contraseñas, claves de API y tokens metidos por error en el código o en el historial de Git, para bloquearlos antes de que se publiquen.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*escaneo secuencial* → [Seq Scan](S.md#seq-scan)

### Escáner de dependencias

También: dependency scanner

Herramienta, normalmente en CI, que revisa las dependencias de un proyecto en busca de vulnerabilidades conocidas o paquetes sospechosos.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### Escapado

También: escaping, escapar

Transformar caracteres especiales para que se traten como texto y no como código en un contexto concreto (HTML, SQL, shell). Debe hacerse según el contexto de salida.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Escapar

También: escape, escaping, codificación de salida

Convertir caracteres especiales (`<`, `>`, `"`) en texto inofensivo para que no se interpreten como HTML o código. JSX y Vue lo hacen por defecto con el texto interpolado.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*escape hatch* → [Vía de escape](V.md#vía-de-escape)

### Escenario de calidad

También: quality scenario, escenarios de calidad

Descripción medible de un atributo de calidad con estímulo, entorno, artefacto, respuesta y medida: «con 10.000 usuarios en hora punta, la búsqueda responde en <500 ms el 99 % de las veces».

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

### Escenario declarativo

También: escenario imperativo, declarativo vs imperativo

Escenario que describe qué ocurre en términos de negocio ("cuando el cliente paga") y no cómo se hace en la interfaz ("hago clic en el botón azul"), que sería imperativo. Los declarativos son más estables.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*escribir y renombrar* → [Renombrado atómico](R.md#renombrado-atómico)

### Escritura doble

También: dual write, doble escritura

Fase de una migración en la que el código escribe a la vez en la estructura vieja y en la nueva, para que ambas estén al día mientras conviven.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

### Escritura dual

También: dual write

Problema de escribir en dos sistemas (base de datos y broker) sin transacción común: uno puede fallar y el otro no, dejando datos inconsistentes.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Escuela de Chicago

También: Chicago school, TDD clásico, clasicista

Estilo de TDD que trabaja de dentro hacia fuera, usa objetos reales siempre que puede y comprueba el estado resultante. Sus tests aguantan bien los refactors.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Escuela de Londres

También: London school, mockist, TDD mockist

Estilo de TDD que trabaja de fuera hacia dentro y usa mocks para los colaboradores, comprobando qué se llamó y con qué. Sus tests se rompen más al refactorizar porque dependen de la estructura interna.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Escuela mockista

También: mockist, escuela clásica, London school, Detroit school

Dos estilos de testing descritos por Martin Fowler: la escuela clásica usa objetos reales y verifica el estado final; la mockista sustituye colaboradores por mocks y verifica las interacciones.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### ESLint

Linter más usado para JavaScript y TypeScript. Admite reglas propias, como prohibir colores literales en un design system.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### eslint-disable

También: @ts-ignore, # type: ignore, noqa

Comentarios que desactivan el linter o el type checker en una línea o archivo (`eslint-disable`, `@ts-ignore`, `# type: ignore`, `noqa`). En un PR de un agente, suelen ser una forma de "hacer pasar" algo.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### ESM

*ECMAScript Modules* · También: ES Modules, import/export

Sistema de módulos estándar de JavaScript con `import` y `export`. Su estructura estática permite el tree shaking.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### Espacio de color

También: colorSpace, color space, sRGB

Sistema que define cómo se representan los colores con números (sRGB, Display P3, OKLCH). En DTCG el color es un objeto con `colorSpace` y `components` en lugar de un hex.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*espacio de usuario* → [Modo kernel](M.md#modo-kernel)

### Especificación

También: spec, especificar, especificación para agentes, specs

Descripción escrita y precisa de lo que hay que construir. Un agente de IA ejecuta muy bien una especificación, también una mala, así que la calidad de la spec importa más que nunca.

Aparece en: [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md)

*especificación DTCG 2025.10* → [DTCG](D.md#dtcg)

*especificación por ejemplos* → [Specification by Example](S.md#specification-by-example)

### Especificidad

También: specificity

Peso de un selector CSS que decide qué regla gana cuando varias aplican: un ID pesa más que una clase, y una clase más que un elemento. Las cascade layers se evalúan antes que ella.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

*esperas automáticas* → [Auto-waiting](A.md#auto-waiting)

*espía* → [Spy](S.md#spy)

### Esquema

También: schema, esquemas, esquema de base de datos, esquema de datos

Definición de la estructura de los datos: en una base de datos, sus tablas, columnas, tipos y restricciones; en validación, la forma que deben tener los datos (por ejemplo, un esquema de zod).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*esquema del escenario* → [Scenario Outline](S.md#scenario-outline)

### Esquema JSON

También: JSON Schema

Descripción formal de la forma que debe tener un JSON: campos, tipos y cuáles son obligatorios. Se usa para declarar herramientas y para exigir salidas estructuradas.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*estable* → [Ordenación estable](O.md#ordenación-estable)

### Estadísticamente significativo

También: significancia estadística

Se dice de una diferencia que es poco probable que se deba al azar. Que una diferencia no lo sea no prueba que no exista; quizá la muestra era pequeña.

Aparece en: [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

*estadísticas* → [Planificador](P.md#planificador)

### Estado compartido mutable

También: shared mutable state, estado compartido, estado mutable compartido

Datos que varias partes del programa (o varios hilos) pueden leer y modificar a la vez. Es una fuente clásica de bugs difíciles, como las condiciones de carrera.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

### Estado de servidor

También: server state

Datos cuya fuente de verdad está en el backend (usuarios, pedidos). En el cliente es una caché: puede quedar obsoleto, hay que revalidarlo y deduplicar peticiones. Lo gestionan librerías como TanStack Query.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### Estado de Terraform

También: state, terraform.tfstate, tfstate

Fichero donde Terraform u OpenTofu guarda la relación entre lo declarado y los recursos reales que creó. Suele contener secretos en texto plano: va en un backend remoto, cifrado y con bloqueo, nunca en git.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### Estado derivado

También: derived state

Valor que se puede calcular a partir de otro estado (un total a partir de una lista). Debe calcularse, no guardarse aparte, para que no se desincronice.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### Estado efímero

También: estado compartido

Datos que solo importan durante un rato (una partida en curso, una sesión) y que se pueden perder sin gran daño.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Caché](../03-backend/09-cache.md)

### Estado en la URL

También: search params, query params

Guardar en la URL datos como filtros, página o pestaña activa, para que se puedan compartir, sobrevivan a recargar y funcionen con atrás y adelante.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### Estado global

También: global state, store global

Datos de cliente que comparten muchas pantallas y no vienen del servidor (tema, preferencias). Se guarda en Context, Zustand, Pinia o signals; conviene limitarlo a lo imprescindible.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Estado imposible

También: estados imposibles

Combinación de datos que no debería existir pero el código permite, como `isPrimary` e `isDanger` a la vez. Una prop `variant` con valores cerrados lo evita.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Estado local

También: local state, estado de UI

Datos que solo importan a un componente, como si un menú está abierto o el texto de un input. Debe vivir lo más cerca posible de donde se usa (`useState`, `ref`, `$state`, `signal`).

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Estado remoto

También: remote state, estado de Terraform

Archivo donde Terraform guarda qué recursos existen realmente, almacenado en un servicio compartido con bloqueo para que dos personas no lo modifiquen a la vez.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*estados ilegales irrepresentables* → [Make illegal states unrepresentable](M.md#make-illegal-states-unrepresentable)

*estampida* → [Thundering herd](T.md#thundering-herd)

*estampida de caché* → [Cache stampede](C.md#cache-stampede)

*estar de guardia* → [Guardia](G.md#guardia)

### Estilo de arquitectura

También: estilos de arquitectura, architectural style

Forma reconocible de organizar un sistema: qué partes hay, cómo se comunican y qué reglas de dependencia siguen (capas, hexagonal, microservicios…).

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*estilo Dynamo* → [Replicación sin líder](R.md#replicación-sin-líder)

### Estimación back-of-the-envelope

También: back-of-the-envelope, cálculo de servilleta

Cálculo rápido de orden de magnitud (peticiones por segundo, almacenamiento, ancho de banda) para saber si el sistema cabe en una máquina o necesita cien. No busca precisión, sino decidir la arquitectura.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [06 · System design](../06-system-design/README.md)

### Estimaciones rápidas

También: back-of-the-envelope, cálculos de servilleta, estimar carga

Cálculos aproximados de volumen al empezar un diseño: usuarios, peticiones por segundo, almacenamiento. Sirven para saber qué componentes hacen falta.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### Estimar

También: estimación, estimaciones, estimate

Prever cuánto costará un trabajo, comunicando su incertidumbre: en rangos (mejor, probable, peor caso), dividiendo en piezas pequeñas y señalando las incógnitas que más pesan.

Aparece en: [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*estrangulamiento* → [Throttling](T.md#throttling)

*estrategia* → [Strategy](S.md#strategy)

*estrechamiento de tipos* → [Narrowing](N.md#narrowing)

### Estructuras persistentes

También: persistent data structures

Estructuras de datos inmutables que, al crear una versión modificada, comparten la mayor parte de su memoria con la anterior en lugar de copiarla entera.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

### Estructuras probabilísticas

También: probabilistic data structures

Estructuras que dan respuestas aproximadas con muy poca memoria y un error acotado, como Count-Min Sketch, HyperLogLog o Bloom filter.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### ETag

También: If-None-Match, If-Match, entity tag

Identificador de la versión de un recurso que el servidor manda en la respuesta. Con `If-None-Match` el cliente valida su caché (304); con `If-Match` evita pisar cambios ajenos (412 si no coincide).

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Caché](../03-backend/09-cache.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### etcd

Almacén clave-valor distribuido y consistente basado en Raft. Kubernetes guarda en él todo el estado del clúster; se despliega con 3 o 5 nodos.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md), [06 · System design](../06-system-design/README.md)

### Etiqueta de métrica

También: label, labels

Par clave-valor que acompaña a una métrica para segmentarla, como route="/orders/:id" o status_class="5xx". Deben tener pocos valores posibles.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*etiqueta de versión* → [Tag](T.md#tag)

*etiqueta latest* → [latest](L.md#latest)

*etiqueta version* → [service.version](S.md#serviceversion)

### Etiquetas y selectores

También: labels, selector, etiquetas

En Kubernetes, pares clave-valor pegados a los recursos (app: api) y las consultas que eligen recursos por esas etiquetas. Así un Service sabe a qué Pods mandar tráfico.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### ETL

*Extract, Transform, Load*

Proceso que extrae datos de fuentes, los transforma y los carga en otro almacén, como un data warehouse.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### European Accessibility Act

*European Accessibility Act* · También: EAA, Directiva (UE) 2019/882

Directiva europea aplicable desde el 28 de junio de 2025 que exige accesibilidad a productos y servicios vendidos en la UE, como comercio electrónico, banca, transporte o e-books. Cada país la transpone y fija sanciones.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Eval

También: evals, evaluaciones, new Function, document.write, evaluación

Batería de tareas con criterio de éxito que se ejecuta de forma repetible para medir cómo rinde un modelo, un prompt o un agente. Sin evals, cada cambio de modelo o de prompt es una opinión.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### Eval de capacidad

También: capability eval

Eval que mide lo que el sistema todavía no hace bien; empieza con tasas de éxito bajas y sirve para ver si mejoras.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### Eval de regresión

También: regression eval, suite de regresión

Eval que debería pasar casi al 100 % y sirve para detectar que un cambio de prompt o de modelo ha estropeado algo que ya funcionaba.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Eval-Driven Development

También: evaluation-driven development, desarrollo guiado por evals

El equivalente de TDD para software con LLMs: primero construyes un conjunto de evals con casos reales y criterios de éxito, y luego cambias prompts, modelos o arquitectura midiendo contra él.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Evals de capacidad

También: capability evals

Evals de lo que el sistema todavía no hace bien; empiezan con tasas de éxito bajas y marcan hacia dónde mejorar.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Evals de regresión

También: regression evals

Evals de lo que ya funciona; deben estar cerca del 100 % y avisan si un cambio rompe algo.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Evaluator-optimizer

También: evaluador-optimizador

Patrón con LLM en el que un modelo genera una respuesta, otro la critica según unos criterios y se repite hasta que es aceptable.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Event emitter

También: emisor de eventos

Mecanismo de pub/sub dentro del propio proceso. No sobrevive a un reinicio ni llega a otras instancias.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

*event log* → [Log de eventos](L.md#log-de-eventos)

### Event loop

Bucle que ejecuta en un solo hilo los callbacks que van quedando listos (fin de una E/S, un temporizador). Permite atender miles de conexiones sin un hilo por cada una, pero un cálculo largo lo bloquea todo.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*event notification* → [Notificación de eventos](N.md#notificación-de-eventos)

### Event sourcing

También: fuente de eventos

Patrón en el que guardas la lista de eventos que le han pasado a algo en lugar de solo su estado actual; el estado se reconstruye reproduciendo los eventos. Da historial completo a cambio de más complejidad.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Event store

También: almacén de eventos, event_store

Base de datos o tabla que guarda los eventos de forma ordenada por stream (entidad) y versión. KurrentDB es un ejemplo especializado.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Event Storming

También: EventStorming

Taller creado por Alberto Brandolini en el que negocio e ingeniería pegan notas con eventos de dominio en una línea temporal y añaden comandos, actores, políticas y dudas. Sirve para entender un dominio en horas y suele sugerir los bounded contexts.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*event stream* → [Stream de eventos](S.md#stream-de-eventos)

*event streaming* → [Streaming](S.md#streaming)

### Event-carried state transfer

También: transferencia de estado en el evento

Variante event-driven en la que el evento lleva los datos completos del cambio, para que los consumidores no tengan que llamar al emisor.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*event-driven* → [Arquitectura orientada a eventos](A.md#arquitectura-orientada-a-eventos)

*event-driven architecture* → [Arquitectura orientada a eventos](A.md#arquitectura-orientada-a-eventos)

### EventBridge

También: Amazon EventBridge

Bus de eventos gestionado de AWS que enruta eventos entre servicios según reglas.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### EventEmitter

Clase de Node.js que implementa observer: registras manejadores con on('evento') y los disparas con emit.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

### Evento

También: event, eventos

Mensaje que anuncia algo que ya pasó (OrderPlaced, PaymentFailed), con nombre en pasado, para quien le interese.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Evento de dominio

También: domain event, domain events, eventos de dominio

Hecho de negocio que ya ocurrió, nombrado en pasado (`PedidoConfirmado`). Lo emite un agregado al cambiar de estado y otros reaccionan a él, lo que evita acoplarlos con llamadas directas.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Evento de integración

También: integration event, eventos de integración

Evento que un contexto publica para otros contextos o servicios. A diferencia del evento de dominio interno, es un contrato estable y versionado, como una API pública.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Evento de workflow

También: push, pull_request, schedule, workflow_dispatch

Lo que dispara un workflow de GitHub Actions: push (subir commits), pull_request (abrir o actualizar un PR), schedule (programado, tipo cron) o workflow_dispatch (lanzado a mano con un botón).

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*eventos anchos* → [Wide events](W.md#wide-events)

*eventos completos* → [Thin events](T.md#thin-events)

*eventos de dominio* → [Domain events](D.md#domain-events)

*eventos estructurados anchos* → [Wide events](W.md#wide-events)

*eventos ligeros* → [Thin events](T.md#thin-events)

*EventSource* → [SSE](S.md#sse)

*EventStoreDB* → [KurrentDB](K.md#kurrentdb)

*eventual* → [Consistencia eventual](C.md#consistencia-eventual)

*eventual consistency* → [Consistencia eventual](C.md#consistencia-eventual)

*eventualmente consistente* → [Consistencia eventual](C.md#consistencia-eventual)

*eviction policy* → [Política de expulsión](P.md#política-de-expulsión)

*evolutionary architecture* → [Arquitectura evolutiva](A.md#arquitectura-evolutiva)

*exactamente una vez* → [At-least-once](A.md#at-least-once)

### Exactly-once

También: exactamente una vez

Garantía de que cada mensaje se procesa una sola vez. Solo existe dentro de un sistema acotado (transacciones de Kafka); al tocar sistemas externos se consigue con at-least-once más un consumidor idempotente.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · System design](../06-system-design/README.md)

*Examples* → [Scenario Outline](S.md#scenario-outline)

### Excalidraw

Aplicación web de pizarra con dibujos estilo a mano, hecha en React y canvas.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### Excepción

También: exception, excepciones, throw, try/catch, try-catch

Mecanismo para señalar un error que interrumpe el flujo normal y sube por la pila de llamadas hasta que alguien lo captura (`try/catch`, `try/except`).

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Excepción checked

También: checked exceptions, excepciones checked, checked exception

En Java, excepción que el compilador obliga a declarar o capturar. Por defecto no provoca rollback en `@Transactional`.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

*excepciones encadenadas* → [Causa encadenada](C.md#causa-encadenada)

### Exception filter

También: exception filters

En NestJS, componente que captura excepciones y las convierte en respuestas HTTP.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### Excessive Agency

También: agencia excesiva, LLM03

Riesgo de dar a un modelo más funciones, permisos o autonomía de los necesarios. Se mitiga con herramientas mínimas, permisos del usuario final y aprobación humana para acciones de alto impacto.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

*exec form* → [Forma exec](F.md#forma-exec)

*execve* → [Fork](F.md#fork)

### Exercism

Plataforma gratuita de ejercicios en más de 70 lenguajes con soluciones de la comunidad y mentoría.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### Exfiltración

También: exfiltración de datos, exfiltration

Sacar datos de un sistema sin autorización hacia el exterior, por ejemplo un agente engañado que envía tus claves en una petición web o las publica en un PR.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

*exhaustiveness checking* → [Comprobación exhaustiva](C.md#comprobación-exhaustiva)

### Exhaustividad

También: exhaustiveness checking, switch exhaustivo

Comprobación de que un `switch` trata todas las variantes de una unión. Con `never` en el `default`, el compilador falla si añades una variante y olvidas tratarla.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*exit code* → [Código de salida](C.md#código-de-salida)

*exit status* → [Código de salida](C.md#código-de-salida)

*exp* → [Claims](C.md#claims)

### Expand/contract

También: parallel change, expandir y contraer, expand/migrate/contract, expand and contract

Patrón para cambiar un esquema de base de datos o una API sin cortar el servicio: añades lo nuevo sin quitar lo viejo (expand), migras datos y lecturas, y borras lo viejo cuando nadie lo usa (contract). Cada paso es reversible.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*expect* → [Aserción](A.md#aserción)

### Experiment toggle

También: experiment toggles

Tipo de feature flag que reparte usuarios entre variantes para tests A/B.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*experimento* → [Test A/B](T.md#test-ab)

*experimento A/B* → [Test A/B](T.md#test-ab)

### Expiración anticipada probabilística

También: probabilistic early expiration, refresco anticipado

Refrescar una clave de caché un poco antes de que caduque, con una probabilidad que crece al acercarse el vencimiento, para que no expire para todos a la vez.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*expiración probabilística* → [Refresco anticipado](R.md#refresco-anticipado)

*EXPIRE* → [INCR / EXPIRE](I.md#incr--expire)

### EXPLAIN

También: EXPLAIN ANALYZE, plan de ejecución, query plan

Orden de SQL que muestra el plan que el motor elegirá para una consulta: qué tablas recorre, con qué índices y cuántas filas espera. `EXPLAIN ANALYZE` además la ejecuta y da tiempos y filas reales.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*EXPLAIN (ANALYZE, BUFFERS)* → [BUFFERS](B.md#buffers)

### Explorar → planificar → implementar → verificar

También: explore, plan, code, verify, flujo de cuatro fases

Bucle de trabajo con agentes que separa entender de hacer: el agente lee el código sin editar, propone un plan que tú corriges, lo ejecuta en pasos pequeños y luego se comprueba con tests y revisión del diff.

Aparece en: [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

*exponencial* → [O(2ⁿ)](O.md#o2ⁿ)

*exponente* → [Mantisa](M.md#mantisa)

*exponential backoff* → [Backoff](B.md#backoff)

*expresión cron* → [Cron](C.md#cron)

### Expresión regular

También: regex, regexp, expresiones regulares

Lenguaje compacto para describir patrones de texto (`^\d{3}$`: exactamente tres dígitos). Se usa en validaciones, búsquedas, rutas y configuraciones.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md)

*expresión watch* → [Watch](W.md#watch)

### Express

También: expressjs, Express 5, Express.js

Framework web minimalista y veterano de Node.js, basado en middlewares encadenados. La versión 5 maneja errores de funciones `async` sin envoltorios.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · HTTP](../03-backend/02-http.md)

### express-rate-limit

También: slowapi, limit_req

Herramientas de rate limiting: `express-rate-limit` para Express, `slowapi` para FastAPI y `limit_req` en Nginx.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*express.raw* → [Raw body](R.md#raw-body)

*expression index* → [Índice funcional](I.md#índice-funcional)

*expression injection* → [Inyección de expresiones](I.md#inyección-de-expresiones)

### Extensión nativa

También: native extension, módulo nativo

Librería escrita en C, C++ o Rust que se carga desde un lenguaje de alto nivel (Python, Node) para ganar rendimiento.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*extensiones* → [Arquitectura de plugins](A.md#arquitectura-de-plugins)

*$extensions* → [$value](V.md#value)

### Extract Function

También: extraer función

Refactoring: sacar un trozo de código a una función nueva con un nombre que explique qué hace.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*extremo a extremo* → [Test end-to-end](T.md#test-end-to-end)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
