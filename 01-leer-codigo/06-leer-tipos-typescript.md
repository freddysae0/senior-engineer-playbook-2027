# 06 · Leer tipos (con TypeScript como ejemplo)

Los tipos son la parte del código que describe qué datos pueden existir y qué promesas hace cada función. Saber leerlos te permite entender una API sin abrir su implementación y detectar dónde alguien (o un agente) ha mentido al compilador para que deje de quejarse. TypeScript es el ejemplo principal porque es el lenguaje tipado más usado en web y porque su sistema de tipos tiene una trampa importante: desaparece al ejecutar.

Contexto a finales de 2026: TypeScript 7.0, con el compilador reescrito en Go, es estable desde julio de 2026 y compila del orden de 10 veces más rápido. El lenguaje es el mismo; lo que cambia es la velocidad del type checker y parte del ecosistema de herramientas que usaba la API interna del compilador. Además, las versiones actuales de Node pueden ejecutar archivos `.ts` quitando los tipos sin comprobarlos, lo que hace todavía más evidente que los tipos no existen en runtime.

---

### Leer un tipo: uniones, intersecciones, genéricos y utilitarios `Junior`

**Qué es.** Las piezas con las que se construyen casi todos los tipos que vas a leer: uniones (`A | B`, uno u otro), intersecciones (`A & B`, ambos a la vez), genéricos (`Result<T>`, un tipo con parámetro), tipos literales (`"pending" | "paid"`) y utilitarios estándar (`Partial`, `Pick`, `Omit`, `Record`, `ReturnType`, `Awaited`).

**Por qué importa.** La firma de una función es su contrato. `function find(id: string): Promise<User | undefined>` te dice, sin leer el cuerpo, que puede no encontrar nada y que es asíncrona. Si sabes leer `Omit<User, "password"> & { role: Role }` entiendes qué datos salen hacia el cliente. Los tipos complejos (condicionales, *mapped types*) aparecen en librerías; no necesitas escribirlos, pero sí descifrarlos.

**Cómo reconocerlo en el código.**
- Pasa el ratón por encima en el editor: el LSP te muestra el tipo resuelto. Para tipos enormes, crea un alias temporal y míralo.
- `type X = ...` frente a `interface X {...}`: casi intercambiables para objetos; `interface` permite *declaration merging*.
- Un `| undefined` o `| null` en el tipo de retorno es una obligación para quien llama.
- `unknown` significa "no sé qué es, compruébalo antes de usarlo"; `any` significa "desactiva el compilador aquí".

**Lo que te preguntan.**
- *"¿Diferencia entre `unknown` y `any`?"* → Con `unknown` el compilador te obliga a comprobar el tipo antes de usarlo; con `any` todo vale y el error aparece en runtime.
- *"¿Qué hace `Partial<User>` y cuándo es peligroso?"* → Hace opcionales todos los campos; es peligroso cuando se usa como tipo de entidad completa y luego se asume que los campos existen.

