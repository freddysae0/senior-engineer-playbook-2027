# 07 · Design systems públicos de referencia

Estudiar sistemas públicos es la forma más rápida de formarte criterio: ves decisiones reales sobre tokens, API de componentes, accesibilidad y gobernanza tomadas por equipos grandes. No hace falta memorizarlos; hace falta saber qué aporta cada uno y a cuál mirar cuando tienes una duda concreta.

**Cómo estudiar uno.** Para cada sistema, mira cuatro cosas: (1) cómo organiza y nombra sus tokens, (2) la página de un componente complejo (diálogo, combobox, tabla) y su sección de accesibilidad, (3) su guía de contenido y (4) cómo se contribuye y versiona. Si tiene repositorio público, abre el paquete de tokens y el código de un componente.

---

### Material Design 3 (Google) y M3 Expressive `Mid`

**Qué es.** El sistema de Google para Android, web y Flutter. Organiza sus tokens en tres niveles (referencia, sistema y componente) y popularizó el color dinámico: generar una paleta completa y accesible a partir de un color semilla o del fondo de pantalla del usuario. En 2025 presentó **M3 Expressive**, una evolución con más variedad de formas, movimiento basado en físicas, tipografía más flexible y componentes nuevos, respaldada por investigación con usuarios.

**Por qué importa.** Es la referencia para entender niveles de tokens y generación algorítmica de paletas. También es el sistema por defecto en Jetpack Compose, así que es probable que lo encuentres en apps Android.

**Cómo reconocerlo en el código.** `MaterialTheme.colorScheme`, `MaterialTheme.typography` en Compose; tokens con prefijos `md.ref`, `md.sys`, `md.comp`; roles de color como `primary`, `onPrimary`, `surfaceContainer`.

**Lo que te preguntan.**
- *¿Qué significa `onPrimary`?* El color del contenido (texto, iconos) que va encima de `primary`; el par se diseña para cumplir contraste.

