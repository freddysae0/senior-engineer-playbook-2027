# 06 · Design-to-code en 2026: Figma, MCP y agentes

En 2026 el paso de diseño a código lo hace cada vez más un agente: lee el diseño en Figma, consulta el design system y escribe el componente. Que el resultado sea consistente depende menos del modelo y más de lo bien definido que esté el sistema. Este archivo explica las piezas y cómo revisar lo que generan.

---

### Figma Dev Mode `Junior`

**Qué es.** Dev Mode es la vista de Figma para desarrollo: muestra medidas, espaciados, las variables (tokens) aplicadas a cada capa, los estilos de texto, los recursos exportables y fragmentos de código. Permite marcar secciones como "listas para desarrollo" y comparar cambios entre versiones de un diseño.

**Por qué importa.** Lo importante de Dev Mode no son los píxeles sino los nombres: si una capa usa la variable `color/background/action/primary`, eso es lo que debe aparecer en el código, no el hex que se ve debajo. Si Dev Mode solo muestra valores sueltos, el diseño no está conectado al sistema y cualquier código generado a partir de él tendrá valores mágicos.

**Cómo reconocerlo en el código.** No aparece en el repo, pero se nota en el resultado: PRs cuyo CSS usa los mismos nombres de token que el diseño frente a PRs llenos de hex y medidas exactas copiadas de la inspección.

**Lo que te preguntan.**
- *¿Qué buscas en Dev Mode antes de implementar una pantalla?* Qué variables y componentes del sistema usa cada capa, qué estados están diseñados y si hay elementos desconectados del sistema (capas sueltas, componentes desvinculados).

