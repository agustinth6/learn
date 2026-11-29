# Resumen del primer parcial

**Alcance:** clases 1 a 6 de la planilla, anteriores a «Parcial 1º» en la clase 7. La lógica secuencial, los flip-flops y assembly comienzan después y no forman parte de este resumen. Los ejercicios desarrollados aquí son **ejemplos propios**, no afirmaciones sobre el enunciado exacto de un TP o parcial.

**Cómo usarlo:** primero entendé las puertas y reglas; después practicá pasar entre circuito, expresión y tabla; por último trabajá conversiones y dispositivos. Los temas a continuación siguen la planilla, no son una predicción de lo que va a tomar el docente.

**Aclaración al contrastar con las clases grabadas:** la planilla es orientativa y no coincide necesariamente con el ritmo real. En la [clase del 8 de octubre](https://www.youtube.com/watch?v=6YOUF4gncW4), el profesor dice al comenzar que el primer parcial incluye lo explicado hasta ese día, menciona multiplexores, demultiplexores y codificadores, y plantea que **probablemente dejaría la ALU para el segundo parcial**. Esto es una intención expresada al comienzo, no una verificación de todo lo sucedido después en la clase. La sección 10 se conserva por figurar en la planificación, pero debe tomarse como **complementaria y de alcance por confirmar**, no como contenido confirmado del primer parcial de esta cursada. Tampoco se verificó aquí cuándo se explicaron los buses. Priorizá las secciones 2 a 9 y contrastá el límite con el material o indicación final del docente.

Las grabaciones identificadas antes del parcial son del 20 y 27 de agosto; 3, 10 (dos partes), 17 y 24 de septiembre; y 1 y 8 de octubre. Sus fechas no equivalen automáticamente a los números de clase de la planilla. Esta comparación se basa en fragmentos disponibles de transcripciones automáticas, no en la revisión completa de las grabaciones ni de todos sus diagramas.

## 1. Computadora e información

### Componentes principales

- **CPU:** ejecuta instrucciones y coordina operaciones; incluye, entre otros bloques, una unidad aritmético-lógica (ALU).
- **Memoria RAM:** almacena temporalmente datos e instrucciones en uso; en general es volátil, pierde su contenido al apagar.
- **Almacenamiento:** SSD, disco rígido u otros medios conservan archivos y programas sin alimentación.
- **Placa madre:** interconecta CPU, memoria y periféricos mediante conexiones, buses y controladores.
- **Fuente:** transforma y suministra la energía eléctrica apropiada. **Periféricos:** teclado, pantalla, mouse, etc., permiten entrada y/o salida de información. La GPU se especializa en procesamiento gráfico y otros cálculos paralelos.
- **Firmware:** software almacenado de forma persistente en un dispositivo para inicializarlo o controlarlo; BIOS/UEFI son ejemplos. Al encender, el firmware inicializa hardware y busca un dispositivo de arranque. No confundir el firmware con el chip donde está almacenado.
- **Driver o controlador:** software que permite al sistema operativo comunicarse con un dispositivo específico. **Sistema operativo:** administra recursos y ofrece servicios a los programas. **Aplicación:** programa que utiliza esos servicios para una tarea del usuario.

Una aplicación puede compilarse a **código nativo** de una arquitectura; otras se compilan a código intermedio ejecutado por una máquina virtual, o se interpretan. Un **script** es un programa habitualmente ejecutado por un intérprete; estas categorías pueden combinarse. Una **interfaz gráfica** usa ventanas y controles; una **terminal** permite interactuar mediante comandos y texto.

### Bit, byte y representación

Un **bit** es una unidad de información con dos valores posibles, 0 y 1. Un **byte** contiene 8 bits y admite 256 combinaciones. Con n bits hay 2^n patrones, independientemente del significado que se les dé. Sin signo se representan enteros de 0 a 2^n − 1. El mismo patrón puede representar un número, una instrucción, un carácter o una señal según la convención.

Las computadoras representan valores lógicos con estados físicos, por ejemplo rangos de tensión; no son literalmente «números» dentro del cable. 0 y 1 son una abstracción de dos estados distinguibles. No confundir **b** de bit con **B** de byte: 8 b = 1 B. 1 KiB = 1024 B; 1 KB decimal = 1000 B.

## 2. Lógica combinacional y compuertas

En un circuito **combinacional ideal** la salida depende de las entradas actuales, no de un estado previo. Para cada combinación de entradas hay un resultado definido. Las puertas físicas tienen retardos, aunque para una tabla estática se los ignore.

Notación: `A'` = NOT A; `A.B` = A AND B; `A+B` = A OR B; `A XOR B` = OR exclusiva. El punto puede omitirse: `AB`. En Boole `+` no es suma aritmética: `1+1=1`. Prioridad habitual: paréntesis, NOT, AND, OR. Respetá siempre la extensión de cada negación.

| A | B | AND | OR | NAND | NOR | XOR | XNOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |

NOT invierte: `0' = 1`, `1' = 0`. AND vale 1 si todas sus entradas valen 1; OR inclusiva si al menos una vale 1. NAND y NOR niegan la salida AND y OR respectivamente. Para dos entradas XOR vale 1 si son distintas y XNOR si son iguales. Con más de dos entradas, una XOR encadenada indica **paridad impar**, no simplemente «no todas iguales».

Una burbuja en el símbolo de una puerta indica inversión en ese punto. Por ejemplo, burbuja en la salida de AND implica NAND; en la entrada invierte solo esa entrada. NAND y NOR son universales: es posible construir cualquier función booleana usando solo una de ellas.

## 3. Tablas de verdad y lectura de circuitos

Con n entradas independientes hay **2^n filas**; 3 entradas producen 8 y 5 entradas 32. Para A, B, C en orden binario, C alterna cada fila, B cada 2 y A cada 4. Dibujá columnas intermedias para no saltarte compuertas.

**Método:** 1) identificá entradas distintas y salida; 2) listá todas las combinaciones; 3) seguí las conexiones desde las entradas y calculá cada puerta; 4) registrá la salida; 5) verificá que no faltan filas y que respetaste las inversiones. Si hay varias salidas, cada una necesita su columna.

