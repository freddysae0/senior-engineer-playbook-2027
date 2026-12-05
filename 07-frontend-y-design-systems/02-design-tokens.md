# 02 · Design tokens a fondo

Los *design tokens* son la parte del design system que más impacto tiene cuando la IA escribe el código: un agente que conoce `color.action.primary` genera UI consistente; uno que solo ve `#2563eb` copia hex por todas partes. Este archivo explica qué son, cómo se organizan, el estándar que los describe y cómo viajan de Figma al código.

---

### Qué es un design token `Junior`

**Qué es.** Un *design token* es una decisión de diseño con nombre, guardada en un formato neutral (normalmente JSON) para que cualquier plataforma la consuma: un color, un espaciado, una tipografía, una duración de animación, una sombra. El nombre expresa la intención (`color.text.danger`) y el valor es el detalle (`#b91c1c`). Desde un único archivo de tokens se generan variables CSS, constantes de Swift, recursos de Android o temas de Tailwind.

**Por qué importa.** Sin tokens, cambiar el color principal es una búsqueda y reemplazo en cinco repos y tres plataformas. Con tokens es un cambio en un archivo, revisado en un PR y publicado como versión. Además, los tokens son el vocabulario que comparten diseño, código e IA: si los nombres son buenos, el agente elige el correcto.

**Cómo reconocerlo en el código.** Archivos `*.tokens.json` o `tokens/*.json` con claves `$value` y `$type`; un paso de build (Style Dictionary, Terrazzo) que genera `variables.css` o `tokens.ts`; uso de `var(--color-...)` en CSS en lugar de literales.

**Lo que te preguntan.**
- *¿Qué diferencia hay entre un token y una variable CSS?* El token es la decisión independiente de plataforma; la variable CSS es una de sus salidas. El mismo token genera también un `UIColor` en iOS o un recurso en Android.

