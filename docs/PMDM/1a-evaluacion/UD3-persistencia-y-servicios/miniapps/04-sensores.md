# PMDM · Miniapp · sensores

**Para descargar:** los [proyectos terminados](sensores.zip), con las carpetas `sensores-flutter` y `sensores-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`sensores`** cuenta las veces que se **agita** el móvil: en el centro de la pantalla pone `Agita el móvil` y, debajo, `Sacudidas: 0`; con cada sacudida, el número sube. Se hace dos veces: **`sensores-flutter`**, con sensors_plus, y **`sensores-android`**, con el `SensorManager` de Android.

| `sensores-flutter`, tras dos sacudidas | `sensores-android`, tras dos sacudidas |
|---|---|
| ![sensores-flutter en el emulador: «Agita el móvil» y «Sacudidas: 2» en el centro](../img/sensores-flutter.png) | ![sensores-android en el emulador: «Agita el móvil» y «Sacudidas: 2» en el centro](../img/sensores-android.png) |

El concepto es uno: **leer un sensor**, el acelerómetro, mientras se ve la pantalla. El sensor manda valores muchas veces por segundo; la app decide con ellos si ha habido una sacudida y deja de escucharlo al salir, para no gastar batería ([apartado 7](../apuntes.md#7-sensores)). La pieza, en su propio archivo, escucha el acelerómetro y avisa en cada sacudida; la pantalla solo cuenta.

En el emulador no se puede agitar el móvil con la mano: la sacudida se simula desde la terminal, con una orden que pone durante un momento una aceleración de unas tres gravedades.

Se da por hecho lo visto en la UD2 y en [`almacen`](01-almacen.md). Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), sensors_plus 7.1.1
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Mientras se ve la pantalla pasa esto, una y otra vez:

1. **Al mostrarse la pantalla, empieza a escuchar el acelerómetro.** Desde ese momento, el sensor manda la aceleración en los tres ejes (x, y, z) unas cuantas veces por segundo.
2. **Con cada valor, la pieza calcula el módulo**, `√(x² + y² + z²)`, en gravedades. Quieto, vale 1 (la gravedad). Si pasa de **2,7**, es una sacudida, y la pieza avisa; si hace menos de un segundo de la anterior, no, para no contar varias por una.
3. **La pantalla suma una** y se vuelve a dibujar.
4. **Al salir de la pantalla, deja de escuchar.**

```
mostrar la pantalla ──► escuchar el acelerómetro
valor (x, y, z) ──► módulo > 2,7 g ──► sí ──► aviso ──► sacudidas + 1 ──► se vuelve a dibujar
                                    └─► no ──► nada
salir de la pantalla ──► dejar de escuchar
```

En la consola, al abrir la app y agitarla una vez, salen, en este orden,

```
pantalla: sacudidas 0
sensor: sacudida
pantalla: sacudidas 1
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `sensores-flutter`

**Qué se consigue.** El proyecto `sensores-flutter`, con el paquete **sensors_plus**.

**Lo que hay que saber.**

