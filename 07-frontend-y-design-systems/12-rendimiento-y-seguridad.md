# 12 · Rendimiento y seguridad en el frontend

El código generado por IA tiende a funcionar a la primera y a pesar demasiado: importa librerías enteras, carga imágenes sin optimizar, hace trabajo pesado en cada clic y, de vez en cuando, inserta HTML sin sanear. Este archivo cubre cómo medir el rendimiento y qué riesgos de seguridad tienes que reconocer en una revisión.

---

### Core Web Vitals: LCP, INP y CLS `Junior`

**Qué es.** Las *Core Web Vitals* son las tres métricas de experiencia de usuario que Google usa como referencia, medidas en el percentil 75 de usuarios reales:

- **LCP** (*Largest Contentful Paint*): cuánto tarda en pintarse el elemento principal. Bueno: ≤ 2,5 s.
- **INP** (*Interaction to Next Paint*): latencia de las interacciones (clic, tecla, toque) hasta el siguiente pintado, considerando todas las de la visita. Bueno: ≤ 200 ms. Sustituyó a FID en marzo de 2024.
- **CLS** (*Cumulative Layout Shift*): cuánto se mueve el contenido inesperadamente. Bueno: ≤ 0,1.

**Por qué importa.** Son el lenguaje común entre ingeniería, producto y SEO. INP es la que más castiga el JavaScript excesivo: hidratación pesada, manejadores de eventos lentos y renders innecesarios. Distingue datos de laboratorio (Lighthouse en tu máquina) de datos de campo (usuarios reales, CrUX o tu propio RUM): una página con 100 en Lighthouse puede tener mal INP en móviles de gama baja.

**Cómo reconocerlo en el código.** La librería `web-vitals` enviando métricas a analítica; presupuestos de rendimiento en CI; imágenes con `width` y `height` (evitan CLS); la imagen principal con `fetchpriority="high"` y sin `loading="lazy"` (mejora LCP); manejadores que ceden el hilo antes de trabajo pesado (mejora INP).

**Lo que te preguntan.**
- *¿Qué mide INP y cómo lo mejorarías?* La latencia de las interacciones; se mejora reduciendo el trabajo en los manejadores, troceando tareas largas, evitando renders innecesarios y enviando menos JavaScript.
- *¿Por qué el CLS sube al cargar una fuente o un anuncio?* Porque el contenido cambia de tamaño al llegar; se evita reservando espacio y ajustando las métricas de la fuente de respaldo.

