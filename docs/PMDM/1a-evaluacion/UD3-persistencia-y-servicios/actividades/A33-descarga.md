# PMDM · A33 · `descarga`

**Para descargar:** el [proyecto terminado](A33-descarga.zip), la carpeta `descarga`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`descarga`** descarga de Internet la lista de **tareas** de un usuario y la muestra: cuántas hay, cuántas están hechas y una fila por tarea, con `✓` si está hecha. Arriba hay tres botones, **Usuario 1**, **Usuario 2** y **Usuario 3**: al tocar uno, se descargan sus tareas. Mientras llegan, la pantalla dice `Cargando…`; después, `20 tareas, 11 hechas` y la lista, o el error si no se ha podido.

El concepto es uno: **pedir datos a un servidor con HTTP** (*Hypertext Transfer Protocol*) y mostrar los **tres estados** de la petición: cargando, error y datos ([apartado 5](../apuntes.md#5-datos-de-internet-http-y-json)). Las tareas salen de **JSONPlaceholder**, un servicio público de prueba que responde con datos inventados en JSON (*JavaScript Object Notation*), sin registro ni clave:

```
https://jsonplaceholder.typicode.com/  ← URL base
                                     users/1/todos
```

Cada respuesta es una lista de tareas, con el usuario (`userId`), un número (`id`), el título (`title`, en latín inventado) y si está hecha (`completed`). Para ver una, abre [users/1/todos](https://jsonplaceholder.typicode.com/users/1/todos) en el navegador:

```json
[
  { "userId": 1, "id": 1, "title": "delectus aut autem", "completed": false },
  { "userId": 1, "id": 2, "title": "quis ut nam facilis et officia qui", "completed": false }
]
```

La pieza, en su propio archivo, es `descargarTareas`: recibe el número del usuario y devuelve sus tareas, o lanza el error. La hace **Retrofit**, con su conversor **Gson**, que pasa el JSON a objetos de Kotlin. La pantalla solo la usa y muestra el estado.

Se da por hecho lo visto en [`almacen`](A31-almacen.md) sobre lo que tarda. El proyecto terminado está hecho con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Retrofit 3.0.0 (con converter-gson)
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al tocar un usuario pasa esto, siempre en este orden:

1. **Empieza la descarga** de sus tareas en una corrutina, sin bloquear la pantalla ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)), y la pantalla se dibuja con el estado **cargando**: `Cargando…`.
2. **Llega la respuesta del servidor**, con su código. Con **200**, el JSON se convierte en la lista de tareas; con otro código (**404**, no existe), es un error; si no llega nada (sin conexión), también.
3. **La pantalla se vuelve a dibujar** con los **datos** (cuántas, cuántas hechas y la lista) o con el **error**.

```
toque en Usuario 1 ──► GET users/1/todos ──► Cargando…
                             │
                             ├─► 200 + JSON ──► datos:  20 tareas, 11 hechas, y la lista
                             ├─► 404 ─────────► error:  código 404
                             └─► sin respuesta ► error:  sin conexión
```

Al abrir la app, se descargan las del usuario 1.

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto** de la pantalla, que dibuja los tres estados con datos de prueba; después, la **pieza** que descarga; al final, el **detalle** de lanzar la descarga y pasar de un estado a otro.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `descarga` y su permiso

**Qué se consigue.** El proyecto `descarga`, con el permiso de Internet.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). El tema se llama `DescargaTheme`.
- El permiso `INTERNET` se declara en el manifiesto. Es un permiso **normal**: se concede al instalar, sin preguntar ([apartado 6](../apuntes.md#6-permisos)). Sin él, cualquier petición falla como si no hubiera conexión.

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `descarga`, Package name `dam.descarga`, Save location `C:\dam\pmdm\descarga`.
2. En `app/src/main/AndroidManifest.xml`, debajo de la primera etiqueta, `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.INTERNET" />
   ```

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**, y en el manifiesto está la línea del permiso, fuera de `<application>`.

---

## Paso 2 · El esqueleto: los tres estados en la pantalla

**Qué se consigue.** La pantalla completa, que dibuja cada estado, con unas tareas de prueba en lugar de las descargadas.

**Lo que hay que saber.**

- **`Tarea`** es la forma de lo que llega: una `data class` con los mismos nombres que los campos del JSON (`userId`, `id`, `title`, `completed`). Va en `Descarga.kt`, el archivo de la pieza del paso 3 ([apartado 5](../apuntes.md#5-datos-de-internet-http-y-json)).
- **`Estado`** es una **`sealed interface`** con los tres casos: `Cargando`, `Error` (con el mensaje) y `Datos` (con las tareas). *Sealed* (sellada) quiere decir que no hay más casos que esos tres: un `when` que los trata todos no necesita `else`.
- La pantalla, `PantallaDescarga`, se lee de arriba abajo: los botones (`BotonesUsuario`), qué usuario se ve y lo que corresponde al estado (`ContenidoEstado`). `ListaTareas` dibuja los datos.
- De momento, el estado es siempre `Datos`, con dos tareas de prueba: así se ve cómo se dibujan los datos antes de descargarlos.

**Qué hay que hacer.**

1. Crea en `dam.descarga` el archivo `Descarga` (*New > Kotlin Class/File* → **File**) y, debajo de la línea `package`, pega:

<details>
<summary><code>app/src/main/java/dam/descarga/Descarga.kt</code>, con solo <code>Tarea</code></summary>

```kotlin
// Una tarea, como viene en el JSON: { "userId": 1, "id": 1, "title": "…", "completed": false }
data class Tarea(val userId: Int, val id: Int, val title: String, val completed: Boolean)
```

</details>

2. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.descarga`), por el del desplegable, y añade los `import` con **Alt + Intro**. Si `items` ofrece varias, elige `androidx.compose.foundation.lazy.items`.

<details>
<summary><code>app/src/main/java/dam/descarga/MainActivity.kt</code></summary>

```kotlin
// descarga: las tareas de un usuario, descargadas de Internet
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            DescargaTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaDescarga(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// Los tres estados de una descarga
sealed interface Estado {
    data object Cargando : Estado
    data class Error(val mensaje: String) : Estado
    data class Datos(val tareas: List<Tarea>) : Estado
}

// La pantalla, de arriba abajo: los botones de los usuarios, cuál se ve y lo que ha llegado
@Composable
fun PantallaDescarga(modifier: Modifier = Modifier) {
    var usuario by rememberSaveable { mutableIntStateOf(1) }
    // provisional: el paso 4 descarga las tareas de verdad
    val estado: Estado = Estado.Datos(
        listOf(Tarea(usuario, 1, "Tarea de prueba", true), Tarea(usuario, 2, "Otra tarea", false))
    )
    Column(modifier = modifier.padding(16.dp)) {
        BotonesUsuario(onElegir = { usuario = it })
        Text("Usuario $usuario")
        ContenidoEstado(estado = estado)
    }
}

// Tres botones, uno por usuario; avisa con el número elegido
@Composable
fun BotonesUsuario(onElegir: (Int) -> Unit) {
    Row {
        for (n in 1..3) {
            OutlinedButton(onClick = { onElegir(n) }) { Text("Usuario $n") }
        }
    }
}

// Lo que se ve según el estado
@Composable
fun ContenidoEstado(estado: Estado) {
    when (estado) {
        Estado.Cargando -> Text("Cargando…")
        is Estado.Error -> Text("Error: ${estado.mensaje}")
        is Estado.Datos -> ListaTareas(tareas = estado.tareas)
    }
}

// Cuántas tareas hay y cuántas están hechas, y una fila por tarea
@Composable
fun ListaTareas(tareas: List<Tarea>) {
    Text("${tareas.size} tareas, ${tareas.count { it.completed }} hechas")
    LazyColumn {
        items(tareas) { tarea ->
            ListItem(
                headlineContent = { Text(tarea.title) },
                leadingContent = { Text(if (tarea.completed) "✓" else "·") }
            )
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `sealed interface Estado { … }` | Los tres estados posibles, y ninguno más |
| `val estado: Estado = Estado.Datos(listOf(…))` | Provisional: siempre datos de prueba |
| `BotonesUsuario(onElegir = { usuario = it })` | Al tocar un botón, cambia el usuario |
| `when (estado) { … }` | Un dibujo distinto para cada estado |
| `tareas.count { it.completed }` | Cuántas tareas están hechas |

3. Pulsa ▶ y toca **Usuario 2**.

**Comprueba que…** sale `Usuario 1`, `2 tareas, 1 hechas` y las dos tareas de prueba, `Tarea de prueba` con `✓` y `Otra tarea` con `·`; al tocar **Usuario 2**, pone `Usuario 2` y las mismas tareas: todavía no se descarga nada.

---

## Paso 3 · La pieza: `descargarTareas`, con Retrofit

**Qué se consigue.** `Descarga.kt` completo: la petición al servidor, que devuelve las tareas de un usuario.

**Lo que hay que saber.**

- **Retrofit** convierte el servicio web en una **interfaz** de Kotlin: `@GET("users/{usuario}/todos")` dice la dirección, y `@Path("usuario")` pone en `{usuario}` el número que recibe la función. Retrofit escribe el código que hace la petición ([apartado 5](../apuntes.md#5-datos-de-internet-http-y-json)).
- Se crea **un solo** objeto `Retrofit` con la **URL base** (la parte común de todas las direcciones, terminada en `/`) y un **conversor**: `GsonConverterFactory` pasa el JSON a objetos `Tarea`, emparejando cada campo con la propiedad del mismo nombre.
- `descargarTareas` es `suspend`: espera la respuesta sin bloquear ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)). Si el servidor responde con un código que no es 200, lanza `HttpException`; si no hay respuesta, `IOException`.
- **Las bibliotecas.** Retrofit y su conversor Gson son dos bibliotecas, *retrofit* y *converter-gson*, que se añaden con el asistente *Project Structure*: las escribe en `gradle/libs.versions.toml` (el catálogo de versiones) y en `app/build.gradle.kts`. No necesitan ningún plugin.

**Qué hay que hacer.**

1. Abre *File > Project Structure… > Dependencies*, elige el módulo **app** y, en *Declared Dependencies*, pulsa **+** > **Library Dependency**. Escribe `com.squareup.retrofit2:retrofit`, pulsa **Search**, elige la versión **3.0.0** y pulsa **OK**.
2. Repite el punto 1 con `com.squareup.retrofit2:converter-gson`, también en la versión 3.0.0. Al final, pulsa **OK** en *Project Structure*: Android Studio sincroniza el proyecto.
3. Sustituye todo `Descarga.kt`, menos la primera línea, por el del desplegable, y añade los `import`. Si `GET` o `Path` ofrecen varias, elige las que empiezan por `retrofit2.http`.

<details>
<summary><code>app/src/main/java/dam/descarga/Descarga.kt</code></summary>

```kotlin
// Una tarea, como viene en el JSON: { "userId": 1, "id": 1, "title": "…", "completed": false }
data class Tarea(val userId: Int, val id: Int, val title: String, val completed: Boolean)

// La interfaz: cada función es una petición. Retrofit escribe el código que la hace
interface ServicioTareas {
    // GET a URL_BASE + "users/1/todos", "users/2/todos"…
    @GET("users/{usuario}/todos")
    suspend fun tareas(@Path("usuario") usuario: Int): List<Tarea>
}

// La parte común de todas las direcciones (termina en /)
private const val URL_BASE = "https://jsonplaceholder.typicode.com/"

// Un solo objeto Retrofit para toda la app, con el conversor que pasa el JSON a objetos
private val servicio: ServicioTareas = Retrofit.Builder()
    .baseUrl(URL_BASE)
    .addConverterFactory(GsonConverterFactory.create())
    .build()
    .create(ServicioTareas::class.java)

// Las tareas de un usuario. Si falla, lanza HttpException (404…) o IOException (sin conexión)
suspend fun descargarTareas(usuario: Int): List<Tarea> = servicio.tareas(usuario)
```

</details>

| Pieza | Qué hace |
|---|---|
| `@GET("users/{usuario}/todos")` | La dirección de la petición, a partir de la URL base |
| `suspend fun tareas(@Path("usuario") usuario: Int): List<Tarea>` | Pide las tareas de ese usuario; llega la lista ya convertida |
| `Retrofit.Builder().baseUrl(URL_BASE)` | Un solo objeto Retrofit, con la parte común de las direcciones |
| `.addConverterFactory(GsonConverterFactory.create())` | El conversor que pasa el JSON a objetos `Tarea` |
| `.create(ServicioTareas::class.java)` | Retrofit escribe el código de la interfaz |

**Comprueba que…** en `app/build.gradle.kts` hay dos líneas nuevas en `dependencies`, con `retrofit` y `converter.gson`, y *Build > Make Project* termina con `BUILD SUCCESSFUL`. En el emulador no cambia nada todavía.

---

## Paso 4 · El detalle: descargar y pasar de un estado a otro

**Qué se consigue.** La pantalla descarga de verdad: `Cargando…` y, después, las tareas o el error.

**Lo que hay que saber.**

- **`LaunchedEffect(usuario)`** lanza una corrutina al mostrarse la pantalla y otra vez cada vez que cambia `usuario`; si la anterior no ha terminado, la cancela ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)).
- `remember(usuario) { mutableStateOf<Estado>(Estado.Cargando) }`: al cambiar el usuario, el estado vuelve a empezar en `Cargando`.
- **`cargar`** es una pieza más: llama a `descargarTareas` dentro de un `try` y convierte lo que pase en un estado. `HttpException` trae el código (`e.code()`); `IOException` es que no ha llegado respuesta. La app no se cierra: muestra el error.
- `BotonesUsuario`, `ContenidoEstado` y `ListaTareas` no cambian.

**Qué hay que hacer.**

1. En `MainActivity.kt`, sustituye `PantallaDescarga` por las dos funciones del desplegable y añade los `import`. Si `HttpException` ofrece varias, elige `retrofit2.HttpException`; si `IOException`, `java.io.IOException`.

<details>
<summary><code>PantallaDescarga</code> y <code>cargar</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla, de arriba abajo: los botones de los usuarios, cuál se ve y lo que ha llegado.
// Cada vez que cambia el usuario, se descarga en una corrutina
@Composable
fun PantallaDescarga(modifier: Modifier = Modifier) {
    var usuario by rememberSaveable { mutableIntStateOf(1) }
    // remember(usuario): al cambiar el usuario, el estado vuelve a empezar en Cargando
    var estado by remember(usuario) { mutableStateOf<Estado>(Estado.Cargando) }
    LaunchedEffect(usuario) {
        estado = cargar(usuario)
    }
    Column(modifier = modifier.padding(16.dp)) {
        BotonesUsuario(onElegir = { usuario = it })
        Text("Usuario $usuario")
        ContenidoEstado(estado = estado)
    }
}

// Descarga y convierte el resultado en un estado: los datos o el error
suspend fun cargar(usuario: Int): Estado =
    try {
        Estado.Datos(descargarTareas(usuario))
    } catch (e: HttpException) {
        Estado.Error("código ${e.code()}")
    } catch (e: IOException) {
        Estado.Error("sin conexión")
    }
```

</details>

| Pieza | Qué hace |
|---|---|
| `var estado by remember(usuario) { mutableStateOf<Estado>(Estado.Cargando) }` | El estado; con cada usuario, vuelve a `Cargando` |
| `LaunchedEffect(usuario) { estado = cargar(usuario) }` | Descarga en una corrutina, al abrir y al cambiar de usuario |
| `Estado.Datos(descargarTareas(usuario))` | Con 200, los datos |
| `catch (e: HttpException) { Estado.Error("código ${e.code()}") }` | Con otro código, el error con su número |
| `catch (e: IOException) { Estado.Error("sin conexión") }` | Sin respuesta, el error de conexión |

2. Pulsa ▶. Toca **Usuario 2** y después **Usuario 3**.
3. En el emulador, desliza desde arriba dos veces y activa el **modo avión** (*Airplane mode*). Toca **Usuario 1**. Después, desactiva el modo avión y toca **Usuario 1** otra vez.

**Comprueba que…**

- al abrirse sale un momento `Cargando…` y después `20 tareas, 11 hechas` y la lista de títulos en latín, con `✓` en las hechas;
- con **Usuario 2**, `20 tareas, 8 hechas`; con **Usuario 3**, `20 tareas, 7 hechas`;
- en modo avión, `Error: sin conexión`, y la app sigue abierta; sin modo avión, vuelven las tareas.

**Si falla…** Si siempre sale `Error: sin conexión`, falta el permiso `INTERNET` del paso 1, o el emulador no tiene Internet: abre su navegador y comprueba que carga una página.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Siempre `Error: sin conexión` | Falta `<uses-permission android:name="android.permission.INTERNET" />` en el manifiesto (paso 1) |
| `Unresolved reference 'Retrofit'` o `'GsonConverterFactory'` | Faltan las bibliotecas: *File > Project Structure > Dependencies* (paso 3) |
| La app se cierra con `IllegalArgumentException: baseUrl must end in /` | La URL base tiene que terminar en `/` (paso 3) |
| Los títulos salen vacíos o la app se cierra al convertir | Un nombre de `Tarea` no coincide con el del JSON: tienen que ser `userId`, `id`, `title` y `completed` (paso 2) |
| `'when' expression must be exhaustive` | Falta un caso de `Estado` en el `when` de `ContenidoEstado` (paso 2) |
| Se queda en `Cargando…` | `LaunchedEffect` no asigna `estado`, o está fuera de `PantallaDescarga` (paso 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `descarga` está creado, con el permiso `INTERNET` (paso 1) |  |
| La pantalla dibuja los datos de prueba con `ListaTareas` (paso 2) |  |
| El proyecto tiene Retrofit y converter-gson, y `Descarga.kt` compila (paso 3) |  |
| En el emulador, cada usuario muestra `Cargando…` y después sus tareas (paso 4) |  |
| En modo avión sale `Error: sin conexión` y la app no se cierra (paso 4) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Añade debajo de `Usuario 1` (o el que se vea) un botón **Recargar**, que vuelva a descargar las tareas del mismo usuario.

**Pista.** `LaunchedEffect` vuelve a lanzar la descarga cuando cambia su clave. Hace falta algo que cambie al pulsar, aunque el usuario sea el mismo: un contador de recargas.

**Debe salir**, al pulsarlo, un momento `Cargando…` y otra vez las mismas tareas.

<details>
<summary>Solución</summary>

En `PantallaDescarga`, un contador más, y las dos claves en `remember` y en `LaunchedEffect`:

```kotlin
    var recargas by remember { mutableIntStateOf(0) }
    var estado by remember(usuario, recargas) { mutableStateOf<Estado>(Estado.Cargando) }
    LaunchedEffect(usuario, recargas) {
        estado = cargar(usuario)
    }
```

Y, debajo de `Text("Usuario $usuario")`:

```kotlin
        TextButton(onClick = { recargas++ }) { Text("Recargar") }
```

- `remember` y `LaunchedEffect` vuelven a empezar cuando cambia **cualquiera** de sus claves: el usuario o el número de recargas.
- El número no se muestra: solo sirve para que algo cambie al pulsar.

</details>

---

## Más práctica

### 1. Una dirección que no existe

En `Descarga.kt`, cambia `@GET("users/{usuario}/todos")` por `@GET("users/{usuario}/tareas")`. Ejecuta la app. Después, déjalo como estaba.

<details>
<summary>Explicación</summary>

Sale `Error: código 404`. El servidor sí responde, pero con el código 404, *no encontrado*: esa dirección no existe. Retrofit no intenta convertir la respuesta y lanza `HttpException`, y `cargar` lo convierte en el estado de error. Es distinto de no tener conexión: ahí no llega ninguna respuesta.

</details>

### 2. Sin el permiso

Quita del manifiesto la línea del permiso `INTERNET`, desinstala la app del emulador y ejecútala. Después, vuelve a ponerla.

<details>
<summary>Explicación</summary>

Sale `Error: sin conexión`, aunque el emulador tenga Internet. Sin el permiso, Android no deja a la app abrir conexiones, y la petición falla con `IOException`, como sin red. Por eso, si siempre sale ese error, lo primero es mirar el manifiesto.

</details>

---

## Para ampliar

- **Enviar datos:** con `@POST` y `@Body`, Retrofit envía un objeto convertido a JSON; JSONPlaceholder responde como si lo guardara, sin guardarlo.
- **kotlinx.serialization:** otro conversor de JSON, propio de Kotlin, que escribe el código de la conversión al compilar; necesita un plugin de Gradle.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
