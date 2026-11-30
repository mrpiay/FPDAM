# PROG · Programa guiado · Expresiones regulares: comprobar y limpiar

**Para descargar:** el [proyecto terminado](05-expresiones-regulares.zip), con la carpeta `regex`, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`regex`**, un programa en Java que usa expresiones regulares con dos métodos de `String`:

- **`matches`** comprueba si un texto **entero** tiene un formato: un código postal (5 cifras) o un DNI (documento nacional de identidad: 8 cifras y una letra mayúscula).
- **`replaceAll`** cambia por otro texto **cada trozo** que encaja con un patrón: por ejemplo, quita todos los espacios.

Con los dos se comprueba que un dato tiene el formato correcto antes de usarlo, como las líneas de un CSV (*Comma-Separated Values*, valores separados por comas) en la «Más práctica», y se limpia lo que se escribe para que el programa lo entienda.

### El flujo

Cada vez que se usa una expresión regular pasa esto, siempre en este orden:

1. **Se escribe el patrón** como un texto de Java, con la barra doble: `\d{5}` se escribe `"\\d{5}"`.
2. **Se aplica a un texto.** `matches` mira si el texto entero encaja y devuelve `true` o `false`. `replaceAll` busca cada trozo que encaja y devuelve un texto **nuevo** con esos trozos cambiados; el original no cambia.
3. **Se usa el resultado:** se escribe, va en un `if` o se guarda en otra variable.

```
" 15 001 " ──► replaceAll("\\s+", "") ──► "15001" ──► matches("\\d{5}") ──► true
```

No hay menú ni se lee nada del teclado: el `main` aplica los patrones a textos de prueba y escribe lo que sale, así que la salida es siempre la misma. Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Comprobar un formato con `matches`

**Qué se consigue.** El proyecto `regex`, con un `main` que dice qué textos son un código postal y cuáles un DNI.

**Lo que hay que saber.**

