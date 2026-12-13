# PMDM · A37 · `conectividad`

**Para descargar:** el [proyecto terminado](A37-conectividad.zip), la carpeta `conectividad`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`conectividad`** muestra cómo está conectado el móvil. Arriba, la **red**: `Conectado por Wi-Fi`, `Conectado por datos móviles` o `Sin conexión`, y cambia sola en cuanto cambia la conexión. Debajo, el **Bluetooth**: al pulsar **Comprobar el Bluetooth**, dice si está activado y el nombre Bluetooth del dispositivo, para lo que pide un permiso.

Hay dos conceptos, uno detrás de otro ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)):

- **el estado de la red**: `ConnectivityManager` dice qué red usa el móvil, y `NetworkCapabilities`, de qué tipo es. Además, avisa cada vez que cambia: la app se apunta a esos avisos mientras se ve la pantalla, como el oyente del acelerómetro en [`sensores`](A34-sensores.md);
- **el estado del Bluetooth y su permiso**: `BluetoothManager` da el adaptador Bluetooth del móvil, que dice si está activado. Leer su nombre necesita, desde Android 12, el permiso **`BLUETOOTH_CONNECT`**, que es peligroso: se pide mientras se usa la app, y si se deniega, la app lo dice y sigue ([apartado 6](../apuntes.md#6-permisos)).

Solo se consulta el estado: la app no busca dispositivos ni se vincula con ninguno ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)). Las piezas están en su propio archivo, `Conectividad.kt`; la pantalla solo las usa.

Se da por hecho lo visto en [`sensores`](A34-sensores.md) y en [`aviso`](A36-aviso.md). El proyecto terminado está hecho con estas versiones, en Windows 11; no necesita ninguna biblioteca: la red y el Bluetooth son parte de Android.

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

**La red.** Mientras se ve la pantalla, pasa esto, siempre en este orden:

1. **Al mostrarse la pantalla**, se lee la red actual y la app se apunta a los avisos de cambios de red.
2. **Al cambiar la conexión** (se apaga el Wi-Fi, se activa el modo avión…), Android avisa.
3. **Se vuelve a leer la red** y la pantalla se vuelve a dibujar: `Conectado por datos móviles`, `Sin conexión`…
4. **Al salir de la pantalla**, la app deja de recibir avisos.

```
se muestra ──► leer la red ──► apuntarse a los avisos
apagar el Wi-Fi ──► aviso ──► leer la red ──► Conectado por datos móviles
se quita ──► borrarse de los avisos
```

**El Bluetooth.** Al pulsar **Comprobar el Bluetooth**:

1. **¿Hay permiso?** Si ya se concedió antes (o el móvil tiene un Android anterior al 12), se sigue en el paso 3.
2. **Si no, se pide:** sale el diálogo del sistema.
3. **Se lee el estado** (activado o desactivado), que no necesita permiso, y, **si hay permiso**, el nombre; si no, `Sin permiso de Bluetooth`.

```
botón ──► ¿permiso? ──no──► diálogo ──► (concedido o denegado)
             │                                  │
             sí                                 │
             └────────────────┬─────────────────┘
                              ▼
          estado: activado o desactivado · nombre, o «Sin permiso de Bluetooth»
```

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto** de la pantalla, con sus dos secciones; después, la **pieza** de la red y el **detalle** de mostrarla; al final, la **pieza** del Bluetooth y el **detalle** de pedir su permiso.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `conectividad` y sus permisos

**Qué se consigue.** El proyecto `conectividad`, con los permisos de la red y del Bluetooth en el manifiesto.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). El tema se llama `ConectividadTheme`.
- **`ACCESS_NETWORK_STATE`** deja leer el estado de la red. Es un permiso **normal**: se concede al instalar, sin preguntar ([apartado 6](../apuntes.md#6-permisos)).
- **`BLUETOOTH`** es el permiso antiguo para saber si el Bluetooth está activado. Hasta Android 11 (API 30) es necesario, y es normal; `android:maxSdkVersion="30"` dice que solo se use hasta esa versión ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)).
- **`BLUETOOTH_CONNECT`** existe desde Android 12 (API 31): hace falta para hablar con el adaptador más allá de su estado (su nombre, los dispositivos vinculados). Es **peligroso**: se declara aquí y se pide en el paso 6 ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `conectividad`, Package name `dam.conectividad`, Save location `C:\dam\pmdm\conectividad`.
2. En `app/src/main/AndroidManifest.xml`, debajo de la primera etiqueta, `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
       <uses-permission
           android:name="android.permission.BLUETOOTH"
           android:maxSdkVersion="30" />
       <uses-permission android:name="android.permission.BLUETOOTH_CONNECT" />
   ```

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**, y los tres permisos están en el manifiesto, fuera de `<application>`.

