# 02 · Herramientas para leer código

Leer código a ojo, archivo por archivo, no escala. Las herramientas de este archivo responden a preguntas concretas: "¿dónde se define esto?", "¿quién lo llama?", "¿en qué sitios se usa este patrón?", "¿qué valor tiene esta variable cuando falla?". Aprende un atajo de cada una y úsalo hasta que sea automático.

---

### Navegación semántica con LSP `Junior`

**Qué es.** El Language Server Protocol (LSP) es el estándar con el que los editores hablan con un servidor que entiende el lenguaje (tsserver, gopls, pyright, rust-analyzer, jdtls). Gracias a él, cualquier editor ofrece las mismas operaciones: *go to definition*, *go to type definition*, *find references*, *go to implementation*, *call hierarchy* (quién llama a esta función y a quién llama ella) y *rename symbol*.

**Por qué importa.** Es la diferencia entre buscar texto y buscar significado. `rg save` te devuelve 400 coincidencias; *find references* sobre `OrderRepository.save` te devuelve las 6 llamadas reales. *Call hierarchy* te dibuja el árbol de llamadas sin abrir archivos a mano. Los agentes de IA también usan LSP por debajo: si tú no lo dominas, delegas sin poder comprobar.

**Cómo reconocerlo en el código.** Los atajos de VS Code (y equivalentes en JetBrains, Neovim, Zed):
- `F12` definición, `Alt+F12` vistazo (*peek*) sin perder tu sitio.
- `Shift+F12` referencias, `Ctrl+F12` implementaciones (clave con interfaces e inyección de dependencias).
- `Shift+Alt+H` jerarquía de llamadas.
- `Alt+←` volver. Navegar es ir y volver; sin el "volver" te pierdes.

Límites: el LSP no ve llamadas por reflexión, por strings (`handlers[name]()`), por inyección configurada en YAML ni entre servicios. Ahí vuelves a `rg`.

**Lo que te preguntan.**
- *"¿Cómo encuentras todos los sitios que se rompen si cambias la firma de esta función?"* → *Find references* y el compilador/type checker; después `rg` por usos dinámicos (strings, reflexión) que el LSP no ve; y los tests.

