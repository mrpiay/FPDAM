# PMDM · Miniapp · aviso

**Para descargar:** los [proyectos terminados](aviso.zip), con las carpetas `aviso-flutter` y `aviso-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`aviso`** tiene un botón, **Avisarme en 10 segundos**. Al pulsarlo, la app pide permiso para mostrar notificaciones y encarga a Android un aviso para dentro de 10 segundos. Aunque la app se cierre, a los 10 segundos llega una **notificación**: **Recordatorio**, `Es hora de valorar los módulos`. Se hace dos veces: **`aviso-flutter`**, con workmanager y flutter_local_notifications, y **`aviso-android`**, con WorkManager y `NotificationCompat`.

| `aviso-flutter`: la notificación, con la app cerrada | `aviso-android`: la notificación, con la app cerrada |
|---|---|
| ![El panel de notificaciones del emulador con la notificación de aviso-flutter: «Recordatorio», «Es hora de valorar los módulos»](../img/aviso-flutter.png) | ![El panel de notificaciones del emulador con la notificación de aviso-android: «Recordatorio», «Es hora de valorar los módulos»](../img/aviso-android.png) |

El concepto es uno: **un trabajo en segundo plano que avisa con una notificación**. La app no se queda abierta esperando: le encarga el trabajo a **WorkManager**, la pieza de Android que lo hace cuando toca, con la app abierta o cerrada ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)). Y como mostrar notificaciones es un permiso peligroso, se pide antes ([apartado 6](../apuntes.md#6-permisos)).

Las piezas, en su propio archivo, son: el trabajo (lo que se hace al llegar la hora: mostrar la notificación), programarlo y pedir el permiso. La pantalla solo pide el permiso y lo programa.

Se da por hecho lo visto en [`ubicacion`](05-ubicacion.md) sobre los permisos. Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), workmanager 0.10.10, flutter_local_notifications 23.0.4
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, WorkManager 2.11.2
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al pulsar el botón pasa esto, en este orden:

1. **Se pide el permiso de las notificaciones.** La primera vez sale el diálogo (**Allow** o **Don't allow**); después, la respuesta es la que se dio. Si se deniega, la pantalla lo dice y termina.
2. **Se programa el aviso:** la app le pasa a WorkManager el trabajo y el retraso, 10 segundos, y la pantalla dice `Aviso programado: llega en 10 segundos`. Ahí termina lo que hace la app.
3. **Pasan los 10 segundos**, con la app abierta o cerrada.
4. **Android ejecuta el trabajo en segundo plano:** si la app estaba cerrada, la arranca sin pantalla, solo para eso. El trabajo muestra la notificación.

```
botón ──► permiso ──► denegado ──► Sin permiso de notificaciones
             └─► concedido ──► WorkManager: aviso dentro de 10 s ──► (la app se puede cerrar)
                                         … 10 s …
                 Android ──► el trabajo, en segundo plano ──► notificación «Recordatorio»
```

En la consola salen, en este orden,

```
permiso: concedido
programar: aviso en 10 s
segundo plano: aviso
```

La última, a los 10 segundos, aunque la app esté cerrada.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `aviso-flutter` y su configuración

**Qué se consigue.** El proyecto `aviso-flutter`, con los paquetes **workmanager** y **flutter_local_notifications**, el permiso en el manifiesto y la configuración de Gradle que pide el segundo.

**Lo que hay que saber.**

- **workmanager** usa el WorkManager de Android desde Dart, y **flutter_local_notifications** muestra notificaciones ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)).
- El permiso **`POST_NOTIFICATIONS`** se declara en el manifiesto, como los de ubicación ([apartado 6](../apuntes.md#6-permisos)).
- flutter_local_notifications pide dos cosas en `android/app/build.gradle.kts`: compilar con la API (*Application Programming Interface*) 37 (`compileSdk = 37`) y el **desugaring**, que deja usar en móviles antiguos clases de Java que solo traen los nuevos (`isCoreLibraryDesugaringEnabled = true` y la biblioteca `desugar_jdk_libs`). Sin ellas, la compilación falla y dice qué falta.

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name aviso_flutter --platforms android aviso-flutter
   cd aviso-flutter
   flutter pub add workmanager flutter_local_notifications
   code .
   ```

