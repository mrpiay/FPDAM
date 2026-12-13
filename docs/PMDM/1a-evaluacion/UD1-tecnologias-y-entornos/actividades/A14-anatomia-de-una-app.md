# PMDM · A14 · Anatomía de una app: `faro`

**Para descargar:** el [proyecto `faro`](A14-anatomia-de-una-app.zip), una app ya hecha, con la carpeta `faro`. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`faro`** es una app pequeña **hecha por otra persona**: la ficha de la Torre de Hércules, con una imagen, un título, una descripción y un botón **Señal** que hace vibrar el móvil. Debajo, la app va apuntando cada momento de su **ciclo de vida**: `onCreate`, `onStart`, `onResume`…

En esta actividad no se escribe una app: se **analiza** una que ya existe, como cuando se llega a un proyecto empezado, y después se **modifica**. Se recorren sus partes una a una: el **manifiesto** (sus componentes y sus permisos), los **recursos** (textos e imágenes), la **actividad** y su ciclo de vida, y los **niveles de API** de su configuración. En cada parte se cambia algo para ver qué pasa.

Se da por hecho el flujo de trabajo de [`hola`](A11-hola.md) y el Kotlin de [`kotlin-basico`](A13-kotlin-imprescindible.md). Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al tocar el icono de `faro` pasa esto, en este orden:

1. **Android lee el manifiesto:** busca la actividad con `MAIN` y `LAUNCHER`, que es `MainActivity`, y comprueba los permisos que la app declaró al instalarse.
2. **Android crea la actividad** y llama a `onCreate`. La app apunta `onCreate` y, con `setContent`, dice qué se dibuja.
3. **La pantalla se dibuja con los recursos:** la imagen sale de `res/drawable`, y los textos, de `res/values/strings.xml`.
4. **Android llama a `onStart` y a `onResume`:** la app ya se ve y responde al dedo. Cada llamada se apunta en la lista, y la lista se ve en la pantalla.

```
icono ──► manifiesto: MainActivity ──► onCreate: setContent ──► recursos: imagen y textos ──► onStart ──► onResume
```

Al abrir la app, la lista de la pantalla dice, en este orden:

```
1. onCreate
2. onStart
3. onResume
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Abrir `faro` y localizar sus partes

**Qué se consigue.** `faro` funcionando en el emulador, y un mapa de sus archivos: qué hay en cada uno y qué clases usa.

**Lo que hay que saber.**

- Ante una app ajena, primero se localiza cada pieza: qué archivo dibuja la pantalla, dónde están los textos y qué dice la configuración ([apartado 3](../apuntes.md#3-un-proyecto-de-android)).
- El código está repartido en dos archivos: `MainActivity.kt`, la actividad, y `PantallaFaro.kt`, la pantalla, escrita de arriba abajo: `PantallaFaro` llama a tres piezas con nombre, `Ficha`, `BotonSenal` y `CicloDeVida`.

**Qué hay que hacer.**

1. Descomprime el zip en `C:\dam\pmdm`, de forma que quede `C:\dam\pmdm\faro`.
2. En Android Studio, *File > Open* → `C:\dam\pmdm\faro` → **OK** → **Trust Project**, y espera a que termine el *Gradle sync*.
3. Elige el **Pixel 9** y pulsa ▶.
4. Abre cada archivo de la tabla, en la vista **Android** del panel *Project*, y localiza lo que dice.

| Archivo | Qué es | Qué buscar |
|---|---|---|
| `manifests > AndroidManifest.xml` | La identidad de la app | `<uses-permission>`, `<application>` y `<activity>` |
| `kotlin+java > dam.faro > MainActivity.kt` | La actividad | `class MainActivity : ComponentActivity()`, y los métodos `onCreate`, `onStart`… |
| `kotlin+java > dam.faro > PantallaFaro.kt` | La pantalla | `PantallaFaro`, `Ficha`, `BotonSenal`, `CicloDeVida` y la función `vibrar` |
| `res > drawable > faro.xml` | La imagen, un dibujo vectorial | Las formas (`path`) de la luz, la torre y el suelo |
| `res > values > strings.xml` | Los textos | `titulo`, `descripcion`, `senal` y `ciclo_de_vida` |
| `Gradle Scripts > build.gradle.kts (Module :app)` | La configuración | `minSdk`, `targetSdk` y `compileSdk` |

<details>
<summary><code>PantallaFaro.kt</code>, sin los <code>import</code></summary>

```kotlin
// La pantalla: la ficha del faro, el botón de la señal y el ciclo de vida
@Composable
fun PantallaFaro(eventos: List<String>, modifier: Modifier = Modifier) {
    Column(modifier = modifier.padding(16.dp).verticalScroll(rememberScrollState())) {
        Ficha()
        BotonSenal()
        CicloDeVida(eventos)
    }
}