**Dónde estudiarlo.**
- [Language Server Protocol (Microsoft)](https://microsoft.github.io/language-server-protocol/): la especificación y la lista de servidores por lenguaje (gratis).
- [VS Code: Code Navigation](https://code.visualstudio.com/docs/editing/editingevolved): todas las operaciones de navegación con sus atajos (gratis).

---

### Búsqueda de texto con ripgrep `Junior`

**Qué es.** `ripgrep` (`rg`) es un buscador de texto por expresiones regulares, muy rápido, que respeta `.gitignore` y salta binarios por defecto. Es la herramienta de lectura más usada después del editor, y la que usan por debajo muchos agentes de código.

**Por qué importa.** Encuentra lo que el LSP no ve: strings de configuración, nombres de rutas, mensajes de error que aparecen en un log, claves de feature flags, SQL embebido. Cuando un usuario te pega un error, `rg "Payment declined"` te lleva a la línea que lo emite en segundos.

**Cómo reconocerlo en el código.** Comandos que conviene saber de memoria:

```bash
rg -n "TODO|FIXME|HACK"            # deuda declarada
rg -tts "process\.env\.\w+" -o     # variables de entorno usadas en TS
rg -F "user.id!"                   # texto literal, sin regex
rg -l "stripe" --glob '!**/test/**' # solo nombres de archivo, excluyendo tests
rg -C 3 "catch \(e\) \{\s*\}" -U    # catch vacíos, con contexto (-U multilínea)
rg --files | rg -i migration        # buscar en nombres de archivo
```

`git grep` hace lo mismo sobre el repo versionado y puede buscar en otra rama o commit (`git grep "foo" v1.2.0`).

**Lo que te preguntan.**
- *"Te llega un error de producción con un mensaje. ¿Cómo encuentras el origen?"* → Buscar el texto literal (o la parte fija si tiene variables interpoladas), mirar el stack trace, y si el mensaje viene de una librería, buscar en `node_modules`/el código de la dependencia.

**Dónde estudiarlo.**
- [ripgrep](https://github.com/BurntSushi/ripgrep): instalación y comparación con otras herramientas (gratis).
- [ripgrep: GUIDE.md](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md): guía oficial con filtros por tipo, globs y reemplazos (gratis).
- [git grep](https://git-scm.com/docs/git-grep): referencia oficial para buscar en cualquier revisión del historial (gratis).

---

### Búsqueda estructural: ast-grep y Semgrep `Mid`

**Qué es.** La búsqueda estructural compara contra el árbol sintáctico (AST), no contra el texto. Escribes un patrón que parece código, con comodines (*metavariables*), y la herramienta encuentra todas las formas equivalentes aunque cambien los espacios, los saltos de línea o los nombres. `ast-grep` usa tree-sitter y sirve para buscar y reescribir; Semgrep se centra en reglas de seguridad y calidad.

**Por qué importa.** Hay preguntas imposibles con regex: "todas las llamadas a `fetch` que no tienen `await`", "todos los `catch` que no relanzan ni registran", "todos los `JSON.parse` sobre datos de `req.body`". Con un patrón estructural respondes en segundos sobre todo el repo, y puedes convertir la búsqueda en una regla de CI para que el problema no vuelva. Muy útil para auditar en bloque el código que generó un agente.

**Cómo reconocerlo en el código.**

```bash
# console.log con cualquier número de argumentos
ast-grep run -p 'console.log($$$ARGS)' -l ts

# catch que no hace nada con el error
ast-grep run -p 'try { $$$BODY } catch ($E) { }' -l ts

# comparaciones de igualdad débil en JS
ast-grep run -p '$A == $B' -l js
```

`$X` captura un nodo; `$$$X` captura cero o más. Si el repo tiene un `sgconfig.yml` o una carpeta `.semgrep/`, alguien ya convirtió patrones en reglas: léelas, cuentan los errores que el equipo ya sufrió.

**Lo que te preguntan.**
- *"¿Cómo comprobarías que nadie más en el código comete el mismo bug que acabas de arreglar?"* → Escribir el patrón del bug en ast-grep/Semgrep, ejecutarlo en todo el repo y añadirlo como regla al CI.

**Dónde estudiarlo.**
- [ast-grep](https://ast-grep.github.io/): documentación oficial, con un *playground* para probar patrones en el navegador (gratis).
- [ast-grep: sintaxis de patrones](https://ast-grep.github.io/guide/pattern-syntax.html): metavariables, captura múltiple y matices de cada lenguaje (gratis).
- [Semgrep: documentación](https://semgrep.dev/docs/): reglas estructurales orientadas a seguridad, con un registro de reglas públicas (gratis la herramienta base).

---

### El debugger como herramienta de lectura `Mid`

**Qué es.** Un debugger te deja pausar la ejecución en un punto (*breakpoint*), ver el valor de cada variable, la pila de llamadas, y avanzar paso a paso (*step over*, *step into*, *step out*). No es solo para arreglar bugs: es la forma más fiable de saber qué hace el código de verdad con datos reales.

**Por qué importa.** Leer código estático te obliga a simular la ejecución en la cabeza, y la cabeza se equivoca con el polimorfismo, la inyección de dependencias, los decoradores y los middlewares. Un breakpoint en el controlador y un *step into* te enseñan el camino real en dos minutos. Para un senior, saber usar breakpoints condicionales y *logpoints* en vez de llenar el código de `console.log` es una señal de oficio.

**Cómo reconocerlo en el código.** Técnicas que debes dominar:
- **Breakpoint condicional:** solo para cuando `order.id === "abc"`. Imprescindible en bucles.
- **Logpoint:** imprime un mensaje sin parar ni tocar el código.
- **Pausa en excepciones:** el debugger para donde se lanza el error, aunque luego alguien lo capture y lo oculte.
- **Call stack:** cada marco es una función; haz clic para ver sus variables locales. Es un stack trace vivo.
- **Watch:** expresiones que se recalculan en cada paso.
- Node: `node --inspect` y Chrome DevTools o VS Code. Python: `breakpoint()` abre `pdb`. Go: Delve (`dlv`). JVM: el debugger del IDE.

**Lo que te preguntan.**
- *"¿Debugger o logs?"* → Debugger en local para entender un flujo y fallos reproducibles; logs y trazas en producción y en problemas de concurrencia o temporización, donde pausar cambia el comportamiento.

**Dónde estudiarlo.**
- [VS Code: Debugging](https://code.visualstudio.com/docs/debugtest/debugging): breakpoints condicionales, logpoints y configuración de `launch.json` (gratis).
- [Chrome DevTools: depurar JavaScript](https://developer.chrome.com/docs/devtools/javascript): el debugger del navegador, también usable con Node (gratis).
- [Node.js: Debugging](https://nodejs.org/en/learn/getting-started/debugging): `--inspect` y cómo conectar un cliente (gratis).
- [Python: pdb](https://docs.python.org/3/library/pdb.html): comandos del debugger estándar de Python (gratis).

---

### Leer logs y trazas `Mid`

**Qué es.** Los logs son los mensajes que el sistema escribe mientras funciona; las trazas distribuidas conectan, con un identificador común, todo lo que pasó en varios servicios para atender una petición. Juntos son la forma de "leer" el código en producción, donde no puedes poner un breakpoint.

**Por qué importa.** El código dice lo que *puede* pasar; los logs dicen lo que *pasó*. Leer logs bien significa reconstruir una línea temporal, distinguir causa de síntoma (el primer error, no el más ruidoso) y correlacionar por `request_id` o `trace_id`. También te enseñan a juzgar los logs del código que revisas: si un fallo no deja rastro, alguien perderá horas.

**Cómo reconocerlo en el código.**
- Logs estructurados (JSON con campos) frente a strings sueltos: los primeros se pueden filtrar y agregar.
- Niveles usados con criterio (`error` = alguien tiene que actuar) o sin él (todo es `info`).
- Un identificador de correlación propagado en cabeceras (`traceparent`, `x-request-id`).
- Datos sensibles en logs: tokens, emails, cuerpos completos de petición. Es un hallazgo de revisión.
- Para leer logs en local: `jq` para JSON (`jq 'select(.level=="error") | .msg'`).

**Lo que te preguntan.**
- *"Un endpoint falla el 2 % de las veces. ¿Cómo lo investigas?"* → Filtrar logs por esa ruta y estado, agrupar por causa, buscar el primer error de cada petición fallida por `trace_id`, comparar con las que funcionan (qué cambia: tenant, tamaño, región, versión desplegada).

**Dónde estudiarlo.**
- [OpenTelemetry: trazas](https://opentelemetry.io/docs/concepts/signals/traces/): conceptos de trazas, spans y propagación de contexto (gratis).
- [Google SRE Book: Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/): método de hipótesis y pruebas para investigar fallos con datos del sistema (gratis).
- [jq](https://jqlang.org/): la herramienta estándar para filtrar logs JSON en la terminal (gratis).

---

### Leer stack traces `Junior`

**Qué es.** Un stack trace es la lista de llamadas activas en el momento de un error: qué función llamó a cuál, con archivo y línea. Cada lenguaje lo imprime con su orden y su formato, y saber leerlos rápido es lo que más tiempo ahorra al depurar.

**Por qué importa.** La línea que lanza el error casi nunca es donde está el bug; el bug suele estar en tu código, un par de marcos más arriba, pasando un valor incorrecto a una librería. Saber filtrar marcos de librerías, encontrar el primer marco de *tu* código y leer las causas encadenadas convierte un muro de texto en una pista.

**Cómo reconocerlo en el código.**
- **Orden:** Python escribe "most recent call last": el error está abajo. Java, JavaScript y Go ponen el marco más reciente arriba.
- **Causas encadenadas:** Java `Caused by:` (la causa raíz suele ser la última), Python "During handling of the above exception..." o "The above exception was the direct cause...", JS `error.cause`, Go `errors.Is`/`errors.As` con errores envueltos (`%w`).
- **Async:** en JS los marcos con `async` pueden cortar la historia; activa las trazas asíncronas del runtime y no te fíes de que el primer marco sea el origen.
- **Código transpilado o minificado:** sin *source maps* las líneas no coinciden con el TS original.
- **Go panic:** lista cada goroutine; busca la que dice `panic:` y su primer marco en tu paquete.

Método: (1) lee el tipo y el mensaje, (2) busca el primer marco de tu código, (3) mira qué valores llegaban ahí, (4) sube marcos hasta encontrar dónde se originó el valor malo.

**Lo que te preguntan.**
- *"Te pego este stack trace. ¿Dónde mirarías primero?"* → Tipo y mensaje, primer marco del código propio, causa raíz si hay cadena; luego formular una hipótesis concreta y comprobarla.

**Dónde estudiarlo.**
- [Understanding the Python Traceback (Real Python)](https://realpython.com/python-traceback/): cómo leer un traceback de Python línea a línea, con las excepciones más comunes (gratis).
- [Go: errores envueltos en Go 1.13](https://go.dev/blog/go1.13-errors): `%w`, `errors.Is` y `errors.As`, para leer cadenas de causas en Go (gratis).
- [Python: módulo traceback](https://docs.python.org/3/library/traceback.html): referencia de cómo se forman y encadenan las trazas en Python (gratis).
