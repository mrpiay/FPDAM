# PROG · Repaso · simulacro del P2

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Un acierto suma 1, un fallo resta 0,5 y una pregunta en blanco es 0.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada par bien unido vale 0,25.
- Una pregunta nunca baja de 0.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.
- Para practicar más, el [banco de preguntas](banco-preguntas.md), con sus [soluciones](banco-preguntas-solucion.md).

---

## UD3 · Funciones

**1.** Un método `void` no puede usar `return`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En un método `void`, `return;` (sin valor) lo termina en ese momento. ([UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método))

**2.** Sin `public`, un método solo se puede usar desde las clases de su mismo paquete.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con `public`, desde cualquier clase; sin `public`, solo desde las de su paquete. ([UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método))

**3.** En `aCelsius(aFahrenheit(20))`, primero se ejecuta `aFahrenheit(20)`, y lo que devuelve es el argumento de `aCelsius`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El valor de retorno se puede guardar, usar en una expresión o pasar a otro método: aquí, `68.0` pasa a `aCelsius`, que devuelve `20.0`. ([UD3, apartado 2](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno))

**4.** Un método puede devolver un valor especial, como `-1`, para decir que lo que se busca no está.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es la forma de avisar de que algo no ha ido bien: por ejemplo, **`-1`** cuando lo que se busca no está. ([UD3, apartado 2](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno))

**5.** Si un método recibe un `int` y le suma 1, la variable del que llama también cambia.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El método recibe una copia del valor y solo cambia su copia. Para quedarse con el cambio, el método lo devuelve y el que llama lo guarda. ([UD3, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito))

**6.** Si un método recibe un `String` y le da otro texto a su parámetro (`s = s + "!";`), la variable del que llama cambia.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Pasa lo mismo que con un `int`: el parámetro tiene un texto nuevo, pero la variable del que llama sigue con el suyo. Un `String` no se modifica: cada cambio crea un texto nuevo. ([UD3, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito))

