# PMDM · Miniapp · estrellas

**Para descargar:** los [proyectos terminados](estrellas.zip), con las carpetas `estrellas-flutter` y `estrellas-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`estrellas`** muestra cinco estrellas y, debajo, la nota elegida. Al tocar una estrella, la nota cambia: con la cuarta, se llenan cuatro estrellas y debajo pone `Nota: 4`. Se hace dos veces, como `hola`: **`estrellas-flutter`**, en VS Code, y **`estrellas-android`**, con Kotlin y Compose en Android Studio.

| `estrellas-flutter`, tras tocar la cuarta | `estrellas-android`, tras tocar la cuarta |
|---|---|
| ![estrellas-flutter en el emulador: cuatro estrellas llenas, una vacía y «Nota: 4» debajo](../img/estrellas-flutter.png) | ![estrellas-android en el emulador: cuatro estrellas llenas, una vacía y «Nota: 4» debajo](../img/estrellas-android.png) |

El concepto es uno: la **interfaz declarativa**, con un **componente** y un **estado**. Las estrellas son un componente, `Estrellas`, en su propio archivo: recibe la nota que tiene que mostrar y avisa cuando se toca una (`onChanged`). La pantalla de la miniapp guarda la nota y solo sirve para probar el componente. No hay colores, temas ni animaciones: solo lo que hace falta para ver el flujo.

Se da por hecho el flujo de trabajo de [`hola`](../../UD1-tecnologias-y-entornos/miniapps/01-hola.md): crear el proyecto, ejecutarlo en el emulador y leer los errores. Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0)
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Cuando se toca una estrella pasa esto, siempre en este orden:

1. **Se toca la cuarta estrella.** El componente `Estrellas` no cambia nada: llama a `onChanged(4)`, para avisar.
2. **La pantalla cambia su estado.** Recibe el aviso y guarda la nota nueva: en Flutter, con `setState`; en Compose, asignándola a un estado creado con `mutableStateOf`.
3. **La pantalla se vuelve a dibujar con el valor nuevo.** Flutter vuelve a ejecutar `build` y Compose vuelve a ejecutar la función `@Composable` (recomposición). Con la nota 4, `Estrellas` dibuja cuatro estrellas llenas, y el texto dice `Nota: 4`.

```
toque en la 4ª estrella ──► onChanged(4) ──► la pantalla guarda nota = 4 ──► se vuelve a dibujar ──► ★★★★☆  Nota: 4
```

Cada momento escribe un mensaje en la consola (`debugPrint` en Flutter, `Log.d` en Android). Los «Comprueba que…» miran esos mensajes y la pantalla: al tocar la cuarta estrella tiene que salir, en este orden,

```
toque: estrella 4
pantalla: nota 4
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `estrellas-flutter`

**Qué se consigue.** El proyecto `estrellas-flutter`, preparado como `hola-flutter`.

**Lo que hay que saber.**

- Es el mismo flujo de `hola`: `flutter create`, el `settings.json` de VS Code y el nombre en el manifiesto ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter)).
- El nombre del proyecto de Dart es `estrellas_flutter`; la carpeta y el nombre bajo el icono, `estrellas-flutter`.

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name estrellas_flutter --platforms android estrellas-flutter
   code estrellas-flutter
   ```

2. Crea `.vscode/settings.json` con el mismo contenido que en `hola-flutter` y recarga VS Code (**Developer: Reload Window**).
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="estrellas_flutter"` por `android:label="estrellas-flutter"`.

**Comprueba que…** en el Explorador de VS Code están `lib/main.dart`, `test/widget_test.dart`, `android` y `.vscode/settings.json`, y que `flutter analyze` dice `No issues found!`.

---

## Paso 2 · El componente `Estrellas`

**Qué se consigue.** El componente de las cinco estrellas, en su propio archivo, `lib/estrellas.dart`.

**Lo que hay que saber.**

