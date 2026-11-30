# PMDM · Miniapp · tableta

**Para descargar:** los [proyectos terminados](tableta.zip), con las carpetas `tableta-flutter` y `tableta-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`tableta`** muestra dos cajas, **Lista** y **Detalle**, y las coloca según el tamaño de la pantalla: en un **móvil**, una debajo de otra (en columna); en una **tableta**, una al lado de otra (en fila). Arriba dice qué forma está usando: `Móvil: en columna` o `Tableta: en fila`. Se hace dos veces: **`tableta-flutter`** y **`tableta-android`**.

| `tableta-flutter` en el Pixel 9 | `tableta-android` en la Pixel Tablet |
|---|---|
| ![tableta-flutter en el Pixel 9: «Móvil: en columna» arriba y las cajas Lista y Detalle, una debajo de otra](../img/tableta-flutter.png) | ![tableta-android en la Pixel Tablet: «Tableta: en fila» arriba y las cajas Lista y Detalle, una al lado de otra](../img/tableta-android.png) |

El concepto es uno: **adaptar la interfaz al tamaño de la pantalla**. La app mide la pantalla y, según lo que mide, coloca las mismas piezas de una forma u otra. Las cajas no tienen nada dentro: solo sirven para ver dónde se colocan.

Se da por hecho lo visto en [`estrellas`](01-estrellas.md). Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0)
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emuladores Pixel 9 y Pixel Tablet, con Android 17 (API 37)
```

### El flujo

Cada vez que se dibuja la pantalla pasa esto, en este orden:

1. **Se mide la pantalla.** Su lado más corto, en puntos (Flutter) o en `dp` (Android): 412 en el Pixel 9 y 800 en la Pixel Tablet, gire como gire.
2. **Se decide la forma.** Con 600 o más es una tableta; con menos, un móvil.
3. **Se dibuja.** En el móvil, las dos cajas en columna; en la tableta, en fila. El título dice cuál de las dos.

```
medir el lado más corto ──► < 600 ──► móvil:   Lista
                        │                      Detalle
                        └─► ≥ 600 ──► tableta: Lista │ Detalle
```

Cada vez que se dibuja, en la consola sale la forma elegida: `pantalla: móvil` en el Pixel 9 y `pantalla: tableta` en la Pixel Tablet. En Flutter, al arrancar, sale antes una línea `pantalla: móvil` también en la tableta: la primera vez se dibuja antes de conocer la pantalla, con un tamaño de 0 × 0, y enseguida se vuelve a dibujar con el tamaño de verdad.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · El emulador de tableta

**Qué se consigue.** Un segundo emulador, una **Pixel Tablet**, para probar la app en una pantalla grande.

**Lo que hay que saber.**

- Un emulador simula un dispositivo concreto: su tamaño de pantalla, su densidad y su versión de Android ([apartado 9](../apuntes.md#9-pantallas-de-distintos-tamaños)).
- Con dos emuladores se ve la misma app en dos tamaños sin cambiar el código.

**Qué hay que hacer.**

1. En Android Studio, *View > Tool Windows > Device Manager* → **+** → **Create Virtual Device** → en *Tablet*, **Pixel Tablet** → **Next**. Elige la misma versión de Android que en el Pixel 9 → **Finish**.
2. Pulsa ▶ junto a la Pixel Tablet y espera a la pantalla de inicio. Después, ciérrala.

**Comprueba que…** en el *Device Manager* están **Pixel 9** y **Pixel Tablet**, y que `flutter emulators` muestra `Pixel_9` y `Pixel_Tablet`.

---

## Paso 2 · Crear `tableta-flutter`

**Qué se consigue.** El proyecto `tableta-flutter`, preparado como `estrellas-flutter`.

**Lo que hay que saber.**

- Es el mismo flujo de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter)).

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name tableta_flutter --platforms android tableta-flutter
   code tableta-flutter
   ```

2. Crea `.vscode/settings.json` con el mismo contenido que en `hola-flutter` y recarga VS Code (**Developer: Reload Window**).
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="tableta_flutter"` por `android:label="tableta-flutter"`.

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla que se adapta

**Qué se consigue.** La pantalla que mide su lado más corto y coloca las dos cajas en columna o en fila.

**Lo que hay que saber.**

