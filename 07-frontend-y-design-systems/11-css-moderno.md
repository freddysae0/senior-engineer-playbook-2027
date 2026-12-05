# 11 · CSS moderno

El CSS de 2026 resuelve de forma nativa problemas que hace cinco años exigían preprocesadores, JavaScript o convenciones estrictas. Un agente entrenado con mucho código antiguo puede generar soluciones de 2019; tú tienes que reconocer la herramienta moderna y saber cuándo usarla.

---

### Cascade layers (`@layer`) `Mid`

**Qué es.** `@layer` permite agrupar estilos en capas con un orden de prioridad explícito: `@layer reset, tokens, base, components, utilities;`. Una regla en una capa posterior gana a una de una capa anterior **sin importar la especificidad** del selector. Los estilos fuera de cualquier capa ganan a todos los que están en capas.

**Por qué importa.** Resuelve la guerra de especificidad entre el design system y el producto: el sistema pone sus componentes en una capa y el producto puede sobrescribirlos con selectores simples, sin `!important` ni selectores encadenados. Tailwind v4 usa capas internamente, así que entenderlas explica por qué una utilidad gana o pierde frente a tu CSS.

**Cómo reconocerlo en el código.** Declaración de orden al inicio del CSS (`@layer a, b, c;`), bloques `@layer components { ... }`, `@import url(...) layer(vendor)`. Señal de que hacen falta: `!important` repetido y selectores tipo `.app .page .card .button`.

**Lo que te preguntan.**
- *¿Qué gana: un selector con ID en la capa `base` o una clase en la capa `utilities`?* La clase en `utilities`, si esa capa está declarada después: el orden de capas se evalúa antes que la especificidad.

**Dónde estudiarlo.**
- [MDN: @layer](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@layer): sintaxis y reglas de prioridad con ejemplos. (gratis)

---

### Container queries `Mid`

**Qué es.** Las *container queries* permiten que un componente adapte su estilo al tamaño de su contenedor, no al de la ventana. Se declara un contenedor (`container-type: inline-size`) y se consulta con `@container (min-width: 400px) { ... }`. Existen además unidades relativas al contenedor (`cqi`, `cqw`).

**Por qué importa.** Es la pieza que faltaba para componentes de design system realmente reutilizables: una tarjeta se ve en horizontal cuando tiene sitio y en vertical cuando está en una columna estrecha, sin saber en qué página está. Las *media queries* siguen siendo útiles para el layout global de la página.

**Cómo reconocerlo en el código.** `container-type`, `container-name`, `@container`; en Tailwind, la variante `@container` y prefijos como `@md:`. Señal de que hacen falta: un componente con props tipo `layout="compact"` que el padre tiene que pasar según el ancho de pantalla.

**Lo que te preguntan.**
- *¿Media query o container query para un componente?* Container query si el componente se reutiliza en contextos de ancho distinto; media query para decisiones de layout de página.

**Dónde estudiarlo.**
- [MDN: container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries): guía completa con ejemplos y unidades de contenedor. (gratis)

---

### `:has()` y nesting nativo `Mid`

**Qué es.** `:has()` es el "selector padre": selecciona un elemento según lo que contiene o lo que le sigue. `form:has(input:invalid)` estiliza el formulario si algún input es inválido; `.card:has(img)` cambia la tarjeta si tiene imagen. El **nesting nativo** permite anidar reglas como en Sass (`.card { & .title { ... } }`) sin preprocesador.

**Por qué importa.** `:has()` elimina mucho JavaScript que solo existía para añadir clases a un padre según el estado de un hijo. El nesting reduce la dependencia de Sass. Ambos están disponibles en todos los navegadores principales; aun así, revisa la base de navegadores que debe soportar tu producto.

**Cómo reconocerlo en el código.** `:has(` en selectores; reglas anidadas con `&` en archivos `.css` (no `.scss`). Señal de código antiguo: estados de padre gestionados con `useState` y `className` condicional cuando bastaba con CSS.

**Lo que te preguntan.**
- *¿Cómo mostrarías un borde rojo en un grupo de campos cuando uno es inválido, sin JavaScript?* `.field-group:has(:user-invalid) { border-color: var(--color-border-danger); }`.

