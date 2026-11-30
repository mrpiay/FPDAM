# PMDM · Miniapp · ubicacion

**Para descargar:** los [proyectos terminados](ubicacion.zip), con las carpetas `ubicacion-flutter` y `ubicacion-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`ubicacion`** tiene un botón, **¿A qué distancia está el centro?**. Al pulsarlo, la app pide permiso para usar la ubicación, busca dónde está el móvil y muestra a cuántos kilómetros está de un punto fijo, el **centro**: `A 487.1 km del centro`. Se hace dos veces: **`ubicacion-flutter`**, con geolocator, y **`ubicacion-android`**, con el proveedor de ubicación combinada de Google Play Services.

| `ubicacion-flutter`, desde la Puerta del Sol de Madrid | `ubicacion-android`, desde la Puerta del Sol de Madrid |
|---|---|
| ![ubicacion-flutter en el emulador: el botón «¿A qué distancia está el centro?» y debajo «A 487.1 km del centro»](../img/ubicacion-flutter.png) | ![ubicacion-android en el emulador: el botón «¿A qué distancia está el centro?» y debajo «A 487.2 km del centro»](../img/ubicacion-android.png) |

El concepto es uno: **un permiso peligroso y la posición**. La ubicación es un dato personal: la app la declara en el manifiesto, la **pide** a la persona justo cuando la necesita y funciona también si se la niegan ([apartado 6](../apuntes.md#6-permisos)). Con el permiso, pide la posición, calcula la distancia y se queda solo con el resultado: la posición no se guarda en ningún sitio ([apartado 8](../apuntes.md#8-la-ubicación)).

El centro es un punto fijo: la plaza del Obradoiro, en Santiago de Compostela (latitud 42.8806, longitud −8.5446). En el emulador, la posición se pone a mano, desde sus controles o desde la terminal.

Las piezas, en su propio archivo, son tres funciones: pedir el permiso, pedir la posición y calcular la distancia al centro. La pantalla las usa en orden.

Se da por hecho lo visto en [`almacen`](01-almacen.md). Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), geolocator 14.1.2
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, play-services-location 21.2.0
Emulador Pixel 9 con Android 17 (API 37), con Google Play
```

### El flujo

Al pulsar el botón pasa esto, siempre en este orden:

1. **Se comprueba el permiso.** Si ya se tiene, se sigue. Si no, sale el diálogo del sistema: **While using the app**, **Only this time** o **Don't allow**.
2. **Si se deniega**, la pantalla dice `Sin permiso de ubicación` y termina: la app sigue funcionando.
3. **Si se concede, se pide la posición** al sistema, que tarda un momento: `Buscando…`.
4. **Se calcula la distancia** al centro y la pantalla se vuelve a dibujar con ella. La posición se usa para el cálculo y se olvida.

```
botón ──► ¿permiso? ──► no ──► diálogo ──► denegado ──► Sin permiso de ubicación
              │                    └─────► concedido ─┐
              └─► sí ─────────────────────────────────┴─► posición ──► distancia ──► A 487.1 km del centro
```

En la consola, al conceder el permiso desde la Puerta del Sol, salen, en este orden,

```
permiso: concedido
posición: 40.4168, -3.7038
distancia: 487.1 km
```

(en Android, `487.2 km`: el paso 7 explica por qué).

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `ubicacion-flutter` y sus permisos

**Qué se consigue.** El proyecto `ubicacion-flutter`, con el paquete **geolocator** y los dos permisos de ubicación en el manifiesto.

**Lo que hay que saber.**

