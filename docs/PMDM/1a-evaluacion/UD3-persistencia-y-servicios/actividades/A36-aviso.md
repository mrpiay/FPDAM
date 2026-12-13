# PMDM · A36 · `aviso`

**Para descargar:** el [proyecto terminado](A36-aviso.zip), la carpeta `aviso`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`aviso`** tiene un botón, **Avisarme en 10 segundos**. Al pulsarlo, pide permiso para mostrar notificaciones y encarga un aviso: a los 10 segundos llega una **notificación**, `Recordatorio · Es hora de estirar las piernas`, **aunque la app esté cerrada**.

Hay dos conceptos, uno detrás de otro ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)):

- **la notificación**: va en un **canal**, que la persona puede silenciar, y desde Android 13 necesita el permiso **`POST_NOTIFICATIONS`**, que es peligroso: se pide mientras se usa la app ([apartado 6](../apuntes.md#6-permisos));
- **el segundo plano**: lo que tiene que hacerse más tarde, aunque la app se cierre, se encarga a **WorkManager**. Android guarda el encargo y lo ejecuta cuando toca.

Las piezas están en su propio archivo, `Aviso.kt`: si se puede avisar, mostrar el aviso, el trabajo de segundo plano y el encargo. La pantalla solo las usa.

Se da por hecho lo visto en [`ubicacion`](A35-ubicacion.md) sobre los permisos. El proyecto terminado está hecho con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, WorkManager 2.11.2
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al pulsar **Avisarme en 10 segundos** pasa esto, siempre en este orden:

1. **¿Se puede avisar?** Si ya hay permiso (o el móvil tiene un Android anterior al 13), se sigue en el paso 3.
2. **Si no, se pide:** sale el diálogo del sistema. Si la persona lo deniega, la pantalla dice `Sin permiso de notificaciones` y ahí termina.
3. **Se encarga el aviso a WorkManager**, para dentro de 10 segundos, y la pantalla dice `Aviso programado: llega en 10 segundos`.
4. **A los 10 segundos, Android ejecuta el trabajo** en segundo plano, con la app abierta o cerrada: crea el canal si no existe y muestra la notificación.

```
botón ──► ¿permiso? ──no──► diálogo ──denegado──► Sin permiso de notificaciones
             │                 │
             sí             concedido
             └────────┬────────┘
                      ▼
       encargar a WorkManager (10 s) ──► Aviso programado
                      ⋮  10 segundos, con la app abierta o cerrada
                      ▼
       AvisoWorker.doWork ──► mostrarAviso ──► notificación
```

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto** de la pantalla; después, la **pieza** que muestra la notificación y el **detalle** de pedir el permiso y mostrarla al momento; al final, el encargo a WorkManager, para que llegue más tarde.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `aviso` y su permiso

**Qué se consigue.** El proyecto `aviso`, con el permiso de notificaciones en el manifiesto.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). El tema se llama `AvisoTheme`.
- `POST_NOTIFICATIONS` se declara en el manifiesto, como todos los permisos; como es peligroso, además se pedirá en la pantalla ([apartado 6](../apuntes.md#6-permisos)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `aviso`, Package name `dam.aviso`, Save location `C:\dam\pmdm\aviso`.
2. En `app/src/main/AndroidManifest.xml`, debajo de la primera etiqueta, `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
   ```

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**, y la línea del permiso está en el manifiesto, fuera de `<application>`.

---

## Paso 2 · El esqueleto: el botón y el texto

**Qué se consigue.** La pantalla con el botón y el texto que dice qué ha pasado.

**Lo que hay que saber.**

- `PantallaAviso` se lee de arriba abajo: el botón y el texto. `avisar` es una función local que, de momento, solo cambia el texto ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)).

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.aviso`), por el del desplegable, y añade los `import` con **Alt + Intro**.

<details>
<summary><code>app/src/main/java/dam/aviso/MainActivity.kt</code></summary>

```kotlin
// aviso: una notificación que llega a los 10 segundos, aunque se cierre la app
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            AvisoTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaAviso(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla: el botón y un texto que dice qué ha pasado
@Composable
fun PantallaAviso(modifier: Modifier = Modifier) {
    var texto by rememberSaveable { mutableStateOf("") }

    // provisional: el paso 4 muestra la notificación
    fun avisar() {
        texto = "Aquí saldrá el aviso"
    }

    Column(modifier = modifier.padding(16.dp)) {
        Button(onClick = { avisar() }) {
            Text("Avisarme ahora")
        }
        Text(texto)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var texto by rememberSaveable { mutableStateOf("") }` | El texto que dice qué ha pasado |
| `fun avisar()` | Lo que hace el botón; de momento, solo cambia el texto |

2. Pulsa ▶ y pulsa el botón.

**Comprueba que…** al pulsar **Avisarme ahora**, debajo sale `Aquí saldrá el aviso`.

---

## Paso 3 · La pieza: el permiso y la notificación

**Qué se consigue.** `Aviso.kt`, con dos funciones: `puedeAvisar`, que dice si hay permiso, y `mostrarAviso`, que muestra la notificación en su canal.

**Lo que hay que saber.**

- **`puedeAvisar`**: antes de Android 13 (API 33) las notificaciones no necesitan permiso; desde el 13, se pregunta con `ContextCompat.checkSelfPermission`, como en `ubicacion` ([apartado 6](../apuntes.md#6-permisos)).
- **El canal:** desde Android 8, cada notificación va en un canal, con un identificador (`"avisos"`), un nombre que ve la persona (`Avisos`) y una importancia. `createNotificationChannel` lo crea la primera vez; si ya existe, no hace nada ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)).
- **La notificación** se construye con `NotificationCompat.Builder`, en ese canal: un icono pequeño (el de la app), un título y un texto. `notify(1, …)` la muestra; el 1 es su número: otra con el mismo número sustituye a la anterior.
- `@SuppressLint("MissingPermission")` calla el aviso de Android Studio: la pantalla comprueba el permiso antes de llamar.
- Las clases `…Compat` están en *core-ktx*, que el asistente ya pone: no hace falta ninguna biblioteca.

**Qué hay que hacer.**

Crea en `dam.aviso` el archivo `Aviso` (*New > Kotlin Class/File* → **File**). Debajo de la línea `package`, pega el contenido del desplegable y añade los `import`. Si `Manifest` ofrece varias, elige `android.Manifest`; si `R`, `dam.aviso.R`.

<details>
<summary><code>puedeAvisar</code> y <code>mostrarAviso</code>, en <code>Aviso.kt</code></summary>

```kotlin
// ¿Se pueden mostrar notificaciones? Antes de Android 13 (API 33) no hace falta pedir permiso
fun puedeAvisar(context: Context): Boolean =
    Build.VERSION.SDK_INT < 33 || ContextCompat.checkSelfPermission(
        context, Manifest.permission.POST_NOTIFICATIONS
    ) == PackageManager.PERMISSION_GRANTED

// Muestra la notificación en el canal «Avisos», que se crea si no existe. El permiso se comprueba antes
@SuppressLint("MissingPermission")
fun mostrarAviso(context: Context) {
    val gestor = NotificationManagerCompat.from(context)
    val canal = NotificationChannelCompat.Builder("avisos", NotificationManagerCompat.IMPORTANCE_DEFAULT)
        .setName("Avisos")
        .build()
    gestor.createNotificationChannel(canal)
    val notificacion = NotificationCompat.Builder(context, "avisos")
        .setSmallIcon(R.drawable.ic_launcher_foreground)
        .setContentTitle("Recordatorio")
        .setContentText("Es hora de estirar las piernas")
        .build()
    gestor.notify(1, notificacion)
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Build.VERSION.SDK_INT < 33 \|\| …` | Antes de Android 13, siempre se puede; después, solo con permiso |
| `NotificationChannelCompat.Builder("avisos", …).setName("Avisos")` | El canal, con su identificador y su nombre |
| `gestor.createNotificationChannel(canal)` | Lo crea si no existe |
| `NotificationCompat.Builder(context, "avisos")` | Una notificación en ese canal |
| `gestor.notify(1, notificacion)` | La muestra, con el número 1 |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 4 · El detalle: pedir el permiso y avisar al momento

**Qué se consigue.** El botón pide el permiso, si hace falta, y muestra la notificación enseguida.

**Lo que hay que saber.**

- **El lanzador**, como en `ubicacion`, pero de un solo permiso: `ActivityResultContracts.RequestPermission()`, y la respuesta es un `Boolean`, `concedido` ([apartado 6](../apuntes.md#6-permisos)).
- Al pulsar, si `puedeAvisar`, se avisa directamente; si no, se pide el permiso y se avisa solo si se concede. Si se deniega, la app lo dice y sigue funcionando.

**Qué hay que hacer.**

1. En `MainActivity.kt`, sustituye `PantallaAviso` por la del desplegable y añade los `import`. Si `Manifest` ofrece varias, elige `android.Manifest`.

<details>
<summary><code>PantallaAviso</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: el botón y un texto que dice qué ha pasado
@Composable
fun PantallaAviso(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var texto by rememberSaveable { mutableStateOf("") }

    // Con el permiso: se muestra el aviso ya (el paso 5 lo encarga para más tarde)
    fun avisar() {
        mostrarAviso(context)
        texto = "Aviso mostrado"
    }

    // El lanzador muestra el diálogo del permiso de notificaciones y recibe la respuesta
    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { concedido ->
        if (concedido) avisar() else texto = "Sin permiso de notificaciones"
    }

    Column(modifier = modifier.padding(16.dp)) {
        Button(onClick = {
            if (puedeAvisar(context)) avisar() else pedirPermiso.launch(Manifest.permission.POST_NOTIFICATIONS)
        }) {
            Text("Avisarme ahora")
        }
        Text(texto)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { concedido -> … }` | El lanzador del diálogo y qué hacer con la respuesta |
| `if (puedeAvisar(context)) avisar() else pedirPermiso.launch(…)` | Con permiso, avisa; sin él, lo pide |
| `mostrarAviso(context)` | La notificación, al momento |

2. Pulsa ▶ y pulsa **Avisarme ahora**; en el diálogo, **Allow**. Desliza desde arriba para ver las notificaciones.
3. Mantén pulsado el icono de la app → **App info** → **Permissions** → **Notifications** → **Don't allow**. Vuelve a la app y pulsa el botón; si sale el diálogo, **Don't allow**. Después, vuelve a permitirlas desde el mismo sitio.

**Comprueba que…**

- la primera vez sale el diálogo; al permitir, la pantalla dice `Aviso mostrado` y en la barra de arriba aparece el icono: al deslizar, `Recordatorio` · `Es hora de estirar las piernas`;
- la segunda vez ya no sale el diálogo;
- sin permiso, la pantalla dice `Sin permiso de notificaciones`, no llega nada y la app sigue abierta.

---

## Paso 5 · Más tarde: el trabajo de WorkManager

**Qué se consigue.** El aviso se encarga a WorkManager y llega a los 10 segundos, aunque se cierre la app.

**Lo que hay que saber.**

- **El trabajo** es una clase que hereda de **`Worker`**: Android llama a su `doWork` cuando toca, en segundo plano, aunque la app no esté abierta. Devuelve `Result.success()` si ha ido bien ([apartado 9](../apuntes.md#9-notificaciones-y-segundo-plano)).
- **El encargo** es una petición de una vez, `OneTimeWorkRequestBuilder<AvisoWorker>()`, con un retraso, `setInitialDelay(segundos, TimeUnit.SECONDS)`. `WorkManager.getInstance(context).enqueue(…)` se la da a Android, que la guarda: si la app se cierra, el encargo sigue.
- `avisar` ya no muestra el aviso: lo encarga. El lanzador y el botón no cambian, salvo el texto.
- **La biblioteca.** WorkManager es *work-runtime*, de Jetpack, que se añade con el asistente *Project Structure*.

**Qué hay que hacer.**

1. Abre *File > Project Structure… > Dependencies*, elige el módulo **app** y, en *Declared Dependencies*, pulsa **+** > **Library Dependency**. Escribe `androidx.work:work-runtime`, pulsa **Search**, elige la versión **2.11.2** y pulsa **OK**. Pulsa **OK** en *Project Structure*.
2. Al final de `Aviso.kt`, añade lo del desplegable y los `import`. Si `Result` ofrece varias, no importes ninguna: es la de `Worker`.

<details>
<summary><code>AvisoWorker</code> y <code>programarAviso</code>, en <code>Aviso.kt</code></summary>

```kotlin
// El trabajo que Android hace en segundo plano cuando llega la hora: mostrar el aviso
class AvisoWorker(context: Context, params: WorkerParameters) : Worker(context, params) {
    override fun doWork(): Result {
        mostrarAviso(applicationContext)
        return Result.success()
    }
}

// Encarga a WorkManager el aviso dentro de unos segundos: llega aunque se cierre la app
fun programarAviso(context: Context, segundos: Long) {
    val trabajo = OneTimeWorkRequestBuilder<AvisoWorker>()
        .setInitialDelay(segundos, TimeUnit.SECONDS)
        .build()
    WorkManager.getInstance(context).enqueue(trabajo)
}
```

</details>

3. En `MainActivity.kt`, sustituye `PantallaAviso` por la del desplegable.

<details>
<summary><code>PantallaAviso</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: el botón y un texto que dice qué ha pasado
@Composable
fun PantallaAviso(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var texto by rememberSaveable { mutableStateOf("") }

    // Con el permiso: se encarga el aviso para dentro de 10 segundos
    fun avisar() {
        programarAviso(context, 10)
        texto = "Aviso programado: llega en 10 segundos"
    }

    // El lanzador muestra el diálogo del permiso de notificaciones y recibe la respuesta
    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { concedido ->
        if (concedido) avisar() else texto = "Sin permiso de notificaciones"
    }

    Column(modifier = modifier.padding(16.dp)) {
        Button(onClick = {
            if (puedeAvisar(context)) avisar() else pedirPermiso.launch(Manifest.permission.POST_NOTIFICATIONS)
        }) {
            Text("Avisarme en 10 segundos")
        }
        Text(texto)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `class AvisoWorker(…) : Worker(context, params)` | El trabajo de segundo plano |
| `override fun doWork(): Result` | Lo que hace Android cuando toca: mostrar el aviso |
| `OneTimeWorkRequestBuilder<AvisoWorker>().setInitialDelay(segundos, TimeUnit.SECONDS)` | Un encargo de una vez, con retraso |
| `WorkManager.getInstance(context).enqueue(trabajo)` | Se lo da a Android, que lo guarda |
| `programarAviso(context, 10)` | Encarga el aviso para dentro de 10 segundos |

4. Pulsa ▶ y pulsa **Avisarme en 10 segundos**. Espera, sin tocar nada.
5. Pulsa el botón otra vez y, enseguida, cierra la app desde las recientes (deslízala hacia arriba). Espera 10 segundos.

**Comprueba que…**

- en `app/build.gradle.kts` hay una línea nueva en `dependencies` con `work.runtime`;
- al pulsar, la pantalla dice `Aviso programado: llega en 10 segundos`, y a los 10 segundos llega la notificación;
- con la app cerrada, la notificación llega igual: el trabajo lo tenía guardado Android.

**Si falla…** Si la notificación tarda más de 10 segundos, es normal que se retrase un poco: WorkManager garantiza que se hace, no el segundo exacto.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No sale el diálogo del permiso | Falta el permiso en el manifiesto (paso 1), o ya se concedió o denegó: **App info** → **Permissions** |
| La app se cierra al avisar con `Bad notification` | Falta `setSmallIcon`: toda notificación necesita un icono (paso 3) |
| La pantalla dice `Aviso mostrado`, pero no llega nada | Las notificaciones de la app están desactivadas: **App info** → **Notifications** (paso 4) |
| `Unresolved reference 'Worker'` o `'WorkManager'` | Falta work-runtime: *File > Project Structure > Dependencies* (paso 5) |
| `Result` en rojo dentro de `doWork` | Se ha importado otro `Result` (`kotlin.Result`): borra ese `import` (paso 5) |
| Con la app cerrada no llega | Se cerró con **Force stop** desde **App info**: así Android cancela sus trabajos. Ciérrala desde las recientes (paso 5) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `aviso` está creado, con `POST_NOTIFICATIONS` en el manifiesto (paso 1) |  |
| El botón cambia el texto (paso 2) |  |
| `Aviso.kt` compila, con `puedeAvisar` y `mostrarAviso` (paso 3) |  |
| Con el permiso, la notificación sale al momento; sin él, `Sin permiso de notificaciones` (paso 4) |  |
| El proyecto tiene WorkManager y la notificación llega a los 10 segundos, también con la app cerrada (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Haz que el texto de la notificación diga cuántos segundos se esperaron: `Han pasado 10 segundos`.

**Pista.** `mostrarAviso` puede recibir el texto. El trabajo no conoce los segundos, pero el encargo puede llevar datos: `setInputData(workDataOf("segundos" to segundos))`, y dentro de `doWork`, `inputData.getLong("segundos", 0)`.

**Debe salir**, a los 10 segundos, la notificación `Recordatorio` · `Han pasado 10 segundos`.

<details>
<summary>Solución</summary>

En `Aviso.kt`, `mostrarAviso` recibe el texto y lo usa en `setContentText(texto)`:

```kotlin
fun mostrarAviso(context: Context, texto: String) {
```

El trabajo lee el dato y escribe el texto:

```kotlin
    override fun doWork(): Result {
        val segundos = inputData.getLong("segundos", 0)
        mostrarAviso(applicationContext, "Han pasado $segundos segundos")
        return Result.success()
    }
```

Y el encargo lleva el dato:

```kotlin
    val trabajo = OneTimeWorkRequestBuilder<AvisoWorker>()
        .setInitialDelay(segundos, TimeUnit.SECONDS)
        .setInputData(workDataOf("segundos" to segundos))
        .build()
```

- El trabajo se ejecuta más tarde, quizá con la app cerrada: no puede leer variables de la pantalla. Lo que necesita viaja con el encargo, en sus datos de entrada.

</details>

---

## Más práctica

### 1. Silenciar el canal

Mantén pulsado el icono de `aviso` → **App info** → **Notifications** y desactiva solo el canal **Avisos**. Pulsa el botón y espera 10 segundos. Después, vuelve a activarlo.

<details>
<summary>Explicación</summary>

La pantalla dice `Aviso programado`, y WorkManager ejecuta el trabajo igual, pero no se ve ninguna notificación: la persona ha silenciado ese canal. Los canales dejan a quien usa la app elegir qué avisos quiere, sin quitar el permiso entero.

</details>

### 2. Más tarde, de verdad

En `PantallaAviso`, cambia `programarAviso(context, 10)` por `programarAviso(context, 120)`. Pulsa el botón, cierra la app desde las recientes y, en el emulador, abre otras apps durante esos dos minutos. Después, déjalo como estaba.

<details>
<summary>Explicación</summary>

La notificación llega a los dos minutos, o un poco después. Durante ese tiempo, la app no estaba abierta: el trabajo lo tenía guardado Android. Para un recordatorio de verdad, el retraso sería de horas o de días, con `TimeUnit.HOURS` o `TimeUnit.DAYS`.

</details>

---

## Para ampliar

- **Trabajos que se repiten:** `PeriodicWorkRequestBuilder` repite el trabajo cada cierto tiempo, como mínimo cada 15 minutos. Con `setConstraints` se pone una condición: solo con Wi-Fi, solo cargando.
- **Abrir la app al tocar la notificación:** `setContentIntent` con un `PendingIntent` de la actividad.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
