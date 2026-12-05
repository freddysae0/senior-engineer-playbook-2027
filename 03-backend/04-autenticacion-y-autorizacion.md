# 04 · Autenticación y autorización

Es la parte del backend donde un fallo pequeño se convierte en una brecha. La IA escribe un login funcional en un minuto, pero puede guardar mal la contraseña, aceptar un JWT sin verificar o comprobar el login sin comprobar la propiedad del recurso. Tu trabajo es reconocer esas grietas al leer.

---

### Autenticación frente a autorización `Junior`

**Qué es.** **Autenticación** (*authn*): saber quién eres (contraseña, passkey, token). **Autorización** (*authz*): decidir si quien eres puede hacer esto sobre este recurso. La primera da un 401 si falla; la segunda, un 403 (o 404).

**Por qué importa.** El fallo más común en APIs no es el login, es la autorización a nivel de objeto: el usuario está autenticado, pide `GET /invoices/1043` y nadie comprueba que la factura sea suya. OWASP lo pone primero en su Top 10 de APIs (*Broken Object Level Authorization*, BOLA, también llamado IDOR).

**Cómo reconocerlo en el código.** Busca consultas tipo `findById(req.params.id)` sin filtrar por usuario u organización. Lo sano es `findOne({ id, ownerId: user.id })` o una función de política (`can(user, 'read', invoice)`) en el servicio.

**Lo que te preguntan.**
- *"Tenemos `GET /api/orders/:id` con middleware de login. ¿Es seguro?"* No necesariamente: el middleware garantiza que hay usuario, no que el pedido sea suyo. Falta comprobar la propiedad.
- *"¿Usar UUID en vez de ids numéricos arregla el IDOR?"* Lo hace más difícil de explotar, pero no lo arregla. La comprobación de permisos tiene que existir igual.

**Dónde estudiarlo.**
- [OWASP API Security Top 10 (2023)](https://owasp.org/API-Security/editions/2023/en/0x11-t10/): los diez riesgos más comunes en APIs, con BOLA el primero.
- [OWASP: IDOR Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html): cómo se produce y cómo se evita.

---

### Hashing de contraseñas `Junior`

**Qué es.** Las contraseñas no se cifran (eso es reversible), se pasan por una función de *hash* lenta y con sal: **Argon2id** es la recomendación actual; **bcrypt** sigue siendo aceptable en sistemas existentes; scrypt y PBKDF2 (si necesitas FIPS) también valen. La sal es aleatoria por usuario y se guarda junto al *hash*. Al hacer login se vuelve a calcular y se compara.

**Por qué importa.** Si roban la base de datos, un *hash* rápido (MD5, SHA-256 a secas) se rompe a miles de millones de intentos por segundo con GPU. Uno lento y con mucha memoria hace eso impracticable. OWASP recomienda Argon2id con al menos 19 MiB de memoria, 2 iteraciones y paralelismo 1; bcrypt con factor 10 o más, y recuerda que bcrypt ignora lo que pase de 72 bytes. Además: no impongas reglas de composición absurdas, permite contraseñas largas y comprueba contra listas de contraseñas filtradas (lo que recomienda NIST SP 800-63B-4).

**Cómo reconocerlo en el código.** `argon2.hash()`, `bcrypt.hash(pw, 12)`, `password_hash()` de PHP o `make_password` de Django: bien. `crypto.createHash('sha256')` sobre la contraseña, comparaciones con `===` de *hashes* o contraseñas en logs: mal.

**Lo que te preguntan.**
- *"¿Cómo guardas las contraseñas?"* Argon2id (o bcrypt), sal por usuario, parámetros que se puedan subir con el tiempo, y re-*hash* en el siguiente login cuando cambian.
- *"¿Por qué no SHA-256 con sal?"* Porque es rápido por diseño; la sal impide tablas precalculadas, pero no la fuerza bruta.

**Dónde estudiarlo.**
- [OWASP: Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html): algoritmos y parámetros recomendados. Es la referencia.
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html): la guía de autenticación de NIST, revisión final de 2025. Fija las reglas modernas de contraseñas, MFA y passkeys.

---

### Sesiones frente a JWT `Mid`

**Qué es.** **Sesión con estado**: tras el login, el servidor guarda la sesión (en Redis o base de datos) y le da al cliente un id opaco, normalmente en una cookie. **Token autocontenido (JWT)**: el servidor firma un JSON con los datos (`sub`, `exp`, roles) y el cliente lo manda en cada petición; cualquier servicio con la clave puede verificarlo sin consultar nada.

**Por qué importa.** El trade-off es revocación frente a dependencia de almacenamiento. Una sesión se revoca borrándola, al instante. Un JWT es válido hasta que caduca, salvo que mantengas una lista de revocados (y entonces vuelves a tener estado). Para una aplicación web normal, las sesiones en cookie son lo más simple y seguro. JWT encaja entre servicios, en APIs consumidas por terceros o en arquitecturas con muchos servicios que verifican sin llamar a uno central.

