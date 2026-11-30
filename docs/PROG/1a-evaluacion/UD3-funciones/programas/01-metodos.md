# PROG · Programa guiado · Métodos

**Para descargar:** el [proyecto terminado](01-metodos.zip), con la carpeta `conversor`, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`conversor`**, un programa en Java que pasa temperaturas de grados Celsius a Fahrenheit y al revés, y que imprime una tabla de conversión.

El programa empieza con todo el código dentro del `main` y, paso a paso, se reparte en **métodos**: sin parámetros y sin valor de retorno, con parámetros y con valor de retorno. Al final se comprueba qué pasa cuando un método cambia un parámetro (el **paso por valor**) y dónde existe cada variable (el **ámbito**).

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**.

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué hace el programa, por qué se reparte en métodos y qué método hace cada cosa.
- **Parte 2. Implementación paso a paso:** se crea el proyecto y se va sacando el código del `main` a sus métodos. Después de cada paso se compila y se comprueba la salida.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Por qué se reparte en métodos](#2-por-qué-se-reparte-en-métodos)
  - [3. Cómo se organiza el código](#3-cómo-se-organiza-el-código)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 1 · Crear el proyecto, todo en el main](#paso-1--crear-el-proyecto-todo-en-el-main)
  - [Paso 2 · Un método sin parámetros y sin retorno](#paso-2--un-método-sin-parámetros-y-sin-retorno)
  - [Paso 3 · Métodos con parámetros](#paso-3--métodos-con-parámetros)
  - [Paso 4 · Métodos con valor de retorno](#paso-4--métodos-con-valor-de-retorno)
  - [Paso 5 · Paso por valor](#paso-5--paso-por-valor)
  - [Paso 6 · Ámbito de las variables](#paso-6--ámbito-de-las-variables)
- [Si algo falla](#si-algo-falla)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

El programa convierte temperaturas con estas dos fórmulas:

| Conversión | Fórmula | Ejemplo |
|---|---|---|
| De Celsius a Fahrenheit | `celsius * 9 / 5 + 32` | 25 °C son 77 °F |
| De Fahrenheit a Celsius | `(fahrenheit - 32) * 5 / 9` | 212 °F son 100 °C |

No hay menú: el `main` llama a los métodos con datos de prueba e imprime lo que sale. Así se comprueba cada método en cuanto se escribe.

## 2. Por qué se reparte en métodos

Con todo en el `main` (paso 1), el programa funciona, pero:

- La línea de guiones se escribe cuatro veces, y cada fórmula, tres. Para cambiar una fórmula hay que cambiarla en tres sitios, y basta con olvidar uno para que el programa dé resultados distintos.
- Para saber qué hace el programa hay que leerlo entero, línea a línea.

Un **método** es un bloque de código con nombre que hace una sola cosa. Se escribe una vez y se **llama** por su nombre todas las veces que haga falta. Lo que es un método y cómo se declara está en los [apuntes, apartado 1](../apuntes.md#1-qué-es-una-función-método).

## 3. Cómo se organiza el código

Todo va en una sola clase, `Conversor`, del paquete `metodos`:

```
conversor/
└── src/
    └── metodos/
        └── Conversor.java   los métodos y el main
```

Los métodos son `static`: se llaman sin crear objetos. Al terminar, la clase tiene estos:

| Método | Qué recibe | Qué devuelve | Paso |
|---|---|---|---|
| `imprimirLinea` | Nada | Nada (`void`): imprime una línea de guiones | 2 |
| `imprimirTitulo` | Un texto | Nada: imprime el texto entre dos líneas | 3 |
| `mostrarCelsius` | Unos grados Celsius | Nada: imprime la conversión a Fahrenheit | 3 |
| `mostrarFahrenheit` | Unos grados Fahrenheit | Nada: imprime la conversión a Celsius | 3 |
| `aFahrenheit` | Unos grados Celsius | Los mismos grados en Fahrenheit (`double`) | 4 |
| `aCelsius` | Unos grados Fahrenheit | Los mismos grados en Celsius (`double`) | 4 |
| `subirDiezGrados` | Unos grados | Nada: intenta cambiar el parámetro | 5 |
| `subirGrados` | Unos grados y cuánto subirlos | Los grados subidos (`double`) | 5 |
| `imprimirTabla` | Desde, hasta y de cuánto en cuánto | Nada: imprime una tabla de Celsius a Fahrenheit | 6 |

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto, todo en el main

**Qué se consigue.** El proyecto `conversor`, con un primer programa que hace todas las conversiones dentro del `main`.

**Lo que hay que saber.**

- Las cuentas van entre paréntesis: sin ellos, `c + " °C = " + c * 9 / 5 + 32` pegaría el `32` al texto en lugar de sumarlo.
- `c` y `f` son `double`, así que los resultados salen con decimales: `0.0`, `32.0`.
- Este primer programa es el punto de partida: en los pasos siguientes, su código se reparte en **métodos** ([apuntes, apartado 1](../apuntes.md#1-qué-es-una-función-método)).

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/conversor/src/metodos
cd ~/dam/prog/conversor
code .
```

Desde la carpeta `conversor/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/metodos/*.java
java -cp bin metodos.Conversor
```

Crea `src/metodos/Conversor.java` con todo el código en el `main`:

```java
package metodos;

// Conversor de temperaturas. De momento, todo está en el main
public class Conversor {

    public static void main(String[] args) {
        System.out.println("-----------------------------");
        System.out.println("De Celsius a Fahrenheit");
        System.out.println("-----------------------------");
        double c = 0;
        System.out.println(c + " °C = " + (c * 9 / 5 + 32) + " °F");
        c = 25;
        System.out.println(c + " °C = " + (c * 9 / 5 + 32) + " °F");
        c = 100;
        System.out.println(c + " °C = " + (c * 9 / 5 + 32) + " °F");

        System.out.println("-----------------------------");
        System.out.println("De Fahrenheit a Celsius");
        System.out.println("-----------------------------");
        double f = 32;
        System.out.println(f + " °F = " + ((f - 32) * 5 / 9) + " °C");
        f = 50;
        System.out.println(f + " °F = " + ((f - 32) * 5 / 9) + " °C");
        f = 212;
        System.out.println(f + " °F = " + ((f - 32) * 5 / 9) + " °C");
    }
}
```

**Comprueba que…** al compilar y ejecutar, sale:

```
-----------------------------
De Celsius a Fahrenheit
-----------------------------
0.0 °C = 32.0 °F
25.0 °C = 77.0 °F
100.0 °C = 212.0 °F
-----------------------------
De Fahrenheit a Celsius
-----------------------------
32.0 °F = 0.0 °C
50.0 °F = 10.0 °C
212.0 °F = 100.0 °C
```

Esta salida es la referencia: en los pasos 2 y 3 se reparte el código en métodos y debe salir **exactamente lo mismo**.

---

## Paso 2 · Un método sin parámetros y sin retorno

**Qué se consigue.** La línea de guiones pasa a un método, `imprimirLinea`, que el `main` llama cuatro veces.

**Lo que hay que saber.**

- `void` indica que el método **no devuelve nada**: solo hace algo, en este caso imprimir. Los paréntesis vacíos indican que **no recibe nada**: hace siempre lo mismo ([apuntes, apartado 1](../apuntes.md#1-qué-es-una-función-método)).
- Al **llamar** a `imprimirLinea()`, el programa salta al método, ejecuta su código y vuelve a la línea siguiente del `main`.
- Los paréntesis van siempre, también en la llamada, aunque estén vacíos.
- Así la línea de guiones queda escrita en un solo sitio: si se quiere más larga, se cambia una vez.

**Qué hay que hacer.**

En `Conversor.java`, encima del `main`, añade:

```java
    // Imprime una línea de separación
    static void imprimirLinea() {
        System.out.println("-----------------------------");
    }
```

En el `main`, cambia las cuatro líneas de guiones por llamadas al método. Queda así:

```java
    public static void main(String[] args) {
        imprimirLinea();
        System.out.println("De Celsius a Fahrenheit");
        imprimirLinea();
        double c = 0;
        System.out.println(c + " °C = " + (c * 9 / 5 + 32) + " °F");
        c = 25;
        System.out.println(c + " °C = " + (c * 9 / 5 + 32) + " °F");
        c = 100;
        System.out.println(c + " °C = " + (c * 9 / 5 + 32) + " °F");

        imprimirLinea();
        System.out.println("De Fahrenheit a Celsius");
        imprimirLinea();
        double f = 32;
        System.out.println(f + " °F = " + ((f - 32) * 5 / 9) + " °C");
        f = 50;
        System.out.println(f + " °F = " + ((f - 32) * 5 / 9) + " °C");
        f = 212;
        System.out.println(f + " °F = " + ((f - 32) * 5 / 9) + " °C");
    }
```

**Comprueba que…** la salida es la misma que la del paso 1, línea a línea.

---

## Paso 3 · Métodos con parámetros

**Qué se consigue.** Tres métodos que reciben un dato (el título o los grados) y un `main` que solo los llama.

**Lo que hay que saber.**

- Lo que va entre paréntesis en la declaración es el **parámetro**: un tipo y un nombre, como una variable. `titulo` es un `String` y `celsius`, un `double`. Dentro del método, el parámetro se usa como cualquier variable; su valor lo pone quien llama.
- Lo que va entre paréntesis en la llamada es el **argumento**: el valor concreto que recibe el parámetro. En `mostrarCelsius(25)`, `celsius` vale `25` mientras se ejecuta esa llamada. La diferencia entre parámetro y argumento está en los [apuntes, apartado 2](../apuntes.md#2-parámetros-y-valor-de-retorno).
- `0`, `25` y `100` son `int`, pero el parámetro es `double`: Java los convierte solos a `0.0`, `25.0` y `100.0`.
- `imprimirTitulo` llama a `imprimirLinea`: un método puede usar otros métodos.
- Con estos métodos, el `main` ya no tiene variables ni fórmulas: se lee como una lista de lo que hace el programa.

**Qué hay que hacer.**

Debajo de `imprimirLinea`, añade tres métodos que reciben un dato:

```java
    // Imprime el título que recibe entre dos líneas
    static void imprimirTitulo(String titulo) {
        imprimirLinea();
        System.out.println(titulo);
        imprimirLinea();
    }

    // Imprime los grados Celsius que recibe y su equivalente en Fahrenheit
    static void mostrarCelsius(double celsius) {
        System.out.println(celsius + " °C = " + (celsius * 9 / 5 + 32) + " °F");
    }

    // Imprime los grados Fahrenheit que recibe y su equivalente en Celsius
    static void mostrarFahrenheit(double fahrenheit) {
        System.out.println(fahrenheit + " °F = " + ((fahrenheit - 32) * 5 / 9) + " °C");
    }
```

Cambia el `main` entero por este:

```java
    public static void main(String[] args) {
        imprimirTitulo("De Celsius a Fahrenheit");
        mostrarCelsius(0);
        mostrarCelsius(25);
        mostrarCelsius(100);

        imprimirTitulo("De Fahrenheit a Celsius");
        mostrarFahrenheit(32);
        mostrarFahrenheit(50);
        mostrarFahrenheit(212);
    }
```

**Comprueba que…** la salida sigue siendo la misma que la del paso 1.

---

## Paso 4 · Métodos con valor de retorno

**Qué se consigue.** Las fórmulas pasan a dos métodos que **devuelven** el resultado, y ese resultado se guarda, se compara y se pasa a otro método.

**Lo que hay que saber.**

- `mostrarCelsius` hace dos cosas: calcula e imprime. Si solo hace falta el número (para guardarlo o compararlo), no sirve: hace falta un método que lo **devuelva** ([apuntes, apartado 2](../apuntes.md#2-parámetros-y-valor-de-retorno)).
- Delante del nombre va el **tipo de lo que devuelve**: `double` en lugar de `void`. `return` entrega el valor a quien llamó y termina el método.
- `aFahrenheit(38)` se puede escribir en cualquier sitio donde valga un `double`: la llamada se sustituye por lo que devuelve, `100.4`.
- En `aCelsius(aFahrenheit(20))`, primero se ejecuta `aFahrenheit(20)`, que devuelve `68.0`, y ese valor es el argumento de `aCelsius`, que devuelve `20.0`: ida y vuelta.

**Qué hay que hacer.**

Debajo de `imprimirTitulo`, añade dos métodos que **devuelven** el resultado:

```java
    // Devuelve los grados Celsius que recibe pasados a Fahrenheit
    static double aFahrenheit(double celsius) {
        return celsius * 9 / 5 + 32;
    }

    // Devuelve los grados Fahrenheit que recibe pasados a Celsius
    static double aCelsius(double fahrenheit) {
        return (fahrenheit - 32) * 5 / 9;
    }
```

Ahora las fórmulas están en `aFahrenheit` y `aCelsius`. Cambia `mostrarCelsius` y `mostrarFahrenheit` para que las usen en lugar de repetirlas:

```java
    // Imprime los grados Celsius que recibe y su equivalente en Fahrenheit
    static void mostrarCelsius(double celsius) {
        System.out.println(celsius + " °C = " + aFahrenheit(celsius) + " °F");
    }

    // Imprime los grados Fahrenheit que recibe y su equivalente en Celsius
    static void mostrarFahrenheit(double fahrenheit) {
        System.out.println(fahrenheit + " °F = " + aCelsius(fahrenheit) + " °C");
    }
```

Al final del `main`, añade tres formas de usar lo que devuelve un método:

```java
        imprimirTitulo("Usar lo que devuelven");
        double fiebre = aFahrenheit(38);              // se guarda en una variable
        System.out.println("38 °C son " + fiebre + " °F");
        System.out.println(aFahrenheit(38) > 100);    // se usa en una expresión
        System.out.println(aCelsius(aFahrenheit(20))); // se pasa a otro método
```

**Comprueba que…** debajo de lo de los pasos anteriores, sale:

```
-----------------------------
Usar lo que devuelven
-----------------------------
38 °C son 100.4 °F
true
20.0
```

---

## Paso 5 · Paso por valor

**Qué se consigue.** Ver qué pasa cuando un método cambia su parámetro, y cómo hacer que el cambio llegue al `main`.

**Lo que hay que saber.**

- `subirGrados` tiene **dos parámetros**, separados por una coma. Al llamarlo, los argumentos van en el mismo orden: primero los grados y después cuánto subirlos.
- Al llamar a `subirDiezGrados(temperatura)`, el parámetro `grados` recibe una **copia** del valor de `temperatura`, `20.0`. Son dos variables distintas.
- El método sube su copia a `30.0`, pero `temperatura`, en el `main`, sigue valiendo `20.0`. Esto es el **paso por valor**.
- Para que el cambio llegue al `main`, el método tiene que **devolver** el valor nuevo y el `main`, guardarlo: `temperatura = subirGrados(temperatura, 10);`.
- El paso por valor, también con un `String`, está en los [apuntes, apartado 3](../apuntes.md#3-paso-por-valor-y-ámbito).

**Qué hay que hacer.**

Debajo de `mostrarFahrenheit`, añade:

```java
    // Intenta subir 10 grados la temperatura que recibe.
    // Solo cambia su copia: la variable del que llama no cambia.
    static void subirDiezGrados(double grados) {
        grados = grados + 10;
        System.out.println("Dentro del método: " + grados);
    }

    // Devuelve la temperatura que recibe subida los grados que se indican
    static double subirGrados(double grados, double cuanto) {
        return grados + cuanto;
    }
```

Al final del `main`, añade:

```java
        imprimirTitulo("Paso por valor");
        double temperatura = 20;
        System.out.println("Antes de llamar: " + temperatura);
        subirDiezGrados(temperatura);
        System.out.println("Después de llamar: " + temperatura);
        temperatura = subirGrados(temperatura, 10);
        System.out.println("Con lo que devuelve: " + temperatura);
```

**Comprueba que…** debajo de lo anterior, sale:

```
-----------------------------
Paso por valor
-----------------------------
Antes de llamar: 20.0
Dentro del método: 30.0
Después de llamar: 20.0
Con lo que devuelve: 30.0
```

---

## Paso 6 · Ámbito de las variables

**Qué se consigue.** Una tabla de conversión con un `for` dentro de un método, y la prueba de que cada variable solo existe en su parte del código.

**Lo que hay que saber.**

- El **ámbito** de una variable es la parte del código donde existe ([apuntes, apartado 3](../apuntes.md#3-paso-por-valor-y-ámbito)). En este programa:

  | Variable | Dónde se declara | Dónde existe |
  |---|---|---|
  | `desde`, `hasta`, `salto` | Parámetros de `imprimirTabla` | En todo `imprimirTabla` |
  | `filas` | Dentro de `imprimirTabla` | Desde su declaración hasta el final de `imprimirTabla` |
  | `c` | En el `for` | Solo dentro del `for` |
  | `f` | En el bloque `{ }` del `for` | Solo dentro de ese bloque, y se crea de nuevo en cada vuelta |
  | `temperatura` | En el `main` | Solo en el `main`: `imprimirTabla` no la ve |

- `celsius` es el parámetro de `aFahrenheit` y también el de `mostrarCelsius`. No chocan: cada una existe solo en su método.
- Lo único que un método sabe del que lo llama es lo que recibe en los parámetros.

**Qué hay que hacer.**

Debajo de `subirGrados`, añade:

```java
    // Imprime una tabla de conversión de Celsius a Fahrenheit,
    // desde unos grados hasta otros, de salto en salto
    static void imprimirTabla(int desde, int hasta, int salto) {
        int filas = 0;                        // local del método
        for (int c = desde; c <= hasta; c = c + salto) {
            double f = aFahrenheit(c);        // c y f: locales del bloque del for
            System.out.println(c + " °C | " + f + " °F");
            filas++;
        }
        System.out.println(filas + " filas");
    }
```

Al final del `main`, añade:

```java
        imprimirTitulo("Tabla de -10 °C a 40 °C");
        imprimirTabla(-10, 40, 10);
```

Para comprobar que `c` no existe fuera del `for`, añade esta línea justo debajo de `System.out.println(filas + " filas");` y compila:

```java
        System.out.println(c);
```

**Comprueba que…** no compila y sale este error:

```
src/metodos/Conversor.java:60: error: cannot find symbol
        System.out.println(c);
                           ^
  symbol:   variable c
  location: class Conversor
1 error
```

`cannot find symbol` («no se encuentra el símbolo») significa que en esa línea no existe ninguna variable `c`: la del `for` desapareció al terminar el bucle. **Borra la línea**, compila otra vez y ejecuta.

**Comprueba que…** debajo de lo de los pasos anteriores, sale:

```
-----------------------------
Tabla de -10 °C a 40 °C
-----------------------------
-10 °C | 14.0 °F
0 °C | 32.0 °F
10 °C | 50.0 °F
20 °C | 68.0 °F
30 °C | 86.0 °F
40 °C | 104.0 °F
6 filas
```

| Bloque | Qué se comprueba |
|---|---|
| De Celsius a Fahrenheit y de Fahrenheit a Celsius | Métodos sin parámetros (`imprimirLinea`), con parámetros (`imprimirTitulo`, `mostrarCelsius`, `mostrarFahrenheit`) y con valor de retorno (`aFahrenheit`, `aCelsius`) |
| Usar lo que devuelven | El valor de retorno guardado, en una expresión y como argumento de otro método |
| Paso por valor | Cambiar un parámetro no cambia la variable del que llama; devolver el valor, sí |
| Tabla | `c` es `int` (sale sin decimales) y `f`, `double`; las variables del bucle solo existen dentro de él |

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| `cannot find symbol` con el nombre de un método | Que el nombre de la llamada y el de la declaración sean iguales, también en mayúsculas: `aFahrenheit` no es `afahrenheit` |
| `cannot find symbol` con una variable | Que se use dentro de su ámbito: una variable de otro método o de un bloque que ya terminó no existe (paso 6) |
| `method ... cannot be applied to given types` | Que la llamada tenga tantos argumentos como parámetros tiene el método, y del tipo correcto. Debajo, `required` dice lo que espera y `found`, lo que recibe |
| `missing return statement` | Que un método que no es `void` termine siempre con un `return` |
| `incompatible types: possible lossy conversion from double to int` | Que se guarde lo que devuelve en una variable del mismo tipo: `aFahrenheit` devuelve `double`, no cabe en un `int` |
| `temperatura` no cambia después de llamar a `subirDiezGrados` | Es lo esperado: es el paso por valor (paso 5) |
| El resultado sale pegado, como `25.0 °C = 45.032 °F` | Que la cuenta vaya entre paréntesis dentro del `println` |
| `Could not find or load main class` | Que se ejecute desde la carpeta `conversor/` y con el nombre completo: `metodos.Conversor` |
| Las tildes o el `°` salen mal en la terminal de Windows | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin metodos.Conversor`. En la terminal de Linux salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `conversor` compila y escribe todas las conversiones (paso 1) |  |
| Con `imprimirLinea`, la salida es la misma que la del paso 1 (paso 2) |  |
| Con los métodos con parámetros, la salida sigue siendo la misma (paso 3) |  |
| Salen los resultados de `aFahrenheit` y `aCelsius`, también la ida y vuelta (paso 4) |  |
| En «Paso por valor», `temperatura` sigue en `20.0` después de llamar y pasa a `30.0` con lo que devuelve (paso 5) |  |
| Usar una variable fuera de su método da `cannot find symbol`, y la salida completa es la del paso 6 (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Añade la conversión de Celsius a **Kelvin**, que se calcula sumando 273.15 a los grados Celsius. Hacen falta dos métodos, como los de Fahrenheit: `aKelvin`, que recibe los grados Celsius y **devuelve** los Kelvin, y `mostrarKelvin`, que recibe los grados Celsius e **imprime** la conversión. Al final del `main`, un bloque nuevo con su título prueba 0, 25 y 100 °C.

**Pista.** `aKelvin` es como `aFahrenheit`, con otra fórmula, y `mostrarKelvin`, como `mostrarCelsius`, llamando a `aKelvin`. Los Kelvin se escriben con `K`, sin el símbolo de grado.

**Debe salir**, debajo de la tabla:

```
-----------------------------
De Celsius a Kelvin
-----------------------------
0.0 °C = 273.15 K
25.0 °C = 298.15 K
100.0 °C = 373.15 K
```

<details>
<summary>Solución</summary>

Debajo de `aCelsius`:

```java
    // Devuelve los grados Celsius que recibe pasados a Kelvin
    static double aKelvin(double celsius) {
        return celsius + 273.15;
    }

    // Imprime los grados Celsius que recibe y su equivalente en Kelvin
    static void mostrarKelvin(double celsius) {
        System.out.println(celsius + " °C = " + aKelvin(celsius) + " K");
    }
```

Al final del `main`:

```java
        imprimirTitulo("De Celsius a Kelvin");
        mostrarKelvin(0);
        mostrarKelvin(25);
        mostrarKelvin(100);
```

- `aKelvin` tiene valor de retorno (`double`): solo calcula, y quien la llama decide qué hace con el resultado. `mostrarKelvin` es `void`: imprime.
- La fórmula está en un solo sitio, `aKelvin`. Si cambiara, se cambiaría solo ahí.
- El parámetro se llama `celsius` en los dos métodos, como en `aFahrenheit` y `mostrarCelsius`, y no chocan: cada uno existe solo en su método.
- `mostrarKelvin(0)` recibe un `int`, que pasa a `double` al entrar: por eso sale `0.0 °C`.

</details>

---

## Más práctica

Cuatro programas en los que el cálculo va en un método y el `main` lee los datos y escribe el resultado. Los métodos no escriben nada: devuelven el resultado, y es el `main` el que lo escribe. Cada programa va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/metodos/`; se compila y se ejecuta como en el paso 1, con el nombre de su clase (`java -cp bin metodos.MenorDeTres`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. El menor de tres, con un método de dos

Escribe el programa **`menor-de-tres`** (clase `MenorDeTres`): lee tres enteros y escribe `Los tres números son iguales` o `El número menor es X`. Para encontrar el menor, escribe **un solo** método, `int minimo(int a, int b)`, que recibe **dos** números y devuelve el menor.

**Debe salir**, con `4`, `9` y `2`:

```
Primer número: 4
Segundo número: 9
Tercer número: 2
El número menor es 2
```

Con `5`, `5` y `5` sale `Los tres números son iguales`, y con `3`, `3` y `8`, `El número menor es 3`.

<details>
<summary>Solución</summary>

`src/metodos/MenorDeTres.java`:

```java
package metodos;

import java.util.Scanner;

// menor-de-tres: el menor de tres números con un método que compara solo dos
public class MenorDeTres {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Primer número: ");
        int a = Integer.parseInt(teclado.nextLine());
        System.out.print("Segundo número: ");
        int b = Integer.parseInt(teclado.nextLine());
        System.out.print("Tercer número: ");
        int c = Integer.parseInt(teclado.nextLine());

        if (a == b && b == c) {
            System.out.println("Los tres números son iguales");
        } else {
            System.out.println("El número menor es " + minimo(minimo(a, b), c));
        }
    }

    // Devuelve el menor entre a y b
    static int minimo(int a, int b) {
        if (a < b) {
            return a;
        }
        return b;
    }
}
```

- `minimo(minimo(a, b), c)`: primero se calcula el menor de `a` y `b`, y lo que devuelve se usa como primer argumento de la segunda llamada.
- Los parámetros de `minimo` se llaman `a` y `b`, como dos variables del `main`, y no chocan: cada método tiene las suyas ([apuntes, apartado 3](../apuntes.md#3-paso-por-valor-y-ámbito)).
- `return` termina el método: si `a < b`, el segundo `return` no se ejecuta, y no hace falta `else`.

</details>

### 2. ¿Es primo?

Un número es **primo** si es mayor que 1 y solo se puede dividir (con resto 0) entre 1 y entre él mismo. El 1 no es primo, por convenio.

Escribe el programa **`primos`** (clase `Primos`): pide números enteros hasta que se escribe un `0`, y de cada uno dice si es primo. El método `boolean esPrimo(int n)` devuelve si `n` es primo.

**Debe salir**, con `13`, `1`, `9`, `2` y `0`:

```
Número (0 para terminar): 13
13 es primo
Número (0 para terminar): 1
1 no es primo
Número (0 para terminar): 9
9 no es primo
Número (0 para terminar): 2
2 es primo
Número (0 para terminar): 0
```

<details>
<summary>Solución</summary>

`src/metodos/Primos.java`:

```java
package metodos;

import java.util.Scanner;

// primos: dice si cada número es primo, hasta escribir un 0
public class Primos {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Número (0 para terminar): ");
        int n = Integer.parseInt(teclado.nextLine());
        while (n != 0) {
            if (esPrimo(n)) {
                System.out.println(n + " es primo");
            } else {
                System.out.println(n + " no es primo");
            }
            System.out.print("Número (0 para terminar): ");
            n = Integer.parseInt(teclado.nextLine());
        }
    }

    // Devuelve true si n es primo: mayor que 1 y sin más divisores que 1 y él mismo
    static boolean esPrimo(int n) {
        if (n < 2) {
            return false;               // el 1 no es primo, por convenio
        }
        for (int d = 2; d < n; d++) {
            if (n % d == 0) {
                return false;           // tiene otro divisor: ya se sabe
            }
        }
        return true;
    }
}
```

- `esPrimo` devuelve un `boolean`, así que se puede usar directamente como condición: `if (esPrimo(n))`.
- El `return false` dentro del `for` termina el método en cuanto aparece un divisor: con 9, al probar el 3. Si el bucle acaba sin encontrar ninguno, se llega al `return true`.
- El 2 es primo: el `for` empieza con `d = 2`, y `2 < 2` es `false`, así que no da ninguna vuelta.

</details>

### 3. La letra del NIF

La letra del NIF (número de identificación fiscal) se obtiene dividiendo el número del DNI (documento nacional de identidad) entre 23: el resto, de 0 a 22, dice qué letra le corresponde.

| Resto | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Letra | T | R | W | A | G | M | Y | F | P | D | X | B | N | J | Z | S | Q | V | H | L | C | K | E |

Escribe el programa **`letra-nif`** (clase `Nif`): pide el número del DNI y escribe su letra. El método `char letraNif(int dni)` recibe el número y devuelve la letra.

**Debe salir**, con `56321122`:

```
Número de DNI: 56321122
La letra es X
```

<details>
<summary>Solución</summary>

`src/metodos/Nif.java`:

```java
package metodos;

import java.util.Scanner;

// letra-nif: la letra que corresponde a un número de DNI
public class Nif {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Número de DNI: ");
        int dni = Integer.parseInt(teclado.nextLine());
        System.out.println("La letra es " + letraNif(dni));
    }

    // Devuelve la letra del NIF: la del resto de dividir el DNI entre 23
    static char letraNif(int dni) {
        String letras = "TRWAGMYFPDXBNJZSQVHLCKE";
        return letras.charAt(dni % 23);
    }
}
```

- Las 23 letras van en un `String`, en el orden de la tabla: la letra del resto 0 está en la posición 0, la del resto 1, en la 1, y así hasta la 22.
- `charAt` devuelve el carácter de una posición ([UD1, apartado 7](../../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string)). Con 56321122, el resto es 10, y en la posición 10 está la `X`.
- Un DNI tiene como mucho 8 cifras, y cabe en un `int`.

</details>

### 4. ¿Es correcta la fecha?

Escribe el programa **`fecha-correcta`** (clase `Fecha`): lee el día, el mes y el año por separado y dice si la fecha es correcta. Se supone que todos los meses tienen 30 días: el día tiene que estar entre 1 y 30, el mes entre 1 y 12, y el año tiene que ser positivo. El método `boolean esFechaCorrecta(int dia, int mes, int anio)` recibe los tres datos y devuelve si la fecha es correcta.

**Debe salir**, con `15`, `6` y `1999`:

```
Día: 15
Mes: 6
Año: 1999
15/6/1999 es una fecha correcta
```

Con `31`, `1` y `1999` sale `31/1/1999 no es una fecha correcta`, y con `30`, `13` y `1999`, `30/13/1999 no es una fecha correcta`.

<details>
<summary>Solución</summary>

`src/metodos/Fecha.java`:

```java
package metodos;

import java.util.Scanner;

// fecha-correcta: comprueba una fecha, con meses de 30 días
public class Fecha {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Día: ");
        int dia = Integer.parseInt(teclado.nextLine());
        System.out.print("Mes: ");
        int mes = Integer.parseInt(teclado.nextLine());
        System.out.print("Año: ");
        int anio = Integer.parseInt(teclado.nextLine());

        if (esFechaCorrecta(dia, mes, anio)) {
            System.out.println(dia + "/" + mes + "/" + anio + " es una fecha correcta");
        } else {
            System.out.println(dia + "/" + mes + "/" + anio + " no es una fecha correcta");
        }
    }

    // Devuelve true si el día está entre 1 y 30, el mes entre 1 y 12 y el año es positivo
    static boolean esFechaCorrecta(int dia, int mes, int anio) {
        return dia >= 1 && dia <= 30 && mes >= 1 && mes <= 12 && anio >= 1;
    }
}
```

- El método devuelve directamente el resultado de la condición: no hace falta un `if` que devuelva `true` o `false`.
- Los argumentos se pasan en el mismo orden que los parámetros: `esFechaCorrecta(dia, mes, anio)`. Con `esFechaCorrecta(mes, dia, anio)`, el 15 de junio daría «mes 15» y no sería correcta.
- La variable se llama `anio`: la `ñ` se puede usar en Java, pero se evita en los nombres.

</details>

---

## Para ampliar

El reto: un **menú** que pida la conversión por teclado.

Cambia el `main` por uno que repita un menú hasta elegir `0`, con un `do-while` y un `switch` (los de la UD2):

- `imprimirMenu()`: sin parámetros y sin retorno; imprime el título y las opciones.
- `leerGrados(Scanner teclado)`: recibe el `Scanner` como parámetro, pregunta los grados y **devuelve** lo que se escribe (`double`).
- Cada opción del `switch` solo llama a un método: la 1 a `mostrarCelsius(leerGrados(teclado))`, la 2 a `mostrarFahrenheit(...)` y la 3 a `imprimirTabla(-10, 40, 10)`.

Así se ve en la terminal (lo que se escribe va detrás de `Opción:` y de `Grados:`):

```
-----------------------------
Conversor de temperaturas
-----------------------------
1. De Celsius a Fahrenheit
2. De Fahrenheit a Celsius
3. Tabla de -10 °C a 40 °C
0. Salir
Opción: 1
Grados: 37
37.0 °C = 98.6 °F
-----------------------------
Conversor de temperaturas
-----------------------------
1. De Celsius a Fahrenheit
2. De Fahrenheit a Celsius
3. Tabla de -10 °C a 40 °C
0. Salir
Opción: 0
Fin
```

**Dónde consultar.**

- **Qué es un método, cómo se declara y cómo se llama:** [apuntes, apartado 1](../apuntes.md#1-qué-es-una-función-método).
- **Parámetros, argumentos y valor de retorno:** [apuntes, apartado 2](../apuntes.md#2-parámetros-y-valor-de-retorno).
- **Paso por valor y ámbito:** [apuntes, apartado 3](../apuntes.md#3-paso-por-valor-y-ámbito).
- **Libro:** Paraninfo, *Programación*, cap. 4 «Funciones»: 4.1 «Conceptos básicos» (p. 96), 4.2 «Ámbito de las variables» (p. 99), 4.3 «Paso de información a una función» (p. 100) y 4.4 «Valor devuelto por una función» (p. 104).