**Dónde estudiarlo.**
- [Material Design 3](https://m3.material.io/): sitio oficial con fundamentos, tokens y componentes. (gratis)
- [M3 Expressive (blog de Material)](https://m3.material.io/blog/building-with-m3-expressive): presentación de la versión expresiva y la investigación detrás. (gratis)

---

### Apple Human Interface Guidelines `Mid`

**Qué es.** Las guías de Apple para iOS, iPadOS, macOS, watchOS, tvOS y visionOS. Más que una librería, son principios y patrones de plataforma: navegación, gestos, Dynamic Type, SF Symbols, accesibilidad. En junio de 2025 Apple presentó **Liquid Glass**, un material translúcido que unificó el diseño de todas sus plataformas a partir de la generación de sistemas operativos de ese año.

**Por qué importa.** En apps nativas, seguir la plataforma suele importar más que seguir tu marca: los usuarios esperan los gestos y patrones del sistema. Cuando revisas una app iOS generada por IA, las HIG son el criterio para detectar patrones de web trasladados sin sentido.

**Cómo reconocerlo en el código.** SwiftUI con componentes del sistema (`NavigationStack`, `List`, `.toolbar`), uso de estilos de texto dinámicos (`.font(.body)`) en lugar de tamaños fijos, SF Symbols por nombre (`Image(systemName:)`).

**Lo que te preguntan.**
- *¿Por qué usar tamaños de texto del sistema en iOS?* Para respetar Dynamic Type: el usuario elige el tamaño y la app se adapta; con tamaños fijos se rompe la accesibilidad.

**Dónde estudiarlo.**
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/): las guías oficiales y completas. (gratis)
- [Apple Newsroom: nuevo diseño con Liquid Glass (junio 2025)](https://www.apple.com/newsroom/2025/06/apple-introduces-a-delightful-and-elegant-new-software-design/): el anuncio del cambio de diseño de todas las plataformas. (gratis)

---

### Carbon (IBM) `Mid`

**Qué es.** El sistema de código abierto de IBM, con implementaciones en React y Web Components. Destaca por un sistema de temas muy explícito (cuatro temas oficiales, dos claros y dos oscuros, generados desde los mismos tokens), por su documentación de accesibilidad y por estar pensado para aplicaciones empresariales densas en datos.

**Por qué importa.** Es el mejor ejemplo público de cómo separar paleta y tokens de tema para generar varios temas sin tocar componentes. Si diseñas un sistema para software B2B con tablas, filtros y formularios complejos, Carbon tiene patrones maduros para ello.

**Cómo reconocerlo en el código.** Paquetes `@carbon/react`, `@carbon/styles`, `@carbon/themes`; tokens como `$layer-01`, `$text-primary`, `$border-subtle`.

**Lo que te preguntan.**
- *¿Qué es un token de "capa" (*layer*) en Carbon?* Un token que define el fondo según la profundidad de anidamiento, para que los contenedores apilados se distingan en cualquier tema.

**Dónde estudiarlo.**
- [Carbon Design System](https://carbondesignsystem.com/): sitio oficial. (gratis)
- [Carbon: themes](https://carbondesignsystem.com/building-blocks/foundations/themes/overview): cómo se construyen los temas a partir de tokens. (gratis)

---

### Polaris (Shopify) `Mid`

**Qué es.** El sistema de Shopify para su panel de administración y las apps de terceros que se integran en él. Shopify lo ha unificado sobre **web components**, de modo que el mismo sistema funciona en distintas superficies y frameworks; la antigua librería Polaris React redirige ahora a la nueva documentación. Es conocido por sus guías de contenido y de patrones de comercio.

**Por qué importa.** Es un caso real de un sistema que cambia de tecnología de implementación (de React a web components) para servir a un ecosistema de terceros con frameworks distintos. Ilustra el trade-off entre la ergonomía de un framework y la portabilidad.

**Cómo reconocerlo en el código.** Elementos personalizados con prefijo propio en el HTML (`<s-button>`, `<s-page>`) en apps de Shopify recientes; en apps antiguas, imports de `@shopify/polaris`.

**Lo que te preguntan.**
- *¿Por qué un design system elegiría web components?* Para funcionar en cualquier framework (o sin framework) cuando los consumidores son heterogéneos, a cambio de peor integración con el SSR y las herramientas de un framework concreto.

**Dónde estudiarlo.**
- [Polaris (Shopify)](https://shopify.dev/docs/api/polaris): documentación actual del sistema basado en web components. (gratis)

---

### Primer (GitHub) `Mid`

**Qué es.** El sistema de GitHub, con componentes en React y en Rails (ViewComponent) y un paquete de tokens público, **Primer Primitives**. Su documentación incluye, para cada componente, guías de accesibilidad detalladas y ejemplos de uso correcto e incorrecto.

**Por qué importa.** Su repositorio de tokens es de los más útiles para aprender: puedes ver la fuente en JSON, las transformaciones y las salidas generadas para cada tema (incluidos temas de alto contraste y para daltonismo).

**Cómo reconocerlo en el código.** `@primer/react`, `@primer/primitives`; variables como `--fgColor-default`, `--bgColor-muted`, `--borderColor-default`.

**Lo que te preguntan.**
- *¿Por qué ofrecer temas para daltonismo?* Porque el color comunica estado (éxito, error, diff añadido o eliminado) y los pares rojo-verde no sirven para una parte de los usuarios; los tokens semánticos permiten cambiarlos sin tocar componentes.

**Dónde estudiarlo.**
- [Primer](https://primer.style/): sitio oficial con componentes, guías de accesibilidad y contenido. (gratis)
- [Primer Primitives (GitHub)](https://github.com/primer/primitives): el repo de tokens con fuente, build y salidas. (gratis)

---

### Atlassian Design System `Mid`

**Qué es.** El sistema de Jira, Confluence y el resto de productos de Atlassian. Tiene un sistema de tokens semánticos muy completo (color, elevación, espaciado, tipografía) con herramientas de migración desde valores antiguos, y guías extensas de contenido y voz.

**Por qué importa.** Documenta bien la migración de un producto grande desde valores sueltos a tokens, que es justo la situación de muchos repos heredados. También es una buena referencia de nombres semánticos (`color.text.subtle`, `color.background.danger`, `elevation.surface.raised`).

**Cómo reconocerlo en el código.** Llamadas a `token('color.text.subtle')` en el código, paquetes `@atlaskit/*`, reglas de ESLint del propio sistema que prohíben colores literales.

**Lo que te preguntan.**
- *¿Cómo migrarías un producto grande a tokens?* Inventario de valores, mapeo a tokens semánticos, codemods para los casos obvios, lint que impida valores nuevos y migración manual del resto por áreas.

**Dónde estudiarlo.**
- [Atlassian Design System](https://atlassian.design/): sitio oficial. (gratis)
- [Atlassian: design tokens](https://atlassian.design/foundations/tokens/design-tokens): cómo nombran, usan y migran tokens. (gratis)

---

### Fluent 2 (Microsoft) `Mid`

**Qué es.** El sistema de Microsoft para Windows, Microsoft 365 y Teams, con implementaciones para web (React), iOS, Android y Windows. Organiza sus tokens en globales y alias, y está pensado para mantener coherencia entre plataformas sin ignorar las convenciones de cada una.

**Por qué importa.** Es la referencia para un sistema realmente multiplataforma: cómo compartir tokens y principios mientras cada plataforma conserva sus patrones nativos.

**Cómo reconocerlo en el código.** `@fluentui/react-components`, uso de `tokens.colorNeutralForeground1` y `makeStyles` en React.

**Lo que te preguntan.**
- *¿Qué compartirías entre web, iOS y Android en un sistema multiplataforma?* Tokens (color, tipografía, espaciado) y principios; los componentes se implementan de forma nativa en cada plataforma respetando sus patrones.

**Dónde estudiarlo.**
- [Fluent 2](https://fluent2.microsoft.design/): sitio oficial con fundamentos, tokens y componentes por plataforma. (gratis)

---

### GOV.UK Design System `Junior`

**Qué es.** El sistema del Gobierno del Reino Unido para sus servicios digitales. Se basa en HTML, CSS y JavaScript con mejora progresiva (los servicios funcionan sin JavaScript), patrones validados con investigación de usuarios y un nivel de accesibilidad muy exigente. Cada componente y patrón explica cuándo usarlo, cuándo no y qué evidencia lo respalda.

**Por qué importa.** Es el mejor ejemplo de sistema orientado a tareas y a cualquier usuario, incluidos los que tienen conexiones lentas, dispositivos antiguos o tecnologías de asistencia. Sus patrones de formularios (pedir fechas, direcciones, nombres, errores de validación) se citan en todo el sector.

**Cómo reconocerlo en el código.** Paquete `govuk-frontend`, clases con prefijo `govuk-`, plantillas Nunjucks, formularios que funcionan con envío clásico al servidor.

**Lo que te preguntan.**
- *¿Qué es la mejora progresiva?* Construir primero una versión que funciona con HTML básico y añadir CSS y JavaScript como capas que mejoran la experiencia sin ser imprescindibles.

**Dónde estudiarlo.**
- [GOV.UK Design System](https://design-system.service.gov.uk/): componentes, patrones y criterios de contribución. (gratis)
