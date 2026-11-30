# PROG · Cuestionario C2 · soluciones

Las salidas son las reales: las que da Java al compilar y ejecutar cada cambio sobre el proyecto terminado de cada programa, con la entrada que da la pregunta.

## Cuestiones sobre los programas

### Decidir con `if` y `switch`

**1.** Ejecuta el programa con cada una de estas entradas:

```bash
printf '65\n2\ns\n' | java -cp bin seleccion.Piscina
printf '2\n4\ns\n' | java -cp bin seleccion.Piscina
printf '120\n7\nS\n' | java -cp bin seleccion.Piscina
printf '121\n' | java -cp bin seleccion.Piscina
```

Copia lo que sale con cada una. ¿Por qué solo la primera tiene descuento? ¿Por qué la última no pregunta el día?

**Respuesta.**

```
Edad: Mayor de edad
Tarifa sénior: 2 €
Día (1 = lunes, 7 = domingo): Día: martes
¿Socio? (s/n): Descuento de socio: 1 €
Total: 1 €
```

```
Edad: Menor de edad
Tarifa gratuita: 0 €
Día (1 = lunes, 7 = domingo): Día: jueves
¿Socio? (s/n): Total: 0 €
```

```
Edad: Mayor de edad
Tarifa sénior: 2 €
Día (1 = lunes, 7 = domingo): Día: domingo
¿Socio? (s/n): Total: 2 €
```

```
Edad: Edad no válida.
```

