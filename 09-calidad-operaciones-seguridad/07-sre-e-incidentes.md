# 07 · SRE: fiabilidad, guardias e incidentes

"Responder por el código en producción" tiene una forma concreta: objetivos de fiabilidad medibles, guardias sostenibles y un proceso para cuando algo se rompe. Google publicó gratis sus libros de SRE y siguen siendo la referencia.

---

### SLI, SLO y SLA `Mid`

**Qué es.**
- **SLI** (*Service Level Indicator*): una medida de lo bien que funciona el servicio desde el punto de vista del usuario, normalmente como proporción: peticiones correctas / peticiones totales, o peticiones servidas en menos de 300 ms / total.
- **SLO** (*Service Level Objective*): el objetivo interno para ese SLI en una ventana de tiempo: "99,9% de peticiones correctas en 28 días".
- **SLA** (*Service Level Agreement*): un compromiso contractual con clientes, con consecuencias (créditos, penalizaciones) si se incumple. Siempre más laxo que el SLO interno.

**Por qué importa.** Sin SLO, "fiable" es una opinión y cada incidente es una discusión. Con SLO, la pregunta "¿esto es un problema?" tiene respuesta numérica. Y 100% nunca es el objetivo correcto: cada nueve extra cuesta mucho más que el anterior, y los usuarios no notan la diferencia entre 99,99% y 100% porque su wifi falla más que eso. El SLO correcto es el mínimo que mantiene contentos a los usuarios.

**Cómo reconocerlo en el código.** Ficheros de definición de SLO (OpenSLO, Sloth, reglas de Prometheus con `slo:` en el nombre), dashboards de "error budget restante", alertas de *burn rate*. Si nadie en el equipo sabe cuál es el SLO del servicio, no hay SLO.

**Lo que te preguntan.**
- *¿Cuánto downtime permite un 99,9% mensual?* Unos 43 minutos en 30 días. Un 99,99% deja unos 4 minutos.
- *¿Qué SLI elegirías para una API?* Disponibilidad (proporción de respuestas no 5xx) y latencia (proporción de respuestas por debajo de un umbral), medidas lo más cerca posible del usuario, por ejemplo en el balanceador.

