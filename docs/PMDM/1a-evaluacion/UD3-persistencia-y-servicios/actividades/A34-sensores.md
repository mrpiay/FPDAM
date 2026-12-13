# PMDM · A34 · `sensores`

**Para descargar:** el [proyecto terminado](A34-sensores.zip), la carpeta `sensores`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`sensores`** cuenta las veces que se **agita** el móvil. La pantalla dice `Agita el móvil` y, debajo, `Sacudidas: 0`; cada sacudida suma una.

El concepto es uno: **leer un sensor**, el **acelerómetro**, solo mientras se ve la pantalla ([apartado 7](../apuntes.md#7-sensores)). La pieza, en su propio archivo, es `Sacudidas.kt`: una función que decide si unos valores del acelerómetro son una sacudida, y un composable, `AlAgitar`, que escucha el sensor mientras está en la pantalla y avisa con cada sacudida. La pantalla solo cuenta los avisos.

Se da por hecho lo visto en [`almacen`](A31-almacen.md). El proyecto terminado está hecho con estas versiones, en Windows 11; no necesita ninguna biblioteca: los sensores son parte de Android.

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Mientras se ve la pantalla, pasa esto, siempre en este orden:

1. **Al mostrarse la pantalla, empieza la escucha:** `AlAgitar` registra un oyente en el acelerómetro.
2. **El sensor envía valores** (x, y, z) cada vez que cambian. Si el módulo de la aceleración pasa de 2,7 gravedades, y ha pasado más de un segundo desde la anterior, es una **sacudida**: `AlAgitar` avisa.
3. **La pantalla suma una** y se vuelve a dibujar: `Sacudidas: 1`.
4. **Al salir de la pantalla, termina la escucha:** el oyente se quita, y el sensor deja de gastar batería.

```
se muestra ──► registrar el oyente
agitar ──► valores (x, y, z) ──► módulo > 2,7 g ──► onSacudida ──► Sacudidas: 1
se quita ──► quitar el oyente
```

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto** de la pantalla, con el contador; después, la **pieza** que escucha el sensor; al final, el **detalle** de unirlas.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `sensores`

**Qué se consigue.** El proyecto `sensores`, vacío, como lo deja el asistente.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). El tema se llama `SensoresTheme`.
- El acelerómetro no necesita permiso ni biblioteca ([apartado 7](../apuntes.md#7-sensores)).

**Qué hay que hacer.**

Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `sensores`, Package name `dam.sensores`, Save location `C:\dam\pmdm\sensores`.

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto: la pantalla que cuenta

**Qué se consigue.** La pantalla con el contador de sacudidas, que de momento nadie cambia.

**Lo que hay que saber.**

- `PantallaSacudidas` guarda el número de sacudidas en `rememberSaveable`, para que no se pierda al girar el móvil ([UD2, apartado 3](../../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado)).
- `Contador` es la pieza que se ve: recibe el número y lo dibuja en el centro ([apartado 7](../apuntes.md#7-sensores)).

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.sensores`), por el del desplegable, y añade los `import` con **Alt + Intro**.

<details>
<summary><code>app/src/main/java/dam/sensores/MainActivity.kt</code></summary>

```kotlin
// sensores: cuenta las veces que se agita el móvil
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            SensoresTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaSacudidas(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla: cuenta las sacudidas
@Composable
fun PantallaSacudidas(modifier: Modifier = Modifier) {
    val sacudidas by rememberSaveable { mutableIntStateOf(0) } // provisional: el paso 4 la cambia con cada sacudida
    Contador(sacudidas = sacudidas, modifier = modifier)
}

// Lo que se ve: la instrucción y el número de sacudidas, en el centro
@Composable
fun Contador(sacudidas: Int, modifier: Modifier = Modifier) {
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text("Agita el móvil")
        Text("Sacudidas: $sacudidas")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `rememberSaveable { mutableIntStateOf(0) }` | El estado: las sacudidas contadas, que sobreviven al giro |
| `Contador(sacudidas = sacudidas, …)` | La pieza que dibuja el número |

2. Pulsa ▶.

**Comprueba que…** sale `Agita el móvil` y `Sacudidas: 0`, en el centro de la pantalla.

---

## Paso 3 · La pieza: detectar las sacudidas

**Qué se consigue.** `Sacudidas.kt`: la función que decide si hay sacudida y el composable que escucha el acelerómetro.

**Lo que hay que saber.**

- **El acelerómetro** mide la aceleración, en m/s², en los tres ejes. Quieto, mide solo la gravedad: el **módulo** `√(x² + y² + z²)` vale unos 9,8, es decir, 1 gravedad (`SensorManager.GRAVITY_EARTH`). `esSacudida` divide el módulo entre la gravedad y lo compara con el **umbral**, 2,7 ([apartado 7](../apuntes.md#7-sensores)).
- **El `SensorManager`** da el sensor (`getDefaultSensor(Sensor.TYPE_ACCELEROMETER)`). Un **`SensorEventListener`** (el oyente) recibe los valores en `onSensorChanged`; se registra con `registerListener` y se quita con `unregisterListener`. Si el móvil no tiene acelerómetro, `getDefaultSensor` da `null` y no se registra nada.
- **`DisposableEffect`** ejecuta su bloque al mostrarse el composable y su `onDispose` al quitarse: el sitio para empezar y terminar la escucha.
- `ultima` guarda la hora de la última sacudida, para no contar varias por un solo movimiento: entre una y otra tiene que pasar más de un segundo.
- `rememberUpdatedState` guarda siempre la última versión de `onSacudida`: el oyente se registra una vez, pero llama a la acción actual.

**Qué hay que hacer.**

Crea en `dam.sensores` el archivo `Sacudidas` (*New > Kotlin Class/File* → **File**). Debajo de la línea `package`, pega el contenido del desplegable y añade los `import`. Si `Sensor` ofrece varias, elige `android.hardware.Sensor`; si `sqrt`, `kotlin.math.sqrt`.

<details>
<summary><code>app/src/main/java/dam/sensores/Sacudidas.kt</code></summary>

```kotlin
// Cuántas gravedades tiene que medir el acelerómetro para contar como sacudida
private const val UMBRAL = 2.7f

// ¿Es una sacudida? El módulo de la aceleración, en gravedades: en reposo vale 1
fun esSacudida(x: Float, y: Float, z: Float): Boolean =
    sqrt(x * x + y * y + z * z) / SensorManager.GRAVITY_EARTH > UMBRAL

// Escucha el acelerómetro mientras se muestra y avisa con onSacudida (como mucho, una por segundo)
@Composable
fun AlAgitar(onSacudida: () -> Unit) {
    val context = LocalContext.current
    val accion by rememberUpdatedState(onSacudida) // siempre la última versión de la acción
    // DisposableEffect: registra el sensor al mostrarse y lo quita al salir (onDispose)
    DisposableEffect(Unit) {
        val gestor = context.getSystemService(Context.SENSOR_SERVICE) as SensorManager
        val acelerometro = gestor.getDefaultSensor(Sensor.TYPE_ACCELEROMETER)
        var ultima = 0L
        val oyente = object : SensorEventListener {
            override fun onSensorChanged(event: SensorEvent) {
                val (x, y, z) = event.values
                val ahora = System.currentTimeMillis()
                if (esSacudida(x, y, z) && ahora - ultima > 1000) {
                    ultima = ahora
                    accion()
                }
            }

            override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) {}
        }
        // Si el móvil no tiene acelerómetro, no se registra nada
        if (acelerometro != null) {
            gestor.registerListener(oyente, acelerometro, SensorManager.SENSOR_DELAY_UI)
        }
        onDispose { gestor.unregisterListener(oyente) }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `sqrt(x * x + y * y + z * z) / SensorManager.GRAVITY_EARTH > UMBRAL` | ¿Pasa el módulo, en gravedades, del umbral? |
| `gestor.getDefaultSensor(Sensor.TYPE_ACCELEROMETER)` | El acelerómetro, o `null` si no hay |
| `override fun onSensorChanged(event: SensorEvent)` | Llega con cada cambio: `event.values` son x, y, z |
| `ahora - ultima > 1000` | Como mucho, una sacudida por segundo |
| `gestor.registerListener(oyente, acelerometro, SensorManager.SENSOR_DELAY_UI)` | Empieza a escuchar, a la frecuencia de la interfaz |
| `onDispose { gestor.unregisterListener(oyente) }` | Al quitar la pantalla, deja de escuchar |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`. En el emulador no cambia nada: la pieza existe, pero la pantalla todavía no la usa.

---

## Paso 4 · El detalle: la pantalla escucha y cuenta

**Qué se consigue.** La pantalla usa `AlAgitar`: cada sacudida suma una.

**Lo que hay que saber.**

- `AlAgitar(onSacudida = { sacudidas++ })` no dibuja nada: mientras está en la pantalla, escucha el sensor, y con cada aviso la pantalla suma una ([apartado 7](../apuntes.md#7-sensores)).
- `sacudidas` pasa de `val` a `var`, porque ahora cambia. `Contador` no cambia.
- **En el emulador** no se puede agitar con la mano. La orden `adb emu sensor set acceleration x:y:z` (adb, *Android Debug Bridge*) pone en el acelerómetro virtual la aceleración que se le da; con `0:9.8:30` el módulo es de unos 31,6 m/s², 3,2 gravedades: una sacudida. Después, `0:9.8:0` deja el móvil quieto otra vez.

**Qué hay que hacer.**

1. En `MainActivity.kt`, sustituye `PantallaSacudidas` por la del desplegable y añade los `import` que falten (`setValue`).

<details>
<summary><code>PantallaSacudidas</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: escucha el acelerómetro mientras se ve y cuenta las sacudidas
@Composable
fun PantallaSacudidas(modifier: Modifier = Modifier) {
    var sacudidas by rememberSaveable { mutableIntStateOf(0) }
    AlAgitar(onSacudida = { sacudidas++ })
    Contador(sacudidas = sacudidas, modifier = modifier)
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var sacudidas by rememberSaveable { mutableIntStateOf(0) }` | El contador, que ahora cambia |
| `AlAgitar(onSacudida = { sacudidas++ })` | Escucha mientras se muestra; con cada aviso, una más |

2. Pulsa ▶.
3. En la terminal de Android Studio (*View > Tool Windows > Terminal*), agita el móvil virtual con esta línea; ejecútala dos veces, con unos segundos entre una y otra:

   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu sensor set acceleration 0:9.8:30; Start-Sleep -Milliseconds 300; & $adb emu sensor set acceleration 0:9.8:0
   ```

   `$adb` guarda la ruta de `adb`, que viene con Android Studio; `&` ejecuta el programa de esa ruta.

**Comprueba que…**

- al abrirse la app sale `Sacudidas: 0`;
- con cada orden, el número sube uno: `Sacudidas: 1`, `Sacudidas: 2`;
- al girar el emulador, el número sigue.

**Si falla…** Si el número no sube, comprueba que la app está en primer plano en el emulador: al salir de la pantalla, `AlAgitar` deja de escuchar.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `Unresolved reference 'sqrt'` | Falta su `import`: tiene que ser `kotlin.math.sqrt` (paso 3) |
| `Val cannot be reassigned` en `sacudidas++` | `sacudidas` tiene que ser `var` (paso 4) |
| El número no sube con la orden de agitar | La app no está en primer plano, o la pantalla no llama a `AlAgitar` (paso 4) |
| Una sola orden suma dos o más | Falta la comprobación de `ultima`: más de un segundo entre sacudidas (paso 3) |
| La orden dice que `adb` no se reconoce | Ejecuta la línea entera, con `$adb = …` al principio (paso 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `sensores` está creado (paso 1) |  |
| La pantalla muestra `Sacudidas: 0` (paso 2) |  |
| `Sacudidas.kt` compila, con `esSacudida` y `AlAgitar` (paso 3) |  |
| En el emulador, cada orden de agitar suma una sacudida (paso 4) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Añade debajo del contador un botón **Poner a cero**, que deje las sacudidas en 0.

**Pista.** El contador está en `PantallaSacudidas`, y `Contador` solo lo dibuja. Como en `estrellas`, el componente no cambia el estado: avisa.

**Debe salir**, con `Sacudidas: 2`, al pulsarlo, `Sacudidas: 0`; y la siguiente sacudida, `Sacudidas: 1`.

<details>
<summary>Solución</summary>

`Contador` recibe un aviso más y dibuja el botón:

```kotlin
@Composable
fun Contador(sacudidas: Int, onCero: () -> Unit, modifier: Modifier = Modifier) {
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text("Agita el móvil")
        Text("Sacudidas: $sacudidas")
        TextButton(onClick = onCero) { Text("Poner a cero") }
    }
}
```

Y en `PantallaSacudidas`:

```kotlin
    Contador(sacudidas = sacudidas, onCero = { sacudidas = 0 }, modifier = modifier)
```

- El estado sigue en un solo sitio, `PantallaSacudidas`: el botón avisa, y la pantalla decide.

</details>

---

## Más práctica

### 1. Mover el móvil despacio

En el emulador, *Extended controls* (los tres puntos de su barra) → **Virtual sensors** → **Device Pose**. Gira el móvil virtual con el ratón y mira los valores de **Accelerometer** abajo.

<details>
<summary>Explicación</summary>

Los tres valores cambian al girarlo, porque la gravedad se reparte de otra forma entre los ejes; pero el módulo sigue siendo unos 9,8 m/s², 1 gravedad, y no cuenta ninguna sacudida. Una sacudida es un cambio brusco, que suma aceleración a la de la gravedad.

</details>

### 2. Un umbral más bajo

En `Sacudidas.kt`, cambia el umbral de `2.7f` a `1.1f` y agita con una aceleración pequeña:

```powershell
$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu sensor set acceleration 0:9.8:5; Start-Sleep -Milliseconds 300; & $adb emu sensor set acceleration 0:9.8:0
```

Después, vuelve a poner `2.7f`.

<details>
<summary>Explicación</summary>

Con 1,1 cuenta una sacudida: el módulo de (0, 9,8, 5) es unos 11 m/s², 1,12 gravedades. Con 2,7, no. Un umbral bajo cuenta como sacudida casi cualquier movimiento, como andar con el móvil en la mano; uno alto obliga a agitarlo de verdad.

</details>

---

## Para ampliar

- **Otros sensores:** con `Sensor.TYPE_LIGHT` (luz, en lux) o `Sensor.TYPE_PROXIMITY` (proximidad) la pieza es la misma, con otro tipo y otro cálculo. `getSensorList(Sensor.TYPE_ALL)` dice cuáles tiene el móvil.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