**Dónde estudiarlo.**
- [web.dev: Web Vitals](https://web.dev/articles/vitals): definición de las métricas y umbrales. (gratis)
- [web.dev: Interaction to Next Paint](https://web.dev/articles/inp): cómo se calcula INP. (gratis)
- [web.dev: Optimize INP](https://web.dev/articles/optimize-inp): técnicas concretas para mejorarlo. (gratis)
- [Lighthouse](https://developer.chrome.com/docs/lighthouse/overview): la herramienta de auditoría de laboratorio integrada en Chrome. (gratis)

---

### Bundle splitting y peso del JavaScript `Mid`

**Qué es.** El *bundle* es el JavaScript que el bundler (Vite, Turbopack, webpack, Rolldown) genera para el navegador. **Code splitting** lo divide en trozos que se cargan cuando hacen falta: por ruta (automático en los meta-frameworks) o por componente con `import()` dinámico (`React.lazy`, `next/dynamic`). **Tree shaking** elimina el código no usado si los módulos son ESM y no tienen efectos secundarios.

**Por qué importa.** Cada kilobyte de JavaScript hay que descargarlo, parsearlo y ejecutarlo, y eso cuesta más en móviles. Errores frecuentes en código generado: importar una librería entera para usar una función (`import _ from 'lodash'`), añadir dependencias pesadas para tareas que la plataforma ya resuelve (fechas con `Intl`, peticiones con `fetch`), o marcar como `'use client'` un árbol entero por un botón.

**Cómo reconocerlo en el código.** Revisa los cambios en `package.json` de cada PR (¿hacía falta esa dependencia?), usa el analizador de bundle del framework, busca imports de barril (`index.ts` que reexporta todo) y componentes pesados (editores, gráficos, mapas) cargados de forma estática en la página inicial.

**Lo que te preguntan.**
- *La página tarda en ser interactiva. ¿Qué miras primero?* El tamaño y composición del bundle inicial (analizador), qué se hidrata, y tareas largas en el panel Performance de las DevTools.

**Dónde estudiarlo.**
- [Vercel: How we optimized package imports in Next.js](https://vercel.com/blog/how-we-optimized-package-imports-in-next-js): por qué los imports de barril inflan el bundle y cómo se mitiga. (gratis)

---

### Imágenes `Junior`

**Qué es.** Las imágenes suelen ser la mayor parte del peso de una página y el elemento LCP. Buenas prácticas: formatos modernos (AVIF, WebP), tamaños responsivos con `srcset` y `sizes`, dimensiones explícitas, `loading="lazy"` para las que están fuera de pantalla, prioridad alta para la imagen principal, y un CDN de imágenes o el componente del framework (`next/image`, `<Image>` de Astro o Nuxt) que automatiza todo eso.

**Por qué importa.** Una imagen hero de 3 MB arruina el LCP aunque el resto esté optimizado. Y una imagen sin dimensiones provoca saltos de layout. Son errores fáciles de detectar y de alto impacto.

**Cómo reconocerlo en el código.** `<img>` sin `width`/`height` ni `alt`; imágenes de gran tamaño en `public/`; la imagen principal con `loading="lazy"` (retrasa el LCP); ausencia de `srcset` en imágenes grandes.

**Lo que te preguntan.**
- *¿Pondrías `loading="lazy"` en todas las imágenes?* No en la principal visible al cargar: retrasaría el LCP. Solo en las que están fuera de la primera pantalla.

**Dónde estudiarlo.**
- [web.dev: Learn Images](https://web.dev/learn/images): curso gratuito sobre formatos, imágenes responsivas y rendimiento. (gratis)

---

### XSS en el frontend `Mid`

**Qué es.** *Cross-site scripting* (XSS) es la inyección de JavaScript de un atacante en tu página, que se ejecuta con los permisos del usuario (lee su sesión, hace peticiones en su nombre). Los frameworks modernos escapan por defecto el texto interpolado (`{texto}` en JSX, `{{ }}` en Vue), así que el riesgo se concentra en las vías de escape: `dangerouslySetInnerHTML`, `v-html`, `{@html}`, `innerHTML`, URLs con `javascript:` en `href`, y construir HTML con strings.

**Por qué importa.** Un agente que tiene que "mostrar el contenido formateado" de un comentario usará `dangerouslySetInnerHTML` sin pensarlo. Tu revisión debe detectar cada vía de escape y exigir saneamiento (DOMPurify o un renderizador de Markdown seguro) o una alternativa que no necesite HTML crudo.

**Cómo reconocerlo en el código.** Busca `dangerouslySetInnerHTML`, `v-html`, `{@html`, `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval`, `new Function` y `href={userInput}`. Comprueba si el dato viene del usuario o de terceros, y si pasa por un saneador antes.

**Lo que te preguntan.**
- *¿React te protege de XSS?* Escapa el texto interpolado, pero no protege `dangerouslySetInnerHTML`, las URLs `javascript:` en atributos ni el código que manipula el DOM directamente.

**Dónde estudiarlo.**
- [OWASP: Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html): reglas de codificación y saneamiento por contexto. (gratis)
- [React: dangerouslySetInnerHTML](https://react.dev/reference/react-dom/components/common#dangerously-setting-the-inner-html): la documentación oficial y su advertencia. (gratis)

---

### Content Security Policy y Trusted Types `Senior`

**Qué es.** La **Content Security Policy** (CSP) es una cabecera HTTP que le dice al navegador de dónde puede cargar scripts, estilos, imágenes y conexiones. Una **CSP estricta** basada en *nonces* o *hashes* (`script-src 'nonce-abc' 'strict-dynamic'`) impide ejecutar scripts inyectados aunque exista una vulnerabilidad XSS. **Trusted Types** va un paso más allá: obliga a que las APIs peligrosas del DOM (`innerHTML`, etc.) solo acepten objetos creados por una política aprobada. React 19.3 añadió soporte para Trusted Types.

**Por qué importa.** Es defensa en profundidad: asumes que algún día se colará un XSS y limitas su impacto. Desplegar CSP en una aplicación existente es un proyecto (scripts en línea, terceros, analítica), por eso se empieza en modo `Content-Security-Policy-Report-Only` para ver qué se rompería. Las decisiones de arquitectura (SSR con nonces por petición, qué terceros se permiten) son de nivel senior.

**Cómo reconocerlo en el código.** Cabecera `Content-Security-Policy` en el servidor, el proxy o la configuración del framework; nonces generados por petición y pasados a los `<script>`; `require-trusted-types-for 'script'` en la política. Señales de una CSP que no protege: `'unsafe-inline'` y `'unsafe-eval'` en `script-src`, o comodines (`*`).

**Lo que te preguntan.**
- *¿Por qué una CSP con lista de dominios es débil?* Porque cualquier dominio permitido que sirva JavaScript controlable (un CDN público, un JSONP) sirve para saltársela; las políticas con nonces o hashes no dependen de listas.
- *¿Cómo desplegarías CSP sin romper producción?* Primero en modo solo reporte, recoger violaciones, ajustar, y después aplicar.

**Dónde estudiarlo.**
- [web.dev: Mitigate XSS with a strict CSP](https://web.dev/articles/strict-csp): cómo construir una CSP con nonces o hashes y desplegarla. (gratis)
- [MDN: Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP): guía completa de directivas. (gratis)
- [MDN: Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API): cómo funcionan las políticas de Trusted Types. (gratis)
- [OWASP: XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html): complementa la CSP con las reglas de codificación de salida. (gratis)
