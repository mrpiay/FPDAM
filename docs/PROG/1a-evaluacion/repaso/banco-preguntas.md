# PROG · Repaso · banco de preguntas

Preguntas del mismo tipo que las de los exámenes P1, P2 y F, sobre los apuntes de la UD1 a la UD4. Las respuestas, con su porqué y el apartado de los apuntes donde está cada cosa, están en las [soluciones](banco-preguntas-solucion.md).

- **Verdadero o falso** (1 punto): se marca V o F. Un acierto suma 1, un fallo resta 0,5 y una pregunta en blanco es 0.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada par bien unido vale 0,25.
- Una pregunta nunca baja de 0.

Las preguntas de código son fragmentos cortos de Java que se leen; los que usan `Arrays`, `Pattern` o `Matcher` llevan sus `import`, aunque no se muestren.

## Qué entra en cada examen

| Examen | Semana del plan | Qué entra | Preguntas de este banco |
|---|---|---|---|
| **P1** | 7 | UD1 y UD2: sus apuntes, sus programas guiados y el Proyecto 1 (`cafeteria`) | 1 a 47 (47 preguntas) |
| **P2** | 14 | UD3 y UD4: sus apuntes, sus programas guiados y el Proyecto 2 (`valora-java`) | 48 a 95 (48 preguntas) |
| **F** | 15 | Toda la evaluación, UD1 a UD4, con los dos proyectos | 1 a 95 (95 preguntas) |

---

## UD1 · Fundamentos de Java

**1.** El bytecode (`.class`) depende del sistema operativo: un `.class` compilado en Linux no se ejecuta en Windows.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**2.** `package dam;` tiene que ser la primera instrucción del archivo, antes de cualquier `import`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** Con `java -cp bin dam.Principal`, Java busca la clase en `bin/dam/Principal.class`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**4.** Los `.java` tienen que estar obligatoriamente en el árbol del paquete (`src/dam/`): si no, `javac` no los compila.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**5.** `2nota` es un identificador válido en Java.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**6.** Entre enteros, `7 / 2` da `3` y `7 % 2` da `1`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**7.** `"Tienes " + 20 + 1` da `"Tienes 21"`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**8.** `20 + 1 + " años"` da `"21 años"`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**9.** Con `int x = 4;`, después de `x *= 2 + 3;`, `x` vale `11`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** `(int) 7.9` da `8`, porque el *casting* redondea.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**11.** `%.2f` redondea a dos decimales al escribir, pero no cambia el valor de la variable.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**12.** `javac` traduce el código fuente (`.java`) a bytecode (`.class`), y `java` ejecuta ese bytecode en la JVM (máquina virtual de Java).

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**13.** Una clase `Principal` está en el paquete `dam` y se compila con `javac -d bin src/dam/*.java`. Desde la carpeta del proyecto, se ejecuta con `java -cp bin Principal`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**14.** La clase `Auxiliar`, del paquete `dam`, tiene los métodos `public static` `print` y `getInt`. Con `import static dam.Auxiliar.*;`, otra clase los llama sin escribir `Auxiliar.` delante.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**15.** `String` es un tipo primitivo, como `int`, `double`, `char` y `boolean`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**16.** Después de `final int MAXIMO = 100;`, la línea `MAXIMO = 200;` no compila.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**17.** Las dos últimas líneas de este fragmento imprimen `57.333333333333336`.

