# PMDM · Modelo de examen del P1 · soluciones

El modelo de examen sin soluciones: [modelo de examen del P1](modelo-P1.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae el trozo de código o de diseño al que se refiere. No hay que escribir código.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

---

**1.** Estas líneas son del `AndroidManifest.xml` de `faro` (A14). Une cada pieza con lo que dice.

```xml
<uses-permission android:name="android.permission.VIBRATE" />

<application android:label="@string/app_name" …>
    <activity android:name=".MainActivity" android:exported="true" …>
        <intent-filter>
            <action android:name="android.intent.action.MAIN" />
            <category android:name="android.intent.category.LAUNCHER" />
        </intent-filter>
    </activity>
</application>
```

| | Pieza | | Qué dice |
|---|---|---|---|
| 1 | `<uses-permission android:name="android.permission.VIBRATE" />` | a | Es la actividad que se abre al tocar el icono |
| 2 | `android:label="@string/app_name"` | b | Deja que el sistema abra la actividad, desde el icono |
| 3 | `android:exported="true"` | c | Pide el permiso con un diálogo la primera vez que se pulsa **Señal** |
| 4 | `<category android:name="android.intent.category.LAUNCHER" />`, con la acción `MAIN` | d | El nombre bajo el icono, que sale de `strings.xml` |
| | | e | La app necesita hacer vibrar el móvil; es un permiso normal, que Android concede al instalarla |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* El manifiesto declara los **componentes** de la app y los **permisos** que necesita. `VIBRATE` es un permiso **normal**: Android lo concede al instalar, sin preguntar; por eso ninguna línea pide nada con un diálogo (la c). El nombre bajo el icono no está en el código: el manifiesto lo toma de `strings.xml`. `exported="true"` deja que la abra el sistema, y `MAIN` con `LAUNCHER` la marca como la que se abre desde el icono. *(En la actividad: [A14, paso 2](../UD1-tecnologias-y-entornos/actividades/A14-anatomia-de-una-app.md#paso-2--el-manifiesto-componentes-y-permisos).)*

**2.** En `Greeting(name: String, modifier: Modifier = Modifier)`, de `hola`, se ha escrito `Txt(` en lugar de `Text(`. Al pulsar ▶, la ventana **Build** dice `Unresolved reference 'Txt'`, con el archivo, la línea y la columna, y el emulador muestra la app instalada de nuevo, sin el saludo.

```kotlin
@Composable
fun Greeting(name: String, modifier: Modifier = Modifier) {
    Txt(
        text = "Hola, $name",
        modifier = modifier
    )
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El mensaje sí sale: `Unresolved reference` significa que el compilador no conoce ese nombre, porque está mal escrito o falta su `import`, y dice el archivo, la línea y la columna. Pero **mientras hay un error, la app no se instala**: el emulador sigue mostrando la última versión que compiló, **Hola, Android**. Al corregirlo y pulsar ▶, sale `BUILD SUCCESSFUL` y la app se abre otra vez. *(En la actividad: [A11, paso 6](../UD1-tecnologias-y-entornos/actividades/A11-hola.md#paso-6--provocar-un-error-y-leerlo).)*

**3.** `dispositivo` (A12) decide el tipo con esta expresión, en la que `anchoMinimoDp: Int` es `LocalConfiguration.current.smallestScreenWidthDp`, el lado corto de la pantalla en dp. En el emulador Small Phone (720 × 1280 px a 320 dpi) dice «Móvil», y al girarlo sigue diciendo «Móvil».

```kotlin
if (anchoMinimoDp >= 600) "Tableta" else "Móvil"
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con `dp = px × 160 / dpi`, el lado corto mide 720 × 160 / 320 = **360 dp**, menos de 600: «Móvil». Al girar, el ancho y el alto se intercambian, pero el **ancho más pequeño** sigue siendo el mismo lado, 360 dp. Por eso es ese dato el que decide si es móvil o tableta. *(En la actividad: [A12, paso 2](../UD1-tecnologias-y-entornos/actividades/A12-tecnologias-moviles.md#paso-2--un-móvil-pequeño-y-antiguo-small-phone-con-la-api-30) y [paso 4](../UD1-tecnologias-y-entornos/actividades/A12-tecnologias-moviles.md#paso-4--girar-el-dispositivo).)*

**4.** `nulos()` devuelve «largo: 0, texto: sin apodo»: como `apodo` es `null`, `apodo?.length` da 0.

```kotlin
// 2. Tipos que admiten null: ?, ?. y ?:
fun nulos(): String {
    val apodo: String? = null
    val largo: Int? = apodo?.length
    val texto: String = apodo ?: "sin apodo"
    return "largo: $largo, texto: $texto"
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `?.` solo pide la longitud si `apodo` no es `null`; si lo es, el resultado es `null`, no 0. Por eso `largo` es un `Int?`. Devuelve «largo: null, texto: sin apodo»: `?:` da el valor de la derecha cuando lo de la izquierda es `null`. *(En la actividad: [A13, paso 4](../UD1-tecnologias-y-entornos/actividades/A13-kotlin-imprescindible.md#paso-4--los-nulos---y-).)*

**5.** `clases()` devuelve «Libro(titulo=Lazarillo, paginas=96, autor=null) · iguales: true»: `copy` crea otro libro, y `libro` sigue con 80 páginas; y `==` compara las propiedades de las dos `data class`, no si son el mismo objeto.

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

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una `data class` trae hechas tres cosas: `copy`, que crea un objeto nuevo igual salvo lo que se le pasa; `==`, que compara las propiedades; y el texto con sus campos, que es lo que sale al escribir `$otro`. Las propiedades son `val`: `libro` no cambia. *(En la actividad: [A13, paso 6](../UD1-tecnologias-y-entornos/actividades/A13-kotlin-imprescindible.md#paso-6--data-class).)*

**6.** En `faro` (A14), `eventos` es una lista de `String` de Compose (`mutableStateListOf`) que la pantalla muestra numerada, y cada método del ciclo de vida de `MainActivity` apunta en ella su nombre. Une cada cosa que se hace con lo que se añade a la lista.

```kotlin
// Los momentos del ciclo de vida, en orden. La lista está fuera de la actividad
// para que no se pierda cuando Android destruye la actividad y la vuelve a crear
val eventos = mutableStateListOf<String>()

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        eventos.add("onCreate")
        // … setContent, con PantallaFaro(eventos = eventos, …)
    }

    override fun onStart() {
        super.onStart()
        eventos.add("onStart")
    }

    // … onResume, onPause, onStop y onDestroy, igual
}
```

| | Lo que se hace | | Lo que se añade |
|---|---|---|---|
| 1 | Se abre la app con ▶ | a | `onPause`, `onStop`, `onDestroy`, `onCreate`, `onStart`, `onResume` |
| 2 | Se va a la pantalla de inicio y se vuelve a abrir `faro` desde su icono | b | `onCreate`, `onStart`, `onResume` |
| 3 | Se gira el emulador | c | `onPause`, `onStop`, `onRestart`, `onStart`, `onResume` |
| 4 | Con un `override fun onRestart()` más, que apunta `"onRestart"`, se va al inicio y se vuelve | d | `onPause`, `onStop`, `onDestroy`, y la lista se vacía |
| | | e | `onPause`, `onStop`, `onStart`, `onResume` |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Al salir y volver, la actividad **no se destruye**: solo se para (`onPause`, `onStop`) y vuelve (`onStart`, `onResume`); con `onRestart`, se ve que Android lo llama justo antes de `onStart`. Al girar, Android **destruye** la actividad y crea otra. La lista no se vacía nunca (la d), porque está fuera de la actividad. *(En la actividad: [A14, paso 4](../UD1-tecnologias-y-entornos/actividades/A14-anatomia-de-una-app.md#paso-4--la-actividad-y-su-ciclo-de-vida) y [Hazlo tú](../UD1-tecnologias-y-entornos/actividades/A14-anatomia-de-una-app.md#hazlo-tú).)*

**7.** `vibrador` es el `Vibrator` del sistema. `faro` tiene `minSdk = 26`, y no 24, por esta función: `VibrationEffect` llegó a Android en la API 26, y con `minSdk = 24` Android Studio marca `VibrationEffect.createOneShot` con `Call requires API level 26 (current min is 24)`.

```kotlin
// Hace vibrar el móvil 300 milisegundos. Necesita el permiso VIBRATE y la API 26
fun vibrar(context: Context) {
    val vibrador = context.getSystemService(Vibrator::class.java)
    vibrador.vibrate(VibrationEffect.createOneShot(300, VibrationEffect.DEFAULT_AMPLITUDE))
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `minSdk` es la versión más antigua en la que se instala la app. En un móvil con Android 7 (API 24), `VibrationEffect` no existe, y Lint lo marca en rojo si el código lo usa con un `minSdk` más bajo. Con `minSdk = 26` otra vez, el rojo desaparece. *(En la actividad: [A14, paso 5](../UD1-tecnologias-y-entornos/actividades/A14-anatomia-de-una-app.md#paso-5--los-niveles-de-api).)*

**8.** Para cambiar la descripción de `faro`, hay que cambiar `Ficha`: el texto está en la clase `R`, que se escribe en Kotlin junto a las pantallas.

```kotlin
// La ficha: la imagen, el título y la descripción, sacados de los recursos
@Composable
fun Ficha() {
    Image(
        painter = painterResource(R.drawable.faro),
        contentDescription = stringResource(R.string.titulo),
        modifier = Modifier.size(120.dp)
    )
    Text(text = stringResource(R.string.titulo), style = MaterialTheme.typography.headlineMedium)
    Text(text = stringResource(R.string.descripcion))
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El texto está en `res/values/strings.xml`, con el nombre `descripcion`. La clase `R` no se escribe: la crea Gradle al compilar, con un nombre para cada recurso, y `stringResource(R.string.descripcion)` lo busca. Se cambia el texto en `strings.xml` y `Ficha` sigue igual: así, cambiar un texto o traducir la app no obliga a tocar el Kotlin. *(En la actividad: [A14, paso 3](../UD1-tecnologias-y-entornos/actividades/A14-anatomia-de-una-app.md#paso-3--los-recursos-textos-e-imágenes).)*

**9.** En `Valoracion.kt` de valora (semana 2), `estrellas` no es un composable: `estrellas(3)` devuelve «★★★☆☆», y se puede leer y probar sin ninguna pantalla. `Nota` la usa para escribir, por ejemplo, «Materiales: ★★★☆☆».

```kotlin
// Las estrellas de una nota, en texto: con un 4, «★★★★☆»
fun estrellas(nota: Int): String = "★".repeat(nota) + "☆".repeat(5 - nota)

// … (en MainActivity.kt)

// Una línea: «Docente: ★★★★☆»
@Composable
fun Nota(nombre: String, nota: Int) {
    Text("$nombre: ${estrellas(nota)}")
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `estrellas` es una función normal de una línea, escrita con `=`: recibe un número y devuelve un texto. `"★".repeat(3)` da «★★★», y `"☆".repeat(2)`, «☆☆». El composable es `Nota`, que solo coloca el texto. *(En la guía: [valora, semana 2](../proyectos/valora/guia.md#semana-2--una-pantalla-fija-con-sus-recursos).)*

**10.** `Estrellas(nota: Int, onChanged: (Int) -> Unit, modifier: Modifier = Modifier)` es el componente de la A21. Con esta versión de `PantallaEstrellas`, sin `remember`, al tocar la cuarta estrella sale «Nota: 4»: basta con `mutableStateOf` para que Compose vigile el valor y vuelva a dibujar.

```kotlin
@Composable
fun PantallaEstrellas(modifier: Modifier = Modifier) {
    var nota by mutableStateOf(0) // sin remember
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Estrellas(nota = nota, onChanged = { nueva -> nota = nueva })
        Text("Nota: $nota")
    }
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La nota sigue en «Nota: 0». El toque asigna 4 y Compose vuelve a ejecutar `PantallaEstrellas`; pero, sin `remember`, esa ejecución crea un estado nuevo, otra vez con 0, y dibuja ese. `mutableStateOf` hace que Compose vigile el valor; `remember` hace que dure de una ejecución a la siguiente. Hacen falta los dos. *(En la actividad: [A21, Más práctica](../UD2-aplicaciones-e-interfaces/actividades/A21-estrellas.md#2-sin-remember).)*

**11.** Este es `ValoraViewModel.kt` de valora en la semana 3. `ValoraUiState` tiene `nueva: Valoracion`, y `Valoracion` tiene tres `Int`: `docente`, `materiales` y `clases`. Une cada línea con lo que hace.

```kotlin
// El estado de la pantalla: la valoración que se está haciendo, que tiene que sobrevivir al giro
data class ValoraUiState(val nueva: Valoracion = Valoracion(0, 0, 0))

// Guarda el estado fuera de la actividad: Android lo conserva al girar
class ValoraViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(ValoraUiState())
    val uiState: StateFlow<ValoraUiState> = _uiState.asStateFlow()

    // Cada función cambia una nota: copia la valoración con ese dato cambiado
    fun cambiarDocente(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(docente = nota)) }
    }
    // … cambiarMateriales y cambiarClases, igual
}
```

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `private val _uiState = MutableStateFlow(ValoraUiState())` | a | La pantalla lee el estado y se vuelve a dibujar cada vez que cambia |
| 2 | `val uiState: StateFlow<ValoraUiState> = _uiState.asStateFlow()` | b | Guarda las notas en el móvil, para que sigan ahí al cerrar la app |
| 3 | `_uiState.update { it.copy(nueva = it.nueva.copy(docente = nota)) }` | c | El estado, que solo el ViewModel puede cambiar; empieza con las tres notas a 0 |
| 4 | `val uiState by viewModel.uiState.collectAsState()`, en `PantallaValora` | d | Pone un estado nuevo, con una copia de la valoración igual a la de antes salvo la nota de docente |
| | | e | El mismo estado, de solo lectura, para quien lo lee |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Es el patrón del `GiroViewModel` de la A22: el estado, privado y modificable, y su versión de solo lectura para la pantalla. Para cambiar una nota no se modifica nada: se **copia** con `copy`, como en las `data class` de la A13. `collectAsState()` convierte el `StateFlow` en estado de Compose. El ViewModel sobrevive al giro, pero no a cerrar la app (la b): eso llega en la semana 8. *(En la guía: [valora, semana 3](../proyectos/valora/guia.md#semana-3--las-estrellas-y-el-viewmodel); en la actividad: [A22, paso 3](../UD2-aplicaciones-e-interfaces/actividades/A22-giro.md#paso-3--la-pieza-el-viewmodel).)*

**12.** En `giro` (A22), `actividadesCreadas: Int` está fuera de la actividad, y `PantallaGiro(actividad: Int, modifier: Modifier = Modifier, viewModel: GiroViewModel = viewModel())` escribe «Actividad nº $actividad». Con la app recién abierta y la nota en 4, al girar dice «Actividad nº 2» y la nota sigue en 4; después, al ir al inicio y volver desde las recientes, dice «Actividad nº 3».

```kotlin
// Cuántas actividades se han creado desde que se abrió la app
var actividadesCreadas = 0

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        actividadesCreadas++
        // … setContent, con PantallaGiro(actividad = actividadesCreadas, …)
    }
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Al girar, Android destruye la actividad y crea otra: se vuelve a llamar a `onCreate` y sale «Actividad nº 2». Pero al ir al inicio y volver, la actividad solo se para (`onPause`, `onStop`) y vuelve (`onStart`, `onResume`), sin destruirse: `onCreate` no se llama, y **el número no cambia**. La nota sigue en 4 en los dos casos. *(En la actividad: [A22, paso 4](../UD2-aplicaciones-e-interfaces/actividades/A22-giro.md#paso-4--el-detalle-la-pantalla-lee-el-viewmodel).)*

**13.** En `PantallaGiro`, el valor por defecto del ViewModel es `GiroViewModel()` en lugar de `viewModel()`. Con la nota en 4, al girar el emulador la nota vuelve a 0: se crea un objeto nuevo cada vez que la actividad dibuja la pantalla, y Android no lo guarda.

```kotlin
@Composable
fun PantallaGiro(
    actividad: Int,
    modifier: Modifier = Modifier,
    viewModel: GiroViewModel = GiroViewModel()
) {
    val uiState by viewModel.uiState.collectAsState()
    // … Estrellas(nota = uiState.nota, onChanged = viewModel::cambiarNota) y los textos
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es `viewModel()` quien se lo pide a Android: la primera vez lo crea y lo guarda aparte; después de girar, devuelve el guardado. Con `GiroViewModel()`, la actividad nueva crea otro ViewModel, con la nota a 0, como pasaba con `remember`. *(En la actividad: [A22, Más práctica](../UD2-aplicaciones-e-interfaces/actividades/A22-giro.md#2-crear-el-viewmodel-a-mano).)*

**14.** En `Comentario.kt` de valora, con el comentario `escribe a ana@correo`, sin nada después de `correo`, `validarComentario` devuelve «Sin correos: la valoración es anónima».

```kotlin
// Devuelve el error del comentario, o null si es correcto
fun validarComentario(texto: String): String? {
    val limpio = texto.trim()
    return when {
        limpio.isEmpty() -> "Escribe un comentario"
        Regex("""\S+@\S+\.\S+""").containsMatchIn(limpio) -> "Sin correos: la valoración es anónima"
        Regex("""(\d\s?){9}""").containsMatchIn(limpio) -> "Sin teléfonos: la valoración es anónima"
        else -> null
    }
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La expresión de los correos, `\S+@\S+\.\S+`, pide un **punto después de la arroba**, y `ana@correo` no lo tiene. Tampoco hay nueve cifras ni está vacío: devuelve `null`, y el comentario se acepta. Con `ana@correo.es`, sí sale «Sin correos: la valoración es anónima». *(En la actividad: [A23, paso 3](../UD2-aplicaciones-e-interfaces/actividades/A23-formulario.md#paso-3--el-detalle-la-validación); en la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema).)*

**15.** En el contador de la A25, `cuenta: Int` y `preguntando: Boolean` son estado de la pantalla. Si `preguntando` se guardara con `remember` en lugar de `rememberSaveable`, al girar el emulador con el diálogo **¿Poner a cero?** abierto, el diálogo se cerraría.

```kotlin
@Composable
fun PantallaContador() {
    var cuenta by rememberSaveable { mutableIntStateOf(0) }
    var preguntando by rememberSaveable { mutableStateOf(false) } // ¿se ve el diálogo?
    // … el Scaffold, con BarraSuperior(onPonerACero = { preguntando = true })
    if (preguntando) {
        DialogoPonerACero(
            onConfirmar = {
                preguntando = false
                cuenta = 0
            },
            onCancelar = { preguntando = false }
        )
    }
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En Compose, que un diálogo esté abierto es un dato más de la pantalla: se ve mientras `preguntando` es `true`. Al girar, Android vuelve a crear la actividad: con `remember`, `preguntando` vuelve a `false` y el diálogo se cierra; con `rememberSaveable`, se conserva, como la cuenta. *(En la actividad: [A25, Más práctica](../UD2-aplicaciones-e-interfaces/actividades/A25-dialogos-y-material.md#1-girar-con-el-diálogo-abierto).)*

**16.** En `navegacion` (A24), `navController` es el `NavHostController`, `PantallaLista(onElegido: (String) -> Unit)` y `PantallaDetalle(modulo: String, onVolver: () -> Unit)`. Si `onVolver` fuera `{ navController.navigate("lista") }`, la flecha haría lo mismo que ahora: después de tocar SI, la flecha, SI otra vez y la flecha, un solo «atrás» cerraría la app.

```kotlin
NavHost(navController = navController, startDestination = "lista") {
    composable("lista") {
        PantallaLista(onElegido = { modulo -> navController.navigate("detalle/$modulo") })
    }
    composable("detalle/{modulo}") { entrada ->
        val modulo = entrada.arguments?.getString("modulo") ?: ""
        PantallaDetalle(modulo = modulo, onVolver = { navController.popBackStack() })
    }
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `navigate` siempre **pone una pantalla encima**, aunque sea una que ya estaba. Con `navigate("lista")`, la pila acaba con lista, detalle, lista, detalle, lista, y «atrás» las va recorriendo todas. Para volver hay que **quitar** la de arriba, con `popBackStack()`. *(En la actividad: [A24, Más práctica](../UD2-aplicaciones-e-interfaces/actividades/A24-navegacion.md#1-abrir-el-mismo-detalle-dos-veces).)*

**17.** Son líneas de `PantallaValorar` de valora (semana 4). `uiState` es el `ValoraUiState`, `completa(valoracion: Valoracion): Boolean` dice si tiene las tres notas, `validarComentario(texto: String): String?` devuelve el error o `null`, `error` es un `String?` y `preguntando` un `Boolean`. Une cada línea con lo que hace.

```kotlin
            BotonGuardar(activo = completa(uiState.nueva), onGuardar = {
                error = validarComentario(uiState.nueva.comentario)
                if (error == null) preguntando = true
            })
        }
    }
    if (preguntando) {
        DialogoGuardar(
            onConfirmar = {
                preguntando = false
                viewModel.guardar()
            },
            onCancelar = { preguntando = false }
        )
    }
```

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `BotonGuardar(activo = completa(uiState.nueva), …)` | a | Sin error, se ve el diálogo **¿Guardar la valoración?** |
| 2 | `error = validarComentario(uiState.nueva.comentario)` | b | Al pulsar, comprueba el comentario; `CampoComentario` muestra el error debajo |
| 3 | `if (error == null) preguntando = true` | c | Cierra el diálogo, añade la valoración a las guardadas y deja la pantalla vacía |
| 4 | `onConfirmar = { preguntando = false; viewModel.guardar() }` | d | Guarda la valoración en cuanto se pulsa **Guardar**, sin preguntar |
| | | e | **Guardar** solo se puede pulsar con las tres notas |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Guardar va en orden: el botón solo se activa con `completa`; al pulsarlo, se valida el comentario, como en la A23; si no hay error, se abre el diálogo, como en la A25; y solo **Guardar** en el diálogo llama a `viewModel.guardar()`. Nada se guarda sin pasar por el diálogo (la d). *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema).)*

**18.** En `AppValora`, de valora (semana 4), el ViewModel se crea antes del `NavHost` por orden, no por necesidad. Si cada destino llamara a `viewModel()` dentro de su `composable`, el resumen vería igual las valoraciones guardadas, porque `viewModel()` devuelve siempre el mismo.

```kotlin
// Las dos pantallas, cómo se pasa de una a otra y el ViewModel que comparten
@Composable
fun AppValora() {
    val navController = rememberNavController()
    val viewModel: ValoraViewModel = viewModel()
    NavHost(navController = navController, startDestination = "valorar") {
        composable("valorar") {
            PantallaValorar(viewModel = viewModel, onResumen = { navController.navigate("resumen") })
        }
        composable("resumen") {
            PantallaResumen(viewModel = viewModel, onVolver = { navController.popBackStack() })
        }
    }
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Si cada pantalla llamara a `viewModel()` dentro de su destino, **cada una tendría el suyo**, y el resumen no vería lo guardado: diría siempre «Valoraciones: 0». Por eso el ViewModel se crea una vez, en `AppValora`, y se pasa como parámetro a las dos. *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema) y [Si algo falla](../proyectos/valora/guia.md#si-algo-falla).)*

**19.** En `Valoracion.kt` de valora, sin ninguna valoración guardada, `media(emptyList())` devuelve «0.0», porque `average()` de una lista vacía da 0.

```kotlin
// La media de unas notas, con un decimal; «—» si no hay ninguna
fun media(notas: List<Int>): String =
    if (notas.isEmpty()) "—" else String.format(Locale.ROOT, "%.1f", notas.average())
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con la lista vacía, el `if` devuelve «—» y `average()` ni se llama. Así el resumen sin valoraciones no enseña un 0 que parece una nota. Con notas, `String.format(Locale.ROOT, "%.1f", …)` las escribe con un decimal y con punto: 3.3, no 3,3. *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema).)*

**20.** En el contador de la A25, `avisos` es el `SnackbarHostState`, `ambito` el ámbito de `rememberCoroutineScope()` y `cuenta` y `anterior` son `Int`. `showSnackbar` va dentro de `ambito.launch { … }` porque espera a que el aviso se vaya para devolver si se ha pulsado **Deshacer**; fuera de una corrutina, Android Studio la marca en rojo con *Suspend function … should be called only from a coroutine*.

```kotlin
            onConfirmar = {
                preguntando = false
                val anterior = cuenta
                cuenta = 0
                ambito.launch {
                    val resultado = avisos.showSnackbar("Contador a cero", actionLabel = "Deshacer")
                    if (resultado == SnackbarResult.ActionPerformed) cuenta = anterior
                }
            },
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `showSnackbar` es una función `suspend`: espera sin parar la pantalla, y por eso solo se puede llamar desde una corrutina. Cuando el aviso se va, devuelve `SnackbarResult.ActionPerformed` si se ha pulsado **Deshacer**, y la cuenta vuelve a `anterior`; si se va solo, la cuenta se queda en 0. *(En la actividad: [A25, paso 4](../UD2-aplicaciones-e-interfaces/actividades/A25-dialogos-y-material.md#paso-4--las-piezas-el-aviso-con-deshacer).)*

**21.** Este es `ValoraTheme`, en `ui.theme/Theme.kt` de valora, con `LightColorScheme` y `primary = Azul40`. Si `dynamicColor` fuera `true`, en el Pixel 9, con Android 17, los botones de valora no saldrían en `Azul40`: desde Android 12, el tema toma los colores del fondo de pantalla del móvil y no usa los del esquema.

```kotlin
@Composable
fun ValoraTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    dynamicColor: Boolean = false,
    content: @Composable () -> Unit
) {
    val colorScheme = when {
        dynamicColor && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S -> {
            val context = LocalContext.current
            if (darkTheme) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
        }

        darkTheme -> DarkColorScheme
        else -> LightColorScheme
    }
    // … MaterialTheme(colorScheme = colorScheme, typography = Typography, content = content)
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con el **color dinámico**, a partir de Android 12 (`Build.VERSION_CODES.S`), el esquema sale del fondo de pantalla (`dynamicLightColorScheme`). Por eso valora pone `dynamicColor = false`: si no, los botones siguen con los colores del sistema. Las piezas no dicen ningún color: piden `primary` al tema. *(En la actividad: [A25, paso 5](../UD2-aplicaciones-e-interfaces/actividades/A25-dialogos-y-material.md#paso-5--los-detalles-el-tema); en la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema).)*

**22.** Las líneas de la izquierda son de `intents` (A27) y de `Intents.kt` de valora. `context` es un `Context`, `telefono` un `String` e `intent` el `Intent` de compartir. Une cada línea con lo que pide.

| | Línea | | Qué pide |
|---|---|---|---|
| 1 | `Intent(context, SegundaActivity::class.java)` | a | Muestra siempre el selector de apps, con ese título |
| 2 | `Intent(Intent.ACTION_SEND)`, con `type = "text/plain"` y el extra `EXTRA_TEXT` | b | Intent implícito: pide enviar un texto, sin decir qué app lo hace |
| 3 | `Intent(Intent.ACTION_DIAL, Uri.parse("tel:$telefono"))` | c | Intent explícito: dice qué actividad de la propia app se abre |
| 4 | `Intent.createChooser(intent, "Compartir con")` | d | Llama al número directamente, sin que la persona haga nada |
| | | e | Abre el marcador con el número escrito, sin llamar |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Un intent **explícito** nombra la clase de la actividad; uno **implícito** dice qué se quiere hacer, y Android busca quién lo hace. `ACTION_DIAL` abre el marcador **sin llamar**: llamar directamente (la d) necesitaría un permiso, y así decide la persona. `createChooser` envuelve el intent en el selector: sale siempre, con su título, para elegir una app cada vez. *(En la actividad: [A27, pasos 3 a 5](../UD2-aplicaciones-e-interfaces/actividades/A27-intents.md#paso-3--intent-explícito-la-segunda-actividad); en la guía: [valora, semana 5](../proyectos/valora/guia.md#semana-5--el-resumen-en-una-tableta-y-compartirlo).)*

**23.** En `intents` (A27), con `abrirWeb(context, "dam://developer.android.com")` sale abajo «No hay ninguna app para esto» y la app sigue abierta; si `lanzar` solo tuviera `context.startActivity(intent)`, sin el `try`, la app se cerraría.

```kotlin
fun abrirWeb(context: Context, url: String) {
    lanzar(context, Intent(Intent.ACTION_VIEW, Uri.parse(url)))
}

// Lanza el intent; si no hay ninguna app que lo atienda, lo dice en vez de cerrarse
fun lanzar(context: Context, intent: Intent) {
    try {
        context.startActivity(intent)
    } catch (e: ActivityNotFoundException) {
        Toast.makeText(context, "No hay ninguna app para esto", Toast.LENGTH_SHORT).show()
    }
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Ninguna app dice en su manifiesto que abra direcciones `dam:`. Entonces `startActivity` lanza `ActivityNotFoundException`: `lanzar` lo captura y muestra el `Toast`; sin el `catch`, nadie lo captura y la app se cierra. Con un intent implícito, la app nunca sabe qué hay instalado en el móvil. *(En la actividad: [A27, Más práctica](../UD2-aplicaciones-e-interfaces/actividades/A27-intents.md#1-una-dirección-que-nadie-abre).)*

**24.** En `PantallaResumen` de valora (semana 5), `Medias(valoraciones: List<Valoracion>, pesos: List<Int>)` y `ListaValoraciones(valoraciones: List<Valoracion>)` son las piezas, y `PESOS` es una `List<Int>`. En el Pixel 9 girado, que mide 915 × 412 dp, el resumen se pone en dos columnas, porque ya tiene más de 600 dp de ancho.

```kotlin
    // Tableta: el lado más corto de la pantalla mide al menos 600 dp
    val tableta = LocalConfiguration.current.smallestScreenWidthDp >= 600
    // … el Scaffold y su barra
        if (tableta) {
            Row(modifier = Modifier.padding(innerPadding)) {
                Column(modifier = Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                    Medias(valoraciones = valoraciones, pesos = PESOS)
                }
                Column(modifier = Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                    ListaValoraciones(valoraciones = valoraciones)
                }
            }
        } else {
            Column(modifier = Modifier.padding(innerPadding).verticalScroll(rememberScrollState())) {
                Medias(valoraciones = valoraciones, pesos = PESOS)
                ListaValoraciones(valoraciones = valoraciones)
            }
        }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La decisión no se toma con el ancho, sino con el **lado más corto**, `smallestScreenWidthDp`, que no cambia al girar: en el Pixel 9 sigue siendo 412, menos de 600, y el resumen sigue en una columna. Si se decidiera con `screenWidthDp`, el móvil girado pasaría por tableta. *(En la actividad: [A26, Más práctica](../UD2-aplicaciones-e-interfaces/actividades/A26-tableta.md#más-práctica); en la guía: [valora, semana 5](../proyectos/valora/guia.md#semana-5--el-resumen-en-una-tableta-y-compartirlo).)*

**25.** En `estrellas-flutter` (A28), `_nota` es un `int` del `State` de la pantalla, y el widget `Estrellas` recibe `nota` (un `int`) y `onChanged` (un `ValueChanged<int>`). Si se cambia `setState(() => _nota = nueva)` por `_nota = nueva`, al tocar la cuarta estrella la pantalla sigue diciendo «Nota: 0»: `_nota` vale 4, pero Flutter no vuelve a ejecutar `build`.

```dart
class _PantallaEstrellasState extends State<PantallaEstrellas> {
  int _nota = 0; // el estado: la nota elegida

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Estrellas(
              nota: _nota,
              onChanged: (nueva) => setState(() => _nota = nueva),
            ),
            Text('Nota: $_nota'),
          ],
        ),
      ),
    );
  }
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `setState` es lo que une el cambio del dato con el redibujado: cambia `_nota` y avisa a Flutter de que vuelva a ejecutar `build`. Sin él, nadie avisa. Es lo que pasa en Compose con una variable normal en lugar de `mutableStateOf`: el flujo es el mismo en las dos tecnologías. *(En la actividad: [A28, Más práctica](../UD2-aplicaciones-e-interfaces/actividades/A28-flutter.md#1-sin-setstate).)*
