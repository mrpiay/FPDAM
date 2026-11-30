# PMDM · Miniapp · navegacion

**Para descargar:** los [proyectos terminados](navegacion.zip), con las carpetas `navegacion-flutter` y `navegacion-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`navegacion`** tiene dos pantallas. La primera es una lista con cuatro módulos: PROG, SI, DI y PMDM. Al tocar uno, se abre la segunda, el detalle, con el nombre de ese módulo en grande. Con la flecha de arriba o con el botón «atrás» del móvil se vuelve a la lista. Se hace dos veces: **`navegacion-flutter`** y **`navegacion-android`**.

| `navegacion-flutter`, la lista | `navegacion-android`, el detalle de SI |
|---|---|
| ![navegacion-flutter en el emulador: la barra «Módulos» y la lista PROG, SI, DI y PMDM](../img/navegacion-flutter.png) | ![navegacion-android en el emulador: la barra con la flecha de volver y «SI», y SI en grande en el centro](../img/navegacion-android.png) |

El concepto es uno: la **navegación entre pantallas**. Las pantallas se guardan en una **pila**: abrir una la pone encima, y volver la quita. La lista y el detalle son dos componentes, cada uno en su archivo: `ListaModulos` avisa con `onElegido` del módulo que se toca, y `DetalleModulo` muestra el nombre que recibe. `ListaModulos` se usa tal cual en `valora`.

Se da por hecho lo visto en [`estrellas`](01-estrellas.md). Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0)
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Navigation Compose 2.10.2
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Cuando se toca un módulo y después se vuelve, pasa esto, siempre en este orden:

1. **Se toca SI.** `ListaModulos` no abre nada: llama a `onElegido('SI')`, para avisar.
2. **La pantalla de la lista pide ir al detalle**, con el módulo: en Flutter, `Navigator.push`; en Compose, `navigate("detalle/SI")`.
3. **El detalle se pone encima de la pila** y se dibuja con `SI`. La lista sigue debajo, tal como estaba.
4. **Se vuelve atrás** con la flecha o con el botón «atrás»: el detalle se quita de la pila (`Navigator.pop` o `popBackStack`) y se ve otra vez la lista.

```
toque en SI ──► onElegido('SI') ──► push / navigate ──► pila: [lista, detalle SI]
atrás ──► pop / popBackStack ──► pila: [lista]
```

Al tocar SI tiene que salir en la consola, en este orden,

```
lista: toque en SI
detalle: SI
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `navegacion-flutter`

**Qué se consigue.** El proyecto `navegacion-flutter`, preparado como `estrellas-flutter`.

**Lo que hay que saber.**

- Es el mismo flujo de `hola`: `flutter create`, el `settings.json` de VS Code y el nombre en el manifiesto ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter)).

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name navegacion_flutter --platforms android navegacion-flutter
   code navegacion-flutter
   ```

2. Crea `.vscode/settings.json` con el mismo contenido que en `hola-flutter` y recarga VS Code (**Developer: Reload Window**).
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="navegacion_flutter"` por `android:label="navegacion-flutter"`.

**Comprueba que…** en el Explorador de VS Code están `lib/main.dart`, `test/widget_test.dart` y `.vscode/settings.json`, y que `flutter analyze` dice `No issues found!`.

---

## Paso 2 · La lista y el detalle

**Qué se consigue.** Los dos componentes, cada uno en su archivo: `lib/lista_modulos.dart` y `lib/detalle_modulo.dart`.

**Lo que hay que saber.**