**Dónde estudiarlo.**
- [TypeScript Handbook: Everyday Types](https://www.typescriptlang.org/docs/handbook/2/everyday-types.html): uniones, alias, interfaces, literales y la aserción non-null (gratis).
- [TypeScript Handbook: Creating Types from Types](https://www.typescriptlang.org/docs/handbook/2/types-from-types.html): genéricos, `keyof`, tipos condicionales y *mapped types*, para descifrar tipos de librerías (gratis).
- [Total TypeScript Essentials](https://www.totaltypescript.com/books/total-typescript-essentials): libro completo, legible online (gratis).

---

### Narrowing: cómo el compilador acota un tipo `Junior`

**Qué es.** *Narrowing* es el proceso por el que TypeScript reduce un tipo amplio a uno más concreto según el flujo del código: tras `if (typeof x === "string")`, dentro del bloque `x` es `string`. Funciona con `typeof`, `instanceof`, `in`, comparaciones con literales, comprobaciones de `null`/`undefined` y *type guards* propios.

**Por qué importa.** Leer narrowing te dice en qué punto del código un valor es seguro de usar. Muchos bugs de null aparecen cuando alguien rompe el narrowing sin darse cuenta: lo comprueba en una función y lo usa en un callback asíncrono, o lo guarda en una variable mutable que puede cambiar entre la comprobación y el uso.

**Cómo reconocerlo en el código.**

```ts
function label(input: string | number | null) {
  if (input === null) return "—";          // aquí input: string | number
  if (typeof input === "number") {
    return input.toFixed(2);               // aquí input: number
  }
  return input.trim();                     // aquí input: string
}
```

Trampas: `if (value)` descarta también `0`, `""` y `false`; `typeof null === "object"`; el narrowing de una propiedad (`obj.user`) se pierde si llamas a una función entre la comprobación y el uso, porque el compilador no sabe si esa función la cambió.

**Lo que te preguntan.**
- *"¿Por qué `if (count)` puede ser un bug?"* → Porque `0` es falsy: el caso "cero elementos" se trata como "no hay dato". Hay que comparar con `undefined`/`null` explícitamente o usar `??`.

**Dónde estudiarlo.**
- [TypeScript Handbook: Narrowing](https://www.typescriptlang.org/docs/handbook/2/narrowing.html): todas las formas de narrowing, *type predicates* y exhaustividad (gratis).
- [TypeScript Playground](https://www.typescriptlang.org/play/): pega un fragmento y pasa el ratón por cada variable para ver su tipo en cada línea (gratis).

---

### Uniones discriminadas y exhaustividad con `never` `Mid`

**Qué es.** Una unión discriminada es una unión de objetos que comparten un campo literal (`kind`, `type`, `status`) que identifica cada variante. Al comprobar ese campo, TypeScript sabe qué otros campos existen. La exhaustividad con `never` hace que el compilador falle si añades una variante nueva y olvidas tratarla.

**Por qué importa.** Es la forma más legible y segura de modelar estados: un pedido `paid` tiene `paidAt`, uno `cancelled` tiene `reason`, y es imposible acceder a `paidAt` de un pedido cancelado. Cuando revisas un PR que añade un estado nuevo, la exhaustividad te dice en qué sitios hay que tratarlo. Si el código usa campos opcionales sueltos (`paidAt?: Date; reason?: string`), todas las combinaciones absurdas son posibles.

**Cómo reconocerlo en el código.**

```ts
type Payment =
  | { status: "pending" }
  | { status: "paid"; paidAt: Date }
  | { status: "failed"; error: string };

function describe(p: Payment): string {
  switch (p.status) {
    case "pending": return "Pendiente";
    case "paid":    return `Pagado el ${p.paidAt.toISOString()}`;
    case "failed":  return `Error: ${p.error}`;
    default: {
      const unreachable: never = p; // falla al compilar si falta un caso
      throw new Error(`Estado no tratado: ${JSON.stringify(unreachable)}`);
    }
  }
}
```

Señal de alarma en revisión: un `default:` que devuelve un valor genérico en un `switch` sobre una unión. Silencia el aviso del compilador cuando se añade una variante.

**Lo que te preguntan.**
- *"¿Cómo modelarías los estados de un pedido para que sea imposible un estado inválido?"* → Unión discriminada por `status` con los campos propios de cada estado, y `switch` exhaustivo con `never`.

**Dónde estudiarlo.**
- [TypeScript Handbook: Narrowing, exhaustividad](https://www.typescriptlang.org/docs/handbook/2/narrowing.html#exhaustiveness-checking): uniones discriminadas y el patrón con `never` (gratis).
- [typescript-eslint: switch-exhaustiveness-check](https://typescript-eslint.io/rules/switch-exhaustiveness-check/): regla de lint que exige tratar todos los casos de una unión (gratis).

---

### `as` frente a `satisfies` frente a type guards `Mid`

**Qué es.** Tres formas de relacionar un valor con un tipo que se leen parecido y significan cosas muy distintas:
- `valor as Tipo` es una **aserción**: le dices al compilador "confía en mí". No comprueba nada en runtime.
- `valor satisfies Tipo` (desde TS 4.9) **comprueba** que el valor cumple el tipo sin cambiar el tipo inferido, así no pierdes información.
- Un **type guard** (`function isUser(x: unknown): x is User`) es una función que comprueba de verdad en runtime y, si devuelve `true`, acota el tipo.

**Por qué importa.** `as` es la mentira más común en código TypeScript, y los agentes la usan mucho para quitar errores del compilador. Cada `as` es un punto donde la seguridad de tipos depende de que alguien tuviera razón. En revisión, un `as` sobre datos externos (`await res.json() as User`) es un hallazgo; un `satisfies` en un objeto de configuración es una buena práctica.

**Cómo reconocerlo en el código.**

```ts
const user = (await res.json()) as User;      // sin comprobar: puede ser cualquier cosa
const routes = { home: "/", user: "/u/:id" } satisfies Record<string, string>;
                                              // comprobado, y routes.home sigue siendo conocido
function isUser(x: unknown): x is User {      // comprobación real, pero escrita a mano:
  return typeof x === "object" && x !== null && "id" in x; // revisa que compruebe lo suficiente
}
```

Un type guard mal escrito es tan peligroso como un `as`: el compilador cree lo que diga el `x is User`. `as unknown as T` es una doble aserción para forzar tipos incompatibles; casi siempre esconde un error de diseño.

**Lo que te preguntan.**
- *"¿Diferencia entre `as` y `satisfies`?"* → `as` cambia el tipo sin comprobar; `satisfies` comprueba sin cambiar el tipo inferido. Para validar datos externos no sirve ninguno de los dos: hace falta validación en runtime.

**Dónde estudiarlo.**
- [TypeScript 4.9 release notes: satisfies](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html): explicación oficial del operador con ejemplos (gratis).
- [TypeScript Handbook: Narrowing, type predicates](https://www.typescriptlang.org/docs/handbook/2/narrowing.html): cómo escribir y leer funciones `x is T` (gratis).
- [Effective TypeScript](https://effectivetypescript.com/): libro y blog con capítulos sobre preferir declaraciones a aserciones y limitar `any` (libro de pago, blog gratis).

---

### Las vías de escape: `any`, `!`, `@ts-ignore` `Mid`

**Qué es.** Mecanismos que desactivan la comprobación de tipos en un punto: `any` (el valor puede ser cualquier cosa y contagia a lo que toca), el operador non-null `!` (`user!.name`, "te aseguro que no es null"), `@ts-ignore` y `@ts-expect-error` (ignorar el error de la línea siguiente) y la doble aserción `as unknown as T`.

**Por qué importa.** Cada vía de escape es una deuda: el compilador deja de protegerte justo donde alguien tenía dudas. `any` es especialmente dañino porque se propaga: una función que devuelve `any` hace que todo lo que se calcula con su resultado sea `any`. En código generado por IA es una señal fuerte de que el agente no entendió el tipo y forzó la compilación.

**Cómo reconocerlo en el código.**
- `rg -n ": any\b|as any|<any>|@ts-ignore|@ts-expect-error|!\.|!\)" src/`
- `!` después de `find`, `get` de un `Map`, `document.querySelector` o un acceso a array: el caso "no existe" es real y alguien decidió no tratarlo.
- `@ts-expect-error` es mejor que `@ts-ignore` porque falla si el error desaparece; aun así, debería llevar un comentario con el porqué.
- Revisa si el proyecto tiene `no-explicit-any` y `no-non-null-assertion` activas en lint, y si el PR las desactiva.

**Lo que te preguntan.**
- *"¿Cuándo es aceptable un `!`?"* → Cuando una invariante que el compilador no puede ver garantiza el valor (justo después de inicializarlo en el mismo ámbito), y mejor con un comentario. Si la invariante depende de datos externos, hay que comprobarlo y fallar con un error claro.

**Dónde estudiarlo.**
- [typescript-eslint: no-explicit-any](https://typescript-eslint.io/rules/no-explicit-any/): por qué limitar `any` y alternativas (gratis).
- [typescript-eslint: no-non-null-assertion](https://typescript-eslint.io/rules/no-non-null-assertion/): riesgos del operador `!` y cómo sustituirlo (gratis).

---

### Los tipos desaparecen en runtime: validar en el borde `Mid`

**Qué es.** TypeScript borra todos los tipos al compilar: en runtime solo queda JavaScript. Un `User` anotado no garantiza nada sobre lo que llega de una petición HTTP, una base de datos, un archivo, una variable de entorno o la respuesta de una API externa. La solución es validar los datos en el borde del sistema con un esquema que existe en runtime (zod, valibot, ajv con JSON Schema) y derivar el tipo de ese esquema.

**Por qué importa.** Es uno de los malentendidos más caros: el código "está tipado", así que nadie valida, y un campo `null` inesperado de un proveedor tumba un servicio. Con un esquema único tienes validación real y tipo estático sin duplicar la definición. En revisión, cualquier dato externo que entra sin pasar por un esquema es un hallazgo.

**Cómo reconocerlo en el código.**

```ts
import { z } from "zod";

const CreateOrder = z.object({
  productId: z.uuid(),                          // sintaxis de zod 4
  quantity: z.number().int().positive().max(100),
  coupon: z.string().optional(),
});
type CreateOrder = z.infer<typeof CreateOrder>; // el tipo sale del esquema

const parsed = CreateOrder.safeParse(req.body);
if (!parsed.success) return res.status(400).json(parsed.error.issues);
// a partir de aquí, parsed.data está validado de verdad
```

Bordes que revisar: `req.body`/`req.query`, `JSON.parse`, `res.json()` de `fetch`, `process.env`, mensajes de colas, `localStorage`, resultados de SQL crudo. Señal de alarma: `as` en cualquiera de ellos.

**Lo que te preguntan.**
- *"Si el proyecto está en TypeScript estricto, ¿por qué validar la entrada?"* → Porque los tipos no existen en runtime: el compilador confía en tus anotaciones, no comprueba lo que llega por la red. Validar en el borde convierte datos desconocidos en datos tipados de verdad.

**Dónde estudiarlo.**
- [Zod](https://zod.dev/): documentación oficial de la librería de validación más usada en TS, con inferencia de tipos (gratis).
- [Valibot](https://valibot.dev/): alternativa modular y más ligera, con la misma idea de esquema a tipo (gratis).
- [Node.js: TypeScript](https://nodejs.org/api/typescript.html): cómo ejecuta Node archivos `.ts` quitando los tipos sin comprobarlos; la prueba de que en runtime no queda nada (gratis).

---

### La configuración que cambia lo que significan los tipos `Senior`

**Qué es.** El mismo código TypeScript protege mucho o casi nada según `tsconfig.json`. `strict` activa un grupo de comprobaciones (entre ellas `strictNullChecks`, sin la cual `null` cabe en cualquier tipo, y `noImplicitAny`). Opciones como `noUncheckedIndexedAccess` hacen que `arr[i]` sea `T | undefined`, que es la verdad.

**Por qué importa.** Antes de juzgar los tipos de un repo, mira su configuración: sin `strictNullChecks`, un `User` puede ser `null` aunque el tipo no lo diga, y todo lo que leas sobre nulls cambia. Un PR que relaja el `tsconfig` cambia las garantías de todo el código, no solo del archivo tocado. Como senior decides qué nivel de rigor adopta el proyecto y cómo migrar hacia él.

**Cómo reconocerlo en el código.**
- `"strict": true` en el `tsconfig.json` raíz y que los `tsconfig` hijos no lo desactiven con `extends` + overrides.
- `"skipLibCheck"`, `"allowJs"`, `"checkJs"`: cuánto código entra sin comprobar.
- En monorepos, varios `tsconfig` con niveles distintos: el paquete viejo puede no ser estricto.
- En la migración a TypeScript 7, herramientas que dependían de la API interna del compilador pueden no funcionar todavía; revisa si el proyecto usa `tsc` de la versión 7 o sigue en 6.x por compatibilidad.

**Lo que te preguntan.**
- *"Heredas un proyecto TS sin `strict`. ¿Qué haces?"* → Activar las opciones de forma incremental (primero `noImplicitAny`, luego `strictNullChecks`), por paquete o carpeta, con el CI impidiendo que crezcan los errores, y priorizando los módulos con datos externos.

**Dónde estudiarlo.**
- [TSConfig Reference: strict](https://www.typescriptlang.org/tsconfig/#strict): qué opciones activa `strict` y qué hace cada una, incluida `noUncheckedIndexedAccess` en la misma referencia (gratis).
- [Announcing TypeScript 7.0 (Microsoft)](https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/): el anuncio oficial del compilador nativo, con el estado de compatibilidad (gratis).
- [typescript-go](https://github.com/microsoft/typescript-go): el repositorio del compilador nativo; útil para seguir qué partes de la API ya están disponibles (gratis).
