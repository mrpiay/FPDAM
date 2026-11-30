# PROG · Programa guiado · Cadenas y caracteres

**Para descargar:** el [proyecto terminado](03-cadenas-y-caracteres.zip), con la carpeta `analizador`, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`analizador`**, un programa en Java que trabaja con textos: cuenta sus vocales, sus dígitos y sus palabras, los transforma (al revés, con mayúscula en cada palabra) y los compara (orden alfabético y palíndromos). Al final, monta y parte una línea de datos en formato CSV (*Comma-Separated Values*, valores separados por comas): un nombre y tres notas al azar, separados por `;`.

El objetivo no es solo que el programa funcione, sino conocer los métodos de la clase **`String`** y de la clase **`Character`**, y aprender a **recorrer un texto carácter a carácter**, que es la base de casi todo lo que se hace con cadenas. Cada operación es un método `static` que recibe un texto y devuelve un resultado.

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
  - [Paso 1 · Crear el proyecto y probar String](#paso-1--crear-el-proyecto-y-probar-string)
  - [Paso 2 · Recorrer el texto y contar caracteres](#paso-2--recorrer-el-texto-y-contar-caracteres)
  - [Paso 3 · Contar palabras y sacar iniciales](#paso-3--contar-palabras-y-sacar-iniciales)
  - [Paso 4 · Transformar: invertir y capitalizar](#paso-4--transformar-invertir-y-capitalizar)
  - [Paso 5 · Comparar textos](#paso-5--comparar-textos)
  - [Paso 6 · Una línea CSV: partir con `;` y notas al azar](#paso-6--una-línea-csv-partir-con--y-notas-al-azar)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

El programa tiene tres tipos de operaciones:

| Tipo | Operación | Ejemplo | Resultado |
|---|---|---|---|
| Contar | Vocales, dígitos y mayúsculas | `"Java nació en 1995"` | `6` vocales, `4` dígitos, `1` mayúscula |
| Contar | Palabras | `"uno  dos   tres"` | `3`, aunque haya varios espacios seguidos |
| Contar | Iniciales | `"desarrollo de aplicaciones multiplataforma"` | `"DAM"` |
| Transformar | Invertir | `"Java"` | `"avaJ"` |
| Transformar | Capitalizar | `"  hola   MUNDO "` | `"Hola Mundo"` |
| Comparar | Orden alfabético | `"Zoe"` y `"ana"` | `ana va antes que Zoe` |
| Comparar | Palíndromo | `"Anita lava la tina"` | `true`: se lee igual al revés |
| Una línea CSV | Montarla con notas al azar y sumar sus notas | `"Ana"` | `"Ana;11;60;16"`, suma `87` |

No hay menú ni se lee nada del teclado: el `main` llama a las operaciones con textos de prueba e imprime lo que devuelven. Así se comprueba cada operación en cuanto se escribe, y la salida es siempre la misma.

## 2. Cómo se organiza el código

Todo va en una clase, `Analizador`, del paquete `cadenas`:

```
analizador/
└── src/
    └── cadenas/
        └── Analizador.java   los métodos y el main
```

| Método | Qué recibe | Qué devuelve |
|---|---|---|
| `contarVocales`, `contarDigitos`, `contarMayusculas` | Un texto | Cuántos caracteres de ese tipo tiene (`int`) |
| `contarPalabras` | Un texto | Cuántas palabras tiene (`int`) |
| `iniciales` | Un texto | Las iniciales de sus palabras, en mayúsculas (`String`) |
| `invertir` | Un texto | El texto al revés (`String`) |
| `capitalizar` | Un texto | El texto con la primera letra de cada palabra en mayúscula (`String`) |
| `soloLetras` | Un texto | Solo sus letras, en minúsculas (`String`) |
| `esPalindromo` | Un texto | `true` si se lee igual al derecho que al revés (`boolean`) |
| `ordenAlfabetico` | Dos palabras | Una frase que dice cuál va antes (`String`) |
| `lineaAlAzar` | Un nombre y un generador de números al azar | Una línea `nombre;nota;nota;nota` (`String`) |
| `sumaDeLaLinea` | Una línea `nombre;nota;nota;nota` | La suma de sus notas (`int`) |

- Todos los métodos son `static`: el `main` los llama sin crear objetos.
- Ninguno imprime: **devuelven** el resultado, y es el `main` quien lo imprime. Así se pueden reutilizar: `esPalindromo` usa `soloLetras` e `invertir`.

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto y probar String

**Qué se consigue.** El proyecto `analizador`, con un `main` que prueba los métodos básicos de `String` sobre una frase.

**Lo que hay que saber.**

- Los corchetes de `"[" + frase + "]"` no son parte del texto: sirven para **ver los espacios** del principio y del final. `frase.length()` cuenta todos los caracteres, también los espacios: 52. Tras `trim()`, que quita los del principio y del final, quedan 48.
- Las posiciones empiezan en **0**, como en los arrays: `charAt(0)` es la `J`.
- `indexOf("1995")` devuelve la posición donde **empieza** ese texto, 14. Si no está, devuelve `-1`, como los métodos de búsqueda de [las ausencias](01-arrays-ausencias.md#paso-3--buscar-un-estudiante-y-un-día).
- `substring(0, 4)` va de la posición 0 a la 4, **sin incluir la 4**: `"Java"`. Con un solo número, llega hasta el final. Se puede combinar con `indexOf`: `substring(limpia.indexOf("hoy"))` corta desde donde empieza `"hoy"`.
- `toUpperCase`, `toLowerCase` y `replace` devuelven un texto **nuevo**. La última línea muestra que `limpia` sigue igual: los `String` no cambian ([apuntes, apartado 4](../apuntes.md#4-cadenas-string)).

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/analizador/src/cadenas
cd ~/dam/prog/analizador
code .
```

Desde la carpeta `analizador/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/cadenas/*.java
java -cp bin cadenas.Analizador
```

Crea `src/cadenas/Analizador.java` con un `main` que prueba los métodos básicos de `String` sobre una frase:

```java
package cadenas;

// Analizador de textos: cuenta, transforma y compara cadenas
public class Analizador {

    // Prueba los métodos. A la derecha, lo que debe salir.
    public static void main(String[] args) {
        String frase = "  Java nació en 1995: hoy es un lenguaje MUY usado  ";

        // Los métodos de String
        System.out.println("[" + frase + "]");
        System.out.println(frase.length());                            // 52
        String limpia = frase.trim();
        System.out.println("[" + limpia + "]");
        System.out.println(limpia.length());                           // 48
        System.out.println(limpia.charAt(0));                          // J
        System.out.println(limpia.indexOf("1995"));                    // 14
        System.out.println(limpia.indexOf("Python"));                  // -1
        System.out.println(limpia.substring(0, 4));                    // Java
        System.out.println(limpia.substring(limpia.indexOf("hoy")));   // hoy es un lenguaje MUY usado
        System.out.println(limpia.contains("lenguaje"));               // true
        System.out.println(limpia.toUpperCase());
        System.out.println(limpia.toLowerCase());
        System.out.println(limpia.replace("MUY", "muy"));
        System.out.println(limpia);                                    // no ha cambiado
    }
}
```

**Comprueba que…** al compilar y ejecutar, sale:

```
[  Java nació en 1995: hoy es un lenguaje MUY usado  ]
52
[Java nació en 1995: hoy es un lenguaje MUY usado]
48
J
14
-1
Java
hoy es un lenguaje MUY usado
true
JAVA NACIÓ EN 1995: HOY ES UN LENGUAJE MUY USADO
java nació en 1995: hoy es un lenguaje muy usado
Java nació en 1995: hoy es un lenguaje muy usado
Java nació en 1995: hoy es un lenguaje MUY usado
```

| Posición | 0 | 1 | 2 | 3 | 4 | 5 | … | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Carácter de `limpia` | `J` | `a` | `v` | `a` | (espacio) | `n` | … | `1` | `9` | `9` | `5` |

---

## Paso 2 · Recorrer el texto y contar caracteres

**Qué se consigue.** Tres métodos que recorren el texto carácter a carácter y cuentan sus vocales, sus dígitos y sus mayúsculas.

**Lo que hay que saber.**

- Para contar, hay que mirar el texto **carácter a carácter**: un `for` con la posición `i`, de `0` a `length() - 1`, y `charAt(i)` en cada vuelta. Cada carácter es un `char`, y la clase `Character` dice de qué tipo es ([apuntes, la clase `Character`](../apuntes.md#la-clase-character)). Los tres métodos tienen la misma forma: un contador que empieza en 0, un recorrido con `charAt(i)` y un `if` que decide si ese carácter cuenta.
- En un `String`, el tamaño es `length()`, **con paréntesis** porque es un método; en un array, `length` va sin paréntesis.
- `contarVocales` no compara con cada vocal una a una: guarda todas en un texto, `vocales`, y pregunta con `indexOf` si el carácter está en él. Si no está, `indexOf` da `-1`.
- Antes, `Character.toLowerCase` pasa el carácter a minúscula: así la `U` de `MUY` cuenta como vocal sin escribir también las mayúsculas en `vocales`.
- `Character.isDigit` y `Character.isUpperCase` devuelven `true` o `false`, y van directamente en el `if`.

**Qué hay que hacer.**

En `Analizador.java`, encima del `main`, añade los tres métodos:

```java
    // Cuenta las vocales del texto, con tilde o sin ella, en mayúsculas o en minúsculas
    static int contarVocales(String texto) {
        String vocales = "aeiouáéíóúü";
        int cuantas = 0;
        for (int i = 0; i < texto.length(); i++) {
            char c = Character.toLowerCase(texto.charAt(i));
            if (vocales.indexOf(c) != -1) {
                cuantas++;
            }
        }
        return cuantas;
    }

    // Cuenta los dígitos del texto (del 0 al 9)
    static int contarDigitos(String texto) {
        int cuantos = 0;
        for (int i = 0; i < texto.length(); i++) {
            if (Character.isDigit(texto.charAt(i))) {
                cuantos++;
            }
        }
        return cuantos;
    }

    // Cuenta las letras mayúsculas del texto
    static int contarMayusculas(String texto) {
        int cuantas = 0;
        for (int i = 0; i < texto.length(); i++) {
            if (Character.isUpperCase(texto.charAt(i))) {
                cuantas++;
            }
        }
        return cuantas;
    }
```

Al final del `main`, añade:

```java
        // Contar caracteres
        System.out.println("Vocales: " + contarVocales(limpia));       // 17
        System.out.println("Dígitos: " + contarDigitos(limpia));       // 4
        System.out.println("Mayúsculas: " + contarMayusculas(limpia)); // 4
```

**Comprueba que…** debajo de lo del paso 1, sale:

```
Vocales: 17
Dígitos: 4
Mayúsculas: 4
```

Las mayúsculas son la `J` de `Java` y las tres letras de `MUY`. La `ó` de `nació` cuenta como vocal porque está en `vocales`; la `Y` de `MUY`, no.

---

## Paso 3 · Contar palabras y sacar iniciales

**Qué se consigue.** Partir un texto en palabras con `split` para contarlas y para sacar sus iniciales.

**Lo que hay que saber.**

- `split(" ")` parte el texto por cada espacio y devuelve un **array de `String`**, que se recorre con un for-each ([apuntes, apartado 1](../apuntes.md#1-arrays)).
- Entre dos espacios seguidos no hay nada, así que `split` deja ahí un trozo **vacío** (`""`). Por eso solo se cuentan los trozos con `length() > 0`:

  | Texto | `split(" ")` | Palabras |
  |---|---|---|
  | `"uno  dos   tres"` | `{"uno", "", "dos", "", "", "tres"}` | 3 |
  | `""` (lo que queda de `"   "` tras `trim()`) | `{""}` | 0 |

- `trim()` va antes de `split` para que los espacios del principio no dejen trozos vacíos delante.
- En `iniciales`, cada inicial es `parte.charAt(0)`, pasada a mayúscula con `Character.toUpperCase`. Al sumar un `char` a un `String`, se añade al final del texto.
- `resultado` empieza vacío (`""`) y va creciendo: `""`, `"D"`, `"DA"`, `"DAM"`. La palabra `de` no suma porque tiene solo dos letras.

**Qué hay que hacer.**

Debajo de `contarMayusculas`, añade:

```java
    // Cuenta las palabras: los trozos que quedan al partir el texto por los espacios
    static int contarPalabras(String texto) {
        String[] partes = texto.trim().split(" ");
        int cuantas = 0;
        for (String parte : partes) {
            if (parte.length() > 0) { // dos espacios seguidos dejan un trozo vacío
                cuantas++;
            }
        }
        return cuantas;
    }

    // Devuelve las iniciales de las palabras, en mayúsculas.
    // Las palabras de una o dos letras (de, la, y…) no cuentan.
    static String iniciales(String texto) {
        String resultado = "";
        for (String parte : texto.trim().split(" ")) {
            if (parte.length() > 2) {
                resultado = resultado + Character.toUpperCase(parte.charAt(0));
            }
        }
        return resultado;
    }
```

Al final del `main`, añade:

```java
        // Contar palabras y sacar iniciales
        System.out.println("Palabras: " + contarPalabras(frase));             // 10
        System.out.println("Palabras: " + contarPalabras("uno  dos   tres")); // 3
        System.out.println("Palabras: " + contarPalabras("   "));             // 0
        System.out.println(iniciales("desarrollo de aplicaciones multiplataforma")); // DAM
        System.out.println(iniciales("  sistema   operativo "));                     // SO
```

**Comprueba que…** debajo de lo del paso 2, sale:

```
Palabras: 10
Palabras: 3
Palabras: 0
DAM
SO
```

La primera línea cuenta las palabras de `frase`, con sus espacios del principio y del final: `trim()` los quita antes de partir.

---

## Paso 4 · Transformar: invertir y capitalizar

**Qué se consigue.** Dos métodos que devuelven el texto transformado: al revés y con mayúscula al principio de cada palabra.

**Lo que hay que saber.**

- `invertir` recorre el texto **hacia atrás**: empieza en la última posición, `length() - 1`, y baja hasta la 0. Cada carácter se añade al final de `resultado` ([apuntes, apartado 4](../apuntes.md#4-cadenas-string)):

  | `i` | `texto.charAt(i)` | `resultado` |
  |---|---|---|
  | Antes | | `""` |
  | 3 | `a` | `"a"` |
  | 2 | `v` | `"av"` |
  | 1 | `a` | `"ava"` |
  | 0 | `J` | `"avaJ"` |

- `capitalizar` parte el texto en palabras, como en el paso 3, y monta cada una con dos trozos: la primera letra en mayúscula (`Character.toUpperCase(parte.charAt(0))`) y el resto en minúsculas (`parte.substring(1).toLowerCase()`).
- El espacio se añade **antes** de cada palabra, salvo de la primera (cuando `resultado` aún está vacío). Así no queda un espacio de más al final, y los espacios repetidos del original desaparecen.

**Qué hay que hacer.**

Debajo de `iniciales`, añade:

```java
    // Devuelve el texto al revés: "Java" → "avaJ"
    static String invertir(String texto) {
        String resultado = "";
        for (int i = texto.length() - 1; i >= 0; i--) {
            resultado = resultado + texto.charAt(i);
        }
        return resultado;
    }

    // Pone en mayúscula la primera letra de cada palabra y el resto en minúsculas,
    // con un solo espacio entre palabras: "  hola   MUNDO " → "Hola Mundo"
    static String capitalizar(String texto) {
        String resultado = "";
        for (String parte : texto.trim().split(" ")) {
            if (parte.length() > 0) {
                String palabra = Character.toUpperCase(parte.charAt(0))
                               + parte.substring(1).toLowerCase();
                if (resultado.length() > 0) {
                    resultado = resultado + " ";
                }
                resultado = resultado + palabra;
            }
        }
        return resultado;
    }
```

Al final del `main`, añade:

```java
        // Transformar
        System.out.println(invertir("Java"));                     // avaJ
        System.out.println(invertir("1995"));                     // 5991
        System.out.println(capitalizar("  hola   MUNDO "));       // Hola Mundo
        System.out.println(capitalizar("eL qUIJOTE de la mancha")); // El Quijote De La Mancha
```

**Comprueba que…** debajo de lo del paso 3, sale:

```
avaJ
5991
Hola Mundo
El Quijote De La Mancha
```

---

## Paso 5 · Comparar textos

**Qué se consigue.** Comparar textos: si son iguales, cuál va antes en orden alfabético y si un texto es un palíndromo.

**Lo que hay que saber.**

- `soloLetras` recorre el texto y se queda con lo que `Character.isLetter` dice que es una letra: los espacios, las comas y los signos `¿` y `?` se quedan fuera.
- `esPalindromo` **reutiliza** dos métodos: limpia el texto con `soloLetras` y compara el resultado con su inverso, hecho con `invertir`. Los textos se comparan con `equals`, nunca con `==` ([apuntes, apartado 4](../apuntes.md#4-cadenas-string)).
- `compareTo` compara dos textos por **orden alfabético** y devuelve un número: negativo si el primero va antes, `0` si son iguales y positivo si va después.
- `compareTo` compara los **códigos** de los caracteres, y todas las mayúsculas tienen un código menor que las minúsculas: para él, `"Zoe"` va antes que `"ana"`. Por eso `ordenAlfabetico` pasa las dos palabras a minúsculas antes de comparar.

**Qué hay que hacer.**

Debajo de `capitalizar`, añade:

```java
    // Devuelve solo las letras del texto, en minúsculas: "¡Ana, ven!" → "anaven"
    static String soloLetras(String texto) {
        String resultado = "";
        for (int i = 0; i < texto.length(); i++) {
            char c = texto.charAt(i);
            if (Character.isLetter(c)) {
                resultado = resultado + Character.toLowerCase(c);
            }
        }
        return resultado;
    }

    // Un palíndromo se lee igual al derecho que al revés, sin contar espacios ni signos
    static boolean esPalindromo(String texto) {
        String letras = soloLetras(texto);
        return letras.equals(invertir(letras));
    }

    // Dice cuál de las dos palabras va antes en orden alfabético,
    // sin distinguir mayúsculas de minúsculas
    static String ordenAlfabetico(String a, String b) {
        int comparacion = a.toLowerCase().compareTo(b.toLowerCase());
        if (comparacion < 0) {
            return a + " va antes que " + b;
        } else if (comparacion > 0) {
            return b + " va antes que " + a;
        } else {
            return a + " y " + b + " son la misma palabra";
        }
    }
```

Al final del `main`, añade:

```java
        // Comparar
        System.out.println("Ana".equals("ana"));            // false
        System.out.println("Ana".equalsIgnoreCase("ana"));  // true
        System.out.println("Ana".compareTo("Brais"));       // -1
        System.out.println("Brais".compareTo("Ana"));       // 1
        System.out.println("Ana".compareTo("Ana"));         // 0
        System.out.println("Zoe".compareTo("ana"));         // -7
        System.out.println(ordenAlfabetico("Zoe", "ana"));    // ana va antes que Zoe
        System.out.println(ordenAlfabetico("Brais", "brais")); // Brais y brais son la misma palabra
        System.out.println(esPalindromo("Anita lava la tina"));  // true
        System.out.println(esPalindromo("¿Yo hago yoga hoy?"));  // true
        System.out.println(esPalindromo("Java"));                // false
```

**Comprueba que…** debajo de lo del paso 4, sale:

```
false
true
-1
1
0
-7
ana va antes que Zoe
Brais y brais son la misma palabra
true
true
false
```

Los números de `compareTo` son la resta de los códigos de los primeros caracteres distintos: `'A'` es 65 y `'B'`, 66, así que `"Ana".compareTo("Brais")` da 65 − 66 = −1; `'Z'` es 90 y `'a'`, 97, así que `"Zoe".compareTo("ana")` da −7.

---

## Paso 6 · Una línea CSV: partir con `;` y notas al azar

**Qué se consigue.** Montar una línea de datos `nombre;nota;nota;nota` con notas al azar, partirla en campos y sumar sus notas.

**Lo que hay que saber.**

- En un CSV, cada línea es un registro y sus campos van separados por `;` ([apuntes, apartado 5](../apuntes.md#5-datos-en-formato-csv)). `split(";")` parte la línea por cada `;`, como `split(" ")` en el paso 3: `"Ana;11;60;16"` da `{"Ana", "11", "60", "16"}`.
- Los campos son texto: para sumarlos, se limpian con `trim()` y se convierten en número con `Integer.parseInt`. El campo 0 es el nombre, así que la suma empieza en el campo 1.
- `new Random(2627)` crea un generador de números al azar, y `azar.nextInt(101)` da un entero de 0 a 100. El número, `2627`, es la **semilla**: con la misma semilla salen siempre los mismos números, en el mismo orden y en cualquier ordenador. Por eso aquí sale `Ana;11;60;16` cada vez.
- `Random` es del paquete `java.util`: hace falta `import java.util.Random;` debajo de `package cadenas;`.

**Qué hay que hacer.**

Debajo de `package cadenas;`, añade:

```java
import java.util.Random;
```

Debajo de `ordenAlfabetico`, añade:

```java
    // Monta una línea «nombre;nota;nota;nota» con tres notas al azar, de 0 a 100
    static String lineaAlAzar(String nombre, Random azar) {
        return nombre + ";" + azar.nextInt(101) + ";" + azar.nextInt(101) + ";" + azar.nextInt(101);
    }

    // Parte la línea por los ; y devuelve la suma de sus notas (los campos 1, 2 y 3)
    static int sumaDeLaLinea(String linea) {
        String[] campos = linea.split(";");
        int suma = 0;
        for (int i = 1; i < campos.length; i++) {
            suma += Integer.parseInt(campos[i].trim());
        }
        return suma;
    }
```

Al final del `main`, añade:

```java
        // Una línea CSV
        Random azar = new Random(2627);
        String linea = lineaAlAzar("Ana", azar);
        System.out.println(linea);                                     // Ana;11;60;16
        String[] campos = linea.split(";");
        System.out.println(campos.length + " campos: " + campos[0]);   // 4 campos: Ana
        System.out.println("Suma: " + sumaDeLaLinea(linea));           // Suma: 87
        System.out.println("Suma: " + sumaDeLaLinea("Luis; 7 ;8;5"));  // Suma: 20
```

**Comprueba que…** debajo de lo del paso 5, sale:

```
Ana;11;60;16
4 campos: Ana
Suma: 87
Suma: 20
```

Y que, si ejecutas otra vez, sale la misma línea; si cambias la semilla `2627` por otro número, salen otras notas. Después déjala en `2627`. En la última línea, `trim()` quita los espacios de `" 7 "` antes de convertirlo.

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| `cannot find symbol` con `length` en un `String` | Que lleve paréntesis: `texto.length()`. Sin paréntesis es para los arrays |
| `StringIndexOutOfBoundsException` | Que el recorrido llegue hasta `< texto.length()`, no `<=`, y que `invertir` empiece en `length() - 1` |
| `capitalizar` devuelve números en lugar de letras | Que la suma tenga un `String`: `char + char` suma los códigos (`'H' + 'o'` es 183), y `char + String` une los textos |
| Un método parece no cambiar el texto | Los `String` no cambian: hay que guardar lo que devuelve el método, `texto = texto.trim();` |
| `contarPalabras` cuenta de más | Que no se cuenten los trozos vacíos (`parte.length() > 0`) y que se haga `trim()` antes de `split` |
| Dos textos iguales dan `false` | Que se comparen con `equals`, no con `==` |
| `cannot find symbol` con `Random` | Que esté `import java.util.Random;` debajo de `package cadenas;` (paso 6) |
| `NumberFormatException` en `sumaDeLaLinea` | Que la suma empiece en el campo 1, no en el 0 (el nombre), y que cada campo pase por `trim()` (paso 6) |
| Sale otra línea en lugar de `Ana;11;60;16` | Que la semilla sea `2627` y que el `Random` se cree una sola vez, antes de `lineaAlAzar` (paso 6) |
| Las tildes salen mal en la terminal de Windows («naci�») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin cadenas.Analizador`. En la terminal de Linux salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `analizador` compila y prueba los métodos básicos de `String` sobre la frase (paso 1) |  |
| Salen las vocales, los dígitos y las mayúsculas de la frase (paso 2) |  |
| Salen el número de palabras y las iniciales (paso 3) |  |
| Salen el texto al revés y con mayúscula al principio de cada palabra (paso 4) |  |
| Salen las comparaciones y los palíndromos (paso 5) |  |
| Sale la línea `Ana;11;60;16`, siempre la misma, partida en 4 campos y con su suma (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Añade un método `int contarConsonantes(String texto)` que cuente las consonantes del texto: las letras que no son vocales. Los espacios, los signos y los dígitos no son consonantes. Pruébalo, debajo de la línea de las vocales del `main`, con `limpia` y con `"Ñandú 3141"`.

**Pista.** Es `contarVocales` con dos cambios en la condición: el carácter tiene que ser una letra (`Character.isLetter`) y **no** estar en la cadena de vocales (`indexOf` da `-1`).

**Debe salir**, debajo de `Vocales: 17`:

```
Consonantes: 17
Consonantes: 3
```

<details>
<summary>Solución</summary>

Debajo de `contarVocales`:

```java
    // Cuenta las consonantes del texto: las letras que no son vocales
    static int contarConsonantes(String texto) {
        String vocales = "aeiouáéíóúü";
        int cuantas = 0;
        for (int i = 0; i < texto.length(); i++) {
            char c = Character.toLowerCase(texto.charAt(i));
            if (Character.isLetter(c) && vocales.indexOf(c) == -1) {
                cuantas++;
            }
        }
        return cuantas;
    }
```

En el `main`, debajo de la línea de `contarVocales`:

```java
        System.out.println("Consonantes: " + contarConsonantes(limpia));       // 17
        System.out.println("Consonantes: " + contarConsonantes("Ñandú 3141")); // 3
```

- Sin `Character.isLetter(c)`, contaría también los espacios, los dígitos y los dos puntos, porque tampoco están en `vocales`.
- `Character.toLowerCase` hace que `MUY` cuente igual que `muy`, y la `ú` de «Ñandú» es vocal porque está en la cadena `vocales`.
- La `ñ` también es una letra para `Character.isLetter`: «Ñandú 3141» tiene tres consonantes, `Ñ`, `n` y `d`.
- `limpia` tiene 34 letras: 17 vocales y 17 consonantes (la `y` de «hoy» y «MUY» cuenta como consonante, porque no está en `vocales`).

</details>

---

## Más práctica

Cinco programas en los que el trabajo con el texto va en un método y el `main` le da los datos (leídos del teclado o escritos en el código) y escribe el resultado. Los métodos no escriben nada: devuelven el resultado, y es el `main` el que lo escribe. Cada programa va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/cadenas/`; se compila y se ejecuta como en el paso 1, con el nombre de su clase (`java -cp bin cadenas.ContarLetra`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. Cuántas veces sale una letra

Escribe el programa **`contar-letra`** (clase `ContarLetra`): lee un texto y una letra, y escribe cuántas veces sale la letra en el texto, sin distinguir mayúsculas de minúsculas. El método `int contarLetra(String texto, char letra)` recibe los dos y devuelve cuántas veces sale.

**Debe salir**, con `Anita lava la tina` y `a`:

```
Texto: Anita lava la tina
Letra: a
La a sale 6 veces
```

Con `JAVA es java` y `A` sale `La A sale 4 veces`: cuentan las mayúsculas y las minúsculas.

<details>
<summary>Solución</summary>

`src/cadenas/ContarLetra.java`:

```java
package cadenas;

import java.util.Scanner;

// contar-letra: cuántas veces sale una letra en un texto, sin distinguir mayúsculas
public class ContarLetra {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Texto: ");
        String texto = teclado.nextLine();
        System.out.print("Letra: ");
        char letra = teclado.nextLine().charAt(0);
        System.out.println("La " + letra + " sale " + contarLetra(texto, letra) + " veces");
    }

    // Devuelve cuántas veces sale la letra en el texto, en mayúsculas o en minúsculas
    static int contarLetra(String texto, char letra) {
        char buscada = Character.toLowerCase(letra);
        int veces = 0;
        for (int i = 0; i < texto.length(); i++) {
            if (Character.toLowerCase(texto.charAt(i)) == buscada) {
                veces++;
            }
        }
        return veces;
    }
}
```

- La letra se lee como una línea y se queda su primer carácter: `teclado.nextLine().charAt(0)`.
- Es el recorrido de `contarVocales` (paso 2): un contador, `charAt(i)` en cada vuelta y un `if`.
- Los dos caracteres se pasan a minúscula antes de compararlos, así que `A` y `a` cuentan igual. Dos `char` se comparan con `==`: no son `String`.

</details>

### 2. El nombre de usuario

Escribe el programa **`nombre-usuario`** (clase `Usuario`): lee el nombre y los apellidos de una persona, con un espacio entre cada palabra, y escribe su nombre de usuario: la inicial del nombre y el primer apellido, todo en minúsculas. El método `String nombreUsuario(String nombreCompleto)` recibe el texto y devuelve el nombre de usuario.

**Debe salir**, con `Ana Souto Pérez`:

```
Nombre y apellidos: Ana Souto Pérez
Usuario: asouto
```

Con `Xoán Pena Lago` sale `Usuario: xpena`, y con `  ana souto` (con espacios delante), `Usuario: asouto`.

<details>
<summary>Solución</summary>

`src/cadenas/Usuario.java`:

```java
package cadenas;

import java.util.Scanner;

// nombre-usuario: el nombre de usuario a partir del nombre y los apellidos
public class Usuario {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Nombre y apellidos: ");
        String nombreCompleto = teclado.nextLine();
        System.out.println("Usuario: " + nombreUsuario(nombreCompleto));
    }

    // Devuelve la inicial del nombre y el primer apellido, en minúsculas:
    // "Ana Souto Pérez" → "asouto"
    static String nombreUsuario(String nombreCompleto) {
        String[] partes = nombreCompleto.trim().split(" ");
        String nombre = partes[0];
        String apellido = partes[1];
        return (nombre.charAt(0) + apellido).toLowerCase();
    }
}
```

- `trim()` quita los espacios del principio y `split(" ")` parte el texto en palabras, como en `contarPalabras` (paso 3): `partes[0]` es el nombre y `partes[1]`, el primer apellido.
- `nombre.charAt(0) + apellido` une un `char` con un `String`, y el resultado es un `String`: `"ASouto"`. Después, `toLowerCase()` lo pasa todo a minúsculas.
- Los paréntesis hacen que `toLowerCase()` se aplique a lo unido, no solo al apellido.

</details>

### 3. ¿Solo tiene cifras?

Escribe el programa **`solo-digitos`** (clase `SoloDigitos`): pide textos hasta que se deja uno vacío (se pulsa **Intro** sin escribir nada), y de cada uno dice si solo tiene cifras. El método `boolean soloDigitos(String texto)` devuelve si todos los caracteres del texto son dígitos.

**Debe salir**, con `3141`, `12a`, `-5`, `007` y un texto vacío:

```
Texto (vacío para terminar): 3141
"3141" solo tiene cifras
Texto (vacío para terminar): 12a
"12a" no es un número
Texto (vacío para terminar): -5
"-5" no es un número
Texto (vacío para terminar): 007
"007" solo tiene cifras
Texto (vacío para terminar):
```

<details>
<summary>Solución</summary>

`src/cadenas/SoloDigitos.java`:

```java
package cadenas;

import java.util.Scanner;

// solo-digitos: dice si un texto es un número entero sin signo, solo con cifras
public class SoloDigitos {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        System.out.print("Texto (vacío para terminar): ");
        String texto = teclado.nextLine();
        while (texto.length() > 0) {
            if (soloDigitos(texto)) {
                System.out.println("\"" + texto + "\" solo tiene cifras");
            } else {
                System.out.println("\"" + texto + "\" no es un número");
            }
            System.out.print("Texto (vacío para terminar): ");
            texto = teclado.nextLine();
        }
    }

    // Devuelve true si todos los caracteres del texto son dígitos
    static boolean soloDigitos(String texto) {
        for (int i = 0; i < texto.length(); i++) {
            if (!Character.isDigit(texto.charAt(i))) {
                return false;       // un carácter que no es dígito: ya se sabe
            }
        }
        return true;
    }
}
```

- El `return false` dentro del `for` termina el método en cuanto aparece un carácter que no es un dígito, como `esPrimo` en [Métodos](../../UD3-funciones/programas/01-metodos.md#más-práctica). Si el recorrido acaba sin encontrar ninguno, se llega al `return true`.
- `-5` no pasa: el signo `-` no es un dígito para `Character.isDigit`.
- `\"` escribe unas comillas dentro de un texto: sin la barra, las comillas cerrarían el `String`.
- El bucle termina con un texto vacío: `length()` vale 0.

</details>

### 4. Las líneas de un CSV, en arrays

Escribe el programa **`cargar-csv`** (clase `CargarCsv`): con las líneas `{"nombre;t1;t2;t3", "Noa;11;60;16", "Brais; 9 ;46;19", "Ana;6;64;44"}`, una cabecera y una línea por estudiante, carga los nombres en un array y las notas en una matriz, una fila por estudiante, y escríbelos con `Arrays.toString`. Escribe dos métodos: `String[] cargarNombres(String[] lineas)` y `int[][] cargarNotas(String[] lineas)`; los dos se saltan la cabecera.

**Debe salir:**

```
Nombres: [Noa, Brais, Ana]
Noa: [11, 60, 16]
Brais: [9, 46, 19]
Ana: [6, 64, 44]
```

<details>
<summary>Solución</summary>

`src/cadenas/CargarCsv.java`:

```java
package cadenas;

import java.util.Arrays;

// cargar-csv: las líneas de un CSV, en un array de nombres y una matriz de notas
public class CargarCsv {

    public static void main(String[] args) {
        String[] lineas = {"nombre;t1;t2;t3", "Noa;11;60;16", "Brais; 9 ;46;19", "Ana;6;64;44"};

        String[] nombres = cargarNombres(lineas);
        int[][] notas = cargarNotas(lineas);
        System.out.println("Nombres: " + Arrays.toString(nombres));
        for (int fila = 0; fila < notas.length; fila++) {
            System.out.println(nombres[fila] + ": " + Arrays.toString(notas[fila]));
        }
    }

    // Devuelve el campo 0 de cada línea, sin la cabecera
    static String[] cargarNombres(String[] lineas) {
        String[] nombres = new String[lineas.length - 1];
        for (int i = 1; i < lineas.length; i++) {
            nombres[i - 1] = lineas[i].split(";")[0].trim();
        }
        return nombres;
    }

    // Devuelve una fila por línea, sin la cabecera, con los campos 1, 2 y 3 convertidos en número
    static int[][] cargarNotas(String[] lineas) {
        int[][] notas = new int[lineas.length - 1][3];
        for (int i = 1; i < lineas.length; i++) {
            String[] campos = lineas[i].split(";");
            for (int col = 0; col < 3; col++) {
                notas[i - 1][col] = Integer.parseInt(campos[col + 1].trim());
            }
        }
        return notas;
    }
}
```

- Son los pasos del [apartado 5 de los apuntes](../apuntes.md#5-datos-en-formato-csv): saltar la cabecera, partir cada línea con `split(";")`, limpiar con `trim` y convertir los números con `Integer.parseInt`, como `sumaDeLaLinea` en el [paso 6](#paso-6--una-línea-csv-partir-con--y-notas-al-azar).
- Los bucles empiezan en la línea 1 (la 0 es la cabecera), y cada línea va a la posición `i - 1`: por eso los arrays tienen `lineas.length - 1` posiciones.
- `lineas[i].split(";")[0]` parte la línea y se queda con el campo 0, el nombre. Las notas son los campos 1, 2 y 3, que van a las columnas 0, 1 y 2: `campos[col + 1]`.
- `trim()` quita los espacios de `" 9 "` antes de convertirlo: sin él, `Integer.parseInt` lanzaría `NumberFormatException`.

</details>

### 5. Un nombre escrito de otra forma

Escribe el programa **`normalizar-nombre`** (clase `NormalizarNombre`): en una lista, los nombres tienen la forma `Nombre07`, pero se pueden escribir como `nombre 7`, `NOMBRE07` o ` Nombre07 `. El método `String normalizar(String texto)` quita los espacios, pasa el texto a minúsculas y, si lo que queda es `nombre` y una o dos cifras, lo devuelve en la forma de la lista; si no, devuelve `""`. Pruébalo con `nombre 7`, `NOMBRE07`, ` Nombre07 `, `Nombre7x` y `Ana`.

**Debe salir:**

```
"nombre 7" es Nombre07
"NOMBRE07" es Nombre07
" Nombre07 " es Nombre07
"Nombre7x" no es un nombre de la lista
"Ana" no es un nombre de la lista
```

<details>
<summary>Solución</summary>

`src/cadenas/NormalizarNombre.java`:

```java
package cadenas;

// normalizar-nombre: «nombre 7», «NOMBRE07» o « Nombre07 » se escriben como «Nombre07»
public class NormalizarNombre {

    public static void main(String[] args) {
        String[] escritos = {"nombre 7", "NOMBRE07", " Nombre07 ", "Nombre7x", "Ana"};
        for (String e : escritos) {
            String nombre = normalizar(e);
            if (nombre.length() > 0) {
                System.out.println("\"" + e + "\" es " + nombre);
            } else {
                System.out.println("\"" + e + "\" no es un nombre de la lista");
            }
        }
    }

    // Devuelve el nombre en la forma «NombreNN», o "" si lo escrito no tiene esa forma
    static String normalizar(String texto) {
        String limpio = texto.replace(" ", "").toLowerCase();
        if (limpio.length() < 7 || limpio.length() > 8 || limpio.indexOf("nombre") != 0) {
            return "";
        }
        String cifras = limpio.substring(6);
        for (int i = 0; i < cifras.length(); i++) {
            if (!Character.isDigit(cifras.charAt(i))) {
                return "";
            }
        }
        return String.format("Nombre%02d", Integer.parseInt(cifras));
    }
}
```

- `replace(" ", "")` cambia cada espacio por nada: quita también los de en medio, que `trim()` dejaría. Después, `toLowerCase()` hace que `NOMBRE` y `nombre` sean lo mismo ([apuntes, apartado 4](../apuntes.md#4-cadenas-string)).
- `indexOf("nombre") != 0`: el texto tiene que **empezar** por `nombre`. Con la longitud, de 7 a 8 caracteres, quedan una o dos posiciones para las cifras, que se sacan con `substring(6)`.
- Las cifras se comprueban con `Character.isDigit`, como en `soloDigitos`, de «¿Solo tiene cifras?». Así `Integer.parseInt` nunca recibe una letra.
- `String.format("Nombre%02d", 7)` escribe el número con dos cifras, con un cero delante si hace falta: `Nombre07`.
- Con una expresión regular se hace lo mismo en menos líneas: es el [paso 3 de Expresiones regulares](05-expresiones-regulares.md#paso-3--limpiar-y-después-comprobar).

</details>

---

## Para ampliar

Añade un método que analice una contraseña:

```java
static boolean esSegura(String clave)
```

Devuelve `true` si la contraseña cumple todas estas reglas, y `false` si falla alguna:

1. Tiene al menos 8 caracteres.
2. Tiene al menos una mayúscula, una minúscula y un dígito.
3. No tiene espacios.

**Pista:** primero se comprueba la longitud. Después, un recorrido con `charAt(i)` y tres variables `boolean` que empiezan en `false` (`hayMayuscula`, `hayMinuscula`, `hayDigito`) y se ponen a `true` cuando aparece un carácter de ese tipo; `Character.isLowerCase` y `Character.isWhitespace` (¿es un espacio?) completan lo del paso 2. Al acabar el recorrido, la contraseña es segura si las tres valen `true`.

Para probarlo, añade al final del `main`:

```java
        // Para ampliar: contraseñas
        System.out.println(esSegura("abc"));          // false: menos de 8 caracteres
        System.out.println(esSegura("abcdefgh"));     // false: ni mayúscula ni dígito
        System.out.println(esSegura("Abcdefg1"));     // true
        System.out.println(esSegura("Abc defg1"));    // false: tiene un espacio
        System.out.println(esSegura("ABCDEFG1"));     // false: ninguna minúscula
        System.out.println(esSegura("Contraseña2"));  // true: la ñ también es minúscula
```

**Debe salir**, debajo de lo del paso 6:

```
false
false
true
false
false
true
```

**Dónde consultar.**

- **Métodos de `String`:** los [apuntes de arrays y cadenas, apartado 4](../apuntes.md#4-cadenas-string).
- **La clase `Character` y recorrer un texto carácter a carácter:** [la clase `Character`](../apuntes.md#la-clase-character), en el mismo apartado.
- **Arrays y for-each** (el resultado de `split`): el [apartado 1](../apuntes.md#1-arrays).
- **El formato CSV y los datos al azar con semilla:** el [apartado 5](../apuntes.md#5-datos-en-formato-csv).
- **Libro:** Paraninfo, *Programación* (edición 2021), cap. 6 «Cadenas de caracteres»: 6.2 «Clase Character» (p. 166) y 6.3 «Clase String» (p. 169), con la comparación en 6.3.2 (p. 171) y la búsqueda en 6.3.6 (p. 178).
