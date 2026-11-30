# PROG · Programa guiado · Repetir: bucles y saltos

**Para descargar:** el [proyecto terminado](02-bucles-y-saltos.zip), con la carpeta `repeticiones`, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`repeticiones`**, un programa en Java con un menú que se repite hasta elegir salir. Tiene dos opciones: escribir la tabla de multiplicar de un número y calcular la media de unas notas.

El objetivo no es solo que el programa funcione, sino aprender las **estructuras de repetición**: `for`, `do-while` y `while`, con un **contador** y un **acumulador**, y las sentencias de salto **`break`** y **`continue`**. Todo va en el `main`.

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**, como en la UD1.

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué hace el programa y qué bucle usa cada parte.
- **Parte 2. Implementación paso a paso:** se crea el proyecto y se añade cada bucle. Después de cada paso se compila, se ejecuta y se comprueba la salida.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Qué bucle usa cada parte](#2-qué-bucle-usa-cada-parte)
  - [3. Cómo se organiza el código](#3-cómo-se-organiza-el-código)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 1 · Crear el proyecto y la tabla con `for`](#paso-1--crear-el-proyecto-y-la-tabla-con-for)
  - [Paso 2 · Preguntar hasta que valga: `do-while`](#paso-2--preguntar-hasta-que-valga-do-while)
  - [Paso 3 · Contar y sumar: `while`](#paso-3--contar-y-sumar-while)
  - [Paso 4 · Saltos: `break` y `continue`](#paso-4--saltos-break-y-continue)
  - [Paso 5 · El menú: `do-while` y `switch`](#paso-5--el-menú-do-while-y-switch)
- [Si algo falla](#si-algo-falla)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

El programa muestra un menú y, después de cada opción, lo vuelve a mostrar, hasta que se elige `0`:

| Opción | Qué hace | Ejemplo |
|---|---|---|
| `1` | Pide un número del 1 al 10, hasta que esté en ese intervalo, y escribe su tabla de multiplicar | `5` → `5 x 1 = 5` … `5 x 10 = 50` |
| `2` | Pide notas hasta escribir `-1`. Las que no están entre 0 y 10 no se cuentan. Al final, cuántas notas hay y su media | `7`, `6.5`, `15`, `8`, `-1` → `Notas: 3. Media: 7.17` |
| `0` | Se despide y termina | `Hasta pronto.` |
| Otro número | Avisa, y el menú vuelve a salir | `Opción no válida.` |

En esta guía, lo que escribe la persona va detrás de los dos puntos (`:`) de cada pregunta, y después se pulsa **Intro**. Lo demás lo escribe el programa.

## 2. Qué bucle usa cada parte

| Parte | Bucle | Por qué ese |
|---|---|---|
| La tabla de multiplicar | `for` | Se sabe cuántas vueltas da: 10 |
| Pedir el número de la tabla | `do-while` | La pregunta tiene que salir **al menos una vez**, y se repite mientras el número no valga |
| Pedir las notas | `while` | No se sabe cuántas notas habrá: se repite hasta leer `-1` |
| El menú | `do-while` | El menú sale al menos una vez, y se repite mientras no se elija `0` |

Para la media hacen falta dos variables que se van actualizando en cada vuelta: un **contador**, cuántas notas se han contado, y un **acumulador**, la suma de esas notas. El `-1` es el **centinela**: un valor que no puede ser una nota y que avisa de que no hay más.

## 3. Cómo se organiza el código

Una sola clase, `Repeticiones`, en el paquete `bucles`, con todo el código en el `main`:

```
repeticiones/
└── src/
    └── bucles/
        └── Repeticiones.java   el main: el menú y sus dos opciones
```

Primero se escriben la tabla y la media una detrás de otra (pasos 1 a 4), y al final se meten en el menú (paso 5).

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto y la tabla con `for`

**Qué se consigue.** El proyecto `repeticiones`, con la tabla de multiplicar de un número escrita con un `for`.

**Lo que hay que saber.**

- El `for` tiene tres partes, separadas por `;` ([apartado 2](../apuntes.md#2-repetir-while-do-while-y-for)): `int i = 1` se hace una vez, al empezar; `i <= 10` se comprueba **antes** de cada vuelta; e `i++` se hace al final de cada vuelta.
- Así, `i` vale 1, 2, 3… hasta 10. Cuando vale 11, la condición es falsa y el bucle termina: 10 vueltas.
- `(numero * i)` va entre paréntesis para que se multiplique antes de unirse al texto ([UD1, apartado 4](../../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones)).

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/repeticiones/src/bucles
cd ~/dam/prog/repeticiones
code .
```

Crea `src/bucles/Repeticiones.java`:

```java
package bucles;

import java.util.Scanner;

// Repite con bucles: una tabla de multiplicar y la media de unas notas
public class Repeticiones {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // La tabla de multiplicar: 10 vueltas, con i de 1 a 10
        System.out.print("Tabla del: ");
        int numero = Integer.parseInt(teclado.nextLine());
        for (int i = 1; i <= 10; i++) {
            System.out.println(numero + " x " + i + " = " + (numero * i));
        }
    }
}
```

Desde la carpeta `repeticiones/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/bucles/*.java
java -cp bin bucles.Repeticiones
```

**Comprueba que…** al ejecutar y escribir `7`, sale:

```
Tabla del: 7
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70
```

---

## Paso 2 · Preguntar hasta que valga: `do-while`

**Qué se consigue.** La pregunta del número se repite, con un `do-while`, hasta que está entre 1 y 10.

**Lo que hay que saber.**

- El bloque del `do` se ejecuta primero, y la condición se comprueba **después** ([apartado 2](../apuntes.md#2-repetir-while-do-while-y-for)). Si es verdadera, vuelve a preguntar; si es falsa, sigue con lo de abajo.
- La condición es la de **repetir**: el número está fuera del intervalo, `numero < 1 || numero > 10`.
- `numero` se declara **antes** del `do`, no dentro: la condición del `while` y el `for` lo usan fuera de las llaves del `do` ([UD1, apartado 3](../../UD1-fundamentos-de-java/apuntes.md#3-tipos-variables-y-constantes)). El `while` del final lleva `;`.

**Qué hay que hacer.**

La tabla solo se hace de los números del 1 al 10. La pregunta tiene que salir una vez y repetirse mientras el número no valga: es un `do-while`.

Cambia todo lo que hay en el `main` debajo de la línea del `Scanner` por:

```java
        // El número de la tabla: se pregunta hasta que esté entre 1 y 10
        int numero;
        do {
            System.out.print("Tabla del (1-10): ");
            numero = Integer.parseInt(teclado.nextLine());
        } while (numero < 1 || numero > 10);

        // La tabla de multiplicar: 10 vueltas, con i de 1 a 10
        for (int i = 1; i <= 10; i++) {
            System.out.println(numero + " x " + i + " = " + (numero * i));
        }
```

**Comprueba que…** al escribir `0`, `12` y `3`, sale:

```
Tabla del (1-10): 0
Tabla del (1-10): 12
Tabla del (1-10): 3
3 x 1 = 3
3 x 2 = 6
3 x 3 = 9
3 x 4 = 12
3 x 5 = 15
3 x 6 = 18
3 x 7 = 21
3 x 8 = 24
3 x 9 = 27
3 x 10 = 30
```

---

## Paso 3 · Contar y sumar: `while`

**Qué se consigue.** La media de unas notas leídas hasta escribir `-1`, con un `while`, un contador y un acumulador.

**Lo que hay que saber.**

- `contador` es el **contador** y `suma`, el **acumulador** ([Contadores, acumuladores y centinela](../apuntes.md#contadores-acumuladores-y-centinela)). Los dos empiezan en 0 y se declaran **antes** del bucle: dentro, volverían a 0 en cada vuelta. En cada vuelta, `contador++` suma 1 y `suma += nota` suma la nota.
- El `while` comprueba la condición **antes** de cada vuelta: si la primera nota ya es `-1`, no da ninguna.
- Por eso la primera nota se lee **antes** del bucle, y las siguientes, al **final** de cada vuelta: la condición siempre mira la última nota leída. El `-1` no se suma, porque el bucle termina antes.
- La media es el acumulador entre el contador. Con 0 notas no se divide: `0.0 / 0` daría `NaN` («no es un número»).
- `Math.round(media * 100) / 100.0` la deja con dos decimales ([UD1, apartado 7](../../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string)).

**Qué hay que hacer.**

Debajo del `for` de la tabla, añade la lectura de las notas:

```java
        // La media de las notas: se piden hasta escribir -1
        int contador = 0;   // cuántas notas se han contado
        double suma = 0;    // la suma de esas notas
        System.out.print("Nota (-1 para terminar): ");
        double nota = Double.parseDouble(teclado.nextLine());
        while (nota != -1) {
            contador++;
            suma += nota;
            System.out.print("Nota (-1 para terminar): ");
            nota = Double.parseDouble(teclado.nextLine());
        }
```

Y, debajo, la media:

```java
        // Sin notas no hay media: se dividiría entre 0
        if (contador == 0) {
            System.out.println("No hay notas.");
        } else {
            double media = suma / contador;
            System.out.println("Notas: " + contador + ". Media: " + Math.round(media * 100) / 100.0);
        }
```

**Comprueba que…** con `4` para la tabla y las notas `7`, `6.5`, `8` y `-1`, sale:

```
Tabla del (1-10): 4
4 x 1 = 4
4 x 2 = 8
4 x 3 = 12
4 x 4 = 16
4 x 5 = 20
4 x 6 = 24
4 x 7 = 28
4 x 8 = 32
4 x 9 = 36
4 x 10 = 40
Nota (-1 para terminar): 7
Nota (-1 para terminar): 6.5
Nota (-1 para terminar): 8
Nota (-1 para terminar): -1
Notas: 3. Media: 7.17
```

y que, si la primera nota es `-1`, debajo de la tabla sale:

```
Nota (-1 para terminar): -1
No hay notas.
```

---

## Paso 4 · Saltos: `break` y `continue`

**Qué se consigue.** Las notas que no están entre 0 y 10 no se cuentan, con `break` y `continue`.

**Lo que hay que saber.**

- `while (true)` no termina nunca por su condición: termina con el **`break`**, que sale del bucle en ese momento ([apartado 3](../apuntes.md#3-saltar-break-continue-y-return)).
- **`continue`** salta a la vuelta siguiente sin ejecutar lo que queda de esta: la nota fuera de 0-10 no llega a `contador++` ni a `suma += nota`.
- Ahora `nota` se declara dentro del bucle, porque solo se usa ahí.

**Qué hay que hacer.**

Ahora mismo, una nota de `12` se cuenta y sube la media. Las notas que no están entre 0 y 10 no deberían contarse.

En el bucle del paso 3, la lectura está dos veces: antes del bucle y al final. Si se saltara el final de una vuelta, no se leería la nota siguiente y el bucle no terminaría nunca. Con `break` y `continue`, la lectura va en un solo sitio, al principio de cada vuelta.

Cambia las líneas del paso 3 desde `System.out.print("Nota (-1 para terminar): ");` hasta la llave que cierra el `while` por:

```java
        while (true) {
            System.out.print("Nota (-1 para terminar): ");
            double nota = Double.parseDouble(teclado.nextLine());
            if (nota == -1) {
                break;      // el centinela: termina el bucle
            }
            if (nota < 0 || nota > 10) {
                System.out.println("  Fuera de 0-10: no se cuenta.");
                continue;   // salta a la siguiente vuelta: no se suma
            }
            contador++;
            suma += nota;
        }
```

Las dos líneas de `contador` y `suma`, antes del bucle, se quedan como estaban.

**Comprueba que…** con `4` para la tabla y las notas `7`, `12`, `6.5`, `-3`, `8` y `-1`, debajo de la tabla sale:

```
Nota (-1 para terminar): 7
Nota (-1 para terminar): 12
  Fuera de 0-10: no se cuenta.
Nota (-1 para terminar): 6.5
Nota (-1 para terminar): -3
  Fuera de 0-10: no se cuenta.
Nota (-1 para terminar): 8
Nota (-1 para terminar): -1
Notas: 3. Media: 7.17
```

El `12` y el `-3` no se cuentan: la media es la de 7, 6.5 y 8, como en el paso 3.

---

## Paso 5 · El menú: `do-while` y `switch`

**Qué se consigue.** La tabla y la media pasan a ser las opciones de un menú que se repite hasta elegir 0.

**Lo que hay que saber.**

- El menú es un **`do-while`**: sale al menos una vez, y se repite **mientras** la opción no sea `0` ([apartado 2](../apuntes.md#2-repetir-while-do-while-y-for)). `opcion` se declara antes del `do`, porque la condición `opcion != 0` está fuera de sus llaves.
- El **`switch`** con flechas elige qué hacer con la opción ([apartado 1](../apuntes.md#1-decidir-if-y-switch)). El código de la tabla y el de la media son los de los pasos 2 a 4, dentro de las llaves de su caso, con cuatro espacios más de sangría.
- Las variables de cada caso (`numero`, `contador`, `suma`) solo existen dentro de sus llaves: al volver al menú, la media empieza de cero.
- El `break` de las notas termina el `while (true)`, que es el bucle **más cercano**, no el menú ([apartado 3](../apuntes.md#3-saltar-break-continue-y-return)). Y el `continue`, igual: pasa a la nota siguiente.
- `System.out.println();` escribe una línea en blanco antes de cada menú, para separarlo de lo anterior.

**Qué hay que hacer.**

Por último, la tabla y la media pasan a ser las opciones de un menú que se repite. En el `main`, debajo de la línea del `Scanner`, el código queda dentro de este menú. Donde pone `…` va, tal cual, el código que ya está escrito: en el `case 1`, la pregunta del número y la tabla (pasos 1 y 2); en el `case 2`, las notas y la media (pasos 3 y 4):

```java
    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        int opcion;
        do {
            System.out.println();
            System.out.println("=== Menú ===");
            System.out.println("1. Tabla de multiplicar");
            System.out.println("2. Media de notas");
            System.out.println("0. Salir");
            System.out.print("Opción: ");
            opcion = Integer.parseInt(teclado.nextLine());

            switch (opcion) {
                case 1 -> {
                    // El número de la tabla: se pregunta hasta que esté entre 1 y 10
                    …
                    // La tabla de multiplicar: 10 vueltas, con i de 1 a 10
                    …
                }
                case 2 -> {
                    // La media de las notas: se piden hasta escribir -1
                    …
                    // Sin notas no hay media: se dividiría entre 0
                    …
                }
                case 0 -> System.out.println("Hasta pronto.");
                default -> System.out.println("Opción no válida.");
            }
        } while (opcion != 0);
    }
```

El archivo completo, con todo en su sitio, es el `Repeticiones.java` del [proyecto terminado](02-bucles-y-saltos.zip).

**Comprueba que…** con `1` y `5`; después `2` y las notas `7`, `6.5`, `15`, `8` y `-1`; después `9`; y por último `0`, sale (con una línea en blanco antes de cada menú):

```
=== Menú ===
1. Tabla de multiplicar
2. Media de notas
0. Salir
Opción: 1
Tabla del (1-10): 5
5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50

=== Menú ===
1. Tabla de multiplicar
2. Media de notas
0. Salir
Opción: 2
Nota (-1 para terminar): 7
Nota (-1 para terminar): 6.5
Nota (-1 para terminar): 15
  Fuera de 0-10: no se cuenta.
Nota (-1 para terminar): 8
Nota (-1 para terminar): -1
Notas: 3. Media: 7.17

=== Menú ===
1. Tabla de multiplicar
2. Media de notas
0. Salir
Opción: 9
Opción no válida.

=== Menú ===
1. Tabla de multiplicar
2. Media de notas
0. Salir
Opción: 0
Hasta pronto.
```

| Entrada | Qué se comprueba |
|---|---|
| `1`, `5` | La opción 1: el `do-while` del número y el `for` de la tabla |
| `2`, `7`, `6.5`, `15`, `8`, `-1` | La opción 2: el contador, el acumulador, el `continue` con el `15` y el `break` con el `-1` |
| `9` | Una opción que no existe: el `default`, y el menú vuelve a salir |
| `0` | Salir: termina el `do-while` del menú |

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| El programa no termina y repite lo mismo sin parar | Un bucle infinito: la condición nunca cambia o falta el `break`. Se para con **Ctrl + C**. En el `while` del paso 3, que la nota se lea también al final de cada vuelta |
| `cannot find symbol` con `contador` o `suma` | Que estén declaradas **antes** del bucle. Si se declaran dentro, no existen después |
| `cannot find symbol` con `numero` u `opcion` en el `while` del `do-while` | Que se declaren antes del `do`, no dentro de sus llaves |
| La tabla tiene 9 u 11 filas | Que el `for` empiece en `1` y la condición sea `i <= 10` |
| El `-1` se cuenta como nota | Que el `if (nota == -1)` con el `break` vaya antes de `contador++` |
| Después de la media no vuelve el menú, sino que termina | Que el `break` esté dentro del `while (true)` de las notas, y que la condición del menú sea `opcion != 0` |
| `NumberFormatException` al escribir letras | El programa espera números. Cómo evitar que se rompa se ve en el programa [03](03-excepciones-y-pruebas.md) |
| `Could not find or load main class` | Que se ejecute desde la carpeta `repeticiones/` y con el nombre completo: `bucles.Repeticiones` |
| Las tildes salen mal en la terminal de Windows («Men�») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin bucles.Repeticiones`. En la terminal de Linux salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| Con `7`, sale su tabla de multiplicar (paso 1) |  |
| Con `0` y `12`, vuelve a preguntar; con `3`, sigue (paso 2) |  |
| Con las notas `7`, `6.5`, `8` y `-1`, sale su media (paso 3) |  |
| Las notas fuera de 0 a 10 no se cuentan (paso 4) |  |
| El menú se repite hasta elegir `0` y avisa con una opción que no existe (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** En la opción 2, cuenta también cuántas de las notas que se cuentan son aprobadas (5 o más), y escríbelo debajo de la media: `Aprobadas: 2`.

**Pista.** Es otro contador, declarado junto a `contador` y `suma`, que solo sube si la nota es 5 o más. Tiene que ir después del `continue`, para que no cuente las notas fuera de 0-10.

**Debe salir**, con `2` y las notas `7`, `4.5`, `15`, `5` y `-1` (después del menú):

```
Opción: 2
Nota (-1 para terminar): 7
Nota (-1 para terminar): 4.5
Nota (-1 para terminar): 15
  Fuera de 0-10: no se cuenta.
Nota (-1 para terminar): 5
Nota (-1 para terminar): -1
Notas: 3. Media: 5.5
Aprobadas: 2
```

Y con `2` y `-1`, sin notas, sigue saliendo solo `No hay notas.`

<details>
<summary>Solución</summary>

En el `case 2`, debajo de `double suma = 0;`:

```java
                    int aprobadas = 0;  // cuántas son 5 o más
```

En el `while (true)`, debajo de `suma += nota;`:

```java
                        if (nota >= 5) {
                            aprobadas++;
                        }
```

Y en el `else` de la media, debajo de la línea que la escribe:

```java
                        System.out.println("Aprobadas: " + aprobadas);
```

- `aprobadas` es un contador, como `contador`, pero con una condición: solo sube con las notas de 5 o más. El `5` justo cuenta, por eso es `>=`.
- Va después del `continue`: el `15` salta a la vuelta siguiente antes de llegar al `if`, y no se cuenta. Y el `-1` termina el bucle con el `break` antes.
- Se escribe dentro del `else`: sin notas, no hay media ni aprobadas.
- Se declara dentro del `case 2`, como `contador`: cada vez que se elige la opción, empieza otra vez en 0.

</details>

## Más práctica

Cinco programas para practicar los bucles. Cada uno va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/bucles/`; se compila y se ejecuta como en el paso 1, con el nombre de su clase (`java -cp bin bucles.Multiplos`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. Contar los múltiplos de 3

Escribe el programa **`multiplos-de-3`** (clase `Multiplos`): lee un número y cuenta cuántos múltiplos de 3 hay desde el 1 hasta ese número.

**Debe salir**, con `13`:

```
Número: 13
Múltiplos de 3 entre 1 y 13: 4
```

Son el 3, el 6, el 9 y el 12. Con `2` sale `0`.

<details>
<summary>Solución</summary>

`src/bucles/Multiplos.java`:

```java
package bucles;

import java.util.Scanner;

// multiplos-de-3: cuenta los múltiplos de 3 entre 1 y un número
public class Multiplos {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Número: ");
        int n = Integer.parseInt(teclado.nextLine());

        int contador = 0;
        for (int i = 1; i <= n; i++) {
            if (i % 3 == 0) {
                contador++;
            }
        }
        System.out.println("Múltiplos de 3 entre 1 y " + n + ": " + contador);
    }
}
```

- Se sabe cuántas vueltas da (de 1 a `n`), así que es un `for`.
- `contador` es un contador ([apuntes, «Contadores, acumuladores y centinela»](../apuntes.md#contadores-acumuladores-y-centinela)): empieza en 0, antes del bucle, y solo sube cuando `i % 3 == 0`.
- Con `2`, el `for` da dos vueltas, ninguna cumple la condición, y `contador` sigue en 0.

</details>

### 2. Positivos y negativos hasta un 0

Escribe el programa **`positivos-y-negativos`** (clase `Signos`): lee números distintos de 0 hasta que se escriba un `0`. Al terminar, escribe si ha leído algún negativo, cuántos positivos y cuántos negativos. El `0` no cuenta.

**Debe salir**, con `4`, `-2`, `7` y `0`:

```
Número (0 para terminar): 4
Número (0 para terminar): -2
Número (0 para terminar): 7
Número (0 para terminar): 0
Hay algún negativo
Positivos: 2
Negativos: 1
```

Con `3`, `5` y `0` sale `No hay ningún negativo`, y con un `0` directamente, también, con `0` positivos y `0` negativos.

<details>
<summary>Solución</summary>

`src/bucles/Signos.java`:

```java
package bucles;

import java.util.Scanner;

// positivos-y-negativos: lee números hasta un 0 y cuenta los positivos y los negativos
public class Signos {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        int positivos = 0;
        int negativos = 0;

        System.out.print("Número (0 para terminar): ");
        int n = Integer.parseInt(teclado.nextLine());
        while (n != 0) {
            if (n > 0) {
                positivos++;
            } else {
                negativos++;
            }
            System.out.print("Número (0 para terminar): ");
            n = Integer.parseInt(teclado.nextLine());
        }

        if (negativos > 0) {
            System.out.println("Hay algún negativo");
        } else {
            System.out.println("No hay ningún negativo");
        }
        System.out.println("Positivos: " + positivos);
        System.out.println("Negativos: " + negativos);
    }
}
```

- El `0` es el **centinela**: el valor que marca el final y que no se cuenta. Se lee un número antes del `while` y otro al final de cada vuelta, así que el `0` nunca entra en el bucle.
- No se sabe cuántos números habrá, así que es un `while`, no un `for`.
- Para saber si hubo algún negativo no hace falta otra variable: basta con `negativos > 0`.

</details>

### 3. Cada número, tantas veces como vale

Escribe el programa **`numeros-repetidos`** (clase `Repetidos`): pide un número entero N entre 0 y 20, y lo vuelve a pedir mientras no esté en ese rango. Después escribe los números del 1 al N, uno en cada línea, repitiendo cada número tantas veces como su valor.

**Debe salir**, con `25` y después `5`:

```
Número (0-20): 25
Número (0-20): 5
1
22
333
4444
55555
```

<details>
<summary>Solución</summary>

`src/bucles/Repetidos.java`:

```java
package bucles;

import java.util.Scanner;

// numeros-repetidos: de 1 a N, cada número repetido tantas veces como su valor
public class Repetidos {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        int n;
        do {
            System.out.print("Número (0-20): ");
            n = Integer.parseInt(teclado.nextLine());
        } while (n < 0 || n > 20);

        for (int i = 1; i <= n; i++) {          // una línea por número
            for (int j = 1; j <= i; j++) {      // i veces el número i
                System.out.print(i);
            }
            System.out.println();
        }
    }
}
```

- El `do-while` pregunta al menos una vez y repite mientras el número esté **fuera** del rango: la condición es la contraria de «entre 0 y 20».
- Son dos bucles, uno dentro de otro. El de fuera da una vuelta por línea; el de dentro escribe `i` tantas veces como vale `i`, con `print`, sin saltar de línea.
- El `println()` vacío, después del bucle de dentro, termina la línea.
- Con `0`, el `for` de fuera no da ninguna vuelta y no se escribe nada.

</details>

### 4. El factorial

El **factorial** de un número N, N!, es el producto de todos los enteros de 1 a N: 5! = 5 · 4 · 3 · 2 · 1 = 120. Por definición, 0! = 1 y 1! = 1.

Escribe el programa **`factorial`** (clase `Factorial`): pide un número de 0 o más, y lo vuelve a pedir si es negativo, y escribe su factorial con un bucle.

**Debe salir**, con `-1` y después `5`:

```
Número (0 o más): -1
Número (0 o más): 5
5! = 120
```

Con `0` sale `0! = 1`, y con `20`, `20! = 2432902008176640000`.

<details>
<summary>Solución</summary>

`src/bucles/Factorial.java`:

```java
package bucles;

import java.util.Scanner;

// factorial: el factorial de un número, con un bucle
public class Factorial {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        int n;
        do {
            System.out.print("Número (0 o más): ");
            n = Integer.parseInt(teclado.nextLine());
        } while (n < 0);

        long factorial = 1;
        for (int i = 2; i <= n; i++) {
            factorial *= i;
        }
        System.out.println(n + "! = " + factorial);
    }
}
```

- `factorial` es un acumulador que multiplica: empieza en **1**, no en 0, porque con 0 todo daría 0.
- El bucle empieza en 2: multiplicar por 1 no cambia nada. Con 0 o 1, no da ninguna vuelta y queda el 1 del principio, que es lo correcto.
- Es `long` porque el factorial crece muy deprisa: 13! ya no cabe en un `int`.

</details>

### 5. Un menú que se repite

Escribe el programa **`menu-euros`** (clase `MenuEuros`): muestra este menú, hace la opción elegida y vuelve a mostrarlo, hasta que se elige `0`.

```
MENÚ
1. Pasar de euros a céntimos
2. Saber si un número es múltiplo de 3
0. Salir
```

| Opción | Qué hace |
|---|---|
| 1 | Pide los euros, enteros, y escribe `X euros son Y céntimos` |
| 2 | Pide un número entero y escribe `Es múltiplo de 3` o `No es múltiplo de 3` |
| 0 | Escribe `Saliendo del programa` y termina |
| Cualquier otra | Escribe `Opción no válida` y vuelve al menú |

**Debe salir**, con `1`, `3` y después `0`:

```
MENÚ
1. Pasar de euros a céntimos
2. Saber si un número es múltiplo de 3
0. Salir
Opción: 1
Euros: 3
3 euros son 300 céntimos
MENÚ
1. Pasar de euros a céntimos
2. Saber si un número es múltiplo de 3
0. Salir
Opción: 0
Saliendo del programa
```

<details>
<summary>Solución</summary>

`src/bucles/MenuEuros.java`:

```java
package bucles;

import java.util.Scanner;

// menu-euros: un menú que se repite hasta elegir 0
public class MenuEuros {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        int opcion;
        do {
            System.out.println("MENÚ");
            System.out.println("1. Pasar de euros a céntimos");
            System.out.println("2. Saber si un número es múltiplo de 3");
            System.out.println("0. Salir");
            System.out.print("Opción: ");
            opcion = Integer.parseInt(teclado.nextLine());

            switch (opcion) {
                case 1 -> {
                    System.out.print("Euros: ");
                    int euros = Integer.parseInt(teclado.nextLine());
                    System.out.println(euros + " euros son " + euros * 100 + " céntimos");
                }
                case 2 -> {
                    System.out.print("Número: ");
                    int n = Integer.parseInt(teclado.nextLine());
                    if (n % 3 == 0) {
                        System.out.println("Es múltiplo de 3");
                    } else {
                        System.out.println("No es múltiplo de 3");
                    }
                }
                case 0 -> System.out.println("Saliendo del programa");
                default -> System.out.println("Opción no válida");
            }
        } while (opcion != 0);
    }
}
```

- El menú se muestra al menos una vez, así que es un `do-while`, como el del paso 5.
- `opcion` se declara **antes** del `do`: si se declarara dentro, la condición del `while` no la vería, porque queda fuera de las llaves.
- Con `0`, el `switch` escribe la despedida y después la condición `opcion != 0` es `false`: el bucle termina.

</details>

## Para ampliar

Un reto para practicar más.

**¿Es primo?** Añade al menú la opción `3. ¿Es primo?`. Pide un número de 2 o más, con un `do-while`, como el de la tabla. Después, un `for` prueba a dividirlo entre 2, 3, 4… hasta el número anterior: en cuanto una división da resto 0 (`n % d == 0`), ya se sabe que no es primo, y un `break` termina el bucle sin probar los demás.

```
Opción: 3
Número (2 o más): 7
7 es primo
```

```
Opción: 3
Número (2 o más): 9
9 no es primo: se divide entre 3
```

```
Opción: 3
Número (2 o más): 1
Número (2 o más): 2
2 es primo
```

Pista: guarda el divisor en una variable que empiece en 0. Si al terminar el `for` sigue en 0, no se encontró ninguno: es primo.

**Dónde consultar.**

- **`while`, `do-while` y `for`:** los [apuntes de la UD2, apartado 2](../apuntes.md#2-repetir-while-do-while-y-for).
- **Contadores, acumuladores y centinela:** [Contadores, acumuladores y centinela](../apuntes.md#contadores-acumuladores-y-centinela), en el mismo apartado.
- **`break` y `continue`:** [apartado 3](../apuntes.md#3-saltar-break-continue-y-return).
- **El `switch` con flechas del menú:** [apartado 1](../apuntes.md#1-decidir-if-y-switch).
