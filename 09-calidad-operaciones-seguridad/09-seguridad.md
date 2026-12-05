# 09 · Seguridad

Un agente escribe código que funciona; no garantiza que sea seguro. Repite patrones inseguros que vio en su entrenamiento o en tu repositorio, instala dependencias sin mirar quién las publica y rara vez piensa en el atacante. Tú eres quien firma el PR, así que la seguridad empieza en tu revisión.

---

### OWASP Top 10:2025 `Junior`

**Qué es.** La lista de OWASP con las diez categorías de riesgo más importantes en aplicaciones web, basada en datos de pruebas reales y en una encuesta a la comunidad. La edición vigente es la **2025**, publicada a finales de 2025, que sustituye a la de 2021:

| | Categoría | Idea clave |
|---|---|---|
| A01 | Broken Access Control | El usuario accede a datos o acciones que no le corresponden. Ahora incluye SSRF. |
| A02 | Security Misconfiguration | Configuraciones por defecto, errores verbosos, cabeceras ausentes, servicios expuestos. |
| A03 | Software Supply Chain Failures | **Nueva**: dependencias, builds y pipelines comprometidos (amplía la antigua "componentes vulnerables"). |
| A04 | Cryptographic Failures | Datos sensibles sin cifrar, algoritmos débiles, claves mal gestionadas. |
| A05 | Injection | Datos del usuario interpretados como código: SQL, comandos, XSS. |
| A06 | Insecure Design | Fallos de diseño que ninguna implementación perfecta arregla. |
| A07 | Authentication Failures | Credenciales débiles, sesiones mal gestionadas, sin MFA. |
| A08 | Software or Data Integrity Failures | Actualizaciones, datos o deserialización sin verificar integridad. |
| A09 | Security Logging & Alerting Failures | No registrar ni alertar de ataques, o hacerlo sin que nadie actúe. |
| A10 | Mishandling of Exceptional Conditions | **Nueva**: errores mal gestionados, sistemas que fallan "abiertos", estados inconsistentes. |

**Por qué importa.** Es el vocabulario común de la seguridad web: aparece en revisiones, auditorías, requisitos de clientes y entrevistas. La edición 2025 refleja dos tendencias que te afectan directamente: el ataque a la cadena de suministro (A03) y los fallos en el manejo de errores (A10), un terreno donde el código generado por IA suele flojear (`catch` vacíos, valores por defecto permisivos cuando algo falla).

**Cómo reconocerlo en el código.** A01: endpoints que buscan un recurso por ID sin comprobar el propietario. A05: cadenas SQL concatenadas, `eval`, `innerHTML` con datos del usuario. A10: `catch (e) { return true; }` en una comprobación de permisos (falla abierto), errores que devuelven *stack traces* al cliente.

**Lo que te preguntan.**
- *¿Qué es lo primero de la lista y por qué?* Broken Access Control: es lo más frecuente en las aplicaciones analizadas, y ningún framework lo resuelve solo porque depende de las reglas de negocio.
- *¿Qué cambió en 2025?* Entran Software Supply Chain Failures y Mishandling of Exceptional Conditions; SSRF se integra en Broken Access Control; Security Misconfiguration sube al segundo puesto.

**Dónde estudiarlo.**
- [OWASP Top 10:2025 — Introducción](https://top10.owasp.org/2025/0x00_2025-Introduction): la lista oficial con cada categoría, sus CWE, ejemplos y prevención (gratis).
- [A01 Broken Access Control](https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/), [A03 Software Supply Chain Failures](https://top10.owasp.org/2025/A03_2025-Software_Supply_Chain_Failures/), [A10 Mishandling of Exceptional Conditions](https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/): las tres categorías que más conviene leer enteras.
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/): guías prácticas y cortas para prevenir cada tipo de fallo. Es lo que más vas a consultar en el día a día.
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/): estándar de verificación con requisitos concretos, útil como checklist de revisión.

---

### OWASP API Security Top 10 `Mid`

