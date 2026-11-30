# PROG · Repaso · simulacro del P1

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Un acierto suma 1, un fallo resta 0,5 y una pregunta en blanco es 0.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada par bien unido vale 0,25.
- Una pregunta nunca baja de 0.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.
- Para practicar más, el [banco de preguntas](banco-preguntas.md), con sus [soluciones](banco-preguntas-solucion.md).

---

## UD1 · Fundamentos de Java

**1.** El bytecode (`.class`) depende del sistema operativo: un `.class` compilado en Linux no se ejecuta en Windows.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El bytecode no depende del sistema operativo: lo ejecuta la JVM (máquina virtual de Java), y por eso el mismo `.class` funciona en Windows, Linux y macOS. ([UD1, apartado 2](../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar))

**2.** `package dam;` tiene que ser la primera instrucción del archivo, antes de cualquier `import`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La línea `package` va la primera; desde ella, el nombre completo de la clase lleva el paquete delante: `dam.Principal`. ([UD1, apartado 1](../UD1-fundamentos-de-java/apuntes.md#1-cómo-se-organiza-un-programa-en-java))

**3.** Con `java -cp bin dam.Principal`, Java busca la clase en `bin/dam/Principal.class`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `-cp bin` dice dónde buscar las clases, y el nombre completo `dam.Principal` se convierte en la ruta `dam/Principal.class` dentro de `bin`. ([UD1, apartado 2](../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar))

**4.** Los `.java` tienen que estar obligatoriamente en el árbol del paquete (`src/dam/`): si no, `javac` no los compila.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Lo obligatorio es que los `.class` estén en el árbol del paquete. Los `.java` en el mismo árbol son una convención: `javac` compila los archivos que se le pasan estén donde estén. ([UD1, «Paquetes, carpetas y compilación»](../UD1-fundamentos-de-java/apuntes.md#paquetes-carpetas-y-compilación))

**5.** `2nota` es un identificador válido en Java.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Un identificador puede tener dígitos, pero no puede empezar por un dígito. `nota2` sí es válido. ([UD1, «Identificadores»](../UD1-fundamentos-de-java/apuntes.md#identificadores))

**6.** Entre enteros, `7 / 2` da `3` y `7 % 2` da `1`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Entre enteros, `/` es la división entera (el cociente sin decimales) y `%`, el resto. ([UD1, apartado 4](../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones))

**7.** `"Tienes " + 20 + 1` da `"Tienes 21"`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se calcula de izquierda a derecha: en cuanto hay un `String`, lo que viene después se une como texto. Da `"Tienes 201"`. ([UD1, apartado 4](../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones))

**8.** `20 + 1 + " años"` da `"21 años"`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Se calcula de izquierda a derecha: `20 + 1` son dos números y da `21`; después llega el `String`, y `21` se une como texto. ([UD1, apartado 4](../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones))

**9.** Con `int x = 4;`, después de `x *= 2 + 3;`, `x` vale `11`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Las asignaciones van las últimas: `x *= 2 + 3` es `x = x * (2 + 3)`, y `x` vale `20`. ([UD1, «Precedencia de los operadores»](../UD1-fundamentos-de-java/apuntes.md#precedencia-de-los-operadores))

**10.** `(int) 7.9` da `8`, porque el *casting* redondea.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El *casting* de `double` a `int` quita los decimales y puede perder información: `(int) 7.9` da `7`. Para redondear está `Math.round`. ([UD1, apartado 5](../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo))

**11.** `%.2f` redondea a dos decimales al escribir, pero no cambia el valor de la variable.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La precisión solo afecta a cómo se escribe el número; la variable sigue con todos sus decimales. ([UD1, «Salida con formato: anchos y alineación»](../UD1-fundamentos-de-java/apuntes.md#salida-con-formato-anchos-y-alineación))

**12.** Une cada forma de leer o convertir con lo que hace.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `teclado.nextLine()` | a | Devuelve solo el siguiente *token*, hasta el primer espacio, tabulador o Intro |
| 2 | `teclado.next()` | b | Convierte un `String` en `int`; si no es un número, lanza `NumberFormatException` |
| 3 | `teclado.nextInt()` | c | Devuelve la línea entera como `String`, con sus espacios |
| 4 | `Integer.parseInt(texto)` | d | Escribe el texto y salta de línea |
|  |  | e | Lee el siguiente *token* como `int`; si no es un entero, lanza `InputMismatchException` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `nextLine` lee hasta Intro y `next`, hasta un espacio; `nextInt` lee un número y `Integer.parseInt` convierte un texto ya leído. La d es `System.out.println`, que escribe, no lee. ([UD1, «Leer números con `Scanner`»](../UD1-fundamentos-de-java/apuntes.md#leer-números-con-scanner))

**13.** Une cada especificador de `printf` con lo que escribe.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `%d` | a | Un decimal con dos cifras, en 8 caracteres, pegado a la derecha |
| 2 | `%-12s` | b | Un salto de línea |
| 3 | `%8.2f` | c | Un entero |
| 4 | `%%` | d | El signo `%` |
|  |  | e | Un texto en 12 caracteres, pegado a la izquierda |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* El número entre `%` y la letra es el ancho; con el *flag* `-`, el dato queda pegado a la izquierda; `.2` es la precisión. La b es `%n`. ([UD1, «Salida con formato: anchos y alineación»](../UD1-fundamentos-de-java/apuntes.md#salida-con-formato-anchos-y-alineación))

## UD2 · Control de flujo y excepciones

**14.** En un `switch` con flechas, si el valor no coincide con ningún `case`, se ejecuta el `default`: si los casos van de `case 1 ->` a `case 7 ->`, uno por día de la semana, y el `default` es `default -> System.out.println("Día no válido.");`, con el día `9` sale `Día no válido.`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `default` recoge cualquier valor que no tenga su `case`; en `piscina`, avisa y termina con `return;`. ([UD2, apartado 1](../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch))

**15.** Un `switch` con flechas (`case 1 ->`) necesita un `break` en cada caso.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con flechas, cada caso ejecuta solo lo suyo y nunca sigue con el siguiente: no hace falta `break`. ([UD2, apartado 1](../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch))

**16.** `0 <= edad <= 120` compila y comprueba que la edad está entre 0 y 120.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Escrito como en matemáticas no compila. El intervalo se escribe con `&&` y repitiendo la variable: `edad >= 0 && edad <= 120`. ([UD2, «Condiciones compuestas»](../UD2-control-de-flujo-y-excepciones/apuntes.md#condiciones-compuestas))

**17.** En un `if-else if` encadenado se ejecutan los bloques de todas las condiciones que se cumplen.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se ejecuta solo el bloque de la primera condición que se cumple, y las demás ya no se miran. Por eso el orden importa. ([UD2, «Condiciones compuestas»](../UD2-control-de-flujo-y-excepciones/apuntes.md#condiciones-compuestas))

**18.** Un `do-while` se ejecuta al menos una vez.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Comprueba la condición después de cada vuelta: la primera se hace siempre. Por eso un menú suele ser un `do-while`. ([UD2, apartado 2](../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for))

**19.** Un acumulador que multiplica, como en un factorial, empieza en 0.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Empieza en 1: empezando en 0, el producto sería siempre 0. ([UD2, «Contadores, acumuladores y centinela»](../UD2-control-de-flujo-y-excepciones/apuntes.md#contadores-acumuladores-y-centinela))

**20.** `continue` termina el bucle en ese momento.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `continue` salta a la siguiente vuelta sin ejecutar lo que queda de la actual; el que termina el bucle es `break`. ([UD2, apartado 3](../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return))

**21.** `Double.parseDouble("7,5")` lanza `NumberFormatException`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `Double.parseDouble` solo admite el punto decimal: `"7.5"`. Con coma, el texto no es un número para Java. ([UD2, «Leer un número hasta que sea válido»](../UD2-control-de-flujo-y-excepciones/apuntes.md#leer-un-número-hasta-que-sea-válido))

**22.** `IOException` es una excepción comprobada: si no se trata, el programa no compila.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Java obliga a tratar las excepciones comprobadas, como `IOException`; sin `try-catch`, no compila. ([UD2, apartado 4](../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch))

**23.** Después de corregir un *bug*, basta con repetir el caso de prueba que fallaba.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Cada corrección cambia el código y puede traer errores nuevos: se repiten todos los casos, no solo el que fallaba. ([UD2, apartado 5](../UD2-control-de-flujo-y-excepciones/apuntes.md#5-probar-un-programa))

**24.** Une cada bucle o elemento con su descripción.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `while` | a | Recorrer un número conocido de veces |
| 2 | `do-while` | b | Comprueba la condición antes y puede no ejecutarse nunca |
| 3 | `for` | c | Un valor que no puede ser un dato, avisa del final y no se cuenta |
| 4 | Centinela | d | Pasa a la siguiente vuelta sin terminar la actual |
|  |  | e | Comprueba la condición después: lo típico para un menú |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* `while` y `for` comprueban antes (mínimo 0 vueltas) y `do-while`, después (mínimo 1). La d es `continue`, que es un salto, no un bucle. ([UD2, apartado 2](../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for))

**25.** Une cada excepción con cuándo aparece.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `NumberFormatException` | a | Se lee con `nextInt()` algo que no es un entero |
| 2 | `ArrayIndexOutOfBoundsException` | b | Se divide entre 0 con enteros |
| 3 | `InputMismatchException` | c | Se convierte con `parseInt` un texto que no es un número |
| 4 | `ArithmeticException` | d | Falla la lectura de un archivo |
|  |  | e | Se usa una posición fuera del array |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `parseInt` lanza `NumberFormatException` y `nextInt`, `InputMismatchException`. Dividir entre 0 con enteros lanza `ArithmeticException`. La d es `IOException`. ([UD2, apartado 4](../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch))
