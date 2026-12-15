# PROG · Proyecto guiado · valora

**Para descargar:**

- La [plantilla](valora-plantilla.zip): la carpeta `valora`, con `src/dam` vacía y, en `pasos/`, el código de cada semana tal como queda al terminarla (ver [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)).
- El [proyecto terminado](valora-terminado.zip), para compararlo con el propio al final: es el código de la semana 12.
- El terminado también se descomprime en una carpeta `valora`. Para no pisar la propia, va aparte: `unzip /mnt/c/Users/<tu-usuario>/Downloads/valora-terminado.zip -d ~/dam/prog/terminado`. `<tu-usuario>` es el nombre de tu usuario de Windows, el de tu carpeta en `C:\Users` (la que tiene la carpeta *Descargas*, `Downloads`), y se escribe sin `<` ni `>`: por ejemplo, `/mnt/c/Users/ana/Downloads/valora-terminado.zip`.

Ninguno de los dos zips trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

**valora** es el proyecto de la 1ª evaluación: un programa en Java, con un menú en la terminal, que recoge valoraciones anónimas de un módulo. Cada persona da una nota del 1 al 5 a tres aspectos: el **docente**, los **materiales** y las **clases**. El programa muestra un resumen con las medias, las estrellas (`****-` son 4 de 5) y una valoración **global** en la que cada aspecto cuenta según su **peso**.

Se presenta entero en la semana 1, con lo que tiene que hacer y sus requisitos, y **se construye semana a semana**: cada semana, después de las actividades de su tema, se añade al proyecto lo que ese tema permite hacer. En la semana 2, con los tipos y la consola, lee una valoración y calcula su media; en la 3, con `if` y `switch`, comprueba las notas y pone las estrellas; en la 4, con los bucles, tiene un menú que se repite; y así hasta la semana 12, en la que importa valoraciones validadas con expresiones regulares. En la semana 13 se prueba entero.

Cada semana dice **qué se consigue**, **lo que hay que saber** (con el enlace a los apuntes y a la actividad de ese tema) y **qué hay que hacer**, y termina con **Comprueba que…**, con la salida exacta que tiene que dar el programa. La **Solución de la semana** está en un desplegable, para compararla con la propia **después** de intentarlo.

