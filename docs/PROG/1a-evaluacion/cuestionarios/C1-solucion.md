# PROG · Cuestionario C1 · soluciones

Las salidas son las reales: las que da Java al compilar y ejecutar cada cambio sobre el proyecto terminado de cada programa.

## Cuestiones sobre los programas

### Paquetes, carpetas y compilación

**1.** En `public static int getInt()`, ¿qué significan `public`, `static` e `int`?

**Respuesta.** `public`: el método se puede usar desde otras clases. `static`: pertenece a la clase y se llama sin crear un objeto (`Auxiliar.getInt()`, o `getInt()` con `import static`). `int`: el método devuelve un número entero ([apuntes, apartado 1](../UD1-fundamentos-de-java/apuntes.md#1-cómo-se-organiza-un-programa-en-java)).

**2.** Cambia el `main` de `Principal` por esto. Cuando pida la edad, escribe `20`.

```java
        print("Edad?");
        print("Tienes " + getInt() * 12 + " meses");
```

Copia lo que sale por pantalla.

**Respuesta.**

```
Edad?
20
Tienes 240 meses
```

El `20` es lo que se escribe. La multiplicación se hace antes que la suma: primero `getInt() * 12` (20 × 12 = 240) y después se une al texto.

**3.** Cambia el `main` por esto:

```java
        print("Tienes " + 20 + 1 + " años");
        print("Tienes " + (20 + 1) + " años");
```

Copia lo que sale por pantalla.

**Respuesta.**

```
Tienes 201 años
Tienes 21 años
```

En la primera, `+` va de izquierda a derecha: `"Tienes " + 20` ya es un texto, y a un texto se le **unen** el `1` y `" años"`. En la segunda, los paréntesis hacen que primero se **sume** `20 + 1`.

**4.** ¿Qué tiene que ser la primera línea de `Auxiliar.java` y de `Principal.java`? ¿En qué carpeta deben estar los dos archivos, y por qué?

**Respuesta.** `package dam;`, antes de cualquier `import`. Los `.java` van en una carpeta llamada `dam` (en el proyecto, `src/dam`): es la convención, y es lo que permite a `javac` encontrar `dam.Auxiliar` en `dam/Auxiliar.java` cuando compila una clase que la usa. Lo obligatorio es que los `.class` estén en el árbol del paquete: Java busca la clase `dam.Principal` en `bin/dam/Principal.class`, y `javac -d bin` ya los deja ahí ([«Paquetes, carpetas y compilación»](../UD1-fundamentos-de-java/apuntes.md#paquetes-carpetas-y-compilación)).

**5.** Cambia el `main` por `print(5);` y compila (no ejecutes). Copia lo que dice `javac`.

**Respuesta.** No compila:

```
src/dam/Principal.java:7: error: incompatible types: int cannot be converted to String
        print(5);
              ^
Note: Some messages have been simplified; recompile with -Xdiags:verbose to get full output
1 error
```

`print` recibe un `String` y `5` es un `int`. Se arregla convirtiéndolo en texto: `print("" + 5);`.

**6.** Cambia el `main` por esto:

```java
        print("Raíz: " + Math.sqrt(16));
        print("Máximo: " + Math.max(7, 12));
        print("Potencia: " + Math.pow(2, 10));
```

Copia lo que sale por pantalla.

**Respuesta.**

```
Raíz: 4.0
Máximo: 12
Potencia: 1024.0
```

`Math.sqrt` y `Math.pow` devuelven siempre `double` (número con decimales), aunque el resultado sea exacto. `Math.max(7, 12)` recibe dos `int` y devuelve un `int`.

**7.** Añade este método a `Auxiliar`:

```java
    public static double areaCirculo(double radio) {
        return Math.PI * Math.pow(radio, 2);
    }
```

y cambia el `main` por esto:

```java
        print("Área: " + areaCirculo(2));
        print("Redondeada: " + Math.round(areaCirculo(2) * 100) / 100.0);
```

Copia lo que sale por pantalla.

**Respuesta.**

```
Área: 12.566370614359172
Redondeada: 12.57
```

Multiplica por 100 (1256,637…), redondea (1257) y divide entre `100.0`. Se divide entre `100.0`, y no entre `100`, para que el resultado sea un `double` y conserve los decimales.

**8.** Cambia el `main` por esto:

```java
        String nombre = "Ana García";
        print("" + nombre.length());
        print(nombre.toUpperCase());
        print("" + nombre.charAt(0));
        print("" + nombre.indexOf("G"));
        print(nombre.substring(4));
        print("" + (nombre.charAt(0) + nombre.charAt(4)));
        print("" + nombre.charAt(0) + nombre.charAt(4));
```

Copia lo que sale por pantalla. ¿Por qué las dos últimas líneas no escriben lo mismo?

**Respuesta.**

```
10
ANA GARCÍA
A
4
García
136
AG
```

Las posiciones empiezan en 0: la `A` está en la 0 y la `G` en la 4. `substring(4)` devuelve desde la posición 4 hasta el final. `length()` cuenta todos los caracteres, también el espacio.

Un `char` es, por dentro, un número (su código): `'A'` es 65 y `'G'` es 71. En la penúltima línea, los paréntesis hacen que primero se sumen los dos `char`, sin ningún texto: `+` **suma** los códigos, 65 + 71 = 136, y después ese número se une a `""`. En la última, `""` va primero y todo se une como texto.

**9.** Ejecuta `java -cp bin dam.Principal` y después `java -cp bin Principal`. Copia lo que sale por pantalla.

**Respuesta.** `-cp bin` dice dónde buscar las clases y `dam.Principal` es el nombre completo de la clase (paquete, punto y clase). Con `java -cp bin dam.Principal`, el programa funciona: escribe `Edad?` y espera la edad (con `20`, sale `Tienes 20 años`):

```
Edad?
20
Tienes 20 años
```

Con `java -cp bin Principal` sale:

```
Error: Could not find or load main class Principal
Caused by: java.lang.ClassNotFoundException: Principal
```

porque falta el paquete en el nombre.

### Tipos, operadores y consola

**10.** Ejecuta el programa con esta entrada:

```bash
printf 'Iria Vidal\n45\n44\n100\n' | java -cp bin tipos.Estudio
```

Copia lo que sale por pantalla. ¿Por qué llega a 180 minutos y, en cambio, no todas sus sesiones son largas?

**Respuesta.**

```
Nombre: Minutos de la sesión 1: Minutos de la sesión 2: Minutos de la sesión 3: Tiempo de estudio de Iria Vidal
Sesiones de 45, 44 y 100 minutos
Total: 189 minutos en 3 sesiones
Son 3 h y 9 min
Media por sesión: 63 minutos
En horas: 3 (entera) o 3.15 (decimal)
¿Llega a 180 minutos? true
¿Le falta tiempo? false
¿Todas las sesiones son largas? false
¿Alguna es corta? true
```

`llega` mira solo el total: 189 ≥ 180. `todasLargas` une con `&&` las tres sesiones, y basta con que una no llegue a 45 para que sea `false`: la de 44 minutos. Por lo mismo, `algunaCorta`, con `||`, es `true`. `189 / 60` da 3 horas y `189 % 60`, 9 minutos; `189 / 3` da 63, sin decimales, porque es una división entre dos `int`.

**11.** Cambia la línea

```java
        double horasDecimal = total / 60.0;
```

por

```java
        double horasDecimal = total / 60;
```

y ejecuta con los datos de Ana: `printf 'Ana\n50\n95\n70\n' | java -cp bin tipos.Estudio`. Copia la línea que empieza por `En horas`. ¿Por qué sale ese número? ¿Por qué compila, si en un `double` se guarda el resultado de dividir dos `int`?

**Respuesta.**

```
En horas: 3 (entera) o 3.0 (decimal)
```

`total` y `60` son `int`, así que la división es entera: `215 / 60` da `3` y los decimales se pierden antes de guardar nada. Después, ese `3` se guarda en un `double` con una conversión **implícita**, que Java hace sola porque no se pierde nada: queda `3.0`. Para que la división sea decimal, uno de los dos tiene que ser decimal: `60.0` ([apuntes, apartado 4](../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones) y [apartado 5](../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo)).

### Conversiones y formatos

**12.** Cambia la línea

```java
        double mediaExamenes = (double) suma / 3;
```

por

```java
        double mediaExamenes = (double) (suma / 3);
```

y ejecuta con los datos de Ana: `printf 'Ana\n7\n8\n8\n7.5\n' | java -cp bin formatos.Notas`. Copia lo que sale por pantalla. ¿Qué líneas de la tabla cambian, y por qué?

**Respuesta.**

```
Nombre: Examen 1: Examen 2: Examen 3: Prácticas: Notas de Ana
Prueba          Nota
--------------------
Examen 1           7
Examen 2           8
Examen 3           8
Prácticas       7.50
Media exám.     7.00
Nota final      7.15
Truncada           7
Redondeada         7
```

Cambian la media (antes `7.67`), la nota final (antes `7.62`) y la redondeada (antes `8`). El paréntesis obliga a dividir primero: `23 / 3` es una división entre dos `int` y da `7`; el *casting* llega tarde y convierte ese `7` en `7.0`. La nota final sale entonces de `7.0 × 0,7 + 7,5 × 0,3 = 7.15`, que redondeada da `7`. Con `(double) suma / 3` se convierte `suma` antes de dividir, y la división es decimal ([apuntes, apartado 5](../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo)).

**13.** En la línea de las prácticas, cambia `%8.2f` por `%8d`:

```java
        System.out.printf("%-12s%8d%n", "Prácticas", practicas);
```

Compila y ejecuta con los datos de Ana: `printf 'Ana\n7\n8\n8\n7.5\n' | java -cp bin formatos.Notas`. Copia lo que sale por pantalla. ¿Es un error de compilación o de ejecución? ¿Por qué sale `Prácticas` antes del error?

**Respuesta.** Compila sin errores, y al ejecutar sale:

```
Nombre: Examen 1: Examen 2: Examen 3: Prácticas: Notas de Ana
Prueba          Nota
--------------------
Examen 1           7
Examen 2           8
Examen 3           8
Prácticas   Exception in thread "main" java.util.IllegalFormatConversionException: d != java.lang.Double
	at java.base/java.util.Formatter$FormatSpecifier.failConversion(Formatter.java:4662)
	at java.base/java.util.Formatter$FormatSpecifier.printInteger(Formatter.java:3200)
	at java.base/java.util.Formatter$FormatSpecifier.print(Formatter.java:3155)
	at java.base/java.util.Formatter.format(Formatter.java:2761)
	at java.base/java.io.PrintStream.format(PrintStream.java:1183)
	at java.base/java.io.PrintStream.printf(PrintStream.java:1081)
	at formatos.Notas.main(Notas.java:46)
```

Es un error de **ejecución**: `javac` no comprueba qué hay dentro del texto del formato, así que no sabe que `%8d` va a recibir un `double`. `printf` cambia los huecos en orden: el primero, `%-12s`, recibe un texto y escribe `Prácticas` en 12 caracteres; al llegar al segundo, `%8d`, que solo admite enteros, recibe `7.5` y lanza la excepción, y el programa se para ahí. Las líneas `at java.base/…` son de dentro de Java y pueden cambiar según la versión; la que interesa es `Notas.java:46`, la del `printf` cambiado ([«Salida con formato: anchos y alineación»](../UD1-fundamentos-de-java/apuntes.md#salida-con-formato-anchos-y-alineación)).

## Cuestiones sobre los apuntes

**14.** ¿Qué tipo de Java usarías para guardar una edad, un precio, la inicial de un nombre y si un estudiante ha aprobado? ¿Por qué `String` no es un tipo primitivo?

**Respuesta.** *([apuntes, apartado 3](../UD1-fundamentos-de-java/apuntes.md#3-tipos-variables-y-constantes))* `int`, `double`, `char` y `boolean`. `String` no es primitivo porque es una clase: un texto con sus métodos (`length`, `toUpperCase`…).

**15.** ¿Qué diferencia hay entre un error de compilación y uno de ejecución? Pon un ejemplo de cada uno.

**Respuesta.** *([apuntes, apartado 2](../UD1-fundamentos-de-java/apuntes.md#2-compilar-y-ejecutar))* El de compilación sale al compilar con `javac` y el programa no llega a ejecutarse (falta un `;`, un nombre mal escrito: `cannot find symbol`). El de ejecución sale al ejecutar con `java` (dividir entre 0, salir de un array: `ArrayIndexOutOfBoundsException`).

**16.** ¿Cuánto dan `7 / 2`, `7 % 2` y `(double) 7 / 2`? ¿Qué diferencia hay entre una conversión implícita y una explícita?

**Respuesta.** *([apuntes, apartados 4](../UD1-fundamentos-de-java/apuntes.md#4-operadores-y-expresiones) y [5](../UD1-fundamentos-de-java/apuntes.md#5-conversiones-de-tipo))* `3` (división entera), `1` (el resto) y `3.5`. La implícita la hace Java sola, sin perder información (un `int` en un `double`); la explícita (*casting*) la pide el programador con `(tipo)` y puede perder información (`(int) 7.9` da `7`).
