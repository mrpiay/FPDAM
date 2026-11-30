# PMDM · Miniapp · ajustes

**Para descargar:** los [proyectos terminados](ajustes.zip), con las carpetas `ajustes-flutter` y `ajustes-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`ajustes`** muestra un **peso**, un número de 1 a 5, con un botón **−** y otro **+** a los lados. Al cambiarlo, se guarda como una **preferencia** de la app: al cerrarla y volver a abrirla, el peso sigue siendo el mismo. Se hace dos veces: **`ajustes-flutter`**, con shared_preferences, y **`ajustes-android`**, con DataStore.

| `ajustes-flutter`, con el peso en 3, tras cerrarla y abrirla | `ajustes-android`, con el peso en 3, tras cerrarla y abrirla |
|---|---|
| ![ajustes-flutter en el emulador: «− Peso: 3 +» en el centro de la pantalla](../img/ajustes-flutter.png) | ![ajustes-android en el emulador: «− Peso: 3 +» en el centro de la pantalla](../img/ajustes-android.png) |

El concepto es uno: **recordar una preferencia**, un valor suelto con su nombre (la **clave**, `peso`). Para muchos registros está la base de datos de [`almacen`](01-almacen.md); para un valor suelto basta una preferencia ([apartado 1](../apuntes.md#1-lo-que-se-guarda-en-el-móvil)). Hay dos piezas, cada una en su archivo: las funciones que leen y guardan el peso, y el componente `FilaPeso`, que lo muestra con **−** y **+**.

Se da por hecho lo visto en [`almacen`](01-almacen.md). Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), shared_preferences 2.5.6
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, DataStore 1.2.1
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al pulsar **+** pasa esto, siempre en este orden, como en `almacen`:

1. **Se pulsa +.** `FilaPeso` avisa con `onChanged(2)`, y la pantalla **guarda** el peso nuevo con la clave `peso`.
2. **Se vuelve a leer el peso.** En Flutter, la pantalla lo lee otra vez; en Android, DataStore avisa solo de que ha cambiado.
3. **La pantalla se vuelve a dibujar** con lo leído: `Peso: 2`.

Al abrir la app, solo pasan los pasos 2 y 3. La primera vez, la clave `peso` todavía no existe, y la lectura da el valor por defecto: 1.

```
+ ──► onChanged(2) ──► guardar peso = 2 ──► leer peso ──► se vuelve a dibujar: Peso: 2
abrir la app ───────────────────────────► leer peso ──► se vuelve a dibujar
```

Al abrir la app por primera vez y pulsar **+** salen, en este orden,

```
leer: peso 1
guardar: peso 2
leer: peso 2
```

y al cerrarla y volver a abrirla, `leer: peso 2`.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `ajustes-flutter`

**Qué se consigue.** El proyecto `ajustes-flutter`, con el paquete **shared_preferences**.

**Lo que hay que saber.**

- Es el mismo flujo de `almacen-flutter`, con otro paquete ([apartado 3](../apuntes.md#3-preferencias-shared_preferences-y-datastore)).

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name ajustes_flutter --platforms android ajustes-flutter
   cd ajustes-flutter
   flutter pub add shared_preferences
   code .
   ```

2. Crea `.vscode/settings.json` como en `hola-flutter` y recarga VS Code (**Developer: Reload Window**).
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="ajustes_flutter"` por `android:label="ajustes-flutter"`.

**Comprueba que…** en `pubspec.yaml` está `shared_preferences:` en `dependencies`, y que `flutter analyze` dice `No issues found!`.

---

## Paso 2 · Leer y guardar el peso, y `FilaPeso`

**Qué se consigue.** Las dos piezas: `lib/ajustes.dart`, con `leerPeso` y `guardarPeso`, y `lib/fila_peso.dart`, con el componente.

**Lo que hay que saber.**

- `SharedPreferences.getInstance()` da el almacén de preferencias de la app. `getInt(clave)` lee un número y `setInt(clave, valor)` lo guarda ([apartado 3](../apuntes.md#3-preferencias-shared_preferences-y-datastore)).
- Si la clave no existe, `getInt` da `null`, y `?? 1` lo cambia por el valor por defecto.
- Las dos funciones reciben la **clave**: así sirven para cualquier peso, no solo para uno.
- `FilaPeso` es un componente como `Estrellas`: muestra el peso que recibe y avisa con `onChanged`. No sabe nada de preferencias. `onPressed: null` desactiva **−** en el 1 y **+** en el 5.

**Qué hay que hacer.**

En `lib`, crea `ajustes.dart` y `fila_peso.dart` con el contenido de los desplegables.

<details>
<summary><code>lib/ajustes.dart</code></summary>

```dart
import 'package:shared_preferences/shared_preferences.dart';

