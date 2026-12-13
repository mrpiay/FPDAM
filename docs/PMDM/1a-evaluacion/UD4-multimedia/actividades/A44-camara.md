# PMDM · A44 · `camara`

**Para descargar:** el [proyecto terminado](A44-camara.zip), la carpeta `camara`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`camara`** hace fotos de dos formas y muestra la última. Arriba, la **vista previa**: lo que ve la cámara trasera, en directo. Debajo, la última foto y su formato, su tamaño en píxeles y lo que pesa (`JPEG de 180 × 240 píxeles, 3 KB`). Abajo, dos botones:

- **Cámara del sistema** abre la app Cámara del móvil; se dispara, se acepta con ✓ y se vuelve a la miniapp con la foto;
- **Hacer foto** hace la foto desde la propia miniapp, con **CameraX**, sin salir de ella.

Se hace en Kotlin con Compose. Al abrirse por primera vez, la miniapp pide el **permiso de la cámara**; sin él, la vista previa es un panel gris y los botones están desactivados.

![camara en el emulador: arriba, la vista previa de la escena virtual; debajo, la foto hecha con CameraX, «JPEG de 960 × 1280 píxeles, 82 KB» y los botones Cámara del sistema y Hacer foto](../img/camara.png)

El concepto es uno: **capturar una imagen y convertirla**. Llegue de donde llegue, la miniapp hace con la foto lo que hace cualquier app: la **convierte a JPEG** (*Joint Photographic Experts Group*) con una calidad, la **guarda** en su carpeta y la **lee** de ese archivo para mostrarla ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)). Cambia quién maneja la cámara:

- **la cámara del sistema**: la maneja otra app, que devuelve una **miniatura** (180 × 240 en el emulador);
- **CameraX**: la maneja la miniapp, que muestra la vista previa en su pantalla y decide cuándo disparar. La foto llega a tamaño completo (960 × 1280 en el emulador) y, a veces, **girada**: la miniapp la pone derecha antes de guardarla.

Las piezas, en sus propios archivos, son las que convierten y guardan (`Foto.kt`) y las que manejan la cámara (`Camara.kt`); la pantalla pide el permiso, pide las fotos y las muestra.

La pantalla se construye por niveles: primero el **esqueleto**, con sus piezas provisionales; después **las piezas** de verdad, la foto y los botones; y al final **los detalles**, uno por paso: el permiso, la cámara del sistema, la vista previa y la foto con CameraX.

En el emulador, la cámara trasera es una **escena virtual**: un escenario en 3D, que sale en la vista previa y en las fotos. Para moverse por ella, se mantiene pulsada **Alt** y se usan **W**, **A**, **S** y **D** (y el ratón para mirar alrededor).

**El código no lleva los `import`.** Cuando un nombre sale en rojo, se pone el cursor encima y se pulsa **Alt + Intro** › **Import**: Android Studio añade la línea al principio del archivo. Si propone varias, se elige la que empieza por `androidx` o `android`.

Se da por hecho lo visto en la UD2 y en la UD3 (el lanzador y el permiso de `ubicacion`). Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, CameraX 1.7.0
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al abrir la miniapp por primera vez, pide el permiso de la cámara. Con él, la vista previa se pone en marcha. Después, al pulsar **Cámara del sistema**, en este orden:

1. **Se pulsa el botón.** La miniapp pide una foto a Android, con un lanzador, y espera.
2. **Android abre la app Cámara.** Se dispara y se acepta con ✓ (o se vuelve con «atrás», y no hay foto).
3. **La miniatura vuelve a la miniapp** como `Bitmap`, un mapa de bits en memoria.
4. **Se convierte a JPEG, se guarda, se lee del archivo y se muestra**, con su tamaño en píxeles y lo que pesa.

Al pulsar **Hacer foto**, en este orden:

1. **Se pulsa el botón.** La miniapp pide a CameraX una foto.
2. **CameraX dispara** con la cámara que ya está mostrando la vista previa, sin salir de la miniapp.
3. **La foto llega** como imagen de la cámara: se pasa a `Bitmap` y se gira lo que diga la cámara.
4. **Se convierte a JPEG, se guarda, se lee del archivo y se muestra**, igual que la otra.

```
abrir ──► ¿permiso? ──► no: pedirlo ──► concedido ──► vista previa en marcha
Cámara del sistema ──► app Cámara ──► disparar y ✓ ──► miniatura ───────────┐
Hacer foto ──► CameraX dispara ──► foto completa ──► girarla ───────────────┴─► JPEG ──► archivo ──► leerlo ──► mostrarlo
```

