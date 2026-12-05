# 08 · El navegador: lo mínimo para leer código frontend

Los frameworks cambian cada año; el navegador, mucho menos. Cuando un componente generado por IA va lento, parpadea o bloquea la página, la causa casi siempre está en cómo el navegador construye y pinta la página o en cómo ejecuta JavaScript. Este archivo cubre esas dos bases.

---

### DOM y critical rendering path `Junior`

**Qué es.** El navegador convierte el HTML en el **DOM** (árbol de nodos) y el CSS en el **CSSOM**; los combina en el árbol de renderizado, calcula la posición y tamaño de cada caja (**layout**), la pinta (**paint**) y compone las capas en pantalla (**composite**). El *critical rendering path* es esa secuencia hasta el primer pintado. El CSS bloquea el renderizado (el navegador no pinta hasta tener el CSS necesario) y los `<script>` sin `defer` ni `async` bloquean el parseo del HTML.

**Por qué importa.** Explica decisiones que verás en el código: CSS crítico en línea, scripts con `defer`, fuentes con `font-display`, imágenes con dimensiones para evitar saltos. También explica problemas de rendimiento en interacción: cambiar propiedades que afectan al layout (`width`, `top`) en bucle provoca recálculos costosos, mientras que `transform` y `opacity` solo afectan a la composición.

**Cómo reconocerlo en el código.** Bien: `<script defer>` o módulos (`type="module"`, diferidos por defecto), `<link rel="preload">` para recursos críticos, animaciones con `transform`. Mal: lecturas y escrituras de layout intercaladas en un bucle (`el.offsetHeight` seguido de cambiar estilos), *layout thrashing*, animaciones de `left` o `height` en JavaScript.

**Lo que te preguntan.**
- *¿Qué pasa desde que escribes una URL hasta que ves la página?* DNS, conexión TCP/TLS, petición HTTP, parseo de HTML en DOM, CSS en CSSOM, ejecución de scripts, árbol de renderizado, layout, paint y composite.
- *¿Por qué animar `transform` es más barato que animar `left`?* `transform` se resuelve en la fase de composición, a menudo en la GPU, sin recalcular layout ni repintar.

**Dónde estudiarlo.**
- [web.dev: Understand the critical path](https://web.dev/articles/critical-rendering-path): explicación del camino crítico y qué recursos lo bloquean. (gratis)
- [web.dev: Learn CSS](https://web.dev/learn/css): curso completo de CSS que incluye cascada, layout y rendimiento. (gratis)

---

### Event loop y el hilo principal `Mid`

**Qué es.** JavaScript en el navegador se ejecuta en un solo hilo principal que también hace layout, pintado y gestión de eventos. El **event loop** coge una tarea (un evento, un `setTimeout`, un mensaje), la ejecuta entera, vacía la cola de **microtareas** (promesas resueltas, `queueMicrotask`) y, si toca, deja al navegador renderizar. Mientras una tarea se ejecuta, la página no responde. Las tareas de más de 50 ms se consideran *long tasks*.

**Por qué importa.** Es la base de INP (la métrica de respuesta a la interacción): un clic que dispara 300 ms de JavaScript deja la pantalla congelada 300 ms. También explica bugs de orden ("¿por qué este `console.log` sale antes que aquel?") y por qué un `await` dentro de un bucle cambia el comportamiento. Muchos componentes generados hacen trabajo pesado en el manejador del evento; tu revisión debe detectarlo.

**Cómo reconocerlo en el código.** Señales de riesgo: filtrados u ordenaciones de miles de elementos en un `onChange`, `JSON.parse` de respuestas enormes en el hilo principal, efectos que se encadenan provocando varios renders. Soluciones que verás: `startTransition` y `useDeferredValue` en React, `requestAnimationFrame` para trabajo visual, `scheduler.yield()` o `setTimeout` para trocear tareas, Web Workers para cálculo pesado, virtualización de listas largas.

**Lo que te preguntan.**
- *¿En qué orden se ejecutan `setTimeout(fn, 0)` y `Promise.resolve().then(fn)`?* Primero la promesa (microtarea, al terminar la tarea actual) y después el timeout (tarea nueva).
- *¿Cómo evitas que un cálculo pesado bloquee la interfaz?* Troceándolo y cediendo el hilo entre partes, moviéndolo a un Web Worker o marcando la actualización como no urgente.

**Dónde estudiarlo.**
- [Jake Archibald: In The Loop (JSConf.Asia)](https://www.youtube.com/watch?v=cCOL7MC4Pl0): la charla de referencia sobre el event loop, tareas, microtareas y renderizado. (gratis)
- [MDN: modelo de ejecución de JavaScript](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Execution_model): explicación formal de agentes, colas de tareas y microtareas. (gratis)
