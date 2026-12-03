# Repaso para el recuperatorio: explicar, practicar y comprobar

Este material está enfocado en los tres temas que acabamos de detectar para reforzar: **tabla de verdad a expresión**, **leyes de De Morgan** e **IP, SP, call y ret**. No reemplaza los resúmenes completos ni asegura qué preguntas tomará el profesor.

## Cómo usar el método Feynman

1. **Leé y entendé:** empezá por la explicación simple y el ejemplo.
2. **Explicalo con tus palabras:** imaginá que se lo contás a alguien que no cursó la materia. Podés hacerlo en voz alta, sin mirar.
3. **Detectá lo que falta:** si no podés explicar un paso o una palabra, volvé solo a esa parte.
4. **Practicá sin mirar:** resolvé los ejercicios del final y recién después compará con las respuestas.

Una forma de saber si entendiste es poder contestar **por qué** hiciste cada paso, no solamente recordar el resultado.

## 1. De una tabla de verdad a una expresión

### La idea en palabras simples

Una tabla de verdad muestra qué salida Z corresponde a cada combinación de entradas. Vamos a construir una expresión que dé 1 **exactamente en las filas donde la tabla pide 1**.

Para eso fabricamos un producto AND para cada fila con salida 1. Después unimos esos productos con OR. A este método se lo llama **suma de productos**.

- AND se escribe con `·`: da 1 cuando todos sus términos valen 1.
- OR se escribe con `+`: da 1 cuando al menos uno de sus términos vale 1.
- La negación se escribe con `'`: si A vale 0, entonces A' vale 1; si A vale 1, A' vale 0.

### La receta

1. Buscá las filas donde **Z = 1**.
2. En cada una, escribí las entradas unidas con **AND (`·`)**:
   - Si la entrada vale **0**, escribila negada.
   - Si vale **1**, escribila sin negar.
3. Uní los productos de las distintas filas con **OR (`+`)**.
4. Comprobá: cada producto debe dar 1 en la fila que lo generó. La expresión completa debe coincidir con toda la tabla.

¿Por qué se niega el 0? Porque queremos que todos los factores del producto valgan 1 en esa fila. Si A vale 0, entonces A' vale 1.

### Ejemplo resuelto

| A | B | C | Z |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 0 |

Las filas con Z = 1 son `001` y `110`:

- `001`: A y B valen 0, C vale 1 → **A'·B'·C**.
- `110`: A y B valen 1, C vale 0 → **A·B·C'**.

Unimos ambos productos: **Z = A'·B'·C + A·B·C'**.

Comprobación en `110`: el primer producto vale 0 y el segundo vale 1; por lo tanto Z = 1. En `111`, ambos productos valen 0; Z = 0, como pide la tabla.

**Error frecuente:** poner `+` entre variables de una misma fila. En este método, dentro de cada producto usamos `·`; usamos `+` para unir productos de distintas filas.

### Explicalo vos

¿Por qué una variable que vale 0 se escribe negada? ¿Qué representa cada producto? ¿Qué operación une los productos?

## 2. Leyes de De Morgan

### La idea en palabras simples

Una negación puede afectar a una expresión entera. Para llevarla hacia adentro con De Morgan, negamos cada parte y cambiamos la operación que las une:

- Negación de AND → OR: **(A·B)' = A' + B'**.
- Negación de OR → AND: **(A+B)' = A'·B'**.

Pensá en el paréntesis como un paquete: antes de abrirlo, identificá qué operación une sus partes. Si una parte ya estaba negada, hay que conservar esa negación y aplicar la nueva.

### Doble negación

Negar dos veces devuelve el valor original: **(B')' = B**. Si B era 0, B' es 1 y al negarlo de nuevo obtenemos 0.

### Ejemplo resuelto por capas

Simplifiquemos **Z = (A + B')' + A'·B'**.

1. La negación exterior afecta a `A + B'`. Por De Morgan, la suma pasa a producto y negamos cada parte:
   **Z = A'·(B')' + A'·B'**.
2. Cancelamos la doble negación:
   **Z = A'·B + A'·B'**.
3. Sacamos A' como factor común:
   **Z = A'·(B + B')**.
4. Por complemento, `B + B' = 1`; y por elemento neutro, `A'·1 = A'`:
   **Z = A'**.

