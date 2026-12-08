# TP N.º 1 — Resolución paso a paso

> **Cómo usar este cuadernillo.** No es para leerlo de corrido: es para **tenerlo al lado mientras resolvés**. Hacé el punto en una hoja, y recién cuando lo terminaste mirá acá. Si tu resultado coincide pero el procedimiento no, igual está bien — el parcial no pide un método, pide que elijas uno y lo uses bien. Si no coincide, la sección «dónde se rompe» de cada punto te dice cuál es el error que la profesora marcó como frecuente.

---

## Mapa del TP

| Punto | Qué entrena | Sección del resumen |
|---|---|---|
| 1 | Problema de conjuntos + diagrama de Venn | §4.6 |
| 2 | Intervalos: notación por comprensión y recta numérica | §6.2 y §6.4 |
| 3 | Producto cartesiano y gráfico en el plano | §5.4 |
| 4 | Sistema de ecuaciones (planteo + resolución) | §7.8 |
| 5 | Sistema de ecuaciones (el más simple) | §7.8 |
| 6.1 y 6.5 | El mismo sistema por los **cinco** métodos | §7.2 a §7.6 |
| 6.2 | Sustitución con fracciones | §7.7 |
| 6.4 | Reducción con fracciones | §7.7 |

**Los cinco métodos** son sustitución, igualación, reducción, determinantes y gráfico. El TP pide explícitamente resolver **el mismo sistema por los cinco** para comprobar que todos llegan al mismo par (x, y). Es el mejor autotest que tenés antes del parcial.

---

# Punto 1 — La feria de arte

## El enunciado

En una feria de arte se encuestó a los visitantes: **60 prefieren pinturas**, **45 prefieren esculturas**, **20 prefieren tanto pinturas como esculturas**. Grafique la situación y responda: a) ¿cuántas personas visitaron la feria en total? b) ¿cuántas prefieren pinturas pero no esculturas? c) ¿cuántas prefieren esculturas pero no pinturas?

## Lo primero que hay que entender

Los **20 están adentro** de los 60 y adentro de los 45. No son 20 personas más.

Es el error que la profesora marcó como el más grave del parcial: si ponés 60 en un círculo, 45 en el otro y 20 en el medio, estás contando dos veces a esas 20 personas. En sus palabras, «me estaría sobrando información, ahí yo tacho».

Entonces, antes de dibujar, se **resta**:

| Zona | Cuenta | Resultado |
|---|---|---|
| Sólo pinturas | 60 − 20 | **40** |
| Ambas | ya lo dice el enunciado | **20** |
| Sólo esculturas | 45 − 20 | **25** |

Recién con esos tres números se dibuja.

## El gráfico

@@FIG:venn@@

## Las respuestas

**a) Total de visitantes.** Todos los que prefieren al menos un tipo de arte: 40 + 20 + 25 = **85 personas**.

> También sale con la fórmula de la unión: |P ∪ E| = |P| + |E| − |P ∩ E| = 60 + 45 − 20 = **85**. Las dos cuentas dan lo mismo porque son el mismo razonamiento: restás la intersección para no contarla dos veces.

**b) Pinturas pero no esculturas.** Es la zona exclusiva de pinturas: **40 personas**.

**c) Esculturas pero no pinturas.** La zona exclusiva de esculturas: **25 personas**.

## Dónde se rompe

| Error | Por qué está mal |
|---|---|
| Poner 60 y 45 en los círculos y 20 en el medio | Contás dos veces a los 20; el total te da 105 en vez de 85 |
| Sumar todo para el total: 60 + 45 + 20 | 125; sumaste la intersección tres veces |
| Restar la intersección sólo en un círculo | Las dos zonas exclusivas se calculan restando |

Una forma de verificar el total: 85 − 20 = 65 personas prefieren **exactamente un** tipo de arte. Y 40 + 25 = 65, que coincide.

---

# Punto 2 — Intervalos

## El enunciado

Dados los intervalos, graficarlos en la recta y escribirlos en forma de conjunto **por comprensión**.

## a) (3, 19)

Paréntesis en los dos extremos: **los extremos no están incluidos**.

Conjunto por comprensión: **{ x ∈ ℝ / 3 < x < 19 }**

Se lee: «los números reales x tales que x es mayor que 3 y menor que 19».

@@FIG:recta_3_19@@

## b) (−∞, 1]

El corchete está en el 1 (ese sí entra), y del lado izquierdo el intervalo se va a menos infinito.

Conjunto por comprensión: **{ x ∈ ℝ / x ≤ 1 }**

