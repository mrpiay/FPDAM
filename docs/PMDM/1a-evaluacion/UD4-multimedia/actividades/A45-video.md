# PMDM · A45 · `video`

**Para descargar:** el [proyecto terminado](A45-video.zip), la carpeta `video`, para compararlo con el propio al final y para sacar de él el vídeo, `video.mp4`. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`video`** reproduce un vídeo corto que va dentro de la app, `video.mp4`: cinco segundos, sin sonido, de la miniapp [`animacion`](A42-animacion.md) grabada con el tema oscuro. Debajo del vídeo, su estado (`Vídeo: en pausa`) y un botón, **Reproducir**, que mientras se reproduce pasa a ser **Pausa**. Se hace en Kotlin con Compose, con Media3 (ExoPlayer).

![video en el emulador: el vídeo de la estrella sobre fondo oscuro, «Vídeo: reproduciendo» y el botón Pausa](../img/video.png)

El concepto es uno: **los estados del reproductor**. Un reproductor de vídeo pasa por *preparando*, *en pausa*, *reproduciendo* y *terminado* (o *error*), y **avisa con un evento** cada vez que cambia; la pantalla escucha esos avisos, guarda el estado y se dibuja según él ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)). La pieza, en su propio archivo, traduce el estado del reproductor a palabras; la pantalla crea el reproductor, lo escucha, lo muestra y lo libera al salir.

La pantalla se construye por niveles: primero el **esqueleto**, con sus piezas provisionales; después **las piezas** de verdad, el estado y el botón; y al final **el detalle**: el reproductor, su oyente y la superficie donde se ve el vídeo.

**El código no lleva los `import`.** Cuando un nombre sale en rojo, se pone el cursor encima y se pulsa **Alt + Intro** › **Import**: Android Studio añade la línea al principio del archivo. Si propone varias, se elige la que empieza por `androidx`.

Se da por hecho lo visto en la UD2, la UD3 (`sensores`: escuchar mientras se ve la pantalla) y [`sonido`](A41-sonido.md) (los medios de la app). Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Media3 1.11.1
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Desde que se abre la app, pasa esto, en este orden:

1. **Se crea el reproductor y se prepara:** abre `video.mp4`, lee su formato y prepara el decodificador. Estado: `preparando…`.
2. **Avisa de que está listo**, parado al principio. Estado: `en pausa`, y el botón **Reproducir** se activa.
3. **Se pulsa Reproducir.** Avisa: `reproduciendo`. El botón pasa a **Pausa**.
4. **Al llegar al final, avisa:** `terminado`. Si se pulsa **Reproducir** otra vez, vuelve al principio y empieza de nuevo.
5. **Al salir de la pantalla, el reproductor se libera.**

Si algo falla (el archivo no está, el formato no se puede decodificar), el reproductor avisa con un **error**, y la pantalla lo muestra como un estado más: la app no se cierra.

```
crear y preparar ──► preparando… ──► aviso: en pausa ──► Reproducir ──► aviso: reproduciendo ──► aviso: terminado
                                 └─► aviso: error (la pantalla lo muestra)
salir de la pantalla ──► liberar el reproductor
```

En la pantalla, al abrir la app y pulsar **Reproducir**, el texto de debajo del vídeo pasa, en este orden, por