**Cómo reconocerlo en el código.** `express-session`, `request.session` de Django: sesiones. `jwt.verify(token, key, { algorithms: ['RS256'] })`: JWT. Señales de alarma con JWT: usar `decode` en vez de `verify`, no fijar los algoritmos aceptados (permite el ataque `alg: none`), meter datos sensibles en el *payload* (va codificado en base64, no cifrado) o caducidades de días.

**Lo que te preguntan.**
- *"¿Cómo cierras la sesión de un usuario si usas JWT?"* Con caducidad corta del *access token* y revocando el *refresh token* en el servidor; o con una lista de revocación consultada en cada petición, asumiendo el coste.
- *"¿Qué hay dentro de un JWT y está cifrado?"* Cabecera, *payload* y firma, en base64url. Está firmado, no cifrado: cualquiera puede leer el contenido.

**Dónde estudiarlo.**
- [OWASP: Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html): cómo generar, guardar, rotar y expirar sesiones.
- [RFC 8725: JWT Best Current Practices](https://www.rfc-editor.org/rfc/rfc8725): errores típicos con JWT y cómo evitarlos (algoritmos, validación de claims).
- [jwt.io: Introduction to JSON Web Tokens](https://jwt.io/introduction): estructura de un JWT; útil también para decodificar uno a mano.

---

### Access token y refresh token `Mid`

**Qué es.** Un esquema con dos credenciales. El **access token** es de vida corta (minutos) y se manda en cada petición. El **refresh token** es de vida larga, se guarda con más cuidado y solo sirve para pedir un nuevo *access token* a un endpoint concreto.

**Por qué importa.** Si roban el *access token*, caduca pronto. El *refresh token* sí se comprueba contra el servidor, así que se puede revocar. La buena práctica es la **rotación**: cada uso del *refresh token* devuelve uno nuevo e invalida el anterior; si alguien reutiliza uno ya usado, es señal de robo y se invalida toda la familia de tokens.

**Cómo reconocerlo en el código.** Un endpoint `/auth/refresh`, una tabla de *refresh tokens* (guardados como *hash*, no en claro), un interceptor en el cliente que reintenta tras un 401 renovando el token.

**Lo que te preguntan.**
- *"¿Por qué no un solo token que dure 30 días?"* Porque si se filtra, el atacante tiene 30 días y no puedes revocarlo sin estado. Con dos tokens, el que viaja en cada petición caduca en minutos y el de larga duración se controla en el servidor.
- *"¿Qué es la rotación de refresh tokens?"* Cada renovación emite uno nuevo e invalida el anterior; la reutilización de uno viejo revela un robo.

**Dónde estudiarlo.**
- [Auth0: Refresh Token Rotation](https://auth0.com/docs/secure/tokens/refresh-tokens/refresh-token-rotation): explicación clara de la rotación y la detección de reutilización (documentación de un proveedor, pero el patrón es general).
- [RFC 9700: OAuth 2.0 Security Best Current Practice](https://www.rfc-editor.org/rfc/rfc9700): las recomendaciones vigentes del IETF, incluida la protección de *refresh tokens*.

---

### OAuth 2.0 / 2.1 y OpenID Connect `Mid`

**Qué es.** **OAuth 2.0** es un protocolo de *autorización delegada*: permite que una aplicación actúe en tu nombre ante otra (leer tu calendario) sin conocer tu contraseña, mediante *access tokens*. **OpenID Connect (OIDC)** se apoya en OAuth para la *autenticación*: añade un `id_token` (un JWT) que dice quién es el usuario. "Iniciar sesión con Google" es OIDC. **OAuth 2.1** es un borrador del IETF (todavía no RFC a finales de 2026) que consolida las buenas prácticas: *Authorization Code* con **PKCE** obligatorio para todos los clientes, y sin los flujos *implicit* ni *password*.

**Por qué importa.** No deberías implementar OAuth a mano en el lado servidor de identidad: usas un proveedor (Auth0, Clerk, Keycloak, Cognito, Entra ID...) o una librería certificada. Pero tienes que leer la integración: que se use *Authorization Code* + PKCE, que se valide el `state` (anti-CSRF), que se compruebe la firma, el emisor (`iss`) y la audiencia (`aud`) del `id_token`, y que los *redirect URIs* estén registrados de forma exacta.

**Cómo reconocerlo en el código.** Rutas `/auth/callback`, parámetros `code`, `state`, `code_verifier`/`code_challenge`, librerías como `openid-client`, Auth.js o `authlib`.

**Lo que te preguntan.**
- *"¿Diferencia entre OAuth y OIDC?"* OAuth delega permisos (autorización); OIDC añade identidad (autenticación) con el `id_token`.
- *"¿Para qué sirve PKCE?"* Para que, aunque alguien intercepte el código de autorización, no pueda canjearlo: hace falta el `code_verifier` secreto que solo tiene el cliente que inició el flujo.

**Dónde estudiarlo.**
- [OpenID: How OpenID Connect Works](https://openid.net/developers/how-connect-works/): explicación oficial de OIDC sobre OAuth.
- [oauth.net: OAuth 2.1](https://oauth.net/2.1/): resumen de qué cambia respecto a 2.0, con enlace al borrador.
- [OWASP: OAuth2 Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/OAuth2_Cheat_Sheet.html): lista de comprobaciones para integrar OAuth sin agujeros.

---

### Passkeys, WebAuthn y MFA `Mid`

**Qué es.** **MFA** (autenticación multifactor) combina factores distintos: algo que sabes, algo que tienes, algo que eres. **Passkeys** son credenciales basadas en criptografía de clave pública (estándar WebAuthn/FIDO2): el dispositivo guarda una clave privada, el servidor solo la pública, y el login es una firma de un reto. Pueden estar ligadas a un dispositivo o sincronizarse entre los tuyos mediante el gestor de contraseñas del sistema.

**Por qué importa.** Las passkeys resisten el *phishing* por diseño (la credencial está ligada al dominio) y no hay secreto que robar del servidor. En 2026 son la opción por defecto en muchos productos de consumo, y NIST SP 800-63B-4 reconoce las sincronizables. Los códigos por SMS son el factor más débil (SIM *swapping*); TOTP (apps de autenticación) es mejor; passkeys o llaves físicas, lo más fuerte. No olvides la recuperación de cuenta: suele ser el eslabón débil.

**Cómo reconocerlo en el código.** `navigator.credentials.create()` / `.get()` en el front; librerías como SimpleWebAuthn o `py_webauthn`; tablas con `credential_id`, `public_key` y `sign_count`.

**Lo que te preguntan.**
- *"¿Por qué una passkey es más segura que contraseña + SMS?"* No hay secreto compartido que robar en el servidor, no se puede reutilizar en otra web y la firma está ligada al dominio, así que una web falsa no la obtiene.
- *"¿Qué haces si el usuario pierde todos sus dispositivos?"* Un flujo de recuperación con su propio análisis de riesgo: varias passkeys registradas, códigos de recuperación, verificación de identidad. Si la recuperación es "te mando un email", la seguridad real es la del email.

**Dónde estudiarlo.**
- [passkeys.dev](https://passkeys.dev/): recursos para desarrolladores mantenidos por la comunidad de FIDO y W3C.
- [MDN: Web Authentication API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Authentication_API): la API del navegador, con el flujo de registro y login.
- [OWASP: Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html): tipos de factores, sus debilidades y la recuperación.

---

### Modelos de autorización: RBAC, ABAC y ReBAC `Senior`

**Qué es.** **RBAC**: permisos por rol (`admin`, `editor`, `viewer`). **ABAC**: decisiones por atributos del usuario, del recurso y del contexto ("puede aprobar gastos de su departamento por debajo de 1.000 € en horario laboral"). **ReBAC**: decisiones por relaciones en un grafo ("puede editar si es miembro de un equipo que es propietario de la carpeta que contiene el documento"), al estilo del sistema Zanzibar de Google.

**Por qué importa.** RBAC se queda corto en cuanto aparecen permisos por recurso (compartir un documento con una persona) o multi-tenancy. La decisión senior es dónde vive la lógica: repartida en `if` por todo el código (difícil de auditar) o centralizada en una capa de políticas o un motor (OpenFGA, Cerbos, Oso, OPA) que se puede testear y revisar. Y siempre: denegar por defecto, comprobar en el servidor y filtrar también los listados, no solo el detalle.

**Cómo reconocerlo en el código.** `if (user.role === 'admin')` repetido en muchos ficheros: RBAC disperso. Una función `authorize(user, action, resource)` o llamadas a un servicio de permisos: centralizado. Tablas `memberships`, `shares`, `relationships`: modelo relacional de permisos.

**Lo que te preguntan.**
- *"Diseña los permisos de una app tipo Google Drive."* Relaciones propietario/editor/lector sobre documentos y carpetas, herencia por carpeta y por grupo: es ReBAC. Menciona la evaluación en listados y la caché de decisiones.
- *"En un juego online, el identificador de cada jugador viaja a todos los clientes para poder elegir objetivo, y el servidor usa ese mismo identificador para reconocer al jugador cuando reconecta. ¿Ves el problema?"* Ese id funciona a la vez como dato público y como credencial: cualquiera puede reconectarse haciéndose pasar por otro. Hay que separar un id público (para la interfaz) de un token secreto emitido por el servidor (para autenticar).

**Dónde estudiarlo.**
- [OWASP: Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html): principios (mínimo privilegio, denegar por defecto) y comparación de modelos.
- [Zanzibar: Google's Consistent, Global Authorization System](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/): el artículo que popularizó ReBAC.
- [OpenFGA](https://openfga.dev/): implementación abierta inspirada en Zanzibar (proyecto de la CNCF); su documentación es una buena introducción práctica a ReBAC.
- [NIST SP 800-162: Guide to ABAC](https://csrc.nist.gov/pubs/sp/800/162/upd2/final): definición formal de ABAC.
