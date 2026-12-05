# 10 · Fundamentos de criptografía para ingenieros

No vas a implementar criptografía, y no debes. Pero vas a revisar código que guarda contraseñas, firma tokens, cifra campos y verifica webhooks, y la IA confunde estos conceptos con frecuencia: sugiere MD5 para contraseñas, cifra lo que debería hashear o reutiliza claves. Necesitas saber qué herramienta corresponde a cada problema.

---

### Hashing frente a cifrado `Junior`

**Qué es.** Una función hash convierte cualquier entrada en un resumen de tamaño fijo y es de un solo sentido: no se puede recuperar la entrada. Las criptográficas (SHA-256, SHA-3, BLAKE3) hacen inviable encontrar dos entradas con el mismo resumen. El cifrado es reversible con la clave correcta: su objetivo es confidencialidad. Para contraseñas existen hashes deliberadamente lentos y con sal (Argon2id, scrypt, bcrypt, PBKDF2) que encarecen los ataques de fuerza bruta. Un HMAC combina hash y clave secreta para demostrar integridad y autenticidad de un mensaje.

**Por qué importa.** Contraseñas: se hashean con un algoritmo lento, nunca se cifran (si puedes descifrarlas, un atacante con la clave también) y nunca con SHA-256 a secas (demasiado rápido). Datos que necesitas leer después (un IBAN, un token de un tercero): se cifran. Verificar que un webhook viene de quien dice: HMAC con un secreto compartido, comparado en tiempo constante. MD5 y SHA-1 están rotos para usos de seguridad.

**Cómo reconocerlo en el código.** `md5(password)`, `sha256(password)` o contraseñas cifradas con AES; comparación de firmas con `==` (vulnerable a ataques de tiempo; usa `hmac.compare_digest` o `crypto.timingSafeEqual`); "cifrado" con Base64 (es una codificación, no protege nada).

**Lo que te preguntan.**
- "¿Cómo guardarías las contraseñas?" → Argon2id (o bcrypt/scrypt) con sal única por usuario, a través de una librería probada; nunca cifradas ni con hash rápido.
- "¿Qué es una sal y para qué sirve?" → Un valor aleatorio por contraseña que se guarda junto al hash; impide usar tablas precalculadas y que dos usuarios con la misma contraseña tengan el mismo hash.

**Dónde estudiarlo.**
- [OWASP: Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html): qué algoritmo y parámetros usar hoy, mantenido por OWASP. (gratis)
- [OWASP: Cryptographic Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html): cuándo y cómo cifrar datos en reposo, y gestión de claves. (gratis)

---

### Criptografía simétrica y asimétrica `Mid`

**Qué es.** En la simétrica, la misma clave cifra y descifra (AES, ChaCha20); es rápida, pero ambas partes deben compartir la clave de forma segura. En la asimétrica (RSA, curvas elípticas como X25519 y Ed25519), cada parte tiene una clave pública, que se puede repartir, y una privada, que nunca sale de su dueño. Sirve para dos cosas: acordar o transportar claves (cualquiera cifra con tu pública, solo tú descifras) y firmar (firmas con tu privada, cualquiera verifica con tu pública). En la práctica se combinan: asimétrica para acordar una clave, simétrica para los datos. Es lo que hace TLS.

**Por qué importa.** Te permite leer y decidir sobre JWT (HS256 es HMAC con secreto compartido; RS256 o ES256 son firmas asimétricas: el emisor firma y muchos servicios verifican sin poder emitir), claves SSH, firma de commits y de artefactos, y cifrado de extremo a extremo. Además, la transición post-cuántica ya está en marcha: NIST publicó en 2024 ML-KEM (FIPS 203) para el intercambio de claves y los navegadores y CDNs lo usan en modo híbrido en TLS. No cambia tu código de aplicación, pero sí afecta a inventarios de criptografía y a sistemas con datos que deben seguir secretos durante décadas.

**Cómo reconocerlo en el código.** Claves privadas en el repositorio o en variables de entorno de frontend; JWT verificados aceptando `alg: none` o sin fijar el algoritmo esperado; AES en modo ECB o con IV/nonce fijo o reutilizado; criptografía implementada a mano en lugar de usar una librería de alto nivel (libsodium, la `crypto` del lenguaje, Tink).

**Lo que te preguntan.**
- "¿Diferencia entre cifrar y firmar con claves asimétricas?" → Cifrar (con la pública del receptor) da confidencialidad; firmar (con tu privada) da autenticidad e integridad, y cualquiera puede verificar.
- "¿HS256 o RS256 para los JWT de tu API?" → RS256/ES256 si varios servicios verifican tokens que solo uno debe emitir; HS256 solo si emisor y verificador son el mismo servicio o comparten el secreto de forma segura.

**Dónde estudiarlo.**
- [Crypto 101 (Laurens Van Houtven)](https://www.crypto101.io/): libro introductorio y práctico sobre criptografía para programadores. (gratis)
- [Cryptography I (Dan Boneh, Stanford, Coursera)](https://www.coursera.org/learn/crypto): el curso de referencia sobre criptografía simétrica y fundamentos. (Coursera; acceso completo de pago, con ayudas disponibles)
- [The Cryptopals Crypto Challenges](https://cryptopals.com/): ejercicios en los que rompes criptografía mal usada; la mejor forma de entender por qué no se improvisa. (gratis)
- [NIST FIPS 203: ML-KEM](https://csrc.nist.gov/pubs/fips/203/final): el estándar post-cuántico de intercambio de claves. Para consultar. (gratis)
