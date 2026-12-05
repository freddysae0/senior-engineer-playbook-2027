# 05 · Datos sensibles

Tarjetas, datos personales, claves de API. Aquí el error no se arregla con un *hotfix*: una filtración tiene consecuencias legales y de confianza. El criterio que se espera de ti es sobre todo saber qué **no** guardar y a quién delegar.

---

### Tarjetas de pago y PCI DSS `Mid`

**Qué es.** PCI DSS es el estándar de seguridad que exigen las marcas de tarjetas a cualquiera que almacene, procese o transmita datos de tarjeta. La versión vigente es la 4.0.1, y desde el 31 de marzo de 2025 son obligatorios los requisitos que antes eran recomendaciones. El nivel de esfuerzo depende de cuánto toques los datos: si tu servidor nunca ve el número de tarjeta, tu cuestionario de autoevaluación es mucho más corto (SAQ A frente a SAQ D).

**Por qué importa.** La decisión correcta casi siempre es **no tocar tarjetas**: usar los campos alojados o la página de pago del proveedor (Stripe Elements o Checkout, Adyen, etc.), de modo que el número viaje del navegador al proveedor y tú solo recibas un identificador (`pm_...`, `pi_...`). Guardar el número, aunque sea cifrado, te mete de lleno en el alcance de PCI. El CVC no se puede guardar nunca, ni cifrado.

**Cómo reconocerlo en el código.** Bien: el front monta un componente del proveedor y el backend solo maneja ids de objetos del proveedor. Mal: un endpoint propio que recibe `card_number` y `cvc` en el JSON, logs que pueden contener el cuerpo de esa petición, columnas `card_number` en la base de datos.

**Lo que te preguntan.**
- *"¿Qué guardas de la tarjeta de un cliente?"* Nada sensible: el id del método de pago del proveedor y, para mostrar, la marca y los cuatro últimos dígitos que el propio proveedor devuelve.
- *"¿Por qué delegar en Stripe y no procesarlo tú?"* Porque reduces el alcance de PCI casi a cero, el proveedor gestiona 3D Secure (SCA en Europa), el fraude y los métodos de pago locales, y una brecha de tarjetas deja de ser tu brecha.

