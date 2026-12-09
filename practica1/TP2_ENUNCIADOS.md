# TP N.º 2 — Vectores, Matrices y Determinantes

> **Fuente:** `TRABAJO PRÁCTICO Vectores, Matrices, Determinantes.docx (3) (2).pdf` — 7 páginas, IFTS N.º 11, docente Karina Arceri.
>
> **Qué es este cuaderno.** El TP completo **transcripto** — incluidos los puntos 14 a 17, que en el PDF original están como **imagen** y no se pueden copiar. Al lado de cada punto, la sección del resumen donde está la teoría. Es el mapa de trabajo: primero esto, después resolvemos punto por punto en el chat.
>
> **Estructura del TP:** puntos **1 a 11** vectores · punto **12** teoría (12 subpuntos) · punto **13** ausente en el original · puntos **14 a 17** operaciones con matrices y determinantes · puntos **18 a 21** situaciones problemáticas.

---

# Bloque A — Vectores (puntos 1 a 11)

## Punto 1 — Producto de un escalar por un vector

> *Calcular el producto del escalar por un vector, graficar:*
> **A:** (3, 4) · 2
> **B:** (3, 4) · (−1)

**Qué pide:** multiplicar cada componente por el escalar y graficar los dos vectores.
**Teoría:** §1.7
**Ojo:** con escalar negativo, el vector sale **en sentido contrario** — son opuestos.

## Punto 2 — Magnitud del vector

> *Hallar la magnitud del vector, graficar:*

| | a | b | c |
|---|---|---|---|
| **A)** | 3 | 4 | ? |
| **B)** | 16 | 8 | ? |
| **C)** | 6 | 8 | ? |

**Qué pide:** Pitágoras con las dos componentes. **Teoría:** §1.5

## Punto 3 — Magnitud con situación problemática (el cable)

> *Una empresa de construcción necesita instalar un cable de seguridad entre dos puntos de una estructura. Para determinar la longitud mínima del cable, se representa la posición del segundo punto respecto del primero mediante un vector.*
> *El segundo punto se encuentra **120 metros** en dirección horizontal y **90 metros** en dirección vertical respecto del primer punto.*
> *Donde: x es el desplazamiento horizontal en metros; y es el desplazamiento vertical en metros.*
>
> **Consigna:** calcule la magnitud del vector, que representa la longitud del cable necesaria para unir ambos puntos.

**Teoría:** §1.5. Los datos son los **catetos**; el vector es la **hipotenusa**.

## Punto 4 — Magnitud de un vector dado + interpretar

> *Un dron realiza un vuelo de inspección sobre un cultivo. Desde su punto de partida se desplaza **80 metros** hacia el este y **150 metros** hacia el norte. El vector que representa el desplazamiento del dron es:* **D = (80, 150)**
>
> **Consignas:**
> 1. Calcule la magnitud del vector D.
> 2. **Interprete** el resultado obtenido en el contexto de la situación.

**Teoría:** §1.5 y §1.1. *Interpretar* = decir que es la **distancia en línea recta**, no la suma de los tramos.

## Punto 5 — Distancia entre dos puntos

> *Distancia entre 2 puntos, graficar. Resolver:*

```
A: (5, 4)        d(A,B)
B: (−3, 4)       d(B,C)
C: (5, 2)        d(C,D)
D: (−3, 1)       d(A,C)
                 d(B,D)
```

**Teoría:** §1.8. Cada distancia es un número, no un par.
**Atajo:** si los dos puntos comparten la misma x o la misma y, la distancia es **una resta**.

## Punto 6 — Distancia y punto medio

> *Una universidad está diseñando un nuevo espacio de estudio al aire libre. Para instalar una estación de carga para dispositivos electrónicos, se busca ubicarla en un punto que esté exactamente a la misma distancia de dos sectores del campus.*
> *Las coordenadas de los dos sectores son:* **Sector A: (3, 2)** · **Sector B: (11, 8)**
>
> **Consignas:**
> 1. Calcule la distancia entre los puntos A y B.
> 2. Determine las coordenadas del punto medio entre A y B.
> 3. Grafique los puntos A y B en el plano cartesiano.
> 4. Ubique el punto medio y verifique **visualmente** que se encuentra a igual distancia de ambos.