- **geolocator** pide los permisos de ubicación, da la posición y calcula distancias ([apartado 8](../apuntes.md#8-la-ubicación)).
- Se declaran los dos permisos: `ACCESS_FINE_LOCATION` (precisa) y `ACCESS_COARSE_LOCATION` (aproximada). El diálogo deja elegir a la persona cuál da ([apartado 6](../apuntes.md#6-permisos)).

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name ubicacion_flutter --platforms android ubicacion-flutter
   cd ubicacion-flutter
   flutter pub add geolocator
   code .
   ```

2. Crea `.vscode/settings.json` como en `hola-flutter` y recarga VS Code.
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="ubicacion_flutter"` por `android:label="ubicacion-flutter"`, y añade los permisos justo debajo de la primera línea, `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
       <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
   ```

**Comprueba que…** `geolocator:` está en `pubspec.yaml`, los dos permisos están en el manifiesto de `main` y `flutter analyze` dice `No issues found!`.

---

## Paso 2 · Las tres piezas

**Qué se consigue.** `lib/ubicacion.dart`: el centro, pedir el permiso, la distancia y pedir la posición.

**Lo que hay que saber.**

- `Geolocator.checkPermission()` dice si ya hay permiso; si es `denied`, `requestPermission()` muestra el diálogo y devuelve la respuesta. Con `whileInUse` o `always`, hay permiso ([apartado 6](../apuntes.md#6-permisos)).
- `Geolocator.getCurrentPosition()` pide la posición actual: un `Position` con `latitude` y `longitude`. Tarda, y devuelve un `Future`.
- `Geolocator.distanceBetween` calcula la distancia en metros entre dos puntos; `/ 1000` la pasa a kilómetros. No usa el GPS (*Global Positioning System*): es un cálculo, y por eso se prueba sin emulador.

**Qué hay que hacer.**

En `lib`, crea `ubicacion.dart` con el contenido del desplegable.

<details>
<summary><code>lib/ubicacion.dart</code></summary>

```dart
import 'package:geolocator/geolocator.dart';

// El punto fijo que hace de centro: la plaza del Obradoiro, en Santiago de Compostela
const centroLatitud = 42.8806;
const centroLongitud = -8.5446;

// Pide el permiso si hace falta: true si se concede (basta con la ubicación aproximada)
Future<bool> pedirPermisoUbicacion() async {
  var permiso = await Geolocator.checkPermission();
  if (permiso == LocationPermission.denied) {
    permiso = await Geolocator.requestPermission(); // el diálogo del sistema
  }
  return permiso == LocationPermission.whileInUse || permiso == LocationPermission.always;
}

// Distancia en kilómetros desde un punto hasta el centro
double kmAlCentro(double latitud, double longitud) =>
    Geolocator.distanceBetween(latitud, longitud, centroLatitud, centroLongitud) / 1000;

// La posición actual del móvil. Hace falta el permiso concedido
Future<Position> pedirPosicion() => Geolocator.getCurrentPosition();
```

</details>

| Pieza | Qué hace |
|---|---|
| `const centroLatitud = 42.8806;` y `centroLongitud` | El punto fijo |
| `await Geolocator.checkPermission()` | El permiso que hay ahora |
| `await Geolocator.requestPermission()` | El diálogo del sistema, y la respuesta |
| `Geolocator.distanceBetween(…) / 1000` | La distancia al centro, en kilómetros |
| `Geolocator.getCurrentPosition()` | La posición actual |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla de la distancia

**Qué se consigue.** La pantalla con el botón y el resultado.

**Lo que hay que saber.**

- `_medir` sigue el flujo de la introducción: permiso, posición, distancia. Cada paso espera al anterior con `await` ([apartado 8](../apuntes.md#8-la-ubicación)).
- Si no hay permiso, `return` termina ahí: la app no pide la posición, dice por qué y sigue funcionando.
- La posición solo vive dentro de `_medir`: el estado de la pantalla guarda el **texto** del resultado, no la posición.
- **En el emulador**, la posición se pone en *Extended controls* (los tres puntos de su barra) → **Location**: se busca un sitio y **Set location**. Desde la terminal, `adb emu geo fix <longitud> <latitud>` (adb, *Android Debug Bridge*), con la longitud primero.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` y `test/widget_test.dart` por los de los desplegables.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'ubicacion.dart';

// ubicacion-flutter: a qué distancia está el centro
void main() {
  runApp(const MaterialApp(
    title: 'ubicacion-flutter',
    home: PantallaUbicacion(),
  ));
}

class PantallaUbicacion extends StatefulWidget {
  const PantallaUbicacion({super.key});

  @override
  State<PantallaUbicacion> createState() => _PantallaUbicacionState();
}

class _PantallaUbicacionState extends State<PantallaUbicacion> {
  String _texto = '';

  // Pide el permiso; con él, la posición, y calcula la distancia
  Future<void> _medir() async {
    final concedido = await pedirPermisoUbicacion();
    debugPrint('permiso: ${concedido ? 'concedido' : 'denegado'}');
    if (!concedido) {
      setState(() => _texto = 'Sin permiso de ubicación');
      return;
    }
    setState(() => _texto = 'Buscando…');
    final posicion = await pedirPosicion();
    debugPrint('posición: ${posicion.latitude}, ${posicion.longitude}');
    final km = kmAlCentro(posicion.latitude, posicion.longitude).toStringAsFixed(1);
    debugPrint('distancia: $km km');
    setState(() => _texto = 'A $km km del centro');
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
                onPressed: _medir,
                child: const Text('¿A qué distancia está el centro?'),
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

import 'package:ubicacion_flutter/ubicacion.dart';

// Comprueba el cálculo, sin GPS: desde el centro, 0 km; desde Madrid, 487.1 km
void main() {
  test('distancias al centro', () {
    expect(kmAlCentro(centroLatitud, centroLongitud), 0);
    expect(kmAlCentro(40.4168, -3.7038), closeTo(487.1, 0.05)); // la Puerta del Sol
  });
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `final concedido = await pedirPermisoUbicacion();` | El permiso: el que había o la respuesta al diálogo |
| `if (!concedido) { … return; }` | Sin permiso: lo dice y termina |
| `final posicion = await pedirPosicion();` | La posición, solo dentro de esta función |
| `kmAlCentro(…).toStringAsFixed(1)` | La distancia, con un decimal |
| `setState(() => _texto = 'A $km km del centro');` | El estado es el texto, no la posición |

2. `flutter analyze` y `flutter test`, y ejecuta la app.
3. Pon el emulador en la Puerta del Sol, desde la terminal de VS Code:

   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu geo fix -3.7038 40.4168
   ```

4. Pulsa el botón y, en el diálogo, **While using the app**. Si después sale **For a better experience, your device will need to use Location Accuracy**, pulsa **Turn on**: es el ajuste de Google que activa el proveedor de ubicación combinada, y sale una sola vez.
5. Pon el emulador en el centro (`& $adb emu geo fix -8.5446 42.8806`), espera unos segundos y pulsa otra vez.
6. Quita el permiso (mantén pulsado el icono de la app → **App info** → **Permissions** → **Location** → **Don't allow**), vuelve a la app y pulsa otra vez; en el diálogo, **Don't allow**.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- la primera vez sale el diálogo del permiso; al concederlo, `A 487.1 km del centro`, como en la imagen de la introducción, y en la *Debug Console* `permiso: concedido`, `posición: 40.4168, -3.7038` y `distancia: 487.1 km`;
- desde el centro, `A 0.0 km del centro`, y ya no sale el diálogo;
- al denegar el permiso, `Sin permiso de ubicación` y en la *Debug Console* `permiso: denegado`; la app no se cierra.

**Si falla…** Si sale una distancia de miles de kilómetros, el emulador sigue en su posición de fábrica, en California: pon la posición (paso 3) y vuelve a pulsar.

---

## Paso 4 · Crear `ubicacion-android` y sus permisos

**Qué se consigue.** El proyecto `ubicacion-android`, con la biblioteca de ubicación de Google Play Services y los dos permisos.

**Lo que hay que saber.**

- El **proveedor de ubicación combinada** (*Fused Location Provider*) está en la biblioteca **play-services-location**: elige y mezcla el GPS, las antenas y el Wi-Fi ([apartado 8](../apuntes.md#8-la-ubicación)). Necesita un móvil o un emulador con Google Play, como el Pixel 9.
- Los permisos son los mismos que en Flutter, en el manifiesto de la app.

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `ubicacion-android`, Package name `dam.ubicacion`, Save location `C:\dam\pmdm\ubicacion-android`.
2. En `gradle/libs.versions.toml`, al final de `[versions]`:

   ```toml
   playServicesLocation = "21.2.0"
   ```

   Y al final de `[libraries]`:

   ```toml
   play-services-location = { group = "com.google.android.gms", name = "play-services-location", version.ref = "playServicesLocation" }
   ```

3. En `app/build.gradle.kts`, dentro de `dependencies { }`, debajo de `implementation(libs.androidx.lifecycle.runtime.ktx)`:

   ```kotlin
   implementation(libs.play.services.location)
   ```

4. En `app/src/main/AndroidManifest.xml`, debajo de la primera etiqueta, `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
       <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
   ```

5. Pulsa **Sync Now**.

**Comprueba que…** el *Gradle sync* termina sin errores y, al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 5 · Las tres piezas

**Qué se consigue.** `Ubicacion.kt`: el centro, los permisos, la distancia y pedir la posición.

**Lo que hay que saber.**

- `ContextCompat.checkSelfPermission` dice si ya hay un permiso. Basta con el de la ubicación aproximada: si la persona da la precisa, se conceden los dos ([apartado 6](../apuntes.md#6-permisos)).
- En Android, el diálogo no se muestra con una función: hace falta un **lanzador**, que se crea en la pantalla (paso 6). Por eso aquí solo está la lista de los dos permisos que pedirá, `PERMISOS_UBICACION`.
- `Location.distanceBetween` deja la distancia, en metros, en la primera casilla de un `FloatArray` ([apartado 8](../apuntes.md#8-la-ubicación)).
- `getFusedLocationProviderClient(context).getCurrentLocation(…)` pide la posición actual; no espera: cuando llega, ejecuta lo de `addOnSuccessListener`, y si falla, lo de `addOnFailureListener`. La posición puede llegar como `null` si el sistema no sabe dónde está.
- `@SuppressLint("MissingPermission")`: Android Studio avisa de que la función usa la ubicación sin comprobar el permiso; se comprueba antes de llamarla, en la pantalla.

**Qué hay que hacer.**

En `dam.ubicacion`, crea `Ubicacion.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/ubicacion/Ubicacion.kt</code></summary>

```kotlin
package dam.ubicacion

import android.Manifest
import android.annotation.SuppressLint
import android.content.Context
import android.content.pm.PackageManager
import android.location.Location
import androidx.core.content.ContextCompat
import com.google.android.gms.location.LocationServices
import com.google.android.gms.location.Priority

// El punto fijo que hace de centro: la plaza del Obradoiro, en Santiago de Compostela
const val CENTRO_LATITUD = 42.8806
const val CENTRO_LONGITUD = -8.5446

// Los dos permisos de ubicación: la persona elige si da la precisa o solo la aproximada
val PERMISOS_UBICACION = arrayOf(
    Manifest.permission.ACCESS_FINE_LOCATION,
    Manifest.permission.ACCESS_COARSE_LOCATION
)

// ¿Hay permiso de ubicación? Basta con la aproximada
fun tienePermisoUbicacion(context: Context): Boolean = ContextCompat.checkSelfPermission(
    context, Manifest.permission.ACCESS_COARSE_LOCATION
) == PackageManager.PERMISSION_GRANTED

// Distancia en kilómetros desde un punto hasta el centro
fun kmAlCentro(latitud: Double, longitud: Double): Float {
    val resultado = FloatArray(1)
    Location.distanceBetween(latitud, longitud, CENTRO_LATITUD, CENTRO_LONGITUD, resultado)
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
| `val PERMISOS_UBICACION = arrayOf(… FINE …, … COARSE …)` | Los dos permisos que se piden a la vez |
| `checkSelfPermission(… ACCESS_COARSE_LOCATION) == PERMISSION_GRANTED` | ¿Hay permiso, aunque sea el aproximado? |
| `Location.distanceBetween(…, resultado)` y `resultado[0] / 1000` | La distancia al centro, en kilómetros |
| `getCurrentLocation(Priority.PRIORITY_HIGH_ACCURACY, null)` | La posición actual, con la mayor precisión que permita el permiso |
| `.addOnSuccessListener { alRecibir(it) }` | Cuando llega, avisa con ella |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · La pantalla de la distancia

**Qué se consigue.** La pantalla de Compose con el botón, el diálogo del permiso y el resultado.

**Lo que hay que saber.**

- **`rememberLauncherForActivityResult`** crea el lanzador al dibujar la pantalla. Con **`RequestMultiplePermissions`**, `launch(PERMISOS_UBICACION)` muestra el diálogo, y la respuesta llega a su función: un mapa permiso → concedido ([apartado 6](../apuntes.md#6-permisos)). Con que se conceda uno, hay ubicación.
- El botón comprueba primero si ya hay permiso: si lo hay, mide directamente; si no, lanza el diálogo.
- `medir` es una función dentro del composable: la usan el botón y la respuesta del lanzador.
- Como en Flutter, el estado es el **texto**; la posición solo vive dentro de la función que la recibe.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/ubicacion/MainActivity.kt</code></summary>

```kotlin
package dam.ubicacion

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
import dam.ubicacion.ui.theme.UbicacionandroidTheme
import java.util.Locale

// ubicacion-android: a qué distancia está el centro
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            UbicacionandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaUbicacion(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaUbicacion(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var texto by rememberSaveable { mutableStateOf("") }

    // Con el permiso concedido: se pide la posición y se calcula la distancia
    fun medir() {
        texto = "Buscando…"
        pedirPosicion(context) { posicion ->
            if (posicion == null) {
                texto = "No se sabe dónde estás"
            } else {
                Log.d("ubicacion", "posición: ${posicion.latitude}, ${posicion.longitude}")
                val km = String.format(Locale.ROOT, "%.1f", kmAlCentro(posicion.latitude, posicion.longitude))
                Log.d("ubicacion", "distancia: $km km")
                texto = "A $km km del centro"
            }
        }
    }

    // El lanzador muestra el diálogo del permiso y recibe la respuesta
    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { respuesta ->
        val concedido = respuesta.values.any { it }
        Log.d("ubicacion", "permiso: ${if (concedido) "concedido" else "denegado"}")
        if (concedido) medir() else texto = "Sin permiso de ubicación"
    }

    Column(modifier = modifier.padding(16.dp)) {
        Button(onClick = {
            if (tienePermisoUbicacion(context)) {
                Log.d("ubicacion", "permiso: concedido")
                medir()
            } else {
                pedirPermiso.launch(PERMISOS_UBICACION)
            }
        }) {
            Text("¿A qué distancia está el centro?")
        }
        Text(texto)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `rememberLauncherForActivityResult(ActivityResultContracts.RequestMultiplePermissions()) { respuesta -> … }` | El lanzador del diálogo y qué hacer con la respuesta |
| `respuesta.values.any { it }` | ¿Se ha concedido alguno de los dos? |
| `pedirPermiso.launch(PERMISOS_UBICACION)` | Muestra el diálogo |
| `pedirPosicion(context) { posicion -> … }` | Pide la posición; lo de dentro se ejecuta cuando llega |
| `String.format(Locale.ROOT, "%.1f", …)` | La distancia con un decimal y con punto |

2. Pulsa ▶, abre **Logcat** con el filtro `tag:ubicacion` y haz lo mismo que en el paso 3, desde el punto 3.

**Comprueba que…**

- la primera vez sale el diálogo; al concederlo, desde la Puerta del Sol, `A 487.2 km del centro`, como en la imagen de la introducción, y en Logcat `permiso: concedido`, `posición: 40.4168, -3.7038` y `distancia: 487.2 km`;
- desde el centro, `A 0.0 km del centro`;
- al denegar el permiso, `Sin permiso de ubicación` y en Logcat `permiso: denegado`.

**Si falla…** Si se queda en `Buscando…` o dice `No se sabe dónde estás`, la ubicación del emulador está desactivada: desliza desde arriba y activa **Location**.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que el flujo del permiso es el mismo, aunque se pida de forma distinta.

**Lo que hay que saber.**

- En las dos, el permiso se declara en el manifiesto, se comprueba, se pide si falta y la app sigue si se deniega. Cambia cómo se muestra el diálogo: en Flutter, una función que se espera; en Compose, un lanzador ([apartado 6](../apuntes.md#6-permisos)).
- La distancia sale con una décima de diferencia: geolocator la calcula sobre una esfera, y Android, sobre la forma real de la Tierra, un poco achatada. Para saber si se está en un sitio, la diferencia no importa.

**Qué hay que hacer.**

1. Abre a la vez `ubicacion.dart` y `Ubicacion.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `ubicacion-flutter` | `ubicacion-android` |
|---|---|---|
| La biblioteca | geolocator | play-services-location |
| Los permisos | `ACCESS_FINE_LOCATION` y `ACCESS_COARSE_LOCATION`, en el manifiesto de `main` | Los mismos, en el manifiesto |
| ¿Hay permiso? | `Geolocator.checkPermission()` | `ContextCompat.checkSelfPermission` |
| Pedirlo | `await Geolocator.requestPermission()` | Un lanzador con `RequestMultiplePermissions` |
| La respuesta | El valor que devuelve el `Future` | La función del lanzador |
| La posición | `await Geolocator.getCurrentPosition()` | `getCurrentLocation(…).addOnSuccessListener { … }` |
| La distancia | `Geolocator.distanceBetween`: 487.1 km | `Location.distanceBetween`: 487.2 km |
| Qué se guarda | El texto del resultado | El texto del resultado |
| Probarlo sin emulador | `flutter test`, solo la distancia | — |
| Poner la posición en el emulador | `adb emu geo fix <longitud> <latitud>` | `adb emu geo fix <longitud> <latitud>` |

**Comprueba que…** en los dos proyectos, la misma posición del emulador da la misma distancia (con una décima de diferencia) y los mismos tres mensajes.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No sale el diálogo y dice `Sin permiso de ubicación` | Falta declarar los permisos en el manifiesto (pasos 1 y 4), o se denegó antes: devuélvelo en **App info** → **Permissions** |
| Una distancia de miles de kilómetros | El emulador sigue en California: pon la posición con `adb emu geo fix` (paso 3) |
| Sale el diálogo **Location Accuracy** | Pulsa **Turn on** (paso 3) |
| Se queda en `Buscando…` | La ubicación del emulador está desactivada: actívala en los ajustes rápidos |
| La posición no cambia tras `geo fix` | Espera unos segundos antes de pulsar: el sistema tarda en recibirla |
| `MissingPluginException` en Flutter | El paquete se añadió con la app abierta: **Stop** y **Run** |
| `Unresolved reference 'LocationServices'` | Falta play-services-location o el **Sync Now** (paso 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `ubicacion-flutter` está creado, con geolocator y los dos permisos en el manifiesto (paso 1) |  |
| `lib/ubicacion.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: 0 km desde el centro y 487.1 km desde Madrid (paso 3) |  |
| En el emulador, con permiso, la distancia desde Madrid y desde el centro; sin permiso, `Sin permiso de ubicación` (paso 3) |  |
| `ubicacion-android` está creado con play-services-location y los dos permisos (paso 4) |  |
| `Ubicacion.kt` compila (paso 5) |  |
| En el emulador, lo mismo que en Flutter, y en Logcat `permiso`, `posición` y `distancia` (paso 6) |  |
| En los dos proyectos se localizan dónde se comprueba, se pide y se recibe el permiso (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Si la distancia es de **1 km o menos**, en lugar de la distancia, la pantalla dice `Estás en el centro`. Hazlo en las dos versiones.

**Pista.** La distancia ya está calculada: solo cambia el texto según su valor.

**Debe salir**, desde el Obradoiro, `Estás en el centro`, y desde la Puerta del Sol, como antes, `A 487.1 km del centro` (o `487.2`).

<details>
<summary>Solución</summary>

En `main.dart`, en lugar de las dos últimas líneas de `_medir`:

```dart
    final distancia = kmAlCentro(posicion.latitude, posicion.longitude);
    final km = distancia.toStringAsFixed(1);
    debugPrint('distancia: $km km');
    setState(() => _texto = distancia <= 1 ? 'Estás en el centro' : 'A $km km del centro');
```

(y sin la línea `final km = …` de antes).

En `MainActivity.kt`, dentro de `medir`:

```kotlin
                val distancia = kmAlCentro(posicion.latitude, posicion.longitude)
                val km = String.format(Locale.ROOT, "%.1f", distancia)
                Log.d("ubicacion", "distancia: $km km")
                texto = if (distancia <= 1) "Estás en el centro" else "A $km km del centro"
```

- Se compara el número (`distancia`), no el texto con un decimal (`km`).
- Lo único que sale de la función es el texto: ni la posición ni la distancia se guardan. Con esto basta para saber si alguien está en un sitio, sin quedarse con dónde estaba.

</details>

---

## Más práctica

### 1. Solo la ubicación aproximada

Quita el permiso de las dos apps (**App info** → **Permissions** → **Location** → **Don't allow**). Pulsa el botón y, en el diálogo, elige **Approximate** antes de **While using the app**.

<details>
<summary>Explicación</summary>

La app funciona igual, porque basta con el permiso aproximado, pero la posición tiene menos precisión: la distancia puede variar en unos cientos de metros o en algún kilómetro. Para saber la distancia a otra ciudad es suficiente; para saber si se está en un edificio concreto, quizá no ([apartado 8](../apuntes.md#8-la-ubicación)).

</details>

### 2. Solo esta vez

Quita otra vez el permiso, pulsa el botón y elige **Only this time**. Cierra la app desde las recientes, ábrela y pulsa el botón.

<details>
<summary>Explicación</summary>

Vuelve a salir el diálogo: **Only this time** concede el permiso mientras la app está abierta; al cerrarla, se pierde. Por eso la app lo comprueba cada vez antes de pedir la posición, y no da por hecho que lo tiene porque se lo dieron una vez.

</details>

---

## Para ampliar

- **Seguir la posición:** para una ruta, en lugar de una posición se pide una corriente de posiciones: `Geolocator.getPositionStream` en Flutter y `requestLocationUpdates` en Android; al salir de la pantalla se deja de escuchar, como con los sensores.
- **Mapas:** con la posición y el punto del centro se podría dibujar un mapa con dos marcadores; los mapas de Google necesitan una clave de API ([apartado 11](../apuntes.md#11-mapas)).
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
