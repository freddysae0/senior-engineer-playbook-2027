# 10 · Estado, routing y frameworks en 2026

Cuando lees una aplicación frontend, tres preguntas te orientan rápido: dónde vive cada dato (estado), cómo se decide qué pantalla se muestra (routing) y qué framework impone las reglas. Este archivo da el mapa, sin entrar en la sintaxis de cada herramienta.

---

### Tipos de estado: local, de servidor y global `Mid`

**Qué es.** No todo el estado es igual, y mezclarlo es la fuente de muchos bugs:

- **Estado local de UI**: si un menú está abierto, el texto de un input. Vive en el componente (`useState`, `ref` en Vue, `$state` en Svelte, `signal` en Angular).
- **Estado de servidor**: datos cuya fuente de verdad está en el backend (usuarios, pedidos). Es una caché: puede quedar obsoleto, hay que revalidarlo, deduplicar peticiones y gestionar carga y error. Lo resuelven librerías como **TanStack Query** (o SWR, o los loaders del framework).
- **Estado global de cliente**: lo que comparten muchas pantallas y no viene del servidor (tema, preferencias, un carrito antes de guardarse). Context, Zustand, Pinia, stores de Svelte o signals.
- **Estado en la URL**: filtros, página, pestaña activa. Es estado compartible y que sobrevive a recargar.

**Por qué importa.** El error clásico, y muy frecuente en código generado, es copiar datos del servidor en un store global con `useEffect` + `fetch` + `setState`: aparecen condiciones de carrera, datos obsoletos y spinners duplicados. La decisión que te permite tomar: datos del servidor en una capa de caché de servidor; estado de UI lo más local posible; filtros en la URL; global solo lo imprescindible.

**Cómo reconocerlo en el código.** Bien: `useQuery({ queryKey, queryFn })` con claves consistentes, invalidación tras mutaciones, parámetros de búsqueda en la URL. Mal: `useEffect` con `fetch` sin cancelar, el mismo dato en tres stores, un store global con flags `isLoading` por cada petición, estado derivado guardado en lugar de calculado.

**Lo que te preguntan.**
- *¿Por qué no guardar la respuesta de la API en Redux o Zustand?* Porque es estado de servidor: necesita caché, revalidación, deduplicación y gestión de errores, que una librería de estado de servidor ya resuelve.
- *¿Dónde guardarías los filtros de una tabla?* En la URL, para que se puedan compartir, recargar y navegar con atrás y adelante.

