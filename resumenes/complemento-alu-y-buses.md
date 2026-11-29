# Complemento del segundo parcial: ALU, buses y memoria direccionable

La **ALU** es un bloque que realiza operaciones aritméticas y lógicas sobre operandos según señales de control. En una ALU sencilla de 1 bit pueden entrar A, B, carry de entrada y bits de selección; puede entregar resultado, carry y/o indicador de igualdad. Cada diseño define sus operaciones y códigos: no memorices una combinación de control sin la tabla de la ALU dada. Varias etapas pueden operar sobre palabras más anchas. En los videos se muestra una ALU didáctica y también un integrado 74181: sus convenciones de modo no son necesariamente iguales.

Un **bus** agrupa líneas para comunicar componentes. En el modelo básico:

- **Direcciones:** el procesador o dispositivo maestro indica qué posición/dispositivo acceder; normalmente sale del maestro.
- **Datos:** transporta el dato leído o escrito; puede ser bidireccional.
- **Control:** señales que coordinan lectura, escritura, habilitación y respuesta; distintas líneas pueden tener distintos sentidos y polaridades.

Lectura simplificada: el maestro coloca la dirección y solicita lectura; el dispositivo seleccionado presenta el dato. Escritura: coloca dirección y dato y solicita escritura; el dispositivo seleccionado lo guarda. Los detalles temporales y señales reales dependen del hardware. El espacio de direcciones puede incluir dispositivos de E/S mapeados en memoria, y algunas arquitecturas también usan espacio de E/S separado.

### Capacidad máxima teórica

Con **n líneas de dirección independientes**, se pueden distinguir `2^n` direcciones. La capacidad es `2^n × tamaño de cada unidad direccionable`. Si cada dirección corresponde a **1 byte**, n=16 implica 65.536 B = 64 KiB; n=32 implica 2^32 B = 4 GiB. Si cada dirección corresponde a una palabra de 2 bytes, con 16 bits de dirección serían 128 KiB. El ancho del **bus de datos** indica cuántos bits se transfieren en una operación básica, no determina por sí solo cuántas direcciones existen.

Es un máximo del modelo: la RAM realmente utilizable también depende del procesador, placa, memoria instalada, espacio reservado para E/S y sistema operativo. Bits de registros, direcciones virtuales y líneas físicas no tienen por qué coincidir.


Según la aclaración del estudiante, estos temas corresponden al segundo parcial. Fuentes: [ALU](https://youtu.be/-EOP0Bdxw3Q) y [buses](https://youtu.be/VhIUjWl95HY).
