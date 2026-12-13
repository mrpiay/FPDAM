# PROG · A45 · Expresiones regulares: comprobar y limpiar

**Para descargar:** el [proyecto terminado](A45-expresiones-regulares.zip), con la carpeta `regex`, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`regex`**, un programa en Java que usa expresiones regulares para comprobar, limpiar, buscar y validar textos:

- **`matches`** comprueba si un texto **entero** tiene un formato: un código postal (5 cifras) o un DNI (documento nacional de identidad: 8 cifras y una letra mayúscula).
- **`replaceAll`** cambia por otro texto **cada trozo** que encaja con un patrón: por ejemplo, quita todos los espacios.
- **`Pattern`** y **`Matcher`** **buscan** dentro de un texto cada trozo que encaja con un patrón, como todas las fechas de una frase, y con los **grupos** sacan sus partes: el día, el mes y el año.

Al final, todo junto en un pequeño taller de procesado de texto: cada línea `nombre;email;fecha;nota` se parte con `split` y cada campo se comprueba con su expresión regular, para saber qué líneas son válidas y qué campo falla en las demás. Es lo que se hace antes de cargar los datos de un CSV (*Comma-Separated Values*, valores separados por comas).

### El flujo

Cada vez que se usa una expresión regular pasa esto, siempre en este orden:

1. **Se escribe el patrón** como un texto de Java, con la barra doble: `\d{5}` se escribe `"\\d{5}"`.
2. **Se aplica a un texto.** `matches` mira si el texto entero encaja y devuelve `true` o `false`. `replaceAll` busca cada trozo que encaja y devuelve un texto **nuevo** con esos trozos cambiados; el original no cambia. Un `Matcher` va dando, uno a uno, los trozos que encajan.
3. **Se usa el resultado:** se escribe, va en un `if` o se guarda en otra variable.

```
" 15 001 " ──► replaceAll("\\s+", "") ──► "15001" ──► matches("\\d{5}") ──► true
```

