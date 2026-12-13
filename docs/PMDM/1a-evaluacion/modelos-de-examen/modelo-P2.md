# PMDM · Modelo de examen del P2

Sobre las actividades A31 a A37 y A41 a A46 y las semanas 8 a 12 de [valora](../proyectos/valora/guia.md), con lo de UD1 y UD2 que usan. Las soluciones, con su explicación: [soluciones del modelo de examen del P2](modelo-P2-solucion.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan. La letra de cada pareja se escribe en la línea de debajo de la tabla.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae el trozo de código o de diseño al que se refiere. No hay que escribir código.

---

**1.** Son trozos de `Valoracion.kt` y `ValoraBd.kt` de valora (semana 8). `instancia` es un `ValoraBd?` y `context` un `Context`. Une cada línea con lo que hace.

```kotlin
@Entity(tableName = "valoraciones")
data class Valoracion(
    val docente: Int,
    val materiales: Int,
    val clases: Int,
    val comentario: String = "",
    @PrimaryKey(autoGenerate = true) val id: Int = 0 // el id lo pone la base de datos
)

// … (en ValoraBd.kt, dentro de ValoracionDao)
    @Query("SELECT * FROM valoraciones ORDER BY id")
    fun todas(): Flow<List<Valoracion>>

// … (en el companion object de ValoraBd)
        fun obtener(context: Context): ValoraBd =
            instancia ?: synchronized(this) {
                instancia ?: Room.databaseBuilder(context, ValoraBd::class.java, "valora.db")
                    .build()
                    .also { instancia = it }
            }
```

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `@Entity(tableName = "valoraciones")`, sobre `data class Valoracion` | a | Abre la base de datos una sola vez para toda la app; después devuelve la misma |
| 2 | `@PrimaryKey(autoGenerate = true) val id: Int = 0` | b | La misma clase es también la tabla: cada objeto `Valoracion` es una fila |
| 3 | `@Query("SELECT * FROM valoraciones ORDER BY id") fun todas(): Flow<List<Valoracion>>` | c | Borra la tabla y la crea de nuevo cada vez que se abre la app |
| 4 | `instancia ?: synchronized(this) { … }`, en `obtener` | d | Avisa con la lista nueva cada vez que cambia la tabla |
| | | e | El `id` lo pone la base de datos; como tiene valor por defecto, `Valoracion(0, 0, 0)` sigue valiendo |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**2.** En `ValoraViewModel`, `dao` es el `ValoracionDao`, con `suspend fun insertar(valoracion: Valoracion)`, y `_uiState` un `MutableStateFlow<ValoraUiState>`. `insertar` se llama dentro de `viewModelScope.launch { … }` porque guardar en la base de datos tarda y no se hace en el hilo que dibuja; la pantalla se vacía en el momento, sin esperar a que termine.

```kotlin
    // Guarda la valoración nueva en una corrutina (la base de datos no se usa desde el hilo principal)
    // y deja la pantalla vacía para la siguiente persona
    fun guardar() {
        val nueva = _uiState.value.nueva
        viewModelScope.launch { dao.insertar(nueva) }
        _uiState.update { ValoraUiState() }
    }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** En `almacen` (A31), `context` es un `Context`. Con dos notas guardadas, si se desinstala la app y se vuelve a instalar con ▶, siguen las dos: `notas.db` se guarda fuera de la app para que no se pierda.

```kotlin
Room.databaseBuilder(context, NotasBd::class.java, "notas.db")
    .build()
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**4.** En `ValoraViewModel` (semana 8), `dao.todas()` devuelve un `Flow<List<Valoracion>>`. Cada vez que se inserta una fila, `todas()` avisa con la lista nueva, y `stateIn` la deja como un `StateFlow` que la pantalla lee con `collectAsState()`; `emptyList()` es lo que ve la pantalla hasta que llega la primera lista.

```kotlin
    // Las valoraciones guardadas, como estado para la pantalla: cambian solas cuando cambia la tabla
    val valoraciones: StateFlow<List<Valoracion>> = dao.todas()
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**5.** Este es `Ajustes.kt` de valora. Los pesos se guardan en `valora.db`, en una tabla más, junto a las valoraciones, y `leerPeso` lee la fila de su `clave`.

```kotlin
// Las preferencias de la app: pares clave y valor, en el archivo «ajustes» del móvil
private val Context.ajustes by preferencesDataStore(name = "ajustes")

// El peso de una categoría («docente», «materiales» o «clases»), como Flow: avisa cada vez que cambia.
// 1 si todavía no hay ninguno
fun leerPeso(context: Context, clave: String): Flow<Int> =
    context.ajustes.data.map { it[intPreferencesKey(clave)] ?: 1 }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**6.** En `Publicadas.kt` de valora (semana 10), `cargar(evaluacion: Int): Estado` convierte la descarga en un estado, `recargas` es un `Int` y `estadoRed(context: Context): String` dice qué red se usa. Une cada cosa que se ve en el resumen con por qué sale.

```kotlin
suspend fun cargar(evaluacion: Int): Estado =
    try {
        Estado.Datos(descargarNotas(evaluacion))
    } catch (e: HttpException) {
        Estado.Error("código ${e.code()}")
    } catch (e: IOException) {
        Estado.Error("sin conexión")
    }

// … (en LineaPublicada)
    var estado by remember(recargas) { mutableStateOf<Estado>(Estado.Cargando) }

// … (en Publicadas)
    fun recargar() {
        if (estadoRed(context) == "Sin conexión") {
            aviso = "Sin conexión: no se ha recargado"
        } else {
            aviso = ""
            recargas++
        }
    }
```

| | Lo que se ve | | Por qué sale |
|---|---|---|---|
| 1 | «1ª evaluación: cargando…», justo después de pulsar **Recargar** | a | Falta el permiso `INTERNET` en el manifiesto: la petición falla con `IOException`, como sin red |
| 2 | «3ª evaluación: error (código 404)» | b | `remember(recargas)` vuelve a empezar el estado de la línea en `Cargando` |
| 3 | «error (sin conexión)» en las tres líneas, con Internet en el emulador | c | La descarga ha ido bien, pero el archivo no tiene ninguna valoración |
| 4 | «Sin conexión: no se ha recargado», debajo de las tres líneas | d | Se recarga en modo avión: `estadoRed` dice «Sin conexión» y `recargas` no sube |
| | | e | El servidor responde, pero `valora3.json` no existe: Retrofit lanza `HttpException` |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**7.** En `Descarga.kt` de valora, `URL_BASE` es un `String` que termina en `/` y `servicio` el `ServicioValora` que crea Retrofit. Con `evaluacion` igual a 2, `descargarNotas(2)` pide `URL_BASE` seguido de `valora2.json`: `{evaluacion}` es el hueco de la dirección que llena `@Path("evaluacion")`.

```kotlin
// Una valoración publicada, como viene en el JSON: { "id": 1, "nota": 4 }
data class ValoracionPublicada(val id: Int, val nota: Int)

// La interfaz: cada función es una petición. Retrofit escribe el código que la hace
interface ServicioValora {
    // GET a URL_BASE + "valora1.json", "valora2.json"…
    @GET("valora{evaluacion}.json")
    suspend fun evaluacion(@Path("evaluacion") evaluacion: Int): List<ValoracionPublicada>
}

// … (más abajo)

// Las notas de una evaluación. Si falla, lanza HttpException (404…) o IOException (sin conexión)
suspend fun descargarNotas(evaluacion: Int): List<Int> =
    servicio.evaluacion(evaluacion).map { it.nota }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**8.** En `Publicadas.kt` (semana 9), `recargas` es un `Int` y `LineaPublicada(evaluacion: Int, recargas: Int)` escribe una línea por evaluación. Al pulsar **Recargar**, `recargas++` hace que cada línea vuelva a «cargando…» y descargue otra vez, porque `remember(recargas)` y `LaunchedEffect(recargas)` dependen de `recargas`.

```kotlin
// Una evaluación: se descarga al mostrarse y cada vez que cambia recargas
@Composable
fun LineaPublicada(evaluacion: Int, recargas: Int) {
    // remember(recargas): en cada recarga, el estado vuelve a empezar en Cargando
    var estado by remember(recargas) { mutableStateOf<Estado>(Estado.Cargando) }
    LaunchedEffect(recargas) {
        estado = cargar(evaluacion)
    }
    Text("${evaluacion}ª evaluación: ${textoEstado(estado)}")
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**9.** Con el móvil quieto encima de la mesa, `sqrt(x * x + y * y + z * z)` vale 0, porque no se mueve; por eso `esSacudida` da `false`.

```kotlin
// Cuántas gravedades tiene que medir el acelerómetro para contar como sacudida
private const val UMBRAL = 2.7f

// ¿Es una sacudida? El módulo de la aceleración, en gravedades: en reposo vale 1
fun esSacudida(x: Float, y: Float, z: Float): Boolean =
    sqrt(x * x + y * y + z * z) / SensorManager.GRAVITY_EARTH > UMBRAL
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** En `Sacudidas.kt` de valora, `gestor` es el `SensorManager`, `oyente` un `SensorEventListener` y `acelerometro` un `Sensor?`. Mientras se ve el resumen, `AlAgitar` escucha el acelerómetro; al volver a la pantalla de valorar, `onDispose` quita el oyente y se deja de escuchar.

```kotlin
    // DisposableEffect: registra el sensor al mostrarse y lo quita al salir (onDispose)
    DisposableEffect(Unit) {
        val gestor = context.getSystemService(Context.SENSOR_SERVICE) as SensorManager
        val acelerometro = gestor.getDefaultSensor(Sensor.TYPE_ACCELEROMETER)
        // … el oyente, que llama a accion() con cada sacudida
        // Si el móvil no tiene acelerómetro, no se registra nada
        if (acelerometro != null) {
            gestor.registerListener(oyente, acelerometro, SensorManager.SENSOR_DELAY_UI)
        }
        onDispose { gestor.unregisterListener(oyente) }
    }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**11.** Son líneas de `Ubicacion.kt` y de `ComprobarCentro`, en valora (semana 9). `context` es un `Context`, `pedirPermiso` el lanzador de `rememberLauncherForActivityResult(ActivityResultContracts.RequestMultiplePermissions())`, `PERMISOS_UBICACION` un `Array<String>` con los dos permisos de ubicación y `respuesta` un `Map<String, Boolean>`. Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `ContextCompat.checkSelfPermission(context, Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED` | a | Calla el aviso de Android Studio: el permiso se comprueba antes de llamar |
| 2 | `pedirPermiso.launch(PERMISOS_UBICACION)` | b | Concede el permiso al instalar la app, sin preguntar |
| 3 | `respuesta.values.any { it }` | c | ¿Hay ya permiso de ubicación? Basta con la aproximada |
| 4 | `@SuppressLint("MissingPermission")`, sobre `pedirPosicion` | d | Es verdadero si se ha concedido al menos uno de los dos, la precisa o la aproximada |
| | | e | Muestra el diálogo del sistema, que pide los dos permisos a la vez |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**12.** En `ValoraViewModel.kt` de valora (semana 9), `dao` es el `ValoracionDao` y `_uiState` un `MutableStateFlow<ValoraUiState>`. Después de guardar una valoración, `enCentro` vuelve a `false`, y la siguiente persona tiene que comprobar otra vez en **Centro** que está allí.

```kotlin
// El estado de la pantalla de valorar: la valoración que se está haciendo y si se está en el centro
data class ValoraUiState(
    val nueva: Valoracion = Valoracion(0, 0, 0),
    val enCentro: Boolean = false
)

// … dentro de ValoraViewModel:

    fun guardar() {
        val nueva = _uiState.value.nueva
        viewModelScope.launch { dao.insertar(nueva) }
        _uiState.update { it.copy(nueva = Valoracion(0, 0, 0)) }
    }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**13.** En `ComprobarCentro`, `tienePermisoUbicacion(context: Context): Boolean` se pregunta cada vez que se pulsa el botón, y no una sola vez al abrir la app, porque el permiso puede cambiar mientras tanto: el de **Only this time**, por ejemplo, Android lo quita poco después de cerrar la app.

```kotlin
        Button(onClick = {
            if (tienePermisoUbicacion(context)) medir() else pedirPermiso.launch(PERMISOS_UBICACION)
        }) {
            Text("Comprobar la ubicación")
        }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**14.** En el `Lienzo` de `pizarra` (A43), `actual` es una `List<Offset>`, `onToque` un `(Offset) -> Unit` y `onTrazo` un `(List<Offset>) -> Unit`. Un movimiento muy corto del dedo cuenta como toque o como trazo, nunca como las dos cosas: el detector de arrastre solo empieza cuando el dedo se ha movido una distancia mínima, y por debajo es un toque.

```kotlin
            .pointerInput(Unit) {
                detectTapGestures(onTap = { posicion -> onToque(posicion) })
            }
            .pointerInput(Unit) {
                detectDragGestures(
                    onDragStart = { posicion -> actual = listOf(posicion) },
                    onDragEnd = {
                        onTrazo(actual)
                        actual = listOf()
                    }
                ) { cambio, _ -> actual = actual + cambio.position }
            }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**15.** En valora (semana 10), `context` es un `Context` y `texto` un `String` de `BotonRecordatorio`. Si se cierra la app a los dos segundos de pulsar **Recordármelo en 10 segundos**, la notificación ya no llega: el aviso lo espera la pantalla, que desaparece al cerrar la app.

```kotlin
// Encarga a WorkManager el aviso dentro de unos segundos: llega aunque se cierre la app
fun programarAviso(context: Context, segundos: Long) {
    val trabajo = OneTimeWorkRequestBuilder<AvisoWorker>()
        .setInitialDelay(segundos, TimeUnit.SECONDS)
        .build()
    WorkManager.getInstance(context).enqueue(trabajo)
}

// … (en BotonRecordatorio)
    fun avisar() {
        programarAviso(context, 10)
        texto = "Recordatorio programado: llega en 10 segundos"
    }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**16.** En un móvil con Android 12 (API 32), `puedeAvisar` da `false` hasta que la persona concede el permiso de notificaciones en el diálogo, igual que en Android 13.

```kotlin
// ¿Se pueden mostrar notificaciones? Antes de Android 13 (API 33) no hace falta pedir permiso
fun puedeAvisar(context: Context): Boolean =
    Build.VERSION.SDK_INT < 33 || ContextCompat.checkSelfPermission(
        context, Manifest.permission.POST_NOTIFICATIONS
    ) == PackageManager.PERMISSION_GRANTED
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**17.** Son líneas de `Aviso.kt` de valora (semana 10). `context` es un `Context`, `segundos` un `Long`, `trabajo` la petición que se construye y `gestor` el `NotificationManagerCompat`. Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `NotificationChannelCompat.Builder("avisos", NotificationManagerCompat.IMPORTANCE_DEFAULT).setName("Avisos")` | a | Le da el encargo a Android, que lo guarda aunque se cierre la app |
| 2 | `class AvisoWorker(context: Context, params: WorkerParameters) : Worker(context, params)`, con su `doWork` | b | Muestra la notificación al momento, sin esperar |
| 3 | `OneTimeWorkRequestBuilder<AvisoWorker>().setInitialDelay(segundos, TimeUnit.SECONDS)` | c | El encargo, de una sola vez, con su retraso en segundos |
| 4 | `WorkManager.getInstance(context).enqueue(trabajo)` | d | El canal: la persona puede silenciarlo sin quitar el permiso entero |
| | | e | Lo que Android ejecuta en segundo plano cuando llega la hora |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**18.** En `Publicadas.kt` de valora (semana 10), `recargas` es un `Int` y `aviso` un `String`. Con las publicadas cargadas y el modo avión activado, al pulsar **Recargar** las tres líneas pasan a «error (sin conexión)».

```kotlin
// La red que usa ahora el móvil: Wi-Fi, datos móviles, otra o ninguna
fun estadoRed(context: Context): String {
    val gestor = context.getSystemService(ConnectivityManager::class.java)
    val capacidades = gestor.getNetworkCapabilities(gestor.activeNetwork) ?: return "Sin conexión"
    return when {
        capacidades.hasTransport(NetworkCapabilities.TRANSPORT_WIFI) -> "Conectado por Wi-Fi"
        capacidades.hasTransport(NetworkCapabilities.TRANSPORT_CELLULAR) -> "Conectado por datos móviles"
        else -> "Conectado por otra red"
    }
}

// … (en Publicadas)
    fun recargar() {
        if (estadoRed(context) == "Sin conexión") {
            aviso = "Sin conexión: no se ha recargado"
        } else {
            aviso = ""
            recargas++
        }
    }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**19.** En `sonido` (A41), `estado` es un `String` de la pantalla y `context` un `Context`. `start()` espera a que acabe el «ding» antes de volver; por eso `estado = "Terminado"` se ejecuta cuando ya ha sonado.

```kotlin
fun reproducirSonido(context: Context, alTerminar: () -> Unit) {
    val reproductor = MediaPlayer.create(context, R.raw.ding) // crea el reproductor y carga el archivo
    reproductor.setOnCompletionListener {
        it.release() // libera el reproductor: ya no hace falta
        alTerminar()
    }
    reproductor.start() // empieza a sonar
}

// … (en PantallaSonido)
        BotonSonar(onSonar = {
            estado = "Sonando…"
            reproducirSonido(context) {
                estado = "Terminado"
            }
        })
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**20.** En `Sonido.kt`, si se cambia `R.raw.ding` por `R.raw.otro`, y en `res/raw` solo está `ding.wav`, el proyecto no compila: `R.raw.otro` sale en rojo con `Unresolved reference 'otro'`.

```kotlin
    val reproductor = MediaPlayer.create(context, R.raw.otro)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**21.** En `animacion` (A42), `grande` es un `Boolean` de la pantalla y `terminadas` un `Int` que sube con `alTerminar`. Si se pulsa **Crecer** y, antes de que termine, **Encoger**, la estrella salta de golpe a su tamaño normal y el contador suma 2.

```kotlin
@Composable
fun Crecer(grande: Boolean, escala: Float, alTerminar: () -> Unit, content: @Composable () -> Unit) {
    val actual by animateFloatAsState(
        targetValue = if (grande) escala else 1f, // el valor final; los intermedios los pone la animación
        animationSpec = tween(durationMillis = 500, easing = LinearEasing),
        finishedListener = { alTerminar() },
        label = "crecer"
    )
    Box(modifier = Modifier.scale(actual)) {
        content()
    }
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**22.** Son líneas de `camara` (A44). `foto` es un `Bitmap`, `salida` el flujo de escritura del archivo, `imagen` el `ImageProxy` que entrega CameraX y `context` un `Context`. Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `foto.compress(Bitmap.CompressFormat.JPEG, 80, salida)` | a | Un archivo de la carpeta privada de la app, que se borra al desinstalarla; cada foto nueva lo sustituye |
| 2 | `rememberLauncherForActivityResult(ActivityResultContracts.TakePicturePreview()) { … }` | b | Libera la imagen: la cámara la necesita para la siguiente |
| 3 | `imagen.close()` | c | Guarda la foto en la galería, donde la ven las demás apps |
| 4 | `File(context.filesDir, "foto.jpg")` | d | Abre la app Cámara y devuelve una miniatura, o `null` si se cancela |
| | | e | Convierte el mapa de bits a JPEG, con calidad 80, de 0 a 100 |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**23.** En `video` (A45), `estado` es un `Int` (`Player.STATE_…`), `reproduciendo` un `Boolean` y `error` un `PlaybackException?`. Cuando el decodificador del emulador no puede con el vídeo, la app se cierra con una excepción.

```kotlin
// El estado del reproductor, en palabras, a partir de su error (si lo hay), su estado
// (Player.STATE_…) y de si está reproduciendo
fun estadoVideo(estado: Int, reproduciendo: Boolean, error: PlaybackException?): String = when {
    error != null -> "error: ${error.errorCodeName}"
    estado == Player.STATE_ENDED -> "terminado"
    reproduciendo -> "reproduciendo"
    estado == Player.STATE_READY -> "en pausa"
    else -> "preparando…"
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**24.** En `grabadora` (A46), `grabador` es el `MediaRecorder` que devolvió `empezarGrabacion`. Si se pulsa **Grabar** y, enseguida, **Parar**, la app se cierra: sin ningún sonido grabado, `stop()` no puede cerrar el archivo como un MP4 válido y lanza una `RuntimeException` que nadie captura.

```kotlin
// Para la grabación, cierra el archivo y libera el grabador
fun pararGrabacion(grabador: MediaRecorder) {
    grabador.stop()
    grabador.release()
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**25.** En valora (semana 12), `nueva` es la `Valoracion` que se va a guardar. Al guardar 4, 3, 5 con «Muy claras las clases», Logcat, con `tag:valora`, muestra `guardar: Valoracion(docente=4, materiales=3, clases=5, comentario=Muy claras las clases, id=0)`: el `id` sale 0 porque `nueva` lleva el valor por defecto, y el número de la fila lo pone la base de datos al insertarla.

```kotlin
    fun guardar() {
        val nueva = _uiState.value.nueva
        Log.d("valora", "guardar: $nueva")
        viewModelScope.launch { dao.insertar(nueva) }
        _uiState.update { it.copy(nueva = Valoracion(0, 0, 0)) }
    }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
