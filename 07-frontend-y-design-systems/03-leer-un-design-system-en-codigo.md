# 03 · Cómo leer un design system en código

La mayoría del trabajo con un design system en 2026 es de lectura: revisar un PR generado por un agente, entender por qué una pantalla se ve distinta en modo oscuro o decidir si un componente nuevo debe ir al sistema. Este archivo es una guía práctica para orientarte en un repo desconocido.

---

### Dónde están los tokens y cómo se generan `Junior`

**Qué es.** Antes de revisar cualquier UI, localiza la fuente de verdad de los tokens y el paso que los convierte en código. Lugares habituales:

- Un paquete propio en un monorepo: `packages/tokens/`, `packages/design-tokens/`.
- Archivos `*.tokens.json` o `tokens/**/*.json` (fuente) y `dist/`, `build/` o `generated/` (salida).
- Configuración de build: `style-dictionary.config.*`, `terrazzo.config.*`.
- En proyectos con Tailwind v4: un bloque `@theme { ... }` en el CSS principal; en v3: `tailwind.config.js` con `theme.extend`.
- En CSS-in-JS: un objeto `theme` exportado y pasado a un `ThemeProvider`.

**Por qué importa.** Si editas o apruebas cambios en el archivo generado en vez de en la fuente, el cambio desaparece en el siguiente build. Y si no sabes dónde están los tokens, no puedes saber si un valor del PR debería ser uno.

**Cómo reconocerlo en el código.** Busca en el repo `--color-`, `$value`, `@theme`, `createTheme` o `tokens`. Mira el `package.json` raíz: un script `build:tokens` o `tokens` indica que hay pipeline. Los archivos generados suelen llevar una cabecera que dice que no se editen a mano.

**Lo que te preguntan.**
- *Llegas a un repo nuevo. ¿Cómo averiguas qué tokens existen?* Buscar la fuente (JSON o `@theme`), leer la configuración del build para saber qué salidas hay y abrir el Storybook o sitio de documentación si existe.