---

## Paso 2 · El esqueleto: la red y el Bluetooth

**Qué se consigue.** La pantalla con sus dos secciones, todavía sin leer nada del móvil.

**Lo que hay que saber.**

- `PantallaConectividad` se lee de arriba abajo: `SeccionRed`, una línea de separación (`HorizontalDivider`) y `SeccionBluetooth`. Cada sección es una pieza con nombre ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)).
- De momento, la red dice siempre `Sin comprobar`, y el botón del Bluetooth solo cambia su texto.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.conectividad`), por el del desplegable, y añade los `import` con **Alt + Intro**.

<details>
<summary><code>app/src/main/java/dam/conectividad/MainActivity.kt</code></summary>

```kotlin
// conectividad: la red que usa el móvil y el estado del Bluetooth
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            ConectividadTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaConectividad(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla, de arriba abajo: la red y, debajo, el Bluetooth
@Composable
fun PantallaConectividad(modifier: Modifier = Modifier) {
    Column(modifier = modifier.padding(16.dp)) {
        SeccionRed()
        HorizontalDivider(modifier = Modifier.padding(vertical = 16.dp))
        SeccionBluetooth()
    }
}

// La red
@Composable
fun SeccionRed() {
    val estado = "Sin comprobar" // provisional: el paso 4 lo lee de Android
    Text("Red")
    Text(estado)
}

// El Bluetooth
@Composable
fun SeccionBluetooth() {
    var estado by rememberSaveable { mutableStateOf("") }
    Text("Bluetooth")
    Button(onClick = { estado = "Sin comprobar" }) { // provisional: el paso 6 lo lee de Android
        Text("Comprobar el Bluetooth")
    }
    Text(estado)
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `SeccionRed()` y `SeccionBluetooth()` | Las dos piezas de la pantalla, cada una con su nombre |
| `HorizontalDivider(…)` | La línea que las separa |
| `val estado = "Sin comprobar"` | Provisional: la red todavía no se lee |

2. Pulsa ▶ y pulsa **Comprobar el Bluetooth**.

**Comprueba que…** arriba sale `Red` y `Sin comprobar`; debajo de la línea, `Bluetooth` y el botón, y al pulsarlo, `Sin comprobar`.

---

## Paso 3 · La pieza: el estado de la red

**Qué se consigue.** `Conectividad.kt`, con dos piezas de la red: `estadoRed`, que dice qué red se usa, y `recordarEstadoRed`, que la vuelve a leer con cada cambio.

**Lo que hay que saber.**

- **`ConnectivityManager`** es el servicio de Android que sabe de las redes. `activeNetwork` es la red que usa ahora el móvil (o `null`, si no hay ninguna) y `getNetworkCapabilities` dice qué puede hacer: con `hasTransport` se pregunta si va por Wi-Fi (`TRANSPORT_WIFI`) o por datos móviles (`TRANSPORT_CELLULAR`) ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)).
- **Los avisos:** un **`NetworkCallback`** recibe los cambios de la red por defecto: `onAvailable` (hay una red), `onLost` (se ha perdido) y `onCapabilitiesChanged` (ha cambiado lo que puede hacer). Con cada uno, se vuelve a leer `estadoRed`.
- **`DisposableEffect`**, como en `sensores`: `registerDefaultNetworkCallback` apunta la app a los avisos al mostrarse, y `unregisterNetworkCallback`, en `onDispose`, la borra al salir.
- `recordarEstadoRed` es un composable que **devuelve** un valor, el texto de la red, en lugar de dibujar: la pantalla lo usa como un estado más.

