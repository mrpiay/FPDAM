# SI · UD1 · Sistemas de numeración y unidades de información

Cómo guarda y cuenta la información un ordenador: los sistemas de numeración (binario, octal, hexadecimal y decimal), cómo se pasa de uno a otro, las operaciones binarias que hace la ALU (*Arithmetic Logic Unit*, unidad aritmético-lógica) y las unidades con las que se mide la información. Cada apartado tiene la idea clave, lo que tienes que saber y, cuando hay conceptos que se confunden, una tabla para compararlos.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1 «Sistemas informáticos. Hardware y software»: 1.1.4 «Unidades de medida» (pp. 19–25) y 1.2 «Sistemas de numeración. Operaciones lógicas y aritméticas binarias» (pp. 25–37), con 1.2.1 «Sistemas de numeración» (pp. 25–28), 1.2.2 «Cambios de base» (pp. 28–32), 1.2.3 «Operaciones lógicas y aritméticas binarias» (pp. 32–35) y 1.2.4 «Almacenamiento de la información» (pp. 36–37). Cada apartado de estos apuntes dice al final de qué páginas sale. Son las páginas impresas; en el lector de Paraninfo hay que sumar 12. En McGraw-Hill, unidad 1, «Sistemas de representación». Lo de la MAC (*Media Access Control*, la dirección física de la tarjeta; 48 bits, 12 cifras hexadecimales) está en Paraninfo, 1.3.6 «Memorias auxiliares y dispositivos de almacenamiento», «Tarjeta de red» (p. 51); y el bit de paridad calculado con XOR, en 1.3.4 «Memoria», recuadro «Sabías que» (p. 44).

---

## 1. Los sistemas de numeración

**En una frase:** un sistema de numeración es un conjunto de símbolos, con sus reglas, para representar números y operar con ellos; en uno **posicional**, cada símbolo vale según la posición que ocupa, y la cantidad de símbolos es su **base**.

**Lo que tienes que saber**

- Los sistemas de numeración pueden ser **posicionales** o **no posicionales**. Los cuatro de este apartado son posicionales.
- El ordenador trabaja en **binario**: dentro de los circuitos, un 0 es un nivel bajo de tensión (por ejemplo, de 0 a 1,5 V) y un 1, un nivel alto (por ejemplo, de 3,5 a 5 V). En un disco magnético, el 0 y el 1 son dos tipos de carga magnética; en uno óptico, una zona plana o una elevación que lee el láser. Cada cifra binaria es un **bit** (*binary digit*), la unidad mínima de información.
- El valor de un número posicional se calcula con el **teorema fundamental de la numeración**: cada cifra se multiplica por la base elevada a su posición y se suma todo. En decimal, 345 = 3·10² + 4·10¹ + 5·10⁰. En binario, 1011 = 1·2³ + 0·2² + 1·2¹ + 1·2⁰ = 8 + 0 + 2 + 1 = 11.
- La **posición 0** es la primera cifra de la parte entera, justo delante de la coma; la **posición −1**, la primera de la parte fraccionaria, justo detrás. Así, 523,17 = 5·10² + 2·10¹ + 3·10⁰ + 1·10⁻¹ + 7·10⁻² = 500 + 20 + 3 + 0,1 + 0,07.
- La posición de más a la derecha de un entero es la 0 y es la que menos vale: su bit es el **menos significativo**. El de más a la izquierda es el **más significativo**.
- El **octal** y el **hexadecimal** se llaman sistemas **intermedios**, porque se pasa directamente del binario a ellos: una cifra octal son 3 bits y una cifra hexadecimal, 4, así que un byte se escribe con 2 cifras hexadecimales. Por eso una MAC (*Media Access Control*, la dirección física de una tarjeta de red, de 48 bits) se escribe con 12 cifras hexadecimales y los permisos de Linux (3 grupos de 3 bits) con 3 cifras octales.
- Para no confundirlos, la base se escribe como subíndice (1011₂, 755₈, 1F4₁₆) o con un prefijo, como en los lenguajes de programación: `0b1011`, `0o755`, `0x1F4`. El libro pone un paréntesis delante del subíndice: 1011₍₂, 755₍₈, 1F4₍₁₆.

**Compara: las cuatro bases**