En la pantalla, al abrir la app por primera vez, sale el diálogo del permiso; al concederlo, los dos botones se activan y arriba se ve lo que ve la cámara. Al hacer una foto con la cámara del sistema, la foto sale debajo, y el texto que la acompaña pasa de

```
Sin foto ──► JPEG de 180 × 240 píxeles, 3 KB
```

Lo que pesa cambia un poco de una foto a otra: depende de lo que haya en la imagen.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `camara` con CameraX y el permiso

**Qué se consigue.** El proyecto `camara`, con las tres partes de CameraX que usa y el permiso de la cámara declarado en el manifiesto.

**Lo que hay que saber.**

- **CameraX** es la biblioteca de Jetpack para usar la cámara desde la propia app. Se añaden tres partes: **camera-camera2**, la que habla con la cámara del móvil; **camera-lifecycle**, la que la abre y la cierra con el ciclo de vida de la pantalla; y **camera-view**, con la **`PreviewView`**, la vista donde se dibuja la vista previa ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).
- Las dependencias se añaden con el asistente de Android Studio, *Project Structure*, que las escribe en `gradle/libs.versions.toml` (el catálogo de versiones) y en `app/build.gradle.kts`: no se escriben a mano.
- **`CAMERA`** es un permiso **peligroso**: se declara en el manifiesto y, además, se pide a la persona mientras se usa la app ([UD3, apartado 6](../../UD3-persistencia-y-servicios/apuntes.md#6-permisos)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `camara`, Package name `dam.camara`, Save location `C:\dam\pmdm\camara`.
2. Abre *File > Project Structure… > Dependencies*, elige el módulo **app** y, en *Declared Dependencies*, pulsa **+** > **Library Dependency**. Escribe `androidx.camera:camera-camera2`, pulsa **Search**, elige la versión **1.7.0** y pulsa **OK**.
3. Repite el punto 2 con `androidx.camera:camera-lifecycle` y con `androidx.camera:camera-view`, también en la versión 1.7.0. Al final, pulsa **OK** en *Project Structure*: Android Studio sincroniza el proyecto.
4. En `app/src/main/AndroidManifest.xml`, encima de `<application`, añade:

   ```xml
   <uses-permission android:name="android.permission.CAMERA" />
   ```

**Comprueba que…** en `app/build.gradle.kts`, dentro de `dependencies { }`, están `implementation(libs.androidx.camera.camera2)`, `implementation(libs.androidx.camera.lifecycle)` e `implementation(libs.androidx.camera.view)`; y al elegir el Pixel 9 en la lista de dispositivos y pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto de la pantalla

**Qué se consigue.** `PantallaCamara`, con sus tres piezas, `VistaPrevia`, `UltimaFoto` y `Botones`, todavía provisionales: un panel gris con su nombre. Se ve en la vista previa de Android Studio.

**Lo que hay que saber.**

- La pantalla guarda el estado: si hay **permiso**, la última **foto** (un `Bitmap`, `null` mientras no hay) y su **texto**. Por ahora, `permiso` empieza en `false`; en el paso 4 se pregunta a Android.
- **`ImageCapture`** es la parte de CameraX que hace las fotos. Se crea una vez, con `remember`, y la usan dos piezas: la vista previa, que la conecta a la cámara, y el botón **Hacer foto**, que dispara con ella.
- Las piezas reciben lo que necesitan y avisan de lo que pasa ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)): `Botones` avisa con `onSistema` y `onHacerFoto`, y está activo solo si hay permiso.
- La foto se guarda con `remember`, no con `rememberSaveable`: un `Bitmap` puede pesar demasiado para guardarlo al girar.
- **`@Preview`** dibuja una función de Compose en el panel de diseño (*Split* o *Design*, arriba a la derecha del editor), sin ejecutar la app.

**Qué hay que hacer.**

1. En `MainActivity.kt`, borra `Greeting` y `GreetingPreview` y, dentro del `Scaffold`, cambia `Greeting(…)` por `PantallaCamara(modifier = Modifier.padding(innerPadding))`.
2. Debajo de la clase `MainActivity`, añade el contenido del desplegable e importa lo que salga en rojo (`Color` es el de `androidx.compose.ui.graphics`; `Bitmap`, el de `android.graphics`).

