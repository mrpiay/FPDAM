# PROG · Programa guiado · Sobrecarga y recursividad

**Para descargar:** el [proyecto terminado](02-sobrecarga-y-recursividad.zip), con la carpeta `calculos`, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`calculos`**, un programa en Java con varios cálculos pequeños: el mayor de dos o tres números, el factorial de un número y la suma de sus cifras.

Cada cálculo sirve para ver una idea:

- **Sobrecarga:** varios métodos con el mismo nombre y distintos parámetros, y cómo elige Java cuál llamar.
- **Recursividad:** métodos que se llaman a sí mismos, con un **caso base** y una **llamada recursiva**; cómo se siguen sus llamadas con una **traza**, y qué pasa si falta el caso base.

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**.

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué calcula el programa y qué método hace cada cosa.
- **Parte 2. Implementación paso a paso:** se crea el proyecto y se escribe cada método. Después de cada paso se compila y se comprueba la salida.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Cómo se organiza el código](#2-cómo-se-organiza-el-código)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 1 · Crear el proyecto](#paso-1--crear-el-proyecto)
  - [Paso 2 · Sobrecarga: el mayor de varios números](#paso-2--sobrecarga-el-mayor-de-varios-números)
  - [Paso 3 · Recursividad: el factorial](#paso-3--recursividad-el-factorial)
  - [Paso 4 · La suma de las cifras](#paso-4--la-suma-de-las-cifras)
  - [Paso 5 · Ver las llamadas: la traza](#paso-5--ver-las-llamadas-la-traza)
  - [Paso 6 · Sin caso base: StackOverflowError](#paso-6--sin-caso-base-stackoverflowerror)
- [Si algo falla](#si-algo-falla)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

| Cálculo | Ejemplo | Resultado |
|---|---|---|
| El mayor de dos enteros | `3` y `8` | `8` |
| El mayor de tres enteros | `3`, `8` y `5` | `8` |
| El mayor de dos decimales | `2.5` y `1.5` | `2.5` |
| El factorial de un número, `n!` | `4! = 4 · 3 · 2 · 1` | `24` |
| La suma de las cifras de un número | `472`: `4 + 7 + 2` | `13` |

No hay menú: el `main` llama a los métodos con datos de prueba e imprime lo que devuelven.

## 2. Cómo se organiza el código

Todo va en una sola clase, `Calculos`, del paquete `recursividad`:

```
calculos/
└── src/
    └── recursividad/
        └── Calculos.java   los métodos y el main
```

Los métodos son `static`: se llaman sin crear objetos. Al terminar, la clase tiene estos:

| Método | Qué recibe | Qué devuelve | Paso |
|---|---|---|---|
| `maximo` | Dos `int` | El mayor (`int`) | 2 |
| `maximo` | Tres `int` | El mayor (`int`) | 2 |
| `maximo` | Dos `double` | El mayor (`double`) | 2 |
| `factorial` | Un `int` | Su factorial (`long`) | 3 |
| `sumaCifras` | Un `int` | La suma de sus cifras (`int`) | 4 |
| `sangrar` | Un nivel | Nada: imprime espacios | 5 |
| `sumaCifras` | Un `int` y un nivel | La suma de sus cifras, e imprime cada llamada | 5 |
| `sumaCifrasSinFin` | Un `int` | Nunca termina: es el error a propósito del paso 6 | 6 |

Hay tres métodos `maximo` y dos `sumaCifras`: eso es la sobrecarga.

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto

**Qué se consigue.** El proyecto `calculos`, con una clase que compila y escribe su título.

**Lo que hay que saber.**

- La clase va en el paquete `recursividad`, así que su archivo está en `src/recursividad/` y se ejecuta con su nombre completo, `recursividad.Calculos` ([UD1, apartado 2](../../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar)).
- Los métodos de este programa son `static`, como los de [Métodos](01-metodos.md): se llaman sin crear objetos ([apuntes, apartado 1](../apuntes.md#1-qué-es-una-función-método)).

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/calculos/src/recursividad
cd ~/dam/prog/calculos
code .
```

Desde la carpeta `calculos/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/recursividad/*.java
java -cp bin recursividad.Calculos
```

Crea `src/recursividad/Calculos.java`:

```java
package recursividad;

// Cálculos con métodos sobrecargados y recursivos
public class Calculos {

    public static void main(String[] args) {
        System.out.println("Cálculos");
    }
}
```

**Comprueba que…** al compilar y ejecutar, sale:

```
Cálculos
```

---

## Paso 2 · Sobrecarga: el mayor de varios números

**Qué se consigue.** Tres métodos `maximo` con el mismo nombre y distintos parámetros, y ver cuál elige Java en cada llamada.

**Lo que hay que saber.**

- Los tres se llaman `maximo`, pero sus parámetros son distintos: en **número** (dos o tres) o en **tipo** (`int` o `double`). Esto es la **sobrecarga** ([apuntes, apartado 4](../apuntes.md#4-sobrecarga-y-recursividad)).
- El de tres enteros no repite la comparación: usa el de dos, primero con `a` y `b`, y después con el mayor de los dos y `c`.
- Java elige el método mirando los **argumentos** de la llamada: el que coincide en número y tipo y, si no hay ninguno, uno al que se pueda llegar convirtiendo `int` en `double`.
- `System.out.println` es un método sobrecargado: hay uno para `int`, otro para `double`, otro para `String`… Por eso imprime cualquier cosa.
- Lo que **no** vale es cambiar solo el tipo de lo que devuelve.

**Qué hay que hacer.**

En `Calculos.java`, encima del `main`, añade tres métodos que se llaman igual:

```java
    // Devuelve el mayor de dos enteros
    static int maximo(int a, int b) {
        if (a > b) {
            return a;
        }
        return b;
    }

    // Devuelve el mayor de tres enteros: mismo nombre, un parámetro más
    static int maximo(int a, int b, int c) {
        return maximo(maximo(a, b), c);
    }

    // Devuelve el mayor de dos decimales: mismo nombre, otro tipo
    static double maximo(double a, double b) {
        if (a > b) {
            return a;
        }
        return b;
    }
```

Cambia el `main` por este:

```java
    public static void main(String[] args) {
        System.out.println("Sobrecarga");
        System.out.println(maximo(3, 8));       // (int, int)
        System.out.println(maximo(3, 8, 5));    // (int, int, int)
        System.out.println(maximo(2.5, 1.5));   // (double, double)
        System.out.println(maximo(3, 2.5));     // (double, double): el 3 pasa a 3.0
    }
```

**Comprueba que…** sale:

```
Sobrecarga
8
8
2.5
3.0
```

Java elige el método mirando los **argumentos** de la llamada:

| Llamada | Argumentos | Método que elige | Por qué |
|---|---|---|---|
| `maximo(3, 8)` | `int`, `int` | `maximo(int a, int b)` | Coinciden en número y tipo |
| `maximo(3, 8, 5)` | `int`, `int`, `int` | `maximo(int a, int b, int c)` | Es el único con tres parámetros |
| `maximo(2.5, 1.5)` | `double`, `double` | `maximo(double a, double b)` | Coinciden en número y tipo |
| `maximo(3, 2.5)` | `int`, `double` | `maximo(double a, double b)` | No hay uno `(int, double)`; el `3` se convierte a `3.0`, por eso sale `3.0` y no `3` |

Para comprobar que no vale cambiar solo el tipo de lo que devuelve, añade este método debajo de los otros tres y compila:

```java
    static double maximo(int a, int b) {
        return a;
    }
```

**Comprueba que…** no compila y sale (el número de línea depende de dónde se escriba):

```
src/recursividad/Calculos.java:27: error: method maximo(int,int) is already defined in class Calculos
    static double maximo(int a, int b) {
                  ^
1 error
```

`is already defined` («ya está definido»): ya hay un `maximo` con parámetros `(int, int)`, y en una llamada como `maximo(3, 8)` Java no sabría cuál de los dos usar. **Borra el método**, compila y ejecuta otra vez.

---

## Paso 3 · Recursividad: el factorial

**Qué se consigue.** Un método recursivo, `factorial`, que calcula `n!` llamándose a sí mismo.

**Lo que hay que saber.**

- El factorial de un número es el producto de él y todos los anteriores hasta 1: `4! = 4 · 3 · 2 · 1 = 24`. Pero también se puede decir así: `4! = 4 · 3!`. Es decir, el factorial de `n` es `n` por el factorial de `n - 1`, y el de 0 es 1. Esa definición se escribe tal cual en Java: `factorial` se llama a sí mismo, es un método **recursivo** ([apuntes, apartado 4](../apuntes.md#4-sobrecarga-y-recursividad)).
- El **caso base** es el que se resuelve sin volver a llamar: `0! = 1`. Es el que hace que pare.
- La **llamada recursiva** llama al mismo método con un problema **más pequeño**, `n - 1`, que se acerca cada vez más al caso base.
- Devuelve `long` porque los factoriales crecen muy deprisa: `20!` no cabe en un `int`.
- Cada llamada tiene su propia `n`: no es una sola variable que va cambiando. Cómo se ejecuta una llamada recursiva está en los [apuntes, apartado 5](../apuntes.md#5-cómo-se-ejecuta-una-función-recursiva).

**Qué hay que hacer.**

Debajo del último `maximo`, añade:

```java
    // Devuelve el factorial de n (n >= 0): 4! = 4 · 3 · 2 · 1 = 24, y 0! = 1
    static long factorial(int n) {
        if (n == 0) {                    // caso base: se sabe sin calcular
            return 1;
        }
        return n * factorial(n - 1);     // llamada recursiva: un problema más pequeño
    }
```

Al final del `main`, añade:

```java
        System.out.println("Factorial");
        for (int n = 0; n <= 5; n++) {
            System.out.println(n + "! = " + factorial(n));
        }
        System.out.println("20! = " + factorial(20));
```

**Comprueba que…** debajo de lo del paso 2, sale:

```
Factorial
0! = 1
1! = 1
2! = 2
3! = 6
4! = 24
5! = 120
20! = 2432902008176640000
```

Así se calcula `factorial(4)`. Cada llamada se queda esperando a la siguiente (ida) hasta llegar al caso base; después, cada una termina su cuenta con lo que le devuelven (vuelta), de abajo arriba:

| Llamada | `n` | Ida: qué calcula | Vuelta: qué devuelve |
|---|---|---|---|
| `factorial(4)` | 4 | `4 * factorial(3)` | `4 * 6 = 24` |
| `factorial(3)` | 3 | `3 * factorial(2)` | `3 * 2 = 6` |
| `factorial(2)` | 2 | `2 * factorial(1)` | `2 * 1 = 2` |
| `factorial(1)` | 1 | `1 * factorial(0)` | `1 * 1 = 1` |
| `factorial(0)` | 0 | Caso base | `1` |

---

## Paso 4 · La suma de las cifras

**Qué se consigue.** Otro método recursivo, `sumaCifras`, que suma las cifras de un número quitándole una cifra en cada llamada.

**Lo que hay que saber.**

- Es otro problema que se parte en uno más pequeño: la suma de las cifras de `472` es la última cifra, `2`, más la suma de las cifras de `47`. Y la de `47` es `7` más la de `4`, que es `4` porque tiene una sola cifra ([apuntes, apartado 4](../apuntes.md#4-sobrecarga-y-recursividad)).
- Para separar la última cifra se usan dos operaciones de la UD1 ([UD1, apartado 4](../../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones)):

  | Operación | Con `472` | Qué da |
  |---|---|---|
  | `n % 10` | `472 % 10` | `2`: la última cifra (el resto de dividir entre 10) |
  | `n / 10` | `472 / 10` | `47`: el número sin la última cifra (división entera) |

- **Caso base:** un número de una sola cifra (`n < 10`) suma lo que vale.
- **Llamada recursiva:** la última cifra más la suma de las cifras del resto. `n / 10` tiene una cifra menos, así que siempre se llega al caso base.

**Qué hay que hacer.**

Debajo de `factorial`, añade:

```java
    // Devuelve la suma de las cifras de n (n >= 0): 472 da 4 + 7 + 2 = 13
    static int sumaCifras(int n) {
        if (n < 10) {                    // caso base: una sola cifra
            return n;
        }
        return n % 10 + sumaCifras(n / 10); // la última cifra + la suma del resto
    }
```

Al final del `main`, añade:

```java
        System.out.println("Suma de cifras");
        System.out.println(sumaCifras(7));      // 7
        System.out.println(sumaCifras(472));    // 4 + 7 + 2 = 13
        System.out.println(sumaCifras(2026));   // 2 + 0 + 2 + 6 = 10
```

**Comprueba que…** debajo de lo del paso 3, sale:

```
Suma de cifras
7
13
10
```

La traza de `sumaCifras(472)`:

| Llamada | `n` | `n % 10` | `n / 10` | Ida: qué calcula | Vuelta: qué devuelve |
|---|---|---|---|---|---|
| `sumaCifras(472)` | 472 | 2 | 47 | `2 + sumaCifras(47)` | `2 + 11 = 13` |
| `sumaCifras(47)` | 47 | 7 | 4 | `7 + sumaCifras(4)` | `7 + 4 = 11` |
| `sumaCifras(4)` | 4 | | | Caso base | `4` |

---

## Paso 5 · Ver las llamadas: la traza

**Qué se consigue.** Que el propio programa imprima la traza de `sumaCifras`: cada llamada, más a la derecha que la anterior, y lo que devuelve.

**Lo que hay que saber.**

- La tabla del paso 4 se puede hacer imprimir al propio programa con una **segunda versión** de `sumaCifras`, con un parámetro más, `nivel`, que cuenta cuántas llamadas hay por encima. Hay dos `sumaCifras`: uno con un parámetro y otro con dos. La sobrecarga del paso 2 y la recursividad, juntas ([apuntes, apartado 5](../apuntes.md#5-cómo-se-ejecuta-una-función-recursiva)).
- Al entrar, imprime con qué número se ha llamado; antes de salir, lo que devuelve. Entre medias, si no es el caso base, se llama a sí mismo con `nivel + 1`. En lugar de dos `return`, guarda el resultado en `resultado` y lo devuelve al final, para poder imprimirlo antes.
- La **ida** son las llamadas que empiezan y se quedan esperando a la siguiente, hasta el caso base, que devuelve sin llamar a nadie.
- La **vuelta** es cada llamada que termina, de la última a la primera. Cada `devuelve` está a la altura de su llamada.

**Qué hay que hacer.**

Debajo de `sumaCifras`, añade:

```java
    // Imprime dos espacios por cada nivel, para sangrar la traza
    static void sangrar(int nivel) {
        for (int i = 0; i < nivel; i++) {
            System.out.print("  ");
        }
    }

    // La misma suma de cifras, pero imprime cada llamada y lo que devuelve.
    // Sobrecarga de sumaCifras: un parámetro más, el nivel de la llamada.
    static int sumaCifras(int n, int nivel) {
        sangrar(nivel);
        System.out.println("sumaCifras(" + n + ")");
        int resultado;
        if (n < 10) {
            resultado = n;
        } else {
            resultado = n % 10 + sumaCifras(n / 10, nivel + 1);
        }
        sangrar(nivel);
        System.out.println("devuelve " + resultado);
        return resultado;
    }
```

Al final del `main`, añade:

```java
        System.out.println("Traza");
        sumaCifras(472, 0);
```

La llamada lleva dos argumentos, así que Java elige la versión con traza. Lo que devuelve no se usa: aquí solo interesa lo que imprime.

**Comprueba que…** debajo de lo del paso 4, sale:

```
Traza
sumaCifras(472)
  sumaCifras(47)
    sumaCifras(4)
    devuelve 4
  devuelve 11
devuelve 13
```

Las tres primeras líneas son la ida; `sumaCifras(4)` es el caso base, y las tres últimas son la vuelta.

---

## Paso 6 · Sin caso base: StackOverflowError

**Qué se consigue.** Ver qué pasa con un método recursivo sin caso base.

**Lo que hay que saber.**

- Cada llamada que no ha terminado ocupa un sitio en la **pila de llamadas**, la memoria donde Java guarda las llamadas pendientes. La pila tiene un tamaño limitado ([apuntes, apartado 5](../apuntes.md#5-cómo-se-ejecuta-una-función-recursiva)).
- Sin caso base, las llamadas se acumulan hasta llenarla: es el **`StackOverflowError`** («desbordamiento de la pila»).
- En el mensaje de error, cada línea `at ...` es una llamada pendiente, con la línea de `Calculos.java` donde se hace.

**Qué hay que hacer.**

Debajo del `sumaCifras` con traza, añade:

```java
    // Error a propósito: no tiene caso base, así que no para nunca
    static int sumaCifrasSinFin(int n) {
        return n % 10 + sumaCifrasSinFin(n / 10);
    }
```

Es `sumaCifras` sin el `if`. Llega a `0`, pero como nadie le dice que pare, sigue llamándose con `0 / 10`, que es `0`, una y otra vez.

Al final del `main`, añade la llamada:

```java
        System.out.println("Sin caso base");
        sumaCifrasSinFin(472);
```

**Comprueba que…** debajo de la traza, el programa termina con un error que ocupa cientos de líneas, todas iguales (la `68` es la línea donde se hace la llamada):

```
Sin caso base
Exception in thread "main" java.lang.StackOverflowError
	at recursividad.Calculos.sumaCifrasSinFin(Calculos.java:68)
	at recursividad.Calculos.sumaCifrasSinFin(Calculos.java:68)
	at recursividad.Calculos.sumaCifrasSinFin(Calculos.java:68)
	at recursividad.Calculos.sumaCifrasSinFin(Calculos.java:68)
	...
```

Ya se ha visto el error: **borra esas dos líneas** del `main`. El método `sumaCifrasSinFin` se queda en la clase, sin que nadie lo llame, como ejemplo de lo que pasa sin caso base.

**Comprueba que…** al compilar y ejecutar otra vez, el programa termina sin error y su última línea es la de la traza, `devuelve 13`.

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| `method maximo(int,int) is already defined` | Que no haya dos métodos con el mismo nombre y los mismos tipos de parámetros. Cambiar solo el tipo de retorno o el nombre de los parámetros no basta (paso 2) |
| `no suitable method found for ...` | Que exista una versión del método para esos argumentos: por ejemplo, no hay `maximo` para cuatro números ni para `String` |
| `maximo(3, 2.5)` da `3.0` y no `3` | Es lo esperado: no hay `maximo(int, double)` y Java usa el de dos `double` |
| `StackOverflowError` en `factorial` o `sumaCifras` | Que el caso base esté y se alcance: que la llamada sea con `n - 1` o `n / 10`, no con `n`. Con un número negativo, `factorial` tampoco llega nunca a `0` |
| El factorial sale negativo, como `21! = -4249290049419214848` | El resultado no cabe en un `long`: `20!` es el mayor que cabe |
| La traza sale sin sangrar | Que la llamada recursiva sea con `nivel + 1` y que `sangrar` imprima con `print`, no con `println` |
| `Could not find or load main class` | Que se ejecute desde la carpeta `calculos/` y con el nombre completo: `recursividad.Calculos` |
| Las tildes salen mal en la terminal de Windows | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin recursividad.Calculos`. En la terminal de Linux salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `calculos` compila y escribe su título (paso 1) |  |
| Cada llamada a `maximo` usa el método que le corresponde, y el error del paso 2 sale al compilar (paso 2) |  |
| Sale el factorial de los números del paso 3 (paso 3) |  |
| Sale la suma de las cifras de los números del paso 4 (paso 4) |  |
| La traza de `sumaCifras` sale sangrada, una llamada por línea (paso 5) |  |
| Con la llamada a `sumaCifrasSinFin`, el programa termina con `StackOverflowError`; sin ella, termina en la traza (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Escribe un método recursivo, `int contarCifras(int n)`, que devuelva cuántas cifras tiene un número (`n >= 0`): `472` tiene 3. En el `main`, después del bloque de la suma de cifras, pruébalo con 7, 472 y 3141.

**Pista.** Es casi igual que `sumaCifras`. El caso base es el mismo, un número de una sola cifra, pero devuelve cuántas cifras tiene, no la cifra. Y en la llamada recursiva, en lugar de sumar la última cifra (`n % 10`), se suma 1.

**Debe salir**, entre `Suma de cifras` y `Traza`:

```
Número de cifras
1
3
4
```

<details>
<summary>Solución</summary>

Debajo de `sumaCifras(int n)`:

```java
    // Devuelve cuántas cifras tiene n (n >= 0): 472 tiene 3
    static int contarCifras(int n) {
        if (n < 10) {                    // caso base: una sola cifra
            return 1;
        }
        return 1 + contarCifras(n / 10); // una cifra + las del resto
    }
```

En el `main`, debajo de las tres llamadas a `sumaCifras`:

```java
        System.out.println("Número de cifras");
        System.out.println(contarCifras(7));    // 1
        System.out.println(contarCifras(472));  // 3
        System.out.println(contarCifras(3141)); // 4
```

- El caso base es un número menor que 10: tiene una cifra, y se sabe sin calcular.
- `n / 10` quita la última cifra (`472 / 10` es `47`), así que cada llamada trabaja con un número más corto y se acaba llegando al caso base.
- La traza de `contarCifras(472)`: `1 + contarCifras(47)` → `1 + (1 + contarCifras(4))` → `1 + (1 + 1)` = `3`.
- `0` también tiene una cifra, y como es menor que 10, devuelve `1`.

</details>

---

## Más práctica

Tres programas de sobrecarga y recursividad. Cada uno va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/recursividad/`; se compila y se ejecuta como en el paso 1, con el nombre de su clase (`java -cp bin recursividad.Piramide`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. Pirámides de cualquier carácter

Escribe el programa **`piramide`** (clase `Piramide`) con dos métodos sobrecargados que escriben una pirámide centrada: en la primera línea, un carácter; en cada línea siguiente, dos más.

- `void piramide(char c, int lineas)` escribe la pirámide con el carácter `c` y el número de líneas que recibe.
- `void piramide(int lineas)` la escribe con asteriscos, llamando al otro.

En el `main`, prueba `piramide(6)`, una línea en blanco y `piramide('a', 4)`.

**Debe salir**:

```
     *
    ***
   *****
  *******
 *********
***********

   a
  aaa
 aaaaa
aaaaaaa
```

<details>
<summary>Solución</summary>

`src/recursividad/Piramide.java`:

```java
package recursividad;

// piramide: pirámides de un carácter, con un método sobrecargado
public class Piramide {

    public static void main(String[] args) {
        piramide(6);
        System.out.println();
        piramide('a', 4);
    }

    // Escribe una pirámide de asteriscos con el número de líneas que recibe
    static void piramide(int lineas) {
        piramide('*', lineas);
    }

    // Escribe una pirámide del carácter c con el número de líneas que recibe
    static void piramide(char c, int lineas) {
        for (int i = 1; i <= lineas; i++) {
            for (int j = 1; j <= lineas - i; j++) {        // espacios a la izquierda
                System.out.print(' ');
            }
            for (int j = 1; j <= 2 * i - 1; j++) {         // 1, 3, 5... caracteres
                System.out.print(c);
            }
            System.out.println();
        }
    }
}
```

- Los dos métodos se llaman igual y se distinguen por los parámetros: `piramide(6)` tiene uno, un `int`, y `piramide('a', 4)` tiene dos ([apuntes, apartado 4](../apuntes.md#4-sobrecarga-y-recursividad)).
- `piramide(int)` no repite el dibujo: llama a `piramide(char, int)` con `'*'`. Si cambia la forma de dibujar, solo se cambia en un sitio.
- En la línea `i` van `lineas - i` espacios y `2 * i - 1` caracteres: con 6 líneas, la primera lleva 5 espacios y 1 asterisco, y la última, 0 espacios y 11 asteriscos.

</details>

### 2. La suma de 1 a N, recursiva

Escribe el programa **`suma-1-a-n`** (clase `Sumas`) con dos métodos:

- `int suma1aN(int n)`, **recursivo**, devuelve la suma de los enteros de 1 a `n` (`n` de 1 o más): 1 + 2 + … + n.
- `double intermedio1aN(int n)` devuelve el valor intermedio entre 1 y `n`: (1 + n) / 2.

En el `main`, prueba `suma1aN(6)`, `intermedio1aN(6)` y `suma1aN(1)`.

**Debe salir**:

```
Suma de 1 a 6: 21
Intermedio entre 1 y 6: 3.5
Suma de 1 a 1: 1
```

<details>
<summary>Solución</summary>

`src/recursividad/Sumas.java`:

```java
package recursividad;

// suma-1-a-n: la suma de 1 a N, recursiva, y el valor intermedio
public class Sumas {

    public static void main(String[] args) {
        System.out.println("Suma de 1 a 6: " + suma1aN(6));
        System.out.println("Intermedio entre 1 y 6: " + intermedio1aN(6));
        System.out.println("Suma de 1 a 1: " + suma1aN(1));
    }

    // Devuelve 1 + 2 + ... + n (n >= 1)
    static int suma1aN(int n) {
        if (n == 1) {               // caso base
            return 1;
        }
        return n + suma1aN(n - 1);
    }

    // Devuelve el valor intermedio entre 1 y n
    static double intermedio1aN(int n) {
        return (1 + n) / 2.0;
    }
}
```

- Es como el factorial del paso 3, sumando en lugar de multiplicar: la suma de 1 a 6 es 6 más la suma de 1 a 5.
- El caso base es `n == 1`: la suma de 1 a 1 es 1, sin calcular nada.
- La traza de `suma1aN(3)`: `3 + suma1aN(2)` → `3 + (2 + suma1aN(1))` → `3 + (2 + 1)` = `6`.
- En `intermedio1aN`, el `2.0` hace que la división sea decimal: `(1 + 6) / 2` daría `3`.

</details>

### 3. La suma de los cuadrados

Escribe el programa **`suma-de-cuadrados`** (clase `Cuadrados`) con el método recursivo `int sumaCuadrados(int n)`, que devuelve la suma de los cuadrados de los números de 1 a `n`: 1² + 2² + … + n². En el `main`, calcula la suma de los cuadrados de los 5 primeros números naturales y la de los 3 primeros.

**Debe salir**:

```
Suma de los cuadrados de 1 a 5: 55
Suma de los cuadrados de 1 a 3: 14
```

<details>
<summary>Solución</summary>

`src/recursividad/Cuadrados.java`:

```java
package recursividad;

// suma-de-cuadrados: la suma de los cuadrados de los primeros números naturales, recursiva
public class Cuadrados {

    public static void main(String[] args) {
        System.out.println("Suma de los cuadrados de 1 a 5: " + sumaCuadrados(5));
        System.out.println("Suma de los cuadrados de 1 a 3: " + sumaCuadrados(3));
    }

    // Devuelve 1² + 2² + ... + n² (n >= 1)
    static int sumaCuadrados(int n) {
        if (n == 1) {                       // caso base
            return 1;
        }
        return n * n + sumaCuadrados(n - 1);
    }
}
```

- La suma de los cuadrados hasta `n` es `n * n` más la suma de los cuadrados hasta `n - 1`.
- 1 + 4 + 9 + 16 + 25 = 55, y 1 + 4 + 9 = 14.
- Cada llamada recibe un número menor, así que se acaba llegando al caso base, `n == 1`. Con `sumaCuadrados(0)` no se llegaría nunca: `n` iría bajando a -1, -2… hasta el `StackOverflowError` del paso 6.

</details>

---

## Para ampliar

El reto: la **potencia**, recursiva y sobrecargada.

`2⁵ = 2 · 2⁴`: la potencia de una base con exponente `e` es la base por la potencia con exponente `e - 1`, y cualquier número elevado a `0` es `1`.

- Escribe `long potencia(int base, int exponente)`, recursivo: el caso base es `exponente == 0`.
- Escribe, con el mismo nombre, `double potencia(double base, int exponente)`, para bases con decimales.
- Haz en papel la traza de `potencia(2, 3)`, con una tabla como la del paso 3.

**Comprueba que** estas llamadas dan:

| Llamada | Resultado |
|---|---|
| `potencia(2, 10)` | `1024` |
| `potencia(3, 0)` | `1` |
| `potencia(2, 3)` | `8` |
| `potencia(1.5, 2)` | `2.25` |

**Dónde consultar.**

- **Sobrecarga y recursividad:** [apuntes, apartado 4](../apuntes.md#4-sobrecarga-y-recursividad).
- **La pila de llamadas, la traza y el `StackOverflowError`:** [apuntes, apartado 5](../apuntes.md#5-cómo-se-ejecuta-una-función-recursiva).
- **Libro:** Paraninfo, *Programación*, cap. 4 «Funciones»: 4.5 «Sobrecarga de funciones» (p. 109) y 4.6 «Recursividad» (p. 110).