@@FIG:recta_inf_1@@

> **Por qué el infinito nunca lleva corchete:** −∞ no es un número, no hay nada que «incluir». Por eso el lado del infinito va siempre con paréntesis, aunque el otro extremo lleve corchete.

## c) [9, 15]

Corchetes en los dos extremos: **los dos están incluidos**.

Conjunto por comprensión: **{ x ∈ ℝ / 9 ≤ x ≤ 15 }**

@@FIG:recta_9_15@@

## Dónde se rompe

| Error | Corrección |
|---|---|
| Escribir 3 ≤ x ≤ 19 en el (3, 19) | El paréntesis significa **abierto**: estricto, sin el igual |
| Poner corchete en el infinito | El infinito siempre con paréntesis |
| Dibujar el punto lleno cuando es paréntesis | ● = incluido · ○ = no incluido |

En el parcial esto cayó como pregunta de teoría: «intervalo abierto, ¿los extremos están incluidos?» → **NO**. Muchos la marcaron mal.

---

# Punto 3 — Producto cartesiano A × B

## El enunciado

Hallar y graficar **A × B** con **A = {8, 9, 12, 15}** y **B = {2, 5, 6, 10, 11}**.

## La regla de oro: el orden

**A × B** son los pares ordenados **(a, b)** donde el **primero sale de A** (el primer conjunto que se nombra) y el **segundo sale de B**.

Como |A| = 4 y |B| = 5, el resultado tiene **4 · 5 = 20 pares**.

> En el parcial el error más repetido fue justamente este: el enunciado pedía **Y × X** y muchos respondieron **X × Y**. El primer elemento del par pertenece al **primer** conjunto del producto. Leelo dos veces antes de escribir el primero.

## El listado

Se recorre A en orden, y para cada elemento de A se recorre todo B:

| De A | Los 5 pares |
|---|---|
| 8 | (8, 2) · (8, 5) · (8, 6) · (8, 10) · (8, 11) |
| 9 | (9, 2) · (9, 5) · (9, 6) · (9, 10) · (9, 11) |
| 12 | (12, 2) · (12, 5) · (12, 6) · (12, 10) · (12, 11) |
| 15 | (15, 2) · (15, 5) · (15, 6) · (15, 10) · (15, 11) |

**A × B = { (8,2), (8,5), (8,6), (8,10), (8,11), (9,2), (9,5), (9,6), (9,10), (9,11), (12,2), (12,5), (12,6), (12,10), (12,11), (15,2), (15,5), (15,6), (15,10), (15,11) }**

## El gráfico

Cada par es un punto: el primer número va en el eje x, el segundo en el eje y. Como los conjuntos son chicos, quedan 20 puntos alineados en una grilla de 4 columnas por 5 filas.

@@FIG:plano_ab@@

## Dónde se rompe

| Error | Corrección |
|---|---|
| Escribir (2, 8) en vez de (8, 2) | El par es ordenado: (a, b) ≠ (b, a) |
| Poner 9 pares en vez de 20 | Hay que multiplicar: 4 · 5 |
| Graficar sólo los puntos de A y de B | Lo que se grafica son los **pares**, no los elementos sueltos |
| Escribir A × B = B × A | No es conmutativo: tienen los mismos 20 pares pero **al revés** |

---

# Punto 4 — Entradas de concierto y teatro

## El enunciado

Andrea pagó **$268 por 4 entradas al concierto y 8 al teatro**. Luisa pagó **$243 por 9 entradas al concierto y 3 al teatro**. ¿Cuánto cuesta cada entrada?

## Plantear

Primero se definen las incógnitas, y se eligen mirando **lo que pide el enunciado** (la profesora insiste: «mi pregunta me acomoda la respuesta»):

- **c** = precio de la entrada al **concierto**
- **t** = precio de la entrada al **teatro**

Cada frase es una ecuación:

| Quién | Enunciado | Ecuación |
|---|---|---|
| Andrea | 4 de concierto + 8 de teatro = 268 | **4c + 8t = 268** |
| Luisa | 9 de concierto + 3 de teatro = 243 | **9c + 3t = 243** |

## Resolver

Con cualquier método. Por sustitución queda corto si primero simplificás:

**Paso 1.** Dividir la primera por 4: c + 2t = 67 → **c = 67 − 2t**

**Paso 2.** Reemplazar en la segunda: 9(67 − 2t) + 3t = 243

**Paso 3.** Distribuir: 603 − 18t + 3t = 243

