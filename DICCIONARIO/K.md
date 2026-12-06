# Diccionario · K

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*k mejores* → [Top K](T.md#top-k)

### k-NN

*k-Nearest Neighbors* · También: k nearest neighbors, vecinos más cercanos

Búsqueda de los k elementos más cercanos a uno dado; en bases vectoriales, los k embeddings más parecidos a la consulta.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### k6

También: Grafana k6

Herramienta open source de Grafana para pruebas de carga. Los escenarios se escriben en JavaScript y los umbrales (thresholds) hacen fallar la prueba si, por ejemplo, el p95 supera 500 ms.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Kafka

También: Apache Kafka

Plataforma de streaming distribuida: guarda eventos en orden dentro de particiones y permite que varios grupos de consumidores los lean y relean. Desde la versión 4.0 funciona solo con KRaft, sin ZooKeeper.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Kafka Streams

Librería de Java para procesar flujos de datos que leen y escriben en Kafka.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*Kahn* → [Algoritmo de Kahn](A.md#algoritmo-de-kahn)

### Kamal

Herramienta de 37signals para desplegar contenedores en servidores propios por SSH, sin orquestador, con despliegues sin cortes.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### Kanban

Método para gestionar y mejorar el flujo de trabajo: visualizarlo en un tablero, limitar el trabajo en curso (WIP) y mejorar con métricas de flujo. No tiene sprints ni roles obligatorios.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Kata

También: katas

Ejercicio de programación pequeño que se repite para practicar una técnica, como en las artes marciales.

Aparece en: [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

### Kayenta

Herramienta open source de Netflix y Google para análisis estadístico automático de canaries.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

### Keep-alive

También: conexión persistente

Reutilizar una conexión TCP para varias peticiones en lugar de abrir una nueva cada vez, ahorrando el coste del handshake.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

### Kernel

También: núcleo del sistema operativo, núcleo

Parte central del sistema operativo que controla el hardware, la memoria, los procesos y los ficheros. Los programas le piden cosas mediante llamadas al sistema (syscalls).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*kernel mode* → [Modo kernel](M.md#modo-kernel)

### Key splitting

También: contadores fragmentados, sharded counters, dividir la clave

Dividir una clave caliente en varias subclaves (`likes:post123:0..15`) para repartir las escrituras, y sumarlas al leer.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*key versioning* → [Versionado de claves](V.md#versionado-de-claves)

*key-value* → [Clave-valor](C.md#clave-valor)

*Keycloak* → [Proveedor de identidad](P.md#proveedor-de-identidad)

### keyof

Operador de TypeScript que da la unión de las claves de un tipo: `keyof User` es `"id" | "name" | ...`.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*keyset* → [Paginación por cursor](P.md#paginación-por-cursor)

*keyset pagination* → [Paginación por cursor](P.md#paginación-por-cursor)

*kill* → [Señal](S.md#señal)

### Kill switch

También: kill switches, botón de apagado, interruptor de emergencia

Feature flag operacional y de larga vida que permite apagar una funcionalidad al instante en producción si da problemas.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

### Kinesis

También: Amazon Kinesis

Servicio de streams de datos en tiempo real de AWS, parecido a Kafka.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### KIP

*Kafka Improvement Proposal*

Documento formal con el que se propone y discute un cambio en Kafka, identificado por número (por ejemplo, KIP-932).

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

*KIP-932* → [Share groups](S.md#share-groups)

### Kiro

También: AWS Kiro

Entorno de desarrollo con IA de AWS que estructura el trabajo en spec-driven development: requisitos, diseño y tareas antes del código. Guarda las specs en la carpeta .kiro/.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md)

*.kiro/steering* → [Steering](S.md#steering)

### KISS

*Keep It Simple, Stupid* · También: Keep It Simple

Principio: la solución más simple que funciona suele ser la mejor. Frena el sobrediseño.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*kit de UI* → [UI kit](U.md#ui-kit)

### KMS

*Key Management Service* · También: clave maestra

Servicio del proveedor cloud que guarda claves maestras y cifra o descifra con ellas sin que la clave salga nunca del servicio.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

*Knex* → [Query builder](Q.md#query-builder)

### Koa

Framework web de Node.js de los creadores de Express, con middleware basado en async/await.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

### Kong

API gateway de código abierto basado en NGINX, con plugins de autenticación, rate limiting y métricas.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Kotlin

Lenguaje moderno que corre en la JVM y es compatible con Java, con tipos anulables (`T?`) que obligan a tratar el `null`. Es el estándar en Android.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

### !! (Kotlin)

También: not-null assertion

Operador de Kotlin que afirma que un valor no es `null` y lanza una excepción si lo es. Equivale al `!` de TypeScript.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### KRaft

*Kafka Raft*

Mecanismo de consenso interno de Kafka, basado en Raft, que gestiona los metadatos del clúster. Sustituyó a ZooKeeper, eliminado en Kafka 4.0.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

### kubectl

También: kubectl describe, kubectl logs

Herramienta de línea de comandos para manejar un clúster de Kubernetes. describe muestra eventos y estado de un recurso; logs --previous, los logs del contenedor que se cayó.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### kubectl rollout undo

Comando de Kubernetes que revierte un Deployment a su revisión anterior.

Aparece en: [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

### Kubernetes

También: K8s, pod, CronJob

Orquestador de contenedores: le declaras en YAML el estado deseado (cuántas réplicas, qué imagen, qué red) y sus controladores trabajan sin parar para que la realidad coincida. Potente, pero con mucho coste operativo.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

### Kubernetes gestionado

También: EKS, GKE, AKS

Kubernetes ofrecido como servicio por un proveedor cloud, que gestiona el plano de control: EKS (AWS), GKE (Google) y AKS (Azure).

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### KurrentDB

También: EventStoreDB

Base de datos especializada en event sourcing, antes llamada EventStoreDB.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### ky

También: sindresorhus/ky

Cliente HTTP pequeño para TypeScript construido sobre `fetch`, con reintentos y hooks.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

*Kyber* → [ML-KEM](M.md#ml-kem)

*Kysely* → [Query builder](Q.md#query-builder)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
