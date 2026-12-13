# PMDM · A31 · `almacen`

**Para descargar:** el [proyecto terminado](A31-almacen.zip), la carpeta `almacen`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`almacen`** es una lista de notas: se escribe una, se pulsa **Añadir** y aparece debajo, con el número de notas guardadas encima de la lista. Las notas se guardan en una **base de datos del móvil**, con **Room**: al cerrar la app y volver a abrirla, siguen ahí.

El concepto es uno: la **persistencia en una base de datos**. Lo que está en el estado de la pantalla (UD2) se pierde al cerrar la app; lo que se guarda en la base de datos, no ([apartado 1](../apuntes.md#1-lo-que-se-guarda-en-el-móvil)). La base de datos es una pieza en su propio archivo, `NotasBd.kt`, que sabe guardar una nota y leerlas todas; un ViewModel, `NotasViewModel`, la usa, y la pantalla solo lee el ViewModel. No se borran ni se editan notas: solo se añaden y se leen.

Se da por hecho lo visto en la UD2: el estado, los componentes y el ViewModel de [`giro`](../../UD2-aplicaciones-e-interfaces/actividades/A22-giro.md). El proyecto terminado está hecho con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Room 2.8.4, KSP 2.3.4
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al añadir una nota pasa esto, siempre en este orden:

1. **Se pulsa Añadir.** El ViewModel pide a la base de datos que **inserte** la nota: una fila nueva en la tabla `notas`. Como tarda, se hace en una corrutina, sin bloquear la pantalla ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)).
2. **La consulta avisa.** La consulta de Room que lee las notas devuelve un `Flow`: al cambiar la tabla, emite sola la lista nueva.
3. **La pantalla se vuelve a dibujar** con lo leído: lo que se ve es siempre lo que hay guardado.

Al abrir la app, solo pasan los pasos 2 y 3: se leen las notas guardadas y se dibujan.

```
Añadir ──► insertar en notas.db ──► el Flow emite la lista nueva ──► se vuelve a dibujar
abrir la app ─────────────────────► el Flow emite lo guardado ─────► se vuelve a dibujar
```

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto** de la pantalla, con las notas en la memoria, para ver el problema; después, la **pieza** que lo resuelve, la base de datos; al final, el **detalle** de conectar la pantalla con ella a través del ViewModel.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `almacen`

**Qué se consigue.** El proyecto `almacen`, vacío, como lo deja el asistente.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). El tema se llama `AlmacenTheme`.
- Las bibliotecas de Room no hacen falta todavía: se añaden en el paso 3, cuando se usan.

**Qué hay que hacer.**

Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `almacen`, Package name `dam.almacen`, Save location `C:\dam\pmdm\almacen`.

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto: la pantalla de las notas

**Qué se consigue.** La pantalla completa, con las notas guardadas en la memoria, para ver qué pasa al cerrar la app.

**Lo que hay que saber.**