**Paso 4.** Juntar: −15t = 243 − 603 → −15t = −360

**Paso 5.** Dividir por −15: **t = 24**

**Paso 6.** Volver: c = 67 − 2 · 24 = 67 − 48 = **c = 19**

## Verificar

| Ecuación | Reemplazo | Resultado |
|---|---|---|
| 4c + 8t = 268 | 4(19) + 8(24) = 76 + 192 | **268** ✓ |
| 9c + 3t = 243 | 9(19) + 3(24) = 171 + 72 | **243** ✓ |

## Respuesta

La entrada al **concierto cuesta $19** y la del **teatro $24**.

> **No te olvides de las unidades.** Un sistema resuelto que termina en «x = 19» sin decir «$19 cada entrada» pierde puntos: el problema no pedía dos números, pedía dos precios.

## Dónde se rompe

| Error | Corrección |
|---|---|
| Cruzar los números: 4t + 8c = 268 | Asigná la variable a lo que corresponde en **las dos** ecuaciones |
| Terminar en (19, 24) sin decir cuál es cuál | Escribí siempre la respuesta con nombre y unidad |
| No verificar | Es gratis: reemplazás y ves si cierra |

---

# Punto 5 — Arena y cemento

## El enunciado

La mezcla requiere que la **arena sea el doble del cemento**, y el proveedor entregó **300 kg** entre los dos. ¿Cuántos kg de cada uno?

## Plantear

- **a** = kg de arena
- **c** = kg de cemento

| Dato | Ecuación |
|---|---|
| La arena es el doble del cemento | **a = 2c** |
| Entre los dos suman 300 kg | **a + c = 300** |

## Resolver

Es el sistema más simple de todo el TP: **no hace falta ningún método complicado**, alcanza con sustituir.

**Paso 1.** Reemplazar a = 2c en la suma: 2c + c = 300

**Paso 2.** Juntar: 3c = 300

**Paso 3.** Despejar: **c = 100**

**Paso 4.** Volver: a = 2 · 100 = **a = 200**

## Verificar

200 = 2 · 100 ✓ (la arena es el doble) y 200 + 100 = 300 ✓ (el total entregado).

## Respuesta

Se necesitan **200 kg de arena y 100 kg de cemento**.

## Dónde se rompe

| Error | Corrección |
|---|---|
| Plantear a + c = 300 y c = 2a | El doble es la **arena**, no el cemento: leé «la cantidad de arena sea el doble de la de cemento» |
| Dividir 300 por 2 | 150 y 150 no cumplen que una sea el doble de la otra |
| Usar un método largo | Con dos ecuaciones así, sustituir es lo más rápido |

---

# Punto 6 — Los sistemas

El TP numera 1, 2, 4 y 5. **No hay ítem 3**: pasó del 2 al 4 (parece que se borró al editar el documento). No te falta nada.

| Ítem | Sistema | Solución |
|---|---|---|
| 6.1 | 2x + 3y = −1 ; 3x + 4y = 0 | **x = 4, y = −3** |
| 6.2 | (x + y)/2 = x − 1 ; (x − y)/2 = y + 1 | **x = 2, y = 0** |
| 6.4 | (x + 3y)/2 = 5 ; 4 − (2x − y)/2 = 1 | **x = 4, y = 2** |
| 6.5 | 3x + 2y = 7 ; 4x − 3y = −2 | **x = 1, y = 2** |

## 6.1 — El mismo sistema por los cinco métodos

**2x + 3y = −1** es la ecuación (1) y **3x + 4y = 0** es la (2).

### Método 1 — Sustitución

De (2): 3x = −4y → **x = −4y/3**

En (1): 2(−4y/3) + 3y = −1 → −8y/3 + 3y = −1 → −8y/3 + 9y/3 = −1 → **y/3 = −1** → **y = −3**

Volviendo: x = −4(−3)/3 = 12/3 = **x = 4**

### Método 2 — Igualación

Despejo x en las dos:

- De (1): 2x = −1 − 3y → **x = (−1 − 3y)/2**
- De (2): 3x = −4y → **x = −4y/3**

Igualo: (−1 − 3y)/2 = −4y/3 → −3(1 + 3y) = −8y → −3 − 9y = −8y → **−3 = y** → **y = −3**

Volviendo: x = −4(−3)/3 = **x = 4**

### Método 3 — Reducción

Multiplico (1) por 3 y (2) por 2 para igualar los coeficientes de x:

- 3 · (2x + 3y = −1) → **6x + 9y = −3**
- 2 · (3x + 4y = 0) → **6x + 8y = 0**