Ejemplo propio: un circuito calcula primero `X=A.B` y luego `Z=X+C'`; por tanto `Z=A.B+C'`.

| A | B | C | A.B | C' | Z |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 1 |

Atajo razonado: si la última puerta es OR, cualquier entrada igual a 1 fuerza salida 1; si es AND, cualquier 0 fuerza salida 0. Hay que considerar todos los caminos y completar por descarte solo cuando se hayan cubierto todos los casos pertinentes.

## 4. Álgebra de Boole y simplificación

Las reglas valen para variables lógicas, no para operaciones aritméticas comunes. En los siguientes pares se muestra la versión dual de cada propiedad.

| Regla | Expresiones |
|---|---|
| Identidad | `A+0=A` ; `A.1=A` |
| Dominación | `A+1=1` ; `A.0=0` |
| Idempotencia | `A+A=A` ; `A.A=A` |
| Complemento | `A+A'=1` ; `A.A'=0` |
| Doble negación | `(A')'=A` |
| Conmutativa | `A+B=B+A` ; `AB=BA` |
| Asociativa | `(A+B)+C=A+(B+C)` ; `(AB)C=A(BC)` |
| Distributiva | `A(B+C)=AB+AC` ; `A+BC=(A+B)(A+C)` |
| Absorción | `A+AB=A` ; `A(A+B)=A` |
| De Morgan | `(AB)'=A'+B'` ; `(A+B)'=A'B'` |

De Morgan **invierte cada término y cambia AND por OR o viceversa**. Si se niega un grupo, no alcanza con cambiar solo una variable. Ejemplo: `(A+B')'=A'.B`.

**Ejemplo de simplificación:** `Z=AB+AB'+C` = `A(B+B')+C` = `A.1+C` = `A+C`. El circuito original puede reemplazarse por una OR entre A y C, pues sus tablas coinciden. Otra útil: `A+A'B=(A+A')(A+B)=A+B`.

**Dualidad:** para obtener el dual de una expresión intercambiá AND con OR y 0 con 1, conservando variables y negaciones: el dual de `A(B+0)` es `A+B.1`. Una identidad válida mantiene su validez al dualizar **ambos lados**. El dual de una función no es lo mismo que su negación: se calcula como `f_dual(A,B,...)= [f(A',B',...)]'`. En una tabla negá las entradas y la salida de cada fila y reordená las filas: la AND se transforma en OR.