No hay menú ni se lee nada del teclado: el `main` aplica los patrones a textos de prueba y escribe lo que sale, así que la salida es siempre la misma. Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Paso 1 · Comprobar un formato con `matches`](#paso-1--comprobar-un-formato-con-matches)
- [Paso 2 · Cambiar trozos con `replaceAll`](#paso-2--cambiar-trozos-con-replaceall)
- [Paso 3 · Limpiar y después comprobar](#paso-3--limpiar-y-después-comprobar)
- [Paso 4 · Buscar trozos con `Pattern` y `Matcher`](#paso-4--buscar-trozos-con-pattern-y-matcher)
- [Paso 5 · Sacar las partes con grupos](#paso-5--sacar-las-partes-con-grupos)
- [Paso 6 · Validar líneas campo a campo](#paso-6--validar-líneas-campo-a-campo)
- [Si algo falla](#si-algo-falla)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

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

## Paso 4 · Buscar trozos con `Pattern` y `Matcher`

**Qué se consigue.** Encontrar todas las fechas `dd/mm/aaaa` de una frase y contarlas: no se pregunta si el texto **es** una fecha, sino **dónde hay** fechas dentro de él.

**Lo que hay que saber.**

- `matches` solo dice si el texto **entero** encaja. Para buscar trozos dentro de un texto se usan dos clases del paquete `java.util.regex`, que hay que importar ([apuntes de expresiones regulares, apartado 3](../apuntes-expresiones-regulares.md#3-buscar-dentro-de-un-texto-pattern-y-matcher)):
  - `Pattern.compile(patron)` prepara el patrón y devuelve un `Pattern`.
  - `fecha.matcher(texto)` aplica ese patrón a un texto y devuelve un `Matcher`, que recorre el texto de izquierda a derecha.
- `m.find()` busca el **siguiente** trozo que encaja: si lo encuentra, devuelve `true` y se queda en él; cuando no quedan más, devuelve `false`. Por eso va en un `while`: cada vuelta es un trozo encontrado.
- `m.group()` devuelve el trozo que acaba de encontrar `find()`.
- `\d{2}` pide **dos** cifras: `5/02/2031` no encaja, porque el día tiene una sola. Y `/` no es un símbolo especial: encaja consigo mismo.

**Qué hay que hacer.**

Debajo de `package regex;`, añade los dos `import` y cambia el comentario de la clase:

```java

import java.util.regex.Matcher;
import java.util.regex.Pattern;

// regex: comprobar un formato con matches, cambiar trozos con replaceAll,
// buscar trozos con Pattern y Matcher, y validar líneas campo a campo
```

Al final del `main`, añade:

```java

        // Paso 4: buscar trozos con Pattern y Matcher
        String texto = "Tutoría el 15/01/2031, examen el 22/01/2031 y entrega el 5/02/2031.";
        Pattern fecha = Pattern.compile("\\d{2}/\\d{2}/\\d{4}");
        Matcher m = fecha.matcher(texto);
        int encontradas = 0;
        while (m.find()) {
            System.out.println("Fecha: " + m.group());
            encontradas++;
        }
        System.out.println("Fechas encontradas: " + encontradas);
        System.out.println("¿El texto entero es una fecha? " + texto.matches("\\d{2}/\\d{2}/\\d{4}"));
```

**Comprueba que…** debajo de lo del paso 3, sale:

```
Fecha: 15/01/2031
Fecha: 22/01/2031
Fechas encontradas: 2
¿El texto entero es una fecha? false
```

- `find()` encuentra las dos fechas con dos cifras en el día; la tercera, `5/02/2031`, no encaja con `\d{2}`.
- Con el mismo patrón, `matches` da `false`: la frase entera no es una fecha, aunque tenga fechas dentro. Es la diferencia entre **validar** (`matches`) y **buscar** (`find`).

---

## Paso 5 · Sacar las partes con grupos

**Qué se consigue.** De cada fecha encontrada, sacar por separado el día, el mes y el año, y escribirla en la forma `aaaa-mm-dd`.

**Lo que hay que saber.**

- Los paréntesis de un patrón forman un **grupo**: no cambian lo que encaja, pero guardan aparte esa parte del trozo encontrado ([apuntes de expresiones regulares, apartado 3](../apuntes-expresiones-regulares.md#3-buscar-dentro-de-un-texto-pattern-y-matcher)).
- Los grupos se numeran por su paréntesis de apertura, de izquierda a derecha, empezando por 1. En `(\d{2})/(\d{2})/(\d{4})`, el grupo 1 es el día, el 2 el mes y el 3 el año.
- Después de cada `find()`, `g.group(1)` devuelve lo que encajó con el grupo 1, y así con los demás. `g.group()`, sin número, sigue siendo el trozo entero, igual que `g.group(0)`.
- Los grupos son `String`: `g.group(3) + "-" + …` une textos.

**Qué hay que hacer.**

Al final del `main`, añade:

```java

        // Paso 5: sacar las partes con grupos
        Pattern partes = Pattern.compile("(\\d{2})/(\\d{2})/(\\d{4})");
        Matcher g = partes.matcher(texto);
        while (g.find()) {
            System.out.println("Día " + g.group(1) + ", mes " + g.group(2) + ", año " + g.group(3)
                    + " → " + g.group(3) + "-" + g.group(2) + "-" + g.group(1));
        }
```

**Comprueba que…** debajo de lo del paso 4, sale:

```
Día 15, mes 01, año 2031 → 2031-01-15
Día 22, mes 01, año 2031 → 2031-01-22
```

Encuentra las mismas dos fechas que el paso 4, porque los paréntesis no cambian lo que encaja: solo permiten coger cada parte.

---

## Paso 6 · Validar líneas campo a campo

**Qué se consigue.** Un taller de procesado de texto: con unas líneas `nombre;email;fecha;nota`, decir cuáles son válidas y, en las erróneas, qué campo falla; al final, cuántas hay de cada.

**Lo que hay que saber.**

- Cada línea se parte con `split(";")` en un array de campos, como las líneas de un CSV ([apuntes de la UD4, apartado 5](../apuntes.md#5-datos-en-formato-csv)). Si no salen 4 campos, la línea ya es errónea, y además no se puede mirar `campos[3]`: daría `ArrayIndexOutOfBoundsException`.
- Cada campo se comprueba con `matches` y su propio patrón. Así se sabe **qué** campo falla, cosa que no dice un `matches` de la línea entera:

| Campo | Patrón | Qué pide |
|---|---|---|
| nombre | `[A-Z][a-z]+( [A-Z][a-z]+)*` | Una palabra con mayúscula inicial y, con el grupo y el `*`, cero o más palabras como ella detrás, cada una con un espacio delante |
| email | `[a-z0-9._]+@[a-z]+\.[a-z]{2,}` | Letras, cifras, puntos o `_`; una `@`; el dominio; un punto, y 2 letras o más |
| fecha | `\d{2}/\d{2}/\d{4}` | La de los pasos 4 y 5 |
| nota | `10\|\d` | O `10`, o una sola cifra: de 0 a 10 |

- En el patrón, `.` es **cualquier carácter**; para pedir un punto de verdad se escribe `\.` (`"\\."` en Java). Dentro de corchetes, `[._]`, el punto ya es un punto ([apuntes de expresiones regulares, apartado 2](../apuntes-expresiones-regulares.md#2-la-sintaxis-básica)).
- `|` separa dos opciones: `10|\d` encaja con `10` o con una cifra. Con `matches`, una de las dos tiene que ser el campo entero: `11` no encaja con ninguna.
- `nombres` y `patrones` van emparejados por sus posiciones, como `campos`: el campo `i` se comprueba con `patrones[i]`, y si falla se apunta `nombres[i]`.
- `camposErroneos` no escribe nada: devuelve los campos que fallan, separados por comas, o `""` si no falla ninguno, y el `main` decide qué escribir. La coma solo se pone si ya había algún campo apuntado.
- Los patrones no admiten tildes: `[a-z]` no incluye la `á`. Por eso los nombres de prueba no llevan.

**Qué hay que hacer.**

Al final del `main`, añade:

```java

        // Paso 6: validar líneas campo a campo
        String[] lineas = {
            "Ana Souto;ana.souto@correo.es;15/01/2031;8",
            "Brais;brais@correo;22/01/2031;7",
            "carla;carla@correo.es;3/02/2031;10",
            "Iria Rey Castro;iria_rey@correo.gal;10/02/2031;10",
            "Daniel Pazos;daniel@correo.es;05/02/2031;11",
            "Elena;elena@correo.es;05/02/2031"
        };
        int validas = 0;
        int erroneas = 0;
        for (String linea : lineas) {
            String errores = camposErroneos(linea);
            if (errores.equals("")) {
                System.out.println(linea + " → válida");
                validas++;
            } else {
                System.out.println(linea + " → falla: " + errores);
                erroneas++;
            }
        }
        System.out.println("Válidas: " + validas + ", erróneas: " + erroneas);
```

Debajo del `main`, fuera de él y dentro de la clase, añade el método:

```java

    // Comprueba cada campo de una línea «nombre;email;fecha;nota» con su expresión regular.
    // Devuelve los campos que fallan, separados por comas, o "" si la línea es válida.
    static String camposErroneos(String linea) {
        String[] campos = linea.split(";");
        if (campos.length != 4) {
            return "tiene " + campos.length + " campos, no 4";
        }
        String[] nombres = {"nombre", "email", "fecha", "nota"};
        String[] patrones = {
            "[A-Z][a-z]+( [A-Z][a-z]+)*",       // una o más palabras con mayúscula inicial
            "[a-z0-9._]+@[a-z]+\\.[a-z]{2,}",   // usuario@dominio.es
            "\\d{2}/\\d{2}/\\d{4}",             // dd/mm/aaaa
            "10|\\d"                            // de 0 a 10
        };
        String errores = "";
        for (int i = 0; i < campos.length; i++) {
            if (!campos[i].matches(patrones[i])) {
                if (!errores.equals("")) {
                    errores += ", ";
                }
                errores += nombres[i];
            }
        }
        return errores;
    }
```

**Comprueba que…** debajo de lo del paso 5, sale:

```
Ana Souto;ana.souto@correo.es;15/01/2031;8 → válida
Brais;brais@correo;22/01/2031;7 → falla: email
carla;carla@correo.es;3/02/2031;10 → falla: nombre, fecha
Iria Rey Castro;iria_rey@correo.gal;10/02/2031;10 → válida
Daniel Pazos;daniel@correo.es;05/02/2031;11 → falla: nota
Elena;elena@correo.es;05/02/2031 → falla: tiene 3 campos, no 4
Válidas: 2, erróneas: 4
```

| Línea | Por qué |
|---|---|
| Brais | `brais@correo` no tiene punto después del dominio |
| carla | Dos fallos: el nombre empieza en minúscula y el día de la fecha tiene una sola cifra |
| Iria Rey Castro | Tres palabras: el grupo `( [A-Z][a-z]+)` se repite dos veces |
| Daniel Pazos | `11` no es ni `10` ni una sola cifra |
| Elena | Le falta la nota: `split` da 3 campos y no se comprueba ninguno |

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `error: illegal escape character` | En el patrón de Java, la barra va doble: `"\\d"`, no `"\d"` (paso 1) |
| `Error: Could not find or load main class regex.Principal` | La línea `package` y la carpeta no coinciden, o se ha ejecutado desde otra carpeta: desde `regex/`, `java -cp bin regex.Principal` (paso 1) |
| `matches` da `false` con un texto que parece correcto | `matches` comprueba el texto **entero**: un espacio o un carácter de más hacen que no encaje. Se limpia antes con `replaceAll` (paso 3) |
| Quedan espacios en medio del texto | Se ha usado `trim()`, que solo quita los de los extremos: `replaceAll("\\s+", "")` (paso 2) |
| El texto no cambia después de `replaceAll` | Los `String` no cambian: se guarda lo que devuelve, `String limpio = e.replaceAll(…)` (paso 3) |
| `cannot find symbol` con `Pattern` o `Matcher` | Faltan `import java.util.regex.Matcher;` e `import java.util.regex.Pattern;` debajo de `package regex;` (paso 4) |
| `IllegalStateException: No match found` | Se ha llamado a `group()` sin un `find()` que haya devuelto `true`: `group()` va dentro del `while (m.find())` (paso 4) |
| `IndexOutOfBoundsException: No group 4` | El patrón no tiene tantos paréntesis: con tres grupos, los números van del 1 al 3 (paso 5) |
| La línea de Brais sale como válida, aunque `brais@correo` no tiene punto | El punto del dominio va como `\\.`: sin la barra, `.` encaja con cualquier carácter (paso 6) |
| `ArrayIndexOutOfBoundsException` en `camposErroneos` | Se mira un campo antes de comprobar que hay 4: el `if (campos.length != 4)` va antes del bucle (paso 6) |
| Las tildes salen mal en la terminal de Windows («c�digo») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin regex.Principal`; en la terminal de Ubuntu salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| `regex` compila y dice qué textos son códigos postales y DNI (paso 1) |  |
| `replaceAll` quita todos los espacios, deja uno entre palabras y tapa las cifras (paso 2) |  |
| Un código postal escrito con espacios se acepta después de limpiarlo, y uno con una letra, no (paso 3) |  |
| `find()` encuentra las dos fechas de la frase, y `matches` dice que la frase entera no es una fecha (paso 4) |  |
| Con los grupos sale el día, el mes y el año de cada fecha, y la fecha en la forma `aaaa-mm-dd` (paso 5) |  |
| Cada línea sale como válida o con los campos que fallan, y al final `Válidas: 2, erróneas: 4` (paso 6) |  |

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

- **Los símbolos de las expresiones regulares:** los [apuntes, apartado 2](../apuntes-expresiones-regulares.md#2-la-sintaxis-básica), y la tabla del principio de [Pattern](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/regex/Pattern.html), en la documentación oficial de Java 21 (en inglés).
- **Probar un patrón** antes de ponerlo en el programa: [RegexPlanet](https://www.regexplanet.com/advanced/java/index.html).
