# PROG · UD3 · Funciones

Lo básico que hay que saber de la UD3. Cada apartado tiene la idea clave, lo que tienes que saber y, cuando hay conceptos que se confunden, una tabla para compararlos. Los ejemplos son de los programas guiados de la unidad: [Métodos](programas/01-metodos.md) y [Sobrecarga y recursividad](programas/02-sobrecarga-y-recursividad.md). Las preguntas para comprobar que lo entiendes están en el [cuestionario C3](../cuestionarios/C3.md).

---

## 1. Qué es una función (método)

**En una frase:** un método es un bloque de código con nombre que hace una sola cosa y se puede usar todas las veces que haga falta.

**Lo que tienes que saber**

- Se declara con lo que devuelve, su nombre y sus parámetros: `public static double aFahrenheit(double celsius)`.
- **`void`** indica que no devuelve nada; si devuelve algo, termina con **`return valor;`**. En un método `void`, `return;` (sin valor) lo termina en ese momento.
- Con **`public`**, el método se puede usar desde cualquier clase; sin `public`, solo desde las clases de su mismo paquete.
- Se **llama** por su nombre con los valores que necesita: `aFahrenheit(25)`.
- Dividir el programa en métodos pequeños hace que se lea mejor, se pruebe por partes y no se repita código. En el programa [Métodos](programas/01-metodos.md), cada conversión tiene su método y el `main` solo los usa.
- `static` permite llamarlo sin crear un objeto; los objetos se ven en la UD5.

---

## 2. Parámetros y valor de retorno

**En una frase:** los parámetros son los datos que recibe un método y el valor de retorno, lo que entrega.

**Lo que tienes que saber**

- Los **parámetros** se declaran con tipo y nombre: `subirGrados(double grados, double cuanto)`. Al llamar, se pasan los **argumentos** en el mismo orden y del mismo tipo.
- El **valor de retorno** se puede guardar, usar en una expresión o pasar a otro método: `aCelsius(aFahrenheit(20))`.
- Un método puede devolver un valor especial para decir que algo no ha ido bien: por ejemplo, **`-1`** cuando lo que se busca no está.

---

## 3. Paso por valor y ámbito

**En una frase:** un método recibe una copia de lo que se le pasa: si cambia su parámetro, la variable del que llama no cambia.

**Lo que tienes que saber**

- **Tipos primitivos** (`int`, `double`…): el método recibe una **copia del valor**. Si la cambia, el original no cambia.
- **`String`:** pasa lo mismo. Si el método le da otro texto a su parámetro (`texto = texto + "!";`), la variable del que llama sigue con el suyo, porque un `String` no se modifica: cada cambio crea un texto nuevo.
- Para que el cambio llegue al que llama, el método lo **devuelve** y el que llama lo guarda: `temperatura = subirGrados(temperatura, 10);`.
- **Ámbito:** una variable declarada dentro de un método o de un bloque `{ }` solo existe ahí. Dos métodos pueden tener variables con el mismo nombre sin que choquen.

**Compara**

| | Parámetro `int` | Parámetro `String` |
|---|---|---|
| Ejemplo | `static void doblar(int n) { n = n * 2; }` | `static void exclamar(String s) { s = s + "!"; }` |
| Llamada | `int x = 5; doblar(x);` | `String t = "Hola"; exclamar(t);` |
| Después de la llamada | `x` sigue valiendo `5` | `t` sigue siendo `"Hola"` |
| Para quedarse con el cambio | Que el método devuelva `n * 2` y el que llama lo guarde en `x` | Que el método devuelva `s + "!"` y el que llama lo guarde en `t` |

---

## 4. Sobrecarga y recursividad

**En una frase:** la sobrecarga son varios métodos con el mismo nombre y distintos parámetros; la recursividad, un método que se llama a sí mismo.

**Lo que tienes que saber**

