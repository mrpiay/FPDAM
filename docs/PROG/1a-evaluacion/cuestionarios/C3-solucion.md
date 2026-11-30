# PROG · Cuestionario C3 · soluciones

Las salidas son las reales: las que da Java al compilar y ejecutar cada cambio sobre el proyecto terminado de cada programa.

## Cuestiones sobre los programas

### Métodos

**1.** En `aFahrenheit`, cambia

```java
        return celsius * 9 / 5 + 32;
```

por

```java
        return 9 / 5 * celsius + 32;
```

Compila, ejecuta y copia las seis primeras líneas que salen. ¿Por qué 25 °C dan ahora 57.0 °F, y no 77.0 °F como antes, si en matemáticas las dos fórmulas son iguales?

**Respuesta.**

```
-----------------------------
De Celsius a Fahrenheit
-----------------------------
0.0 °C = 32.0 °F
25.0 °C = 57.0 °F
100.0 °C = 132.0 °F
```

`*` y `/` tienen la misma prioridad y se hacen de izquierda a derecha. En `9 / 5 * celsius`, lo primero es `9 / 5`, una división entre dos `int`: da `1`, no `1.8`. Queda `1 * celsius + 32`, y 25 °C dan 57. En `celsius * 9 / 5`, lo primero es `celsius * 9`, y como `celsius` es un `double`, el resultado ya es `double` y la división también es decimal ([UD1, apartado 4](../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones)). Que el parámetro sea `double` no basta: importa el tipo de cada operación, en el orden en que se hace.

**2.** En el bloque «Paso por valor» del `main`, cambia

```java
        subirDiezGrados(temperatura);
```

por

```java
        temperatura = subirDiezGrados(temperatura);
```

Compila y copia lo que dice `javac`. ¿Por qué no compila, si con `subirGrados` sí se hace `temperatura = subirGrados(temperatura, 10);`?

**Respuesta.**

```
src/metodos/Conversor.java:82: error: incompatible types: void cannot be converted to double
        temperatura = subirDiezGrados(temperatura);
                                     ^
1 error
```

`subirDiezGrados` es `void`: no devuelve nada, así que no hay ningún valor que guardar en `temperatura`. Sube 10 grados su **copia** del parámetro y la imprime, pero la variable de quien llama no cambia (paso por valor). `subirGrados` devuelve un `double` con `return`: para que la variable cambie, hay que guardar lo que devuelve ([apuntes, apartado 2](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno) y [apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito)).

**3.** En `imprimirTabla`, debajo de la línea `System.out.println(filas + " filas");`, añade:

```java
        System.out.println("Hasta " + c);
```

Compila y copia lo que dice `javac`. ¿Por qué `filas` se puede usar en esa línea y `c` no?

**Respuesta.**

```
src/metodos/Conversor.java:60: error: cannot find symbol
        System.out.println("Hasta " + c);
                                      ^
  symbol:   variable c
  location: class Conversor
1 error
```

Es el **ámbito**: una variable solo existe en el bloque donde se declara. `filas` se declara al principio del método, fuera del `for`, y existe hasta el final del método. `c` se declara en el `for` (`for (int c = desde; …)`), y solo existe dentro del bucle: al terminar el `for`, ya no está ([apuntes, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito)).

**4.** Añade este método a `Conversor`, encima de `mostrarCelsius`:

```java
    // Devuelve los grados Celsius que recibe pasados a kelvin
    static double aKelvin(double celsius) {
        return celsius + 273.15;
    }
```

y cambia el `main` por esto:

```java
        System.out.println(aKelvin(0));
        System.out.println(aKelvin(-273.15));
        System.out.println(aKelvin(aCelsius(212)));
        System.out.println(aKelvin(aCelsius(aFahrenheit(25))));
```

Copia lo que sale por pantalla. En la última línea, ¿en qué orden se ejecutan los tres métodos, y qué recibe cada uno?

**Respuesta.**

```
273.15
0.0
373.15
298.15
```

Una llamada que va de argumento de otra se ejecuta antes, de dentro afuera: primero `aFahrenheit(25)`, que devuelve `77.0`; después `aCelsius(77.0)`, que devuelve `25.0`; y por último `aKelvin(25.0)`, que devuelve `298.15`. El `0` de `aKelvin(0)` es un `int`, y Java lo convierte solo en `0.0`, porque el parámetro es `double` ([apuntes, apartado 2](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno)).

**5.** Cambia el `main` por esto:

```java
        imprimirTabla(0, 30, 7);
        imprimirTabla(20, 10, 5);
```

