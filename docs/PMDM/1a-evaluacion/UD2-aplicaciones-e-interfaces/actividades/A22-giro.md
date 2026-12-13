# PMDM · A22 · `giro`

**Para descargar:** el [proyecto terminado](A22-giro.zip), la carpeta `giro`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`giro`** es la pantalla de [`estrellas`](A21-estrellas.md) con dos líneas más: una dice si la pantalla está en vertical o en horizontal, y la otra, qué actividad la está dibujando (`Actividad nº 1`, `Actividad nº 2`…). Se elige una nota, se gira el móvil y la nota sigue ahí.

En `estrellas`, al girar el móvil la nota vuelve a 0 ([apartado 3](../apuntes.md#3-el-estado-y-el-redibujado)). El concepto de esta miniapp es **el ciclo de vida**: qué hace Android con la pantalla al abrirla, al girarla y al cerrarla, y dónde hay que guardar el estado para que no se pierda. Al girar, Android **destruye la actividad y crea otra**; la nota se guarda en un **ViewModel**, `GiroViewModel`, que vive fuera de la actividad y que Android conserva.

El componente `Estrellas` es el de `estrellas`, copiado tal cual. Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Lifecycle 2.11.0
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Con la nota en 4, al girar el móvil pasa esto, en este orden:

1. **Android cambia la orientación** de la pantalla.
2. **Destruye la actividad** (`onPause`, `onStop`, `onDestroy`) **y crea otra** (`onCreate`, `onStart`, `onResume`). En su `onCreate`, la actividad nueva suma uno al contador de actividades: ahora es la nº 2.
3. **La pantalla nueva pide el ViewModel** y recibe **el mismo** de antes, con la nota en 4.
4. **Se dibuja la pantalla en horizontal**, con la nota en 4 y `Actividad nº 2`.

```
girar ──► onPause, onStop, onDestroy ──► onCreate (actividad nº 2), onStart, onResume ──► viewModel(): el mismo ──► nota 4
```

El contador de actividades deja ver en la pantalla lo que hace Android: cada vez que crea una actividad, el número sube.

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto** de la pantalla, con la nota guardada como en `estrellas`, para ver el problema; después, la **pieza** que lo resuelve, el ViewModel; al final, el **detalle** de conectar la pantalla con él.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `giro` con el componente `Estrellas`

**Qué se consigue.** El proyecto `giro`, con el componente `Estrellas` de `estrellas`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). El tema se llama `GiroTheme`.
- `Estrellas.kt` se copia tal cual: recibe la nota y avisa con `onChanged`, y no depende de nada más ([apartado 2](../apuntes.md#2-componentes-reciben-datos-y-avisan)).
- Al copiar un archivo de Kotlin a otro proyecto, cambia su primera línea, el `package`.

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `giro`, Package name `dam.giro`, Save location `C:\dam\pmdm\giro`.
2. Copia el componente, en PowerShell:

   ```powershell
   cd C:\dam\pmdm
   Copy-Item estrellas\app\src\main\java\dam\estrellas\Estrellas.kt giro\app\src\main\java\dam\giro\
   ```

3. En Android Studio, abre `Estrellas.kt` y cambia la primera línea por `package dam.giro`.

**Comprueba que…** `Estrellas.kt` está en `dam.giro`, junto a `MainActivity.kt`, sin nada en rojo, y *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 2 · El esqueleto: la pantalla y el contador de actividades

**Qué se consigue.** La pantalla de `estrellas` con la orientación y el número de la actividad que la dibuja, para ver qué pasa al girar.

**Lo que hay que saber.**

- Android llama a los métodos del **ciclo de vida** de la actividad en este orden: `onCreate` (se crea), `onStart` (se ve), `onResume` (está en primer plano)… `onPause`, `onStop`, `onDestroy` (se destruye). `onCreate` se ejecuta **una vez por actividad** ([apartado 4](../apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- `actividadesCreadas` es una variable **fuera de la clase**: no es de ninguna actividad, y dura mientras la app esté abierta. Cada `onCreate` le suma uno, y así su valor dice cuántas actividades se han creado.
- `LocalConfiguration.current.orientation` es la orientación de la pantalla: `Configuration.ORIENTATION_PORTRAIT` es vertical. Al girar, cambia.
- La nota se guarda con `remember`, como en `estrellas`.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.giro`), por el del desplegable, y añade los `import` con **Alt + Intro**. Si `Configuration` ofrece varias, elige `android.content.res.Configuration`.

<details>
<summary><code>app/src/main/java/dam/giro/MainActivity.kt</code></summary>

```kotlin
// Cuántas actividades se han creado desde que se abrió la app
var actividadesCreadas = 0

// giro: el ciclo de vida de la actividad y el estado en un ViewModel
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        actividadesCreadas++
        enableEdgeToEdge()
        setContent {
            GiroTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaGiro(
                        actividad = actividadesCreadas,
                        modifier = Modifier.padding(innerPadding)
                    )
                }
            }
        }
    }
}

// La pantalla, de arriba abajo: las estrellas, la nota, la orientación y qué actividad la dibuja
@Composable
fun PantallaGiro(actividad: Int, modifier: Modifier = Modifier) {
    var nota by remember { mutableStateOf(0) } // provisional: el paso 4 la lleva al ViewModel
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Estrellas(nota = nota, onChanged = { nueva -> nota = nueva })
        Text("Nota: $nota")
        Orientacion()
        Text("Actividad nº $actividad")
    }
}

