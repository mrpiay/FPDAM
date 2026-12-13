# PROG · UD2 · Control de flujo y excepciones

Lo básico que hay que saber de la UD2. Cada apartado tiene la idea clave, lo que tienes que saber y, cuando hay conceptos que se confunden, una tabla para compararlos. Las preguntas para comprobar que lo entiendes están en el [cuestionario C2](C2.md).

La depuración con el depurador y la documentación con Javadoc están en [Depurar y documentar](apuntes-depurar-y-documentar.md).

---

## 1. Decidir: `if` y `switch`

**En una frase:** las estructuras de selección ejecutan un bloque u otro según una condición.

**Lo que tienes que saber**

- **`if`** ejecuta un bloque si la condición es verdadera; **`else`**, si es falsa; y **`else if`** encadena varias condiciones.
- **`switch`** elige entre varios valores concretos de una variable. Cada **`case`** va con una **flecha**, `case 1 -> …`, y ejecuta solo lo suyo: nunca sigue con el siguiente. Si un caso tiene varias instrucciones, van entre llaves. **`default`** recoge cualquier otro valor.
- Es lo típico para un **menú de opciones**: cada `case` es una opción.

  ```java
  switch (opcion) {
      case 1 -> System.out.println("Nueva partida");
      case 2 -> {
          System.out.println("Cargando…");
          cargarPartida();
      }
      default -> System.out.println("Opción no válida");
  }
  ```

**Compara**

| | `if / else if` | `switch` |
|---|---|---|
| Qué compara | Cualquier condición (rangos, varias variables…) | Un valor contra una lista de valores concretos |
| Ejemplo | `if (edad < 18 \|\| edad > 65)` | Un menú: `case 1 ->`, `case 2 ->`… |

La forma con flechas existe desde Java 14. En código anterior se ve la forma antigua, `case 1:`, que necesita un `break` al final de cada caso: si falta, sigue con el caso siguiente.

### Condiciones compuestas

- Una condición **compuesta** une otras con los operadores lógicos: **`&&`** (y) es verdadera si lo son **las dos**; **`||`** (o), si lo es **al menos una** (una o las dos); y **`!`** (no) da la contraria.
- A veces basta con la primera parte: si la primera de un `||` es verdadera, el resultado es verdadero, valga lo que valga la segunda; si la primera de un `&&` es falsa, el resultado es falso.
- Un **intervalo** se escribe con `&&` y repitiendo la variable: `edad >= 0 && edad <= 120`. Escrito como en matemáticas, `0 <= edad <= 120`, no compila.
- Lo contrario de «está dentro» es «está fuera», con `||`: `edad < 0 || edad > 120`.
- Una condición se puede guardar en una variable `boolean` con un nombre que diga qué significa: `boolean edadValida = edad >= 0 && edad <= 120;`, y después, `if (!edadValida)`.
- En un **`if-else if` encadenado** se ejecuta solo el bloque de la **primera** condición que se cumple, y las demás ya no se miran. Por eso el orden importa: con `if (edad < 3) … else if (edad < 18) …`, el segundo bloque ya sabe que la edad es de 3 o más.
- `else if` no es una instrucción aparte: es un `else` sin llaves cuyo único contenido es otro `if`. Las llaves se pueden quitar cuando un bloque tiene una sola instrucción, aunque es mejor ponerlas.

En el libro de Paraninfo, los operadores lógicos están en el apartado 2.1.2 (págs. 47–48), y la anidación de condicionales y el `else if`, en el 2.3.2 (págs. 54–55). Un intervalo con `&&` está en la Actividad resuelta 2.4 (págs. 52–53), y un `else if` que aprovecha el orden, en la 2.9 (pág. 57).

---

## 2. Repetir: `while`, `do-while` y `for`

**En una frase:** los bucles repiten un bloque mientras se cumple una condición, o un número de veces.

**Lo que tienes que saber**

- **`while`**: comprueba la condición **antes**; puede no ejecutarse nunca.
- **`do-while`**: comprueba **después**; se ejecuta al menos una vez. Por eso un menú suele ser un `do-while`: se muestra siempre una vez.
- **`for`**: cuando se sabe cuántas veces: `for (int i = 1; i <= 10; i++)`.
- Elementos típicos: un **contador** (`contador++`), un **acumulador** (`suma += numero`) y un **centinela** (un valor que indica el final, como `0` para salir).

**Compara**