**Dónde estudiarlo.**
- [Style Dictionary: qué son los design tokens](https://styledictionary.com/info/tokens/): explicación corta de los tokens como fuente única para varias plataformas, de la herramienta más usada para transformarlos. (gratis)
- [Material Design 3: design tokens](https://m3.material.io/foundations/design-tokens/overview): cómo un sistema grande organiza sus tokens de referencia, de sistema y de componente. (gratis)

---

### Niveles de tokens: primitivos, semánticos y de componente `Mid`

**Qué es.** Los sistemas maduros organizan los tokens en capas que se referencian entre sí:

1. **Primitivos** (también llamados globales, base o *reference tokens*): la paleta completa sin intención. `color.blue.600 = #2563eb`, `space.4 = 16px`. No se usan directamente en componentes.
2. **Semánticos** (alias o *system tokens*): nombran un uso. `color.action.primary.bg → {color.blue.600}`, `color.text.danger → {color.red.700}`. Son los que consume casi todo el código y los que cambian entre temas.
3. **De componente** (opcional): decisiones específicas de una pieza. `button.primary.bg → {color.action.primary.bg}`. Permiten ajustar un componente sin tocar el resto.

**Por qué importa.** Las capas son lo que hace posible el *theming*: el modo oscuro solo reasigna los semánticos a otros primitivos, sin tocar componentes. El trade-off es el número de tokens: tres capas completas pueden sumar miles. Muchos equipos usan primitivos y semánticos, y reservan tokens de componente para las piezas que realmente se personalizan por marca.

**Cómo reconocerlo en el código.** Archivos separados (`primitives.tokens.json`, `semantic.tokens.json`) o grupos de primer nivel con esos nombres; valores que son referencias entre llaves (`"{color.blue.600}"`) en la capa semántica. Señal de alarma: componentes que usan primitivos directamente (`var(--color-blue-600)` en un botón) porque eso rompe el modo oscuro.

**Lo que te preguntan.**
- *¿Por qué no usar directamente `blue-600` en el botón?* Porque en modo oscuro o en otra marca el botón no debe ser `blue-600`. El token semántico expresa "color de acción principal" y cada tema decide qué primitivo le corresponde.
- *¿Cuándo crearías tokens de componente?* Cuando hay varias marcas o clientes que necesitan cambiar un componente concreto sin alterar el significado global del semántico.

**Dónde estudiarlo.**
- [Atlassian: design tokens](https://atlassian.design/foundations/tokens/design-tokens): sistema público con tokens semánticos bien nombrados y explicación de cómo se usan en código. (gratis)
- [Carbon: themes](https://carbondesignsystem.com/building-blocks/foundations/themes/overview): cómo IBM separa los tokens de tema de la paleta y genera cuatro temas desde el mismo conjunto. (gratis)

---

### Convenciones de nombres `Mid`

**Qué es.** Un buen nombre de token sigue una estructura fija, de lo general a lo específico. Una convención habitual es `categoría.propiedad.concepto.variante.estado`, por ejemplo `color.background.action.primary.hover` o `space.inset.md`. Reglas que se repiten en los sistemas públicos:

- El nombre describe el **uso**, no el valor: `text.secondary`, no `gray-500`, en la capa semántica.
- Escalas predecibles: numéricas (`100…900`) para primitivos, tallas (`sm`, `md`, `lg`) para espaciado y tipografía.
- Estados como sufijo constante: `hover`, `active`, `disabled`, `focus`.
- Un único separador en el JSON (grupos anidados) que cada plataforma traduce: `--color-text-secondary` en CSS, `colorTextSecondary` en JS/Swift.

**Por qué importa.** El nombre es lo único que ve quien consume el token, incluido un agente. Nombres ambiguos (`primary-light-2`) producen elecciones arbitrarias. Además, renombrar después es un *breaking change* para todos los consumidores, así que conviene acertar pronto.

**Cómo reconocerlo en el código.** Un documento de convenciones en el repo de tokens; un linter (Terrazzo tiene `lint` integrado) que valida nombres. Señal de deuda: tokens llamados por su valor en la capa semántica (`--brand-blue`), sinónimos (`danger` y `error` conviviendo) o nombres atados a un componente que ya no existe.

**Lo que te preguntan.**
- *¿Cómo nombrarías el color del borde de un input con error?* Algo como `color.border.danger` (semántico, reutilizable por cualquier componente) y, si hace falta, `input.border.error → {color.border.danger}` en la capa de componente.

**Dónde estudiarlo.**
- [Primer primitives](https://github.com/primer/primitives): los tokens reales de GitHub en el repo, útiles para ver una convención de nombres aplicada a escala. (gratis)
- [Terrazzo: documentación](https://terrazzo.app/docs): incluye reglas de lint para tokens y la validación contra el formato DTCG. (gratis)

---

### La especificación DTCG (W3C Design Tokens Community Group) `Mid`

**Qué es.** El *Design Tokens Community Group* del W3C publicó el **28 de octubre de 2025** la primera versión estable de su especificación, la **2025.10**. Tiene tres módulos: **Format** (estructura del JSON, tipos, referencias), **Color** (espacios de color modernos) y **Resolver** (cómo combinar conjuntos de tokens para temas y modos). Es un informe de *Community Group*, no un estándar W3C formal, pero es el formato de intercambio que han adoptado las herramientas principales: Style Dictionary v5, Terrazzo 2.x, Tokens Studio y la exportación de variables de Figma.

**Por qué importa.** Antes de 2025 cada herramienta tenía su propio JSON y mover tokens entre Figma, el build y la documentación exigía conversores frágiles. Con un formato estable puedes cambiar de herramienta sin reescribir los tokens, y un agente puede leer y validar el archivo sin conocer tu pipeline. La versión se identifica por fecha: una herramienta puede declarar que soporta "DTCG 2025.10".

**Cómo reconocerlo en el código.** Claves con prefijo `$` (`$value`, `$type`, `$description`, `$deprecated`, `$extensions`), extensión `.tokens` o `.tokens.json`, valores de color como objeto (`colorSpace` y `components`) en lugar de un string hex, y un archivo `.resolver.json` si hay temas. Si ves claves sin `$` (`"value": ...`), es un formato antiguo previo al estándar.

**Lo que te preguntan.**
- *¿Por qué importa que exista un formato estándar de tokens?* Interoperabilidad: diseño, build, documentación e IA leen el mismo archivo sin conversores propios.
- *¿Es un estándar del W3C?* No en sentido estricto: es un informe final de un Community Group, fuera del *Standards Track*. En la práctica funciona como estándar de facto porque las herramientas lo implementan.

**Dónde estudiarlo.**
- [Anuncio de la versión estable (W3C DTCG)](https://www.w3.org/community/design-tokens/2025/10/28/design-tokens-specification-reaches-first-stable-version/): el anuncio oficial con lo que incluye la 2025.10. (gratis)
- [Design Tokens Technical Reports 2025.10](https://www.designtokens.org/tr/2025.10/): índice de los tres módulos de la especificación estable. (gratis)

---

### El formato JSON: `$value`, `$type`, grupos y referencias `Mid`

**Qué es.** En DTCG un token es un objeto con `$value` (obligatorio) y normalmente `$type`. Los objetos sin `$value` son **grupos**; un grupo puede declarar `$type` y sus tokens lo heredan. Los tipos básicos son `color`, `dimension`, `fontFamily`, `fontWeight`, `duration`, `cubicBezier` y `number`. Una **referencia** (alias) se escribe entre llaves con la ruta del token: `"{color.blue.600}"`. Para apuntar a una parte de un valor existe además `$ref` con JSON Pointer.

```json
{
  "color": {
    "$type": "color",
    "blue": {
      "600": { "$value": { "colorSpace": "srgb", "components": [0.145, 0.388, 0.922], "hex": "#2563eb" } }
    },
    "action": {
      "primary": { "$value": "{color.blue.600}", "$description": "Fondo de la acción principal" }
    }
  },
  "space": {
    "$type": "dimension",
    "md": { "$value": { "value": 16, "unit": "px" } }
  }
}
```

**Por qué importa.** Leer este JSON te permite revisar un PR de tokens sin abrir Figma: ves si un semántico apunta al primitivo correcto, si alguien metió un valor literal donde debía ir una referencia o si falta `$type`. La especificación prohíbe que las herramientas adivinen el tipo a partir del valor, así que un token sin tipo (ni propio ni heredado) es inválido.

**Cómo reconocerlo en el código.** En una revisión, fíjate en: semánticos con valores literales en vez de referencias (rompen el theming), referencias circulares, `dimension` sin `unit`, y tokens obsoletos sin `$deprecated`.

**Lo que te preguntan.**
- *¿Qué ventaja tiene que el color sea un objeto y no un hex?* Permite espacios de color modernos (Display P3, OKLCH) y precisión, manteniendo `hex` como alternativa para herramientas antiguas.

**Dónde estudiarlo.**
- [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/): la especificación del formato, con todos los tipos y las reglas de referencias. Larga pero legible. (gratis)
- [Style Dictionary: soporte DTCG](https://styledictionary.com/info/dtcg/): cómo una herramienta real interpreta el formato. (gratis)

---

### Tipos compuestos: typography, shadow y compañía `Mid`

**Qué es.** Los tipos compuestos agrupan varias propiedades en un solo token. DTCG define `strokeStyle`, `border`, `transition`, `shadow`, `gradient` y `typography`. Dos que verás siempre:

- **`typography`**: `fontFamily`, `fontSize`, `fontWeight`, `letterSpacing` y `lineHeight` (un número, multiplicador del tamaño).
- **`shadow`**: `color`, `offsetX`, `offsetY`, `blur`, `spread` e `inset` (opcional). El valor puede ser una lista de sombras para elevaciones con varias capas.

Cada propiedad puede ser un valor literal o una referencia a otro token: `"fontSize": "{font.size.lg}"`.

**Por qué importa.** Un token `typography.heading.lg` garantiza que tamaño, peso, interlineado y tracking viajan juntos. Sin él, alguien pone el tamaño del título con el interlineado del cuerpo y nadie lo detecta. El trade-off: CSS no tiene una propiedad única para todo eso, así que la herramienta lo traduce a varias variables o a una clase utilitaria, y tienes que saber qué salida genera tu pipeline.

**Cómo reconocerlo en el código.** Clases o mixins tipo `.text-heading-lg` generados desde tokens; en Tailwind v4, utilidades definidas en `@theme`; en Figma, estilos de texto vinculados a variables. Señal de alarma en revisión: `font-size` y `line-height` sueltos en un componente.

**Lo que te preguntan.**
- *¿Cómo representarías una sombra con dos capas como token?* Un token `shadow` cuyo `$value` es un array de dos objetos sombra, cada uno con su color, desplazamientos, desenfoque y extensión.

**Dónde estudiarlo.**
- [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/): las secciones de tipos compuestos definen cada subpropiedad y si es obligatoria. (gratis)

---

### Theming: modo oscuro, multimarca y densidad `Senior`

**Qué es.** *Theming* es producir varias versiones del sistema a partir de los mismos componentes. Se hace reasignando la capa semántica:

- **Modo oscuro**: `color.background.default` apunta a `neutral.0` en claro y a `neutral.950` en oscuro.
- **Multimarca**: cada marca tiene su paleta de primitivos y su mapeo semántico; los componentes no cambian.
- **Densidad**: modos `compact` / `comfortable` reasignan tokens de espaciado y tamaño.

El módulo **Resolver** de DTCG 2025.10 estandariza esto: un archivo `.resolver.json` declara **sets** (conjuntos base), **modifiers** con **contexts** (por ejemplo `theme: light | dark`) y un `resolutionOrder` que indica en qué orden se fusionan. En Figma la idea equivalente son los **modes** de una colección de variables.

**Por qué importa.** Las decisiones de theming son de arquitectura: cuántos ejes (tema × marca × densidad), qué se resuelve en build y qué en runtime. Resolver en build genera un CSS por combinación (más archivos, cero coste en runtime); resolver en runtime con variables CSS y un atributo `data-theme` permite cambiar sin recargar. Y el modo oscuro no es invertir colores: hay que revisar contraste en cada combinación.

**Cómo reconocerlo en el código.** Selectores `[data-theme="dark"]` o `@media (prefers-color-scheme: dark)` que redefinen variables semánticas; la función CSS `light-dark()`; carpetas `themes/light`, `themes/dark`, `brands/acme`. Señal de problema: componentes con lógica `isDark ? '#fff' : '#000'`.

**Lo que te preguntan.**
- *¿Cómo implementarías modo oscuro en un sistema existente?* Primero asegurar que los componentes solo usan tokens semánticos; después crear el mapeo oscuro de esos semánticos, comprobar contraste y exponerlo con un atributo en `<html>` que respete `prefers-color-scheme`.
- *¿Build o runtime?* Runtime con variables CSS si el usuario elige el tema; build si las marcas se despliegan por separado y quieres CSS mínimo.

**Dónde estudiarlo.**
- [Design Tokens Resolver Module 2025.10](https://www.w3.org/community/reports/design-tokens/CG-FINAL-resolver-20251028/): define sets, modifiers y contexts para temas y modos. (gratis)
- [Figma: guía de variables](https://help.figma.com/hc/en-us/articles/15339657135383-Guide-to-variables-in-Figma): colecciones, modos y alias, el equivalente en diseño de los temas. (gratis)

---

### Herramientas: Style Dictionary, Terrazzo, Tokens Studio y Figma Variables `Mid`

**Qué es.** Las piezas habituales de un pipeline de tokens a finales de 2026:

- **Style Dictionary** (v5): la herramienta de build más extendida. Lee tokens (DTCG es su formato base), aplica transformaciones (unidades, nombres, colores) y genera salidas por plataforma: CSS, SCSS, JS/TS, Swift, Android XML, Compose. La opción `outputReferences` conserva los alias como `var()` en lugar de resolverlos.
- **Terrazzo** (antes Cobalt UI): CLI con plugins (CSS, Sass, JS/TS, Swift, Tailwind) construida sobre DTCG, con validación y lint de tokens y soporte de resolvers desde su versión 2.
- **Tokens Studio**: plugin de Figma y plataforma para editar tokens con alias, temas y sincronización con un repositorio Git. Exporta en formato DTCG.
- **Figma Variables**: el sistema nativo de Figma (colecciones, modos, alias, *scopes*). Tipos limitados (color, número, string, booleano) frente a DTCG; Figma anunció en Schema 2025 importación y exportación nativas en formato DTCG.

**Por qué importa.** Elegir dónde vive la fuente de verdad es la decisión principal: en Figma (diseño manda y el código importa), en el repo (el JSON manda y Figma se sincroniza) o en una plataforma intermedia. Con agentes generando código, que la fuente de verdad sea un archivo versionado en Git suele ganar: se revisa en PR, se valida en CI y el agente lo lee.

**Cómo reconocerlo en el código.** `style-dictionary.config.js` o `sd.config.json`; `terrazzo.config.js`; un `$themes.json` o `$metadata.json` (artefactos de Tokens Studio); un workflow de CI que regenera `tokens.css` al cambiar el JSON.

**Lo que te preguntan.**
- *¿Para qué sirve Style Dictionary?* Para convertir una fuente de tokens en las salidas que necesita cada plataforma, con nombres y unidades adaptados a cada una.

**Dónde estudiarlo.**
- [Style Dictionary](https://styledictionary.com/): documentación oficial; empieza por la configuración y las transformaciones. (gratis)
- [Style Dictionary v5: guía de migración](https://styledictionary.com/versions/v5/migration/): qué cambió en la versión actual, útil si heredas un pipeline antiguo. (gratis)
- [Tokens Studio: documentación](https://docs.tokens.studio/): cómo se gestionan tokens, temas y sincronización con Git desde Figma. (gratis)
- [Terrazzo](https://terrazzo.app/docs): alternativa moderna nativa de DTCG, con importación desde Figma y validación. (gratis)

---

### El pipeline: de Figma a CSS, iOS y Android `Senior`

**Qué es.** El flujo típico: (1) diseño define variables en Figma o tokens en Tokens Studio; (2) se exportan a JSON DTCG y se suben al repo por PR; (3) CI valida el JSON (tipos, referencias, contraste) y ejecuta Style Dictionary o Terrazzo; (4) se generan variables CSS, constantes Swift y recursos Android/Compose; (5) se publica una versión del paquete de tokens; (6) las apps actualizan la dependencia. Para el JSON del apartado anterior, la salida CSS con alias conservados quedaría así:

```css
:root {
  --color-blue-600: #2563eb;
  --color-blue-300: #93c5fd;
  --color-action-primary: var(--color-blue-600);
  --space-md: 16px;
}
[data-theme="dark"] {
  --color-action-primary: var(--color-blue-300);
}
.button-primary {
  background: var(--color-action-primary);
  padding: var(--space-md);
}
```

**Por qué importa.** Cada salto del pipeline es un sitio donde se rompe la consistencia: alguien edita `tokens.css` a mano (y se pierde en la siguiente generación), Figma y el repo divergen, o una app se queda en una versión vieja. Entender el flujo completo te permite preguntar lo correcto en un incidente: "¿el valor está mal en Figma, en el JSON, en la transformación o en la versión instalada?".

**Cómo reconocerlo en el código.** Archivos generados con cabecera "do not edit" y en `.gitignore` o en `dist/`; un script `build:tokens`; PRs automáticos desde Figma o Tokens Studio; salidas en `ios/`, `android/` y `web/` desde el mismo paquete. Señal de problema: el CSS generado tiene cambios en el diff que no corresponden a ningún cambio en el JSON.

**Lo que te preguntan.**
- *Diseño cambió un color en Figma y producción sigue igual. ¿Dónde miras?* En orden: si se exportó y mergeó el JSON, si CI regeneró las salidas, si se publicó versión, si la app actualizó la dependencia y si algún componente usa un literal en lugar del token.

**Dónde estudiarlo.**
- [Style Dictionary](https://styledictionary.com/): los ejemplos oficiales muestran salidas para web, iOS y Android desde la misma fuente. (gratis)
- [Material 3 en Jetpack Compose](https://developer.android.com/develop/ui/compose/designsystems/material3): cómo se consumen los tokens de color, tipografía y forma en Android. (gratis)
