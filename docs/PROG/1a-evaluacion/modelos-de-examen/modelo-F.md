# PROG · Modelo de examen del F

Las soluciones, con su explicación: [soluciones del modelo de examen del F](modelo-F-solucion.md).

- El examen final tiene dos pruebas, las dos en clase y de la mitad de la nota cada una: la **prueba práctica**, en el ordenador, y la **prueba en papel**. La nota del F es la media de las dos.
- En el examen real, la prueba práctica no tiene solución previa: amplía o cambia el proyecto de la evaluación, [`valora`](../proyectos/valora/guia.md). Este modelo de examen le añade una opción.

## Prueba práctica

- **Duración:** 50 minutos, en el ordenador.
- Se parte del proyecto propio, que ya está instalado. Para no tocarlo, se trabaja en una copia, en la terminal de Ubuntu:

```bash
cp -r ~/dam/prog/valora ~/dam/prog/final-valora
cd ~/dam/prog/final-valora
```

- Se compila y se ejecuta como siempre, desde esa carpeta: `javac -d bin src/dam/*.java` y `java -ea -cp bin dam.Principal`.
- Al terminar, se hacen las cinco comprobaciones de abajo, en orden y sin cerrar el programa. Cada una que sale bien vale 2 puntos.

### Lo que hay que hacer

Añadir al menú la opción **9. Ver la peor valoración**: la valoración con la global más baja, con los pesos de ahora. Si hay un empate, la primera. Se muestra igual que la mejor valoración, pero empieza por «Peor valoración».

- En `Calculos`, un método `public static int peor(int[][] notas, int total, int[] pesos)` que devuelve la fila de la peor valoración.
- En `Menu`, la línea nueva del menú, después de la opción 8, y un método `public static void mostrarPeor(int[][] notas, int total, int[] pesos)` que la muestra.
- En `Principal`, el `case` de la opción 9.

### Comprobaciones

| Nº | Qué se hace | Qué tiene que salir |
|---|---|---|
| 1 | Se arranca el programa | El menú tiene la línea «9. Ver la peor valoración», después de la opción 8 |
| 2 | Opción `9`, sin valoraciones | «Aún no hay valoraciones.» |
| 3 | Tres valoraciones nuevas, con las notas `1 5 5`, `3 3 3` y `5 5 5`, y la opción `9` | «Peor valoración: nº 2 de 3», sus tres notas (`3`, `3` y `3`) y «  Global: 3.0 \*\*\*--» |
| 4 | Opción `3`, con los pesos `10`, `1` y `1`, y la opción `9` | «Peor valoración: nº 1 de 3», con las notas `1`, `5` y `5`, y «  Global: 1.7 \*\*---» |
| 5 | Otra valoración nueva, `1 5 5`, y la opción `9` | «Peor valoración: nº 1 de 4»: con el empate, se queda la primera |

## Prueba en papel

- **Duración:** 1 hora y 30 minutos.
- **Contexto:** las preguntas son sobre el proyecto de la evaluación, **`valora`**: valoraciones anónimas de un módulo, con notas del 1 al 5 para Docente, Materiales y Clases. Muestra un resumen con medias y estrellas, cambia los pesos, busca la mejor valoración, crea valoraciones al azar, ordena las globales y exporta e importa valoraciones en CSV. Hasta la semana 6 es una sola clase, `Principal`, que guarda la suma de cada categoría y cuántas valoraciones hay, más la excepción propia `FueraDeRangoException`. Desde la semana 8 se reparte en tres clases: `Principal`, `Menu` y `Calculos`; desde la 10, las notas van en una matriz, con una fila por valoración.
- En los fragmentos, `teclado` es un `Scanner` creado con `new Scanner(System.in)`, y estas son las constantes de `valora`: `NOTA_MAXIMA`, un `int` que vale 5; `MAX_VALORACIONES`, un `int` que vale 30; y `CATEGORIAS`, que en las semanas 1 a 6 es un `int` que vale 3 y desde la 8 es un `String[]`, `{"Docente", "Materiales", "Clases"}`.
- Cada pregunta trae el trozo de código al que se refiere. No hay que escribir código.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan. La letra de cada pareja se escribe en la línea de debajo de la tabla.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.

---


**1.** En `valora`, cada nota se lee con `teclado.nextLine()`, que devuelve un `String`, y `Integer.parseInt` la convierte en un número; sin `parseInt`, ese texto no se podría guardar en `int docente`.

