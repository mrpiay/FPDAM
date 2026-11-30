# PROG · Programa guiado · Ordenar y buscar

**Para descargar:** el [proyecto terminado](04-ordenar-y-buscar.zip), con la carpeta `ordenacion`, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`ordenacion`**, un programa en Java que ordena un array de puntuaciones y busca valores en él, primero **a mano**, escribiendo cada algoritmo, y después con los métodos ya hechos de la clase **`Arrays`**.

El objetivo no es solo que el programa funcione, sino entender **qué pasa por dentro** al ordenar y al buscar: el programa imprime cada pasada de la ordenación y cada vuelta de la búsqueda, y esas trazas se comparan con las tablas de la guía. Así se ve por qué la búsqueda binaria es mucho más rápida que la secuencial y por qué **exige el array ordenado**.

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**.

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué hace el programa y cómo se reparte el código.
- **Parte 2. Implementación paso a paso:** se crea el proyecto y se escribe cada parte. Después de cada paso se compila y se comprueba la salida.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Cómo se organiza el código](#2-cómo-se-organiza-el-código)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 1 · Crear el proyecto y los datos](#paso-1--crear-el-proyecto-y-los-datos)
  - [Paso 2 · Búsqueda secuencial](#paso-2--búsqueda-secuencial)
  - [Paso 3 · Ordenar a mano: la burbuja](#paso-3--ordenar-a-mano-la-burbuja)
  - [Paso 4 · Ordenar con Arrays.sort](#paso-4--ordenar-con-arrayssort)
  - [Paso 5 · Búsqueda binaria a mano](#paso-5--búsqueda-binaria-a-mano)
  - [Paso 6 · Arrays.binarySearch y el array desordenado](#paso-6--arraysbinarysearch-y-el-array-desordenado)
- [Si algo falla](#si-algo-falla)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

El programa trabaja con un array de seis puntuaciones, `{42, 17, 88, 5, 63, 29}`, y hace dos cosas:

| Operación | A mano | Con la clase `Arrays` |
|---|---|---|
| Ordenar de menor a mayor | El método de la **burbuja** | `Arrays.sort` |
| Buscar un valor y devolver su posición (o `-1`) | Búsqueda **secuencial** y búsqueda **binaria** | `Arrays.binarySearch` |

No hay menú ni se lee nada del teclado: el `main` llama a los métodos con datos de prueba e imprime lo que devuelven. Así la salida es siempre la misma y se puede comparar con las tablas de la guía.

## 2. Cómo se organiza el código

Todo va en una clase, `Ordenacion`, del paquete `ordenar`:

```
ordenacion/
└── src/
    └── ordenar/
        └── Ordenacion.java   los métodos y el main
```

| Método | Qué recibe | Qué hace |
|---|---|---|
| `buscarSecuencial` | Un array y un valor | Devuelve la posición del valor, o `-1` si no está |
| `ordenarBurbuja` | Un array | Lo ordena de menor a mayor (`void`) e imprime cada pasada |
| `buscarBinaria` | Un array **ordenado** y un valor | Devuelve la posición del valor, o `-1` si no está, e imprime cada vuelta |

- Los tres son `static` y reciben el array como **parámetro**: sirven para cualquier array de `int`, no solo para el de las puntuaciones.
- Los métodos de `Arrays` necesitan `import java.util.Arrays;` ([apuntes, apartado 3](../apuntes.md#3-la-clase-arrays)).

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto y los datos

**Qué se consigue.** El proyecto `ordenacion`, con el array de puntuaciones y un `main` que lo muestra.

**Lo que hay que saber.**

- `Arrays.toString` convierte el array en texto, con corchetes y comas. Sin él, `println(puntos)` imprimiría la referencia del array (algo como `[I@1b6d3586`), no su contenido ([apuntes, apartado 3](../apuntes.md#3-la-clase-arrays)).
- El array está **desordenado** a propósito: en los pasos siguientes se busca en él tal cual, se ordena y se vuelve a buscar.

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/ordenacion/src/ordenar
cd ~/dam/prog/ordenacion
code .
```

Desde la carpeta `ordenacion/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/ordenar/*.java
java -cp bin ordenar.Ordenacion
```

Crea `src/ordenar/Ordenacion.java` con los datos y un `main` que los muestra:

```java
package ordenar;

import java.util.Arrays;

// Ordenar un array y buscar en él: a mano y con la clase Arrays
public class Ordenacion {

    // Prueba los métodos. A la derecha, lo que debe salir.
    public static void main(String[] args) {
        int[] puntos = {42, 17, 88, 5, 63, 29};
        System.out.println("Datos: " + Arrays.toString(puntos)); // [42, 17, 88, 5, 63, 29]
        System.out.println("Hay " + puntos.length + " datos");   // 6
    }
}
```

**Comprueba que…** al compilar y ejecutar, sale:

```
Datos: [42, 17, 88, 5, 63, 29]
Hay 6 datos
```

---

## Paso 2 · Búsqueda secuencial

**Qué se consigue.** Un método que busca un valor mirando las posiciones una a una y devuelve dónde está, o `-1`.

**Lo que hay que saber.**

- La búsqueda **secuencial** mira las posiciones una a una, desde la primera, hasta que encuentra el valor o se acaba el array ([apuntes, buscar](../apuntes.md#buscar-secuencial-y-binaria)).
- Es la misma idea que `buscarEstudiante` en [las ausencias](01-arrays-ausencias.md#paso-3--buscar-un-estudiante-y-un-día), pero con números: se comparan con `==` porque son `int`, no `String`.
- `buscarPosNombre`, en la «Más práctica» de [las ausencias](01-arrays-ausencias.md#4-está-en-la-lista), es también una búsqueda secuencial, sobre un array de nombres: compara cada nombre con `equalsIgnoreCase` y devuelve su posición, o `-1`.
- En cuanto lo encuentra, `return i;` devuelve la posición y sale del método. El `return -1;` del final solo se alcanza si el bucle termina sin encontrarlo.
- No necesita que el array esté ordenado. A cambio, si el valor no está, mira **todas** las posiciones: con 6 datos, 6 comparaciones; con un millón, un millón.

**Qué hay que hacer.**

En `Ordenacion.java`, encima del `main`, añade:

```java
    // Búsqueda secuencial: mira las posiciones una a una, desde la 0.
    // Devuelve la posición del valor, o -1 si no está. Sirve aunque el array esté desordenado.
    static int buscarSecuencial(int[] a, int valor) {
        for (int i = 0; i < a.length; i++) {
            if (a[i] == valor) {
                return i;
            }
        }
        return -1;
    }
```

Al final del `main`, añade:

```java
        // Búsqueda secuencial (el array está desordenado)
        System.out.println("El 63 está en la posición " + buscarSecuencial(puntos, 63)); // 4
        System.out.println("El 42 está en la posición " + buscarSecuencial(puntos, 42)); // 0
        System.out.println("El 50 está en la posición " + buscarSecuencial(puntos, 50)); // -1
```

**Comprueba que…** debajo de lo del paso 1, sale:

```
El 63 está en la posición 4
El 42 está en la posición 0
El 50 está en la posición -1
```

| Búsqueda | Comparaciones | Por qué |
|---|---|---|
| El 63 | 5 | Mira las posiciones 0 a 4 |
| El 42 | 1 | Está en la primera posición: el mejor caso |
| El 50 | 6 | No está: mira todo el array, el peor caso |

---

## Paso 3 · Ordenar a mano: la burbuja

**Qué se consigue.** El método de la burbuja, que ordena una copia del array e imprime cómo queda después de cada pasada.

**Lo que hay que saber.**

- El método de la **burbuja** recorre el array comparando cada elemento con el siguiente y los **intercambia** si están al revés. Al acabar cada recorrido, o **pasada**, el mayor de los que quedan ha llegado al final, como una burbuja que sube ([apuntes, ordenar a mano](../apuntes.md#ordenar-a-mano-el-método-de-la-burbuja)). Para intercambiar dos posiciones hace falta una variable **auxiliar**: si se escribiera `a[i] = a[i + 1];` sin más, el valor de `a[i]` se perdería.
- El `for` de dentro compara `a[i]` con `a[i + 1]`, así que llega hasta `a.length - pasada`: en la pasada 1, hasta la penúltima posición (si llegara a la última, `a[i + 1]` se saldría del array); en cada pasada siguiente, una menos, porque el final ya está ordenado.
- Con 6 datos hacen falta 5 pasadas (`pasada` de 1 a 5): cuando 5 están en su sitio, el sexto también.
- El método es `void` y **cambia el array que recibe**: un método recibe una copia de la referencia, que apunta al mismo array ([UD3, apartado 3](../../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito)).
- Por eso se ordena una **copia**, hecha con `Arrays.copyOf`, para conservar `puntos` desordenado: en el paso 4 se ordena con `Arrays.sort` y se comparan los dos resultados.

**Qué hay que hacer.**

Debajo de `buscarSecuencial`, añade:

```java
    // Ordena el array de menor a mayor con el método de la burbuja.
    // Cambia el array que recibe e imprime cómo queda al acabar cada pasada.
    static void ordenarBurbuja(int[] a) {
        for (int pasada = 1; pasada < a.length; pasada++) {
            for (int i = 0; i < a.length - pasada; i++) {
                if (a[i] > a[i + 1]) {
                    // Intercambia a[i] y a[i + 1] con una variable auxiliar
                    int aux = a[i];
                    a[i] = a[i + 1];
                    a[i + 1] = aux;
                }
            }
            System.out.println("Pasada " + pasada + ": " + Arrays.toString(a));
        }
    }
```

Así va la **pasada 1** sobre `{42, 17, 88, 5, 63, 29}`:

| `i` | Compara | ¿Intercambia? | Array después |
|---|---|---|---|
| 0 | 42 y 17 | Sí | `[17, 42, 88, 5, 63, 29]` |
| 1 | 42 y 88 | No | `[17, 42, 88, 5, 63, 29]` |
| 2 | 88 y 5 | Sí | `[17, 42, 5, 88, 63, 29]` |
| 3 | 88 y 63 | Sí | `[17, 42, 5, 63, 88, 29]` |
| 4 | 88 y 29 | Sí | `[17, 42, 5, 63, 29, 88]` |

El 88, el mayor, ha ido «subiendo» hasta el final. Al final del `main`, añade:

```java
        // Ordenar a mano, sobre una copia
        int[] copia = Arrays.copyOf(puntos, puntos.length);
        ordenarBurbuja(copia);
        System.out.println("Copia: " + Arrays.toString(copia));  // ordenada
        System.out.println("Datos: " + Arrays.toString(puntos)); // sin cambios
```

**Comprueba que…** debajo de lo del paso 2, sale:

```
Pasada 1: [17, 42, 5, 63, 29, 88]
Pasada 2: [17, 5, 42, 29, 63, 88]
Pasada 3: [5, 17, 29, 42, 63, 88]
Pasada 4: [5, 17, 29, 42, 63, 88]
Pasada 5: [5, 17, 29, 42, 63, 88]
Copia: [5, 17, 29, 42, 63, 88]
Datos: [42, 17, 88, 5, 63, 29]
```

La **traza** completa de las pasadas:

| Pasada | Comparaciones | Array al acabar la pasada | Ya en su sitio |
|---|---|---|---|
| Antes | | `[42, 17, 88, 5, 63, 29]` | |
| 1 | 5 | `[17, 42, 5, 63, 29, 88]` | 88 |
| 2 | 4 | `[17, 5, 42, 29, 63, 88]` | 63 y 88 |
| 3 | 3 | `[5, 17, 29, 42, 63, 88]` | 42, 63 y 88 |
| 4 | 2 | `[5, 17, 29, 42, 63, 88]` | 29, 42, 63 y 88 |
| 5 | 1 | `[5, 17, 29, 42, 63, 88]` | Todos |

En total, 5 + 4 + 3 + 2 + 1 = 15 comparaciones. El array ya estaba ordenado al acabar la pasada 3, pero el método no lo sabe y hace las pasadas 4 y 5 sin intercambiar nada (el reto de [«Para ampliar»](#para-ampliar) lo arregla).

---

## Paso 4 · Ordenar con Arrays.sort

**Qué se consigue.** Ordenar el array con `Arrays.sort` y comprobar que da lo mismo que la burbuja.

**Lo que hay que saber.**

- `Arrays.sort` hace lo mismo en una línea, con un algoritmo más rápido que la burbuja ([apuntes, apartado 3](../apuntes.md#3-la-clase-arrays)).
- `Arrays.sort(puntos)` no devuelve nada: **cambia** `puntos`, que queda ordenado. A partir de aquí, `puntos` está ordenado.
- `Arrays.equals` compara el contenido de los dos arrays: `true`, la burbuja y `Arrays.sort` dan el mismo resultado.

**Qué hay que hacer.**

Al final del `main`, añade:

```java
        // Ordenar con Arrays.sort
        Arrays.sort(puntos);
        System.out.println("Datos: " + Arrays.toString(puntos)); // [5, 17, 29, 42, 63, 88]
        System.out.println(Arrays.equals(puntos, copia));        // true
```

**Comprueba que…** debajo de lo del paso 3, sale:

```
Datos: [5, 17, 29, 42, 63, 88]
true
```

| | Burbuja (a mano) | `Arrays.sort` |
|---|---|---|
| Qué hay que escribir | Dos bucles y un intercambio | Una línea |
| Velocidad con muchos datos | Lenta | Rápida |
| Para qué sirve escribirla | Entender cómo se ordena y seguir una traza | Ordenar en un programa de verdad |

---

## Paso 5 · Búsqueda binaria a mano

**Qué se consigue.** La búsqueda binaria, que en un array ordenado mira el centro y descarta la mitad en cada vuelta, e imprime su traza.

**Lo que hay que saber.**

- Con el array **ordenado**, se puede buscar mucho más rápido: se mira el elemento del **centro** y, si no es el buscado, se descarta la mitad en la que no puede estar. Es lo que se hace al buscar una palabra en un diccionario ([apuntes, buscar](../apuntes.md#buscar-secuencial-y-binaria)).
- `inicio` y `fin` marcan la parte del array donde todavía puede estar el valor. Al principio, todo: de 0 a `a.length - 1`. `medio` es el centro de esa parte. La división es entera: `(0 + 5) / 2` es 2.
- Si `a[medio]` es menor que el valor, el valor solo puede estar a la derecha: `inicio = medio + 1`. Si es mayor, a la izquierda: `fin = medio - 1`. En los dos casos se descarta la mitad.
- El bucle sigue **mientras** quede algo por mirar (`inicio <= fin`). Si `inicio` pasa a `fin`, la parte está vacía y el valor no está: `-1`.
- El `printf` muestra la traza de cada vuelta: cada `%d` se cambia por un entero, en orden, y `%n` es el salto de línea ([UD1, salida con formato](../../UD1-fundamentos-de-java/apuntes.md#salida-con-formato-anchos-y-alineación)).

**Qué hay que hacer.**

Debajo de `ordenarBurbuja`, añade:

```java
    // Búsqueda binaria: el array tiene que estar ordenado de menor a mayor.
    // Mira el elemento del centro y descarta la mitad en la que no puede estar.
    // Devuelve la posición del valor, o -1 si no está. Imprime cada vuelta.
    static int buscarBinaria(int[] a, int valor) {
        int inicio = 0;
        int fin = a.length - 1;
        while (inicio <= fin) {
            int medio = (inicio + fin) / 2;
            System.out.printf("  inicio=%d fin=%d medio=%d a[medio]=%d%n",
                              inicio, fin, medio, a[medio]);
            if (a[medio] == valor) {
                return medio;
            } else if (a[medio] < valor) {
                inicio = medio + 1; // está a la derecha del centro
            } else {
                fin = medio - 1;    // está a la izquierda del centro
            }
        }
        return -1;
    }
```

Al final del `main`, añade:

```java
        // Búsqueda binaria a mano (puntos ya está ordenado)
        System.out.println("Buscar 63:");
        System.out.println("El 63 está en la posición " + buscarBinaria(puntos, 63)); // 4
        System.out.println("Buscar 20:");
        System.out.println("El 20 está en la posición " + buscarBinaria(puntos, 20)); // -1
```

**Comprueba que…** debajo de lo del paso 4, sale:

```
Buscar 63:
  inicio=0 fin=5 medio=2 a[medio]=29
  inicio=3 fin=5 medio=4 a[medio]=63
El 63 está en la posición 4
Buscar 20:
  inicio=0 fin=5 medio=2 a[medio]=29
  inicio=0 fin=1 medio=0 a[medio]=5
  inicio=1 fin=1 medio=1 a[medio]=17
El 20 está en la posición -1
```

Las líneas de la traza salen **antes** que «El 63 está en la posición»: para montar ese texto, Java tiene que llamar primero a `buscarBinaria`, que imprime mientras busca.

La traza con el array ordenado `[5, 17, 29, 42, 63, 88]`:

| Busca | Vuelta | `inicio` | `fin` | `medio` | `a[medio]` | Qué hace |
|---|---|---|---|---|---|---|
| 63 | 1 | 0 | 5 | 2 | 29 | 29 < 63: sigue por la derecha, `inicio = 3` |
| 63 | 2 | 3 | 5 | 4 | 63 | Lo encuentra: devuelve 4 |
| 20 | 1 | 0 | 5 | 2 | 29 | 29 > 20: sigue por la izquierda, `fin = 1` |
| 20 | 2 | 0 | 1 | 0 | 5 | 5 < 20: sigue por la derecha, `inicio = 1` |
| 20 | 3 | 1 | 1 | 1 | 17 | 17 < 20: sigue por la derecha, `inicio = 2` |
| 20 | — | 2 | 1 | | | `inicio > fin`: no está, devuelve -1 |

Para saber que el 20 no está, la binaria ha mirado 3 posiciones; la secuencial habría mirado las 6. Con un millón de datos, la binaria mira como mucho unas 20, porque cada vuelta parte el array por la mitad.

---

## Paso 6 · Arrays.binarySearch y el array desordenado

**Qué se consigue.** Buscar con `Arrays.binarySearch` y comprobar que la búsqueda binaria falla con un array desordenado.

**Lo que hay que saber.**

- `Arrays.binarySearch` hace la búsqueda binaria ya escrita ([apuntes, apartado 3](../apuntes.md#3-la-clase-arrays)).
- Si encuentra el valor, `Arrays.binarySearch` devuelve su posición, como `buscarBinaria`. Si no, devuelve un número **negativo** (no siempre `-1`): basta con comprobar si es menor que 0.
- La búsqueda binaria **supone** que el array está ordenado: si no lo está, puede no encontrar un valor que está ([apuntes, buscar](../apuntes.md#buscar-secuencial-y-binaria)).

**Qué hay que hacer.**

Al final del `main`, añade:

```java
        // Búsqueda binaria con Arrays.binarySearch
        System.out.println(Arrays.binarySearch(puntos, 63)); // 4
        System.out.println(Arrays.binarySearch(puntos, 20)); // -3: negativo, no está

        // Con el array desordenado, la búsqueda binaria falla
        int[] desordenado = {42, 17, 88, 5, 63, 29};
        System.out.println("Buscar 17 en " + Arrays.toString(desordenado) + ":");
        System.out.println("Binaria: " + buscarBinaria(desordenado, 17));       // -1: falla
        System.out.println("Secuencial: " + buscarSecuencial(desordenado, 17)); // 1
```

La última parte busca el 17 con la binaria en un array **desordenado**. El 17 está en la posición 1, pero la binaria no lo encuentra.

**Comprueba que…** debajo de lo del paso 5, sale:

```
4
-3
Buscar 17 en [42, 17, 88, 5, 63, 29]:
  inicio=0 fin=5 medio=2 a[medio]=88
  inicio=0 fin=1 medio=0 a[medio]=42
Binaria: -1
Secuencial: 1
```

**Por qué falla.** En la primera vuelta, el centro es 88. Como 88 > 17, la binaria **supone** que todo lo que hay a la derecha es mayor que 88 y lo descarta. Eso solo es cierto si el array está ordenado. Después mira el 42, vuelve a ir a la izquierda y se queda sin array, sin haber mirado nunca la posición 1. La secuencial, que mira todas las posiciones, sí lo encuentra.

| | Búsqueda secuencial | Búsqueda binaria |
|---|---|---|
| ¿Necesita el array ordenado? | No | **Sí**: si no, puede no encontrar un valor que está |
| Cómo avanza | De una en una, desde la posición 0 | Mira el centro y descarta la mitad |
| Comparaciones en el peor caso, con 6 datos | 6 | 3 |
| Comparaciones en el peor caso, con un millón | Un millón | Unas 20 |
| En Java, ya hecha | — | `Arrays.binarySearch` |

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| `ArrayIndexOutOfBoundsException` en la burbuja | Que el `for` de dentro llegue hasta `< a.length - pasada`: con `a[i + 1]`, la `i` no puede llegar a la última posición |
| La burbuja deja números repetidos y pierde otros | Que el intercambio use la variable auxiliar: `aux = a[i]; a[i] = a[i + 1]; a[i + 1] = aux;` |
| La burbuja ordena de mayor a menor | Que la condición sea `a[i] > a[i + 1]`, no `<` |
| `Datos:` sale ordenado ya en el paso 3 | Que se ordene `copia`, no `puntos`, y que `copia` se cree con `Arrays.copyOf`. Con `int[] copia = puntos;` las dos variables son el mismo array |
| La búsqueda binaria no termina nunca | Que se actualice con `inicio = medio + 1` y `fin = medio - 1`, no con `medio` a secas |
| La binaria no encuentra un valor que está | Que el array esté ordenado antes de buscar (paso 6) |
| `cannot find symbol` con `Arrays` | Que esté `import java.util.Arrays;` debajo de `package ordenar;` |
| Las tildes salen mal en la terminal de Windows («est� en la posici�n») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin ordenar.Ordenacion`. En la terminal de Linux salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `ordenacion` compila y muestra el array de puntuaciones (paso 1) |  |
| La búsqueda secuencial da la posición de un valor, o `-1` (paso 2) |  |
| La burbuja muestra el array después de cada pasada y lo deja ordenado (paso 3) |  |
| `Arrays.sort` da lo mismo que la burbuja (paso 4) |  |
| La búsqueda binaria imprime su traza y encuentra el valor (paso 5) |  |
| `Arrays.binarySearch` encuentra el valor en el array ordenado y falla en el desordenado (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Escribe `ordenarBurbujaDescendente(int[] a)`, una burbuja que ordene de **mayor a menor** e imprima cada pasada, como `ordenarBurbuja`. Pruébala al final del `main` con una copia de `desordenado`.

**Pista.** El método es igual que `ordenarBurbuja` salvo en una cosa: cuándo se intercambian dos elementos. Ahora el que tiene que quedar a la izquierda es el mayor. La copia se hace con `Arrays.copyOf`, como en el paso 3, para no cambiar `desordenado`.

**Debe salir**, al final:

```
Pasada 1: [42, 88, 17, 63, 29, 5]
Pasada 2: [88, 42, 63, 29, 17, 5]
Pasada 3: [88, 63, 42, 29, 17, 5]
Pasada 4: [88, 63, 42, 29, 17, 5]
Pasada 5: [88, 63, 42, 29, 17, 5]
De mayor a menor: [88, 63, 42, 29, 17, 5]
```

<details>
<summary>Solución</summary>

Debajo de `ordenarBurbuja`:

```java
    // Ordena el array de mayor a menor con el método de la burbuja.
    // Igual que ordenarBurbuja, pero intercambia cuando el de la izquierda es menor.
    static void ordenarBurbujaDescendente(int[] a) {
        for (int pasada = 1; pasada < a.length; pasada++) {
            for (int i = 0; i < a.length - pasada; i++) {
                if (a[i] < a[i + 1]) {
                    // Intercambia a[i] y a[i + 1] con una variable auxiliar
                    int aux = a[i];
                    a[i] = a[i + 1];
                    a[i + 1] = aux;
                }
            }
            System.out.println("Pasada " + pasada + ": " + Arrays.toString(a));
        }
    }
```

Al final del `main`:

```java
        // Ordenar de mayor a menor, sobre otra copia
        int[] copiaDesc = Arrays.copyOf(desordenado, desordenado.length);
        ordenarBurbujaDescendente(copiaDesc);
        System.out.println("De mayor a menor: " + Arrays.toString(copiaDesc));
```

- Solo cambia la condición: `a[i] < a[i + 1]`. Si el de la izquierda es menor, se intercambian, y el menor va avanzando hacia la derecha.
- Por eso, al acabar la pasada 1, el **menor** (el 5) ya está al final, en su sitio: es lo contrario de la burbuja de menor a mayor, que deja al final el mayor.
- Las pasadas 4 y 5 no cambian nada, igual que en el paso 3: el array ya estaba ordenado.

</details>

---

## Más práctica

Tres programas de ordenar y buscar. Cada programa va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/ordenar/`; se compila y se ejecuta como en el paso 1, con el nombre de su clase (`java -cp bin ordenar.BuscarNombre`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. Buscar un nombre en la lista

Escribe el programa **`buscar-nombre`** (clase `BuscarNombre`). En el `main` está la lista de clase, `{"Noa", "Brais", "Ana", "Xoán", "Iria"}`, en ese orden. El programa lee un nombre y dice qué número tiene en la lista, contando desde 1, sin distinguir mayúsculas de minúsculas. El método `int buscarNombre(String[] lista, String nombre)` hace una búsqueda secuencial y devuelve la posición, o `-1` si no está.

**Debe salir**, con `iria`:

```
Nombre: iria
iria es el nº 5 de la lista
```

Con `ANA` sale `ANA es el nº 3 de la lista`, y con `Pablo`, `Pablo no está en la lista`.

<details>
<summary>Solución</summary>

`src/ordenar/BuscarNombre.java`:

```java
package ordenar;

import java.util.Scanner;

// buscar-nombre: busca un nombre en la lista de clase, sin distinguir mayúsculas
public class BuscarNombre {

    public static void main(String[] args) {
        String[] nombres = {"Noa", "Brais", "Ana", "Xoán", "Iria"};
        Scanner teclado = new Scanner(System.in);
        System.out.print("Nombre: ");
        String nombre = teclado.nextLine();
        int pos = buscarNombre(nombres, nombre);
        if (pos == -1) {
            System.out.println(nombre + " no está en la lista");
        } else {
            System.out.println(nombre + " es el nº " + (pos + 1) + " de la lista");
        }
    }

    // Búsqueda secuencial: devuelve la posición del nombre, o -1 si no está
    static int buscarNombre(String[] lista, String nombre) {
        for (int i = 0; i < lista.length; i++) {
            if (lista[i].equalsIgnoreCase(nombre)) {
                return i;
            }
        }
        return -1;
    }
}
```

- Es `buscarSecuencial` (paso 2) con `String`: los textos se comparan con `equalsIgnoreCase`, que no distingue mayúsculas de minúsculas, nunca con `==`.
- La lista está desordenada, así que la búsqueda tiene que ser secuencial: la binaria podría no encontrar un nombre que está (paso 6).
- Las posiciones empiezan en 0: el número de la lista es `pos + 1`, entre paréntesis para que se sume antes de unirlo al texto.

</details>

### 2. El podio

Escribe el programa **`podio`** (clase `Podio`): con las puntuaciones `{42, 17, 88, 5, 63, 29}`, escribe las tres más altas, de mayor a menor, y comprueba que el array original no ha cambiado. El método `int[] tresMejores(int[] a)` devuelve un array **nuevo** con las tres mejores.

**Debe salir**:

```
Puntuaciones: [42, 17, 88, 5, 63, 29]
Oro: 88
Plata: 63
Bronce: 42
```

<details>
<summary>Solución</summary>

`src/ordenar/Podio.java`:

```java
package ordenar;

import java.util.Arrays;

// podio: las tres puntuaciones más altas, sin cambiar el array original
public class Podio {

    public static void main(String[] args) {
        int[] puntos = {42, 17, 88, 5, 63, 29};
        int[] podio = tresMejores(puntos);
        System.out.println("Puntuaciones: " + Arrays.toString(puntos));
        System.out.println("Oro: " + podio[0]);
        System.out.println("Plata: " + podio[1]);
        System.out.println("Bronce: " + podio[2]);
    }

    // Devuelve un array nuevo con las tres puntuaciones más altas, de mayor a menor
    static int[] tresMejores(int[] a) {
        int[] ordenado = Arrays.copyOf(a, a.length);
        Arrays.sort(ordenado);                      // de menor a mayor
        int ultima = ordenado.length - 1;
        int[] mejores = {ordenado[ultima], ordenado[ultima - 1], ordenado[ultima - 2]};
        return mejores;
    }
}
```

- `Arrays.sort` cambia el array que recibe, así que se ordena una copia hecha con `Arrays.copyOf`, como en el paso 3: por eso `Puntuaciones` sale sin cambios.
- `Arrays.sort` ordena de menor a mayor: las tres mejores son las tres últimas posiciones, empezando por `ordenado.length - 1`.
- Un método puede devolver un array: el tipo de retorno es `int[]`.

</details>

### 3. Ordenar nombres con la burbuja

Escribe el programa **`burbuja-nombres`** (clase `BurbujaNombres`): ordena de la A a la Z los nombres `{"Noa", "brais", "Ana", "Xoán", "Iria"}` con el método de la burbuja, sin distinguir mayúsculas de minúsculas, y escribe el array ordenado. El método `void ordenarNombres(String[] a)` hace la ordenación.

**Debe salir**:

```
[Ana, brais, Iria, Noa, Xoán]
```

<details>
<summary>Solución</summary>

`src/ordenar/BurbujaNombres.java`:

```java
package ordenar;

import java.util.Arrays;

// burbuja-nombres: ordena nombres alfabéticamente con la burbuja y compareTo
public class BurbujaNombres {

    public static void main(String[] args) {
        String[] nombres = {"Noa", "brais", "Ana", "Xoán", "Iria"};
        ordenarNombres(nombres);
        System.out.println(Arrays.toString(nombres));
    }

    // Ordena los nombres de la A a la Z, sin distinguir mayúsculas de minúsculas
    static void ordenarNombres(String[] a) {
        for (int pasada = 1; pasada < a.length; pasada++) {
            for (int i = 0; i < a.length - pasada; i++) {
                if (a[i].toLowerCase().compareTo(a[i + 1].toLowerCase()) > 0) {
                    String aux = a[i];
                    a[i] = a[i + 1];
                    a[i + 1] = aux;
                }
            }
        }
    }
}
```

- Es `ordenarBurbuja` (paso 3) con `String`: en lugar de `a[i] > a[i + 1]`, `compareTo` da un número positivo cuando el primero va después ([Cadenas y caracteres, paso 5](03-cadenas-y-caracteres.md#paso-5--comparar-textos)).
- Se compara en minúsculas, como en `ordenAlfabetico`: así `brais` queda después de `Ana` y no al final, detrás de todas las mayúsculas, como pasaría comparando sin pasar a minúsculas.
- La variable auxiliar es un `String`, del mismo tipo que los elementos del array.

</details>

---

## Para ampliar

En el paso 3, las pasadas 4 y 5 no cambian nada: el array ya estaba ordenado. Mejora `ordenarBurbuja` para que **pare sola** en cuanto una pasada no haga ningún intercambio.

**Pista:** una variable `boolean hayCambios` que se pone a `false` al empezar cada pasada y a `true` cuando se intercambian dos elementos. El `for` de fuera sigue solo mientras `pasada < a.length && hayCambios` (para que entre la primera vez, `hayCambios` empieza en `true`).

Con el mismo `main`, las líneas de las pasadas deben quedar así:

```
Pasada 1: [17, 42, 5, 63, 29, 88]
Pasada 2: [17, 5, 42, 29, 63, 88]
Pasada 3: [5, 17, 29, 42, 63, 88]
Pasada 4: [5, 17, 29, 42, 63, 88]
```

La pasada 4 no intercambia nada, y por eso ya no hay pasada 5. Con un array que ya está ordenado, como `{5, 17, 29, 42, 63, 88}`, debe hacer una sola pasada:

```
Pasada 1: [5, 17, 29, 42, 63, 88]
```

**Dónde consultar.**

- **Ordenar a mano con la burbuja:** los [apuntes de arrays y cadenas, ordenar a mano](../apuntes.md#ordenar-a-mano-el-método-de-la-burbuja).
- **Búsqueda secuencial y binaria:** los [apuntes, buscar](../apuntes.md#buscar-secuencial-y-binaria).
- **`Arrays.sort`, `Arrays.binarySearch`, `Arrays.copyOf` y `Arrays.equals`:** el [apartado 3](../apuntes.md#3-la-clase-arrays).
- **Un array como parámetro de un método:** [UD3, apartado 3](../../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito).
- **Libro:** Paraninfo, *Programación* (edición 2021), cap. 5 «Tablas»: 5.5.1 «Tablas ordenadas» (p. 131), 5.6 «Tablas como parámetros de funciones» (p. 132), 5.7.5 «Ordenación» (p. 138) y 5.7.6 «Búsqueda» (p. 139).
