# PROG · UD2 · Depurar y documentar

Lo que hay que saber para la [actividad A25](actividades/A25-depurar-y-documentar.md): cómo se busca un fallo lógico con el depurador de VS Code, y cómo se comenta y se documenta el código con Javadoc. Completa los [apuntes de la UD2](apuntes.md), donde está cómo se **prueba** un programa con una tabla de casos (apartado 5). Las órdenes de `javac`, `java` y `javadoc` se han probado con Java 25; las del depurador siguen la documentación oficial de VS Code ([depurar Java](https://code.visualstudio.com/docs/java/java-debugging) y [depurar en general](https://code.visualstudio.com/docs/debugtest/debugging), en inglés).

---

## 1. Depurar con el depurador

**En una frase:** el depurador para el programa en una línea, enseña cuánto vale cada variable y lo deja avanzar línea a línea, para encontrar dónde deja de hacer lo que se espera.

**Lo que tienes que saber**

- Un **fallo lógico** es el de un programa que compila y se ejecuta, pero da un resultado equivocado. `javac` no lo encuentra: hay que buscarlo.
- **Depurar** es encontrar y corregir esos fallos. Se sigue el programa prediciendo qué debería valer cada variable, hasta encontrar dónde cambia el valor esperado. Se puede hacer con mensajes de control (`println`), pero el **depurador** lo hace sin tocar el código.
- En VS Code, el depurador de Java es la extensión **Debugger for Java**, de Microsoft, que funciona sobre **Language Support for Java by Red Hat**. Las dos se instalan **en WSL**. Language Support for Java marca los errores mientras se escribe; en la A25 se ajusta VS Code para que no dibuje esas marcas y no proponga código.
- Con las extensiones, encima de cada `main` salen los enlaces **`Run | Debug`**. **Debug** compila el archivo guardado y lo ejecuta con el depurador; **Run**, sin él. Si el programa lee del teclado, se escribe en el terminal que se abre en VS Code.
- Un **punto de ruptura** (*breakpoint*) es una línea en la que el programa se para. Se pone con un clic en el margen, a la izquierda del número de línea, o con **F9**, y sale un punto rojo. Se quita con otro clic.
- Con el programa parado, la línea resaltada es **la siguiente que se va a ejecutar**: una variable que se asigna en esa línea todavía no tiene su valor nuevo.
- En la vista **Run and Debug** (**Ctrl+Shift+D**):
  - **VARIABLES** muestra las variables que existen en ese momento, con su valor. Una variable declarada dentro de un bloque, como la `i` de un `for`, solo sale mientras se está dentro.
  - **WATCH** calcula las expresiones que se le añaden con el **+**, como `suma / contador` o `i % 2`, con los valores del momento. Sirve para probar una operación antes de cambiar el código.
  - Al pasar el ratón sobre una variable en el editor, también se ve su valor.
- Las teclas, con el programa parado:

| Tecla | Botón | Qué hace |
|---|---|---|
| **F5** | Continue | Sigue hasta el siguiente punto de ruptura, o hasta el final |
| **F10** | Step Over | Ejecuta la línea resaltada y para en la siguiente |
| **Shift+F5** | Stop | Termina el programa |

- Un **punto de ruptura condicional** solo para cuando se cumple una condición, como `i == 500`: clic derecho en el margen, **Add Conditional Breakpoint**.
- Después de corregir, se repiten **todos** los casos de prueba: puede quedar otro fallo, o la corrección puede romper algo.

**Compara**

| | Fallo de compilación | Fallo de ejecución (excepción) | Fallo lógico |
|---|---|---|---|
| Cuándo sale | Al compilar, con `javac` | Al ejecutar: el programa termina con `Exception in thread "main"` | Al ejecutar: el programa termina bien, con un resultado equivocado |
| Quién dice dónde está | `javac`, con el archivo y la línea | La línea `at` del archivo propio | Nadie: se busca con el depurador |
| Ejemplo | Falta un `;` | `10 / 0` entre `int`: `ArithmeticException: / by zero` | `for (int i = 1; i < n; i++)` cuando tenía que llegar a `n`; `10 / 4` entre `int` da `2` |

| | Mensajes de control (`println`) | Depurador |
|---|---|---|
| Cómo se usa | Se añaden líneas que escriben las variables, y después se quitan | Se pone un punto de ruptura y se miran las variables, sin tocar el código |
| Qué se ve | Lo que se haya decidido escribir | Todas las variables del momento, y cualquier expresión en **WATCH** |
| Cómo se avanza | El programa va de principio a fin | Se para, se avanza línea a línea (**F10**) o hasta el siguiente punto (**F5**) |

---

## 2. Comentar y documentar: Javadoc

**En una frase:** los comentarios `//` explican el código a quien lo lee; los comentarios Javadoc, `/** … */`, describen la clase y sus métodos a quien los usa, y con ellos `javadoc` genera la documentación en HTML.

**Lo que tienes que saber**

- Los tres tipos de comentario están en los [apuntes de la UD1](../UD1-fundamentos-de-java/apuntes.md): `//`, `/* … */` y `/** … */`. El compilador los ignora todos.
- Un comentario **`//`** explica **por qué** una línea es como es, sobre todo cuando no es evidente: `// (double): sin él, int / int da un int y se pierden los decimales`. No repite lo que ya dice el código: `suma += i; // suma i a suma` no aporta nada.
- Un comentario **Javadoc** va justo **antes** de una clase o un método. Dice **qué** hace, no cómo. Su primera frase es el resumen, la que sale en las listas de la documentación.
- Después de la descripción, una línea en blanco (con su `*`) y las **etiquetas**:

| Etiqueta | Dónde | Qué dice | Ejemplo |
|---|---|---|---|
| `@author` | En la clase | Quién la escribió | `@author Nombre Apellido` |
| `@param` | En un método | Qué es un parámetro: su nombre y una explicación | `@param args no se usa` |

- `main` tiene un parámetro, `args`. Si no se usa, se dice así: sin `@param args`, `javadoc` avisa con `warning: no @param for args`.
- Un comentario Javadoc de clase y otro de `main`:

```java
/**
 * Calcula la media de los números enteros del 1 al último número que se
 * escribe.
 *
 * @author Nombre Apellido
 */
public class Media {

    /**
     * Pide el último número, suma los números del 1 a él y escribe la media.
     *
     * @param args no se usa
     */
    public static void main(String[] args) {
```

- La documentación se genera desde la carpeta del proyecto, con la misma ruta de archivos que `javac`:

```bash
javadoc -d doc -author src/depurar/*.java
```

  - `-d doc` deja las páginas en la carpeta `doc`, que se crea si no existe. La de entrada es `doc/index.html`.
  - `-author` hace que salga `@author`; sin él, la etiqueta no aparece en las páginas.
  - En una clase sin constructor escrito, `javadoc` avisa con `warning: use of default constructor, which does not provide a comment`: es el constructor que Java añade solo, que se ve con las clases. La documentación se genera igual.
  - Una etiqueta mal escrita, como `@autor`, da `error: unknown tag`.
- Para abrir la documentación desde Ubuntu, `explorer.exe .` abre la carpeta del proyecto en el Explorador de Windows; dentro de `doc`, `index.html` se abre en el navegador con doble clic.

**Compara**

| | `//` | `/** … */` (Javadoc) |
|---|---|---|
| Para quién | Quien lee y cambia el código | Quien usa la clase o el método |
| Dónde va | Encima o al final de una línea, en cualquier sitio | Justo antes de una clase o un método |
| Qué dice | Por qué el código es así | Qué hace la clase o el método, y sus parámetros |
| Sale en la documentación | No | Sí, al generarla con `javadoc` |