Copia lo que sale por pantalla. ¿Por qué no sale la fila de 30 °C? ¿Por qué la segunda llamada no imprime ninguna fila?

**Respuesta.**

```
0 °C | 32.0 °F
7 °C | 44.6 °F
14 °C | 57.2 °F
21 °C | 69.8 °F
28 °C | 82.4 °F
5 filas
0 filas
```

Los parámetros reciben los argumentos en orden: `desde` = 0, `hasta` = 30 y `salto` = 7. `c` va de 7 en 7: después de 28 vale 35, que ya no cumple `c <= hasta`, así que el 30 no llega a salir. En la segunda llamada, `desde` es 20 y `hasta` es 10: la condición `20 <= 10` es falsa desde el principio, el `for` no da ninguna vuelta y `filas` se queda en 0. Cada llamada tiene su propia `filas`, que empieza en 0.

### Sobrecarga y recursividad

**6.** Cambia el `main` por esto y compila:

```java
        System.out.println(maximo(7, 7));
        System.out.println(maximo(-3, -8, -1));
        System.out.println(maximo(4, 9.0));
        System.out.println(maximo(2.5, 1.5, 3.5));
```

Copia lo que dice `javac`. Después, borra la última línea, compila, ejecuta y copia lo que sale. ¿Qué `maximo` elige Java en cada una de las tres llamadas que quedan? ¿Por qué no hay ninguno para la que has borrado?

**Respuesta.** Con las cuatro líneas, no compila:

```
src/recursividad/Calculos.java:75: error: incompatible types: possible lossy conversion from double to int
        System.out.println(maximo(2.5, 1.5, 3.5));
                                  ^
Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
1 error
```

Sin la última línea:

```
7
-1
9.0
```

| Llamada | Método que elige | Por qué |
|---|---|---|
| `maximo(7, 7)` | `maximo(int a, int b)` | Dos `int`. Como `a > b` es falso, devuelve `b`, que también es 7 |
| `maximo(-3, -8, -1)` | `maximo(int a, int b, int c)` | Es el único con tres parámetros. Llama a `maximo(maximo(-3, -8), -1)`: primero `-3` y después `-1` |
| `maximo(4, 9.0)` | `maximo(double a, double b)` | No hay uno `(int, double)`; el `4` pasa a `4.0`, y el resultado es `double`: `9.0` |

