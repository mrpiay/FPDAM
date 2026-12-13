# PMDM · A11 · `hola`

**Para descargar:** el [proyecto terminado](A11-hola.zip), con la carpeta `hola`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`hola`** es la app más pequeña posible: una pantalla con un texto, hecha en Kotlin con Jetpack Compose en Android Studio.

El código no es lo importante. Lo importante es el **flujo habitual de trabajo**, el mismo en todas las actividades del módulo: crear el proyecto, ejecutarlo en el emulador, saber dónde está cada cosa, cambiar el código y ver el cambio y, cuando algo está mal escrito, leer el error.

![hola en el emulador: «Hola, Android» arriba a la izquierda](../img/hola-android.png)

Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Cada vez que se trabaja en una app pasa esto, en este orden:

1. **Se crea el proyecto**, una sola vez: el asistente de Android Studio genera todas las carpetas y una app de ejemplo que ya funciona.
2. **Se ejecuta** con ▶: Gradle compila el código, la app se instala en el emulador y se abre. La primera vez tarda unos minutos; las siguientes, segundos.
3. **Se cambia el código** y se pulsa ▶ otra vez: se compila lo que ha cambiado, se instala y se abre.
4. **Si el código tiene un error**, no compila: la ventana **Build** dice en qué archivo, línea y columna está y qué falla. En el emulador sigue la versión anterior hasta que se corrige.

```
escribir el código ──► ▶ ──► compilar ──► instalar en el emulador ──► ver la pantalla
                               │
                               └─► si hay un error: se lee en la ventana Build, se corrige y se pulsa ▶ otra vez
```

Los «Comprueba que…» de cada paso comprueban este flujo: lo que se ve en el emulador y lo que sale en Android Studio.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Android Studio y el emulador

**Qué se consigue.** Android Studio instalado, con el SDK de Android y un emulador Pixel 9 que arranca.

**Lo que hay que saber.**

