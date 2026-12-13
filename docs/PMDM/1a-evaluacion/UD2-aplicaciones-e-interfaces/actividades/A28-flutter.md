# PMDM · A28 · `flutter`

**Para descargar:** el [proyecto terminado](A28-flutter.zip), la carpeta `estrellas-flutter`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.dart_tool`, `.idea`).

## Introducción

Esta actividad es una introducción práctica a **Flutter**, la tecnología multiplataforma de Google: con el mismo código se hacen apps para Android y para iOS. Se hace la misma miniapp de [`estrellas`](A21-estrellas.md), ahora en Flutter: **`estrellas-flutter`**, cinco estrellas que, al tocarlas, cambian la nota. Se escribe en **Dart**, en VS Code, y cada pieza se compara con su equivalente en Compose.

| `estrellas-flutter`, tras tocar la cuarta |
|---|
| ![estrellas-flutter en el emulador: cuatro estrellas llenas, una vacía y «Nota: 4» debajo](../img/estrellas-flutter.png) |

El concepto es el mismo de `estrellas`: la **interfaz declarativa**, con un **componente** y un **estado**. Lo que cambia es el lenguaje y el nombre de cada pieza: en Flutter todo es un **widget**; el componente es un `StatelessWidget`, la pantalla con estado es un `StatefulWidget`, y el estado se cambia con `setState`. Tener `estrellas` abierto en Android Studio ayuda a comparar.

Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), VS Code con las extensiones Flutter y Dart
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

El flujo es el de `estrellas`, paso por paso; solo cambia cómo se escribe:

1. **Se toca la cuarta estrella.** El widget `Estrellas` no cambia nada: llama a `onChanged(4)`, para avisar. En Compose, igual.
2. **La pantalla cambia su estado** dentro de `setState(() => _nota = nueva)`. En Compose, `nota = nueva`, en un estado de `mutableStateOf`.
3. **La pantalla se vuelve a dibujar.** `setState` avisa a Flutter, que vuelve a ejecutar el método `build` de la pantalla con la nota nueva. En Compose, la recomposición vuelve a ejecutar la función `@Composable`.

```
toque en la 4ª estrella ──► onChanged(4) ──► setState(() => _nota = 4) ──► build ──► ★★★★☆  Nota: 4
```

Los pasos van en el mismo orden que en `estrellas`: primero, las herramientas y el proyecto; después, la **pieza**, el widget `Estrellas`; al final, el **detalle**, la pantalla con su estado. El último paso pone las dos versiones una al lado de la otra.

**El código de los pasos no lleva los `import`.** VS Code los escribe: al pegar un nombre que el archivo aún no conoce, sale subrayado en rojo. Con el cursor encima se pulsa **Ctrl + .** y se elige *Import library…*; VS Code añade la línea al principio del archivo.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Flutter y VS Code

**Qué se consigue.** El SDK (*Software Development Kit*) de Flutter en `C:\dam\flutter` y VS Code con la extensión de Flutter.

**Lo que hay que saber.**

- Flutter usa el SDK de Android y el emulador que ya instaló Android Studio ([apartado 12](../apuntes.md#12-flutter-la-misma-idea-en-dart)).
- Flutter y Gradle fallan con rutas largas o con ñ, tildes o espacios: el SDK va en `C:\dam\flutter` y los proyectos en `C:\dam\pmdm`.
- El SDK de Flutter trae **Dart**, el lenguaje.
- `flutter doctor` revisa el equipo y dice qué falta y cómo arreglarlo: `[✓]` bien, `[!]` falta algo, `[✗]` no está.

**Qué hay que hacer.**

1. **Git**, que Flutter necesita. En PowerShell, `git --version` tiene que mostrar una versión. Si no, instálalo desde [git-scm.com](https://git-scm.com/download/win) con las opciones que trae.
2. **El SDK de Flutter.** Descarga el zip para Windows, canal **stable**, desde [docs.flutter.dev/install/archive](https://docs.flutter.dev/install/archive). Descomprímelo en `C:\dam` (clic derecho → **Extraer todo…** → `C:\dam`): dentro ya hay una carpeta `flutter`, así que queda `C:\dam\flutter`.
3. **Flutter en el `Path`**, para escribir `flutter` en cualquier terminal. En PowerShell, en una sola línea:

   ```powershell
   [Environment]::SetEnvironmentVariable('Path', [Environment]::GetEnvironmentVariable('Path', 'User') + ';C:\dam\flutter\bin', 'User')
   ```

   Añade `C:\dam\flutter\bin` al final del `Path` de tu usuario. Solo lo ven los programas que se abren después: cierra PowerShell y VS Code.
4. **`flutter doctor`.** En un PowerShell nuevo:

   ```powershell
   flutter doctor
   ```

   | Lo que dice | Qué hacer |
   |---|---|
   | `cmdline-tools component is missing` | En Android Studio, en la pantalla de bienvenida, menú **⋮** → **SDK Manager** → pestaña **SDK Tools** → marca **Android SDK Command-line Tools (latest)** → **Apply** → **OK** |
   | `Android license status unknown` | `flutter doctor --android-licenses`, y `y` + **Intro** en cada licencia |
   | `[✗] Visual Studio - develop Windows apps` | Solo hace falta para apps de escritorio de Windows, que no se hacen: se deja así |

   Vuelve a ejecutar `flutter doctor` hasta que **Flutter** y **Android toolchain** salgan con `[✓]`.
5. **La extensión de VS Code.** Panel de **Extensiones** (`Ctrl + Mayús + X`) → busca **Flutter** (de *Dart Code*) → **Install**. Instala también la extensión **Dart**.

**Comprueba que…**

- `flutter --version` empieza por `Flutter 3.50.1 • channel stable` (o una versión posterior);
- `flutter doctor` muestra `[✓]` en **Flutter** y en **Android toolchain**;
- en VS Code, con `Ctrl + Mayús + P` y escribiendo `flutter`, sale **Flutter: Run Flutter Doctor**.

**Si falla…** Si `flutter` no se reconoce, el terminal se abrió antes del cambio del `Path`: ciérralo y abre otro. Si la carpeta quedó como `C:\dam\flutter\flutter`, mueve la interior a `C:\dam`.

---

## Paso 2 · Crear `estrellas-flutter`

**Qué se consigue.** El proyecto `estrellas-flutter`, con la app de ejemplo de Flutter funcionando en el emulador.

**Lo que hay que saber.**

- `flutter create` genera el proyecto entero y una app de ejemplo, un contador. El código está en `lib/` y empieza en `lib/main.dart`; la carpeta `android` es un proyecto de Android que Flutter genera y en el que mete el código al compilar ([apartado 12](../apuntes.md#12-flutter-la-misma-idea-en-dart)).
- El nombre del proyecto de Dart va en minúsculas y con `_`: `estrellas_flutter`. La carpeta se llama `estrellas-flutter`, con guion, para distinguirla de `estrellas`.
- `pubspec.yaml` dice el nombre del proyecto y las bibliotecas que usa, como `material_ui`, con los widgets de Material Design. Es lo que en Android hacen los archivos de Gradle.

**Qué hay que hacer.**

1. En PowerShell, una línea cada vez:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name estrellas_flutter --platforms android estrellas-flutter
   code estrellas-flutter
   ```

   | Parte | Qué hace |
   |---|---|
   | `--org dam` | El principio del identificador de la app: queda `dam.estrellas_flutter` |
   | `--project-name estrellas_flutter` | El nombre del proyecto de Dart |
   | `--platforms android` | Solo crea la carpeta de Android, no las de iOS, web o escritorio |
   | `estrellas-flutter` | La carpeta que se crea |

   Si VS Code pregunta si confías en los autores de la carpeta, **Yes, I trust the authors**.
