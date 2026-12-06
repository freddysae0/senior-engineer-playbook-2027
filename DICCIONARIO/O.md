# Diccionario · O

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

### O(1)

También: tiempo constante, constante

Coste constante: la operación tarda lo mismo tenga la colección 10 o 10 millones de elementos. Ejemplo: acceder a un array por índice o buscar en un hash map (de media).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*O(1) amortizado* → [Coste amortizado](C.md#coste-amortizado)

### O(2ⁿ)

También: exponencial, tiempo exponencial

Coste exponencial: cada elemento extra duplica el trabajo. Aparece en recursión que se llama dos veces por nivel sin memoización o al generar todos los subconjuntos; solo es viable con n muy pequeño.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### O(log n)

También: logarítmica, tiempo logarítmico

Coste logarítmico: cada paso descarta una fracción de los datos, así que duplicar la entrada solo añade un paso. Ejemplo: búsqueda binaria o buscar en un árbol balanceado.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### O(n log n)

También: linealítmica

Coste típico de ordenar bien por comparación (merge sort, Timsort). Crece algo más rápido que lineal, pero sigue siendo manejable con millones de elementos.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### O(n)

También: lineal, tiempo lineal

Coste lineal: el trabajo crece en proporción a la entrada. Ejemplo: recorrer una lista una vez para sumar sus elementos.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### O(n²)

También: cuadrática, tiempo cuadrático

Coste cuadrático: con el doble de datos, cuatro veces más trabajo. Suele venir de un bucle dentro de otro sobre la misma colección; con un millón de elementos son 10¹² operaciones.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md)

### O(V + E)

Coste lineal en el tamaño del grafo: V es el número de vértices (nodos) y E el de aristas. Es lo que cuestan BFS y DFS.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### OA

*Online assessment* · También: prueba técnica online, prueba técnica

Ejercicio de programación cronometrado en una plataforma web, corregido con tests automáticos. Suele ser el primer filtro técnico y el más afectado por la IA, porque los problemas conocidos se resuelven en segundos.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### OAuth 2.0

También: OAuth, OAuth 2

Protocolo de autorización delegada: permite que una app actúe en tu nombre ante otra (leer tu calendario) sin conocer tu contraseña, mediante access tokens.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### OAuth 2.1

Borrador del IETF que consolida las buenas prácticas de OAuth: Authorization Code con PKCE obligatorio y sin los flujos implicit ni password. A finales de 2026 aún no es RFC.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Object.groupBy

