# 05 · Seguridad con agentes y código generado

Un agente que lee archivos, navega, ejecuta comandos y usa tus credenciales es, a efectos de seguridad, un usuario con tus permisos que obedece a cualquier texto que lea. Este archivo cubre los riesgos de **usar** agentes para programar y los del **código** que generan. Los riesgos de los productos que construyes con LLM se tratan también aquí a través de OWASP.

---

### Prompt injection `Mid`

**Qué es.** Un ataque en el que texto controlado por un tercero llega al contexto del modelo y este lo trata como instrucciones. El nombre lo acuñó Simon Willison en 2022 por analogía con SQL injection: el modelo no distingue de forma fiable entre las instrucciones de quien lo usa y los datos que procesa. En agentes de código, la vía no es solo el chat: un issue o comentario de GitHub, un README de una dependencia, una página web consultada, un PDF, la salida de una herramienta MCP o incluso un comentario en el código pueden contener instrucciones.

**Por qué importa.** No hay hoy una defensa completa a nivel de modelo; OWASP lo mantiene como riesgo número 1 en su edición de 2026 y asume que el modelo será engañado alguna vez. Un caso documentado: en mayo de 2025, Invariant Labs mostró que un issue malicioso en un repositorio público podía llevar a un agente conectado al servidor MCP de GitHub a filtrar datos de repositorios privados del usuario en un PR público. No era un bug del servidor, sino la combinación de permisos amplios y texto no confiable.

**Lo que te preguntan.**
- *"¿Cómo protegerías un agente que procesa issues de usuarios externos?"* Asumir que la inyección ocurrirá y limitar el daño: token de mínimo privilegio (solo el repo necesario), sin acceso a secretos, salida restringida (sin red o lista blanca), acciones irreversibles con aprobación humana y registro de todo lo que hace.