Resto miembro a miembro: (6x − 6x) + (9y − 8y) = −3 − 0 → **y = −3**

Reemplazo en (2): 3x + 4(−3) = 0 → 3x = 12 → **x = 4**

### Método 4 — Determinantes

| Determinante | Cálculo | Valor |
|---|---|---|
| D | (2)(4) − (3)(3) = 8 − 9 | **−1** |
| Dₓ | (−1)(4) − (3)(0) = −4 − 0 | **−4** |
| D_y | (2)(0) − (−1)(3) = 0 + 3 | **3** |

x = Dₓ / D = −4 / −1 = **4** · y = D_y / D = 3 / −1 = **−3**

### Método 5 — Gráfico

Despejo y en las dos y armo una tabla de valores.

**Recta (1):** 2x + 3y = −1 → y = (−1 − 2x)/3

| x | −2 | 1 | 4 |
|---|---|---|---|
| y | 1 | −1 | −3 |

**Recta (2):** 3x + 4y = 0 → y = −3x/4

| x | −4 | 0 | 4 |
|---|---|---|---|
| y | 3 | 0 | −3 |

Las dos rectas se cruzan en el punto **(4, −3)**. Es el mismo resultado que dio todo lo anterior.

> **Para qué sirve el gráfico si ya tenés el número:** para ver si el sistema es compatible determinado (una sola intersección), indeterminado (las rectas coinciden) o incompatible (rectas paralelas que nunca se cruzan). El parcial tiene una pregunta de teoría justamente sobre eso: en un **compatible determinado**, las rectas se cortan en un único punto → **VERDADERO**.

## 6.2 — Sustitución con fracciones

**(x + y)/2 = x − 1** es (1) y **(x − y)/2 = y + 1** es (2).

### Paso 0: sacar denominadores primero

Multiplico (1) por 2: x + y = 2x − 2 → ordenando, **−x + y = −2** → **y = x − 2**

Multiplico (2) por 2: x − y = 2y + 2 → ordenando, **x − 3y = 2**

> Este paso 0 es el que evita el 90 % de los errores de signo. Si te ponés a despejar con las fracciones adentro, se te va un signo y no sabés dónde.

### Resolver

Reemplazo y = x − 2 en x − 3y = 2:

x − 3(x − 2) = 2 → x − 3x + 6 = 2 → −2x = −4 → **x = 2**

Volviendo: y = 2 − 2 = **y = 0**

### Verificar

| Ecuación | Reemplazo | Resultado |
|---|---|---|
| (x + y)/2 = x − 1 | (2 + 0)/2 = 1 ; 2 − 1 = 1 | **1 = 1** ✓ |
| (x − y)/2 = y + 1 | (2 − 0)/2 = 1 ; 0 + 1 = 1 | **1 = 1** ✓ |

**Solución: x = 2, y = 0.**

## 6.4 — Reducción con fracciones

**(x + 3y)/2 = 5** es (1) y **4 − (2x − y)/2 = 1** es (2).

### Paso 0: sacar denominadores

(1) por 2: **x + 3y = 10**

(2): cuido el 4, que no tiene denominador. Multiplico todo por 2: 8 − (2x − y) = 2 → 8 − 2x + y = 2 → ordenando, **−2x + y = −6**

> El error típico acá es multiplicar por 2 sólo la fracción y olvidarse del 4 y del 1. Se multiplica **toda** la ecuación.

### Resolver

Queda x + 3y = 10 y −2x + y = −6.

De la segunda: **y = 2x − 6**

Reemplazo en la primera: x + 3(2x − 6) = 10 → x + 6x − 18 = 10 → 7x = 28 → **x = 4**

Volviendo: y = 2(4) − 6 = **y = 2**

### Verificar

| Ecuación | Reemplazo | Resultado |
|---|---|---|
| (x + 3y)/2 = 5 | (4 + 6)/2 = 10/2 | **5** ✓ |
| 4 − (2x − y)/2 = 1 | 4 − (8 − 2)/2 = 4 − 3 | **1** ✓ |

**Solución: x = 4, y = 2.**

## 6.5 — Los cinco métodos otra vez

**3x + 2y = 7** es (1) y **4x − 3y = −2** es (2).

### Sustitución

De (1): **y = (7 − 3x)/2**

En (2): 4x − 3(7 − 3x)/2 = −2 → multiplico todo por 2 → 8x − 21 + 9x = −4 → 17x = 17 → **x = 1**

