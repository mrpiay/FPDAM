# PROG · A11 · Paquetes, carpetas y compilación en la terminal

**Para descargar:** el [proyecto terminado](A11-paquetes-y-compilacion.zip), para compararlo con el propio al final. Lleva las carpetas `src` y `bin` sin una carpeta que las contenga, como el zip que se hace en el paso 7: se descomprime con `-d hola-java` para que queden dentro de una carpeta `hola-java`.

**Programación Java en Linux con terminal en VS Code**

## Introducción

Este tutorial va paso a paso, con el programa **`hola-java`**. Se empieza con dos archivos en `hola-java` y se convierten, paso a paso, en un proyecto con paquete, compilado en `bin` y comprimido en un zip. `Principal` usa los métodos `print` y `getInt` de `Auxiliar`.

Esta es la estructura final del proyecto:

```
hola-java/
├── src/
│   └── dam/
│       ├── Auxiliar.java
│       └── Principal.java
├── bin/
│   └── dam/
│       ├── Auxiliar.class
│       └── Principal.class
└── ana-hola-java.zip
```

Todos los comandos se lanzan desde la carpeta raíz, `hola-java`. Si los lanzas desde otra carpeta, las rutas no coincidirán.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Paso 1 · Punto de partida: dos clases en hola-java

**Qué se consigue.** Un primer programa con dos clases sueltas en `hola-java`, sin paquete, que se compila y se ejecuta.

**Lo que hay que saber.**