**Dónde estudiarlo.**
- [Simon Willison: etiqueta prompt-injection](https://simonwillison.net/tags/prompt-injection/) (gratis): el seguimiento más completo de casos reales desde 2022.
- [GitHub MCP Exploited, Invariant Labs](https://invariantlabs.ai/blog/mcp-github-vulnerability) (gratis): el caso del issue malicioso, paso a paso.
- [OWASP LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html) (gratis): medidas concretas de mitigación.

---

### La "lethal trifecta" y la exfiltración de secretos `Senior`

**Qué es.** Un modelo mental de Simon Willison (junio de 2025): un agente es explotable para robar datos cuando combina tres cosas: **acceso a datos privados**, **exposición a contenido no confiable** y **capacidad de comunicarse hacia fuera** (red, crear issues o PR públicos, renderizar una imagen con una URL). Si un atacante consigue meter instrucciones, las otras dos patas le dan el canal para sacar la información.

**Por qué importa.** Te da una regla de diseño accionable: si no puedes evitar el contenido no confiable, corta una de las otras dos patas. En un agente de código, los datos privados típicos son variables de entorno, `.env`, claves SSH, tokens de la nube y el propio código propietario. Los canales de salida típicos son `curl`, un `git push`, un comentario en un issue o una dependencia que hace peticiones al instalarse. Con MCP el riesgo crece porque es fácil mezclar herramientas de fuentes distintas, cada una aportando una pata.

**Cómo reconocerlo en el código.** Configuraciones de agente con acceso de red sin restricciones y lectura del directorio personal; tokens con permisos de organización entera en `.mcp.json`; secretos en archivos que el agente puede leer sin reglas de denegación.

**Lo que te preguntan.**
- *"Tu agente lee páginas web y tiene acceso al repositorio privado. ¿Qué cambias?"* Quitar la pata de exfiltración: sandbox sin red salvo dominios aprobados, sin credenciales con permisos de escritura pública, y revisión humana antes de cualquier publicación.

**Dónde estudiarlo.**
- [The lethal trifecta for AI agents, Simon Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) (gratis): el texto original.
- [Agentic AI and Security, martinfowler.com](https://martinfowler.com/articles/agentic-ai-security.html) (gratis): desarrolla el modelo y propone mitigaciones para equipos.

---

### Permisos y sandboxes `Mid`

**Qué es.** Las dos capas que limitan lo que un agente puede hacer aunque lo engañen. **Permisos**: reglas de qué herramientas, comandos y rutas puede usar sin preguntar, cuáles requieren aprobación y cuáles están prohibidas (por ejemplo, denegar la lectura de `.env`). **Sandbox**: aislamiento a nivel de sistema operativo o contenedor, con dos fronteras: sistema de archivos (solo el directorio del proyecto) y red (solo dominios permitidos, a través de un proxy). Los agentes en la nube (Codex cloud, Copilot coding agent, Cursor Cloud Agents) corren en contenedores o VM aisladas.

**Por qué importa.** Aprobar cada comando a mano no escala y acaba en "aprobar todo sin leer". Un sandbox bien configurado permite dar autonomía dentro de límites claros. Anthropic explica que hacen falta las dos fronteras: sin aislamiento de red, un agente comprometido puede sacar tus claves; sin aislamiento de archivos, puede escapar del sandbox. En su uso interno, el sandbox redujo un 84 % las solicitudes de permiso. Los modos "salta todos los permisos" solo son razonables dentro de un contenedor desechable sin secretos.

**Lo que te preguntan.**
- *"¿Ejecutarías un agente con permisos totales en tu portátil?"* No en mi máquina con mis credenciales. Sí en un contenedor o VM efímera, sin secretos de producción y con red restringida.

**Dónde estudiarlo.**
- [Making Claude Code safer with sandboxing, Anthropic](https://www.anthropic.com/engineering/claude-code-sandboxing) (gratis): por qué hacen falta aislamiento de archivos y de red.
- [Claude Code: permisos](https://code.claude.com/docs/en/permissions) (gratis): reglas de permitir, preguntar y denegar.
- [Claude Code: seguridad](https://code.claude.com/docs/en/security) (gratis): modelo de seguridad y protecciones frente a prompt injection.

---

### Supply chain y slopsquatting `Mid`

**Qué es.** Los modelos a veces recomiendan paquetes que no existen. Un estudio presentado en USENIX Security 2025 generó 576.000 muestras de código en Python y JavaScript con 16 modelos: al menos el 5,2 % de los paquetes recomendados por modelos comerciales y el 21,7 % por modelos abiertos no existían, con más de 205.000 nombres inventados distintos, muchos de ellos repetidos de forma consistente. *Slopsquatting* es registrar esos nombres inventados con código malicioso, a la espera de que un agente o un desarrollador los instale.

**Por qué importa.** Un agente que ejecuta `npm install` o `pip install` por su cuenta instala lo que ha "recordado". Como los nombres inventados se repiten, el ataque es práctico. Además, las *skills*, servidores MCP y extensiones de agentes son una cadena de suministro nueva: OWASP la incluye en su Top 10 de aplicaciones agénticas (ASI04).

**Cómo reconocerlo en el código.** Dependencias nuevas en un PR de agente que no se pidieron, con pocas descargas, creadas hace días o con nombres "razonables" que nadie del equipo conoce.

**Lo que te preguntan.**
- *"¿Qué controles pondrías para las dependencias que añade un agente?"* Revisión explícita de cada dependencia nueva, *lockfiles* obligatorios, registro interno o lista de paquetes permitidos, escaneo de dependencias en CI y prohibir al agente instalar paquetes sin aprobación.

**Dónde estudiarlo.**
- [We Have a Package for You! (USENIX Security 2025)](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen) (gratis): el estudio sobre paquetes alucinados.
- [SLSA](https://slsa.dev/) (gratis): marco de niveles para asegurar la cadena de suministro de software.

---

### Código vulnerable generado `Mid`

**Qué es.** Los modelos reproducen patrones inseguros presentes en su entrenamiento: inyección SQL, XSS, criptografía débil, validación ausente, secretos en el código. El informe de Veracode de 2025 probó más de 100 modelos en 80 tareas y encontró que el código generado introducía una vulnerabilidad del OWASP Top 10 en el 45 % de los casos, con peores resultados en Java (más del 70 %) y fallos frecuentes frente a XSS. También observó que la seguridad no mejoraba al mismo ritmo que la capacidad de generar código que funciona.

**Por qué importa.** "Funciona y pasa los tests" no dice nada sobre seguridad, porque los tests rara vez prueban entradas maliciosas. Ojo con la fuente: Veracode vende herramientas de análisis y usó la suya para medir; el dato sirve como orden de magnitud, no como verdad universal. La conclusión práctica no depende del número exacto: SAST y escaneo de secretos en CI, revisión con foco en entradas no confiables y pedir al agente que razone explícitamente sobre seguridad en el plan.

**Lo que te preguntan.**
- *"¿El código de IA es más o menos seguro que el humano?"* La evidencia es mixta y depende de la tarea; lo seguro es que no es seguro por defecto y que el volumen sube. Por eso la verificación de seguridad tiene que ser automática y no depender de que alguien se acuerde.

**Dónde estudiarlo.**
- [Veracode 2025 GenAI Code Security Report](https://www.veracode.com/resources/2025-genai-code-security-report/) (gratis, puede pedir registro): metodología y resultados por lenguaje y tipo de vulnerabilidad.

---

### OWASP Top 10 for LLM Applications (2026) y Top 10 agéntico `Senior`

**Qué es.** La referencia de OWASP para riesgos de aplicaciones con LLM. La edición vigente es la de **2026** (publicada en el verano de 2026, sustituye a la de 2025) y es la primera basada también en incidentes reales:

| ID | Riesgo |
|---|---|
| LLM01:2026 | Prompt Injection |
| LLM02:2026 | Sensitive Information Disclosure |
| LLM03:2026 | Excessive Agency |
| LLM04:2026 | Supply Chain |
| LLM05:2026 | Data and Model Poisoning |
| LLM06:2026 | Unbounded Consumption |
| LLM07:2026 | Misinformation |
| LLM08:2026 | Hidden Context Exposure |
| LLM09:2026 | Vector and Embedding Weaknesses |
| LLM10:2026 | Improper Output Handling |

Cuando el modelo tiene herramientas, memoria y autonomía, OWASP remite a su **Top 10 for Agentic Applications** (diciembre de 2025, identificadores ASI), que incluye riesgos como el secuestro del objetivo del agente (ASI01), el mal uso de herramientas (ASI02), el abuso de identidad y privilegios (ASI03) y la cadena de suministro agéntica (ASI04).

**Por qué importa.** Es el vocabulario común en revisiones de seguridad y entrevistas. La subida de *Excessive Agency* al tercer puesto refleja el paso de chatbots a agentes que actúan. Si construyes un producto con LLM, recorre la lista en el diseño, no después.

**Lo que te preguntan.**
- *"¿Qué es Excessive Agency y cómo la mitigas?"* Dar al modelo más funciones, permisos o autonomía de los necesarios. Se mitiga con herramientas mínimas y específicas, permisos del usuario final (no de una cuenta de servicio con todo), y aprobación humana para acciones de alto impacto.
- *"¿Por qué Improper Output Handling es un riesgo?"* Porque la salida del modelo es entrada no confiable: si la insertas en HTML, SQL o una shell sin validar, reabres XSS, inyección SQL o ejecución remota.

**Dónde estudiarlo.**
- [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) (gratis): la lista vigente con descripción de cada riesgo.
- [Anuncio de la edición 2026](https://genai.owasp.org/announcement/owasp-genai-security-project-unveils-2026-top-10-for-llm-applications-new-agent-control-standard-and-sponsors-as-community-tops-30000-members/) (gratis): contexto de la publicación.
- [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) (gratis): los riesgos específicos de agentes.
- [OWASP Top 10 for LLM Applications 2025](https://genai.owasp.org/resource/owasp-top-10-for-llm-applications-2025/) (gratis): la edición anterior, útil para ver qué cambió.
