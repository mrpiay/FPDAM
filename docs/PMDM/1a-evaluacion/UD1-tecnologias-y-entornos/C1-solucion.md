# PMDM · Cuestionario C1 · soluciones

Los errores de compilación y los avisos de Lint son los reales: los que da Gradle al compilar y al revisar el código, en una copia del proyecto terminado de la actividad o de la semana de valora que dice la pregunta, con el cambio que pide; la ruta de cada error es la de la copia en `C:\dam\pmdm\c1`. Lo que se ve en el emulador es lo que dicen los «Comprueba que…» de las actividades y de la guía de valora.

## Cuestiones sobre las actividades y el proyecto

### Las actividades

**1.** De [A11, paso 5](actividades/A11-hola.md#paso-5--cambiar-el-texto-y-volver-a-ejecutar), `MainActivity.kt`: la llamada a `Greeting` desde `onCreate`, el composable `Greeting` y su vista previa. `Greeting(name: String, modifier: Modifier = Modifier)` no devuelve nada; `innerPadding` es el `PaddingValues` que da el `Scaffold`.

```kotlin
                    Greeting(
                        name = "Android",
                        modifier = Modifier.padding(innerPadding)
                    )
```

```kotlin
@Composable
fun Greeting(name: String, modifier: Modifier = Modifier) {
    Text(
        text = "Hola, $name",
        modifier = modifier
    )
}

@Preview(showBackground = true)
@Composable
fun GreetingPreview() {
    HolaTheme {
        Greeting("Android")
    }
}
```

En una copia del proyecto terminado de A11, cambia en `onCreate` `name = "Android",` por `name = "Kotlin",`. Pulsa ▶ y mira también la vista previa (*Split*).

- a) ¿Qué dice el emulador y qué dice la vista previa? ¿Por qué no dicen lo mismo?
- b) ¿Qué hace el `$` de `"Hola, $name"`? ¿Qué saldría con `"Hola, name"`?
- c) ¿Para qué se pasa `Modifier.padding(innerPadding)`, y por qué `Greeting` tiene `modifier` con un valor por defecto?

**Respuesta.**

- a) El emulador dice **Hola, Kotlin**; la vista previa sigue diciendo **Hola, Android**. Son dos llamadas distintas a la misma función: `onCreate` llama a `Greeting` con `name = "Kotlin"`, y `GreetingPreview` hace la suya, `Greeting("Android")`. Cada llamada pasa su propio valor, y solo se ha cambiado la de `onCreate`.
- b) Mete el valor de `name` dentro del texto: es una plantilla de texto. Sin el `$`, `name` es una palabra más, y saldría **Hola, name** tanto en el emulador como en la vista previa.
- c) `innerPadding` es el margen que deja el `Scaffold` para que el texto no quede debajo de la barra de estado; `Greeting` lo recibe en `modifier` y se lo pasa al `Text`. El valor por defecto, `Modifier`, deja llamar a `Greeting` sin modificador, como hace la vista previa con `Greeting("Android")`.

([A11, paso 5](actividades/A11-hola.md#paso-5--cambiar-el-texto-y-volver-a-ejecutar) y [«Hazlo tú»](actividades/A11-hola.md#hazlo-tú); [UD1, apartado 3](apuntes.md#3-un-proyecto-de-android) y [apartado 8](apuntes.md#8-kotlin-imprescindible).)

**2.** De [A11](actividades/A11-hola.md#3-sin-composable), `MainActivity.kt`, la función `Greeting` de la pregunta anterior. `Text` es el composable de Material 3 que dibuja un texto.

```kotlin
@Composable
fun Greeting(name: String, modifier: Modifier = Modifier) {
```

En una copia del proyecto terminado de A11, borra la línea `@Composable` que hay encima de `fun Greeting`. Pon el ratón encima de `Text`, que sale en rojo, y pulsa ▶. Copia las dos líneas `e:` de la ventana **Build**.

- a) ¿A qué apunta cada error, por su línea y su columna, y qué dice cada uno?
- b) ¿Por qué `Text` no se puede llamar desde `Greeting` sin `@Composable`? ¿Qué convierte a `Greeting` en un trozo de pantalla?
- c) Mientras dura el error, ¿qué se ve en el emulador, y por qué?

**Respuesta.**

- a) No compila, y salen dos errores:

  ```
  e: file:///C:/dam/pmdm/c1/hola/app/src/main/java/dam/hola/MainActivity.kt:33:5 Functions which invoke @Composable functions must be marked with the @Composable annotation
  e: file:///C:/dam/pmdm/c1/hola/app/src/main/java/dam/hola/MainActivity.kt:34:5 @Composable invocations can only happen from the context of a @Composable function
  ```

  Al borrar una línea, las de debajo suben una. El primero apunta a la línea 33, columna 5: el nombre `Greeting`, en `fun Greeting`; dice que una función que llama a composables tiene que llevar `@Composable`. El segundo apunta a la línea 34, columna 5: el `Text` de dentro de `Greeting`; dice que un composable solo se puede llamar desde otro composable. Es el mismo aviso que sale en el editor al poner el ratón encima de `Text`. Los dos son el mismo problema, visto desde la función y desde la llamada.
- b) `Text` es un composable, y un composable solo se puede llamar desde otro composable: Compose tiene que saber que esa función dibuja un trozo de pantalla para poder dibujarla y volver a dibujarla. Lo que convierte `Greeting` en un trozo de pantalla es precisamente `@Composable`; sin esa marca es una función normal de Kotlin, y desde ella no se puede dibujar nada.
- c) Sigue la última versión que compiló bien, la de antes del cambio: con un error de compilación no se genera la app nueva, y no se instala nada.

