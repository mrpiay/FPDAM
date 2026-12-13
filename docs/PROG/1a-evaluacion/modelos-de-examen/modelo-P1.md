# PROG · Modelo de examen del P1

Las soluciones, con su explicación: [soluciones del modelo de examen del P1](modelo-P1-solucion.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan. La letra de cada pareja se escribe en la línea de debajo de la tabla.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Las preguntas de código son fragmentos cortos de Java que se leen; no hay que escribir nada. En los que leen del teclado, `teclado` es un `Scanner` creado con `new Scanner(System.in)`.

---

**1.** Desde la carpeta del proyecto, este comando deja los `.class` junto a los `.java`, en `src/dam`.

```bash
javac -d bin src/dam/*.java
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**2.** Une cada comando con lo que hace, desde la carpeta del proyecto `hola-java`.

| | Comando | | Qué hace |
|---|---|---|---|
| 1 | `javac -d bin src/dam/*.java` | a | Muestra lo que hay dentro del zip, sin descomprimirlo |
| 2 | `java -cp bin dam.Principal` | b | Compila los `.java` del paquete `dam` y deja los `.class` en `bin` |
| 3 | `zip -r $USER-hola-java.zip src/ bin/` | c | Borra los `.class` de la carpeta |
| 4 | `unzip -l $USER-hola-java.zip` | d | Ejecuta el `main` de la clase `Principal` del paquete `dam` |
| | | e | Comprime las carpetas `src` y `bin` en un zip |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**3.** Con esta línea al principio de `Principal`, el `main` puede escribir `print("Edad?");` en lugar de `Auxiliar.print("Edad?");`.

```java
import static dam.Auxiliar.*;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**4.** Este fragmento escribe `Son 3 h y 35 min`.

```java
final int MINUTOS_POR_HORA = 60;
int total = 215;
int horas = total / MINUTOS_POR_HORA;
int minutos = total % MINUTOS_POR_HORA;
System.out.println("Son " + horas + " h y " + minutos + " min");
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**5.** Después de este fragmento, `media` vale `71.67`.

```java
int total = 215;
int sesiones = 3;
int media = total / sesiones;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**6.** Une cada expresión con su valor.

| | Expresión | | Valor |
|---|---|---|---|
| 1 | `24 % 5` | a | `34` |
| 2 | `7 / 2 + 2.5` | b | `5.5` |
| 3 | `37 / 4 * 4 - 2` | c | `4` |
| 4 | `27 % 4 + 15 / 4` | d | `6` |
| | | e | `9.25` |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**7.** Después de este fragmento, `faltaTiempo` vale `true`.

```java
final int OBJETIVO = 180;
int total = 215;
boolean llega = total >= OBJETIVO;
boolean faltaTiempo = !llega;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**8.** Después de este fragmento, `algunaCorta` vale `true`.

```java
final int SESION_LARGA = 45;
int sesion1 = 50;
int sesion2 = 95;
int sesion3 = 30;
boolean algunaCorta = sesion1 < SESION_LARGA || sesion2 < SESION_LARGA || sesion3 < SESION_LARGA;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**9.** Al final de este fragmento, `valor` vale `6`.

```java
int valor = 2;
valor *= 3 + 2;
valor -= 4;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** Este fragmento compila, y `practicasEntera` vale `7`.

```java
double practicas = 7.5;
int practicasEntera = practicas;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**11.** Después de este fragmento, `mediaMal` vale `7.666666666666667`.

```java
int suma = 23;
double mediaMal = suma / 3;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**12.** Con `int suma = 23;`, une cada expresión con su valor.

| | Expresión | | Valor |
|---|---|---|---|
| 1 | `suma / 3` | a | `7.0` |
| 2 | `(double) (suma / 3)` | b | `8` |
| 3 | `(double) suma / 3` | c | `7.666666666666667` |
| 4 | `(int) Math.round(7.75)` | d | `7` |
| | | e | `7.67` |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**13.** Esta línea escribe `Prácticas` pegado a la izquierda en 12 caracteres y, a continuación, `7.50` pegado a la derecha en 8 caracteres.

```java
System.out.printf("%-12s%8.2f%n", "Prácticas", 7.5);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**14.** Después de este fragmento, `notaTruncada` vale `8`.

```java
double notaFinal = 7.95;
int notaTruncada = (int) notaFinal;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**15.** En `valora`, con `int docente = 4;`, `int materiales = 3;` e `int clases = 4;`, después de este fragmento `media` vale `3.6666666666666665` y `redondeada` vale `3.7`.

```java
static final int CATEGORIAS = 3;
// …
double media = (double) (docente + materiales + clases) / CATEGORIAS;
double redondeada = Math.round(media * 10) / 10.0;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**17.** Con `int edad = 130;`, este fragmento escribe `Edad no válida.` y el `return` termina el `main` en ese momento.

```java
boolean edadValida = edad >= 0 && edad <= 120;
if (!edadValida) {
    System.out.println("Edad no válida.");
    return;
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**18.** Con `String respuesta = "si";`, `socio` vale `true`.

```java
boolean socio = respuesta.equals("s") || respuesta.equals("S");
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**20.** En este bucle, la pregunta se repite mientras el número está entre 1 y 10.

```java
int numero;
do {
    System.out.print("Tabla del (1-10): ");
    numero = Integer.parseInt(teclado.nextLine());
} while (numero < 1 || numero > 10);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**23.** Con `double media = 7.666;`, esta línea escribe `7.67`.

```java
System.out.println(Math.round(media * 100) / 100.0);
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**25.** Para probar una lectura que pide una nota de 0 a 10, basta con probar una nota válida, como `7`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
