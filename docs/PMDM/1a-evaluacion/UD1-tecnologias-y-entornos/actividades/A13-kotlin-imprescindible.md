# PMDM · A13 · Kotlin imprescindible: `kotlin-basico`

**Para descargar:** el [proyecto terminado](A13-kotlin-imprescindible.zip), con la carpeta `kotlin-basico`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`kotlin-basico`** es una pantalla con seis ejemplos de Kotlin, uno por tema: `val` y `var`, los nulos, las funciones, las `data class`, las listas con lambdas y `when`. Cada ejemplo es una función que devuelve un texto, y la pantalla muestra ese texto debajo de su título. Es el Kotlin imprescindible para escribir pantallas con Compose; nada más.

El código se ve funcionar sin el emulador, en la **vista previa** de Android Studio (`@Preview`): cada vez que se completa una función, su resultado aparece en la pantalla. Al final se ejecuta una vez en el emulador.

Se construye por niveles: primero el **esqueleto** (la pantalla, con las seis funciones devolviendo `pendiente`), después las **piezas** (cada función, una por paso) y, al final, los **detalles** (ejecutarla en el emulador y leer los errores típicos de Kotlin).

Se da por hecho el flujo de trabajo de [`hola`](A11-hola.md): crear el proyecto, ejecutarlo en el emulador y leer los errores. Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Con cada tema se repite esto, en este orden:

1. **Se escribe la función** del tema en `Ejemplos.kt`: hace sus cálculos y devuelve un texto con el resultado.
2. **La pantalla la llama:** `PantallaKotlin` tiene una línea `Ejemplo("título", funcion())` por tema, que ya estaba desde el esqueleto.
3. **La vista previa se actualiza:** Android Studio compila y vuelve a dibujar `PantallaKotlin`, y debajo del título sale el texto nuevo en lugar de `pendiente`.