// Las preferencias de la app: pares clave y valor, guardados en el móvil

// Lee el peso guardado con esa clave; 1 si no hay ninguno
Future<int> leerPeso(String clave) async {
  final preferencias = await SharedPreferences.getInstance();
  return preferencias.getInt(clave) ?? 1;
}

// Guarda el peso con esa clave
Future<void> guardarPeso(String clave, int peso) async {
  final preferencias = await SharedPreferences.getInstance();
  await preferencias.setInt(clave, peso);
}
```

</details>

<details>
<summary><code>lib/fila_peso.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

// Una fila «nombre: peso» con − y +: muestra el peso que recibe y avisa con onChanged (de 1 a 5)
class FilaPeso extends StatelessWidget {
  const FilaPeso({
    super.key,
    required this.nombre,
    required this.peso,
    required this.onChanged,
  });

  final String nombre;
  final int peso;
  final ValueChanged<int> onChanged;

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        TextButton(
          onPressed: peso > 1 ? () => onChanged(peso - 1) : null,
          child: const Text('−'),
        ),
        Text('$nombre: $peso'),
        TextButton(
          onPressed: peso < 5 ? () => onChanged(peso + 1) : null,
          child: const Text('+'),
        ),
      ],
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `await SharedPreferences.getInstance()` | El almacén de preferencias de la app |
| `preferencias.getInt(clave) ?? 1` | El número guardado con esa clave, o 1 si no hay ninguno |
| `await preferencias.setInt(clave, peso)` | Guarda el número con esa clave |
| `onPressed: peso > 1 ? () => onChanged(peso - 1) : null` | **−** avisa con un peso menos; en el 1, desactivado |
| `Text('$nombre: $peso')` | `Peso: 2` |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla del peso

**Qué se consigue.** La pantalla con `FilaPeso`: al cambiar el peso se guarda, y al cerrar y abrir la app sigue igual.

**Lo que hay que saber.**

- La pantalla guarda en su estado el peso **leído** (`_peso`). `_leer` lo pide y lo guarda con `setState`; `initState` lo llama al crear la pantalla, como en `almacen` ([apartado 3](../apuntes.md#3-preferencias-shared_preferences-y-datastore)).
- `_cambiar` guarda el peso nuevo y vuelve a leer: lo que se ve es lo guardado.
- Mientras llega la primera lectura, la pantalla muestra `Peso: 1`, el valor con que empieza `_peso`.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'ajustes.dart';
import 'fila_peso.dart';

// ajustes-flutter: un peso que sigue ahí al cerrar la app
void main() {
  runApp(const MaterialApp(
    title: 'ajustes-flutter',
    home: PantallaAjustes(),
  ));
}

class PantallaAjustes extends StatefulWidget {
  const PantallaAjustes({super.key});

  @override
  State<PantallaAjustes> createState() => _PantallaAjustesState();
}

class _PantallaAjustesState extends State<PantallaAjustes> {
  int _peso = 1;

  @override
  void initState() {
    super.initState();
    _leer();
  }

  // Lee el peso guardado y vuelve a dibujar la pantalla con él
  Future<void> _leer() async {
    final peso = await leerPeso('peso');
    debugPrint('leer: peso $peso');
    setState(() => _peso = peso);
  }

  // Guarda el peso nuevo y vuelve a leer
  Future<void> _cambiar(int nuevo) async {
    debugPrint('guardar: peso $nuevo');
    await guardarPeso('peso', nuevo);
    await _leer();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Center(
        child: FilaPeso(nombre: 'Peso', peso: _peso, onChanged: _cambiar),
      ),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `final peso = await leerPeso('peso');` | Lee el peso de la clave `peso` |
| `setState(() => _peso = peso);` | Lo guarda en el estado y vuelve a dibujar |
| `await guardarPeso('peso', nuevo);` y después `_leer()` | Guarda y vuelve a leer: el flujo de la introducción |
| `FilaPeso(nombre: 'Peso', peso: _peso, onChanged: _cambiar)` | El componente: el peso baja y el toque sube |

2. Sustituye `test/widget_test.dart` por el del desplegable. `SharedPreferences.setMockInitialValues` da unas preferencias de prueba, en memoria, con el peso en 3.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'package:ajustes_flutter/main.dart';

// Comprueba el flujo: la pantalla lee el peso guardado (3) y, al pulsar +, guarda 4
void main() {
  testWidgets('lee 3 y guarda 4', (tester) async {
    SharedPreferences.setMockInitialValues({'peso': 3}); // preferencias de prueba, en memoria
    await tester.pumpWidget(const MaterialApp(home: PantallaAjustes()));
    await tester.pumpAndSettle();
    expect(find.text('Peso: 3'), findsOneWidget);

    await tester.tap(find.text('+'));
    await tester.pumpAndSettle();
    expect(find.text('Peso: 4'), findsOneWidget);
    final preferencias = await SharedPreferences.getInstance();
    expect(preferencias.getInt('peso'), 4);
  });
}
```

