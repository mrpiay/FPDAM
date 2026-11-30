# PMDM · Miniapp · hola

**Para descargar:** los [proyectos terminados](hola.zip), con las carpetas `hola-flutter` y `hola-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`hola`** es la app más pequeña posible: una pantalla con un texto. Se hace dos veces: **`hola-flutter`**, en Flutter, que se escribe en VS Code, y **`hola-android`**, en Kotlin con Jetpack Compose, que se escribe en Android Studio.

El código no es lo importante. Lo importante es el **flujo habitual de trabajo**, el mismo en todas las miniapps del módulo: crear el proyecto, ejecutarlo en el emulador, cambiar el código y ver el cambio, y, cuando algo está mal escrito, leer el error. Primero se hace en Flutter y después en Android, y al final se comparan.

| `hola-flutter` | `hola-android` |
|---|---|
| ![hola-flutter en el emulador: «Hola, Flutter» en el centro de la pantalla y la cinta DEBUG arriba a la derecha](../img/hola-flutter.png) | ![hola-android en el emulador: «Hola, Android» arriba a la izquierda](../img/hola-android.png) |

Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0)
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Cada vez que se trabaja en una app pasa esto, en este orden:

1. **Se crea el proyecto**, una sola vez: `flutter create` o el asistente de Android Studio generan todas las carpetas y una app de ejemplo que ya funciona.
2. **Se ejecuta:** se compila el código, se instala la app en el emulador y se abre. La primera vez tarda unos minutos; las siguientes, segundos.
3. **Se cambia el código y se guarda.** En Flutter, el cambio aparece al guardar (*hot reload*); en Android, al volver a ejecutar.
4. **Si el código tiene un error**, no compila: la consola dice en qué archivo, línea y columna está y qué falta. En el emulador sigue la versión anterior hasta que se corrige.

```
escribir el código ──► guardar ──► compilar ──► instalar en el emulador ──► ver la pantalla
                                      │
                                      └─► si hay un error: se lee en la consola, se corrige y se guarda otra vez