([A11, «Más práctica» 3](actividades/A11-hola.md#3-sin-composable) y [paso 6](actividades/A11-hola.md#paso-6--provocar-un-error-y-leerlo); [UD1, apartado 3](apuntes.md#3-un-proyecto-de-android) y [apartado 5](apuntes.md#5-leer-un-error).)

**3.** De [A12, paso 1](actividades/A12-tecnologias-moviles.md#paso-1--abrir-dispositivo-y-ejecutarlo-en-el-pixel-9), `MainActivity.kt` de `dispositivo`: el principio de `PantallaDispositivo` y la pieza `Tipo`. `pantalla` es la `Configuration` que da `LocalConfiguration.current`, y sus propiedades `smallestScreenWidthDp`, `screenWidthDp` y `screenHeightDp` son `Int`; `Tipo(anchoMinimoDp: Int)` no devuelve nada.

```kotlin
    val pantalla = LocalConfiguration.current
```

```kotlin
        Tipo(anchoMinimoDp = pantalla.smallestScreenWidthDp)
```

```kotlin
// Móvil o tableta, según el lado más corto de la pantalla
@Composable
fun Tipo(anchoMinimoDp: Int) {
    val tipo = if (anchoMinimoDp >= 600) "Tableta" else "Móvil"
    Text(text = tipo, style = MaterialTheme.typography.headlineMedium)
}
```

En una copia de `dispositivo`, cambia `pantalla.smallestScreenWidthDp` por `pantalla.screenWidthDp` en la llamada a `Tipo`. Ejecútala en el Pixel 9, mira el tipo y la línea **Pantalla**, y gira el emulador.

- a) ¿Qué tipo sale en vertical y cuál en horizontal? ¿Por qué cambia?
- b) ¿Por qué la actividad usa el ancho más pequeño, y no el ancho, para decidir si es un móvil o una tableta?
- c) La app no tiene ningún botón para volver a leer la pantalla. ¿Por qué se pone al día al girar?

**Respuesta.**

- a) En vertical sale **Móvil**: el ancho del Pixel 9 es de 411 dp, menos de 600. En horizontal sale **Tableta**: al girar, el ancho y el alto se intercambian, y el ancho pasa a ser el lado largo de la pantalla, mucho más de 600 dp (la línea **Pantalla** lo muestra). Con `screenWidthDp`, el mismo móvil cambia de tipo según cómo se sujete.
- b) El ancho más pequeño es el lado corto de la pantalla, y **no cambia al girar**: en el Pixel 9 es siempre 411 dp, y en la Pixel Tablet, 800 dp. Por eso es lo que usa Android para decidir si un dispositivo es una tableta (600 dp o más).
- c) Al girar, Android destruye la actividad y crea otra, que vuelve a dibujar la pantalla: `PantallaDispositivo` se ejecuta otra vez y `LocalConfiguration.current` da la configuración nueva, con el ancho y el alto intercambiados.

([A12, paso 1](actividades/A12-tecnologias-moviles.md#paso-1--abrir-dispositivo-y-ejecutarlo-en-el-pixel-9), [paso 3](actividades/A12-tecnologias-moviles.md#paso-3--una-tableta-con-más-memoria-pixel-tablet) y [paso 4](actividades/A12-tecnologias-moviles.md#paso-4--girar-el-dispositivo); [UD1, apartado 7](apuntes.md#7-perfiles-de-dispositivo-y-emuladores) y [apartado 11](apuntes.md#11-el-ciclo-de-vida-de-una-actividad).)

**4.** De [A12, paso 1](actividades/A12-tecnologias-moviles.md#paso-1--abrir-dispositivo-y-ejecutarlo-en-el-pixel-9), `MainActivity.kt` de `dispositivo`: `leerRamGb` y la línea que la muestra. `leerRamGb(context: Context): Double` devuelve la RAM en GB; `memoria` es un `ActivityManager.MemoryInfo`, y su propiedad `totalMem`, un `Long` con la RAM en bytes; `ramGb` es el `Double` que devuelve `leerRamGb`.

```kotlin
// La memoria RAM total, en GB, que pregunta al sistema
fun leerRamGb(context: Context): Double {
    val memoria = ActivityManager.MemoryInfo()
    context.getSystemService(ActivityManager::class.java).getMemoryInfo(memoria)
    return memoria.totalMem / 1_073_741_824.0
}
```

```kotlin
        Dato("RAM", "%.1f GB".format(ramGb))
```

En una copia de `dispositivo`, quita el `.0` del final de `1_073_741_824.0` y pulsa ▶. Copia la línea `e:` de la ventana **Build**.

- a) ¿Qué es `1_073_741_824`, y para qué sirven los `_`?
- b) ¿Por qué no compila sin el `.0`? ¿Qué tipo tiene `memoria.totalMem / 1_073_741_824` y cuál espera la función?
- c) ¿Qué hace `context.getSystemService(ActivityManager::class.java)`? Según el [paso 5](actividades/A12-tecnologias-moviles.md#paso-5--nativa-o-multiplataforma), ¿por qué esta línea hace de `dispositivo` una app que solo funciona en Android?

**Respuesta.**

- a) Es 1024 × 1024 × 1024, los bytes de un GB: `totalMem` da la RAM en bytes, y al dividir sale en GB. Los `_` solo separan las cifras para leer el número; Kotlin los ignora.
- b) No compila:

  ```
  e: file:///C:/dam/pmdm/c1/dispositivo/app/src/main/java/dam/dispositivo/MainActivity.kt:70:12 Return type mismatch: expected 'Double', actual 'Long'.
  ```

  `totalMem` es un `Long`, y `1_073_741_824`, sin decimales, es un número entero: la división de dos enteros da otro entero, un `Long`, sin decimales. La función dice que devuelve un `Double`, y Kotlin no convierte un tipo en otro por su cuenta. Con el `.0`, el divisor es un `Double` y la división da un `Double`, con los decimales que luego muestra `"%.1f GB"`.