- `Estrellas` es un `StatelessWidget`: no guarda nada. Muestra la `nota` que recibe y, al tocar una estrella, llama a `onChanged` con su número ([apartado 2](../apuntes.md#2-componentes-reciben-datos-y-avisan)).
- `ValueChanged<int>` es el tipo de una función que recibe un `int`: quien usa el componente decide qué hacer con el aviso.
- `GestureDetector` hace que su hijo responda al toque: `onTap` se ejecuta al tocarlo.
- Las estrellas son dos caracteres de texto, `★` (llena) y `☆` (vacía), a 40 puntos para poder tocarlas con el dedo. La estrella `i` está llena si `i <= nota`.

**Qué hay que hacer.**

En el Explorador de VS Code, clic derecho sobre `lib` → **New File…** → `estrellas.dart`, con el contenido del desplegable.

<details>
<summary><code>lib/estrellas.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

// Cinco estrellas: muestra la nota que recibe y avisa con onChanged al tocar una
class Estrellas extends StatelessWidget {
  const Estrellas({super.key, required this.nota, required this.onChanged});

  final int nota;
  final ValueChanged<int> onChanged;

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        for (var i = 1; i <= 5; i++)
          GestureDetector(
            onTap: () => onChanged(i),
            child: Text(
              i <= nota ? '★' : '☆',
              style: const TextStyle(fontSize: 40),
            ),
          ),
      ],
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `required this.nota, required this.onChanged` | Los dos datos que hay que dar al crear el componente: la nota y qué hacer al tocar |
| `Row(mainAxisSize: MainAxisSize.min, …)` | Las estrellas en fila, ocupando solo su ancho |
| `for (var i = 1; i <= 5; i++)` | Dentro de la lista `children`, crea las cinco estrellas, de la 1 a la 5 |
| `onTap: () => onChanged(i)` | Al tocar la estrella `i`, avisa con su número |
| `i <= nota ? '★' : '☆'` | Llena si su número es menor o igual que la nota; vacía si no |

**Comprueba que…** `flutter analyze` dice `No issues found!`. En el emulador todavía no cambia nada: el componente existe, pero ninguna pantalla lo usa.

---

## Paso 3 · La pantalla con estado

**Qué se consigue.** La pantalla que usa `Estrellas` y guarda la nota: al tocar una estrella, la nota cambia.

**Lo que hay que saber.**

- `PantallaEstrellas` es un `StatefulWidget`: el dato que cambia, `_nota`, vive en su clase `State` ([apartado 3](../apuntes.md#3-el-estado-y-el-redibujado)).
- `setState(() => _nota = nueva)` cambia la nota **y avisa** a Flutter, que vuelve a ejecutar `build`. Sin `setState`, la nota cambiaría pero la pantalla no.
- La pantalla le **pasa** la nota a `Estrellas` (el estado baja) y recibe su **aviso** en `onChanged` (el evento sube).
- `debugPrint` escribe en la *Debug Console*: un mensaje al tocar y otro cada vez que se ejecuta `build` ([apartado 4](../apuntes.md#4-ver-el-flujo-en-la-consola)).

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'estrellas.dart';

// estrellas-flutter: prueba el componente Estrellas
void main() {
  runApp(const MaterialApp(
    title: 'estrellas-flutter',
    home: PantallaEstrellas(),
  ));
}

class PantallaEstrellas extends StatefulWidget {
  const PantallaEstrellas({super.key});

  @override
  State<PantallaEstrellas> createState() => _PantallaEstrellasState();
}

class _PantallaEstrellasState extends State<PantallaEstrellas> {
  int _nota = 0; // el estado: la nota elegida

  @override
  Widget build(BuildContext context) {
    debugPrint('pantalla: nota $_nota');
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            Estrellas(
              nota: _nota,
              onChanged: (nueva) {
                debugPrint('toque: estrella $nueva');
                setState(() => _nota = nueva);
              },
            ),
            Text('Nota: $_nota'),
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
| `runApp(const MaterialApp(… home: PantallaEstrellas()))` | La app, con `PantallaEstrellas` como pantalla de inicio |
| `class PantallaEstrellas extends StatefulWidget` | El widget con estado. `createState` crea su `State` |
| `int _nota = 0;` | El estado: la nota elegida. Empieza en 0, sin ninguna estrella llena. El `_` la hace privada del archivo |
| `Estrellas(nota: _nota, onChanged: …)` | El componente, con la nota actual y qué hacer con su aviso |
| `setState(() => _nota = nueva);` | Guarda la nota nueva y pide a Flutter que vuelva a ejecutar `build` |
| `Text('Nota: $_nota')` | El número elegido, debajo de las estrellas |

2. Sustituye `test/widget_test.dart` por el del desplegable. La prueba repite el flujo sin emulador: toca la cuarta estrella y comprueba que sale la nota 4.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:estrellas_flutter/main.dart';

// Comprueba el flujo: se toca la cuarta estrella y la pantalla muestra la nota 4
void main() {
  testWidgets('tocar la cuarta estrella da 4', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: PantallaEstrellas()));
    expect(find.text('Nota: 0'), findsOneWidget);

    await tester.tap(find.text('☆').at(3));
    await tester.pump();

    expect(find.text('Nota: 4'), findsOneWidget);
    expect(find.text('★'), findsNWidgets(4));
  });
}
```

</details>

3. En la terminal de VS Code:

   ```powershell
   flutter analyze
   flutter test
   ```

4. Arranca el emulador (`flutter emulators --launch Pixel_9`), pulsa **Run** encima de `void main()` y, con la app abierta, toca la **cuarta** estrella.

**Comprueba que…**

- `flutter analyze` dice `No issues found!`, y `flutter test` termina con `All tests passed!` después de escribir `pantalla: nota 0`, `toque: estrella 4` y `pantalla: nota 4`;
- al abrirse la app, salen cinco estrellas vacías y `Nota: 0`, y en la *Debug Console*, `pantalla: nota 0`;
- al tocar la cuarta, se llenan cuatro estrellas, debajo pone `Nota: 4`, como en la imagen de la introducción, y en la *Debug Console* salen, en este orden, `toque: estrella 4` y `pantalla: nota 4`;
- al tocar la primera, queda una estrella llena y `Nota: 1`.

**Si falla…** Si al tocar sale `toque: estrella 4` pero no `pantalla: nota 4` y la pantalla no cambia, la nota se está cambiando sin `setState`.

---

## Paso 4 · Crear `estrellas-android`

**Qué se consigue.** El proyecto `estrellas-android`, creado con el asistente como `hola-android`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola`: **Empty Activity**, con Compose y Kotlin DSL (*Domain-Specific Language*; [UD1, apartado 4](../../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android)).
- El tema que crea se llama como el proyecto sin el guion: `EstrellasandroidTheme`.

**Qué hay que hacer.**

En Android Studio, *File > New > New Project* → **Phone and Tablet** → **Empty Activity** → **Next**, y rellena así:

| Campo | Valor |
|---|---|
| Name | `estrellas-android` |
| Package name | `dam.estrellas` |
| Save location | `C:\dam\pmdm\estrellas-android` |
| Minimum SDK (*Software Development Kit*) | **API 24 («Nougat»; Android 7.0)** (API, *Application Programming Interface*) |
| Build configuration language | **Kotlin DSL (build.gradle.kts)** |

**Finish**, y espera a que termine el *Gradle sync*.

**Comprueba que…** en el panel *Project*, vista **Android**, están `app > kotlin+java > dam.estrellas > MainActivity.kt` y la carpeta `ui.theme`, y que al pulsar ▶ con el Pixel 9 el emulador muestra **Hello Android!**.

---

## Paso 5 · El componente `Estrellas`

**Qué se consigue.** El mismo componente de las cinco estrellas, en Kotlin, en su propio archivo, `Estrellas.kt`.

**Lo que hay que saber.**

- En Compose, el componente es una función `@Composable`. Sus datos son parámetros: la `nota` y `onChanged` ([apartado 2](../apuntes.md#2-componentes-reciben-datos-y-avisan)).
- `onChanged: (Int) -> Unit` es el tipo de una función que recibe un `Int` y no devuelve nada, como `ValueChanged<int>` en Dart.
- `Modifier.clickable { … }` hace que el texto responda al toque, como `GestureDetector` en Flutter.
- `modifier: Modifier = Modifier` es el parámetro que llevan los composables reutilizables, para que quien los usa pueda darles márgenes o tamaño.

**Qué hay que hacer.**

En el panel *Project*, clic derecho sobre `dam.estrellas` (no sobre `ui.theme`) → *New > Kotlin Class/File* → **File** → `Estrellas` → **Intro**. Sustituye su contenido por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/estrellas/Estrellas.kt</code></summary>

```kotlin
package dam.estrellas

import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Row
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.sp

// Cinco estrellas: muestra la nota que recibe y avisa con onChanged al tocar una
@Composable
fun Estrellas(nota: Int, onChanged: (Int) -> Unit, modifier: Modifier = Modifier) {
    Row(modifier = modifier) {
        for (i in 1..5) {
            Text(
                text = if (i <= nota) "★" else "☆",
                fontSize = 40.sp,
                modifier = Modifier.clickable { onChanged(i) }
            )
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `fun Estrellas(nota: Int, onChanged: (Int) -> Unit, …)` | El componente: recibe la nota y qué hacer al tocar |
| `Row(modifier = modifier) { … }` | Las estrellas en fila |
| `for (i in 1..5)` | Las cinco estrellas, de la 1 a la 5 |
| `if (i <= nota) "★" else "☆"` | Llena si su número es menor o igual que la nota; vacía si no |
| `fontSize = 40.sp` | El tamaño, en `sp` (puntos que respetan el tamaño de letra elegido en el móvil) |
| `Modifier.clickable { onChanged(i) }` | Al tocar la estrella `i`, avisa con su número |

**Comprueba que…** `Estrellas.kt` está en `dam.estrellas`, junto a `MainActivity.kt`, y no sale nada en rojo. *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · La pantalla con estado

**Qué se consigue.** La pantalla que usa `Estrellas` y guarda la nota, y el flujo visto en Logcat.

**Lo que hay que saber.**

- `var nota by remember { mutableStateOf(0) }` crea el estado: `mutableStateOf` hace que Compose vigile el valor y `remember` lo conserva entre recomposiciones ([apartado 3](../apuntes.md#3-el-estado-y-el-redibujado)).
- `nota = nueva` es el equivalente de `setState`: al asignar el valor, Compose vuelve a ejecutar `PantallaEstrellas`, que lee `nota` (recomposición).
- `Log.d("estrellas", "…")` escribe en Logcat con la etiqueta `estrellas` ([apartado 4](../apuntes.md#4-ver-el-flujo-en-la-consola)).
- `MainActivity` queda como la del asistente, pero en lugar de `Greeting` muestra `PantallaEstrellas`.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/estrellas/MainActivity.kt</code></summary>

```kotlin
package dam.estrellas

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
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import dam.estrellas.ui.theme.EstrellasandroidTheme

// estrellas-android: prueba el componente Estrellas
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            EstrellasandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaEstrellas(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaEstrellas(modifier: Modifier = Modifier) {
    var nota by remember { mutableStateOf(0) } // el estado: la nota elegida
    Log.d("estrellas", "pantalla: nota $nota")
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Estrellas(
            nota = nota,
            onChanged = { nueva ->
                Log.d("estrellas", "toque: estrella $nueva")
                nota = nueva
            }
        )
        Text("Nota: $nota")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `PantallaEstrellas(modifier = Modifier.padding(innerPadding))` | La pantalla, dentro del `Scaffold` y del tema que creó el asistente |
| `var nota by remember { mutableStateOf(0) }` | El estado: la nota elegida, que empieza en 0. Los `import` de `getValue` y `setValue` hacen falta para usar `by` |
| `Column(… Arrangement.Center, Alignment.CenterHorizontally)` | Las estrellas y el texto, uno debajo de otro y centrados, como `Center` y `Column` en Flutter |
| `Estrellas(nota = nota, onChanged = { nueva -> … })` | El componente, con la nota actual y qué hacer con su aviso |
| `nota = nueva` | Guarda la nota nueva: Compose vuelve a ejecutar `PantallaEstrellas` |
| `Text("Nota: $nota")` | El número elegido, debajo de las estrellas |

2. Pulsa ▶. Abre **Logcat** (abajo) y escribe en su filtro `tag:estrellas`.
3. Toca la **cuarta** estrella, y después la primera.

**Comprueba que…**

- al abrirse la app, salen cinco estrellas vacías y `Nota: 0`, y en Logcat, `pantalla: nota 0`;
- al tocar la cuarta, se llenan cuatro estrellas y pone `Nota: 4`, como en la imagen de la introducción, y en Logcat salen, en este orden, `toque: estrella 4` y `pantalla: nota 4`;
- al tocar la primera, queda una estrella llena y `Nota: 1`.

**Si falla…** Si `by` sale en rojo con un error de `getValue`, faltan los `import` de `getValue` y `setValue`: copia el archivo completo del desplegable.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que el flujo es el mismo en las dos tecnologías y en qué cambia la forma de escribirlo.

**Lo que hay que saber.**

- En las dos, el componente no guarda nada: recibe la nota y avisa. Quien guarda la nota es la pantalla ([apartado 2](../apuntes.md#2-componentes-reciben-datos-y-avisan)).
- En las dos, lo que cambia la pantalla es cambiar el estado de la forma correcta: `setState` en Flutter, asignar un `mutableStateOf` en Compose ([apartado 3](../apuntes.md#3-el-estado-y-el-redibujado)).

**Qué hay que hacer.**

1. Abre a la vez `estrellas.dart` y `Estrellas.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `estrellas-flutter` | `estrellas-android` |
|---|---|---|
| El componente | `class Estrellas extends StatelessWidget`, en `lib/estrellas.dart` | `@Composable fun Estrellas(…)`, en `Estrellas.kt` |
| Lo que recibe | Campos `final int nota` y `final ValueChanged<int> onChanged` | Parámetros `nota: Int` y `onChanged: (Int) -> Unit` |
| Las cinco estrellas | `Row` con `for (var i = 1; i <= 5; i++)` | `Row` con `for (i in 1..5)` |
| Responder al toque | `GestureDetector(onTap: () => onChanged(i))` | `Modifier.clickable { onChanged(i) }` |
| La pantalla | `class PantallaEstrellas extends StatefulWidget`, con su `State` | `@Composable fun PantallaEstrellas(…)` |
| El estado | `int _nota = 0;` | `var nota by remember { mutableStateOf(0) }` |
| Cambiar el estado | `setState(() => _nota = nueva);` | `nota = nueva` |
| Qué se vuelve a ejecutar | `build` | `PantallaEstrellas` (recomposición) |
| Centrar | `Center` y `Column(mainAxisSize: MainAxisSize.min)` | `Column` con `Arrangement.Center` y `Alignment.CenterHorizontally` |
| Ver el flujo | `debugPrint`, en la *Debug Console* | `Log.d`, en Logcat |
| Probarlo sin emulador | `flutter test`, con `test/widget_test.dart` | — |
| Ver un cambio de código | Guardar: *hot reload*, y la nota elegida se conserva | ▶ otra vez: la app empieza de nuevo, con la nota a 0 |

**Comprueba que…** en los dos proyectos, el mismo toque (la cuarta estrella) deja la misma pantalla (`Nota: 4`) y los mismos dos mensajes, en el mismo orden.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `flutter analyze` da errores en `test/widget_test.dart` que hablan de `MyApp` | Sigue la prueba del contador: cámbiala por la del paso 3 |
| `Target of URI doesn't exist: 'estrellas.dart'` | `estrellas.dart` no está en `lib`, o tiene otro nombre (paso 2) |
| Al tocar sale el mensaje del toque, pero la pantalla no cambia | Flutter: falta `setState` (paso 3). Compose: el estado no se creó con `mutableStateOf` |
| Al tocar no sale nada en la consola | El toque no llega: falta el `GestureDetector` o el `Modifier.clickable` (pasos 2 y 5) |
| Las estrellas salen muy pequeñas o difíciles de tocar | Falta el tamaño: `fontSize: 40` en Flutter, `fontSize = 40.sp` en Compose |
| `Unresolved reference 'EstrellasandroidTheme'` | El proyecto no se llamó `estrellas-android` en el asistente: deja el nombre del tema que hay en tu `ui.theme/Theme.kt` |
| `Estrellas.kt` aparece con otro `package` o en `ui.theme` | Se creó en otra carpeta: arrástralo a `dam.estrellas` y pulsa **Refactor** (paso 5) |
| Error con `by` y `getValue` | Faltan los `import` de `getValue` y `setValue` (paso 6) |
| Logcat muestra demasiados mensajes | Escribe `tag:estrellas` en su filtro (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `estrellas-flutter` está creado, con `.vscode/settings.json` y el nombre `estrellas-flutter` en el manifiesto (paso 1) |  |
| `lib/estrellas.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: tocar la cuarta estrella da `Nota: 4` (paso 3) |  |
| En el emulador, al tocar la cuarta, cuatro estrellas llenas y `Nota: 4`, y en la *Debug Console* `toque: estrella 4` y `pantalla: nota 4` (paso 3) |  |
| `estrellas-android` está creado con el asistente (paso 4) |  |
| `Estrellas.kt` está en `dam.estrellas` y el proyecto compila (paso 5) |  |
| En el emulador, al tocar la cuarta, cuatro estrellas llenas y `Nota: 4`, y en Logcat los dos mensajes en orden (paso 6) |  |
| En los dos proyectos se localizan el componente, el estado y dónde se cambia (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el flujo. Se hace **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Al tocar la estrella que ya está elegida, la nota vuelve a 0: con `Nota: 4`, tocar la cuarta deja cinco estrellas vacías y `Nota: 0`. Tocar otra estrella funciona como antes. Hazlo en las dos versiones.

**Pista.** El componente sabe qué estrella se ha tocado (`i`) y qué nota tiene (`nota`): basta con cambiar **qué número** pasa a `onChanged`. La pantalla no cambia.

**Debe salir**, al tocar la cuarta dos veces seguidas:

```
toque: estrella 4
pantalla: nota 4
toque: estrella 0
pantalla: nota 0
```

<details>
<summary>Solución</summary>

En `lib/estrellas.dart`:

```dart
            onTap: () => onChanged(i == nota ? 0 : i),
```

En `Estrellas.kt`:

```kotlin
                modifier = Modifier.clickable { onChanged(if (i == nota) 0 else i) }
```

- El cambio va en el componente, porque es él quien decide qué número avisa. La pantalla sigue igual: recibe un número y lo guarda.
- El mensaje dice `toque: estrella 0` porque la pantalla escribe el número que recibe en `onChanged`, que ahora es 0.
- Con la nota 0, ninguna estrella cumple `i <= nota`: las cinco salen vacías.

</details>

---

## Más práctica

Tres experimentos sobre el estado, con los proyectos terminados. Primero se hacen y se explica lo que pasa; la explicación está en el desplegable.

### 1. *Hot reload* y *hot restart*

Con `estrellas-flutter` en marcha y la nota en 4, cambia en `main.dart` el texto `'Nota: $_nota'` por `'Has elegido: $_nota'` y guarda. Después pulsa **Restart** (la flecha circular verde, `Ctrl + Mayús + F5`). Vuelve a dejar el texto como estaba.

<details>
<summary>Explicación</summary>

Al guardar, el *hot reload* vuelve a ejecutar `build` con el código nuevo en la app que ya funciona: el texto cambia y sigue diciendo 4, porque el `State` y su `_nota` se conservan. El *hot restart* vuelve a arrancar la app desde `main`: se crea un `State` nuevo y `_nota` vuelve a 0.

</details>

### 2. Girar el móvil

Pon la nota en 4 en las dos apps y gira el emulador con los botones de girar de su barra. Si la pantalla no gira, activa **Auto-rotate** en los ajustes rápidos del emulador (desliza desde arriba). ¿Qué pasa con la nota en cada una?

<details>
<summary>Explicación</summary>

En `estrellas-android`, la nota vuelve a 0 y en Logcat sale otra vez `pantalla: nota 0`: al girar, Android destruye la actividad y la crea de nuevo, y lo guardado con `remember` se pierde. Con `rememberSaveable` en lugar de `remember` (y su `import`, `androidx.compose.runtime.saveable.rememberSaveable`), la nota se conserva.

En `estrellas-flutter`, la nota sigue en 4: la app de Flutter no deja que Android vuelva a crear su actividad al girar, así que el `State` sigue vivo.

</details>

### 3. Sin `setState`

En `estrellas-flutter`, cambia `setState(() => _nota = nueva);` por `_nota = nueva;`, guarda y toca la cuarta estrella. Mira la pantalla y la *Debug Console*. Después déjalo como estaba.

<details>
<summary>Explicación</summary>

En la consola sale `toque: estrella 4`, pero no `pantalla: nota 4`, y la pantalla no cambia: `_nota` vale 4, pero nadie ha avisado a Flutter, y `build` no se vuelve a ejecutar. El flujo se corta en el segundo momento. `setState` es lo que une el cambio del dato con el redibujado.

</details>

---

## Para ampliar

- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
