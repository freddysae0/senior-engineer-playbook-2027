# Guía de estilo del playbook

Este documento fija cómo se escribe cada capítulo, para que todo el repositorio se lea igual.

## La tesis del playbook

En 2026-2027 la mayor parte del código la escribe un agente de IA. El trabajo del ingeniero es **saber leerlo, decidir y responder por él**: entender por qué existe cada pieza, elegir la arquitectura, detectar el bug que la IA no ve y defender la decisión en una revisión o una entrevista. Cada tema se explica desde ahí: qué tienes que entender para controlar lo que se construye, no cómo teclearlo de memoria.

## Idioma y tono

- Español neutro, frases cortas, tuteo. Los términos técnicos se quedan en inglés cuando así se usan en el trabajo (*pull request*, *rate limiting*, *design tokens*), con su traducción la primera vez si ayuda.
- Nada de relleno ni frases de marketing ("en el mundo actual", "es crucial", "sumérgete"). Si una frase se puede quitar sin perder información, se quita.
- Resúmenes con palabras propias. No copies párrafos de las fuentes.

## Formato de cada tema

```markdown
### Nombre del tema `Junior` | `Mid` | `Senior`

**Qué es.** 2-4 frases que lo definan con precisión.

**Por qué importa.** Cuándo aparece en el trabajo real y qué decisión te permite tomar. Si hay un trade-off, dilo.

**Cómo reconocerlo en el código.** (cuando aplique) Qué señales ves al leer un repositorio que te indican que esto está ahí, o que falta.

**Lo que te preguntan.** 1-3 preguntas típicas de entrevista con la idea de la respuesta.

**Dónde estudiarlo.**
- [Título](url): una línea de qué tiene y por qué ese recurso.
```

- Etiqueta de nivel: `Junior` (lo mínimo para entrar), `Mid` (para trabajar solo), `Senior` (para decidir y enseñar).
- Un fragmento de código corto solo si ayuda a *leer* (máximo ~15 líneas).

## Enlaces

- **Solo enlaces que hayas comprobado** que existen y dicen lo que afirmas. Nunca inventes una URL.
- Prioridad: documentación oficial y especificaciones, autores de referencia (Martin Fowler, libros canónicos), cursos gratis de calidad (MIT OCW, freeCodeCamp, roadmap.sh), artículos de ingeniería de empresas (blogs de Stripe, Netflix, Uber...), vídeos de charlas conocidas.
- Libros: enlaza a la página del editor o del autor.
- Marca con `(gratis)` o `(de pago)` cuando no sea obvio.

## Estructura de cada carpeta

- `README.md` de la carpeta: introducción de 1 párrafo, índice de los archivos y un "si solo tienes una semana, estudia esto".
- Archivos numerados `01-tema.md`, `02-tema.md`...
- Al final de cada carpeta, una sección **Autoevaluación**: 8-15 preguntas para comprobar que lo dominas.