- `ListaModulos` es como `Estrellas`: no decide qué pasa al tocar, solo avisa con `onElegido` y el nombre del módulo ([apartado 8](../apuntes.md#8-navegación-entre-pantallas)).
- `ListView` es una lista de widgets que se desplaza si no cabe. `ListTile` es una fila de Material, con su texto (`title`) y lo que pasa al tocarla (`onTap`).
- `const modulos = [...]` es la lista de los nombres, fuera de la clase, para poder usarla en otros archivos.
- `DetalleModulo` solo muestra el nombre que recibe, en grande.

**Qué hay que hacer.**

Crea en `lib` los dos archivos (clic derecho sobre `lib` → **New File…**), con el contenido de los desplegables.

<details>
<summary><code>lib/lista_modulos.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

// Los cuatro módulos de la lista
const modulos = ['PROG', 'SI', 'DI', 'PMDM'];

// La lista de los módulos: avisa con onElegido del que se toca
class ListaModulos extends StatelessWidget {
  const ListaModulos({super.key, required this.onElegido});

  final ValueChanged<String> onElegido;

  @override
  Widget build(BuildContext context) {
    return ListView(
      children: [
        for (final modulo in modulos)
          ListTile(
            title: Text(modulo),
            onTap: () => onElegido(modulo),
          ),
      ],
    );
  }
}
```

</details>

<details>
<summary><code>lib/detalle_modulo.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

// El detalle de un módulo: muestra el nombre que recibe
class DetalleModulo extends StatelessWidget {
  const DetalleModulo({super.key, required this.modulo});

  final String modulo;

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Text(modulo, style: const TextStyle(fontSize: 40)),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `final ValueChanged<String> onElegido;` | La función que avisa, ahora con un `String`: el nombre del módulo |
| `for (final modulo in modulos) ListTile(…)` | Una fila por módulo |
| `onTap: () => onElegido(modulo)` | Al tocar la fila, avisa con su módulo |
| `DetalleModulo(modulo: …)` | Recibe el nombre y lo muestra centrado, a 40 puntos |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · Las dos pantallas

**Qué se consigue.** La app con sus dos pantallas: al tocar un módulo se abre su detalle, y con «atrás» se vuelve.

**Lo que hay que saber.**

- **`Navigator`** guarda las pantallas en una pila. `Navigator.push(context, ruta)` pone la ruta encima: es la que se ve ([apartado 8](../apuntes.md#8-navegación-entre-pantallas)).
- **`MaterialPageRoute(builder: …)`** es la ruta: dice qué pantalla se construye. El dato se pasa en el constructor: `PantallaDetalle(modulo: modulo)`.
- Cada pantalla es un `Scaffold` con su `AppBar`. En una pantalla que no es la primera, el `AppBar` pone sola la flecha de volver, que hace `Navigator.pop`; el botón «atrás» del móvil hace lo mismo.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'detalle_modulo.dart';
import 'lista_modulos.dart';

// navegacion-flutter: de la lista de módulos al detalle, y vuelta atrás
void main() {
  runApp(const MaterialApp(
    title: 'navegacion-flutter',
    home: PantallaLista(),
  ));
}

// La primera pantalla: la lista
class PantallaLista extends StatelessWidget {
  const PantallaLista({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Módulos')),
      body: ListaModulos(
        onElegido: (modulo) {
          debugPrint('lista: toque en $modulo');
          Navigator.push(
            context,
            MaterialPageRoute(builder: (context) => PantallaDetalle(modulo: modulo)),
          );
        },
      ),
    );
  }
}

// La segunda pantalla: el detalle del módulo que recibe
class PantallaDetalle extends StatelessWidget {
  const PantallaDetalle({super.key, required this.modulo});

  final String modulo;

  @override
  Widget build(BuildContext context) {
    debugPrint('detalle: $modulo');
    return Scaffold(
      appBar: AppBar(title: Text(modulo)),
      body: DetalleModulo(modulo: modulo),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `home: PantallaLista()` | La primera pantalla de la pila |
| `ListaModulos(onElegido: (modulo) { … })` | Qué hacer con el aviso: escribirlo y abrir el detalle |
| `Navigator.push(context, MaterialPageRoute(…))` | Pone encima de la pila la pantalla que construye `builder` |
| `PantallaDetalle(modulo: modulo)` | La pantalla nueva, con el módulo tocado |
| `AppBar(title: Text(modulo))` | La barra del detalle: el nombre y, sola, la flecha de volver |

2. Sustituye `test/widget_test.dart` por el del desplegable: toca SI, comprueba que está el detalle, vuelve y comprueba que está la lista.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:navegacion_flutter/main.dart';

// Comprueba la navegación: de la lista al detalle de SI, y vuelta a la lista
void main() {
  testWidgets('lista, detalle y vuelta atrás', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: PantallaLista()));

    await tester.tap(find.text('SI'));
    await tester.pumpAndSettle();
    expect(find.byType(PantallaDetalle), findsOneWidget);
    expect(find.text('Módulos'), findsNothing);

    await tester.pageBack();
    await tester.pumpAndSettle();
    expect(find.byType(PantallaDetalle), findsNothing);
    expect(find.text('Módulos'), findsOneWidget);
  });
}
```

</details>

3. En la terminal de VS Code, `flutter analyze` y `flutter test`.
4. Arranca el emulador, pulsa **Run**, toca **SI**, vuelve con la flecha; toca **PMDM** y vuelve con el botón «atrás» del móvil (el gesto de deslizar desde el borde izquierdo o derecho de la pantalla).

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al abrirse, sale la barra **Módulos** y la lista, como en la imagen de la introducción;
- al tocar **SI**, se abre el detalle con **SI** en la barra y en grande en el centro, y en la *Debug Console* salen `lista: toque en SI` y `detalle: SI`;
- con la flecha, y con el botón «atrás», se vuelve a la lista; con «atrás» en la lista, la app se cierra.

**Si falla…** Si al tocar sale `lista: toque en SI` pero no cambia la pantalla, falta el `Navigator.push`.

---

## Paso 4 · Crear `navegacion-android` y su biblioteca

**Qué se consigue.** El proyecto `navegacion-android`, con la biblioteca de navegación y la de los iconos.

**Lo que hay que saber.**

- La navegación de Compose está en una biblioteca aparte, **Navigation Compose**. Una biblioteca se añade en dos sitios: su nombre y su versión en `gradle/libs.versions.toml`, y que la app la usa, en `app/build.gradle.kts`. Después, **Sync Now** ([apartado 8](../apuntes.md#8-navegación-entre-pantallas)).
- La flecha de volver es un icono de **material-icons-core**, que no lleva versión: la pone el Compose BOM (*Bill of Materials*), como al resto de Compose.

**Qué hay que hacer.**

1. Crea el proyecto con el asistente, como `estrellas-android` (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]), con estos datos:

   | Campo | Valor |
   |---|---|
   | Name | `navegacion-android` |
   | Package name | `dam.navegacion` |
   | Save location | `C:\dam\pmdm\navegacion-android` |

2. Abre `gradle/libs.versions.toml` (en el panel *Project*, vista **Android**, dentro de *Gradle Scripts*). Al final de la sección `[versions]`, añade:

   ```toml
   navigationCompose = "2.10.2"
   ```

   Y al final de la sección `[libraries]`:

   ```toml
   androidx-navigation-compose = { group = "androidx.navigation", name = "navigation-compose", version.ref = "navigationCompose" }
   androidx-compose-material-icons-core = { group = "androidx.compose.material", name = "material-icons-core" }
   ```

3. En `app/build.gradle.kts` (*Gradle Scripts > build.gradle.kts (Module :app)*), dentro de `dependencies { }`, debajo de `implementation(libs.androidx.lifecycle.runtime.ktx)`:

   ```kotlin
   implementation(libs.androidx.navigation.compose)
   implementation(libs.androidx.compose.material.icons.core)
   ```

4. Pulsa **Sync Now**, en la barra amarilla de arriba.

**Comprueba que…** el *Gradle sync* termina sin errores y, al pulsar ▶, el emulador muestra **Hello Android!**.

**Si falla…** Si `libs.androidx.navigation.compose` sale en rojo, el nombre del `toml` no coincide: los `-` del `toml` son `.` en `build.gradle.kts`.

---

## Paso 5 · La lista y el detalle

**Qué se consigue.** Los dos componentes en Kotlin: `ListaModulos.kt` y `DetalleModulo.kt`.

**Lo que hay que saber.**

- `LazyColumn` es la lista de Compose: con `items(modulos) { modulo -> … }` crea una fila por elemento ([apartado 8](../apuntes.md#8-navegación-entre-pantallas)).
- `ListItem` es la fila de Material, como `ListTile`; con `Modifier.clickable`, avisa al tocarla.
- `val modulos = listOf(...)` está fuera de la función, como en Dart.

**Qué hay que hacer.**

Crea en `dam.navegacion` los dos archivos (*New > Kotlin Class/File* → **File**), con el contenido de los desplegables.

<details>
<summary><code>app/src/main/java/dam/navegacion/ListaModulos.kt</code></summary>

```kotlin
package dam.navegacion

import androidx.compose.foundation.clickable
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.ListItem
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier

// Los cuatro módulos de la lista
val modulos = listOf("PROG", "SI", "DI", "PMDM")

// La lista de los módulos: avisa con onElegido del que se toca
@Composable
fun ListaModulos(onElegido: (String) -> Unit, modifier: Modifier = Modifier) {
    LazyColumn(modifier = modifier) {
        items(modulos) { modulo ->
            ListItem(
                headlineContent = { Text(modulo) },
                modifier = Modifier.clickable { onElegido(modulo) }
            )
        }
    }
}
```

</details>

<details>
<summary><code>app/src/main/java/dam/navegacion/DetalleModulo.kt</code></summary>

```kotlin
package dam.navegacion

import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.sp

// El detalle de un módulo: muestra el nombre que recibe
@Composable
fun DetalleModulo(modulo: String, modifier: Modifier = Modifier) {
    Box(modifier = modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Text(modulo, fontSize = 40.sp)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `onElegido: (String) -> Unit` | La función que avisa, con el nombre del módulo |
| `LazyColumn { items(modulos) { modulo -> … } }` | Una fila por módulo |
| `ListItem(headlineContent = { Text(modulo) }, …)` | La fila, con el nombre |
| `Modifier.clickable { onElegido(modulo) }` | Al tocar la fila, avisa con su módulo |
| `Box(…, contentAlignment = Alignment.Center)` | El nombre, centrado en todo el espacio |

**Comprueba que…** los dos archivos están en `dam.navegacion` y *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · Las dos pantallas

**Qué se consigue.** La app con sus dos pantallas, en Compose, y el flujo visto en Logcat.

**Lo que hay que saber.**

- **`NavHost`** reúne las pantallas; cada una es un destino con una **ruta**: `"lista"` y `"detalle/{modulo}"`. La parte entre llaves es un argumento ([apartado 8](../apuntes.md#8-navegación-entre-pantallas)).
- **`rememberNavController()`** crea el controlador que guarda la pila. `navController.navigate("detalle/SI")` pone el detalle encima; `navController.popBackStack()` lo quita. El botón «atrás» del móvil hace lo mismo sin programarlo.
- En el destino, `entrada.arguments?.getString("modulo")` lee el argumento de la ruta.
- La flecha la pone el código: `TopAppBar` con un `navigationIcon`. `TopAppBar` es experimental en Material 3, y por eso lleva `@OptIn(ExperimentalMaterial3Api::class)`.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/navegacion/MainActivity.kt</code></summary>

```kotlin
package dam.navegacion

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import dam.navegacion.ui.theme.NavegacionandroidTheme

// navegacion-android: de la lista de módulos al detalle, y vuelta atrás
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            NavegacionandroidTheme {
                AppModulos()
            }
        }
    }
}

// Las dos pantallas y cómo se pasa de una a otra
@Composable
fun AppModulos() {
    val navController = rememberNavController()
    NavHost(navController = navController, startDestination = "lista") {
        composable("lista") {
            PantallaLista(onElegido = { modulo ->
                Log.d("navegacion", "lista: toque en $modulo")
                navController.navigate("detalle/$modulo")
            })
        }
        composable("detalle/{modulo}") { entrada ->
            val modulo = entrada.arguments?.getString("modulo") ?: ""
            PantallaDetalle(modulo = modulo, onVolver = { navController.popBackStack() })
        }
    }
}

// La primera pantalla: la lista
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaLista(onElegido: (String) -> Unit) {
    Scaffold(topBar = { TopAppBar(title = { Text("Módulos") }) }) { innerPadding ->
        ListaModulos(onElegido = onElegido, modifier = Modifier.padding(innerPadding))
    }
}

// La segunda pantalla: el detalle del módulo que recibe
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaDetalle(modulo: String, onVolver: () -> Unit) {
    Log.d("navegacion", "detalle: $modulo")
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(modulo) },
                navigationIcon = {
                    IconButton(onClick = onVolver) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                }
            )
        }
    ) { innerPadding ->
        DetalleModulo(modulo = modulo, modifier = Modifier.padding(innerPadding))
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `val navController = rememberNavController()` | El controlador de la pila de pantallas |
| `NavHost(navController, startDestination = "lista") { … }` | Los destinos; empieza en la lista |
| `composable("lista") { … }` | El destino de la lista |
| `navController.navigate("detalle/$modulo")` | Pone encima el detalle, con el módulo en la ruta |
| `composable("detalle/{modulo}") { entrada -> … }` | El destino del detalle; `{modulo}` es el argumento |
| `entrada.arguments?.getString("modulo") ?: ""` | Lee el argumento; si no estuviera, `""` |
| `onVolver = { navController.popBackStack() }` | La flecha quita el detalle de la pila |
| `Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")` | La flecha, con su nombre para los lectores de pantalla |

2. Pulsa ▶, abre **Logcat** con el filtro `tag:navegacion` y haz lo mismo que en el paso 3.

**Comprueba que…**

- al abrirse, sale **Módulos** y la lista;
- al tocar **SI**, se abre el detalle con la flecha y **SI**, como en la imagen de la introducción, y en Logcat salen `lista: toque en SI` y `detalle: SI`;
- con la flecha, y con el botón «atrás», se vuelve a la lista.

**Si falla…** Si la app se cierra al tocar un módulo, mira en Logcat (sin filtro) la línea `FATAL EXCEPTION`: casi siempre, la ruta de `navigate` no coincide con la de `composable`.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que la pila de pantallas es la misma idea en las dos tecnologías.

**Lo que hay que saber.**

- En las dos, la lista no sabe nada de la navegación: avisa con `onElegido`, y es la pantalla quien abre el detalle ([apartado 8](../apuntes.md#8-navegación-entre-pantallas)).
- Cambia cómo se pasa el dato: en Flutter, en el constructor de la pantalla nueva; en Compose, dentro de la ruta.

**Qué hay que hacer.**

1. Abre a la vez `lista_modulos.dart` y `ListaModulos.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `navegacion-flutter` | `navegacion-android` |
|---|---|---|
| La lista | `ListView` con un `ListTile` por módulo | `LazyColumn` con un `ListItem` por módulo |
| Tocar una fila | `onTap` de `ListTile` | `Modifier.clickable` |
| Quién guarda la pila | `Navigator`, que ya trae `MaterialApp` | El `NavController` de `rememberNavController()` |
| Las pantallas | Clases, cada una con su `Scaffold` | Destinos de `NavHost`, con su ruta |
| Abrir el detalle | `Navigator.push(context, MaterialPageRoute(…))` | `navController.navigate("detalle/SI")` |
| Pasar el módulo | En el constructor: `PantallaDetalle(modulo: …)` | En la ruta: `detalle/{modulo}`, y `getString("modulo")` |
| La flecha de volver | La pone sola el `AppBar` | `navigationIcon` con `IconButton` e `Icon` |
| Volver | `Navigator.pop` (la flecha y «atrás») | `popBackStack()` (la flecha) y «atrás» |
| Bibliotecas | Ninguna: viene con Flutter | Navigation Compose y material-icons-core |

**Comprueba que…** en los dos proyectos, el mismo toque (SI) da la misma pantalla y los mismos dos mensajes, en el mismo orden, y «atrás» vuelve a la lista.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `flutter analyze` da errores en `test/widget_test.dart` que hablan de `MyApp` | Sigue la prueba del contador: cámbiala por la del paso 3 |
| Al tocar sale el mensaje, pero no se abre el detalle | Falta `Navigator.push` (paso 3) o `navigate` (paso 6) |
| `Unresolved reference 'navigation'` o `'NavHost'` | Falta la biblioteca o no se ha pulsado **Sync Now** (paso 4) |
| `Unresolved reference 'icons'` o `'ArrowBack'` | Falta `material-icons-core` (paso 4) |
| `This material API is experimental` | Falta `@OptIn(ExperimentalMaterial3Api::class)` encima de la función con `TopAppBar` (paso 6) |
| La app se cierra al tocar un módulo | La ruta de `navigate` no coincide con la de `composable`: `detalle/$modulo` y `detalle/{modulo}` (paso 6) |
| El detalle sale vacío | El argumento no se llama igual en la ruta (`{modulo}`) y en `getString("modulo")` |
| `Unresolved reference 'NavegacionandroidTheme'` | El proyecto no se llamó `navegacion-android`: deja el tema de tu `ui.theme/Theme.kt` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `navegacion-flutter` está creado, con `.vscode/settings.json` y su nombre en el manifiesto (paso 1) |  |
| `lib/lista_modulos.dart` y `lib/detalle_modulo.dart` existen y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: de la lista al detalle de SI y vuelta (paso 3) |  |
| En el emulador, SI abre su detalle, la flecha y «atrás» vuelven, y en la *Debug Console* salen los dos mensajes (paso 3) |  |
| `navegacion-android` tiene Navigation Compose y los iconos, y el *Gradle sync* termina bien (paso 4) |  |
| `ListaModulos.kt` y `DetalleModulo.kt` están en `dam.navegacion` y el proyecto compila (paso 5) |  |
| En el emulador, SI abre su detalle, la flecha y «atrás» vuelven, y en Logcat salen los dos mensajes (paso 6) |  |
| En los dos proyectos se localizan la pila, cómo se abre el detalle y cómo se le pasa el módulo (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Añade un quinto módulo a la lista: `IPE`. Al tocarlo se abre su detalle, como los demás. Hazlo en las dos versiones.

**Pista.** Las pantallas no saben cuántos módulos hay: los recorre `ListaModulos`. Basta con cambiar una línea en cada versión.

**Debe salir**, al tocar IPE:

```
lista: toque en IPE
detalle: IPE
```

<details>
<summary>Solución</summary>

En `lib/lista_modulos.dart`:

```dart
const modulos = ['PROG', 'SI', 'DI', 'PMDM', 'IPE'];
```

En `ListaModulos.kt`:

```kotlin
val modulos = listOf("PROG", "SI", "DI", "PMDM", "IPE")
```

- La lista crea una fila por elemento, y cada fila avisa con su nombre: la fila nueva funciona sin tocar nada más.
- El detalle recibe el nombre que se toca, sea cual sea: en Flutter, en el constructor; en Compose, en la ruta `detalle/IPE`.

</details>

---

## Más práctica

### 1. Abrir el mismo detalle dos veces

En `navegacion-android`, cambia `onVolver = { navController.popBackStack() }` por `onVolver = { navController.navigate("lista") }`. Toca SI, la flecha, SI otra vez y la flecha. Después pulsa «atrás» varias veces. Déjalo como estaba.

<details>
<summary>Explicación</summary>

Con «atrás» se recorren todas las pantallas que se han ido abriendo: lista, detalle, lista, detalle, lista. `navigate` siempre **pone una pantalla encima**, aunque sea una que ya estaba; para volver hay que **quitar** la de arriba, con `popBackStack`. En Flutter pasa lo mismo si se usa `Navigator.push` en lugar de `Navigator.pop`.

</details>

### 2. El detalle en el test

En `test/widget_test.dart`, cambia `expect(find.text('Módulos'), findsNothing);` por `expect(find.text('Módulos'), findsOneWidget);` y ejecuta `flutter test`. Déjalo como estaba.

<details>
<summary>Explicación</summary>

La prueba falla: con el detalle encima, la barra **Módulos** no se ve. La lista sigue en la pila, debajo, pero `find` solo encuentra lo que está en pantalla.

</details>

---

## Para ampliar

- **Rutas con nombre:** en Flutter, las pantallas también se pueden declarar en el mapa `routes` de `MaterialApp` e ir a ellas con `Navigator.pushNamed(context, '/detalle', arguments: …)`, como en los ejemplos del libro de McGraw-Hill (unidad 4, apartado «Navegación, listas y bibliotecas»).
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
