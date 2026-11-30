# PROG · Cuestionario C4 · soluciones

Las salidas son las reales: las que da Java al compilar y ejecutar cada cambio sobre el proyecto terminado de cada programa, y cada fragmento de las cuestiones sobre los apuntes.

## Cuestiones sobre los programas

### Matrices

**1.** Activa la segunda fórmula del relleno, `tabla[fila][col] = 2 - fila;`: quita el `//` de esa línea y ponlo delante de la tercera. Antes de ejecutar, piensa qué tienen que dar las cuatro sumas. Compila, ejecuta y copia lo que sale. Explica de qué casillas sale cada uno de los cuatro números de las sumas.

**Respuesta.**

```
[2, 2]
[1, 1]
[0, 0]
4
4
3
6
```

Cada casilla vale `2 - fila`: la fila 0 vale 2, la 1 vale 1 y la 2 vale 0. Los dos primeros números son la primera fila, `tabla[0]`, sumada de dos formas (con el `for` mejorado y con índice): 2 + 2 = 4. El tercero es la segunda columna, `tabla[fila][1]` con `fila` de 0 a 2: 2 + 1 + 0 = 3. El último es la tabla entera: 4 + 2 + 0 = 6 ([apuntes, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)).

**2.** Con el programa como estaba, cambia el tamaño de la tabla, `new int[3][2]`, primero por `new int[4][2]` y después por `new int[2][2]`. Compila y ejecuta con cada uno, y copia lo que sale. ¿Por qué con 4 filas la última sale `[0, 0]`? ¿Por qué con 2 filas el programa se rompe? ¿Qué cambio en los dos `for` del relleno haría que funcionara con cualquier tamaño?

**Respuesta.** Con `new int[4][2]`:

```
[0, 1]
[2, 3]
[4, 5]
[0, 0]
1
1
9
15
```

Con `new int[2][2]`:

```
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index 2 out of bounds for length 2
	at matrices.Principal.repasoMatrices(Principal.java:17)
	at matrices.Principal.main(Principal.java:54)
```

Los `for` del relleno tienen los límites escritos a mano: `fila <= 2` y `col <= 1`. Con 4 filas, rellenan solo las filas 0 a 2, y la fila 3 se queda como al crearla, con ceros. Las sumas no cambian porque esa fila suma 0. La impresión y las sumas sí recorren la fila nueva, porque usan el *for-each* o `tabla.length`. Con 2 filas, las posiciones válidas son 0 y 1, pero el `for` llega a `fila = 2`: `tabla[2]` no existe y se lanza `ArrayIndexOutOfBoundsException` en la línea 17, la de la asignación. Con `fila < tabla.length` y `col < tabla[0].length`, los bucles se ajustan solos al tamaño ([apuntes, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays) y [apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)).

### Arrays: las ausencias

**3.** Añade estos dos métodos a `Operaciones`, encima del `main`:

```java
    // Pone true en todas las casillas de la fila que recibe
    static void marcarTodos(boolean[] fila) {
        for (int d = 0; d < fila.length; d++) {
            fila[d] = true;
        }
    }

    // Lo mismo, con un for-each
    static void marcarTodosMal(boolean[] fila) {
        for (boolean falta : fila) {
            falta = true;
        }
    }
```

y cambia el `main` por esto:

```java
        marcarTodos(Datos.ausencias[buscarEstudiante("Lucas")]);
        marcarTodosMal(Datos.ausencias[buscarEstudiante("Noa")]);
        imprimirAusentes("L");
        imprimirAusentes("V");
```

Copia lo que sale por pantalla. ¿Qué recibe `marcarTodos`: una fila o una columna de la matriz, y cuántas casillas tiene? ¿Por qué cambia `Datos.ausencias`, si `marcarTodos` no devuelve nada? ¿Por qué Noa no sale, si `marcarTodosMal` también recorre su fila?

**Respuesta.**

```
Ausentes el L:
  Lucas
Ausentes el V:
  Lucas
```

`buscarEstudiante("Lucas")` da 7, y `Datos.ausencias[7]` es una **fila**: el array de 5 `boolean` de Lucas, uno por día. Un array se pasa como una copia de la **referencia**: `fila` apunta al mismo array que `Datos.ausencias[7]`, así que `fila[d] = true` cambia la matriz de `Datos` sin devolver nada. Lucas sale el lunes y el viernes, y saldría cualquier día. En `marcarTodosMal`, el *for-each* copia cada valor en la variable `falta`: `falta = true` cambia esa variable, no la casilla del array. La fila de Noa se queda toda a `false`. Para cambiar las casillas hace falta la posición: un `for` con índice ([apuntes, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays) y [apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)).