</details>

3. `flutter analyze` y `flutter test`, y ejecuta la app. Pulsa **+** dos veces.
4. Pulsa **Stop** y abre la app desde su icono en el emulador. Después, pulsa **Run** otra vez.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`, después de escribir `leer: peso 3`, `guardar: peso 4` y `leer: peso 4`;
- la primera vez sale `Peso: 1`, con **−** gris, y en la *Debug Console* `leer: peso 1`;
- al pulsar **+**, `Peso: 2`, y en la *Debug Console* salen, en este orden, `guardar: peso 2` y `leer: peso 2`;
- al abrirla desde el icono, sigue `Peso: 3`, como en la imagen de la introducción, y con **Run**, el primer mensaje es `leer: peso 3`.

---

## Paso 4 · Crear `ajustes-android` y su biblioteca

**Qué se consigue.** El proyecto `ajustes-android`, con **Preferences DataStore**.

**Lo que hay que saber.**

- DataStore es una biblioteca de Jetpack: se añade como Room, en el `toml` y en `app/build.gradle.kts`. No necesita ningún plugin ([apartado 3](../apuntes.md#3-preferencias-shared_preferences-y-datastore)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `ajustes-android`, Package name `dam.ajustes`, Save location `C:\dam\pmdm\ajustes-android`.
2. En `gradle/libs.versions.toml`, al final de `[versions]`:

   ```toml
   datastore = "1.2.1"
   ```

   Y al final de `[libraries]`:

   ```toml
   androidx-datastore-preferences = { group = "androidx.datastore", name = "datastore-preferences", version.ref = "datastore" }
   ```

3. En `app/build.gradle.kts`, dentro de `dependencies { }`, debajo de `implementation(libs.androidx.lifecycle.runtime.ktx)`:

   ```kotlin
   implementation(libs.androidx.datastore.preferences)
   ```

4. Pulsa **Sync Now**.

**Comprueba que…** el *Gradle sync* termina sin errores y, al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 5 · Leer y guardar el peso, y `FilaPeso`

**Qué se consigue.** Las mismas dos piezas en Kotlin: `Ajustes.kt` y `FilaPeso.kt`.

**Lo que hay que saber.**

- `preferencesDataStore(name = "ajustes")` declara el archivo de preferencias de la app, **una vez**, fuera de cualquier función. `by` lo crea la primera vez que se usa `context.ajustes` ([apartado 3](../apuntes.md#3-preferencias-shared_preferences-y-datastore)).
- Cada clave tiene su tipo: `intPreferencesKey("peso")` es una clave de un número.
- `leerPeso` no devuelve un número, sino un **`Flow<Int>`**: `data` avisa con las preferencias cada vez que cambian, y `map` se queda con el peso. Es lo mismo que el `Flow` de Room en `almacen`.
- `guardarPeso` es `suspend`: `edit { }` escribe el archivo y tarda ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)).
- `FilaPeso` es el mismo componente que en Flutter: `TextButton(enabled = …)` lo desactiva en el 1 y en el 5.

**Qué hay que hacer.**

En `dam.ajustes`, crea `Ajustes.kt` y `FilaPeso.kt` con el contenido de los desplegables.

<details>
<summary><code>app/src/main/java/dam/ajustes/Ajustes.kt</code></summary>

```kotlin
package dam.ajustes