### Expresión y diagrama

Para pasar de **circuito a expresión**, nombrá la salida de cada puerta en orden: una NOT sobre A produce `A'`, una AND de A' y B produce `A'B` y una OR posterior con C produce `A'B+C`. Incluí los paréntesis necesarios.

Para pasar de **expresión a circuito**, ubicá la operación final y descomponé los operandos. Si `Z=(A+B).C'`, necesitás una OR para A y B, una NOT para C y una AND final que recibe ambas salidas. Una expresión simplificada y la original pueden tener diagramas diferentes pero la misma tabla.

## 5. Síntesis: de tabla a expresión y circuito

Una función booleana puede describirse mediante tabla, expresión o circuito. Para diseñarla desde una tabla completa se puede buscar los **unos** o los **ceros**. Las dos formas deben dar exactamente la misma salida para cada combinación.

### Suma de productos canónica: buscar unos

Para cada fila con salida 1, construí un **mintermino**: multiplicá todas las variables; la que vale 0 va negada y la que vale 1, directa. Sumá con OR todos los minterminos. Cada uno vale 1 solo en su fila. «Canónica» indica que cada término contiene todas las variables una vez.

### Producto de sumas canónico: buscar ceros

Para cada fila con salida 0, construí un **maxtermino**: sumá todas las variables; la que vale 0 va directa y la que vale 1, negada. Multiplicá con AND todos los maxterminos. Cada paréntesis vale 0 solo en su fila. Antes de simplificar, todos los términos incluyen todas las variables.

### Ejemplo completo propio

| A | B | Z |
|---|---|---|
| 0 | 0 | 1 |
| 0 | 1 | 0 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

Por unos: `Z=A'B'+AB'+AB`. Por el único cero, fila 01: `Z=(A+B')`. Son equivalentes: el primer resultado se simplifica a `B'(A'+A)+AB=B'+AB=(B'+A)(B'+B)=A+B'`. En el circuito canónico por unos se hacen NOT, una AND por fila y una OR final; por ceros, una OR por fila y una AND final. En el ejemplo simplificado basta una NOT para B y una OR con A.

En general conviene empezar por el grupo con menos filas, pero **menos filas canónicas no garantiza el circuito final mínimo** después de simplificar. Siempre comprobá con la tabla. Si todas las salidas son 0 o todas 1, la función es directamente la constante 0 o 1.

## 6. Sistemas de numeración y cambios de base

Un sistema posicional de base b usa b símbolos; cada posición pesa una potencia de b. Antes de la coma los pesos son `b^0, b^1, b^2...` hacia la izquierda; después son `b^-1, b^-2...` hacia la derecha. Para convertir a decimal sumá cada dígito por su peso.

| Base | Nombre | Dígitos posibles |
|---|---|---|
| 2 | binario | 0 y 1 |
| 8 | octal | 0 a 7 |
| 10 | decimal | 0 a 9 |
| 16 | hexadecimal | 0 a 9 y A a F, donde A=10 y F=15 |

`10` no significa siempre diez: `(10)₂=2`, `(10)₈=8`, `(10)₁₆=16`. Ejemplo con fracción: `(101,101)₂ = 4+1+1/2+1/8 = (5,625)₁₀`.

### De decimal a otra base

**Parte entera:** dividí sucesivamente por la base destino hasta que el cociente sea 0; leé los restos de abajo hacia arriba. Ejemplo 45 a binario: 45÷2 → cociente 22, resto 1; luego 22→11 r0; 11→5 r1; 5→2 r1; 2→1 r0; 1→0 r1. Resultado `(45)₁₀=(101101)₂`.

**Parte fraccionaria:** multiplicá por la base destino; anotá la parte entera obtenida en orden y seguí multiplicando la parte fraccionaria restante. Ejemplo: 0,625×2=1,25 → 1; 0,25×2=0,5 → 0; 0,5×2=1,0 → 1. Resultado `(0,625)₁₀=(0,101)₂`. Se unen las conversiones: `(45,625)₁₀=(101101,101)₂`.