```

Los «Comprueba que…» de cada paso comprueban este flujo: lo que se ve en el emulador y lo que sale en la consola.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Las herramientas

**Qué se consigue.** Android Studio con un emulador Pixel 9, el SDK (*Software Development Kit*) de Flutter en `C:\dam\flutter` y VS Code con la extensión de Flutter.

**Lo que hay que saber.**

- Android Studio instala el **SDK de Android**, que compila e instala las apps, y el **emulador**, un móvil que funciona dentro del ordenador ([apartado 2](../apuntes.md#2-las-herramientas)).
- Flutter usa ese mismo SDK y ese mismo emulador: por eso Android Studio se instala primero.
- Flutter y Gradle fallan con rutas largas o con ñ, tildes o espacios: el SDK va en `C:\dam\flutter` y los proyectos en `C:\dam\pmdm`.
- `flutter doctor` revisa el equipo y dice qué falta y cómo arreglarlo.

**Qué hay que hacer.**

1. **Android Studio.** Descárgalo de [developer.android.com/studio](https://developer.android.com/studio) e instálalo con las opciones que trae. Al abrirlo por primera vez, en el asistente elige **Standard**, acepta las licencias y pulsa **Finish**: descarga el SDK de Android, y tarda unos minutos.
2. **El emulador.** En Android Studio, *View > Tool Windows > Device Manager* → **+** → **Create Virtual Device** → **Pixel 9** → **Next**. Elige la versión de Android más reciente de la lista (si tiene el icono de descarga, púlsalo y espera) → **Finish**. Pulsa ▶ junto al Pixel 9.
3. **Git**, que Flutter necesita. En PowerShell, `git --version` tiene que mostrar una versión. Si no, instálalo desde [git-scm.com](https://git-scm.com/download/win) con las opciones que trae.
4. **El SDK de Flutter.** Descarga el zip para Windows, canal **stable**, desde [docs.flutter.dev/install/archive](https://docs.flutter.dev/install/archive). Descomprímelo en `C:\dam` (clic derecho → **Extraer todo…** → `C:\dam`): dentro ya hay una carpeta `flutter`, así que queda `C:\dam\flutter`.
5. **Flutter en el `Path`**, para escribir `flutter` en cualquier terminal. En PowerShell, en una sola línea:

   ```powershell
   [Environment]::SetEnvironmentVariable('Path', [Environment]::GetEnvironmentVariable('Path', 'User') + ';C:\dam\flutter\bin', 'User')
   ```

   Añade `C:\dam\flutter\bin` al final del `Path` de tu usuario. Solo lo ven los programas que se abren después: cierra PowerShell y VS Code.
6. **`flutter doctor`.** En un PowerShell nuevo:

   ```powershell
   flutter doctor
   ```

   La primera vez suele faltar algo de **Android toolchain**:

   | Lo que dice | Qué hacer |
   |---|---|
   | `cmdline-tools component is missing` | En Android Studio, en la pantalla de bienvenida, menú **⋮** → **SDK Manager** → pestaña **SDK Tools** → marca **Android SDK Command-line Tools (latest)** → **Apply** → **OK** |
   | `Android license status unknown` | `flutter doctor --android-licenses`, y `y` + **Intro** en cada licencia |
   | `[✗] Visual Studio - develop Windows apps` | Solo hace falta para apps de escritorio de Windows, que no se hacen: se deja así |

   Vuelve a ejecutar `flutter doctor` hasta que **Flutter** y **Android toolchain** salgan con `[✓]`.
7. **La extensión de VS Code.** Panel de **Extensiones** (`Ctrl + Mayús + X`) → busca **Flutter** (de *Dart Code*) → **Install**. Instala también la extensión **Dart**.

**Comprueba que…**

- el Pixel 9 arranca y muestra la pantalla de inicio de Android;
- `flutter --version` empieza por `Flutter 3.50.1 • channel stable` (o una versión posterior);
- `flutter doctor` muestra `[✓]` en **Flutter** y en **Android toolchain**;
- en VS Code, con `Ctrl + Mayús + P` y escribiendo `flutter`, sale **Flutter: Run Flutter Doctor**.

**Si falla…** Si `flutter` no se reconoce, el terminal se abrió antes del cambio del `Path`: ciérralo y abre otro. Si la carpeta quedó como `C:\dam\flutter\flutter`, mueve la interior a `C:\dam`.

---

## Paso 2 · Crear `hola-flutter`

**Qué se consigue.** El proyecto `hola-flutter`, con una pantalla que dice «Hola, Flutter».

**Lo que hay que saber.**

- `flutter create` genera el proyecto entero y una app de ejemplo, un contador. El código de la app está en `lib/main.dart` ([apartado 3](../apuntes.md#3-un-proyecto-de-flutter)).
- El nombre del proyecto de Dart va en minúsculas y con `_`: `hola_flutter`. La carpeta se llama `hola-flutter`, como el programa.
- La pantalla es un árbol de **widgets**: la app (`MaterialApp`) tiene una pantalla (`Scaffold`), con un widget que centra (`Center`) un texto (`Text`).
- La carpeta `android` es un proyecto de Android: su `AndroidManifest.xml` dice el nombre que se ve debajo del icono.

**Qué hay que hacer.**

1. En PowerShell, una línea cada vez:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\pmdm
   cd C:\dam\pmdm
   flutter create --org dam --project-name hola_flutter --platforms android hola-flutter
   code hola-flutter
   ```

   | Parte | Qué hace |
   |---|---|
   | `--org dam` | El principio del identificador de la app: queda `dam.hola_flutter` |
   | `--project-name hola_flutter` | El nombre del proyecto de Dart |
   | `--platforms android` | Solo crea la carpeta de Android, no las de iOS, web o escritorio |
   | `hola-flutter` | La carpeta que se crea |

   Si VS Code pregunta si confías en los autores de la carpeta, **Yes, I trust the authors**.
2. **Que VS Code no abra el proyecto de Android.** Con la extensión de Java instalada (la de Programación), VS Code ve la carpeta `android`, que es un proyecto de Gradle, y lo importa con su propio Java; después, Android Studio falla al compilar con un error de `jlink`. Para evitarlo, en el Explorador de VS Code crea la carpeta `.vscode` (con el punto) y dentro el archivo `settings.json`:

   ```json
   {
     "java.import.gradle.enabled": false,
     "java.gradle.buildServer.enabled": "off",
     "gradle.autoDetect": "off"
   }
   ```

   Guárdalo y recarga VS Code: `Ctrl + Mayús + P` → **Developer: Reload Window**.
3. Abre `lib/main.dart` y sustituye todo su contenido por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

// hola-flutter: una pantalla con un texto
void main() {
  runApp(const HolaApp());
}

