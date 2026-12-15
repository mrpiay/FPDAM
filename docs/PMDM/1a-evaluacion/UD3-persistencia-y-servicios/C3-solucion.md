# PMDM · Cuestionario C3 · soluciones

Los errores de compilación son los reales: los que da Gradle al compilar, en una copia recién hecha de la semana de valora o del proyecto terminado de la actividad que dice la pregunta, con el cambio que pide; la ruta de cada error es la de la copia en `C:\dam\pmdm\c3`. Lo que se ve en el emulador es lo que dicen los «Comprueba que…» de las actividades y de la guía de valora.

## Cuestiones sobre las actividades y el proyecto

### Las actividades

**1.** De [A31, paso 3](actividades/A31-almacen.md#paso-3--la-pieza-la-entidad-el-dao-y-la-base-de-datos), `NotasBd.kt`: la entidad y el DAO. `Nota` tiene dos propiedades, `id`, un `Int`, y `texto`, un `String`; `insertar(nota: Nota)` es `suspend` y no devuelve nada, y `todas()` devuelve un `Flow<List<Nota>>`. El ViewModel crea cada nota con `Nota(texto = texto)`, sin dar el `id`.

```kotlin
// La entidad: la tabla «notas»; cada objeto Nota es una fila
@Entity(tableName = "notas")
data class Nota(
    @PrimaryKey(autoGenerate = true) val id: Int = 0, // el id lo pone la base de datos
    val texto: String
)

// El DAO: las operaciones con la tabla
@Dao
interface NotaDao {
    @Insert
    suspend fun insertar(nota: Nota)

    // Un Flow: avisa con la lista nueva cada vez que cambia la tabla
    @Query("SELECT * FROM notas ORDER BY id")
    fun todas(): Flow<List<Nota>>
}
```

En una copia del proyecto terminado de A31, cambia en la consulta `FROM notas` por `FROM nota` y pulsa *Build > Make Project*. Copia la primera línea del error.

- a) ¿Qué dicen `@Entity(tableName = "notas")` y `@PrimaryKey(autoGenerate = true)`? ¿Por qué el `id` vale `0` por defecto, si cada nota guardada tiene el suyo?
- b) ¿Qué falla con el cambio? ¿Quién lo descubre y cuándo: al compilar o al añadir una nota en el emulador?
- c) ¿Por qué `todas()` devuelve un `Flow` y no una `List`? ¿Qué tiene que hacer la pantalla después de añadir una nota para ver la lista nueva?

**Respuesta.**

- a) `@Entity(tableName = "notas")` dice que la clase `Nota` es una tabla, `notas`, y que cada objeto `Nota` es una fila, con una columna por propiedad (`id` y `texto`). `@PrimaryKey(autoGenerate = true)` dice que `id` es la clave de la tabla y que la pone la base de datos. Con `0`, Room entiende que la nota todavía no tiene `id`, y SQLite le da el siguiente libre al insertarla: por eso el ViewModel crea la nota solo con el texto.
- b) La consulta pide una tabla que no existe, y el proyecto no compila:

  ```
  e: [ksp] C:/dam/pmdm/c3/almacen/app/src/main/java/dam/almacen/NotasBd.kt:29: There is a problem with the query: [SQLITE_ERROR] SQL error or missing database (no such table: nota)
  ```

  Lo descubre Room **al compilar**: `room-compiler`, que ejecuta KSP, lee el SQL de cada `@Query`, lo comprueba con las tablas de las entidades y escribe el código del DAO. Si el SQL está mal, no escribe nada y la compilación se para. La app no llega al emulador. Debajo sale un segundo error en la misma línea (`Not sure how to convert the query result…`), que es consecuencia del primero: sin una consulta válida, Room no sabe qué devolver.
- c) Un `Flow` no devuelve la lista una sola vez: avisa con la lista nueva **cada vez que cambia la tabla**. La pantalla no tiene que hacer nada después de añadir: al insertar la fila, `todas()` emite la lista nueva y la pantalla se vuelve a dibujar con ella. Con una `List`, habría que volver a leer a mano después de cada inserción.

([A31, paso 3](actividades/A31-almacen.md#paso-3--la-pieza-la-entidad-el-dao-y-la-base-de-datos); [UD3, apartado 2](apuntes.md#2-una-base-de-datos-en-el-móvil-room).)

**2.** De [A31, paso 4](actividades/A31-almacen.md#paso-4--el-detalle-el-viewmodel-y-la-pantalla-conectada): `NotasViewModel.kt` y `PantallaNotas`, de `MainActivity.kt`. `application` es la `Application`; `dao` es el `NotaDao` de la pregunta anterior; `notas` es un `StateFlow<List<String>>`; `anadir(texto: String)` no devuelve nada, y `viewModel::anadir` es la función `anadir` pasada como aviso, una `(String) -> Unit`. `CampoNota(onAnadir: (String) -> Unit)` es el campo con el botón **Añadir**.

```kotlin
// Lee y guarda las notas. Es un AndroidViewModel: abrir la base de datos necesita la aplicación
class NotasViewModel(application: Application) : AndroidViewModel(application) {
    private val dao = NotasBd.obtener(application).notaDao()

    // Las notas guardadas, como estado para la pantalla: cambian solas cuando cambia la tabla
    val notas: StateFlow<List<String>> = dao.todas()
        .map { filas -> filas.map { it.texto } }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    // Guarda una nota en una corrutina: la base de datos no se usa desde el hilo principal
    fun anadir(texto: String) {
        viewModelScope.launch { dao.insertar(Nota(texto = texto)) }
    }
}
```

```kotlin
    val notas by viewModel.notas.collectAsState()
    Column(modifier = modifier.padding(16.dp)) {
        CampoNota(onAnadir = viewModel::anadir)
```

En una copia del proyecto terminado de A31, cambia la línea de dentro de `anadir` por esta y pulsa *Build > Make Project*:

```kotlin
        dao.insertar(Nota(texto = texto))
```

- a) ¿Qué error sale? ¿Por qué `dao.insertar` no se puede llamar así, y qué hace `viewModelScope.launch`?
- b) ¿Por qué `NotasViewModel` hereda de `AndroidViewModel`, y no de `ViewModel`, como el de `giro`?
- c) ¿Qué hacen `.map { filas -> filas.map { it.texto } }` y `stateIn(…, emptyList())`? ¿Qué se ve en la pantalla antes de que llegue la primera lectura de la base de datos?

**Respuesta.**

- a) No compila:

  ```
  e: file:///C:/dam/pmdm/c3/almacen/app/src/main/java/dam/almacen/NotasViewModel.kt:23:13 Suspend function 'suspend fun insertar(nota: Nota): Unit' can only be called from a coroutine or another suspend function.
  ```

  `insertar` es `suspend`: guardar en la base de datos tarda, y la función puede pausarse mientras espera sin bloquear el hilo. Una función así solo se llama desde una corrutina (o desde otra `suspend`), y `anadir` es una función normal, que llama el botón. `viewModelScope.launch { … }` empieza una corrutina unida al ViewModel: guarda sin bloquear la pantalla, y se cancela sola si el ViewModel desaparece.
- b) Abrir la base de datos necesita la aplicación (el contexto): `NotasBd.obtener(application)`. Un `AndroidViewModel` recibe la `Application` al crearse; un `ViewModel` normal, no. `viewModel()` sabe crear los dos.
- c) El primer `map` convierte cada lista de `Nota` que emite `todas()` en una lista de textos, que es lo que dibuja la pantalla. `stateIn` convierte el `Flow` en un `StateFlow`, que siempre tiene un valor y que la pantalla lee con `collectAsState()`; `emptyList()` es ese valor hasta la primera lectura. Por eso, antes de que llegue lo guardado, la pantalla dibuja la lista vacía y `Notas guardadas: 0`, y enseguida se vuelve a dibujar con las notas de la base de datos.

([A31, paso 4](actividades/A31-almacen.md#paso-4--el-detalle-el-viewmodel-y-la-pantalla-conectada); [UD3, apartado 2](apuntes.md#2-una-base-de-datos-en-el-móvil-room) y [apartado 4](apuntes.md#4-lo-que-tarda-asincronía).)

**3.** De [A32](actividades/A32-ajustes.md): `Ajustes.kt` ([paso 3](actividades/A32-ajustes.md#paso-3--la-pieza-leer-y-guardar-el-peso)) y `PantallaAjustes` ([paso 4](actividades/A32-ajustes.md#paso-4--el-detalle-la-pantalla-lee-y-guarda-el-peso)). `Context.ajustes` es el almacén de preferencias, un `DataStore<Preferences>`; `PESO` es una `Preferences.Key<Int>`; `leerPeso(context: Context)` devuelve un `Flow<Int>`, y `guardarPeso(context: Context, peso: Int)` es `suspend` y no devuelve nada. En la pantalla, `context` es el `Context`; `alcance`, un `CoroutineScope`; `peso`, un `Int`, y `FilaPeso(peso: Int, onChanged: (Int) -> Unit)` es la fila `− Peso: 3 +`.

```kotlin
// Las preferencias de la app: pares clave y valor, en el archivo «ajustes» del móvil
private val Context.ajustes by preferencesDataStore(name = "ajustes")

// La clave del peso: un número
private val PESO = intPreferencesKey("peso")

// El peso guardado, como Flow: avisa cada vez que cambia. 1 si todavía no hay ninguno
fun leerPeso(context: Context): Flow<Int> =
    context.ajustes.data.map { it[PESO] ?: 1 }
```

```kotlin
    val context = LocalContext.current
    val alcance = rememberCoroutineScope()
    val peso by remember { leerPeso(context) }.collectAsState(initial = 1)
    Box(modifier = modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        FilaPeso(
            peso = peso,
            onChanged = { nuevo -> alcance.launch { guardarPeso(context, nuevo) } }
        )
    }
```

En una copia del proyecto terminado de A32, cambia en `leerPeso` el `?: 1` por `?: 3`, **desinstala** la app y pulsa ▶. Mira el peso, pulsa **+** una vez y, después, pulsa **Stop** (■) y abre la app desde su icono.

- a) ¿Qué peso sale al abrirla la primera vez, después de pulsar **+** y al volver a abrirla? ¿Por qué el valor por defecto deja de importar después de pulsar **+**?
- b) Al pulsar **+**, `onChanged` solo guarda: no cambia `peso`. ¿Cómo llega el peso nuevo a la pantalla?
- c) ¿Por qué `preferencesDataStore` está fuera de cualquier función, y por qué `leerPeso(context)` va dentro de `remember`?

**Respuesta.**

- a) `Peso: 3`, después `Peso: 4` y, al volver a abrirla, `Peso: 4`. Al desinstalar se borra el archivo de preferencias, y la clave `peso` no existe: la lectura da `null` y `?: 3` pone el valor por defecto. Al pulsar **+**, se guarda un 4 con la clave `peso`: desde entonces la clave existe, y la lectura da lo guardado. El valor por defecto solo se usa mientras no hay nada guardado. (El `initial = 1` de `collectAsState` es lo que vale el estado antes de la primera lectura, que llega enseguida.)
- b) Por el `Flow`: `guardarPeso` escribe el archivo, DataStore avisa, `leerPeso` emite el 4, `collectAsState` cambia el estado y Compose vuelve a dibujar la fila. Lo que se ve es siempre lo que hay guardado. `alcance.launch` hace falta porque `guardarPeso` es `suspend`: escribir el archivo tarda.
- c) `preferencesDataStore(name = "ajustes")` declara el archivo **una sola vez** para toda la app; dentro de una función se crearía otro almacén para el mismo archivo cada vez que se llamara, y DataStore no lo permite. `remember` hace que el `Flow` se cree una vez, la primera vez que se dibuja la pantalla, y no uno nuevo en cada redibujado.

([A32, paso 3](actividades/A32-ajustes.md#paso-3--la-pieza-leer-y-guardar-el-peso), [paso 4](actividades/A32-ajustes.md#paso-4--el-detalle-la-pantalla-lee-y-guarda-el-peso) y [«Hazlo tú»](actividades/A32-ajustes.md#hazlo-tú); [UD3, apartado 3](apuntes.md#3-preferencias-datastore).)

**4.** De [A33](actividades/A33-descarga.md): `Descarga.kt` ([paso 3](actividades/A33-descarga.md#paso-3--la-pieza-descargartareas-con-retrofit)) y `cargar`, de `MainActivity.kt` ([paso 4](actividades/A33-descarga.md#paso-4--el-detalle-descargar-y-pasar-de-un-estado-a-otro)). `Tarea` tiene `userId` e `id`, dos `Int`; `title`, un `String`, y `completed`, un `Boolean`. `tareas(usuario: Int)` es `suspend` y devuelve un `List<Tarea>`, igual que `descargarTareas(usuario: Int)`; `cargar(usuario: Int)` devuelve un `Estado`, y `e.code()`, el código de la respuesta, un `Int`.

```kotlin
// Una tarea, como viene en el JSON: { "userId": 1, "id": 1, "title": "…", "completed": false }
data class Tarea(val userId: Int, val id: Int, val title: String, val completed: Boolean)

// La interfaz: cada función es una petición. Retrofit escribe el código que la hace
interface ServicioTareas {
    // GET a URL_BASE + "users/1/todos", "users/2/todos"…
    @GET("users/{usuario}/todos")
    suspend fun tareas(@Path("usuario") usuario: Int): List<Tarea>
}

// La parte común de todas las direcciones (termina en /)
private const val URL_BASE = "https://jsonplaceholder.typicode.com/"
```

```kotlin
// Descarga y convierte el resultado en un estado: los datos o el error
suspend fun cargar(usuario: Int): Estado =
    try {
        Estado.Datos(descargarTareas(usuario))
    } catch (e: HttpException) {
        Estado.Error("código ${e.code()}")
    } catch (e: IOException) {
        Estado.Error("sin conexión")
    }
```

En una copia del proyecto terminado de A33, cambia `@GET("users/{usuario}/todos")` por `@GET("users/{usuario}/tareas")` y pulsa ▶. Después, déjalo como estaba, pulsa ▶, activa el **modo avión** en el emulador y toca **Usuario 1**.

- a) ¿Qué dice la pantalla cada vez? ¿Por qué rama de `cargar` pasa cada una, y qué diferencia hay entre las dos?
- b) ¿Qué hace `@Path("usuario")`? ¿A qué dirección se pide al tocar **Usuario 2**?
- c) ¿Por qué las propiedades de `Tarea` se llaman `userId`, `id`, `title` y `completed`, y no `usuario`, `numero`, `titulo` y `hecha`?

**Respuesta.**

- a) Con la dirección cambiada, `Error: código 404`; en modo avión, `Error: sin conexión`. En los dos casos la app sigue abierta. El 404 pasa por `catch (e: HttpException)`: el servidor **sí responde**, pero con el código 404, *no encontrado*, porque esa dirección no existe, y Retrofit lanza `HttpException`. En modo avión no llega **ninguna respuesta**, y la petición falla con `IOException`. `cargar` convierte cada caso en un estado, y la pantalla dibuja el que toca.
- b) Pone el valor del parámetro `usuario` en el hueco `{usuario}` de la dirección. Con **Usuario 2**, Retrofit pide `https://jsonplaceholder.typicode.com/users/2/todos`: la URL base, que termina en `/`, seguida de lo que dice `@GET` con el 2 en su sitio.
- c) Porque el conversor, Gson, empareja cada campo del JSON con la propiedad **del mismo nombre** de la `data class`. El JSON trae `userId`, `id`, `title` y `completed`; con otros nombres, Gson no encontraría dónde poner cada valor.

([A33, paso 3](actividades/A33-descarga.md#paso-3--la-pieza-descargartareas-con-retrofit), [paso 4](actividades/A33-descarga.md#paso-4--el-detalle-descargar-y-pasar-de-un-estado-a-otro) y [«Una dirección que no existe»](actividades/A33-descarga.md#1-una-dirección-que-no-existe); [UD3, apartado 5](apuntes.md#5-datos-de-internet-http-y-json).)

**5.** De [A33](actividades/A33-descarga.md): `Estado` y `ContenidoEstado` ([paso 2](actividades/A33-descarga.md#paso-2--el-esqueleto-los-tres-estados-en-la-pantalla)), y el principio de `PantallaDescarga` ([paso 4](actividades/A33-descarga.md#paso-4--el-detalle-descargar-y-pasar-de-un-estado-a-otro)). `estado` es un `Estado`; `usuario`, un `Int`; `cargar(usuario: Int)` es `suspend` y devuelve un `Estado`, y `ListaTareas(tareas: List<Tarea>)` dibuja los datos.

```kotlin
// Los tres estados de una descarga
sealed interface Estado {
    data object Cargando : Estado
    data class Error(val mensaje: String) : Estado
    data class Datos(val tareas: List<Tarea>) : Estado
}
```

```kotlin
// Lo que se ve según el estado
@Composable
fun ContenidoEstado(estado: Estado) {
    when (estado) {
        Estado.Cargando -> Text("Cargando…")
        is Estado.Error -> Text("Error: ${estado.mensaje}")
        is Estado.Datos -> ListaTareas(tareas = estado.tareas)
    }
}
```

```kotlin
    var usuario by rememberSaveable { mutableIntStateOf(1) }
    // remember(usuario): al cambiar el usuario, el estado vuelve a empezar en Cargando
    var estado by remember(usuario) { mutableStateOf<Estado>(Estado.Cargando) }
    LaunchedEffect(usuario) {
        estado = cargar(usuario)
    }
```

En una copia del proyecto terminado de A33, borra la línea `is Estado.Datos -> ListaTareas(tareas = estado.tareas)` y pulsa *Build > Make Project*. Copia la línea del error.

- a) ¿Qué error sale? ¿Qué tiene que ver con que `Estado` sea una `sealed interface`?
- b) ¿Qué hace `LaunchedEffect(usuario)` al abrir la app y al tocar **Usuario 2**?
- c) ¿Para qué sirve el `usuario` de `remember(usuario)`? Al tocar **Usuario 2**, ¿qué se vería mientras llegan sus tareas si fuera solo `remember`?

**Respuesta.**

- a) No compila:

  ```
  e: file:///C:/dam/pmdm/c3/descarga/app/src/main/java/dam/descarga/MainActivity.kt:93:5 'when' expression must be exhaustive. Add the 'is Datos' branch or an 'else' branch.
  ```

  *Sealed* (sellada) quiere decir que `Estado` no tiene más casos que los tres que hay en su archivo, y el compilador lo sabe: por eso un `when` que trata los tres no necesita `else`, y uno al que le falta un caso es un error. Sin la rama, la pantalla no tendría qué dibujar con los datos, y el compilador lo avisa antes de ejecutar.
- b) Lanza una corrutina que descarga: al mostrarse la pantalla, con el usuario 1, y otra vez cada vez que cambia su clave, `usuario`. Al tocar **Usuario 2**, la clave cambia: si la descarga anterior no ha terminado, se cancela, y empieza la del usuario 2. Al terminar, `estado = cargar(usuario)` guarda los datos o el error, y la pantalla se vuelve a dibujar.
- c) Con `remember(usuario)`, al cambiar el usuario el estado vuelve a empezar en `Cargando`, y la pantalla dice `Cargando…` mientras llegan las tareas nuevas. Con `remember` solo, el estado se conservaría: se seguirían viendo las tareas del usuario 1, debajo de `Usuario 2`, hasta que llegaran las del 2.

([A33, paso 2](actividades/A33-descarga.md#paso-2--el-esqueleto-los-tres-estados-en-la-pantalla) y [paso 4](actividades/A33-descarga.md#paso-4--el-detalle-descargar-y-pasar-de-un-estado-a-otro); [UD3, apartado 4](apuntes.md#4-lo-que-tarda-asincronía) y [apartado 5](apuntes.md#5-datos-de-internet-http-y-json).)

**6.** De [A34](actividades/A34-sensores.md): `esSacudida` y parte de `AlAgitar`, de `Sacudidas.kt` ([paso 3](actividades/A34-sensores.md#paso-3--la-pieza-detectar-las-sacudidas)), y `PantallaSacudidas`, de `MainActivity.kt` ([paso 4](actividades/A34-sensores.md#paso-4--el-detalle-la-pantalla-escucha-y-cuenta)). `esSacudida(x: Float, y: Float, z: Float)` devuelve un `Boolean`; `UMBRAL` es un `Float`, `2.7f`; `gestor` es el `SensorManager`; `acelerometro`, un `Sensor?`; `oyente`, el `SensorEventListener`; `ultima` y `ahora`, dos `Long` (milisegundos); `accion` es la última versión de `onSacudida`, una `() -> Unit`, y `sacudidas`, un `Int`.

```kotlin
// ¿Es una sacudida? El módulo de la aceleración, en gravedades: en reposo vale 1
fun esSacudida(x: Float, y: Float, z: Float): Boolean =
    sqrt(x * x + y * y + z * z) / SensorManager.GRAVITY_EARTH > UMBRAL
```

```kotlin
            override fun onSensorChanged(event: SensorEvent) {
                val (x, y, z) = event.values
                val ahora = System.currentTimeMillis()
                if (esSacudida(x, y, z) && ahora - ultima > 1000) {
                    ultima = ahora
                    accion()
                }
            }
```

```kotlin
        // Si el móvil no tiene acelerómetro, no se registra nada
        if (acelerometro != null) {
            gestor.registerListener(oyente, acelerometro, SensorManager.SENSOR_DELAY_UI)
        }
        onDispose { gestor.unregisterListener(oyente) }
```

```kotlin
    var sacudidas by rememberSaveable { mutableIntStateOf(0) }
    AlAgitar(onSacudida = { sacudidas++ })
    Contador(sacudidas = sacudidas, modifier = modifier)
```

En una copia del proyecto terminado de A34, borra `&& ahora - ultima > 1000` del `if`, pulsa ▶ y ejecuta una vez la línea de `adb` que agita el móvil virtual. Después, déjalo como estaba y repítelo.

- a) ¿Qué compara `esSacudida`? ¿Por qué divide entre `SensorManager.GRAVITY_EARTH`, y cuánto da con el móvil quieto encima de la mesa?
- b) ¿Qué pasa con el contador sin la comprobación de `ultima`, y qué pasa con ella? ¿Para qué está?
- c) ¿Cuándo se ejecuta `registerListener` y cuándo `onDispose`? ¿Por qué no se deja el oyente registrado siempre?

**Respuesta.**

- a) Calcula el módulo de la aceleración, `√(x² + y² + z²)`, lo pasa a gravedades dividiendo entre la gravedad de la Tierra (unos 9,8 m/s²) y lo compara con el umbral, 2,7 gravedades. Quieto, el acelerómetro solo mide la gravedad: el módulo vale 1. Solo un movimiento brusco suma lo bastante para pasar de 2,7.
- b) Sin la comprobación, una sola orden suma dos o más: mientras el móvil virtual está agitado, el sensor envía varios valores seguidos por encima del umbral, y cada uno cuenta. Con ella, suma una: después de una sacudida, las que llegan antes de un segundo se ignoran. Así un solo movimiento cuenta una sola vez.
- c) El bloque de `DisposableEffect`, con `registerListener`, se ejecuta cuando `AlAgitar` aparece en la pantalla; `onDispose`, cuando se quita, y quita el oyente. Un sensor escuchando gasta batería: se escucha solo mientras se ve la pantalla que lo usa. El `if` evita registrar nada en un móvil sin acelerómetro, donde `getDefaultSensor` da `null`.

([A34, paso 3](actividades/A34-sensores.md#paso-3--la-pieza-detectar-las-sacudidas) y [paso 4](actividades/A34-sensores.md#paso-4--el-detalle-la-pantalla-escucha-y-cuenta); [UD3, apartado 7](apuntes.md#7-sensores).)

**7.** De [A35](actividades/A35-ubicacion.md): `pedirPosicion`, de `Ubicacion.kt` ([paso 3](actividades/A35-ubicacion.md#paso-3--la-pieza-el-permiso-la-posición-y-la-distancia)), y parte de `PantallaUbicacion`, de `MainActivity.kt` ([paso 4](actividades/A35-ubicacion.md#paso-4--el-detalle-pedir-el-permiso-y-la-posición)). `pedirPosicion(context: Context, alRecibir: (Location?) -> Unit)` no devuelve nada; `texto` es un `String`; `textoDistancia(posicion: Location)` devuelve un `String`; `respuesta` es un `Map<String, Boolean>`, con cada permiso y si se concedió; `tienePermisoUbicacion(context: Context)` devuelve un `Boolean`, y `PERMISOS_UBICACION`, un `Array<String>` con `ACCESS_FINE_LOCATION` y `ACCESS_COARSE_LOCATION`.

```kotlin
// Pide la posición actual y avisa con ella (null si no se sabe). Hace falta el permiso: @SuppressLint
@SuppressLint("MissingPermission")
fun pedirPosicion(context: Context, alRecibir: (Location?) -> Unit) {
    LocationServices.getFusedLocationProviderClient(context)
        .getCurrentLocation(Priority.PRIORITY_HIGH_ACCURACY, null)
        .addOnSuccessListener { alRecibir(it) }
        .addOnFailureListener { alRecibir(null) }
}
```

```kotlin
    // Con el permiso concedido: se pide la posición y se dice a qué distancia está la plaza
    fun buscar() {
        texto = "Buscando…"
        pedirPosicion(context) { recibida ->
            texto = if (recibida == null) "No se sabe dónde estás" else textoDistancia(recibida)
        }
    }

    // El lanzador muestra el diálogo del permiso y recibe la respuesta
    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { respuesta ->
        if (respuesta.values.any { it }) buscar() else texto = "Sin permiso de ubicación"
    }
```

```kotlin
        Button(onClick = {
            if (tienePermisoUbicacion(context)) buscar() else pedirPermiso.launch(PERMISOS_UBICACION)
        }) {
```

En una copia del proyecto terminado de A35, borra la línea `@SuppressLint("MissingPermission")` y pulsa *Build > Make Project*. Mira también cómo marca Android Studio la llamada a `getCurrentLocation` en el editor.

- a) Con el permiso ya concedido, ¿en qué orden cambia `texto` al pulsar **¿Dónde estoy?**? ¿Por qué lo de dentro de `pedirPosicion(context) { … }` no se ejecuta enseguida?
- b) ¿Por qué se usa `respuesta.values.any { it }`, y no que se concedan los dos permisos? ¿Qué pasa si en el diálogo se elige **Approximate**?
- c) Sin la línea `@SuppressLint`, ¿compila? ¿Qué avisa Android Studio, y por qué aquí se puede callar ese aviso?

**Respuesta.**

- a) Primero `Buscando…` y, cuando llega la posición, la distancia (`A 487.2 km de la plaza del Obradoiro`, desde la Puerta del Sol) o `No se sabe dónde estás`. `pedirPosicion` solo **pide** la posición y vuelve enseguida; la respuesta llega más tarde, a `addOnSuccessListener`, que llama a `alRecibir` con ella: es entonces cuando se ejecuta lo de dentro de las llaves y cambia `texto`.
- b) Basta con uno: desde Android 12, la persona puede dar solo la ubicación aproximada aunque la app pida las dos, y para una distancia en kilómetros es suficiente. Con **Approximate**, `respuesta` dice `true` para `ACCESS_COARSE_LOCATION`, `any` da `true` y la app busca igual; la distancia puede variar algo, porque la posición aproximada se desplaza a propósito. La app tiene que funcionar con lo que se conceda.
- c) Compila: *Build > Make Project* termina con `BUILD SUCCESSFUL`. Pero Android Studio marca en rojo la llamada a `getCurrentLocation`, con el aviso de lint `Call requires permission which may be rejected by user: code should explicitly check to see if permission is available (with checkPermission) or explicitly handle a potential SecurityException` (`MissingPermission`): la posición está protegida por un permiso peligroso, y dentro de `pedirPosicion` nada comprueba que se tenga. Aquí se puede callar porque lo comprueba quien llama: el botón solo llama a `buscar()` si `tienePermisoUbicacion(context)` da `true`, y el lanzador, solo si se ha concedido algún permiso. El aviso no cambia lo que hace la app: `@SuppressLint` solo le dice a Android Studio que esa comprobación ya está hecha en otro sitio. (Al revisar el proyecto con lint, con `gradlew lintDebug`, ese aviso cuenta como error y la revisión falla.)

([A35, paso 3](actividades/A35-ubicacion.md#paso-3--la-pieza-el-permiso-la-posición-y-la-distancia), [paso 4](actividades/A35-ubicacion.md#paso-4--el-detalle-pedir-el-permiso-y-la-posición) y [«Solo la ubicación aproximada»](actividades/A35-ubicacion.md#1-solo-la-ubicación-aproximada); [UD3, apartado 6](apuntes.md#6-permisos) y [apartado 8](apuntes.md#8-la-ubicación).)

**8.** De [A36](actividades/A36-aviso.md), `Aviso.kt`: `mostrarAviso` ([paso 3](actividades/A36-aviso.md#paso-3--la-pieza-el-permiso-y-la-notificación)), `AvisoWorker` y `programarAviso` ([paso 5](actividades/A36-aviso.md#paso-5--más-tarde-el-trabajo-de-workmanager)). `mostrarAviso(context: Context)` no devuelve nada; `gestor` es un `NotificationManagerCompat`; `canal`, un `NotificationChannelCompat`; `notificacion`, una `Notification`; `doWork()` devuelve un `Result`, y `programarAviso(context: Context, segundos: Long)` no devuelve nada. La pantalla llama a `programarAviso(context, 10)` al pulsar **Avisarme en 10 segundos**.

```kotlin
    val gestor = NotificationManagerCompat.from(context)
    val canal = NotificationChannelCompat.Builder("avisos", NotificationManagerCompat.IMPORTANCE_DEFAULT)
        .setName("Avisos")
        .build()
    gestor.createNotificationChannel(canal)
    val notificacion = NotificationCompat.Builder(context, "avisos")
        .setSmallIcon(R.drawable.ic_launcher_foreground)
        .setContentTitle("Recordatorio")
        .setContentText("Es hora de estirar las piernas")
        .build()
    gestor.notify(1, notificacion)
```

```kotlin
// El trabajo que Android hace en segundo plano cuando llega la hora: mostrar el aviso
class AvisoWorker(context: Context, params: WorkerParameters) : Worker(context, params) {
    override fun doWork(): Result {
        mostrarAviso(applicationContext)
        return Result.success()
    }
}

// Encarga a WorkManager el aviso dentro de unos segundos: llega aunque se cierre la app
fun programarAviso(context: Context, segundos: Long) {
    val trabajo = OneTimeWorkRequestBuilder<AvisoWorker>()
        .setInitialDelay(segundos, TimeUnit.SECONDS)
        .build()
    WorkManager.getInstance(context).enqueue(trabajo)
}
```

En una copia del proyecto terminado de A36, pulsa ▶, pulsa **Avisarme en 10 segundos** (y **Allow** si sale el diálogo) y cierra la app desde las recientes. Espera la notificación y bórrala. Vuelve a abrir la app, pulsa el botón **dos veces seguidas** y espera.

- a) ¿Llega la notificación con la app cerrada? ¿Quién ejecuta `doWork`, y por qué no se pierde el encargo al cerrar la app?
- b) Con dos pulsaciones seguidas, ¿cuántos trabajos se encargan y cuántas notificaciones quedan en la barra? ¿Qué tiene que ver el `1` de `gestor.notify(1, notificacion)`?
- c) `mostrarAviso` llama a `createNotificationChannel` cada vez. ¿Qué pasa la segunda vez? ¿Para qué sirve el canal a quien usa la app?

**Respuesta.**

- a) Sí: a los 10 segundos, más o menos, llega `Recordatorio` · `Es hora de estirar las piernas`. `enqueue` da el encargo a WorkManager, que lo guarda en Android, no en la app; cuando llega la hora, Android crea el `AvisoWorker` y ejecuta su `doWork` en segundo plano, con la app abierta o cerrada. Por eso usa `applicationContext`, y no nada de la pantalla. (Con **Force stop** desde **App info**, en cambio, Android cancela los trabajos de la app.)
- b) Se encargan dos trabajos, y los dos llaman a `mostrarAviso`, pero en la barra queda **una** notificación. El `1` es el número de la notificación: otra con el mismo número sustituye a la anterior en lugar de añadirse.
- c) La segunda vez no hace nada: si el canal `avisos` ya existe, `createNotificationChannel` lo deja como está. El canal agrupa los avisos de un tipo con un nombre que ve la persona, `Avisos`: en **App info** → **Notifications** puede silenciar ese canal sin quitar el permiso entero, y entonces el trabajo se ejecuta pero no se ve nada.

([A36, paso 3](actividades/A36-aviso.md#paso-3--la-pieza-el-permiso-y-la-notificación), [paso 5](actividades/A36-aviso.md#paso-5--más-tarde-el-trabajo-de-workmanager) y [«Silenciar el canal»](actividades/A36-aviso.md#1-silenciar-el-canal); [UD3, apartado 9](apuntes.md#9-notificaciones-y-segundo-plano).)

**9.** De [A37](actividades/A37-conectividad.md), `Conectividad.kt` y `MainActivity.kt`: parte de `recordarEstadoRed` ([paso 3](actividades/A37-conectividad.md#paso-3--la-pieza-el-estado-de-la-red)) y `comprobar`, de `SeccionBluetooth` ([paso 6](actividades/A37-conectividad.md#paso-6--el-detalle-comprobar-el-bluetooth-con-su-permiso)). `estadoRed(context: Context)` devuelve un `String` (`Conectado por Wi-Fi`, `Conectado por datos móviles`, `Conectado por otra red` o `Sin conexión`); `estado` y `nombre` son `String`; `gestor` es el `ConnectivityManager`; `avisos`, el `ConnectivityManager.NetworkCallback`; `estadoBluetooth(context: Context)` y `nombreBluetooth(context: Context)` devuelven un `String`, y `tienePermisoBluetooth(context: Context)`, un `Boolean`.

```kotlin
    var estado by remember { mutableStateOf(estadoRed(context)) }
    // DisposableEffect: se apunta a los avisos de la red al mostrarse y se borra al salir
    DisposableEffect(Unit) {
        val gestor = context.getSystemService(ConnectivityManager::class.java)
        val avisos = object : ConnectivityManager.NetworkCallback() {
            override fun onAvailable(network: Network) { estado = estadoRed(context) }
            override fun onLost(network: Network) { estado = estadoRed(context) }
            override fun onCapabilitiesChanged(network: Network, capacidades: NetworkCapabilities) {
                estado = estadoRed(context)
            }
        }
        gestor.registerDefaultNetworkCallback(avisos)
        onDispose { gestor.unregisterNetworkCallback(avisos) }
    }
    return estado
```

```kotlin
    // Lee el estado; el nombre, solo si hay permiso
    fun comprobar() {
        estado = estadoBluetooth(context)
        nombre = if (tienePermisoBluetooth(context)) nombreBluetooth(context) else "Sin permiso de Bluetooth"
    }
```

En una copia del proyecto terminado de A37, pulsa ▶ y, con la app a la vista, apaga el **Wi-Fi** en los ajustes rápidos y después activa el **modo avión**. Quita el modo avión, enciende el Wi-Fi, pulsa **Comprobar el Bluetooth** y, en el diálogo, **Don't allow**.

- a) ¿Qué dice la sección de la red en cada momento? ¿Cómo se entera la app del cambio, si nadie pulsa nada?
- b) Con el permiso denegado, ¿qué dice la sección del Bluetooth? ¿Por qué el estado se puede leer y el nombre no?
- c) Si `comprobar` llamara a `nombreBluetooth(context)` sin preguntar antes `tienePermisoBluetooth`, ¿qué pasaría con el permiso denegado, en un emulador con Bluetooth?

**Respuesta.**

- a) `Conectado por Wi-Fi`; sin Wi-Fi, a los pocos segundos, `Conectado por datos móviles`; en modo avión, `Sin conexión`. La app no pregunta cada poco: se apunta a los avisos de la red por defecto con `registerDefaultNetworkCallback`. Con cada cambio, Android llama a `onAvailable`, `onLost` u `onCapabilitiesChanged`, que vuelven a leer `estadoRed`; `estado` cambia y la sección se vuelve a dibujar. Al salir de la pantalla, `onDispose` borra la app de los avisos.
- b) `Bluetooth activado` (o `desactivado`, según esté) y, debajo, `Sin permiso de Bluetooth`; la app sigue abierta. Saber si está activado (`isEnabled`) no necesita ningún permiso en tiempo de ejecución desde Android 12; leer el nombre necesita `BLUETOOTH_CONNECT`, que es peligroso y se ha denegado. Por eso `comprobar` lee siempre el estado y el nombre solo con permiso.
- c) La app se cerraría al pulsar, con una `SecurityException` por `BLUETOOTH_CONNECT`: Android no deja leer el nombre sin el permiso. Un permiso peligroso puede denegarse, y la app tiene que comprobarlo antes de usar lo que protege.

([A37, paso 3](actividades/A37-conectividad.md#paso-3--la-pieza-el-estado-de-la-red), [paso 4](actividades/A37-conectividad.md#paso-4--el-detalle-la-red-en-la-pantalla), [paso 5](actividades/A37-conectividad.md#paso-5--la-pieza-el-estado-del-bluetooth-y-su-permiso) y [paso 6](actividades/A37-conectividad.md#paso-6--el-detalle-comprobar-el-bluetooth-con-su-permiso); [UD3, apartado 11](apuntes.md#11-el-estado-de-la-red-y-del-bluetooth).)

### valora

**10.** De la [semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore) de valora: `Valoracion`, de `Valoracion.kt`, y parte de `ValoraViewModel.kt`. `docente`, `materiales` y `clases` son `Int` (de 1 a 5; 0, sin elegir); `comentario`, un `String`, e `id`, un `Int`. `dao` es el `ValoracionDao`, con `insertar(valoracion: Valoracion)`, `suspend`, y `todas()`, que devuelve un `Flow<List<Valoracion>>`; `_uiState` es un `MutableStateFlow<ValoraUiState>`, y `ValoraUiState()` tiene `nueva = Valoracion(0, 0, 0)`.

```kotlin
// Una valoración: una nota de 1 a 5 para cada categoría (0, mientras no se ha elegido) y un comentario.
// Es también la entidad de Room: la tabla «valoraciones», una fila por valoración
@Entity(tableName = "valoraciones")
data class Valoracion(
    val docente: Int,
    val materiales: Int,
    val clases: Int,
    val comentario: String = "",
    @PrimaryKey(autoGenerate = true) val id: Int = 0 // el id lo pone la base de datos
)
```

```kotlin
    // Las valoraciones guardadas, como estado para la pantalla: cambian solas cuando cambia la tabla
    val valoraciones: StateFlow<List<Valoracion>> = dao.todas()
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())
```

```kotlin
    // Guarda la valoración nueva en una corrutina (la base de datos no se usa desde el hilo principal)
    // y deja la pantalla vacía para la siguiente persona
    fun guardar() {
        val nueva = _uiState.value.nueva
        viewModelScope.launch { dao.insertar(nueva) }
        _uiState.update { ValoraUiState() }
    }
```

En una copia recién hecha de la semana 8, borra `@PrimaryKey(autoGenerate = true) ` delante de `val id` y pulsa *Build > Make Project*. Copia la línea del error.

- a) `Valoracion` era, hasta la semana 5, solo los datos de una valoración. ¿Qué cambia al añadirle `@Entity` y el `id`? ¿Por qué el `id` va al final y con valor por defecto?
- b) ¿Qué error sale sin `@PrimaryKey`, y quién lo da?
- c) En `guardar`, la pantalla se vacía sin esperar a que termine `insertar`. ¿Cómo se entera el resumen de que hay una valoración más?

**Respuesta.**

- a) La misma clase pasa a ser también la tabla `valoraciones`: cada objeto es una fila, con una columna por propiedad, y el `id` es su clave, que pone la base de datos. Va al final y vale `0` por defecto para que lo que ya se escribía siga igual: `Valoracion(0, 0, 0)` da las tres notas por orden, y `copy(docente = …)` no tiene que saber nada del `id`.
- b) No compila:

  ```
  e: [ksp] C:/dam/pmdm/c3/valora-semana08/app/src/main/java/dam/valora/Valoracion.kt:10: An entity must have at least 1 property annotated with @PrimaryKey
  ```

  Lo da Room al compilar, con KSP: toda tabla necesita una clave primaria, que distingue una fila de otra, y sin ella no puede escribir el código de la tabla ni del DAO.
- c) Por el `Flow` de `todas()`: al insertarse la fila, la consulta emite la lista nueva, `stateIn` cambia `valoraciones` y `PantallaResumen`, que la lee con `collectAsState()`, se vuelve a dibujar con `Valoraciones` una más. El ViewModel no guarda la lista ni avisa a nadie: lo que se ve es lo que hay en la base de datos. `nueva` se lee antes porque, justo después, la pantalla se vacía para la siguiente persona.

([semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore); [UD3, apartado 2](apuntes.md#2-una-base-de-datos-en-el-móvil-room).)

**11.** De la [semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa) de valora, `Publicadas.kt`: parte de `Publicadas` y `LineaPublicada`. `recargas` es un `Int`; `evaluacion`, un `Int` (1, 2 o 3); `cargar(evaluacion: Int)` es `suspend` y devuelve un `Estado` (`Cargando`, `Error` o `Datos`); `textoEstado(estado: Estado)` devuelve un `String`, y `AlAgitar(onSacudida: () -> Unit)` es el de la A34. Las publicadas están en `valora1.json`, `valora2.json` y `valora3.json`, dentro de la URL base de `Descarga.kt`.

```kotlin
    var recargas by rememberSaveable { mutableIntStateOf(0) }
    AlAgitar(onSacudida = { recargas++ })
```

```kotlin
            for (n in 1..3) {
                LineaPublicada(evaluacion = n, recargas = recargas)
            }
```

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

En una copia recién hecha de la semana 9, cambia en `LineaPublicada` `LaunchedEffect(recargas)` por `LaunchedEffect(Unit)`. Pulsa ▶, abre **Resumen**, espera a que carguen las publicadas y pulsa **Recargar**.

- a) ¿Qué dicen las tres líneas al abrir el resumen y después de pulsar **Recargar**? ¿Por qué?
- b) Con el código de la semana, ¿por qué la 3ª evaluación dice `error (código 404)`? ¿Se cierra la app?
- c) ¿Qué hace la sacudida, y por qué basta con `recargas++` para que se descarguen las tres?

**Respuesta.**

- a) Al abrir, igual que con el código de la semana: `1ª evaluación: 13 valoraciones, media 3.8`, `2ª evaluación: 13 valoraciones, media 4.4` y `3ª evaluación: error (código 404)`. Al pulsar **Recargar**, las tres pasan a `cargando…` y **se quedan así**. `remember(recargas)` sigue dependiendo de `recargas`: al cambiar, el estado vuelve a empezar en `Cargando`. Pero `LaunchedEffect(Unit)` ya no depende de nada que cambie: su corrutina se lanzó una vez, al mostrarse, y no se vuelve a lanzar, así que nadie descarga ni cambia el estado.
- b) `valora3.json` no está publicado: el servidor responde con el código 404, Retrofit lanza `HttpException` y `cargar` lo convierte en `Estado.Error("código 404")`, que `textoEstado` escribe como `error (código 404)`. La app no se cierra: el error es un estado más, como en la A33.
- c) Mientras se ve el resumen, `AlAgitar` escucha el acelerómetro y, con cada sacudida, sube `recargas`, igual que el botón **Recargar**. Cada `LineaPublicada` recibe `recargas`, y su `remember` y su `LaunchedEffect` dependen de él: al cambiar, el estado vuelve a `Cargando` y se lanza otra descarga. `Publicadas` no descarga nada: solo dice cuándo recargar.

([semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa); [A33, «Hazlo tú»](actividades/A33-descarga.md#hazlo-tú); [UD3, apartado 4](apuntes.md#4-lo-que-tarda-asincronía), [apartado 5](apuntes.md#5-datos-de-internet-http-y-json) y [apartado 7](apuntes.md#7-sensores).)

**12.** De la [semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa) de valora: `ValoraUiState` y `cambiarEnCentro`, de `ValoraViewModel.kt`; parte de `medir`, de `ComprobarCentro` (`PantallaCentro.kt`); la línea de **Guardar**, de `PantallaValorar`, y el principio de `MapaOsm`, de `Mapa.kt`. `enCentro` es un `Boolean`; `onComprobado`, una `(Boolean) -> Unit`, que `PantallaCentro` conecta con `viewModel::cambiarEnCentro`; `posicion` es la `Location` recibida; `kmAlCentro(latitud: Double, longitud: Double)` devuelve un `Float`, y `completa(valoracion: Valoracion)`, un `Boolean`. `MapaOsm(latitud: Double, longitud: Double, modifier: Modifier)` es el mapa de la A35, y `PantallaCentro` lo coloca debajo del botón **Comprobar la ubicación**, con `Modifier.fillMaxSize()`.

```kotlin
// El estado de la pantalla de valorar: la valoración que se está haciendo y si se está en el centro
data class ValoraUiState(
    val nueva: Valoracion = Valoracion(0, 0, 0),
    val enCentro: Boolean = false
)

// … dentro de ValoraViewModel:

    fun cambiarEnCentro(enCentro: Boolean) {
        _uiState.update { it.copy(enCentro = enCentro) }
    }
```

```kotlin
                val km = kmAlCentro(posicion.latitude, posicion.longitude)
                val distancia = String.format(Locale.ROOT, "%.1f", km)
                texto = if (km <= 1) "Estás en el centro: ya puedes guardar" else "Estás a $distancia km del centro"
                onComprobado(km <= 1)
```

```kotlin
            BotonGuardar(activo = completa(uiState.nueva) && uiState.enCentro, onGuardar = {
```

```kotlin
    AndroidView(
        // clipToBounds: el mapa no se dibuja fuera de su sitio, encima de lo que hay arriba
        modifier = modifier.clipToBounds(),
```

En una copia recién hecha de la semana 9, cambia `modifier = modifier.clipToBounds(),` por `modifier = modifier,`. Pulsa ▶, abre **Centro** y arrastra el mapa hacia abajo con el ratón.

- a) ¿Por qué `enCentro` está en `ValoraUiState`, en el ViewModel, y no en un `rememberSaveable` de `ComprobarCentro`?
- b) ¿Qué se hace con la posición recibida? ¿Por qué no se guarda en ningún sitio?
- c) ¿Qué pasa en **Centro** sin `clipToBounds()`, y por qué?

**Respuesta.**

- a) Lo decide una pantalla, **Centro**, y lo usa otra, la de valorar, para activar **Guardar**. Un `rememberSaveable` de `ComprobarCentro` desaparecería al volver atrás y la otra pantalla no lo vería. En `ValoraUiState`, del ViewModel que comparten las tres pantallas, lo escribe `cambiarEnCentro` y lo lee `PantallaValorar`. `ComprobarCentro` no sabe dónde acaba: solo avisa con `onComprobado`.
- b) Solo se usa para calcular la distancia al centro, y de ella sale un sí o un no, `km <= 1`, que es lo único que llega al ViewModel. La posición es un dato personal y las valoraciones son anónimas: no hace falta guardarla ni enviarla para saber si se está en el centro (minimización de datos).
- c) El mapa se dibuja también fuera de su sitio y tapa lo que tiene encima: el botón **Comprobar la ubicación** y su texto quedan debajo de las teselas. La vista de osmdroid es una vista de Android, no un composable, y dibuja más allá de sus bordes; `clipToBounds()` recorta lo que dibuja a su hueco en la pantalla.

([semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa); [A35, paso 5](actividades/A35-ubicacion.md#paso-5--la-pieza-el-mapa-con-osmdroid); [UD3, apartado 8](apuntes.md#8-la-ubicación) y [apartado 10](apuntes.md#10-mapas-de-openstreetmap-con-osmdroid).)

**13.** De la [semana 10](../proyectos/valora/guia.md#semana-10--el-recordatorio-y-el-aviso-sin-conexión) de valora, `Publicadas.kt`: parte de `Publicadas`. `context` es el `Context`; `recargas`, un `Int`; `aviso`, un `String`; `estadoRed(context: Context)` devuelve un `String`, el de la A37 (`Sin conexión`, si no hay red), y `recargar()` es una función local que no recibe ni devuelve nada.

```kotlin
    // Recarga solo si hay red
    fun recargar() {
        if (estadoRed(context) == "Sin conexión") {
            aviso = "Sin conexión: no se ha recargado"
        } else {
            aviso = ""
            recargas++
        }
    }

    AlAgitar(onSacudida = { recargar() })
```

```kotlin
                TextButton(onClick = { recargar() }) { Text("Recargar") }
```

En una copia recién hecha de la semana 10, cambia `AlAgitar(onSacudida = { recargar() })` por `AlAgitar(onSacudida = { recargas++ })`. Pulsa ▶, abre **Resumen** y espera a que carguen las publicadas. Activa el **modo avión**, agita el móvil virtual con la línea de `adb` y, después, pulsa **Recargar**.

- a) ¿Qué dicen las tres líneas y el aviso después de agitar, y después de pulsar **Recargar**? ¿Por qué no hacen lo mismo?
- b) ¿Por qué `recargar` es una función local de `Publicadas`, y no una función suelta en el archivo?
- c) Con el código de la semana, sin conexión, ¿qué se ve en las líneas al pulsar **Recargar**? ¿Qué ventaja tiene preguntar antes de descargar?

**Respuesta.**

- a) Al agitar, la sacudida sube `recargas` sin preguntar por la red: las tres líneas pasan por `cargando…` y terminan en `error (sin conexión)`, y no sale ningún aviso. Al pulsar **Recargar**, `recargar()` pregunta antes: sin red, no sube `recargas`, las líneas se quedan como estaban (con el error de la sacudida) y debajo sale `Sin conexión: no se ha recargado`. Con el cambio, el botón y la sacudida ya no hacen lo mismo: solo el botón pasa por `recargar()`.
- b) Cambia el estado de `Publicadas` (`aviso` y `recargas`) y usa su `context`; como función local, los ve directamente. Y es la única forma de recargar: el botón y `AlAgitar` la llaman, y la regla «solo con red» está en un solo sitio.
- c) Las líneas no cambian: siguen con las valoraciones que se descargaron antes, y debajo sale el aviso. Preguntando antes no se pierden los datos que había por una descarga que va a fallar: se dice que no se ha recargado y se conserva lo último bueno.

([semana 10](../proyectos/valora/guia.md#semana-10--el-recordatorio-y-el-aviso-sin-conexión); [A37, paso 3](actividades/A37-conectividad.md#paso-3--la-pieza-el-estado-de-la-red); [UD3, apartado 11](apuntes.md#11-el-estado-de-la-red-y-del-bluetooth).)

## Cuestiones sobre los apuntes

Estas preguntas aplican los [apuntes de la UD3](apuntes.md) a lo hecho en las actividades y en valora.

**14.** Con los [apartados 1](apuntes.md#1-lo-que-se-guarda-en-el-móvil), [2](apuntes.md#2-una-base-de-datos-en-el-móvil-room) y [3](apuntes.md#3-preferencias-datastore) de los apuntes y la [semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore) de valora: `Ajustes.kt` y el DAO, de `ValoraBd.kt`. `leerPeso(context: Context, clave: String)` devuelve un `Flow<Int>`; `guardarPeso(context: Context, clave: String, peso: Int)` es `suspend`; la clave es `"docente"`, `"materiales"` o `"clases"`. En la [semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa), `enCentro`, un `Boolean`, está en el `ValoraUiState` del ViewModel.

```kotlin
// El peso de una categoría («docente», «materiales» o «clases»), como Flow: avisa cada vez que cambia.
// 1 si todavía no hay ninguno
fun leerPeso(context: Context, clave: String): Flow<Int> =
    context.ajustes.data.map { it[intPreferencesKey(clave)] ?: 1 }

// Guarda el peso de una categoría
suspend fun guardarPeso(context: Context, clave: String, peso: Int) {
    context.ajustes.edit { it[intPreferencesKey(clave)] = peso }
}
```

```kotlin
@Dao
interface ValoracionDao {
    @Insert
    suspend fun insertar(valoracion: Valoracion)

    // Un Flow: avisa con la lista nueva cada vez que cambia la tabla
    @Query("SELECT * FROM valoraciones ORDER BY id")
    fun todas(): Flow<List<Valoracion>>
}
```

- a) ¿Por qué las valoraciones van en Room y los pesos en DataStore? Di qué tiene cada uno que lo hace adecuado.
- b) En valora, con dos valoraciones guardadas, el peso de Docente en 3 y la ubicación comprobada en **Centro**, se cierra la app desde las recientes y se vuelve a abrir. ¿Qué sigue y qué no? ¿Por qué?
- c) ¿Y si se desinstala la app y se vuelve a instalar?

**Respuesta.**

- a) Las valoraciones son muchos registros con la misma forma (tres notas y un comentario), que se añaden y se leen todos: una tabla de una base de datos, con Room. Los pesos son tres valores sueltos, cada uno con su clave: preferencias, con DataStore, que no tiene tablas ni consultas, solo pares de clave y valor.
- b) Siguen las dos valoraciones (en `valora.db`) y el peso de Docente en 3 (en el archivo de preferencias `ajustes`): están en el almacenamiento del móvil. **No** sigue que se está en el centro: `enCentro` está en el ViewModel, en la memoria de la app, y al cerrarla se pierde; **Guardar** vuelve a estar desactivado hasta comprobarlo otra vez.
- c) No queda nada: la base de datos y las preferencias están en la carpeta privada de la app, y Android la borra al desinstalarla. Al abrirla, no hay valoraciones y los tres pesos vuelven a 1, el valor por defecto de `leerPeso`.

([semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore) y [semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa); [A31, «Desinstalar la app»](actividades/A31-almacen.md#2-desinstalar-la-app); [UD3, apartado 1](apuntes.md#1-lo-que-se-guarda-en-el-móvil), [apartado 2](apuntes.md#2-una-base-de-datos-en-el-móvil-room) y [apartado 3](apuntes.md#3-preferencias-datastore).)

**15.** Con el [apartado 4](apuntes.md#4-lo-que-tarda-asincronía) y el [apartado 9](apuntes.md#9-notificaciones-y-segundo-plano) de los apuntes: tres trozos de valora, de `guardar` en `ValoraViewModel.kt` ([semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore)), de `cambiarPeso` en `PantallaResumen.kt` (semana 8) y de `LineaPublicada` en `Publicadas.kt` ([semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa)), y uno de `BotonRecordatorio.kt` ([semana 10](../proyectos/valora/guia.md#semana-10--el-recordatorio-y-el-aviso-sin-conexión)). `nueva` es una `Valoracion`; `alcance`, el `CoroutineScope` de `rememberCoroutineScope()`; `clave` y `peso`, un `String` y un `Int`; `recargas` y `evaluacion`, dos `Int`; `estado`, un `Estado`, y `programarAviso(context: Context, segundos: Long)` encarga el aviso a WorkManager.

```kotlin
        viewModelScope.launch { dao.insertar(nueva) }
```

```kotlin
        alcance.launch { guardarPeso(context, clave, peso) }
```

```kotlin
    LaunchedEffect(recargas) {
        estado = cargar(evaluacion)
    }
```

```kotlin
        programarAviso(context, 10)
```

- a) Los tres primeros empiezan una corrutina. ¿Por qué hace falta en los tres? ¿Qué inicia cada uno y cuándo se cancela?
- b) ¿Por qué el recordatorio se encarga a WorkManager, y no se espera 10 segundos dentro de una corrutina y después se muestra la notificación?
- c) ¿Qué es el hilo principal, y qué pasaría con la app si esperara en él a la base de datos o a la red?

**Respuesta.**

- a) Guardar en la base de datos, guardar en DataStore y descargar **tardan**, y sus funciones son `suspend`: solo se llaman desde una corrutina, que espera sin bloquear la pantalla. `viewModelScope.launch` la une al ViewModel: se empieza al guardar y se cancela si el ViewModel desaparece. `alcance.launch`, con `rememberCoroutineScope()`, la une a la pantalla del resumen: se empieza al pulsar **−** o **+** y se cancela al quitar la pantalla. `LaunchedEffect(recargas)` la empieza al mostrarse la línea y otra vez cada vez que cambia `recargas`, y la cancela al quitarse la línea o al cambiar la clave.
- b) Una corrutina se cancela al cerrarse la pantalla o la app, y el recordatorio tiene que llegar aunque la app se cierre a los dos segundos. WorkManager guarda el encargo en Android, que ejecuta el trabajo cuando toca, en segundo plano, sin que la app esté abierta. Es lo que dice la tabla del apartado 9: la corrutina, para lo que tarda mientras se usa la pantalla; WorkManager, para lo que tiene que hacerse aunque sea más tarde.
- c) Es el hilo que dibuja la pantalla y atiende los toques. Si esperara a la base de datos o a la red, la app se congelaría y, a los pocos segundos, Android mostraría «La aplicación no responde» (ANR). Por eso Room no deja usar la base de datos desde él (*Cannot access database on the main thread*), y Android no deja usar la red (`NetworkOnMainThreadException`).

([semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore), [semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa) y [semana 10](../proyectos/valora/guia.md#semana-10--el-recordatorio-y-el-aviso-sin-conexión); [A36, paso 5](actividades/A36-aviso.md#paso-5--más-tarde-el-trabajo-de-workmanager); [UD3, apartado 4](apuntes.md#4-lo-que-tarda-asincronía) y [apartado 9](apuntes.md#9-notificaciones-y-segundo-plano).)

**16.** Con el [apartado 6 de los apuntes](apuntes.md#6-permisos), sobre los permisos, y las semanas [9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa) y [10](../proyectos/valora/guia.md#semana-10--el-recordatorio-y-el-aviso-sin-conexión) de valora: los permisos del manifiesto de valora al terminar la semana 10, y el lanzador de `BotonRecordatorio.kt`. `concedido` es un `Boolean`; `avisar()` es la función local que encarga el aviso, y `texto`, un `String`.

```xml
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
    <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
```

```kotlin
    // El lanzador muestra el diálogo del permiso de notificaciones y recibe la respuesta
    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { concedido ->
        if (concedido) avisar() else texto = "Sin permiso de notificaciones"
    }
```

- a) ¿Cuáles de los cinco permisos son normales y cuáles peligrosos? ¿Qué diferencia hay para la app y para la persona que la usa?
- b) ¿Dónde se pide en valora cada permiso peligroso, y qué hace valora si se deniega?
- c) ¿Por qué aquí se usa `RequestPermission()` y en `ComprobarCentro`, `RequestMultiplePermissions()`? ¿Qué llega a la función del lanzador en cada caso?

**Respuesta.**

- a) Normales: `INTERNET` y `ACCESS_NETWORK_STATE`. Peligrosos: `ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION` y `POST_NOTIFICATIONS` (este, desde Android 13). Todos se declaran en el manifiesto; los normales se conceden solos al instalar, y los peligrosos, además, se piden mientras se usa la app, con el diálogo del sistema, y la persona puede concederlos, concederlos solo esa vez o denegarlos.
- b) Los de ubicación, en **Centro**, al pulsar **Comprobar la ubicación**; si se deniegan, dice «Sin permiso de ubicación no se puede valorar», avisa con `onComprobado(false)` y **Guardar** sigue desactivado. El de notificaciones, al pulsar **Recordármelo en 10 segundos**; si se deniega, dice «Sin permiso de notificaciones» y no se encarga el aviso. En los dos casos la app sigue funcionando: un permiso peligroso puede denegarse, y la app tiene que funcionar también así. Antes de pedirlo, se comprueba si ya se tiene (`tienePermisoUbicacion`, `puedeAvisar`), para no mostrar el diálogo otra vez.
- c) El recordatorio pide **un** permiso, y la respuesta es un `Boolean`, `concedido`. La ubicación pide **dos a la vez**, la precisa y la aproximada, y la respuesta es un mapa con cada permiso y si se concedió; basta con que se conceda uno (`respuesta.values.any { it }`).

([semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa) y [semana 10](../proyectos/valora/guia.md#semana-10--el-recordatorio-y-el-aviso-sin-conexión); [A35, paso 4](actividades/A35-ubicacion.md#paso-4--el-detalle-pedir-el-permiso-y-la-posición) y [A36, paso 4](actividades/A36-aviso.md#paso-4--el-detalle-pedir-el-permiso-y-avisar-al-momento); [UD3, apartado 6](apuntes.md#6-permisos).)