- c) Pide a Android el servicio que conoce la memoria, `ActivityManager`, y `getMemoryInfo(memoria)` rellena `memoria` con los datos. `ActivityManager` es una clase de Android, como `Build` y `LocalConfiguration`: una app nativa de Android llega directamente a todo lo que ofrece el sistema, pero ese código solo existe en Android. En un iPhone habría que escribir la app otra vez, con las clases de iOS.

([A12, paso 1](actividades/A12-tecnologias-moviles.md#paso-1--abrir-dispositivo-y-ejecutarlo-en-el-pixel-9) y [paso 5](actividades/A12-tecnologias-moviles.md#paso-5--nativa-o-multiplataforma); [UD1, apartado 1](apuntes.md#1-nativo-y-multiplataforma) y [apartado 8](apuntes.md#8-kotlin-imprescindible).)

**5.** De [A13, paso 4](actividades/A13-kotlin-imprescindible.md#paso-4--los-nulos---y-), `Ejemplos.kt` de `kotlin-basico`. `nulos(): String` devuelve el texto que muestra la pantalla debajo de `2. Nulos`.

```kotlin
// 2. Tipos que admiten null: ?, ?. y ?:
fun nulos(): String {
    val apodo: String? = null
    val largo: Int? = apodo?.length
    val texto: String = apodo ?: "sin apodo"
    return "largo: $largo, texto: $texto"
}
```

En una copia de `kotlin-basico`, cambia `val largo: Int? = apodo?.length` por `val largo: Int = apodo?.length` y pulsa ▶. Copia la línea `e:` de la ventana **Build**.

- a) ¿Por qué no compila? ¿Por qué `apodo?.length` es un `Int?` y no un `Int`?
- b) ¿Por qué `texto` sí puede ser `String`, sin `?`?
- c) Con el código de la actividad, la pantalla dice `largo: null, texto: sin apodo`. ¿Qué diría con `val apodo: String? = "Ada"`, y por qué?

**Respuesta.**

- a) No compila:

  ```
  e: file:///C:/dam/pmdm/c1/kotlin-basico/app/src/main/java/dam/kotlinbasico/Ejemplos.kt:16:22 Initializer type mismatch: expected 'Int', actual 'Int?'.
  ```

  `apodo` es un `String?`, puede ser `null`. `apodo?.length` es una llamada segura: si `apodo` es `null`, no falla, sino que da `null`. Por eso su resultado puede ser un número o `null`, un `Int?`, y no cabe en un `Int`, que nunca puede ser `null`. Kotlin lo comprueba al compilar.
- b) Porque el operador Elvis, `?:`, da el valor de la izquierda o, si es `null`, el de la derecha, `"sin apodo"`, que nunca es `null`. El resultado siempre es un texto.
- c) `largo: 3, texto: Ada`. Con un apodo, `apodo?.length` es su longitud, 3, y `?:` se queda con el valor de la izquierda, `Ada`: el de la derecha solo se usa cuando falta el apodo.

([A13, paso 4](actividades/A13-kotlin-imprescindible.md#paso-4--los-nulos---y-), [paso 9](actividades/A13-kotlin-imprescindible.md#paso-9--en-el-emulador-y-los-errores-de-kotlin) y [«Más práctica» 3](actividades/A13-kotlin-imprescindible.md#3-quitar-el-); [UD1, apartado 8](apuntes.md#8-kotlin-imprescindible).)

**6.** De [A13, paso 6](actividades/A13-kotlin-imprescindible.md#paso-6--data-class), `Ejemplos.kt` de `kotlin-basico`. `libro` y `otro` son `Libro`; `iguales`, un `Boolean`, y `clases(): String` devuelve el texto que sale debajo de `4. data class`: `Libro(titulo=Lazarillo, paginas=96, autor=null) · iguales: true`.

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

En una copia de `kotlin-basico`, quita la palabra `data` de la primera línea, para que quede `class Libro(…)`, y pulsa ▶. Copia la línea `e:` de la ventana **Build**.

- a) ¿Por qué deja de compilar, y en qué línea?
- b) ¿Qué tres cosas añade Kotlin a una `data class`? ¿Cuál de ellas hace que salga `Libro(titulo=Lazarillo, …)` y cuál que `iguales` sea `true`?
- c) Después de `libro.copy(paginas = 96)`, ¿cuántas páginas tiene `libro`? ¿Por qué?

**Respuesta.**

- a) No compila, por la línea de `copy`:

  ```
  e: file:///C:/dam/pmdm/c1/kotlin-basico/app/src/main/java/dam/kotlinbasico/Ejemplos.kt:37:29 Unresolved reference 'copy'.
  ```

  `copy` no es de cualquier clase: lo añade Kotlin solo a las `data class`. La línea de `data class Libro` sigue siendo correcta como clase normal, y la que falla es la que usa algo que ya no existe.
- b) `toString`, `==` y `copy`. `toString` hace que, al meter `otro` en el texto, salga `Libro(titulo=Lazarillo, paginas=96, autor=null)`, con sus datos. `==` compara los datos, y por eso `iguales` es `true`, aunque son dos objetos distintos. En una clase normal, `==` compararía si son el mismo objeto, y el texto sería un nombre con un código, sin los datos.
- c) Sigue con 80. `copy` crea un libro **nuevo**, igual que `libro` pero con 96 páginas; `libro` no cambia, y sus propiedades son `val`.

