# 09 · Estrategias de renderizado

Decidir dónde y cuándo se genera el HTML es una de las decisiones de arquitectura frontend con más impacto en rendimiento, coste y complejidad. Un agente elegirá lo que vea en el repo o lo más popular; tú tienes que saber si encaja con el producto.

---

### CSR, SSR, SSG e ISR `Junior`

**Qué es.** Las cuatro estrategias clásicas:

- **CSR** (*client-side rendering*): el servidor envía un HTML casi vacío y JavaScript construye la página en el navegador. Típico de SPAs con Vite.
- **SSR** (*server-side rendering*): el servidor genera el HTML en cada petición; el navegador lo muestra y luego lo **hidrata** (conecta eventos y estado ejecutando el mismo código en el cliente).
- **SSG** (*static site generation*): el HTML se genera en build y se sirve desde CDN.
- **ISR** (*incremental static regeneration*): páginas estáticas que se regeneran en segundo plano pasado un tiempo o bajo demanda, sin rehacer todo el sitio.

**Por qué importa.** Cada una cambia el reparto de coste: CSR es barato en servidor pero lento en el primer pintado y peor para SEO; SSR da HTML rápido pero cuesta cómputo por petición y añade la hidratación; SSG es lo más rápido y barato pero solo vale para contenido que cambia poco; ISR es un punto medio con complejidad de caché. La hidratación es el coste oculto: el usuario ve la página pero no puede interactuar hasta que el JavaScript termina.

**Cómo reconocerlo en el código.** CSR: `index.html` con `<div id="root">` y todo el código en `src/`. SSR/SSG/ISR: un meta-framework (Next.js, Nuxt, SvelteKit, Astro, React Router en modo framework) con funciones que se ejecutan en servidor, opciones como `revalidate`, `generateStaticParams` o `prerender`.

**Lo que te preguntan.**
- *¿Qué estrategia usarías para un blog, un panel interno y una tienda?* Blog: SSG. Panel interno detrás de login: CSR o SSR sin preocuparse por SEO. Tienda: SSG/ISR para catálogo y SSR o streaming para carrito y datos personalizados.
- *¿Qué es la hidratación y por qué cuesta?* Volver a ejecutar en el cliente el código de los componentes para asociar eventos y estado al HTML ya recibido; cuesta descargar, parsear y ejecutar ese JavaScript.

**Dónde estudiarlo.**
- [web.dev: Rendering on the Web](https://web.dev/articles/rendering-on-the-web): comparativa clásica de estrategias con sus trade-offs. (gratis)

---

### Streaming y React Server Components `Mid`

**Qué es.** **Streaming SSR** envía el HTML en trozos: la estructura y lo rápido primero, y las partes lentas (envueltas en `<Suspense>`) cuando sus datos están listos. **React Server Components** (RSC) son componentes que solo se ejecutan en el servidor: pueden leer bases de datos o archivos directamente y su código no se envía al navegador. Los componentes interactivos se marcan con `'use client'` y forman "islas" de cliente dentro del árbol. Las **Server Functions** (`'use server'`) permiten llamar a código de servidor desde el cliente. Next.js (App Router, versión 16.5 en diciembre de 2026) es la implementación más usada; React 19.3 (septiembre de 2026) es la versión vigente de React.

**Por qué importa.** RSC reduce el JavaScript enviado y simplifica el acceso a datos, pero mueve la frontera cliente-servidor dentro del árbol de componentes, y eso genera errores nuevos: importar código de servidor en un componente de cliente, pasar props no serializables, filtrar secretos al cliente o exponer una Server Function sin comprobar permisos (son endpoints públicos). En diciembre de 2025 se publicaron vulnerabilidades críticas en el protocolo de RSC: es una superficie de seguridad que hay que mantener parcheada.

**Cómo reconocerlo en el código.** Directivas `'use client'` y `'use server'` al inicio de archivos; componentes `async` que hacen `await` de datos; `<Suspense fallback>` alrededor de partes lentas; `import 'server-only'` para impedir que un módulo llegue al cliente; en Next.js 16, `'use cache'` y Cache Components.

**Lo que te preguntan.**
- *¿Qué diferencia hay entre SSR y Server Components?* SSR genera HTML de componentes que después se hidratan en el cliente; los Server Components nunca se hidratan ni envían su código, solo su resultado.
- *¿Qué revisas en una Server Function?* Autenticación, autorización y validación de entrada, igual que en cualquier endpoint, porque cualquiera puede llamarla.

**Dónde estudiarlo.**
- [React: Server Components](https://react.dev/reference/rsc/server-components): la referencia oficial del modelo. (gratis)
- [Next.js: Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components): cómo se combinan en la práctica y dónde poner la frontera. (gratis)
- [React 19.3](https://react.dev/blog/2026/09/09/react-19-3): novedades de la versión vigente (View Transitions estables, Fragment Refs, Trusted Types). (gratis)

---

### Islands y resumability `Senior`

**Qué es.** Dos enfoques para no hidratar toda la página:

- **Islands architecture**: la página es HTML estático y solo ciertas "islas" interactivas cargan JavaScript, cada una de forma independiente y con su propia estrategia (al cargar, al ser visibles, al estar el navegador libre). Astro es el ejemplo principal (versión 7 desde junio de 2026), y permite islas de React, Vue, Svelte u otros en la misma página.
- **Resumability**: en lugar de volver a ejecutar los componentes en el cliente, el servidor serializa el estado y los manejadores en el HTML y el cliente "reanuda" la ejecución descargando el código de un manejador solo cuando el usuario interactúa con él. Qwik es el ejemplo principal.

**Por qué importa.** Para sitios de contenido (marketing, documentación, e-commerce con poca interacción) estos modelos envían mucho menos JavaScript que una SPA o un SSR con hidratación completa. El trade-off es la complejidad cuando la aplicación es muy interactiva y comparte estado entre islas. Saber que existen te permite cuestionar un "hagámoslo en Next" por inercia para un sitio que es 90 % contenido.

**Cómo reconocerlo en el código.** Astro: archivos `.astro` y directivas `client:load`, `client:visible`, `client:idle` en los componentes interactivos. Qwik: el sufijo `$` en funciones (`component$`, `onClick$`) que marca puntos de carga diferida.

**Lo que te preguntan.**
- *¿Qué problema resuelven las islas?* El coste de hidratar una página entera cuando solo unas pocas partes son interactivas.
- *¿Diferencia entre hidratación y resumability?* La hidratación vuelve a ejecutar los componentes en el cliente; la resumability retoma el estado serializado y descarga código solo cuando hace falta.

**Dónde estudiarlo.**
- [Islands Architecture, de Jason Miller](https://jasonformat.com/islands-architecture/): el artículo que dio nombre al patrón. (gratis)
- [Astro: islands](https://docs.astro.build/en/concepts/islands/): cómo se implementan las islas y sus directivas de carga. (gratis)
- [Qwik: resumable](https://qwik.dev/docs/concepts/resumable/): explicación de la resumability frente a la hidratación. (gratis)