**Qué hay que hacer.**

Crea en `dam.conectividad` el archivo `Conectividad` (*New > Kotlin Class/File* → **File**). Debajo de la línea `package`, pega el contenido del desplegable y añade los `import`. Si `Network` ofrece varias, elige `android.net.Network`.

<details>
<summary><code>estadoRed</code> y <code>recordarEstadoRed</code>, en <code>Conectividad.kt</code></summary>

```kotlin
// La red que usa ahora el móvil: Wi-Fi, datos móviles, otra o ninguna
fun estadoRed(context: Context): String {
    val gestor = context.getSystemService(ConnectivityManager::class.java)
    val capacidades = gestor.getNetworkCapabilities(gestor.activeNetwork) ?: return "Sin conexión"
    return when {
        capacidades.hasTransport(NetworkCapabilities.TRANSPORT_WIFI) -> "Conectado por Wi-Fi"
        capacidades.hasTransport(NetworkCapabilities.TRANSPORT_CELLULAR) -> "Conectado por datos móviles"
        else -> "Conectado por otra red"
    }
}

// El estado de la red, que se vuelve a leer cada vez que Android avisa de un cambio
@Composable
fun recordarEstadoRed(): String {
    val context = LocalContext.current
    var estado by remember { mutableStateOf(estadoRed(context)) }
    // DisposableEffect: se apunta a los avisos de la red al mostrarse y se borra al salir
    DisposableEffect(Unit) {
        val gestor = context.getSystemService(ConnectivityManager::class.java)
        val avisos = object : ConnectivityManager.NetworkCallback() {
            override fun onAvailable(network: Network) { estado = estadoRed(context) }
            override fun onLost(network: Network) { estado = estadoRed(context) }
            override fun onCapabilitiesChanged(network: Network, capacidades: NetworkCapabilities) {
                estado = estadoRed(context)
            }
        }
        gestor.registerDefaultNetworkCallback(avisos)
        onDispose { gestor.unregisterNetworkCallback(avisos) }
    }
    return estado
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `context.getSystemService(ConnectivityManager::class.java)` | El servicio de las redes |
| `gestor.getNetworkCapabilities(gestor.activeNetwork) ?: return "Sin conexión"` | Lo que puede hacer la red activa; si no hay, sin conexión |
| `capacidades.hasTransport(NetworkCapabilities.TRANSPORT_WIFI)` | ¿Va por Wi-Fi? |
| `object : ConnectivityManager.NetworkCallback() { … }` | Recibe los avisos de cambio de red |
| `gestor.registerDefaultNetworkCallback(avisos)` | Se apunta a los avisos de la red por defecto |
| `onDispose { gestor.unregisterNetworkCallback(avisos) }` | Al salir, se borra |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`. En el emulador no cambia nada todavía.

---

## Paso 4 · El detalle: la red en la pantalla

**Qué se consigue.** La sección de la red dice cómo está conectado el móvil y cambia sola.

**Lo que hay que saber.**

- `SeccionRed` ya no escribe un texto fijo: usa `recordarEstadoRed()`. Cada vez que Android avisa, el estado cambia y la sección se vuelve a dibujar ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)).
- **En el emulador**, el Wi-Fi y los datos móviles se encienden y se apagan en los ajustes rápidos (desliza dos veces desde arriba): **Internet** abre un panel con **Wi-Fi** y la red móvil, y **Airplane mode** apaga las dos. Con el Wi-Fi y los datos encendidos, la red por defecto es el Wi-Fi.

**Qué hay que hacer.**

1. En `MainActivity.kt`, sustituye `SeccionRed` por la del desplegable.