**Dónde estudiarlo.**
- [Figma Dev Mode](https://www.figma.com/dev-mode/): presentación oficial de las funciones para desarrollo. (gratis la página; Dev Mode requiere asiento de pago)

---

### Code Connect `Mid`

**Qué es.** Code Connect enlaza cada componente de Figma con su componente real en el repositorio. Una vez publicado, Dev Mode muestra el código de producción (`<Button variant="primary" size="md">`) en lugar de un fragmento autogenerado. Se configura con una CLI (archivos de plantilla que viven en el repo y funcionan con cualquier framework, además de integraciones específicas para React, Vue, Angular, Web Components, SwiftUI y Compose) o desde una interfaz dentro de Figma conectada con GitHub. Esas conexiones también llegan al servidor MCP de Figma.

**Por qué importa.** Es el puente que evita que el agente reinvente componentes. Sin Code Connect, el modelo ve "un rectángulo azul con texto" y escribe un `div` estilado; con Code Connect, ve "esto es `Button` de `@empresa/ui` con estas props". Para un design system es la diferencia entre que la IA lo use o lo ignore.

**Cómo reconocerlo en el código.** Archivos `*.figma.tsx` o plantillas de Code Connect junto a los componentes; un archivo de configuración `figma.config.json`; un paso de CI que publica las conexiones al cambiar los componentes.

**Lo que te preguntan.**
- *¿Qué problema resuelve Code Connect?* Que el diseño y el código hablen de los mismos componentes: el desarrollador o el agente ve el uso real del componente con sus props, no un CSS inventado.

**Dónde estudiarlo.**
- [Figma: Code Connect](https://developers.figma.com/docs/code-connect/): documentación oficial con CLI, plantillas y la interfaz en Figma. (gratis)

---

### El servidor MCP de Figma y los agentes `Mid`

**Qué es.** El servidor MCP (*Model Context Protocol*) de Figma permite a un agente de código (Claude Code, Cursor, VS Code, etc.) leer el contexto de diseño directamente: la estructura de un frame, las variables usadas, los componentes y sus conexiones de Code Connect, capturas y comentarios. La opción recomendada es el servidor remoto (`https://mcp.figma.com/mcp`), que no necesita la app de escritorio; existe también un servidor local en la app de escritorio. Además de leer, el servidor puede escribir en el lienzo: crear y modificar frames, componentes y variables.

**Por qué importa.** Cambia el flujo: en lugar de describir el diseño en el prompt o pasar una captura, el agente consulta la fuente. Pero el agente solo es tan bueno como lo que encuentra: un archivo de Figma con capas sin nombre, sin variables y sin componentes del sistema produce código igual de desordenado, aunque lo genere más rápido. Otros proyectos siguen el mismo camino: Storybook también expone un servidor MCP con los componentes y su documentación.

**Cómo reconocerlo en el código.** Configuración MCP en el repo o en el editor (`.mcp.json`, `.cursor/mcp.json`), instrucciones en `AGENTS.md` o `CLAUDE.md` del tipo "usa siempre componentes de `@empresa/ui` y tokens de `@empresa/tokens`", PRs que citan el enlace del frame de Figma del que salen.

**Lo que te preguntan.**
- *¿Qué ventaja tiene que el agente lea Figma por MCP frente a pasarle una captura?* Recibe estructura y nombres (variables, componentes, props) en lugar de píxeles, así que puede mapear a tokens y componentes reales en vez de aproximar valores.
- *¿Qué riesgo tiene?* Que un diseño mal estructurado se traduzca fielmente a código mal estructurado, y que se acepte porque "salió de Figma".

**Dónde estudiarlo.**
- [Figma MCP server](https://developers.figma.com/docs/figma-mcp-server/): documentación oficial con la diferencia entre servidor remoto y de escritorio y las capacidades de lectura y escritura. (gratis)
- [Figma: Design context, everywhere you build](https://www.figma.com/blog/design-context-everywhere-you-build/): artículo de Figma sobre el servidor MCP remoto y su relación con Code Connect. (gratis)
- [Figma: Schema 2025 recap](https://www.figma.com/blog/schema-2025-design-systems-recap/): novedades para design systems, incluido el anuncio de importación y exportación de variables en formato DTCG. (gratis)

---

### Por qué un buen design system hace que la IA genere UI consistente `Senior`

**Qué es.** Un modelo de lenguaje genera la opción más probable dado su contexto. Si el contexto contiene un vocabulario cerrado (tokens semánticos con nombres claros, componentes con variantes tipadas, documentación de cuándo usar cada uno) la opción más probable es la correcta. Si el contexto es una captura y un repo lleno de hex, la opción más probable es otro hex. El design system funciona como una restricción que convierte "inventa una interfaz" en "elige entre estas piezas".

Lo que más ayuda, en orden aproximado:

1. **Tokens semánticos con nombres de uso** (`text.muted`, `border.danger`), no de valor.
2. **Componentes con API cerrada y tipada**, para que TypeScript rechace lo inválido.
3. **Conexión diseño-código** (Code Connect, variables en Figma) para que el agente vea nombres, no valores.
4. **Documentación accesible al agente** (Storybook MCP, `AGENTS.md`, reglas de uso).
5. **Bucle de verificación**: lint de valores mágicos, pruebas visuales y de accesibilidad que el agente ejecuta antes de abrir el PR.

**Por qué importa.** Es el argumento más fuerte hoy para invertir en un design system: además de la consistencia entre personas, multiplica la calidad del código generado. La decisión que te permite tomar: antes de "darle Figma a la IA", asegura los tokens y la API de componentes. El trade-off es que un sistema muy rígido frena la exploración; conviene una zona de prototipo donde se permiten valores libres y que nunca llega a producción sin pasar por el sistema.

**Cómo reconocerlo en el código.** Repos donde el agente "acierta" suelen tener: paquete de tokens, componentes con `cva` o equivalente, reglas de lint estrictas, Storybook actualizado e instrucciones para agentes. Repos donde "la IA hace lo que quiere" suelen tener estilos inline, varias librerías de UI mezcladas y documentación desactualizada.

**Lo que te preguntan.**
- *¿Cómo harías que un agente genere pantallas que respeten el design system?* Darle acceso a tokens y componentes (paquetes, Code Connect, MCP), instrucciones explícitas, y un bucle de comprobación automática (lint, tipos, pruebas visuales y de accesibilidad) que tenga que pasar antes del PR.
- *¿Qué revisarías en una pantalla generada por IA?* Valores mágicos, componentes reinventados, estados que faltan (carga, vacío, error), accesibilidad de teclado y foco, textos fuera de la guía de contenido y comportamiento responsive.

**Dónde estudiarlo.**
- [Figma: Code Connect](https://developers.figma.com/docs/code-connect/): explica cómo las conexiones mejoran lo que el servidor MCP entrega a los agentes. (gratis)
- [Storybook: servidor MCP](https://storybook.js.org/docs/ai/reference/mcp-server): qué herramientas expone Storybook a un agente (buscar componentes, leer documentación, ejecutar tests). (gratis)
