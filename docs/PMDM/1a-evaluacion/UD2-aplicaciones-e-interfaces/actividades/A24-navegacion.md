# PMDM · A24 · `navegacion`

**Para descargar:** el [proyecto terminado](A24-navegacion.zip), la carpeta `navegacion`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`navegacion`** tiene dos pantallas. La primera es una lista con cuatro módulos: PROG, SI, DI y PMDM. Al tocar uno, se abre la segunda, el detalle, con el nombre de ese módulo en grande. Con la flecha de arriba o con el botón «atrás» del móvil se vuelve a la lista.

| `navegacion`, el detalle de SI |
|---|
| ![navegacion en el emulador: la barra con la flecha de volver y «SI», y SI en grande en el centro](../img/navegacion-android.png) |

El concepto es uno: la **navegación entre pantallas**. Las pantallas se guardan en una **pila**: abrir una la pone encima, y volver la quita. La lista y el detalle son dos componentes, cada uno en su archivo: `ListaModulos` avisa con `onElegido` del módulo que se toca, y `DetalleModulo` muestra el nombre que recibe.

Se da por hecho lo visto en [`estrellas`](A21-estrellas.md). Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Navigation Compose 2.10.2
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Cuando se toca un módulo y después se vuelve, pasa esto, siempre en este orden:

1. **Se toca SI.** `ListaModulos` no abre nada: llama a `onElegido("SI")`, para avisar.
2. **La app pide ir al detalle**, con el módulo en la ruta: `navigate("detalle/SI")`.
3. **El detalle se pone encima de la pila** y se dibuja con `SI`. La lista sigue debajo, tal como estaba.
4. **Se vuelve atrás** con la flecha o con el botón «atrás»: el detalle se quita de la pila (`popBackStack`) y se ve otra vez la lista.

```
toque en SI ──► onElegido("SI") ──► navigate("detalle/SI") ──► pila: [lista, detalle SI]
atrás ──► popBackStack() ──► pila: [lista]
```

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto**, con las dos pantallas provisionales y la navegación entre ellas; después, las **piezas**, la lista y el detalle; al final, los **detalles**, las barras de arriba con su título y la flecha de volver.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `navegacion`

**Qué se consigue.** El proyecto `navegacion`, creado con el asistente como `estrellas`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). El tema se llama `NavegacionTheme`.

**Qué hay que hacer.**

Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `navegacion`, Package name `dam.navegacion`, Save location `C:\dam\pmdm\navegacion`.

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto: dos pantallas y la pila

**Qué se consigue.** Las dos pantallas, todavía provisionales, y el paso de una a otra: un botón **SI** abre el detalle de SI, y «atrás» vuelve.

**Lo que hay que saber.**

- La navegación de Compose está en la biblioteca **Navigation Compose** ([apartado 7](../apuntes.md#7-navegación-entre-pantallas)). El proyecto no la tiene: al escribir `rememberNavController` sale en rojo, y con el cursor encima **Alt + Intro** propone *Add dependency on androidx.navigation:navigation-compose*. Al elegirlo, Android Studio la añade a los archivos de Gradle, la descarga y escribe el `import`.
- **`rememberNavController()`** crea el controlador que guarda la pila de pantallas.
- **`NavHost`** reúne las pantallas; cada una es un destino, `composable(…)`, con una **ruta**: `"lista"` y `"detalle/{modulo}"`. La parte entre llaves es un argumento: en `detalle/SI`, `modulo` vale `SI`. `startDestination` es la pantalla del principio.
- `navController.navigate("detalle/SI")` pone el detalle encima; `navController.popBackStack()` lo quita. El botón «atrás» del móvil hace lo mismo sin programarlo.
- En el destino, `entrada.arguments?.getString("modulo")` lee el argumento de la ruta; `?: ""` da un texto vacío si no estuviera.
- Las pantallas no saben nada del `NavController`: avisan con `onElegido` y `onVolver`, y es `AppModulos` quien decide adónde se va.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.navegacion`), por el del desplegable. Sobre `rememberNavController`, **Alt + Intro** › *Add dependency on androidx.navigation…*; después, los `import` que falten.

<details>
<summary><code>app/src/main/java/dam/navegacion/MainActivity.kt</code></summary>

```kotlin
// navegacion: de la lista de módulos al detalle, y vuelta atrás
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            NavegacionTheme {
                AppModulos()
            }
        }
    }
}