<details>
<summary><code>SeccionRed</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La red: cambia sola cuando cambia la conexión
@Composable
fun SeccionRed() {
    val estado = recordarEstadoRed()
    Text("Red")
    Text(estado)
}
```

</details>

2. Pulsa ▶.
3. Con la app a la vista, desliza dos veces desde arriba, abre **Internet** y apaga **Wi-Fi**. Vuelve a la app.
4. Activa **Airplane mode** y vuelve a la app. Después, desactívalo y enciende otra vez el Wi-Fi.

**Comprueba que…**

- al abrirse, la app dice `Conectado por Wi-Fi`;
- sin Wi-Fi, a los pocos segundos, `Conectado por datos móviles`, sin tocar nada en la app;
- en modo avión, `Sin conexión`; al quitarlo y encender el Wi-Fi, otra vez `Conectado por Wi-Fi`.

**Si falla…** Si la app se cierra al abrirse con `SecurityException` y `ACCESS_NETWORK_STATE`, falta ese permiso en el manifiesto (paso 1).

---

## Paso 5 · La pieza: el estado del Bluetooth y su permiso

**Qué se consigue.** Tres funciones más en `Conectividad.kt`: si el Bluetooth está activado, si hay permiso para conectar y el nombre Bluetooth del dispositivo.

**Lo que hay que saber.**

- **`BluetoothManager`** es el servicio del Bluetooth, y su **`adapter`** (el adaptador) es el Bluetooth del móvil. Si el dispositivo no tiene Bluetooth, el adaptador es `null`, y la app lo dice en lugar de cerrarse ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)).
- `adaptador.isEnabled` dice si está activado. No necesita permiso en tiempo de ejecución: hasta Android 11, el permiso normal `BLUETOOTH`; desde el 12, ninguno.
- `adaptador.name` es el nombre con el que otros dispositivos ven este. Desde Android 12 necesita **`BLUETOOTH_CONNECT`**: `tienePermisoBluetooth` lo pregunta, como `puedeAvisar` en `aviso`, y `@SuppressLint` calla el aviso de Android Studio en `nombreBluetooth` ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)).

**Qué hay que hacer.**

Al final de `Conectividad.kt`, añade lo del desplegable y los `import`. Si `Manifest` ofrece varias, elige `android.Manifest`.

<details>
<summary><code>estadoBluetooth</code> y <code>tienePermisoBluetooth</code> y <code>nombreBluetooth</code>, en <code>Conectividad.kt</code></summary>

```kotlin
// ¿Está el Bluetooth activado? No necesita permiso en tiempo de ejecución
fun estadoBluetooth(context: Context): String {
    val adaptador = context.getSystemService(BluetoothManager::class.java)?.adapter
        ?: return "Este dispositivo no tiene Bluetooth"
    return if (adaptador.isEnabled) "Bluetooth activado" else "Bluetooth desactivado"
}

// ¿Hay permiso para conectar con Bluetooth? Antes de Android 12 (API 31) no hace falta pedirlo
fun tienePermisoBluetooth(context: Context): Boolean =
    Build.VERSION.SDK_INT < 31 || ContextCompat.checkSelfPermission(
        context, Manifest.permission.BLUETOOTH_CONNECT
    ) == PackageManager.PERMISSION_GRANTED