El descuento necesita las tres condiciones a la vez (`&&`): ser socio, que la entrada cueste algo y que no sea fin de semana. La primera las cumple todas. La segunda es socia y es jueves, pero la entrada es gratuita (`precio > 0` es falso). La tercera es socia (la `S` mayúscula también vale, por el `||`), pero es domingo. Con `121`, `edadValida` es falso, porque `121 <= 120` no se cumple: el `if (!edadValida)` avisa y `return;` termina el `main` antes de preguntar el día ([apuntes, «Condiciones compuestas»](../UD2-control-de-flujo-y-excepciones/apuntes.md#condiciones-compuestas) y [apartado 3](../UD2-control-de-flujo-y-excepciones/apuntes.md#3-saltar-break-continue-y-return)).

**2.** En la tarifa, cambia de orden los dos `else if`, para que el de `edad < 65` vaya antes que el de `edad < 18`:

```java
        if (edad < 3) {
            precio = 0;
            System.out.println("Tarifa gratuita: 0 €");
        } else if (edad < 65) {
            precio = 5;
            System.out.println("Tarifa general: 5 €");
        } else if (edad < 18) {
            precio = 3;
            System.out.println("Tarifa infantil: 3 €");
        } else {
```

Ejecuta con `printf '10\n3\nn\n' | java -cp bin seleccion.Piscina` y copia lo que sale. ¿Por qué no sale la tarifa infantil? ¿Con qué edad saldría ahora?

**Respuesta.**

```
Edad: Menor de edad
Tarifa general: 5 €
Día (1 = lunes, 7 = domingo): Día: miércoles
¿Socio? (s/n): Total: 5 €
```

En un `if-else if` encadenado se ejecuta solo el bloque de la **primera** condición que se cumple. Con 10 años, `edad < 3` es falsa y `edad < 65` es verdadera: tarifa general, y las demás ya no se miran. Ahora la tarifa infantil no sale con **ninguna** edad: para llegar a `edad < 18`, la edad tendría que ser de 65 o más, y entonces no es menor que 18. Por eso el orden importa ([apuntes, «Condiciones compuestas»](../UD2-control-de-flujo-y-excepciones/apuntes.md#condiciones-compuestas)).

**3.** Cambia la condición del descuento:

```java
        if (socio && precio > 0 && !finDeSemana) {
```

por esta, con `||` en lugar de `&&`:

```java
        if (socio || precio > 0 || !finDeSemana) {
```

Ejecuta con estas dos entradas y copia lo que sale con cada una:

```bash
printf '20\n6\nn\n' | java -cp bin seleccion.Piscina
printf '2\n6\nn\n' | java -cp bin seleccion.Piscina
```

¿Por qué la primera tiene descuento, si no es socio y es sábado? ¿Por qué la segunda no lo tiene?

**Respuesta.**

```
Edad: Mayor de edad
Tarifa general: 5 €
Día (1 = lunes, 7 = domingo): Día: sábado
¿Socio? (s/n): Descuento de socio: 1 €
Total: 4 €
```

```
Edad: Menor de edad
Tarifa gratuita: 0 €
Día (1 = lunes, 7 = domingo): Día: sábado
¿Socio? (s/n): Total: 0 €
```

Con `||` basta con que **una** de las tres condiciones sea verdadera. En la primera, `socio` es falso y `!finDeSemana` también, pero `precio > 0` es verdadero (5 €): hay descuento. En la segunda, las tres son falsas (no es socia, la entrada es gratuita y es sábado), y solo así no lo hay. Para exigir las tres a la vez hace falta `&&` ([apuntes, «Condiciones compuestas»](../UD2-control-de-flujo-y-excepciones/apuntes.md#condiciones-compuestas)).

**4.** Cambia la línea del socio por esta, que compara con `==`:

```java
        boolean socio = respuesta == "s" || respuesta == "S";
```

Ejecuta con `printf '20\n3\ns\n' | java -cp bin seleccion.Piscina` y copia lo que sale. ¿Por qué no aplica el descuento, si la respuesta es `s` y es miércoles?

**Respuesta.**

```
Edad: Mayor de edad
Tarifa general: 5 €
Día (1 = lunes, 7 = domingo): Día: miércoles
¿Socio? (s/n): Total: 5 €
```

Compila, pero `socio` sale `false`. Con textos, `==` no compara el contenido, sino si son **el mismo** objeto: el texto que devuelve `nextLine()` es un objeto nuevo, distinto del literal `"s"`, aunque los dos digan `s`. Los textos se comparan con `equals` ([UD1, apartado 4](../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones)).

### Repetir: bucles y saltos

**5.** Ejecuta el programa con esta entrada:

```bash
printf '2\n10\n-2\n10\n-1\n2\n-1\n0\n' | java -cp bin bucles.Repeticiones
```

Copia lo que sale por pantalla. ¿Por qué el `-2` no termina la lectura de las notas y el `-1` sí? ¿Por qué la segunda vez que se elige la opción 2 sale `No hay notas.`, si antes se habían contado dos?

**Respuesta.**

```

=== Menú ===
1. Tabla de multiplicar
2. Media de notas
0. Salir
Opción: Nota (-1 para terminar): Nota (-1 para terminar):   Fuera de 0-10: no se cuenta.
Nota (-1 para terminar): Nota (-1 para terminar): Notas: 2. Media: 10.0

=== Menú ===
1. Tabla de multiplicar
2. Media de notas
0. Salir
Opción: Nota (-1 para terminar): No hay notas.

=== Menú ===
1. Tabla de multiplicar
2. Media de notas
0. Salir
Opción: Hasta pronto.
```

El `-1` es el **centinela**: el `if (nota == -1)` va primero y su `break` termina el `while (true)` de las notas. El `-2` no es el centinela, así que pasa al segundo `if`, el de fuera de 0-10, y su `continue` salta a la vuelta siguiente sin contarlo. `contador` y `suma` se declaran dentro de las llaves del `case 2`: cada vez que se elige la opción se crean de nuevo, a 0, y al salir del caso desaparecen. La segunda vez, la primera nota ya es `-1`, así que `contador` es 0 y no se divide ([apuntes, «Contadores, acumuladores y centinela»](../UD2-control-de-flujo-y-excepciones/apuntes.md#contadores-acumuladores-y-centinela)).

**6.** Cambia el `for` de la tabla de multiplicar:

```java
                    for (int i = 1; i <= 10; i++) {
```

por este:

```java
                    for (int i = 10; i >= 1; i -= 3) {
```

Ejecuta con `printf '1\n7\n0\n' | java -cp bin bucles.Repeticiones` y copia lo que sale. ¿Cuántas vueltas da el `for`, y por qué no hay una con `i` igual a `-2`?

**Respuesta.**

```

=== Menú ===
1. Tabla de multiplicar
2. Media de notas
0. Salir
Opción: Tabla del (1-10): 7 x 10 = 70
7 x 7 = 49
7 x 4 = 28
7 x 1 = 7

=== Menú ===
1. Tabla de multiplicar
2. Media de notas
0. Salir
Opción: Hasta pronto.
```

Cuatro vueltas: `i` empieza en 10 y, al final de cada vuelta, `i -= 3` le resta 3: 10, 7, 4 y 1. Después vale `-2`, y la condición `i >= 1`, que se comprueba **antes** de cada vuelta, es falsa: el bucle termina sin ejecutarla ([apuntes, apartado 2](../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for)).

**7.** Cambia el menú de `do-while` a `while`: la línea `do {` del menú pasa a ser `while (opcion != 0) {`, y la línea `} while (opcion != 0);` del final pasa a ser solo `}`. Compila y copia lo que dice `javac`. ¿Por qué con el `do-while` no pasaba?

**Respuesta.**

```
src/bucles/Repeticiones.java:12: error: variable opcion might not have been initialized
        while (opcion != 0) {
               ^
1 error
```

`opcion` se declara sin valor (`int opcion;`). El `while` comprueba la condición **antes** de la primera vuelta, y en ese momento `opcion` todavía no tiene valor: Java no lo permite. El `do-while` comprueba la condición **después** de la vuelta, y para entonces `opcion` ya tiene el valor leído del teclado. Por eso un menú, que tiene que salir al menos una vez, suele ser un `do-while` ([apuntes, apartado 2](../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for)).

### Excepciones y pruebas

**8.** Ejecuta el programa con esta entrada:

```bash
printf 'ocho\n8\n4,5\n4.5\n-0.5\n2\n' | java -cp bin excepciones.Notas
```

Copia lo que sale por pantalla. Para cada aviso, di qué línea de la entrada lo produce y si viene del `catch` o del `if`.

**Respuesta.**

```
Nota 1 (0-10):   No es un número. Los decimales van con punto: 7.5
Nota 1 (0-10): Nota 2 (0-10):   No es un número. Los decimales van con punto: 7.5
Nota 2 (0-10): Nota 3 (0-10):   Tiene que estar entre 0 y 10.
Nota 3 (0-10): Media: 4.83
Suspenso
```

| Entrada | Qué pasa | De dónde viene |
|---|---|---|
| `ocho` | `Double.parseDouble` lanza `NumberFormatException`: el aviso de que no es un número | El `catch` |
| `8` | Nota 1 válida: `break` | |
| `4,5` | `NumberFormatException`: los decimales van con punto | El `catch` |
| `4.5` | Nota 2 válida | |
| `-0.5` | Es un número, pero fuera de 0-10: `Tiene que estar entre 0 y 10.` | El `if` del `try` |
| `2` | Nota 3 válida | |

Después de cada aviso, el `while (true)` vuelve a preguntar la **misma** nota, porque solo el `break` lo termina. La media es (8 + 4,5 + 2) / 3 = 4,83: `Suspenso` ([apuntes, «Leer un número hasta que sea válido»](../UD2-control-de-flujo-y-excepciones/apuntes.md#leer-un-número-hasta-que-sea-válido)).

**9.** Cambia el `catch` para que recoja otra excepción: debajo de `package excepciones;`, añade `import java.util.InputMismatchException;`, y cambia

```java
                } catch (NumberFormatException e) {
```

por

```java
                } catch (InputMismatchException e) {
```

Ejecuta con `printf '7\nsiete\n5\n8\n' | java -cp bin excepciones.Notas` y copia lo que sale. ¿Por qué el programa se rompe, si la lectura está dentro de un `try`?

**Respuesta.**

```
Nota 1 (0-10): Nota 2 (0-10): Exception in thread "main" java.lang.NumberFormatException: For input string: "siete"
	at java.base/jdk.internal.math.FloatingDecimal.check(FloatingDecimal.java:2324)
	at java.base/jdk.internal.math.FloatingDecimal.readJavaFormatString(FloatingDecimal.java:1928)
	at java.base/jdk.internal.math.FloatingDecimal.parseDouble(FloatingDecimal.java:110)
	at java.base/java.lang.Double.parseDouble(Double.java:971)
	at excepciones.Notas.main(Notas.java:20)
```

Un `catch` solo recoge la excepción de **su** tipo. `Double.parseDouble("siete")` lanza `NumberFormatException`; `InputMismatchException` es la de `nextDouble()`, que aquí no se usa. Como ningún `catch` recoge la que se lanza, el programa termina. La línea que interesa es `Notas.java:20`, la del `parseDouble` (una más que en el programa original, por el `import` añadido); las de `java.base` son de dentro de Java y pueden cambiar según la versión ([apuntes, apartado 4](../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch)).

**10.** Mueve la línea `suma += nota;`: quítala de donde está, después del `while (true)`, y ponla dentro del `try`, justo debajo de `nota = Double.parseDouble(teclado.nextLine());`. Ejecuta los casos 1, 6 y 7 de la tabla del paso 5:

```bash
printf '7\n5\n8\n' | java -cp bin excepciones.Notas
printf '11\n-1\n6\n6\n6\n' | java -cp bin excepciones.Notas
printf 'siete\n6\n6\n6\n' | java -cp bin excepciones.Notas
```

Copia lo que sale con cada uno. ¿Qué caso detecta el error, y por qué los otros dos no?

**Respuesta.**

```
Nota 1 (0-10): Nota 2 (0-10): Nota 3 (0-10): Media: 6.67
Aprobado
```

```
Nota 1 (0-10):   Tiene que estar entre 0 y 10.
Nota 1 (0-10):   Tiene que estar entre 0 y 10.
Nota 1 (0-10): Nota 2 (0-10): Nota 3 (0-10): Media: 9.33
Aprobado
```

```
Nota 1 (0-10):   No es un número. Los decimales van con punto: 7.5
Nota 1 (0-10): Nota 2 (0-10): Nota 3 (0-10): Media: 6.0
Aprobado
```

Lo detecta el caso 6: se esperaba `Media: 6.0` y sale `9.33`. Ahora la nota se suma **antes** de comprobar si está entre 0 y 10, así que el `11` y el `-1` también se suman: (11 − 1 + 6 + 6 + 6) / 3 = 9,33. En el caso 1 todas las notas son válidas, y el resultado es el mismo que antes. En el caso 7, `siete` lanza la excepción en el `parseDouble`, y el resto del `try`, con la suma, no se ejecuta. Por eso se prueban también los casos erróneos, y se repiten **todos** después de cada cambio ([apuntes, «La tabla de casos de prueba»](../UD2-control-de-flujo-y-excepciones/apuntes.md#la-tabla-de-casos-de-prueba)).

## Cuestiones sobre los apuntes

**11.** ¿Cuándo usarías `while`, `do-while` y `for`? ¿Por qué un menú suele ser un `do-while`?

**Respuesta.** *([apuntes, apartado 2](../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for))* `while`, para repetir mientras pase algo (puede no ejecutarse nunca); `do-while`, cuando tiene que ejecutarse al menos una vez; `for`, cuando se sabe cuántas veces. El menú es `do-while` porque tiene que salir al menos una vez antes de preguntar si se sale.

**12.** ¿Cuándo es mejor un `switch` que un `if / else if`? En un `switch` con flechas, ¿cuántos `case` se ejecutan y qué hace el `default`?

**Respuesta.** *([apuntes, apartado 1](../UD2-control-de-flujo-y-excepciones/apuntes.md#1-decidir-if-y-switch))* El `switch`, cuando se compara una variable con una lista de valores concretos (un menú); el `if`, para cualquier otra condición (rangos, varias variables). Con flechas (`case 1 ->`) se ejecuta solo el `case` que coincide, sin seguir con el siguiente; si no coincide ninguno, se ejecuta el `default`.

**13.** ¿Qué es una excepción? Di tres excepciones habituales y cuándo aparece cada una.

**Respuesta.** *([apuntes, apartado 4](../UD2-control-de-flujo-y-excepciones/apuntes.md#4-excepciones-try-catch))* Un error durante la ejecución: si nadie la recoge con `try-catch`, el programa termina. Por ejemplo: `NumberFormatException` (`parseInt` de un texto que no es un número), `ArrayIndexOutOfBoundsException` (una posición fuera del array), `NullPointerException` (usar algo que vale `null`) e `IOException` (fallo al leer un archivo).