**Teoría:** §1.8 y §1.9. **Dos respuestas distintas**: la distancia es un **número**, el punto medio es un **par ordenado**.

## Punto 7 — Suma de vectores, graficar

> *Realizar gráficamente la suma de los siguientes vectores:* **(A + B)** ; **(C + D)**

```
A: (3, 4)        C: (−4, 5)
B: (5, 2)        D: (8, −3)
```

**Teoría:** §1.6. Método **punta-cola** y verificación sumando componentes.

## Punto 8 — Suma de tres vectores (cuadras)

> *María es una estudiante de física que está aprendiendo sobre operaciones con vectores. Su profesor le ha pedido que calcule la posición final de un objeto que se mueve en tres direcciones diferentes a partir de sus coordenadas (X, Y), comenzando desde el punto (0, 0).*
> *El objeto se mueve primero **4 cuadras hacia el este y 3 hacia el norte**, luego **7 cuadras hacia el este y 1 hacia el norte** y para finalizar caminó **3 cuadras al este y 2 hacia el sur**. ¿Cuáles son las coordenadas (X, Y) finales del objeto?*

**Teoría:** §1.6. Traducir cada tramo a vector: **este = +x** · **norte = +y** · **oeste = −x** · **sur = −y**.

## Punto 9 — Suma de tres vectores (robot)

> *Una empresa de mensajería utiliza un robot para distribuir paquetes dentro de un centro logístico. El robot comienza su recorrido en el punto (0, 0) del plano cartesiano y realiza los siguientes desplazamientos:*
> - *Primero, avanza **6 metros hacia el este**.*
> - *Luego, se desplaza **4 metros hacia el norte**.*
> - *Finalmente, avanza **3 metros hacia el oeste**.*
>
> **Consignas:**
> - Represente gráficamente cada recorrido mediante vectores.
> - Indique las coordenadas de la **posición final** del robot.

**Teoría:** §1.6. **Ojo con el oeste:** va en x **negativo**.

## Punto 11 — Punto medio

> *Hallar el punto medio a través de la fórmula y gráficamente de:* **(A y B)** · **(C y D)** · **(E y F)**

```
A: (1, 4)        C: (3, 5)        E: (−3, −5)
B: (5, 8)        D: (11, 13)      F: (5, 8)
```

**Teoría:** §1.9. Sumar las x, sumar las y, dividir por 2. **Puede dar fracción o decimal** — y está bien.

> **Nota sobre la numeración:** el original salta del 9 al 11 y no trae punto 10 ni punto 13.

---

# Bloque B — Teoría (punto 12)

Doce preguntas para responder por escrito. En el resumen del 2.º parcial están todas contestadas en la **sección 5**, y en el formato en que se toma: **Verdadero/Falso**.

## Vectores

| | Pregunta |
|---|---|
| **a)** | ¿Qué es un vector? |
| **b)** | ¿Cuáles son sus componentes? |
| **c)** | ¿Cuándo dos vectores son **equipolentes**? |
| **d)** | ¿Cuándo dos vectores son **opuestos**? |
| **e)** | ¿Cuándo dos vectores son **concurrentes**? |
| **f)** | ¿Cuándo dos vectores son **ortogonales**? |

## Matrices

| | Pregunta |
|---|---|
| **g)** | Defina **matriz nula**. |
| **h)** | ¿Cuál es la diferencia entre una **magnitud escalar** y una **magnitud vectorial**? |
| **i)** | Explicar cómo se **clasifica** una matriz cuadrada, dar un ejemplo. |
| **j)** | Defina **matriz opuesta**. |
| **k)** | Defina los **cuatro casos de equivalencia** de matrices. |
| **l)** | Defina **matriz traspuesta**. |

**Teoría:** §5 (definiciones), §2.3, §2.5, §2.7, §2.8, §2.10.

---

# Bloque C — Operaciones con matrices (puntos 14 a 17)

> **Estas matrices en el PDF original están como imagen.** Acá van transcriptas, que es la única forma de trabajarlas.

## Punto 14 — Suma, resta y producto

```
        ⎛2  0  1⎞              ⎛1  0  1⎞
    A = ⎜3  0  0⎟          B = ⎜1  2  1⎟
        ⎝5  1  1⎠              ⎝1  1  0⎠
```