// El nombre Bluetooth del dispositivo. Hace falta BLUETOOTH_CONNECT, que se comprueba antes
@SuppressLint("MissingPermission")
fun nombreBluetooth(context: Context): String {
    val adaptador = context.getSystemService(BluetoothManager::class.java)?.adapter
        ?: return "Este dispositivo no tiene Bluetooth"
    return "Nombre Bluetooth: ${adaptador.name ?: "desconocido"}"
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `context.getSystemService(BluetoothManager::class.java)?.adapter` | El Bluetooth del móvil, o `null` |
| `?: return "Este dispositivo no tiene Bluetooth"` | Sin Bluetooth, la app lo dice |
| `adaptador.isEnabled` | ¿Está activado? |
| `Build.VERSION.SDK_INT < 31 \|\| …` | Antes de Android 12, no hace falta pedir permiso |
| `adaptador.name` | El nombre Bluetooth; necesita `BLUETOOTH_CONNECT` |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · El detalle: comprobar el Bluetooth con su permiso

**Qué se consigue.** Al pulsar el botón, la app pide el permiso si hace falta y dice si el Bluetooth está activado y su nombre.

**Lo que hay que saber.**

- **El lanzador**, como en `aviso`, de un solo permiso. Aquí, con la respuesta que sea, se comprueba: el estado se lee siempre, y el nombre solo si se concedió ([apartado 6](../apuntes.md#6-permisos)).
- `comprobar` es una función local que escribe los dos textos, `estado` y `nombre`.
- **En el emulador**, las imágenes recientes traen un Bluetooth simulado: en los ajustes rápidos (desliza dos veces desde arriba) sale **Bluetooth**, que se activa y se desactiva con un toque. No hay dispositivos de verdad alrededor, pero para leer el estado y el nombre basta. Si la imagen del emulador no tiene Bluetooth, la app dice `Este dispositivo no tiene Bluetooth` y sigue funcionando.

**Qué hay que hacer.**

1. En `MainActivity.kt`, sustituye `SeccionBluetooth` por la del desplegable y añade los `import`. Si `Manifest` ofrece varias, elige `android.Manifest`.

<details>
<summary><code>SeccionBluetooth</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// El Bluetooth: al pulsar, se lee si está activado y, con el permiso, el nombre del dispositivo
@Composable
fun SeccionBluetooth() {
    val context = LocalContext.current
    var estado by rememberSaveable { mutableStateOf("") }
    var nombre by rememberSaveable { mutableStateOf("") }

    // Lee el estado; el nombre, solo si hay permiso
    fun comprobar() {
        estado = estadoBluetooth(context)
        nombre = if (tienePermisoBluetooth(context)) nombreBluetooth(context) else "Sin permiso de Bluetooth"
    }

    // El lanzador muestra el diálogo del permiso y, con la respuesta que sea, comprueba
    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { comprobar() }

    Text("Bluetooth")
    Button(onClick = {
        if (tienePermisoBluetooth(context)) comprobar() else pedirPermiso.launch(Manifest.permission.BLUETOOTH_CONNECT)
    }) {
        Text("Comprobar el Bluetooth")
    }
    Text(estado)
    Text(nombre)
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `fun comprobar()` | Lee el estado y, si hay permiso, el nombre |
| `rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { comprobar() }` | Tras el diálogo, concedido o no, comprueba |
| `if (tienePermisoBluetooth(context)) comprobar() else pedirPermiso.launch(…)` | Con permiso, comprueba; sin él, lo pide |

2. Pulsa ▶. Pulsa **Comprobar el Bluetooth** y, en el diálogo de los dispositivos cercanos, **Allow**.
3. En los ajustes rápidos, toca **Bluetooth** para cambiar su estado y pulsa otra vez el botón.
4. Mantén pulsado el icono de la app → **App info** → **Permissions** → **Nearby devices** → **Don't allow**. Vuelve a la app y pulsa el botón; si sale el diálogo, **Don't allow**.

**Comprueba que…**

- al permitir, la app dice `Bluetooth activado` (o `desactivado`, según esté) y `Nombre Bluetooth: …`, con el nombre del emulador;
- al cambiar el Bluetooth en los ajustes rápidos y pulsar otra vez, el estado cambia;
- sin permiso, sigue diciendo si está activado, y debajo, `Sin permiso de Bluetooth`; la app no se cierra.

**Si falla…** Si la app se cierra al pulsar con `SecurityException` y `BLUETOOTH_CONNECT`, se ha leído el nombre sin comprobar el permiso: `comprobar` tiene que preguntar `tienePermisoBluetooth` antes de llamar a `nombreBluetooth`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `SecurityException` con `ACCESS_NETWORK_STATE` | Falta ese permiso en el manifiesto (paso 1) |
| La red no cambia al apagar el Wi-Fi | `SeccionRed` no usa `recordarEstadoRed()`, o falta `registerDefaultNetworkCallback` (pasos 3 y 4) |
| Siempre `Conectado por otra red` | Se pregunta `hasTransport` con otra constante: tienen que ser `TRANSPORT_WIFI` y `TRANSPORT_CELLULAR` (paso 3) |
| No sale el diálogo del permiso del Bluetooth | Falta `BLUETOOTH_CONNECT` en el manifiesto (paso 1), o ya se concedió o denegó: **App info** → **Permissions** |
| `SecurityException` con `BLUETOOTH_CONNECT` al pulsar | Se lee el nombre sin permiso: `comprobar` tiene que preguntar antes (paso 6) |
| `Este dispositivo no tiene Bluetooth` | La imagen del emulador no tiene Bluetooth: la app hace lo correcto. En un móvil real, sale el estado |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `conectividad` está creado, con `ACCESS_NETWORK_STATE`, `BLUETOOTH` y `BLUETOOTH_CONNECT` en el manifiesto (paso 1) |  |
| La pantalla tiene sus dos secciones (paso 2) |  |
| `Conectividad.kt` compila, con `estadoRed` y `recordarEstadoRed` (paso 3) |  |
| La red cambia sola al apagar el Wi-Fi y en modo avión (paso 4) |  |
| `Conectividad.kt` tiene las tres funciones del Bluetooth (paso 5) |  |
| Con el permiso, sale el estado y el nombre; sin él, el estado y `Sin permiso de Bluetooth` (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Añade a la sección de la red una línea más que diga si la red tiene **salida a Internet** comprobada: `Con Internet` o `Sin Internet comprobado`.

**Pista.** `NetworkCapabilities` tiene otra pregunta, `hasCapability`, y una capacidad para eso: `NET_CAPABILITY_VALIDATED`, que Android pone cuando ha comprobado que la red llega a Internet.

**Debe salir**, con el Wi-Fi del emulador, `Conectado por Wi-Fi` y debajo `Con Internet`; en modo avión, `Sin conexión` y `Sin Internet comprobado`.

<details>
<summary>Solución</summary>

En `Conectividad.kt`:

```kotlin
// ¿Ha comprobado Android que la red activa llega a Internet?
fun conInternet(context: Context): Boolean {
    val gestor = context.getSystemService(ConnectivityManager::class.java)
    val capacidades = gestor.getNetworkCapabilities(gestor.activeNetwork) ?: return false
    return capacidades.hasCapability(NetworkCapabilities.NET_CAPABILITY_VALIDATED)
}
```

Y en `SeccionRed`, después de `Text(estado)`:

```kotlin
    val context = LocalContext.current
    Text(if (conInternet(context)) "Con Internet" else "Sin Internet comprobado")
```

- Estar conectado a una red no garantiza llegar a Internet: un Wi-Fi puede no tener salida, o pedir antes un registro en una página.
- La línea se actualiza a la vez que la de arriba: cada aviso cambia `estado`, la sección se vuelve a dibujar y `conInternet` se pregunta otra vez.

</details>

---

## Más práctica

### 1. Sin dejar de mirar

Con la app a la vista, abre *Extended controls* (los tres puntos de la barra del emulador) → **Cellular** y cambia **Data status** a *Denied* con el Wi-Fi apagado. Después, déjalo en *Home*.

<details>
<summary>Explicación</summary>

La app pasa a `Sin conexión` sin tocar nada: el emulador ha quitado los datos móviles, Android ha avisado con `onLost` y la sección se ha vuelto a dibujar. La app no pregunta cada poco cómo está la red: espera los avisos, que es lo que gasta menos.

</details>

### 2. Un permiso para muchas cosas

Mira el texto del diálogo del permiso del Bluetooth y el nombre que tiene en **App info** → **Permissions**.

<details>
<summary>Explicación</summary>

El diálogo habla de *dispositivos cercanos* (*Nearby devices*), no de Bluetooth: el grupo agrupa `BLUETOOTH_CONNECT`, `BLUETOOTH_SCAN` y `BLUETOOTH_ADVERTISE`, porque con ellos una app podría saber qué hay alrededor y, con eso, dónde está la persona. Por eso se pide solo cuando hace falta, como la ubicación ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)).

</details>

---

## Para ampliar

- **Avisos del Bluetooth:** igual que la red, el Bluetooth avisa al activarse o desactivarse, con la difusión `BluetoothAdapter.ACTION_STATE_CHANGED`, que se recibe con un `BroadcastReceiver` registrado mientras se ve la pantalla.
- **Buscar y vincular dispositivos:** necesita `BLUETOOTH_SCAN`, y el emulador no tiene dispositivos alrededor; se estudia en los apuntes ([apartado 11](../apuntes.md#11-el-estado-de-la-red-y-del-bluetooth)).
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
