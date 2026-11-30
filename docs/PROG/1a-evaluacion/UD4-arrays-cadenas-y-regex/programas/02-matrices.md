# PROG · Programa guiado · Matrices: crear, recorrer y sumar

**Para descargar:** el [proyecto](02-matrices.zip), con la carpeta `matrices`: el ejercicio resuelto que se lee y se prueba en esta guía. Se descomprime en `~/dam/prog/` con `cd ~/dam/prog && unzip /mnt/c/Users/<tu-usuario>/Downloads/02-matrices.zip`.

## Introducción

Un miniproyecto Java, `matrices`, con un ejercicio resuelto sobre una tabla de dos dimensiones, explicado parte por parte. Es el método `repasoMatrices()` de `src/matrices/Principal.java`, que ejecuta el `main`. Desde la carpeta `matrices/`, se compila y se ejecuta con:

```bash
javac -d bin src/matrices/Principal.java
java -cp bin matrices.Principal
```

**Enunciado:** con una tabla de 3 filas y 2 columnas de tipo `int`:

1. Crear la tabla.
2. Rellenarla.
3. Imprimirla.
4. Sumar la primera fila.
5. Sumar la segunda columna.
6. Sumar todos los valores de la tabla.

**Salida:**

```
[0, 1]
[2, 3]
[4, 5]
1
1
9
15
```

En el programa anterior, [las ausencias](01-arrays-ausencias.md), la tabla era de `boolean` y se recorría una columna para imprimir; aquí la tabla es de números, y se recorre para sumar.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear la tabla

**Qué se consigue.** Una tabla de 3 filas y 2 columnas de enteros, y saber cómo se nombra cada casilla.

**Lo que hay que saber.**

