# 01 · Niveles de uso y herramientas

Antes de hablar de técnica conviene tener un mapa: de qué forma se usa la IA para programar, qué cambia en tu trabajo en cada nivel y qué herramientas hay hoy (diciembre de 2026). Las herramientas cambian cada pocos meses; los niveles y las preguntas que te tienes que hacer, mucho menos.

---

### Los cuatro niveles de uso de la IA para programar `Junior`

**Qué es.** Una forma de clasificar cuánto control cedes al modelo:

1. **Autocompletado.** El modelo sugiere la línea o el bloque siguiente mientras escribes. Tú decides cada tecla.
2. **Chat.** Le pides una función, una explicación o un diagnóstico y copias lo que te sirve. El modelo no toca tu repositorio.
3. **Agente en el IDE o en la terminal.** El modelo lee archivos, ejecuta comandos, corre los tests y edita varios archivos en un bucle hasta terminar. Tú apruebas o vigilas.
4. **Agentes autónomos en paralelo o en la nube.** Lanzas varias tareas a la vez, cada una en su máquina o rama, y recibes *pull requests* (PR) para revisar. Ya no ves cada paso; ves el resultado.

**Por qué importa.** Cada salto multiplica lo que produce una persona y también lo que tiene que revisar. En el nivel 1 el cuello de botella es teclear; en el 4, leer y decidir. Saber en qué nivel estás en cada tarea te dice cuánta verificación necesitas: en un autocompletado de tres líneas lo ves todo; en un PR de 40 archivos escrito por un agente en la nube, solo ves lo que te molestes en mirar. La encuesta de Stack Overflow de 2026 indica que los agentes ya son el modo principal para la mayoría de quienes usan IA (66 % trabaja en agentes de código), frente al 31 % que usaba agentes en el trabajo en 2025.

**Cómo reconocerlo en el código.** Archivos de instrucciones para agentes (`CLAUDE.md`, `AGENTS.md`, `.cursor/rules`, `GEMINI.md`), configuración de MCP (`.mcp.json`), carpetas de *skills*, PR abiertos por bots (Copilot, Codex, Devin, Cursor) y commits con líneas `Co-Authored-By` de un agente.

**Lo que te preguntan.**
- *"¿Cómo usas la IA en tu día a día?"* Responde por niveles y por tipo de tarea: qué delegas entero, qué haces con ayuda y qué no delegas, y cómo verificas en cada caso. "La uso para todo" o "no la uso" son malas respuestas.
- *"¿Qué cambia cuando pasas de chat a agente?"* El agente actúa (ejecuta comandos, edita archivos), así que el riesgo pasa de "código malo que copio" a "acciones que no vi". Entran en juego permisos, sandbox y revisión del diff completo.

