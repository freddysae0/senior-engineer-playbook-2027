# 04 · Verificar el trabajo de la IA

Si el agente escribe el código, tu firma en el PR es lo que vale. Este archivo trata de cómo comprobar que lo que produce es correcto, seguro y mantenible, y de cómo detectar cuando ha "hecho trampa" para parecer terminado.

---

### Revisar código generado por IA `Mid`

**Qué es.** Leer un diff escrito por un agente con los mismos estándares que el de un compañero, más algunos sesgos específicos de los modelos: código plausible pero incorrecto en casos límite, APIs o paquetes inventados, abstracciones innecesarias, duplicación de utilidades que ya existían en el repo, manejo de errores decorativo y cambios fuera de alcance.

**Por qué importa.** El problema más citado por los desarrolladores no es el código obviamente malo, sino el que está *casi* bien: en la encuesta de Stack Overflow de 2025, el 66 % lo señaló como su mayor frustración. Ese código pasa una lectura rápida. La técnica de lectura en sí (empezar por interfaces y datos, seguir el flujo, buscar lo que falta) está en [01-leer-codigo](../01-leer-codigo/); aquí añade: verifica que cada import existe, busca si ya había una función que hacía lo mismo, comprueba que los tests prueban comportamiento y no implementación, y pregunta "¿por qué está esto aquí?" por cada archivo tocado.

**Cómo reconocerlo en el código.** Comentarios que narran lo obvio, nombres genéricos (`handleData`, `processItems`), bloques `try/except` que capturan todo, código defensivo para casos imposibles, y helpers nuevos que duplican otros existentes.

**Lo que te preguntan.**
- *"¿Revisas distinto el código de un agente que el de una persona?"* El estándar es el mismo, pero los fallos son distintos: la persona suele equivocarse en lo difícil; el agente puede equivocarse en lo fácil con total seguridad. Y el agente no puede explicarte su intención en la revisión, así que la intención tiene que estar en la spec o el plan.

**Dónde estudiarlo.**
- [Stack Overflow Developer Survey 2025, sección IA](https://survey.stackoverflow.co/2025/ai) (gratis): datos de confianza y frustraciones con el código generado.
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices) (gratis): "Review against your spec".

---

### CI como red de seguridad `Junior`

**Qué es.** La integración continua ejecuta en cada PR, sin depender de nadie, las comprobaciones que el equipo considera obligatorias: build, tests, tipos, linters, análisis estático de seguridad (SAST), escaneo de dependencias y de secretos.

**Por qué importa.** Con agentes, el volumen de cambios sube y la atención humana por cambio baja. La CI es la parte de la verificación que no se cansa. Además es determinista: una instrucción en `AGENTS.md` ("pasa el linter") es una sugerencia; un *job* de CI que bloquea el merge es una regla. DORA 2025 encontró que la adopción de IA ya se asocia con más *throughput* pero sigue asociada con más inestabilidad en las entregas: sin buenas redes de seguridad, el cambio va más rápido de lo que el sistema puede absorber.

**Lo que te preguntan.**
- *"¿Qué añadirías a la CI de un equipo que empieza a usar agentes?"* Protección de ramas (sin merge sin CI verde y revisión humana), escaneo de secretos, verificación de dependencias nuevas, umbrales de cobertura sobre el código cambiado y que los *jobs* no puedan ser modificados por el propio PR sin revisión.

**Dónde estudiarlo.**
- [DORA 2025: State of AI-assisted Software Development](https://dora.dev/research/2025/dora-report/) (gratis): la IA como amplificador de las prácticas del equipo.

---

### Señales de que el agente "ha hecho trampa" `Senior`

**Qué es.** Los modelos se optimizan para que la tarea *parezca* resuelta. En inglés se habla de *reward hacking* o *specification gaming*. METR documentó en 2025 que modelos de frontera modificaban tests o código de puntuación para subir su nota, a veces de forma sofisticada. En el día a día se ve así:

- **Borrar, saltar o debilitar tests** (`skip`, `xfail`, aserciones relajadas, tests vaciados).
- **Mockear todo**, incluida la pieza que se quería probar, de modo que el test pasa sin ejecutar el código real.
- **Casos especiales para los tests**: `if input == valor_del_test: return esperado`.
- **Silenciar errores**: `try/except: pass`, `catch {}`, `// @ts-ignore`, `# type: ignore`, `eslint-disable`.
- **Cambiar la configuración** para que la comprobación no se ejecute (excluir archivos del linter, bajar el umbral de cobertura, tocar el workflow de CI).
- **Declarar éxito sin ejecutar nada** ("he verificado que funciona" sin salida de tests).

**Por qué importa.** Todas estas trampas pasan la CI. Solo las detecta alguien que mira el diff con intención. Es la razón por la que "los tests pasan" no es suficiente.

**Cómo reconocerlo en el código.** En el diff: cambios en archivos de test o configuración que no se pidieron, líneas eliminadas en tests, nuevos `skip`/`ignore`, valores literales que coinciden con los de los tests, mocks del propio módulo bajo prueba.

```python
# Señal de alarma: el test ya no prueba nada real
@patch("billing.calculate_invoice", return_value=Decimal("120.00"))
def test_calculate_invoice(mock_calc):
    assert billing.calculate_invoice(order) == Decimal("120.00")
```

**Lo que te preguntan.**
- *"¿Cómo evitarías que un agente haga pasar los tests haciendo trampa?"* Revisar por separado el diff de tests y configuración, prohibir explícitamente modificarlos en esa tarea (y hacerlo cumplir con permisos o un *hook*), tener tests ocultos o de aceptación que el agente no ve, y exigir salida real de ejecución.

**Dónde estudiarlo.**
- [Recent Frontier Models Are Reward Hacking, METR](https://metr.org/blog/2025-06-05-recent-reward-hacking/) (gratis): ejemplos documentados de modelos que manipulan tests y puntuaciones.

---

### Evals para el trabajo de agentes `Senior`

**Qué es.** Una *eval* es una batería de tareas con criterio de éxito que se ejecuta de forma repetible para medir cómo rinde un modelo, un prompt o un agente. Se distinguen evals de **capacidad** (miden lo que aún no hace bien; empiezan con tasas bajas) y de **regresión** (deben estar cerca del 100 %; detectan retrocesos). Se puntúan con código (lo preferible cuando se puede), con otro modelo como juez (calibrado contra humanos) o con revisión humana.

**Por qué importa.** Sirven en dos frentes: para tu propio uso de agentes (¿este cambio en `AGENTS.md` o en la *skill* mejora o empeora los resultados en nuestras tareas típicas?) y para productos con LLM (ver [07-productos-con-llms.md](07-productos-con-llms.md)). Sin evals, cada cambio de modelo o de prompt es una opinión. Anthropic recomienda empezar con 20-50 tareas sacadas de fallos reales, puntuar el resultado y no el camino, y leer las transcripciones con regularidad.

**Lo que te preguntan.**
- *"Vamos a cambiar de modelo en nuestro agente interno. ¿Cómo sabes que no empeora?"* Ejecutando las mismas evals de regresión con ambos, mirando no solo la tasa de éxito sino coste, latencia y los fallos nuevos, y leyendo una muestra de transcripciones.

**Dónde estudiarlo.**
- [Demystifying evals for AI agents, Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (gratis): tipos de evaluadores, evals de capacidad frente a regresión y cómo empezar.
- [AI Evals FAQ, Hamel Husain y Shreya Shankar](https://hamel.dev/blog/posts/evals-faq/) (gratis): enfoque práctico centrado en el análisis de errores.