| Sistema | Base | Cifras | Ejemplo | Dónde se ve |
|---|---|---|---|---|
| Binario | 2 | 0 y 1 | 1011₂ | Lo que guarda el hardware |
| Octal | 8 | 0 a 7 | 755₈ | Permisos de Linux (`chmod 755`) |
| Decimal | 10 | 0 a 9 | 493₁₀ | El que se usa en la vida diaria |
| Hexadecimal | 16 | 0 a 9 y A a F (A = 10, B = 11, C = 12, D = 13, E = 14, F = 15) | 1F4₁₆ | Direcciones de memoria, MAC, colores (`#FF0000`) |

**Las equivalencias de 0 a 15**, que conviene saber de memoria:

| Decimal | Binario | Octal | Hexadecimal | | Decimal | Binario | Octal | Hexadecimal |
|---|---|---|---|---|---|---|---|---|
| 0 | 0000 | 0 | 0 | | 8 | 1000 | 10 | 8 |
| 1 | 0001 | 1 | 1 | | 9 | 1001 | 11 | 9 |
| 2 | 0010 | 2 | 2 | | 10 | 1010 | 12 | A |
| 3 | 0011 | 3 | 3 | | 11 | 1011 | 13 | B |
| 4 | 0100 | 4 | 4 | | 12 | 1100 | 14 | C |
| 5 | 0101 | 5 | 5 | | 13 | 1101 | 15 | D |
| 6 | 0110 | 6 | 6 | | 14 | 1110 | 16 | E |
| 7 | 0111 | 7 | 7 | | 15 | 1111 | 17 | F |

**Las potencias de 2**, que son el valor de cada posición en binario:

| 2⁰ | 2¹ | 2² | 2³ | 2⁴ | 2⁵ | 2⁶ | 2⁷ | 2⁸ | 2⁹ | 2¹⁰ |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1024 |

- Con **n bits** se pueden escribir **2ⁿ valores** distintos, del 0 al 2ⁿ − 1. Con 8 bits (un byte), 256 valores: del 0 al 255.

**En el libro:** Paraninfo, capítulo 1, 1.2 (p. 25), para el binario dentro de los circuitos y los sistemas intermedios; 1.2.1 «Sistemas de numeración» (pp. 25–28), para la definición, el teorema fundamental de la numeración y las posiciones (p. 26), el binario y el hexadecimal (p. 27, Tabla 1.7) y el octal (p. 28, Tabla 1.8); y 1.2.2, recuadro «Recuerda» (p. 28), para la notación de la base.

---

## 2. Cambios de base

**En una frase:** para pasar a decimal se suman las cifras por el valor de su posición; para pasar de decimal a otra base se divide entre la base; y entre binario, octal y hexadecimal basta con agrupar bits.

**Lo que tienes que saber**

**De cualquier base a decimal: suma de potencias.** Es el teorema fundamental de la numeración: cada cifra se multiplica por la base elevada a su posición (empezando por 0 a la derecha) y se suma todo.

- 10110110₂ = 128 + 32 + 16 + 4 + 2 = **182₁₀**
- 1F4₁₆ = 1·16² + 15·16 + 4 = 256 + 240 + 4 = **500₁₀**
- 755₈ = 7·8² + 5·8 + 5 = 448 + 40 + 5 = **493₁₀**

**De decimal a otra base: divisiones sucesivas.** Se divide el número entre la base, luego el cociente, y así hasta que el cociente sea 0. El resultado son **los restos leídos de abajo arriba** (el último resto es la cifra más significativa).

| Dividendo | ÷ 2 | Cociente | Resto |
|---|---|---|---|
| 45 | ÷ 2 | 22 | **1** |
| 22 | ÷ 2 | 11 | **0** |
| 11 | ÷ 2 | 5 | **1** |
| 5 | ÷ 2 | 2 | **1** |
| 2 | ÷ 2 | 1 | **0** |
| 1 | ÷ 2 | 0 | **1** |

Leídos de abajo arriba: 45₁₀ = **101101₂**. El primer resto es la cifra de la posición 0; el segundo, la de la posición 1, y así sucesivamente. Lo mismo sirve para octal (dividiendo entre 8) y hexadecimal (entre 16): un resto de 10 a 15 se escribe con su letra.