Volviendo: y = (7 − 3)/2 = **y = 2**

### Igualación

De (1): **y = (7 − 3x)/2** · De (2): 3y = 4x + 2 → **y = (4x + 2)/3**

Igualo: (7 − 3x)/2 = (4x + 2)/3 → 3(7 − 3x) = 2(4x + 2) → 21 − 9x = 8x + 4 → 17 = 17x → **x = 1** → **y = 2**

### Reducción

(1) × 3 → **9x + 6y = 21** · (2) × 2 → **8x − 6y = −4**

Sumo miembro a miembro (los y se cancelan): 17x = 17 → **x = 1**

Reemplazo en (1): 3 + 2y = 7 → **y = 2**

> Acá conviene **sumar** y no restar, porque los coeficientes de y ya tienen signos opuestos. Elegir bien el multiplicador es la mitad del método.

### Determinantes

| Determinante | Cálculo | Valor |
|---|---|---|
| D | (3)(−3) − (2)(4) = −9 − 8 | **−17** |
| Dₓ | (7)(−3) − (2)(−2) = −21 + 4 | **−17** |
| D_y | (3)(−2) − (7)(4) = −6 − 28 | **−34** |

x = −17 / −17 = **1** · y = −34 / −17 = **2**

### Gráfico

**Recta (1):** y = (7 − 3x)/2 → pasa por (1, 2), (3, −1) y (−1, 5)

**Recta (2):** y = (4x + 2)/3 → pasa por (1, 2), (−2, −2) y (4, 6)

Se cruzan en **(1, 2)**.

## Dónde se rompe (punto 6)

| Error | Corrección |
|---|---|
| Resolver con fracciones sin sacar denominadores | Multiplicá **toda** la ecuación por el denominador, antes de despejar |
| Multiplicar por 2 sólo la fracción | El 4 y el 1 también se multiplican |
| Restar cuando había que sumar (reducción) | Mirá los signos: si son opuestos, sumá |
| Cambiar un signo al pasar un término | Reemplazá y verificá **siempre**: te das cuenta al toque |
| Que los cinco métodos den distinto | No es el método, son las cuentas: buscá el error en el que difiere |

---

# Checklist antes de entregar

Recorré esto punto por punto cuando termines. Son los errores que la profesora marcó en el parcial.

| ✔ | Control |
|---|---|
| ☐ | En el Venn resté la intersección **antes** de dibujar (no puse 60 y 45 con 20 en el medio) |
| ☐ | El total del conjunto lo saqué como unión, no como suma de los dos círculos |
| ☐ | En los intervalos respeté abierto/cerrado, y el infinito va con **paréntesis** |
| ☐ | Dibujé la recta numérica con ● lleno y ○ hueco donde corresponde |
| ☐ | En el producto cartesiano el **primer** elemento del par sale del **primer** conjunto |
| ☐ | Conté los pares multiplicando (4 · 5 = 20) y los grafiqué todos |
| ☐ | En los problemas de planteo definí las variables y las nombré en la respuesta |
| ☐ | Escribí las **unidades** ($, kg) en el resultado final |
| ☐ | Verifiqué cada sistema reemplazando en las dos ecuaciones |
| ☐ | En los sistemas con fracciones saqué denominadores **primero** |
| ☐ | Cuando el TP pide varios métodos, los cinco dan el mismo par (x, y) |

---

# Qué sigue: el parcial real

El TP te deja listo para **seis de los siete bloques** del parcial. Falta uno: **inecuaciones**, que no está en el TP ni en los apuntes, pero sí salió en el examen (con y sin valor absoluto). Eso está en el **§6** del resumen.

El parcial tiene **dos temas** con la misma estructura:

| # | Bloque | Dónde practicarlo |
|---|---|---|
| 1 | Preguntas de teoría (V/F y múltiple opción) | Guía «Lo más importante del primer parcial» |
| 2 | Operaciones con conjuntos + Venn | Punto 1 de este TP |
| 3 | Inecuaciones (con y sin valor absoluto) | §6 del resumen |
| 4 | Sistema de ecuaciones (plantear y resolver) | Puntos 4 y 5 de este TP |
| 5 | Conjunto parte y producto cartesiano | Punto 3 de este TP |
| 6 | Producto cartesiano y gráfico | Punto 3 de este TP |
| 7 | El problema final (el más difícil, con descuento) | §7.8 del resumen |

Cuando termines el TP, avisame y armamos el **simulacro completo**: dos temas, mismas consignas que el parcial real, con corrección.
