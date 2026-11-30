# PMDM · Miniapp · giro

**Para descargar:** los [proyectos terminados](giro.zip), con las carpetas `giro-flutter` y `giro-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`giro`** es la pantalla de [`estrellas`](01-estrellas.md) con una línea más, que dice si la pantalla está en vertical o en horizontal. Se elige una nota, se gira el móvil y la nota sigue ahí, en las dos versiones: **`giro-flutter`** y **`giro-android`**.

| `giro-flutter`, girado con la nota en 4 | `giro-android`, girado con la nota en 4 |
|---|---|
| ![giro-flutter en el emulador, en horizontal: cuatro estrellas llenas, «Nota: 4» y «Pantalla en horizontal»](../img/giro-flutter.png) | ![giro-android en el emulador, en horizontal: cuatro estrellas llenas, «Nota: 4» y «Pantalla en horizontal»](../img/giro-android.png) |

En `estrellas` ya se vio que, al girar, `estrellas-android` pierde la nota y `estrellas-flutter` no. El concepto de esta miniapp es **el ciclo de vida**: qué hace el sistema con la pantalla al abrirla, al girarla y al cerrarla, y dónde hay que guardar el estado para que no se pierda.

- En **Android**, al girar, la actividad se destruye y se vuelve a crear. La nota se guarda en un **ViewModel**, `GiroViewModel`, que vive fuera de la actividad y que Android conserva.
- En **Flutter**, la actividad no se vuelve a crear: solo se vuelve a ejecutar `build` con el tamaño nuevo, y el `State` sigue siendo el mismo.

El componente `Estrellas` es el de `estrellas`, copiado tal cual. Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0)
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Lifecycle 2.11.0
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Con la nota en 4, al girar el móvil pasa esto, en este orden:

1. **Android cambia la orientación** de la pantalla.
2. **En Android**, destruye la actividad (`onPause`, `onStop`, `onDestroy`) y crea otra (`onCreate`, `onStart`, `onResume`). La pantalla nueva pide el ViewModel y recibe **el mismo**, con la nota en 4. **En Flutter**, la actividad sigue: Flutter recibe el tamaño nuevo y vuelve a ejecutar `build`, en el mismo `State`, con `_nota` en 4.
3. **Se dibuja la pantalla en horizontal**, con la nota en 4.

```
girar ──► Android: onPause, onStop, onDestroy ──► onCreate, onStart, onResume ──► ViewModel (el mismo) ──► nota 4
      └─► Flutter: la actividad sigue ──► build (el mismo State) ──► nota 4
```

Al girar con la nota en 4, en Logcat (`tag:giro`) sale, en este orden,

```
ciclo: onPause
ciclo: onStop
ciclo: onDestroy
ciclo: onCreate
ciclo: onStart
ciclo: onResume
pantalla: nota 4, horizontal
```

y en la *Debug Console* de Flutter, una sola línea: `pantalla: nota 4, horizontal`.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `giro-flutter`

**Qué se consigue.** El proyecto `giro-flutter`, con el componente `Estrellas` de `estrellas-flutter`.

**Lo que hay que saber.**

- Es el mismo flujo de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter)).
- `estrellas.dart` se copia tal cual: recibe la nota y avisa con `onChanged`, y no depende de nada más.

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name giro_flutter --platforms android giro-flutter
   Copy-Item estrellas-flutter\lib\estrellas.dart giro-flutter\lib\
   code giro-flutter
   ```