// Las dos pantallas y cómo se pasa de una a otra
@Composable
fun AppModulos() {
    val navController = rememberNavController()
    NavHost(navController = navController, startDestination = "lista") {
        composable("lista") {
            PantallaLista(onElegido = { modulo -> navController.navigate("detalle/$modulo") })
        }
        composable("detalle/{modulo}") { entrada ->
            val modulo = entrada.arguments?.getString("modulo") ?: ""
            PantallaDetalle(modulo = modulo, onVolver = { navController.popBackStack() })
        }
    }
}

// La primera pantalla. Provisional: un botón con un solo módulo
@Composable
fun PantallaLista(onElegido: (String) -> Unit) {
    Scaffold { innerPadding ->
        Button(onClick = { onElegido("SI") }, modifier = Modifier.padding(innerPadding)) {
            Text("SI")
        }
    }
}

// La segunda pantalla. Provisional: solo el nombre del módulo
@Composable
fun PantallaDetalle(modulo: String, onVolver: () -> Unit) {
    Scaffold { innerPadding ->
        Text(modulo, modifier = Modifier.padding(innerPadding))
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `val navController = rememberNavController()` | El controlador de la pila de pantallas |
| `NavHost(navController, startDestination = "lista") { … }` | Los destinos; empieza en la lista |
| `composable("lista") { … }` | El destino de la lista |
| `navController.navigate("detalle/$modulo")` | Pone encima el detalle, con el módulo en la ruta |
| `composable("detalle/{modulo}") { entrada -> … }` | El destino del detalle; `{modulo}` es el argumento |
| `entrada.arguments?.getString("modulo") ?: ""` | Lee el argumento; si no estuviera, `""` |
| `onVolver = { navController.popBackStack() }` | Lo que hará la flecha de volver: quitar el detalle de la pila |

2. Pulsa ▶, toca **SI** y después pulsa «atrás» (el gesto de deslizar desde el borde, o el triángulo de la barra de abajo).

**Comprueba que…** en `app/build.gradle.kts` hay una línea nueva con `navigation.compose`; al tocar **SI** se ve una pantalla con `SI` arriba a la izquierda, y con «atrás» se vuelve al botón. Con «atrás» otra vez, la app se cierra: la lista era la única pantalla de la pila.

**Si falla…** Si **Alt + Intro** no propone añadir la biblioteca, añádela en *File > Project Structure > Dependencies*: en el módulo `app`, **+** › *Library Dependency*, busca `navigation-compose`, elige la versión 2.10.2 y **OK**.

---

## Paso 3 · Las piezas: la lista y el detalle

**Qué se consigue.** Los dos componentes, `ListaModulos.kt` y `DetalleModulo.kt`, en lugar de lo provisional.

**Lo que hay que saber.**

- `ListaModulos` es como `Estrellas`: no decide qué pasa al tocar, solo avisa con `onElegido` y el nombre del módulo ([apartado 7](../apuntes.md#7-navegación-entre-pantallas)).
- `LazyColumn` es la lista de Compose: con `items(modulos) { modulo -> … }` crea una fila por elemento, y se desplaza si no cabe.
- `ListItem` es una fila de Material; con `Modifier.clickable`, avisa al tocarla.
- `val modulos = listOf(...)` está fuera de la función: es la lista de los nombres.
- `DetalleModulo` solo muestra el nombre que recibe, en grande y en el centro: `Box` con `contentAlignment = Alignment.Center`.

**Qué hay que hacer.**

1. Crea en `dam.navegacion` los dos archivos (*New > Kotlin Class/File* → **File**), con el contenido de los desplegables debajo de la línea `package`, y añade los `import`.

<details>
<summary><code>app/src/main/java/dam/navegacion/ListaModulos.kt</code></summary>

```kotlin
// Los cuatro módulos de la lista
val modulos = listOf("PROG", "SI", "DI", "PMDM")

// La lista de los módulos: avisa con onElegido del que se toca
@Composable
fun ListaModulos(onElegido: (String) -> Unit, modifier: Modifier = Modifier) {
    LazyColumn(modifier = modifier) {
        items(modulos) { modulo ->
            ListItem(
                headlineContent = { Text(modulo) },
                modifier = Modifier.clickable { onElegido(modulo) }
            )
        }
    }
}
```

</details>

<details>
<summary><code>app/src/main/java/dam/navegacion/DetalleModulo.kt</code></summary>

```kotlin
// El detalle de un módulo: muestra el nombre que recibe
@Composable
fun DetalleModulo(modulo: String, modifier: Modifier = Modifier) {
    Box(modifier = modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Text(modulo, fontSize = 40.sp)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `onElegido: (String) -> Unit` | La función que avisa, con el nombre del módulo |
| `LazyColumn { items(modulos) { modulo -> … } }` | Una fila por módulo |
| `ListItem(headlineContent = { Text(modulo) }, …)` | La fila, con el nombre |
| `Modifier.clickable { onElegido(modulo) }` | Al tocar la fila, avisa con su módulo |
| `Box(…, contentAlignment = Alignment.Center)` | El nombre, centrado en todo el espacio |

2. En `MainActivity.kt`, cambia lo que hay dentro de los dos `Scaffold`: en `PantallaLista`, el `Button` entero por

   ```kotlin
           ListaModulos(onElegido = onElegido, modifier = Modifier.padding(innerPadding))
   ```

   y en `PantallaDetalle`, el `Text` por

   ```kotlin
           DetalleModulo(modulo = modulo, modifier = Modifier.padding(innerPadding))
   ```

3. Pulsa ▶, toca **DI**, vuelve con «atrás» y toca **PMDM**.

**Comprueba que…** al abrirse sale la lista de los cuatro módulos; al tocar **DI** se abre su detalle, con DI en grande en el centro; «atrás» vuelve a la lista, y **PMDM** abre el suyo.

---

## Paso 4 · Los detalles: las barras y la flecha de volver

**Qué se consigue.** Cada pantalla con su barra de arriba: **Módulos** en la lista, y el nombre del módulo y la flecha de volver en el detalle.

**Lo que hay que saber.**

- `TopAppBar` es la barra de arriba de Material 3, y va en el hueco `topBar` del `Scaffold` ([apartado 9](../apuntes.md#9-diálogos-avisos-y-menús)). Es experimental, y por eso la función que la usa lleva `@OptIn(ExperimentalMaterial3Api::class)`.
- La flecha la pone el código: `navigationIcon`, con un `IconButton` que llama a `onVolver`. `contentDescription` es el nombre de la flecha para los lectores de pantalla.
- **La biblioteca de los iconos.** `Icons.AutoMirrored.Filled.ArrowBack` está en *material-icons-core*, que el proyecto no tiene: sobre `Icons`, **Alt + Intro** propone *Add dependency on androidx.compose.material:material-icons-core*. No lleva versión: la pone el Compose BOM (*Bill of Materials*), como al resto de Compose.
- *AutoMirrored* quiere decir que la flecha se da la vuelta en los idiomas que se escriben de derecha a izquierda.

**Qué hay que hacer.**

1. Sustituye `PantallaLista` y `PantallaDetalle` por las del desplegable. Sobre `Icons`, **Alt + Intro** › *Add dependency on androidx.compose.material:material-icons-core*; después, los `import` que falten.

<details>
<summary><code>PantallaLista</code> y <code>PantallaDetalle</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La primera pantalla: la barra «Módulos» y la lista
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaLista(onElegido: (String) -> Unit) {
    Scaffold(topBar = { TopAppBar(title = { Text("Módulos") }) }) { innerPadding ->
        ListaModulos(onElegido = onElegido, modifier = Modifier.padding(innerPadding))
    }
}

// La segunda pantalla: la barra con la flecha de volver y el detalle del módulo que recibe
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaDetalle(modulo: String, onVolver: () -> Unit) {
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(modulo) },
                navigationIcon = {
                    IconButton(onClick = onVolver) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                }
            )
        }
    ) { innerPadding ->
        DetalleModulo(modulo = modulo, modifier = Modifier.padding(innerPadding))
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Scaffold(topBar = { TopAppBar(…) })` | La pantalla, con su barra de arriba |
| `TopAppBar(title = { Text("Módulos") })` | La barra de la lista, con su título |
| `navigationIcon = { IconButton(onClick = onVolver) { … } }` | La flecha: al pulsarla, avisa con `onVolver` |
| `Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")` | El dibujo de la flecha, con su nombre para los lectores de pantalla |

2. Pulsa ▶, toca **SI**, vuelve con la flecha, toca **PROG** y vuelve con «atrás».

**Comprueba que…**

- al abrirse, sale la barra **Módulos** y la lista;
- al tocar **SI**, se abre el detalle con la flecha y **SI** en la barra, y SI en grande en el centro, como en la imagen de la introducción;
- con la flecha, y con el botón «atrás», se vuelve a la lista.

**Si falla…** Si la app se cierra al tocar un módulo, la ruta de `navigate` no coincide con la de `composable`: tienen que ser `detalle/$modulo` y `detalle/{modulo}`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Un nombre en rojo (`Unresolved reference`) | Su `import`: **Alt + Intro** › **Import** |
| `Unresolved reference 'rememberNavController'` o `'NavHost'` | Falta Navigation Compose: **Alt + Intro** › *Add dependency…*, o *File > Project Structure > Dependencies* (paso 2) |
| `Unresolved reference 'icons'` o `'ArrowBack'` | Falta material-icons-core: **Alt + Intro** sobre `Icons` › *Add dependency…* (paso 4) |
| `This material API is experimental` | Falta `@OptIn(ExperimentalMaterial3Api::class)` encima de la función con `TopAppBar` (paso 4) |
| La app se cierra al tocar un módulo | La ruta de `navigate` no coincide con la de `composable`: `detalle/$modulo` y `detalle/{modulo}` (paso 2) |
| El detalle sale vacío | El argumento no se llama igual en la ruta (`{modulo}`) y en `getString("modulo")` (paso 2) |
| La flecha no hace nada | `onVolver` no llega al `IconButton`, o en `AppModulos` no es `{ navController.popBackStack() }` |
| `Unresolved reference 'NavegacionTheme'` | El proyecto no se llamó `navegacion`: deja el tema de tu `ui.theme/Theme.kt` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `navegacion` está creado y tiene Navigation Compose (pasos 1 y 2) |  |
| Con el esqueleto, el botón **SI** abre su detalle y «atrás» vuelve (paso 2) |  |
| `ListaModulos.kt` y `DetalleModulo.kt` están en `dam.navegacion` y la app muestra los cuatro módulos (paso 3) |  |
| La lista tiene la barra **Módulos**; el detalle, el nombre y la flecha de volver (paso 4) |  |
| La flecha y «atrás» vuelven a la lista (paso 4) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Añade un quinto módulo a la lista: `IPE`. Al tocarlo se abre su detalle, como los demás.

**Pista.** Las pantallas no saben cuántos módulos hay: los recorre `ListaModulos`. Basta con cambiar una línea.

**Debe salir:** la lista con cinco módulos y, al tocar IPE, su detalle con **IPE** en la barra y en grande.

<details>
<summary>Solución</summary>

En `ListaModulos.kt`:

```kotlin
val modulos = listOf("PROG", "SI", "DI", "PMDM", "IPE")
```

- La lista crea una fila por elemento, y cada fila avisa con su nombre: la fila nueva funciona sin tocar nada más.
- El detalle recibe el nombre que se toca, sea cual sea, en la ruta `detalle/IPE`.

</details>

---

## Más práctica

### 1. Abrir el mismo detalle dos veces

Cambia `onVolver = { navController.popBackStack() }` por `onVolver = { navController.navigate("lista") }`. Toca SI, la flecha, SI otra vez y la flecha. Después pulsa «atrás» varias veces. Déjalo como estaba.

<details>
<summary>Explicación</summary>

Con «atrás» se recorren todas las pantallas que se han ido abriendo: lista, detalle, lista, detalle, lista. `navigate` siempre **pone una pantalla encima**, aunque sea una que ya estaba; para volver hay que **quitar** la de arriba, con `popBackStack`.

</details>

### 2. Una ruta mal escrita

Cambia `navController.navigate("detalle/$modulo")` por `navController.navigate("detalles/$modulo")`. ¿Compila? Ejecuta y toca SI. Después déjalo como estaba.

<details>
<summary>Explicación</summary>

Compila, porque las rutas son textos, y `"detalles/SI"` es un texto tan válido como `"detalle/SI"`. Pero al tocar SI la app se cierra: el `NavController` busca en el `NavHost` un destino con esa ruta y no hay ninguno. Es un error de ejecución, no de compilación. Por eso cada ruta se escribe igual en el `composable(…)` y en el `navigate(…)`.

</details>

---

## Para ampliar

- **Rutas con tipos:** Navigation Compose admite también rutas que son objetos de Kotlin, en lugar de textos, para que el compilador avise si una ruta está mal escrita.
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
