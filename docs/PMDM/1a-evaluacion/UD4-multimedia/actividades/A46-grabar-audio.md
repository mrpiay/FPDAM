# PMDM · A46 · `grabadora`

**Para descargar:** el [proyecto terminado](A46-grabar-audio.zip), la carpeta `grabadora`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`grabadora`** graba lo que entra por el micrófono y lo vuelve a reproducir. Tiene un texto con su estado (`Listo`) y dos botones: **Grabar**, que mientras graba pasa a ser **Parar**, y **Escuchar**. Al parar, el texto dice lo que pesa la grabación (`Grabación: 6 KB`); al escuchar, `Escuchando…` y, al acabar, `Terminado`. Se hace en Kotlin con Compose, con el `MediaRecorder` y el `MediaPlayer` de Android.

![grabadora en el emulador: «Grabación: 8 KB» y, debajo, los botones Grabar y Escuchar](../img/grabadora.png)

El concepto es uno: **capturar sonido**. Un **grabador** se configura (de dónde graba, en qué formato y con qué códec, y en qué archivo), se prepara, graba y, al parar, cierra el archivo y se libera ([apartado 13](../apuntes.md#13-grabar-audio)). El micrófono necesita el permiso **`RECORD_AUDIO`**, que es peligroso: se pide mientras se usa la app ([UD3, apartado 6](../../UD3-persistencia-y-servicios/apuntes.md#6-permisos)). La grabación se guarda en la **carpeta privada** de la app, y se reproduce con un `MediaPlayer`, como el sonido de [`sonido`](A41-sonido.md), pero desde un archivo en lugar de desde `res/raw`.

Las piezas, en su propio archivo, `Grabadora.kt`, son las que graban, paran y reproducen; la pantalla pide el permiso, decide qué hace cada botón y muestra en qué punto está.

La pantalla se construye por niveles: primero el **esqueleto**, con sus piezas provisionales; después **las piezas** de verdad, el estado y los botones; y al final **los detalles**, uno por paso: el permiso, grabar y escuchar.

**En el emulador**, el micrófono es el del ordenador, pero llega apagado. Para encenderlo, en la ventana del emulador se abren los controles extendidos (**⋯**, en la barra lateral) > **Microphone** y se activa **Virtual microphone uses host audio input**. Hay que activarlo cada vez que se arranca el emulador. En Windows, además, *Configuración > Privacidad y seguridad > Micrófono* tiene que permitir el acceso al micrófono a las aplicaciones de escritorio.

**El código no lleva los `import`.** Cuando un nombre sale en rojo, se pone el cursor encima y se pulsa **Alt + Intro** › **Import**: Android Studio añade la línea al principio del archivo. Si propone varias, se elige la que empieza por `android` o `androidx`.

Se da por hecho lo visto en la UD2, la UD3 (el permiso de `ubicacion`) y [`sonido`](A41-sonido.md). Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al abrir la miniapp por primera vez, pide el permiso del micrófono. Con él, al pulsar **Grabar** y, después, **Parar**, pasa esto, en este orden:

1. **Se pulsa Grabar.** Se crea el grabador, se configura (micrófono, MP4 con AAC, el archivo `grabacion.m4a`), se prepara y empieza a grabar. Estado: `Grabando…`; el botón pasa a **Parar**.
2. **Mientras se habla**, el grabador va escribiendo el archivo, sin parar la pantalla.
3. **Se pulsa Parar.** El grabador para, cierra el archivo y se libera. Estado: lo que pesa la grabación.

Al pulsar **Escuchar**, en este orden:

1. **Se crea un reproductor** con el archivo de la grabación, se prepara y empieza a sonar. Estado: `Escuchando…`.
2. **Al acabar, el reproductor avisa**, se libera, y el estado pasa a `Terminado`.

```
abrir ──► ¿permiso? ──► no: pedirlo ──► concedido ──► Grabar se activa
Grabar ──► crear y configurar el grabador ──► prepare ──► start ─ ─ (se habla) ─ ─► Parar ──► stop ──► release ──► archivo
Escuchar ──► reproductor con el archivo ──► sonar ─ ─ ─► aviso: terminado ──► liberar ──► estado = Terminado
```

En la pantalla, al abrir la app por primera vez, sale el diálogo del permiso; al concederlo, el texto pasa de `Sin permiso de micrófono` a `Listo` y **Grabar** se activa. Al grabar unos segundos y escuchar la grabación, el texto de arriba pasa, en este orden, por

```
Listo ──► Grabando… ──► Grabación: 6 KB ──► Escuchando… ──► Terminado
```

Lo que pesa depende de lo que dure la grabación y del móvil: en el emulador, 1 o 2 KB por segundo, porque, si no se le dice otra cosa, el grabador usa una calidad pensada para la voz.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `grabadora` con el permiso del micrófono

**Qué se consigue.** El proyecto `grabadora`, con el permiso `RECORD_AUDIO` declarado en el manifiesto.

**Lo que hay que saber.**

- `MediaRecorder` y `MediaPlayer` son parte de Android (`android.media`): no hace falta ninguna biblioteca ([apartado 13](../apuntes.md#13-grabar-audio)).
- **`RECORD_AUDIO`** es un permiso **peligroso**: se declara en el manifiesto y, además, se pide a la persona mientras se usa la app ([UD3, apartado 6](../../UD3-persistencia-y-servicios/apuntes.md#6-permisos)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `grabadora`, Package name `dam.grabadora`, Save location `C:\dam\pmdm\grabadora`.
2. En `app/src/main/AndroidManifest.xml`, encima de `<application`, añade:

   ```xml
   <uses-permission android:name="android.permission.RECORD_AUDIO" />
   ```

**Comprueba que…** al elegir el Pixel 9 en la lista de dispositivos y pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto de la pantalla

**Qué se consigue.** `PantallaGrabadora`, con sus dos piezas, `Estado` y `Botones`, todavía provisionales: un panel gris con su nombre. Se ve en la vista previa.

**Lo que hay que saber.**

- La pantalla guarda el estado: si hay **permiso** (por ahora, `false`; en el paso 4 se pregunta a Android), el **grabador** mientras graba (`null` si no graba), si **hay grabación** que escuchar y el **texto** del estado.
- Las piezas reciben lo que necesitan y avisan de lo que pasa ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)). `Botones` recibe si se está grabando y qué botones se pueden pulsar, y avisa con `onGrabar`, `onParar` y `onEscuchar`. Así no sabe nada de micrófonos ni de archivos.
- `grabar`, `parar` y `escuchar` son funciones dentro de la pantalla: lo que hace cada botón, con nombre. Por ahora están vacías: los botones todavía no hacen nada.
- **`@Preview`** dibuja una función de Compose en el panel de diseño (*Split* o *Design*, arriba a la derecha del editor), sin ejecutar la app.

**Qué hay que hacer.**

1. En `MainActivity.kt`, borra `Greeting` y `GreetingPreview` y, dentro del `Scaffold`, cambia `Greeting(…)` por `PantallaGrabadora(modifier = Modifier.padding(innerPadding))`.
2. Debajo de la clase `MainActivity`, añade el contenido del desplegable e importa lo que salga en rojo (`Color` es el de `androidx.compose.ui.graphics`; `MediaRecorder`, el de `android.media`).

<details>
<summary>El esqueleto, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: el estado y los dos botones. Guarda el permiso, el grabador y el estado,
// y decide qué pasa con cada botón
@Composable
fun PantallaGrabadora(modifier: Modifier = Modifier) {
    var permiso by remember { mutableStateOf(false) }
    var grabador by remember { mutableStateOf<MediaRecorder?>(null) } // null: no se está grabando
    var hayGrabacion by remember { mutableStateOf(false) }
    var estado by remember { mutableStateOf("Listo") }

    // Lo que hace cada botón
    fun grabar() { }
    fun parar() { }
    fun escuchar() { }

    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.spacedBy(16.dp, Alignment.CenterVertically),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Estado(texto = if (permiso) estado else "Sin permiso de micrófono")
        Botones(
            grabando = grabador != null,
            puedeGrabar = permiso,
            puedeEscuchar = hayGrabacion && grabador == null,
            onGrabar = { grabar() },
            onParar = { parar() },
            onEscuchar = { escuchar() }
        )
    }
}

// En qué punto está la grabadora, en palabras
@Composable
fun Estado(texto: String) {
    Provisional("Estado")
}

// Grabar (Parar, mientras graba) y Escuchar; cada uno, activo solo cuando tiene sentido
@Composable
fun Botones(
    grabando: Boolean,
    puedeGrabar: Boolean,
    puedeEscuchar: Boolean,
    onGrabar: () -> Unit,
    onParar: () -> Unit,
    onEscuchar: () -> Unit
) {
    Provisional("Botones")
}

// Una pieza provisional: un panel gris con su nombre, hasta que se haga la de verdad
@Composable
fun Provisional(nombre: String) {
    Box(
        modifier = Modifier.size(width = 200.dp, height = 48.dp).background(Color.LightGray),
        contentAlignment = Alignment.Center
    ) {
        Text(nombre)
    }
}

@Preview(showBackground = true)
@Composable
fun PantallaGrabadoraPreview() {
    GrabadoraTheme {
        PantallaGrabadora()
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var grabador by remember { mutableStateOf<MediaRecorder?>(null) }` | El grabador mientras graba; `null` si no |
| `var hayGrabacion by remember { mutableStateOf(false) }` | Si hay una grabación que escuchar |
| `fun grabar() { … }`, `fun parar() { … }` y `fun escuchar() { … }` | Lo que hace cada botón |
| `Estado(texto = if (permiso) estado else "Sin permiso de micrófono")` | Sin permiso, lo dice; con él, el estado |
| `puedeEscuchar = hayGrabacion && grabador == null` | Escuchar, solo si hay grabación y no se está grabando |

**Comprueba que…** la vista previa muestra, en el centro, dos paneles grises, **Estado** encima de **Botones**.

---

## Paso 3 · Las piezas: el estado y los botones

**Qué se consigue.** `Estado` y `Botones` de verdad.

**Lo que hay que saber.**

- El primer botón dice **Parar** mientras se graba, y **Grabar** si no; y avisa con `onParar` o con `onGrabar` según lo que diga. Un `Button` con `enabled = false` está desactivado (gris).
- Los botones no saben nada del micrófono: reciben si se graba y qué se puede pulsar, y avisan ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)).

**Qué hay que hacer.**

Sustituye `Estado` y `Botones` por los del desplegable, y borra `Provisional`: ya no hace falta.

<details>
<summary>Las piezas, en <code>MainActivity.kt</code></summary>

```kotlin
// En qué punto está la grabadora, en palabras
@Composable
fun Estado(texto: String) {
    Text(texto)
}

// Grabar (Parar, mientras graba) y Escuchar; cada uno, activo solo cuando tiene sentido
@Composable
fun Botones(
    grabando: Boolean,
    puedeGrabar: Boolean,
    puedeEscuchar: Boolean,
    onGrabar: () -> Unit,
    onParar: () -> Unit,
    onEscuchar: () -> Unit
) {
    Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
        Button(enabled = puedeGrabar, onClick = if (grabando) onParar else onGrabar) {
            Text(if (grabando) "Parar" else "Grabar")
        }
        Button(enabled = puedeEscuchar, onClick = onEscuchar) {
            Text("Escuchar")
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `onClick = if (grabando) onParar else onGrabar` | Mientras graba, avisa de parar; si no, de grabar |
| `Text(if (grabando) "Parar" else "Grabar")` | El texto, según lo que haga |
| `Button(enabled = puedeEscuchar, …)` | Escuchar, activo solo cuando tiene sentido |

**Comprueba que…** la vista previa muestra `Sin permiso de micrófono` y, debajo, los botones **Grabar** y **Escuchar**, desactivados.

---

## Paso 4 · El detalle: el permiso del micrófono

**Qué se consigue.** Al abrir la miniapp sin permiso, sale el diálogo que lo pide; al concederlo, sale `Listo` y se activa **Grabar**.

**Lo que hay que saber.**

- `ContextCompat.checkSelfPermission` dice si ya hay un permiso. `tienePermisoMicro` lo pregunta para el micrófono, y su respuesta es el valor de partida de `permiso` ([UD3, apartado 6](../../UD3-persistencia-y-servicios/apuntes.md#6-permisos)).
- El permiso se pide con un **lanzador**, como en `ubicacion`: `rememberLauncherForActivityResult` con el contrato **`RequestPermission()`**; `launch(Manifest.permission.RECORD_AUDIO)` muestra el diálogo, y la respuesta (`true` o `false`) llega a su función.
- **`LaunchedEffect(Unit) { … }`** ejecuta lo de las llaves una sola vez, al mostrarse la pantalla: ahí se pide el permiso, si no lo hay.
- Un lanzador necesita una actividad en marcha, y la vista previa de Android Studio no la tiene: desde este paso, la pantalla se prueba en el emulador.

**Qué hay que hacer.**

1. En `dam.grabadora` (clic derecho > *New > Kotlin Class/File > File*), crea `Grabadora.kt` con el contenido del desplegable. Para `Manifest`, elige `android.Manifest`.

<details>
<summary><code>app/src/main/java/dam/grabadora/Grabadora.kt</code></summary>

```kotlin
package dam.grabadora

// ¿Ha concedido ya la persona el permiso del micrófono?
fun tienePermisoMicro(context: Context): Boolean =
    ContextCompat.checkSelfPermission(context, Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED
```

</details>

2. En `PantallaGrabadora`, cambia la primera línea, la de `permiso`, por las dos primeras del desplegable, y añade el resto debajo de la línea de `estado`.

<details>
<summary>Los cambios en <code>PantallaGrabadora</code></summary>

```kotlin
    val context = LocalContext.current
    var permiso by remember { mutableStateOf(tienePermisoMicro(context)) }
```

```kotlin
    // El lanzador del permiso muestra el diálogo; la respuesta llega a su función
    val pedirPermiso = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { concedido ->
        permiso = concedido
    }
    LaunchedEffect(Unit) {
        if (!permiso) pedirPermiso.launch(Manifest.permission.RECORD_AUDIO) // al abrir la pantalla, si no lo hay
    }
```

</details>

| Pieza | Qué hace |
|---|---|
| `mutableStateOf(tienePermisoMicro(context))` | El permiso, tal como está al abrir |
| `rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { concedido -> … }` | El lanzador del diálogo; la respuesta llega a la función |
| `LaunchedEffect(Unit) { if (!permiso) pedirPermiso.launch(…) }` | Al abrir, si no hay permiso, lo pide |

3. Borra `PantallaGrabadoraPreview`: con el lanzador, ya no se puede dibujar.
4. Pulsa ▶. En el diálogo, elige **Mientras la app está en uso** (*While using the app*).

**Comprueba que…** al abrirse la app sale el diálogo del permiso; al concederlo, el texto pasa de `Sin permiso de micrófono` a `Listo`, y **Grabar** se activa.

**Si falla…** Si no sale el diálogo, el permiso ya estaba concedido o denegado de antes: en el emulador, mantén pulsado el icono de **grabadora** > *Información de la app* > *Permisos* > *Micrófono* y elige **Preguntar siempre**.

---

## Paso 5 · El detalle: grabar

**Qué se consigue.** Al pulsar **Grabar**, la miniapp graba del micrófono; al pulsar **Parar**, guarda la grabación en `grabacion.m4a` y dice lo que pesa.

**Lo que hay que saber.**

- **`MediaRecorder`** graba sonido (y vídeo). Antes de grabar se configura, **siempre en este orden** ([apartado 13](../apuntes.md#13-grabar-audio)):
  1. **`setAudioSource(MediaRecorder.AudioSource.MIC)`**: de dónde, el micrófono;
  2. **`setOutputFormat(MediaRecorder.OutputFormat.MPEG_4)`**: el **contenedor**, MP4;
  3. **`setAudioEncoder(MediaRecorder.AudioEncoder.AAC)`**: el **códec**, AAC (*Advanced Audio Coding*), comprimido;
  4. **`setOutputFile(…)`**: adónde, el archivo.

  Después, **`prepare()`** lo deja listo y **`start()`** empieza a grabar. Al terminar, **`stop()`** para y cierra el archivo, y **`release()`** libera el micrófono para otras apps.
- Desde Android 12 (API 31), el grabador se crea con el contexto, `MediaRecorder(context)`; en las versiones anteriores, sin él. Como la app funciona desde la API 24, `Build.VERSION.SDK_INT` dice en cuál está, y se usa la que toca. `@Suppress("DEPRECATION")` le dice a Android Studio que se sabe que la forma antigua está en desuso.
- El archivo va en **`context.filesDir`**, la **carpeta privada** de la app: no hace falta ningún permiso para escribir ahí ([UD3, apartado 1](../../UD3-persistencia-y-servicios/apuntes.md#1-lo-que-se-guarda-en-el-móvil)). `.m4a` es la extensión de un MP4 que solo lleva sonido. Cada grabación sustituye a la anterior.
- La pantalla guarda el grabador mientras graba: `parar` lo necesita para pararlo. `grabador?.let { … }` lo usa solo si no es `null`.
- `hayGrabacion` empieza mirando si el archivo ya existe (`exists()`): así, al volver a abrir la app, se puede escuchar la última grabación.

**Qué hay que hacer.**

1. En `Grabadora.kt`, debajo de `tienePermisoMicro`, añade el contenido del desplegable. Para `File`, elige `java.io.File`.

<details>
<summary><code>archivoGrabacion</code>, <code>empezarGrabacion</code> y <code>pararGrabacion</code>, en <code>Grabadora.kt</code></summary>

```kotlin
// El archivo de la grabación, en la carpeta privada de la app; cada grabación sustituye a la anterior
fun archivoGrabacion(context: Context): File = File(context.filesDir, "grabacion.m4a")

// Crea un MediaRecorder que graba del micrófono en AAC, dentro de un MP4 (.m4a), y empieza a grabar
fun empezarGrabacion(context: Context): MediaRecorder {
    val grabador = if (Build.VERSION.SDK_INT >= 31) MediaRecorder(context) else @Suppress("DEPRECATION") MediaRecorder()
    grabador.setAudioSource(MediaRecorder.AudioSource.MIC) // de dónde: el micrófono
    grabador.setOutputFormat(MediaRecorder.OutputFormat.MPEG_4) // el contenedor: MP4
    grabador.setAudioEncoder(MediaRecorder.AudioEncoder.AAC) // el códec: AAC
    grabador.setOutputFile(archivoGrabacion(context).path) // adónde
    grabador.prepare()
    grabador.start()
    return grabador
}

// Para la grabación, cierra el archivo y libera el grabador
fun pararGrabacion(grabador: MediaRecorder) {
    grabador.stop()
    grabador.release()
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `File(context.filesDir, "grabacion.m4a")` | El archivo, en la carpeta privada de la app |
| `if (Build.VERSION.SDK_INT >= 31) MediaRecorder(context) else … MediaRecorder()` | El grabador, como lo crea cada versión de Android |
| `setAudioSource`, `setOutputFormat`, `setAudioEncoder` y `setOutputFile` | De dónde, en qué contenedor, con qué códec y adónde |
| `grabador.prepare()` y `grabador.start()` | Lo deja listo y empieza a grabar |
| `grabador.stop()` y `grabador.release()` | Para, cierra el archivo y libera el micrófono |

2. En `PantallaGrabadora`, cambia la línea de `hayGrabacion` y las funciones `grabar` y `parar` por las del desplegable.

<details>
<summary>Los cambios en <code>PantallaGrabadora</code></summary>

```kotlin
    var hayGrabacion by remember { mutableStateOf(archivoGrabacion(context).exists()) }
```

```kotlin
    fun grabar() {
        grabador = empezarGrabacion(context)
        estado = "Grabando…"
    }
    fun parar() {
        grabador?.let { pararGrabacion(it) }
        grabador = null
        hayGrabacion = true
        val kb = archivoGrabacion(context).length() / 1024
        estado = "Grabación: $kb KB"
    }
```

</details>

| Pieza | Qué hace |
|---|---|
| `grabador = empezarGrabacion(context)` | Empieza a grabar y guarda el grabador para pararlo después |
| `grabador?.let { pararGrabacion(it) }` | Para el grabador, si lo hay |
| `grabador = null` | Ya no se graba: el botón vuelve a decir **Grabar** |
| `archivoGrabacion(context).length() / 1024` | Lo que pesa la grabación, en KB |

3. En el emulador, activa el micrófono como dice la introducción (**⋯** > **Microphone** > **Virtual microphone uses host audio input**).
4. Pulsa ▶. Pulsa **Grabar**, di unas palabras durante tres segundos y pulsa **Parar**.

**Comprueba que…**

- al pulsar **Grabar**, sale `Grabando…` y el botón dice **Parar**; **Escuchar** está desactivado;
- al pulsar **Parar**, sale `Grabación: … KB` (en el emulador, unos pocos KB: 1 o 2 por segundo), el botón vuelve a **Grabar** y se activa **Escuchar**;

**Si falla…** Si la app se cierra al pulsar **Parar** justo después de **Grabar**, es que no ha dado tiempo a grabar nada: `stop()` falla sin sonido grabado. Graba al menos un segundo (en «Más práctica» se ve por qué).

---

## Paso 6 · El detalle: escuchar

**Qué se consigue.** Al pulsar **Escuchar**, suena la grabación y, al acabar, sale `Terminado`.

**Lo que hay que saber.**

- Es el mismo `MediaPlayer` de `sonido`, con el mismo ciclo: se crea, suena, avisa al acabar y se libera. Cambia de dónde sale el sonido: **`setDataSource(ruta)`** le da el archivo de la grabación, y **`prepare()`** lo lee y lo deja listo ([apartado 3](../apuntes.md#3-reproducir-un-sonido)). Con `res/raw`, `MediaPlayer.create` hacía las dos cosas.

**Qué hay que hacer.**

1. En `Grabadora.kt`, al final, añade `reproducirGrabacion`.

<details>
<summary><code>reproducirGrabacion</code>, en <code>Grabadora.kt</code></summary>

```kotlin
// Reproduce la grabación y llama a alTerminar cuando acaba
fun reproducirGrabacion(context: Context, alTerminar: () -> Unit) {
    val reproductor = MediaPlayer()
    reproductor.setDataSource(archivoGrabacion(context).path) // el archivo que se acaba de grabar
    reproductor.prepare()
    reproductor.setOnCompletionListener {
        it.release() // libera el reproductor: ya no hace falta
        alTerminar()
    }
    reproductor.start()
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `reproductor.setDataSource(archivoGrabacion(context).path)` | El sonido sale del archivo de la grabación |
| `reproductor.prepare()` | Lo lee y lo deja listo |
| `reproductor.setOnCompletionListener { … }` | Al acabar, libera el reproductor y avisa |
| `reproductor.start()` | Empieza a sonar |

2. En `PantallaGrabadora`, cambia la función `escuchar` por la del desplegable.

<details>
<summary><code>escuchar</code>, en <code>PantallaGrabadora</code></summary>

```kotlin
    fun escuchar() {
        estado = "Escuchando…"
        reproducirGrabacion(context) {
            estado = "Terminado"
        }
    }
```

</details>

3. Pulsa ▶ (con el micrófono del emulador activado). Graba unos segundos y pulsa **Escuchar**. Para parar la app, ■.

**Comprueba que…**

- al pulsar **Escuchar**, se oye la grabación por los altavoces del ordenador y sale `Escuchando…`; al acabar, `Terminado`;
- al cerrar la app (■) y volver a abrirla (▶), **Escuchar** está activo desde el principio y suena la última grabación.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No sale el diálogo del permiso | Ya estaba concedido o denegado: en *Información de la app* > *Permisos* > *Micrófono*, **Preguntar siempre** (paso 4) |
| La grabación pesa unos KB, pero al escucharla no se oye nada | El micrófono del emulador está apagado: **⋯** > **Microphone** > **Virtual microphone uses host audio input**; y en Windows, el acceso al micrófono permitido (introducción) |
| La app se cierra al pulsar **Parar** enseguida | `stop()` falla si no se ha grabado nada: graba al menos un segundo (paso 5) |
| La app se cierra al pulsar **Grabar** con `IllegalStateException` | La configuración no va en su orden: fuente, formato, códec y archivo, y después `prepare()` (paso 5) |
| Se queda en `Escuchando…` | No llega el aviso: falta `setOnCompletionListener` o la llamada a `alTerminar()` (paso 6) |
| `Unresolved reference` en un nombre | Falta su `import`: cursor encima y **Alt + Intro** |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `grabadora` está creado, con el permiso `RECORD_AUDIO` en el manifiesto (paso 1) |  |
| La vista previa del esqueleto muestra los paneles **Estado** y **Botones** (paso 2) |  |
| La vista previa muestra `Sin permiso de micrófono` y los dos botones, desactivados (paso 3) |  |
| En el emulador, la app pide el permiso y, al concederlo, sale `Listo` y se activa **Grabar** (paso 4) |  |
| Al grabar y parar, sale `Grabando…` y, al parar, `Grabación: … KB` (paso 5) |  |
| Al escuchar, se oye la grabación y sale `Terminado` (paso 6) |  |
| En `Grabadora.kt` se localizan la configuración del grabador, dónde se para y se libera, y de dónde sale el sonido al escuchar (pasos 5 y 6) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Mientras suena la grabación, los dos botones están desactivados: no se puede grabar ni volver a escuchar hasta que acaba.

**Pista.** La pantalla ya sabe si está sonando: lo dice su estado. `puedeGrabar` y `puedeEscuchar` son las dos condiciones que reciben los botones.

**Debe salir**, al pulsar **Escuchar**, los dos botones en gris mientras el texto dice `Escuchando…`, hasta `Terminado`; después, los dos activos.

<details>
<summary>Solución</summary>

En `PantallaGrabadora`, en la llamada a `Botones`:

```kotlin
            puedeGrabar = permiso && estado != "Escuchando…",
            puedeEscuchar = hayGrabacion && grabador == null && estado != "Escuchando…",
```

- Las piezas no cambian: solo reciben otras condiciones. Al cambiar el estado a `Escuchando…`, la pantalla se vuelve a dibujar con los botones desactivados; al llegar el aviso, `Terminado` los vuelve a activar.
- Sin el cambio, grabar mientras suena escribiría en el mismo archivo que se está leyendo.

</details>

---

## Más práctica

### 1. Parar sin haber grabado

Pulsa **Grabar** y, enseguida, **Parar**, lo más deprisa que puedas.

<details>
<summary>Explicación</summary>

La app se cierra. Falla el `stop()` de `pararGrabacion`: sin ningún sonido grabado, el archivo no se puede cerrar como un MP4 válido, y `MediaRecorder` lo avisa con una excepción, `RuntimeException`, que nadie captura ([apartado 13](../apuntes.md#13-grabar-audio)). Una app real la capturaría con `try`/`catch`, borraría el archivo y diría que la grabación es demasiado corta.

</details>

### 2. Dónde está la grabación

Con una grabación hecha, abre en Android Studio *View > Tool Windows > Device Explorer* y busca la carpeta `data/data/dam.grabadora/files`.

<details>
<summary>Explicación</summary>

Ahí está `grabacion.m4a`, con el tamaño que decía la app. Está en la **carpeta privada** de la app: ninguna otra app la ve, y se borra al desinstalarla. Con clic derecho > *Save As…* se copia al ordenador, y se puede abrir con cualquier reproductor: es un MP4 con sonido AAC, un formato estándar ([apartado 1](../apuntes.md#1-qué-es-una-aplicación-multimedia)). Para que la vieran las demás apps, se guardaría con `MediaStore` ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).

</details>

---

## Para ampliar

- **Otros ajustes de la grabación:** `setAudioSamplingRate` y `setAudioEncodingBitRate` (más calidad y más peso), `setMaxDuration` (un límite de tiempo) y `pause()` y `resume()` para pausar la grabación.
- **Cuánto dura:** `MediaMetadataRetriever` lee la duración de un archivo de sonido o de vídeo sin reproducirlo; o, al escuchar, `reproductor.duration`, en milisegundos.
- **Dónde consultar:** los [apuntes de la UD4](../apuntes.md), con las referencias a los libros al final.