- `texto.matches(patron)` devuelve `true` si el texto **entero** encaja con el patrón: a `280135` le sobra una cifra y a `2801` le falta una ([apuntes de expresiones regulares, apartado 1](../apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular)).
- `\d` encaja con un dígito y `{5}` repite lo de delante 5 veces. `28O13` falla porque lleva la letra O en lugar de un cero ([apartado 2](../apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- `[A-Z]` encaja con **una** letra mayúscula: `12345678z` no es un DNI.
- En Java, la barra se escribe dos veces: `\d` se escribe `"\\d"`. Con una sola, el programa no compila.

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/regex/src/regex
cd ~/dam/prog/regex
code .
```

Crea `src/regex/Principal.java`:

```java
package regex;

// regex: comprobar un formato con matches y cambiar trozos con replaceAll
public class Principal {

    public static void main(String[] args) {
        // Paso 1: comprobar un formato con matches
        String[] codigos = {"28013", "2801", "28O13", "280135"};
        for (String c : codigos) {
            System.out.println(c + " es código postal: " + c.matches("\\d{5}"));
        }
        String[] dnis = {"12345678Z", "1234567Z", "12345678z"};
        for (String d : dnis) {
            System.out.println(d + " es DNI: " + d.matches("\\d{8}[A-Z]"));
        }
    }
}
```

Desde la carpeta `regex/`, se compila y se ejecuta siempre con:

```bash
javac -d bin src/regex/*.java
java -cp bin regex.Principal
```

**Comprueba que…** sale:

```
28013 es código postal: true
2801 es código postal: false
28O13 es código postal: false
280135 es código postal: false
12345678Z es DNI: true
1234567Z es DNI: false
12345678z es DNI: false
```

**Si falla…** con `illegal escape character`, el patrón tiene una sola barra: `"\d{5}"` va como `"\\d{5}"`.

---

## Paso 2 · Cambiar trozos con `replaceAll`

**Qué se consigue.** Quitar todos los espacios de un texto, dejar uno solo entre palabras y tapar las cifras.

**Lo que hay que saber.**

- `texto.replaceAll(patron, nuevo)` cambia **cada** trozo que encaja con el patrón por `nuevo`, y devuelve un texto nuevo ([apuntes de expresiones regulares, apartado 1](../apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular)).
- `\s` encaja con un espacio en blanco y `+` repite lo de delante **una o más** veces: `\s+` es un grupo de espacios seguidos, sea de uno o de tres ([apartado 2](../apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- `trim()` solo quita los espacios del principio y del final; `replaceAll("\\s+", "")` quita también los de en medio.
- Los corchetes de `"[" + … + "]"` no son parte del texto: sirven para ver si quedan espacios.

**Qué hay que hacer.**

Al final del `main`, añade:

```java
        // Paso 2: cambiar trozos con replaceAll
        System.out.println("[" + " 15 0 01 ".replaceAll("\\s+", "") + "]");
        System.out.println("[" + "uno   dos  tres".replaceAll("\\s+", " ") + "]");
        System.out.println("Nombre07".replaceAll("\\d", "#"));
```

**Comprueba que…** debajo de lo del paso 1, sale:

```
[15001]
[uno dos tres]
Nombre##
```

- La primera línea cambia cada grupo de espacios por nada, `""`: no queda ninguno.
- La segunda cambia cada grupo de espacios por **uno**: entre las palabras queda un espacio.
- La tercera cambia cada dígito por `#`: hay dos, `0` y `7`.

---

## Paso 3 · Limpiar y después comprobar

**Qué se consigue.** Aceptar un código postal aunque se haya escrito con espacios: primero se limpia y después se comprueba.

**Lo que hay que saber.**

- Es el flujo de la introducción: `replaceAll` quita los espacios y `matches` comprueba lo que queda ([apuntes de expresiones regulares, apartado 4](../apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe)).
- El orden importa: con los espacios, `" 15001 ".matches("\\d{5}")` da `false`, porque el texto entero no son 5 cifras.
- `replaceAll` no cambia `e`: lo limpio se guarda en otra variable, `limpio`, porque los `String` no cambian ([apuntes de la UD4, apartado 4](../apuntes.md#4-cadenas-string)).

**Qué hay que hacer.**

Al final del `main`, añade:

```java
        // Paso 3: limpiar y después comprobar
        String[] escritos = {" 15001 ", "15 001", "15 0 01x"};
        for (String e : escritos) {
            String limpio = e.replaceAll("\\s+", "");
            System.out.println("[" + e + "] → [" + limpio + "] es código postal: " + limpio.matches("\\d{5}"));
        }
```

**Comprueba que…** debajo de lo del paso 2, sale:

```
[ 15001 ] → [15001] es código postal: true
[15 001] → [15001] es código postal: true
[15 0 01x] → [15001x] es código postal: false
```

El tercero sigue sin ser un código postal después de limpiarlo: le sobra la `x`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `error: illegal escape character` | En el patrón de Java, la barra va doble: `"\\d"`, no `"\d"` (paso 1) |
| `Error: Could not find or load main class regex.Principal` | La línea `package` y la carpeta no coinciden, o se ha ejecutado desde otra carpeta: desde `regex/`, `java -cp bin regex.Principal` (paso 1) |
| `matches` da `false` con un texto que parece correcto | `matches` comprueba el texto **entero**: un espacio o un carácter de más hacen que no encaje. Se limpia antes con `replaceAll` (paso 3) |
| Quedan espacios en medio del texto | Se ha usado `trim()`, que solo quita los de los extremos: `replaceAll("\\s+", "")` (paso 2) |
| El texto no cambia después de `replaceAll` | Los `String` no cambian: se guarda lo que devuelve, `String limpio = e.replaceAll(…)` (paso 3) |
| Las tildes salen mal en la terminal de Windows («c�digo») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin regex.Principal`; en la terminal de Ubuntu salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `regex` compila y dice qué textos son códigos postales y DNI (paso 1) |  |
| `replaceAll` quita todos los espacios, deja uno entre palabras y tapa las cifras (paso 2) |  |
| Un código postal escrito con espacios se acepta después de limpiarlo, y uno con una letra, no (paso 3) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Añade al paso 1 la comprobación de matrículas de coche, con un formato simplificado: 4 cifras y 3 letras mayúsculas, como `1234BCD`. Pruébala con `1234BCD`, `123BCD`, `1234bcd` y `1234BC5`.

**Pista.** Es como el DNI: un array con los textos, un for-each y `matches`. El patrón del DNI, `"\\d{8}[A-Z]"`, son 8 cifras y una letra; `{3}` detrás de `[A-Z]` pide tres letras seguidas.

**Debe salir**, debajo de los DNI:

```
1234BCD es matrícula: true
123BCD es matrícula: false
1234bcd es matrícula: false
1234BC5 es matrícula: false
```

<details>
<summary>Solución</summary>

En el `main`, debajo del `for` de los DNI:

```java
        String[] matriculas = {"1234BCD", "123BCD", "1234bcd", "1234BC5"};
        for (String m : matriculas) {
            System.out.println(m + " es matrícula: " + m.matches("\\d{4}[A-Z]{3}"));
        }
```

- `\d{4}`: cuatro cifras; `[A-Z]{3}`: tres letras mayúsculas. `matches` exige que encaje el texto entero.
- `123BCD` falla porque le falta una cifra; `1234bcd`, porque las letras están en minúscula y `[A-Z]` solo admite mayúsculas; `1234BC5`, porque el último carácter es una cifra.
- Las matrículas reales no usan vocales ni algunas letras como la Ñ y la Q. Con este patrón, `1234AEI` también daría `true`.

</details>

---

## Más práctica

Cuatro programas cortos: uno comprueba con `matches`, otro cambia trozos con `replaceAll`, otro limpia y comprueba, y el último comprueba las líneas de un CSV antes de cargarlas. Cada uno va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y su clase en `src/regex/` (`mkdir -p ~/dam/prog/validar-telefonos/src/regex`); se compila con `javac -d bin src/regex/*.java` y se ejecuta con el nombre de su clase (`java -cp bin regex.Telefonos`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. Teléfonos móviles

Escribe el programa **`validar-telefonos`** (clase `Telefonos`): comprueba cuáles de estos textos son un teléfono móvil, con un formato simplificado: 9 cifras, la primera un 6 o un 7. Los textos son `612345678`, `712345678`, `812345678`, `61234567`, `6123456789` y `61234567a`.

**Debe salir:**

```
612345678 es móvil: true
712345678 es móvil: true
812345678 es móvil: false
61234567 es móvil: false
6123456789 es móvil: false
61234567a es móvil: false
```

<details>
<summary>Solución</summary>

`src/regex/Telefonos.java`:

```java
package regex;

// validar-telefonos: qué textos son un móvil de 9 cifras que empieza por 6 o por 7
public class Telefonos {

    public static void main(String[] args) {
        String[] telefonos = {"612345678", "712345678", "812345678", "61234567", "6123456789", "61234567a"};
        for (String t : telefonos) {
            System.out.println(t + " es móvil: " + t.matches("[67]\\d{8}"));
        }
    }
}
```

- `[67]` encaja con **un** carácter, el 6 o el 7, y `\d{8}`, con las otras ocho cifras: nueve en total ([apuntes de expresiones regulares, apartado 2](../apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- `812345678` falla por la primera cifra; `61234567`, porque le falta una; `6123456789`, porque le sobra una, y `matches` exige que encaje el texto entero; `61234567a`, porque `\d` no encaja con una letra.

</details>

### 2. Ocultar las cifras

Escribe el programa **`ocultar-cifras`** (clase `OcultarCifras`): escribe estos textos con cada cifra cambiada por un asterisco: `Tarjeta 1234 5678`, `DNI 12345678Z` y `Sin cifras`.

**Debe salir:**

```
Tarjeta **** ****
DNI ********Z
Sin cifras
```

<details>
<summary>Solución</summary>

`src/regex/OcultarCifras.java`:

```java
package regex;

// ocultar-cifras: cambia cada cifra de un texto por un asterisco
public class OcultarCifras {

    public static void main(String[] args) {
        String[] textos = {"Tarjeta 1234 5678", "DNI 12345678Z", "Sin cifras"};
        for (String t : textos) {
            System.out.println(t.replaceAll("\\d", "*"));
        }
    }
}
```

- `\d` encaja con **una** cifra, así que cada cifra se cambia por un asterisco: `1234` da `****`. Con `\d+`, cada grupo de cifras seguidas se cambiaría por **un** solo asterisco: `Tarjeta * *`.
- El asterisco es el texto nuevo, no un patrón: no lleva barra.
- Si no hay nada que encaje, `replaceAll` devuelve el texto igual: `Sin cifras`.

</details>

### 3. Un teléfono escrito con espacios

Escribe el programa **`limpiar-telefono`** (clase `LimpiarTelefono`): de cada uno de estos textos, quita los espacios y dice si lo que queda es un móvil, como en el programa 1: ` 612 34 56 78 `, `712345678`, `612 34 56` y `8 1234 5678`.

**Debe salir:**

```
612345678 es móvil
712345678 es móvil
6123456 no es un móvil
812345678 no es un móvil
```

<details>
<summary>Solución</summary>

`src/regex/LimpiarTelefono.java`:

```java
package regex;

// limpiar-telefono: quita los espacios de un teléfono y comprueba si es un móvil
public class LimpiarTelefono {

    public static void main(String[] args) {
        String[] escritos = {" 612 34 56 78 ", "712345678", "612 34 56", "8 1234 5678"};
        for (String e : escritos) {
            String limpio = e.replaceAll("\\s+", "");
            if (limpio.matches("[67]\\d{8}")) {
                System.out.println(limpio + " es móvil");
            } else {
                System.out.println(limpio + " no es un móvil");
            }
        }
    }
}
```

- Es el paso 3 con otro patrón: primero `replaceAll` y después `matches`, sobre lo limpio.
- `612 34 56` se queda en 7 cifras: le faltan dos. `8 1234 5678` tiene 9, pero empieza por 8.

</details>

### 4. Las líneas válidas de un CSV

Escribe el programa **`lineas-validas`** (clase `LineasValidas`): antes de cargar un CSV, comprueba qué líneas tienen la forma `Nombre;nota;nota;nota`: un nombre con la primera letra en mayúscula y las demás en minúscula, sin tildes, y tres números de 1 a 3 cifras, todo separado por `;`. Las líneas son `Noa;11;60;16`, `Brais;9;46;19`, `Ana;8a;64;44`, `iria;6;64;44` y `Lois;6;64`. El método `boolean lineaValida(String linea)` hace la comprobación; al final, se escribe cuántas son válidas.

**Debe salir:**

```
Noa;11;60;16 es válida
Brais;9;46;19 es válida
Ana;8a;64;44 no es válida
iria;6;64;44 no es válida
Lois;6;64 no es válida
Válidas: 2 de 5
```

<details>
<summary>Solución</summary>

`src/regex/LineasValidas.java`:

```java
package regex;

// lineas-validas: qué líneas de un CSV tienen la forma «Nombre;nota;nota;nota»
public class LineasValidas {

    public static void main(String[] args) {
        String[] lineas = {"Noa;11;60;16", "Brais;9;46;19", "Ana;8a;64;44", "iria;6;64;44", "Lois;6;64"};
        int validas = 0;
        for (String linea : lineas) {
            if (lineaValida(linea)) {
                System.out.println(linea + " es válida");
                validas++;
            } else {
                System.out.println(linea + " no es válida");
            }
        }
        System.out.println("Válidas: " + validas + " de " + lineas.length);
    }

    // Una mayúscula y una o más minúsculas, y tres números de 1 a 3 cifras, todo separado por ;
    static boolean lineaValida(String linea) {
        return linea.matches("[A-Z][a-z]+;\\d{1,3};\\d{1,3};\\d{1,3}");
    }
}
```

- `[A-Z][a-z]+` es una mayúscula y una o más minúsculas; `\d{1,3}`, un número de 1 a 3 cifras; el `;` encaja consigo mismo ([apuntes de expresiones regulares, apartado 2](../apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- `Ana;8a;64;44` falla por la `a` de la nota; `iria;6;64;44`, por la minúscula del principio; `Lois;6;64`, porque le falta una nota, y `matches` exige que encaje la línea entera.
- Comprobar la línea **antes** de partirla evita que `Integer.parseInt` lance `NumberFormatException` con `8a` al cargarla ([apuntes de expresiones regulares, apartado 4](../apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe)).
- `[a-z]` no incluye las letras con tilde: `Xoán` no sería válida. Para admitirlas, se añaden al grupo: `[a-záéíóúñ]`.

</details>

---

## Para ampliar

- **Buscar trozos dentro de un texto** (todas las fechas de un párrafo, por ejemplo) se hace con las clases `Pattern` y `Matcher`: [apuntes de expresiones regulares, apartado 3](../apuntes-expresiones-regulares.md#3-buscar-dentro-de-un-texto-pattern-y-matcher).
- **Los símbolos de las expresiones regulares:** los [apuntes, apartado 2](../apuntes-expresiones-regulares.md#2-la-sintaxis-básica), y la tabla del principio de [Pattern](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/regex/Pattern.html), en la documentación oficial de Java 21 (en inglés).
- **Probar un patrón** antes de ponerlo en el programa: [RegexPlanet](https://www.regexplanet.com/advanced/java/index.html).