<details>
<summary>El esqueleto, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: la vista previa, la última foto con su texto y los dos botones.
// Guarda el permiso y la foto, y decide qué pasa con cada botón
@Composable
fun PantallaCamara(modifier: Modifier = Modifier) {
    var permiso by remember { mutableStateOf(false) }
    var foto by remember { mutableStateOf<Bitmap?>(null) } // la foto, leída del archivo JPEG
    var texto by remember { mutableStateOf("Sin foto") }
    val captura = remember { ImageCapture.Builder().build() } // lo que hace las fotos con CameraX

    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterVertically),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        VistaPrevia(permiso = permiso, captura = captura)
        UltimaFoto(foto = foto, texto = texto)
        Botones(
            activos = permiso,
            onSistema = { },
            onHacerFoto = { }
        )
    }
}

// Lo que ve la cámara trasera, con CameraX; sin permiso, un panel gris que lo dice
@Composable
fun VistaPrevia(permiso: Boolean, captura: ImageCapture) {
    Provisional("VistaPrevia", Modifier.fillMaxWidth().height(240.dp))
}

// La última foto, si hay, y debajo su formato, su tamaño y lo que pesa
@Composable
fun UltimaFoto(foto: Bitmap?, texto: String) {
    Provisional("UltimaFoto")
}

// Los dos botones: la cámara del sistema y la foto con CameraX. Sin permiso, desactivados
@Composable
fun Botones(activos: Boolean, onSistema: () -> Unit, onHacerFoto: () -> Unit) {
    Provisional("Botones")
}

// Una pieza provisional: un panel gris con su nombre, hasta que se haga la de verdad
@Composable
fun Provisional(nombre: String, modifier: Modifier = Modifier.size(width = 200.dp, height = 48.dp)) {
    Box(modifier = modifier.background(Color.LightGray), contentAlignment = Alignment.Center) {
        Text(nombre)
    }
}