- `MediaQuery.sizeOf(context)` es el tamaño de la pantalla, en puntos. `shortestSide` es su lado más corto: no cambia al girar, y así un móvil girado sigue siendo un móvil y una tableta sigue siendo una tableta ([apartado 9](../apuntes.md#9-pantallas-de-distintos-tamaños)).
- **600** es el límite habitual: por debajo, un móvil; desde 600, una tableta.
- `Column` coloca sus hijos uno debajo de otro, y `Row`, uno al lado de otro. La misma lista, `cajas`, sirve para los dos.
- `Expanded` hace que cada caja ocupe una parte igual del espacio: la mitad del alto en una columna y la mitad del ancho en una fila. `Card` es la caja, con su borde y su margen.
- La pantalla no guarda nada: es un `StatelessWidget`. Al girar, Flutter vuelve a ejecutar `build` con el tamaño nuevo.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

// tableta-flutter: dos cajas, en columna en un móvil y en fila en una tableta
void main() {
  runApp(const MaterialApp(
    title: 'tableta-flutter',
    home: PantallaTableta(),
  ));
}

class PantallaTableta extends StatelessWidget {
  const PantallaTableta({super.key});

  @override
  Widget build(BuildContext context) {
    // Tableta: el lado más corto de la pantalla mide al menos 600 puntos
    final tableta = MediaQuery.sizeOf(context).shortestSide >= 600;
    debugPrint('pantalla: ${tableta ? 'tableta' : 'móvil'}');
    const cajas = [
      Expanded(child: Card(child: Center(child: Text('Lista')))),
      Expanded(child: Card(child: Center(child: Text('Detalle')))),
    ];
    return Scaffold(
      appBar: AppBar(title: Text(tableta ? 'Tableta: en fila' : 'Móvil: en columna')),
      body: tableta ? const Row(children: cajas) : const Column(children: cajas),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `MediaQuery.sizeOf(context).shortestSide >= 600` | ¿Es una tableta? El lado más corto, en puntos |
| `const cajas = [Expanded(…), Expanded(…)]` | Las dos cajas, cada una con su parte del espacio |
| `Text(tableta ? 'Tableta: en fila' : 'Móvil: en columna')` | El título dice qué forma se usa |
| `tableta ? const Row(children: cajas) : const Column(children: cajas)` | Según el tamaño, en fila o en columna |

2. Sustituye `test/widget_test.dart` por el del desplegable. La prueba da a la pantalla el tamaño de una tableta y, después, el de un móvil: `physicalSize` son los píxeles, y `devicePixelRatio`, cuántos píxeles hay en cada punto. `getCenter` da el centro de un texto en la pantalla.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:tableta_flutter/main.dart';

// Comprueba los dos tamaños: en la tableta, las cajas en fila; en el móvil, en columna
void main() {
  testWidgets('tableta: en fila', (tester) async {
    tester.view.physicalSize = const Size(2560, 1600); // tableta: 1280 x 800 puntos
    tester.view.devicePixelRatio = 2;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(const MaterialApp(home: PantallaTableta()));
    expect(find.text('Tableta: en fila'), findsOneWidget);
    // a la misma altura: una al lado de la otra
    expect(tester.getCenter(find.text('Lista')).dy, tester.getCenter(find.text('Detalle')).dy);
  });

  testWidgets('móvil: en columna', (tester) async {
    tester.view.physicalSize = const Size(1080, 2400); // móvil: 412 x 915 puntos
    tester.view.devicePixelRatio = 2.625;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(const MaterialApp(home: PantallaTableta()));
    expect(find.text('Móvil: en columna'), findsOneWidget);
    // en la misma vertical: una debajo de la otra
    expect(tester.getCenter(find.text('Lista')).dx, tester.getCenter(find.text('Detalle')).dx);
  });
}
```

</details>

3. En la terminal de VS Code, `flutter analyze` y `flutter test`.
4. Ejecuta la app en el **Pixel 9** (`flutter emulators --launch Pixel_9`) y gíralo. Después, ciérralo, arranca la tableta (`flutter emulators --launch Pixel_Tablet`), elígela abajo a la derecha en VS Code, pulsa **Run** y gírala.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- en el Pixel 9, `Móvil: en columna` y las cajas una debajo de otra, como en la imagen de la introducción, y en la *Debug Console* `pantalla: móvil`; al girarlo, sigue en columna;
- en la tableta, `Tableta: en fila` y las cajas una al lado de otra, y en la *Debug Console*, después del primer `pantalla: móvil` del arranque, `pantalla: tableta`; al girarla, sigue en fila.

**Si falla…** Si en la tableta sale `Móvil: en columna`, la app se está ejecutando en el Pixel 9: mira el dispositivo elegido en la barra de estado de VS Code.

---

## Paso 4 · Crear `tableta-android`

**Qué se consigue.** El proyecto `tableta-android`, creado con el asistente como `estrellas-android`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 4](../../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android)). No hace falta ninguna biblioteca más.
- El tema que crea se llama como el proyecto sin el guion: `TabletaandroidTheme`.

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `tableta-android`, Package name `dam.tableta`, Save location `C:\dam\pmdm\tableta-android`.

**Comprueba que…** al pulsar ▶ con el Pixel 9, el emulador muestra **Hello Android!**.

---

## Paso 5 · La pantalla que se adapta

**Qué se consigue.** La misma decisión en Compose: las dos cajas en columna en el móvil y en fila en la tableta.

**Lo que hay que saber.**

- `LocalConfiguration.current.smallestScreenWidthDp` es el lado más corto de la pantalla, en `dp`: lo que en Flutter es `shortestSide` ([apartado 9](../apuntes.md#9-pantallas-de-distintos-tamaños)).
- `Modifier.weight(1f)` es el `Expanded` de Compose: cada caja ocupa una parte igual. Solo se puede escribir dentro de un `Row` o de un `Column`, y por eso `Caja` recibe su `modifier` de quien la coloca.
- `Card` es la caja, y el `Box` con `Alignment.Center` pone el texto en su centro, como `Center` en Flutter.
- La barra de arriba es un `TopAppBar`, como en `navegacion-android`, con su `@OptIn(ExperimentalMaterial3Api::class)`.
- Al girar, Android vuelve a crear la actividad y `PantallaTableta` se vuelve a ejecutar con el tamaño nuevo ([apartado 5](../apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/tableta/MainActivity.kt</code></summary>

```kotlin
package dam.tableta

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Card
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.unit.dp
import dam.tableta.ui.theme.TabletaandroidTheme

// tableta-android: dos cajas, en columna en un móvil y en fila en una tableta
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            TabletaandroidTheme {
                PantallaTableta()
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaTableta() {
    // Tableta: el lado más corto de la pantalla mide al menos 600 dp
    val tableta = LocalConfiguration.current.smallestScreenWidthDp >= 600
    Log.d("tableta", "pantalla: ${if (tableta) "tableta" else "móvil"}")
    Scaffold(
        topBar = { TopAppBar(title = { Text(if (tableta) "Tableta: en fila" else "Móvil: en columna") }) }
    ) { innerPadding ->
        if (tableta) {
            Row(modifier = Modifier.padding(innerPadding)) {
                Caja("Lista", Modifier.weight(1f))
                Caja("Detalle", Modifier.weight(1f))
            }
        } else {
            Column(modifier = Modifier.padding(innerPadding)) {
                Caja("Lista", Modifier.weight(1f))
                Caja("Detalle", Modifier.weight(1f))
            }
        }
    }
}

// Una caja con un texto en el centro
@Composable
fun Caja(texto: String, modifier: Modifier) {
    Card(modifier = modifier.padding(4.dp).fillMaxSize()) {
        Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
            Text(texto)
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `LocalConfiguration.current.smallestScreenWidthDp >= 600` | ¿Es una tableta? El lado más corto, en `dp` |
| `Text(if (tableta) "Tableta: en fila" else "Móvil: en columna")` | El título dice qué forma se usa |
| `if (tableta) { Row(…) { … } } else { Column(…) { … } }` | Según el tamaño, en fila o en columna |
| `Caja("Lista", Modifier.weight(1f))` | Una caja, con una parte igual del espacio |
| `fun Caja(texto: String, modifier: Modifier)` | La caja: una `Card` con el texto en el centro |

2. Ejecútala en el Pixel 9, con **Logcat** filtrado por `tag:tableta`, y gíralo. Después, elige la **Pixel Tablet** en la lista de dispositivos de arriba, pulsa ▶ y gírala.

**Comprueba que…**

- en el Pixel 9, `Móvil: en columna` y las cajas una debajo de otra, y en Logcat `pantalla: móvil`; al girarlo, sigue en columna;
- en la tableta, `Tableta: en fila` y las cajas una al lado de otra, como en la imagen de la introducción, y en Logcat `pantalla: tableta`; al girarla, sigue en fila.

**Si falla…** Si `weight` sale en rojo dentro de `Caja`, se ha escrito allí: el `Modifier.weight(1f)` va donde se usa `Caja`, dentro del `Row` o del `Column`.

---

## Paso 6 · Comparar las dos versiones

**Qué se consigue.** Ver que la decisión es la misma en las dos tecnologías.

**Lo que hay que saber.**

- En las dos, la decisión se toma cada vez que se dibuja, con el tamaño de ese momento, y las piezas son las mismas en el móvil y en la tableta: solo cambia cómo se colocan ([apartado 9](../apuntes.md#9-pantallas-de-distintos-tamaños)).

**Qué hay que hacer.**

1. Abre a la vez los `main.dart` y `MainActivity.kt` de `tableta`.
2. Localiza en cada uno las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `tableta-flutter` | `tableta-android` |
|---|---|---|
| El tamaño de la pantalla | `MediaQuery.sizeOf(context)` | `LocalConfiguration.current` |
| El lado más corto | `shortestSide`, en puntos | `smallestScreenWidthDp`, en `dp` |
| El límite | `>= 600` | `>= 600` |
| En fila / en columna | `Row` / `Column` | `Row` / `Column` |
| Una parte igual para cada caja | `Expanded` | `Modifier.weight(1f)` |
| La caja | `Card` con `Center` | `Card` con un `Box` centrado |
| Al girar | Se vuelve a ejecutar `build` | Se vuelve a crear la actividad |
| Ver la decisión | `debugPrint`, en la *Debug Console* | `Log.d`, en Logcat |

**Comprueba que…** en el mismo emulador, las dos apps muestran la misma forma y el mismo título.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No está la Pixel Tablet en `flutter emulators` | Créala en el *Device Manager* de Android Studio (paso 1) |
| En la tableta sale `Móvil: en columna` | La app se ejecuta en el Pixel 9: elige la tableta como dispositivo (pasos 3 y 5) |
| Las cajas no ocupan toda la pantalla | Falta `Expanded` en Flutter o `Modifier.weight(1f)` en Compose |
| `weight` en rojo en Compose | Se ha escrito fuera de un `Row` o de un `Column` (paso 5) |
| `Unresolved reference 'TabletaandroidTheme'` | El proyecto no se llamó `tableta-android` en el asistente: deja el nombre del tema que hay en tu `ui.theme/Theme.kt` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| La Pixel Tablet arranca y sale en `flutter emulators` (paso 1) |  |
| `tableta-flutter` está creado y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa, con el tamaño de una tableta y con el de un móvil (paso 3) |  |
| `tableta-flutter`: en el Pixel 9, en columna; en la tableta, en fila; al girar, no cambia (paso 3) |  |
| `tableta-android` está creado con el asistente (paso 4) |  |
| `tableta-android`: en el Pixel 9, en columna; en la tableta, en fila; al girar, no cambia (paso 5) |  |
| En los dos proyectos se localizan la medida, el límite y las dos formas (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Haz que la caja **Detalle** ocupe el doble que la caja **Lista**, en las dos formas. Hazlo en las dos versiones.

**Pista.** Ahora las dos cajas tienen el mismo peso. Si una tiene más peso, el espacio se reparte según los pesos.

**Debe salir:** en el móvil, **Detalle** ocupa dos tercios del alto; en la tableta, dos tercios del ancho.

<details>
<summary>Solución</summary>

En `tableta-flutter`, cambia el `Expanded` de **Detalle** por `Expanded(flex: 2, child: …)`.

En `tableta-android`, cambia `Caja("Detalle", Modifier.weight(1f))` por `Caja("Detalle", Modifier.weight(2f))`, en el `Row` y en el `Column`.

- Con pesos 1 y 2, el espacio se reparte en tres partes: una para **Lista** y dos para **Detalle**.
- En Flutter basta un cambio, porque la lista `cajas` es la misma para la fila y para la columna.

</details>

---

## Más práctica

### 1. El móvil girado

En el Pixel 9, ejecuta `tableta-flutter` y gira el emulador. ¿Las cajas se ponen en fila? Mira cuánto mide el lado más corto.

<details>
<summary>Explicación</summary>

No: el Pixel 9 mide 412 × 915 puntos, y girado, 915 × 412. Su lado más corto sigue siendo 412, menos de 600, y la app sigue siendo de móvil.

</details>

### 2. Decidir con el ancho

En `tableta-flutter`, cambia `shortestSide` por `width`, ejecútala en el Pixel 9 y gíralo. Haz lo mismo en `tableta-android`, cambiando `smallestScreenWidthDp` por `screenWidthDp`. Después, déjalo como estaba.

<details>
<summary>Explicación</summary>

Girado, el Pixel 9 mide 915 de ancho, y con el ancho la app decide que es una tableta: `Tableta: en fila`. Con el lado más corto, la decisión depende del dispositivo y no de cómo se sujeta.

</details>

---

## Para ampliar

- **Lista y detalle juntos:** en una tableta, la caja **Lista** podría ser la lista de módulos de [`navegacion`](04-navegacion.md), y la caja **Detalle**, el detalle del módulo elegido, sin cambiar de pantalla ([apartado 9](../apuntes.md#9-pantallas-de-distintos-tamaños)).
- **Clases de tamaño de ventana:** Material 3 llama *compacta* a la ventana de menos de 600 `dp` de ancho, *mediana* a la de 600 a 840 y *expandida* a la de más; Compose las da en la biblioteca `material3-adaptive`.
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
