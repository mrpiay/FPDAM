# PMDM · A25 · `dialogos-y-material`

**Para descargar:** el [proyecto terminado](A25-dialogos-y-material.zip), la carpeta `dialogos-y-material`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`dialogos-y-material`** es un contador. El número, en grande en el centro, empieza en 0; el botón redondo de abajo a la derecha le suma uno. En la barra de arriba, el menú de los tres puntos tiene una opción, **Poner a cero**, que antes de hacerlo pregunta en un diálogo. Al confirmar, la cuenta vuelve a 0 y abajo sale un aviso, `Contador a cero`, con un botón **Deshacer** que devuelve la cuenta que había. La app tiene sus propios colores y su estilo de letra para el número.

El concepto es uno: **las piezas de Material 3 para preguntar, avisar y ofrecer acciones**, y el **tema** que les da los colores y la letra. Cada pieza tiene su sitio en el armazón de la pantalla, el `Scaffold`: la barra de arriba con su menú (`TopAppBar` y `DropdownMenu`), el botón flotante (`FloatingActionButton`) y los avisos de abajo (`Snackbar`). El diálogo (`AlertDialog`) va encima de todo.

Se da por hecho lo visto en [`estrellas`](A21-estrellas.md) y en [`navegacion`](A24-navegacion.md), donde sale la primera `TopAppBar`. Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Con la cuenta en 3, al ponerla a cero y deshacerlo pasa esto, en este orden:

1. **Se abre el menú y se elige Poner a cero.** El menú se cierra y avisa a la pantalla, que pone su estado `preguntando` a `true`.
2. **Se ve el diálogo.** La pantalla se vuelve a dibujar y, como `preguntando` es `true`, dibuja también el `AlertDialog`.
3. **Se confirma.** La pantalla guarda la cuenta que había (3), la pone a 0 y `preguntando` vuelve a `false`: el diálogo desaparece.
4. **Sale el aviso** `Contador a cero`, con **Deshacer**. El aviso espera unos segundos a que se pulse.
5. **Se pulsa Deshacer**: la cuenta vuelve a 3. Si no se pulsa, el aviso se va y la cuenta se queda en 0.

```
menú ──► Poner a cero ──► preguntando = true ──► AlertDialog
             confirmar ──► cuenta = 0, preguntando = false ──► Snackbar «Contador a cero»
                                                         └──► Deshacer ──► cuenta = 3
```

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto**, el `Scaffold` con la barra, la cuenta y el botón de sumar; después, las **piezas** que preguntan y avisan: el menú y el diálogo, y el aviso con **Deshacer**; al final, el **detalle** del aspecto: los colores y la letra del tema.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `dialogos-y-material`

**Qué se consigue.** El proyecto `dialogos-y-material`, creado con el asistente como `estrellas`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)).
- El tema se llama como el proyecto sin los guiones: `DialogosymaterialTheme`. Sus archivos, `Color.kt`, `Type.kt` y `Theme.kt`, están en `ui.theme`, y se cambian en el paso 5.

**Qué hay que hacer.**

Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `dialogos-y-material`, Package name `dam.dialogos`, Save location `C:\dam\pmdm\dialogos-y-material`.

**Comprueba que…** en el panel *Project* están `dam.dialogos > MainActivity.kt` y la carpeta `ui.theme` con sus tres archivos, y que al pulsar ▶ el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto: el `Scaffold` con sus piezas

**Qué se consigue.** La pantalla del contador: la barra con el título, la cuenta en el centro y el botón flotante que suma uno.

**Lo que hay que saber.**

