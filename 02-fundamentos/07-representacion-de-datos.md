# 07 · Representación de datos: texto, números, fechas y serialización

Muchos bugs que llegan a producción no son de lógica, sino de representación: un nombre con tilde que se corrompe, un total que sale 0,30000000000000004, un recordatorio que salta una hora antes tras el cambio de horario, un ID de 64 bits que JavaScript redondea. La IA reproduce estos errores porque están por todas partes en el código del que aprendió. Detectarlos exige saber cómo se guardan los datos de verdad.

---

### Unicode y UTF-8 `Junior`

**Qué es.** Unicode asigna un número (*code point*) a cada carácter de casi todos los sistemas de escritura, más emojis y símbolos. UTF-8 es la forma de codificar esos números en bytes: de 1 a 4 bytes por *code point*, compatible con ASCII en los primeros 128. UTF-16 (el que usan internamente JavaScript, Java y Windows) usa 2 o 4 bytes. Lo que un usuario percibe como "un carácter" (un *grapheme cluster*: una letra con tilde combinada, un emoji con tono de piel o una bandera) puede estar formado por varios *code points*.

**Por qué importa.** "Longitud" tiene al menos tres respuestas: bytes, unidades de código, caracteres visibles. `"👍🏽".length` en JS da 4. Cortar un string por bytes o por unidades UTF-16 puede partir un carácter y producir basura. Dos strings que se ven idénticos pueden ser distintos (`é` precompuesta frente a `e` + tilde combinante): hay que normalizar (NFC) antes de comparar nombres de usuario. Y si un extremo escribe en UTF-8 y otro lee en Latin-1, aparece *mojibake* ("JosÃ©").

**Cómo reconocerlo en el código.** Validaciones de longitud máxima con `.length` sobre texto de usuario; `substring` para truncar nombres o tuits; columnas de base de datos con codificación distinta de UTF-8 (en MySQL, `utf8` es un UTF-8 limitado a 3 bytes que no guarda emojis; hay que usar `utf8mb4`); comparaciones de strings sin normalizar.

**Lo que te preguntan.**
- "¿Qué diferencia hay entre Unicode y UTF-8?" → Unicode es el catálogo de caracteres con su número; UTF-8 es una de las formas de convertir esos números en bytes.
- "¿Cómo limitarías un campo a 50 caracteres?" → Primero define "carácter": para límites de almacenamiento, bytes; para lo que ve el usuario, *grapheme clusters* (con `Intl.Segmenter` en JS, por ejemplo).

