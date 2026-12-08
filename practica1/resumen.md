# Elementos de Análisis Matemático — Primer parcial

**Fuente:** apunte *Análisis Matemático 2* (IFTS 11), los cuadernillos de conjuntos numéricos, teoría intuitiva de conjuntos, operaciones de conjuntos, conjunto de partes, los tres apuntes de ecuaciones (sustitución/igualación, reducción/determinantes, método gráfico) y el **TP N.º 1 «Practicamos para el primer parcial»**.

**Contenido:** Conjuntos numéricos → Operaciones y propiedades → Teoría de conjuntos → Operaciones entre conjuntos → Conjunto de partes, producto cartesiano e intervalos → Sistemas de ecuaciones (5 métodos) → Geometría y trigonometría → Funciones → Cuadráticas → Errores frecuentes → Chuleta → Apéndice del TP.

---

# 0. Qué entra en el primer parcial

> Esta sección se deduce del material y del TP N.º 1, que es la guía de lo que se evalúa. No es el examen literal, pero marca los temas y el formato.

- **Conjuntos numéricos:** reconocer a qué conjunto pertenece un número, y las relaciones de inclusión entre N, Z, Q, I y R.
- **Conjuntos:** definir por extensión y por comprensión, operar (unión, intersección, diferencia, complemento, diferencia simétrica) y **graficar siempre con Diagramas de Venn**.
- **Problemas con conjuntos:** los clásicos de encuesta ("60 prefieren pinturas, 45 esculturas, 20 ambas"). Se resuelven restando primero la intersección.
- **Intervalos:** pasar de intervalo a conjunto por comprensión y graficar en la recta numérica.
- **Producto cartesiano:** listar las parejas ordenadas y **graficarlas en el plano**.
- **Sistemas de ecuaciones:** resolver por los **cinco métodos** (sustitución, igualación, reducción, determinantes y gráfico) y resolver problemas de planteo.
- **Funciones:** concepto, dominio e imagen; función lineal (pendiente, ordenada al origen) y modelos lineales aplicados.
- **Cuadráticas:** ecuación de segundo grado, resolvente, discriminante, parábola y vértice.
- **Inecuaciones y valor absoluto:** resolver, expresar como intervalo y graficar. **Este tema salió en el parcial** (ver §6).

> **Patrón que se repite en el TP:** casi todos los puntos piden dos cosas, el cálculo **y** el gráfico (Venn, recta numérica o plano cartesiano). Si falta el gráfico, el ejercicio queda incompleto.

> **Aviso sobre las inecuaciones:** es el único tema del programa que **no está en los apuntes de la cátedra** que usé para armar este resumen. Lo agregué como **§6** con la matemática estándar y con el procedimiento que la profesora explicó al corregir el parcial. Si conseguís el archivo de inecuaciones del aula virtual, comparalo con esa sección.

---

# 1. Conjuntos numéricos

## 1.1 La idea general

Los matemáticos agrupan los números en **conjuntos** según qué operaciones se pueden hacer dentro de cada uno sin salirse. Cada conjunto nuevo **nació para resolver una limitación** del anterior. Ese es el hilo que ordena todo el tema:

| Conjunto | Símbolo | Nació porque… |
|---|---|---|
| Naturales | **N** | se necesitaba **contar** |
| Cardinales | **N₀** | se necesitaba contar el **cero** (la nada) |
| Enteros | **Z** | la **resta** no siempre daba un natural (5 − 20) |
| Racionales | **Q** | la **división** no siempre daba un entero |
| Irracionales | **I** | había números que **no se pueden escribir como fracción** |
| Reales | **R** | se necesitaba un conjunto **continuo**, representable en la recta |

## 1.2 N — Números naturales

- **N = {1, 2, 3, 4, 5, 6, 7, …}**
- Surgieron de la **necesidad de contar**.
- Tienen **infinitos** elementos.
- **Cada elemento tiene sucesor** (se obtiene **sumando 1**).
- **Todos, excepto el 1, tienen antecesor** (se obtiene **restando 1**).
- **Cerrado** respecto a la **suma** y a la **multiplicación** (sumar o multiplicar dos naturales siempre da otro natural).
- **No es cerrado** respecto a la **resta** ni a la **división**: 3 − 5 y 3 ÷ 5 no son naturales.

## 1.3 N₀ — Números cardinales

- **N₀ = {0, 1, 2, 3, 4, 5, 6, …}**
- Es el conjunto de los naturales **con el cero agregado**.
- Es el conjunto que se usa para contar **cuántos elementos** hay (el cardinal de un conjunto vive acá).

## 1.4 Z — Números enteros

- **Z = {…, −3, −2, −1, 0, 1, 2, 3, …}**
- Surgen para dar **solución general a la resta** cuando el sustraendo es mayor que el minuendo (5 − 20 = ¿?).
- La recta numérica **se extiende hacia la izquierda**: a cada natural le corresponde un **punto simétrico** a la izquierda del cero.
- **Punto simétrico:** el que está a **igual distancia del cero**, uno a cada lado.
- Tiene **tres subconjuntos**:
  - **Z⁻** = enteros negativos
  - **Z⁺** = enteros positivos
  - **Z₀⁺** = enteros positivos y el cero
- Por lo tanto: **Z = Z⁻ ∪ {0} ∪ Z⁺**
- **Cerrado** respecto a **suma, resta y multiplicación**. **No** respecto a la división (3 ÷ 7 no es entero).

## 1.5 Q — Números racionales

- **Q = {a/b tal que a y b ∈ Z, y b ≠ 0}**
- Surgen porque en Z **sólo se puede dividir si el dividendo es múltiplo del divisor**.
- Un racional **siempre se puede escribir como fracción**; su expresión decimal puede ser:
  - **entero:** 8/4 = 2
  - **decimal finito:** 88/25 = 3,52
  - **decimal periódico puro** (las cifras que se repiten arrancan en las décimas): 5/9 = 0,555… = 0,5̂
  - **decimal periódico mixto** (empiezan más adelante): 3,4156262… = 3,41562̂
- **Cada número racional tiene infinitas fracciones equivalentes** (1/2 = 2/4 = 50/100…).
- **Todo entero es racional**, porque 5 = 5/1.
- Se representan dividiendo cada intervalo de la recta en partes iguales.
- **Cerrado** respecto a suma, resta, multiplicación y **también división (excepto por 0)**.

## 1.6 I — Números irracionales

- **I = decimales infinitos NO periódicos**: tienen infinitas cifras decimales y **ningún patrón que se repita**.
- **No se pueden escribir como fracción** de dos enteros.
- Ejemplos: **√2 = 1,4142…**, **π = 3,14159…**, **∛5**, 0,1020030000400…
- **Ojo:** I es el **complementario** de Q dentro de los reales.
- **No confundir:** un decimal **periódico** (0,333…) **sí** es racional, porque se puede pasar a fracción. Los irracionales son los **no periódicos**.

## 1.7 R — Números reales

- **R = Q ∪ I**
- Está formado por:
  - los **racionales** (decimal finito, periódico puro o mixto)
  - los **enteros** positivos y negativos, más el cero
  - los **irracionales** (decimal infinito no periódico)
- **Todas las operaciones básicas se pueden hacer en R, con dos excepciones:**
  1. **No existe raíz de índice par de un número negativo** (√−4, ⁴√−16). Para eso existen los **complejos**.
  2. **No existe la división por cero.**
- **El infinito NO es un número real:** es una idea, algo que no termina. Se usa en los intervalos como **símbolo de "sin límite"**, no como extremo.
- **Cero dividido cualquier cosa (distinta de cero) = 0.**
- **A cada número real le corresponde un único punto de la recta, y a cada punto un único número real.** Por eso se llama **recta real**.

## 1.8 Cómo se anidan los conjuntos

```
N  ⊂  N₀  ⊂  Z  ⊂  Q  ⊂  R
                        ↑
                       I  ⊂  R
```

- **N ⊂ Z ⊂ Q ⊂ R**: todo natural es entero, todo entero es racional, todo racional es real.
- **I ⊂ R**, pero **I no está contenido en Q** (son complementarios dentro de R).
- **Ningún número es a la vez racional e irracional.**

### Ejemplos de clasificación

| Número | Conjunto más chico al que pertenece | ¿Es racional? |
|---|---|---|
| 7 | N | sí (7 = 7/1) |
| 0 | N₀ | sí |
| −4 | Z | sí |
| 3/5 | Q | sí |
| 0,333… | Q | sí (= 1/3) |
| √2 | I | no |
| π | I | no |
| −2,75 | Q | sí (= −11/4) |

---

# 2. Operaciones con números reales

## 2.1 Las dos operaciones básicas

Sobre R se definen **suma (+)** y **multiplicación (·)**. La suma y el producto de dos reales **siempre dan otro real**.

**La resta y la división no son operaciones nuevas:** son atajos.

- **a − b = a + (−b)** → restar es **sumar el opuesto**.
- **a : b = a · (1/b)** → dividir es **multiplicar por el inverso**.

## 2.2 Las seis propiedades

| N.º | Propiedad | Suma | Multiplicación |
|---|---|---|---|
| 1 | **Asociativa** | (a + b) + c = a + (b + c) | (a · b) · c = a · (b · c) |
| 2 | **Conmutativa** | a + b = b + a | a · b = b · a |
| 3 | **Distributiva** | (a + b) · c = a·c + b·c | c · (a + b) = c·a + c·b |
| 4 | **Elemento neutro** | a + 0 = a (neutro aditivo) | a · 1 = a (neutro multiplicativo) |
| 5 | **Elemento opuesto** | a + (−a) = 0 | — |
| 6 | **Elemento inverso** | — | a · (1/a) = 1 |

**Para qué sirve cada una en la práctica:**
- **Distributiva** es la que se usa para **sacar paréntesis** y para **sacar factor común**.
- **Conmutativa** permite **cambiar el orden** de los sumandos (no el de una resta).
- **Asociativa** permite **agrupar** de otra manera para simplificar.

## 2.3 El cero

- Los griegos y romanos **no tuvieron el número cero**: no contaban "la nada".
- Nació en la **India**; la palabra viene del sánscrito **"shunya" = vacío**.
- **Brahmagupta** fue quien lo trató como un **número** (no como un marcador de posición) y dio reglas para operar con él.
- **Regla clave:** **a · b = 0 → a = 0 ó b = 0.** Un producto es cero **sólo si alguno de los factores es cero**.
- **Casos prohibidos:**
  - **a/0 = indefinido** (no existe)
  - **0/0 = indeterminado** (no tiene un valor único)
  - **0/a = 0** (con a ≠ 0)

## 2.4 Potenciación

**Potenciación** = multiplicar un número por sí mismo cierta cantidad de veces.