import android.content.Context
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map

// Las preferencias de la app: pares clave y valor, en el archivo «ajustes» del móvil
private val Context.ajustes by preferencesDataStore(name = "ajustes")

// El peso guardado con esa clave, como Flow: avisa cada vez que cambia. 1 si no hay ninguno
fun leerPeso(context: Context, clave: String): Flow<Int> =
    context.ajustes.data.map { it[intPreferencesKey(clave)] ?: 1 }

// Guarda el peso con esa clave
suspend fun guardarPeso(context: Context, clave: String, peso: Int) {
    context.ajustes.edit { it[intPreferencesKey(clave)] = peso }
}
```

</details>

<details>
<summary><code>app/src/main/java/dam/ajustes/FilaPeso.kt</code></summary>

```kotlin
package dam.ajustes

import androidx.compose.foundation.layout.Row
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier

// Una fila «nombre: peso» con − y +: muestra el peso que recibe y avisa con onChanged (de 1 a 5)
@Composable
fun FilaPeso(nombre: String, peso: Int, onChanged: (Int) -> Unit, modifier: Modifier = Modifier) {
    Row(modifier = modifier, verticalAlignment = Alignment.CenterVertically) {
        TextButton(enabled = peso > 1, onClick = { onChanged(peso - 1) }) { Text("−") }
        Text("$nombre: $peso")
        TextButton(enabled = peso < 5, onClick = { onChanged(peso + 1) }) { Text("+") }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `private val Context.ajustes by preferencesDataStore(name = "ajustes")` | El archivo de preferencias `ajustes`, uno para toda la app |
| `context.ajustes.data.map { it[intPreferencesKey(clave)] ?: 1 }` | El peso de esa clave, o 1, y otra vez cada vez que cambie |
| `context.ajustes.edit { it[intPreferencesKey(clave)] = peso }` | Guarda el peso con esa clave |
| `TextButton(enabled = peso > 1, onClick = { onChanged(peso - 1) })` | **−** avisa con un peso menos; en el 1, desactivado |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · La pantalla del peso

**Qué se consigue.** La pantalla con `FilaPeso`, en Compose: el peso guardado se muestra solo, y al cambiarlo se guarda.

**Lo que hay que saber.**

- `remember { leerPeso(context, "peso") }` crea el `Flow` una sola vez, y `collectAsState(initial = 1)` lo convierte en estado: cada vez que DataStore avisa, el peso cambia y Compose recompone ([apartado 3](../apuntes.md#3-preferencias-shared_preferences-y-datastore)).
- `LocalContext.current` es el contexto, que DataStore necesita para encontrar su archivo.
- `rememberCoroutineScope()` da un alcance de corrutinas unido a la pantalla: `alcance.launch { guardarPeso(…) }` guarda sin bloquear ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)).
- Al pulsar, la pantalla solo **guarda**: no cambia el peso a mano. El peso nuevo llega por el `Flow`.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/ajustes/MainActivity.kt</code></summary>

```kotlin
package dam.ajustes

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Scaffold
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import dam.ajustes.ui.theme.AjustesandroidTheme
import kotlinx.coroutines.flow.onEach
import kotlinx.coroutines.launch

// ajustes-android: un peso que sigue ahí al cerrar la app
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            AjustesandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaAjustes(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaAjustes(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    val alcance = rememberCoroutineScope()
    // El peso guardado: cada vez que cambia en DataStore, llega aquí y se vuelve a dibujar
    val flujo = remember { leerPeso(context, "peso").onEach { Log.d("ajustes", "leer: peso $it") } }
    val peso by flujo.collectAsState(initial = 1)
    Box(modifier = modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        FilaPeso(nombre = "Peso", peso = peso, onChanged = { nuevo ->
            Log.d("ajustes", "guardar: peso $nuevo")
            alcance.launch { guardarPeso(context, "peso", nuevo) }
        })
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `remember { leerPeso(context, "peso").onEach { Log.d(…) } }` | El `Flow` del peso, creado una vez, con su mensaje `leer:` |
| `val peso by flujo.collectAsState(initial = 1)` | El peso como estado; antes de la primera lectura, 1 |
| `alcance.launch { guardarPeso(context, "peso", nuevo) }` | Guarda en una corrutina |
| `Box(…, contentAlignment = Alignment.Center)` | La fila en el centro de la pantalla |

2. Pulsa ▶ y abre **Logcat** con el filtro `tag:ajustes`. Pulsa **+** dos veces.
3. Pulsa **Stop** (■) y abre la app desde su icono en el emulador.

**Comprueba que…**

- la primera vez sale `Peso: 1` y en Logcat `leer: peso 1`;
- al pulsar **+**, `Peso: 2`, y en Logcat salen, en este orden, `guardar: peso 2` y `leer: peso 2`;
- al abrirla desde el icono, sigue `Peso: 3`, como en la imagen de la introducción, y en Logcat sale `leer: peso 3`.

**Si falla…** Si el peso no cambia al pulsar, pero Logcat escribe `guardar`, la pantalla no está leyendo del `Flow`: comprueba `collectAsState`.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que el flujo es el de `almacen`: guardar, leer y dibujar lo leído.

**Lo que hay que saber.**

- Las dos guardan pares clave y valor en un archivo de la carpeta privada de la app. Como en `almacen`, en Flutter vuelve a leer la pantalla y en Android avisa el `Flow` ([apartado 3](../apuntes.md#3-preferencias-shared_preferences-y-datastore)).

**Qué hay que hacer.**

1. Abre a la vez `ajustes.dart` y `Ajustes.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `ajustes-flutter` | `ajustes-android` |
|---|---|---|
| La biblioteca | shared_preferences | Preferences DataStore |
| El almacén | `SharedPreferences.getInstance()` | `Context.ajustes`, con `preferencesDataStore` |
| La clave | Un texto, `'peso'` | `intPreferencesKey("peso")`, con su tipo |
| Leer | `getInt('peso') ?? 1`, una vez | `data.map { it[clave] ?: 1 }`, un `Flow` que avisa |
| Guardar | `setInt('peso', 3)` | `edit { it[clave] = 3 }`, `suspend` |
| Después de guardar | `_leer()` otra vez y `setState` | Nada: el `Flow` emite y Compose recompone |
| El componente | `FilaPeso`, un `StatelessWidget` | `FilaPeso`, una función `@Composable` |
| Desactivar − y + | `onPressed: null` | `enabled = false` |
| Probarlo sin emulador | `flutter test`, con `setMockInitialValues` | — |

**Comprueba que…** en los dos proyectos, la misma pulsación escribe los mismos mensajes y el peso sigue al cerrar y abrir la app.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `MissingPluginException` en `ajustes-flutter` | El paquete se añadió con la app abierta: **Stop** y **Run** |
| `flutter test` se queda en `Peso: 1` | Falta `SharedPreferences.setMockInitialValues` o `pumpAndSettle` (paso 3) |
| El peso vuelve a 1 al cerrar y abrir la app | Se cambia `_peso` (o el estado) sin llamar a `guardarPeso` |
| `Unresolved reference 'preferencesDataStore'` | Falta la biblioteca o el **Sync Now** (paso 4) |
| `There are multiple DataStores active for the same file` | `preferencesDataStore` está dentro de una función: va una vez, fuera de todo (paso 5) |
| En Android, el peso no cambia al pulsar | La pantalla no lee con `collectAsState` del `Flow` de `leerPeso` (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `ajustes-flutter` está creado, con shared_preferences (paso 1) |  |
| `lib/ajustes.dart` y `lib/fila_peso.dart` existen y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: lee 3 y, al pulsar **+**, guarda 4 (paso 3) |  |
| En el emulador, **+** escribe `guardar` y `leer`, y el peso sigue al cerrar y abrir la app (paso 3) |  |
| `ajustes-android` está creado con DataStore (paso 4) |  |
| `Ajustes.kt` y `FilaPeso.kt` compilan (paso 5) |  |
| En el emulador, **+** escribe `guardar` y `leer` en Logcat, y el peso sigue al cerrar y abrir la app (paso 6) |  |
| En los dos proyectos se localizan la clave, leer, guardar y quién vuelve a leer (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Añade, debajo de la fila, un botón **Restablecer** que **borre** la preferencia `peso`. Hazlo en las dos versiones.

**Pista.** No se trata de guardar un 1: hay que quitar la clave. Después, al leer, la clave ya no existe. ¿Qué peso sale?

**Debe salir**, al pulsarlo con el peso en 4, `Peso: 1` y en la consola `restablecer: peso` y `leer: peso 1`.

<details>
<summary>Solución</summary>

En `ajustes.dart`:

```dart
// Borra el peso de esa clave
Future<void> borrarPeso(String clave) async {
  final preferencias = await SharedPreferences.getInstance();
  await preferencias.remove(clave);
}
```

En `main.dart`, el `body` pasa a ser una columna con la fila y el botón:

```dart
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            FilaPeso(nombre: 'Peso', peso: _peso, onChanged: _cambiar),
            TextButton(
              onPressed: () async {
                debugPrint('restablecer: peso');
                await borrarPeso('peso');
                await _leer();
              },
              child: const Text('Restablecer'),
            ),
          ],
        ),
      ),
```

En `Ajustes.kt`:

```kotlin
// Borra el peso de esa clave
suspend fun borrarPeso(context: Context, clave: String) {
    context.ajustes.edit { it.remove(intPreferencesKey(clave)) }
}
```

En `MainActivity.kt`, el `Box` pasa a tener una `Column` con la fila y el botón (con los `import` de `Column`, `Text` y `TextButton`):

```kotlin
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            FilaPeso(nombre = "Peso", peso = peso, onChanged = { nuevo ->
                Log.d("ajustes", "guardar: peso $nuevo")
                alcance.launch { guardarPeso(context, "peso", nuevo) }
            })
            TextButton(onClick = {
                Log.d("ajustes", "restablecer: peso")
                alcance.launch { borrarPeso(context, "peso") }
            }) { Text("Restablecer") }
        }
```

- Sale 1 porque la clave ya no existe y la lectura da el valor por defecto, el de `?? 1`, como la primera vez que se abre la app.
- En Android no hay que volver a leer: al quitar la clave, cambian las preferencias, y el `Flow` de `leerPeso` avisa con el 1.

</details>

---

## Más práctica

### 1. El archivo de las preferencias

Con el peso en 3 en las dos apps, en la terminal:

```powershell
adb shell run-as dam.ajustes_flutter cat shared_prefs/FlutterSharedPreferences.xml
adb shell run-as dam.ajustes ls files/datastore
```

<details>
<summary>Explicación</summary>

La primera orden muestra un XML (*Extensible Markup Language*) con `<long name="flutter.peso" value="3" />`: shared_preferences guarda en las preferencias de Android, con su propio prefijo, `flutter.`, delante de la clave. La segunda muestra `ajustes.preferences_pb`, el archivo de DataStore, que es binario. Cada app guarda en su carpeta privada (`run-as` entra en ella), y una app no ve las preferencias de la otra: el peso de `ajustes-flutter` y el de `ajustes-android` son independientes.

</details>

### 2. Preferencia o base de datos

¿Dónde guardarías, en una app de notas como `almacen`, el tamaño de letra elegido? ¿Y las notas?

<details>
<summary>Explicación</summary>

El tamaño de letra es un valor suelto: una preferencia. Las notas son muchos registros con la misma forma, que se añaden, se buscan y se borran: una base de datos ([apartado 1](../apuntes.md#1-lo-que-se-guarda-en-el-móvil)).

</details>

---

## Para ampliar

- **Varias preferencias:** con otras claves (`booleanPreferencesKey`, `stringPreferencesKey` en DataStore; `setBool`, `setString` en shared_preferences) se guardan otros tipos. La pantalla de ajustes de una app suele ser una lista de filas como `FilaPeso`, cada una con su clave.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