- La pantalla, `PantallaNotas`, se lee de arriba abajo: el campo con **Añadir** (`CampoNota`), cuántas notas hay y la lista (`ListaNotas`). Cada pieza es un composable con nombre, como en la UD2 ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)).
- `CampoNota` guarda lo que se está escribiendo en `rememberSaveable` y **avisa** con `onAnadir` al pulsar; no sabe dónde acaba la nota.
- **Añadir** está desactivado (`enabled = texto.isNotBlank()`) mientras el campo está vacío.
- Las notas se guardan, de momento, con `remember`: viven en la memoria de la app y se pierden al cerrarla ([apartado 1](../apuntes.md#1-lo-que-se-guarda-en-el-móvil)).

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.almacen`), por el del desplegable, y añade los `import` con **Alt + Intro**. Si `items` ofrece varias, elige `androidx.compose.foundation.lazy.items`.

<details>
<summary><code>app/src/main/java/dam/almacen/MainActivity.kt</code></summary>

```kotlin
// almacen: notas que siguen ahí al cerrar la app
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            AlmacenTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaNotas(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla, de arriba abajo: el campo con Añadir, cuántas hay y la lista
@Composable
fun PantallaNotas(modifier: Modifier = Modifier) {
    var notas by remember { mutableStateOf(listOf<String>()) } // provisional: el paso 4 las lee de la base de datos
    Column(modifier = modifier.padding(16.dp)) {
        CampoNota(onAnadir = { texto -> notas = notas + texto })
        Text("Notas guardadas: ${notas.size}")
        ListaNotas(notas = notas)
    }
}

// El campo y el botón Añadir, activo solo con texto; avisa con el texto escrito
@Composable
fun CampoNota(onAnadir: (String) -> Unit) {
    var texto by rememberSaveable { mutableStateOf("") }
    Row(verticalAlignment = Alignment.CenterVertically) {
        OutlinedTextField(
            value = texto,
            onValueChange = { texto = it },
            label = { Text("Nota") },
            modifier = Modifier.weight(1f)
        )
        Button(
            enabled = texto.isNotBlank(),
            onClick = {
                onAnadir(texto)
                texto = ""
            }
        ) {
            Text("Añadir")
        }
    }
}

// Una fila por nota
@Composable
fun ListaNotas(notas: List<String>) {
    LazyColumn {
        items(notas) { nota -> ListItem(headlineContent = { Text(nota) }) }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `PantallaNotas` | La pantalla: tres piezas, una debajo de otra |
| `var notas by remember { mutableStateOf(listOf<String>()) }` | Las notas, en la memoria: provisional |
| `CampoNota(onAnadir = { texto -> notas = notas + texto })` | Al pulsar **Añadir**, la nota se suma a la lista |
| `Button(enabled = texto.isNotBlank(), …)` | **Añadir** activo solo con texto |
| `LazyColumn { items(notas) { … } }` | Una fila por nota, como en `navegacion` |

2. Pulsa ▶. Añade `Comprar pan` y `Llamar a Ana`.
3. Cierra la app del todo: pulsa **Stop** (■, arriba). Ábrela otra vez desde su icono en el emulador.

**Comprueba que…**

- **Añadir** está gris con el campo vacío; al añadir `Comprar pan`, sale en la lista, el campo se vacía y arriba pone `Notas guardadas: 1`;
- al abrir otra vez la app desde su icono, **la lista está vacía** y pone `Notas guardadas: 0`: las notas estaban en la memoria, y al cerrar la app se han perdido.

---

## Paso 3 · La pieza: la entidad, el DAO y la base de datos

**Qué se consigue.** `NotasBd.kt`: las tres piezas de Room, que guardan las notas en el archivo `notas.db`.

**Lo que hay que saber.**

- **La entidad** `Nota` es la tabla: `@Entity(tableName = "notas")`, y cada objeto es una fila. `@PrimaryKey(autoGenerate = true)` hace que el `id` lo ponga la base de datos ([apartado 2](../apuntes.md#2-una-base-de-datos-en-el-móvil-room)).
- **El DAO** (*Data Access Object*) `NotaDao` son las operaciones. Room escribe su código al compilar, a partir de las anotaciones: `@Insert` guarda un objeto y `@Query` ejecuta el SQL (*Structured Query Language*) que lleva.
- `insertar` es `suspend`: se llama desde una corrutina ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)). `todas` devuelve un **`Flow`**: no da la lista una vez, sino cada vez que cambia la tabla.
- **La base de datos** `NotasBd` une la entidad y el DAO. `obtener` la crea la primera vez y después devuelve la misma: una sola para toda la app.
- **Las bibliotecas.** Room son dos bibliotecas que van dentro de la app, `room-runtime` y `room-ktx`, y una tercera, `room-compiler`, que solo se usa al compilar: escribe el código del DAO y de la base de datos. La ejecuta **KSP** (*Kotlin Symbol Processing*), un **plugin** de Gradle. Las bibliotecas se añaden con el asistente *Project Structure*, que las escribe en `gradle/libs.versions.toml` (el catálogo de versiones) y en `app/build.gradle.kts`. El asistente no añade plugins: las tres líneas de KSP son lo único que se escribe a mano.

**Qué hay que hacer.**

1. **El plugin KSP.** En `gradle/libs.versions.toml` (*Gradle Scripts*), al final de `[versions]`, añade `ksp = "2.3.4"`, y al final de `[plugins]`:

   ```toml
   ksp = { id = "com.google.devtools.ksp", version.ref = "ksp" }
   ```

   En el `build.gradle.kts` de la raíz (*build.gradle.kts (Project: almacen)*), dentro de `plugins { }`, al final, `alias(libs.plugins.ksp) apply false`; y en `app/build.gradle.kts` (*Module :app*), dentro de `plugins { }`, al final, `alias(libs.plugins.ksp)`. Pulsa **Sync Now**.
2. **Las bibliotecas.** Abre *File > Project Structure… > Dependencies*, elige el módulo **app** y, en *Declared Dependencies*, pulsa **+** > **Library Dependency**. Escribe `androidx.room:room-runtime`, pulsa **Search**, elige la versión **2.8.4** y pulsa **OK**.
3. Repite el punto 2 con `androidx.room:room-ktx`, también en la versión 2.8.4. Después, con `androidx.room:room-compiler`, en la 2.8.4 y, en *Configuration*, **ksp**. Al final, pulsa **OK** en *Project Structure*: Android Studio sincroniza el proyecto.
4. Crea en `dam.almacen` el archivo `NotasBd` (*New > Kotlin Class/File* → **File**). Debajo de la línea `package`, pega el contenido del desplegable y añade los `import`. Si `Query` ofrece varias, elige `androidx.room.Query`; si `Flow`, `kotlinx.coroutines.flow.Flow`.

<details>
<summary><code>app/src/main/java/dam/almacen/NotasBd.kt</code></summary>

```kotlin
// La entidad: la tabla «notas»; cada objeto Nota es una fila
@Entity(tableName = "notas")
data class Nota(
    @PrimaryKey(autoGenerate = true) val id: Int = 0, // el id lo pone la base de datos
    val texto: String
)

// El DAO: las operaciones con la tabla
@Dao
interface NotaDao {
    @Insert
    suspend fun insertar(nota: Nota)

    // Un Flow: avisa con la lista nueva cada vez que cambia la tabla
    @Query("SELECT * FROM notas ORDER BY id")
    fun todas(): Flow<List<Nota>>
}

// La base de datos: el archivo notas.db, con una sola instancia para toda la app
@Database(entities = [Nota::class], version = 1, exportSchema = false)
abstract class NotasBd : RoomDatabase() {
    abstract fun notaDao(): NotaDao

    companion object {
        @Volatile private var instancia: NotasBd? = null

        fun obtener(context: Context): NotasBd =
            instancia ?: synchronized(this) {
                instancia ?: Room.databaseBuilder(context, NotasBd::class.java, "notas.db")
                    .build()
                    .also { instancia = it }
            }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `@Entity(tableName = "notas") data class Nota(…)` | La tabla `notas`: un objeto `Nota` por fila |
| `@PrimaryKey(autoGenerate = true) val id: Int = 0` | La clave; con 0, la base de datos pone la siguiente |
| `@Insert suspend fun insertar(nota: Nota)` | Guarda una nota, en una corrutina |
| `@Query("SELECT * FROM notas ORDER BY id") fun todas(): Flow<List<Nota>>` | Todas las notas, y otra vez cada vez que cambie la tabla |
| `@Database(entities = [Nota::class], version = 1, …)` | La base de datos, con su tabla |
| `instancia ?: synchronized(this) { … }` | Si ya existe, la misma; si no, la crea con `Room.databaseBuilder` |

**Comprueba que…**

- en `app/build.gradle.kts` hay tres líneas nuevas en `dependencies`, dos con `implementation` y una con `ksp`, que puso el asistente;
- *Build > Make Project* termina con `BUILD SUCCESSFUL`. Si Room no entiende algo de las anotaciones, el error sale aquí, al compilar. En el emulador no cambia nada: la base de datos existe, pero la pantalla todavía no la usa.

**Si falla…** Si el *sync* dice `Plugin [id: 'com.google.devtools.ksp'] was not found`, falta una de las tres líneas del plugin. Si en *Configuration* no sale **ksp**, el plugin no está aplicado en `app/build.gradle.kts`: añade su línea, **Sync Now**, y repite el punto 3.

---

## Paso 4 · El detalle: el ViewModel y la pantalla conectada

**Qué se consigue.** Las notas pasan de `remember` a la base de datos, a través de un ViewModel: al cerrar la app y volver a abrirla, siguen ahí.

**Lo que hay que saber.**

- `NotasViewModel` es un **`AndroidViewModel`**: recibe la aplicación, que hace falta para abrir la base de datos ([apartado 2](../apuntes.md#2-una-base-de-datos-en-el-móvil-room)). `viewModel()` lo crea igual que el de `giro`.
- `notas` es el `Flow` del DAO convertido en un **`StateFlow`** con `stateIn`: siempre tiene un valor (al principio, `emptyList()`) y la pantalla lo lee con `collectAsState()`, como el `uiState` de `giro`. `map` se queda con el texto de cada `Nota`.
- `anadir` inserta en una corrutina, con `viewModelScope.launch`: no vuelve a leer, porque el `Flow` avisa solo.
- La pantalla ya no guarda las notas: las lee del ViewModel y le pasa `viewModel::anadir` como aviso. `CampoNota` y `ListaNotas` no cambian.
- **La biblioteca de `viewModel()`** es la de `giro`: sobre `viewModel()`, **Alt + Intro** propone *Add dependency on androidx.lifecycle:lifecycle-viewmodel-compose*.

**Qué hay que hacer.**

1. Crea en `dam.almacen` el archivo `NotasViewModel` con el contenido del desplegable, debajo de la línea `package`, y añade los `import`. Si `map` ofrece varias, elige `kotlinx.coroutines.flow.map`.

<details>
<summary><code>app/src/main/java/dam/almacen/NotasViewModel.kt</code></summary>

```kotlin
// Lee y guarda las notas. Es un AndroidViewModel: abrir la base de datos necesita la aplicación
class NotasViewModel(application: Application) : AndroidViewModel(application) {
    private val dao = NotasBd.obtener(application).notaDao()

    // Las notas guardadas, como estado para la pantalla: cambian solas cuando cambia la tabla
    val notas: StateFlow<List<String>> = dao.todas()
        .map { filas -> filas.map { it.texto } }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    // Guarda una nota en una corrutina: la base de datos no se usa desde el hilo principal
    fun anadir(texto: String) {
        viewModelScope.launch { dao.insertar(Nota(texto = texto)) }
    }
}
```

</details>

2. En `MainActivity.kt`, sustituye `PantallaNotas` por la del desplegable. Sobre `viewModel()`, **Alt + Intro** › *Add dependency on androidx.lifecycle…*; después, los `import` que falten. Los de `remember` quedan en gris y se quitan con **Ctrl + Alt + O**.

<details>
<summary><code>PantallaNotas</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla, de arriba abajo: el campo con Añadir, cuántas hay y la lista.
// Las notas vienen de la base de datos, a través del ViewModel
@Composable
fun PantallaNotas(modifier: Modifier = Modifier, viewModel: NotasViewModel = viewModel()) {
    val notas by viewModel.notas.collectAsState()
    Column(modifier = modifier.padding(16.dp)) {
        CampoNota(onAnadir = viewModel::anadir)
        Text("Notas guardadas: ${notas.size}")
        ListaNotas(notas = notas)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `class NotasViewModel(application: Application) : AndroidViewModel(application)` | El ViewModel, con la aplicación para abrir la base de datos |
| `dao.todas().map { … }.stateIn(…)` | Las notas guardadas, como estado que cambia solo |
| `viewModelScope.launch { dao.insertar(Nota(texto = texto)) }` | Guarda en una corrutina |
| `val notas by viewModel.notas.collectAsState()` | La pantalla lee el estado y se vuelve a dibujar cuando cambia |
| `CampoNota(onAnadir = viewModel::anadir)` | El aviso de **Añadir** sube al ViewModel |

3. Pulsa ▶. Añade `Comprar pan` y `Llamar a Ana`.
4. Cierra la app del todo: pulsa **Stop** (■). Ábrela otra vez desde su icono en el emulador.

**Comprueba que…**

- la primera vez, la lista está vacía y pone `Notas guardadas: 0`;
- al añadir `Comprar pan`, sale en la lista y pone `Notas guardadas: 1`;
- al abrirla desde el icono, **siguen las dos notas** y pone `Notas guardadas: 2`: ahora salen de `notas.db`.

**Si falla…** Si la app se cierra al añadir con `Cannot access database on the main thread`, se ha llamado a `dao.insertar` fuera de `viewModelScope.launch`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `Plugin [id: 'com.google.devtools.ksp'] was not found` | Falta una de las tres líneas del plugin: el `toml` o uno de los dos `build.gradle.kts` (paso 3) |
| `Unresolved reference 'Entity'` o `'Room'` | Faltan las bibliotecas de Room: *File > Project Structure > Dependencies* (paso 3) |
| La app se cierra al abrirla con `NotasBd_Impl does not exist` | Falta `room-compiler` con la configuración **ksp**: sin él, nadie escribe el código de la base de datos (paso 3) |
| `Unresolved reference 'viewModel'` | Falta la biblioteca: **Alt + Intro** › *Add dependency on androidx.lifecycle…*, o *File > Project Structure > Dependencies* (paso 4) |
| `Cannot access database on the main thread` | `dao.insertar` está fuera de `viewModelScope.launch` (paso 4) |
| La nota sale en la lista, pero al cerrar y abrir desaparece | La pantalla sigue con `remember`: sustituye `PantallaNotas` por la del paso 4 |
| Las notas no se actualizan al añadir | `todas()` no devuelve un `Flow`, o la pantalla no usa `collectAsState()` (pasos 3 y 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `almacen` está creado (paso 1) |  |
| Con `remember`, las notas se añaden, pero al cerrar y abrir la app se pierden (paso 2) |  |
| El proyecto tiene el plugin KSP y las tres bibliotecas de Room, y `NotasBd.kt` compila (paso 3) |  |
| `NotasViewModel.kt` existe y la pantalla lo usa (paso 4) |  |
| En el emulador, `Comprar pan` se añade y sigue al cerrar y abrir la app (paso 4) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Añade un botón **Borrar todas**, debajo de la lista, que borre todas las notas de la base de datos.

**Pista.** Hace falta una operación más en el DAO. En SQL, `DELETE FROM notas` borra todas las filas. Después, el flujo es el mismo de siempre: el ViewModel no tiene que volver a leer.

**Debe salir**, al pulsarlo con dos notas guardadas, la lista vacía y `Notas guardadas: 0`. Al cerrar y abrir la app, sigue vacía.

<details>
<summary>Solución</summary>

En `NotasBd.kt`, dentro de `NotaDao`:

```kotlin
    @Query("DELETE FROM notas")
    suspend fun borrarTodas()
```

En `NotasViewModel.kt`:

```kotlin
    fun borrarTodas() {
        viewModelScope.launch { dao.borrarTodas() }
    }
```

Y en `PantallaNotas`, debajo de `ListaNotas(notas = notas)`:

```kotlin
        TextButton(onClick = viewModel::borrarTodas) { Text("Borrar todas") }
```

- `@Query` también sirve para borrar: Room ejecuta el SQL que lleva.
- Al cambiar la tabla, el `Flow` de `todas()` emite la lista vacía y la pantalla se vuelve a dibujar sola: el ViewModel no tiene que avisar a nadie.

</details>

---

## Más práctica

### 1. Ver la base de datos por dentro

Con `almacen` en marcha, abre en Android Studio *View > Tool Windows > App Inspection* → **Database Inspector**. Abre la tabla `notas` y añade una nota en el emulador.

<details>
<summary>Explicación</summary>

Sale la tabla `notas` del archivo `notas.db`, con sus columnas `id` y `texto` y una fila por nota. Al añadir una, aparece una fila nueva con el `id` siguiente: es la misma tabla que creó Room a partir de la entidad `Nota`.

</details>

### 2. Desinstalar la app

Con dos notas guardadas, mantén pulsado el icono de `almacen` en el emulador → **App info** → **Uninstall**. Vuelve a ejecutarla con ▶.

<details>
<summary>Explicación</summary>

La lista sale vacía: la base de datos está en la carpeta privada de la app, y Android la borra al desinstalarla. Cerrar la app no borra nada; desinstalarla, sí.

</details>

### 3. Girar el móvil

Con dos notas, escribe `A medias` en el campo sin pulsar **Añadir** y gira el emulador.

<details>
<summary>Explicación</summary>

Siguen las dos notas y `A medias`. Las notas, porque están en la base de datos y el ViewModel sobrevive al giro; el texto a medias, porque está en `rememberSaveable`. Son dos formas distintas de conservar algo: el estado de la pantalla, mientras la app está abierta, y la base de datos, también después de cerrarla.

</details>

---

## Para ampliar

- **Más operaciones:** Room tiene también `@Update` y `@Delete`, y `@Query` admite parámetros (`WHERE id = :id`).
- **Cambiar la tabla:** si se añade una columna, hay que subir la `version` de la base de datos y escribir una **migración**, que pasa los datos de la versión vieja a la nueva.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