- **`Scaffold`** es el armazón de una pantalla de Material: tiene un hueco con nombre para cada pieza, `topBar` (la barra de arriba) y `floatingActionButton` (el botón flotante), y el contenido, que recibe `innerPadding` para no quedar debajo de las barras ([apartado 9](../apuntes.md#9-diálogos-avisos-y-menús)).
- **`FloatingActionButton`** es el botón redondo de abajo a la derecha, para la acción principal de la pantalla. Lleva un `Icon`, el `+` (`Icons.Filled.Add`); `contentDescription` es lo que leen los lectores de pantalla.
- **La biblioteca de los iconos.** `Icons` está en *material-icons-core*, que el proyecto no tiene: sobre `Icons`, **Alt + Intro** propone *Add dependency on androidx.compose.material:material-icons-core*. No lleva versión: la pone el Compose BOM (*Bill of Materials*), como al resto de Compose.
- La cuenta pide su estilo y su color al tema: `MaterialTheme.typography.displayLarge` (el estilo de texto más grande) y `MaterialTheme.colorScheme.primary` (el color principal). Así, al cambiar el tema en el paso 5, cambia sin tocarla ([apartado 10](../apuntes.md#10-el-tema-de-material-3)).
- `mutableIntStateOf(0)` es `mutableStateOf` para un `Int`; `cuenta++` le suma uno.
- La pantalla se lee de arriba abajo, con una pieza con nombre por hueco: `BarraSuperior`, `Cuenta` y `BotonSumar`. Las piezas van en su propio archivo, `Piezas.kt`.

**Qué hay que hacer.**

1. Crea en `dam.dialogos` el archivo `Piezas` (*New > Kotlin Class/File* → **File**). Debajo de la línea `package`, pega el contenido del desplegable. Sobre `Icons`, **Alt + Intro** › *Add dependency on androidx.compose.material:material-icons-core*; después, los `import` que falten.

<details>
<summary><code>app/src/main/java/dam/dialogos/Piezas.kt</code></summary>

```kotlin
// La barra de arriba: el título
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun BarraSuperior() {
    TopAppBar(title = { Text("Contador") })
}

// El botón flotante: suma uno
@Composable
fun BotonSumar(onClick: () -> Unit) {
    FloatingActionButton(onClick = onClick) {
        Icon(Icons.Filled.Add, contentDescription = "Sumar uno")
    }
}

// La cuenta, en grande y en el centro, con el estilo y el color del tema
@Composable
fun Cuenta(cuenta: Int, modifier: Modifier = Modifier) {
    Box(modifier = modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Text(
            text = "$cuenta",
            style = MaterialTheme.typography.displayLarge,
            color = MaterialTheme.colorScheme.primary
        )
    }
}
```

</details>

2. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.dialogos`), por el del desplegable, y añade los `import`.

<details>
<summary><code>app/src/main/java/dam/dialogos/MainActivity.kt</code></summary>

```kotlin
// dialogos-y-material: un contador con un botón flotante, un menú, un diálogo y un aviso
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            DialogosymaterialTheme {
                PantallaContador()
            }
        }
    }
}

// La pantalla, de arriba abajo: la barra, la cuenta y el botón de sumar
@Composable
fun PantallaContador() {
    var cuenta by rememberSaveable { mutableIntStateOf(0) }
    Scaffold(
        topBar = { BarraSuperior() },
        floatingActionButton = { BotonSumar(onClick = { cuenta++ }) }
    ) { innerPadding ->
        Cuenta(cuenta = cuenta, modifier = Modifier.padding(innerPadding))
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Scaffold(topBar = …, floatingActionButton = …) { innerPadding -> … }` | El armazón: cada pieza en su hueco, y el contenido apartado de las barras |
| `BotonSumar(onClick = { cuenta++ })` | El botón flotante avisa, y la pantalla suma uno a su estado |
| `FloatingActionButton(onClick = onClick) { Icon(…) }` | El botón redondo, con el icono `+` |
| `style = MaterialTheme.typography.displayLarge` | El estilo de texto más grande del tema |
| `color = MaterialTheme.colorScheme.primary` | El color principal del tema |

3. Pulsa ▶ y pulsa tres veces el botón `+`.

**Comprueba que…** arriba sale la barra **Contador**, en el centro un 0 grande y abajo a la derecha el botón con el `+`; con tres pulsaciones, la cuenta llega a 3. En `app/build.gradle.kts` hay una línea nueva con `material.icons.core`.

**Si falla…** Si **Alt + Intro** no propone añadir la biblioteca de los iconos, añádela en *File > Project Structure > Dependencies*: en el módulo `app`, **+** › *Library Dependency*, busca `material-icons-core` y **OK**.

---

## Paso 3 · Las piezas: el menú y el diálogo

**Qué se consigue.** El menú de los tres puntos con **Poner a cero**, que abre un diálogo para confirmarlo.

**Lo que hay que saber.**

- **El menú** va en la barra, en `actions`: un `IconButton` con los tres puntos (`Icons.Filled.MoreVert`) y un **`DropdownMenu`**, con un `DropdownMenuItem` por opción ([apartado 9](../apuntes.md#9-diálogos-avisos-y-menús)).
- El menú se ve mientras su `expanded` sea `true`. Ese estado, `abierto`, es de la barra: nadie más necesita saber si el menú está abierto. Los tres puntos lo ponen a `true`; elegir una opción o tocar fuera (`onDismissRequest`), a `false`.
- La barra no pone nada a cero: avisa con `onPonerACero`, y decide la pantalla.
- **`AlertDialog`** es un diálogo: una ventana encima de la pantalla con un título, un texto y dos botones, `confirmButton` y `dismissButton`. `onDismissRequest` avisa de que se ha tocado fuera o se ha pulsado «atrás».
- **En Compose, el diálogo es un estado**: se ve mientras `preguntando` sea `true` (`if (preguntando) { DialogoPonerACero(…) }`). Para cerrarlo, se pone a `false`.

**Qué hay que hacer.**

1. En `Piezas.kt`, sustituye `BarraSuperior` por la del desplegable y añade al final `DialogoPonerACero`.

<details>
<summary><code>BarraSuperior</code> y <code>DialogoPonerACero</code>, en <code>Piezas.kt</code></summary>

```kotlin
// La barra de arriba: el título y, a la derecha, el menú con «Poner a cero»
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun BarraSuperior(onPonerACero: () -> Unit) {
    var abierto by remember { mutableStateOf(false) } // ¿se ve el menú?
    TopAppBar(
        title = { Text("Contador") },
        actions = {
            IconButton(onClick = { abierto = true }) {
                Icon(Icons.Filled.MoreVert, contentDescription = "Más opciones")
            }
            DropdownMenu(expanded = abierto, onDismissRequest = { abierto = false }) {
                DropdownMenuItem(
                    text = { Text("Poner a cero") },
                    onClick = {
                        abierto = false
                        onPonerACero()
                    }
                )
            }
        }
    )
}

// El diálogo que pregunta antes de poner la cuenta a cero
@Composable
fun DialogoPonerACero(onConfirmar: () -> Unit, onCancelar: () -> Unit) {
    AlertDialog(
        onDismissRequest = onCancelar,
        title = { Text("¿Poner a cero?") },
        text = { Text("La cuenta vuelve a 0.") },
        confirmButton = { TextButton(onClick = onConfirmar) { Text("Poner a cero") } },
        dismissButton = { TextButton(onClick = onCancelar) { Text("Cancelar") } }
    )
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var abierto by remember { mutableStateOf(false) }` | El estado del menú, dentro de la barra |
| `actions = { IconButton(…) { Icon(Icons.Filled.MoreVert, …) } … }` | A la derecha de la barra, los tres puntos |
| `DropdownMenu(expanded = abierto, onDismissRequest = { abierto = false })` | El menú: se ve mientras `abierto` sea `true` |
| `DropdownMenuItem(text = …, onClick = { abierto = false; onPonerACero() })` | La opción: cierra el menú y avisa |
| `AlertDialog(onDismissRequest = onCancelar, …)` | El diálogo; tocar fuera es como cancelar |
| `confirmButton` y `dismissButton` | Los dos botones: confirmar y cancelar |

2. En `MainActivity.kt`, sustituye `PantallaContador` por la del desplegable.

<details>
<summary><code>PantallaContador</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla, de arriba abajo: la barra con el menú, la cuenta y el botón de sumar.
// Encima, cuando toca, el diálogo de poner a cero
@Composable
fun PantallaContador() {
    var cuenta by rememberSaveable { mutableIntStateOf(0) }
    var preguntando by rememberSaveable { mutableStateOf(false) } // ¿se ve el diálogo?
    Scaffold(
        topBar = { BarraSuperior(onPonerACero = { preguntando = true }) },
        floatingActionButton = { BotonSumar(onClick = { cuenta++ }) }
    ) { innerPadding ->
        Cuenta(cuenta = cuenta, modifier = Modifier.padding(innerPadding))
    }
    if (preguntando) {
        DialogoPonerACero(
            onConfirmar = {
                preguntando = false
                cuenta = 0
            },
            onCancelar = { preguntando = false }
        )
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var preguntando by rememberSaveable { mutableStateOf(false) }` | ¿Se ve el diálogo? Con `rememberSaveable`, sigue abierto al girar |
| `BarraSuperior(onPonerACero = { preguntando = true })` | Al elegir la opción del menú, se abre el diálogo |
| `if (preguntando) { DialogoPonerACero(…) }` | El diálogo solo se dibuja mientras `preguntando` sea `true` |
| `onConfirmar = { preguntando = false; cuenta = 0 }` | Cierra el diálogo y pone la cuenta a cero |

3. Pulsa ▶. Suma hasta 3, abre el menú y elige **Poner a cero**; pulsa **Cancelar**. Vuelve a elegirlo y pulsa **Poner a cero**.

**Comprueba que…**

- los tres puntos abren un menú con **Poner a cero**, y al tocar fuera se cierra;
- al elegirlo sale el diálogo **¿Poner a cero?**;
- con **Cancelar**, o tocando fuera del diálogo, la cuenta sigue en 3; con **Poner a cero**, vuelve a 0.

**Si falla…** Si el diálogo no se cierra al pulsar un botón, ese botón no pone `preguntando` a `false`.

---

## Paso 4 · Las piezas: el aviso con **Deshacer**

**Qué se consigue.** Al poner a cero, sale abajo el aviso `Contador a cero`, con **Deshacer**, que devuelve la cuenta que había.

**Lo que hay que saber.**

- **`Snackbar`** es un aviso breve que sale abajo y se va solo, con una acción opcional. Va en el hueco `snackbarHost` del `Scaffold`, con un **`SnackbarHost`** ([apartado 9](../apuntes.md#9-diálogos-avisos-y-menús)).
- Los avisos los muestra un **`SnackbarHostState`**, que se crea una vez con `remember`. Su `showSnackbar("…", actionLabel = "Deshacer")` muestra el aviso, **espera** a que se vaya y devuelve qué ha pasado: `SnackbarResult.ActionPerformed` si se ha pulsado **Deshacer**.
- Como espera, `showSnackbar` es una función `suspend`: no se puede llamar directamente desde un `onClick`. Se llama dentro de `ambito.launch { … }`, con un ámbito que da `rememberCoroutineScope()`, y la pantalla sigue respondiendo mientras tanto. Lo que tarda y cómo esperarlo se ve en la UD3.
- Para deshacer, hay que guardar la cuenta **antes** de ponerla a cero: `val anterior = cuenta`.
- Diálogo o aviso: el diálogo **interrumpe** y espera una respuesta; el aviso **informa** sin interrumpir. Aquí se usan los dos: se pregunta antes y, por si acaso, se puede deshacer después.

**Qué hay que hacer.**

1. Sustituye `PantallaContador` por la del desplegable y añade los `import`. Si `launch` sale en rojo, su `import` es `kotlinx.coroutines.launch`.

<details>
<summary><code>PantallaContador</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla, de arriba abajo: la barra con el menú, la cuenta y el botón de sumar.
// Encima, cuando toca, el diálogo de poner a cero y el aviso para deshacerlo
@Composable
fun PantallaContador() {
    var cuenta by rememberSaveable { mutableIntStateOf(0) }
    var preguntando by rememberSaveable { mutableStateOf(false) } // ¿se ve el diálogo?
    val avisos = remember { SnackbarHostState() }
    val ambito = rememberCoroutineScope()
    Scaffold(
        topBar = { BarraSuperior(onPonerACero = { preguntando = true }) },
        floatingActionButton = { BotonSumar(onClick = { cuenta++ }) },
        snackbarHost = { SnackbarHost(avisos) }
    ) { innerPadding ->
        Cuenta(cuenta = cuenta, modifier = Modifier.padding(innerPadding))
    }
    if (preguntando) {
        DialogoPonerACero(
            onConfirmar = {
                preguntando = false
                val anterior = cuenta
                cuenta = 0
                ambito.launch {
                    val resultado = avisos.showSnackbar("Contador a cero", actionLabel = "Deshacer")
                    if (resultado == SnackbarResult.ActionPerformed) cuenta = anterior
                }
            },
            onCancelar = { preguntando = false }
        )
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `val avisos = remember { SnackbarHostState() }` | Quien muestra los avisos, creado una vez |
| `val ambito = rememberCoroutineScope()` | El ámbito donde se espera al aviso sin parar la pantalla |
| `snackbarHost = { SnackbarHost(avisos) }` | El hueco de los avisos, abajo |
| `val anterior = cuenta` | La cuenta de antes, para poder deshacer |
| `ambito.launch { … avisos.showSnackbar(…) … }` | Muestra el aviso y espera a que se vaya |
| `if (resultado == SnackbarResult.ActionPerformed) cuenta = anterior` | Si se ha pulsado **Deshacer**, devuelve la cuenta |

2. Pulsa ▶. Suma hasta 3 y ponla a cero; en el aviso, pulsa **Deshacer**. Vuelve a ponerla a cero y deja que el aviso se vaya solo.

**Comprueba que…**

- al confirmar, la cuenta pasa a 0 y abajo sale `Contador a cero` con **Deshacer**; el botón `+` sube para dejarle sitio;
- con **Deshacer**, la cuenta vuelve a 3;
- si no se pulsa, el aviso se va a los pocos segundos y la cuenta se queda en 0.

**Si falla…** Si `showSnackbar` sale en rojo con *Suspend function … should be called only from a coroutine*, falta envolverlo en `ambito.launch { … }`.

---

## Paso 5 · Los detalles: el tema

**Qué se consigue.** La app con sus propios colores, en verde, y el número con otra letra, sin tocar la pantalla.

**Lo que hay que saber.**

- El tema está en `ui.theme`: `Color.kt` (los colores), `Type.kt` (los estilos de texto) y `Theme.kt` (la función `DialogosymaterialTheme`, que los junta en un **`MaterialTheme`**). `MainActivity` envuelve la pantalla en ese tema ([apartado 10](../apuntes.md#10-el-tema-de-material-3)).
- Los colores van en un esquema con nombres **por función**, no por color: `primary` es el color principal (la cuenta), y `primaryContainer`, el de fondo de las piezas destacadas (el botón flotante). Hay un esquema claro, `LightColorScheme`, y uno oscuro, `DarkColorScheme`, según el modo del móvil.
- **El color dinámico.** Desde Android 12, con `dynamicColor = true` el tema toma los colores del fondo de pantalla del móvil y no usa los del esquema. Para ver los colores propios, `dynamicColor = false`.
- Los estilos de texto van en `Typography`, también con nombres por función: `displayLarge` es el más grande. Cada uno es un `TextStyle`: familia de letra (`fontFamily`), grosor (`fontWeight`) y tamaño (`fontSize`).
- Un color se escribe `Color(0xFF2E6B30)`: `FF` es la opacidad y `2E6B30`, el color en hexadecimal, como en una web.

**Qué hay que hacer.**

1. En `ui.theme/Color.kt`, añade al final:

   ```kotlin
   val Verde40 = Color(0xFF2E6B30)
   val Verde90 = Color(0xFFB7F1B2)
   val Verde80 = Color(0xFF9CD69A)
   val Verde30 = Color(0xFF145218)
   ```

2. En `ui.theme/Theme.kt`:
   - en `DarkColorScheme`, cambia `primary = Purple80,` por estas dos líneas:

     ```kotlin
         primary = Verde80,
         primaryContainer = Verde30,
     ```

   - en `LightColorScheme`, cambia `primary = Purple40,` por:

     ```kotlin
         primary = Verde40,
         primaryContainer = Verde90,
     ```

   - en `DialogosymaterialTheme`, cambia `dynamicColor: Boolean = true` por `dynamicColor: Boolean = false`.

3. En `ui.theme/Type.kt`, dentro de `Typography(`, antes de `bodyLarge`, añade:

   ```kotlin
       displayLarge = TextStyle(
           fontFamily = FontFamily.Monospace,
           fontWeight = FontWeight.Bold,
           fontSize = 96.sp
       ),
   ```

4. Pulsa ▶.

**Comprueba que…** la cuenta sale en verde oscuro, más grande y con una letra de ancho fijo, y el botón flotante, en verde claro. `Cuenta` y `BotonSumar` no se han tocado: piden el estilo y los colores al tema.

**Si falla…** Si los colores no cambian, `dynamicColor` sigue en `true`: en un emulador con Android 12 o más, el tema usa los colores del fondo de pantalla.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Un nombre en rojo (`Unresolved reference`) | Su `import`: **Alt + Intro** › **Import** |
| `Unresolved reference 'icons'`, `'Add'` o `'MoreVert'` | Falta material-icons-core: **Alt + Intro** sobre `Icons` › *Add dependency…*, o *File > Project Structure > Dependencies* (paso 2) |
| `This material API is experimental` | Falta `@OptIn(ExperimentalMaterial3Api::class)` encima de `BarraSuperior` (paso 2) |
| `No value passed for parameter 'onPonerACero'` | `BarraSuperior` ya tiene el parámetro, pero la pantalla sigue llamando a `BarraSuperior()`: sustituye `PantallaContador` (paso 3) |
| El menú no se cierra al elegir la opción | Falta `abierto = false` en el `onClick` del `DropdownMenuItem` (paso 3) |
| El diálogo no sale | La pantalla no tiene `if (preguntando) { … }`, o el menú no pone `preguntando = true` (paso 3) |
| `Suspend function 'showSnackbar' should be called only from a coroutine` | Falta `ambito.launch { … }` alrededor (paso 4) |
| **Deshacer** deja la cuenta en 0 | La cuenta se guarda en `anterior` después de ponerla a cero: tiene que ser antes (paso 4) |
| Los colores del tema no cambian | `dynamicColor` sigue en `true` (paso 5) |
| `Unresolved reference 'DialogosymaterialTheme'` | El proyecto no se llamó `dialogos-y-material`: deja el tema de tu `ui.theme/Theme.kt` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `dialogos-y-material` está creado y tiene la biblioteca de los iconos (pasos 1 y 2) |  |
| El botón flotante suma uno a la cuenta (paso 2) |  |
| El menú de los tres puntos tiene **Poner a cero** y abre el diálogo (paso 3) |  |
| **Cancelar** deja la cuenta; **Poner a cero** la pone a 0 (paso 3) |  |
| Al poner a cero sale el aviso, y **Deshacer** devuelve la cuenta (paso 4) |  |
| La cuenta y el botón flotante salen con los colores y la letra del tema (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Añade al menú una segunda opción, **Sumar diez**, que suma 10 a la cuenta sin preguntar.

**Pista.** La barra no sabe nada de la cuenta: solo avisa. Hace falta un aviso nuevo en `BarraSuperior`, `onSumarDiez`, con su `DropdownMenuItem`, y que la pantalla decida qué hacer con él.

**Debe salir:** con la cuenta en 3, el menú tiene dos opciones y **Sumar diez** la deja en 13.

<details>
<summary>Solución</summary>

En `Piezas.kt`, `BarraSuperior` recibe un aviso más, `fun BarraSuperior(onPonerACero: () -> Unit, onSumarDiez: () -> Unit)`, y dentro del `DropdownMenu`, después de la primera opción:

```kotlin
                DropdownMenuItem(
                    text = { Text("Sumar diez") },
                    onClick = {
                        abierto = false
                        onSumarDiez()
                    }
                )
```

En `PantallaContador`:

```kotlin
        topBar = {
            BarraSuperior(
                onPonerACero = { preguntando = true },
                onSumarDiez = { cuenta += 10 }
            )
        },
```

- Cada opción del menú es un `DropdownMenuItem`, y cada una cierra el menú antes de avisar.
- La barra avisa y la pantalla, que guarda la cuenta, decide: así la barra sirve para cualquier pantalla.

</details>

---

## Más práctica

### 1. Girar con el diálogo abierto

Con el diálogo **¿Poner a cero?** abierto, gira el emulador. Después cambia `rememberSaveable` por `remember` en `preguntando` (con su `import`) y repite. Déjalo como estaba.

<details>
<summary>Explicación</summary>

Con `rememberSaveable`, el diálogo sigue abierto después de girar: es un estado más, y se conserva como la cuenta. Con `remember`, se cierra: al girar, Android vuelve a crear la actividad y `preguntando` vuelve a `false` ([apartado 4](../apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)). En Compose, que un diálogo esté abierto es un dato de la pantalla, como cualquier otro.

</details>

### 2. El modo oscuro

Activa el modo oscuro del emulador: en los ajustes rápidos (desliza desde arriba), **Dark theme**. Vuelve a la app.

<details>
<summary>Explicación</summary>

La app cambia sola a `DarkColorScheme`: fondo oscuro, la cuenta en verde claro (`Verde80`) y el botón en verde oscuro (`Verde30`). `Theme.kt` elige el esquema con `isSystemInDarkTheme()`, y como las piezas piden los colores al tema por su función, no hay que tocarlas.

</details>

---

## Para ampliar

- **Más diálogos de Material 3:** `DatePickerDialog` y `TimePickerDialog` piden una fecha o una hora, y `ModalBottomSheet` es un panel que sube desde abajo.
- **El generador de temas:** *Material Theme Builder* crea un esquema de colores completo, claro y oscuro, a partir de un solo color, y da los archivos `Color.kt` y `Theme.kt` listos para el proyecto.
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