```
Vídeo: preparando… ──► Vídeo: en pausa ──► Vídeo: reproduciendo ──► Vídeo: terminado
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `video` con Media3 y poner el vídeo

**Qué se consigue.** El proyecto `video`, con **Media3** y `video.mp4` en `res/raw`.

**Lo que hay que saber.**

- **Media3** es la biblioteca de Jetpack para reproducir audio y vídeo. Se añaden dos partes: **media3-exoplayer**, el reproductor, y **media3-ui-compose**, la superficie de Compose donde se dibuja el vídeo ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).
- Las dependencias se añaden con el asistente de Android Studio, *Project Structure*, que las escribe en `gradle/libs.versions.toml` (el catálogo de versiones) y en `app/build.gradle.kts`: no se escriben a mano.
- El vídeo va en `res/raw`, como el sonido en `sonido`: `R.raw.video` ([apartado 2](../apuntes.md#2-los-medios-de-la-app-assets-y-resraw)). `video.mp4` es un MP4 (*MPEG-4 Part 14*) con vídeo H.264 de 640 × 288 píxeles (20:9) y pesa unos 125 KB.
- **`targetSdk`**, en `app/build.gradle.kts`, es la versión de Android para la que está hecha la app. Con `37`, el que pone el asistente, el decodificador de vídeo del emulador de Android 17 falla y el reproductor da un error al preparar el vídeo; con `36`, funciona. Es un fallo del emulador, no de la app ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).

**Qué hay que hacer.**

1. Descarga [`A45-video.zip`](A45-video.zip) en *Descargas* y, en PowerShell:

   ```powershell
   Expand-Archive $HOME\Downloads\A45-video.zip -DestinationPath $HOME\Downloads\video
   ```

2. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `video`, Package name `dam.video`, Save location `C:\dam\pmdm\video`.
3. Abre *File > Project Structure… > Dependencies*, elige el módulo **app** y, en *Declared Dependencies*, pulsa **+** > **Library Dependency**. Escribe `androidx.media3:media3-exoplayer`, pulsa **Search**, elige la versión **1.11.1** y pulsa **OK**.
4. Repite el punto 3 con `androidx.media3:media3-ui-compose`, también en la versión 1.11.1. Al final, pulsa **OK** en *Project Structure*: Android Studio sincroniza el proyecto.
5. En `app/build.gradle.kts`, en `defaultConfig { }`, cambia `targetSdk = 37` por `targetSdk = 36` y pulsa **Sync Now**.
6. En la terminal de Android Studio (*View > Tool Windows > Terminal*), en `C:\dam\pmdm\video`:

   ```powershell
   New-Item -ItemType Directory app\src\main\res\raw
   Copy-Item $HOME\Downloads\video\video\app\src\main\res\raw\video.mp4 app\src\main\res\raw
   ```

**Comprueba que…** en `app/build.gradle.kts` están `implementation(libs.androidx.media3.exoplayer)`, `implementation(libs.androidx.media3.ui.compose)` y `targetSdk = 36`; `app > res > raw > video.mp4` está en el panel *Project*; y al elegir el Pixel 9 en la lista de dispositivos y pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 2 · La pieza de los estados

**Qué se consigue.** `EstadoVideo.kt`: la función `estadoVideo`, que dice en palabras en qué estado está el reproductor.

**Lo que hay que saber.**

- El estado de ExoPlayer son tres datos: **`playbackState`** (`Player.STATE_IDLE`, `STATE_BUFFERING` mientras prepara, `STATE_READY` cuando está listo, `STATE_ENDED` al final), **`isPlaying`** y **`playerError`**, una `PlaybackException` o `null` ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).
- `errorCodeName` es el nombre del error: `ERROR_CODE_IO_FILE_NOT_FOUND`, `ERROR_CODE_DECODING_FAILED`…
- El orden de las preguntas importa: un `when` sin argumento se queda con la primera condición que se cumple. El error va primero, porque puede llegar en cualquier estado; y `terminado`, antes que `en pausa`, porque al final el reproductor también está parado.

**Qué hay que hacer.**

En `dam.video` (clic derecho > *New > Kotlin Class/File > File*), crea `EstadoVideo.kt` con el contenido del desplegable. Para `Player`, elige `androidx.media3.common.Player`.

<details>
<summary><code>app/src/main/java/dam/video/EstadoVideo.kt</code></summary>

```kotlin
package dam.video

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

</details>

| Pieza | Qué hace |
|---|---|
| `error != null -> "error: ${error.errorCodeName}"` | Si hay error, eso es lo primero |
| `estado == Player.STATE_ENDED -> "terminado"` | Ha llegado al final |
| `reproduciendo -> "reproduciendo"` | Reproduciendo |
| `estado == Player.STATE_READY -> "en pausa"` | Preparado y parado |
| `else -> "preparando…"` | Lo demás: todavía preparando |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 3 · El esqueleto de la pantalla

**Qué se consigue.** `PantallaVideo`, con sus tres piezas, `Superficie`, `Estado` y `BotonReproducir`, todavía provisionales: un panel gris con su nombre. Se ve en la vista previa.

**Lo que hay que saber.**

- La pantalla guarda el estado, en palabras: empieza en `preparando…`. Las piezas reciben lo que necesitan y avisan de lo que pasa ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)): `Estado` recibe el texto; `BotonReproducir`, el estado (para saber qué decir y si está activo), y avisa con `onPulsar`.
- `Superficie` todavía no recibe nada: recibirá el reproductor en el paso 5, cuando exista.
- **`@Preview`** dibuja una función de Compose en el panel de diseño (*Split* o *Design*, arriba a la derecha del editor), sin ejecutar la app.