**La parte fraccionaria, de decimal a binario: multiplicaciones sucesivas por 2.** Se multiplica la parte fraccionaria por 2: la parte entera del resultado es la siguiente cifra detrás de la coma, y la parte fraccionaria se vuelve a multiplicar por 2. Se para cuando la parte fraccionaria es 0 o cuando ya hay las cifras que se quieren. Las cifras se leen **de arriba abajo**.

| Multiplicación | Resultado | Cifra |
|---|---|---|
| 0,75 · 2 | 1,50 | **1** (posición −1) |
| 0,50 · 2 | 1,00 | **1** (posición −2) |

La parte fraccionaria ya es 0: 0,75₁₀ = **0,11₂**. Un número con parte entera y fraccionaria se pasa por partes: 9,25₁₀ = 1001₂ + 0,01₂ = **1001,01₂**.

**Entre binario, octal y hexadecimal: agrupar bits.** Como 8 = 2³ y 16 = 2⁴, los grupos se hacen **desde la coma**: hacia la izquierda en la parte entera (completando con ceros a la izquierda) y hacia la derecha en la fraccionaria (completando con ceros a la derecha). Esos ceros no cambian el valor del número.

- **Binario → hexadecimal:** se hacen grupos de **4 bits empezando por la derecha** (completando con ceros a la izquierda) y cada grupo se cambia por su cifra: 1101 0111₂ = **D7₁₆**.
- **Binario → octal:** grupos de **3 bits** desde la derecha: 011 010 111₂ = **327₈**. Con parte fraccionaria: 1101,01₂ = 001 101 , 010₂ = **15,2₈**.
- **Al revés**, cada cifra se cambia por sus 4 bits (hexadecimal) o sus 3 bits (octal): 3C₁₆ = 0011 1100₂.
- **Entre octal y hexadecimal** se pasa por binario: 2F₁₆ = 10 1111₂ = 101 111₂ = 57₈.

**Compara: qué método usar**

| De → a | Método |
|---|---|
| Binario, octal o hexadecimal → decimal | Suma de potencias de la base |
| Decimal → binario, octal o hexadecimal | Divisiones sucesivas entre la base; restos de abajo arriba |
| Parte fraccionaria decimal → binario | Multiplicaciones sucesivas por 2; partes enteras de arriba abajo |
| Binario ↔ hexadecimal | Grupos de 4 bits |
| Binario ↔ octal | Grupos de 3 bits |
| Octal ↔ hexadecimal | Pasando por binario |

**En el libro:** Paraninfo, capítulo 1, 1.2.2 «Cambios de base» (pp. 28–32): binario a decimal (p. 28), decimal a binario, con la parte fraccionaria (pp. 29–30), octal a binario (p. 30), binario a octal y hexadecimal a binario (p. 31) y binario a hexadecimal (p. 32). El libro solo hace con divisiones el paso de decimal a binario; dividir entre 8 o entre 16 es el mismo método, y el paso entre octal y hexadecimal no lo trata.

---

## 3. Operaciones aritméticas: suma y resta

**En una frase:** en binario se suma como en decimal, pero «se lleva 1» en cuanto la columna llega a 2; y la ALU resta sumando el **complemento a 2** del número que se resta.

**Lo que tienes que saber**

**La suma.** Columna a columna, de derecha a izquierda:

| Suma | Resultado | Se lleva (acarreo) |
|---|---|---|
| 0 + 0 | 0 | 0 |
| 0 + 1 | 1 | 0 |
| 1 + 1 | 0 | 1 |
| 1 + 1 + 1 (con acarreo) | 1 | 1 |

```
acarreos  111111
           101101      (45)
         + 011011      (27)
         --------
          1001000      (72)
```

El acarreo es lo que se arrastra a la columna siguiente por la izquierda; se escribe encima de esa columna para no perderlo.

**La representación con signo: el complemento a 2.** Un entero se puede guardar de cuatro formas: **sin signo** (solo positivos), **signo y magnitud** (el bit de la izquierda es el signo, 0 positivo y 1 negativo, y el resto es el valor), **complemento a 1** y **complemento a 2**. Para los negativos, el ordenador usa un número fijo de bits (por ejemplo, 8) y el complemento a 2:

- Si el número es positivo, se escribe en binario con todos sus bits: 27 = 00011011.
- Para escribir el negativo, se **invierten todos los bits** (los 0 pasan a 1 y los 1 a 0), que es el **complemento a 1** (la operación NOT), y se **suma 1**, que da el **complemento a 2**: 00011011 → 11100100 → **11100101** = −27.
- **Un negativo pequeño con muchos bits:** se escribe con el **mínimo de bits** y después se **rellenan con 1 los bits que faltan a la izquierda** (extensión de signo). El mínimo tiene que incluir el bit de signo: el positivo se escribe con un 0 delante. −3 con 16 bits: 3 = `011` → `101` (−3 con 3 bits) → **1111111111111101**. Con un positivo se rellena con 0.
- El bit de más a la izquierda indica el signo: **0 positivo, 1 negativo**.
- Con 8 bits, el complemento a 2 va de **−128 a 127**. Un número que no cabe en ese rango no se puede escribir con 8 bits.

**La resta en complemento a 2.** A − B se calcula como A + (−B):

1. Se escriben los dos números con el mismo número de bits.
2. Se calcula el complemento a 2 del que se resta.
3. Se suman.
4. Si sale un acarreo más allá del último bit, **se descarta**.
5. Si el resultado empieza por 0, es positivo y se lee directamente. Si empieza por 1, es negativo: su valor se obtiene haciendo otra vez el complemento a 2.

Ejemplo, 45 − 27 con 8 bits:

```
  45      00101101
 −27    + 11100101     (complemento a 2 de 00011011)
         ---------
         100010010     → se descarta el 1 de la izquierda: 00010010 = 18
```

Ejemplo, 27 − 45 con 8 bits:

```
  27      00011011
 −45    + 11010011     (complemento a 2 de 00101101)
         ---------
          11101110     → empieza por 1: es negativo
```

El complemento a 2 de 11101110 es 00010010 = 18, así que el resultado es **−18**.

**Compara: binario puro y complemento a 2**

| | Binario puro (entero sin signo) | Complemento a 2 |
|---|---|---|
| Qué números escribe | Solo positivos y el 0 | Positivos y negativos |
| Rango con 8 bits | 0 a 255 | −128 a 127 |
| 11100101 vale | 229 | −27 |
| Cómo se resta | Con «préstamos», y solo si el primero es mayor | Sumando el complemento a 2 |

Por eso, antes de hacer una operación, hay que decir **en qué representación** se trabaja y **con cuántos bits**.

> **Para saber más.** Cuando el resultado de una suma no cabe en los bits disponibles hay **desbordamiento** (*overflow*). En binario puro con 8 bits, 182 + 91 = 273, que necesita 9 bits (100010001): con 8 bits el resultado sería incorrecto. Los lenguajes de programación tienen el mismo límite: en Java, un `byte` es un número en complemento a 2 de 8 bits, de −128 a 127.
>
> En complemento a 2, el **acarreo final** (el bit de más por la izquierda) **se ignora**, y hay desbordamiento cuando:
>
> - se suman dos números **positivos** y el resultado sale **negativo**;
> - se suman dos números **negativos** y el resultado sale **positivo**.
>
> **No hay desbordamiento** si se suman números **de distinto signo**. Con 8 bits:
>
> ```
> Dos positivos, sale negativo: desbordamiento
>    100    01100100
>  + 100  + 01100100
>  = 200    11001000   → empieza por 1: −56 (200 no cabe en 8 bits)
>
> Dos negativos, sale positivo: desbordamiento
>   −100    10011100
>  + −50  + 11001110
>  = −150 1 01101010   → se ignora el 1 de la izquierda: 01101010 = 106 (−150 no cabe)
>
> Distinto signo: nunca hay desbordamiento
>     45    00101101
>  + −27  + 11100101
>  =  18  1 00010010   → se ignora el 1 de la izquierda: 00010010 = 18
> ```

