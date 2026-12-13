# PMDM · UD1 · Tecnologías y entornos de desarrollo

Lo mínimo que hace falta para las actividades de la unidad, todas en Kotlin y Compose: qué es cada herramienta, cómo es un proyecto y qué pasa, en orden, cada vez que se cambia el código ([A11 · `hola`](actividades/A11-hola.md), apartados 2 a 5); qué tecnologías hay, cómo son los dispositivos móviles y sus emuladores ([A12](actividades/A12-tecnologias-moviles.md), apartados 1, 6 y 7); el Kotlin imprescindible para Compose ([A13](actividades/A13-kotlin-imprescindible.md), apartado 8), y de qué partes está hecha una app de Android ([A14](actividades/A14-anatomia-de-una-app.md), apartados 9 a 12).

---

## 1. Nativo y multiplataforma

*Para la actividad: [A12 · Tecnologías móviles](actividades/A12-tecnologias-moviles.md), paso 5.*

**En una frase:** una app **nativa** se escribe para un sistema con sus herramientas; una **multiplataforma** se escribe una vez y funciona en varios.

- **Nativa en Android:** el lenguaje es **Kotlin** y la interfaz se escribe con **Jetpack Compose**, en funciones marcadas con `@Composable`. Da acceso directo a todo el sistema en cuanto sale y el mejor rendimiento, pero sirve solo para Android: para iOS habría que escribir otra app.
- **Multiplataforma:** con el mismo código salen apps para Android, iOS y, a veces, web y escritorio. Opciones: Flutter (de Google, en Dart), Kotlin Multiplatform (comparte la lógica en Kotlin), React Native (JavaScript) y .NET MAUI (*Multi-platform App UI*; C#). Flutter se compara con Compose en la [A28 · Flutter](../UD2-aplicaciones-e-interfaces/actividades/A28-flutter.md).
- Todas las apps del módulo son **nativas**, en Kotlin y Compose.

| | Android nativo |
|---|---|
| Lenguaje | Kotlin |
| Sistemas | Android |
| La interfaz | Funciones `@Composable`, de Jetpack Compose |
| Quién dibuja la pantalla | Android |
| Dónde se escribe en este módulo | Android Studio |

---

## 2. Las herramientas

*Para la actividad: [A11 · `hola`](actividades/A11-hola.md), paso 1.*

**En una frase:** el SDK (*Software Development Kit*) de Android compila y ejecuta las apps de Android, el emulador las prueba, y Android Studio los reúne.

| Herramienta | Qué es |
|---|---|
| **SDK de Android** (*Software Development Kit*, kit de desarrollo) | Las bibliotecas y programas para compilar apps de Android y para instalarlas en un móvil. Lo instala Android Studio |
| **Android Studio** | El entorno de desarrollo (IDE, *Integrated Development Environment*) oficial de Android. Trae el SDK, un **JDK** (*Java Development Kit*, el Java que usa Gradle) y el **Device Manager**, donde se crean los emuladores |
| **Emulador** (AVD, *Android Virtual Device*) | Un móvil Android que funciona dentro del ordenador. Se crea en el *Device Manager* eligiendo un modelo (Pixel 9) y una versión de Android |
| **Gradle** | La herramienta que **construye** la app de Android: compila el código, descarga las bibliotecas y genera el instalable (APK, *Android Package*). La usa Android Studio cada vez que se pulsa ▶ |

---

## 3. Un proyecto de Android

*Para la actividad: [A11 · `hola`](actividades/A11-hola.md), pasos 2 y 4, y todas las siguientes, que se crean con el mismo asistente.*

**En una frase:** un proyecto de Android tiene el código en Kotlin, los recursos, el manifiesto y la configuración de Gradle, cada cosa en su sitio.

En el panel *Project* de Android Studio, con la vista **Android**:

| Dónde | Qué hay |
|---|---|
| `app > kotlin+java > dam.hola` | El código: `MainActivity.kt` y la carpeta `ui.theme` con el tema (colores y letras) |
| `app > res` | Los recursos: textos (`values/strings.xml`, donde está el nombre de la app), iconos (`mipmap`) |
| `app > manifests > AndroidManifest.xml` | La identidad de la app: su nombre, su icono y su actividad principal |
| `Gradle Scripts` | La configuración: `build.gradle.kts (Module :app)` con el `applicationId` y el `minSdk`, y `libs.versions.toml` con las versiones de las bibliotecas |

- La **actividad** `MainActivity` es el punto de entrada: Android la crea al abrir la app y llama a su método `onCreate`, que con `setContent { … }` dice qué se dibuja.
- Un **composable** es una función con `@Composable` que describe un trozo de pantalla: `Greeting(name)` muestra un `Text`. `Scaffold` es la estructura de una pantalla.
- `@Preview` dibuja un composable en Android Studio, en el panel *Split* o *Design*, sin ejecutar la app.
- El **`applicationId`** (`dam.hola`) identifica la app en el móvil: no puede haber dos apps instaladas con el mismo. El **`minSdk`** es la versión de Android más antigua en la que se puede instalar, dada por su nivel de API (*Application Programming Interface*; 24 es Android 7.0).

---

## 4. El flujo de trabajo

*Para la actividad: [A11 · `hola`](actividades/A11-hola.md), pasos 3 y 5.*

**En una frase:** se escribe el código, se pulsa ▶, se compila, se instala en el emulador y se ve; y vuelta a empezar.

```
escribir el código ──► ▶ ──► compilar ──► instalar en el emulador ──► ver la pantalla
                               │
                               └─► si hay un error: se lee en la ventana Build, se corrige y se pulsa ▶ otra vez
```

- La **primera ejecución** tarda unos minutos: Gradle compila todo el proyecto de Android y descarga lo que le falta. Las siguientes, segundos.
- El cambio se ve **volviendo a pulsar ▶** (*Run*): Gradle compila lo que ha cambiado, instala la app otra vez y la abre. La app empieza de nuevo: lo que se había tocado en ella se pierde.
- La **vista previa** (`@Preview`) dibuja un composable en Android Studio sin el emulador; la vista previa y el emulador ejecutan el mismo código.
- La app en el emulador está compilada en **modo *debug*** (de depuración): una versión de prueba, más lenta, que se puede depurar.

| | Android Studio |
|---|---|
| Ejecutar | ▶ (*Run*), arriba a la derecha |
| Ver un cambio | Volver a pulsar ▶ |
| Dónde salen los mensajes al compilar | La ventana **Build**, abajo |

---

## 5. Leer un error

*Para la actividad: [A11 · `hola`](actividades/A11-hola.md), paso 6, y [A13 · Kotlin imprescindible](actividades/A13-kotlin-imprescindible.md), paso 9.*

**En una frase:** un error de compilación dice **en qué archivo, línea y columna** está y **qué** falla; la app no cambia hasta que se corrige.

- El editor marca en rojo lo que no compila antes de ejecutarlo; con el ratón encima, se lee el aviso.
- Al compilar, el mensaje sale en la ventana **Build** y tiene siempre la misma forma: `archivo:línea:columna` y el error.

  ```
  e: file:///C:/dam/pmdm/hola/app/src/main/java/dam/hola/MainActivity.kt:35:5 Unresolved reference 'Txt'.
  ```

  Dice: en `MainActivity.kt`, línea 35, columna 5, el compilador no conoce `Txt`. `Unresolved reference` es un nombre mal escrito o al que le falta su `import`.
- Se lee **el primer error**: los siguientes suelen ser consecuencia de él.
- Mientras hay un error, la app no se instala: en el emulador sigue la última versión que compiló bien.
- Un error **de ejecución** es distinto: el código compila, pero la app falla al funcionar y se cierra. Cómo se lee ese error se ve en la [UD4](../UD4-multimedia/apuntes.md), apartado 9.

---

## 6. Los dispositivos móviles

*Para la actividad: [A12 · Tecnologías móviles](actividades/A12-tecnologias-moviles.md).*

**En una frase:** un dispositivo móvil es un ordenador pequeño, con batería, pantalla táctil y sensores, y sus limitaciones condicionan cómo se programa una app.

**Características.** Lo que tiene casi cualquier móvil o tableta:

- **Pantalla táctil**, de muchos tamaños y densidades: se usa con el dedo, a menudo con una sola mano.
- **Sensores:** cámara, micrófono, GPS (*Global Positioning System*), acelerómetro, giroscopio, huella.
- **Comunicaciones:** wifi, datos móviles (4G, 5G), Bluetooth y NFC (*Near Field Communication*, el pago con el móvil).
- **Batería**, que limita todo lo demás.

**Tipos.** Móviles, tabletas, plegables, relojes, televisores y coches; todos pueden llevar Android. Android distingue un móvil de una tableta por el **ancho más pequeño** de la pantalla: a partir de 600 dp (apartado 7), es una tableta.

**Limitaciones.**

| Limitación | Qué supone para una app |
|---|---|
| **Batería** | Cada operación consume: nada de trabajo innecesario, sobre todo en segundo plano |
| **Memoria y procesador** | Menos que en un ordenador. El sistema cierra las apps en segundo plano cuando le falta memoria |
| **Pantalla** | Pequeña y de muchos tamaños: la interfaz se adapta a cada una |
| **Red** | Puede ser lenta, cara o no estar: la app avisa o funciona sin conexión |
| **Interrupciones** | Llamadas, notificaciones, girar el móvil: la app se pausa, se para o se vuelve a crear (apartado 11) |
| **Fragmentación** | Miles de modelos y muchas versiones de Android a la vez: la app dice desde qué versión funciona (apartado 12) |

**Sistemas operativos.** Hoy quedan dos:

| | Android | iOS |
|---|---|---|
| De quién es | Google, con código abierto; lo usan muchos fabricantes | Apple, solo en sus dispositivos (iPhone, iPad) |
| Base | El núcleo (*kernel*) Linux | Darwin, el núcleo de macOS |
| Lenguaje nativo | Kotlin (antes, Java), con Jetpack Compose | Swift, con SwiftUI |
| Entorno de desarrollo | Android Studio, en Windows, Linux o macOS | Xcode, solo en macOS |
| Tienda | Google Play (y otras) | App Store |

Otros sistemas desaparecieron (Symbian, BlackBerry OS, Windows Phone) o tienen poco uso fuera de su país o su marca (HarmonyOS, de Huawei).

**Nativo, multiplataforma o web.** Además de las dos formas del apartado 1, una app puede ser una **web adaptada al móvil** (PWA, *Progressive Web App*), que se instala como una app pero llega a menos partes del dispositivo.

| | Nativa | Multiplataforma | Web (PWA) |
|---|---|---|---|
| Código | Uno por sistema | Uno para todos | Uno para todos |
| Rendimiento y acceso al dispositivo | El mejor, y a todo | Muy bueno, a casi todo | Limitado |
| Ejemplos | Kotlin y Compose; Swift y SwiftUI | Kotlin Multiplatform, React Native, .NET MAUI | HTML, CSS y JavaScript |

---

## 7. Perfiles de dispositivo y emuladores

*Para la actividad: [A12 · Tecnologías móviles](actividades/A12-tecnologias-moviles.md).*

**En una frase:** un dispositivo se describe por su pantalla (resolución y densidad), su versión de Android y su memoria, y un emulador (AVD) es un perfil de esos con una versión de Android dentro.

- **Resolución:** los píxeles (px) de la pantalla, de ancho por alto: 1080 × 2424 en un Pixel 9.
- **Densidad:** los píxeles por pulgada, en **dpi** (*dots per inch*). Android las agrupa: mdpi (160), hdpi (240), xhdpi (320), xxhdpi (480) y xxxhdpi (640).
- **dp** (*density-independent pixel*): la medida de Compose para los tamaños. Un dp mide lo mismo a la vista en cualquier pantalla: `dp = px × 160 / dpi`. Para los textos se usa **sp**, que además crece con el tamaño de letra elegido en los ajustes del móvil.
- **Ancho más pequeño** (*smallest width*): el lado corto de la pantalla, en dp. No cambia al girar el móvil, y por eso es lo que se usa para decidir si es un móvil o una tableta (600 dp o más).
- **Orientación:** vertical u horizontal. Al girar, el ancho y el alto se intercambian.

Un **AVD** (*Android Virtual Device*) se crea en el *Device Manager* de Android Studio con tres partes:

| Parte | Qué decide | Ejemplo |
|---|---|---|
| **Perfil de hardware** | El tamaño, la resolución y la densidad de la pantalla | Pixel 9, Small Phone, Pixel Tablet |
| **Imagen del sistema** | La versión de Android, por su nivel de API (apartado 12) | API 37 (Android 17), API 30 (Android 11) |
| **Ajustes** (*Additional settings*) | La memoria RAM, el almacenamiento, la cámara, la red | RAM de 2048 MB |

Los perfiles que se usan en el módulo:

| Perfil | Resolución | Densidad | Ancho más pequeño | Tipo |
|---|---|---|---|---|
| Small Phone | 720 × 1280 px | 320 dpi (xhdpi) | 720 × 160 / 320 = 360 dp | Móvil |
| Pixel 9 | 1080 × 2424 px | 420 dpi | 1080 × 160 / 420 = 411 dp | Móvil |
| Pixel Tablet | 2560 × 1600 px | 320 dpi (xhdpi) | 1600 × 160 / 320 = 800 dp | Tableta |

Una app lee estos datos al ejecutarse: en Compose, `LocalConfiguration.current` da la pantalla en dp y su densidad, y `Build.VERSION.SDK_INT`, el nivel de API.

---

## 8. Kotlin imprescindible

*Para la actividad: [A13 · Kotlin imprescindible](actividades/A13-kotlin-imprescindible.md).*

**En una frase:** para escribir pantallas con Compose bastan los valores y las variables, los tipos con y sin `null`, las funciones, las `data class`, las listas con lambdas y `when`.

| Pieza | Ejemplo | Qué hace |
|---|---|---|
| `val` | `val nombre: String = "Ada"` | Un valor que no cambia. Si se le asigna otro, no compila: `Val cannot be reassigned` |
| `var` | `var edad: Int = 36` y después `edad = 37` | Una variable, que sí cambia |
| Tipo | `: String`, `: Int`, `: Boolean`, `: Double` | Va después del nombre. Si se omite, Kotlin lo deduce del valor (`val nombre = "Ada"` es `String`) |
| Plantilla de texto | `"$nombre tiene $edad años"`, `"${libro.titulo}"` | Mete un valor dentro de un texto; con llaves, si es una expresión |
| Tipo que admite `null` | `val apodo: String? = null` | Con `?`, el valor puede ser `null`; sin `?`, nunca |
| Llamada segura `?.` | `apodo?.length` | Si `apodo` es `null`, da `null` en lugar de fallar |
| Elvis `?:` | `apodo ?: "sin apodo"` | El valor de la izquierda o, si es `null`, el de la derecha |
| Función | `fun saludo(nombre: String, signo: String = "!"): String { … }` | Parámetros con su tipo, un valor por defecto y el tipo que devuelve |
| Función de una línea | `fun doble(n: Int): Int = n * 2` | Con `=`, devuelve esa expresión |
| `data class` | `data class Libro(val titulo: String, val paginas: Int)` | Una clase para guardar datos. Trae `toString` (`Libro(titulo=…, paginas=…)`), `==` (compara los datos) y `copy` (una copia con algún dato cambiado) |
| Lista | `listOf(a, b, c)`, de tipo `List<Libro>` | Una lista que no cambia |
| Lambda | `{ it.paginas > 100 }` | Una función sin nombre, entre llaves. Con un solo parámetro, se llama `it` |
| `filter` | `libros.filter { it.paginas > 100 }` | Una lista nueva con los que cumplen la condición |
| `map` | `libros.map { it.titulo }` | Una lista nueva con cada elemento transformado |
| `forEach` | `libros.forEach { total += it.paginas }` | Hace algo con cada elemento; no devuelve nada |
| `joinToString` | `libros.joinToString { it.titulo }` | Un texto con todos los elementos, separados por `, ` |
| `when` | `when { paginas < 100 -> "corto" … else -> "largo" }` | Elige el primer caso que se cumple. Con un valor entre paréntesis, `when (nota) { 5 -> … }`, compara con cada caso |

Lo mismo aparece en cada pantalla de Compose: un composable es una **función** con parámetros; `onClick = { … }` es una **lambda**; los datos de una pantalla se guardan en una **`data class`**, y una lista de elementos se dibuja recorriéndola.

---

## 9. El manifiesto y los permisos

*Para la actividad: [A14 · Anatomía de una app](actividades/A14-anatomia-de-una-app.md).*

**En una frase:** `AndroidManifest.xml` le dice a Android qué es la app: su nombre y su icono, sus componentes y los permisos que necesita.

```xml
<manifest …>
    <uses-permission android:name="android.permission.VIBRATE" />
    <application android:label="@string/app_name" android:icon="@mipmap/ic_launcher" …>
        <activity android:name=".MainActivity" android:exported="true" …>
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
    </application>
</manifest>
```

| Etiqueta | Qué dice |
|---|---|
| `<uses-permission>` | Un permiso que la app necesita. Sin él, Android no la deja usar esa parte del dispositivo |
| `<application>` | La app: su nombre bajo el icono (`android:label`), su icono y su tema |
| `<activity>` | Una actividad, un **componente** de la app. `android:name=".MainActivity"` es su clase |
| `<intent-filter>` con `MAIN` y `LAUNCHER` | Esta actividad es la que se abre al tocar el icono |

- Los **componentes** de una app son cuatro: **actividades** (pantallas), **servicios** (trabajo en segundo plano), **receptores** de avisos del sistema y **proveedores de contenido** (datos para otras apps). Todos se declaran en el manifiesto. Con Compose, una app sencilla tiene una sola actividad.
- Hay permisos **normales**, que Android concede al instalar la app (vibrar, Internet), y **peligrosos**, que además se piden a la persona con la app en marcha (cámara, ubicación, micrófono). Estos últimos llegan en la UD3.

---

## 10. Los recursos

*Para la actividad: [A14 · Anatomía de una app](actividades/A14-anatomia-de-una-app.md).*

**En una frase:** los textos, las imágenes y los colores van fuera del código, en `res`, y el código los usa por su nombre a través de la clase `R`.

| Carpeta | Qué hay | Cómo se usa en Compose |
|---|---|---|
| `res/values/strings.xml` | Los textos: `<string name="titulo">Torre de Hércules</string>` | `stringResource(R.string.titulo)` |
| `res/drawable` | Las imágenes: dibujos vectoriales (`.xml`) o mapas de bits (`.png`, `.webp`) | `painterResource(R.drawable.faro)` |
| `res/mipmap-…` | El icono de la app, a varias densidades | En el manifiesto: `@mipmap/ic_launcher` |
| `res/values/colors.xml`, `themes.xml` | Colores y tema de la ventana | En el manifiesto: `@style/…` |

- Al compilar, Gradle genera la clase **`R`**, con un número para cada recurso: `R.string.titulo`, `R.drawable.faro`. Si el nombre está mal escrito, no compila (`Unresolved reference`).
- Desde el manifiesto y otros XML, los recursos se nombran con `@`: `@string/app_name`.
- Tenerlos fuera del código permite **recursos alternativos**: carpetas con sufijo que Android elige solo según el dispositivo, como `values-gl` (textos en gallego) o `drawable-xxhdpi` (imágenes para esa densidad).
- Los nombres de los recursos van en minúsculas, con `_` y sin tildes: `ciclo_de_vida`.

---

## 11. El ciclo de vida de una actividad

*Para la actividad: [A14 · Anatomía de una app](actividades/A14-anatomia-de-una-app.md).*

**En una frase:** Android crea, muestra, pausa, para y destruye las actividades según lo que hace la persona, y avisa a la actividad en cada paso llamando a uno de sus métodos.

```
            onCreate ──► onStart ──► onResume ──► [ la app en primer plano ]
                                                          │
                                                  otra app delante
                                                          ▼
 onDestroy ◄── (si se cierra o se gira) ◄── onStop ◄── onPause
                                              │
                                     se vuelve a la app
                                              ▼
                                   onRestart ──► onStart ──► onResume
```

| Método | Cuándo lo llama Android |
|---|---|
| `onCreate` | Al crear la actividad. Aquí va `setContent { … }` |
| `onStart` | Cuando la actividad va a verse |
| `onResume` | Cuando ya se ve y responde al dedo |
| `onPause` | Cuando deja de estar delante (otra app, la pantalla de inicio) |
| `onStop` | Cuando ya no se ve |
| `onRestart` | Al volver a una actividad parada, antes de `onStart` |
| `onDestroy` | Antes de destruirla |

| Lo que hace la persona | Lo que llama Android |
|---|---|
| Abrir la app | `onCreate`, `onStart`, `onResume` |
| Ir a la pantalla de inicio | `onPause`, `onStop` |
| Volver a la app | `onRestart`, `onStart`, `onResume` |
| Girar el móvil | `onPause`, `onStop`, `onDestroy` y, en una actividad nueva, `onCreate`, `onStart`, `onResume` |

- Cada método empieza llamando al de la clase madre: `super.onStart()`.
- **Al girar el móvil**, la actividad se destruye y se crea otra: lo que se guardaba dentro de la actividad se pierde. Cómo conservar el estado se ve en la UD2.

---

## 12. Los niveles de API

*Para la actividad: [A14 · Anatomía de una app](actividades/A14-anatomia-de-una-app.md).*

**En una frase:** cada versión de Android tiene un número, su nivel de API, y la app dice en `app/build.gradle.kts` desde cuál funciona, para cuál está pensada y con cuál se compila.

| Versión de Android | Nivel de API |
|---|---|
| 7.0 | 24 |
| 8.0 | 26 |
| 11 | 30 |
| 15 | 35 |
| 16 | 36 |
| 17 | 37 |

| En `defaultConfig` o `android` | Qué dice |
|---|---|
| `minSdk = 24` | La versión más antigua en la que se puede **instalar** la app. En un dispositivo con una API menor, no se instala |
| `targetSdk = 37` | La versión para la que está **pensada y probada**: Android le aplica los comportamientos de esa versión |
| `compileSdk` (`release(37)`) | La versión de las bibliotecas de Android con la que se **compila**: qué clases y funciones se pueden escribir |

- Cuanto más bajo es el `minSdk`, en más dispositivos funciona la app, pero menos funciones nuevas puede usar sin comprobar la versión.
- Si el código usa algo que no existe en el `minSdk`, Android Studio lo marca en rojo: `Call requires API level 26 (current min is 24)`.
- Con `Build.VERSION.SDK_INT`, la app sabe en qué nivel de API se está ejecutando.

---

## Dónde consultar

- **Síntesis**, *Programación multimedia y dispositivos móviles*: cap. 1, apartado 1.4 «Lenguajes de programación para dispositivos móviles» (pág. 27); cap. 2, apartado 2.7 «Estructura de un proyecto» (pág. 42), con la instalación de Android Studio y la configuración del dispositivo donde probar; cap. 3, apartado 3.4 «¡Hola mundo!, de Android» (pág. 59).
- **McGraw-Hill**, *Programación multimedia y dispositivos móviles*: unidad 1, apartado «El sistema operativo Android. Herramientas de desarrollo y gestión de dispositivos».
- Para los apartados 6 a 12: **Síntesis**, cap. 1 «Tecnologías móviles» (dispositivos, limitaciones y sistemas operativos), cap. 2 «Introducción a Android» (manifiesto, recursos, la clase R y permisos) y cap. 3 «Las actividades en Android» (ciclo de vida); **McGraw-Hill**, unidad 1, apartados «Dispositivos móviles. Hardware y tecnologías de desarrollo», «Estructura y componentes de una aplicación Android», «El lenguaje Kotlin» y «Actividades, ciclo de vida y depuración». Los libros usan vistas XML; el código de los apuntes es el de Compose.
