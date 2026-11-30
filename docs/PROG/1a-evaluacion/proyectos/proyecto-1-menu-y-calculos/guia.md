# PROG · Proyecto 1 · cafeteria

**Para descargar:**

- La [plantilla con los pasos](cafeteria-plantilla.zip): con ella se empieza en el paso 1, y trae el código de cada paso en su carpeta (ver [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)).
- El [proyecto terminado](cafeteria-terminado.zip), para compararlo con el propio al final: su `Caja.java` es el del final del paso 6.
- El terminado también se descomprime en una carpeta `cafeteria`. Para no pisar la propia, va aparte: `unzip /mnt/c/Users/<tu-usuario>/Downloads/cafeteria-terminado.zip -d ~/dam/prog/terminado`. `<tu-usuario>` es el nombre de tu usuario de Windows, el de tu carpeta en `C:\Users` (la que tiene la carpeta *Descargas*, `Downloads`), y se escribe sin `<` ni `>`: por ejemplo, `/mnt/c/Users/ana/Downloads/cafeteria-terminado.zip`.

Ninguno de los dos zips trae la carpeta `bin`: la crea `javac` al compilar.

## Introducción

En este proyecto se programa **`cafeteria`**, la caja de una cafetería: un programa en Java, con un menú en la terminal, que muestra la carta, cobra pedidos y lleva las cuentas de la caja hasta que se cierra.

Cada pedido se hace producto a producto: se elige un producto de la carta y cuántas unidades, y así hasta terminar el pedido. El programa calcula el total, pide lo que se entrega, calcula el cambio y apunta el pedido. En el **resumen de la caja** muestra cuántos pedidos se han cobrado y cuántos productos se han vendido, cuánto se ha recaudado, el pedido medio, el mayor y el menor.

El proyecto junta lo estudiado en la **UD1** (unidad didáctica 1: tipos, constantes, operadores, `Scanner`, conversiones y `printf`) y en la **UD2** (unidad didáctica 2: `if`, `switch`, bucles, `break`, `try-catch` y pruebas). No hay nada nuevo: lo que hace falta está en los apuntes, y cada paso dice qué apartado repasar. Todo el programa va en el método `main` de una sola clase.

Es la actividad guiada **A1**, y se califica por su nivel de implementación y de comprensión. Por eso el código no está a la vista: cada paso dice **qué se consigue**, **lo que hay que saber** y **qué hay que hacer**, y termina con **Comprueba que…**, con la salida exacta que tiene que dar el programa. Cada paso tiene un desplegable, **Solución del paso**, con la parte del código que cambia en ese paso, para comparar con el tuyo **después** de intentarlo. El archivo completo de cada paso está en la plantilla (ver [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)).

El desarrollo se divide en dos partes:

- **Parte 1. Diseño:** qué hace el programa, cómo se guardan los importes y qué se usa de cada unidad, antes de empezar a programar.
- **Parte 2. Implementación paso a paso:** se crea el proyecto, se va completando el programa en seis pasos, cada uno compilable y ejecutable y se prueba con una tabla de casos de prueba.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace el programa](#1-qué-hace-el-programa)
  - [2. Cómo se guardan los importes](#2-cómo-se-guardan-los-importes)
  - [3. Qué se usa de cada unidad](#3-qué-se-usa-de-cada-unidad)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)
  - [Paso 1 · Crear el proyecto y mostrar la carta](#paso-1--crear-el-proyecto-y-mostrar-la-carta)
  - [Paso 2 · El menú que se repite](#paso-2--el-menú-que-se-repite)
  - [Paso 3 · Un producto, con la entrada validada](#paso-3--un-producto-con-la-entrada-validada)
  - [Paso 4 · Un pedido con varios productos](#paso-4--un-pedido-con-varios-productos)
  - [Paso 5 · Cobrar el pedido](#paso-5--cobrar-el-pedido)
  - [Paso 6 · El resumen de la caja](#paso-6--el-resumen-de-la-caja)
  - [Paso 7 · Probar el programa](#paso-7--probar-el-programa)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Calificación](#calificación)

---

# Parte 1 · Diseño

## 1. Qué hace el programa

Así se usa, en la terminal. Lo que se escribe va detrás de cada `:` y termina con **Intro**:

```
=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 3

Aún no hay pedidos cobrados.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 1
Cantidad (1-20): 2
  2 x Café              2.40 €
Producto (1-4, 0 para terminar): 3
Cantidad (1-20): 1
  1 x Tostada           1.80 €
Producto (1-4, 0 para terminar): 0

Total del pedido: 4.20 €
Entregado (€): 5
Cambio: 0.80 €
Pedido nº 1 cobrado.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 4
Cantidad (1-20): 2
  2 x Zumo de naranja   5.00 €
Producto (1-4, 0 para terminar): 2
Cantidad (1-20): 1
  1 x Infusión          1.10 €
Producto (1-4, 0 para terminar): 0

Total del pedido: 6.10 €
Entregado (€): 10
Cambio: 3.90 €
Pedido nº 2 cobrado.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 1
Cantidad (1-20): 1
  1 x Café              1.20 €
Producto (1-4, 0 para terminar): 0

Total del pedido: 1.20 €
Entregado (€): 1.20
Cambio: 0.00 €
Pedido nº 3 cobrado.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 3

Resumen de la caja
  Pedidos cobrados:      3
  Productos vendidos:    7
  Recaudado:            11.50 €
  Pedido medio:          3.83 €
  Pedido mayor:          6.10 €
  Pedido menor:          1.20 €

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 0

Caja cerrada. Pedidos cobrados: 3. Recaudado: 11.50 €.
```

| Nº | Requisito |
|---|---|
| R1 | El programa muestra un **menú** con cuatro opciones: 1, ver la carta; 2, nuevo pedido; 3, ver el resumen de la caja; 0, cerrar la caja. Después de cada opción, el menú vuelve a salir, hasta elegir 0. |
| R2 | Si se elige una opción que no existe, o se escribe algo que no es un número, dice «Opción no válida: elige una del menú.» y vuelve a mostrar el menú. El programa no se cierra. |
| R3 | **Ver la carta:** los cuatro productos, con su número y su precio, en columnas: 1, café, 1.20 €; 2, infusión, 1.10 €; 3, tostada, 1.80 €; 4, zumo de naranja, 2.50 €. |
| R4 | **Nuevo pedido:** pide un producto (del 1 al 4, o 0 para terminar el pedido) y, para cada producto, la cantidad (de 1 a 20). Después de cada producto, escribe una línea con la cantidad, el nombre y el importe. Si lo escrito no es un número del rango, avisa y vuelve a preguntar. |
| R5 | Al terminar el pedido, muestra el **total**. Si el pedido no tiene ningún producto, dice «Pedido vacío: no se cobra nada.» y no lo apunta. |
| R6 | **Cobrar:** pide el importe entregado, en euros, con punto decimal (`5` o `5.50`). Si no es un número, si no llega al total o si pasa de 200 €, avisa y vuelve a preguntar. Después, muestra el **cambio** y el número del pedido: «Pedido nº 1 cobrado.». |
| R7 | **Ver el resumen de la caja:** el número de pedidos cobrados, el de productos vendidos, lo recaudado, el pedido medio, el mayor y el menor. Si aún no hay pedidos, dice «Aún no hay pedidos cobrados.». |
| R8 | **Cerrar la caja:** dice cuántos pedidos se han cobrado y lo recaudado, y el programa termina. |
| R9 | Todos los importes se escriben con dos decimales y el símbolo del euro: `4.20 €`. |

Cada respuesta del programa queda separada del menú por una línea en blanco, por arriba y por abajo, para que se lea bien.

## 2. Cómo se guardan los importes

| Decisión | Por qué |
|---|---|
| Los importes se guardan en **céntimos**, en un `int`: 1.20 € es `120` | Un `double` no guarda exactamente la mayoría de los decimales: `1.10 * 3` da `3.3000000000000003`. Con enteros, las cuentas son exactas: `110 * 3` da `330` |
| Para escribir un importe, se separan los euros y los céntimos: `total / 100` y `total % 100` | Entre enteros, `/` es la división entera y `%`, el resto: `420 / 100` da `4` y `420 % 100`, `20`. Con `printf("%d.%02d €", …)` sale `4.20 €` |
| No se usa `%.2f` | `%.2f` escribe los decimales según el idioma del sistema: en un equipo en español saldría `4,20`, y en otro, `4.20`. Con euros y céntimos por separado, sale siempre igual |
| Lo entregado se escribe en euros (`5.50`) y se pasa a céntimos con `(int) Math.round(euros * 100)` | Es como se maneja el dinero en una caja. `Math.round` redondea al entero más cercano: `0.29 * 100` da `28.999999999999996`, y sin redondear, `(int)` lo dejaría en `28` |
| Los precios y los límites son **constantes** (`static final`) | Si cambia un precio, se cambia en un solo sitio, y en el código se lee `PRECIO_CAFE` en lugar de un `120` suelto |
| Todo va en `main` | Los métodos propios son de la UD3: aquí la lectura validada de un número se escribe cada vez que hace falta |

## 3. Qué se usa de cada unidad

| Pieza | Para qué, en este programa | Repasa |
|---|---|---|
| Paquete y clase | `package cafeteria;` y la clase `Caja`, en `src/cafeteria/Caja.java` | [UD1, apartado 1](../../UD1-fundamentos-de-java/apuntes.md#1-cómo-se-organiza-un-programa-en-java) |
| `javac -d` y `java -cp` | Compilar y ejecutar desde la terminal | [UD1, apartado 2](../../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar) |
| Constantes | Los precios y los límites | [UD1, apartado 3](../../UD1-fundamentos-de-java/apuntes.md#3-tipos-variables-y-constantes) |
| `/`, `%`, `&&`, `+=`, `++` | Euros y céntimos, rangos, acumuladores y contadores | [UD1, apartado 4](../../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones) |
| `parseInt`, `parseDouble`, *casting* | De texto a número; de euros a céntimos; la media con decimales | [UD1, apartado 5](../../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo) |
| `Scanner` y `printf` | Leer del teclado y escribir en columnas | [UD1, apartado 6](../../UD1-fundamentos-de-java/apuntes.md#6-entrada-y-salida-por-consola) |
| `Math.round` | Redondear a céntimos enteros | [UD1, apartado 7](../../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string) |
| `if` y `switch` | Comprobar rangos; las opciones del menú; el nombre y el precio de cada producto | [UD2, apartado 1](../../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch) |
| `do-while` y `while` | El menú (`do-while`); repetir una pregunta hasta que la respuesta sea válida y los productos del pedido (`while (true)`) | [UD2, apartado 2](../../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for) |
| `break` | Salir de una pregunta cuando la respuesta es válida; terminar el pedido al escribir 0 | [UD2, apartado 3](../../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return) |
| `try-catch` | Que el programa no se rompa si se escriben letras | [UD2, apartado 4](../../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch) |
| Casos de prueba | Comprobar el programa con casos normales, límites y erróneos | [UD2, apartado 5](../../UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa) |

---

# Parte 2 · Implementación

Cada paso amplía el mismo archivo, `Caja.java`, y deja un programa que compila y se ejecuta. Intenta cada paso con lo que dicen **Lo que hay que saber** y **Qué hay que hacer**; cuando la salida coincida con la de **Comprueba que…**, compara tu código con la **Solución del paso**. No pases al siguiente hasta que se cumpla.

## Cómo se trabaja con la plantilla

La [plantilla con los pasos](cafeteria-plantilla.zip) es la carpeta `cafeteria`, con esto:

```
cafeteria
├── src
│   └── cafeteria
│       └── Caja.java       vacío: se rellena en el paso 1
└── pasos
    ├── paso1               src/cafeteria/Caja.java tal como queda al final del paso 1
    ├── paso2               … del paso 2
    ├── …
    └── paso6               … del paso 6: el programa terminado
```

- La plantilla se descomprime en `~/dam/prog/`, en el paso 1. `src/cafeteria/Caja.java` ya está en su sitio, vacío.
- `pasos/pasoN/` tiene **`Caja.java` completo, tal como queda al final del paso N**, en la misma estructura que el proyecto (`pasos/pasoN/src/cafeteria/Caja.java`). El desplegable **Solución del paso** de la guía muestra solo la parte que cambia en ese paso, con `…` donde va lo que no cambia; el archivo entero es el de `pasos/pasoN/`. Para compararlo con el propio, se seleccionan los dos archivos en el Explorador de VS Code (`Ctrl` + clic) y, con el botón derecho, **Compare Selected**.
- **El proyecto se recorre en orden: cada paso parte de cómo queda el anterior.** El paso 1 empieza con la plantilla recién descomprimida. Para retomarlo en otro paso (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), se parte del final del paso anterior:
  1. Al incorporarse más tarde, primero se descomprime la plantilla como en el [paso 1](#paso-1--crear-el-proyecto-y-mostrar-la-carta) (punto 1 de «Qué hay que hacer»).
  2. Desde la carpeta del proyecto, se copia `Caja.java` de `pasos/paso(N-1)/src/cafeteria/` a `src/cafeteria/`, en lugar del que había. Por ejemplo, para seguir en el paso 4 se parte del paso 3:

     ```bash
     cd ~/dam/prog/cafeteria
     cp pasos/paso3/src/cafeteria/Caja.java src/cafeteria/
     ```

  3. Desde ahí se hace ese paso y los siguientes, en orden.
- El programa se compila y se ejecuta siempre desde la carpeta `cafeteria`, con `javac -d bin src/cafeteria/*.java` y `java -cp bin cafeteria.Caja`. Los archivos de `pasos/` no se compilan: solo se leen y se copian.
- El paso 7 no cambia el código: prueba el del paso 6.

## Paso 1 · Crear el proyecto y mostrar la carta

**Qué se consigue.** El proyecto, con su paquete y su clase, y un primer programa que escribe la carta con los precios en columnas.

**Lo que hay que saber.**

- La primera línea del archivo es `package cafeteria;`, y la clase se ejecuta con su nombre completo, `cafeteria.Caja`. Repasa [UD1, apartado 1](../../UD1-fundamentos-de-java/apuntes.md#1-cómo-se-organiza-un-programa-en-java) y [apartado 2](../../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar).
- Las constantes van dentro de la clase y fuera de `main`, con `static final`, en mayúsculas: `static final int PRECIO_CAFE = 120;`. Repasa [UD1, apartado 3](../../UD1-fundamentos-de-java/apuntes.md#3-tipos-variables-y-constantes).
- Los euros son `PRECIO_CAFE / 100` y los céntimos, `PRECIO_CAFE % 100`. Repasa [UD1, apartado 4](../../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones).
- Para las columnas, `printf` admite un ancho entre `%` y la letra: `%-16s` escribe un texto en 16 columnas, pegado a la izquierda; `%2d`, un entero en 2 columnas, pegado a la derecha; y `%02d`, un entero con 2 cifras, con un cero delante si hace falta (`5` sale `05`). Repasa [UD1, apartado 6](../../UD1-fundamentos-de-java/apuntes.md#6-entrada-y-salida-por-consola).

**Qué hay que hacer.**

1. En la terminal de Ubuntu, descomprime la plantilla en `~/dam/prog/` y abre VS Code en la carpeta del proyecto:

   ```bash
   mkdir -p ~/dam/prog
   cd ~/dam/prog
   unzip /mnt/c/Users/<tu-usuario>/Downloads/cafeteria-plantilla.zip
   cd ~/dam/prog/cafeteria
   code .
   ```

   `<tu-usuario>` es el nombre de tu usuario de Windows, sin `<` ni `>` (ver **Para descargar**, al principio): `/mnt/c/Users/<tu-usuario>/Downloads` es la carpeta *Descargas* de Windows vista desde Ubuntu.

2. En `src/cafeteria/Caja.java`, que está vacío, escribe `package cafeteria;` y la clase pública `Caja`, con su `main`.
3. Declara una constante por precio, en céntimos: `PRECIO_CAFE` (120), `PRECIO_INFUSION` (110), `PRECIO_TOSTADA` (180) y `PRECIO_ZUMO` (250).
4. En `main`, escribe «Carta» y una línea por producto, con su número, su nombre y su precio en euros.
5. Compila y ejecuta desde la carpeta del proyecto:

   ```bash
   javac -d bin src/cafeteria/*.java
   java -cp bin cafeteria.Caja
   ```

**Comprueba que…** `javac` no muestra nada, en `bin/cafeteria` está `Caja.class` y, al ejecutar, sale:

```
Carta
  1. Café              1.20 €
  2. Infusión          1.10 €
  3. Tostada           1.80 €
  4. Zumo de naranja   2.50 €
```

<details><summary>Solución del paso</summary>

```java
package cafeteria;

/**
 * La caja de una cafetería: muestra la carta, cobra pedidos y lleva
 * las cuentas de la caja hasta que se cierra.
 *
 * Todos los importes se guardan en céntimos, en un int: 1.20 € es 120.
 * Así las cuentas son exactas. Los euros y los céntimos se separan
 * solo para escribirlos: 120 / 100 da 1 y 120 % 100 da 20.
 */
public class Caja {

    // ── La carta: el precio de cada producto, en céntimos ────────────────
    static final int PRECIO_CAFE = 120;
    static final int PRECIO_INFUSION = 110;
    static final int PRECIO_TOSTADA = 180;
    static final int PRECIO_ZUMO = 250;

    public static void main(String[] args) {
        System.out.println("Carta");
        System.out.printf("  1. %-16s %2d.%02d €%n", "Café", PRECIO_CAFE / 100, PRECIO_CAFE % 100);
        System.out.printf("  2. %-16s %2d.%02d €%n", "Infusión", PRECIO_INFUSION / 100, PRECIO_INFUSION % 100);
        System.out.printf("  3. %-16s %2d.%02d €%n", "Tostada", PRECIO_TOSTADA / 100, PRECIO_TOSTADA % 100);
        System.out.printf("  4. %-16s %2d.%02d €%n", "Zumo de naranja", PRECIO_ZUMO / 100, PRECIO_ZUMO % 100);
    }
}
```

</details>

## Paso 2 · El menú que se repite

**Qué se consigue.** El menú de la caja, que vuelve a salir después de cada opción hasta elegir 0, y que no se rompe si se escriben letras.

**Lo que hay que saber.**

- `teclado.nextLine()` lee una línea y `Integer.parseInt` la convierte en `int`; si no es un número, lanza `NumberFormatException`. Repasa [UD1, apartado 5](../../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo) y [apartado 6](../../UD1-fundamentos-de-java/apuntes.md#6-entrada-y-salida-por-consola).
- Con `try-catch`, en el `catch` se da a la opción un valor que no está en el menú: así va al `default`. Repasa [UD2, apartado 4](../../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch).
- Un menú se muestra al menos una vez: por eso es un `do-while`. Repasa [UD2, apartado 2](../../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for).
- El `switch` con flechas (`case 1 -> { … }`) no necesita `break`. Repasa [UD2, apartado 1](../../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch).
- La variable `opcion` se declara **antes** del `do`: si se declarara dentro, el `while (opcion != 0)` no la vería, porque una variable solo existe en el bloque donde se declara ([UD1, apartado 3](../../UD1-fundamentos-de-java/apuntes.md#3-tipos-variables-y-constantes)).

**Qué hay que hacer.**

1. Crea un `Scanner` para leer del teclado.
2. Dentro de un `do-while`, escribe el menú (con una línea en blanco antes) y pide «Opción: ».
3. Convierte lo leído en un número. Si no es un número, la opción vale `-1`.
4. Después de leer, escribe una línea en blanco y, con un `switch`:
   - **1**: la carta del paso 1.
   - **2** y **3**: «Opción en preparación.» (se completan en los pasos siguientes).
   - **0**: «Caja cerrada.».
   - Cualquier otra: «Opción no válida: elige una del menú.».
5. El bucle se repite mientras la opción no sea 0.

**Comprueba que…** escribiendo, en orden, `1`, `2`, `9`, `hola` y `0`, sale:

```
=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 1

Carta
  1. Café              1.20 €
  2. Infusión          1.10 €
  3. Tostada           1.80 €
  4. Zumo de naranja   2.50 €

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Opción en preparación.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 9

Opción no válida: elige una del menú.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: hola

Opción no válida: elige una del menú.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 0

Caja cerrada.
```

<details><summary>Solución del paso</summary>

```java
package cafeteria;

import java.util.Scanner;

…

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        int opcion;
        do {
            System.out.println();
            System.out.println("=== cafeteria ===");
            System.out.println("1. Ver la carta");
            System.out.println("2. Nuevo pedido");
            System.out.println("3. Ver el resumen de la caja");
            System.out.println("0. Cerrar la caja");
            System.out.print("Opción: ");
            try {
                opcion = Integer.parseInt(teclado.nextLine());
            } catch (NumberFormatException e) {
                opcion = -1;   // no es un número: va al default
            }
            System.out.println();

            switch (opcion) {
                case 1 -> {
                    System.out.println("Carta");
                    // … las cuatro líneas de la carta, como en el paso 1
                }
                case 2 -> System.out.println("Opción en preparación.");
                case 3 -> System.out.println("Opción en preparación.");
                case 0 -> System.out.println("Caja cerrada.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
```

</details>

## Paso 3 · Un producto, con la entrada validada

**Qué se consigue.** La opción 2 pide un producto y una cantidad, y no los acepta hasta que son válidos. De momento, el pedido tiene un solo producto.

**Lo que hay que saber.**

- Para repetir una pregunta hasta que la respuesta sea válida se usa lo del programa guiado [Excepciones y pruebas](../../UD2-control-de-flujo-y-excepciones/programas/03-excepciones-y-pruebas.md#paso-3--preguntar-hasta-que-la-nota-valga): un `while (true)` con un `try` dentro. En el `try`, el `parseInt` y un `if` que comprueba el rango: si está dentro, `break` sale del bucle; si no, se escribe el aviso. El mismo aviso va en el `catch` (no es un número). La variable se declara antes del bucle, sin valor: `int producto;`. Repasa [UD2, apartado 3](../../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return) y [apartado 4](../../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch).
- «Entre 0 y 4, los dos incluidos» es `producto >= 0 && producto <= NUM_PRODUCTOS`. Repasa [UD1, apartado 4](../../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones).
- Las pistas del producto y de la cantidad usan las constantes: `printf("Producto (1-%d, 0 para terminar): ", NUM_PRODUCTOS)`. Si cambia el número de productos, el mensaje cambia solo.
- Para que Java deje usar `nombre` y `precio` después del `switch`, dales un valor al declararlos: `String nombre = "";` y `int precio = 0;`.
- La línea del producto: `printf(" %2d x %-16s %2d.%02d €%n", …)`. Con `%2d`, la cantidad ocupa siempre dos columnas, también si es 20.

**Qué hay que hacer.**

1. Añade dos constantes: `NUM_PRODUCTOS` (4) y `CANTIDAD_MAXIMA` (20).
2. En la opción 2, pide «Producto (1-4, 0 para terminar): » hasta que lo escrito sea un número del 0 al 4. Si no lo es (letras, un 6…), escribe «  Escribe un número del 0 al 4.» y vuelve a preguntar.
3. Si el producto es 0, escribe una línea en blanco y «Pedido vacío: no se cobra nada.».
4. Si no, pide «Cantidad (1-20): » de la misma forma, hasta que sea un número del 1 al 20; si no lo es, «  Escribe un número del 1 al 20.».
5. Con un `switch` sobre el producto, guarda su nombre y su precio en dos variables, calcula el importe (cantidad por precio) y escribe la línea del producto: `  3 x Café              3.60 €`.

**Comprueba que…** escribiendo `2`, `6`, `uno`, `1`, `0`, `25` y `3`; después `2` y `0`; y, por último, `0`, sale:

```
=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 6
  Escribe un número del 0 al 4.
Producto (1-4, 0 para terminar): uno
  Escribe un número del 0 al 4.
Producto (1-4, 0 para terminar): 1
Cantidad (1-20): 0
  Escribe un número del 1 al 20.
Cantidad (1-20): 25
  Escribe un número del 1 al 20.
Cantidad (1-20): 3
  3 x Café              3.60 €

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 0

Pedido vacío: no se cobra nada.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 0

Caja cerrada.
```

<details><summary>Solución del paso</summary>

```java
    // ── Los límites de lo que se puede escribir ──────────────────────────
    static final int NUM_PRODUCTOS = 4;
    static final int CANTIDAD_MAXIMA = 20;
…
                case 2 -> {
                    // El producto: un número del 0 al 4; se repite hasta que lo sea
                    int producto;
                    while (true) {
                        System.out.printf("Producto (1-%d, 0 para terminar): ", NUM_PRODUCTOS);
                        try {
                            producto = Integer.parseInt(teclado.nextLine());
                            if (producto >= 0 && producto <= NUM_PRODUCTOS) {
                                break;   // válido: sale del bucle
                            }
                            System.out.printf("  Escribe un número del 0 al %d.%n", NUM_PRODUCTOS);
                        } catch (NumberFormatException e) {
                            System.out.printf("  Escribe un número del 0 al %d.%n", NUM_PRODUCTOS);
                        }
                    }

                    if (producto == 0) {
                        System.out.println();
                        System.out.println("Pedido vacío: no se cobra nada.");
                    } else {
                        // … la cantidad, el nombre y el precio: abajo
                    }
                }
```

Y dentro del `else`, la cantidad, el nombre y el precio, y la línea del producto:

```java
                        // La cantidad: un número del 1 al 20
                        int cantidad;
                        while (true) {
                            System.out.printf("Cantidad (1-%d): ", CANTIDAD_MAXIMA);
                            try {
                                cantidad = Integer.parseInt(teclado.nextLine());
                                if (cantidad >= 1 && cantidad <= CANTIDAD_MAXIMA) {
                                    break;   // válido: sale del bucle
                                }
                                System.out.printf("  Escribe un número del 1 al %d.%n", CANTIDAD_MAXIMA);
                            } catch (NumberFormatException e) {
                                System.out.printf("  Escribe un número del 1 al %d.%n", CANTIDAD_MAXIMA);
                            }
                        }

                        // El nombre y el precio del producto elegido
                        String nombre = "";
                        int precio = 0;
                        switch (producto) {
                            case 1 -> {
                                nombre = "Café";
                                precio = PRECIO_CAFE;
                            }
                            case 2 -> {
                                nombre = "Infusión";
                                precio = PRECIO_INFUSION;
                            }
                            case 3 -> {
                                nombre = "Tostada";
                                precio = PRECIO_TOSTADA;
                            }
                            case 4 -> {
                                nombre = "Zumo de naranja";
                                precio = PRECIO_ZUMO;
                            }
                        }

                        int importe = cantidad * precio;
                        System.out.printf(" %2d x %-16s %2d.%02d €%n", cantidad, nombre, importe / 100, importe % 100);
```

</details>

## Paso 4 · Un pedido con varios productos

**Qué se consigue.** El pedido admite varios productos, uno detrás de otro, hasta escribir 0, y al final muestra el total.

**Lo que hay que saber.**

- El bucle del pedido es otro `while (true)`, que termina con un `break` en cuanto el producto es 0. Así, después del `if (producto == 0) { break; }`, el resto del bucle ya sabe que hay un producto. Cada `break` sale solo del bucle más cercano: el de la lectura del producto, de su `while (true)`; el del `if (producto == 0)`, del bucle del pedido. Repasa [UD2, apartado 3](../../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return).
- El acumulador se declara **fuera** del bucle (si no, volvería a 0 en cada vuelta) y crece dentro con `total += importe;`. Repasa [UD2, apartado 2](../../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for).
- El `if (producto == 0)` del paso 3 ya no hace falta para el pedido vacío: un pedido sin productos es uno cuyo total es 0.

**Qué hay que hacer.**

1. Al empezar la opción 2, declara un **acumulador** `total`, a 0: los céntimos del pedido.
2. Mete la lectura del producto, la de la cantidad y la línea del producto en un bucle que se repite hasta que el producto sea 0.
3. Cada importe se suma al total.
4. Al salir del bucle, escribe una línea en blanco y, si el total es 0, «Pedido vacío: no se cobra nada.»; si no, «Total del pedido: » con el total en euros.

**Comprueba que…** escribiendo `2`; `1` y `2`; `3` y `1`; `4` y `1`; `0`; después `2` y `0`; y `0`, sale:

```
=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 1
Cantidad (1-20): 2
  2 x Café              2.40 €
Producto (1-4, 0 para terminar): 3
Cantidad (1-20): 1
  1 x Tostada           1.80 €
Producto (1-4, 0 para terminar): 4
Cantidad (1-20): 1
  1 x Zumo de naranja   2.50 €
Producto (1-4, 0 para terminar): 0

Total del pedido: 6.70 €

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 0

Pedido vacío: no se cobra nada.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 0

Caja cerrada.
```

<details><summary>Solución del paso</summary>

```java
                case 2 -> {
                    int total = 0;      // acumulador: céntimos del pedido

                    while (true) {
                        // El producto: un número del 0 al 4; se repite hasta que lo sea
                        int producto;
                        // … la lectura del producto, como en el paso 3

                        if (producto == 0) {
                            break;   // 0: el pedido está completo
                        }

                        // La cantidad: un número del 1 al 20
                        // … la lectura de la cantidad y el switch del nombre y el precio, como en el paso 3

                        int importe = cantidad * precio;
                        total += importe;
                        System.out.printf(" %2d x %-16s %2d.%02d €%n", cantidad, nombre, importe / 100, importe % 100);
                    }

                    System.out.println();
                    if (total == 0) {
                        System.out.println("Pedido vacío: no se cobra nada.");
                    } else {
                        System.out.printf("Total del pedido: %d.%02d €%n", total / 100, total % 100);
                    }
                }
```

</details>

## Paso 5 · Cobrar el pedido

**Qué se consigue.** Si el pedido no está vacío, el programa pide lo entregado, calcula el cambio y numera el pedido.

**Lo que hay que saber.**

- `Double.parseDouble` convierte el texto en `double` y lanza `NumberFormatException` si no es un número; `5,50`, con coma, no lo es. Repasa [UD1, apartado 5](../../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo).
- De euros a céntimos: `(int) Math.round(euros * 100)`. `Math.round` devuelve un `long`, y `(int)` lo convierte en `int`. Repasa [UD1, apartado 5](../../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo) y [apartado 7](../../UD1-fundamentos-de-java/apuntes.md#7-métodos-que-ya-vienen-hechos-math-y-string).
- Las tres comprobaciones van en un `if` / `else if` / `else`: el `else` final es el de la respuesta válida, y en él va el `break`. Repasa [UD2, apartado 1](../../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch).
- `pedidos` se declara al principio de `main`, fuera del menú: si se declarara en la opción 2, volvería a 0 en cada pedido.

**Qué hay que hacer.**

1. Añade la constante `ENTREGADO_MAXIMO`, 200 € en céntimos (20000).
2. Al principio de `main`, declara el **contador** `pedidos`, a 0: los pedidos cobrados.
3. Después del total, pide «Entregado (€): » hasta que sea válido:
   - Si no es un número: «  Escribe un importe con punto decimal: 5 o 5.50.».
   - Si no llega al total: «  Falta dinero: el total es 4.20 €.» (con el total del pedido).
   - Si pasa de 200 €: «  Escribe un importe de 200 € como mucho.».
4. Escribe el cambio, «Cambio: 0.80 €», suma 1 a `pedidos` y escribe «Pedido nº 1 cobrado.» (con el número que toque).

**Comprueba que…** escribiendo `2`; `1` y `2`; `3` y `1`; `0`; lo entregado: `4`, `5,50` y `5.5`; después `2`; `4` y `2`; `0`; lo entregado: `250` y `5`; y `0`, sale:

```
=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 1
Cantidad (1-20): 2
  2 x Café              2.40 €
Producto (1-4, 0 para terminar): 3
Cantidad (1-20): 1
  1 x Tostada           1.80 €
Producto (1-4, 0 para terminar): 0

Total del pedido: 4.20 €
Entregado (€): 4
  Falta dinero: el total es 4.20 €.
Entregado (€): 5,50
  Escribe un importe con punto decimal: 5 o 5.50.
Entregado (€): 5.5
Cambio: 1.30 €
Pedido nº 1 cobrado.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 4
Cantidad (1-20): 2
  2 x Zumo de naranja   5.00 €
Producto (1-4, 0 para terminar): 0

Total del pedido: 5.00 €
Entregado (€): 250
  Escribe un importe de 200 € como mucho.
Entregado (€): 5
Cambio: 0.00 €
Pedido nº 2 cobrado.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 0

Caja cerrada.
```

<details><summary>Solución del paso</summary>

```java
    static final int ENTREGADO_MAXIMO = 20000;   // 200 €, en céntimos
…
    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // ── Las cuentas de la caja ───────────────────────────────────────
        int pedidos = 0;             // contador: pedidos cobrados
        …
                    } else {
                        System.out.printf("Total del pedido: %d.%02d €%n", total / 100, total % 100);

                        // Lo entregado: un importe en euros, entre el total y 200 €
                        int entregado;
                        while (true) {
                            System.out.print("Entregado (€): ");
                            try {
                                double euros = Double.parseDouble(teclado.nextLine());
                                entregado = (int) Math.round(euros * 100);   // de euros a céntimos
                                if (entregado < total) {
                                    System.out.printf("  Falta dinero: el total es %d.%02d €.%n", total / 100, total % 100);
                                } else if (entregado > ENTREGADO_MAXIMO) {
                                    System.out.printf("  Escribe un importe de %d € como mucho.%n", ENTREGADO_MAXIMO / 100);
                                } else {
                                    break;   // válido: sale del bucle
                                }
                            } catch (NumberFormatException e) {
                                System.out.println("  Escribe un importe con punto decimal: 5 o 5.50.");
                            }
                        }

                        int cambio = entregado - total;
                        System.out.printf("Cambio: %d.%02d €%n", cambio / 100, cambio % 100);

                        // Las cuentas de la caja
                        pedidos++;
                        System.out.printf("Pedido nº %d cobrado.%n", pedidos);
                    }
```

</details>

## Paso 6 · El resumen de la caja

**Qué se consigue.** La opción 3 muestra las cuentas de la caja, y al cerrar se dice lo recaudado.

**Lo que hay que saber.**

- El máximo: `if (total > pedidoMayor) { pedidoMayor = total; }`. Como ningún pedido vale 0, empezar en 0 sirve.
- El mínimo no puede empezar en 0, porque ningún pedido sería menor: el primer pedido es, de momento, el menor. `if (pedidos == 1 || total < pedidoMenor) { pedidoMenor = total; }`, después de sumar 1 a `pedidos`. Repasa [UD1, apartado 4](../../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones).
- La media es `recaudado / pedidos`, pero entre dos `int` la división es entera y corta los decimales: `1001 / 2` da `500`. Para redondear al céntimo más cercano, `(double) recaudado / pedidos` da `500.5`, y `(int) Math.round(…)` lo deja en `501` (5.01 €). Repasa [UD1, apartado 5](../../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo).
- Si no hay pedidos, la media dividiría entre 0: por eso el `if (pedidos == 0)` va antes.
- Para alinear las cifras: `printf("  Pedidos cobrados:   %4d%n", pedidos)` y `printf("  Recaudado:          %4d.%02d €%n", …)`.

**Qué hay que hacer.**

1. Al principio de `main`, junto a `pedidos`, declara:
   - `productosVendidos` y `recaudado`: dos **acumuladores**.
   - `pedidoMayor` y `pedidoMenor`: el **máximo** y el **mínimo** de los pedidos.
2. En la opción 2, declara junto a `total` el acumulador `unidades` (las unidades del pedido) y súmale cada cantidad.
3. Al cobrar un pedido, actualiza las cuentas: súmalo a `recaudado`, sus unidades a `productosVendidos`, y comprueba si es el mayor o el menor hasta ahora.
4. En la opción 3, si no hay pedidos, «Aún no hay pedidos cobrados.»; si los hay, el resumen: pedidos cobrados, productos vendidos, recaudado, pedido medio, mayor y menor, en columnas.
5. En la opción 0: «Caja cerrada. Pedidos cobrados: 3. Recaudado: 11.50 €.» (con los números que toquen).

**Comprueba que…** escribiendo `3`; `2`, con `1` y `2`, `3` y `1`, `0` y `5`; `2`, con `4` y `2`, `2` y `1`, `0` y `10`; `2`, con `1` y `1`, `0` y `1.20`; `3`; y `0`, sale:

```
=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 3

Aún no hay pedidos cobrados.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 1
Cantidad (1-20): 2
  2 x Café              2.40 €
Producto (1-4, 0 para terminar): 3
Cantidad (1-20): 1
  1 x Tostada           1.80 €
Producto (1-4, 0 para terminar): 0

Total del pedido: 4.20 €
Entregado (€): 5
Cambio: 0.80 €
Pedido nº 1 cobrado.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 4
Cantidad (1-20): 2
  2 x Zumo de naranja   5.00 €
Producto (1-4, 0 para terminar): 2
Cantidad (1-20): 1
  1 x Infusión          1.10 €
Producto (1-4, 0 para terminar): 0

Total del pedido: 6.10 €
Entregado (€): 10
Cambio: 3.90 €
Pedido nº 2 cobrado.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 2

Producto (1-4, 0 para terminar): 1
Cantidad (1-20): 1
  1 x Café              1.20 €
Producto (1-4, 0 para terminar): 0

Total del pedido: 1.20 €
Entregado (€): 1.20
Cambio: 0.00 €
Pedido nº 3 cobrado.

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 3

Resumen de la caja
  Pedidos cobrados:      3
  Productos vendidos:    7
  Recaudado:            11.50 €
  Pedido medio:          3.83 €
  Pedido mayor:          6.10 €
  Pedido menor:          1.20 €

=== cafeteria ===
1. Ver la carta
2. Nuevo pedido
3. Ver el resumen de la caja
0. Cerrar la caja
Opción: 0

Caja cerrada. Pedidos cobrados: 3. Recaudado: 11.50 €.
```

<details><summary>Solución del paso</summary>

```java
        // ── Las cuentas de la caja ───────────────────────────────────────
        int pedidos = 0;             // contador: pedidos cobrados
        int productosVendidos = 0;   // acumulador: unidades de todos los pedidos
        int recaudado = 0;           // acumulador: céntimos cobrados
        int pedidoMayor = 0;         // máximo: el pedido más caro
        int pedidoMenor = 0;         // mínimo: el pedido más barato
        …
                case 2 -> {
                    int total = 0;      // acumulador: céntimos del pedido
                    int unidades = 0;   // acumulador: unidades del pedido
                    …
                        total += importe;
                        unidades += cantidad;
                    …
                        // Las cuentas de la caja
                        pedidos++;
                        recaudado += total;
                        productosVendidos += unidades;
                        if (total > pedidoMayor) {
                            pedidoMayor = total;
                        }
                        if (pedidos == 1 || total < pedidoMenor) {
                            pedidoMenor = total;   // el primero es, de momento, el menor
                        }
                        System.out.printf("Pedido nº %d cobrado.%n", pedidos);
                    }
                }
                case 3 -> {
                    if (pedidos == 0) {
                        System.out.println("Aún no hay pedidos cobrados.");
                    } else {
                        // (double) evita la división entera; Math.round deja céntimos enteros
                        int pedidoMedio = (int) Math.round((double) recaudado / pedidos);
                        System.out.println("Resumen de la caja");
                        System.out.printf("  Pedidos cobrados:   %4d%n", pedidos);
                        System.out.printf("  Productos vendidos: %4d%n", productosVendidos);
                        System.out.printf("  Recaudado:          %4d.%02d €%n", recaudado / 100, recaudado % 100);
                        System.out.printf("  Pedido medio:       %4d.%02d €%n", pedidoMedio / 100, pedidoMedio % 100);
                        System.out.printf("  Pedido mayor:       %4d.%02d €%n", pedidoMayor / 100, pedidoMayor % 100);
                        System.out.printf("  Pedido menor:       %4d.%02d €%n", pedidoMenor / 100, pedidoMenor % 100);
                    }
                }
                case 0 -> System.out.printf("Caja cerrada. Pedidos cobrados: %d. Recaudado: %d.%02d €.%n",
                        pedidos, recaudado / 100, recaudado % 100);
```

</details>

## Paso 7 · Probar el programa

**Qué se consigue.** El programa terminado, comprobado con una tabla de casos de prueba normales, límites y erróneos.

**Lo que hay que saber.**

- Un programa se prueba con **casos de prueba**: una entrada preparada y la salida que se espera. Hay que probar los casos **normales**, los **límites** (el primero, el último, el vacío) y los **erróneos** (letras donde va un número, un número fuera de rango). Repasa [UD2, apartado 5](../../UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa).
- Al programa se le puede dar todo lo que se escribiría, de una vez, con la orden `printf` de la terminal (no es el `printf` de Java, aunque se llame igual) y una tubería (`|`): `printf` escribe el texto, `\n` es cada **Intro**, y `|` se lo pasa a `java` como si se tecleara.

**Qué hay que hacer.**

**7.1 · Los casos de prueba.** Ejecuta el programa terminado, haz los casos en orden, sin cerrarlo, y apunta en la última columna lo que sale. Si coincide con lo esperado, basta con «Igual».

| Nº | Tipo | Entrada | Salida esperada | Salida obtenida |
|---|---|---|---|---|
| 1 | Límite: vacío | `3` | «Aún no hay pedidos cobrados.» | |
| 2 | Erróneo: opción | `7` y después `hola` | Las dos veces, «Opción no válida: elige una del menú.» y el menú otra vez | |
| 3 | Normal | `1` | La carta: Café 1.20 €, Infusión 1.10 €, Tostada 1.80 €, Zumo de naranja 2.50 €, con los precios alineados | |
| 4 | Límite: pedido vacío | `2` y el producto `0` | «Pedido vacío: no se cobra nada.» | |
| 5 | Erróneo: producto | `2`, el producto `5` y después `uno` | Las dos veces, «Escribe un número del 0 al 4.» y vuelve a preguntar el producto | |
| 6 | Límite: cantidad | El producto `1` y las cantidades `0`, `21` y `20` | Con el `0` y el `21`, «Escribe un número del 1 al 20.»; con el `20`, la línea « 20 x Café             24.00 €» | |
| 7 | Normal | El producto `3`, la cantidad `1` y el producto `0` | «  1 x Tostada           1.80 €» y «Total del pedido: 25.80 €» | |
| 8 | Erróneo: entregado | Lo entregado: `20`, `30,00` y `300` | «Falta dinero: el total es 25.80 €.», «Escribe un importe con punto decimal: 5 o 5.50.» y «Escribe un importe de 200 € como mucho.» | |
| 9 | Límite: justo | Lo entregado: `25.80` | «Cambio: 0.00 €» y «Pedido nº 1 cobrado.» | |
| 10 | Normal | `2`, el producto `2`, la cantidad `3`, el producto `0` y lo entregado, `5` | «  3 x Infusión          3.30 €», «Total del pedido: 3.30 €», «Cambio: 1.70 €» y «Pedido nº 2 cobrado.» | |
| 11 | Normal | `3` | Pedidos cobrados 2; productos vendidos 24; recaudado 29.10 €; pedido medio 14.55 €; mayor 25.80 €; menor 3.30 € | |
| 12 | Salir | `0` | «Caja cerrada. Pedidos cobrados: 2. Recaudado: 29.10 €.» y el programa termina | |

**7.2 · Probar sin teclear.** Con `printf` y la tubería se repite una prueba larga en un segundo. Los doce casos de 7.1, de una vez:

```bash
printf '3\n7\nhola\n1\n2\n0\n2\n5\nuno\n1\n0\n21\n20\n3\n1\n0\n20\n30,00\n300\n25.80\n2\n2\n3\n0\n5\n3\n0\n' | java -cp bin cafeteria.Caja
```

Lo escrito no aparece en la pantalla, porque no se teclea: detrás de cada `:` sigue directamente lo siguiente que escribe el programa. Para ver solo algunas líneas, se añade `grep`; por ejemplo, las del cobro:

```bash
printf '3\n7\nhola\n1\n2\n0\n2\n5\nuno\n1\n0\n21\n20\n3\n1\n0\n20\n30,00\n300\n25.80\n2\n2\n3\n0\n5\n3\n0\n' | java -cp bin cafeteria.Caja | grep -E "Cambio|Pedido nº"
```

`grep -E` muestra solo las líneas que contienen «Cambio» o («|») «Pedido nº». Tienen que salir estas cuatro (delante de «Cambio» queda la pregunta de lo entregado, porque la respuesta no se ve):

```
Entregado (€): Cambio: 0.00 €
Pedido nº 1 cobrado.
Entregado (€): Cambio: 1.70 €
Pedido nº 2 cobrado.
```

**Comprueba que…** los doce casos de 7.1 dan la salida esperada y la segunda orden de 7.2 muestra esas cuatro líneas.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `javac: command not found` o `java: command not found` | Falta el JDK (*Java Development Kit*, el kit de desarrollo de Java): `sudo apt install openjdk-21-jdk` |
| `error: class Caja is public, should be declared in a file named Caja.java` | El archivo no se llama como la clase. Cámbiale el nombre en el Explorador de VS Code (clic derecho → *Rename*) |
| `error: cannot find symbol` | Un nombre mal escrito (Java distingue mayúsculas de minúsculas: `precio_cafe` no es `PRECIO_CAFE`) o una variable que se usa fuera del bloque donde se declaró. El mensaje dice la línea y el nombre |
| `error: variable cantidad might not have been initialized` | El `break` de la lectura tiene que ir dentro del `try`, después de `cantidad = Integer.parseInt(…)`: así solo se sale del bucle cuando ya tiene valor |
| `error: variable nombre might not have been initialized` | Java no sabe si el `switch` le ha dado valor. Dale uno al declararla: `String nombre = "";` |
| `Error: Could not find or load main class cafeteria.Caja` | Se ha ejecutado desde otra carpeta, o sin compilar antes. Comprueba que estás en `~/dam/prog/cafeteria` (`pwd`) y que existe `bin/cafeteria/Caja.class` |
| Los cambios del código no se notan al ejecutar | Falta volver a compilar: `javac -d bin src/cafeteria/*.java` |
| El programa termina con `NumberFormatException` al escribir letras | Esa lectura no está dentro de un `try-catch` |
| Al escribir `0` en el producto, el programa sigue pidiendo productos sin fin, o no termina nunca el menú | Falta el `break` del `if (producto == 0)`, o la condición del `do-while` del menú no es `opcion != 0` |
| El pedido menor sale `0.00 €` | El mínimo empieza en 0 y ningún pedido es menor: el primer pedido tiene que ser el menor (paso 6) |
| Las tildes o el `€` salen mal | La terminal no está en UTF-8 (*Unicode Transformation Format*, la codificación de caracteres que incluye las tildes). En la terminal de Ubuntu, y en la de VS Code conectada a WSL (*Windows Subsystem for Linux*), se ven bien |
| `unzip: cannot find or open …/Downloads/cafeteria-plantilla.zip` | `<tu-usuario>` no es el nombre de tu carpeta de `C:\Users`, o el zip no está en *Descargas*. Con `ls /mnt/c/Users/` se ven los usuarios de Windows |

---

## Lista final de comprobaciones

Son los doce casos de prueba del [paso 7](#paso-7--probar-el-programa), hechos en orden y sin cerrar el programa, con el programa terminado:

| Nº | Comprobación | Hecho |
|---|---|---|
| 1 | Con `3` y sin pedidos, sale «Aún no hay pedidos cobrados.» |  |
| 2 | Con `7` y con `hola`, sale «Opción no válida: elige una del menú.» y el menú otra vez |  |
| 3 | Con `1`, sale la carta con los cuatro precios alineados |  |
| 4 | Con `2` y el producto `0`, sale «Pedido vacío: no se cobra nada.» |  |
| 5 | Con el producto `5` y con `uno`, sale «Escribe un número del 0 al 4.» y vuelve a preguntar |  |
| 6 | Con las cantidades `0` y `21`, sale «Escribe un número del 1 al 20.»; con `20` de café, « 20 x Café             24.00 €» |  |
| 7 | Con una tostada más y el producto `0`, sale «Total del pedido: 25.80 €» |  |
| 8 | Con lo entregado `20`, `30,00` y `300`, salen los tres avisos del caso 8 |  |
| 9 | Con `25.80` entregado, sale «Cambio: 0.00 €» y «Pedido nº 1 cobrado.» |  |
| 10 | Con 3 infusiones y `5` entregado, sale «Cambio: 1.70 €» y «Pedido nº 2 cobrado.» |  |
| 11 | Con `3`, el resumen da 2 pedidos, 24 productos, 29.10 € recaudados, 14.55 € de media, 25.80 € el mayor y 3.30 € el menor |  |
| 12 | Con `0`, sale «Caja cerrada. Pedidos cobrados: 2. Recaudado: 29.10 €.» y el programa termina |  |

---

## Calificación

No se entrega ningún archivo: el proyecto se califica en el ordenador de cada estudiante, al terminarlo.

- **Qué se comprueba:** el programa terminado, en `~/dam/prog/cafeteria`: se compila, se ejecuta y se hacen los doce casos de la [lista final](#lista-final-de-comprobaciones) (la mitad de la nota de la A1).
- **Cuándo:** en la semana 6 del [plan](../../README.md#plan-semanal).
- **Preguntas:** después, se responden por escrito 4 preguntas sobre el diseño del programa (la otra mitad de la nota). Tratan de los importes en céntimos, el menú y la entrada validada, los contadores y acumuladores del resumen, y los casos de prueba.
