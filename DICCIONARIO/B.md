# Diccionario · B

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

### B-tree

También: árbol B, B+tree, B-trees

Árbol con muchos hijos por nodo, diseñado para que cada nodo ocupe una página de disco: con 3-4 niveles indexa millones de filas leyendo muy pocas páginas. Es la estructura de los índices de casi todas las bases de datos relacionales.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Babel

Compilador de JavaScript que transforma sintaxis moderna en código compatible con entornos antiguos.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*back-of-the-envelope* → [Estimación back-of-the-envelope](E.md#estimación-back-of-the-envelope)

### Back-pressure

También: contrapresión, backpressure

Señal de un componente saturado hacia quien le envía trabajo para que frene: colas acotadas que rechazan, control de flujo o respuestas `429`/`503` con `Retry-After`.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [06 · System design](../06-system-design/README.md)

### Backend

También: back

La parte de una aplicación que se ejecuta en servidores: lógica de negocio, APIs, base de datos y procesos en segundo plano.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md)

### Backend de observabilidad

También: Grafana, Datadog, Honeycomb, Jaeger

Sistema que almacena y permite consultar la telemetría. Ejemplos: Grafana (dashboards, open source), Datadog y Honeycomb (comerciales), Jaeger (trazas, open source).

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Backend remoto

También: backend, remote backend, backend "s3"

Lugar compartido donde se guarda el estado de Terraform (un bucket S3 o GCS, por ejemplo), con cifrado y bloqueo para que dos personas no apliquen cambios a la vez.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### Backfill

También: rellenar por lotes, migración de datos, relleno de datos

