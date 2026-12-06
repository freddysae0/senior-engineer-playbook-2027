# Diccionario · D

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*\d* → [Clase de caracteres](C.md#clase-de-caracteres)

### D2

Lenguaje moderno de diagramas como código (.d2).

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md)

*Dado/Cuando/Entonces* → [Given/When/Then](G.md#givenwhenthen)

### DAG

*Directed Acyclic Graph* · También: DAGs

Grafo de tareas con dependencias en una sola dirección y sin ciclos. Los orquestadores de datos lo usan para saber qué ejecutar y en qué orden.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Dagster

Orquestador de pipelines de datos centrado en los activos de datos que producen.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Daily Scrum

También: daily, dailies

Reunión diaria corta del equipo en Scrum para revisar el avance hacia el objetivo del sprint y ajustar el plan. No es un informe de estado al jefe.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### Daltonismo

También: color blindness, temas para daltonismo

Dificultad para distinguir ciertos colores, sobre todo rojo y verde. Por eso el color no debe ser el único medio de transmitir información, y algunos sistemas ofrecen temas adaptados.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### dangerouslySetInnerHTML

También: v-html, {@html}, innerHTML

Formas de insertar HTML crudo en la página: `dangerouslySetInnerHTML` en React, `v-html` en Vue, `{@html}` en Svelte e `innerHTML` en el DOM. Son vías de XSS si el contenido no se sanea antes.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### DAO

*Data Access Object*

Objeto que encapsula las operaciones de acceso a una tabla o fuente de datos. A diferencia del repositorio de DDD, se orienta a tablas y no a agregados del negocio.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Dapr

También: Dapr actors

Runtime open source de Microsoft que ofrece bloques para microservicios (estado, pub/sub, actores) independientes del lenguaje.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*dar forma* → [Shaping](S.md#shaping)

### Dark launch

También: dark launching, lanzamiento oscuro

Desplegar código nuevo y ejecutarlo con tráfico real sin que el usuario vea el resultado (por ejemplo, llamando al servicio nuevo en paralelo y descartando su respuesta) para medir rendimiento y errores.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*dark mode* → [Modo oscuro](M.md#modo-oscuro)

### Dashboard

También: dashboards, panel

Panel con gráficas de métricas. Uno útil responde una pregunta concreta (¿está sano el checkout?) y va de los síntomas que ve el usuario hacia las causas.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

*dashboards* → [Observabilidad](O.md#observabilidad)

### DAST

*Dynamic Application Security Testing*

Análisis de seguridad que ataca la aplicación en ejecución desde fuera, como haría un atacante (ZAP, Burp Suite). Encuentra fallos de configuración, cabeceras o autenticación.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Data and Model Poisoning

También: envenenamiento de datos, LLM05

Riesgo de que alguien manipule los datos de entrenamiento, ajuste o recuperación de un modelo para meterle sesgos, puertas traseras o comportamientos maliciosos.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

*data center* → [Centro de datos](C.md#centro-de-datos)

*data class* → [Record (Java)](R.md#record-java)

### Data Clumps

También: grupos de datos

Code smell: los mismos 3 o 4 datos viajan siempre juntos (`street, city, zip`) sin ser un tipo propio.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*data model* → [Modelo de datos](M.md#modelo-de-datos)

*data modeling* → [Modelado de datos](M.md#modelado-de-datos)

*data race* → [Condición de carrera](C.md#condición-de-carrera)

### Data-Driven Development

También: data-driven, desarrollo guiado por datos

Término con dos usos: en producto, decidir con datos y experimentos en vez de opiniones; en código (data-driven programming), describir el comportamiento con tablas o reglas en vez de cadenas de `if`.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### data-theme

También: [data-theme]

Atributo HTML (habitualmente en `<html>`) que indica el tema activo. El CSS redefine las variables semánticas con selectores como `[data-theme="dark"]`.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*database* → [Base de datos](B.md#base-de-datos)

### Database per service

También: base de datos por servicio

Patrón en el que cada servicio es dueño de sus datos y los demás acceden solo por su API o eventos.

Aparece en: [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

*datacenter* → [Centro de datos](C.md#centro-de-datos)

*@dataclass* → [Record (Java)](R.md#record-java)

### @dataclass(frozen=True)

También: dataclass frozen

Decorador de Python que genera una clase de datos inmutable: intentar cambiar un campo lanza error. Se usa para value objects.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*Datadog* → [Backend de observabilidad](B.md#backend-de-observabilidad)

### DataLoader

Utilidad que agrupa en una sola consulta las cargas que hacen muchos resolvers de GraphQL en la misma petición. Es la solución estándar al N+1 en GraphQL.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Dataset

También: datasets, conjunto de datos

Colección de datos organizada; en evals, la lista de casos de prueba con sus respuestas esperadas.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### date-fns-tz

Librería de JavaScript para trabajar con fechas en distintas zonas horarias, complemento de date-fns.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### Datos de laboratorio y de campo

También: lab data, field data

Los de laboratorio se miden en una máquina controlada (Lighthouse); los de campo, con usuarios reales (CrUX, RUM). Una página puede sacar 100 en laboratorio y tener mal INP en móviles reales.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*datos en reposo* → [Cifrado en reposo](C.md#cifrado-en-reposo)

*datos en streaming* → [Streaming](S.md#streaming)

*datos globales* → [Mutable Data](M.md#mutable-data)

*datos mutables* → [Mutable Data](M.md#mutable-data)

*datos personales* → [PII](P.md#pii)

*datos relacionales* → [Base de datos relacional](B.md#base-de-datos-relacional)

*datos semilla* → [Seed](S.md#seed)

*daylight saving time* → [Horario de verano](H.md#horario-de-verano)

*DbContext* → [Entity Framework](E.md#entity-framework)

### dbt

*data build tool*

Herramienta para transformar datos dentro del almacén con SQL versionado, tests y dependencias.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### DDD

*Domain-Driven Design* · También: diseño guiado por el dominio

Enfoque de diseño de software, formalizado por Eric Evans en 2003, en el que el código refleja un modelo del negocio construido con sus expertos, con vocabulario compartido y fronteras explícitas. Compensa en dominios con reglas complejas; en un CRUD sobra.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### DDD estratégico

También: strategic DDD

La mitad de DDD que decide cómo partir el problema: subdominios, lenguaje ubicuo, bounded contexts y cómo se relacionan. Es la parte que más valor da y suele merecer la pena incluso en proyectos donde no aplicas nada más de DDD.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### DDD táctico

También: tactical DDD

La mitad de DDD que dice cómo modelar dentro de un contexto: entidades, value objects, agregados, eventos de dominio, repositorios y servicios. Añade capas y abstracciones, así que conviene reservarlo para el subdominio core.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### DDIA

*Designing Data-Intensive Applications*

Libro de Martin Kleppmann (2.ª ed. con Chris Riccomini, 2026), la referencia para entender replicación, particionado, transacciones y consistencia. Se cita tanto que su sigla es jerga.

Aparece en: [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md), [06 · System design](../06-system-design/README.md)

### DDoS

*Distributed Denial of Service* · También: denegación de servicio distribuida

Ataque en el que muchísimas máquinas inundan un servicio de tráfico para dejarlo sin capacidad.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*dead code elimination* → [Eliminación de código muerto](E.md#eliminación-de-código-muerto)

### Dead-letter queue

También: DLQ, cola de mensajes muertos

Cola donde se apartan los mensajes que fallan repetidamente, para que no bloqueen el procesamiento y puedan revisarse después.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Deadlock

También: interbloqueo, bloqueo mutuo, deadlocks

Situación en la que dos o más hilos o transacciones se quedan esperando para siempre porque cada uno tiene un recurso que necesita el otro: A tiene X y espera Y; B tiene Y y espera X.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Debezium

Herramienta open source de CDC que lee el log de bases de datos como Postgres o MySQL y publica cada cambio como evento, normalmente en Kafka.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Debugger

También: depurador, depurar, debugging

Herramienta que te deja pausar un programa en ejecución, ver el valor de cada variable y la pila de llamadas, y avanzar paso a paso.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Debugging por coincidencia

También: programming by coincidence

Cambiar cosas hasta que el síntoma desaparece sin entender por qué. Deja el bug real vivo y a menudo introduce otros.

Aparece en: [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

*decidir el nivel* → [Leveling](L.md#leveling)

### Decimal

También: BigDecimal, NUMERIC, tipo decimal

Tipos que guardan números decimales con precisión exacta (Decimal en Python, BigDecimal en Java, NUMERIC en SQL). Son la opción correcta para dinero, junto con los enteros en céntimos.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*decision matrix* → [Matriz de decisión](M.md#matriz-de-decisión)

### Decisiones reversibles e irreversibles

También: puertas de un sentido, puertas de dos sentidos, one-way door, two-way door

Distinción popularizada por Jeff Bezos: las decisiones fáciles de deshacer se toman rápido; las difíciles de revertir, despacio y con más análisis.

Aparece en: [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

### Declaración de accesibilidad

También: accessibility statement

Página pública donde una organización indica qué nivel de accesibilidad cumple su producto, qué falla y cómo reclamar. La exigen leyes como el EAA.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### Declaration merging

También: fusión de declaraciones

Característica de TypeScript por la que dos `interface` con el mismo nombre se combinan en una sola. Permite ampliar tipos de librerías.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Declarativo

También: imperativo, declarativo vs. imperativo

Estilo declarativo: describes el estado final que quieres y la herramienta calcula los pasos (Terraform, Kubernetes). Estilo imperativo: escribes tú los pasos uno a uno.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*declarativo vs imperativo* → [Escenario declarativo](E.md#escenario-declarativo)

### Decorador

También: decoradores, decorator, anotación, anotaciones, patrón decorator

Patrón que envuelve un objeto con otro de la misma interfaz que añade comportamiento (caché, logging, reintentos) antes o después de delegar. Se pueden apilar.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### Deduplicación

También: dedup, deduplicar

Detectar y eliminar copias repetidas de mensajes, URLs, peticiones o bloques de datos para no procesarlos ni guardarlos dos veces.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### Deep dive

También: deep dives, inmersión

Parte de la entrevista en la que profundizas en un componente o cuello de botella concreto, comparas alternativas con números y eliges una explicando qué pierdes.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

*deep module* → [Módulo profundo](M.md#módulo-profundo)

*def f(xs=[])* → [Argumento por defecto mutable](A.md#argumento-por-defecto-mutable)

*defaultdict* → [itertools.groupby](I.md#itertoolsgroupby)

### defaultVariants

También: compoundVariants

Opciones de cva. `defaultVariants` fija las variantes que se aplican si no se indica ninguna; `compoundVariants` define estilos para combinaciones concretas, como `ghost` + `danger`.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Defensa en profundidad

También: defense in depth

Poner varias capas de seguridad independientes, asumiendo que alguna fallará. Una CSP limita el daño de un XSS que se haya colado.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*defensive programming* → [Código defensivo](C.md#código-defensivo)

### defer

También: defer f.Close(), async, `<script defer>`

Atributos de `<script>`. `defer` descarga el script en paralelo y lo ejecuta cuando el HTML terminó de parsearse, en orden; `async` lo ejecuta en cuanto llega. Sin ninguno, el script bloquea el parseo. Los `type="module"` van diferidos por defecto.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*definiciones de pasos* → [Step definitions](S.md#step-definitions)

### Definition of Done

También: DoD, definición de terminado

Lista compartida de condiciones que debe cumplir cualquier trabajo para estar terminado: revisado, tests en verde, desplegado, documentado... Lo ideal es que se compruebe automáticamente.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Degradación controlada

También: graceful degradation, degradación elegante

Diseñar el sistema para que, cuando falla una pieza, siga ofreciendo una versión reducida del servicio en lugar de caerse entero. Ejemplo: mostrar recomendaciones genéricas si falla el motor personalizado.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

*degradación del contexto* → [Context rot](C.md#context-rot)

### Degradación elegante

También: degradar, graceful degradation

Seguir funcionando con menos prestaciones cuando algo falla, en vez de caerse. Ejemplo: mostrar 'calculando envío' si el proveedor no responde, o ir a la base de datos si Redis cae.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*déjalo fallar* → [Let it crash](L.md#let-it-crash)

*delay* → [Cola con retraso](C.md#cola-con-retraso)

*delay queue* → [Cola con retraso](C.md#cola-con-retraso)

*DELETE* → [Método HTTP](M.md#método-http)

*deleted_at* → [Borrado lógico](B.md#borrado-lógico)

*deliberate practice* → [Práctica deliberada](P.md#práctica-deliberada)

### Delta

También: deltas

Descripción solo de lo que cambia respecto a una versión anterior. En SDD, especificar deltas sobre una spec viva funciona mejor que regenerar todo.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### Delve

También: dlv

Debugger de referencia para Go (comando `dlv`).

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Denegación de servicio

*Denial of Service* · También: DoS, DDoS

Ataque o fallo que deja un servicio sin poder atender a sus usuarios, por ejemplo agotando CPU o memoria con una entrada maliciosa (una recursión muy profunda, una regex catastrófica).

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Denegar por defecto

También: deny by default

Principio de seguridad: si no hay una regla que permita explícitamente una acción, se rechaza.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*Denial of service* → [STRIDE](S.md#stride)

*Deno* → [Bun](B.md#bun)

### Densidad

También: density, compact, comfortable

Eje de theming que ajusta espaciados y tamaños (modos `compact` o `comfortable`) para mostrar más o menos información en pantalla sin cambiar componentes.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*dentry* → [Inodo](I.md#inodo)

*denylist* → [Lista permitida](L.md#lista-permitida)

### Dependabot

También: Renovate

Herramientas que vigilan tus dependencias y abren PRs automáticos para actualizarlas o corregir vulnerabilidades: Dependabot (GitHub) y Renovate (open source).

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Dependencia

También: dependencias, dependency

Librería, servicio o sistema externo del que depende tu código. Añadir una dependencia sin justificarla es una señal de código generado sin revisar.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Los primeros 90 días en una empresa grande](../10-carrera-y-entrevistas/07-primeros-90-dias.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

### Dependencia circular

También: dependencias circulares, ciclo de dependencias

Cuando el módulo A importa a B y B (directa o indirectamente) importa a A. Complica cambios, tests y el orden de carga.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

*dependencia del proveedor* → [Vendor lock-in](V.md#vendor-lock-in)

### Dependencia inventada

También: paquete alucinado, dependencias inventadas, paquetes inexistentes

Paquete que un modelo de IA sugiere instalar pero que no existe (o no existía hasta que un atacante lo registró).

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### Dependencia transitiva

También: transitive dependency, dependencias transitivas

Dependencia de tus dependencias: no la instalaste tú directamente pero llega con otra. Suelen ser la mayoría del código que ejecutas.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Dependencias cíclicas

También: ciclos de dependencias, dependencias circulares, ciclos

Cuando A depende de B y B (directa o indirectamente) de A. Impide cambiar o separar cualquiera de los dos por separado.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

*dependencias inyectables* → [Inyección de dependencias](I.md#inyección-de-dependencias)

### Dependency confusion

También: confusión de dependencias

Ataque en el que se publica en el registro público un paquete con el mismo nombre que uno interno de una empresa, para que el gestor de paquetes instale el del atacante.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*dependency graph* → [Grafo de dependencias](G.md#grafo-de-dependencias)

*dependency rule* → [Regla de dependencia](R.md#regla-de-dependencia)

*dependency scanner* → [Escáner de dependencias](E.md#escáner-de-dependencias)

*dependency scanning* → [Escaneo de dependencias](E.md#escaneo-de-dependencias)

*Dependency-Check* → [OWASP Dependency-Check](O.md#owasp-dependency-check)

### dependency-cruiser

También: madge

Herramientas para JS/TS que dibujan el grafo de imports; dependency-cruiser además valida reglas de arquitectura en CI ("el dominio no importa de infraestructura").

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md)

*dependent types* → [Tipos dependientes](T.md#tipos-dependientes)

*Depends* → [FastAPI](F.md#fastapi)

*deploy annotation* → [Anotación de despliegue](A.md#anotación-de-despliegue)

### Deployment

También: Deployments

Recurso de Kubernetes que mantiene un número de réplicas de un Pod y gestiona los rolling updates y rollbacks cuando cambias la imagen o la configuración.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*deployment coupling* → [Acoplamiento de despliegue](A.md#acoplamiento-de-despliegue)

### Deployment rework rate

También: rework rate, tasa de retrabajo

Métrica DORA añadida recientemente: proporción de despliegues no planificados que se hacen para arreglar un problema causado por un despliegue anterior.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

### Deprecación

También: obsolescencia, periodo de obsolescencia, deprecation

Marcar una función o API como obsoleta y avisar de que se retirará, dando tiempo a los usuarios para migrar.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Deprecado

También: deprecated, obsoleto, APIs deprecadas

Dicho de un código, módulo o API que sigue funcionando pero ya no se recomienda y se eliminará en el futuro.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### $deprecated

Clave DTCG que marca un token como obsoleto. Se usa al renombrar: el nombre viejo queda como alias con `$deprecated` y se elimina en el siguiente major.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

### Deprecation y Sunset

También: Deprecation, Sunset

Cabeceras HTTP que avisan de que una versión o endpoint está obsoleto (`Deprecation`) y de la fecha en que dejará de funcionar (`Sunset`).

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### deps.dev

Servicio de Google con información de paquetes de varios ecosistemas: versiones, dependencias y avisos de seguridad.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### Depurar

También: debugging, depuración, debug

Buscar y entender la causa de un fallo para corregirlo, con herramientas como el debugger, los logs o los tests.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Deque

*double-ended queue* · También: cola doble

Cola en la que puedes añadir y sacar por ambos extremos en O(1). Es lo que hay que usar como cola en Python (collections.deque) en lugar de list.pop(0), que es O(n).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*derecha a izquierda* → [RTL](R.md#rtl)

*derecho al olvido* → [RGPD](R.md#rgpd)

### Deriva

También: drift, divergencia

Diferencia entre lo que dice el código de infraestructura y lo que existe de verdad, causada por cambios manuales hechos fuera de la herramienta. El siguiente apply suele revertirlos.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*$derived* → [Svelte](S.md#svelte)

*derived state* → [Estado derivado](E.md#estado-derivado)

*desarrollo basado en trunk* → [Trunk-based development](T.md#trunk-based-development)

*desarrollo dirigido por modelos* → [Model-Driven Development](M.md#model-driven-development)

*desarrollo guiado por especificaciones* → [Spec-Driven Development](S.md#spec-driven-development)

*desarrollo guiado por evals* → [Eval-Driven Development](E.md#eval-driven-development)

*desarrollo guiado por observabilidad* → [Observability-Driven Development](O.md#observability-driven-development)

*desarrollo guiado por resultados* → [Outcome-Driven Development](O.md#outcome-driven-development)

*desarrollo guiado por tests* → [TDD](T.md#tdd)

*desarrollo guiado por tipos* → [Type-Driven Development](T.md#type-driven-development)

### Desbordamiento de enteros

También: integer overflow, overflow

Ocurre cuando un cálculo produce un número mayor que el máximo que cabe en un entero de tamaño fijo y el valor da la vuelta o se corrompe. Ejemplo clásico: (lo + hi) / 2 en búsqueda binaria.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*desbordamiento de pila* → [Stack overflow](S.md#stack-overflow)

*descarte de carga* → [Load shedding](L.md#load-shedding)

*descifrar* → [Cifrado](C.md#cifrado)

### Descripción de PR

También: descripción del pull request, PR description, descripción de cambios

Texto que acompaña a un pull request: qué cambia, por qué, cómo se ha probado y dónde debe mirar con atención el revisor. Evita que el revisor tenga que adivinar tu razonamiento.

Aparece en: [10 · Los primeros 90 días en una empresa grande](../10-carrera-y-entrevistas/07-primeros-90-dias.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*$description* → [$value](V.md#value)

### Descriptor de fichero

También: file descriptor, fd, descriptores, descriptores de fichero

Número que el kernel da a un proceso para referirse a un fichero, socket o tubería abiertos. Hay un límite por proceso; no cerrarlos acaba en el error "too many open files".

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*descubrimiento* → [Service discovery](S.md#service-discovery)

*descubrimiento de servicios* → [Service discovery](S.md#service-discovery)

*deserialización* → [Serialización](S.md#serialización)

### Deserialización insegura

También: deserialización, insecure deserialization

Convertir datos recibidos (bytes, JSON, objetos serializados) en objetos del programa sin validarlos. Con ciertos formatos permite al atacante ejecutar código.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*deserializar* → [Serialización](S.md#serialización)

### Desfase horario

También: offset, UTC offset

Diferencia de una hora local con UTC, como +01:00. No basta para guardar una zona porque cambia a lo largo del año y cuando cambian las leyes.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

*deshacer* → [Rollback](R.md#rollback)

### Design doc

También: documento de diseño, design docs

Documento que propone una solución antes de construirla: contexto, objetivos y no-objetivos, diseño, alternativas con trade-offs, riesgos y plan de despliegue. Merece la pena cuando hay varias opciones, varios equipos o un error caro.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

*design pattern* → [Patrón de diseño](P.md#patrón-de-diseño)

### Design system

También: design systems, sistema de diseño

Conjunto de decisiones compartidas sobre cómo se construyen las interfaces de una organización: principios, tokens, componentes, patrones, guías de contenido, accesibilidad y documentación, con dueños, proceso de cambio y versiones. Una librería de componentes es solo una de sus piezas.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

### Design token

También: token, tokens, token de diseño

Decisión de diseño con nombre (un color, un espaciado, una tipografía) guardada en un formato neutral, normalmente JSON, para que cualquier plataforma la consuma. El nombre expresa la intención (`color.text.danger`) y el valor es el detalle (`#b91c1c`).

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

*design tokens* → [Tokens de diseño](T.md#tokens-de-diseño)

*design-first* → [Requirements-first](R.md#requirements-first)

*desinformación* → [Misinformation](M.md#misinformation)

*deskilling* → [Atrofia de habilidades](A.md#atrofia-de-habilidades)

### Desnormalización

También: vista desnormalizada, desnormalizado

Guardar datos duplicados o precombinados para leer más rápido, a costa de mantener varias copias sincronizadas.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*desnormalizar* → [Normalización](N.md#normalización)

### Desperdicio

También: waste, muda

En Lean, todo lo que consume esfuerzo sin aportar valor: trabajo a medias, funcionalidades que nadie usa, esperas, traspasos, cambios de contexto y defectos.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Desplegable

También: unidad desplegable, desplegables

Pieza de software que se pone en producción como unidad independiente (una app, un servicio, una función).

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Desplegar vs lanzar

También: deploy vs release

Desplegar es poner el código en producción; lanzar es activarlo para los usuarios. Los feature flags permiten hacerlo por separado.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### Despliegue

También: deploy, desplegar, deployment, plan de despliegue

Poner una versión nueva del software en un entorno, normalmente producción. No es lo mismo que lanzar: con feature flags el código puede estar desplegado pero oculto.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

*despliegue azul-verde* → [Blue-green](B.md#blue-green)

*despliegue canario* → [Canary](C.md#canary)

### Despliegue continuo

También: continuous deployment

Práctica en la que cada cambio que pasa el pipeline se despliega a producción automáticamente, sin intervención humana. Exige tests fiables, despliegues progresivos, feature flags y rollback automático.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*despliegue gradual* → [Rollout](R.md#rollout)

### Despliegue progresivo

También: progressive delivery, lanzamiento progresivo, canary

Lanzar un cambio primero a un porcentaje pequeño de usuarios (1 %, 10 %...) y ampliarlo solo si las métricas van bien.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### Detach

También: desvincular, desvinculación

En Figma, separar una instancia de su componente maestro para editarla libremente. Muchas desvinculaciones de un componente indican que está mal diseñado o le falta una variante.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md)

*detección de anomalías* → [Outlier detection](O.md#outlier-detection)

*detección de ciclos* → [Ciclo](C.md#ciclo)

*detección de valores atípicos* → [Outlier detection](O.md#outlier-detection)

*determinismo* → [Test determinista](T.md#test-determinista)

### Determinista

También: no determinista, non-determinism, determinismo, no determinismo

Un sistema es no determinista si la misma entrada puede dar salidas distintas, como un LLM. Las reglas que deben cumplirse siempre van en código, hooks o CI, que son deterministas.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

*Detroit school* → [Escuela mockista](E.md#escuela-mockista)

### Deuda técnica

También: technical debt, deuda, tech debt

El coste futuro de tomar atajos hoy: código rápido pero frágil que luego hay que arreglar. Como una deuda, si no se paga, los intereses (bugs, lentitud para cambiar) crecen.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*Dev Mode* → [Figma Dev Mode](F.md#figma-dev-mode)

### develop

También: release, hotfix

Ramas de GitFlow: `develop` acumula el trabajo en curso; las `release/x.y` preparan una versión; las `hotfix/...` corrigen urgencias en producción.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### Developers (Scrum)

También: Developers

En Scrum, las personas que construyen el incremento en cada sprint, sea cual sea su especialidad.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Devin Desktop

También: Windsurf, Devin

IDE de Cognition (antes llamado Windsurf) con un panel para gestionar agentes de IA locales y en la nube. Devin es también el nombre del agente autónomo de esa empresa.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### DevOps

Movimiento cultural y técnico que une desarrollo y operaciones: el equipo que construye un servicio también lo despliega y lo opera, con mucha automatización. No es un puesto ni una herramienta.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### DevTools

También: panel Performance

Herramientas de desarrollo integradas en el navegador. Su panel Performance graba la ejecución y muestra tareas largas, layout y pintado.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### DFS

*Depth-First Search* · También: du, df -h, búsqueda en profundidad

Forma de recorrer un grafo o árbol yendo lo más hondo posible por una rama antes de volver atrás y probar otra. Se implementa con recursión o con una pila.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*DI* → [Inyección de dependencias](I.md#inyección-de-dependencias)

*DI container* → [Contenedor de DI](C.md#contenedor-de-di)

### Diagrama de contexto

También: contexto (C4)

Primer nivel del modelo C4: muestra el sistema como una caja, sus usuarios y los sistemas externos con los que habla.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Diagrama de flujo de datos

También: DFD, data flow diagram

Diagrama que muestra cómo se mueven los datos entre usuarios, procesos y almacenes de un sistema. Es la base habitual del threat modeling.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Diagrama de secuencia

También: sequence diagram

Dibujo que muestra, en orden temporal, qué componente llama a cuál para completar una operación.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### Diagramas como código

También: diagrams as code, arquitectura como código

Describir diagramas en texto dentro del repo y generarlos automáticamente, para revisarlos en PR y mantenerlos junto al código.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### `<dialog>`

También: dialog, modal

Elemento HTML nativo para diálogos y modales. Con `showModal()` gestiona el foco, el cierre con Escape y deja inerte el fondo.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### Días ideales

También: ideal days

Estimación en días de trabajo sin interrupciones. Los story points nacieron como apaño para hablar de ellos sin que se confundieran con días de calendario.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*diccionario* → [Hash map](H.md#hash-map)

*dict* → [Hash map](H.md#hash-map)

### Diff

También: diffs, diferencias, git diff

Lista de diferencias entre dos versiones del código: qué líneas se añadieron, quitaron o cambiaron. Revisar el diff completo de un agente es la forma de saber qué ha hecho realmente.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Diffie-Hellman

También: intercambio de claves, DH

Método para que dos partes acuerden una clave secreta compartida a través de un canal público, sin que nadie que escuche pueda deducirla.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

### dig

Comando para hacer consultas DNS y ver qué responde un servidor para un nombre.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Digest

También: fijar por digest, latest, sha256, @sha256

Hash único del contenido de una imagen. Fijar por digest garantiza la misma imagen siempre; la etiqueta `latest` puede cambiar en cualquier momento.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### Dijkstra

También: algoritmo de Dijkstra

Algoritmo que calcula el camino más corto desde un nodo a todos los demás en un grafo con pesos no negativos. Es como un BFS que usa un heap para expandir siempre el nodo más cercano.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### dimension

También: tipo dimension

Tipo de token DTCG para medidas, escrito como objeto con número y unidad: `{ "value": 16, "unit": "px" }`. Un `dimension` sin `unit` es inválido.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

### Dinero en float

También: float, coma flotante

Error de guardar cantidades de dinero en números de coma flotante, que no representan exactamente valores como 0,1. Se usan céntimos enteros o tipos decimales.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### DIP

*Dependency Inversion Principle* · También: inversión de dependencias, principio de inversión de dependencias

Principio (la D de SOLID): las reglas de negocio no dependen de detalles como la base de datos; ambos dependen de una abstracción que define el lado de negocio. Es la base de hexagonal y clean.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*dirección IP* → [IP](I.md#ip)

### Direccionamiento abierto

También: open addressing

Forma de resolver colisiones en un hash map: si el cubo está ocupado, se busca otro libre en el propio array siguiendo una regla (por ejemplo, el siguiente).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*Directiva (UE) 2019/882* → [European Accessibility Act](E.md#european-accessibility-act)

*directorio de propietarios* → [Service discovery](S.md#service-discovery)

*dirty read* → [Lectura sucia](L.md#lectura-sucia)

*disco de estado sólido* → [SSD](S.md#ssd)

*discriminated union* → [Unión discriminada](U.md#unión-discriminada)

### Diseño de alto nivel

También: high-level design, HLD

Diagrama con los componentes principales (cliente, balanceador, servicios, bases de datos, cachés, colas) y el recorrido de cada petición. Debe cumplir los requisitos funcionales de la forma más simple posible.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · System design](../06-system-design/README.md)

*diseño inseguro* → [Insecure Design](I.md#insecure-design)

*diseño responsive* → [Responsive](R.md#responsive)

### Diseño simple

También: simple design

Práctica de XP de construir lo más sencillo que cumple los requisitos actuales, sin añadir cosas "por si acaso".

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*dispara y olvida* → [Fire and forget](F.md#fire-and-forget)

*disparador* → [Trigger](T.md#trigger)

### Display P3

También: P3

Espacio de color con una gama más amplia que sRGB, usado por pantallas modernas (Apple entre ellas). Permite colores más saturados.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

### Disponibilidad

También: availability, alta disponibilidad, uptime

Proporción del tiempo en que el sistema responde correctamente. Se expresa en porcentaje o en "nueves" (99,9 % = unos 43 minutos de caída al mes).

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md)

### Distancia de edición

También: distancia de Levenshtein, edit distance

Número mínimo de inserciones, borrados o sustituciones de caracteres para convertir un texto en otro. Se usa en correctores ortográficos y búsqueda difusa.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*distributed counter* → [Contador distribuido](C.md#contador-distribuido)

*distributed lock* → [Lock distribuido](L.md#lock-distribuido)

*distributed log* → [Log distribuido](L.md#log-distribuido)

*distributed monolith* → [Monolito distribuido](M.md#monolito-distribuido)

*distributed tracing* → [Traza](T.md#traza)

*distributed transaction* → [Transacción distribuida](T.md#transacción-distribuida)

### Distroless

Imágenes base de Google que solo contienen la aplicación y sus dependencias de ejecución, sin shell ni gestor de paquetes. Muy pequeñas y difíciles de explotar.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*disyuntor* → [Circuit breaker](C.md#circuit-breaker)

### Divergent Change

También: cambio divergente

Code smell: un mismo archivo cambia por muchos motivos distintos, señal de que mezcla responsabilidades.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*dividir la clave* → [Key splitting](K.md#key-splitting)

*división de código* → [Code splitting](C.md#code-splitting)

### Django

También: Django ORM, transaction.atomic

Framework de Python 'baterías incluidas': ORM, migraciones, panel de administración, autenticación y plantillas. Desde la versión 6.0 incluye tareas en segundo plano.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Django REST Framework

También: DRF, Django Ninja

Librerías para construir APIs sobre Django; DRF es la estándar, Django Ninja una alternativa al estilo FastAPI.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### DKIM

*DomainKeys Identified Mail*

Método que firma los correos salientes con una clave cuya parte pública se publica en el DNS. El receptor comprueba la firma para saber que el correo no se falsificó ni modificó.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### DLQ

*Dead Letter Queue* · También: cola de mensajes muertos

Cola a la que van los mensajes que agotan sus reintentos, para revisarlos a mano. Necesita una alerta: si nadie la mira, es un cementerio.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### DNS

*Domain Name System* · También: registro DNS

Sistema que traduce un nombre como `api.ejemplo.com` a una dirección IP. Las respuestas se guardan en caché el tiempo que marca su TTL, por eso un cambio de DNS no es instantáneo.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*DNS autoritativo* → [Servidor autoritativo](S.md#servidor-autoritativo)

### Doble aserción

También: as unknown as

Forzar un tipo incompatible con `valor as unknown as T`. Casi siempre esconde un error de diseño.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Doble de prueba

También: test double, stub, dobles de prueba

Cualquier objeto que sustituye a una dependencia real en un test: mocks, stubs (devuelven respuestas fijas), fakes...

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### Doble de test

También: test double, dobles de test, test doubles

Cualquier objeto que sustituye a una dependencia real durante un test (una base de datos, una API de pagos). Los tipos habituales son dummy, stub, fake, spy y mock.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Doble escritura

También: dual write

Escribir en dos sistemas (base de datos y cola) sin una transacción común. Si falla uno de los dos pasos, quedan desincronizados.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

*doble factor* → [MFA](M.md#mfa)

*Docker* → [Contenedor](C.md#contenedor)

### Docker Compose

También: compose.yaml, docker-compose.yml

Herramienta para definir y arrancar varios contenedores relacionados (app, base de datos, caché) con un solo fichero YAML. Se usa sobre todo en desarrollo local.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### docker-compose

También: docker-compose.yml, Docker Compose

Herramienta y archivo YAML que describen y arrancan juntos varios contenedores (la app, Postgres, Redis...). Leerlo te dice qué servicios necesita el sistema.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

### Dockerfile

También: Docker

Fichero de texto con las instrucciones (FROM, COPY, RUN, USER, CMD) para construir una imagen de contenedor. El orden de las instrucciones decide cuánto se aprovecha la caché.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### .dockerignore

Fichero que lista qué no debe copiarse a la imagen al construirla (node_modules, .git, .env). Si falta, la imagen engorda y puede llevar secretos.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*docs* → [feat](F.md#feat)

### Docs-as-code

También: docs as code

Tratar la documentación como código: vive en el repo, se revisa en PRs y se publica desde CI.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*document database* → [Base de datos documental](B.md#base-de-datos-documental)

*document.write* → [Eval](E.md#eval)

### Documentación viva

También: living documentation

Documentación que se ejecuta como test, de modo que si deja de coincidir con el código el test falla y no puede quedarse desactualizada.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md)

*documental* → [Base de datos documental](B.md#base-de-datos-documental)

### Documentation-Driven Development

También: docs-driven, documentation-first

Escribir la documentación de uso antes que el código para destapar interfaces confusas cuando aún es barato cambiarlas.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

*documento de logros* → [Brag document](B.md#brag-document)

### Docusaurus

Generador de sitios de documentación de código abierto (de Meta) basado en React y Markdown. Se usa para publicar documentación técnica, incluida la de design systems.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

*dog-piling* → [Cache stampede](C.md#cache-stampede)

### DOM

*Document Object Model*

Representación en forma de árbol que el navegador construye a partir del HTML de una página; JavaScript la lee y la modifica para cambiar lo que se ve.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Redes](../02-fundamentos/06-redes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

### DOM virtual

También: virtual DOM, VDOM

Copia en memoria del DOM que usan React y Vue: comparan la versión nueva con la anterior y aplican solo las diferencias al DOM real.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*domain event* → [Evento de dominio](E.md#evento-de-dominio)

### Domain events

También: eventos de dominio, domain event

Eventos que representan algo relevante que pasó en el negocio (PedidoCreado), publicados normalmente al guardar una entidad para que otras partes reaccionen.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

### Domain service

También: servicio de dominio, domain services

Clase o función con lógica de negocio que no encaja en una sola entidad, como calcular un envío con tarifas y ruta. Contiene reglas, a diferencia del application service.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

*DomainError* → [Error de dominio](E.md#error-de-dominio)

### Dominio

También: domain

En DDD, el área de negocio que resuelve el software (seguros, logística, reservas...). Se divide en subdominios.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*dominio anémico* → [Modelo de dominio anémico](M.md#modelo-de-dominio-anémico)

### Dominio de fallo

También: failure domain, radio de impacto, blast radius

Conjunto de componentes que caen juntos por una misma causa (una máquina, un rack, una zona, una región). La redundancia solo protege si está en dominios de fallo distintos.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*dominio principal* → [Core domain](C.md#core-domain)

### DOMPurify

Librería que sanea HTML en el navegador eliminando todo lo que pueda ejecutar código, para insertarlo de forma segura.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*Doppler* → [Gestor de secretos](G.md#gestor-de-secretos)

### DORA

*DevOps Research and Assessment* · También: métricas DORA, DORA metrics, informe DORA, State of DevOps, four keys, cuatro métricas

Métricas del programa de investigación DORA para medir la entrega de software: frecuencia de despliegue, change lead time, tiempo de recuperación, change fail rate y deployment rework rate. Muestran que velocidad y estabilidad van juntas.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### DORA AI Capabilities Model

Modelo publicado por DORA en 2025 con siete capacidades que amplifican el beneficio de la IA, como lotes pequeños, buen control de versiones, foco en el usuario y plataformas internas de calidad.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*dos opciones aleatorias* → [Power of two choices](P.md#power-of-two-choices)

### Dos punteros

También: two pointers

Patrón de algoritmos que recorre un array con dos índices a la vez (desde los extremos o a distinta velocidad). Resuelve en O(n) problemas que con dos bucles anidados serían O(n²).

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

*dotnet* → [.NET](N.md#net)

*double* → [Coma flotante](C.md#coma-flotante)

*double-entry ledger* → [Libro contable de doble entrada](L.md#libro-contable-de-doble-entrada)

*doubly linked list* → [Lista enlazada](L.md#lista-enlazada)

*down* → [Reversión](R.md#reversión)

### Down-level

También: bajar de nivel, downlevel

Recibir una oferta de un nivel inferior al que pediste, aunque hayas aprobado el proceso. Suele deberse a una ronda de system design o behavioral floja.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md)

### Downtime

También: sin downtime, sin parada, zero downtime, tiempo de inactividad

Periodo en que un servicio no está disponible para los usuarios. Las técnicas de despliegue modernas buscan cambiar cosas sin downtime.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

*DP* → [Programación dinámica](P.md#programación-dinámica)

### Drenar conexiones

También: draining, connection draining, drenado

Dejar de mandar peticiones nuevas a una instancia y esperar a que terminen las que tiene en curso antes de apagarla. Evita cortar peticiones durante un despliegue.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Driver

También: navegante, navigator

Los dos papeles del pair programming: el driver escribe el código y el navegante piensa en la dirección y revisa. Trabajar con un agente se parece a ser navegante permanente.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Driving y driven

También: adaptador de entrada, adaptador de salida, driving adapter, driven adapter

Tipos de adaptador en hexagonal. Driving (entrada): quien llama a la aplicación, como un controlador HTTP. Driven (salida): lo que la aplicación llama, como la base de datos.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Drizzle

También: Drizzle ORM

ORM de TypeScript ligero y muy cercano al SQL.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*DROP COLUMN* → [ALTER TABLE](A.md#alter-table)

### DRY

*Don't Repeat Yourself*

Principio: cada pieza de conocimiento debe tener una sola representación en el sistema. Trata de conocimiento, no de texto: dos funciones parecidas con reglas distintas no deben unirse.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### DSL

*Domain-Specific Language*

Lenguaje pensado para un propósito concreto, como describir diagramas o infraestructura.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

*DST* → [Horario de verano](H.md#horario-de-verano)

### DTCG

*Design Tokens Community Group* · También: especificación DTCG 2025.10

Grupo del W3C que publicó en octubre de 2025 la primera versión estable (2025.10) del formato estándar de design tokens, con tres módulos: Format, Color y Resolver. No es un estándar W3C formal, pero las herramientas principales lo adoptaron.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### DTO

*Data Transfer Object* · También: DTOs

Objeto simple que define la forma de los datos que entran o salen de una capa (por ejemplo, la respuesta JSON), separado de la entidad interna.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*dual write* → [Escritura dual](E.md#escritura-dual)

### Duck typing

"Si camina como un pato y grazna como un pato, es un pato": un objeto vale si tiene los métodos que se usan, sin importar su tipo declarado. En lenguajes dinámicos se comprueba en ejecución.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

### Dummy

Doble de test que solo sirve para rellenar un parámetro obligatorio; el código nunca lo usa de verdad.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Duplicated Code

También: código duplicado

Code smell: la misma lógica repetida en varios sitios, a veces con pequeñas diferencias. Un cambio obliga a tocarlos todos y es fácil olvidar uno.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Durabilidad

También: durability

Garantía de que un dato confirmado no se pierde aunque se caiga el sistema o se vaya la luz. En una base de datos depende de escribir a disco (fsync) antes de confirmar.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Durable execution

También: ejecución duradera

Modelo en el que un motor guarda el progreso de cada paso de un flujo, de modo que si el proceso muere, continúa donde estaba, con reintentos y timers que sobreviven a reinicios. Temporal es el ejemplo típico.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*Durable Functions* → [Azure Functions](A.md#azure-functions)

### Durable Objects

También: Cloudflare Durable Objects

Servicio de Cloudflare en el que cada objeto tiene un id único global, se ejecuta en un solo hilo en un único lugar, tiene almacenamiento propio, mantiene WebSockets y programa alarms. Resuelve el enrutado al dueño del estado.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md), [06 · System design](../06-system-design/README.md)

*durable workflow* → [Workflow duradero](W.md#workflow-duradero)

*durable workflows* → [Temporal](T.md#temporal)

*dynamic array* → [Array dinámico](A.md#array-dinámico)

*dynamic color* → [Color dinámico](C.md#color-dinámico)

*dynamic import* → [import() dinámico](I.md#import-dinámico)

*dynamic programming* → [Programación dinámica](P.md#programación-dinámica)

*dynamic segment* → [Segmento dinámico](S.md#segmento-dinámico)

### Dynamic Type

Función de iOS que deja al usuario elegir el tamaño del texto; las apps que usan estilos de texto del sistema (`.font(.body)`) se adaptan solas.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

*dynamic typing* → [Tipado dinámico](T.md#tipado-dinámico)

### Dynamo

También: Amazon Dynamo

Almacén clave-valor interno de Amazon descrito en un paper de 2007 que popularizó consistent hashing, quórums, vector clocks y consistencia eventual. Inspiró Cassandra, Riak y DynamoDB.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

### DynamoDB

También: tabla única, single-table design, Amazon DynamoDB

Base de datos clave-valor gestionada de AWS que escala a mucho volumen con accesos por clave. Se suele diseñar como 'tabla única' con claves compuestas tipo `USER#123`.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