2. Crea `.vscode/settings.json` como en `hola-flutter` y recarga VS Code.
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="aviso_flutter"` por `android:label="aviso-flutter"`, y añade el permiso justo debajo de la primera línea, `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
   ```

4. En `android/app/build.gradle.kts`, cambia `compileSdk = flutter.compileSdkVersion` por:

   ```kotlin
       compileSdk = 37 // flutter_local_notifications lo pide
   ```

   Dentro de `compileOptions { }`, al principio:

   ```kotlin
           isCoreLibraryDesugaringEnabled = true // flutter_local_notifications lo pide
   ```

   Y al final del archivo:

   ```kotlin
   dependencies {
       coreLibraryDesugaring("com.android.tools:desugar_jdk_libs:2.1.4")
   }
   ```

**Comprueba que…** los dos paquetes están en `pubspec.yaml`, el permiso en el manifiesto y `flutter analyze` dice `No issues found!`.

---

## Paso 2 · Las piezas del aviso

**Qué se consigue.** `lib/aviso.dart`: el trabajo en segundo plano, prepararlo, pedir el permiso, programarlo y mostrar la notificación.

**Lo que hay que saber.**

- **`alLlegarLaHora`** es lo que Android ejecuta al llegar la hora, aunque la app esté cerrada. Por eso es una función de primer nivel (fuera de cualquier clase) marcada con **`@pragma('vm:entry-point')`**: así existe en la app compilada y Android puede llamarla sin pantalla ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)). Dentro, `executeTask` recibe el nombre del trabajo y devuelve `true` si ha ido bien.
- **`prepararAvisos`** se llama al arrancar: `Workmanager().initialize` le dice a WorkManager qué función ejecutar, y `initialize` de las notificaciones elige su icono, el de la app.
- **`pedirPermisoAvisos`**: `requestNotificationsPermission()` muestra el diálogo (desde Android 13) y devuelve la respuesta ([apartado 6](../apuntes.md#6-permisos)).
- **`programarAviso`**: `registerOneOffTask` encarga un trabajo de una sola vez, con su nombre y un retraso (`initialDelay`).
- **`mostrarAviso`**: `show` muestra la notificación, en el canal **Avisos**. Como se ejecuta en segundo plano, cuando la app no ha arrancado, empieza preparando las notificaciones.

**Qué hay que hacer.**

En `lib`, crea `aviso.dart` con el contenido del desplegable.

<details>
<summary><code>lib/aviso.dart</code></summary>

```dart
import 'package:flutter_local_notifications/flutter_local_notifications.dart';
import 'package:material_ui/material_ui.dart';
import 'package:workmanager/workmanager.dart';

final _notificaciones = FlutterLocalNotificationsPlugin();

// Lo que hace Android en segundo plano cuando llega la hora: mostrar el aviso
@pragma('vm:entry-point')
void alLlegarLaHora() {
  Workmanager().executeTask((tarea, datos) async {
    debugPrint('segundo plano: $tarea');
    await mostrarAviso();
    return true;
  });
}

// Prepara WorkManager y las notificaciones; se llama al arrancar la app
Future<void> prepararAvisos() async {
  await Workmanager().initialize(alLlegarLaHora);
  await _notificaciones.initialize(
    settings: const InitializationSettings(
      android: AndroidInitializationSettings('@mipmap/ic_launcher'),
    ),
  );
}

// Pide el permiso de las notificaciones (el diálogo sale desde Android 13): true si se concede
Future<bool> pedirPermisoAvisos() async {
  final android = _notificaciones
      .resolvePlatformSpecificImplementation<AndroidFlutterLocalNotificationsPlugin>();
  return await android?.requestNotificationsPermission() ?? false;
}

// Encarga a WorkManager el aviso dentro de unos segundos: llega aunque se cierre la app
Future<void> programarAviso(int segundos) => Workmanager()
    .registerOneOffTask('aviso', 'aviso', initialDelay: Duration(seconds: segundos));