- **aⁿ = a · a · a · … · a** (n veces). En **aⁿ**, **a** es la **base** y **n** el **exponente**.
- **Por qué se dice "al cuadrado" y "al cubo":** viene de la geometría griega. Un cuadrado de lado 3 tiene área 3² = 9; un cubo de arista 2 tiene volumen 2³ = 8.

### Consideraciones (¡ojo con los signos!)

1. **Base con exponente par → potencia siempre positiva.** (−3)² = +9
2. **Exponente impar → la potencia conserva el signo de la base.** (−3)³ = −27
3. **La potenciación NO es distributiva** sobre la suma o la resta: **(a ± b)ⁿ ≠ aⁿ ± bⁿ**

> **Error típico:** (a + b)² **no** es a² + b². Hay que desarrollar: a² + 2ab + b².

### Las siete propiedades

| N.º | Propiedad | Fórmula |
|---|---|---|
| 1 | Exponente cero | a⁰ = 1 (con a ≠ 0) |
| 2 | Exponente entero negativo | a⁻ⁿ = 1/aⁿ |
| 3 | Multiplicación de igual base | aⁿ · aᵐ = aⁿ⁺ᵐ |
| 4 | División de igual base | aⁿ / aᵐ = aⁿ⁻ᵐ |
| 5 | Potencia de una potencia | (aⁿ)ᵐ = aⁿ·ᵐ |
| 6 | Multiplicación de igual exponente | aⁿ · bⁿ = (a · b)ⁿ |
| 7 | División de igual exponente | aⁿ / bⁿ = (a/b)ⁿ |

**Simplificar** una expresión con exponentes = dejarla con **cada número una sola vez** y **todos los exponentes positivos**. Se asume que los denominadores **nunca son cero**.

## 2.5 Números primos, MCD y MCM

- **Número primo:** sus **únicos divisores son él mismo y la unidad** (1). Ejemplos: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29…
- **Compuesto:** tiene más divisores. El 18 es compuesto (1, 2, 3, 6, 9, 18).
- **Criba de Eratóstenes:** se tachan los múltiplos de 2, después los de 3, después los de 5… Los que **sobreviven** son los primos.
- **Para saber si un número es primo:** se divide por 2, 3, 5… hasta encontrar una **división exacta** (→ compuesto) o hasta que **el cociente sea menor que el divisor** (→ primo).

### MCD — Máximo Común Divisor

- Es el **mayor** de los divisores comunes.
- **Procedimiento:** descomponer en factores primos y multiplicar **los factores que se repiten en TODAS** las descomposiciones, **con el MENOR exponente**.
- Si **no se repite ningún factor**, el **MCD = 1** y los números son **"primos entre sí"** (ej.: 18 y 25).

### MCM — Mínimo Común Múltiplo

- Es el **menor** de los múltiplos comunes.
- **Procedimiento:** multiplicar **los factores comunes Y los no comunes**, **con el MAYOR exponente**.
- Si los números son primos entre sí, **MCM = producto de ellos**.

### Ejemplo con 36, 60 y 72

```
36 = 2² · 3²
60 = 2² · 3 · 5
72 = 2³ · 3²
```

- Factores que se repiten en los tres: **2 y 3**, con los **menores** exponentes → **MCD = 2² · 3 = 12**
- Todos los factores (2, 3 y el 5), con los **mayores** exponentes → **MCM = 2³ · 3² · 5 = 360**

## 2.6 Radicación

- **Radicación** = operación **inversa** de la potenciación: dado el **índice** y el **radicando**, se busca la **raíz** (el número que elevado al índice da el radicando).
- Ejemplo: **∛8 = 2**, porque 2³ = 8.
- **Partes:** índice (arriba, chiquito), radical (el símbolo), radicando (el número de adentro), raíz (el resultado).

### Cinco consideraciones según el signo

| Radicando | Índice | Resultado | Ejemplo |
|---|---|---|---|
| = 0 | cualquiera | 0 | ∛0 = 0 |
| > 0 | **impar** | **positivo** | ∛64 = 4 |
| > 0 | **par** | **doble signo ±** | ⁴√16 = ±2 |
| < 0 | **impar** | **negativo** | ∛(−27) = −3 |
| < 0 | **par** | **no existe en R** (imaginaria) | √(−36) ∉ R |

### Cuatro propiedades

| N.º | Propiedad | Fórmula |
|---|---|---|
| 1 | Raíz de un producto | √(a · b) = √a · √b |
| 2 | Raíz de un cociente | √(a/b) = √a / √b |
| 3 | Potencia de una raíz | (ⁿ√a)ᵐ = ⁿ√(aᵐ) |
| 4 | Raíz de una raíz | ⁿ√(ᵐ√a) = ᵐ·ⁿ√a |

### De raíz a potencia fraccionaria

A veces conviene **pasar la raíz a potencia** y usar las propiedades de la potenciación:

**ⁿ√(aᵐ) = a^(m/n)**

- El **radicando** pasa a ser la **base**.
- El **exponente del radicando** pasa a ser el **numerador**.
- El **índice** pasa a ser el **denominador**.

## 2.7 Racionalización de denominadores

**Objetivo:** **sacar el radical del denominador** para poder entender/comparar el valor de la expresión.

### Con un término

Se multiplica **arriba y abajo por la misma raíz**:

```
5/√m  →  (5/√m) · (√m/√m)  =  5√m / m
```

### Con dos términos

Se multiplica por el **conjugado** del denominador (mismo par de términos, signo cambiado en el medio):

```
5/(√m + 3) · (√m − 3)/(√m − 3)  =  5(√m − 3) / (m − 9)
```

> Se usa **(a + b)(a − b) = a² − b²** para que desaparezca la raíz.

> **Advertencia:** este método **sólo aplica cuando hay raíces cuadradas**.

## 2.8 Notación científica

- Sirve para escribir números **muy grandes o muy chicos** sin contar ceros.
- **Forma general: a × 10ⁿ**, donde **1 ≤ a < 10** y **n** es un entero.
- **Si el número es ≥ 1** (grande) → el exponente es **≥ 0**.
- **Si el número está entre 0 y 1** (chico) → el exponente es **< 0**.
- **Ejemplos:**
  - Célula roja: 0,0065 mm = **6,5 × 10⁻³ mm**
  - Año luz: 10.000.000.000.000.000 m ≈ **1 × 10¹⁶ m**

> **Truco:** el exponente cuenta **cuántos lugares se corre la coma**. A la derecha → negativo; a la izquierda → positivo.

## 2.9 Polinomios

- **Expresión algebraica:** conjunto de letras y números unidos por signos aritméticos.
- **Polinomio:** caso especial donde las variables aparecen **siempre con exponente positivo y entero**.
- **Monomio:** un solo término. **Binomio:** dos. **Trinomio:** tres.
- **Grado:** el **mayor exponente** de la variable.

### Elementos de un polinomio

**P(x) = aₙxⁿ + aₙ₋₁xⁿ⁻¹ + … + a₂x² + a₁x + a₀**

- **Coeficientes (aᵢ):** los números que multiplican a cada potencia.
- **Coeficiente principal (aₙ):** el que acompaña a la **mayor potencia**.
- **Término independiente (a₀):** el que **no tiene variable**.
- **Variable (x).**
- **Exponentes:** en un polinomio **NO pueden ser negativos**.

### Suma y resta

- **Monomios semejantes:** tienen **la misma variable y el mismo grado**.
- Sólo se pueden sumar/restar **monomios semejantes**: se suman los coeficientes y se conserva la parte literal.
- **Procedimiento:** 1) ordenar de **mayor a menor** grado, dejando **huecos** para los términos ausentes; 2) sumar/restar los semejantes.

### Producto

- **Monomio × monomio:** se multiplican los **coeficientes** y se **suman los grados**. (3x²)·(4x) = 12x³
- **Polinomio × polinomio:** se multiplica **cada término del primero por todos los del segundo**, y después se agrupan los semejantes.

### Cociente

- **Monomio ÷ monomio:** se dividen los **coeficientes** y se **restan los grados**. El grado del dividendo debe ser **mayor o igual** que el del divisor.
- **Polinomio ÷ monomio:** se aplica **distributiva**, dividiendo término por término.

### Factorización

**Factorizar** = escribir la expresión como **producto de expresiones más simples**.

| Caso | Idea | Ejemplo |
|---|---|---|
| **Factor común** | sacar el factor que está en todos los términos | 48x⁴ + 32x³ + 36x = **4x**(12x³ + 8x² + 9) |
| **Trinomio cuadrado perfecto** | (a + b)² = a² + 2ab + b² | (4x + 3)² = 16x² + 24x + 9 |
| **Diferencia de cuadrados** | (a + b)(a − b) = a² − b² | (4 − x)(4 + x) = 16 − x² |

> El **trinomio cuadrado perfecto** y la **diferencia de cuadrados** son los dos casos que después reaparecen en la ecuación cuadrática.

---

# 3. Teoría intuitiva de conjuntos

## 3.1 Qué es un conjunto

- **Conjunto** = reunir o agrupar **personas, animales, plantas o cosas** para estudiar las relaciones entre ellos.
- La idea viene de la vida diaria: el conjunto de libros de una biblioteca, de árboles de un terreno, de zapatos de un negocio.
- **Se nombra siempre con una LETRA MAYÚSCULA.**
- **Sus elementos van entre llaves** y separados por comas: **A = {1, 2, 3}**

## 3.2 Dos formas de representarlo

| Forma | Cómo | Ejemplo |
|---|---|---|
| **Diagrama de Venn** | superficie limitada por una línea, con los elementos adentro | un círculo con 1, 2, 3 |
| **Entre llaves** | listando los elementos | A = {1, 2, 3} |

## 3.3 Dos formas de definir un conjunto

Un conjunto queda **perfectamente definido** si se conocen con exactitud sus elementos.

| Forma | Definición | Ejemplo |
|---|---|---|
| **Por extensión** (o enumeración) | se **nombran todos** los elementos | A = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9} |
| **Por comprensión** | se da un **enunciado o propiedad** que lo identifica, sin nombrar a ninguno | A = {x / x son números dígitos} |

**Equivalencias típicas:**

| Por comprensión | Por extensión |
|---|---|
| Números dígitos | {0, 1, 2, 3, 4, 5, 6, 7, 8, 9} |
| Números pares | {2, 4, 6, 8, 10, 12, …} |
| Múltiplos de 5 | {5, 10, 15, 20, 25, …} |

> **Consejo que aparece en todos los apuntes:** cuando un conjunto viene **por comprensión**, **primero pasalo a extensión**. Así ves todos los elementos y el ejercicio se resuelve solo.

## 3.4 Simbología