No siempre termina: `(0,1)₁₀` es periódico en binario. Si se pide precisión finita, indicá cantidad de bits y si truncaste o redondeaste; el resultado puede ser aproximado.

### Conversión directa entre binario, octal y hexadecimal

Cada dígito octal corresponde a **3 bits** y cada hexadecimal a **4 bits**. Agrupá desde la coma hacia afuera, rellenando con ceros al extremo si hace falta. Ejemplo: `(101101,101)₂ = (55,5)₈ = (2D,A)₁₆`, porque `0010 1101,1010` equivale a `2 D,A`. Para pasar entre bases no relacionadas, se puede usar decimal como puente.

## 7. Aritmética binaria y números con signo

### Operaciones sin signo

Suma por columnas: `0+0=0`, `0+1=1`, `1+0=1`, `1+1=10`; el 0 queda y se acarrea 1. Si hay tres unos, `1+1+1=11`. Ejemplo: `1011+0110=10001` (11+6=17). Con solo 4 bits queda `0001` y carry 1: el resultado exacto no entra sin signo.

Para restar, se puede pedir prestado a la columna izquierda: `10₂−1₂=1₂`. Por ejemplo `1010−0011=0111`. Multiplicación: cada bit del multiplicador genera 0 o una copia del multiplicando desplazada; `101×11=101+1010=1111` (5×3=15). División binaria usa el mismo procedimiento de cociente y resto en base 2: `1100÷10=110` (12÷2=6).

### Signo y magnitud

Con n bits, el más significativo es el signo (0 positivo, 1 negativo); los restantes expresan la magnitud. En 4 bits `+5=0101`, `−5=1101`. Rango `−(2^(n−1)−1)` a `+(2^(n−1)−1)`. Hay **dos ceros**, `0000` y `1000`; la suma binaria común no se puede aplicar sin lógica adicional.

### Complemento a 1 (Ca1)

Para obtener el negativo, invertir todos los n bits del positivo: en 4 bits `+5=0101`, `−5=1010`. También hay dos ceros: `0000` y `1111`, y el rango coincide con signo y magnitud. En suma Ca1, si hay carry de salida se vuelve a sumar al bit menos significativo (acarreo circular); comprobar igualmente el rango.

### Complemento a 2 (Ca2)

Fijá primero el ancho n. Para negar invertí los n bits y sumá 1, conservando solo n bits. Con 4 bits: `+5=0101`, invertir `1010`, sumar 1 → `−5=1011`. El bit más significativo informa el signo; para leer un negativo podés aplicar Ca2 otra vez y colocar el signo menos. También podés sumar los pesos habituales y dar al bit más significativo peso `−2^(n−1)`.

- Rango Ca2: `−2^(n−1)` a `2^(n−1)−1`. Con 4 bits: −8 a +7; hay un único cero.
- Para restar `A−B`, sumar `A + Ca2(B)` con el mismo ancho y descartar el carry fuera de ese ancho. Ejemplo: 5−3: `0101+1101=1 0010` → `0010` = 2.
- **Overflow con signo:** ocurre al sumar dos positivos y obtener signo negativo, o dos negativos y obtener signo positivo. Ejemplo en 4 bits: `0111+0001=1000`, interpretado como −8; el 8 real no entra. El carry de salida por sí solo **no** determina overflow con signo. El resultado matemático fuera del rango no se representa correctamente.
- El mínimo negativo, por ejemplo `1000` = −8 en 4 bits, no tiene positivo representable en ese mismo ancho. Para ampliar un Ca2 se repite el bit de signo a la izquierda: `1011` (−5) → `11111011` en 8 bits.

## 8. Comparador y sumadores de un bit

### Comparador sin signo de un bit

Para entradas A y B, entrega tres indicadores excluyentes: `A>B`, `A=B`, `A<B`.

| A | B | A>B | A=B | A<B |
|---|---|---|---|---|
| 0 | 0 | 0 | 1 | 0 |
| 0 | 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |

Las expresiones son `A>B=A.B'`, `A=B=A'B'+AB = A XNOR B`, `A<B=A'.B`. La comparación de varios bits requiere considerar el peso de las posiciones, no solo comparar bits por separado.

### Medio sumador y sumador completo