// Dice si la pantalla está en vertical o en horizontal
@Composable
fun Orientacion() {
    val vertical = LocalConfiguration.current.orientation == Configuration.ORIENTATION_PORTRAIT
    Text(if (vertical) "Pantalla en vertical" else "Pantalla en horizontal")
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var actividadesCreadas = 0` | El contador, fuera de la clase: dura mientras la app esté abierta |
| `actividadesCreadas++` | En `onCreate`, una vez por cada actividad que se crea |
| `PantallaGiro(actividad = actividadesCreadas, …)` | La pantalla recibe el número de la actividad que la dibuja |
| `Orientacion()` | Una pieza con nombre: la línea que dice la orientación |
| `LocalConfiguration.current.orientation == Configuration.ORIENTATION_PORTRAIT` | ¿Está en vertical? |

2. Pulsa ▶, toca la cuarta estrella y gira el emulador con el botón de girar de su barra lateral. Si no gira, activa **Auto-rotate** en los ajustes rápidos del emulador (desliza desde arriba).

**Comprueba que…**

- al abrirse, la pantalla dice `Nota: 0`, `Pantalla en vertical` y `Actividad nº 1`;
- al girar con la nota en 4, dice `Pantalla en horizontal` y `Actividad nº 2`, y **la nota vuelve a 0**: Android ha destruido la actividad nº 1, con su `remember`, y ha creado la nº 2.

---

## Paso 3 · La pieza: el ViewModel

**Qué se consigue.** `GiroViewModel.kt`: el estado de la pantalla, fuera de la actividad.

**Lo que hay que saber.**

- Un **ViewModel** guarda el estado de una pantalla y su lógica. Android lo conserva mientras la pantalla exista, **aunque la actividad se destruya y se vuelva a crear** al girar ([apartado 5](../apuntes.md#5-el-viewmodel-el-estado-fuera-de-la-actividad)).
- El estado se agrupa en una `data class`, `GiroUiState`: el **estado de la interfaz** (*UI State*; UI, *User Interface*). Aquí solo tiene la nota.
- El ViewModel lo guarda en un **`MutableStateFlow`** privado, `_uiState`, y lo ofrece como **`StateFlow`**, `uiState`, de solo lectura: fuera se puede leer, pero solo el ViewModel lo cambia.
- `_uiState.update { it.copy(nota = nueva) }` pone una copia del estado con la nota nueva; `copy` lo trae toda `data class`.
- La clase `ViewModel` y `MutableStateFlow` ya están en el proyecto que crea el asistente: basta con sus `import`.

**Qué hay que hacer.**

Crea en `dam.giro` el archivo `GiroViewModel` (*New > Kotlin Class/File* → **File**). Debajo de la línea `package`, pega el contenido del desplegable y añade los `import`. Si `update` ofrece varias, elige `kotlinx.coroutines.flow.update`.

<details>
<summary><code>app/src/main/java/dam/giro/GiroViewModel.kt</code></summary>

```kotlin
// El estado de la pantalla: lo que tiene que sobrevivir al giro
data class GiroUiState(val nota: Int = 0)

// Guarda el estado fuera de la actividad: Android lo conserva al girar
class GiroViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(GiroUiState())
    val uiState: StateFlow<GiroUiState> = _uiState.asStateFlow()

    fun cambiarNota(nueva: Int) {
        _uiState.update { it.copy(nota = nueva) }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `data class GiroUiState(val nota: Int = 0)` | El estado de la pantalla: la nota, que empieza en 0 |
| `class GiroViewModel : ViewModel()` | El ViewModel: hereda de `ViewModel` |
| `private val _uiState = MutableStateFlow(GiroUiState())` | El estado, que se puede cambiar, solo desde dentro |
| `val uiState: StateFlow<GiroUiState> = _uiState.asStateFlow()` | El mismo estado, de solo lectura, para la pantalla |
| `fun cambiarNota(nueva: Int)` | Lo que la pantalla puede pedir: cambiar la nota |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`. En el emulador no cambia nada: el ViewModel existe, pero la pantalla todavía no lo usa.

---

## Paso 4 · El detalle: la pantalla lee el ViewModel

**Qué se consigue.** La nota pasa de `remember` al ViewModel: al girar, se conserva.

**Lo que hay que saber.**

- `viewModel()` da el ViewModel de la pantalla: la primera vez lo crea; si la actividad se vuelve a crear, devuelve **el mismo** ([apartado 5](../apuntes.md#5-el-viewmodel-el-estado-fuera-de-la-actividad)). Va como valor por defecto de un parámetro, `viewModel: GiroViewModel = viewModel()`.
- **La biblioteca de `viewModel()`.** Esta función está en una biblioteca que el proyecto todavía no tiene, *lifecycle-viewmodel-compose*. Al escribirla sale en rojo, y aquí no basta con un `import`: con el cursor encima, **Alt + Intro** propone *Add dependency on androidx.lifecycle:lifecycle-viewmodel-compose*. Al elegirlo, Android Studio la añade a los archivos de Gradle, la descarga y escribe el `import`.
- `viewModel.uiState.collectAsState()` convierte el `StateFlow` en un estado de Compose: cuando cambia, la pantalla se vuelve a dibujar.
- `onChanged = viewModel::cambiarNota` pasa la función del ViewModel como aviso: el estado **baja** del ViewModel y el evento **sube** hasta él (flujo unidireccional de datos).
- La pantalla ya no cambia la nota: se lo pide al ViewModel. Las piezas, la orientación y el contador no cambian.

**Qué hay que hacer.**

1. Sustituye `PantallaGiro` por la del desplegable. Sobre `viewModel()`, **Alt + Intro** › *Add dependency on androidx.lifecycle…*. `collectAsState` sale en rojo hasta añadir su `import`; los de `remember` y `mutableStateOf` quedan en gris y se quitan con **Ctrl + Alt + O**.

<details>
<summary><code>PantallaGiro</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla, de arriba abajo: las estrellas, la nota, la orientación y qué actividad la dibuja.
// La nota está en el ViewModel
@Composable
fun PantallaGiro(
    actividad: Int,
    modifier: Modifier = Modifier,
    viewModel: GiroViewModel = viewModel()
) {
    val uiState by viewModel.uiState.collectAsState()
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Estrellas(nota = uiState.nota, onChanged = viewModel::cambiarNota)
        Text("Nota: ${uiState.nota}")
        Orientacion()
        Text("Actividad nº $actividad")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `viewModel: GiroViewModel = viewModel()` | El ViewModel de la pantalla: nuevo la primera vez, el mismo después de girar |
| `val uiState by viewModel.uiState.collectAsState()` | El estado del ViewModel, como estado de Compose |
| `Estrellas(nota = uiState.nota, onChanged = viewModel::cambiarNota)` | La nota baja del ViewModel; el toque sube al ViewModel |

2. Pulsa ▶. Toca la cuarta estrella y gira el emulador. Gíralo otra vez.
3. Pulsa el botón de inicio del emulador (el círculo o la barra de abajo) y vuelve a abrir la app desde las recientes.

**Comprueba que…**

- en `app/build.gradle.kts` (*Gradle Scripts*) hay una línea nueva en `dependencies` con `lifecycle.viewmodel.compose`: la puso Android Studio;
- al girar con la nota en 4, la pantalla dice `Nota: 4`, `Pantalla en horizontal` y `Actividad nº 2`: la actividad es otra, pero la nota sigue;
- al girar otra vez, `Pantalla en vertical`, `Actividad nº 3` y la nota sigue en 4;
- al ir al inicio y volver, la nota sigue en 4 y **el número de la actividad no cambia**: la actividad se ha parado (`onPause`, `onStop`) y ha vuelto (`onStart`, `onResume`), pero no se ha destruido.

**Si falla…** Si **Alt + Intro** no propone añadir la biblioteca, añádela en *File > Project Structure > Dependencies*: en el módulo `app`, **+** › *Library Dependency*, busca `lifecycle-viewmodel-compose`, elige la versión 2.11.0 y **OK**. Si al girar la nota vuelve a 0, la pantalla sigue guardándola en `remember`: sustituye `PantallaGiro` entera por la del desplegable.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| El emulador no gira | Activa **Auto-rotate** en los ajustes rápidos del emulador (desliza desde arriba) |
| `Estrellas.kt` en rojo con `package dam.estrellas` | Cambia la primera línea por `package dam.giro` (paso 1) |
| `Unresolved reference 'ViewModel'` | Falta su `import`: **Alt + Intro** › **Import** (paso 3) |
| `Unresolved reference 'viewModel'` | Falta la biblioteca: **Alt + Intro** › *Add dependency on androidx.lifecycle…*, o *File > Project Structure > Dependencies* (paso 4) |
| `Configuration.ORIENTATION_PORTRAIT` en rojo | Se importó otro `Configuration`: tiene que ser `android.content.res.Configuration` (paso 2) |
| El número de la actividad no sube al girar | `actividadesCreadas++` no está en `onCreate`, o la variable está dentro de la clase (paso 2) |
| Al girar, la nota vuelve a 0 | La pantalla no usa el ViewModel: la nota se guarda en un `remember` (paso 4) |
| `Val cannot be reassigned` | La pantalla intenta asignar la nota; con el ViewModel, se le pide con `viewModel::cambiarNota` (paso 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `giro` está creado, con `Estrellas.kt` copiado y su `package` cambiado (paso 1) |  |
| Con `remember`, al girar, la nota vuelve a 0 y el número de la actividad sube (paso 2) |  |
| `GiroViewModel.kt` existe y el proyecto compila (paso 3) |  |
| El proyecto tiene la biblioteca de `viewModel()` y, al girar, la nota sigue y el número de la actividad sube (paso 4) |  |
| Al ir al inicio y volver, el número de la actividad no cambia (paso 4) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Añade un botón **Borrar** debajo del número de la actividad, que deja la nota en 0. El botón no cambia la nota él mismo: se lo pide al ViewModel con una función nueva, `borrar`.

**Pista.** El ViewModel ya sabe cambiar la nota. En la pantalla, `Button(onClick = …) { Text("Borrar") }`.

**Debe salir**, con la nota en 4, al pulsar **Borrar**: `Nota: 0` y cinco estrellas vacías. Al girar, sigue en 0.

<details>
<summary>Solución</summary>

En `GiroViewModel.kt`, dentro de la clase:

```kotlin
    fun borrar() {
        _uiState.update { it.copy(nota = 0) }
    }
```

En `PantallaGiro`, después de `Text("Actividad nº $actividad")`:

```kotlin
        Button(onClick = viewModel::borrar) {
            Text("Borrar")
        }
```

- La pantalla no cambia el estado: avisa al ViewModel, que es el único que puede cambiarlo, porque `_uiState` es privado.
- `borrar()` también podría ser `cambiarNota(0)`. Con un nombre propio, la pantalla dice qué quiere, no cómo se hace.

</details>

---

## Más práctica

### 1. Cerrar la app

Con la nota en 4, cierra la app desde las recientes (deslízala hacia arriba) y vuelve a abrirla. ¿Qué nota tiene? ¿Qué número de actividad?

<details>
<summary>Explicación</summary>

Sale con `Nota: 0` y `Actividad nº 1`. Al cerrar la app desde las recientes, Android termina su proceso: se pierden el ViewModel y la variable `actividadesCreadas`, y al abrirla todo empieza de nuevo. El ViewModel solo sobrevive a que la actividad se vuelva a crear, como al girar. Para que los datos duren después de cerrar la app hay que guardarlos en el móvil, que es lo que se ve en la UD3.

</details>

### 2. Crear el ViewModel a mano

En `PantallaGiro`, cambia `viewModel: GiroViewModel = viewModel()` por `viewModel: GiroViewModel = GiroViewModel()`. Ejecuta, pon la nota en 4 y gira. Después déjalo como estaba.

<details>
<summary>Explicación</summary>

La nota vuelve a 0, como con `remember`. `GiroViewModel()` crea un objeto nuevo cada vez que la actividad dibuja la pantalla, y Android no lo guarda. Es `viewModel()` quien se lo pide a Android: la primera vez lo crea y lo guarda aparte; después de girar, devuelve el guardado.

</details>

---

## Para ampliar

- **Los métodos del ciclo de vida:** una actividad puede escribir los suyos (`override fun onStart() { super.onStart(); … }`), por ejemplo para parar algo al salir de la pantalla y volver a ponerlo en marcha al volver ([apartado 4](../apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