**Dónde estudiarlo.**
- [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026/) (gratis): datos de uso diario, agentes y herramientas más citadas.
- [Stack Overflow Developer Survey 2025, sección IA](https://survey.stackoverflow.co/2025/ai) (gratis): la foto del año anterior, útil para ver la evolución.

---

### Qué cambia en el rol del ingeniero `Mid`

**Qué es.** Cuando el agente escribe la mayor parte del código, tu valor se desplaza a cuatro tareas: **definir** el problema con precisión (qué, por qué, criterios de aceptación), **dar contexto** (qué no se ve en el código), **verificar** (tests, revisión, pruebas manuales) y **responder** por el resultado en producción.

**Por qué importa.** Simon Willison distingue entre *vibe coding* (aceptar código sin mirarlo, válido para prototipos desechables) y lo que él llama *vibe engineering* o ingeniería agéntica: usar agentes para ir más rápido sin dejar de ser responsable de lo que se entrega. Las prácticas que hacen que los agentes rindan son las mismas que siempre distinguieron a un buen equipo: tests automáticos, planificación, documentación, control de versiones limpio, CI y una cultura de revisión rápida y seria. Si tu equipo no las tiene, la IA amplifica el desorden (es también la conclusión central del informe DORA 2025, ver [06-evidencia-productividad.md](06-evidencia-productividad.md)).

**Lo que te preguntan.**
- *"Si la IA escribe el código, ¿para qué te necesitamos?"* Para decidir qué construir, partir el trabajo, detectar cuándo el resultado es incorrecto aunque los tests pasen y firmar el cambio. Da un ejemplo concreto en el que pillaste un error del agente.

**Dónde estudiarlo.**
- [Vibe engineering, Simon Willison](https://simonwillison.net/2025/Oct/7/vibe-engineering/) (gratis): la distinción con *vibe coding* y la lista de prácticas que hacen rendir a los agentes.
- [Here's how I use LLMs to help me write code, Simon Willison](https://simonwillison.net/2025/Mar/11/using-llms-for-code/) (gratis): expectativas realistas, gestión del contexto y por qué probar no se delega.

---

### Panorama de herramientas (diciembre de 2026) `Junior`

**Qué es.** Las herramientas se diferencian menos por "cuál es más lista" (casi todas permiten elegir modelo) y más por **dónde corren**, **cómo se integran** y **qué control te dan**:

| Herramienta | Dónde corre | Rasgos que la distinguen |
|---|---|---|
| **Claude Code** (Anthropic) | Terminal, IDE, escritorio, web/nube | Agente centrado en terminal; `CLAUDE.md`, *skills*, subagentes, *hooks*, permisos y sandbox configurables; se puede ejecutar desde scripts y CI. |
| **Cursor** | Editor (fork de VS Code) y nube | IDE con agente integrado; *Cloud Agents* (antes *Background Agents*) que corren en una VM propia y abren PR; se lanzan también desde Slack, Linear o GitHub. |
| **GitHub Copilot** | IDE, CLI y GitHub | Autocompletado, chat, modo agente en el IDE y *coding agent* que trabaja en un entorno de GitHub Actions y abre un PR por tarea. *Agent HQ* permite usar agentes de terceros (Claude, Codex) desde GitHub. |
| **OpenAI Codex** | CLI (código abierto), IDE, nube | Tareas en la nube en contenedores aislados; `codex apply` trae el diff de una tarea en la nube a tu copia local. |
| **Gemini CLI** (Google) | Terminal | Agente de terminal de código abierto con `GEMINI.md`, MCP, sandbox y extensiones. Google lo ha sustituido por *Antigravity CLI* en el plan gratuito (junio de 2026). |
| **Devin Desktop** (antes Windsurf, Cognition) | Editor y nube | Cognition compró Windsurf en 2025 y en junio de 2026 lo renombró Devin Desktop: IDE con un panel para gestionar agentes locales y en la nube. |

**Por qué importa.** Las preguntas que importan al elegir no salen en las comparativas de marketing: ¿dónde se ejecuta el código y con qué permisos?, ¿qué datos salen de tu máquina?, ¿lee el archivo de instrucciones que ya tienes (`AGENTS.md` es el formato más compartido)?, ¿admite MCP?, ¿puedes ejecutarlo sin interfaz en CI?, ¿cómo se audita lo que hizo? Cambiar de herramienta cuesta poco si tu contexto (instrucciones, tests, *skills*) está en formatos abiertos. No te cases con una.

**Cómo reconocerlo en el código.** `.claude/` y `CLAUDE.md` (Claude Code), `.cursor/` (Cursor), `.github/copilot-instructions.md` (Copilot), `AGENTS.md` (Codex y muchos otros), `GEMINI.md` (Gemini CLI).

**Lo que te preguntan.**
- *"¿Qué herramienta usas y por qué?"* Justifica con criterios (integración, control de permisos, ejecución en CI, coste, política de datos de la empresa), no con "es la mejor". Menciona qué echas de menos de otra.
- *"¿Cómo evaluarías una herramienta nueva para el equipo?"* Piloto con tareas reales del backlog, criterios de éxito definidos antes (PR aceptados sin reescribir, defectos en revisión, tiempo de revisión), revisión de seguridad y de datos.

**Dónde estudiarlo.**
- [Documentación de Claude Code](https://code.claude.com/docs/en/overview) (gratis): visión general del agente y enlaces a cada función.
- [Cursor: Cloud Agents](https://cursor.com/docs/cloud-agent) (gratis): cómo funcionan los agentes en la nube de Cursor.
- [GitHub: About Copilot coding agent](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent) (gratis): funcionamiento, límites y protecciones del agente de GitHub.
- [Pick your agent: Use Claude and Codex on Agent HQ](https://github.blog/2026-02-04-pick-your-agent-use-claude-and-codex-on-agent-hq/) (gratis): agentes de terceros dentro de GitHub.
- [OpenAI Codex](https://developers.openai.com/codex) (gratis): documentación de la CLI, el IDE y las tareas en la nube.
- [Gemini CLI](https://geminicli.com/docs/) (gratis): documentación oficial, incluido el aviso sobre Antigravity CLI.
- [Windsurf is now Devin Desktop](https://devin.ai/blog/windsurf-is-now-devin-desktop) (gratis): anuncio oficial del cambio de nombre.