**4.** En `ponerAusencia`, quita el `if` que comprueba las posiciones:

```java
        if (e == -1 || d == -1) {
            return false;
        }
```

Compila, ejecuta y copia lo que sale. ¿Por qué el programa se rompe justo en `ponerAusencia("Pepe", "L")`? ¿Qué significa `Index -1`?

**Respuesta.**

```
Brais está en la posición 1
noa está en la posición 8
Pepe está en la posición -1
X es el día 2
S es el día -1
true
true
true
Exception in thread "main" java.lang.ArrayIndexOutOfBoundsException: Index -1 out of bounds for length 10
	at ausencias.Operaciones.ponerAusencia(Operaciones.java:32)
	at ausencias.Operaciones.main(Operaciones.java:70)
```

Las tres primeras ausencias son de estudiantes y días que existen. Con `Pepe`, `buscarEstudiante` devuelve `-1`, que significa «no está», y sin el `if` ese `-1` se usa como posición: `Datos.ausencias[-1][0]`. Las posiciones van de 0 a `length - 1` (aquí, de 0 a 9, porque hay 10 estudiantes), así que se lanza `ArrayIndexOutOfBoundsException`. El `-1` sirve para avisar, pero quien lo recibe tiene que comprobarlo antes de usarlo ([apuntes, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays)).

### Cadenas y caracteres

**5.** Cambia el `main` por esto:

```java
        System.out.println(contarVocales("Murciélago"));
        System.out.println(contarMayusculas("IES de Vigo"));
        System.out.println(iniciales("Instituto de Educación Secundaria"));
        System.out.println(capitalizar("aNA   gARCÍA"));
        System.out.println(esPalindromo("Roma, amor"));
        System.out.println("Ana".compareTo("ana"));
        System.out.println(ordenAlfabetico("Álvaro", "Brais"));
```

Copia lo que sale por pantalla. ¿Por qué `"Ana".compareTo("ana")` da un número negativo? ¿Por qué `ordenAlfabetico` pone a Brais antes que a Álvaro, si pasa los dos a minúsculas?

**Respuesta.**

```
5
4
IES
Ana García
true
-32
Brais va antes que Álvaro
```

- `Murciélago` tiene 5 vocales (`u`, `i`, `é`, `a`, `o`): `contarVocales` también busca las que llevan tilde.
- `IES de Vigo` tiene 4 mayúsculas: `I`, `E`, `S` y `V`.
- `iniciales` salta `de`, que tiene dos letras.
- `capitalizar` deja un solo espacio y pone cada palabra con la primera en mayúscula y el resto en minúsculas.
- `Roma, amor`, solo con sus letras y en minúsculas, es `romaamor`, que al revés es igual.