- **Sobrecarga:** `media(double a, double b)` y `media(double a, double b, double c)` pueden convivir. Java elige según los argumentos. Cambiar solo el tipo de retorno no vale.
- **Cómo elige Java:** busca el método cuyos parámetros coinciden con los argumentos en número y en tipo. Si no hay ninguno exacto, prueba a convertir los argumentos a un tipo más grande (de `int` a `double`): con `media(double a, double b)`, la llamada `media(7, 8.5)` funciona y el `7` pasa a `7.0`. `System.out.println` es un método sobrecargado: hay uno para `int`, otro para `double`, otro para `String`…
- **Recursividad:** el método se llama a sí mismo (**llamada recursiva**) con un problema más pequeño. Necesita un **caso base**: la condición de un `if` que, cuando se cumple, da un resultado tan sencillo que no hace falta volver a llamar.
- En cada llamada, los datos tienen que ser más pequeños y **acercarse al caso base**. Si no se llega nunca a él, las llamadas no paran y da `StackOverflowError`.
- Ejemplo: la suma de 1 a `n` es `n + suma(n - 1)`, y el caso base es `n == 0`.

**Compara**

| | Caso base | Llamada recursiva |
|---|---|---|
| Cuándo | Su condición es `true` | La condición del caso base es `false` |
| Qué hace | Devuelve el resultado sin volver a llamar | Llama al mismo método con datos más pequeños |
| En `suma(n)` | `n == 0`: devuelve `0` | `n + suma(n - 1)` |
| Si falta | Las llamadas no paran: `StackOverflowError` | No es recursivo |

Libro: Paraninfo, *Programación* (edición 2021), cap. 4 «Funciones»: 4.5 «Sobrecarga de funciones» (p. 109), para la sobrecarga y `System.out.println`, y 4.6 «Recursividad» (pp. 110–111), para el caso base y la llamada recursiva.

---

## 5. Cómo se ejecuta una función recursiva

**En una frase:** cada llamada se queda esperando a la siguiente hasta llegar al caso base, y después se resuelven de la última a la primera.

**Lo que tienes que saber**

- Cada llamada es una **instancia** (una copia) del método, con sus propios parámetros y variables: en `suma(3)`, `n` vale 3, y en la llamada `suma(2)` que hace, otra `n` distinta vale 2.
- Java guarda las llamadas que no han terminado en la **pila de llamadas**. **Ida:** cada llamada se queda a medias, esperando el resultado de la siguiente, hasta llegar al caso base. **Vuelta:** el caso base devuelve un valor sin llamar a nadie, y cada llamada pendiente termina su cuenta con él, de la última a la primera.
- Una **traza** es la ejecución paso a paso de las instrucciones de un programa. Con un método recursivo se sigue llamada a llamada (qué recibe cada una, qué calcula a la ida y qué devuelve a la vuelta) y se puede resumir en una tabla como la de abajo.
- La pila tiene un tamaño limitado. Si no hay caso base, o no se llega nunca a él (por ejemplo, `suma(-1)`, que sigue con −2, −3…), las llamadas se acumulan hasta llenarla y el programa termina con **`StackOverflowError`** («desbordamiento de la pila»).
- Lo que se hace con recursividad también se puede hacer con un bucle. La versión recursiva suele ser más corta y parecida a la definición del problema, pero cada llamada pendiente ocupa memoria en la pila.

**Compara:** la traza de `suma(3)`

| Llamada | `n` | Ida: qué calcula | Vuelta: qué devuelve |
|---|---|---|---|
| `suma(3)` | 3 | `3 + suma(2)` | `3 + 3 = 6` |
| `suma(2)` | 2 | `2 + suma(1)` | `2 + 1 = 3` |
| `suma(1)` | 1 | `1 + suma(0)` | `1 + 0 = 1` |
| `suma(0)` | 0 | Caso base | `0` |

Libro: Paraninfo, *Programación* (edición 2021), cap. 4 «Funciones», 4.6 «Recursividad»: la traza de `factorial(3)` (pp. 112–113) y la versión con bucle y la recursiva de la Actividad resuelta 4.10 (pp. 113–114).

---

## Dónde consultar

- **Libro:** Paraninfo, *Programación*, cap. 4 «Funciones»: 4.1 «Conceptos básicos» (p. 96), 4.2 «Ámbito de las variables» (p. 99), 4.3 «Paso de información a una función» (p. 100), 4.4 «Valor devuelto por una función» (p. 104), 4.5 «Sobrecarga de funciones» (p. 109) y 4.6 «Recursividad» (pp. 110–116).