```java
int suma = 42 + 97 + 33;
System.out.println(suma / 3);
System.out.println((double) suma / 3);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**18.** Este fragmento imprime `136`.

```java
String nombre = "Ana García";
System.out.println("" + nombre.charAt(0) + nombre.charAt(4));
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**19.** `System.out.print("Hola")` escribe `Hola` y salta de línea.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**20.** Si un método `print` recibe un `String`, la llamada `print(5);` no compila, y se arregla con `print("" + 5);`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**21.** Une cada forma de leer o convertir con lo que hace.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `teclado.nextLine()` | a | Devuelve solo el siguiente *token*, hasta el primer espacio, tabulador o Intro |
| 2 | `teclado.next()` | b | Convierte un `String` en `int`; si no es un número, lanza `NumberFormatException` |
| 3 | `teclado.nextInt()` | c | Devuelve la línea entera como `String`, con sus espacios |
| 4 | `Integer.parseInt(texto)` | d | Escribe el texto y salta de línea |
|  |  | e | Lee el siguiente *token* como `int`; si no es un entero, lanza `InputMismatchException` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**22.** Une cada especificador de `printf` con lo que escribe.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `%d` | a | Un decimal con dos cifras, en 8 caracteres, pegado a la derecha |
| 2 | `%-12s` | b | Un salto de línea |
| 3 | `%8.2f` | c | Un entero |
| 4 | `%%` | d | El signo `%` |
|  |  | e | Un texto en 12 caracteres, pegado a la izquierda |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**23.** Une cada expresión con su valor.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `Math.sqrt(16)` | a | `12` |
| 2 | `Math.max(7, 12)` | b | `4` |
| 3 | `Math.pow(2, 10)` | c | `4.0` |
| 4 | `"Ana García".indexOf("G")` | d | `1024` |
|  |  | e | `1024.0` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**24.** En un proyecto con las clases `Principal` y `Auxiliar` en `src/dam/`, las dos del paquete `dam`, une cada orden, escrita desde la carpeta del proyecto, con lo que hace.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `javac -d bin src/dam/*.java` | a | Lista lo que contiene el zip, sin extraer nada |
| 2 | `java -cp bin dam.Principal` | b | Compila las dos clases y deja los `.class` en `bin/dam/` |
| 3 | `zip -r $USER-proyecto.zip src/ bin/` | c | Ejecuta el programa: busca `dam.Principal` en `bin/dam/Principal.class` |
| 4 | `unzip -l $USER-proyecto.zip` | d | Crea un zip con `src` y `bin` y todo lo que contienen |
|  |  | e | Compila solo `Principal` y busca `Auxiliar` en `src/dam/` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

## UD2 · Control de flujo y excepciones

**25.** En un `switch` con flechas, si el valor no coincide con ningún `case`, se ejecuta el `default`: si los casos van de `case 1 ->` a `case 7 ->`, uno por día de la semana, y el `default` es `default -> System.out.println("Día no válido.");`, con el día `9` sale `Día no válido.`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**26.** Un `switch` con flechas (`case 1 ->`) necesita un `break` en cada caso.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**27.** `0 <= edad <= 120` compila y comprueba que la edad está entre 0 y 120.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**28.** En un `if-else if` encadenado se ejecutan los bloques de todas las condiciones que se cumplen.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**29.** Un `do-while` se ejecuta al menos una vez.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**30.** Un acumulador que multiplica, como en un factorial, empieza en 0.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**31.** `continue` termina el bucle en ese momento.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**32.** `Double.parseDouble("7,5")` lanza `NumberFormatException`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**33.** `IOException` es una excepción comprobada: si no se trata, el programa no compila.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**34.** Después de corregir un *bug*, basta con repetir el caso de prueba que fallaba.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**36.** Un `switch` sirve para comprobar un rango, como `edad < 18 || edad > 65`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**37.** Este fragmento imprime `10`.

```java
int suma = 0;
for (int i = 1; i <= 4; i++) {
    suma += i;
}
System.out.println(suma);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**41.** Este fragmento lanza una `NullPointerException`.

```java
String[] nombres = new String[3];
System.out.println(nombres[0].length());
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**42.** Este fragmento compila, pero al ejecutarse lanza una `ArrayIndexOutOfBoundsException`.