`compareTo` compara los códigos de los caracteres: la `A` es 65 y la `a`, 97, y 65 − 97 = −32. Todas las mayúsculas van antes que las minúsculas. Al pasar los dos a minúsculas, `ordenAlfabetico` compara `álvaro` con `brais`: la `á` tiene un código (225) mayor que el de cualquier letra sin tilde, y las letras con tilde van después de todas ([apuntes, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string) y [«La clase `Character`»](../UD4-arrays-cadenas-y-regex/apuntes.md#la-clase-character)).

**6.** En `contarPalabras`, quita el `if` que mira la longitud, para que cuente todos los trozos:

```java
        for (String parte : partes) {
            cuantas++;
        }
```

y cambia el `main` por esto:

```java
        System.out.println(contarPalabras("uno dos tres"));
        System.out.println(contarPalabras("uno  dos   tres"));
        System.out.println(contarPalabras("  uno dos tres  "));
        System.out.println(contarPalabras("   "));
```

Copia lo que sale por pantalla. ¿Qué trozos da `split(" ")` con `"uno  dos   tres"`? ¿Por qué la tercera sí da 3? ¿Por qué un texto de solo espacios da 1?

**Respuesta.**

```
3
6
3
1
```

`split(" ")` parte por **cada** espacio: entre dos espacios seguidos queda un trozo vacío. Con `"uno  dos   tres"` salen seis trozos: `"uno"`, `""`, `"dos"`, `""`, `""` y `"tres"`; sin el `if`, los vacíos también se cuentan. La tercera da 3 porque `trim()` quita antes los espacios del principio y del final, y entre las palabras hay uno solo. Con `"   "`, `trim()` deja un texto vacío, `""`, y `split` de un texto vacío devuelve un array con un trozo, el propio `""`: se cuenta 1. Por eso el programa original solo cuenta los trozos con `length() > 0` ([apuntes, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string)).

### Ordenar y buscar

**7.** Cambia el `main` por esto:

```java
        int[] a = {9, 4, 7, 1, 5};
        ordenarBurbuja(a);
        System.out.println("El 7 está en la posición " + buscarBinaria(a, 7));
        System.out.println("El 6 está en la posición " + buscarBinaria(a, 6));
        System.out.println(Arrays.binarySearch(a, 6));
```

Copia lo que sale por pantalla. ¿Por qué la pasada 4 no cambia nada? ¿Por qué la búsqueda del 6 termina después de mirar el 7, sin mirar las demás posiciones?

**Respuesta.**

```
Pasada 1: [4, 7, 1, 5, 9]
Pasada 2: [4, 1, 5, 7, 9]
Pasada 3: [1, 4, 5, 7, 9]
Pasada 4: [1, 4, 5, 7, 9]
  inicio=0 fin=4 medio=2 a[medio]=5
  inicio=3 fin=4 medio=3 a[medio]=7
El 7 está en la posición 3
  inicio=0 fin=4 medio=2 a[medio]=5
  inicio=3 fin=4 medio=3 a[medio]=7
El 6 está en la posición -1
-4
```

Con 5 datos, la burbuja da siempre 4 pasadas (`n - 1`). Después de la pasada 3 el array ya está ordenado, así que en la 4 ninguna pareja está al revés y no hay intercambios. `ordenarBurbuja` cambia el array del `main`, porque recibe una copia de la referencia al mismo array: por eso la búsqueda binaria trabaja ya con el array ordenado. Para el 6: el centro es 5, menor que 6, así que `inicio = 3`; el nuevo centro es 7, mayor que 6, así que `fin = 2`. Ahora `inicio` (3) es mayor que `fin` (2): ya no queda ninguna posición donde pueda estar, y devuelve `-1`. `Arrays.binarySearch` también da un negativo si no lo encuentra, pero no siempre `-1` ([apuntes, «Buscar: secuencial y binaria»](../UD4-arrays-cadenas-y-regex/apuntes.md#buscar-secuencial-y-binaria)).

**8.** En `ordenarBurbuja`, quita la variable auxiliar: cambia las tres líneas del intercambio

```java
                    int aux = a[i];
                    a[i] = a[i + 1];
                    a[i + 1] = aux;
```

por estas dos:

```java
                    a[i] = a[i + 1];
                    a[i + 1] = a[i];
```

y cambia el `main` por esto:

```java
        int[] a = {3, 1, 2};
        ordenarBurbuja(a);
```

Copia lo que sale por pantalla. ¿Dónde está el 3?

**Respuesta.**

```
Pasada 1: [1, 1, 2]
Pasada 2: [1, 1, 2]
```

El 3 se ha perdido. Al comparar `a[0]` (3) con `a[1]` (1), la primera línea copia el 1 en `a[0]`, y el 3 desaparece; la segunda copia en `a[1]` lo que ahora hay en `a[0]`, que es otra vez el 1. Para intercambiar dos posiciones hace falta guardar antes uno de los valores en una variable auxiliar ([apuntes, «Ordenar a mano: el método de la burbuja»](../UD4-arrays-cadenas-y-regex/apuntes.md#ordenar-a-mano-el-método-de-la-burbuja)).

### Expresiones regulares

**9.** En las dos primeras líneas del paso 2, cambia `"\\s+"` por `"\\s"` (sin el `+`). Compila, ejecuta y copia las tres líneas del paso 2. ¿Por qué la primera sale igual y la segunda no?

**Respuesta.**

```
[15001]
[uno   dos  tres]
Nombre##
```

`\s` encaja con **un** espacio y `\s+`, con un grupo de espacios seguidos. En la primera línea da igual: cada espacio se cambia por nada, uno a uno, y no queda ninguno. En la segunda, cada espacio se cambia por otro espacio, así que el texto queda igual, con los tres y los dos espacios; con `\s+`, cada **grupo** se cambia por un solo espacio ([apuntes de expresiones regulares, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).

**10.** En el paso 3, comprueba el texto **antes** de limpiarlo: cambia `limpio.matches("\\d{5}")` por `e.matches("\\d{5}")`. Compila, ejecuta y copia las tres líneas del paso 3. ¿Por qué ahora ninguno es un código postal?

**Respuesta.**

```
[ 15001 ] → [15001] es código postal: false
[15 001] → [15001] es código postal: false
[15 0 01x] → [15001x] es código postal: false
```

`matches` comprueba el texto **entero**, y `e` todavía tiene los espacios: `" 15001 "` no son 5 cifras, son 5 cifras y dos espacios. `limpio` sí está bien, pero ya no es lo que se comprueba. Por eso se limpia primero y se comprueba después, sobre lo limpio ([apuntes de expresiones regulares, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe)).

## Cuestiones sobre los apuntes

**11.** ¿Por qué la línea `nombre.trim();`, sola, no quita los espacios de `nombre`? ¿Cómo se escribe para que sí lo haga?

**Respuesta.** *([apuntes, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string))* Porque los `String` no cambian: `trim()` devuelve un texto nuevo, que se pierde si no se guarda. Se escribe `nombre = nombre.trim();`.

**12.** ¿Qué es el formato CSV (*Comma-Separated Values*)? ¿Qué pasos hay para cargar sus líneas en arrays?

**Respuesta.** *([apuntes, apartado 5](../UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv))* Texto con una línea de cabecera y una línea por registro, con los campos separados por `;` o `,`. Para cargarlo: saltar la cabecera, partir cada línea con `split`, limpiar con `trim` y convertir los números con `parseInt`.

**13.** Escribe, como se escribirían en Java, los patrones de: un código postal (5 cifras), un DNI (documento nacional de identidad: 8 cifras y una letra mayúscula), una hora como `09:45` y una matrícula de coche como `1234BCD` (4 cifras y 3 letras mayúsculas).

**Respuesta.** *([apuntes de expresiones regulares, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica))* Código postal: `"\\d{5}"`. DNI: `"\\d{8}[A-Z]"`. Hora: `"\\d{2}:\\d{2}"`. Matrícula: `"\\d{4}[A-Z]{3}"`.

**14.** ¿Cuáles de estos textos encajan con `"\\d{2,3}[a-z]+"` usando `matches`, y por qué los demás no? `"12a"`, `"1a"`, `"123abc"`, `"1234a"`, `"12A"`.

**Respuesta.** *([apuntes de expresiones regulares, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica))* Encajan `"12a"` y `"123abc"`: de 2 a 3 dígitos y después una o más minúsculas. No encajan `"1a"` (solo un dígito), `"1234a"` (tras tres dígitos queda `4a`, que no son minúsculas: `matches` exige que encaje el texto entero) ni `"12A"` (la `A` es mayúscula y `[a-z]` solo admite minúsculas).

**15.** ¿Qué diferencia hay entre `texto.matches(regex)` y `texto.replaceAll(regex, nuevo)`? ¿Qué muestra este código?

```java
String texto = "Tengo 3 gatos y 12 peces";
System.out.println(texto.matches("\\d+"));
System.out.println(texto.replaceAll("\\d+", "N"));
```

**Respuesta.** *([apuntes de expresiones regulares, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular))* `matches` dice si el texto **entero** encaja con el patrón (`true` o `false`); `replaceAll` busca **cada trozo** que encaja y devuelve un texto nuevo con esos trozos cambiados. El código muestra:

```
false
Tengo N gatos y N peces
```

El texto entero no son solo cifras, así que `matches` da `false`. `\d+` encaja con `3` y con `12` (una o más cifras seguidas), y cada uno se cambia por una `N`.

**16.** ¿Qué devuelve cada una de estas expresiones? `"Ana ; 7 ;8".split("\\s*;\\s*")` y `"Nombre07".replaceAll("\\d", "#")`.

**Respuesta.** *([apuntes de expresiones regulares, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular))* `{"Ana", "7", "8"}`: parte por el punto y coma con los espacios que tenga alrededor (`\s*`, cero o más espacios). `"Nombre##"`: cambia cada dígito por `#`.