El único `maximo` con tres parámetros es el de tres `int`, y un `double` no se convierte solo en `int`, porque se perderían los decimales: por eso el error dice *possible lossy conversion from double to int*. Java no crea una versión para `double` por su cuenta: habría que escribirla ([apuntes, apartado 4](../UD3-funciones/apuntes.md#4-sobrecarga-y-recursividad)).

**7.** Cambia el `main` por esto:

```java
        System.out.println("Total: " + sumaCifras(9075, 0));
```

Copia lo que sale por pantalla. ¿Por qué `sumaCifras(90)` devuelve 9? ¿Qué líneas de la traza son la ida y cuáles la vuelta?

**Respuesta.**

```
sumaCifras(9075)
  sumaCifras(907)
    sumaCifras(90)
      sumaCifras(9)
      devuelve 9
    devuelve 9
  devuelve 16
devuelve 21
Total: 21
```

`sumaCifras(90)` calcula `90 % 10 + sumaCifras(90 / 10)`: la última cifra es 0, y la suma de las cifras de 9 es 9 (caso base), así que devuelve 0 + 9 = 9. Las cuatro primeras líneas son la **ida**: cada llamada empieza y se queda esperando a la siguiente, hasta `sumaCifras(9)`, el caso base. Las cuatro `devuelve` son la **vuelta**, de la última llamada a la primera: 9; 0 + 9 = 9; 7 + 9 = 16; y 5 + 16 = 21. `Total` sale al final porque el `println` del `main` necesita lo que devuelve la primera llamada, y esa es la última en terminar ([apuntes, apartado 5](../UD3-funciones/apuntes.md#5-cómo-se-ejecuta-una-función-recursiva)).

**8.** En `factorial`, cambia el caso base: en lugar de `if (n == 0) {`, escribe `if (n == 1) {`. Compila, ejecuta y copia las líneas que salen hasta las tres primeras que empiezan por `at`. ¿Qué llamada no llega nunca al caso base, y por qué?

**Respuesta.**

```
Sobrecarga
8
8
2.5
3.0
Factorial
Exception in thread "main" java.lang.StackOverflowError
	at recursividad.Calculos.factorial(Calculos.java:32)
	at recursividad.Calculos.factorial(Calculos.java:32)
	at recursividad.Calculos.factorial(Calculos.java:32)
```

(y cientos de líneas `at` más, todas iguales). El `for` del `main` empieza por `factorial(0)`. Con el caso base en `n == 1`, `factorial(0)` no es el caso base y llama a `factorial(-1)`, que llama a `factorial(-2)`… Cada llamada se aleja más del 1, nunca se llega al caso base y las llamadas pendientes llenan la pila: `StackOverflowError`. No sale `0! = …` porque el programa termina antes de poder escribirlo. La línea 32 es la de la llamada recursiva, `return n * factorial(n - 1);` ([apuntes, apartado 5](../UD3-funciones/apuntes.md#5-cómo-se-ejecuta-una-función-recursiva)).

**9.** En `factorial`, cambia el tipo que devuelve: en lugar de `static long factorial(int n) {`, escribe `static int factorial(int n) {`. Compila, ejecuta y copia el bloque `Factorial` de la salida. ¿Por qué `20!` sale negativo?

**Respuesta.**

```
Factorial
0! = 1
1! = 1
2! = 2
3! = 6
4! = 24
5! = 120
20! = -2102132736
```

Compila, porque `n * factorial(n - 1)` es una multiplicación entre `int`. Pero un `int` solo llega hasta 2147483647, y `20!` es 2432902008176640000: no cabe. Cuando un `int` se pasa de su máximo, Java no avisa; el resultado da la vuelta y sale un número que no tiene sentido, aquí negativo. Por eso `factorial` devuelve `long`, en el que sí cabe `20!` (el paso 3 del programa).

**10.** Añade este método a `Calculos`, encima de `sangrar`:

```java
    // Devuelve cuántas cifras tiene n (n >= 0)
    static int contarCifras(int n) {
        if (n < 10) {
            return 1;
        }
        return 1 + contarCifras(n / 10);
    }
```

y cambia el `main` por esto:

```java
        System.out.println(contarCifras(7));
        System.out.println(contarCifras(0));
        System.out.println(contarCifras(472));
        System.out.println(contarCifras(2026000));
```

Copia lo que sale por pantalla. ¿Cuál es el caso base y cuál la llamada recursiva? Haz la traza de `contarCifras(472)` con una tabla como la del paso 4 del programa.

**Respuesta.**

```
1
1
3
7
```

**Caso base:** `n < 10`, un número de una sola cifra (también el 0): devuelve 1 sin volver a llamar. **Llamada recursiva:** una cifra, la última, más las cifras de `n / 10`, que tiene una cifra menos y se acerca al caso base. Los ceros cuentan como cifras: `2026000` tiene 7.

| Llamada | `n` | `n / 10` | Ida: qué calcula | Vuelta: qué devuelve |
|---|---|---|---|---|
| `contarCifras(472)` | 472 | 47 | `1 + contarCifras(47)` | `1 + 2 = 3` |
| `contarCifras(47)` | 47 | 4 | `1 + contarCifras(4)` | `1 + 1 = 2` |
| `contarCifras(4)` | 4 | | Caso base | `1` |

## Cuestiones sobre los apuntes

**11.** Un método recibe un `int` y le suma 1; otro recibe un `String` y le añade `"!"`. Después de llamarlos, ¿cambian las variables del que llama? ¿Por qué? ¿Qué hay que hacer para que el que llama se quede con el valor nuevo?

**Respuesta.** *([apuntes, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito))* En ninguno. Con un `int`, el método recibe una copia del valor y solo cambia su copia. Con un `String` pasa lo mismo: el parámetro pasa a tener un texto nuevo, pero la variable del que llama sigue con el suyo. Para quedarse con el cambio, el método tiene que devolver el valor nuevo y el que llama, guardarlo (como `temperatura = subirGrados(temperatura, 10);` en el programa de métodos).

**12.** ¿Qué es la sobrecarga de métodos? ¿Qué es un método recursivo y qué pasa si no tiene caso base?

**Respuesta.** *([apuntes, apartado 4](../UD3-funciones/apuntes.md#4-sobrecarga-y-recursividad))* Sobrecarga: varios métodos con el mismo nombre y distintos parámetros (Java elige según los argumentos). Recursivo: un método que se llama a sí mismo con un problema más pequeño; sin caso base no para nunca y da `StackOverflowError`.

**13.** ¿Qué es el ámbito de una variable? ¿Pueden dos métodos distintos tener una variable con el mismo nombre?

**Respuesta.** *([apuntes, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito))* La parte del código donde existe: el método o el bloque `{ }` donde se declara. Sí: cada una solo existe en su método y no chocan.