| Símbolo | Significa |
|---|---|
| **∈** | pertenece |
| **∉** | no pertenece |
| **/** | tal que |
| **∅** | conjunto vacío |
| **⊂** | subconjunto de |
| **∪** | unión |
| **∩** | intersección |
| **U** | conjunto universal |
| **<** | menor que |
| **>** | mayor que |
| **∧** | y |
| **∨** | o |
| **⊆** | incluido o igual |

---

# 4. Operaciones entre conjuntos

> Todas parten de **conjuntos dados** y producen **conjuntos nuevos**. En los Diagramas de Venn, **la zona pintada es el resultado**.

## 4.1 Unión (A ∪ B)

- **Definición:** conjunto formado por los elementos **comunes Y no comunes** de A y B. Es "todo junto".
- **En palabras:** los que están en A, **o** en B, **o** en los dos.

**Los tres casos gráficos:**

| Caso | Resultado |
|---|---|
| Tienen elementos en común | los dos círculos, con la parte compartida incluida |
| **No** tienen elementos en común (disjuntos) | dos círculos separados |
| Todos los elementos de A están en B | **A ∪ B = B** |

**Propiedades:**

1. A ∪ A = **A** (idempotencia)
2. A ∪ B = **B ∪ A** (conmutativa)
3. A ∪ (B ∪ C) = **(A ∪ B) ∪ C** (asociativa)
4. A ∪ ∅ = **A**
5. A ∪ U = **U**

## 4.2 Intersección (A ∩ B)

- **Definición:** conjunto formado por los elementos **comunes** de A y B. Es "lo que está en los dos a la vez".

**Los tres casos gráficos:**

| Caso | Resultado |
|---|---|
| Tienen elementos en común | la **zona del medio** (el "lente") |
| **No** tienen elementos en común | **A ∩ B = ∅** |
| Todos los elementos de A están en B | **A ∩ B = A** |

**Propiedades:**

1. A ∩ A = **A** — **idempotencia**
2. A ∩ B = **B ∩ A** — **conmutativa**
3. (A ∩ B) ∩ C = **A ∩ (B ∩ C)** — **asociativa**
4. A ∩ ∅ = **∅** — identidad
5. A ∩ U = **A** — identidad

> **Qué es la idempotencia:** hacer la operación **varias veces** da siempre **el mismo resultado** que hacerla **una sola vez**.

## 4.3 Diferencia (A − B)

- **Definición:** conjunto formado por los elementos **de A que NO pertenecen a B**.
- **En palabras:** "A, sacándole lo que tiene en común con B".
- **NO es conmutativa:** **A − B ≠ B − A**.

**Los cuatro casos gráficos:**

| Caso | Resultado |
|---|---|
| Tienen elementos en común | la parte de A **sin** el lente |
| **No** tienen elementos en común | **A − B = A** |
| Todos los elementos de A están en B | **A − B = ∅** |
| Todos los elementos de B están en A | la parte de A que queda afuera de B |

**Propiedades:**

1. **A − B ≠ B − A**
2. **A − B = A ∩ B'** (diferencia = intersección con el complemento)
3. A − ∅ = **A**
4. A − U = **∅**
5. ∅ − A = **∅**
6. A ∩ (B − C) = **(A ∩ B) − (A ∩ C)**

## 4.4 Complemento (Aᶜ)

- **Definición:** dado **A ∈ U**, el complemento de A son **los elementos de U que NO están en A**.
- **En palabras:** "todo lo que sobra del universo".
- **También se puede leer como:** Aᶜ = **U − A**.

**Propiedades:**

1. A ∪ Aᶜ = **U**
2. A ∩ Aᶜ = **∅**
3. Uᶜ = **∅**
4. ∅ᶜ = **U**
5. (Aᶜ)ᶜ = **A**

**Ejemplo:** U = {a, e, i, o, u}, A = {i, u} → **Aᶜ = {a, e, o}**

## 4.5 Diferencia simétrica (A Δ B)

- **Definición:** **A Δ B = (A ∪ B) − (A ∩ B)**.
- **En palabras:** "todo lo que está en uno **o** en el otro, pero **NO en los dos**". Es la unión **sacándole** la intersección.

**Los tres casos gráficos:**

| Caso | Resultado |
|---|---|
| Tienen elementos en común | los **dos lentes**, sin la parte del medio |
| **No** tienen elementos en común | **A ∪ B** (es todo) |
| Todos los elementos de A están en B | **B − A** |

**Propiedades:**

1. A Δ B = **B Δ A** (conmutativa)
2. (A Δ B) Δ C = **A Δ (B Δ C)** (asociativa)
3. A Δ A = **∅**
4. A Δ ∅ = **A**
5. A Δ U = **U − A**

## 4.6 Tabla comparativa de las cinco operaciones

| Operación | Símbolo | Se lee | Qué toma | ¿Conmutativa? |
|---|---|---|---|---|
| Unión | A ∪ B | "A unión B" | lo de A **o** lo de B | **sí** |
| Intersección | A ∩ B | "A intersección B" | lo de A **y** lo de B | **sí** |
| Diferencia | A − B | "A menos B" | lo de A **que no está** en B | **no** |
| Complemento | Aᶜ | "A complemento" | lo de **U** que no está en A | — |
| Diferencia simétrica | A Δ B | "A delta B" | lo de uno **o** el otro, **no ambos** | **sí** |

## 4.7 Problemas con conjuntos (los del TP)

**Esquema típico:** "60 personas prefieren pinturas; 45 esculturas; 20 ambas. ¿Cuántas visitaron la feria?"

**Procedimiento:**

1. **Dibujar dos círculos** que se cruzan, dentro de un rectángulo (el universo U).
2. **Poner primero la intersección:** los que prefieren **ambas** → 20.
3. **Restar** para obtener cada zona exclusiva:
   - Sólo pinturas = 60 − 20 = **40**
   - Sólo esculturas = 45 − 20 = **25**
4. **Sumar todas las zonas** para el total: 40 + 20 + 25 = **85**

**Las tres preguntas típicas:**

| Pregunta | Qué se calcula | Resultado del ejemplo |
|---|---|---|
| ¿Cuántos en total? | la **unión** (todas las zonas) | 40 + 20 + 25 = **85** |
| ¿Cuántos prefieren A pero no B? | **sólo A** (restar la intersección) | **40** |
| ¿Cuántos prefieren B pero no A? | **sólo B** (restar la intersección) | **25** |

> **Regla de oro:** **siempre se empieza por la intersección** y se va "de adentro hacia afuera". Si se suman directamente los datos del enunciado, la intersección se cuenta **dos veces**.

---

# 5. Conjunto de partes, producto cartesiano e intervalos

## 5.1 Subconjuntos

- **B es subconjunto de A (B ⊂ A)** si **todos** los elementos de B están en A.
- **Los subconjuntos de un conjunto A no pueden tener los mismos elementos entre sí**: cada uno tiene que tener **al menos un elemento distinto**.
- **Siempre son subconjuntos:**
  - el **conjunto vacío** ∅ (no tiene elementos, así que está contenido en cualquiera)
  - **el propio conjunto** A

## 5.2 Conjunto de partes (o conjunto potencia) — P(A)

- **Definición:** dado un conjunto A, **P(A) es el conjunto de TODOS los subconjuntos de A**.
- **P(A) = {X / X ⊂ A}**
- **X ∈ P(A) si y sólo si X ⊂ A**

**Ejemplo con A = {5, 1}:**

**P(A) = { ∅, {5}, {1}, {5, 1} }**

> **Ojo con la notación:** los elementos de P(A) son **conjuntos**, por eso van entre llaves **adentro** de las llaves grandes.

## 5.3 Cardinalidad

- **Cardinal de un conjunto:** el **número de elementos**. Se escribe **n(A)**.
- Ejemplo: A = {1, 2, 3} → **n(A) = 3**.

### Cardinal del conjunto de partes

**|P(A)| = 2ⁿ**, donde **n = n(A)**.

**Por qué:** cada elemento puede estar o no estar en un subconjunto (2 posibilidades), y son n elementos independientes → **2 · 2 · 2 … = 2ⁿ**.

**Ejemplos:**

| Conjunto | n | \|P(A)\| |
|---|---|---|
| A = {5, 1} | 2 | 2² = **4** |
| A = {1, 2, 3} | 3 | 2³ = **8** |
| A = {0, 2, 9} | 3 | 2³ = **8** |
| B = {1, 5} | 2 | 2² = **4** |
| C = {3, 4, 5, 6, 8} | 5 | 2⁵ = **32** |
| D = {a, l, e, r, o, s} | 6 | 2⁶ = **64** |

**P(A) completo para A = {1, 2, 3}:**

**P(A) = { ∅, {1}, {2}, {3}, {1,2}, {1,3}, {2,3}, {1,2,3} }**

> Contalos: vacío (1) + de un elemento (3) + de dos elementos (3) + el propio conjunto (1) = **8** = 2³.

## 5.4 Producto cartesiano

- **Definición:** **A × B = {(x, y) / x ∈ A y y ∈ B}**
- Son **todas las parejas ordenadas** donde el **primer** elemento sale de **A** y el **segundo** de **B**.
- **En palabras:** es una **multiplicación de conjuntos**, y el resultado son **puntos** (parejas).

**Ejemplo:** A = {1, 2, 3}, B = {2, 4, 6, 7}

**A × B = {(1,2), (1,4), (1,6), (1,7), (2,2), (2,4), (2,6), (2,7), (3,2), (3,4), (3,6), (3,7)}**

### Número de parejas

**n(A × B) = n(A) · n(B)**

- n(A) = 3 y n(B) = 4 → **3 × 4 = 12 parejas**.

### NO es conmutativo

**A × B ≠ B × A**

**B × A = {(2,1), (2,2), (2,3), (4,1), (4,2), (4,3), (6,1), (6,2), (6,3), (7,1), (7,2), (7,3)}**

> **Por qué son distintos:** en A × B el **primer** elemento sale de A; en B × A sale de B. La **pareja (1,2) no es la misma que (2,1)**. El **número** de parejas sí es el mismo (12), pero **los pares son otros**.

### Cómo se grafica

- Se arma una **tabla de valores** con las parejas (x, y).
- Se marcan como **puntos** en el plano cartesiano.
- Si A tiene 3 elementos y B tiene 4, aparecen **3 columnas de puntos × 4 filas** (una grilla de 12 puntos).

## 5.5 Intervalos

- **Los intervalos representan números REALES** (no naturales ni enteros: **reales**, o sea, todos los puntos de la recta).
- Se usan **corchetes [ ]** o **paréntesis ( )** para indicar si los extremos **están o no incluidos**.
  - **[1, 2]** → los extremos **están incluidos**
  - **(1, 2)** → los extremos **NO están incluidos**

### Los cuatro tipos

| Tipo | Notación | Incluye |
|---|---|---|
| **Cerrado** | [a, b] | los **dos** extremos |
| **Abierto** | (a, b) | **ningún** extremo |
| **Semiabierto a izquierda** | (a, b] | sólo **b** |
| **Semiabierto a derecha** | [a, b) | sólo **a** |

### Cómo pasar de desigualdad a intervalo

| Desigualdad | Intervalo |
|---|---|
| x ≥ 10 | **[10, ∞)** |
| x < −6 | **(−∞, −6)** |
| 5 < x < 15 | **(5, 15)** |
| −3 ≤ x < 2 | **[−3, 2)** |
| x ≤ 0 | **(−∞, 0]** |
| −3 ≤ x ≤ 12 | **[−3, 12]** |
| x > 7 | **(7, ∞)** |
| −8 < x < 0 | **(−8, 0)** |

> **Reglas de los extremos infinitos:** **∞ y −∞ SIEMPRE van con paréntesis**, nunca con corchete, porque **el infinito no es un número** y no se puede "incluir".
>
> **Regla de los signos:** **≤** y **≥** → **corchete** (incluye el extremo). **<** y **>** → **paréntesis** (no lo incluye).

### Cómo se grafican

- Se dibuja la **recta numérica**.
- **Extremo incluido** → **punto lleno** (●).
- **Extremo no incluido** → **punto hueco** (○).
- El intervalo **hacia el infinito** se marca con una **flecha** hacia ese lado.

---

# 6. Inecuaciones y valor absoluto

> **Fuente:** este tema está en los dos archivos de la cátedra, **«INECUACIONES Teoría»** (6 pp) y **«Inecuaciones»** (2 pp, con los dos ejemplos resueltos). Ojo: **el apunte de INECUACIONES Teoría tiene dos erratas de tipeo** en la tabla de intervalos —las marco más abajo en el §6.3— así que conviene estudiar de acá y usar el PDF sólo para repasar. Esta sección completa lo que dicen esos archivos con el procedimiento que la profesora explicó al corregir el parcial.

## 6.0 Qué entra de este tema (según la cátedra)

El archivo de teoría organiza el tema en cinco bloques. Sirve para saber **hasta dónde** puede llegar una pregunta:

1. **Introducción:** definición, tipos de inecuación (lineales, con valor absoluto) y representación gráfica en la recta.
2. **Resolución:** métodos para las lineales, resolución **con valor absoluto** y resolución de **sistemas de inecuaciones**.
3. **Propiedades:** suma, resta, multiplicación y división; transposición; multiplicar o dividir por una constante.
4. **Intervalos y notación:** definición, representación en la recta y notación (abierto, cerrado, semiabierto).
5. **Bibliografía y recursos.**

## 6.1 Qué es una inecuación

Una **inecuación** es una **desigualdad con incógnita**. En lugar de "=" tiene **<, >, ≤ o ≥**.

| | Ecuación | Inecuación |
|---|---|---|
| Ejemplo | 2x − 7 = 3 | 2x − 7 < 3 |
| La solución es… | **un valor** | **un conjunto de valores** |
| Se expresa como… | x = 5 | **un intervalo** |

- **La solución de una inecuación es un INTERVALO**, no un número.
- Por eso las inecuaciones y los intervalos son el mismo tema: **resolver una inecuación = encontrar su intervalo**.
- Y por eso se **grafican en la recta numérica**.

## 6.2 Cómo se resuelve

Se resuelve **igual que una ecuación**: se despeja la incógnita, se pasan los términos, se agrupan.

**Hay UNA sola diferencia, y es la que hace perder puntos:**

> ### ⚠️ Si multiplicás o dividís por un número NEGATIVO, el sentido de la desigualdad SE INVIERTE.

| Operación | Qué pasa con el signo | Ejemplo |
|---|---|---|
| Sumar o restar | **no cambia** | x + 3 < 7 → x < 4 |
| Multiplicar o dividir por **positivo** | **no cambia** | 2x < 8 → x < 4 |
| Multiplicar o dividir por **negativo** | **SE INVIERTE** | −2x < 8 → **x > −4** |

> **Truco para no olvidarlo:** el signo "se da vuelta" cuando le das vuelta el signo al número por el que dividís.

### Ejemplo paso a paso

**2x − 7 < 3**

```
2x − 7 < 3
2x < 3 + 7          (paso el −7 sumando)
2x < 10             (resuelvo)
x < 10/2            (divido por 2, positivo: NO cambia el signo)
x < 5

Solución:  (−∞, 5)
```

### Ejemplo con signo negativo

**−3x + 2 ≥ 11**

```
−3x ≥ 11 − 2
−3x ≥ 9
x ≤ 9/(−3)          (divido por −3: SE INVIERTE ≥ por ≤)
x ≤ −3

Solución:  (−∞, −3]
```

## 6.2.1 Las propiedades, como las enuncia la cátedra

El archivo de teoría las lista así. Son las que justifican **por qué** se puede pasar un término de un lado al otro:

| Propiedad | Enunciado | Para qué la usás |
|---|---|---|
| **Adición y sustracción** | Si a > b, entonces a + c > b + c | Pasar un término que suma al otro lado restando, **sin cambiar** el sentido |
| **Multiplicación y división** | Si a > b y c > **0**, entonces ac > bc · si c < **0**, entonces ac **<** bc | Acá está la **inversión del signo**: al multiplicar por negativo, el sentido se da vuelta |
| **Transitividad** | Si a > b y b > c, entonces a > c | Encadenar desigualdades (x > 5 y 5 > 2 → x > 2) |
| **Simetría** | Si a > b, entonces −a < −b | Cambiarle el signo a los dos lados **invierte** el sentido |
| **Reflexividad** | Todo número es igual a sí mismo | Propiedad de la igualdad, no de la desigualdad |

> **La propiedad de multiplicación es la importante.** Fijate que dice **«si c < 0, entonces ac < bc»**: cuando la constante es negativa, el sentido se da vuelta. Ahí está el origen de toda la regla del signo. No es una regla suelta para memorizar: es esta propiedad.

## 6.3 Qué tipo de intervalo da cada caso

| Desigualdad | Intervalo | Tipo | Gráfico |
|---|---|---|---|
| x < a | (−∞, a) | abierto | rayo a la izquierda, punto hueco |
| x ≤ a | (−∞, a] | semiabierto | rayo a la izquierda, punto lleno |
| x > a | (a, ∞) | abierto | rayo a la derecha, punto hueco |
| x ≥ a | [a, ∞) | semiabierto | rayo a la derecha, punto lleno |
| a < x < b | (a, b) | abierto | segmento, dos puntos huecos |
| a ≤ x ≤ b | [a, b] | **cerrado** | segmento, dos puntos llenos |
| a < x ≤ b | (a, b] | semiabierto | hueco a la izquierda, lleno a la derecha |
| a ≤ x < b | [a, b) | semiabierto | lleno a la izquierda, hueco a la derecha |

### La regla que dio la profesora

> **"Cuando es MENOR siempre me da un intervalo CERRADO en ambos lados, porque es un grupo de números, desde acá hasta acá. Cuando es MAYOR sí me tiende a infinito."**

Traducido a la práctica:

| Si la incógnita queda… | El resultado… | Ejemplo |
|---|---|---|
| **entre dos valores** (acotada) | es un intervalo **acotado**, los dos extremos finitos | −3 ≤ x ≤ 5 → [−3, 5] |
| **hacia afuera** (mayor que) | va **al infinito** | x > 7 → (7, ∞) |

> **El "menor" se queda adentro; el "mayor" se escapa para afuera.**

## 6.3.1 Los dos ejemplos resueltos del archivo «Inecuaciones»

Son los que están en el PDF de 2 páginas. Conviene tenerlos vistos porque **son el formato exacto** en que se resuelve en el parcial.

### Ejemplo 1 — sin cambio de signo

```
7x + 5 < 2x − 10
7x − 2x < −10 − 5
5x < −15
x < −15/5
x < −3
```

**Respuesta en la recta:** rayo hacia la izquierda desde el −3, con **punto hueco** (porque es `<`).

**Intervalo: (−∞, −3)**

### Ejemplo 2 — con cambio de signo (el importante)

```
3x ≥ 5x + 8
3x − 5x ≥ 8
−2x ≥ 8        ← acá aparece el coeficiente negativo
2x ≤ −8        ← al multiplicar por (−1), SE INVIERTE
x ≤ −8/2
x ≤ −4
```

**Intervalo: (−∞, −4]**

> **Cómo lo explica el archivo:** *«un coeficiente que esté multiplicando a una variable de signo negativo… primero se le debe cambiar el signo a ese coeficiente, entonces vamos a multiplicar en ambos lados de la desigualdad por (−1)».*
>
> O sea: cuando te queda **−2x ≥ 8**, multiplicás los dos lados por (−1). El −2x se vuelve 2x, el 8 se vuelve −8, **y el ≥ se vuelve ≤**. Ese es el paso que hay que hacer sí o sí.

## 6.3.2 ⚠️ Dos erratas en el PDF de teoría

El archivo «INECUACIONES Teoría» tiene **dos errores de tipeo** en su tabla de intervalos (páginas 5 y 6). Están identificados acá para que no estudies la errata:

**Errata 1 — el intervalo abierto.**

| En el PDF dice | Debe decir |
|---|---|
| (a, b) = { x / a < x **≤** b } | (a, b) = { x / a < x **<** b } |

El intervalo **abierto** no incluye **ningún** extremo. Si el PDF te dice que incluye b, está mal: es una errata de tipeo.

**Errata 2 — el intervalo infinito negativo.**

| En el PDF dice | Debe decir |
|---|---|
| (−∞, b] = { x / x **≥** b } | (−∞, b] = { x / x **≤** b } |

Si el intervalo va **hacia el −∞**, los números son **menores** que b, no mayores. Con el «≥» quedaría el rayo apuntando al lado contrario.

**Errata 3 — los dos semiabiertos.** El PDF escribe «(a, b] = { x / a < x ≤ b }» en las dos variantes. La correcta es:

- **Semiabierto a izquierda** (abierto en a, cerrado en b): **(a, b] = { x / a < x ≤ b }**
- **Semiabierto a derecha** (cerrado en a, abierto en b): **[a, b) = { x / a ≤ x < b }**

> El resto de la tabla está bien. Y ojo: **el gráfico que acompaña cada fila sí es correcto** — el error está sólo en la fórmula escrita al costado.

## 6.4 Cómo se grafica (lo que ella remarcó)

> **"Vos lo que tenés que ubicar en la línea es el RESULTADO de todo esto. Calculás todo y llevás el RESULTADO a la recta numérica."**

**Procedimiento:**

1. **Resolver** la inecuación (despejar).
2. **Escribir el intervalo**.
3. **Ubicar en la recta** sólo los números del resultado — **no** la expresión original.

> Esto lo aclaró porque un alumno preguntó dónde ubicar el "2x − 7" en la recta. **No se ubica la expresión: se ubica el resultado.**

**Convención de puntos:**

- **Extremo incluido** (≤ o ≥) → **punto lleno** ●
- **Extremo no incluido** (< o >) → **punto hueco** ○
- **Hacia el infinito** → **flecha** en ese sentido

## 6.5 Valor absoluto

**|x| = la distancia de x al cero.**

- Por ser una **distancia**, el valor absoluto **NUNCA es negativo**.
- **|x| ≥ 0 para todo número real x.**
- |5| = 5 y |−5| = 5, porque los dos están a 5 unidades del cero.

> **Frase de la corrección:** *"El valor absoluto es la distancia a cero, de un lado y del otro."*

> **Pregunta de teoría que tomaron:** "El valor absoluto de cualquier número real resulta siempre un valor mayor o igual a cero" → **VERDADERO**.

## 6.6 Inecuaciones con valor absoluto

> **Cómo lo explicó ella:** *"Cuando está representada entre módulos, entre valor absoluto, ¿cómo hago yo para sacar esos palitos? Si yo no sé qué signo tiene lo que tiene adentro, lo interpreto o lo trabajo de las DOS formas."*

Hay **dos casos** y **se resuelven distinto**. Confundirlos es el error más común.

### Caso A — MENOR QUE: |algo| < a

El contenido queda **atrapado entre −a y a**. Resultado: **una sola desigualdad doble**.

**|x| < a  →  −a < x < a**

- Es una **intersección**: se cumplen las dos a la vez.
- Da **un solo intervalo** (acotado).

### Caso B — MAYOR QUE: |algo| > a

El contenido se va **hacia los dos costados**. Resultado: **dos ramas unidas con ∪**.

**|x| > a  →  x < −a  Ó  x > a**

- Es una **unión**: se cumple una **o** la otra.
- Da **dos intervalos** que se unen con ∪.

> **Texto de la corrección del parcial:**
> *"El que se representa con la UNIÓN: hago de un lado, dejo la parte del módulo tal cual y cambio el signo al resto — o sea, el mayor lo cambio por menor y el ocho por menos ocho —, UNIÓN la otra parte de la inecuación: dejo el módulo como está y dejo el resultado después del módulo también como está."*

### Tabla resumen

| Tipo | Se resuelve como | Resultado | Nombre |
|---|---|---|---|
| \|x\| < a | −a < x < a | **un** intervalo | intersección |
| \|x\| ≤ a | −a ≤ x ≤ a | un intervalo cerrado | intersección |
| \|x\| > a | x < −a **ó** x > a | **dos** intervalos con ∪ | unión |
| \|x\| ≥ a | x ≤ −a **ó** x ≥ a | dos intervalos con ∪ | unión |

> **Truco:** el **"menor"** es chico, se queda **adentro**. El **"mayor"** es grande, se escapa **para afuera** (a los dos lados).

### Ejemplo del parcial resuelto: |3x + 1| > 8

Es un **"mayor que"**, así que va **con unión** (Caso B).

```
Rama 1:  3x + 1 < −8
         3x < −9
         x < −3

Rama 2:  3x + 1 > 8
         3x > 7
         x > 7/3

Solución:  (−∞, −3) ∪ (7/3, ∞)
```

**Gráfico:** dos rayos que se escapan hacia los extremos, con **punto hueco** en −3 y en 7/3 (ninguno se incluye).

### Ejemplo del Caso A: |2x − 1| ≤ 5

Es **"menor o igual"**, así que va **entre los dos valores** (Caso A).

```
−5 ≤ 2x − 1 ≤ 5

Resto 1 en los tres miembros:
−4 ≤ 2x ≤ 6

Divido por 2 en los tres miembros:
−2 ≤ x ≤ 3

Solución:  [−2, 3]
```

**Gráfico:** el segmento entre −2 y 3, con **puntos llenos** en los dos extremos.

## 6.6.1 Sistemas de inecuaciones

El archivo de teoría los incluye en el programa («resolución de sistemas de inecuaciones»), así que pueden aparecer. Es un tema **distinto** del sistema de ecuaciones: acá no buscás un punto, buscás **la zona donde se cumplen todas las condiciones a la vez**.

**La regla:** se resuelve **cada inecuación por separado**, se escribe el intervalo de cada una, y después se busca **la intersección** de todos los intervalos — lo que cumple **todas** a la vez.

### Ejemplo

```
2x − 1 > 3        (1)
x + 2 ≤ 9         (2)
```

**De (1):** 2x > 4 → **x > 2** → (2, ∞)

**De (2):** x ≤ 7 → (−∞, 7]

**Intersección:** los números que son **mayores que 2 y además menores o iguales que 7**:

```
(2, ∞) ∩ (−∞, 7] = (2, 7]
```

**Solución: (2, 7]**

> **Cómo se ve en la recta:** dibujás los dos intervalos, uno arriba del otro, y mirás **dónde se superponen**. Ese pedazo es la solución. Si no se superponen, el sistema **no tiene solución** (∅).

**Tres finales posibles:**

| Situación | Resultado |
|---|---|
| Los intervalos **se superponen** | un intervalo (la intersección) |
| Se superponen **en un solo punto** | un conjunto con un elemento, ej. {5} |
| **No se superponen** | **∅** (sin solución) |

## 6.7 Errores frecuentes con inecuaciones

- **Olvidar invertir el signo** al dividir por un negativo. Es el error nº 1.
- **Dar un número como respuesta** en vez de un intervalo.
- **Confundir los dos casos del valor absoluto:** el "menor" va entre los dos valores, el "mayor" va con unión.
- **Poner corchete en el infinito:** ∞ y −∞ **siempre** van con paréntesis.
- **Graficar la expresión** (el "2x − 7") en vez del **resultado**.
- **No revisar si el intervalo es abierto o cerrado** según el **≤** o el **<**.
- **En sistemas de inecuaciones, unir en vez de intersectar.** Un sistema pide lo que cumple **todas** las condiciones: se **intersecta**, no se une.
- **Multiplicar por (−1) y olvidarse de invertir el sentido**, que es el caso del ejemplo 2 del archivo (3x ≥ 5x + 8).

---

# 7. Sistemas de ecuaciones con dos incógnitas

## 7.1 Antes de empezar: vocabulario

| Término | Qué es | Ejemplo en 2x + 3y = 4 |
|---|---|---|
| **Variable / incógnita** | la letra | x, y |
| **Coeficiente** | el número que acompaña a la variable | 2 (de x), 3 (de y) |
| **Término independiente** | el número que está solo, sin letra | 4 |

- **Ecuación:** igualdad que se cumple **para un valor** de la incógnita.
- **Primer miembro / segundo miembro:** lo de la izquierda y lo de la derecha del "=".
- **Sistema de dos ecuaciones con dos incógnitas:** dos ecuaciones que deben cumplirse **a la vez**. La solución es el **par (x, y)** que satisface **las dos**.
- **Resolver una ecuación:** **despejar** la incógnita. Al pasar un término de un lado al otro:
  - si está **sumando o restando** → pasa con el **signo contrario**
  - si está **multiplicando** → pasa **dividiendo** (y al revés), **sin cambiar el signo**

## 7.2 Método de sustitución

**Idea:** despejar **una** variable en **una** ecuación y **reemplazarla** en la otra.

**Pasos:**

1. **Despejar** una letra en una de las ecuaciones.
2. **Reemplazarla** en la otra ecuación (queda una sola incógnita).
3. **Resolver** esa ecuación.
4. **Reemplazar** el valor obtenido en cualquiera de las dos para hallar la otra.
5. **Verificar** en las dos ecuaciones.

**Ejemplo completo:**

```
x − 2y = −4  →  x = −4 + 2y        (paso 1)

3(−4 + 2y) + y = 9                 (paso 2)
−12 + 6y + y = 9
−12 + 7y = 9
7y = 9 + 12
7y = 21
y = 3                             (paso 3)

x = −4 + 2·3 = 2                   (paso 4)

Verificación: 3·2 + 3 = 9 → 9 = 9  (paso 5)
```

**Solución: x = 2, y = 3**

## 7.3 Método de igualación

**Idea:** despejar **la MISMA** variable en **las dos** ecuaciones e **igualar** los resultados.

**Pasos:**

1. **Despejar** la misma variable en las dos ecuaciones.
2. **Igualar** las dos expresiones.
3. **Resolver** la ecuación que queda.
4. **Reemplazar** para hallar la otra.
5. **Verificar**.

**Ejemplo completo:**

```
3x + 5y = 7  →  x = (7 − 5y)/3
2x − y = −4  →  x = (−4 + y)/2

(7 − 5y)/3 = (−4 + y)/2            (igualo)

2(7 − 5y) = 3(−4 + y)              (multiplico cruzado)
14 − 10y = −12 + 3y
−10y − 3y = −12 − 14
−13y = −26
y = 2

x = (7 − 5·2)/3 = −3/3 = −1

Verificación: 3(−1) + 5·2 = −3 + 10 = 7 ✓
```

**Solución: x = −1, y = 2**

## 7.4 Método de reducción (suma o resta)

**Idea:** **eliminar** una variable sumando o restando las ecuaciones. Para eso, si hace falta, se **multiplica** alguna por un número conveniente.

**Pasos:**

1. **Ordenar** las ecuaciones de la misma forma (variables de un lado, números del otro).
2. **Elegir qué variable eliminar**: conviene la que ya tiene **signos opuestos**.
3. Si no se elimina sola, **multiplicar** una o las dos ecuaciones para igualar los coeficientes (uno positivo y otro negativo).
4. **Sumar** (o restar) miembro a miembro.
5. **Resolver**, **reemplazar** y **verificar**.

**Ejemplo 1 (eliminación directa con resta):**

```
2x +  y = 4
−x + 3y = 5

Multiplico la primera por 3:   6x + 3y = 12
Queda:                        −1x + 3y = 5
Resto:                          7x + 0y = 7  →  x = 1

Reemplazo: 2·1 + y = 4  →  y = 2

Verificación: 2·1 + 2 = 4 ✓
```

**Ejemplo 2 (hay que multiplicar las dos):**

```
 6x − 5y = −9   ×(3)  →  18x − 15y = −27
 4x + 3y = 13   ×(5)  →  20x + 15y = 65
                    sumo:  38x = 38  →  x = 1

Reemplazo: 6·1 − 5y = −9  →  −5y = −15  →  y = 3
```

> **Truco:** se multiplica **cada ecuación por el coeficiente de la variable que se quiere eliminar en la otra**.

## 7.5 Método de determinantes

**Determinante de 2×2:**

```
| a  b |
| c  d |   =  (a · d) − (b · c)
```

> Se multiplica **en cruz** y se resta: **diagonal principal menos diagonal secundaria**.

**Pasos:**

1. **Acomodar** las ecuaciones (variables en el mismo orden, números del otro lado).
2. **Determinante del sistema (D):** con los **coeficientes** de x e y.
3. **Determinante de x (Dₓ):** se **reemplaza la columna de x** por los **términos independientes**.
4. **Determinante de y (D_y):** se **reemplaza la columna de y** por los términos independientes.
5. **Dividir:** **x = Dₓ / D** e **y = D_y / D**.

**Ejemplo completo:**

```
2x + 3y = 4
−x +  y = 3

D  = | 2   3 | = (2·1) − (3·(−1)) = 2 + 3 = 5
     | −1  1 |

Dₓ = | 4   3 | = (4·1) − (3·3) = 4 − 9 = −5
     | 3   1 |

D_y= | 2   4 | = (2·3) − (4·(−1)) = 6 + 4 = 10
     | −1  3 |

x = −5/5 = −1        y = 10/5 = 2
```

**Verificación:** 2(−1) + 3·2 = −2 + 6 = 4 ✓

**Otro ejemplo:**

```
2x + 3y = 7
3x − 5y = 1

D  = (2·(−5)) − (3·3)  = −10 − 9  = −19
Dₓ = (7·(−5)) − (3·1)  = −35 − 3  = −38  →  x = −38/−19 = 2
D_y= (2·1) − (7·3)     = 2 − 21   = −19  →  y = −19/−19 = 1
```

> **Ventaja del método:** el determinante **no depende de las incógnitas**, así que si D = 0 el sistema **no tiene solución única** (las rectas son paralelas o coincidentes).

## 7.6 Método gráfico

**Idea:** cada ecuación es una **recta**. La solución es el **punto donde se cruzan**.

**Cómo se grafica (regla práctica del apunte):**

**Se divide el término independiente por cada coeficiente**, y eso da los cortes con los ejes.

- **Corte con el eje x:** se hace **y = 0** → x = término independiente / coeficiente de x
- **Corte con el eje y:** se hace **x = 0** → y = término independiente / coeficiente de y

**Ejemplo:**

```
y − 2x = 5   →  −2x + y = 5
2y + 6x = 20 →   6x + 2y = 20

Recta 1:  x = 5/(−2) = −2,5      y = 5/1 = 5
Recta 2:  x = 20/6 = 3,3         y = 20/2 = 10

Se grafican las dos rectas y se lee la intersección: (1, 7)
```

**Verificación:** −2·1 + 7 = 5 ✓

> **Con dos puntos alcanza** para trazar una recta: los dos cortes con los ejes.

### Los tres casos posibles

| Si las rectas… | El sistema… | Gráficamente |
|---|---|---|
| se **cruzan** en un punto | tiene **una única solución** | rectas secantes |
| son **paralelas** | **no tiene solución** | rectas paralelas (nunca se tocan) |
| son **la misma recta** | tiene **infinitas soluciones** | rectas superpuestas |

## 7.7 ¿Qué método conviene elegir?

| Situación | Conviene |
|---|---|
| Una variable ya está **despejada** o es fácil despejarla | **Sustitución** |
| Las dos ecuaciones tienen **la misma variable fácil de despejar** | **Igualación** |
| Los coeficientes de una variable son **opuestos** o fáciles de igualar | **Reducción** |
| Se piden **todos los pasos ordenados** o hay que justificar | **Determinantes** |
| Piden **ver la solución** o comparar tendencias | **Gráfico** |
| El sistema tiene **fracciones** | primero **sacar denominadores**, después elegir |

> **Todos los métodos dan la misma solución.** Si dos métodos dan distinto, hay un **error de cuentas**, no de método. Verificá siempre reemplazando en las **dos** ecuaciones.

## 7.8 Problemas de planteo con sistemas

**Esquema general:**

1. **Leer** y reconocer las **dos incógnitas** (y anotar qué representa cada una).
2. **Traducir** cada dato del enunciado a una **ecuación**.
3. **Resolver** por el método que se elija.
4. **Verificar** y **responder con unidades**.

**Ejemplo del TP:** Andrea pagó $268 por 4 entradas de concierto y 8 de teatro; Luisa pagó $243 por 9 de concierto y 3 de teatro.

```
c = precio entrada de concierto        t = precio entrada de teatro

4c + 8t = 268
9c + 3t = 243
```

**Otro ejemplo del TP:** la mezcla lleva **el doble de arena que de cemento** y en total son **300 kg**.

```
a = kg de arena        c = kg de cemento

a = 2c        (el doble de arena que de cemento)
a + c = 300   (el total)
```

> **Cómo se traduce el lenguaje:**
> - "**el doble de**" → **2 ·**
> - "**la mitad de**" → **/ 2**
> - "**el triple de**" → **3 ·**
> - "**excede en**" / "**supera en**" → **+**
> - "**disminuido en**" → **−**
> - "**total**" / "**combinados**" → **suma**

