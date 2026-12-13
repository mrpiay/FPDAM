# PROG · UD4 · Arrays y cadenas

Lo básico que hay que saber de la UD4. Cada apartado tiene la idea clave, lo que tienes que saber y, cuando hay conceptos que se confunden, una tabla para compararlos. Los ejemplos son, sobre todo, las notas de una clase en tres trimestres, como en los programas guiados de la unidad. Las preguntas para comprobar que lo entiendes están en el [cuestionario C4](C4.md).

Las expresiones regulares (regex) están en sus propios [apuntes](apuntes-expresiones-regulares.md).

---

## 1. Arrays

**En una frase:** un array guarda varios valores del mismo tipo, uno en cada posición, y su tamaño no cambia.

**Lo que tienes que saber**

- Se crea con su tamaño o con sus valores (`{42, 97, 33}`). Creado con su tamaño, un array de números empieza lleno de ceros (`new int[3]` es `{0, 0, 0}`), y uno de `String`, vacío (`null` en cada posición).
- Las posiciones van de **`0`** a **`length - 1`**. Salir de ahí da `ArrayIndexOutOfBoundsException`.
- `array.length` es su tamaño (sin paréntesis).
- Se recorre con un `for` (cuando hace falta la posición) o con un **for-each** (cuando solo hace falta el valor): `for (int nota : notas) { … }` da cada valor en `nota`, sin usar posiciones.
- **El for-each no cambia el array:** su variable es una copia de cada valor, así que asignarle algo (`nota = 0`) no cambia el array. Para cambiar las casillas se usa un `for` con índice: `notas[i] = 0`.
- Operaciones típicas: sumar, contar, buscar el **máximo** o el **mínimo** (empezando por el primero y comparando con el resto) y buscar la **posición** de un valor.
- Dos arrays en el mismo orden pueden ir emparejados: `nombres[i]` y `notas[i]` son del mismo estudiante.
- **Un array como parámetro:** el método recibe una copia de la **referencia**, que apunta al mismo array. Si el método cambia el contenido del array, el original cambia; con un `int` o un `String` no pasa ([UD3, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito)).

### Estático y dinámico: el array no crece

**En una frase:** un array es una estructura **estática**: su tamaño queda fijo al crearlo, y para tener uno más grande hay que copiarlo en otro.

**Lo que tienes que saber**

- Escribir fuera de sus posiciones no lo alarga: en un array de 10, `a[10] = …` lanza `ArrayIndexOutOfBoundsException` (`Index 10 out of bounds for length 10`).
- Para que «crezca», se crea otro: `a = Arrays.copyOf(a, a.length + 1);` devuelve un array nuevo con una posición más, con los valores del original y la nueva con el valor inicial (`0`, `false` o `null`), y se guarda en la misma variable. El original no cambia de tamaño.
- En una matriz, `Arrays.copyOf(m, m.length + 1)` añade una fila a `null`, sin casillas: hay que crearla con `new`.
- Una estructura **dinámica** crece y decrece mientras el programa se ejecuta, sin copiarla a mano. En Java, por ejemplo, `ArrayList`, que se estudia en la UD9.

| | Estática (array) | Dinámica (`ArrayList`, UD9) |
|---|---|---|
| Tamaño | Fijo desde que se crea | Cambia al añadir o quitar |
| Para añadir uno más | Copiarla en otra más grande | Se añade sin más |