// Muestra la notificación en el canal «Avisos»
Future<void> mostrarAviso() async {
  await prepararAvisos(); // en segundo plano, la app no ha arrancado: se prepara aquí
  await _notificaciones.show(
    id: 1,
    title: 'Recordatorio',
    body: 'Es hora de valorar los módulos',
    notificationDetails: const NotificationDetails(
      android: AndroidNotificationDetails('avisos', 'Avisos'),
    ),
  );
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `@pragma('vm:entry-point') void alLlegarLaHora()` | Lo que ejecuta Android en segundo plano |
| `Workmanager().executeTask((tarea, datos) async { … return true; })` | El trabajo: mostrar el aviso |
| `Workmanager().initialize(alLlegarLaHora)` | Le dice a WorkManager qué función ejecutar |
| `android?.requestNotificationsPermission() ?? false` | El diálogo del permiso y la respuesta |
| `registerOneOffTask('aviso', 'aviso', initialDelay: Duration(seconds: segundos))` | El trabajo, dentro de unos segundos |
| `_notificaciones.show(id: 1, title: …, body: …, notificationDetails: …)` | La notificación, en el canal `avisos` |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla del aviso

**Qué se consigue.** La pantalla con el botón; el aviso llega aunque se cierre la app.

**Lo que hay que saber.**

- `main` es `async`: antes de `runApp` prepara los avisos, y para usar plugins antes de `runApp` hace falta `WidgetsFlutterBinding.ensureInitialized()`, como en `almacen`.
- `_avisar` sigue el flujo: permiso y, si se concede, programar. La pantalla no espera los 10 segundos: el trabajo es de WorkManager ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)).
- La prueba solo comprueba que está el botón: en el ordenador no hay notificaciones ni WorkManager.
- **Cerrar la app** es quitarla de las **recientes** (el botón de las apps abiertas, o deslizar desde abajo y mantener, y deslizar la app hacia arriba). **Force stop**, en **App info**, es otra cosa: detiene la app y todo lo suyo, también los trabajos pendientes.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` y `test/widget_test.dart` por los de los desplegables.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'aviso.dart';

// aviso-flutter: una notificación que llega a los 10 segundos, aunque se cierre la app
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized(); // para usar los plugins antes de runApp
  await prepararAvisos();
  runApp(const MaterialApp(
    title: 'aviso-flutter',
    home: PantallaAviso(),
  ));
}

class PantallaAviso extends StatefulWidget {
  const PantallaAviso({super.key});

  @override
  State<PantallaAviso> createState() => _PantallaAvisoState();
}

class _PantallaAvisoState extends State<PantallaAviso> {
  String _texto = '';

  // Pide el permiso y, si se concede, programa el aviso
  Future<void> _avisar() async {
    final concedido = await pedirPermisoAvisos();
    debugPrint('permiso: ${concedido ? 'concedido' : 'denegado'}');
    if (!concedido) {
      setState(() => _texto = 'Sin permiso de notificaciones');
      return;
    }
    debugPrint('programar: aviso en 10 s');
    await programarAviso(10);
    setState(() => _texto = 'Aviso programado: llega en 10 segundos');
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              FilledButton(
                onPressed: _avisar,
                child: const Text('Avisarme en 10 segundos'),
              ),
              Text(_texto),
            ],
          ),
        ),
      ),
    );
  }
}
```

</details>

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:aviso_flutter/main.dart';

// Sin emulador no hay notificaciones: comprueba solo que la pantalla tiene su botón
void main() {
  testWidgets('el botón del aviso', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: PantallaAviso()));
    expect(find.text('Avisarme en 10 segundos'), findsOneWidget);
  });
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `await prepararAvisos();` | Prepara WorkManager y las notificaciones, antes de la pantalla |
| `final concedido = await pedirPermisoAvisos();` | El permiso: el que había o la respuesta al diálogo |
| `await programarAviso(10);` | Encarga el aviso para dentro de 10 segundos |
| `setState(() => _texto = 'Aviso programado: …');` | La pantalla dice que está programado |

2. `flutter analyze` y `flutter test`, y ejecuta la app.
3. Pulsa el botón y, en el diálogo, **Allow**. Enseguida, cierra la app desde las recientes y espera.
4. Cuando llegue la notificación, desliza desde arriba para ver el panel de notificaciones.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al pulsar, sale el diálogo del permiso; al permitir, `Aviso programado: llega en 10 segundos`, y en la *Debug Console* `permiso: concedido` y `programar: aviso en 10 s`;
- a los 10 segundos, con la app cerrada, llega la notificación **Recordatorio**, `Es hora de valorar los módulos`, como en la imagen de la introducción;
- el trabajo deja su mensaje en el registro del móvil: en la terminal, `adb logcat -d -s flutter` (adb, *Android Debug Bridge*) muestra `segundo plano: aviso` (la *Debug Console* solo muestra lo de la app que arrancó **Run**).

**Si falla…** Si la compilación dice `requires core library desugaring` o habla de `compileSdk`, falta la configuración del paso 1 en `android/app/build.gradle.kts`. Durante la compilación puede salir un aviso de que algún plugin no usa el Kotlin integrado (*Built-in Kotlin*): es solo un aviso, y la app se compila.

---

## Paso 4 · Crear `aviso-android` y su biblioteca