---

# 8. Geometría en el plano y trigonometría

## 8.1 Teorema de Pitágoras

- **Triángulo rectángulo:** tiene un **ángulo recto (90°)**. Los lados que forman ese ángulo se llaman **catetos**; el lado restante, **hipotenusa** (el más largo, opuesto al ángulo recto).
- **Enunciado:** en todo triángulo rectángulo, **el cuadrado de la hipotenusa es igual a la suma de los cuadrados de los catetos**.

**h² = a² + b²**

- **Por qué:** el cuadrado construido sobre la hipotenusa tiene **la misma área** que los dos cuadrados construidos sobre los catetos **juntos** (25 = 16 + 9 con el triángulo 3-4-5).
- **El triángulo 3-4-5** es el "triángulo sagrado egipcio"; se usó en la pirámide de Kefrén (siglo XXVI a.C.).
- **Despejes:**
  - **h = √(a² + b²)** (conocés los dos catetos)
  - **a = √(h² − b²)** (conocés hipotenusa y un cateto)
- **Sirve para:** calcular distancias, alturas, diagonales, y **el módulo de un vector** (misma fórmula).

## 8.2 Ángulos

- **Ángulo:** porción del plano determinada por **dos semirrectas con origen común**.
- **Lados del ángulo:** las semirrectas. **Vértice:** el punto común.
- Lo que caracteriza al ángulo es **la apertura** entre sus lados.
- **Se mide en grados o en radianes.**

