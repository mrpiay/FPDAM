# PROG · Proyecto 2 · valora-java

**Para descargar:**

- La [plantilla con los pasos](valora-java-plantilla.zip): con ella se empieza en el paso 1, y trae el código de cada paso en su carpeta (ver [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)).
- El [proyecto terminado](valora-java-terminado.zip), para compararlo con el propio al final: sus tres archivos son los del final del paso 6.
- El terminado también se descomprime en una carpeta `valora-java`. Para no pisar la propia, va aparte: `unzip /mnt/c/Users/<tu-usuario>/Downloads/valora-java-terminado.zip -d ~/dam/prog/terminado`. `<tu-usuario>` es el nombre de tu usuario de Windows, el de tu carpeta en `C:\Users` (la que tiene la carpeta *Descargas*, `Downloads`), y se escribe sin `<` ni `>`: por ejemplo, `/mnt/c/Users/ana/Downloads/valora-java-terminado.zip`.

Ninguno de los dos zips trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En este proyecto se programa **`valora-java`**: un programa en Java, con un menú en la terminal, que recoge valoraciones anónimas de un módulo. Cada persona da una nota del 1 al 5 a tres aspectos: el **docente**, los **materiales** y las **clases**.

El programa guarda las valoraciones mientras está abierto y muestra un **resumen**: para cada aspecto, todas sus notas separadas por comas, su media y sus **estrellas** (`****-` son 4 de 5), y una **valoración global**, la media de los tres aspectos en la que cada uno cuenta según su **peso**. Los pesos se cambian desde el menú. Además, busca la **mejor valoración** y crea **10 valoraciones al azar** para probarlo con muchos datos sin escribirlos.

El proyecto junta lo estudiado hasta ahora: el paquete, `Scanner`, `printf`, `String.format` y las constantes de la **UD1** (unidad didáctica 1); el menú con `do-while` y `switch` y la entrada validada con `try-catch` de la **UD2**; el reparto en métodos de la **UD3**; y la matriz, el array, sus recorridos y `Random` de la **UD4**. No hay nada nuevo: cada pieza se ha visto en un programa guiado, y cada paso dice dónde repasarla. El programa se reparte en **tres clases** del paquete `dam`, como `Principal` y `Auxiliar` en el programa guiado [Paquetes, carpetas y compilación](../../UD1-fundamentos-de-java/programas/01-paquetes-y-compilacion.md).