2. **Que VS Code no abra el proyecto de Android.** Con la extensión de Java instalada, VS Code ve la carpeta `android`, que es un proyecto de Gradle, y lo importa con su propio Java; después, Android Studio falla al compilar con un error de `jlink`. Para evitarlo, en el Explorador de VS Code crea la carpeta `.vscode` (con el punto) y dentro el archivo `settings.json`:

   ```json
   {
     "java.import.gradle.enabled": false,
     "java.gradle.buildServer.enabled": "off",
     "gradle.autoDetect": "off"
   }
   ```

   Guárdalo y recarga VS Code: `Ctrl + Mayús + P` → **Developer: Reload Window**.
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="estrellas_flutter"` por `android:label="estrellas-flutter"`: es el nombre que se ve debajo del icono.
4. Arranca el emulador, en la terminal de VS Code (`Ctrl + ñ`):

   ```powershell
   flutter emulators --launch Pixel_9
   ```

   Abre `lib/main.dart` y pulsa **Run**, encima de `void main()`. La primera vez tarda unos minutos: compila con Gradle, como Android Studio.

**Comprueba que…** en el emulador se abre la app de ejemplo, **Flutter Demo Home Page**, y el botón `+` sube el contador. Abajo a la derecha de VS Code sale el dispositivo, `Pixel 9`.

---

## Paso 3 · La pieza: el widget `Estrellas`

**Qué se consigue.** El componente de las cinco estrellas en Dart, en su propio archivo, `lib/estrellas.dart`.

**Lo que hay que saber.**

- En Flutter, un componente es una **clase** que hereda de **`StatelessWidget`** si no guarda nada. Sus datos son campos `final`, que se dan al crearlo: `required this.nota` en el constructor. En Compose, son los parámetros de la función ([apartado 12](../apuntes.md#12-flutter-la-misma-idea-en-dart)).
- El método **`build`** devuelve lo que se dibuja: es lo que en Compose hace el cuerpo de la función `@Composable`.
- `ValueChanged<int>` es el tipo de una función que recibe un `int`: es `(Int) -> Unit` en Kotlin.
- `GestureDetector` hace que su hijo responda al toque: `onTap` se ejecuta al tocarlo. En Compose, `Modifier.clickable`.
- En Flutter, los widgets van **anidados**: cada uno recibe a sus hijos en `child` (uno) o en `children` (una lista). `Row` pone sus `children` en fila; `mainAxisSize: MainAxisSize.min` hace que ocupe solo su ancho.

**Qué hay que hacer.**

1. En el Explorador de VS Code, clic derecho sobre `lib` → **New File…** → `estrellas.dart`, con el contenido del desplegable. Con el cursor sobre `StatelessWidget`, **Ctrl + .** → *Import library 'package:material_ui/material_ui.dart'*.

<details>
<summary><code>lib/estrellas.dart</code></summary>

```dart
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

