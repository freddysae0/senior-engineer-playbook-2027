# 01 · Qué es un design system (y qué no es)

Cuando un agente genera una pantalla en treinta segundos, la pregunta deja de ser "¿sabes maquetar esto?" y pasa a ser "¿esto respeta nuestro sistema?". Para responderla tienes que saber qué es un design system, de qué piezas se compone y quién decide cuándo cambia.

---

### Definición: qué es y qué no es un design system `Junior`

**Qué es.** Un design system es el conjunto de decisiones compartidas que define cómo se construyen las interfaces de una organización: principios, *design tokens*, componentes, patrones, guías de contenido, criterios de accesibilidad y la documentación que lo explica todo. Además de un producto, es un acuerdo con dueños, un proceso para cambiarlo y versiones.

**Por qué importa.** Mucha gente confunde el design system con una de sus partes:

- **No es solo una librería de componentes.** Un paquete `@empresa/ui` con botones sin reglas de uso, sin tokens y sin criterios de accesibilidad es una librería, no un sistema.
- **No es un UI kit de Figma.** Un archivo de Figma con componentes bonitos que no existen en código (o existen distintos) genera deuda: diseño y producción divergen.
- **No es una guía de estilo de marca.** El manual de logo y colores de marketing es un insumo, no el sistema.
- **No es un proyecto que se termina.** Si nadie lo mantiene, en un año es una foto vieja.

La decisión que te permite tomar: cuando un equipo dice "tenemos design system", puedes preguntar qué partes existen de verdad y dónde está la fuente de verdad. Esa respuesta te dice cuánto vas a poder confiar en el código que genere una IA contra ese sistema.

**Cómo reconocerlo en el código.** Señales de que hay un sistema real: un paquete de tokens versionado (`tokens/`, `*.tokens.json`), componentes con variantes tipadas en vez de `className` libres, un Storybook o sitio de documentación enlazado desde el README, un `CHANGELOG` con *breaking changes* anunciados. Señales de que solo hay una librería: colores en hex repetidos por todo el repo, tres componentes `Button` distintos, nadie sabe quién aprueba un componente nuevo.

**Lo que te preguntan.**
- *¿Cuál es la diferencia entre un design system y una librería de componentes?* La librería es una pieza; el sistema incluye además tokens, reglas de uso, accesibilidad, contenido, documentación y gobernanza.
- *¿Cuándo NO montarías un design system?* En un producto pequeño con un solo equipo y sin varias plataformas: el coste de gobernanza supera al de la inconsistencia. Empieza por tokens y unos pocos componentes.

