# 05 · Accesibilidad

La accesibilidad es donde el código generado por IA falla más a menudo sin que nadie lo note: el componente se ve bien, los tests pasan y un usuario de teclado no puede cerrar el diálogo. En la Unión Europea, además, ya es una obligación legal para muchos productos. Este archivo cubre lo que necesitas para revisar UI con criterio.

---

### WCAG 2.2 y el estado de WCAG 3 `Junior`

**Qué es.** Las *Web Content Accessibility Guidelines* (WCAG) del W3C son el estándar de referencia. Se organizan en cuatro principios (perceptible, operable, comprensible, robusto) y criterios de éxito con tres niveles: A, AA y AAA. La versión vigente es **WCAG 2.2** (recomendación W3C de octubre de 2023), que añadió nueve criterios, entre ellos foco no oculto por otros elementos, tamaño mínimo de objetivo táctil (24×24 px en AA), alternativas a gestos de arrastre, autenticación accesible (sin exigir resolver puzles cognitivos) y ayuda consistente. También declaró obsoleto el criterio 4.1.1 (*Parsing*). El objetivo habitual de empresas y leyes es **AA**.

**WCAG 3** sigue siendo un borrador de trabajo: el W3C publicó nuevas versiones en marzo y septiembre de 2026, sus requisitos todavía cambian y no se espera como estándar terminado hasta dentro de varios años. No sustituye a WCAG 2, que seguirá vigente mucho tiempo después.

**Por qué importa.** Cuando alguien dice "cumplimos accesibilidad", la pregunta es "¿qué versión y qué nivel?". Hoy la respuesta defendible es WCAG 2.2 AA. Diseñar contra WCAG 3 todavía es prematuro; conocer su dirección (resultados medibles, más peso de la experiencia real) sí ayuda a anticipar.

**Cómo reconocerlo en el código.** Una declaración de accesibilidad publicada, tests automáticos con axe en CI, criterios de aceptación con referencias a criterios WCAG ("cumple 2.4.7 Focus Visible"), botones e iconos táctiles con área mínima definida por tokens.

**Lo que te preguntan.**
- *¿Qué cambió en WCAG 2.2?* Nuevos criterios sobre foco visible y no tapado, tamaño mínimo de objetivos, alternativas al arrastre, autenticación sin pruebas cognitivas y ayuda consistente; se retiró *Parsing*.
- *¿Hay que migrar a WCAG 3?* No todavía: es un borrador. El objetivo actual es WCAG 2.2 AA.