> **Para saber más: cómo lo detecta el circuito.** Un sumador de 4 bits se hace con cuatro **sumadores completos** (FA, *Full Adder*), uno por bit, que se pasan el acarreo de uno a otro: C1, C2, C3 y C4. El desbordamiento se detecta con **una sola puerta XOR**: hay desbordamiento si el acarreo que **entra** en el bit de signo (C3) es **distinto** del que **sale** (C4).
>
> **V = C4 XOR C3**
>
> | Suma con 4 bits | Resultado | C3 (entra en el signo) | C4 (sale) | V |
> |---|---|---|---|---|
> | 0101 (+5) + 0100 (+4) | 1001 (−7) | 1 | 0 | **1**: +9 no cabe en 4 bits |
> | 1011 (−5) + 1100 (−4) | 0111 (+7) | 0 | 1 | **1**: −9 no cabe |
> | 0101 (+5) + 1100 (−4) | 0001 (+1) | 1 | 1 | 0 |
> | 0011 (+3) + 0010 (+2) | 0101 (+5) | 0 | 0 | 0 |
>
> Da lo mismo que la regla de los signos, pero solo necesita mirar dos acarreos.
>
> **El mismo circuito resta.** Cada bit de B pasa por una XOR con una señal S: con **S = 0**, B pasa igual y el circuito suma; con **S = 1**, la XOR invierte los bits de B (el complemento a 1) y S entra también como primer acarreo (C0 = 1), que suma 1. Así calcula A + (complemento a 2 de B), que es **A − B**. Es lo que se hace a mano en las restas de arriba: el procesador nunca resta, siempre suma.

**En el libro:** Paraninfo, capítulo 1, 1.2.3, «Operaciones aritméticas» (pp. 34–35): la suma y el acarreo (p. 34, Tabla 1.9) y la resta con el complemento a 1 y el complemento a 2 (p. 35); y 1.2.4 «Almacenamiento de la información» (p. 36), para las cuatro formas de guardar un entero. En la Tabla 1.9 del libro, la fila 1 + 1 dice «Suma 1»: es una errata, la suma es 0 y el acarreo 1, como se ve en sus propios ejemplos. Leer un resultado negativo y el desbordamiento no están en el libro.

---

## 4. Operaciones lógicas

**En una frase:** las operaciones lógicas siguen el **álgebra de Boole** y trabajan **bit a bit**, cada posición por separado y sin acarreos; son las que hacen las puertas lógicas de la ALU.

**Lo que tienes que saber**

| A | B | A AND B | A OR B | NOT A | A NAND B | A NOR B | A XOR B |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

Las **básicas** son tres:

- **AND** (Y): da 1 solo si **los dos** son 1.
- **OR** (O): da 1 si **alguno** es 1.
- **NOT** (NO): **invierte** el bit. Solo tiene una entrada.

Las **derivadas** se construyen con las básicas:

- **NAND:** la negación de AND. A NAND B = NOT (A AND B).
- **NOR:** la negación de OR. A NOR B = NOT (A OR B).
- **XOR** (O exclusivo): da 1 si son **distintos** y 0 si son iguales. A XOR B = (NOT A AND B) OR (A AND NOT B).

**Compara: básicas y derivadas**

| | Básicas | Derivadas |
|---|---|---|
| Cuáles | AND, OR, NOT | NAND, NOR, XOR |
| Cómo se obtienen | Son el punto de partida | Combinando básicas |
| Símbolo de la puerta | AND, OR y el triángulo del NOT | El de AND u OR con un círculo a la salida (NAND, NOR); el de OR con una línea doble a la entrada (XOR) |

Con números de varios bits se aplica a cada columna: 11001010 AND 10100110 = 10000010.

**Para qué se usan:** AND sirve para quedarse solo con algunos bits (una **máscara**: así se calcula la red a partir de una IP [*Internet Protocol*, la dirección en la red] y su máscara de red); OR, para poner bits a 1; XOR, para ver qué bits cambian y para calcular el **bit de paridad**, que se añade para que el nº de unos sea par (o impar) y así detectar un error, aunque no corregirlo; NOT, para invertir (es el complemento a 1, el primer paso del complemento a 2).

**XOR como inversor a voluntad.** Mirando su tabla de verdad: **A XOR 1 = NOT A** y **A XOR 0 = A**. Es decir, una XOR con una entrada de control invierte el otro bit cuando el control vale 1 y lo deja pasar igual cuando vale 0. Con 4 bits: 1011 XOR 1111 = 0100 (invertido) y 1011 XOR 0000 = 1011 (igual). Así resta el sumador-restador: con S = 1, cada bit de B pasa por una XOR con S y sale invertido.

**En el libro:** Paraninfo, capítulo 1, 1.2.3, «Operaciones lógicas» (pp. 32–33), con las tablas y los símbolos de las Figuras 1.30 a 1.35. Los usos (máscaras, paridad) no están en esas páginas.