- `int[][]` es un array de dos dimensiones: un array **de arrays**. Cada fila es un `int[]` ([apuntes, apartado 2](../apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
- En `new int[3][2]`, el primer número es el de **filas** y el segundo, el de **columnas**.
- Los índices empiezan en 0: las filas van de la 0 a la 2, y las columnas, de la 0 a la 1.
- Al crearla, todas las casillas valen 0.

**Qué hay que hacer.**

En `repasoMatrices()`, la primera línea crea la tabla:

```java
int [][] tabla = new int[3][2];
```

| | Columna 0 | Columna 1 |
|---|---|---|
| **Fila 0** | `tabla[0][0]` | `tabla[0][1]` |
| **Fila 1** | `tabla[1][0]` | `tabla[1][1]` |
| **Fila 2** | `tabla[2][0]` | `tabla[2][1]` |

| Expresión | Valor | Qué es |
|---|---|---|
| `tabla.length` | 3 | El número de filas |
| `tabla[0].length` | 2 | El número de columnas (lo que mide una fila) |
| `tabla[1]` | Un `int[]` | La fila 1 entera |
| `tabla[1][0]` | Un `int` | Una casilla |

**Comprueba que…** desde la carpeta `matrices/`, `javac -d bin src/matrices/Principal.java` no muestra nada y en `bin/matrices` aparece `Principal.class`.

---

## Paso 2 · Rellenarla

**Qué se consigue.** La tabla llena con una fórmula que depende de la fila y la columna de cada casilla.

**Lo que hay que saber.**

- Los dos `for` están **anidados**. El de fuera recorre las filas. Por cada fila, el de dentro recorre todas sus columnas ([apuntes, apartado 2](../apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
- Las casillas se visitan en este orden: `[0][0]`, `[0][1]`, `[1][0]`, `[1][1]`, `[2][0]` y `[2][1]`.
- Sin llaves, cada `for` abarca solo la instrucción siguiente: el de fuera, el `for` de dentro; y el de dentro, la asignación. Las líneas con `//` no cuentan.
- Hay tres fórmulas, y solo está activa la última. Para probar otra, se pone `//` delante de la que está activa y se quita de la que se quiere probar.

**Qué hay que hacer.**

Debajo de la creación de la tabla están los dos `for` que la rellenan:

```java
for(int fila = 0; fila <=2; fila++)
    for(int col = 0; col <=1; col++ )
        //tabla[fila][col] = fila; //(0 0) (1 1) (2 2)
        //tabla[fila][col] = 2 - fila; //(2 2) (1 1) (0 0)
        tabla[fila][col] = col + 2 * fila; //(0 1) (2 3) (4 5)
```

| Fórmula | Tabla que sale | Por qué |
|---|---|---|
| `tabla[fila][col] = fila;` | `[0, 0]` `[1, 1]` `[2, 2]` | Cada casilla vale el número de su fila |
| `tabla[fila][col] = 2 - fila;` | `[2, 2]` `[1, 1]` `[0, 0]` | La misma tabla, al revés: la fila 0 vale 2 − 0 y la fila 2 vale 2 − 2 |
| `tabla[fila][col] = col + 2 * fila;` | `[0, 1]` `[2, 3]` `[4, 5]` | Los números del 0 al 5, seguidos |

Con la tercera fórmula, cada fila tiene 2 columnas, así que la fila `f` empieza en `2 * f`. Al sumarle `col` (0 o 1), sale el número siguiente:

| `fila` | `col` | `col + 2 * fila` |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 2 |
| 1 | 1 | 3 |
| 2 | 0 | 4 |
| 2 | 1 | 5 |

**Comprueba que…** al ejecutar, las tres primeras líneas son las de la tercera fórmula:

```
[0, 1]
[2, 3]
[4, 5]
```

---

## Paso 3 · Imprimirla

**Qué se consigue.** Cada fila de la tabla escrita en una línea, con sus valores entre corchetes.

**Lo que hay que saber.**

- El `for` mejorado (*for-each*) recorre la tabla fila a fila. En cada vuelta, `fila` es un `int[]`: un array de una dimensión ([apuntes, apartado 1](../apuntes.md#1-arrays)).
- `Arrays.toString` convierte un array en texto, con corchetes y comas: `[0, 1]`. Necesita `import java.util.Arrays;` ([apuntes, apartado 3](../apuntes.md#3-la-clase-arrays)).
- `System.out.println(tabla)` no sirve: imprime algo como `[[I@1b6d3586`, que es la referencia del array y no su contenido.

**Qué hay que hacer.**

Debajo del relleno, el `for` mejorado imprime la tabla:

```java
for(int [] fila : tabla)
    System.out.println(Arrays.toString(fila));
```

**Comprueba que…** si se cambia `Arrays.toString(fila)` por `fila`, las tres primeras líneas dejan de ser números y salen tres referencias, como estas (los números de detrás de `@` cambian en cada ejecución):

```
[I@2b2fa4f7
[I@1dbd16a6
[I@7ad041f3
```

Después, deja la línea como estaba.

---

## Paso 4 · Sumar la primera fila

**Qué se consigue.** La suma de la primera fila, hecha de dos formas que dan lo mismo.

**Lo que hay que saber.**

- En el código, el comentario dice «Sumar la fila 1» contando desde 1: es la **primera fila**, `tabla[0]`.
- `tabla[0]` es un array de una dimensión, `[0, 1]`, y el `for` mejorado lo recorre dato a dato.
- `tabla[0].length` es el número de columnas, 2. Así el bucle sirve aunque la tabla cambie de tamaño, sin escribir un 1 a mano como en `col <=1` ([apuntes, apartado 2](../apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
- `total = 0;` antes de empezar: si no, se seguiría sumando sobre el resultado anterior y saldría 2.

**Qué hay que hacer.**

Se suma de dos formas, y las dos dan `1` (0 + 1).

**Con un `for` mejorado:**

```java
int total = 0;
for(int dato : tabla[0])
    total = total + dato;
System.out.println(total);
```

**Con un `for` con índice:**

```java
total = 0;
for(int col = 0; col < tabla[0].length; col++)
    total = total + tabla[0][col];
System.out.println(total);
```

| Vuelta | `col` | `tabla[0][col]` | `total` |
|---|---|---|---|
| Antes | | | 0 |
| 1ª | 0 | 0 | 0 |
| 2ª | 1 | 1 | 1 |

**Comprueba que…** las líneas cuarta y quinta de la salida son las dos sumas, iguales:

```
1
1
```

---

## Paso 5 · Sumar la segunda columna

**Qué se consigue.** La suma de la segunda columna, recorriendo las filas con la columna fija.

**Lo que hay que saber.**

- «Sumar la columna 2» también cuenta desde 1: es la **segunda columna**, la de índice `1`.
- Una columna **no es un array**: sus datos están cada uno en una fila distinta. Por eso no hay un `tabla[?]` que la dé entera, y no se puede recorrer con un `for` mejorado.
- Se recorren las filas con un índice, hasta `tabla.length` (3), y la columna queda fija: `tabla[fila][1]` ([apuntes, apartado 2](../apuntes.md#2-matrices-arrays-de-dos-dimensiones)).

**Qué hay que hacer.**

```java
total = 0;
for(int fila = 0; fila < tabla.length; fila++)
    total = total + tabla[fila][1];
System.out.println(total);
```

| Vuelta | `fila` | `tabla[fila][1]` | `total` |
|---|---|---|---|
| Antes | | | 0 |
| 1ª | 0 | 1 | 1 |
| 2ª | 1 | 3 | 4 |
| 3ª | 2 | 5 | 9 |

| | Sumar una fila | Sumar una columna |
|---|---|---|
| Qué índice cambia | La columna | La fila |
| Qué índice queda fijo | La fila: `tabla[0][col]` | La columna: `tabla[fila][1]` |
| Hasta dónde llega el bucle | `tabla[0].length` (columnas) | `tabla.length` (filas) |
| ¿Sirve el `for` mejorado? | Sí, una fila es un array | No |

**Comprueba que…** la sexta línea de la salida es `9` (1 + 3 + 5).

---

## Paso 6 · Sumar toda la tabla

**Qué se consigue.** La suma de todos los valores de la tabla, fila a fila.

**Lo que hay que saber.**

- Son dos `for` mejorados anidados: el de fuera da cada fila (`int[]`) y el de dentro, cada dato de esa fila (`int`) ([apuntes, apartado 2](../apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
- `totalFila` vuelve a 0 al empezar **cada** fila, suma sus datos y se añade a `totalTabla` al acabar la fila.
- Aquí sí hay llaves, porque el `for` de fuera hace tres cosas.

**Qué hay que hacer.**

```java
int totalTabla = 0;
int totalFila;
for(int[] fila : tabla){
    totalFila = 0;
    for(int dato : fila){
        totalFila = totalFila + dato;
    }
    totalTabla = totalTabla + totalFila;
}
System.out.println(totalTabla);
```

| Fila | Datos | `totalFila` | `totalTabla` |
|---|---|---|---|
| 0 | `[0, 1]` | 1 | 1 |
| 1 | `[2, 3]` | 5 | 6 |
| 2 | `[4, 5]` | 9 | 15 |

**Comprueba que…** la última línea de la salida es `15`, y que la salida completa es la del enunciado.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `Error: Could not find or load main class matrices.Principal` | Se ha ejecutado desde otra carpeta o sin compilar: desde la carpeta `matrices/`, `javac -d bin src/matrices/Principal.java` y después `java -cp bin matrices.Principal` |
| Salen cosas como `[I@1b6d3586` en lugar de los números | Se imprime la fila (`fila`) en lugar de `Arrays.toString(fila)` (paso 3) |
| `error: cannot find symbol` en `Arrays` | Falta `import java.util.Arrays;` debajo de `package matrices;` |
| `ArrayIndexOutOfBoundsException` | Un índice se sale de la tabla: con 3 filas, la última es la 2, y con 2 columnas, la 1. Con `<=`, el límite es el último índice (`fila <= 2`); con `<`, el tamaño (`fila < tabla.length`) |
| Las sumas no coinciden con las del enunciado | Está activa otra fórmula del relleno (paso 2): solo la tercera va sin `//` |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `javac -d bin src/matrices/Principal.java` no muestra nada y en `bin/matrices` está `Principal.class` (paso 1) |  |
| Las tres primeras líneas son `[0, 1]`, `[2, 3]` y `[4, 5]` (pasos 2 y 3) |  |
| La cuarta y la quinta línea son `1` (paso 4) |  |
| La sexta línea es `9` (paso 5) |  |
| La última línea es `15` y la salida completa es la del enunciado (paso 6) |  |

Además, activa la primera fórmula del paso 2, `tabla[fila][col] = fila;` (quitando `//` de esa línea y poniéndolo en la tercera), compila y ejecuta. Antes de ejecutar, piensa qué deberían dar las sumas. La salida es:

```
[0, 0]
[1, 1]
[2, 2]
0
0
3
6
```

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Con la tercera fórmula del paso 2, la que viene activa, añade al final de `repasoMatrices()` dos sumas más: la de la **primera columna** (la «columna 1», contando desde 1, como en los comentarios del código) y la de la **última fila**, sin escribir su número a mano.

**Pista.** La primera columna se suma como la segunda (paso 5), con la columna fija en el índice 0. La última fila se suma como la primera (paso 4), con un `for` mejorado, pero su índice sale de `tabla.length`: las filas van de 0 a `tabla.length - 1`.

**Debe salir**, con dos líneas más al final:

```
[0, 1]
[2, 3]
[4, 5]
1
1
9
15
6
9
```

<details>
<summary>Solución</summary>

Al final de `repasoMatrices()`, debajo de `System.out.println(totalTabla);`:

```java
        // Sumar la columna 1
        total = 0;
        for(int fila = 0; fila < tabla.length; fila++)
            total = total + tabla[fila][0];
        System.out.println(total);

        // Sumar la última fila
        total = 0;
        for(int dato : tabla[tabla.length - 1])
            total = total + dato;
        System.out.println(total);
```

- La primera columna: la columna queda fija (`[0]`) y cambia la fila, hasta `tabla.length`. Suma 0 + 2 + 4 = `6`.
- La última fila es `tabla[tabla.length - 1]`, es decir, `tabla[2]`: `[4, 5]`, que suma `9`. Con `tabla.length - 1`, el código sirve aunque la tabla tenga más o menos filas.
- `tabla[tabla.length]` daría `ArrayIndexOutOfBoundsException`: con 3 filas, la última es la 2.
- `total = 0;` antes de cada suma, para no seguir sumando sobre la anterior.

</details>

## Más práctica

Cuatro programas con matrices. Cada uno va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/matrices/` (`mkdir -p ~/dam/prog/tabla-multiplicar/src/matrices`); se compila con `javac -d bin src/matrices/*.java` y se ejecuta con el nombre de su clase (`java -cp bin matrices.TablaMultiplicar`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. Las tablas de multiplicar

Escribe el programa **`tabla-multiplicar`** (clase `TablaMultiplicar`): crea una tabla de 5 filas y 5 columnas, rellénala con las tablas de multiplicar del 1 al 5 (la fila 0 es la tabla del 1; la fila 4, la del 5), imprímela fila a fila con `Arrays.toString` y escribe la suma de la **diagonal**: las casillas en las que la fila y la columna son la misma.

**Debe salir:**

```
[1, 2, 3, 4, 5]
[2, 4, 6, 8, 10]
[3, 6, 9, 12, 15]
[4, 8, 12, 16, 20]
[5, 10, 15, 20, 25]
Suma de la diagonal: 55
```

<details>
<summary>Solución</summary>

`src/matrices/TablaMultiplicar.java`:

```java
package matrices;

import java.util.Arrays;

// tabla-multiplicar: las tablas del 1 al 5 en una matriz, y la suma de su diagonal
public class TablaMultiplicar {

    public static void main(String[] args) {
        int[][] tabla = new int[5][5];

        for (int fila = 0; fila < tabla.length; fila++)
            for (int col = 0; col < tabla[fila].length; col++)
                tabla[fila][col] = (fila + 1) * (col + 1);

        for (int[] fila : tabla)
            System.out.println(Arrays.toString(fila));

        int diagonal = 0;
        for (int i = 0; i < tabla.length; i++)
            diagonal = diagonal + tabla[i][i];
        System.out.println("Suma de la diagonal: " + diagonal);
    }
}
```

- La fórmula es como las del paso 2, con la fila y la columna: los índices empiezan en 0 y las tablas en 1, por eso se suma 1 a cada uno.
- Los bucles llegan hasta `tabla.length` y `tabla[fila].length`, no hasta un número escrito a mano.
- La diagonal necesita un solo bucle: en cada casilla, la fila y la columna valen lo mismo, `tabla[i][i]`. Suma 1 + 4 + 9 + 16 + 25 = `55`.

</details>

### 2. La suma de cada fila y de cada columna

Escribe el programa **`sumas-tabla`** (clase `SumasTabla`): con la tabla `{{3, 8, 1}, {4, 4, 4}, {9, 0, 2}}`, escribe la suma de cada fila, una por línea, y después las sumas de las columnas, guardadas en un array `int[] sumaColumnas` que se imprime con `Arrays.toString`.

**Debe salir:**

```
Fila 0: 12
Fila 1: 12
Fila 2: 11
Columnas: [16, 12, 7]
```

<details>
<summary>Solución</summary>

`src/matrices/SumasTabla.java`:

```java
package matrices;

import java.util.Arrays;

// sumas-tabla: la suma de cada fila y de cada columna de una matriz
public class SumasTabla {

    public static void main(String[] args) {
        int[][] tabla = {{3, 8, 1}, {4, 4, 4}, {9, 0, 2}};

        for (int fila = 0; fila < tabla.length; fila++) {
            int total = 0;
            for (int dato : tabla[fila])
                total = total + dato;
            System.out.println("Fila " + fila + ": " + total);
        }

        int[] sumaColumnas = new int[tabla[0].length];
        for (int fila = 0; fila < tabla.length; fila++)
            for (int col = 0; col < tabla[fila].length; col++)
                sumaColumnas[col] = sumaColumnas[col] + tabla[fila][col];
        System.out.println("Columnas: " + Arrays.toString(sumaColumnas));
    }
}
```

- Una tabla también se puede crear con sus valores, entre llaves: cada fila va entre sus propias llaves ([apuntes, apartado 2](../apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
- Cada fila se suma como la primera en el paso 4. `total` se declara **dentro** del `for` de fuera, así que vuelve a empezar en 0 en cada fila.
- `sumaColumnas` tiene una casilla por columna (`tabla[0].length`), que empieza en 0. Cada dato se suma a la casilla de su columna: al acabar, cada casilla tiene la suma de su columna.

</details>

### 3. El mayor y dónde está

Escribe el programa **`mayor-tabla`** (clase `MayorTabla`): con la tabla `{{3, 8, 1}, {4, 12, 4}, {9, 0, 2}, {7, 5, 6}}`, escribe el valor mayor y en qué fila y en qué columna está.

**Debe salir:**

```
El mayor es 12, en la fila 1 y la columna 1
```

<details>
<summary>Solución</summary>

`src/matrices/MayorTabla.java`:

```java
package matrices;

// mayor-tabla: el valor mayor de una matriz y la casilla donde está
public class MayorTabla {

    public static void main(String[] args) {
        int[][] tabla = {{3, 8, 1}, {4, 12, 4}, {9, 0, 2}, {7, 5, 6}};

        int filaMayor = 0;
        int colMayor = 0;
        for (int fila = 0; fila < tabla.length; fila++)
            for (int col = 0; col < tabla[fila].length; col++)
                if (tabla[fila][col] > tabla[filaMayor][colMayor]) {
                    filaMayor = fila;
                    colMayor = col;
                }

        System.out.println("El mayor es " + tabla[filaMayor][colMayor]
                + ", en la fila " + filaMayor + " y la columna " + colMayor);
    }
}
```

- Se guarda la **casilla** del mayor (su fila y su columna), no solo su valor: con las dos posiciones se saca el valor, `tabla[filaMayor][colMayor]`.
- Al principio, el mayor es la primera casilla, `[0][0]`, y se compara con todas, como `posicionMayor` en la «Más práctica» de [las ausencias](01-arrays-ausencias.md#más-práctica), pero con dos índices.
- La tabla tiene 4 filas y 3 columnas: los bucles sirven igual porque usan `tabla.length` y `tabla[fila].length`.

</details>

### 4. El mejor de cada trimestre

Escribe el programa **`mejor-trimestre`** (clase `MejorTrimestre`): con los nombres `{"Noa", "Brais", "Ana"}` y sus notas de los tres trimestres, una fila por estudiante, `{{11, 60, 16}, {9, 46, 19}, {6, 64, 44}}`, escribe quién tiene la mejor nota de cada trimestre y quién tiene la mejor media. Escribe tres métodos: `int mejorDelTrimestre(int[][] notas, int trimestre)`, que devuelve la fila de la nota más alta de esa columna; `double media(int[] fila)`, y `int mejorDelCurso(int[][] notas)`, que devuelve la fila de la media más alta.

**Debe salir:**

```
Trimestre 1: Noa, con 11
Trimestre 2: Ana, con 64
Trimestre 3: Ana, con 44
Mejor media: Ana, con 38.0
```

<details>
<summary>Solución</summary>

`src/matrices/MejorTrimestre.java`:

```java
package matrices;

// mejor-trimestre: quién tiene la mejor nota de cada trimestre y la mejor media del curso
public class MejorTrimestre {

    public static void main(String[] args) {
        String[] nombres = {"Noa", "Brais", "Ana"};
        int[][] notas = {{11, 60, 16}, {9, 46, 19}, {6, 64, 44}};

        for (int trimestre = 1; trimestre <= 3; trimestre++) {
            int pos = mejorDelTrimestre(notas, trimestre);
            System.out.println("Trimestre " + trimestre + ": " + nombres[pos] + ", con " + notas[pos][trimestre - 1]);
        }
        int pos = mejorDelCurso(notas);
        System.out.println("Mejor media: " + nombres[pos] + ", con " + media(notas[pos]));
    }

    // Devuelve la fila de la nota más alta de un trimestre (1, 2 o 3): el máximo de su columna
    static int mejorDelTrimestre(int[][] notas, int trimestre) {
        int col = trimestre - 1;
        int mejor = 0;
        for (int fila = 1; fila < notas.length; fila++) {
            if (notas[fila][col] > notas[mejor][col]) {
                mejor = fila;
            }
        }
        return mejor;
    }

    // Devuelve la media de una fila: las notas de un estudiante
    static double media(int[] fila) {
        int suma = 0;
        for (int nota : fila) {
            suma = suma + nota;
        }
        return (double) suma / fila.length;
    }

    // Devuelve la fila con la media más alta
    static int mejorDelCurso(int[][] notas) {
        int mejor = 0;
        for (int fila = 1; fila < notas.length; fila++) {
            if (media(notas[fila]) > media(notas[mejor])) {
                mejor = fila;
            }
        }
        return mejor;
    }
}
```

- `mejorDelTrimestre` recorre una **columna**: la columna queda fija (`col`) y se mueve la fila, como al sumar la segunda columna en el [paso 5](#paso-5--sumar-la-segunda-columna). Los trimestres se cuentan desde 1 y las columnas desde 0: por eso `trimestre - 1`.
- `media` recibe una **fila**, `notas[pos]`, que es un array de una dimensión: se recorre con un for-each ([apuntes, apartado 2](../apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
- Los dos «mejores» buscan la posición del máximo, como en «El mayor y dónde está»: se empieza por la fila 0 y se compara con las demás. Devuelven la fila, y con ella se saca el nombre, `nombres[pos]`, y la nota.

</details>

## Para ampliar

**Dónde consultar.**

- **Arrays y matrices:** los [apuntes de arrays y cadenas](../apuntes.md), apartados 1 a 3.
