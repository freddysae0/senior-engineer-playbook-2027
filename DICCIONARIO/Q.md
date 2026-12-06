# Diccionario · Q

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

### QA

*Quality Assurance*

Aseguramiento de la calidad; por extensión, las personas o el equipo que prueban el software antes de lanzarlo.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### QPS

*Queries Per Second* · También: peticiones por segundo

Número de peticiones o consultas por segundo que recibe un sistema. Es la unidad básica para dimensionar: 1 millón de peticiones al día son unos 12 QPS de media.

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [06 · System design](../06-system-design/README.md)

### Quadtree

También: árbol cuaternario

Árbol que divide el mapa en cuatro cuadrantes de forma recursiva, subdividiendo más donde hay más densidad de puntos (el centro de una ciudad).

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*quality attributes* → [Atributos de calidad](A.md#atributos-de-calidad)

*quality scenario* → [Escenario de calidad](E.md#escenario-de-calidad)

*quantifier* → [Cuantificador](C.md#cuantificador)

*quarantine* → [Cuarentena de tests](C.md#cuarentena-de-tests)

### Query builder

También: Knex, Kysely

Librería que te deja componer consultas SQL con código y tipos, más cerca del SQL que un ORM. Ejemplos: Knex, Kysely.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*query params* → [Estado en la URL](E.md#estado-en-la-url)

*query plan* → [EXPLAIN](E.md#explain)

*query planner* → [Planificador](P.md#planificador)

*queryKey* → [TanStack Query](T.md#tanstack-query)

### $queryRawUnsafe

También: raw(), SQL raw

Métodos de los ORM para ejecutar SQL a mano. Si interpolas datos del usuario en el texto, vuelves a ser vulnerable a inyección.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

*queue* → [Cola de mensajes](C.md#cola-de-mensajes)

*queueMicrotask* → [Microtarea](M.md#microtarea)

*Queues for Kafka* → [Share groups](S.md#share-groups)

### QUIC

Protocolo de transporte sobre UDP con TLS 1.3 integrado y flujos independientes. Conecta más rápido que TCP, evita el head-of-line blocking y sobrevive a cambios de red; es la base de HTTP/3.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · HTTP](../03-backend/02-http.md)

### Quicksort

También: ordenación rápida

Algoritmo que elige un pivote, separa menores y mayores y ordena cada parte. Es en el sitio y muy rápido en la práctica, pero su peor caso es O(n²); un pivote aleatorio lo hace improbable.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*quitar los tipos* → [Type stripping](T.md#type-stripping)

### Quórum

También: W + R > N

En un sistema con N réplicas, una escritura se confirma cuando la aceptan W nodos y una lectura consulta R. Si W + R > N, cada lectura toca al menos un nodo con la última escritura.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

*quórum laxo* → [Sloppy quorum](S.md#sloppy-quorum)

### Quorum queues

También: colas de quórum

Tipo de cola de RabbitMQ replicada entre varios nodos con Raft, que no pierde mensajes si cae un nodo. Es la opción recomendada para datos importantes.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Qwik

También: component$, onClick$

Framework basado en resumability. El sufijo `$` en funciones (`component$`, `onClick$`) marca puntos de carga diferida.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
