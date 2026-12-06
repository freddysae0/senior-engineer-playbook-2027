# Diccionario · C

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

### C4

También: modelo C4, C4 model

Forma de Simon Brown de dibujar la arquitectura en cuatro niveles de zoom: contexto, contenedores, componentes y código. Cada elemento lleva nombre, tecnología y responsabilidad.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*C4-PlantUML* → [PlantUML](P.md#plantuml)

*CA* → [Autoridad de certificación](A.md#autoridad-de-certificación)

### Cabecera HTTP

También: header, cabeceras, X-Forwarded-For, X-Forwarded-Proto, Host, headers, HTTP header

Metadato que acompaña a una petición o respuesta HTTP. Tras un proxy, `X-Forwarded-For` y `X-Forwarded-Proto` llevan la IP y el protocolo originales del cliente.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · HTTP](../03-backend/02-http.md), [03 · Caché](../03-backend/09-cache.md)

*cabecera Location* → [Location](L.md#location)

### Cabeceras RateLimit

También: X-RateLimit-*, RateLimit-*

Cabeceras HTTP con las que una API informa al cliente de su límite, cuántas peticiones le quedan y cuándo se reinicia el contador.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Caché

También: cachear, cacheo, caching, cachés

Copia rápida del resultado de una operación cara, guardada cerca de quien la pide. Hay capas: navegador, CDN, gateway, caché distribuida, memoria del proceso y la propia base de datos.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · HTTP](../03-backend/02-http.md)

*@cache* → [@lru_cache](L.md#lru_cache)

*Cache Components* → ['use cache'](U.md#use-cache)

### Caché de CPU

También: L1, L2, L3, caché L1

Memorias pequeñas y muy rápidas dentro del procesador (L1, L2, L3, cada una mayor y más lenta) que guardan copias de los datos de la RAM usados recientemente.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Caché de páginas

También: page cache

Memoria RAM que el kernel usa para guardar partes de ficheros leídos o escritos recientemente, para no ir al disco cada vez.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Caché de prompt

También: prompt caching, caché de prefijos

Función de los proveedores de LLM que reutiliza el procesamiento del principio común de varias peticiones (instrucciones, documentos). Abarata y acelera las llamadas, pero cualquier cambio en ese prefijo la invalida.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

*caché de prompts* → [Prompt caching](P.md#prompt-caching)

### Caché fría

También: cold cache, calentar la caché, cache warming

Caché vacía (recién arrancada o reiniciada), que no tiene aciertos y deja pasar toda la carga a la base de datos. Calentarla es rellenarla antes de enviarle tráfico.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Cache hit

También: hit, cache miss, miss

Hit: el dato estaba en la caché. Miss: no estaba y hay que ir a la fuente original.

Aparece en: [03 · Caché](../03-backend/09-cache.md)

*cache invalidation* → [Invalidación de caché](I.md#invalidación-de-caché)

*cache line* → [Línea de caché](L.md#línea-de-caché)

### Caché LRU

*Least Recently Used* · También: LRU

Caché de tamaño limitado que, cuando se llena, expulsa el elemento usado hace más tiempo. Se implementa con un hash map más una lista doblemente enlazada para que todo sea O(1).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

*cache miss* → [Fallo de caché](F.md#fallo-de-caché)

### Caché semántica

También: semantic cache, semantic caching

Caché que devuelve una respuesta guardada si llega una pregunta parecida (por similitud de embeddings sobre un umbral), sin llamar al modelo. Ahorra mucho, pero puede devolver respuestas equivocadas o de otro usuario.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [06 · System design](../06-system-design/README.md)

### Cache stampede

También: thundering herd, dog-piling, stampede, estampida de caché

Cuando expira una clave muy popular y cientos de peticiones intentan recalcularla a la vez, golpeando la base de datos. Se evita con coalescing, locks, refresco anticipado o TTL con jitter.

Aparece en: [03 · Caché](../03-backend/09-cache.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Cache-aside

También: lazy loading (caché), lazy loading

Estrategia de caché en la que la app mira primero en caché y, si no está, lee de la base de datos y lo guarda. Es la más común; puede servir datos viejos hasta que caduquen.

Aparece en: [03 · Caché](../03-backend/09-cache.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · System design](../06-system-design/README.md)

### Cache-Control

También: max-age, s-maxage, private, no-store, immutable

Cabecera que dice quién puede cachear una respuesta y cuánto tiempo: `max-age` (segundos), `s-maxage` (cachés compartidas), `private` (solo el navegador), `no-store` (nunca), `immutable` (no cambiará).

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Caché](../03-backend/09-cache.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### cache_control

Marca de la API de Anthropic que indica hasta qué punto del prompt se debe cachear el prefijo para prompt caching.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Caddy

También: Caddyfile

Servidor web y reverse proxy que obtiene y renueva certificados TLS automáticamente. Se configura con un fichero `Caddyfile`.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

*cadena de mensajes* → [Message Chains](M.md#message-chains)

### Cadena de prototipos

También: prototype chain, operador in, Object.hasOwn

Mecanismo de herencia de JavaScript. El operador `in` la recorre, así que `'constructor' in obj` es verdadero; `Object.hasOwn` solo mira las propiedades propias del objeto.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*cadena de suministro* → [Supply chain](S.md#supply-chain)

*cadena de suministro agéntica* → [Agentic Supply Chain](A.md#agentic-supply-chain)

*caducidad* → [TTL](T.md#ttl)

### Caída en cascada

También: cascading failure, fallo en cascada

Cuando el fallo de un componente sobrecarga a otros, que también caen, y el problema se propaga por todo el sistema.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Cal.com

También: calcom

Plataforma open source de agendado de citas; un monorepo de producto real en TypeScript.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

*cálculo de servilleta* → [Estimación back-of-the-envelope](E.md#estimación-back-of-the-envelope)

*cálculos de servilleta* → [Estimaciones rápidas](E.md#estimaciones-rápidas)

*calendario de vesting* → [Vesting](V.md#vesting)

### Calentamiento

También: warm-up, calentar

Ejecutar el código varias veces antes de medir para que el JIT optimice y las cachés se llenen, y así medir el rendimiento estable.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

*call graph* → [Grafo de llamadas](G.md#grafo-de-llamadas)

### Call hierarchy

También: jerarquía de llamadas

Vista del editor que muestra quién llama a una función y a quién llama ella, en forma de árbol.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Callback

También: callbacks, función de retorno

Función que pasas a otra para que la llame más tarde, cuando termine algo. Un error lanzado en un callback fuera del flujo de la petición puede tumbar el proceso Node.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

*cambio de hora* → [Horario de verano](H.md#horario-de-verano)

*cambio divergente* → [Divergent Change](D.md#divergent-change)

### Cambio fuera del alcance

También: out of scope, fuera del alcance

Cambio en un PR que no tiene que ver con la tarea: relajar el compilador, tocar el CI, modificar tests existentes o reformatear archivos. Los agentes los hacen para "hacer pasar" algo.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

*cambio incompatible* → [Breaking change](B.md#breaking-change)

*cambio que rompe* → [Breaking change](B.md#breaking-change)

### Camino crítico

También: hot path, critical path

Parte del código que se ejecuta en cada petición o con más frecuencia, donde cualquier coste extra se multiplica.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Camino feliz

También: happy path

El flujo en el que todo sale bien: datos válidos, sin errores ni casos borde. Probar solo eso deja sin cubrir lo que suele fallar.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

### Camino triste

También: sad path, caminos tristes, unhappy path

Escenarios de error de un flujo: entradas vacías, permisos denegados, timeouts, límites. Lo contrario del camino feliz (happy path), donde todo va bien. Los tests generados suelen olvidarlos.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*caminos separados* → [Separate Ways](S.md#separate-ways)

### Campos de auditoría

También: created_at, updated_by

Columnas que registran quién y cuándo creó o modificó una fila (`created_at`, `updated_at`, `updated_by`).

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

### can-i-deploy

Comando de Pact que, antes de desplegar, consulta en el broker si esa versión es compatible con lo que hay en producción.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

### Canal

También: channel, canales

Mecanismo de Go (y otros lenguajes) para que hilos o goroutines se pasen datos entre sí, en lugar de compartir memoria protegida con locks.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### Canary

También: despliegue canario, canary release, canario, canaries

Estrategia que envía un porcentaje pequeño del tráfico real (1%, 5%) a la versión nueva, compara sus métricas con la vieja y va subiendo si todo va bien. Limita el daño a pocos usuarios.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

*candidatos falsos* → [Fraude con IA](F.md#fraude-con-ia)

### Canon TDD

Texto de Kent Beck (2023) que aclara qué es TDD: lista de tests, convertir uno en test real, hacerlo pasar, refactorizar y repetir. También enumera errores comunes, como copiar el valor obtenido como valor esperado.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Canvas

También: `<canvas>`

Elemento HTML `<canvas>` donde se dibuja con JavaScript píxel a píxel (gráficos, juegos). No usa CSS, por eso necesita los tokens como constantes JS.

Aparece en: [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md)

*CAP* → [Teorema CAP](T.md#teorema-cap)

### Capa

También: layer, capas de la imagen, capas

Cada nivel de una imagen de contenedor, creado por una instrucción del Dockerfile que cambia ficheros. Las capas se cachean y son inmutables: un secreto copiado en una capa sigue ahí aunque lo borres en la siguiente.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*capa 4* → [L4](L.md#l4)

### Capa 4 y capa 7

También: L4, L7, layer 4, layer 7

Niveles del modelo OSI en los que trabaja un balanceador. En capa 4 reparte conexiones TCP sin mirar el contenido; en capa 7 entiende HTTP y puede enrutar por ruta o cabecera.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### Capa 7

También: L7, capa de aplicación, balanceador L7

Capa de aplicación del modelo OSI (HTTP, por ejemplo). Un balanceador L7 entiende la petición y puede enrutar por ruta, cabecera o cookie, terminar TLS y reintentar.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · System design](../06-system-design/README.md)

*capa anticorrupción* → [Anti-corruption layer](A.md#anti-corruption-layer)

### Capa de abstracción

También: abstracción

Capa que oculta los detalles de lo que hay debajo tras una interfaz simple. Ejemplo: el servicio llama al repositorio sin saber si detrás hay Postgres, una API o un mock.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### Capa de servicio

También: servicio, service

Capa donde vive la lógica de negocio (calcular el total, reservar stock), separada del transporte HTTP y del acceso a datos.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

*capa de transporte* → [L4](L.md#l4)

*capability eval* → [Eval de capacidad](E.md#eval-de-capacidad)

*capability evals* → [Evals de capacidad](E.md#evals-de-capacidad)

*capas* → [Arquitectura en capas](A.md#arquitectura-en-capas)

*captura de referencia* → [Snapshot](S.md#snapshot)

*carácter visible* → [Grapheme cluster](G.md#grapheme-cluster)

*características de arquitectura* → [Atributos de calidad](A.md#atributos-de-calidad)

### Carbon

También: Carbon Design System, @carbon/react

Design system de código abierto de IBM, con implementaciones en React y Web Components. Destaca por sus cuatro temas generados desde los mismos tokens y por su orientación a aplicaciones empresariales densas en datos.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Cardinalidad

También: cardinality, alta cardinalidad

Número de combinaciones distintas de valores de etiquetas de una métrica; cada combinación es una serie temporal. Poner user_id o la URL completa como etiqueta puede crear millones de series y tumbar el sistema o la factura.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Career ladder

También: ladder, escalera de carrera, career framework, framework de carrera, matriz de carrera

Documento que describe qué se espera de un ingeniero en cada nivel (p. ej. IC1 a IC7 en Dropbox, E1 a E6 en CircleCI). Es la vara con la que te miden en entrevistas, evaluaciones y promociones.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### ^ (caret)

También: ^1.2.3, rango caret

Rango de versiones en gestores como npm: `^1.2.3` acepta cualquier `1.x.y` igual o superior, pero no la `2.0.0`, confiando en SemVer.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

*carga ansiosa* → [Eager loading](E.md#eager-loading)

### Carga cognitiva

También: cognitive load, memoria de trabajo

Cantidad de información que tienes que mantener en la cabeza a la vez para entender algo. Al leer código se reduce con notas, diagramas y preguntas concretas.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

*carga diferida* → [Lazy loading](L.md#lazy-loading)

*carga perezosa* → [Lazy loading](L.md#lazy-loading)

*carga útil* → [Payload](P.md#payload)

*Cargo.toml* → [Manifiesto](M.md#manifiesto)

### CARL

*Contexto, Acción, Resultado, Learning (aprendizaje)*

Variante de STAR-L que junta situación y tarea en una sola parte de contexto.

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md)

### Cascada

También: waterfall, cascade

Modelo de desarrollo en fases secuenciales (requisitos, diseño, implementación, pruebas) donde cada una termina antes de empezar la siguiente.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

### Cascade layers

También: @layer, capas de cascada

Agrupar estilos CSS en capas con prioridad explícita (`@layer reset, base, components, utilities;`). Una regla de una capa posterior gana a una anterior sin importar la especificidad, lo que evita `!important`.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*cascading failure* → [Fallo en cascada](F.md#fallo-en-cascada)

*caso base* → [Recursión](R.md#recursión)

### Caso de uso

También: use case, casos de uso, usecases

Operación concreta que el sistema ofrece a un usuario (crear pedido, cancelar pedido). En hexagonal y clean, cada uno suele ser una clase o archivo propio.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Caso límite

También: edge case, casos borde, casos límite

Situación en los extremos o poco habitual (lista vacía, valor justo en el límite, fecha imposible) donde el código suele fallar. Hay que cubrirlos en tests y specs.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md)

### Caso peor

También: peor caso, worst case, caso medio, average case

El caso peor es el coste máximo de un algoritmo con la entrada más desfavorable; el caso medio, el coste esperado con entradas típicas. Un hash map es O(1) de media pero O(n) en el peor caso.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### Cassandra

También: columnas anchas, wide column, Apache Cassandra

Base de datos wide-column distribuida y sin líder, de estilo Dynamo, diseñada para escrituras masivas y alta disponibilidad, con niveles de consistencia por consulta.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Catálogo de servicios

También: service catalog, OWNERS

Registro de los servicios de una organización con su equipo responsable, su rotación de guardia y su documentación.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

*catastrophic backtracking* → [Regex catastrófica](R.md#regex-catastrófica)

*catch* → [try/catch](T.md#trycatch)

### catch vacío

También: error silenciado, errores silenciados, swallowed exception

Bloque que captura una excepción y no hace nada con ella. El error desaparece sin dejar rastro y el programa sigue en un estado incorrecto.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

*catch {}* → [try/except: pass](T.md#tryexcept-pass)

*caudal* → [Throughput](T.md#throughput)

### Causa encadenada

También: Caused by, error.cause, excepciones encadenadas

Error que envuelve a otro que lo provocó. En Java aparece como `Caused by:`, en JS como `error.cause`; la causa raíz suele ser la última de la cadena.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md)

### Causa raíz

También: root cause, RCA, análisis de causa raíz

Razón de fondo por la que ocurrió un fallo, más allá del síntoma visible. En sistemas complejos suelen ser varias causas contribuyentes que se combinan.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md), [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md)

*CBOR* → [MessagePack](M.md#messagepack)

*CD* → [Entrega continua](E.md#entrega-continua)

### CDC

*Change Data Capture* · También: Debezium

Técnica que lee los cambios de una base de datos (normalmente de su log de transacciones) y los publica como eventos, para sincronizar otros sistemas como índices de búsqueda o cachés.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

*CDK* → [AWS CDK](A.md#aws-cdk)

### CDN

*Content Delivery Network* · También: servidores de borde, edge, red de distribución de contenidos

Red de servidores repartidos por el mundo que cachean tu contenido cerca del usuario. Reduce latencia, descarga tu servidor de origen y absorbe picos y ataques DDoS.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · HTTP](../03-backend/02-http.md), [03 · Caché](../03-backend/09-cache.md)

*celda* → [Arquitectura por celdas](A.md#arquitectura-por-celdas)

### Celery

También: Celery beat, RQ

Celery es el sistema de colas y workers más usado en Python; Celery beat le añade tareas programadas. RQ es una alternativa más simple sobre Redis.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

*cell* → [Arquitectura por celdas](A.md#arquitectura-por-celdas)

*cell-based architecture* → [Arquitectura por celdas](A.md#arquitectura-por-celdas)

*centralizado* → [Modelo centralizado, federado e híbrido](M.md#modelo-centralizado-federado-e-híbrido)

### Centro de datos

También: data center, datacenter, CPD

Edificio con miles de servidores y red propia donde se ejecutan los servicios en la nube. Una ida y vuelta dentro de él tarda en torno a 0,5 ms.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md)

*Cerbos* → [Motor de políticas](M.md#motor-de-políticas)

*cerebro dividido* → [Split brain](S.md#split-brain)

*cerrojo* → [Lock](L.md#lock)

### Certificado

También: certificado TLS, certificado digital, cadena de certificados

Documento digital que vincula un dominio con una clave pública, firmado por una autoridad de certificación. El cliente comprueba la cadena de firmas hasta una raíz de confianza, el nombre y la caducidad.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

*certificate authority* → [Autoridad de certificación](A.md#autoridad-de-certificación)

### cgroups

*Control groups*

Mecanismo del kernel de Linux que limita y mide cuánta CPU, memoria y E/S puede usar un grupo de procesos. Es lo que hace cumplir los límites de recursos de un contenedor.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*ChaCha20* → [AES](A.md#aes)

### Chain of Responsibility

También: cadena de responsabilidad

Patrón que pasa una petición por una cadena de manejadores; cada uno la procesa, la modifica o la pasa al siguiente. El middleware web es su forma más común.

Aparece en: [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

*chaining* → [Encadenamiento](E.md#encadenamiento)

### Chakra UI

También: Chakra

Librería de componentes React con estilos y theming. Alternativa a construir tu sistema sobre componentes headless.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

*change coupling* → [Acoplamiento temporal](A.md#acoplamiento-temporal)

### Change fail rate

También: tasa de fallos de cambios, tasa de fallo de cambios

Métrica DORA: porcentaje de despliegues que provocan un fallo en producción que requiere arreglo inmediato.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*change failure rate* → [Tasa de fallos de cambio](T.md#tasa-de-fallos-de-cambio)

### Change lead time

También: lead time, tiempo de entrega de cambios

Métrica DORA: tiempo desde que se hace commit de un cambio hasta que está en producción.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*changelist* → [PR](P.md#pr)

### CHANGELOG

También: registro de cambios, CHANGELOG.md

Archivo que lista, versión a versión, qué cambió en un paquete: novedades, correcciones y breaking changes. Changesets puede generarlo automáticamente.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Changesets

También: .changeset

Herramienta para versionar y publicar paquetes de un monorepo: cada PR añade un archivo que describe su cambio y el tipo de versión, y al publicar genera el changelog y sube las versiones.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

*characterization test* → [Test de caracterización](T.md#test-de-caracterización)

*characterization tests* → [Tests de caracterización](T.md#tests-de-caracterización)

*chart* → [Helm](H.md#helm)

*Cheat Sheet* → [OWASP](O.md#owasp)

*Cheat Sheets* → [OWASP Cheat Sheet Series](O.md#owasp-cheat-sheet-series)

### CHECK

También: restricción CHECK, CHECK constraint, NOT NULL, restricciones

Reglas que la base de datos impone a los datos: `CHECK (stock >= 0)`, `NOT NULL` (no vacío), `UNIQUE`. Son la última red de validación.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### Check-then-act

También: comprobar y luego actuar

Patrón con condición de carrera: leer un dato, decidir según él y escribir, sin bloqueo ni transacción. Dos peticiones a la vez pueden pasar la comprobación las dos.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*checked exception* → [Excepción checked](E.md#excepción-checked)

*checked exceptions* → [Excepción checked](E.md#excepción-checked)

*checkJs* → [skipLibCheck](S.md#skiplibcheck)

### Checkout

También: proceso de pago

El paso final de una compra online, donde el usuario confirma y paga. Métricas como el abandono en el checkout conectan el trabajo técnico con el negocio.

Aparece en: [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Los primeros 90 días en una empresa grande](../10-carrera-y-entrevistas/07-primeros-90-dias.md)

### Checkpoint

También: punto de control, puntos de control

Estado guardado en un punto del proceso para poder reanudar desde ahí tras un fallo.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*checks obligatorios* → [Protección de ramas](P.md#protección-de-ramas)

*Chesterton's fence* → [Valla de Chesterton](V.md#valla-de-chesterton)

### chi

También: go-chi, Gin

Router HTTP ligero e idiomático para Go, basado en middlewares. Se reconoce por `r.Get(`.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

*Chicago school* → [Escuela de Chicago](E.md#escuela-de-chicago)

*child_process.exec* → [Inyección de comandos](I.md#inyección-de-comandos)

*chmod* → [Permisos Unix](P.md#permisos-unix)

*chmod 777* → [Permisos Unix](P.md#permisos-unix)

*chore* → [feat](F.md#feat)

*chown* → [Permisos Unix](P.md#permisos-unix)

### Chromatic

Servicio en la nube de los mantenedores de Storybook que hace pruebas de regresión visual sobre cada historia, en varios navegadores y temas, con aprobación en el PR.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Chrome DevTools

También: DevTools

Herramientas de desarrollo integradas en Chrome: inspector, consola, red y debugger de JavaScript, también usable con Node.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Chunking

También: fragmentación, trocear documentos, chunks, trocear, trozos

Técnica mental de agrupar piezas de información en bloques con significado ("esto es un bucle de reintento") para recordar más con menos esfuerzo.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Chunking de ficheros

También: bloques, chunks, trocear

Dividir un fichero en bloques de tamaño fijo (Dropbox usa 4 MB) identificados por su hash, para subir solo los que cambian y deduplicar los repetidos.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### CI

*Continuous Integration* · También: integración continua, CI/CD, pipeline de CI, despliegue continuo

Práctica de integrar los cambios en la rama principal a menudo (al menos a diario), con un proceso automático que compila, pasa linters y tests en cada integración. Convierte 'funciona en mi máquina' en 'funciona en un entorno limpio'.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

### Ciclo

También: ciclos, detección de ciclos

Camino en un grafo que vuelve al nodo de partida. Un recorrido que no marca los nodos visitados entra en bucle infinito en cuanto encuentra uno.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*ciclo de dependencias* → [Dependencia circular](D.md#dependencia-circular)

*ciclo rojo-verde* → [Rojo-verde](R.md#rojo-verde)

*ciclos* → [Dependencias cíclicas](D.md#dependencias-cíclicas)

*ciclos de dependencias* → [Dependencias cíclicas](D.md#dependencias-cíclicas)

### Cierre

También: closure, cierres

Función que recuerda las variables del ámbito donde se creó, aunque se ejecute más tarde fuera de él.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*cierre limpio* → [Apagado limpio](A.md#apagado-limpio)

### Cifrado

También: encryption, cifrar, descifrar

Transformar datos para que solo quien tenga la clave pueda leerlos. Es reversible con la clave, a diferencia del hash; su objetivo es la confidencialidad.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### Cifrado a nivel de campo

También: field-level encryption, *_encrypted

Cifrar en la aplicación columnas concretas (un número de documento), para que ni quien lea la base de datos las vea en claro.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### Cifrado asimétrico

También: criptografía asimétrica, criptografía de clave pública

Criptografía con un par de claves, pública y privada (RSA, curvas elípticas). Sirve para acordar claves, cifrar para un destinatario y firmar. Es lenta, por eso se combina con la simétrica.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Cifrado de extremo a extremo

También: E2E, E2EE, end-to-end encryption

Cifrado en el que solo emisor y receptor tienen las claves; ni el servidor intermedio puede leer los mensajes.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

*cifrado de sobre* → [Envelope encryption](E.md#envelope-encryption)

### Cifrado en reposo

También: datos en reposo, encryption at rest

Cifrar los datos guardados (discos, copias, buckets). Protege si roban el disco, no si alguien entra en la aplicación o tiene credenciales de la base de datos.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### Cifrado en tránsito

También: encryption in transit

Cifrar los datos mientras viajan por la red, con TLS, también entre servicios internos y hacia la base de datos.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*cifrado envolvente* → [Envelope encryption](E.md#envelope-encryption)

### Cifrado simétrico

También: criptografía simétrica, symmetric encryption

Cifrado en el que la misma clave sirve para cifrar y descifrar (AES, ChaCha20). Es rápido, pero ambas partes deben compartir la clave de forma segura.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*cinco nueves* → [Nueves](N.md#nueves)

### CircleCI

Servicio de CI/CD en la nube, configurado con .circleci/config.yml.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

### Circuit breaker

También: cortocircuito, cortacircuitos, disyuntor

Interruptor entre tu servicio y una dependencia: si los fallos superan un umbral se abre y las llamadas fallan al instante; tras un tiempo pasa a semiabierto y prueba unas pocas; si van bien, se cierra.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Circuit breaker (Shape Up)

También: circuit breaker

Regla de Shape Up: si un proyecto no termina en su ciclo, por defecto no se alarga; se replantea. (No confundir con el patrón de resiliencia del mismo nombre.)

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

*cirugía de escopeta* → [Shotgun Surgery](S.md#shotgun-surgery)

### CISA

*Cybersecurity and Infrastructure Security Agency*

Agencia de ciberseguridad del gobierno de EE. UU. que publica alertas sobre ataques graves y guías como las de SBOM.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Citus

Extensión de Postgres que lo convierte en una base de datos distribuida con sharding.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*CL* → [PR](P.md#pr)

### CL pequeño

También: small CLs, PRs pequeños

Recomendación de Google de enviar cambios pequeños y enfocados, porque se revisan mejor y más rápido que uno enorme.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

### Claims

También: claim, sub, exp, iss, aud

Los campos de un JWT: `sub` (quién es el usuario), `exp` (cuándo caduca), `iss` (quién lo emitió), `aud` (para quién es). Hay que validarlos, no solo la firma.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### Clase base frágil

También: fragile base class

Problema de la herencia: un cambio en la clase base rompe subclases que dependían de sus detalles internos, a veces varios niveles más abajo.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md)

### Clase de bug

También: familia de bugs, clase de fallo

Familia de errores que comparten un mismo origen (un copia-pega, una suposición, un hueco en las herramientas). Tras arreglar un caso, el senior busca y cierra toda la clase.

Aparece en: [09 · SRE: fiabilidad, guardias e incidentes](../09-calidad-operaciones-seguridad/07-sre-e-incidentes.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Clase de caracteres

También: character class, clases de caracteres, [a-z], \d

En una regex, conjunto de caracteres aceptados en una posición, como `[a-z]` o `\d` (cualquier dígito).

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*clase grande* → [Large Class](L.md#large-class)

### Clases arbitrarias

También: arbitrary values, bg-[#1e40af]

En Tailwind, clases con valores literales entre corchetes (`bg-[#1e40af]`, `mt-[13px]`) que saltan el sistema de tokens. Son un valor mágico disfrazado.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### Clases utilitarias

También: utilidades, utility classes, utility-first

Clases CSS de propósito único que se combinan en el HTML (`flex`, `p-4`, `text-sm`). Es el enfoque de Tailwind.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

*clasicista* → [Escuela de Chicago](E.md#escuela-de-chicago)

*clasificación* → [Leaderboard](L.md#leaderboard)

### className

Prop de React para asignar clases CSS a un elemento. En componentes de sistema es una vía de escape: útil para layout, peligrosa si se usa para cambiar color o tipografía.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### Claude Code

También: Claude

Agente de programación de Anthropic que funciona en la terminal, el IDE, el escritorio y la web. Lee el repositorio, ejecuta comandos y edita archivos; se configura con CLAUDE.md, skills, subagentes, hooks, permisos y sandbox.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md)

### CLAUDE.md

Archivo Markdown que Claude Code carga al empezar cada sesión con lo que el agente necesita saber del proyecto: comandos, convenciones y trampas. Admite jerarquía: usuario, proyecto y subcarpetas.

Aparece en: [05 · Test-Driven Development (TDD)](../05-metodologias/02-tdd.md), [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

*cláusula WHERE* → [WHERE](W.md#where)

*clave caliente* → [Hot key](H.md#hot-key)

### Clave de acceso

También: access key, AKIA, claves de acceso

Credencial de larga vida para usar la API de una nube; en AWS empiezan por AKIA. Si se filtra da acceso hasta que se revoca, por eso se prefieren roles con credenciales temporales.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

*clave de API* → [API key](A.md#api-key)

### Clave de idempotencia

También: idempotency key, Idempotency-Key, idempotency keys

Identificador único que el cliente genera por operación y envía en la cabecera `Idempotency-Key`. El servidor guarda el resultado y, si recibe la misma clave otra vez, lo devuelve sin repetir la operación.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · HTTP](../03-backend/02-http.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

### Clave de partición

También: partition key, shard key

Campo que decide en qué partición va cada dato. Debe repartir la carga de forma uniforme y coincidir con la consulta principal (por ejemplo, `user_id`).

Aparece en: [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Clave foránea

También: foreign key, FK, claves foráneas

Columna que apunta a la clave de otra tabla (por ejemplo, `order.user_id`) y obliga a que esa fila exista. `ON DELETE` define qué pasa al borrar la fila referenciada.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

*clave maestra* → [KMS](K.md#kms)

### Clave natural

También: natural key

Identificador que ya existe en los propios datos (un email, un número de factura) en lugar de un ID generado por el sistema.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### Clave primaria

También: primary key, PK

Campo (o conjunto de campos) que identifica de forma única cada fila de una tabla.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md)

### Clave privada

También: private key, clave pública, public key

En criptografía asimétrica, la clave privada solo la tiene su dueño y sirve para firmar o descifrar; la pública se reparte libremente y sirve para verificar firmas o cifrar mensajes para el dueño.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

### Clave-valor

También: key-value, almacén clave-valor

Tipo de base de datos que guarda valores accesibles solo por su clave, como un diccionario gigante. Muy rápida y fácil de escalar, pero sin consultas complejas. Ejemplos: Redis, DynamoDB.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Claves SSH

También: SSH keys

Par de claves criptográficas para autenticarte en servidores o en GitHub sin contraseña. La clave privada es un secreto que hay que proteger del agente.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

### Clean Architecture

También: arquitectura limpia

Estilo de Robert C. Martin con círculos concéntricos (entidades, casos de uso, adaptadores, frameworks) y una regla: el código solo depende hacia dentro. Útil en sistemas de vida larga; ceremoniosa en un CRUD.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*Clerk* → [Proveedor de identidad](P.md#proveedor-de-identidad)

### CLI

*Command-Line Interface* · También: línea de comandos

Programa que se usa escribiendo comandos en una terminal, sin interfaz gráfica. Varios agentes de IA (Claude Code, Codex CLI, Gemini CLI) funcionan así.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

*client:idle* → [Astro](A.md#astro)

*client:load* → [Astro](A.md#astro)

*client:visible* → [Astro](A.md#astro)

### client_max_body_size

También: proxy_read_timeout

Directivas de Nginx que limitan el tamaño máximo del cuerpo de una petición (`client_max_body_size`) y cuánto espera la respuesta de la aplicación (`proxy_read_timeout`).

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### client_secret

Clave de un PaymentIntent que el backend pasa al front para que este confirme el pago directamente con Stripe, sin que la tarjeta pase por tu servidor.

Aparece en: [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

*cliente MCP* → [Servidor MCP](S.md#servidor-mcp)

### Cliff

También: cliff de un año

Periodo inicial (típicamente un año) durante el que no se libera nada del equity; al cumplirlo se libera de golpe la parte acumulada. Si te vas antes, no recibes nada.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

### Closure

También: closures, clausura

Función que recuerda las variables del ámbito donde se creó. En un bucle puede capturar la variable (que cambia) en vez de su valor.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*cloud* → [Plataforma cloud](P.md#plataforma-cloud)

### Cloud Agents

También: Background Agents, Cursor Cloud Agents

Función de Cursor (antes llamada Background Agents) que ejecuta agentes en una máquina virtual en la nube; trabajan sin que mires y entregan un pull request. Se pueden lanzar desde Slack, Linear o GitHub.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

*Cloud Functions* → [Serverless](S.md#serverless)

### Cloud Run

Servicio de Google Cloud que ejecuta contenedores sin gestionar servidores ni clúster, escalando según las peticiones (incluso a cero).

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### Cloud Run functions

También: Google Cloud Functions

Servicio serverless de funciones de Google Cloud (antes Cloud Functions).

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

*Cloud SQL* → [Base de datos gestionada](B.md#base-de-datos-gestionada)

*Cloud Storage* → [S3](S.md#s3)

### Cloudflare

Empresa que ofrece CDN, protección contra ataques y otros servicios de red delante de millones de webs.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*Cloudflare Durable Objects* → [Durable Objects](D.md#durable-objects)

### Cloudflare R2

También: R2

Object storage de Cloudflare compatible con la API de S3 y sin coste por tráfico de salida.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Cloudflare Workers

También: edge, entornos edge, wrangler.toml, Wrangler

Plataforma serverless de Cloudflare que ejecuta código en su red de centros de datos cerca del usuario. Se configura con wrangler.toml.

Aparece en: [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### CloudFormation

También: CDK

Servicio de infraestructura como código de AWS basado en plantillas JSON/YAML. AWS CDK permite generar esas plantillas con lenguajes de programación.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### CloudFront

También: Amazon CloudFront

CDN de AWS.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### CLS

*Cumulative Layout Shift*

Cuánto se mueve el contenido de forma inesperada mientras carga la página. Bueno: 0,1 o menos. Se evita reservando espacio para imágenes, anuncios y fuentes.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Clúster

Conjunto de máquinas que trabajan juntas como un sistema; en Kubernetes, los nodos más el plano de control que los gestiona.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

### CMS

*Content Management System*

Sistema para gestionar el contenido de una web sin programar, como WordPress.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### cn()

También: cn

Función auxiliar típica de shadcn/ui que combina clases CSS condicionales y resuelve conflictos entre clases de Tailwind.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### CNAME

*Canonical Name* · También: registro CNAME

Registro DNS que hace que un nombre apunte a otro nombre (no a una IP), que a su vez se resuelve. Ejemplo: `www.ejemplo.com` apunta a `ejemplo.com`.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md)

### CNCF

*Cloud Native Computing Foundation*

Fundación que aloja proyectos open source de infraestructura cloud como Kubernetes, Prometheus, OpenTelemetry u OpenFeature.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### Co-Authored-By

También: co-autor

Línea al final de un mensaje de commit que indica que otra persona o herramienta participó en el cambio. Muchos agentes la añaden para dejar constancia de que escribieron parte del código.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

### Coaching

Ayudar a alguien a encontrar sus propias respuestas con preguntas, en lugar de darle la solución como se suele hacer en el mentoring.

Aparece en: [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md), [10 · El trabajo diario de un senior](../10-carrera-y-entrevistas/08-trabajo-diario-del-senior.md)

### COALESCE

Función de SQL que devuelve el primer valor no `NULL` de su lista: `COALESCE(a, x)` da `x` si `a` es `NULL`.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*coalescing* → [Request coalescing](R.md#request-coalescing)

*Cobalt UI* → [Terrazzo](T.md#terrazzo)

### Cobertura

También: coverage, cobertura de tests

Porcentaje del código que ejecutan los tests. Mide qué se ejecuta, no si se comprueba bien: 90 % de cobertura con tests vacíos no protege nada.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

### Cobertura de código

También: cobertura, code coverage, coverage

Porcentaje de líneas o ramas del código que se ejecutaron durante los tests. Sirve para encontrar código no probado, pero no demuestra que los tests sean buenos: un test sin aserciones también da cobertura.

Aparece en: [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md), [09 · Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/README.md)

### Cobra

También: spf13/cobra

Librería de Go para construir CLIs con subcomandos y flags.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md)

### CockroachDB

Base de datos SQL distribuida, compatible con Postgres, que replica con Raft.

Aparece en: [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*code completion* → [Autocompletado](A.md#autocompletado)

### Code Connect

También: *.figma.tsx, figma.config.json

Función de Figma que enlaza cada componente del diseño con su componente real del repo, para que Dev Mode y el servidor MCP muestren el código de producción (`<Button variant="primary">`) en vez de CSS inventado.

Aparece en: [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Code OSS

La base open source de Visual Studio Code, sobre la que se construyen otros editores como Kiro.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### Code point

También: punto de código

Número que Unicode asigna a un carácter, como U+00E9 para é.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### Code review

También: revisión de código, revisar código, review, revisión

Leer el cambio de otra persona (o de un agente de IA) para encontrar errores, riesgos y problemas de diseño antes de que llegue a producción. También es un formato de entrevista: te dan un PR y lo revisas.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md)

### Code smell

También: smell, smells, olor a código

Característica superficial del código que suele indicar un problema de diseño más profundo, como una función enorme o datos que siempre viajan juntos. No es un bug: es una señal para mirar con atención.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Code splitting

También: división de código, bundle splitting

Dividir el JavaScript en trozos que se cargan cuando hacen falta: por ruta (automático en los meta-frameworks) o por componente con `import()` dinámico.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Code-first

Enfoque opuesto a contract-first: escribes el código de la API y generas el contrato a partir de él. Puede bastar en APIs internas pequeñas.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

### Code-first y contract-first

También: code-first, contract-first, contrato primero

Dos formas de mantener una especificación de API: en code-first el framework la genera desde el código; en contract-first escribes la especificación y generas o validas el código contra ella.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### code-maat

Herramienta de Adam Tornhill que analiza el historial de git para medir hotspots, acoplamiento temporal y reparto de autores.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md)

*code_challenge* → [PKCE](P.md#pkce)

*code_verifier* → [PKCE](P.md#pkce)

### Codemod

También: codemods

Script que reescribe código automáticamente para migrarlo a una API nueva, por ejemplo renombrar un token en todo el repo. Se publica junto a un cambio major para facilitar la migración.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### CODEOWNERS

Archivo de GitHub o GitLab que asigna revisores obligatorios a carpetas o archivos. En un design system garantiza que el equipo del sistema revise los cambios en sus piezas.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### CodeQL

También: codeql-action

Motor de análisis estático de GitHub que trata el código como una base de datos que se consulta, para encontrar vulnerabilidades y sus variantes.

Aparece en: [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### CoderPad

Editor de código compartido en el navegador donde candidato y entrevistador programan y ejecutan código juntos durante una entrevista en vivo.

Aparece en: [02 · Entrevistas algorítmicas en 2026: qué sigue y qué cambió](../02-fundamentos/03-entrevistas-algoritmicas-2026.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

### CodeSignal

Plataforma de evaluación técnica para empresas, con pruebas de código cronometradas y entrevistas en un editor compartido.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md)

### Codex

Agente de programación de OpenAI, disponible en terminal, IDE y la nube.

Aparece en: [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

### codex apply

Comando de la CLI de Codex que trae a tu copia local el diff que generó una tarea ejecutada en la nube, para que lo pruebes o sigas trabajando con él.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

*Codex CLI* → [OpenAI Codex](O.md#openai-codex)

*Codex cloud* → [OpenAI Codex](O.md#openai-codex)

*codificación de salida* → [Escapar](E.md#escapar)

*código abierto* → [Open source](O.md#open-source)

*código de autorización* → [Authorization Code](A.md#authorization-code)

### Código de estado HTTP

También: status code, códigos de estado, 2xx, 3xx, 4xx, 5xx

Número de tres cifras que resume el resultado de una petición: 2xx éxito, 3xx redirección, 4xx error del cliente (no reintentes igual), 5xx error del servidor (puede tener sentido reintentar).

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · HTTP](../03-backend/02-http.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Código de salida

También: exit code, exit status

Número que devuelve un programa al terminar: 0 significa éxito y cualquier otro valor, error. Los scripts y la CI lo usan para saber si un paso falló.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Código defensivo

También: programación defensiva, defensive programming

Comprobaciones para protegerse de situaciones inesperadas. En exceso, o para casos que no pueden darse, añade ruido; es típico del código generado por IA.

Aparece en: [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [08 · Verificar el trabajo de la IA](../08-ingenieria-con-ia/04-verificar-trabajo-ia.md)

*código duplicado* → [Duplicated Code](D.md#duplicated-code)

### Código generado

También: generated code

Archivos producidos automáticamente por una herramienta (clientes de OpenAPI, protobuf, snapshots), no escritos a mano. Se revisa el origen que los genera, no cada línea.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*código heredado* → [Legacy](L.md#legacy)

*código idiomático* → [Idiomático](I.md#idiomático)

*código legacy* → [Legacy](L.md#legacy)

*código legado* → [Legacy](L.md#legacy)

*código malicioso* → [Malware](M.md#malware)

*código máquina* → [Lenguaje máquina](L.md#lenguaje-máquina)

*código repetitivo* → [Boilerplate](B.md#boilerplate)

*coding agent* → [Agente de IA](A.md#agente-de-ia)

### Coding en vivo

También: live coding, entrevista de código, coding interview

Entrevista de 45-60 minutos en la que resuelves un problema de programación con un ingeniero mirando, en un editor compartido. Se evalúa el proceso: comunicación, resolución, competencia técnica y testing.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*coding interview* → [Ronda algorítmica](R.md#ronda-algorítmica)

### Coerción

También: coerción de tipos, type coercion

Conversión automática de tipos que hace JavaScript al comparar con `==` (`"1" == 1` es true). Por eso se usa `===`.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*Cognito* → [Proveedor de identidad](P.md#proveedor-de-identidad)

### Cohesión

También: alta cohesión

Cuánto se relacionan entre sí las cosas que viven en un mismo módulo. Alta cohesión: todo lo que hay dentro sirve a un mismo propósito y cambia junto.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md)

### Cola acotada

También: bounded queue, cola con tamaño máximo

Cola con capacidad máxima que rechaza trabajo nuevo cuando se llena, en lugar de crecer sin límite y disparar latencia y memoria.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Cola con retraso

También: delay queue, colas diferidas, delay

Cola en la que un mensaje no se entrega hasta pasado cierto tiempo (por ejemplo, el delay de SQS). Útil para plazos cortos.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Cola de mensajes

También: queue, colas, message queue, colas de mensajes, cola de trabajo

Componente que desacopla a quien produce trabajo de quien lo procesa: el productor deja un mensaje y sigue, y un consumidor lo procesa a su ritmo y lo confirma. Ejemplos: SQS, RabbitMQ.

Aparece en: [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*cola de mensajes muertos* → [DLQ](D.md#dlq)

*cola de merge* → [Merge queue](M.md#merge-queue)

*cola de microtareas* → [Microtarea](M.md#microtarea)

### Cola de prioridad

También: priority queue, PriorityQueue

Cola en la que siempre sale primero el elemento más urgente (el de menor o mayor prioridad), no el más antiguo. Se implementa con un heap.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*cola doble* → [Deque](D.md#deque)

*cola FIFO* → [SQS FIFO](S.md#sqs-fifo)

*cola lenta* → [Latencia de cola](L.md#latencia-de-cola)

*colas de quórum* → [Quorum queues](Q.md#quorum-queues)

### Cold start

También: arranque en frío, cold starts

Retraso de la primera petición cuando no hay una instancia caliente y el proveedor tiene que crear e inicializar una nueva. Se mitiga con concurrencia aprovisionada y paquetes pequeños.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Colisión

También: colisiones, hash collision

Cuando dos claves distintas producen el mismo hash y caen en el mismo cubo. Muchas colisiones degradan un hash map a O(n); por eso muchos lenguajes aleatorizan la semilla del hash.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Colisión de hash

También: colisión, hash collision

Cuando dos entradas distintas producen el mismo hash. Si generas códigos con un hash truncado, tienes que comprobar que no existe ya.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*Collapse Hierarchy* → [Inline Function](I.md#inline-function)

*collective code ownership* → [Propiedad colectiva del código](P.md#propiedad-colectiva-del-código)

*Collector* → [OpenTelemetry Collector](O.md#opentelemetry-collector)

*color blindness* → [Daltonismo](D.md#daltonismo)

### Color dinámico

También: dynamic color, color semilla

Técnica de Material 3 que genera una paleta completa y accesible a partir de un color semilla o del fondo de pantalla del usuario.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

*color space* → [Espacio de color](E.md#espacio-de-color)

*colorSpace* → [Espacio de color](E.md#espacio-de-color)

*columna ancha* → [Wide-column](W.md#wide-column)

### Coma flotante

También: float, double, punto flotante, floating point

Forma de guardar números reales en binario con mantisa y exponente. Muchos decimales como 0,1 no tienen representación exacta, por eso 0.1 + 0.2 da 0.30000000000000004; no sirve para dinero.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*comandante de incidente* → [Incident Commander](I.md#incident-commander)

### Comando

También: command, comandos

Petición para que el sistema haga algo ("Confirmar pedido"), a diferencia del evento, que cuenta algo que ya pasó. En Event Storming se representan con su propio color de nota.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*comandos de barra* → [Slash commands](S.md#slash-commands)

### Combobox

Campo de texto con una lista desplegable de sugerencias que se filtra al escribir. Hacerlo accesible (teclado, anuncios, foco) es difícil, por eso se usa una librería headless.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

*comfortable* → [Densidad](D.md#densidad)

### Comité de contratación

También: hiring committee, comité

Grupo que, en algunas empresas grandes, revisa las notas de todas las entrevistas y decide la contratación y el nivel, en lugar de dejarlo solo en manos del hiring manager.

Aparece en: [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Qué significa ser Mid, Senior o Staff](../10-carrera-y-entrevistas/02-niveles-mid-senior-staff.md)

*command injection* → [Inyección de comandos](I.md#inyección-de-comandos)

### Comments (smell)

También: comentarios como desodorante

Code smell: comentarios que explican código confuso en vez de aclararlo con mejores nombres o funciones. Los comentarios que explican el *porqué* sí son valiosos.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

### Commit

También: commits, hacer commit, commitear, historial de Git, historial de commits

Instantánea completa del proyecto en Git, con un tree raíz, sus commits padre, autor y mensaje, identificada por el hash de su contenido. No es un diff.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

### Commit atómico

También: commits atómicos, atomic commit

Commit que contiene un único cambio lógico completo y deja el proyecto compilando. Facilita revisar, revertir y usar `git bisect`.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md)

*commit de merge* → [Merge](M.md#merge)

*commit de offset* → [Ack](A.md#ack)

*commit en dos fases* → [2PC](0-9.md#2pc)

### Commit firmado

También: commits firmados, signed commits

Commit con una firma criptográfica (GPG, SSH o Sigstore) que prueba quién lo creó. Las reglas de rama pueden exigirlos.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md)

*commit message* → [Mensaje de commit](M.md#mensaje-de-commit)

### commitlint

Linter que comprueba en CI o en un hook que los mensajes de commit siguen una convención como Conventional Commits.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md)

### Community Group

También: grupo comunitario, Standards Track

Grupo abierto del W3C que publica informes sin pasar por el proceso formal de estandarización (Standards Track). Sus documentos no son estándares oficiales aunque se usen como tales.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md)

*como mucho una vez* → [At-most-once](A.md#at-most-once)

*compact* → [Densidad](D.md#densidad)

### Compactar

También: compactación, compact

Resumir el historial de una conversación con un agente cuando la ventana de contexto se llena, para seguir trabajando con menos tokens. A cambio se pierde detalle.

Aparece en: [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### Comparación en tiempo constante

También: timingSafeEqual, hmac.compare_digest, constant-time, constant-time comparison

Comparar dos valores tardando siempre lo mismo, sin parar en la primera diferencia. Evita que un atacante adivine una firma midiendo cuánto tarda la comparación.

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Webhooks y pagos](../03-backend/06-webhooks-y-pagos.md)

### Comparador

También: comparator, función de comparación

Función que le dice al algoritmo de ordenación cuál de dos elementos va antes. En JS debe devolver un número negativo, cero o positivo; devolver un booleano da resultados inconsistentes.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*compartición falsa* → [False sharing](F.md#false-sharing)

*compartimento estanco* → [Bulkhead](B.md#bulkhead)

### Compatibilidad hacia atrás

También: backward compatibility, compatibilidad hacia delante, forward compatibility, compatible hacia atrás

Que la versión nueva entienda datos y mensajes de la vieja (hacia atrás) y que la vieja tolere los de la nueva (hacia delante). Imprescindible cuando dos versiones conviven durante un despliegue.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*compensación* → [Transacción compensatoria](T.md#transacción-compensatoria)

### Compensación total

*Total compensation* · También: TC, total comp

Todo lo que recibes en un año: salario base, bonus anual objetivo, equity repartido por año de vesting, bonus de firma y otros beneficios con valor económico. Dos ofertas con el mismo base pueden diferir mucho en TC.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

*compensaciones* → [Transacción compensatoria](T.md#transacción-compensatoria)

*compensating action* → [Acción compensatoria](A.md#acción-compensatoria)

*compensating transaction* → [Transacción compensatoria](T.md#transacción-compensatoria)

### Competing consumers

También: consumidores competidores

Patrón en el que varios consumidores leen de la misma cola y se reparten los mensajes para procesarlos en paralelo.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md)

*compilación* → [Build](B.md#build)

### Compilador

También: compilar, compiler, intérprete

Programa que traduce el código fuente a otro lenguaje, normalmente código máquina, antes de ejecutarlo. Un intérprete, en cambio, lo va ejecutando directamente mientras lo lee.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md)

*compilador JIT* → [JIT](J.md#jit)

*compilador nativo* → [TypeScript 7](T.md#typescript-7)

*complejidad* → [Notación O grande](N.md#notación-o-grande)

### Complejidad algorítmica

También: complejidad, Big O, notación O, complejidad temporal, complejidad espacial

Cómo crece el tiempo o la memoria que usa un algoritmo según el tamaño de la entrada, expresado con notación O grande. Hace falta para juzgar si lo que propone la IA es eficiente.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

*complejidad asintótica* → [Big-O](B.md#big-o)

### CompletableFuture

Clase de Java que representa un resultado asíncrono futuro, equivalente a una promesa.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

*@Component* → [Angular](A.md#angular)

*component library* → [Librería de componentes](L.md#librería-de-componentes)

*component tokens* → [Token de componente](T.md#token-de-componente)

*component$* → [Qwik](Q.md#qwik)

### Componente

También: component, componentes

Pieza reutilizable de interfaz con una API (props), estados y criterios de accesibilidad: botón, input, diálogo, tabla. Se combinan para formar pantallas y patrones.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md)

### Componente (C4)

También: componentes

Tercer nivel del modelo C4: las piezas principales dentro de un contenedor.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md)

### Componente conexa

También: componentes conexas, connected component

Grupo de nodos de un grafo en el que se puede llegar de cualquiera a cualquier otro, sin conexión con el resto del grafo.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*componente headless* → [Headless](H.md#headless)

*components.json* → [shadcn/ui](S.md#shadcnui)

*Compose* → [Jetpack Compose](J.md#jetpack-compose)

*compose.yaml* → [Docker Compose](D.md#docker-compose)

### Composición

También: composición sobre herencia, composition, subcomponentes

Construir objetos combinando otros objetos que usan como piezas, en lugar de heredar de ellos. Genera menos acoplamiento y es la opción por defecto en la práctica moderna.

Aparece en: [02 · Paradigmas de programación y sistemas de tipos](../02-fundamentos/09-paradigmas-y-tipos.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Composición frente a herencia

También: composition over inheritance, composición, herencia

Dos formas de reutilizar comportamiento: heredar de una clase base («es un») o tener un colaborador al que delegar («tiene un»). Se suele preferir composición porque acopla menos y permite cambiar piezas en ejecución.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Composite

También: composición de capas

Última fase del renderizado: combina las capas ya pintadas en la imagen final, a menudo en la GPU. Animar `transform` y `opacity` solo afecta a esta fase, por eso es barato.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*composite index* → [Índice compuesto](I.md#índice-compuesto)

*composite types* → [Tipos compuestos](T.md#tipos-compuestos)

*Composition API* → [Vue](V.md#vue)

### Composition root

También: raíz de composición

Único lugar del programa (main, Program.cs, módulo de Spring) donde se crean y conectan todas las dependencias. Leerlo te da el mapa de qué implementación se usa en cada entorno.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

*compoundVariants* → [defaultVariants](D.md#defaultvariants)

*comprobación de salud* → [Health check](H.md#health-check)

*comprobación de tipos* → [Typecheck](T.md#typecheck)

### Comprobación exhaustiva

También: exhaustiveness checking

Verificación del compilador de que has tratado todos los casos posibles de un tipo, por ejemplo cada variante de una unión discriminada.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md)

*comprobador de tipos* → [Type checker](T.md#type-checker)

*compromiso* → [Trade-off](T.md#trade-off)

*computación en el borde* → [Edge functions](E.md#edge-functions)

*Compute Engine* → [EC2](E.md#ec2)

*computed* → [Vue](V.md#vue)

### Comunicación síncrona y asíncrona

También: síncrono, asíncrono, síncrona, asíncrona

Síncrona: quien llama espera la respuesta (HTTP). Asíncrona: envía un mensaje y sigue, y la respuesta, si la hay, llega después (colas, eventos).

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Arquitectura evolutiva y trade-offs](../04-arquitectura/07-arquitectura-evolutiva.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md)

*con estado* → [Stateful](S.md#stateful)

*con opiniones* → [Baterías incluidas](B.md#baterías-incluidas)

*concesión* → [Trade-off](T.md#trade-off)

### Conciliación

También: reconciliation

Comparar periódicamente tus registros con los del proveedor o el banco para detectar y corregir discrepancias.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · System design](../06-system-design/README.md)

### Concurrencia

También: concurrency, concurrente

Estructurar un programa para gestionar varias tareas que avanzan de forma intercalada, aunque no se ejecuten a la vez. Ejemplo: mil peticiones esperando a la base de datos en un solo hilo.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

### Concurrencia aprovisionada

También: provisioned concurrency

Opción serverless para mantener instancias calientes preparadas y evitar cold starts, a cambio de pagar por ellas.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md)

### Condición de carrera

También: race condition, carreras, carrera, condiciones de carrera, races, data race

Bug que aparece cuando el resultado depende del orden en que se ejecutan dos operaciones simultáneas. Ejemplo: dos peticiones reservan la misma mesa a la vez y ambas creen que estaba libre.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

### Condiciones de Coffman

También: Coffman

Las cuatro condiciones que deben darse a la vez para un deadlock: exclusión mutua, retener y esperar, no expropiación y espera circular. Basta con romper una para evitarlo.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*condition variable* → [Variable de condición](V.md#variable-de-condición)

*conditional breakpoint* → [Breakpoint condicional](B.md#breakpoint-condicional)

*conditional type* → [Tipo condicional](T.md#tipo-condicional)

*conexión persistente* → [Keep-alive](K.md#keep-alive)

*confidence interval* → [Intervalo de confianza](I.md#intervalo-de-confianza)

### @config

También: @tailwind, @import "tailwindcss"

Directivas de Tailwind. En v4 se carga con `@import "tailwindcss"` y `@config` permite reutilizar un `tailwind.config.js` heredado; en v3 se usaban `@tailwind base/components/utilities`.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### ConfigMap

Recurso de Kubernetes que guarda configuración no sensible y la inyecta en los Pods como variables de entorno o ficheros.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*confirmación* → [Ack](A.md#ack)

### Conflicto

También: merge conflict, conflictos

Ocurre cuando dos ramas cambian las mismas líneas y Git no sabe con cuál quedarse; tienes que resolverlo a mano.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Conformist

También: conformista

Patrón de context mapping en el que el equipo que depende de otro acepta su modelo tal cual, sin traducirlo. Barato al principio, pero cualquier cambio del otro lado te rompe.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

*confusión de dependencias* → [Dependency confusion](D.md#dependency-confusion)

*conjunto* → [Hash set](H.md#hash-set)

*conjunto de datos* → [Dataset](D.md#dataset)

### Conjunto de visitados

También: visited set, visitados

Set con los nodos que un recorrido de grafo ya ha procesado. Olvidarlo provoca bucles infinitos con ciclos o procesar nodos varias veces.

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*conjunto ordenado* → [Sorted set](S.md#sorted-set)

*conmutación por error* → [Failover](F.md#failover)

### Connascence

También: connascencia

Término para medir acoplamiento: dos piezas son connascentes si cambiar una obliga a cambiar la otra. Clasifica tipos (de nombre, de tipo, de orden…) de más débil a más fuerte.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md)

*Connect* → [gRPC-Web](G.md#grpc-web)

*Connection* → [Upgrade (cabecera)](U.md#upgrade-cabecera)

*connection draining* → [Drenar conexiones](D.md#drenar-conexiones)

*connection gateway* → [Gateway de conexión](G.md#gateway-de-conexión)

*connection pool* → [Pool de conexiones](P.md#pool-de-conexiones)

### Connection pooling

También: pool de conexiones, pool, pooler

Mantener un conjunto de conexiones a la base de datos abiertas que las peticiones toman y devuelven, porque abrir una es caro. Si se agota, las peticiones esperan hasta el timeout.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Cono de helado

También: ice cream cone, pirámide invertida

Antipatrón en el que la suite tiene muchos tests e2e y pocos unitarios o de integración: la pirámide al revés. El resultado es una suite lenta y frágil.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Consenso

También: consensus

Problema de conseguir que varios nodos se pongan de acuerdo en un valor (quién es el líder, el orden de un log) aunque alguno falle. Raft y Paxos son los algoritmos clásicos.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md), [06 · System design](../06-system-design/README.md)

### Consistencia

También: consistencia fuerte, consistency, consistencia contra disponibilidad

Garantía de que todos los que leen un dato ven el valor más reciente. Con consistencia fuerte nunca ves datos viejos; a cambio, en sistemas distribuidos puede costar disponibilidad o latencia. Pagos y reservas suelen exigirla.

Aparece en: [10 · Comunicar en una entrevista técnica](../10-carrera-y-entrevistas/04-comunicar-en-la-entrevista-tecnica.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### Consistencia causal

También: causal consistency, causal, orden causal

Garantía de que, si una operación depende de otra (una respuesta a un comentario), todos las ven en ese orden. Las operaciones sin relación pueden verse en distinto orden.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

### Consistencia eventual

También: eventual consistency, eventualmente consistente, eventual

Garantía de que los datos de varias partes acabarán coincidiendo, aunque durante un rato (milisegundos o segundos) no lo hagan. Es el precio de sincronizar agregados o servicios mediante eventos en vez de con una sola transacción.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### Consistencia fuerte

También: strong consistency, linealizable, linealizabilidad, linearizability

El sistema se comporta como si hubiera una sola copia: cualquier lectura ve la última escritura confirmada. Simplifica el código pero cuesta latencia y disponibilidad.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*consistency model* → [Modelo de consistencia](M.md#modelo-de-consistencia)

### Consistent hashing

También: hash consistente, hashing consistente, anillo de hash

Técnica que coloca nodos y claves en un anillo: cada clave va al primer nodo que encuentra en sentido horario. Al añadir o quitar un nodo solo se mueve ~1/N de las claves, en vez de casi todas como con `hash % N`.

Aparece en: [03 · Stateless, stateful y escalado horizontal](../03-backend/10-stateless-y-escalado.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### Consistent hashing with bounded loads

También: carga acotada, bounded loads

Variante del consistent hashing que limita cuánta carga puede recibir cada nodo; si uno se llena, la clave pasa al siguiente. Evita que una clave popular sature un nodo.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

### ConsistentRead

Parámetro de DynamoDB que pide una lectura fuertemente consistente en lugar de la eventual por defecto, a cambio de más coste y latencia.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*consola* → [Shell](S.md#shell)

### console.time

Función de JavaScript para medir cuánto tarda un trozo de código. Útil para curiosear, insuficiente como benchmark serio.

Aparece en: [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

*constante* → [O(1)](O.md#o1)

### Constitución

También: constitution, constitution.md

En Spec Kit, documento con los principios no negociables del proyecto (stack, estándares, testing) que se aplica a todas las specs. Conviene mantenerlo corto.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md)

*constraint* → [Restricción](R.md#restricción)

*construir o comprar* → [Build vs buy](B.md#build-vs-buy)

*construir una vez* → [Promoción de artefactos](P.md#promoción-de-artefactos)

### Consul

También: HashiCorp Consul

Herramienta de HashiCorp para descubrimiento de servicios, configuración y health checks, con consenso Raft.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

### Consulta N+1

También: problema N+1, N+1, consultas N+1

Fallo de rendimiento en el que haces una consulta para obtener una lista y luego otra por cada elemento (N+1 en total). Con 1.000 elementos son 1.001 viajes a la base de datos en lugar de uno o dos.

Aparece en: [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Consulta parametrizada

También: prepared statement, parámetros, $1, consultas parametrizadas, parameterized query

Consulta SQL en la que los datos del usuario se envían por separado del texto de la consulta (con marcadores como %s o ?), de modo que nunca se interpretan como SQL. Es la defensa principal contra la inyección SQL.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*consulta recursiva* → [WITH RECURSIVE](W.md#with-recursive)

*consumer* → [Productor y consumidor](P.md#productor-y-consumidor)

### Consumer group

También: grupo de consumidores, consumer groups

Conjunto de consumidores de Kafka que se reparten las particiones de un topic; cada mensaje lo procesa un solo miembro del grupo, y cada grupo lleva su propio offset.

Aparece en: [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Consumer-driven contract testing

También: contratos dirigidos por el consumidor

Variante del test de contrato en la que el consumidor de una API escribe lo que espera recibir y el proveedor comprueba en su CI que lo cumple. Es el enfoque de la herramienta Pact.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Consumer-driven contracts

También: contratos dirigidos por el consumidor, CDC

Tipo de test de contrato en el que cada consumidor de una API declara qué usa y qué espera, y el proveedor verifica en su CI que cumple todos esos contratos. Sustituye muchos tests end-to-end entre microservicios.

Aparece en: [05 · Otras "-Driven Development"](../05-metodologias/06-otras-dd.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Consumidor

También: consumer, consumidores

Proceso que lee mensajes de una cola o de un stream de eventos y los procesa. Es también una puerta de entrada al sistema.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*consumo sin límites* → [Unbounded Consumption](U.md#unbounded-consumption)

*contacto outbound* → [Outbound](O.md#outbound)

### Contador

También: counter, contadores

Tipo de métrica que solo sube, como el número total de peticiones o de errores. De su ritmo de crecimiento sale la tasa por segundo.

Aparece en: [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### Contador distribuido

También: distributed counter

Contador que reparte sus incrementos entre varios nodos o subclaves para soportar millones de eventos por segundo, y suma las partes al leer.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md), [06 · System design](../06-system-design/README.md)

*contadores fragmentados* → [Key splitting](K.md#key-splitting)

*Container Apps* → [Azure Container Apps](A.md#azure-container-apps)

### Container queries

También: @container, container-type, cqi, cqw

Permiten que un componente adapte su estilo al tamaño de su contenedor, no al de la ventana. Se declara `container-type: inline-size` y se consulta con `@container (min-width: 400px)`. Las unidades `cqi`/`cqw` son porcentajes del contenedor.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*container registry* → [Registro de contenedores](R.md#registro-de-contenedores)

### Contención

También: contention, contención de recursos

Situación en la que varios procesos o hilos compiten por el mismo recurso (un lock, un pool, un disco) y se esperan unos a otros, lo que dispara la latencia.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [09 · Cómo depurar un bug en producción](../09-calidad-operaciones-seguridad/08-depurar-en-produccion.md)

### Contención de locks

También: lock contention, lock, bloqueo

Cuando muchas operaciones compiten por el mismo bloqueo (por ejemplo, una sola fila de contador) y tienen que esperar turno, lo que dispara la latencia.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Contenedor

También: contenedores, container, Docker

Entorno aislado y ligero que empaqueta un programa con sus dependencias y comparte el núcleo del sistema operativo. Un contenedor desechable es buen sitio para dejar trabajar a un agente con permisos amplios.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Contenedor (C4)

También: contenedor, contenedores

En el modelo C4, cualquier cosa que se ejecuta o guarda datos por separado (una API, una web, una base de datos, una cola). No significa contenedor Docker.

Aparece en: [04 · Documentar y comunicar la arquitectura](../04-arquitectura/06-documentar-y-comunicar.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### Contenedor de DI

También: DI container, contenedor de inyección de dependencias, contenedor IoC

Herramienta que crea objetos y les inyecta sus dependencias automáticamente según un registro (Spring, NestJS, ASP.NET Core, Dagger). Útil, pero no garantiza que las dependencias estén bien invertidas.

Aparece en: [04 · Principios de diseño](../04-arquitectura/01-principios.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*contenedor privilegiado* → [privileged](P.md#privileged)

*content guidelines* → [Guía de contenido](G.md#guía-de-contenido)

*content style guide* → [Guía de contenido](G.md#guía-de-contenido)

### Content-Security-Policy-Report-Only

También: Report-Only, modo solo reporte

Variante de la cabecera CSP que no bloquea nada y solo informa de qué se habría bloqueado. Se usa para desplegar una CSP sin romper producción.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### Content-Type

También: Accept

`Content-Type` dice en qué formato va el cuerpo (`application/json`, `text/html`); `Accept`, en qué formato quiere el cliente la respuesta.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### Context

También: React Context

Mecanismo de React para pasar un valor a todo un árbol de componentes sin pasarlo prop a prop. Útil para tema o usuario actual.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### context (Go)

También: context, context.Context

Paquete de Go para propagar cancelación, plazos y datos entre funciones y goroutines; sin él, una goroutine puede quedarse colgada.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Context engineering

También: ingeniería de contexto

Decidir qué información entra en la ventana de contexto del modelo en cada paso (instrucciones, herramientas, archivos, historial), cuándo y cuánta. El objetivo es el conjunto más pequeño de información relevante.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

*context manager* → [with](W.md#with)

### Context mapping

También: context map, mapa de contexto, mapa de contextos

Técnica de DDD para dibujar cómo se relacionan los bounded contexts y los equipos que los poseen, usando patrones como Partnership, Conformist o Anticorruption Layer. Muestra dónde duelen los cambios y quién manda sobre qué.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*context propagation* → [Propagación de contexto](P.md#propagación-de-contexto)

### Context rot

También: degradación del contexto

Término para el deterioro de un modelo cuando la ventana de contexto se llena: cuanto más texto hay, peor recuerda y usa cada parte. Por eso más contexto no siempre es mejor.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md)

### Context switch

También: cambio de contexto

Cuando el sistema operativo para un hilo o proceso y pone otro a ejecutar, guardando y restaurando su estado. Tiene coste, así que miles de cambios por segundo se notan.

Aparece en: [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md)

*context window* → [Ventana de contexto](V.md#ventana-de-contexto)

### context.Context

También: context

Objeto de Go que se pasa por todas las funciones de una petición para propagar cancelación, plazos y valores. Si el cliente se va, se cancelan las operaciones en curso.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [03 · Frameworks del ecosistema](../03-backend/12-frameworks.md)

*context.WithTimeout* → [AbortSignal.timeout](A.md#abortsignaltimeout)

### Contexto

También: context, contexto del prompt

Información que se incluye en el prompt para que el modelo responda (documentos recuperados, historial). Se mide en tokens.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

*contexto (C4)* → [Diagrama de contexto](D.md#diagrama-de-contexto)

*contexto delimitado* → [Bounded context](B.md#bounded-context)

*contexts* → [Resolver (módulo DTCG)](R.md#resolver-módulo-dtcg)

### Contextual Retrieval

También: recuperación contextual

Técnica de Anthropic para RAG: antes de indexar, añadir a cada trozo un breve contexto generado sobre el documento del que sale. Combinada con BM25 y reranking reduce mucho los fallos de recuperación.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### continue-on-error

También: || true

Opción de GitHub Actions que deja seguir el workflow aunque un paso falle. Igual que `|| true` en un comando, puede ocultar tests que fallan.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Continuous batching

También: batching continuo

Técnica de los servidores de inferencia que mete peticiones nuevas en el lote en curso según terminan otras, en lugar de esperar a que acabe todo el lote. Aprovecha mucho mejor la GPU.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

*continuous delivery* → [Entrega continua](E.md#entrega-continua)

*continuous deployment* → [Despliegue continuo](D.md#despliegue-continuo)

*continuous profiling* → [Profiling continuo](P.md#profiling-continuo)

*contract test* → [Test de contrato](T.md#test-de-contrato)

*contract testing* → [Test de contrato](T.md#test-de-contrato)

*contract-first* → [API-first](A.md#api-first)

*contrapartida* → [Trade-off](T.md#trade-off)

*contrapresión* → [Back-pressure](B.md#back-pressure)

### Contraste

También: ratio de contraste, 4.5:1, 3:1

Diferencia de luminosidad entre texto y fondo. WCAG AA pide 4.5:1 para texto normal y 3:1 para texto grande, componentes de interfaz e indicadores de foco. Se valida mejor sobre pares de tokens en CI.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md), [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

### Contrato

También: contrato de API, contratos, API contract

Lo que una API o función promete a quien la usa: entradas, salidas, errores y formato. Cambiarlo sin avisar rompe a los clientes.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md)

*contribuidor individual* → [IC](I.md#ic)

### CONTRIBUTING

También: CONTRIBUTING.md

Archivo con las normas para contribuir a un repo: cómo montar el entorno, ejecutar tests, estilo de commits y proceso de revisión.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md)

### CONTRIBUTING.md

Archivo del repositorio que explica cómo contribuir: cómo proponer cambios, qué criterios se piden y cómo se revisan.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md)

*control de acceso roto* → [Broken Access Control](B.md#broken-access-control)

*control de admisión* → [Admisión gradual](A.md#admisión-gradual)

### Control de concurrencia

También: concurrency control

Mecanismos (transacciones, locks, versiones, scripts atómicos) que evitan que operaciones simultáneas sobre los mismos datos se pisen.

Aparece en: [06 · Sistemas con estado en tiempo real](../06-system-design/05-sistemas-con-estado-en-tiempo-real.md)

*control de concurrencia optimista* → [Bloqueo optimista](B.md#bloqueo-optimista)

### Control de congestión

También: control de flujo, congestion control

Mecanismos de TCP que ajustan cuántos datos se envían sin esperar confirmación: el control de flujo para no saturar al receptor y el de congestión para no saturar la red.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

### Control optimista

También: bloqueo optimista, optimistic locking, control de concurrencia optimista

Técnica que no bloquea al leer: guarda un número de versión y al escribir comprueba que nadie lo ha cambiado (UPDATE ... WHERE version = 3). Si cambió, falla y se reintenta.

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

*control plane* → [Plano de control](P.md#plano-de-control)

### Controlador

También: controller, controladores, controllers

Capa que recibe la petición HTTP ya preparada, extrae y valida lo que necesita, llama al servicio y construye la respuesta. No debería contener SQL ni reglas de negocio.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Leer código generado por IA](../01-leer-codigo/05-leer-codigo-generado-por-ia.md)

### Convenciones semánticas

También: semantic conventions

Nombres y atributos estándar que define OpenTelemetry para cada tipo de operación, de modo que distintas herramientas entiendan los mismos datos.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md), [09 · Observabilidad](../09-calidad-operaciones-seguridad/06-observabilidad.md)

### Conventional Comments

También: issue (blocking), suggestion, nitpick, praise, nit

Formato para etiquetar comentarios de revisión con su tipo e importancia: `issue (blocking):`, `suggestion (non-blocking):`, `nitpick:`, `question:`, `praise:`. Así el autor sabe qué es obligatorio.

Aparece en: [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [01 · Autoevaluación](../01-leer-codigo/12-autoevaluacion.md), [01 · Aprender a leer código](../01-leer-codigo/README.md)

### Conventional Commits

Convención para mensajes de commit con la forma `tipo(ámbito): descripción` (`feat`, `fix`, `docs`...). Permite calcular versiones y generar changelogs automáticamente.

Aparece en: [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*Conway's Law* → [Ley de Conway](L.md#ley-de-conway)

### Cookie

También: cookies, Set-Cookie, HttpOnly, Secure, SameSite

Dato que el navegador guarda y envía con cada petición a un sitio, usado para la sesión. Sus atributos HttpOnly (inaccesible para JavaScript), Secure (solo HTTPS) y SameSite (no se envía desde otros sitios) la protegen.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*cookie-based affinity* → [Sticky sessions](S.md#sticky-sessions)

### Cool-down

En Shape Up, las dos semanas tras cada ciclo para arreglar bugs, limpiar y explorar.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### Cooldown

También: periodo de espera

Periodo de espera antes de adoptar una versión recién publicada de una dependencia. La mayoría de versiones maliciosas se detectan y retiran en horas o días.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Copia en conflicto

También: conflicted copy

Cuando dos dispositivos editan el mismo fichero a la vez, se guarda una segunda copia con otro nombre en lugar de sobrescribir uno de los cambios.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

*Copilot* → [GitHub Copilot](G.md#github-copilot)

*Copilot code review* → [GitHub Copilot](G.md#github-copilot)

### Copilot coding agent

También: coding agent de Copilot

Agente de GitHub Copilot al que asignas una tarea (por ejemplo un issue); trabaja en un entorno aislado de GitHub Actions y entrega el resultado como pull request.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md)

*copilot-instructions.md* → [.github/copilot-instructions.md](G.md#githubcopilot-instructionsmd)

### Core domain

También: subdominio core, core, dominio principal

El subdominio que diferencia a la empresa de su competencia y donde gana dinero. Es donde pones a tus mejores ingenieros y el modelado más cuidadoso; externalizarlo te deja sin ventaja.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Core Web Vitals

También: Web Vitals, web-vitals

Las tres métricas de experiencia de Google (LCP, INP y CLS), medidas en el percentil 75 de usuarios reales. La librería `web-vitals` las mide y envía a analítica.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

### Coreografía

También: choreography

Forma de coordinar una saga sin coordinador: cada servicio reacciona a eventos de los demás y emite los suyos. Más desacoplada, pero el flujo se vuelve invisible.

Aparece en: [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Corpus

También: corpus de entradas

Colección de entradas de ejemplo que un fuzzer usa como punto de partida para mutarlas. Un buen corpus inicial acelera mucho el descubrimiento de fallos.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### Correlación y causalidad

También: causalidad, correlación

Que dos cosas aparezcan juntas (correlación) no demuestra que una cause la otra (causalidad). Las encuestas como DORA muestran asociaciones, no causas.

Aparece en: [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md)

*correlation ID* → [Request ID](R.md#request-id)

### Corrutina

También: coroutine, corrutinas, suspend

Función que puede pausarse y reanudarse sin bloquear un hilo. En Kotlin se marcan con `suspend`.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

### CORS

*Cross-Origin Resource Sharing* · También: Access-Control-Allow-Origin

Mecanismo con el que un servidor permite, mediante cabeceras `Access-Control-Allow-*`, que JavaScript de otro dominio lea sus respuestas. Lo aplica el navegador: no protege tu API de `curl` ni de otros servidores.

Aparece en: [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · HTTP](../03-backend/02-http.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md), [04 · Patrones de diseño que vas a leer](../04-arquitectura/02-patrones-de-diseno.md)

*cortafuegos* → [Firewall](F.md#firewall)

*cosign* → [Sigstore](S.md#sigstore)

### Coste amortizado

También: amortizado, O(1) amortizado

Coste medio por operación en una secuencia larga, cuando alguna operación cara de vez en cuando se reparte entre muchas baratas. Ejemplo: el push de un array dinámico a veces copia todo (O(n)), pero de media es O(1).

Aparece en: [02 · Complejidad y estructuras de datos](../02-fundamentos/01-complejidad-y-estructuras-de-datos.md)

### Costura

También: seams, seam, costuras

Punto donde puedes cambiar el comportamiento de un código sin editarlo ahí mismo, por ejemplo inyectando una dependencia falsa en un test. Término de Michael Feathers.

Aparece en: [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [04 · Patrones de sistemas distribuidos (nivel arquitectura)](../04-arquitectura/04-patrones-de-sistemas-distribuidos.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md)

### COUNT

También: COUNT(*), COUNT(columna)

Función de SQL que cuenta filas. `COUNT(*)` cuenta todas; `COUNT(columna)` no cuenta las que tienen `NULL` en esa columna.

Aparece en: [01 · Leer código en lenguajes que no dominas](../01-leer-codigo/07-leer-lenguajes-que-no-dominas.md)

### Count-Min Sketch

Estructura probabilística que estima cuántas veces aparece cada elemento en un flujo usando poca memoria; puede sobrestimar, nunca subestimar.

Aparece en: [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Counting sort

También: ordenación por conteo

Ordenación para enteros en un rango pequeño: cuenta cuántas veces aparece cada valor y reconstruye la lista. Cuesta O(n + k), donde k es el tamaño del rango.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

*coupling* → [Acoplamiento](A.md#acoplamiento)

*coverage-guided fuzzing* → [Fuzzing guiado por cobertura](F.md#fuzzing-guiado-por-cobertura)

### CP / AP

También: CP, AP

Etiquetas derivadas de CAP: un sistema CP prefiere rechazar peticiones antes que dar datos inconsistentes; uno AP prefiere responder siempre, aunque sea con datos viejos.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### CPU

*Central Processing Unit* · También: procesador, núcleo, core

El procesador del servidor. Una regex con backtracking o un bucle infinito pueden ponerla al 100 % y dejar sin servicio a todos.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Cómo funciona un ordenador](../02-fundamentos/04-como-funciona-un-ordenador.md), [02 · Concurrencia](../02-fundamentos/05-concurrencia.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

*CPU-bound* → [Limitado por CPU o por E/S](L.md#limitado-por-cpu-o-por-es)

*--cpu-prof* → [Profiling de Node.js](P.md#profiling-de-nodejs)

### CQRS

*Command Query Responsibility Segregation*

Patrón que separa el modelo que escribe datos (comandos) del que los lee (consultas), a veces con almacenes distintos. Útil en casos concretos; la mayoría de sistemas no lo necesitan.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

### CrashLoopBackOff

Estado de un Pod de Kubernetes cuyo contenedor arranca, falla y se reinicia una y otra vez, con esperas cada vez más largas. Se investiga con kubectl describe y kubectl logs --previous.

Aparece en: [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*crawler* → [Web crawler](W.md#web-crawler)

### CRDT

*Conflict-free Replicated Data Type*

Estructura de datos diseñada para que varias copias editadas a la vez se puedan fusionar siempre sin conflictos y converjan al mismo resultado. Se usa en editores colaborativos y apps offline.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

*CREATE INDEX* → [Índice](I.md#índice)

### CREATE INDEX CONCURRENTLY

Opción de Postgres para crear un índice sin bloquear las escrituras en la tabla. Más lenta, pero imprescindible en tablas de producción con tráfico.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [09 · Estrategias de despliegue](../09-calidad-operaciones-seguridad/03-estrategias-de-despliegue.md)

*createTheme* → [ThemeProvider](T.md#themeprovider)

*credencial* → [Secreto](S.md#secreto)

*credenciales* → [Secreto](S.md#secreto)

### Credenciales temporales

También: short-lived credentials, credenciales de corta vida, secretos de corta vida

Credenciales que caducan solas en minutos u horas, emitidas bajo demanda (por ejemplo con OIDC o roles IAM). Si alguien las roba, sirven poco tiempo.

Aparece en: [09 · CI/CD](../09-calidad-operaciones-seguridad/02-ci-cd.md), [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Credential stuffing

También: relleno de credenciales

Ataque que prueba en tu servicio pares usuario-contraseña filtrados de otras webs, aprovechando que la gente reutiliza contraseñas.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*criba* → [Screening](S.md#screening)

### Criptografía

También: crypto

Conjunto de técnicas para proteger la información: confidencialidad (cifrado), integridad (hash, HMAC) y autenticidad (firmas).

Aparece en: [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md)

### Criptografía de clave pública

También: clave asimétrica, clave pública, clave privada

Sistema con dos claves: la privada, secreta, firma o descifra; la pública, compartible, verifica o cifra. Es la base de TLS, passkeys y firmas RS256.

Aparece en: [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

*criptografía post-cuántica* → [Post-cuántico](P.md#post-cuántico)

### Criterio de éxito

También: success criterion, criterios de éxito

Requisito comprobable de WCAG con número y nombre, por ejemplo "2.4.7 Focus Visible". Se cita en criterios de aceptación y auditorías.

Aparece en: [07 · Accesibilidad](../07-frontend-y-design-systems/05-accesibilidad.md)

### Criterios de aceptación

También: acceptance criteria

Condiciones concretas y comprobables que debe cumplir un cambio para darse por terminado. Por ejemplo: "si el carrito está vacío, el botón de pagar aparece desactivado".

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

### Critical rendering path

También: camino crítico de renderizado, ruta crítica

Secuencia de pasos del navegador hasta el primer pintado: HTML a DOM, CSS a CSSOM, árbol de renderizado, layout, paint y composite. El CSS y los scripts síncronos lo bloquean.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*critical section* → [Sección crítica](S.md#sección-crítica)

### Cron

También: cron job, expresión cron, job programado, tarea programada, tareas programadas

Sistema para ejecutar trabajos en horarios fijos con una sintaxis de cinco campos (`0 3 * * *` = cada día a las 3:00). Con varias réplicas, hay que evitar que corra N veces.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

*CronJob* → [Kubernetes](K.md#kubernetes)

### crontab.guru

También: crontab

Web que traduce una expresión cron a lenguaje natural para comprobarla. Crontab es el fichero donde se listan las tareas cron en Unix.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · Trabajo asíncrono](../03-backend/07-trabajo-asincrono.md)

*cross-cutting concerns* → [Preocupaciones transversales](P.md#preocupaciones-transversales)

### Crossplane

Herramienta que gestiona infraestructura cloud desde Kubernetes, describiendo bases de datos o buckets como recursos del clúster.

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### CRUD

*Create, Read, Update, Delete*

Las cuatro operaciones básicas sobre datos: crear, leer, actualizar y borrar. Un 'servicio CRUD' es uno cuya lógica es sobre todo guardar y recuperar registros de una base de datos.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [03 · El viaje de una petición](../03-backend/01-viaje-de-una-peticion.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Bases de datos](../03-backend/08-bases-de-datos.md)

### CrUX

*Chrome User Experience Report*

Conjunto público de datos de rendimiento de usuarios reales de Chrome, la fuente de datos de campo de Google para las Core Web Vitals.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### Cryptographic Failures

También: fallos criptográficos, A04

Categoría A04 del OWASP Top 10:2025: datos sensibles sin cifrar, algoritmos débiles o claves mal gestionadas.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### CSES Problem Set

También: CSES

Colección gratuita de problemas de algoritmos ordenados por tema y dificultad, con una sección entera de programación dinámica.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md)

### CSP

*Content Security Policy*

Cabecera HTTP que dice al navegador de dónde puede cargar scripts, estilos, imágenes y conexiones. Una CSP estricta impide ejecutar scripts inyectados aunque exista un XSS.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### CSP estricta

También: strict CSP, nonce, hash, strict-dynamic

CSP que solo permite scripts con un nonce (número aleatorio por petición) o un hash de su contenido, en lugar de listas de dominios. `'strict-dynamic'` extiende la confianza a los scripts que cargan esos scripts.

Aparece en: [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### CSR

*Client-Side Rendering* · También: renderizado en cliente

El servidor envía un HTML casi vacío y JavaScript construye la página en el navegador. Barato en servidor, pero lento en el primer pintado y peor para SEO. Típico de SPAs.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### CSRF

*Cross-Site Request Forgery* · También: token anti-CSRF

Ataque en el que otra web hace que tu navegador envíe una petición a un sitio donde estás logueado, aprovechando que las cookies se mandan solas. Se evita con `SameSite`, tokens anti-CSRF y no cambiando estado con `GET`.

Aparece en: [03 · HTTP](../03-backend/02-http.md), [03 · Autenticación y autorización](../03-backend/04-autenticacion-y-autorizacion.md)

### CSS crítico

También: critical CSS

El CSS mínimo para pintar lo visible al cargar, que se incluye en línea en el HTML para no esperar a descargar la hoja completa.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

### CSS Modules

También: .module.css

Archivos `.module.css` cuyas clases se renombran en build a nombres únicos para que no choquen entre componentes. Se importan como objeto (`className={s.title}`) y no tienen coste en runtime.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*CSS nesting* → [Nesting nativo](N.md#nesting-nativo)

### CSS-in-JS

También: styled-components, Emotion

Escribir los estilos dentro de JavaScript. Las librerías de runtime (styled-components, Emotion) generan el CSS al ejecutarse en el cliente, lo que encaja mal con Server Components; las de build no tienen ese coste.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

**.css.ts* → [vanilla-extract](V.md#vanilla-extract)

### CSSOM

*CSS Object Model*

Árbol que el navegador construye a partir del CSS. Se combina con el DOM para formar el árbol de renderizado.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*CTE recursiva* → [WITH RECURSIVE](W.md#with-recursive)

*Ctrl+F12* → [Go to implementation](G.md#go-to-implementation)

*cuadrática* → [O(n²)](O.md#on²)

### Cuantificador

También: cuantificadores, quantifier, +, *

Parte de una regex que dice cuántas veces se repite algo: `*` (cero o más), `+` (una o más), `?` (opcional), `{2,5}`. Los cuantificadores anidados como `(a+)+` provocan ReDoS.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### Cuarentena de tests

También: quarantine, cuarentena

Política para tests flaky: el test se sigue ejecutando pero ya no bloquea el merge, y se abre una tarea con dueño para arreglarlo o borrarlo en días.

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

*cuatro golden signals* → [Golden signals](G.md#golden-signals)

*cuatro métricas* → [DORA](D.md#dora)

*cuatro nueves* → [Nueves](N.md#nueves)

*cubo* → [Bucket](B.md#bucket)

*cubo agujereado* → [Leaky bucket](L.md#leaky-bucket)

*cubo con fugas* → [Leaky bucket](L.md#leaky-bucket)

*cubo de fichas* → [Token bucket](T.md#token-bucket)

*cubo de tokens* → [Token bucket](T.md#token-bucket)

### Cucumber

También: Cucumber-JVM, cucumber-js

Herramienta que ejecuta escenarios Gherkin conectando cada paso con código. Tiene versiones para varios lenguajes, como Cucumber-JVM (Java) o cucumber-js.

Aparece en: [05 · Behavior-Driven Development (BDD)](../05-metodologias/03-bdd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Cuello de botella

También: bottleneck, cuellos de botella

La parte de un sistema o proceso que limita el rendimiento del conjunto, como una base de datos saturada. En 2026 se dice que el cuello de botella del desarrollo es la revisión de código.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md)

### Cuenta de servicio

También: service account, cuentas de servicio

Identidad usada por un programa, no por una persona, para acceder a otros sistemas. Si un agente usa una con todos los permisos, cualquier usuario puede hacer de todo a través de él.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md), [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

*cuerpo crudo* → [Raw body](R.md#raw-body)

### curl

También: curl -v

Herramienta de línea de comandos para hacer peticiones HTTP y de otros protocolos. Con -v muestra los detalles de la conexión, el handshake TLS y las cabeceras.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [03 · HTTP](../03-backend/02-http.md), [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md)

### curl | sh

También: curl ... | sh

Patrón que descarga un script de Internet y lo ejecuta directamente sin revisarlo. Es arriesgado porque ejecutas código que no has visto.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md)

### Cursor

También: .cursor/mcp.json

Editor de código basado en VS Code con un agente de IA integrado. Ofrece además Cloud Agents, que trabajan en una máquina virtual propia y abren pull requests.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Entrevistas basadas en leer código](../01-leer-codigo/10-entrevistas-de-lectura-de-codigo.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

*cursor pagination* → [Paginación por cursor](P.md#paginación-por-cursor)

### .cursor/rules

También: .cursor/

Carpeta donde Cursor guarda las reglas o instrucciones del proyecto que su agente debe seguir.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

### Curvas elípticas

También: X25519, Ed25519, ECC

Familia de criptografía asimétrica con claves más cortas y rápidas que RSA. X25519 se usa para acordar claves y Ed25519 para firmar.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md), [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

*custom elements* → [Web Components](W.md#web-components)

*custom properties* → [Variables CSS](V.md#variables-css)

### Customer/Supplier

También: cliente/proveedor

Patrón de context mapping en el que un contexto (cliente) depende de otro (proveedor) y puede negociar con él qué necesita.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md)

### CV orientado a impacto

También: CV, currículum, resume

CV en el que cada línea describe un resultado, no una tarea: verbo de acción + qué hiciste + resultado medible + cómo. Ejemplo: "Reduje un 40 % la latencia p99 del checkout migrando...".

Aparece en: [10 · Behavioral: historias que demuestran nivel](../10-carrera-y-entrevistas/03-behavioral-y-historias.md), [10 · CV, LinkedIn, GitHub y portfolio en 2026](../10-carrera-y-entrevistas/05-cv-linkedin-github.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md), [10 · Carrera y entrevistas](../10-carrera-y-entrevistas/README.md)

### cva

*Class Variance Authority*

Librería que declara las variantes de un componente sobre clases CSS con tipos de TypeScript: `variants`, `defaultVariants` y `compoundVariants`. Muy usada con Tailwind y shadcn/ui.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md)

### CVC

*Card Verification Code* · También: CVV

Código de 3 o 4 cifras de la tarjeta. Nunca se puede guardar, ni siquiera cifrado.

Aparece en: [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

### CVE

*Common Vulnerabilities and Exposures* · También: CVE-2025-30066

Identificador público y único de una vulnerabilidad conocida, por ejemplo CVE-2021-44228 (Log4Shell). Las herramientas de seguridad cruzan tus dependencias con estas listas.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md)

### CWE

*Common Weakness Enumeration*

Catálogo estándar de tipos de debilidades de software (por ejemplo, CWE-89 es inyección SQL). El OWASP Top 10 agrupa varias CWE en cada categoría.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Cycle time

También: tiempo de ciclo

Tiempo que tarda un elemento desde que se empieza hasta que se termina.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### CycloneDX

También: SPDX

Los dos formatos estándar para escribir un SBOM: CycloneDX (de OWASP) y SPDX (de la Linux Foundation).

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