> **Calcular:**
> **a)** A + B
> **b)** A − B
> **c)** A · B
> **d)** B · A

**Teoría:** §2.4 (suma/resta) y §2.6 (producto).
**Ojo:** **A · B y B · A NO dan lo mismo.** El orden importa en el producto de matrices. Y si el producto no es posible por los órdenes, hay que decirlo.

## Punto 15 — Producto A · B

```
        ⎛ 1   2⎞              ⎛ 2   0   1⎞
    A = ⎜−1   0⎟          B = ⎝−5   2   3⎠
        ⎝−3  −1⎠
```

**Teoría:** §2.6. A es **3×2** y B es **2×3**, así que el producto es **3×3**.

## Punto 16 — Determinante por Sarrus

```
        ⎛3   2  −3⎞              ⎛ 2  −3   1⎞
    A = ⎜7  −1   0⎟          B = ⎜−3   5   7⎟
        ⎝2  −4   5⎠              ⎝ 1   7  −1⎠
```

**Teoría:** §3.3.
> **Requisito de corrección:** hay que mostrar las **dos filas agregadas** abajo. Sin procedimiento, el ejercicio se considera incompleto.

## Punto 17 — Determinante por Laplace

```
        ⎛ 1   2   3⎞              ⎛ 1   2   1   2⎞
    A = ⎜−5   5   0⎟          B = ⎜ 1   2   3   4⎟
        ⎝−2  −3  −1⎠              ⎜−1   3   3  −1⎟
                                   ⎝ 2   2   1   1⎠
```

**Teoría:** §3.4.
> **A es 3×3** (se puede hacer por Sarrus o Laplace) · **B es 4×4**, así que **Laplace es obligatorio** — y conviene elegir la fila o columna con más ceros.

---

# Bloque D — Situaciones problemáticas (puntos 18 a 21)

> **El patrón:** los cuatro puntos son el **mismo ejercicio dos veces** — primero un **sistema 3×3 por determinantes** (Cramer) y después un **producto de matrices**. Si entendés uno, entendés los cuatro.

## Punto 18 — El supermercado

> *¡¡¡Ahora a pensar!!! Plantear en forma de matriz y resolver por el método de determinantes:*
>
> *Fernando, Paula y Ana fueron al super. Se sabe que Fernando gastó **$578**, mientras que Paula gastó **$193** y Ana **$227**.*
> *El detalle de las compras en unidades es el siguiente:*
> - *Gaseosas: Fernando **7u**, Paula **3u** y Ana **4u**.*
> - *Arroz: Fernando **6u**, Paula **1u** y Ana **3u**.*
> - *Yerba: Fernando **8u**, Paula **3u** y Ana **2u**.*
>
> **Hallar el valor unitario de gaseosas, arroz y yerba.**

**Teoría:** §4.1. Tres personas = **tres ecuaciones**; los tres precios unitarios son las **incógnitas**.

## Punto 19 — Indumentaria deportiva

> *Una fábrica textil produce los siguientes artículos: **Remeras, Shorts y Calzas**. Los costos totales de materia prima por unidad de producto son: Remera **$850**, Short **$620** y Calza **$1.100**.*
>
> *Requerimientos técnicos:*
> - *Remera: **2 metros** de tela, **1 bobina** de hilo, **0 cierres**.*
> - *Short: **1 metro** de tela, **2 bobinas** de hilo, **1 cierre**.*
> - *Calza: **3 metros** de tela, **2 bobinas** de hilo, **0 cierres**.*
>
> **Se pide:**
> 1. Plantear el **sistema de ecuaciones** y calcular, mediante el **método de determinantes**, el precio unitario del metro de tela, la bobina de hilo y el cierre.
> 2. La fábrica recibe un pedido de una tienda: **50 Remeras, 30 Shorts y 40 Calzas**. Organice los datos y calcule la cantidad total de cada insumo necesario mediante el **producto de matrices**.

**Teoría:** §4.1 y §4.2. En la parte 2, el resultado se **interpreta**: cuántos metros, cuántas bobinas y cuántos cierres.

## Punto 20 — Ensambladora de dispositivos

