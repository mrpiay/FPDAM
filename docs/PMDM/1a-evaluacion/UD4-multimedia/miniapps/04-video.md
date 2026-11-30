# PMDM · Miniapp · video

**Para descargar:** los [proyectos terminados](video.zip), con las carpetas `video-flutter` y `video-android`, para compararlos con los propios al final y para sacar de ellos el vídeo, `video.mp4`. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`video`** reproduce un vídeo corto que va dentro de la app, `video.mp4`: cinco segundos, sin sonido, de la miniapp [`animacion`](02-animacion.md) grabada con el tema oscuro. Debajo del vídeo, su estado (`Vídeo: en pausa`) y un botón, **Reproducir**, que mientras se reproduce pasa a ser **Pausa**. Se hace dos veces: **`video-flutter`**, con el paquete video_player, y **`video-android`**, con Media3 (ExoPlayer).

| `video-flutter`, reproduciendo | `video-android`, reproduciendo |
|---|---|
| ![video-flutter en el emulador: el vídeo de la estrella sobre fondo oscuro, «Vídeo: reproduciendo» y el botón Pausa](../img/video-flutter.png) | ![video-android en el emulador: el vídeo de la estrella sobre fondo oscuro, «Vídeo: reproduciendo» y el botón Pausa](../img/video-android.png) |

El concepto es uno: **los estados del reproductor**. Un reproductor de vídeo pasa por *preparando*, *en pausa*, *reproduciendo* y *terminado* (o *error*), y **avisa con un evento** cada vez que cambia; la pantalla escucha esos avisos, guarda el estado y se dibuja según él ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)). La pieza, en su propio archivo, traduce el estado del reproductor a palabras; la pantalla crea el reproductor, lo escucha, lo muestra y lo libera al salir.

Se da por hecho lo visto en la UD2, la UD3 (`sensores`: escuchar mientras se ve la pantalla) y [`sonido`](01-sonido.md) (los medios de la app). Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), video_player 2.14.1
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

En la consola, al abrir la app y pulsar **Reproducir**, salen, en este orden,

```
pantalla: preparando…
vídeo: en pausa
pantalla: en pausa
toque: reproducir
vídeo: reproduciendo
pantalla: reproduciendo
vídeo: terminado
pantalla: terminado
```

En `video-flutter`, justo antes de `vídeo: terminado` sale también `vídeo: en pausa`: video_player avisa primero de que ha dejado de reproducir y, después, de que ha terminado ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `video-flutter` y poner el vídeo

**Qué se consigue.** El proyecto `video-flutter`, con el paquete **video_player** y `video.mp4` en su carpeta `assets`.

**Lo que hay que saber.**