2. Crea `.vscode/settings.json` con el mismo contenido que en `hola-flutter` y recarga VS Code (**Developer: Reload Window**).
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="giro_flutter"` por `android:label="giro-flutter"`.

**Comprueba que…** en `lib` están `main.dart` y `estrellas.dart`, y `flutter analyze` dice `No issues found!`.

---

## Paso 2 · La pantalla y su ciclo de vida

**Qué se consigue.** La pantalla de `estrellas` con dos mensajes más: uno al crear el `State` y otro, con la orientación, cada vez que se dibuja.

**Lo que hay que saber.**

- El `State` de un `StatefulWidget` tiene su **ciclo de vida**: Flutter lo crea una vez (`createState`), ejecuta **`initState`** una vez, y después **`build`** cada vez que hay que dibujar; al quitarlo de la pantalla, **`dispose`** ([apartado 5](../apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- En `initState`, lo primero es `super.initState()`.
- `MediaQuery.orientationOf(context)` es la orientación de la pantalla: `Orientation.portrait` (vertical) u `Orientation.landscape` (horizontal). Al usarla en `build`, Flutter vuelve a ejecutar `build` cuando cambia.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'estrellas.dart';

// giro-flutter: qué pasa con el estado al girar la pantalla
void main() {
  runApp(const MaterialApp(
    title: 'giro-flutter',
    home: PantallaGiro(),
  ));
}

class PantallaGiro extends StatefulWidget {
  const PantallaGiro({super.key});

  @override
  State<PantallaGiro> createState() => _PantallaGiroState();
}

class _PantallaGiroState extends State<PantallaGiro> {
  int _nota = 0; // el estado: la nota elegida

  // Una sola vez, al crear el State
  @override
  void initState() {
    super.initState();
    debugPrint('ciclo: initState');
  }

  // Cada vez que hay que dibujar la pantalla
  @override
  Widget build(BuildContext context) {
    final vertical = MediaQuery.orientationOf(context) == Orientation.portrait;
    final orientacion = vertical ? 'vertical' : 'horizontal';
    debugPrint('pantalla: nota $_nota, $orientacion');
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Estrellas(
              nota: _nota,
              onChanged: (nueva) => setState(() => _nota = nueva),
            ),
            Text('Nota: $_nota'),
            Text('Pantalla en $orientacion'),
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
| `void initState() { super.initState(); … }` | Se ejecuta una sola vez, al crear el `State`: escribe `ciclo: initState` |
| `MediaQuery.orientationOf(context) == Orientation.portrait` | ¿Está en vertical? |
| `debugPrint('pantalla: nota $_nota, $orientacion');` | Un mensaje en cada `build`, con la nota y la orientación |
| `Text('Pantalla en $orientacion')` | La orientación, debajo de la nota |

2. Sustituye `test/widget_test.dart` por el del desplegable. La prueba elige la nota 4 y cambia el tamaño de la pantalla de vertical a horizontal, como al girar.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:giro_flutter/main.dart';

// Comprueba que, al girar, la nota se conserva y la pantalla se vuelve a dibujar
void main() {
  testWidgets('al girar se conserva la nota', (tester) async {
    tester.view.physicalSize = const Size(1080, 2400); // vertical
    addTearDown(tester.view.reset);
    await tester.pumpWidget(const MaterialApp(home: PantallaGiro()));

    await tester.tap(find.text('☆').at(3));
    await tester.pump();
    expect(find.text('Pantalla en vertical'), findsOneWidget);

    tester.view.physicalSize = const Size(2400, 1080); // horizontal
    await tester.pump();

    expect(find.text('Pantalla en horizontal'), findsOneWidget);
    expect(find.text('Nota: 4'), findsOneWidget);
  });
}
```

</details>

3. En la terminal de VS Code, `flutter analyze` y `flutter test`.
4. Arranca el emulador, pulsa **Run**, toca la cuarta estrella y gira el emulador con el botón de girar de su barra lateral. Si no gira, activa **Auto-rotate** en los ajustes rápidos del emulador (desliza desde arriba).

**Comprueba que…**

- `flutter analyze` dice `No issues found!`, y `flutter test` termina con `All tests passed!` después de escribir `pantalla: nota 4, horizontal`;
- al abrirse, en la *Debug Console* salen `ciclo: initState` y `pantalla: nota 0, vertical`;
- al tocar la cuarta, sale `pantalla: nota 4, vertical`;
- al girar, la pantalla dice `Nota: 4` y `Pantalla en horizontal`, como en la imagen de la introducción, y en la *Debug Console* sale **solo** `pantalla: nota 4, horizontal`: no vuelve a salir `ciclo: initState`.

**Si falla…** Si al girar no sale ningún mensaje, la orientación no se usa en `build`: falta `MediaQuery.orientationOf(context)`.

---

## Paso 3 · Por qué Flutter no pierde el estado