**Dónde estudiarlo.**
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/): el estándar completo. Para consultar, no para leer de corrido. (gratis)
- [What's New in WCAG 2.2 (W3C WAI)](https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/): los nueve criterios nuevos explicados con ejemplos. (gratis)
- [Introducción a WCAG 3 (W3C WAI)](https://www.w3.org/WAI/standards-guidelines/wcag/wcag3-intro/): estado actual del borrador y calendario. (gratis)
- [WCAG 3.0, borrador de septiembre de 2026](https://www.w3.org/TR/2026/WD-wcag-3.0-20260910/): la última versión publicada del borrador. (gratis)

---

### HTML semántico, ARIA y la primera regla de ARIA `Mid`

**Qué es.** ARIA (*Accessible Rich Internet Applications*) es un conjunto de atributos (`role`, `aria-label`, `aria-expanded`, `aria-describedby`...) que comunica a las tecnologías de asistencia lo que el HTML no expresa por sí solo. La **primera regla de ARIA** dice: si existe un elemento HTML nativo con la semántica y el comportamiento que necesitas, úsalo en lugar de añadir ARIA a otro elemento. Un `<button>` ya es enfocable, se activa con Enter y Espacio y se anuncia como botón; un `<div role="button">` necesita todo eso a mano.

**Por qué importa.** Más ARIA no significa más accesible: ARIA mal usado es peor que nada, porque promete un comportamiento que no existe. Los LLM tienden a añadir `aria-*` por todas partes, a veces contradictorios (`role="button"` en un `<a href>`, `aria-hidden="true"` en un elemento enfocable). Tu trabajo en la revisión es quitar ARIA innecesario y comprobar que el que queda es correcto.

**Cómo reconocerlo en el código.** Bien: `<button>`, `<a href>`, `<label for>`, `<nav>`, `<main>`, `<dialog>`, encabezados en orden. Mal: `<div onClick>` sin `role` ni `tabIndex`, `<span>` como enlace, `aria-label` en elementos no interactivos, iconos sin texto alternativo, `aria-hidden` en algo que recibe foco. Para widgets complejos (pestañas, combobox, menú) compara con los patrones de la *ARIA Authoring Practices Guide*.

**Lo que te preguntan.**
- *¿Cuál es la primera regla de ARIA?* No uses ARIA si un elemento HTML nativo hace lo mismo.
- *¿Por qué `<div onClick>` es un problema?* No es enfocable por teclado, no se activa con Enter o Espacio y el lector de pantalla no lo anuncia como interactivo.

**Dónde estudiarlo.**
- [Using ARIA (W3C)](https://www.w3.org/TR/using-aria/): las reglas de uso de ARIA, empezando por la primera. (gratis)
- [ARIA Authoring Practices Guide (APG)](https://www.w3.org/WAI/ARIA/apg/): patrones de teclado y roles para cada tipo de widget, con ejemplos funcionales. (gratis)
- [MDN: ARIA](https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA): referencia de cada rol y atributo. (gratis)

---

### Foco y navegación por teclado `Mid`

**Qué es.** Todo lo que se puede hacer con el ratón debe poder hacerse con teclado. Eso implica: orden de foco lógico (sigue el orden del DOM; evita `tabindex` positivos), foco siempre visible (`:focus-visible` con un indicador de contraste suficiente), gestión del foco en componentes dinámicos (al abrir un diálogo el foco entra y queda atrapado; al cerrarlo vuelve al elemento que lo abrió), atajos estándar (Escape cierra, flechas navegan dentro de menús y pestañas) y enlaces para saltar al contenido principal.

**Por qué importa.** Es lo primero que se rompe en UI generada y lo más fácil de comprobar: desenchufa el ratón y recorre la pantalla con Tab. Si un estilo de reset quita el `outline` sin sustituirlo, toda la aplicación es inutilizable para quien navega con teclado.

**Cómo reconocerlo en el código.** Señales malas: `outline: none` sin alternativa, `tabIndex={1}` o mayores, modales hechos con `div` sin trampa de foco, menús que solo abren en `onMouseEnter`. Señales buenas: token de anillo de foco (`--focus-ring`) usado en `:focus-visible`, uso de `<dialog>` o de componentes headless que gestionan el foco, `inert` en el contenido de fondo.

**Lo que te preguntan.**
- *¿Qué tiene que pasar con el foco al abrir y cerrar un modal?* Al abrir, va al primer elemento relevante o al título del diálogo y no puede salir del modal; al cerrar, vuelve al disparador.
- *¿`:focus` o `:focus-visible`?* `:focus-visible` muestra el indicador cuando el navegador estima que hace falta (teclado), sin molestar al hacer clic.

**Dónde estudiarlo.**
- [web.dev: Learn Accessibility](https://web.dev/learn/accessibility): curso gratuito con módulos de foco, teclado, ARIA y pruebas. (gratis)
- [Inclusive Components, de Heydon Pickering](https://inclusive-components.design/): cómo construir componentes concretos (pestañas, menús, toggles) de forma accesible, con razonamiento detallado. (gratis)

---

### Contraste y color `Junior`

**Qué es.** WCAG pide un contraste mínimo entre texto y fondo de **4.5:1** para texto normal y **3:1** para texto grande (AA), y **3:1** para componentes de interfaz y gráficos significativos (bordes de inputs, iconos que transmiten información, indicador de foco). Además, el color no puede ser el único medio de transmitir información: un campo con error necesita también un texto o icono, no solo el borde rojo.

**Por qué importa.** El texto con bajo contraste es el fallo más común en la web: el informe WebAIM Million de 2026 lo detectó en el 83,9 % de las páginas de inicio analizadas. La forma de evitarlo a escala es resolverlo en los tokens: si cada par semántico (`text.default` sobre `background.default`, `text.on-action` sobre `action.primary`) se valida en CI para todos los temas, los componentes heredan el contraste correcto.

**Cómo reconocerlo en el código.** Tests de contraste sobre pares de tokens en el pipeline; tokens con nombres que expresan el par (`on-primary`, `on-surface`); en revisión, textos grises claros (`text-gray-400` sobre blanco) o placeholders usados como etiqueta.

**Lo que te preguntan.**
- *¿Qué contraste necesita un botón?* El texto del botón, 4.5:1 sobre su fondo; el contorno del botón (si es lo que lo identifica), 3:1 contra el fondo adyacente.
- *¿Cómo garantizarías contraste en modo oscuro?* Validando automáticamente los pares de tokens semánticos en cada tema, no componente a componente.

**Dónde estudiarlo.**
- [WebAIM: Contrast Checker](https://webaim.org/resources/contrastchecker/): comprobador rápido con los umbrales AA y AAA. (gratis)
- [WebAIM Million](https://webaim.org/projects/million/): análisis anual de accesibilidad del millón de webs más visitadas; útil para saber qué fallos son más frecuentes. (gratis)

---

### Lectores de pantalla y pruebas de accesibilidad `Mid`

**Qué es.** Un lector de pantalla (NVDA y JAWS en Windows, VoiceOver en macOS e iOS, TalkBack en Android) convierte el árbol de accesibilidad del navegador en voz o braille. Ese árbol se construye a partir del HTML semántico y ARIA: nombre accesible, rol, estado y valor de cada elemento. Las pruebas combinan tres capas: automáticas (axe-core, Lighthouse, que detectan una parte de los problemas), manuales con teclado y con lector de pantalla, y con usuarios reales.

**Por qué importa.** Las herramientas automáticas detectan solo una fracción de los problemas: no saben si un texto alternativo describe bien la imagen o si el orden de lectura tiene sentido. Una aplicación con 100 en Lighthouse puede ser inutilizable con VoiceOver. Como senior debes defender que haya pruebas manuales en los flujos críticos (registro, pago, formularios principales).

**Cómo reconocerlo en el código.** `@axe-core/playwright`, `jest-axe` o el addon de accesibilidad de Storybook en los tests; regiones `aria-live` para anunciar cambios dinámicos (toasts, errores de validación); textos ocultos visualmente (`sr-only`) para dar contexto a iconos.

**Lo que te preguntan.**
- *¿Basta con axe en CI?* No. Detecta errores mecánicos (falta de etiqueta, contraste, ARIA inválido); no evalúa si la experiencia es comprensible. Hace falta prueba manual con teclado y lector de pantalla.
- *¿Cómo anuncias un mensaje que aparece sin recargar?* Con una región `aria-live` (`polite` en general, `assertive` solo para lo urgente) que exista en el DOM antes de cambiar su contenido.

**Dónde estudiarlo.**
- [axe-core](https://github.com/dequelabs/axe-core): el motor de reglas automáticas más usado, integrable en Playwright, Storybook y CI. (gratis)
- [The A11Y Project: checklist](https://www.a11yproject.com/checklist/): lista práctica basada en WCAG para revisar una pantalla. (gratis)

---

### European Accessibility Act (EAA) `Senior`

**Qué es.** La Directiva (UE) 2019/882, conocida como *European Accessibility Act*, se aplica desde el **28 de junio de 2025**. Exige requisitos de accesibilidad a una lista de productos y servicios vendidos en la UE: comercio electrónico, banca para consumidores, transporte de pasajeros, libros electrónicos, servicios de comunicaciones, terminales de pago y cajeros, entre otros. Cada país la transpone en su ley nacional y fija sanciones. La norma técnica que da presunción de conformidad es la **EN 301 549**; su versión 4.1.1, publicada en septiembre de 2026, se alinea con WCAG 2.2 AA y añade un mapeo a los requisitos del EAA, aunque su efecto legal pleno depende de su citación en el Diario Oficial de la UE.

**Por qué importa.** Ya no es una mejora opcional: si tu producto entra en el ámbito y no cumple, hay riesgo de sanciones y de retirada del mercado. Afecta a decisiones de arquitectura (el design system debe ser accesible por defecto para que lo sean los productos) y de proceso (pruebas, declaración de accesibilidad, canal de reclamaciones). Las microempresas que prestan servicios tienen exenciones; confirma siempre el alcance con el equipo legal.

**Cómo reconocerlo en el código.** Una página de declaración de accesibilidad, criterios WCAG en la definición de "terminado", auditorías externas periódicas, y un backlog de accesibilidad con prioridad propia.

**Lo que te preguntan.**
- *¿A quién afecta el EAA?* A empresas que ofrecen en la UE productos y servicios de la lista (comercio electrónico, banca, transporte, comunicaciones, e-books...), aunque tengan sede fuera de la UE.
- *¿Qué estándar técnico seguirías para cumplirlo?* EN 301 549, que remite a WCAG (2.1 AA en la versión citada hasta ahora; 2.2 AA en la 4.1.1). En la práctica, apuntar a WCAG 2.2 AA cubre ambas.

**Dónde estudiarlo.**
- [Comisión Europea: European Accessibility Act](https://commission.europa.eu/strategy-and-policy/policies/justice-and-fundamental-rights/disability/european-accessibility-act-eaa_en): página oficial con el alcance, plazos y enlace a la directiva. (gratis)