---

## 5. Unidades de información

**En una frase:** la unidad mínima es el **bit**; 8 bits son un **byte**; y los múltiplos se cuentan de dos formas: de 1000 en 1000 (kB, MB, GB) o de 1024 en 1024 (KiB, MiB, GiB).

**Lo que tienes que saber**

- **Bit (b):** un 0 o un 1; es la unidad básica de almacenamiento. **Byte (B)**, también llamado **octeto**: 8 bits, lo que ocupa un carácter sencillo como la letra «A». La capacidad de la memoria y de los discos se mide en múltiplos del byte.
- La velocidad de transferencia se mide en **bits por segundo** (**bps**: kbps, Mbps, Gbps, Tbps, de 1000 en 1000). Ojo a la mayúscula: **Bps** (o B/s) son **bytes** por segundo, y **Mb** son megabits y **MB**, megabytes. Las velocidades de red y de USB (*Universal Serial Bus*) se dan en bits por segundo: un USB 2.0 de 480 Mb/s mueve como mucho 480 / 8 = 60 MB/s.
- Los prefijos del **Sistema Internacional** (SI) son potencias de 10: **kilo** (k) = 1000, **mega** (M) = 1000², **giga** (G) = 1000³, **tera** (T) = 1000⁴, y siguen **peta**, **exa**, **zetta** y **yotta**, cada uno 1000 veces el anterior.
- Los prefijos **binarios** son potencias de 2 y los recoge la norma **ISO/IEC 80000-13** (de la ISO, *International Organization for Standardization*, Organización Internacional de Normalización, y la IEC, *International Electrotechnical Commission*, Comisión Electrotécnica Internacional): **kibi** (Ki) = 1024, **mebi** (Mi) = 1024², **gibi** (Gi) = 1024³, **tebi** (Ti) = 1024⁴, y siguen **pebi**, **exbi**, **zebi** y **yobi**, cada uno 1024 veces el anterior. KiB es *kibibyte*; MiB, *mebibyte*; GiB, *gibibyte*; TiB, *tebibyte*.
- Durante mucho tiempo, kilo, mega, giga… se usaron también para 2¹⁰, 2²⁰, 2³⁰…; los prefijos binarios se crearon para distinguirlos. Aún hay sistemas que escriben el prefijo decimal para una cantidad binaria: con poca memoria apenas se nota, pero la diferencia crece con el tamaño. En Linux, `free --kibi` y `free --kilo` dan la memoria del mismo equipo en KiB y en kB.
- Los fabricantes de discos y pendrives usan los del SI. Windows calcula con potencias de 2, **pero escribe «GB»**. Por eso un disco de «500 GB» aparece en Windows como unos **465 GB**: son 465 GiB. No falta espacio: es la misma cantidad de bytes contada con otra unidad.
- La **RAM** (*Random Access Memory*, memoria de acceso aleatorio) se fabrica en potencias de 2: un módulo de «8 GB» tiene 8 GiB, es decir, 8 589 934 592 bytes.

**Compara: SI y binario**

| Prefijo SI | Valor | Prefijo binario | Valor | Diferencia |
|---|---|---|---|---|
| kB (kilobyte) | 1000 bytes | KiB (kibibyte) | 1024 bytes | 2,4 % |
| MB (megabyte) | 1000² = 1 000 000 bytes | MiB (mebibyte) | 1024² = 1 048 576 bytes | 4,9 % |
| GB (gigabyte) | 1000³ = 1 000 000 000 bytes | GiB (gibibyte) | 1024³ = 1 073 741 824 bytes | 7,4 % |
| TB (terabyte) | 1000⁴ bytes | TiB (tebibyte) | 1024⁴ bytes | 10 % |

**Cómo se calcula lo que muestra el sistema.** Un disco de 500 GB:

1. En bytes, según el fabricante: 500 × 1000³ = 500 000 000 000 bytes.
2. En GiB: 500 000 000 000 / 1024³ = 500 000 000 000 / 1 073 741 824 ≈ **465,66 GiB**.

Con 1 TB salen unos 931 GiB; con un pendrive de 32 GB, unos 29,8 GiB.

