# PMDM · A35 · `ubicacion`

**Para descargar:** el [proyecto terminado](A35-ubicacion.zip), la carpeta `ubicacion`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`ubicacion`** tiene un botón, **¿Dónde estoy?**. Al pulsarlo, pide permiso para usar la ubicación, busca la posición del móvil y dice a qué distancia está un punto fijo, la **plaza del Obradoiro**, en Santiago de Compostela: `A 487.2 km de la plaza del Obradoiro`. Debajo, un **mapa de OpenStreetMap** con un marcador en la posición.

Hay dos conceptos, uno detrás de otro:

- **la ubicación con su permiso**: la ubicación es un dato personal, y su permiso es **peligroso**: se declara en el manifiesto y, además, se pide a la persona mientras usa la app. Si lo deniega, la app lo dice y sigue ([apartados 6](../apuntes.md#6-permisos) y [8](../apuntes.md#8-la-ubicación));
- **el mapa**: **osmdroid**, una biblioteca libre que dibuja los mapas de OpenStreetMap, sin clave ni cuenta. Es una vista de Android, no un composable: entra en Compose con `AndroidView` ([apartado 10](../apuntes.md#10-mapas-de-openstreetmap-con-osmdroid)).

Las piezas están en sus propios archivos: `Ubicacion.kt` (el punto fijo, el permiso, la posición y la distancia) y `Mapa.kt` (el mapa). La pantalla solo las usa.

Se da por hecho lo visto en [`descarga`](A33-descarga.md). El proyecto terminado está hecho con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, play-services-location 21.2.0, osmdroid 6.1.20
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al pulsar **¿Dónde estoy?** pasa esto, siempre en este orden:

1. **¿Hay permiso?** Si ya se concedió antes, se sigue en el paso 3.
2. **Si no, se pide:** sale el diálogo del sistema. Si la persona lo deniega, la pantalla dice `Sin permiso de ubicación` y ahí termina.
3. **Se pide la posición** al proveedor de ubicación combinada; mientras llega, `Buscando…`.
4. **Llega la posición** y se calcula la distancia hasta la plaza. La pantalla se vuelve a dibujar con la distancia y con el mapa, centrado en la posición y con su marcador.

```
¿Dónde estoy? ──► ¿permiso? ──no──► diálogo ──denegado──► Sin permiso de ubicación
                     │                 │
                     sí             concedido
                     └────────┬────────┘
                              ▼
               pedir la posición (Buscando…) ──► distancia y mapa con el marcador
```

La posición no se guarda ni se envía: se usa para calcular la distancia y dibujar el mapa, y nada más (**minimización de datos**, [apartado 8](../apuntes.md#8-la-ubicación)).

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto** de la pantalla; después, la **pieza** de la ubicación y el **detalle** de pedir el permiso y la posición; al final, la **pieza** del mapa y el **detalle** de ponerla en la pantalla.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `ubicacion` y sus permisos

**Qué se consigue.** El proyecto `ubicacion`, con los permisos de ubicación y de Internet en el manifiesto.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). El tema se llama `UbicacionTheme`.
- Se declaran los dos permisos de ubicación: `ACCESS_FINE_LOCATION` (precisa) y `ACCESS_COARSE_LOCATION` (aproximada). Desde Android 12, la persona elige en el diálogo cuál da ([apartado 8](../apuntes.md#8-la-ubicación)).
- `INTERNET` es para el mapa, que descarga los dibujos de OpenStreetMap. Es un permiso normal: no se pide ([apartado 6](../apuntes.md#6-permisos)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `ubicacion`, Package name `dam.ubicacion`, Save location `C:\dam\pmdm\ubicacion`.
2. En `app/src/main/AndroidManifest.xml`, debajo de la primera etiqueta, `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
       <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
       <uses-permission android:name="android.permission.INTERNET" />
   ```

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**, y las tres líneas están en el manifiesto, fuera de `<application>`.

---

## Paso 2 · El esqueleto: el botón y el texto

**Qué se consigue.** La pantalla con el botón **¿Dónde estoy?** y el texto que dirá el resultado.

**Lo que hay que saber.**

- `PantallaUbicacion` se lee de arriba abajo: el botón y el texto. El mapa se añade en el paso 6.
- `buscar` es una función **local**, dentro de la pantalla: puede cambiar `texto`. De momento solo escribe `Buscando…` ([apartado 8](../apuntes.md#8-la-ubicación)).

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.ubicacion`), por el del desplegable, y añade los `import` con **Alt + Intro**.

<details>
<summary><code>app/src/main/java/dam/ubicacion/MainActivity.kt</code></summary>

```kotlin
// ubicacion: dónde estás, en un mapa, y a qué distancia está la plaza del Obradoiro
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            UbicacionTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaUbicacion(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla, de arriba abajo: el botón y el texto
@Composable
fun PantallaUbicacion(modifier: Modifier = Modifier) {
    var texto by rememberSaveable { mutableStateOf("") }

    // provisional: el paso 4 pide el permiso y la posición
    fun buscar() {
        texto = "Buscando…"
    }

    Column(modifier = modifier.padding(16.dp)) {
        Button(onClick = { buscar() }) {
            Text("¿Dónde estoy?")
        }
        Text(texto)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var texto by rememberSaveable { mutableStateOf("") }` | El texto del resultado; empieza vacío |
| `fun buscar()` | Lo que hace el botón; de momento, solo `Buscando…` |

2. Pulsa ▶ y pulsa el botón.

**Comprueba que…** al pulsar **¿Dónde estoy?**, debajo sale `Buscando…`.

---

## Paso 3 · La pieza: el permiso, la posición y la distancia

**Qué se consigue.** `Ubicacion.kt`: el punto fijo, los permisos, cómo saber si ya se tienen, cómo pedir la posición y cómo calcular la distancia.

**Lo que hay que saber.**

- **`PERMISOS_UBICACION`** son los dos permisos que se piden juntos. **`tienePermisoUbicacion`** pregunta con `ContextCompat.checkSelfPermission` si ya se tiene la aproximada, que basta para una distancia ([apartado 6](../apuntes.md#6-permisos)).
- **`pedirPosicion`** pide la posición actual al **proveedor de ubicación combinada** (*Fused Location Provider*), que mezcla GPS, antenas y Wi-Fi. La respuesta llega **más tarde**, a `addOnSuccessListener`, y se entrega a `alRecibir`; si falla, `alRecibir(null)` ([apartado 8](../apuntes.md#8-la-ubicación)).
- `@SuppressLint("MissingPermission")` calla el aviso de Android Studio de que hace falta permiso: la pantalla lo comprueba antes de llamar.
- **`kmALaPlaza`** calcula la distancia en metros con `Location.distanceBetween` y la pasa a kilómetros.
- **La biblioteca.** El proveedor de ubicación combinada está en *play-services-location*, de Google Play Services. Se añade con el asistente *Project Structure*, que la escribe en `gradle/libs.versions.toml` (el catálogo de versiones) y en `app/build.gradle.kts`.

**Qué hay que hacer.**

1. Abre *File > Project Structure… > Dependencies*, elige el módulo **app** y, en *Declared Dependencies*, pulsa **+** > **Library Dependency**. Escribe `com.google.android.gms:play-services-location`, pulsa **Search**, elige la versión **21.2.0** y pulsa **OK**. Pulsa **OK** en *Project Structure*.
2. Crea en `dam.ubicacion` el archivo `Ubicacion` (*New > Kotlin Class/File* → **File**). Debajo de la línea `package`, pega el contenido del desplegable y añade los `import`. Si `Manifest` ofrece varias, elige `android.Manifest`; si `Location`, `android.location.Location`.

<details>
<summary><code>app/src/main/java/dam/ubicacion/Ubicacion.kt</code></summary>

```kotlin
// El punto fijo: la plaza del Obradoiro, en Santiago de Compostela
const val PLAZA_LATITUD = 42.8806
const val PLAZA_LONGITUD = -8.5446

// Los dos permisos de ubicación: la persona elige si da la precisa o solo la aproximada
val PERMISOS_UBICACION = arrayOf(
    Manifest.permission.ACCESS_FINE_LOCATION,
    Manifest.permission.ACCESS_COARSE_LOCATION
)

// ¿Hay permiso de ubicación? Basta con la aproximada
fun tienePermisoUbicacion(context: Context): Boolean = ContextCompat.checkSelfPermission(
    context, Manifest.permission.ACCESS_COARSE_LOCATION
) == PackageManager.PERMISSION_GRANTED

// Distancia en kilómetros desde un punto hasta la plaza
fun kmALaPlaza(latitud: Double, longitud: Double): Float {
    val resultado = FloatArray(1)
    Location.distanceBetween(latitud, longitud, PLAZA_LATITUD, PLAZA_LONGITUD, resultado)
    return resultado[0] / 1000
}

// Pide la posición actual y avisa con ella (null si no se sabe). Hace falta el permiso: @SuppressLint
@SuppressLint("MissingPermission")
fun pedirPosicion(context: Context, alRecibir: (Location?) -> Unit) {
    LocationServices.getFusedLocationProviderClient(context)
        .getCurrentLocation(Priority.PRIORITY_HIGH_ACCURACY, null)
        .addOnSuccessListener { alRecibir(it) }
        .addOnFailureListener { alRecibir(null) }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `const val PLAZA_LATITUD = 42.8806` | Las coordenadas del punto fijo |
| `ContextCompat.checkSelfPermission(…) == PackageManager.PERMISSION_GRANTED` | ¿Ya hay permiso? |
| `Location.distanceBetween(…, resultado)` | La distancia en metros, en `resultado[0]` |
| `getCurrentLocation(Priority.PRIORITY_HIGH_ACCURACY, null)` | Pide la posición actual, lo más precisa posible |
| `.addOnSuccessListener { alRecibir(it) }` | Cuando llega, se la da a quien la pidió |

**Comprueba que…** en `app/build.gradle.kts` hay una línea nueva en `dependencies` con `play.services.location`, y *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 4 · El detalle: pedir el permiso y la posición

**Qué se consigue.** El botón pide el permiso, si hace falta, y la pantalla dice a qué distancia está la plaza.

**Lo que hay que saber.**

- **El lanzador:** `rememberLauncherForActivityResult` se registra al dibujar la pantalla; `pedirPermiso.launch(PERMISOS_UBICACION)` muestra el diálogo, y la respuesta llega a su función: un mapa con cada permiso y si se concedió. Basta con que se conceda uno (`respuesta.values.any { it }`) ([apartado 6](../apuntes.md#6-permisos)).
- Al pulsar, si ya hay permiso, se busca directamente; si no, se pide, y se busca solo si se concede. Si se deniega, la app lo dice y sigue funcionando.
- `buscar` escribe `Buscando…`, pide la posición y, cuando llega, escribe la distancia con `textoDistancia`, que da un decimal y un punto (`Locale.ROOT`).

**Qué hay que hacer.**

1. En `MainActivity.kt`, sustituye `PantallaUbicacion` por la del primer desplegable y añade, debajo, `textoDistancia`, la del segundo. Añade los `import`; si `Location` ofrece varias, elige `android.location.Location`.

<details>
<summary><code>PantallaUbicacion</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla, de arriba abajo: el botón y el texto
@Composable
fun PantallaUbicacion(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var texto by rememberSaveable { mutableStateOf("") }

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

    Column(modifier = modifier.padding(16.dp)) {
        Button(onClick = {
            if (tienePermisoUbicacion(context)) buscar() else pedirPermiso.launch(PERMISOS_UBICACION)
        }) {
            Text("¿Dónde estoy?")
        }
        Text(texto)
    }
}
```

</details>

<details>
<summary><code>textoDistancia</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// «A 487.2 km de la plaza del Obradoiro», con un decimal y con punto
fun textoDistancia(posicion: Location): String {
    val km = kmALaPlaza(posicion.latitude, posicion.longitude)
    return "A ${String.format(Locale.ROOT, "%.1f", km)} km de la plaza del Obradoiro"
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `rememberLauncherForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { respuesta -> … }` | El lanzador del diálogo y qué hacer con la respuesta |
| `if (tienePermisoUbicacion(context)) buscar() else pedirPermiso.launch(PERMISOS_UBICACION)` | Con permiso, busca; sin él, lo pide |
| `pedirPosicion(context) { recibida -> … }` | Pide la posición; lo de dentro se ejecuta cuando llega |
| `String.format(Locale.ROOT, "%.1f", km)` | La distancia con un decimal y con punto |

2. Pulsa ▶. En el emulador, abre *Extended controls* (los tres puntos de su barra) → **Location**, escribe `Puerta del Sol, Madrid` en el buscador, elige el resultado y pulsa **Set location**.
3. Pulsa **¿Dónde estoy?** y, en el diálogo, **While using the app**.
4. En **Location**, busca `Praza do Obradoiro, Santiago de Compostela`, pulsa **Set location** y pulsa otra vez el botón.
5. Mantén pulsado el icono de la app → **App info** → **Permissions** → **Location** → **Don't allow**. Vuelve a la app y pulsa el botón; en el diálogo, **Don't allow**.

**Comprueba que…**

- la primera vez sale el diálogo; al concederlo, desde la Puerta del Sol, `A 487.2 km de la plaza del Obradoiro` (unas décimas arriba o abajo, según el punto exacto);
- desde la plaza, `A 0.0 km de la plaza del Obradoiro`, y ya no sale el diálogo: el permiso se concedió antes;
- al denegar el permiso, `Sin permiso de ubicación`, y la app sigue abierta.

**Si falla…** Si se queda en `Buscando…` o dice `No se sabe dónde estás`, la ubicación del emulador está desactivada: desliza desde arriba y activa **Location**.

---

## Paso 5 · La pieza: el mapa con osmdroid

**Qué se consigue.** `Mapa.kt`: un composable, `MapaOsm`, que dibuja un mapa de OpenStreetMap centrado en una posición, con un marcador.

**Lo que hay que saber.**

- **osmdroid** da el mapa como una **vista** de Android, `MapView`, no como un composable. **`AndroidView`** la mete en Compose: `factory` la crea una vez; `update` se ejecuta al crearla y cada vez que cambian los datos que usa (aquí, la latitud y la longitud); `onRelease`, al quitarla de la pantalla ([apartado 10](../apuntes.md#10-mapas-de-openstreetmap-con-osmdroid)).
- **El *user agent*.** Los servidores de OpenStreetMap piden que cada app se identifique al descargar los dibujos del mapa; si no, pueden bloquearla. osmdroid lo hace con `Configuration.getInstance().userAgentValue`, antes de crear el mapa: aquí, el nombre del paquete de la app.
- **`Modifier.clipToBounds()`** recorta el mapa a su sitio en la pantalla. La vista de osmdroid dibuja las teselas también fuera de sus bordes, y sin el recorte el mapa se sale y tapa lo que tiene encima, como el botón.
- `controller.setZoom(15.0)` acerca el mapa al nivel de un barrio; `setMultiTouchControls(true)` deja acercar y alejar con dos dedos.
- **El marcador** es un `Marker`, con su posición y su título, que se añade a las capas del mapa (`overlays`). En `update` se quitan las capas anteriores y se pone el marcador nuevo, y `controller.setCenter` centra el mapa en él.
- **La biblioteca.** osmdroid es *osmdroid-android*, que se añade con el asistente *Project Structure*, como la de la ubicación. No necesita clave ni cuenta.

**Qué hay que hacer.**

1. Abre *File > Project Structure… > Dependencies*, elige el módulo **app** y, en *Declared Dependencies*, pulsa **+** > **Library Dependency**. Escribe `org.osmdroid:osmdroid-android`, pulsa **Search**, elige la versión **6.1.20** y pulsa **OK**. Pulsa **OK** en *Project Structure*.
2. Crea en `dam.ubicacion` el archivo `Mapa`. Debajo de la línea `package`, pega el contenido del desplegable y añade los `import`. Si `Configuration` ofrece varias, elige `org.osmdroid.config.Configuration`; si `Marker`, `org.osmdroid.views.overlay.Marker`.

<details>
<summary><code>app/src/main/java/dam/ubicacion/Mapa.kt</code></summary>

```kotlin
// Un mapa de OpenStreetMap centrado en la posición, con un marcador en ella
@Composable
fun MapaOsm(latitud: Double, longitud: Double, modifier: Modifier = Modifier) {
    AndroidView(
        // clipToBounds: el mapa se dibuja solo dentro de su sitio; sin él, tapa lo que tiene encima
        modifier = modifier.clipToBounds(),
        // factory: crea la vista del mapa una vez
        factory = { context ->
            // OpenStreetMap pide que cada app se identifique al descargar los mapas
            Configuration.getInstance().userAgentValue = context.packageName
            MapView(context).apply {
                setMultiTouchControls(true) // acercar y alejar con dos dedos
                controller.setZoom(15.0)
            }
        },
        // update: cada vez que cambia la posición, mueve el mapa y el marcador
        update = { mapa ->
            val punto = GeoPoint(latitud, longitud)
            val marcador = Marker(mapa)
            marcador.position = punto
            marcador.title = "Estás aquí"
            mapa.overlays.clear()
            mapa.overlays.add(marcador)
            mapa.controller.setCenter(punto)
        },
        // onRelease: al quitar el mapa de la pantalla, se liberan sus recursos
        onRelease = { mapa -> mapa.onDetach() }
    )
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `AndroidView(factory = …, update = …, onRelease = …)` | Una vista de Android dentro de Compose |
| `modifier = modifier.clipToBounds()` | El mapa no se sale de su sitio ni tapa el botón |
| `Configuration.getInstance().userAgentValue = context.packageName` | La app se identifica ante OpenStreetMap |
| `MapView(context)` | El mapa de osmdroid |
| `Marker(mapa)`, con `position` y `title` | El marcador, en la posición |
| `mapa.overlays.clear()` y `mapa.overlays.add(marcador)` | Quita el marcador anterior y pone el nuevo |
| `mapa.controller.setCenter(punto)` | Centra el mapa en la posición |

**Comprueba que…** en `app/build.gradle.kts` hay una línea nueva en `dependencies` con `osmdroid.android`, y *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · El detalle: el mapa en la pantalla

**Qué se consigue.** Al saber la posición, sale el mapa debajo del texto, con el marcador.

**Lo que hay que saber.**

- La pantalla guarda la posición recibida en un estado más, `posicion`, que empieza en `null`. `Location` se puede guardar en `rememberSaveable`: al girar el móvil, el mapa sigue ([apartado 10](../apuntes.md#10-mapas-de-openstreetmap-con-osmdroid)).
- `posicion?.let { MapaOsm(…) }` dibuja el mapa solo si hay posición; con `Modifier.fillMaxSize()`, ocupa el resto de la pantalla.
- El botón, el lanzador y `textoDistancia` no cambian.

**Qué hay que hacer.**

1. En `MainActivity.kt`, sustituye `PantallaUbicacion` por la del desplegable.

<details>
<summary><code>PantallaUbicacion</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla, de arriba abajo: el botón, el texto y, cuando se sabe la posición, el mapa
@Composable
fun PantallaUbicacion(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var texto by rememberSaveable { mutableStateOf("") }
    var posicion by rememberSaveable { mutableStateOf<Location?>(null) }

    // Con el permiso concedido: se pide la posición y se dice a qué distancia está la plaza
    fun buscar() {
        texto = "Buscando…"
        pedirPosicion(context) { recibida ->
            posicion = recibida
            texto = if (recibida == null) "No se sabe dónde estás" else textoDistancia(recibida)
        }
    }

    // El lanzador muestra el diálogo del permiso y recibe la respuesta
    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { respuesta ->
        if (respuesta.values.any { it }) buscar() else texto = "Sin permiso de ubicación"
    }

    Column(modifier = modifier.padding(16.dp)) {
        Button(onClick = {
            if (tienePermisoUbicacion(context)) buscar() else pedirPermiso.launch(PERMISOS_UBICACION)
        }) {
            Text("¿Dónde estoy?")
        }
        Text(texto)
        posicion?.let { MapaOsm(it.latitude, it.longitude, Modifier.fillMaxSize()) }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var posicion by rememberSaveable { mutableStateOf<Location?>(null) }` | La posición recibida; `null` hasta que llega |
| `posicion = recibida` | Al llegar, se guarda, y la pantalla se vuelve a dibujar |
| `posicion?.let { MapaOsm(it.latitude, it.longitude, Modifier.fillMaxSize()) }` | Con posición, el mapa |

2. Pulsa ▶. En **Location**, pon otra vez la Puerta del Sol y pulsa el botón. Acerca el mapa con la rueda del ratón o con dos dedos (**Ctrl** + arrastrar en el emulador).
3. En **Location**, pon la plaza del Obradoiro y pulsa el botón otra vez.

**Comprueba que…**

- debajo de `A 487.2 km de la plaza del Obradoiro` sale el mapa del centro de Madrid, con el marcador en la Puerta del Sol; al tocar el marcador, sale `Estás aquí`;
- con la plaza, el mapa se mueve a Santiago, con el marcador en la plaza, y el texto dice `A 0.0 km de la plaza del Obradoiro`.

**Si falla…** Si el mapa sale gris, sin calles, el emulador no tiene Internet, o falta el permiso `INTERNET` del paso 1: abre el navegador del emulador y comprueba que carga una página.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No sale el diálogo del permiso | Falta un permiso en el manifiesto (paso 1), o ya se concedió o denegó: **App info** → **Permissions** |
| Se queda en `Buscando…` o `No se sabe dónde estás` | La ubicación del emulador está apagada: activa **Location** en los ajustes rápidos (paso 4) |
| `Unresolved reference 'LocationServices'` | Falta play-services-location: *File > Project Structure > Dependencies* (paso 3) |
| `Unresolved reference 'MapView'` o `'Marker'` | Falta osmdroid: *File > Project Structure > Dependencies* (paso 5) |
| El mapa sale gris, sin calles | Sin Internet en el emulador, o falta el permiso `INTERNET` (paso 1) |
| El mapa sale, pero sin marcador | `update` no añade el marcador a `overlays` (paso 5) |
| Al girar, desaparece el mapa | `posicion` está en `remember`: tiene que ser `rememberSaveable` (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `ubicacion` está creado, con los tres permisos en el manifiesto (paso 1) |  |
| El botón escribe `Buscando…` (paso 2) |  |
| El proyecto tiene play-services-location y `Ubicacion.kt` compila (paso 3) |  |
| Con el permiso, sale la distancia; sin él, `Sin permiso de ubicación` (paso 4) |  |
| El proyecto tiene osmdroid y `Mapa.kt` compila (paso 5) |  |
| En el emulador, el mapa sale centrado en la posición, con el marcador (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Añade al mapa un segundo marcador, fijo, en la plaza del Obradoiro, con el título `Plaza del Obradoiro`.

**Pista.** Las coordenadas de la plaza ya están en `Ubicacion.kt`. Un marcador más es otro `Marker` en `overlays`, en el `update` de `MapaOsm`.

**Debe salir**, desde la plaza, los dos marcadores en el mismo sitio; desde la Puerta del Sol, al alejar el mapa, uno en Madrid y otro en Santiago.

<details>
<summary>Solución</summary>

En `MapaOsm`, dentro de `update`, después de `mapa.overlays.add(marcador)`:

```kotlin
            val plaza = Marker(mapa)
            plaza.position = GeoPoint(PLAZA_LATITUD, PLAZA_LONGITUD)
            plaza.title = "Plaza del Obradoiro"
            mapa.overlays.add(plaza)
```

- Cada capa de `overlays` se dibuja encima del mapa; un `Marker` es una capa.
- Como `update` empieza con `overlays.clear()`, cada vez se quitan los dos y se vuelven a poner: no se acumulan.

</details>

---

## Más práctica

### 1. Solo la ubicación aproximada

Desinstala la app, ejecútala y, en el diálogo del permiso, elige **Approximate** antes de **While using the app**.

<details>
<summary>Explicación</summary>

La app funciona igual: `respuesta.values.any { it }` es verdadero porque se ha concedido la aproximada. La distancia puede variar unos cientos de metros, y el marcador puede no estar justo en el punto elegido, porque la posición aproximada se desplaza a propósito. Para una distancia en kilómetros, basta ([apartado 8](../apuntes.md#8-la-ubicación)).

</details>

### 2. Solo esta vez

Desinstala la app, ejecútala y, en el diálogo, elige **Only this time**. Cierra la app desde las recientes, espera un minuto y vuelve a abrirla. Pulsa el botón.

<details>
<summary>Explicación</summary>

Sale otra vez el diálogo: el permiso de una sola vez dura mientras la app está en uso, y Android lo quita poco después de cerrarla. Por eso `tienePermisoUbicacion` se pregunta cada vez que se pulsa, y no una sola vez al abrir la app.

</details>

---

## Para ampliar

- **Seguir la posición:** `requestLocationUpdates` del proveedor combinado avisa cada vez que el móvil se mueve, en lugar de una sola vez; hay que quitarlo al salir, como el oyente del acelerómetro en [`sensores`](A34-sensores.md).
- **El ciclo de vida del mapa:** osmdroid recomienda llamar a `onResume` y `onPause` del `MapView` cuando la actividad se reanuda y se pausa, para que deje de descargar en segundo plano.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
