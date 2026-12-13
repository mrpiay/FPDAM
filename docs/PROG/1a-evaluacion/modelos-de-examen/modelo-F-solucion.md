# PROG · Modelo de examen del F · soluciones

El enunciado: [modelo de examen del F](modelo-F.md).

- El examen final tiene dos pruebas, las dos en clase y de la mitad de la nota cada una: la **prueba práctica**, en el ordenador, y la **prueba en papel**. La nota del F es la media de las dos.
- En el examen real, la prueba práctica no tiene solución previa: amplía o cambia el proyecto de la evaluación, [`valora`](../proyectos/valora/guia.md). Este modelo de examen le añade una opción.

## Prueba práctica · solución

La opción 9 es la 4 con un cambio: donde `mejor` usa `>`, `peor` usa `<`. Se copian `mejor` y `mostrarMejor`, se les cambia el nombre y el texto, y se añaden la línea del menú y el `case`.

En `Calculos`, después de `mejor`:

```java
/**
 * La fila de la valoración con la global más baja. Como mejor, pero con <:
 * en un empate se queda la primera.
 *
 * @param notas la matriz de notas
 * @param total cuántas filas están rellenas
 * @param pesos los pesos de las categorías
 * @return la fila de la peor valoración
 */
public static int peor(int[][] notas, int total, int[] pesos) {
    int peorFila = 0;
    for (int fila = 1; fila < total; fila++) {
        if (globalDe(notas[fila], pesos) < globalDe(notas[peorFila], pesos)) {
            peorFila = fila;
        }
    }
    return peorFila;
}
```

En `Menu`, la línea del menú, en `mostrarMenu`, después de la opción 8:

```java
System.out.println("9. Ver la peor valoración");
```

y el método que la muestra, después de `mostrarMejor`:

```java
/**
 * Muestra la valoración de global más baja, con los pesos de ahora. Si hay empate, la primera.
 * Como mostrarMejor, con Calculos.peor.
 *
 * @param notas la matriz de notas
 * @param total cuántas filas están rellenas
 * @param pesos los pesos de las categorías
 */
public static void mostrarPeor(int[][] notas, int total, int[] pesos) {
    if (total == 0) {
        System.out.println("Aún no hay valoraciones.");
        return;
    }
    int peor = Calculos.peor(notas, total, pesos);
    int[] fila = notas[peor];
    System.out.println("Peor valoración: nº " + (peor + 1) + " de " + total);
    for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
        System.out.println("  " + CATEGORIAS[categoria] + ": " + fila[categoria]);
    }
    double global = Calculos.globalDe(fila, pesos);
    System.out.println("  Global: " + Calculos.redondear(global) + " " + Calculos.estrellas(global));
}
```

En el `switch` de `Principal`, antes del `case 0`:

```java
case 9 -> Menu.mostrarPeor(notas, total, pesos);
```

**Por qué salen esas comprobaciones:**

- **3:** con los pesos 1, 1 y 1, las globales son 3.7, 3.0 y 5.0. La más baja es la segunda: 3.0, que da tres estrellas.
- **4:** con los pesos 10, 1 y 1, la Docente cuenta diez veces más. La primera valoración baja a (1 × 10 + 5 + 5) / 12 = 1.7, que da dos estrellas, y pasa a ser la peor.
- **5:** la cuarta valoración empata con la primera. Con `<`, una valoración igual no sustituye a la peor, así que se queda la primera.


## Prueba en papel · soluciones

---

**1.** En `valora`, cada nota se lee con `teclado.nextLine()`, que devuelve un `String`, y `Integer.parseInt` la convierte en un número; sin `parseInt`, ese texto no se podría guardar en `int docente`.

```java
Scanner teclado = new Scanner(System.in);
// …
System.out.print("Docente (1-" + NOTA_MAXIMA + "): ");
int docente = Integer.parseInt(teclado.nextLine());
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `nextLine()` siempre devuelve lo escrito como texto, aunque sean cifras: `"4"`. Un `String` no se puede guardar en un `int`; `Integer.parseInt("4")` lo convierte en el número `4`.

**2.** Con `double media` igual a `3.6666666666666665`, si en esta línea se escribe `/ 10` en lugar de `/ 10.0`, `redondeada` sigue valiendo `3.7`.

```java
double redondeada = Math.round(media * 10) / 10.0;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `Math.round(media * 10)` da `37`, un entero (`long`). Entre `10`, otro entero, la división es entera: da `3`, y `redondeada` vale `3.0`. Con `10.0`, la división tiene decimales y da `3.7`.

**3.** Con `int docente = 5;`, `int materiales = 4;` e `int clases = 4;`, si se quita el `(double)` de esta línea, `media` sigue valiendo `4.333333333333333`, porque `media` es `double`.

```java
static final int CATEGORIAS = 3;
// …
double media = (double) (docente + materiales + clases) / CATEGORIAS;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sin `(double)`, la suma (13) y `CATEGORIAS` (3) son `int`, y la división es entera: da `4`, que se guarda como `4.0`. Que `media` sea `double` no cambia la división, que ya está hecha al guardarla.

**4.** Si en el `main` se escribe `NOTA_MAXIMA = 10;`, el programa compila y las notas pasan a ir del 1 al 10 a partir de esa línea.

```java
// Las notas van del 1 al 5
static final int NOTA_MAXIMA = 5;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `final` hace que `NOTA_MAXIMA` sea una constante: solo se le da valor una vez, al declararla. Asignarle otro valor es un error de compilación. Para cambiar el rango, se cambia la declaración, y con ella todos los textos y comprobaciones que la usan.

**5.** Une cada especificador de estos `printf` de `valora` con lo que escribe.

```java
// int docente, double mediaDocente
System.out.printf("%-12s %d%n", "Docente", docente);
System.out.printf("%-12s %s%n", "Docente", Math.round(mediaDocente * 10) / 10.0);
```

| | Especificador | | Qué escribe |
|---|---|---|---|
| 1 | `%-12s` | a | Un entero, con los caracteres que necesite |
| 2 | `%d` | b | Un número con dos decimales |
| 3 | `%n` | c | Un salto de línea |
| 4 | `%s` (en la segunda línea) | d | El valor que recibe, como texto: aquí, la media ya redondeada |
| | | e | Un texto en 12 caracteres, pegado a la izquierda |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* El número es el ancho, y el `-` pega el texto a la izquierda. `%d` sin número no tiene ancho fijo. `%n` es el salto de línea. `%s` escribe lo que recibe como texto: la media ya está redondeada a un decimal, así que sale, por ejemplo, `4.5`. Para dos decimales haría falta `%.2f`, que no es ninguno de los cuatro.

**6.** En esta condición, basta con que una de las seis comparaciones se cumpla para que salga el aviso: por eso van unidas con `||`.

```java
// int docente, int materiales, int clases
if (docente < 1 || docente > NOTA_MAXIMA
        || materiales < 1 || materiales > NOTA_MAXIMA
        || clases < 1 || clases > NOTA_MAXIMA) {
    System.out.println("Las notas tienen que ser del 1 al " + NOTA_MAXIMA + ".");
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `||` es el «o»: la condición es `true` si lo es cualquiera de las partes. Una sola nota fuera del 1 al 5 ya hace que no se calcule nada. Con `&&`, harían falta las seis a la vez, lo que no puede pasar.

**7.** El menú de `valora` usa `do-while` porque tiene que mostrarse al menos una vez, antes de saber qué opción se elige.

```java
int opcion;
do {
    System.out.println();
    System.out.println("=== valora ===");
    // … las líneas del menú y la lectura de opcion
    // switch (opcion) …
} while (opcion != 0);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En un `do-while` la condición se comprueba al final de cada vuelta, así que el cuerpo se hace al menos una vez. Con un `while`, la condición se comprobaría antes de haber leído ninguna opción.

**8.** Con este fragmento, si en el menú se escribe `dos` en vez de un número, el programa termina con un error.

```java
int opcion;
// …
try {
    opcion = Integer.parseInt(teclado.nextLine());
} catch (NumberFormatException e) {
    opcion = -1;    // no es un número: va al default
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `Integer.parseInt("dos")` lanza una `NumberFormatException`, pero el `catch` la recoge: el programa no se rompe, sino que pone `opcion` a `-1` y sigue.

**9.** En el mismo fragmento, poner `opcion = -1` en el `catch` hace que el `switch` vaya al `default` y salga «Opción no válida: elige una del menú.».

```java
switch (opcion) {
    case 1 -> { /* nueva valoración */ }
    case 2 -> { /* el resumen */ }
    case 0 -> System.out.println("Hasta pronto. Las valoraciones no se guardan al salir.");
    default -> System.out.println("Opción no válida: elige una del menú.");
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Ningún `case` es `-1`, así que el `switch` va al `default`. Se trata igual un texto que un número que no está en el menú.

**10.** Une cada estructura de `valora` con para qué se usa.

| | Estructura | | Para qué se usa |
|---|---|---|---|
| 1 | `do { … } while (opcion != 0);` | a | Para que el programa no se rompa si no se escribe un número |
| 2 | `while (true) { … break; … }` | b | Para repetir el menú hasta elegir 0 |
| 3 | `switch (opcion)` | c | Para contar cuántas valoraciones hay |
| 4 | `try { … } catch (NumberFormatException e)` | d | Para hacer lo de la opción elegida |
| | | e | Para repetir la pregunta de una nota hasta que vale |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* El `do-while` del menú termina con la opción `0`. Cada `while (true)` repite la pregunta de una nota y sale con `break` cuando vale. El `switch` elige qué se hace según la opción. El `try-catch` recoge el error de `parseInt`. Ninguna cuenta las valoraciones: eso lo hace `total++`.

**11.** En este bucle, el `break` sale del `while (true)`, y el programa sigue con la línea que hay después del bucle, con `docente` ya válido.

```java
int docente;
while (true) {
    System.out.print("Docente (1-" + NOTA_MAXIMA + "): ");
    docente = Integer.parseInt(teclado.nextLine());
    if (docente >= 1 && docente <= NOTA_MAXIMA) {
        break;      // la nota vale: sale del while
    }
    System.out.println("  Escribe un número del 1 al " + NOTA_MAXIMA + ".");
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `break` sale solo del bucle en el que está, el `while (true)`, no del programa. Solo se llega a él cuando la nota está entre 1 y 5; si no, se avisa y el bucle vuelve a preguntar. Después del bucle viene la pregunta de Materiales.

**12.** Con estas variables, `valora` no guarda cada nota: para la media de Docente le bastan la suma de sus notas y cuántas valoraciones hay.

```java
int sumaDocente = 0;
int total = 0;
// … al guardar una valoración, con int docente ya válido:
sumaDocente += docente;
total++;
// … en el resumen:
double mediaDocente = (double) sumaDocente / total;
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `sumaDocente` es un acumulador: suma cada nota que llega. `total` es un contador: suma 1 en cada valoración. La media es la suma entre el número de valoraciones, y para eso no hace falta saber cada nota por separado.

**13.** En este `switch` con flechas (`->`), con `int llenas = 3;`, después de `case 3` se hace también `case 4`, porque no hay `break`, y `estrellas` acaba valiendo `"****-"`.

```java
String estrellas = "";
switch (llenas) {
    case 1 -> estrellas = "*----";
    case 2 -> estrellas = "**---";
    case 3 -> estrellas = "***--";
    case 4 -> estrellas = "****-";
    case 5 -> estrellas = "*****";
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con flechas, cada `case` hace solo lo suyo y el `switch` termina: no hace falta `break`. `estrellas` vale `"***--"`. Pasar al siguiente `case` solo ocurre en el `switch` antiguo, con dos puntos (`case 3:`) y sin `break`.

**14.** Une cada línea de este código de `valora` con lo que hace.

```java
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
// en el main de Principal, con int docente:
if (docente < 1 || docente > NOTA_MAXIMA) {
    throw new FueraDeRangoException(docente + " no vale: la nota va del 1 al " + NOTA_MAXIMA + ".");
}
// … en el resumen, con double global:
assert global >= 1 && global <= NOTA_MAXIMA : "la global tiene que estar entre 1 y " + NOTA_MAXIMA;
```

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `throw new FueraDeRangoException(…);` | a | Lanza la excepción: se deja el `try` y se pasa a su `catch` |
| 2 | `super(mensaje);` | b | Captura la excepción y escribe su mensaje |
| 3 | `assert global >= 1 && global <= NOTA_MAXIMA : …;` | c | Documenta el constructor y lo que es su parámetro |
| 4 | `@param mensaje el texto que devuelve getMessage()` | d | Pasa el mensaje a `Exception`, que lo devuelve con `getMessage()` |
| | | e | Comprueba algo que se da por supuesto, si se ejecuta con `-ea` |

1 → **a** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* `throw` lanza la excepción, y el `catch (FueraDeRangoException e)` la recoge y escribe `e.getMessage()`. `super(mensaje)` llama al constructor de `Exception`, que guarda el mensaje. `assert` solo se comprueba con `java -ea`; sin `-ea`, no hace nada. `@param` es una etiqueta de Javadoc, dentro de `/** … */`. Ninguna de las cuatro captura la excepción: eso lo hace el `catch`.

**15.** En la firma de este método de `valora`, el `double` del principio indica el tipo de los parámetros que recibe.

```java
public static double media(int[][] notas, int total, int categoria)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El tipo que va antes del nombre es el del valor que **devuelve**: `media` devuelve un `double`. Los parámetros llevan cada uno su tipo, dentro de los paréntesis: `int[][]`, `int` e `int`.

**16.** Las notas que `nuevaValoracion` guarda en `fila` (cada una, el `int` que devuelve `leerEntero`) quedan en la matriz `notas` del `main`, porque el método recibe la misma fila, no una copia.

```java
// en Menu:
public static void nuevaValoracion(Scanner teclado, int[] fila) {
    for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
        fila[categoria] = leerEntero(teclado, CATEGORIAS[categoria]);
    }
}
// en el main de Principal:
int[][] notas = new int[Menu.MAX_VALORACIONES][Menu.CATEGORIAS.length];
int total = 0;          // cuántas valoraciones hay: las filas ya rellenas
// …
Menu.nuevaValoracion(teclado, notas[total]);   // rellena la primera fila libre
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un array se pasa como una referencia a la misma zona de memoria: `fila` y `notas[total]` son la misma fila. Por eso el método no necesita devolver nada.

**17.** Si `crearAlAzar` sumara las valoraciones creadas a su parámetro `total`, el `total` del `main` también cambiaría, y no haría falta devolver nada.

```java
// en Menu:
public static int crearAlAzar(int[][] notas, int total, Random azar)
// en el main de Principal:
int creadas = Menu.crearAlAzar(notas, total, azar);
total = total + creadas;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Un `int` se pasa por valor: el método recibe una copia, y cambiarla no cambia el `total` del `main`. Por eso `crearAlAzar` devuelve cuántas ha creado y es el `main` el que las suma.

**18.** En `nuevaValoracion`, la llamada a `leerEntero` con dos argumentos ejecuta el segundo de estos métodos: con el mismo nombre, Java elige cuál por el número y el tipo de los argumentos.

```java
public static int leerEntero(Scanner teclado, String pregunta, int minimo, int maximo) {
    // … pregunta hasta que se escribe un entero entre minimo y maximo, y lo devuelve
}

public static int leerEntero(Scanner teclado, String pregunta) {
    return leerEntero(teclado, pregunta, 1, NOTA_MAXIMA);
}
// en nuevaValoracion(Scanner teclado, int[] fila):
fila[categoria] = leerEntero(teclado, CATEGORIAS[categoria]);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Son dos métodos con el mismo nombre y distintos parámetros: una sobrecarga. Una llamada con un `Scanner` y un `String` solo encaja con el segundo, que a su vez llama al primero con los límites de las notas, `1` y `NOTA_MAXIMA`.

**19.** Une cada método de `valora` con lo que devuelve.

| | Método | | Qué devuelve |
|---|---|---|---|
| 1 | `static double media(int[][] notas, int total, int categoria)` | a | Un texto con `*` y `-` |
| 2 | `static String estrellas(double media)` | b | Una matriz nueva con los pesos cambiados |
| 3 | `static int mejor(int[][] notas, int total, int[] pesos)` | c | La media de una columna |
| 4 | `static void cambiarPesos(Scanner teclado, int[] pesos)` | d | Nada: cambia el array que recibe |
| | | e | El número de una fila de la matriz |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* El tipo antes del nombre dice qué devuelve cada uno: `double`, `String`, `int` y `void`. `mejor` devuelve la fila de la mejor valoración, y `cambiarPesos` cambia el array `pesos` del `main` sin devolver nada. Ninguno devuelve una matriz.

**20.** En esta matriz, `notas[0][1]` es la nota de Docente de la segunda valoración.

```java
public static final String[] CATEGORIAS = {"Docente", "Materiales", "Clases"};
// Una fila por valoración y una columna por categoría:
int[][] notas = new int[Menu.MAX_VALORACIONES][Menu.CATEGORIAS.length];
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El primer índice es la fila (la valoración) y el segundo, la columna (la categoría), y los dos empiezan en 0. `notas[0][1]` es la nota de Materiales de la primera valoración.

**21.** Este bucle llega hasta `total` y no hasta `notas.length` porque las filas desde `total` en adelante aún están vacías.

```java
public static double media(int[][] notas, int total, int categoria) {
    int suma = 0;
    for (int fila = 0; fila < total; fila++) {
        suma = suma + notas[fila][categoria];
    }
    return (double) suma / total;
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La matriz tiene sitio para `MAX_VALORACIONES` filas, pero solo las `total` primeras tienen valoraciones. Las demás tienen ceros, que bajarían la media.

**22.** En `mejor`, si se cambia `>` por `>=`, en un empate se queda la primera de las valoraciones empatadas. `globalDe(int[] fila, int[] pesos)` devuelve la global de una fila, un `double`.

```java
public static int mejor(int[][] notas, int total, int[] pesos) {
    int mejorFila = 0;
    for (int fila = 1; fila < total; fila++) {
        if (globalDe(notas[fila], pesos) > globalDe(notas[mejorFila], pesos)) {
            mejorFila = fila;
        }
    }
    return mejorFila;
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con `>=`, una valoración igual a la mejor también la sustituye, así que en un empate se queda la **última**. Con `>`, solo cambia si es estrictamente mayor, y se queda la primera.

**23.** En este método recursivo, `if (quedan == 0)` es el caso base: sin él, el método se llamaría a sí mismo una y otra vez, sin terminar, hasta que el programa acaba con un error.

```java
public static String estrellas(int llenas, int quedan) {
    if (quedan == 0) {
        return "";                                       // caso base: no queda nada
    }
    if (llenas > 0) {
        return "*" + estrellas(llenas - 1, quedan - 1);  // una llena, y el resto
    }
    return "-" + estrellas(0, quedan - 1);               // una vacía, y el resto
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada llamada resta 1 a `quedan`, y el caso base es la que ya no se llama a sí misma: `estrellas(0, 0)` devuelve `""` y las llamadas anteriores van juntando sus caracteres. Sin él, `quedan` seguiría bajando por debajo de 0, y las llamadas acumuladas acabarían en un `StackOverflowError`.

**24.** Une cada parte de `valora` con lo que hace.

| | Parte | | Qué hace |
|---|---|---|---|
| 1 | La clase `Principal` | a | Hace las cuentas, sin `Scanner` ni `println` |
| 2 | La clase `Menu` | b | Guarda las valoraciones en un archivo al salir |
| 3 | La clase `Calculos` | c | Crea los datos y repite el menú |
| 4 | La constante `CATEGORIAS` | d | Da el nombre de cada columna de la matriz |
| | | e | Lee del teclado y escribe en la pantalla |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `Principal` solo tiene el `main`, con los datos y el menú. `Menu` hace lo que se ve: preguntas, respuestas y la tabla. `Calculos` recibe datos y devuelve resultados. `CATEGORIAS` tiene un nombre por columna, en el mismo orden. Las valoraciones no se guardan en ningún archivo: se pierden al salir.

**25.** En la opción 8, si se escribe la línea `4;3;6`, `partes.matches()` da `true` y la valoración se guarda, porque cada grupo es una sola cifra.

```java
Pattern formato = Pattern.compile("([1-5]);([1-5]);([1-5])");
int numeroLinea = 0;
// … en el bucle que lee las líneas:
String linea = teclado.nextLine().replaceAll("\\s", "");   // sin espacios: " 4; 3 ;5" → "4;3;5"
// …
numeroLinea++;
Matcher partes = formato.matcher(linea);
if (!partes.matches()) {
    System.out.println("  Línea " + numeroLinea + " no válida: " + linea);
    continue;                       // a la línea siguiente
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `[1-5]` es una sola cifra, pero solo del 1 al 5: el `6` no encaja en el tercer grupo, así que `matches()` da `false`. El programa escribe «  Línea 1 no válida: 4;3;6» y, con `continue`, pasa a la línea siguiente sin guardarla.
