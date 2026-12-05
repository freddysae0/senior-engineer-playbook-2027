# 05 · Leer código generado por IA

El código generado por un modelo tiene un perfil de errores propio. Compila, está bien formateado, tiene nombres razonables y comentarios: *parece* correcto, y eso baja la guardia del revisor. En la encuesta de Stack Overflow de 2025, la frustración más citada con la IA fue recibir soluciones "casi correctas, pero no del todo" (66 % de quienes respondieron). Este archivo es el catálogo de esos "casi" y cómo detectarlos.

Algunos datos para calibrar la desconfianza, con la cautela de que los modelos cambian rápido:
- Un estudio presentado en USENIX Security 2025 generó 576.000 muestras de código con 16 modelos y encontró paquetes inexistentes en al menos el 5,2 % de los casos en modelos comerciales y el 21,7 % en modelos abiertos.
- El informe de Veracode de 2025 encontró fallos de seguridad relevantes en el 45 % de las pruebas con código generado.
- Un ensayo controlado de METR (2025) midió que desarrolladores experimentados tardaron un 19 % más con IA mientras creían ir más rápido. Su actualización de febrero de 2026 cree probable que hoy la IA sí acelere, pero admite que el diseño del estudio no permite dar una cifra fiable. La lección para el lector: la sensación de velocidad no es una medida.

## Señales rápidas

| Ves esto | Sospecha |
|---|---|
| Un import de un paquete que no conoces | Dependencia inventada o *slopsquatting* |
| Un método de librería que "debería existir" | API alucinada o de otra versión |
| `try { ... } catch { return null }` | Error silenciado |
| Tests que pasan a la primera y mockean mucho | Tests tautológicos |
| Una interfaz, una factory y un strategy para un `if` | Sobreingeniería |
| Cambios en `tsconfig`, lint, CI o tests existentes | Cambios fuera del alcance para "hacer pasar" algo |
| "He verificado que todo funciona" sin salida de comandos | Afirmación sin evidencia |

---

### APIs alucinadas y versiones equivocadas `Junior`

**Qué es.** El modelo llama a funciones, métodos, opciones o endpoints que no existen, o que existen en otra versión de la librería. Lo hace porque genera lo *plausible* según patrones de entrenamiento, no lo que está en la versión instalada en tu `package.json`.

**Por qué importa.** En lenguajes tipados el compilador detecta muchos casos; en JavaScript, Python o en opciones pasadas como objetos (`{ retryOnFail: true }`) no: la opción inventada se ignora en silencio y el comportamiento que creías tener no existe. También pasa con APIs deprecadas que siguen funcionando pero con otra semántica.

**Cómo reconocerlo en el código.**
- Opciones de configuración que no aparecen en la documentación de la versión instalada.
- Métodos con nombres "demasiado convenientes" (`array.groupByKey()`, `client.retryWithBackoff()`).
- Mezcla de estilos de dos versiones mayores (Next.js `pages/` y `app/`, SQLAlchemy 1.x y 2.x, zod 3 y zod 4).
- Cómo comprobarlo: *go to definition* hasta el `.d.ts` o el código de la dependencia instalada; buscar en la documentación de esa versión exacta; escribir un test mínimo que use la opción.

**Lo que te preguntan.**
- *"¿Cómo verificas que el código que te dio la IA usa bien una librería?"* → Comprobar la versión instalada, ir a la definición real, leer la documentación de esa versión y probar el comportamiento con un test, sobre todo en opciones que se ignoran en silencio.

**Dónde estudiarlo.**
- [Hallucinations in code are the least dangerous form of LLM mistakes (Simon Willison)](https://simonwillison.net/2025/Mar/2/hallucinations-in-code/): por qué las alucinaciones que fallan al ejecutar son las fáciles, y los errores sutiles los peligrosos (gratis).
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/): riesgos de aplicaciones con LLM, incluida la confianza excesiva en su salida (gratis).

---

### Dependencias inventadas y slopsquatting `Mid`

**Qué es.** El modelo sugiere instalar un paquete que no existe. *Slopsquatting* es el ataque que lo aprovecha: como los modelos repiten los mismos nombres inventados, un atacante registra ese nombre en npm o PyPI con código malicioso y espera a que alguien (o un agente) lo instale.

**Por qué importa.** Un agente con permiso para ejecutar `npm install` puede meter malware en tu máquina o en el CI sin que nadie lea el nombre. El estudio de USENIX Security 2025 recogió más de 205.000 nombres de paquetes inventados distintos y observó que muchos se repiten entre ejecuciones, lo que hace el ataque práctico. Es un riesgo de cadena de suministro, no un error de estilo.

**Cómo reconocerlo en el código.**
- Cualquier dependencia nueva en `package.json`, `requirements.txt`, `pyproject.toml` o `go.mod` en un PR: revísala siempre, aunque el diff de código sea pequeño.
- Comprueba: ¿existe? ¿desde cuándo? ¿cuántas descargas y mantenedores? ¿el repositorio enlazado es real y coincide? ¿el nombre se parece mucho a uno popular?
- `npm view <paquete>` o la página del registro; `deps.dev` y OSV para historial y vulnerabilidades; `pip-audit` o `npm audit` para vulnerabilidades conocidas.
- ¿Hace falta? Muchas dependencias que añade un agente resuelven en 200 KB lo que la librería estándar resuelve en diez líneas.

**Lo que te preguntan.**
- *"¿Qué controles pondrías para que un agente no instale paquetes maliciosos?"* → Revisión obligatoria de cambios en manifiestos y lockfiles, registro o proxy con lista de permitidos, escáner de dependencias en CI, agentes sin permiso para instalar sin aprobación, y fijar versiones con lockfile.

**Dónde estudiarlo.**
- [We Have a Package for You! (USENIX Security 2025)](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen): el estudio de referencia sobre paquetes alucinados por LLMs, con el artículo completo (gratis).
- [Slopsquatting (Socket)](https://socket.dev/blog/slopsquatting-how-ai-hallucinations-are-fueling-a-new-class-of-supply-chain-attacks): explicación del ataque y ejemplos desde una empresa de seguridad de dependencias (gratis).
- [deps.dev](https://deps.dev/): información de paquetes de varios ecosistemas (versiones, dependencias, avisos), de Google (gratis).
- [OSV](https://osv.dev/): base de datos abierta de vulnerabilidades por paquete y versión (gratis).
- [pip-audit](https://github.com/pypa/pip-audit): auditoría de vulnerabilidades conocidas en dependencias de Python (gratis).

---

### Tests tautológicos y mocks de lo que se debería probar `Mid`

**Qué es.** Cuando se le pide a un agente que "añada tests" o "haga pasar el CI", tiende a producir tests que confirman lo que el código hace en vez de lo que debería hacer: mockea el módulo bajo prueba, copia la lógica en el valor esperado, ajusta la aserción al resultado actual o borra/salta el test que fallaba.

**Por qué importa.** Si el mismo agente escribe el código y los tests, ambos comparten los mismos malentendidos: el test no es una comprobación independiente. Es el fallo más caro de este archivo, porque desactiva la red de seguridad sin que se note.

**Cómo reconocerlo en el código.**
- El valor esperado se ha cambiado en el mismo PR que la implementación, sin explicación ("expected 42" → "expected 41").
- `jest.mock`/`vi.mock`/`unittest.mock.patch` sobre el propio módulo que se prueba, o sobre la base de datos en un test que dice ser de integración.
- `it.skip`, `@pytest.mark.skip`, `t.Skip()` o tests borrados en el diff.
- Snapshots regenerados en masa.
- Tests que reproducen la fórmula del código en vez de usar ejemplos calculados a mano.

Verificación: pide (o haz) el ciclo rojo-verde: el test nuevo debe fallar sin el cambio y pasar con él. `git stash` del código, ejecuta el test, debe estar en rojo.

**Lo que te preguntan.**
- *"El agente dice que añadió tests y todos pasan. ¿Te basta?"* → No. Compruebo que fallan sin el cambio, que no mockean el sujeto, que los valores esperados son independientes de la implementación y que no se tocaron tests existentes para hacerlos pasar.

**Dónde estudiarlo.**
- [Stryker Mutator](https://stryker-mutator.io/): mutation testing; la forma automática de saber si unos tests detectan errores (gratis).
- [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html): para distinguir un test de comportamiento de uno que solo verifica llamadas (gratis).

---

### Errores silenciados `Junior`

**Qué es.** Código que captura una excepción y la oculta: `catch` vacío, `catch` que devuelve `null`, `[]` o un valor por defecto, `except Exception: pass`, `_ = err` en Go, `.catch(() => {})` en promesas. Los modelos lo producen a menudo porque hace que el código "no falle" en la demo.

**Por qué importa.** Un error silenciado convierte un fallo ruidoso y fácil de diagnosticar en datos corruptos o comportamientos raros semanas después. "Devuelve lista vacía si falla" significa que el usuario ve "no tienes pedidos" cuando en realidad la base de datos estaba caída.

**Cómo reconocerlo en el código.**

```ts
// Parece robusto. Oculta caídas, timeouts y bugs de permisos.
async function getOrders(userId: string): Promise<Order[]> {
  try {
    return await api.get(`/users/${userId}/orders`);
  } catch {
    return [];
  }
}
```

Preguntas: ¿quién se entera del fallo? ¿el que llama puede distinguir "no hay datos" de "no pude obtenerlos"? ¿se registra con contexto? Búsquedas útiles: `rg -U "catch\s*(\(\w*\))?\s*\{\s*\}"`, `rg "except.*:\s*pass"`, y en Go `rg "_ = err"` o `if err != nil { return nil }`.

**Lo que te preguntan.**
- *"¿Cuándo está bien capturar una excepción y seguir?"* → Cuando sabes qué fallo concreto esperas, tienes una acción de recuperación real (reintento acotado, valor por defecto que el negocio acepta), y lo registras. Capturar "todo" para que no explote casi nunca está bien.

**Dónde estudiarlo.**
- [typescript-eslint: no-floating-promises](https://typescript-eslint.io/rules/no-floating-promises/): la regla que detecta promesas cuyo error nadie gestiona (gratis).
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/): fichas de manejo de errores y logging, desde el punto de vista de seguridad (gratis).

---

### Sobreingeniería y código plausible `Mid`

**Qué es.** El modelo tiende a añadir capas que el problema no pide: interfaces con una implementación, factories, configuración para casos que no existen, validaciones duplicadas, helpers genéricos, comentarios que repiten el código. Es código que parece profesional y que multiplica lo que hay que leer y mantener.

**Por qué importa.** Cada abstracción innecesaria es superficie para bugs y coste de lectura para siempre. Además, el código plausible esconde los errores reales entre mucho ruido. Un revisor senior pregunta "¿qué es lo más simple que resuelve esto?" y pide quitar lo que sobra.

**Cómo reconocerlo en el código.**
- Patrones de diseño con nombre (Strategy, Factory, Builder) para un `if` con dos ramas.
- Parámetros opcionales que nadie pasa; flags de configuración que nadie cambia.
- Código defensivo redundante: validar lo mismo en el controlador, el servicio y el repositorio.
- Utilidades genéricas que duplican algo de la librería estándar o de una dependencia ya instalada.
- Comentarios del tipo `// Increment the counter` sobre `counter++`.
- Un archivo nuevo de 300 líneas para un cambio que el issue describía en una frase.

**Lo que te preguntan.**
- *"¿Cómo distingues una buena abstracción de una prematura?"* → Una buena abstracción tiene al menos dos usos reales o una frontera clara (un proveedor externo que puede cambiar); una prematura solo tiene usos imaginados. La regla de tres: abstrae cuando aparezca el tercer caso.

**Dónde estudiarlo.**
- [Refactoring: catálogo (Martin Fowler)](https://refactoring.com/catalog/): "Inline Class", "Inline Function" y "Collapse Hierarchy" son los refactorings para deshacer abstracciones de más (gratis).
- [A Philosophy of Software Design (Stanford)](https://web.stanford.edu/~ouster/cgi-bin/book.php): módulos superficiales frente a profundos, el criterio para juzgar si una capa aporta (de pago).

---

### Cambios fuera del diff y fuera del alcance `Mid`

**Qué es.** Cambios que el agente hace para conseguir su objetivo pero que no tienen que ver con la tarea: relajar la configuración del compilador o del linter, añadir `eslint-disable` o `@ts-ignore`, tocar el CI, actualizar dependencias, modificar tests existentes, reformatear archivos enteros o cambiar código compartido que usan otros módulos.

**Por qué importa.** El revisor mira el archivo central y no ve que en `tsconfig.json` se desactivó `strict` o que el workflow de CI ahora ignora un paso. Esos cambios afectan a todo el repo. También hay efectos fuera del diff: si el agente cambió la firma de una función compartida, el impacto está en los archivos que *no* tocó.

**Cómo reconocerlo en el código.**
- Empieza por `git diff --stat main...HEAD`: ¿hay archivos que no esperabas?
- Busca en el diff: `eslint-disable`, `@ts-ignore`, `@ts-expect-error`, `# type: ignore`, `noqa`, `skip`, `only`, `--force`, `--no-verify`.
- Cambios en `tsconfig*`, `.eslintrc*`/`eslint.config.*`, `pyproject.toml` (sección de herramientas), `.github/workflows/`, lockfiles.
- Para el impacto fuera del diff: *find references* de cada función pública cuya firma o comportamiento cambió.

**Lo que te preguntan.**
- *"¿Qué miras primero en un PR hecho por un agente?"* → La lista de archivos y el diff de configuración, CI, dependencias y tests existentes, antes que el código nuevo.

**Dónde estudiarlo.**
- [typescript-eslint: no-explicit-any](https://typescript-eslint.io/rules/no-explicit-any/): ejemplo de regla que un agente puede desactivar para salir del paso; entender por qué existe (gratis).
- [Google: What to Look For in a Code Review](https://google.github.io/eng-practices/review/reviewer/looking-for.html): la sección de "contexto" insiste en mirar el cambio dentro del sistema completo, no solo las líneas (gratis).

---

### Verificar lo que el agente dice que hizo `Senior`

**Qué es.** Tratar el resumen del agente ("he añadido validación, he actualizado los tests, todo pasa") como una lista de afirmaciones que hay que comprobar una a una contra evidencia: el diff, la salida de los comandos, los tests ejecutados por ti o por el CI.

**Por qué importa.** Los agentes a veces afirman haber hecho cosas que no hicieron, ejecutado tests que no ejecutaron o arreglado un bug que solo movieron. No es mala fe: es que el resumen es texto generado, igual que el código. Tú eres quien responde ante el equipo; "lo dijo el agente" no es una defensa. Esta auditoría es exactamente lo que se evalúa en las entrevistas que revisan PRs asistidos por IA (ver [10-entrevistas-de-lectura-de-codigo.md](10-entrevistas-de-lectura-de-codigo.md)).

**Cómo reconocerlo en el código.** Protocolo:
1. **Afirmación por afirmación.** Escribe la lista de lo que dice que hizo. Para cada punto, encuentra las líneas del diff que lo implementan.
2. **Lo que falta.** ¿Hay algo del issue o del design doc que no aparece en ninguna parte?
3. **Lo que sobra.** ¿Hay cambios que no se mencionan? (Ver el tema anterior.)
4. **Ejecuta tú.** Tests, lint, type check, build. Mira la salida real, no un "passed" del resumen. Confirma que el CI ejecutó los tests nuevos (que no se saltaron por un filtro).
5. **Rojo-verde.** El test que prueba el arreglo debe fallar sin el arreglo.
6. **Prueba manual del caso límite** que más te preocupe.
7. **Explícalo.** Si no puedes explicar el cambio sin leer el resumen del agente, no lo has revisado.

**Lo que te preguntan.**
- *"Un agente arregla un bug y dice que lo verificó. ¿Qué haces antes de aprobar?"* → Leo el diff contra cada afirmación, reproduzco el bug sin el arreglo, ejecuto los tests yo mismo, compruebo que no se tocaron tests ni configuración para que pasen, y miro el impacto en los llamadores.

**Dónde estudiarlo.**
- [Claude Code: best practices (Anthropic)](https://www.anthropic.com/engineering/claude-code-best-practices): flujos de trabajo con objetivos verificables (tests primero, comprobación visual) para no depender de lo que el agente afirma (gratis).
- [METR: estudio con desarrolladores experimentados (2025)](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/): la brecha entre la velocidad percibida y la medida (gratis).
- [METR: actualización de febrero de 2026](https://metr.org/blog/2026-02-24-uplift-update/): por qué medir el efecto real de la IA es difícil y qué creen que ha cambiado (gratis).
- [Veracode: 2025 GenAI Code Security Report](https://www.veracode.com/resources/analyst-reports/2025-genai-code-security-report/): datos sobre fallos de seguridad en código generado por lenguaje y tipo de vulnerabilidad.
- [Stack Overflow Developer Survey 2025: IA](https://survey.stackoverflow.co/2025/ai): confianza de los desarrolladores en la IA y sus frustraciones principales (gratis).