**Dónde estudiarlo.**
- [PCI Security Standards Council](https://www.pcisecuritystandards.org/): web oficial; en su biblioteca de documentos están el estándar y los cuestionarios SAQ.
- [Stripe: Integration security guide](https://docs.stripe.com/security/guide): cómo cada tipo de integración afecta a tu alcance PCI. Muy práctico.

---

### RGPD (GDPR) `Mid`

**Qué es.** El Reglamento General de Protección de Datos de la UE regula el tratamiento de datos personales de personas en la UE, estés donde estés. Principios clave para un backend: base legal para cada tratamiento, minimización (solo lo necesario), limitación de finalidad, plazos de conservación, seguridad, y derechos de los usuarios: acceso, rectificación, supresión, portabilidad y oposición. Las brechas se notifican a la autoridad (en España, la AEPD) en 72 horas.

**Por qué importa.** Afecta al diseño: si un usuario pide que borres sus datos, ¿puedes encontrarlos en la base de datos, las copias de seguridad, los logs, la herramienta de analítica y los terceros a los que se los enviaste? Si cada servicio copia emails a su manera, no puedes. Decisiones típicas: *soft delete* frente a borrado real, anonimizar en vez de borrar lo que necesitas para contabilidad, no meter datos personales en logs ni en URLs, y saber en qué región viven tus datos y tus proveedores.

**Cómo reconocerlo en el código.** Un endpoint o proceso de "exportar mis datos" y de "borrar mi cuenta"; trabajos programados que purgan datos antiguos; campos de consentimiento con fecha y versión; registros de tratamiento. Señal de alarma: emails o DNI en logs, o datos personales enviados a herramientas externas (incluidos modelos de IA) sin acuerdo de tratamiento.

**Lo que te preguntan.**
- *"Un usuario pide que borremos su cuenta. ¿Qué haces?"* Localizar todos sus datos (tablas, ficheros, caché, logs, terceros), borrar o anonimizar lo que no tengas obligación legal de conservar, propagar el borrado a los proveedores y dejar constancia.
- *"¿Qué datos personales pondrías en un log?"* Idealmente ninguno: un id interno del usuario basta para correlacionar.

**Dónde estudiarlo.**
- [Reglamento (UE) 2016/679 en EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj): el texto oficial, disponible en español.
- [AEPD](https://www.aepd.es/): la autoridad española; publica guías prácticas para responsables y desarrolladores (gratis).
- [OWASP: User Privacy Protection Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/User_Privacy_Protection_Cheat_Sheet.html): medidas técnicas de privacidad.

---

### Cifrado en tránsito y en reposo `Mid`

**Qué es.** **En tránsito**: TLS (1.2 como mínimo, 1.3 preferible) en todas las conexiones, también las internas entre servicios y hacia la base de datos. **En reposo**: los discos, las copias y los *buckets* cifrados, normalmente con claves gestionadas por un KMS del proveedor. **A nivel de campo**: cifrar columnas concretas (un número de documento) en la aplicación, para que ni quien lea la base de datos las vea en claro.

**Por qué importa.** El cifrado en reposo del disco protege si alguien se lleva el disco, no si alguien entra en tu aplicación o roba credenciales de la base de datos: ahí lo verá en claro. Por eso, para datos muy sensibles, se añade cifrado a nivel de campo con *envelope encryption* (una clave de datos cifrada con una clave maestra del KMS). No inventes criptografía: usa librerías probadas y algoritmos autenticados como AES-GCM. Y recuerda la diferencia: cifrar es reversible con la clave; *hashear* no.

**Cómo reconocerlo en el código.** `sslmode=require` o `verify-full` en la cadena de conexión a Postgres; cabecera `Strict-Transport-Security`; llamadas a KMS; columnas `*_encrypted`. Señal de alarma: AES en modo ECB, IV fijos, claves en el código.

**Lo que te preguntan.**
- *"Tenemos el disco de la base de datos cifrado. ¿Están protegidos los datos?"* Frente a robo físico o de copias, sí; frente a un atacante con acceso a la aplicación o a credenciales de la base de datos, no.
- *"¿Cifrar o hashear un número de documento?"* Si necesitas leerlo de vuelta, cifrar. Si solo necesitas comprobar si coincide o buscar por él, un *hash* con clave (HMAC) sirve.

**Dónde estudiarlo.**
- [OWASP: Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html): algoritmos, modos y gestión de claves.
- [OWASP: Transport Layer Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html): configuración recomendada de TLS.
- [Let's Encrypt: How It Works](https://letsencrypt.org/how-it-works/): cómo se emiten y renuevan certificados automáticamente.

---

### Gestión de secretos `Junior`

**Qué es.** Claves de API, contraseñas de base de datos, secretos de firma de webhooks. Se inyectan en tiempo de ejecución (variables de entorno o un gestor de secretos como AWS Secrets Manager, GCP Secret Manager, HashiCorp Vault o Doppler), nunca se escriben en el código ni se suben al repositorio.

**Por qué importa.** Un secreto en el repositorio se considera filtrado aunque borres el *commit*: queda en el historial y en los clones. Lo correcto es rotarlo de inmediato. Con agentes de IA que leen y escriben ficheros, el riesgo crece: un `.env` incluido en un *prompt* o un secreto pegado en un log de depuración. Prácticas: secretos distintos por entorno, permisos mínimos, rotación, escaneo automático de secretos en el repositorio y nunca registrar secretos en logs.

**Cómo reconocerlo en el código.** `process.env.STRIPE_SECRET_KEY` leído y validado al arrancar (si falta, la app no arranca): bien. `const key = 'sk_live_...'`, un `.env` sin listar en `.gitignore`, o un `console.log(config)` que imprime todo: mal.

**Lo que te preguntan.**
- *"Alguien ha subido la clave de producción a GitHub. ¿Qué haces?"* Revocar o rotar la clave ya, revisar en los logs del proveedor si se usó, y después limpiar el historial y añadir escaneo de secretos. El orden importa: primero rotar.

**Dónde estudiarlo.**
- [OWASP: Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html): ciclo de vida completo de un secreto.
- [The Twelve-Factor App: Config](https://12factor.net/config): por qué la configuración va en el entorno y no en el código.
- [GitHub: Secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning): cómo detectar secretos subidos y bloquearlos antes del *push*.