```java
int[] a = {1, 2, 3};
System.out.println(a[3]);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**43.** Un caso de prueba es una entrada y la salida que se espera: para un método que suma dos números, «2 y 3» → «5».

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**44.** Une cada bucle o elemento con su descripción.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `while` | a | Recorrer un número conocido de veces |
| 2 | `do-while` | b | Comprueba la condición antes y puede no ejecutarse nunca |
| 3 | `for` | c | Un valor que no puede ser un dato, avisa del final y no se cuenta |
| 4 | Centinela | d | Pasa a la siguiente vuelta sin terminar la actual |
|  |  | e | Comprueba la condición después: lo típico para un menú |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**45.** Une cada excepción con cuándo aparece.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `NumberFormatException` | a | Se lee con `nextInt()` algo que no es un entero |
| 2 | `ArrayIndexOutOfBoundsException` | b | Se divide entre 0 con enteros |
| 3 | `InputMismatchException` | c | Se convierte con `parseInt` un texto que no es un número |
| 4 | `ArithmeticException` | d | Falla la lectura de un archivo |
|  |  | e | Se usa una posición fuera del array |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**46.** Une cada instrucción con lo que hace.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `break` | a | Sale del método; si devuelve algo, con su valor |
| 2 | `continue` | b | Repite siempre: solo se sale con `break` o `return` |
| 3 | `return` | c | Termina el bucle (o el `switch`) en ese momento |
| 4 | `while (true)` | d | Pasa a la siguiente vuelta del bucle, sin hacer lo que queda de la actual |
|  |  | e | Vuelve a empezar el bucle desde la primera vuelta |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**47.** Al probar un método que dice quién tiene la mejor nota de un trimestre, que va del 1 al 3, une cada término con su ejemplo.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | Caso normal | a | `print("col = " + col);`, para ver cuánto vale una variable |
| 2 | Caso límite | b | El trimestre `5`, que no existe |
| 3 | Caso erróneo | c | El trimestre `2` |
| 4 | Mensaje de control | d | El trimestre `3`, el último |
|  |  | e | `javac -d bin src/dam/*.java` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

## UD3 · Funciones

**48.** Un método `void` no puede usar `return`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**49.** Sin `public`, un método solo se puede usar desde las clases de su mismo paquete.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**50.** En `aCelsius(aFahrenheit(20))`, primero se ejecuta `aFahrenheit(20)`, y lo que devuelve es el argumento de `aCelsius`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**51.** Un método puede devolver un valor especial, como `-1`, para decir que lo que se busca no está.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**52.** Si un método recibe un `int` y le suma 1, la variable del que llama también cambia.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**53.** Si un método recibe un `String` y le da otro texto a su parámetro (`s = s + "!";`), la variable del que llama cambia.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**54.** Dos métodos distintos pueden tener una variable con el mismo nombre sin que choquen.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**55.** Dos métodos con el mismo nombre y los mismos parámetros, que solo se diferencian en el tipo que devuelven, son una sobrecarga válida.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**56.** Si solo existe `media(double a, double b)`, la llamada `media(7, 8.5)` no compila, porque `7` es un `int`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**57.** Un método recursivo que nunca llega a su caso base termina con `StackOverflowError`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**58.** Con este método, en la traza de `sumaCifras(472)`, la primera llamada que termina y devuelve su resultado es `sumaCifras(4)`, el caso base.

```java
static int sumaCifras(int n) {
    if (n < 10) {
        return n;
    }
    return n % 10 + sumaCifras(n / 10);
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**59.** En `public static double media(int[] notas)`, `double` es lo que devuelve el método, e `int[] notas`, su parámetro.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**60.** Este fragmento no compila.

```java
for (int i = 0; i < 3; i++) {
    int doble = i * 2;
}
System.out.println(doble);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**62.** Si en una clase solo está `static double media(double a, double b, double c)`, la llamada `media(4, 8)` no compila.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**63.** Une cada término con lo que es.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | Parámetro | a | La condición que da un resultado tan sencillo que no hace falta volver a llamar |
| 2 | Argumento | b | La parte del código donde existe una variable |
| 3 | Caso base | c | El valor concreto que se pasa al llamar al método |
| 4 | Ámbito | d | Lo que se declara entre los paréntesis del método, con tipo y nombre |
|  |  | e | Varios métodos con el mismo nombre y distintos parámetros |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**64.** Con `suma(n)`, que devuelve `n + suma(n - 1)` y tiene el caso base `n == 0`, une cada llamada de la traza de `suma(3)` con lo que devuelve.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `suma(3)` | a | `0` |
| 2 | `suma(2)` | b | `1` |
| 3 | `suma(1)` | c | `2` |
| 4 | `suma(0)` | d | `3` |
|  |  | e | `6` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

## UD4 · Arrays, cadenas y expresiones regulares

**65.** Un array creado con `new int[3]` empieza como `{0, 0, 0}`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**66.** `" 15001 ".matches("\\d{5}")` da `true`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**67.** Con `int[][] notas = new int[25][3];`, `notas.length` vale `3`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**68.** Con dos arrays, `a == b` compara su contenido.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**69.** La búsqueda binaria encuentra siempre el valor, aunque el array esté desordenado.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**70.** En `{2, 4, 5, 6, 9}`, `Arrays.binarySearch` buscando `3` devuelve `-2`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**71.** La línea `nombre.trim();`, sola, quita los espacios de `nombre`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**72.** `"Ana".compareTo("Brais")` da un número negativo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**73.** `'H' + 'o'` da el texto `"Ho"`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**74.** `"Nombre07x".matches("Nombre\\d{2}")` da `true`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**75.** Las posiciones de un array de 5 elementos van de la 1 a la 5.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**76.** El tamaño de un array `notas` es `notas.length()`, con paréntesis.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**77.** Este fragmento imprime `6`, porque las notas son enteras.

```java
int[] notas = {7, 4, 9};
int suma = 0;
for (int nota : notas) {
    suma += nota;
}
System.out.println((double) suma / notas.length);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**80.** Este fragmento imprime `9`.

```java
int[][] tabla = {{0, 1}, {2, 3}, {4, 5}};
int total = 0;
for (int fila = 0; fila < tabla.length; fila++) {
    total += tabla[fila][1];
}
System.out.println(total);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**81.** Este fragmento imprime `[28, 42, 51, 57, 82]`.

```java
int[] t = {42, 57, 82, 51, 28};
int[] copia = Arrays.copyOf(t, t.length);
Arrays.sort(copia);
System.out.println(Arrays.toString(t));
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**82.** Este fragmento imprime `[50, 50, 50]`.

```java
int[] a = new int[3];
Arrays.fill(a, 50);
System.out.println(Arrays.toString(a));
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**83.** `"  nombre07 ".trim().equalsIgnoreCase("Nombre07")` da `false`, porque cambian las mayúsculas.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**84.** `String.format("Nombre%02d", 7)` da `"Nombre07"`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**85.** Para cargar un CSV (*Comma-Separated Values*, valores separados por comas) en arrays, se salta la cabecera, se parte cada línea con `split`, se limpia con `trim` y se convierten los números con `parseInt`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**86.** Con `new Random(42)`, `nextInt(101)` da un entero de 0 a 100, y con la misma semilla salen siempre los mismos números, en cualquier ordenador.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**87.** En Java, el patrón `\d` se escribe `"\\d"`; con una sola barra, `"\d"`, el programa no compila.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**88.** `"12A".matches("\\d{2,3}[a-z]+")` da `true`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**89.** Este fragmento imprime `3` y después `12`, cada uno en una línea.

```java
Pattern patron = Pattern.compile("\\d+");
Matcher m = patron.matcher("Tengo 3 gatos y 12 peces");
while (m.find()) {
    System.out.println(m.group());
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**90.** Este fragmento imprime solo `15001`.

```java
String texto = "DNI 12345678Z, vive en el 15001";
Matcher m = Pattern.compile("\\d{5}").matcher(texto);
while (m.find()) {
    System.out.println(m.group());
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**92.** Une cada expresión con lo que devuelve.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `"Nombre07".substring(6)` | a | `"7.5"` |
| 2 | `"Nombre07".indexOf("07")` | b | `6` |
| 3 | `"Ana;7;8".split(";")` | c | `"Nombre"` |
| 4 | `"7,5".replace(",", ".")` | d | `"07"` |
|  |  | e | `{"Ana", "7", "8"}` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**93.** Une cada patrón, como se escribe en Java, con un texto que encaja con él usando `matches`.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `"\\d{5}"` | a | `12345678Z` |
| 2 | `"\\d{8}[A-Z]"` | b | `abab` |
| 3 | `"-?\\d+"` | c | `28013` |
| 4 | `"si\|no"` | d | `no` |
|  |  | e | `-7` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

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

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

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

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐
