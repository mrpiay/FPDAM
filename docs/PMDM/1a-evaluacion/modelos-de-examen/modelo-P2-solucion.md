# PMDM · Modelo de examen del P2 · soluciones

El modelo de examen sin soluciones: [modelo de examen del P2](modelo-P2.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae el trozo de código o de diseño al que se refiere. No hay que escribir código.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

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

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* En Room, la **entidad** es la tabla, el **DAO** dice qué se puede hacer con ella y la **base de datos** une las dos y se abre una sola vez. `id` va al final y con valor por defecto, así que `Valoracion(0, 0, 0)` y `copy(docente = …)` siguen como estaban. Una consulta que devuelve un `Flow` avisa sola cada vez que cambia la tabla. Nada borra la tabla al abrir (la c): por eso las valoraciones siguen ahí. *(En la guía: [valora, semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore); en la actividad: [A31, paso 3](../UD3-persistencia-y-servicios/actividades/A31-almacen.md#paso-3--la-pieza-la-entidad-el-dao-y-la-base-de-datos).)*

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

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Lo que tarda se hace en una **corrutina**: `insertar` es `suspend`, y solo se puede llamar desde una. `launch` la pone en marcha y vuelve enseguida, así que la línea siguiente deja la pantalla vacía sin esperar a la base de datos. Cuando la fila llega a la tabla, `todas()` avisa y el resumen cambia solo. *(En la guía: [valora, semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore); en la actividad: [A31, paso 4](../UD3-persistencia-y-servicios/actividades/A31-almacen.md#paso-4--el-detalle-el-viewmodel-y-la-pantalla-conectada).)*

**3.** En `almacen` (A31), `context` es un `Context`. Con dos notas guardadas, si se desinstala la app y se vuelve a instalar con ▶, siguen las dos: `notas.db` se guarda fuera de la app para que no se pierda.

```kotlin
Room.databaseBuilder(context, NotasBd::class.java, "notas.db")
    .build()
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La lista sale vacía. La base de datos está en la **carpeta privada** de la app, y Android la borra al desinstalarla. Cerrar la app no borra nada; desinstalarla, sí. *(En la actividad: [A31, Más práctica](../UD3-persistencia-y-servicios/actividades/A31-almacen.md#2-desinstalar-la-app).)*

**4.** En `ValoraViewModel` (semana 8), `dao.todas()` devuelve un `Flow<List<Valoracion>>`. Cada vez que se inserta una fila, `todas()` avisa con la lista nueva, y `stateIn` la deja como un `StateFlow` que la pantalla lee con `collectAsState()`; `emptyList()` es lo que ve la pantalla hasta que llega la primera lista.

```kotlin
    // Las valoraciones guardadas, como estado para la pantalla: cambian solas cuando cambia la tabla
    val valoraciones: StateFlow<List<Valoracion>> = dao.todas()
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El ViewModel ya no guarda la lista: `valoraciones` es lo que dice la base de datos. Un `StateFlow` siempre tiene un valor, y el último parámetro de `stateIn` es el de partida, una lista vacía, hasta que la consulta responde. `PantallaResumen` y `Medias` leen igual que en la semana 5. *(En la guía: [valora, semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore).)*

**5.** Este es `Ajustes.kt` de valora. Los pesos se guardan en `valora.db`, en una tabla más, junto a las valoraciones, y `leerPeso` lee la fila de su `clave`.

```kotlin
// Las preferencias de la app: pares clave y valor, en el archivo «ajustes» del móvil
private val Context.ajustes by preferencesDataStore(name = "ajustes")

// El peso de una categoría («docente», «materiales» o «clases»), como Flow: avisa cada vez que cambia.
// 1 si todavía no hay ninguno
fun leerPeso(context: Context, clave: String): Flow<Int> =
    context.ajustes.data.map { it[intPreferencesKey(clave)] ?: 1 }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Los pesos están en **DataStore**: pares de clave y valor en un archivo propio, `ajustes.preferences_pb`, en la carpeta privada de la app, no en la base de datos. Un valor suelto es una preferencia; muchos registros con la misma forma, una base de datos. Si una clave aún no tiene valor, `?: 1` da el 1. *(En la guía: [valora, semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore); en la actividad: [A32, Más práctica](../UD3-persistencia-y-servicios/actividades/A32-ajustes.md#más-práctica).)*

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

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* Cada línea pasa por tres estados: `Cargando`, y después `Datos` o `Error`. Un `404` es una respuesta del servidor, «no encontrado»: `HttpException`. Sin respuesta, `IOException`; y sin el permiso `INTERNET`, Android no deja abrir conexiones y pasa lo mismo, aunque haya red. Sin conexión, `recargar()` ni siquiera recarga: avisa y se quedan los datos que había. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa), [semana 10](../proyectos/valora/guia.md#semana-10--el-recordatorio-y-el-aviso-sin-conexión) y [Si algo falla](../proyectos/valora/guia.md#si-algo-falla); en la actividad: [A33, Más práctica](../UD3-persistencia-y-servicios/actividades/A33-descarga.md#más-práctica).)*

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

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La interfaz solo dice la petición: `@GET` con la parte de la dirección que va detrás de `URL_BASE`, y `@Path` dice qué parámetro va en el hueco. Retrofit escribe el código que la hace, y el conversor de Gson pasa el JSON a una lista de `ValoracionPublicada`; `map { it.nota }` se queda con las notas. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa); en la actividad: [A33, paso 3](../UD3-persistencia-y-servicios/actividades/A33-descarga.md#paso-3--la-pieza-descargartareas-con-retrofit).)*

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

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `LaunchedEffect` lanza su corrutina al mostrarse la línea y otra vez cada vez que cambia su clave; `remember` con una clave también vuelve a empezar cuando cambia. `Publicadas` solo dice cuándo recargar, subiendo `recargas`, y cada línea descarga sola. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa); en la actividad: [A33, paso 4](../UD3-persistencia-y-servicios/actividades/A33-descarga.md#paso-4--el-detalle-descargar-y-pasar-de-un-estado-a-otro).)*

**9.** Con el móvil quieto encima de la mesa, `sqrt(x * x + y * y + z * z)` vale 0, porque no se mueve; por eso `esSacudida` da `false`.

```kotlin
// Cuántas gravedades tiene que medir el acelerómetro para contar como sacudida
private const val UMBRAL = 2.7f

// ¿Es una sacudida? El módulo de la aceleración, en gravedades: en reposo vale 1
fun esSacudida(x: Float, y: Float, z: Float): Boolean =
    sqrt(x * x + y * y + z * z) / SensorManager.GRAVITY_EARTH > UMBRAL
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El acelerómetro también mide la **gravedad**: quieto, el módulo es unos 9,8 m/s², y dividido entre `SensorManager.GRAVITY_EARTH` vale 1, como dice el comentario. `esSacudida` da `false` porque 1 no pasa de 2,7. Una sacudida es un cambio brusco, que suma aceleración a la de la gravedad. *(En la actividad: [A34, paso 3](../UD3-persistencia-y-servicios/actividades/A34-sensores.md#paso-3--la-pieza-detectar-las-sacudidas) y [Más práctica](../UD3-persistencia-y-servicios/actividades/A34-sensores.md#1-mover-el-móvil-despacio).)*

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

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `DisposableEffect` hace algo al mostrarse la pieza y deshace lo hecho al quitarla: `onDispose` se ejecuta cuando `AlAgitar` sale de la pantalla, y `unregisterListener` deja de escuchar el sensor, que gasta batería. *(En la actividad: [A34, paso 3](../UD3-persistencia-y-servicios/actividades/A34-sensores.md#paso-3--la-pieza-detectar-las-sacudidas); en la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa).)*

**11.** Son líneas de `Ubicacion.kt` y de `ComprobarCentro`, en valora (semana 9). `context` es un `Context`, `pedirPermiso` el lanzador de `rememberLauncherForActivityResult(ActivityResultContracts.RequestMultiplePermissions())`, `PERMISOS_UBICACION` un `Array<String>` con los dos permisos de ubicación y `respuesta` un `Map<String, Boolean>`. Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `ContextCompat.checkSelfPermission(context, Manifest.permission.ACCESS_COARSE_LOCATION) == PackageManager.PERMISSION_GRANTED` | a | Calla el aviso de Android Studio: el permiso se comprueba antes de llamar |
| 2 | `pedirPermiso.launch(PERMISOS_UBICACION)` | b | Concede el permiso al instalar la app, sin preguntar |
| 3 | `respuesta.values.any { it }` | c | ¿Hay ya permiso de ubicación? Basta con la aproximada |
| 4 | `@SuppressLint("MissingPermission")`, sobre `pedirPosicion` | d | Es verdadero si se ha concedido al menos uno de los dos, la precisa o la aproximada |
| | | e | Muestra el diálogo del sistema, que pide los dos permisos a la vez |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* La ubicación es un permiso **peligroso**: se pide al usarlo, con un lanzador, y la persona puede dar solo la aproximada, que basta para una distancia en kilómetros. Por eso se comprueba `ACCESS_COARSE_LOCATION` y se acepta cualquiera de los dos. Ninguna línea concede nada sin preguntar (la b). *(En la actividad: [A35, pasos 3 y 4](../UD3-persistencia-y-servicios/actividades/A35-ubicacion.md#paso-3--la-pieza-el-permiso-la-posición-y-la-distancia) y [Más práctica](../UD3-persistencia-y-servicios/actividades/A35-ubicacion.md#1-solo-la-ubicación-aproximada); en la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa).)*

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `guardar` ya no pone un `ValoraUiState()` nuevo, como en la semana 8: **copia** el estado cambiando solo `nueva`, y `enCentro` se queda como estaba. Después de una valoración, la siguiente persona sigue en el centro. Dónde se está es estado de la app, compartido por `PantallaCentro` y `PantallaValorar`. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa).)*

**13.** En `ComprobarCentro`, `tienePermisoUbicacion(context: Context): Boolean` se pregunta cada vez que se pulsa el botón, y no una sola vez al abrir la app, porque el permiso puede cambiar mientras tanto: el de **Only this time**, por ejemplo, Android lo quita poco después de cerrar la app.

```kotlin
        Button(onClick = {
            if (tienePermisoUbicacion(context)) medir() else pedirPermiso.launch(PERMISOS_UBICACION)
        }) {
            Text("Comprobar la ubicación")
        }
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El permiso de una sola vez dura mientras la app está en uso; al volver a abrirla, sale otra vez el diálogo. La persona también puede quitarlo desde los ajustes. Por eso se mira justo antes de usar la ubicación. *(En la actividad: [A35, Más práctica](../UD3-persistencia-y-servicios/actividades/A35-ubicacion.md#2-solo-esta-vez).)*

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

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada `pointerInput` reconoce su gesto. El de arrastre espera a que el dedo se mueva una distancia mínima (en inglés, *touch slop*): por debajo, el de toque se lo queda y sale un punto; por encima, es un arrastre y sale un trazo. El mismo movimiento es una cosa o la otra. *(En la actividad: [A43, paso 5](../UD4-multimedia/actividades/A43-canvas-y-gestos.md#paso-5--el-detalle-los-gestos) y [Más práctica](../UD4-multimedia/actividades/A43-canvas-y-gestos.md#2-un-trazo-de-una-sola-posición).)*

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El aviso no lo espera la pantalla, sino **WorkManager**: `enqueue` le da el encargo a Android, que lo guarda y llama a `doWork` de `AvisoWorker` cuando llega la hora, con la app abierta o cerrada. Por eso la notificación llega a los 10 segundos aunque la app se cierre al momento. *(En la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--el-recordatorio-y-el-aviso-sin-conexión); en la actividad: [A36, paso 5](../UD3-persistencia-y-servicios/actividades/A36-aviso.md#paso-5--más-tarde-el-trabajo-de-workmanager).)*

**16.** En un móvil con Android 12 (API 32), `puedeAvisar` da `false` hasta que la persona concede el permiso de notificaciones en el diálogo, igual que en Android 13.

```kotlin
// ¿Se pueden mostrar notificaciones? Antes de Android 13 (API 33) no hace falta pedir permiso
fun puedeAvisar(context: Context): Boolean =
    Build.VERSION.SDK_INT < 33 || ContextCompat.checkSelfPermission(
        context, Manifest.permission.POST_NOTIFICATIONS
    ) == PackageManager.PERMISSION_GRANTED
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con la API 32, `Build.VERSION.SDK_INT < 33` ya es verdadero, y `||` no mira lo de la derecha: `puedeAvisar` da `true` y el botón programa el aviso sin mostrar ningún diálogo. El permiso `POST_NOTIFICATIONS` solo existe desde Android 13. *(En la actividad: [A36, paso 3](../UD3-persistencia-y-servicios/actividades/A36-aviso.md#paso-3--la-pieza-el-permiso-y-la-notificación).)*

**17.** Son líneas de `Aviso.kt` de valora (semana 10). `context` es un `Context`, `segundos` un `Long`, `trabajo` la petición que se construye y `gestor` el `NotificationManagerCompat`. Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `NotificationChannelCompat.Builder("avisos", NotificationManagerCompat.IMPORTANCE_DEFAULT).setName("Avisos")` | a | Le da el encargo a Android, que lo guarda aunque se cierre la app |
| 2 | `class AvisoWorker(context: Context, params: WorkerParameters) : Worker(context, params)`, con su `doWork` | b | Muestra la notificación al momento, sin esperar |
| 3 | `OneTimeWorkRequestBuilder<AvisoWorker>().setInitialDelay(segundos, TimeUnit.SECONDS)` | c | El encargo, de una sola vez, con su retraso en segundos |
| 4 | `WorkManager.getInstance(context).enqueue(trabajo)` | d | El canal: la persona puede silenciarlo sin quitar el permiso entero |
| | | e | Lo que Android ejecuta en segundo plano cuando llega la hora |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Desde Android 8, cada notificación va en un **canal**, que se crea la primera vez; si se silencia, el trabajo se ejecuta igual pero no se ve nada. El trabajo es una clase que hereda de `Worker`, y el encargo dice cuál y cuándo. Mostrar al momento (la b) es `gestor.notify(1, notificacion)`, dentro de `mostrarAviso`, que llama `doWork`. *(En la actividad: [A36, pasos 3 y 5](../UD3-persistencia-y-servicios/actividades/A36-aviso.md#paso-3--la-pieza-el-permiso-y-la-notificación) y [Más práctica](../UD3-persistencia-y-servicios/actividades/A36-aviso.md#1-silenciar-el-canal).)*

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En modo avión no hay red activa: `estadoRed` devuelve «Sin conexión» y `recargar()` no sube `recargas`. Las líneas no vuelven a descargar, así que **se quedan los datos que había**, y debajo sale «Sin conexión: no se ha recargado». Antes de recargar se pregunta. *(En la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--el-recordatorio-y-el-aviso-sin-conexión); en la actividad: [A37, paso 3](../UD3-persistencia-y-servicios/actividades/A37-conectividad.md#paso-3--la-pieza-el-estado-de-la-red).)*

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `start()` empieza a sonar y **vuelve enseguida**: la pantalla no se queda esperando. «Terminado» llega después, por el evento: cuando el sonido acaba, el reproductor llama a la función de `setOnCompletionListener`, que lo libera y llama a `alTerminar`. *(En la actividad: [A41, paso 4](../UD4-multimedia/actividades/A41-sonido.md#paso-4--la-pieza-que-reproduce-el-sonido).)*

**20.** En `Sonido.kt`, si se cambia `R.raw.ding` por `R.raw.otro`, y en `res/raw` solo está `ding.wav`, el proyecto no compila: `R.raw.otro` sale en rojo con `Unresolved reference 'otro'`.

```kotlin
    val reproductor = MediaPlayer.create(context, R.raw.otro)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La clase `R` solo tiene los archivos que hay en `res/raw`. El nombre se comprueba al compilar, antes de que la app llegue a ejecutarse: un nombre mal escrito no puede fallar en el móvil. *(En la actividad: [A41, Más práctica](../UD4-multimedia/actividades/A41-sonido.md#2-un-sonido-que-no-existe).)*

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La estrella no salta: empieza a encoger desde el tamaño al que había llegado, y el contador suma **uno solo**, medio segundo después del segundo toque. La primera animación no llega a terminar, y no avisa. Una animación implícita siempre va hacia el último valor final. *(En la actividad: [A42, Más práctica](../UD4-multimedia/actividades/A42-animacion.md#1-pulsar-a-mitad-de-la-animación).)*

**22.** Son líneas de `camara` (A44). `foto` es un `Bitmap`, `salida` el flujo de escritura del archivo, `imagen` el `ImageProxy` que entrega CameraX y `context` un `Context`. Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `foto.compress(Bitmap.CompressFormat.JPEG, 80, salida)` | a | Un archivo de la carpeta privada de la app, que se borra al desinstalarla; cada foto nueva lo sustituye |
| 2 | `rememberLauncherForActivityResult(ActivityResultContracts.TakePicturePreview()) { … }` | b | Libera la imagen: la cámara la necesita para la siguiente |
| 3 | `imagen.close()` | c | Guarda la foto en la galería, donde la ven las demás apps |
| 4 | `File(context.filesDir, "foto.jpg")` | d | Abre la app Cámara y devuelve una miniatura, o `null` si se cancela |
| | | e | Convierte el mapa de bits a JPEG, con calidad 80, de 0 a 100 |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Un `Bitmap` es la imagen en memoria, píxel a píxel, y `compress` la escribe como JPEG: es la conversión. `filesDir` es la carpeta privada: ninguna otra app la ve y la foto no sale en la galería (la c); para eso haría falta `MediaStore`. *(En la actividad: [A44, pasos 5 y 7](../UD4-multimedia/actividades/A44-camara.md#paso-5--el-detalle-la-foto-de-la-cámara-del-sistema) y [Más práctica](../UD4-multimedia/actividades/A44-camara.md#1-dónde-está-la-foto).)*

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La app **no se cierra**: el error llega al oyente como un cambio más del reproductor, `estadoVideo` lo traduce y la pantalla dice «Vídeo: error: ERROR_CODE_DECODING_FAILED». Es el control de errores de un reproductor: el error es un estado, y va el primero del `when`. *(En la actividad: [A45, Más práctica](../UD4-multimedia/actividades/A45-video.md#1-un-error-del-reproductor).)*

**24.** En `grabadora` (A46), `grabador` es el `MediaRecorder` que devolvió `empezarGrabacion`. Si se pulsa **Grabar** y, enseguida, **Parar**, la app se cierra: sin ningún sonido grabado, `stop()` no puede cerrar el archivo como un MP4 válido y lanza una `RuntimeException` que nadie captura.

```kotlin
// Para la grabación, cierra el archivo y libera el grabador
fun pararGrabacion(grabador: MediaRecorder) {
    grabador.stop()
    grabador.release()
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `stop()` para la grabación y cierra el archivo; si no hay nada grabado, falla. Como ninguna línea tiene un `try`/`catch`, la excepción cierra la app. Una app real la capturaría, borraría el archivo y diría que la grabación es demasiado corta. *(En la actividad: [A46, Más práctica](../UD4-multimedia/actividades/A46-grabar-audio.md#1-parar-sin-haber-grabado).)*

**25.** En valora (semana 12), `nueva` es la `Valoracion` que se va a guardar. Al guardar 4, 3, 5 con «Muy claras las clases», Logcat, con `tag:valora`, muestra `guardar: Valoracion(docente=4, materiales=3, clases=5, comentario=Muy claras las clases, id=0)`: el `id` sale 0 porque `nueva` lleva el valor por defecto, y el número de la fila lo pone la base de datos al insertarla.

```kotlin
    fun guardar() {
        val nueva = _uiState.value.nueva
        Log.d("valora", "guardar: $nueva")
        viewModelScope.launch { dao.insertar(nueva) }
        _uiState.update { it.copy(nueva = Valoracion(0, 0, 0)) }
    }
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `Log.d("valora", …)` escribe un mensaje con la etiqueta `valora`, y una `data class` se escribe sola con sus campos, en orden. La valoración que se está haciendo nunca tiene `id`: es `@PrimaryKey(autoGenerate = true) val id: Int = 0`, y es la base de datos la que da a la fila 1, 2, 3… El mensaje dice lo que se va a guardar, que es justo lo que interesa ver si algo falla. *(En la guía: [valora, semana 12](../proyectos/valora/guia.md#semana-12--el-apk-logcat-y-la-documentación).)*
