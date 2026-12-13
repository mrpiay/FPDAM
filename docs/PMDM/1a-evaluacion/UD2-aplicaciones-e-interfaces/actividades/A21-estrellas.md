# PMDM · A21 · `estrellas`

**Para descargar:** el [proyecto terminado](A21-estrellas.zip), la carpeta `estrellas`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`estrellas`** muestra cinco estrellas y, debajo, la nota elegida. Al tocar una estrella, la nota cambia: con la cuarta, se llenan cuatro estrellas y debajo pone `Nota: 4`. Se hace con Kotlin y Jetpack Compose, en Android Studio.

| `estrellas`, tras tocar la cuarta |
|---|
| ![estrellas en el emulador: cuatro estrellas llenas, una vacía y «Nota: 4» debajo](../img/estrellas-android.png) |

El concepto es uno: la **interfaz declarativa**, con un **componente** y un **estado**. Las estrellas son un componente, `Estrellas`, en su propio archivo: recibe la nota que tiene que mostrar y avisa cuando se toca una (`onChanged`). La pantalla de la miniapp guarda la nota y solo sirve para probar el componente. No hay colores, temas ni animaciones: solo lo que hace falta para ver el flujo.

Se da por hecho el flujo de trabajo de [`hola`](../../UD1-tecnologias-y-entornos/actividades/A11-hola.md): crear el proyecto con el asistente, ejecutarlo en el emulador y leer los errores. Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Cuando se toca una estrella pasa esto, siempre en este orden:

1. **Se toca la cuarta estrella.** El componente `Estrellas` no cambia nada: llama a `onChanged(4)`, para avisar.
2. **La pantalla cambia su estado.** Recibe el aviso y guarda la nota nueva, asignándola a un estado creado con `mutableStateOf`.
3. **La pantalla se vuelve a dibujar con el valor nuevo.** Compose vuelve a ejecutar la función `@Composable` que lee la nota (**recomposición**). Con la nota 4, `Estrellas` dibuja cuatro estrellas llenas, y el texto dice `Nota: 4`.

```
toque en la 4ª estrella ──► onChanged(4) ──► la pantalla guarda nota = 4 ──► se vuelve a dibujar ──► ★★★★☆  Nota: 4
```

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto** de la pantalla, con sus piezas provisionales; después, la **pieza** de verdad, `Estrellas`; al final, el **detalle** que hace que todo funcione, el estado. En cada paso se ve en el emulador qué parte del flujo ya funciona.

**El código de los pasos no lleva los `import`.** Android Studio los escribe a medida que hacen falta: al pegar un nombre que el archivo aún no conoce, como `Row` o `sp`, sale en rojo. Con el cursor encima se pulsa **Alt + Intro** › **Import**, y Android Studio añade la línea al principio del archivo. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `estrellas`

**Qué se consigue.** El proyecto `estrellas`, creado con el asistente como `hola`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola`: **Empty Activity**, con Compose y Kotlin DSL (*Domain-Specific Language*; [UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)).
- El tema que crea se llama como el proyecto, con la primera letra en mayúscula: `EstrellasTheme`.

**Qué hay que hacer.**

En Android Studio, *File > New > New Project* → **Phone and Tablet** → **Empty Activity** → **Next**, y rellena así:

| Campo | Valor |
|---|---|
| Name | `estrellas` |
| Package name | `dam.estrellas` |
| Save location | `C:\dam\pmdm\estrellas` |
| Minimum SDK (*Software Development Kit*) | **API 24 («Nougat»; Android 7.0)** (API, *Application Programming Interface*) |
| Build configuration language | **Kotlin DSL (build.gradle.kts)** |

**Finish**, y espera a que termine el *Gradle sync*.

**Comprueba que…** en el panel *Project*, vista **Android**, están `app > kotlin+java > dam.estrellas > MainActivity.kt` y la carpeta `ui.theme`, y que al pulsar ▶ con el Pixel 9 el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto de la pantalla

**Qué se consigue.** La pantalla `PantallaEstrellas`, con sus dos piezas en su sitio: de momento, las estrellas son un texto fijo.

**Lo que hay que saber.**

- La pantalla es una función `@Composable` que **describe** lo que se ve: no se cambia a mano, se vuelve a describir cuando cambian los datos ([apartado 1](../apuntes.md#1-la-interfaz-declarativa)).
- Se lee de arriba abajo: una `Column` con las estrellas y, debajo, la nota. `Arrangement.Center` y `Alignment.CenterHorizontally` la centran en la pantalla.
- `MainActivity` queda como la del asistente, pero en lugar de `Greeting` muestra `PantallaEstrellas`, dentro del `Scaffold` y del tema.

**Qué hay que hacer.**

Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.estrellas`), por el del desplegable, y añade los `import` con **Alt + Intro**.