**Qué se consigue.** El proyecto `aviso-android`, con **WorkManager** y el permiso.

**Lo que hay que saber.**

- WorkManager es una biblioteca de Jetpack, `work-runtime`. Las notificaciones (`NotificationCompat`) ya vienen en `core-ktx`, que trae el asistente ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API 24, Kotlin DSL [*Domain-Specific Language*]): Name `aviso-android`, Package name `dam.aviso`, Save location `C:\dam\pmdm\aviso-android`.
2. En `gradle/libs.versions.toml`, al final de `[versions]`:

   ```toml
   work = "2.11.2"
   ```

   Y al final de `[libraries]`:

   ```toml
   androidx-work-runtime = { group = "androidx.work", name = "work-runtime", version.ref = "work" }
   ```

3. En `app/build.gradle.kts`, dentro de `dependencies { }`, debajo de `implementation(libs.androidx.lifecycle.runtime.ktx)`:

   ```kotlin
   implementation(libs.androidx.work.runtime)
   ```

4. En `app/src/main/AndroidManifest.xml`, debajo de la primera etiqueta, `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
   ```

5. Pulsa **Sync Now**.

**Comprueba que…** el *Gradle sync* termina sin errores y, al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 5 · Las piezas del aviso

**Qué se consigue.** `Aviso.kt`: el trabajo, programarlo y mostrar la notificación.

**Lo que hay que saber.**

- **`AvisoWorker`** es el trabajo: una clase que hereda de **`Worker`** y escribe en **`doWork`** lo que se hace al llegar la hora. Devuelve `Result.success()` si ha ido bien. Android crea el `Worker` y llama a `doWork` en segundo plano, con la app abierta o cerrada ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)).
- **`programarAviso`**: `OneTimeWorkRequestBuilder<AvisoWorker>()` es la petición de un trabajo de una sola vez; `setInitialDelay`, el retraso; y `WorkManager.getInstance(context).enqueue` se lo encarga a WorkManager.
- **`mostrarAviso`**: la notificación va en un **canal** (`avisos`, que en los ajustes se ve como **Avisos**); se crea con `NotificationChannelCompat` (crearlo otra vez no hace nada). `NotificationCompat.Builder` pone el icono, el título y el texto, y `notify` la muestra.
- `@SuppressLint("MissingPermission")`, como en `ubicacion`: el permiso se pide antes, en la pantalla.

**Qué hay que hacer.**

En `dam.aviso`, crea `Aviso.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/aviso/Aviso.kt</code></summary>

```kotlin
package dam.aviso

import android.annotation.SuppressLint
import android.content.Context
import android.util.Log
import androidx.core.app.NotificationChannelCompat
import androidx.core.app.NotificationCompat
import androidx.core.app.NotificationManagerCompat
import androidx.work.OneTimeWorkRequestBuilder
import androidx.work.WorkManager
import androidx.work.Worker
import androidx.work.WorkerParameters
import java.util.concurrent.TimeUnit

