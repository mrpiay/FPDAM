# PROG · Proyectos no guiados · CSV notas · solución

**Para descargar:**

- La [plantilla](01-csv-notas-plantilla.zip), la misma del enunciado: con ella se empieza en el paso 0.
- El [programa terminado](01-csv-notas-terminado.zip), tal como queda al final del paso 12, para compararlo con el propio. También se descomprime en una carpeta `csv-notas`; para no pisar la propia, va aparte: `unzip /mnt/c/Users/<tu-usuario>/Downloads/01-csv-notas-terminado.zip -d ~/dam/prog/terminado`.

Ninguno de los dos zips trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

Esta es la solución, paso a paso, del proyecto no guiado [CSV notas](01-csv-notas.md). **Primero se intenta sin guía**, con sus requisitos y sus pruebas; aquí se viene después, a comparar o a buscar el paso en el que se ha quedado atascado el programa. Los nombres de los métodos y la forma de repartir el código son una solución posible: si el programa propio pasa las mismas pruebas, también está bien.

El programa carga las notas de una clase de 25 estudiantes en los tres trimestres y responde a las preguntas del menú. Cada paso añade a `Notas` un **método auxiliar** que hace una sola cosa, y `Principal` lo usa. Los pasos 1 a 6 prueban cada método por separado, con 3 estudiantes; el paso 7 los junta en el menú, ya con 25; y los pasos 10 y 11 comprueban y limpian los datos con expresiones regulares.

Qué paso resuelve cada requisito:

| Requisito | Pasos |
|---|---|
| R1 · Cargar los datos | 1 y 2 |
| R2 · Comprobar las líneas | 10 |
| R3 · El menú | 7 |
| R4 · ¿Está en la lista? | 3 |
| R5 · Notas de un estudiante | 4 y 7 |
| R6 · Mejor de un trimestre | 5 |
| R7 · Mejores de cada trimestre y del curso | 6 |
| R8 · Aprobados de un trimestre | 9 |
| R9 · El nombre, escrito de varias formas | 11 |
| R10 · Números que no lo son | 8 |
| R11 · Un método para cada cosa | todos |

### Los datos

Los datos van en formato CSV ([apuntes de la UD4, apartado 5](../UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv)): una línea de cabecera y una línea por estudiante, con los campos separados por `;`. No hay archivo: las genera `generarLineas`, que ya viene en la plantilla, con notas al azar, y empiezan así:

```
nombre;t1;t2;t3
Nombre01;11;60;16
Nombre02;9;46;19
Nombre03;6;64;43
```

`t1`, `t2` y `t3` son las notas de los tres trimestres, en porcentaje (de 0 a 100).

### El flujo

El programa hace siempre lo mismo, en este orden:

1. **Genera las líneas del CSV** en un array de `String`, una línea por posición (paso 1).
2. **Parte cada línea** por los `;` y guarda los nombres en un array y las notas en una matriz, con una fila por estudiante y una columna por trimestre (paso 2).
3. **Responde a cada pregunta** con un método auxiliar de `Notas`, que recibe esos arrays y devuelve una posición o un número; `Principal` escribe el resultado (pasos 3 a 6 y 9). Antes de cargar las líneas, comprueba que tienen el formato correcto (paso 10), y antes de buscar un nombre, lo limpia (paso 11).
4. **Repite**: un menú elige qué pregunta se responde, hasta elegir «Salir» (pasos 7 y 8).

```
generarLineas ──► lineas (String[]) ──► cargarNombres ──► nombres (String[])
                                    └─► cargarNotas   ──► notas (int[][])

menú ──► opción elegida ──► método auxiliar de Notas ──► posición o número ──► print
```

`nombres[pos]` y `notas[pos]` son del mismo estudiante: los dos arrays van en el mismo orden.

### Con qué se trabaja

| Archivo | Qué es | Pasos |
|---|---|---|
| `src/dam/Auxiliar.java` | `print`, `getInt` y `getString` (lee una línea de texto), como en el programa [Paquetes, carpetas y compilación](../UD1-fundamentos-de-java/actividades/A11-paquetes-y-compilacion.md). Ya está hecho; el paso 8 mejora `getInt` | 8 |
| `src/dam/Principal.java` | El `main`, que elige qué se ejecuta; `actividad()`, con el programa, y los métodos de cada opción | todos |
| `src/dam/notas/Notas.java` | Los métodos auxiliares. Trae `generarLineas`; los demás se añaden, uno debajo de otro | 2 a 6, 10 y 11 |

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**. En todos los pasos, desde la carpeta `csv-notas`:

```bash
javac -d bin src/dam/*.java src/dam/notas/*.java
java -cp bin dam.Principal
```

Es lo mismo que en el programa de paquetes, con una carpeta más: `src/dam/notas/*.java`, el paquete nuevo. Si `javac` no dice nada, ha compilado bien.

**Los pasos se hacen en orden**: cada paso usa lo del anterior. Al terminar cada paso, el programa tiene que compilar y funcionar.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 0 · Preparar el proyecto

**Qué se consigue.** La plantilla en `~/dam/prog/csv-notas`, abierta en VS Code, compilada y ejecutada.

**Lo que hay que saber.**