// La ficha: la imagen, el título y la descripción, sacados de los recursos
@Composable
fun Ficha() {
    Image(
        painter = painterResource(R.drawable.faro),
        contentDescription = stringResource(R.string.titulo),
        modifier = Modifier.size(120.dp)
    )
    Text(text = stringResource(R.string.titulo), style = MaterialTheme.typography.headlineMedium)
    Text(text = stringResource(R.string.descripcion))
}

// El botón que hace vibrar el móvil
@Composable
fun BotonSenal() {
    val context = LocalContext.current
    Button(onClick = { vibrar(context) }) {
        Text(text = stringResource(R.string.senal))
    }
}

// Los momentos del ciclo de vida, numerados
@Composable
fun CicloDeVida(eventos: List<String>) {
    Text(text = stringResource(R.string.ciclo_de_vida), style = MaterialTheme.typography.titleMedium)
    eventos.forEachIndexed { i, evento ->
        Text(text = "${i + 1}. $evento")
    }
}

// Hace vibrar el móvil 300 milisegundos. Necesita el permiso VIBRATE y la API 26
fun vibrar(context: Context) {
    val vibrador = context.getSystemService(Vibrator::class.java)
    vibrador.vibrate(VibrationEffect.createOneShot(300, VibrationEffect.DEFAULT_AMPLITUDE))
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Column(… .verticalScroll(rememberScrollState()))` | Las piezas, una debajo de otra; si no caben, la pantalla se desplaza con el dedo |
| `Image(painter = painterResource(R.drawable.faro), …)` | La imagen de `res/drawable/faro.xml` |
| `stringResource(R.string.titulo)` | El texto `titulo` de `strings.xml` |
| `Button(onClick = { vibrar(context) })` | Al pulsar el botón, llama a `vibrar` |
| `eventos.forEachIndexed { i, evento -> … }` | Un `Text` por cada momento del ciclo de vida, con su número |
| `context.getSystemService(Vibrator::class.java)` | Pide a Android el servicio que controla la vibración |

**Comprueba que…** en el emulador se ve la imagen del faro, **Torre de Hércules**, la descripción, el botón **Señal** y, debajo de **Ciclo de vida**, `1. onCreate`, `2. onStart` y `3. onResume`; y que has localizado las seis cosas de la tabla.

**Si falla…** Si Android Studio no reconoce el proyecto, se abrió la carpeta de dentro o la de fuera: tiene que ser la que contiene `settings.gradle.kts`.

---

## Paso 2 · El manifiesto: componentes y permisos

**Qué se consigue.** Saber qué dice el manifiesto de `faro` y para qué sirve su permiso, quitándolo y viendo qué pasa.

**Lo que hay que saber.**

- El manifiesto declara los **componentes** de la app (aquí, una sola actividad) y los **permisos** que necesita ([apartado 9](../apuntes.md#9-el-manifiesto-y-los-permisos)).
- `<intent-filter>` con `MAIN` y `LAUNCHER` marca la actividad que se abre al tocar el icono.
- `VIBRATE` es un permiso **normal**: Android lo concede al instalar la app, sin preguntar. Sin él, Android no deja vibrar: al llamar a `vibrate` lanza un error de seguridad (`SecurityException`) y la app se cierra.
- Android Studio revisa el código con **Lint**, que avisa en rojo cuando el código usa algo que necesita un permiso que el manifiesto no declara.

**Qué hay que hacer.**

1. Abre `AndroidManifest.xml` y localiza las piezas de la tabla.

| Pieza | Qué dice |
|---|---|
| `<uses-permission android:name="android.permission.VIBRATE" />` | La app necesita hacer vibrar el móvil |
| `<application android:label="@string/app_name" …>` | La app, con su nombre bajo el icono, que sale de `strings.xml` |
| `<activity android:name=".MainActivity" android:exported="true" …>` | Su única actividad. `exported="true"` deja que la abra el sistema, desde el icono |
| `<action android:name="android.intent.action.MAIN" />` y `<category android:name="android.intent.category.LAUNCHER" />` | Es la actividad que se abre al tocar el icono |

2. Pulsa **Señal** en el emulador.
3. En el manifiesto, borra la línea `<uses-permission … VIBRATE" />`. Abre `PantallaFaro.kt` y pon el ratón encima de `vibrador.vibrate`, que sale en rojo.
4. Vuelve a escribir la línea del permiso en el manifiesto.

**Comprueba que…**

- al pulsar **Señal** con el permiso, la app sigue abierta (en el emulador no se nota la vibración; en un móvil de verdad, vibra);
- sin el permiso, el aviso sobre `vibrador.vibrate` dice `Missing permissions required by Vibrator.vibrate: android.permission.VIBRATE`;
- al volver a escribir el permiso, desaparece el rojo.

---

## Paso 3 · Los recursos: textos e imágenes

**Qué se consigue.** Saber de dónde salen los textos y la imagen de `faro`, y cambiar uno sin tocar el código.

**Lo que hay que saber.**

- Los textos están en `res/values/strings.xml`, cada uno con un nombre: `<string name="titulo">…</string>` ([apartado 10](../apuntes.md#10-los-recursos)).
- La imagen es `res/drawable/faro.xml`, un dibujo **vectorial**: formas descritas con números, que se ven nítidas a cualquier tamaño.
- Al compilar, Gradle crea la clase **`R`**, con un nombre para cada recurso. El código los usa con `stringResource(R.string.titulo)` y `painterResource(R.drawable.faro)`.
- Con los textos fuera del código, cambiar un texto o traducir la app no obliga a tocar el Kotlin.

**Qué hay que hacer.**

1. Abre `strings.xml` y localiza los cinco textos. Abre `faro.xml` y, arriba a la derecha del editor, elige **Split** para ver el dibujo.
2. En `strings.xml`, cambia el texto de `descripcion` por `Faro romano del siglo II, en A Coruña.`.
3. Pulsa ▶.

**Comprueba que…** la descripción del emulador dice **Faro romano del siglo II, en A Coruña.**, y que en `PantallaFaro.kt` no ha cambiado nada: sigue diciendo `stringResource(R.string.descripcion)`.

---

## Paso 4 · La actividad y su ciclo de vida

**Qué se consigue.** Ver, en la pantalla de `faro`, a qué métodos llama Android cuando se sale de la app, se vuelve y se gira el móvil.

**Lo que hay que saber.**

- Android avisa a la actividad de cada cambio llamando a uno de sus métodos: `onCreate`, `onStart`, `onResume`, `onPause`, `onStop` y `onDestroy` ([apartado 11](../apuntes.md#11-el-ciclo-de-vida-de-una-actividad)).
- Cada método de `MainActivity` llama primero al de la clase madre (`super.onStart()`) y después apunta su nombre en la lista `eventos`.
- `eventos` es una lista de Compose (`mutableStateListOf`): al añadirle algo, la pantalla se vuelve a dibujar sola. Está **fuera** de la actividad para que no se pierda cuando Android destruye la actividad y crea otra.
- **Al girar el móvil**, Android destruye la actividad y crea una nueva.

<details>
<summary><code>MainActivity.kt</code>, sin los <code>import</code></summary>

```kotlin
// Los momentos del ciclo de vida, en orden. La lista está fuera de la actividad
// para que no se pierda cuando Android destruye la actividad y la vuelve a crear
val eventos = mutableStateListOf<String>()

// faro: la ficha de un faro y los momentos del ciclo de vida de su actividad
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        eventos.add("onCreate")
        enableEdgeToEdge()
        setContent {
            FaroTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaFaro(eventos = eventos, modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }

    override fun onStart() {
        super.onStart()
        eventos.add("onStart")
    }

    override fun onResume() {
        super.onResume()
        eventos.add("onResume")
    }

    override fun onPause() {
        super.onPause()
        eventos.add("onPause")
    }

    override fun onStop() {
        super.onStop()
        eventos.add("onStop")
    }

    override fun onDestroy() {
        super.onDestroy()
        eventos.add("onDestroy")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `val eventos = mutableStateListOf<String>()` | La lista de momentos, que la pantalla vigila |
| `override fun onStart()` | Sustituye el método de `ComponentActivity` por uno propio: Android lo llama igual |
| `super.onStart()` | Hace lo que hacía el método original; sin esta línea, la app falla |
| `eventos.add("onStart")` | Apunta el momento: la pantalla se vuelve a dibujar con una línea más |
| `PantallaFaro(eventos = eventos, …)` | Le pasa la lista a la pantalla |

**Qué hay que hacer.**

1. Con la app recién abierta (pulsa ▶ otra vez), mira la lista.
2. Ve a la pantalla de inicio del emulador (el botón o el gesto de inicio) y vuelve a abrir `faro` desde su icono.
3. Gira el emulador con uno de los botones de girar de su barra lateral (si la pantalla no gira, activa **Auto-rotate** en los ajustes rápidos) y desplázate hasta el final de la lista.

**Comprueba que…**

- al abrir, la lista tiene `1. onCreate`, `2. onStart` y `3. onResume`;
- al salir y volver, se añaden `4. onPause`, `5. onStop`, `6. onStart` y `7. onResume`: la actividad no se ha destruido, solo se ha parado;
- al girar, se añaden `onPause`, `onStop`, `onDestroy`, `onCreate`, `onStart` y `onResume`: Android ha destruido la actividad y ha creado otra.

---

## Paso 5 · Los niveles de API

**Qué se consigue.** Saber qué dicen `minSdk`, `targetSdk` y `compileSdk` en `faro`, y por qué su `minSdk` es 26 y no 24.

**Lo que hay que saber.**

- `minSdk` es la versión más antigua donde se instala la app; `targetSdk`, la versión para la que está pensada; `compileSdk`, la versión de las bibliotecas con la que se compila ([apartado 12](../apuntes.md#12-los-niveles-de-api)).
- `vibrar` usa `VibrationEffect`, que llegó a Android en la API 26 (Android 8.0). En un móvil con Android 7 no existe, y por eso `faro` pide la API 26 como mínimo.
- Si el código usa algo que no existe en el `minSdk`, Lint lo marca en rojo.

**Qué hay que hacer.**

1. Abre `build.gradle.kts (Module :app)` y localiza `compileSdk`, `minSdk = 26` y `targetSdk = 37`.
2. Cambia `minSdk = 26` por `minSdk = 24` y pulsa **Sync Now** (arriba del editor).
3. Abre `PantallaFaro.kt` y pon el ratón encima de `VibrationEffect.createOneShot`, en rojo.
4. Vuelve a dejar `minSdk = 26` y pulsa **Sync Now**.

**Comprueba que…**

- con `minSdk = 24`, el aviso dice `Call requires API level 26 (current min is 24): android.os.VibrationEffect#createOneShot`;
- con `minSdk = 26` otra vez, desaparece el rojo.

---

## Paso 6 · Modificar la app

**Qué se consigue.** Tres cambios en una app ajena, cada uno en su sitio: el nombre bajo el icono, un texto nuevo y el tamaño de la imagen.

**Lo que hay que saber.**

- Para modificar una app, primero se localiza **dónde** está lo que hay que cambiar: el nombre, en los recursos; lo que se ve, en la pieza de la pantalla que lo dibuja ([apartado 10](../apuntes.md#10-los-recursos)).
- Un texto nuevo se añade en dos sitios: el recurso en `strings.xml` y el `Text` que lo usa con `stringResource`.
- Los tamaños de Compose van en **dp**: `Modifier.size(120.dp)`.

**Qué hay que hacer.**

1. **El nombre bajo el icono.** En `strings.xml`, cambia el texto de `app_name` por `Faro`.
2. **Un texto nuevo.** En `strings.xml`, añade debajo de `titulo` la línea:

   ```xml
   <string name="ubicacion">A Coruña, Galicia</string>
   ```

   En `PantallaFaro.kt`, dentro de `Ficha`, añade debajo del `Text` del título:

   ```kotlin
   Text(text = stringResource(R.string.ubicacion))
   ```

3. **El tamaño de la imagen.** En `Ficha`, cambia `Modifier.size(120.dp)` por `Modifier.size(200.dp)`.
4. Pulsa ▶.

**Comprueba que…** la imagen del faro es más grande, debajo de **Torre de Hércules** sale **A Coruña, Galicia**, y en la lista de apps del emulador el icono se llama **Faro**.

**Si falla…** Si `R.string.ubicacion` sale en rojo, el nombre no coincide con el de `strings.xml`, o falta compilar: pulsa ▶ y Gradle vuelve a crear la clase `R`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Android Studio no reconoce el proyecto al abrirlo | Abre la carpeta que contiene `settings.gradle.kts`: `C:\dam\pmdm\faro` (paso 1) |
| La lista del ciclo de vida no cabe en la pantalla | Desplázala con el dedo (con el ratón, arrastrando): la `Column` tiene `verticalScroll` |
| Al pulsar **Señal**, la app se cierra | Falta `<uses-permission android:name="android.permission.VIBRATE" />` en el manifiesto (paso 2) |
| La pantalla no gira | Activa **Auto-rotate** en los ajustes rápidos del emulador (paso 4) |
| Tras cambiar `minSdk` sigue saliendo lo de antes | Falta pulsar **Sync Now** (paso 5) |
| `Unresolved reference 'ubicacion'` | El nombre en `strings.xml` no es `ubicacion`, o falta compilar (paso 6) |
| El nombre bajo el icono no cambia | Pulsa ▶ para instalar la app otra vez; si sigue igual, revisa `app_name` en `strings.xml` (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `faro` funciona y se han localizado sus seis archivos (paso 1) |  |
| Sin el permiso `VIBRATE`, `vibrador.vibrate` sale en rojo con `Missing permissions` (paso 2) |  |
| La descripción se cambia en `strings.xml`, sin tocar el Kotlin (paso 3) |  |
| La lista muestra el ciclo de vida al abrir, al salir y volver, y al girar (paso 4) |  |
| Con `minSdk = 24`, `VibrationEffect.createOneShot` sale en rojo con `Call requires API level 26` (paso 5) |  |
| La app se llama **Faro**, muestra **A Coruña, Galicia** y la imagen a 200 dp (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el ciclo de vida. Se hace **sin copiar**, sobre el proyecto modificado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** La lista no apunta `onRestart`, el método al que llama Android al volver a una actividad parada. Haz que lo apunte.

**Pista.** Es un método más de `MainActivity`, escrito igual que `onStart`. Al escribir `override fun onR`, el editor lo propone.

**Debe salir**, al ir a la pantalla de inicio y volver a la app:

```
onPause
onStop
onRestart
onStart
onResume
```

<details>
<summary>Solución</summary>

En `MainActivity`, junto a los demás métodos:

```kotlin
    override fun onRestart() {
        super.onRestart()
        eventos.add("onRestart")
    }
```

- Android llama a `onRestart` solo al volver a una actividad **parada**, justo antes de `onStart`. Al abrir la app por primera vez no sale, porque la actividad es nueva.
- Al girar el móvil tampoco sale: la actividad nueva empieza por `onCreate`.

</details>

---

## Más práctica

Tres experimentos con el proyecto terminado. Primero se hacen y se explica lo que pasa; la explicación está en el desplegable.

### 1. `faro` en gallego

En el panel *Project*, clic derecho sobre `res` → *New > Android Resource File* → **File name** `strings.xml`, **Resource type** `Values`, y en **Available qualifiers** elige **Locale** → `>>` → **gl: Galician** → **OK**. Escribe en él:

```xml
<resources>
    <string name="descripcion">Faro romano do século II, na Coruña. Segue funcionando: é o faro romano máis antigo en uso.</string>
</resources>
```

Pulsa ▶ y, en el emulador, **Ajustes** → **Sistema** → **Idiomas** → añade **Galego** y ponlo el primero. Vuelve a `faro`.

<details>
<summary>Explicación</summary>

La descripción sale en gallego y lo demás sigue en castellano. Android elige solo la carpeta `values-gl` porque el idioma del móvil es el gallego; los textos que no están en ella los toma de `values`. Es un **recurso alternativo**: el código no ha cambiado ([apartado 10](../apuntes.md#10-los-recursos)). Al cambiar el idioma, además, Android vuelve a crear la actividad: en la lista sale otra vez la secuencia de `onDestroy` y `onCreate`. Vuelve a poner el castellano el primero.

</details>

### 2. Apagar la pantalla

Con `faro` abierta, apaga la pantalla del emulador con su botón de encendido de la barra lateral y vuelve a encenderla (desbloquéala deslizando hacia arriba). ¿Qué se añade a la lista?

<details>
<summary>Explicación</summary>

`onPause` y `onStop` al apagar, y `onStart` y `onResume` al volver (con `onRestart` antes, si se hizo el «Hazlo tú»). Para la actividad es lo mismo que ir a la pantalla de inicio: deja de verse, pero no se destruye.

</details>

### 3. Cerrar la app desde las recientes

Abre la vista de apps recientes (el gesto de deslizar desde abajo y mantener, o el botón cuadrado), desliza `faro` hacia arriba para cerrarla y vuelve a abrirla desde su icono. ¿Cómo empieza la lista?

<details>
<summary>Explicación</summary>

Empieza otra vez por `1. onCreate`. Al cerrarla desde las recientes, Android termina el **proceso** de la app y libera su memoria, y con él desaparece la lista `eventos`, aunque estuviera fuera de la actividad. Es lo mismo que hace el sistema por su cuenta con las apps en segundo plano cuando le falta memoria ([apartado 6](../apuntes.md#6-los-dispositivos-móviles)).

</details>

---

## Para ampliar

- **Dónde consultar:** los [apuntes de la UD1](../apuntes.md), apartados 9 a 12, con las referencias a los libros al final (Síntesis, cap. 2 «Introducción a Android» y cap. 3 «Las actividades en Android»).