```
escribir variables() ──► PantallaKotlin llama a variables() ──► la vista previa muestra «Ada tiene 37 años»
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `kotlin-basico`

**Qué se consigue.** El proyecto `kotlin-basico`, creado con el asistente como `hola`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola`: **Empty Activity**, con Compose y Kotlin DSL ([apartado 3](../apuntes.md#3-un-proyecto-de-android)).
- El tema que crea se llama como el proyecto, sin el guion: `KotlinbasicoTheme`. El *Package name* no admite guiones: `dam.kotlinbasico`.

**Qué hay que hacer.**

En Android Studio, *File > New > New Project* → **Phone and Tablet** → **Empty Activity** → **Next**, y rellena así:

| Campo | Valor |
|---|---|
| Name | `kotlin-basico` |
| Package name | `dam.kotlinbasico` |
| Save location | `C:\dam\pmdm\kotlin-basico` |
| Minimum SDK | **API 24 («Nougat»; Android 7.0)** |
| Build configuration language | **Kotlin DSL (build.gradle.kts)** |

**Finish**, y espera a que termine el *Gradle sync*.

**Comprueba que…** en el panel *Project*, vista **Android**, están `app > kotlin+java > dam.kotlinbasico > MainActivity.kt` y la carpeta `ui.theme`.

---

## Paso 2 · El esqueleto: la pantalla con seis huecos

**Qué se consigue.** La pantalla con los seis títulos y, debajo de cada uno, `pendiente`, vista en la vista previa.

**Lo que hay que saber.**

- La pantalla se escribe **de arriba abajo**: `PantallaKotlin` solo dice qué hay (seis ejemplos), y `Ejemplo` dice cómo es cada uno (el título en negrita y el resultado debajo). Cada función, un nivel.
- `Column` pone a sus hijos uno debajo de otro; `Modifier.padding(16.dp)` deja un margen de 16 dp alrededor.
- Una función de una línea se escribe con `=`: `fun variables(): String = "pendiente"` devuelve ese texto ([apartado 8](../apuntes.md#8-kotlin-imprescindible)).
- `@Preview` dibuja `PantallaKotlinPreview` en Android Studio sin ejecutar la app. Se ve en la vista **Split** del editor.
- Los `import` no se escriben a mano: cuando un nombre sale en rojo (`Column`, `FontWeight`, `dp`), cursor encima y `Alt + Intro`.

**Qué hay que hacer.**

1. En el panel *Project*, clic derecho sobre `dam.kotlinbasico` (no sobre `ui.theme`) → *New > Kotlin Class/File* → **File** → `Ejemplos` → **Intro**. Debajo de la línea `package`, pega el contenido del desplegable.

<details>
<summary><code>Ejemplos.kt</code>, el esqueleto</summary>

```kotlin
// Los ejemplos de Kotlin: cada función devuelve el texto que muestra la pantalla

fun variables(): String = "pendiente"

fun nulos(): String = "pendiente"

fun funciones(): String = "pendiente"

fun clases(): String = "pendiente"

fun listas(): String = "pendiente"

fun decisiones(): String = "pendiente"
```

</details>

2. En `MainActivity.kt`, sustituye todo lo que hay debajo de los `import` por el contenido del desplegable. Añade con `Alt + Intro` los `import` de lo que salga en rojo.

<details>
<summary><code>MainActivity.kt</code>, sin los <code>import</code></summary>

```kotlin
// kotlin-basico: un ejemplo de Kotlin por tema, en una pantalla
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            KotlinbasicoTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaKotlin(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla: un ejemplo por tema, cada uno con su título y su resultado
@Composable
fun PantallaKotlin(modifier: Modifier = Modifier) {
    Column(modifier = modifier.padding(16.dp)) {
        Ejemplo("1. val y var", variables())
        Ejemplo("2. Nulos", nulos())
        Ejemplo("3. Funciones", funciones())
        Ejemplo("4. data class", clases())
        Ejemplo("5. Listas y lambdas", listas())
        Ejemplo("6. when", decisiones())
    }
}

// Un ejemplo: el título en negrita y, debajo, el resultado
@Composable
fun Ejemplo(titulo: String, resultado: String) {
    Text(text = titulo, fontWeight = FontWeight.Bold)
    Text(text = resultado, modifier = Modifier.padding(bottom = 8.dp))
}

@Preview(showBackground = true)
@Composable
fun PantallaKotlinPreview() {
    KotlinbasicoTheme {
        PantallaKotlin()
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `PantallaKotlin(modifier = Modifier.padding(innerPadding))` | La pantalla, dentro del `Scaffold` y del tema que creó el asistente |
| `Ejemplo("1. val y var", variables())` | Llama a `variables()` y le pasa su resultado a `Ejemplo`, con su título |
| `fun Ejemplo(titulo: String, resultado: String)` | Un trozo de pantalla con dos textos: el título en negrita y el resultado |
| `Modifier.padding(bottom = 8.dp)` | Un margen debajo del resultado, para separar un ejemplo del siguiente |
| `@Preview fun PantallaKotlinPreview()` | La vista previa de la pantalla entera |

3. Arriba a la derecha del editor de `MainActivity.kt`, elige **Split**. En el panel de la vista previa, pulsa **Build & Refresh** y espera.

**Comprueba que…** la vista previa muestra los seis títulos en negrita, del `1. val y var` al `6. when`, y debajo de cada uno, `pendiente`. No queda nada en rojo en los dos archivos.

**Si falla…** Si la vista previa dice que está desactualizada (*out of date*) después de un cambio, pulsa otra vez **Build & Refresh**. Así en todos los pasos siguientes.

---

## Paso 3 · `val` y `var`, con sus tipos

**Qué se consigue.** El primer ejemplo: un valor que no cambia y una variable que sí.

**Lo que hay que saber.**

- `val` declara un **valor**, que no cambia; `var`, una **variable**, que sí ([apartado 8](../apuntes.md#8-kotlin-imprescindible)).
- El tipo va después del nombre, con `:`: `val nombre: String`. Si se omite, Kotlin lo deduce del valor; aquí se escribe para verlo.
- `"$nombre tiene $edad años"` es una **plantilla de texto**: mete los valores dentro del texto.

**Qué hay que hacer.**

En `Ejemplos.kt`, sustituye la línea de `variables` por la función del desplegable.

<details>
<summary><code>variables()</code></summary>

```kotlin
// 1. val y var, con sus tipos
fun variables(): String {
    val nombre: String = "Ada"
    var edad: Int = 36
    edad = edad + 1
    return "$nombre tiene $edad años"
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `val nombre: String = "Ada"` | Un valor de tipo `String` (texto), que no cambia |
| `var edad: Int = 36` | Una variable de tipo `Int` (número entero) |
| `edad = edad + 1` | Le da un valor nuevo: 37. Con `val` no compilaría |
| `return "$nombre tiene $edad años"` | Devuelve el texto con los dos valores dentro |

**Comprueba que…** en la vista previa, debajo de `1. val y var`, sale `Ada tiene 37 años`.

---

## Paso 4 · Los nulos: `?`, `?.` y `?:`

**Qué se consigue.** El segundo ejemplo: un valor que puede no existir, usado sin que nada falle.

**Lo que hay que saber.**

- Un tipo con `?` admite `null`, que significa «no hay valor»: `String?`. Sin `?`, Kotlin no deja guardar `null` ([apartado 8](../apuntes.md#8-kotlin-imprescindible)).
- `apodo?.length` es una **llamada segura**: si `apodo` es `null`, da `null` en lugar de fallar. Por eso su tipo es `Int?`.
- `apodo ?: "sin apodo"` es el operador **Elvis**: el valor de la izquierda o, si es `null`, el de la derecha. El resultado ya no puede ser `null`: es `String`.

**Qué hay que hacer.**

En `Ejemplos.kt`, sustituye la línea de `nulos` por la función del desplegable.

<details>
<summary><code>nulos()</code></summary>

```kotlin
// 2. Tipos que admiten null: ?, ?. y ?:
fun nulos(): String {
    val apodo: String? = null
    val largo: Int? = apodo?.length
    val texto: String = apodo ?: "sin apodo"
    return "largo: $largo, texto: $texto"
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `val apodo: String? = null` | Un texto que puede faltar; aquí falta |
| `val largo: Int? = apodo?.length` | La longitud del apodo, o `null` si no hay apodo |
| `val texto: String = apodo ?: "sin apodo"` | El apodo o, si no hay, `"sin apodo"` |

**Comprueba que…** debajo de `2. Nulos` sale `largo: null, texto: sin apodo`.

---

## Paso 5 · Funciones

**Qué se consigue.** El tercer ejemplo: dos funciones propias, una de una línea y otra con un parámetro que tiene valor por defecto.

**Lo que hay que saber.**

- Una función dice el tipo de cada parámetro y el tipo que devuelve: `fun doble(n: Int): Int` ([apartado 8](../apuntes.md#8-kotlin-imprescindible)).
- Con `=`, la función devuelve esa expresión, sin llaves ni `return`.
- Un parámetro con **valor por defecto** (`signo: String = "!"`) se puede omitir al llamar a la función. Así son casi todos los parámetros de los composables: `modifier: Modifier = Modifier`.

**Qué hay que hacer.**

En `Ejemplos.kt`, sustituye la línea de `funciones` por el contenido del desplegable: tres funciones.

<details>
<summary><code>doble()</code>, <code>saludo()</code> y <code>funciones()</code></summary>

```kotlin
// 3. Funciones: parámetros con tipo, un valor por defecto y una función de una línea
fun doble(n: Int): Int = n * 2

fun saludo(nombre: String, signo: String = "!"): String {
    return "Hola, $nombre$signo"
}

fun funciones(): String {
    return "${doble(21)} · ${saludo("Kotlin")} · ${saludo("Compose", "?")}"
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `fun doble(n: Int): Int = n * 2` | Recibe un entero y devuelve el doble |
| `fun saludo(nombre: String, signo: String = "!"): String` | Recibe un nombre y, si se le pasa, un signo; si no, usa `"!"` |
| `${doble(21)}` | Con llaves, la plantilla de texto admite una expresión: aquí, una llamada |
| `saludo("Kotlin")` y `saludo("Compose", "?")` | La primera usa el signo por defecto; la segunda pasa el suyo |

**Comprueba que…** debajo de `3. Funciones` sale `42 · Hola, Kotlin! · Hola, Compose?`.

---

## Paso 6 · `data class`

**Qué se consigue.** El cuarto ejemplo: una clase para guardar los datos de un libro, con lo que Kotlin le da hecho.

**Lo que hay que saber.**

- Una `data class` guarda datos. Sus propiedades van entre paréntesis, cada una con `val` y su tipo ([apartado 8](../apuntes.md#8-kotlin-imprescindible)).
- Kotlin le añade tres cosas: `toString` (al meterla en un texto sale `Libro(titulo=…, paginas=…, autor=…)`), `==` (dos libros son iguales si tienen los mismos datos) y `copy` (una copia con algún dato cambiado).
- `autor: String?` admite `null`: hay libros anónimos.

**Qué hay que hacer.**

En `Ejemplos.kt`, sustituye la línea de `clases` por el contenido del desplegable: la clase `Libro` y la función.

<details>
<summary><code>Libro</code> y <code>clases()</code></summary>

```kotlin
// 4. data class: una clase para guardar datos
data class Libro(val titulo: String, val paginas: Int, val autor: String?)

fun clases(): String {
    val libro: Libro = Libro("Lazarillo", 80, null)
    val otro: Libro = libro.copy(paginas = 96)
    val iguales: Boolean = libro == Libro("Lazarillo", 80, null)
    return "$otro · iguales: $iguales"
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `data class Libro(val titulo: String, val paginas: Int, val autor: String?)` | La clase, con sus tres datos |
| `Libro("Lazarillo", 80, null)` | Crea un libro: sin `new`, como si fuera una función |
| `libro.copy(paginas = 96)` | Un libro nuevo igual que `libro`, pero con 96 páginas. `libro` no cambia |
| `libro == Libro("Lazarillo", 80, null)` | `true`: son dos objetos distintos con los mismos datos |
| `"$otro"` | Mete el libro en el texto con su `toString` |

**Comprueba que…** debajo de `4. data class` sale `Libro(titulo=Lazarillo, paginas=96, autor=null) · iguales: true`.

---

## Paso 7 · Listas y lambdas

**Qué se consigue.** El quinto ejemplo: una lista de libros, filtrada, transformada y recorrida.

**Lo que hay que saber.**

- `listOf(…)` crea una lista que no cambia, de tipo `List<Libro>` ([apartado 8](../apuntes.md#8-kotlin-imprescindible)).
- Una **lambda** es una función sin nombre, entre llaves. Con un solo parámetro, se llama `it`: en `{ it.paginas > 100 }`, `it` es cada libro.
- `filter` devuelve una lista nueva con los que cumplen la condición; `map`, una lista nueva con cada elemento transformado; `forEach` hace algo con cada uno y no devuelve nada.
- La lista `libros` va fuera de las funciones, para usarla también en el paso siguiente.

**Qué hay que hacer.**

En `Ejemplos.kt`, sustituye la línea de `listas` por el contenido del desplegable: la lista y la función.

<details>
<summary><code>libros</code> y <code>listas()</code></summary>

```kotlin
// 5. Listas y lambdas: filter, map y forEach
val libros: List<Libro> = listOf(
    Libro("Lazarillo", 80, null),
    Libro("Quijote", 1200, "Cervantes"),
    Libro("Platero", 150, "Juan Ramón Jiménez")
)

fun listas(): String {
    val largos: List<Libro> = libros.filter { it.paginas > 100 }
    val titulos: List<String> = largos.map { it.titulo }
    var total: Int = 0
    libros.forEach { total += it.paginas }
    return "largos: $titulos · total: $total páginas"
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `libros.filter { it.paginas > 100 }` | Los libros de más de 100 páginas: Quijote y Platero |
| `largos.map { it.titulo }` | De cada libro, su título: una `List<String>` |
| `libros.forEach { total += it.paginas }` | Suma las páginas de todos: 80 + 1200 + 150 |
| `"$titulos"` | Una lista dentro de un texto sale entre corchetes: `[Quijote, Platero]` |

**Comprueba que…** debajo de `5. Listas y lambdas` sale `largos: [Quijote, Platero] · total: 1430 páginas`.

---

## Paso 8 · `when`

**Qué se consigue.** El sexto ejemplo: cada libro clasificado como corto, medio o largo.

**Lo que hay que saber.**

- `when` elige el **primer caso que se cumple**, de arriba abajo; `else` es el caso de «ninguno de los anteriores» ([apartado 8](../apuntes.md#8-kotlin-imprescindible)).
- `when` devuelve un valor: aquí, el de la función `categoria`.
- `joinToString { … }` junta en un texto todos los elementos de la lista, separados por `, `; la lambda dice qué texto sale de cada uno.

**Qué hay que hacer.**

En `Ejemplos.kt`, sustituye la línea de `decisiones` por el contenido del desplegable.

<details>
<summary><code>categoria()</code> y <code>decisiones()</code></summary>

```kotlin
// 6. when: elegir según una condición
fun categoria(paginas: Int): String = when {
    paginas < 100 -> "corto"
    paginas < 500 -> "medio"
    else -> "largo"
}

fun decisiones(): String {
    return libros.joinToString { "${it.titulo}: ${categoria(it.paginas)}" }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `paginas < 100 -> "corto"` | Un caso: la condición, `->` y lo que devuelve |
| `paginas < 500 -> "medio"` | Solo se mira si el caso anterior no se cumplió: de 100 a 499 |
| `else -> "largo"` | Todo lo demás |
| `libros.joinToString { "${it.titulo}: ${categoria(it.paginas)}" }` | Un texto con el título y la categoría de cada libro |

**Comprueba que…** debajo de `6. when` sale `Lazarillo: corto, Quijote: largo, Platero: medio`, y ya no queda ningún `pendiente` en la vista previa.

---

## Paso 9 · En el emulador, y los errores de Kotlin

**Qué se consigue.** La pantalla funcionando en el emulador, y saber leer dos errores típicos de Kotlin.

**Lo que hay que saber.**

- La vista previa y el emulador ejecutan el mismo código: la pantalla tiene que verse igual ([apartado 4](../apuntes.md#4-el-flujo-de-trabajo)).
- Kotlin comprueba al compilar que un `val` no se cambia y que un valor que puede ser `null` no se usa sin `?.` o `?:`. Son errores de compilación: se leen como en `hola` ([apartado 5](../apuntes.md#5-leer-un-error)).

**Qué hay que hacer.**

1. Elige el **Pixel 9** y pulsa ▶.
2. En `variables()`, cambia `var edad` por `val edad`. Pon el ratón encima de lo que sale en rojo y lee el aviso. Vuelve a dejar `var`.
3. En `nulos()`, cambia `apodo?.length` por `apodo.length`. Lee el aviso. Vuelve a dejar `?.`.

**Comprueba que…**

- el emulador muestra los seis ejemplos con los mismos textos que la vista previa;
- con `val edad`, la línea `edad = edad + 1` sale en rojo con `'val' cannot be reassigned.`;
- con `apodo.length`, sale en rojo con `Only safe (?.) or non-null asserted (!!.) calls are allowed on a nullable receiver of type 'String?'.`;
- al dejarlo como estaba, no queda nada en rojo.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| La vista previa no sale | Elige **Split** arriba a la derecha del editor de `MainActivity.kt` y pulsa **Build & Refresh** (paso 2) |
| La vista previa dice que está desactualizada | Pulsa **Build & Refresh** otra vez |
| `Column`, `FontWeight` o `dp` salen en rojo | Falta su `import`: cursor encima y `Alt + Intro` (paso 2) |
| `Conflicting overloads` o `Redeclaration` | La función está dos veces: se añadió la nueva sin borrar la línea de `pendiente` |
| `Unresolved reference 'Libro'` en el paso 7 | Falta la `data class Libro` del paso 6 |
| `Unresolved reference 'KotlinbasicoTheme'` | El proyecto no se llamó `kotlin-basico` en el asistente: deja el nombre del tema que hay en tu `ui.theme/Theme.kt` |
| `Ejemplos.kt` aparece con otro `package` o en `ui.theme` | Se creó en otra carpeta: arrástralo a `dam.kotlinbasico` y pulsa **Refactor** (paso 2) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `kotlin-basico` está creado con el asistente (paso 1) |  |
| La vista previa muestra los seis títulos con `pendiente` (paso 2) |  |
| `1. val y var`: `Ada tiene 37 años` (paso 3) |  |
| `2. Nulos`: `largo: null, texto: sin apodo` (paso 4) |  |
| `3. Funciones`: `42 · Hola, Kotlin! · Hola, Compose?` (paso 5) |  |
| `4. data class`: `Libro(titulo=Lazarillo, paginas=96, autor=null) · iguales: true` (paso 6) |  |
| `5. Listas y lambdas`: `largos: [Quijote, Platero] · total: 1430 páginas` (paso 7) |  |
| `6. when`: `Lazarillo: corto, Quijote: largo, Platero: medio` (paso 8) |  |
| El emulador muestra lo mismo, y se han leído los errores de `val` y de `?.` (paso 9) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el código. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Añade un séptimo ejemplo, `7. Con autor`, que muestre los títulos de los libros que **tienen autor**.

**Pista.** Dos pasos sobre `libros`: quedarse con los que cumplen una condición (el autor no es `null`) y, de cada uno, sacar el título. Después, una línea más en `PantallaKotlin`.

**Debe salir** en la vista previa, debajo de `7. Con autor`: `[Quijote, Platero]`.

<details>
<summary>Solución</summary>

En `Ejemplos.kt`:

```kotlin
fun conAutor(): String {
    val titulos: List<String> = libros.filter { it.autor != null }.map { it.titulo }
    return "$titulos"
}
```

En `PantallaKotlin`, debajo del ejemplo 6:

```kotlin
        Ejemplo("7. Con autor", conAutor())
```

- `filter` se queda con los libros cuyo autor no es `null`, y `map` saca su título: dos lambdas seguidas, una detrás de otra.
- La pantalla no cambia de forma: solo tiene un `Ejemplo` más, porque cada ejemplo es una pieza con nombre.

</details>

---

## Más práctica

Tres ejercicios cortos sobre el proyecto terminado. Primero se hacen sin mirar; la respuesta está en el desplegable.

### 1. Los límites de `when`

Sin ejecutar nada: ¿qué devuelven `categoria(99)`, `categoria(100)` y `categoria(500)`? Compruébalo cambiando las páginas del Lazarillo en la lista `libros`.

<details>
<summary>Respuesta</summary>

`"corto"`, `"medio"` y `"largo"`. `when` mira los casos de arriba abajo y se queda con el primero que se cumple: 100 no es menor que 100, pero sí que 500; 500 no cumple ninguno de los dos y cae en `else`. Vuelve a dejar 80 páginas.

</details>

### 2. Buscar uno: `find`

Cambia el cuerpo de `conAutor()` (el del «Hazlo tú») por `return libros.find { it.autor == null }?.titulo ?: "ninguno"`. ¿Qué sale? ¿Y si se busca `it.autor == "Tolkien"`?

<details>
<summary>Respuesta</summary>

Sale `Lazarillo`: `find` devuelve el **primer** libro que cumple la condición, o `null` si no hay ninguno; por eso su tipo es `Libro?` y hace falta `?.titulo`. Con `"Tolkien"` no hay ninguno: `find` da `null`, `?.titulo` también, y `?:` pone `"ninguno"`.

</details>

### 3. Quitar el `?`

En `nulos()`, cambia `val apodo: String? = null` por `val apodo: String = null`. ¿Qué dice el aviso en rojo?

<details>
<summary>Respuesta</summary>

Dice `Null cannot be a value of a non-null type 'String'.`: sin `?`, un `String` nunca puede ser `null`, y Kotlin lo comprueba al compilar. Así, la mayoría de los fallos por un valor que falta se ven antes de ejecutar la app. Vuelve a poner el `?`.

</details>

---

## Para ampliar

- **Kotlin Playground** ([play.kotlinlang.org](https://play.kotlinlang.org)) ejecuta Kotlin en el navegador, sin proyecto: sirve para probar una línea suelta.
- **Dónde consultar:** los [apuntes de la UD1](../apuntes.md), apartado 8, con las referencias a los libros al final (McGraw-Hill, unidad 1, «El lenguaje Kotlin»).