**7.** Dos métodos distintos pueden tener una variable con el mismo nombre sin que choquen.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una variable declarada dentro de un método solo existe en ese método: es su ámbito. ([UD3, apartado 3](../UD3-funciones/apuntes.md#3-paso-por-valor-y-ámbito))

**8.** Dos métodos con el mismo nombre y los mismos parámetros, que solo se diferencian en el tipo que devuelven, son una sobrecarga válida.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La sobrecarga necesita parámetros distintos. Cambiar solo el tipo de retorno no vale. ([UD3, apartado 4](../UD3-funciones/apuntes.md#4-sobrecarga-y-recursividad))

**9.** Si solo existe `media(double a, double b)`, la llamada `media(7, 8.5)` no compila, porque `7` es un `int`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Si no hay un método exacto, Java prueba a convertir los argumentos a un tipo más grande: el `7` pasa a `7.0`. ([UD3, apartado 4](../UD3-funciones/apuntes.md#4-sobrecarga-y-recursividad))

**10.** Un método recursivo que nunca llega a su caso base termina con `StackOverflowError`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Las llamadas pendientes se acumulan en la pila de llamadas hasta llenarla. ([UD3, apartado 5](../UD3-funciones/apuntes.md#5-cómo-se-ejecuta-una-función-recursiva))

**11.** Con este método, en la traza de `sumaCifras(472)`, la primera llamada que termina y devuelve su resultado es `sumaCifras(4)`, el caso base.

```java
static int sumaCifras(int n) {
    if (n < 10) {
        return n;
    }
    return n % 10 + sumaCifras(n / 10);
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* A la ida, cada llamada se queda esperando a la siguiente; la vuelta empieza por el caso base, que devuelve `4` sin llamar a nadie, y sigue con `sumaCifras(47)` y `sumaCifras(472)`. ([UD3, apartado 5](../UD3-funciones/apuntes.md#5-cómo-se-ejecuta-una-función-recursiva))

**12.** Une cada término con lo que es.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | Parámetro | a | La condición que da un resultado tan sencillo que no hace falta volver a llamar |
| 2 | Argumento | b | La parte del código donde existe una variable |
| 3 | Caso base | c | El valor concreto que se pasa al llamar al método |
| 4 | Ámbito | d | Lo que se declara entre los paréntesis del método, con tipo y nombre |
|  |  | e | Varios métodos con el mismo nombre y distintos parámetros |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* El parámetro se declara (`double celsius`) y el argumento se pasa al llamar (`25`). La e es la sobrecarga. ([UD3, apartados 2 a 4](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno))

**13.** Con `suma(n)`, que devuelve `n + suma(n - 1)` y tiene el caso base `n == 0`, une cada llamada de la traza de `suma(3)` con lo que devuelve.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `suma(3)` | a | `0` |
| 2 | `suma(2)` | b | `1` |
| 3 | `suma(1)` | c | `2` |
| 4 | `suma(0)` | d | `3` |
|  |  | e | `6` |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* A la ida, cada llamada espera a la siguiente; a la vuelta, de la última a la primera: `suma(0)` devuelve `0`, `suma(1)` `1 + 0`, `suma(2)` `2 + 1` y `suma(3)` `3 + 3`. ([UD3, apartado 5](../UD3-funciones/apuntes.md#5-cómo-se-ejecuta-una-función-recursiva))

## UD4 · Arrays, cadenas y expresiones regulares

**14.** Un array creado con `new int[3]` empieza como `{0, 0, 0}`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Creado con su tamaño, un array de números empieza lleno de ceros; uno de `String`, con `null` en cada posición. ([UD4, apartado 1](../UD4-arrays-cadenas-y-regex/apuntes.md#1-arrays))

**15.** `" 15001 ".matches("\\d{5}")` da `true`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `matches` comprueba el texto entero, y los dos espacios sobran. Primero se limpia con `replaceAll("\\s+", "")` y después se comprueba lo que queda. ([UD4, «Expresiones regulares», apartado 1](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular))

**16.** Con `int[][] notas = new int[25][3];`, `notas.length` vale `3`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `notas.length` es el número de filas, `25`; el de columnas es `notas[0].length`, `3`. ([UD4, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones))

**17.** Con dos arrays, `a == b` compara su contenido.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `a == b` compara si son el mismo array. El contenido se compara con `Arrays.equals(a, b)`. ([UD4, apartado 3](../UD4-arrays-cadenas-y-regex/apuntes.md#3-la-clase-arrays))

**18.** La búsqueda binaria encuentra siempre el valor, aunque el array esté desordenado.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La binaria exige el array ordenado: al descartar una mitad, supone que todo lo que hay a un lado es mayor o menor. Con el array desordenado puede no encontrar un valor que sí está. ([UD4, «Buscar: secuencial y binaria»](../UD4-arrays-cadenas-y-regex/apuntes.md#buscar-secuencial-y-binaria))

**19.** En `{2, 4, 5, 6, 9}`, `Arrays.binarySearch` buscando `3` devuelve `-2`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Si no lo encuentra devuelve un negativo: `-pos - 1` es donde iría el valor. `-(-2) - 1` es `1`, y el `3` iría en la posición 1. ([UD4, «Buscar: secuencial y binaria»](../UD4-arrays-cadenas-y-regex/apuntes.md#buscar-secuencial-y-binaria))

**20.** La línea `nombre.trim();`, sola, quita los espacios de `nombre`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Los `String` no cambian: `trim()` devuelve un texto nuevo y hay que guardarlo, `nombre = nombre.trim();`. ([UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string))

**21.** `"Ana".compareTo("Brais")` da un número negativo.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `compareTo` da un negativo si el texto va antes en orden alfabético, `0` si son iguales y un positivo si va después. ([UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string))

**22.** `'H' + 'o'` da el texto `"Ho"`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `char + char` suma sus códigos: `72 + 111`, `183`. Para unir, hace falta un `String`: `"" + 'H' + 'o'`. ([UD4, «La clase `Character`»](../UD4-arrays-cadenas-y-regex/apuntes.md#la-clase-character))

**23.** `"Nombre07x".matches("Nombre\\d{2}")` da `true`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `matches` compara el texto entero, y sobra la `x`. ([UD4, «Expresiones regulares», apartado 1](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#1-qué-es-una-expresión-regular))

**24.** Une cada expresión con lo que devuelve.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `"Nombre07".substring(6)` | a | `"7.5"` |
| 2 | `"Nombre07".indexOf("07")` | b | `6` |
| 3 | `"Ana;7;8".split(";")` | c | `"Nombre"` |
| 4 | `"7,5".replace(",", ".")` | d | `"07"` |
|  |  | e | `{"Ana", "7", "8"}` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `substring(6)` va desde la posición 6 hasta el final; `indexOf` da dónde empieza el texto; `split` parte por el separador y `replace` cambia cada coma por un punto. La c sería `substring(0, 6)`. ([UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string))

**25.** Une cada patrón, como se escribe en Java, con un texto que encaja con él usando `matches`.

| | Elemento | | Opción |
|---|---|---|---|
| 1 | `"\\d{5}"` | a | `12345678Z` |
| 2 | `"\\d{8}[A-Z]"` | b | `abab` |
| 3 | `"-?\\d+"` | c | `28013` |
| 4 | `"si\|no"` | d | `no` |
|  |  | e | `-7` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `\d{5}` son cinco dígitos (un código postal); `\d{8}[A-Z]`, ocho dígitos y una mayúscula (un DNI, el documento nacional de identidad); `-?` hace el signo opcional; `|` es una opción u otra. La b encaja con `(ab)+`. ([UD4, «Expresiones regulares», apartado 2](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#2-la-sintaxis-básica))
