# PMDM · A43 · `pizarra`

**Para descargar:** el [proyecto terminado](A43-canvas-y-gestos.zip), la carpeta `pizarra`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`pizarra`** es una pizarra pequeña para dibujar con el dedo. Ocupa casi toda la pantalla, en blanco, con un renglón gris a media altura. **Un toque** pone un punto rojo donde se toca; **arrastrar** el dedo dibuja un trazo azul que lo sigue. Debajo, cuántos puntos y trazos hay (`Puntos: 2 · Trazos: 1`) y el botón **Borrar**, que lo quita todo. Se hace en Kotlin con Compose.

![pizarra en el emulador: dos puntos rojos, un trazo azul que cruza el renglón gris y, debajo, «Puntos: 2 · Trazos: 1» y el botón Borrar](../img/pizarra.png)

Son dos conceptos que van juntos:

- **Dibujar** con un **`Canvas`**: una superficie en la que se dibuja con órdenes como «una línea de aquí a allí», «un círculo con este centro» o «una ruta que pasa por estos puntos». Es un dibujo **vectorial**: se guardan figuras, no píxeles ([apartado 11](../apuntes.md#11-dibujar-con-canvas)).
- **Los gestos táctiles**: el lienzo reconoce **un toque** y **un arrastre**, y sabe en qué posición ocurren ([apartado 12](../apuntes.md#12-la-pantalla-táctil-y-los-gestos)).

Lo dibujado no se guarda en ninguna parte: son dos listas de posiciones, los puntos y los trazos. Cada vez que cambian, el lienzo se vuelve a dibujar entero con ellas.

La pantalla se construye por niveles: primero el **esqueleto**, con sus piezas provisionales; después **las piezas** de verdad, el resumen, el botón y el lienzo, que ya dibuja; y al final **el detalle**: los gestos.

En el emulador, el ratón hace de dedo: un clic es un toque, y mover el ratón con el botón pulsado es arrastrar.

**El código no lleva los `import`.** Cuando un nombre sale en rojo, se pone el cursor encima y se pulsa **Alt + Intro** › **Import**: Android Studio añade la línea al principio del archivo. Si propone varias, se elige la que empieza por `androidx.compose`.

Se da por hecho lo visto en la UD2. Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al tocar el lienzo pasa esto, en este orden:

1. **Se toca.** El lienzo reconoce el toque (`detectTapGestures`) y avisa a la pantalla con la posición, en píxeles desde la esquina de arriba a la izquierda.
2. **La pantalla añade la posición a la lista de puntos.** La lista es estado: al cambiar, el lienzo se vuelve a dibujar, ya con el punto nuevo.

Al arrastrar, en este orden:

1. **Empieza el arrastre** (`detectDragGestures`). El lienzo empieza un trazo nuevo con esa posición.
2. **Mientras se mueve el dedo**, cada posición nueva se añade al trazo, y el lienzo se vuelve a dibujar con cada una: el trazo sigue al dedo.
3. **Al soltar**, el lienzo avisa a la pantalla con el trazo entero, y la pantalla lo añade a la lista de trazos.

```
toque ──► onToque(posición) ──► puntos + posición ──► se dibuja otra vez
arrastre: empieza ──► trazo = [posición] ──► mueve ──► trazo + posición ──► se dibuja ─┐
                                                 ▲─────────────────────────────────────┘
          suelta ──► onTrazo(trazo) ──► trazos + trazo ──► se dibuja otra vez
```

En la pantalla, al abrir la app, tocar una vez y arrastrar otra, el resumen de debajo del lienzo pasa, en este orden, por

```
Puntos: 0 · Trazos: 0 ──► Puntos: 1 · Trazos: 0 ──► Puntos: 1 · Trazos: 1
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `pizarra`

**Qué se consigue.** El proyecto `pizarra`.

**Lo que hay que saber.**

- `Canvas` y los detectores de gestos vienen con Compose: no hace falta ninguna biblioteca más ([apartado 11](../apuntes.md#11-dibujar-con-canvas)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `pizarra`, Package name `dam.pizarra`, Save location `C:\dam\pmdm\pizarra`.

**Comprueba que…** al elegir el Pixel 9 en la lista de dispositivos y pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto de la pantalla

**Qué se consigue.** `PantallaPizarra`, con sus tres piezas, `Lienzo`, `Resumen` y `BotonBorrar`, todavía provisionales: un panel gris con su nombre. Se ve en la vista previa.

**Lo que hay que saber.**

- La pantalla **guarda lo dibujado** en dos listas: `puntos`, una lista de posiciones, y `trazos`, una lista de trazos, cada uno una lista de posiciones. Una posición es un **`Offset`**: un `x` y un `y`, en píxeles.
- **`mutableStateListOf`** crea una lista que es estado: al añadir o quitar algo, se vuelve a dibujar lo que la lee ([UD2, apartado 3](../../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado)).
- Las piezas reciben lo que necesitan y avisan de lo que pasa ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)): `Lienzo` recibe las dos listas y avisa con `onToque` (un punto) y `onTrazo` (un trazo terminado); `BotonBorrar` avisa con `onBorrar`.
- `Modifier.weight(1f)` da al lienzo todo el alto que dejan libre las otras piezas.
- **`@Preview`** dibuja una función de Compose en el panel de diseño (*Split* o *Design*, arriba a la derecha del editor), sin ejecutar la app.

**Qué hay que hacer.**

1. En `MainActivity.kt`, borra `Greeting` y `GreetingPreview` y, dentro del `Scaffold`, cambia `Greeting(…)` por `PantallaPizarra(modifier = Modifier.padding(innerPadding))`.
2. Debajo de la clase `MainActivity`, añade el contenido del desplegable e importa lo que salga en rojo (`Color` es el de `androidx.compose.ui.graphics`; `Offset`, el de `androidx.compose.ui.geometry`).

<details>
<summary>El esqueleto, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: el lienzo, el resumen y el botón Borrar. Guarda los puntos y los trazos
@Composable
fun PantallaPizarra(modifier: Modifier = Modifier) {
    val puntos = remember { mutableStateListOf<Offset>() }
    val trazos = remember { mutableStateListOf<List<Offset>>() }
    Column(modifier = modifier.fillMaxSize(), horizontalAlignment = Alignment.CenterHorizontally) {
        Lienzo(
            puntos = puntos,
            trazos = trazos,
            onToque = { posicion -> puntos.add(posicion) },
            onTrazo = { trazo -> trazos.add(trazo) },
            modifier = Modifier.weight(1f).fillMaxWidth()
        )
        Resumen(puntos = puntos.size, trazos = trazos.size)
        BotonBorrar(onBorrar = {
            puntos.clear()
            trazos.clear()
        })
    }
}

// El lienzo: dibuja los puntos y los trazos, y avisa de los toques y de los trazos terminados
@Composable
fun Lienzo(
    puntos: List<Offset>,
    trazos: List<List<Offset>>,
    onToque: (Offset) -> Unit,
    onTrazo: (List<Offset>) -> Unit,
    modifier: Modifier = Modifier
) {
    Provisional("Lienzo", modifier)
}

// Cuántos puntos y cuántos trazos hay
@Composable
fun Resumen(puntos: Int, trazos: Int) {
    Provisional("Resumen")
}

// El botón Borrar: solo avisa de que se ha pulsado
@Composable
fun BotonBorrar(onBorrar: () -> Unit) {
    Provisional("BotonBorrar")
}

// Una pieza provisional: un panel gris con su nombre, hasta que se haga la de verdad
@Composable
fun Provisional(nombre: String, modifier: Modifier = Modifier.size(width = 200.dp, height = 48.dp)) {
    Box(modifier = modifier.background(Color.LightGray), contentAlignment = Alignment.Center) {
        Text(nombre)
    }
}

@Preview(showBackground = true)
@Composable
fun PantallaPizarraPreview() {
    PizarraTheme {
        PantallaPizarra()
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `remember { mutableStateListOf<Offset>() }` | Los puntos: una lista de posiciones que es estado |
| `remember { mutableStateListOf<List<Offset>>() }` | Los trazos: cada uno, una lista de posiciones |
| `onToque = { posicion -> puntos.add(posicion) }` | Al tocar, un punto más |
| `onTrazo = { trazo -> trazos.add(trazo) }` | Al terminar un trazo, un trazo más |
| `Modifier.weight(1f).fillMaxWidth()` | El lienzo ocupa todo lo que queda |
| `puntos.clear()` y `trazos.clear()` | Borrar: las dos listas, vacías |

**Comprueba que…** la vista previa muestra un panel gris grande, **Lienzo**, que llena casi toda la pantalla, y debajo los paneles **Resumen** y **BotonBorrar**.

---

## Paso 3 · Las piezas: el resumen y el botón

**Qué se consigue.** `Resumen` y `BotonBorrar` de verdad.

**Lo que hay que saber.**

- `Resumen` recibe dos números y los escribe; `BotonBorrar` es un `Button` que llama a `onBorrar`. Ninguno sabe qué es un punto ni un trazo ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)).

**Qué hay que hacer.**

Sustituye `Resumen` y `BotonBorrar` por los del desplegable.

<details>
<summary>Las piezas, en <code>MainActivity.kt</code></summary>

```kotlin
// Cuántos puntos y cuántos trazos hay
@Composable
fun Resumen(puntos: Int, trazos: Int) {
    Text("Puntos: $puntos · Trazos: $trazos")
}

// El botón Borrar: solo avisa de que se ha pulsado
@Composable
fun BotonBorrar(onBorrar: () -> Unit) {
    Button(onClick = onBorrar) {
        Text("Borrar")
    }
}
```

</details>

**Comprueba que…** la vista previa muestra, debajo del panel **Lienzo**, `Puntos: 0 · Trazos: 0` y el botón **Borrar**.

---

## Paso 4 · Dibujar con `Canvas`

**Qué se consigue.** `Dibujo.kt`, con lo que sabe dibujar la pizarra (el renglón, un punto y un trazo), y el lienzo de verdad, que dibuja las dos listas. Se ve en su propia vista previa, con unos puntos y un trazo de ejemplo.

**Lo que hay que saber.**

- **`Canvas(modifier) { … }`** es una pieza de Compose con una superficie para dibujar. Lo de las llaves se ejecuta cada vez que hay que dibujarla, y dentro se usan las órdenes de dibujo ([apartado 11](../apuntes.md#11-dibujar-con-canvas)):
  - **`drawLine(color, start, end, strokeWidth)`**: una línea de un punto a otro, con su grosor;
  - **`drawCircle(color, radius, center)`**: un círculo relleno;
  - **`drawPath(path, color, style)`**: una **ruta** (`Path`), una figura hecha de tramos. `moveTo` lleva el lápiz a un punto sin dibujar; `lineTo` dibuja una recta hasta el siguiente. Con `style = Stroke(…)` se dibuja solo la línea, sin rellenar.
- Las coordenadas son **píxeles** desde la esquina de **arriba a la izquierda**: `x` crece hacia la derecha e `y` hacia abajo. **`size`** es el tamaño del lienzo: `size.height / 2` es la mitad del alto.
- `fun DrawScope.dibujarRenglon()` es una función que **solo se puede llamar dentro de un `Canvas`** (en su `DrawScope`), y por eso puede usar `size` y las órdenes de dibujo. Así cada figura tiene nombre, y el `Canvas` se lee de arriba abajo.
- El trazo necesita al menos dos posiciones para ser una línea: con una, no se dibuja nada.

**Qué hay que hacer.**

1. En `dam.pizarra` (clic derecho > *New > Kotlin Class/File > File*), crea `Dibujo.kt` con el contenido del desplegable. Para `Path` y `Color`, elige los de `androidx.compose.ui.graphics`.

<details>
<summary><code>app/src/main/java/dam/pizarra/Dibujo.kt</code></summary>

```kotlin
package dam.pizarra

// Lo que sabe dibujar la pizarra. Son funciones de DrawScope: se llaman dentro de un Canvas,
// que les da su tamaño (size) y las órdenes de dibujo (drawLine, drawCircle, drawPath)

// El renglón: una línea gris de lado a lado, a media altura
fun DrawScope.dibujarRenglon() {
    val y = size.height / 2
    drawLine(color = Color.LightGray, start = Offset(0f, y), end = Offset(size.width, y), strokeWidth = 4f)
}

// Un punto: un círculo rojo, relleno, de 20 píxeles de radio
fun DrawScope.dibujarPunto(centro: Offset) {
    drawCircle(color = Color.Red, radius = 20f, center = centro)
}

// Un trazo: una ruta (Path) que va de un punto al siguiente, dibujada como una línea azul de 10 píxeles
fun DrawScope.dibujarTrazo(puntos: List<Offset>) {
    if (puntos.size < 2) return // con un solo punto todavía no hay línea
    val ruta = Path()
    ruta.moveTo(puntos.first().x, puntos.first().y) // el lápiz, al primer punto
    for (punto in puntos.drop(1)) {
        ruta.lineTo(punto.x, punto.y) // una recta hasta el siguiente
    }
    drawPath(path = ruta, color = Color.Blue, style = Stroke(width = 10f, cap = StrokeCap.Round, join = StrokeJoin.Round))
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `drawLine(…, start = Offset(0f, y), end = Offset(size.width, y), …)` | Una línea de lado a lado, a la altura `y` |
| `drawCircle(color = Color.Red, radius = 20f, center = centro)` | Un círculo relleno en `centro` |
| `ruta.moveTo(…)` y `ruta.lineTo(…)` | La ruta: empieza en el primer punto y va de recta en recta |
| `drawPath(path = ruta, …, style = Stroke(width = 10f, …))` | Dibuja la ruta como una línea de 10 píxeles, con las puntas y las esquinas redondeadas |

2. En `dam.pizarra`, crea `Lienzo.kt` con el contenido del desplegable, y borra de `MainActivity.kt` el `Lienzo` provisional y `Provisional`: ya no hacen falta.

<details>
<summary><code>app/src/main/java/dam/pizarra/Lienzo.kt</code></summary>

```kotlin
package dam.pizarra

// El lienzo: dibuja el renglón, los puntos y los trazos
@Composable
fun Lienzo(
    puntos: List<Offset>,
    trazos: List<List<Offset>>,
    onToque: (Offset) -> Unit,
    onTrazo: (List<Offset>) -> Unit,
    modifier: Modifier = Modifier
) {
    Canvas(modifier = modifier) {
        dibujarRenglon()
        for (punto in puntos) dibujarPunto(punto)
        for (trazo in trazos) dibujarTrazo(trazo)
    }
}

@Preview(showBackground = true, widthDp = 300, heightDp = 300)
@Composable
fun LienzoPreview() {
    Lienzo(
        puntos = listOf(Offset(150f, 150f), Offset(600f, 250f)),
        trazos = listOf(listOf(Offset(100f, 600f), Offset(350f, 400f), Offset(600f, 700f))),
        onToque = {},
        onTrazo = {},
        modifier = Modifier.fillMaxSize()
    )
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Canvas(modifier = modifier) { … }` | La superficie; lo de las llaves la dibuja |
| `dibujarRenglon()` | Primero, el renglón, para que quede debajo |
| `for (punto in puntos) dibujarPunto(punto)` | Un círculo por cada punto |
| `for (trazo in trazos) dibujarTrazo(trazo)` | Una ruta por cada trazo |
| `LienzoPreview()` | El lienzo con dos puntos y un trazo de ejemplo, para verlo sin tocar |

3. Quita los `import` que salgan en gris en `MainActivity.kt` (**Ctrl + Alt + O**).

**Comprueba que…** en `Lienzo.kt`, la vista previa muestra el renglón gris a media altura, dos puntos rojos arriba y un trazo azul en forma de V abajo; y en `MainActivity.kt`, la de la pantalla muestra el lienzo en blanco, con el renglón, encima del resumen y el botón.

---

## Paso 5 · El detalle: los gestos

**Qué se consigue.** El lienzo reconoce un toque y un arrastre: un toque pone un punto, y un arrastre dibuja un trazo que sigue al dedo.

**Lo que hay que saber.**

- **`Modifier.pointerInput(Unit) { … }`** recibe lo que hace el dedo sobre una pieza. Dentro se usa un **detector de gestos**, que convierte los toques sueltos en un gesto con nombre ([apartado 12](../apuntes.md#12-la-pantalla-táctil-y-los-gestos)):
  - **`detectTapGestures(onTap = { posicion -> … })`**: un toque (bajar y subir el dedo sin moverlo). `posicion` es dónde, en píxeles del lienzo;
  - **`detectDragGestures(onDragStart, onDragEnd) { cambio, _ -> … }`**: un arrastre. `onDragStart` recibe dónde empieza; lo de las llaves se ejecuta con cada movimiento, y `cambio.position` es la posición nueva; `onDragEnd`, al soltar.
- Van en dos `pointerInput` seguidos: cada uno reconoce su gesto. Si el dedo se mueve, es un arrastre, y el toque no cuenta.
- **El trazo que se está dibujando**, `actual`, es estado del propio lienzo: la pantalla no lo necesita hasta que se suelta. Cada posición nueva crea una lista nueva (`actual + cambio.position`), y por eso el lienzo se vuelve a dibujar y el trazo sigue al dedo. Al soltar, `onTrazo` avisa con el trazo entero.
- `pointerInput(Unit)` se prepara una sola vez, al mostrarse el lienzo. Por eso lo que hace con cada gesto (cambiar `actual`, llamar a `onToque` y `onTrazo`) tiene que valer para toda la vida del lienzo: aquí vale, porque solo cambia estado y listas que se crean una vez.

**Qué hay que hacer.**

1. Sustituye `Lienzo` (sin tocar `LienzoPreview`) por el del desplegable. Para `pointerInput`, elige `androidx.compose.ui.input.pointer.pointerInput`.

<details>
<summary><code>Lienzo</code>, en <code>Lienzo.kt</code></summary>

```kotlin
// El lienzo: dibuja el renglón, los puntos y los trazos, y reconoce dos gestos.
// Un toque avisa con onToque; un arrastre se va dibujando y, al soltar, avisa con onTrazo
@Composable
fun Lienzo(
    puntos: List<Offset>,
    trazos: List<List<Offset>>,
    onToque: (Offset) -> Unit,
    onTrazo: (List<Offset>) -> Unit,
    modifier: Modifier = Modifier
) {
    var actual by remember { mutableStateOf(listOf<Offset>()) } // el trazo que se está dibujando
    Canvas(
        modifier = modifier
            .pointerInput(Unit) {
                detectTapGestures(onTap = { posicion -> onToque(posicion) })
            }
            .pointerInput(Unit) {
                detectDragGestures(
                    onDragStart = { posicion -> actual = listOf(posicion) },
                    onDragEnd = {
                        onTrazo(actual)
                        actual = listOf()
                    }
                ) { cambio, _ -> actual = actual + cambio.position }
            }
    ) {
        dibujarRenglon()
        for (punto in puntos) dibujarPunto(punto)
        for (trazo in trazos) dibujarTrazo(trazo)
        dibujarTrazo(actual)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var actual by remember { mutableStateOf(listOf<Offset>()) }` | El trazo que se está dibujando, mientras el dedo se mueve |
| `detectTapGestures(onTap = { posicion -> onToque(posicion) })` | Un toque: avisa con la posición |
| `onDragStart = { posicion -> actual = listOf(posicion) }` | Empieza un trazo nuevo, con su primera posición |
| `{ cambio, _ -> actual = actual + cambio.position }` | Con cada movimiento, una posición más |
| `onDragEnd = { onTrazo(actual); … }` | Al soltar, avisa con el trazo entero y empieza de cero |
| `dibujarTrazo(actual)` | Dibuja también el trazo que se está haciendo |

2. Pulsa ▶ y, en el emulador, haz un clic en el lienzo; después, pulsa el botón del ratón, muévelo dibujando una curva y suéltalo. Por último, pulsa **Borrar**. Para parar la app, ■.

**Comprueba que…**

- al abrirse la app sale el lienzo en blanco con el renglón y `Puntos: 0 · Trazos: 0`;
- el clic pone un punto rojo donde se ha hecho y el resumen pasa a `Puntos: 1 · Trazos: 0`;
- al arrastrar, la línea azul sigue al ratón mientras se mueve, y el resumen no cambia hasta soltar: entonces pasa a `Puntos: 1 · Trazos: 1`;
- **Borrar** deja el lienzo en blanco, con el renglón, y `Puntos: 0 · Trazos: 0`.

**Si falla…** Si el trazo solo aparece al soltar, falta `dibujarTrazo(actual)` al final del `Canvas`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| La vista previa del lienzo sale en blanco | Falta *Build > Make Project*, o las listas de ejemplo de `LienzoPreview` (paso 4) |
| No se ve el trazo, solo los puntos | El trazo tiene una sola posición, o falta `style = Stroke(…)` y la ruta se rellena sin verse (paso 4) |
| El trazo solo aparece al soltar | Falta `dibujarTrazo(actual)` al final del `Canvas` (paso 5) |
| Al tocar no pasa nada | Falta el `pointerInput` con `detectTapGestures`, o el lienzo no tiene tamaño: falta `Modifier.weight(1f)` en la pantalla (pasos 2 y 5) |
| El punto sale lejos de donde se toca | Se usa la posición de la pantalla en lugar de la del lienzo: la que da el detector ya es la del lienzo (paso 5) |
| `Unresolved reference` en `Path`, `Offset` o `pointerInput` | Falta su `import`: cursor encima y **Alt + Intro**, con el de `androidx.compose` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `pizarra` está creado (paso 1) |  |
| La vista previa del esqueleto muestra el panel **Lienzo**, grande, y debajo **Resumen** y **BotonBorrar** (paso 2) |  |
| La vista previa muestra `Puntos: 0 · Trazos: 0` y el botón **Borrar** (paso 3) |  |
| La vista previa del lienzo muestra el renglón, dos puntos y un trazo en V, y en `Dibujo.kt` se localizan la línea, el círculo y la ruta (paso 4) |  |
| En el emulador, un clic pone un punto, un arrastre dibuja un trazo que sigue al ratón, **Borrar** lo quita todo y el resumen cuenta los puntos y los trazos (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Cada trazo empieza y termina con un punto negro, de 10 píxeles de radio, para que se vea dónde empezó y dónde acabó.

**Pista.** Es solo dibujo: `dibujarTrazo` ya tiene todas las posiciones del trazo, y sabe dibujar círculos con `drawCircle`. ¿Cuáles son la primera y la última?

**Debe salir**, al arrastrar, un punto negro donde empieza el trazo y otro, que se mueve con el ratón, al final; el resumen cuenta igual que antes.

<details>
<summary>Solución</summary>

En `dibujarTrazo`, al final, después de `drawPath`:

```kotlin
    drawCircle(color = Color.Black, radius = 10f, center = puntos.first())
    drawCircle(color = Color.Black, radius = 10f, center = puntos.last())
```

- El lienzo se vuelve a dibujar entero con cada cambio, y cada trazo con él: mientras se arrastra, `puntos.last()` es la posición del dedo, y el punto negro lo sigue.
- No cambia nada de los gestos ni de la pantalla: el dibujo de un trazo está en una sola función.

</details>

---

## Más práctica

### 1. Girar con un dibujo hecho

Dibuja unos puntos y un trazo y gira el emulador (si no gira, activa **Auto-rotate** en los ajustes rápidos).

<details>
<summary>Explicación</summary>

El dibujo desaparece y vuelve `Puntos: 0 · Trazos: 0`: al girar, Android crea otra vez la actividad, y lo guardado con `remember` se pierde ([UD2, apartado 4](../../UD2-aplicaciones-e-interfaces/apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)). Para conservarlo, las listas irían en un ViewModel ([UD2, apartado 5](../../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-viewmodel-el-estado-fuera-de-la-actividad)). Aunque se guardara, al girar cambian el ancho y el alto del lienzo, y las posiciones, que son píxeles, ya no caen en el mismo sitio del dibujo.

</details>

### 2. Un trazo de una sola posición

Pulsa el botón del ratón, muévelo muy poco y suéltalo enseguida. Mira el lienzo y el resumen.

<details>
<summary>Explicación</summary>

Según cuánto se mueva, sale un punto rojo y el resumen suma un punto (el detector lo toma como un toque), o sale una línea muy corta y suma un trazo. El detector de arrastre solo empieza cuando el dedo se ha movido una distancia mínima (en inglés, *touch slop*): por debajo, es un toque. Por eso los dos gestos no se confunden: el mismo movimiento es una cosa o la otra, nunca las dos ([apartado 12](../apuntes.md#12-la-pantalla-táctil-y-los-gestos)).

</details>

---

## Para ampliar

- **Más gestos:** `detectTapGestures` también reconoce la doble pulsación (`onDoubleTap`) y la pulsación larga (`onLongPress`); `detectTransformGestures` reconoce pellizcar para ampliar y girar con dos dedos.
- **Más dibujo:** `drawRect` (rectángulos), `drawArc` (arcos), `drawText` (texto, con un `TextMeasurer`) y `drawImage` (un mapa de bits); y `Modifier.drawBehind`, para dibujar detrás de cualquier pieza sin un `Canvas`.
- **Dónde consultar:** los [apuntes de la UD4](../apuntes.md), con las referencias a los libros al final.
