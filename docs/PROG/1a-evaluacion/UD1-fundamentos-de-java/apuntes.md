# PROG · UD1 · Fundamentos de Java

Lo básico que hay que saber de la UD1. Cada apartado tiene la idea clave, lo que tienes que saber y, cuando hay conceptos que se confunden, una tabla para compararlos. Los ejemplos son del programa guiado [Paquetes, carpetas y compilación](actividades/A11-paquetes-y-compilacion.md). Las preguntas para comprobar que lo entiendes están en el [cuestionario C1](C1.md).

---

## 1. Cómo se organiza un programa en Java

**En una frase:** un programa Java está hecho de clases, organizadas en paquetes; empieza a ejecutarse por el método `main`.

**Lo que tienes que saber**

- Todo el código va dentro de una **clase**. El archivo se llama como la clase pública: `Principal` va en `Principal.java`.
- El programa empieza en **`public static void main(String[] args)`**.
- Un **paquete** agrupa clases relacionadas y es también una carpeta: `package dam;` va en `src/dam/`.
- `package dam;` es la **primera instrucción** del archivo, antes de cualquier `import`. Desde ese momento, el **nombre completo** de la clase lleva el paquete delante: `dam.Principal`.
- **`public`** permite usar un método o una clase desde cualquier otra clase, también de otros paquetes. Sin `public`, solo se puede usar desde las clases de su mismo paquete.
- Un **método estático** (`static`) se llama sin crear objetos: `Auxiliar.print("Hola")`, o solo `print("Hola")` con `import static dam.Auxiliar.*;`.
- **`import static paquete.Clase.*;`** importa los miembros estáticos de esa clase (no la clase): `.*` quiere decir todos. Un `import` siempre necesita la forma `paquete.Clase`, así que no se puede importar desde una clase que no está en ningún paquete.
- El tipo que va delante del nombre del método es lo que **devuelve**: `public static int getInt()` devuelve un `int`; `void` (como en `main`) significa que no devuelve nada.
- Los **comentarios** explican el código: `//` (una línea) y `/* … */` (varias). Los tres tipos, en [Comentarios](#comentarios).

### Comentarios

**En una frase:** los comentarios explican el código y el compilador los ignora; hay tres tipos.

**Lo que tienes que saber**

- **`//`**: comentario de **una línea**, desde `//` hasta el final de la línea.
- **`/* … */`**: comentario de **varias líneas**.
- **`/** … */`**: comentario **Javadoc**. Va justo antes de una clase o un método y sirve para generar su documentación con la herramienta `javadoc`.

**Compara**

| | `//` | `/* … */` | `/** … */` |
|---|---|---|---|
| Ocupa | Una línea | Las que haga falta | Las que haga falta |
| Para qué | Aclarar una línea | Explicar un bloque o desactivarlo | Documentar una clase o un método |
| Genera documentación | No | No | Sí |

Más en Paraninfo, *Programación*, cap. 1, apartado 1.11 «Comentarios» (p. 16).

---

## 2. Compilar y ejecutar

**En una frase:** `javac` traduce el código fuente a bytecode, y `java` lo ejecuta en la máquina virtual de Java.

**Lo que tienes que saber**

- El código fuente (`.java`) se compila con **`javac`** y da **bytecode** (`.class`), que no depende del sistema operativo.
- El bytecode lo ejecuta la **JVM** (máquina virtual de Java) con **`java`**. Por eso un programa Java funciona igual en Windows, Linux y macOS.
- El **JDK** (*Java Development Kit*, el kit de desarrollo de Java) trae el compilador y la JVM; el **JRE** (*Java Runtime Environment*, el entorno de ejecución de Java), solo la JVM.
- Con paquetes se compila con `javac -d bin src/dam/*.java`. **`-d bin`** es la carpeta de destino de los `.class`: si no existe, la crea, y dentro crea una carpeta por paquete (`bin/dam/`), con la misma estructura que el código. Sin `-d`, los `.class` quedan mezclados con los `.java`.
- Se ejecuta con `java -cp bin dam.Principal`. **`-cp bin`** (el *classpath*) dice dónde buscar las clases, y la clase se escribe con su nombre completo, con punto, sin `.class` ni ruta: Java busca `dam.Principal` en `bin/dam/Principal.class`.
- `java` ejecuta los `.class`, no el código fuente: después de cambiar un `.java`, hay que volver a compilar.
- Un **IDE** (*Integrated Development Environment*, entorno de desarrollo integrado: VS Code, IntelliJ, Eclipse, NetBeans) hace lo mismo con un botón.

**Compara**

| | Error de compilación | Error de ejecución |
|---|---|---|
| Cuándo sale | Al compilar, con `javac` | Al ejecutar, con `java` |
| Ejemplo | Falta un `;`, un nombre mal escrito (`cannot find symbol`) | Dividir entre 0, salir de un array (`ArrayIndexOutOfBoundsException`) |

---

### Paquetes, carpetas y compilación

**En una frase:** el paquete dice en qué carpeta tiene que estar cada `.class`; seguir el mismo árbol con los `.java` es lo que permite a `javac` encontrar solo las clases que necesita.

**Lo que tienes que saber**

- **La clase pública se llama como su archivo.** `public class Principal` va en `Principal.java`, con las mismas mayúsculas. Si no coinciden, `javac` da error.
- **Los `.class` tienen que estar en el árbol del paquete. Esto es obligatorio.** La clase `dam.Principal` se busca en `bin/dam/Principal.class`; si no está ahí, `java` no la encuentra. `javac -d bin` ya los coloca así.
- **Los `.java` en el mismo árbol (`src/dam/Principal.java`) es una convención**, no una obligación: `javac` compila los archivos que se le pasan estén donde estén. Tampoco `src` ni `bin` son nombres obligatorios.
- **La convención sirve para algo.** Cuando `javac` compila una clase que usa otra que no se le ha pasado, convierte su nombre en una ruta (`dam.Auxiliar` → `dam/Auxiliar.java`) y la busca a partir de la raíz de las fuentes. Si los archivos siguen el árbol, la encuentra y la compila también; si no, da `cannot find symbol`.
- La raíz de las fuentes es la carpeta actual o la que se indica con **`-sourcepath`**.
- **`javac` recibe rutas de archivo; `java` recibe nombres de clase.** Los archivos que se le pasan a `javac` se escriben como cualquier ruta, a partir de la carpeta actual (`src/dam/Principal.java`): `-sourcepath` no las cambia, solo dice dónde buscar las clases que **no** se le han pasado. A `java` se le da el nombre de la clase con puntos (`dam.Principal`), y `-cp` dice dónde buscarla.

**Compara**: tres formas de compilar el mismo proyecto (`Principal` usa `Auxiliar`, las dos en el paquete `dam`):

| Desde | Orden | Qué hace |
|---|---|---|
| La carpeta del proyecto | `javac -d bin src/dam/*.java` | Se le pasan todos los archivos |
| La carpeta del proyecto | `javac -d bin -sourcepath src src/dam/Principal.java` | Se le pasa solo `Principal`; busca `Auxiliar` en `src/dam/` |
| `src` | `javac -d ../bin dam/Principal.java` | La carpeta actual ya es la raíz de las fuentes |

Las tres dejan los mismos `.class` en `bin/dam/`. En cambio, desde la carpeta del proyecto fallan estas dos:

| Orden | Error | Por qué |
|---|---|---|
| `javac -d bin src/dam/Principal.java` | `cannot find symbol` (`Auxiliar`) | Sin `-sourcepath`, busca `Auxiliar` en `./dam/`, que no existe |
| `javac -d bin -sourcepath src dam/Principal.java` | `file not found: dam/Principal.java` | La ruta del archivo se toma desde la carpeta actual, no desde `src` |

Más casos, con dos paquetes (`a` y `a.b`) y también para `java`: [ejemplos de paquetes y compilación](apuntes-paquetes-y-compilacion.md).

### Comprimir un proyecto: `zip` y `unzip`

Un proyecto se entrega o se guarda en un solo archivo, un zip. Se trabaja desde la carpeta del proyecto:

| Orden | Qué hace |
|---|---|
| `zip -r $USER-hola-java.zip src/ bin/` | Crea el zip con las carpetas `src` y `bin`. `-r` incluye las subcarpetas y todo lo que tienen dentro. `$USER` es el nombre de usuario de Linux: el zip lleva ese nombre delante (`ana-hola-java.zip`) |
| `unzip -l $USER-hola-java.zip` | Lista lo que hay en el zip sin extraer nada |
| `unzip $USER-hola-java.zip -d prueba` | Extrae el zip en la carpeta `prueba` (si no existe, la crea) |

- Se compila antes de comprimir, para que el zip lleve los `.class` actualizados.
- Si el zip ya existe, `zip` lo actualiza en lugar de crearlo de cero, y lo que se haya borrado del proyecto sigue dentro. Para empezar limpio, se borra antes con `rm`.

## 3. Tipos, variables y constantes

**En una frase:** cada dato tiene un tipo, que dice qué valores admite y qué se puede hacer con él.

**Lo que tienes que saber**

- **Tipos primitivos:** enteros (`byte`, `short`, `int`, `long`), decimales (`float`, `double`), `char` (un carácter, entre comillas simples: `'A'`; por dentro es un número, su código: por eso `'A' + 'B'` da un número, `131`) y `boolean` (`true` o `false`).
- **`String`** es un texto, entre comillas dobles (`"Ana"`). No es primitivo: es una clase.
- Una **variable** se declara con su tipo y su nombre: `int edad = 20;`. Solo existe dentro del bloque `{ }` donde se declara (su **ámbito**).
- Una **constante** no cambia: `final int MAXIMO = 100;` (por convenio, en mayúsculas).
- Un **literal** es un valor escrito tal cual en el código: `20`, `7.5`, `'A'`, `"Hola"`, `true`.

### Identificadores

**En una frase:** un identificador es el nombre que se da a una variable, una constante, un método o una clase, y tiene reglas fijas.

**Lo que tienes que saber**

- Puede tener **letras, dígitos, `_` y `$`**, pero **no puede empezar por un dígito**.
- **No puede tener espacios ni guiones** (`-` es el operador resta).
- **No puede ser una palabra reservada** de Java: `int`, `class`, `if`, `for`, `public`…
- Distingue **mayúsculas y minúsculas**: `edad` y `Edad` son dos identificadores distintos.
- Por convención: variables y métodos en **camelCase** (`notaMedia`, `calcularMedia`); clases empezando por mayúscula (`GestorNotas`); constantes en mayúsculas con `_` (`NOTA_MAXIMA`).

**Compara**

| Identificador | ¿Válido? | Por qué |
|---|---|---|
| `notaFinal` | Sí | Letras, en camelCase |
| `nota_final` | Sí | `_` está permitido |
| `nota2` | Sí | El dígito no va al principio |
| `2nota` | No | Empieza por un dígito |
| `nota-final` | No | `-` no está permitido |
| `class` | No | Es una palabra reservada |

Más en Paraninfo, *Programación*, cap. 1, apartados 1.6 «Palabras reservadas» (p. 10) y 1.7.1 «Identificadores» (p. 11).

---

## 4. Operadores y expresiones

**En una frase:** los operadores combinan valores para calcular, comparar y decidir.

**Lo que tienes que saber**

- **Aritméticos:** `+ - * /` y `%`, el **módulo**: el resto de dividir el primero entre el segundo (`7 % 3` da `1`). Entre enteros, `/` es división entera: `7 / 2` da `3`, y `7 % 2` da `1`. Si uno de los dos es decimal, la división es decimal: `7 / 2.0` da `3.5`.
- **Relacionales:** `== != < > <= >=`; dan `true` o `false`.
- **Lógicos:** `&&` (y), `||` (o) y `!` (no).
- **Asignación:** `=`. **`++`** y **`--`** suman o restan 1: `sesiones++` es lo mismo que `sesiones = sesiones + 1`. Los operadores **opera y asigna** (`+=`, `-=`, `*=`, `/=`, `%=`) operan con la propia variable y le guardan el resultado: `total += 50` es lo mismo que `total = total + 50`.
- En una línea sola, `a++` y `++a` hacen lo mismo. Dentro de otra expresión, no: `b = a++` copia primero `a` en `b` y después incrementa `a`; `c = ++a` incrementa primero y copia después.
- `+` con un `String` **une textos**: `"Tienes " + 20 + " años"`. Se calcula de izquierda a derecha: en cuanto hay un `String`, lo que viene después se une como texto (`"Tienes " + 20 + 1` da `"Tienes 201"`, y `20 + 1 + " años"` da `"21 años"`).
- Los textos se comparan con **`equals`**, no con `==`.

**Compara**

| | `/` | `%` |
|---|---|---|
| Qué da, entre enteros | El cociente, sin decimales | El resto (el módulo) |
| Ejemplo: 215 minutos | `215 / 60` → `3` (horas) | `215 % 60` → `35` (minutos que sobran) |

Más en Paraninfo, *Programación*, cap. 1, apartados 1.13.2 «Operadores aritméticos» (p. 25: `%`, `++`, `--`, prefijo y posfijo) y 1.13.5 «Operadores opera y asigna» (p. 32: `+=` y los demás).

### Precedencia de los operadores

**En una frase:** cuando una expresión tiene varios operadores, se calculan en un orden fijo; los paréntesis lo cambian.

**Lo que tienes que saber**

- Orden, de **primero a último**:
  1. paréntesis `( )`;
  2. `!`, `++`, `--` y el signo `-`;
  3. `*`, `/`, `%`;
  4. `+`, `-`;
  5. comparaciones `<`, `>`, `<=`, `>=`;
  6. `==`, `!=`;
  7. `&&`;
  8. `||`;
  9. asignaciones `=`, `+=`, `-=`, `*=`, `/=`, `%=` (las **últimas**).
- Por eso **`x *= 2 + 3`** es `x = x * (2 + 3)`: primero la suma, después la asignación compuesta.
- `&&` y `||` **no evalúan la segunda parte** si con la primera ya se sabe el resultado: en `a != 0 && b / a > 1`, si `a` es `0` no se divide.

**Compara**

| Expresión (con `int x = 4;`) | Se calcula como | Resultado |
|---|---|---|
| `x + 2 * 3` | `x + (2 * 3)` | `10` |
| `(x + 2) * 3` | `(x + 2) * 3` | `18` |
| `x *= 2 + 3` | `x = x * (2 + 3)` | `x` vale `20` |
| `x % 3 == 1` | `(x % 3) == 1` | `true` |
| `x > 5 \|\| x % 2 == 0` | `(x > 5) \|\| ((x % 2) == 0)` | `true` |

Más en Paraninfo, *Programación*, cap. 1, apartado 1.13.7 «Precedencia» (p. 34).

---

## 5. Conversiones de tipo

**En una frase:** Java convierte solo cuando no se pierde nada; si se puede perder algo, hay que pedirlo con un *casting*.

**Lo que tienes que saber**

- **Implícita:** de un tipo pequeño a uno mayor, sin perder nada: un `int` en un `double`.
- **Explícita (*casting*):** se pide con el tipo entre paréntesis y puede perder información: `(int) 7.9` da `7`.
- Para obtener decimales de una división de enteros, se convierte antes uno de ellos: `(double) suma / 3`.
- De texto a número: `Integer.parseInt("42")` y `Double.parseDouble("7.5")`. Si el texto no es un número, lanzan una excepción (UD2).

**Compara**

| | Implícita | Explícita (*casting*) |
|---|---|---|
| Quién la hace | Java, sola | El programador, con `(tipo)` |
| ¿Se puede perder información? | No | Sí |
| Ejemplo | `double d = 5;` | `int n = (int) 7.9;` |

---

## 6. Entrada y salida por consola

**En una frase:** se escribe en la consola con `System.out` y se lee del teclado con `Scanner`.

**Lo que tienes que saber**

- `System.out.println(…)` escribe y salta de línea; `System.out.print(…)` no salta.
- **`printf`** o **`String.format`** dan formato: `%d` entero, `%.2f` decimal con dos cifras, `%s` texto, `%n` salto de línea.
- **`Scanner`** lee del teclado: `teclado.nextLine()` lee una línea de texto.
- En el primer programa guiado, esto va en métodos auxiliares (`print`, `getInt`), y el `main` los usa; después, el `main` usa directamente `System.out` y un `Scanner teclado`.

### Leer números con `Scanner`

**En una frase:** `Scanner` lee del teclado lo que se escribe hasta pulsar Intro; según el método, lo devuelve como texto o ya convertido en número.

**Lo que tienes que saber**

- Se crea una vez, al principio: `Scanner teclado = new Scanner(System.in);`, con `import java.util.Scanner;` encima de la clase. `System.in` es el **flujo estándar de entrada**, que por defecto es el teclado. El mismo `Scanner` sirve para leer tantas veces como haga falta.
- Al llegar a una lectura, el programa se **detiene** y espera; cuando se pulsa Intro, `Scanner` interpreta lo tecleado y lo devuelve, y se guarda en una variable.
- `Scanner` divide lo tecleado en ***tokens***: trozos separados por espacios (también por tabuladores e Intro).
- **`teclado.nextLine()`** devuelve la línea entera como `String`, con sus espacios: `Brais Souto`. **`teclado.next()`**, en cambio, devuelve solo el siguiente *token*, hasta el primer espacio, tabulador o Intro: `Brais`.
- **`teclado.nextInt()`** lee el siguiente *token* como número entero y lo devuelve como `int`. Si lo escrito no es un entero (`ochenta`, `50.5`), lanza `InputMismatchException` y el programa se para.
- **`teclado.nextDouble()`** lee un decimal (`double`). Con el sistema en español espera la **coma** (`7,5`); para escribirlo con punto (`7.5`), se añade `teclado.useLocale(Locale.US);` justo después de crear el `Scanner`, con `import java.util.Locale;`.
- Otra forma: leer la línea y convertirla con `Integer.parseInt(teclado.nextLine())` o `Double.parseDouble(teclado.nextLine())` ([apartado 5](#5-conversiones-de-tipo)). `Double.parseDouble` solo admite el punto: `7.5`, no `7,5`.
- Antes de leer, se escribe la pregunta con `System.out.print`, sin salto de línea: así lo que se teclea queda a su derecha (`Nombre: Ana`).

**Compara**

| | `nextLine()` | `next()` | `nextInt()` / `nextDouble()` |
|---|---|---|---|
| Qué lee | Hasta Intro | Hasta un espacio, tabulador o Intro | Un número |
| Qué devuelve | `String` | `String` | `int` / `double` |

Más en Paraninfo, *Programación*, cap. 1, apartado 1.12.3 «Entrada de datos» (pp. 21–23); `InputMismatchException`, en el cap. 10, Actividad resuelta 10.1 (p. 311). También en Síntesis, *Programación*, cap. 5, apartado 5.2.2 «Entrada y salida por consola» (p. 102: `System.in`, `Scanner`, *tokens*, `nextLine`, `next` y `nextInt`).

### Salida con formato: anchos y alineación

**En una frase:** `printf` escribe un texto con **especificadores de formato** (huecos que empiezan por `%`), y cambia cada uno por un dato, en orden; `String.format` hace lo mismo, pero devuelve el texto en lugar de escribirlo.

**Lo que tienes que saber**

- `System.out.printf("Nota de %s: %.2f%n", nombre, nota);` cambia `%s` por `nombre` y `%.2f` por `nota`. Cada especificador necesita un dato del tipo que pide: `%d` con un `double` da `IllegalFormatConversionException`, y si falta un dato, `MissingFormatArgumentException`. Los datos que sobran se ignoran.
- Un especificador tiene estas partes, en este orden: `%`, los ***flags*** (opcionales), el **ancho** (opcional), la **precisión** (opcional, con un punto delante) y la letra de **conversión**, que dice cómo se escribe el dato. En `%-8.2f`: `-` es el *flag*, `8` el ancho, `.2` la precisión y `f` la conversión.
- `printf` no salta de línea solo: el salto se pone con **`%n`**.
- Un número entre el `%` y la letra es el **ancho**: el mínimo de caracteres que ocupa. Si el dato es más corto, se rellena con espacios; por defecto, queda **pegado a la derecha**, y con el *flag* `-` delante, **pegado a la izquierda**.
- Si todas las filas usan los mismos anchos, las columnas quedan **alineadas**, como en una tabla.
- La **precisión** es el número de decimales: `%.2f` **redondea** a dos decimales al escribir, pero no cambia la variable.
- El separador decimal de `%f` depende del idioma del sistema: `7.50` en inglés y `7,50` en español. `println` escribe siempre el punto.
- **`String.format(…)`** recibe lo mismo que `printf` y devuelve un `String`: sirve para guardar el texto en una variable, unirlo con otros o medirlo con `length()`.

| Especificador | Qué escribe | Ejemplo | Resultado |
|---|---|---|---|
| `%d` | Un entero (`byte`, `short`, `int` o `long`) | `printf("%d", 7)` | `7` |
| `%f` y `%.2f` | Un decimal (`float` o `double`); `.2`, con dos decimales | `printf("%.2f", 7.616)` | `7.62` |
| `%s` | Un texto | `printf("%s", "Ana")` | `Ana` |
| `%n` | Un salto de línea | | |
| `%%` | El signo `%` | `printf("%d %%", 70)` | `70 %` |
| `%8d` | Un entero en 8 caracteres, a la derecha | `printf("[%8d]", 7)` | `[       7]` |
| `%-12s` | Un texto en 12 caracteres, a la izquierda | `printf("[%-12s]", "Examen 1")` | `[Examen 1    ]` |
| `%8.2f` | Un decimal con dos cifras, en 8 caracteres | `printf("[%8.2f]", 7.5)` | `[    7.50]` |

`print`, `println`, la unión con `+` y el salto `\n` están en Paraninfo, *Programación*, cap. 1, apartado 1.12.2 «Salida por consola» (pp. 19–21); `printf` y `String.format` no aparecen en ese apartado. `printf` está en Síntesis, *Programación*, cap. 5: la sintaxis y los datos que sobran, en el apartado 5.2.2 «Entrada y salida por consola» (p. 101), y los especificadores (*flags*, ancho, precisión, `%d`, `%f`, `%s`, `%n` y `%%`), en el 5.2.3 «Formateo de visualización de salida con printf» (pp. 104–106). `String.format` no aparece en ninguno de los dos.

---

## 7. Métodos que ya vienen hechos: `Math` y `String`

**En una frase:** Java trae clases con métodos listos para usar; `Math` hace cálculos y cada `String` sabe hacer cosas con su texto.

**Lo que tienes que saber**

- Los de **`Math`** son estáticos: se llaman con el nombre de la clase delante, `Math.sqrt(9)`.
- Los de **`String`** se llaman sobre el texto, con un punto: `nombre.length()`.
- Las **posiciones** de un texto empiezan en **0**: en `"Hola"`, la `H` está en la posición 0 y la `a`, en la 3.
- `print` recibe un texto: para escribir un número solo, se une a un texto vacío, `print("" + 5)`.

| Método | Qué hace | Ejemplo |
|---|---|---|
| `Math.sqrt(x)` | Raíz cuadrada. Devuelve un `double` | `Math.sqrt(9)` → `3.0` |
| `Math.pow(a, b)` | `a` elevado a `b`. Devuelve un `double` | `Math.pow(3, 2)` → `9.0` |
| `Math.max(a, b)` | El mayor de los dos (`Math.min`, el menor) | `Math.max(3, 8)` → `8` |
| `Math.round(x)` | Redondea al entero más cercano. Para dejar dos decimales: `Math.round(x * 100) / 100.0` | `Math.round(2.6)` → `3` |
| `Math.PI` | El número π (una constante, sin paréntesis) | `3.141592653589793` |
| `texto.length()` | Cuántos caracteres tiene | `"Hola".length()` → `4` |
| `texto.toUpperCase()` | El texto en mayúsculas (`toLowerCase`, en minúsculas) | `"Hola".toUpperCase()` → `"HOLA"` |
| `texto.charAt(n)` | El carácter de la posición `n`, como `char` | `"Hola".charAt(1)` → `'o'` |
| `texto.indexOf(t)` | La posición donde empieza `t`, o `-1` si no está | `"Hola".indexOf("la")` → `2` |
| `texto.substring(n)` | El trozo desde la posición `n` hasta el final | `"Hola".substring(2)` → `"la"` |

Los demás métodos están en la documentación oficial de Java 21, en inglés: [`Math`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Math.html) y [`String`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/String.html).