class HolaApp extends StatelessWidget {
  const HolaApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      title: 'hola-flutter',
      home: Scaffold(
        body: Center(
          child: Text('Hola, Flutter'),
        ),
      ),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `import 'package:material_ui/material_ui.dart';` | Trae los widgets de Material Design |
| `void main() { runApp(const HolaApp()); }` | El punto de entrada: arranca la app con el widget `HolaApp` |
| `class HolaApp extends StatelessWidget` | Un widget propio, sin estado: solo muestra lo que tiene |
| `Widget build(BuildContext context)` | Devuelve los widgets que forman `HolaApp` |
| `MaterialApp(title: …, home: …)` | La app: su título (el de la lista de apps recientes) y su pantalla de inicio |
| `Scaffold(body: Center(child: Text('Hola, Flutter')))` | La pantalla, con el texto en el centro |

4. La prueba que trae `flutter create`, `test/widget_test.dart`, es la del contador, y con el `main.dart` nuevo ya no compila. Sustituye su contenido por el del desplegable, que comprueba que la pantalla muestra el texto.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';

import 'package:hola_flutter/main.dart';

// Comprueba que la pantalla muestra el texto
void main() {
  testWidgets('muestra Hola, Flutter', (tester) async {
    await tester.pumpWidget(const HolaApp());
    expect(find.text('Hola, Flutter'), findsOneWidget);
  });
}
```

</details>

5. El nombre bajo el icono: abre `android/app/src/main/AndroidManifest.xml` y, en la línea `android:label="hola_flutter"`, cambia `hola_flutter` por `hola-flutter`. Guarda.
6. En la terminal de VS Code (`Ctrl + ñ`):

   ```powershell
   flutter analyze
   flutter test
   ```

**Comprueba que…** `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`. En el Explorador de VS Code están `lib/main.dart`, `test/widget_test.dart`, `pubspec.yaml`, la carpeta `android` y `.vscode/settings.json`.

---

## Paso 3 · Ejecutar en el emulador

**Qué se consigue.** `hola-flutter` funcionando en el Pixel 9.

**Lo que hay que saber.**

- Ejecutar es compilar, instalar y abrir, en ese orden ([apartado 5](../apuntes.md#5-el-flujo-de-trabajo)). Para Android, Flutter compila con Gradle, igual que Android Studio.
- La primera compilación tarda varios minutos, porque Gradle descarga lo que le falta. Las siguientes, segundos.
- **Run** ejecuta la app en modo *debug*: lleva la cinta **DEBUG** y permite el *hot reload*.

**Qué hay que hacer.**

1. Arranca el emulador, en la terminal de VS Code:

   ```powershell
   flutter emulators --launch Pixel_9
   ```

   Espera a ver la pantalla de inicio del móvil. Después, `flutter devices` tiene que mostrar una línea con `emulator-5554` y `Android 17 (API 37)`.
2. Abajo a la derecha, en la barra de estado de VS Code, tiene que salir el emulador como dispositivo. Si sale Chrome o Windows, haz clic ahí y elige el emulador.
3. En `lib/main.dart`, encima de `void main() {`, salen en gris tres palabras: **Run | Debug | Profile**. Pulsa **Run**. En la pestaña **Debug Console** se ve el progreso: `Running Gradle task 'assembleDebug'…`.

**Comprueba que…** en el emulador se abre una pantalla blanca con **Hola, Flutter** en el centro y la cinta **DEBUG** arriba a la derecha, como en la imagen de la introducción. En la lista de apps del móvil (desliza hacia arriba desde abajo), el icono de Flutter se llama **hola-flutter**.

**Si falla…** Si tarda mucho, es la primera compilación: espera. Si sale un error de `jlink` o de Java, falta el `.vscode/settings.json` del paso 2.

---

## Paso 4 · Cambiar el texto: el *hot reload*

**Qué se consigue.** Ver cómo un cambio en el código llega al emulador al guardar, sin volver a ejecutar.

**Lo que hay que saber.**

- Al guardar con la app en marcha, Flutter hace un ***hot reload***: compila solo lo que ha cambiado, lo mete en la app que ya funciona y vuelve a ejecutar `build`, que dibuja la pantalla otra vez ([apartado 5](../apuntes.md#5-el-flujo-de-trabajo)).
- Si el cambio no se ve, casi siempre es que el archivo no se ha guardado: en la pestaña del archivo sale un punto en lugar de la ✕.

**Qué hay que hacer.**

1. Con la app en marcha, en `lib/main.dart`, cambia `'Hola, Flutter'` por `'Hola, mundo'` y guarda (`Ctrl + S`).
2. Mira el emulador y la *Debug Console*.
3. Vuelve a dejarlo como estaba, `'Hola, Flutter'`, y guarda otra vez.

**Comprueba que…** al guardar, el texto del emulador cambia a **Hola, mundo** en un segundo, sin que la app se cierre, y en la *Debug Console* sale una línea que empieza por `Reloaded`. Al volver a guardar, vuelve a **Hola, Flutter**.

---

## Paso 5 · Provocar un error y leerlo

**Qué se consigue.** Saber dónde sale un error de compilación en Flutter y cómo se lee.

**Lo que hay que saber.**

- Un error de compilación dice el **archivo**, la **línea**, la **columna** y **qué espera** el compilador ([apartado 6](../apuntes.md#6-leer-un-error)).
- VS Code lo marca antes de ejecutar: subrayado en rojo y en la pestaña **Problems**.
- Con un error, el *hot reload* no se hace: en el emulador sigue la última versión que compiló.

**Qué hay que hacer.**

1. En `lib/main.dart`, borra el `;` del final de la línea `runApp(const HolaApp());` y guarda.
2. Mira la pestaña **Problems**, la *Debug Console* y el emulador.
3. Escribe otra vez el `;` y guarda.

**Comprueba que…**

- en **Problems** sale `Expected to find ';'.` en `main.dart`, línea 5;
- en la *Debug Console*, el compilador dice `lib/main.dart:5:25: Error: Expected ';' after this.`: archivo `lib/main.dart`, línea 5, columna 25;
- el emulador sigue mostrando **Hola, Flutter**;
- al escribir el `;` y guardar, **Problems** queda vacío y `flutter analyze` vuelve a decir `No issues found!`.

---

## Paso 6 · Crear y ejecutar `hola-android`

**Qué se consigue.** El proyecto `hola-android`, creado con el asistente de Android Studio y funcionando en el emulador.

**Lo que hay que saber.**

- La plantilla **Empty Activity** (la del logo de Compose) crea una app con Kotlin y Compose que ya funciona: una actividad, `MainActivity`, que dibuja un texto ([apartado 4](../apuntes.md#4-un-proyecto-de-android)).
- El **Package name** es el identificador de la app (`dam.hola`), y también la carpeta del código y la primera línea de cada archivo de Kotlin.
- El **Name** es el nombre que se ve debajo del icono: `hola-android`.
- Al abrir un proyecto, Android Studio lo prepara con Gradle (*Gradle sync*). La primera vez descarga bibliotecas y tarda unos minutos.

**Qué hay que hacer.**

1. En Android Studio, en la pantalla de bienvenida, **New Project** (con otro proyecto abierto, *File > New > New Project*).
2. A la izquierda, **Phone and Tablet**; en el centro, **Empty Activity**. **Next**.
3. Rellena así:

   | Campo | Valor |
   |---|---|
   | Name | `hola-android` |
   | Package name | `dam.hola` |
   | Save location | `C:\dam\pmdm\hola-android` |
   | Minimum SDK | **API 24 («Nougat»; Android 7.0)** (API, *Application Programming Interface*) |
   | Build configuration language | **Kotlin DSL (build.gradle.kts)** (DSL, *Domain-Specific Language*) |

4. **Finish**, y espera a que termine el *Gradle sync* (la barra de abajo).
5. Arriba a la derecha, elige el **Pixel 9** y pulsa ▶ (*Run*).

**Comprueba que…** en el emulador se abre una app que dice **Hello Android!** arriba a la izquierda, y que en la lista de apps del móvil está **hola-android**. En el panel *Project*, con la vista **Android**, están `app > kotlin+java > dam.hola > MainActivity.kt` y `app > manifests > AndroidManifest.xml`.

**Si falla…** Si el *Gradle sync* da un error de `jlink` o del JDK (*Java Development Kit*): *File > Settings > Build, Execution, Deployment > Build Tools > Gradle* → **Gradle JDK**: el de Android Studio (`jbr`), y *File > Sync Project with Gradle Files*.

---

## Paso 7 · Cambiar el texto y volver a ejecutar

**Qué se consigue.** Que `hola-android` diga «Hola, Android», y ver cómo llega el cambio al emulador en Android.

**Lo que hay que saber.**

- `Greeting` es un **composable**: una función con `@Composable` que recibe un nombre y muestra un `Text` ([apartado 4](../apuntes.md#4-un-proyecto-de-android)).
- `onCreate` la llama con `name = "Android"`, y `"Hello $name!"` mete el valor de `name` en el texto.
- En Android, el cambio se ve **volviendo a ejecutar**: ▶ compila lo que ha cambiado, instala la app otra vez y la abre ([apartado 5](../apuntes.md#5-el-flujo-de-trabajo)).
- `@Preview` dibuja `Greeting` dentro de Android Studio, en la vista *Split*, sin el emulador.

**Qué hay que hacer.**

1. En `MainActivity.kt`, dentro de `Greeting`, cambia `text = "Hello $name!",` por `text = "Hola, $name",`. El archivo queda como el del desplegable.
2. Pulsa ▶ otra vez.

<details>
<summary><code>app/src/main/java/dam/hola/MainActivity.kt</code></summary>

```kotlin
package dam.hola

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.tooling.preview.Preview
import dam.hola.ui.theme.HolaandroidTheme

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            HolaandroidTheme {
                Scaffold( modifier = Modifier.fillMaxSize() ) { innerPadding ->
                    Greeting(
                        name = "Android",
                        modifier = Modifier.padding(innerPadding)
                    )
                }
            }
        }
    }
}

