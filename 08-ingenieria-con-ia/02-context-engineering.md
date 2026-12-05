# 02 · Context engineering

Un agente solo sabe lo que hay en su ventana de contexto: tus instrucciones, los archivos que ha leído, la salida de los comandos y el historial de la conversación. *Context engineering* (ingeniería de contexto) es decidir qué entra ahí, cuándo y cuánto. Es la habilidad que más diferencia a quien saca trabajo útil de un agente de quien lo pelea.

---

### Por qué el contexto importa más que el prompt `Mid`

**Qué es.** *Prompt engineering* era buscar la frase perfecta. *Context engineering* es gestionar todo el conjunto de tokens que ve el modelo en cada paso: instrucciones de sistema, herramientas disponibles, ejemplos, archivos leídos, resultados de comandos e historial. Anthropic lo trata como un recurso finito: cuanto más llenas la ventana, peor recuerda el modelo cada parte (lo llaman *context rot*).

**Por qué importa.** La mayoría de los fallos de un agente no son de "inteligencia" sino de información: no sabía que había un script de migraciones, que ese módulo está deprecado o que en este equipo no se usa el ORM para informes. Un prompt brillante no arregla eso; darle el dato sí. Y al revés: meter todo "por si acaso" degrada el resultado y cuesta dinero. El objetivo es el conjunto **más pequeño** de información relevante.

**Lo que te preguntan.**
- *"El agente hace bien las tareas pequeñas pero se pierde en las largas. ¿Qué haces?"* Partir la tarea, dejar un plan o notas en un archivo fuera de la conversación, limpiar o compactar el contexto entre fases y delegar la exploración a subagentes para que no llene la ventana principal.