**Dónde estudiarlo.**
- [MDN: :has()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:has): referencia con casos de uso. (gratis)
- [MDN: CSS nesting](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Nesting): sintaxis y diferencias con Sass. (gratis)
- [web.dev: Baseline](https://web.dev/baseline): cómo saber si una función de la plataforma está disponible en todos los navegadores principales. (gratis)

---

### Tailwind CSS v4 `Mid`

**Qué es.** Tailwind es un framework de clases utilitarias (`flex`, `p-4`, `text-sm`). La versión 4 (enero de 2025; 4.3 en mayo de 2026) cambió a configuración en CSS: los tokens se declaran en un bloque `@theme` y cada uno genera a la vez una variable CSS y sus utilidades. Usa un motor nuevo mucho más rápido, cascade layers, container queries integradas y colores en OKLCH.

```css
@import "tailwindcss";
@theme {
  --color-action-primary: oklch(0.55 0.2 260);
  --spacing: 0.25rem;
}
/* genera bg-action-primary, text-action-primary... y var(--color-action-primary) */
```

**Por qué importa.** Tailwind es probablemente el estilo que más genera la IA, así que lo leerás a diario. Con v4 el design system y Tailwind se conectan de forma natural: los tokens de `@theme` pueden venir del pipeline de tokens. El riesgo es el de siempre: clases arbitrarias (`bg-[#1e40af]`) y la paleta por defecto usada en lugar de los tokens semánticos.

**Cómo reconocerlo en el código.** v4: `@import "tailwindcss"` y `@theme` en el CSS, sin `tailwind.config.js` (o con uno heredado vía `@config`). v3: `tailwind.config.js` y directivas `@tailwind base/components/utilities`. En revisión: corchetes en clases y colores de paleta (`gray-500`) donde debería haber semánticos.

**Lo que te preguntan.**
- *¿Cómo conectarías tu design system con Tailwind v4?* Generando desde el paquete de tokens un archivo CSS con `@theme` que defina los tokens semánticos, y limitando o eliminando la paleta por defecto para que no se use.
- *¿Ventajas e inconvenientes de las utilidades frente a CSS por componente?* Rapidez, CSS final pequeño y estilos junto al marcado, frente a marcado más ruidoso y facilidad para saltarse el sistema con valores arbitrarios.

**Dónde estudiarlo.**
- [Tailwind CSS v4.0](https://tailwindcss.com/blog/tailwindcss-v4): el anuncio con todos los cambios de la versión 4. (gratis)
- [Tailwind: theme variables](https://tailwindcss.com/docs/theme): cómo funciona `@theme` y cómo reemplazar el tema por defecto. (gratis)
- [Tailwind CSS v4.3](https://tailwindcss.com/blog/tailwindcss-v4-3): la última versión menor a la fecha. (gratis)

---

### CSS Modules y alternativas `Junior`

**Qué es.** **CSS Modules** son archivos `.module.css` cuyas clases se transforman en nombres únicos en build, de modo que no colisionan entre componentes. Se importan como objeto: `import s from './Card.module.css'` y `className={s.title}`. Es CSS normal con ámbito local, sin coste en runtime. Otras opciones que encontrarás: Sass, CSS-in-JS en runtime (styled-components, Emotion), CSS-in-JS sin runtime (vanilla-extract, Panda CSS, StyleX) y Tailwind.

**Por qué importa.** La elección de técnica de estilos afecta a rendimiento y a la compatibilidad con Server Components: el CSS-in-JS en runtime necesita JavaScript en el cliente y encaja mal con RSC, por eso muchos equipos migran a CSS Modules, a soluciones sin runtime o a Tailwind. Para un design system, lo importante es que cualquier técnica consuma los mismos tokens (normalmente como variables CSS).

**Cómo reconocerlo en el código.** Archivos `*.module.css`; `styled.div` o `css` de Emotion (runtime); `*.css.ts` (vanilla-extract); `styled-system/` generado (Panda). Mezclar tres técnicas en un repo es señal de deuda.

**Lo que te preguntan.**
- *¿Por qué el CSS-in-JS en runtime encaja mal con Server Components?* Porque genera los estilos ejecutando JavaScript en el cliente, y los Server Components no se ejecutan en el cliente.

**Dónde estudiarlo.**
- [CSS Modules](https://github.com/css-modules/css-modules): la especificación y su motivación. (gratis)