**Qué es.** La lista equivalente para APIs. La edición vigente sigue siendo la de **2023**. Sus tres primeras categorías lo dicen casi todo: **API1 Broken Object Level Authorization** (BOLA: cambiar `/orders/123` por `/orders/124` y ver el pedido de otro), **API2 Broken Authentication** y **API3 Broken Object Property Level Authorization** (devolver o aceptar campos que el usuario no debería ver o modificar, como `isAdmin`). Le siguen el consumo de recursos sin límites, la autorización a nivel de función (BFLA), el acceso sin control a flujos de negocio sensibles, SSRF, la mala configuración, el inventario deficiente de APIs y el consumo inseguro de APIs de terceros.

**Por qué importa.** Las APIs son hoy la superficie principal de ataque, y los fallos típicos no son técnicos sino de autorización: el código funciona perfectamente y devuelve datos ajenos. Un agente que genera un CRUD completo suele autenticar (¿quién eres?) pero olvida autorizar cada objeto (¿esto es tuyo?), y suele serializar el modelo entero de base de datos en la respuesta.

**Cómo reconocerlo en el código.** `Order.findById(req.params.id)` sin filtrar por `user_id` o `tenant_id`; `res.json(user)` que devuelve el hash de la contraseña; `User.update(req.body)` que permite *mass assignment*; endpoints sin *rate limiting*; versiones antiguas de la API aún expuestas y sin mantener.

**Lo que te preguntan.**
- *¿Qué es BOLA y cómo lo evitas?* Acceder a un objeto ajeno cambiando su ID. Se evita comprobando la propiedad en cada acceso, idealmente de forma central (consultas siempre filtradas por el usuario o el tenant), y con tests que intentan acceder a recursos de otro usuario.

