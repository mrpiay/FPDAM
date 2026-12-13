# PROG · Modelo de examen del P1 · soluciones

El modelo de examen sin soluciones: [modelo de examen del P1](modelo-P1.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Las preguntas de código son fragmentos cortos de Java que se leen; no hay que escribir nada. En los que leen del teclado, `teclado` es un `Scanner` creado con `new Scanner(System.in)`.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

---

**1.** Desde la carpeta del proyecto, este comando deja los `.class` junto a los `.java`, en `src/dam`.

```bash
javac -d bin src/dam/*.java
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `-d bin` dice dónde se dejan los `.class`: en `bin`, con una carpeta por paquete, `bin/dam`. Los `.java` se quedan en `src/dam`. Con `ls -R bin` se ve.

**2.** Une cada comando con lo que hace, desde la carpeta del proyecto `hola-java`.

| | Comando | | Qué hace |
|---|---|---|---|
| 1 | `javac -d bin src/dam/*.java` | a | Muestra lo que hay dentro del zip, sin descomprimirlo |
| 2 | `java -cp bin dam.Principal` | b | Compila los `.java` del paquete `dam` y deja los `.class` en `bin` |
| 3 | `zip -r $USER-hola-java.zip src/ bin/` | c | Borra los `.class` de la carpeta |
| 4 | `unzip -l $USER-hola-java.zip` | d | Ejecuta el `main` de la clase `Principal` del paquete `dam` |
| | | e | Comprime las carpetas `src` y `bin` en un zip |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `javac` compila y `-d bin` dice dónde van los `.class`. `java -cp bin` busca las clases en `bin`, y la clase se nombra con su paquete, `dam.Principal`. `zip -r` comprime las carpetas con todo lo que tienen dentro, y `unzip -l` solo lista. La c, borrar los `.class`, es `rm -f *.class`.

**3.** Con esta línea al principio de `Principal`, el `main` puede escribir `print("Edad?");` en lugar de `Auxiliar.print("Edad?");`.

```java
import static dam.Auxiliar.*;
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `import static` trae los métodos `static` de `Auxiliar`, `print` y `getInt`, y se pueden llamar sin escribir el nombre de la clase delante.

**4.** Este fragmento escribe `Son 3 h y 35 min`.

```java
final int MINUTOS_POR_HORA = 60;
int total = 215;
int horas = total / MINUTOS_POR_HORA;
int minutos = total % MINUTOS_POR_HORA;
System.out.println("Son " + horas + " h y " + minutos + " min");
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Entre dos `int`, `/` es la división entera: 215 / 60 da 3. `%` da el resto: 215 − 3 × 60 = 35.

**5.** Después de este fragmento, `media` vale `71.67`.

```java
int total = 215;
int sesiones = 3;
int media = total / sesiones;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `total` y `sesiones` son `int`, así que la división es entera: 215 / 3 da `71`. Además, un `int` no puede guardar decimales. Para tenerlos, uno de los dos tiene que ser decimal, como en `total / 60.0`.

**6.** Une cada expresión con su valor.

| | Expresión | | Valor |
|---|---|---|---|
| 1 | `24 % 5` | a | `34` |
| 2 | `7 / 2 + 2.5` | b | `5.5` |
| 3 | `37 / 4 * 4 - 2` | c | `4` |
| 4 | `27 % 4 + 15 / 4` | d | `6` |
| | | e | `9.25` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `24 % 5` es el resto de 24 entre 5: 4. `7 / 2` es división entera, 3, y 3 + 2.5 da 5.5. `37 / 4` da 9, 9 × 4 = 36 y 36 − 2 = 34. `27 % 4` da 3 y `15 / 4`, 3: suman 6. La e, `9.25`, no sale: sería 37 / 4 con decimales.

**7.** Después de este fragmento, `faltaTiempo` vale `true`.

```java
final int OBJETIVO = 180;
int total = 215;
boolean llega = total >= OBJETIVO;
boolean faltaTiempo = !llega;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* 215 >= 180 es `true`, así que `llega` vale `true`, y `!` le da la vuelta: `faltaTiempo` vale `false`.

**8.** Después de este fragmento, `algunaCorta` vale `true`.

```java
final int SESION_LARGA = 45;
int sesion1 = 50;
int sesion2 = 95;
int sesion3 = 30;
boolean algunaCorta = sesion1 < SESION_LARGA || sesion2 < SESION_LARGA || sesion3 < SESION_LARGA;
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con `||` basta con que una de las comparaciones sea `true`: `sesion3 < SESION_LARGA`, 30 < 45, lo es.

**9.** Al final de este fragmento, `valor` vale `6`.

```java
int valor = 2;
valor *= 3 + 2;
valor -= 4;
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `valor *= 3 + 2` es `valor = valor * (3 + 2)`: primero se calcula lo de la derecha, 5, y 2 × 5 = 10. Después, `valor -= 4` deja 10 − 4 = 6.

**10.** Este fragmento compila, y `practicasEntera` vale `7`.

```java
double practicas = 7.5;
int practicasEntera = practicas;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* No compila: pasar de `double` a `int` puede perder los decimales, y Java no lo hace solo. Hace falta un *casting*: `(int) practicas`, que da `7`.

**11.** Después de este fragmento, `mediaMal` vale `7.666666666666667`.

```java
int suma = 23;
double mediaMal = suma / 3;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `suma / 3` divide dos `int`: da `7`, y después se guarda en el `double` como `7.0`. Para tener los decimales hay que convertir antes de dividir: `(double) suma / 3`.

**12.** Con `int suma = 23;`, une cada expresión con su valor.

| | Expresión | | Valor |
|---|---|---|---|
| 1 | `suma / 3` | a | `7.0` |
| 2 | `(double) (suma / 3)` | b | `8` |
| 3 | `(double) suma / 3` | c | `7.666666666666667` |
| 4 | `(int) Math.round(7.75)` | d | `7` |
| | | e | `7.67` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `suma / 3` es división entera: `7`. Con `(double) (suma / 3)` primero se divide, 7, y después se convierte: `7.0`. `(double) suma / 3` convierte antes de dividir y conserva los decimales. `Math.round` redondea: 8. La e, `7.67`, no sale: sería la media con dos decimales.

**13.** Esta línea escribe `Prácticas` pegado a la izquierda en 12 caracteres y, a continuación, `7.50` pegado a la derecha en 8 caracteres.

```java
System.out.printf("%-12s%8.2f%n", "Prácticas", 7.5);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `%-12s` es un texto en 12 caracteres; el `-` lo pega a la izquierda. `%8.2f` es un decimal en 8 caracteres, pegado a la derecha, con 2 decimales: `7.50`. `%n` es el salto de línea.

**14.** Después de este fragmento, `notaTruncada` vale `8`.

```java
double notaFinal = 7.95;
int notaTruncada = (int) notaFinal;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `(int)` no redondea: quita los decimales, y da `7`. Para redondear, `(int) Math.round(notaFinal)`, que da `8`.

**15.** En `valora`, con `int docente = 4;`, `int materiales = 3;` e `int clases = 4;`, después de este fragmento `media` vale `3.6666666666666665` y `redondeada` vale `3.7`.

```java
static final int CATEGORIAS = 3;
// …
double media = (double) (docente + materiales + clases) / CATEGORIAS;
double redondeada = Math.round(media * 10) / 10.0;
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `(double)` convierte la suma, 11, antes de dividir, así que la división no es entera: 11.0 / 3 da `3.6666666666666665`. Después, `media * 10` es 36.66…, `Math.round` lo deja en `37` y `/ 10.0` vuelve a dividir con decimales: `3.7`.

**16.** Con `int edad = 65;`, este fragmento escribe `Tarifa general: 5 €`.

```java
int precio;
if (edad < 3) {
    precio = 0;
    System.out.println("Tarifa gratuita: 0 €");
} else if (edad < 18) {
    precio = 3;
    System.out.println("Tarifa infantil: 3 €");
} else if (edad < 65) {
    precio = 5;
    System.out.println("Tarifa general: 5 €");
} else {
    precio = 2;
    System.out.println("Tarifa sénior: 2 €");
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se ejecuta la primera rama cuya condición se cumple. Con 65, `edad < 65` es `false`, así que no entra en la general y llega al `else`: `Tarifa sénior: 2 €`.

**17.** Con `int edad = 130;`, este fragmento escribe `Edad no válida.` y el `return` termina el `main` en ese momento.

```java
boolean edadValida = edad >= 0 && edad <= 120;
if (!edadValida) {
    System.out.println("Edad no válida.");
    return;
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con `&&` tienen que cumplirse las dos: 130 <= 120 es `false`, así que `edadValida` vale `false` y `!edadValida`, `true`. `return` sale del método, y en el `main` eso termina el programa.

**18.** Con `String respuesta = "si";`, `socio` vale `true`.

```java
boolean socio = respuesta.equals("s") || respuesta.equals("S");
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `equals` compara el texto entero: `"si"` no es igual a `"s"` ni a `"S"`. Solo valen esos dos textos.

**19.** Con `int dia = 9;`, en este `switch` se ejecuta `default`: escribe `Día no válido.` y termina el `main`.

```java
switch (dia) {
    case 1 -> nombreDia = "lunes";
    // … los casos del 2 al 7
    default -> {
        System.out.println("Día no válido.");
        return;
    }
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `default` se ejecuta cuando el valor no coincide con ningún `case`: no hay `case 9`. Dentro, `return` termina el `main`.

**20.** En este bucle, la pregunta se repite mientras el número está entre 1 y 10.

```java
int numero;
do {
    System.out.print("Tabla del (1-10): ");
    numero = Integer.parseInt(teclado.nextLine());
} while (numero < 1 || numero > 10);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es al revés: la condición del `while` es la de **repetir**, y `numero < 1 || numero > 10` se cumple cuando el número está **fuera** de 1 a 10. Con un número válido, el bucle termina.

**21.** En este bucle, une cada línea con lo que hace.

```java
while (true) {
    System.out.print("Nota (-1 para terminar): ");
    double nota = Double.parseDouble(teclado.nextLine());
    if (nota == -1) {
        break;
    }
    if (nota < 0 || nota > 10) {
        System.out.println("  Fuera de 0-10: no se cuenta.");
        continue;
    }
    contador++;
    suma += nota;
}
```

| | Instrucción | | Qué hace |
|---|---|---|---|
| 1 | `while (true)` | a | Pasa a la siguiente vuelta sin sumar la nota |
| 2 | `break;` | b | Repite siempre: solo se sale con `break` |
| 3 | `continue;` | c | Termina el programa |
| 4 | `contador++;` | d | Cuenta una nota válida más |
| | | e | Termina el bucle al escribir -1, el centinela |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `while (true)` no termina por su condición: hace falta un `break`. Con -1, el centinela, `break` sale del bucle. Con una nota fuera de 0 a 10, `continue` salta lo que queda de la vuelta, así que no se cuenta ni se suma. `contador++` suma 1 al contador. La c no va con ninguna: `break` sale del bucle, no del programa.

**22.** Con las entradas `8`, `6` y `-1`, `contador` vale `3` al salir de este bucle.

```java
int contador = 0;
double suma = 0;
System.out.print("Nota (-1 para terminar): ");
double nota = Double.parseDouble(teclado.nextLine());
while (nota != -1) {
    contador++;
    suma += nota;
    System.out.print("Nota (-1 para terminar): ");
    nota = Double.parseDouble(teclado.nextLine());
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El -1 es el centinela: marca el final y no se cuenta. Con 8 y 6 se entra dos veces en el bucle; al leer -1, la condición es `false`. `contador` vale `2`, y `suma`, `14.0`.

**23.** Con `double media = 7.666;`, esta línea escribe `7.67`.

```java
System.out.println(Math.round(media * 100) / 100.0);
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `media * 100` es 766.6, y `Math.round` lo redondea a 767. Al dividir entre `100.0`, un decimal, la división es decimal: 7.67.

**24.** Si se escribe `7,5`, este fragmento escribe `No es un número.` y después `Fin del programa.`.

```java
System.out.print("Nota (0-10): ");
try {
    double nota = Double.parseDouble(teclado.nextLine());
    System.out.println("Has escrito " + nota);
} catch (NumberFormatException e) {
    System.out.println("No es un número.");
}
System.out.println("Fin del programa.");
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `Double.parseDouble` solo entiende el punto decimal: con `7,5` lanza `NumberFormatException`. El `catch` la recoge, escribe su aviso y el programa sigue después del bloque.

**25.** Para probar una lectura que pide una nota de 0 a 10, basta con probar una nota válida, como `7`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Hay que probar también los límites, `0` y `10`, los valores de fuera, como `-1` y `11`, y algo que no es un número, como `siete` o `7,5`. Cada caso de prueba es una entrada y la salida que se espera.