- **sensors_plus** da los sensores de movimiento como **`Stream`**: una corriente de valores que llegan mientras alguien la escucha ([apartado 7](../apuntes.md#7-sensores)). Leer el acelerómetro no necesita ningún permiso.

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name sensores_flutter --platforms android sensores-flutter
   cd sensores-flutter
   flutter pub add sensors_plus
   code .
   ```

2. Crea `.vscode/settings.json` como en `hola-flutter` y recarga VS Code.
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="sensores_flutter"` por `android:label="sensores-flutter"`.

**Comprueba que…** `sensors_plus:` está en `pubspec.yaml` y `flutter analyze` dice `No issues found!`.

---

## Paso 2 · La pieza que detecta las sacudidas

**Qué se consigue.** `lib/sacudidas.dart`: el cálculo de la sacudida y la función que escucha el acelerómetro.

**Lo que hay que saber.**

- `esSacudida` es el cálculo, sin sensor: el módulo dividido entre la gravedad (9,80665 m/s²) da las gravedades; más de 2,7, sacudida ([apartado 7](../apuntes.md#7-sensores)). Al estar aparte, se puede probar sin emulador.
- `accelerometerEventStream()` es el `Stream` del acelerómetro; cada valor, un `AccelerometerEvent` con `x`, `y` y `z`. `samplingPeriod: SensorInterval.uiInterval` pide la frecuencia que basta para la interfaz.
- `listen` empieza a escuchar y devuelve una **suscripción** (`StreamSubscription`): quien la tiene puede **cancelarla** para dejar de escuchar.
- `ultima` guarda la hora de la última sacudida; si la nueva llega antes de un segundo (1000 ms), no cuenta.

**Qué hay que hacer.**

En `lib`, crea `sacudidas.dart` con el contenido del desplegable.

<details>
<summary><code>lib/sacudidas.dart</code></summary>

```dart
import 'dart:async';
import 'dart:math';

import 'package:sensors_plus/sensors_plus.dart';

// Cuántas veces la gravedad tiene que medir la aceleración para contar como sacudida
const umbral = 2.7;

// ¿Es una sacudida? El módulo de la aceleración, en gravedades: en reposo vale 1
bool esSacudida(double x, double y, double z) =>
    sqrt(x * x + y * y + z * z) / 9.80665 > umbral;

// Escucha el acelerómetro y llama a alAgitar en cada sacudida (como mucho, una por segundo).
// Devuelve la suscripción: al salir de la pantalla se cancela, para no gastar batería
StreamSubscription<AccelerometerEvent> escucharSacudidas(void Function() alAgitar) {
  var ultima = DateTime(0);
  return accelerometerEventStream(samplingPeriod: SensorInterval.uiInterval).listen((e) {
    final ahora = DateTime.now();
    if (esSacudida(e.x, e.y, e.z) && ahora.difference(ultima).inMilliseconds > 1000) {
      ultima = ahora;
      alAgitar();
    }
  });
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `sqrt(x * x + y * y + z * z) / 9.80665 > umbral` | El módulo, en gravedades, comparado con el umbral |
| `accelerometerEventStream(samplingPeriod: SensorInterval.uiInterval)` | Los valores del acelerómetro, a la frecuencia de la interfaz |
| `.listen((e) { … })` | Empieza a escuchar: la función se ejecuta con cada valor |
| `ahora.difference(ultima).inMilliseconds > 1000` | Ha pasado más de un segundo desde la última sacudida |
| `alAgitar();` | Avisa a quien la usa |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla que cuenta

**Qué se consigue.** La pantalla que escucha mientras se ve y cuenta las sacudidas.

**Lo que hay que saber.**

- La pantalla empieza a escuchar en **`initState`**, al crearse, y guarda la suscripción en `_escucha`. En **`dispose`**, al quitarse la pantalla, la cancela: así el sensor solo se escucha mientras hace falta ([apartado 7](../apuntes.md#7-sensores)).
- Con cada aviso, `setState` suma una sacudida y la pantalla se vuelve a dibujar, como en `estrellas`.
- La prueba solo comprueba `esSacudida`: en el ordenador no hay acelerómetro.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'dart:async';

import 'package:material_ui/material_ui.dart';

import 'sacudidas.dart';

// sensores-flutter: cuenta las veces que se agita el móvil
void main() {
  runApp(const MaterialApp(
    title: 'sensores-flutter',
    home: PantallaSacudidas(),
  ));
}

class PantallaSacudidas extends StatefulWidget {
  const PantallaSacudidas({super.key});

  @override
  State<PantallaSacudidas> createState() => _PantallaSacudidasState();
}

class _PantallaSacudidasState extends State<PantallaSacudidas> {
  int _sacudidas = 0;
  late final StreamSubscription _escucha;

  @override
  void initState() {
    super.initState();
    // Al mostrarse la pantalla, empieza a escuchar el acelerómetro
    _escucha = escucharSacudidas(() {
      debugPrint('sensor: sacudida');
      setState(() => _sacudidas++);
    });
  }

  @override
  void dispose() {
    _escucha.cancel(); // al salir, deja de escuchar
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    debugPrint('pantalla: sacudidas $_sacudidas');
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            const Text('Agita el móvil'),
            Text('Sacudidas: $_sacudidas'),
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
| `late final StreamSubscription _escucha;` | La suscripción al acelerómetro, que se guarda para cancelarla |
| `_escucha = escucharSacudidas(() { … });` | Empieza a escuchar al crear la pantalla |
| `setState(() => _sacudidas++);` | Una sacudida más, y se vuelve a dibujar |
| `_escucha.cancel();` | Deja de escuchar al quitar la pantalla |

2. Sustituye `test/widget_test.dart` por el del desplegable.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';

import 'package:sensores_flutter/sacudidas.dart';

// Comprueba el cálculo, sin acelerómetro: en reposo no hay sacudida; con unas tres gravedades, sí
void main() {
  test('reposo y sacudida', () {
    expect(esSacudida(0, 9.8, 0), isFalse); // de pie, quieto: solo la gravedad
    expect(esSacudida(0, 0, 9.8), isFalse); // tumbado en la mesa
    expect(esSacudida(30, 0, 9.8), isTrue); // agitado: unas 3,2 gravedades
  });
}
```

</details>

3. `flutter analyze` y `flutter test`, y ejecuta la app en el Pixel 9.
4. Agita el emulador desde la terminal de VS Code (**PowerShell**). La orden pone un momento una aceleración de unas tres gravedades y la devuelve a la normal:

   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu sensor set acceleration 30:0:9.8; Start-Sleep -Milliseconds 300; & $adb emu sensor set acceleration 0:9.8:0
   ```

   Ejecútala dos veces, dejando pasar más de un segundo entre una y otra.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al abrirse la app sale `Sacudidas: 0`, y en la *Debug Console* `pantalla: sacudidas 0`;
- con cada orden, el número sube uno, como en la imagen de la introducción, y en la *Debug Console* salen, en este orden, `sensor: sacudida` y `pantalla: sacudidas 1`.

**Si falla…** Si la terminal no encuentra `adb.exe` (adb, *Android Debug Bridge*), el SDK (*Software Development Kit*) está en otra carpeta: en Android Studio, *File > Settings > Languages & Frameworks > Android SDK* muestra su ruta, y `adb.exe` está en su carpeta `platform-tools`.

---

## Paso 4 · Crear `sensores-android`

**Qué se consigue.** El proyecto `sensores-android`.

**Lo que hay que saber.**

- Los sensores son parte de Android (`android.hardware`): no hace falta ninguna biblioteca ni ningún permiso ([apartado 7](../apuntes.md#7-sensores)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `sensores-android`, Package name `dam.sensores`, Save location `C:\dam\pmdm\sensores-android`.

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 5 · La pieza que detecta las sacudidas

**Qué se consigue.** `Sacudidas.kt`: el mismo cálculo y el composable `AlAgitar`, que escucha el acelerómetro mientras se muestra.

**Lo que hay que saber.**

- El **`SensorManager`** da acceso a los sensores: `getDefaultSensor(Sensor.TYPE_ACCELEROMETER)` devuelve el acelerómetro, o `null` si el móvil no tiene ([apartado 7](../apuntes.md#7-sensores)).
- Un **`SensorEventListener`** recibe cada valor en `onSensorChanged`; `event.values` trae x, y, z. `onAccuracyChanged` se tiene que escribir, aunque no haga nada.
- `registerListener` empieza a escuchar y `unregisterListener` deja de hacerlo. **`DisposableEffect`** hace las dos cosas en Compose: su bloque se ejecuta al mostrarse `AlAgitar`, y **`onDispose`**, al quitarlo.
- `rememberUpdatedState` guarda siempre la última versión de `onSacudida`, aunque la pantalla se vuelva a dibujar con otra.
- `AlAgitar` no dibuja nada: es un composable que solo escucha.

**Qué hay que hacer.**

En `dam.sensores`, crea `Sacudidas.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/sensores/Sacudidas.kt</code></summary>

```kotlin
package dam.sensores

import android.content.Context
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.ui.platform.LocalContext
import kotlin.math.sqrt

// Cuántas veces la gravedad tiene que medir la aceleración para contar como sacudida
private const val UMBRAL = 2.7f

// ¿Es una sacudida? El módulo de la aceleración, en gravedades: en reposo vale 1
fun esSacudida(x: Float, y: Float, z: Float): Boolean =
    sqrt(x * x + y * y + z * z) / SensorManager.GRAVITY_EARTH > UMBRAL

// Escucha el acelerómetro mientras se muestra y avisa con onSacudida (como mucho, una por segundo)
@Composable
fun AlAgitar(onSacudida: () -> Unit) {
    val context = LocalContext.current
    val accion by rememberUpdatedState(onSacudida) // siempre la última versión de la acción
    // DisposableEffect: registra el sensor al mostrarse y lo quita al salir (onDispose)
    DisposableEffect(Unit) {
        val gestor = context.getSystemService(Context.SENSOR_SERVICE) as SensorManager
        val acelerometro = gestor.getDefaultSensor(Sensor.TYPE_ACCELEROMETER)
        var ultima = 0L
        val oyente = object : SensorEventListener {
            override fun onSensorChanged(event: SensorEvent) {
                val (x, y, z) = event.values
                val ahora = System.currentTimeMillis()
                if (esSacudida(x, y, z) && ahora - ultima > 1000) {
                    ultima = ahora
                    accion()
                }
            }

            override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) {}
        }
        // Si el móvil no tiene acelerómetro, no se registra nada
        if (acelerometro != null) {
            gestor.registerListener(oyente, acelerometro, SensorManager.SENSOR_DELAY_UI)
        }
        onDispose { gestor.unregisterListener(oyente) }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `sqrt(x * x + y * y + z * z) / SensorManager.GRAVITY_EARTH > UMBRAL` | El módulo, en gravedades, comparado con el umbral |
| `DisposableEffect(Unit) { … onDispose { … } }` | Al mostrarse, lo de dentro; al quitarse, `onDispose` |
| `gestor.getDefaultSensor(Sensor.TYPE_ACCELEROMETER)` | El acelerómetro, o `null` si no hay |
| `override fun onSensorChanged(event: SensorEvent)` | Se ejecuta con cada valor |
| `gestor.registerListener(oyente, acelerometro, SensorManager.SENSOR_DELAY_UI)` | Empieza a escuchar, a la frecuencia de la interfaz |
| `onDispose { gestor.unregisterListener(oyente) }` | Deja de escuchar |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · La pantalla que cuenta

**Qué se consigue.** La pantalla de Compose que cuenta las sacudidas.

**Lo que hay que saber.**

- Basta con poner `AlAgitar(onSacudida = { … })` dentro de la pantalla: mientras la pantalla lo muestra, escucha ([apartado 7](../apuntes.md#7-sensores)).
- `sacudidas` es el estado, con `rememberSaveable`, como en `formulario-android`: no se pierde al girar.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/sensores/MainActivity.kt</code></summary>

```kotlin
package dam.sensores

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import dam.sensores.ui.theme.SensoresandroidTheme

// sensores-android: cuenta las veces que se agita el móvil
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            SensoresandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaSacudidas(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaSacudidas(modifier: Modifier = Modifier) {
    var sacudidas by rememberSaveable { mutableIntStateOf(0) }
    AlAgitar(onSacudida = {
        Log.d("sensores", "sensor: sacudida")
        sacudidas++
    })
    Log.d("sensores", "pantalla: sacudidas $sacudidas")
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text("Agita el móvil")
        Text("Sacudidas: $sacudidas")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var sacudidas by rememberSaveable { mutableIntStateOf(0) }` | El estado: las sacudidas contadas |
| `AlAgitar(onSacudida = { … sacudidas++ })` | Escucha mientras se muestra; con cada aviso, una más |
| `Text("Sacudidas: $sacudidas")` | El número |

2. Pulsa ▶ y abre **Logcat** con el filtro `tag:sensores`.
3. Ejecuta dos veces la orden de agitar del paso 3 (en la terminal de Android Studio, *View > Tool Windows > Terminal*).

**Comprueba que…**

- al abrirse la app sale `Sacudidas: 0`, y en Logcat `pantalla: sacudidas 0`;
- con cada orden, el número sube uno, como en la imagen de la introducción, y en Logcat salen, en este orden, `sensor: sacudida` y `pantalla: sacudidas 1`.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que las dos escuchan, calculan y dejan de escuchar igual.

**Lo que hay que saber.**

- En las dos, la escucha va unida a la vida de la pantalla: empieza cuando se crea y termina cuando se quita ([apartado 7](../apuntes.md#7-sensores)).

**Qué hay que hacer.**

1. Abre a la vez `sacudidas.dart` y `Sacudidas.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `sensores-flutter` | `sensores-android` |
|---|---|---|
| Quién da los valores | sensors_plus: `accelerometerEventStream()`, un `Stream` | `SensorManager` y un `SensorEventListener` |
| Un valor | `AccelerometerEvent`, con `x`, `y`, `z` | `SensorEvent`, con `values` |
| Empezar a escuchar | `listen`, en `initState` | `registerListener`, en `DisposableEffect` |
| Dejar de escuchar | `cancel()` de la suscripción, en `dispose` | `unregisterListener`, en `onDispose` |
| La frecuencia | `SensorInterval.uiInterval` | `SensorManager.SENSOR_DELAY_UI` |
| La gravedad | `9.80665` | `SensorManager.GRAVITY_EARTH` |
| El cálculo | `esSacudida`, igual | `esSacudida`, igual |
| Probarlo sin emulador | `flutter test`, solo el cálculo | — |
| Simular una sacudida | `adb emu sensor set acceleration` | `adb emu sensor set acceleration` |

**Comprueba que…** en los dos proyectos, la misma orden de agitar suma una sacudida y escribe los mismos dos mensajes.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| La orden de agitar no hace nada | Se ha ejecutado con el emulador cerrado o con otra app delante: la pantalla de la miniapp tiene que estar a la vista |
| Una orden suma dos sacudidas | Falta la espera de un segundo (`ultima`) en la pieza |
| Dos órdenes seguidas suman solo una | Es lo esperado si entre una y otra pasa menos de un segundo: espera un poco más |
| `MissingPluginException` en Flutter | El paquete se añadió con la app abierta: **Stop** y **Run** |
| En Android, `Unresolved reference 'DisposableEffect'` | Falta su `import` (`androidx.compose.runtime.DisposableEffect`): copia el archivo completo del desplegable |
| `adb.exe` no se encuentra | El SDK está en otra carpeta (paso 3) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `sensores-flutter` está creado, con sensors_plus (paso 1) |  |
| `lib/sacudidas.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: en reposo no hay sacudida y con unas tres gravedades sí (paso 3) |  |
| En el emulador, cada orden de agitar suma una, con `sensor: sacudida` y `pantalla: sacudidas …` (paso 3) |  |
| `sensores-android` está creado (paso 4) |  |
| `Sacudidas.kt` compila, con `esSacudida` y `AlAgitar` (paso 5) |  |
| En el emulador, cada orden suma una, y en Logcat los dos mensajes en orden (paso 6) |  |
| En los dos proyectos se localizan dónde empieza y dónde termina la escucha (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Después de **3** sacudidas, la app deja de escuchar el acelerómetro: el texto de arriba pasa a ser `Ya basta`, y las sacudidas siguientes no cuentan. Hazlo en las dos versiones.

**Pista.** En Flutter, la suscripción se puede cancelar en cualquier momento, no solo en `dispose`. En Compose, ¿qué pasa con `DisposableEffect` si `AlAgitar` deja de mostrarse?

**Debe salir**, tras ejecutar cinco veces la orden de agitar, `Ya basta` y `Sacudidas: 3`, y en la consola solo tres `sensor: sacudida`.

<details>
<summary>Solución</summary>

En `main.dart`, dentro del aviso, después de `setState`:

```dart
      if (_sacudidas == 3) {
        _escucha.cancel();
      }
```

y el primer texto: `Text(_sacudidas < 3 ? 'Agita el móvil' : 'Ya basta'),` (sin `const`).

En `MainActivity.kt`, `AlAgitar` solo se muestra mientras haya menos de 3:

```kotlin
    if (sacudidas < 3) {
        AlAgitar(onSacudida = {
            Log.d("sensores", "sensor: sacudida")
            sacudidas++
        })
    }
```

y el primer texto: `Text(if (sacudidas < 3) "Agita el móvil" else "Ya basta")`.

- En Flutter, `cancel()` deja de escuchar en ese momento; `dispose` lo volverá a llamar al salir, y no pasa nada.
- En Compose, al llegar a 3, `AlAgitar` deja de estar en la pantalla y su `DisposableEffect` ejecuta `onDispose`, que quita el oyente. No hace falta escribir nada para dejar de escuchar: basta con dejar de mostrarlo.

</details>

---

## Más práctica

### 1. Mover el móvil despacio

En el emulador, *Extended controls* (los tres puntos de su barra) → **Virtual sensors** → **Device Pose**. Gira el móvil virtual con el ratón y mira los valores de **Accelerometer** abajo.

<details>
<summary>Explicación</summary>

Los tres valores cambian al girarlo, porque la gravedad se reparte de otra forma entre los ejes; pero el módulo sigue siendo unos 9,8 m/s², 1 gravedad, y no cuenta ninguna sacudida. Una sacudida es un cambio brusco, que suma aceleración a la de la gravedad.

</details>

### 2. Un umbral más bajo

En las dos piezas, cambia el umbral de `2.7` a `1.1` y agita con una aceleración pequeña:

```powershell
$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu sensor set acceleration 0:9.8:5; Start-Sleep -Milliseconds 300; & $adb emu sensor set acceleration 0:9.8:0
```

Después, vuelve a poner `2.7`.

<details>
<summary>Explicación</summary>

Con 1,1 cuenta una sacudida: el módulo de (0, 9,8, 5) es unos 11 m/s², 1,12 gravedades. Con 2,7, no. Un umbral bajo cuenta como sacudida casi cualquier movimiento, como andar con el móvil en la mano; uno alto obliga a agitarlo de verdad.

</details>

---

## Para ampliar

- **Otros sensores:** con `Sensor.TYPE_LIGHT` (luz, en lux) o `Sensor.TYPE_PROXIMITY` (proximidad) la pieza es la misma, con otro tipo y otro cálculo. `getSensorList(Sensor.TYPE_ALL)` dice cuáles tiene el móvil. sensors_plus da también el giroscopio, el magnetómetro y el barómetro.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