**Dónde estudiarlo.**
- [TanStack Query: overview](https://tanstack.com/query/latest/docs/framework/react/overview): por qué el estado de servidor es distinto y qué resuelve la librería. (gratis)
- [Practical React Query, de TkDodo](https://tkdodo.eu/blog/practical-react-query): serie de artículos del mantenedor sobre cómo usarla bien en proyectos reales. (gratis)

---

### Routing `Junior`

**Qué es.** El router decide qué componentes se muestran según la URL. Los meta-frameworks actuales usan **routing basado en archivos** (la estructura de carpetas define las rutas: `app/products/[id]/page.tsx` en Next.js, `src/routes/products/[id]/+page.svelte` en SvelteKit), con **layouts anidados** que se conservan al navegar, **loaders** que cargan datos antes de pintar la ruta y **división de código por ruta** automática.

**Por qué importa.** Leer la estructura de rutas es la forma más rápida de entender una aplicación. También es donde se toman decisiones de rendimiento (qué se precarga, qué se carga en paralelo) y de seguridad (dónde se comprueba la autenticación; nunca solo en el cliente).

**Cómo reconocerlo en el código.** Carpetas `app/`, `pages/`, `routes/`, `src/routes/`; archivos con nombres especiales (`page`, `layout`, `loading`, `error`, `+page`, `+layout`, `route`); segmentos dinámicos entre corchetes; `proxy.ts` (antes `middleware.ts`) en Next.js 16 para lógica antes de la ruta.

**Lo que te preguntan.**
- *¿Dónde comprobarías que un usuario puede ver una ruta?* En el servidor (loader, layout de servidor o proxy) y otra vez en el acceso a datos; ocultar enlaces en el cliente no es seguridad.

**Dónde estudiarlo.**
- [React Router](https://reactrouter.com/): documentación del router más usado en React, con modos librería y framework. (gratis)

---

### Frameworks en 2026: qué hay que saber de cada uno `Mid`

**Qué es.** El panorama a diciembre de 2026, en lo que importa para leer código:

- **React 19.3**: Server Components, Actions, `use`, React Compiler (memoiza automáticamente, menos `useMemo` manual), View Transitions estables desde la 19.3. Gobernanza en la React Foundation (Linux Foundation) desde 2026.
- **Next.js 16.x** (16.5 en diciembre de 2026): App Router con RSC, Turbopack por defecto, Cache Components (`'use cache'`), `proxy.ts`. Publica parches de seguridad con frecuencia: mantenerse al día es obligatorio.
- **React Router 8** (junio de 2026): continuación de Remix 2 en modo framework, con loaders y actions; v6 y Remix 2 llegaron a fin de vida. **Remix 3** es un proyecto nuevo, en beta, que se aleja de React.
- **Vue 3.5 / Nuxt 4**: Composition API y reactividad con `ref`/`computed`. Vue 3.6 con Vapor Mode (compilación sin DOM virtual) sigue en release candidate.
- **Svelte 5 / SvelteKit 3** (SvelteKit 3 desde octubre de 2026): reactividad explícita con *runes* (`$state`, `$derived`, `$effect`).
- **Angular 22** (junio de 2026): signals como modelo de reactividad, aplicaciones sin zone.js por defecto, Signal Forms estables.
- **Astro 7**: sitios de contenido con islas y mínimo JavaScript.

La tendencia común es la **reactividad de grano fino con signals** (Angular, Svelte, Vue, Solid, Preact) y el renderizado en servidor por defecto.

**Por qué importa.** No necesitas dominar todos, pero sí reconocer el modelo de reactividad de cada uno para leer su código y detectar errores típicos: dependencias mal declaradas en React, efectos que deberían ser valores derivados en Svelte, suscripciones que no se limpian. Y para elegir: el framework que conoce el equipo y tiene buen soporte en las herramientas de IA suele ganar a uno técnicamente superior.

**Cómo reconocerlo en el código.** React: `.tsx`, hooks `use*`. Vue: `.vue` con `<script setup>`. Svelte: `.svelte` con `$state`. Angular: decoradores `@Component`, `signal()`, `computed()`. Astro: `.astro`. El `package.json` te dice framework y versión en segundos.

**Lo que te preguntan.**
- *¿Qué son los signals y por qué los adoptan tantos frameworks?* Valores reactivos que saben quién los lee; al cambiar, actualizan solo lo que depende de ellos, sin volver a ejecutar componentes enteros.
- *¿Qué cambia el React Compiler en el código que revisas?* Menos `useMemo`, `useCallback` y `memo` manuales; el compilador memoiza si el código respeta las reglas de React (pureza, no mutar props ni estado).

**Dónde estudiarlo.**
- [React 19.3](https://react.dev/blog/2026/09/09/react-19-3): novedades de la versión vigente. (gratis)
- [React Compiler](https://react.dev/learn/react-compiler): qué hace y qué reglas exige al código. (gratis)
- [Next.js 16.5](https://nextjs.org/blog/next-16-5): última versión de Next.js a la fecha. (gratis)
- [React Router v8](https://remix.run/blog/react-router-v8): anuncio con cambios y fin de vida de versiones anteriores. (gratis)
- [Svelte: runes](https://svelte.dev/docs/svelte/what-are-runes): el modelo de reactividad de Svelte 5. (gratis)
- [Angular: signals](https://angular.dev/guide/signals): la guía oficial de reactividad en Angular. (gratis)
- [Angular: Signal Forms](https://angular.dev/guide/forms/signals/overview): formularios basados en signals, estables desde Angular 22. (gratis)
- [Vue](https://vuejs.org/) y [Nuxt](https://nuxt.com/): documentación oficial. (gratis)
