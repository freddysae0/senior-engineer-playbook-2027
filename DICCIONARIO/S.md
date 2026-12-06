# Diccionario · S

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*s-maxage* → [Cache-Control](C.md#cache-control)

### S3

*Simple Storage Service* · También: Amazon S3, almacenamiento de objetos, blob storage, Cloud Storage, bucket

Almacenamiento de ficheros (objetos) por clave a través de una API HTTP: barato, casi ilimitado y muy duradero, pero con latencia de decenas de ms y sin modificar objetos por partes. Ejemplos: S3, R2, MinIO.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### SaaS

*Software as a Service*

Software que usas como servicio en la nube pagando una suscripción, sin instalarlo ni mantenerlo tú. Típico para subdominios genéricos.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*sad path* → [Camino triste](C.md#camino-triste)

*safe method* → [Método seguro](M.md#método-seguro)

*safeParse* → [Zod](Z.md#zod)

### Saga

También: sagas, patrón saga

Forma de hacer una operación entre varios servicios como una secuencia de transacciones locales, cada una con una acción compensatoria que la deshace si un paso posterior falla.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Sal

También: salt

Valor aleatorio distinto por usuario que se mezcla con la contraseña antes de hashearla y se guarda junto al hash. Impide usar tablas precalculadas, pero no frena la fuerza bruta.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Sala

También: room, rooms, salas

Entidad con estado que agrupa a varios participantes en tiempo real (una partida, un canal de chat, un documento). Todos sus participantes deben llegar al nodo que tiene su estado.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*salary band* → [Banda salarial](B.md#banda-salarial)

### Salida a bolsa

También: IPO, oferta pública inicial

Momento en que una empresa empieza a cotizar en bolsa. Es una de las formas de que las acciones u opciones de una startup se puedan vender.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

*salida estándar* → [Flujos estándar](F.md#flujos-estándar)

*saludo* → [Handshake](H.md#handshake)

*saludo inicial* → [Handshake](H.md#handshake)

*SAM* → [AWS SAM](A.md#aws-sam)

### Same-origin policy

También: política del mismo origen, origen

Regla del navegador que impide que JavaScript de un origen (esquema + dominio + puerto) lea respuestas de otro origen, salvo que el servidor lo permita con CORS.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

### SameSite

También: SameSite=Lax, Strict, Lax, None

Atributo de cookie que decide si se envía en peticiones que vienen de otro sitio: `Strict` nunca, `Lax` solo en navegaciones normales (defecto de los navegadores), `None` siempre (requiere `Secure`). Frena el CSRF.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

*sampling profiler* → [Profiler de muestreo](P.md#profiler-de-muestreo)

### Sandbox

También: entorno aislado, aislamiento

Entorno aislado que limita lo que un programa puede tocar aunque lo engañen: solo ciertos archivos y solo ciertos dominios de red. Permite dar autonomía al agente dentro de límites claros.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

### Saneamiento

También: sanitization, sanear, saneador

Limpiar un HTML no confiable quitando scripts, atributos de eventos y URLs peligrosas antes de insertarlo, por ejemplo con DOMPurify.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### SAO

*Situación, Acción, Outcome (resultado)*

Versión corta de STAR para preguntas rápidas: contexto, qué hiciste y qué salió.

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md)

### SAQ

*Self-Assessment Questionnaire* · También: SAQ A, SAQ D

Cuestionario de autoevaluación de PCI DSS. Si tu servidor nunca ve el número de tarjeta te toca el corto (SAQ A); si lo procesas, el largo (SAQ D).

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### Sass

También: SCSS

Preprocesador de CSS que añade variables, anidación y mixins; SCSS es su sintaxis más usada. CSS moderno cubre hoy parte de lo que aportaba.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### SAST

*Static Application Security Testing* · También: análisis estático de seguridad

Análisis de seguridad del código fuente sin ejecutarlo, buscando patrones vulnerables (Semgrep, CodeQL, SonarQube). Barato y pronto, pero con falsos positivos y sin entender tu lógica de negocio.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### satisfies

Operador de TypeScript (desde 4.9) que comprueba que un valor cumple un tipo sin cambiar el tipo inferido, así no pierdes información. No valida nada en ejecución.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Saturación

También: saturation

Cuánto trabajo pendiente acumula un recurso porque no da abasto (cola de peticiones, hilos esperando). Alta saturación suele significar latencia alta aunque no haya errores.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### SBOM

*Software Bill of Materials* · También: lista de materiales de software

Inventario legible por máquina de todos los componentes que incluye un artefacto, con sus versiones. Cuando sale una vulnerabilidad, te dice en minutos si te afecta.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### SCA

*Software Composition Analysis* · También: análisis de composición

Análisis de las dependencias de terceros de un proyecto en busca de vulnerabilidades conocidas y problemas de licencia (Dependabot, OSV-Scanner, Snyk, Trivy).

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*scalability* → [Escalabilidad](E.md#escalabilidad)

*scale out* → [Escalado horizontal](E.md#escalado-horizontal)

*scale to zero* → [Escalar a cero](E.md#escalar-a-cero)

*scale up* → [Escalado vertical](E.md#escalado-vertical)

*scaling* → [Escalado](E.md#escalado)

### scc

También: tokei

Herramientas de terminal que cuentan líneas de código por lenguaje y carpeta en segundos; `scc` estima además la complejidad. Sirven para ver dónde está el grueso de un repo.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

### Scenario Outline

También: Examples, esquema del escenario

Plantilla de Gherkin que ejecuta el mismo escenario con varias filas de datos de una tabla `Examples`.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md)

*schedule* → [Evento de workflow](E.md#evento-de-workflow)

*scheduler* → [Planificador](P.md#planificador)

### scheduler.yield()

API del navegador para ceder el hilo principal en mitad de una tarea larga y continuar después, dejando que la página responda entre medias.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

### Schema

También: Schema 2025

Conferencia anual de Figma dedicada a design systems. En Schema 2025 anunció la importación y exportación de variables en formato DTCG.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md)

*schema migration* → [Migración](M.md#migración)

### Schema registry

También: registro de esquemas

Servicio que guarda las versiones de los esquemas de eventos y comprueba que los cambios sean compatibles con productores y consumidores.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*schema.graphql* → [GraphQL](G.md#graphql)

*schema.prisma* → [Prisma](P.md#prisma)

*scope* → [Alcance](A.md#alcance)

### Scope de npm

También: scope, paquete con scope, @scope

Prefijo de organización en el nombre de un paquete npm (@empresa/paquete). Configurar que los scopes internos solo se resuelvan contra el registro privado evita la dependency confusion.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Scopes (Figma)

También: scopes

Restricción en Figma que limita a qué propiedades se puede aplicar una variable, por ejemplo que un color solo sirva para fondos.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*Scorecard* → [OpenSSF Scorecard](O.md#openssf-scorecard)

### Scraping

También: scraper

Extraer datos de una web o API de forma automatizada y masiva.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*screen reader* → [Lector de pantalla](L.md#lector-de-pantalla)

### Screening

También: screening con recruiter, criba, llamada inicial

Primera llamada corta (20-30 minutos) con el recruiter para filtrar candidatos. Es el paso con más rechazos y donde suele salir la pregunta del salario.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md), [10 · El mercado laboral de 2026 con IA](../10-carrera-y-entrevistas/09-mercado-laboral-2026.md)

*<script defer>* → [defer](D.md#defer)

*script injection* → [Inyección de expresiones](I.md#inyección-de-expresiones)

### Script Lua

También: Lua

Pequeño programa en Lua que Redis ejecuta de forma atómica. Se usa para lógica que necesita varios pasos sin interferencias, como un token bucket.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*<script setup>* → [Vue](V.md#vue)

*scripts* → [package.json](P.md#packagejson)

### Scripts de instalación

También: install scripts, postinstall, ignore-scripts

Scripts que un paquete npm ejecuta automáticamente al instalarse. Son el vector favorito de los ataques a npm; ignore-scripts los desactiva.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Scrum

El marco ágil más usado: trabajo en sprints de un mes o menos, con tres responsabilidades (Product Owner, Scrum Master, Developers), cinco eventos y tres artefactos definidos en la Scrum Guide.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Scrum Guide

Documento oficial y breve que define Scrum. La versión vigente es la de noviembre de 2020.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Scrum Master

Responsable en Scrum de ayudar al equipo y a la organización a usar Scrum con eficacia. No es un jefe de proyecto.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### scrypt

También: PBKDF2

scrypt y PBKDF2 son otras funciones lentas válidas para derivar o hashear contraseñas. PBKDF2 se elige cuando hace falta cumplir FIPS.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### ScyllaDB

Base de datos compatible con Cassandra reescrita en C++ para dar más rendimiento por nodo; Discord migró a ella.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### SDK

*Software Development Kit*

Kit de desarrollo: librerías y herramientas que da un proveedor para usar su servicio desde tu lenguaje sin escribir a mano las llamadas HTTP.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*SDL* → [GraphQL](G.md#graphql)

*seams* → [Costura](C.md#costura)

*search params* → [Estado en la URL](E.md#estado-en-la-url)

### Sección crítica

También: critical section

Trozo de código que accede a un recurso compartido y que solo debe ejecutar un hilo a la vez.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*secondary* → [Venta secundaria](V.md#venta-secundaria)

### Secret (Kubernetes)

También: Secret, Secrets

Recurso de Kubernetes para datos sensibles (contraseñas, tokens). Ojo: por defecto solo va codificado en base64, no cifrado, salvo que se active el cifrado en reposo.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*Secret Manager* → [Gestor de secretos](G.md#gestor-de-secretos)

### Secreto

También: secretos, secrets, credenciales, gestión de secretos, secret, credencial

Dato que da acceso a algo: claves de API, contraseñas de base de datos, secretos de firma. Se inyecta en ejecución y nunca se escribe en el código ni se sube al repositorio.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

*secretos de corta vida* → [Credenciales temporales](C.md#credenciales-temporales)

*secrets manager* → [Gestor de secretos](G.md#gestor-de-secretos)

*secuencia* → [Id monotónico](I.md#id-monotónico)

*Secure* → [Cookie](C.md#cookie)

### Secure (cookie)

También: Secure

Atributo de cookie que hace que solo se envíe por HTTPS.

Aparece en: [03 · HTTP](../03-backend/02-http.md)

### Security group

También: grupo de seguridad, security groups, firewall

Reglas de firewall de la nube que definen qué tráfico de red puede entrar o salir de un recurso (qué puertos y desde qué direcciones).

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*security key* → [Llave de seguridad](L.md#llave-de-seguridad)

### Security Logging & Alerting Failures

También: A09

Categoría A09 del OWASP Top 10:2025: no registrar ni alertar de ataques, o hacerlo sin que nadie actúe.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Security Misconfiguration

También: mala configuración de seguridad, A02

Categoría A02 del OWASP Top 10:2025: configuraciones por defecto, errores demasiado detallados, cabeceras de seguridad ausentes o servicios expuestos sin necesidad.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### securityContext

También: readOnlyRootFilesystem

Bloque de un manifiesto de Kubernetes que fija opciones de seguridad del contenedor: ejecutarse como no root, sistema de ficheros de solo lectura, sin privilegios extra.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Seed

También: seed.ts, datos semilla

Script que llena la base de datos con datos iniciales o de ejemplo para desarrollo y pruebas.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

### Seek

También: búsqueda en disco

Movimiento del cabezal de un disco mecánico hasta la posición del dato. Tarda milisegundos, por eso las lecturas aleatorias en discos duros son muy lentas.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Segfault

También: segmentation fault, violación de segmento

Error en el que un programa intenta acceder a memoria que no le pertenece y el sistema operativo lo mata. Típico de código nativo en C o C++.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Segmentar

También: segmentación, slicing

Partir una métrica por versión, región, cliente, endpoint o dispositivo para ver qué segmento se desvía. Ese segmento apunta a la causa.

Aparece en: [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### Segmento dinámico

También: [id], dynamic segment

Parte variable de una ruta escrita entre corchetes en routing por archivos (`[id]`), que captura un valor de la URL.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### Seguridad con agentes

También: seguridad de agentes

Riesgos propios de dar a un agente de IA permisos para ejecutar comandos o instalar paquetes: filtrar secretos, instalar malware, borrar datos.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md)

### SEI

*Software Engineering Institute*

Instituto de la Universidad Carnegie Mellon dedicado a ingeniería de software, autor de métodos como ATAM.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

### SELECT *

Consulta que trae todas las columnas de una tabla. En tablas anchas mueve datos que no necesitas y se rompe si cambian las columnas.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### SELECT ... FOR UPDATE

También: FOR UPDATE, bloqueo de fila, row lock

Consulta SQL que lee filas y las bloquea hasta el final de la transacción, de modo que otras transacciones que quieran modificarlas tienen que esperar.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*select_related* → [Eager loading](E.md#eager-loading)

*selection bias* → [Efecto de selección](E.md#efecto-de-selección)

*selector* → [Etiquetas y selectores](E.md#etiquetas-y-selectores)

*selector padre* → [:has()](H.md#has)

*self-balancing tree* → [Árbol balanceado](A.md#árbol-balanceado)

### Sello de goma

También: rubber stamp, rubber-stamping

Aprobar un PR sin revisarlo de verdad. Con código generado por IA el riesgo aumenta porque el diff parece correcto.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

### Semáforo

También: semaphore

Primitiva de sincronización que permite como mucho a N hilos acceder a la vez a un recurso. Útil para limitar, por ejemplo, las conexiones simultáneas a un servicio externo.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*semantic cache* → [Caché semántica](C.md#caché-semántica)

*semantic caching* → [Caché semántica](C.md#caché-semántica)

*semantic conventions* → [Convenciones semánticas](C.md#convenciones-semánticas)

*semantic HTML* → [HTML semántico](H.md#html-semántico)

### semantic-release

También: release-please

Herramientas que leen los mensajes de Conventional Commits para calcular la siguiente versión SemVer, generar el changelog y publicar.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*semánticos* → [Token semántico](T.md#token-semántico)

### Semgrep

También: .semgrep, .semgrep.yml, semgrep ci

Herramienta de análisis estático (SAST) que busca patrones en el código con reglas fáciles de escribir. Ideal para crear una regla propia tras un bug y bloquear toda su familia en CI.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Semiabierto

También: half-open

Estado de un circuit breaker en el que deja pasar unas pocas peticiones de prueba para comprobar si la dependencia se ha recuperado.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Semilla

También: seed, semilla aleatoria

Valor inicial de un generador de números aleatorios. Con la misma semilla se obtiene siempre la misma secuencia, lo que permite reproducir un test que usa aleatoriedad.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*SemVer* → [Versionado semántico](V.md#versionado-semántico)

### Señal

También: signal, SIGTERM, SIGKILL, kill, señales, signals, signal(), reactividad de grano fino

Aviso que el sistema envía a un proceso. SIGTERM pide terminar y se puede capturar para cerrar ordenadamente; SIGKILL hace que el kernel lo mate sin aviso. kill es el comando para enviarlas.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

*señal de alarma* → [Red flag](R.md#red-flag)

*señales doradas* → [Golden signals](G.md#golden-signals)

### Senior

También: senior engineer, ingeniero senior

Nivel en el que trabajas con problemas abiertos y poca dirección, planificas y entregas proyectos grandes solo, tomas decisiones con trade-offs y haces mejor al equipo. No es una cuestión de años.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · Los primeros 90 días en una empresa grande](../10-carrera-y-entrevistas/07-primeros-90-dias.md)

### sensitive

Marca de Terraform para variables y salidas con secretos, para que no aparezcan en los planes ni en los logs.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Sensitive Information Disclosure

También: revelación de información sensible, LLM02

Riesgo de que un sistema con LLM revele datos que no debe: datos personales, secretos o información interna incluida en su contexto o entrenamiento.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

*sensitivity point* → [Punto de sensibilidad](P.md#punto-de-sensibilidad)

*sentido de propiedad* → [Ownership](O.md#ownership)

### SEO

*Search Engine Optimization* · También: posicionamiento

Prácticas para que una página aparezca bien en buscadores. Servir HTML ya renderizado (SSR, SSG) y tener buenas Core Web Vitals ayuda.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*separate chaining* → [Encadenamiento](E.md#encadenamiento)

### Separate Ways

También: caminos separados

Patrón de context mapping que consiste en no integrar dos contextos porque integrarlos cuesta más de lo que aporta.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Separation of concerns

También: separación de responsabilidades, separación de intereses

Dividir el sistema en partes que se ocupan de asuntos distintos (presentación, negocio, persistencia) para entender y cambiar cada una por separado. Es el origen de las capas y de MVC.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Seq Scan

También: sequential scan, recorrido completo, escaneo secuencial, full table scan

Paso de un plan de PostgreSQL en el que se lee la tabla entera fila a fila. En tablas grandes suele indicar que falta un índice o que no se puede usar.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*sequence diagram* → [Diagrama de secuencia](D.md#diagrama-de-secuencia)

*sequence number* → [Número de secuencia](N.md#número-de-secuencia)

### Serializable

También: serialización, serializar

Dato que puede convertirse a texto (como JSON) para enviarse entre servidor y cliente. Las funciones o clases no lo son, por eso no pueden pasarse como props de un Server Component a uno de cliente.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md)

### Serializable (estado)

También: serializar, serialización

Que un objeto se pueda convertir a un formato guardable o transmisible (JSON, binario) y reconstruirse después.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### Serialización

También: serializar, deserializar, deserialización, serialization

Convertir un objeto en un formato transmitible o almacenable (JSON, bytes). Serializar objetos enormes es un coste de rendimiento habitual.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Serie de Fibonacci

También: Fibonacci

Secuencia 1, 2, 3, 5, 8, 13... usada para estimar story points: los huecos crecientes reflejan que cuanto más grande es algo, más incierta es su estimación.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### Serie temporal

También: time series, series temporales

Secuencia de valores de una métrica ordenados en el tiempo. En Prometheus, cada combinación de nombre y etiquetas es una serie distinta.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### Series temporales

También: time series, TSDB

Tipo de base de datos optimizada para valores con marca de tiempo (métricas, sensores, eventos). Ejemplos: TimescaleDB, InfluxDB, Prometheus.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*server* → [location](L.md#location)

*Server Components* → [RSC](R.md#rsc)

### Server Functions

También: 'use server', Server Actions

Funciones de servidor (marcadas con `'use server'`) que el cliente puede llamar como si fueran locales. Son endpoints públicos: hay que comprobar autenticación, permisos y validar la entrada.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md)

*server push* → [Push](P.md#push)

*server state* → [Estado de servidor](E.md#estado-de-servidor)

### server-only

También: import 'server-only'

Paquete que, importado en un módulo, provoca un error si ese módulo acaba en código de cliente. Evita filtrar secretos o lógica de servidor al navegador.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md)

### Serverless

También: funciones serverless, sin servidor, Lambda, Cloud Functions, Azure Functions

Modelo en el que ejecutas funciones gestionadas por un proveedor que se activan por eventos, escalan solas (incluso a cero) y se pagan por uso. Incluye servicios gestionados como bases de datos y colas.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### serverless.yml

También: Serverless Framework

Archivo de configuración del Serverless Framework, que define funciones, eventos y recursos.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

*service* → [Capa de servicio](C.md#capa-de-servicio)

### Service (Kubernetes)

También: Service

Recurso de Kubernetes que da un nombre DNS e IP estables a un conjunto de Pods, elegidos por etiquetas, y reparte el tráfico entre ellos.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*service account* → [Cuenta de servicio](C.md#cuenta-de-servicio)

*service catalog* → [Catálogo de servicios](C.md#catálogo-de-servicios)

### Service discovery

También: descubrimiento de servicios, descubrimiento, directorio de propietarios

Mecanismo para saber en qué nodo vive un servicio o una entidad, por ejemplo un directorio en Redis que dice qué servidor tiene cada sala.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Service locator

También: localizador de servicios

Antipatrón en el que el código pide sus dependencias a un registro global en vez de recibirlas. Las vuelve a ocultar, igual que un singleton.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

### Service mesh

También: malla de servicios

Red de proxies junto a cada servicio, gestionada por un plano de control, que aplica mTLS, reintentos, timeouts, enrutado y telemetría de forma uniforme. Istio y Linkerd son ejemplos.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [04 · Arquitectura de software](../04-arquitectura/README.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*Service Unavailable* → [HTTP 503 y 504](H.md#http-503-y-504)

### service.version

También: etiqueta version

Atributo estándar de OpenTelemetry que indica la versión del servicio que emite la telemetría. Permite segmentar errores y latencia por versión.

Aparece en: [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

*servicio* → [Capa de servicio](C.md#capa-de-servicio)

### Servicio (capa)

También: service, capa de servicio

Capa que contiene los casos de uso y las reglas de negocio ('no se puede cancelar un pedido enviado'). No sabe nada de HTTP ni de qué base de datos hay debajo.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*servicio de aplicación* → [Application service](A.md#application-service)

### Servicio de dominio

También: servicios de dominio, servicio de aplicación, servicios de aplicación

Servicio de dominio: lógica de negocio que no encaja en una sola entidad. Servicio de aplicación: coordina un caso de uso (carga datos, llama al dominio, guarda).

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Servidor autoritativo

También: authoritative server, DNS autoritativo

Servidor que decide el resultado de cada acción y valida todo lo que envía el cliente; el cliente nunca decide. Evita trampas en juegos y conflictos en colaboración.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Servidor de lenguaje

También: tsserver, gopls, pyright, rust-analyzer, jdtls

Programa que analiza el código de un lenguaje y responde al editor vía LSP: tsserver (TypeScript), gopls (Go), pyright (Python), rust-analyzer (Rust), jdtls (Java).

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Servidor MCP

También: MCP server, cliente MCP

Programa que expone herramientas, recursos y prompts mediante MCP. El cliente (Claude Code, Cursor, Copilot, Codex...) se conecta a él y ofrece esas herramientas al modelo.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### Servidor MCP de Figma

También: Figma MCP server

Servidor MCP que permite a un agente de código leer la estructura de un frame, sus variables, componentes, conexiones de Code Connect y comentarios, y también escribir en el lienzo. El recomendado es el remoto, que no necesita la app de escritorio.

Aparece en: [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*servidores de borde* → [CDN](C.md#cdn)

*servidores raíz* → [Resolvedor recursivo](R.md#resolvedor-recursivo)

*sesgo de selección* → [Efecto de selección](E.md#efecto-de-selección)

### Sesión

También: sesiones, session, sesión con estado, gestión de sesión

Registro en el servidor (Redis o base de datos) de que un usuario ha iniciado sesión. El cliente solo guarda un id opaco, normalmente en una cookie. Se revoca al instante borrándola.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*session affinity* → [Afinidad](A.md#afinidad)

*session store* → [Almacén de sesiones compartido](A.md#almacén-de-sesiones-compartido)

*SESSION_ENGINE* → [Almacén de sesiones compartido](A.md#almacén-de-sesiones-compartido)

*set* → [Hash set](H.md#hash-set)

### set -euo pipefail

También: set -e

Opciones de bash que hacen un script más seguro: -e lo para al primer error, -u falla si usas una variable no definida y pipefail hace que falle una tubería si falla cualquiera de sus comandos.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### SET NX EX

También: SET key value EX 60 NX, NX

Comando de Redis que escribe una clave solo si no existe (`NX`) y con caducidad (`EX`). Es la base de un lock simple.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*Set-Cookie* → [Cookie](C.md#cookie)

*setInterval* → [node-cron](N.md#node-cron)

*sets* → [Resolver (módulo DTCG)](R.md#resolver-módulo-dtcg)

*setter* → [Getters y setters](G.md#getters-y-setters)

*setters* → [Getters y setters](G.md#getters-y-setters)

### setTimeout

También: setImmediate, process.nextTick

Función de JavaScript que programa un callback para ejecutarse tras un tiempo; con 0 va a la cola de tareas, después de las microtareas. setImmediate y process.nextTick son variantes de Node para programar trabajo en otros momentos del loop.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*settings.py* → [application.yml](A.md#applicationyml)

### Severidad

También: SEV1, SEV4, SEV, niveles de severidad

Nivel de gravedad de un incidente, definido de antemano (de SEV1, el más grave, a SEV4). Decide a quién se avisa y con qué urgencia.

Aparece en: [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### SF Symbols

Biblioteca de iconos de Apple diseñada para combinar con su tipografía San Francisco. En SwiftUI se usan por nombre con `Image(systemName:)`.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

*sgconfig.yml* → [ast-grep](A.md#ast-grep)

### SHA

*Secure Hash Algorithm* · También: hash, <sha>

Identificador único de un commit (o de otro objeto en git), una cadena hexadecimal larga como `a1b2c3...`. También se usa para fijar una GitHub Action a una versión exacta.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*SHA-1* → [MD5](M.md#md5)

### SHA-256

También: SHA-3, SHA-2, SHA256

Función hash criptográfica que produce un resumen de 256 bits. Se usa para identificar bloques de ficheros y detectar duplicados o modificaciones.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*sha256* → [Digest](D.md#digest)

*@sha256* → [Digest](D.md#digest)

### shadcn/ui

También: shadcn, components.json

Colección de componentes que una CLI copia en tu repo (`npx shadcn add button`) en lugar de instalarse como dependencia. Se construyen sobre una librería headless con Tailwind y variables CSS; el código pasa a ser tuyo. Se reconoce por un `components.json` y la carpeta `components/ui/`.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*shadow* → [Tipos compuestos](T.md#tipos-compuestos)

### Shadowing

También: sombreado de variables

Declarar una variable con el mismo nombre que otra de un ámbito exterior, ocultándola. En Go, `err :=` dentro de un bloque crea una `err` nueva y el error exterior no se actualiza.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Shai-Hulud

Primer gusano autopropagable del ecosistema npm (septiembre de 2025): robaba tokens de npm y GitHub de la máquina infectada y publicaba versiones troyanizadas de otros paquetes del mismo mantenedor. Tuvo una segunda oleada en noviembre de 2025.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Shape Up

Método de trabajo de Basecamp: ciclos de seis semanas más dos de cool-down, trabajo al que se da forma antes con un límite de tiempo (appetite) y sin backlog central.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

### Shaping

También: dar forma

En Shape Up, el trabajo previo de personas senior para definir el problema, el appetite y una solución a grandes rasgos con los riesgos resueltos.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Shard

También: shards, sharding de tests

En CI, cada trozo en que se divide una suite de tests para ejecutar los trozos en paralelo en varias máquinas y acabar antes.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*shard key* → [Clave de partición](C.md#clave-de-partición)

*sharded counters* → [Key splitting](K.md#key-splitting)

### Sharding

También: shard, particionado, shards, partición, particionar, particiones, partitioning

Dividir los datos en trozos (shards o particiones) repartidos entre nodos, para que ninguno tenga que guardar o servir todo. Permite escalar escrituras y almacenamiento, pero complica consultas y transacciones entre particiones.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Share groups

También: Queues for Kafka, KIP-932

Función de Kafka (KIP-932, lista para producción desde Kafka 4.2) que permite consumir un topic como una cola, con confirmación mensaje a mensaje en lugar de por offset.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*shared database* → [Base de datos compartida](B.md#base-de-datos-compartida)

### Shared Kernel

También: núcleo compartido

Patrón de context mapping en el que dos contextos comparten una pequeña parte del modelo (código o esquema) y la cambian solo de mutuo acuerdo.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*shared mutable state* → [Estado compartido mutable](E.md#estado-compartido-mutable)

*shared responsibility model* → [Modelo de responsabilidad compartida](M.md#modelo-de-responsabilidad-compartida)

### Shell

También: consola, línea de comandos, bash, zsh, fish, PowerShell, intérprete de comandos

Programa que interpreta los comandos que escribes en la terminal: lanza programas, los conecta con tuberías, redirige a ficheros y expande variables. Ejemplos: bash, zsh, fish, PowerShell.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Shell y remotes

También: shell, host, remote, remotes

En micro-frontends, la aplicación shell (o host) es el contenedor que carga y compone a las aplicaciones remote de cada equipo.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

*Shift+F12* → [Find references](F.md#find-references)

### Ship / Show / Ask

Modelo para decidir el tipo de revisión de cada cambio: Ship (integras sin revisión), Show (integras y avisas para revisión posterior) o Ask (pides revisión antes de integrar).

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*@shopify/polaris* → [Polaris](P.md#polaris)

*short-lived credentials* → [Credenciales temporales](C.md#credenciales-temporales)

### Shotgun Surgery

También: cirugía de escopeta

Code smell: un cambio pequeño obliga a tocar muchos archivos distintos.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Shrinking

También: encoger, reducción del caso

Paso del property-based testing en el que, tras encontrar una entrada que falla, la herramienta la simplifica hasta el caso mínimo que sigue reproduciendo el fallo.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Shuffle sharding

Asignar a cada cliente un subconjunto aleatorio de nodos, de modo que un cliente problemático solo afecte a quien comparta exactamente su combinación. Reduce mucho el radio de impacto.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*side effect* → [Efecto secundario](E.md#efecto-secundario)

### Sidecar

Proceso auxiliar que se despliega junto a cada instancia de un servicio (en el mismo pod) y le añade capacidades como proxy, TLS o métricas sin tocar su código.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Sidekiq

Sistema de colas y workers para Ruby on Rails basado en Redis.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*sign-on* → [Bonus de firma](B.md#bonus-de-firma)

*sign-on bonus* → [Bonus de firma](B.md#bonus-de-firma)

### Signal Forms

Sistema de formularios de Angular basado en signals, estable desde Angular 22.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### SignalR

Librería de Microsoft para tiempo real en .NET, que usa WebSocket u otras técnicas según disponibilidad.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*signature* → [Firma](F.md#firma)

*signed commits* → [Commit firmado](C.md#commit-firmado)

*significancia estadística* → [Estadísticamente significativo](E.md#estadísticamente-significativo)

*signing bonus* → [Bonus de firma](B.md#bonus-de-firma)

### Sigstore

También: cosign

Proyecto open source para firmar y verificar software (paquetes, imágenes) sin gestionar claves de larga vida, usando identidades OIDC y un registro público de transparencia.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### SIGTERM

También: señal de terminación

Señal que el sistema envía a un proceso para pedirle que termine. Una app bien hecha la atiende: deja de aceptar peticiones, termina las que tiene (o vuelca su estado) y sale.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md)

*silenciar errores* → [try/except: pass](T.md#tryexcept-pass)

### SIM swapping

También: SIM swap

Ataque en el que alguien convence a tu operadora de pasarle tu número a otra SIM y así recibe tus códigos por SMS. Por eso el SMS es el factor más débil.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*similarity threshold* → [Umbral de similitud](U.md#umbral-de-similitud)

*simple design* → [Diseño simple](D.md#diseño-simple)

### SimpleWebAuthn

También: py_webauthn

Librerías que simplifican implementar WebAuthn/passkeys en el servidor: SimpleWebAuthn en JavaScript, py_webauthn en Python.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Simulacro

También: mock interview, entrevista de práctica

Entrevista de práctica con otra persona que hace de entrevistador y te puntúa. Es la mejor forma de preparar la comunicación y los nervios.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md)

*sin culpables* → [Blameless](B.md#blameless)

*sin downtime* → [Downtime](D.md#downtime)

*sin estilos* → [Headless](H.md#headless)

*sin GIL* → [Free-threaded](F.md#free-threaded)

*sin interfaz* → [Headless](H.md#headless)

*sin líder* → [Replicación sin líder](R.md#replicación-sin-líder)

*sin parada* → [Downtime](D.md#downtime)

*síncrona* → [Comunicación síncrona y asíncrona](C.md#comunicación-síncrona-y-asíncrona)

### Síncrono

También: synchronous

Operación en la que quien llama espera a que termine antes de continuar. Lo contrario de asíncrono.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Síncrono y asíncrono

También: llamada síncrona, llamadas síncronas, asíncrono, sync, async

En una llamada síncrona esperas la respuesta antes de seguir; en una asíncrona continúas y el resultado llega después (por ejemplo, a través de una cola).

Aparece en: [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

*sindresorhus/ky* → [ky](K.md#ky)

*single point of failure* → [Punto único de fallo](P.md#punto-único-de-fallo)

*single responsibility* → [Responsabilidad única](R.md#responsabilidad-única)

*single-flight* → [Request coalescing](R.md#request-coalescing)

### single-spa

Framework para combinar varias aplicaciones frontend independientes en una sola página.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*single-table design* → [DynamoDB](D.md#dynamodb)

### Singleton

También: patrón singleton

Patrón que garantiza una sola instancia de una clase con acceso global. Se critica porque es estado global encubierto: oculta dependencias y complica los tests. Mejor crear una instancia e inyectarla.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*síntomas vs. causas* → [Alertar por síntomas](A.md#alertar-por-síntomas)

*sistema de diseño* → [Design system](D.md#design-system)

### Sistema de pagos

También: payment system

Sistema que procesa cobros a través de un proveedor, registra los movimientos en un libro contable y los concilia. Exige idempotencia de extremo a extremo y exactitud contable.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · System design](../06-system-design/README.md)

### Sistema distribuido

También: sistemas distribuidos

Sistema formado por varias máquinas o servicios que se comunican por red y colaboran como uno solo. Los mensajes pueden perderse, duplicarse o llegar tarde.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### Sistema heredado

También: legacy, código heredado

Sistema antiguo que sigue en uso y es difícil de cambiar.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*sistema legacy* → [Legacy](L.md#legacy)

*sistema legado* → [Legado](L.md#legado)

### size-limit

También: bundlesize

Herramientas que comprueban en CI que el tamaño del bundle de JavaScript no supera un límite fijado.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Skill

También: Agent Skills

Carpeta con un SKILL.md (nombre, descripción e instrucciones) y, opcionalmente, scripts. El agente solo ve la descripción hasta que la tarea la necesita y entonces carga el resto. Agent Skills es su formato abierto.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### SKILL.md

Archivo principal de una skill: frontmatter YAML con nombre y descripción, seguido de las instrucciones que el agente carga cuando la tarea lo requiere.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### Skip

También: xfail, it.skip, t.Skip, @pytest.mark.skip, @skip

Marcas de los frameworks de tests para saltarse un test (skip) o darlo por esperado que falle (xfail, en pytest). Que un agente las añada sin pedirlo es señal de trampa.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### Skip link

También: enlace para saltar al contenido

Enlace al principio de la página, visible al recibir foco, que permite saltar la navegación y llegar directo al contenido principal con el teclado.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### SKIP LOCKED

También: FOR UPDATE SKIP LOCKED

Opción que hace que la consulta se salte las filas ya bloqueadas por otros. Permite que varios workers tomen trabajos distintos de una tabla sin pisarse.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### skipLibCheck

También: allowJs, checkJs

Opciones de `tsconfig`: `skipLibCheck` no comprueba los tipos de las librerías, `allowJs` admite archivos JavaScript y `checkJs` también los comprueba.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### SLA

*Service Level Agreement* · También: acuerdo de nivel de servicio

Acuerdo de nivel de servicio: compromiso formal sobre disponibilidad o rendimiento (por ejemplo, 99,9 % del tiempo en marcha), normalmente con consecuencias si no se cumple.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · System design](../06-system-design/README.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### Slash commands

También: slash command, comandos de barra

Comandos que escribes en el chat de un agente empezando por `/` (por ejemplo `/speckit-plan`) para lanzar una acción o plantilla predefinida.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### SLI

*Service Level Indicator* · También: indicador de nivel de servicio

Medida de lo bien que funciona un servicio desde el punto de vista del usuario, normalmente como proporción: peticiones correctas entre peticiones totales, o servidas en menos de 300 ms.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · System design](../06-system-design/README.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*slices* → [Vertical Slice Architecture](V.md#vertical-slice-architecture)

*sliding window* → [Ventana deslizante](V.md#ventana-deslizante)

### Sliding window counter

También: ventana deslizante, sliding window

Algoritmo de rate limiting que combina el contador de la ventana actual con el de la anterior, ponderado por el tiempo transcurrido. Aproximado, barato y con error muy bajo.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · System design](../06-system-design/README.md)

### Sliding window log

También: log de ventana deslizante

Algoritmo de rate limiting que guarda el timestamp de cada petición y cuenta las de la última ventana. Es exacto, pero caro en memoria.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Slim

También: slim image

Variante reducida de una imagen oficial (por ejemplo node:22-slim) que quita paquetes no esenciales para ocupar menos y tener menos superficie de ataque.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### SLO

*Service Level Objective* · También: SLOs, objetivo de nivel de servicio

Objetivo medible de calidad de un servicio, como "el 99,9 % de las peticiones responde en menos de 300 ms". Alertar cuando se pone en riesgo un SLO, y no por cada causa posible, reduce el ruido.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Sloppy quorum

También: quórum laxo

Variante del quórum que, si los nodos habituales no responden, acepta escrituras en otros nodos temporalmente. Gana disponibilidad pero rompe la garantía de W + R > N.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Slopsquatting

Ataque a la cadena de suministro que aprovecha los paquetes que los modelos de IA inventan: el atacante registra ese nombre en npm o PyPI con código malicioso y espera a que alguien, o un agente, lo instale.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### Sloth

Herramienta open source que genera reglas de Prometheus (registros y alertas) a partir de definiciones de SLO en YAML.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Slots

También: slot, huecos

Huecos con nombre en un componente donde se inserta contenido arbitrario (`children`, `icon`, `actions`). Dan flexibilidad sin multiplicar props.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

*slowapi* → [express-rate-limit](E.md#express-rate-limit)

### SLSA

*Supply-chain Levels for Software Artifacts* · También: Source Track

Marco por niveles para garantizar que un artefacto se construyó desde el código esperado, en un build confiable y con procedencia verificable. La versión 1.2 (2025) añade requisitos sobre el código fuente (Source Track).

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*small batches* → [Lotes pequeños](L.md#lotes-pequeños)

*small CLs* → [CL pequeño](C.md#cl-pequeño)

*smell* → [Code smell](C.md#code-smell)

*smells* → [Code smell](C.md#code-smell)

*smoke* → [Tipos de prueba de carga](T.md#tipos-de-prueba-de-carga)

### Snapshot

También: instantánea, snapshots, captura de referencia, __screenshots__

Copia del estado completo en un momento dado. Combinado con un log de eventos, permite reconstruir el estado sin reprocesar toda la historia.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*snapshot events* → [Thin events](T.md#thin-events)

### Snapshot test

También: snapshot, snapshots

Test que guarda la salida de un código (por ejemplo, un componente renderizado) y falla si cambia. Si se regenera sin mirarlo, no detecta nada.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### Snowflake ID

También: snowflake, ID de 64 bits

Identificador de 64 bits que combina marca de tiempo, máquina y secuencia, popularizado por Twitter. Al superar 2⁵³, JavaScript lo redondea; por eso muchas APIs lo envían como string.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### SNS/SQS

*Simple Notification Service / Simple Queue Service* · También: SNS, SQS

Servicios de AWS: SNS publica mensajes a muchos suscriptores; SQS es una cola gestionada.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Snyk

Plataforma comercial de seguridad que analiza dependencias (SCA), código e imágenes de contenedor.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*soak* → [Tipos de prueba de carga](T.md#tipos-de-prueba-de-carga)

### Sobreingeniería

También: overengineering, over-engineering

Añadir más abstracción, configuración o generalidad de la que el problema necesita. Multiplica el código que hay que leer y mantener sin aportar.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### Sobremockear

También: over-mocking, mockear de más

Abusar de los mocks hasta que los tests verifican la implementación (qué método se llamó y en qué orden) en vez del resultado, o nunca ejecutan el código real. Esos tests se rompen con cada refactor y pasan aunque haya bugs.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*sobrescritura* → [Override](O.md#override)

### Socket

También: sockets

Extremo de una conexión de red que un programa abre para enviar y recibir datos. En Unix se maneja como un descriptor de fichero más.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Redes](../02-fundamentos/06-redes.md)

### Socket.IO

También: ws

Socket.IO es una librería de tiempo real para Node que usa WebSocket con reconexión y salas; `ws` es una librería más básica de WebSocket para Node.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*soft delete* → [Borrado lógico](B.md#borrado-lógico)

### Software or Data Integrity Failures

También: A08

Categoría A08 del OWASP Top 10:2025: aceptar actualizaciones, datos o deserializaciones sin verificar que no han sido manipulados.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Software Supply Chain Failures

También: A03

Categoría A03, nueva en el OWASP Top 10:2025: dependencias, builds y pipelines comprometidos. Amplía la antigua categoría de componentes vulnerables.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*software teaming* → [Mob programming](M.md#mob-programming)

### SOLID

*Single responsibility, Open/closed, Liskov substitution, Interface segregation, Dependency inversion* · También: principios SOLID, SolidJS

Cinco principios de diseño orientado a objetos agrupados por Robert C. Martin. Guían cómo repartir responsabilidades y dependencias; aplicados a ciegas generan capas e interfaces innecesarias.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura de software](../04-arquitectura/README.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

*solo añadir* → [Append-only](A.md#append-only)

*solución de fuerza bruta* → [Fuerza bruta](F.md#fuerza-bruta)

*Solver* → [Arquetipos de Staff](A.md#arquetipos-de-staff)

### SonarQube

Plataforma de análisis estático de calidad y seguridad del código, con reglas para muchos lenguajes.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*sonda* → [Probe](P.md#probe)

*sonda de disponibilidad* → [Readiness probe](R.md#readiness-probe)

*sonda de vida* → [Liveness probe](L.md#liveness-probe)

*sondeador* → [Poller](P.md#poller)

*sondeo* → [Polling](P.md#polling)

*sorted map* → [Mapa ordenado](M.md#mapa-ordenado)

### Sorted set

También: sorted sets, conjunto ordenado, ZADD

Estructura de Redis que guarda elementos únicos ordenados por una puntuación (score). Se usa para leaderboards y para colas de timers usando el timestamp como score (`ZADD`).

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*sorting* → [Ordenación](O.md#ordenación)

### Source map

También: source maps

Archivo que relaciona el código transpilado o minificado con el original, para que los errores y el debugger muestren las líneas de tu TypeScript.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*source of truth* → [Fuente de verdad](F.md#fuente-de-verdad)

*SP 800-63B* → [NIST SP 800-63B-4](N.md#nist-sp-800-63b-4)

### SPA

*Single Page Application* · También: single-page application

Aplicación web que carga una sola página y cambia el contenido con JavaScript sin recargar, hablando con el backend por API.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md)

### SPACE

*Satisfaction, Performance, Activity, Communication, Efficiency*

Marco de 2021 (Forsgren, Storey y otros) que mide la productividad de desarrollo en cinco dimensiones: satisfacción y bienestar, resultados, actividad, comunicación y eficiencia y flujo. Desaconseja usar una sola métrica.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Span

También: spans

Cada operación dentro de una traza distribuida (una llamada HTTP, una consulta SQL), con su inicio, duración, atributos y un enlace a su span padre.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### Spanner

También: Google Spanner

Base de datos SQL distribuida globalmente de Google, con transacciones consistentes entre regiones gracias a relojes sincronizados (TrueTime).

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

*spans* → [Traza](T.md#traza)

*SPDX* → [CycloneDX](C.md#cyclonedx)

### Spec

También: especificar, especificación para agentes, specs

Descripción escrita y precisa de lo que hay que construir. Un agente de IA ejecuta muy bien una especificación, también una mala, así que la calidad de la spec importa más que nunca.

Aparece en: [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md)

### Spec Kit

También: spec-kit

Toolkit open source de GitHub (2025) para SDD. Su CLI `specify` prepara el repo con plantillas y comandos para unos cuarenta agentes: constitución, specify, plan, tasks, implement y converge.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md)

### Spec-anchored

Nivel de SDD en el que la spec se mantiene después de implementar y se usa para evolucionar la funcionalidad. Es lo realista para funcionalidades importantes en 2026.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md)

### Spec-as-source

Nivel de SDD en el que la spec es el artefacto principal: los humanos solo editan la spec y el código se regenera desde ella. Casi ninguna herramienta lo consigue.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md)

### Spec-Driven Development

También: SDD, desarrollo guiado por especificaciones

Metodología de la era de los agentes: antes del código se escribe una especificación estructurada (qué y por qué), de ahí un plan técnico y una lista de tareas, y el agente implementa contra todo ello.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### Spec-first

Nivel de SDD en el que escribes la spec antes de la tarea y, al terminar, se olvida. Es donde se quedan la mayoría de herramientas.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md)

### SpecFlow

Antigua herramienta de BDD para .NET, ya sin mantenimiento; su sucesora es Reqnroll.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md)

### Specification by Example

También: especificación por ejemplos, el ejemplo como especificación

Idea, formalizada por Gojko Adzic, de expresar requisitos con ejemplos concretos en vez de frases generales: "49,99 € paga envío y 50,00 € no". Los ejemplos se convierten en tests.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

*specification gaming* → [Reward hacking](R.md#reward-hacking)

*specificity* → [Especificidad](E.md#especificidad)

### specify

También: specify CLI

La herramienta de línea de comandos de GitHub Spec Kit que instala plantillas, scripts y slash commands en el repo.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### Speculative Generality

También: generalidad especulativa

Code smell: abstracciones, parámetros o ganchos para casos futuros que no existen. Muy típico del código generado por IA.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### speedscope

Visor web de flame graphs que acepta perfiles de muchos lenguajes y herramientas.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### SPF

*Sender Policy Framework*

Registro DNS de tipo TXT que indica qué servidores pueden enviar correo en nombre de tu dominio. Ayuda a que tus emails no acaben en spam y a evitar suplantaciones.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

*spf13/cobra* → [Cobra](C.md#cobra)

### Spider trap

También: trampa para crawlers

Estructura de un sitio que genera URLs infinitas (como un calendario con "mes siguiente" sin fin) y atrapa a un crawler sin límite de profundidad.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Spike

También: spikes

Experimento corto y desechable para aprender algo (una API, una tecnología) o reducir incertidumbre antes de construir en serio. No se suele hacer con TDD.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md)

### Split brain

También: cerebro dividido

Situación en la que dos nodos creen a la vez ser el líder y aceptan escrituras, corrompiendo o divergiendo los datos. Suele ocurrir tras un failover mal hecho.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Split Phase

Refactoring: dividir un código que hace dos cosas seguidas (por ejemplo, parsear y calcular) en dos fases separadas con un dato intermedio.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*SPOF* → [Punto único de fallo](P.md#punto-único-de-fallo)

### Spring Boot

También: @SpringBootApplication, Spring, @RestController, @GetMapping, Spring Framework

Framework de Java estándar en grandes empresas, con anotaciones, inyección de dependencias, Spring Data y Spring Security. Spring Boot 4 salió en noviembre de 2025.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

*Spring Boot Actuator* → [Actuator](A.md#actuator)

### Spring Data

También: Spring Security

Módulos de Spring: Spring Data simplifica el acceso a datos con repositorios; Spring Security gestiona autenticación y autorización.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### Spring Modulith

Herramienta oficial de Spring para definir módulos dentro de una aplicación y verificar en tests que no se saltan sus límites.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Sprint

También: sprints

Ciclo de trabajo de duración fija (un mes o menos, a menudo dos semanas) en Scrum, al final del cual hay un incremento utilizable.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### Sprint Backlog

El trabajo elegido para el sprint actual más el plan para hacerlo.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Sprint Goal

También: objetivo del sprint

Objetivo único del sprint en Scrum, que da sentido al trabajo elegido. "Terminar los tickets" no es un buen Sprint Goal.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Sprint Planning

Evento de Scrum al inicio del sprint donde el equipo decide el objetivo del sprint y qué trabajo entra.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Sprint Retrospective

También: retrospectiva, retro, retros

Evento de Scrum en el que el equipo revisa cómo ha trabajado y acuerda mejoras concretas. Si nunca cambia nada, no funciona.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### Sprint Review

Evento de Scrum al final del sprint donde se enseña lo construido a los stakeholders y se ajusta qué hacer después.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Sprout method

También: sprout

Técnica para código legacy: escribir lo nuevo en una función nueva y probada, y llamarla desde el código viejo, en vez de meterlo en la función enorme.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Spy

También: spies, espía

Doble de test que registra cómo se le llamó (argumentos, número de veces) para comprobarlo después en el test.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*SQL distribuido* → [NewSQL](N.md#newsql)

*SQL injection* → [Inyección SQL](I.md#inyección-sql)

*SQL raw* → [$queryRawUnsafe](Q.md#queryrawunsafe)

### SQLAlchemy

ORM y kit de SQL de referencia en Python, con una capa ORM y una capa SQL explícitas.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

*SQLi* → [Inyección SQL](I.md#inyección-sql)

### SQLite

Base de datos relacional que vive en un solo fichero y se ejecuta dentro de tu aplicación, sin servidor. Muy usada en móviles, herramientas y tests.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### SQS

*Simple Queue Service* · También: Amazon SQS

Servicio de colas gestionado de AWS. La versión estándar entrega at-least-once sin orden estricto; la FIFO garantiza orden por grupo y deduplica en una ventana de 5 minutos.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### SQS FIFO

*First In, First Out* · También: cola FIFO

Variante de SQS que respeta el orden dentro de cada grupo de mensajes y elimina duplicados enviados en una ventana de 5 minutos.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Squash

También: squash merge

Integrar un pull request condensando todos sus commits en uno solo sobre la rama principal.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### Squawk

Linter de migraciones SQL para PostgreSQL que avisa de operaciones que bloquean tablas.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### sr-only

También: visually hidden, texto oculto visualmente

Clase CSS que oculta un texto a la vista pero lo deja accesible al lector de pantalla, para dar contexto a iconos o enlaces.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### srcset

También: sizes, imágenes responsivas

Atributos de `<img>` que ofrecen varias resoluciones (`srcset`) e indican qué ancho ocupará la imagen (`sizes`), para que el navegador descargue la más adecuada.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### SRE

*Site Reliability Engineering* · También: ingeniería de fiabilidad, Site Reliability Engineer

Disciplina creada en Google que aplica ingeniería de software a la operación: objetivos de fiabilidad medibles (SLO), error budgets, guardias sostenibles y postmortems sin culpables.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

*sRGB* → [Espacio de color](E.md#espacio-de-color)

### SRP

*Single Responsibility Principle* · También: principio de responsabilidad única

Principio de SOLID: un módulo debe tener un solo motivo para cambiar, es decir, responder ante un solo actor. No significa «una clase hace una sola cosa».

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

### SRTBOT

*Subproblems, Relate, Topological order, Base case, Original problem, Time*

Método del curso MIT 6.006 para plantear un problema de programación dinámica: definir subproblemas, relacionarlos, darles un orden, fijar los casos base, resolver el original y analizar el tiempo.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### ss

También: ss -ltnp

Comando de Linux que muestra conexiones y puertos abiertos; ss -ltnp lista los puertos TCP en escucha y qué proceso los usa.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### SSD

*Solid State Drive* · También: disco de estado sólido

Disco basado en memoria flash, sin partes móviles. Una lectura aleatoria tarda unos 100 µs: mil veces más que la RAM, pero mucho menos que un disco mecánico.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md)

### SSE

*Server-Sent Events* · También: EventSource, text/event-stream

Técnica para que el servidor envíe eventos al cliente de forma continua sobre una conexión HTTP normal, solo en ese sentido. La usan muchas APIs de LLM para el streaming de tokens.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### SSG

*Static Site Generation* · También: generación estática

El HTML de cada página se genera en build y se sirve desde un CDN. Es lo más rápido y barato, pero solo vale para contenido que cambia poco.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### SSH

*Secure Shell* · También: claves SSH

Protocolo para conectarse de forma segura a otra máquina por terminal. Suele autenticarse con un par de claves asimétricas.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

*SSH keys* → [Claves SSH](C.md#claves-ssh)

*SSL* → [TLS](T.md#tls)

### sslmode

También: sslmode=require, verify-full

Parámetro de conexión de Postgres que exige TLS. `require` cifra; `verify-full` además comprueba el certificado y el nombre del servidor.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### SSR

*Server-Side Rendering* · También: renderizado en servidor

El servidor genera el HTML en cada petición; el navegador lo muestra rápido y luego lo hidrata para hacerlo interactivo. Cuesta cómputo por petición.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### SSRF

*Server-Side Request Forgery*

Ataque en el que se engaña al servidor para que haga peticiones a una URL elegida por el atacante, por ejemplo a servicios internos o a los metadatos de la nube que guardan credenciales.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### SST

Framework para construir y desplegar aplicaciones serverless e infraestructura en AWS con TypeScript.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*stable sort* → [Ordenación estable](O.md#ordenación-estable)

### Stack

También: stack tecnológico, tech stack, stacks

En Pulumi, cada instancia independiente de un programa de infraestructura, normalmente una por entorno (dev, staging, prod).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*stack frame* → [Pila de llamadas](P.md#pila-de-llamadas)

### Stack overflow

También: desbordamiento de pila

Error que ocurre cuando la pila de llamadas se queda sin espacio, normalmente por una recursión demasiado profunda o sin caso base.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### Stack Overflow Developer Survey

También: encuesta de Stack Overflow

Encuesta anual de Stack Overflow a decenas de miles de desarrolladores sobre herramientas, uso de IA y confianza. Es autoseleccionada y de percepción, no de medida.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

### Stack trace

También: traceback, traza de pila, stack traces

Lista de llamadas activas en el momento de un error, con archivo y línea de cada una. En Python se llama traceback y el error está abajo; en Java, JS y Go arriba.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md)

*staff archetypes* → [Arquetipos de Staff](A.md#arquetipos-de-staff)

### Staff engineer

También: staff, Staff+, ingeniero staff

Nivel por encima de senior en la carrera técnica: su alcance son varios equipos y varios años, define qué construir además de cómo y cambia la forma de trabajar de la organización.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md)

### StaffEng

Web gratuita de Will Larson con guías y entrevistas sobre el camino a Staff y Principal, incluidos los arquetipos de Staff.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Los primeros 90 días en una empresa grande](../10-carrera-y-entrevistas/07-primeros-90-dias.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*stage* → [Job](J.md#job)

*stages* → [Job](J.md#job)

### Staging

También: preproducción, entorno de staging

Entorno lo más parecido posible a producción donde se prueba un cambio antes de lanzarlo a los usuarios reales.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

### Staging area

También: index, área de preparación

En Git, la zona donde preparas qué cambios entrarán en el próximo commit (con git add).

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Stakeholder

También: stakeholders, partes interesadas

Persona o grupo afectado por un proyecto o con voz en él, aunque no escriba código: producto, diseño, otros equipos, dirección, soporte, legal.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

### stale-while-revalidate

Directiva de caché (y estrategia) que permite servir el valor viejo mientras se recalcula el nuevo en segundo plano. Evita esperas y avalanchas al caducar.

Aparece en: [03 · Caché](../03-backend/09-cache.md)

*stampede* → [Cache stampede](C.md#cache-stampede)

### Standard Schema

Interfaz común que implementan Zod, Valibot, ArkType y otras, para que un framework acepte cualquier librería de validación.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### Standard Webhooks

Especificación abierta de cómo firmar, enviar y verificar webhooks de forma consistente, con librerías listas.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

*Standards Track* → [Community Group](C.md#community-group)

### STAR

*Situación, Tarea, Acción, Resultado* · También: método STAR

Estructura para contar una historia en una entrevista behavioral: contexto mínimo, qué te tocaba a ti, qué hiciste tú paso a paso y qué cambió, con números si puede ser.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### STAR-L

*Situación, Tarea, Acción, Resultado, Learning (aprendizaje)* · También: STARR

Variante de STAR que añade al final qué aprendiste o qué harías distinto. Para nivel senior es casi obligatoria.

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### startTransition

También: useDeferredValue

APIs de React para marcar actualizaciones como no urgentes. `startTransition` envuelve un cambio de estado; `useDeferredValue` retrasa un valor para que lo urgente (como escribir) responda primero.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

### Startup probe

Comprobación de Kubernetes que da tiempo a un contenedor lento en arrancar antes de que empiecen a evaluarse las otras probes.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*stash* → [git stash](G.md#git-stash)

*state* → [Parámetro state](P.md#parámetro-state)

*state locking* → [Bloqueo de estado](B.md#bloqueo-de-estado)

*state machine* → [Máquina de estados](M.md#máquina-de-estados)

*State of DevOps* → [DORA](D.md#dora)

### Stateful

También: con estado

Servicio que guarda estado en el propio proceso (sesiones en memoria, conexiones WebSocket, partidas). Un reinicio lo borra y escalar exige que cada usuario vuelva a la misma instancia.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Stateless

También: sin estado

Servicio que no guarda nada propio entre una petición y la siguiente; el estado vive en una base de datos, caché o token. Cualquier instancia puede atender cualquier petición, lo que facilita escalar en horizontal.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*statement_timeout* → [AbortSignal.timeout](A.md#abortsignaltimeout)

*static analysis* → [Análisis estático](A.md#análisis-estático)

*static typing* → [Tipado estático](T.md#tipado-estático)

*status code* → [Código de estado HTTP](C.md#código-de-estado-http)

*status page* → [Página de estado](P.md#página-de-estado)

*stderr* → [Flujos estándar](F.md#flujos-estándar)

*stdin* → [Flujos estándar](F.md#flujos-estándar)

### stdout

Salida estándar de un proceso. La Twelve-Factor App recomienda que la aplicación escriba sus logs ahí y que la plataforma los recoja.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### Steering

También: .kiro/steering

En Kiro, ficheros de contexto permanente del proyecto (convenciones, stack) que el agente carga siempre. Equivalen a la constitución de Spec Kit.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### Step

También: steps, paso

Cada paso de un job de GitHub Actions: un comando (run:) o una action reutilizable (uses:).

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

### Step definitions

También: definiciones de pasos, steps

Código que conecta cada frase de un escenario Gherkin con lo que hay que ejecutar. Con el tiempo pueden convertirse en un pequeño framework que mantener.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

*Step Functions* → [AWS Step Functions](A.md#aws-step-functions)

### Step into

También: step over, step out, paso a paso

Órdenes del debugger para avanzar: *step over* ejecuta la línea sin entrar en las funciones, *step into* entra en la función llamada y *step out* termina la actual y vuelve a quien la llamó.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### Sticky sessions

También: sesiones pegajosas, afinidad, session affinity, cookie-based affinity

Configuración del balanceador para que un usuario vaya siempre a la misma instancia. Es necesaria si la app guarda estado en memoria, pero si esa instancia cae, el usuario pierde su sesión.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*stock options* → [Opciones sobre acciones](O.md#opciones-sobre-acciones)

### stop_reason

También: finish_reason

Campo de la respuesta de un LLM que indica por qué paró de generar: terminó, alcanzó el máximo de tokens, quiere usar una herramienta... Hay que comprobarlo para detectar respuestas truncadas.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Store

También: stores

Contenedor centralizado de estado compartido por varios componentes, como los de Redux, Zustand, Pinia o Svelte.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*store global* → [Estado global](E.md#estado-global)

*stored procedure* → [Procedimiento almacenado](P.md#procedimiento-almacenado)

*stories* → [Historia (Storybook)](H.md#historia-storybook)

**.stories.tsx* → [Historia (Storybook)](H.md#historia-storybook)

*story* → [Historia (Storybook)](H.md#historia-storybook)

*story bank* → [Banco de historias](B.md#banco-de-historias)

### Story points

También: puntos de historia, puntos

Estimación relativa del tamaño de una tarea (esfuerzo, complejidad, incertidumbre), a menudo con la serie de Fibonacci. No deben convertirse en horas ni servir para comparar equipos.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Storybook

Herramienta para desarrollar, documentar y probar componentes aislados. Cada historia es un estado concreto del componente, y sobre ellas se montan documentación, pruebas de interacción, accesibilidad y regresión visual. Incluye un servidor MCP para agentes.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### strace

Herramienta de Linux que muestra en vivo las syscalls que hace un proceso. Útil para ver qué está haciendo un programa cuando no hay logs.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Strangler fig

También: Strangler Fig Application, patrón estrangulador, higuera estranguladora, strangler

Patrón para sustituir un sistema legacy poco a poco: el nuevo va asumiendo funcionalidades alrededor del viejo hasta que este se puede retirar, sin una reescritura de golpe.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

*strategic DDD* → [DDD estratégico](D.md#ddd-estratégico)

### Strategy

También: patrón strategy, estrategia

Patrón que encapsula algoritmos intercambiables tras una misma interfaz para elegir uno sin conocer sus detalles. Sustituye a un switch que crece (un cálculo por país o método de pago).

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Stream

También: log, log distribuido, streams

Registro ordenado de mensajes que se guarda durante un tiempo configurable; cada grupo de consumidores lleva su propia posición (offset) y puede releer. Ideal para eventos que consumen varios sistemas. Ejemplos: Kafka, Kinesis.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

### Stream de eventos

También: streams, event stream, log de eventos

Log ordenado y persistente de eventos que cada consumidor lee a su ritmo y puede releer. Ejemplos: Kafka, Redis Streams, Kinesis.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*stream processing* → [Procesamiento de streams](P.md#procesamiento-de-streams)

### Streaming

También: streaming de tokens, en streaming, stream, procesamiento de streams, event streaming, procesamiento en streaming, datos en streaming

Procesar datos a medida que llegan, uno a uno o en pequeños lotes, sin tenerlos todos en memoria. En entrevistas aparece como extensión: "¿y si los datos llegan en streaming?".

Aparece en: [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [02 · Redes](../02-fundamentos/06-redes.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Streaming SSR

También: streaming

Enviar el HTML en trozos: primero la estructura y lo rápido, y las partes lentas cuando sus datos están listos, en lugar de esperar a tener la página completa.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*stress* → [Tipos de prueba de carga](T.md#tipos-de-prueba-de-carga)

### strict

También: "strict": true, modo estricto

Opción de `tsconfig` que activa un grupo de comprobaciones de TypeScript, entre ellas `strictNullChecks` y `noImplicitAny`.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*strict CSP* → [CSP estricta](C.md#csp-estricta)

*strict-dynamic* → [CSP estricta](C.md#csp-estricta)

### Strict-Transport-Security

*HTTP Strict Transport Security* · También: HSTS

Cabecera que obliga al navegador a usar siempre HTTPS con ese dominio durante un tiempo, para que nadie pueda forzar una conexión sin cifrar.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### strict: true

También: modo estricto, strict mode

Opción de TypeScript (en `tsconfig.json`) que activa las comprobaciones de tipos más exigentes, como no permitir nulos sin controlar.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

### strictNullChecks

Opción de TypeScript que impide que `null` y `undefined` quepan en cualquier tipo. Sin ella, un `User` puede ser `null` aunque el tipo no lo diga.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### STRIDE

*Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege* · También: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege

Lista de Microsoft de seis categorías de amenaza para no olvidar ninguna: suplantar identidad, alterar datos, negar haber hecho algo, filtrar información, denegar el servicio y escalar privilegios.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Strike

También: precio de ejercicio, strike price

Precio fijo al que una opción sobre acciones te permite comprar cada acción. Si la acción vale menos que el strike, la opción no tiene valor.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

### Stripe

Proveedor de pagos online con API para cobros, suscripciones y webhooks. El playbook lo usa como ejemplo de flujo de pago y de API bien diseñada.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

### Stripe Elements

También: Elements, Stripe Checkout, Checkout

Componentes de Stripe para cobrar sin que la tarjeta pase por tu servidor: Elements son campos que se incrustan en tu web; Checkout es una página de pago alojada por Stripe.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

*Stripe-Signature* → [Firma de webhook](F.md#firma-de-webhook)

*strokeStyle* → [Tipos compuestos](T.md#tipos-compuestos)

*strong consistency* → [Consistencia fuerte](C.md#consistencia-fuerte)

*Strong Customer Authentication* → [3D Secure](0-9.md#3d-secure)

*strong typing* → [Tipado fuerte](T.md#tipado-fuerte)

### strong_migrations

Gema de Rails que detecta operaciones de migración peligrosas; su README es una buena lista de qué evitar y su alternativa segura.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### struct

Tipo compuesto que agrupa campos con nombre. En Go es la forma principal de definir tipos de datos.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*structlog* → [Pino](P.md#pino)

*structural search* → [Búsqueda estructural](B.md#búsqueda-estructural)

*structural typing* → [Tipado estructural](T.md#tipado-estructural)

*structured interviewing* → [Entrevista estructurada](E.md#entrevista-estructurada)

*structured logging* → [Log estructurado](L.md#log-estructurado)

### Structured outputs

También: salidas estructuradas

Función de los LLM que garantiza que la respuesta cumple un esquema JSON concreto. Garantiza la forma, no que los datos sean correctos.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

### Structurizr

Herramienta de Simon Brown que define un modelo C4 en un DSL de texto (workspace.dsl) y genera varias vistas coherentes de él.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Stryker

También: Stryker Mutator

Herramienta de mutation testing para JavaScript/TypeScript, C# y Scala.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Stub

También: stubs

Doble de test que devuelve respuestas fijas preparadas para el test, sin comprobar cómo se le llama. En API-first también se llama stub al esqueleto de servidor generado desde el contrato.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Style Dictionary

También: outputReferences

La herramienta de build de tokens más extendida (versión 5). Lee tokens en DTCG, aplica transformaciones y genera salidas por plataforma: CSS, SCSS, JS/TS, Swift, Android, Compose. Su opción `outputReferences` conserva los alias como `var()`.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*styled-components* → [CSS-in-JS](C.md#css-in-js)

### Stylelint

También: stylelint-declaration-strict-value

Linter para CSS. Con el plugin `stylelint-declaration-strict-value` puedes obligar a usar variables en propiedades como `color` o `z-index` y bloquear literales.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md)

### StyleX

Sistema de estilos de Meta que se escribe en JavaScript y se compila a CSS atómico en build, sin runtime.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

*sub* → [Claims](C.md#claims)

*sub-recurso* → [Recurso](R.md#recurso)

### Subagente

También: subagentes, subagent

Otra instancia del modelo con su propio contexto limpio a la que el agente principal delega una subtarea (buscar en el código, revisar un diff) y de la que recibe solo un resumen. Ahorra contexto a cambio de más tokens en total.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

*subcomponentes* → [Composición](C.md#composición)

### Subconsulta

También: subquery, subconsultas

Consulta SQL escrita dentro de otra, por ejemplo en un `WHERE ... IN (SELECT ...)`.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Subdominio

También: subdominios, subdomain

Parte del dominio de negocio con entidad propia. En DDD se clasifican en core, supporting y generic para decidir dónde invertir esfuerzo y qué comprar hecho.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*subdominio core* → [Core domain](C.md#core-domain)

*subdominio generic* → [Generic subdomain](G.md#generic-subdomain)

*subdominio genérico* → [Generic subdomain](G.md#generic-subdomain)

*subida multiparte* → [Multipart upload](M.md#multipart-upload)

### Subred

También: subnet, subredes, subred pública, subred privada

Subdivisión de una red. Una subred pública es accesible desde internet; una privada no. Las bases de datos deben ir en subredes privadas.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### Subsecuencia común más larga

También: LCS, longest common subsequence

Problema de encontrar la secuencia más larga que aparece, en el mismo orden pero no necesariamente seguida, en dos textos. Es la base de herramientas como diff.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*success criterion* → [Criterio de éxito](C.md#criterio-de-éxito)

### sudo

Comando de Unix para ejecutar otro comando con permisos de administrador (root).

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

*suggestion* → [Conventional Comments](C.md#conventional-comments)

*suite de regresión* → [Eval de regresión](E.md#eval-de-regresión)

*suma de prefijos* → [Prefijo acumulado](P.md#prefijo-acumulado)

*Sunset* → [Deprecation y Sunset](D.md#deprecation-y-sunset)

### Supabase

También: Neon

Supabase y Neon son servicios de Postgres gestionado en la nube, con pooler de conexiones incluido.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Superficie de ataque

También: attack surface

Conjunto de puntos por los que un atacante puede interactuar con el sistema: rutas públicas, formularios, colas, archivos subidos. Cuanto mayor, más hay que proteger.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Superusuario

También: superuser

Usuario con todos los permisos (en una base de datos, en un sistema). Conectar la aplicación como superusuario multiplica el daño de cualquier fallo.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Supervisor

También: árbol de supervisión, supervisión, supervisores

En el modelo de actores, actor que vigila a otros y decide qué hacer si fallan, normalmente reiniciarlos.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Supply chain

También: cadena de suministro, supply chain attack, software supply chain, ataque a la cadena de suministro

Todo lo que interviene en tu software sin ser tu código: dependencias, imágenes base, actions de CI, herramientas de build. Un ataque a la cadena de suministro compromete una de esas piezas para llegar a ti.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

### Supporting subdomain

También: subdominio supporting, supporting, subdominio de soporte

Subdominio necesario y específico de tu negocio, pero que no te diferencia. Suele bastar con código sencillo, sin todo el aparato de DDD táctico.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*suspend* → [Corrutina](C.md#corrutina)

### Suspense

También: <Suspense>

Componente de React que muestra un contenido de reserva (`fallback`) mientras una parte del árbol espera datos o código. Es la base del streaming.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md)

*sustainable pace* → [Ritmo sostenible](R.md#ritmo-sostenible)

### Svelte

También: runes, $state, $derived, $effect

Framework que compila los componentes a JavaScript eficiente. Svelte 5 usa *runes* para la reactividad explícita: `$state` (estado), `$derived` (valor derivado) y `$effect` (efecto secundario).

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### SvelteKit

Meta-framework de Svelte con routing por archivos (`+page.svelte`), loaders y renderizado en servidor. Versión 3 desde octubre de 2026.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*Swagger* → [OpenAPI](O.md#openapi)

*swallowed error* → [Error silenciado](E.md#error-silenciado)

*swallowed exception* → [catch vacío](C.md#catch-vacío)

*swap* → [Paginación](P.md#paginación)

### Swift

También: UIColor

Lenguaje de Apple para apps de iOS y macOS. El pipeline de tokens genera constantes Swift (como un `UIColor`) desde la misma fuente que el CSS.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

### SwiftUI

Framework declarativo de Apple para construir interfaces en iOS y macOS con Swift (`NavigationStack`, `List`, `.toolbar`).

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

*switch exhaustivo* → [Exhaustividad](E.md#exhaustividad)

*switch repetido* → [Repeated Switches](R.md#repeated-switches)

### switch-exhaustiveness-check

Regla de typescript-eslint que exige que un `switch` sobre una unión trate todos sus casos.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### SWR

*stale-while-revalidate*

Librería de Vercel para estado de servidor que muestra el dato cacheado al instante y lo revalida en segundo plano.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*symmetric encryption* → [Cifrado simétrico](C.md#cifrado-simétrico)

*symptom-based alerting* → [Alertar por síntomas](A.md#alertar-por-síntomas)

*SYN* → [Handshake](H.md#handshake)

*SYN-ACK* → [Handshake](H.md#handshake)

### sync.WaitGroup

También: WaitGroup

Herramienta de Go para esperar a que un grupo de goroutines termine.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*sync/atomic* → [AtomicInteger](A.md#atomicinteger)

### synchronized

También: with lock:

Palabra clave de Java que hace que un bloque o método se ejecute con un lock tomado, de modo que solo un hilo a la vez lo recorre. En Python el equivalente habitual es with lock:.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*synchronous replication* → [Replicación síncrona y asíncrona](R.md#replicación-síncrona-y-asíncrona)

### synchronous_commit

Parámetro de Postgres que controla si una transacción espera a que las réplicas confirmen la escritura antes de darse por completada.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*syntactic sugar* → [Azúcar sintáctico](A.md#azúcar-sintáctico)

### Syscall

También: llamada al sistema, system call, syscalls

Petición de un programa al kernel para hacer algo que no puede hacer solo: abrir un fichero, usar la red, crear un proceso. Cruzar a modo kernel cuesta más que una llamada normal.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### System design

También: diseño de sistemas, entrevista de system design

Entrevista de 45-60 minutos en la que diseñas un sistema a partir de un enunciado abierto (p. ej. un acortador de URLs): requisitos, estimaciones, API, datos, componentes, cuellos de botella y trade-offs. Es la ronda que más pesa para el nivel.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md)

### System Design Primer

Repositorio gratuito en GitHub de referencia para aprender conceptos y ejercicios de system design.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

*system prompt* → [Prompt de sistema](P.md#prompt-de-sistema)

*system tokens* → [Token semántico](T.md#token-semántico)

### systemctl

También: journalctl, systemd

Comandos de systemd, el gestor de servicios de muchas distribuciones Linux: systemctl arranca, para y consulta servicios, y journalctl muestra sus logs.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