- Se empieza con dos archivos sueltos en `hola-java`, sin paquete. Para usar un método de otra clase basta con escribir `Clase.metodo()`.
- `public static`: los métodos se pueden llamar desde `Principal` sin crear un objeto ([UD1, apartado 1](../apuntes.md#1-cómo-se-organiza-un-programa-en-java)).
- `getInt()` lee una línea del teclado con `Scanner` (`teclado.nextLine()`) y la convierte en número entero con `Integer.parseInt`.
- Con las fuentes sueltas en la carpeta del proyecto, `javac` deja los `.class` junto a los `.java`: [ejemplos de paquetes y compilación, apartado 2](../apuntes-paquetes-y-compilacion.md#2-fuentes-sueltas-en-la-carpeta-del-proyecto).

**Qué hay que hacer.**

Abre el terminal de Linux (en Windows, **Ubuntu** desde el menú Inicio) y escribe estos comandos. `~` es tu carpeta personal de Linux (lo explica la guía de SI sobre WSL, *Windows Subsystem for Linux*: [«Ubuntu Linux, WSL, Java y VS Code»](../../../../SI/1a-evaluacion/UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md), que también instala Java, VS Code y `zip`):

```bash
mkdir -p ~/dam/prog/hola-java
cd ~/dam/prog/hola-java
touch Auxiliar.java Principal.java
code .
```

Se abre VS Code con la carpeta `hola-java` y los dos archivos vacíos. Ábrelos desde el Explorador (panel izquierdo), pega en cada uno su código y guarda con **Ctrl+S**. Abre el terminal de VS Code con **Ctrl+ñ**: los comandos siguientes se escriben ahí.

`Auxiliar.java` guarda los métodos reutilizables:

```java
import java.util.Scanner;

public class Auxiliar {

    public static void print(String texto) {
        System.out.println(texto);
    }

    public static int getInt() {
        Scanner teclado = new Scanner(System.in);
        return Integer.parseInt(teclado.nextLine());
    }

}
```

`Principal.java` tiene el `main` y llama a los métodos con el nombre de la clase delante:

```java
public class Principal {
    public static void main(String[] args) {
        Auxiliar.print("Edad?");
        Auxiliar.print("Tienes " + Auxiliar.getInt() + " años");
    }
}
```

Se compila y ejecuta desde `hola-java`, y los `.class` quedan junto a los `.java`:

```bash
javac *.java
java Principal
```

**Comprueba que…** sale `Edad?` y el programa espera: escribe `20` y pulsa Intro. Verás `Tienes 20 años`.

## Paso 2 · Meter las dos clases en el paquete dam

**Qué se consigue.** Las dos clases, `Auxiliar` y `Principal`, en el mismo paquete, `dam`.

**Lo que hay que saber.**

- La línea `package` va en la primera línea, antes de cualquier `import` ([UD1, apartado 1](../apuntes.md#1-cómo-se-organiza-un-programa-en-java)).
- Las dos clases llevan la misma línea, así que comparten paquete.
- Cómo se escriben `package` e `import` con un paquete dentro de otro (`a` y `a.b`): [ejemplos de paquetes y compilación, «Las dos clases»](../apuntes-paquetes-y-compilacion.md#las-dos-clases).

**Qué hay que hacer.**

Para que ambas clases pertenezcan al paquete `dam`, añade esta línea al principio de los dos archivos:

```java
package dam;
```

No compiles todavía: se compila en el paso 5, con las clases ya en la carpeta de su paquete.

**Comprueba que…** la primera línea de `Auxiliar.java` y la de `Principal.java` es `package dam;`.

## Paso 3 · Cada paquete en una carpeta con su nombre

**Qué se consigue.** Los dos `.java` en la carpeta de su paquete, `src/dam`.

**Lo que hay que saber.**

- Las clases del paquete `dam` van en una carpeta llamada `dam`, dentro de `src`, la carpeta de los archivos fuente (los `.class` irán a `bin` en el paso 5) ([UD1, apartado 1](../apuntes.md#1-cómo-se-organiza-un-programa-en-java)).
- Si dejaras los archivos en la raíz, `java` no encontraría la clase (no hace falta probarlo):

  ```
  Error: Could not find or load main class dam.Principal
  Caused by: java.lang.ClassNotFoundException: dam.Principal
  ```

- Un ejemplo completo, con las fuentes en el árbol del paquete: [ejemplos de paquetes y compilación, apartado 1](../apuntes-paquetes-y-compilacion.md#1-fuentes-en-el-árbol-del-paquete).

**Qué hay que hacer.**

Cierra en VS Code las pestañas de los dos archivos: si las dejas abiertas y guardas, VS Code vuelve a crearlos en la raíz. Después, desde `hola-java`, crea la carpeta del paquete dentro de `src`, mueve allí los dos `.java` y borra los `.class` antiguos:

```bash
mkdir -p src/dam
mv Auxiliar.java Principal.java src/dam/
rm -f *.class
```

El proyecto queda así:

```
hola-java/
└── src/
    └── dam/
        ├── Auxiliar.java
        └── Principal.java
```

**Comprueba que…** `ls -R src` muestra los dos `.java` en `src/dam`:

```
src:
dam

src/dam:
Auxiliar.java  Principal.java
```

## Paso 4 · Importar con el paquete: import static dam.Auxiliar.*

**Qué se consigue.** Que `Principal` llame a `print` y `getInt` sin escribir `Auxiliar.` delante, con un `import static` que lleva el nombre del paquete.

**Lo que hay que saber.**

- Escribir `Auxiliar.` delante de cada método cansa. `import static` importa los métodos estáticos de una clase, y así se llaman solo por su nombre: `print("Edad?")`.
- Un `import` necesita la forma `paquete.Clase`: por eso, antes, las clases tenían que estar en un paquete. Sin paquete, `import static Auxiliar.*;` no compila.
- `import static dam.Auxiliar.*;` importa todos los métodos estáticos de `Auxiliar`, del paquete `dam`: `print` y `getInt` ([UD1, apartado 1](../apuntes.md#1-cómo-se-organiza-un-programa-en-java)).

**Qué hay que hacer.**

Abre `src/dam/Principal.java` desde el Explorador y déjalo así:

```java
package dam;

import static dam.Auxiliar.*;

public class Principal {
    public static void main(String[] args) {
        print("Edad?");
        print("Tienes " + getInt() + " años");
    }
}
```

`src/dam/Auxiliar.java` solo cambia en su primera línea, `package dam;` (ya la añadiste en el paso 2).

**Comprueba que…** `src/dam/Principal.java` empieza por `package dam;` y, debajo, `import static dam.Auxiliar.*;`. Se compila en el paso 5.

## Paso 5 · Compilar desde la raíz y dejar el bytecode en bin

**Qué se consigue.** El proyecto compilado, con los `.class` en `bin`, en la misma estructura que el paquete.

**Lo que hay que saber.**

- `javac -d bin` compila los `.java` y guarda los `.class` en `bin` ([UD1, apartado 2](../apuntes.md#2-compilar-y-ejecutar)).
- `bin` queda con la misma estructura que el paquete: `bin/dam`.
- Qué pasa al compilar una sola clase, o desde otra carpeta: [ejemplos de paquetes y compilación, «Compilar»](../apuntes-paquetes-y-compilacion.md#compilar).

**Qué hay que hacer.**

Este comando compila los `.java` y guarda los `.class` en `bin`:

```bash
javac -d bin src/dam/*.java
```

**Comprueba que…** `javac` no muestra nada, y `bin` queda con la misma estructura que el paquete. Compruébalo con:

```bash
ls -R bin
```

```
bin:
dam

bin/dam:
Auxiliar.class  Principal.class
```

Vuelve a compilar cada vez que cambies un `.java`.

## Paso 6 · Ejecutar desde el terminal

**Qué se consigue.** El programa en marcha, con su clase llamada por el nombre completo, `dam.Principal`.

**Lo que hay que saber.**

- Para ejecutar el programa, se indica dónde están los `.class` (`-cp bin`) y el nombre completo de la clase que tiene el `main` ([UD1, apartado 2](../apuntes.md#2-compilar-y-ejecutar)).
- `getInt()` se ejecuta antes de unir el texto: primero espera la edad, y después se escribe `Tienes 20 años`.
- Qué errores da `java` con una ruta o sin el paquete en el nombre: [ejemplos de paquetes y compilación, «Ejecutar»](../apuntes-paquetes-y-compilacion.md#ejecutar).

**Qué hay que hacer.**

Ejecuta el programa:

```bash
java -cp bin dam.Principal
```

**Comprueba que…** si escribes 20 y pulsas Intro, ves:

```
Edad?
20
Tienes 20 años
```

## Paso 7 · Comprimir el proyecto

**Qué se consigue.** Un zip con el proyecto, `src` y `bin`, con el nombre de usuario delante.

**Lo que hay que saber.**

- `-r` incluye las subcarpetas y todo lo que tienen dentro. Compila antes de comprimir para que el zip lleve los `.class` actualizados ([UD1, «Comprimir un proyecto: `zip` y `unzip`»](../apuntes.md#comprimir-un-proyecto-zip-y-unzip)).
- Si el zip ya existe, el comando lo actualiza en lugar de crearlo de cero, y lo que hayas borrado del proyecto sigue dentro. Para empezar limpio, bórralo antes con `rm $USER-hola-java.zip`.

**Qué hay que hacer.**

Este comando crea un zip con tu nombre de usuario de Linux (`$USER`), por ejemplo `ana-hola-java.zip`, con las carpetas `src` y `bin` y todo lo que contienen (`zip` se instala en la [guía de SI](../../../../SI/1a-evaluacion/UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md)):

```bash
zip -r $USER-hola-java.zip src/ bin/
```

**Comprueba que…** en la salida, cada línea `adding:` es un archivo o carpeta que entra en el zip; los porcentajes pueden cambiar:

```
  adding: src/ (stored 0%)
  adding: src/dam/ (stored 0%)
  adding: src/dam/Auxiliar.java (deflated 42%)
  adding: src/dam/Principal.java (deflated 26%)
  adding: bin/ (stored 0%)
  adding: bin/dam/ (stored 0%)
  adding: bin/dam/Principal.class (deflated 43%)
  adding: bin/dam/Auxiliar.class (deflated 38%)
```

## Paso 8 · Ver lo comprimido

**Qué se consigue.** Comprobar qué lleva el zip y que el programa funciona desde él.

**Lo que hay que saber.**

- `unzip -l` lista el contenido del zip sin extraer nada.
- `unzip … -d prueba` extrae el zip en la carpeta `prueba`, y `java -cp prueba/bin` ejecuta los `.class` que hay allí ([UD1, «Comprimir un proyecto: `zip` y `unzip`»](../apuntes.md#comprimir-un-proyecto-zip-y-unzip)).

**Qué hay que hacer.**

Lista el contenido del zip:

```bash
unzip -l $USER-hola-java.zip
```

Esta es la salida con el proyecto terminado, [`A11-paquetes-y-compilacion.zip`](A11-paquetes-y-compilacion.zip). En la tuya cambian las fechas, y puede cambiar algún tamaño de los `.java` y el orden:

```
Archive:  A11-paquetes-y-compilacion.zip
  Length      Date    Time    Name
---------  ---------- -----   ----
        0  2026-11-06 12:32   src/
        0  2026-11-06 12:33   src/dam/
      194  2026-11-06 17:30   src/dam/Principal.java
      306  2026-11-06 11:32   src/dam/Auxiliar.java
        0  2026-11-06 12:40   bin/
        0  2026-11-06 12:40   bin/dam/
      830  2026-11-06 18:02   bin/dam/Principal.class
      670  2026-11-06 18:02   bin/dam/Auxiliar.class
---------                     -------
     2000                     8 files
```

**Comprueba que…** en la columna **Name** salen `src/dam` y `bin/dam`, con los dos `.java` y los dos `.class`.

El zip está completo: lleva las dos clases en fuente y en bytecode. Para comprobar que también funciona, extráelo en otra carpeta y ejecútalo desde allí; sale `Edad?`, como en el paso 6:

```bash
unzip $USER-hola-java.zip -d prueba
java -cp prueba/bin dam.Principal
rm -r prueba
```

## Si algo falla

Primero, que los comandos sean estos, lanzados desde la carpeta `hola-java`:

```bash
# Compilar
javac -d bin src/dam/*.java

# Ejecutar
java -cp bin dam.Principal

# Comprimir
zip -r $USER-hola-java.zip src/ bin/

# Ver lo comprimido
unzip -l $USER-hola-java.zip
```

Si lo son y aun así falla:

| Lo que escribes o ves | Qué pasa | Solución |
| --- | --- | --- |
| `java -cp bin Principal` da `ClassNotFoundException: Principal` | Falta el paquete en el nombre | `java -cp bin dam.Principal` |
| `java bin/dam/Principal` da `wrong name: dam/Principal` | Has puesto una ruta en lugar del nombre de la clase | `java -cp bin dam.Principal` |
| `java Principal` dentro de `bin/dam` da `wrong name: dam/Principal` | Estás en la carpeta equivocada | Vuelve a la raíz con `cd ../..` |
| `javac src/dam/Principal.java` da `cannot find symbol` | Compilas una sola clase y no encuentra `Auxiliar` | `javac -d bin src/dam/*.java` |
| Sale `cannot find symbol` en `print` o `getInt` | Falta `import static dam.Auxiliar.*;` | Añádelo después de `package dam;` |
| Al escribir la edad sale `NumberFormatException: For input string: "veinte"` | `Integer.parseInt` solo convierte textos que son números | Escribe la edad en cifras: `20` |
| Sale `Tienes 20 a?os` | El terminal no usa UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes) | Ejecuta `export LC_ALL=C.UTF-8` y repite (vale mientras ese terminal esté abierto) |

## Lista final de comprobaciones

Con el programa terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| En `hola-java`, el programa pregunta `Edad?` y, con `20`, escribe `Tienes 20 años` (paso 1) |  |
| `Auxiliar.java` y `Principal.java` empiezan por `package dam;` (paso 2) |  |
| `ls -R src` muestra los dos `.java` en `src/dam` (paso 3) |  |
| `Principal.java` tiene `import static dam.Auxiliar.*;` debajo de `package dam;` (paso 4) |  |
| `javac` no muestra nada y `bin/dam` tiene los dos `.class` (paso 5) |  |
| `java -cp bin dam.Principal` se ejecuta desde la carpeta del proyecto (paso 6) |  |
| El zip lleva `src/dam` y `bin/dam`, con los dos `.java` y los dos `.class` (pasos 7 y 8) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el programa. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Haz que el programa pregunte también el nombre y lo use en la respuesta. Para leerlo, añade a `Auxiliar` un método `getString()` que lea una línea del teclado y la devuelva tal cual, como texto.

**Pista.** `getString()` es como `getInt()`, pero devuelve un `String`, así que no necesita `Integer.parseInt`. El `import` de `Principal` no cambia: `import static dam.Auxiliar.*;` importa todos los métodos estáticos de `Auxiliar`, también los nuevos. Después se compila y se ejecuta con los comandos de los pasos 5 y 6.

**Debe salir**, si se escribe `Ana` y después `20`:

```
Nombre?
Ana
Edad?
20
Ana tiene 20 años
```

<details>
<summary>Solución</summary>

En `src/dam/Auxiliar.java`, debajo de `getInt()`:

```java
    public static String getString() {
        Scanner teclado = new Scanner(System.in);
        return teclado.nextLine();
    }
```

En `src/dam/Principal.java`, el `main` queda así:

```java
    public static void main(String[] args) {
        print("Nombre?");
        String nombre = getString();
        print("Edad?");
        print(nombre + " tiene " + getInt() + " años");
    }
```

- `nextLine()` ya devuelve un `String`: `getString()` lo devuelve sin convertirlo.
- El nombre se guarda en la variable `nombre` porque se lee antes de preguntar la edad y se usa después, en la última línea.
- `getString()` se llama sin `Auxiliar.` delante gracias a `import static dam.Auxiliar.*;`, igual que `print` y `getInt`.
- Han cambiado las dos clases, así que se compilan las dos: `javac -d bin src/dam/*.java`.
- Se prueba **tecleando** los datos. Cada llamada a `getInt()` o `getString()` crea un `Scanner` nuevo, y el primero se queda con todo lo que ya ha llegado: si los datos llegan juntos, con una tubería (`printf 'Ana\n20\n' | java -cp bin dam.Principal`, que se ve en la guía siguiente), la segunda lectura no encuentra nada y sale `NoSuchElementException`. En las guías siguientes hay un solo `Scanner` para todo el programa.

</details>

## Más práctica

Tres programas cortos con lo visto en esta guía. Cada uno es una clase nueva en `src/dam/`, junto a `Principal` y `Auxiliar`, con su propio `main`, y usa `print` y `getInt` con `import static dam.Auxiliar.*;`. Se compila igual, con `javac -d bin src/dam/*.java`, y se ejecuta con el nombre de la clase nueva: `java -cp bin dam.Cuadrado`. Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. El área de un cuadrado

Escribe la clase `Cuadrado`: pide el lado de un cuadrado y escribe su área (el lado por el lado).

**Debe salir**, si se escribe `5`:

```
Lado?
5
El área del cuadrado es 25
```

<details>
<summary>Solución</summary>

`src/dam/Cuadrado.java`:

```java
package dam;

import static dam.Auxiliar.*;

public class Cuadrado {
    public static void main(String[] args) {
        print("Lado?");
        int lado = getInt();
        print("El área del cuadrado es " + lado * lado);
    }
}
```

- El lado se guarda en la variable `lado` porque se usa dos veces.
- En `"El área del cuadrado es " + lado * lado`, la multiplicación se hace antes que la unión de textos, porque `*` va antes que `+` ([apuntes, «Precedencia de los operadores»](../apuntes.md#precedencia-de-los-operadores)).
- Se ejecuta con `java -cp bin dam.Cuadrado`.

</details>

### 2. Suma, resta, producto y división

Escribe la clase `Operaciones`: lee dos números enteros y escribe su suma, su resta, su producto y su división.

**Debe salir**, si se escribe `7` y después `2`:

```
Primer número?
7
Segundo número?
2
Suma: 9
Resta: 5
Producto: 14
División: 3
```

<details>
<summary>Solución</summary>

`src/dam/Operaciones.java`:

```java
package dam;

import static dam.Auxiliar.*;

public class Operaciones {
    public static void main(String[] args) {
        print("Primer número?");
        int a = getInt();
        print("Segundo número?");
        int b = getInt();
        print("Suma: " + (a + b));
        print("Resta: " + (a - b));
        print("Producto: " + a * b);
        print("División: " + a / b);
    }
}
```

- La suma y la resta van entre paréntesis. Sin ellos, `"Suma: " + a + b` se calcula de izquierda a derecha: primero une `"Suma: "` y `7`, y después `2`, y sale `Suma: 72` ([apuntes, apartado 4](../apuntes.md#4-operadores-y-expresiones)).
- El producto y la división no los necesitan: `*` y `/` van antes que `+`.
- Entre dos enteros, `/` da el cociente sin decimales: `7 / 2` da `3` ([apuntes, apartado 4](../apuntes.md#4-operadores-y-expresiones)).
- Si el segundo número es `0`, la división para el programa con `ArithmeticException: / by zero`: no se puede dividir un entero entre 0.

</details>

### 3. De millas marinas a metros

Escribe la clase `Millas`: lee una distancia en millas marinas y escribe cuántos metros son. Una milla marina son 1852 metros.

**Debe salir**, si se escribe `3`:

```
Millas marinas?
3
3 millas marinas son 5556 metros
```

<details>
<summary>Solución</summary>

`src/dam/Millas.java`:

```java
package dam;

import static dam.Auxiliar.*;

public class Millas {
    public static void main(String[] args) {
        print("Millas marinas?");
        int millas = getInt();
        print(millas + " millas marinas son " + millas * 1852 + " metros");
    }
}
```

- `millas * 1852` se calcula antes de unirlo al texto, porque `*` va antes que `+`.
- `getInt` solo lee enteros: con `2.5` sale `NumberFormatException`, como con `veinte` en la edad.

</details>