([A13, paso 6](actividades/A13-kotlin-imprescindible.md#paso-6--data-class); [UD1, apartado 8](apuntes.md#8-kotlin-imprescindible).)

**7.** De [A13, paso 7](actividades/A13-kotlin-imprescindible.md#paso-7--listas-y-lambdas) y [paso 8](actividades/A13-kotlin-imprescindible.md#paso-8--when), `Ejemplos.kt` de `kotlin-basico`. `libros` es una `List<Libro>` con Lazarillo (80 páginas), Quijote (1200) y Platero (150); `largos` es una `List<Libro>`; `titulos`, una `List<String>`; `total`, un `Int`, y `categoria(paginas: Int): String` devuelve `"corto"`, `"medio"` o `"largo"`.

```kotlin
    val largos: List<Libro> = libros.filter { it.paginas > 100 }
    val titulos: List<String> = largos.map { it.titulo }
    var total: Int = 0
    libros.forEach { total += it.paginas }
```

```kotlin
fun categoria(paginas: Int): String = when {
    paginas < 100 -> "corto"
    paginas < 500 -> "medio"
    else -> "largo"
}
```

- a) ¿Qué es `it` en cada una de las tres lambdas? ¿Qué devuelve cada una de las tres funciones, `filter`, `map` y `forEach`?
- b) ¿Por qué `total` es `var` y no `val`?
- c) Platero tiene 150 páginas, que también es menos de 500 y no es menos de 100. ¿Por qué `when` le da `"medio"`? ¿Qué pasaría si `paginas < 500 -> "medio"` fuera la primera línea?

**Respuesta.**

- a) En las tres, `it` es cada libro de la lista, uno detrás de otro: es el nombre del parámetro cuando la lambda tiene uno solo. `filter` devuelve una lista nueva con los libros que cumplen la condición (Quijote y Platero); `map`, una lista nueva con lo que da la lambda para cada uno, sus títulos (`[Quijote, Platero]`); `forEach` hace algo con cada libro y no devuelve nada.
- b) Porque cambia: empieza en 0 y la lambda de `forEach` le suma las páginas de cada libro. Un `val` no se puede volver a asignar, y `total += …` no compilaría.
- c) `when` mira los casos de arriba abajo y se queda con el **primero** que se cumple: 150 no es menor que 100, así que pasa al segundo, que sí se cumple, y ya no mira más. Si `paginas < 500 -> "medio"` fuera la primera línea, también el Lazarillo, con 80 páginas, sería `"medio"`: `"corto"` no saldría nunca.

([A13, paso 7](actividades/A13-kotlin-imprescindible.md#paso-7--listas-y-lambdas), [paso 8](actividades/A13-kotlin-imprescindible.md#paso-8--when) y [«Más práctica» 1](actividades/A13-kotlin-imprescindible.md#1-los-límites-de-when); [UD1, apartado 8](apuntes.md#8-kotlin-imprescindible).)

**8.** De [A14, paso 2](actividades/A14-anatomia-de-una-app.md#paso-2--el-manifiesto-componentes-y-permisos), el permiso de `AndroidManifest.xml` de `faro`, y `vibrar`, de `PantallaFaro.kt`. `vibrar(context: Context)` no devuelve nada; `vibrador` es el `Vibrator` del sistema, y `VibrationEffect.createOneShot(300, VibrationEffect.DEFAULT_AMPLITUDE)` crea una vibración de 300 milisegundos.

```xml
    <uses-permission android:name="android.permission.VIBRATE" />
```

```kotlin
// Hace vibrar el móvil 300 milisegundos. Necesita el permiso VIBRATE y la API 26
fun vibrar(context: Context) {
    val vibrador = context.getSystemService(Vibrator::class.java)
    vibrador.vibrate(VibrationEffect.createOneShot(300, VibrationEffect.DEFAULT_AMPLITUDE))
}
```

En una copia de `faro`, borra la línea del permiso del manifiesto. Abre `PantallaFaro.kt` y pon el ratón encima de `vibrador.vibrate`, que sale en rojo. Pulsa ▶ y, en el emulador, pulsa **Señal**.

- a) ¿Qué dice el aviso? ¿Compila la app, y se instala en el emulador?
- b) ¿Qué pasa al pulsar **Señal**, y por qué?
- c) `VIBRATE` es un permiso normal. ¿Qué quiere decir? ¿Pregunta algo Android a la persona al instalar `faro`?

**Respuesta.**

- a) El aviso dice `Missing permissions required by Vibrator.vibrate: android.permission.VIBRATE`. Es un aviso de Lint, la revisión del código de Android Studio, no un error del compilador: la app compila y se instala. Al revisarla con Gradle (`lintDebug`), sale así:

  ```
  C:\dam\pmdm\c1\faro\app\src\main\java\dam\faro\PantallaFaro.kt:65: Error: Missing permissions required by Vibrator.vibrate: android.permission.VIBRATE [MissingPermission]
  ```

- b) La app se cierra. Sin el permiso en el manifiesto, Android no deja vibrar: al llamar a `vibrate`, lanza un error de seguridad (`SecurityException`), y la app falla al funcionar. Es un error de ejecución: el código es correcto, pero le falta algo que solo se comprueba con la app en marcha.
- c) Que Android lo concede al instalar la app, sin preguntar nada: basta con declararlo en el manifiesto. Los permisos peligrosos (cámara, ubicación, micrófono), en cambio, además se piden a la persona con la app en marcha.

