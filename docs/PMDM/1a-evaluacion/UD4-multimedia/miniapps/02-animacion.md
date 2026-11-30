# PMDM · Miniapp · animacion

**Para descargar:** los [proyectos terminados](animacion.zip), con las carpetas `animacion-flutter` y `animacion-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`animacion`** muestra una estrella y, debajo, el botón **Crecer**. Al pulsarlo, la estrella crece hasta el doble en medio segundo, poco a poco, y el botón pasa a decir **Encoger**; al pulsarlo otra vez, vuelve a su tamaño, también poco a poco. Se hace dos veces: **`animacion-flutter`**, con un widget `AnimatedScale`, y **`animacion-android`**, con `animateFloatAsState` de Compose.

| `animacion-flutter`, tras crecer | `animacion-android`, tras crecer |
|---|---|
| ![animacion-flutter en el emulador: una estrella grande y, debajo, el botón Encoger](../img/animacion-flutter.png) | ![animacion-android en el emulador: una estrella grande y, debajo, el botón Encoger](../img/animacion-android.png) |

El concepto es uno: la **animación implícita**. La pantalla no anima nada: solo cambia su estado (`grande`), como en `estrellas`, y con él el **valor final** del tamaño. Es la pieza, `Crecer`, la que dibuja los tamaños intermedios durante medio segundo y avisa cuando llega ([apartado 4](../apuntes.md#4-animaciones)). `Crecer`, en su propio archivo, sirve para cualquier contenido y cualquier tamaño final (`escala`): en la miniapp, una estrella que crece al doble.

Se da por hecho lo visto en la UD2. Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0)
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al pulsar **Crecer** pasa esto, siempre en este orden:

1. **Se pulsa Crecer.** La pantalla cambia su estado: `grande` pasa a `true`.
2. **La pantalla se vuelve a dibujar una vez**, con el valor final nuevo: `Crecer` recibe `grande = true`, y su tamaño final pasa de 1 a 2.
3. **Durante medio segundo, `Crecer` dibuja los tamaños intermedios**, fotograma a fotograma: 1,1… 1,5 a la mitad del tiempo… 1,9. La pantalla no se vuelve a dibujar: solo la estrella.
4. **Al llegar a 2, `Crecer` avisa** (`alTerminar`): es el evento del final de la animación.

```
Crecer ──► grande = true ──► se dibuja una vez (valor final 2) ──► 1,0 … 1,5 … 2,0 (medio segundo) ──► aviso: terminada
```

En la consola, al abrir la app y pulsar **Crecer**, salen, en este orden,

```
pantalla: grande false
toque: crecer
pantalla: grande true
animación: terminada
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `animacion-flutter`

**Qué se consigue.** El proyecto `animacion-flutter`, preparado como `hola-flutter`.

**Lo que hay que saber.**

