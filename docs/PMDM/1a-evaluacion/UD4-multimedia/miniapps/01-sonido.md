# PMDM · Miniapp · sonido

**Para descargar:** los [proyectos terminados](sonido.zip), con las carpetas `sonido-flutter` y `sonido-android`, para compararlos con los propios al final y para sacar de ellos el sonido, `ding.wav`. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`sonido`** reproduce un sonido corto, `ding.wav` (medio segundo, un «ding»), al pulsar **Sonar**. Debajo del botón pone `Listo`; al pulsarlo, `Sonando…`, y cuando el sonido acaba, `Terminado`. Se hace dos veces: **`sonido-flutter`**, con el paquete audioplayers, y **`sonido-android`**, con el `MediaPlayer` de Android.

| `sonido-flutter`, tras sonar | `sonido-android`, tras sonar |
|---|---|
| ![sonido-flutter en el emulador: el botón Sonar y, debajo, «Terminado»](../img/sonido-flutter.png) | ![sonido-android en el emulador: el botón Sonar y, debajo, «Terminado»](../img/sonido-android.png) |

El concepto es uno: **reproducir un sonido** que va dentro de la app, con el ciclo de su reproductor: se crea, suena, **avisa al acabar** y se **libera** ([apartado 3](../apuntes.md#3-reproducir-un-sonido)). El sonido va en una carpeta del proyecto y se empaqueta en el APK (*Android Package*, el archivo que se instala) ([apartado 2](../apuntes.md#2-los-medios-de-la-app-assets-y-resraw)). La pieza, `reproducirSonido`, en su propio archivo, hace sonar `ding.wav` y avisa cuando acaba; la pantalla solo muestra en qué punto está.

En el emulador, el sonido sale por los altavoces del ordenador. Que ha sonado entero se ve en la consola, con el aviso de que ha terminado.

Al final (paso 8), cada versión se instala desde su **APK de depuración**, como en un móvil real, y sus mensajes se leen en **Logcat**.

Se da por hecho lo visto en la UD2 y en la UD3. Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), audioplayers 6.8.1
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al pulsar **Sonar** pasa esto, siempre en este orden:

1. **Se pulsa Sonar.** La pantalla cambia su estado a `Sonando…` y llama a `reproducirSonido`.
2. **Se crea el reproductor, carga `ding.wav` y empieza a sonar.** `reproducirSonido` termina enseguida: el sonido sigue solo, sin parar la pantalla.
3. **Al acabar el sonido, el reproductor avisa** (un **evento**). La pieza libera el reproductor y llama a la función que le dio la pantalla.
4. **La pantalla cambia su estado a `Terminado`** y se vuelve a dibujar.

```
Sonar ──► estado = Sonando… ──► crear el reproductor ──► sonar ─ ─ ─ (medio segundo) ─ ─ ─► aviso: terminado
                                                                                          ├─► liberar el reproductor
                                                                                          └─► estado = Terminado
```

En la consola, al abrir la app y pulsar **Sonar**, salen, en este orden,

```
pantalla: Listo
toque: sonar
pantalla: Sonando…
sonido: terminado
pantalla: Terminado
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `sonido-flutter` y poner el sonido

**Qué se consigue.** El proyecto `sonido-flutter`, con el paquete **audioplayers** y el sonido `ding.wav` en su carpeta `assets`.

**Lo que hay que saber.**

- **audioplayers** reproduce sonidos desde los `assets` de la app, desde un archivo o desde una URL (*Uniform Resource Locator*; [apartado 3](../apuntes.md#3-reproducir-un-sonido)).
- Un archivo de `assets` entra en el APK solo si está **declarado** en `pubspec.yaml`, en la sección `flutter:` ([apartado 2](../apuntes.md#2-los-medios-de-la-app-assets-y-resraw)). Las líneas de `pubspec.yaml` van con su sangría exacta, de dos en dos espacios.

**Qué hay que hacer.**

1. Descarga [`sonido.zip`](sonido.zip) en *Descargas* y, en PowerShell:

   ```powershell
   Expand-Archive $HOME\Downloads\sonido.zip -DestinationPath $HOME\Downloads\sonido
   cd C:\dam\pmdm
   flutter create --org dam --project-name sonido_flutter --platforms android sonido-flutter
   cd sonido-flutter
   flutter pub add audioplayers
   New-Item -ItemType Directory assets
   Copy-Item $HOME\Downloads\sonido\sonido-flutter\assets\ding.wav assets
   code .
   ```

2. Crea `.vscode/settings.json` como en `hola-flutter` y recarga VS Code.
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="sonido_flutter"` por `android:label="sonido-flutter"`.
4. En `pubspec.yaml`, debajo de `uses-material-design: true` (dentro de `flutter:`), añade:

   ```yaml
     # El sonido de la app: va dentro del APK
     assets:
       - assets/ding.wav
   ```

**Comprueba que…** en el Explorador de VS Code está `assets/ding.wav`, que `audioplayers:` está en `pubspec.yaml` y que `flutter analyze` dice `No issues found!`.

---

## Paso 2 · La pieza que reproduce el sonido

**Qué se consigue.** `lib/sonido.dart`: la función `reproducirSonido`, que hace sonar `ding.wav` y avisa al acabar.

**Lo que hay que saber.**

- Cada llamada crea un **`AudioPlayer`** nuevo, el reproductor ([apartado 3](../apuntes.md#3-reproducir-un-sonido)).
- **`onPlayerComplete`** es un `Stream` que avisa cuando acaba el sonido. Con `listen` se da la función que se ejecuta entonces: libera el reproductor con `dispose()` y llama a `alTerminar`, la función que da quien usa la pieza.
- `play(AssetSource('ding.wav'))` carga el sonido de `assets` (audioplayers le añade `assets/` delante) y empieza a sonar. Devuelve un `Future`: termina cuando el sonido **empieza**, no cuando acaba.

**Qué hay que hacer.**

En `lib`, crea `sonido.dart` con el contenido del desplegable.

<details>
<summary><code>lib/sonido.dart</code></summary>

```dart
import 'package:audioplayers/audioplayers.dart';

// Reproduce ding.wav, de assets, y llama a alTerminar cuando acaba.
// Cada vez se crea un reproductor nuevo, que se libera al terminar
Future<void> reproducirSonido(void Function() alTerminar) async {
  final reproductor = AudioPlayer();
  reproductor.onPlayerComplete.listen((_) {
    reproductor.dispose(); // libera el reproductor: ya no hace falta
    alTerminar();
  });
  await reproductor.play(AssetSource('ding.wav')); // carga el archivo y empieza a sonar
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `final reproductor = AudioPlayer();` | Un reproductor nuevo para este sonido |
| `reproductor.onPlayerComplete.listen((_) { … })` | Lo que se hace cuando el sonido acaba: el evento |
| `reproductor.dispose();` | Libera el reproductor |
| `alTerminar();` | Avisa a quien usa la pieza |
| `await reproductor.play(AssetSource('ding.wav'));` | Carga `assets/ding.wav` y empieza a sonar |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla

**Qué se consigue.** La pantalla con el botón **Sonar** y el estado debajo.

**Lo que hay que saber.**

- El estado, `_estado`, es un texto con tres valores: `Listo`, `Sonando…` y `Terminado`. Cambia con `setState`, como la nota de `estrellas` ([UD2, apartado 3](../../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado)).
- La función que se da a `reproducirSonido` se ejecuta **después**, cuando acaba el sonido. Para entonces la pantalla podría haberse cerrado: **`mounted`** dice si sigue ahí, y solo entonces se llama a `setState`.
- En el ordenador no hay reproductor de Android: la prueba no hace sonar nada. Comprueba que `ding.wav` está declarado y va en la app (`rootBundle.load` lo lee como lo leería la app; `runAsync` deja que la lectura termine de verdad dentro de la prueba) y que la pantalla empieza en `Listo`.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'sonido.dart';

// sonido-flutter: reproduce un sonido corto al pulsar un botón
void main() {
  runApp(const MaterialApp(
    title: 'sonido-flutter',
    home: PantallaSonido(),
  ));
}

class PantallaSonido extends StatefulWidget {
  const PantallaSonido({super.key});

  @override
  State<PantallaSonido> createState() => _PantallaSonidoState();
}

class _PantallaSonidoState extends State<PantallaSonido> {
  String _estado = 'Listo'; // el estado: Listo, Sonando… o Terminado

  void _sonar() {
    debugPrint('toque: sonar');
    setState(() => _estado = 'Sonando…');
    reproducirSonido(() {
      debugPrint('sonido: terminado');
      if (mounted) setState(() => _estado = 'Terminado'); // si la pantalla sigue ahí
    });
  }

  @override
  Widget build(BuildContext context) {
    debugPrint('pantalla: $_estado');
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            FilledButton(onPressed: _sonar, child: const Text('Sonar')),
            Text(_estado),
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
| `String _estado = 'Listo';` | El estado: en qué punto está el sonido |
| `setState(() => _estado = 'Sonando…');` | Al pulsar, antes de que suene |
| `reproducirSonido(() { … });` | Hace sonar `ding.wav`; la función se ejecuta al acabar |
| `if (mounted) setState(() => _estado = 'Terminado');` | Al acabar, si la pantalla sigue ahí |

2. Sustituye `test/widget_test.dart` por el del desplegable.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:sonido_flutter/main.dart';

// Comprueba que el sonido va dentro de la app (declarado en pubspec.yaml) y que la pantalla
// empieza en Listo. El sonido no se reproduce: en el ordenador no hay reproductor de Android
void main() {
  testWidgets('el sonido está en la app y la pantalla empieza en Listo', (tester) async {
    final datos = await tester.runAsync(() => rootBundle.load('assets/ding.wav'));
    expect(datos!.lengthInBytes, greaterThan(1000));

    await tester.pumpWidget(const MaterialApp(home: PantallaSonido()));
    expect(find.text('Listo'), findsOneWidget);
    expect(find.text('Sonar'), findsOneWidget);
  });
}
```

</details>

3. `flutter analyze` y `flutter test`, y ejecuta la app en el Pixel 9 (**Stop** y **Run** si ya estaba abierta: hay un paquete nuevo).
4. Pulsa **Sonar**, espera un segundo y vuelve a pulsarlo.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al abrirse la app sale `Listo`, y en la *Debug Console* `pantalla: Listo`;
- al pulsar **Sonar** se oye el «ding», debajo pone `Terminado`, como en la imagen de la introducción, y en la *Debug Console* salen, en este orden, `toque: sonar`, `pantalla: Sonando…`, `sonido: terminado` y `pantalla: Terminado`;
- al pulsarlo otra vez, salen los mismos cuatro mensajes.

**Si falla…** Si al pulsar sale en la consola `Unable to load asset: "assets/ding.wav"`, falta declararlo en `pubspec.yaml` (paso 1) o está mal sangrado: `assets:` va a la altura de `uses-material-design:`.

---

## Paso 4 · Crear `sonido-android` y poner el sonido

**Qué se consigue.** El proyecto `sonido-android`, con `ding.wav` en `res/raw`.

**Lo que hay que saber.**

- `MediaPlayer` es parte de Android (`android.media`): no hace falta ninguna biblioteca ni ningún permiso ([apartado 3](../apuntes.md#3-reproducir-un-sonido)).
- En Android, un sonido de la app va en **`res/raw`**, y su nombre pasa a ser un identificador: `ding.wav` es `R.raw.ding` ([apartado 2](../apuntes.md#2-los-medios-de-la-app-assets-y-resraw)). No hace falta declararlo.

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `sonido-android`, Package name `dam.sonido`, Save location `C:\dam\pmdm\sonido-android`.
2. En la terminal de Android Studio (*View > Tool Windows > Terminal*), en `C:\dam\pmdm\sonido-android`:

   ```powershell
   New-Item -ItemType Directory app\src\main\res\raw
   Copy-Item $HOME\Downloads\sonido\sonido-android\app\src\main\res\raw\ding.wav app\src\main\res\raw
   ```

**Comprueba que…** en el panel *Project*, vista **Android**, está `app > res > raw > ding.wav`, y al pulsar ▶ el emulador muestra **Hello Android!**.

---

## Paso 5 · La pieza que reproduce el sonido

**Qué se consigue.** `Sonido.kt`: la misma función, `reproducirSonido`, con `MediaPlayer`.

**Lo que hay que saber.**

- `MediaPlayer.create(context, R.raw.ding)` **crea y prepara** el reproductor: lee el archivo y lo deja listo para sonar. Necesita el contexto, como todo lo que usa los recursos de la app ([apartado 3](../apuntes.md#3-reproducir-un-sonido)).
- **`setOnCompletionListener { … }`** da la función que se ejecuta cuando el sonido acaba: el evento. Recibe el propio reproductor (`it`), que se libera con **`release()`**.
- **`start()`** empieza a sonar y vuelve enseguida.

**Qué hay que hacer.**

En `dam.sonido`, crea `Sonido.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/sonido/Sonido.kt</code></summary>

```kotlin
package dam.sonido

import android.content.Context
import android.media.MediaPlayer

// Reproduce ding.wav, de res/raw, y llama a alTerminar cuando acaba.
// Cada vez se crea un MediaPlayer nuevo, que se libera al terminar
fun reproducirSonido(context: Context, alTerminar: () -> Unit) {
    val reproductor = MediaPlayer.create(context, R.raw.ding) // crea el reproductor y carga el archivo
    reproductor.setOnCompletionListener {
        it.release() // libera el reproductor: ya no hace falta
        alTerminar()
    }
    reproductor.start() // empieza a sonar
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `MediaPlayer.create(context, R.raw.ding)` | Crea el reproductor con `res/raw/ding.wav`, ya preparado |
| `reproductor.setOnCompletionListener { … }` | Lo que se hace cuando el sonido acaba: el evento |
| `it.release()` | Libera el reproductor |
| `reproductor.start()` | Empieza a sonar |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`. Si `R.raw.ding` sale en rojo, `ding.wav` no está en `res/raw` (paso 4).

---

## Paso 6 · La pantalla

**Qué se consigue.** La pantalla de Compose con **Sonar** y el estado.

**Lo que hay que saber.**

- `estado` se guarda con `rememberSaveable`, como en `formulario-android`: no se pierde al girar ([UD2, apartado 5](../../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- `LocalContext.current` da el contexto que necesita `reproducirSonido`.
- La función entre llaves, después de `reproducirSonido(context)`, es `alTerminar`: en Kotlin, si el último parámetro es una función, se puede escribir fuera de los paréntesis.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/sonido/MainActivity.kt</code></summary>

```kotlin
package dam.sonido

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import dam.sonido.ui.theme.SonidoandroidTheme

// sonido-android: reproduce un sonido corto al pulsar un botón
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            SonidoandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaSonido(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaSonido(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var estado by rememberSaveable { mutableStateOf("Listo") } // Listo, Sonando… o Terminado
    Log.d("sonido", "pantalla: $estado")
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Button(onClick = {
            Log.d("sonido", "toque: sonar")
            estado = "Sonando…"
            reproducirSonido(context) {
                Log.d("sonido", "sonido: terminado")
                estado = "Terminado"
            }
        }) {
            Text("Sonar")
        }
        Text(estado)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var estado by rememberSaveable { mutableStateOf("Listo") }` | El estado: en qué punto está el sonido |
| `estado = "Sonando…"` | Al pulsar, antes de que suene |
| `reproducirSonido(context) { … estado = "Terminado" }` | Hace sonar `ding.wav`; lo de las llaves se ejecuta al acabar |

2. Pulsa ▶ y abre **Logcat** con el filtro `tag:sonido`.
3. Pulsa **Sonar**, espera un segundo y vuelve a pulsarlo.

**Comprueba que…**

- al abrirse la app sale `Listo`, y en Logcat `pantalla: Listo`;
- al pulsar **Sonar** se oye el «ding», sale `Terminado`, como en la imagen de la introducción, y en Logcat salen, en este orden, `toque: sonar`, `pantalla: Sonando…`, `sonido: terminado` y `pantalla: Terminado`;
- al pulsarlo otra vez, salen los mismos cuatro mensajes.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que el ciclo del reproductor es el mismo en las dos tecnologías.

**Lo que hay que saber.**

- En las dos, el reproductor se crea, suena, avisa al acabar y se libera; y en las dos, la función que lanza el sonido termina antes que el sonido ([apartado 3](../apuntes.md#3-reproducir-un-sonido)).

**Qué hay que hacer.**

1. Abre a la vez `sonido.dart` y `Sonido.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `sonido-flutter` | `sonido-android` |
|---|---|---|
| Dónde está el sonido | `assets/ding.wav`, declarado en `pubspec.yaml` | `res/raw/ding.wav`, sin declarar |
| Cómo se nombra | `AssetSource('ding.wav')` | `R.raw.ding` |
| El reproductor | `AudioPlayer()`, de audioplayers | `MediaPlayer.create(…)`, de Android |
| Sonar | `play(…)` | `start()` |
| El aviso al acabar | `onPlayerComplete.listen(…)` | `setOnCompletionListener { … }` |
| Liberar | `dispose()` | `release()` |
| Si el nombre del sonido está mal | Error al ejecutar, al pulsar **Sonar** | Error al compilar: `R.raw…` en rojo |
| Probarlo sin emulador | `flutter test`: el sonido va en la app y la pantalla empieza en `Listo` | — |

**Comprueba que…** en los dos proyectos, al pulsar **Sonar** salen los mismos cuatro mensajes, en el mismo orden.

---

## Paso 8 · El APK de depuración y Logcat

**Qué se consigue.** Las dos versiones instaladas en el emulador desde su APK de depuración, como en un móvil real, sin **Run** ni ▶, y sus mensajes leídos en Logcat.

**Lo que hay que saber.**

- El **APK** es el archivo que se instala. El de **depuración** se genera con una orden y se firma solo, con la clave de depuración del ordenador ([apartado 8](../apuntes.md#8-generar-el-apk)):
  - en Flutter, `flutter build apk --debug` deja `build\app\outputs\flutter-apk\app-debug.apk`. Pesa unos 150 MB: lleva el motor de Flutter para varios tipos de procesador;
  - en Android, `.\gradlew.bat assembleDebug` (Gradle, lo mismo que hace ▶ antes de instalar) deja `app\build\outputs\apk\debug\app-debug.apk`. Pesa unos 12 MB.
- **adb** (*Android Debug Bridge*, el puente de depuración de Android) es la herramienta del SDK (*Software Development Kit*, el kit de desarrollo) de Android que habla con el emulador o con el móvil. **`adb install -r`** instala el APK, sustituyendo la app que hubiera; después, la app se abre desde su icono, como cualquier otra.
- Sin VS Code, los `debugPrint` de Flutter se leen en **Logcat**, con la etiqueta `flutter` y el nivel I: `adb logcat -c` lo borra antes de empezar, y `adb logcat -d -s flutter` muestra lo que hay con esa etiqueta y termina ([apartado 9](../apuntes.md#9-depurar-logcat)).
- En la ventana **Logcat** de Android Studio, el filtro se escribe con claves: `tag:sonido` (la etiqueta) y **`level:error`** (solo los errores y lo más grave). Los `Log.d` son de nivel D: la letra `D` sale junto a cada mensaje.

**Qué hay que hacer.**

1. Para `sonido-flutter` en VS Code (**Stop**). En la terminal de VS Code, en `C:\dam\pmdm\sonido-flutter`:

   ```powershell
   flutter build apk --debug
   [math]::Round((Get-Item build\app\outputs\flutter-apk\app-debug.apk).Length / 1MB)
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
   & $adb install -r build\app\outputs\flutter-apk\app-debug.apk
   & $adb logcat -c
   ```

   La segunda orden escribe lo que pesa el APK, en MB.
2. En el emulador, abre **sonido-flutter** desde su icono (en la lista de apps) y pulsa **Sonar**. Después, en la terminal:

   ```powershell
   & $adb logcat -d -s flutter
   ```

3. Para `sonido-android` en Android Studio (■). En su terminal, en `C:\dam\pmdm\sonido-android`:

   ```powershell
   .\gradlew.bat assembleDebug
   [math]::Round((Get-Item app\build\outputs\apk\debug\app-debug.apk).Length / 1MB)
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
   & $adb install -r app\build\outputs\apk\debug\app-debug.apk
   ```

4. En el emulador, abre **sonido-android** desde su icono y pulsa **Sonar**. En **Logcat**, con el filtro `tag:sonido`, lee los mensajes; después cambia el filtro a `tag:sonido level:error`.

**Comprueba que…**

- `flutter build apk --debug` termina con `Built build\app\outputs\flutter-apk\app-debug.apk` y pesa unos 150 MB; `assembleDebug` termina con `BUILD SUCCESSFUL` y su APK pesa unos 12 MB;
- los dos `adb install -r` terminan con `Success`;
- `adb logcat -d -s flutter` muestra, cada uno con `I flutter :` delante, los cinco mensajes de la introducción, en el mismo orden, de `pantalla: Listo` a `pantalla: Terminado`;
- con `tag:sonido`, Logcat muestra los mismos cinco mensajes, cada uno con la `D` de su nivel; con `tag:sonido level:error`, ninguno: la app no ha escrito ningún error.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No se oye nada, pero en la consola sale `sonido: terminado` | El sonido se ha reproducido: sube el volumen del emulador (sus botones de volumen) y del ordenador |
| `MissingPluginException` en Flutter | El paquete se añadió con la app abierta: **Stop** y **Run** |
| En Flutter, `Unable to load asset: "assets/ding.wav"` | Falta declararlo en `pubspec.yaml` o está mal sangrado (paso 1) |
| `Copy-Item` no encuentra `ding.wav` | `sonido.zip` no se descomprimió en `Descargas\sonido` (paso 1) |
| `Unresolved reference 'raw'` o `'ding'` en Android | `ding.wav` no está en `app\src\main\res\raw` (paso 4) |
| Se queda en `Sonando…` | No llega el aviso: falta `onPlayerComplete.listen` o `setOnCompletionListener` (pasos 2 y 5) |
| `adb` no se reconoce | Falta definir `$adb` en esa terminal (paso 8) |
| `adb install` dice `INSTALL_FAILED_UPDATE_INCOMPATIBLE` | La app instalada tiene otra firma: `& $adb uninstall dam.sonido_flutter` (o `dam.sonido`) y vuelve a instalar (paso 8) |
| `adb logcat -d -s flutter` no muestra los mensajes | Se borró Logcat después de usar la app, o la app no se ha usado: ábrela desde su icono y pulsa **Sonar** otra vez (paso 8) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `sonido-flutter` está creado, con audioplayers y `assets/ding.wav` declarado en `pubspec.yaml` (paso 1) |  |
| `lib/sonido.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: el sonido va en la app y la pantalla empieza en `Listo` (paso 3) |  |
| En el emulador, al pulsar **Sonar** se oye el sonido, sale `Terminado` y en la *Debug Console* los cuatro mensajes en orden (paso 3) |  |
| `sonido-android` está creado, con `ding.wav` en `res/raw` (paso 4) |  |
| `Sonido.kt` compila (paso 5) |  |
| En el emulador, al pulsar **Sonar** se oye el sonido, sale `Terminado` y en Logcat los cuatro mensajes en orden (paso 6) |  |
| En los dos proyectos se localizan dónde se crea, dónde avisa y dónde se libera el reproductor (paso 7) |  |
| Los dos APK de depuración se generan, se instalan con `adb install -r` (`Success`) y, abiertos desde su icono, escriben en Logcat los cinco mensajes en orden (paso 8) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Mientras suena, el botón **Sonar** está desactivado (gris): no se puede pulsar otra vez hasta que el sonido acaba. Hazlo en las dos versiones.

**Pista.** La pantalla ya sabe si está sonando: lo dice su estado. En Flutter, un botón con `onPressed: null` está desactivado; en Compose, con `enabled = false`.

**Debe salir**, al pulsar **Sonar** varias veces seguidas muy deprisa, un solo `toque: sonar` y un solo `sonido: terminado`.

<details>
<summary>Solución</summary>

En `main.dart`:

```dart
            FilledButton(
              onPressed: _estado == 'Sonando…' ? null : _sonar,
              child: const Text('Sonar'),
            ),
```

En `MainActivity.kt`, en el `Button`:

```kotlin
        Button(enabled = estado != "Sonando…", onClick = {
```

- El estado ya tenía la información: el botón solo la lee. Al cambiar a `Sonando…`, la pantalla se vuelve a dibujar con el botón desactivado; al llegar el aviso, `Terminado` lo vuelve a activar.
- Sin el cambio, cada pulsación crea otro reproductor, y los sonidos se oyen a la vez, uno encima de otro.

</details>

---

## Más práctica

### 1. Muchos sonidos a la vez

En el proyecto terminado (sin el «Hazlo tú»), pulsa **Sonar** cinco veces muy deprisa y mira la consola.

<details>
<summary>Explicación</summary>

Salen cinco `toque: sonar` y, después, varios `sonido: terminado`: cada pulsación crea su reproductor, y los sonidos se oyen a la vez, unos encima de otros. La pantalla pone `Terminado` en cuanto acaba el primero, aunque los demás sigan sonando: un solo estado no basta para varios sonidos a la vez (el «Hazlo tú» lo evita). Para efectos que se repiten mucho, como en un juego, `SoundPool` carga el sonido una sola vez y lo reproduce las veces que haga falta, sin crear un reproductor cada vez ([apartado 3](../apuntes.md#3-reproducir-un-sonido)).

</details>

### 2. Un sonido que no existe

En `sonido.dart`, cambia `'ding.wav'` por `'otro.wav'`, ejecuta y pulsa **Sonar**. En `Sonido.kt`, cambia `R.raw.ding` por `R.raw.otro`. Después, deja los dos como estaban.

<details>
<summary>Explicación</summary>

En Flutter, la app compila y arranca; al pulsar, la *Debug Console* muestra `Unhandled Exception: Unable to load asset: "assets/otro.wav"` y, debajo, la pila de llamadas, que termina en `reproducirSonido (package:sonido_flutter/sonido.dart:11:3)`: la línea del `play`. La pantalla se queda en `Sonando…`: el aviso de «terminado» nunca llega. En Android, el proyecto ni siquiera compila: `R.raw.otro` sale en rojo (`Unresolved reference 'otro'`), porque `R` solo tiene los archivos que hay en `res/raw`. Android comprueba el nombre al compilar; Flutter, al ejecutar.

</details>

---

## Para ampliar

- **Más control del sonido:** `setVolume(izquierdo, derecho)` (de 0 a 1), `isLooping = true` para repetirlo sin parar, y `pause()` y `seekTo()` para pararlo e ir a un punto. En audioplayers, `setVolume`, `setReleaseMode(ReleaseMode.loop)`, `pause` y `seek`.
- **Música de Internet:** `MediaPlayer` y audioplayers aceptan una URL (`UrlSource` en audioplayers), con el permiso `INTERNET`; para listas de canciones y reproducción en segundo plano, Media3, el mismo reproductor que usa [`video`](04-video.md).
- **Dónde consultar:** los [apuntes de la UD4](../apuntes.md), con las referencias a los libros al final.
