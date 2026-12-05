# 00 · Mentalidad: programar sin teclear

Antes del temario, el porqué. Este capítulo explica la idea que ordena todo el playbook y cómo usarlo.

## La tesis

En 2026 la mayor parte del código nuevo la escribe un agente de IA. Eso no hace inútil al ingeniero; cambia dónde está su valor.

Escribir una función de memoria ya no es lo difícil. Lo difícil es:

1. **Saber qué hay que construir** y partirlo en piezas que se puedan verificar.
2. **Elegir cómo**: qué arquitectura, qué base de datos, qué se hace síncrono y qué va a una cola, dónde va la validación.
3. **Leer lo que se ha escrito**, tuyo, de un compañero o de un agente, y ver lo que está mal antes de que llegue a producción.
4. **Responder por ello**: explicar en una revisión, en un incidente o en una entrevista por qué el sistema es así y qué pasaría si fuera de otra manera.

En una empresa pequeña puedes avanzar a base de prueba y error. En una empresa grande, con miles de usuarios, dinero de por medio y diez equipos tocando el mismo sistema, **tienes que tener el control de lo que haces y saber por qué lo haces**. Nadie va a aprobar tu PR porque "la IA dijo que funcionaba".

Por eso este playbook no enseña a programar. Enseña a **entender**: a leer código, a reconocer arquitecturas, a conocer los modos de trabajo (DDD, TDD, Spec-Driven Development...) y a tomar decisiones técnicas que puedas defender.

## Lo que cambia y lo que no

| Pierde peso | Gana peso |
| --- | --- |
| Recordar la sintaxis y las APIs de memoria | Leer rápido código que no escribiste |
| Escribir *boilerplate* | Revisar, detectar errores sutiles y pedir cambios con argumentos |
| Velocidad tecleando | Partir un problema y escribir especificaciones claras |
| Conocer un framework concreto | Conocer los patrones que hay debajo de todos los frameworks |
| Trabajar solo en tu tarea | Comunicar decisiones por escrito (design docs, ADRs, PRs) |
| | Saber verificar: tests, observabilidad, depuración en producción |
| | Seguridad: lo que un agente puede romper o filtrar |

Lo que **no** cambia: los fundamentos. Un agente que no sabe por qué una consulta en bucle es lenta te escribirá un N+1, y si tú tampoco lo sabes, lo aprobarás.

## El bucle de trabajo de un ingeniero en 2027

```
Entender el problema ─► Especificar ─► Delegar en el agente ─► Leer y verificar ─► Decidir y responder
        ▲                                                                                 │
        └──────────────────────── aprender de producción (logs, métricas, incidentes) ◄───┘
```

Cada capítulo del playbook alimenta una parte de este bucle:

- **Entender y especificar**: [04 Arquitectura](../04-arquitectura/), [05 Metodologías](../05-metodologias/), [06 System design](../06-system-design/).
- **Delegar**: [08 Ingeniería con IA](../08-ingenieria-con-ia/).
- **Leer y verificar**: [01 Leer código](../01-leer-codigo/) (el capítulo más importante), [09 Calidad, operaciones y seguridad](../09-calidad-operaciones-seguridad/).
- **La base para todo lo anterior**: [02 Fundamentos](../02-fundamentos/), [03 Backend](../03-backend/), [07 Frontend y design systems](../07-frontend-y-design-systems/).
- **Demostrarlo**: [10 Carrera y entrevistas](../10-carrera-y-entrevistas/).

## Cómo usar este playbook

- **No lo leas de corrido.** Empieza por la [ruta de estudio](01-ruta-de-estudio.md) y salta a lo que te falte.
- **Cada tema tiene el mismo formato**: qué es, por qué importa, cómo reconocerlo en el código, lo que te preguntan en una entrevista y dónde estudiarlo. Si solo tienes cinco minutos, lee "Qué es" y "Lo que te preguntan".
- **Las etiquetas de nivel** te dicen qué es imprescindible: `Junior` para entrar, `Mid` para trabajar solo, `Senior` para decidir y enseñar.
- **Cada capítulo acaba con una autoevaluación.** Si no puedes responder a una pregunta en voz alta en dos minutos, vuelve a ese tema.
- **Practica leyendo, no solo estudiando.** Por cada hora de teoría, dedica otra a leer un repositorio real con lo que acabas de aprender en la cabeza.

## Una advertencia honesta

"Ya no necesitas escribir código" es verdad a medias. Necesitas escribir **mucho menos**, pero para leer bien tienes que haber escrito algo. Si estás empezando, escribe a mano los ejercicios de los capítulos de fundamentos y backend, aunque luego en el trabajo delegues. La IA multiplica lo que sabes; si sabes cero, multiplica cero.
