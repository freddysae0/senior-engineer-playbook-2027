# 10 · Rendimiento

El código generado suele ser correcto y lento de formas predecibles: consultas N+1, bucles anidados sobre listas grandes, serializar objetos enteros, llamadas en serie que podrían ir en paralelo. Encontrarlas exige medir, no adivinar.

---

### Profiling y flame graphs `Mid`

**Qué es.** Un *profiler* mide dónde gasta tiempo (CPU, espera) o memoria un programa mientras se ejecuta. Los de **muestreo** (*sampling*) capturan la pila de llamadas cada pocos milisegundos con poco coste, por lo que se pueden usar en producción. Un **flame graph** (Brendan Gregg) dibuja esas muestras: cada caja es una función, el ancho es la proporción de tiempo que aparece en las muestras y la altura es la profundidad de la pila. Las cajas anchas en la parte superior son donde se va el tiempo. El **profiling continuo** (Pyroscope, Parca, o los perfiles de los proveedores de observabilidad) guarda perfiles de producción todo el tiempo para compararlos entre versiones.

**Por qué importa.** La intuición sobre dónde está el cuello de botella falla casi siempre. Optimizar sin medir lleva a complicar código que no importaba. El flujo correcto: un síntoma medido (latencia p99 alta, CPU al 90%), un perfil que señala la función responsable, un cambio, y otra medición que confirma la mejora. Distingue también *on-CPU* (el código calcula) de *off-CPU* (el código espera: red, disco, locks): un servicio lento con la CPU baja está esperando, y un perfil de CPU no te lo mostrará.

**Cómo reconocerlo en el código.** Endpoints de `pprof` en servicios Go (`/debug/pprof`), `py-spy` en Python, `--cpu-prof` o `--inspect` en Node.js, la pestaña *Performance* de Chrome DevTools en frontend. Patrones que un perfil suele revelar: serialización JSON de objetos enormes, expresiones regulares compiladas en cada llamada, logs excesivos en el camino crítico, N+1 en el ORM.

**Lo que te preguntan.**
- *Un endpoint tarda 2 s. ¿Cómo lo investigas?* Primero una traza: ¿el tiempo está en mi código, en la base de datos o en otro servicio? Si es mi código, un perfil de CPU; si es la base de datos, `EXPLAIN ANALYZE`; si es espera, mirar *pools* y llamadas en serie.
- *¿Cómo se lee un flame graph?* El eje X no es el tiempo: es la proporción de muestras, ordenada alfabéticamente. Busca las mesetas anchas arriba.