([A14, paso 2](actividades/A14-anatomia-de-una-app.md#paso-2--el-manifiesto-componentes-y-permisos) y [«Si algo falla»](actividades/A14-anatomia-de-una-app.md#si-algo-falla); [UD1, apartado 9](apuntes.md#9-el-manifiesto-y-los-permisos).)

**9.** De [A14, paso 4](actividades/A14-anatomia-de-una-app.md#paso-4--la-actividad-y-su-ciclo-de-vida), `MainActivity.kt` de `faro`: la lista de momentos y uno de los métodos del ciclo de vida. `eventos` es una `SnapshotStateList<String>`, la lista de Compose que se dibuja en **Ciclo de vida**, y `onStart()` no recibe ni devuelve nada.

```kotlin
// Los momentos del ciclo de vida, en orden. La lista está fuera de la actividad
// para que no se pierda cuando Android destruye la actividad y la vuelve a crear
val eventos = mutableStateListOf<String>()
```

```kotlin
    override fun onStart() {
        super.onStart()
        eventos.add("onStart")
    }
```

En una copia de `faro`, borra la línea `super.onStart()`, pon el ratón encima de `onStart`, que sale en rojo, y pulsa ▶.

- a) ¿Qué dice el aviso? ¿Compila? ¿Qué pasa al abrirse la app en el emulador?
- b) ¿Qué hacen `override` y `super.onStart()`? ¿Quién llama a `onStart`, y cuándo?
- c) ¿Por qué la lista se ve en la pantalla sin que ninguna línea la vuelva a dibujar?

**Respuesta.**

- a) El aviso, de Lint, dice que el método tiene que llamar al de la clase madre. La app compila (el compilador de Kotlin no lo comprueba) y se instala, pero se cierra nada más abrirse: Android comprueba que `onStart` ha llamado a `super.onStart()` y, si no, lanza un error. Al revisarla con Gradle (`lintDebug`), sale así:

  ```
  C:\dam\pmdm\c1\faro\app\src\main\java\dam\faro\MainActivity.kt:33: Error: Overriding method should call super.onStart [MissingSuperCall]
  ```

- b) `override` sustituye el método `onStart` de `ComponentActivity` por uno propio; Android lo sigue llamando igual, cuando la actividad va a verse (después de `onCreate` y, al volver a la app, después de `onRestart`). `super.onStart()` ejecuta el método original, lo que Android necesita que pase en ese momento; después, la línea propia apunta el momento en la lista.
- c) `eventos` es una lista de Compose (`mutableStateListOf`): la pantalla la vigila, y al añadirle algo con `add` se vuelve a dibujar sola, con una línea más.

([A14, paso 4](actividades/A14-anatomia-de-una-app.md#paso-4--la-actividad-y-su-ciclo-de-vida); [UD1, apartado 11](apuntes.md#11-el-ciclo-de-vida-de-una-actividad).)

### valora

**10.** De la [semana 1](../proyectos/valora/guia.md#semana-1--qué-es-valora-y-su-proyecto) de valora: unas líneas de `app/build.gradle.kts` y la vista previa de `MainActivity.kt`, en `valora-pasos\semana01`. `ValoraTheme` es el tema que creó el asistente, en `ui.theme`; `Greeting(name: String, modifier: Modifier = Modifier)` muestra `"Hola, $name"`.

```kotlin
    defaultConfig {
        applicationId = "dam.valora"
        minSdk = 24
        targetSdk = 37
```

```kotlin
@Preview(showBackground = true)
@Composable
fun GreetingPreview() {
    ValoraTheme {
        Greeting("Android")
    }
}
```

- a) ¿De qué campo del asistente sale `applicationId = "dam.valora"`, y de cuál el nombre `ValoraTheme`?
- b) ¿Por qué al ejecutar una copia de `valora-pasos` el emulador no tiene dos apps valora, sino una? ¿Qué pasa con la app propia?
- c) ¿Qué dice la vista previa y qué dice el emulador, y por qué?
- d) Según `minSdk = 24`, ¿en qué versiones de Android se instala valora? ¿Funciona en un iPhone? ¿Por qué?

**Respuesta.**

- a) `applicationId` sale del **Package name**, `dam.valora`; `ValoraTheme`, del **Name**, `valora`, que también es el nombre bajo el icono.
- b) Porque la copia tiene el mismo `applicationId`, y en un móvil no puede haber dos apps con el mismo: al pulsar ▶, la copia se instala **en lugar** de la app propia. Al volver a ejecutar el proyecto propio, se instala otra vez el suyo.
- c) La vista previa dice **Hola, Android**, y el emulador, **Hola, valora**: en `onCreate` se cambió `name = "valora"`, pero `GreetingPreview` hace su propia llamada, con `"Android"`.
- d) Se instala desde Android 7.0 (API 24) en adelante; en un dispositivo con una API menor, no. No funciona en un iPhone: valora es una app nativa de Android, escrita en Kotlin con Compose, y solo funciona en Android.