| | `while` | `do-while` | `for` |
|---|---|---|---|
| Comprueba la condición | Antes | Después | Antes |
| Mínimo de vueltas | 0 | 1 | 0 |
| Uso típico | Repetir mientras pase algo | Menús y preguntas que deben salir una vez | Recorrer un número conocido de veces |

### Contadores, acumuladores y centinela

- Un **contador** cuenta cuántas veces pasa algo: empieza en 0 y suma 1 en cada vuelta que cuenta (`contador++`).
- Un **acumulador** va sumando valores: empieza en 0 y en cada vuelta suma el nuevo (`suma += nota`). Si en lugar de sumar multiplica, como en un factorial, empieza en **1**: empezando en 0, el resultado sería siempre 0.
- Los dos se declaran **antes** del bucle. Si se declaran dentro, vuelven a 0 en cada vuelta, y al salir del bucle ya no existen (su ámbito es el bloque).
- La **media** es el acumulador entre el contador. Si los dos son `int`, se convierte uno antes de dividir, `(double) suma / contador`; sin el *casting*, la división es entera y se pierden los decimales. Solo tiene sentido si el contador no es 0: entre enteros, dividir entre 0 lanza `ArithmeticException`; con `double`, el resultado es `NaN` («no es un número»).
- Un **centinela** es un valor que no puede ser un dato y que avisa del final: para unas notas de 0 a 10, el `-1`. El bucle termina cuando se lee el centinela, y el centinela no se cuenta.
- Para que el centinela no se cuente, se lee el primer dato **antes** del bucle y el siguiente al **final** de cada vuelta. Así la condición del `while` lo comprueba antes de usarlo:

  ```java
  int nota = Integer.parseInt(teclado.nextLine());
  while (nota != -1) {
      suma += nota;
      contador++;
      nota = Integer.parseInt(teclado.nextLine());
  }
  ```

En el libro de Paraninfo, los bucles están en el capítulo 3: `while` y `do-while`, en el apartado 3.1 (pág. 72), y `for`, en el 3.2 (pág. 78). Un contador y un acumulador que terminan con un valor negativo están en la Actividad resuelta 3.2 (págs. 74–75), con la media calculada con un *casting* a `double`; los contadores, también en la 3.13 (pág. 84), y el acumulador que empieza en 1, en la 3.11 (pág. 83). El libro no usa la palabra *centinela*: habla de terminar la introducción de datos con un `-1` (Actividad resuelta 3.4, pág. 76).

---

## 3. Saltar: `break`, `continue` y `return`

**En una frase:** las sentencias de salto cambian el recorrido normal de un bucle o de un método.

**Lo que tienes que saber**

- **`break`** termina el bucle en ese momento.
- **`continue`** salta al **siguiente** giro del bucle, sin ejecutar lo que queda del actual.
- **`return`** sale del método; si devuelve algo, con su valor.
- Con un bucle dentro de otro, **`break`** y **`continue`** afectan solo al **más cercano** que los contiene.
- En el `main`, `return;` termina el programa.

**Compara**

| | `break` | `continue` |
|---|---|---|
| Qué hace | Termina el bucle | Pasa a la siguiente vuelta |
| ¿Se ejecuta lo que queda del bucle? | No, ni esta vuelta ni las demás | No en esta vuelta; las demás, sí |

En el libro de Paraninfo, `break` y `continue` están en el apartado 3.3, «Salidas anticipadas» (pág. 85).

---

## 4. Excepciones: `try-catch`

**En una frase:** una excepción es un error durante la ejecución; con `try-catch` se recoge y el programa sigue en lugar de terminar.

**Lo que tienes que saber**

- Si algo falla (un número mal escrito, un archivo que no existe, salir de un array), Java **lanza** una excepción y, si nadie la recoge, el programa termina con un mensaje rojo.
- **`try { … } catch (Tipo e) { … }`**: si dentro del `try` se lanza esa excepción, se ejecuta el `catch` y el programa sigue.
- Excepciones habituales: **`NumberFormatException`** (`parseInt` de un texto que no es un número), **`ArrayIndexOutOfBoundsException`** (posición fuera del array), **`NullPointerException`** (usar algo que vale `null`), **`IOException`** (fallo al leer un archivo).
- Algunas, como `IOException`, son **comprobadas**: Java obliga a tratarlas, y sin `try-catch` el programa no compila.

### Leer un número hasta que sea válido

