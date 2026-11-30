# PROG · Programa guiado · Decidir con `if` y `switch`

**Para descargar:** el [proyecto terminado](01-seleccion.zip), con la carpeta `piscina`, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`piscina`**, un programa en Java que pregunta la edad, el día de la semana y si se es socio, y calcula cuánto cuesta la entrada.

El objetivo no es solo que el programa funcione, sino aprender las **estructuras de selección**: `if`, `if-else`, `if-else if` encadenados y `switch` (con flechas), con condiciones simples y compuestas (`&&`, `||` y `!`). Todo va en el `main`, sin bucles: cada dato se pregunta una sola vez.

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**, como en la UD1.

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué hace el programa y qué decisiones toma.
- **Parte 2. Implementación paso a paso:** se crea el proyecto y se añade cada decisión. Después de cada paso se compila, se ejecuta y se comprueba la salida.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Qué decisiones toma](#2-qué-decisiones-toma)
  - [3. Cómo se organiza el código](#3-cómo-se-organiza-el-código)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 1 · Crear el proyecto y leer la edad](#paso-1--crear-el-proyecto-y-leer-la-edad)
  - [Paso 2 · Dos caminos: `if-else`](#paso-2--dos-caminos-if-else)
  - [Paso 3 · Varios caminos: `if-else if`](#paso-3--varios-caminos-if-else-if)
  - [Paso 4 · Condiciones compuestas: `&&`, `||` y `!`](#paso-4--condiciones-compuestas---y-)
  - [Paso 5 · Un valor entre varios: `switch`](#paso-5--un-valor-entre-varios-switch)
- [Si algo falla](#si-algo-falla)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

El programa pregunta tres datos, uno detrás de otro, y después de cada uno dice lo que ha decidido:

| Dato | Qué se escribe | Ejemplo |
|---|---|---|
| Edad | Un número entero de 0 a 120 | `20` |
| Día | Un número del 1 (lunes) al 7 (domingo) | `3` |
| Socio | `s` (sí) o `n` (no) | `s` |

Con esos datos, una persona de 20 años, socia, que va el miércoles, paga 4 €:

```
Edad: 20
Mayor de edad
Tarifa general: 5 €
Día (1 = lunes, 7 = domingo): 3
Día: miércoles
¿Socio? (s/n): s
Descuento de socio: 1 €
Total: 4 €
```

En esta guía, lo que escribe la persona va detrás de los dos puntos (`:`) de cada pregunta, y después se pulsa **Intro**. Lo demás lo escribe el programa.

## 2. Qué decisiones toma

| Decisión | Regla | Estructura |
|---|---|---|
| ¿Mayor o menor de edad? | Mayor de edad si tiene 18 años o más | `if-else`: dos caminos |
| La tarifa | Menos de 3 años, gratis (0 €); de 3 a 17, infantil (3 €); de 18 a 64, general (5 €); 65 o más, sénior (2 €) | `if-else if`: varios intervalos |
| ¿La edad es válida? | Tiene que estar entre 0 y 120. Si no, avisa y termina | Condición compuesta con `&&` y `!` |
| ¿Es socio? | Vale `s` o `S` | Condición compuesta con `\|\|` |
| El día | Del 1 al 7: el nombre del día, y si es fin de semana (6 y 7). Otro número avisa y termina | `switch`: un valor entre varios |
| El descuento | Los socios pagan 1 € menos de lunes a viernes, si la entrada no es gratuita | Condición compuesta con `&&` y `!` |

## 3. Cómo se organiza el código

Una sola clase, `Piscina`, en el paquete `seleccion`, con todo el código en el `main`:

```
piscina/
└── src/
    └── seleccion/
        └── Piscina.java   el main: lee los datos y decide
```

Los datos se leen con `Scanner`, como en la UD1: `teclado.nextLine()` lee la línea escrita e `Integer.parseInt` la convierte en un número entero ([UD1, apartado 6](../../UD1-fundamentos-de-java/apuntes.md#6-entrada-y-salida-por-consola)).

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto y leer la edad

**Qué se consigue.** El proyecto `piscina`, con un programa que pregunta la edad y la escribe.

**Lo que hay que saber.**

- `System.out.print` escribe la pregunta **sin** saltar de línea: así lo que se escribe queda al lado.
- Se crea un solo `Scanner`, `teclado`, al principio del `main`, y sirve para todas las preguntas.
- `-d bin` deja los `.class` en la carpeta `bin` ([UD1, apartado 2](../../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar)).
- La clase se escribe con su paquete delante: `seleccion.Piscina`.

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/piscina/src/seleccion
cd ~/dam/prog/piscina
code .
```

`mkdir -p` crea `piscina`, `src` y la carpeta del paquete de una vez.

Crea `src/seleccion/Piscina.java`:

```java
package seleccion;

import java.util.Scanner;

// Calcula el precio de la entrada a la piscina según la edad, el día y si se es socio
public class Piscina {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // La edad, como número entero
        System.out.print("Edad: ");
        int edad = Integer.parseInt(teclado.nextLine());
        System.out.println("Has escrito " + edad + " años");
    }
}
```

Desde la carpeta `piscina/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/seleccion/*.java
java -cp bin seleccion.Piscina
```

**Comprueba que…** al ejecutar y escribir `20`, sale:

```
Edad: 20
Has escrito 20 años
```

---

## Paso 2 · Dos caminos: `if-else`

**Qué se consigue.** El programa dice si la edad es de una persona mayor o menor de edad, con `if-else`.

**Lo que hay que saber.**

- La **condición** va entre paréntesis y da `true` o `false`: `edad >= 18` ([apartado 1](../apuntes.md#1-decidir-if-y-switch)).
- Si es `true`, se ejecuta el bloque del `if`; si es `false`, el del `else`. Siempre se ejecuta **uno de los dos**, y solo uno.
- Cada bloque va entre llaves `{ }`, aunque tenga una sola línea: así no hay dudas de dónde empieza y dónde acaba.

**Qué hay que hacer.**

Cambia la línea `System.out.println("Has escrito " + edad + " años");` por:

```java
        // Dos caminos: mayor o menor de edad
        if (edad >= 18) {
            System.out.println("Mayor de edad");
        } else {
            System.out.println("Menor de edad");
        }
```

**Comprueba que…** con `20`, sale:

```
Edad: 20
Mayor de edad
```

y que, al ejecutarlo otra vez con `15`, sale:

```
Edad: 15
Menor de edad
```

Prueba también con `18`: es el **límite**, y tiene que salir `Mayor de edad`, porque la condición es `>=` («mayor o igual»).

---

## Paso 3 · Varios caminos: `if-else if`

**Qué se consigue.** La tarifa de la entrada según la edad, con `if-else if` encadenados.

**Lo que hay que saber.**

- Las condiciones se miran **en orden**, de arriba abajo, y se ejecuta solo el bloque de la **primera** que se cumple ([Condiciones compuestas](../apuntes.md#condiciones-compuestas)). Con 10 años, `edad < 3` es falsa y `edad < 18` es verdadera: tarifa infantil, y las demás ya no se miran.
- Por eso `else if (edad < 18)` no necesita decir «y 3 o más»: si se llega ahí, la condición anterior ya fue falsa.
- El `else` final recoge todo lo que queda: 65 años o más.
- `precio` se declara antes, sin valor, y cada camino le da el suyo. Como el `else` final asegura que siempre se ejecuta un camino, Java sabe que `precio` siempre tiene valor al llegar a `Total`.

**Qué hay que hacer.**

Debajo del `if-else` del paso 2, añade:

```java
        // La tarifa según la edad: la primera condición que se cumple
        int precio;
        if (edad < 3) {
            precio = 0;
            System.out.println("Tarifa gratuita: 0 €");
        } else if (edad < 18) {
            precio = 3;
            System.out.println("Tarifa infantil: 3 €");
        } else if (edad < 65) {
            precio = 5;
            System.out.println("Tarifa general: 5 €");
        } else {
            precio = 2;
            System.out.println("Tarifa sénior: 2 €");
        }

        System.out.println("Total: " + precio + " €");
```

**Comprueba que…** con `20`, sale:

```
Edad: 20
Mayor de edad
Tarifa general: 5 €
Total: 5 €
```

Y prueba los límites de cada intervalo, ejecutando una vez con cada edad:

| Edad | Tarifa que debe salir |
|---|---|
| `2` | `Tarifa gratuita: 0 €` |
| `3` | `Tarifa infantil: 3 €` |
| `17` | `Tarifa infantil: 3 €` |
| `18` | `Tarifa general: 5 €` |
| `64` | `Tarifa general: 5 €` |
| `65` | `Tarifa sénior: 2 €` |

---

## Paso 4 · Condiciones compuestas: `&&`, `||` y `!`

**Qué se consigue.** Las edades imposibles se rechazan y, a quien es socio, se le descuenta 1 €, con condiciones compuestas.

**Lo que hay que saber.**

- `&&` es «y»: `edadValida` es `true` solo si se cumplen **las dos** condiciones ([UD1, apartado 4](../../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones)). Un intervalo se escribe así, repitiendo la variable: `0 <= edad <= 120` no compila.
- La condición se guarda en una variable `boolean` con un nombre que dice qué significa. Después, `!edadValida` es «no es válida»: `!` da la contraria.
- `return;` termina el `main` y, con él, el programa ([apartado 3](../apuntes.md#3-saltar-break-continue-y-return)). Así, con una edad no válida no se calcula ninguna tarifa. Un `if` sin `else` también vale: si la condición es falsa, no se hace nada y el programa sigue.
- `||` es «o»: `socio` es `true` si la respuesta es `s` **o** `S`; basta con una. Los textos se comparan con `equals`, nunca con `==` ([UD1, apartado 4](../../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones)).
- `socio && precio > 0`: el descuento se aplica solo si es socio **y** la entrada cuesta algo. Así una entrada gratuita no baja a -1 €.

**Qué hay que hacer.**

Ahora mismo, con `-5` sale `Menor de edad` y `Tarifa gratuita`. Una edad así no tiene sentido: hay que comprobarla antes de decidir nada.

Debajo de la línea `int edad = Integer.parseInt(teclado.nextLine());`, añade:

```java
        // Una edad es válida si está entre 0 y 120: las dos cosas a la vez
        boolean edadValida = edad >= 0 && edad <= 120;
        if (!edadValida) {
            System.out.println("Edad no válida.");
            return;
        }
```

Después, cambia la línea `System.out.println("Total: " + precio + " €");` por la pregunta del socio y el descuento:

```java
        // Socio: vale "s" o "S"
        System.out.print("¿Socio? (s/n): ");
        String respuesta = teclado.nextLine();
        boolean socio = respuesta.equals("s") || respuesta.equals("S");

        // Los socios pagan 1 € menos, si la entrada no es gratuita
        if (socio && precio > 0) {
            precio = precio - 1;
            System.out.println("Descuento de socio: 1 €");
        }

        System.out.println("Total: " + precio + " €");
```

**Comprueba que…** con `20` y `s`, sale:

```
Edad: 20
Mayor de edad
Tarifa general: 5 €
¿Socio? (s/n): s
Descuento de socio: 1 €
Total: 4 €
```

con `2` y `s`, sin descuento, porque la entrada es gratuita:

```
Edad: 2
Menor de edad
Tarifa gratuita: 0 €
¿Socio? (s/n): s
Total: 0 €
```

y con `-5`, y también con `130`, el programa termina enseguida:

```
Edad: -5
Edad no válida.
```

---

## Paso 5 · Un valor entre varios: `switch`

**Qué se consigue.** El día de la semana se elige con `switch`, y el descuento queda solo para los días de lunes a viernes.

**Lo que hay que saber.**

- `switch (dia)` compara `dia` con cada `case` y ejecuta **solo** el que coincide ([apartado 1](../apuntes.md#1-decidir-if-y-switch)). Cada caso va con una flecha (`->`): ejecuta lo suyo y no sigue con el siguiente.
- Un caso con una sola instrucción va en la misma línea, después de la flecha; uno con varias, entre llaves `{ }`, como el sábado, el domingo y `default`.
- `default` recoge cualquier otro número: avisa y termina con `return;`.
- `finDeSemana` empieza en `false`, y solo el sábado y el domingo lo ponen a `true`.
- Con tres condiciones unidas por `&&`, tienen que cumplirse **las tres**. `!finDeSemana` es «no es fin de semana».

**Qué hay que hacer.**

El día se escribe como un número del 1 al 7, y cada número es un caso concreto: es lo que hace `switch`.

Encima del comentario `// Socio: vale "s" o "S"`, añade:

```java
        // El día de la semana, del 1 (lunes) al 7 (domingo)
        System.out.print("Día (1 = lunes, 7 = domingo): ");
        int dia = Integer.parseInt(teclado.nextLine());
        String nombreDia;
        boolean finDeSemana = false;
        switch (dia) {
            case 1 -> nombreDia = "lunes";
            case 2 -> nombreDia = "martes";
            case 3 -> nombreDia = "miércoles";
            case 4 -> nombreDia = "jueves";
            case 5 -> nombreDia = "viernes";
            case 6 -> {
                nombreDia = "sábado";
                finDeSemana = true;
            }
            case 7 -> {
                nombreDia = "domingo";
                finDeSemana = true;
            }
            default -> {
                System.out.println("Día no válido.");
                return;
            }
        }
        System.out.println("Día: " + nombreDia);
```

Y cambia la condición del descuento: ahora, solo de lunes a viernes.

```java
        // Los socios pagan 1 € menos de lunes a viernes, si la entrada no es gratuita
        if (socio && precio > 0 && !finDeSemana) {
```

**Comprueba que…** con `20`, `3` y `s`, sale:

```
Edad: 20
Mayor de edad
Tarifa general: 5 €
Día (1 = lunes, 7 = domingo): 3
Día: miércoles
¿Socio? (s/n): s
Descuento de socio: 1 €
Total: 4 €
```

con `20`, `6` y `s`, sin descuento, porque es sábado:

```
Edad: 20
Mayor de edad
Tarifa general: 5 €
Día (1 = lunes, 7 = domingo): 6
Día: sábado
¿Socio? (s/n): s
Total: 5 €
```

y con `20` y `9`:

```
Edad: 20
Mayor de edad
Tarifa general: 5 €
Día (1 = lunes, 7 = domingo): 9
Día no válido.
```

y con `10`, `7` y `S` (en mayúscula):

```
Edad: 10
Menor de edad
Tarifa infantil: 3 €
Día (1 = lunes, 7 = domingo): 7
Día: domingo
¿Socio? (s/n): S
Total: 3 €
```

`S` cuenta como socio, pero es domingo: no hay descuento.

| Ejecución | Qué se comprueba |
|---|---|
| `20`, `3`, `s` | Un día laborable, con descuento |
| `20`, `6`, `s` | Un sábado: sin descuento aunque sea socio |
| `20`, `9` | Un día que no existe: el `default` |
| `10`, `7`, `S` | La `S` mayúscula del `\|\|` y un domingo |

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| `variable precio might not have been initialized` | Que el último caso de la tarifa sea un `else`, sin condición. Con `else if (edad >= 65)`, Java no sabe que siempre se cumple alguno |
| `variable nombreDia might not have been initialized` | Que el `switch` tenga `default` y que termine con `return;` |
| `bad operand types for binary operator '<='` | Un intervalo escrito como en matemáticas: `0 <= edad <= 120`. Se escribe `edad >= 0 && edad <= 120` |
| Con `s` no aplica el descuento | Que se compare con `equals("s")`, no con `== "s"` |
| `NumberFormatException: For input string: "veinte"` | El programa espera un número en cifras: `20`. Cómo evitar que se rompa se ve en el programa [03](03-excepciones-y-pruebas.md) |
| `Could not find or load main class` | Que se ejecute desde la carpeta `piscina/` y con el nombre completo: `seleccion.Piscina` |
| Las tildes o el `€` salen mal en la terminal de Windows | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin seleccion.Piscina`. En la terminal de Linux salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `piscina` pregunta la edad y la escribe (paso 1) |  |
| Con `20`, dice que es mayor de edad (paso 2) |  |
| La tarifa cambia según la edad (paso 3) |  |
| Las edades imposibles se rechazan y a quien es socio se le descuenta 1 € (paso 4) |  |
| El `switch` escribe el nombre del día y el descuento solo se aplica de lunes a viernes (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Añade una tarifa juvenil: de 18 a 25 años, la entrada cuesta 4 €. Las demás tarifas no cambian, y la general queda de 26 a 64 años.

**Pista.** Es un `else if` más en la tarifa según la edad. El orden importa: se ejecuta la primera condición que se cumple, así que la tarifa juvenil va entre la infantil y la general. Prueba los dos lados del límite: 25 y 26 años.

**Debe salir**, con `22`, `3` y `n`:

```
Edad: 22
Mayor de edad
Tarifa juvenil: 4 €
Día (1 = lunes, 7 = domingo): 3
Día: miércoles
¿Socio? (s/n): n
Total: 4 €
```

Con `25`, `3` y `s` sale `Tarifa juvenil: 4 €`, `Descuento de socio: 1 €` y `Total: 3 €`; con `26`, `3` y `n`, `Tarifa general: 5 €` y `Total: 5 €`.

<details>
<summary>Solución</summary>

La tarifa según la edad queda así:

```java
        int precio;
        if (edad < 3) {
            precio = 0;
            System.out.println("Tarifa gratuita: 0 €");
        } else if (edad < 18) {
            precio = 3;
            System.out.println("Tarifa infantil: 3 €");
        } else if (edad < 26) {
            precio = 4;
            System.out.println("Tarifa juvenil: 4 €");
        } else if (edad < 65) {
            precio = 5;
            System.out.println("Tarifa general: 5 €");
        } else {
            precio = 2;
            System.out.println("Tarifa sénior: 2 €");
        }
```

- Al llegar a `edad < 26`, ya se sabe que la edad es 18 o más, porque `edad < 18` no se ha cumplido: no hace falta escribir `edad >= 18 && edad < 26`.
- Si el nuevo `else if` fuera después de `edad < 65`, nunca se llegaría a él: con 22 años ya se cumple `edad < 65` y sale la tarifa general.
- `edad < 26` es lo mismo que `edad <= 25`, y sigue el estilo de las otras condiciones.
- El descuento de socio no cambia: también se aplica a la tarifa juvenil, porque su precio es mayor que 0.

</details>

## Más práctica

Cuatro programas para practicar `if` y `switch`. Cada uno va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/seleccion/`; se compila y se ejecuta como en el paso 1, con el nombre de su clase (`java -cp bin seleccion.Calificacion`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. La calificación con palabras

Escribe el programa **`calificacion`** (clase `Calificacion`): lee una nota de 0 a 10, que puede tener decimales, y escribe su calificación con palabras:

| Nota | Calificación |
|---|---|
| De 0 a menos de 5 | `Insuficiente` |
| De 5 a menos de 6 | `Suficiente` |
| De 6 a menos de 7 | `Bien` |
| De 7 a menos de 9 | `Notable` |
| De 9 a 10 | `Sobresaliente` |

Una nota menor que 0 o mayor que 10 da `Nota no válida`.

**Debe salir**, con `7.5`:

```
Nota (0-10): 7.5
Notable
```

Con `5` sale `Suficiente`; con `4.9`, `Insuficiente`; con `6`, `Bien`; con `10`, `Sobresaliente`, y con `11`, `Nota no válida`.

<details>
<summary>Solución</summary>

`src/seleccion/Calificacion.java`:

```java
package seleccion;

import java.util.Scanner;

// calificacion: pasa una nota de 0 a 10 a su calificación con palabras
public class Calificacion {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Nota (0-10): ");
        double nota = Double.parseDouble(teclado.nextLine());

        if (nota < 0 || nota > 10) {
            System.out.println("Nota no válida");
        } else if (nota < 5) {
            System.out.println("Insuficiente");
        } else if (nota < 6) {
            System.out.println("Suficiente");
        } else if (nota < 7) {
            System.out.println("Bien");
        } else if (nota < 9) {
            System.out.println("Notable");
        } else {
            System.out.println("Sobresaliente");
        }
    }
}
```

- Primero se descarta la nota no válida: así, en las demás condiciones ya se sabe que está entre 0 y 10.
- Cada `else if` solo mira el límite de arriba: si se llega a `nota < 6`, es porque `nota < 5` no se cumplió.
- Hay que probar los límites: `5`, `6`, `7` y `9` pasan a la calificación siguiente, y `10` es `Sobresaliente`.

</details>

### 2. El mayor de tres números

Escribe el programa **`mayor-de-tres`** (clase `MayorDeTres`): lee tres números enteros y escribe exactamente uno de estos mensajes:

- Si los tres son iguales: `Los tres números son iguales`.
- Si no: `El número mayor es X`, donde X es el mayor. Si dos números comparten el valor mayor, basta con escribir ese valor.

**Debe salir**, con `5`, `9` y `3`:

```
Primer número: 5
Segundo número: 9
Tercer número: 3
El número mayor es 9
```

| Entrada | Salida |
|---|---|
| `5`, `9`, `3` | `El número mayor es 9` |
| `7`, `4`, `7` | `El número mayor es 7` |
| `6`, `6`, `6` | `Los tres números son iguales` |
| `4`, `4`, `8` | `El número mayor es 8` |

<details>
<summary>Solución</summary>

`src/seleccion/MayorDeTres.java`:

```java
package seleccion;

import java.util.Scanner;

// mayor-de-tres: el mayor de tres números enteros, o si los tres son iguales
public class MayorDeTres {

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
            int mayor = a;
            if (b > mayor) {
                mayor = b;
            }
            if (c > mayor) {
                mayor = c;
            }
            System.out.println("El número mayor es " + mayor);
        }
    }
}
```

- Primero se descarta el caso especial, los tres iguales. Basta con `a == b && b == c`: si `a` es igual a `b` y `b` a `c`, `a` también es igual a `c`.
- Después se supone que el mayor es el primero y se compara con los otros dos: cada `if` cambia `mayor` solo si encuentra uno más grande.
- Con `7`, `4` y `7`, el segundo `if` no cambia nada (`7 > 7` es `false`), y sale `7`.

</details>

### 3. Un menú que se muestra una vez

Escribe el programa **`menu-numero`** (clase `MenuNumero`): muestra este menú, lee una opción y hace solo esa operación; después termina, sin volver a mostrar el menú.

```
MENÚ
1. Comprobar si un número es par o impar
2. Comprobar si un número es positivo, negativo o cero
3. Calcular el doble de un número
0. Salir
```

| Opción | Qué hace |
|---|---|
| 1 | Pide un número entero y escribe `El número es par` o `El número es impar` |
| 2 | Pide un número entero y escribe `El número es positivo`, `El número es negativo` o `El número es cero` |
| 3 | Pide un número entero y escribe `El doble es X`, donde X es el número por 2 |
| 0 | Escribe `Saliendo del programa` |
| Cualquier otra | Escribe `Opción no válida` |

**Debe salir**, con `2` y `-3`:

```
MENÚ
1. Comprobar si un número es par o impar
2. Comprobar si un número es positivo, negativo o cero
3. Calcular el doble de un número
0. Salir
Opción: 2
Número: -3
El número es negativo
```

Con `1` y `7` sale `El número es impar`; con `3` y `21`, `El doble es 42`, y con `5`, `Opción no válida`.

<details>
<summary>Solución</summary>

`src/seleccion/MenuNumero.java`:

```java
package seleccion;

import java.util.Scanner;

// menu-numero: un menú que se muestra una vez y hace solo la opción elegida
public class MenuNumero {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.println("MENÚ");
        System.out.println("1. Comprobar si un número es par o impar");
        System.out.println("2. Comprobar si un número es positivo, negativo o cero");
        System.out.println("3. Calcular el doble de un número");
        System.out.println("0. Salir");
        System.out.print("Opción: ");
        int opcion = Integer.parseInt(teclado.nextLine());

        switch (opcion) {
            case 1 -> {
                System.out.print("Número: ");
                int n = Integer.parseInt(teclado.nextLine());
                if (n % 2 == 0) {
                    System.out.println("El número es par");
                } else {
                    System.out.println("El número es impar");
                }
            }
            case 2 -> {
                System.out.print("Número: ");
                int n = Integer.parseInt(teclado.nextLine());
                if (n > 0) {
                    System.out.println("El número es positivo");
                } else if (n < 0) {
                    System.out.println("El número es negativo");
                } else {
                    System.out.println("El número es cero");
                }
            }
            case 3 -> {
                System.out.print("Número: ");
                int n = Integer.parseInt(teclado.nextLine());
                System.out.println("El doble es " + n * 2);
            }
            case 0 -> System.out.println("Saliendo del programa");
            default -> System.out.println("Opción no válida");
        }
    }
}
```

- El `switch` compara `opcion` con cada `case` y ejecuta solo el que coincide; `default` recoge todos los demás valores.
- Con flechas, cada `case` ejecuta solo su bloque y no sigue con el siguiente.
- Cada `case` declara su propia `n`: las llaves `{ }` hacen que cada una exista solo en su caso.
- `n % 2 == 0` dice si es par: el resto de dividir entre 2 es 0.

</details>

### 4. Los billetes para pagar una cantidad

Escribe el programa **`billetes`** (clase `Billetes`): lee una cantidad de euros, múltiplo de 5, y escribe cuántos billetes de cada tipo hacen falta para pagarla, con billetes de 500, 200, 100, 50, 20, 10 y 5 €. Tiene que ser el **mínimo** de billetes posible: 145 € son un billete de 100, dos de 20 y uno de 5, no 29 billetes de 5. Solo se escriben los tipos de billete que se usan.

Una cantidad que no es múltiplo de 5, o que no es mayor que 0, da `La cantidad tiene que ser un múltiplo de 5 mayor que 0`.

**Debe salir**, con `145`:

```
Cantidad (múltiplo de 5): 145
Billetes de 100 €: 1
Billetes de 20 €: 2
Billetes de 5 €: 1
```

Con `885` sale un billete de cada tipo, y con `142`, el mensaje de error.

<details>
<summary>Solución</summary>

`src/seleccion/Billetes.java`:

```java
package seleccion;

import java.util.Scanner;

// billetes: el menor número de billetes para pagar una cantidad múltiplo de 5
public class Billetes {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Cantidad (múltiplo de 5): ");
        int cantidad = Integer.parseInt(teclado.nextLine());

        if (cantidad <= 0 || cantidad % 5 != 0) {
            System.out.println("La cantidad tiene que ser un múltiplo de 5 mayor que 0");
        } else {
            int resto = cantidad;   // lo que queda por pagar
            int billetes;

            billetes = resto / 500;
            resto = resto % 500;
            if (billetes > 0) {
                System.out.println("Billetes de 500 €: " + billetes);
            }
            billetes = resto / 200;
            resto = resto % 200;
            if (billetes > 0) {
                System.out.println("Billetes de 200 €: " + billetes);
            }
            billetes = resto / 100;
            resto = resto % 100;
            if (billetes > 0) {
                System.out.println("Billetes de 100 €: " + billetes);
            }
            billetes = resto / 50;
            resto = resto % 50;
            if (billetes > 0) {
                System.out.println("Billetes de 50 €: " + billetes);
            }
            billetes = resto / 20;
            resto = resto % 20;
            if (billetes > 0) {
                System.out.println("Billetes de 20 €: " + billetes);
            }
            billetes = resto / 10;
            resto = resto % 10;
            if (billetes > 0) {
                System.out.println("Billetes de 10 €: " + billetes);
            }
            billetes = resto / 5;
            if (billetes > 0) {
                System.out.println("Billetes de 5 €: " + billetes);
            }
        }
    }
}
```

- Se empieza por el billete más grande. La división entera dice cuántos caben (`145 / 100` da `1`), y el resto, lo que queda por pagar (`145 % 100` da `45`).
- Con lo que queda se sigue con el billete siguiente: `45 / 50` da `0`, y ese tipo no se escribe; `45 / 20` da `2`, y quedan `5`.
- En el billete de 5 ya no hace falta el resto: como la cantidad es múltiplo de 5, siempre queda 0.
- Los siete bloques son iguales; solo cambia el valor del billete.

</details>

## Para ampliar

Un reto para practicar más.

**La hora de llegada.** Antes de la edad, pregunta la hora de llegada, de 0 a 23. La piscina abre de 10 a 20: si se llega antes de las 10 o después de las 20, sale `Piscina cerrada.` y el programa termina. Una hora que no esté entre 0 y 23 da `Hora no válida.`, y también termina.

```
Hora (0-23): 9
Piscina cerrada.
```

```
Hora (0-23): 25
Hora no válida.
```

Con una hora de apertura, como `12`, el programa sigue igual que antes, con la pregunta de la edad. Pista: son dos `if`, cada uno con una condición compuesta con `||`, y el orden importa.

**Dónde consultar.**

- **`if`, `else if` y `switch`:** los [apuntes de la UD2, apartado 1](../apuntes.md#1-decidir-if-y-switch). Allí está también la forma antigua del `switch`, `case 1:` con un `break` en cada caso, que se encuentra en código escrito antes de Java 14.
- **Condiciones compuestas y el orden de los `else if`:** [Condiciones compuestas](../apuntes.md#condiciones-compuestas), en el mismo apartado.
- **Operadores relacionales y lógicos:** [UD1, apartado 4](../../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones).
- **`return` para terminar:** [apartado 3](../apuntes.md#3-saltar-break-continue-y-return).