**Dónde estudiarlo.**
- [Design Systems 101 (Nielsen Norman Group)](https://www.nngroup.com/articles/design-systems-101/): definición clara de las partes de un sistema y por qué una librería sola no basta. (gratis)
- [Design Systems, de Alla Kholmatova (Smashing)](https://www.smashingmagazine.com/printed-books/design-systems/): el libro de referencia sobre patrones funcionales y perceptivos y cómo nace un lenguaje compartido. (de pago)
- [roadmap.sh: Design System](https://roadmap.sh/design-system): mapa de todo lo que compone un sistema, útil como checklist. (gratis)

---

### Anatomía: principios, fundamentos, componentes y patrones `Mid`

**Qué es.** Un sistema completo suele tener cuatro capas:

1. **Principios**: frases que resuelven discusiones ("claridad antes que densidad", "accesible por defecto"). Sirven para decidir cuando la guía no cubre el caso.
2. **Fundamentos** (*foundations*): color, tipografía, espaciado, elevación, movimiento, iconografía, rejilla. Se expresan como *design tokens*.
3. **Componentes**: piezas reutilizables con API, estados y criterios de accesibilidad (botón, input, diálogo, tabla).
4. **Patrones**: soluciones a problemas de varios pasos que combinan componentes (formulario de registro, estado vacío, confirmación destructiva, paginación).

**Por qué importa.** Si solo conoces los componentes, aceptarás un PR que usa bien el `<Dialog>` pero rompe el patrón de confirmación (por ejemplo, un botón "Eliminar" sin segundo paso). Los patrones son donde más se equivoca una IA: compone piezas correctas en un flujo incorrecto.

**Cómo reconocerlo en el código.** Busca carpetas como `foundations/`, `tokens/`, `components/`, `patterns/` o `recipes/`. Si solo existe `components/`, los fundamentos están dispersos en los propios componentes y los patrones viven en la cabeza de alguien.

**Lo que te preguntan.**
- *Dame un ejemplo de patrón frente a componente.* Un `Toast` es un componente; "cómo informar de un error recuperable sin bloquear al usuario" es un patrón que decide si usas toast, banner o mensaje inline.

**Dónde estudiarlo.**
- [GOV.UK Design System](https://design-system.service.gov.uk/): separa con claridad estilos, componentes y patrones, y cada patrón explica cuándo usarlo y cuándo no. (gratis)
- [Atomic Design, de Brad Frost](https://atomicdesign.bradfrost.com/): libro completo online sobre cómo pensar la interfaz como un sistema de piezas. (gratis)

---

### Contenido y voz `Mid`

**Qué es.** Las guías de contenido definen cómo habla la interfaz: tono, terminología, mayúsculas, formato de fechas y números, mensajes de error, textos de botones. Son parte del sistema, no un extra del equipo de marketing.

**Por qué importa.** Los LLM escriben microcopy con facilidad y con un tono genérico. Sin una guía, cada pantalla generada usa verbos distintos ("Guardar", "Aplicar", "Confirmar") para la misma acción. La guía de contenido es lo que te permite rechazar esas inconsistencias con un criterio, no por gusto.

**Cómo reconocerlo en el código.** Textos centralizados en archivos de i18n con claves semánticas (`actions.save`), un glosario en la documentación, reglas de lint para textos o revisiones de UX writing en el proceso de PR.

**Lo que te preguntan.**
- *¿Cómo escribes un buen mensaje de error?* Qué pasó, por qué (si ayuda) y qué puede hacer el usuario, sin culparle y sin códigos internos.

**Dónde estudiarlo.**
- [Mailchimp Content Style Guide](https://styleguide.mailchimp.com/): guía de voz y tono pública muy citada, con reglas concretas de gramática y escritura para interfaz. (gratis)

---

### Documentación del sistema `Mid`

**Qué es.** La documentación explica para cada pieza qué es, cuándo usarla, cuándo no, sus variantes, sus props, ejemplos vivos y requisitos de accesibilidad. Suele vivir en un sitio propio (generado con Storybook, zeroheight, Docusaurus o similar) alimentado desde el código.

**Por qué importa.** En 2026 la documentación tiene dos lectores: personas y agentes. Un agente que tiene acceso a la documentación (por un servidor MCP, un `AGENTS.md` o el propio Storybook) genera UI que respeta las reglas de uso; uno que solo ve el código fuente copia lo primero que encuentra, incluidos los usos incorrectos.

**Cómo reconocerlo en el código.** Archivos `*.stories.tsx` o `*.mdx` junto a cada componente, comentarios JSDoc en las props, un sitio de documentación desplegado en CI. Si la documentación es un PDF o una página de Confluence sin enlace al código, estará desactualizada.

**Lo que te preguntan.**
- *¿Qué debe tener la página de un componente?* Propósito, cuándo usar y cuándo no, anatomía, variantes y estados, props, accesibilidad (teclado, roles, etiquetas) y ejemplos de código copiables.

**Dónde estudiarlo.**
- [Storybook: documentación](https://storybook.js.org/docs): cómo se escriben historias y páginas de documentación que conviven con el código. (gratis)
- [Primer (GitHub)](https://primer.style/): buen ejemplo de página de componente con guías de uso, accesibilidad y código en el mismo sitio. (gratis)

---

### Gobernanza y modelos de equipo `Senior`

**Qué es.** La gobernanza define quién decide qué entra en el sistema, cómo se propone un cambio y cómo se retira algo. Los modelos de equipo más citados son: **centralizado** (un equipo dedicado lo construye todo), **federado** (personas de varios equipos de producto contribuyen y deciden juntas) e **híbrido** (equipo núcleo pequeño que cura contribuciones de los demás).

**Por qué importa.** Un sistema sin proceso de contribución obliga a los equipos a elegir entre esperar o "forkear" el componente en su repo. Con IA esto se agrava: generar una variante nueva cuesta segundos, así que la presión para saltarse el sistema es mayor. Como senior te toca decidir cuándo algo es un caso único (se queda en el producto), cuándo es un patrón emergente (se propone al sistema) y cuándo es un error de diseño (se rechaza).

**Cómo reconocerlo en el código.** Un `CONTRIBUTING.md` en el repo del sistema, un `CODEOWNERS` que asigna revisores del equipo de sistema, plantillas de issue para "propuesta de componente", y en los productos, carpetas como `components/custom/` o `overrides/` que delatan dónde el sistema no llega.

**Lo que te preguntan.**
- *Un equipo necesita una variante de botón que no existe. ¿Qué haces?* Comprobar si un patrón existente cubre el caso; si no, construirla localmente usando tokens del sistema, documentar la necesidad y proponerla. Si otros equipos la piden, se promociona al sistema.
- *¿Centralizado o federado?* Centralizado da consistencia pero se convierte en cuello de botella; federado escala pero necesita criterios de entrada explícitos. La mayoría acaba en híbrido.

**Dónde estudiarlo.**
- [A design system governance process, de Brad Frost](https://bradfrost.com/blog/post/a-design-system-governance-process/): diagrama paso a paso de qué hacer cuando un producto necesita algo que el sistema no tiene. (gratis)
- [GOV.UK: criterios de contribución](https://design-system.service.gov.uk/community/contribution-criteria/): criterios públicos para que un componente o patrón entre en el sistema. (gratis)

---

### Versionado y distribución `Senior`

**Qué es.** El sistema se distribuye como paquetes (tokens, componentes, iconos) con versionado semántico: *major* rompe la API, *minor* añade, *patch* corrige. Herramientas como Changesets automatizan el changelog y la publicación en monorepos. Algunos sistemas distribuyen código para copiar (modelo shadcn/ui) en lugar de paquetes; ahí el versionado pasa a ser responsabilidad de cada producto.

**Por qué importa.** Cambiar el valor de un token semántico (por ejemplo, el color de `text.secondary`) no rompe ningún test de tipos pero puede romper el contraste en cien pantallas. Tienes que saber clasificar esos cambios: un cambio visual con impacto en accesibilidad merece tratamiento de *major* o al menos un aviso explícito y una prueba visual.

**Cómo reconocerlo en el código.** Directorio `.changeset/`, `CHANGELOG.md` por paquete, guías de migración y *codemods* para los *major*, rangos de versión en el `package.json` de los productos (y productos que se quedaron tres *majors* atrás).

**Lo que te preguntan.**
- *¿Renombrar un token es un breaking change?* Sí para quien lo consume. Se publica el nombre nuevo, el viejo queda como alias marcado como obsoleto (`$deprecated` en el formato DTCG) y se elimina en el siguiente *major*.

**Dónde estudiarlo.**
- [Semantic Versioning 2.0.0](https://semver.org/): la especificación que define qué significa cada número de versión. (gratis)
- [Changesets](https://github.com/changesets/changesets): la herramienta más usada para versionar y publicar paquetes de un monorepo de design system. (gratis)

---

### Adopción y métricas `Senior`

**Qué es.** Medir un design system es medir uso y efecto. Métricas de uso: porcentaje de componentes del sistema frente a componentes locales, número de productos en la última versión, inserciones y desvinculaciones (*detach*) de componentes en Figma. Métricas de efecto: tiempo de entrega de pantallas, número de bugs de UI y de accesibilidad, consistencia visual detectada en pruebas.

**Por qué importa.** Un sistema compite por presupuesto con funcionalidades de producto. Si no puedes demostrar uso y ahorro, se recorta. También sirve para decidir dónde invertir: un componente que todo el mundo desvincula en Figma está mal diseñado o le falta una variante.

**Cómo reconocerlo en el código.** Scripts que analizan imports (`@empresa/ui` frente a componentes propios), reglas de lint que cuentan valores sin token, paneles con datos de Figma Library Analytics, encuestas periódicas a equipos.

**Lo que te preguntan.**
- *¿Cómo sabrías si el design system funciona?* Combinando cobertura (cuánto del código usa el sistema), salud (versiones al día, pocos overrides) y efecto (menos bugs de UI, menos tiempo por pantalla), más feedback cualitativo.

**Dónde estudiarlo.**
- [Figma: library analytics](https://help.figma.com/hc/en-us/articles/360039238353-View-and-explore-library-analytics): qué datos de uso de componentes y variables da Figma y cómo leerlos. (gratis, requiere plan de pago para usarlo)
