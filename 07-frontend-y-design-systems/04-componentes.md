# 04 · Componentes: arquitectura, API y pruebas

Un agente puede escribir un `Dialog` en un minuto. Lo difícil es saber si ese diálogo atrapa el foco, se cierra con Escape, anuncia su título al lector de pantalla y respeta las variantes del sistema. Este archivo cubre cómo se organizan, construyen y prueban los componentes de un design system.

---

### Atomic design y sus críticas `Junior`

**Qué es.** *Atomic design* es el modelo mental propuesto por Brad Frost en 2013 que divide la interfaz en cinco niveles: átomos (botón, label, input), moléculas (campo de búsqueda = label + input + botón), organismos (cabecera completa), plantillas (estructura de página sin contenido real) y páginas (plantilla con contenido real). Su aportación fue pensar la UI como un sistema de piezas que se combinan, no como páginas sueltas.

**Por qué importa.** Lo encontrarás en carpetas `atoms/`, `molecules/`, `organisms/` y en entrevistas. Las críticas habituales: la frontera entre niveles es arbitraria (¿una tarjeta es molécula u organismo?), los equipos pierden tiempo clasificando en vez de construyendo, y la metáfora química no ayuda a decidir la API. El propio autor lo presenta como modelo mental, no como estructura obligatoria de carpetas. Muchos sistemas actuales usan categorías más funcionales: *primitives*, *components*, *patterns*, *layouts*.

**Cómo reconocerlo en el código.** Directorios con los cinco nombres; o una variante funcional (`primitives/`, `components/`, `patterns/`). Señal de que el modelo se volvió un problema: el mismo componente duplicado en `molecules/` y `organisms/`, o imports circulares entre niveles.

**Lo que te preguntan.**
- *¿Usarías atomic design en un proyecto nuevo?* Como forma de pensar la composición, sí; como estructura rígida de carpetas, solo si el equipo está de acuerdo en los criterios. Lo importante es que cada componente tenga un nivel de abstracción claro y dependencias en una sola dirección.

