# 08 · Cómo depurar un bug en producción

Es la situación en la que más se nota quién entiende el sistema. Un agente puede proponerte diez hipótesis en segundos; tu trabajo es elegir la que encaja con los datos, demostrarla y cerrar el problema de forma que no vuelva.

---

### El método paso a paso `Mid`

**Qué es.** Un procedimiento disciplinado para pasar de "algo va mal" a "está arreglado y no volverá a pasar":

1. **Estabilizar y mitigar.** Si hay usuarios afectados, primero rollback, flag apagado o tráfico desviado. Depurar con calma viene después.
2. **Acotar.** ¿Desde cuándo? ¿Qué cambió entonces (despliegue, flag, configuración, dependencia, volumen de tráfico)? ¿A quién afecta: todos, un cliente, una región, un navegador, una versión? ¿Qué endpoint?
3. **Mirar estado, métricas, trazas y logs** del periodo y del segmento afectado. Busca una petición concreta que falle y síguela por su trace ID.
4. **Formular hipótesis desde los datos**, no desde la intuición. Una hipótesis buena explica todos los síntomas (por qué solo a esos usuarios, por qué desde esa hora) y predice algo que puedes comprobar.
5. **Reproducir con un test** que falle por la razón correcta. Si no puedes reproducirlo, aún no lo entiendes.
6. **Arreglar** la causa, no el síntoma. Un `try/catch` que silencia la excepción no es un arreglo.
7. **Dejar el test de regresión** en la suite.
8. **Verificar en producción** que las métricas vuelven a su sitio y que el arreglo funciona con tráfico real.
9. **Comunicar**: a los afectados, al equipo y, si fue un incidente, en el postmortem.
10. **Buscar la clase de bug, no solo el caso.** ¿Dónde más del código se repite el mismo patrón? ¿Qué regla de lint, tipo, validación o test impediría toda la familia?

**Por qué importa.** Sin método se cae en el "debugging por coincidencia": cambiar cosas hasta que el síntoma desaparece, sin saber por qué. Eso deja el bug real vivo y añade otros. Con código generado por IA el riesgo crece: es muy fácil pedir "arregla este error" y aceptar un parche que oculta el síntoma. La disciplina de "test que falla primero" es la mejor defensa.

**Cómo reconocerlo en el código.** Un buen PR de bugfix tiene: descripción con la causa raíz, un test que falla sin el cambio y pasa con él, un cambio pequeño y localizado, y a veces un segundo cambio que ataca la clase (una validación en el borde, un tipo más estricto, una regla de lint). Un mal PR: "fix", un `if (x == null) return` sin explicación y ningún test.

**Lo que te preguntan.**
- *Cuéntame el bug más difícil que has depurado.* Estructura la respuesta con este método: síntoma, cómo acotaste, qué datos miraste, qué hipótesis descartaste y por qué, cómo lo reprodujiste, el arreglo y qué cambiaste para que no se repitiera.
- *Un cliente dice que su factura sale mal y nadie más se queja. ¿Por dónde empiezas?* Qué tiene de particular ese cliente (moneda, zona horaria, datos antiguos migrados, plan), buscar sus peticiones en logs y trazas, reproducir con sus datos anonimizados en un test.

**Dónde estudiarlo.**
- [Effective Troubleshooting (Google SRE Book)](https://sre.google/sre-book/effective-troubleshooting/): el método hipotético-deductivo aplicado a sistemas en producción, con trampas típicas (gratis).
- [The USE Method (Brendan Gregg)](https://www.brendangregg.com/usemethod.html): lista de comprobación para descartar rápido problemas de recursos.

---

### Técnicas para acotar `Mid`

**Qué es.** Herramientas concretas para reducir el espacio de búsqueda:
- **Correlacionar con cambios**: superponer en la gráfica de errores las marcas de despliegue y de cambios de flags. La mayoría de incidentes empiezan con un cambio.
- **Segmentar**: partir la métrica por versión, región, cliente, endpoint, tipo de dispositivo. El segmento que se desvía apunta a la causa.
- **Bisección**: `git bisect` entre una versión buena y una mala para encontrar el commit exacto, idealmente con un test automático que decida "bueno/malo".
- **Comparar petición buena con petición mala**: dos trazas lado a lado suelen mostrar la diferencia (un span extra, una consulta lenta, un reintento).
- **Diferenciar "lento" de "roto"**: la latencia alta sin errores apunta a saturación (pools, colas, bloqueos); los errores sin latencia, a lógica o configuración.

**Por qué importa.** En un sistema distribuido el fallo rara vez está donde aparece el síntoma: un *timeout* en el servicio A suele ser una consulta lenta en la base de datos de B, que a su vez se debe a un índice que falta tras una migración. Acotar con datos evita perseguir el síntoma.

**Cómo reconocerlo en el código.** Despliegues que anotan su versión en métricas y logs (etiqueta `version` o `service.version` de OpenTelemetry), anotaciones de despliegue en Grafana, IDs de petición devueltos al cliente en una cabecera para que soporte pueda buscarlos.

**Lo que te preguntan.**
- *La latencia p99 ha subido pero la media no. ¿Qué piensas?* Algo afecta a una fracción de peticiones: un cliente con muchos datos, un nodo degradado, contención en un recurso compartido, recolección de basura. Segmentar por instancia y por cliente.

**Dónde estudiarlo.**
- [Monitoring Distributed Systems (Google SRE Book)](https://sre.google/sre-book/monitoring-distributed-systems/): qué señales mirar primero (gratis).
- [Context propagation (OpenTelemetry)](https://opentelemetry.io/docs/concepts/context-propagation/): por qué sin propagación no puedes seguir una petición entre servicios.

---

### Buscar la clase de bug `Senior`

**Qué es.** Tras arreglar un caso, preguntarse qué familia de errores representa y cerrarla entera: si un endpoint no comprobaba que el recurso pertenecía al usuario, revisar todos los endpoints con el mismo patrón y añadir una comprobación central o un test que recorra todas las rutas.

**Por qué importa.** Es lo que separa a un senior de alguien que cierra tickets. Los bugs vienen en familias porque nacen de un patrón: el mismo copia-pega, la misma suposición, el mismo hueco en las herramientas. Con agentes de IA el efecto se multiplica: si el agente aprendió un patrón inseguro en tu repositorio, lo replicará en cada archivo nuevo. Los arreglos de clase típicos: un tipo que hace imposible el estado inválido, validación en el borde del sistema, una regla de lint o de Semgrep, un test genérico, un cambio en la plantilla o en las instrucciones que usa el agente.

**Cómo reconocerlo en el código.** PRs de bugfix que vienen acompañados de una regla de análisis estático nueva o de un helper central; postmortems cuyas acciones mencionan "todas las rutas" o "todos los servicios", no solo el que falló.

**Lo que te preguntan.**
- *Has arreglado una inyección SQL en un endpoint. ¿Y ahora qué?* Buscar todas las consultas construidas con concatenación (grep o una regla de Semgrep/CodeQL), migrar a consultas parametrizadas, y añadir la regla a CI para que no vuelva a entrar ninguna.

**Dónde estudiarlo.**
- [Semgrep Docs](https://semgrep.dev/docs/): escribir reglas propias para encontrar un patrón de bug en todo el código.
- [CodeQL documentation](https://codeql.github.com/docs/): consultas sobre el código como si fuera una base de datos, para variantes de una vulnerabilidad.
- [Postmortem Culture (Google SRE Book)](https://sre.google/sre-book/postmortem-culture/): cómo convertir un incidente en acciones que eviten la clase de fallo (gratis).