| Unidad | Sistema | Una vuelta | Ángulo recto | Ángulo llano |
|---|---|---|---|---|
| **Grado (°)** | sexagesimal | 360° | 90° | 180° |
| **Radián (rad)** | longitudinal | 2π rad | π/2 rad | π rad |

- **Relación:** **360° = 2π rad ≈ 6,28 rad**
- **1 rad ≈ 57,3°**
- **Un radian** es el ángulo que abarca un **arco de longitud igual al radio**.
- **Convención de signos:** los ángulos son **positivos** si se miden en sentido **antihorario** (contrario a las agujas del reloj) y **negativos** en sentido **horario**.

## 8.3 Razones trigonométricas

Dado un **triángulo rectángulo** y un ángulo α:

| Razón | Fórmula | Regla mnemotécnica |
|---|---|---|
| **Seno** | sin α = **cateto opuesto / hipotenusa** | |
| **Coseno** | cos α = **cateto adyacente / hipotenusa** | |
| **Tangente** | tan α = **cateto opuesto / cateto adyacente** | |

> **"Opuesto" y "adyacente" son respecto al ángulo** que estás mirando. Si cambiás de ángulo, los catetos se intercambian.

- **Otra forma de escribir la tangente:** **tan α = sin α / cos α**

## 8.4 Circunferencia goniométrica