Función reciente de JavaScript que agrupa los elementos de una lista en un objeto según una función.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*Object.hasOwn* → [Cadena de prototipos](C.md#cadena-de-prototipos)

*objetivo del producto* → [Product Goal](P.md#product-goal)

*objetivo del sprint* → [Sprint Goal](S.md#sprint-goal)

*objetivo táctil* → [Tamaño mínimo de objetivo](T.md#tamaño-mínimo-de-objetivo)

*objeto dios* → [God class](G.md#god-class)

*objeto valor* → [Value object](V.md#value-object)

### Objetos de Git

También: blob, tree, tag anotado

Los cuatro tipos de objeto que guarda Git: blob (contenido de un fichero), tree (un directorio: nombres que apuntan a blobs y otros trees), commit (una instantánea) y tag anotado (una etiqueta con mensaje).

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Observabilidad

También: observability, observabilidad distribuida, logs, métricas, paneles de métricas, dashboards, monitorización

Capacidad de entender qué pasa dentro de un sistema en producción a partir de lo que emite: logs (registros de eventos), métricas (números en el tiempo, vistos en paneles) y trazas. Con ellas detectas y diagnosticas fallos.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Observability-Driven Development

También: desarrollo guiado por observabilidad

Práctica impulsada por Charity Majors: antes de programar te preguntas cómo sabrás que funciona en producción, instrumentas el código para responderlo y miras la telemetría tras desplegar.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Observer

También: observador, patrón observer

Patrón en el que un objeto avisa a una lista de interesados cuando cambia su estado, sin saber qué hacen con el aviso. Es la semilla de la arquitectura orientada a eventos.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*obsesión por los primitivos* → [Primitive Obsession](P.md#primitive-obsession)

### Obsesión por primitivos

También: primitive obsession

Antipatrón de representarlo todo con tipos básicos (`string`, `number`) en vez de tipos de dominio como `Money` o `Email`. Permite errores como pasar un email sin validar o mezclar monedas.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*obsolescencia* → [Deprecación](D.md#deprecación)

*obsoleto* → [Deprecado](D.md#deprecado)

### ODD

*Observability-Driven Development u Outcome-Driven Development* · También: Observability-Driven Development, Outcome-Driven Development

Sigla ambigua: puede ser Observability-Driven Development (diseñar pensando en qué logs, métricas y trazas necesitarás en producción) u Outcome-Driven Development (guiar el trabajo por resultados medibles de negocio). Si alguien la usa, pregunta cuál.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*oferta pública inicial* → [Salida a bolsa](S.md#salida-a-bolsa)

### Off-by-one

También: error por uno, off by one

Error en el que un bucle o índice se pasa o se queda corto por una posición, como usar < donde tocaba <=. Muy típico en búsquedas binarias y rangos.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

### Offset

También: paginación con OFFSET

Cláusula de SQL que se salta N filas. Con valores grandes es lenta porque la base de datos lee y descarta todas esas filas; se prefiere paginar por cursor.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Ofuscar

También: ofuscación

Hacer que un identificador no revele su orden o su valor real (por ejemplo, mezclando un contador secuencial) para que nadie pueda enumerar todos los recursos.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### OIDC

*OpenID Connect* · También: Iniciar sesión con Google

Protocolo de identidad sobre OAuth 2.0. En CI/CD permite que un pipeline demuestre quién es ante la nube o npm y obtenga credenciales temporales, sin guardar claves como secretos.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

### OKLCH

También: oklch()

Espacio de color perceptual definido por luminosidad, croma e intensidad de tono (L, C, H). Cambiar la luminosidad da resultados más predecibles que en RGB; Tailwind v4 lo usa para su paleta.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### OKR

*Objectives and Key Results* · También: OKRs

Sistema de objetivos en el que cada objetivo cualitativo se acompaña de resultados clave medibles.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

*olor a código* → [Code smell](C.md#code-smell)

*Omit* → [Tipos utilitarios](T.md#tipos-utilitarios)

### ON CONFLICT DO NOTHING

También: upsert

Cláusula de Postgres para `INSERT` que ignora la fila si choca con una restricción única, en lugar de dar error. Es una forma sencilla de hacer inserciones idempotentes.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### ON DELETE

También: ON DELETE CASCADE

Cláusula de una clave foránea que dice qué hacer cuando se borra la fila referenciada: impedirlo, borrar también las dependientes (`CASCADE`) o poner `NULL`.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

### On-call

También: estar de guardia, guardias

Turno en el que una persona es responsable de responder a las alertas de un servicio en un tiempo máximo. Para ser sostenible necesita pocas alertas, todas accionables, y runbooks.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### On-CPU

También: off-CPU

Tiempo on-CPU es el que el código pasa calculando; off-CPU, el que pasa esperando (red, disco, locks). Un servicio lento con la CPU baja está esperando, y un perfil de CPU no lo mostrará.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### On-premise

También: on-prem, en local

Infraestructura en servidores propios de la empresa, en su centro de datos, en lugar de en la nube pública.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### Onboarding

También: incorporación

Proceso de incorporación de una persona nueva a un equipo: accesos, entorno, documentación y primeras tareas.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · Los primeros 90 días en una empresa grande](../10-carrera-y-entrevistas/07-primeros-90-dias.md)

*onClick$* → [Qwik](Q.md#qwik)

*ONE* → [Nivel de consistencia (Cassandra)](N.md#nivel-de-consistencia-cassandra)

### One-liner

Comando de una sola línea, a menudo encadenando varios programas con tuberías, para resolver una tarea rápida.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

*one-on-one* → [1:1](0-9.md#11)

*one-way door* → [Decisiones reversibles e irreversibles](D.md#decisiones-reversibles-e-irreversibles)

### Onion Architecture

También: arquitectura cebolla, onion

Estilo de Jeffrey Palermo (2008) con capas concéntricas: modelo de dominio, servicios de dominio, servicios de aplicación e infraestructura fuera. Casi equivalente a clean; popular en .NET.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*online/offline* → [Presencia](P.md#presencia)

### onPrimary

También: on-primary, roles de color

Rol de color de Material para el contenido (texto, iconos) que va encima de `primary`. Los pares `x`/`on-x` se diseñan para cumplir contraste.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

*onRequest* → [Hook (Fastify)](H.md#hook-fastify)

### Onsite

También: on-site

Bloque final de entrevistas de un proceso de selección, tradicionalmente en la oficina (hoy a menudo en remoto), con varias rondas seguidas.

Aparece en: [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md)

### OOMKilled

*Out Of Memory Killed* · También: OOM, out of memory

Motivo de terminación de un contenedor que superó su límite de memoria y fue matado por el kernel.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### OOP

*Object-Oriented Programming* · También: POO, programación orientada a objetos, orientación a objetos

Estilo que organiza el código en objetos que agrupan datos y el comportamiento que opera sobre ellos. Sus ideas centrales son encapsulación, polimorfismo y herencia.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*OPA* → [Motor de políticas](M.md#motor-de-políticas)

*opacity* → [transform](T.md#transform)

### Opciones sobre acciones

También: stock options, opciones

Derecho a comprar acciones a un precio fijo (strike). Típicas de startups: solo valen si la empresa vale más que ese precio y hay forma de vender las acciones.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

*open addressing* → [Direccionamiento abierto](D.md#direccionamiento-abierto)

### Open Host Service

También: OHS

Patrón de context mapping en el que un contexto ofrece una API pública y estable para que otros se integren con él sin acuerdos uno a uno.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*Open Policy Agent* → [Motor de políticas](M.md#motor-de-políticas)

### Open source

También: código abierto, proyecto open source

Software cuyo código es público y que cualquiera puede leer, usar y mejorar. Contribuir a uno demuestra que sabes leer código ajeno y aceptar revisión.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

*open-weight* → [Modelos abiertos](M.md#modelos-abiertos)

### Open/Closed

*Open/Closed Principle* · También: OCP, principio abierto/cerrado

Principio de SOLID: el código debe estar abierto a extensión y cerrado a modificación. Añades un caso nuevo con una clase nueva en vez de tocar un switch que crece.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md)

### OpenAI Codex

También: Codex, Codex cloud, Codex CLI

Agente de programación de OpenAI con una CLI de código abierto, integración con el IDE y tareas en la nube que corren en contenedores aislados.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### OpenAPI

También: Swagger, openapi.yaml, OAS

Especificación en YAML o JSON que describe una API HTTP: rutas, parámetros, cuerpos, respuestas y seguridad. Sirve para generar documentación, clientes, mocks y validaciones. Versión vigente: 3.2.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### OpenFeature

Estándar abierto de la CNCF que define una API común para feature flags, de modo que puedas cambiar de proveedor sin reescribir el código.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*OpenFGA* → [Motor de políticas](M.md#motor-de-políticas)

*openid-client* → [Auth.js](A.md#authjs)

### OpenSearch

Fork de Elasticsearch creado en 2021, gestionado desde 2024 por la OpenSearch Software Foundation (Linux Foundation). Incluye búsqueda de texto completo y vectorial (k-NN).

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [06 · System design](../06-system-design/README.md)

### OpenSLO

También: Sloth

OpenSLO es una especificación abierta para definir SLOs como código; Sloth es una herramienta que genera reglas de Prometheus a partir de definiciones de SLO.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

### OpenSpec

Framework ligero y open source de SDD que trabaja con deltas: cada cambio es una propuesta contra una spec persistente y se archiva al aplicarla. Es spec-anchored.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### OpenSSF Scorecard

También: Scorecard

Herramienta de la Open Source Security Foundation que puntúa automáticamente las prácticas de seguridad de un proyecto open source (revisiones, CI, firmas) antes de adoptarlo.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### OpenTelemetry

También: OTel

Estándar abierto de la CNCF para instrumentar código y emitir trazas, métricas y logs: APIs, SDKs, el protocolo OTLP y un Collector. Instrumentas una vez y eliges el backend en configuración.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

### OpenTelemetry Collector

También: Collector, otel-collector

Servicio de OpenTelemetry que recibe telemetría, la procesa (filtra, muestrea, enriquece) y la reenvía a uno o varios backends.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### OpenTofu

Fork open source de Terraform (licencia MPL), creado en 2023 cuando HashiCorp cambió Terraform a una licencia no libre. Es casi intercambiable a nivel de código.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*operación atómica* → [Atomicidad](A.md#atomicidad)

*operaciones atómicas* → [AtomicInteger](A.md#atomicinteger)

*operador !* → [Non-null assertion](N.md#non-null-assertion)

*operador ??* → [Nullish coalescing](N.md#nullish-coalescing)

### Operador de Kubernetes

También: operator, operador

Programa que extiende Kubernetes para gestionar una aplicación compleja (una base de datos, por ejemplo) automatizando lo que haría un administrador: instalar, hacer backups, actualizar.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*operador in* → [Cadena de prototipos](C.md#cadena-de-prototipos)

*opinionated* → [Baterías incluidas](B.md#baterías-incluidas)

### opossum

Librería de circuit breaker para Node.js.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Ops toggle

También: ops toggles, kill switch

Tipo de feature flag para apagar rápidamente algo costoso o problemático durante un incidente; a menudo se le llama kill switch.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*Opsgenie* → [PagerDuty](P.md#pagerduty)

*optimistic locking* → [Control optimista](C.md#control-optimista)

*optimizador de consultas* → [Planificador](P.md#planificador)

### Optional

También: Optional<T>, Optional[T]

Tipo contenedor que hace explícito que un valor puede faltar (`Optional<T>` en Java, `Optional[T]` en Python), en vez de usar `null` sin avisar.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Optional chaining

También: ?., encadenamiento opcional

Operador `?.` de JavaScript: `a?.b` devuelve `undefined` en vez de fallar si `a` es `null` o `undefined`. Puede esconder un caso que nadie pensó.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*OPTIONS* → [Método HTTP](M.md#método-http)

*OPTIONS preflight* → [Preflight](P.md#preflight)

### Orchestrator-workers

También: orquestador-trabajadores

Patrón con LLM en el que un modelo orquestador decide dinámicamente qué subtareas hacen falta, las reparte a otros (workers) y combina sus resultados.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*orden causal* → [Consistencia causal](C.md#consistencia-causal)

### Orden de foco

También: focus order

Secuencia en que los elementos reciben el foco al pulsar Tab. Debe seguir el orden lógico de lectura, que normalmente es el orden del DOM.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### Orden topológico

También: topological sort, ordenación topológica

Orden de los nodos de un grafo dirigido en el que cada nodo aparece antes que los que dependen de él. Sirve para decidir en qué orden instalar paquetes o ejecutar tareas; si no existe, hay un ciclo.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### Ordenación

También: sorting, ordenar, algoritmo de ordenación

Poner los elementos de una colección en orden. Los algoritmos eficientes por comparación son O(n log n); ordenar primero facilita muchas soluciones (dos punteros, fusionar intervalos).

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Ordenación estable

También: estable, stable sort

Ordenación que mantiene el orden relativo de los elementos iguales. Importa cuando ordenas por un campo tras haber ordenado por otro.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*ordenación por conteo* → [Counting sort](C.md#counting-sort)

*ordenación por mezcla* → [Merge sort](M.md#merge-sort)

*ordenación por relevancia* → [Ranking](R.md#ranking)

*ordenación rápida* → [Quicksort](Q.md#quicksort)

### ORDER BY

Cláusula de SQL que ordena el resultado de una consulta. Si hay un índice sobre esas columnas, la base de datos puede devolver las filas ya ordenadas sin ordenar en memoria.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*organismos* → [Atomic design](A.md#atomic-design)

*origen* → [Same-origin policy](S.md#same-origin-policy)

### Orleans

También: Grain, actores virtuales

Framework .NET de actores virtuales (grains): el runtime los activa en algún nodo del clúster cuando reciben un mensaje y los desactiva si están inactivos.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · System design](../06-system-design/README.md)

### ORM

*Object-Relational Mapping* · También: mapeador objeto-relacional, raw(), literal()

Librería que mapea tablas de base de datos a objetos del lenguaje y genera el SQL por ti (Prisma, SQLAlchemy, ActiveRecord). Sus métodos raw() con datos de la petición reabren la inyección; también causan consultas N+1.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### Orquestación

También: orchestration, orquestador, orchestrator

Sistema que despliega, escala, reinicia y conecta contenedores en un conjunto de máquinas de forma automática. Kubernetes es el más conocido; ECS o Nomad son alternativas.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*Oso* → [Motor de políticas](M.md#motor-de-políticas)

### OSS-Fuzz

Servicio gratuito de Google que ejecuta fuzzing continuo sobre proyectos open source importantes y reporta los fallos a sus mantenedores.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### OSV

*Open Source Vulnerabilities* · También: OSV-Scanner

Base de datos abierta de vulnerabilidades en paquetes open source, impulsada por Google. OSV-Scanner cruza tus dependencias con ella.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### OTLP

*OpenTelemetry Protocol*

Protocolo de OpenTelemetry para enviar trazas, métricas y logs desde las aplicaciones al Collector o a un backend.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

*OTP* → [Erlang/OTP](E.md#erlangotp)

*out of scope* → [Cambio fuera del alcance](C.md#cambio-fuera-del-alcance)

### Outbound

También: contacto outbound

Cuando es el recruiter quien te contacta a ti, en lugar de ser tú quien se postula. Tiene más tasa de éxito porque alguien ya decidió que encajas.

Aparece en: [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md)

*outbox* → [Transactional outbox](T.md#transactional-outbox)

*outbox transaccional* → [Transactional outbox](T.md#transactional-outbox)

### Outcome over output

También: outcome, output, resultados sobre entregables

Principio de valorar el resultado (outcome: cambio medible en usuarios o negocio) por encima del entregable (output: funcionalidades, puntos, líneas de código).

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

### Outcome-Driven Development

También: desarrollo guiado por resultados

Orientar el trabajo a resultados medibles en usuarios o negocio (menos tickets de soporte, más conversión) en vez de a la cantidad de funcionalidades entregadas.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Outcome-Driven Innovation

También: ODI

Método de investigación de producto basado en los "trabajos" que el cliente quiere resolver. No es lo mismo que Outcome-Driven Development.

Aparece en: [05 · "ODD" y Eval-Driven Development](../05-metodologias/05-odd-y-eval-driven.md)

### Outlier detection

También: detección de valores atípicos, detección de anomalías

Función de proxies como Envoy que expulsa temporalmente del balanceo a las instancias que devuelven demasiados errores; es un circuit breaker a nivel de red.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### outline

También: outline: none

Propiedad CSS que dibuja el contorno de foco por defecto. Quitarla con `outline: none` sin poner otro indicador deja la aplicación inutilizable con teclado.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### Output styles

También: modo de aprendizaje, modo explicativo

Función de Claude Code que cambia cómo responde el agente, con modos explicativo o de aprendizaje que te hacen razonar en vez de darte todo hecho.

Aparece en: [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

*outputReferences* → [Style Dictionary](S.md#style-dictionary)

*over-engineering* → [Sobreingeniería](S.md#sobreingeniería)

*over-mocking* → [Sobremockear](S.md#sobremockear)

*overengineering* → [Sobreingeniería](S.md#sobreingeniería)

*overflow* → [Desbordamiento de enteros](D.md#desbordamiento-de-enteros)

### Override

También: overrides, sobrescritura

Estilo o código que sobrescribe lo que trae el design system en un producto concreto. Muchos overrides indican que el sistema no cubre casos reales.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

### OWASP

*Open Worldwide Application Security Project* · También: OWASP Top 10, OWASP API Security Top 10, Cheat Sheet, Top 10:2025, OWASP Top 10:2025

Lista de OWASP con las diez categorías de riesgo más importantes en aplicaciones web. La edición vigente es la de 2025, que añade fallos de cadena de suministro y de manejo de condiciones excepcionales.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### OWASP API Security Top 10

También: API Security Top 10, API Top 10

Lista de OWASP con los diez riesgos principales en APIs; la edición vigente es la de 2023. Encabezan BOLA, autenticación rota y BOPLA.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### OWASP Cheat Sheet Series

También: Cheat Sheets, cheat sheet

Colección de guías prácticas y cortas de OWASP para prevenir cada tipo de fallo de seguridad, desde autenticación hasta Docker.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### OWASP Dependency-Check

También: Dependency-Check

Herramienta open source de OWASP para SCA: detecta dependencias con vulnerabilidades conocidas.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### OWASP Top 10 for Agentic Applications

También: Top 10 agéntico, ASI

Lista de OWASP (diciembre de 2025, identificadores ASI) con los riesgos propios de agentes con herramientas, memoria y autonomía, como el secuestro del objetivo o la cadena de suministro agéntica.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### OWASP Top 10 for LLM Applications

También: OWASP LLM Top 10, LLM01-LLM10, LLM Top 10

Lista de OWASP con los riesgos de seguridad más importantes de las aplicaciones que usan modelos de lenguaje, como la inyección de prompts o confiar demasiado en su salida.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md), [08 · Ingeniería de software con agentes de IA](../08-ingenieria-con-ia/README.md)

*OWASP ZAP* → [ZAP](Z.md#zap)

*owner node* → [Nodo propietario](N.md#nodo-propietario)

*OWNERS* → [Catálogo de servicios](C.md#catálogo-de-servicios)

### Ownership

También: propiedad (Rust), propiedad en Rust, préstamo, borrow checker, sentido de propiedad

Actitud de hacerte responsable de un problema o sistema de principio a fin, incluido lo que no te asignaron, sin culpar a otros. Es una señal que se busca mucho en behavioral.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