@Composable
fun Greeting(name: String, modifier: Modifier = Modifier) {
    Text(
        text = "Hola, $name",
        modifier = modifier
    )
}

@Preview(showBackground = true)
@Composable
fun GreetingPreview() {
    HolaandroidTheme {
        Greeting("Android")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `class MainActivity : ComponentActivity()` | La actividad: Android la crea al abrir la app |
| `onCreate` → `setContent { … }` | Al crearse, dice qué se dibuja: el tema, la pantalla y el saludo |
| `HolaandroidTheme { … }` | El tema (colores y letras) que creó el asistente, en `ui.theme`. Su nombre sale del *Name* del proyecto, sin el guion |
| `Scaffold(…) { innerPadding -> … }` | La estructura de la pantalla. `innerPadding` es el margen para no quedar debajo de la barra de estado |
| `fun Greeting(name: String, …)` | El composable del saludo: un `Text` con el nombre que recibe |
| `@Preview fun GreetingPreview()` | La vista previa de Android Studio |

**Comprueba que…** tras unos segundos, el emulador muestra **Hola, Android** arriba a la izquierda, como en la imagen de la introducción. En la ventana **Run**, abajo, sale la instalación (`Launching 'app' on Pixel 9`).

---

## Paso 8 · Provocar un error y leerlo

**Qué se consigue.** Saber dónde sale un error de compilación en Android Studio y cómo se lee.

**Lo que hay que saber.**

- El mensaje tiene la misma forma que en Flutter: archivo, línea, columna y qué falla ([apartado 6](../apuntes.md#6-leer-un-error)).
- Los errores de compilación salen en la ventana **Build**; **Logcat** muestra lo que pasa con la app ya en marcha.
- `Unresolved reference` significa que el compilador no conoce ese nombre: está mal escrito o falta su `import`.

**Qué hay que hacer.**

1. En `Greeting`, cambia `Text(` por `Txt(`.
2. Pon el ratón encima de `Txt`, que sale en rojo, y lee el aviso.
3. Pulsa ▶ y mira la ventana **Build**, abajo.
4. Vuelve a escribir `Text(` y pulsa ▶.

**Comprueba que…**

- en la ventana **Build** sale `e: file:///C:/dam/pmdm/hola-android/app/src/main/java/dam/hola/MainActivity.kt:35:5 Unresolved reference 'Txt'.`: archivo `MainActivity.kt`, línea 35, columna 5;
- la app no se instala: el emulador sigue mostrando **Hola, Android**;
- al corregirlo y pulsar ▶, la compilación termina bien (`BUILD SUCCESSFUL` en la ventana **Build**) y la app se abre otra vez.

---

## Paso 9 · Comparar los dos proyectos

**Qué se consigue.** Ver, lado a lado, qué es igual y qué cambia entre Flutter y Android en el flujo de trabajo.

**Lo que hay que saber.**

- Las dos apps hacen lo mismo y se ven casi igual; el texto de Flutter está centrado porque `hola-flutter` usa `Center` ([apartado 1](../apuntes.md#1-nativo-y-multiplataforma)).
- La carpeta `android` de `hola-flutter` es un proyecto de Android como `hola-android`: tiene su `AndroidManifest.xml` y se compila con Gradle.

**Qué hay que hacer.**

1. Abre a la vez `hola-flutter/lib/main.dart` y `hola-android/app/src/main/java/dam/hola/MainActivity.kt`.
2. Localiza en cada uno el punto de entrada, el texto y la estructura de la pantalla, con la tabla de abajo.
3. Abre los dos `AndroidManifest.xml` y busca en cada uno dónde está el nombre que sale debajo del icono.

### Flutter y Kotlin, comparados

| | `hola-flutter` | `hola-android` |
|---|---|---|
| Lenguaje | Dart | Kotlin |
| Dónde se escribe | VS Code | Android Studio |
| Cómo se crea | `flutter create --org dam --project-name hola_flutter --platforms android hola-flutter` | Asistente **New Project** → **Empty Activity** |
| Dónde está el código | `lib/main.dart` | `app/src/main/java/dam/hola/MainActivity.kt` |
| Punto de entrada | `main()` → `runApp(const HolaApp())` | `MainActivity.onCreate` → `setContent { … }` |
| Un trozo de pantalla | `class HolaApp extends StatelessWidget`, con `build` | `@Composable fun Greeting(…)` |
| La estructura de la pantalla | `MaterialApp` y `Scaffold` | El tema y `Scaffold` |
| El texto | `Text('Hola, Flutter')` | `Text(text = "Hola, $name")` |
| Identificador de la app | `dam.hola_flutter` | `dam.hola` |
| Nombre bajo el icono | `android:label` en `android/app/src/main/AndroidManifest.xml` | `app_name` en `res/values/strings.xml`, que usa el manifiesto |
| Ver un cambio | Guardar: *hot reload*, en un segundo y sin cerrar la app | ▶ otra vez: compilar, instalar y abrir |
| Dónde sale un error de compilación | **Problems** y *Debug Console* | Ventana **Build** |
| Forma del error | `lib/main.dart:5:25: Error: Expected ';' after this.` | `MainActivity.kt:35:5 Unresolved reference 'Txt'.` |

**Comprueba que…** en el `AndroidManifest.xml` de `hola-flutter` está `android:label="hola-flutter"`, y en el de `hola-android`, `android:label="@string/app_name"`, que apunta a `hola-android` en `res/values/strings.xml`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `flutter` no se reconoce | Falta `C:\dam\flutter\bin` en el `Path`, o el terminal se abrió antes de añadirlo: abre otro (paso 1) |
| `flutter doctor` dice `cmdline-tools component is missing` o `Android license status unknown` | Instala las *Command-line Tools* desde el SDK Manager y ejecuta `flutter doctor --android-licenses` (paso 1) |
| `flutter create` dice `The name should consist of lowercase words separated by underscores` | Falta `--project-name hola_flutter`: el nombre de Dart no admite guiones (paso 2) |
| `flutter analyze` da errores en `test/widget_test.dart` | Sigue la prueba del contador: cámbiala por la del paso 2 |
| Al pulsar **Run**, la app se abre en Chrome o en Windows | El dispositivo de la barra de estado de VS Code no es el emulador: elígelo (paso 3) |
| La primera ejecución no parece avanzar | Es la primera compilación de Gradle: tarda varios minutos. En la *Debug Console* se ve `Running Gradle task 'assembleDebug'…` |
| El *hot reload* no hace nada | El archivo no está guardado, o la app no se ejecutó con **Run** desde VS Code (paso 4) |
| Error de `jlink` o de Java al compilar, en VS Code o en Android Studio | Falta `.vscode/settings.json` en `hola-flutter` (paso 2). En Android Studio, además, el **Gradle JDK** tiene que ser el de Android Studio (`jbr`) (paso 6) |
| Muchas cosas en rojo en Android Studio nada más crear el proyecto | El *Gradle sync* no ha terminado: espera, o *File > Sync Project with Gradle Files* |
| Al pulsar ▶ sale «Can't find service: package» | El emulador no ha terminado de arrancar: espera a la pantalla de inicio y pulsa ▶ otra vez |
| `Unresolved reference 'HolaandroidTheme'` al pegar el código | El proyecto no se llamó `hola-android` en el asistente: deja el nombre del tema que hay en tu `ui.theme/Theme.kt` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `flutter doctor` muestra `[✓]` en Flutter y en Android toolchain, y el Pixel 9 arranca (paso 1) |  |
| `hola-flutter` pasa `flutter analyze` y `flutter test` (paso 2) |  |
| `hola-flutter` muestra **Hola, Flutter** en el emulador, y bajo el icono pone **hola-flutter** (paso 3) |  |
| Al cambiar el texto y guardar, el emulador lo muestra sin cerrar la app (paso 4) |  |
| Sin el `;`, el error dice `lib/main.dart:5:25`, y el emulador sigue con la versión anterior (paso 5) |  |
| `hola-android` se crea con el asistente y muestra **Hello Android!** (paso 6) |  |
| Tras cambiar el texto y pulsar ▶, muestra **Hola, Android** (paso 7) |  |
| Con `Txt(`, la ventana **Build** dice `MainActivity.kt:35:5 Unresolved reference 'Txt'.` (paso 8) |  |
| En los dos `AndroidManifest.xml` se localiza el nombre de la app (paso 9) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el código. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Haz que `hola-android` diga **Hola, Kotlin**, cambiando **un solo argumento**, sin tocar la función `Greeting`.

**Pista.** El texto es `"Hola, $name"`: lo que cambia es el valor de `name`. Busca dónde se llama a `Greeting` desde `onCreate`.

**Debe salir** en el emulador, tras pulsar ▶: **Hola, Kotlin**.

<details>
<summary>Solución</summary>

En `onCreate`, la llamada queda así:

```kotlin
                    Greeting(
                        name = "Kotlin",
                        modifier = Modifier.padding(innerPadding)
                    )
```

- `Greeting` recibe el nombre como parámetro: el mismo composable sirve para cualquier saludo.
- La vista previa sigue diciendo «Hola, Android», porque `GreetingPreview` hace su propia llamada, `Greeting("Android")`. Cada llamada pasa su propio valor.

</details>

---

## Más práctica

Tres ejercicios cortos sobre el flujo de trabajo, sobre los proyectos terminados. Primero se hacen sin mirar; la respuesta está en el desplegable.

### 1. *Hot reload* y *hot restart*

Con `hola-flutter` en marcha desde VS Code, pulsa el botón **Restart** de la barra de depuración (la flecha circular verde, `Ctrl + Mayús + F5`). ¿Qué diferencia hay con guardar el archivo?

<details>
<summary>Respuesta</summary>

El *hot restart* vuelve a arrancar la app desde `main`, con el código nuevo; el *hot reload* solo vuelve a ejecutar `build` en la app que ya funciona. En `hola` se ve igual, porque la pantalla no guarda ningún dato que cambie. La diferencia se nota en `estrellas` (UD2): el *hot reload* conserva la nota elegida y el *hot restart* la pone a 0.

</details>

### 2. Ejecutar desde la terminal

Para la app (**Stop**, el cuadrado rojo) y ejecútala desde la terminal de VS Code, en la carpeta `hola-flutter`:

```powershell
flutter run
```

Cambia el texto, guarda y pulsa `r` en la terminal. Después pulsa `q`. ¿Qué hace cada tecla?

<details>
<summary>Respuesta</summary>

`flutter run` hace lo mismo que **Run**: compila, instala y abre la app. Desde la terminal, el cambio no se aplica al guardar: `r` hace el *hot reload*, `R` el *hot restart* y `q` termina (la app se queda instalada en el emulador).

</details>

### 3. El identificador de cada app

Busca el `applicationId` en `hola-flutter/android/app/build.gradle.kts` y en `hola-android/app/build.gradle.kts`. ¿Por qué pueden estar las dos apps instaladas a la vez en el emulador?

<details>
<summary>Respuesta</summary>

Porque tienen identificadores distintos: `dam.hola_flutter` y `dam.hola`. Android distingue las apps por su `applicationId`; si dos apps tuvieran el mismo, al instalar la segunda sustituiría a la primera.

</details>

---

## Para ampliar

- **Live Edit**, en Android Studio, aplica algunos cambios de los composables en el emulador sin pulsar ▶, de forma parecida al *hot reload* de Flutter.
- **Dónde consultar:** los [apuntes de la UD1](../apuntes.md), con las referencias a los libros al final.