> *Una empresa ensambla tres dispositivos: **Laptops, Tablets y Consolas**. Los costos de los componentes por equipo son: Laptop **$15.000**, Tablet **$8.000** y Consola **$12.000**.*
>
> *Insumos necesarios:*
> - *Laptop: **3** microprocesadores, **2** módulos de memoria, **1** placa de video.*
> - *Tablet: **1** microprocesador, **1** módulo de memoria, **0** placas de video.*
> - *Consola: **2** microprocesadores, **2** módulos de memoria, **2** placas de video.*
>
> **Se pide:**
> 1. Establecer la matriz y hallar el **costo individual de cada componente**.
> 2. Se deben abastecer dos sucursales:
>    - **Sucursal A:** 10 Laptops, 20 Tablets, 5 Consolas.
>    - **Sucursal B:** 15 Laptops, 10 Tablets, 15 Consolas.
>    - Plantee la matriz de pedidos y resolver a través de **producto de matrices**.

**Teoría:** §4.1 y §4.2. Dos sucursales = **dos filas**; el resultado tiene **una fila por sucursal**.

## Punto 21 — Jugos naturales

> *Una planta elabora tres mezclas especiales: **Energético, Vitamínico y Detox**. Los costos de producción por litro son: Energético **$450**, Vitamínico **$520** y Detox **$610**.*
>
> *Requerimientos técnicos (unidades de fruta por litro):*
> - *Energético: **5** de Naranja, **2** de Jengibre, **1** de Miel.*
> - *Vitamínico: **4** de Naranja, **4** de Jengibre, **2** de Miel.*
> - *Detox: **3** de Naranja, **5** de Jengibre, **4** de Miel.*
>
> **Se pide:**
> 1. Utilizando el **método de matrices**, calcular el **valor unitario de cada insumo** (Naranja, Jengibre, Miel).
> 2. La empresa debe planificar la producción para tres eventos distintos:
>    - **Evento 1:** 100 litros de Energético, 50 de Vitamínico, 80 de Detox.
>    - **Evento 2:** 60 litros de Energético, 90 de Vitamínico, 40 de Detox.
>    - **Evento 3:** 120 litros de Energético, 30 de Vitamínico, 100 de Detox.
>
>    Plantee las matrices y calcule mediante producto de matrices los resultados. Luego **interprete** los resultados de la matriz resultante.

**Teoría:** §4.1 y §4.2. Los precios **pueden dar fracciones** — se deja la fracción exacta.

---

# Lo que dijo la profesora sobre el examen del 2.º parcial

De las clases transcriptas (resumen §0):

| | |
|---|---|
| **Teoría** | Un punto dividido en **4 subpuntos (A, B, C, D)**, para responder **V/F** o elegir opción |
| **Teoría aplicada** | Va **dentro de la práctica**: «resuelva A + B y al resultado aplíquele la opuesta», «resten A − B y apliquen la traspuesta», «multipliquen A · B y apliquen un caso de equivalencia» |
| **Se corrige el desarrollo** | Un ejercicio sin procedimiento se considera **incompleto**: hay que mostrar la fila elegida en Laplace, las matrices de 2×2, o las dos filas agregadas en Sarrus |
| **Calculadora** | Llevarla |
| **Matriz más grande** | **3×3** en el examen (la 4×4 del TP es sólo para practicar) |
| **Vectores** | Siempre se pide **graficar** |
| **La recta** | La **ecuación de la recta NO entra**; sí reconocer horizontales, verticales e inclinadas |
| **Fechas** | 2.º parcial **20/11** · recuperatorio **27/11** |

---

# Cómo lo vamos a trabajar

Igual que el TP del 1.º: **punto por punto en el chat**, vos resolvés y yo corrijo. El orden que conviene:

1. **Vectores (1 a 11)** — es lo más rápido y lo que más se pregunta con gráfico.
2. **Teoría (12)** — doce definiciones para tener claras antes del V/F.
3. **Matrices (14 y 15)** — suma, resta y producto.
4. **Determinantes (16 y 17)** — Sarrus y Laplace.
5. **Los cuatro problemas (18 a 21)** — Cramer y producto de matrices.

Y una advertencia de arranque: según el resumen, **los puntos 18 a 21 son el mismo ejercicio cuatro veces**. Si sale el 18, salen los otros tres.