- Android Studio es el entorno de desarrollo oficial de Android. Instala el **SDK de Android** (*Software Development Kit*), que compila e instala las apps, y el **emulador**, un móvil que funciona dentro del ordenador ([apartado 2](../apuntes.md#2-las-herramientas)).
- Gradle falla con rutas largas o con ñ, tildes o espacios: los proyectos van en `C:\dam\pmdm`.
- El emulador es un **AVD** (*Android Virtual Device*): un modelo de móvil con una versión de Android. En la [A12](A12-tecnologias-moviles.md) se crean otros, con perfiles distintos.

**Qué hay que hacer.**

1. Descarga Android Studio de [developer.android.com/studio](https://developer.android.com/studio) e instálalo con las opciones que trae.
2. Al abrirlo por primera vez, en el asistente elige **Standard**, acepta las licencias y pulsa **Finish**. Descarga el SDK de Android, y tarda unos minutos.
3. En PowerShell, crea la carpeta de los proyectos:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\pmdm
   ```

4. En la pantalla de bienvenida de Android Studio, menú **⋮** → **Virtual Device Manager** → **+** → **Create Virtual Device** → **Pixel 9** → **Next**. En la lista de imágenes del sistema, elige la versión de Android más reciente (si tiene el icono de descarga, púlsalo y espera) → **Finish**.
5. Pulsa ▶ junto al **Pixel 9**.

**Comprueba que…** el Pixel 9 arranca en una ventana y muestra la pantalla de inicio de Android.

**Si falla…** Si el emulador avisa de que la aceleración por hardware no está disponible, la virtualización está desactivada en la BIOS (*Basic Input/Output System*) del ordenador: hay que activarla (*Intel VT-x* o *AMD-V*) y reiniciar.

---

## Paso 2 · Crear `hola`

**Qué se consigue.** El proyecto `hola`, creado con el asistente de Android Studio.

**Lo que hay que saber.**

- La plantilla **Empty Activity** (la del logo de Compose) crea una app con Kotlin y Compose que ya funciona: una actividad, `MainActivity`, que dibuja un texto ([apartado 3](../apuntes.md#3-un-proyecto-de-android)).
- El **Name** es el nombre que se ve debajo del icono, y de él sale el nombre del tema: `HolaTheme`.
- El **Package name** es el identificador de la app (`dam.hola`), y también la carpeta del código y la primera línea de cada archivo de Kotlin.
- Al abrir un proyecto, Android Studio lo prepara con Gradle (*Gradle sync*). La primera vez descarga bibliotecas y tarda unos minutos.

**Qué hay que hacer.**

1. En la pantalla de bienvenida, **New Project**.
2. A la izquierda, **Phone and Tablet**; en el centro, **Empty Activity**. **Next**.
3. Rellena así:

   | Campo | Valor |
   |---|---|
   | Name | `hola` |
   | Package name | `dam.hola` |
   | Save location | `C:\dam\pmdm\hola` |
   | Minimum SDK | **API 24 («Nougat»; Android 7.0)** (API, *Application Programming Interface*) |
   | Build configuration language | **Kotlin DSL (build.gradle.kts)** (DSL, *Domain-Specific Language*) |

4. **Finish**, y espera a que termine el *Gradle sync* (la barra de abajo).

**Comprueba que…** la barra de abajo ya no muestra ninguna tarea en marcha, en el panel *Project* (a la izquierda) está la carpeta `app` y en el editor está abierto `MainActivity.kt`, sin nada subrayado en rojo.

**Si falla…** Si el *Gradle sync* da un error de `jlink` o del JDK (*Java Development Kit*): *File > Settings > Build, Execution, Deployment > Build Tools > Gradle* → **Gradle JDK**: el de Android Studio (`jbr`), y *File > Sync Project with Gradle Files*.

---

## Paso 3 · Ejecutar en el emulador

**Qué se consigue.** `hola` funcionando en el Pixel 9.

**Lo que hay que saber.**

- Ejecutar es compilar, instalar y abrir, en ese orden ([apartado 4](../apuntes.md#4-el-flujo-de-trabajo)). Lo hace Gradle, la herramienta que construye la app.
- La app se instala en **modo *debug***: una versión de prueba, que Android Studio puede volver a instalar cada vez.
- La ventana **Run**, abajo, muestra la instalación; la ventana **Build**, la compilación.

**Qué hay que hacer.**

1. Arriba a la derecha, en la lista de dispositivos, elige el **Pixel 9**.
2. Pulsa ▶ (*Run 'app'*).

**Comprueba que…** en el emulador se abre una app que dice **Hello Android!** arriba a la izquierda, y que en la lista de apps del móvil (desliza hacia arriba desde abajo) está **hola**.

**Si falla…** Si tarda mucho, es la primera compilación: espera. Si sale «Can't find service: package», el emulador no había terminado de arrancar: espera a la pantalla de inicio y pulsa ▶ otra vez.

---

## Paso 4 · La estructura del proyecto

**Qué se consigue.** Saber dónde está cada parte del proyecto: el código, el nombre de la app, el manifiesto y la configuración de Gradle.

**Lo que hay que saber.**

- La vista **Android** del panel *Project* agrupa los archivos por lo que son, no por sus carpetas reales ([apartado 3](../apuntes.md#3-un-proyecto-de-android)).
- El código está en `app > kotlin+java > dam.hola`; los recursos, en `app > res`; la identidad de la app, en `app > manifests > AndroidManifest.xml`; la configuración, en *Gradle Scripts*.
- El manifiesto no lleva el nombre de la app escrito: lo toma de `res/values/strings.xml` con `@string/app_name`. En la [A14](A14-anatomia-de-una-app.md) se ve cada parte por dentro.

**Qué hay que hacer.**

1. Arriba del panel *Project*, comprueba que está elegida la vista **Android**.
2. Abre, uno a uno, los archivos de la tabla y busca en cada uno lo que dice la última columna.

| Dónde, en la vista Android | Archivo | Qué buscar |
|---|---|---|
| `app > kotlin+java > dam.hola` | `MainActivity.kt` | `class MainActivity` y la función `Greeting` |
| `app > kotlin+java > dam.hola.ui.theme` | `Theme.kt` | `fun HolaTheme`, el tema de la app |
| `app > res > values` | `strings.xml` | `<string name="app_name">hola</string>` |
| `app > manifests` | `AndroidManifest.xml` | `android:label="@string/app_name"` y `android:name=".MainActivity"` |
| `Gradle Scripts` | `build.gradle.kts (Module :app)` | `applicationId = "dam.hola"` y `minSdk = 24` |

**Comprueba que…** has encontrado las cinco cosas de la tabla, y que el nombre de la app (`hola`) está escrito en `strings.xml` y no en el manifiesto.

---

## Paso 5 · Cambiar el texto y volver a ejecutar

**Qué se consigue.** Que `hola` diga «Hola, Android», y ver cómo llega un cambio al emulador.

**Lo que hay que saber.**

- `Greeting` es un **composable**: una función con `@Composable` que recibe un nombre y muestra un `Text` ([apartado 3](../apuntes.md#3-un-proyecto-de-android)).
- `onCreate` la llama con `name = "Android"`, y `"Hello $name!"` mete el valor de `name` en el texto.
- El cambio se ve **volviendo a ejecutar**: ▶ compila lo que ha cambiado, instala la app otra vez y la abre ([apartado 4](../apuntes.md#4-el-flujo-de-trabajo)).
- `@Preview` dibuja `Greeting` dentro de Android Studio, en la vista *Split*, sin el emulador.
- Arriba del archivo están los `import` que puso el asistente. No se escriben a mano: cuando un nombre sale en rojo porque falta su `import`, el editor lo añade al poner el cursor encima y pulsar `Alt + Intro`.

**Qué hay que hacer.**

1. En `MainActivity.kt`, dentro de `Greeting`, cambia `text = "Hello $name!",` por `text = "Hola, $name",`. El archivo queda como el del desplegable (sin los `import`, que no cambian).
2. Pulsa ▶ otra vez.

<details>
<summary><code>app/src/main/java/dam/hola/MainActivity.kt</code></summary>

```kotlin
package dam.hola

// (los import que puso el asistente)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            HolaTheme {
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
    HolaTheme {
        Greeting("Android")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `class MainActivity : ComponentActivity()` | La actividad: Android la crea al abrir la app |
| `onCreate` → `setContent { … }` | Al crearse, dice qué se dibuja: el tema, la pantalla y el saludo |
| `HolaTheme { … }` | El tema (colores y letras) que creó el asistente, en `ui.theme` |
| `Scaffold(…) { innerPadding -> … }` | La estructura de la pantalla. `innerPadding` es el margen para no quedar debajo de la barra de estado |
| `fun Greeting(name: String, …)` | El composable del saludo: un `Text` con el nombre que recibe |
| `@Preview fun GreetingPreview()` | La vista previa de Android Studio |

**Comprueba que…** tras unos segundos, el emulador muestra **Hola, Android** arriba a la izquierda, como en la imagen de la introducción, y en la ventana **Run**, abajo, sale la instalación (`Launching 'app' on Pixel 9`).

---

## Paso 6 · Provocar un error y leerlo

**Qué se consigue.** Saber dónde sale un error de compilación en Android Studio y cómo se lee.

**Lo que hay que saber.**

- Un error de compilación dice el **archivo**, la **línea**, la **columna** y **qué falla** ([apartado 5](../apuntes.md#5-leer-un-error)).
- El editor lo marca antes de compilar: el nombre sale en rojo y, con el ratón encima, se lee el aviso.
- `Unresolved reference` significa que el compilador no conoce ese nombre: está mal escrito o falta su `import`.
- Mientras hay un error, la app no se instala: en el emulador sigue la última versión que compiló.

**Qué hay que hacer.**

1. En `Greeting`, cambia `Text(` por `Txt(`.
2. Pon el ratón encima de `Txt`, que sale en rojo, y lee el aviso.
3. Pulsa ▶ y mira la ventana **Build**, abajo.
4. Vuelve a escribir `Text(` y pulsa ▶.

**Comprueba que…**

- en la ventana **Build** sale `e: file:///C:/dam/pmdm/hola/app/src/main/java/dam/hola/MainActivity.kt:35:5 Unresolved reference 'Txt'.`: archivo `MainActivity.kt`, línea 35, columna 5;
- la app no se instala: el emulador sigue mostrando **Hola, Android**;
- al corregirlo y pulsar ▶, la compilación termina bien (`BUILD SUCCESSFUL` en la ventana **Build**) y la app se abre otra vez.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| El emulador no arranca y habla de aceleración o de virtualización | Activa la virtualización en la BIOS del ordenador y reinicia (paso 1) |
| La primera ejecución no parece avanzar | Es la primera compilación de Gradle: tarda varios minutos. En la barra de abajo se ve la tarea en marcha |
| Error de `jlink` o del JDK en el *Gradle sync* | El **Gradle JDK** tiene que ser el de Android Studio (`jbr`) (paso 2) |
| Muchas cosas en rojo nada más crear el proyecto | El *Gradle sync* no ha terminado: espera, o *File > Sync Project with Gradle Files* |
| Al pulsar ▶ sale «Can't find service: package» | El emulador no ha terminado de arrancar: espera a la pantalla de inicio y pulsa ▶ otra vez (paso 3) |
| No se ve `kotlin+java` ni `manifests` en el panel *Project* | La vista no es **Android**: cámbiala arriba del panel (paso 4) |
| `Unresolved reference 'HolaTheme'` al pegar el código | El proyecto no se llamó `hola` en el asistente: deja el nombre del tema que hay en tu `ui.theme/Theme.kt` |
| Un nombre sale en rojo con `Unresolved reference` y está bien escrito | Falta su `import`: cursor encima y `Alt + Intro` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| El Pixel 9 arranca y muestra la pantalla de inicio (paso 1) |  |
| `hola` está creado con el asistente, sin nada en rojo (paso 2) |  |
| `hola` muestra **Hello Android!** en el emulador, y bajo el icono pone **hola** (paso 3) |  |
| Se localizan `MainActivity.kt`, `Theme.kt`, `strings.xml`, `AndroidManifest.xml` y `build.gradle.kts (Module :app)` (paso 4) |  |
| Tras cambiar el texto y pulsar ▶, muestra **Hola, Android** (paso 5) |  |
| Con `Txt(`, la ventana **Build** dice `MainActivity.kt:35:5 Unresolved reference 'Txt'.` (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el código. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Haz que `hola` diga **Hola, Kotlin**, cambiando **un solo argumento**, sin tocar la función `Greeting`.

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

Tres ejercicios cortos sobre el flujo de trabajo, sobre el proyecto terminado. Primero se hacen sin mirar; la respuesta está en el desplegable.

### 1. El nombre bajo el icono

Cambia el nombre que sale debajo del icono de la app por **Hola mundo**, sin tocar ni el código de Kotlin ni el manifiesto. Pulsa ▶ y mira la lista de apps del emulador.

<details>
<summary>Respuesta</summary>

En `res/values/strings.xml`, la línea queda `<string name="app_name">Hola mundo</string>`. El manifiesto dice `android:label="@string/app_name"`: no lleva el nombre, sino una referencia al recurso, así que al cambiar el recurso cambia el nombre bajo el icono.

</details>

### 2. Dos saludos

En `onCreate`, justo debajo de la llamada a `Greeting`, añade otra igual con `name = "Compose"`. Pulsa ▶. ¿Qué se ve?

<details>
<summary>Respuesta</summary>

Los dos textos salen **uno encima del otro**, en el mismo sitio, y no se leen. `Scaffold` no coloca a sus hijos: los pone todos en la misma esquina. Para ponerlos uno debajo de otro hace falta una `Column`, que se ve en la UD2. Después, quita la segunda llamada.

</details>

### 3. Sin `@Composable`

Borra la línea `@Composable` que hay encima de `fun Greeting` y pon el ratón encima de `Text`, que sale en rojo. ¿Qué dice el aviso?

<details>
<summary>Respuesta</summary>

Dice `@Composable invocations can only happen from the context of a @Composable function`: `Text` es un composable, y un composable solo se puede llamar desde otro composable. `@Composable` es lo que convierte `Greeting` en un trozo de pantalla. Vuelve a escribir la línea.

</details>

---

## Para ampliar

- **Live Edit**, en Android Studio, aplica algunos cambios de los composables en el emulador sin pulsar ▶.
- **Dónde consultar:** los [apuntes de la UD1](../apuntes.md), con las referencias a los libros al final.
