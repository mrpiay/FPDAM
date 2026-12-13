# PMDM · A32 · `ajustes`

**Para descargar:** el [proyecto terminado](A32-ajustes.zip), la carpeta `ajustes`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`ajustes`** muestra un **peso**, un número de 1 a 5, con un botón **−** y otro **+** a los lados: `− Peso: 3 +`. Al cambiarlo, se guarda como una **preferencia** de la app, con **DataStore**: al cerrarla y volver a abrirla, el peso sigue siendo el mismo.

El concepto es uno: **recordar una preferencia**, un valor suelto con su nombre (la **clave**, `peso`). Para muchos registros está la base de datos de [`almacen`](A31-almacen.md); para un valor suelto basta una preferencia ([apartado 1](../apuntes.md#1-lo-que-se-guarda-en-el-móvil)). La pieza que lee y guarda el peso está en su propio archivo, `Ajustes.kt`; la pantalla solo la usa.

Se da por hecho lo visto en [`almacen`](A31-almacen.md). El proyecto terminado está hecho con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, DataStore 1.2.1
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al pulsar **+** pasa esto, siempre en este orden, como en `almacen`:

1. **Se pulsa +.** `FilaPeso` avisa con `onChanged(2)`, y la pantalla **guarda** el peso nuevo con la clave `peso`, en una corrutina.
2. **DataStore avisa.** La lectura del peso es un `Flow`: al cambiar las preferencias, emite solo el peso nuevo.
3. **La pantalla se vuelve a dibujar** con lo leído: `Peso: 2`.

Al abrir la app, solo pasan los pasos 2 y 3. La primera vez, la clave `peso` todavía no existe, y la lectura da el valor por defecto: 1.

```
+ ──► onChanged(2) ──► guardar peso = 2 ──► el Flow emite 2 ──► se vuelve a dibujar: Peso: 2
abrir la app ───────────────────────────► el Flow emite lo guardado ──► se vuelve a dibujar
```

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto** de la pantalla, con el peso en la memoria; después, la **pieza** que lee y guarda el peso; al final, el **detalle** de conectar la pantalla con ella.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `ajustes`

**Qué se consigue.** El proyecto `ajustes`, vacío, como lo deja el asistente.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). El tema se llama `AjustesTheme`.
- La biblioteca de DataStore se añade en el paso 3, cuando se usa ([apartado 3](../apuntes.md#3-preferencias-datastore)).

**Qué hay que hacer.**

Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `ajustes`, Package name `dam.ajustes`, Save location `C:\dam\pmdm\ajustes`.

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto: la pantalla y `FilaPeso`

**Qué se consigue.** La pantalla con la fila del peso, con el peso en la memoria, para ver qué pasa al cerrar la app.

**Lo que hay que saber.**

- `FilaPeso` es un componente: **recibe** el peso y **avisa** con `onChanged` al pulsar **−** o **+**; no lo cambia ella ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)). `TextButton(enabled = …)` desactiva **−** en el 1 y **+** en el 5.
- `PantallaAjustes` coloca la fila en el centro con un `Box` y decide qué hacer con el aviso. De momento, guarda el peso con `remember`: se pierde al cerrar la app ([apartado 1](../apuntes.md#1-lo-que-se-guarda-en-el-móvil)).

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.ajustes`), por el del desplegable, y añade los `import` con **Alt + Intro**.

<details>
<summary><code>app/src/main/java/dam/ajustes/MainActivity.kt</code></summary>

```kotlin
// ajustes: un peso que sigue ahí al cerrar la app
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            AjustesTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaAjustes(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla: la fila del peso, en el centro
@Composable
fun PantallaAjustes(modifier: Modifier = Modifier) {
    var peso by remember { mutableIntStateOf(1) } // provisional: el paso 4 lo lee de DataStore
    Box(modifier = modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        FilaPeso(peso = peso, onChanged = { nuevo -> peso = nuevo })
    }
}

// Una fila «− Peso: 3 +»: muestra el peso que recibe y avisa con onChanged (de 1 a 5)
@Composable
fun FilaPeso(peso: Int, onChanged: (Int) -> Unit) {
    Row(verticalAlignment = Alignment.CenterVertically) {
        TextButton(enabled = peso > 1, onClick = { onChanged(peso - 1) }) { Text("−") }
        Text("Peso: $peso")
        TextButton(enabled = peso < 5, onClick = { onChanged(peso + 1) }) { Text("+") }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var peso by remember { mutableIntStateOf(1) }` | El peso, en la memoria: provisional |
| `Box(…, contentAlignment = Alignment.Center)` | La fila en el centro de la pantalla |
| `FilaPeso(peso = peso, onChanged = { nuevo -> peso = nuevo })` | La fila recibe el peso; con su aviso, la pantalla lo cambia |
| `TextButton(enabled = peso > 1, onClick = { onChanged(peso - 1) })` | **−** avisa con un peso menos; en el 1, desactivado |

2. Pulsa ▶ y pulsa **+** dos veces.
3. Cierra la app del todo: pulsa **Stop** (■, arriba). Ábrela otra vez desde su icono en el emulador.

**Comprueba que…**

- al abrirse sale `Peso: 1`, con **−** desactivado; con dos **+**, `Peso: 3`;
- al abrirla otra vez desde su icono, **vuelve a `Peso: 1`**: el peso estaba en la memoria.

---

## Paso 3 · La pieza: leer y guardar el peso

**Qué se consigue.** `Ajustes.kt`: dos funciones, una que lee el peso guardado y otra que lo guarda, con DataStore.

**Lo que hay que saber.**

- `preferencesDataStore(name = "ajustes")` declara el archivo de preferencias de la app, **una vez**, fuera de cualquier función. `by` lo crea la primera vez que se usa `context.ajustes` ([apartado 3](../apuntes.md#3-preferencias-datastore)).
- Cada clave tiene su tipo: `intPreferencesKey("peso")` es una clave de un número.
- `leerPeso` no devuelve un número, sino un **`Flow<Int>`**: `data` avisa con las preferencias cada vez que cambian, y `map` se queda con el peso. Si la clave todavía no existe, `?: 1` da el valor por defecto. Es lo mismo que el `Flow` de Room en `almacen`.
- `guardarPeso` es `suspend`: `edit { }` escribe el archivo y tarda ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)).
- **La biblioteca.** DataStore es una biblioteca de Jetpack, *datastore-preferences*, que se añade con el asistente *Project Structure*: la escribe en `gradle/libs.versions.toml` (el catálogo de versiones) y en `app/build.gradle.kts`. No necesita ningún plugin.

**Qué hay que hacer.**

1. Abre *File > Project Structure… > Dependencies*, elige el módulo **app** y, en *Declared Dependencies*, pulsa **+** > **Library Dependency**. Escribe `androidx.datastore:datastore-preferences`, pulsa **Search**, elige la versión **1.2.1** y pulsa **OK**. Pulsa **OK** en *Project Structure*: Android Studio sincroniza el proyecto.
2. Crea en `dam.ajustes` el archivo `Ajustes` (*New > Kotlin Class/File* → **File**). Debajo de la línea `package`, pega el contenido del desplegable y añade los `import`. Si `map` ofrece varias, elige `kotlinx.coroutines.flow.map`; si `edit`, `androidx.datastore.preferences.core.edit`.

<details>
<summary><code>app/src/main/java/dam/ajustes/Ajustes.kt</code></summary>

```kotlin
// Las preferencias de la app: pares clave y valor, en el archivo «ajustes» del móvil
private val Context.ajustes by preferencesDataStore(name = "ajustes")

// La clave del peso: un número
private val PESO = intPreferencesKey("peso")

// El peso guardado, como Flow: avisa cada vez que cambia. 1 si todavía no hay ninguno
fun leerPeso(context: Context): Flow<Int> =
    context.ajustes.data.map { it[PESO] ?: 1 }

// Guarda el peso
suspend fun guardarPeso(context: Context, peso: Int) {
    context.ajustes.edit { it[PESO] = peso }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `private val Context.ajustes by preferencesDataStore(name = "ajustes")` | El archivo de preferencias `ajustes`, uno para toda la app |
| `private val PESO = intPreferencesKey("peso")` | La clave `peso`, de un número |
| `context.ajustes.data.map { it[PESO] ?: 1 }` | El peso, o 1, y otra vez cada vez que cambie |
| `context.ajustes.edit { it[PESO] = peso }` | Guarda el peso con esa clave |

**Comprueba que…** en `app/build.gradle.kts` hay una línea nueva en `dependencies` con `datastore.preferences`, y *Build > Make Project* termina con `BUILD SUCCESSFUL`. En el emulador no cambia nada todavía.

**Si falla…** Si al compilar sale `There are multiple DataStores active for the same file`, `preferencesDataStore` está dentro de una función: va una vez, fuera de todo.

---

## Paso 4 · El detalle: la pantalla lee y guarda el peso

**Qué se consigue.** El peso pasa de `remember` a DataStore: al cerrar la app y volver a abrirla, sigue el mismo.

**Lo que hay que saber.**

- `remember { leerPeso(context) }` crea el `Flow` una sola vez, y `collectAsState(initial = 1)` lo convierte en estado: cada vez que DataStore avisa, el peso cambia y Compose vuelve a dibujar ([apartado 3](../apuntes.md#3-preferencias-datastore)).
- `LocalContext.current` es el contexto, que DataStore necesita para encontrar su archivo.
- `rememberCoroutineScope()` da un alcance de corrutinas unido a la pantalla: `alcance.launch { guardarPeso(…) }` guarda sin bloquear ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)).
- Al pulsar, la pantalla solo **guarda**: no cambia el peso a mano. El peso nuevo llega por el `Flow`. `FilaPeso` no cambia.

**Qué hay que hacer.**

1. En `MainActivity.kt`, sustituye `PantallaAjustes` por la del desplegable y añade los `import`. Si `launch` ofrece varias, elige `kotlinx.coroutines.launch`. Los de `mutableIntStateOf` y `setValue` quedan en gris y se quitan con **Ctrl + Alt + O**.

<details>
<summary><code>PantallaAjustes</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: la fila del peso, en el centro. El peso se lee de DataStore y se guarda en DataStore
@Composable
fun PantallaAjustes(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    val alcance = rememberCoroutineScope()
    val peso by remember { leerPeso(context) }.collectAsState(initial = 1)
    Box(modifier = modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        FilaPeso(
            peso = peso,
            onChanged = { nuevo -> alcance.launch { guardarPeso(context, nuevo) } }
        )
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `remember { leerPeso(context) }.collectAsState(initial = 1)` | El peso guardado, como estado; antes de la primera lectura, 1 |
| `alcance.launch { guardarPeso(context, nuevo) }` | Guarda en una corrutina |
| `onChanged = { nuevo -> … }` | Con el aviso de la fila, se guarda; el peso nuevo vuelve por el `Flow` |

2. Pulsa ▶ y pulsa **+** dos veces.
3. Pulsa **Stop** (■) y abre la app desde su icono en el emulador.

**Comprueba que…**

- la primera vez sale `Peso: 1`; al pulsar **+**, `Peso: 2`;
- al abrirla desde su icono, **sigue `Peso: 3`**: ahora se lee del archivo de preferencias.

**Si falla…** Si el peso no cambia al pulsar, la pantalla no está leyendo del `Flow`: comprueba `collectAsState` y que `peso` sale de `leerPeso`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `Unresolved reference 'preferencesDataStore'` | Falta la biblioteca: *File > Project Structure > Dependencies* (paso 3) |
| `There are multiple DataStores active for the same file` | `preferencesDataStore` está dentro de una función: va una vez, fuera de todo (paso 3) |
| `Suspend function 'guardarPeso' should be called only from a coroutine` | Falta `alcance.launch { … }` alrededor de `guardarPeso` (paso 4) |
| El peso no cambia al pulsar | La pantalla no lee con `collectAsState` del `Flow` de `leerPeso` (paso 4) |
| El peso vuelve a 1 al cerrar y abrir la app | La pantalla sigue con `remember`: sustituye `PantallaAjustes` por la del paso 4 |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `ajustes` está creado (paso 1) |  |
| Con `remember`, el peso cambia, pero al cerrar y abrir la app vuelve a 1 (paso 2) |  |
| El proyecto tiene DataStore y `Ajustes.kt` compila (paso 3) |  |
| La pantalla lee el peso de `leerPeso` y lo guarda con `guardarPeso` (paso 4) |  |
| En el emulador, el peso sigue al cerrar y abrir la app (paso 4) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Añade, debajo de la fila, un botón **Restablecer** que **borre** la preferencia `peso`.

**Pista.** No se trata de guardar un 1: hay que quitar la clave. Después, al leer, la clave ya no existe. ¿Qué peso sale?

**Debe salir**, al pulsarlo con el peso en 4, `Peso: 1`. Al cerrar y abrir la app, sigue en 1.

<details>
<summary>Solución</summary>

En `Ajustes.kt`:

```kotlin
// Borra el peso guardado
suspend fun borrarPeso(context: Context) {
    context.ajustes.edit { it.remove(PESO) }
}
```

En `PantallaAjustes`, el `Box` pasa a tener una `Column` con la fila y el botón:

```kotlin
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            FilaPeso(
                peso = peso,
                onChanged = { nuevo -> alcance.launch { guardarPeso(context, nuevo) } }
            )
            TextButton(onClick = { alcance.launch { borrarPeso(context) } }) { Text("Restablecer") }
        }
```

- Sale 1 porque la clave ya no existe y la lectura da el valor por defecto, el de `?: 1`, como la primera vez que se abre la app.
- No hay que volver a leer: al quitar la clave, cambian las preferencias, y el `Flow` de `leerPeso` avisa con el 1.

</details>

---

## Más práctica

### 1. El archivo de las preferencias

Con el peso en 3, en la terminal de Android Studio (*View > Tool Windows > Terminal*):

```powershell
$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
& $adb shell run-as dam.ajustes ls files/datastore
```

La primera línea guarda en `$adb` la ruta de `adb` (*Android Debug Bridge*), que viene con Android Studio; `&` ejecuta el programa de esa ruta.

<details>
<summary>Explicación</summary>

Sale `ajustes.preferences_pb`, el archivo de DataStore, con el nombre que se le dio en `preferencesDataStore(name = "ajustes")`. Es binario: no se lee como texto. Está en la carpeta privada de la app (`run-as` entra en ella): ninguna otra app lo ve, y se borra al desinstalarla.

</details>

### 2. Preferencia o base de datos

¿Dónde guardarías, en una app de notas como `almacen`, el tamaño de letra elegido? ¿Y las notas?

<details>
<summary>Explicación</summary>

El tamaño de letra es un valor suelto: una preferencia. Las notas son muchos registros con la misma forma, que se añaden, se buscan y se borran: una base de datos ([apartado 1](../apuntes.md#1-lo-que-se-guarda-en-el-móvil)).

</details>

---

## Para ampliar

- **Varias preferencias:** con otras claves (`booleanPreferencesKey`, `stringPreferencesKey`) se guardan otros tipos. La pantalla de ajustes de una app suele ser una lista de filas como `FilaPeso`, cada una con su clave.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
