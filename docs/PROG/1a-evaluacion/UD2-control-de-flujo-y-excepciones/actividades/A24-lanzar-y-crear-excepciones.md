# PROG · A24 · Lanzar y crear excepciones; aserciones

**Para descargar:** el [proyecto terminado](A24-lanzar-y-crear-excepciones.zip), con la carpeta `calificacion` tal como queda al final del paso 5, con el error corregido, para compararlo con el propio al final. No trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En esta guía se desarrolla **`calificacion`**, un programa en Java que pide una nota entera de 0 a 10 y escribe su calificación: `Insuficiente`, `Suficiente`, `Bien`, `Notable` o `Sobresaliente`. Si la nota no es un número entero, o no está entre 0 y 10, lo dice con un aviso que explica qué ha fallado.

El objetivo no es solo que el programa funcione, sino aprender a **lanzar** una excepción con **`throw`**, a **crear** una excepción propia, a recoger cada error con **su `catch`** y a comprobar con **`assert`** lo que el programa da por supuesto mientras se desarrolla. Todo el código va en el `main`, salvo la excepción propia, que va en su archivo.

Se compila y se ejecuta en la terminal de **Ubuntu**, y el código se escribe en **VS Code**, como en la UD1.

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué hace el programa y qué hay que hacer con cada error.
- **Parte 2. Implementación paso a paso:** se crea el proyecto, se lanza y se recoge cada error y se añade una aserción. Después de cada paso se compila, se ejecuta y se comprueba la salida.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Qué hacer con cada error](#2-qué-hacer-con-cada-error)
  - [3. Cómo se organiza el código](#3-cómo-se-organiza-el-código)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 1 · Crear el proyecto y ver qué falla](#paso-1--crear-el-proyecto-y-ver-qué-falla)
  - [Paso 2 · Crear una excepción propia y lanzarla con `throw`](#paso-2--crear-una-excepción-propia-y-lanzarla-con-throw)
  - [Paso 3 · Varios `catch`: cada error con su aviso](#paso-3--varios-catch-cada-error-con-su-aviso)
  - [Paso 4 · Una aserción: lo que el programa da por supuesto](#paso-4--una-aserción-lo-que-el-programa-da-por-supuesto)
  - [Paso 5 · La aserción detecta un error](#paso-5--la-aserción-detecta-un-error)
- [Si algo falla](#si-algo-falla)
- [Hazlo tú](#hazlo-tú)
- [Más práctica](#más-práctica)
- [Para ampliar](#para-ampliar)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

El programa pide una nota entera, de 0 a 10, y escribe su calificación:

| Nota | Calificación |
|---|---|
| De 0 a 4 | `Insuficiente` |
| 5 | `Suficiente` |
| 6 | `Bien` |
| 7 u 8 | `Notable` |
| 9 o 10 | `Sobresaliente` |

```
Nota (0-10): 7
Notable
```

En esta guía, lo que escribe la persona va detrás de los dos puntos (`:`) de la pregunta, y después se pulsa **Intro**. Lo demás lo escribe el programa.

## 2. Qué hacer con cada error

| Lo que se escribe | Qué pasa sin protegerse | Qué debe hacer el programa |
|---|---|---|
| `15` o `-3` | Se acepta: `15` sale `Sobresaliente`, y `-3`, `Insuficiente` | Lanzar una excepción propia, `NotaNoValidaException`, y avisar de que tiene que estar entre 0 y 10 |
| `siete`, `7.5` o nada (solo **Intro**) | `Integer.parseInt` lanza `NumberFormatException` y el programa termina | Recogerla con otro `catch` y avisar de que no es un número entero |

El programa lee una sola nota: después del aviso, termina. Lo que se escribe se comprueba **siempre**, con `if` y `throw`. La aserción del paso 4 es otra cosa: comprueba el propio código mientras se desarrolla.

## 3. Cómo se organiza el código

Dos clases en el paquete `excepciones`, cada una en su archivo: `Calificacion`, con todo el código en el `main`, y `NotaNoValidaException`, la excepción propia:

```
calificacion/
└── src/
    └── excepciones/
        ├── Calificacion.java            el main: lee la nota y escribe la calificación
        └── NotaNoValidaException.java   la excepción propia: una nota fuera de 0-10
```

En el `main`, la lectura, el `throw` y la calificación van dentro de un `try`, con un `catch` para cada tipo de excepción.

---

# Parte 2 · Implementación

## Paso 1 · Crear el proyecto y ver qué falla

**Qué se consigue.** El proyecto `calificacion`, con un programa que escribe la calificación de una nota, todavía sin ninguna protección.

**Lo que hay que saber.**

- La cadena de `if-else if` se ejecuta en orden, y solo el bloque de la **primera** condición que se cumple ([Condiciones compuestas](../apuntes.md#condiciones-compuestas)): si se llega a `nota <= 8`, la nota ya es mayor que 6.
- El programa no comprueba que la nota esté entre 0 y 10: un `15` cae en el último `else`, y un `-3`, en el primer `if`.
- Con un texto que no es un número entero, `Integer.parseInt` lanza `NumberFormatException` y, como nadie la recoge, el programa termina ([apartado 4](../apuntes.md#4-excepciones-try-catch)). La línea `at` que interesa es la del archivo propio: `Calificacion.java:13`, la del `parseInt`.

**Qué hay que hacer.**

En la terminal de Ubuntu, crea las carpetas y abre el proyecto en VS Code:

```bash
mkdir -p ~/dam/prog/calificacion/src/excepciones
cd ~/dam/prog/calificacion
code .
```

Crea `src/excepciones/Calificacion.java`:

```java
package excepciones;

import java.util.Scanner;

// Convierte una nota de 0 a 10 en su calificación
public class Calificacion {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // Una nota entera y su calificación
        System.out.print("Nota (0-10): ");
        int nota = Integer.parseInt(teclado.nextLine());
        if (nota < 5) {
            System.out.println("Insuficiente");
        } else if (nota == 5) {
            System.out.println("Suficiente");
        } else if (nota == 6) {
            System.out.println("Bien");
        } else if (nota <= 8) {
            System.out.println("Notable");
        } else {
            System.out.println("Sobresaliente");
        }
    }
}
```

Desde la carpeta `calificacion/`, el proyecto se compila y se ejecuta siempre con:

```bash
javac -d bin src/excepciones/*.java
java -cp bin excepciones.Calificacion
```

`src/excepciones/*.java` compila todos los archivos `.java` de la carpeta: en el paso 2 habrá dos.

**Comprueba que…** con `7`, sale:

```
Nota (0-10): 7
Notable
```

Ejecuta otra vez con `15`, y después con `-3`. Las dos se aceptan, y la calificación no tiene sentido:

```
Nota (0-10): 15
Sobresaliente
```

```
Nota (0-10): -3
Insuficiente
```

Y con `siete`, el programa termina con este mensaje (las líneas de `java.base` pueden cambiar según la versión de Java):

```
Nota (0-10): siete
Exception in thread "main" java.lang.NumberFormatException: For input string: "siete"
	at java.base/java.lang.NumberFormatException.forInputString(NumberFormatException.java:67)
	at java.base/java.lang.Integer.parseInt(Integer.java:565)
	at java.base/java.lang.Integer.parseInt(Integer.java:662)
	at excepciones.Calificacion.main(Calificacion.java:13)
```

---

## Paso 2 · Crear una excepción propia y lanzarla con `throw`

**Qué se consigue.** Una nota fuera de 0-10 lanza una excepción propia, `NotaNoValidaException`, que se recoge con `catch` y avisa con su mensaje.

**Lo que hay que saber.**

- **`throw new NotaNoValidaException("…");`** crea la excepción con su mensaje y la **lanza**, como Java lanza `NumberFormatException` ([apartado 6](../apuntes.md#6-lanzar-y-crear-excepciones-aserciones)). Al lanzarla dentro del `try`, el resto del `try` no se ejecuta: con `15` ya no se llega a la calificación, y se salta al `catch`.
- La excepción propia va en su archivo, `NotaNoValidaException.java`, en el mismo paquete. Es un patrón que se copia tal cual, cambiando solo el nombre:
  - `extends Exception`: **hereda** de `Exception`, así que es una excepción más, que se lanza con `throw` y se recoge con `catch`.
  - La parte de dentro, el **constructor**, recibe el mensaje y lo guarda con `super(mensaje)`.
  - Las clases, la herencia y los constructores se estudian en la UD5: aquí basta con este patrón.
- **`e.getMessage()`** devuelve el mensaje que se puso al crear la excepción. Así, el texto del aviso se escribe donde se detecta el error, con la nota que lo causó.
- Como hereda de `Exception`, es **comprobada**: si se lanza sin un `catch` de su tipo, el programa no compila.
- `nota` se declara dentro del `try`: solo existe ahí, y por eso toda la calificación va también dentro.

**Qué hay que hacer.**

Crea `src/excepciones/NotaNoValidaException.java`:

```java
package excepciones;

// Una nota que no está entre 0 y 10
public class NotaNoValidaException extends Exception {

    public NotaNoValidaException(String mensaje) {
        super(mensaje);
    }
}
```

En `Calificacion.java`, cambia todo lo que hay en el `main` debajo de la línea del `Scanner` por:

```java
        // Una nota entera y su calificación. Si no está entre 0 y 10, se lanza la excepción
        System.out.print("Nota (0-10): ");
        try {
            int nota = Integer.parseInt(teclado.nextLine());
            if (nota < 0 || nota > 10) {
                throw new NotaNoValidaException("La nota tiene que estar entre 0 y 10, y es " + nota + ".");
            }
            if (nota < 5) {
                System.out.println("Insuficiente");
            } else if (nota == 5) {
                System.out.println("Suficiente");
            } else if (nota == 6) {
                System.out.println("Bien");
            } else if (nota <= 8) {
                System.out.println("Notable");
            } else {
                System.out.println("Sobresaliente");
            }
        } catch (NotaNoValidaException e) {
            System.out.println("Error: " + e.getMessage());
        }
```

**Comprueba que…** con `7` sigue saliendo `Notable`, y que con `15` y con `-3` sale el aviso, con la nota escrita:

```
Nota (0-10): 15
Error: La nota tiene que estar entre 0 y 10, y es 15.
```

```
Nota (0-10): -3
Error: La nota tiene que estar entre 0 y 10, y es -3.
```

Con `siete`, el programa sigue terminando con `NumberFormatException`, ahora en `Calificacion.java:14`: el único `catch` es de `NotaNoValidaException`, y no recoge otros tipos.

---

## Paso 3 · Varios `catch`: cada error con su aviso

**Qué se consigue.** Un segundo `catch`, de `NumberFormatException`: el programa ya no se rompe con ningún texto.

**Lo que hay que saber.**

- Un `try` puede llevar varios `catch`, uno detrás de otro ([apartado 6](../apuntes.md#6-lanzar-y-crear-excepciones-aserciones)). Si se lanza una excepción, se ejecuta solo **uno**: el primero cuyo tipo coincide. Después, el programa sigue detrás del último `catch`.
  | Lo que se escribe | Qué excepción se lanza | Qué `catch` se ejecuta |
  |---|---|---|
  | Un entero entre 0 y 10 | Ninguna | Ninguno: sale la calificación |
  | Un entero fuera de 0-10 | `NotaNoValidaException`, con el `throw` | El de `NotaNoValidaException` |
  | Algo que no es un entero | `NumberFormatException`, en el `parseInt` | El de `NumberFormatException` |
- El aviso del `NumberFormatException` escribe lo que se tecleó. Para eso, lo tecleado se guarda **antes** del `try` en `texto`, que así existe también en el `catch`. `\"` es una comilla dentro de un texto entre comillas.
- `getMessage()` de un `NumberFormatException` daría `For input string: "siete"`, el mensaje de Java, en inglés. Por eso aquí el aviso se escribe entero en el `catch`.

**Qué hay que hacer.**

Cambia todo lo que hay en el `main` debajo de la línea del `Scanner` por:

```java
        // Una nota entera y su calificación. Cada error tiene su catch
        System.out.print("Nota (0-10): ");
        String texto = teclado.nextLine();
        try {
            int nota = Integer.parseInt(texto);
            if (nota < 0 || nota > 10) {
                throw new NotaNoValidaException("La nota tiene que estar entre 0 y 10, y es " + nota + ".");
            }
            if (nota < 5) {
                System.out.println("Insuficiente");
            } else if (nota == 5) {
                System.out.println("Suficiente");
            } else if (nota == 6) {
                System.out.println("Bien");
            } else if (nota <= 8) {
                System.out.println("Notable");
            } else {
                System.out.println("Sobresaliente");
            }
        } catch (NumberFormatException e) {
            System.out.println("Error: \"" + texto + "\" no es un número entero.");
        } catch (NotaNoValidaException e) {
            System.out.println("Error: " + e.getMessage());
        }
```

**Comprueba que…** con `siete`, con `7.5` y con nada (solo **Intro**) sale el aviso nuevo:

```
Nota (0-10): siete
Error: "siete" no es un número entero.
```

```
Nota (0-10): 7.5
Error: "7.5" no es un número entero.
```

```
Nota (0-10): 
Error: "" no es un número entero.
```

y que con `7` sigue saliendo `Notable`, y con `15`, `Error: La nota tiene que estar entre 0 y 10, y es 15.`

---

## Paso 4 · Una aserción: lo que el programa da por supuesto

**Qué se consigue.** Una aserción que comprueba, mientras se desarrolla, que la nota está entre 0 y 10 cuando se calcula la calificación.

**Lo que hay que saber.**

- Detrás del `if` con el `throw`, el programa **da por supuesto** que la nota está entre 0 y 10: la cadena de calificaciones solo tiene sentido así. **`assert condición : "mensaje";`** lo deja escrito y lo comprueba: si la condición es falsa, lanza un `AssertionError` con el mensaje, y el programa termina ([apartado 6](../apuntes.md#6-lanzar-y-crear-excepciones-aserciones)).
- Las aserciones están **desactivadas por defecto**: con `java -cp bin …`, la línea del `assert` no hace nada. Se activan con **`-ea`** (*enable assertions*), que va justo detrás de `java`:
  ```bash
  java -ea -cp bin excepciones.Calificacion
  ```
- La aserción **no sustituye** al `if` con el `throw`. Lo que escribe la persona se comprueba siempre, con `throw`; la aserción comprueba que **el propio código** hace lo que debe, y solo actúa mientras se desarrolla, con `-ea`.
- Con el programa bien escrito, la aserción nunca falla: con `15`, el `throw` salta antes de llegar a ella. En el paso 5 se ve qué pasa cuando el código tiene un error.

**Qué hay que hacer.**

En `Calificacion.java`, justo debajo de la llave que cierra el `if` del `throw`, añade:

```java

            // Aquí el programa da por supuesto que la nota está entre 0 y 10
            assert nota >= 0 && nota <= 10 : "La nota debería estar entre 0 y 10, y es " + nota;

```

A partir de ahora, mientras se desarrolla, el programa se ejecuta con `-ea`:

```bash
javac -d bin src/excepciones/*.java
java -ea -cp bin excepciones.Calificacion
```

**Comprueba que…** con `-ea`, el programa hace lo mismo que en el paso 3. Con `7`, `0` y `10`:

```
Nota (0-10): 7
Notable
```

```
Nota (0-10): 0
Insuficiente
```

```
Nota (0-10): 10
Sobresaliente
```

y con `15`, `Error: La nota tiene que estar entre 0 y 10, y es 15.`, y con `siete`, `Error: "siete" no es un número entero.` Sin `-ea` salen las mismas respuestas.

---

## Paso 5 · La aserción detecta un error

**Qué se consigue.** Ver cómo la aserción detecta un error del código que, sin ella, pasa sin avisar; corregirlo y repetir todos los casos.

**Lo que hay que saber.**

- Un error en el código puede no romper nada y dar una salida que parece buena. Con la aserción activada, el programa se para en el punto donde lo que se daba por supuesto deja de cumplirse, y el mensaje dice el valor que lo incumple y la línea: `Calificacion.java:21`, la del `assert`.
- El `AssertionError` no se recoge con `catch`: avisa de un error del código, y lo que hay que hacer es corregir el código.
- Después de corregir, se repiten **todos** los casos ([La tabla de casos de prueba](../apuntes.md#la-tabla-de-casos-de-prueba)), como en el paso 5 del [programa 03](A23-excepciones-y-pruebas.md#paso-5--probar-con-una-tabla-de-casos).

**Qué hay que hacer.**

**5.1 · Un error en el código.** Para ver la aserción en acción, se mete a propósito un error como los que se cometen al escribir código: en la condición del `throw` falta la mitad. Cambia la línea del `if` del `throw` por:

```java
            if (nota > 10) {
```

Compila y ejecuta **sin** `-ea`, con `-3`:

```bash
javac -d bin src/excepciones/*.java
java -cp bin excepciones.Calificacion
```

```
Nota (0-10): -3
Insuficiente
```

El programa acepta el `-3` y no avisa de nada: el error pasa sin que se note. Ejecuta ahora **con** `-ea`, otra vez con `-3`:

```bash
java -ea -cp bin excepciones.Calificacion
```

```
Nota (0-10): -3
Exception in thread "main" java.lang.AssertionError: La nota debería estar entre 0 y 10, y es -3
	at excepciones.Calificacion.main(Calificacion.java:21)
```

La aserción ha detectado el error: la nota llega a la calificación sin estar entre 0 y 10. El mensaje dice el valor, `-3`, y la línea, la 21, la del `assert`. El fallo está en lo que tenía que garantizarlo, el `if` del `throw`, justo encima.

**5.2 · Corregir.** Deja la línea del `if` como estaba:

```java
            if (nota < 0 || nota > 10) {
```

**5.3 · Repetir todos los casos.** Con `printf` y la tubería (`|`), como en el [programa 03](A23-excepciones-y-pruebas.md#paso-5--probar-con-una-tabla-de-casos), y con `-ea`. `printf '%s\n'` escribe cada dato en su línea, también los que empiezan por `-`:

| Nº | Tipo | Entrada | Salida esperada |
|---|---|---|---|
| 1 | Normal | `7` | `Notable` |
| 2 | Límite: la nota mínima | `0` | `Insuficiente` |
| 3 | Límite: suspenso más alto | `4` | `Insuficiente` |
| 4 | Límite: aprobado justo | `5` | `Suficiente` |
| 5 | Normal | `6` | `Bien` |
| 6 | Límite: notable más alto | `8` | `Notable` |
| 7 | Límite: sobresaliente justo | `9` | `Sobresaliente` |
| 8 | Límite: la nota máxima | `10` | `Sobresaliente` |
| 9 | Erróneo: justo por debajo | `-1` | `Error: La nota tiene que estar entre 0 y 10, y es -1.` |
| 10 | Erróneo: justo por encima | `11` | `Error: La nota tiene que estar entre 0 y 10, y es 11.` |
| 11 | Erróneo: texto | `siete` | `Error: "siete" no es un número entero.` |
| 12 | Erróneo: decimal | `7.5` | `Error: "7.5" no es un número entero.` |

```bash
javac -d bin src/excepciones/*.java
printf '%s\n' 7 | java -ea -cp bin excepciones.Calificacion
printf '%s\n' 0 | java -ea -cp bin excepciones.Calificacion
printf '%s\n' 4 | java -ea -cp bin excepciones.Calificacion
printf '%s\n' 5 | java -ea -cp bin excepciones.Calificacion
printf '%s\n' 6 | java -ea -cp bin excepciones.Calificacion
printf '%s\n' 8 | java -ea -cp bin excepciones.Calificacion
printf '%s\n' 9 | java -ea -cp bin excepciones.Calificacion
printf '%s\n' 10 | java -ea -cp bin excepciones.Calificacion
printf '%s\n' -1 | java -ea -cp bin excepciones.Calificacion
printf '%s\n' 11 | java -ea -cp bin excepciones.Calificacion
printf '%s\n' siete | java -ea -cp bin excepciones.Calificacion
printf '%s\n' 7.5 | java -ea -cp bin excepciones.Calificacion
```

Con la tubería, lo que se escribe no aparece en la pantalla, así que la respuesta sale en la misma línea que la pregunta. Por ejemplo, el caso 9 da:

```
Nota (0-10): Error: La nota tiene que estar entre 0 y 10, y es -1.
```

**Comprueba que…** los doce casos dan la salida esperada, y que ninguno termina con `AssertionError`. Con el `-3` del 5.1, ahora sale:

```
Nota (0-10): -3
Error: La nota tiene que estar entre 0 y 10, y es -3.
```

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| `unreported exception NotaNoValidaException; must be caught or declared to be thrown` | Que el `throw` esté **dentro** del `try`, y que haya un `catch (NotaNoValidaException e)` |
| `cannot find symbol` con `class NotaNoValidaException` | Que `NotaNoValidaException.java` esté en `src/excepciones/`, con `package excepciones;` arriba, y que se compile con `src/excepciones/*.java`, no solo `Calificacion.java` |
| `class NotaNoValidaException is public, should be declared in a file named NotaNoValidaException.java` | El archivo tiene que llamarse exactamente como la clase, con las mismas mayúsculas |
| Sigue saliendo `Exception in thread "main" java.lang.NumberFormatException` | Que el `parseInt` esté **dentro** del `try`, y que haya un `catch (NumberFormatException e)` |
| `cannot find symbol` con `texto` en el `catch` | Que `String texto = teclado.nextLine();` vaya **antes** del `try`, no dentro |
| Con `15` sale `Sobresaliente` | Que el `if` del `throw` vaya **antes** de la cadena de calificaciones, y que su condición sea `nota < 0 \|\| nota > 10` |
| Con el error del 5.1 y `-ea`, no sale el `AssertionError` | Que `-ea` vaya justo detrás de `java`: `java -ea -cp bin excepciones.Calificacion`. Detrás del nombre de la clase no activa las aserciones |
| `printf: -1: invalid option` | `printf` toma el `-` del principio como una opción: se escribe `printf '%s\n' -1` |
| `Could not find or load main class` | Que se ejecute desde la carpeta `calificacion/` y con el nombre completo: `excepciones.Calificacion` |
| Las tildes salen mal en la terminal de Windows («n�mero») | El programa está bien: es la consola, que no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). Se ejecuta con `java -Dstdout.encoding=UTF-8 -cp bin excepciones.Calificacion`. En la terminal de Linux salen bien |

---

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| Sin protección, `15` sale `Sobresaliente` y `siete` termina con `NumberFormatException` (paso 1) |  |
| Con `15` o `-3`, se lanza `NotaNoValidaException` y sale su mensaje con `getMessage()` (paso 2) |  |
| Con `siete`, `7.5` o nada, avisa de que no es un número entero, sin romperse (paso 3) |  |
| Con `-ea`, el programa da las mismas respuestas que sin él (paso 4) |  |
| Con el error del 5.1, sin `-ea` el `-3` pasa sin aviso, y con `-ea` sale el `AssertionError` (paso 5) |  |
| Corregido el error, los doce casos de la tabla del paso 5 dan la salida esperada (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Si no se escribe nada (solo **Intro**), en lugar de `Error: "" no es un número entero.` debe salir `Error: No se ha escrito ninguna nota.`, lanzando una `NotaNoValidaException` con ese mensaje. Después, añade a la tabla del paso 5 el caso del texto vacío y vuelve a pasar **todos** los casos.

**Pista.** Es un `if` con un `throw`, dentro del `try`, y tiene que ir **antes** del `parseInt`: si no, `parseInt` lanza antes su `NumberFormatException`. Un texto se compara con `equals`, como en el [programa 01](A21-seleccion.md): `texto.equals("")`. No hace falta ningún `catch` nuevo.

**Debe salir**, con nada (solo **Intro**):

```bash
printf '\n' | java -ea -cp bin excepciones.Calificacion
```

```
Nota (0-10): Error: No se ha escrito ninguna nota.
```

<details>
<summary>Solución</summary>

El principio del `try` queda así:

```java
        try {
            if (texto.equals("")) {
                throw new NotaNoValidaException("No se ha escrito ninguna nota.");
            }
            int nota = Integer.parseInt(texto);
```

La fila nueva de la tabla:

| Nº | Tipo | Entrada | Salida esperada |
|---|---|---|---|
| 13 | Erróneo: vacío | Solo **Intro** | `Error: No se ha escrito ninguna nota.` |

- El `throw` salta al `catch` de `NotaNoValidaException`, el que ya había, y `getMessage()` devuelve el mensaje nuevo: la misma excepción sirve para dos errores, cada uno con su mensaje.
- Si el `if` fuera detrás del `parseInt`, nunca se llegaría a él con el texto vacío: `parseInt("")` lanza `NumberFormatException` antes.
- Los otros doce casos siguen pasando: ninguno tiene el texto vacío.

</details>

## Más práctica

Dos programas que lanzan una excepción propia y comprueban con `assert` lo que dan por supuesto. Cada uno va en su carpeta de `~/dam/prog/`, con el nombre que se indica, y sus dos clases en `src/excepciones/`: la del programa y la de su excepción, con el mismo patrón que `NotaNoValidaException`. Se compila y se ejecuta como en el paso 4, con `-ea` y el nombre de su clase (`java -ea -cp bin excepciones.DiasDelMes`). Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. Los días del mes

Escribe el programa **`dias-del-mes`** (clase `DiasDelMes`): lee el número de un mes, de 1 a 12, y escribe cuántos días tiene en un año que no es bisiesto: febrero (2), 28; abril (4), junio (6), septiembre (9) y noviembre (11), 30; los demás, 31. Si el mes no está entre 1 y 12, lanza una excepción propia, `MesNoValidoException`, y avisa con su mensaje; si no es un número entero, avisa con otro `catch`. Antes de escribir los días, una aserción comprueba que están entre 28 y 31.

**Debe salir**, con `2`, `4`, `13` y `marzo`, en cuatro ejecuciones:

```
Mes (1-12): 2
El mes 2 tiene 28 días.
```

```
Mes (1-12): 4
El mes 4 tiene 30 días.
```

```
Mes (1-12): 13
Error: El mes tiene que estar entre 1 y 12, y es 13.
```

```
Mes (1-12): marzo
Error: "marzo" no es un número entero.
```

<details>
<summary>Solución</summary>

`src/excepciones/MesNoValidoException.java`:

```java
package excepciones;

// Un mes que no está entre 1 y 12
public class MesNoValidoException extends Exception {

    public MesNoValidoException(String mensaje) {
        super(mensaje);
    }
}
```

`src/excepciones/DiasDelMes.java`:

```java
package excepciones;

import java.util.Scanner;

// dias-del-mes: los días que tiene un mes de un año que no es bisiesto
public class DiasDelMes {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        System.out.print("Mes (1-12): ");
        String texto = teclado.nextLine();
        try {
            int mes = Integer.parseInt(texto);
            if (mes < 1 || mes > 12) {
                throw new MesNoValidoException("El mes tiene que estar entre 1 y 12, y es " + mes + ".");
            }
            int dias;
            if (mes == 2) {
                dias = 28;
            } else if (mes == 4 || mes == 6 || mes == 9 || mes == 11) {
                dias = 30;
            } else {
                dias = 31;
            }
            // Ningún mes tiene menos de 28 días ni más de 31
            assert dias >= 28 && dias <= 31 : "Días imposibles: " + dias;
            System.out.println("El mes " + mes + " tiene " + dias + " días.");
        } catch (NumberFormatException e) {
            System.out.println("Error: \"" + texto + "\" no es un número entero.");
        } catch (MesNoValidoException e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
```

- El `throw` comprueba lo que se escribe; la aserción, que la cadena de `if` da un número de días posible. Si al escribir un `30` se tecleara `3`, con `-ea` la aserción lo detectaría al probar ese mes.
- `dias` se declara sin valor antes de la cadena de `if`: Java acepta usarla después porque las tres ramas le dan valor, y siempre se ejecuta una.
- Los casos límite son el 1 y el 12, que se aceptan, y el 0 y el 13, que no.

</details>

### 2. La hucha

Escribe el programa **`hucha`** (clase `Hucha`): en la hucha hay 50 euros; pregunta cuánto se saca, un número entero de euros, y escribe lo que queda. Si la cantidad es 0 o menos, o mayor que lo que hay, lanza una excepción propia, `CantidadNoValidaException`, con un mensaje distinto para cada caso. Si no es un número entero, avisa con otro `catch`. Después de restar, una aserción comprueba que lo que queda no es negativo.

**Debe salir**, con `20`, `60`, `0` y `veinte`, en cuatro ejecuciones:

```
En la hucha hay 50 euros.
¿Cuánto sacas? 20
Quedan 30 euros.
```

```
En la hucha hay 50 euros.
¿Cuánto sacas? 60
Error: No hay bastante: en la hucha hay 50 euros.
```

```
En la hucha hay 50 euros.
¿Cuánto sacas? 0
Error: La cantidad tiene que ser mayor que 0.
```

```
En la hucha hay 50 euros.
¿Cuánto sacas? veinte
Error: "veinte" no es un número entero.
```

Con `50` sale `Quedan 0 euros.`: se puede vaciar la hucha.

<details>
<summary>Solución</summary>

`src/excepciones/CantidadNoValidaException.java`:

```java
package excepciones;

// Una cantidad que no se puede sacar de la hucha
public class CantidadNoValidaException extends Exception {

    public CantidadNoValidaException(String mensaje) {
        super(mensaje);
    }
}
```

`src/excepciones/Hucha.java`:

```java
package excepciones;

import java.util.Scanner;

// hucha: saca dinero de una hucha con 50 euros
public class Hucha {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);
        int saldo = 50;

        System.out.println("En la hucha hay " + saldo + " euros.");
        System.out.print("¿Cuánto sacas? ");
        String texto = teclado.nextLine();
        try {
            int cantidad = Integer.parseInt(texto);
            if (cantidad <= 0) {
                throw new CantidadNoValidaException("La cantidad tiene que ser mayor que 0.");
            }
            if (cantidad > saldo) {
                throw new CantidadNoValidaException("No hay bastante: en la hucha hay " + saldo + " euros.");
            }
            saldo -= cantidad;
            // Con las dos comprobaciones de arriba, el saldo no puede quedar negativo
            assert saldo >= 0 : "Saldo negativo: " + saldo;
            System.out.println("Quedan " + saldo + " euros.");
        } catch (NumberFormatException e) {
            System.out.println("Error: \"" + texto + "\" no es un número entero.");
        } catch (CantidadNoValidaException e) {
            System.out.println("Error: " + e.getMessage());
        }
    }
}
```

- Hay dos `throw` de la misma excepción, cada uno con su mensaje; el mismo `catch` recoge los dos, y `getMessage()` devuelve el que corresponda.
- «Mayor que lo que hay» es `cantidad > saldo`: sacar 50 de 50 se permite. Si se escribiera `cantidad > saldo + 1`, con `51` el saldo quedaría en `-1`, y con `-ea` la aserción lo detectaría.
- Los casos límite son el 1 y el 50, que se aceptan, y el 0 y el 51, que no.

</details>

## Para ampliar

Un reto para practicar más.

**Hasta que la nota valga.** En lugar de terminar después del aviso, el programa vuelve a pedir la nota hasta que vale, como en el paso 3 del [programa 03](A23-excepciones-y-pruebas.md#paso-3--preguntar-hasta-que-la-nota-valga): la pregunta, la lectura y todo el `try` con sus dos `catch` van dentro de un `while (true)`, y un `break` detrás de la calificación termina el bucle.

```
Nota (0-10): siete
Error: "siete" no es un número entero.
Nota (0-10): 15
Error: La nota tiene que estar entre 0 y 10, y es 15.
Nota (0-10): 
Error: "" no es un número entero.
Nota (0-10): 8
Notable
```

Pruébalo con `printf` y `-ea`, con varios errores seguidos y una nota válida al final: `printf '%s\n' siete 15 '' 8 | java -ea -cp bin excepciones.Calificacion`.

**Dónde consultar.**

- **`throw`, varios `catch`, la excepción propia, `getMessage()` y `assert`:** los [apuntes de la UD2, apartado 6](../apuntes.md#6-lanzar-y-crear-excepciones-aserciones).
- **Qué es una excepción y `try-catch`:** el [apartado 4](../apuntes.md#4-excepciones-try-catch) y el [programa 03](A23-excepciones-y-pruebas.md).
- **Casos de prueba normales, límite y erróneos:** [apartado 5](../apuntes.md#5-probar-un-programa) y [La tabla de casos de prueba](../apuntes.md#la-tabla-de-casos-de-prueba).
- **Las condiciones del `if-else if` y su orden:** [Condiciones compuestas](../apuntes.md#condiciones-compuestas).