**Dónde estudiarlo.**
- [Service Level Objectives (Google SRE Book)](https://sre.google/sre-book/service-level-objectives/): el capítulo que definió estos términos (gratis).
- [Implementing SLOs (Google SRE Workbook)](https://sre.google/workbook/implementing-slos/): cómo elegir SLIs y SLOs en la práctica, con ejemplos (gratis).

---

### Error budgets `Senior`

**Qué es.** El *error budget* es lo que el SLO permite fallar: con un SLO del 99,9%, el 0,1% de las peticiones del periodo. Una **política de error budget** acordada entre producto e ingeniería dice qué pasa cuando se agota: por ejemplo, congelar lanzamientos de funcionalidades y dedicar el esfuerzo a fiabilidad hasta recuperarlo.

**Por qué importa.** Convierte la tensión eterna entre velocidad y estabilidad en una regla objetiva. Si queda presupuesto, el equipo puede arriesgar (desplegar más, experimentar). Si se agota, la prioridad es fiabilidad, sin discusión política. También sirve para alertar: una alerta de *burn rate* avisa cuando el presupuesto se consume tan rápido que se agotará antes de fin de mes, que es una señal mejor que cualquier umbral fijo.

**Cómo reconocerlo en el código.** Un documento de política de error budget en el repositorio o la wiki del equipo; alertas con ventanas múltiples (1 h y 6 h, por ejemplo) sobre el ritmo de consumo.

**Lo que te preguntan.**
- *Producto quiere lanzar una funcionalidad y el error budget está a cero. ¿Qué haces?* Aplicar la política acordada: se para el lanzamiento salvo excepción explícita, y el equipo trabaja en las causas de los fallos. Para eso se acuerda antes, no durante la discusión.

**Dónde estudiarlo.**
- [Error Budget Policy (Google SRE Workbook)](https://sre.google/workbook/error-budget-policy/): una política real de ejemplo, lista para adaptar (gratis).
- [Alerting on SLOs (Google SRE Workbook)](https://sre.google/workbook/alerting-on-slos/): de alertas simples a alertas de *burn rate* multiventana (gratis).

---

### On-call (guardias) `Mid`

**Qué es.** Estar de guardia es ser la persona responsable de responder a las alertas de un servicio durante un turno, normalmente con un tiempo máximo de respuesta. Incluye escalado (a quién llamar si no puedes resolverlo) y traspaso de turno.

**Por qué importa.** "Tú lo construyes, tú lo operas" es la norma en muchos equipos, y con código generado por IA es aún más importante que quien aprueba un cambio sepa operarlo. Unas guardias sostenibles necesitan pocas alertas (y todas accionables), runbooks, rotaciones con suficiente gente y tiempo reservado para arreglar las causas de las alertas. Google propone un máximo de unos dos incidentes por turno de 12 horas; más que eso quema al equipo y degrada la calidad de la respuesta.

**Cómo reconocerlo en el código.** Configuración de PagerDuty/Opsgenie/incident.io en el repositorio, `runbook_url` en cada alerta, un `OWNERS` o catálogo de servicios con el equipo responsable y su rotación.

**Lo que te preguntan.**
- *Tu guardia recibe 30 alertas por semana. ¿Qué haces?* Clasificarlas: borrar las no accionables, convertir en tickets las no urgentes, ajustar umbrales hacia síntomas y SLOs, y arreglar las causas de las recurrentes.

**Dónde estudiarlo.**
- [Being On-Call (Google SRE Book)](https://sre.google/sre-book/being-on-call/): de dónde sale el límite de dos incidentes por turno de 12 horas y cómo equilibrar carga y descanso (gratis).
- [On-Call (Google SRE Workbook)](https://sre.google/workbook/on-call/): cómo diseñar guardias sostenibles, con casos reales (gratis).
- [Incident Response Guide (PagerDuty)](https://response.pagerduty.com/): guía abierta de cómo organizar la guardia y la respuesta a incidentes.

---

### Gestión de incidentes `Mid`

**Qué es.** Un proceso para coordinar la respuesta cuando algo afecta a los usuarios. Roles separados: **Incident Commander** (coordina y decide, no depura), **operaciones** (quien toca los sistemas), **comunicación** (informa a clientes y a la empresa) y alguien que lleva el registro cronológico. Niveles de severidad definidos de antemano y un canal dedicado por incidente.

**Por qué importa.** Sin proceso, en un incidente todos depuran a la vez, nadie comunica, se hacen cambios a ciegas y nadie sabe qué se ha probado. La prioridad es **mitigar antes que entender**: rollback, apagar un flag, desviar tráfico, escalar recursos. La causa raíz se busca con calma después. Declarar un incidente pronto y cerrarlo si era falsa alarma es mejor que declararlo tarde.

**Cómo reconocerlo en el código.** Plantillas de incidente, definiciones de severidad (SEV1-SEV4) en la documentación del equipo, bots de Slack que abren canales de incidente, páginas de estado públicas.

**Lo que te preguntan.**
- *Estás de guardia y salta una alerta de errores 5xx al 20%. Cuéntame los primeros 15 minutos.* Reconocer la alerta, declarar el incidente y su severidad, mirar qué cambió (despliegues, flags, configuración, dependencias), mitigar (rollback si coincide con un despliegue), comunicar el estado y registrar cada acción con su hora.

**Dónde estudiarlo.**
- [Managing Incidents (Google SRE Book)](https://sre.google/sre-book/managing-incidents/): el modelo de roles, con un incidente mal gestionado y el mismo bien gestionado (gratis).
- [Incident Response (Google SRE Workbook)](https://sre.google/workbook/incident-response/): casos reales de respuesta a incidentes y lecciones (gratis).
- [Incident Response Guide (PagerDuty)](https://response.pagerduty.com/): roles, severidades y comunicación, listos para adaptar.

---

### Postmortems blameless y runbooks `Mid`

**Qué es.** Un **postmortem** es el documento que se escribe tras un incidente: impacto, cronología, causas (normalmente varias que se combinan), qué funcionó, qué no y acciones con dueño y fecha. **Blameless** (sin culpables) significa que se analiza el sistema que permitió el error, no a la persona que lo cometió. Un **runbook** es la guía paso a paso para diagnosticar y mitigar un problema concreto, enlazada desde la alerta.

**Por qué importa.** Si el postmortem busca culpables, la gente oculta información y el sistema no mejora. Si alguien pudo borrar producción con un comando, el problema es que el comando lo permitiera sin confirmación ni revisión. Las acciones del postmortem deben atacar la **clase** de problema (validación, guardarraíles, alertas), no solo el caso. Los runbooks reducen el tiempo de recuperación y permiten que alguien que no conoce el servicio actúe a las 3 de la mañana; un runbook que nadie ha probado suele estar desactualizado.

**Cómo reconocerlo en el código.** Carpetas `docs/postmortems/` o `runbooks/`, alertas con `runbook_url`, acciones de postmortem enlazadas como tickets. Señal de alarma: postmortems con la acción "tener más cuidado" o "formar a X".

**Lo que te preguntan.**
- *¿Qué hace bueno a un postmortem?* Cronología precisa, impacto cuantificado, varias causas contribuyentes, nada de culpables y acciones concretas con dueño que eviten la clase de fallo.
- *¿Has escrito alguno?* Prepara uno real: qué pasó, qué hiciste, qué cambió después.

**Dónde estudiarlo.**
- [Postmortem Culture: Learning from Failure (Google SRE Book)](https://sre.google/sre-book/postmortem-culture/): el capítulo de referencia sobre postmortems sin culpables (gratis).
- [How to run a blameless postmortem (Atlassian)](https://www.atlassian.com/incident-management/postmortem/blameless): guía práctica con plantilla.
- [danluu/post-mortems (GitHub)](https://github.com/danluu/post-mortems): colección de postmortems públicos de empresas reales; leer diez enseña más que cualquier teoría.
- [Libros de Google SRE](https://sre.google/books/): la primera edición de *Site Reliability Engineering*, *The Site Reliability Workbook* y *Building Secure and Reliable Systems* se leen completos online (gratis); la segunda edición de *Site Reliability Engineering*, reescrita y con capítulos sobre nube e IA, es de pago. Índices gratuitos: [SRE Book](https://sre.google/sre-book/table-of-contents/), [Workbook](https://sre.google/workbook/table-of-contents/) y [Building Secure and Reliable Systems](https://google.github.io/building-secure-and-reliable-systems/raw/toc.html).