- `Integer.parseInt` y `Double.parseDouble` lanzan **`NumberFormatException`** si el texto no es un número: `"siete"`, una línea vacía o `"7,5"` (los decimales van con **punto**: `7.5`).
- Si se lee con `teclado.nextInt()` o `teclado.nextDouble()`, la excepción es otra: **`InputMismatchException`**, del paquete `java.util`. Además, lo tecleado se queda sin leer: en el `catch` hay que descartarlo con `teclado.nextLine()`, o la siguiente lectura vuelve a encontrarlo y falla otra vez.
- Para que el programa no se rompa y vuelva a preguntar, la lectura va dentro de un `try`, y el `try` dentro de un bucle. El bucle termina con `break` cuando el número es válido; si no lo es, el `catch` avisa y el bucle vuelve a preguntar:

  ```java
  double nota;
  while (true) {
      System.out.print("Nota (0-10): ");
      try {
          nota = Double.parseDouble(teclado.nextLine());
          if (nota >= 0 && nota <= 10) {
              break;
          }
          System.out.println("Tiene que estar entre 0 y 10.");
      } catch (NumberFormatException e) {
          System.out.println("No es un número.");
      }
  }
  ```

- Cuando una excepción no se recoge, el mensaje dice su tipo, el texto que la causó (`For input string: "siete"`) y, en las líneas `at`, por dónde pasaba el programa. La línea que interesa es la del archivo propio, por ejemplo `Notas.java:13`: la línea 13 de `Notas.java`.

En el libro de Paraninfo, las excepciones están en el apartado 10.1 (pág. 304); cómo se recorren `try` y `catch`, en la pág. 306, y `Scanner`, en el 10.3 (pág. 316). Leer un entero hasta que sea válido, con `while (true)`, `try`, `break` e `InputMismatchException`, es la Actividad resuelta 10.1 (pág. 311).

---

## 5. Probar un programa

**En una frase:** un programa se prueba con casos preparados, incluidos los raros, y comparando lo que sale con lo que debería salir.

**Lo que tienes que saber**

- Un **caso de prueba** es una entrada y la salida que se espera (para un método que suma dos números: «2 y 3» → «5»).
- Hay que probar los casos normales, los **límites** (el primero, el último, el vacío) y los **erróneos** (letras donde va un número, una opción que no existe).
- Un ***bug*** es un comportamiento anómalo del programa, algo para lo que no fue diseñado. Corregir estos errores es la **depuración**.
- Si sale algo distinto, se sigue el programa paso a paso, prediciendo qué debería valer cada variable, hasta encontrar dónde cambia el valor esperado: por ejemplo, con mensajes de control (`print`) que muestran cuánto valen las variables.
- Cada corrección cambia el código y puede traer errores nuevos: después de corregir, se repiten **todos** los casos, no solo el que fallaba.

**Compara**

| | Probar | Depurar |
|---|---|---|
| Qué es | Comprobar con casos preparados que el programa hace lo que debe | Encontrar y corregir los *bugs* que salen al probar |
| Qué se obtiene | Qué casos pasan y cuáles fallan | El programa corregido, que se vuelve a probar |

### La tabla de casos de prueba

- El conjunto de casos es la **batería de pruebas**. Los casos se apuntan **antes** de probar, en una tabla con una fila por caso: el **tipo** (normal, límite o erróneo), la **entrada**, la **salida esperada** y, al probar, la **salida obtenida**.
- Un caso **pasa** si la obtenida coincide con la esperada. Si no coincide, se corrige el programa (o la esperada, si estaba mal pensada) y se repite el caso.
- Los **límites** son los valores del borde: si se aprueba con 5, se prueban el 5 y un poco menos, como el 4.99; si una nota va de 0 a 10, el 0 y el 10, y justo fuera, el -1 y el 11.
- Para repetir un caso sin teclear, la orden `printf` de la terminal escribe la entrada (`\n` es cada **Intro**) y la tubería `|` se la pasa al programa: `printf '7\n5\n8\n' | java -cp bin excepciones.Notas`. Lo que se escribe no aparece en la pantalla, así que las preguntas salen seguidas.

| Nº | Tipo | Entrada | Salida esperada | Salida obtenida |
|---|---|---|---|---|
| 1 | Normal | `7`, `5` y `8` | `Media: 6.67` y `Aprobado` | La misma |
| 2 | Límite | `5`, `5` y `5` | `Media: 5.0` y `Aprobado` | La misma |
| 3 | Erróneo | `siete` | Avisa y vuelve a preguntar | La misma |