([semana 1](../proyectos/valora/guia.md#semana-1--qué-es-valora-y-su-proyecto) y [«Cómo se trabaja con la plantilla»](../proyectos/valora/guia.md#cómo-se-trabaja-con-la-plantilla); [UD1, apartado 1](apuntes.md#1-nativo-y-multiplataforma), [apartado 3](apuntes.md#3-un-proyecto-de-android) y [apartado 12](apuntes.md#12-los-niveles-de-api).)

**11.** De la [semana 2](../proyectos/valora/guia.md#semana-2--una-pantalla-fija-con-sus-recursos) de valora, `Valoracion.kt`. `Valoracion` tiene tres propiedades `Int`; `estrellas(nota: Int): String` devuelve las estrellas de una nota, y `ejemplo` es una `Valoracion`.

```kotlin
// Una valoración: una nota de 1 a 5 para cada categoría
data class Valoracion(val docente: Int, val materiales: Int, val clases: Int)

// Las estrellas de una nota, en texto: con un 4, «★★★★☆»
fun estrellas(nota: Int): String = "★".repeat(nota) + "☆".repeat(5 - nota)

// Una valoración de ejemplo, para la pantalla fija
val ejemplo: Valoracion = Valoracion(docente = 4, materiales = 3, clases = 5)
```

En una copia recién hecha de la semana 2, cambia `docente = 4` por `docente = 6` y pulsa ▶.

- a) ¿Compila? ¿Qué pasa al abrirse valora en el emulador?
- b) ¿Por qué? ¿Qué vale `5 - nota` con un 6, y qué hace `repeat` con él?
- c) ¿Para qué sirven los nombres de `Valoracion(docente = 4, materiales = 3, clases = 5)`? ¿Por qué `estrellas` es una función normal y no un composable?

**Respuesta.**

- a) Compila, porque `6` es un `Int` como cualquier otro, pero valora se cierra nada más abrirse: es un error de ejecución.
- b) Con un 6, `5 - nota` vale −1, y `repeat` no puede repetir un texto un número negativo de veces: lanza un error (al probar `estrellas(6)` en una prueba local sale `IllegalArgumentException: Count 'n' must be non-negative, but was -1.`). Como la pantalla llama a `estrellas` al dibujarse, la app falla al abrirse. `estrellas` da por hecho que la nota va de 1 a 5, como dice el comentario de `Valoracion`.
- c) Los argumentos con nombre dicen a qué propiedad va cada número: se lee sin mirar la clase y no se pueden cruzar el docente y las clases. `estrellas` es una función normal porque no dibuja nada: recibe un número y devuelve un texto. El composable `Nota` es el que la usa para dibujar. Así se puede leer y probar sin pantalla.

([semana 2](../proyectos/valora/guia.md#semana-2--una-pantalla-fija-con-sus-recursos); [A13, paso 6](actividades/A13-kotlin-imprescindible.md#paso-6--data-class); [UD1, apartado 5](apuntes.md#5-leer-un-error) y [apartado 8](apuntes.md#8-kotlin-imprescindible).)

**12.** De la [semana 2](../proyectos/valora/guia.md#semana-2--una-pantalla-fija-con-sus-recursos) de valora: dos líneas de `res/values/strings.xml` y la pieza `Cabecera`, de `MainActivity.kt`. `Cabecera()` no recibe ni devuelve nada; `stringResource(id: Int): String` devuelve el texto de un recurso, y `painterResource(id: Int): Painter`, la imagen.

```xml
    <string name="titulo">Valora el módulo</string>
    <string name="descripcion">De 1 a 5 estrellas: el docente, los materiales y las clases. La valoración es anónima.</string>
```

```kotlin
// La cabecera: el logo, el título y la descripción, sacados de los recursos
@Composable
fun Cabecera() {
    Image(
        painter = painterResource(R.drawable.logo),
        contentDescription = stringResource(R.string.titulo),
        modifier = Modifier.size(96.dp)
    )
    Text(text = stringResource(R.string.titulo), style = MaterialTheme.typography.headlineMedium)
    Text(text = stringResource(R.string.descripcion))
}
```

En una copia recién hecha de la semana 2, borra de `strings.xml` la línea `<string name="titulo">…</string>` y pulsa ▶. Copia la primera línea `e:` de la ventana **Build** y cuenta cuántos errores hay.

- a) ¿Por qué falla el código de Kotlin, si solo se ha tocado un XML? ¿Qué es `R`, y quién la crea?
- b) ¿Cuántos errores salen, y por qué ese número?
- c) ¿Para qué sirve `contentDescription`? ¿Por qué el título va en `strings.xml` y no escrito en el `Text`?

**Respuesta.**

- a) Porque `R.string.titulo` deja de existir. Al compilar, Gradle crea la clase **`R`** a partir de los recursos, con un nombre para cada uno: sin la línea en `strings.xml`, `R` no tiene `titulo`, y el Kotlin que la usa no compila:

  ```
  e: file:///C:/dam/pmdm/c1/valora-semana02/app/src/main/java/dam/valora/MainActivity.kt:53:54 Unresolved reference 'titulo'.
  e: file:///C:/dam/pmdm/c1/valora-semana02/app/src/main/java/dam/valora/MainActivity.kt:56:41 Unresolved reference 'titulo'.
  ```

- b) Dos, uno por cada sitio donde se usa `R.string.titulo` en `Cabecera`: la descripción de la imagen (línea 53) y el `Text` del título (línea 56). La descripción, `R.string.descripcion`, sigue existiendo y no da error.
- c) `contentDescription` es el texto que describe la imagen para quien no la ve: lo lee en voz alta el lector de pantalla. El título va en `strings.xml` para que cambiarlo o traducir la app no obligue a tocar el Kotlin, y para usar el mismo texto en los dos sitios.