**Dónde estudiarlo.**
- [Atomic Design, capítulo 2 (Brad Frost)](https://atomicdesign.bradfrost.com/chapter-2/): la metodología explicada por su autor, incluido su carácter de modelo mental. (gratis)
- [Atomic Web Design (post original)](https://bradfrost.com/blog/post/atomic-web-design/): el artículo de 2013 donde se propuso. (gratis)

---

### Componentes headless (unstyled) `Mid`

**Qué es.** Un componente *headless* implementa comportamiento y accesibilidad (gestión del foco, navegación por teclado, roles y atributos ARIA, posicionamiento de popovers, cierre con Escape) sin imponer estilos. Tú pones el CSS con tus tokens. Las opciones principales en 2026:

- **Radix Primitives**: componentes React sin estilos con API de partes (`Dialog.Root`, `Dialog.Trigger`, `Dialog.Content`). Muy extendido por ser la base histórica de shadcn/ui.
- **React Aria** (Adobe): hooks y componentes con el soporte de accesibilidad e internacionalización más exhaustivo; base de React Spectrum.
- **Base UI**: de parte del equipo que creó Radix, Material UI y Floating UI. Versión 1.0 estable en diciembre de 2025, con desarrollo activo en la línea 1.x.
- **Ark UI**: componentes headless para React, Vue, Solid y Svelte basados en máquinas de estado (Zag.js).

**Por qué importa.** Un `Combobox` o un `Menu` accesibles son cientos de líneas de casos límite que un agente rara vez acierta desde cero. La decisión senior es casi siempre "no construyas el comportamiento, construye el estilo": se usa una librería headless y el sistema aporta tokens, variantes y documentación. El trade-off es la dependencia: cambiar de librería después implica migrar la API de cada componente.

**Cómo reconocerlo en el código.** Imports de `@radix-ui/react-*`, `radix-ui`, `react-aria-components`, `@base-ui/react` o `@ark-ui/*`; componentes del sistema que son envoltorios finos sobre ellos. Señal de alarma: un `div` con `onClick` y gestión manual del foco haciendo lo que ya hace una de estas librerías.

**Lo que te preguntan.**
- *¿Por qué no escribir tu propio dropdown?* Por accesibilidad y casos límite: teclado, foco, lectores de pantalla, scroll, posicionamiento y portales. Las librerías headless ya los resuelven y tienen tests.
- *¿Headless o librería con estilos (Material UI, Chakra)?* Headless si tienes tu propio design system; con estilos si quieres velocidad y aceptas su apariencia.

**Dónde estudiarlo.**
- [Radix Primitives](https://www.radix-ui.com/primitives): documentación con la API de partes y la sección de accesibilidad de cada componente. (gratis)
- [React Aria](https://react-aria.adobe.com/): la referencia más completa en accesibilidad e i18n de componentes. (gratis)
- [Base UI](https://base-ui.com/): la librería headless más reciente con versión estable. (gratis)
- [Ark UI](https://ark-ui.com/): la opción multiframework. (gratis)

---

### shadcn/ui y el modelo "copia el código en tu repo" `Mid`

**Qué es.** shadcn/ui no es un paquete que instalas como dependencia: es una colección de componentes que una CLI copia en tu repo (`npx shadcn add button`), construidos sobre una librería headless y estilados con Tailwind y variables CSS. El código pasa a ser tuyo. Desde julio de 2026 la base por defecto al iniciar un proyecto es **Base UI**; Radix sigue soportado y React Aria se añadió como tercera opción. Su sistema de *registry* permite que una empresa publique sus propios componentes en el mismo formato.

**Por qué importa.** El modelo cambia el contrato: no recibes actualizaciones automáticas ni *breaking changes* sorpresa, pero eres responsable de mantener el código y de traer mejoras a mano. Para la IA es un punto a favor: el código del componente está en el repo y el agente lo lee y lo modifica como cualquier otro archivo. El riesgo es la deriva: diez equipos copiando y modificando el mismo botón acaban con diez botones.

**Cómo reconocerlo en el código.** Un `components.json` en la raíz, una carpeta `components/ui/` con archivos en minúsculas (`button.tsx`, `dialog.tsx`), uso de `cva` y de una función `cn()` para combinar clases, variables CSS como `--primary` y `--background` en el CSS global.

**Lo que te preguntan.**
- *¿Ventajas y riesgos de copiar componentes frente a instalar un paquete?* Control total y cero dependencia de versiones frente a mantenimiento propio y riesgo de divergencia entre equipos. En una empresa grande se combina con un registry interno para centralizar.

**Dónde estudiarlo.**
- [shadcn/ui: documentación](https://ui.shadcn.com/docs): la explicación oficial del modelo "open code" y de la CLI. (gratis)
- [shadcn/ui: Base UI por defecto (changelog julio 2026)](https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default): el cambio de base por defecto y su motivo. (gratis)

---

### API de componentes: composición, slots y variantes `Senior`

**Qué es.** Diseñar la API de un componente es decidir qué puede variar y cómo. Patrones principales:

- **Composición**: en vez de un componente con veinte props (`title`, `subtitle`, `footerButtons`...), subcomponentes que se combinan: `<Card><Card.Header/><Card.Body/></Card>`.
- **Slots**: huecos con nombre para contenido arbitrario (`children`, `icon`, `actions`). En Radix y Base UI, `asChild` o `render` permiten que el componente "preste" su comportamiento a otro elemento (por ejemplo, un enlace con aspecto de botón).
- **Variantes**: un conjunto cerrado de opciones visuales tipadas (`variant`, `size`, `tone`), declaradas con `cva` o similar, que se mapean a tokens.

```tsx
const button = cva("inline-flex items-center rounded-md font-medium", {
  variants: {
    variant: { primary: "bg-action-primary text-on-action", ghost: "bg-transparent" },
    size: { sm: "h-8 px-3 text-sm", md: "h-10 px-4" },
  },
  defaultVariants: { variant: "primary", size: "md" },
});
```

**Por qué importa.** Una API demasiado abierta deja que cada uso invente su versión; una demasiado cerrada empuja a los equipos a copiar el componente. Con IA, una API cerrada y tipada es una ventaja: el modelo solo puede elegir entre valores válidos y TypeScript rechaza lo demás.

**Cómo reconocerlo en el código.** Props con uniones de literales, `defaultVariants`, `compoundVariants` para combinaciones (por ejemplo, `ghost` + `danger`), subcomponentes exportados como propiedades. Señal de API agotada: props booleanas que se multiplican (`isLarge`, `isSmall`, `isOutlined`, `isRounded`) y combinaciones imposibles.

**Lo que te preguntan.**
- *¿Props booleanas o una prop `variant`?* `variant` con valores cerrados: evita estados imposibles (`isPrimary` y `isDanger` a la vez) y documenta las opciones en el tipo.
- *¿Cuándo usarías composición en lugar de props?* Cuando el contenido varía en estructura, no solo en texto: cabeceras con o sin acciones, pies opcionales, contenido mixto.

**Dónde estudiarlo.**
- [cva](https://cva.style/): variantes, `compoundVariants` y tipado con TypeScript. (gratis)
- [Base UI: quick start](https://base-ui.com/react/overview/quick-start): ejemplo de API por partes y de cómo se aplican estilos a un componente headless. (gratis)

---

### Storybook `Mid`

**Qué es.** Storybook es un entorno para desarrollar, documentar y probar componentes aislados. Cada "historia" es un estado concreto del componente (`Primary`, `Disabled`, `Loading`, `ConTextoLargo`). Sobre esas historias se montan documentación automática, pruebas de interacción, pruebas de accesibilidad (con axe) y pruebas visuales. Storybook 11 salió a principios de diciembre de 2026; desde la 10.3 incluye un servidor MCP para que los agentes busquen componentes, lean su documentación, vean qué historias afecta un cambio y ejecuten sus tests.

**Por qué importa.** Las historias son la especificación ejecutable del componente: dicen qué estados existen y cómo se ven. Al revisar un componente nuevo generado por IA, pedir sus historias obliga a pensar en estados (vacío, error, carga, texto largo, RTL) que el agente suele olvidar.

**Cómo reconocerlo en el código.** Carpeta `.storybook/`, archivos `*.stories.tsx`, scripts `storybook` y `build-storybook`, un Storybook publicado como documentación del sistema.

**Lo que te preguntan.**
- *¿Para qué sirve Storybook además de documentar?* Para desarrollar componentes aislados, y como base de pruebas de interacción, accesibilidad y regresión visual sobre los mismos estados.

**Dónde estudiarlo.**
- [Storybook: documentación](https://storybook.js.org/docs): historias, docs y testing. (gratis)
- [Storybook 11: notas de la versión](https://storybook.js.org/releases/11.0): qué cambia en la versión vigente. (gratis)
- [Storybook: servidor MCP](https://storybook.js.org/docs/ai/reference/mcp-server): cómo exponer componentes e historias a agentes de IA. (gratis)

---

### Testing visual: Chromatic y capturas con Playwright `Senior`

**Qué es.** Las pruebas de regresión visual comparan capturas de pantalla de componentes o páginas con una versión aprobada y marcan las diferencias de píxeles. **Chromatic** (de los mantenedores de Storybook) lo hace en la nube sobre cada historia, en varios navegadores y temas, con un flujo de aprobación en el PR. **Playwright** lo ofrece en local o en CI con `expect(page).toHaveScreenshot()`, guardando las imágenes de referencia en el repo.

**Por qué importa.** Un cambio de token o de CSS global no rompe tests unitarios pero puede romper cien pantallas. Las pruebas visuales son la red que atrapa esos cambios. El trade-off: falsos positivos por fuentes, animaciones o diferencias de sistema operativo, y coste de revisar diffs. Se mitiga con entornos deterministas (mismo contenedor, fuentes locales, animaciones desactivadas) y aprobando cambios intencionados en el mismo PR.

**Cómo reconocerlo en el código.** Carpetas `__screenshots__/` o `*-snapshots/` con PNG; un paso de Chromatic en CI; `toHaveScreenshot` en tests de Playwright; configuración de umbrales (`maxDiffPixels`).

**Lo que te preguntan.**
- *¿Cómo evitarías que un cambio de token rompa la UI sin que nadie lo vea?* Pruebas visuales sobre las historias de todos los componentes en cada tema, que se ejecuten al cambiar el paquete de tokens.
- *¿Por qué fallan de forma intermitente?* Fuentes que cargan tarde, animaciones, datos dinámicos (fechas) o renderizado distinto entre máquinas.

**Dónde estudiarlo.**
- [Playwright: visual comparisons](https://playwright.dev/docs/test-snapshots): `toHaveScreenshot`, actualización de referencias y opciones de tolerancia. (gratis)
- [Chromatic: documentación](https://www.chromatic.com/docs/): pruebas visuales sobre Storybook con flujo de revisión en el PR. (gratis la documentación; el servicio tiene plan gratuito limitado)
- [Storybook: visual testing](https://storybook.js.org/docs/writing-tests/visual-testing): cómo se integran las pruebas visuales en el flujo de Storybook. (gratis)