En el libro de Síntesis, la prueba y depuración de programas está en el cap. 5, apartado 5.6 «Prueba y depuración de programas» (págs. 111–112 del visor): el *bug* y la depuración, en la pág. 111, y las tareas de la depuración (seguir el programa, baterías de prueba, corregir sabiendo que cada cambio puede traer errores nuevos), en la pág. 112. Los tipos de caso (normal, límite y erróneo) y la tabla no aparecen en el libro.

---

## 6. Lanzar y crear excepciones; aserciones

**En una frase:** el propio programa puede lanzar una excepción con `throw` cuando detecta un dato que no vale, incluso una excepción creada para ese caso; y con `assert` comprueba, mientras se desarrolla, lo que da por supuesto.

**Lo que tienes que saber**

- **`throw new TipoDeExcepcion("mensaje");`** lanza una excepción, como las que lanza Java. Si va dentro de un `try`, el resto del `try` no se ejecuta y se salta al `catch` de ese tipo.
- Un `try` puede llevar **varios `catch`**, uno detrás de otro, uno por cada tipo de excepción. Si se lanza una excepción, se ejecuta solo **uno**: el primero cuyo tipo coincide. Después, el programa sigue detrás del último `catch`.
- **`e.getMessage()`** devuelve el mensaje de la excepción recogida. En una excepción propia, es el texto que se puso al crearla con `new`.
- Una **excepción propia** se crea en su propio archivo, en el mismo paquete, con este patrón mínimo:

  ```java
  public class NotaNoValidaException extends Exception {

      public NotaNoValidaException(String mensaje) {
          super(mensaje);
      }
  }
  ```

  - `extends Exception` significa que **hereda** de `Exception`: es una excepción más, que se lanza con `throw` y se recoge con `catch`.
  - La parte de dentro, el **constructor**, recibe el mensaje y lo guarda con `super(mensaje)`; después, `getMessage()` lo devuelve.
  - El nombre termina en `Exception` y dice qué ha fallado. Las clases, la herencia y los constructores se estudian en la UD5: de momento basta con copiar el patrón y cambiar el nombre.
- Una excepción que hereda de `Exception` es **comprobada**: si se lanza en el `main` sin un `catch` de su tipo, el programa no compila (`unreported exception …; must be caught or declared to be thrown`).
- **`assert condición : "mensaje";`** comprueba algo que el programa **da por supuesto** en ese punto. Si la condición es falsa, lanza un **`AssertionError`** con ese mensaje y el programa termina.
- Las aserciones están **desactivadas por defecto**: con `java -cp bin …` no se comprueban. Se activan al ejecutar con **`-ea`** (*enable assertions*): `java -ea -cp bin excepciones.Calificacion`.
- Sirven **mientras se desarrolla**, para detectar errores del propio código. No sirven para validar lo que escribe el usuario: sin `-ea` no se comprueban, y lo que escribe el usuario hay que comprobarlo siempre, con `if` y `throw`.

**Compara**

| | `throw` | `assert` |
|---|---|---|
| Para qué | Avisar de un dato que no vale, como lo que escribe el usuario | Comprobar lo que el programa da por supuesto |
| Cuándo actúa | Siempre | Solo si se ejecuta con `-ea` |
| Qué se hace con ella | Se recoge con `catch` y se avisa | No se recoge: si falla, hay un error en el código, y se corrige |

```java
try {
    int nota = Integer.parseInt(texto);
    if (nota < 0 || nota > 10) {
        throw new NotaNoValidaException("La nota tiene que estar entre 0 y 10, y es " + nota + ".");
    }
    // Aquí el programa da por supuesto que la nota está entre 0 y 10
    assert nota >= 0 && nota <= 10 : "La nota debería estar entre 0 y 10, y es " + nota;
    System.out.println("Nota correcta: " + nota);
} catch (NumberFormatException e) {
    System.out.println("Error: \"" + texto + "\" no es un número entero.");
} catch (NotaNoValidaException e) {
    System.out.println("Error: " + e.getMessage());
}
```

En el libro de Paraninfo, `getMessage()` está en la pág. 306; varios `catch` seguidos de un mismo `try`, y que solo se ejecuta el primero cuyo tipo coincide, en la pág. 307, y las excepciones de usuario, que heredan de `Exception` y se lanzan con `throw new`, en el apartado 10.1.2 (págs. 311–312).