**Qué hay que hacer.**

1. En `MainActivity.kt`, borra `Greeting` y `GreetingPreview` y, dentro del `Scaffold`, cambia `Greeting(…)` por `PantallaVideo(modifier = Modifier.padding(innerPadding))`.
2. Debajo de la clase `MainActivity`, añade el contenido del desplegable e importa lo que salga en rojo (`Color` es el de `androidx.compose.ui.graphics`).

<details>
<summary>El esqueleto, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: el vídeo, su estado y el botón. Crea el reproductor, lo escucha y lo libera al salir
@Composable
fun PantallaVideo(modifier: Modifier = Modifier) {
    var estado by remember { mutableStateOf("preparando…") }
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Superficie()
        Estado(texto = estado)
        BotonReproducir(estado = estado, onPulsar = { })
    }
}

// La superficie donde se dibuja el vídeo
@Composable
fun Superficie() {
    Provisional("Superficie", Modifier.fillMaxWidth().aspectRatio(20f / 9f))
}

// El estado del vídeo, en palabras
@Composable
fun Estado(texto: String) {
    Provisional("Estado")
}

// El botón: Pausa mientras reproduce y Reproducir si no; desactivado mientras se prepara
@Composable
fun BotonReproducir(estado: String, onPulsar: () -> Unit) {
    Provisional("BotonReproducir")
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
fun PantallaVideoPreview() {
    VideoTheme {
        PantallaVideo()
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var estado by remember { mutableStateOf("preparando…") }` | El estado del vídeo, en palabras |
| `Superficie()` | Donde se verá el vídeo, con la proporción del vídeo, 20:9 |
| `Estado(texto = estado)` | Muestra el estado |
| `BotonReproducir(estado = estado, onPulsar = { … })` | El botón; lo de las llaves es lo que pasa al pulsarlo |

**Comprueba que…** la vista previa muestra un panel gris ancho, **Superficie**, y debajo los paneles **Estado** y **BotonReproducir**.

---

## Paso 4 · Las piezas: el estado y el botón

**Qué se consigue.** `Estado` y `BotonReproducir` de verdad. `Superficie` sigue provisional hasta el paso 5.

**Lo que hay que saber.**

- El botón lee el estado para dos cosas: el texto (**Pausa** mientras reproduce, **Reproducir** si no) y si está activo (`enabled`): mientras se prepara, no se puede pulsar ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).

**Qué hay que hacer.**

Sustituye `Estado` y `BotonReproducir` por los del desplegable.

<details>
<summary>Las piezas, en <code>MainActivity.kt</code></summary>

```kotlin
// El estado del vídeo, en palabras
@Composable
fun Estado(texto: String) {
    Text("Vídeo: $texto")
}

// El botón: Pausa mientras reproduce y Reproducir si no; desactivado mientras se prepara
@Composable
fun BotonReproducir(estado: String, onPulsar: () -> Unit) {
    Button(enabled = estado != "preparando…", onClick = onPulsar) {
        Text(if (estado == "reproduciendo") "Pausa" else "Reproducir")
    }
}
```

</details>

**Comprueba que…** la vista previa muestra el panel **Superficie**, `Vídeo: preparando…` y el botón **Reproducir**, desactivado.

---

## Paso 5 · El detalle: el reproductor y su oyente

**Qué se consigue.** La pantalla crea el reproductor, lo escucha y lo libera al salir; el vídeo se ve en la superficie y el botón lo pone en marcha y lo para.

**Lo que hay que saber.**

- **`ExoPlayer.Builder(context).build()`** crea el reproductor; **`setMediaItem`** le da el vídeo, con la dirección de un recurso de la app (`android.resource://dam.video/` y el número de `R.raw.video`), y **`prepare()`** lo empieza a preparar. Va dentro de `remember`: se crea una vez, no en cada recomposición ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).
- Un **`Player.Listener`** recibe los cambios del reproductor; **`onEvents`** se ejecuta después de cada grupo de cambios. Con `estadoVideo` se traduce a palabras, que pasan a ser el estado de la pantalla.
- **`DisposableEffect`**, como en `sensores`: al mostrarse, registra el oyente (`addListener`); al quitarse, **`onDispose`** libera el reproductor (`release()`), y con él el oyente.
- **`PlayerSurface`** es la superficie donde se dibuja el vídeo; `Superficie` la recibe ahora, con el reproductor.
- El botón: si reproduce, `pause()`; si no, `play()`, y si había terminado (`STATE_ENDED`), antes `seekTo(0)`, al principio. Lo hace `alternar`.
- Crear el reproductor necesita una app en marcha, y la vista previa de Android Studio no la tiene: desde este paso, la pantalla se prueba en el emulador.

**Qué hay que hacer.**

1. Sustituye `PantallaVideo` y `Superficie` por las del desplegable, y añade `crearReproductor` y `alternar` debajo de `PantallaVideo`.

<details>
<summary><code>PantallaVideo</code>, <code>crearReproductor</code>, <code>alternar</code> y <code>Superficie</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: el vídeo, su estado y el botón. Crea el reproductor, lo escucha y lo libera al salir
@Composable
fun PantallaVideo(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var estado by remember { mutableStateOf("preparando…") }
    val video = remember { crearReproductor(context) } // se crea una vez, no en cada recomposición
    // El oyente recibe cada cambio del reproductor; al salir, se libera el reproductor
    DisposableEffect(Unit) {
        val oyente = object : Player.Listener {
            override fun onEvents(player: Player, events: Player.Events) {
                estado = estadoVideo(player.playbackState, player.isPlaying, player.playerError)
            }
        }
        video.addListener(oyente)
        onDispose { video.release() }
    }
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Superficie(video = video)
        Estado(texto = estado)
        BotonReproducir(estado = estado, onPulsar = { alternar(video) })
    }
}

// El reproductor, con el vídeo de res/raw; prepare() lo empieza a cargar
fun crearReproductor(context: Context): ExoPlayer {
    val video = ExoPlayer.Builder(context).build()
    video.setMediaItem(MediaItem.fromUri("android.resource://${context.packageName}/${R.raw.video}"))
    video.prepare()
    return video
}

// Pausa si reproduce; si no, reproduce, desde el principio si había terminado
fun alternar(video: ExoPlayer) {
    if (video.isPlaying) {
        video.pause()
    } else {
        if (video.playbackState == Player.STATE_ENDED) video.seekTo(0) // otra vez desde el principio
        video.play()
    }
}

// La superficie donde se dibuja el vídeo; el de la app es de 640 × 288 (20:9)
@Composable
fun Superficie(video: Player) {
    PlayerSurface(player = video, modifier = Modifier.fillMaxWidth().aspectRatio(20f / 9f))
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `remember { crearReproductor(context) }` | El reproductor, con el vídeo de `res/raw`, preparándose; se crea una vez |
| `object : Player.Listener { override fun onEvents(…) { … } }` | El oyente: se ejecuta con cada cambio del reproductor |
| `video.addListener(oyente)` y `onDispose { video.release() }` | Escucha mientras se ve la pantalla; al salir, libera el reproductor |
| `PlayerSurface(player = video, …)` | Donde se dibuja el vídeo |
| `if (video.playbackState == Player.STATE_ENDED) video.seekTo(0)` | Si había terminado, al principio |

2. Borra `PantallaVideoPreview` y `Provisional`: ya no hacen falta.
3. Pulsa ▶. Espera a que salga `Vídeo: en pausa`, pulsa **Reproducir** y deja que llegue al final. Pulsa **Reproducir** otra vez y, a mitad, **Pausa**. Para parar la app, ■.

**Comprueba que…**

- al abrirse la app sale `Vídeo: preparando…` y, enseguida, `Vídeo: en pausa`;
- al pulsar **Reproducir**, el vídeo se ve, sale `Vídeo: reproduciendo` y el botón dice **Pausa**, como en la imagen de la introducción; al final, `Vídeo: terminado`, y el botón vuelve a decir **Reproducir**;
- al pulsar **Reproducir** otra vez, empieza desde el principio (puede salir un momento `Vídeo: preparando…`, mientras vuelve al principio), y con **Pausa** se para, con `Vídeo: en pausa`.

**Si falla…** Si sale `Vídeo: error: ERROR_CODE_DECODING_FAILED`, `targetSdk` sigue en 37 (paso 1).

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `Vídeo: error: ERROR_CODE_DECODING_FAILED` | `targetSdk` sigue en 37: ponlo en 36 (paso 1) |
| `Unresolved reference 'video'` en `R.raw.video` | `video.mp4` no está en `app\src\main\res\raw` (paso 1) |
| Se queda en `Vídeo: preparando…` | El primer vídeo tarda unos segundos en el emulador; si no cambia, falta `addListener` (paso 5) |
| El vídeo se ve, pero el texto no cambia | Falta `estado = nuevo` dentro del oyente (paso 5) |
| Al pulsar **Reproducir** tras el final no pasa nada | Falta volver al principio: `seekTo(0)` en `alternar` (paso 5) |
| `Unresolved reference 'PlayerSurface'` | Falta `media3-ui-compose` o la sincronización (paso 1) |
| La vista previa falla con un error al dibujar | Queda `PantallaVideoPreview` con el reproductor: bórrala (paso 5) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `video` está creado, con Media3, `targetSdk = 36` y `video.mp4` en `res/raw` (paso 1) |  |
| `EstadoVideo.kt` compila (paso 2) |  |
| La vista previa del esqueleto muestra los paneles **Superficie**, **Estado** y **BotonReproducir** (paso 3) |  |
| La vista previa muestra `Vídeo: preparando…` y el botón desactivado (paso 4) |  |
| En el emulador, el vídeo se reproduce hasta el final, vuelve a empezar y se pausa, y el texto de debajo muestra cada estado (paso 5) |  |
| Se localizan dónde se crea el reproductor, su oyente y dónde se libera (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** El vídeo se repite sin parar: al llegar al final, vuelve a empezar solo, y nunca pasa a `terminado`.

**Pista.** ExoPlayer sabe repetir, con su modo de repetición, `repeatMode`. Se dice una vez, al crear el reproductor.

**Debe salir**, tras pulsar **Reproducir** y esperar quince segundos, `Vídeo: reproduciendo`, sin pasar nunca por `Vídeo: terminado`; el vídeo se ve tres veces seguidas.

<details>
<summary>Solución</summary>

En `crearReproductor`, antes de `prepare()`:

```kotlin
    video.repeatMode = Player.REPEAT_MODE_ONE // al final, vuelve a empezar
```

- Con la repetición, el reproductor no llega al estado de terminado: al acabar, vuelve al principio y sigue reproduciendo. El botón **Pausa** sigue funcionando.
- `REPEAT_MODE_ONE` repite el vídeo que hay; `REPEAT_MODE_ALL` repetiría una lista de vídeos entera.

</details>

---

## Más práctica

### 1. Un error del reproductor

En `app/build.gradle.kts`, vuelve a poner `targetSdk = 37`, pulsa **Sync Now** y ▶. Después, déjalo como estaba.

<details>
<summary>Explicación</summary>

Sale `Vídeo: error: ERROR_CODE_DECODING_FAILED`: el archivo está, pero el decodificador del emulador falla. La app **no se cierra**: el error llega como un estado más, y la pantalla lo muestra. Es lo que pide el control de errores de un reproductor ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).

</details>

### 2. Salir con el vídeo en marcha

Pulsa **Reproducir** y, mientras se ve, vuelve a la pantalla de inicio del emulador (el botón de inicio). Vuelve a abrir la app desde las recientes.

<details>
<summary>Explicación</summary>

El vídeo sigue aunque no se vea: la actividad no se destruye al ir a la pantalla de inicio, la pantalla sigue en la composición y el reproductor, vivo. Si se vuelve cuando ya han pasado los cinco segundos, pone `Vídeo: terminado`: ha acabado mientras la app estaba fuera. Para pararlo al salir habría que escuchar el ciclo de vida (`onStop`, [UD2, apartado 4](../../UD2-aplicaciones-e-interfaces/apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)) y llamar a `pause()`.

</details>

---

## Para ampliar

- **Vídeo de Internet:** `MediaItem.fromUri("https://…")`, con el permiso `INTERNET`. El reproductor descarga y reproduce a la vez (*streaming*).
- **Los botones de siempre:** el `PlayerView` de media3-ui (con `AndroidView` en Compose, como la vista previa de [`camara`](A44-camara.md)) trae los controles de reproducción, la barra de progreso y el botón de pantalla completa.
- **Dónde consultar:** los [apuntes de la UD4](../apuntes.md), con las referencias a los libros al final.