// El trabajo que Android hace en segundo plano cuando llega la hora: mostrar el aviso
class AvisoWorker(context: Context, params: WorkerParameters) : Worker(context, params) {
    override fun doWork(): Result {
        Log.d("aviso", "segundo plano: aviso")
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

// Muestra la notificación en el canal «Avisos». El permiso se pide antes: @SuppressLint
@SuppressLint("MissingPermission")
fun mostrarAviso(context: Context) {
    val gestor = NotificationManagerCompat.from(context)
    val canal = NotificationChannelCompat.Builder("avisos", NotificationManagerCompat.IMPORTANCE_DEFAULT)
        .setName("Avisos")
        .build()
    gestor.createNotificationChannel(canal)
    val notificacion = NotificationCompat.Builder(context, "avisos")
        .setSmallIcon(R.drawable.ic_launcher_foreground)
        .setContentTitle("Recordatorio")
        .setContentText("Es hora de valorar los módulos")
        .build()
    gestor.notify(1, notificacion)
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `class AvisoWorker(…) : Worker(context, params)` | El trabajo que ejecuta WorkManager |
| `override fun doWork(): Result` | Lo que se hace al llegar la hora |
| `OneTimeWorkRequestBuilder<AvisoWorker>().setInitialDelay(segundos, TimeUnit.SECONDS)` | Una vez, dentro de unos segundos |
| `WorkManager.getInstance(context).enqueue(trabajo)` | Se lo encarga a WorkManager |
| `NotificationChannelCompat.Builder("avisos", …).setName("Avisos")` | El canal de las notificaciones |
| `NotificationCompat.Builder(context, "avisos").setSmallIcon(…).setContentTitle(…)` | La notificación |
| `gestor.notify(1, notificacion)` | La muestra |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · La pantalla del aviso

**Qué se consigue.** La pantalla de Compose con el botón, el permiso y el aviso programado.

**Lo que hay que saber.**

- El permiso se pide con un lanzador, como en `ubicacion-android`, pero con **`RequestPermission`**, que pide uno solo y responde con un `Boolean` ([apartado 6](../apuntes.md#6-permisos)).
- `POST_NOTIFICATIONS` existe desde Android 13 (API 33). En versiones anteriores no hay diálogo: `Build.VERSION.SDK_INT >= 33` decide si se pide o se programa directamente.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/aviso/MainActivity.kt</code></summary>

```kotlin
package dam.aviso

import android.Manifest
import android.os.Build
import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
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
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import dam.aviso.ui.theme.AvisoandroidTheme

// aviso-android: una notificación que llega a los 10 segundos, aunque se cierre la app
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            AvisoandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaAviso(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaAviso(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var texto by rememberSaveable { mutableStateOf("") }

    fun programar() {
        Log.d("aviso", "programar: aviso en 10 s")
        programarAviso(context, 10)
        texto = "Aviso programado: llega en 10 segundos"
    }

    // El lanzador muestra el diálogo del permiso de notificaciones y recibe la respuesta
    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { concedido ->
        Log.d("aviso", "permiso: ${if (concedido) "concedido" else "denegado"}")
        if (concedido) programar() else texto = "Sin permiso de notificaciones"
    }

    Column(modifier = modifier.padding(16.dp)) {
        Button(onClick = {
            // Desde Android 13 (API 33) hay que pedir el permiso; antes, no
            if (Build.VERSION.SDK_INT >= 33) {
                pedirPermiso.launch(Manifest.permission.POST_NOTIFICATIONS)
            } else {
                programar()
            }
        }) {
            Text("Avisarme en 10 segundos")
        }
        Text(texto)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { concedido -> … }` | El lanzador del diálogo y qué hacer con la respuesta |
| `pedirPermiso.launch(Manifest.permission.POST_NOTIFICATIONS)` | Muestra el diálogo |
| `if (Build.VERSION.SDK_INT >= 33)` | Solo desde Android 13 hay que pedirlo |
| `programarAviso(context, 10)` | Encarga el aviso para dentro de 10 segundos |

2. Pulsa ▶, abre **Logcat** con el filtro `tag:aviso` y haz lo mismo que en el paso 3.

**Comprueba que…**

- al pulsar, sale el diálogo; al permitir, `Aviso programado: llega en 10 segundos`, y en Logcat `permiso: concedido` y `programar: aviso en 10 s`;
- a los 10 segundos, con la app cerrada, llega la notificación, como en la imagen de la introducción, y en Logcat sale `segundo plano: aviso`.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que las dos encargan el mismo trabajo al mismo WorkManager.

**Lo que hay que saber.**

- En Flutter, workmanager usa por debajo el WorkManager de Android: el trabajo es el mismo, escrito en Dart en lugar de en Kotlin ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)).

**Qué hay que hacer.**

1. Abre a la vez `aviso.dart` y `Aviso.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `aviso-flutter` | `aviso-android` |
|---|---|---|
| Las bibliotecas | workmanager y flutter_local_notifications | WorkManager (`work-runtime`); las notificaciones, en `core-ktx` |
| Configuración aparte | `compileSdk = 37` y el desugaring | — |
| El permiso | `POST_NOTIFICATIONS`, en el manifiesto de `main` | `POST_NOTIFICATIONS`, en el manifiesto |
| Pedirlo | `await requestNotificationsPermission()` | Un lanzador con `RequestPermission` |
| El trabajo | Una función de primer nivel, `@pragma('vm:entry-point')`, con `executeTask` | Una clase `Worker`, con `doWork` |
| Decirle qué ejecutar | `Workmanager().initialize(alLlegarLaHora)`, al arrancar | El tipo de la petición: `OneTimeWorkRequestBuilder<AvisoWorker>` |
| Programarlo | `registerOneOffTask(…, initialDelay: …)` | `setInitialDelay(…)` y `enqueue` |
| La notificación | `show(id, title, body, …)` | `NotificationCompat.Builder` y `notify` |
| El canal | `AndroidNotificationDetails('avisos', 'Avisos')` | `NotificationChannelCompat.Builder("avisos", …)` |
| Con la app cerrada | Android arranca el motor de Dart sin pantalla y ejecuta la función | Android crea el `Worker` y llama a `doWork` |

**Comprueba que…** en los dos proyectos, con la app cerrada, llega la misma notificación a los 10 segundos.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No sale el diálogo y dice `Sin permiso de notificaciones` | Falta el permiso en el manifiesto, o se denegó antes: devuélvelo en **App info** → **Notifications** |
| La compilación de Flutter habla de `desugaring` o de `compileSdk` | Falta la configuración de `android/app/build.gradle.kts` (paso 1) |
| Se programa, pero no llega nada | Se cerró la app con **Force stop**: ciérrala desde las recientes (paso 3) |
| Llega el trabajo (`segundo plano: aviso`), pero no se ve la notificación | El canal **Avisos** está desactivado en **App info** → **Notifications** |
| En Flutter, con la app cerrada no llega | Falta `@pragma('vm:entry-point')` en `alLlegarLaHora` |
| `Unresolved reference 'WorkManager'` | Falta `work-runtime` o el **Sync Now** (paso 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `aviso-flutter` está creado, con los dos paquetes, el permiso y la configuración de Gradle (paso 1) |  |
| `lib/aviso.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa (paso 3) |  |
| En el emulador, con el permiso, la notificación llega a los 10 segundos con la app cerrada (paso 3) |  |
| `aviso-android` está creado con WorkManager y el permiso (paso 4) |  |
| `Aviso.kt` compila (paso 5) |  |
| En el emulador, lo mismo que en Flutter, y en Logcat `segundo plano: aviso` (paso 6) |  |
| En los dos proyectos se localizan el trabajo, dónde se programa y dónde se muestra la notificación (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Añade un segundo botón, **Avisarme ahora**, que muestre la notificación en ese momento, sin WorkManager. Hazlo en las dos versiones.

**Pista.** La pieza ya tiene una función que muestra la notificación. ¿Hace falta programar algo para mostrarla ya?

**Debe salir**, al pulsarlo (con el permiso concedido), la notificación enseguida, y en la consola no sale `segundo plano: aviso`.

<details>
<summary>Solución</summary>

En `main.dart`, debajo del primer botón:

```dart
              FilledButton(
                onPressed: mostrarAviso,
                child: const Text('Avisarme ahora'),
              ),
```

En `MainActivity.kt`, debajo del primer botón:

```kotlin
        Button(onClick = { mostrarAviso(context) }) {
            Text("Avisarme ahora")
        }
```

- `mostrarAviso` es la misma función que ejecuta el trabajo: aquí se llama directamente, desde la pantalla. No hay segundo plano: si la app se cerrara, no habría nada pendiente.
- El permiso lo pide el primer botón; este lo da por concedido. Sin permiso, la notificación no se muestra.

</details>

---

## Más práctica

### 1. Silenciar el canal

Mantén pulsado el icono de `aviso-android` → **App info** → **Notifications** y desactiva **Avisos**. Pulsa el botón, espera 10 segundos y mira Logcat. Después, vuelve a activarlo.

<details>
<summary>Explicación</summary>

En Logcat sale `segundo plano: aviso`: WorkManager ejecuta el trabajo igual. Pero no se ve ninguna notificación, porque la persona ha silenciado ese canal. Los canales dejan a quien usa la app elegir qué avisos quiere, sin quitar el permiso entero.

</details>

### 2. Más tarde, de verdad

En `MainActivity.kt`, cambia `programarAviso(context, 10)` por `programarAviso(context, 120)`. Pulsa el botón, cierra la app desde las recientes y, en el emulador, abre otras apps durante esos dos minutos. Después, déjalo como estaba.

<details>
<summary>Explicación</summary>

La notificación llega a los dos minutos (o un poco después: WorkManager garantiza que se hace, no el segundo exacto). Durante ese tiempo, la app no estaba abierta: el trabajo lo tenía guardado Android. Para un recordatorio de verdad, el retraso sería de horas o de días, con `TimeUnit.HOURS` o `TimeUnit.DAYS`.

</details>

---

## Para ampliar

- **Trabajos que se repiten:** `PeriodicWorkRequestBuilder` (en Flutter, `registerPeriodicTask`) repite el trabajo cada cierto tiempo, como mínimo cada 15 minutos. Con `setConstraints` se pone una condición: solo con Wi-Fi, solo cargando.
- **Abrir la app al tocar la notificación:** `setContentIntent` con un `PendingIntent` de la actividad.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