@Preview(showBackground = true)
@Composable
fun PantallaCamaraPreview() {
    CamaraTheme {
        PantallaCamara()
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var permiso by remember { mutableStateOf(false) }` | Si hay permiso de cámara; por ahora, no |
| `var foto by remember { mutableStateOf<Bitmap?>(null) }` | La última foto, o `null` |
| `val captura = remember { ImageCapture.Builder().build() }` | Lo que hace las fotos con CameraX, creado una vez |
| `VistaPrevia(permiso = permiso, captura = captura)` | La vista previa, que necesita el permiso y la captura |
| `Botones(activos = permiso, onSistema = { … }, onHacerFoto = { … })` | Los botones; lo de las llaves es lo que pasa al pulsarlos (por ahora, nada) |

**Comprueba que…** la vista previa de Android Studio muestra un panel gris ancho, **VistaPrevia**, y debajo los paneles **UltimaFoto** y **Botones**.

---

## Paso 3 · Las piezas: la foto y los botones

**Qué se consigue.** `UltimaFoto` y `Botones` de verdad. `VistaPrevia` sigue provisional hasta el paso 6.

**Lo que hay que saber.**

- **`Image(bitmap = it.asImageBitmap(), …)`** muestra un `Bitmap` en Compose; `Modifier.size(200.dp)` le da un cuadrado de 200 dp, y la imagen se agranda hasta llenarlo sin deformarse. `foto?.let { … }` la dibuja solo si no es `null` ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).
- Un `Button` con `enabled = false` está desactivado (gris): no se puede pulsar.

**Qué hay que hacer.**

Sustituye `UltimaFoto` y `Botones` por los del desplegable.

<details>
<summary>Las piezas, en <code>MainActivity.kt</code></summary>

```kotlin
// La última foto, si hay, y debajo su formato, su tamaño y lo que pesa
@Composable
fun UltimaFoto(foto: Bitmap?, texto: String) {
    foto?.let {
        Image(bitmap = it.asImageBitmap(), contentDescription = "La foto", modifier = Modifier.size(200.dp))
    }
    Text(texto)
}

// Los dos botones: la cámara del sistema y la foto con CameraX. Sin permiso, desactivados
@Composable
fun Botones(activos: Boolean, onSistema: () -> Unit, onHacerFoto: () -> Unit) {
    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        Button(enabled = activos, onClick = onSistema) {
            Text("Cámara del sistema")
        }
        Button(enabled = activos, onClick = onHacerFoto) {
            Text("Hacer foto")
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `foto?.let { Image(…) }` | La foto, solo si hay |
| `Text(texto)` | El formato, el tamaño y el peso, o `Sin foto` |
| `Button(enabled = activos, …)` | Cada botón, activo solo con permiso |

**Comprueba que…** la vista previa de Android Studio muestra el panel **VistaPrevia**, `Sin foto` y los dos botones, desactivados.

---

## Paso 4 · El detalle: el permiso de la cámara

**Qué se consigue.** Al abrir la miniapp sin permiso, sale el diálogo que lo pide; al concederlo, los botones se activan.

**Lo que hay que saber.**

- `ContextCompat.checkSelfPermission` dice si ya hay un permiso. `tienePermisoCamara` lo pregunta para la cámara, y su respuesta es el valor de partida de `permiso` ([UD3, apartado 6](../../UD3-persistencia-y-servicios/apuntes.md#6-permisos)).
- El permiso se pide con un **lanzador**, como en `ubicacion`: `rememberLauncherForActivityResult` con el contrato **`RequestPermission()`**; `launch(Manifest.permission.CAMERA)` muestra el diálogo, y la respuesta (`true` o `false`) llega a su función.
- **`LaunchedEffect(Unit) { … }`** ejecuta lo de las llaves una sola vez, al mostrarse la pantalla: ahí se pide el permiso, si no lo hay.
- Un lanzador necesita una actividad en marcha, y la vista previa de Android Studio no la tiene: desde este paso, la pantalla se prueba en el emulador.

**Qué hay que hacer.**

1. En `dam.camara` (clic derecho > *New > Kotlin Class/File > File*), crea `Camara.kt` con el contenido del desplegable. Para `Manifest`, elige `android.Manifest`.

<details>
<summary><code>app/src/main/java/dam/camara/Camara.kt</code></summary>

```kotlin
package dam.camara

// ¿Ha concedido ya la persona el permiso de la cámara?
fun tienePermisoCamara(context: Context): Boolean =
    ContextCompat.checkSelfPermission(context, Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED
```

</details>

2. En `PantallaCamara`, cambia la primera línea, la de `permiso`, por las dos primeras del desplegable, y añade el resto debajo de la línea de `captura`.

<details>
<summary>Los cambios en <code>PantallaCamara</code></summary>

```kotlin
    val context = LocalContext.current
    var permiso by remember { mutableStateOf(tienePermisoCamara(context)) }
```

```kotlin
    // El lanzador del permiso muestra el diálogo; la respuesta llega a su función
    val pedirPermiso = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { concedido ->
        permiso = concedido
    }
    LaunchedEffect(Unit) {
        if (!permiso) pedirPermiso.launch(Manifest.permission.CAMERA) // al abrir la pantalla, si no lo hay
    }
```

</details>

| Pieza | Qué hace |
|---|---|
| `mutableStateOf(tienePermisoCamara(context))` | El permiso, tal como está al abrir |
| `rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { concedido -> … }` | El lanzador del diálogo; la respuesta llega a la función |
| `LaunchedEffect(Unit) { if (!permiso) pedirPermiso.launch(…) }` | Al abrir, si no hay permiso, lo pide |

3. Borra `PantallaCamaraPreview`: con el lanzador, ya no se puede dibujar.
4. Pulsa ▶. En el diálogo, elige **Mientras la app está en uso** (*While using the app*).

**Comprueba que…** al abrirse la app sale el diálogo del permiso; al concederlo, los dos botones se activan. Al cerrar la app (■) y volver a abrirla (▶), ya no sale el diálogo.

**Si falla…** Si no sale el diálogo, el permiso ya estaba concedido o denegado de antes: en el emulador, mantén pulsado el icono de **camara** > *Información de la app* > *Permisos* > *Cámara* y elige **Preguntar siempre**.

---

## Paso 5 · El detalle: la foto de la cámara del sistema

**Qué se consigue.** `Foto.kt`, con la conversión a JPEG, y el botón **Cámara del sistema**, que abre la app Cámara y muestra la miniatura.

**Lo que hay que saber.**

- Un **`Bitmap`** es la imagen en memoria, píxel a píxel ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).
- **`compress(Bitmap.CompressFormat.JPEG, 80, salida)`** la escribe en la `salida` como JPEG, con calidad 80, de 0 a 100: es la **conversión**.
- `context.filesDir` es la **carpeta privada** de la app: solo la ve ella, y se borra al desinstalarla. `File(context.filesDir, "foto.jpg")` es el archivo `foto.jpg` dentro de ella; cada foto nueva lo sustituye. `outputStream().use { … }` lo abre para escribir y lo cierra al terminar, aunque haya un error.
- La cámara del sistema se pide con otro lanzador, con el contrato **`TakePicturePreview()`**: abre la app Cámara y devuelve un `Bitmap` pequeño (una miniatura) o `null` si se cancela. `launch(null)` lo pone en marcha.
- Sin el permiso `CAMERA` en el manifiesto, la cámara del sistema no necesitaría permiso: quien usa la cámara es la otra app. Pero **si el manifiesto lo declara**, Android exige que esté concedido también para abrirla. Por eso los dos botones dependen del permiso.
- `mostrar` es una función dentro de la pantalla: guarda la foto en JPEG, **`BitmapFactory.decodeFile`** la lee de ese archivo (para mostrar lo que de verdad se ha guardado) y cambia el estado. La usarán las dos formas de hacer la foto.

**Qué hay que hacer.**

1. En `dam.camara`, crea `Foto.kt` con el contenido del desplegable. Para `File`, elige `java.io.File`.

<details>
<summary><code>app/src/main/java/dam/camara/Foto.kt</code></summary>

```kotlin
package dam.camara

// Convierte la foto a JPEG, con calidad 80, y la guarda en un archivo de la carpeta de la app
fun guardarJpeg(context: Context, foto: Bitmap): File {
    val archivo = File(context.filesDir, "foto.jpg")
    archivo.outputStream().use { salida ->
        foto.compress(Bitmap.CompressFormat.JPEG, 80, salida) // del mapa de bits al JPEG
    }
    return archivo
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `File(context.filesDir, "foto.jpg")` | El archivo, en la carpeta privada de la app |
| `archivo.outputStream().use { salida -> … }` | Lo abre para escribir y lo cierra al terminar |
| `foto.compress(Bitmap.CompressFormat.JPEG, 80, salida)` | Escribe el mapa de bits como JPEG con calidad 80 |

2. En `PantallaCamara`, debajo de `LaunchedEffect`, añade el contenido del desplegable y cambia `onSistema` por el de abajo.

<details>
<summary>Los cambios en <code>PantallaCamara</code></summary>

```kotlin
    // Llegue de donde llegue, la foto se guarda en JPEG, se lee del archivo y se muestra
    fun mostrar(recibida: Bitmap) {
        val archivo = guardarJpeg(context, recibida)
        val leida = BitmapFactory.decodeFile(archivo.path) // lee el JPEG
        val kb = archivo.length() / 1024
        foto = leida
        texto = "JPEG de ${leida.width} × ${leida.height} píxeles, $kb KB"
    }

    // El lanzador abre la cámara del sistema; la foto llega a su función (null si se cancela)
    val camaraSistema = rememberLauncherForActivityResult(ActivityResultContracts.TakePicturePreview()) { recibida ->
        if (recibida != null) mostrar(recibida) // si se cancela, no cambia nada
    }
```

```kotlin
            onSistema = { camaraSistema.launch(null) },
```

</details>

| Pieza | Qué hace |
|---|---|
| `guardarJpeg(context, recibida)` | La convierte a JPEG y la guarda |
| `BitmapFactory.decodeFile(archivo.path)` | Lee el JPEG guardado |
| `archivo.length() / 1024` | Lo que pesa, en KB |
| `rememberLauncherForActivityResult(ActivityResultContracts.TakePicturePreview()) { recibida -> … }` | El lanzador de la cámara del sistema |
| `camaraSistema.launch(null)` | Abre la app Cámara |

3. Pulsa ▶. Pulsa **Cámara del sistema**; en la app Cámara, pulsa el disparador (el botón redondo grande) y después ✓.
4. Pulsa otra vez **Cámara del sistema** y, en la cámara, vuelve con «atrás» sin disparar.

**Comprueba que…**

- tras la foto, sale la imagen de la escena virtual y, debajo, `JPEG de 180 × 240 píxeles, 3 KB`;
- al volver sin disparar, la foto anterior y su texto siguen en pantalla, sin cambios.

**Si falla…** Si la cámara del emulador sale negra, la escena virtual todavía se está cargando: espera unos segundos antes de disparar.

---

## Paso 6 · El detalle: la vista previa con CameraX

**Qué se consigue.** Arriba, lo que ve la cámara trasera, en directo, dentro de la propia miniapp.

**Lo que hay que saber.**

- **`ProcessCameraProvider`** es quien da acceso a las cámaras. Tarda un momento en estar listo: `getInstance` devuelve un *futuro*, y `addListener` dice qué hacer cuando lo está ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).
- **`Preview`** es la vista previa de CameraX; su `surfaceProvider` dice dónde se dibuja: en la `PreviewView`.
- **`bindToLifecycle(propietario, CameraSelector.DEFAULT_BACK_CAMERA, previa, captura)`** une la cámara trasera, la vista previa y la captura de fotos al **ciclo de vida** de la pantalla (`propietario`): la cámara se abre cuando la pantalla se ve y se cierra sola cuando deja de verse ([UD2, apartado 4](../../UD2-aplicaciones-e-interfaces/apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)). `unbindAll()`, antes, suelta lo que hubiera unido.
- **`PreviewView`** es una vista clásica de Android, no una pieza de Compose. **`AndroidView(factory = { context -> … })`** la mete en Compose: `factory` la crea una vez, y ahí se abre la cámara. **`LocalLifecycleOwner.current`** da el ciclo de vida de la pantalla.
- La vista previa llena su sitio sin deformarse, y por eso la imagen de la cámara suele ser más grande que él. Con **`ImplementationMode.COMPATIBLE`**, la `PreviewView` la dibuja como una vista más, y **`Modifier.clipToBounds()`** recorta lo que sobra: así se queda dentro de los 240 dp que le da Compose. Sin los dos, la imagen se sale de su sitio y tapa la foto y los botones.

**Qué hay que hacer.**

1. En `Camara.kt`, debajo de `tienePermisoCamara`, añade el contenido del desplegable. Para `Preview`, elige `androidx.camera.core.Preview`; para `LifecycleOwner`, `androidx.lifecycle.LifecycleOwner`.

<details>
<summary><code>abrirCamara</code>, en <code>Camara.kt</code></summary>

```kotlin
// Pone en marcha la cámara trasera con CameraX: la vista previa se dibuja en vista, y captura
// queda lista para hacer fotos. La cámara se abre y se cierra sola con el ciclo de vida de propietario
fun abrirCamara(context: Context, propietario: LifecycleOwner, vista: PreviewView, captura: ImageCapture) {
    val futuro = ProcessCameraProvider.getInstance(context)
    futuro.addListener({
        val proveedor = futuro.get() // ya está listo
        val previa = Preview.Builder().build()
        previa.surfaceProvider = vista.surfaceProvider // la vista previa se dibuja en la PreviewView
        proveedor.unbindAll()
        proveedor.bindToLifecycle(propietario, CameraSelector.DEFAULT_BACK_CAMERA, previa, captura)
    }, ContextCompat.getMainExecutor(context))
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `ProcessCameraProvider.getInstance(context)` y `addListener({ … }, …)` | Pide acceso a las cámaras y, cuando está listo, ejecuta lo de las llaves |
| `previa.surfaceProvider = vista.surfaceProvider` | La vista previa se dibuja en la `PreviewView` |
| `bindToLifecycle(propietario, CameraSelector.DEFAULT_BACK_CAMERA, previa, captura)` | Une la cámara trasera, la vista previa y la captura al ciclo de vida |

2. Sustituye `VistaPrevia` en `MainActivity.kt` por la del desplegable, y borra `Provisional`: ya no hace falta. Para `LocalLifecycleOwner`, elige `androidx.lifecycle.compose.LocalLifecycleOwner`; para `clipToBounds`, `androidx.compose.ui.draw.clipToBounds`.

<details>
<summary><code>VistaPrevia</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// Lo que ve la cámara trasera, con CameraX; sin permiso, un panel gris que lo dice
@Composable
fun VistaPrevia(permiso: Boolean, captura: ImageCapture) {
    val propietario = LocalLifecycleOwner.current
    val medidas = Modifier.fillMaxWidth().height(240.dp)
    if (permiso) {
        AndroidView(
            factory = { context ->
                val vista = PreviewView(context)
                vista.implementationMode = PreviewView.ImplementationMode.COMPATIBLE // no se sale de su sitio
                abrirCamara(context, propietario, vista, captura)
                vista
            },
            modifier = medidas.clipToBounds() // lo que sobre de la imagen no se dibuja
        )
    } else {
        Box(modifier = medidas.background(Color.LightGray), contentAlignment = Alignment.Center) {
            Text("Sin permiso de cámara")
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `LocalLifecycleOwner.current` | El ciclo de vida de la pantalla |
| `AndroidView(factory = { context -> … }, …)` | Mete la `PreviewView` en Compose y, al crearla, abre la cámara |
| `vista.implementationMode = …COMPATIBLE` y `medidas.clipToBounds()` | La vista previa no se sale de su sitio |
| `Box(…) { Text("Sin permiso de cámara") }` | Sin permiso, un panel gris |

3. Pulsa ▶. Con **Alt** pulsada, muévete por la escena virtual con **W**, **A**, **S** y **D**.

**Comprueba que…** arriba se ve la escena virtual, en directo, y cambia al moverse por ella; las fotos de la cámara del sistema siguen funcionando.

**Si falla…** Si la vista previa sale negra, abre *Device Manager*, edita el Pixel 9 (el lápiz) y, en *Additional settings*, comprueba que *Back camera* es **VirtualScene**.

---

## Paso 7 · El detalle: la foto con CameraX

**Qué se consigue.** El botón **Hacer foto** dispara con CameraX, sin salir de la miniapp, y muestra la foto.

**Lo que hay que saber.**

- **`takePicture(ejecutor, callback)`** hace una foto con la misma cámara que muestra la vista previa. La foto llega a **`onCaptureSuccess`** como **`ImageProxy`**, la imagen de la cámara; si algo falla, llega a **`onError`**. El ejecutor `ContextCompat.getMainExecutor(context)` hace que lleguen al hilo principal, el de la pantalla ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).
- `imagen.toBitmap()` la pasa a `Bitmap`. **`imageInfo.rotationDegrees`** dice cuántos grados hay que girarla para que se vea derecha: el sensor de la cámara no siempre está en la misma posición que la pantalla. `imagen.close()` la libera: la cámara la necesita para la siguiente.
- **Girar es procesar la imagen**: una **`Matrix`** con `postRotate(grados)` y `Bitmap.createBitmap(…)` crean una foto nueva, girada. Después, la foto va a `mostrar`, como la de la cámara del sistema: se convierte a JPEG, se guarda y se lee.
- La foto llega a tamaño completo, mucho más grande que la miniatura (en el emulador, 960 × 1280): por eso pesa más.

**Qué hay que hacer.**

1. En `Foto.kt`, debajo de `guardarJpeg`, añade `girar`. Para `Matrix`, elige `android.graphics.Matrix`.

<details>
<summary><code>girar</code>, en <code>Foto.kt</code></summary>

```kotlin
// Gira la foto los grados que diga la cámara, para que se vea derecha
fun girar(foto: Bitmap, grados: Int): Bitmap {
    if (grados == 0) return foto
    val matriz = Matrix()
    matriz.postRotate(grados.toFloat())
    return Bitmap.createBitmap(foto, 0, 0, foto.width, foto.height, matriz, true)
}
```

</details>

2. En `Camara.kt`, al final, añade `hacerFoto`.

<details>
<summary><code>hacerFoto</code>, en <code>Camara.kt</code></summary>

```kotlin
// Hace una foto con CameraX y la entrega a alHacer como Bitmap, ya girada para verse derecha
fun hacerFoto(context: Context, captura: ImageCapture, alHacer: (Bitmap) -> Unit) {
    captura.takePicture(ContextCompat.getMainExecutor(context), object : ImageCapture.OnImageCapturedCallback() {
        override fun onCaptureSuccess(imagen: ImageProxy) {
            val foto = girar(imagen.toBitmap(), imagen.imageInfo.rotationDegrees)
            imagen.close() // libera la imagen: la cámara la necesita para la siguiente
            alHacer(foto)
        }
    })
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `captura.takePicture(…, object : ImageCapture.OnImageCapturedCallback() { … })` | Hace la foto; el resultado llega al objeto |
| `girar(imagen.toBitmap(), imagen.imageInfo.rotationDegrees)` | La pasa a `Bitmap` y la pone derecha |
| `imagen.close()` | Libera la imagen de la cámara |
| `alHacer(foto)` | Entrega la foto a quien la pidió |

3. En `PantallaCamara`, cambia `onHacerFoto` por el del desplegable.

<details>
<summary><code>onHacerFoto</code>, en <code>PantallaCamara</code></summary>

```kotlin
            onHacerFoto = { hacerFoto(context, captura) { mostrar(it) } }
```

</details>

4. Pulsa ▶ y pulsa **Hacer foto**. Muévete por la escena virtual y haz otra. Para parar la app, ■.

**Comprueba que…**

- al pulsar **Hacer foto** no se sale de la miniapp: debajo de la vista previa sale la foto, derecha, con lo mismo que se veía arriba;
- el texto cambia a `JPEG de 960 × 1280 píxeles, …` (unos 80 KB): más píxeles y más KB que la miniatura de la cámara del sistema;
- con la segunda foto, la de debajo cambia por la nueva, y el texto, por lo que pesa la nueva.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No sale el diálogo del permiso | Ya estaba concedido o denegado: en *Información de la app* > *Permisos* > *Cámara*, **Preguntar siempre** (paso 4) |
| La cámara del emulador sale negra o tarda | La escena virtual se está cargando: espera unos segundos; si sigue negra, *Back camera* no es **VirtualScene** (paso 6) |
| Al pulsar **Cámara del sistema**, la app se cierra con `SecurityException` | El manifiesto declara `CAMERA` y no está concedido: los botones tienen que depender del permiso (pasos 3 y 4) |
| Al disparar con la cámara del sistema no vuelve a la miniapp | Falta pulsar ✓ en la app Cámara, después del disparador |
| La foto de CameraX sale tumbada | Falta `girar` con `imageInfo.rotationDegrees` (paso 7) |
| La vista previa se sale de su sitio y tapa la foto y los botones | Falta `ImplementationMode.COMPATIBLE` en la `PreviewView` o `clipToBounds()` en su `Modifier` (paso 6) |
| Al pulsar **Hacer foto** no pasa nada | La vista previa no se ha abierto, o falta `captura` en `bindToLifecycle` (paso 6) |
| `Unresolved reference 'PreviewView'` o `'ProcessCameraProvider'` | Faltan las dependencias de CameraX o la sincronización (paso 1) |
| `Unresolved reference` en otro nombre | Falta su `import`: cursor encima y **Alt + Intro** |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `camara` está creado, con las tres partes de CameraX y el permiso `CAMERA` en el manifiesto (paso 1) |  |
| La vista previa del esqueleto muestra los paneles **VistaPrevia**, **UltimaFoto** y **Botones** (paso 2) |  |
| La vista previa muestra `Sin foto` y los dos botones, desactivados (paso 3) |  |
| En el emulador, la app pide el permiso y, al concederlo, se activan los botones (paso 4) |  |
| Con **Cámara del sistema**, la foto sale con `JPEG de 180 × 240 píxeles, …`, y al cancelar no cambia nada (paso 5) |  |
| Arriba se ve la escena virtual en directo (paso 6) |  |
| Con **Hacer foto**, la foto sale derecha, sin salir de la miniapp, con `JPEG de 960 × 1280 píxeles, …` (paso 7) |  |
| Se localizan dónde se pide cada foto, dónde se gira, dónde se convierte a JPEG y dónde se lee (pasos 5 a 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Guarda la foto en JPEG con calidad **20** en lugar de 80, y compara lo que pesa y cómo se ve.

**Pista.** Las dos formas de hacer la foto acaban en la misma pieza. La calidad es un número en una sola línea.

**Debe salir** el mismo tamaño en píxeles que con calidad 80 (`180 × 240` con la cámara del sistema) y menos KB; en la foto se notan más los bloques.

<details>
<summary>Solución</summary>

En `Foto.kt`, en `guardarJpeg`: `foto.compress(Bitmap.CompressFormat.JPEG, 20, salida)`.

- JPEG comprime **con pérdida**: a menos calidad, descarta más detalle, y el archivo pesa menos. El tamaño en píxeles no cambia: cambia cuánta información se guarda de cada zona de la imagen.
- Basta con un cambio porque las dos fotos pasan por `mostrar` y `guardarJpeg`: la conversión está en un solo sitio.

</details>

---

## Más práctica

### 1. Dónde está la foto

Con una foto hecha, abre en Android Studio *View > Tool Windows > Device Explorer* y busca la carpeta `data/data/dam.camara/files`.

<details>
<summary>Explicación</summary>

Ahí está `foto.jpg`: el archivo que escribe `guardarJpeg`, el de la última foto, sea de la cámara que sea. Está en la **carpeta privada** de la app: ninguna otra app lo ve, ni sale en la galería, y se borra al desinstalarla. Para que una foto salga en la galería, se guarda con `MediaStore` ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).

</details>

### 2. Denegar el permiso

Desinstala la app (mantén pulsado su icono > *Desinstalar*), vuelve a pulsar ▶ y, en el diálogo, elige **No permitir**.

<details>
<summary>Explicación</summary>

La vista previa es el panel gris con `Sin permiso de cámara` y los dos botones están desactivados. La app no se cierra: sin permiso, simplemente no usa la cámara. Si se abre otra vez, Android puede volver a mostrar el diálogo; tras dos negativas, ya no lo muestra, y el permiso solo se puede dar desde los ajustes de la app ([UD3, apartado 6](../../UD3-persistencia-y-servicios/apuntes.md#6-permisos)).

</details>

---

## Para ampliar

- **La foto a tamaño completo con la cámara del sistema:** el contrato `TakePicture()` recibe la dirección (`Uri`) de un archivo donde la app Cámara escribe la foto entera; esa dirección se crea con un `FileProvider`, que hay que declarar en el manifiesto.
- **Más de CameraX:** `takePicture` también puede escribir la foto directamente en un archivo (`OutputFileOptions`), y otros casos de uso, como `ImageAnalysis` (leer códigos QR) y `VideoCapture` (grabar vídeo), se unen igual, con `bindToLifecycle`. Con `CameraSelector.DEFAULT_FRONT_CAMERA`, la cámara delantera.
- **Dónde consultar:** los [apuntes de la UD4](../apuntes.md), con las referencias a los libros al final.