([semana 2](../proyectos/valora/guia.md#semana-2--una-pantalla-fija-con-sus-recursos); [A14, paso 3](actividades/A14-anatomia-de-una-app.md#paso-3--los-recursos-textos-e-imágenes) y [paso 6](actividades/A14-anatomia-de-una-app.md#paso-6--modificar-la-app); [UD1, apartado 10](apuntes.md#10-los-recursos).)

**13.** De la [semana 2](../proyectos/valora/guia.md#semana-2--una-pantalla-fija-con-sus-recursos) de valora, `MainActivity.kt`: `PantallaValora` y la pieza `Nota`. `PantallaValora(modifier: Modifier = Modifier)`, `Cabecera()`, `Ejemplo(valoracion: Valoracion)` y `Nota(nombre: String, nota: Int)` no devuelven nada; `ejemplo` es la `Valoracion` de `Valoracion.kt`.

```kotlin
// La pantalla, de arriba abajo: la cabecera y una valoración de ejemplo
@Composable
fun PantallaValora(modifier: Modifier = Modifier) {
    Column(modifier = modifier.padding(16.dp).verticalScroll(rememberScrollState())) {
        Cabecera()
        Ejemplo(valoracion = ejemplo)
    }
}
```

```kotlin
// Una línea: «Docente: ★★★★☆»
@Composable
fun Nota(nombre: String, nota: Int) {
    Text("$nombre: ${estrellas(nota)}")
}
```

- a) ¿Qué hace `Column` con lo que lleva dentro? ¿Qué añade `.verticalScroll(rememberScrollState())`, y cuándo se nota (piensa en el móvil girado o en el tamaño de letra al máximo de la [A12](actividades/A12-tecnologias-moviles.md#3-el-tamaño-de-letra))?
- b) ¿Por qué se dice que `PantallaValora` «se lee como un índice»? ¿Qué función se busca para cambiar el logo?
- c) Si se quisiera que cada nota saliera como `Docente — ★★★★☆`, ¿qué función habría que cambiar, y por qué solo esa? ¿De dónde sale el texto `Docente` que recibe `nombre`?

**Respuesta.**

- a) `Column` coloca lo que lleva dentro uno debajo de otro, en el orden en que se escribe. `.verticalScroll(rememberScrollState())` deja desplazar la pantalla con el dedo cuando no cabe, y `rememberScrollState()` recuerda hasta dónde se ha desplazado. Se nota cuando falta alto: con el móvil girado, o con las letras al máximo, las últimas líneas quedan fuera y solo se llega a ellas desplazando.
- b) Porque solo dice **qué** hay, en orden: la cabecera y el ejemplo. **Cómo** es cada parte lo dice su pieza con nombre. Para cambiar el logo se busca `Cabecera`.
- c) Solo `Nota`: es la única que escribe cada línea, y las tres categorías la llaman. Bastaría con `Text("$nombre — ${estrellas(nota)}")`. El texto `Docente` sale de `strings.xml`: `Ejemplo` lo lee con `stringResource(R.string.docente)` y se lo pasa en `nombre`.

([semana 2](../proyectos/valora/guia.md#semana-2--una-pantalla-fija-con-sus-recursos); [A12, «Más práctica» 3](actividades/A12-tecnologias-moviles.md#3-el-tamaño-de-letra); [A14, paso 1](actividades/A14-anatomia-de-una-app.md#paso-1--abrir-faro-y-localizar-sus-partes); [UD1, apartado 7](apuntes.md#7-perfiles-de-dispositivo-y-emuladores).)

## Cuestiones sobre los apuntes

Estas preguntas aplican los [apuntes de la UD1](apuntes.md) a lo hecho en las actividades y en valora.

**14.** Con el [apartado 11 de los apuntes](apuntes.md#11-el-ciclo-de-vida-de-una-actividad), sobre el ciclo de vida, y [A14, paso 4](actividades/A14-anatomia-de-una-app.md#paso-4--la-actividad-y-su-ciclo-de-vida): la lista **Ciclo de vida** de `faro`, recién abierta la app.

```
1. onCreate
2. onStart
3. onResume
```

- a) ¿Qué líneas se añaden al ir a la pantalla de inicio y volver a `faro` desde su icono? ¿Y al girar el emulador? ¿Por qué en un caso sale `onDestroy` y en el otro no?
- b) Al cerrar `faro` desde las apps recientes y volver a abrirla, la lista empieza otra vez por `1. onCreate`, aunque `eventos` esté fuera de la actividad. ¿Por qué?
- c) Al girar el móvil, ¿qué pasaría con la lista si `eventos` estuviera dentro de `MainActivity`?

**Respuesta.**

- a) Al ir a la pantalla de inicio y volver: `4. onPause`, `5. onStop`, `6. onStart` y `7. onResume` (`faro` no apunta `onRestart`). Al girar: `onPause`, `onStop`, `onDestroy`, `onCreate`, `onStart` y `onResume`. Al salir, la actividad solo se para, deja de verse pero sigue existiendo; al girar, Android la destruye y crea otra nueva, para la pantalla con otras medidas.
- b) Al cerrarla desde las recientes, Android termina el **proceso** de la app y libera su memoria: con él desaparece todo, también `eventos`, aunque esté fuera de la actividad. Al abrirla otra vez, empieza un proceso nuevo, con la lista vacía. Lo mismo hace el sistema con las apps en segundo plano cuando le falta memoria.
- c) Se perdería: la actividad destruida se llevaría su lista, y la nueva empezaría con una vacía, en la que solo saldrían `onCreate`, `onStart` y `onResume`. Fuera de la actividad, la lista sobrevive mientras viva el proceso.

