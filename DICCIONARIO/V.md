# Diccionario · V

[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)

*v-html* → [innerHTML](I.md#innerhtml)

### Valibot

También: ArkType

Librería de validación para TypeScript, alternativa modular y más ligera a zod con la misma idea de esquema a tipo.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md)

### Validación de entrada

También: input validation, validar la entrada

Comprobar que los datos que entran cumplen tipo, longitud, formato y valores permitidos antes de usarlos. Reduce la superficie de ataque, pero no sustituye a las consultas parametrizadas.

Aparece en: [09 · Seguridad](../09-calidad-operaciones-seguridad/09-seguridad.md)

### Validación en el borde

También: validar en el borde, validate at the boundary, edge validation

Comprobar en ejecución, con un esquema, todos los datos que entran al sistema (peticiones, APIs externas, variables de entorno) antes de usarlos, porque los tipos no existen en runtime.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Aprender a leer código](../01-leer-codigo/README.md), [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

*VALIDATE CONSTRAINT* → [NOT VALID](N.md#not-valid)

### Valkey

Fork de Redis con licencia BSD respaldado por la Linux Foundation y los grandes proveedores cloud. Se usa igual que Redis.

Aparece en: [03 · Bases de datos](../03-backend/08-bases-de-datos.md), [06 · El framework de la entrevista de system design](../06-system-design/01-framework-de-la-entrevista.md), [06 · Bloques de construcción](../06-system-design/02-bloques-de-construccion.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md)

### Valla de Chesterton

También: Chesterton's fence, valla

Principio que dice que no debes quitar algo cuya razón no conoces (una valla, un `if` raro) hasta averiguar por qué alguien lo puso.

Aparece en: [01 · Arqueología con git: leer el porqué](../01-leer-codigo/03-arqueologia-con-git.md), [01 · Code smells y refactoring como vocabulario](../01-leer-codigo/09-code-smells-y-refactoring.md)

*valor falsy* → [Falsy](F.md#falsy)

### Valor mágico

También: magic value, magic number, valores mágicos

Literal de diseño escrito a mano que debería ser un token: `#3b82f6`, `padding: 13px`, `z-index: 9999`. No sigue el modo oscuro ni los cambios de marca, y es el error más común en UI generada por IA.

Aparece en: [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*valor por defecto* → [Fallback](F.md#fallback)

### Valoración

También: valuation, última valoración

Lo que se estima que vale una empresa, normalmente fijado en su última ronda de financiación. Sirve para calcular cuánto podría valer tu equity.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

### $value

También: $type, $description, $extensions

Claves del formato DTCG. `$value` es el valor del token (obligatorio); `$type` su tipo (`color`, `dimension`...), que se puede heredar del grupo; `$description` una explicación; `$extensions` datos propios de una herramienta.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

*value equality* → [Igualdad por valor](I.md#igualdad-por-valor)

### Value object

También: objeto valor, value objects

Objeto definido solo por sus valores, inmutable y sin identidad: `Dinero(10, EUR)` o un `Email` validado. Dos con los mismos valores son iguales. Evitan errores como sumar euros con dólares.

Aparece en: [05 · Domain-Driven Design (DDD)](../05-metodologias/01-ddd.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

### Value stream map

También: mapa de flujo de valor, flujo de valor

Mapa de todos los pasos desde una idea hasta producción, con el tiempo de trabajo y el de espera de cada uno, para ver dónde se pierde el tiempo.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md)

### vanilla-extract

También: *.css.ts

Librería para escribir estilos en archivos TypeScript (`*.css.ts`) que se compilan a CSS estático en build, sin coste en runtime.

Aparece en: [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### Vapor Mode

Modo de compilación de Vue 3.6 (en release candidate) que genera código que actualiza el DOM directamente, sin DOM virtual, para más rendimiento.

Aparece en: [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### Variable de condición

También: condition variable

Primitiva que permite a un hilo dormir hasta que otro le avise de que se cumple una condición (por ejemplo, "ya hay elementos en la cola").

Aparece en: [02 · Concurrencia](../02-fundamentos/05-concurrencia.md)

### Variable de entorno

También: environment variable, env var, variables de entorno

Valor con nombre que un programa hereda de quien lo lanza (PATH, DATABASE_URL). Se usa para configuración y secretos sin meterlos en el código.

Aparece en: [02 · Terminal, Linux y Git por dentro](../02-fundamentos/08-terminal-linux-y-git.md), [02 · Fundamentos de criptografía para ingenieros](../02-fundamentos/10-seguridad-fundamentos.md)

### Variables CSS

También: custom properties, propiedades personalizadas, var()

Valores con nombre definidos en CSS (`--color-text: #111`) y leídos con `var(--color-text)`. Se resuelven en el navegador según el selector que aplique, así que permiten cambiar de tema sin JavaScript. `var(--x, fallback)` da un valor por defecto.

Aparece en: [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · CSS moderno](../07-frontend-y-design-systems/11-css-moderno.md)

### Variables de entorno

También: env, environment variables, .env, .env.example

Valores que se pasan al proceso desde fuera del código (`process.env.STRIPE_SECRET_KEY`). Es la forma habitual de inyectar configuración y secretos; el fichero `.env` no debe subirse al repositorio.

Aparece en: [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md), [03 · Datos sensibles](../03-backend/05-datos-sensibles.md)

*variables de Figma* → [Figma Variables](F.md#figma-variables)

### Variante

También: variant, variants

Versión visual predefinida de un componente elegida con una prop de valores cerrados, como `variant: 'primary' | 'secondary' | 'ghost'`. Cada variante se mapea a tokens.

Aparece en: [07 · Qué es un design system (y qué no es)](../07-frontend-y-design-systems/01-que-es-un-design-system.md), [07 · Design tokens a fondo](../07-frontend-y-design-systems/02-design-tokens.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md)

### Varint

También: varints

Codificación de enteros de longitud variable que usa Protobuf: los números pequeños ocupan menos bytes.

Aparece en: [02 · Representación de datos: texto, números, fechas y serialización](../02-fundamentos/07-representacion-de-datos.md)

### Vary

Cabecera que indica de qué cabeceras de la petición depende la respuesta (por ejemplo `Accept-Language`), para que la caché guarde una copia por cada variante.

Aparece en: [03 · Caché](../03-backend/09-cache.md)

*Vault* → [Gestor de secretos](G.md#gestor-de-secretos)

*VDOM* → [DOM virtual](D.md#dom-virtual)

*Vec* → [Array dinámico](A.md#array-dinámico)

*vecinos más cercanos* → [k-NN](K.md#k-nn)

*vector* → [Array](A.md#array)

### Vector and Embedding Weaknesses

También: LLM09

Riesgos de los sistemas RAG y bases vectoriales: documentos indexados con prompt injection, fugas entre usuarios si no se respetan los permisos al recuperar, o manipulación de los embeddings.

Aparece en: [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Vector clocks

También: relojes vectoriales

Contadores por nodo que acompañan a cada versión de un dato y permiten saber si dos escrituras son una posterior a otra o concurrentes (y por tanto en conflicto).

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md), [06 · Recursos para estudiar system design](../06-system-design/08-recursos.md)

*vector database* → [Base de datos vectorial](B.md#base-de-datos-vectorial)

*vector de embedding* → [Embedding](E.md#embedding)

*vector de inicialización* → [IV](I.md#iv)

*vector search* → [Búsqueda vectorial](B.md#búsqueda-vectorial)

*vector semántico* → [Embedding](E.md#embedding)

*vectores* → [pgvector](P.md#pgvector)

*vectoriales* → [Base de datos vectorial](B.md#base-de-datos-vectorial)

### Velocidad

También: velocity

Cantidad de story points que un equipo completa por sprint. Sirve para planificar dentro del equipo; usarla como objetivo o para comparar equipos la corrompe.

Aparece en: [05 · Procesos de equipo](../05-metodologias/07-procesos-de-equipo.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md)

### Vendor lock-in

También: dependencia del proveedor

Dependencia de un proveedor concreto que hace caro cambiar a otro.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md)

### Venta secundaria

También: secondary, mercado secundario

Venta de acciones de una empresa no cotizada a otros inversores, sin esperar a una salida a bolsa o adquisición.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

### Ventana de contexto

También: contexto, context window

Cantidad máxima de texto, medida en tokens, que un modelo puede tener en cuenta a la vez: instrucciones, archivos leídos, salidas de comandos e historial. Lo que no está ahí, el modelo no lo sabe.

Aparece en: [04 · Arquitectura en la era de los agentes de IA](../04-arquitectura/09-arquitectura-y-agentes-de-ia.md), [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md), [08 · Context engineering](../08-ingenieria-con-ia/02-context-engineering.md), [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Ventana de tiempo

También: time window, ventanas

Intervalo sobre el que se agregan eventos (última hora, último día) en procesamiento de streams o rate limiting.

Aparece en: [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · Problemas clásicos resueltos en resumen](../06-system-design/06-problemas-clasicos.md)

### Ventana deslizante

También: sliding window

Patrón de algoritmos que mantiene un tramo contiguo de un array o string y lo desplaza, añadiendo un elemento por un lado y quitando otro por el otro. Útil para problemas de subcadenas o sumas de subarrays.

Aparece en: [02 · Algoritmos y patrones que siguen saliendo](../02-fundamentos/02-algoritmos-y-patrones.md), [02 · Fundamentos de computación que sigues necesitando](../02-fundamentos/README.md), [10 · El proceso de entrevista en 2026](../10-carrera-y-entrevistas/01-proceso-de-entrevista.md), [10 · Plan de preparación: 4 u 8 semanas](../10-carrera-y-entrevistas/10-plan-de-preparacion.md)

### Ventana fija

También: fixed window, ventana deslizante, sliding window

Algoritmo de rate limiting con un contador por ventana de tiempo (por minuto). Es simple, pero en el borde entre dos ventanas deja pasar hasta el doble del límite.

Aparece en: [03 · Robustez: validación, errores, logs y límites](../03-backend/11-robustez.md), [06 · Fiabilidad](../06-system-design/04-fiabilidad.md), [06 · System design](../06-system-design/README.md)

*verbo HTTP* → [Método HTTP](M.md#método-http)

*vercel/ms* → [ms (vercel/ms)](M.md#ms-vercelms)

*verificación de firma* → [Firma de webhook](F.md#firma-de-webhook)

### Verificar

También: verificación

Comprobar con evidencia (tests, salida de comandos, métricas) que algo funciona, en lugar de fiarte de lo que dice el código o el agente.

Aparece en: [00 · Ruta de estudio](../00-mentalidad/01-ruta-de-estudio.md), [00 · Mentalidad: programar sin teclear](../00-mentalidad/README.md), [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Code review: leer para decidir](../01-leer-codigo/04-code-review.md)

*verification loop* → [Bucle de verificación](B.md#bucle-de-verificación)

*verify-full* → [sslmode](S.md#sslmode)

### verify=False

También: rejectUnauthorized: false, InsecureSkipVerify, NODE_TLS_REJECT_UNAUTHORIZED=0

Opciones de distintos lenguajes que desactivan la verificación de certificados TLS. Dejan la conexión expuesta a que alguien se haga pasar por el servidor; nunca deben llegar a producción.

Aparece en: [02 · Redes](../02-fundamentos/06-redes.md)

*versión* → [Release](R.md#release)

*versión preliminar* → [Prerelease](P.md#prerelease)

### Versionado de API

También: versionado, /v1, Api-Version

Estrategia para cambiar una API sin romper a los clientes existentes: versión en la ruta (`/v1/orders`), en una cabecera o fijada por fecha a cada cuenta, como hace Stripe.

Aparece en: [03 · Diseño de APIs](../03-backend/03-diseno-de-apis.md), [03 · Backend: todo lo que te preguntan](../03-backend/README.md)

### Versionado de claves

También: key versioning

Incluir una versión en la clave de caché (`product:42:v7`) y cambiarla al modificar el dato, de modo que la entrada vieja simplemente deja de leerse.

Aparece en: [03 · Caché](../03-backend/09-cache.md)

### Versionado de prompts

También: prompt versioning

Guardar cada versión de un prompt con un identificador, como el código, para saber cuál produjo cada respuesta y poder comparar o volver atrás.

Aparece en: [08 · Construir productos con LLMs](../08-ingenieria-con-ia/07-productos-con-llms.md)

### Versionado semántico

*Semantic Versioning* · También: SemVer, major, minor, patch

Convención de versiones MAJOR.MINOR.PATCH: major cuando rompes la API, minor cuando añades algo compatible y patch cuando corriges errores. Así quien consume tu paquete sabe si actualizar es seguro.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [05 · Prácticas de ingeniería](../05-metodologias/08-practicas-de-ingenieria.md), [05 · Tabla resumen: qué resuelve cada metodología y cómo saber que la usas mal](../05-metodologias/09-tabla-resumen.md), [05 · Modos de desarrollo y metodologías](../05-metodologias/README.md)

*vertical scaling* → [Escalado vertical](E.md#escalado-vertical)

### Vertical Slice Architecture

También: vertical slice, rebanada vertical, slices

Estilo que organiza el código por funcionalidad: cada carpeta contiene todo un caso de uso (endpoint, validación, lógica, datos). Cambiar algo toca una sola carpeta, a cambio de algo de duplicación.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [04 · Anti-patrones de arquitectura](../04-arquitectura/05-anti-patrones.md), [04 · Comparativa de estilos y cómo leer la arquitectura de un repo](../04-arquitectura/08-leer-la-arquitectura-de-un-repo.md), [04 · Arquitectura de software](../04-arquitectura/README.md)

*vértice* → [Grafo](G.md#grafo)

### Vesting

También: calendario de vesting

Calendario con el que se liberan tus acciones u opciones, a menudo a lo largo de cuatro años. Si te vas antes, pierdes lo que no se ha liberado.

Aparece en: [10 · Negociar la oferta](../10-carrera-y-entrevistas/06-negociacion-de-oferta.md)

*vi.mock* → [jest.mock](J.md#jestmock)

*vi.useFakeTimers* → [Fake timers](F.md#fake-timers)

### Vía de escape

También: vías de escape, escape hatch

Mecanismo que permite saltarse las reglas de una API o un framework. En componentes: `className`, `style` o `asChild`; en seguridad: `dangerouslySetInnerHTML` o `v-html`, que insertan HTML sin escapar.

Aparece en: [01 · Leer tipos (con TypeScript como ejemplo)](../01-leer-codigo/06-leer-tipos-typescript.md), [07 · Cómo leer un design system en código](../07-frontend-y-design-systems/03-leer-un-design-system-en-codigo.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md), [07 · Frontend y design systems](../07-frontend-y-design-systems/README.md)

### Vibe coding

Programar con IA aceptando el código sin leerlo ni entenderlo, guiándote solo por si parece funcionar. Vale para prototipos desechables, no para software profesional.

Aparece en: [05 · Spec-Driven Development (SDD)](../05-metodologias/04-spec-driven-development.md), [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Qué dice la evidencia sobre productividad](../08-ingenieria-con-ia/06-evidencia-productividad.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

### Vibe engineering

También: ingeniería agéntica, agentic engineering

Término de Simon Willison para usar agentes de IA e ir más rápido sin dejar de responsabilizarte de lo que entregas: con tests, planificación, revisión y CI. Es lo contrario del vibe coding.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [08 · Entrevistas, habilidades y cuándo no usar IA](../08-ingenieria-con-ia/08-entrevistas-y-carrera.md)

### View Transitions

API del navegador para animar el paso entre dos estados o páginas. React las soporta de forma estable desde la 19.3.

Aparece en: [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

### ViewComponent

Librería de Ruby on Rails, creada por GitHub, para construir componentes de vista reutilizables y testeables.

Aparece en: [07 · Design systems públicos de referencia](../07-frontend-y-design-systems/07-design-systems-de-referencia.md)

*violación de segmento* → [Segfault](S.md#segfault)

*virtual DOM* → [DOM virtual](D.md#dom-virtual)

*virtual memory* → [Memoria virtual](M.md#memoria-virtual)

*virtual nodes* → [Nodos virtuales](N.md#nodos-virtuales)

*virtual threads* → [Hilos virtuales](H.md#hilos-virtuales)

### Virtualización de listas

También: virtualization, windowing

Renderizar solo los elementos visibles de una lista larga (y unos pocos más) en lugar de miles de nodos a la vez.

Aparece en: [07 · El navegador: lo mínimo para leer código frontend](../07-frontend-y-design-systems/08-el-navegador.md)

*visibility timeout* → [Timeout de visibilidad](T.md#timeout-de-visibilidad)

*visitados* → [Conjunto de visitados](C.md#conjunto-de-visitados)

*visited set* → [Conjunto de visitados](C.md#conjunto-de-visitados)

*vista desnormalizada* → [Desnormalización](D.md#desnormalización)

*vistazo* → [Peek](P.md#peek)

*visual regression testing* → [Regresión visual](R.md#regresión-visual)

*visually hidden* → [sr-only](S.md#sr-only)

### Vite

Herramienta de desarrollo y build para frontend, muy rápida, usada como base de muchas SPAs y frameworks.

Aparece en: [04 · Estilos de arquitectura](../04-arquitectura/03-estilos-de-arquitectura.md), [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Rendimiento y seguridad en el frontend](../07-frontend-y-design-systems/12-rendimiento-y-seguridad.md)

### Vitess

Sistema open source que añade sharding horizontal a MySQL; lo creó YouTube.

Aparece en: [06 · Datos distribuidos](../06-system-design/03-datos-distribuidos.md)

### Vitest

Test runner de JavaScript/TypeScript integrado con el ecosistema Vite, rápido y con API compatible con Jest. También incluye fake timers y benchmarks (vitest bench).

Aparece en: [09 · Testing](../09-calidad-operaciones-seguridad/01-testing.md), [09 · Rendimiento](../09-calidad-operaciones-seguridad/10-rendimiento.md)

*vitest bench* → [pytest-benchmark](P.md#pytest-benchmark)

### vLLM

Servidor de inferencia open source para modelos propios, optimizado para aprovechar la GPU con continuous batching.

Aparece en: [06 · Diseñar sistemas con LLMs](../06-system-design/07-disenar-sistemas-con-llms.md)

### VM

*Virtual Machine* · También: máquina virtual, máquinas virtuales

Ordenador simulado por software que virtualiza el hardware y lleva su propio sistema operativo y kernel. Aísla más que un contenedor, pero es más pesada y arranca más despacio.

Aparece en: [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md), [08 · Flujo de trabajo serio con agentes](../08-ingenieria-con-ia/03-flujo-de-trabajo.md), [08 · Seguridad con agentes y código generado](../08-ingenieria-con-ia/05-seguridad.md), [09 · Contenedores y orquestación](../09-calidad-operaciones-seguridad/04-contenedores-y-kubernetes.md)

*vnodes* → [Nodos virtuales](N.md#nodos-virtuales)

*VoiceOver* → [Lector de pantalla](L.md#lector-de-pantalla)

*volver atrás* → [Rollback](R.md#rollback)

### Voraz

También: greedy, .*

Comportamiento por defecto de los cuantificadores de una regex: `.*` intenta coger todo el texto posible antes de ceder.

Aparece en: [01 · Leer lo que no es código de aplicación](../01-leer-codigo/08-leer-lo-que-no-es-codigo-de-aplicacion.md)

### VPC

*Virtual Private Cloud* · También: VNet, Virtual Network, red privada

Red privada y aislada dentro de un proveedor cloud donde colocas tus recursos. En Azure se llama Virtual Network (VNet).

Aparece en: [09 · Infraestructura como código y cloud básico](../09-calidad-operaciones-seguridad/05-infraestructura-como-codigo-y-cloud.md)

### VS Code

También: Visual Studio Code

Editor de código gratuito de Microsoft, muy extendido y ampliable con extensiones. Cursor es un fork (una copia modificada) de VS Code.

Aparece en: [01 · Entrar en un repositorio desconocido](../01-leer-codigo/01-entrar-en-un-repo-desconocido.md), [01 · Herramientas para leer código](../01-leer-codigo/02-herramientas-de-lectura.md), [01 · Plan de práctica](../01-leer-codigo/11-plan-de-practica.md), [08 · Niveles de uso y herramientas](../08-ingenieria-con-ia/01-niveles-y-herramientas.md)

### Vue

También: Composition API, ref, computed, <script setup>

Framework de interfaces con componentes en archivos `.vue`. Su Composition API (`<script setup>`) usa reactividad con `ref` (valor reactivo) y `computed` (valor derivado). La 3.5 es la vigente.

Aparece en: [07 · Componentes: arquitectura, API y pruebas](../07-frontend-y-design-systems/04-componentes.md), [07 · Design-to-code en 2026: Figma, MCP y agentes](../07-frontend-y-design-systems/06-design-to-code-con-ia.md), [07 · Estrategias de renderizado](../07-frontend-y-design-systems/09-estrategias-de-renderizado.md), [07 · Estado, routing y frameworks en 2026](../07-frontend-y-design-systems/10-estado-routing-y-frameworks.md)

*vuelta atrás* → [Backtracking](B.md#backtracking)


[Índice](README.md) · [0-9](0-9.md) · [A](A.md) · [B](B.md) · [C](C.md) · [D](D.md) · [E](E.md) · [F](F.md) · [G](G.md) · [H](H.md) · [I](I.md) · [J](J.md) · [K](K.md) · [L](L.md) · [M](M.md) · [N](N.md) · [O](O.md) · [P](P.md) · [Q](Q.md) · [R](R.md) · [S](S.md) · [T](T.md) · [U](U.md) · [V](V.md) · [W](W.md) · [X](X.md) · [Y](Y.md) · [Z](Z.md)
