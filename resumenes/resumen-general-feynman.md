# Resumen general para los dos parciales

## Cómo usar este resumen

La idea del método Feynman es poder **explicar con palabras sencillas por qué sucede cada cosa**, no solo recordar una definición. Para cada tema:

1. Leé la idea y el ejemplo.
2. Tapá el texto e intentá explicarlo con tus palabras.
3. Si algo no sale, volvé al paso que te confundió.
4. Probá otro ejercicio y comprobá el resultado.

Este documento resume lo que trabajamos: no garantiza cuáles serán los puntos del recuperatorio ni reemplaza el material completo. Incluye temas prioritarios que elegiste —Boole para el primero y teoría para el segundo— y otros que practicamos para ampliar el repaso.

# Primer parcial

## 1. Bits, compuertas y lectura de circuitos

Un **bit** puede representar uno de dos estados, 0 o 1. Un **byte contiene 8 bits**. En lógica, las compuertas reciben entradas y producen una salida:

- **NOT:** invierte una entrada. Si A = 0, A' = 1; si A = 1, A' = 0.
- **AND**, escrita `A·B`: para dos entradas, da 1 solo cuando ambas son 1.
- **OR**, escrita `A+B`: da 1 si al menos una entrada es 1.
- **XOR:** con dos entradas, da 1 cuando son diferentes.
- **NAND** es AND negada; **NOR** es OR negada. XNOR, con dos entradas, da 1 cuando son iguales.

| A | B | A·B | A+B | A XOR B |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

En álgebra de Boole, `+` representa OR: **1 + 1 = 1**, no 2. Los paréntesis y las negaciones importan. Por ejemplo, si A y B entran en una OR y su salida entra en una AND con C, escribimos **Z = (A+B)·C**.

## 2. Tablas de verdad y síntesis

Una tabla muestra la salida para cada combinación posible de entradas. Con **n entradas hay 2ⁿ filas**: tres entradas necesitan 8 filas; cuatro necesitan 16. Para no saltear una combinación, se pueden listar como números binarios desde `000` hasta `111`.

Para pasar de un circuito a una tabla: identificá las entradas, seguí cada compuerta y, si hace falta, agregá columnas intermedias. Para pasar de una expresión a una tabla, respetá el orden: paréntesis, negaciones, AND y OR.

### Tabla a expresión: suma de productos

Queremos construir una expresión que dé 1 en las filas donde Z vale 1:

1. Elegimos esas filas.
2. Para cada fila, escribimos un producto AND: variable en 0 → negada; variable en 1 → sin negar.
3. Sumamos los productos usando OR (`+`).

Ejemplo: si Z vale 1 en las filas `A B = 01` y `10`, sus productos son **A'·B** y **A·B'**. Entonces **Z = A'·B + A·B'**. Cada producto vale 1 en su propia fila; el OR reúne las filas que deben dar 1.

