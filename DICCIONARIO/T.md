# Diccionario · T

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*t.Skip* → [Skip](S.md#skip)

### tabindex

Atributo que controla si un elemento recibe foco con Tab y en qué orden. `0` lo hace enfocable en el orden del DOM y `-1` solo por código; los valores positivos rompen el orden lógico y deben evitarse.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*tabla de mensajes procesados* → [Inbox](I.md#inbox)

*tabla hash* → [Hash map](H.md#hash-map)

*tabla inbox* → [Inbox (patrón)](I.md#inbox-patrón)

*tabla única* → [DynamoDB](D.md#dynamodb)

### Tablas precalculadas

También: rainbow tables, tablas arcoíris

Listas enormes de hashes ya calculados para contraseñas comunes, que permiten revertir un hash al instante. La sal las inutiliza.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*tactical DDD* → [DDD táctico](D.md#ddd-táctico)

### Tag

También: etiqueta de versión, tags

Nombre legible que apunta a una versión concreta (de un commit, de una imagen), como v4 o 1.2.0. Es cómodo, pero se puede reasignar a otro contenido.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*tag anotado* → [Objetos de Git](O.md#objetos-de-git)

*tagged union* → [Unión discriminada](U.md#unión-discriminada)

*tail call* → [Recursión de cola](R.md#recursión-de-cola)

*tail latency* → [Latencia de cola](L.md#latencia-de-cola)

*tail recursion* → [Recursión de cola](R.md#recursión-de-cola)

*@tailwind* → [@config](C.md#config)

### Tailwind CSS

También: Tailwind, Tailwind v4

Framework de clases utilitarias (`flex`, `p-4`, `text-sm`). La versión 4 configura los tokens en CSS con `@theme`, usa cascade layers, container queries y colores OKLCH. Es probablemente el estilo que más genera la IA.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### tailwind.config.js

También: theme.extend

Archivo de configuración de Tailwind v3 donde se definían los tokens (`theme.extend`). En v4 se sustituye por el bloque `@theme` en CSS.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### Take-home

También: pruebas para casa, ejercicio para casa

Proyecto pequeño que haces en casa (de 2 a 8 horas) y luego defiendes en una entrevista. Con IA, el código demuestra poco; lo que cuenta es explicar tus decisiones y ampliarlo en vivo.

Aparece en: [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### Talent acquisition

También: TA, equipo de selección

Departamento de una empresa que se encarga de atraer y contratar personas. Los recruiters suelen formar parte de él.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

*TalkBack* → [Lector de pantalla](L.md#lector-de-pantalla)

*tamaño del bundle* → [Bundle](B.md#bundle)

### Tamaño mínimo de objetivo

También: target size, objetivo táctil

Criterio de WCAG 2.2 (nivel AA) que pide que los elementos clicables o táctiles midan al menos 24×24 px o tengan espacio suficiente alrededor.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*Tampering* → [STRIDE](S.md#stride)

### TanStack Query

También: React Query, useQuery, queryKey

Librería para gestionar estado de servidor: cachea respuestas por clave (`queryKey`), deduplica peticiones, revalida, gestiona carga y error e invalida datos tras mutaciones.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### Tarea

También: task, macrotarea

Unidad de trabajo que el event loop ejecuta entera: un evento, un `setTimeout`, un mensaje. Tras cada tarea se vacían las microtareas.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*tarea larga* → [Long task](L.md#long-task)

*tarea programada* → [Cron](C.md#cron)

*tareas programadas* → [Cron](C.md#cron)

### Target group

También: grupo de destino, target groups

En los balanceadores de AWS, el conjunto de instancias o contenedores a los que se reparte el tráfico, con su health check.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

*tarjeta gráfica* → [GPU](G.md#gpu)

### Tasa de aciertos

También: hit rate, hit ratio

Porcentaje de peticiones que una caché responde sin ir a la fuente original. Una caché con tasa de aciertos baja apenas ahorra nada.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*tasa de consumo* → [Burn rate](B.md#burn-rate)

### Tasa de fallos de cambio

También: change failure rate

Porcentaje de despliegues que provocan un fallo en producción y requieren arreglo o marcha atrás. Una de las métricas DORA.

Aparece en: [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md)

*tasa de retrabajo* → [Deployment rework rate](D.md#deployment-rework-rate)

### TCP

*Transmission Control Protocol*

Protocolo sobre IP que ofrece una conexión fiable y ordenada: retransmite lo perdido y entrega los bytes en orden. Abrir una conexión cuesta una ida y vuelta (el handshake).

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · HTTP](../03-backend/02-http.md)

### TDD

*Test-Driven Development* · También: desarrollo guiado por tests

Disciplina de escribir un test que falla antes del código que lo hace pasar, en ciclos cortos de red-green-refactor. Con agentes de IA, los tests escritos antes y revisados son la especificación que controla al agente.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*TDD clásico* → [Escuela de Chicago](E.md#escuela-de-chicago)

*TDD is dead* → [Is TDD dead?](I.md#is-tdd-dead)

*TDD mockist* → [Escuela de Londres](E.md#escuela-de-londres)

### Team Topologies

Modelo de Skelton y Pais que define cuatro tipos de equipo y sus formas de interacción para alinear organización y arquitectura, aplicando la Ley de Conway.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md)

*tech debt* → [Deuda técnica](D.md#deuda-técnica)

### Tech Interview Handbook

Guía gratuita y abierta para preparar entrevistas técnicas: CV, algoritmos, behavioral, negociación. Incluye la lista Grind 75.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md)

### Tech lead

También: líder técnico, TL

Ingeniero que dirige la ejecución técnica de un equipo: reparte el trabajo técnico, guía las decisiones de diseño y desbloquea a los demás. Es uno de los arquetipos de Staff.

Aparece en: [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md)

*tech stack* → [Stack](S.md#stack)

*technical debt* → [Deuda técnica](D.md#deuda-técnica)

### Technology Radar

También: Thoughtworks Technology Radar, Radar, radar de Thoughtworks

Informe periódico de Thoughtworks que clasifica técnicas y herramientas en anillos: Adopt, Trial, Assess y Hold, según lo recomendables que sean.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

*técnico de selección* → [Recruiter](R.md#recruiter)

### Tecnología aburrida

También: boring technology

Herramientas maduras y probadas (Postgres, Redis) cuyos límites y fallos se conocen bien. Elegirlas salvo que un requisito lo impida es una señal de criterio senior.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md)

### Tecnologías de asistencia

También: assistive technology, AT

Software o hardware que ayuda a personas con discapacidad a usar un ordenador: lectores de pantalla, lupas, control por voz, líneas braille.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### Telemetría

También: telemetry

Conjunto de datos que un sistema emite sobre su propio funcionamiento: logs, métricas, trazas y perfiles.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*tema oscuro* → [Modo oscuro](M.md#modo-oscuro)

*temas para daltonismo* → [Daltonismo](D.md#daltonismo)

### Temperatura

También: temperature

Parámetro que controla cuánto azar hay al generar: baja da respuestas más previsibles; alta, más variadas.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*template.yaml* → [AWS SAM](A.md#aws-sam)

### Temporal

También: Temporal API, workflow duradero, durable workflows

Plataforma open source de durable execution: escribes flujos (workflows) como código normal y el motor garantiza que terminan pese a fallos, con reintentos y timers duraderos. Muy usada para orquestar sagas.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*temporal coupling* → [Acoplamiento temporal](A.md#acoplamiento-temporal)

*temporizadores falsos* → [Fake timers](F.md#fake-timers)

### Tenant

También: inquilino, multi-tenant, tenant_id

Cada cliente (empresa u organización) cuyos datos conviven con los de otros en un mismo sistema. Filtrar siempre por tenant_id evita que uno vea datos de otro.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*tenant_id* → [Multi-tenancy](M.md#multi-tenancy)

### Teorema CAP

*Consistency, Availability, Partition tolerance* · También: CAP

Afirma que, cuando hay una partición de red, un sistema distribuido debe elegir entre consistencia (todos ven el último valor o reciben error) y disponibilidad (todos reciben respuesta, aunque sea vieja).

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · System design](../06-system-design/README.md)

### Term

También: mandato, terms

En Raft, periodo numerado durante el que un nodo es líder. Cada nueva elección incrementa el número, lo que permite descartar mensajes de líderes antiguos.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Terminación TLS

También: TLS termination, TLS

Punto donde se descifra el tráfico HTTPS (TLS) entrante para que los servicios internos no tengan que hacerlo.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Terminar TLS

También: terminación TLS, TLS termination

Descifrar el tráfico HTTPS en un punto (normalmente el proxy o el balanceador) y reenviarlo hacia dentro ya descifrado o vuelto a cifrar. Así la aplicación no gestiona certificados.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### Terraform

También: terraform plan, terraform apply, .tf

Herramienta de infraestructura como código: describes recursos de la nube en archivos `.tf`, `terraform plan` muestra qué va a crear, cambiar o destruir y `terraform apply` lo ejecuta.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*terraform apply* → [apply](A.md#apply)

*terraform import* → [Importar recursos](I.md#importar-recursos)

*terraform plan* → [Plan de Terraform](P.md#plan-de-terraform)

*terraform.tfstate* → [Estado de Terraform](E.md#estado-de-terraform)

### Terrazzo

También: Cobalt UI

CLI de build de tokens construida sobre DTCG (antes Cobalt UI), con plugins para CSS, Sass, JS/TS, Swift y Tailwind, validación, lint de nombres y soporte de resolvers.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

### Tessl

Plataforma que apostó por spec-as-source (la spec se mantiene y el código se regenera) y en 2026 se reposicionó para gestionar contexto y skills de agentes.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Test A/B

También: A/B test, tests A/B, experimento, A/B testing, experimento A/B

Experimento en el que dos grupos de usuarios ven versiones distintas de algo para medir cuál funciona mejor. Se implementa a menudo con feature flags.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

### Test data builder

También: test data builders

Builder usado en tests para crear objetos de prueba con valores por defecto razonables, cambiando solo lo relevante para cada caso.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

### Test de aceptación

También: acceptance test, tests de aceptación

Test que comprueba que una funcionalidad cumple lo que negocio pidió, desde el punto de vista del usuario.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md)

### Test de caracterización

También: characterization test, tests de caracterización

Test que documenta lo que el código hace hoy, sea correcto o no, para poder cambiarlo con seguridad. Se escribe ejecutando el código y copiando el resultado real como valor esperado.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

*test de carga* → [Prueba de carga](P.md#prueba-de-carga)

### Test de contrato

También: contract testing, tests de contrato, contract test

Test que verifica que el consumidor y el proveedor de una API siguen de acuerdo en el formato de peticiones y respuestas, sin levantar los dos servicios a la vez. Evita que un equipo rompa a otro al cambiar un campo.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Test de integración

También: integration test, tests de integración

Test que comprueba que varias piezas reales funcionan juntas, por ejemplo tu código con un Postgres de verdad. Detecta SQL mal escrito, configuración errónea o timeouts que un test unitario con todo simulado no ve.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md)

### Test de regresión

También: regression test, batería de regresión, regresión, tests de regresión

Test que reproduce un bug ya arreglado y se queda en la suite para garantizar que no vuelva a aparecer. Una regresión es algo que funcionaba y deja de funcionar tras un cambio.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### Test determinista

También: determinismo, tests deterministas, no determinismo

Test que da siempre el mismo resultado con el mismo código. Para lograrlo, todo lo que varía entre ejecuciones (hora, aleatoriedad, red, orden de hilos) debe entrar como dependencia que el test controla.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Test double

También: dobles de test, test doubles

Cualquier objeto que sustituye a una dependencia real durante un test (una base de datos, una API de pagos). Los tipos habituales son dummy, stub, fake, spy y mock.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Test end-to-end

También: E2E, end-to-end, test e2e, tests end-to-end, extremo a extremo

Test que recorre el sistema completo como lo haría un usuario, normalmente con un navegador automatizado. Es el que más se parece a la realidad, pero es lento, caro, frágil y cuando falla no dice dónde está el problema.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

### Test flaky

También: flaky, test inestable, tests flaky

Test que unas veces pasa y otras falla sin que cambie el código, por depender del tiempo, del orden, de estado compartido o de servicios externos. Enseña al equipo a ignorar el rojo; hay que aislarlo y arreglarlo pronto.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Test frágil

También: flaky test, test intermitente

Test que a veces pasa y a veces falla sin cambios en el código. Destruye la confianza en toda la batería de tests.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### Test intermitente

También: flaky test, test flaky

Test que a veces pasa y a veces falla sin que cambie el código, por fuentes que cargan tarde, animaciones, fechas o diferencias entre máquinas.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

*test list* → [Lista de tests](L.md#lista-de-tests)

### Test parametrizado

También: tests parametrizados, @pytest.mark.parametrize, test.each

Test que se ejecuta varias veces con distintas entradas y salidas esperadas de una tabla, como `@pytest.mark.parametrize` en Python o `test.each` en Jest.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*test pyramid* → [Pirámide de tests](P.md#pirámide-de-tests)

### Test runner

También: ejecutor de tests, test runners

Herramienta que encuentra, ejecuta y reporta los tests de un proyecto, como Vitest, Jest o pytest.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Test tautológico

También: tests tautológicos, tautological test, tautológico

Test que solo comprueba lo que él mismo preparó, por ejemplo que un mock devuelve el valor que se le dijo que devolviera. Siempre pasa y da una falsa sensación de seguridad.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Test unitario

También: test de unidad, unit test, tests de unidad, tests unitarios, unitario, unit tests

Test que comprueba una pieza pequeña de código (una función, una clase) aislada de la red, el disco y la base de datos. Es rápido y señala con precisión dónde está el fallo, pero no detecta errores al conectar piezas entre sí.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Test-induced design damage

También: daño de diseño inducido por tests

Expresión de DHH para las arquitecturas llenas de capas e indirección creadas solo para poder mockearlo todo en los tests.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md)

### Testcontainers

Librería que levanta dependencias reales (Postgres, Kafka, Redis) en contenedores desechables desde el propio test, para hacer tests de integración fiables sin mocks.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Testing

También: tests, test, pruebas, probar el código

Comprobar que el código hace lo que debe, a mano o con tests automáticos. En entrevistas es uno de los cuatro ejes de la rúbrica: un senior diseña los casos antes y encuentra sus propios bugs.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*testing basado en propiedades* → [Property-based testing](P.md#property-based-testing)

### Testing honeycomb

También: honeycomb, panal

Modelo de testing propuesto por Spotify para microservicios: centrarse en tests de integración de cada servicio contra sus dependencias reales y tener muy pocos tests de detalles de implementación.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Testing trophy

También: trofeo, trofeo de testing

Modelo de Kent C. Dodds que pone el grueso de los tests en integración, con el análisis estático (tipos, linters) como base y pocos unitarios y e2e. Pensado sobre todo para frontend.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*testing visual* → [Regresión visual](R.md#regresión-visual)

*tests basados en propiedades* → [Property-based testing](P.md#property-based-testing)

### Tests como contrato

También: tests as contract

Usar los tests y otras comprobaciones automáticas como definición objetiva de "terminado" que el agente puede ejecutar. Solo funciona si los tests son buenos y el agente no puede modificarlos.

Aparece en: [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md)

### Tests de aceptación

También: tests ocultos, acceptance tests

Tests que comprueban desde fuera que el sistema cumple lo que se pidió. Si el agente no los ve (tests ocultos), no puede adaptar su código para pasarlos con trampas.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### Tests de arquitectura

También: test de arquitectura, architecture tests, tests estructurales

Tests que comprueban reglas de diseño (qué capa puede importar a cuál, sin ciclos) en vez de comportamiento. Herramientas: ArchUnit, dependency-cruiser, import-linter.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md)

### Tests de caracterización

También: characterization tests

Tests que fijan lo que el código hace hoy (no lo que debería hacer) para poder refactorizarlo sin cambiar su comportamiento sin querer.

Aparece en: [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

### Tests de contrato

También: contract testing, pruebas de contrato

Pruebas que verifican que un proveedor y un consumidor de una API siguen cumpliendo el acuerdo sobre peticiones y respuestas, sin levantar el sistema completo.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md)

*tests de mutación* → [Mutation testing](M.md#mutation-testing)

### Tests e2e

También: end-to-end, e2e

Tests de extremo a extremo: prueban el sistema completo como lo usaría un usuario real, por ejemplo con un navegador automatizado. Son lentos pero cubren el flujo entero.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

*tests parametrizados* → [parametrize](P.md#parametrize)

*text/event-stream* → [SSE](S.md#sse)

*texto alternativo* → [alt](A.md#alt)

*texto completo* → [Búsqueda de texto completo](B.md#búsqueda-de-texto-completo)

*texto oculto visualmente* → [sr-only](S.md#sr-only)

*textos de interfaz* → [Microcopy](M.md#microcopy)

*tfstate* → [Estado de Terraform](E.md#estado-de-terraform)

### The Twelve-Factor App

También: 12 factores, Twelve-Factor

Doce principios para construir aplicaciones web desplegables en la nube: configuración en el entorno, procesos sin estado, logs a la salida estándar, etc.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### @theme

Bloque de Tailwind v4 donde se declaran los tokens en CSS. Cada variable genera a la vez una variable CSS y sus clases utilitarias (`--color-action-primary` → `bg-action-primary`).

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### ThemeProvider

También: createTheme

Componente de librerías CSS-in-JS que inyecta un objeto `theme` (los tokens) a todos los componentes hijos. `createTheme` es la función que suele crear ese objeto.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md)

### Theming

También: tema, temas, themes

Producir varias versiones visuales del sistema (modo oscuro, marcas, densidades) con los mismos componentes, reasignando los tokens semánticos a otros primitivos.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### Thin events

También: eventos ligeros, snapshot events, eventos completos

Eventos que solo llevan el id del objeto para que el receptor consulte su estado actual, frente a los que incluyen el objeto completo (snapshot). Evitan problemas de orden y datos obsoletos.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

*think aloud* → [Pensar en voz alta](P.md#pensar-en-voz-alta)

### this

En JavaScript, referencia al objeto sobre el que se llama un método. Se pierde si pasas el método como callback sin enlazarlo.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*thread* → [Hilo](H.md#hilo)

*thread pool* → [Pool de hilos](P.md#pool-de-hilos)

*ThreadPool* → [Pool de hilos](P.md#pool-de-hilos)

*threads* → [Hilo](H.md#hilo)

### Threat Dragon

También: Microsoft Threat Modeling Tool

Herramientas para dibujar diagramas de flujo de datos y registrar amenazas: OWASP Threat Dragon (open source) y Microsoft Threat Modeling Tool.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Threat modeling

También: modelado de amenazas, threat model

Analizar un diseño antes de construirlo para encontrar qué puede salir mal, respondiendo cuatro preguntas: en qué trabajamos, qué puede ir mal, qué haremos y si lo hicimos bien.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Three amigos

También: tres amigos

Reunión corta entre producto, desarrollo y QA para explorar una historia con ejemplos concretos antes de construirla.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md)

*three-valued logic* → [Lógica de tres valores](L.md#lógica-de-tres-valores)

### Threshold

También: thresholds, umbral, umbrales

Valor límite que, si se supera, hace fallar una prueba o dispara una alerta, por ejemplo p95 < 500 ms o cobertura mínima.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Thrift

También: Apache Thrift

Formato de serialización binaria con esquema y framework de llamadas remotas creado en Facebook; alternativa a Protobuf.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### Throttling

También: estrangulamiento

Cuando un servicio rechaza o ralentiza peticiones por superar su capacidad o cuota; en DynamoDB, por ejemplo, salta cuando una partición recibe demasiado tráfico.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Throughput

También: rendimiento, elementos terminados, caudal, rendimiento de entrega

Cantidad de trabajo que un sistema completa por unidad de tiempo (peticiones, mensajes o páginas por segundo). No es lo mismo que la latencia, que mide cuánto tarda cada operación.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

*throw* → [Excepción](E.md#excepción)

### Thundering herd

También: estampida, manada atronadora

Muchos clientes hacen lo mismo a la vez (recalcular una clave expirada, reconectarse tras una caída) y el pico simultáneo tumba el componente que estaba protegido.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · System design](../06-system-design/README.md)

*ticket* → [Issue](I.md#issue)

*tickets* → [Issue](I.md#issue)

*tiempo constante* → [O(1)](O.md#o1)

*tiempo cuadrático* → [O(n²)](O.md#on²)

*tiempo de ciclo* → [Cycle time](C.md#cycle-time)

*tiempo de compilación* → [Build](B.md#build)

*tiempo de ejecución* → [Runtime](R.md#runtime)

*tiempo de inactividad* → [Downtime](D.md#downtime)

### Tiempo de recuperación

También: MTTR, time to restore

Cuánto se tarda en restaurar el servicio tras un fallo; en DORA, en concreto tras un despliegue fallido. El rollback rápido es la herramienta principal para reducirlo.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*tiempo exponencial* → [O(2ⁿ)](O.md#o2ⁿ)

### Tiempo fijo, alcance variable

También: fixed time, variable scope

Principio de fijar la fecha o el tiempo disponible y recortar lo que se construye para cumplirlo, en vez de alargar el plazo.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*tiempo lineal* → [O(n)](O.md#on)

*tiempo logarítmico* → [O(log n)](O.md#olog-n)

*Tiempo Universal Coordinado* → [UTC](U.md#utc)

*time horizon* → [Horizonte temporal de tareas](H.md#horizonte-temporal-de-tareas)

*time series* → [Series temporales](S.md#series-temporales)

*time window* → [Ventana de tiempo](V.md#ventana-de-tiempo)

*time zone* → [Zona horaria](Z.md#zona-horaria)

*timeline* → [News feed](N.md#news-feed)

### Timeout

También: tiempo de espera, timeouts

Tiempo máximo que una operación (una petición, una consulta) puede tardar antes de abandonarse y tratarse como fallo. Configurarlo mal provoca esperas eternas o errores en cascada.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Redes](../02-fundamentos/06-redes.md)

### Timeout de visibilidad

También: visibility timeout

Tiempo durante el que un mensaje recogido por un worker queda oculto en la cola. Si el worker no lo confirma antes, vuelve a aparecer y otro lo reprocesa.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

### Timer distribuido

También: timers distribuidos, temporizador

Acción programada para un momento futuro (caducar un turno, liberar una reserva) que debe ejecutarse aunque el proceso que la creó muera.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · System design](../06-system-design/README.md)

### TimescaleDB

Extensión de Postgres para series temporales.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Timestamp

También: marca de tiempo, instante, epoch

Representación de un instante concreto en la línea del tiempo, a menudo como segundos desde el 1 de enero de 1970 en UTC. No depende de ninguna zona horaria.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### TIMESTAMP WITHOUT TIME ZONE

También: timestamptz, TIMESTAMP WITH TIME ZONE

Tipo de columna SQL que guarda fecha y hora sin zona. Usarlo para instantes es ambiguo; para eso conviene TIMESTAMP WITH TIME ZONE (timestamptz en Postgres).

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

*timezone* → [Zona horaria](Z.md#zona-horaria)

*timing attack* → [Ataque de tiempo](A.md#ataque-de-tiempo)

*timingSafeEqual* → [Comparación en tiempo constante](C.md#comparación-en-tiempo-constante)

### Timsort

También: Powersort

Algoritmo de ordenación híbrido (merge sort más ordenación por inserción) que aprovecha los tramos ya ordenados. Lo usan Python y Java para objetos. Desde Python 3.11 usa la política de mezcla Powersort, una mejora de Timsort.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*Tink* → [libsodium](L.md#libsodium)

### Tipado dinámico

También: dynamic typing

Los tipos se comprueban mientras el programa se ejecuta (Python, JavaScript, Ruby). Es más flexible, pero los errores de tipo aparecen en ejecución.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Tipado estático

También: static typing

Los tipos se comprueban antes de ejecutar, al compilar (Java, Go, Rust, TypeScript). El compilador avisa de errores como campos inexistentes o argumentos equivocados.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Tipado estructural

También: structural typing

Dos tipos son compatibles si tienen la misma forma (los mismos campos y métodos), se hayan declarado relacionados o no. Es el modelo de TypeScript y de las interfaces de Go.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Tipado fuerte

También: tipado débil, strong typing, weak typing

Eje impreciso que indica cuánto convierte un lenguaje los tipos de forma implícita. En JS (más débil) "5" * 2 da 10; Python (más fuerte) lanza error con "5" + 2.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

### Tipado nominal

También: nominal typing

Dos tipos son compatibles solo si se declaran relacionados por nombre (implements, herencia), como en Java, C# o Rust.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Tipo anulable

También: nullable, tipos anulables, T?

Tipo que admite `null` de forma explícita (`String?` en Kotlin, `T | null` en TypeScript). El compilador obliga a comprobarlo antes de usarlo.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Tipo condicional

También: conditional type, tipos condicionales

Tipo de TypeScript que elige entre dos tipos según una condición (`T extends string ? A : B`). Aparece mucho en librerías.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*tipo decimal* → [Decimal](D.md#decimal)

*tipo dimension* → [dimension](D.md#dimension)

### Tipo intersección

También: intersección, intersecciones, A & B

Tipo que combina varios a la vez: `A & B` tiene todos los campos de A y de B.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Tipo literal

También: tipos literales, literal type

Tipo que solo admite un valor exacto, como `"pending"`. Combinados en uniones (`"pending" | "paid"`) hacen de enum.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*tipo mapeado* → [Mapped type](M.md#mapped-type)

### Tipo unión

También: unión, uniones, union type, A | B

Tipo que admite uno de varios tipos: `string | null` es un string o null. Obliga a comprobar cuál es antes de usarlo.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Tipos branded

También: branded types, tipo branded, newtype, newtypes

Tipos que envuelven un primitivo para darle significado propio, como `UserId` o `Email` sobre un `string`. El compilador impide mezclarlos aunque por debajo sean lo mismo. En TypeScript se llaman branded; en Rust o Haskell, newtypes.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

### Tipos compuestos

También: composite types, typography, shadow, border, transition, gradient, strokeStyle

Tipos de token DTCG que agrupan varias propiedades en un solo valor. Por ejemplo `typography` (familia, tamaño, peso, interlineado, tracking) o `shadow` (color, desplazamientos, desenfoque, extensión). Garantizan que esas propiedades viajan juntas.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Tipos de plataforma

También: platform types

En Kotlin, tipos que vienen de código Java y cuya nulabilidad se desconoce: pueden ser `null` aunque no lo parezca.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Tipos de prueba de carga

También: smoke, average-load, stress, spike, soak, breakpoint

Smoke: carga mínima para ver si funciona. Average-load: carga normal. Stress: por encima de lo normal. Spike: pico súbito. Soak: carga sostenida horas para encontrar fugas. Breakpoint: subir hasta que rompe.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Tipos dependientes

También: dependent types, Idris

Tipos que pueden depender de valores (por ejemplo, "lista de longitud 3"). Lenguajes como Idris los usan; son la versión extrema de Type-Driven Development.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*tipos marcados* → [Branded types](B.md#branded-types)

*tipos nominales simulados* → [Branded types](B.md#branded-types)

### Tipos utilitarios

También: utility types, Partial, Pick, Omit, Record, ReturnType, Awaited

Tipos genéricos que trae TypeScript para transformar otros: `Partial` (todo opcional), `Pick`/`Omit` (elegir o quitar campos), `Record` (diccionario), `ReturnType` (tipo de retorno), `Awaited` (lo que resuelve una promesa).

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### TLS

*Transport Layer Security* · También: SSL, TLS 1.3, HTTPS, handshake TLS, terminar TLS, TCP

Protocolo que cifra y autentica una conexión de red: comprueba con un certificado que hablas con el servidor correcto y luego cifra todo el tráfico. TLS 1.3 completa el handshake en una sola ida y vuelta.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### Toast

También: notificación toast

Mensaje breve que aparece unos segundos en una esquina de la pantalla sin bloquear al usuario, por ejemplo "Guardado". Para que lo oiga un lector de pantalla suele anunciarse con una región aria-live.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*toggle* → [Feature flag](F.md#feature-flag)

*toggles* → [Feature flag](F.md#feature-flag)

*toHaveScreenshot* → [Playwright](P.md#playwright)

*tokei* → [scc](S.md#scc)

### Token

También: tokens

Unidad en la que un modelo de lenguaje trocea el texto: una palabra, parte de una palabra o un signo. La ventana de contexto, el coste y la velocidad se miden en tokens.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### Token (LLM)

También: tokens

Unidad en la que un modelo de lenguaje trocea el texto (un trozo de palabra, de media unos 3-4 caracteres en inglés). Los precios y los límites se miden en tokens.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

*token anti-CSRF* → [CSRF](C.md#csrf)

### Token bucket

También: cubo de fichas, cubo de tokens

Algoritmo de rate limiting: un cubo se rellena con tokens a ritmo fijo hasta un máximo y cada petición gasta uno. Permite ráfagas hasta el tamaño del cubo; es el más usado.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · System design](../06-system-design/README.md)

*token de acceso* → [Access token](A.md#access-token)

### Token de autenticación

También: access token, token

Credencial que el cliente envía en cada petición para demostrar quién es. La identidad del usuario debe salir del token, no de un campo que el cliente controla.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Token de capa

También: layer token, $layer-01

En Carbon, token que define el fondo según la profundidad de anidamiento, para que contenedores apilados se distingan en cualquier tema.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### Token de componente

También: component tokens

Token opcional de tercera capa con decisiones de una pieza concreta, como `button.primary.bg → {color.action.primary.bg}`. Sirve para ajustar un componente por marca sin tocar el resto.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

*token de diseño* → [Design token](D.md#design-token)

*token de fencing* → [Fencing token](F.md#fencing-token)

### Token de publicación

También: publish token, npm token

Credencial que permite publicar versiones de un paquete en un registro como npm o PyPI. Si es de larga vida y se filtra, el atacante puede publicar malware en tu nombre.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*token de refresco* → [Refresh token](R.md#refresh-token)

*token de vallado* → [Fencing token](F.md#fencing-token)

*token JWT* → [JWT](J.md#jwt)

### Token opaco

También: id opaco

Identificador sin significado propio (una cadena aleatoria) que solo el servidor sabe interpretar consultando su almacén. Lo contrario de un JWT, que lleva los datos dentro.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Token primitivo

También: primitivos, reference tokens, tokens globales, tokens base

Token de la capa más baja: la paleta completa sin intención de uso, como `color.blue.600 = #2563eb`. No debe usarse directamente en componentes porque rompe el theming.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Token semántico

También: semánticos, system tokens, alias tokens

Token que nombra un uso, no un valor, y apunta a un primitivo: `color.action.primary → {color.blue.600}`. Es el que consume casi todo el código y el que cambia entre temas.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*token()* → [Atlassian Design System](A.md#atlassian-design-system)

*tokens* → [Design token](D.md#design-token)

### Tokens de diseño

También: design tokens, tokens

Variables con nombre para las decisiones visuales de un design system (color primario, tamaño de fuente, espaciado), reutilizables en código y en herramientas de diseño.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md)

### Tokens por minuto

También: TPM, RPM, peticiones por minuto

Límites que imponen los proveedores de LLMs a cuántos tokens y peticiones puedes enviar por minuto; superarlos devuelve `429`.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

### Tokens Studio

Plugin de Figma y plataforma para editar tokens con alias y temas y sincronizarlos con un repositorio Git. Exporta en formato DTCG; deja archivos como `$themes.json` o `$metadata.json`.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

### Tolerancia

También: epsilon

Margen pequeño que se usa para comparar números de coma flotante (si la diferencia es menor que la tolerancia, se consideran iguales) en lugar de usar ==.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### Tool Misuse

También: mal uso de herramientas, ASI02

Riesgo agéntico en el que el agente usa sus herramientas legítimas de forma dañina o no prevista, por engaño o por error.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### Tool use

También: function calling, llamada a herramientas, uso de herramientas

Declarar al modelo una lista de herramientas con su esquema; el modelo responde pidiendo llamar a una con ciertos argumentos, tu código la ejecuta y le devuelve el resultado. Es la base de todo agente.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

*.tool-versions* → [.nvmrc](N.md#nvmrc)

*top* → [ps](P.md#ps)

*Top 10 agéntico* → [OWASP Top 10 for Agentic Applications](O.md#owasp-top-10-for-agentic-applications)

*Top 10:2025* → [OWASP](O.md#owasp)

### Top-K

También: los K mayores, heavy hitters, k mejores

Problema de obtener los K elementos mayores o más frecuentes de un conjunto. Con un heap de tamaño K cuesta O(n log K), mejor que ordenar todo en O(n log n).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Topic

También: topics, tema

Canal con nombre de un broker al que se publican mensajes de un tipo y del que leen los suscriptores.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*topological sort* → [Orden topológico](O.md#orden-topológico)

### Tormenta de reintentos

También: retry storm, amplificación de reintentos

Cuando los reintentos de varias capas se multiplican y convierten un fallo pequeño en una sobrecarga: cinco capas que reintentan tres veces pueden generar 3⁵ = 243 veces la carga.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

*total comp* → [Compensación total](C.md#compensación-total)

### TOTP

*Time-based One-Time Password* · También: app de autenticación

Código de un solo uso que cambia cada 30 segundos, generado por una app de autenticación a partir de un secreto compartido y la hora.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*trabajador* → [Worker](W.md#worker)

*trabajar en lotes pequeños* → [Lotes pequeños](L.md#lotes-pequeños)

*trabajo* → [Job](J.md#job)

*trabajo de pegamento* → [Glue work](G.md#glue-work)

*trabajo en curso* → [WIP](W.md#wip)

*trabajo en segundo plano* → [Job](J.md#job)

### Trabajo híbrido

También: híbrido, remoto, presencial, hybrid, remote

Modelo que combina días en la oficina y días en remoto. El remoto completo existe, pero es más competitivo y menos frecuente que en 2022.

Aparece en: [10 · El mercado laboral de 2026 con IA](../10-carrera-y-entrevistas/09-mercado-laboral-2026.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### Trace ID

También: trace_id, request_id, x-request-id, ID de correlación, identificador de traza

Identificador único de una traza que se propaga entre servicios. Si aparece también en los logs, permite saltar de una traza a los logs de esa misma petición.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### Trace viewer

Herramienta de Playwright que permite revisar, paso a paso, lo que pasó en un test (capturas, red, consola) para entender por qué falló.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*traceback* → [Stack trace](S.md#stack-trace)

### traceparent

También: W3C Trace Context

Cabecera HTTP estándar del W3C (Trace Context) que lleva el trace ID y el span padre entre servicios, aunque estén escritos en lenguajes distintos.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### Tracing distribuido

También: tracing, trazas distribuidas, distributed tracing

Seguimiento de una petición a través de varios servicios con un identificador común, para ver por dónde pasó y cuánto tardó cada paso.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

### Tracking

También: letterSpacing, interletrado

Espacio entre letras de un texto. En tokens de tipografía aparece como `letterSpacing`.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

### Trade-off

También: trade-offs, compromiso, contrapartida, concesión

Lo que ganas y lo que pierdes al elegir una opción frente a otra: memoria contra velocidad, consistencia contra disponibilidad, simplicidad contra flexibilidad. Hablar de trade-offs sin que te lo pidan es la señal más clara de nivel senior.

Aparece en: [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*tradeoff point* → [Punto de trade-off](P.md#punto-de-trade-off)

### Traefik

Proxy inverso y gateway que se configura automáticamente a partir de contenedores y Kubernetes.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*tragarse el error* → [Error silenciado](E.md#error-silenciado)

*train wreck* → [Message Chains](M.md#message-chains)

### Trait

También: traits

Mecanismo de lenguajes como Rust para definir un conjunto de métodos que varios tipos pueden implementar, parecido a una interfaz. Permite reutilizar comportamiento sin herencia de clases.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md)

### Trampa de foco

También: focus trap, foco atrapado

Mantener el foco del teclado dentro de un diálogo abierto para que Tab no salga al contenido de detrás. Al cerrarlo, el foco vuelve al elemento que lo abrió.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

*trampa para crawlers* → [Spider trap](S.md#spider-trap)

*trampas con IA* → [Fraude con IA](F.md#fraude-con-ia)

### Transacción

También: transaction, transacciones, BEGIN, COMMIT, transacción local

Grupo de operaciones en una base de datos que se aplican todas o ninguna. Evita estados a medias, como cobrar una reserva sin guardar la mesa.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Transacción compensatoria

También: compensación, compensaciones, compensating transaction

Acción que deshace semánticamente un paso ya confirmado de una saga, como reembolsar un cobro o liberar stock.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Transacción distribuida

También: two-phase commit, 2PC, transacciones distribuidas, distributed transaction

Operación que debe confirmarse o deshacerse de forma atómica en varios servicios o bases de datos a la vez. Es difícil y se suele sustituir por sagas.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Transaction script

Patrón en el que cada operación de negocio es un procedimiento que hace todo de principio a fin, sin modelo de dominio rico.

Aparece en: [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

*transaction.atomic* → [Django](D.md#django)

### @Transactional

Anotación de Spring que abre una transacción alrededor de un método. Solo funciona si la llamada pasa por el proxy de Spring: una llamada interna en la misma clase no abre transacción.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### Transactional outbox

También: outbox, outbox transaccional

Técnica para publicar eventos de forma fiable: guardas el evento en una tabla dentro de la misma transacción que el cambio de datos y un proceso aparte lo publica. Evita guardar sin publicar o publicar sin guardar.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Transcripción

También: transcript, transcripciones

Registro completo de lo que hizo un agente en una tarea: mensajes, llamadas a herramientas y resultados. Leerlas es la forma de entender por qué falla.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### transform

También: opacity

Propiedades CSS que se animan en la fase de composición, a menudo en la GPU, sin recalcular layout ni repintar. Por eso son las preferidas para animaciones.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*transiciones de estado* → [Máquina de estados](M.md#máquina-de-estados)

*transient error* → [Error transitorio](E.md#error-transitorio)

*transitive dependency* → [Dependencia transitiva](D.md#dependencia-transitiva)

### Transpilar

También: transpilado, transpilación

Convertir código de un lenguaje a otro de nivel parecido, como TypeScript a JavaScript.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

### Traza

También: distributed tracing, trazas, trace, tracing, span, spans

Registro del recorrido completo de una petición por un sistema, dividido en spans (cada operación con su duración). En LLM, cada llamada al modelo o a una herramienta es un span.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

*traza de pila* → [Stack trace](S.md#stack-trace)

*tree* → [Árbol](A.md#árbol)

### Tree shaking

Eliminación en build del código que se importa pero no se usa. Funciona si los módulos son ESM y no tienen efectos secundarios.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### tree-sitter

Librería que genera parsers rápidos e incrementales para muchos lenguajes. La usan editores y herramientas como ast-grep para entender la estructura del código.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md)

*TreeMap* → [Mapa ordenado](M.md#mapa-ordenado)

*tres nueves* → [Nueves](N.md#nueves)

### Trie

También: árbol de prefijos, prefix tree

Árbol que guarda strings carácter a carácter: cada camino desde la raíz deletrea un prefijo. Buscar una palabra cuesta lo que mide la palabra, sin importar cuántas haya; ideal para autocompletado.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*trifecta letal* → [Lethal trifecta](L.md#lethal-trifecta)

### Trigger

También: triggers, disparador

Código en la base de datos que se ejecuta automáticamente al insertar, actualizar o borrar filas.

Aparece en: [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

*trigramas* → [pg_trgm](P.md#pg_trgm)

### Trio

Librería de Python para programación asíncrona y concurrente. Se usó en el estudio de Anthropic de 2026 sobre aprendizaje con IA.

Aparece en: [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

### Trivy

También: trivy image

Escáner open source de vulnerabilidades para imágenes de contenedor, dependencias y ficheros de infraestructura como código.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*trocear* → [Chunking](C.md#chunking)

*trocear documentos* → [Chunking](C.md#chunking)

### Troyanizado

También: trojanized, troyano

Software legítimo al que un atacante ha añadido código malicioso oculto, de modo que parece normal pero hace daño.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*trozos* → [Chunking](C.md#chunking)

*|| true* → [continue-on-error](C.md#continue-on-error)

### TrueTime

API de Google basada en relojes atómicos y GPS que da la hora con un margen de error acotado; Spanner la usa para ordenar transacciones globales.

Aparece en: [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

*TruffleHog* → [Escaneo de secretos](E.md#escaneo-de-secretos)

*trunk* → [main](M.md#main)

### Trunk-based development

También: TBD, desarrollo basado en trunk

Estrategia de ramas en la que todos integran en la rama principal al menos a diario, con ramas de horas o un par de días. Lo no terminado se oculta con feature flags.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*trust boundary* → [Frontera de confianza](F.md#frontera-de-confianza)

### trust proxy

También: ProxyHeadersMiddleware

Opción de frameworks (Express, Python) que indica en qué proxies confiar para leer la IP real del cliente desde `X-Forwarded-For`. Sin configurarla bien, la IP se puede falsificar.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### Trusted publishing

También: publicación de confianza

Forma de publicar paquetes en npm o PyPI desde CI usando OIDC, sin tokens de publicación de larga vida que se puedan robar.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Trusted Types

También: require-trusted-types-for

API del navegador que obliga a que las APIs peligrosas del DOM (`innerHTML` y similares) solo acepten objetos creados por una política aprobada. Se activa con `require-trusted-types-for 'script'` en la CSP; React lo soporta desde la 19.3.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*truthy* → [Falsy](F.md#falsy)

*try-catch* → [Excepción](E.md#excepción)

### try-with-resources

También: .use {}, use, with, defer, using

Construcciones de cada lenguaje (try-with-resources en Java, with en Python, defer en Go, using en C#) que garantizan cerrar un fichero o conexión al terminar, aunque haya un error.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### try/catch

También: catch, catch vacío

Estructura que captura excepciones. Un catch vacío o que silencia el error no arregla nada: oculta el síntoma y puede hacer que el sistema falle abierto.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### try/except: pass

También: catch {}, silenciar errores, tragar excepciones

Capturar un error y no hacer nada con él. El programa sigue como si no hubiera pasado nada y el fallo queda oculto; en código de agente es una señal de alarma.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### @ts-expect-error

También: @ts-ignore

Comentarios que hacen que TypeScript ignore el error de la línea siguiente. `@ts-expect-error` es mejor porque falla si el error desaparece.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### @ts-ignore

También: // @ts-ignore

Comentario de TypeScript que desactiva la comprobación de tipos en la línea siguiente. Usarlo para que compile es esconder un error, no arreglarlo.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### tsc

El compilador oficial de TypeScript: comprueba los tipos y genera JavaScript.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### tsconfig.json

También: tsconfig

Archivo de configuración del compilador de TypeScript. Decide cuánto protegen los tipos: con `strict` desactivado, el mismo código garantiza mucho menos.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

*TSDB* → [Series temporales](S.md#series-temporales)

*tsserver* → [Servidor de lenguaje](S.md#servidor-de-lenguaje)

### tsvector

Tipo de dato de Postgres que guarda un texto preprocesado para búsqueda de texto completo, sin necesidad de un motor externo.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### TTL

*Time To Live* · También: caducidad, tiempo de vida

Tiempo que un dato puede guardarse antes de considerarse caducado. Se usa en las respuestas DNS, en las entradas de caché y en las claves de Redis (`EX 60` = caduca en 60 segundos).

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Caché](../03-backend/09-cache.md)

### Tubería

También: pipe, |

Mecanismo que conecta la salida de un programa con la entrada de otro. En la shell se escribe con |, por ejemplo grep error log.txt | wc -l.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

*tuberías y filtros* → [Pipes & filters](P.md#pipes--filters)

### Turbopack

Bundler escrito en Rust por Vercel, por defecto en Next.js 16. Sustituye a webpack con builds mucho más rápidos.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

*turno rotatorio* → [Round robin](R.md#round-robin)

### Twelve-Factor App

También: 12 factores, 12factor

Conjunto de doce principios para construir aplicaciones web desplegables en la nube: configuración en variables de entorno, logs como flujo de eventos, procesos sin estado, etc.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### Twenty

También: twentyhq

CRM open source en TypeScript con NestJS, GraphQL y React.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

*two pointers* → [Dos punteros](D.md#dos-punteros)

### Two Sum

Problema clásico de entrevista: encontrar dos números de un array que sumen un objetivo. La solución eficiente usa un hash map de valor a índice y es O(n).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Two-phase commit

*Two-Phase Commit* · También: 2PC, commit en dos fases

Protocolo en el que un coordinador pregunta a todos los participantes si pueden confirmar y, si todos dicen que sí, ordena confirmar. Da atomicidad real, pero bloquea recursos y se queda colgado si cae el coordinador.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · System design](../06-system-design/README.md)

*two-way door* → [Decisiones reversibles e irreversibles](D.md#decisiones-reversibles-e-irreversibles)

*TXT* → [Registro DNS](R.md#registro-dns)

*TXT record* → [Registro TXT](R.md#registro-txt)

*$type* → [$value](V.md#value)

*type assertion* → [Aserción de tipo](A.md#aserción-de-tipo)

### Type checker

También: comprobador de tipos, type check

Herramienta que verifica, sin ejecutar el código, que los tipos encajan (por ejemplo, `tsc` en TypeScript o mypy en Python).

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*type coercion* → [Coerción](C.md#coerción)

### Type guard

También: type guards, type predicate, x is T

Función que comprueba un valor en ejecución y, si devuelve true, le dice al compilador su tipo (`function isUser(x: unknown): x is User`). Si está mal escrita, el compilador se cree la mentira.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Type hints

También: anotaciones de tipo

Anotaciones de tipo opcionales en Python (`def f(x: int) -> str`). FastAPI las usa para validar.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

*type inference* → [Inferencia de tipos](I.md#inferencia-de-tipos)

### Type stripping

También: quitar los tipos, ejecutar .ts en Node

Ejecutar TypeScript borrando las anotaciones de tipo sin comprobarlas, como hacen las versiones actuales de Node con archivos `.ts`.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### type vs interface

También: type, interface

Dos formas de declarar tipos de objeto en TypeScript, casi intercambiables. `interface` admite *declaration merging*; `type` puede expresar uniones y otros tipos que no son objetos.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Type-Driven Development

También: desarrollo guiado por tipos

Usar el sistema de tipos como herramienta principal de diseño: primero modelas datos y estados con tipos precisos y luego escribes funciones que el compilador guía.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### # type: ignore

También: type: ignore

Comentario de Python que le dice al comprobador de tipos que ignore el error de esa línea. Abusar de él oculta problemas reales.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

### Typecheck

También: comprobación de tipos, type check

Paso que verifica que el código respeta los tipos declarados, como `tsc` en TypeScript. Da al agente feedback inmediato de pasa o falla.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*TypedDict* → [Record (Java)](R.md#record-java)

### typeof

También: instanceof, in

Operadores de JavaScript que TypeScript usa para acotar tipos: `typeof` (tipo primitivo), `instanceof` (clase) e `in` (si un objeto tiene una propiedad). Ojo: `typeof null` es `"object"`.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### TypeORM

ORM de TypeScript con decoradores, habitual en proyectos NestJS.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### TypeScript

También: TS

JavaScript con tipos estáticos que se comprueban antes de ejecutar. En componentes permite que solo se acepten valores válidos en las props y rechaza el resto al compilar.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### TypeScript 7

También: typescript-go, compilador nativo

Versión de TypeScript con el compilador reescrito en Go, estable desde julio de 2026 según el playbook, unas 10 veces más rápida. El lenguaje es el mismo; cambian la velocidad y la API interna del compilador.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### TypeScript Playground

También: Playground

Editor web oficial de TypeScript donde pegas código y ves el tipo de cada variable y los errores.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### typescript-eslint

También: ESLint

Conjunto de reglas de lint para TypeScript sobre ESLint, como `no-explicit-any`, `no-floating-promises` o `switch-exhaustiveness-check`.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

### Typosquatting

Publicar paquetes con nombres casi idénticos a otros populares (reqeusts en vez de requests) para que alguien los instale por error.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*tz database* → [IANA Time Zone Database](I.md#iana-time-zone-database)

*tzdata* → [IANA Time Zone Database](I.md#iana-time-zone-database)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