- Las animaciones implícitas vienen con Flutter: no hace falta ningún paquete ([apartado 4](../apuntes.md#4-animaciones)).

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name animacion_flutter --platforms android animacion-flutter
   code animacion-flutter
   ```

2. Crea `.vscode/settings.json` como en `hola-flutter` y recarga VS Code.
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="animacion_flutter"` por `android:label="animacion-flutter"`.

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 2 · La pieza que anima

**Qué se consigue.** `lib/crecer.dart`: el componente `Crecer`, que hace crecer lo que lleva dentro hasta `escala` cuando `grande` es `true`.

**Lo que hay que saber.**

- `Crecer` es un `StatelessWidget`, como `Estrellas`: no guarda nada. Recibe `grande`, la `escala` final, qué hacer al terminar (`alTerminar`) y su contenido (`child`).
- **`AnimatedScale`** es un widget de animación implícita: se le da el tamaño final (`scale`) y la duración. Cuando `scale` cambia, dibuja los valores intermedios durante esa duración, en línea recta (a la mitad del tiempo, a la mitad del camino), y al llegar llama a **`onEnd`** ([apartado 4](../apuntes.md#4-animaciones)).
- `scale` cambia solo cómo se dibuja: la estrella ocupa el mismo sitio, aunque se vea más grande.

**Qué hay que hacer.**

En `lib`, crea `crecer.dart` con el contenido del desplegable.

<details>
<summary><code>lib/crecer.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

// Hace crecer a su hijo hasta escala (2: el doble) cuando grande es true, en medio segundo, y
// llama a alTerminar al llegar. Es una animación implícita: basta con cambiar grande
class Crecer extends StatelessWidget {
  const Crecer({
    super.key,
    required this.grande,
    required this.escala,
    required this.alTerminar,
    required this.child,
  });

  final bool grande;
  final double escala; // el tamaño cuando está grande: 2, el doble
  final VoidCallback alTerminar;
  final Widget child;

  @override
  Widget build(BuildContext context) {
    return AnimatedScale(
      scale: grande ? escala : 1, // el valor final; los intermedios los pone la animación
      duration: const Duration(milliseconds: 500),
      onEnd: alTerminar,
      child: child,
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `required this.grande, required this.escala, …` | Lo que recibe: si está grande, cuánto, qué hacer al terminar y el contenido |
| `scale: grande ? escala : 1` | El tamaño final: `escala` si está grande; 1, su tamaño, si no |
| `duration: const Duration(milliseconds: 500)` | Lo que tarda en llegar: medio segundo |
| `onEnd: alTerminar` | Al llegar, avisa |
| `child: child` | Lo que se anima |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla

**Qué se consigue.** La pantalla con la estrella dentro de `Crecer` y el botón que cambia `grande`.

**Lo que hay que saber.**

- `_grande` es el estado. El botón lo cambia con `setState`, y su texto depende de él: **Crecer** o **Encoger** ([UD2, apartado 3](../../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado)).
- La estrella va en un `SizedBox` de 160 de alto: al doble de tamaño, no tapa el botón.
- `build` escribe `pantalla: grande …` una sola vez por pulsación: los fotogramas de la animación no vuelven a ejecutarlo.
- La prueba avanza el tiempo a mano: `pump(const Duration(milliseconds: 250))` dibuja el fotograma de los 250 ms, a la mitad, donde la escala tiene que valer 1,5; `pumpAndSettle` avanza hasta que la animación termina. `AnimatedScale` dibuja con un `ScaleTransition` por dentro, y la prueba lee de él el valor.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'crecer.dart';

// animacion-flutter: una estrella que crece y encoge, animada, al pulsar un botón
void main() {
  runApp(const MaterialApp(
    title: 'animacion-flutter',
    home: PantallaAnimacion(),
  ));
}

class PantallaAnimacion extends StatefulWidget {
  const PantallaAnimacion({super.key});

  @override
  State<PantallaAnimacion> createState() => _PantallaAnimacionState();
}

class _PantallaAnimacionState extends State<PantallaAnimacion> {
  bool _grande = false; // el estado: si la estrella tiene que estar grande

  @override
  Widget build(BuildContext context) {
    debugPrint('pantalla: grande $_grande');
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            SizedBox(
              height: 160, // sitio para la estrella al doble de tamaño
              child: Center(
                child: Crecer(
                  grande: _grande,
                  escala: 2,
                  alTerminar: () => debugPrint('animación: terminada'),
                  child: const Text('★', style: TextStyle(fontSize: 60)),
                ),
              ),
            ),
            FilledButton(
              onPressed: () {
                debugPrint('toque: ${_grande ? 'encoger' : 'crecer'}');
                setState(() => _grande = !_grande);
              },
              child: Text(_grande ? 'Encoger' : 'Crecer'),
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
| `bool _grande = false;` | El estado: si la estrella tiene que estar grande |
| `Crecer(grande: _grande, escala: 2, alTerminar: …, child: …)` | La estrella, que crece al doble cuando `_grande` es `true` |
| `setState(() => _grande = !_grande);` | Cambia el estado: de pequeña a grande, o al revés |
| `Text(_grande ? 'Encoger' : 'Crecer')` | El texto del botón, según el estado |

2. Sustituye `test/widget_test.dart` por el del desplegable.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:animacion_flutter/main.dart';

// Comprueba la animación sin emulador: a los 250 ms (la mitad) la escala va por 1,5,
// y al terminar vale 2
void main() {
  testWidgets('la estrella crece en medio segundo', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: PantallaAnimacion()));
    final escala = find.descendant(
      of: find.byType(AnimatedScale),
      matching: find.byType(ScaleTransition),
    );
    double valor() => tester.widget<ScaleTransition>(escala).scale.value;
    expect(valor(), 1.0);

    await tester.tap(find.text('Crecer'));
    await tester.pump(); // se vuelve a dibujar con grande = true: empieza la animación
    await tester.pump(const Duration(milliseconds: 250));
    expect(valor(), closeTo(1.5, 0.01));

    await tester.pumpAndSettle(); // hasta que termina
    expect(valor(), 2.0);
    expect(find.text('Encoger'), findsOneWidget);
  });
}
```

</details>

3. `flutter analyze` y `flutter test`, y ejecuta la app en el Pixel 9.
4. Pulsa **Crecer** y, cuando acabe, **Encoger**.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al abrirse la app sale la estrella pequeña y **Crecer**, y en la *Debug Console* `pantalla: grande false`;
- al pulsar **Crecer**, la estrella crece poco a poco hasta el doble y el botón dice **Encoger**, como en la imagen de la introducción; en la *Debug Console* salen, en este orden, `toque: crecer`, `pantalla: grande true` y, medio segundo después, `animación: terminada`;
- al pulsar **Encoger**, vuelve poco a poco a su tamaño, con `toque: encoger`, `pantalla: grande false` y `animación: terminada`.

---

## Paso 4 · Crear `animacion-android`

**Qué se consigue.** El proyecto `animacion-android`.

**Lo que hay que saber.**

- Las animaciones de Compose vienen con Compose: no hace falta ninguna biblioteca más ([apartado 4](../apuntes.md#4-animaciones)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `animacion-android`, Package name `dam.animacion`, Save location `C:\dam\pmdm\animacion-android`.

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 5 · La pieza que anima

**Qué se consigue.** `Crecer.kt`: el mismo componente, con `animateFloatAsState`.

**Lo que hay que saber.**

- **`animateFloatAsState`** recibe el valor final (`targetValue`) y devuelve un **estado** que va cambiando, fotograma a fotograma, hasta llegar a él. Cada vez que cambia, Compose vuelve a ejecutar lo que lo lee: `Modifier.scale(actual)` ([apartado 4](../apuntes.md#4-animaciones)).
- **`tween(durationMillis = 500, easing = LinearEasing)`** dice cuánto tarda y cómo se reparte el cambio: en línea recta, como en Flutter. Sin `easing`, Compose acelera al principio y frena al final.
- **`finishedListener`** se ejecuta al llegar: el aviso de que ha terminado. `label` es el nombre de la animación en las herramientas de Android Studio.
- `content: @Composable () -> Unit` es el contenido que se anima, como `child` en Flutter: lo que va entre llaves al usar `Crecer`.

**Qué hay que hacer.**

En `dam.animacion`, crea `Crecer.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/animacion/Crecer.kt</code></summary>

```kotlin
package dam.animacion

import androidx.compose.animation.core.LinearEasing
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.layout.Box
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.scale

// Hace crecer su contenido hasta escala (2f: el doble) cuando grande es true, en medio segundo,
// y llama a alTerminar al llegar. Es una animación implícita: basta con cambiar grande
@Composable
fun Crecer(grande: Boolean, escala: Float, alTerminar: () -> Unit, content: @Composable () -> Unit) {
    val actual by animateFloatAsState(
        targetValue = if (grande) escala else 1f, // el valor final; los intermedios los pone la animación
        animationSpec = tween(durationMillis = 500, easing = LinearEasing),
        finishedListener = { alTerminar() },
        label = "crecer"
    )
    Box(modifier = Modifier.scale(actual)) {
        content()
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `fun Crecer(grande: Boolean, escala: Float, alTerminar: () -> Unit, content: …)` | Lo que recibe: si está grande, cuánto, qué hacer al terminar y el contenido |
| `targetValue = if (grande) escala else 1f` | El tamaño final |
| `tween(durationMillis = 500, easing = LinearEasing)` | Medio segundo, en línea recta |
| `finishedListener = { alTerminar() }` | Al llegar, avisa |
| `Box(modifier = Modifier.scale(actual)) { content() }` | Dibuja el contenido con el tamaño de cada fotograma |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · La pantalla

**Qué se consigue.** La pantalla de Compose con la estrella y el botón.

**Lo que hay que saber.**

- `grande` es el estado, con `rememberSaveable`: no se pierde al girar ([UD2, apartado 5](../../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- La estrella va dentro de `Crecer`, entre llaves, y `Crecer` en un `Box` de 160 dp de alto, para que al doble no tape el botón.
- `PantallaAnimacion` escribe `pantalla: grande …` una vez por pulsación: lo que se vuelve a ejecutar en cada fotograma es `Crecer`, que es quien lee el valor animado.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/animacion/MainActivity.kt</code></summary>

```kotlin
package dam.animacion

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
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
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import dam.animacion.ui.theme.AnimacionandroidTheme

// animacion-android: una estrella que crece y encoge, animada, al pulsar un botón
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            AnimacionandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaAnimacion(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaAnimacion(modifier: Modifier = Modifier) {
    var grande by rememberSaveable { mutableStateOf(false) } // si la estrella tiene que estar grande
    Log.d("animacion", "pantalla: grande $grande")
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        // sitio para la estrella al doble de tamaño
        Box(modifier = Modifier.height(160.dp), contentAlignment = Alignment.Center) {
            Crecer(grande = grande, escala = 2f, alTerminar = { Log.d("animacion", "animación: terminada") }) {
                Text("★", fontSize = 60.sp)
            }
        }
        Button(onClick = {
            Log.d("animacion", "toque: ${if (grande) "encoger" else "crecer"}")
            grande = !grande
        }) {
            Text(if (grande) "Encoger" else "Crecer")
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var grande by rememberSaveable { mutableStateOf(false) }` | El estado: si la estrella tiene que estar grande |
| `Crecer(grande = grande, escala = 2f, alTerminar = { … }) { Text("★", …) }` | La estrella, que crece al doble cuando `grande` es `true` |
| `grande = !grande` | Cambia el estado |
| `Text(if (grande) "Encoger" else "Crecer")` | El texto del botón, según el estado |

2. Pulsa ▶ y abre **Logcat** con el filtro `tag:animacion`.
3. Pulsa **Crecer** y, cuando acabe, **Encoger**.

**Comprueba que…**

- al abrirse la app sale la estrella pequeña y **Crecer**, y en Logcat `pantalla: grande false`;
- al pulsar **Crecer**, la estrella crece poco a poco hasta el doble, como en la imagen de la introducción, y en Logcat salen, en este orden, `toque: crecer`, `pantalla: grande true` y `animación: terminada`;
- al pulsar **Encoger**, vuelve poco a poco a su tamaño, con los mismos tres mensajes (`toque: encoger`, `pantalla: grande false`, `animación: terminada`).

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que la animación implícita funciona igual en las dos tecnologías.

**Lo que hay que saber.**

- En las dos, la pantalla solo cambia un estado; el componente anima desde el valor que tiene hasta el valor final, y avisa al llegar ([apartado 4](../apuntes.md#4-animaciones)).

**Qué hay que hacer.**

1. Abre a la vez `crecer.dart` y `Crecer.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `animacion-flutter` | `animacion-android` |
|---|---|---|
| El componente | `class Crecer extends StatelessWidget` | `@Composable fun Crecer(…)` |
| Quién anima | `AnimatedScale` | `animateFloatAsState` y `Modifier.scale` |
| El valor final | `scale: grande ? escala : 1` | `targetValue = if (grande) escala else 1f` |
| La duración y la curva | `duration: Duration(milliseconds: 500)`, lineal | `tween(500, easing = LinearEasing)` |
| El aviso al terminar | `onEnd` | `finishedListener` |
| Lo animado | `child` | `content`, entre llaves |
| Qué se dibuja en cada fotograma | La estrella; `build` de la pantalla, no | `Crecer`; `PantallaAnimacion`, no |
| Probarlo sin emulador | `flutter test`, avanzando el tiempo con `pump` | — |

**Comprueba que…** en los dos proyectos, la misma pulsación hace la misma animación y escribe los mismos tres mensajes, en el mismo orden.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| La estrella cambia de tamaño de golpe, sin animación | En Flutter, se usa `Transform.scale` en lugar de `AnimatedScale`; en Compose, `Modifier.scale` con un valor fijo en lugar del de `animateFloatAsState` (pasos 2 y 5) |
| Al crecer, la estrella tapa el botón | Falta el `SizedBox` (o el `Box`) de 160 de alto (pasos 3 y 6) |
| No sale `animación: terminada` | Falta `onEnd: alTerminar` o `finishedListener` (pasos 2 y 5) |
| En Android, la animación empieza rápido y termina despacio | Falta `easing = LinearEasing` en el `tween` (paso 5) |
| `flutter test` falla en `closeTo(1.5, 0.01)` | La duración no es de 500 ms, o la curva no es lineal (paso 2) |
| `Unresolved reference 'scale'` en Android | Falta el `import androidx.compose.ui.draw.scale`: copia el archivo completo del desplegable |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `animacion-flutter` está creado, con `.vscode/settings.json` y el nombre en el manifiesto (paso 1) |  |
| `lib/crecer.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: a la mitad del tiempo la escala vale 1,5, y al final 2 (paso 3) |  |
| En el emulador, la estrella crece y encoge poco a poco, y en la *Debug Console* salen los tres mensajes en orden (paso 3) |  |
| `animacion-android` está creado (paso 4) |  |
| `Crecer.kt` compila (paso 5) |  |
| En el emulador, la estrella crece y encoge poco a poco, y en Logcat salen los tres mensajes en orden (paso 6) |  |
| En los dos proyectos se localizan el valor final, la duración y el aviso al terminar (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Al pulsar **Crecer**, la estrella crece y, en cuanto llega al doble, vuelve sola a su tamaño, sin pulsar nada más. Hazlo en las dos versiones.

**Pista.** `Crecer` ya avisa cuando llega (`alTerminar`). La pantalla puede hacer algo más que escribir un mensaje con ese aviso. ¿Qué tiene que hacer solo cuando la estrella está grande?

**Debe salir**, al pulsar **Crecer** una vez:

```
toque: crecer
pantalla: grande true
animación: terminada
pantalla: grande false
animación: terminada
```

<details>
<summary>Solución</summary>

En `main.dart`:

```dart
                  alTerminar: () {
                    debugPrint('animación: terminada');
                    if (_grande) setState(() => _grande = false);
                  },
```

En `MainActivity.kt`:

```kotlin
            Crecer(grande = grande, escala = 2f, alTerminar = {
                Log.d("animacion", "animación: terminada")
                if (grande) grande = false
            }) {
```

- El aviso del final de una animación es un evento como el toque de un botón: con él se cambia el estado, y el cambio de estado empieza otra animación, la de encoger.
- El `if` evita cambiar el estado al terminar de encoger, que también avisa: ahí la estrella ya está pequeña. Sin él, en Flutter `setState` volvería a ejecutar `build` sin motivo, y saldría otro `pantalla: grande false`.

</details>

---

## Más práctica

### 1. Pulsar a mitad de la animación

Pulsa **Crecer** y, enseguida, antes de que termine, **Encoger**. Mira la estrella y la consola.

<details>
<summary>Explicación</summary>

La estrella no salta: empieza a encoger desde el tamaño al que había llegado. En la consola salen `toque: crecer`, `pantalla: grande true`, `toque: encoger`, `pantalla: grande false` y **un solo** `animación: terminada`, medio segundo después del segundo toque. La primera animación no llega a terminar (no avisa); la segunda sale del valor de ese momento y dura otro medio segundo. Es lo bueno de las animaciones implícitas: siempre van hacia el último valor final, sin que la pantalla tenga que ocuparse.

</details>

### 2. Otra curva

En `crecer.dart`, añade a `AnimatedScale` la línea `curve: Curves.fastOutSlowIn,`. En `Crecer.kt`, cambia `LinearEasing` por `FastOutSlowInEasing` (con su `import`, `androidx.compose.animation.core.FastOutSlowInEasing`). Ejecuta las dos apps y pulsa **Crecer**; después, `flutter test`. Al terminar, déjalo como estaba.

<details>
<summary>Explicación</summary>

La estrella tarda lo mismo, pero ahora arranca deprisa y frena al final: se ve más natural. Es la misma curva en las dos, y la que usa Compose cuando no se le dice ninguna. `flutter test` falla en `closeTo(1.5, 0.01)`: con esa curva, a la mitad del tiempo no está a la mitad del camino. La duración dice cuánto tarda; la curva, cómo se reparte el cambio ([apartado 4](../apuntes.md#4-animaciones)).

</details>

---

## Para ampliar

- **Otras animaciones implícitas:** `AnimatedOpacity` y `AnimatedContainer` en Flutter; `animateDpAsState`, `animateColorAsState` y `AnimatedVisibility` en Compose (este último, para que algo aparezca o desaparezca animado).
- **Animaciones explícitas,** que se repiten o se controlan paso a paso: `AnimationController` en Flutter; `Animatable` y `rememberInfiniteTransition` en Compose.
- **Dónde consultar:** los [apuntes de la UD4](../apuntes.md), con las referencias a los libros al final.