**Dónde estudiarlo.**
- [OWASP Top 10 API Security Risks – 2023](https://owasp.org/API-Security/editions/2023/en/0x11-t10/): la lista oficial con ejemplos de ataque (gratis).
- [OWASP API Security Project](https://owasp.org/www-project-api-security/): página del proyecto, para seguir si sale una edición nueva.
- [Authorization Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html): denegar por defecto, comprobar en cada petición, mínimo privilegio.

---

### Validación de entrada e inyección `Junior`

**Qué es.** La **inyección** ocurre cuando datos que controla el atacante acaban interpretados como código o comandos: SQL, comandos del sistema, consultas NoSQL, plantillas, HTML/JavaScript en el navegador (XSS). La defensa principal no es "limpiar" la entrada, sino **separar datos de código**: consultas parametrizadas, APIs que no pasan por un shell, escapado según el contexto de salida. La **validación de entrada** (tipos, longitudes, formatos, listas permitidas) es una segunda capa que reduce la superficie.

**Por qué importa.** Es uno de los fallos más antiguos y sigue apareciendo, también en código generado: basta un `f"SELECT ... WHERE name = '{name}'"` en un script "rápido". Valida en el borde del sistema con un esquema (Zod, Pydantic, JSON Schema) y con lista permitida, no con lista prohibida: siempre hay una codificación que no previste la lista prohibida.

**Cómo reconocerlo en el código.**

```python
# Vulnerable: el dato del usuario forma parte del SQL
cursor.execute(f"SELECT * FROM users WHERE email = '{email}'")

# Seguro: el driver envía el dato por separado
cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
```

Otras señales: `exec`/`child_process.exec` con interpolación, `dangerouslySetInnerHTML`, `v-html`, plantillas renderizadas desde cadenas del usuario, ORMs con `raw()` o `literal()` alimentados con parámetros de la petición.

**Lo que te preguntan.**
- *¿Validar la entrada basta contra la inyección SQL?* No. La defensa es la consulta parametrizada; la validación es defensa en profundidad.
- *¿Dónde se valida?* En el borde (donde entran los datos) y otra vez donde se usan, si el contexto lo exige; nunca solo en el frontend.

**Dónde estudiarlo.**
- [A05 Injection (OWASP Top 10:2025)](https://top10.owasp.org/2025/A05_2025-Injection/): la categoría oficial con ejemplos.
- [SQL Injection Prevention Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html): las defensas en orden de preferencia.
- [Input Validation Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html): validación sintáctica y semántica, listas permitidas.

---

### Autenticación y sesiones `Mid`

**Qué es.** La autenticación verifica quién es el usuario; la gestión de sesión mantiene esa identidad entre peticiones. Los fallos típicos: permitir contraseñas débiles o ya filtradas, no limitar intentos (fuerza bruta, *credential stuffing*), no ofrecer MFA o passkeys, tokens de sesión predecibles o que no caducan, no invalidar la sesión al cerrar sesión o al cambiar la contraseña, JWT mal validados (algoritmo `none`, sin comprobar firma ni expiración).

**Por qué importa.** Casi nunca deberías implementar autenticación desde cero: usa el proveedor de identidad o la librería madura de tu framework. Tu trabajo es revisar la integración: que se valide la firma, la audiencia y la expiración del token; que las cookies lleven `HttpOnly`, `Secure` y `SameSite`; que haya *rate limiting* en el login; que la recuperación de contraseña no sea la puerta trasera.

**Cómo reconocerlo en el código.** `jwt.decode()` sin verificar en lugar de `jwt.verify()`; contraseñas con MD5/SHA-1 en lugar de Argon2id, bcrypt o scrypt; tokens en `localStorage`; ningún límite de intentos en `/login`; mensajes de error que revelan si un email existe.

**Lo que te preguntan.**
- *¿Cómo guardas contraseñas?* Con un algoritmo lento y con sal diseñado para ello (Argon2id, bcrypt, scrypt), nunca con un hash rápido ni cifradas de forma reversible.
- *¿Sesión en servidor o JWT?* La sesión en servidor se revoca fácilmente; el JWT escala sin estado pero es difícil de revocar antes de que caduque. Con JWT: vida corta y *refresh tokens* revocables.

**Dónde estudiarlo.**
- [Authentication Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html): contraseñas, MFA, mensajes de error, protección contra fuerza bruta.

---

### Gestión de secretos `Mid`

**Qué es.** Los secretos (claves de API, contraseñas de base de datos, claves privadas, tokens) deben vivir fuera del código, en un gestor de secretos (HashiCorp Vault, AWS Secrets Manager, GCP Secret Manager, Azure Key Vault), inyectarse en tiempo de ejecución, rotarse y tener el menor alcance posible. Mejor aún: eliminar secretos de larga vida usando identidades de carga de trabajo y OIDC, que emiten credenciales temporales.

**Por qué importa.** Un secreto en git es un secreto filtrado: el historial lo conserva aunque borres el fichero, y los bots rastrean repositorios públicos en minutos. Los gusanos de npm de 2025-2026 buscaban precisamente tokens en las máquinas de desarrollo y en los runners de CI para propagarse. Si un secreto se filtra, la respuesta es **rotarlo**, no borrar el commit.

**Cómo reconocerlo en el código.** Señales de alarma: `.env` versionado, claves en `docker-compose.yml`, `ENV SECRET=...` en un `Dockerfile`, secretos impresos en logs de CI, el mismo token compartido por todo el equipo, tokens de publicación de npm o PyPI de larga duración. Lo sano: `.env` en `.gitignore` con un `.env.example` sin valores, escaneo de secretos con *push protection* activado, despliegues con OIDC.

**Lo que te preguntan.**
- *Alguien sube una clave de AWS a un repo público. ¿Qué haces?* Revocarla y rotarla ya, revisar en los logs de auditoría qué se hizo con ella, y después limpiar el historial y añadir escaneo de secretos con bloqueo en el push.

**Dónde estudiarlo.**
- [Secrets Management Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html): ciclo de vida completo de un secreto.
- [Secret scanning (GitHub Docs)](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning): detección y *push protection*.
- [What is Vault? (HashiCorp)](https://developer.hashicorp.com/vault/docs/what-is-vault): secretos dinámicos y de corta vida.
- [Secrets (Kubernetes)](https://kubernetes.io/docs/concepts/configuration/secret/): lee la advertencia sobre base64 y cifrado en reposo.

---

### Mínimo privilegio `Mid`

**Qué es.** Cada identidad (persona, servicio, pipeline, agente de IA) recibe solo los permisos imprescindibles para su tarea, sobre los recursos concretos y durante el tiempo necesario. Se aplica en todas las capas: roles IAM en la nube, usuarios de base de datos, el `GITHUB_TOKEN` del CI, el usuario del contenedor, los permisos de los agentes de código.

**Por qué importa.** Limita el radio de explosión: si comprometen un servicio que solo puede leer una tabla, el atacante solo lee esa tabla. Casi todos los incidentes graves combinan un fallo inicial pequeño con permisos excesivos que permitieron moverse lateralmente. Y ahora hay una identidad nueva que gestionar: el agente de IA con acceso a tu terminal, tu repositorio o tu nube debe tener permisos acotados y aprobación humana para lo irreversible.

**Cómo reconocerlo en el código.** Políticas con `"Action": "*"`; la aplicación conectada a la base de datos como superusuario; `permissions: write-all` en GitHub Actions; contenedores sin `USER` o con `privileged: true`; cuentas de servicio compartidas por varios servicios.

**Lo que te preguntan.**
- *¿Cómo aplicarías mínimo privilegio a un pipeline de despliegue?* OIDC con un rol específico para ese repositorio y esa rama, con permisos solo sobre los recursos que despliega, y `permissions` mínimos en el workflow.

**Dónde estudiarlo.**
- [Security best practices in IAM (AWS)](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html): mínimo privilegio y credenciales temporales en la práctica.
- [Secure use reference (GitHub Actions)](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions): permisos del token del CI.

---

### Supply chain: dependencias, SBOM y SLSA `Senior`

**Qué es.** Tu aplicación es sobre todo código de otros: dependencias directas, transitivas, imágenes base, actions de CI, herramientas de build. La seguridad de la cadena de suministro protege todo ese camino:
- **Actualización y escaneo de dependencias**: Dependabot o Renovate abren PRs de actualización; las herramientas de SCA (*software composition analysis*) cruzan tus dependencias con bases de vulnerabilidades conocidas (OSV, GitHub Advisory).
- **SBOM** (*Software Bill of Materials*): inventario legible por máquina de todo lo que incluye un artefacto, en formato CycloneDX o SPDX. Cuando sale una vulnerabilidad nueva, te dice en minutos si te afecta.
- **SLSA** (*Supply-chain Levels for Software Artifacts*): marco por niveles para garantizar que un artefacto se construyó desde el código esperado, en un build confiable, con procedencia verificable. La versión vigente, 1.2 (noviembre de 2025), añade un *Source Track* a los requisitos de build.
- **Procedencia y firma**: Sigstore, attestations de GitHub y la procedencia de npm vinculan cada paquete con el commit y el pipeline que lo produjeron.

**Por qué importa.** 2025 y 2026 han sido los peores años de la historia de npm. En septiembre de 2025 se comprometieron paquetes muy populares (chalk, debug y otros) y apareció **Shai-Hulud**, el primer gusano que se autopropagaba: robaba tokens de npm y GitHub en la máquina infectada y publicaba versiones troyanizadas de otros paquetes del mismo mantenedor (CISA emitió una alerta). Volvió en noviembre de 2025 con una segunda oleada. En 2026 siguieron, entre otros, el compromiso de **axios** (marzo), la oleada que entró por el pipeline de CI de **TanStack** (mayo) y la de paquetes `@redhat-cloud-services` (junio). La respuesta del ecosistema: *trusted publishing* con OIDC en npm, retirada progresiva de tokens de larga vida y **npm 12 (verano de 2026), que por defecto ya no ejecuta los scripts de instalación de las dependencias ni resuelve dependencias desde git o URLs remotas** salvo que el proyecto los apruebe (`npm approve-scripts`). Un agente que ejecuta `npm install paquete-recien-publicado` sin mirar es exactamente el vector que explotan estos ataques.

**Cómo reconocerlo en el código.** Lo sano: lockfile versionado e instalación con `npm ci`; `ignore-scripts` o la lista permitida de scripts de npm 12; un periodo de espera (*cooldown*) antes de adoptar versiones recién publicadas; Dependabot o Renovate configurados con agrupación y auto-merge solo para parches con tests verdes; generación de SBOM en el pipeline; actions fijadas por SHA; paquetes internos con *scope* resuelto solo contra el registro privado (contra la *dependency confusion*). Señales de alarma: rangos `*` o `latest`, dependencias añadidas en un PR sin justificación, paquetes con nombres casi idénticos a otros populares (*typosquatting*), dependencias que un agente "se inventó" y que alguien registró después (*slopsquatting*).

**Lo que te preguntan.**
- *¿Cómo te proteges de un paquete npm comprometido?* Lockfile e instalación exacta, scripts de instalación desactivados, periodo de espera para versiones nuevas, registro proxy, permisos mínimos en CI, secretos de corta vida para que un robo dure poco, SBOM para saber en minutos si estás afectado y un plan de rotación de credenciales.
- *¿Qué es un SBOM y para qué sirve?* El inventario de componentes de un artefacto. Sirve para responder "¿usamos la versión vulnerable?" sin revisar repositorio por repositorio, y lo exigen cada vez más clientes y reguladores.

**Dónde estudiarlo.**
- [A03 Software Supply Chain Failures (OWASP Top 10:2025)](https://top10.owasp.org/2025/A03_2025-Software_Supply_Chain_Failures/): la categoría nueva, con escenarios y prevención.
- [The npm Threat Landscape (Unit 42, Palo Alto Networks)](https://unit42.paloaltonetworks.com/monitoring-npm-supply-chain-attacks/): cronología actualizada de los ataques a npm de 2025-2026 y mitigaciones concretas.
- [Widespread Supply Chain Compromise Impacting npm Ecosystem (CISA)](https://www.cisa.gov/news-events/alerts/2025/09/23/widespread-supply-chain-compromise-impacting-npm-ecosystem): la alerta oficial sobre Shai-Hulud.
- [Upcoming breaking changes for npm v12 (GitHub Changelog)](https://github.blog/changelog/2026-06-09-upcoming-breaking-changes-for-npm-v12/): el cambio de scripts de instalación por defecto y cómo adaptarse.
- [Trusted publishing for npm packages](https://docs.npmjs.com/trusted-publishers) y [Generating provenance statements](https://docs.npmjs.com/generating-provenance-statements): publicar desde CI sin tokens de larga vida y con procedencia verificable.
- [SLSA specification v1.2](https://slsa.dev/spec/v1.2/) y [Announcing SLSA v1.2](https://slsa.dev/blog/2025/11/announce-slsa-v1.2): niveles, amenazas y novedades.
- [Software Bill of Materials (CISA)](https://www.cisa.gov/sbom), [CycloneDX](https://cyclonedx.org/), [SPDX](https://spdx.dev/): qué es un SBOM y los dos formatos estándar.
- [Dependabot (GitHub Docs)](https://docs.github.com/en/code-security/dependabot) y [Renovate](https://docs.renovatebot.com/): actualización automática de dependencias.
- [OSV](https://osv.dev/) y [OSV-Scanner](https://github.com/google/osv-scanner): base de datos abierta de vulnerabilidades y su escáner.
- [OpenSSF Scorecard](https://securityscorecards.dev/): puntúa las prácticas de seguridad de un proyecto open source antes de adoptarlo.
- [Software Supply Chain Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Software_Supply_Chain_Security_Cheat_Sheet.html) y [NPM Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/NPM_Security_Cheat_Sheet.html) (OWASP): controles prácticos.

---

### SAST, DAST, SCA y escaneo de secretos `Mid`

**Qué es.**
- **SAST** (*Static Application Security Testing*): analiza el código fuente sin ejecutarlo, buscando patrones vulnerables (Semgrep, CodeQL, SonarQube).
- **DAST** (*Dynamic Application Security Testing*): ataca la aplicación en ejecución desde fuera, como haría un atacante (ZAP, Burp Suite).
- **SCA**: analiza dependencias de terceros en busca de vulnerabilidades conocidas y licencias (Dependabot, OSV-Scanner, Snyk, Trivy para imágenes).
- **Escaneo de secretos**: detecta credenciales en el código y en el historial (GitHub secret scanning, Gitleaks, TruffleHog).

**Por qué importa.** Son la red automática que revisa cada PR, incluidos los generados por IA, sin cansarse. Ninguna basta sola: el SAST no entiende tu lógica de autorización y produce falsos positivos; el DAST solo ve lo que puede alcanzar; el SCA solo conoce vulnerabilidades ya publicadas. El trade-off es ruido contra cobertura: una herramienta con cientos de falsos positivos acaba ignorada, así que se ajustan las reglas y se bloquea el merge solo con hallazgos de alta confianza.

**Cómo reconocerlo en el código.** Workflows con `github/codeql-action`, `semgrep ci`, `zaproxy/action-*`, `trivy image`, `gitleaks`; ficheros `.semgrep.yml` con reglas propias del equipo; *push protection* de secretos activada.

**Lo que te preguntan.**
- *¿SAST o DAST?* Los dos: SAST pronto y barato en cada PR; DAST contra un entorno desplegado para encontrar lo que solo aparece en ejecución (configuración, cabeceras, autenticación).

**Dónde estudiarlo.**
- [CodeQL documentation](https://codeql.github.com/docs/) y [Semgrep Docs](https://semgrep.dev/docs/): los dos SAST más usados en proyectos open source.
- [ZAP](https://www.zaproxy.org/): el DAST open source de referencia, con documentación y vídeos.
- [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/): SCA open source de OWASP.

---

### Threat modeling y STRIDE `Senior`

**Qué es.** El *threat modeling* (modelado de amenazas) es analizar un diseño antes de construirlo para encontrar qué puede salir mal. Responde cuatro preguntas: ¿en qué estamos trabajando?, ¿qué puede ir mal?, ¿qué vamos a hacer al respecto?, ¿lo hicimos bien? **STRIDE** (Microsoft) es una lista para no olvidar categorías de amenaza: **S**poofing (suplantar identidad), **T**ampering (alterar datos), **R**epudiation (negar haber hecho algo), **I**nformation disclosure (filtrar datos), **D**enial of service (denegación de servicio), **E**levation of privilege (escalar privilegios). Cada una se opone a una propiedad: autenticación, integridad, no repudio, confidencialidad, disponibilidad y autorización.

**Por qué importa.** Los fallos de diseño (A06 Insecure Design) no se arreglan con un parche: hay que verlos en la pizarra. Un modelado de amenazas de una hora sobre un diagrama de flujo de datos, marcando las fronteras de confianza (dónde entra un dato no confiable), encuentra problemas que ningún escáner verá. Con IA cambia el contexto: los sistemas con LLM añaden amenazas nuevas (inyección de prompt, agentes con demasiados permisos, filtración de datos por el modelo) que también se modelan.

**Cómo reconocerlo en el código.** Documentos de diseño con un apartado de seguridad y un diagrama de flujo de datos; ficheros de Threat Dragon o del Microsoft Threat Modeling Tool en el repositorio; ADRs que mencionan amenazas y mitigaciones. Su ausencia en un sistema que maneja pagos o datos personales es una señal.

**Lo que te preguntan.**
- *Haz un threat model rápido de una subida de ficheros.* Spoofing: ¿quién sube? Tampering: ¿se valida tipo y contenido, no solo la extensión? Information disclosure: ¿las URLs son adivinables o públicas? DoS: ¿hay límite de tamaño y de ritmo? Elevation: ¿se puede subir un ejecutable o una ruta como `../../`?

**Dónde estudiarlo.**
- [Threat Modeling Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html): el proceso explicado paso a paso.
- [Threats — Microsoft Threat Modeling Tool](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats): STRIDE explicado por Microsoft, con ejemplos por categoría.
- [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/): valores y principios del modelado de amenazas, en una página.
- [Threat Modeling, 2nd ed. (Adam Shostack)](https://shostack.org/books/threat-modeling-book): el libro de referencia, actualizado para sistemas con IA (de pago).
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/): las amenazas específicas de aplicaciones con modelos de lenguaje.