| Pieza | Qué hace | En Compose (`Estrellas.kt`) |
|---|---|---|
| `class Estrellas extends StatelessWidget` | El componente, sin estado | `@Composable fun Estrellas(…)` |
| `required this.nota, required this.onChanged` y los campos `final` | Los dos datos que hay que dar al crearlo | Los parámetros `nota: Int` y `onChanged: (Int) -> Unit` |
| `Widget build(BuildContext context)` | Devuelve lo que se dibuja | El cuerpo de la función |
| `Row(mainAxisSize: MainAxisSize.min, children: […])` | Las estrellas en fila, ocupando solo su ancho | `Row { … }` |
| `for (var i = 1; i <= 5; i++)` | Dentro de la lista `children`, las cinco estrellas | `for (i in 1..5)` |
| `GestureDetector(onTap: () => onChanged(i), child: …)` | Al tocar la estrella `i`, avisa con su número | `Modifier.clickable { onChanged(i) }` |
| `i <= nota ? '★' : '☆'` | Llena o vacía | `if (i <= nota) "★" else "☆"` |
| `TextStyle(fontSize: 40)` | El tamaño, en puntos | `fontSize = 40.sp` |

2. En la terminal de VS Code:

   ```powershell
   flutter analyze
   ```

**Comprueba que…** `flutter analyze` dice `No issues found!`. En el emulador todavía no cambia nada: el widget existe, pero ninguna pantalla lo usa.

---

## Paso 4 · El detalle: la pantalla con estado

**Qué se consigue.** La pantalla que usa `Estrellas` y guarda la nota: al tocar una estrella, la nota cambia.

**Lo que hay que saber.**

