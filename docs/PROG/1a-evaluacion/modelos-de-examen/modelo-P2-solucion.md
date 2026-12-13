# PROG · Modelo de examen del P2 · soluciones

El modelo de examen sin soluciones: [modelo de examen del P2](modelo-P2.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Las preguntas de código son fragmentos cortos de Java que se leen; no hay que escribir nada. Los fragmentos que usan `Arrays`, `Pattern` o `Matcher` llevan sus `import`, aunque no se muestren.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

---

**1.** Con este método, `lineaValida("Noa;11;60;100")` devuelve `true`.

```java
static boolean lineaValida(String linea) {
    return linea.matches("[A-Z][a-z]+;\\d{1,3};\\d{1,3};\\d{1,3}");
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `Noa` es una mayúscula y una o más minúsculas, como pide `[A-Z][a-z]+`, y cada nota tiene de una a tres cifras, como pide `\\d{1,3}`: también `100`.

**2.** Con `Random azar = new Random(2627);`, `azar.nextInt(51)` da un entero de 0 a 50.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El límite no se incluye: `nextInt(51)` da de 0 a 50. `nextInt(101)` daría de 0 a 100.

**3.** `"  nombre07 ".equalsIgnoreCase("Nombre07")` da `false`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Sin `trim()`, los espacios del principio y del final siguen ahí, y los textos no son iguales, aunque no se distingan las mayúsculas. Con `"  nombre07 ".trim().equalsIgnoreCase("Nombre07")` daría `true`.

**4.** Un `do-while` ejecuta su bloque al menos una vez, aunque la condición sea falsa desde el principio.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `do-while` comprueba la condición después de cada vuelta, así que la primera siempre se hace. El `while` la comprueba antes.

**5.** Con esta matriz, une cada expresión con su valor.

```java
int[][] notas = {{55, 81, 20}, {64, 38, 90}};
```

| | Expresión | | Valor |
|---|---|---|---|
| 1 | `notas.length` | a | `3` |
| 2 | `notas[0].length` | b | `[64, 38, 90]` |
| 3 | `notas[1][2]` | c | `90` |
| 4 | `Arrays.toString(notas[1])` | d | `[[55, 81, 20], [64, 38, 90]]` |
| | | e | `2` |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `notas.length` es el número de filas, 2, y `notas[0].length`, el de columnas de la fila 0, 3. `notas[1][2]` es la fila 1, columna 2: 90. `Arrays.toString(notas[1])` muestra la fila 1. La d no sale con ninguna: `Arrays.toString` muestra una fila, no la matriz entera.

**6.** Este fragmento compila y escribe `5`.

```java
// en la clase Auxiliar:
public static void print(String texto) {
    System.out.println(texto);
}
// en el main de Principal:
print(5);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `print` espera un `String`, y `5` es un `int`: no compila (`incompatible types: int cannot be converted to String`). Se arregla con `print(String.valueOf(5));` o uniendo el número a un texto.

**7.** `"Nombre7".matches("Nombre\\d{2}")` da `true`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `\\d{2}` pide exactamente dos cifras, y `Nombre7` solo tiene una.

**8.** Une cada instrucción con lo que hace.

| | Instrucción | | Qué hace |
|---|---|---|---|
| 1 | `break` | a | Pasa a la siguiente vuelta del bucle, sin hacer lo que queda de la actual |
| 2 | `continue` | b | Termina el bucle (o el `switch`) en ese momento |
| 3 | `return` | c | Vuelve a empezar el bucle desde la primera vuelta |
| 4 | `while (true)` | d | Repite siempre: solo se sale con `break` o `return` |
| | | e | Sale del método; si devuelve algo, con su valor |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `break` no ejecuta ni lo que queda de esta vuelta ni las demás; `continue`, lo que queda de esta, y las demás sí. `return` sale del método entero, aunque esté dentro de un bucle. `while (true)` es un bucle sin fin. Ninguna instrucción vuelve a empezar el bucle desde la primera vuelta.

**9.** Dos programas que crean `Random azar = new Random(2627);` obtienen con `azar.nextInt(101)` los mismos números, en el mismo orden.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La semilla decide qué números salen: con la misma semilla, `nextInt` da siempre los mismos números, en el mismo orden y en cualquier ordenador.

**10.** Una variable declarada dentro de un método se puede usar desde otro método de la misma clase.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Una variable declarada dentro de un método es **local**: solo existe dentro de ese método, y los demás métodos de la clase no la ven. Si otro método la usa, `javac` da `cannot find symbol`; para que otro método trabaje con ese valor, se le pasa como **parámetro**. Por eso dos métodos pueden tener variables con el mismo nombre sin que choquen.

**11.** Une cada expresión con su valor.

| | Expresión | | Valor |
|---|---|---|---|
| 1 | `String.format("Nombre%02d", 3)` | a | `41;9` |
| 2 | `String.format("Nombre%d", 3)` | b | `Nombre025` |
| 3 | `String.format("%d;%d", 41, 9)` | c | `Nombre03` |
| 4 | `String.format("Nombre%02d", 25)` | d | `Nombre25` |
| | | e | `Nombre3` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `%02d` escribe el entero con dos cifras como mínimo: `3` sale `03`, y `25`, que ya tiene dos, sale igual. `%d` lo escribe tal cual. Cada `%d` se cambia por su valor, en orden. La b, `Nombre025`, no sale nunca.

**12.** Este fragmento imprime `4`, el número total de ausencias.

```java
boolean[][] ausencias = {
    {true, false, false, true, false},
    {false, false, false, false, false},
    {true, true, false, false, false}
};
int total = 0;
for (boolean[] fila : ausencias) {
    for (boolean ausencia : fila) {
        if (ausencia) {
            total++;
        }
    }
}
System.out.println(total);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `for` de fuera da cada fila, un `boolean[]`, y el de dentro, cada casilla de esa fila: `total` cuenta todas las casillas que valen `true`, 2 + 0 + 2.

**13.** Este fragmento imprime `10`.

```java
int suma = 0;
for (int i = 1; i <= 4; i++) {
    suma += i;
}
System.out.println(suma);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Suma 1 + 2 + 3 + 4 = 10: con `i <= 4`, el bucle llega hasta el 4. Con `i <= 5` saldría 15.

**14.** Con `mejorDelTrimestre(notas, 3)`, este método recorre la columna 2 de la matriz.

```java
static int mejorDelTrimestre(int[][] notas, int trimestre) {
    int col = trimestre - 1;
    int mejor = 0;
    for (int fila = 1; fila < notas.length; fila++) {
        if (notas[fila][col] > notas[mejor][col]) {
            mejor = fila;
        }
    }
    return mejor;
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `col = trimestre - 1`: con el trimestre 3, `col` vale **2**, porque las columnas empiezan en 0 y los trimestres, en 1. `mejor` empieza en 0, así que la fila 0 ya cuenta, y el `for` va cambiando `fila` de 1 a la última, mientras `col` se queda fija: compara `notas[fila][2]` con `notas[mejor][2]`. Así mira la nota de la columna 2 de cada fila, es decir, recorre la **columna 2**.

**15.** Este fragmento imprime `Tengo ## gatos y # peces`.

```java
String texto = "Tengo 12 gatos y 3 peces";
System.out.println(texto.replaceAll("\\d+", "#"));
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `replaceAll` cambia **cada trozo** que encaja con el patrón. `\\d+` encaja con **una o más cifras seguidas** y se queda con todas las que van juntas: `12` es un solo trozo, no dos, y se cambia por un solo `#`. Imprime `Tengo # gatos y # peces`.

**16.** `javac` traduce el bytecode (`.class`) a código fuente (`.java`), y `java` ejecuta el código fuente.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es al revés: `javac` traduce el código fuente (`.java`) a bytecode (`.class`), y `java` ejecuta ese bytecode en la JVM. Después de cambiar un `.java`, hay que volver a compilar.

**17.** Une cada declaración con lo que crea.

| | Declaración | | Qué crea |
|---|---|---|---|
| 1 | `int[][] notas = new int[30][3];` | a | Una tabla de 12 filas y 5 columnas de valores `true` o `false` |
| 2 | `boolean[][] ausencias = new boolean[12][5];` | b | Un array de 30 textos |
| 3 | `int[] notas = new int[5];` | c | Una tabla de 30 filas y 3 columnas de enteros |
| 4 | `String[] nombres = new String[30];` | d | Una tabla de 3 filas y 30 columnas de enteros |
| | | e | Un array de 5 enteros |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* Delante del nombre va el tipo: `String[]` es un array de textos, `int[]` uno de enteros, y con dos pares de corchetes, `int[][]` o `boolean[][]`, es una tabla. En `new`, el primer número es el de filas y el segundo, el de columnas: `new int[30][3]` son 30 filas de 3 notas. La d sería `new int[3][30]`.

**18.** Este fragmento imprime `72` y `90`, cada uno en una línea.

```java
int[] notas = {72, 35, 90, 48, 100, 61};
for (int i = 0; i < notas.length; i++) {
    if (notas[i] < 50) {
        continue;
    }
    if (notas[i] == 100) {
        break;
    }
    System.out.println(notas[i]);
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `continue` se salta las notas de menos de 50 (35 y 48), y `break` termina el bucle al llegar a 100: el 61, que va detrás, no se imprime.

**19.** En `static double media(int[] fila)`, `int[]` es lo que devuelve el método, y `double`, el tipo de su parámetro.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es al revés: delante del nombre va lo que devuelve, `double`, y entre paréntesis, el parámetro con su tipo, `int[] fila`.

**20.** Una clase `Principal` está en el paquete `dam` y se compila con `javac -d bin src/dam/*.java`. Desde la carpeta del proyecto, se ejecuta con `java -cp bin dam.Principal`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `javac -d bin` deja los `.class` en `bin`, dentro de una carpeta por paquete: `bin/dam/Principal.class`. `-cp bin` indica a `java` la carpeta de la que cuelga el paquete, y la clase se escribe con su **nombre completo**, con el paquete: `dam.Principal`, que `java` busca en `bin/dam/`. Con `java -cp bin Principal` saldría `ClassNotFoundException`.

**21.** Este fragmento imprime `117`.

```java
String linea = "Nombre12;61;40;77";
String[] campos = linea.split(";");
System.out.println(Integer.parseInt(campos[2]) + Integer.parseInt(campos[3]));
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `split(";")` parte la línea en cuatro campos; `campos[2]` es `"40"` y `campos[3]`, `"77"`. `Integer.parseInt` los convierte en números y se suman: 40 + 77. Sin convertirlos, `+` uniría los textos: `"4077"`.

**22.** `public static int buscarPosNombre(String[] nombres, String nombre)` devuelve la posición de `nombre` en `nombres`, sin distinguir mayúsculas de minúsculas, o `-1` si no está. Para probarlo, hay que probar también un nombre que no está en la lista.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un caso de prueba es una entrada y la salida que se espera. Hay que probar los casos que funcionan y los que no: un nombre que está, uno con otras mayúsculas, y uno que no está, que tiene que devolver `-1`.

**23.** La clase `Auxiliar`, del paquete `dam`, tiene los métodos `public static void print(String texto)` y `public static int getInt()`. Sin ningún `import`, una clase de otro paquete los puede llamar sin escribir `Auxiliar.` delante.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Para llamarlos sin escribir `Auxiliar.` delante hace falta `import static dam.Auxiliar.*;`. Sin ningún `import`, desde otro paquete hay que escribir el nombre completo: `dam.Auxiliar.print(…)`.

**24.** Este fragmento imprime `[Ana]`.

```java
String nombre = " Ana ";
nombre = nombre.trim();
System.out.println("[" + nombre + "]");
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `trim()` no cambia el texto: devuelve uno nuevo, sin los espacios. Aquí se guarda en `nombre`, así que se imprime sin espacios.

**25.** Un método `void` tiene que terminar siempre con `return;`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Un método `void` termina al llegar a su última línea. `return;`, sin valor, solo hace falta para terminarlo antes.

