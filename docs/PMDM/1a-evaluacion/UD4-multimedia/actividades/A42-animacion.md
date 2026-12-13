# PMDM · A42 · `animacion`

**Para descargar:** el [proyecto terminado](A42-animacion.zip), la carpeta `animacion`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`animacion`** muestra una estrella, el botón **Crecer** y, debajo, un contador. Al pulsar el botón, la estrella crece hasta el doble en medio segundo, poco a poco, y el botón pasa a decir **Encoger**; al pulsarlo otra vez, vuelve a su tamaño, también poco a poco. Cada vez que una animación termina, el contador suma uno. Se hace en Kotlin con Compose, con `animateFloatAsState`.

![animacion en el emulador: una estrella grande, el botón Encoger y el contador](../img/animacion.png)

El concepto es uno: la **animación implícita**. La pantalla no anima nada: solo cambia su estado (`grande`), como en `estrellas`, y con él el **valor final** del tamaño. Es la pieza, `Crecer`, la que dibuja los tamaños intermedios durante medio segundo y avisa cuando llega; con ese aviso, la pantalla cuenta las animaciones terminadas ([apartado 4](../apuntes.md#4-animaciones)). `Crecer`, en su propio archivo, sirve para cualquier contenido y cualquier tamaño final (`escala`): en la miniapp, una estrella que crece al doble.

La pantalla se construye por niveles: primero el **esqueleto**, con sus piezas provisionales; después **las piezas** de verdad, la estrella, el botón y el contador, con la estrella cambiando de tamaño **de golpe**; y al final **el detalle**: la animación, que reparte ese cambio en medio segundo.

**El código no lleva los `import`.** Cuando un nombre sale en rojo, se pone el cursor encima y se pulsa **Alt + Intro** › **Import**: Android Studio añade la línea al principio del archivo. Si propone varias, se elige la que empieza por `androidx`.

Se da por hecho lo visto en la UD2. Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al pulsar **Crecer** pasa esto, siempre en este orden:

1. **Se pulsa Crecer.** `BotonCrecer` avisa a la pantalla, que cambia su estado: `grande` pasa a `true`.
2. **La pantalla se vuelve a dibujar una vez**, con el valor final nuevo: `Crecer` recibe `grande = true`, y su tamaño final pasa de 1 a 2.
3. **Durante medio segundo, `Crecer` dibuja los tamaños intermedios**, fotograma a fotograma: 1,1… 1,5 a la mitad del tiempo… 1,9. La pantalla no se vuelve a dibujar: solo la estrella.
4. **Al llegar a 2, `Crecer` avisa** (`alTerminar`): es el evento del final de la animación. La pantalla suma uno a `terminadas` y el contador lo muestra.

```
Crecer ──► grande = true ──► se dibuja una vez (valor final 2) ──► 1,0 … 1,5 … 2,0 (medio segundo) ──► aviso: terminadas + 1
```

En la pantalla, al abrir la app y pulsar **Crecer**, la estrella crece y, al llegar al doble, el contador pasa de

```
Animaciones terminadas: 0 ──► Animaciones terminadas: 1
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `animacion`

**Qué se consigue.** El proyecto `animacion`.

**Lo que hay que saber.**

- Las animaciones de Compose vienen con Compose: no hace falta ninguna biblioteca más ([apartado 4](../apuntes.md#4-animaciones)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `animacion`, Package name `dam.animacion`, Save location `C:\dam\pmdm\animacion`.

**Comprueba que…** al elegir el Pixel 9 en la lista de dispositivos y pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto de la pantalla

**Qué se consigue.** `PantallaAnimacion`, con sus tres piezas, `Estrella`, `BotonCrecer` y `Contador`, todavía provisionales: un panel gris con su nombre. Se ve en la vista previa.

**Lo que hay que saber.**

- La pantalla **nombra sus piezas** y guarda el estado; cada pieza recibe lo que necesita y avisa de lo que pasa ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)). `Estrella` y `BotonCrecer` reciben `grande`, y `Contador`, `terminadas`; `BotonCrecer` avisa con `onPulsar`, y `Estrella`, con `alTerminar`, cuando su animación termina.
- `grande` y `terminadas` se guardan con `rememberSaveable`: no se pierden al girar. Para un número entero se usa `mutableIntStateOf` ([UD2, apartado 4](../../UD2-aplicaciones-e-interfaces/apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- **`@Preview`** dibuja una función de Compose en el panel de diseño (*Split* o *Design*, arriba a la derecha del editor), sin ejecutar la app.

**Qué hay que hacer.**

1. En `MainActivity.kt`, borra `Greeting` y `GreetingPreview` y, dentro del `Scaffold`, cambia `Greeting(…)` por `PantallaAnimacion(modifier = Modifier.padding(innerPadding))`.
2. Debajo de la clase `MainActivity`, añade el contenido del desplegable e importa lo que salga en rojo (`Color` es el de `androidx.compose.ui.graphics`).

<details>
<summary>El esqueleto, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: la estrella, el botón y el contador. Guarda el estado: si la estrella está grande
// y cuántas animaciones han terminado
@Composable
fun PantallaAnimacion(modifier: Modifier = Modifier) {
    var grande by rememberSaveable { mutableStateOf(false) }
    var terminadas by rememberSaveable { mutableIntStateOf(0) }
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Estrella(grande = grande, alTerminar = { terminadas++ })
        BotonCrecer(grande = grande, onPulsar = { grande = !grande })
        Contador(terminadas = terminadas)
    }
}

// La estrella, con sitio para crecer al doble sin tapar el botón; avisa al terminar de animarse
@Composable
fun Estrella(grande: Boolean, alTerminar: () -> Unit) {
    Provisional("Estrella")
}

// El botón: dice Crecer o Encoger según el estado, y avisa al pulsarlo
@Composable
fun BotonCrecer(grande: Boolean, onPulsar: () -> Unit) {
    Provisional("BotonCrecer")
}

// Cuántas animaciones han terminado
@Composable
fun Contador(terminadas: Int) {
    Provisional("Contador")
}

// Una pieza provisional: un panel gris con su nombre, hasta que se haga la de verdad
@Composable
fun Provisional(nombre: String) {
    Box(
        modifier = Modifier.size(width = 200.dp, height = 48.dp).background(Color.LightGray),
        contentAlignment = Alignment.Center
    ) {
        Text(nombre)
    }
}

@Preview(showBackground = true)
@Composable
fun PantallaAnimacionPreview() {
    AnimacionTheme {
        PantallaAnimacion()
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var grande by rememberSaveable { mutableStateOf(false) }` | El estado: si la estrella tiene que estar grande |
| `var terminadas by rememberSaveable { mutableIntStateOf(0) }` | El estado: cuántas animaciones han terminado |
| `Estrella(grande = grande, alTerminar = { terminadas++ })` | La estrella, que sabe si está grande; al terminar su animación, la pantalla suma uno |
| `BotonCrecer(grande = grande, onPulsar = { grande = !grande })` | El botón; al pulsarlo, la estrella pasa de pequeña a grande, o al revés |
| `Contador(terminadas = terminadas)` | Muestra cuántas animaciones han terminado |

**Comprueba que…** la vista previa muestra, en el centro, tres paneles grises: **Estrella**, **BotonCrecer** y **Contador**.

---

## Paso 3 · Las piezas: la estrella y el botón

**Qué se consigue.** `Estrella`, `BotonCrecer` y `Contador` de verdad. La estrella ya cambia de tamaño al pulsar, pero **de golpe**, sin animación.

**Lo que hay que saber.**

- **`Modifier.scale(…)`** dibuja algo más grande o más pequeño: 2f es el doble. Cambia solo cómo se dibuja, no el sitio que ocupa ([apartado 4](../apuntes.md#4-animaciones)). Por eso la estrella va en un `Box` de 160 dp de alto: al doble, no tapa el botón.
- Con un valor fijo, `scale` salta del tamaño de antes al nuevo en un solo fotograma. Es lo que arregla la animación del paso 5.
- Sin animación, no hay nada que termine: `Estrella` todavía no usa `alTerminar`, y el contador se queda en 0.

**Qué hay que hacer.**

1. Sustituye `Estrella`, `BotonCrecer` y `Contador` por los del desplegable, y borra `Provisional`: ya no hace falta.

<details>
<summary>Las piezas, en <code>MainActivity.kt</code></summary>

```kotlin
// La estrella, con sitio para crecer al doble sin tapar el botón; avisa al terminar de animarse
@Composable
fun Estrella(grande: Boolean, alTerminar: () -> Unit) {
    Box(modifier = Modifier.height(160.dp), contentAlignment = Alignment.Center) {
        Text("★", fontSize = 60.sp, modifier = Modifier.scale(if (grande) 2f else 1f)) // de golpe
    }
}

// El botón: dice Crecer o Encoger según el estado, y avisa al pulsarlo
@Composable
fun BotonCrecer(grande: Boolean, onPulsar: () -> Unit) {
    Button(onClick = onPulsar) {
        Text(if (grande) "Encoger" else "Crecer")
    }
}

// Cuántas animaciones han terminado
@Composable
fun Contador(terminadas: Int) {
    Text("Animaciones terminadas: $terminadas")
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Box(modifier = Modifier.height(160.dp), …)` | Sitio para la estrella al doble de tamaño |
| `Modifier.scale(if (grande) 2f else 1f)` | El doble si está grande; su tamaño, si no |
| `Text(if (grande) "Encoger" else "Crecer")` | El texto del botón, según el estado |
| `Text("Animaciones terminadas: $terminadas")` | El contador, en palabras |

2. Pulsa ▶ y, en el emulador, pulsa **Crecer**.

**Comprueba que…** la estrella pasa al doble **de golpe**, el botón dice **Encoger** y debajo sigue `Animaciones terminadas: 0`.

---

## Paso 4 · La pieza que anima

**Qué se consigue.** `Crecer.kt`: el componente `Crecer`, que hace crecer lo que lleva dentro hasta `escala`, poco a poco, cuando `grande` es `true`.

**Lo que hay que saber.**

- **`animateFloatAsState`** recibe el valor final (`targetValue`) y devuelve un **estado** que va cambiando, fotograma a fotograma, hasta llegar a él. Cada vez que cambia, Compose vuelve a ejecutar lo que lo lee: `Modifier.scale(actual)` ([apartado 4](../apuntes.md#4-animaciones)).
- **`tween(durationMillis = 500, easing = LinearEasing)`** dice cuánto tarda y cómo se reparte el cambio: en línea recta (a la mitad del tiempo, a la mitad del camino). Sin `easing`, Compose acelera al principio y frena al final.
- **`finishedListener`** se ejecuta al llegar: el aviso de que ha terminado. `label` es el nombre de la animación en las herramientas de Android Studio.
- `content: @Composable () -> Unit` es el contenido que se anima: lo que va entre llaves al usar `Crecer`.

**Qué hay que hacer.**

En `dam.animacion` (clic derecho > *New > Kotlin Class/File > File*), crea `Crecer.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/animacion/Crecer.kt</code></summary>

```kotlin
package dam.animacion

// Hace crecer su contenido hasta escala (2f: el doble) cuando grande es true, en medio segundo,
// y llama a alTerminar al llegar. Es una animación implícita: basta con cambiar grande
@Composable
fun Crecer(grande: Boolean, escala: Float, alTerminar: () -> Unit, content: @Composable () -> Unit) {
    val actual by animateFloatAsState(
        targetValue = if (grande) escala else 1f, // el valor final; los intermedios los pone la animación
        animationSpec = tween(durationMillis = 500, easing = LinearEasing),
        finishedListener = { alTerminar() },
        label = "crecer"
    )
    Box(modifier = Modifier.scale(actual)) {
        content()
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `fun Crecer(grande: Boolean, escala: Float, alTerminar: () -> Unit, content: …)` | Lo que recibe: si está grande, cuánto, qué hacer al terminar y el contenido |
| `targetValue = if (grande) escala else 1f` | El tamaño final |
| `tween(durationMillis = 500, easing = LinearEasing)` | Medio segundo, en línea recta |
| `finishedListener = { alTerminar() }` | Al llegar, avisa |
| `Box(modifier = Modifier.scale(actual)) { content() }` | Dibuja el contenido con el tamaño de cada fotograma |

Importa lo que salga en rojo. Para `scale`, elige `androidx.compose.ui.draw.scale`.

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 5 · El detalle: la estrella, animada

**Qué se consigue.** La estrella crece y encoge poco a poco, en medio segundo, y avisa al terminar: el contador suma uno.

**Lo que hay que saber.**

- Solo cambia `Estrella` por dentro: la estrella va dentro de `Crecer`, entre llaves, en lugar de llevar un `scale` fijo, y el `alTerminar` que recibe se lo pasa a `Crecer`. La pantalla, el botón y el contador siguen igual ([apartado 4](../apuntes.md#4-animaciones)).
- `PantallaAnimacion` se vuelve a dibujar una vez por pulsación y otra cuando cambia el contador: lo que se vuelve a ejecutar en cada fotograma es `Crecer`, que es quien lee el valor animado.

**Qué hay que hacer.**

1. Sustituye `Estrella` por la del desplegable.

<details>
<summary><code>Estrella</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La estrella, con sitio para crecer al doble sin tapar el botón; avisa al terminar de animarse
@Composable
fun Estrella(grande: Boolean, alTerminar: () -> Unit) {
    Box(modifier = Modifier.height(160.dp), contentAlignment = Alignment.Center) {
        Crecer(grande = grande, escala = 2f, alTerminar = alTerminar) {
            Text("★", fontSize = 60.sp)
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Crecer(grande = grande, escala = 2f, alTerminar = alTerminar) { … }` | Anima lo de las llaves hasta el doble cuando `grande` es `true` |
| `alTerminar = alTerminar` | Al terminar, el aviso llega a la pantalla, que suma uno al contador |
| `Text("★", fontSize = 60.sp)` | La estrella, ya sin `scale`: el tamaño lo pone `Crecer` |

2. Pulsa ▶ y, en el emulador, pulsa **Crecer** y, cuando acabe, **Encoger**. Para parar la app, ■.

**Comprueba que…**

- al abrirse la app salen la estrella pequeña, **Crecer** y `Animaciones terminadas: 0`;
- al pulsar **Crecer**, la estrella crece poco a poco hasta el doble, como en la imagen de la introducción, y, al llegar, medio segundo después, el contador pasa a `Animaciones terminadas: 1`;
- al pulsar **Encoger**, vuelve poco a poco a su tamaño y, al llegar, el contador pasa a `Animaciones terminadas: 2`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| La estrella sigue cambiando de golpe | `Estrella` todavía tiene el `Modifier.scale` fijo del paso 3 en lugar de `Crecer` (paso 5) |
| Al crecer, la estrella tapa el botón | Falta el `Box` de 160 dp de alto (paso 3) |
| El contador no pasa de 0 | Falta `finishedListener` en `Crecer` (paso 4), o `Estrella` no le pasa `alTerminar` (paso 5) |
| La animación empieza rápido y termina despacio | Falta `easing = LinearEasing` en el `tween` (paso 4) |
| `Unresolved reference 'scale'` | Falta su `import`: cursor encima, **Alt + Intro**, y `androidx.compose.ui.draw.scale` |
| La vista previa no se ve | Falta *Build > Make Project*, o la anotación `@Preview` (paso 2) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `animacion` está creado (paso 1) |  |
| La vista previa del esqueleto muestra los paneles **Estrella**, **BotonCrecer** y **Contador** (paso 2) |  |
| En el emulador, la estrella cambia de tamaño de golpe con las piezas del paso 3 (paso 3) |  |
| `Crecer.kt` compila, y en él se localizan el valor final, la duración y el aviso al terminar (paso 4) |  |
| En el emulador, la estrella crece y encoge poco a poco, y el contador suma uno al final de cada animación (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Al pulsar **Crecer**, la estrella crece y, en cuanto llega al doble, vuelve sola a su tamaño, sin pulsar nada más.

**Pista.** El aviso del final de la animación ya llega a la pantalla (`alTerminar`), y quien cambia `grande` es la pantalla. ¿Qué tiene que hacer con ese aviso, además de contar, y solo cuando la estrella está grande?

**Debe salir**, al pulsar **Crecer** una vez: la estrella crece, encoge sola, el botón vuelve a decir **Crecer** y el contador pasa de

```
Animaciones terminadas: 0 ──► Animaciones terminadas: 1 ──► Animaciones terminadas: 2
```

<details>
<summary>Solución</summary>

En `PantallaAnimacion`, lo que hace la pantalla con el aviso:

```kotlin
        Estrella(grande = grande, alTerminar = {
            terminadas++
            if (grande) grande = false
        })
```

- El aviso del final de una animación es un evento como el toque de un botón: la pieza avisa, la pantalla cambia el estado, y el cambio de estado empieza otra animación, la de encoger.
- El `if` evita cambiar el estado al terminar de encoger, que también avisa: ahí la estrella ya está pequeña.

</details>

---

## Más práctica

### 1. Pulsar a mitad de la animación

Pulsa **Crecer** y, enseguida, antes de que termine, **Encoger**. Mira la estrella y el contador.

<details>
<summary>Explicación</summary>

La estrella no salta: empieza a encoger desde el tamaño al que había llegado. El contador suma **uno solo**, medio segundo después del segundo toque. La primera animación no llega a terminar (no avisa); la segunda sale del valor de ese momento y dura otro medio segundo. Es lo bueno de las animaciones implícitas: siempre van hacia el último valor final, sin que la pantalla tenga que ocuparse.

</details>

### 2. Otra curva

En `Crecer.kt`, cambia `LinearEasing` por `FastOutSlowInEasing` (con su `import`, que añade **Alt + Intro**). Ejecuta la app y pulsa **Crecer**. Al terminar, déjalo como estaba.

<details>
<summary>Explicación</summary>

La estrella tarda lo mismo, pero ahora arranca deprisa y frena al final: se ve más natural. Es la curva que usa Compose cuando no se le dice ninguna. La duración dice cuánto tarda; la curva, cómo se reparte el cambio: con `FastOutSlowInEasing`, a la mitad del tiempo la estrella ya ha recorrido más de la mitad del camino ([apartado 4](../apuntes.md#4-animaciones)).

</details>

---

## Para ampliar

- **Otras animaciones implícitas:** `animateDpAsState`, `animateColorAsState` y `AnimatedVisibility` (para que algo aparezca o desaparezca animado).
- **Animaciones explícitas,** que se repiten o se controlan paso a paso: `Animatable` y `rememberInfiniteTransition`.
- **Dónde consultar:** los [apuntes de la UD4](../apuntes.md), con las referencias a los libros al final.
