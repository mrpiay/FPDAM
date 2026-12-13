# PMDM · Modelo de examen del P1

Sobre las actividades A11 a A14 y A21 a A28 y las semanas 1 a 6 de [valora](../proyectos/valora/guia.md). Las soluciones, con su explicación: [soluciones del modelo de examen del P1](modelo-P1-solucion.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan. La letra de cada pareja se escribe en la línea de debajo de la tabla.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae el trozo de código o de diseño al que se refiere. No hay que escribir código.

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** `dispositivo` (A12) decide el tipo con esta expresión, en la que `anchoMinimoDp: Int` es `LocalConfiguration.current.smallestScreenWidthDp`, el lado corto de la pantalla en dp. En el emulador Small Phone (720 × 1280 px a 320 dpi) dice «Móvil», y al girarlo sigue diciendo «Móvil».

```kotlin
if (anchoMinimoDp >= 600) "Tableta" else "Móvil"
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**7.** `vibrador` es el `Vibrator` del sistema. `faro` tiene `minSdk = 26`, y no 24, por esta función: `VibrationEffect` llegó a Android en la API 26, y con `minSdk = 24` Android Studio marca `VibrationEffect.createOneShot` con `Call requires API level 26 (current min is 24)`.

```kotlin
// Hace vibrar el móvil 300 milisegundos. Necesita el permiso VIBRATE y la API 26
fun vibrar(context: Context) {
    val vibrador = context.getSystemService(Vibrator::class.java)
    vibrador.vibrate(VibrationEffect.createOneShot(300, VibrationEffect.DEFAULT_AMPLITUDE))
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**19.** En `Valoracion.kt` de valora, sin ninguna valoración guardada, `media(emptyList())` devuelve «0.0», porque `average()` de una lista vacía da 0.

```kotlin
// La media de unas notas, con un decimal; «—» si no hay ninguna
fun media(notas: List<Int>): String =
    if (notas.isEmpty()) "—" else String.format(Locale.ROOT, "%.1f", notas.average())
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**22.** Las líneas de la izquierda son de `intents` (A27) y de `Intents.kt` de valora. `context` es un `Context`, `telefono` un `String` e `intent` el `Intent` de compartir. Une cada línea con lo que pide.

| | Línea | | Qué pide |
|---|---|---|---|
| 1 | `Intent(context, SegundaActivity::class.java)` | a | Muestra siempre el selector de apps, con ese título |
| 2 | `Intent(Intent.ACTION_SEND)`, con `type = "text/plain"` y el extra `EXTRA_TEXT` | b | Intent implícito: pide enviar un texto, sin decir qué app lo hace |
| 3 | `Intent(Intent.ACTION_DIAL, Uri.parse("tel:$telefono"))` | c | Intent explícito: dice qué actividad de la propia app se abre |
| 4 | `Intent.createChooser(intent, "Compartir con")` | d | Llama al número directamente, sin que la persona haga nada |
| | | e | Abre el marcador con el número escrito, sin llamar |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