- Los dos paquetes van cada uno en su carpeta: `dam` en `src/dam` y `dam.notas` en `src/dam/notas`. Por eso `javac` recibe las dos carpetas ([UD1, «Paquetes, carpetas y compilación»](../UD1-fundamentos-de-java/apuntes.md#paquetes-carpetas-y-compilación)).
- El `main` de la plantilla solo **elige qué se ejecuta**: llama a `actividad()`, un método privado donde va el programa.
- `actividad()` es `private`: solo se usa desde `Principal`. Es `static` porque la llama el `main`, que también lo es ([UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método)). **Todo lo que los pasos dicen que va «en `actividad()`» va dentro de ese método.**
- `/mnt/c/Users/<tu-usuario>/Downloads` es la carpeta *Descargas* de Windows vista desde Ubuntu.

**Qué hay que hacer.**

1. Descarga la [plantilla](01-csv-notas-plantilla.zip) con el navegador; queda en *Descargas*.
2. En la terminal de Ubuntu, descomprímela en `~/dam/prog/` y abre VS Code en la carpeta del proyecto:

   ```bash
   mkdir -p ~/dam/prog
   cd ~/dam/prog
   unzip /mnt/c/Users/<tu-usuario>/Downloads/01-csv-notas-plantilla.zip
   cd ~/dam/prog/csv-notas
   code .
   ```

   `<tu-usuario>` es el nombre de tu usuario de Windows, el de tu carpeta en `C:\Users`, y se escribe sin `<` ni `>`: por ejemplo, `/mnt/c/Users/ana/Downloads/01-csv-notas-plantilla.zip`.

3. Abre la terminal de VS Code con **Ctrl+ñ**: los comandos siguientes se escriben ahí. Compila y ejecuta:

   ```bash
   javac -d bin src/dam/*.java src/dam/notas/*.java
   java -cp bin dam.Principal
   ```

**Comprueba que…** sale:

```
=== CSV notas ===
```

y en el Explorador de VS Code se ven `src` y, después de compilar, `bin`.

**Si falla…**

- *`unzip: cannot find or open …/Downloads/01-csv-notas-plantilla.zip`*: `<tu-usuario>` no es el nombre de tu carpeta de `C:\Users`, o el zip no está en *Descargas*. Con `ls /mnt/c/Users/` se ven los usuarios de Windows.
- *`unzip: command not found`*: se instala con `sudo apt install unzip` y se repite.
- *`unzip` pregunta `replace csv-notas/…?`*: ya había una carpeta `csv-notas`. Responde `N` (no), cámbiale el nombre con `mv csv-notas csv-notas-anterior` y repite el `unzip`.
- *`code: command not found`*: VS Code no está conectado a Ubuntu; se repasa la guía de SI [«Ubuntu Linux, WSL, Java y VS Code»](../../../SI/1a-evaluacion/UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md).

---

## Paso 1 · Generar el CSV

**Qué se consigue.** Las líneas del CSV en un array, la cabecera y una línea por estudiante con sus tres notas, impresas de dos formas.

**Lo que hay que saber.**

- Las notas se inventan al azar con `Random`. `azar.nextInt(101)` da un entero de 0 a 100. La **semilla** hace que en todos los ordenadores salgan las mismas notas, las de esta guía ([apuntes de la UD4, apartado 5](../UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv)).
- El array tiene una posición más que estudiantes: la 0 es la cabecera y cada una de las demás, un estudiante.
- `String.format` monta cada línea: `%02d` escribe el número con dos cifras, `01` ([apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string)).
- Hay dos formas de recorrer el array ([apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays)). Un `for` con posiciones puede empezar en `pos = 1` para saltarse la cabecera, que está en `lineas[0]`. Un **for-each** da cada línea en `linea`, sin posiciones, y las da todas, también la cabecera.
- `import static dam.notas.Notas.*;` permite llamar a los métodos de `Notas` sin escribir `Notas.` delante, como `import static dam.Auxiliar.*;` con `print`.

**Qué hay que hacer.**

En `Notas.java` no se toca nada: `generarLineas` ya viene en la plantilla, con su `import java.util.Random;`. Conviene leerlo, para saber qué devuelve:

```java
    // Generar y devolver CSV: un array de strings (líneas de texto)
    // con una cabecera y una línea por estudiante;
    // cada línea contiene un nombre y 3 notas al azar entre 0 y 100,
    // todo separado por ;
    public static String[] generarLineas(int estudiantes, long semilla) {
        Random azar = new Random(semilla);
        String[] lineas = new String[estudiantes + 1];
        lineas[0] = "nombre;t1;t2;t3";
        for (int i = 1; i <= estudiantes; i++) {
            int t1 = azar.nextInt(101);
            int t2 = azar.nextInt(101);
            int t3 = azar.nextInt(101);
            lineas[i] = String.format("Nombre%02d;%d;%d;%d", i, t1, t2, t3);
        }
        return lineas;
    }
```

En `Principal.java`, debajo de `package dam;`, importa los métodos de `Notas`:

```java
import static dam.notas.Notas.*;
```

Y en `actividad()`, debajo de `print("=== CSV notas ===");`:

```java
        // Generar las líneas del CSV
        String[] lineas = generarLineas(3, 2627);

        // Imprimir las líneas del CSV

        // Método 1
        for (int pos = 1; pos < lineas.length; pos++) {
            print(lineas[pos]);
        }

        print("");

        // Método 2
        for (String linea : lineas) {
            print(linea);
        }

        print("");
```

- `generarLineas(3, 2627)` genera 3 estudiantes con la semilla 2627. Son pocos para que lo que se imprime en los pasos 1 a 6 quepa en la pantalla; en el paso 7 se pasa a 25.
- `print("")` deja una línea en blanco, para separar lo que imprime cada parte.

**Comprueba que…** sale:

```
=== CSV notas ===
Nombre01;11;60;16
Nombre02;9;46;19
Nombre03;6;64;43

nombre;t1;t2;t3
Nombre01;11;60;16
Nombre02;9;46;19
Nombre03;6;64;43
```

Y que, si se cambia la semilla `2627` por otro número, las líneas salen con otras notas, y si se vuelve a ejecutar sin cambiarla, salen las mismas. Después se deja en `2627`.

**Si falla…**

- *`cannot find symbol` en `generarLineas`*: falta `import static dam.notas.Notas.*;` en `Principal.java`, o no se ha compilado `src/dam/notas/*.java`.
- *Salen otras notas*: la semilla no es `2627`, o se ha cambiado algo de `generarLineas`.
- *El método 1 imprime también la cabecera*: el `for` empieza en `pos = 0`; tiene que empezar en `1`.

---

## Paso 2 · Partir las líneas y cargar los arrays

**Qué se consigue.** Las líneas pasadas a dos estructuras con las que se puede trabajar: un array con los nombres y una matriz con las notas.

**Lo que hay que saber.**

- Cada línea se parte por los `;` con `split`. Los campos son texto: se limpian con `trim()` y se convierten en número con `Integer.parseInt` ([apuntes de la UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string)):

  ```java
  String[] campos = "Nombre01;11;60;16".split(";");
  // campos[0] es "Nombre01", campos[1] es "11", campos[2] es "60" y campos[3] es "16"
  ```

- Las notas van en una **matriz** o tabla ([apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)): una fila por estudiante y una columna por trimestre, en el mismo orden que `nombres`. `notas[0][1]` es la nota del segundo trimestre del primer estudiante, 60.
- `cargarNombres` empieza en `pos = 1` para saltarse la cabecera (`lineas[0]`). Por eso el array tiene `lineas.length - 1` posiciones y se rellena en `pos - 1`.
- `cargarNotas` saca del propio CSV el tamaño de la tabla: tantas filas como líneas sin la cabecera y tantas columnas como campos tiene la cabecera, menos el nombre: `nombre;t1;t2;t3` son 4 campos, 3 notas. Así sirve para cualquier número de estudiantes y de trimestres.
- El `for` de fuera recorre las filas, desde la línea 1 (sin la cabecera), y el de dentro, las columnas. La nota de la columna `col` está en el campo `col + 1`, porque el campo 0 es el nombre.
- `Arrays.toString` convierte un array en texto ([apartado 3](../UD4-arrays-cadenas-y-regex/apuntes.md#3-la-clase-arrays)). El for-each de `notas` da cada **fila** de la tabla: `nota` es un `int[]`, las tres notas de un estudiante.

**Qué hay que hacer.**

En `Notas.java`, al final de la clase (antes de la última `}`):

```java
    // Devolver array de nombres dado el CSV
    public static String[] cargarNombres(String[] lineas) {
        String[] nombres = new String[lineas.length - 1];
        for (int pos = 1; pos < lineas.length; pos++) {
            String[] campos = lineas[pos].split(";");
            nombres[pos - 1] = campos[0].trim();
        }
        return nombres;
    }

    // Devolver tabla de notas dado el CSV
    public static int[][] cargarNotas(String[] lineas) {
        int numEstudiantes = lineas.length - 1;
        String[] campos = lineas[0].split(";");
        int numNotas = campos.length - 1;
        int[][] notas = new int[numEstudiantes][numNotas];
        for (int fila = 1; fila <= numEstudiantes; fila++) {
            campos = lineas[fila].split(";");
            for (int col = 0; col < numNotas; col++) {
                notas[fila - 1][col] = Integer.parseInt(campos[col + 1].trim());
            }
        }
        return notas;
    }
```

En `actividad()`, debajo de lo del paso 1:

```java
        // Guardar los campos (valores separados por ;)
        // de la segunda línea del CSV en un array
        // e imprimir ese array
        String[] campos = lineas[1].split(";");
        print(Arrays.toString(campos));

        print("");

        // Guardar todos los nombres del CSV en un array
        String[] nombres = cargarNombres(lineas);

        // Guardar todas las notas del CSV en una tabla (array de 2 dimensiones)
        int[][] notas = cargarNotas(lineas);

        // Imprimir las notas
        for (int[] nota : notas) {
            print(Arrays.toString(nota));
        }

        print("");

        // Imprimir nombres seguidos de sus notas
        for (int pos = 0; pos < nombres.length; pos++) {
            print(nombres[pos] + ":" + Arrays.toString(notas[pos]));
        }

        print("");
```

Y en `Principal.java`, debajo de `package dam;`:

```java
import java.util.Arrays;
```

**Comprueba que…** debajo de lo del paso 1 sale:

```
[Nombre01, 11, 60, 16]

[11, 60, 16]
[9, 46, 19]
[6, 64, 43]

Nombre01:[11, 60, 16]
Nombre02:[9, 46, 19]
Nombre03:[6, 64, 43]
```

**Si falla…**

- *`NumberFormatException: For input string: "t1"`*: el bucle de filas empieza en `0` y está convirtiendo la cabecera.
- *`ArrayIndexOutOfBoundsException`*: una posición se sale del array. Se revisan `pos - 1`, `fila - 1` y `col + 1`.
- *Sale algo como `[I@1b6d3586`*: se ha escrito `nota` o `notas[pos]` sin `Arrays.toString`.
- *`cannot find symbol` en `Arrays`*: falta `import java.util.Arrays;` en `Principal.java`.

---

## Paso 3 · ¿Está en la lista?

**Qué se consigue.** Pedir un nombre y decir si está en la lista y en qué posición.

**Lo que hay que saber.**

- `equalsIgnoreCase` compara sin distinguir mayúsculas: `nombre02` es igual que `Nombre02` ([apuntes de la UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string)). `trim()` quita los espacios del principio y del final de lo escrito.
- El método devuelve la posición en cuanto lo encuentra, o `-1` si no está ([UD3, apartado 2](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno)).
- Las posiciones empiezan en 0: `Nombre01` está en la posición 0.
- El `pos` de este paso no choca con los de los pasos 1 y 2: aquellos se declaran dentro de su `for` y solo existen en ese bucle.

**Qué hay que hacer.**

En `Notas.java`, al final de la clase (antes de la última `}`):

```java
    // Devolver posición de un nombre (-1 si no está)
    // dado el array de nombres y un nombre
    public static int buscarPosNombre(String[] nombres, String nombre) {
        for (int pos = 0; pos < nombres.length; pos++) {
            if (nombres[pos].equalsIgnoreCase(nombre.trim())) {
                return pos;
            }
        }
        return -1;
    }
```

En `actividad()`, debajo de lo del paso 2:

```java
        // Buscar la posición de un nombre
        print("Nombre:");
        String nombre = getString();
        int pos = buscarPosNombre(nombres, nombre);
        if (pos == -1) {
            print(nombre + " no está en la lista");
        } else {
            print(nombres[pos] + " está en la posición " + pos);
        }

        print("");
```

**Comprueba que…** al ejecutar y escribir el nombre:

| Se escribe | Sale |
|---|---|
| `Nombre02` | `Nombre02 está en la posición 1` |
| `nombre02` | `Nombre02 está en la posición 1` |
| `  Nombre03 ` (con espacios) | `Nombre03 está en la posición 2` |
| `Pepe` | `Pepe no está en la lista` |

**Si falla…**

- *Con `nombre02` dice que no está*: se usa `equals` en lugar de `equalsIgnoreCase`.
- *Con espacios dice que no está*: falta `trim()`.
- *`variable pos is already defined`*: hay otro `int pos` fuera de un `for` en `actividad()`; los de los pasos 1 y 2 van dentro de los paréntesis de su `for`.

---

## Paso 4 · La media de un estudiante

**Qué se consigue.** La media de las notas de un estudiante, calculada de dos formas: dadas sus notas y dada su posición en la lista.

**Lo que hay que saber.**

- `mediaDadasNotas` recibe **una fila** de la tabla, las notas de un estudiante, como `notas[0]`. El for-each da cada nota ([apuntes de la UD4, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays)).
- `(double)` convierte la suma en decimal antes de dividir: sin él, `int / int` da una división entera y se pierden los decimales.
- `mediaDadoNombre` recibe el CSV y la posición que da `buscarPosNombre`. Si es `-1`, avisa y devuelve `-1`. Si no, carga la tabla con `cargarNotas` y **reutiliza** `mediaDadasNotas` con la fila de esa posición ([UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método)).
- `mediaDadoNombre` escribe con `print`, que está en `Auxiliar`, otro paquete: `Notas` necesita su propio `import static dam.Auxiliar.*;`.
- `String.format("%.1f", …)` da el número con un decimal.

**Qué hay que hacer.**

En `Notas.java`, al final de la clase (antes de la última `}`):

```java
    // Devolver media de notas de un estudiante, dadas las notas
    public static double mediaDadasNotas(int[] notas) {
        int suma = 0;
        for (int nota : notas) {
            suma += nota;
        }
        return (double) suma / notas.length;
    }

    // Devolver media de notas de un estudiante, dado el CSV y la posición del nombre
    public static double mediaDadoNombre(String[] lineas, int pos) {
        if (pos == -1) {
            print("El estudiante no existe");
            return -1;
        } else {
            return mediaDadasNotas(cargarNotas(lineas)[pos]);
        }
    }
```

Y debajo de `import java.util.Random;`, el import que permite usar `print` en `Notas`:

```java
import static dam.Auxiliar.*; // Para poder usar print()
```

En `actividad()`, debajo de lo del paso 3:

```java
        // Calcular e imprimir, con un decimal, la nota media del primer estudiante
        String mediaConFormato = String.format("%.1f", mediaDadasNotas(notas[0]));
        print(mediaConFormato);

        // Calcular e imprimir, con un decimal, la nota media dada la posición del nombre
        mediaConFormato = String.format("%.1f", mediaDadoNombre(lineas, pos));
        print(mediaConFormato);

        print("");
```

`pos` es la posición del nombre buscado en el paso 3.

**Comprueba que…** según el nombre que se escribe en el paso 3, salen estas líneas. Con `Nombre02`:

```
29.0
24.7
```

Con `Nombre03`:

```
29.0
37.7
```

Con `Pepe`:

```
29.0
El estudiante no existe
-1.0
```

`29.0` es la media del primer estudiante, (11 + 60 + 16) / 3, y la otra, la del nombre escrito. Según el idioma del sistema, los decimales pueden salir con coma (`24,7`): las dos formas están bien.

**Si falla…**

- *La media de `Nombre02` sale `24.0` en lugar de `24.7`*: falta el `(double)`.
- *`cannot find symbol` en `print`, en `Notas.java`*: falta `import static dam.Auxiliar.*;` en `Notas.java`.

---

## Paso 5 · El mejor de un trimestre

**Qué se consigue.** Pedir un trimestre y decir quién tiene la mejor nota en él.

**Lo que hay que saber.**

- Se busca el máximo de una **columna** de la tabla ([apuntes de la UD4, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)): el trimestre 1 es la columna 0, así que la columna es `trimestre - 1`.
- Se guarda la **posición** del mejor: con ella se saben el nombre (`nombres[mejor]`) y la nota (`notas[mejor][col]`). Se empieza suponiendo que el mejor es el primero y se compara con los demás ([apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays)).
- Antes de llamar al método, `actividad()` comprueba que el trimestre existe: con un `5`, `notas[mejor][4]` se saldría de la tabla.

**Qué hay que hacer.**

En `Notas.java`, al final de la clase (antes de la última `}`):

```java
    // Devolver posición del estudiante con la mejor nota de un trimestre (1, 2 o 3)
    // dada la tabla de notas y el trimestre
    public static int mejorDelTrimestre(int[][] notas, int trimestre) {
        int col = trimestre - 1;
        int mejor = 0;
        for (int pos = 1; pos < notas.length; pos++) {
            if (notas[pos][col] > notas[mejor][col]) {
                mejor = pos;
            }
        }
        return mejor;
    }
```

En `actividad()`, debajo de lo del paso 4:

```java
        // Pedir un trimestre e imprimir quién tiene la mejor nota en él
        print("Trimestre (1, 2 o 3):");
        int trimestre = getInt();
        if (trimestre < 1 || trimestre > 3) {
            print("No hay trimestre " + trimestre);
        } else {
            int mejor = mejorDelTrimestre(notas, trimestre);
            print("Trimestre " + trimestre + ": " + nombres[mejor] + " (" + notas[mejor][trimestre - 1] + ")");
        }

        print("");
```

**Comprueba que…** después del nombre, al escribir el trimestre:

| Se escribe | Sale |
|---|---|
| `1` | `Trimestre 1: Nombre01 (11)` |
| `2` | `Trimestre 2: Nombre03 (64)` |
| `3` | `Trimestre 3: Nombre03 (43)` |
| `5` | `No hay trimestre 5` |

**Si falla…**

- *`ArrayIndexOutOfBoundsException: Index 3`*: se usa `trimestre` como columna sin restarle 1.
- *Con `1` sale el mejor del segundo trimestre*: lo mismo; la columna es `trimestre - 1`.

---

## Paso 6 · Los mejores de cada trimestre y del curso

**Qué se consigue.** El mejor de cada trimestre y el de mejor media del curso, todos de una vez.

**Lo que hay que saber.**

- El mejor del curso es el de mejor media: un método nuevo que **reutiliza** `mediaDadasNotas`, del paso 4, con cada fila de la tabla ([UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método)).
- Los tres trimestres salen de un bucle que **reutiliza** `mejorDelTrimestre` con `t` = 1, 2 y 3.
- El bucle usa `t` y no `trimestre`, porque `trimestre` ya existe en `actividad()`: es el del paso 5. El `int mejor` del bucle solo existe dentro de él; el del curso se llama `mejorCurso` ([UD3, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito)).

**Qué hay que hacer.**

En `Notas.java`, al final de la clase (antes de la última `}`):

```java
    // Devolver posición del estudiante con la mejor media del curso
    // dada la tabla de notas
    public static int mejorDelCurso(int[][] notas) {
        int mejor = 0;
        for (int pos = 1; pos < notas.length; pos++) {
            if (mediaDadasNotas(notas[pos]) > mediaDadasNotas(notas[mejor])) {
                mejor = pos;
            }
        }
        return mejor;
    }
```

En `actividad()`, debajo de lo del paso 5:

```java
        // Imprimir el mejor de cada trimestre y el de mejor media del curso
        for (int t = 1; t <= 3; t++) {
            int mejor = mejorDelTrimestre(notas, t);
            print("Trimestre " + t + ": " + nombres[mejor] + " (" + notas[mejor][t - 1] + ")");
        }
        int mejorCurso = mejorDelCurso(notas);
        print("Curso: " + nombres[mejorCurso] + " (media "
                + String.format("%.1f", mediaDadasNotas(notas[mejorCurso])) + ")");
```

**Comprueba que…** al final sale:

```
Trimestre 1: Nombre01 (11)
Trimestre 2: Nombre03 (64)
Trimestre 3: Nombre03 (43)
Curso: Nombre03 (media 37.7)
```

**Si falla…**

- *`variable trimestre is already defined`*: el bucle usa `trimestre`; se cambia por `t`.
- *Las tres primeras líneas dicen el mismo trimestre*: en el `for` se llama a `mejorDelTrimestre` con un número fijo en lugar de con `t`.

---

## Paso 7 · El menú

**Qué se consigue.** Que el programa cargue los 25 estudiantes, muestre un menú, haga la opción elegida y repita hasta elegir «Salir».

**Lo que hay que saber.**

- Hasta ahora, `actividad()` lo hace todo seguido y una sola vez. Con el menú, cada pregunta de los pasos 3 a 6 pasa a **su propio método**, que solo se ejecuta cuando se elige su opción. Cada uno recibe como parámetros los datos que usa: solo ve lo que recibe entre paréntesis ([UD3, apartado 2](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno)).
- Los métodos de las opciones van sin `public`: no hace falta usarlos fuera de su paquete ([UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método)).
- `opcionNotasDeUnEstudiante` junta los pasos 3 y 4: busca el nombre y muestra sus notas y su media. Usa `mediaDadasNotas`, porque la tabla de notas ya está cargada; `mediaDadoNombre` se queda en `Notas`, aunque el menú no la use.
- Ahora son **25 estudiantes**. Los datos se generan y se cargan **una sola vez**, al principio; el menú solo los consulta. Lo que se imprimía en los pasos 1 y 2 servía para comprobarlos y ya no hace falta.
- `do-while` repite el menú mientras la opción no sea 0; como la condición va al final, el menú sale al menos una vez. Cada `case` llama al método de su opción y termina con `break` ([UD2, apartados 1 y 2](../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for)). Así, `actividad()` se lee como una lista de lo que hace el programa.

**Qué hay que hacer.**

1. En `Principal.java`, debajo de `actividad()` (después de su `}` y antes de la última `}` de la clase), añade los métodos de las opciones. Cada uno es el código de su paso:

   ```java
       // Paso 3
       static void opcionEstaEnLaLista(String[] nombres) {
           print("Nombre:");
           String nombre = getString();
           int pos = buscarPosNombre(nombres, nombre);
           if (pos == -1) {
               print(nombre + " no está en la lista");
           } else {
               print(nombres[pos] + " está en la posición " + pos);
           }
       }

       // Paso 4
       static void opcionNotasDeUnEstudiante(String[] nombres, int[][] notas) {
           print("Nombre:");
           String nombre = getString();
           int pos = buscarPosNombre(nombres, nombre);
           if (pos == -1) {
               print(nombre + " no está en la lista");
           } else {
               print(nombres[pos] + ":" + Arrays.toString(notas[pos])
                       + " media " + String.format("%.1f", mediaDadasNotas(notas[pos])));
           }
       }

       // Paso 5
       static void opcionMejorDeUnTrimestre(String[] nombres, int[][] notas) {
           print("Trimestre (1, 2 o 3):");
           int trimestre = getInt();
           if (trimestre < 1 || trimestre > 3) {
               print("No hay trimestre " + trimestre);
           } else {
               int mejor = mejorDelTrimestre(notas, trimestre);
               print("Trimestre " + trimestre + ": " + nombres[mejor] + " (" + notas[mejor][trimestre - 1] + ")");
           }
       }

       // Paso 6
       static void opcionMejores(String[] nombres, int[][] notas) {
           for (int t = 1; t <= 3; t++) {
               int mejor = mejorDelTrimestre(notas, t);
               print("Trimestre " + t + ": " + nombres[mejor] + " (" + notas[mejor][t - 1] + ")");
           }
           int mejorCurso = mejorDelCurso(notas);
           print("Curso: " + nombres[mejorCurso] + " (media "
                   + String.format("%.1f", mediaDadasNotas(notas[mejorCurso])) + ")");
       }
   ```

2. Sustituye el método `actividad()` entero por este (el `main` no se toca):

   ```java
       private static void actividad() {
           print("=== CSV notas ===");

           String[] lineas = generarLineas(25, 2627);
           String[] nombres = cargarNombres(lineas);
           int[][] notas = cargarNotas(lineas);
           print("Estudiantes: " + nombres.length);

           int opcion;
           do {
               print("");
               print("1. ¿Está en la lista?");
               print("2. Notas de un estudiante");
               print("3. Mejor de un trimestre");
               print("4. Mejores de cada trimestre y del curso");
               print("0. Salir");
               print("Opción:");
               opcion = getInt();
               switch (opcion) {
                   case 1:
                       opcionEstaEnLaLista(nombres);
                       break;
                   case 2:
                       opcionNotasDeUnEstudiante(nombres, notas);
                       break;
                   case 3:
                       opcionMejorDeUnTrimestre(nombres, notas);
                       break;
                   case 4:
                       opcionMejores(nombres, notas);
                       break;
                   case 0:
                       print("Hasta luego");
                       break;
                   default:
                       print("Opción no válida");
               }
           } while (opcion != 0);
       }
   ```

**Comprueba que…** al arrancar sale:

```
=== CSV notas ===
Estudiantes: 25

1. ¿Está en la lista?
2. Notas de un estudiante
3. Mejor de un trimestre
4. Mejores de cada trimestre y del curso
0. Salir
Opción:
```

y que:

| Se elige | Y se escribe | Sale |
|---|---|---|
| `1` | `nombre07` | `Nombre07 está en la posición 6` |
| `2` | `Nombre22` | `Nombre22:[76, 49, 87] media 70.7` |
| `3` | `2` | `Trimestre 2: Nombre06 (98)` |
| `4` | | `Trimestre 1: Nombre14 (97)`, `Trimestre 2: Nombre06 (98)`, `Trimestre 3: Nombre07 (95)` y `Curso: Nombre22 (media 70.7)`, cada una en su línea |
| `9` | | `Opción no válida` |
| `0` | | `Hasta luego` y termina |

Y que, después de cada opción, vuelve a salir el menú.

**Si falla…**

- *Al elegir una opción sale también lo de la siguiente*: falta un `break`.
- *`cannot find symbol` en `nombres` o `notas` dentro de un método de opción*: falta ese parámetro; cada método solo ve lo que recibe entre paréntesis.
- *`NumberFormatException` al elegir*: se ha escrito algo que no es un número; de momento `getInt` solo acepta números enteros. Lo arregla el paso 8.

---

## Paso 8 · Leer números sin que el programa se rompa

**Qué se consigue.** Que, si en el menú o al pedir el trimestre se escribe algo que no es un número, el programa avise y vuelva a preguntar, en lugar de terminar con un error.

**Lo que hay que saber.**

- `Integer.parseInt("hola")` lanza una excepción, `NumberFormatException`, y como nadie la recoge el programa termina. `try-catch` la recoge: si se lanza dentro del `try`, se ejecuta el `catch` y el programa sigue ([UD2, apartado 4](../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch)).
- Para volver a preguntar hasta que el dato sea bueno, se usa un bucle sin fin, `while (true)`, del que se sale con `break` en cuanto el número es válido ([UD2, «Leer un número hasta que sea válido»](../UD2-control-de-flujo-y-excepciones/apuntes.md#leer-un-número-hasta-que-sea-válido)).
- Si `parseInt` funciona, se guarda el número y `break` sale del bucle en ese momento. Después, `return numero` lo devuelve.
- Si `parseInt` falla, el resto del `try` no se ejecuta (tampoco el `break`): salta al `catch`, que avisa, y el bucle vuelve a empezar.
- Como todas las opciones leen los números con `getInt`, el arreglo sirve para todo el programa sin tocar nada más.

**Qué hay que hacer.**

En `Auxiliar.java`, sustituye el método `getInt` entero por este:

```java
    public static int getInt() {
        int numero;
        while (true) {
            try {
                numero = Integer.parseInt(teclado.nextLine().trim());
                break;                      // es un número: sale del bucle
            } catch (NumberFormatException e) {
                print("Eso no es un número. Prueba otra vez:");
            }
        }
        return numero;
    }
```

**Comprueba que…**

| Se elige | Y se escribe | Sale |
|---|---|---|
| `hola` | | `Eso no es un número. Prueba otra vez:` y espera otra respuesta |
| `3` | `x` y después `2` | `Eso no es un número. Prueba otra vez:` y después `Trimestre 2: Nombre06 (98)` |

**Si falla…**

- *`unreachable statement`*: el `break` está antes de `numero = …`; tiene que ir después.
- *`variable numero might not have been initialized`*: el `break` está fuera del `try`.
- *Sigue preguntando aunque se escriba un número*: falta el `break`.

---

## Paso 9 · Aprobados de un trimestre

**Qué se consigue.** Una opción nueva en el menú, «5. Aprobados de un trimestre»: quién tiene 50 o más en el trimestre elegido y cuántos son.

**Lo que hay que saber.**

- Se recorre la columna del trimestre y se saltan los suspensos con `continue`. `continue` pasa a la siguiente vuelta del bucle sin hacer lo que queda de esta; `break`, en cambio, termina el bucle entero ([UD2, apartado 3](../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return)).
- Con un suspenso, `continue` se salta el `print` y el `aprobados++`: solo se muestran y se cuentan los aprobados.
- `return` termina el método en ese momento: si el trimestre no existe, no se hace nada más ([UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método)).

**Qué hay que hacer.**

En `Principal.java`, añade este método debajo de los demás:

```java
    // Paso 9
    static void opcionAprobados(String[] nombres, int[][] notas) {
        print("Trimestre (1, 2 o 3):");
        int trimestre = getInt();
        if (trimestre < 1 || trimestre > 3) {
            print("No hay trimestre " + trimestre);
            return;
        }
        int col = trimestre - 1;
        int aprobados = 0;
        for (int pos = 0; pos < nombres.length; pos++) {
            if (notas[pos][col] < 50) {
                continue;                   // suspenso: pasa al siguiente
            }
            print(nombres[pos] + " (" + notas[pos][col] + ")");
            aprobados++;
        }
        print("Aprobados: " + aprobados + " de " + nombres.length);
    }
```

En `actividad()`, añade la opción al menú, debajo de `print("4. Mejores de cada trimestre y del curso");`:

```java
            print("5. Aprobados de un trimestre");
```

Y en el `switch`, antes de `case 0:`:

```java
                case 5:
                    opcionAprobados(nombres, notas);
                    break;
```

**Comprueba que…** con la opción `5` y el trimestre `1` sale:

```
Nombre06 (64)
Nombre08 (83)
Nombre09 (60)
Nombre10 (79)
Nombre11 (65)
Nombre12 (73)
Nombre14 (97)
Nombre15 (68)
Nombre21 (66)
Nombre22 (76)
Nombre23 (95)
Aprobados: 11 de 25
```

Con el trimestre `3` dice `Aprobados: 14 de 25`, y con el `7`, `No hay trimestre 7`.

**Si falla…**

- *Dice `Aprobados: 25 de 25`*: el `aprobados++` está antes del `if`. Tiene que ir después, para que el `continue` se lo salte.
- *Salen solo los suspensos*: la condición del `if` está al revés; es `< 50`.
- *La opción 5 dice `Opción no válida`*: falta el `case 5` en el `switch`.

---

## Paso 10 · Comprobar las líneas del CSV antes de cargarlas

**Qué se consigue.** Que el programa compruebe que cada línea del CSV tiene la forma `NombreNN;nota;nota;nota` y, si alguna no la tiene, avise y no siga, en lugar de romperse.

**Lo que hay que saber.**

- `matches` devuelve `true` si **toda** la línea encaja con el patrón ([apuntes de expresiones regulares, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular)).
- El patrón se lee así: «Nombre», dos dígitos, punto y coma, y tres veces de 1 a 3 dígitos separados por punto y coma. `\d` es un dígito, `{2}` repite lo de delante dos veces y `{1,3}`, de una a tres ([apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- Si una línea trae `8a` en lugar de una nota, `Integer.parseInt` lanza `NumberFormatException` al cargarla. Comprobando antes, el programa puede decir qué línea está mal ([apartado 4](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe)).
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

## Paso 11 · Entender el nombre aunque se escriba de otra forma

**Qué se consigue.** Que las opciones 1 y 2 del menú encuentren el nombre aunque se escriba «nombre 7», «NOMBRE07» o « Nombre07 », y que avisen si lo escrito no tiene la forma de un nombre.

**Lo que hay que saber.**

- `replaceAll("\\s+", "")` quita **todos** los espacios, también los de en medio; `trim` solo quita los de los extremos. `toLowerCase()` lo pasa a minúsculas ([apuntes de expresiones regulares, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe)).
- `matches("nombre\\d{1,2}")`: «nombre» seguido de uno o dos dígitos ([apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- `substring(6)` son las cifras que van detrás de «nombre» (6 letras), y `String.format("Nombre%02d", numero)` lo vuelve a escribir como en la lista, con dos cifras: 7 → `Nombre07` ([apuntes de la UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string)).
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

## Paso 12 · Comprobar todo

**Qué se consigue.** La seguridad de que todo el programa funciona, pasando de nuevo las pruebas de los pasos 7, 8, 9 y 11 con el programa terminado.

**Lo que hay que saber.**

- Cada fila de las tablas de los pasos 7, 8, 9 y 11 es un **caso de prueba**: lo que se elige, lo que se escribe y lo que tiene que salir ([UD2, apartado 5](../UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa)).
- Un cambio en un paso puede romper lo de otro: por eso se repiten todas, no solo las del último paso.
- Las pruebas incluyen datos que no son válidos (un nombre que no está, un trimestre que no existe, un texto en lugar de un número): el programa tiene que avisar, no romperse.

**Qué hay que hacer.**

1. Desde la carpeta `csv-notas`, compila y ejecuta:

   ```bash
   javac -d bin src/dam/*.java src/dam/notas/*.java
   java -cp bin dam.Principal
   ```

2. Pasa otra vez, una detrás de otra y sin cerrar el programa, las tablas de los pasos 7, 8, 9 y 11.
3. Compara tus tres archivos con los del [programa terminado](01-csv-notas-terminado.zip).

**Comprueba que…** con `1` y `nombre 7`, `2` y `Nombre22`, `3` y `2`, `4`, `5` y `1`, `9`, `hola`, y `0`, cada opción da lo de su tabla y el menú vuelve a salir después de cada una, hasta que `0` escribe `Hasta luego` y el programa termina.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `cannot find symbol` en `Arrays` o `print` | Falta su import: `import static dam.Auxiliar.*;` en `Notas.java`, `import java.util.Arrays;` en `Principal.java` (pasos 2 y 4) |
| `cannot find symbol` en un método de `Notas` | Falta `import static dam.notas.Notas.*;` en `Principal.java`, o no se ha compilado `src/dam/notas/*.java` (paso 1) |
| `Error: Could not find or load main class dam.Principal` | Se ejecuta desde la carpeta `csv-notas` y con el nombre completo: `java -cp bin dam.Principal` (paso 0) |
| `NumberFormatException: For input string: "t1"` | Un bucle de carga empieza en `0` y convierte la cabecera: empieza en `1` (paso 2) |
| `ArrayIndexOutOfBoundsException` | Una posición se sale del array: se revisan `pos - 1`, `fila - 1`, `col + 1` y que la columna sea `trimestre - 1` (pasos 2 y 5) |
| Sale algo como `[I@1b6d3586` | Se escribe un array sin `Arrays.toString` (paso 2) |
| `variable … is already defined` | Hay dos variables con el mismo nombre en `actividad()`: `pos` va dentro de su `for`, y el bucle de los trimestres usa `t` (pasos 3 y 6) |
| La media sale sin decimales (`24.0`) | Falta `(double)` antes de dividir (paso 4) |
| Al elegir una opción sale también la siguiente | Falta un `break` en el `switch` (paso 7) |
| Con un texto en el menú, `NumberFormatException` | `getInt` todavía no tiene el `try-catch` del paso 8 |
| `error: illegal escape character` | En el patrón de Java, la barra va doble: `"\\d"`, no `"\d"` (pasos 10 y 11) |
| Todas las líneas salen como no válidas | El patrón no coincide con las líneas: un espacio de más o `nombre` en minúscula (paso 10) |
| El programa sigue y se rompe con una línea mala | Falta el `return` dentro de `if (malas > 0)` (paso 10) |
| Con «nombre 7» dice que no está | Esa opción todavía usa `getString()` sin `normalizarNombre` (paso 11) |
| `StringIndexOutOfBoundsException` con un texto que no es un nombre | `substring(6)` va después del `if` con `matches` (paso 11) |
| Las tildes salen mal en la terminal de Windows («Opci�n») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin dam.Principal`; en la terminal de Ubuntu salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| Compila sin errores y, al arrancar, dice que hay 25 estudiantes (paso 7) |  |
| `Notas` tiene los métodos auxiliares de los pasos 1 a 6, 10 y 11, y `Principal` los usa |  |
| Encuentra un nombre aunque cambien las mayúsculas o haya espacios, y dice si no está (paso 3) |  |
| Muestra las notas y la media de un estudiante, con un decimal (pasos 4 y 7) |  |
| Dice el mejor de un trimestre y avisa si el trimestre no existe (paso 5) |  |
| Muestra los mejores de cada trimestre y del curso (paso 6) |  |
| El menú repite hasta elegir 0 (paso 7) |  |
| Si se escribe algo que no es un número, avisa y vuelve a preguntar (paso 8) |  |
| Lista los aprobados de un trimestre y dice cuántos son (paso 9) |  |
| Con una línea estropeada, avisa de cuál es y termina sin romperse (paso 10) |  |
| Las opciones 1 y 2 entienden «nombre 7», «NOMBRE07» y « Nombre07 », y avisan si lo escrito no es un nombre (paso 11) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el patrón de `lineaValida`. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Cambia el patrón de `lineaValida` para que admita espacios antes y después de cada `;`, como en `Nombre03 ; 6 ; 64 ; 43`. Para probarlo, pon debajo de `generarLineas` la línea `lineas[3] = "Nombre03 ; 6 ; 64 ; 43";`: con el patrón del paso 10 da `Línea no válida`, y con el nuevo, el programa carga y la opción 2 con `nombre3` muestra sus notas. Al terminar, se borra la línea de prueba.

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

- `\\s*;\\s*` es un `;` con cualquier número de espacios a cada lado, también ninguno: las 25 líneas generadas siguen siendo válidas ([apuntes de expresiones regulares, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- Con `\\s+` en lugar de `\\s*`, los espacios serían obligatorios y ninguna línea generada encajaría.
- `Nombre03;8a;50;20` sigue sin ser válida: `8a` no son de 1 a 3 dígitos.
- El nombre se guarda como `Nombre03`, sin el espacio de detrás, porque `cargarNombres` hace `trim()`.

</details>

---

## Más práctica

Siete ampliaciones del programa terminado, con lo ya visto en los pasos. Primero se resuelven sin mirar; la solución está en el desplegable.

Las cuatro primeras son opciones nuevas para el menú. Cada una se añade como la opción 5 del paso 9: su línea en el menú de `actividad()`, su `case` en el `switch` (antes de `case 0:`) y su método en `Principal`; los que se piden en `Notas` van al final de la clase. Se numeran 6, 7, 8 y 9. Las tres últimas son métodos nuevos de `Notas`, con `matches` y `replaceAll`.

### 1. Suspensos de un trimestre

Añade la opción **«6. Suspensos de un trimestre»**, con el método `static void opcionSuspensos(String[] nombres, int[][] notas)`: quién tiene menos de 50 en el trimestre elegido y cuántos son.

**Debe salir**, con el trimestre `3`:

```
Nombre01 (16)
Nombre02 (19)
Nombre03 (43)
Nombre05 (44)
Nombre06 (17)
Nombre08 (18)
Nombre09 (4)
Nombre13 (36)
Nombre15 (44)
Nombre17 (10)
Nombre21 (25)
Suspensos: 11 de 25
```

Con el trimestre `1`, `Suspensos: 14 de 25`: los 11 aprobados del paso 9 y los 14 suspensos suman 25.

<details>
<summary>Solución</summary>

En `Principal.java`:

```java
    static void opcionSuspensos(String[] nombres, int[][] notas) {
        print("Trimestre (1, 2 o 3):");
        int trimestre = getInt();
        if (trimestre < 1 || trimestre > 3) {
            print("No hay trimestre " + trimestre);
            return;
        }
        int col = trimestre - 1;
        int suspensos = 0;
        for (int pos = 0; pos < nombres.length; pos++) {
            if (notas[pos][col] >= 50) {
                continue;                   // aprobado: pasa al siguiente
            }
            print(nombres[pos] + " (" + notas[pos][col] + ")");
            suspensos++;
        }
        print("Suspensos: " + suspensos + " de " + nombres.length);
    }
```

En el menú, `print("6. Suspensos de un trimestre");`, y en el `switch`:

```java
                case 6:
                    opcionSuspensos(nombres, notas);
                    break;
```

- Es `opcionAprobados` con la condición contraria: lo contrario de `< 50` es `>= 50`. Con `> 50`, quien tiene justo un 50 saldría como suspenso ([UD2, apartado 3](../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return)).
- Si falta el `case 6`, la opción dice `Opción no válida`.

</details>

### 2. El peor de un trimestre

Añade a `Notas` el método `public static int peorDelTrimestre(int[][] notas, int trimestre)`, que devuelve la posición de quien tiene la peor nota del trimestre, y la opción **«7. Peor de un trimestre»**, con el método `static void opcionPeorDeUnTrimestre(String[] nombres, int[][] notas)`.

**Debe salir**, según el trimestre que se escribe:

| Se escribe | Sale |
|---|---|
| `1` | `Trimestre 1: Nombre04 (2)` |
| `2` | `Trimestre 2: Nombre16 (0)` |
| `3` | `Trimestre 3: Nombre09 (4)` |
| `5` | `No hay trimestre 5` |

<details>
<summary>Solución</summary>

En `Notas.java`:

```java
    // Devolver posición del estudiante con la peor nota de un trimestre (1, 2 o 3)
    public static int peorDelTrimestre(int[][] notas, int trimestre) {
        int col = trimestre - 1;
        int peor = 0;
        for (int pos = 1; pos < notas.length; pos++) {
            if (notas[pos][col] < notas[peor][col]) {
                peor = pos;
            }
        }
        return peor;
    }
```

En `Principal.java`:

```java
    static void opcionPeorDeUnTrimestre(String[] nombres, int[][] notas) {
        print("Trimestre (1, 2 o 3):");
        int trimestre = getInt();
        if (trimestre < 1 || trimestre > 3) {
            print("No hay trimestre " + trimestre);
        } else {
            int peor = peorDelTrimestre(notas, trimestre);
            print("Trimestre " + trimestre + ": " + nombres[peor] + " (" + notas[peor][trimestre - 1] + ")");
        }
    }
```

En el menú, `print("7. Peor de un trimestre");`, y en el `switch`, `case 7:` con `opcionPeorDeUnTrimestre(nombres, notas);` y `break;`.

- Es `mejorDelTrimestre` del paso 5 con `<` en lugar de `>`: se supone que el peor es el primero y se cambia cada vez que aparece una nota menor ([apuntes de la UD4, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
- Devuelve la posición, no la nota: con ella, la opción saca el nombre y la nota.

</details>

### 3. La media de un trimestre

Añade a `Notas` el método `public static double mediaDelTrimestre(int[][] notas, int trimestre)`, que devuelve la media de la columna del trimestre, y la opción **«8. Media de un trimestre»**, con el método `static void opcionMediaDeUnTrimestre(int[][] notas)`, que la escribe con un decimal.

**Debe salir**, con los trimestres `1`, `2` y `3`:

```
Media del trimestre 1: 46.7
Media del trimestre 2: 38.9
Media del trimestre 3: 50.3
```

Y con el `5`, `No hay trimestre 5`.

<details>
<summary>Solución</summary>

En `Notas.java`:

```java
    // Devolver la media de un trimestre (1, 2 o 3): la media de su columna
    public static double mediaDelTrimestre(int[][] notas, int trimestre) {
        int col = trimestre - 1;
        int suma = 0;
        for (int pos = 0; pos < notas.length; pos++) {
            suma += notas[pos][col];
        }
        return (double) suma / notas.length;
    }
```

En `Principal.java`:

```java
    static void opcionMediaDeUnTrimestre(int[][] notas) {
        print("Trimestre (1, 2 o 3):");
        int trimestre = getInt();
        if (trimestre < 1 || trimestre > 3) {
            print("No hay trimestre " + trimestre);
        } else {
            print("Media del trimestre " + trimestre + ": "
                    + String.format("%.1f", mediaDelTrimestre(notas, trimestre)));
        }
    }
```

En el menú, `print("8. Media de un trimestre");`, y en el `switch`, `case 8:` con `opcionMediaDeUnTrimestre(notas);` y `break;`.

- `mediaDadasNotas` suma una **fila** (las notas de un estudiante); este suma una **columna** (las notas de un trimestre): la columna queda fija y se recorren las filas, desde la 0 ([apuntes de la UD4, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
- `notas.length` es el número de filas, 25: se divide entre él. Sin `(double)`, la media saldría sin decimales.
- La opción no necesita `nombres`: solo recibe lo que usa.

</details>

### 4. Aprobados en los tres trimestres

Añade a `Notas` el método `public static boolean apruebaTodo(int[] notas)`, que dice si todas las notas de un estudiante son 50 o más, y la opción **«9. Aprobados en los tres trimestres»**, con el método `static void opcionApruebanTodo(String[] nombres, int[][] notas)`, que escribe quién ha aprobado los tres, con sus notas, y cuántos son. Se recorre con `continue`, como el paso 9.

**Debe salir:**

```
Nombre10:[79, 50, 66]
Aprobados en los tres: 1 de 25
```

<details>
<summary>Solución</summary>

En `Notas.java`:

```java
    // ¿Tiene 50 o más en todas sus notas?
    public static boolean apruebaTodo(int[] notas) {
        for (int nota : notas) {
            if (nota < 50) {
                return false;
            }
        }
        return true;
    }
```

En `Principal.java`:

```java
    static void opcionApruebanTodo(String[] nombres, int[][] notas) {
        int cuantos = 0;
        for (int pos = 0; pos < nombres.length; pos++) {
            if (!apruebaTodo(notas[pos])) {
                continue;                   // algún suspenso: pasa al siguiente
            }
            print(nombres[pos] + ":" + Arrays.toString(notas[pos]));
            cuantos++;
        }
        print("Aprobados en los tres: " + cuantos + " de " + nombres.length);
    }
```

En el menú, `print("9. Aprobados en los tres trimestres");`, y en el `switch`, `case 9:` con `opcionApruebanTodo(nombres, notas);` y `break;`.

- `apruebaTodo` recibe **una fila**, como `mediaDadasNotas`. En cuanto encuentra un suspenso, `return false` sale del método; solo llega al `return true` del final si no ha encontrado ninguno ([UD3, apartado 2](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno)).
- `Nombre10` tiene justo un 50 en el segundo trimestre: con `nota <= 50` en el `if`, no saldría nadie.

</details>

### 5. El trimestre escrito de varias formas

Para probar esta y las dos siguientes sin tocar el menú, en `Principal` se añade un método `private static void pruebas()` con las pruebas de cada una, y en el `main` se pone `//` delante de `actividad();` y, debajo, la línea `pruebas();`. Al terminar, se deja el `main` como estaba.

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

- Es `normalizarNombre` con otro patrón: primero se limpia con `replaceAll` y `toLowerCase`, después se comprueba con `matches` y solo entonces se convierte en número ([apuntes de expresiones regulares, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe)).
- `(t|trimestre)?` es «t» o «trimestre», opcional; `[1-3]`, una cifra del 1 al 3 ([apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)). `4` falla por la cifra y `t`, porque le falta.
- `replaceAll("[^0-9]", "")` quita todo lo que no es una cifra: de `trimestre1` queda `1`.

</details>

### 6. Ocultar las notas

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

- `;\\d+` es un `;` seguido de una o más cifras: cada nota con el `;` de delante. Se cambia por `;*`, que vuelve a poner el `;` ([apuntes de expresiones regulares, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- Las cifras del nombre no se tocan, porque no van detrás de un `;`. La cabecera tampoco: detrás de cada `;` hay una `t`.
- Con `\\d` en lugar de `\\d+`, cada cifra sería un trozo aparte y `;60` daría `;*0`.

</details>

### 7. Notas de 0 a 100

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

- `(100|[1-9]?\d)` es el patrón de una nota de 0 a 100 de los [apuntes de expresiones regulares, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica): o «100», o una cifra opcional del 1 al 9 seguida de otra cifra.
- `101` no encaja: no es «100» y tiene tres cifras. `07` tampoco: la primera cifra, si la hay, va del 1 al 9.
- El patrón de la nota se guarda en una variable y se repite al montar el de la línea: así se escribe una sola vez.

</details>

---

## Para ampliar

- **El formato CSV, `split` y los métodos de `String`:** los [apuntes de la UD4](../UD4-arrays-cadenas-y-regex/apuntes.md), apartados 4 y 5. Las matrices, en el apartado 2, y el programa guiado [Matrices](../UD4-arrays-cadenas-y-regex/actividades/A42-matrices.md).
- **Buscar trozos dentro de un texto** (todas las notas de una línea, por ejemplo) se hace con las clases `Pattern` y `Matcher`: [apuntes de expresiones regulares, apartado 3](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#3-buscar-dentro-de-un-texto-pattern-y-matcher).
- **Probar un patrón** antes de ponerlo en el programa: [RegexPlanet](https://www.regexplanet.com/advanced/java/index.html).