Otra forma es el **producto de sumas**: se toman las filas donde Z = 0. En cada suma, las variables que valen 0 van sin negar y las que valen 1 van negadas; luego se multiplican esas sumas. Por ejemplo, para un único cero en `AB = 01`, el término es **(A + B')**. Las dos formas describen la misma tabla cuando se construyen correctamente.

## 3. Álgebra de Boole: fórmulas y aplicaciones

Simplificar es cambiar una expresión por otra que dé **el mismo resultado en todas las combinaciones**. En las fórmulas, `+` es OR, `·` es AND y `'` es negación.

### Fórmulas fundamentales

| Propiedad | Fórmulas |
|---|---|
| Identidad o elemento neutro | A + 0 = A; A·1 = A |
| Dominación | A + 1 = 1; A·0 = 0 |
| Idempotencia | A + A = A; A·A = A |
| Complemento | A + A' = 1; A·A' = 0 |
| Doble negación | (A')' = A |
| Conmutativa | A + B = B + A; A·B = B·A |
| Asociativa | (A+B)+C = A+(B+C); (A·B)·C = A·(B·C) |
| Distributiva | A·(B+C) = A·B + A·C; A+B·C = (A+B)·(A+C) |
| Absorción | A + A·B = A; A·(A+B) = A |
| De Morgan | (A·B)' = A' + B'; (A+B)' = A'·B' |

### Aplicación 1: factor común y complemento

Simplifiquemos **Z = A·B + A·B' + C**:

```text
Z = A·B + A·B' + C
Z = A·(B + B') + C    factor común A
Z = A·1 + C           complemento: B + B' = 1
Z = A + C             elemento neutro: A·1 = A
```

**Por qué:** B y B' no son el mismo factor; lo que se repite sin cambiar es A. No se elimina el término C que está fuera del paréntesis.

### Aplicación 2: distributiva y absorción

Simplifiquemos **Z = (A+C)·(B+C) + A·C**. Primero reordenamos los paréntesis y aplicamos `(X+Y)·(X+Z) = X+Y·Z`:

```text
Z = (C+A)·(C+B) + A·C
Z = C + A·B + A·C     distributiva
Z = C + A·B           absorción: C + A·C = C
```

No desaparece `A·B`: la absorción se aplicó solo a `C + A·C`. La equivalencia también puede comprobarse con una tabla de verdad.

### Aplicación 3: De Morgan y doble negación

Simplifiquemos **Z = (A+B')' + A'·B'**:

```text
Z = A'·(B')' + A'·B'   De Morgan
Z = A'·B + A'·B'       doble negación
Z = A'·(B+B')          factor común A'
Z = A'·1               complemento
Z = A'                 elemento neutro
```

La negación externa de `(A+B')'` afecta **a las dos partes**: A pasa a A' y B' pasa a B. La OR se convierte en AND.

### Cómo no perderse

- Identificá la operación exterior antes de abrir un paréntesis o aplicar De Morgan.
- Al buscar factor común, una variable y su negación **no son iguales**.
- Copiá los términos que aún no tocaste.
- Si dudás de una igualdad, buscá una combinación para comprobarla; un resultado distinto demuestra que no son equivalentes.

**Explicalo vos:** ¿por qué `B+B'` vale 1? ¿Qué le pasa a una OR cuando se niega toda la expresión? ¿Por qué `A'·(B'+C')` necesita paréntesis?

## 4. Sistemas de numeración y operaciones

- **Binario:** base 2, dígitos 0 y 1.
- **Octal:** base 8, dígitos de 0 a 7.
- **Decimal:** base 10, dígitos de 0 a 9.
- **Hexadecimal:** base 16. A = 10, B = 11, C = 12, D = 13, E = 14 y F = 15.

Para pasar a decimal, multiplicá cada cifra por la potencia de la base que corresponde a su posición. Ejemplo: **(35)₈ = 3·8¹ + 5·8⁰ = (29)₁₀**.

Para pasar un entero entre binario y octal agrupá los bits de **a tres desde la derecha**; para hexadecimal, de **a cuatro**. Si faltan bits en el último grupo, agregá ceros a la izquierda. Por ejemplo: **(101111)₂ = (57)₈ = (2F)₁₆ = (47)₁₀**.

### Suma binaria y acarreo

Las sumas básicas son `0+0=0`, `0+1=1`, `1+0=1` y `1+1=10`. En el último caso escribimos 0 y llevamos 1 a la columna siguiente. Si queda un acarreo después de la última columna y no hay una consigna de ancho fijo, se escribe a la izquierda:

```text
   101
 + 011
 -----
  1000
```

Comprobación: 5 + 3 = 8. En una operación de **ancho fijo** hay que respetar ese ancho y analizar si hubo desbordamiento; no siempre se incorpora el acarreo como un bit adicional.

### Complemento a dos y fracciones

Para representar un **positivo que entra en el rango** de complemento a dos de 16 bits, lo pasamos a binario y completamos con ceros a la izquierda. Por ejemplo: **+21 = 0000 0000 0001 0101**. El material completo también trata números con signo; en nuestra práctica elegimos positivos porque en tu parcial no tomaron negativos.

El profesor mencionó los **pasajes fraccionarios para el segundo parcial**. En binario, las posiciones después de la coma valen 1/2, 1/4, 1/8, etc. Por ejemplo, **(0,101)₂ = 1/2 + 1/8 = (0,625)₁₀**. Para pasar una fracción decimal a binario podemos multiplicar sucesivamente la parte fraccionaria por 2 y escribir las partes enteras en orden. Algunas fracciones no terminan y requieren una aproximación.

## 5. Otros circuitos combinacionales

- **Multiplexor o MUX:** el selector elige una de varias entradas; la salida toma el **valor** de la entrada elegida. El código del selector no es necesariamente el valor de salida.
- **Demultiplexor o DEMUX:** una entrada se dirige a una de varias salidas, elegida por el selector.
- **Codificador:** en el ejemplo simple con una sola entrada activa, entrega un código binario que identifica esa entrada.
- **Decodificador:** recibe un código y activa la salida correspondiente en el modelo que practicamos.
- **Comparador:** indica relaciones como A > B, A = B o A < B.
- **Medio sumador:** suma dos bits y entrega el bit de suma y el acarreo. Con 1+1, la suma es 0 y el acarreo 1. El **sumador completo** también recibe un acarreo de entrada.

# Segundo parcial

## 6. Lógica secuencial, clock y frecuencia

En un circuito **combinacional**, la salida depende de las entradas actuales. En uno **secuencial**, el comportamiento también puede depender del estado anterior: tiene memoria. Un flip-flop es un ejemplo de elemento que almacena un bit.

El **clock** es una señal periódica que ayuda a sincronizar el funcionamiento. Un flanco ascendente es el cambio de 0 a 1; uno descendente, de 1 a 0. El flanco es el **cambio**, no el nivel 0 o 1 por sí solo.

- **Frecuencia:** ciclos por segundo, medida en hertz (Hz).
- **Período:** tiempo de un ciclo, medido en segundos.

```text
frecuencia = cantidad de ciclos ÷ tiempo en segundos
período = 1 ÷ frecuencia
cantidad de ciclos = frecuencia × tiempo
```

Ejemplo: 12 ciclos en 3 segundos dan **12÷3 = 4 Hz**. Cada ciclo dura **1÷4 = 0,25 segundos**. Para comparar dos clocks, observados durante el mismo tiempo, el que completa más ciclos tiene mayor frecuencia. Una comparación por sí sola no permite calcular Hz si no sabemos cuánto dura el intervalo.

## 7. Flip-flops y diagramas temporales

En los ejercicios con flanco que practicamos, sin activar entradas especiales asíncronas, primero miramos **si ocurrió el flanco activo**. Si no ocurrió, Q conserva su estado; si ocurrió, aplicamos la regla según la entrada.

| Tipo | Comportamiento en el flanco activo |
|---|---|
| D | Q copia el valor de D. |
| T | T=0 conserva; T=1 invierte Q. |
| SR activo en 1 | S,R=00 conserva; 10 pone 1; 01 pone 0; 11 es prohibido. |
| JK | J,K=00 conserva; 10 pone 1; 01 pone 0; 11 invierte. |

Ejemplo: un D de flanco descendente tiene Q = 1 y D = 0. Si el clock **sube**, Q conserva 1; si después **baja** con D estable en 0, Q copia 0. La regla depende del tipo y del flanco indicado en la consigna.

También existen entradas especiales como **preset** y **clear**. Según el componente, pueden actuar de forma asíncrona, es decir, sin esperar el flanco del clock. Hay que revisar su polaridad y la tabla del dispositivo; no debemos aplicar ciegamente la regla de conservación si una de estas entradas está activa.

## 8. Registros y contadores

Un registro agrupa flip-flops para guardar varios bits. **Serie** significa que los bits se transfieren de a uno; **paralelo**, que varias líneas permiten transferirlos o leerlos simultáneamente.

| Registro | Entrada | Salida |
|---|---|---|
| SISO | Serie | Serie |
| SIPO | Serie | Paralelo |
| PISO | Paralelo | Serie |
| PIPO | Paralelo | Paralelo |

En un SIPO conectado `Entrada → Q1 → Q2 → Q3`, cada etapa recibe el valor que la etapa anterior tenía **antes del flanco**. Ejemplo: si el estado Q1 Q2 Q3 es `110` y entra 0, queda **`011`**. El bit que estaba en Q3 sale de esta cadena.

Un **contador** recorre una secuencia de estados. Un contador de 2 bits que recorre todos sus estados sigue `00 → 01 → 10 → 11 → 00`. Con n bits hay **hasta 2ⁿ estados posibles**; un contador puede usar menos. La construcción y la secuencia exactas dependen de cómo estén conectados los flip-flops y de las entradas de control.

## 9. Procesador, registros, buses y memoria

En una explicación simplificada, el procesador **busca** una instrucción en memoria, la **decodifica** y la **ejecuta**. La **ALU** realiza operaciones aritméticas y lógicas. Los **registros** almacenan valores o direcciones dentro del procesador.

Para acceder a memoria se distinguen:

- **Bus de direcciones:** indica dónde acceder.
- **Bus de datos:** transporta el valor leído o escrito.
- **Bus de control:** lleva señales, como lectura o escritura.

Ejemplo: al escribir el valor **12** en la dirección **40**, el bus de direcciones lleva 40; el de datos lleva 12; el de control indica escritura.

Con **n líneas de dirección** se pueden representar hasta **2ⁿ direcciones distintas**. Si un sistema tiene 3 líneas y cada dirección identifica 1 byte, hay 8 direcciones y se pueden direccionar 8 bytes. La capacidad depende de cuánta información corresponda a cada dirección: no siempre debe suponerse sin aclararlo.

## 10. IP, SP, call y ret

- El **IP** guarda la dirección de la próxima instrucción; no guarda la instrucción completa.
- El **SP** señala la parte superior de la pila; no es la pila completa ni el puntero base.

En los ejemplos **x86** que trabajamos, `call` guarda la dirección de retorno en la pila y dirige la ejecución a una función. Al terminar, `ret` recupera la dirección guardada y continúa después del llamado. El SP se ajusta al guardar y recuperar esa dirección.

Ejemplo inventado: una función comienza en **350** y la instrucción siguiente al call está en **72**. `call` va a 350 y guarda **72 en la pila**. Al terminar, `ret` recupera 72 para continuar allí. **350 es el destino; 72 es el retorno; la pila es dónde se guarda el retorno.**

## 11. Arranque de la PC y assembly básico

En la explicación general que practicamos, al presionar el botón la placa madre recibe la señal y activa la fuente. El procesador comienza a ejecutar el **BIOS/UEFI**, firmware que inicializa y comprueba componentes mediante el **POST**. Después busca un medio de arranque e inicia el proceso de carga del sistema operativo. Es una explicación simplificada: los detalles dependen del equipo y del modo de arranque.

Vimos ejemplos básicos de assembly: `mov` copia un valor, `add` suma y `sub` resta. Tras `cmp`, el indicador ZF sirve para decisiones: **je** salta si los valores comparados son iguales y **jne** si son distintos, siempre que se interpreten los indicadores de esa comparación y no hayan sido modificados antes del salto.

## 12. Cómo seguir practicando

Los puntos que más necesitamos afianzar son **tabla a expresión**, **De Morgan y simplificación**, **flancos en diagramas** y la diferencia entre **IP/SP, call/ret y pila**. También conviene distinguir frecuencia, período y cantidad total de ciclos.

Probá explicar sin mirar uno de estos casos: ¿por qué un D no copia la entrada en un flanco que no es activo? ¿Qué dirección guarda call y dónde? ¿Por qué una fila `A=0, B=1` genera el producto `A'·B`? Si algo no sale, volvé al paso puntual y después probá una variante nueva.