**Dónde estudiarlo.**
- [Tailwind CSS: theme variables](https://tailwindcss.com/docs/theme): cómo Tailwind v4 define los tokens en `@theme` y los expone como variables CSS y utilidades. (gratis)
- [Primer primitives](https://github.com/primer/primitives): repo real donde ver la estructura fuente → build → salidas. (gratis)

---

### Cómo se consumen los tokens `Mid`

**Qué es.** Hay tres formas principales de consumir tokens en web, y un repo puede mezclarlas:

1. **Variables CSS** (*custom properties*): `color: var(--color-text-default)`. Funcionan en cualquier framework, se resuelven en runtime y permiten theming sin JavaScript.
2. **Utilidades** (Tailwind u otras): `class="bg-action-primary p-4"`. En Tailwind v4 cada token de `@theme` genera la variable CSS y la clase.
3. **Constantes JS/TS**: `import { color } from '@empresa/tokens'`. Útiles para canvas, gráficos o React Native, pero se resuelven en build: no cambian con el tema salvo que se lean de variables.

En móvil, lo equivalente son colores y estilos generados para SwiftUI (`Color.actionPrimary`) o para Compose (`MaterialTheme.colorScheme.primary`).

**Por qué importa.** La forma de consumo define qué puede romperse. Un componente que importa el valor hex desde JS no cambiará en modo oscuro aunque el CSS sí lo haga. Al revisar código generado por IA, comprueba que usa la misma vía que el resto del repo.

**Cómo reconocerlo en el código.** `var(--` en CSS o en estilos inline; clases de Tailwind con nombres de tokens semánticos (`text-muted`, `bg-surface`) frente a nombres de paleta (`text-gray-500`); imports de `@empresa/tokens`.

**Lo que te preguntan.**
- *¿Por qué las variables CSS facilitan el theming?* Porque se resuelven en el navegador según el selector que aplique; cambiar un atributo en `<html>` recalcula todo sin volver a renderizar componentes.

**Dónde estudiarlo.**
- [MDN: usar propiedades personalizadas (variables CSS)](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascading_variables/Using_custom_properties): herencia, valores por defecto con `var(--x, fallback)` y cascada. (gratis)

---

### Detectar valores "mágicos" en una revisión `Mid`

**Qué es.** Un valor mágico es un literal de diseño que debería ser un token: `#3b82f6`, `rgb(...)`, `padding: 13px`, `font-size: 15px`, `z-index: 9999`, `box-shadow: 0 2px 4px ...`, un `border-radius: 6px` suelto. También cuentan las clases arbitrarias de Tailwind (`bg-[#1e40af]`, `mt-[13px]`) y los primitivos usados donde tocaba un semántico (`text-blue-600` en un enlace).

**Por qué importa.** Es el error más frecuente en UI generada por IA: el modelo ve una captura o un diseño y copia valores exactos en lugar de buscar el token más cercano. Cada valor mágico es una pantalla que no seguirá el modo oscuro, que no cambiará con la marca y que hará que el próximo cambio de diseño sea una búsqueda manual.

**Cómo reconocerlo en el código.** Qué mirar en el diff de un PR:

- Colores literales (`#`, `rgb(`, `hsl(`, `oklch(`) fuera del paquete de tokens.
- Números de espaciado que no están en la escala (13px, 15px, 22px).
- Clases arbitrarias de Tailwind con corchetes.
- `style={{ ... }}` con valores de diseño.
- Primitivos en componentes (`--color-blue-600`) en lugar de semánticos.
- Un `z-index` o `shadow` que no viene de una escala.

Automatízalo: reglas de Stylelint como `stylelint-declaration-strict-value` exigen variables en propiedades concretas; en Tailwind puedes limitar el tema para que la paleta por defecto no exista. Un linter atrapa lo obvio; la revisión humana decide si el valor revela un token que falta.

**Lo que te preguntan.**
- *Ves `padding: 14px` en un PR. ¿Qué haces?* Preguntar qué token pretendía usar. Si el diseño de verdad necesita 14px y no existe en la escala, la conversación es con diseño: o se ajusta a 12/16 o se añade un token. No se acepta el literal.
- *¿Cómo evitarías que vuelva a pasar?* Lint en CI que falle con literales en propiedades de color y espaciado, y dar al agente acceso a los tokens (archivo o servidor MCP) e instrucciones en el `AGENTS.md`.

**Dónde estudiarlo.**
- [stylelint-declaration-strict-value](https://github.com/AndyOGo/stylelint-declaration-strict-value): plugin que obliga a usar variables o funciones en propiedades como `color` o `z-index`. (gratis)

---

### Leer la API de los componentes del sistema `Mid`

**Qué es.** Además de los tokens, un repo con design system tiene componentes con una API pensada para limitar opciones: props `variant`, `size`, `tone` con valores cerrados; slots o subcomponentes (`<Card.Header>`); y pocas vías de escape (`className`, `asChild`, `style`). Leer esa API te dice qué se considera uso correcto.

**Por qué importa.** El código generado tiende a usar las vías de escape: pasar `className="bg-red-500"` a un `<Button>` en lugar de `variant="danger"`. Técnicamente funciona; en la práctica crea una variante no documentada. Saber leer los tipos de las props te permite pedir el cambio con fundamento.

**Cómo reconocerlo en el código.** Tipos como `variant: 'primary' | 'secondary' | 'ghost'`; funciones `cva(...)` que enumeran variantes; componentes que no aceptan `className` a propósito. Señales de abuso: `className` largos sobre componentes del sistema, `!important`, estilos que sobrescriben el estado `:focus-visible`.

**Lo que te preguntan.**
- *¿Debe un componente de sistema aceptar `className`?* Es un trade-off: sin él, el sistema bloquea casos legítimos de layout (márgenes, posición); con él, invita a romper la apariencia. Una solución habitual es aceptarlo para layout y documentar que no se usa para color o tipografía.

**Dónde estudiarlo.**
- [cva (Class Variance Authority)](https://cva.style/): la librería que muchos repos usan para declarar variantes tipadas sobre clases CSS. (gratis)