```java
Scanner teclado = new Scanner(System.in);
// …
System.out.print("Docente (1-" + NOTA_MAXIMA + "): ");
int docente = Integer.parseInt(teclado.nextLine());
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**2.** Con `double media` igual a `3.6666666666666665`, si en esta línea se escribe `/ 10` en lugar de `/ 10.0`, `redondeada` sigue valiendo `3.7`.

```java
double redondeada = Math.round(media * 10) / 10.0;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** Con `int docente = 5;`, `int materiales = 4;` e `int clases = 4;`, si se quita el `(double)` de esta línea, `media` sigue valiendo `4.333333333333333`, porque `media` es `double`.

```java
static final int CATEGORIAS = 3;
// …
double media = (double) (docente + materiales + clases) / CATEGORIAS;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**4.** Si en el `main` se escribe `NOTA_MAXIMA = 10;`, el programa compila y las notas pasan a ir del 1 al 10 a partir de esa línea.

```java
// Las notas van del 1 al 5
static final int NOTA_MAXIMA = 5;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**6.** En esta condición, basta con que una de las seis comparaciones se cumpla para que salga el aviso: por eso van unidas con `||`.

```java
// int docente, int materiales, int clases
if (docente < 1 || docente > NOTA_MAXIMA
        || materiales < 1 || materiales > NOTA_MAXIMA
        || clases < 1 || clases > NOTA_MAXIMA) {
    System.out.println("Las notas tienen que ser del 1 al " + NOTA_MAXIMA + ".");
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**9.** En el mismo fragmento, poner `opcion = -1` en el `catch` hace que el `switch` vaya al `default` y salga «Opción no válida: elige una del menú.».

```java
switch (opcion) {
    case 1 -> { /* nueva valoración */ }
    case 2 -> { /* el resumen */ }
    case 0 -> System.out.println("Hasta pronto. Las valoraciones no se guardan al salir.");
    default -> System.out.println("Opción no válida: elige una del menú.");
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** Une cada estructura de `valora` con para qué se usa.

| | Estructura | | Para qué se usa |
|---|---|---|---|
| 1 | `do { … } while (opcion != 0);` | a | Para que el programa no se rompa si no se escribe un número |
| 2 | `while (true) { … break; … }` | b | Para repetir el menú hasta elegir 0 |
| 3 | `switch (opcion)` | c | Para contar cuántas valoraciones hay |
| 4 | `try { … } catch (NumberFormatException e)` | d | Para hacer lo de la opción elegida |
| | | e | Para repetir la pregunta de una nota hasta que vale |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**15.** En la firma de este método de `valora`, el `double` del principio indica el tipo de los parámetros que recibe.

```java
public static double media(int[][] notas, int total, int categoria)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**17.** Si `crearAlAzar` sumara las valoraciones creadas a su parámetro `total`, el `total` del `main` también cambiaría, y no haría falta devolver nada.

```java
// en Menu:
public static int crearAlAzar(int[][] notas, int total, Random azar)
// en el main de Principal:
int creadas = Menu.crearAlAzar(notas, total, azar);
total = total + creadas;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**19.** Une cada método de `valora` con lo que devuelve.

| | Método | | Qué devuelve |
|---|---|---|---|
| 1 | `static double media(int[][] notas, int total, int categoria)` | a | Un texto con `*` y `-` |
| 2 | `static String estrellas(double media)` | b | Una matriz nueva con los pesos cambiados |
| 3 | `static int mejor(int[][] notas, int total, int[] pesos)` | c | La media de una columna |
| 4 | `static void cambiarPesos(Scanner teclado, int[] pesos)` | d | Nada: cambia el array que recibe |
| | | e | El número de una fila de la matriz |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**20.** En esta matriz, `notas[0][1]` es la nota de Docente de la segunda valoración.

```java
public static final String[] CATEGORIAS = {"Docente", "Materiales", "Clases"};
// Una fila por valoración y una columna por categoría:
int[][] notas = new int[Menu.MAX_VALORACIONES][Menu.CATEGORIAS.length];
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**24.** Une cada parte de `valora` con lo que hace.

| | Parte | | Qué hace |
|---|---|---|---|
| 1 | La clase `Principal` | a | Hace las cuentas, sin `Scanner` ni `println` |
| 2 | La clase `Menu` | b | Guarda las valoraciones en un archivo al salir |
| 3 | La clase `Calculos` | c | Crea los datos y repite el menú |
| 4 | La constante `CATEGORIAS` | d | Da el nombre de cada columna de la matriz |
| | | e | Lee del teclado y escribe en la pantalla |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
