# PROG · Modelo de examen del P2

Las soluciones, con su explicación: [soluciones del modelo de examen del P2](modelo-P2-solucion.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan. La letra de cada pareja se escribe en la línea de debajo de la tabla.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Las preguntas de código son fragmentos cortos de Java que se leen; no hay que escribir nada. Los fragmentos que usan `Arrays`, `Pattern` o `Matcher` llevan sus `import`, aunque no se muestren.

---

**1.** Con este método, `lineaValida("Noa;11;60;100")` devuelve `true`.

```java
static boolean lineaValida(String linea) {
    return linea.matches("[A-Z][a-z]+;\\d{1,3};\\d{1,3};\\d{1,3}");
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**2.** Con `Random azar = new Random(2627);`, `azar.nextInt(51)` da un entero de 0 a 50.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** `"  nombre07 ".equalsIgnoreCase("Nombre07")` da `false`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**4.** Un `do-while` ejecuta su bloque al menos una vez, aunque la condición sea falsa desde el principio.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**6.** Este fragmento compila y escribe `5`.

```java
// en la clase Auxiliar:
public static void print(String texto) {
    System.out.println(texto);
}
// en el main de Principal:
print(5);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**7.** `"Nombre7".matches("Nombre\\d{2}")` da `true`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**8.** Une cada instrucción con lo que hace.

| | Instrucción | | Qué hace |
|---|---|---|---|
| 1 | `break` | a | Pasa a la siguiente vuelta del bucle, sin hacer lo que queda de la actual |
| 2 | `continue` | b | Termina el bucle (o el `switch`) en ese momento |
| 3 | `return` | c | Vuelve a empezar el bucle desde la primera vuelta |
| 4 | `while (true)` | d | Repite siempre: solo se sale con `break` o `return` |
| | | e | Sale del método; si devuelve algo, con su valor |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**9.** Dos programas que crean `Random azar = new Random(2627);` obtienen con `azar.nextInt(101)` los mismos números, en el mismo orden.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** Una variable declarada dentro de un método se puede usar desde otro método de la misma clase.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**11.** Une cada expresión con su valor.

| | Expresión | | Valor |
|---|---|---|---|
| 1 | `String.format("Nombre%02d", 3)` | a | `41;9` |
| 2 | `String.format("Nombre%d", 3)` | b | `Nombre025` |
| 3 | `String.format("%d;%d", 41, 9)` | c | `Nombre03` |
| 4 | `String.format("Nombre%02d", 25)` | d | `Nombre25` |
| | | e | `Nombre3` |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**13.** Este fragmento imprime `10`.

```java
int suma = 0;
for (int i = 1; i <= 4; i++) {
    suma += i;
}
System.out.println(suma);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**15.** Este fragmento imprime `Tengo ## gatos y # peces`.

```java
String texto = "Tengo 12 gatos y 3 peces";
System.out.println(texto.replaceAll("\\d+", "#"));
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**16.** `javac` traduce el bytecode (`.class`) a código fuente (`.java`), y `java` ejecuta el código fuente.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**17.** Une cada declaración con lo que crea.

| | Declaración | | Qué crea |
|---|---|---|---|
| 1 | `int[][] notas = new int[30][3];` | a | Una tabla de 12 filas y 5 columnas de valores `true` o `false` |
| 2 | `boolean[][] ausencias = new boolean[12][5];` | b | Un array de 30 textos |
| 3 | `int[] notas = new int[5];` | c | Una tabla de 30 filas y 3 columnas de enteros |
| 4 | `String[] nombres = new String[30];` | d | Una tabla de 3 filas y 30 columnas de enteros |
| | | e | Un array de 5 enteros |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**19.** En `static double media(int[] fila)`, `int[]` es lo que devuelve el método, y `double`, el tipo de su parámetro.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**20.** Una clase `Principal` está en el paquete `dam` y se compila con `javac -d bin src/dam/*.java`. Desde la carpeta del proyecto, se ejecuta con `java -cp bin dam.Principal`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**21.** Este fragmento imprime `117`.

```java
String linea = "Nombre12;61;40;77";
String[] campos = linea.split(";");
System.out.println(Integer.parseInt(campos[2]) + Integer.parseInt(campos[3]));
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**22.** `public static int buscarPosNombre(String[] nombres, String nombre)` devuelve la posición de `nombre` en `nombres`, sin distinguir mayúsculas de minúsculas, o `-1` si no está. Para probarlo, hay que probar también un nombre que no está en la lista.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**23.** La clase `Auxiliar`, del paquete `dam`, tiene los métodos `public static void print(String texto)` y `public static int getInt()`. Sin ningún `import`, una clase de otro paquete los puede llamar sin escribir `Auxiliar.` delante.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**24.** Este fragmento imprime `[Ana]`.

```java
String nombre = " Ana ";
nombre = nombre.trim();
System.out.println("[" + nombre + "]");
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**25.** Un método `void` tiene que terminar siempre con `return;`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