El **medio sumador** suma A y B sin carry de entrada: `S=A XOR B` y `Cout=AB`. Para 1+1 devuelve suma 0 y carry 1; juntos representan `10₂`. No sirve solo para una columna que además recibe acarreo previo.

El **sumador completo** recibe A, B y `Cin`: `S=A XOR B XOR Cin`; `Cout=AB+Cin(A XOR B)`. Ejemplo A=1, B=0, Cin=1 → S=0, Cout=1. Encadenando Cout de una posición con Cin de la siguiente se suman palabras de varios bits; el acarreo propagado introduce demora.

## 9. Dispositivos combinacionales de selección

Una AND puede habilitar un dato: `D.E` es D si E=1 y 0 si E=0. Una XOR con control 0 deja pasar el dato y con control 1 lo invierte. Una OR combina señales, pero por sí sola no selecciona de forma segura entre entradas activas simultáneamente.

### Decodificador

Un decodificador completo de n entradas y `2^n` salidas activa una sola salida para cada código de entrada, si está habilitado. Aplicaciones: seleccionar una ubicación o dispositivo. Ejemplo activo alto 2 a 4, entradas A B:

| A | B | Y0 | Y1 | Y2 | Y3 |
|---|---|---|---|---|---|
| 0 | 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 | 1 |

`Y0=A'B'`, `Y1=A'B`, `Y2=AB'`, `Y3=AB`. Con habilitación activa alta E, cada salida se multiplica por E; si E=0, todas quedan en 0. Otros dispositivos pueden tener salidas o habilitación activas en bajo: leer el enunciado.

### Codificador

Convierte una entrada activa entre varias en su código binario. Uno 4 a 2, con solo una entrada activa `I0...I3`, produce 00, 01, 10 o 11 según la línea. En ese supuesto `Y1=I2+I3`, `Y0=I1+I3`. Si se activan varias, un **codificador con prioridad** elige según una regla especificada; el simple no garantiza una elección válida. Una salida **válido** distingue «ninguna entrada activa» de «I0 activa», que podrían presentar ambas el código 00.

### Multiplexor y demultiplexor

El **MUX** selecciona una de varias entradas de datos y la envía a una salida. Un MUX 4 a 1 usa dos selectores S1 S0: 00→D0, 01→D1, 10→D2, 11→D3. `Y=S1'S0'D0+S1'S0D1+S1S0'D2+S1S0D3`. No se está enviando el valor del selector sino el dato de la entrada elegida, que puede ser 0 o 1.

El **DEMUX** lleva una entrada D a una de varias salidas según los selectores; en un 1 a 4 activo alto las restantes salen 0. Por ejemplo con S1 S0=10, `Y2=D` y `Y0=Y1=Y3=0`. Ambos pueden construirse con decodificador y AND; el MUX además reúne las vías con OR. Para `2^n` vías se necesitan n selectores.

## 10. Complemento: ALU, buses y memoria direccionable (alcance por confirmar)

La **ALU** es un bloque que realiza operaciones aritméticas y lógicas sobre operandos según señales de control. En una ALU sencilla de 1 bit pueden entrar A, B, carry de entrada y bits de selección; puede entregar resultado, carry y/o indicador de igualdad. Cada diseño define sus operaciones y códigos: no memorices una combinación de control sin la tabla de la ALU dada. Varias etapas pueden operar sobre palabras más anchas. En los videos se muestra una ALU didáctica y también un integrado 74181: sus convenciones de modo no son necesariamente iguales.

Un **bus** agrupa líneas para comunicar componentes. En el modelo básico:

- **Direcciones:** el procesador o dispositivo maestro indica qué posición/dispositivo acceder; normalmente sale del maestro.
- **Datos:** transporta el dato leído o escrito; puede ser bidireccional.
- **Control:** señales que coordinan lectura, escritura, habilitación y respuesta; distintas líneas pueden tener distintos sentidos y polaridades.

Lectura simplificada: el maestro coloca la dirección y solicita lectura; el dispositivo seleccionado presenta el dato. Escritura: coloca dirección y dato y solicita escritura; el dispositivo seleccionado lo guarda. Los detalles temporales y señales reales dependen del hardware. El espacio de direcciones puede incluir dispositivos de E/S mapeados en memoria, y algunas arquitecturas también usan espacio de E/S separado.