En el programa guiado [Arrays: las ausencias de la semana](actividades/A41-arrays-ausencias.md#paso-6--el-array-no-crece), una estudiante se incorpora al grupo y los arrays se copian en otros más grandes.

---

## 2. Matrices (arrays de dos dimensiones)

**En una frase:** una matriz es un array de arrays: filas y columnas.

**Lo que tienes que saber**

- `int[][] notas = new int[25][3];` crea 25 filas de 3 columnas.
- `notas[i]` es una fila entera (las tres notas del estudiante `i`) y `notas[i][t]`, un valor.
- `notas.length` es el número de filas; `notas[0].length`, el de columnas.
- Recorrer una **fila**: se fija `i` y se mueve la columna. Recorrer una **columna** (un trimestre): se fija la columna y se mueve `i`.
- Para recorrerla entera, dos `for` anidados.

---

## 3. La clase `Arrays`

**En una frase:** `java.util.Arrays` trae las operaciones habituales con arrays ya hechas.

**Lo que tienes que saber**

| Método | Qué hace |
|---|---|
| `Arrays.toString(a)` | Lo muestra como texto: `[42, 97, 33]` |
| `Arrays.deepToString(m)` | Lo mismo con una matriz |
| `Arrays.sort(a)` | Lo ordena de menor a mayor (cambia el original) |
| `Arrays.binarySearch(a, v)` | Busca `v` en un array **ordenado**: su posición, o un número negativo si no está |
| `Arrays.copyOf(a, n)` | Una copia con los `n` primeros valores |
| `Arrays.fill(a, v)` | Pone `v` en todas las posiciones |
| `Arrays.equals(a, b)` | Compara el contenido de dos arrays |

- `a == b` con arrays no compara el contenido: compara si son el **mismo** array.

### Ordenar a mano: el método de la burbuja

**En una frase:** la burbuja recorre el array comparando cada elemento con el siguiente y los intercambia si están al revés; tras cada recorrido (una **pasada**), el mayor de los que quedan llega al final.

**Lo que tienes que saber**

- Con `n` elementos hacen falta como mucho `n - 1` pasadas. En cada pasada se compara una pareja menos, porque el final ya está ordenado: el `for` de dentro llega hasta `i < a.length - pasada`.
- Para **intercambiar** dos posiciones hace falta una variable auxiliar: `aux = a[i]; a[i] = a[i + 1]; a[i + 1] = aux;`. Sin ella, uno de los dos valores se pierde.
- Un método que recibe un array y lo ordena **cambia el original**, porque recibe una copia de la referencia al mismo array ([UD3, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito)). Para conservarlo, se ordena una copia (`Arrays.copyOf`).
- Hay otros métodos a mano, como el de **selección** (en cada pasada busca el menor de lo que queda y lo pone delante). Todos son lentos con muchos datos: en un programa, se ordena con `Arrays.sort`.
- Ordenar a mano sirve para entender el algoritmo y seguir su **traza**: cómo queda el array al acabar cada pasada.
- Ordenar es un proceso largo. Compensa cuando después se va a buscar muchas veces en el array, porque buscar en un array ordenado es mucho más rápido (apartado siguiente).

### Buscar: secuencial y binaria

**En una frase:** buscar es averiguar si un valor (la **clave de búsqueda**) está en el array y en qué posición; la búsqueda secuencial mira las posiciones una a una y sirve siempre; la binaria mira el centro y descarta la mitad, y solo funciona con el array ordenado.

**Lo que tienes que saber**

- **Secuencial:** es la que se usa con un array sin ordenar. Recorre el array hasta encontrar la clave o hasta que no quedan más posiciones. Con un `for` desde la posición 0: en cuanto encuentra el valor, `return i`; si acaba el bucle, `return -1`.
- **Binaria** (también llamada **dicotómica**): dos posiciones, `inicio` y `fin`, marcan dónde puede estar el valor. Se mira `medio = (inicio + fin) / 2`: si `a[medio]` es menor que el valor, `inicio = medio + 1`; si es mayor, `fin = medio - 1`. Se repite mientras `inicio <= fin`; si se cruzan, no está.
- La binaria **exige el array ordenado**: al descartar una mitad, supone que todo lo que hay a un lado es mayor (o menor). Con el array desordenado puede no encontrar un valor que sí está.
- `Arrays.binarySearch(a, v)` es la binaria ya hecha y supone que el array está ordenado. Si no encuentra el valor devuelve un número negativo, no siempre `-1`: si `pos` es ese número, `-pos - 1` es la posición donde habría que meter el valor para que el array siga ordenado. En `{2, 4, 5, 6, 9}`, buscar `3` devuelve `-2`, y `3` iría en la posición `1`.

| | Secuencial | Binaria |
|---|---|---|
| ¿Necesita el array ordenado? | No | Sí |
| Cómo avanza | De una en una | Mira el centro y descarta la mitad |
| Comparaciones en el peor caso con `n` datos | `n` (un millón con un millón) | Unas `log₂ n` (unas 20 con un millón) |
| En Java | Se escribe a mano | `Arrays.binarySearch` |

Libro: Paraninfo, *Programación* (edición 2021), cap. 5 «Tablas»: 5.7 «Operaciones con tablas: la clase Arrays» (p. 133), con `fill` en 5.7.2 «Inicialización» (p. 134), `toString` en 5.7.4 «Mostrar una tabla» (p. 136) y `sort` en 5.7.5 «Ordenación» (p. 138), donde se explica también cuándo compensa ordenar; 5.7.6 «Búsqueda»: búsqueda en una tabla no ordenada, o secuencial (pp. 139–140), búsqueda en una tabla ordenada, o dicotómica (p. 140), y `Arrays.binarySearch` (p. 141).

---

## 4. Cadenas (`String`)

**En una frase:** un `String` es un texto; sus métodos permiten partirlo, limpiarlo, compararlo y convertirlo.

**Lo que tienes que saber**

| Método | Qué hace | Ejemplo |
|---|---|---|
| `length()` | Número de caracteres | `"Ana".length()` → `3` |
| `charAt(i)` | El carácter de la posición `i` | `"Ana".charAt(0)` → `'A'` |
| `substring(a)` | El trozo desde `a` hasta el final | `"Nombre07".substring(6)` → `"07"` |
| `substring(a, b)` | El trozo de `a` a `b` (sin incluir `b`) | `"Nombre07".substring(0, 6)` → `"Nombre"` |
| `indexOf(t)` | La posición donde empieza `t`, o `-1` si no está | `"Nombre07".indexOf("07")` → `6` |
| `trim()` | Quita los espacios del principio y del final | `" Ana ".trim()` → `"Ana"` |
| `toUpperCase()` / `toLowerCase()` | A mayúsculas / minúsculas | |
| `equals` / `equalsIgnoreCase` | Comparar (con o sin distinguir mayúsculas) | |
| `contains(t)` | Si contiene el texto `t` | |
| `replace(a, b)` | Cambia cada `a` por `b` | `"7,5".replace(",", ".")` → `"7.5"` |
| `compareTo(t)` | Orden alfabético: negativo si va antes que `t`, `0` si son iguales, positivo si va después | `"Ana".compareTo("Brais")` → `-1` |
| `split(";")` | Lo parte en un array por el separador | `"Ana;7;8".split(";")` → `{"Ana","7","8"}` |
| `String.valueOf(x)` | Convierte un número (o cualquier otro valor) en texto | `String.valueOf(7.5)` → `"7.5"` |
| `String.format(…)` | Texto con formato: `%d` entero, `%02d` entero con dos cifras, `%.2f` dos decimales, `%s` texto; `%5d` ocupa 5 huecos alineado a la derecha y `%-10s`, 10 huecos alineado a la izquierda | `String.format("%.2f", 7.333)` → `"7.33"` |

- Los `String` **no cambian**: cada método devuelve un texto nuevo. `nombre.trim()` no cambia `nombre`; hay que guardar el resultado.
- Para convertir un texto en número: `Integer.parseInt`. Al revés, un número en texto: `String.valueOf(n)`, o sumarlo a un texto: `"" + n`.
- Los textos se comparan con **`equals`** (o `equalsIgnoreCase`), nunca con `==`, que compara si son el mismo objeto y no su contenido.
- `compareTo` compara los códigos de los caracteres: todas las mayúsculas van antes que las minúsculas (`"Zoe"` antes que `"ana"`) y las letras con tilde, después de todas. Para ordenar sin distinguir mayúsculas, se pasan los dos textos a minúsculas antes de comparar.

### La clase `Character`

**En una frase:** un texto se recorre carácter a carácter con `charAt(i)`, y la clase `Character` dice de qué tipo es cada carácter (`char`) y lo pasa a mayúscula o minúscula.

**Lo que tienes que saber**

- Recorrido: `for (int i = 0; i < texto.length(); i++) { char c = texto.charAt(i); … }`. Para recorrerlo al revés, desde `length() - 1` hasta `0`.
- Un `char` va entre comillas simples (`'A'`) y un `String`, entre dobles (`"A"`). `char + String` une los textos, pero `char + char` **suma sus códigos**: Java no opera con el carácter, sino con su número en Unicode (su *code point*), y `'H' + 'o'` es `72 + 111`, `183`.
- Para construir un texto nuevo, se empieza con `""` y se le van sumando caracteres: `resultado = resultado + c;`.

| Método | Qué hace | Ejemplo |
|---|---|---|
| `Character.isDigit(c)` | Si es un dígito | `Character.isDigit('7')` → `true` |
| `Character.isLetter(c)` | Si es una letra de cualquier alfabeto (también `ñ` y las vocales con tilde) | `Character.isLetter('?')` → `false` |
| `Character.isLetterOrDigit(c)` | Si es una letra o un dígito (un carácter **alfanumérico**) | `Character.isLetterOrDigit('%')` → `false` |
| `Character.isUpperCase(c)` / `isLowerCase(c)` | Si es una letra y está en mayúscula / en minúscula | `Character.isUpperCase('a')` → `false` |
| `Character.isWhitespace(c)` | Si es un carácter blanco: espacio, tabulador (`'\t'`), nueva línea (`'\n'`), retorno de carro (`'\r'`)… | `Character.isWhitespace('\t')` → `true` |
| `Character.toUpperCase(c)` / `toLowerCase(c)` | El carácter en mayúscula / minúscula; si no es una letra, el mismo carácter | `Character.toUpperCase('a')` → `'A'`; `Character.toUpperCase('3')` → `'3'` |

- Los `is…` (clasificar) devuelven `boolean` y van directos en un `if`; los `to…` (convertir) devuelven otro `char`. Todos son estáticos: se llaman con `Character.` delante.
- No hay que confundirlos con los de `String`: `texto.toUpperCase()` pasa a mayúsculas un texto entero, y `Character.toUpperCase(c)`, un solo carácter.

Libro: Síntesis, *Programación*, cap. 8 «Estructuras de almacenamiento: arrays y cadenas de caracteres»: 8.4.1 «Declaración, creación e inicialización» (p. 164), 8.4.2 «Operaciones» (cuadro 8.1, p. 165) y 8.4.3 «Conversiones» (p. 167), para los métodos de `String`. Paraninfo, *Programación* (edición 2021), cap. 6 «Cadenas de caracteres»: 6.1 «Tipo primitivo char» (pp. 162–166), con 6.1.4 «Aritmética de caracteres» (pp. 165–166); 6.2 «Clase Character» (pp. 166–169), con 6.2.1 «Clasificación de caracteres» (pp. 167–168) y 6.2.2 «Conversión» (pp. 168–169); y 6.3 «Clase String» (p. 169), para la diferencia entre `'a'` y `"a"`.

---

## 5. Datos en formato CSV

**En una frase:** un CSV (*Comma-Separated Values*, valores separados por comas) es texto con un registro por línea y los campos separados por `;` o `,`; para usarlo, cada línea se parte en campos.

**Lo que tienes que saber**

- Un **CSV** tiene una línea de cabecera y una línea por registro, con los campos separados por `;` o `,`.
- Para cargarlo en arrays: saltar la cabecera, partir cada línea con `split`, limpiar con `trim` y convertir los números con `parseInt`.
- **Datos al azar:** `new Random(semilla)` crea un generador y `nextInt(101)` da un entero de 0 a 100. Con la misma semilla salen siempre los mismos números, en cualquier ordenador.
- En el programa guiado [Cadenas y caracteres](actividades/A43-cadenas-y-caracteres.md#paso-6--una-línea-csv-partir-con--y-notas-al-azar), las líneas se montan con notas al azar: no hay archivo. Leer y escribir archivos se ve en la UD8.