- **Circunferencia con centro en el origen y radio 1.**
- Los ejes dividen el plano en **cuatro cuadrantes**, numerados en sentido **antihorario**.
- **El seno es la ordenada (y)** y **el coseno es la abscisa (x)**.
- Por estar sobre el círculo de radio 1:

**−1 ≤ sin α ≤ 1   y   −1 ≤ cos α ≤ 1**

- Y las razones se leen directo: **sin α = y**, **cos α = x**, **tan α = y/x**.

## 8.5 Resolución de triángulos rectángulos

**Cuatro casos según los datos:**

| Caso | Datos | Hay que hallar |
|---|---|---|
| 1 | **hipotenusa y un cateto** | el otro cateto y los dos ángulos |
| 2 | **los dos catetos** | la hipotenusa y los dos ángulos |
| 3 | **hipotenusa y un ángulo** | el otro ángulo y los dos catetos |
| 4 | **un cateto y un ángulo** | la hipotenusa, el otro cateto y el ángulo faltante |

> **Dato fijo:** los ángulos agudos de un triángulo rectángulo **suman 90°**.

## 8.6 Teorema del seno

- **Sirve para triángulos cualesquiera** (no necesariamente rectángulos).
- **Enunciado:** los lados son **proporcionales a los senos de sus ángulos opuestos**.

**a / sin α = b / sin β = c / sin γ**

- **Cuándo se usa:** conocés **dos ángulos y un lado**, o **dos lados y el ángulo opuesto a uno de ellos**.

## 8.7 Teorema del coseno

- **Generaliza el teorema de Pitágoras** a triángulos que **no** son rectángulos.
- **a² = b² + c² − 2bc · cos α**

- **Cuándo se usa:** conocés **dos lados y el ángulo comprendido**, o **los tres lados**.
- **Si α = 90°**, cos 90° = 0 y queda **a² = b² + c²**: **es Pitágoras**.

> **Cómo elegir:** ¿hay ángulo recto? → **Pitágoras / razones trigonométricas**. ¿No hay? → **seno** si tenés pares lado-ángulo opuesto, **coseno** si tenés dos lados y el ángulo entre ellos.

---

# 9. Ecuaciones y funciones

## 9.1 Ecuación lineal (una incógnita)

- **Ecuación:** **igualdad que se cumple para un valor** de la incógnita. Ejemplo: x − 1 = 7 → x = 8.
- **Primer miembro:** lo de la izquierda. **Segundo miembro:** lo de la derecha.
- **Incógnita:** el número a hallar. **Términos independientes:** los que no están asociados a ninguna incógnita.
- **Lineal o de primer grado:** la incógnita está elevada a la **potencia 1**.

**Método para resolver:**

1. **Agrupar** los términos con incógnita en un miembro y los independientes en el otro.
2. **Operar** para simplificar: quitar paréntesis y denominadores.
3. **Despejar** la incógnita.

**Reglas del despeje:**

- Si está **sumando o restando** → pasa con el **signo contrario**.
- Si está **multiplicando** → pasa **dividiendo** (y al revés), **sin cambiar el signo**.

