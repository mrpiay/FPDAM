# PROG · Más proyectos · CSV notas: arrays, una matriz y métodos auxiliares

**Para descargar:**

- La [plantilla](01-csv-notas-plantilla.zip): con ella se empieza en el paso 0. Trae la carpeta `csv-notas` con `src/dam/Auxiliar.java`, `src/dam/Principal.java` y `src/dam/notas/Notas.java`; los comentarios `// TODO Paso N` marcan dónde va el código de cada paso.
- El [proyecto terminado](01-csv-notas.zip), tal como queda al final del paso 10, para compararlo con el propio al terminar. `Auxiliar` trae también la solución de «[Hazlo tú](#hazlo-tú)» (`getFloat` y `ejercicio1`). También se descomprime en una carpeta `csv-notas`; para no pisar la propia, va aparte: `unzip /mnt/c/Users/<tu-usuario>/Downloads/01-csv-notas.zip -d ~/dam/prog/terminado`.

Ninguno de los dos zips trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

Está fuera del plan de la evaluación y no se califica: es para practicar más. Se puede hacer al terminar la semana 10 del plan, con los arrays, las matrices y las cadenas ya vistos.

En esta guía se desarrolla **`csv-notas`**, un programa en Java que carga las notas de una clase de 25 estudiantes en los tres trimestres, en formato CSV (*Comma-Separated Values*, valores separados por comas), y responde a las preguntas típicas sobre esas notas:

- ¿Está este nombre en la lista?
- ¿Qué notas tiene este estudiante y cuál es su media?
- ¿Quién tiene la mejor nota de un trimestre?
- ¿Quién es el mejor de cada trimestre y del curso?
- ¿Quién ha aprobado un trimestre?

Es la continuación del programa guiado [Paquetes, carpetas y compilación](../1a-evaluacion/UD1-fundamentos-de-java/actividades/A11-paquetes-y-compilacion.md): el mismo paquete `dam`, con `Principal` y `Auxiliar`, y un paquete nuevo, `dam.notas`, con una clase `Notas`. Cada paso añade a `Notas` un **método auxiliar** que hace una sola cosa, y `Principal` lo usa. Al final, el programa se lee casi como las preguntas de arriba.

Se trabajan las **funciones** de la UD3 (un método auxiliar para cada cosa) y los **arrays y cadenas** de la UD4: arrays, una matriz (un array de dos dimensiones) y métodos de `String`. Además, usa las excepciones (`try-catch`), `break` y `continue` de la UD2.

### Los datos

Los datos van en formato CSV ([apuntes de la UD4, apartado 5](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv)): una línea de cabecera y una línea por estudiante, con los campos separados por `;`. No hay archivo: el programa genera las líneas en el paso 1, con notas al azar, y empiezan así:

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
3. **Responde a cada pregunta** con un método auxiliar de `Notas`, que recibe esos arrays y devuelve una posición o un número; `Principal` escribe el resultado (pasos 3 a 6 y 9).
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
| `src/dam/Auxiliar.java` | `print`, `getInt` y `getString` (lee una línea de texto), como en el programa de paquetes. Ya está hecho | 8 |
| `src/dam/Principal.java` | El `main`, que elige qué se ejecuta; `actividad()`, con el programa, y los métodos de cada opción | todos |
| `src/dam/notas/Notas.java` | Los métodos auxiliares; los comentarios `// TODO Paso N` marcan dónde va cada uno | 1 a 6 |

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

- Los dos paquetes van cada uno en su carpeta: `dam` en `src/dam` y `dam.notas` en `src/dam/notas`. Por eso `javac` recibe las dos carpetas ([UD1, «Paquetes, carpetas y compilación»](../1a-evaluacion/UD1-fundamentos-de-java/apuntes.md#paquetes-carpetas-y-compilación)).
- El `main` de la plantilla solo **elige qué se ejecuta**: llama a `actividad()`, un método privado donde va el programa. La línea `// ejercicio1();` es para el ejercicio de tablas de «[Hazlo tú](#hazlo-tú)»: para ejecutar otra cosa, se pone `//` delante de una línea y se quita de la otra.
- `actividad()` es `private`: solo se usa desde `Principal`. Es `static` porque la llama el `main`, que también lo es ([UD3, apartado 1](../1a-evaluacion/UD3-funciones/apuntes.md#1-qué-es-una-función-método)). **Todo lo que los pasos dicen que va «en `actividad()`» va dentro de ese método.**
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
- *`code: command not found`*: VS Code no está conectado a Ubuntu; se repasa la guía de SI [«Ubuntu Linux, WSL, Java y VS Code»](../../SI/1a-evaluacion/UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md).

---

## Paso 1 · Generar el CSV

**Qué se consigue.** Las líneas del CSV en un array, la cabecera y una línea por estudiante con sus tres notas, impresas de dos formas.

**Lo que hay que saber.**

- Las notas se inventan al azar con `Random`. `azar.nextInt(101)` da un entero de 0 a 100. La **semilla** hace que en todos los ordenadores salgan las mismas notas, las de esta guía ([apuntes de la UD4, apartado 5](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv)).
- El array tiene una posición más que estudiantes: la 0 es la cabecera y cada una de las demás, un estudiante.
- `String.format` monta cada línea: `%02d` escribe el número con dos cifras, `01` ([apartado 4](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string)).
- Hay dos formas de recorrer el array ([apartado 1](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays)). Un `for` con posiciones puede empezar en `pos = 1` para saltarse la cabecera, que está en `lineas[0]`. Un **for-each** da cada línea en `linea`, sin posiciones, y las da todas, también la cabecera.
- `import static dam.notas.Notas.*;` permite llamar a los métodos de `Notas` sin escribir `Notas.` delante, como `import static dam.Auxiliar.*;` con `print`.

**Qué hay que hacer.**

En `Notas.java`, en lugar de `// TODO Paso 1: generarLineas`:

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

Y el import que usa, debajo de `package dam.notas;`:

```java
import java.util.Random;
```

En `Principal.java`, debajo de `package dam;`, importa los métodos de `Notas`:

```java
import static dam.notas.Notas.*;
```

Y en `actividad()`, en lugar de `// TODO Paso 1: generar las líneas del CSV`:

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

- *`cannot find symbol` en `Random`*: falta `import java.util.Random;` en `Notas.java`.
- *`cannot find symbol` en `generarLineas`*: falta `import static dam.notas.Notas.*;` en `Principal.java`, o no se ha compilado `src/dam/notas/*.java`.
- *Salen otras notas*: la semilla no es `2627`, o se ha cambiado el `101` o el orden de `t1`, `t2` y `t3`.
- *Sale `Nombre1` en lugar de `Nombre01`*: se ha escrito `%d` en lugar de `%02d`.
- *El método 1 imprime también la cabecera*: el `for` empieza en `pos = 0`; tiene que empezar en `1`.

---

## Paso 2 · Partir las líneas y cargar los arrays

**Qué se consigue.** Las líneas pasadas a dos estructuras con las que se puede trabajar: un array con los nombres y una matriz con las notas.

**Lo que hay que saber.**

- Cada línea se parte por los `;` con `split`. Los campos son texto: se limpian con `trim()` y se convierten en número con `Integer.parseInt` ([apuntes de la UD4, apartado 4](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string)):

  ```java
  String[] campos = "Nombre01;11;60;16".split(";");
  // campos[0] es "Nombre01", campos[1] es "11", campos[2] es "60" y campos[3] es "16"
  ```

- Las notas van en una **matriz** o tabla ([apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)): una fila por estudiante y una columna por trimestre, en el mismo orden que `nombres`. `notas[0][1]` es la nota del segundo trimestre del primer estudiante, 60.
- `cargarNombres` empieza en `pos = 1` para saltarse la cabecera (`lineas[0]`). Por eso el array tiene `lineas.length - 1` posiciones y se rellena en `pos - 1`.
- `cargarNotas` saca del propio CSV el tamaño de la tabla: tantas filas como líneas sin la cabecera y tantas columnas como campos tiene la cabecera, menos el nombre: `nombre;t1;t2;t3` son 4 campos, 3 notas. Así sirve para cualquier número de estudiantes y de trimestres.
- El `for` de fuera recorre las filas, desde la línea 1 (sin la cabecera), y el de dentro, las columnas. La nota de la columna `col` está en el campo `col + 1`, porque el campo 0 es el nombre.
- `Arrays.toString` convierte un array en texto ([apartado 3](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#3-la-clase-arrays)). El for-each de `notas` da cada **fila** de la tabla: `nota` es un `int[]`, las tres notas de un estudiante.

**Qué hay que hacer.**

En `Notas.java`, en lugar de `// TODO Paso 2: cargarNombres y cargarNotas`:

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

- `equalsIgnoreCase` compara sin distinguir mayúsculas: `nombre02` es igual que `Nombre02` ([apuntes de la UD4, apartado 4](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string)). `trim()` quita los espacios del principio y del final de lo escrito.
- El método devuelve la posición en cuanto lo encuentra, o `-1` si no está ([UD3, apartado 2](../1a-evaluacion/UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno)).
- Las posiciones empiezan en 0: `Nombre01` está en la posición 0.
- El `pos` de este paso no choca con los de los pasos 1 y 2: aquellos se declaran dentro de su `for` y solo existen en ese bucle.

**Qué hay que hacer.**

En `Notas.java`, en lugar de `// TODO Paso 3: buscarPosNombre`:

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

- `mediaDadasNotas` recibe **una fila** de la tabla, las notas de un estudiante, como `notas[0]`. El for-each da cada nota ([apuntes de la UD4, apartado 1](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays)).
- `(double)` convierte la suma en decimal antes de dividir: sin él, `int / int` da una división entera y se pierden los decimales.
- `mediaDadoNombre` recibe el CSV y la posición que da `buscarPosNombre`. Si es `-1`, avisa y devuelve `-1`. Si no, carga la tabla con `cargarNotas` y **reutiliza** `mediaDadasNotas` con la fila de esa posición ([UD3, apartado 1](../1a-evaluacion/UD3-funciones/apuntes.md#1-qué-es-una-función-método)).
- `mediaDadoNombre` escribe con `print`, que está en `Auxiliar`, otro paquete: `Notas` necesita su propio `import static dam.Auxiliar.*;`.
- `String.format("%.1f", …)` da el número con un decimal.

**Qué hay que hacer.**

En `Notas.java`, en lugar de `// TODO Paso 4: mediaDadasNotas y mediaDadoNombre`:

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

- Se busca el máximo de una **columna** de la tabla ([apuntes de la UD4, apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)): el trimestre 1 es la columna 0, así que la columna es `trimestre - 1`.
- Se guarda la **posición** del mejor: con ella se saben el nombre (`nombres[mejor]`) y la nota (`notas[mejor][col]`). Se empieza suponiendo que el mejor es el primero y se compara con los demás ([apartado 1](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays)).
- Antes de llamar al método, `actividad()` comprueba que el trimestre existe: con un `5`, `notas[mejor][4]` se saldría de la tabla.

**Qué hay que hacer.**

En `Notas.java`, en lugar de `// TODO Paso 5: mejorDelTrimestre`:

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

- El mejor del curso es el de mejor media: un método nuevo que **reutiliza** `mediaDadasNotas`, del paso 4, con cada fila de la tabla ([UD3, apartado 1](../1a-evaluacion/UD3-funciones/apuntes.md#1-qué-es-una-función-método)).
- Los tres trimestres salen de un bucle que **reutiliza** `mejorDelTrimestre` con `t` = 1, 2 y 3.
- El bucle usa `t` y no `trimestre`, porque `trimestre` ya existe en `actividad()`: es el del paso 5. El `int mejor` del bucle solo existe dentro de él; el del curso se llama `mejorCurso` ([UD3, apartado 3](../1a-evaluacion/UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito)).

**Qué hay que hacer.**

En `Notas.java`, en lugar de `// TODO Paso 6: mejorDelCurso`:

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

- Hasta ahora, `actividad()` lo hace todo seguido y una sola vez. Con el menú, cada pregunta de los pasos 3 a 6 pasa a **su propio método**, que solo se ejecuta cuando se elige su opción. Cada uno recibe como parámetros los datos que usa: solo ve lo que recibe entre paréntesis ([UD3, apartado 2](../1a-evaluacion/UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno)).
- Los métodos de las opciones van sin `public`: no hace falta usarlos fuera de su paquete ([UD3, apartado 1](../1a-evaluacion/UD3-funciones/apuntes.md#1-qué-es-una-función-método)).
- `opcionNotasDeUnEstudiante` junta los pasos 3 y 4: busca el nombre y muestra sus notas y su media. Usa `mediaDadasNotas`, porque la tabla de notas ya está cargada; `mediaDadoNombre` se queda en `Notas`, aunque el menú no la use.
- Ahora son **25 estudiantes**. Los datos se generan y se cargan **una sola vez**, al principio; el menú solo los consulta. Lo que se imprimía en los pasos 1 y 2 servía para comprobarlos y ya no hace falta.
- `do-while` repite el menú mientras la opción no sea 0; como la condición va al final, el menú sale al menos una vez. Cada `case` llama al método de su opción y termina con `break` ([UD2, apartados 1 y 2](../1a-evaluacion/UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for)). Así, `actividad()` se lee como una lista de lo que hace el programa.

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

- `Integer.parseInt("hola")` lanza una excepción, `NumberFormatException`, y como nadie la recoge el programa termina. `try-catch` la recoge: si se lanza dentro del `try`, se ejecuta el `catch` y el programa sigue ([UD2, apartado 4](../1a-evaluacion/UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch)).
- Para volver a preguntar hasta que el dato sea bueno, se usa un bucle sin fin, `while (true)`, del que se sale con `break` en cuanto el número es válido ([UD2, «Leer un número hasta que sea válido»](../1a-evaluacion/UD2-control-de-flujo-y-excepciones/apuntes.md#leer-un-número-hasta-que-sea-válido)).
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

- Se recorre la columna del trimestre y se saltan los suspensos con `continue`. `continue` pasa a la siguiente vuelta del bucle sin hacer lo que queda de esta; `break`, en cambio, termina el bucle entero ([UD2, apartado 3](../1a-evaluacion/UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return)).
- Con un suspenso, `continue` se salta el `print` y el `aprobados++`: solo se muestran y se cuentan los aprobados.
- `return` termina el método en ese momento: si el trimestre no existe, no se hace nada más ([UD3, apartado 1](../1a-evaluacion/UD3-funciones/apuntes.md#1-qué-es-una-función-método)).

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

## Paso 10 · Comprobar todo

**Qué se consigue.** La seguridad de que todo el programa funciona, pasando de nuevo las pruebas de los pasos 7, 8 y 9 con el programa terminado.

**Lo que hay que saber.**

- Cada fila de las tablas de los pasos 7, 8 y 9 es un **caso de prueba**: lo que se elige, lo que se escribe y lo que tiene que salir ([UD2, apartado 5](../1a-evaluacion/UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa)).
- Un cambio en un paso puede romper lo de otro: por eso se repiten todas, no solo las del último paso.
- Las pruebas incluyen datos que no son válidos (un nombre que no está, un trimestre que no existe, un texto en lugar de un número): el programa tiene que avisar, no romperse.

**Qué hay que hacer.**

1. Desde la carpeta `csv-notas`, compila y ejecuta:

   ```bash
   javac -d bin src/dam/*.java src/dam/notas/*.java
   java -cp bin dam.Principal
   ```

2. Pasa otra vez, una detrás de otra y sin cerrar el programa, las tablas de los pasos 7, 8 y 9.
3. Compara tus tres archivos con los del [proyecto terminado](01-csv-notas.zip).

**Comprueba que…** con `1` y `nombre07`, `2` y `Nombre22`, `3` y `2`, `4`, `5` y `1`, `9`, `hola`, y `0`, cada opción da lo de su tabla y el menú vuelve a salir después de cada una, hasta que `0` escribe `Hasta luego` y el programa termina.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `cannot find symbol` en `Random`, `Arrays` o `print` | Falta su import: `import java.util.Random;` y `import static dam.Auxiliar.*;` en `Notas.java`, `import java.util.Arrays;` en `Principal.java` (pasos 1, 2 y 4) |
| `cannot find symbol` en un método de `Notas` | Falta `import static dam.notas.Notas.*;` en `Principal.java`, o no se ha compilado `src/dam/notas/*.java` (paso 1) |
| `Error: Could not find or load main class dam.Principal` | Se ejecuta desde la carpeta `csv-notas` y con el nombre completo: `java -cp bin dam.Principal` (paso 0) |
| `NumberFormatException: For input string: "t1"` | Un bucle de carga empieza en `0` y convierte la cabecera: empieza en `1` (paso 2) |
| `ArrayIndexOutOfBoundsException` | Una posición se sale del array: se revisan `pos - 1`, `fila - 1`, `col + 1` y que la columna sea `trimestre - 1` (pasos 2 y 5) |
| Sale algo como `[I@1b6d3586` | Se escribe un array sin `Arrays.toString` (paso 2) |
| `variable … is already defined` | Hay dos variables con el mismo nombre en `actividad()`: `pos` va dentro de su `for`, y el bucle de los trimestres usa `t` (pasos 3 y 6) |
| La media sale sin decimales (`24.0`) | Falta `(double)` antes de dividir (paso 4) |
| Al elegir una opción sale también la siguiente | Falta un `break` en el `switch` (paso 7) |
| Con un texto en el menú, `NumberFormatException` | `getInt` todavía no tiene el `try-catch` del paso 8 |
| Las tildes salen mal en la terminal de Windows («Opci�n») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin dam.Principal`; en la terminal de Ubuntu salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| Compila sin errores y, al arrancar, dice que hay 25 estudiantes (paso 7) |  |
| `Notas` tiene los métodos auxiliares de los pasos 1 a 6 y `Principal` los usa |  |
| Encuentra un nombre aunque cambien las mayúsculas o haya espacios, y dice si no está (paso 3) |  |
| Muestra las notas y la media de un estudiante, con un decimal (pasos 4 y 7) |  |
| Dice el mejor de un trimestre y avisa si el trimestre no existe (paso 5) |  |
| Muestra los mejores de cada trimestre y del curso (paso 6) |  |
| El menú repite hasta elegir 0 (paso 7) |  |
| Si se escribe algo que no es un número, avisa y vuelve a preguntar (paso 8) |  |
| Lista los aprobados de un trimestre y dice cuántos son (paso 9) |  |

---

## Hazlo tú

Un ejercicio de tablas en el mismo proyecto, para comprobar que se ha entendido la matriz. Se hace **sin copiar**; la solución está en el desplegable, para comprobarla después.

**Enunciado.** En `Auxiliar.java`:

1. Debajo de `getInt`, añade `public static double getFloat()`, que lee un número con decimales (un `double`). El número se escribe con punto: `2.5`.
2. Debajo de `getString`, añade este método y completa cada comentario con su código:

   ```java
       public static void ejercicio1() {
           print("Ejercicio 1: tablas");

           // Crea una tabla de números decimales (double) con 3 filas y 2 columnas

           // Pon todos los valores de la tabla a -1

           // Pide al usuario (con print("Dame número:")) el valor de la primera columna y última fila
           // y guárdalo en la tabla

           // Muestra el valor guardado desde la tabla

           // Calcula y muestra la suma de todos los valores de la primera fila

           // Calcula y muestra la suma de todos los valores de la segunda columna

       }
   ```

Para ejecutarlo, en el `main` pon `//` delante de `actividad();` y quítalo de `ejercicio1();`. Al terminar, se deja como estaba.

**Pista.** `getFloat` es igual que `getInt` antes del paso 8, con `Double.parseDouble` en lugar de `Integer.parseInt`. Las filas van de 0 a 2 y las columnas, de 0 a 1: se recorren con `< tabla.length` (filas) y `< tabla[0].length` (columnas). La suma de una fila deja la fila fija y recorre las columnas; la de una columna, al revés, como `mejorDelTrimestre` del paso 5. Para mostrar un número con `print`, se convierte en texto con `String.valueOf(…)` o sumándolo a un texto: `print("" + suma)`.

**Debe salir**, si se escribe `5`:

```
Ejercicio 1: tablas
Dame número:
5
5.0
-2.0
-3.0
```

`5` es lo que se escribe; `5.0`, el valor leído de la tabla (un `double` se muestra con decimal). `-2.0` es la suma de la primera fila (dos `-1`), y `-3.0`, la de la segunda columna (tres `-1`, porque el 5 está en la primera columna).

<details>
<summary>Solución</summary>

En `Auxiliar.java`, debajo de `getInt`:

```java
    public static double getFloat() {
        return Double.parseDouble(teclado.nextLine().trim());
    }
```

Y debajo de `getString`:

```java
    public static void ejercicio1() {
        print("Ejercicio 1: tablas");

        // Crea una tabla de números decimales (double) con 3 filas y 2 columnas
        double[][] tabla = new double[3][2];

        // Pon todos los valores de la tabla a -1
        for (int fila = 0; fila < tabla.length; fila++) {
            for (int col = 0; col < tabla[0].length; col++) {
                tabla[fila][col] = -1;
            }
        }

        // Pide al usuario el valor de la primera columna y última fila
        // y guárdalo en la tabla
        print("Dame número:");
        tabla[2][0] = getFloat();

        // Muestra el valor guardado desde la tabla
        print(String.valueOf(tabla[2][0]));

        // Calcula y muestra la suma de todos los valores de la primera fila
        double suma = 0;
        for (int col = 0; col < tabla[0].length; col++) {
            suma += tabla[0][col];
        }
        print(String.valueOf(suma));

        // Calcula y muestra la suma de todos los valores de la segunda columna
        suma = 0;
        for (int fila = 0; fila < tabla.length; fila++) {
            suma += tabla[fila][1];
        }
        print(String.valueOf(suma));
    }
```

- `new double[3][2]` crea la tabla con todos los valores a `0.0`; los dos `for` anidados los ponen a `-1` ([apuntes de la UD4, apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
- La primera columna es la 0 y la última fila, la 2: `tabla[2][0]`.
- La primera fila es `tabla[0][…]`, con la columna variando; la segunda columna es `tabla[…][1]`, con la fila variando. `suma` se pone a 0 antes de la segunda suma.
- Con un texto o con una coma (`2,5`), `getFloat` lanza `NumberFormatException`: no tiene el `try-catch` del paso 8.

</details>

---

## Más práctica

Cuatro opciones nuevas para el menú del proyecto terminado, con lo ya visto en los pasos. Cada una se añade como la opción 5 del paso 9: su línea en el menú de `actividad()`, su `case` en el `switch` (antes de `case 0:`) y su método en `Principal`; los que se piden en `Notas` van al final de la clase. Se numeran 6, 7, 8 y 9. Primero se resuelve sin mirar; la solución está en el desplegable.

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

- Es `opcionAprobados` con la condición contraria: lo contrario de `< 50` es `>= 50`. Con `> 50`, quien tiene justo un 50 saldría como suspenso ([UD2, apartado 3](../1a-evaluacion/UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return)).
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

- Es `mejorDelTrimestre` del paso 5 con `<` en lugar de `>`: se supone que el peor es el primero y se cambia cada vez que aparece una nota menor ([apuntes de la UD4, apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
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

- `mediaDadasNotas` suma una **fila** (las notas de un estudiante); este suma una **columna** (las notas de un trimestre): la columna queda fija y se recorren las filas, desde la 0 ([apuntes de la UD4, apartado 2](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones)).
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

- `apruebaTodo` recibe **una fila**, como `mediaDadasNotas`. En cuanto encuentra un suspenso, `return false` sale del método; solo llega al `return true` del final si no ha encontrado ninguno ([UD3, apartado 2](../1a-evaluacion/UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno)).
- `Nombre10` tiene justo un 50 en el segundo trimestre: con `nota <= 50` en el `if`, no saldría nadie.

</details>

---

## Para ampliar

- **Comprobar las líneas del CSV antes de cargarlas y entender un nombre escrito de otra forma** («nombre 7»): la continuación, [Expresiones regulares en «CSV notas»](02-csv-notas-regex.md), parte de este proyecto terminado.
- **El formato CSV, `split` y los métodos de `String`:** los [apuntes de la UD4](../1a-evaluacion/UD4-arrays-cadenas-y-regex/apuntes.md), apartados 4 y 5. Las matrices, en el apartado 2, y el programa guiado [Matrices](../1a-evaluacion/UD4-arrays-cadenas-y-regex/actividades/A42-matrices.md).
