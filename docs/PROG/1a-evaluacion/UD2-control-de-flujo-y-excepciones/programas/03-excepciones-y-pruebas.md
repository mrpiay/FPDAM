# PROG · Programa guiado · Excepciones y pruebas

**Para descargar:** el [proyecto terminado](03-excepciones-y-pruebas.zip), con la carpeta `leer-notas` tal como queda al final del paso 5, con el aviso corregido, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`leer-notas`**, un programa en Java que pide tres notas, calcula su media y dice si se aprueba. Si se escribe algo que no es una nota (`siete`, `7,5`, un `15` o nada), avisa y la vuelve a pedir, en lugar de terminar con un error.

El objetivo no es solo que el programa funcione, sino aprender qué es una **excepción**, cómo se recoge con **`try-catch`** y cómo se **prueba** un programa con una tabla de casos de prueba, incluidos los casos límite. Todo va en el `main`.

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**, como en la UD1.

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué hace el programa y qué puede salir mal.
- **Parte 2. Implementación paso a paso:** se crea el proyecto, se protege la lectura y se prueba. Después de cada paso se compila, se ejecuta y se comprueba la salida.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Qué puede salir mal](#2-qué-puede-salir-mal)
  - [3. Cómo se organiza el código](#3-cómo-se-organiza-el-código)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 1 · Crear el proyecto y ver una excepción](#paso-1--crear-el-proyecto-y-ver-una-excepción)
  - [Paso 2 · Recoger la excepción: `try-catch`](#paso-2--recoger-la-excepción-try-catch)
  - [Paso 3 · Preguntar hasta que la nota valga](#paso-3--preguntar-hasta-que-la-nota-valga)
  - [Paso 4 · Tres notas y la media](#paso-4--tres-notas-y-la-media)
  - [Paso 5 · Probar con una tabla de casos](#paso-5--probar-con-una-tabla-de-casos)
- [Si algo falla](#si-algo-falla)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

El programa pide tres notas, de 0 a 10 y con decimales si hace falta, y escribe la media, con dos decimales, y `Aprobado` si es 5 o más, o `Suspenso` si no:

```
Nota 1 (0-10): 7
Nota 2 (0-10): 5
Nota 3 (0-10): 8
Media: 6.67
Aprobado
```

En esta guía, lo que escribe la persona va detrás de los dos puntos (`:`) de cada pregunta, y después se pulsa **Intro**. Lo demás lo escribe el programa.

## 2. Qué puede salir mal

| Lo que se escribe | Qué pasa sin protegerse | Qué debe hacer el programa |
|---|---|---|
| `siete` | `Double.parseDouble` no puede convertirlo: lanza `NumberFormatException` y el programa termina | Avisar de que no es un número y volver a pedir la nota |
| `7,5` | Lo mismo: en Java, los decimales van con **punto** | Avisar, y decir que los decimales van con punto |
| Nada (solo **Intro**) | Lo mismo: una línea vacía no es un número | Avisar y volver a pedir la nota |
| `15` o `-1` | Se acepta, y la media sale mal | Avisar de que tiene que estar entre 0 y 10 y volver a pedirla |

## 3. Cómo se organiza el código

Una sola clase, `Notas`, en el paquete `excepciones`, con todo el código en el `main`:

```
leer-notas/
└── src/
    └── excepciones/
        └── Notas.java   el main: lee las tres notas y calcula la media
```

La lectura de cada nota es un bucle que se repite hasta que la nota vale, con un `try-catch` dentro. Las tres notas se leen con un `for` que da tres vueltas.

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto y ver una excepción

**Qué se consigue.** El proyecto `leer-notas`, con un programa que lee una nota y se rompe con una excepción si no es un número.

**Lo que hay que saber.**

- Un error durante la ejecución es una **excepción**. Si nadie la recoge, el programa termina ahí: en este paso, `Has escrito` no llega a salir ([apartado 4](../apuntes.md#4-excepciones-try-catch)).
- La primera línea del mensaje dice el **tipo**, `NumberFormatException`, y el texto que la causó, `"siete"`.
- Las líneas `at` del mensaje dicen por dónde pasaba el programa. Las de `java.base` son de dentro de Java, y pueden cambiar según la versión. La que interesa es la del archivo propio, la última: `Notas.java:13`, la línea 13, la del `parseDouble`.

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/leer-notas/src/excepciones
cd ~/dam/prog/leer-notas
code .
```

Crea `src/excepciones/Notas.java`, de momento sin ninguna protección:

```java
package excepciones;

import java.util.Scanner;

// Lee notas sin romperse cuando se escribe algo que no es un número
public class Notas {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // Una nota, con decimales
        System.out.print("Nota (0-10): ");
        double nota = Double.parseDouble(teclado.nextLine());
        System.out.println("Has escrito " + nota);
    }
}
```

Desde la carpeta `leer-notas/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/excepciones/*.java
java -cp bin excepciones.Notas
```

**Comprueba que…** con `7.5`, sale:

```
Nota (0-10): 7.5
Has escrito 7.5
```

Ahora ejecuta otra vez y escribe `siete`. El programa termina con este mensaje:

```
Nota (0-10): siete
Exception in thread "main" java.lang.NumberFormatException: For input string: "siete"
	at java.base/jdk.internal.math.FloatingDecimal.check(FloatingDecimal.java:2324)
	at java.base/jdk.internal.math.FloatingDecimal.readJavaFormatString(FloatingDecimal.java:1928)
	at java.base/jdk.internal.math.FloatingDecimal.parseDouble(FloatingDecimal.java:110)
	at java.base/java.lang.Double.parseDouble(Double.java:971)
	at excepciones.Notas.main(Notas.java:13)
```

Prueba también con `7,5`: sale la misma excepción, con `For input string: "7,5"`, porque en Java los decimales van con punto.

---

## Paso 2 · Recoger la excepción: `try-catch`

**Qué se consigue.** La excepción se recoge con `try-catch`, y el programa avisa en lugar de romperse.

**Lo que hay que saber.**

- Lo que puede fallar va dentro del **`try`**. Si se lanza una `NumberFormatException`, el resto del `try` no se ejecuta y se salta al **`catch`** de ese tipo ([apartado 4](../apuntes.md#4-excepciones-try-catch)).
- Después del `catch`, el programa **sigue**: por eso sale `Fin del programa.` en los dos casos.
- `e` es la excepción recogida. Aquí no se usa, pero hay que ponerle un nombre.
- `nota` se declara dentro del `try` y solo existe ahí: el `println` que la usa va también dentro.

**Qué hay que hacer.**

Cambia las líneas de la nota, desde el comentario hasta `System.out.println("Has escrito " + nota);`, por:

```java
        // Una nota, con decimales. Si no es un número, se avisa y el programa sigue
        System.out.print("Nota (0-10): ");
        try {
            double nota = Double.parseDouble(teclado.nextLine());
            System.out.println("Has escrito " + nota);
        } catch (NumberFormatException e) {
            System.out.println("No es un número.");
        }
        System.out.println("Fin del programa.");
```

**Comprueba que…** con `7.5`, sale:

```
Nota (0-10): 7.5
Has escrito 7.5
Fin del programa.
```

y que, con `siete`, ya no hay mensaje de error:

```
Nota (0-10): siete
No es un número.
Fin del programa.
```

---

## Paso 3 · Preguntar hasta que la nota valga

**Qué se consigue.** La nota se vuelve a pedir hasta que es un número entre 0 y 10.

**Lo que hay que saber.**

- En cada vuelta se pregunta y se intenta convertir ([Leer un número hasta que sea válido](../apuntes.md#leer-un-número-hasta-que-sea-válido)). Hay tres salidas posibles:
  | Lo que se escribe | Qué se ejecuta | Qué pasa después |
  |---|---|---|
  | Un número entre 0 y 10 | El `break` | Sale del bucle con la nota |
  | Un número fuera de 0-10 | El aviso `Tiene que estar entre 0 y 10.` | El bucle vuelve a preguntar |
  | Algo que no es un número | El `catch`: `No es un número.` | El bucle vuelve a preguntar |
- `nota` se declara **antes** del bucle, porque se usa después. Java acepta el `println` del final porque el único `break` va detrás de darle valor: si se sale del bucle, `nota` ya tiene valor.
- `nota >= 0 && nota <= 10` es el intervalo, con los dos extremos incluidos.

**Qué hay que hacer.**

Avisar está bien, pero el programa se queda sin nota. Lo que hace falta es volver a preguntar hasta que la nota valga: un bucle con el `try-catch` dentro, como en el paso 4 del [programa 02](02-bucles-y-saltos.md#paso-4--saltos-break-y-continue).

Cambia todo lo que hay en el `main` debajo de la línea del `Scanner` por:

```java
        // Se repite la pregunta hasta que la nota sea un número entre 0 y 10
        double nota;
        while (true) {
            System.out.print("Nota (0-10): ");
            try {
                nota = Double.parseDouble(teclado.nextLine());
                if (nota >= 0 && nota <= 10) {
                    break;  // nota válida: se sale del bucle
                }
                System.out.println("  Tiene que estar entre 0 y 10.");
            } catch (NumberFormatException e) {
                System.out.println("  No es un número.");
            }
        }
        System.out.println("Has escrito " + nota);
```

**Comprueba que…** al escribir `siete`, `11`, `-1`, nada (solo **Intro**) y `7.5`, sale:

```
Nota (0-10): siete
  No es un número.
Nota (0-10): 11
  Tiene que estar entre 0 y 10.
Nota (0-10): -1
  Tiene que estar entre 0 y 10.
Nota (0-10): 
  No es un número.
Nota (0-10): 7.5
Has escrito 7.5
```

---

## Paso 4 · Tres notas y la media

**Qué se consigue.** Tres notas leídas sin que el programa se rompa, con su media y si se aprueba.

**Lo que hay que saber.**

- La lectura es la del paso 3, con cuatro espacios más de sangría y el número de la nota en la pregunta: `"Nota " + i + " (0-10): "`.
- El `break` sale del `while (true)`, el bucle más cercano, no del `for` ([apartado 3](../apuntes.md#3-saltar-break-continue-y-return)): después se suma la nota y el `for` pasa a la siguiente.
- `suma` es un acumulador ([Contadores, acumuladores y centinela](../apuntes.md#contadores-acumuladores-y-centinela)): se declara antes del `for` y cada nota válida se suma con `suma += nota`.

**Qué hay que hacer.**

La lectura del paso 3 sirve para una nota. Para tres, va dentro de un `for` que da tres vueltas, y cada nota se suma a un acumulador. Deja `Notas.java` así:

```java
package excepciones;

import java.util.Scanner;

// Lee notas sin romperse cuando se escribe algo que no es un número
public class Notas {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // Tres notas: para cada una, la lectura que se repite hasta que sea válida
        double suma = 0;
        for (int i = 1; i <= 3; i++) {
            // Se repite la pregunta hasta que la nota sea un número entre 0 y 10
            double nota;
            while (true) {
                System.out.print("Nota " + i + " (0-10): ");
                try {
                    nota = Double.parseDouble(teclado.nextLine());
                    if (nota >= 0 && nota <= 10) {
                        break;  // nota válida: se sale del bucle
                    }
                    System.out.println("  Tiene que estar entre 0 y 10.");
                } catch (NumberFormatException e) {
                    System.out.println("  No es un número.");
                }
            }
            suma += nota;
        }

        // La media, con dos decimales, y si se aprueba
        double media = suma / 3;
        System.out.println("Media: " + Math.round(media * 100) / 100.0);
        if (media >= 5) {
            System.out.println("Aprobado");
        } else {
            System.out.println("Suspenso");
        }
    }
}
```

**Comprueba que…** con `7`, `5` y `8`, sale:

```
Nota 1 (0-10): 7
Nota 2 (0-10): 5
Nota 3 (0-10): 8
Media: 6.67
Aprobado
```

y que una nota mal escrita se vuelve a pedir con el mismo número. Con `7`, `siete`, `15`, `5` y `8`:

```
Nota 1 (0-10): 7
Nota 2 (0-10): siete
  No es un número.
Nota 2 (0-10): 15
  Tiene que estar entre 0 y 10.
Nota 2 (0-10): 5
Nota 3 (0-10): 8
Media: 6.67
Aprobado
```

---

## Paso 5 · Probar con una tabla de casos

**Qué se consigue.** El programa, probado con una tabla de casos normales, límites y erróneos, y corregido donde falla.

**Lo que hay que saber.**

- Que funcione con `7`, `5` y `8` no basta. Un programa se prueba con **casos de prueba** preparados antes, en una tabla: la entrada, la salida esperada y, al probar, la salida obtenida ([Probar un programa](../apuntes.md#5-probar-un-programa) y [La tabla de casos de prueba](../apuntes.md#la-tabla-de-casos-de-prueba)).
- Hay que probar los casos **normales**, los **límites** (los valores del borde) y los **erróneos**.

**Qué hay que hacer.**

**5.1 · Los casos.** Estos son los casos para `Notas`, con lo que se espera de cada uno:

| Nº | Tipo | Entrada | Salida esperada |
|---|---|---|---|
| 1 | Normal | `7`, `5`, `8` | `Media: 6.67` y `Aprobado` |
| 2 | Límite: aprobado justo | `5`, `5`, `5` | `Media: 5.0` y `Aprobado` |
| 3 | Límite: justo por debajo | `5`, `5`, `4.97` | `Media: 4.99` y `Suspenso` |
| 4 | Límite: la nota mínima | `0`, `0`, `0` | `Media: 0.0` y `Suspenso` |
| 5 | Límite: la nota máxima | `10`, `10`, `10` | `Media: 10.0` y `Aprobado` |
| 6 | Erróneo: fuera de 0-10 | `11`, `-1`, y después `6`, `6`, `6` | Dos veces `Tiene que estar entre 0 y 10.`, y `Media: 6.0` y `Aprobado` |
| 7 | Erróneo: texto | `siete`, y después `6`, `6`, `6` | `No es un número.`, y `Media: 6.0` y `Aprobado` |
| 8 | Erróneo: vacío | Solo **Intro**, y después `6`, `6`, `6` | `No es un número.`, y `Media: 6.0` y `Aprobado` |
| 9 | Erróneo: decimal con coma | `7,5`, y después `7.5`, `7.5`, `7.5` | Un aviso que diga que los decimales van con punto, y `Media: 7.5` y `Aprobado` |

Los casos 2 y 3 prueban el borde del aprobado: el 5 justo y un poco menos. Los casos 4 y 5, los extremos que se aceptan, y el 6, los que quedan justo fuera.

**5.2 · Probar sin teclear.** Cada caso se puede ejecutar de una vez con la orden `printf` de la terminal (no es el `printf` de Java, aunque se llame igual) y una tubería (`|`): `printf` escribe la entrada, `\n` es cada **Intro**, y `|` se la pasa al programa como si se tecleara. Los nueve casos, en orden:

```bash
printf '7\n5\n8\n' | java -cp bin excepciones.Notas
printf '5\n5\n5\n' | java -cp bin excepciones.Notas
printf '5\n5\n4.97\n' | java -cp bin excepciones.Notas
printf '0\n0\n0\n' | java -cp bin excepciones.Notas
printf '10\n10\n10\n' | java -cp bin excepciones.Notas
printf '11\n-1\n6\n6\n6\n' | java -cp bin excepciones.Notas
printf 'siete\n6\n6\n6\n' | java -cp bin excepciones.Notas
printf '\n6\n6\n6\n' | java -cp bin excepciones.Notas
printf '7,5\n7.5\n7.5\n7.5\n' | java -cp bin excepciones.Notas
```

Con la tubería, lo que se escribe no aparece en la pantalla, así que las preguntas salen seguidas, en la misma línea. Por ejemplo, el caso 3 da:

```
Nota 1 (0-10): Nota 2 (0-10): Nota 3 (0-10): Media: 4.99
Suspenso
```

y el caso 6:

```
Nota 1 (0-10):   Tiene que estar entre 0 y 10.
Nota 1 (0-10):   Tiene que estar entre 0 y 10.
Nota 1 (0-10): Nota 2 (0-10): Nota 3 (0-10): Media: 6.0
Aprobado
```

**5.3 · Lo obtenido.** Al ejecutar los nueve casos, la tabla queda así:

| Nº | Salida esperada | Salida obtenida | ¿Pasa? |
|---|---|---|---|
| 1 | `Media: 6.67` y `Aprobado` | La misma | Sí |
| 2 | `Media: 5.0` y `Aprobado` | La misma | Sí |
| 3 | `Media: 4.99` y `Suspenso` | La misma | Sí |
| 4 | `Media: 0.0` y `Suspenso` | La misma | Sí |
| 5 | `Media: 10.0` y `Aprobado` | La misma | Sí |
| 6 | Dos avisos de 0-10, y `Media: 6.0` y `Aprobado` | La misma | Sí |
| 7 | `No es un número.`, y `Media: 6.0` y `Aprobado` | La misma | Sí |
| 8 | `No es un número.`, y `Media: 6.0` y `Aprobado` | La misma | Sí |
| 9 | Un aviso de que los decimales van con punto, y `Media: 7.5` y `Aprobado` | `No es un número.`, y `Media: 7.5` y `Aprobado` | **No** |

El caso 9 no pasa: la media está bien, pero el aviso no dice qué está mal, y quien escribe `7,5` no sabe por qué no vale. Se corrige el programa: en el `catch` de `Notas.java`, cambia la línea del aviso por:

```java
                    System.out.println("  No es un número. Los decimales van con punto: 7.5");
```

Compila y repite el caso 9:

```bash
printf '7,5\n7.5\n7.5\n7.5\n' | java -cp bin excepciones.Notas
```

**Comprueba que…** ahora sale:

```
Nota 1 (0-10):   No es un número. Los decimales van con punto: 7.5
Nota 1 (0-10): Nota 2 (0-10): Nota 3 (0-10): Media: 7.5
Aprobado
```

y que, al repetir los otros ocho casos, siguen pasando (en el 7 y el 8 sale ahora el aviso nuevo). Después de cada cambio, se repiten **todos** los casos, no solo el que fallaba: así se comprueba que el cambio no ha roto nada.

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| Sigue saliendo `Exception in thread "main" java.lang.NumberFormatException` | Que el `parseDouble` esté **dentro** del `try`, y que el `catch` sea de `NumberFormatException` |
| `variable nota might not have been initialized` | Que el `if` con el `break` vaya **dentro** del `try`, después de `nota = Double.parseDouble(...)`. Fuera del `try`, si la conversión falla, `nota` se queda sin valor |
| `cannot find symbol` con `nota` después del bucle | Que `nota` se declare antes del `while (true)`, no dentro del `try` |
| Con una nota mal escrita pide la siguiente, en lugar de repetir la misma | Que la lectura esté dentro de un `while (true)`, y que solo el `break` lo termine |
| `printf: -1: invalid option` | `printf` toma el `-` del principio como una opción. Que el texto no empiece por `-` (en el caso 6 va primero el `11`), o se escribe `printf -- '-1\n...'` |
| `NoSuchElementException: No line found` al probar con `printf` | Faltan líneas en la entrada: el programa pide más notas de las que se le dan. Que cada caso termine con tres notas válidas |
| `Could not find or load main class` | Que se ejecute desde la carpeta `leer-notas/` y con el nombre completo: `excepciones.Notas` |
| Las tildes salen mal en la terminal de Windows («n�mero») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin excepciones.Notas`. En la terminal de Linux salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| Con letras, el programa del paso 1 termina con `NumberFormatException` (paso 1) |  |
| Con `try-catch`, avisa en lugar de romperse (paso 2) |  |
| Con `siete`, `11`, `-1` y nada, vuelve a pedir la nota; con `7.5`, sigue (paso 3) |  |
| Con `7`, `5` y `8`, sale la media y si se aprueba (paso 4) |  |
| Todos los casos de la tabla del paso 5 dan la salida esperada (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Añade la calificación `Sobresaliente`: si la media es 9 o más, sale `Sobresaliente` en lugar de `Aprobado`. Después, añade a la tabla del paso 5 los dos casos del límite nuevo y vuelve a pasar **todos** los casos.

**Pista.** Es un `else if` más, y el orden importa: la condición más exigente, `media >= 9`, va primero. Los casos límite son los mismos que los del aprobado, pero en el 9: `9`, `9`, `9` y `9`, `9`, `8.97`. Al repetir los nueve casos de antes, uno ya no da lo esperado: hay que decidir si lo que está mal es el programa o la tabla.

**Debe salir**, con los dos casos nuevos:

```bash
printf '9\n9\n9\n' | java -cp bin excepciones.Notas
printf '9\n9\n8.97\n' | java -cp bin excepciones.Notas
```

```
Nota 1 (0-10): Nota 2 (0-10): Nota 3 (0-10): Media: 9.0
Sobresaliente
```

```
Nota 1 (0-10): Nota 2 (0-10): Nota 3 (0-10): Media: 8.99
Aprobado
```

<details>
<summary>Solución</summary>

El final del `main` queda así:

```java
        if (media >= 9) {
            System.out.println("Sobresaliente");
        } else if (media >= 5) {
            System.out.println("Aprobado");
        } else {
            System.out.println("Suspenso");
        }
```

Las dos filas nuevas de la tabla:

| Nº | Tipo | Entrada | Salida esperada |
|---|---|---|---|
| 10 | Límite: sobresaliente justo | `9`, `9`, `9` | `Media: 9.0` y `Sobresaliente` |
| 11 | Límite: justo por debajo | `9`, `9`, `8.97` | `Media: 8.99` y `Aprobado` |

- Si `media >= 5` fuera primero, un 9.0 también lo cumpliría, y saldría `Aprobado`: la primera condición que se cumple es la que se ejecuta.
- Al repetir los casos, el **5** (`10`, `10`, `10`) da ahora `Media: 10.0` y `Sobresaliente`, y la tabla esperaba `Aprobado`. El programa está bien: hace lo que pide el cambio. Lo que hay que corregir es la salida esperada del caso 5 en la tabla. Por eso, después de cada cambio, se repiten todos los casos y se revisan también los que esperaban algo que ya no vale.
- Los otros ocho casos siguen pasando: ninguno tiene una media de 9 o más.

</details>

## Más práctica

Tres programas que leen números sin romperse, con `try-catch`. Cada uno va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/excepciones/`; se compila y se ejecuta como en el paso 1, con el nombre de su clase (`java -cp bin excepciones.AlgunDiez`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. ¿Hubo algún 10?

Escribe el programa **`algun-diez`** (clase `AlgunDiez`): lee notas de 0 a 10, que pueden tener decimales, hasta que se escribe `-1`, y al final dice si alguna de las notas fue un 10. Si se escribe algo que no es un número, avisa con `No es un número.`; si es un número fuera de 0-10 (y no es el `-1`), con `Tiene que estar entre 0 y 10.`. En los dos casos, sigue pidiendo notas.

**Debe salir**, con `7`, `siete`, `10`, `12` y `-1`:

```
Nota (0-10, -1 para terminar): 7
Nota (0-10, -1 para terminar): siete
  No es un número.
Nota (0-10, -1 para terminar): 10
Nota (0-10, -1 para terminar): 12
  Tiene que estar entre 0 y 10.
Nota (0-10, -1 para terminar): -1
Hubo algún 10
```

Con `5`, `9.5` y `-1` sale `No hubo ningún 10`, y con `-1` directamente, también.

<details>
<summary>Solución</summary>

`src/excepciones/AlgunDiez.java`:

```java
package excepciones;

import java.util.Scanner;

// algun-diez: lee notas hasta -1 y dice si alguna fue un 10
public class AlgunDiez {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        boolean hayDiez = false;

        while (true) {
            System.out.print("Nota (0-10, -1 para terminar): ");
            try {
                double nota = Double.parseDouble(teclado.nextLine());
                if (nota == -1) {
                    break;  // el centinela: se termina de leer
                }
                if (nota < 0 || nota > 10) {
                    System.out.println("  Tiene que estar entre 0 y 10.");
                } else if (nota == 10) {
                    hayDiez = true;
                }
            } catch (NumberFormatException e) {
                System.out.println("  No es un número.");
            }
        }

        if (hayDiez) {
            System.out.println("Hubo algún 10");
        } else {
            System.out.println("No hubo ningún 10");
        }
    }
}
```

- `hayDiez` es una variable `boolean` que empieza en `false` y pasa a `true` en cuanto aparece un 10. Después ya no vuelve a `false`.
- El `-1` se mira **antes** que el rango: si no, `-1` daría `Tiene que estar entre 0 y 10.` y el bucle no terminaría nunca.
- Si `parseDouble` lanza `NumberFormatException`, el resto del `try` no se ejecuta: se salta al `catch`, se avisa, y el `while` vuelve a preguntar.

</details>

### 2. Mayores que el anterior

Escribe el programa **`mayores-que-el-anterior`** (clase `Mayores`): lee un número inicial y después más números enteros, hasta que se escribe un `0`. Cada número tiene que ser mayor que el anterior; si no lo es, cuenta como fallo y se avisa. Al terminar, escribe cuántos números se han introducido, sin contar el `0`, y cuántos han fallado. Lo que no es un número entero no cuenta: se avisa y se vuelve a preguntar.

**Debe salir**, con `20`, `21`, `8`, `15`, `10`, `30` y `0`:

```
Número inicial: 20
Número: 21
Número: 8
  Fallo: no es mayor que 21.
Número: 15
Número: 10
  Fallo: no es mayor que 15.
Número: 30
Número: 0
Total de números introducidos: 6
Números fallados: 2
```

El 15 no es fallo: se compara con el anterior, el 8, aunque el 8 fallara.

<details>
<summary>Solución</summary>

`src/excepciones/Mayores.java`:

```java
package excepciones;

import java.util.Scanner;

// mayores-que-el-anterior: lee números hasta un 0 y cuenta los que no son mayores que el anterior
public class Mayores {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        int anterior = 0;
        boolean primero = true;     // el primer número no se compara con ninguno
        int introducidos = 0;
        int fallados = 0;

        while (true) {
            if (primero) {
                System.out.print("Número inicial: ");
            } else {
                System.out.print("Número: ");
            }
            int n;
            try {
                n = Integer.parseInt(teclado.nextLine());
            } catch (NumberFormatException e) {
                System.out.println("  No es un número entero.");
                continue;           // no cuenta: se vuelve a preguntar
            }
            if (n == 0) {
                break;
            }
            introducidos++;
            if (!primero && n <= anterior) {
                System.out.println("  Fallo: no es mayor que " + anterior + ".");
                fallados++;
            }
            anterior = n;
            primero = false;
        }

        System.out.println("Total de números introducidos: " + introducidos);
        System.out.println("Números fallados: " + fallados);
    }
}
```

- `anterior` guarda el último número leído, haya fallado o no: se actualiza al final de cada vuelta.
- `primero` distingue el número inicial, que se pregunta con otro texto y no se compara con nada.
- En el `catch`, `continue` vuelve al principio del `while` sin contar nada. Con `veinte`, `20`, `2.5`, `21` y `0` salen dos avisos, `Total de números introducidos: 2` y `Números fallados: 0`.
- «Mayor» es `>`: un número igual al anterior también es fallo, por eso la condición es `n <= anterior`.

</details>

### 3. La potencia, con su tabla de casos

Escribe el programa **`potencia`** (clase `Potencia`): lee dos enteros, la base A y el exponente B, y calcula A elevado a B multiplicando A por sí mismo B veces, con un bucle, sin `Math.pow`. El exponente tiene que ser 0 o más; las dos lecturas se repiten hasta que sean válidas.

**Debe salir**, con `2` y `10`:

```
Base: 2
Exponente (0 o más): 10
2 elevado a 10 = 1024
```

Después, prepara una tabla de casos de prueba ([apuntes, «La tabla de casos de prueba»](../apuntes.md#la-tabla-de-casos-de-prueba)) con al menos un caso normal, los límites del exponente (0 y 1), una base negativa y dos erróneos (un exponente negativo y un texto), y pruébalos todos.

<details>
<summary>Solución</summary>

`src/excepciones/Potencia.java`:

```java
package excepciones;

import java.util.Scanner;

// potencia: A elevado a B multiplicando, sin Math.pow, con lecturas que no se rompen
public class Potencia {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // La base: cualquier entero
        int a;
        while (true) {
            System.out.print("Base: ");
            try {
                a = Integer.parseInt(teclado.nextLine());
                break;
            } catch (NumberFormatException e) {
                System.out.println("  No es un número entero.");
            }
        }

        // El exponente: un entero de 0 o más
        int b;
        while (true) {
            System.out.print("Exponente (0 o más): ");
            try {
                b = Integer.parseInt(teclado.nextLine());
                if (b >= 0) {
                    break;
                }
                System.out.println("  No puede ser negativo.");
            } catch (NumberFormatException e) {
                System.out.println("  No es un número entero.");
            }
        }

        long resultado = 1;
        for (int i = 1; i <= b; i++) {
            resultado *= a;
        }
        System.out.println(a + " elevado a " + b + " = " + resultado);
    }
}
```

| Nº | Tipo | Entrada | Salida esperada |
|---|---|---|---|
| 1 | Normal | `2`, `10` | `2 elevado a 10 = 1024` |
| 2 | Límite: exponente 0 | `7`, `0` | `7 elevado a 0 = 1` |
| 3 | Límite: exponente 1 | `5`, `1` | `5 elevado a 1 = 5` |
| 4 | Normal: base negativa | `-2`, `3` | `-2 elevado a 3 = -8` |
| 5 | Erróneo: exponente negativo | `2`, `-1`, y después `3` | `No puede ser negativo.` y `2 elevado a 3 = 8` |
| 6 | Erróneo: texto | `dos`, y después `2`, `4` | `No es un número entero.` y `2 elevado a 4 = 16` |

Cada caso se prueba sin teclear, con `printf`, como en el paso 5:

```bash
printf '2\n10\n' | java -cp bin excepciones.Potencia
printf '%s\n' -2 3 | java -cp bin excepciones.Potencia
```

- Con exponente 0, el `for` no da ninguna vuelta y queda el `1` del principio: cualquier número elevado a 0 es 1.
- Cuando el texto empieza por `-`, como `-2`, `printf '-2\n3\n'` falla, porque la terminal lo toma como una opción de `printf`. Con `printf '%s\n' -2 3`, cada dato se escribe en su línea.
- `resultado` es `long` porque las potencias crecen deprisa: 2 elevado a 31 ya no cabe en un `int`.

</details>

## Para ampliar

Un reto para practicar más.

**¿Cuántas notas?** En lugar de tres notas siempre, pregunta primero cuántas, de 1 a 10, con un `try-catch` dentro de un bucle, como el de las notas (con `Integer.parseInt`, porque es un entero). El `for` da tantas vueltas como notas, y la media se divide entre esa cantidad.

```
¿Cuántas notas? (1-10): 0
  Tiene que estar entre 1 y 10.
¿Cuántas notas? (1-10): 11
  Tiene que estar entre 1 y 10.
¿Cuántas notas? (1-10): dos
  No es un número.
¿Cuántas notas? (1-10): 1
Nota 1 (0-10): 8
Media: 8.0
Aprobado
```

Añade a la tabla del paso 5 los casos nuevos: los límites que se aceptan (1 y 10 notas), los que quedan justo fuera (0 y 11) y uno con texto (`dos`), y pruébalos todos con `printf`.

**Dónde consultar.**

- **Qué es una excepción y `try-catch`:** los [apuntes de la UD2, apartado 4](../apuntes.md#4-excepciones-try-catch).
- **Repetir la lectura hasta que el número sea válido:** [Leer un número hasta que sea válido](../apuntes.md#leer-un-número-hasta-que-sea-válido), en el mismo apartado.
- **Casos de prueba normales, límite y erróneos:** [apartado 5](../apuntes.md#5-probar-un-programa) y [La tabla de casos de prueba](../apuntes.md#la-tabla-de-casos-de-prueba).
- **`while (true)` y `break`:** [apartado 3](../apuntes.md#3-saltar-break-continue-y-return) y el [programa 02](02-bucles-y-saltos.md).
