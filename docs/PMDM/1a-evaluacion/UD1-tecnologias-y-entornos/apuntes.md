# PMDM · UD1 · Tecnologías y entornos de desarrollo

Lo mínimo que hace falta para la miniapp [`hola`](miniapps/01-hola.md): qué es cada herramienta, cómo es un proyecto y qué pasa, en orden, cada vez que se cambia el código.

---

## 1. Nativo y multiplataforma

**En una frase:** una app **nativa** se escribe para un sistema con sus herramientas; una **multiplataforma** se escribe una vez y funciona en varios.

- **Nativa en Android:** el lenguaje es **Kotlin** y la interfaz se escribe con **Jetpack Compose**, en funciones marcadas con `@Composable`. Da acceso directo a todo el sistema en cuanto sale y el mejor rendimiento, pero sirve solo para Android: para iOS habría que escribir otra app.
- **Multiplataforma con Flutter** (de Google): el lenguaje es **Dart** y la interfaz se construye con **widgets**, unos dentro de otros. Con el mismo código salen apps para Android, iOS, web y escritorio. Flutter **dibuja él mismo** su interfaz, con su motor gráfico, así que se ve igual en todos los sistemas.
- Otras opciones multiplataforma: Kotlin Multiplatform (comparte la lógica en Kotlin), React Native (JavaScript) y .NET MAUI (*Multi-platform App UI*; C#).

| | Android nativo | Flutter |
|---|---|---|
| Lenguaje | Kotlin | Dart |
| Sistemas | Android | Android, iOS, web y escritorio |
| La interfaz | Funciones `@Composable` | Widgets |
| Quién dibuja la pantalla | Android | El motor de Flutter |
| Dónde se escribe en este módulo | Android Studio | VS Code |

---

## 2. Las herramientas

**En una frase:** el SDK (*Software Development Kit*) de Android compila y ejecuta las apps de Android, el emulador las prueba, y Flutter y Android Studio se apoyan en ellos.

| Herramienta | Qué es |
|---|---|
| **SDK de Android** (*Software Development Kit*, kit de desarrollo) | Las bibliotecas y programas para compilar apps de Android y para instalarlas en un móvil. Lo instala Android Studio |
| **Android Studio** | El entorno de desarrollo (IDE, *Integrated Development Environment*) oficial de Android. Trae el SDK, un **JDK** (*Java Development Kit*, el Java que usa Gradle) y el **Device Manager**, donde se crean los emuladores |
| **Emulador** (AVD, *Android Virtual Device*) | Un móvil Android que funciona dentro del ordenador. Se crea en el *Device Manager* eligiendo un modelo (Pixel 9) y una versión de Android |
| **Gradle** | La herramienta que **construye** la app de Android: compila el código, descarga las bibliotecas y genera el instalable (APK, *Android Package*). La usan Android Studio y también Flutter |
| **SDK de Flutter** | El compilador de Dart, las bibliotecas de Flutter y la orden `flutter` |
| **VS Code** con la extensión **Flutter** | El editor donde se escribe el código de Flutter. La extensión añade *Run*, el *hot reload* y los avisos de errores |

Las órdenes de `flutter` que hacen falta al empezar:

| Orden | Qué hace |
|---|---|
| `flutter doctor` | Revisa el equipo y dice qué falta para usar Flutter: `[✓]` bien, `[!]` falta algo, `[✗]` no está |
| `flutter create` | Crea un proyecto nuevo |
| `flutter emulators --launch Pixel_9` | Arranca el emulador |
| `flutter devices` | Lista los dispositivos donde se puede ejecutar la app |
| `flutter analyze` | Busca errores y avisos en el código sin ejecutarlo |
| `flutter test` | Ejecuta las pruebas automáticas de la carpeta `test` |

---

## 3. Un proyecto de Flutter

**En una frase:** el código está en `lib`, la configuración en `pubspec.yaml`, y la carpeta `android` es un proyecto de Android completo que Flutter genera.

| Carpeta o archivo | Qué es |
|---|---|
| `lib/main.dart` | El código de la app. La función `main()` es el punto de entrada: llama a `runApp` con el widget raíz |
| `pubspec.yaml` | El nombre del proyecto y las bibliotecas que usa (por ejemplo, `material_ui`, con los widgets de Material Design) |
| `test/` | Las pruebas automáticas |
| `android/` | Un proyecto de Android, con su `AndroidManifest.xml`. Al compilar, el código de Flutter se mete en él |
| `build/` | Lo compilado. No se toca: se vuelve a generar |

- El **nombre del proyecto** de Dart va en minúsculas y con `_` (`hola_flutter`): es el nombre del paquete. La carpeta puede llamarse de otra forma (`hola-flutter`).
- En `lib/main.dart`, cada pieza de la pantalla es un **widget**: `MaterialApp` (la app), `Scaffold` (la estructura de una pantalla), `Center` (centra a su hijo) y `Text` (un texto). Un `StatelessWidget` es un widget propio que solo muestra lo que recibe; su método `build` devuelve los widgets que lo forman.
- `const` delante de un widget dice que no cambia nunca: Flutter lo crea una sola vez.

---

## 4. Un proyecto de Android

**En una frase:** un proyecto de Android tiene el código en Kotlin, los recursos, el manifiesto y la configuración de Gradle, cada cosa en su sitio.

En el panel *Project* de Android Studio, con la vista **Android**:

| Dónde | Qué hay |
|---|---|
| `app > kotlin+java > dam.hola` | El código: `MainActivity.kt` y la carpeta `ui.theme` con el tema (colores y letras) |
| `app > res` | Los recursos: textos (`values/strings.xml`, donde está el nombre de la app), iconos (`mipmap`) |
| `app > manifests > AndroidManifest.xml` | La identidad de la app: su nombre, su icono y su actividad principal |
| `Gradle Scripts` | La configuración: `build.gradle.kts (Module :app)` con el `applicationId` y el `minSdk`, y `libs.versions.toml` con las versiones de las bibliotecas |

- La **actividad** `MainActivity` es el punto de entrada: Android la crea al abrir la app y llama a su método `onCreate`, que con `setContent { … }` dice qué se dibuja.
- Un **composable** es una función con `@Composable` que describe un trozo de pantalla: `Greeting(name)` muestra un `Text`. `Scaffold` es la estructura de una pantalla, como en Flutter.
- `@Preview` dibuja un composable en Android Studio, en el panel *Split* o *Design*, sin ejecutar la app.
- El **`applicationId`** (`dam.hola`) identifica la app en el móvil: no puede haber dos apps instaladas con el mismo. El **`minSdk`** es la versión de Android más antigua en la que se puede instalar, dada por su nivel de API (*Application Programming Interface*; 24 es Android 7.0).

---

## 5. El flujo de trabajo

**En una frase:** se escribe el código, se guarda, se compila, se instala en el emulador y se ve; y vuelta a empezar.

```
escribir el código ──► guardar ──► compilar ──► instalar en el emulador ──► ver la pantalla
                                      │
                                      └─► si hay un error: se lee en la consola, se corrige y se guarda otra vez
```

- La **primera ejecución** tarda unos minutos: Gradle compila todo el proyecto de Android y descarga lo que le falta. Las siguientes, segundos.
- **En Flutter**, con la app en marcha, al guardar se hace un ***hot reload*** (recarga en caliente): Flutter compila solo lo que ha cambiado, lo mete en la app que ya está funcionando y vuelve a dibujar la pantalla, sin cerrarla. El ***hot restart*** vuelve a arrancar la app desde `main`, con el código nuevo.
- **En Android Studio**, el cambio se ve volviendo a pulsar ▶ (*Run*): Gradle compila lo que ha cambiado, instala la app otra vez y la abre.
- La app en el emulador está compilada en **modo *debug*** (de depuración): una versión de prueba, más lenta, que permite el *hot reload* y ver los mensajes. Flutter lo marca con la cinta **DEBUG** arriba a la derecha.

| | Flutter | Android Studio |
|---|---|---|
| Ejecutar | **Run**, encima de `void main()` | ▶ (*Run*), arriba a la derecha |
| Ver un cambio | Guardar (`Ctrl + S`): *hot reload* | Volver a pulsar ▶ |
| Dónde salen los mensajes | *Debug Console* de VS Code | Ventanas **Build** (al compilar) y **Logcat** (con la app en marcha) |

---

## 6. Leer un error

**En una frase:** un error de compilación dice **en qué archivo, línea y columna** está y **qué** espera el compilador; la app no cambia hasta que se corrige.

- El editor subraya en rojo lo que no compila antes de ejecutarlo. En VS Code, la lista está en la pestaña **Problems**; en Android Studio, al poner el ratón encima.
- Al compilar, el mensaje tiene siempre la misma forma: `archivo:línea:columna` y el error.

  ```
  lib/main.dart:5:25: Error: Expected ';' after this.
  ```

  Dice: en `lib/main.dart`, línea 5, columna 25, falta un `;`.
- Se lee **el primer error**: los siguientes suelen ser consecuencia de él.
- Mientras hay un error, en el emulador sigue la última versión que compiló bien.
- Un error **de ejecución** es distinto: el código compila, pero la app falla al funcionar. En Android sale en **Logcat** como `FATAL EXCEPTION`, con la línea donde ocurrió.

---

## Dónde consultar

- **Síntesis**, *Programación multimedia y dispositivos móviles*: cap. 1, apartado 1.4 «Lenguajes de programación para dispositivos móviles» (pág. 27); cap. 2, apartado 2.7 «Estructura de un proyecto» (pág. 42), con la instalación de Android Studio y la configuración del dispositivo donde probar; cap. 3, apartado 3.4 «¡Hola mundo!, de Android» (pág. 59).
- **McGraw-Hill**, *Programación multimedia y dispositivos móviles*: unidad 1, apartado «El sistema operativo Android. Herramientas de desarrollo y gestión de dispositivos», y unidad 4, apartado «Introducción a Flutter».