**Dónde estudiarlo.**
- [Flame Graphs (Brendan Gregg)](https://www.brendangregg.com/flamegraphs.html): la explicación del autor, con variantes (CPU, memoria, off-CPU).
- [pprof](https://github.com/google/pprof): la herramienta de Google para visualizar perfiles, estándar en Go.
- [py-spy](https://github.com/benfred/py-spy): profiler de muestreo para Python que se engancha a un proceso en marcha sin reiniciarlo.
- [Profiling Node.js Applications (Node.js Learn)](https://nodejs.org/en/learn/getting-started/profiling): guía oficial.
- [Analyze runtime performance (Chrome DevTools)](https://developer.chrome.com/docs/devtools/performance): profiling de frontend.
- [speedscope](https://www.speedscope.app/): visor de flame graphs en el navegador que acepta perfiles de muchos lenguajes.
- [Grafana Pyroscope](https://grafana.com/oss/pyroscope/): profiling continuo open source.

---

### Benchmarks `Mid`

**Qué es.** Un benchmark mide el rendimiento de un trozo de código de forma repetible para comparar alternativas o detectar regresiones. Los *microbenchmarks* miden funciones aisladas (`go test -bench`, JMH en Java, `vitest bench`, `pytest-benchmark`); los *macrobenchmarks* miden el sistema completo.

**Por qué importa.** Los microbenchmarks engañan con facilidad: el compilador elimina código cuyo resultado no se usa, la caché de CPU está caliente, el JIT no ha optimizado aún, la máquina tiene ruido de otros procesos. Un benchmark serio calienta antes de medir, repite muchas veces, reporta la distribución (no solo la media) y compara con una prueba estadística. Y una mejora del 30% en una función que representa el 1% del tiempo total no cambia nada: el perfil dice dónde merece la pena.

**Cómo reconocerlo en el código.** Funciones `BenchmarkXxx` en Go, ficheros `*.bench.ts`, anotaciones `@Benchmark` (JMH), jobs de CI que comparan benchmarks con la rama principal. Señal de alarma: "lo he medido con `console.time` una vez y va el doble de rápido".

**Lo que te preguntan.**
- *¿Por qué un microbenchmark puede mentir?* Eliminación de código muerto, calentamiento del JIT, cachés, ruido del sistema y entradas poco realistas.

**Dónde estudiarlo.**
- [Systems Performance, 2nd ed. (Brendan Gregg)](https://www.brendangregg.com/systems-performance-2nd-edition-book.html): el libro de referencia sobre metodología de rendimiento, benchmarking y observabilidad del sistema operativo (de pago).

---

### Pruebas de carga con k6 `Mid`

**Qué es.** Una prueba de carga simula muchos usuarios contra un sistema para ver cómo se comporta bajo presión. Tipos habituales: *smoke* (carga mínima, ¿funciona?), *average-load* (carga normal), *stress* (por encima de lo normal), *spike* (pico súbito), *soak* (carga sostenida durante horas, para encontrar fugas) y *breakpoint* (subir hasta que rompe). **k6** (Grafana) escribe los escenarios en JavaScript y permite definir umbrales (*thresholds*) que hacen fallar la prueba si, por ejemplo, el p95 supera los 500 ms.

**Por qué importa.** Muchos fallos solo aparecen con concurrencia: *pools* de conexiones agotados, *locks* en la base de datos, colas que crecen sin límite, *autoscaling* que llega tarde. Saber cuánta carga aguanta el sistema antes de un lanzamiento o una campaña evita descubrirlo en producción. El entorno importa: probar contra un staging con la mitad de recursos y una base de datos vacía da números que no se parecen a producción.

**Cómo reconocerlo en el código.**

```js
import http from "k6/http";
export const options = {
  stages: [{ duration: "2m", target: 200 }, { duration: "5m", target: 200 }],
  thresholds: {
    http_req_duration: ["p(95)<500"],   // falla si el p95 pasa de 500 ms
    http_req_failed: ["rate<0.01"],     // o si más del 1% de peticiones falla
  },
};
export default function () { http.get("https://staging.example.com/api/products"); }
```

**Lo que te preguntan.**
- *¿Cómo preparas un servicio para un pico de 10x en Black Friday?* Prueba de carga a 10x (y más) en un entorno representativo, localizar el primer cuello de botella (suele ser la base de datos o un *pool*), ajustar límites y *autoscaling*, preparar degradación controlada (*rate limiting*, desactivar funciones caras con flags) y repetir.

**Dónde estudiarlo.**
- [Grafana k6 documentation](https://grafana.com/docs/k6/latest/): documentación oficial con ejemplos.
- [Load test types (k6)](https://grafana.com/docs/k6/latest/testing-guides/test-types/): cuándo usar cada tipo de prueba de carga.

---

### Presupuestos de rendimiento `Senior`

**Qué es.** Un presupuesto de rendimiento (*performance budget*) es un límite explícito que el equipo se compromete a no superar: tamaño del bundle de JavaScript, tiempo de carga, Core Web Vitals (LCP, INP, CLS) en frontend, o latencia p95 por endpoint en backend. Se comprueba de forma automática en CI y un PR que lo rompe no entra sin una decisión explícita.

**Por qué importa.** El rendimiento se degrada poco a poco: cada PR añade una dependencia o una consulta, ninguno parece grave y en un año la página tarda el doble. Un presupuesto convierte "que vaya rápido" en una regla verificable, y obliga a discutir el trade-off cuando una funcionalidad lo necesita romper. Con agentes que añaden dependencias sin pensarlo, es la única forma de que el peso no crezca solo.

**Cómo reconocerlo en el código.** `size-limit` o `bundlesize` en `package.json`; Lighthouse CI con `budgets.json`; umbrales de k6 en el pipeline; SLOs de latencia por endpoint. Señal de alarma: nadie sabe cuánto pesa el bundle ni cuál es el p95 de la API.

**Lo que te preguntan.**
- *¿Qué métricas de frontend vigilarías?* Las Core Web Vitals: LCP (cuánto tarda en verse el contenido principal), INP (lo rápido que responde la página a las interacciones) y CLS (cuánto se mueve el contenido mientras carga), medidas con usuarios reales y no solo en el laboratorio.

**Dónde estudiarlo.**
- [Performance budgets 101 (web.dev)](https://web.dev/articles/performance-budgets-101): qué medir, cómo fijar los límites y cómo aplicarlos.
- [Web Vitals (web.dev)](https://web.dev/articles/vitals): definición oficial y umbrales de las Core Web Vitals.
