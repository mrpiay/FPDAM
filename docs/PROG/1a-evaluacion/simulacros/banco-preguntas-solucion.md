# PROG · Repaso · banco de preguntas · soluciones

Las respuestas del [banco de preguntas](banco-preguntas.md), cada una con su porqué y el apartado de los apuntes donde se explica.

---

## UD1 · Fundamentos de Java

**1.** El bytecode (`.class`) depende del sistema operativo: un `.class` compilado en Linux no se ejecuta en Windows.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El bytecode no depende del sistema operativo: lo ejecuta la JVM (máquina virtual de Java), y por eso el mismo `.class` funciona en Windows, Linux y macOS. ([UD1, apartado 2](../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar))

**2.** `package dam;` tiene que ser la primera instrucción del archivo, antes de cualquier `import`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La línea `package` va la primera; desde ella, el nombre completo de la clase lleva el paquete delante: `dam.Principal`. ([UD1, apartado 1](../UD1-fundamentos-de-java/apuntes.md#1-cómo-se-organiza-un-programa-en-java))

**3.** Con `java -cp bin dam.Principal`, Java busca la clase en `bin/dam/Principal.class`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `-cp bin` dice dónde buscar las clases, y el nombre completo `dam.Principal` se convierte en la ruta `dam/Principal.class` dentro de `bin`. ([UD1, apartado 2](../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar))

**4.** Los `.java` tienen que estar obligatoriamente en el árbol del paquete (`src/dam/`): si no, `javac` no los compila.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Lo obligatorio es que los `.class` estén en el árbol del paquete. Los `.java` en el mismo árbol son una convención: `javac` compila los archivos que se le pasan estén donde estén. ([UD1, «Paquetes, carpetas y compilación»](../UD1-fundamentos-de-java/apuntes.md#paquetes-carpetas-y-compilación))

**5.** `2nota` es un identificador válido en Java.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Un identificador puede tener dígitos, pero no puede empezar por un dígito. `nota2` sí es válido. ([UD1, «Identificadores»](../UD1-fundamentos-de-java/apuntes.md#identificadores))

**6.** Entre enteros, `7 / 2` da `3` y `7 % 2` da `1`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Entre enteros, `/` es la división entera (el cociente sin decimales) y `%`, el resto. ([UD1, apartado 4](../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones))

**7.** `"Tienes " + 20 + 1` da `"Tienes 21"`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se calcula de izquierda a derecha: en cuanto hay un `String`, lo que viene después se une como texto. Da `"Tienes 201"`. ([UD1, apartado 4](../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones))

**8.** `20 + 1 + " años"` da `"21 años"`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Se calcula de izquierda a derecha: `20 + 1` son dos números y da `21`; después llega el `String`, y `21` se une como texto. ([UD1, apartado 4](../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones))

**9.** Con `int x = 4;`, después de `x *= 2 + 3;`, `x` vale `11`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Las asignaciones van las últimas: `x *= 2 + 3` es `x = x * (2 + 3)`, y `x` vale `20`. ([UD1, «Precedencia de los operadores»](../UD1-fundamentos-de-java/apuntes.md#precedencia-de-los-operadores))

**10.** `(int) 7.9` da `8`, porque el *casting* redondea.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El *casting* de `double` a `int` quita los decimales y puede perder información: `(int) 7.9` da `7`. Para redondear está `Math.round`. ([UD1, apartado 5](../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo))

**11.** `%.2f` redondea a dos decimales al escribir, pero no cambia el valor de la variable.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La precisión solo afecta a cómo se escribe el número; la variable sigue con todos sus decimales. ([UD1, «Salida con formato: anchos y alineación»](../UD1-fundamentos-de-java/apuntes.md#salida-con-formato-anchos-y-alineación))

**12.** `javac` traduce el código fuente (`.java`) a bytecode (`.class`), y `java` ejecuta ese bytecode en la JVM (máquina virtual de Java).

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `java` ejecuta los `.class`, no el código fuente: después de cambiar un `.java`, hay que volver a compilar. El JDK (*Java Development Kit*, kit de desarrollo de Java) trae el compilador y la JVM. ([UD1, apartado 2](../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar))

**13.** Una clase `Principal` está en el paquete `dam` y se compila con `javac -d bin src/dam/*.java`. Desde la carpeta del proyecto, se ejecuta con `java -cp bin Principal`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sale `ClassNotFoundException: Principal`. Con `package dam;`, a `java` se le da el nombre completo de la clase, con el paquete delante: `java -cp bin dam.Principal`. Tampoco valen una ruta (`java bin/dam/Principal`) ni la extensión (`dam.Principal.class`): `java` recibe nombres de clase, y `javac`, rutas de archivo. ([UD1, apartado 2](../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar))

**14.** La clase `Auxiliar`, del paquete `dam`, tiene los métodos `public static` `print` y `getInt`. Con `import static dam.Auxiliar.*;`, otra clase los llama sin escribir `Auxiliar.` delante.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `import static paquete.Clase.*;` importa los miembros estáticos de esa clase, y `.*` quiere decir todos: después se escribe `print("Hola")` en lugar de `Auxiliar.print("Hola")`. Un `import` siempre necesita la forma `paquete.Clase`: desde una clase que no está en ningún paquete no se puede importar. ([UD1, apartado 1](../UD1-fundamentos-de-java/apuntes.md#1-cómo-se-organiza-un-programa-en-java))

**15.** `String` es un tipo primitivo, como `int`, `double`, `char` y `boolean`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `String` es una **clase**: un texto entre comillas dobles (`"Ana"`), con sus métodos, como `length()`. Los tipos primitivos son los enteros (`byte`, `short`, `int`, `long`), los decimales (`float`, `double`), `char` y `boolean`. Por ser una clase, un `String` se compara con `equals` y no con `==`. ([UD1, apartado 3](../UD1-fundamentos-de-java/apuntes.md#3-tipos-variables-y-constantes))

**16.** Después de `final int MAXIMO = 100;`, la línea `MAXIMO = 200;` no compila.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `final` convierte la variable en **constante**: después de darle valor, no se puede cambiar, y `javac` da un error de compilación. Por convenio, las constantes se escriben en mayúsculas. ([UD1, apartado 3](../UD1-fundamentos-de-java/apuntes.md#3-tipos-variables-y-constantes))

**17.** Las dos últimas líneas de este fragmento imprimen `57.333333333333336`.

```java
int suma = 42 + 97 + 33;
System.out.println(suma / 3);
System.out.println((double) suma / 3);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La primera imprime `57`: 172 / 3 entre dos `int` es una división entera. Solo la segunda imprime `57.333333333333336`, porque `(double)` convierte la suma en decimal **antes** de dividir. `(double) (suma / 3)` convertiría después de la división entera y daría `57.0`. ([UD1, apartado 5](../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo))

**18.** Este fragmento imprime `136`.

```java
String nombre = "Ana García";
System.out.println("" + nombre.charAt(0) + nombre.charAt(4));
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Imprime `AG`. `charAt` da el carácter de una posición, contando desde 0: la `A` está en la 0 y la `G`, en la 4 (el espacio también cuenta). Como `""` va primero, lo que viene detrás se une como texto. Saldría `136` con `"" + (nombre.charAt(0) + nombre.charAt(4))`: los paréntesis hacen que primero se sumen los códigos de los dos `char`, 65 + 71. ([UD1, apartado 7](../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string))

**19.** `System.out.print("Hola")` escribe `Hola` y salta de línea.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `print` escribe sin saltar de línea: lo siguiente sale a continuación, en la misma línea. El que escribe y salta es `println`. ([UD1, apartado 6](../UD1-fundamentos-de-java/apuntes.md#6-entrada-y-salida-por-consola))

**20.** Si un método `print` recibe un `String`, la llamada `print(5);` no compila, y se arregla con `print("" + 5);`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `5` es un `int`, y el método espera un `String`: `javac` da `incompatible types`. Unido a un texto vacío, `"" + 5` es el texto `"5"`. También vale `String.valueOf(5)`. ([UD1, apartado 7](../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string))

**21.** Une cada forma de leer o convertir con lo que hace.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `teclado.nextLine()` | a | Devuelve solo el siguiente *token*, hasta el primer espacio, tabulador o Intro |
| 2 | `teclado.next()` | b | Convierte un `String` en `int`; si no es un número, lanza `NumberFormatException` |
| 3 | `teclado.nextInt()` | c | Devuelve la línea entera como `String`, con sus espacios |
| 4 | `Integer.parseInt(texto)` | d | Escribe el texto y salta de línea |
|  |  | e | Lee el siguiente *token* como `int`; si no es un entero, lanza `InputMismatchException` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `nextLine` lee hasta Intro y `next`, hasta un espacio; `nextInt` lee un número y `Integer.parseInt` convierte un texto ya leído. La d es `System.out.println`, que escribe, no lee. ([UD1, «Leer números con `Scanner`»](../UD1-fundamentos-de-java/apuntes.md#leer-números-con-scanner))

**22.** Une cada especificador de `printf` con lo que escribe.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `%d` | a | Un decimal con dos cifras, en 8 caracteres, pegado a la derecha |
| 2 | `%-12s` | b | Un salto de línea |
| 3 | `%8.2f` | c | Un entero |
| 4 | `%%` | d | El signo `%` |
|  |  | e | Un texto en 12 caracteres, pegado a la izquierda |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* El número entre `%` y la letra es el ancho; con el *flag* `-`, el dato queda pegado a la izquierda; `.2` es la precisión. La b es `%n`. ([UD1, «Salida con formato: anchos y alineación»](../UD1-fundamentos-de-java/apuntes.md#salida-con-formato-anchos-y-alineación))

**23.** Une cada expresión con su valor.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `Math.sqrt(16)` | a | `12` |
| 2 | `Math.max(7, 12)` | b | `4` |
| 3 | `Math.pow(2, 10)` | c | `4.0` |
| 4 | `"Ana García".indexOf("G")` | d | `1024` |
|  |  | e | `1024.0` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `Math.sqrt` (raíz cuadrada) y `Math.pow` (potencia) devuelven siempre un `double`, aunque el resultado sea exacto. `Math.max` con dos `int` devuelve un `int`. `indexOf` da la posición donde empieza un texto, contando desde 0. La d es el valor de `Math.pow(2, 10)` sin el decimal que lleva un `double`. ([UD1, apartado 7](../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string))

**24.** En un proyecto con las clases `Principal` y `Auxiliar` en `src/dam/`, las dos del paquete `dam`, une cada orden, escrita desde la carpeta del proyecto, con lo que hace.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `javac -d bin src/dam/*.java` | a | Lista lo que contiene el zip, sin extraer nada |
| 2 | `java -cp bin dam.Principal` | b | Compila las dos clases y deja los `.class` en `bin/dam/` |
| 3 | `zip -r $USER-proyecto.zip src/ bin/` | c | Ejecuta el programa: busca `dam.Principal` en `bin/dam/Principal.class` |
| 4 | `unzip -l $USER-proyecto.zip` | d | Crea un zip con `src` y `bin` y todo lo que contienen |
|  |  | e | Compila solo `Principal` y busca `Auxiliar` en `src/dam/` |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `-d bin` es la carpeta de destino de los `.class`, con una carpeta por paquete, y `-cp bin`, dónde buscarlos al ejecutar. En `zip`, `-r` incluye las subcarpetas y todo lo que tienen dentro, y `$USER` es el nombre de usuario de Linux. `unzip -l` lista sin extraer. La e es `javac -d bin -sourcepath src src/dam/Principal.java`. ([UD1, «Comprimir un proyecto: `zip` y `unzip`»](../UD1-fundamentos-de-java/apuntes.md#comprimir-un-proyecto-zip-y-unzip))

## UD2 · Control de flujo y excepciones

**25.** En un `switch` con flechas, si el valor no coincide con ningún `case`, se ejecuta el `default`: si los casos van de `case 1 ->` a `case 7 ->`, uno por día de la semana, y el `default` es `default -> System.out.println("Día no válido.");`, con el día `9` sale `Día no válido.`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `default` recoge cualquier valor que no tenga su `case`; en `piscina`, avisa y termina con `return;`. ([UD2, apartado 1](../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch))

**26.** Un `switch` con flechas (`case 1 ->`) necesita un `break` en cada caso.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con flechas, cada caso ejecuta solo lo suyo y nunca sigue con el siguiente: no hace falta `break`. ([UD2, apartado 1](../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch))

**27.** `0 <= edad <= 120` compila y comprueba que la edad está entre 0 y 120.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Escrito como en matemáticas no compila. El intervalo se escribe con `&&` y repitiendo la variable: `edad >= 0 && edad <= 120`. ([UD2, «Condiciones compuestas»](../UD2-control-de-flujo-y-excepciones/apuntes.md#condiciones-compuestas))

**28.** En un `if-else if` encadenado se ejecutan los bloques de todas las condiciones que se cumplen.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se ejecuta solo el bloque de la primera condición que se cumple, y las demás ya no se miran. Por eso el orden importa. ([UD2, «Condiciones compuestas»](../UD2-control-de-flujo-y-excepciones/apuntes.md#condiciones-compuestas))

**29.** Un `do-while` se ejecuta al menos una vez.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Comprueba la condición después de cada vuelta: la primera se hace siempre. Por eso un menú suele ser un `do-while`. ([UD2, apartado 2](../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for))

**30.** Un acumulador que multiplica, como en un factorial, empieza en 0.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Empieza en 1: empezando en 0, el producto sería siempre 0. ([UD2, «Contadores, acumuladores y centinela»](../UD2-control-de-flujo-y-excepciones/apuntes.md#contadores-acumuladores-y-centinela))

**31.** `continue` termina el bucle en ese momento.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `continue` salta a la siguiente vuelta sin ejecutar lo que queda de la actual; el que termina el bucle es `break`. ([UD2, apartado 3](../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return))

**32.** `Double.parseDouble("7,5")` lanza `NumberFormatException`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `Double.parseDouble` solo admite el punto decimal: `"7.5"`. Con coma, el texto no es un número para Java. ([UD2, «Leer un número hasta que sea válido»](../UD2-control-de-flujo-y-excepciones/apuntes.md#leer-un-número-hasta-que-sea-válido))

**33.** `IOException` es una excepción comprobada: si no se trata, el programa no compila.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Java obliga a tratar las excepciones comprobadas, como `IOException`; sin `try-catch`, no compila. ([UD2, apartado 4](../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch))

**34.** Después de corregir un *bug*, basta con repetir el caso de prueba que fallaba.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Cada corrección cambia el código y puede traer errores nuevos: se repiten todos los casos, no solo el que fallaba. ([UD2, apartado 5](../UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa))

**35.** Este fragmento imprime solo `Uno`.

```java
int opcion = 1;
switch (opcion) {
    case 1:
        System.out.println("Uno");
    case 2:
        System.out.println("Dos");
        break;
    default:
        System.out.println("Otra");
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Imprime `Uno` y `Dos`. En la forma antigua del `switch` (`case 1:`), cada caso termina con `break`; si falta, sigue con el caso siguiente hasta llegar a un `break`. Con `opcion = 2` saldría solo `Dos`. ([UD2, apartado 1](../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch))

**36.** Un `switch` sirve para comprobar un rango, como `edad < 18 || edad > 65`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Los rangos y las condiciones con varias variables se comprueban con `if`. El `switch` compara el valor de una variable con una lista de valores concretos, y por eso es lo típico para un menú de opciones. ([UD2, apartado 1](../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch))

**37.** Este fragmento imprime `10`.

```java
int suma = 0;
for (int i = 1; i <= 4; i++) {
    suma += i;
}
System.out.println(suma);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `suma` es un **acumulador**: en cada vuelta se le suma `i`, que vale 1, 2, 3 y 4, y 1 + 2 + 3 + 4 = 10. Con `i < 4` saldría 6: hay que fijarse en si el límite está incluido. ([UD2, «Contadores, acumuladores y centinela»](../UD2-control-de-flujo-y-excepciones/apuntes.md#contadores-acumuladores-y-centinela))

**38.** Este fragmento imprime `4`.

```java
int n = 10;
int vueltas = 0;
while (n > 1) {
    n = n / 2;
    vueltas++;
}
System.out.println(vueltas);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Imprime `3`. `n / 2` es una división entera: 10 → 5 → 2 → 1, una vuelta por cada flecha. Con `n = 1`, `1 > 1` es falso y el bucle termina. `vueltas` es un **contador**. ([UD2, «Contadores, acumuladores y centinela»](../UD2-control-de-flujo-y-excepciones/apuntes.md#contadores-acumuladores-y-centinela))

**39.** Este fragmento imprime `No es un número` y después `Fin`.

```java
try {
    int n = Integer.parseInt("8a");
    System.out.println("Número: " + n);
} catch (NumberFormatException e) {
    System.out.println("No es un número");
}
System.out.println("Fin");
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `parseInt("8a")` lanza la excepción: el resto del `try` no se ejecuta, tampoco el `println` de `Número`. Salta al `catch`, y después el programa sigue con lo que va detrás. Con `"8"` saldrían `Número: 8` y `Fin`. ([UD2, apartado 4](../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch))

**40.** En este método (`print` escribe un texto y `teclado` es un `Scanner`), si se escribe `hola`, se ejecuta el `break` y después el `catch`.

```java
public static int getInt() {
    int numero;
    while (true) {
        try {
            numero = Integer.parseInt(teclado.nextLine().trim());
            break;
        } catch (NumberFormatException e) {
            print("Eso no es un número. Prueba otra vez:");
        }
    }
    return numero;
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Si `parseInt` falla, el resto del `try` no se ejecuta, tampoco el `break`: salta al `catch`, que avisa, y el `while (true)` vuelve a preguntar. Solo con un número se llega al `break`, que sale del bucle. ([UD2, «Leer un número hasta que sea válido»](../UD2-control-de-flujo-y-excepciones/apuntes.md#leer-un-número-hasta-que-sea-válido))

**41.** Este fragmento lanza una `NullPointerException`.

```java
String[] nombres = new String[3];
System.out.println(nombres[0].length());
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un array de `String` creado con su tamaño tiene `null` en cada posición, y `nombres[0].length()` usa algo que vale `null`. Con `nombres[0] = "Ana";` antes, imprimiría `3`. ([UD2, apartado 4](../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch))

**42.** Este fragmento compila, pero al ejecutarse lanza una `ArrayIndexOutOfBoundsException`.

```java
int[] a = {1, 2, 3};
System.out.println(a[3]);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Las posiciones van de 0 a `length - 1`, de 0 a 2: la 3 no existe. `javac` no lo detecta; sale al ejecutar, así que es un error de ejecución y no de compilación. ([UD1, apartado 2](../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar))

**43.** Un caso de prueba es una entrada y la salida que se espera: para un método que suma dos números, «2 y 3» → «5».

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Se prepara antes de probar, y después se compara lo que sale con lo que debería salir. Si coinciden, ese caso pasa; si no, hay un fallo que buscar. ([UD2, apartado 5](../UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa))

**44.** Une cada bucle o elemento con su descripción.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `while` | a | Recorrer un número conocido de veces |
| 2 | `do-while` | b | Comprueba la condición antes y puede no ejecutarse nunca |
| 3 | `for` | c | Un valor que no puede ser un dato, avisa del final y no se cuenta |
| 4 | Centinela | d | Pasa a la siguiente vuelta sin terminar la actual |
|  |  | e | Comprueba la condición después: lo típico para un menú |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* `while` y `for` comprueban antes (mínimo 0 vueltas) y `do-while`, después (mínimo 1). La d es `continue`, que es un salto, no un bucle. ([UD2, apartado 2](../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for))

**45.** Une cada excepción con cuándo aparece.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `NumberFormatException` | a | Se lee con `nextInt()` algo que no es un entero |
| 2 | `ArrayIndexOutOfBoundsException` | b | Se divide entre 0 con enteros |
| 3 | `InputMismatchException` | c | Se convierte con `parseInt` un texto que no es un número |
| 4 | `ArithmeticException` | d | Falla la lectura de un archivo |
|  |  | e | Se usa una posición fuera del array |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `parseInt` lanza `NumberFormatException` y `nextInt`, `InputMismatchException`. Dividir entre 0 con enteros lanza `ArithmeticException`. La d es `IOException`. ([UD2, apartado 4](../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch))

**46.** Une cada instrucción con lo que hace.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `break` | a | Sale del método; si devuelve algo, con su valor |
| 2 | `continue` | b | Repite siempre: solo se sale con `break` o `return` |
| 3 | `return` | c | Termina el bucle (o el `switch`) en ese momento |
| 4 | `while (true)` | d | Pasa a la siguiente vuelta del bucle, sin hacer lo que queda de la actual |
|  |  | e | Vuelve a empezar el bucle desde la primera vuelta |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `break` no ejecuta ni lo que queda de esta vuelta ni las demás; `continue`, lo que queda de esta, y las demás sí. `return` sale del método entero, aunque esté dentro de un bucle. `while (true)` es un bucle sin fin, útil para repetir una pregunta hasta que el dato sea válido. Ninguna instrucción vuelve a empezar el bucle desde la primera vuelta. ([UD2, apartado 3](../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return))

**47.** Al probar un método que dice quién tiene la mejor nota de un trimestre, que va del 1 al 3, une cada término con su ejemplo.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | Caso normal | a | `print("col = " + col);`, para ver cuánto vale una variable |
| 2 | Caso límite | b | El trimestre `5`, que no existe |
| 3 | Caso erróneo | c | El trimestre `2` |
| 4 | Mensaje de control | d | El trimestre `3`, el último |
|  |  | e | `javac -d bin src/dam/*.java` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Los límites son el primero y el último (el 1 y el 3); los erróneos, lo que no debería aceptarse. Si sale algo distinto de lo esperado, un **mensaje de control** muestra cuánto vale una variable y ayuda a ver dónde cambia. La e compila, pero no prueba nada. ([UD2, apartado 5](../UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa))

## UD3 · Funciones

**48.** Un método `void` no puede usar `return`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En un método `void`, `return;` (sin valor) lo termina en ese momento. ([UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método))

**49.** Sin `public`, un método solo se puede usar desde las clases de su mismo paquete.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con `public`, desde cualquier clase; sin `public`, solo desde las de su paquete. ([UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método))

**50.** En `aCelsius(aFahrenheit(20))`, primero se ejecuta `aFahrenheit(20)`, y lo que devuelve es el argumento de `aCelsius`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El valor de retorno se puede guardar, usar en una expresión o pasar a otro método: aquí, `68.0` pasa a `aCelsius`, que devuelve `20.0`. ([UD3, apartado 2](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno))

**51.** Un método puede devolver un valor especial, como `-1`, para decir que lo que se busca no está.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es la forma de avisar de que algo no ha ido bien: por ejemplo, **`-1`** cuando lo que se busca no está. ([UD3, apartado 2](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno))

**52.** Si un método recibe un `int` y le suma 1, la variable del que llama también cambia.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El método recibe una copia del valor y solo cambia su copia. Para quedarse con el cambio, el método lo devuelve y el que llama lo guarda. ([UD3, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito))

**53.** Si un método recibe un `String` y le da otro texto a su parámetro (`s = s + "!";`), la variable del que llama cambia.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Pasa lo mismo que con un `int`: el parámetro tiene un texto nuevo, pero la variable del que llama sigue con el suyo. Un `String` no se modifica: cada cambio crea un texto nuevo. ([UD3, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito))

**54.** Dos métodos distintos pueden tener una variable con el mismo nombre sin que choquen.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una variable declarada dentro de un método solo existe en ese método: es su ámbito. ([UD3, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito))

**55.** Dos métodos con el mismo nombre y los mismos parámetros, que solo se diferencian en el tipo que devuelven, son una sobrecarga válida.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La sobrecarga necesita parámetros distintos. Cambiar solo el tipo de retorno no vale. ([UD3, apartado 4](../UD3-funciones/apuntes.md#4-sobrecarga-y-recursividad))

**56.** Si solo existe `media(double a, double b)`, la llamada `media(7, 8.5)` no compila, porque `7` es un `int`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Si no hay un método exacto, Java prueba a convertir los argumentos a un tipo más grande: el `7` pasa a `7.0`. ([UD3, apartado 4](../UD3-funciones/apuntes.md#4-sobrecarga-y-recursividad))

**57.** Un método recursivo que nunca llega a su caso base termina con `StackOverflowError`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Las llamadas pendientes se acumulan en la pila de llamadas hasta llenarla. ([UD3, apartado 5](../UD3-funciones/apuntes.md#5-cómo-se-ejecuta-una-función-recursiva))

**58.** Con este método, en la traza de `sumaCifras(472)`, la primera llamada que termina y devuelve su resultado es `sumaCifras(4)`, el caso base.

```java
static int sumaCifras(int n) {
    if (n < 10) {
        return n;
    }
    return n % 10 + sumaCifras(n / 10);
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* A la ida, cada llamada se queda esperando a la siguiente; la vuelta empieza por el caso base, que devuelve `4` sin llamar a nadie, y sigue con `sumaCifras(47)` y `sumaCifras(472)`. ([UD3, apartado 5](../UD3-funciones/apuntes.md#5-cómo-se-ejecuta-una-función-recursiva))

**59.** En `public static double media(int[] notas)`, `double` es lo que devuelve el método, e `int[] notas`, su parámetro.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un método se declara con lo que devuelve, su nombre y sus parámetros, cada uno con su tipo y su nombre. Este recibe un array de enteros y devuelve un decimal. ([UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método))

**60.** Este fragmento no compila.

```java
for (int i = 0; i < 3; i++) {
    int doble = i * 2;
}
System.out.println(doble);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `doble` se declara dentro de las llaves del `for`, y solo existe ahí: es su **ámbito**. Fuera del bucle, `javac` no la encuentra (`cannot find symbol`). Para usarla después, se declara antes del bucle. ([UD3, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito))

**61.** Este fragmento imprime `6.0`.

```java
static double media(double a, double b) {
    return (a + b) / 2;
}

static double media(double a, double b, double c) {
    return (a + b + c) / 3;
}

// en el main:
System.out.println(media(4, 8, 9));
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Imprime `7.0`. Con tres argumentos, Java elige la versión de tres parámetros: (4 + 8 + 9) / 3. `6.0` es lo que daría `media(4, 8)`, con la de dos. ([UD3, apartado 4](../UD3-funciones/apuntes.md#4-sobrecarga-y-recursividad))

**62.** Si en una clase solo está `static double media(double a, double b, double c)`, la llamada `media(4, 8)` no compila.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Al llamar a un método se pasan tantos argumentos como parámetros tiene, en el mismo orden y del mismo tipo. Para que `media(4, 8)` funcione, tiene que haber también una versión de dos parámetros: una sobrecarga. ([UD3, apartado 4](../UD3-funciones/apuntes.md#4-sobrecarga-y-recursividad))

**63.** Une cada término con lo que es.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | Parámetro | a | La condición que da un resultado tan sencillo que no hace falta volver a llamar |
| 2 | Argumento | b | La parte del código donde existe una variable |
| 3 | Caso base | c | El valor concreto que se pasa al llamar al método |
| 4 | Ámbito | d | Lo que se declara entre los paréntesis del método, con tipo y nombre |
|  |  | e | Varios métodos con el mismo nombre y distintos parámetros |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* El parámetro se declara (`double celsius`) y el argumento se pasa al llamar (`25`). La e es la sobrecarga. ([UD3, apartados 2 a 4](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno))

**64.** Con `suma(n)`, que devuelve `n + suma(n - 1)` y tiene el caso base `n == 0`, une cada llamada de la traza de `suma(3)` con lo que devuelve.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `suma(3)` | a | `0` |
| 2 | `suma(2)` | b | `1` |
| 3 | `suma(1)` | c | `2` |
| 4 | `suma(0)` | d | `3` |
|  |  | e | `6` |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* A la ida, cada llamada espera a la siguiente; a la vuelta, de la última a la primera: `suma(0)` devuelve `0`, `suma(1)` `1 + 0`, `suma(2)` `2 + 1` y `suma(3)` `3 + 3`. ([UD3, apartado 5](../UD3-funciones/apuntes.md#5-cómo-se-ejecuta-una-función-recursiva))

## UD4 · Arrays, cadenas y expresiones regulares

**65.** Un array creado con `new int[3]` empieza como `{0, 0, 0}`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Creado con su tamaño, un array de números empieza lleno de ceros; uno de `String`, con `null` en cada posición. ([UD4, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays))

**66.** `" 15001 ".matches("\\d{5}")` da `true`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `matches` comprueba el texto entero, y los dos espacios sobran. Primero se limpia con `replaceAll("\\s+", "")` y después se comprueba lo que queda. ([UD4, «Expresiones regulares», apartado 1](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular))

**67.** Con `int[][] notas = new int[25][3];`, `notas.length` vale `3`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `notas.length` es el número de filas, `25`; el de columnas es `notas[0].length`, `3`. ([UD4, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones))

**68.** Con dos arrays, `a == b` compara su contenido.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `a == b` compara si son el mismo array. El contenido se compara con `Arrays.equals(a, b)`. ([UD4, apartado 3](../UD4-arrays-cadenas-y-regex/apuntes.md#3-la-clase-arrays))

**69.** La búsqueda binaria encuentra siempre el valor, aunque el array esté desordenado.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La binaria exige el array ordenado: al descartar una mitad, supone que todo lo que hay a un lado es mayor o menor. Con el array desordenado puede no encontrar un valor que sí está. ([UD4, «Buscar: secuencial y binaria»](../UD4-arrays-cadenas-y-regex/apuntes.md#buscar-secuencial-y-binaria))

**70.** En `{2, 4, 5, 6, 9}`, `Arrays.binarySearch` buscando `3` devuelve `-2`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Si no lo encuentra devuelve un negativo: `-pos - 1` es donde iría el valor. `-(-2) - 1` es `1`, y el `3` iría en la posición 1. ([UD4, «Buscar: secuencial y binaria»](../UD4-arrays-cadenas-y-regex/apuntes.md#buscar-secuencial-y-binaria))

**71.** La línea `nombre.trim();`, sola, quita los espacios de `nombre`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Los `String` no cambian: `trim()` devuelve un texto nuevo y hay que guardarlo, `nombre = nombre.trim();`. ([UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string))

**72.** `"Ana".compareTo("Brais")` da un número negativo.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `compareTo` da un negativo si el texto va antes en orden alfabético, `0` si son iguales y un positivo si va después. ([UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string))

**73.** `'H' + 'o'` da el texto `"Ho"`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `char + char` suma sus códigos: `72 + 111`, `183`. Para unir, hace falta un `String`: `"" + 'H' + 'o'`. ([UD4, «La clase `Character`»](../UD4-arrays-cadenas-y-regex/apuntes.md#la-clase-character))

**74.** `"Nombre07x".matches("Nombre\\d{2}")` da `true`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `matches` compara el texto entero, y sobra la `x`. ([UD4, «Expresiones regulares», apartado 1](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular))

**75.** Las posiciones de un array de 5 elementos van de la 1 a la 5.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Van de 0 a `length - 1`: de la 0 a la 4. Salir de ahí da `ArrayIndexOutOfBoundsException`. Por eso los bucles que recorren un array usan `i < a.length`, y no `i <= a.length`. ([UD4, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays))

**76.** El tamaño de un array `notas` es `notas.length()`, con paréntesis.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En un array es `notas.length`, sin paréntesis. `length()`, con paréntesis, es el método de `String` que da el número de caracteres: `"Ana".length()` es 3. ([UD4, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays))

**77.** Este fragmento imprime `6`, porque las notas son enteras.

```java
int[] notas = {7, 4, 9};
int suma = 0;
for (int nota : notas) {
    suma += nota;
}
System.out.println((double) suma / notas.length);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Imprime `6.666666666666667`: 20 / 3, y `(double)` convierte la suma en decimal antes de dividir. Sin `(double)` saldría `6`. El for-each (`for (int nota : notas)`) da cada valor en `nota`, sin usar posiciones. ([UD4, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays))

**78.** Este fragmento imprime `10`.

```java
static void doblarPrimero(int[] a) {
    a[0] = a[0] * 2;
}

// en el main:
int[] v = {5, 6};
doblarPrimero(v);
System.out.println(v[0]);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con un array, el método recibe una copia de la **referencia**, que apunta al mismo array: si cambia su contenido, el original cambia. Con un `int`, la copia es del valor y el original no cambia. ([UD4, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays))

**79.** Este fragmento imprime `[4, 5]`.

```java
int[][] tabla = new int[3][2];
for (int fila = 0; fila < tabla.length; fila++) {
    for (int col = 0; col < tabla[0].length; col++) {
        tabla[fila][col] = col + 2 * fila;
    }
}
System.out.println(Arrays.toString(tabla[2]));
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `new int[3][2]` crea 3 filas y 2 columnas. El `for` de fuera recorre las filas, y el de dentro, sus columnas. La tabla queda `[0, 1]`, `[2, 3]`, `[4, 5]`, y `tabla[2]` es la última fila. ([UD4, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones))

**80.** Este fragmento imprime `9`.

```java
int[][] tabla = {{0, 1}, {2, 3}, {4, 5}};
int total = 0;
for (int fila = 0; fila < tabla.length; fila++) {
    total += tabla[fila][1];
}
System.out.println(total);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Suma la columna de índice 1: 1 + 3 + 5 = 9. Para recorrer una columna se fija la columna y se mueve la fila, hasta `tabla.length`. Con `tabla[fila][0]` sumaría la primera columna, 6. ([UD4, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones))

**81.** Este fragmento imprime `[28, 42, 51, 57, 82]`.

```java
int[] t = {42, 57, 82, 51, 28};
int[] copia = Arrays.copyOf(t, t.length);
Arrays.sort(copia);
System.out.println(Arrays.toString(t));
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Imprime `[42, 57, 82, 51, 28]`. `Arrays.copyOf` crea un array nuevo, y se ordena la copia; el que se imprime es el original, que no cambia. `Arrays.toString(copia)` daría `[28, 42, 51, 57, 82]`. ([UD4, apartado 3](../UD4-arrays-cadenas-y-regex/apuntes.md#3-la-clase-arrays))

**82.** Este fragmento imprime `[50, 50, 50]`.

```java
int[] a = new int[3];
Arrays.fill(a, 50);
System.out.println(Arrays.toString(a));
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `new int[3]` empieza a `[0, 0, 0]`, y `Arrays.fill` pone el mismo valor en todas las posiciones. ([UD4, apartado 3](../UD4-arrays-cadenas-y-regex/apuntes.md#3-la-clase-arrays))

**83.** `"  nombre07 ".trim().equalsIgnoreCase("Nombre07")` da `false`, porque cambian las mayúsculas.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Da `true`: `trim()` quita los espacios del principio y del final, y `equalsIgnoreCase` no distingue mayúsculas. Con `equals` daría `false`, por la `n` minúscula. ([UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string))

**84.** `String.format("Nombre%02d", 7)` da `"Nombre07"`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `%02d` escribe el entero con dos cifras, con un 0 delante si hace falta. Con `%d` saldría `Nombre7`. ([UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string))

**85.** Para cargar un CSV (*Comma-Separated Values*, valores separados por comas) en arrays, se salta la cabecera, se parte cada línea con `split`, se limpia con `trim` y se convierten los números con `parseInt`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un CSV tiene una línea de cabecera y una línea por registro, con los campos separados por `;` o `,`. La cabecera se salta porque no son datos: convertirla con `Integer.parseInt` lanzaría `NumberFormatException`. ([UD4, apartado 5](../UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv))

**86.** Con `new Random(42)`, `nextInt(101)` da un entero de 0 a 100, y con la misma semilla salen siempre los mismos números, en cualquier ordenador.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La **semilla** decide qué números da `Random`: con la misma, salen siempre los mismos y en el mismo orden. `nextInt(101)` da de 0 a 100, porque el 101 no está incluido. ([UD4, apartado 5](../UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv))

**87.** En Java, el patrón `\d` se escribe `"\\d"`; con una sola barra, `"\d"`, el programa no compila.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Dentro de las comillas de un `String`, `\` sirve para escribir caracteres especiales, como `\n` o `\t`. Para que la expresión regular reciba `\d`, se escribe `"\\d"`. ([UD4, «Expresiones regulares», apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica))

**88.** `"12A".matches("\\d{2,3}[a-z]+")` da `true`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `\d{2,3}` son de 2 a 3 dígitos, y `[a-z]+`, una o más minúsculas. La `A` es mayúscula. Sí encajan `"12a"` y `"123abc"`. ([UD4, «Expresiones regulares», apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica))

**89.** Este fragmento imprime `3` y después `12`, cada uno en una línea.

```java
Pattern patron = Pattern.compile("\\d+");
Matcher m = patron.matcher("Tengo 3 gatos y 12 peces");
while (m.find()) {
    System.out.println(m.group());
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `find()` busca la siguiente coincidencia **dentro** del texto y devuelve `true` mientras encuentre alguna; por eso va en un `while`. `group()` da el trozo encontrado. `\d+` es uno o más dígitos, así que `12` sale entero. ([UD4, «Expresiones regulares», apartado 3](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#3-buscar-dentro-de-un-texto-pattern-y-matcher))

**90.** Este fragmento imprime solo `15001`.

```java
String texto = "DNI 12345678Z, vive en el 15001";
Matcher m = Pattern.compile("\\d{5}").matcher(texto);
while (m.find()) {
    System.out.println(m.group());
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Imprime `12345` y `15001`: `find()` busca trozos, y encuentra también las cinco primeras cifras del DNI (documento nacional de identidad). Con el límite de palabra, `"\\b\\d{5}\\b"`, solo saldría `15001`. ([UD4, «Expresiones regulares», apartados 2 y 3](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#3-buscar-dentro-de-un-texto-pattern-y-matcher))

**91.** Con este método, `normalizar("nombre 7")` devuelve `"Nombre07"`.

```java
public static String normalizar(String texto) {
    String limpio = texto.replaceAll("\\s+", "").toLowerCase();
    if (!limpio.matches("nombre\\d{1,2}")) {
        return "";
    }
    int numero = Integer.parseInt(limpio.substring(6));
    return String.format("Nombre%02d", numero);
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `replaceAll("\\s+", "")` quita **todos** los espacios, también los de en medio, y `toLowerCase()` pasa a minúsculas: queda `nombre7`, que encaja con el patrón. `substring(6)` es `"7"`, y `%02d` lo escribe con dos cifras. Con `"nombre 123"` devolvería `""`. ([UD4, «Expresiones regulares», apartado 4](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe))

**92.** Une cada expresión con lo que devuelve.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `"Nombre07".substring(6)` | a | `"7.5"` |
| 2 | `"Nombre07".indexOf("07")` | b | `6` |
| 3 | `"Ana;7;8".split(";")` | c | `"Nombre"` |
| 4 | `"7,5".replace(",", ".")` | d | `"07"` |
|  |  | e | `{"Ana", "7", "8"}` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `substring(6)` va desde la posición 6 hasta el final; `indexOf` da dónde empieza el texto; `split` parte por el separador y `replace` cambia cada coma por un punto. La c sería `substring(0, 6)`. ([UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string))

**93.** Une cada patrón, como se escribe en Java, con un texto que encaja con él usando `matches`.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `"\\d{5}"` | a | `12345678Z` |
| 2 | `"\\d{8}[A-Z]"` | b | `abab` |
| 3 | `"-?\\d+"` | c | `28013` |
| 4 | `"si\|no"` | d | `no` |
|  |  | e | `-7` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `\d{5}` son cinco dígitos (un código postal); `\d{8}[A-Z]`, ocho dígitos y una mayúscula (un DNI, el documento nacional de identidad); `-?` hace el signo opcional; `|` es una opción u otra. La b encaja con `(ab)+`. ([UD4, «Expresiones regulares», apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica))

**94.** Con esta matriz, une cada expresión con su valor.

```java
int[][] notas = {{42, 97, 33}, {57, 40, 88}};
```

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `notas.length` | a | `88` |
| 2 | `notas[0].length` | b | `[57, 40, 88]` |
| 3 | `notas[1][2]` | c | `2` |
| 4 | `Arrays.toString(notas[1])` | d | `3` |
|  |  | e | `[[42, 97, 33], [57, 40, 88]]` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `notas.length` es el número de filas, y `notas[0].length`, el de columnas. `notas[1]` es la segunda fila entera, y `notas[1][2]`, su tercer valor. La e es `Arrays.deepToString(notas)`, que muestra la matriz entera. ([UD4, apartados 2 y 3](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones))

**95.** Con esta línea de un CSV, une cada expresión con su valor.

```java
String linea = "Nombre05; 28 ;74;80";
String[] campos = linea.split(";");
```

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `campos.length` | a | `7480` |
| 2 | `"[" + campos[1] + "]"` | b | `102` |
| 3 | `Integer.parseInt(campos[1].trim()) + Integer.parseInt(campos[2])` | c | `4` |
| 4 | `campos[2] + campos[3]` | d | `[ 28 ]` |
|  |  | e | `[28]` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `split(";")` parte la línea por cada `;`: cuatro campos. El segundo conserva los espacios de alrededor, `" 28 "`; la e sería `"[" + campos[1].trim() + "]"`. `Integer.parseInt` convierte el texto en número: 28 + 74 = 102. Sin convertir, `+` une textos: `"7480"`. ([UD4, apartados 4 y 5](../UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv))