**Cuánta memoria se direcciona con n bits.** Cada posición de memoria tiene una **dirección**, un número binario que el procesador pone en el **bus de direcciones**. Con **n bits** de dirección hay **2ⁿ direcciones** distintas. Si en cada dirección cabe un byte, se direccionan 2ⁿ bytes. Para pasarlo a KiB, MiB o GiB, se separa la potencia en un trozo de 2¹⁰, 2²⁰ o 2³⁰:

- **2¹⁰ = 1 Ki** (1024), **2²⁰ = 1 Mi**, **2³⁰ = 1 Gi**, **2⁴⁰ = 1 Ti**.
- **12 bits:** 2¹² = 2² × 2¹⁰ = 4 × 1 Ki = **4 KiB**.
- **16 bits:** 2¹⁶ = 2⁶ × 2¹⁰ = 64 × 1 Ki = **64 KiB**.
- **22 bits:** 2²² = 2² × 2²⁰ = 4 × 1 Mi = **4 MiB**.
- **32 bits:** 2³² = 2² × 2³⁰ = 4 × 1 Gi = **4 GiB**. Por eso un sistema de 32 bits no puede usar más de 4 GiB de RAM.

Al revés, **cuántos bits hacen falta** para una memoria: se escribe su tamaño como potencia de 2 y se suman los exponentes. 512 MiB = 2⁹ × 2²⁰ = 2²⁹ bytes: **29 bits**. 8 GiB = 2³ × 2³⁰ = 2³³: **33 bits**.

Si en cada dirección cabe más de un byte (una palabra de 2 o 4 bytes), la memoria es el nº de direcciones por lo que ocupa cada una: 2¹⁶ direcciones de 2 bytes son 64 Ki × 2 = **128 KiB**.

*En el libro: el registro de direcciones y el bus de direcciones, en Paraninfo, capítulo 1, 1.1.3 (pp. 18–19, Figura 1.26). El cálculo de la memoria que se direcciona no está en el libro.*

**Compara: qué mide cada unidad**

| Qué se mide | Unidad | Múltiplos |
|---|---|---|
| Almacenamiento | bit, byte | kB, MB, GB… (de 1000 en 1000) o KiB, MiB, GiB… (de 1024 en 1024) |
| Transferencia de la información | bits por segundo (bps) y bytes por segundo (Bps) | kbps, Mbps, Gbps, Tbps; KBps, MBps, GBps |
| Frecuencia (el reloj del procesador, la placa, la memoria, el refresco de la pantalla) | hercio (Hz), una repetición por segundo | kHz, MHz, GHz |
| Rendimiento (superordenadores, tarjetas gráficas) | FLOPS (*Floating Point Operations per Second*, operaciones de coma flotante por segundo) | kFLOPS … PFLOPS |
| Electricidad | vatio (W, potencia), voltio (V, tensión), amperio (A, intensidad; Ah y mAh para baterías), ohmio (Ω, resistencia) | — |

**En el libro:** Paraninfo, capítulo 1, 1.1.4 «Unidades de medida» (pp. 19–25): medidas de almacenamiento, con las Tablas 1.2 y 1.3 de prefijos y el recuadro «Recuerda» con la Figura 1.28 de `free` (pp. 19–21); de frecuencia (p. 22); de rendimiento (p. 23); de transferencia de la información (pp. 23–24); y de electricidad (pp. 24–25). La diferencia entre lo que dice el fabricante y lo que muestra Windows, y la RAM, no están en el libro.

---

## 6. Comprobar los resultados

**En una frase:** la calculadora de Windows en modo **Programador** convierte y opera en cualquier base; sirve para comprobar, no para saltarse el método.

**Lo que tienes que saber**

- **Calculadora de Windows**, menú ☰ → **Programmer** (*Programador*). A la izquierda salen a la vez **HEX**, **DEC**, **OCT** y **BIN**: se pulsa la base en la que se escribe y se ven las otras tres. El botón del **tamaño de palabra**, encima de las teclas, dice el que está puesto y, cada vez que se pulsa, pasa al siguiente, en este orden: **QWORD** (64 bits) → **DWORD** (32) → **WORD** (16) → **BYTE** (8) → otra vez **QWORD**. En **BYTE**, los negativos salen en complemento a 2 de 8 bits. Las operaciones lógicas están en el menú **Bitwise** (*Bit a bit*): AND, OR, NOT, XOR.
- La calculadora no escribe los ceros de la izquierda: 00010010 sale como `1 0010`.