([A14, paso 4](actividades/A14-anatomia-de-una-app.md#paso-4--la-actividad-y-su-ciclo-de-vida), [«Hazlo tú»](actividades/A14-anatomia-de-una-app.md#hazlo-tú) y [«Más práctica» 3](actividades/A14-anatomia-de-una-app.md#3-cerrar-la-app-desde-las-recientes); [UD1, apartado 6](apuntes.md#6-los-dispositivos-móviles) y [apartado 11](apuntes.md#11-el-ciclo-de-vida-de-una-actividad).)

**15.** Con el [apartado 12 de los apuntes](apuntes.md#12-los-niveles-de-api), sobre los niveles de API, y [A14, paso 5](actividades/A14-anatomia-de-una-app.md#paso-5--los-niveles-de-api): unas líneas de `app/build.gradle.kts` de `faro`. `vibrar` usa `VibrationEffect`, que llegó a Android en la API 26.

```kotlin
        minSdk = 26
        targetSdk = 37
```

En una copia de `faro`, cambia `minSdk = 26` por `minSdk = 24`, pulsa **Sync Now** y pon el ratón encima de `VibrationEffect.createOneShot`, en `PantallaFaro.kt`.

- a) ¿Qué dice el aviso? ¿Qué quiere decir `current min is 24`?
- b) ¿Qué dicen `minSdk`, `targetSdk` y `compileSdk`?
- c) Con `minSdk = 26`, ¿se instala `faro` en el Small Phone de la [A12](actividades/A12-tecnologias-moviles.md#paso-2--un-móvil-pequeño-y-antiguo-small-phone-con-la-api-30), con Android 11? ¿Y en un móvil con Android 7.0? ¿Por qué valora, que tiene `minSdk = 24`, no tiene este problema?

**Respuesta.**

- a) El aviso dice `Call requires API level 26 (current min is 24): android.os.VibrationEffect#createOneShot`. Con `minSdk = 24`, la app se podría instalar en Android 7.0, y ahí `VibrationEffect` no existe: llegó en la API 26. Al revisarla con Gradle (`lintDebug`), salen dos errores en la misma línea, porque también `vibrate` con un `VibrationEffect` es de la API 26:

  ```
  C:\dam\pmdm\c1\faro\app\src\main\java\dam\faro\PantallaFaro.kt:65: Error: Call requires API level 26 (current min is 24): android.os.VibrationEffect#createOneShot [NewApi]
  C:\dam\pmdm\c1\faro\app\src\main\java\dam\faro\PantallaFaro.kt:65: Error: Call requires API level 26 (current min is 24): android.os.Vibrator#vibrate [NewApi]
  ```

  Es un aviso de Lint, no un error del compilador: la app compilaría igual, y fallaría al pulsar **Señal** en un móvil con una API menor que 26.

- b) `minSdk`, la versión más antigua en la que se puede instalar la app; `targetSdk`, la versión para la que está pensada y probada (Android le aplica sus comportamientos); `compileSdk`, la versión de las bibliotecas de Android con la que se compila, que decide qué clases y funciones se pueden escribir.
- c) En el Small Phone, sí: Android 11 es la API 30, mayor que 26. En un móvil con Android 7.0 (API 24), no se instala. valora no usa nada que llegara después de la API 24, y por eso puede tener `minSdk = 24` y llegar a más dispositivos.

([A14, paso 5](actividades/A14-anatomia-de-una-app.md#paso-5--los-niveles-de-api); [A12, paso 2](actividades/A12-tecnologias-moviles.md#paso-2--un-móvil-pequeño-y-antiguo-small-phone-con-la-api-30); [UD1, apartado 12](apuntes.md#12-los-niveles-de-api).)

**16.** Con el [apartado 5 de los apuntes](apuntes.md#5-leer-un-error), sobre leer un error, y el [apartado 4](apuntes.md#4-el-flujo-de-trabajo): el error del [paso 6 de A11](actividades/A11-hola.md#paso-6--provocar-un-error-y-leerlo), al cambiar `Text(` por `Txt(` en `Greeting`.

```
e: file:///C:/dam/pmdm/hola/app/src/main/java/dam/hola/MainActivity.kt:35:5 Unresolved reference 'Txt'.
```

- a) ¿Qué dice cada parte de la línea: la ruta, `35`, `5` y `Unresolved reference 'Txt'`? ¿Qué dos causas puede tener un `Unresolved reference`?
- b) ¿Qué diferencia hay entre este error y lo que pasa en `faro` al pulsar **Señal** sin el permiso `VIBRATE` (pregunta 8)? ¿Dónde se ve cada uno y qué pasa con la app en cada caso?
- c) Cuando la ventana **Build** muestra varios errores, ¿cuál se lee primero, y por qué?

**Respuesta.**

- a) La ruta es el archivo, `MainActivity.kt`, en el proyecto `hola`; `35`, la línea; `5`, la columna, donde empieza `Txt`; y `Unresolved reference 'Txt'`, que el compilador no conoce ese nombre. Un `Unresolved reference` es un nombre mal escrito o un nombre al que le falta su `import` (se añade con `Alt + Intro`).
- b) `Txt` es un error **de compilación**: se ve en el editor, en rojo, y en la ventana **Build**; la app no se genera y en el emulador sigue la versión anterior. El de `faro` es un error **de ejecución**: el código compila, la app se instala y se abre, y falla al funcionar, al pulsar **Señal**: se cierra.
- c) El primero: los siguientes suelen ser consecuencia de él, y al corregirlo muchas veces desaparecen.

([A11, paso 6](actividades/A11-hola.md#paso-6--provocar-un-error-y-leerlo); [A14, paso 2](actividades/A14-anatomia-de-una-app.md#paso-2--el-manifiesto-componentes-y-permisos); [UD1, apartado 4](apuntes.md#4-el-flujo-de-trabajo) y [apartado 5](apuntes.md#5-leer-un-error).)