**Dónde estudiarlo.**
- [The Absolute Minimum Every Software Developer Must Know About Unicode in 2023 (Nikita Prokopov)](https://tonsky.me/blog/unicode/): la versión moderna y práctica del tema, con *grapheme clusters* y normalización. (gratis)
- [The Absolute Minimum... About Unicode (Joel Spolsky, 2003)](https://www.joelonsoftware.com/2003/10/08/the-absolute-minimum-every-software-developer-absolutely-positively-must-know-about-unicode-and-character-sets-no-excuses/): el artículo clásico que explica por qué no existe "texto plano". (gratis)
- [UTF-8 Everywhere](https://utf8everywhere.org/): manifiesto con argumentos técnicos para usar UTF-8 en todas partes. (gratis)

---

### Números de coma flotante `Junior`

**Qué es.** Los `float`/`double` (IEEE 754) guardan números en binario como mantisa y exponente. Muchos decimales sencillos (0,1, 0,2) no tienen representación binaria exacta, así que `0.1 + 0.2` da `0.30000000000000004`. Un `double` tiene unos 15-17 dígitos significativos; en JavaScript todos los números son `double`, y los enteros solo son exactos hasta 2⁵³ − 1 (`Number.MAX_SAFE_INTEGER`).

**Por qué importa.** **No uses `float` para dinero.** Los errores de redondeo se acumulan en sumas, impuestos y repartos, y aparecen céntimos fantasma en facturas y conciliaciones. Las alternativas: enteros en la unidad mínima (céntimos), tipos decimales (`Decimal` en Python, `BigDecimal` en Java, `NUMERIC` en SQL) y reglas de redondeo explícitas. Otro bug típico: IDs de 64 bits (como los de Twitter/X o los *snowflake*) que JavaScript redondea al parsear JSON; por eso muchas APIs los envían como string. Y nunca compares floats con `==`: usa una tolerancia.

**Cómo reconocerlo en el código.**

```python
precio = 1.10           # float: aproximado
total = precio * 3      # 3.3000000000000003

from decimal import Decimal
precio = Decimal("1.10")    # desde string, no desde float
total = precio * 3          # Decimal("3.30")
```

Señales: columnas `FLOAT`/`DOUBLE` para importes; `parseFloat` en código de pagos; `Decimal(1.10)` (construido desde un float, ya hereda el error); IDs grandes como `number` en TypeScript.

**Lo que te preguntan.**
- "¿Por qué `0.1 + 0.2 != 0.3`?" → Porque 0,1 y 0,2 son fracciones periódicas en binario y se guardan redondeadas.
- "¿Cómo guardarías precios?" → Enteros en céntimos o `NUMERIC` con escala fija, más la moneda; con redondeo explícito y documentado.

**Dónde estudiarlo.**
- [The Floating-Point Guide](https://floating-point-gui.de/): explicación breve y práctica, con qué hacer en cada lenguaje. (gratis)
- [0.30000000000000004.com](https://0.30000000000000004.com/): el mismo cálculo en decenas de lenguajes; útil para entender que no es un bug de JavaScript. (gratis)
- [Python: Floating-Point Arithmetic: Issues and Limitations](https://docs.python.org/3/tutorial/floatingpoint.html) y [decimal](https://docs.python.org/3/library/decimal.html): documentación oficial sobre el problema y su solución. (gratis)
- [What Every Computer Scientist Should Know About Floating-Point Arithmetic (David Goldberg)](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html): el artículo de referencia, matemático y profundo. (gratis)

---

### Fechas, horas y zonas horarias `Mid`

**Qué es.** Un instante (un punto en la línea del tiempo, guardado en UTC o como *timestamp*) no es lo mismo que una hora local ("las 9:00 en Madrid"), que depende de una zona horaria con reglas que cambian por decisión política: horario de verano, cambios de huso, países que lo abolen. Las reglas viven en la base de datos de zonas horarias de IANA (`Europe/Madrid`, `America/Bogota`), que se actualiza varias veces al año. ISO 8601 y RFC 3339 definen el formato de texto estándar (`2026-12-06T10:30:00+01:00`).

**Por qué importa.** Regla general: guarda instantes en UTC y convierte a la zona del usuario al mostrar. Excepción importante: los eventos futuros en hora local ("la reunión de cada lunes a las 9:00 en Bogotá") se guardan como hora local más zona, porque si las reglas cambian, el instante UTC cambia. Los cambios de hora crean horas que no existen y horas que ocurren dos veces: un *cron* a las 2:30 puede no ejecutarse o ejecutarse dos veces. En JavaScript, `Date` tiene problemas de diseño conocidos; la API `Temporal` los resuelve, pero a finales de 2026 MDN aún la marca con disponibilidad limitada (no es *Baseline*), así que en muchos proyectos sigue haciendo falta un polyfill o una librería.

**Cómo reconocerlo en el código.** Fechas sin zona (`datetime.now()` sin `tz`, `TIMESTAMP WITHOUT TIME ZONE` para instantes); sumar `24 * 60 * 60` segundos para "mañana"; zonas guardadas como desfase fijo (`+01:00`) en lugar de nombre IANA; parsear fechas con formatos ambiguos (`03/04/2026`); comparar fechas como strings en formatos no ISO.

**Lo que te preguntan.**
- "¿Cómo guardarías la hora de una cita futura?" → Hora local + zona IANA; calculas el instante al acercarse la fecha. Para eventos ya ocurridos, instante en UTC.
- "¿Por qué no basta con guardar el desfase horario?" → Porque el desfase cambia a lo largo del año y cuando cambian las leyes; el nombre de zona lleva las reglas.

**Dónde estudiarlo.**
- [IANA Time Zone Database](https://www.iana.org/time-zones): la fuente oficial de las reglas de zonas horarias que usan todos los sistemas. (gratis)
- [RFC 3339: Date and Time on the Internet](https://www.rfc-editor.org/rfc/rfc3339): el perfil de ISO 8601 que deberías usar en APIs. (gratis)
- [Python: zoneinfo](https://docs.python.org/3/library/zoneinfo.html) y [PostgreSQL: Date/Time Types](https://www.postgresql.org/docs/current/datatype-datetime.html): cómo manejan zonas un lenguaje y una base de datos reales. (gratis)
- [MDN: Temporal](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal): la nueva API de fechas de JavaScript, con su estado de soporte actualizado. (gratis)

---

### Serialización: JSON y Protobuf `Mid`

**Qué es.** Serializar es convertir datos en memoria a bytes para guardarlos o enviarlos. JSON es texto legible, sin esquema, con tipos limitados (no distingue enteros de decimales, no tiene fechas ni binario). Protocol Buffers (Protobuf) es binario y con esquema (`.proto`): cada campo lleva un número, se genera código para cada lenguaje y los mensajes son más pequeños y rápidos de procesar. Otras opciones: MessagePack, Avro (habitual con Kafka), CBOR.

**Por qué importa.** JSON es la opción por defecto en APIs públicas por su universalidad. Protobuf (con gRPC) encaja en comunicación interna entre servicios donde importan rendimiento y contratos estrictos. Lo que debes revisar en ambos: compatibilidad hacia atrás y hacia delante. En Protobuf, nunca reutilizas un número de campo borrado (se marca como `reserved`); en JSON, los clientes deben ignorar campos desconocidos y no romper si falta uno opcional. Y deserializar datos no confiables con formatos que reconstruyen objetos arbitrarios (`pickle` de Python, serialización nativa de Java) permite ejecución remota de código.

**Cómo reconocerlo en el código.** `pickle.loads` o `yaml.load` sin cargador seguro sobre datos externos; números grandes o decimales en JSON (pérdida de precisión al parsear en JS); fechas en JSON en formatos distintos según el endpoint; ficheros `.proto` donde se renumeran campos.

**Lo que te preguntan.**
- "¿JSON o Protobuf entre dos microservicios?" → Protobuf si hay mucho tráfico, contratos que quieres versionar y generación de código; JSON si prima depurar a simple vista o hay clientes externos variados.
- "¿Cómo añades un campo sin romper a los clientes antiguos?" → Opcional, con valor por defecto sensato, sin cambiar el significado de campos existentes; en Protobuf, con un número nuevo.

**Dónde estudiarlo.**
- [RFC 8259: The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259): la especificación, corta, con la advertencia sobre interoperabilidad de números. (gratis)
- [Protocol Buffers: Encoding](https://protobuf.dev/programming-guides/encoding/): cómo se codifica un mensaje en bytes (varints, números de campo); explica por qué funcionan las reglas de compatibilidad. (gratis)
- [Designing Data-Intensive Applications](https://dataintensive.net/): el capítulo de codificación y evolución compara JSON, Protobuf, Thrift y Avro. (de pago)
