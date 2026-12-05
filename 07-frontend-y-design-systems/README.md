# 07 · Frontend y design systems

En 2026 un agente genera una pantalla completa en segundos, así que el valor del ingeniero frontend ya no está en teclear componentes sino en juzgarlos: si respetan el design system, si son accesibles, si renderizan donde deben y si no abren un agujero de seguridad. Este capítulo da mucho peso a los **design systems y los design tokens**, porque son lo que convierte "la IA hace lo que quiere" en "la IA elige entre piezas correctas": un sistema con tokens semánticos, componentes con API cerrada y conexión diseño-código es el mejor contexto que puedes darle a un modelo. La segunda mitad cubre el frontend que necesitas para leer cualquier repo: navegador, renderizado, estado, frameworks de 2026, CSS moderno, rendimiento y seguridad. Información vigente a diciembre de 2026.

## Índice

| Archivo | Qué cubre |
|---|---|
| [01 · Qué es un design system](01-que-es-un-design-system.md) | Definición y qué no es, anatomía, contenido y voz, documentación, gobernanza, versionado, adopción y métricas |
| [02 · Design tokens a fondo](02-design-tokens.md) | Niveles, nombres, especificación DTCG 2025.10, formato JSON, tipos compuestos, theming, herramientas y pipeline Figma → código |
| [03 · Leer un design system en código](03-leer-un-design-system-en-codigo.md) | Dónde están los tokens, cómo se consumen, valores mágicos en revisión, API de componentes |
| [04 · Componentes](04-componentes.md) | Atomic design y críticas, headless (Radix, React Aria, Base UI, Ark), shadcn/ui, API con variantes, Storybook, testing visual |
| [05 · Accesibilidad](05-accesibilidad.md) | WCAG 2.2 y WCAG 3, ARIA, foco y teclado, contraste, lectores de pantalla, European Accessibility Act |
| [06 · Design-to-code con IA](06-design-to-code-con-ia.md) | Figma Dev Mode, Code Connect, servidor MCP de Figma, por qué los tokens hacen consistente la UI generada |
| [07 · Design systems de referencia](07-design-systems-de-referencia.md) | Material 3 Expressive, Apple HIG, Carbon, Polaris, Primer, Atlassian, Fluent 2, GOV.UK |
| [08 · El navegador](08-el-navegador.md) | DOM, critical rendering path, event loop |
| [09 · Estrategias de renderizado](09-estrategias-de-renderizado.md) | CSR, SSR, SSG, ISR, streaming, React Server Components, islands, resumability |
| [10 · Estado, routing y frameworks](10-estado-routing-y-frameworks.md) | Estado local, de servidor y global, routing, panorama de frameworks en 2026 |
| [11 · CSS moderno](11-css-moderno.md) | Cascade layers, container queries, `:has()`, nesting, Tailwind v4, CSS Modules |
| [12 · Rendimiento y seguridad](12-rendimiento-y-seguridad.md) | Core Web Vitals con INP, bundle splitting, imágenes, XSS, CSP y Trusted Types |

## Si solo tienes una semana, estudia esto

1. **Día 1:** [01](01-que-es-un-design-system.md) entero. Abre el [GOV.UK Design System](https://design-system.service.gov.uk/) y [Primer](https://primer.style/) y compara cómo documentan un mismo componente.
2. **Día 2:** [02](02-design-tokens.md): niveles, nombres, formato DTCG y theming. Lee el [módulo Format de la especificación](https://www.designtokens.org/tr/2025.10/format/) hasta los tipos compuestos.
3. **Día 3:** [03](03-leer-un-design-system-en-codigo.md) y [06](06-design-to-code-con-ia.md). Practica con un PR real: busca valores mágicos y componentes reinventados.
4. **Día 4:** [04](04-componentes.md) y [05](05-accesibilidad.md). Recorre una aplicación tuya solo con teclado y pásale axe.
5. **Día 5:** [09](09-estrategias-de-renderizado.md) y [10](10-estado-routing-y-frameworks.md).
6. **Día 6:** [08](08-el-navegador.md) y [12](12-rendimiento-y-seguridad.md). Mide las Core Web Vitals de una página y busca `dangerouslySetInnerHTML` en un repo.
7. **Día 7:** [11](11-css-moderno.md) y la autoevaluación de abajo.

## Autoevaluación

Si puedes responder estas preguntas en voz alta, con un ejemplo, dominas el capítulo.

1. ¿Por qué una librería de componentes no es un design system? Nombra al menos cinco partes de un sistema completo.
2. Explica los tres niveles de tokens (primitivos, semánticos, de componente) y por qué un componente no debería usar un primitivo directamente.
3. ¿Qué es la especificación DTCG 2025.10, qué módulos tiene y qué significan `$value`, `$type` y `"{color.blue.600}"`?
4. ¿Cómo implementarías modo oscuro y multimarca con tokens? ¿Qué resuelves en build y qué en runtime?
5. Describe el pipeline completo de un cambio de color desde Figma hasta una app iOS y una web. ¿Dónde puede romperse?
6. Te llega un PR generado por IA con una pantalla nueva. Enumera lo que revisas relacionado con el design system.
7. ¿Qué aporta una librería headless y cuándo elegirías shadcn/ui frente a un paquete de componentes instalado?
8. ¿Por qué `variant: 'primary' | 'secondary'` es mejor API que `isPrimary` e `isSecondary`?
9. ¿Qué cambió en WCAG 2.2, en qué estado está WCAG 3 y qué exige el European Accessibility Act?
10. Explica la primera regla de ARIA y qué tiene que pasar con el foco al abrir y cerrar un diálogo.
11. ¿Por qué un design system con tokens y Code Connect hace que un agente genere UI más consistente? ¿Qué bucle de verificación añadirías?
12. Compara CSR, SSR, SSG, Server Components e islands. ¿Qué elegirías para una tienda online y por qué?
13. ¿Por qué no deberías copiar respuestas de la API en un store global? ¿Dónde guardas los filtros de una tabla?
14. ¿Qué mide INP, qué lo empeora y cómo lo mejorarías?
15. ¿Qué vías de escape permiten XSS en React o Vue y cómo limita su impacto una CSP estricta?