**Siempre verificar:** reemplazar el valor hallado y ver que la igualdad se cumpla.

## 9.2 Función, dominio e imagen

- **Función:** relación entre dos conjuntos que cumple que **a cada elemento del conjunto de partida se le asigna UN ÚNICO elemento del conjunto de llegada**.
- **Analogía:** una **máquina** que transforma un elemento de entrada en uno de salida.
- **Conjunto inicial (de salida)** y **conjunto final (de llegada)**.
- **No es función** si a un elemento de salida se le asignan **dos o más** de llegada.

| Concepto | Definición |
|---|---|
| **Dominio** | los valores del conjunto inicial **a los que se puede aplicar** la función |
| **Imagen (o recorrido)** | los valores del conjunto de llegada que **efectivamente se obtienen** |

**Cómo leer dominio e imagen de un gráfico:**

- Un valor **x = a es del dominio** si y sólo si **una recta vertical** en x = a **corta** la gráfica.
- Un valor **y = b es de la imagen** si y sólo si **una recta horizontal** en y = b **corta** la gráfica.

> **Test de la recta vertical:** si una recta vertical corta la gráfica **dos veces**, **no es función**.

- **Variable independiente:** los valores del dominio, normalmente **x**.
- **Variable dependiente:** los valores de la imagen, normalmente **y**, con **y = f(x)**.

**Cómo graficar con la fórmula:**

1. Armar una **tabla de valores** (x, f(x)).
2. Marcar los **puntos** en los ejes.
3. **Unir** los puntos.

## 9.3 Función lineal

**Forma:** **y = m x + b**  (o **f(x) = m x + b**)

| Elemento | Qué es |
|---|---|
| **x** | variable independiente |
| **y** | variable dependiente (su valor **depende** de x) |
| **m** | **pendiente** |
| **b** | **ordenada al origen** (corte con el eje y) |

- **La gráfica de una función lineal es SIEMPRE una recta.**
- **Función constante:** caso particular con **m = 0** → recta **horizontal** y = b.

### La pendiente

| Valor de m | La función es… | La recta… |
|---|---|---|
| **m > 0** | **creciente** | sube de izquierda a derecha |
| **m < 0** | **decreciente** | baja de izquierda a derecha |
| **m = 0** | **constante** | horizontal |

**Pendiente a partir de dos puntos:**

**m = (y₂ − y₁) / (x₂ − x₁)**

> La pendiente es **cuánto sube (o baja) y por cada unidad que avanza x**. Si es negativa, baja.

## 9.4 Cómo hallar la ecuación de la recta

| Datos que tenés | Fórmula |
|---|---|
| **Dos puntos** (x₁,y₁) y (x₂,y₂) | y − y₁ = [(y₂ − y₁)/(x₂ − x₁)] · (x − x₁) |
| **Un punto y la pendiente** | **y − y₁ = m(x − x₁)** (punto-pendiente) |
| **Pendiente y ordenada al origen** | **y = m x + b** (directo) |
| **Los dos cortes con los ejes** | con los cortes ya tenés dos puntos → usá la primera fórmula |

**Procedimiento general:**

1. **Calcular la pendiente** con los dos puntos (si no la tenés).
2. **Reemplazar** en punto-pendiente.
3. **Despejar y** para llegar a la forma y = mx + b.
4. **Verificar** con el otro punto.

> **Rectas con la misma pendiente son paralelas.** Rectas con pendiente opuesta e inversa son perpendiculares.

## 9.5 Modelos lineales (problemas)

**Idea:** muchas situaciones reales se modelan con y = m x + b, donde:

- **b** (ordenada al origen) = el **valor fijo**, lo que se paga aunque no se consuma nada (**costo fijo**, **bajada de bandera**, **tarifa de diagnóstico**).
- **m** (pendiente) = lo que **cambia por cada unidad** (**precio por km**, **precio por hora**, **costo por unidad producida**).

**Procedimiento (3 pasos del apunte):**

1. **Identificar los parámetros** a partir de los datos.
2. **Plantear la función**, distinguiendo **ordenada al origen** y **pendiente**.
3. **Usar la función y el gráfico** para responder.

**Ejemplos típicos del material:**

| Situación | Función | Qué significa m | Qué significa b |
|---|---|---|---|
| Taxi | C(x) = 0,0013·x + 2,80 | $ por metro recorrido | bajada de bandera |
| Técnico | C(x) = 90x + 45 | $ por hora de trabajo | tarifa fija de diagnóstico |
| Fábrica | C(x) = 20x + 12000 | costo por remera | gastos fijos mensuales |
| Luz | C(x) = 9,60 + (x − 40)·0,093 | $ por kWh extra | cargo fijo bimestral |

**Funciones de costo, ingreso y ganancia:**

- **Costo:** C(x) = costo variable · x + costo fijo
- **Ingreso:** I(x) = precio de venta · x
- **Ganancia:** G(x) = I(x) − C(x)

> **Punto de equilibrio:** la cantidad x donde **I(x) = C(x)** (ni gana ni pierde). Por debajo **pierde**; por arriba **gana**.

---

# 10. Ecuación y función cuadrática

## 10.1 Ecuación cuadrática

- **Es de segundo grado** porque la incógnita está elevada al cuadrado.
- **Forma general:** **a x² + b x + c = 0** (con **a ≠ 0**)
- **a, b, c** son números cualesquiera (**coeficientes**).

### Fórmula resolvente

**x = [ −b ± √(b² − 4ac) ] / (2a)**

- El **±** es porque puede haber **dos soluciones distintas**.
- Las soluciones se llaman **raíces**.

### Discriminante

**Δ = b² − 4ac**

| Discriminante | Soluciones |
|---|---|
| **Δ > 0** | **dos** soluciones reales distintas |
| **Δ = 0** | **una** solución (raíz doble) |
| **Δ < 0** | **ninguna** solución en R |

> **Antes de resolver, mirá el discriminante:** te dice **cuántas** soluciones vas a encontrar.

## 10.2 Función cuadrática

**Forma polinómica:** **f(x) = a x² + b x + c** (a ≠ 0)

**Forma canónica (o estándar):** **f(x) = a(x − h)² + k**

- **La gráfica es una PARÁBOLA** con **eje vertical**.
- **Vértice: V(h, k)**
- **Abre hacia arriba si a > 0** → el vértice es un **mínimo**.
- **Abre hacia abajo si a < 0** → el vértice es un **máximo**.

### El vértice

**x_v = − b / (2a)**   y   **y_v = f(x_v)**

> Con la forma canónica el vértice se **lee directo**: (h, k). Con la polinómica hay que **calcularlo** con −b/2a.

### Cómo pasar de polinómica a canónica

**Completar cuadrados:**

1. **Factorizar a** en los dos primeros términos.
2. **Sumar y restar** (b/2a)² adentro del paréntesis.
3. **Agrupar** el trinomio cuadrado perfecto y **acomodar** el término que sobra.

**Ejemplo:** f(x) = x² − 6x + 11

```
x² − 6x + 11
= (x² − 6x + 9) − 9 + 11
= (x − 3)² + 2
```

**Vértice: (3, 2)**, abre hacia arriba (a = 1 > 0).

### Para graficar una parábola

1. **Vértice** (h, k) — con −b/2a o completando cuadrados.
2. **Ordenada al origen:** f(0) = c → punto (0, c).
3. **Raíces:** resolver a x² + b x + c = 0 (si Δ ≥ 0).
4. **Simetría:** la parábola es simétrica respecto de la recta vertical x = h.

---

# 11. Errores frecuentes

## Conjuntos numéricos

- **Decir que todo real es racional.** Falso: los irracionales (√2, π) también son reales.
- **Confundir decimal periódico con irracional.** 0,333… **es racional** (1/3). Irracional es el **no periódico**.
- **Pensar que 0 ∈ N.** El cero **no** es natural; aparece en **N₀**.
- **Decir que la división por cero da infinito.** Es **indefinido**; 0/0 es **indeterminado**.
- **Tratar el infinito como número.** No lo es; por eso va **siempre con paréntesis** en los intervalos.

## Potencias y raíces

- **(a + b)² ≠ a² + b².** Falta el **2ab**.
- **(−3)² = 9**, pero **−3² = −9**. El paréntesis cambia todo.
- **√(a + b) ≠ √a + √b.**
- **√(a²) = |a|**, no siempre a.
- **Índice par con radicando negativo:** no existe en R.

## Conjuntos

- **Sumar los datos del enunciado sin restar la intersección** → la intersección se cuenta **dos veces**.
- **Olvidar el gráfico.** En este tema el **Diagrama de Venn es parte de la respuesta**.
- **Confundir ∈ con ⊂.** **∈** es elemento-conjunto; **⊂** es conjunto-conjunto.
- **Confundir unión con intersección:** **∪** es "todo junto", **∩** es "sólo lo común".
- **Creer que A − B = B − A.** **No** es conmutativa.
- **Olvidar el ∅ y el propio conjunto** al listar P(A) → el conteo da mal.

## Sistemas de ecuaciones

- **No verificar.** Es el paso donde se detectan casi todos los errores de signo.
- **Reemplazar en la misma ecuación que se despejó** (no sirve para detectar errores: hay que usar **la otra**).
- **Cambiar el signo al pasar un factor que multiplica.** Si multiplica, pasa dividiendo **con el mismo signo**.
- **Olvidar multiplicar TODA la ecuación** en reducción (se multiplica **cada término**).
- **Graficar mal por no ordenar las ecuaciones** antes de despejar.

## Inecuaciones

- **Olvidar invertir el signo** al dividir o multiplicar por un número negativo.
- **Dar un número** como solución en vez de un **intervalo**.
- **Confundir los casos de valor absoluto**: el "menor" va entre los dos valores; el "mayor" va con **unión**.
- **Poner corchete en el infinito**: ∞ siempre va con **paréntesis**.
- **Graficar la expresión** en vez del **resultado** de la inecuación.

## Funciones y cuadráticas

- **Confundir b con la pendiente.** En **y = m x + b**, la **pendiente es m**.
- **Calcular mal la pendiente** invirtiendo los términos: es **Δy / Δx**, **no** Δx / Δy.
- **Confundir el vértice con las raíces.** El vértice es **(h, k)**; las raíces son los **cortes con el eje x**.
- **Usar la fórmula resolvente sin igualar a cero primero.**
- **Olvidar el signo de a**: decide si la parábola abre hacia arriba o hacia abajo.

---

# 12. Chuleta de fórmulas

## Conjuntos numéricos

