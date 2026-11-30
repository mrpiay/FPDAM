# SI · Práctica guiada · Sistemas de numeración

## Introducción
Se pasa un número de binario, octal, hexadecimal y decimal a las otras bases, a mano y con el método de cada caso; se suma y se resta en binario, como lo hace la ALU (*Arithmetic Logic Unit*, unidad aritmético-lógica); se aplican las operaciones lógicas AND, OR, NOT y XOR; y se calcula por qué un disco de «500 GB» aparece como unos 465 GiB. **Cada resultado se comprueba** con la calculadora de Windows en modo **Programmer** (*Programador*).

Cada paso tiene un ejercicio resuelto, con el método, y su comprobación. Al final, en «Más práctica», hay más ejercicios, con la solución en desplegables. Cómo se usa la calculadora para comprobarlo: [apuntes, apartado 6 · Comprobar los resultados](../apuntes-sistemas-de-numeracion.md#6-comprobar-los-resultados).

Lo que hace falta:

| Qué | Para qué |
|---|---|
| Papel y lápiz | Los cálculos se hacen a mano: el método es lo que se aprende |
| La **calculadora** de Windows | Comprobar conversiones y operaciones (menú ☰ → **Programmer**, *Programador*) |

La guía está probada con **Windows 11** en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1 (páginas impresas; en el lector hay que sumar 12). Paso 1: 1.2.1 «Sistemas de numeración», Tablas 1.7 y 1.8 (pp. 27–28). Pasos 2 a 4: 1.2.2 «Cambios de base» (pp. 28–32). Paso 5: 1.2.3, «Suma» (p. 34). Paso 6: 1.2.3, «Resta» (p. 35). Paso 7: 1.2.3, «Operaciones lógicas» (pp. 32–33). Paso 8: 1.1.4, «Medidas de almacenamiento» (pp. 19–21). La calculadora y el cálculo de los GiB del disco propio no están en el libro.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **cada paso lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento**.

---

## Paso 1 · Las cuatro bases y la calculadora

**Qué se consigue.** La tabla de 0 a 15 en las cuatro bases, de memoria, y la calculadora de Windows en modo **Programmer** (*Programador*).

**Lo que hay que saber.**

- Un sistema de numeración tiene tantas cifras como su base: el decimal, 10 (0–9); el binario, 2 (0 y 1); el octal, 8 (0–7); y el hexadecimal, 16 (0–9 y A–F).
- La calculadora guarda el número una sola vez, en binario, y lo muestra en las cuatro bases a la vez. La base que se pulsa es solo aquella en la que se escribe.
- Teoría: [apuntes, apartado 1 · Los sistemas de numeración](../apuntes-sistemas-de-numeracion.md#1-los-sistemas-de-numeración).

**Qué hay que hacer.**

1. En el papel, escribe la tabla de equivalencias de 0 a 15 en decimal, binario (con 4 bits), octal y hexadecimal, sin mirar los apuntes. Después compárala con la de los apuntes.
2. Abre la **calculadora** de Windows y, en el menú ☰, elige **Programmer** (*Programador*). A la izquierda salen cuatro líneas: **HEX**, **DEC**, **OCT** y **BIN**.
3. Pulsa **DEC** y escribe `13`.

**Comprueba que…** con `13` en DEC, la calculadora muestra `HEX D`, `OCT 15` y `BIN 1101`, igual que la fila del 13 de tu tabla. Prueba también con `10` y con `15`.

---

## Paso 2 · De binario, octal y hexadecimal a decimal

**Qué se consigue.** Pasar a decimal un número en binario, octal o hexadecimal.

**Lo que hay que saber.**

- **Método: suma de potencias** (el teorema fundamental de la numeración). Cada cifra se multiplica por la base elevada a su posición (la de la derecha es la 0) y se suma todo.
- Teoría: [apuntes, apartado 2 · Cambios de base](../apuntes-sistemas-de-numeracion.md#2-cambios-de-base).

**Qué hay que hacer.** Haz en el papel los tres resueltos, tapando la solución, y compáralos.

**Resuelto 1:** 10110110₂ → decimal

| Posición | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|---|---|
| Bit | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| Valor de la posición | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| Bit × valor | 128 | 0 | 32 | 16 | 0 | 4 | 2 | 0 |

128 + 32 + 16 + 4 + 2 = **182₁₀**

**Resuelto 2:** 1F4₁₆ → decimal

| Posición | 2 | 1 | 0 |
|---|---|---|---|
| Cifra | 1 | F = 15 | 4 |
| Valor de la posición | 16² = 256 | 16 | 1 |
| Cifra × valor | 256 | 240 | 4 |

256 + 240 + 4 = **500₁₀**

**Resuelto 3:** 755₈ → decimal: 7·64 + 5·8 + 5·1 = 448 + 40 + 5 = **493₁₀**

**Comprueba que…** en la calculadora, pulsando **BIN** y escribiendo `10110110`, la línea DEC dice `182`; con **HEX** y `1F4`, `500`; con **OCT** y `755`, `493`.

---

## Paso 3 · De decimal a binario, octal y hexadecimal

**Qué se consigue.** Pasar un número decimal a binario, octal y hexadecimal.

**Lo que hay que saber.**

- **Método: divisiones sucesivas.** Se divide entre la base hasta que el cociente sea 0. El resultado son los restos **leídos de abajo arriba**.
- Un resto de 10 a 15 se escribe con su letra (A–F).
- Teoría: [apuntes, apartado 2 · Cambios de base](../apuntes-sistemas-de-numeracion.md#2-cambios-de-base).

**Qué hay que hacer.** Haz en el papel los tres resueltos, tapando la solución, y compáralos.

**Resuelto 4:** 45₁₀ → binario

| Dividendo | Cociente (÷ 2) | Resto |
|---|---|---|
| 45 | 22 | 1 |
| 22 | 11 | 0 |
| 11 | 5 | 1 |
| 5 | 2 | 1 |
| 2 | 1 | 0 |
| 1 | 0 | 1 ↑ |

De abajo arriba: 45₁₀ = **101101₂**. Se comprueba al revés: 32 + 8 + 4 + 1 = 45.

**Resuelto 5:** 100₁₀ → octal

| Dividendo | Cociente (÷ 8) | Resto |
|---|---|---|
| 100 | 12 | 4 |
| 12 | 1 | 4 |
| 1 | 0 | 1 ↑ |

100₁₀ = **144₈**

**Resuelto 6:** 750₁₀ → hexadecimal

| Dividendo | Cociente (÷ 16) | Resto |
|---|---|---|
| 750 | 46 | 14 → E |
| 46 | 2 | 14 → E |
| 2 | 0 | 2 ↑ |

750₁₀ = **2EE₁₆**. Un resto de 10 a 15 se escribe con su letra.

**Comprueba que…** en la calculadora, con **DEC** y `45`, la línea BIN dice `10 1101` (agrupa los bits de 4 en 4, empezando por la derecha, y no muestra los ceros de la izquierda); con `100`, OCT dice `144`; con `750`, HEX dice `2EE`.

---

## Paso 4 · Entre binario, octal y hexadecimal

**Qué se consigue.** Pasar entre binario, octal y hexadecimal sin pasar por decimal.

**Lo que hay que saber.**

- **Método: agrupar bits desde la derecha.** Cuatro bits son una cifra hexadecimal; tres bits, una cifra octal.
- Si al último grupo de la izquierda le faltan bits, se completa con ceros.
- Teoría: [apuntes, apartado 2 · Cambios de base](../apuntes-sistemas-de-numeracion.md#2-cambios-de-base).

**Qué hay que hacer.** Haz en el papel los dos resueltos, tapando la solución, y compáralos.

**Resuelto 7:** 11010111₂ → hexadecimal y octal

| Hexadecimal: grupos de 4 | 1101 | 0111 |
|---|---|---|
| Cifra | D | 7 |

| Octal: grupos de 3 | 011 | 010 | 111 |
|---|---|---|---|
| Cifra | 3 | 2 | 7 |

11010111₂ = **D7₁₆** = **327₈**

**Resuelto 8:** 3C₁₆ → binario: 3 → 0011, C → 1100. 3C₁₆ = **0011 1100₂** (= 60₁₀).

**Comprueba que…** en la calculadora, con **BIN** y `11010111`, salen `HEX D7`, `OCT 327` y `DEC 215`; y con **HEX** y `3C`, `BIN 11 1100` y `DEC 60`.

---

## Paso 5 · La suma binaria

**Qué se consigue.** Sumar en binario, con los acarreos, como lo hace la ALU.

**Lo que hay que saber.**

- **Método.** Columna a columna, de derecha a izquierda: 1 + 1 = 0 y se lleva 1; 1 + 1 + 1 = 1 y se lleva 1.
- Lo que se lleva es el **acarreo**: se escribe encima de la columna siguiente, para no perderlo.
- Teoría: [apuntes, apartado 3 · Operaciones aritméticas: suma y resta](../apuntes-sistemas-de-numeracion.md#3-operaciones-aritméticas-suma-y-resta).

**Qué hay que hacer.** Haz en el papel el resuelto, tapando la solución, y compáralo.

**Resuelto 9:** 101101₂ + 11011₂ (45 + 27)

```
acarreos  111111
           101101
         + 011011
         --------
          1001000
```

| Columna (de la derecha) | Bits + acarreo | Resultado | Se lleva |
|---|---|---|---|
| 0 | 1 + 1 | 0 | 1 |
| 1 | 0 + 1 + 1 | 0 | 1 |
| 2 | 1 + 0 + 1 | 0 | 1 |
| 3 | 1 + 1 + 1 | 1 | 1 |
| 4 | 0 + 1 + 1 | 0 | 1 |
| 5 | 1 + 0 + 1 | 0 | 1 |
| 6 | acarreo | 1 | — |

Resultado: **1001000₂** = 64 + 8 = 72, y 45 + 27 = 72.

**Comprueba que…** en la calculadora, con **BIN**, `101101` **+** `11011` **=** da `100 1000`, y la línea DEC dice `72`.

---

## Paso 6 · La resta en complemento a 2

**Qué se consigue.** Restar en binario con 8 bits, sumando el complemento a 2, y leer un resultado negativo.

**Lo que hay que saber.**

- **Método.** Con un número fijo de bits (aquí, 8), A − B = A + (−B). El negativo −B es el **complemento a 2** de B: se invierten todos sus bits (el **complemento a 1**, la operación NOT) y se suma 1.
- Si la suma da un bit de más por la izquierda, se descarta. Si el resultado empieza por 1, es negativo, y su valor es el complemento a 2 del resultado.
- La ALU solo sabe sumar: restar sumando el complemento a 2 le ahorra un circuito de resta. El precio es que hay que fijar los bits: con 8, solo caben números de −128 a 127.
- Teoría: [apuntes, apartado 3 · Operaciones aritméticas: suma y resta](../apuntes-sistemas-de-numeracion.md#3-operaciones-aritméticas-suma-y-resta).

**Qué hay que hacer.** Lee lo del desbordamiento y haz en el papel los dos resueltos, tapando la solución.

**El acarreo final y el desbordamiento.** El bit de más que sale por la izquierda (el acarreo final) se ignora. Hay desbordamiento cuando se suman dos positivos y sale negativo, o dos negativos y sale positivo. Si se suman números de distinto signo, no hay desbordamiento. Con 8 bits:

```
Dos positivos, sale negativo: desbordamiento
   100    01100100
 + 100  + 01100100
 = 200    11001000   → empieza por 1: −56 (200 no cabe en 8 bits)

Dos negativos, sale positivo: desbordamiento
  −100    10011100
 + −50  + 11001110
 = −150 1 01101010   → se ignora el 1 de la izquierda: 01101010 = 106 (−150 no cabe)

Distinto signo: nunca hay desbordamiento
    45    00101101
 + −27  + 11100101
 =  18  1 00010010   → se ignora el 1 de la izquierda: 00010010 = 18
```

**Resuelto 10:** 45 − 27 con 8 bits

```
−27:     27              00011011
         invertido       11100100
         + 1           + 00000001
         = −27           11100101

45 − 27:  45             00101101
        + (−27)        + 11100101
        =              1 00010010   → se descarta el 9º bit: 00010010 = 18
```

**Resuelto 11:** 27 − 45 con 8 bits

```
−45:     45              00101101
         invertido       11010010
         + 1           + 00000001
         = −45           11010011

27 − 45:  27             00011011
        + (−45)        + 11010011
        =                11101110   → empieza por 1: negativo

Su valor: invertido      00010001
         + 1           + 00000001
         =               00010010 = 18 → el resultado es −18
```

**Comprueba que…** en la calculadora, pulsando el botón del tamaño de palabra (encima de las teclas: dice **QWORD**, **DWORD**, **WORD** o **BYTE**) hasta que diga **BYTE** (8 bits), con **DEC** y `27`, el botón **+/−** deja `-27` y la línea BIN dice `1110 0101`; y `45` **−** `27` **=** da `18`, y `27` **−** `45` **=** da `-18` con BIN `1110 1110`.

Al terminar, pulsa el botón una vez más: después de **BYTE** viene **QWORD**, y así la calculadora no corta los números grandes.

---

## Paso 7 · Las operaciones lógicas

**Qué se consigue.** Aplicar AND, OR, XOR y NOT bit a bit.

**Lo que hay que saber.**

- **Método.** Bit a bit, cada columna por separado y sin acarreos.
- AND da 1 si los dos son 1; OR, si alguno es 1; NOT invierte. Esas tres son las básicas; XOR es una derivada, y da 1 si son distintos.
- Teoría: [apuntes, apartado 4 · Operaciones lógicas](../apuntes-sistemas-de-numeracion.md#4-operaciones-lógicas).

**Qué hay que hacer.** Haz en el papel el resuelto, tapando la solución, y compáralo.

**Resuelto 12:** A = 11001010₂ y B = 10100110₂

| | Bits | Decimal |
|---|---|---|
| A | 11001010 | 202 |
| B | 10100110 | 166 |
| A AND B | **10000010** | 130 |
| A OR B | **11101110** | 238 |
| A XOR B | **01101100** | 108 |
| NOT A | **00110101** | 53 |

**Comprueba que…** en la calculadora, en modo **BIN** y con **BYTE**, en **Bitwise** (*Bit a bit*): `11001010` **AND** `10100110` **=** da `1000 0010`; con **OR**, `1110 1110`; con **XOR**, `110 1100`; y `11001010` **NOT** da `11 0101` (la calculadora no muestra los ceros de la izquierda).

---

## Paso 8 · Las unidades: por qué 500 GB son 465 GiB

**Qué se consigue.** Saber por qué un disco tiene menos «GB» en Windows que en su caja, y calcularlo con el disco propio.

**Lo que hay que saber.**

- El fabricante cuenta en potencias de 10 (1 GB = 1000³ bytes); Windows divide entre potencias de 2 (1 GiB = 1024³ bytes), aunque escriba «GB».
- Son los mismos bytes, contados con otra unidad.
- Teoría: [apuntes, apartado 5 · Unidades de información](../apuntes-sistemas-de-numeracion.md#5-unidades-de-información).

**Qué hay que hacer.** Haz el resuelto y después el cálculo con tu disco.

**Resuelto 13:** un disco de 500 GB

| Qué | Cálculo | Resultado |
|---|---|---|
| Bytes, según el fabricante | 500 × 1000³ | 500 000 000 000 bytes |
| GiB, como cuenta Windows | 500 000 000 000 / 1 073 741 824 | **465,66 GiB** |

No falta espacio: son los mismos bytes, contados con otra unidad.

Con tu disco:

1. Abre el **Explorador de archivos** → **Este equipo**, clic derecho en el disco **C:** → **Propiedades**.
2. En **Capacidad** salen dos cifras: los **bytes** exactos y los «GB» de Windows.
3. Divide los bytes entre 1 073 741 824 (1024³).

| Dato | Tu equipo |
|---|---|
| Capacidad en bytes | |
| Capacidad en «GB» según Windows | |
| Bytes / 1 073 741 824 | |
| Bytes / 1 000 000 000 | |

**Comprueba que…**

- en la calculadora, en modo **Standard** (*Estándar*), `500000000000` **÷** `1073741824` **=** da `465,66…`, como en el resuelto;
- en tu tabla, bytes / 1 073 741 824 coincide con los «GB» que dice Windows, y bytes / 1 000 000 000 da una cifra mayor: la que pondría el fabricante.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| La calculadora no muestra **HEX**, **DEC**, **OCT** y **BIN** | No está en modo Programmer: menú ☰ → **Programmer** (*Programador*) |
| La calculadora no deja escribir algunas cifras (el 2, el 8 o las letras) | Está marcada otra base. Pulsa la base en la que escribes (**BIN**, **OCT**, **DEC** o **HEX**) antes de escribir el número |
| Un negativo sale con muchos unos a la izquierda en la calculadora | El tamaño de palabra es **QWORD** (64 bits). Pulsa el botón hasta **BYTE** para verlo con 8 bits |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| Se escribe de memoria la tabla de 0 a 15 en las cuatro bases |  |
| Se pasa de binario, octal y hexadecimal a decimal con la suma de potencias |  |
| Se pasa de decimal a otra base con divisiones sucesivas y se leen los restos de abajo arriba |  |
| Se pasa entre binario, octal y hexadecimal agrupando bits de 4 en 4 o de 3 en 3 |  |
| Se suma en binario con los acarreos |  |
| Se resta en complemento a 2 con 8 bits y se sabe leer un resultado negativo |  |
| Se aplican AND, OR, XOR y NOT bit a bit |  |
| Se sabe por qué un disco de 500 GB aparece como unos 465 GiB y está calculado con el disco propio |  |
| Se comprueba cualquier resultado con la calculadora en modo Programmer (*Programador*) |  |

---

## Hazlo tú

Dos tareas cortas, sin pasos, para comprobar que se ha entendido la práctica. Cada una lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### 1 · Un color de una página web

En una página web, el color `#2E8B57` son tres bytes en hexadecimal: el rojo, `2E`; el verde, `8B`; y el azul, `57`. Pasa cada uno a decimal y a binario con 8 bits, a mano.

**Pista.** A decimal, con la suma de potencias (paso 2); a binario, cada cifra hexadecimal son 4 bits (paso 4).

**Comprueba que…** en la calculadora, con **HEX** y cada byte, las líneas DEC y BIN dicen lo mismo que tu papel: `2E` es `46`, `8B` es `139` y `57` es `87`.

<details>
<summary>Solución</summary>

| Byte | Decimal | Binario |
|---|---|---|
| `2E` | 2·16 + 14 = **46** | 0010 1110 |
| `8B` | 8·16 + 11 = **139** | 1000 1011 |
| `57` | 5·16 + 7 = **87** | 0101 0111 |

La calculadora no escribe los ceros de la izquierda: para `2E` muestra `10 1110`, que con 8 bits es `0010 1110`.

</details>

### 2 · Una resta que sale negativa

Calcula 35 − 70 en complemento a 2 con 8 bits y di qué número es el resultado.

**Pista.** El resultado tiene que empezar por 1, porque es negativo; su valor se lee como en el resuelto 11.

**Comprueba que…** en la calculadora, con **BYTE**, `35` **−** `70` **=** da `-35`, con BIN `1101 1101`.

<details>
<summary>Solución</summary>

```
−70:     70              01000110
         invertido       10111001
         + 1           + 00000001
         = −70           10111010

35 − 70:  35             00100011
        + (−70)        + 10111010
        =                11011101   → empieza por 1: negativo

Su valor: invertido      00100010
         + 1           + 00000001
         =               00100011 = 35 → el resultado es −35
```

No hay desbordamiento: se suman números de distinto signo.

</details>

---

## Más práctica

Hazlos a mano, con el método, y compruébalos después con la calculadora. La solución de cada uno está en su desplegable.

**1.** Pasa 77₁₀ a binario, octal y hexadecimal.

<details>
<summary>Solución</summary>

77₁₀ = **1001101₂** = **115₈** = **4D₁₆**

</details>

**2.** Pasa 11100101₂ a decimal, octal y hexadecimal.

<details>
<summary>Solución</summary>

11100101₂ = **229₁₀** = **345₈** = **E5₁₆**

</details>

**3.** Pasa A9₁₆ a decimal, binario y octal.

<details>
<summary>Solución</summary>

A9₁₆ = **169₁₀** = **10101001₂** = **251₈**

</details>

**4.** Pasa 375₈ a decimal, binario y hexadecimal.

<details>
<summary>Solución</summary>

375₈ = **253₁₀** = **11111101₂** = **FD₁₆**

</details>

**5.** Pasa 200₁₀ a binario, octal y hexadecimal.

<details>
<summary>Solución</summary>

200₁₀ = **11001000₂** = **310₈** = **C8₁₆**

</details>

**6.** Suma 110111₂ + 101011₂ y comprueba el resultado en decimal.

<details>
<summary>Solución</summary>

110111₂ + 101011₂ = **1100010₂**; 55 + 43 = 98 = 64 + 32 + 2

</details>

**7.** Calcula 60 − 25 en complemento a 2 con 8 bits.

<details>
<summary>Solución</summary>

60 = 00111100; −25 = 11100111; la suma da 1 00100011 → se descarta el 9º bit: **00100011** = 35

</details>

**8.** Calcula 20 − 50 en complemento a 2 con 8 bits.

<details>
<summary>Solución</summary>

20 = 00010100; −50 = 11001110; la suma da **11100010**, que empieza por 1: su complemento a 2 es 00011110 = 30, así que es **−30**

</details>

**9.** Con C = 10110011₂ y D = 01101001₂, calcula C AND D, C OR D, C XOR D y NOT C.

<details>
<summary>Solución</summary>

C AND D = **00100001**; C OR D = **11111011**; C XOR D = **11011010**; NOT C = **01001100**

</details>

**10.** ¿Cuántos GiB muestra Windows para un disco de 1 TB? ¿Y para un pendrive de 32 GB?

<details>
<summary>Solución</summary>

1 TB = 10¹² / 1024³ ≈ **931,32 GiB**; 32 GB = 32 × 10⁹ / 1024³ ≈ **29,80 GiB**

</details>

**11.** Un USB (*Universal Serial Bus*) 2.0 transmite como mucho 480 Mb/s. ¿Cuántos MB/s son?

<details>
<summary>Solución</summary>

480 / 8 = **60 MB/s**

</details>

**12.** Con 16 bits, ¿cuál es el número más grande en binario puro? ¿Y el rango en complemento a 2?

<details>
<summary>Solución</summary>

Binario puro: 2¹⁶ − 1 = **65 535**. Complemento a 2: de **−32 768 a 32 767**

</details>

**13.** En complemento a 2 con 8 bits, ¿qué número es 11111111?

<details>
<summary>Solución</summary>

Empieza por 1: negativo. Invertido, 00000000; más 1, 00000001 = 1. Es **−1**

</details>

**14.** Con 20 bits de dirección y un byte en cada dirección, ¿cuánta memoria se direcciona? ¿Y con 24 bits?

<details>
<summary>Solución</summary>

2²⁰ = **1 MiB**; 2²⁴ = 2⁴ × 2²⁰ = **16 MiB**

</details>

**15.** ¿Cuántos bits de dirección hacen falta para 2 GiB de memoria, con un byte en cada dirección? ¿Y para 256 KiB?

<details>
<summary>Solución</summary>

2 GiB = 2¹ × 2³⁰ = 2³¹: **31 bits**; 256 KiB = 2⁸ × 2¹⁰ = 2¹⁸: **18 bits**

</details>

**16.** Una memoria tiene 2¹⁴ direcciones y en cada una caben 4 bytes. ¿Cuántos KiB tiene?

<details>
<summary>Solución</summary>

2¹⁴ = 2⁴ × 2¹⁰ = 16 Ki direcciones × 4 bytes = **64 KiB**

</details>