<details>
<summary><code>app/src/main/java/dam/estrellas/MainActivity.kt</code></summary>

```kotlin
// estrellas: prueba el componente Estrellas
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            EstrellasTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaEstrellas(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla, de arriba abajo: las estrellas y la nota
@Composable
fun PantallaEstrellas(modifier: Modifier = Modifier) {
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text("☆☆☆☆☆") // provisional: el paso 3 pone aquí el componente
        Text("Nota: 0")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `PantallaEstrellas(modifier = Modifier.padding(innerPadding))` | La pantalla, dentro del `Scaffold` y del tema que creó el asistente. `innerPadding` la aparta de las barras del sistema |
| `Column(… Arrangement.Center, Alignment.CenterHorizontally)` | Las piezas, una debajo de otra y centradas |
| `Text("☆☆☆☆☆")` | El hueco de las estrellas, de momento un texto |
| `Text("Nota: 0")` | La nota, de momento fija |

Pulsa ▶.

**Comprueba que…** en el emulador salen, en el centro, cinco estrellas vacías y debajo `Nota: 0`. Al tocarlas no pasa nada: todavía son un texto.

**Si falla…** Si `Column` o `Arrangement` salen en rojo, falta su `import`: **Alt + Intro** con el cursor encima.

---

## Paso 3 · La pieza: el componente `Estrellas`

**Qué se consigue.** El componente de las cinco estrellas, en su propio archivo, `Estrellas.kt`, colocado en el hueco del esqueleto.

**Lo que hay que saber.**

- En Compose, un componente es una función `@Composable`. Sus datos son parámetros: la `nota` que tiene que mostrar y `onChanged`, la función con la que avisa ([apartado 2](../apuntes.md#2-componentes-reciben-datos-y-avisan)).
- `onChanged: (Int) -> Unit` es el tipo de una función que recibe un `Int` y no devuelve nada: quien usa el componente decide qué hacer con el aviso.
- `Modifier.clickable { … }` hace que el texto responda al toque.
- `modifier: Modifier = Modifier` es el parámetro que llevan los composables reutilizables, para que quien los usa pueda darles márgenes o tamaño.
- Las estrellas son dos caracteres de texto, `★` (llena) y `☆` (vacía), a 40 `sp` para poder tocarlas con el dedo. La estrella `i` está llena si `i <= nota`.

**Qué hay que hacer.**

1. En el panel *Project*, clic derecho sobre `dam.estrellas` (no sobre `ui.theme`) → *New > Kotlin Class/File* → **File** → `Estrellas` → **Intro**. Debajo de la línea `package`, pega el contenido del desplegable y añade los `import`.

<details>
<summary><code>app/src/main/java/dam/estrellas/Estrellas.kt</code></summary>

```kotlin
// Cinco estrellas: muestra la nota que recibe y avisa con onChanged al tocar una
@Composable
fun Estrellas(nota: Int, onChanged: (Int) -> Unit, modifier: Modifier = Modifier) {
    Row(modifier = modifier) {
        for (i in 1..5) {
            Text(
                text = if (i <= nota) "★" else "☆",
                fontSize = 40.sp,
                modifier = Modifier.clickable { onChanged(i) }
            )
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `fun Estrellas(nota: Int, onChanged: (Int) -> Unit, …)` | El componente: recibe la nota y qué hacer al tocar |
| `Row(modifier = modifier) { … }` | Las estrellas en fila |
| `for (i in 1..5)` | Las cinco estrellas, de la 1 a la 5 |
| `if (i <= nota) "★" else "☆"` | Llena si su número es menor o igual que la nota; vacía si no |
| `fontSize = 40.sp` | El tamaño, en `sp` (puntos que respetan el tamaño de letra elegido en el móvil) |
| `Modifier.clickable { onChanged(i) }` | Al tocar la estrella `i`, avisa con su número |

2. En `PantallaEstrellas`, cambia la línea provisional `Text("☆☆☆☆☆")` por:

   ```kotlin
           Estrellas(nota = 0, onChanged = {})
   ```

3. Pulsa ▶ y toca la cuarta estrella.

**Comprueba que…** `Estrellas.kt` está en `dam.estrellas`, junto a `MainActivity.kt`, y en el emulador salen las cinco estrellas vacías, ahora del tamaño del componente. Al tocar la cuarta **no cambia nada**: el componente avisa, pero el aviso llega a `{}`, una función que no hace nada, y la nota es un 0 fijo. El flujo se corta en el segundo momento.

---

## Paso 4 · El detalle: el estado

**Qué se consigue.** La pantalla guarda la nota y la pasa al componente: al tocar una estrella, la nota cambia.

**Lo que hay que saber.**

- `var nota by remember { mutableStateOf(0) }` crea el **estado**: `mutableStateOf` hace que Compose vigile el valor, y `remember` lo conserva cada vez que se vuelve a ejecutar la función ([apartado 3](../apuntes.md#3-el-estado-y-el-redibujado)).
- `by` permite leer y asignar `nota` como una variable normal. Para eso hacen falta los `import` de `getValue` y `setValue`: si `by` sale en rojo, **Alt + Intro** sobre él los añade.
- `nota = nueva` cambia el estado: Compose vuelve a ejecutar `PantallaEstrellas`, que lee `nota`, y la dibuja con el valor nuevo (recomposición).
- **El estado baja y los eventos suben:** la pantalla pasa la nota a `Estrellas` y recibe su aviso en `onChanged` ([apartado 2](../apuntes.md#2-componentes-reciben-datos-y-avisan)).

**Qué hay que hacer.**

1. Sustituye `PantallaEstrellas` por la del desplegable y añade los `import`.

<details>
<summary><code>PantallaEstrellas</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla, de arriba abajo: las estrellas y la nota. Guarda la nota elegida
@Composable
fun PantallaEstrellas(modifier: Modifier = Modifier) {
    var nota by remember { mutableStateOf(0) } // el estado: la nota elegida
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Estrellas(nota = nota, onChanged = { nueva -> nota = nueva })
        Text("Nota: $nota")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var nota by remember { mutableStateOf(0) }` | El estado: la nota elegida, que empieza en 0 |
| `Estrellas(nota = nota, …)` | El estado baja: el componente dibuja la nota actual |
| `onChanged = { nueva -> nota = nueva }` | El evento sube: la pantalla guarda la nota que avisa el componente |
| `Text("Nota: $nota")` | El número elegido, debajo de las estrellas |

2. Pulsa ▶. Toca la **cuarta** estrella y después la primera.

**Comprueba que…**

- al abrirse la app, salen cinco estrellas vacías y `Nota: 0`;
- al tocar la cuarta, se llenan cuatro estrellas y pone `Nota: 4`, como en la imagen de la introducción;
- al tocar la primera, queda una estrella llena y `Nota: 1`.

**Si falla…** Si `by` sale en rojo con un error de `getValue`, faltan los `import` de `getValue` y `setValue`: **Alt + Intro** sobre `by`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Un nombre en rojo, como `Row`, `sp` o `Column` (`Unresolved reference`) | Su `import`: **Alt + Intro** › **Import** |
| Al tocar no cambia nada | La pantalla todavía pasa `nota = 0` y `onChanged = {}`: falta el paso 4 |
| Al tocar no cambia nada, con el estado creado | El estado no se creó con `mutableStateOf`, o `onChanged` no asigna `nota` (paso 4) |
| Las estrellas salen muy pequeñas o difíciles de tocar | Falta `fontSize = 40.sp` (paso 3) |
| `Unresolved reference 'EstrellasTheme'` | El proyecto no se llamó `estrellas` en el asistente: deja el nombre del tema que hay en tu `ui.theme/Theme.kt` |
| `Estrellas.kt` aparece con otro `package` o en `ui.theme` | Se creó en otra carpeta: arrástralo a `dam.estrellas` y pulsa **Refactor** (paso 3) |
| Error con `by` y `getValue` | Faltan los `import` de `getValue` y `setValue` (paso 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `estrellas` está creado con el asistente (paso 1) |  |
| La pantalla muestra cinco estrellas vacías y `Nota: 0`, centradas (paso 2) |  |
| `Estrellas.kt` está en `dam.estrellas` y la pantalla lo usa (paso 3) |  |
| En el emulador, al tocar la cuarta, cuatro estrellas llenas y `Nota: 4`; al tocar la primera, `Nota: 1` (paso 4) |  |
| Se localizan en el código el componente, el estado y dónde se cambia (pasos 3 y 4) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el flujo. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Al tocar la estrella que ya está elegida, la nota vuelve a 0: con `Nota: 4`, tocar la cuarta deja cinco estrellas vacías y `Nota: 0`. Tocar otra estrella funciona como antes.

**Pista.** El componente sabe qué estrella se ha tocado (`i`) y qué nota tiene (`nota`): basta con cambiar **qué número** pasa a `onChanged`. La pantalla no cambia.

**Debe salir**, al tocar la cuarta dos veces seguidas: primero `Nota: 4`, con cuatro estrellas llenas, y después `Nota: 0`, con las cinco vacías.

<details>
<summary>Solución</summary>

En `Estrellas.kt`:

```kotlin
                modifier = Modifier.clickable { onChanged(if (i == nota) 0 else i) }
```

- El cambio va en el componente, porque es él quien decide qué número avisa. La pantalla sigue igual: recibe un número y lo guarda.
- Con la nota 0, ninguna estrella cumple `i <= nota`: las cinco salen vacías.

</details>

---

## Más práctica

Dos experimentos sobre el estado, con el proyecto terminado. Primero se hacen y se explica lo que pasa; la explicación está en el desplegable.

### 1. Girar el móvil

Pon la nota en 4 y gira el emulador con los botones de girar de su barra. Si la pantalla no gira, activa **Auto-rotate** en los ajustes rápidos del emulador (desliza desde arriba). ¿Qué pasa con la nota? Después cambia `remember` por `rememberSaveable` (con su `import`), ejecuta otra vez y repite.

<details>
<summary>Explicación</summary>

Con `remember`, la nota vuelve a 0: al girar, Android destruye la actividad y la crea de nuevo, y lo guardado con `remember` se pierde. Con `rememberSaveable`, la nota se conserva: Android la guarda antes de destruir la actividad y la devuelve a la nueva ([apartado 3](../apuntes.md#3-el-estado-y-el-redibujado)). Qué pasa exactamente al girar, y otra forma de guardar el estado, es lo que se ve en [`giro`](A22-giro.md).

</details>

### 2. Sin `remember`

Cambia `var nota by remember { mutableStateOf(0) }` por `var nota by mutableStateOf(0)`. Android Studio lo subraya, pero compila. Ejecuta y toca la cuarta estrella. Después déjalo como estaba.

<details>
<summary>Explicación</summary>

La nota no cambia: sigue en `Nota: 0`. El toque asigna 4 al estado y Compose vuelve a ejecutar `PantallaEstrellas`; pero, sin `remember`, esa ejecución crea un estado nuevo, otra vez con 0, y dibuja ese. `mutableStateOf` hace que Compose vigile el valor; `remember` hace que el valor dure de una ejecución a la siguiente. Hacen falta los dos.

</details>

---

## Para ampliar

- **La misma miniapp en Flutter:** en la semana de Flutter, [`flutter`](A28-flutter.md) hace `estrellas` con Dart y la compara, pieza a pieza, con esta.
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