| Concepto | Fórmula / regla |
|---|---|
| Naturales | N = {1, 2, 3, …} |
| Cardinales | N₀ = {0, 1, 2, 3, …} |
| Enteros | Z = {…, −2, −1, 0, 1, 2, …} |
| Racionales | Q = {a/b, con a, b ∈ Z y b ≠ 0} |
| Irracionales | decimales infinitos **no** periódicos |
| Reales | R = Q ∪ I |

## Potencias y raíces

| Concepto | Fórmula |
|---|---|
| Exponente cero | a⁰ = 1 |
| Exponente negativo | a⁻ⁿ = 1/aⁿ |
| Igual base, multiplicación | aⁿ · aᵐ = aⁿ⁺ᵐ |
| Igual base, división | aⁿ / aᵐ = aⁿ⁻ᵐ |
| Potencia de potencia | (aⁿ)ᵐ = aⁿ·ᵐ |
| Igual exponente, multiplicación | aⁿ · bⁿ = (a·b)ⁿ |
| Igual exponente, división | aⁿ / bⁿ = (a/b)ⁿ |
| Raíz como potencia | ⁿ√(aᵐ) = a^(m/n) |
| Raíz de producto | √(a·b) = √a · √b |
| Raíz de cociente | √(a/b) = √a / √b |
| Raíz de raíz | ⁿ√(ᵐ√a) = ᵐ·ⁿ√a |
| Racionalizar (1 término) | multiplicar por la misma raíz |
| Racionalizar (2 términos) | multiplicar por el **conjugado** |

## Conjuntos

| Concepto | Fórmula / regla |
|---|---|
| Pertenencia | x ∈ A |
| Subconjunto | B ⊂ A |
| Unión | A ∪ B = los de A **o** B |
| Intersección | A ∩ B = los de A **y** B |
| Diferencia | A − B = los de A que **no** están en B |
| Complemento | Aᶜ = U − A |
| Diferencia simétrica | A Δ B = (A ∪ B) − (A ∩ B) |
| Cardinal del conjunto de partes | \|P(A)\| = 2ⁿ |
| Cardinal del producto cartesiano | n(A × B) = n(A) · n(B) |
| Complemento de la unión | (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ (De Morgan) |
| Complemento de la intersección | (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ (De Morgan) |

## Inecuaciones

| Concepto | Fórmula / regla |
|---|---|
| Regla del signo | al multiplicar o dividir por **negativo**, el sentido **se invierte** |
| Menor que (acotada) | a < x < b → intervalo acotado |
| Mayor que | x > a → (a, ∞) ; x < a → (−∞, a) |
| Valor absoluto: menor | \|x\| < a → **−a < x < a** (un intervalo) |
| Valor absoluto: mayor | \|x\| > a → **x < −a ó x > a** (unión ∪) |
| |x| siempre | **\|x\| ≥ 0** (es distancia a cero) |

## Intervalos

| Desigualdad | Intervalo |
|---|---|
| a ≤ x ≤ b | [a, b] |
| a < x < b | (a, b) |
| a < x ≤ b | (a, b] |
| a ≤ x < b | [a, b) |
| x ≥ a | [a, ∞) |
| x > a | (a, ∞) |
| x ≤ a | (−∞, a] |
| x < a | (−∞, a) |

## Sistemas de ecuaciones

| Concepto | Fórmula |
|---|---|
| Determinante 2×2 | D = a·d − b·c |
| Determinante de x | se reemplaza la **columna de x** por los términos independientes |
| Determinante de y | se reemplaza la **columna de y** por los términos independientes |
| Solución por determinantes | x = Dₓ/D, y = D_y/D (con D ≠ 0) |
| Pendiente entre dos puntos | m = (y₂ − y₁)/(x₂ − x₁) |

## Geometría y trigonometría

| Concepto | Fórmula |
|---|---|
| Pitágoras | h² = a² + b² |
| Cateto | a = √(h² − b²) |
| Seno | sin α = opuesto / hipotenusa |
| Coseno | cos α = adyacente / hipotenusa |
| Tangente | tan α = opuesto / adyacente |
| Identidad | tan α = sin α / cos α |
| Grados a radianes | rad = grados · π/180 |
| Radianes a grados | grados = rad · 180/π |
| Teorema del seno | a/sin α = b/sin β = c/sin γ |
| Teorema del coseno | a² = b² + c² − 2bc·cos α |

## Funciones

| Concepto | Fórmula |
|---|---|
| Función lineal | y = m x + b |
| Pendiente | m = Δy / Δx |
| Ordenada al origen | b = f(0) |
| Ecuación punto-pendiente | y − y₁ = m(x − x₁) |
| Recta por dos puntos | y − y₁ = [(y₂−y₁)/(x₂−x₁)]·(x − x₁) |
| Función cuadrática | f(x) = a x² + b x + c |
| Forma canónica | f(x) = a(x − h)² + k |
| Vértice (x) | x_v = −b/(2a) |
| Resolvente | x = [−b ± √(b² − 4ac)]/(2a) |
| Discriminante | Δ = b² − 4ac |

> **Las tres ideas que ordenan todo el primer parcial:** 1) cada conjunto numérico **existe porque el anterior no alcanzaba**; 2) en conjuntos **siempre se grafíca** (Venn o recta) y **se empieza por la intersección**; 3) en ecuaciones **siempre se verifica**, y en funciones **siempre se identifica m y b**.

---

# 13. Apéndice: qué sección mirar para cada punto del TP N.º 1

> Cuando te trabás con un punto del TP, esta tabla te dice **dónde está la teoría** y **qué conviene tener a mano**.

## 13.1 Punto 1 — Problema de conjuntos (feria de arte)

**Qué pide:** graficar la situación y responder cuántos en total, cuántos sólo pinturas, cuántos sólo esculturas.

**Sección:** **§4.7** (problemas con conjuntos) y **§4.1–4.2** (unión e intersección).

**Qué recordar:** dibujar los dos círculos, **poner primero los 20 de la intersección**, restar para obtener cada zona exclusiva (60 − 20 = 40 y 45 − 20 = 25) y **sumar las tres zonas** para el total (85).

## 13.2 Punto 2 — Intervalos a conjunto por comprensión y gráfico

**Qué pide:** dado (3, 19), (−∞, 1] y [9, 15], graficarlos en la recta y escribirlos por comprensión.

**Sección:** **§5.5** (intervalos) y **§3.3** (comprensión).

**Qué recordar:** **corchete = incluye** (≤, ≥), **paréntesis = no incluye** (<, >). El infinito **siempre con paréntesis**. La forma por comprensión es **{x / x ∈ R ; a < x < b}**.

## 13.3 Punto 3 — Producto cartesiano y gráfico

**Qué pide:** A = {8, 9, 12, 15} y B = {2, 5, 6, 10, 11}: hallar A × B y graficarlo.

**Sección:** **§5.4** (producto cartesiano).

**Qué recordar:** son **4 × 5 = 20 parejas**. Se escriben **(x, y)** con x de A e y de B, y se grafican como **puntos** en el plano. **No es conmutativo**: B × A sería otro conjunto de parejas.

## 13.4 Punto 4 — Entradas de concierto y teatro (sistema de ecuaciones)

**Qué pide:** Andrea pagó $268 por 4 de concierto y 8 de teatro; Luisa $243 por 9 de concierto y 3 de teatro. Hallar el precio de cada entrada.

**Sección:** **§7.8** (problemas de planteo) y **§7.2–7.6** (los cinco métodos).

**Qué recordar:** **4c + 8t = 268** y **9c + 3t = 243**. Con esos coeficientes, **reducción** o **determinantes** son los más rápidos. Verificar con los dos datos originales.

## 13.5 Punto 5 — Mezcla de arena y cemento

**Qué pide:** la arena es el **doble** del cemento y en total hay **300 kg**.

**Sección:** **§7.8** y **§9.1**.

**Qué recordar:** **a = 2c** y **a + c = 300**. Sustituyendo: 2c + c = 300 → 3c = 300 → **c = 100** y **a = 200**. Es el sistema **más simple** del TP: no hace falta ningún método complicado.

## 13.6 Punto 6.1 y 6.5 — El mismo sistema por los cinco métodos

**Qué pide:** resolver un sistema por **sustitución, igualación, reducción, determinante y gráfico**, y llegar al **mismo resultado** por los cinco caminos.

**Sección:** **§7.2 a §7.6**.

**Qué recordar:** el **6.1** es {2x + 3y = −1 ; 3x + 4y = 0} y el **6.5** es {3x + 2y = 7 ; 4x − 3y = −2}. Hacé **primero uno solo de los métodos** y verificá; después los demás tienen que dar **exactamente lo mismo**. Si no coincide, el error está en las cuentas.

## 13.7 Punto 6.2 — Sustitución con fracciones

**Qué pide:** **(x + y)/2 = x − 1** y **(x − y)/2 = y + 1**.

**Sección:** **§7.2** y **§7.7**.

**Qué recordar:** **primero sacar denominadores** (multiplicar todo por 2) y **después** despejar. Si no, las fracciones se arrastran y aparecen los errores de signo.

## 13.8 Punto 6.4 — Reducción con fracciones

**Qué pide:** **(x + 3y)/2 = 5** y **4 − (2x − y)/2 = 1**.

**Sección:** **§7.4** y **§7.7**.

**Qué recordar:** mismo consejo: **sacar denominadores primero**, dejar las dos ecuaciones ordenadas y **después** elegir qué variable eliminar.

## 13.9 Lo que NO está en este TP

- **Trigonometría y Pitágoras** aparecen en el apunte (**§8**) pero **no tienen punto en el TP N.º 1**. Igual conviene saber Pitágoras: es la misma fórmula del **módulo de un vector**, que sí entra en el segundo parcial.
- **Funciones lineales y cuadráticas** están en el apunte (**§9–§10**) y en su ejercitación, pero el TP N.º 1 llega hasta sistemas de ecuaciones.
- **Inecuaciones** (**§6**): no están en el TP N.º 1 **ni en los apuntes de la cátedra**, pero **sí salieron en el parcial**. Es la sección que agregué a partir de la corrección del examen.

## 13.10 Los tres patrones que se repiten en todo el TP

1. **Casi todo pide dos cosas: el cálculo y el gráfico.** Punto 1 (Venn), punto 2 (recta numérica), punto 3 (plano cartesiano), punto 6.1 y 6.5 (rectas del sistema). Si falta el gráfico, **el ejercicio está incompleto**.

2. **Los problemas de planteo son siempre el mismo esqueleto:** definir las incógnitas, traducir cada dato a una ecuación, resolver y **responder con unidades**. Puntos 1, 4 y 5.

3. **Todos los sistemas se resuelven por cualquiera de los cinco métodos.** El TP pide explícitamente resolver **el mismo sistema por los cinco** para comprobar que dan lo mismo. Ese es el mejor autotest que tenés antes del parcial.