Proceso que rellena en segundo plano los datos de una columna o tabla nueva a partir de los existentes. Debe ir por lotes y con límite de ritmo para no saturar la base de datos.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*Background Agents* → [Cloud Agents](C.md#cloud-agents)

### Backlog

Lista priorizada de tareas pendientes de un equipo o producto.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

### Backoff

También: backoff exponencial, exponential backoff, retroceso exponencial

Estrategia de reintentos en la que se espera cada vez más entre intentos (1 s, 2 s, 4 s...) para no saturar un servicio que ya está fallando.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [02 · Redes](../02-fundamentos/06-redes.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

### Backtracking

También: backtracking catastrófico, vuelta atrás

Técnica que construye una solución paso a paso y, cuando un camino no lleva a nada, deshace el último paso y prueba otro. Se usa en permutaciones, sudokus o combinaciones.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

*backward compatibility* → [Compatibilidad hacia atrás](C.md#compatibilidad-hacia-atrás)

### Baggage

Señal de OpenTelemetry para propagar pares clave-valor (como el ID de cliente) junto con la petición a través de todos los servicios.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

*bajar de nivel* → [Down-level](D.md#down-level)

*bajo acoplamiento* → [Acoplamiento](A.md#acoplamiento)

### Balanceador de carga

También: load balancer, balanceador, balanceo de carga

Componente que reparte las peticiones entre varias instancias de tu aplicación y saca de la rotación las que fallan. Es lo que permite escalar horizontalmente y desplegar sin cortes.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*balanceador L4* → [L4](L.md#l4)

*balanceador L7* → [Capa 7](C.md#capa-7)

### Banco de historias

También: story bank, banco de 6-8 historias

Documento propio con seis a ocho historias reales escritas en STAR-L y una tabla que dice qué familias de preguntas behavioral cubre cada una. Evita improvisar en la entrevista.

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### Banda salarial

También: salary band, bandas salariales, rango salarial

Rango de salario fijado para un nivel en una empresa. El nivel fija la banda y dentro de ella se negocia.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

*bandera roja* → [Red flag](R.md#red-flag)

*bandwidth* → [Ancho de banda](A.md#ancho-de-banda)

### Banner

Franja de aviso destacada, normalmente arriba de una página o sección, que informa de algo importante y persistente (un error, un mantenimiento) hasta que el usuario lo cierra o se resuelve.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

### Barrel import

También: imports de barril, barrel file

Importar desde un `index.ts` que reexporta todo un paquete. Puede hacer que se cargue mucho más código del necesario e inflar el bundle.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*barreras de protección* → [Guardrails](G.md#guardrails)

### Base de datos

También: bases de datos, database, BD

Sistema que guarda y consulta datos de forma persistente y organizada, como PostgreSQL, MySQL o SQLite.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### Base de datos compartida

También: shared database

Anti-patrón en el que varios servicios leen y escriben las mismas tablas; la base de datos se convierte en una API sin contrato y nadie puede cambiarla sin coordinar.

Aparece en: [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Base de datos de grafos

También: grafos, graph database

Base de datos que guarda nodos y relaciones, optimizada para consultas de varios saltos (amigos de amigos). Ejemplo: Neo4j.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Base de datos documental

También: documental, document database

Base de datos que guarda documentos JSON flexibles, sin esquema fijo. Encaja con agregados que se leen enteros. Ejemplo: MongoDB.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Base de datos gestionada

También: RDS, Aurora, Cloud SQL, AlloyDB, Azure SQL

Base de datos relacional que el proveedor cloud opera por ti (copias, parches, réplicas): RDS y Aurora en AWS, Cloud SQL y AlloyDB en Google, Azure SQL en Azure.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*base de datos NoSQL* → [NoSQL](N.md#nosql)

### Base de datos relacional

*Structured Query Language* · También: relacional, SQL, datos relacionales

Base de datos que organiza los datos en tablas con esquema y relaciones, consultadas con SQL, con transacciones ACID y joins. Postgres y MySQL son las más usadas; es la opción por defecto.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Base de datos vectorial

También: vector database, vectoriales, índice vectorial

Base de datos o índice que guarda embeddings y busca los más parecidos a uno dado. Se usa en búsqueda semántica y RAG.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

*base image* → [Imagen base](I.md#imagen-base)

### Base UI

También: @base-ui/react

Librería de componentes React headless del equipo que creó Radix, Material UI y Floating UI. Estable (1.0) desde diciembre de 2025 y base por defecto de shadcn/ui desde julio de 2026.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Base vectorial

También: base de datos vectorial, vector database

Base de datos que guarda embeddings y busca rápidamente los más parecidos a uno dado.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Base62

También: base 62

Codificación que usa 62 caracteres (a-z, A-Z, 0-9) para representar números de forma compacta en URLs. 7 caracteres dan unos 3,5 billones de combinaciones.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Base64

También: base64url

Forma de codificar datos binarios como texto. No es cifrado: cualquiera puede decodificarlo. base64url es la variante segura para URLs que usan los JWT.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Baseline

Etiqueta de MDN y los navegadores que indica que una función web funciona en todos los navegadores principales y se puede usar sin preocuparse.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

*BaseModel* → [Pydantic](P.md#pydantic)

*bash* → [Shell](S.md#shell)

### Batch

También: en lotes, por lotes, lotes, procesamiento por lotes

Procesar datos acumulados en bloques grandes de una vez, en lugar de uno a uno a medida que llegan. Es más barato y exacto, pero con más retraso.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Batch API

También: Message Batches API, API de lotes

API de los proveedores de LLMs para enviar muchas peticiones a la vez y recibir los resultados más tarde (horas), con un descuento (la de Anthropic, un 50 %).

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

### Batch processing

También: procesamiento por lotes, batch API

Enviar muchas peticiones juntas para que se procesen de forma asíncrona, sin respuesta inmediata. Es más barato y sirve para trabajo no interactivo.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Batching

También: agrupar peticiones, lotes

Agrupar muchas operaciones pequeñas en una sola (una consulta con muchos IDs en lugar de una por ID) para pagar la latencia una vez.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*batching continuo* → [Continuous batching](C.md#continuous-batching)

*batería de regresión* → [Test de regresión](T.md#test-de-regresión)

### Baterías incluidas

También: batteries included, con opiniones, opinionated

Framework que trae decididas la estructura, el ORM, la autenticación y las convenciones (Django, NestJS, Spring Boot, Rails, Laravel), frente a los minimalistas donde eliges tú las piezas.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### bcrypt

También: scrypt, PBKDF2

Algoritmos de hash de contraseñas lentos y con sal. bcrypt es el más veterano, scrypt añade coste de memoria y PBKDF2 se usa sobre todo cuando se exige cumplimiento FIPS.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### BDD

*Behavior-Driven Development* · También: Behaviour-Driven Development

Práctica derivada de TDD, descrita por Dan North, que describe el comportamiento con ejemplos concretos que negocio, QA e ingeniería entienden por igual. Su valor principal es la conversación previa, no las herramientas.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Beacon

También: beacons, baliza

Nombre o patrón en el código que delata su intención de un vistazo (`retry`, `cache`, `lock`). Término de *The Programmer's Brain*.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

*Beam* → [Apache Beam](A.md#apache-beam)

### Bean Validation

Estándar de Java para validar objetos con anotaciones (`@NotNull`, `@Size`).

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*Bearer* → [Authorization (cabecera)](A.md#authorization-cabecera)

*BEGIN* → [Transacción](T.md#transacción)

### Behave

Herramienta de BDD para Python que ejecuta escenarios Gherkin.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md)

### Behavioral

También: entrevista behavioral, preguntas de comportamiento, entrevista conductual, preguntas behavioral

Entrevista con preguntas tipo "cuéntame una vez que..." para ver cómo te has comportado en situaciones reales: conflictos, fracasos, liderazgo, presión. Se basa en que lo que hiciste predice lo que harás.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

### Benchmark

También: benchmarks, banco de pruebas, prueba de rendimiento

Medición repetible del rendimiento de un trozo de código o sistema para comparar alternativas o detectar regresiones.

Aparece en: [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md)

*@Benchmark* → [JMH](J.md#jmh)

*BenchmarkXxx* → [go test -bench](G.md#go-test--bench)

### Betting table

También: mesa de apuestas

En Shape Up, la reunión donde se decide qué propuestas (pitches) entran en el siguiente ciclo.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### BFF

*Backend for Frontend* · También: Backends for Frontends

Patrón en el que cada tipo de cliente (web, móvil) tiene su propio backend que agrega y adapta datos de los servicios internos a lo que esa interfaz necesita.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### BFLA

*Broken Function Level Authorization*

Riesgo del OWASP API Top 10: un usuario normal puede invocar funciones reservadas a otros roles, como los endpoints de administración.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### BFS

*Breadth-First Search* · También: búsqueda en anchura

Recorrido de grafo por niveles usando una cola: primero los vecinos directos, luego los que están a distancia dos, etc. Encuentra el camino más corto en número de aristas en grafos sin peso.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

*bg-[#1e40af]* → [Clases arbitrarias](C.md#clases-arbitrarias)

### Bicep

Lenguaje declarativo de Microsoft para infraestructura como código en Azure.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*bifurcación* → [Fork](F.md#fork)

*bifurcar* → [Fork](F.md#fork)

### Big ball of mud

También: gran bola de barro, bola de barro

Sistema sin estructura reconocible, con dependencias en todas direcciones y arreglos sobre arreglos. Según Foote y Yoder, la arquitectura más común en la práctica.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*big bang* → [Reescritura big bang](R.md#reescritura-big-bang)

*Big O* → [Complejidad algorítmica](C.md#complejidad-algorítmica)

### Big Tech

Las grandes tecnológicas (Google, Meta, Amazon, Microsoft, Apple...), cuyo proceso de contratación copian muchas otras empresas.

Aparece en: [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Big-O

También: notación O grande, complejidad asintótica

Notación que describe cómo crece el coste (tiempo o memoria) de un algoritmo cuando crece la entrada n, ignorando constantes. O(n) significa que si duplicas los datos, el trabajo se duplica más o menos.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*BigDecimal* → [Decimal](D.md#decimal)

### Bigtable

También: Google Bigtable

Base de datos wide-column de Google, descrita en un paper de 2006 que inspiró HBase y Cassandra.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

### Binario

También: ejecutable, binary

Fichero con código máquina listo para ejecutar, resultado de compilar un programa.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*bisección* → [git bisect](G.md#git-bisect)

*bisect* → [git bisect](G.md#git-bisect)

*bisect run* → [git bisect](G.md#git-bisect)

*bit.ly* → [Acortador de URLs](A.md#acortador-de-urls)

*Bitmap Heap Scan* → [Index Scan](I.md#index-scan)

### Bitter lesson

También: la lección amarga

Idea de Rich Sutton: a largo plazo, los métodos generales que aprovechan más computación ganan a los que codifican conocimiento humano a mano. Aplicada a SDD: las reglas detalladas para la IA podrían no escalar.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### BLAKE3

Función hash criptográfica moderna y muy rápida, usada para integridad de ficheros y deduplicación.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

*blame* → [git blame](G.md#git-blame)

*blame.ignoreRevsFile* → [.git-blame-ignore-revs](G.md#git-blame-ignore-revs)

### Blameless

También: sin culpables

Enfoque de los postmortems que analiza el sistema que permitió el error en lugar de buscar a la persona que lo cometió. Si se busca culpable, la gente oculta información.

Aparece en: [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

*blameless postmortem* → [Postmortem](P.md#postmortem)

*blast radius* → [Radio de impacto](R.md#radio-de-impacto)

*blob* → [Objetos de Git](O.md#objetos-de-git)

*blob storage* → [S3](S.md#s3)

### Blocklist

También: lista de bloques

En Dropbox, la lista ordenada de hashes de bloques que forman una versión de un fichero.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Bloom filter

También: filtro de Bloom

Estructura probabilística que responde "seguro que no está" o "probablemente está" usando muy poca memoria. Sirve para evitar descargar o procesar dos veces lo mismo.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*bloque location* → [Location](L.md#location)

### Bloque moved

También: moved

Bloque de Terraform que indica que un recurso cambió de nombre o de sitio en el código, para que lo trate como el mismo y no lo destruya y recree.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Bloqueante

También: blocking, non-blocking, no bloqueante

En una revisión, comentario que debe resolverse antes de aprobar el PR. Los no bloqueantes son sugerencias opcionales.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md)

*bloqueo* → [Contención de locks](C.md#contención-de-locks)

### Bloqueo a nivel de fila

También: row-level locking, row lock, bloqueo de fila

Mecanismo de una base de datos que bloquea solo las filas que una transacción está modificando, para que otra no las cambie a la vez. Evita, por ejemplo, la doble reserva de una mesa.

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md)

### Bloqueo de cabeza de línea

También: HOL blocking, head-of-line blocking

Problema en el que un elemento retrasado bloquea a todos los que vienen detrás. En TCP, un paquete perdido detiene toda la conexión; HTTP/3 lo evita con flujos independientes.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · HTTP](../03-backend/02-http.md)

### Bloqueo de estado

También: state locking, bloqueo

Mecanismo que impide que dos ejecuciones de Terraform modifiquen el estado a la vez y lo corrompan.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*bloqueo de fila* → [SELECT ... FOR UPDATE](S.md#select--for-update)

*bloqueo distribuido* → [Lock distribuido](L.md#lock-distribuido)

*bloqueo en el push* → [Push protection](P.md#push-protection)

*bloqueo exclusivo* → [Lock](L.md#lock)

*bloqueo mutuo* → [Deadlock](D.md#deadlock)

### Bloqueo optimista

También: optimistic locking, control de concurrencia optimista

No bloquear al leer: guardas una versión y al escribir compruebas que no ha cambiado (`WHERE version = ?`). Si cambió, alguien se adelantó y devuelves 409. Va bien con conflictos raros.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Bloqueo pesimista

También: pessimistic locking

Bloquear la fila al leerla (`SELECT ... FOR UPDATE`) para que nadie la modifique hasta que termines. Va bien con mucha contención y transacciones cortas.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*bloqueos* → [Lock](L.md#lock)

*bloques* → [Chunking de ficheros](C.md#chunking-de-ficheros)

### Blue-green

También: blue/green, despliegue azul-verde

Estrategia con dos entornos idénticos: uno (blue) sirve tráfico mientras despliegas en el otro (green); luego cambias el router de golpe. Rollback instantáneo a cambio de duplicar infraestructura.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### BM25

También: búsqueda léxica

Algoritmo clásico de búsqueda léxica: puntúa documentos según las palabras que comparten con la consulta. En RAG se combina con embeddings (búsqueda híbrida).

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Boilerplate

También: código repetitivo

Código repetitivo y casi idéntico que hay que escribir una y otra vez (configuración, estructuras básicas) y que aporta poco valor. Es de lo primero que se delega a la IA.

Aparece en: [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

### BOLA

*Broken Object Level Authorization* · También: autorización a nivel de objeto, API1, IDOR

Fallo en el que el usuario está autenticado pero nadie comprueba que el objeto que pide sea suyo (`GET /invoices/1043`). Es el riesgo número uno del OWASP API Top 10. También se llama IDOR.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Bonus de firma

También: sign-on, sign-on bonus, signing bonus

Pago único al incorporarte, a menudo para compensar el bonus o el equity que pierdes al dejar tu empresa actual.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

### Bootcamp

También: bootcamps

Curso intensivo de programación de pocos meses orientado a conseguir un primer trabajo en el sector.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md)

### BOPLA

*Broken Object Property Level Authorization* · También: API3

Riesgo API3: la API devuelve o acepta campos que el usuario no debería ver o modificar, como el hash de la contraseña o un campo isAdmin.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*borde* → [Edge functions](E.md#edge-functions)

*border* → [Tipos compuestos](T.md#tipos-compuestos)

*boring technology* → [Tecnología aburrida](T.md#tecnología-aburrida)

### Borrado lógico

También: soft delete, deleted_at

Marcar un registro como borrado (por ejemplo con `deleted_at`) en vez de eliminarlo de verdad. Útil para deshacer, pero no cumple una petición de supresión del RGPD.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*borrow checker* → [Ownership](O.md#ownership)

*botón de apagado* → [Kill switch](K.md#kill-switch)

*bottleneck* → [Cuello de botella](C.md#cuello-de-botella)

### Bounded context

También: contexto delimitado, bounded contexts

Frontera explícita dentro de la cual un modelo y sus palabras significan siempre lo mismo. "Producto" en catálogo (fotos, descripción) y en almacén (peso, ubicación) son modelos distintos en contextos distintos. No equivale a un microservicio.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

*bounded loads* → [Consistent hashing with bounded loads](C.md#consistent-hashing-with-bounded-loads)

*bounded queue* → [Cola acotada](C.md#cola-acotada)

*BPF* → [eBPF](E.md#ebpf)

### Brag document

También: brag doc, documento de logros

Documento privado donde apuntas cada semana o mes lo que has hecho: proyectos, decisiones, incidentes resueltos, personas ayudadas y cifras de impacto. Alimenta tu CV, tus historias y tu promoción.

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*branch* → [Rama](R.md#rama)

### Branch by abstraction

Técnica para hacer un cambio grande sin ramas largas: introduces una abstracción, vas migrando detrás de ella en pasos pequeños integrados en `main` y al final retiras lo viejo.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*branch protection* → [Protección de ramas](P.md#protección-de-ramas)

### Branded types

También: tipos marcados, tipos nominales simulados

Truco de TypeScript que añade una marca ficticia a un tipo base (type UserId = string & { __brand: "UserId" }) para que el compilador no deje mezclar, por ejemplo, un UserId con un OrderId.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

### Breaking change

También: cambio que rompe, cambio incompatible, breaking changes, BREAKING CHANGE:

Cambio que rompe a quien ya usa tu API o librería: eliminar o renombrar un campo, cambiar un tipo o hacer obligatorio algo opcional. En Conventional Commits se marca con `!` tras el tipo o con un pie `BREAKING CHANGE:` y obliga a subir la versión mayor.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### Breakpoint

También: punto de ruptura, breakpoints

Marca en una línea de código donde el debugger detiene la ejecución para que inspecciones variables y la pila de llamadas.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### Breakpoint condicional

También: conditional breakpoint

Breakpoint que solo detiene la ejecución cuando se cumple una condición (por ejemplo, `order.id === "abc"`). Imprescindible dentro de bucles.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*breakpoint()* → [pdb](P.md#pdb)

### Broken Access Control

También: control de acceso roto, A01

Categoría A01 del OWASP Top 10:2025: un usuario accede a datos o acciones que no le corresponden, por ejemplo ver el pedido de otro cambiando el ID. Es la más frecuente y ahora incluye SSRF.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Broken Authentication

También: API2, autenticación rota

Riesgo API2 del OWASP API Top 10: mecanismos de autenticación mal implementados que permiten suplantar a otros usuarios.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Broker

También: broker de mensajes, message broker, Pact Broker

Servidor intermediario que recibe mensajes o eventos y los entrega a quien se suscribe (Kafka, RabbitMQ, NATS). Desacopla emisores de receptores.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*brute force* → [Fuerza bruta](F.md#fuerza-bruta)

*BSD* → [AGPL](A.md#agpl)

*BSL* → [Licencia BSL](L.md#licencia-bsl)

### BST

*Binary Search Tree* · También: árbol binario de búsqueda

Árbol en el que cada nodo tiene a su izquierda claves menores y a su derecha mayores. Buscar cuesta tanto como su altura: O(log n) si está balanceado, O(n) si degenera en una lista.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*BTreeMap* → [Mapa ordenado](M.md#mapa-ordenado)

### Bucket

También: buckets, cubo

Contenedor de objetos en un servicio de object storage, con su propio nombre, permisos y configuración.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Bucle de agente

También: agent loop, bucle agéntico

Ciclo en el que el modelo pide una herramienta, tu código la ejecuta y le devuelve el resultado, repetido hasta que el modelo da la respuesta final. Conviene limitar sus iteraciones.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Bucle de verificación

También: verification loop

Comprobaciones automáticas (lint, tipos, pruebas visuales y de accesibilidad) que un agente ejecuta y debe pasar antes de abrir un PR, para corregir sus propios errores.

Aparece en: [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*budgets.json* → [Lighthouse CI](L.md#lighthouse-ci)

### Buffering

También: búfer, buffer

Que el proxy reciba entera la petición o respuesta antes de pasarla. Protege a la aplicación de clientes lentos, que de otro modo mantendrían ocupado un proceso mucho rato.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### BUFFERS

También: EXPLAIN (ANALYZE, BUFFERS)

Opción de `EXPLAIN` en PostgreSQL que muestra cuántos bloques se leyeron de caché y cuántos de disco.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Bug Squash

También: Bug Bash, ronda de bug squash

Entrevista de debugging, conocida por Stripe, en la que tienes 45-60 minutos para encontrar y arreglar un fallo en un repositorio desconocido. Se valora el método y el razonamiento en voz alta más que terminar.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md)

### Bugfix spec

Tipo de spec de Kiro para corregir un bug: describe el comportamiento actual, el esperado y lo que no debe cambiar.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### Build

También: compilación, en build, build time, tiempo de compilación, builds

Paso que transforma el código fuente en lo que se despliega (por ejemplo, tokens JSON en CSS). Lo que se resuelve en build queda fijo; lo que se resuelve en runtime puede cambiar mientras la app corre.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*build multietapa* → [Multi-stage build](M.md#multi-stage-build)

*build once, deploy many* → [Promoción de artefactos](P.md#promoción-de-artefactos)

*build secrets* → [ARG y ENV](A.md#arg-y-env)

### Build vs buy

También: construir o comprar, build or buy

Decisión entre desarrollar algo internamente o usar un producto o servicio ya existente. En DDD se apoya en la clasificación de subdominios: construyes el core y compras lo genérico.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

*build.gradle* → [Fichero de dependencias](F.md#fichero-de-dependencias)

*build.gradle.kts* → [Manifiesto](M.md#manifiesto)

### Builder

También: patrón builder

Patrón que construye un objeto complejo paso a paso con llamadas encadenadas y un build() final. Evita constructores con muchos parámetros opcionales.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*Builders' Library* → [AWS Builders' Library](A.md#aws-builders-library)

### Bulkhead

También: mamparo, bulkheads, compartimento estanco

Patrón que aísla recursos (pools de hilos, conexiones, instancias) por dependencia o por cliente, como los compartimentos estancos de un barco: si uno se satura, los demás siguen funcionando.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · System design](../06-system-design/README.md)

### BullMQ

Librería de colas para Node.js basada en Redis, con reintentos, backoff, prioridades y tareas programadas.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Bun

También: Deno

Bun y Deno son entornos de ejecución de JavaScript/TypeScript alternativos a Node.js.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### Bundle

También: bundle size, tamaño del bundle, paquete JS, bundle de JavaScript, bundles

Fichero o conjunto de ficheros JavaScript y CSS empaquetados que el navegador descarga para ejecutar una aplicación web. Cuanto más pesa, más tarda en cargar.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*bundle splitting* → [Code splitting](C.md#code-splitting)

### Bundler

También: empaquetador, webpack, Rolldown

Herramienta que reúne los módulos de una aplicación en archivos optimizados para el navegador: Vite, Turbopack, webpack o Rolldown (escrito en Rust y compatible con Rollup).

Aparece en: [03 · Caché](../03-backend/09-cache.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*bundlesize* → [size-limit](S.md#size-limit)

### Burn rate

También: tasa de consumo, ritmo de consumo

Velocidad a la que se gasta el error budget respecto a lo que permite el SLO. Las alertas de burn rate con varias ventanas (1 h y 6 h, por ejemplo) avisan si se va a agotar antes de tiempo.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### Burp Suite

Herramienta comercial muy usada por auditores para interceptar, modificar y atacar el tráfico de aplicaciones web.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*buscar referencias* → [Find references](F.md#find-references)

### Búsqueda binaria

También: binary search

Algoritmo que busca en datos ordenados comparando con el elemento central y descartando la mitad en cada paso: O(log n). También sirve para encontrar el primer valor que cumple una condición.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### Búsqueda de texto completo

También: full-text search, texto completo

Búsqueda por palabras dentro de textos largos, con tolerancia a variantes y ordenación por relevancia, en vez de una comparación exacta de campos.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*búsqueda en disco* → [Seek](S.md#seek)

*búsqueda en profundidad* → [DFS](D.md#dfs)

### Búsqueda estructural

También: structural search

Buscar código comparando contra su árbol sintáctico en vez de contra el texto, de modo que encuentra el mismo patrón aunque cambien espacios, saltos de línea o nombres.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Búsqueda híbrida

También: hybrid search

Combinación de búsqueda vectorial (por significado) y por palabras clave, fusionando ambos resultados. Suele dar mejores resultados que cualquiera de las dos sola.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

### Búsqueda vectorial

También: vector search, búsqueda semántica, búsqueda por similitud

Búsqueda que encuentra los elementos cuyos embeddings (vectores numéricos) están más cerca del de la consulta, es decir, los más parecidos en significado.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [06 · System design](../06-system-design/README.md)

### Bytecode

Código intermedio, más simple que el código fuente, que ejecuta una máquina virtual o intérprete (como el de Python o la JVM) en lugar de la CPU directamente.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