**Qué se consigue.** Encontrar en el proyecto la línea que hace que Android no vuelva a crear la actividad de Flutter al girar.

**Lo que hay que saber.**

- Una app de Flutter para Android es **una sola actividad**, `MainActivity`, que dibuja toda la app ([apartado 5](../apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- En el manifiesto, **`android:configChanges`** dice qué cambios de configuración atiende la propia actividad. Con `orientation` y `screenSize` en la lista, Android no la destruye al girar: le avisa del tamaño nuevo, y Flutter vuelve a ejecutar `build`.
- `flutter create` ya pone esa línea; no hay que escribir nada.

**Qué hay que hacer.**

1. Abre `android/app/src/main/AndroidManifest.xml` y busca la etiqueta `<activity`.
2. Lee el valor de `android:configChanges`.

**Comprueba que…** la actividad `.MainActivity` tiene `android:configChanges="orientation|keyboardHidden|keyboard|screenSize|smallestScreenSize|locale|layoutDirection|fontScale|screenLayout|density|uiMode"`, con `orientation` y `screenSize` entre los valores.

---

## Paso 4 · Crear `giro-android` y su biblioteca

**Qué se consigue.** El proyecto `giro-android`, con la biblioteca del ViewModel y el componente `Estrellas`.

**Lo que hay que saber.**

- `ViewModel` está en la biblioteca **lifecycle-viewmodel-compose**, que trae también la función `viewModel()` para pedirlo desde un composable ([apartado 6](../apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad)).
- Usa la misma versión que `lifecycle-runtime-ktx`, que ya está en el proyecto: `version.ref = "lifecycleRuntimeKtx"`.
- Al copiar un archivo de Kotlin a otro proyecto, cambia su primera línea, el `package`.

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `giro-android`, Package name `dam.giro`, Save location `C:\dam\pmdm\giro-android`.
2. En `gradle/libs.versions.toml`, al final de la sección `[libraries]`, añade:

   ```toml
   androidx-lifecycle-viewmodel-compose = { group = "androidx.lifecycle", name = "lifecycle-viewmodel-compose", version.ref = "lifecycleRuntimeKtx" }
   ```

3. En `app/build.gradle.kts`, dentro de `dependencies { }`, debajo de `implementation(libs.androidx.lifecycle.runtime.ktx)`:

   ```kotlin
   implementation(libs.androidx.lifecycle.viewmodel.compose)
   ```

   Y pulsa **Sync Now**.
4. Copia el componente, en PowerShell:

   ```powershell
   cd C:\dam\pmdm
   Copy-Item estrellas-android\app\src\main\java\dam\estrellas\Estrellas.kt giro-android\app\src\main\java\dam\giro\
   ```

5. En Android Studio, abre `Estrellas.kt` y cambia la primera línea por `package dam.giro`.

**Comprueba que…** el *Gradle sync* termina sin errores, `Estrellas.kt` está en `dam.giro` sin nada en rojo y *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 5 · El ViewModel

**Qué se consigue.** `GiroViewModel.kt`: el estado de la pantalla, fuera de la actividad.

**Lo que hay que saber.**

- Un **ViewModel** guarda el estado de una pantalla y su lógica. Android lo conserva mientras la pantalla exista, **aunque la actividad se destruya y se vuelva a crear** al girar ([apartado 6](../apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad)).
- El estado se agrupa en una `data class`, `GiroUiState`: el **estado de la interfaz** (*UI State*; UI, *User Interface*). Aquí
 solo tiene la nota.
- El ViewModel lo guarda en un **`MutableStateFlow`** privado y lo ofrece como **`StateFlow`**, de solo lectura: fuera se puede leer, pero solo el ViewModel lo cambia.
- `_uiState.update { it.copy(nota = nueva) }` crea una copia del estado con la nota nueva; `copy` lo trae toda `data class`.
- `init { … }` se ejecuta una vez, al crear el ViewModel: su mensaje deja ver cuántas veces se crea.

**Qué hay que hacer.**

Crea en `dam.giro` el archivo `GiroViewModel` (*New > Kotlin Class/File* → **File**), con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/giro/GiroViewModel.kt</code></summary>

```kotlin
package dam.giro

import android.util.Log
import androidx.lifecycle.ViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update

// El estado de la pantalla: lo que tiene que sobrevivir al giro
data class GiroUiState(val nota: Int = 0)

// Guarda el estado fuera de la actividad: Android lo conserva al girar
class GiroViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(GiroUiState())
    val uiState: StateFlow<GiroUiState> = _uiState.asStateFlow()

    init {
        Log.d("giro", "viewmodel: creado")
    }

    fun cambiarNota(nueva: Int) {
        _uiState.update { it.copy(nota = nueva) }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `data class GiroUiState(val nota: Int = 0)` | El estado de la pantalla: la nota, que empieza en 0 |
| `class GiroViewModel : ViewModel()` | El ViewModel: hereda de `ViewModel` |
| `private val _uiState = MutableStateFlow(GiroUiState())` | El estado, que se puede cambiar, solo desde dentro |
| `val uiState: StateFlow<GiroUiState> = _uiState.asStateFlow()` | El mismo estado, de solo lectura, para la pantalla |
| `init { Log.d("giro", "viewmodel: creado") }` | Un mensaje cada vez que se crea un ViewModel |
| `fun cambiarNota(nueva: Int)` | Lo que la pantalla puede pedir: cambiar la nota |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · La actividad y su ciclo de vida

**Qué se consigue.** La actividad, con un mensaje en cada momento de su ciclo de vida, y la pantalla, que lee la nota del ViewModel.

**Lo que hay que saber.**

- Android llama a los métodos del **ciclo de vida** de la actividad en este orden: `onCreate`, `onStart`, `onResume` (la app está en primer plano)… `onPause`, `onStop`, `onDestroy`. Cada uno empieza llamando al de la clase padre, `super` ([apartado 5](../apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- `viewModel()` da el ViewModel de la pantalla: la primera vez lo crea; después de girar, devuelve **el mismo** ([apartado 6](../apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad)).
- `viewModel.uiState.collectAsState()` convierte el `StateFlow` en un estado de Compose: cuando cambia, la pantalla se vuelve a dibujar.
- `onChanged = viewModel::cambiarNota` pasa la función del ViewModel como aviso: el evento sube hasta el ViewModel.
- `LocalConfiguration.current.orientation` es la orientación de la pantalla, como `MediaQuery.orientationOf` en Flutter.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/giro/MainActivity.kt</code></summary>

```kotlin
package dam.giro

import android.content.res.Configuration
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
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalConfiguration
import androidx.lifecycle.viewmodel.compose.viewModel
import dam.giro.ui.theme.GiroandroidTheme

// giro-android: el ciclo de vida de la actividad y el estado en un ViewModel
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        Log.d("giro", "ciclo: onCreate")
        enableEdgeToEdge()
        setContent {
            GiroandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaGiro(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }

    override fun onStart() {
        super.onStart()
        Log.d("giro", "ciclo: onStart")
    }

    override fun onResume() {
        super.onResume()
        Log.d("giro", "ciclo: onResume")
    }

    override fun onPause() {
        super.onPause()
        Log.d("giro", "ciclo: onPause")
    }

    override fun onStop() {
        super.onStop()
        Log.d("giro", "ciclo: onStop")
    }

    override fun onDestroy() {
        super.onDestroy()
        Log.d("giro", "ciclo: onDestroy")
    }
}

@Composable
fun PantallaGiro(modifier: Modifier = Modifier, viewModel: GiroViewModel = viewModel()) {
    val uiState by viewModel.uiState.collectAsState()
    val vertical = LocalConfiguration.current.orientation == Configuration.ORIENTATION_PORTRAIT
    val orientacion = if (vertical) "vertical" else "horizontal"
    Log.d("giro", "pantalla: nota ${uiState.nota}, $orientacion")
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Estrellas(nota = uiState.nota, onChanged = viewModel::cambiarNota)
        Text("Nota: ${uiState.nota}")
        Text("Pantalla en $orientacion")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `override fun onStart() { super.onStart(); … }` | Cada método del ciclo de vida llama al de `ComponentActivity` y escribe su mensaje |
| `viewModel: GiroViewModel = viewModel()` | El ViewModel de la pantalla: nuevo la primera vez, el mismo después de girar |
| `val uiState by viewModel.uiState.collectAsState()` | El estado del ViewModel, como estado de Compose |
| `LocalConfiguration.current.orientation == Configuration.ORIENTATION_PORTRAIT` | ¿Está en vertical? |
| `Estrellas(nota = uiState.nota, onChanged = viewModel::cambiarNota)` | La nota baja del ViewModel; el toque sube al ViewModel |

2. Pulsa ▶ y abre **Logcat** con el filtro `tag:giro`. Toca la cuarta estrella y gira el emulador.
3. Pulsa el botón de inicio del emulador (el círculo o la barra de abajo) y vuelve a abrir la app desde las recientes.

**Comprueba que…**

- al abrirse, en Logcat salen `ciclo: onCreate`, `ciclo: onStart`, `ciclo: onResume`, `viewmodel: creado` y `pantalla: nota 0, vertical`;
- al girar con la nota en 4, salen los siete mensajes de la introducción, en ese orden, y la pantalla dice `Nota: 4` y `Pantalla en horizontal`, como en la imagen; **no** vuelve a salir `viewmodel: creado`;
- al ir al inicio salen `ciclo: onPause` y `ciclo: onStop`, y al volver, `ciclo: onStart` y `ciclo: onResume`, con la nota en 4.

**Si falla…** Si `viewModel()` sale en rojo, falta la biblioteca o el **Sync Now** del paso 4, o su `import`: `androidx.lifecycle.viewmodel.compose.viewModel`.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver qué hace cada tecnología al girar y dónde está el estado en cada una.

**Lo que hay que saber.**

- En las dos, el componente `Estrellas` no cambia: lo que cambia es **dónde vive la nota** ([apartado 5](../apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- En Android, el ViewModel sirve también para lo que `rememberSaveable` no puede guardar, como una lista de objetos, y para compartir el estado entre pantallas ([apartado 6](../apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad)).

**Qué hay que hacer.**

1. Abre a la vez `main.dart` y `MainActivity.kt`, y después `GiroViewModel.kt`.
2. Localiza en cada uno las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `giro-flutter` | `giro-android` |
|---|---|---|
| Al girar | La actividad sigue; se vuelve a ejecutar `build` | La actividad se destruye y se crea otra |
| Por qué | `android:configChanges` en el manifiesto | Es lo que hace Android por defecto |
| El ciclo de vida que se ve | El del `State`: `initState`, `build`, `dispose` | El de la actividad: `onCreate` … `onDestroy` |
| Una sola vez | `initState` | `onCreate`, en cada actividad nueva; `init` del ViewModel, una vez |
| Dónde vive la nota | `int _nota`, en el `State` | `GiroUiState`, en el `GiroViewModel` |
| Cambiar la nota | `setState(() => _nota = nueva)` | `viewModel.cambiarNota(nueva)`, que hace `_uiState.update { … }` |
| Leer la nota | `_nota` | `viewModel.uiState.collectAsState()` |
| La orientación | `MediaQuery.orientationOf(context)` | `LocalConfiguration.current.orientation` |
| Al girar, en la consola | `pantalla: nota 4, horizontal` | Seis mensajes del ciclo y `pantalla: nota 4, horizontal` |

**Comprueba que…** en las dos apps, con la nota en 4, girar deja `Nota: 4` y `Pantalla en horizontal`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| El emulador no gira | Activa **Auto-rotate** en los ajustes rápidos del emulador (desliza desde arriba) |
| `flutter analyze` da errores en `test/widget_test.dart` que hablan de `MyApp` | Sigue la prueba del contador: cámbiala por la del paso 2 |
| `Target of URI doesn't exist: 'estrellas.dart'` | Falta copiar `estrellas.dart` de `estrellas-flutter` (paso 1) |
| `Estrellas.kt` en rojo con `package dam.estrellas` | Cambia la primera línea por `package dam.giro` (paso 4) |
| `Unresolved reference 'viewModel'` o `'lifecycle'` | Falta la biblioteca, el **Sync Now** o el `import` (pasos 4 y 6) |
| Al girar, en Android, la nota vuelve a 0 | La pantalla no usa el ViewModel: la nota se guarda en un `remember` (paso 6) |
| Logcat muestra demasiados mensajes | Escribe `tag:giro` en su filtro |
| Sale `viewmodel: creado` en cada giro | `GiroViewModel()` se está creando a mano; tiene que ser `viewModel()` (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `giro-flutter` está creado, con `estrellas.dart` copiado tal cual (paso 1) |  |
| `flutter test` pasa: al cambiar de vertical a horizontal, la nota sigue en 4 (paso 2) |  |
| En el emulador, al girar `giro-flutter`, sale solo `pantalla: nota 4, horizontal`, sin `ciclo: initState` (paso 2) |  |
| En el manifiesto de `giro-flutter` se localiza `android:configChanges` (paso 3) |  |
| `giro-android` tiene la biblioteca del ViewModel y `Estrellas.kt` en `dam.giro` (paso 4) |  |
| `GiroViewModel.kt` existe y el proyecto compila (paso 5) |  |
| En Logcat, al girar, salen los seis mensajes del ciclo en orden y la nota sigue en 4, sin `viewmodel: creado` (paso 6) |  |
| En los dos proyectos se localiza dónde vive la nota y qué se ejecuta al girar (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Añade a `giro-android` un botón **Borrar** debajo de la orientación, que deja la nota en 0. El botón no cambia la nota él mismo: se lo pide al ViewModel con una función nueva, `borrar`.

**Pista.** El ViewModel ya sabe cambiar la nota. En la pantalla, `Button(onClick = …) { Text("Borrar") }`, con su `import`, `androidx.compose.material3.Button`.

**Debe salir**, con la nota en 4, al pulsar **Borrar**: `pantalla: nota 0, vertical` y cinco estrellas vacías. Al girar, sigue en 0.

<details>
<summary>Solución</summary>

En `GiroViewModel.kt`, dentro de la clase:

```kotlin
    fun borrar() {
        _uiState.update { it.copy(nota = 0) }
    }
```

En `PantallaGiro`, después de `Text("Pantalla en $orientacion")`:

```kotlin
        Button(onClick = viewModel::borrar) {
            Text("Borrar")
        }
```

- La pantalla no cambia el estado: avisa al ViewModel, que es el único que puede cambiarlo, porque `_uiState` es privado.
- `borrar()` también podría ser `cambiarNota(0)`. Con un nombre propio, la pantalla dice qué quiere, no cómo se hace.

</details>

---

## Más práctica

### 1. Sin `configChanges`

En `giro-flutter`, en el manifiesto, borra `orientation|` y `screenSize|` de `android:configChanges`. Para la app, ejecútala otra vez con **Run** (no basta el *hot reload*: el manifiesto es de Android), pon la nota en 4 y gira. Después déjalo como estaba.

<details>
<summary>Explicación</summary>

La nota vuelve a 0 y en la *Debug Console* sale otra vez `ciclo: initState`: sin esos valores, Android destruye la actividad al girar, como en `giro-android`, y Flutter vuelve a empezar la app con un `State` nuevo. Por eso `flutter create` los pone.

</details>

### 2. Cerrar la app

En `giro-android`, con la nota en 4, cierra la app desde las recientes (deslízala hacia arriba) y vuelve a abrirla. ¿Qué nota tiene? ¿Sale `ciclo: onDestroy`?

<details>
<summary>Explicación</summary>

Sale con la nota en 0 y `viewmodel: creado`: el ViewModel solo sobrevive a los cambios de configuración, como el giro. Si la app se cierra, se pierde. Al cerrarla desde las recientes puede no salir `ciclo: onDestroy`, porque Android termina el proceso. Para que los datos duren después de cerrar la app hay que guardarlos en el móvil, que es lo que se ve en la UD3.

</details>

---

## Para ampliar

- **El ciclo de vida de la app en Flutter:** `AppLifecycleListener` avisa de cuándo la app pasa a segundo plano y vuelve (`inactive`, `hidden`, `paused`, `resumed`), como `onPause` y `onResume` en Android.
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
