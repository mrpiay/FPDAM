# PROG · A41 · Arrays: las ausencias de la semana

**Para descargar:** el [proyecto terminado](A41-arrays-ausencias.zip), con la carpeta `ausencias` y sus dos clases, `Datos.java` y `Operaciones.java`, completas, para compararlo con el propio al terminar. Se compila y se ejecuta con los comandos del paso 1.

## Introducción

En esta guía se desarrolla **`ausencias`**, un programa en Java que apunta las ausencias de un grupo de 10 estudiantes de lunes a viernes y muestra quién faltó cada día.

El objetivo no es solo que el programa funcione, sino repasar los **arrays de una y dos dimensiones** y los **métodos**, y entender por qué cada parte va donde va. Los datos van en una clase y las operaciones en otra.

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**.

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué hace el programa, dónde se guardan los datos y cómo se reparte el código.
- **Parte 2. Implementación paso a paso:** se crea el proyecto y se escribe cada parte. Después de cada paso se compila y se comprueba la salida.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Dónde se guardan los datos](#2-dónde-se-guardan-los-datos)
  - [3. Cómo se organiza el código](#3-cómo-se-organiza-el-código)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 1 · Crear el proyecto](#paso-1--crear-el-proyecto)
  - [Paso 2 · Los datos](#paso-2--los-datos)
  - [Paso 3 · Buscar un estudiante y un día](#paso-3--buscar-un-estudiante-y-un-día)
  - [Paso 4 · Poner una ausencia](#paso-4--poner-una-ausencia)
  - [Paso 5 · Imprimir los ausentes de un día](#paso-5--imprimir-los-ausentes-de-un-día)
  - [Paso 6 · El array no crece](#paso-6--el-array-no-crece)
- [Si algo falla](#si-algo-falla)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

El programa tiene tres operaciones:

| Operación | Ejemplo | Resultado |
|---|---|---|
| Buscar un estudiante | `"Brais"` | Su posición en la lista: `1` |
| Poner una ausencia | Ana falta el lunes | Queda apuntado. Si el estudiante o el día no existen, avisa con `false` |
| Imprimir los ausentes de un día | El lunes | `Ana` e `Iria`, o `Nadie` si no faltó nadie |

Los días se escriben con su letra: `L`, `M`, `X`, `J` y `V`.

No hay menú: el `main` llama a las operaciones con datos de prueba e imprime lo que devuelven. Así se comprueba cada operación en cuanto se escribe.

## 2. Dónde se guardan los datos

Hay tres arrays:

| Array | Tipo | Contenido |
|---|---|---|
| `estudiantes` | `String[]`, de una dimensión | Los 10 nombres |
| `dias` | `String[]`, de una dimensión | `"L"`, `"M"`, `"X"`, `"J"` y `"V"` |
| `ausencias` | `boolean[][]`, de dos dimensiones | Una fila por estudiante y una columna por día |

`ausencias[e][d]` es `true` si el estudiante de la posición `e` de `estudiantes` faltó el día de la posición `d` de `dias`. Las **posiciones** unen los tres arrays: la fila 6 de `ausencias` es Iria porque `estudiantes[6]` es `"Iria"`, y la columna 0 es el lunes porque `dias[0]` es `"L"`.

Así queda `ausencias` cuando Ana e Iria faltan el lunes y Brais el miércoles:

| | 0 · L | 1 · M | 2 · X | 3 · J | 4 · V |
|---|---|---|---|---|---|
| 0 · Ana | `true` | `false` | `false` | `false` | `false` |
| 1 · Brais | `false` | `false` | `true` | `false` | `false` |
| 2 · Carla | `false` | `false` | `false` | `false` | `false` |
| … | | | | | |
| 6 · Iria | `true` | `false` | `false` | `false` | `false` |
| … | | | | | |

Al crear un array de `boolean`, todas las casillas valen `false`: al principio, nadie ha faltado.

## 3. Cómo se organiza el código

El código va en dos clases del paquete `ausencias`:

```
ausencias/
└── src/
    └── ausencias/
        ├── Datos.java         la clase de datos: los tres arrays
        └── Operaciones.java   la clase de operaciones: los métodos y el main
```

| Clase | Qué hace |
|---|---|
| `Datos` | Solo **guarda** la información. No tiene métodos |
| `Operaciones` | **Trabaja** con esa información: buscar, poner una ausencia e imprimir. Tiene el `main` |

- Desde `Operaciones`, los arrays se usan con el nombre de la clase delante: `Datos.estudiantes`, `Datos.dias` y `Datos.ausencias`. No hace falta `import` porque las dos clases están en el mismo paquete.
- Los arrays y los métodos son `static`: se usan sin crear objetos.

| Método | Qué recibe | Qué devuelve |
|---|---|---|
| `buscarEstudiante` | Un nombre | Su posición en `Datos.estudiantes`, o `-1` si no está |
| `buscarDia` | Un día | Su posición en `Datos.dias`, o `-1` si no está |
| `ponerAusencia` | Un nombre y un día | `true` si pone la ausencia, `false` si el estudiante o el día no existen |
| `imprimirAusentes` | Un día | Nada (`void`): imprime los ausentes |
| `nuevoEstudiante` | Un nombre | Nada (`void`): añade el estudiante, con su fila de ausencias (paso 6) |

`ponerAusencia` e `imprimirAusentes` reciben el nombre y el día como texto, y usan `buscarEstudiante` y `buscarDia` para convertirlos en una fila y una columna de `ausencias`.

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto

**Qué se consigue.** La carpeta del proyecto, con la del paquete dentro, y los dos comandos con los que se compila y se ejecuta.

**Lo que hay que saber.**

- `mkdir -p` crea `ausencias`, `src` y la carpeta del paquete de una vez.
- `src/ausencias/*.java` compila las dos clases a la vez.
- La clase que se ejecuta es `Operaciones`, porque es la que tiene el `main` ([UD1, apartado 2](../../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar)).

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/ausencias/src/ausencias
cd ~/dam/prog/ausencias
code .
```

Desde la carpeta `ausencias/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/ausencias/*.java
java -cp bin ausencias.Operaciones
```

Todavía no hay nada que compilar: las clases se crean en el paso 2.

**Comprueba que…** desde la carpeta `ausencias/`, `ls -R` muestra la carpeta del paquete, todavía vacía:

```
.:
src

./src:
ausencias

./src/ausencias:
```

---

## Paso 2 · Los datos

**Qué se consigue.** La clase `Datos`, con los tres arrays, y un `main` de prueba que muestra lo que mide cada uno.

**Lo que hay que saber.**

- `estudiantes` y `dias` se declaran y se inicializan a la vez, con los valores entre llaves ([apuntes, apartado 1](../apuntes.md#1-arrays)).
- `ausencias` se crea con `new`, y su tamaño sale de los otros dos arrays: `estudiantes.length` filas (10) y `dias.length` columnas (5). Si se añade un estudiante, la tabla crece sola, sin cambiar ningún número ([apuntes, apartado 2](../apuntes.md#2-matrices-arrays-de-dos-dimensiones)).

**Qué hay que hacer.**

Crea `src/ausencias/Datos.java`:

```java
package ausencias;

// Clase de datos: solo guarda la información, sin operaciones
public class Datos {

    // Los 10 estudiantes del grupo
    static String[] estudiantes = {"Ana", "Brais", "Carla", "Daniel", "Elena",
                                   "Fran", "Iria", "Lucas", "Noa", "Xoán"};

    // Los días de la semana, de lunes a viernes
    static String[] dias = {"L", "M", "X", "J", "V"};

    // Las ausencias de la semana: una fila por estudiante y una columna por día.
    // ausencias[e][d] es true si el estudiante de la posición e faltó el día d.
    // Al crearlo, todas las casillas valen false: nadie ha faltado.
    static boolean[][] ausencias = new boolean[estudiantes.length][dias.length];
}
```

Para comprobar los datos, crea `src/ausencias/Operaciones.java` con un `main` de prueba:

```java
package ausencias;

// Clase de operaciones: trabaja con los arrays de la clase Datos
public class Operaciones {

    public static void main(String[] args) {
        System.out.println(Datos.estudiantes.length); // 10
        System.out.println(Datos.dias.length);        // 5
        System.out.println(Datos.ausencias.length);   // 10: las filas
        System.out.println(Datos.ausencias[0].length); // 5: las columnas
        System.out.println(Datos.ausencias[0][0]);    // false
    }
}
```

**Comprueba que…** al compilar y ejecutar, sale:

```
10
5
10
5
false
```

`Datos.ausencias.length` es el número de filas, y `Datos.ausencias[0].length`, lo que mide la fila 0, es decir, el número de columnas.

---

## Paso 3 · Buscar un estudiante y un día

**Qué se consigue.** Dos métodos que convierten un nombre y un día en su posición dentro de su array.

**Lo que hay que saber.**

- Los dos hacen lo mismo con arrays distintos: recorrer el array con un índice y comparar cada elemento con el que se busca ([apuntes, apartado 1](../apuntes.md#1-arrays)).
- En cuanto lo encuentra, `return e;` devuelve la posición y **sale del método**: no sigue mirando el resto.
- El `return -1;` del final solo se alcanza si el bucle termina sin encontrarlo. `-1` no puede ser una posición, así que sirve para decir «no está».
- Los textos se comparan con `equalsIgnoreCase`, nunca con `==`. `equalsIgnoreCase` no distingue mayúsculas de minúsculas: `"noa"` encuentra a `"Noa"` ([apuntes, apartado 4](../apuntes.md#4-cadenas-string)).

**Qué hay que hacer.**

En `Operaciones.java`, encima del `main`, añade los dos métodos de búsqueda:

```java
    // Devuelve la posición del estudiante en Datos.estudiantes, o -1 si no está.
    // No distingue mayúsculas de minúsculas: "ana" encuentra a "Ana".
    static int buscarEstudiante(String nombre) {
        for (int e = 0; e < Datos.estudiantes.length; e++) {
            if (Datos.estudiantes[e].equalsIgnoreCase(nombre)) {
                return e;
            }
        }
        return -1;
    }

    // Devuelve la posición del día ("L", "M", "X", "J" o "V") en Datos.dias, o -1 si no está.
    static int buscarDia(String dia) {
        for (int d = 0; d < Datos.dias.length; d++) {
            if (Datos.dias[d].equalsIgnoreCase(dia)) {
                return d;
            }
        }
        return -1;
    }
```

Cambia las líneas del `main` por estas:

```java
    // Prueba las operaciones. A la derecha, lo que debe salir.
    public static void main(String[] args) {
        // Buscar estudiantes y días
        System.out.println("Brais está en la posición " + buscarEstudiante("Brais")); // 1
        System.out.println("noa está en la posición " + buscarEstudiante("noa"));     // 8
        System.out.println("Pepe está en la posición " + buscarEstudiante("Pepe"));   // -1
        System.out.println("X es el día " + buscarDia("X"));                          // 2
        System.out.println("S es el día " + buscarDia("S"));                          // -1
    }
```

**Comprueba que…** sale:

```
Brais está en la posición 1
noa está en la posición 8
Pepe está en la posición -1
X es el día 2
S es el día -1
```

---

## Paso 4 · Poner una ausencia

**Qué se consigue.** Un método que marca en la tabla que un estudiante ha faltado un día, y avisa con `false` si el estudiante o el día no existen.

**Lo que hay que saber.**

- Primero convierte el nombre en una fila (`e`) y el día en una columna (`d`), con los métodos del paso 3.
- Si cualquiera de los dos es `-1` (`||` es «o»), no hay casilla que marcar: devuelve `false` sin tocar la tabla. Sin esa comprobación, `Datos.ausencias[-1][0]` daría el error `ArrayIndexOutOfBoundsException` ([apuntes, apartado 1](../apuntes.md#1-arrays)).
- Si los dos existen, pone `true` en la casilla de esa fila y esa columna ([apuntes, apartado 2](../apuntes.md#2-matrices-arrays-de-dos-dimensiones)).

**Qué hay que hacer.**

Debajo de `buscarDia`, añade:

```java
    // Pone una ausencia al estudiante en ese día.
    // Devuelve true si la pone, y false si el estudiante o el día no existen.
    static boolean ponerAusencia(String nombre, String dia) {
        int e = buscarEstudiante(nombre);
        int d = buscarDia(dia);
        if (e == -1 || d == -1) {
            return false;
        }
        Datos.ausencias[e][d] = true;
        return true;
    }
```

Al final del `main`, añade:

```java
        // Poner ausencias
        System.out.println(ponerAusencia("Ana", "L"));   // true
        System.out.println(ponerAusencia("Iria", "L"));  // true
        System.out.println(ponerAusencia("Brais", "X")); // true
        System.out.println(ponerAusencia("Pepe", "L"));  // false: Pepe no está
        System.out.println(ponerAusencia("Ana", "S"));   // false: S no es un día
```

**Comprueba que…** debajo de lo del paso 3, sale:

```
true
true
true
false
false
```

---

## Paso 5 · Imprimir los ausentes de un día

**Qué se consigue.** Un método que escribe quién faltó un día, o «Nadie», y la salida completa del programa.

**Lo que hay que saber.**

- Si el día no existe, lo dice y sale con `return;`: en un método `void`, `return` sin valor termina el método.
- La **columna queda fija** (`d`) y se recorren las **filas**, una por estudiante: es lo que se hace para sumar una columna de una matriz ([apuntes, apartado 2](../apuntes.md#2-matrices-arrays-de-dos-dimensiones)), pero en lugar de sumar se imprime. El programa siguiente, [Matrices](A42-matrices.md#paso-5--sumar-la-segunda-columna), lo hace con números.
- `if (Datos.ausencias[e][d])` ya pregunta si es `true`: no hace falta escribir `== true`.
- La fila `e` de `ausencias` y la posición `e` de `estudiantes` son la misma persona, así que el nombre sale de `Datos.estudiantes[e]`.
- `cuantos` cuenta los ausentes. Si al acabar el bucle sigue en 0, no faltó nadie.

**Qué hay que hacer.**

Debajo de `ponerAusencia`, añade:

```java
    // Imprime los estudiantes ausentes en ese día, uno por línea,
    // o «Nadie» si no falta nadie. Si el día no existe, lo dice.
    static void imprimirAusentes(String dia) {
        int d = buscarDia(dia);
        if (d == -1) {
            System.out.println("El día " + dia + " no existe");
            return;
        }
        System.out.println("Ausentes el " + Datos.dias[d] + ":");
        int cuantos = 0;
        for (int e = 0; e < Datos.estudiantes.length; e++) {
            if (Datos.ausencias[e][d]) {
                System.out.println("  " + Datos.estudiantes[e]);
                cuantos++;
            }
        }
        if (cuantos == 0) {
            System.out.println("  Nadie");
        }
    }
```

Al final del `main`, añade:

```java
        // Imprimir ausentes
        imprimirAusentes("L"); // Ausentes el L:   Ana   Iria
        imprimirAusentes("X"); // Ausentes el X:   Brais
        imprimirAusentes("V"); // Ausentes el V:   Nadie
        imprimirAusentes("S"); // El día S no existe
```

**Comprueba que…** la salida completa es:

```
Brais está en la posición 1
noa está en la posición 8
Pepe está en la posición -1
X es el día 2
S es el día -1
true
true
true
false
false
Ausentes el L:
  Ana
  Iria
Ausentes el X:
  Brais
Ausentes el V:
  Nadie
El día S no existe
```

| Líneas | Qué se comprueba |
|---|---|
| 1 a 5 | `buscarEstudiante` y `buscarDia`: uno que está, uno en minúsculas y uno que no está |
| 6 a 10 | `ponerAusencia`: tres ausencias correctas, un estudiante que no existe y un día que no existe |
| 11 en adelante | `imprimirAusentes`: un día con dos ausentes, uno con uno, uno sin nadie y un día que no existe |

---

## Paso 6 · El array no crece

**Qué se consigue.** Sara se incorpora al grupo. Se comprueba que en `estudiantes` no cabe nadie más, y un método la añade copiando los arrays en otros más grandes.

**Lo que hay que saber.**

- Un array tiene **tamaño fijo**: el que se le da al crearlo. `estudiantes` se creó con 10 nombres, así que sus posiciones van de 0 a 9 y no se le pueden añadir más ([apuntes, «Estático y dinámico: el array no crece»](../apuntes.md#estático-y-dinámico-el-array-no-crece)).
- Escribir fuera de esas posiciones no alarga el array: `Datos.estudiantes[10] = "Sara";` lanza `ArrayIndexOutOfBoundsException`. Aquí se captura con `try-catch` para ver el mensaje, que dice la posición pedida y el tamaño: `Index 10 out of bounds for length 10`.
- Para tener uno más grande se crea **otro array**: `Arrays.copyOf(Datos.estudiantes, n + 1)` devuelve un array nuevo de `n + 1` posiciones, con los `n` valores del original y la última vacía (`null`). Después se guarda el nuevo en `Datos.estudiantes`, y desde ahí todo el programa usa el nuevo ([apuntes, apartado 3](../apuntes.md#3-la-clase-arrays)).
- `ausencias` tiene una fila por estudiante, así que también necesita una más. `Arrays.copyOf` con una matriz copia las filas que hay y deja la nueva a `null`, sin casillas: hay que crearla con `new boolean[Datos.dias.length]`, que la llena de `false`. Sin esa línea, `ponerAusencia("Sara", "V")` daría `NullPointerException`.
- Los métodos de búsqueda e impresión no cambian: usan `Datos.estudiantes.length`, así que recorren también la posición 10.
- Una estructura de datos es **estática** si su tamaño queda fijo al crearla, como el array: para que crezca, hay que copiarla en otra. Es **dinámica** si crece y decrece mientras el programa se ejecuta. En Java, una estructura dinámica es, por ejemplo, `ArrayList`, que se estudia en la UD9.

**Qué hay que hacer.**

En `Operaciones.java`, debajo de `package ausencias;`, añade:

```java

import java.util.Arrays;
```

Debajo de `imprimirAusentes`, añade:

```java

    // Añade un estudiante al grupo. Los arrays no crecen: se copian en otros
    // con una posición más, y Datos pasa a guardar los nuevos.
    static void nuevoEstudiante(String nombre) {
        int n = Datos.estudiantes.length;
        Datos.estudiantes = Arrays.copyOf(Datos.estudiantes, n + 1);
        Datos.estudiantes[n] = nombre;
        Datos.ausencias = Arrays.copyOf(Datos.ausencias, n + 1);
        Datos.ausencias[n] = new boolean[Datos.dias.length]; // la fila nueva llega vacía (null)
    }
```

Al final del `main`, añade:

```java

        // El array no crece
        System.out.println("Estudiantes: " + Datos.estudiantes.length); // 10
        try {
            Datos.estudiantes[10] = "Sara";
        } catch (ArrayIndexOutOfBoundsException ex) {
            System.out.println("Sara no cabe: " + ex.getMessage());
        }
        nuevoEstudiante("Sara");
        System.out.println("Estudiantes: " + Datos.estudiantes.length); // 11
        System.out.println(ponerAusencia("Sara", "V")); // true
        imprimirAusentes("V"); // Ausentes el V:   Sara
```

**Comprueba que…** debajo de lo del paso 5, sale:

```
Estudiantes: 10
Sara no cabe: Index 10 out of bounds for length 10
Estudiantes: 11
true
Ausentes el V:
  Sara
```

| Línea | Qué se comprueba |
|---|---|
| `Sara no cabe: …` | El array de 10 no admite la posición 10: no crece al escribir fuera |
| `Estudiantes: 11` | `Datos.estudiantes` es ahora el array nuevo, con una posición más |
| `true` y `Sara` | La fila nueva de `ausencias` existe: se le pone la ausencia y `imprimirAusentes` la encuentra. El viernes de antes salía `Nadie` |

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| `cannot find symbol` con `estudiantes`, `dias` o `ausencias` | Que en `Operaciones` lleven delante `Datos.`, y que las dos clases empiecen por `package ausencias;` |
| `missing return statement` | Que el método que devuelve algo tenga un `return` también después del bucle (`return -1;` o `return false;`) |
| `ArrayIndexOutOfBoundsException` | Que se compruebe `-1` antes de usar la posición en la tabla, y que los bucles lleguen hasta `< length`, no `<= length` |
| `cannot find symbol` con `Arrays` | Que esté `import java.util.Arrays;` debajo de `package ausencias;` (paso 6) |
| `NullPointerException` al poner la ausencia de Sara | Falta crear su fila: `Datos.ausencias[n] = new boolean[Datos.dias.length];` en `nuevoEstudiante` (paso 6) |
| Busca bien `"Brais"`, pero `"noa"` da `-1` | Que se compare con `equalsIgnoreCase`, no con `equals` ni con `==` |
| `Could not find or load main class` | Que se ejecute desde la carpeta `ausencias/` y con el nombre completo: `ausencias.Operaciones` |
| Las tildes salen mal en la terminal de Windows («est� en la posici�n») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin ausencias.Operaciones`. En la terminal de Ubuntu salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `ls -R` muestra la carpeta del paquete de `ausencias` (paso 1) |  |
| Sale lo que mide cada uno de los tres arrays (paso 2) |  |
| La posición de un nombre y de un día sale bien, y `-1` si no existen (paso 3) |  |
| Poner una ausencia devuelve `false` si el estudiante o el día no existen (paso 4) |  |
| La salida completa es la del paso 5, con «Nadie» en los días sin ausencias (paso 5) |  |
| Escribir en la posición 10 da `ArrayIndexOutOfBoundsException`, y Sara entra con `nuevoEstudiante`, con su fila de ausencias (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Añade a `Operaciones` un método `int contarAusencias(String nombre)` que devuelva cuántas veces ha faltado ese estudiante en la semana, o `-1` si no existe. Para probarlo, al final del `main` pon a Ana una ausencia más, el jueves, y cuenta las de Ana, Carla y Pepe.

**Pista.** Es lo contrario de `imprimirAusentes`: allí la columna (el día) queda fija y se recorren las filas; aquí la **fila** (el estudiante) queda fija y se recorren las columnas, una por día. La comprobación del `-1` es como la de `ponerAusencia`.

**Debe salir**, al final, debajo de lo del paso 6:

```
Ausencias de Ana: 2
Ausencias de Carla: 0
Ausencias de Pepe: -1
```

<details>
<summary>Solución</summary>

Debajo de `imprimirAusentes`:

```java
    // Devuelve cuántas ausencias tiene el estudiante en la semana,
    // o -1 si el estudiante no existe.
    static int contarAusencias(String nombre) {
        int e = buscarEstudiante(nombre);
        if (e == -1) {
            return -1;
        }
        int cuantas = 0;
        for (int d = 0; d < Datos.dias.length; d++) {
            if (Datos.ausencias[e][d]) {
                cuantas++;
            }
        }
        return cuantas;
    }
```

Al final del `main`:

```java
        // Contar las ausencias de un estudiante
        ponerAusencia("Ana", "J");
        System.out.println("Ausencias de Ana: " + contarAusencias("Ana"));     // 2
        System.out.println("Ausencias de Carla: " + contarAusencias("Carla")); // 0
        System.out.println("Ausencias de Pepe: " + contarAusencias("Pepe"));   // -1
```

- `buscarEstudiante` convierte el nombre en la fila `e` de `ausencias`. Si no está, se devuelve `-1` antes de usarla: `Datos.ausencias[-1]` daría `ArrayIndexOutOfBoundsException`.
- El bucle recorre los días, de 0 a `Datos.dias.length - 1`, con la fila fija: `Datos.ausencias[e][d]`.
- Ana faltó el lunes (desde el paso 4) y ahora el jueves: `2`. Carla no ha faltado nunca: `0`, que no es lo mismo que `-1` (no existe).
- El método no imprime: devuelve el número, y el `main` lo escribe.

</details>

## Más práctica

Cuatro programas con arrays de una dimensión y métodos. El array va escrito en el `main` y se pasa a los métodos como parámetro; los métodos no escriben nada: devuelven el resultado, y es el `main` el que lo escribe. Cada programa va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/arrays/` (`mkdir -p ~/dam/prog/temperaturas/src/arrays`); se compila con `javac -d bin src/arrays/*.java` y se ejecuta con el nombre de su clase (`java -cp bin arrays.Temperaturas`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. La semana más calurosa

Escribe el programa **`temperaturas`** (clase `Temperaturas`): con las temperaturas máximas de una semana, `{14, 17, 21, 19, 23, 18, 14}`, y los días, `{"L", "M", "X", "J", "V", "S", "D"}`, escribe la media de la semana y el día más caluroso. Escribe dos métodos: `double media(int[] valores)` y `int posicionMayor(int[] valores)`, que devuelve la posición del valor mayor.

**Debe salir:**

```
Media de la semana: 18.0
El día más caluroso es el V, con 23 grados
```

<details>
<summary>Solución</summary>

`src/arrays/Temperaturas.java`:

```java
package arrays;

// temperaturas: la media y el día más caluroso de una semana
public class Temperaturas {

    public static void main(String[] args) {
        String[] dias = {"L", "M", "X", "J", "V", "S", "D"};
        int[] maximas = {14, 17, 21, 19, 23, 18, 14};

        int p = posicionMayor(maximas);
        System.out.println("Media de la semana: " + media(maximas));
        System.out.println("El día más caluroso es el " + dias[p] + ", con " + maximas[p] + " grados");
    }

    // Devuelve la media de los valores del array
    static double media(int[] valores) {
        int suma = 0;
        for (int v : valores) {
            suma += v;
        }
        return (double) suma / valores.length;
    }

    // Devuelve la posición del valor mayor (la primera, si se repite)
    static int posicionMayor(int[] valores) {
        int pos = 0;
        for (int i = 1; i < valores.length; i++) {
            if (valores[i] > valores[pos]) {
                pos = i;
            }
        }
        return pos;
    }
}
```

- `posicionMayor` devuelve la **posición**, no el valor: con ella se saca el día (`dias[p]`) y la temperatura (`maximas[p]`). Los dos arrays van unidos por sus posiciones, como `estudiantes` y `ausencias`.
- El mayor empieza siendo el primero (`pos = 0`) y se compara con los demás, desde la posición 1 ([apuntes, apartado 1](../apuntes.md#1-arrays)).
- `(double) suma / valores.length`: sin el *casting*, la división entre dos `int` sería entera ([UD1, apartado 5](../../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo)). La suma es 126, y 126 / 7 da `18.0`.
- `valores.length` hace que los métodos sirvan para un array de cualquier tamaño.

</details>

### 2. Contar y buscar edades

Escribe el programa **`edades`** (clase `Edades`): con las edades `{17, 19, 18, 22, 17, 30, 18}`, escribe cuántas llegan a 18 y a 25, y en qué posición está el primer 18 y el primer 40. Escribe dos métodos: `int contarDesde(int[] edades, int limite)`, que cuenta las que son mayores o iguales que `limite`, y `int buscar(int[] edades, int edad)`, que devuelve la posición de la primera vez que aparece `edad`, o `-1` si no está.

**Debe salir:**

```
Con 18 años o más: 5
Con 25 años o más: 1
El primer 18 está en la posición 2
El primer 40 está en la posición -1
```

<details>
<summary>Solución</summary>

`src/arrays/Edades.java`:

```java
package arrays;

// edades: cuántas edades llegan a un límite y dónde está la primera de un valor
public class Edades {

    public static void main(String[] args) {
        int[] edades = {17, 19, 18, 22, 17, 30, 18};

        System.out.println("Con 18 años o más: " + contarDesde(edades, 18));
        System.out.println("Con 25 años o más: " + contarDesde(edades, 25));
        System.out.println("El primer 18 está en la posición " + buscar(edades, 18));
        System.out.println("El primer 40 está en la posición " + buscar(edades, 40));
    }

    // Devuelve cuántos valores son mayores o iguales que limite
    static int contarDesde(int[] edades, int limite) {
        int cuantos = 0;
        for (int e : edades) {
            if (e >= limite) {
                cuantos++;
            }
        }
        return cuantos;
    }

    // Devuelve la posición de la primera vez que aparece edad, o -1 si no está
    static int buscar(int[] edades, int edad) {
        for (int i = 0; i < edades.length; i++) {
            if (edades[i] == edad) {
                return i;
            }
        }
        return -1;
    }
}
```

- `contarDesde` solo necesita los valores, así que usa un `for` mejorado. `buscar` necesita la posición, así que usa un `for` con índice ([apuntes, apartado 1](../apuntes.md#1-arrays)).
- `buscar` es como `buscarEstudiante` del paso 3, pero con números: se comparan con `==` porque son `int`, no `String`.
- Hay dos 18, en las posiciones 2 y 6: el `return i;` sale del método en el primero y no sigue mirando.

</details>

### 3. Un array al revés

Escribe el programa **`al-reves`** (clase `AlReves`): con el array `{3, 8, 1, 9, 4}`, crea otro con los mismos valores en orden contrario y escribe los dos. Escribe dos métodos: `int[] alReves(int[] valores)`, que devuelve el array nuevo, y `void imprimir(int[] valores)`, que escribe los valores en una línea, cada uno con un espacio delante.

**Debe salir:**

```
Original: 3 8 1 9 4
Al revés: 4 9 1 8 3
```

<details>
<summary>Solución</summary>

`src/arrays/AlReves.java`:

```java
package arrays;

// al-reves: un array nuevo con los mismos valores en orden contrario
public class AlReves {

    public static void main(String[] args) {
        int[] numeros = {3, 8, 1, 9, 4};
        int[] invertido = alReves(numeros);

        System.out.print("Original:");
        imprimir(numeros);
        System.out.print("Al revés:");
        imprimir(invertido);
    }

    // Devuelve un array nuevo, del mismo tamaño, con los valores al revés
    static int[] alReves(int[] valores) {
        int[] resultado = new int[valores.length];
        for (int i = 0; i < valores.length; i++) {
            resultado[valores.length - 1 - i] = valores[i];
        }
        return resultado;
    }

    // Escribe los valores en una línea, cada uno con un espacio delante
    static void imprimir(int[] valores) {
        for (int v : valores) {
            System.out.print(" " + v);
        }
        System.out.println();
    }
}
```

- Un método puede devolver un array: su tipo de retorno es `int[]`, y el `main` lo guarda en otra variable `int[]`.
- `new int[valores.length]` crea un array del mismo tamaño, lleno de ceros, que el bucle rellena ([apuntes, apartado 1](../apuntes.md#1-arrays)).
- El valor de la posición `i` va a la posición `valores.length - 1 - i`: el de la 0, a la 4; el de la 4, a la 0. Sin el `- 1`, la primera vuelta escribiría en la posición 5, que no existe: `ArrayIndexOutOfBoundsException`.
- `imprimir` escribe con `print`, sin saltar de línea, y salta al final con un `println()` vacío.

</details>

### 4. ¿Está en la lista?

Escribe el programa **`esta-en-la-lista`** (clase `EstaEnLaLista`): con los nombres `{"Noa", "Brais", "Ana", "Xoán"}` y sus notas, en el mismo orden, `{72, 45, 90, 64}`, busca `ana`, `BRAIS` y `Pepe`, sin distinguir mayúsculas de minúsculas, y escribe la nota de cada uno o que no está. Escribe el método `int buscarPosNombre(String[] nombres, String nombre)`, que devuelve la posición del nombre, o `-1` si no está.

**Debe salir:**

```
Ana tiene un 90
Brais tiene un 45
Pepe no está en la lista
```

<details>
<summary>Solución</summary>

`src/arrays/EstaEnLaLista.java`:

```java
package arrays;

// esta-en-la-lista: busca nombres en la lista y escribe la nota de cada uno
public class EstaEnLaLista {

    public static void main(String[] args) {
        String[] nombres = {"Noa", "Brais", "Ana", "Xoán"};
        int[] notas = {72, 45, 90, 64};
        String[] buscados = {"ana", "BRAIS", "Pepe"};

        for (String nombre : buscados) {
            int pos = buscarPosNombre(nombres, nombre);
            if (pos == -1) {
                System.out.println(nombre + " no está en la lista");
            } else {
                System.out.println(nombres[pos] + " tiene un " + notas[pos]);
            }
        }
    }

    // Devuelve la posición del nombre, sin distinguir mayúsculas de minúsculas, o -1 si no está
    static int buscarPosNombre(String[] nombres, String nombre) {
        for (int pos = 0; pos < nombres.length; pos++) {
            if (nombres[pos].equalsIgnoreCase(nombre)) {
                return pos;
            }
        }
        return -1;
    }
}
```

- `buscarPosNombre` es `buscarEstudiante` del [paso 3](#paso-3--buscar-un-estudiante-y-un-día), con la lista como parámetro: un `for` con índice, porque hace falta la posición, y `equalsIgnoreCase`, porque son textos ([apuntes, apartado 1](../apuntes.md#1-arrays)).
- Los dos arrays van unidos por sus posiciones: la nota de `nombres[pos]` es `notas[pos]`. El nombre se escribe como está en la lista, `nombres[pos]`, y no como se ha buscado.
- El `-1` se comprueba **antes** de usar la posición: `notas[-1]` daría `ArrayIndexOutOfBoundsException`.

</details>

## Para ampliar

**Dónde consultar.**

- **Arrays y matrices:** los [apuntes de arrays y cadenas](../apuntes.md), apartados 1 a 3. Comparar cadenas sin distinguir mayúsculas (`equalsIgnoreCase`), en el apartado 4.
- **Por qué el array no crece, y qué es una estructura estática y una dinámica:** [apuntes, «Estático y dinámico: el array no crece»](../apuntes.md#estático-y-dinámico-el-array-no-crece).
- **Recorrer una tabla y sumar una fila o una columna:** el programa siguiente, [Matrices](A42-matrices.md).
