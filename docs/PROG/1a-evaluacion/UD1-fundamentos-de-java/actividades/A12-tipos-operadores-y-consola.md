# PROG · A12 · Tipos, operadores y consola

**Para descargar:** el [proyecto terminado](A12-tipos-operadores-y-consola.zip), con la carpeta `tiempo-estudio`, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`tiempo-estudio`**, un programa en Java que lee el nombre de una persona y los minutos que ha estudiado en tres sesiones, y calcula el total, cuántas horas y minutos son, la media por sesión y si llega a un objetivo.

El objetivo no es solo que el programa funcione, sino usar las piezas básicas de Java: **variables**, **constantes**, **literales**, **operadores** (aritméticos, relacionales y lógicos), **comentarios** y la **entrada por teclado** con `Scanner`. El programa no toma decisiones (`if`) ni repite nada (bucles): eso es de la UD2.

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**, como en el programa [Paquetes, carpetas y compilación](A11-paquetes-y-compilacion.md).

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
  - [Paso 1 · Crear el proyecto y los datos](#paso-1--crear-el-proyecto-y-los-datos)
  - [Paso 2 · El total, las horas y los minutos](#paso-2--el-total-las-horas-y-los-minutos)
  - [Paso 3 · División entera y decimal](#paso-3--división-entera-y-decimal)
  - [Paso 4 · Comparar: relacionales y lógicos](#paso-4--comparar-relacionales-y-lógicos)
  - [Paso 5 · Leer los datos del teclado](#paso-5--leer-los-datos-del-teclado)
  - [Paso 6 · Comentarios: explicar el porqué](#paso-6--comentarios-explicar-el-porqué)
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
Minutos de la sesión 1: 50
Minutos de la sesión 2: 95
Minutos de la sesión 3: 70
Tiempo de estudio de Ana
Sesiones de 50, 95 y 70 minutos
Total: 215 minutos en 3 sesiones
Son 3 h y 35 min
Media por sesión: 71 minutos
En horas: 3 (entera) o 3.5833333333333335 (decimal)
¿Llega a 180 minutos? true
¿Le falta tiempo? false
¿Todas las sesiones son largas? true
¿Alguna es corta? false
```

- El **objetivo** son 180 minutos entre las tres sesiones.
- Una sesión es **larga** si dura 45 minutos o más, y **corta** si dura menos.
- Las respuestas a las preguntas son `true` (sí) o `false` (no): sin `if`, el programa escribe directamente el resultado de cada comparación.

Hasta el paso 5, los datos van escritos en el código: así cada cálculo se comprueba en cuanto se escribe, sin teclear nada.

## 2. Los datos y sus tipos

Cada dato tiene un **tipo**, que dice qué valores admite ([apuntes, apartado 3](../apuntes.md#3-tipos-variables-y-constantes)):

| Dato | Tipo | Ejemplo | Por qué ese tipo |
|---|---|---|---|
| `nombre` | `String` | `"Ana"` | Es un texto |
| `sesion1`, `sesion2`, `sesion3` | `int` | `50` | Los minutos se cuentan enteros |
| `total`, `sesiones`, `horas`, `minutos`, `media` | `int` | `215` | Salen de sumar y dividir enteros |
| `horasDecimal` | `double` | `3.5833333333333335` | Lleva decimales |
| `llega`, `todasLargas`, `algunaCorta`, `faltaTiempo` | `boolean` | `true` | Es la respuesta a una pregunta: sí o no |

Y tres **constantes**, valores que no cambian en todo el programa:

| Constante | Valor | Para qué |
|---|---|---|
| `MINUTOS_POR_HORA` | `60` | Pasar los minutos a horas |
| `OBJETIVO` | `180` | Los minutos que se quieren alcanzar |
| `SESION_LARGA` | `45` | Desde cuántos minutos una sesión es larga |

## 3. Cómo se organiza el código

Una sola clase, `Estudio`, en el paquete `tipos`, con todo dentro del `main`:

```
tiempo-estudio/
└── src/
    └── tipos/
        └── Estudio.java   el programa: los datos, los cálculos y lo que se escribe
```

Dentro del `main`, el código va por bloques, cada uno con un comentario que dice lo que hace: las constantes, los datos, el total, las medias y las comparaciones. En esta unidad no se escriben métodos propios: eso es de la UD3.

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto y los datos

**Qué se consigue.** El proyecto `tiempo-estudio`, con una clase que guarda los datos en variables y los escribe.

**Lo que hay que saber.**

- El bloque entre `/*` y `*/` es un **comentario** de varias líneas, y lo que va detrás de `//`, de una línea. Java no los ejecuta: sirven para explicar el código a quien lo lee ([apuntes, apartado 1](../apuntes.md#1-cómo-se-organiza-un-programa-en-java)).
- Cada **variable** se declara con su tipo, su nombre y, con `=`, su primer valor: `int sesion1 = 50;`.
- `"Ana"` y `50` son **literales**: valores escritos tal cual. Los textos van entre comillas dobles; los números, sin comillas.
- `+` entre un texto y un número **une** los dos: `"Sesiones de " + sesion1` da `"Sesiones de 50"` ([apuntes, apartado 4](../apuntes.md#4-operadores-y-expresiones)).

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/tiempo-estudio/src/tipos
cd ~/dam/prog/tiempo-estudio
code .
```

Desde la carpeta `tiempo-estudio/`, el proyecto se compila y se ejecuta siempre con ([apuntes, apartado 2](../apuntes.md#2-compilar-y-ejecutar)):

```bash
javac -d bin src/tipos/*.java
java -cp bin tipos.Estudio
```

Crea `src/tipos/Estudio.java`:

```java
package tipos;

/*
 * tiempo-estudio: con los minutos de estudio de tres sesiones,
 * calcula el total, las horas y los minutos, la media
 * y si se llega al objetivo.
 */
public class Estudio {

    public static void main(String[] args) {
        // Los datos: de momento, escritos en el código
        String nombre = "Ana";
        int sesion1 = 50;
        int sesion2 = 95;
        int sesion3 = 70;

        System.out.println("Tiempo de estudio de " + nombre);
        System.out.println("Sesiones de " + sesion1 + ", " + sesion2 + " y " + sesion3 + " minutos");
    }
}
```

**Comprueba que…** al compilar y ejecutar, sale:

```
Tiempo de estudio de Ana
Sesiones de 50, 95 y 70 minutos
```

---

## Paso 2 · El total, las horas y los minutos

**Qué se consigue.** El total de minutos, el número de sesiones y su paso a horas y minutos, con una constante y la división entera.

**Lo que hay que saber.**

- `final` hace que `MINUTOS_POR_HORA` sea una **constante**: si después se intenta cambiar su valor, `javac` da error. Por convenio, las constantes se escriben en mayúsculas, con `_` entre palabras ([apuntes, apartado 3](../apuntes.md#3-tipos-variables-y-constantes)).
- `total` y `sesiones` empiezan en `0`. `total += sesion1;` suma la sesión al total (es lo mismo que `total = total + sesion1;`), y `sesiones++;` suma 1 a las sesiones ([apuntes, apartado 4](../apuntes.md#4-operadores-y-expresiones)).
- Los dos son `int`, así que `/` es la **división entera**: `215 / 60` da `3`, sin decimales. `%` da el **resto** de esa división: `215 % 60` da `35`, los minutos que no llegan a una hora.

**Qué hay que hacer.**

Al principio del `main`, encima de los datos, añade la primera constante:

```java
        // Constantes: no cambian en todo el programa
        final int MINUTOS_POR_HORA = 60;

```

Al final del `main`, debajo de los dos `println`, añade:

```java

        // El total y el número de sesiones: se suma cada sesión y se cuenta
        int total = 0;
        int sesiones = 0;
        total += sesion1;
        sesiones++;
        total += sesion2;
        sesiones++;
        total += sesion3;
        sesiones++;

        // Horas y minutos: la división entera da las horas, y el resto, los minutos que sobran
        int horas = total / MINUTOS_POR_HORA;
        int minutos = total % MINUTOS_POR_HORA;

        System.out.println("Total: " + total + " minutos en " + sesiones + " sesiones");
        System.out.println("Son " + horas + " h y " + minutos + " min");
```

**Comprueba que…** sale:

```
Tiempo de estudio de Ana
Sesiones de 50, 95 y 70 minutos
Total: 215 minutos en 3 sesiones
Son 3 h y 35 min
```

3 horas son 180 minutos, y 180 + 35 = 215: las horas y los minutos cuadran con el total.

---

## Paso 3 · División entera y decimal

**Qué se consigue.** La media por sesión y las horas con decimales: la diferencia entre la división entera y la decimal.

**Lo que hay que saber.**

- `total / sesiones` divide dos `int`: `215 / 3` da `71`, no `71.66…`. La división entera **corta** los decimales, no redondea.
- `60.0` es un literal **decimal** (`double`), y `60`, uno entero. Basta con que uno de los dos sea decimal para que la división también lo sea: `215 / 60.0` da `3.5833333333333335`, mientras que `215 / 60` da `3` ([apuntes, apartado 4](../apuntes.md#4-operadores-y-expresiones)).
- El resultado decimal se guarda en un `double`. En un `int` no cabe: `javac` daría error.
- En `"En horas: " + total / 60 + …`, la división se hace antes que la unión de textos, porque `/` va antes que `+`.

**Qué hay que hacer.**

Al final del `main`, añade:

```java

        // Medias: entre dos int, la división es entera; con un decimal, es decimal
        int media = total / sesiones;
        double horasDecimal = total / 60.0;

        System.out.println("Media por sesión: " + media + " minutos");
        System.out.println("En horas: " + total / 60 + " (entera) o " + horasDecimal + " (decimal)");
```

**Comprueba que…** debajo de lo del paso 2, sale:

```
Media por sesión: 71 minutos
En horas: 3 (entera) o 3.5833333333333335 (decimal)
```

El número largo de decimales es normal: `println` escribe todos los que tiene el `double`. Para escribir solo dos (`3.58`) hace falta la salida con formato, que es lo del programa [Conversiones y formatos](A13-conversiones-y-formatos.md).

---

## Paso 4 · Comparar: relacionales y lógicos

**Qué se consigue.** Las cuatro preguntas del programa, respondidas con `true` o `false` a partir de comparaciones.

**Lo que hay que saber.**

- `>=` y `<` son operadores **relacionales**: comparan dos valores y dan `true` o `false`, que se guarda en un `boolean` ([apuntes, apartado 4](../apuntes.md#4-operadores-y-expresiones)).
- `&&` (y), `||` (o) y `!` (no) son los **lógicos**: unen o niegan comparaciones.
  - `todasLargas` es `true` solo si las **tres** sesiones llegan a 45 minutos.
  - `algunaCorta` es `true` si **al menos una** no llega.
  - `faltaTiempo` es lo contrario de `llega`: `!true` da `false`.
- `todasLargas` y `algunaCorta` siempre son contrarias: si todas son largas, ninguna es corta.
- Las constantes evitan los **números mágicos**: si el objetivo pasa a ser 200 minutos, se cambia en una línea, y todas las comparaciones y los textos que lo usan cambian con ella.

**Qué hay que hacer.**

Debajo de `MINUTOS_POR_HORA`, añade las otras dos constantes:

```java
        final int OBJETIVO = 180;       // los minutos que se quieren alcanzar entre las tres sesiones
        final int SESION_LARGA = 45;    // desde 45 minutos, una sesión cuenta como larga
```

Al final del `main`, añade:

```java

        // Comparaciones: cada una da true o false
        boolean llega = total >= OBJETIVO;
        boolean todasLargas = sesion1 >= SESION_LARGA && sesion2 >= SESION_LARGA && sesion3 >= SESION_LARGA;
        boolean algunaCorta = sesion1 < SESION_LARGA || sesion2 < SESION_LARGA || sesion3 < SESION_LARGA;
        boolean faltaTiempo = !llega;

        System.out.println("¿Llega a " + OBJETIVO + " minutos? " + llega);
        System.out.println("¿Le falta tiempo? " + faltaTiempo);
        System.out.println("¿Todas las sesiones son largas? " + todasLargas);
        System.out.println("¿Alguna es corta? " + algunaCorta);
```

**Comprueba que…** debajo de lo del paso 3, sale:

```
¿Llega a 180 minutos? true
¿Le falta tiempo? false
¿Todas las sesiones son largas? true
¿Alguna es corta? false
```

Ana suma 215 minutos, más que 180, y sus tres sesiones (50, 95 y 70) llegan a 45.

---

## Paso 5 · Leer los datos del teclado

**Qué se consigue.** Los datos se leen del teclado con `Scanner`, en lugar de ir escritos en el código.

**Lo que hay que saber.**

- `Scanner` no está en `java.lang`, así que hay que importarlo. `new Scanner(System.in)` crea el lector del teclado (`System.in`), una sola vez ([apuntes, «Leer números con `Scanner`»](../apuntes.md#leer-números-con-scanner)).
- Antes de cada lectura, `print` (sin `ln`) escribe la pregunta y no salta de línea: lo que se teclea queda a su derecha.
- `nextLine()` lee la línea entera como texto, también con espacios (`Brais Souto`). Para un número, se lee la línea y `Integer.parseInt` la convierte en `int`, como `getInt` en [Paquetes, carpetas y compilación](A11-paquetes-y-compilacion.md). Cómo funciona esa conversión es del programa [Conversiones y formatos](A13-conversiones-y-formatos.md).
- El resto del programa no cambia: los cálculos usan `sesion1`, `sesion2` y `sesion3` igual que antes, solo que ahora sus valores vienen del teclado.

**Qué hay que hacer.**

Debajo de `package tipos;`, añade:

```java

import java.util.Scanner;
```

Cambia el bloque de los datos por este:

```java
        // Los datos: se leen del teclado
        Scanner teclado = new Scanner(System.in);
        System.out.print("Nombre: ");
        String nombre = teclado.nextLine();
        System.out.print("Minutos de la sesión 1: ");
        int sesion1 = Integer.parseInt(teclado.nextLine());
        System.out.print("Minutos de la sesión 2: ");
        int sesion2 = Integer.parseInt(teclado.nextLine());
        System.out.print("Minutos de la sesión 3: ");
        int sesion3 = Integer.parseInt(teclado.nextLine());
```

Compila, ejecuta y escribe los datos de Ana, cada uno seguido de **Intro**.

**Comprueba que…** la terminal queda así:

```
Nombre: Ana
Minutos de la sesión 1: 50
Minutos de la sesión 2: 95
Minutos de la sesión 3: 70
Tiempo de estudio de Ana
Sesiones de 50, 95 y 70 minutos
Total: 215 minutos en 3 sesiones
Son 3 h y 35 min
Media por sesión: 71 minutos
En horas: 3 (entera) o 3.5833333333333335 (decimal)
¿Llega a 180 minutos? true
¿Le falta tiempo? false
¿Todas las sesiones son largas? true
¿Alguna es corta? false
```

Ahora otra prueba, con datos que no llegan al objetivo, sin teclearlos: la orden `printf` de la terminal (no es el `printf` de Java) escribe el texto, cada `\n` es un **Intro**, y la tubería (`|`) se lo pasa a `java` como si se tecleara:

```bash
printf 'Brais Souto\n30\n60\n40\n' | java -cp bin tipos.Estudio
```

**Comprueba que…** sale esto. Como lo escrito llega por la tubería, la terminal no lo muestra, y las cuatro preguntas quedan seguidas en la primera línea:

```
Nombre: Minutos de la sesión 1: Minutos de la sesión 2: Minutos de la sesión 3: Tiempo de estudio de Brais Souto
Sesiones de 30, 60 y 40 minutos
Total: 130 minutos en 3 sesiones
Son 2 h y 10 min
Media por sesión: 43 minutos
En horas: 2 (entera) o 2.1666666666666665 (decimal)
¿Llega a 180 minutos? false
¿Le falta tiempo? true
¿Todas las sesiones son largas? false
¿Alguna es corta? true
```

| Línea | Qué se comprueba |
|---|---|
| `Tiempo de estudio de Brais Souto` | `nextLine` lee el nombre entero, con el espacio |
| `Son 2 h y 10 min` | `130 / 60` da `2`, y `130 % 60`, `10` |
| `Media por sesión: 43 minutos` | `130 / 3` da `43`: la división entera corta los decimales |
| `¿Llega a 180 minutos? false` | 130 es menos que 180 |
| `¿Todas…? false` y `¿Alguna es corta? true` | Las sesiones de 30 y 40 minutos no llegan a 45 |

---

## Paso 6 · Comentarios: explicar el porqué

**Qué se consigue.** Se comprueba que Java no ejecuta los comentarios, y el programa gana dos comentarios que explican lo que el código no dice: por qué está escrito así.

**Lo que hay que saber.**

- `//` empieza un comentario de **una línea**: llega desde `//` hasta el final de la línea. Puede ir solo, encima de un bloque, como `// Comparaciones: cada una da true o false`, o detrás de una instrucción, como los de `OBJETIVO` y `SESION_LARGA` ([apuntes, «Comentarios»](../apuntes.md#comentarios)).
- `/* … */` es un comentario de **varias líneas**: todo lo que hay entre `/*` y `*/`, como el que va encima de `public class Estudio`. Cada `/*` necesita su `*/`: si falta, `javac` da el error `unclosed comment`.
- `javac` se salta los comentarios: no cambian lo que hace el programa. Por eso, `//` delante de una instrucción la **desactiva** sin borrarla.
- Un buen comentario explica el **porqué**, no repite el código. Quien lee el programa ya ve lo que hace cada línea; lo que no ve es por qué se ha hecho así:

| Comentario | ¿Aporta algo? |
|---|---|
| `total += sesion1; // suma sesion1 al total` | No: dice lo mismo que el código |
| `double horasDecimal = total / 60.0; // divide el total entre 60.0` | No: también repite el código |
| `double horasDecimal = total / 60.0; // 60.0 y no MINUTOS_POR_HORA: la constante es int, y la división sería entera` | Sí: sin él, alguien podría cambiar `60.0` por la constante y perder los decimales |

- Los `/** … */` (Javadoc) se ven en la semana 6, en la A25.

**Qué hay que hacer.**

Primero, comprueba que lo comentado no se ejecuta. Pon `//` delante de la línea que escribe `¿Le falta tiempo?`:

```java
        // System.out.println("¿Le falta tiempo? " + faltaTiempo);
```

Compila y ejecuta con los datos de Ana por la tubería:

```bash
printf 'Ana\n50\n95\n70\n' | java -cp bin tipos.Estudio
```

**Comprueba que…** la pregunta `¿Le falta tiempo?` ya no sale:

```
Nombre: Minutos de la sesión 1: Minutos de la sesión 2: Minutos de la sesión 3: Tiempo de estudio de Ana
Sesiones de 50, 95 y 70 minutos
Total: 215 minutos en 3 sesiones
Son 3 h y 35 min
Media por sesión: 71 minutos
En horas: 3 (entera) o 3.5833333333333335 (decimal)
¿Llega a 180 minutos? true
¿Todas las sesiones son largas? true
¿Alguna es corta? false
```

Quita las `//` de esa línea para que vuelva a escribirse.

Después, añade los dos comentarios del porqué. En el bloque del total, cambia la línea de `sesiones` por esta:

```java
        int sesiones = 0;   // se cuentan en lugar de escribir un 3: con otra sesión, la media sigue saliendo bien
```

Y en el bloque de las medias, la de `horasDecimal`:

```java
        double horasDecimal = total / 60.0;   // 60.0 y no MINUTOS_POR_HORA: la constante es int, y la división sería entera
```

**Comprueba que…** compila y, con `printf 'Brais Souto\n30\n60\n40\n' | java -cp bin tipos.Estudio`, sale exactamente lo mismo que en el paso 5, con `¿Le falta tiempo? true` en su sitio: los comentarios explican el código, pero no cambian lo que hace.

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| `cannot find symbol` con `Scanner` | Que esté `import java.util.Scanner;` debajo de `package tipos;` |
| `unclosed comment` | Un `/*` sin su `*/`. Se cierra el comentario donde termina la explicación (paso 6) |
| Una línea del programa no se escribe, aunque está en el código | Que no tenga `//` delante: comentada, Java no la ejecuta (paso 6) |
| `cannot assign a value to final variable` | Se intenta cambiar una constante. Las constantes solo reciben valor una vez, al declararlas |
| `incompatible types: possible lossy conversion from double to int` | Se guarda una división decimal (con `60.0`) en un `int`. Tiene que ir en un `double` |
| La media sale `71` y no `71.66…` | Es lo esperado: `total / sesiones` divide dos `int`, y la división es entera |
| `Exception in thread "main" java.lang.NumberFormatException: For input string: "ochenta"` | Se ha escrito algo que no es un entero cuando pedía minutos (`ochenta`, `50.5`). Se vuelve a ejecutar y se escriben los minutos en cifras, sin decimales |
| `Could not find or load main class` | Que se ejecute desde la carpeta `tiempo-estudio/` y con el nombre completo: `tipos.Estudio` |
| Las tildes salen mal en la terminal de Windows («sesi�n») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin tipos.Estudio`. En la terminal de Ubuntu salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `tiempo-estudio` compila y escribe los datos guardados en variables (paso 1) |  |
| Sale el total de minutos y su paso a horas y minutos con la división entera (paso 2) |  |
| La media por sesión y las horas salen con decimales (paso 3) |  |
| Las cuatro preguntas salen con `true` o `false` (paso 4) |  |
| Con los datos escritos en el teclado, y también con la tubería, la salida es la del paso 5 (paso 5) |  |
| Una línea con `//` delante no se ejecuta, y los dos comentarios nuevos explican el porqué sin cambiar la salida (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Añade una pregunta más al final: `¿Alguna pasa de 90 minutos?`. Una sesión de más de 90 minutos es muy larga, y el 90 va en una constante nueva, `SESION_MUY_LARGA`.

**Pista.** Es como `algunaCorta`: tres comparaciones unidas con `||`, una por sesión, pero con la constante nueva. «Más de 90» es `>`, no `>=`.

**Debe salir**, con los datos de Ana, una línea más al final:

```
Nombre: Ana
Minutos de la sesión 1: 50
Minutos de la sesión 2: 95
Minutos de la sesión 3: 70
Tiempo de estudio de Ana
Sesiones de 50, 95 y 70 minutos
Total: 215 minutos en 3 sesiones
Son 3 h y 35 min
Media por sesión: 71 minutos
En horas: 3 (entera) o 3.5833333333333335 (decimal)
¿Llega a 180 minutos? true
¿Le falta tiempo? false
¿Todas las sesiones son largas? true
¿Alguna es corta? false
¿Alguna pasa de 90 minutos? true
```

Y con `printf 'Brais Souto\n30\n60\n40\n' | java -cp bin tipos.Estudio`, la última línea es `¿Alguna pasa de 90 minutos? false`.

<details>
<summary>Solución</summary>

Con las otras constantes:

```java
        final int SESION_MUY_LARGA = 90; // más de 90 minutos, una sesión es muy larga
```

En el bloque de las comparaciones, debajo de `faltaTiempo`:

```java
        boolean algunaMuyLarga = sesion1 > SESION_MUY_LARGA || sesion2 > SESION_MUY_LARGA || sesion3 > SESION_MUY_LARGA;
```

Y al final, debajo de la línea de `algunaCorta`:

```java
        System.out.println("¿Alguna pasa de " + SESION_MUY_LARGA + " minutos? " + algunaMuyLarga);
```

- Basta con que **una** sesión pase de 90 para que la respuesta sea `true`: por eso es `||`, como en `algunaCorta`. Con `&&` haría falta que pasaran las tres.
- Ana tiene una sesión de 95 minutos: `true`. Las de Brais (30, 60 y 40) no llegan: `false`.
- El 90 se escribe en la pregunta con la constante, no a mano: si cambia, la pregunta cambia con ella, igual que la de `OBJETIVO`.

</details>

## Más práctica

Cuatro ejercicios de variables y operadores. En cada uno, primero se calcula **a mano**, en papel, y después se comprueba con un programa. Cada programa va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/tipos/`; se compila y se ejecuta como en el paso 1, con el nombre de su clase (`java -cp bin tipos.Traza`). La solución está en el desplegable.

### 1. Seguir el valor de las variables

Tres variables enteras, `a`, `b` y `c`, empiezan valiendo 4, 2 y 3. Copia la tabla y complétala a mano con el valor de las tres después de cada instrucción; las dos primeras filas están hechas. Recuerda que `x = y` copia el valor de `y` en `x`, y que `y` no cambia.

| Nº | Instrucción | `a` | `b` | `c` |
|---|---|---|---|---|
| | Al empezar | 4 | 2 | 3 |
| 1 | `a = b;` | 2 | 2 | 3 |
| 2 | `c = a;` | 2 | 2 | 2 |
| 3 | `b = (a + b + c) / 2;` | | | |
| 4 | `a = a + c;` | | | |
| 5 | `c = b - a;` | | | |
| 6 | `c = c - a;` | | | |
| 7 | `a = a * b;` | | | |
| 8 | `a = a + 3;` | | | |
| 9 | `a = a % b;` | | | |
| 10 | `c = c + a;` | | | |

Después, escribe el programa **`traza-variables`** (clase `Traza`), que hace las diez instrucciones y, después de cada una, escribe los tres valores. Comprueba que coinciden con la tabla.

<details>
<summary>Solución</summary>

| Nº | Instrucción | `a` | `b` | `c` |
|---|---|---|---|---|
| | Al empezar | 4 | 2 | 3 |
| 1 | `a = b;` | 2 | 2 | 3 |
| 2 | `c = a;` | 2 | 2 | 2 |
| 3 | `b = (a + b + c) / 2;` | 2 | 3 | 2 |
| 4 | `a = a + c;` | 4 | 3 | 2 |
| 5 | `c = b - a;` | 4 | 3 | -1 |
| 6 | `c = c - a;` | 4 | 3 | -5 |
| 7 | `a = a * b;` | 12 | 3 | -5 |
| 8 | `a = a + 3;` | 15 | 3 | -5 |
| 9 | `a = a % b;` | 0 | 3 | -5 |
| 10 | `c = c + a;` | 0 | 3 | -5 |

`src/tipos/Traza.java`:

```java
package tipos;

// traza-variables: escribe los valores de a, b y c después de cada instrucción
public class Traza {

    public static void main(String[] args) {
        int a = 4;
        int b = 2;
        int c = 3;
        System.out.println("Inicio: a = " + a + ", b = " + b + ", c = " + c);

        a = b;
        System.out.println("1. a = b: a = " + a + ", b = " + b + ", c = " + c);
        c = a;
        System.out.println("2. c = a: a = " + a + ", b = " + b + ", c = " + c);
        b = (a + b + c) / 2;
        System.out.println("3. b = (a + b + c) / 2: a = " + a + ", b = " + b + ", c = " + c);
        a = a + c;
        System.out.println("4. a = a + c: a = " + a + ", b = " + b + ", c = " + c);
        c = b - a;
        System.out.println("5. c = b - a: a = " + a + ", b = " + b + ", c = " + c);
        c = c - a;
        System.out.println("6. c = c - a: a = " + a + ", b = " + b + ", c = " + c);
        a = a * b;
        System.out.println("7. a = a * b: a = " + a + ", b = " + b + ", c = " + c);
        a = a + 3;
        System.out.println("8. a = a + 3: a = " + a + ", b = " + b + ", c = " + c);
        a = a % b;
        System.out.println("9. a = a % b: a = " + a + ", b = " + b + ", c = " + c);
        c = c + a;
        System.out.println("10. c = c + a: a = " + a + ", b = " + b + ", c = " + c);
    }
}
```

Sale:

```
Inicio: a = 4, b = 2, c = 3
1. a = b: a = 2, b = 2, c = 3
2. c = a: a = 2, b = 2, c = 2
3. b = (a + b + c) / 2: a = 2, b = 3, c = 2
4. a = a + c: a = 4, b = 3, c = 2
5. c = b - a: a = 4, b = 3, c = -1
6. c = c - a: a = 4, b = 3, c = -5
7. a = a * b: a = 12, b = 3, c = -5
8. a = a + 3: a = 15, b = 3, c = -5
9. a = a % b: a = 0, b = 3, c = -5
10. c = c + a: a = 0, b = 3, c = -5
```

- Cada instrucción usa los valores que dejó la anterior: en la 4, `a + c` es `2 + 2`, no `4 + 3`.
- En la 3, `(2 + 2 + 2) / 2` da `3`. En la 9, `15 % 3` da `0`: 15 entre 3 es exacto, no sobra nada.
- En la 10, `c` no cambia porque `a` vale `0`.

</details>

### 2. Expresiones aritméticas

Calcula a mano el valor de cada expresión. Fíjate en qué operador va primero ([apuntes, «Precedencia de los operadores»](../apuntes.md#precedencia-de-los-operadores)) y en si la división es entera o decimal.

1. `24 % 5`
2. `7 / 2 + 2.5`
3. `10.8 / 2 + 2`
4. `(4 + 6) * 3 + 2 * (5 - 1)`
5. `5 / 2 + 17 % 3`
6. `27 % 4 + 15 / 4`
7. `37 / 4 * 4 - 2`

Después, escribe el programa **`expresiones-aritmeticas`** (clase `Aritmeticas`), que escribe cada expresión y su valor, y comprueba los tuyos.

<details>
<summary>Solución</summary>

`src/tipos/Aritmeticas.java`:

```java
package tipos;

// expresiones-aritmeticas: el valor de cada expresión
public class Aritmeticas {

    public static void main(String[] args) {
        System.out.println("24 % 5 = " + (24 % 5));
        System.out.println("7 / 2 + 2.5 = " + (7 / 2 + 2.5));
        System.out.println("10.8 / 2 + 2 = " + (10.8 / 2 + 2));
        System.out.println("(4 + 6) * 3 + 2 * (5 - 1) = " + ((4 + 6) * 3 + 2 * (5 - 1)));
        System.out.println("5 / 2 + 17 % 3 = " + (5 / 2 + 17 % 3));
        System.out.println("27 % 4 + 15 / 4 = " + (27 % 4 + 15 / 4));
        System.out.println("37 / 4 * 4 - 2 = " + (37 / 4 * 4 - 2));
    }
}
```

Sale:

```
24 % 5 = 4
7 / 2 + 2.5 = 5.5
10.8 / 2 + 2 = 7.4
(4 + 6) * 3 + 2 * (5 - 1) = 38
5 / 2 + 17 % 3 = 4
27 % 4 + 15 / 4 = 6
37 / 4 * 4 - 2 = 34
```

| Nº | Cómo se calcula |
|---|---|
| 2 | `7 / 2` es entre enteros: da `3`, no `3.5`. Después, `3 + 2.5` da `5.5` |
| 3 | `10.8 / 2` es decimal, porque `10.8` lo es: `5.4 + 2` da `7.4` |
| 4 | Primero los paréntesis, `10` y `4`; después las multiplicaciones, `30` y `8`; y al final la suma |
| 5 | `5 / 2` da `2` y `17 % 3` da `2`: `*`, `/` y `%` van antes que `+` |
| 7 | `/` y `*` tienen la misma prioridad y se hacen de izquierda a derecha: `37 / 4` da `9`, por 4 da `36`, menos 2 da `34`. No vuelve a dar `37`: la división entera perdió el resto |

- Cada expresión va entre paréntesis dentro del `println`: si no, el `+` uniría textos en lugar de sumar.

</details>

### 3. Expresiones lógicas

Calcula a mano si cada expresión da `true` o `false`. `&&` va antes que `||`, y los dos, después de las comparaciones y de las operaciones aritméticas.

1. `7 >= 5 || 27 != 8`
2. `(45 <= 7) || !(5 >= 7)`
3. `(25 >= 7) && !(7 <= 2)`
4. `('H' < 'J') && ('9' != '7')`
5. `25 > 20 && 13 > 5`
6. `10 + 4 < 15 - 3 || 2 * 5 + 1 > 14 - 2 * 2`
7. `4 * 2 <= 8 || 2 * 2 < 5 && 4 > 3 + 1`
8. `10 <= 2 * 5 && 3 < 4 || !(8 > 7) && 3 * 2 <= 4 * 2 - 1`

Después, escribe el programa **`expresiones-logicas`** (clase `Logicas`), que escribe el número de cada expresión y lo que da.

<details>
<summary>Solución</summary>

`src/tipos/Logicas.java`:

```java
package tipos;

// expresiones-logicas: true o false en cada expresión
public class Logicas {

    public static void main(String[] args) {
        System.out.println("1. " + (7 >= 5 || 27 != 8));
        System.out.println("2. " + ((45 <= 7) || !(5 >= 7)));
        System.out.println("3. " + ((25 >= 7) && !(7 <= 2)));
        System.out.println("4. " + (('H' < 'J') && ('9' != '7')));
        System.out.println("5. " + (25 > 20 && 13 > 5));
        System.out.println("6. " + (10 + 4 < 15 - 3 || 2 * 5 + 1 > 14 - 2 * 2));
        System.out.println("7. " + (4 * 2 <= 8 || 2 * 2 < 5 && 4 > 3 + 1));
        System.out.println("8. " + (10 <= 2 * 5 && 3 < 4 || !(8 > 7) && 3 * 2 <= 4 * 2 - 1));
    }
}
```

Las ocho dan `true`:

```
1. true
2. true
3. true
4. true
5. true
6. true
7. true
8. true
```

| Nº | Cómo se calcula |
|---|---|
| 2 | `45 <= 7` es `false`, pero `5 >= 7` es `false` y `!` lo cambia a `true`: `false \|\| true` da `true` |
| 4 | Los `char` se comparan por su código: `'H'` va antes que `'J'`. Y `'9'` y `'7'` son distintos |
| 6 | `14 < 12` es `false`; `11 > 10` es `true`. Con `\|\|`, basta con una |
| 7 | `&&` va antes que `\|\|`: es `8 <= 8 \|\| (4 < 5 && 4 > 4)`, es decir, `true \|\| false` |
| 8 | Es `(true && true) \|\| (false && true)`: el primer lado ya es `true` |

- En la 7, si `||` fuera antes que `&&`, sería `(true || true) && false`, y daría `false`: el orden cambia el resultado.

</details>

### 4. ¿Cuánto vale?

Calcula a mano el valor final de `resultado`, `comparacion`, `valor` y `condicion`:

```java
int a = 7;
int b = 2;
int resultado = a % b;

int x = 5;
int y = 10;
boolean comparacion = (x != y) && (x < y);

int valor = 2;
valor *= 3 + 2;
valor -= 4;

int m = 8;
int n = 3;
boolean condicion = (m > n) || (m % n == 1);
```

Después, escribe el programa **`cuanto-vale`** (clase `Valores`), con estas líneas en el `main` y un `println` para cada variable.

<details>
<summary>Solución</summary>

`src/tipos/Valores.java`:

```java
package tipos;

// cuanto-vale: el valor final de cada variable
public class Valores {

    public static void main(String[] args) {
        int a = 7;
        int b = 2;
        int resultado = a % b;
        System.out.println("1. resultado = " + resultado);

        int x = 5;
        int y = 10;
        boolean comparacion = (x != y) && (x < y);
        System.out.println("2. comparacion = " + comparacion);

        int valor = 2;
        valor *= 3 + 2;
        valor -= 4;
        System.out.println("3. valor = " + valor);

        int m = 8;
        int n = 3;
        boolean condicion = (m > n) || (m % n == 1);
        System.out.println("4. condicion = " + condicion);
    }
}
```

Sale:

```
1. resultado = 1
2. comparacion = true
3. valor = 6
4. condicion = true
```

- `7 % 2` es el resto de dividir 7 entre 2: `1`.
- `5 != 10` y `5 < 10` son `true`, así que `&&` da `true`.
- La asignación va la última: `valor *= 3 + 2` es `valor = valor * (3 + 2)`, `2 * 5 = 10`. Después, `10 - 4` da `6`. Si se multiplicara primero, `2 * 3 + 2`, saldría `8` y al final `4`.
- `8 > 3` es `true`, y con `||` basta con un lado: el segundo ni se calcula. Si se calculara, daría `false`, porque `8 % 3` es `2`, no `1`.

</details>

## Para ampliar

Un reto para practicar más.

1. Añade una **cuarta sesión**: su pregunta, su lectura, su suma al total con `+=` y su `sesiones++`. Comprueba que `Total`, `Media por sesión` y las dos preguntas de sesiones largas y cortas tienen en cuenta la nueva.
2. Escribe cuántos **minutos faltan** para el objetivo. `OBJETIVO - total` da un número negativo si ya se ha pasado; `Math.max(0, OBJETIVO - total)` da `0` en ese caso ([apuntes, apartado 7](../apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string)).
3. Escribe el total en **segundos**, con una nueva constante `SEGUNDOS_POR_MINUTO`.

**Dónde consultar.**

- **Tipos, variables, constantes y literales:** [apuntes, apartado 3](../apuntes.md#3-tipos-variables-y-constantes).
- **Operadores aritméticos, relacionales, lógicos y de asignación (`+=`, `++`):** [apuntes, apartado 4](../apuntes.md#4-operadores-y-expresiones).
- **Comentarios:** [apuntes, «Comentarios»](../apuntes.md#comentarios).
- **Leer del teclado con `Scanner`:** [apuntes, apartado 6](../apuntes.md#6-entrada-y-salida-por-consola) y [«Leer números con `Scanner`»](../apuntes.md#leer-números-con-scanner).
- **En el libro:** Paraninfo, *Programación*, cap. 1: variables (1.7, p. 11), tipos primitivos (1.8, p. 12), constantes (1.10, p. 15), comentarios (1.11, p. 16), entrada de datos (1.12.3, p. 21) y operadores (1.13, p. 24).
