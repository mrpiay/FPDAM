# PROG · Programa guiado · Conversiones y formatos

**Para descargar:** el [proyecto terminado](03-conversiones-y-formatos.zip), con la carpeta `tabla-notas`, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`tabla-notas`**, un programa en Java que lee el nombre de una persona, las notas de tres exámenes y la nota de prácticas, calcula la media de los exámenes y la nota final, y lo escribe todo en una tabla con las columnas alineadas.

El objetivo no es solo que el programa funcione, sino entender las **conversiones de tipo**: las que hace Java sola (**implícitas**) y las que hay que pedir (**explícitas**, con *casting*), qué se pierde al pasar de decimal a entero y cómo se convierte un texto en número. Y, además, la **salida con formato**: `printf` y `String.format`, con decimales fijos, anchos y alineación.

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**, como en el programa [Tipos, operadores y consola](02-tipos-operadores-y-consola.md).

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué hace el programa, qué datos usa y cómo se organiza el código.
- **Parte 2. Implementación paso a paso:** se crea el proyecto y se escribe cada parte. Después de cada paso se compila y se comprueba la salida.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Los datos y sus tipos](#2-los-datos-y-sus-tipos)
  - [3. Cómo se organiza el código](#3-cómo-se-organiza-el-código)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 1 · Crear el proyecto: conversiones implícitas](#paso-1--crear-el-proyecto-conversiones-implícitas)
  - [Paso 2 · Conversiones explícitas: el casting](#paso-2--conversiones-explícitas-el-casting)
  - [Paso 3 · Escribir con formato: printf](#paso-3--escribir-con-formato-printf)
  - [Paso 4 · Anchos y alineación: la tabla](#paso-4--anchos-y-alineación-la-tabla)
  - [Paso 5 · Leer texto y convertirlo en números](#paso-5--leer-texto-y-convertirlo-en-números)
- [Si algo falla](#si-algo-falla)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

Así se usa al terminar, en la terminal. Lo que escribe la persona va detrás de cada `:` y termina con **Intro**:

```
Nombre: Ana
Examen 1: 7
Examen 2: 8
Examen 3: 8
Prácticas: 7.5
Notas de Ana
Prueba          Nota
--------------------
Examen 1           7
Examen 2           8
Examen 3           8
Prácticas       7.50
Media exám.     7.67
Nota final      7.62
Truncada           7
Redondeada         8
```

- La **nota final** es la media de los exámenes, que cuenta un 70 %, más la nota de prácticas, que cuenta un 30 %.
- **Truncada** es la nota final sin sus decimales, y **redondeada**, al entero más cercano.
- Los nombres de las pruebas van pegados a la izquierda, y las notas, a la derecha, todas en la misma columna. Los decimales salen siempre con dos cifras.

Hasta el paso 5, los datos van escritos en el código: así cada conversión se comprueba en cuanto se escribe, sin teclear nada.

## 2. Los datos y sus tipos

| Dato | Tipo | Ejemplo | Por qué ese tipo |
|---|---|---|---|
| `nombre` | `String` | `"Ana"` | Es un texto |
| `examen1`, `examen2`, `examen3` | `int` | `7` | Las notas de los exámenes son enteras |
| `suma` | `int` | `23` | La suma de tres enteros |
| `practicas` | `double` | `7.5` | La nota de prácticas puede llevar decimales |
| `mediaExamenes`, `notaFinal` | `double` | `7.666666666666667` | Las medias llevan decimales |
| `notaTruncada`, `notaRedondeada` | `int` | `7` | La nota final convertida en entero |

Y dos **constantes**: `PESO_EXAMENES` (`0.7`) y `PESO_PRACTICAS` (`0.3`), lo que cuenta cada parte en la nota final.

Los datos son de dos tipos numéricos distintos, `int` y `double`, y se mezclan en las cuentas: por eso hacen falta conversiones.

## 3. Cómo se organiza el código

Una sola clase, `Notas`, en el paquete `formatos`, con todo dentro del `main`:

```
tabla-notas/
└── src/
    └── formatos/
        └── Notas.java   el programa: los datos, los cálculos y la tabla
```

Dentro del `main`, el código va por bloques, cada uno con su comentario: las constantes, los datos, los cálculos y la tabla.

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto: conversiones implícitas

**Qué se consigue.** El proyecto `tabla-notas`, con una suma que Java convierte sola de `int` a `double`, y el error que da al revés.

**Lo que hay que saber.**

- `double sumaDecimal = suma;` guarda un `int` en un `double`. Java lo convierte **sola**, porque en un `double` cabe cualquier `int` sin perder nada: es una conversión **implícita** ([apuntes, apartado 5](../apuntes.md#5-conversiones-de-tipo)). Al escribirlo, sale con decimal: `23.0`.
- En `suma + practicas` se suman un `int` y un `double`. Antes de sumar, Java convierte el `int` en `double`, y el resultado es `double`: `30.5`.

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/tabla-notas/src/formatos
cd ~/dam/prog/tabla-notas
code .
```

Desde la carpeta `tabla-notas/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/formatos/*.java
java -cp bin formatos.Notas
```

Crea `src/formatos/Notas.java`:

```java
package formatos;

/*
 * tabla-notas: con las notas de tres exámenes y la de prácticas,
 * calcula la media de los exámenes y la nota final,
 * y las escribe en una tabla.
 */
public class Notas {

    public static void main(String[] args) {
        // Los datos: de momento, escritos en el código
        String nombre = "Ana";
        int examen1 = 7;
        int examen2 = 8;
        int examen3 = 8;
        double practicas = 7.5;

        // Conversiones implícitas: de int a double, sin perder nada
        int suma = examen1 + examen2 + examen3;
        double sumaDecimal = suma;
        double todo = suma + practicas;

        System.out.println("Notas de " + nombre);
        System.out.println("Suma de los exámenes: " + suma);
        System.out.println("La misma suma en un double: " + sumaDecimal);
        System.out.println("Suma con las prácticas: " + todo);
    }
}
```

**Comprueba que…** al compilar y ejecutar, sale:

```
Notas de Ana
Suma de los exámenes: 23
La misma suma en un double: 23.0
Suma con las prácticas: 30.5
```

Al revés no funciona: un `double` no cabe en un `int` sin perder los decimales, y Java no lo hace sola. Para verlo, añade esta línea debajo de `int suma = …` y compila:

```java
        int practicasEntera = practicas;
```

**Comprueba que…** `javac` da este error y no compila:

```
src/formatos/Notas.java:20: error: incompatible types: possible lossy conversion from double to int
        int practicasEntera = practicas;
                              ^
1 error
```

*Possible lossy conversion* quiere decir «conversión en la que se puede perder información». **Borra la línea** antes de seguir.

---

## Paso 2 · Conversiones explícitas: el casting

**Qué se consigue.** La media de los exámenes y la nota final, con conversiones explícitas (*casting*) de `int` a `double` y de `double` a `int`.

**Lo que hay que saber.**

- Un **casting** es el tipo entre paréntesis delante de un valor: `(double) suma` convierte `suma` en `double`. Es una conversión **explícita**: la pide quien escribe el código ([apuntes, apartado 5](../apuntes.md#5-conversiones-de-tipo)).
- Las tres medias muestran que importa **cuándo** se convierte:
  - `suma / 3` divide dos `int` y da `7`; después, al guardarlo en un `double`, queda `7.0`. Los decimales ya se habían perdido.
  - `(double) (suma / 3)` hace lo mismo: el paréntesis obliga a dividir primero, y lo que se convierte es el `7`.
  - `(double) suma / 3` convierte `suma` en `23.0` **antes** de dividir. Como uno de los dos es decimal, el `3` se convierte solo (implícita) y la división es decimal: `7.666666666666667`.
- `(int) notaFinal` convierte un `double` en `int`: **corta** los decimales, no redondea. `7.616…` queda en `7`.
- `Math.round(notaFinal)` redondea al entero más cercano, `8`, pero devuelve un `long`, y un `long` no cabe en un `int` sin casting: por eso lleva `(int)` delante ([apuntes, apartado 7](../apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string)).

**Qué hay que hacer.**

Al principio del `main`, encima de los datos, añade las constantes:

```java
        // Lo que cuenta cada parte en la nota final
        final double PESO_EXAMENES = 0.7;
        final double PESO_PRACTICAS = 0.3;

```

Al final del `main`, debajo de los `println`, añade:

```java

        // La media: el casting a double tiene que ir antes de dividir
        double mediaMal = suma / 3;               // divide dos int: 7, y después lo guarda como 7.0
        double mediaTarde = (double) (suma / 3);  // también divide antes de convertir: 7.0
        double mediaExamenes = (double) suma / 3; // convierte suma y después divide: 7.666…

        System.out.println("suma / 3: " + mediaMal);
        System.out.println("(double) (suma / 3): " + mediaTarde);
        System.out.println("(double) suma / 3: " + mediaExamenes);

        // La nota final, y dos formas de pasarla a int
        double notaFinal = mediaExamenes * PESO_EXAMENES + practicas * PESO_PRACTICAS;
        int notaTruncada = (int) notaFinal;                // quita los decimales
        int notaRedondeada = (int) Math.round(notaFinal);  // redondea; Math.round devuelve un long

        System.out.println("Nota final: " + notaFinal);
        System.out.println("Truncada: " + notaTruncada);
        System.out.println("Redondeada: " + notaRedondeada);
```

**Comprueba que…** debajo de lo del paso 1, sale:

```
suma / 3: 7.0
(double) (suma / 3): 7.0
(double) suma / 3: 7.666666666666667
Nota final: 7.616666666666666
Truncada: 7
Redondeada: 8
```

`7.666… × 0,7 + 7,5 × 0,3` da `7.616…`. El último decimal, un `6` donde a mano saldría un `7`, viene de que el ordenador guarda los decimales en binario, con una precisión limitada: por eso no se escriben así, con todas sus cifras, sino con formato, que es lo del paso siguiente.

---

## Paso 3 · Escribir con formato: printf

**Qué se consigue.** Los resultados escritos con `printf`, con los decimales fijos a dos cifras.

**Lo que hay que saber.**

- `printf` recibe primero el **formato**, un texto con huecos que empiezan por `%`, los **especificadores de formato**, y después los datos, separados por comas. Cada hueco se cambia por un dato, en el orden en que van ([apuntes, apartado 6](../apuntes.md#6-entrada-y-salida-por-consola)).
- El hueco dice el tipo del dato: `%s` un texto, `%d` un entero y `%f` un decimal. `%.2f` escribe el decimal **redondeado a dos cifras**: `7.666…` sale `7.67`, y `7.5`, `7.50`. La variable no cambia: solo cómo se escribe.
- `printf` no salta de línea solo: el salto es `%n`, al final de cada formato.
- En la última línea hay tres huecos y tres datos: `%.2f` para `notaFinal`, y los dos `%d` para `notaTruncada` y `notaRedondeada`.

**Qué hay que hacer.**

Las líneas de prueba ya han servido. Cambia el `main` entero por este: se quedan las constantes, los datos y los cálculos que hacen falta, y los `println` pasan a ser `printf`:

```java
    public static void main(String[] args) {
        // Lo que cuenta cada parte en la nota final
        final double PESO_EXAMENES = 0.7;
        final double PESO_PRACTICAS = 0.3;

        // Los datos: de momento, escritos en el código
        String nombre = "Ana";
        int examen1 = 7;
        int examen2 = 8;
        int examen3 = 8;
        double practicas = 7.5;

        // Los cálculos
        int suma = examen1 + examen2 + examen3;
        double mediaExamenes = (double) suma / 3;
        double notaFinal = mediaExamenes * PESO_EXAMENES + practicas * PESO_PRACTICAS;
        int notaTruncada = (int) notaFinal;
        int notaRedondeada = (int) Math.round(notaFinal);

        // La salida con formato: cada hueco (%) se cambia por el dato que le toca, en orden
        System.out.printf("Notas de %s%n", nombre);
        System.out.printf("Exámenes: %d, %d y %d%n", examen1, examen2, examen3);
        System.out.printf("Prácticas: %.2f%n", practicas);
        System.out.printf("Media de los exámenes: %.2f%n", mediaExamenes);
        System.out.printf("Nota final: %.2f (truncada %d, redondeada %d)%n", notaFinal, notaTruncada, notaRedondeada);
    }
```

**Comprueba que…** la salida completa es:

```
Notas de Ana
Exámenes: 7, 8 y 8
Prácticas: 7.50
Media de los exámenes: 7.67
Nota final: 7.62 (truncada 7, redondeada 8)
```

---

## Paso 4 · Anchos y alineación: la tabla

**Qué se consigue.** La salida convertida en una tabla, con las columnas alineadas.

**Lo que hay que saber.**

- El número entre `%` y la letra es el **ancho**: cuántos caracteres ocupa el dato, como poco. Si es más corto, se rellena con espacios ([apuntes, «Salida con formato: anchos y alineación»](../apuntes.md#salida-con-formato-anchos-y-alineación)).
  - `%8d` escribe el entero en 8 caracteres, **pegado a la derecha**: `7` queda como siete espacios y el `7`.
  - `%-12s` escribe el texto en 12 caracteres, **pegado a la izquierda**: el `-` cambia el lado.
  - `%8.2f` junta las dos cosas: 8 caracteres y dos decimales.
- Todas las filas usan los mismos anchos (12 y 8), así que cada columna empieza en el mismo sitio y las notas quedan una debajo de otra, con las unidades alineadas.
- **`String.format`** recibe lo mismo que `printf`, pero no escribe nada: **devuelve** el texto. Así la cabecera se guarda en `cabecera`, se escribe con `println` y, además, se mide: `cabecera.length()` es `20` (12 + 8).
- `"-".repeat(n)` repite el texto `n` veces: la línea de guiones mide lo mismo que la cabecera.

**Qué hay que hacer.**

Cambia el bloque de la salida con formato, desde su comentario hasta el último `printf`, por este:

```java
        // La tabla: %-12s, un texto en 12 caracteres pegado a la izquierda;
        // %8d y %8.2f, un número en 8 caracteres pegado a la derecha
        String cabecera = String.format("%-12s%8s", "Prueba", "Nota");
        System.out.printf("Notas de %s%n", nombre);
        System.out.println(cabecera);
        System.out.println("-".repeat(cabecera.length()));
        System.out.printf("%-12s%8d%n", "Examen 1", examen1);
        System.out.printf("%-12s%8d%n", "Examen 2", examen2);
        System.out.printf("%-12s%8d%n", "Examen 3", examen3);
        System.out.printf("%-12s%8.2f%n", "Prácticas", practicas);
        System.out.printf("%-12s%8.2f%n", "Media exám.", mediaExamenes);
        System.out.printf("%-12s%8.2f%n", "Nota final", notaFinal);
        System.out.printf("%-12s%8d%n", "Truncada", notaTruncada);
        System.out.printf("%-12s%8d%n", "Redondeada", notaRedondeada);
```

**Comprueba que…** la salida completa es:

```
Notas de Ana
Prueba          Nota
--------------------
Examen 1           7
Examen 2           8
Examen 3           8
Prácticas       7.50
Media exám.     7.67
Nota final      7.62
Truncada           7
Redondeada         8
```

---

## Paso 5 · Leer texto y convertirlo en números

**Qué se consigue.** Los datos se leen del teclado como texto y se convierten en números.

**Lo que hay que saber.**

- Todo se lee igual, con `nextLine()`, que devuelve la línea como `String`. Después, el texto se convierte en número ([apuntes, apartado 5](../apuntes.md#5-conversiones-de-tipo)):
  - `Integer.parseInt("7")` da el `int` `7`.
  - `Double.parseDouble("7.5")` da el `double` `7.5`.
- No es un *casting*: `(int) "7"` no compila, porque un `String` no es un número. Para pasar de texto a número hacen falta estos métodos.
- Si el texto no es un número, la conversión falla y el programa se para con `NumberFormatException` (cómo evitarlo es de la UD2).
- `Double.parseDouble` solo entiende el **punto** como separador decimal: `7.5`, no `7,5`.
- El resto del programa no cambia ([apuntes, «Leer números con `Scanner`»](../apuntes.md#leer-números-con-scanner)).

**Qué hay que hacer.**

Debajo de `package formatos;`, añade:

```java

import java.util.Scanner;
```

Cambia el bloque de los datos por este:

```java
        // Los datos: se leen del teclado como texto y se convierten en números
        Scanner teclado = new Scanner(System.in);
        System.out.print("Nombre: ");
        String nombre = teclado.nextLine();
        System.out.print("Examen 1: ");
        int examen1 = Integer.parseInt(teclado.nextLine());
        System.out.print("Examen 2: ");
        int examen2 = Integer.parseInt(teclado.nextLine());
        System.out.print("Examen 3: ");
        int examen3 = Integer.parseInt(teclado.nextLine());
        System.out.print("Prácticas: ");
        double practicas = Double.parseDouble(teclado.nextLine());
```

Compila, ejecuta y escribe los datos de Ana, cada uno seguido de **Intro**.

**Comprueba que…** la terminal queda así:

```
Nombre: Ana
Examen 1: 7
Examen 2: 8
Examen 3: 8
Prácticas: 7.5
Notas de Ana
Prueba          Nota
--------------------
Examen 1           7
Examen 2           8
Examen 3           8
Prácticas       7.50
Media exám.     7.67
Nota final      7.62
Truncada           7
Redondeada         8
```

Ahora otra prueba sin teclear, con la orden `printf` de la terminal y una tubería, como en el programa [Tipos, operadores y consola](02-tipos-operadores-y-consola.md#paso-5--leer-los-datos-del-teclado):

```bash
printf 'Brais Souto\n5\n4\n6\n8.25\n' | java -cp bin formatos.Notas
```

**Comprueba que…** sale esto (lo escrito no se ve, y las preguntas quedan seguidas en la primera línea):

```
Nombre: Examen 1: Examen 2: Examen 3: Prácticas: Notas de Brais Souto
Prueba          Nota
--------------------
Examen 1           5
Examen 2           4
Examen 3           6
Prácticas       8.25
Media exám.     5.00
Nota final      5.98
Truncada           5
Redondeada         6
```

| Línea | Qué se comprueba |
|---|---|
| `Prácticas       8.25` | `Double.parseDouble("8.25")`, escrito con dos decimales |
| `Media exám.     5.00` | `(double) 15 / 3` da `5.0`, y `%.2f` lo escribe `5.00` |
| `Nota final      5.98` | `5.0 × 0,7 + 8,25 × 0,3` da `5.975`, que `%.2f` redondea a `5.98` |
| `Truncada           5` y `Redondeada         6` | El *casting* corta los decimales (`5`), y `Math.round` redondea (`6`) |

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| `incompatible types: possible lossy conversion from double to int` | Se guarda un `double` en un `int` sin *casting*. Si se quieren perder los decimales, `(int)` delante; si no, la variable tiene que ser `double` |
| `incompatible types: possible lossy conversion from long to int` | Falta el `(int)` delante de `Math.round(…)`, que devuelve un `long` |
| La media sale `7.0` o `7.00` en lugar de `7.67` | El casting va después de dividir: `(double) (suma / 3)` o sin casting. Tiene que ser `(double) suma / 3` |
| `IllegalFormatConversionException: d != java.lang.Double` | Un `%d` recibe un `double`. Para decimales, `%f` o `%.2f`; `%d` solo es para enteros |
| `MissingFormatArgumentException` | Hay más huecos `%` que datos detrás del formato. Tiene que haber un dato por hueco |
| Todo sale en una sola línea | Falta `%n` al final del formato: `printf` no salta de línea solo |
| Las notas salen con coma: `7,50` | El programa está bien: el sistema está en español, y `%f` usa su separador decimal, la coma |
| `NumberFormatException: For input string: "siete"` | `Integer.parseInt` solo convierte textos que son números. Se vuelve a ejecutar y se escribe la nota en cifras: `7` |
| `NumberFormatException: For input string: "7,5"` | `Double.parseDouble` solo admite el punto. Se escribe `7.5` |
| Las tildes salen mal en la terminal de Windows («Pr�cticas») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin formatos.Notas`. En la terminal de Ubuntu salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `tabla-notas` compila con la conversión implícita de `int` a `double`, y al revés `javac` da el error del paso 1 (paso 1) |  |
| La media y la nota final salen con el *casting* de `int` a `double` y de `double` a `int` (paso 2) |  |
| Los resultados salen con `printf` y dos decimales (paso 3) |  |
| La tabla sale con las columnas alineadas (paso 4) |  |
| Con los datos escritos en el teclado, y también con la tubería, la salida es la del paso 5 (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Añade al final de la tabla una fila, `Sobre 100`, con la nota final en una escala de 0 a 100, redondeada al entero: un 7.62 sobre 10 es un 76 sobre 100.

**Pista.** Primero se multiplica la nota final por 10 y después se redondea con `Math.round`, que devuelve un `long`: hace falta el *casting* a `int`, como en `notaRedondeada`. La fila es un entero, así que se escribe con el mismo formato que `Truncada` y `Redondeada`.

**Debe salir**, con los datos de Ana:

```
Nombre: Ana
Examen 1: 7
Examen 2: 8
Examen 3: 8
Prácticas: 7.5
Notas de Ana
Prueba          Nota
--------------------
Examen 1           7
Examen 2           8
Examen 3           8
Prácticas       7.50
Media exám.     7.67
Nota final      7.62
Truncada           7
Redondeada         8
Sobre 100         76
```

Y con `printf 'Brais Souto\n5\n4\n6\n8.25\n' | java -cp bin formatos.Notas`, la última fila es `Sobre 100         60`.

<details>
<summary>Solución</summary>

En el bloque de los cálculos, debajo de `notaRedondeada`:

```java
        int notaSobre100 = (int) Math.round(notaFinal * 10);
```

Y al final de la tabla, debajo de la fila `Redondeada`:

```java
        System.out.printf("%-12s%8d%n", "Sobre 100", notaSobre100);
```

- La nota final de Ana es 7.6166…: por 10 da 76.166…, que se redondea a `76`. La de Brais es 5.975: por 10 da 59.75, que se redondea a `60`.
- Si se redondeara antes de multiplicar, `Math.round(notaFinal) * 10`, saldría `80` y `60`: se pierden los decimales antes de usarlos.
- `notaSobre100` es un `int`, así que va con `%8d`. Con `%8.2f` el programa se pararía con `IllegalFormatConversionException`.

</details>

## Más práctica

Tres ejercicios de conversiones y formatos. Cada programa va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/formatos/`; se compila y se ejecuta como en el paso 1, con el nombre de su clase (`java -cp bin formatos.Circulo`). Los decimales se escriben con punto, como en `Double.parseDouble`. Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. Circunferencia, círculo y esfera

Escribe el programa **`circulo-y-esfera`** (clase `Circulo`): lee la longitud de un radio y escribe, con dos decimales, la longitud de la circunferencia (2·π·r), el área del círculo (π·r²) y el volumen de la esfera (4/3·π·r³) de ese radio. π es `Math.PI`, y la potencia, `Math.pow` ([apuntes, apartado 7](../apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string)).

**Debe salir**, con `2`:

```
Radio: 2
Longitud de la circunferencia: 12.57
Área del círculo: 12.57
Volumen de la esfera: 33.51
```

<details>
<summary>Solución</summary>

`src/formatos/Circulo.java`:

```java
package formatos;

import java.util.Scanner;

// circulo-y-esfera: con el radio, la longitud de la circunferencia, el área del círculo y el volumen de la esfera
public class Circulo {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Radio: ");
        double radio = Double.parseDouble(teclado.nextLine());

        double longitud = 2 * Math.PI * radio;
        double area = Math.PI * radio * radio;
        double volumen = 4.0 / 3 * Math.PI * Math.pow(radio, 3);

        System.out.printf("Longitud de la circunferencia: %.2f%n", longitud);
        System.out.printf("Área del círculo: %.2f%n", area);
        System.out.printf("Volumen de la esfera: %.2f%n", volumen);
    }
}
```

- Con radio 2, la longitud (4·π) y el área (π·4) coinciden: 12.57.
- El volumen usa `4.0 / 3`, no `4 / 3`: entre dos enteros, `4 / 3` da `1`, y el volumen saldría `25.13`.
- `%.2f` redondea al escribir; las variables guardan todos los decimales.

</details>

### 2. El porcentaje de descuento

Escribe el programa **`porcentaje-descuento`** (clase `Descuento`): lee el precio de un artículo y el precio al que se ha vendido, y escribe el descuento que se ha hecho, en tanto por ciento y con dos decimales.

**Debe salir**, con `80` y `60`:

```
Precio del artículo: 80
Precio de venta: 60
Descuento: 25.00 %
```

<details>
<summary>Solución</summary>

`src/formatos/Descuento.java`:

```java
package formatos;

import java.util.Scanner;

// porcentaje-descuento: con el precio del artículo y el precio de venta, el descuento en tanto por ciento
public class Descuento {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Precio del artículo: ");
        double precio = Double.parseDouble(teclado.nextLine());
        System.out.print("Precio de venta: ");
        double venta = Double.parseDouble(teclado.nextLine());

        double descuento = (precio - venta) / precio * 100;
        System.out.printf("Descuento: %.2f %%%n", descuento);
    }
}
```

- Lo que se ha descontado (80 − 60 = 20) se divide entre el precio original (20 / 80 = 0.25) y se multiplica por 100: 25 %.
- Los precios son `double`, así que la división es decimal. Con `int`, `20 / 80` daría `0`, y el descuento, `0.00 %`.
- `%%` escribe el signo `%`, y `%n`, el salto de línea.

</details>

### 3. Las mismas cuentas, con `int` y con `double`

Con `int x = 1;`, `int y = 4;`, `int z = 10;` y las constantes `final double PI = 3.14;` y `final double E = 2.71;`, calcula a mano estas expresiones de dos formas: como en matemáticas y como las calcula Java.

1. `(Math.pow(3 + 2, 2) - 15) / 2 * 5`
2. `2 * x + 0.5 + y - 1 / 5 * z`
3. `PI * x * x > y || 2 * PI * x <= z`
4. `Math.pow(E, x - 1) / (x * z) / (x / z)`

Después, escribe el programa **`expresiones-con-tipos`** (clase `Expresiones`), que escribe el valor de cada una. Donde Java no dé lo mismo que las matemáticas, añade una línea con la expresión corregida.

<details>
<summary>Solución</summary>

`src/formatos/Expresiones.java`:

```java
package formatos;

// expresiones-con-tipos: las mismas expresiones con int y con double
public class Expresiones {

    public static void main(String[] args) {
        int x = 1;
        int y = 4;
        int z = 10;
        final double PI = 3.14;
        final double E = 2.71;

        System.out.println("1. " + (Math.pow(3 + 2, 2) - 15) / 2 * 5);
        System.out.println("2. " + (2 * x + 0.5 + y - 1 / 5 * z));
        System.out.println("2 bis. " + (2 * x + 0.5 + y - 1.0 / 5 * z));
        System.out.println("3. " + (PI * x * x > y || 2 * PI * x <= z));
        System.out.println("4. " + Math.pow(E, x - 1) / (x * z) / (x / z));
        System.out.println("4 bis. " + Math.pow(E, x - 1) / (x * z) / ((double) x / z));
    }
}
```

Sale:

```
1. 25.0
2. 6.5
2 bis. 4.5
3. true
4. Infinity
4 bis. 1.0
```

| Nº | Cómo se calcula |
|---|---|
| 1 | `Math.pow` devuelve un `double`: (25.0 − 15) / 2 · 5 = 25.0. Como 10.0 es decimal, la división también lo es |
| 2 | En matemáticas, 1/5 · 10 = 2, y da 4.5. En Java, `1 / 5` es entre enteros y da `0`, y sale `6.5`. Con `1.0 / 5` la división es decimal y da `4.5` |
| 3 | 3.14 > 4 es `false`, pero 6.28 <= 10 es `true`: con `\|\|`, `true` |
| 4 | `x / z` es `1 / 10` entre enteros: `0`. Dividir un `double` entre 0 no para el programa: da `Infinity`. Con el *casting* `(double) x / z` da `0.1`, y el resultado, `1.0` |

- En la 4, el *casting* convierte `x` antes de dividir. `(double) (x / z)` no serviría: dividiría primero, con enteros, y convertiría el `0` en `0.0` ([apuntes, apartado 5](../apuntes.md#5-conversiones-de-tipo)).

</details>

## Para ampliar

Un reto para practicar más.

1. Añade a la tabla una tercera columna, **Peso**, con lo que cuenta cada parte: `70 %` en la media de los exámenes y `30 %` en las prácticas. El peso sale de multiplicar la constante por 100 (`PESO_EXAMENES * 100`), y para escribir el signo `%` con `printf` se pone `%%`. La cabecera y la línea de guiones tienen que crecer con ella.
2. Escribe la nota final redondeada a **un decimal** de dos formas: con `%.1f`, y con `Math.round(notaFinal * 10) / 10.0` y `println`. ¿Dan lo mismo? ¿Por qué hace falta el `10.0` y no vale `10`?

**Dónde consultar.**

- **Conversiones implícitas y explícitas, y de texto a número:** [apuntes, apartado 5](../apuntes.md#5-conversiones-de-tipo).
- **`printf` y `String.format`, con anchos y alineación:** [apuntes, apartado 6](../apuntes.md#6-entrada-y-salida-por-consola) y [«Salida con formato: anchos y alineación»](../apuntes.md#salida-con-formato-anchos-y-alineación).
- **Leer del teclado con `Scanner`:** [«Leer números con `Scanner`»](../apuntes.md#leer-números-con-scanner).
- **`Math.round` y `length()`:** [apuntes, apartado 7](../apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string).
- **En el libro:** Paraninfo, *Programación*, cap. 1: salida por consola (1.12.2, p. 19), entrada de datos (1.12.3, p. 21) y conversión de tipos (1.14, p. 35).