### Capacidad máxima teórica

Con **n líneas de dirección independientes**, se pueden distinguir `2^n` direcciones. La capacidad es `2^n × tamaño de cada unidad direccionable`. Si cada dirección corresponde a **1 byte**, n=16 implica 65.536 B = 64 KiB; n=32 implica 2^32 B = 4 GiB. Si cada dirección corresponde a una palabra de 2 bytes, con 16 bits de dirección serían 128 KiB. El ancho del **bus de datos** indica cuántos bits se transfieren en una operación básica, no determina por sí solo cuántas direcciones existen.

Es un máximo del modelo: la RAM realmente utilizable también depende del procesador, placa, memoria instalada, espacio reservado para E/S y sistema operativo. Bits de registros, direcciones virtuales y líneas físicas no tienen por qué coincidir.

## 11. Lista de repaso y práctica

Antes del examen verificá que podés, sin mirar:

1. Completar tablas de todas las puertas, incluidas NAND, NOR, XOR y XNOR; distinguir `+` lógico de suma numérica.
2. Calcular 2^n filas, resolver circuitos con columnas intermedias, dibujar desde una expresión y simplificar aplicando reglas justificadas.
3. Obtener suma de productos por unos y producto de sumas por ceros, dibujar ambos circuitos y comprobar equivalencia; hallar el dual.
4. Convertir enteros y fracciones entre bases, agrupar bits en octal/hexadecimal y reconocer una fracción periódica.
5. Representar positivos y negativos en signo y magnitud, Ca1 y Ca2; hacer sumas, restas, reconocer carry y overflow y expresar el rango según el ancho.
6. Explicar comparador, medio sumador y sumador completo; calcular las salidas de un codificador, decodificador, MUX o DEMUX e identificar sus controles.
7. Explicar ALU y buses; calcular direcciones y capacidad indicando el tamaño de la unidad direccionable.

### Mini práctica propia con respuesta

- **Puertas:** `(A+B)'` con A=1 y B=0 → `(1+0)'=0`; por De Morgan `A'B'=0.1=0`.
- **Canónicas:** si Z=1 en 01 y 10, `Z=A'B+AB'` = XOR; por ceros `Z=(A+B)(A'+B')`.
- **Bases:** `(2F)₁₆=2×16+15=47` decimal = `(101111)₂`.
- **Ca2:** en 8 bits −6: +6=`00000110`; invertir `11111001`; sumar 1 → `11111010`.
- **MUX:** selector 10, D2=0 → salida 0 aunque alguna otra entrada valga 1.
- **Memoria:** 20 bits de dirección y 1 byte por dirección → 2^20 bytes = 1 MiB teórico.

## Fuentes y límites

La [planilla de clases](https://docs.google.com/spreadsheets/d/1l4R49W3JHA1ugmqdzCcN6ivmUj7He5uAebSBs6_3Q30/edit) fija el alcance y enlaza los videos de cada tema. Como guías de repaso: [compuertas y arquitectura](https://www.youtube.com/playlist?list=PL4LXesmQ32Ndnk5OAgcHgnUTNFx15hZqK), [conversiones](https://www.youtube.com/playlist?list=PL4LXesmQ32NdakgV5gHC53HUM3-Z5B30z), [suma de productos](https://youtu.be/pzXrKvOEhRA), [producto de sumas](https://youtu.be/6pIMyPRftgs), [Ca2](https://youtu.be/yOjGfjeq3Uo), [sumador](https://youtu.be/OpM5OCppxEs), [MUX](https://youtu.be/YoEfagRfIzM) y [buses](https://youtu.be/VhIUjWl95HY).

Se consultaron títulos y transcripciones disponibles de los videos; algunas transcripciones son incompletas o automáticas y ciertos ejercicios dependen de diagramas que no se pudieron reconstruir con seguridad. Por eso los ejemplos de esta guía son propios y no reemplazan los enunciados originales. La planilla enumera firmware y software, pero la exportación consultada no mostró una URL explícita para esa fila; la explicación es conceptual. La lista «Partes PC» contiene también reparación y mantenimiento: se resume aquí la función general de los componentes, sin atribuir cada procedimiento de reparación al temario evaluado.