- El examen parcial **P1** pregunta por lo hecho en el proyecto hasta la semana 6; el **P2**, por todo.
- La prueba práctica del examen final es una ampliación de valora: algo nuevo, sin solución previa, sobre este mismo código.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada semana («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Qué hay que construir](#parte-1--qué-hay-que-construir)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Los requisitos](#2-los-requisitos)
  - [3. Cómo crece, semana a semana](#3-cómo-crece-semana-a-semana)
- [Parte 2 · Semana a semana](#parte-2--semana-a-semana)
  - [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)
  - [Semana 1 · Crear el proyecto](#semana-1--crear-el-proyecto)
  - [Semana 2 · Una valoración y su media](#semana-2--una-valoración-y-su-media)
  - [Semana 3 · Comprobar las notas y poner las estrellas](#semana-3--comprobar-las-notas-y-poner-las-estrellas)
  - [Semana 4 · El menú y muchas valoraciones](#semana-4--el-menú-y-muchas-valoraciones)
  - [Semana 5 · Que no se rompa con letras](#semana-5--que-no-se-rompa-con-letras)
  - [Semana 6 · Una excepción propia, una aserción y la documentación](#semana-6--una-excepción-propia-una-aserción-y-la-documentación)
  - [Semana 8 · Repartir el programa en métodos](#semana-8--repartir-el-programa-en-métodos)
  - [Semana 9 · Los pesos, una sobrecarga y las estrellas recursivas](#semana-9--los-pesos-una-sobrecarga-y-las-estrellas-recursivas)
  - [Semana 10 · Las notas en una matriz](#semana-10--las-notas-en-una-matriz)
  - [Semana 11 · Buscar, ordenar y exportar](#semana-11--buscar-ordenar-y-exportar)
  - [Semana 12 · Importar con expresiones regulares](#semana-12--importar-con-expresiones-regulares)
  - [Semana 13 · Probar el programa](#semana-13--probar-el-programa)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Calificación](#calificación)

---

# Parte 1 · Qué hay que construir

## 1. Qué hace el programa

Así se usa al terminar, en la terminal. Lo que se escribe va detrás de cada `:` y termina con **Intro**. El menú sale antes de cada `Opción:`; aquí se muestra entero solo la primera vez:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
4. Ver la mejor valoración
5. Crear 10 valoraciones al azar
6. Ver las globales ordenadas
7. Exportar en CSV
8. Importar desde CSV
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

Opción: 6

Globales, de mayor a menor: 4.2, 4.0

Opción: 7

Valoraciones en CSV (docente;materiales;clases):
4;3;5
5;1;5

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

## 2. Los requisitos

| Nº | Requisito | Semana |
|---|---|---|
| R1 | El programa es el proyecto `valora`, con sus clases en el paquete `dam`, y se compila y se ejecuta desde la terminal. | 1 |
| R2 | **Nueva valoración:** pide una nota del 1 al 5 para docente, materiales y clases. Si lo escrito no es un número del 1 al 5, avisa y vuelve a preguntar. Al terminar, dice cuántas valoraciones hay. | 2 a 6 |
| R3 | Las **estrellas** son 5 caracteres: un `*` por cada estrella y un `-` por cada una que falta. Son la media redondeada a un entero: 4.5 da `*****` y 3.8, `****-`. | 3 |
| R4 | Un **menú** que vuelve a salir después de cada opción, hasta elegir 0. Si se elige una opción que no existe, o se escribe algo que no es un número, dice «Opción no válida: elige una del menú.». | 4 y 5 |
| R5 | **Ver el resumen:** el número de valoraciones y, para cada categoría, su media con un decimal y sus estrellas, y la **global**: la media ponderada de las tres medias, con sus estrellas. Si aún no hay ninguna valoración, dice «Aún no hay valoraciones.». | 4 a 10 |
| R6 | Una nota fuera del rango se avisa con una **excepción propia**, y el código está **documentado con Javadoc**. | 6 |
| R7 | **Cambiar los pesos:** muestra el peso de ahora de cada categoría y pide uno nuevo, del 1 al 10, para cada una, con la misma validación que las notas. Al empezar, los tres pesos valen 1. | 9 |
| R8 | El resumen es una **tabla** con las columnas alineadas y una línea de `=` debajo de la cabecera: para cada categoría, su peso en porcentaje, sus estrellas, su media y **todas sus notas** separadas por comas. Caben como máximo **30 valoraciones**; si se intenta una más, avisa. | 10 |
| R9 | **Ver la mejor valoración** (la de global más alta; si hay empate, la primera), **crear 10 valoraciones al azar** (si no caben las 10, las que quepan), **ver las globales ordenadas** de mayor a menor y **exportar en CSV**: una valoración por línea, con las notas separadas por `;`. | 11 |
| R10 | **Importar desde CSV:** lee líneas como `4;3;5` hasta una línea vacía, sin tener en cuenta los espacios. Las válidas se guardan; de cada línea no válida dice su número y cómo era. | 12 |
| R11 | Las valoraciones son **anónimas** (solo tres notas) y se guardan **en memoria**, igual que los pesos: al salir, se pierden, y el programa lo dice. | 1 a 12 |

Cada respuesta del programa queda separada del menú por una línea en blanco, por arriba y por abajo, para que se lea bien.

## 3. Cómo crece, semana a semana

| Semana | Temas de la semana | Lo que se añade a valora |
|---|---|---|
| 1 | Cómo se organiza un programa; paquetes; compilar y ejecutar | El proyecto, con el paquete `dam` y la clase `Principal`, que escribe el título |
| 2 | Tipos, constantes, operadores, conversiones, consola, comentarios | Lee una valoración, calcula su media y la escribe en columnas |
| 3 | `if` y `switch` | Comprueba que las notas van del 1 al 5 y pone las estrellas |
| 4 | Bucles y saltos | El menú que se repite, las notas preguntadas hasta que valen y el resumen de muchas valoraciones |
| 5 | Capturar excepciones; probar | No se rompe si se escriben letras |
| 6 | Lanzar y crear excepciones; aserciones; depurar; Javadoc | La excepción `FueraDeRangoException`, una aserción, la documentación y el depurador |
| 7 | Examen parcial P1 | — |
| 8 | Métodos: parámetros, retorno, paso por valor y ámbito | El programa repartido en tres clases: `Principal`, `Menu` y `Calculos` |
| 9 | Sobrecarga y recursividad | Los pesos, con `leerEntero` sobrecargado, y las estrellas con un método recursivo |
| 10 | Arrays y matrices | Las notas en una matriz y los pesos en un array: la tabla del resumen, con todas las notas |
| 11 | Cadenas, CSV, ordenar y buscar | La mejor valoración, valoraciones al azar, las globales ordenadas y exportar en CSV |
| 12 | Expresiones regulares | Importar valoraciones en CSV, validadas con una expresión regular |
| 13 | Repaso y examen parcial P2 | Probar el programa con una tabla de casos de prueba |

---

# Parte 2 · Semana a semana

Cada semana deja un programa que compila y se ejecuta. Intenta cada semana con lo que dicen **Lo que hay que saber** y **Qué hay que hacer**; cuando la salida coincida con la de **Comprueba que…**, compara tu código con la **Solución de la semana**. No pases a la siguiente hasta que se cumpla.

## Cómo se trabaja con la plantilla

La [plantilla](valora-plantilla.zip) es la carpeta `valora`, con esto:

```
valora
├── src
│   └── dam                 vacía: los archivos se crean desde la semana 1
└── pasos
    ├── semana01            los archivos tal como quedan al terminar la semana 1
    ├── semana02            … la semana 2
    ├── …
    └── semana12            … la semana 12: el programa terminado
```

- La plantilla se descomprime en `~/dam/prog/`, en la semana 1.
- `pasos/semanaNN/` tiene **todos los archivos, completos, tal como quedan al terminar esa semana**, en la misma estructura que el proyecto (`pasos/semanaNN/src/dam/…`). Para comparar un archivo propio con el de la plantilla, se seleccionan los dos en el Explorador de VS Code (`Ctrl` + clic) y, con el botón derecho, **Compare Selected**.
- **Cada semana parte de cómo quedó la anterior.** Para retomarlo en otra semana (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), se copian los archivos de la semana anterior a `src/dam/`, en lugar de los que había. Por ejemplo, para seguir en la semana 9 se parte de la 8:

  ```bash
  cd ~/dam/prog/valora
  rm -f src/dam/*.java
  cp pasos/semana08/src/dam/*.java src/dam/
  ```

- El programa se compila y se ejecuta siempre desde la carpeta `valora`, con `javac -d bin src/dam/*.java` y `java -cp bin dam.Principal`. Desde la semana 6 se ejecuta con `-ea`, para que se comprueben las aserciones: `java -ea -cp bin dam.Principal`. Los archivos de `pasos/` no se compilan: solo se leen y se copian.

## Semana 1 · Crear el proyecto

**Qué se consigue.** El proyecto `valora`, con la clase `Principal` en el paquete `dam`, compilado con `javac` y ejecutado con `java`.

**Lo que hay que saber.**

- Es lo de la actividad [A11 · Paquetes y compilación](../../UD1-fundamentos-de-java/actividades/A11-paquetes-y-compilacion.md): la primera línea del archivo es `package dam;`, el archivo va en la carpeta `src/dam`, y la clase se ejecuta con su nombre completo, `dam.Principal`. Repasa [UD1, apartado 1](../../UD1-fundamentos-de-java/apuntes.md#1-cómo-se-organiza-un-programa-en-java) y [«Paquetes, carpetas y compilación»](../../UD1-fundamentos-de-java/apuntes.md#paquetes-carpetas-y-compilación).
- `javac -d bin` deja el *bytecode* (los `.class`) en la carpeta `bin`, y `java -cp bin` lo busca allí.

**Qué hay que hacer.**

1. En la terminal de Ubuntu, descomprime la plantilla en `~/dam/prog/` y abre VS Code en la carpeta del proyecto:

   ```bash
   mkdir -p ~/dam/prog
   cd ~/dam/prog
   unzip /mnt/c/Users/<tu-usuario>/Downloads/valora-plantilla.zip
   cd ~/dam/prog/valora
   code .
   ```

2. En `src/dam`, crea `Principal.java` con la clase pública `Principal` y su `main`, que escribe dos líneas: `=== valora ===` y «Valoraciones anónimas de docente, materiales y clases.».
3. Compila y ejecuta desde la carpeta del proyecto:

   ```bash
   javac -d bin src/dam/*.java
   java -cp bin dam.Principal
   ```

**Comprueba que…** `javac` no muestra nada, en `bin/dam` está `Principal.class` y sale:

```
=== valora ===
Valoraciones anónimas de docente, materiales y clases.
```

<details><summary>Solución de la semana 1</summary>

`Principal.java`:

```java
package dam;

public class Principal {

    public static void main(String[] args) {
        System.out.println("=== valora ===");
        System.out.println("Valoraciones anónimas de docente, materiales y clases.");
    }
}
```

</details>

## Semana 2 · Una valoración y su media

**Qué se consigue.** El programa lee las tres notas de una valoración, calcula su media con un decimal y las escribe en columnas.

**Lo que hay que saber.**

- Las **constantes** van dentro de la clase y fuera de `main`, con `static final`, en mayúsculas: `static final int NOTA_MAXIMA = 5;`. Repasa [UD1, apartado 3](../../UD1-fundamentos-de-java/apuntes.md#3-tipos-variables-y-constantes).
- `teclado.nextLine()` lee una línea, y `Integer.parseInt` la convierte en `int`. Repasa [UD1, apartado 6](../../UD1-fundamentos-de-java/apuntes.md#6-entrada-y-salida-por-consola) y la actividad [A12 · Tipos, operadores y consola](../../UD1-fundamentos-de-java/actividades/A12-tipos-operadores-y-consola.md).
- Entre dos `int`, `/` es la división entera: `11 / 3` da `3`. Con `(double)` delante, la división tiene decimales: `(double) 11 / 3` da `3.666…`. Repasa [UD1, apartado 5](../../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo) y la actividad [A13 · Conversiones y formatos](../../UD1-fundamentos-de-java/actividades/A13-conversiones-y-formatos.md).
- Para redondear a un decimal: `Math.round(media * 10) / 10.0`. `3.666…` × 10 es `36.66…`, `Math.round` da `37`, y entre `10.0` queda `3.7`. Repasa [UD1, apartado 7](../../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string).
- `printf("%-12s %d%n", "Docente", docente)` escribe el texto en 12 columnas, pegado a la izquierda, y después el número. Repasa [«Salida con formato»](../../UD1-fundamentos-de-java/apuntes.md#salida-con-formato-anchos-y-alineación).
- Los comentarios (`//` y `/* … */`) explican **para qué** es cada parte, no repiten el código. Repasa [«Comentarios»](../../UD1-fundamentos-de-java/apuntes.md#comentarios).

**Qué hay que hacer.** En `Principal.java`:

1. Dos constantes: `NOTA_MAXIMA`, que vale 5, y `CATEGORIAS`, que vale 3. Encima de la clase, un comentario `/* … */` que diga qué es valora.
2. En `main`, crea un `Scanner`, escribe el título y pide las tres notas con su pregunta, `Docente (1-5): `, sin saltar de línea. Usa `NOTA_MAXIMA` para el 5.
3. Calcula la media de las tres notas con decimales, redondéala a un decimal y escribe una línea en blanco, las tres notas en columnas y la media.

**Comprueba que…** con las notas 4, 3 y 4 sale:

```
=== valora ===
Docente (1-5): 4
Materiales (1-5): 3
Clases (1-5): 4

Docente      4
Materiales   3
Clases       4
Media: 3.7
```

<details><summary>Solución de la semana 2</summary>

`Principal.java`:

```java
package dam;

import java.util.Scanner;

/*
 * valora: valoraciones anónimas de un módulo.
 * Cada persona pone una nota del 1 al 5 al docente, a los materiales y a las clases.
 */
public class Principal {

    // Las notas van del 1 al 5
    static final int NOTA_MAXIMA = 5;

    // Cuántas categorías se valoran: docente, materiales y clases
    static final int CATEGORIAS = 3;

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        System.out.println("=== valora ===");

        // Cada nota se lee como texto y se convierte en int
        System.out.print("Docente (1-" + NOTA_MAXIMA + "): ");
        int docente = Integer.parseInt(teclado.nextLine());
        System.out.print("Materiales (1-" + NOTA_MAXIMA + "): ");
        int materiales = Integer.parseInt(teclado.nextLine());
        System.out.print("Clases (1-" + NOTA_MAXIMA + "): ");
        int clases = Integer.parseInt(teclado.nextLine());

        // (double) evita la división entera: 11 / 3 da 3, pero (double) 11 / 3 da 3.666…
        double media = (double) (docente + materiales + clases) / CATEGORIAS;
        // A un decimal: 3.666… → 36.66… → 37 → 3.7
        double redondeada = Math.round(media * 10) / 10.0;

        System.out.println();
        System.out.printf("%-12s %d%n", "Docente", docente);
        System.out.printf("%-12s %d%n", "Materiales", materiales);
        System.out.printf("%-12s %d%n", "Clases", clases);
        System.out.println("Media: " + redondeada);
    }
}
```

</details>

## Semana 3 · Comprobar las notas y poner las estrellas

**Qué se consigue.** Si alguna nota se sale del 1 al 5, el programa lo dice y no calcula nada. Si todas valen, escribe la media con sus estrellas.

**Lo que hay que saber.**

- Es lo de la actividad [A21 · Decidir con `if` y `switch`](../../UD2-control-de-flujo-y-excepciones/actividades/A21-seleccion.md). «Fuera del 1 al 5» es `nota < 1 || nota > NOTA_MAXIMA`, y con tres notas se juntan con `||`: basta con que una esté fuera. Repasa [UD2, apartado 1](../../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch) y [«Condiciones compuestas»](../../UD2-control-de-flujo-y-excepciones/apuntes.md#condiciones-compuestas).
- Las estrellas son la media redondeada a un entero: `(int) Math.round(redondeada)`. `Math.round` devuelve un `long`, y `(int)` lo convierte en `int`. 3.7 da 4.
- Con ese entero, un `switch` con flechas elige el texto: `case 4 -> estrellas = "****-";`. Repasa [UD2, apartado 1](../../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch).

**Qué hay que hacer.** En `main`, después de leer las tres notas y de la línea en blanco:

1. Un `if`: si alguna nota se sale del 1 al 5, escribe «Las notas tienen que ser del 1 al 5.».
2. En el `else`, lo de la semana 2 (la media y las columnas) y, antes de escribir, las estrellas: el entero más cercano a la media y un `switch` que da `*----`, `**---`, `***--`, `****-` o `*****`. La última línea es `Media: 3.7 ****-`.

**Comprueba que…** con las notas 4, 3 y 4 sale:

```
=== valora ===
Docente (1-5): 4
Materiales (1-5): 3
Clases (1-5): 4

Docente      4
Materiales   3
Clases       4
Media: 3.7 ****-
```

y con 4, 7 y 4:

```
=== valora ===
Docente (1-5): 4
Materiales (1-5): 7
Clases (1-5): 4

Las notas tienen que ser del 1 al 5.
```

<details><summary>Solución de la semana 3</summary>

`Principal.java`:

```java
package dam;

import java.util.Scanner;

/*
 * valora: valoraciones anónimas de un módulo.
 * Cada persona pone una nota del 1 al 5 al docente, a los materiales y a las clases.
 */
public class Principal {

    // Las notas van del 1 al 5
    static final int NOTA_MAXIMA = 5;

    // Cuántas categorías se valoran: docente, materiales y clases
    static final int CATEGORIAS = 3;

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        System.out.println("=== valora ===");

        // Cada nota se lee como texto y se convierte en int
        System.out.print("Docente (1-" + NOTA_MAXIMA + "): ");
        int docente = Integer.parseInt(teclado.nextLine());
        System.out.print("Materiales (1-" + NOTA_MAXIMA + "): ");
        int materiales = Integer.parseInt(teclado.nextLine());
        System.out.print("Clases (1-" + NOTA_MAXIMA + "): ");
        int clases = Integer.parseInt(teclado.nextLine());

        System.out.println();
        // Si alguna nota se sale del 1 al 5, no se calcula nada
        if (docente < 1 || docente > NOTA_MAXIMA
                || materiales < 1 || materiales > NOTA_MAXIMA
                || clases < 1 || clases > NOTA_MAXIMA) {
            System.out.println("Las notas tienen que ser del 1 al " + NOTA_MAXIMA + ".");
        } else {
            // (double) evita la división entera: 11 / 3 da 3, pero (double) 11 / 3 da 3.666…
            double media = (double) (docente + materiales + clases) / CATEGORIAS;
            // A un decimal: 3.666… → 36.66… → 37 → 3.7
            double redondeada = Math.round(media * 10) / 10.0;

            // Las estrellas son la media redondeada a un entero: 3.7 → 4 → "****-"
            int llenas = (int) Math.round(redondeada);   // Math.round devuelve un long
            String estrellas = "";
            switch (llenas) {
                case 1 -> estrellas = "*----";
                case 2 -> estrellas = "**---";
                case 3 -> estrellas = "***--";
                case 4 -> estrellas = "****-";
                case 5 -> estrellas = "*****";
            }

            System.out.printf("%-12s %d%n", "Docente", docente);
            System.out.printf("%-12s %d%n", "Materiales", materiales);
            System.out.printf("%-12s %d%n", "Clases", clases);
            System.out.println("Media: " + redondeada + " " + estrellas);
        }
    }
}
```

</details>

## Semana 4 · El menú y muchas valoraciones

**Qué se consigue.** Un menú que se repite hasta elegir 0: la opción 1 añade una valoración, preguntando cada nota hasta que vale, y la opción 2 muestra el resumen de todas las que hay.

**Lo que hay que saber.**

- Es lo de la actividad [A22 · Repetir: bucles y saltos](../../UD2-control-de-flujo-y-excepciones/actividades/A22-bucles-y-saltos.md). Un menú se muestra al menos una vez: por eso es un `do-while`, que se repite mientras la opción no sea 0. Repasa [UD2, apartado 2](../../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for).
- La variable `opcion` se declara **antes** del `do`: si se declarara dentro, el `while (opcion != 0)` no la vería.
- Para preguntar una nota hasta que valga: un `while (true)` que termina con `break` en cuanto la nota está en su rango. Si no lo está, avisa y vuelve a preguntar. Repasa [UD2, apartado 3](../../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return).
- No hace falta guardar cada nota: para las medias basta con la **suma** de cada categoría y el **número** de valoraciones. Son acumuladores y un contador: se declaran fuera del bucle, a 0, y crecen dentro. Repasa [«Contadores, acumuladores y centinela»](../../UD2-control-de-flujo-y-excepciones/apuntes.md#contadores-acumuladores-y-centinela).
- Las estrellas, ahora con un bucle: un `for` de 1 a 5 que añade `*` si la estrella está llena y `-` si no. Sirve para cualquier número de estrellas, sin un `case` para cada una.
- Si aún no hay valoraciones, la media dividiría entre 0: por eso el resumen pregunta antes si `total == 0`.

**Qué hay que hacer.** En `Principal.java`, que ahora repite un menú:

1. Una constante más, `ESTRELLAS`, que vale 5.
2. En `main`, las sumas de las tres categorías y `total`, a 0, y un `do-while` con el menú: una línea en blanco, el título, `1. Nueva valoración`, `2. Ver el resumen`, `0. Salir` y `Opción: `. Lee la opción, escribe una línea en blanco y, con un `switch`:
   - **1**: pregunta cada nota con un `while (true)` hasta que vale (si no, «  Escribe un número del 1 al 5.»), las suma a su categoría, suma 1 a `total` y dice «Valoración guardada (1 en total).».
   - **2**: si no hay valoraciones, «Aún no hay valoraciones.». Si las hay, la media de cada categoría, la global (la media de las tres medias), las estrellas de la global con un `for` y el resumen.
   - **0**: «Hasta pronto. Las valoraciones no se guardan al salir.».
   - Cualquier otra: «Opción no válida: elige una del menú.».

**Comprueba que…** escribiendo esto sale:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
0. Salir
Opción: 2

Aún no hay valoraciones.

Opción: 1

Docente (1-5): 4
Materiales (1-5): 7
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
Docente      4.5
Materiales   2.0
Clases       5.0
Global       3.8 ****-

Opción: 9

Opción no válida: elige una del menú.

Opción: 0

Hasta pronto. Las valoraciones no se guardan al salir.
```

<details><summary>Solución de la semana 4</summary>

`Principal.java`:

```java
package dam;

import java.util.Scanner;

/*
 * valora: valoraciones anónimas de un módulo.
 * Cada persona pone una nota del 1 al 5 al docente, a los materiales y a las clases.
 * Las valoraciones se guardan en memoria: al salir del programa, se pierden.
 */
public class Principal {

    // Las notas van del 1 al 5
    static final int NOTA_MAXIMA = 5;

    // Cuántas categorías se valoran: docente, materiales y clases
    static final int CATEGORIAS = 3;

    // Cuántas estrellas tiene la escala: una por cada nota
    static final int ESTRELLAS = 5;

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // No se guarda cada nota: solo la suma de cada categoría y cuántas valoraciones hay
        int sumaDocente = 0;
        int sumaMateriales = 0;
        int sumaClases = 0;
        int total = 0;

        int opcion;
        do {
            System.out.println();
            System.out.println("=== valora ===");
            System.out.println("1. Nueva valoración");
            System.out.println("2. Ver el resumen");
            System.out.println("0. Salir");
            System.out.print("Opción: ");
            opcion = Integer.parseInt(teclado.nextLine());
            System.out.println();

            switch (opcion) {
                case 1 -> {
                    int docente;
                    while (true) {
                        System.out.print("Docente (1-" + NOTA_MAXIMA + "): ");
                        docente = Integer.parseInt(teclado.nextLine());
                        if (docente >= 1 && docente <= NOTA_MAXIMA) {
                            break;      // la nota vale: sale del while
                        }
                        System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
                    }
                    int materiales;
                    while (true) {
                        System.out.print("Materiales (1-" + NOTA_MAXIMA + "): ");
                        materiales = Integer.parseInt(teclado.nextLine());
                        if (materiales >= 1 && materiales <= NOTA_MAXIMA) {
                            break;      // la nota vale: sale del while
                        }
                        System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
                    }
                    int clases;
                    while (true) {
                        System.out.print("Clases (1-" + NOTA_MAXIMA + "): ");
                        clases = Integer.parseInt(teclado.nextLine());
                        if (clases >= 1 && clases <= NOTA_MAXIMA) {
                            break;      // la nota vale: sale del while
                        }
                        System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
                    }
                    sumaDocente += docente;
                    sumaMateriales += materiales;
                    sumaClases += clases;
                    total++;
                    System.out.println("Valoración guardada (" + total + " en total).");
                }
                case 2 -> {
                    if (total == 0) {
                        System.out.println("Aún no hay valoraciones.");
                    } else {
                        // La media de cada categoría: su suma entre las valoraciones
                        double mediaDocente = (double) sumaDocente / total;
                        double mediaMateriales = (double) sumaMateriales / total;
                        double mediaClases = (double) sumaClases / total;
                        // La global: la media de las tres medias
                        double global = (mediaDocente + mediaMateriales + mediaClases) / CATEGORIAS;
                        double globalRedondeada = Math.round(global * 10) / 10.0;

                        // Las estrellas, con un bucle: un * por cada estrella llena y un - por cada una que falta
                        int llenas = (int) Math.round(globalRedondeada);
                        String estrellas = "";
                        for (int estrella = 1; estrella <= ESTRELLAS; estrella++) {
                            if (estrella <= llenas) {
                                estrellas = estrellas + "*";
                            } else {
                                estrellas = estrellas + "-";
                            }
                        }

                        System.out.println("Valoraciones: " + total);
                        System.out.printf("%-12s %s%n", "Docente", Math.round(mediaDocente * 10) / 10.0);
                        System.out.printf("%-12s %s%n", "Materiales", Math.round(mediaMateriales * 10) / 10.0);
                        System.out.printf("%-12s %s%n", "Clases", Math.round(mediaClases * 10) / 10.0);
                        System.out.printf("%-12s %s %s%n", "Global", globalRedondeada, estrellas);
                    }
                }
                case 0 -> System.out.println("Hasta pronto. Las valoraciones no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
```

</details>

## Semana 5 · Que no se rompa con letras

**Qué se consigue.** Si se escriben letras en el menú o en una nota, el programa avisa y sigue, en lugar de terminar con un error.

**Lo que hay que saber.**

- Es lo de la actividad [A23 · Excepciones y pruebas](../../UD2-control-de-flujo-y-excepciones/actividades/A23-excepciones-y-pruebas.md). `Integer.parseInt("hola")` lanza `NumberFormatException`: sin `try-catch`, el programa termina. Repasa [UD2, apartado 4](../../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch) y [«Leer un número hasta que sea válido»](../../UD2-control-de-flujo-y-excepciones/apuntes.md#leer-un-número-hasta-que-sea-válido).
- En el menú, el `catch` da a la opción un valor que no está en el menú, `-1`: así va al `default`.
- En una nota, el `catch` no hace nada: después del `try-catch` viene el aviso, el mismo que para una nota fuera del rango.

**Qué hay que hacer.**

1. Mete la lectura de la opción en un `try-catch`: si no es un número, la opción vale `-1`.
2. Mete la lectura de cada nota en un `try-catch` dentro de su `while (true)`: el `break` va dentro del `try`, y el aviso, después del `try-catch`.
3. Prueba con letras en el menú y en una nota.

**Comprueba que…** escribiendo esto sale:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
0. Salir
Opción: hola

Opción no válida: elige una del menú.

Opción: 1

Docente (1-5): 4
Materiales (1-5): cuatro
  Escribe un número del 1 al 5.
Materiales (1-5): 3
Clases (1-5): 5
Valoración guardada (1 en total).

Opción: 2

Valoraciones: 1
Docente      4.0
Materiales   3.0
Clases       5.0
Global       4.0 ****-

Opción: 0

Hasta pronto. Las valoraciones no se guardan al salir.
```

<details><summary>Solución de la semana 5</summary>

`Principal.java`:

```java
package dam;

import java.util.Scanner;

/*
 * valora: valoraciones anónimas de un módulo.
 * Cada persona pone una nota del 1 al 5 al docente, a los materiales y a las clases.
 * Las valoraciones se guardan en memoria: al salir del programa, se pierden.
 */
public class Principal {

    // Las notas van del 1 al 5
    static final int NOTA_MAXIMA = 5;

    // Cuántas categorías se valoran: docente, materiales y clases
    static final int CATEGORIAS = 3;

    // Cuántas estrellas tiene la escala: una por cada nota
    static final int ESTRELLAS = 5;

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // No se guarda cada nota: solo la suma de cada categoría y cuántas valoraciones hay
        int sumaDocente = 0;
        int sumaMateriales = 0;
        int sumaClases = 0;
        int total = 0;

        int opcion;
        do {
            System.out.println();
            System.out.println("=== valora ===");
            System.out.println("1. Nueva valoración");
            System.out.println("2. Ver el resumen");
            System.out.println("0. Salir");
            System.out.print("Opción: ");
            try {
                opcion = Integer.parseInt(teclado.nextLine());
            } catch (NumberFormatException e) {
                opcion = -1;    // no es un número: va al default
            }
            System.out.println();

            switch (opcion) {
                case 1 -> {
                    int docente;
                    while (true) {
                        System.out.print("Docente (1-" + NOTA_MAXIMA + "): ");
                        try {
                            docente = Integer.parseInt(teclado.nextLine());
                            if (docente >= 1 && docente <= NOTA_MAXIMA) {
                                break;      // la nota vale: sale del while
                            }
                        } catch (NumberFormatException e) {
                            // no es un número: se avisa igual que si estuviera fuera del rango
                        }
                        System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
                    }
                    int materiales;
                    while (true) {
                        System.out.print("Materiales (1-" + NOTA_MAXIMA + "): ");
                        try {
                            materiales = Integer.parseInt(teclado.nextLine());
                            if (materiales >= 1 && materiales <= NOTA_MAXIMA) {
                                break;      // la nota vale: sale del while
                            }
                        } catch (NumberFormatException e) {
                            // no es un número: se avisa igual que si estuviera fuera del rango
                        }
                        System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
                    }
                    int clases;
                    while (true) {
                        System.out.print("Clases (1-" + NOTA_MAXIMA + "): ");
                        try {
                            clases = Integer.parseInt(teclado.nextLine());
                            if (clases >= 1 && clases <= NOTA_MAXIMA) {
                                break;      // la nota vale: sale del while
                            }
                        } catch (NumberFormatException e) {
                            // no es un número: se avisa igual que si estuviera fuera del rango
                        }
                        System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
                    }
                    sumaDocente += docente;
                    sumaMateriales += materiales;
                    sumaClases += clases;
                    total++;
                    System.out.println("Valoración guardada (" + total + " en total).");
                }
                case 2 -> {
                    if (total == 0) {
                        System.out.println("Aún no hay valoraciones.");
                    } else {
                        // La media de cada categoría: su suma entre las valoraciones
                        double mediaDocente = (double) sumaDocente / total;
                        double mediaMateriales = (double) sumaMateriales / total;
                        double mediaClases = (double) sumaClases / total;
                        // La global: la media de las tres medias
                        double global = (mediaDocente + mediaMateriales + mediaClases) / CATEGORIAS;
                        double globalRedondeada = Math.round(global * 10) / 10.0;

                        // Las estrellas, con un bucle: un * por cada estrella llena y un - por cada una que falta
                        int llenas = (int) Math.round(globalRedondeada);
                        String estrellas = "";
                        for (int estrella = 1; estrella <= ESTRELLAS; estrella++) {
                            if (estrella <= llenas) {
                                estrellas = estrellas + "*";
                            } else {
                                estrellas = estrellas + "-";
                            }
                        }

                        System.out.println("Valoraciones: " + total);
                        System.out.printf("%-12s %s%n", "Docente", Math.round(mediaDocente * 10) / 10.0);
                        System.out.printf("%-12s %s%n", "Materiales", Math.round(mediaMateriales * 10) / 10.0);
                        System.out.printf("%-12s %s%n", "Clases", Math.round(mediaClases * 10) / 10.0);
                        System.out.printf("%-12s %s %s%n", "Global", globalRedondeada, estrellas);
                    }
                }
                case 0 -> System.out.println("Hasta pronto. Las valoraciones no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
```

</details>

## Semana 6 · Una excepción propia, una aserción y la documentación

**Qué se consigue.** Una nota fuera del rango se avisa con una excepción propia, `FueraDeRangoException`, que dice qué número no vale. El resumen comprueba con una aserción lo que da por supuesto, el código está documentado con Javadoc y se recorre con el depurador.

**Lo que hay que saber.**

- Es lo de las actividades [A24 · Lanzar y crear excepciones; aserciones](../../UD2-control-de-flujo-y-excepciones/actividades/A24-lanzar-y-crear-excepciones.md) y [A25 · Depurar y documentar](../../UD2-control-de-flujo-y-excepciones/actividades/A25-depurar-y-documentar.md). Repasa [UD2, apartado 6](../../UD2-control-de-flujo-y-excepciones/apuntes.md#6-lanzar-y-crear-excepciones-aserciones) y los [apuntes de depurar y documentar](../../UD2-control-de-flujo-y-excepciones/apuntes-depurar-y-documentar.md).
- `throw new FueraDeRangoException("…")` lanza la excepción con su mensaje; el `catch` que la recoge lo saca con `e.getMessage()`. Un `try` puede tener varios `catch`, uno por cada tipo de excepción.
- `FueraDeRangoException` va en su archivo, en el paquete `dam`, y hereda de `Exception`. Su constructor recibe el mensaje y se lo pasa a `Exception` con `super(mensaje)`.
- `assert condición : "mensaje";` comprueba algo que tiene que ser verdad si el programa está bien: con notas del 1 al 5, la global también está entre 1 y 5. Si no lo está, el programa termina con un `AssertionError`. Las aserciones solo se comprueban al ejecutar con `java -ea`.
- Los comentarios `/** … */` delante de una clase o de un método son su **documentación**: `javadoc` la convierte en páginas web.

**Qué hay que hacer.**

1. Crea `src/dam/FueraDeRangoException.java` con la clase pública `FueraDeRangoException`, que hereda de `Exception`, con un constructor que recibe el mensaje.
2. En la lectura de cada nota: dentro del `try`, si la nota está fuera del rango, lanza la excepción con el mensaje «7 no vale: la nota va del 1 al 5.» (con la nota escrita). Detrás, el `break`. Dos `catch`: el de `NumberFormatException` avisa con «  Escribe un número del 1 al 5.», y el de `FueraDeRangoException`, con dos espacios y el mensaje.
3. En el resumen, después de calcular la global, la aserción de que está entre 1 y `NOTA_MAXIMA`.
4. Cambia el comentario de la clase por uno de Javadoc, `/** … */`, y añade otro a `main`, con `@param args no se usan`. Genera la documentación y ábrela en el navegador:

   ```bash
   javadoc -d doc src/dam/*.java
   explorer.exe doc
   ```

   En la carpeta que se abre, `index.html`.
5. Con el depurador de VS Code, como en A25: un punto de ruptura en la línea que suma la nota de Docente. Añade dos valoraciones y mira, cada vez que se para, cómo cambian `sumaDocente` y `total`.
6. Compila y ejecuta con `-ea`:

   ```bash
   javac -d bin src/dam/*.java
   java -ea -cp bin dam.Principal
   ```

**Comprueba que…** escribiendo esto sale:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
0. Salir
Opción: 1

Docente (1-5): 4
Materiales (1-5): siete
  Escribe un número del 1 al 5.
Materiales (1-5): 7
  7 no vale: la nota va del 1 al 5.
Materiales (1-5): 3
Clases (1-5): 5
Valoración guardada (1 en total).

Opción: 2

Valoraciones: 1
Docente      4.0
Materiales   3.0
Clases       5.0
Global       4.0 ****-

Opción: 0

Hasta pronto. Las valoraciones no se guardan al salir.
```

Y que la aserción se comprueba: cambia un momento la condición por `global > 5`, compila y ejecuta con `-ea`; al ver el resumen, el programa termina con `Exception in thread "main" java.lang.AssertionError: la global tiene que estar entre 1 y 5`. Sin `-ea`, no pasa nada. Vuelve a dejarla como estaba.

<details><summary>Solución de la semana 6</summary>

`FueraDeRangoException.java`:

```java
package dam;

/**
 * La excepción de valora para un número fuera de su rango:
 * por ejemplo, una nota 7, cuando las notas van del 1 al 5.
 */
public class FueraDeRangoException extends Exception {

    /**
     * Crea la excepción con el mensaje que explica lo que ha pasado.
     *
     * @param mensaje el texto que devuelve getMessage()
     */
    public FueraDeRangoException(String mensaje) {
        super(mensaje);
    }
}
```

`Principal.java`:

```java
package dam;

import java.util.Scanner;

/**
 * valora: valoraciones anónimas de un módulo, con un menú en la terminal.
 * Cada persona pone una nota del 1 al 5 al docente, a los materiales y a las clases.
 * Las valoraciones se guardan en memoria: al salir del programa, se pierden.
 */
public class Principal {

    // Las notas van del 1 al 5
    static final int NOTA_MAXIMA = 5;

    // Cuántas categorías se valoran: docente, materiales y clases
    static final int CATEGORIAS = 3;

    // Cuántas estrellas tiene la escala: una por cada nota
    static final int ESTRELLAS = 5;

    /**
     * Arranca valora: repite el menú hasta elegir 0.
     *
     * @param args no se usan
     */
    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // No se guarda cada nota: solo la suma de cada categoría y cuántas valoraciones hay
        int sumaDocente = 0;
        int sumaMateriales = 0;
        int sumaClases = 0;
        int total = 0;

        int opcion;
        do {
            System.out.println();
            System.out.println("=== valora ===");
            System.out.println("1. Nueva valoración");
            System.out.println("2. Ver el resumen");
            System.out.println("0. Salir");
            System.out.print("Opción: ");
            try {
                opcion = Integer.parseInt(teclado.nextLine());
            } catch (NumberFormatException e) {
                opcion = -1;    // no es un número: va al default
            }
            System.out.println();

            switch (opcion) {
                case 1 -> {
                    int docente;
                    while (true) {
                        System.out.print("Docente (1-" + NOTA_MAXIMA + "): ");
                        try {
                            docente = Integer.parseInt(teclado.nextLine());
                            if (docente < 1 || docente > NOTA_MAXIMA) {
                                throw new FueraDeRangoException(docente + " no vale: la nota va del 1 al " + NOTA_MAXIMA + ".");
                            }
                            break;          // la nota vale: sale del while
                        } catch (NumberFormatException e) {
                            System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
                        } catch (FueraDeRangoException e) {
                            System.out.println("  " + e.getMessage());
                        }
                    }
                    int materiales;
                    while (true) {
                        System.out.print("Materiales (1-" + NOTA_MAXIMA + "): ");
                        try {
                            materiales = Integer.parseInt(teclado.nextLine());
                            if (materiales < 1 || materiales > NOTA_MAXIMA) {
                                throw new FueraDeRangoException(materiales + " no vale: la nota va del 1 al " + NOTA_MAXIMA + ".");
                            }
                            break;          // la nota vale: sale del while
                        } catch (NumberFormatException e) {
                            System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
                        } catch (FueraDeRangoException e) {
                            System.out.println("  " + e.getMessage());
                        }
                    }
                    int clases;
                    while (true) {
                        System.out.print("Clases (1-" + NOTA_MAXIMA + "): ");
                        try {
                            clases = Integer.parseInt(teclado.nextLine());
                            if (clases < 1 || clases > NOTA_MAXIMA) {
                                throw new FueraDeRangoException(clases + " no vale: la nota va del 1 al " + NOTA_MAXIMA + ".");
                            }
                            break;          // la nota vale: sale del while
                        } catch (NumberFormatException e) {
                            System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
                        } catch (FueraDeRangoException e) {
                            System.out.println("  " + e.getMessage());
                        }
                    }
                    sumaDocente += docente;
                    sumaMateriales += materiales;
                    sumaClases += clases;
                    total++;
                    System.out.println("Valoración guardada (" + total + " en total).");
                }
                case 2 -> {
                    if (total == 0) {
                        System.out.println("Aún no hay valoraciones.");
                    } else {
                        // La media de cada categoría: su suma entre las valoraciones
                        double mediaDocente = (double) sumaDocente / total;
                        double mediaMateriales = (double) sumaMateriales / total;
                        double mediaClases = (double) sumaClases / total;
                        // La global: la media de las tres medias
                        double global = (mediaDocente + mediaMateriales + mediaClases) / CATEGORIAS;
                        double globalRedondeada = Math.round(global * 10) / 10.0;
                        // Lo que el programa da por supuesto: con notas del 1 al 5, la global también lo está
                        assert global >= 1 && global <= NOTA_MAXIMA : "la global tiene que estar entre 1 y " + NOTA_MAXIMA;

                        // Las estrellas, con un bucle: un * por cada estrella llena y un - por cada una que falta
                        int llenas = (int) Math.round(globalRedondeada);
                        String estrellas = "";
                        for (int estrella = 1; estrella <= ESTRELLAS; estrella++) {
                            if (estrella <= llenas) {
                                estrellas = estrellas + "*";
                            } else {
                                estrellas = estrellas + "-";
                            }
                        }

                        System.out.println("Valoraciones: " + total);
                        System.out.printf("%-12s %s%n", "Docente", Math.round(mediaDocente * 10) / 10.0);
                        System.out.printf("%-12s %s%n", "Materiales", Math.round(mediaMateriales * 10) / 10.0);
                        System.out.printf("%-12s %s%n", "Clases", Math.round(mediaClases * 10) / 10.0);
                        System.out.printf("%-12s %s %s%n", "Global", globalRedondeada, estrellas);
                    }
                }
                case 0 -> System.out.println("Hasta pronto. Las valoraciones no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
```

</details>

## Semana 8 · Repartir el programa en métodos

**Qué se consigue.** El mismo programa, repartido en tres clases. `Principal` solo tiene `main`; `Menu`, lo que se ve; y `Calculos`, las cuentas. La lectura de una nota está escrita una sola vez, en un método, en lugar de tres.

**Lo que hay que saber.**

- Es lo de la actividad [A31 · Métodos](../../UD3-funciones/actividades/A31-metodos.md). Un método con parámetros y `return` recibe datos y devuelve un resultado: `leerNota(teclado, "Docente")` pregunta y devuelve la nota. Repasa [UD3, apartado 1](../../UD3-funciones/apuntes.md#1-qué-es-una-función-método) y [apartado 2](../../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno).
- **Paso por valor:** un método recibe una copia de cada `int`, así que no puede cambiar `sumaDocente` ni `total` de `main`. Por eso `leerNota` **devuelve** la nota y es `main` quien la suma. Repasa [UD3, apartado 3](../../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito).
- Un método de otra clase se llama con el nombre de la clase delante: `Menu.leerNota(…)`, `Calculos.media(…)`. Como en A11, todas las clases están en el paquete `dam`.
- `return nota;` sale del método aunque esté dentro de un `while (true)`: ya no hace falta `break`.
- `return;` en un método `void` termina el método ahí mismo: si no hay valoraciones, el resumen no sigue.
- Cada método lleva su comentario de Javadoc, con `@param` para cada parámetro y `@return` si devuelve algo.

**Qué hay que hacer.**

1. Crea `Menu.java` con `NOTA_MAXIMA` y estos métodos:
   - `mostrarMenu()`, que escribe el menú;
   - `leerNota(Scanner teclado, String categoria)`, la lectura de la semana 6, que devuelve la nota;
   - `mostrarResumen(int total, int sumaDocente, int sumaMateriales, int sumaClases)`, con la aserción;
   - `mostrarFila(String nombre, double media)`, que escribe una fila del resumen con su media y sus estrellas.
2. Crea `Calculos.java` con `ESTRELLAS`, `CATEGORIAS` y estos métodos, sin `Scanner` ni `println`:
   - `media(int suma, int total)`;
   - `global(double docente, double materiales, double clases)`;
   - `redondear(double numero)`;
   - `estrellas(double media)`.
3. Deja en `Principal` solo `main`, que guarda las sumas y `total` y repite el menú: en la opción 1, `sumaDocente += Menu.leerNota(teclado, "Docente");` y lo mismo con las otras dos.
4. Ahora cada fila del resumen lleva sus estrellas, no solo la global.

**Comprueba que…** escribiendo esto sale:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
0. Salir
Opción: 1

Docente (1-5): 4
Materiales (1-5): x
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
Docente      4.5 *****
Materiales   2.0 **---
Clases       5.0 *****
Global       3.8 ****-

Opción: 0

Hasta pronto. Las valoraciones no se guardan al salir.
```

<details><summary>Solución de la semana 8</summary>

FueraDeRangoException.java no cambia.

`Principal.java`:

```java
package dam;

import java.util.Scanner;

/**
 * valora: valoraciones anónimas de docente, materiales y clases, con un menú en la terminal.
 * Las valoraciones se guardan en memoria: al salir del programa, se pierden.
 *
 * Aquí solo está main: guarda los datos y repite el menú.
 * Lo que se ve está en Menu, y las cuentas, en Calculos.
 */
public class Principal {

    /**
     * Arranca valora: repite el menú hasta elegir 0.
     *
     * @param args no se usan
     */
    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // Las sumas de cada categoría y cuántas valoraciones hay. Solo las cambia main
        int sumaDocente = 0;
        int sumaMateriales = 0;
        int sumaClases = 0;
        int total = 0;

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
                case 1 -> {
                    // leerNota devuelve la nota y main la suma: un método no puede cambiar las variables de main
                    sumaDocente += Menu.leerNota(teclado, "Docente");
                    sumaMateriales += Menu.leerNota(teclado, "Materiales");
                    sumaClases += Menu.leerNota(teclado, "Clases");
                    total++;
                    System.out.println("Valoración guardada (" + total + " en total).");
                }
                case 2 -> Menu.mostrarResumen(total, sumaDocente, sumaMateriales, sumaClases);
                case 0 -> System.out.println("Hasta pronto. Las valoraciones no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
```

`Menu.java`:

```java
package dam;

import java.util.Scanner;

/**
 * Lo que se ve de valora: el menú, las preguntas y las respuestas.
 * Lee con Scanner y escribe con println y printf; las cuentas las pide a Calculos.
 */
public class Menu {

    /** Las notas van del 1 al 5. */
    public static final int NOTA_MAXIMA = 5;

    /** Escribe el menú y deja el cursor detrás de «Opción: ». */
    public static void mostrarMenu() {
        System.out.println();
        System.out.println("=== valora ===");
        System.out.println("1. Nueva valoración");
        System.out.println("2. Ver el resumen");
        System.out.println("0. Salir");
        System.out.print("Opción: ");
    }

    /**
     * Pregunta una nota hasta que es un número del 1 al 5, y la devuelve.
     *
     * @param teclado el Scanner con el que se lee
     * @param categoria lo que se valora, para la pregunta: "Docente"
     * @return la nota, del 1 al 5
     */
    public static int leerNota(Scanner teclado, String categoria) {
        while (true) {
            System.out.print(categoria + " (1-" + NOTA_MAXIMA + "): ");
            try {
                int nota = Integer.parseInt(teclado.nextLine());
                if (nota < 1 || nota > NOTA_MAXIMA) {
                    throw new FueraDeRangoException(nota + " no vale: la nota va del 1 al " + NOTA_MAXIMA + ".");
                }
                return nota;        // return sale del método, y con él del bucle
            } catch (NumberFormatException e) {
                System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
            } catch (FueraDeRangoException e) {
                System.out.println("  " + e.getMessage());
            }
        }
    }

    /**
     * Escribe el resumen: la media de cada categoría y la global, con sus estrellas.
     *
     * @param total cuántas valoraciones hay
     * @param sumaDocente la suma de las notas de Docente
     * @param sumaMateriales la suma de las notas de Materiales
     * @param sumaClases la suma de las notas de Clases
     */
    public static void mostrarResumen(int total, int sumaDocente, int sumaMateriales, int sumaClases) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;             // termina el método aquí
        }
        double mediaDocente = Calculos.media(sumaDocente, total);
        double mediaMateriales = Calculos.media(sumaMateriales, total);
        double mediaClases = Calculos.media(sumaClases, total);
        double global = Calculos.global(mediaDocente, mediaMateriales, mediaClases);
        // Lo que el programa da por supuesto: con notas del 1 al 5, la global también lo está
        assert global >= 1 && global <= NOTA_MAXIMA : "la global tiene que estar entre 1 y " + NOTA_MAXIMA;

        System.out.println("Valoraciones: " + total);
        mostrarFila("Docente", mediaDocente);
        mostrarFila("Materiales", mediaMateriales);
        mostrarFila("Clases", mediaClases);
        mostrarFila("Global", global);
    }

    /**
     * Escribe una fila del resumen: el nombre, la media con un decimal y sus estrellas.
     *
     * @param nombre lo que se muestra al principio de la fila: "Docente"
     * @param media la media, sin redondear
     */
    public static void mostrarFila(String nombre, double media) {
        System.out.printf("%-12s %s %s%n", nombre, Calculos.redondear(media), Calculos.estrellas(media));
    }
}
```

`Calculos.java`:

```java
package dam;

/**
 * Las cuentas de valora. Aquí no hay Scanner ni println:
 * cada método recibe datos y devuelve un resultado. Los usa Menu.
 */
public class Calculos {

    /** Cuántas estrellas tiene la escala: una por cada nota, del 1 al 5. */
    public static final int ESTRELLAS = 5;

    /** Cuántas categorías se valoran: docente, materiales y clases. */
    public static final int CATEGORIAS = 3;

    /**
     * La media de una categoría: su suma entre el número de valoraciones.
     *
     * @param suma la suma de las notas
     * @param total cuántas valoraciones hay
     * @return la media, con decimales: (double) evita la división entera
     */
    public static double media(int suma, int total) {
        return (double) suma / total;
    }

    /**
     * La valoración global: la media de las tres medias.
     *
     * @param docente la media de Docente
     * @param materiales la media de Materiales
     * @param clases la media de Clases
     * @return la global
     */
    public static double global(double docente, double materiales, double clases) {
        return (docente + materiales + clases) / CATEGORIAS;
    }

    /**
     * Redondea a un decimal: 3.8333 → 3.8.
     *
     * @param numero el número que se redondea
     * @return el número con un decimal
     */
    public static double redondear(double numero) {
        return Math.round(numero * 10) / 10.0;
    }

    /**
     * Las estrellas de una media: un * por cada estrella y un - por cada una que falta, 3.8 → "****-".
     * Se redondea primero a un decimal, como se muestra: 4.46 se ve 4.5 y da 5 estrellas.
     *
     * @param media la media, sin redondear
     * @return cinco caracteres, * o -
     */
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
}
```

</details>

## Semana 9 · Los pesos, una sobrecarga y las estrellas recursivas

**Qué se consigue.** Una opción nueva, **3. Cambiar los pesos**, y la global ponderada con ellos. Los pesos se leen con el mismo método que las notas, con otros límites. Las estrellas se escriben con un método recursivo.

**Lo que hay que saber.**

- Es lo de la actividad [A32 · Sobrecarga y recursividad](../../UD3-funciones/actividades/A32-sobrecarga-y-recursividad.md). Repasa [UD3, apartado 4](../../UD3-funciones/apuntes.md#4-sobrecarga-y-recursividad) y [apartado 5](../../UD3-funciones/apuntes.md#5-cómo-se-ejecuta-una-función-recursiva).
- **Sobrecarga:** dos métodos con el mismo nombre y distintos parámetros. `leerEntero(teclado, pregunta, minimo, maximo)` sirve para cualquier rango; `leerEntero(teclado, pregunta)`, para las notas, llama al primero con 1 y 5. Java elige uno u otro por los argumentos.
- **Recursividad:** `estrellas(llenas, quedan)` escribe un carácter y se llama a sí misma para el resto, con un carácter menos que escribir. El **caso base** es `quedan == 0`, que devuelve `""`. `estrellas(4, 5)` es `"*" + estrellas(3, 4)`, … hasta `estrellas(0, 0)`. `estrellas(double media)` y `estrellas(int, int)` son también una sobrecarga.
- La global ponderada: cada media por su peso, todo sumado y dividido entre la suma de los pesos. Con pesos 3, 1 y 1, la media de Docente cuenta tres veces.
- Los pesos son tres `int` de `main`: `leerEntero` devuelve cada uno y `main` lo guarda. Con tres categorías ya son siete parámetros para el resumen; en la semana 10, con arrays, serán tres.

**Qué hay que hacer.**

1. En `Menu`: la constante `PESO_MAXIMO`, que vale 10, y la opción 3 en el menú. Cambia `leerNota` por las dos versiones de `leerEntero`. El mensaje de la excepción es ahora general: «11 no vale: tiene que ser del 1 al 10.». `mostrarResumen` recibe también los tres pesos y los escribe en una línea.
2. En `Calculos`: `global` recibe también los tres pesos y calcula la media ponderada. `estrellas(double media)` redondea y llama a `estrellas(llenas, ESTRELLAS)`, la versión recursiva.
3. En `Principal`: los tres pesos, a 1. En la opción 1, `Menu.leerEntero(teclado, "Docente")`. La opción 3 muestra los pesos de ahora, pide cada uno del 1 al 10 y dice «Pesos guardados.».

**Comprueba que…** escribiendo esto sale:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
0. Salir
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

Opción: 3

Pesos de ahora: docente 1, materiales 1, clases 1
Peso de Docente (1-10): 3
Peso de Materiales (1-10): 11
  11 no vale: tiene que ser del 1 al 10.
Peso de Materiales (1-10): 1
Peso de Clases (1-10): 1
Pesos guardados.

Opción: 2

Valoraciones: 2
Pesos: docente 3, materiales 1, clases 1
Docente      4.5 *****
Materiales   2.0 **---
Clases       5.0 *****
Global       4.1 ****-

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

<details><summary>Solución de la semana 9</summary>

FueraDeRangoException.java no cambia.

`Principal.java`:

```java
package dam;

import java.util.Scanner;

/**
 * valora: valoraciones anónimas de docente, materiales y clases, con un menú en la terminal.
 * Las valoraciones y los pesos se guardan en memoria: al salir del programa, se pierden.
 *
 * Aquí solo está main: guarda los datos y repite el menú.
 * Lo que se ve está en Menu, y las cuentas, en Calculos.
 */
public class Principal {

    /**
     * Arranca valora: repite el menú hasta elegir 0.
     *
     * @param args no se usan
     */
    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // Las sumas de cada categoría y cuántas valoraciones hay. Solo las cambia main
        int sumaDocente = 0;
        int sumaMateriales = 0;
        int sumaClases = 0;
        int total = 0;

        // Lo que cuenta cada categoría en la global. Al empezar, todas lo mismo
        int pesoDocente = 1;
        int pesoMateriales = 1;
        int pesoClases = 1;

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
                case 1 -> {
                    // leerEntero devuelve la nota y main la suma: un método no puede cambiar las variables de main
                    sumaDocente += Menu.leerEntero(teclado, "Docente");
                    sumaMateriales += Menu.leerEntero(teclado, "Materiales");
                    sumaClases += Menu.leerEntero(teclado, "Clases");
                    total++;
                    System.out.println("Valoración guardada (" + total + " en total).");
                }
                case 2 -> Menu.mostrarResumen(total, sumaDocente, sumaMateriales, sumaClases,
                        pesoDocente, pesoMateriales, pesoClases);
                case 3 -> {
                    System.out.println("Pesos de ahora: docente " + pesoDocente + ", materiales " + pesoMateriales
                            + ", clases " + pesoClases);
                    // Los pesos van del 1 al 10: la misma lectura que las notas, con otros límites
                    pesoDocente = Menu.leerEntero(teclado, "Peso de Docente", 1, Menu.PESO_MAXIMO);
                    pesoMateriales = Menu.leerEntero(teclado, "Peso de Materiales", 1, Menu.PESO_MAXIMO);
                    pesoClases = Menu.leerEntero(teclado, "Peso de Clases", 1, Menu.PESO_MAXIMO);
                    System.out.println("Pesos guardados.");
                }
                case 0 -> System.out.println("Hasta pronto. Las valoraciones y los pesos no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
```

`Menu.java`:

```java
package dam;

import java.util.Scanner;

/**
 * Lo que se ve de valora: el menú, las preguntas y las respuestas.
 * Lee con Scanner y escribe con println y printf; las cuentas las pide a Calculos.
 */
public class Menu {

    /** Las notas van del 1 al 5. */
    public static final int NOTA_MAXIMA = 5;

    /** Los pesos van del 1 al 10. */
    public static final int PESO_MAXIMO = 10;

    /** Escribe el menú y deja el cursor detrás de «Opción: ». */
    public static void mostrarMenu() {
        System.out.println();
        System.out.println("=== valora ===");
        System.out.println("1. Nueva valoración");
        System.out.println("2. Ver el resumen");
        System.out.println("3. Cambiar los pesos");
        System.out.println("0. Salir");
        System.out.print("Opción: ");
    }

    /**
     * Pregunta hasta que se escribe un entero entre minimo y maximo, y lo devuelve.
     *
     * @param teclado el Scanner con el que se lee
     * @param pregunta lo que se pregunta: "Peso de Docente"
     * @param minimo el número más pequeño que vale
     * @param maximo el número más grande que vale
     * @return el número, entre minimo y maximo
     */
    public static int leerEntero(Scanner teclado, String pregunta, int minimo, int maximo) {
        while (true) {
            System.out.print(pregunta + " (" + minimo + "-" + maximo + "): ");
            try {
                int numero = Integer.parseInt(teclado.nextLine());
                if (numero < minimo || numero > maximo) {
                    throw new FueraDeRangoException(numero + " no vale: tiene que ser del " + minimo + " al " + maximo + ".");
                }
                return numero;      // return sale del método, y con él del bucle
            } catch (NumberFormatException e) {
                System.out.println("  Escribe un número del " + minimo + " al " + maximo + ".");
            } catch (FueraDeRangoException e) {
                System.out.println("  " + e.getMessage());
            }
        }
    }

    /**
     * Pregunta una nota, del 1 al 5. Es leerEntero con los límites de las notas:
     * mismo nombre y otros parámetros, una sobrecarga.
     *
     * @param teclado el Scanner con el que se lee
     * @param pregunta lo que se pregunta: "Docente"
     * @return la nota, del 1 al 5
     */
    public static int leerEntero(Scanner teclado, String pregunta) {
        return leerEntero(teclado, pregunta, 1, NOTA_MAXIMA);
    }

    /**
     * Escribe el resumen: la media de cada categoría y la global ponderada, con sus estrellas.
     *
     * @param total cuántas valoraciones hay
     * @param sumaDocente la suma de las notas de Docente
     * @param sumaMateriales la suma de las notas de Materiales
     * @param sumaClases la suma de las notas de Clases
     * @param pesoDocente el peso de Docente
     * @param pesoMateriales el peso de Materiales
     * @param pesoClases el peso de Clases
     */
    public static void mostrarResumen(int total, int sumaDocente, int sumaMateriales, int sumaClases,
            int pesoDocente, int pesoMateriales, int pesoClases) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;             // termina el método aquí
        }
        double mediaDocente = Calculos.media(sumaDocente, total);
        double mediaMateriales = Calculos.media(sumaMateriales, total);
        double mediaClases = Calculos.media(sumaClases, total);
        double global = Calculos.global(mediaDocente, mediaMateriales, mediaClases,
                pesoDocente, pesoMateriales, pesoClases);
        // Lo que el programa da por supuesto: con notas del 1 al 5, la global también lo está
        assert global >= 1 && global <= NOTA_MAXIMA : "la global tiene que estar entre 1 y " + NOTA_MAXIMA;

        System.out.println("Valoraciones: " + total);
        System.out.println("Pesos: docente " + pesoDocente + ", materiales " + pesoMateriales + ", clases " + pesoClases);
        mostrarFila("Docente", mediaDocente);
        mostrarFila("Materiales", mediaMateriales);
        mostrarFila("Clases", mediaClases);
        mostrarFila("Global", global);
    }

    /**
     * Escribe una fila del resumen: el nombre, la media con un decimal y sus estrellas.
     *
     * @param nombre lo que se muestra al principio de la fila: "Docente"
     * @param media la media, sin redondear
     */
    public static void mostrarFila(String nombre, double media) {
        System.out.printf("%-12s %s %s%n", nombre, Calculos.redondear(media), Calculos.estrellas(media));
    }
}
```

`Calculos.java`:

```java
package dam;

/**
 * Las cuentas de valora. Aquí no hay Scanner ni println:
 * cada método recibe datos y devuelve un resultado. Los usa Menu.
 */
public class Calculos {

    /** Cuántas estrellas tiene la escala: una por cada nota, del 1 al 5. */
    public static final int ESTRELLAS = 5;

    /**
     * La media de una categoría: su suma entre el número de valoraciones.
     *
     * @param suma la suma de las notas
     * @param total cuántas valoraciones hay
     * @return la media, con decimales: (double) evita la división entera
     */
    public static double media(int suma, int total) {
        return (double) suma / total;
    }

    /**
     * La valoración global: cada media por su peso, todo sumado y dividido entre la suma de los pesos.
     *
     * @param docente la media de Docente
     * @param materiales la media de Materiales
     * @param clases la media de Clases
     * @param pesoDocente el peso de Docente
     * @param pesoMateriales el peso de Materiales
     * @param pesoClases el peso de Clases
     * @return la global ponderada
     */
    public static double global(double docente, double materiales, double clases,
            int pesoDocente, int pesoMateriales, int pesoClases) {
        double sumaPonderada = docente * pesoDocente + materiales * pesoMateriales + clases * pesoClases;
        return sumaPonderada / (pesoDocente + pesoMateriales + pesoClases);
    }

    /**
     * Redondea a un decimal: 3.8333 → 3.8.
     *
     * @param numero el número que se redondea
     * @return el número con un decimal
     */
    public static double redondear(double numero) {
        return Math.round(numero * 10) / 10.0;
    }

    /**
     * Las estrellas de una media: un * por cada estrella y un - por cada una que falta, 3.8 → "****-".
     * Se redondea primero a un decimal, como se muestra: 4.46 se ve 4.5 y da 5 estrellas.
     *
     * @param media la media, sin redondear
     * @return cinco caracteres, * o -
     */
    public static String estrellas(double media) {
        int llenas = (int) Math.round(redondear(media));   // Math.round devuelve un long
        return estrellas(llenas, ESTRELLAS);
    }

    /**
     * Las estrellas, de forma recursiva: el primer carácter y, detrás, las estrellas que quedan.
     * estrellas(4, 5) es "*" + estrellas(3, 4) … hasta estrellas(0, 0), que es "".
     *
     * @param llenas cuántas estrellas llenas quedan por escribir
     * @param quedan cuántos caracteres quedan por escribir
     * @return quedan caracteres: primero los *, después los -
     */
    public static String estrellas(int llenas, int quedan) {
        if (quedan == 0) {
            return "";                                       // caso base: no queda nada
        }
        if (llenas > 0) {
            return "*" + estrellas(llenas - 1, quedan - 1);  // una llena, y el resto
        }
        return "-" + estrellas(0, quedan - 1);               // una vacía, y el resto
    }
}
```

</details>

## Semana 10 · Las notas en una matriz

**Qué se consigue.** Las notas se guardan, todas, en una matriz, y los pesos en un array. El resumen es una tabla con el peso de cada categoría en porcentaje y **todas sus notas** separadas por comas. Caben 30 valoraciones.

**Lo que hay que saber.**

- Es lo de las actividades [A41 · Arrays](../../UD4-arrays-cadenas-y-regex/actividades/A41-arrays-ausencias.md) y [A42 · Matrices](../../UD4-arrays-cadenas-y-regex/actividades/A42-matrices.md). Repasa [UD4, apartado 1](../../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays) y [apartado 2](../../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones).
- `int[][] notas = new int[30][3]`: una **fila** por valoración y una **columna** por categoría, todo a 0 al empezar. `total` dice cuántas filas están rellenas; la siguiente valoración va en la fila `total`.
- Las notas de una categoría son una **columna**: la columna queda fija y se mueve la fila, de 0 a `total - 1`. Las filas vacías no cuentan.
- **El array no crece:** se crea con 30 filas y no se puede añadir la 31. Por eso, si `total` ya es 30, la opción 1 avisa. Repasa [«Estático y dinámico: el array no crece»](../../UD4-arrays-cadenas-y-regex/apuntes.md#estático-y-dinámico-el-array-no-crece).
- Un array que se pasa a un método es **el mismo array**: lo que `nuevaValoracion` guarda en la fila queda en la matriz de `main`, y lo que `cambiarPesos` guarda en `pesos`, en el array de `main`, sin devolver nada. `total` sigue siendo un `int`: solo lo cambia `main`.
- `CATEGORIAS` es ahora un array de textos: un bucle de 0 a `CATEGORIAS.length - 1` recorre las tres categorías, en lugar de escribir tres veces lo mismo.
- La tabla usa un formato guardado en una constante, `FILA`, como en [A13, paso 4](../../UD1-fundamentos-de-java/actividades/A13-conversiones-y-formatos.md#paso-4--anchos-y-alineación-la-tabla): `String.format` para la cabecera y `"=".repeat(…)` para la línea de debajo.

**Qué hay que hacer.**

1. En `Menu`: `CATEGORIAS` como array (`{"Docente", "Materiales", "Clases"}`), `MAX_VALORACIONES`, que vale 30, y `FILA`. Métodos nuevos:
   - `nuevaValoracion(Scanner teclado, int[] fila)`, que pide una nota por categoría y la guarda en la fila;
   - `peso(int[] pesos, int categoria)`, el porcentaje como texto, `"33.3%"`;
   - `cambiarPesos(Scanner teclado, int[] pesos)`.

   `mostrarResumen(int[][] notas, int total, int[] pesos)` escribe la tabla con un bucle por las categorías. `mostrarFila` ya no hace falta.
2. En `Calculos`, métodos nuevos:
   - `unir(int[][] notas, int total, int categoria)`, las notas de la columna separadas por comas;
   - `sumaPesos(int[] pesos)`;
   - `porcentaje(int[] pesos, int categoria)`.

   `media` y `global` reciben ahora la matriz y los pesos.
3. En `Principal`: la matriz `notas`, `total` y `pesos = {1, 1, 1}`. En la opción 1, si no caben más, «No caben más valoraciones: el máximo es 30.»; si caben, `Menu.nuevaValoracion(teclado, notas[total])` y `total++`. La opción 3 es `Menu.cambiarPesos(teclado, pesos)`.

**Comprueba que…** escribiendo esto sale:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
0. Salir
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
Docente       33.3%  *****       4.5  4, 5
Materiales    33.3%  **---       2.0  3, 1
Clases        33.3%  *****       5.0  5, 5
Global               ****-       3.8  

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

<details><summary>Solución de la semana 10</summary>

FueraDeRangoException.java no cambia.

`Principal.java`:

```java
package dam;

import java.util.Scanner;

/**
 * valora: valoraciones anónimas de docente, materiales y clases, con un menú en la terminal.
 * Las valoraciones y los pesos se guardan en memoria: al salir del programa, se pierden.
 *
 * Aquí solo está main: crea los datos y repite el menú.
 * Lo que hace cada opción está en Menu, y las cuentas, en Calculos.
 */
public class Principal {

    /**
     * Arranca valora: repite el menú hasta elegir 0.
     *
     * @param args no se usan
     */
    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // Una fila por valoración y una columna por categoría:
        // notas[0][1] es la nota de Materiales (columna 1) de la primera valoración (fila 0)
        int[][] notas = new int[Menu.MAX_VALORACIONES][Menu.CATEGORIAS.length];
        int total = 0;          // cuántas valoraciones hay: las filas ya rellenas

        // Un peso por categoría, en el mismo orden que CATEGORIAS. Al empezar, todas cuentan lo mismo
        int[] pesos = {1, 1, 1};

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
                case 1 -> {
                    if (total == Menu.MAX_VALORACIONES) {
                        System.out.println("No caben más valoraciones: el máximo es " + Menu.MAX_VALORACIONES + ".");
                    } else {
                        Menu.nuevaValoracion(teclado, notas[total]);   // rellena la primera fila libre
                        total++;                                       // total es un int: se cambia aquí, en main
                        System.out.println("Valoración guardada (" + total + " en total).");
                    }
                }
                case 2 -> Menu.mostrarResumen(notas, total, pesos);
                case 3 -> Menu.cambiarPesos(teclado, pesos);
                case 0 -> System.out.println("Hasta pronto. Las valoraciones y los pesos no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
```

`Menu.java`:

```java
package dam;

import java.util.Scanner;

/**
 * Lo que se ve de valora: el menú, las preguntas y las respuestas.
 * Lee con Scanner y escribe con println y printf; las cuentas las pide a Calculos.
 * Los datos (las notas, total y los pesos) los crea main y llegan como parámetros.
 */
public class Menu {

    /** Las categorías que se valoran: una columna de la matriz de notas para cada una. */
    public static final String[] CATEGORIAS = {"Docente", "Materiales", "Clases"};

    /** Cuántas valoraciones caben como máximo: las filas de la matriz. Un array no crece. */
    public static final int MAX_VALORACIONES = 30;

    /** Las notas van del 1 al 5. */
    public static final int NOTA_MAXIMA = 5;

    /** Los pesos van del 1 al 10. */
    public static final int PESO_MAXIMO = 10;

    /**
     * El formato de cada fila del resumen, para que las columnas queden alineadas:
     * %-12s, un texto en 12 caracteres pegado a la izquierda; %6s, en 6 pegado a la derecha.
     */
    public static final String FILA = "%-12s %6s  %-9s %5s  %s";

    /** Escribe el menú y deja el cursor detrás de «Opción: ». */
    public static void mostrarMenu() {
        System.out.println();
        System.out.println("=== valora ===");
        System.out.println("1. Nueva valoración");
        System.out.println("2. Ver el resumen");
        System.out.println("3. Cambiar los pesos");
        System.out.println("0. Salir");
        System.out.print("Opción: ");
    }

    /**
     * Pregunta hasta que se escribe un entero entre minimo y maximo, y lo devuelve.
     *
     * @param teclado el Scanner con el que se lee
     * @param pregunta lo que se pregunta: "Peso de Docente"
     * @param minimo el número más pequeño que vale
     * @param maximo el número más grande que vale
     * @return el número, entre minimo y maximo
     */
    public static int leerEntero(Scanner teclado, String pregunta, int minimo, int maximo) {
        while (true) {
            System.out.print(pregunta + " (" + minimo + "-" + maximo + "): ");
            try {
                int numero = Integer.parseInt(teclado.nextLine());
                if (numero < minimo || numero > maximo) {
                    throw new FueraDeRangoException(numero + " no vale: tiene que ser del " + minimo + " al " + maximo + ".");
                }
                return numero;      // return sale del método, y con él del bucle
            } catch (NumberFormatException e) {
                System.out.println("  Escribe un número del " + minimo + " al " + maximo + ".");
            } catch (FueraDeRangoException e) {
                System.out.println("  " + e.getMessage());
            }
        }
    }

    /**
     * Pregunta una nota, del 1 al 5. Es leerEntero con los límites de las notas:
     * mismo nombre y otros parámetros, una sobrecarga.
     *
     * @param teclado el Scanner con el que se lee
     * @param pregunta lo que se pregunta: "Docente"
     * @return la nota, del 1 al 5
     */
    public static int leerEntero(Scanner teclado, String pregunta) {
        return leerEntero(teclado, pregunta, 1, NOTA_MAXIMA);
    }

    /**
     * Pide una nota por categoría y la guarda en la fila que recibe.
     * La fila es un array: lo que se guarda aquí queda en la matriz de main.
     *
     * @param teclado el Scanner con el que se lee
     * @param fila la fila libre de la matriz, con una posición por categoría
     */
    public static void nuevaValoracion(Scanner teclado, int[] fila) {
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            fila[categoria] = leerEntero(teclado, CATEGORIAS[categoria]);
        }
    }

    /**
     * El peso de una categoría, en porcentaje y como texto: "33.3%".
     *
     * @param pesos los pesos de las categorías
     * @param categoria la posición de la categoría
     * @return el porcentaje con un decimal y el signo %
     */
    public static String peso(int[] pesos, int categoria) {
        return Calculos.redondear(Calculos.porcentaje(pesos, categoria)) + "%";
    }

    /**
     * Escribe el resumen: una fila por categoría, con su peso, sus estrellas, su media y sus notas,
     * y la global ponderada. Las cuentas las hace Calculos.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     */
    public static void mostrarResumen(int[][] notas, int total, int[] pesos) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;             // termina el método aquí
        }
        double global = Calculos.global(notas, total, pesos);
        // Lo que el programa da por supuesto: con notas del 1 al 5, la global también lo está
        assert global >= 1 && global <= NOTA_MAXIMA : "la global tiene que estar entre 1 y " + NOTA_MAXIMA;

        System.out.println("Valoraciones: " + total);
        System.out.println();
        String cabecera = String.format(FILA, "Categoría", "Peso", "Estrellas", "Media", "Notas");
        System.out.println(cabecera);
        System.out.println("=".repeat(cabecera.length()));
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            double media = Calculos.media(notas, total, categoria);
            System.out.printf(FILA + "%n", CATEGORIAS[categoria], peso(pesos, categoria),
                    Calculos.estrellas(media), "" + Calculos.redondear(media), Calculos.unir(notas, total, categoria));
        }
        System.out.printf(FILA + "%n", "Global", "", Calculos.estrellas(global), "" + Calculos.redondear(global), "");
    }

    /**
     * Muestra los pesos de ahora y pide uno nuevo, del 1 al 10, para cada categoría.
     * Como la fila en nuevaValoracion, pesos es un array: lo que se cambia aquí queda en el de main.
     *
     * @param teclado el Scanner con el que se lee
     * @param pesos los pesos de las categorías
     */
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
}
```

`Calculos.java`:

```java
package dam;

/**
 * Las cuentas de valora. Aquí no hay Scanner ni println:
 * cada método recibe datos y devuelve un resultado. Los usa Menu.
 *
 * Las notas están en una matriz: una fila por valoración y una columna por categoría.
 * Solo cuentan las primeras «total» filas: las demás aún están vacías.
 * Los pesos están en un array: uno por categoría, en el mismo orden que las columnas.
 */
public class Calculos {

    /** Cuántas estrellas tiene la escala: una por cada nota, del 1 al 5. */
    public static final int ESTRELLAS = 5;

    /**
     * Las notas de una columna, como texto: "4, 5, 3".
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param categoria la columna
     * @return las notas separadas por comas
     */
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

    /**
     * La media de una columna: su suma entre el número de valoraciones.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param categoria la columna
     * @return la media, con decimales: (double) evita la división entera
     */
    public static double media(int[][] notas, int total, int categoria) {
        int suma = 0;
        for (int fila = 0; fila < total; fila++) {
            suma = suma + notas[fila][categoria];
        }
        return (double) suma / total;
    }

    /**
     * Redondea a un decimal: 3.8333 → 3.8.
     *
     * @param numero el número que se redondea
     * @return el número con un decimal
     */
    public static double redondear(double numero) {
        return Math.round(numero * 10) / 10.0;
    }

    /**
     * Las estrellas de una media: un * por cada estrella y un - por cada una que falta, 3.8 → "****-".
     * Se redondea primero a un decimal, como se muestra: 4.46 se ve 4.5 y da 5 estrellas.
     *
     * @param media la media, sin redondear
     * @return cinco caracteres, * o -
     */
    public static String estrellas(double media) {
        int llenas = (int) Math.round(redondear(media));   // Math.round devuelve un long
        return estrellas(llenas, ESTRELLAS);
    }

    /**
     * Las estrellas, de forma recursiva: el primer carácter y, detrás, las estrellas que quedan.
     * estrellas(4, 5) es "*" + estrellas(3, 4) … hasta estrellas(0, 0), que es "".
     *
     * @param llenas cuántas estrellas llenas quedan por escribir
     * @param quedan cuántos caracteres quedan por escribir
     * @return quedan caracteres: primero los *, después los -
     */
    public static String estrellas(int llenas, int quedan) {
        if (quedan == 0) {
            return "";                                       // caso base: no queda nada
        }
        if (llenas > 0) {
            return "*" + estrellas(llenas - 1, quedan - 1);  // una llena, y el resto
        }
        return "-" + estrellas(0, quedan - 1);               // una vacía, y el resto
    }

    /**
     * La suma de todos los pesos.
     *
     * @param pesos los pesos de las categorías
     * @return la suma
     */
    public static int sumaPesos(int[] pesos) {
        int suma = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            suma = suma + pesos[categoria];
        }
        return suma;
    }

    /**
     * Lo que cuenta una categoría en la global, en porcentaje: con pesos 2, 1 y 1, la primera es el 50 %.
     *
     * @param pesos los pesos de las categorías
     * @param categoria la posición de la categoría
     * @return el porcentaje, de 0 a 100
     */
    public static double porcentaje(int[] pesos, int categoria) {
        return 100.0 * pesos[categoria] / sumaPesos(pesos);
    }

    /**
     * La valoración global: cada media por su peso, todo sumado y dividido entre la suma de los pesos.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     * @return la global ponderada
     */
    public static double global(int[][] notas, int total, int[] pesos) {
        double sumaPonderada = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            sumaPonderada = sumaPonderada + media(notas, total, categoria) * pesos[categoria];
        }
        return sumaPonderada / sumaPesos(pesos);
    }
}
```

</details>

## Semana 11 · Buscar, ordenar y exportar

**Qué se consigue.** Cuatro opciones nuevas: **4. Ver la mejor valoración**, **5. Crear 10 valoraciones al azar**, **6. Ver las globales ordenadas** y **7. Exportar en CSV**.

**Lo que hay que saber.**

- Es lo de las actividades [A43 · Cadenas y caracteres](../../UD4-arrays-cadenas-y-regex/actividades/A43-cadenas-y-caracteres.md) y [A44 · Ordenar y buscar](../../UD4-arrays-cadenas-y-regex/actividades/A44-ordenar-y-buscar.md). Repasa [UD4, apartado 3](../../UD4-arrays-cadenas-y-regex/apuntes.md#3-la-clase-arrays), [apartado 4](../../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string) y [apartado 5](../../UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv).
- La global de **una** valoración se calcula con su **fila**, `notas[fila]`: la fila queda fija y se mueve la columna.
- Buscar la mejor es buscar la **posición del máximo**: se supone que es la fila 0 y se compara con cada una de las demás; si alguna es mayor, pasa a ser la mejor. Con `>`, en un empate se queda la primera.
- Para ordenar sin cambiar las notas de sitio, se ordena un array nuevo con las globales: `Arrays.sort` lo deja de menor a mayor, y se recorre al revés para escribirlo de mayor a menor.
- `new Random(2627)` da siempre los mismos números, en el mismo orden: `azar.nextInt(5) + 1` es una nota del 1 al 5. El `Random` se crea **una vez**, en `main`, y se pasa al método, como el `Scanner`. Lo usa la actividad [A43, paso 6](../../UD4-arrays-cadenas-y-regex/actividades/A43-cadenas-y-caracteres.md#paso-6--una-línea-csv-partir-con--y-notas-al-azar).
- Una línea CSV son los datos separados por `;`, como `4;3;5`: se construye en un bucle, con el `;` antes de cada nota menos de la primera, como las notas con comas de `unir`.

**Qué hay que hacer.**

1. En `Menu`: las cuatro opciones en el menú, la constante `AL_AZAR`, que vale 10, y estos métodos:
   - `mostrarMejor(int[][] notas, int total, int[] pesos)`;
   - `crearAlAzar(int[][] notas, int total, Random azar)`, que devuelve cuántas ha creado;
   - `mostrarOrdenadas(int[][] notas, int total, int[] pesos)`;
   - `mostrarCsv(int[][] notas, int total)`.

   Las tres que muestran algo dicen «Aún no hay valoraciones.» si no hay ninguna.
2. En `Calculos`, métodos nuevos:
   - `globalDe(int[] fila, int[] pesos)`;
   - `mejor(int[][] notas, int total, int[] pesos)`, que devuelve la fila;
   - `globales(int[][] notas, int total, int[] pesos)`, que devuelve un array nuevo con una global por fila;
   - `lineaCsv(int[] fila)`.
3. En `Principal`: el `Random` con la semilla 2627 y los cuatro `case`. En el 5, `main` suma a `total` lo que devuelve `crearAlAzar`, y si no se ha creado ninguna, avisa como en la opción 1.

**Comprueba que…** escribiendo esto sale:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
4. Ver la mejor valoración
5. Crear 10 valoraciones al azar
6. Ver las globales ordenadas
7. Exportar en CSV
0. Salir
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

Opción: 6

Globales, de mayor a menor: 4.2, 4.0

Opción: 7

Valoraciones en CSV (docente;materiales;clases):
4;3;5
5;1;5

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

y que la opción 5, con el programa recién abierto, crea 10 valoraciones, siempre las mismas:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
4. Ver la mejor valoración
5. Crear 10 valoraciones al azar
6. Ver las globales ordenadas
7. Exportar en CSV
0. Salir
Opción: 5

10 valoraciones creadas al azar (10 en total).

Opción: 7

Valoraciones en CSV (docente;materiales;clases):
5;3;4
4;1;1
5;5;1
5;2;3
5;3;5
5;3;2
4;1;2
3;4;2
2;1;3
4;2;5

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

<details><summary>Solución de la semana 11</summary>

FueraDeRangoException.java no cambia.

`Principal.java`:

```java
package dam;

import java.util.Random;
import java.util.Scanner;

/**
 * valora: valoraciones anónimas de docente, materiales y clases, con un menú en la terminal.
 * Las valoraciones y los pesos se guardan en memoria: al salir del programa, se pierden.
 *
 * Aquí solo está main: crea los datos y repite el menú.
 * Lo que hace cada opción está en Menu, y las cuentas, en Calculos.
 */
public class Principal {

    /**
     * Arranca valora: repite el menú hasta elegir 0.
     *
     * @param args no se usan
     */
    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // Una fila por valoración y una columna por categoría:
        // notas[0][1] es la nota de Materiales (columna 1) de la primera valoración (fila 0)
        int[][] notas = new int[Menu.MAX_VALORACIONES][Menu.CATEGORIAS.length];
        int total = 0;          // cuántas valoraciones hay: las filas ya rellenas

        // Un peso por categoría, en el mismo orden que CATEGORIAS. Al empezar, todas cuentan lo mismo
        int[] pesos = {1, 1, 1};

        // Los números al azar de la opción 5. Con la semilla 2627 salen siempre los mismos
        Random azar = new Random(2627);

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
                case 1 -> {
                    if (total == Menu.MAX_VALORACIONES) {
                        System.out.println("No caben más valoraciones: el máximo es " + Menu.MAX_VALORACIONES + ".");
                    } else {
                        Menu.nuevaValoracion(teclado, notas[total]);   // rellena la primera fila libre
                        total++;                                       // total es un int: se cambia aquí, en main
                        System.out.println("Valoración guardada (" + total + " en total).");
                    }
                }
                case 2 -> Menu.mostrarResumen(notas, total, pesos);
                case 3 -> Menu.cambiarPesos(teclado, pesos);
                case 4 -> Menu.mostrarMejor(notas, total, pesos);
                case 5 -> {
                    int creadas = Menu.crearAlAzar(notas, total, azar);
                    total = total + creadas;                           // como en la opción 1: se cambia en main
                    if (creadas == 0) {
                        System.out.println("No caben más valoraciones: el máximo es " + Menu.MAX_VALORACIONES + ".");
                    } else {
                        System.out.println(creadas + " valoraciones creadas al azar (" + total + " en total).");
                    }
                }
                case 6 -> Menu.mostrarOrdenadas(notas, total, pesos);
                case 7 -> Menu.mostrarCsv(notas, total);
                case 0 -> System.out.println("Hasta pronto. Las valoraciones y los pesos no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
```

`Menu.java`:

```java
package dam;

import java.util.Arrays;
import java.util.Random;
import java.util.Scanner;

/**
 * Lo que se ve de valora: el menú, las preguntas y las respuestas.
 * Lee con Scanner y escribe con println y printf; las cuentas las pide a Calculos.
 * Los datos (las notas, total y los pesos) los crea main y llegan como parámetros.
 */
public class Menu {

    /** Las categorías que se valoran: una columna de la matriz de notas para cada una. */
    public static final String[] CATEGORIAS = {"Docente", "Materiales", "Clases"};

    /** Cuántas valoraciones caben como máximo: las filas de la matriz. Un array no crece. */
    public static final int MAX_VALORACIONES = 30;

    /** Las notas van del 1 al 5. */
    public static final int NOTA_MAXIMA = 5;

    /** Los pesos van del 1 al 10. */
    public static final int PESO_MAXIMO = 10;

    /** Cuántas valoraciones crea de una vez la opción 5. */
    public static final int AL_AZAR = 10;

    /**
     * El formato de cada fila del resumen, para que las columnas queden alineadas:
     * %-12s, un texto en 12 caracteres pegado a la izquierda; %6s, en 6 pegado a la derecha.
     */
    public static final String FILA = "%-12s %6s  %-9s %5s  %s";

    /** Escribe el menú y deja el cursor detrás de «Opción: ». */
    public static void mostrarMenu() {
        System.out.println();
        System.out.println("=== valora ===");
        System.out.println("1. Nueva valoración");
        System.out.println("2. Ver el resumen");
        System.out.println("3. Cambiar los pesos");
        System.out.println("4. Ver la mejor valoración");
        System.out.println("5. Crear 10 valoraciones al azar");
        System.out.println("6. Ver las globales ordenadas");
        System.out.println("7. Exportar en CSV");
        System.out.println("0. Salir");
        System.out.print("Opción: ");
    }

    /**
     * Pregunta hasta que se escribe un entero entre minimo y maximo, y lo devuelve.
     *
     * @param teclado el Scanner con el que se lee
     * @param pregunta lo que se pregunta: "Peso de Docente"
     * @param minimo el número más pequeño que vale
     * @param maximo el número más grande que vale
     * @return el número, entre minimo y maximo
     */
    public static int leerEntero(Scanner teclado, String pregunta, int minimo, int maximo) {
        while (true) {
            System.out.print(pregunta + " (" + minimo + "-" + maximo + "): ");
            try {
                int numero = Integer.parseInt(teclado.nextLine());
                if (numero < minimo || numero > maximo) {
                    throw new FueraDeRangoException(numero + " no vale: tiene que ser del " + minimo + " al " + maximo + ".");
                }
                return numero;      // return sale del método, y con él del bucle
            } catch (NumberFormatException e) {
                System.out.println("  Escribe un número del " + minimo + " al " + maximo + ".");
            } catch (FueraDeRangoException e) {
                System.out.println("  " + e.getMessage());
            }
        }
    }

    /**
     * Pregunta una nota, del 1 al 5. Es leerEntero con los límites de las notas:
     * mismo nombre y otros parámetros, una sobrecarga.
     *
     * @param teclado el Scanner con el que se lee
     * @param pregunta lo que se pregunta: "Docente"
     * @return la nota, del 1 al 5
     */
    public static int leerEntero(Scanner teclado, String pregunta) {
        return leerEntero(teclado, pregunta, 1, NOTA_MAXIMA);
    }

    /**
     * Pide una nota por categoría y la guarda en la fila que recibe.
     * La fila es un array: lo que se guarda aquí queda en la matriz de main.
     *
     * @param teclado el Scanner con el que se lee
     * @param fila la fila libre de la matriz, con una posición por categoría
     */
    public static void nuevaValoracion(Scanner teclado, int[] fila) {
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            fila[categoria] = leerEntero(teclado, CATEGORIAS[categoria]);
        }
    }

    /**
     * El peso de una categoría, en porcentaje y como texto: "33.3%".
     *
     * @param pesos los pesos de las categorías
     * @param categoria la posición de la categoría
     * @return el porcentaje con un decimal y el signo %
     */
    public static String peso(int[] pesos, int categoria) {
        return Calculos.redondear(Calculos.porcentaje(pesos, categoria)) + "%";
    }

    /**
     * Escribe el resumen: una fila por categoría, con su peso, sus estrellas, su media y sus notas,
     * y la global ponderada. Las cuentas las hace Calculos.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     */
    public static void mostrarResumen(int[][] notas, int total, int[] pesos) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;             // termina el método aquí
        }
        double global = Calculos.global(notas, total, pesos);
        // Lo que el programa da por supuesto: con notas del 1 al 5, la global también lo está
        assert global >= 1 && global <= NOTA_MAXIMA : "la global tiene que estar entre 1 y " + NOTA_MAXIMA;

        System.out.println("Valoraciones: " + total);
        System.out.println();
        String cabecera = String.format(FILA, "Categoría", "Peso", "Estrellas", "Media", "Notas");
        System.out.println(cabecera);
        System.out.println("=".repeat(cabecera.length()));
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            double media = Calculos.media(notas, total, categoria);
            System.out.printf(FILA + "%n", CATEGORIAS[categoria], peso(pesos, categoria),
                    Calculos.estrellas(media), "" + Calculos.redondear(media), Calculos.unir(notas, total, categoria));
        }
        System.out.printf(FILA + "%n", "Global", "", Calculos.estrellas(global), "" + Calculos.redondear(global), "");
    }

    /**
     * Muestra los pesos de ahora y pide uno nuevo, del 1 al 10, para cada categoría.
     * Como la fila en nuevaValoracion, pesos es un array: lo que se cambia aquí queda en el de main.
     *
     * @param teclado el Scanner con el que se lee
     * @param pesos los pesos de las categorías
     */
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

    /**
     * Muestra la valoración de global más alta, con los pesos de ahora. Si hay empate, la primera.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     */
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

    /**
     * Rellena hasta AL_AZAR filas libres con notas al azar, sin pasar del máximo,
     * y devuelve cuántas ha creado: main las suma a total, porque total es un int.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param azar el generador de números al azar
     * @return cuántas valoraciones ha creado
     */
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

    /**
     * Muestra la global de cada valoración, de mayor a menor.
     * Se ordena una copia: las notas no cambian de sitio.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     */
    public static void mostrarOrdenadas(int[][] notas, int total, int[] pesos) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;
        }
        double[] globales = Calculos.globales(notas, total, pesos);
        Arrays.sort(globales);                       // de menor a mayor
        String texto = "";
        for (int i = globales.length - 1; i >= 0; i--) {   // se recorre al revés: de mayor a menor
            texto = texto + Calculos.redondear(globales[i]);
            if (i > 0) {
                texto = texto + ", ";                // la coma va detrás de cada una, menos de la última
            }
        }
        System.out.println("Globales, de mayor a menor: " + texto);
    }

    /**
     * Escribe las valoraciones en formato CSV: una por línea, con las notas separadas por ;.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     */
    public static void mostrarCsv(int[][] notas, int total) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;
        }
        System.out.println("Valoraciones en CSV (docente;materiales;clases):");
        for (int fila = 0; fila < total; fila++) {
            System.out.println(Calculos.lineaCsv(notas[fila]));
        }
    }
}
```

`Calculos.java`:

```java
package dam;

/**
 * Las cuentas de valora. Aquí no hay Scanner ni println:
 * cada método recibe datos y devuelve un resultado. Los usa Menu.
 *
 * Las notas están en una matriz: una fila por valoración y una columna por categoría.
 * Solo cuentan las primeras «total» filas: las demás aún están vacías.
 * Los pesos están en un array: uno por categoría, en el mismo orden que las columnas.
 */
public class Calculos {

    /** Cuántas estrellas tiene la escala: una por cada nota, del 1 al 5. */
    public static final int ESTRELLAS = 5;

    /**
     * Las notas de una columna, como texto: "4, 5, 3".
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param categoria la columna
     * @return las notas separadas por comas
     */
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

    /**
     * La media de una columna: su suma entre el número de valoraciones.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param categoria la columna
     * @return la media, con decimales: (double) evita la división entera
     */
    public static double media(int[][] notas, int total, int categoria) {
        int suma = 0;
        for (int fila = 0; fila < total; fila++) {
            suma = suma + notas[fila][categoria];
        }
        return (double) suma / total;
    }

    /**
     * Redondea a un decimal: 3.8333 → 3.8.
     *
     * @param numero el número que se redondea
     * @return el número con un decimal
     */
    public static double redondear(double numero) {
        return Math.round(numero * 10) / 10.0;
    }

    /**
     * Las estrellas de una media: un * por cada estrella y un - por cada una que falta, 3.8 → "****-".
     * Se redondea primero a un decimal, como se muestra: 4.46 se ve 4.5 y da 5 estrellas.
     *
     * @param media la media, sin redondear
     * @return cinco caracteres, * o -
     */
    public static String estrellas(double media) {
        int llenas = (int) Math.round(redondear(media));   // Math.round devuelve un long
        return estrellas(llenas, ESTRELLAS);
    }

    /**
     * Las estrellas, de forma recursiva: el primer carácter y, detrás, las estrellas que quedan.
     * estrellas(4, 5) es "*" + estrellas(3, 4) … hasta estrellas(0, 0), que es "".
     *
     * @param llenas cuántas estrellas llenas quedan por escribir
     * @param quedan cuántos caracteres quedan por escribir
     * @return quedan caracteres: primero los *, después los -
     */
    public static String estrellas(int llenas, int quedan) {
        if (quedan == 0) {
            return "";                                       // caso base: no queda nada
        }
        if (llenas > 0) {
            return "*" + estrellas(llenas - 1, quedan - 1);  // una llena, y el resto
        }
        return "-" + estrellas(0, quedan - 1);               // una vacía, y el resto
    }

    /**
     * La suma de todos los pesos.
     *
     * @param pesos los pesos de las categorías
     * @return la suma
     */
    public static int sumaPesos(int[] pesos) {
        int suma = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            suma = suma + pesos[categoria];
        }
        return suma;
    }

    /**
     * Lo que cuenta una categoría en la global, en porcentaje: con pesos 2, 1 y 1, la primera es el 50 %.
     *
     * @param pesos los pesos de las categorías
     * @param categoria la posición de la categoría
     * @return el porcentaje, de 0 a 100
     */
    public static double porcentaje(int[] pesos, int categoria) {
        return 100.0 * pesos[categoria] / sumaPesos(pesos);
    }

    /**
     * La valoración global: cada media por su peso, todo sumado y dividido entre la suma de los pesos.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     * @return la global ponderada
     */
    public static double global(int[][] notas, int total, int[] pesos) {
        double sumaPonderada = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            sumaPonderada = sumaPonderada + media(notas, total, categoria) * pesos[categoria];
        }
        return sumaPonderada / sumaPesos(pesos);
    }

    /**
     * La global de una sola valoración, con las tres notas de su fila.
     *
     * @param fila una fila de la matriz: las notas de una valoración
     * @param pesos los pesos de las categorías
     * @return la global de esa valoración
     */
    public static double globalDe(int[] fila, int[] pesos) {
        int sumaPonderada = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            sumaPonderada = sumaPonderada + fila[categoria] * pesos[categoria];
        }
        return (double) sumaPonderada / sumaPesos(pesos);
    }

    /**
     * La fila de la valoración con la global más alta. Empieza suponiendo que es la fila 0
     * y la compara con cada una de las demás. Con > (y no >=), en un empate se queda la primera.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     * @return la fila de la mejor valoración
     */
    public static int mejor(int[][] notas, int total, int[] pesos) {
        int mejorFila = 0;
        for (int fila = 1; fila < total; fila++) {
            if (globalDe(notas[fila], pesos) > globalDe(notas[mejorFila], pesos)) {
                mejorFila = fila;
            }
        }
        return mejorFila;
    }

    /**
     * La global de cada valoración, en un array nuevo del tamaño justo: una por fila rellena.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     * @return un array con total globales, en el orden de las filas
     */
    public static double[] globales(int[][] notas, int total, int[] pesos) {
        double[] resultado = new double[total];
        for (int fila = 0; fila < total; fila++) {
            resultado[fila] = globalDe(notas[fila], pesos);
        }
        return resultado;
    }

    /**
     * Una valoración en formato CSV: sus notas separadas por ;, como "4;3;5".
     *
     * @param fila una fila de la matriz
     * @return la línea CSV
     */
    public static String lineaCsv(int[] fila) {
        String linea = "";
        for (int categoria = 0; categoria < fila.length; categoria++) {
            if (categoria > 0) {
                linea = linea + ";";    // el ; va antes de cada nota, menos de la primera
            }
            linea = linea + fila[categoria];
        }
        return linea;
    }
}
```

</details>

## Semana 12 · Importar con expresiones regulares

**Qué se consigue.** Una opción nueva, **8. Importar desde CSV**: se escriben valoraciones como `4;3;5`, una por línea, hasta una línea vacía. Las que tienen el formato correcto se guardan, y de las demás se dice cuál es. Es el programa terminado.

**Lo que hay que saber.**

- Es lo de la actividad [A45 · Expresiones regulares](../../UD4-arrays-cadenas-y-regex/actividades/A45-expresiones-regulares.md). Repasa [los apuntes de expresiones regulares, apartado 2](../../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica), [apartado 3](../../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#3-buscar-dentro-de-un-texto-pattern-y-matcher) y [apartado 4](../../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe).
- `[1-5]` es una cifra del 1 al 5, y los paréntesis hacen un **grupo**: `([1-5]);([1-5]);([1-5])` son tres notas separadas por `;`, cada una en su grupo.
- `Pattern.compile(…)` prepara la expresión una vez; `formato.matcher(linea)` la aplica a una línea, y `matches()` dice si la línea **entera** tiene ese formato. Si lo tiene, `group(1)`, `group(2)` y `group(3)` son las tres notas, como texto.
- Primero se limpia y después se comprueba: `linea.replaceAll("\\s", "")` quita todos los espacios, así que ` 5 ; 1;5` se lee como `5;1;5`.
- `continue` pasa a la siguiente vuelta del bucle sin hacer el resto: una línea no válida se avisa y se salta. Repasa [UD2, apartado 3](../../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return).
- Como en `crearAlAzar`, el método devuelve cuántas ha importado y `main` las suma a `total`.

**Qué hay que hacer.**

1. En `Menu`: la opción 8 en el menú y el método `importarCsv(Scanner teclado, int[][] notas, int total)`. Explica en dos líneas qué hay que escribir y lee líneas hasta una vacía. Cada línea se limpia de espacios y se comprueba con el `Pattern`:
   - si no vale, «  Línea 3 no válida: 4;7;5»;
   - si vale pero no caben más, «  Línea 3: no caben más valoraciones.»;
   - si vale y cabe, sus tres grupos son las notas de la fila libre.
2. En `Principal`: el `case 8`, que suma a `total` lo que devuelve `importarCsv` y dice «3 valoraciones importadas (3 en total).».

**Comprueba que…** escribiendo esto sale. La línea vacía, antes de la opción 2, termina la importación:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
4. Ver la mejor valoración
5. Crear 10 valoraciones al azar
6. Ver las globales ordenadas
7. Exportar en CSV
8. Importar desde CSV
0. Salir
Opción: 8

Escribe una valoración por línea: docente;materiales;clases (por ejemplo, 4;3;5).
Una línea vacía termina.
4;3;5
 5 ; 1;5
4;7;5
  Línea 3 no válida: 4;7;5
hola
  Línea 4 no válida: hola
2;2;2

3 valoraciones importadas (3 en total).

Opción: 2

Valoraciones: 3

Categoría      Peso  Estrellas Media  Notas
===========================================
Docente       33.3%  ****-       3.7  4, 5, 2
Materiales    33.3%  **---       2.0  3, 1, 2
Clases        33.3%  ****-       4.0  5, 5, 2
Global               ***--       3.2  

Opción: 7

Valoraciones en CSV (docente;materiales;clases):
4;3;5
5;1;5
2;2;2

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

<details><summary>Solución de la semana 12</summary>

Calculos.java y FueraDeRangoException.java no cambian.

`Principal.java`:

```java
package dam;

import java.util.Random;
import java.util.Scanner;

/**
 * valora: valoraciones anónimas de docente, materiales y clases, con un menú en la terminal.
 * Las valoraciones y los pesos se guardan en memoria: al salir del programa, se pierden.
 *
 * Aquí solo está main: crea los datos y repite el menú.
 * Lo que hace cada opción está en Menu, y las cuentas, en Calculos.
 */
public class Principal {

    /**
     * Arranca valora: repite el menú hasta elegir 0.
     *
     * @param args no se usan
     */
    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // Una fila por valoración y una columna por categoría:
        // notas[0][1] es la nota de Materiales (columna 1) de la primera valoración (fila 0)
        int[][] notas = new int[Menu.MAX_VALORACIONES][Menu.CATEGORIAS.length];
        int total = 0;          // cuántas valoraciones hay: las filas ya rellenas

        // Un peso por categoría, en el mismo orden que CATEGORIAS. Al empezar, todas cuentan lo mismo
        int[] pesos = {1, 1, 1};

        // Los números al azar de la opción 5. Con la semilla 2627 salen siempre los mismos
        Random azar = new Random(2627);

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
                case 1 -> {
                    if (total == Menu.MAX_VALORACIONES) {
                        System.out.println("No caben más valoraciones: el máximo es " + Menu.MAX_VALORACIONES + ".");
                    } else {
                        Menu.nuevaValoracion(teclado, notas[total]);   // rellena la primera fila libre
                        total++;                                       // total es un int: se cambia aquí, en main
                        System.out.println("Valoración guardada (" + total + " en total).");
                    }
                }
                case 2 -> Menu.mostrarResumen(notas, total, pesos);
                case 3 -> Menu.cambiarPesos(teclado, pesos);
                case 4 -> Menu.mostrarMejor(notas, total, pesos);
                case 5 -> {
                    int creadas = Menu.crearAlAzar(notas, total, azar);
                    total = total + creadas;                           // como en la opción 1: se cambia en main
                    if (creadas == 0) {
                        System.out.println("No caben más valoraciones: el máximo es " + Menu.MAX_VALORACIONES + ".");
                    } else {
                        System.out.println(creadas + " valoraciones creadas al azar (" + total + " en total).");
                    }
                }
                case 6 -> Menu.mostrarOrdenadas(notas, total, pesos);
                case 7 -> Menu.mostrarCsv(notas, total);
                case 8 -> {
                    int importadas = Menu.importarCsv(teclado, notas, total);
                    total = total + importadas;                        // como en la opción 1: se cambia en main
                    System.out.println(importadas + " valoraciones importadas (" + total + " en total).");
                }
                case 0 -> System.out.println("Hasta pronto. Las valoraciones y los pesos no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
```

`Menu.java`:

```java
package dam;

import java.util.Arrays;
import java.util.Random;
import java.util.Scanner;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Lo que se ve de valora: el menú, las preguntas y las respuestas.
 * Lee con Scanner y escribe con println y printf; las cuentas las pide a Calculos.
 * Los datos (las notas, total y los pesos) los crea main y llegan como parámetros.
 */
public class Menu {

    /** Las categorías que se valoran: una columna de la matriz de notas para cada una. */
    public static final String[] CATEGORIAS = {"Docente", "Materiales", "Clases"};

    /** Cuántas valoraciones caben como máximo: las filas de la matriz. Un array no crece. */
    public static final int MAX_VALORACIONES = 30;

    /** Las notas van del 1 al 5. */
    public static final int NOTA_MAXIMA = 5;

    /** Los pesos van del 1 al 10. */
    public static final int PESO_MAXIMO = 10;

    /** Cuántas valoraciones crea de una vez la opción 5. */
    public static final int AL_AZAR = 10;

    /**
     * El formato de cada fila del resumen, para que las columnas queden alineadas:
     * %-12s, un texto en 12 caracteres pegado a la izquierda; %6s, en 6 pegado a la derecha.
     */
    public static final String FILA = "%-12s %6s  %-9s %5s  %s";

    /** Escribe el menú y deja el cursor detrás de «Opción: ». */
    public static void mostrarMenu() {
        System.out.println();
        System.out.println("=== valora ===");
        System.out.println("1. Nueva valoración");
        System.out.println("2. Ver el resumen");
        System.out.println("3. Cambiar los pesos");
        System.out.println("4. Ver la mejor valoración");
        System.out.println("5. Crear 10 valoraciones al azar");
        System.out.println("6. Ver las globales ordenadas");
        System.out.println("7. Exportar en CSV");
        System.out.println("8. Importar desde CSV");
        System.out.println("0. Salir");
        System.out.print("Opción: ");
    }

    /**
     * Pregunta hasta que se escribe un entero entre minimo y maximo, y lo devuelve.
     *
     * @param teclado el Scanner con el que se lee
     * @param pregunta lo que se pregunta: "Peso de Docente"
     * @param minimo el número más pequeño que vale
     * @param maximo el número más grande que vale
     * @return el número, entre minimo y maximo
     */
    public static int leerEntero(Scanner teclado, String pregunta, int minimo, int maximo) {
        while (true) {
            System.out.print(pregunta + " (" + minimo + "-" + maximo + "): ");
            try {
                int numero = Integer.parseInt(teclado.nextLine());
                if (numero < minimo || numero > maximo) {
                    throw new FueraDeRangoException(numero + " no vale: tiene que ser del " + minimo + " al " + maximo + ".");
                }
                return numero;      // return sale del método, y con él del bucle
            } catch (NumberFormatException e) {
                System.out.println("  Escribe un número del " + minimo + " al " + maximo + ".");
            } catch (FueraDeRangoException e) {
                System.out.println("  " + e.getMessage());
            }
        }
    }

    /**
     * Pregunta una nota, del 1 al 5. Es leerEntero con los límites de las notas:
     * mismo nombre y otros parámetros, una sobrecarga.
     *
     * @param teclado el Scanner con el que se lee
     * @param pregunta lo que se pregunta: "Docente"
     * @return la nota, del 1 al 5
     */
    public static int leerEntero(Scanner teclado, String pregunta) {
        return leerEntero(teclado, pregunta, 1, NOTA_MAXIMA);
    }

    /**
     * Pide una nota por categoría y la guarda en la fila que recibe.
     * La fila es un array: lo que se guarda aquí queda en la matriz de main.
     *
     * @param teclado el Scanner con el que se lee
     * @param fila la fila libre de la matriz, con una posición por categoría
     */
    public static void nuevaValoracion(Scanner teclado, int[] fila) {
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            fila[categoria] = leerEntero(teclado, CATEGORIAS[categoria]);
        }
    }

    /**
     * El peso de una categoría, en porcentaje y como texto: "33.3%".
     *
     * @param pesos los pesos de las categorías
     * @param categoria la posición de la categoría
     * @return el porcentaje con un decimal y el signo %
     */
    public static String peso(int[] pesos, int categoria) {
        return Calculos.redondear(Calculos.porcentaje(pesos, categoria)) + "%";
    }

    /**
     * Escribe el resumen: una fila por categoría, con su peso, sus estrellas, su media y sus notas,
     * y la global ponderada. Las cuentas las hace Calculos.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     */
    public static void mostrarResumen(int[][] notas, int total, int[] pesos) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;             // termina el método aquí
        }
        double global = Calculos.global(notas, total, pesos);
        // Lo que el programa da por supuesto: con notas del 1 al 5, la global también lo está
        assert global >= 1 && global <= NOTA_MAXIMA : "la global tiene que estar entre 1 y " + NOTA_MAXIMA;

        System.out.println("Valoraciones: " + total);
        System.out.println();
        String cabecera = String.format(FILA, "Categoría", "Peso", "Estrellas", "Media", "Notas");
        System.out.println(cabecera);
        System.out.println("=".repeat(cabecera.length()));
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            double media = Calculos.media(notas, total, categoria);
            System.out.printf(FILA + "%n", CATEGORIAS[categoria], peso(pesos, categoria),
                    Calculos.estrellas(media), "" + Calculos.redondear(media), Calculos.unir(notas, total, categoria));
        }
        System.out.printf(FILA + "%n", "Global", "", Calculos.estrellas(global), "" + Calculos.redondear(global), "");
    }

    /**
     * Muestra los pesos de ahora y pide uno nuevo, del 1 al 10, para cada categoría.
     * Como la fila en nuevaValoracion, pesos es un array: lo que se cambia aquí queda en el de main.
     *
     * @param teclado el Scanner con el que se lee
     * @param pesos los pesos de las categorías
     */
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

    /**
     * Muestra la valoración de global más alta, con los pesos de ahora. Si hay empate, la primera.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     */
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

    /**
     * Rellena hasta AL_AZAR filas libres con notas al azar, sin pasar del máximo,
     * y devuelve cuántas ha creado: main las suma a total, porque total es un int.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param azar el generador de números al azar
     * @return cuántas valoraciones ha creado
     */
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

    /**
     * Muestra la global de cada valoración, de mayor a menor.
     * Se ordena una copia: las notas no cambian de sitio.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @param pesos los pesos de las categorías
     */
    public static void mostrarOrdenadas(int[][] notas, int total, int[] pesos) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;
        }
        double[] globales = Calculos.globales(notas, total, pesos);
        Arrays.sort(globales);                       // de menor a mayor
        String texto = "";
        for (int i = globales.length - 1; i >= 0; i--) {   // se recorre al revés: de mayor a menor
            texto = texto + Calculos.redondear(globales[i]);
            if (i > 0) {
                texto = texto + ", ";                // la coma va detrás de cada una, menos de la última
            }
        }
        System.out.println("Globales, de mayor a menor: " + texto);
    }

    /**
     * Escribe las valoraciones en formato CSV: una por línea, con las notas separadas por ;.
     *
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     */
    public static void mostrarCsv(int[][] notas, int total) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;
        }
        System.out.println("Valoraciones en CSV (docente;materiales;clases):");
        for (int fila = 0; fila < total; fila++) {
            System.out.println(Calculos.lineaCsv(notas[fila]));
        }
    }

    /**
     * Lee valoraciones en CSV, una por línea, hasta una línea vacía. Cada línea se limpia de espacios
     * y se comprueba con una expresión regular: tres notas del 1 al 5 separadas por ;.
     * Las válidas se guardan en las filas libres; de las demás, se dice cuál es y por qué no se guarda.
     *
     * @param teclado el Scanner con el que se lee
     * @param notas la matriz de notas
     * @param total cuántas filas están rellenas
     * @return cuántas valoraciones ha importado: main las suma a total
     */
    public static int importarCsv(Scanner teclado, int[][] notas, int total) {
        System.out.println("Escribe una valoración por línea: docente;materiales;clases (por ejemplo, 4;3;5).");
        System.out.println("Una línea vacía termina.");
        // Tres grupos, uno por nota: cada uno es una cifra del 1 al 5
        Pattern formato = Pattern.compile("([1-5]);([1-5]);([1-5])");
        int importadas = 0;
        int numeroLinea = 0;
        while (true) {
            String linea = teclado.nextLine().replaceAll("\\s", "");   // sin espacios: " 4; 3 ;5" → "4;3;5"
            if (linea.isEmpty()) {
                break;                          // la línea vacía termina
            }
            numeroLinea++;
            Matcher partes = formato.matcher(linea);
            if (!partes.matches()) {
                System.out.println("  Línea " + numeroLinea + " no válida: " + linea);
                continue;                       // a la línea siguiente
            }
            if (total + importadas == MAX_VALORACIONES) {
                System.out.println("  Línea " + numeroLinea + ": no caben más valoraciones.");
                continue;
            }
            for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
                // group(1) es la primera nota, group(2) la segunda y group(3) la tercera
                notas[total + importadas][categoria] = Integer.parseInt(partes.group(categoria + 1));
            }
            importadas++;
        }
        return importadas;
    }
}
```

</details>

## Semana 13 · Probar el programa

**Qué se consigue.** El programa terminado, comprobado con una tabla de casos de prueba normales, límites y erróneos.

**Lo que hay que saber.**

- Un programa se prueba con **casos de prueba**: una entrada preparada y la salida que se espera. Hay que probar los casos **normales**, los **límites** (el vacío, el máximo) y los **erróneos** (letras donde va un número, un número fuera de rango, una línea mal escrita). Repasa [UD2, apartado 5](../../UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa) y [«La tabla de casos de prueba»](../../UD2-control-de-flujo-y-excepciones/apuntes.md#la-tabla-de-casos-de-prueba).
- Al programa se le puede dar todo lo que se escribiría, de una vez, con la orden `printf` de la terminal y una tubería (`|`): `printf` escribe el texto, `\n` es cada **Intro**, y `|` se lo pasa a `java` como si se escribiera en el teclado. Así una prueba se repite igual siempre.

**Qué hay que hacer.** Ejecuta cada caso y compara lo que sale con lo que se espera. La primera prueba, por ejemplo:

```bash
printf '2\n0\n' | java -ea -cp bin dam.Principal
```

| Nº | Tipo | Se escribe | Se espera |
|---|---|---|---|
| 1 | Límite | `2`, `4`, `6`, `7` sin valoraciones | «Aún no hay valoraciones.» en las cuatro |
| 2 | Normal | Una valoración 4, 3, 5 y el resumen | Las medias 4.0, 3.0 y 5.0, y la global 4.0 `****-` |
| 3 | Erróneo | `hola` y `9` en el menú | «Opción no válida: elige una del menú.» las dos veces |
| 4 | Erróneo | `cuatro` y `0` como nota | «  Escribe un número del 1 al 5.» y «  0 no vale: tiene que ser del 1 al 5.»; vuelve a preguntar |
| 5 | Límite | Las notas 1 y 5 | Se aceptan |
| 6 | Límite | Tres veces la opción 5, y otra más | 10, 20 y 30 en total; la cuarta, «No caben más valoraciones: el máximo es 30.» |
| 7 | Erróneo | Pesos `0` y `11` | «  0 no vale: tiene que ser del 1 al 10.» y lo mismo con 11 |
| 8 | Normal | Pesos 3, 1 y 1 con las valoraciones 4, 3, 5 y 5, 1, 5 | La mejor es la nº 2, con global 4.2 |
| 9 | Erróneo | En la importación, `4;7;5`, `4;3` y `a;b;c` | Las tres, «no válida», con su número de línea |
| 10 | Normal | Exportar y volver a importar lo exportado | Las mismas notas, dos veces |

**Comprueba que…** cada caso da lo que se espera. Por ejemplo, el caso 6:

```
=== valora ===
1. Nueva valoración
2. Ver el resumen
3. Cambiar los pesos
4. Ver la mejor valoración
5. Crear 10 valoraciones al azar
6. Ver las globales ordenadas
7. Exportar en CSV
8. Importar desde CSV
0. Salir
Opción: 5

10 valoraciones creadas al azar (10 en total).

Opción: 5

10 valoraciones creadas al azar (20 en total).

Opción: 5

10 valoraciones creadas al azar (30 en total).

Opción: 5

No caben más valoraciones: el máximo es 30.

Opción: 0

Hasta pronto. Las valoraciones y los pesos no se guardan al salir.
```

El programa no cambia esta semana.

## Si algo falla

| Síntoma | Qué mirar |
|---|---|
| `error: class Menu is public, should be declared in a file named Menu.java` | Cada clase pública va en su archivo, con el mismo nombre, en `src/dam` |
| `error: cannot find symbol` al llamar a un método de otra clase | Que lleve el nombre de la clase delante (`Menu.leerEntero`, `Calculos.media`) y que esté escrito igual, con mayúsculas y minúsculas |
| `Error: Could not find or load main class dam.Principal` | Que se compile y se ejecute desde la carpeta `valora`, con `-d bin` y `-cp bin`, y que el nombre sea `dam.Principal` |
| `unreported exception FueraDeRangoException; must be caught or declared to be thrown` | El `throw` tiene que estar dentro de un `try` con su `catch (FueraDeRangoException e)` |
| La media sale sin decimales (4.0 en lugar de 4.5) | El `(double)` delante de la suma: sin él, la división es entera |
| La aserción no hace nada | Que se ejecute con `java -ea` |
| Las medias cuentan valoraciones que no existen | Que los bucles de las filas vayan de 0 a `total - 1`, no hasta 30 |
| `ArrayIndexOutOfBoundsException: Index 30 out of bounds for length 30` | Que la opción 1 compruebe `total == Menu.MAX_VALORACIONES` antes de guardar, y que `crearAlAzar` e `importarCsv` no pasen de 30 |
| Una línea como `4;3;5` sale «no válida» | Que se quiten los espacios antes de comprobarla y que la expresión sea `([1-5]);([1-5]);([1-5])`, con `matches()` |
| `javadoc` avisa `no comment` | Falta el `/** … */` de alguna clase o método público |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | El proyecto está en `~/dam/prog/valora`, con `Principal.java`, `Menu.java`, `Calculos.java` y `FueraDeRangoException.java` en `src/dam`, y compila sin errores con `javac -d bin src/dam/*.java` |
| 2 | Cada semana, la salida coincide con la de su «Comprueba que…» |
| 3 | El menú se repite y no se rompe con letras ni con opciones que no existen |
| 4 | Una nota o un peso fuera de rango se avisa con `FueraDeRangoException` y su mensaje |
| 5 | Con `java -ea`, la aserción del resumen se comprueba |
| 6 | `javadoc -d doc src/dam/*.java` genera la documentación sin avisos |
| 7 | El resumen es la tabla de R8, con la global ponderada |
| 8 | Las opciones 4 a 8 cumplen R9 y R10 |
| 9 | La tabla de casos de prueba de la semana 13 da lo que se espera |
| 10 | Sabes decir en qué clase y en qué método está cada cosa, y qué habría que tocar para añadir una categoría o una opción |

## Calificación

valora es una actividad más: cuenta en la nota de actividades, como las demás.

- **Instalada:** el proyecto está en el ordenador, en `~/dam/prog/valora`, compila y cumple la lista final de comprobaciones.
- **Entendida:** los cuestionarios de cada unidad tienen preguntas sobre lo que se ha añadido a valora en sus semanas.
- La prueba práctica del examen final es una ampliación de valora.