Es la actividad guiada **A2**, y se califica por su nivel de implementación y de comprensión. Por eso el código no está a la vista: cada paso dice **qué se consigue**, **lo que hay que saber** y **qué hay que hacer**, y termina con **Comprueba que…**, con la salida exacta que tiene que dar el programa. Cada paso tiene un desplegable, **Solución del paso**, con la parte del código que cambia en ese paso, para comparar con el tuyo **después** de intentarlo. Los archivos completos de cada paso están en la plantilla (ver [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)).

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué hace el programa, cómo se guardan los datos y cómo se reparte el código, antes de empezar a programar.
- **Parte 2. Implementación paso a paso:** se crea el proyecto, se completa el programa en seis pasos, cada uno compilable y ejecutable y se prueba con una tabla de casos de prueba.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Dónde se guardan los datos](#2-dónde-se-guardan-los-datos)
  - [3. Cómo se organiza el código](#3-cómo-se-organiza-el-código)
  - [4. Qué se usa de cada unidad](#4-qué-se-usa-de-cada-unidad)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)
  - [Paso 1 · Crear el proyecto y el menú](#paso-1--crear-el-proyecto-y-el-menú)
  - [Paso 2 · Una valoración, con la entrada validada](#paso-2--una-valoración-con-la-entrada-validada)
  - [Paso 3 · El resumen: notas, medias y estrellas](#paso-3--el-resumen-notas-medias-y-estrellas)
  - [Paso 4 · Los pesos y la valoración global](#paso-4--los-pesos-y-la-valoración-global)
  - [Paso 5 · La mejor valoración](#paso-5--la-mejor-valoración)
  - [Paso 6 · Valoraciones al azar](#paso-6--valoraciones-al-azar)
  - [Paso 7 · Probar el programa](#paso-7--probar-el-programa)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Calificación](#calificación)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

Así se usa, en la terminal. Lo que se escribe va detrás de cada `:` y termina con **Intro**. El menú sale antes de cada `Opción:`; aquí se muestra entero solo la primera vez:

```
=== valora-java ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
4. Ver la mejor valoración
5. Crear 10 valoraciones al azar
0. Salir
Opción: 1

Docente (1-5): 4
Materiales (1-5): siete
  Escribe un número del 1 al 5.
Materiales (1-5): 3
Clases (1-5): 5
Valoración guardada (1 en total).

Opción: 1

Docente (1-5): 5
Materiales (1-5): 1
Clases (1-5): 5
Valoración guardada (2 en total).

Opción: 2

Valoraciones: 2

Categoría      Peso  Estrellas Media  Notas
===========================================
Docente       33.3%  *****       4.5  4, 5
Materiales    33.3%  **---       2.0  3, 1
Clases        33.3%  *****       5.0  5, 5
Global               ****-       3.8

Opción: 3

Pesos de ahora:
  Docente: 1
  Materiales: 1
  Clases: 1
Peso de Docente (1-10): 3
Peso de Materiales (1-10): 1
Peso de Clases (1-10): 1
Pesos guardados.

Opción: 4

Mejor valoración: nº 2 de 2
  Docente: 5
  Materiales: 1
  Clases: 5
  Global: 4.2 ****-

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

| Nº | Requisito |
|---|---|
| R1 | El programa muestra un **menú** con seis opciones: 1, nueva valoración; 2, ver el resumen; 3, cambiar los pesos; 4, ver la mejor valoración; 5, crear 10 valoraciones al azar; 0, salir. Después de cada opción, el menú vuelve a salir, hasta elegir 0. |
| R2 | Si se elige una opción que no existe, o se escribe algo que no es un número, dice «Opción no válida: elige una del menú.» y vuelve a mostrar el menú. |
| R3 | **Nueva valoración:** pide una nota del 1 al 5 para docente, materiales y clases. Si lo escrito no es un número del 1 al 5, avisa y vuelve a preguntar. Al terminar, dice cuántas valoraciones hay. |
| R4 | **Ver el resumen:** el número de valoraciones y una tabla con las columnas alineadas y una línea de `=` debajo de la cabecera, tan larga como ella. Para cada categoría: su peso en porcentaje, sus estrellas, su media con un decimal y todas sus notas separadas por comas. En la última fila, la **global**: la media ponderada de las tres medias, con sus estrellas. |
| R5 | Las **estrellas** son 5 caracteres: un `*` por cada estrella y un `-` por cada una que falta. Son la media redondeada a un entero: 4.5 da `*****` y 3.8, `****-`. |
| R6 | **Cambiar los pesos:** muestra el peso de ahora de cada categoría y pide uno nuevo, del 1 al 10, para cada una, con la misma validación que las notas. Al empezar, los tres pesos valen 1. |
| R7 | **Ver la mejor valoración:** la de global más alta, calculada con sus tres notas y los pesos de ahora. Dice su número, sus tres notas y su global. Si hay empate, la primera. |
| R8 | **Crear 10 valoraciones al azar:** añade 10 valoraciones con notas del 1 al 5 al azar y dice cuántas hay. Si no caben las 10, crea las que caben. |
| R9 | Caben como máximo **30 valoraciones**. Si se intenta una más, con la opción 1 o con la 5, avisa. Si aún no hay ninguna, las opciones 2 y 4 dicen «Aún no hay valoraciones.». |
| R10 | Las valoraciones son **anónimas** (solo tres notas) y se guardan **en memoria**, igual que los pesos: al salir, se pierden, y el programa lo dice. |

Cada respuesta del programa queda separada del menú por una línea en blanco, por arriba y por abajo, para que se lea bien.

## 2. Dónde se guardan los datos

Las notas se guardan en una **matriz** de 30 filas y 3 columnas: **una fila por valoración** y **una columna por categoría**. Con las dos valoraciones del ejemplo:

```
                 columna 0   columna 1    columna 2
                 Docente     Materiales   Clases
   fila 0            4           3            5       ← valoración nº 1
   fila 1            5           1            5       ← valoración nº 2
   fila 2            0           0            0       ← aún vacía
   …
   fila 29           0           0            0       ← la última que cabe

   total = 2: solo cuentan las filas 0 y 1
```

| Dato | Qué es | Por qué así |
|---|---|---|
| `notas` | La matriz, `int[30][3]`, que empieza con todo a 0 | Hace falta cada nota, no solo la suma, para escribirlas separadas por comas. Un array no crece: por eso el máximo de 30 |
| `total` | Cuántas filas están rellenas. La siguiente valoración va en la fila `total` | Las filas vacías no cuentan en las medias |
| `pesos` | Un array de tres enteros, `{1, 1, 1}` al empezar, en el mismo orden que las columnas | Pesos relativos del 1 al 10: `{2, 1, 1}` es el doble para docente; el porcentaje lo calcula el programa |
| La media de una categoría | La suma de su **columna** entre `total` | Docente: (4 + 5) / 2 = 4.5 |
| La global | Cada media por su peso, todo sumado y dividido entre la suma de los pesos | Con pesos 1, 1 y 1: (4.5 + 2.0 + 5.0) / 3 = 3.83…, y se muestra 3.8 |
| La global de una valoración | Lo mismo con las tres notas de su **fila** | Con pesos 3, 1 y 1, la fila 1: (5 · 3 + 1 + 5) / 5 = 4.2 |

Las filas empiezan en 0 y las valoraciones se cuentan desde 1: la fila 0 es la valoración nº 1. Todo está en memoria: al salir, Java la libera y los datos se pierden (R10).

## 3. Cómo se organiza el código

El programa se reparte en **tres clases** del paquete `dam`, cada una en su archivo de `src/dam`, y todos los métodos son `public static`, como los de `Auxiliar`:

- **`Principal`**: solo `main`. Crea los datos (la matriz, `total`, los pesos, el `Scanner` y el `Random`) y repite el menú: lee la opción y, con un `switch`, llama al método de `Menu` que le toca.
- **`Menu`**: lo que se ve. Escribe el menú, pregunta y responde con `println` y `printf`. Un método por opción, más `leerEntero`, que pide un número hasta que es válido. Los datos no son suyos: le llegan de `main` como parámetros.
- **`Calculos`**: solo cuentas. No lee ni escribe nada: recibe datos y devuelve un resultado.

**`Principal` arranca y reparte, `Menu` habla con la persona y `Calculos` hace las cuentas.** Las llamadas van solo hacia abajo: `Calculos` no usa `Menu`, y `Menu` no usa `Principal`.

```
Principal.java   main: crea los datos y repite el menú (do-while y switch)
      │  Menu.nuevaValoracion(teclado, notas[total]), Menu.mostrarResumen(notas, total, pesos)…
      ▼
Menu.java        mostrarMenu · leerEntero · nuevaValoracion · peso · mostrarResumen
                 cambiarPesos · mostrarMejor · crearAlAzar
      │  Calculos.media(notas, total, 0) → 4.5      Calculos.estrellas(3.8) → "****-"
      ▼
Calculos.java    unir · media · redondear · estrellas · sumaPesos · porcentaje
                 global · globalDe · mejor
```

Dos reglas del paso por valor deciden dónde va cada cosa:

- La matriz y los pesos son **arrays**: un método que los recibe trabaja sobre los mismos, y lo que guarda en ellos se ve en `main`. Por eso `nuevaValoracion` rellena la fila que recibe y `cambiarPesos`, el array de pesos, sin devolver nada.
- `total` es un **`int`**: un método recibe una copia, y no puede cambiarlo. Por eso `total` solo lo cambia `main`, después de llamar a `nuevaValoracion` o con lo que devuelve `crearAlAzar`.

## 4. Qué se usa de cada unidad

| Pieza | Para qué, en este programa | Repasa |
|---|---|---|
| Paquete y varias clases | `package dam;` y las tres clases; llamar a un método o una constante de otra clase con su nombre delante: `Menu.mostrarMenu()`, `Menu.MAX_VALORACIONES` | [Paquetes, carpetas y compilación](../../UD1-fundamentos-de-java/programas/01-paquetes-y-compilacion.md) y [UD1, apartado 7](../../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string) (`Math.PI`) |
| Constantes | Las categorías, los límites y el formato de la tabla | [UD1, apartado 3](../../UD1-fundamentos-de-java/apuntes.md#3-tipos-variables-y-constantes) |
| `printf`, `String.format` y `repeat` | La tabla del resumen, con las columnas alineadas y su línea de `=` | [Conversiones y formatos, paso 4](../../UD1-fundamentos-de-java/programas/03-conversiones-y-formatos.md#paso-4--anchos-y-alineación-la-tabla) |
| `Math.round`, `Math.min` y *casting* | Redondear a un decimal, las estrellas, cuántas valoraciones caben; la media con decimales | [UD1, apartado 5](../../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo) y [apartado 7](../../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string) |
| `do-while` y `switch` con flechas | El menú | [UD2, apartado 1](../../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch) y [apartado 2](../../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for) |
| `while (true)`, `try-catch` y `break` | Pedir un número hasta que sea válido | [Excepciones y pruebas, paso 3](../../UD2-control-de-flujo-y-excepciones/programas/03-excepciones-y-pruebas.md#paso-3--preguntar-hasta-que-la-nota-valga) |
| Casos de prueba | Probar con casos normales, límites y erróneos | [UD2, apartado 5](../../UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa) |
| Métodos con parámetros y `return` | Repartir el trabajo entre `Menu` y `Calculos` | [UD3, apartado 2](../../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno) |
| Paso por valor | Qué puede cambiar un método y qué no | [UD3, apartado 3](../../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito) y [UD4, apartado 1](../../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays) |
| Matriz y array | Las notas y los pesos; recorrer una columna o una fila; buscar el máximo | [UD4, apartado 1](../../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays), [apartado 2](../../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones) y [Matrices](../../UD4-arrays-cadenas-y-regex/programas/02-matrices.md) |
| `Random` con semilla | Las valoraciones al azar, siempre las mismas | [Cadenas y caracteres, paso 6](../../UD4-arrays-cadenas-y-regex/programas/03-cadenas-y-caracteres.md#paso-6--una-línea-csv-partir-con--y-notas-al-azar) |

---

# Parte 2 · Implementación

Cada paso amplía los mismos tres archivos y deja un programa que compila y se ejecuta. Intenta cada paso con lo que dicen **Lo que hay que saber** y **Qué hay que hacer**; cuando la salida coincida con la de **Comprueba que…**, compara tu código con la **Solución del paso**. No pases al siguiente hasta que se cumpla.

## Cómo se trabaja con la plantilla

La [plantilla con los pasos](valora-java-plantilla.zip) es la carpeta `valora-java`, con esto:

```
valora-java
├── src
│   └── dam
│       ├── Calculos.java     vacíos: se rellenan desde el paso 1
│       ├── Menu.java
│       └── Principal.java
└── pasos
    ├── paso1               los tres archivos tal como quedan al final del paso 1
    ├── paso2               … del paso 2
    ├── …
    └── paso6               … del paso 6: el programa terminado
```

- La plantilla se descomprime en `~/dam/prog/`, en el paso 1. Los tres archivos de `src/dam` ya están en su sitio, vacíos.
- `pasos/pasoN/` tiene **los tres archivos completos, tal como quedan al final del paso N**, en la misma estructura que el proyecto (`pasos/pasoN/src/dam/…`). El desplegable **Solución del paso** muestra solo la parte que cambia, con `…` donde va lo que no cambia. Para compararlo con el propio, se seleccionan los dos archivos en el Explorador de VS Code (`Ctrl` + clic) y, con el botón derecho, **Compare Selected**.
- **El proyecto se recorre en orden: cada paso parte de cómo queda el anterior.** El paso 1 empieza con la plantilla recién descomprimida. Para retomarlo en otro paso (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), se parte del final del paso anterior:
  1. Al incorporarse más tarde, primero se descomprime la plantilla como en el [paso 1](#paso-1--crear-el-proyecto-y-el-menú) (punto 1 de «Qué hay que hacer»).
  2. Desde la carpeta del proyecto, se copian los tres archivos de `pasos/paso(N-1)/src/dam/` a `src/dam/`, en lugar de los que había. Por ejemplo, para seguir en el paso 4 se parte del paso 3:

     ```bash
     cd ~/dam/prog/valora-java
     cp pasos/paso3/src/dam/*.java src/dam/
     ```

  3. Desde ahí se hace ese paso y los siguientes, en orden.
- El programa se compila y se ejecuta siempre desde la carpeta `valora-java`, con `javac -d bin src/dam/*.java` y `java -cp bin dam.Principal`. Los archivos de `pasos/` no se compilan: solo se leen y se copian.
- El paso 7 no cambia el código: prueba el del paso 6.

## Paso 1 · Crear el proyecto y el menú

**Qué se consigue.** El proyecto, con sus tres clases en el paquete `dam`, y el menú, que vuelve a salir después de cada opción hasta elegir 0 y no se rompe si se escriben letras.

**Lo que hay que saber.**

- Las tres clases empiezan por `package dam;` y van en `src/dam`. Desde `Principal`, un método de `Menu` se llama con el nombre de la clase delante, `Menu.mostrarMenu()`, como `Auxiliar.print` en el programa guiado [Paquetes, carpetas y compilación](../../UD1-fundamentos-de-java/programas/01-paquetes-y-compilacion.md). Repasa [UD1, «Paquetes, carpetas y compilación»](../../UD1-fundamentos-de-java/apuntes.md#paquetes-carpetas-y-compilación).
- `mostrarMenu` no recibe nada ni devuelve nada: es `void` y sin parámetros. Repasa [UD3, apartado 1](../../UD3-funciones/apuntes.md#1-qué-es-una-función-método).
- El menú es el del [Proyecto 1](../proyecto-1-menu-y-calculos/guia.md#paso-2--el-menú-que-se-repite): un `do-while`, la opción leída con `Integer.parseInt` dentro de un `try-catch` (si no es un número, vale `-1`) y un `switch` con flechas. Repasa [UD2, apartado 1](../../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch) y [apartado 2](../../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for).

**Qué hay que hacer.**

1. En la terminal de Ubuntu, descomprime la plantilla en `~/dam/prog/` y abre VS Code en la carpeta del proyecto:

   ```bash
   mkdir -p ~/dam/prog
   cd ~/dam/prog
   unzip /mnt/c/Users/<tu-usuario>/Downloads/valora-java-plantilla.zip
   cd ~/dam/prog/valora-java
   code .
   ```

   `<tu-usuario>` es el nombre de tu usuario de Windows, sin `<` ni `>` (ver **Para descargar**, al principio).

2. En `Calculos.java`, escribe `package dam;` y la clase pública `Calculos`, vacía: sus métodos llegan en el paso 3.
3. En `Menu.java`, la clase pública `Menu` con el método `mostrarMenu()`, que escribe una línea en blanco, el título `=== valora-java ===`, las seis opciones de R1 y «Opción: », sin saltar de línea.
4. En `Principal.java`, la clase pública `Principal` con su `main`: crea un `Scanner` y, dentro de un `do-while`, llama a `Menu.mostrarMenu()`, lee la opción, escribe una línea en blanco y, con un `switch`:
   - **1** a **5**: «Opción en preparación.» (se completan en los pasos siguientes).
   - **0**: «Hasta pronto. Las valoraciones y los pesos no se guardan al salir.».
   - Cualquier otra: «Opción no válida: elige una del menú.».
5. Compila y ejecuta desde la carpeta del proyecto:

   ```bash
   javac -d bin src/dam/*.java
   java -cp bin dam.Principal
   ```

**Comprueba que…** `javac` no muestra nada, en `bin/dam` están `Calculos.class`, `Menu.class` y `Principal.class` y, escribiendo `1`, `7`, `hola` y `0`, sale:

```
=== valora-java ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
4. Ver la mejor valoración
5. Crear 10 valoraciones al azar
0. Salir
Opción: 1

Opción en preparación.

=== valora-java ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
4. Ver la mejor valoración
5. Crear 10 valoraciones al azar
0. Salir
Opción: 7

Opción no válida: elige una del menú.

=== valora-java ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
4. Ver la mejor valoración
5. Crear 10 valoraciones al azar
0. Salir
Opción: hola

Opción no válida: elige una del menú.

=== valora-java ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
4. Ver la mejor valoración
5. Crear 10 valoraciones al azar
0. Salir
Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

<details><summary>Solución del paso</summary>

`Calculos.java`:

```java
package dam;

/**
 * Las cuentas de valora-java. Aquí no hay Scanner ni println:
 * cada método recibe datos y devuelve un resultado. Los usa Menu.
 * …
 */
public class Calculos {

    // Las cuentas se añaden a partir del paso 3
}
```

`Menu.java`:

```java
package dam;

/**
 * Lo que se ve de valora-java: el menú, las preguntas y las respuestas.
 * …
 */
public class Menu {

    // ── El menú ──────────────────────────────────────────────────────────
    public static void mostrarMenu() {
        System.out.println();
        System.out.println("=== valora-java ===");
        System.out.println("1. Nueva valoración");
        System.out.println("2. Ver el resumen");
        System.out.println("3. Cambiar los pesos");
        System.out.println("4. Ver la mejor valoración");
        System.out.println("5. Crear 10 valoraciones al azar");
        System.out.println("0. Salir");
        System.out.print("Opción: ");
    }
}
```

`Principal.java`:

```java
package dam;

import java.util.Scanner;

/**
 * valora-java: valoraciones anónimas de docente, materiales y clases, con un menú en la terminal.
 * …
 */
public class Principal {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        int opcion;
        do {
            Menu.mostrarMenu();
            try {
                opcion = Integer.parseInt(teclado.nextLine());
            } catch (NumberFormatException e) {
                opcion = -1;    // no es un número: va al default
            }
            System.out.println();

            switch (opcion) {
                case 1 -> System.out.println("Opción en preparación.");
                case 2 -> System.out.println("Opción en preparación.");
                case 3 -> System.out.println("Opción en preparación.");
                case 4 -> System.out.println("Opción en preparación.");
                case 5 -> System.out.println("Opción en preparación.");
                case 0 -> System.out.println("Hasta pronto. Las valoraciones y los pesos no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
```

</details>

## Paso 2 · Una valoración, con la entrada validada

**Qué se consigue.** La opción 1 pide las tres notas, no acepta ninguna hasta que es un número del 1 al 5 y las guarda en la primera fila libre de la matriz.

**Lo que hay que saber.**

- `leerEntero` es la lectura del programa guiado [Excepciones y pruebas, paso 3](../../UD2-control-de-flujo-y-excepciones/programas/03-excepciones-y-pruebas.md#paso-3--preguntar-hasta-que-la-nota-valga) metida en un método: `while (true)`, el `parseInt` dentro de un `try`, `break` si el número está entre los límites y el aviso si no. Los límites y la pregunta llegan como parámetros, y el número se **devuelve** con `return`. Repasa [UD2, «Leer un número hasta que sea válido»](../../UD2-control-de-flujo-y-excepciones/apuntes.md#leer-un-número-hasta-que-sea-válido) y [UD3, apartado 2](../../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno).
- `new int[30][3]` crea la matriz con todo a 0, y `notas[total]` es una fila entera: un array de tres notas. Repasa [UD4, apartado 2](../../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones).
- Un array que se pasa a un método es el mismo array: lo que `nuevaValoracion` guarda en la fila queda en la matriz de `main`. Pero `total` es un `int`: se suma en `main`. Repasa [UD4, apartado 1](../../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays) y [UD3, apartado 3](../../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito).
- Las constantes de `Menu` se usan desde `main` con el nombre de la clase delante, como un método: `Menu.MAX_VALORACIONES`. Repasa [UD1, apartado 3](../../UD1-fundamentos-de-java/apuntes.md#3-tipos-variables-y-constantes).

**Qué hay que hacer.**

1. En `Menu`, añade `import java.util.Scanner;` y tres constantes `public static final`: `CATEGORIAS`, un array con `"Docente"`, `"Materiales"` y `"Clases"`; `MAX_VALORACIONES` (30) y `NOTA_MAXIMA` (5).
2. En `Menu`, escribe `leerEntero(Scanner teclado, String pregunta, int minimo, int maximo)`: pregunta «Docente (1-5): » (la pregunta y los límites entre paréntesis) hasta que lo escrito es un número entre los dos límites, y lo devuelve. Si no lo es, escribe «  Escribe un número del 1 al 5.» (con los límites que recibe).
3. En `Menu`, escribe `nuevaValoracion(Scanner teclado, int[] fila)`: para cada categoría, guarda en su posición de la fila lo que devuelve `leerEntero`, con los límites 1 y `NOTA_MAXIMA`.
4. En `main`, antes del `do`, crea la matriz `notas`, con `Menu.MAX_VALORACIONES` filas y una columna por categoría, y `total`, a 0.
5. En la opción 1: si `total` ya vale `Menu.MAX_VALORACIONES`, escribe «No caben más valoraciones: el máximo es 30.»; si no, llama a `Menu.nuevaValoracion` con la fila `notas[total]`, suma 1 a `total` y escribe «Valoración guardada (1 en total).», con el total de ahora.

**Comprueba que…** escribiendo `1`; las notas `4`, `siete`, `0`, `6`, `3` y `5`; después `2` y, por último, `0`, sale (sin el menú, que sale igual que en el paso 1 antes de cada `Opción:`):

```
Opción: 1

Docente (1-5): 4
Materiales (1-5): siete
  Escribe un número del 1 al 5.
Materiales (1-5): 0
  Escribe un número del 1 al 5.
Materiales (1-5): 6
  Escribe un número del 1 al 5.
Materiales (1-5): 3
Clases (1-5): 5
Valoración guardada (1 en total).

Opción: 2

Opción en preparación.

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

<details><summary>Solución del paso</summary>

`Menu.java`:

```java
package dam;

import java.util.Scanner;

…
public class Menu {

    // Las categorías que se valoran: una columna de la matriz de notas para cada una
    public static final String[] CATEGORIAS = {"Docente", "Materiales", "Clases"};

    // Cuántas valoraciones caben como máximo: las filas de la matriz
    public static final int MAX_VALORACIONES = 30;

    // Las notas van del 1 al 5
    public static final int NOTA_MAXIMA = 5;

    … mostrarMenu, como en el paso 1

    // ── Leer un número ───────────────────────────────────────────────────
    // Pregunta hasta que se escribe un entero entre minimo y maximo, y lo devuelve.
    // Sirve para las notas (del 1 al 5) y para los pesos (del 1 al 10)
    public static int leerEntero(Scanner teclado, String pregunta, int minimo, int maximo) {
        int numero;
        while (true) {
            System.out.print(pregunta + " (" + minimo + "-" + maximo + "): ");
            try {
                numero = Integer.parseInt(teclado.nextLine());
                if (numero >= minimo && numero <= maximo) {
                    break;      // número válido: se sale del bucle
                }
                System.out.println("  Escribe un número del " + minimo + " al " + maximo + ".");
            } catch (NumberFormatException e) {
                System.out.println("  Escribe un número del " + minimo + " al " + maximo + ".");
            }
        }
        return numero;
    }

    // ── 1. Nueva valoración ──────────────────────────────────────────────
    // Pide una nota por categoría y la guarda en la fila que recibe.
    // La fila es un array: lo que se guarda aquí queda en la matriz de main
    public static void nuevaValoracion(Scanner teclado, int[] fila) {
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            fila[categoria] = leerEntero(teclado, CATEGORIAS[categoria], 1, NOTA_MAXIMA);
        }
    }
}
```

`Principal.java`, en `main`:

```java
        Scanner teclado = new Scanner(System.in);

        // Una fila por valoración y una columna por categoría:
        // notas[0][1] es la nota de Materiales (columna 1) de la primera valoración (fila 0)
        int[][] notas = new int[Menu.MAX_VALORACIONES][Menu.CATEGORIAS.length];
        int total = 0;          // cuántas valoraciones hay: las filas ya rellenas

        int opcion;
        do {
            …
            switch (opcion) {
                case 1 -> {
                    if (total == Menu.MAX_VALORACIONES) {
                        System.out.println("No caben más valoraciones: el máximo es " + Menu.MAX_VALORACIONES + ".");
                    } else {
                        Menu.nuevaValoracion(teclado, notas[total]);   // rellena la primera fila libre
                        total++;                                       // total es un int: se cambia aquí, en main
                        System.out.println("Valoración guardada (" + total + " en total).");
                    }
                }
                case 2 -> System.out.println("Opción en preparación.");
                …
```

</details>

## Paso 3 · El resumen: notas, medias y estrellas

**Qué se consigue.** La opción 2 muestra una tabla con las notas, la media y las estrellas de cada categoría. Las cuentas empiezan a estar en `Calculos`.

**Lo que hay que saber.**

- Las notas de una categoría son una **columna**: la columna queda fija y se mueve la fila, de 0 a `total - 1`, como al sumar la segunda columna en el programa guiado [Matrices, paso 5](../../UD4-arrays-cadenas-y-regex/programas/02-matrices.md#paso-5--sumar-la-segunda-columna). Las filas vacías no se recorren. Repasa [UD4, apartado 2](../../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones).
- `(double) suma / total` evita la división entera; `Math.round(numero * 10) / 10.0` redondea a un decimal, y `(int) Math.round(…)` da el entero más cercano como `int`. Repasa [UD1, apartado 5](../../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo) y [apartado 7](../../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string).
- Un texto se construye en un bucle empezando por `""` y añadiendo trozos: `texto = texto + ", "`, como `resultado` en [Cadenas y caracteres](../../UD4-arrays-cadenas-y-regex/programas/03-cadenas-y-caracteres.md#paso-4--transformar-invertir-y-capitalizar). Repasa [UD4, apartado 4](../../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string).
- La tabla es la de [Conversiones y formatos, paso 4](../../UD1-fundamentos-de-java/programas/03-conversiones-y-formatos.md#paso-4--anchos-y-alineación-la-tabla): el formato de una fila en una constante, `String.format` para la cabecera, `"=".repeat(cabecera.length())` para la línea y `printf` con el mismo formato en cada fila. La media se pasa como texto, `"" + 4.5`, para que salga con punto, como con `println`. Repasa [UD1, «Salida con formato: anchos y alineación»](../../UD1-fundamentos-de-java/apuntes.md#salida-con-formato-anchos-y-alineación).
- `return;` termina un método `void` ahí mismo: si no hay valoraciones, no sigue. Repasa [UD2, apartado 3](../../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return).

**Qué hay que hacer.**

1. En `Calculos`, la constante `ESTRELLAS` (5) y cuatro métodos `public static`:
   - `String unir(int[][] notas, int total, int categoria)`: las notas de la columna, separadas por comas: `"4, 5"`.
   - `double media(int[][] notas, int total, int categoria)`: la suma de la columna entre `total`.
   - `double redondear(double numero)`: el número con un decimal.
   - `String estrellas(double media)`: un `*` por cada estrella y un `-` por cada una que falta, hasta 5. Las llenas son la media redondeada primero a un decimal y después a un entero.
2. En `Menu`, la constante `FILA`, con el formato `"%-12s %-9s %5s  %s"` (la categoría, las estrellas, la media y las notas), y el método `mostrarResumen(int[][] notas, int total)`: si `total` es 0, «Aún no hay valoraciones.» y termina; si no, «Valoraciones: 2», una línea en blanco, la cabecera, la línea de `=` y una fila por categoría.
3. En `main`, la opción 2 llama a `Menu.mostrarResumen(notas, total)`.

**Comprueba que…** escribiendo `2`; `1` con `4`, `3` y `5`; `1` con `5`, `1` y `5`; `2` y `0`, sale (sin el menú):

```
Opción: 2

Aún no hay valoraciones.

Opción: 1

Docente (1-5): 4
Materiales (1-5): 3
Clases (1-5): 5
Valoración guardada (1 en total).

Opción: 1

Docente (1-5): 5
Materiales (1-5): 1
Clases (1-5): 5
Valoración guardada (2 en total).

Opción: 2

Valoraciones: 2

Categoría    Estrellas Media  Notas
===================================
Docente      *****       4.5  4, 5
Materiales   **---       2.0  3, 1
Clases       *****       5.0  5, 5

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

<details><summary>Solución del paso</summary>

`Calculos.java`, dentro de la clase, en lugar del comentario del paso 1:

```java
    // Cuántas estrellas tiene la escala: una por cada nota, del 1 al 5
    public static final int ESTRELLAS = 5;

    // ── Las notas de una categoría ───────────────────────────────────────
    // Las notas de la columna, como texto: "4, 5, 3"
    public static String unir(int[][] notas, int total, int categoria) {
        String texto = "";
        for (int fila = 0; fila < total; fila++) {
            if (fila > 0) {
                texto = texto + ", ";   // la coma va antes de cada nota, menos de la primera
            }
            texto = texto + notas[fila][categoria];
        }
        return texto;
    }

    // La media de la columna: su suma entre el número de valoraciones.
    // (double) evita la división entera: 9 / 2 da 4, pero (double) 9 / 2 da 4.5
    public static double media(int[][] notas, int total, int categoria) {
        int suma = 0;
        for (int fila = 0; fila < total; fila++) {
            suma = suma + notas[fila][categoria];
        }
        return (double) suma / total;
    }

    // ── Para mostrar ─────────────────────────────────────────────────────
    // Redondea a un decimal: 3.8333 → 3.8
    public static double redondear(double numero) {
        return Math.round(numero * 10) / 10.0;
    }

    // Un * por cada estrella y un - por cada una que falta: 3.8 → "****-".
    // Se redondea primero a un decimal, como se muestra: 4.46 se ve 4.5 y da 5 estrellas
    public static String estrellas(double media) {
        int llenas = (int) Math.round(redondear(media));   // Math.round devuelve un long
        String texto = "";
        for (int estrella = 1; estrella <= ESTRELLAS; estrella++) {
            if (estrella <= llenas) {
                texto = texto + "*";
            } else {
                texto = texto + "-";
            }
        }
        return texto;
    }
```

`Menu.java`, debajo de `NOTA_MAXIMA`:

```java
    // El formato de cada fila del resumen, para que las columnas queden alineadas:
    // %-12s, un texto en 12 caracteres pegado a la izquierda; %5s, en 5 pegado a la derecha
    public static final String FILA = "%-12s %-9s %5s  %s";
```

Y debajo de `nuevaValoracion`:

```java
    // ── 2. Ver el resumen ────────────────────────────────────────────────
    // La tabla: una fila por categoría. Las cuentas las hace Calculos
    public static void mostrarResumen(int[][] notas, int total) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;
        }
        System.out.println("Valoraciones: " + total);
        System.out.println();
        String cabecera = String.format(FILA, "Categoría", "Estrellas", "Media", "Notas");
        System.out.println(cabecera);
        System.out.println("=".repeat(cabecera.length()));
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            double media = Calculos.media(notas, total, categoria);
            System.out.printf(FILA + "%n", CATEGORIAS[categoria], Calculos.estrellas(media),
                    "" + Calculos.redondear(media), Calculos.unir(notas, total, categoria));
        }
    }
```

`Principal.java`, en el `switch`:

```java
                case 2 -> Menu.mostrarResumen(notas, total);
```

</details>

## Paso 4 · Los pesos y la valoración global

**Qué se consigue.** La opción 3 cambia los pesos, y el resumen muestra el peso de cada categoría y la valoración global ponderada.

**Lo que hay que saber.**

- `pesos` es un array que crea `main`. `cambiarPesos` lo recibe y guarda en él los pesos nuevos: como es el mismo array, los cambios quedan en `main` sin devolver nada, igual que la fila en `nuevaValoracion`. Repasa [UD4, apartado 1](../../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays).
- `leerEntero` sirve también para los pesos: solo cambian la pregunta y los límites, del 1 al 10. Repasa [UD3, apartado 2](../../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno).
- Un método de `Calculos` puede usar otro de la misma clase sin escribir `Calculos.` delante: `global` usa `media` y `sumaPesos`. Repasa [UD3, apartado 1](../../UD3-funciones/apuntes.md#1-qué-es-una-función-método).
- En `100.0 * pesos[categoria] / sumaPesos(pesos)`, el `100.0` hace que la división sea decimal. Repasa [UD1, apartado 5](../../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo).
- Añadir una columna a la tabla es cambiar `FILA` y pasar un dato más en cada `printf`: por eso el formato está en un solo sitio.

**Qué hay que hacer.**

1. En `Calculos`, tres métodos: `int sumaPesos(int[] pesos)`; `double porcentaje(int[] pesos, int categoria)`, lo que cuenta esa categoría en la global, en porcentaje; y `double global(int[][] notas, int total, int[] pesos)`, cada media por su peso, todo sumado y dividido entre la suma de los pesos.
2. En `Menu`:
   - la constante `PESO_MAXIMO` (10);
   - `FILA`, con una columna más para el peso, en 6 caracteres pegado a la derecha: `"%-12s %6s  %-9s %5s  %s"`;
   - el método `String peso(int[] pesos, int categoria)`: el porcentaje redondeado y `"%"` detrás, `"33.3%"`;
   - en `mostrarResumen`, el parámetro `int[] pesos`, la columna «Peso» en la cabecera y en cada fila, y una última fila, «Global», con sus estrellas y su valor, sin peso ni notas;
   - el método `cambiarPesos(Scanner teclado, int[] pesos)`: «Pesos de ahora:», el peso de cada categoría, uno nuevo para cada una con `leerEntero` («Peso de Docente») y «Pesos guardados.».
3. En `main`, el array `pesos`, `{1, 1, 1}`; la opción 2, con `pesos`, y la opción 3, que llama a `Menu.cambiarPesos(teclado, pesos)`.

**Comprueba que…** escribiendo `3` con los pesos `0`, `11`, `2`, `1` y `1`; `1` con `4`, `3` y `5`; `1` con `5`, `1` y `5`; `2` y `0`, sale (sin el menú):

```
Opción: 3

Pesos de ahora:
  Docente: 1
  Materiales: 1
  Clases: 1
Peso de Docente (1-10): 0
  Escribe un número del 1 al 10.
Peso de Docente (1-10): 11
  Escribe un número del 1 al 10.
Peso de Docente (1-10): 2
Peso de Materiales (1-10): 1
Peso de Clases (1-10): 1
Pesos guardados.

Opción: 1

Docente (1-5): 4
Materiales (1-5): 3
Clases (1-5): 5
Valoración guardada (1 en total).

Opción: 1

Docente (1-5): 5
Materiales (1-5): 1
Clases (1-5): 5
Valoración guardada (2 en total).

Opción: 2

Valoraciones: 2

Categoría      Peso  Estrellas Media  Notas
===========================================
Docente       50.0%  *****       4.5  4, 5
Materiales    25.0%  **---       2.0  3, 1
Clases        25.0%  *****       5.0  5, 5
Global               ****-       4.0

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

La global es (4.5 · 2 + 2.0 · 1 + 5.0 · 1) / (2 + 1 + 1) = 16 / 4 = 4.0: docente cuenta el doble.

<details><summary>Solución del paso</summary>

`Calculos.java`, debajo de `estrellas`:

```java
    // ── Los pesos ────────────────────────────────────────────────────────
    // La suma de todos los pesos
    public static int sumaPesos(int[] pesos) {
        int suma = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            suma = suma + pesos[categoria];
        }
        return suma;
    }

    // Lo que cuenta una categoría en la global, en porcentaje: con pesos 2, 1 y 1, la primera es el 50 %
    public static double porcentaje(int[] pesos, int categoria) {
        return 100.0 * pesos[categoria] / sumaPesos(pesos);
    }

    // La valoración global: cada media por su peso, todo sumado y dividido entre la suma de los pesos
    public static double global(int[][] notas, int total, int[] pesos) {
        double sumaPonderada = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            sumaPonderada = sumaPonderada + media(notas, total, categoria) * pesos[categoria];
        }
        return sumaPonderada / sumaPesos(pesos);
    }
```

`Menu.java`: las constantes de los límites y de la tabla quedan así:

```java
    // Los límites: las notas van del 1 al 5, y los pesos, del 1 al 10
    public static final int NOTA_MAXIMA = 5;
    public static final int PESO_MAXIMO = 10;

    // El formato de cada fila del resumen, para que las columnas queden alineadas:
    // %-12s, un texto en 12 caracteres pegado a la izquierda; %6s, en 6 pegado a la derecha
    public static final String FILA = "%-12s %6s  %-9s %5s  %s";
```

Y la opción 2, con `peso`, y la 3:

```java
    // ── 2. Ver el resumen ────────────────────────────────────────────────
    // El peso de una categoría, en porcentaje y como texto: "33.3%"
    public static String peso(int[] pesos, int categoria) {
        return Calculos.redondear(Calculos.porcentaje(pesos, categoria)) + "%";
    }

    // La tabla: una fila por categoría y la global. Las cuentas las hace Calculos
    public static void mostrarResumen(int[][] notas, int total, int[] pesos) {
        …
        String cabecera = String.format(FILA, "Categoría", "Peso", "Estrellas", "Media", "Notas");
        System.out.println(cabecera);
        System.out.println("=".repeat(cabecera.length()));
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            double media = Calculos.media(notas, total, categoria);
            System.out.printf(FILA + "%n", CATEGORIAS[categoria], peso(pesos, categoria),
                    Calculos.estrellas(media), "" + Calculos.redondear(media), Calculos.unir(notas, total, categoria));
        }
        double global = Calculos.global(notas, total, pesos);
        System.out.printf(FILA + "%n", "Global", "", Calculos.estrellas(global), "" + Calculos.redondear(global), "");
    }

    // ── 3. Cambiar los pesos ─────────────────────────────────────────────
    // Como la fila en nuevaValoracion, pesos es un array: lo que se cambia aquí queda en el de main
    public static void cambiarPesos(Scanner teclado, int[] pesos) {
        System.out.println("Pesos de ahora:");
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            System.out.println("  " + CATEGORIAS[categoria] + ": " + pesos[categoria]);
        }
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            pesos[categoria] = leerEntero(teclado, "Peso de " + CATEGORIAS[categoria], 1, PESO_MAXIMO);
        }
        System.out.println("Pesos guardados.");
    }
```

`Principal.java`, debajo de `total`, y en el `switch`:

```java
        // Un peso por categoría, en el mismo orden que CATEGORIAS. Al empezar, todas cuentan lo mismo
        int[] pesos = {1, 1, 1};
        …
                case 2 -> Menu.mostrarResumen(notas, total, pesos);
                case 3 -> Menu.cambiarPesos(teclado, pesos);
```

</details>

## Paso 5 · La mejor valoración

**Qué se consigue.** La opción 4 busca la valoración con la global más alta, con los pesos de ahora, y muestra su número, sus notas y su global.

**Lo que hay que saber.**

- La global de una valoración se calcula con su **fila**, `notas[fila]`, que es un array: la columna se mueve y la fila queda fija. Repasa [UD4, apartado 2](../../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones).
- Buscar la mejor es buscar la **posición del máximo**: se supone que es la primera (la fila 0) y se compara con cada una de las demás; si alguna es mayor, pasa a ser la mejor. Con `>`, en un empate se queda la primera. Es `posicionMayor` de la «Más práctica» de [Arrays: las ausencias de la semana](../../UD4-arrays-cadenas-y-regex/programas/01-arrays-ausencias.md#más-práctica). Repasa [UD4, apartado 1](../../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays).
- `mejor` devuelve la fila, no el valor: con ella se sacan las notas y el número de la valoración, la fila + 1.

**Qué hay que hacer.**

1. En `Calculos`, dos métodos: `double globalDe(int[] fila, int[] pesos)`, la global de una sola valoración (cada nota por su peso, todo sumado y dividido entre la suma de los pesos), y `int mejor(int[][] notas, int total, int[] pesos)`, la fila con la `globalDe` más alta.
2. En `Menu`, el método `mostrarMejor(int[][] notas, int total, int[] pesos)`: si no hay valoraciones, «Aún no hay valoraciones.»; si no, «Mejor valoración: nº 2 de 2», cada nota con dos espacios delante («  Docente: 5») y «  Global: 4.2 ****-».
3. En `main`, la opción 4 llama a `Menu.mostrarMejor(notas, total, pesos)`.

**Comprueba que…** escribiendo `4`; `1` con `4`, `3` y `5`; `1` con `5`, `1` y `5`; `4`; `3` con los pesos `3`, `1` y `1`; `4` y `0`, sale (sin el menú):

```
Opción: 4

Aún no hay valoraciones.

Opción: 1

Docente (1-5): 4
Materiales (1-5): 3
Clases (1-5): 5
Valoración guardada (1 en total).

Opción: 1

Docente (1-5): 5
Materiales (1-5): 1
Clases (1-5): 5
Valoración guardada (2 en total).

Opción: 4

Mejor valoración: nº 1 de 2
  Docente: 4
  Materiales: 3
  Clases: 5
  Global: 4.0 ****-

Opción: 3

Pesos de ahora:
  Docente: 1
  Materiales: 1
  Clases: 1
Peso de Docente (1-10): 3
Peso de Materiales (1-10): 1
Peso de Clases (1-10): 1
Pesos guardados.

Opción: 4

Mejor valoración: nº 2 de 2
  Docente: 5
  Materiales: 1
  Clases: 5
  Global: 4.2 ****-

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

Con los pesos iguales gana la nº 1, (4 + 3 + 5) / 3 = 4.0 frente a 3.67; con docente a 3, la nº 2: (5 · 3 + 1 + 5) / 5 = 4.2 frente a 4.0.

<details><summary>Solución del paso</summary>

`Calculos.java`, debajo de `global`:

```java
    // ── La mejor valoración ──────────────────────────────────────────────
    // La global de una sola valoración: fila es una fila de la matriz, sus tres notas
    public static double globalDe(int[] fila, int[] pesos) {
        int sumaPonderada = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            sumaPonderada = sumaPonderada + fila[categoria] * pesos[categoria];
        }
        return (double) sumaPonderada / sumaPesos(pesos);
    }

    // La fila de la valoración con la global más alta. Empieza suponiendo que es la fila 0
    // y la compara con cada una de las demás. Con > (y no >=), en un empate se queda la primera
    public static int mejor(int[][] notas, int total, int[] pesos) {
        int mejorFila = 0;
        for (int fila = 1; fila < total; fila++) {
            if (globalDe(notas[fila], pesos) > globalDe(notas[mejorFila], pesos)) {
                mejorFila = fila;
            }
        }
        return mejorFila;
    }
```

`Menu.java`, debajo de `cambiarPesos`:

```java
    // ── 4. Ver la mejor valoración ───────────────────────────────────────
    // La de global más alta, con los pesos de ahora. Si hay empate, la primera
    public static void mostrarMejor(int[][] notas, int total, int[] pesos) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;
        }
        int mejor = Calculos.mejor(notas, total, pesos);
        int[] fila = notas[mejor];
        // Las filas empiezan en 0 y las valoraciones se cuentan desde 1: la fila 0 es la nº 1
        System.out.println("Mejor valoración: nº " + (mejor + 1) + " de " + total);
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            System.out.println("  " + CATEGORIAS[categoria] + ": " + fila[categoria]);
        }
        double global = Calculos.globalDe(fila, pesos);
        System.out.println("  Global: " + Calculos.redondear(global) + " " + Calculos.estrellas(global));
    }
```

`Principal.java`, en el `switch`:

```java
                case 4 -> Menu.mostrarMejor(notas, total, pesos);
```

</details>

## Paso 6 · Valoraciones al azar

**Qué se consigue.** La opción 5 añade 10 valoraciones con notas al azar, siempre las mismas, sin pasar de 30. Es el programa terminado.

**Lo que hay que saber.**

- `new Random(2627)` crea un generador con semilla: salen siempre los mismos números, en el mismo orden y en cualquier ordenador. `azar.nextInt(5)` da un entero de 0 a 4; con `+ 1`, de 1 a 5. Hace falta `import java.util.Random;`. Repasa [Cadenas y caracteres, paso 6](../../UD4-arrays-cadenas-y-regex/programas/03-cadenas-y-caracteres.md#paso-6--una-línea-csv-partir-con--y-notas-al-azar) y [UD4, apartado 5](../../UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv).
- El `Random` se crea **una vez**, en `main`, y se pasa a `crearAlAzar`, como el `Scanner` a `leerEntero`. Si se creara uno nuevo en cada llamada, con la misma semilla, las 10 valoraciones se repetirían cada vez.
- `Math.min(AL_AZAR, MAX_VALORACIONES - total)` es la menor de las dos cantidades: 10, o las filas libres si son menos. Repasa [UD1, apartado 7](../../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string).
- `crearAlAzar` rellena filas de la matriz, que se ven en `main`, pero no puede cambiar `total`: **devuelve** cuántas ha creado y `main` las suma. Repasa [UD3, apartado 3](../../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito).

**Qué hay que hacer.**

1. En `Menu`, añade `import java.util.Random;`, la constante `AL_AZAR` (10) y el método `int crearAlAzar(int[][] notas, int total, Random azar)`: calcula cuántas crear, rellena esas filas libres, desde la fila `total`, con notas del 1 al 5 al azar y devuelve cuántas ha creado.
2. En `Principal`, añade `import java.util.Random;` y, debajo de `pesos`, el generador `azar`, con la semilla 2627.
3. En la opción 5: llama a `Menu.crearAlAzar`, suma a `total` lo que devuelve y escribe «10 valoraciones creadas al azar (10 en total).», con las creadas y el total; si no se ha creado ninguna, «No caben más valoraciones: el máximo es 30.».

**Comprueba que…** escribiendo `5`, `2`, `4`, `5`, `5`, `5`, `1` y `0`, sale (sin el menú):

```
Opción: 5

10 valoraciones creadas al azar (10 en total).

Opción: 2

Valoraciones: 10

Categoría      Peso  Estrellas Media  Notas
===========================================
Docente       33.3%  ****-       4.2  5, 4, 5, 5, 5, 5, 4, 3, 2, 4
Materiales    33.3%  ***--       2.5  3, 1, 5, 2, 3, 3, 1, 4, 1, 2
Clases        33.3%  ***--       2.8  4, 1, 1, 3, 5, 2, 2, 2, 3, 5
Global               ***--       3.2

Opción: 4

Mejor valoración: nº 5 de 10
  Docente: 5
  Materiales: 3
  Clases: 5
  Global: 4.3 ****-

Opción: 5

10 valoraciones creadas al azar (20 en total).

Opción: 5

10 valoraciones creadas al azar (30 en total).

Opción: 5

No caben más valoraciones: el máximo es 30.

Opción: 1

No caben más valoraciones: el máximo es 30.

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

Si se ejecuta otra vez, salen las mismas notas: es la semilla.

<details><summary>Solución del paso</summary>

`Menu.java`:

```java
package dam;

import java.util.Random;
import java.util.Scanner;

…
    // Cuántas valoraciones crea de una vez la opción 5
    public static final int AL_AZAR = 10;
    …

    // ── 5. Crear valoraciones al azar ────────────────────────────────────
    // Rellena hasta AL_AZAR filas libres con notas al azar, sin pasar del máximo,
    // y devuelve cuántas ha creado: main las suma a total, porque total es un int
    public static int crearAlAzar(int[][] notas, int total, Random azar) {
        int crear = Math.min(AL_AZAR, MAX_VALORACIONES - total);   // 10, o las que quepan
        for (int i = 0; i < crear; i++) {
            for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
                // nextInt(5) da de 0 a 4; con + 1, de 1 a 5
                notas[total + i][categoria] = azar.nextInt(NOTA_MAXIMA) + 1;
            }
        }
        return crear;
    }
```

`Principal.java`:

```java
package dam;

import java.util.Random;
import java.util.Scanner;

…
        // Los números al azar de la opción 5. Con la semilla 2627 salen siempre los mismos
        Random azar = new Random(2627);
        …
                case 5 -> {
                    int creadas = Menu.crearAlAzar(notas, total, azar);
                    total = total + creadas;                           // como en la opción 1: se cambia en main
                    if (creadas == 0) {
                        System.out.println("No caben más valoraciones: el máximo es " + Menu.MAX_VALORACIONES + ".");
                    } else {
                        System.out.println(creadas + " valoraciones creadas al azar (" + total + " en total).");
                    }
                }
```

</details>

## Paso 7 · Probar el programa

**Qué se consigue.** El programa terminado, comprobado con una tabla de casos de prueba normales, límites y erróneos.

**Lo que hay que saber.**

- Un programa se prueba con **casos de prueba**: una entrada preparada y la salida que se espera. Hay que probar los casos **normales**, los **límites** (el vacío, el máximo) y los **erróneos** (letras donde va un número, un número fuera de rango). Repasa [UD2, apartado 5](../../UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa).
- Al programa se le puede dar todo lo que se escribiría, de una vez, con la orden `printf` de la terminal y una tubería (`|`), como en el [paso 7 del Proyecto 1](../proyecto-1-menu-y-calculos/guia.md#paso-7--probar-el-programa): `\n` es cada **Intro**.

**Qué hay que hacer.**

**7.1 · Los casos de prueba.** Ejecuta el programa terminado, haz los casos en orden, sin cerrarlo, y apunta en la última columna lo que sale. Si coincide con lo esperado, basta con «Igual».

| Nº | Tipo | Entrada | Salida esperada | Salida obtenida |
|---|---|---|---|---|
| 1 | Límite: vacío | `2` | «Aún no hay valoraciones.» | |
| 2 | Erróneo: opción | `9` y después `hola` | Las dos veces, «Opción no válida: elige una del menú.» y el menú otra vez | |
| 3 | Erróneo: nota | `1`, docente `4` y materiales `siete`, `0` y `6` | Las tres veces, «  Escribe un número del 1 al 5.» y vuelve a preguntar «Materiales (1-5):» | |
| 4 | Normal | Materiales `3` y clases `5` | «Valoración guardada (1 en total).» | |
| 5 | Límite: 1 y 5 | `1`, con `5`, `1` y `5` | «Valoración guardada (2 en total).»: el 1 y el 5 se aceptan | |
| 6 | Normal | `2` | «Valoraciones: 2» y la tabla, con 33.3% en las tres: Docente `*****` 4.5 y «4, 5»; Materiales `**---` 2.0 y «3, 1»; Clases `*****` 5.0 y «5, 5»; Global `****-` 3.8 | |
| 7 | Erróneo: peso | `3`, y los pesos `0`, `11`, `3`, `1` y `1` | Los pesos de ahora (1, 1 y 1); con el `0` y el `11`, «  Escribe un número del 1 al 10.»; después, «Pesos guardados.» | |
| 8 | Normal | `2` | La tabla con 60.0%, 20.0% y 20.0%, y Global `****-` 4.1 | |
| 9 | Normal | `4` | «Mejor valoración: nº 2 de 2», sus notas 5, 1 y 5 y «  Global: 4.2 ****-» | |
| 10 | Normal | `5` | «10 valoraciones creadas al azar (12 en total).» | |
| 11 | Límite: 30 | `5`, `5` y `1` | «10 valoraciones creadas al azar (22 en total).», «8 valoraciones creadas al azar (30 en total).» y «No caben más valoraciones: el máximo es 30.» | |
| 12 | Salir | `0` | «Hasta pronto. Las valoraciones y los pesos no se guardan al salir.» y el programa termina | |

**7.2 · Probar sin teclear.** Los doce casos de 7.1, de una vez, con `grep -E` para ver solo las líneas de los avisos y de las valoraciones guardadas o creadas:

```bash
printf '2\n9\nhola\n1\n4\nsiete\n0\n6\n3\n5\n1\n5\n1\n5\n2\n3\n0\n11\n3\n1\n1\n2\n4\n5\n5\n5\n1\n0\n' | java -cp bin dam.Principal | grep -E "guardada|creadas|No caben"
```

Lo escrito no aparece en la pantalla, porque no se teclea: detrás de cada `:` sigue directamente lo siguiente que escribe el programa, y delante de «Valoración guardada» quedan las preguntas de las notas. Tienen que salir estas seis líneas:

```
Materiales (1-5): Clases (1-5): Valoración guardada (1 en total).
Docente (1-5): Materiales (1-5): Clases (1-5): Valoración guardada (2 en total).
10 valoraciones creadas al azar (12 en total).
10 valoraciones creadas al azar (22 en total).
8 valoraciones creadas al azar (30 en total).
No caben más valoraciones: el máximo es 30.
```

**Comprueba que…** los doce casos de 7.1 dan la salida esperada y la orden de 7.2 muestra esas seis líneas.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `javac: command not found` o `java: command not found` | Falta el JDK (*Java Development Kit*, el kit de desarrollo de Java): `sudo apt install openjdk-21-jdk` |
| `error: class Menu is public, should be declared in a file named Menu.java` | El archivo no se llama como la clase. Cámbiale el nombre en el Explorador de VS Code (clic derecho → *Rename*) |
| `error: cannot find symbol` con `mostrarMenu`, `MAX_VALORACIONES` o `media` | Desde otra clase, el método o la constante van con el nombre de su clase delante: `Menu.mostrarMenu()`, `Calculos.media(…)`. También puede ser un nombre mal escrito: Java distingue mayúsculas de minúsculas |
| `error: cannot find symbol` con `Scanner` o `Random` | Falta `import java.util.Scanner;` o `import java.util.Random;` en el archivo que los usa |
| `error: variable numero might not have been initialized` | El `break` de `leerEntero` tiene que ir dentro del `try`, después de `numero = Integer.parseInt(…)` |
| `Error: Could not find or load main class dam.Principal` | Se ha ejecutado desde otra carpeta, o sin compilar antes. Comprueba que estás en `~/dam/prog/valora-java` (`pwd`) y que existe `bin/dam/Principal.class` |
| Los cambios del código no se notan al ejecutar | Falta volver a compilar: `javac -d bin src/dam/*.java` |
| `ArrayIndexOutOfBoundsException: Index 30` | Se ha guardado una valoración sin comprobar antes si `total` ya vale `MAX_VALORACIONES` (paso 2), o `crearAlAzar` no usa `Math.min` (paso 6) |
| El total no sube: siempre «1 en total» | `total++` está dentro de `nuevaValoracion`, que recibe una copia: tiene que ir en `main` |
| La media sale 4.0 en lugar de 4.5 | Falta `(double)` antes de dividir: entre dos `int`, la división es entera |
| Las medias salen con coma (`4,5`) | Se ha escrito con `%.1f`: se pasa como texto, `"" + Calculos.redondear(media)`, con `%5s` |
| Las notas al azar no coinciden con las del paso 6 | La semilla no es 2627, o el `Random` se crea dentro de `crearAlAzar` en lugar de una vez en `main` |
| Las tildes salen mal | La terminal no está en UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). En la terminal de Ubuntu, y en la de VS Code conectada a WSL (*Windows Subsystem for Linux*), se ven bien |
| `unzip: cannot find or open …/Downloads/valora-java-plantilla.zip` | `<tu-usuario>` no es el nombre de tu carpeta de `C:\Users`, o el zip no está en *Descargas*. Con `ls /mnt/c/Users/` se ven los usuarios de Windows |

---

## Lista final de comprobaciones

Son los doce casos de prueba del [paso 7](#paso-7--probar-el-programa), hechos en orden y sin cerrar el programa, con el programa terminado:

| Nº | Comprobación | Hecho |
|---|---|---|
| 1 | Con `2` y sin valoraciones, sale «Aún no hay valoraciones.» |  |
| 2 | Con `9` y con `hola`, sale «Opción no válida: elige una del menú.» y el menú otra vez |  |
| 3 | Con las notas `siete`, `0` y `6`, sale «Escribe un número del 1 al 5.» y vuelve a preguntar |  |
| 4 | Con `4`, `3` y `5`, sale «Valoración guardada (1 en total).» |  |
| 5 | Con `5`, `1` y `5`, sale «Valoración guardada (2 en total).» |  |
| 6 | Con `2`, la tabla sale alineada, con 33.3% en las tres categorías, las medias 4.5, 2.0 y 5.0, sus estrellas, las notas con comas y Global `****-` 3.8 |  |
| 7 | Con los pesos `0` y `11`, sale «Escribe un número del 1 al 10.»; con `3`, `1` y `1`, «Pesos guardados.» |  |
| 8 | Con `2`, la tabla da 60.0%, 20.0% y 20.0% y Global 4.1 |  |
| 9 | Con `4`, sale «Mejor valoración: nº 2 de 2» y «Global: 4.2 ****-» |  |
| 10 | Con `5`, sale «10 valoraciones creadas al azar (12 en total).» |  |
| 11 | Con `5` dos veces más y `1`, salen 22 y 30 en total y «No caben más valoraciones: el máximo es 30.» |  |
| 12 | Con `0`, sale «Hasta pronto. Las valoraciones y los pesos no se guardan al salir.» y el programa termina |  |

---

## Calificación

No se entrega ningún archivo: el proyecto se califica en el ordenador de cada estudiante, al terminarlo.

- **Qué se comprueba:** el programa terminado, en `~/dam/prog/valora-java`: se compila, se ejecuta y se hacen los doce casos de la [lista final](#lista-final-de-comprobaciones) (la mitad de la nota de la A2).
- **Cuándo:** en la semana 13 del [plan](../../README.md#plan-semanal).
- **Preguntas:** después, se responden por escrito 4 preguntas sobre el diseño del programa (la otra mitad de la nota). Tratan de la matriz de notas y `total`, el paso de arrays y de `int` a los métodos, el reparto en tres clases y la media ponderada.
