# PROG · A25 · Depurar y documentar

**Para descargar:** el [proyecto terminado](A25-depurar-y-documentar.zip), con la carpeta `media-hasta-n` tal como queda al final del paso 5, con los dos fallos corregidos y los comentarios Javadoc, para compararlo con el propio al final. No trae las carpetas `bin` ni `doc`: las crean `javac` y `javadoc`.

## Introducción

En esta guía se trabaja con **`media-hasta-n`**, un programa en Java que pide un número y escribe la media de los números del 1 a ese número. Con 4, la media de 1, 2, 3 y 4 es 2.5. El programa se escribe al principio **con dos fallos**: compila y se ejecuta, pero la media sale mal.

El objetivo no es el programa, sino aprender a **depurar**: encontrar dónde está el fallo con el **depurador** de VS Code, parando el programa en una línea y mirando cuánto vale cada variable, en lugar de adivinarlo. Después, el programa corregido se **documenta** con comentarios **Javadoc**, y se genera su documentación en HTML (*HyperText Markup Language*, el lenguaje de las páginas web). La teoría está en los [apuntes de depurar y documentar](../apuntes-depurar-y-documentar.md).

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**, como en las actividades anteriores. Para depurar hacen falta dos extensiones de VS Code, que se instalan en el paso 2.

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué debería hacer el programa y cómo se busca un fallo.
- **Parte 2. Implementación paso a paso:** se crea el programa con sus fallos, se instala el depurador, se encuentran y se corrigen los fallos, y se documenta. Después de cada paso se compila, se ejecuta y se comprueba la salida.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**. En esta actividad, además, el fallo se encuentra **con el depurador**: preguntarle a la IA dónde está se salta justo lo que se aprende.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Cómo se busca un fallo](#2-cómo-se-busca-un-fallo)
  - [3. Cómo se organiza el código](#3-cómo-se-organiza-el-código)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 1 · Crear el proyecto y ver que falla](#paso-1--crear-el-proyecto-y-ver-que-falla)
  - [Paso 2 · Instalar el depurador](#paso-2--instalar-el-depurador)
  - [Paso 3 · Punto de ruptura y paso a paso](#paso-3--punto-de-ruptura-y-paso-a-paso)
  - [Paso 4 · Expresiones en Watch](#paso-4--expresiones-en-watch)
  - [Paso 5 · Comentar y documentar: Javadoc](#paso-5--comentar-y-documentar-javadoc)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

El programa pide el último número y escribe la media de los números enteros del 1 a ese número, incluido:

```
Último número: 4
Media del 1 al 4: 2.5
```

Como en A23, lo que escribe la persona va detrás de los dos puntos (`:`), y después se pulsa **Intro**.

Antes de escribir nada, se apuntan los casos de prueba, como en el [paso 5 de A23](A23-excepciones-y-pruebas.md#paso-5--probar-con-una-tabla-de-casos):

| Nº | Tipo | Entrada | Cuentas | Salida esperada |
|---|---|---|---|---|
| 1 | Límite: el más pequeño | `1` | 1 / 1 | `Media del 1 al 1: 1.0` |
| 2 | Normal | `4` | (1 + 2 + 3 + 4) / 4 = 10 / 4 | `Media del 1 al 4: 2.5` |
| 3 | Normal | `10` | (1 + 2 + … + 10) / 10 = 55 / 10 | `Media del 1 al 10: 5.5` |

## 2. Cómo se busca un fallo

Un fallo de **compilación** lo encuentra `javac`, que dice la línea. Un fallo **lógico** no: el programa compila, se ejecuta y da un resultado equivocado, y hay que averiguar en qué línea deja de hacer lo que se espera ([apuntes, apartado 1](../apuntes-depurar-y-documentar.md#1-depurar-con-el-depurador)).

Para eso se usa el **depurador**: se para el programa en una línea, se mira cuánto vale cada variable y se avanza línea a línea, comparando lo que vale con lo que **debería** valer según las cuentas de la tabla. Donde no coinciden, está el fallo.

## 3. Cómo se organiza el código

Una sola clase, `Media`, en el paquete `depurar`, con todo el código en el `main`:

```
media-hasta-n/
├── src/
│   └── depurar/
│       └── Media.java   el main: suma los números del 1 al n, los cuenta y divide
├── bin/                 lo crea javac
└── doc/                 lo crea javadoc, en el paso 5
```

La suma se hace con un `for` y dos variables: un acumulador, `suma`, y un contador, `contador` ([Contadores, acumuladores y centinela](../apuntes.md#contadores-acumuladores-y-centinela)).

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto y ver que falla

**Qué se consigue.** El proyecto `media-hasta-n`, con un programa que compila y se ejecuta, pero que no pasa ninguno de los tres casos de la tabla.

**Lo que hay que saber.**

- El programa tiene **dos fallos lógicos** puestos a propósito. No hace falta buscarlos ahora mirando el código: se encuentran con el depurador en los pasos 3 y 4.
- Con `1`, termina con `ArithmeticException: / by zero`: una división **entera** entre 0. Es otra pista de que algo va mal antes de la división: `contador` no debería valer 0. Los tipos de fallo (de compilación, de ejecución y lógico) están en los [apuntes, apartado 1](../apuntes-depurar-y-documentar.md#1-depurar-con-el-depurador).

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/media-hasta-n/src/depurar
cd ~/dam/prog/media-hasta-n
code .
```

Crea `src/depurar/Media.java`, copiado tal cual, con sus fallos:

```java
package depurar;

import java.util.Scanner;

// Calcula la media de los números del 1 al que se escribe
public class Media {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        System.out.print("Último número: ");
        int n = Integer.parseInt(teclado.nextLine());

        // Se suman los números del 1 al n y se cuentan
        int suma = 0;
        int contador = 0;
        for (int i = 1; i < n; i++) {
            suma += i;
            contador++;
        }

        double media = suma / contador;
        System.out.println("Media del 1 al " + n + ": " + media);
    }
}
```

Desde la carpeta `media-hasta-n/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/depurar/*.java
java -cp bin depurar.Media
```

Los tres casos de la tabla se prueban sin teclear, con `printf` y una tubería, como en A23:

```bash
printf '1\n' | java -cp bin depurar.Media
printf '4\n' | java -cp bin depurar.Media
printf '10\n' | java -cp bin depurar.Media
```

**Comprueba que…** ninguno de los tres pasa. El caso 1 termina con este mensaje:

```
Último número: Exception in thread "main" java.lang.ArithmeticException: / by zero
	at depurar.Media.main(Media.java:22)
```

y los casos 2 y 3 dan:

```
Último número: Media del 1 al 4: 2.0
```

```
Último número: Media del 1 al 10: 5.0
```

Se esperaba `2.5` y `5.5`.

---

## Paso 2 · Instalar el depurador

**Qué se consigue.** VS Code preparado para depurar Java: sobre el `main` de `Media.java` aparecen los enlaces `Run | Debug`.

**Lo que hay que saber.**

- El depurador de Java para VS Code es la extensión **Debugger for Java**, de Microsoft (`vscjava.vscode-java-debug`). Funciona sobre otra extensión, **Language Support for Java by Red Hat** (`redhat.java`), que su documentación da como requisito: hacen falta las dos. Qué es un depurador y para qué sirve está en los [apuntes, apartado 1](../apuntes-depurar-y-documentar.md#1-depurar-con-el-depurador).
- Las dos se instalan **en WSL**, porque el código y Java están en Ubuntu, como se explica en las extensiones de la [A21 de SI](../../../../SI/1a-evaluacion/UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md).
- **Language Support for Java marca los errores mientras se escribe**, con un subrayado rojo, y **propone cómo completar** lo que se escribe. Es lo que hasta ahora se ha evitado, para aprender de los mensajes de `javac`. No tiene una opción para dejar de comprobar el código, pero VS Code sí la tiene para **no dibujar las marcas** en el editor (`editor.renderValidationDecorations`), y la extensión tiene otra para no proponer código (`java.completion.enabled`). Se ponen las dos en los ajustes. El panel **Problemas** (**Ctrl+Shift+M**) sigue contando los errores; no hace falta abrirlo: se compila con `javac`, como siempre.

**Qué hay que hacer.**

1. En VS Code, con el proyecto abierto en WSL, abre Extensiones (**Ctrl+Shift+X**), busca **Language Support for Java by Red Hat** y pulsa **Install in WSL: Ubuntu-24.04**.
2. Busca **Debugger for Java**, de Microsoft, e instálala igual, en WSL.
3. Abre la paleta de órdenes (**Ctrl+Shift+P**), escribe `Open User Settings (JSON)` y elige **Preferences: Open User Settings (JSON)**. Se abre `settings.json`. Añade dentro de las llaves `{ }` estas dos líneas (si ya hay otras, separadas con una coma):

```json
    "editor.renderValidationDecorations": "off",
    "java.completion.enabled": false
```

4. Guarda (**Ctrl+S**) y abre `src/depurar/Media.java`. La primera vez, la extensión de Java tarda un rato en cargar el proyecto.

**Comprueba que…**

- en Extensiones, **Language Support for Java by Red Hat** y **Debugger for Java** salen en el grupo **WSL: Ubuntu-24.04**;
- encima de `public static void main` aparecen, en letra pequeña, los enlaces **`Run | Debug`**;
- si se borra un `;` de `Media.java`, no sale ningún subrayado rojo (vuelve a ponerlo después).

---

## Paso 3 · Punto de ruptura y paso a paso

**Qué se consigue.** El primer fallo, encontrado con el depurador y corregido: el bucle no suma el último número.

**Lo que hay que saber.**

- Un **punto de ruptura** (*breakpoint*) es una línea en la que el depurador para el programa. Se pone haciendo clic en el margen, a la izquierda del número de línea, o con **F9**: sale un punto rojo ([apuntes, apartado 1](../apuntes-depurar-y-documentar.md#1-depurar-con-el-depurador)).
- Con el programa parado, la línea resaltada es **la siguiente que se va a ejecutar**: todavía no se ha ejecutado.
- En la vista **Run and Debug** (**Ctrl+Shift+D**), la sección **VARIABLES** muestra cuánto vale cada variable en ese momento.
- **Continue** (**F5**) sigue hasta el siguiente punto de ruptura, o hasta el final. **Step Over** (**F10**) ejecuta solo la línea resaltada y para en la siguiente. **Stop** (**Shift+F5**) termina el programa.
- El enlace **Debug** compila él solo el archivo guardado y lo ejecuta con el depurador. No usa la carpeta `bin`: para compilar y ejecutar fuera del depurador se sigue usando el terminal.

**Qué hay que hacer.**

**3.1 · Parar dentro del bucle.** Pon un punto de ruptura en la línea 18, `suma += i;`. Pulsa **Debug**, encima del `main`. Se abre un terminal en VS Code con `Último número:`: escribe `4` y pulsa **Intro**. El programa se para en la línea 18.

**3.2 · Vuelta a vuelta.** Mira `i`, `suma` y `contador` en **VARIABLES**, y pulsa **F5** para ir a la vuelta siguiente. Para cada parada, compara con lo que debería valer:

| Parada | `i` | `suma` | `contador` |
|---|---|---|---|
| 1ª | 1 | 0 | 0 |
| 2ª | 2 | 1 | 1 |
| 3ª | 3 | 3 | 2 |

**3.3 · Línea a línea.** En la 3ª parada, en lugar de **F5**, pulsa **F10** tres veces y mira qué línea queda resaltada cada vez: la 19 (`contador++;`), la 17 (el `for`) y la **22** (`double media = …`). El `for` ha comprobado su condición con `i` valiendo 4, y ha terminado: la siguiente línea ya es la de la media. Con `4`, la condición `i < n` es `4 < 4`, falsa, así que el 4 no se suma nunca. En **VARIABLES**, `suma` vale 6 y `contador` 3, en lugar de 10 y 4. Pulsa **F5** para que el programa termine.

**3.4 · Corregir.** Para que el `for` llegue al `n`, incluido, la condición es `<=`. Quita el punto de ruptura (clic en el punto rojo) y cambia la línea 17 por:

```java
        for (int i = 1; i <= n; i++) {
```

Compila y repite los tres casos en el terminal:

```bash
javac -d bin src/depurar/*.java
printf '1\n' | java -cp bin depurar.Media
printf '4\n' | java -cp bin depurar.Media
printf '10\n' | java -cp bin depurar.Media
```

**Comprueba que…** el caso 1 ya pasa:

```
Último número: Media del 1 al 1: 1.0
```

pero los casos 2 y 3 siguen fallando:

```
Último número: Media del 1 al 4: 2.0
```

```
Último número: Media del 1 al 10: 5.0
```

Por eso se repiten **todos** los casos después de cada corrección: el primer fallo está corregido, pero queda otro.

---

## Paso 4 · Expresiones en Watch

**Qué se consigue.** El segundo fallo, encontrado con la sección **WATCH** y corregido: la división entera.

**Lo que hay que saber.**

- La sección **WATCH**, en la vista **Run and Debug**, calcula **expresiones** con los valores del momento en que el programa está parado: no solo variables, también operaciones como `suma / contador`. Se añaden con el **+** de la sección ([apuntes, apartado 1](../apuntes-depurar-y-documentar.md#1-depurar-con-el-depurador)).
- Al pasar el ratón por encima de una variable en el editor, también se ve su valor.
- Entre dos `int`, `/` es la **división entera**: `10 / 4` da `2`, sin decimales. Que el resultado se guarde después en un `double` no lo arregla: se guarda `2.0`. Para que divida con decimales, uno de los dos tiene que ser `double`: `(double) suma` convierte `suma` antes de dividir (la conversión explícita, de la UD1).

**Qué hay que hacer.**

**4.1 · Parar antes de dividir.** Pon un punto de ruptura en la línea 22, `double media = suma / contador;`, pulsa **Debug** y escribe `4` en el terminal. En **VARIABLES**, `suma` vale 10 y `contador` 4: los dos están bien, así que el fallo está en la línea 22.

**4.2 · Probar la división en Watch.** En **WATCH**, pulsa **+** y escribe `suma / contador`; después, otra con `(double) suma / contador`:

| Expresión | Valor |
|---|---|
| `suma / contador` | `2` |
| `(double) suma / contador` | `2.5` |

Pulsa **F10**: en **VARIABLES** aparece `media` con `2.0`, el valor de la primera expresión. Pulsa **F5** para que termine.

**4.3 · Corregir.** Quita el punto de ruptura y cambia la línea 22 por:

```java
        double media = (double) suma / contador;
```

Compila y repite los tres casos.

**Comprueba que…** ahora pasan los tres:

```
Último número: Media del 1 al 1: 1.0
```

```
Último número: Media del 1 al 4: 2.5
```

```
Último número: Media del 1 al 10: 5.5
```

---

## Paso 5 · Comentar y documentar: Javadoc

**Qué se consigue.** El programa comentado para quien lea el código, y documentado con Javadoc, con su documentación en HTML abierta en el navegador.

**Lo que hay que saber.**

- Un comentario **`//`** es para quien **lee el código**: explica por qué una línea es como es, sobre todo si no es evidente, como el `(double)` ([apuntes, apartado 2](../apuntes-depurar-y-documentar.md#2-comentar-y-documentar-javadoc)).
- Un comentario **`/** … */`**, **Javadoc**, va justo antes de una clase o un método y es para quien **usa** la clase: dice qué hace, no cómo. La herramienta `javadoc` lo convierte en páginas HTML.
- La primera frase es el resumen, la que sale en las listas. Después pueden ir **etiquetas**: `@author` dice quién la escribió, y `@param` explica un parámetro. `main` tiene uno, `args`; aquí no se usa, pero `javadoc` avisa si falta, y se dice que no se usa.
- `javadoc -d doc` deja las páginas en la carpeta `doc`. `@author` solo sale en ellas si se añade `-author` a la orden.

**Qué hay que hacer.**

Deja `Media.java` así, con tu nombre en `@author`:

```java
package depurar;

import java.util.Scanner;

/**
 * Calcula la media de los números enteros del 1 al último número que se
 * escribe.
 *
 * @author Nombre Apellido
 */
public class Media {

    /**
     * Pide el último número, suma los números del 1 a él y escribe la media.
     *
     * @param args no se usa
     */
    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        System.out.print("Último número: ");
        int n = Integer.parseInt(teclado.nextLine());

        // Se suman los números del 1 al n, incluido el n, y se cuentan
        int suma = 0;
        int contador = 0;
        for (int i = 1; i <= n; i++) {
            suma += i;
            contador++;
        }

        // (double): sin él, int / int da un int y se pierden los decimales
        double media = (double) suma / contador;
        System.out.println("Media del 1 al " + n + ": " + media);
    }
}
```

Compila y ejecuta, para comprobar que los comentarios no cambian nada. Después, genera la documentación y abre la carpeta del proyecto en el Explorador de Windows:

```bash
javadoc -d doc -author src/depurar/*.java
explorer.exe .
```

En el Explorador, entra en `doc` y abre `index.html` con doble clic.

**Comprueba que…** el programa sigue dando `Media del 1 al 4: 2.5` con `4`, y que `javadoc` crea la carpeta `doc`. Entre las líneas que escribe mientras genera las páginas, sale un solo aviso, y la última línea es `1 warning`:

```
src/depurar/Media.java:11: warning: use of default constructor, which does not provide a comment
public class Media {
       ^
1 warning
```

El aviso se refiere a `Media()`, el **constructor**, que Java añade solo a cada clase y que se ve con las clases. No impide generar la documentación.

En el navegador, la página de la clase `Media` muestra la descripción de la clase, `Author:` con tu nombre y, en el método `main`, su descripción y `Parameters: args - no se usa`. Los comentarios `//` no salen.

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| No salen los enlaces `Run \| Debug` encima del `main` | Que las dos extensiones estén en el grupo **WSL: Ubuntu-24.04** de Extensiones, y que la carpeta abierta con `code .` sea `media-hasta-n`. La primera vez, la extensión de Java tarda en cargar el proyecto |
| VS Code pregunta si se confía en los autores de la carpeta | Es la carpeta propia: se responde que sí. Sin eso, el depurador no ejecuta el programa |
| Se pulsa **Debug** y no para en el punto de ruptura | Que se haya escrito el número en el terminal: hasta entonces el programa está esperando en el `nextLine()`. Y que el punto rojo esté en una línea con código, no en una vacía |
| El programa termina sin parar, aunque hay punto de ruptura | Que se haya pulsado **Debug**, no **Run**: **Run** ejecuta sin parar en los puntos de ruptura |
| En **WATCH**, `i` sale con un error | `i` solo existe dentro del `for`: fuera de él, no hay variable `i` que mirar |
| Con `1`, `ArithmeticException: / by zero` | Es el primer fallo, el del paso 1: se corrige en el paso 3 |
| `javadoc` avisa `warning: no @param for args` | Falta la línea `@param args no se usa` en el comentario del `main` |
| `javadoc` da `error: unknown tag` | Una etiqueta mal escrita, como `@autor`: es `@author` |
| La página de la clase no muestra `Author:` | Falta `-author` en la orden de `javadoc` |
| Las tildes salen mal en la terminal de Windows («�ltimo n�mero») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin depurar.Media`. En la terminal de Linux salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| El programa con fallos no pasa ninguno de los tres casos (paso 1) |  |
| Las dos extensiones están en WSL y salen los enlaces `Run \| Debug` (paso 2) |  |
| Con un punto de ruptura en el bucle, se ve que el 4 no se suma, y se corrige con `<=` (paso 3) |  |
| En **WATCH**, `suma / contador` da `2`, y con `(double)` da `2.5`; se corrige (paso 4) |  |
| Los tres casos de la tabla pasan (paso 4) |  |
| La documentación HTML de `Media` muestra la descripción, el autor y el parámetro de `main` (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Haz que el programa pida también el **primer** número, y calcule la media de los números del primero al último, incluidos los dos. Cambia los comentarios Javadoc para que digan lo que hace ahora y vuelve a generar la documentación.

**Pista.** Una lectura más, antes de la del último número, y el `for` empieza en el primero en lugar de en 1. Si la media sale mal, se busca el fallo con un punto de ruptura dentro del bucle, como en el paso 3.

**Debe salir**, con `3` y `6`:

```
Primer número: 3
Último número: 6
Media del 3 al 6: 4.5
```

y con `1` y `4`, `Media del 1 al 4: 2.5`, como antes.

<details>
<summary>Solución</summary>

```java
package depurar;

import java.util.Scanner;

/**
 * Calcula la media de los números enteros que hay entre dos números,
 * incluidos los dos.
 *
 * @author Nombre Apellido
 */
public class Media {

    /**
     * Pide el primer número y el último, suma los números que hay entre los
     * dos, incluidos ellos, y escribe la media.
     *
     * @param args no se usa
     */
    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        System.out.print("Primer número: ");
        int primero = Integer.parseInt(teclado.nextLine());
        System.out.print("Último número: ");
        int n = Integer.parseInt(teclado.nextLine());

        // Se suman los números del primero al n, incluidos los dos, y se cuentan
        int suma = 0;
        int contador = 0;
        for (int i = primero; i <= n; i++) {
            suma += i;
            contador++;
        }

        // (double): sin él, int / int da un int y se pierden los decimales
        double media = (double) suma / contador;
        System.out.println("Media del " + primero + " al " + n + ": " + media);
    }
}
```

- Con `3` y `6`: 3 + 4 + 5 + 6 = 18, y 18 / 4 = 4.5.
- El Javadoc de la clase y el del `main` cambian, porque ha cambiado lo que hacen. Los `//` cambian donde explican el bucle.
- La documentación se vuelve a generar con la misma orden: `javadoc -d doc -author src/depurar/*.java`. Si el navegador sigue abierto, se recarga la página con **F5**.

</details>

## Más práctica

Dos programas con un fallo cada uno, para encontrarlo con el depurador, y uno para documentar. Cada programa va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/depurar/`; se compila y se ejecuta como en el paso 1, con el nombre de su clase (`java -cp bin depurar.Factorial`). El código de los dos primeros se copia tal cual, con su fallo; el fallo se busca con el depurador, sin mirar la solución.

### 1. El factorial que siempre da 0

Programa **`factorial-con-fallo`** (clase `Factorial`): calcula el factorial de `n`, 1 · 2 · … · n. Con `5` debería salir `5! = 120`, y sale `5! = 0`.

```java
package depurar;

import java.util.Scanner;

// factorial-con-fallo: calcula n! = 1 · 2 · ... · n
public class Factorial {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        System.out.print("n: ");
        int n = Integer.parseInt(teclado.nextLine());

        long resultado = 0;
        for (int i = 1; i <= n; i++) {
            resultado *= i;
        }
        System.out.println(n + "! = " + resultado);
    }
}
```

Pon un punto de ruptura en `resultado *= i;`, depura con `5` y mira `resultado` en cada parada.

<details>
<summary>Solución</summary>

En la 1ª parada, `resultado` ya vale 0, y en todas las demás también: 0 por cualquier número es 0. El fallo está antes del bucle: un acumulador de **productos** empieza en 1, no en 0. Se cambia la línea por:

```java
        long resultado = 1;
```

Con `5` sale `5! = 120`; con `0`, `0! = 1` (el bucle no da ninguna vuelta y queda el 1), y con `1`, `1! = 1`.

</details>

### 2. La suma de los pares

Programa **`suma-de-pares`** (clase `Pares`): suma los números pares del 1 al `n`. Con `10` debería salir 2 + 4 + 6 + 8 + 10 = 30, y sale `25`.

```java
package depurar;

import java.util.Scanner;

// suma-de-pares: suma los números pares del 1 al n
public class Pares {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        System.out.print("n: ");
        int n = Integer.parseInt(teclado.nextLine());

        int suma = 0;
        for (int i = 1; i <= n; i++) {
            if (i % 2 == 1) {
                suma += i;
            }
        }
        System.out.println("Suma de los pares del 1 al " + n + ": " + suma);
    }
}
```

Pon un punto de ruptura en `suma += i;` y añade en **WATCH** la expresión `i % 2`.

<details>
<summary>Solución</summary>

Las paradas son con `i` valiendo 1, 3, 5, 7 y 9, y en **WATCH** `i % 2` da `1` en todas: se están sumando los **impares** (1 + 3 + 5 + 7 + 9 = 25). Un número es par si el resto de dividirlo entre 2 es 0. Se cambia la condición por:

```java
            if (i % 2 == 0) {
```

Con `10` sale `Suma de los pares del 1 al 10: 30`; con `1`, `0`, y con `2`, `2`.

</details>

### 3. Documentar `leer-notas`

Sobre el proyecto `leer-notas` de [A23](A23-excepciones-y-pruebas.md), cambia el comentario `//` de la clase `Notas` por un comentario Javadoc, añade otro al `main` y genera la documentación en la carpeta `doc` de `leer-notas`. Debe salir un solo aviso, el del constructor.

<details>
<summary>Solución</summary>

El principio de `Notas.java` queda así:

```java
/**
 * Pide tres notas de 0 a 10 y escribe su media y si se aprueba. Si se
 * escribe algo que no es una nota, avisa y la vuelve a pedir.
 *
 * @author Nombre Apellido
 */
public class Notas {

    /**
     * Lee las tres notas, calcula la media con dos decimales y escribe
     * Aprobado si es 5 o más, o Suspenso si no.
     *
     * @param args no se usa
     */
    public static void main(String[] args) {
```

Desde la carpeta `leer-notas/`:

```bash
javadoc -d doc -author src/excepciones/*.java
```

- El Javadoc dice **qué** hace la clase y el `main`, para quien los usa. Los `//` de dentro del `main` se quedan: explican el código a quien lo lee.
- `javadoc` solo da el aviso de `use of default constructor`, en la línea de `public class Notas`.

</details>

## Para ampliar

Un reto para practicar más.

**Parar solo en una vuelta.** Con 1000 vueltas, ir con **F5** de parada en parada no sirve. Un **punto de ruptura condicional** solo para cuando se cumple una condición: clic derecho en el margen de la línea `suma += i;` de `media-hasta-n` (la 28 en el programa del paso 5), **Add Conditional Breakpoint**, y se escribe la condición `i == 500`. Depura con `1000` y comprueba que para una sola vez, con `suma` valiendo 124750, la suma del 1 al 499.

**Dónde consultar.**

- **El depurador, el punto de ruptura, el paso a paso y Watch:** los [apuntes de depurar y documentar, apartado 1](../apuntes-depurar-y-documentar.md#1-depurar-con-el-depurador), y la documentación de VS Code sobre [depurar Java](https://code.visualstudio.com/docs/java/java-debugging) y sobre [depurar en general](https://code.visualstudio.com/docs/debugtest/debugging), en inglés.
- **Comentarios `//` y Javadoc, y la orden `javadoc`:** el [apartado 2](../apuntes-depurar-y-documentar.md#2-comentar-y-documentar-javadoc) de los mismos apuntes, y los comentarios en los [apuntes de la UD1](../../UD1-fundamentos-de-java/apuntes.md).
- **Probar con una tabla de casos:** el [paso 5 de A23](A23-excepciones-y-pruebas.md#paso-5--probar-con-una-tabla-de-casos) y el [apartado 5 de los apuntes de la UD2](../apuntes.md#5-probar-un-programa).