En el paso 3, B y B' **no son el mismo factor**: una variable está negada y la otra no. A' sí aparece igual en ambos términos.

### Paréntesis: por qué importan

**A'·(B' + C')** no significa lo mismo que **A'·B' + C'**. En la primera, A' multiplica a toda la suma; en la segunda, el término C' queda fuera de ese producto. Para comprobar si dos expresiones son diferentes, alcanza con encontrar una combinación de entradas que produzca resultados distintos.

### Explicalo vos

¿Qué cambia al aplicar De Morgan a una OR? ¿Qué ocurre si negás una variable que ya estaba negada? ¿Por qué no conviene borrar los paréntesis sin revisar?

## 3. IP, SP y llamadas a funciones

### IP: por dónde continúa el programa

El **IP** (puntero de instrucción) guarda la **dirección de la próxima instrucción**. Es como un señalador que indica dónde seguir leyendo un programa. No guarda la instrucción completa ni señala la pila.

### SP: dónde está la parte superior de la pila

La **pila** es una zona de memoria usada, entre otras cosas, para guardar direcciones de retorno. El **SP** (puntero de pila) guarda la dirección de su **parte superior**. No es el puntero base ni contiene toda la pila.

### call y ret: ir a una función y volver

En los ejemplos x86 que trabajamos:

- **call** guarda en la pila la dirección de retorno y dirige la ejecución a la función. El SP se ajusta al guardar esa dirección.
- **ret** recupera de la pila la dirección de retorno, actualiza el IP para continuar allí y ajusta el SP.

`call` no significa «sumar»: llama a una función, que puede realizar distintas tareas. La dirección de retorno apunta a la instrucción **posterior al call**.

### Ejemplo inventado

Un programa llama a una función ubicada en la dirección **600**. La instrucción siguiente al call está en la dirección **220**.

1. `call` guarda **220 en la pila** como dirección de retorno.
2. El IP pasa a **600** para ejecutar la función.
3. Cuando la función termina, `ret` recupera **220** de la pila y la ejecución continúa allí.

```text
Función: 600       <- adónde vamos
Retorno: 220       <- adónde volvemos
Pila               <- dónde se guarda el retorno
SP                 <- señala la parte superior de la pila
```

**No confundas** la dirección de la función (600) con la dirección de retorno (220), ni la dirección de retorno con el lugar de la pila donde se guarda.

### Explicalo vos

¿Qué guarda el IP? ¿Qué señala el SP? Cuando una función termina, ¿por qué necesitamos guardar una dirección de retorno y de dónde la recupera ret?

## 4. Práctica sin mirar

Intentá resolver cada punto sin consultar el desarrollo. Si algo no sale, anotá en qué paso te trabaste, repasá esa parte y volvé a intentarlo.

### Ejercicio 1 — Tabla a expresión

Obtené Z con suma de productos:

| A | B | Z |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

### Ejercicio 2 — De Morgan y simplificación

Aplicá De Morgan y simplificá: **Z = (A·B)' · A**. Mostrá los pasos.

### Ejercicio 3 — Una llamada a función

La función comienza en la dirección **700** y la instrucción posterior al call está en la dirección **240**.

1. ¿A qué dirección pasa el IP para ejecutar la función?
2. ¿Qué dirección se guarda para volver y dónde se guarda?
3. ¿Qué hace ret cuando termina la función?

## 5. Respuestas para comprobar

**1.** Las filas con Z = 1 son `01` y `10`: **Z = A'·B + A·B'**. Cada producto representa una fila y se unen con OR.

**2.** `(A·B)'·A = (A' + B')·A = A·A' + A·B' = 0 + A·B' = A·B'`. Se usaron De Morgan, distributiva, complemento y elemento neutro.

**3.** El IP pasa a **700** para ejecutar la función. `call` guarda **240 en la pila** como dirección de retorno. `ret` recupera esa dirección y continúa en **240**, después del llamado.

## Una última comprobación

Cerrá el PDF y explicá cada tema en voz alta en dos o tres frases. Después resolvé un ejercicio distinto. Si te trabás, no hace falta memorizar todo de nuevo: volvé al paso puntual, intentá explicarlo con palabras simples y practicá otra variante.