- `PantallaEstrellas` es un **`StatefulWidget`**: tiene dos clases, el widget y su **`State`**, donde vive el dato que cambia, `_nota`. Flutter conserva el `State` entre un `build` y el siguiente, como `remember` en Compose ([apartado 3](../apuntes.md#3-el-estado-y-el-redibujado)).
- **`setState(() => _nota = nueva)`** cambia la nota **y avisa** a Flutter, que vuelve a ejecutar `build`. Sin `setState`, la nota cambiaría pero la pantalla no. En Compose, el aviso lo da el propio `mutableStateOf` al asignarle otro valor.
- El `_` delante de un nombre lo hace privado del archivo: `_nota` y `_PantallaEstrellasState` solo se ven en `main.dart`.
- `runApp(MaterialApp(home: …))` arranca la app con su pantalla de inicio, como `setContent` en la actividad de Android.
- **`flutter test`** prueba un widget sin emulador: la prueba lo dibuja, toca y comprueba lo que sale. La prueba que trae `flutter create` es la del contador y, con el `main.dart` nuevo, deja de compilar: se cambia por una de `estrellas`.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart`, menos su primera línea (`import 'package:material_ui/material_ui.dart';`), por el del desplegable. Con el cursor sobre `Estrellas`, **Ctrl + .** → *Import library 'estrellas.dart'*.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
// estrellas-flutter: la miniapp de estrellas, hecha en Flutter
void main() {
  runApp(const MaterialApp(
    title: 'estrellas-flutter',
    home: PantallaEstrellas(),
  ));
}

// La pantalla, de arriba abajo: las estrellas y la nota. Guarda la nota elegida
class PantallaEstrellas extends StatefulWidget {
  const PantallaEstrellas({super.key});

  @override
  State<PantallaEstrellas> createState() => _PantallaEstrellasState();
}

class _PantallaEstrellasState extends State<PantallaEstrellas> {
  int _nota = 0; // el estado: la nota elegida

  @override
  Widget build(BuildContext context) {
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
          ],
        ),
      ),
    );
  }
}
```

</details>

| Pieza | Qué hace | En Compose (`MainActivity.kt`) |
|---|---|---|
| `runApp(const MaterialApp(… home: PantallaEstrellas()))` | La app, con su pantalla de inicio | `setContent { EstrellasTheme { … } }` |
| `class PantallaEstrellas extends StatefulWidget` | El widget con estado. `createState` crea su `State` | `@Composable fun PantallaEstrellas(…)` |
| `int _nota = 0;` | El estado: la nota elegida, en el `State` | `var nota by remember { mutableStateOf(0) }` |
| `onChanged: (nueva) => setState(() => _nota = nueva)` | Guarda la nota nueva y pide a Flutter que vuelva a ejecutar `build` | `onChanged = { nueva -> nota = nueva }` |
| `Center(child: Column(mainAxisSize: MainAxisSize.min, …))` | Las estrellas y el texto, uno debajo de otro y centrados | `Column` con `Arrangement.Center` y `Alignment.CenterHorizontally` |
| `Text('Nota: $_nota')` | El número elegido, debajo de las estrellas | `Text("Nota: $nota")` |

2. Sustituye todo `test/widget_test.dart`, menos sus tres líneas `import`, por el del desplegable. La prueba repite el flujo sin emulador: toca la cuarta estrella y comprueba que sale la nota 4.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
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

| Pieza | Qué hace |
|---|---|
| `tester.pumpWidget(…)` | Dibuja la pantalla, sin emulador |
| `tester.tap(find.text('☆').at(3))` | Toca la cuarta estrella vacía (se cuenta desde 0) |
| `tester.pump()` | Vuelve a dibujar, como haría Flutter después de `setState` |
| `expect(find.text('Nota: 4'), findsOneWidget)` | Comprueba que sale el texto `Nota: 4` |

3. En la terminal de VS Code:

   ```powershell
   flutter analyze
   flutter test
   ```

4. Con el emulador arrancado, pulsa **Run** encima de `void main()` en `main.dart` y toca la **cuarta** estrella, y después la primera.

**Comprueba que…**

- `flutter analyze` dice `No issues found!`, y `flutter test` termina con `All tests passed!`;
- al abrirse la app, salen cinco estrellas vacías y `Nota: 0`;
- al tocar la cuarta, se llenan cuatro estrellas y debajo pone `Nota: 4`, como en la imagen de la introducción;
- al tocar la primera, queda una estrella llena y `Nota: 1`.

**Si falla…** Si `flutter analyze` da errores en `test/widget_test.dart` que hablan de `MyApp`, la prueba sigue siendo la del contador: cámbiala por la del desplegable.

---

## Paso 5 · Comparar con `estrellas`

**Qué se consigue.** Ver que el flujo es el mismo en las dos tecnologías y en qué cambia la forma de escribirlo, y ver el *hot reload*.

**Lo que hay que saber.**

- En las dos, el componente no guarda nada: recibe la nota y avisa. Quien guarda la nota es la pantalla ([apartado 2](../apuntes.md#2-componentes-reciben-datos-y-avisan)).
- En las dos, lo que cambia la pantalla es cambiar el estado de la forma correcta: `setState` en Flutter, asignar un `mutableStateOf` en Compose ([apartado 3](../apuntes.md#3-el-estado-y-el-redibujado)).
- Al guardar con la app en marcha, Flutter hace un ***hot reload***: mete el código nuevo en la app que ya funciona y vuelve a ejecutar `build`, **sin perder el estado**. En Android, cada cambio necesita ▶ otra vez, y la app empieza de nuevo ([apartado 12](../apuntes.md#12-flutter-la-misma-idea-en-dart)).

**Qué hay que hacer.**

1. Con `estrellas-flutter` en marcha y la nota en 4, cambia en `main.dart` el texto `'Nota: $_nota'` por `'Has elegido: $_nota'` y guarda (`Ctrl + S`). Después vuelve a dejarlo como estaba y guarda.
2. Abre a la vez `estrellas.dart` y el `Estrellas.kt` de `estrellas`, y después `main.dart` y `MainActivity.kt`. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `estrellas-flutter` | `estrellas` |
|---|---|---|
| El lenguaje y el editor | Dart, en VS Code | Kotlin, en Android Studio |
| El componente | `class Estrellas extends StatelessWidget`, en `lib/estrellas.dart` | `@Composable fun Estrellas(…)`, en `Estrellas.kt` |
| Lo que recibe | Campos `final int nota` y `final ValueChanged<int> onChanged` | Parámetros `nota: Int` y `onChanged: (Int) -> Unit` |
| Lo que dibuja | Lo que devuelve `build` | El cuerpo de la función |
| Las cinco estrellas | `Row` con `for (var i = 1; i <= 5; i++)` | `Row` con `for (i in 1..5)` |
| Responder al toque | `GestureDetector(onTap: () => onChanged(i))` | `Modifier.clickable { onChanged(i) }` |
| La pantalla | `class PantallaEstrellas extends StatefulWidget`, con su `State` | `@Composable fun PantallaEstrellas(…)` |
| El estado | `int _nota = 0;`, en el `State` | `var nota by remember { mutableStateOf(0) }` |
| Cambiar el estado | `setState(() => _nota = nueva);` | `nota = nueva` |
| Qué se vuelve a ejecutar | `build` | `PantallaEstrellas` (recomposición) |
| Centrar | `Center` y `Column(mainAxisSize: MainAxisSize.min)` | `Column` con `Arrangement.Center` y `Alignment.CenterHorizontally` |
| Probarlo | `flutter test`, sin emulador, y en el emulador | En el emulador |
| Ver un cambio de código | Guardar: *hot reload*, y la nota se conserva | ▶ otra vez: la app empieza de nuevo, con la nota a 0 |
| Las bibliotecas | `pubspec.yaml` | `libs.versions.toml` y `build.gradle.kts` |

**Comprueba que…**

- al guardar el cambio de texto, la app dice `Has elegido: 4` sin volver a empezar: la nota sigue en 4;
- en los dos proyectos, el mismo toque (la cuarta estrella) deja la misma pantalla (`Nota: 4`), y en cada par de archivos se localizan el componente, el estado y dónde se cambia.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `flutter` no se reconoce | El terminal se abrió antes de cambiar el `Path`: abre otro (paso 1) |
| `flutter doctor` dice `cmdline-tools component is missing` o `Android license status unknown` | Sigue la tabla del paso 1 |
| Android Studio falla con un error de `jlink` | Falta `.vscode/settings.json` en `estrellas-flutter` (paso 2) |
| `flutter analyze` da errores en `test/widget_test.dart` que hablan de `MyApp` | Cambia la prueba por la del paso 4 |
| `Undefined class 'StatelessWidget'` o `Undefined name 'Estrellas'` | Falta el `import`: **Ctrl + .** › *Import library…* (pasos 3 y 4) |
| `Target of URI doesn't exist: 'estrellas.dart'` | `estrellas.dart` no está en `lib`, o tiene otro nombre (paso 3) |
| Al tocar no cambia nada | La nota se cambia sin `setState` (paso 4) |
| Al tocar no cambia nada y no hay ningún error | Falta el `GestureDetector`, o `onTap` no llama a `onChanged` (paso 3) |
| Al guardar no cambia la app | La app no está en marcha desde VS Code: pulsa **Run** (paso 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `flutter doctor` muestra `[✓]` en **Flutter** y en **Android toolchain** (paso 1) |  |
| `estrellas-flutter` está creado, con `.vscode/settings.json` y el nombre `estrellas-flutter` en el manifiesto (paso 2) |  |
| `lib/estrellas.dart` existe y `flutter analyze` no da avisos (paso 3) |  |
| `flutter test` pasa: tocar la cuarta estrella da `Nota: 4` (paso 4) |  |
| En el emulador, al tocar la cuarta, cuatro estrellas llenas y `Nota: 4` (paso 4) |  |
| Al guardar un cambio con la app en marcha, la nota se conserva (paso 5) |  |
| Se localizan en las dos versiones el componente, el estado y dónde se cambia (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el flujo. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Al tocar la estrella que ya está elegida, la nota vuelve a 0, como en el «Hazlo tú» de `estrellas`: con `Nota: 4`, tocar la cuarta deja cinco estrellas vacías y `Nota: 0`.

**Pista.** Es el mismo cambio que en Kotlin, en el mismo sitio: el componente decide qué número pasa a `onChanged`. En Dart, «si se cumple, esto; si no, lo otro» se escribe `condición ? esto : loOtro`.

**Debe salir**, al tocar la cuarta dos veces seguidas: primero `Nota: 4` y después `Nota: 0`, con las cinco estrellas vacías.

<details>
<summary>Solución</summary>

En `lib/estrellas.dart`:

```dart
            onTap: () => onChanged(i == nota ? 0 : i),
```

- Como en Kotlin, el cambio va en el componente, y la pantalla sigue igual: recibe un número y lo guarda con `setState`.
- `i == nota ? 0 : i` es el `if (i == nota) 0 else i` de Kotlin.

</details>

---

## Más práctica

### 1. Sin `setState`

Cambia `setState(() => _nota = nueva)` por `_nota = nueva`, guarda y toca la cuarta estrella. Después déjalo como estaba.

<details>
<summary>Explicación</summary>

La pantalla no cambia: `_nota` vale 4, pero nadie ha avisado a Flutter, y `build` no se vuelve a ejecutar. El flujo se corta en el segundo momento. Es lo que pasaba en Compose con una variable normal en lugar de `mutableStateOf`: `setState` es lo que une el cambio del dato con el redibujado.

</details>

### 2. Girar el móvil

Pon la nota en 4 en `estrellas-flutter` y en `estrellas`, y gira el emulador. ¿Qué pasa con la nota en cada una?

<details>
<summary>Explicación</summary>

En `estrellas`, la nota vuelve a 0: Android destruye la actividad al girar, y `remember` se pierde ([apartado 4](../apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)). En `estrellas-flutter`, la nota sigue en 4: una app de Flutter es una sola actividad, y su manifiesto (`android:configChanges`, con `orientation` y `screenSize`) le dice a Android que no la destruya al girar; Flutter solo vuelve a ejecutar `build` con el tamaño nuevo, y el `State` sigue.

</details>

---

## Para ampliar

- **Más Flutter:** la navegación (`Navigator.push` y `Navigator.pop`), las listas (`ListView`) y los formularios (`Form` y `TextFormField`) tienen su equivalente en cada miniapp de la unidad; los apuntes dicen cuál es cada una en Compose ([apartado 12](../apuntes.md#12-flutter-la-misma-idea-en-dart)).
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