- **video_player** reproduce vídeo desde los `assets`, un archivo o una URL (*Uniform Resource Locator*). En Android usa por debajo el mismo reproductor que `video-android`, ExoPlayer ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).
- Como `ding.wav` en `sonido`, el vídeo se declara en `pubspec.yaml` ([apartado 2](../apuntes.md#2-los-medios-de-la-app-assets-y-resraw)). `video.mp4` es un MP4 (*MPEG-4 Part 14*) con vídeo H.264 de 640 × 288 píxeles (20:9) y pesa unos 125 KB.

**Qué hay que hacer.**

1. Descarga [`video.zip`](video.zip) en *Descargas* y, en PowerShell:

   ```powershell
   Expand-Archive $HOME\Downloads\video.zip -DestinationPath $HOME\Downloads\video
   cd C:\dam\pmdm
   flutter create --org dam --project-name video_flutter --platforms android video-flutter
   cd video-flutter
   flutter pub add video_player
   New-Item -ItemType Directory assets
   Copy-Item $HOME\Downloads\video\video-flutter\assets\video.mp4 assets
   code .
   ```

2. Crea `.vscode/settings.json` como en `hola-flutter` y recarga VS Code.
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="video_flutter"` por `android:label="video-flutter"`.
4. En `pubspec.yaml`, debajo de `uses-material-design: true`, añade:

   ```yaml
     # El vídeo de la app: va dentro del APK
     assets:
       - assets/video.mp4
   ```

**Comprueba que…** `assets/video.mp4` está en el Explorador de VS Code, `video_player:` en `pubspec.yaml`, y `flutter analyze` dice `No issues found!`.

---

## Paso 2 · La pieza de los estados

**Qué se consigue.** `lib/estado_video.dart`: la función `estadoVideo`, que dice en palabras en qué estado está el reproductor.

**Lo que hay que saber.**

- El estado de un reproductor de video_player es su **`value`**, un `VideoPlayerValue` con, entre otros, `hasError` (y `errorDescription`), `isInitialized` (ya está preparado), `isCompleted` (ha llegado al final) e `isPlaying` ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).
- El orden de las preguntas importa: primero el error, que puede pasar en cualquier momento; después si está preparado; después si ha terminado, y por último si reproduce.
- Al ser una función sin pantalla ni reproductor, se puede probar en el ordenador.

**Qué hay que hacer.**

En `lib`, crea `estado_video.dart` con el contenido del desplegable.

<details>
<summary><code>lib/estado_video.dart</code></summary>

```dart
import 'package:video_player/video_player.dart';

// El estado del reproductor, en palabras, a partir de su valor: si hay error, si está preparado,
// si ha terminado y si está reproduciendo
String estadoVideo(VideoPlayerValue valor) {
  if (valor.hasError) return 'error: ${valor.errorDescription}';
  if (!valor.isInitialized) return 'preparando…';
  if (valor.isCompleted) return 'terminado';
  if (valor.isPlaying) return 'reproduciendo';
  return 'en pausa';
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `if (valor.hasError) return 'error: …';` | Si hay error, eso es lo primero |
| `if (!valor.isInitialized) return 'preparando…';` | Todavía preparando |
| `if (valor.isCompleted) return 'terminado';` | Ha llegado al final |
| `if (valor.isPlaying) return 'reproduciendo';` | Reproduciendo |
| `return 'en pausa';` | Preparado y parado |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla

**Qué se consigue.** La pantalla con el vídeo, su estado y el botón.

**Lo que hay que saber.**

- **`VideoPlayerController.asset('assets/video.mp4')`** crea el reproductor. **`initialize()`** lo prepara y es un `Future`: si el vídeo no se puede abrir, lanza una **excepción**. Como el error también llega como estado (`hasError`), la excepción solo se recoge, con `catchError`, para que no quede sin tratar.
- **`addListener`** da la función que se ejecuta **cada vez que cambia algo** en el reproductor: es el oyente de sus eventos. Avisa muchas veces (también cuando avanza la posición); la pantalla solo llama a `setState` cuando cambia el estado en palabras.
- Como el acelerómetro en `sensores`, el reproductor se crea con la pantalla y se libera en **`dispose`** ([UD3, apartado 7](../../UD3-persistencia-y-servicios/apuntes.md#7-sensores)).
- **`VideoPlayer(_video)`** es el widget donde se dibuja el vídeo, dentro de un **`AspectRatio`** de 20:9, la proporción del vídeo.
- Al pulsar el botón: si reproduce, `pause()`; si no, `play()`, y si ya había terminado, antes **`seekTo(Duration.zero)`** lo lleva al principio. El botón está desactivado (`onPressed: null`) mientras se prepara.
- La prueba comprueba `estadoVideo` con valores hechos a mano: en el ordenador no hay reproductor.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';
import 'package:video_player/video_player.dart';

import 'estado_video.dart';

// video-flutter: reproduce un vídeo corto incluido en la app
void main() {
  runApp(const MaterialApp(
    title: 'video-flutter',
    home: PantallaVideo(),
  ));
}

class PantallaVideo extends StatefulWidget {
  const PantallaVideo({super.key});

  @override
  State<PantallaVideo> createState() => _PantallaVideoState();
}

class _PantallaVideoState extends State<PantallaVideo> {
  final _video = VideoPlayerController.asset('assets/video.mp4'); // el reproductor
  String _estado = 'preparando…';

  @override
  void initState() {
    super.initState();
    // El reproductor avisa cada vez que cambia: preparado, reproduce, termina, error
    _video.addListener(() {
      final nuevo = estadoVideo(_video.value);
      if (nuevo != _estado) {
        debugPrint('vídeo: $nuevo');
        setState(() => _estado = nuevo);
      }
    });
    // Carga el vídeo. Si falla, initialize lanza una excepción; el error ya llega como estado
    // (hasError) al oyente, así que aquí solo se recoge, para que no quede sin tratar
    _video.initialize().catchError((_) {});
  }

  @override
  void dispose() {
    _video.dispose(); // libera el reproductor
    super.dispose();
  }

  Future<void> _alternar() async {
    debugPrint('toque: ${_video.value.isPlaying ? 'pausa' : 'reproducir'}');
    if (_video.value.isPlaying) {
      await _video.pause();
    } else {
      if (_video.value.isCompleted) await _video.seekTo(Duration.zero); // otra vez desde el principio
      await _video.play();
    }
  }

  @override
  Widget build(BuildContext context) {
    debugPrint('pantalla: $_estado');
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            // Donde se dibuja el vídeo; el de la app es de 640 × 288 (20:9)
            AspectRatio(aspectRatio: 20 / 9, child: VideoPlayer(_video)),
            Text('Vídeo: $_estado'),
            FilledButton(
              onPressed: _video.value.isInitialized ? _alternar : null,
              child: Text(_video.value.isPlaying ? 'Pausa' : 'Reproducir'),
            ),
          ],
        ),
      ),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `final _video = VideoPlayerController.asset('assets/video.mp4');` | El reproductor, con el vídeo de `assets` |
| `_video.addListener(() { … })` | El oyente: se ejecuta con cada cambio del reproductor |
| `if (nuevo != _estado) { … setState(…) }` | Solo vuelve a dibujar si cambia el estado |
| `_video.initialize().catchError((_) {});` | Lo prepara; si falla, el error llega como estado |
| `_video.dispose();` | Libera el reproductor al quitar la pantalla |
| `if (_video.value.isCompleted) await _video.seekTo(Duration.zero);` | Si había terminado, al principio |
| `AspectRatio(aspectRatio: 20 / 9, child: VideoPlayer(_video))` | Donde se dibuja el vídeo |

2. Sustituye `test/widget_test.dart` por el del desplegable.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:video_player/video_player.dart';

import 'package:video_flutter/estado_video.dart';

// Comprueba los estados, sin reproductor: en el ordenador no hay vídeo de Android
void main() {
  test('los estados del reproductor', () {
    const tres = Duration(seconds: 3);
    expect(estadoVideo(VideoPlayerValue.uninitialized()), 'preparando…');
    expect(estadoVideo(const VideoPlayerValue(duration: tres, isInitialized: true)), 'en pausa');
    expect(
      estadoVideo(const VideoPlayerValue(duration: tres, isInitialized: true, isPlaying: true)),
      'reproduciendo',
    );
    expect(
      estadoVideo(const VideoPlayerValue(duration: tres, isInitialized: true, isCompleted: true)),
      'terminado',
    );
    expect(estadoVideo(VideoPlayerValue.erroneous('no se puede abrir')), 'error: no se puede abrir');
  });
}
```

</details>

3. `flutter analyze` y `flutter test`, y ejecuta la app en el Pixel 9 (**Stop** y **Run** si ya estaba abierta).
4. Espera a que ponga `Vídeo: en pausa`, pulsa **Reproducir** y deja que llegue al final. Después, pulsa **Reproducir** otra vez y, a mitad, **Pausa**.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al abrirse la app sale `Vídeo: preparando…` y, en unos segundos, `Vídeo: en pausa`, con el primer fotograma del vídeo;
- al pulsar **Reproducir**, la estrella del vídeo crece y encoge, sale `Vídeo: reproduciendo` y el botón dice **Pausa**, como en la imagen de la introducción; a los cinco segundos, `Vídeo: terminado`; en la *Debug Console*, los mensajes del flujo, en orden;
- al pulsar **Reproducir** otra vez, el vídeo empieza desde el principio, y con **Pausa** se para donde va, con `vídeo: en pausa`.

**Si falla…** Si sale `Vídeo: error: …`, el vídeo no está en `assets` o no está declarado en `pubspec.yaml` (paso 1).

---

## Paso 4 · Crear `video-android` y poner el vídeo

**Qué se consigue.** El proyecto `video-android`, con **Media3** y `video.mp4` en `res/raw`.

**Lo que hay que saber.**

- **Media3** es la biblioteca de Jetpack para reproducir audio y vídeo. Se añaden dos partes: **media3-exoplayer**, el reproductor, y **media3-ui-compose**, la superficie de Compose donde se dibuja el vídeo ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).
- El vídeo va en `res/raw`, como el sonido en `sonido-android`: `R.raw.video`.
- **`targetSdk`**, en `app/build.gradle.kts`, es la versión de Android para la que está hecha la app. Con `37`, el que pone el asistente, el decodificador de vídeo del emulador de Android 17 falla y el reproductor da un error al preparar el vídeo; con `36`, funciona. Es un fallo del emulador, no de la app ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `video-android`, Package name `dam.video`, Save location `C:\dam\pmdm\video-android`.
2. En `gradle/libs.versions.toml`, al final de `[versions]`:

   ```toml
   media3 = "1.11.1"
   ```

   Y al final de `[libraries]`:

   ```toml
   androidx-media3-exoplayer = { group = "androidx.media3", name = "media3-exoplayer", version.ref = "media3" }
   androidx-media3-ui-compose = { group = "androidx.media3", name = "media3-ui-compose", version.ref = "media3" }
   ```

3. En `app/build.gradle.kts`, dentro de `dependencies { }`, debajo de `implementation(libs.androidx.lifecycle.runtime.ktx)`:

   ```kotlin
   implementation(libs.androidx.media3.exoplayer)
   implementation(libs.androidx.media3.ui.compose)
   ```

   y, en `defaultConfig { }`, cambia `targetSdk = 37` por:

   ```kotlin
   targetSdk = 36 // con 37, el decodificador de vídeo del emulador de Android 17 falla
   ```

4. Pulsa **Sync Now**.
5. En la terminal de Android Studio, en `C:\dam\pmdm\video-android`:

   ```powershell
   New-Item -ItemType Directory app\src\main\res\raw
   Copy-Item $HOME\Downloads\video\video-android\app\src\main\res\raw\video.mp4 app\src\main\res\raw
   ```

**Comprueba que…** el *Gradle sync* termina sin errores, `app > res > raw > video.mp4` está en el panel *Project*, y al pulsar ▶ el emulador muestra **Hello Android!**.

---

## Paso 5 · La pieza de los estados

**Qué se consigue.** `EstadoVideo.kt`: la misma función, `estadoVideo`, con los estados de Media3.

**Lo que hay que saber.**

- El estado de ExoPlayer son tres datos: **`playbackState`** (`Player.STATE_IDLE`, `STATE_BUFFERING` mientras prepara, `STATE_READY` cuando está listo, `STATE_ENDED` al final), **`isPlaying`** y **`playerError`**, una `PlaybackException` o `null` ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).
- `errorCodeName` es el nombre del error: `ERROR_CODE_IO_FILE_NOT_FOUND`, `ERROR_CODE_DECODING_FAILED`…
- Las preguntas van en el mismo orden que en Flutter, con un `when` sin argumento: se queda con la primera condición que se cumple.

**Qué hay que hacer.**

En `dam.video`, crea `EstadoVideo.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/video/EstadoVideo.kt</code></summary>

```kotlin
package dam.video

import androidx.media3.common.PlaybackException
import androidx.media3.common.Player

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

## Paso 6 · La pantalla

**Qué se consigue.** La pantalla de Compose, con el reproductor, su oyente y la superficie del vídeo.

**Lo que hay que saber.**

- **`ExoPlayer.Builder(context).build()`** crea el reproductor; **`setMediaItem`** le da el vídeo, con la dirección de un recurso de la app (`android.resource://dam.video/` y el número de `R.raw.video`), y **`prepare()`** lo prepara. Va dentro de `remember`: se crea una vez, no en cada recomposición ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).
- Un **`Player.Listener`** recibe los cambios del reproductor; **`onEvents`** se ejecuta después de cada grupo de cambios. Como en Flutter, solo se cambia el estado si cambia en palabras.
- **`DisposableEffect`**, como en `sensores-android`: al mostrarse, registra el oyente (`addListener`); al quitarse, **`onDispose`** libera el reproductor (`release()`), y con él el oyente.
- **`PlayerSurface`** es la superficie donde se dibuja el vídeo, con `aspectRatio(20f / 9f)`.
- El botón: si reproduce, `pause()`; si no, `play()`, y si había terminado (`STATE_ENDED`), antes `seekTo(0)`. Está desactivado (`enabled = …`) mientras se prepara.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/video/MainActivity.kt</code></summary>

```kotlin
package dam.video

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.media3.common.MediaItem
import androidx.media3.common.Player
import androidx.media3.exoplayer.ExoPlayer
import androidx.media3.ui.compose.PlayerSurface
import dam.video.ui.theme.VideoandroidTheme

// video-android: reproduce un vídeo corto incluido en la app
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            VideoandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaVideo(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaVideo(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var estado by remember { mutableStateOf("preparando…") }
    // El reproductor, con el vídeo de res/raw; prepare() lo carga
    val video = remember {
        ExoPlayer.Builder(context).build().apply {
            setMediaItem(MediaItem.fromUri("android.resource://${context.packageName}/${R.raw.video}"))
            prepare()
        }
    }
    // El oyente recibe cada cambio del reproductor; al salir, se libera el reproductor
    DisposableEffect(Unit) {
        val oyente = object : Player.Listener {
            override fun onEvents(player: Player, events: Player.Events) {
                val nuevo = estadoVideo(player.playbackState, player.isPlaying, player.playerError)
                if (nuevo != estado) {
                    Log.d("video", "vídeo: $nuevo")
                    estado = nuevo
                }
            }
        }
        video.addListener(oyente)
        onDispose { video.release() }
    }
    Log.d("video", "pantalla: $estado")
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        // La superficie donde se dibuja el vídeo; el de la app es de 640 × 288 (20:9)
        PlayerSurface(player = video, modifier = Modifier.fillMaxWidth().aspectRatio(20f / 9f))
        Text("Vídeo: $estado")
        Button(enabled = estado != "preparando…", onClick = {
            Log.d("video", "toque: ${if (video.isPlaying) "pausa" else "reproducir"}")
            if (video.isPlaying) video.pause() else {
                if (video.playbackState == Player.STATE_ENDED) video.seekTo(0) // otra vez desde el principio
                video.play()
            }
        }) {
            Text(if (estado == "reproduciendo") "Pausa" else "Reproducir")
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `ExoPlayer.Builder(context).build().apply { setMediaItem(…); prepare() }` | El reproductor, con el vídeo de `res/raw`, preparándose |
| `object : Player.Listener { override fun onEvents(…) { … } }` | El oyente: se ejecuta con cada cambio del reproductor |
| `video.addListener(oyente)` y `onDispose { video.release() }` | Escucha mientras se ve la pantalla; al salir, libera el reproductor |
| `PlayerSurface(player = video, …)` | Donde se dibuja el vídeo |
| `if (video.playbackState == Player.STATE_ENDED) video.seekTo(0)` | Si había terminado, al principio |

2. Pulsa ▶ y abre **Logcat** con el filtro `tag:video`.
3. Haz lo mismo que en el paso 3, desde el punto 4.

**Comprueba que…**

- al abrirse la app sale `Vídeo: preparando…` y, enseguida, `Vídeo: en pausa`;
- al pulsar **Reproducir**, el vídeo se ve, sale `Vídeo: reproduciendo` y el botón dice **Pausa**, como en la imagen de la introducción; al final, `Vídeo: terminado`; en Logcat, los mensajes del flujo, en orden;
- al pulsar **Reproducir** otra vez, empieza desde el principio (en Logcat sale un momento `vídeo: preparando…`, mientras vuelve al principio), y con **Pausa** se para, con `vídeo: en pausa`.

**Si falla…** Si sale `Vídeo: error: ERROR_CODE_DECODING_FAILED`, `targetSdk` sigue en 37 (paso 4).

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que los dos reproductores tienen los mismos estados y avisan igual.

**Lo que hay que saber.**

- En las dos, el reproductor se crea con la pantalla, avisa a un oyente en cada cambio y se libera al salir; la pantalla se dibuja según el estado ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).

**Qué hay que hacer.**

1. Abre a la vez `estado_video.dart` y `EstadoVideo.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `video-flutter` | `video-android` |
|---|---|---|
| El reproductor | `VideoPlayerController.asset(…)` (ExoPlayer por debajo) | `ExoPlayer.Builder(context).build()` |
| Dónde está el vídeo | `assets/video.mp4`, declarado en `pubspec.yaml` | `res/raw/video.mp4`: `R.raw.video` |
| Prepararlo | `initialize()` | `setMediaItem(…)` y `prepare()` |
| Su estado | `value`: `isInitialized`, `isPlaying`, `isCompleted`, `hasError` | `playbackState`, `isPlaying`, `playerError` |
| El oyente | `addListener(() { … })` | `Player.Listener`, con `onEvents` |
| El error | Estado (`hasError`) y excepción de `initialize` | Estado (`playerError`) |
| Dónde se dibuja | `VideoPlayer`, en un `AspectRatio` | `PlayerSurface`, con `aspectRatio` |
| Liberarlo | `dispose()`, en el `dispose` del `State` | `release()`, en `onDispose` |
| Probarlo sin emulador | `flutter test`, con valores hechos a mano | — |

**Comprueba que…** en los dos proyectos, la misma pulsación da los mismos estados (`en pausa`, `reproduciendo`, `terminado`), en el mismo orden.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| En Android, `Vídeo: error: ERROR_CODE_DECODING_FAILED` | `targetSdk` sigue en 37: ponlo en 36 (paso 4) |
| En Flutter, `Vídeo: error: … Source error` | El vídeo no está en `assets` o no está declarado en `pubspec.yaml` (paso 1) |
| Se queda en `Vídeo: preparando…` | El primer vídeo tarda unos segundos en el emulador; si no cambia, falta el oyente (`addListener`) (pasos 3 y 6) |
| El vídeo se ve, pero el texto no cambia | Falta `setState` en Flutter, o `estado = nuevo` en Compose, dentro del oyente |
| Al pulsar **Reproducir** tras el final no pasa nada | Falta volver al principio: `seekTo` (pasos 3 y 6) |
| `Unresolved reference 'PlayerSurface'` | Falta `media3-ui-compose` o el **Sync Now** (paso 4) |
| `MissingPluginException` en Flutter | El paquete se añadió con la app abierta: **Stop** y **Run** |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `video-flutter` está creado, con video_player y `assets/video.mp4` declarado en `pubspec.yaml` (paso 1) |  |
| `lib/estado_video.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: los cinco estados salen bien (paso 3) |  |
| En el emulador, el vídeo se reproduce hasta el final, vuelve a empezar y se pausa, y en la *Debug Console* salen los estados en orden (paso 3) |  |
| `video-android` está creado, con Media3, `targetSdk = 36` y `video.mp4` en `res/raw` (paso 4) |  |
| `EstadoVideo.kt` compila (paso 5) |  |
| En el emulador, el vídeo se reproduce hasta el final, vuelve a empezar y se pausa, y en Logcat salen los estados en orden (paso 6) |  |
| En los dos proyectos se localizan dónde se crea el reproductor, su oyente y dónde se libera (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** El vídeo se repite sin parar: al llegar al final, vuelve a empezar solo, y nunca pasa a `terminado`. Hazlo en las dos versiones.

**Pista.** Los dos reproductores saben repetir: en video_player, con un método que empieza por `setLooping`; en ExoPlayer, con su modo de repetición, `repeatMode`. Se dice una vez, al crear el reproductor.

**Debe salir**, tras pulsar **Reproducir** y esperar quince segundos, `vídeo: reproduciendo` y ningún `vídeo: terminado`; el vídeo se ve tres veces seguidas.

<details>
<summary>Solución</summary>

En `main.dart`, en `initState`, antes de `initialize`:

```dart
    _video.setLooping(true); // al final, vuelve a empezar
```

En `MainActivity.kt`, dentro del `apply` del reproductor, antes de `prepare()`:

```kotlin
            repeatMode = Player.REPEAT_MODE_ONE // al final, vuelve a empezar
```

- Con la repetición, el reproductor no llega al estado de terminado: al acabar, vuelve al principio y sigue reproduciendo. El botón **Pausa** sigue funcionando.
- `REPEAT_MODE_ONE` repite el vídeo que hay; `REPEAT_MODE_ALL` repetiría una lista de vídeos entera.

</details>

---

## Más práctica

### 1. Un error del reproductor

En `video-flutter`, cambia `'assets/video.mp4'` por `'assets/otro.mp4'` en `main.dart` y ejecuta (**Stop** y **Run**). En `video-android`, vuelve a poner `targetSdk = 37`, pulsa **Sync Now** y ▶. Después, déjalos como estaban.

<details>
<summary>Explicación</summary>

En Flutter sale `Vídeo: error: Video player had error androidx.media3.exoplayer.ExoPlaybackException: Source error`: el archivo no está en el APK (*Android Package*), y ExoPlayer, por debajo, no puede abrirlo. En Android sale `Vídeo: error: ERROR_CODE_DECODING_FAILED`: el archivo está, pero el decodificador del emulador falla. En las dos, la app **no se cierra**: el error llega como un estado más, y la pantalla lo muestra. Es lo que pide el control de errores de un reproductor ([apartado 6](../apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).

</details>

### 2. Salir con el vídeo en marcha

Pulsa **Reproducir** y, mientras se ve, vuelve a la pantalla de inicio del emulador (el botón de inicio). Vuelve a abrir la app desde las recientes.

<details>
<summary>Explicación</summary>

En `video-android`, el vídeo sigue aunque no se vea: la actividad no se destruye al ir a la pantalla de inicio, la pantalla sigue en la composición y el reproductor, vivo. En Logcat sale `vídeo: terminado` mientras la app está fuera, y al volver pone `Vídeo: terminado`. Para pararlo al salir habría que escuchar el ciclo de vida (`onStop`, [UD2, apartado 5](../../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)) y llamar a `pause()`.

En `video-flutter`, no: video_player escucha el ciclo de vida de la app, pausa el vídeo al dejar de verse (`vídeo: en pausa`) y lo vuelve a poner en marcha al volver (`vídeo: reproduciendo`), hasta el final. Un mismo concepto, dos comportamientos de partida distintos: por eso se prueba.

</details>

---

## Para ampliar

- **Vídeo de Internet:** `MediaItem.fromUri("https://…")` en ExoPlayer y `VideoPlayerController.networkUrl(Uri.parse("https://…"))` en video_player, con el permiso `INTERNET`. El reproductor descarga y reproduce a la vez (*streaming*).
- **Los botones de siempre:** el `PlayerView` de media3-ui (con `AndroidView` en Compose) trae los controles de reproducción, la barra de progreso y el botón de pantalla completa; en Flutter, paquetes como chewie los ponen sobre video_player.
- **Dónde consultar:** los [apuntes de la UD4](../apuntes.md), con las referencias a los libros al final.