**Dónde estudiarlo.**
- [Effective context engineering for AI agents, Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (gratis): el texto de referencia sobre presupuesto de atención, recuperación "justo a tiempo" y notas persistentes.
- [Context engineering, Simon Willison](https://simonwillison.net/2025/Jun/27/context-engineering/) (gratis): por qué el término sustituye a *prompt engineering*.

---

### Archivos de instrucciones: CLAUDE.md, AGENTS.md y similares `Junior`

**Qué es.** Archivos Markdown en el repositorio que el agente carga al empezar cada sesión. Contienen lo que un compañero nuevo necesitaría saber y no puede deducir del código: comandos de build y test, convenciones, trampas conocidas, qué no tocar. `AGENTS.md` es el formato abierto que leen Codex, Cursor, Copilot, Gemini CLI, Devin y muchos más; desde diciembre de 2025 lo custodia la Agentic AI Foundation (Linux Foundation). Claude Code usa `CLAUDE.md`, que admite jerarquía (usuario, proyecto, subcarpeta).

**Por qué importa.** Es la palanca más barata: escribes una vez lo que el agente redescubriría (mal) en cada sesión. El error típico es convertirlo en un manual de 800 líneas: se carga siempre, ocupa contexto y diluye lo importante. La guía de Claude Code recomienda mantenerlo corto, limitar reglas a la parte del código donde aplican y mover procedimientos largos a *skills*. Además, lo que debe cumplirse **siempre** (no leer `.env`, pasar el linter) no va como sugerencia en Markdown, sino como regla que se hace cumplir: permisos, *hooks* o CI.

**Cómo reconocerlo en el código.** Un `AGENTS.md` o `CLAUDE.md` en la raíz y a veces en subcarpetas de un monorepo (el más cercano al archivo editado manda). Señal de alarma: un archivo enorme con frases genéricas ("escribe código limpio") y sin comandos concretos.

```markdown
# AGENTS.md
## Comandos
- Tests: `pnpm test --filter api` (no ejecutes la suite e2e, tarda 20 min)
- Lint: `pnpm lint --fix`
## Convenciones
- Fechas siempre en UTC con `date-fns-tz`; nunca `new Date()` en dominio.
## Trampas
- `legacy/billing/` está congelado: no lo modifiques, abre un issue.
```

**Lo que te preguntan.**
- *"¿Qué pondrías en el AGENTS.md de este repo?"* Comandos exactos, convenciones que no se ven a simple vista, zonas peligrosas y cómo saber que una tarea está terminada. Nada que el agente pueda leer del propio código.

**Dónde estudiarlo.**
- [agents.md](https://agents.md/) (gratis): el formato, qué incluir y qué herramientas lo soportan.
- [Claude Code: memoria y CLAUDE.md](https://code.claude.com/docs/en/memory) (gratis): jerarquía de archivos y cómo se cargan.
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) (gratis): secciones "Keep CLAUDE.md short" y "Enforce the rules that can't have exceptions".

---

### Skills `Mid`

**Qué es.** Una *skill* es una carpeta con un `SKILL.md` (nombre, descripción e instrucciones) y, opcionalmente, scripts y material de referencia. El agente solo ve la descripción hasta que la tarea la necesita; entonces carga el resto. Anthropic publicó el formato como estándar abierto (Agent Skills) en diciembre de 2025 y lo han adoptado otras herramientas.

**Por qué importa.** Resuelve el dilema del archivo de instrucciones gigante: el procedimiento de "cómo se publica una release" o "cómo se crea una migración" solo ocupa contexto cuando hace falta. También es una forma de compartir el conocimiento del equipo en un formato versionado y revisable como el código. Riesgo: una *skill* de terceros es código y texto que el agente obedecerá; trátala como una dependencia (revisa antes de instalar).

**Cómo reconocerlo en el código.** Carpetas `.claude/skills/<nombre>/SKILL.md` o equivalentes, con *frontmatter* YAML (`name`, `description`).

**Lo que te preguntan.**
- *"¿Cuándo pondrías algo en una skill en vez de en AGENTS.md?"* Cuando es un procedimiento largo que solo aplica a ciertas tareas. Lo que aplica a todas las tareas, en AGENTS.md y corto.

**Dónde estudiarlo.**
- [Agent Skills: especificación](https://agentskills.io/specification) (gratis): el formato abierto.
- [Claude Code: skills](https://code.claude.com/docs/en/skills) (gratis): cómo crearlas y cuándo se activan.

---

### MCP (Model Context Protocol) `Mid`

**Qué es.** Un protocolo abierto para conectar agentes con herramientas y datos externos (bases de datos, gestores de issues, navegadores, APIs internas) de forma estándar. Un **servidor MCP** expone herramientas, recursos y prompts; el **cliente** (Claude Code, Cursor, Copilot, Codex...) los ofrece al modelo. Anthropic lo creó en 2024 y lo donó a la Agentic AI Foundation en diciembre de 2025. La especificación vigente es la `2026-07-28`, que elimina el *handshake* de sesión obligatorio (cada petición lleva su versión y capacidades) para facilitar despliegues sin estado.

**Por qué importa.** Evita escribir una integración distinta para cada herramienta y cada agente. Pero cada servidor MCP que añades es contexto (sus descripciones de herramientas ocupan tokens), superficie de ataque (texto no confiable que entra en el modelo, ver [05-seguridad.md](05-seguridad.md)) y permisos (lo que el servidor puede hacer, lo puede hacer el agente). Conecta lo que necesitas, con credenciales de mínimo privilegio, y de proveedores en los que confíes.

**Cómo reconocerlo en el código.** Un `.mcp.json` en el repo, secciones `mcpServers` en la configuración de la herramienta, o paquetes de servidores MCP en las dependencias.

**Lo que te preguntan.**
- *"¿Qué riesgo tiene conectar un servidor MCP que lee issues de GitHub a un agente con acceso a tu repo privado?"* Un issue público puede contener instrucciones maliciosas (prompt injection) que el agente ejecute con tus permisos, por ejemplo copiando datos privados a un PR público.

**Dónde estudiarlo.**
- [modelcontextprotocol.io](https://modelcontextprotocol.io/docs/getting-started/intro) (gratis): introducción oficial y arquitectura.
- [Especificación vigente de MCP](https://modelcontextprotocol.io/specification/latest) (gratis): el documento normativo.
- [Anuncio de la versión 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/) (gratis): qué cambió en la mayor revisión del protocolo.
- [Claude Code: MCP](https://code.claude.com/docs/en/mcp) (gratis): cómo conectar servidores y con qué alcance.

---

### Subagentes y gestión de la ventana de contexto `Senior`

**Qué es.** Un subagente es otra instancia del modelo con su propio contexto limpio, a la que el agente principal delega una subtarea (buscar en el código, revisar un diff, investigar una librería) y de la que recibe solo un resumen. Junto con limpiar la conversación entre tareas, compactar (resumir el historial cuando se llena) y dejar notas en archivos, forma el kit para gestionar la ventana.

**Por qué importa.** Explorar un repositorio grande puede llenar la ventana de salida de `grep` y archivos irrelevantes; si lo hace un subagente, el principal conserva su contexto para implementar. Un revisor con contexto limpio, además, no está "anclado" en el razonamiento del autor. El coste: más tokens en total y pérdida de detalle en el resumen. No todo merece un subagente; una búsqueda de dos comandos la hace el principal.

**Lo que te preguntan.**
- *"¿Cuándo empiezas una sesión nueva en vez de seguir?"* Al cambiar de tarea, cuando el agente repite errores ya corregidos o cuando el historial está lleno de intentos fallidos que contaminan las siguientes respuestas.

**Dónde estudiarlo.**
- [Claude Code: subagentes](https://code.claude.com/docs/en/sub-agents) (gratis): cómo se definen y qué herramientas reciben.
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) (gratis): secciones sobre coste de los subagentes y cómo mantener bajo el contexto.
