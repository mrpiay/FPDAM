# PROG · Más proyectos · Expresiones regulares en «CSV notas»

**Para descargar:** el [proyecto terminado](02-csv-notas-regex.zip), con la carpeta `csv-notas` tal como queda al final del paso 3, para compararlo con el propio al terminar. `Auxiliar` trae también el ejercicio de tablas del «Hazlo tú» de [CSV notas](01-csv-notas.md#hazlo-tú). No trae la carpeta `bin`: la crea `javac` al compilar. Para no pisar el propio, se descomprime aparte: `unzip /mnt/c/Users/<tu-usuario>/Downloads/02-csv-notas-regex.zip -d ~/dam/prog/terminado-regex`.

## Introducción

Está fuera del plan de la evaluación y no se califica: es para practicar más. Se puede hacer al terminar la semana 11 del plan, con las expresiones regulares ya vistas.

Esta guía parte del proyecto **`csv-notas`** terminado en [CSV notas](01-csv-notas.md), y le añade dos usos de las **expresiones regulares**:

- **Comprobar los datos antes de usarlos:** cada línea del CSV (*Comma-Separated Values*, valores separados por comas) se comprueba con `matches` antes de cargarla. Si alguna está mal, el programa dice cuál y no sigue, en lugar de romperse con `NumberFormatException`.
- **Limpiar lo que se escribe:** las opciones 1 y 2 del menú entienden un nombre aunque se escriba de otra forma («nombre 7», «NOMBRE07», « Nombre07 »), con `replaceAll`, `toLowerCase` y `matches`.

La teoría está en los [apuntes de expresiones regulares](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md); el programa guiado [Expresiones regulares](../1a-evaluacion/UD4-arrays-cadenas-y-regex/actividades/A45-expresiones-regulares.md) practica los mismos métodos con textos sueltos.

### El flujo

Las dos partes siguen el orden del programa de expresiones regulares: primero se limpia (si hace falta), después se comprueba con `matches` y solo entonces se usa el dato.

```
lineas ──► lineaValida (matches) ──► todas válidas ──► cargarNombres y cargarNotas ──► menú
                                 └─► alguna mala   ──► aviso y fin, sin cargar nada

"nombre 7" ──► replaceAll + toLowerCase ──► "nombre7" ──► matches ──► "Nombre07" ──► buscarPosNombre
                                                                  └─► ""  ──► aviso, sin buscar
```

| Archivo | Qué se toca | Paso |
|---|---|---|
| `src/dam/notas/Notas.java` | Dos métodos nuevos: `lineaValida` y `normalizarNombre` | 2 y 3 |
| `src/dam/Principal.java` | En `actividad()`, comprobar las líneas; en las opciones 1 y 2, limpiar el nombre | 2 y 3 |

**En Java, la barra de las expresiones regulares se escribe dos veces:** `\d` se escribe `"\\d"` ([apuntes de expresiones regulares, apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).

Se compila y se ejecuta en la terminal de **Ubuntu**, como siempre, desde la carpeta `csv-notas`, y el código se escribe en **VS Code**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Partir del proyecto terminado

**Qué se consigue.** El proyecto `~/dam/prog/csv-notas`, terminado hasta el paso 10 de [CSV notas](01-csv-notas.md), compilado y funcionando.

**Lo que hay que saber.**

- Esta guía añade código a ese proyecto: no se empieza otro. Lo que hay que tener claro antes es dónde se cargan las líneas (`actividad()`, en `Principal`) y dónde se pide el nombre (`opcionEstaEnLaLista` y `opcionNotasDeUnEstudiante`).
- Una expresión regular es un **patrón** que describe cómo tiene que ser un texto; `matches` dice si el texto **entero** encaja con él ([apuntes de expresiones regulares, apartado 1](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular)).
- Si el propio proyecto no está terminado o no funciona, se puede partir del terminado de CSV notas, [`01-csv-notas.zip`](01-csv-notas.zip), que también se descomprime en una carpeta `csv-notas`.

**Qué hay que hacer.**

1. Con el propio proyecto, en la terminal de Ubuntu:

   ```bash
   cd ~/dam/prog/csv-notas
   code .
   ```

   Para partir del terminado, en su lugar, descarga [`01-csv-notas.zip`](01-csv-notas.zip) y, si ya hay una carpeta `csv-notas`, cámbiale antes el nombre:

   ```bash
   cd ~/dam/prog
   mv csv-notas csv-notas-anterior
   unzip /mnt/c/Users/<tu-usuario>/Downloads/01-csv-notas.zip
   cd ~/dam/prog/csv-notas
   code .
   ```

   `<tu-usuario>` es el nombre de tu usuario de Windows, el de tu carpeta en `C:\Users`, sin `<` ni `>`.

2. En la terminal de VS Code (**Ctrl+ñ**), compila y ejecuta:

   ```bash
   javac -d bin src/dam/*.java src/dam/notas/*.java
   java -cp bin dam.Principal
   ```

**Comprueba que…** sale el menú:

```
=== CSV notas ===
Estudiantes: 25

1. ¿Está en la lista?
2. Notas de un estudiante
3. Mejor de un trimestre
4. Mejores de cada trimestre y del curso
5. Aprobados de un trimestre
0. Salir
Opción:
```

y que pasa la [lista final de comprobaciones](01-csv-notas.md#lista-final-de-comprobaciones) de CSV notas.

**Si falla…** con `mv: cannot stat 'csv-notas'`, no había carpeta `csv-notas` que renombrar: se sigue con el `unzip`.

---

## Paso 2 · Comprobar las líneas del CSV antes de cargarlas

**Qué se consigue.** Que el programa compruebe que cada línea del CSV tiene la forma `NombreNN;nota;nota;nota` y, si alguna no la tiene, avise y no siga, en lugar de romperse.

**Lo que hay que saber.**

- `matches` devuelve `true` si **toda** la línea encaja con el patrón ([apuntes de expresiones regulares, apartado 1](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular)).
- El patrón se lee así: «Nombre», dos dígitos, punto y coma, y tres veces de 1 a 3 dígitos separados por punto y coma. `\d` es un dígito, `{2}` repite lo de delante dos veces y `{1,3}`, de una a tres ([apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- Si una línea trae `8a` en lugar de una nota, `Integer.parseInt` lanza `NumberFormatException` al cargarla. Comprobando antes, el programa puede decir qué línea está mal ([apartado 4](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe)).
- El bucle empieza en `i = 1` para saltarse la cabecera, como en `cargarNombres`.
- `return` termina `actividad()` sin cargar nada: así no llega a `Integer.parseInt` con una nota que no es un número.

**Qué hay que hacer.**

En `Notas.java`, al final de la clase (antes de la última `}`), añade:

```java
    // ¿La línea tiene la forma «NombreNN;nota;nota;nota»?
    public static boolean lineaValida(String linea) {
        return linea.matches("Nombre\\d{2};\\d{1,3};\\d{1,3};\\d{1,3}");
    }
```

En `Principal.java`, en `actividad()`, justo debajo de `String[] lineas = generarLineas(25, 2627);`, añade:

```java
        // Comprobar las líneas antes de cargarlas
        int malas = 0;
        for (int i = 1; i < lineas.length; i++) {
            if (!lineaValida(lineas[i])) {
                print("Línea no válida: " + lineas[i]);
                malas++;
            }
        }
        if (malas > 0) {
            print("Líneas no válidas: " + malas + ". Corrige el CSV antes de seguir");
            return;
        }
```

**Comprueba que…**

- el programa funciona como antes: sale el menú, porque las 25 líneas generadas son válidas;
- si se estropea a propósito una línea, añadiendo debajo de `generarLineas` la línea `lineas[3] = "Nombre03;8a;50;20";`, sale esto y el programa termina sin romperse:

  ```
  === CSV notas ===
  Línea no válida: Nombre03;8a;50;20
  Líneas no válidas: 1. Corrige el CSV antes de seguir
  ```

  Después, **se borra esa línea de prueba**.

**Si falla…**

- *`illegal escape character`*: se ha escrito `\d` con una sola barra. En Java va `\\d`.
- *Todas las líneas salen como no válidas*: se revisa el patrón carácter a carácter. Un espacio de más, o `nombre` con minúscula, hace que no encaje ninguna.

---

## Paso 3 · Entender el nombre aunque se escriba de otra forma

**Qué se consigue.** Que las opciones 1 y 2 del menú encuentren el nombre aunque se escriba «nombre 7», «NOMBRE07» o « Nombre07 », y que avisen si lo escrito no tiene la forma de un nombre.

**Lo que hay que saber.**

- `replaceAll("\\s+", "")` quita **todos** los espacios, también los de en medio; `trim` solo quita los de los extremos. `toLowerCase()` lo pasa a minúsculas ([apuntes de expresiones regulares, apartado 4](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe)).
- `matches("nombre\\d{1,2}")`: «nombre» seguido de uno o dos dígitos ([apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- `substring(6)` son las cifras que van detrás de «nombre» (6 letras), y `String.format("Nombre%02d", numero)` lo vuelve a escribir como en la lista, con dos cifras: 7 → `Nombre07` ([apuntes de la UD4, apartado 4](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string)).
- El orden importa: primero se limpia, después se comprueba, y solo si encaja se usa `substring`. Con `Pepe`, `substring(6)` se saldría del texto.
- Si lo escrito no es un nombre, el método devuelve `""` y la opción avisa y termina con `return`, sin buscar.

**Qué hay que hacer.**

En `Notas.java`, debajo de `lineaValida`, añade:

```java
    // «nombre 7», «NOMBRE07»… se escriben como «Nombre07»;
    // si lo escrito no tiene la forma de un nombre, devuelve "".
    public static String normalizarNombre(String texto) {
        String limpio = texto.replaceAll("\\s+", "").toLowerCase();
        if (!limpio.matches("nombre\\d{1,2}")) {
            return "";
        }
        int numero = Integer.parseInt(limpio.substring(6));
        return String.format("Nombre%02d", numero);
    }
```

En `Principal.java`, en **los dos** métodos que piden un nombre, `opcionEstaEnLaLista` y `opcionNotasDeUnEstudiante`, cambia la línea `String nombre = getString();` por estas:

```java
        String nombre = normalizarNombre(getString());
        if (nombre.isEmpty()) {
            print("Escribe un nombre como Nombre07");
            return;
        }
```

**Comprueba que…**

| Opción | Se escribe | Sale |
|---|---|---|
| 1 | `nombre 7` | `Nombre07 está en la posición 6` |
| 1 | ` NOMBRE07 ` | `Nombre07 está en la posición 6` |
| 2 | `Nombre 7` | `Nombre07:[25, 24, 95] media 48.0` |
| 1 | `Pepe` | `Escribe un nombre como Nombre07` |
| 1 | `nombre 99` | `Nombre99 no está en la lista` |

`nombre 99` tiene la forma de un nombre, así que se busca; pero en la lista solo hay 25.

**Si falla…**

- *Con «nombre 7» sale «no está en la lista»*: no se ha cambiado la línea de `getString()` en esa opción, o `normalizarNombre` no pasa a minúsculas antes de `matches`.
- *`StringIndexOutOfBoundsException`*: el `substring(6)` está antes de comprobar el patrón con `matches`. El `if` va primero.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `error: illegal escape character` | En el patrón de Java, la barra va doble: `"\\d"`, no `"\d"` (pasos 2 y 3) |
| `cannot find symbol` en `lineaValida` o `normalizarNombre` | El método no está en `Notas`, no es `public static`, o no se ha compilado `src/dam/notas/*.java` |
| Todas las líneas salen como no válidas | El patrón no coincide con las líneas: un espacio de más o `nombre` en minúscula (paso 2) |
| El programa sigue y se rompe con una línea mala | Falta el `return` dentro de `if (malas > 0)` (paso 2) |
| Con «nombre 7» dice que no está | Esa opción todavía usa `getString()` sin `normalizarNombre` (paso 3) |
| `StringIndexOutOfBoundsException` con un texto que no es un nombre | `substring(6)` va después del `if` con `matches` (paso 3) |
| Las tildes salen mal en la terminal de Windows («L�nea no v�lida») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin dam.Principal`; en la terminal de Ubuntu salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| «CSV notas» está terminado hasta el paso 10 y cumple su lista final (paso 1) |  |
| Con las líneas generadas, el programa funciona como antes (paso 2) |  |
| Con una línea estropeada, avisa de cuál es y termina sin romperse (paso 2) |  |
| Las opciones 1 y 2 entienden «nombre 7», «NOMBRE07» y « Nombre07 » (paso 3) |  |
| Con un texto que no es un nombre, avisa en lugar de buscar (paso 3) |  |
| Se saben leer los dos patrones y por qué en Java la barra va doble |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el patrón de `lineaValida`. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Cambia el patrón de `lineaValida` para que admita espacios antes y después de cada `;`, como en `Nombre03 ; 6 ; 64 ; 43`. Para probarlo, pon debajo de `generarLineas` la línea `lineas[3] = "Nombre03 ; 6 ; 64 ; 43";`: con el patrón del paso 2 da `Línea no válida`, y con el nuevo, el programa carga y la opción 2 con `nombre3` muestra sus notas. Al terminar, se borra la línea de prueba.

**Pista.** `\s` es un espacio y `*` repite lo de delante **cero o más** veces: `\s*` encaja con ningún espacio, con uno o con varios. Va a cada lado de cada `;`. Cargar la línea no da problemas: `cargarNombres` y `cargarNotas` ya limpian cada campo con `trim()`.

**Debe salir**, con la opción `2` y `nombre3`:

```
Nombre03:[6, 64, 43] media 37.7
```

<details>
<summary>Solución</summary>

En `Notas.java`:

```java
    // ¿La línea tiene la forma «NombreNN;nota;nota;nota», con espacios o sin ellos alrededor de cada ;?
    public static boolean lineaValida(String linea) {
        return linea.matches("Nombre\\d{2}\\s*;\\s*\\d{1,3}\\s*;\\s*\\d{1,3}\\s*;\\s*\\d{1,3}");
    }
```

- `\\s*;\\s*` es un `;` con cualquier número de espacios a cada lado, también ninguno: las 25 líneas generadas siguen siendo válidas ([apuntes de expresiones regulares, apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- Con `\\s+` en lugar de `\\s*`, los espacios serían obligatorios y ninguna línea generada encajaría.
- `Nombre03;8a;50;20` sigue sin ser válida: `8a` no son de 1 a 3 dígitos.
- El nombre se guarda como `Nombre03`, sin el espacio de detrás, porque `cargarNombres` hace `trim()`.

</details>

---

## Más práctica

Tres métodos más en `Notas`, con los mismos `matches` y `replaceAll`. Para probarlos sin tocar el menú, se usa el `main` como selector, igual que con el ejercicio de tablas: en `Principal`, un método `private static void pruebas()` con las pruebas de cada ejercicio, y en el `main`, `//` delante de `actividad();` y la línea `pruebas();` sin `//`. Al terminar, se deja el `main` como estaba. Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. El trimestre escrito de varias formas

Añade a `Notas` el método `public static int normalizarTrimestre(String texto)`: con «2», « t2 », «T 3» o «trimestre 1», devuelve el número del trimestre; si lo escrito no es un trimestre del 1 al 3, devuelve `-1`. Pruébalo en `pruebas()` con `2`, ` t2 `, `T 3`, `trimestre 1`, `4`, `t` y `dos`, escribiendo cada texto entre corchetes y lo que devuelve.

**Debe salir:**

```
[2] → 2
[ t2 ] → 2
[T 3] → 3
[trimestre 1] → 1
[4] → -1
[t] → -1
[dos] → -1
```

<details>
<summary>Solución</summary>

En `Notas.java`:

```java
    // «2», «t2», «T 3», «trimestre 1»… dan el número del trimestre;
    // si lo escrito no es un trimestre del 1 al 3, devuelve -1.
    public static int normalizarTrimestre(String texto) {
        String limpio = texto.replaceAll("\\s+", "").toLowerCase();
        if (!limpio.matches("(t|trimestre)?[1-3]")) {
            return -1;
        }
        return Integer.parseInt(limpio.replaceAll("[^0-9]", ""));
    }
```

En `Principal.java`:

```java
    private static void pruebas() {
        String[] escritos = {"2", " t2 ", "T 3", "trimestre 1", "4", "t", "dos"};
        for (String e : escritos) {
            print("[" + e + "] → " + normalizarTrimestre(e));
        }
    }
```

- Es `normalizarNombre` con otro patrón: primero se limpia con `replaceAll` y `toLowerCase`, después se comprueba con `matches` y solo entonces se convierte en número ([apuntes de expresiones regulares, apartado 4](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe)).
- `(t|trimestre)?` es «t» o «trimestre», opcional; `[1-3]`, una cifra del 1 al 3 ([apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)). `4` falla por la cifra y `t`, porque le falta.
- `replaceAll("[^0-9]", "")` quita todo lo que no es una cifra: de `trimestre1` queda `1`.

</details>

### 2. Ocultar las notas

Añade a `Notas` el método `public static String ocultarNotas(String linea)`, que devuelve la línea con cada nota cambiada por un asterisco. Pruébalo en `pruebas()` con las líneas de `generarLineas(3, 2627)`.

**Debe salir:**

```
nombre;t1;t2;t3
Nombre01;*;*;*
Nombre02;*;*;*
Nombre03;*;*;*
```

<details>
<summary>Solución</summary>

En `Notas.java`:

```java
    // La línea con cada nota cambiada por un asterisco
    public static String ocultarNotas(String linea) {
        return linea.replaceAll(";\\d+", ";*");
    }
```

En `pruebas()`:

```java
        String[] lineas = generarLineas(3, 2627);
        for (String linea : lineas) {
            print(ocultarNotas(linea));
        }
```

- `;\\d+` es un `;` seguido de una o más cifras: cada nota con el `;` de delante. Se cambia por `;*`, que vuelve a poner el `;` ([apuntes de expresiones regulares, apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- Las cifras del nombre no se tocan, porque no van detrás de un `;`. La cabecera tampoco: detrás de cada `;` hay una `t`.
- Con `\\d` en lugar de `\\d+`, cada cifra sería un trozo aparte y `;60` daría `;*0`.

</details>

### 3. Notas de 0 a 100

`\d{1,3}` admite cualquier número de 1 a 3 cifras, también `101` o `999`. Añade a `Notas` el método `public static boolean lineaValidaDe0a100(String linea)`, como `lineaValida`, pero con cada nota de 0 a 100 y sin ceros delante. Pruébalo en `pruebas()` con `Nombre01;11;60;16`, `Nombre03;100;50;0`, `Nombre03;101;50;20` y `Nombre03;07;50;20`.

**Debe salir:**

```
Nombre01;11;60;16 → true
Nombre03;100;50;0 → true
Nombre03;101;50;20 → false
Nombre03;07;50;20 → false
```

<details>
<summary>Solución</summary>

En `Notas.java`:

```java
    // Como lineaValida, pero cada nota tiene que ir de 0 a 100
    public static boolean lineaValidaDe0a100(String linea) {
        String nota = "(100|[1-9]?\\d)";
        return linea.matches("Nombre\\d{2};" + nota + ";" + nota + ";" + nota);
    }
```

En `pruebas()`:

```java
        String[] pruebas = {"Nombre01;11;60;16", "Nombre03;100;50;0", "Nombre03;101;50;20", "Nombre03;07;50;20"};
        for (String linea : pruebas) {
            print(linea + " → " + lineaValidaDe0a100(linea));
        }
```

- `(100|[1-9]?\d)` es el patrón de una nota de 0 a 100 de los [apuntes de expresiones regulares, apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica): o «100», o una cifra opcional del 1 al 9 seguida de otra cifra.
- `101` no encaja: no es «100» y tiene tres cifras. `07` tampoco: la primera cifra, si la hay, va del 1 al 9.
- El patrón de la nota se guarda en una variable y se repite al montar el de la línea: así se escribe una sola vez.

</details>

---

## Para ampliar

- **Buscar trozos dentro de un texto** (todas las notas de una línea, por ejemplo) se hace con las clases `Pattern` y `Matcher`: [apuntes de expresiones regulares, apartado 3](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#3-buscar-dentro-de-un-texto-pattern-y-matcher).
- **Probar un patrón** antes de ponerlo en el programa: [RegexPlanet](https://www.regexplanet.com/advanced/java/index.html).
