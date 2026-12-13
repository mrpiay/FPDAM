# PMDM · A41 · `sonido`

**Para descargar:** el [proyecto terminado](A41-sonido.zip), la carpeta `sonido`, para compararlo con el propio al final y para sacar de él el sonido, `ding.wav`. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`sonido`** reproduce un sonido corto, `ding.wav` (medio segundo, un «ding»), al pulsar **Sonar**. Debajo del botón pone `Listo`; al pulsarlo, `Sonando…`, y cuando el sonido acaba, `Terminado`. Se hace en Kotlin con Compose, con el `MediaPlayer` de Android.

![sonido en el emulador: el botón Sonar y, debajo, «Terminado»](../img/sonido.png)

El concepto es uno: **reproducir un sonido** que va dentro de la app, con el ciclo de su reproductor: se crea, suena, **avisa al acabar** y se **libera** ([apartado 3](../apuntes.md#3-reproducir-un-sonido)). El sonido va en la carpeta `res/raw` del proyecto y se empaqueta en el APK (*Android Package*, el archivo que se instala) ([apartado 2](../apuntes.md#2-los-medios-de-la-app-assets-y-resraw)). La pieza, `reproducirSonido`, en su propio archivo, hace sonar `ding.wav` y avisa cuando acaba; la pantalla solo muestra en qué punto está.

La pantalla se construye por niveles: primero el **esqueleto**, con sus piezas provisionales; después **las piezas** de verdad, el botón y el estado; y al final **el detalle**, el sonido.

En el emulador, el sonido sale por los altavoces del ordenador. Que ha sonado entero se ve en la pantalla: el texto solo pasa a `Terminado` cuando llega el aviso de que ha terminado.

**El código no lleva los `import`.** Cuando un nombre sale en rojo (por ejemplo, `MediaPlayer` o `Button`), se pone el cursor encima y se pulsa **Alt + Intro** › **Import**: Android Studio añade la línea al principio del archivo. Si propone varias, se elige la que empieza por `android` o `androidx`.

Se da por hecho lo visto en la UD2 y en la UD3. Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al pulsar **Sonar** pasa esto, siempre en este orden:

1. **Se pulsa Sonar.** `BotonSonar` avisa a la pantalla, que cambia su estado a `Sonando…` y llama a `reproducirSonido`.
2. **Se crea el reproductor, carga `ding.wav` y empieza a sonar.** `reproducirSonido` termina enseguida: el sonido sigue solo, sin parar la pantalla.
3. **Al acabar el sonido, el reproductor avisa** (un **evento**). La pieza libera el reproductor y llama a la función que le dio la pantalla.
4. **La pantalla cambia su estado a `Terminado`** y se vuelve a dibujar.

```
Sonar ──► estado = Sonando… ──► crear el reproductor ──► sonar ─ ─ ─ (medio segundo) ─ ─ ─► aviso: terminado
                                                                                          ├─► liberar el reproductor
                                                                                          └─► estado = Terminado
```

En la pantalla, al abrir la app y pulsar **Sonar**, el texto de debajo del botón pasa, en este orden, por

```
Listo ──► Sonando… ──► Terminado
```

`Sonando…` dura lo que el sonido, medio segundo: aparece al pulsar y cambia a `Terminado` cuando llega el aviso.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `sonido` y poner el sonido

**Qué se consigue.** El proyecto `sonido`, con `ding.wav` en `res/raw`.

**Lo que hay que saber.**

- `MediaPlayer` es parte de Android (`android.media`): no hace falta ninguna biblioteca ni ningún permiso ([apartado 3](../apuntes.md#3-reproducir-un-sonido)).
- Un sonido de la app va en **`res/raw`**, y su nombre pasa a ser un identificador: `ding.wav` es `R.raw.ding` ([apartado 2](../apuntes.md#2-los-medios-de-la-app-assets-y-resraw)). No hace falta declararlo.

**Qué hay que hacer.**

1. Descarga [`A41-sonido.zip`](A41-sonido.zip) en *Descargas* y, en PowerShell:

   ```powershell
   Expand-Archive $HOME\Downloads\A41-sonido.zip -DestinationPath $HOME\Downloads\sonido
   ```

2. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `sonido`, Package name `dam.sonido`, Save location `C:\dam\pmdm\sonido`.
3. En la terminal de Android Studio (*View > Tool Windows > Terminal*), en `C:\dam\pmdm\sonido`:

   ```powershell
   New-Item -ItemType Directory app\src\main\res\raw
   Copy-Item $HOME\Downloads\sonido\sonido\app\src\main\res\raw\ding.wav app\src\main\res\raw
   ```

**Comprueba que…** en el panel *Project*, vista **Android**, está `app > res > raw > ding.wav`, y al pulsar ▶ el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto de la pantalla

**Qué se consigue.** `PantallaSonido`, con sus dos piezas, `BotonSonar` y `Estado`, todavía provisionales: un panel gris con su nombre. Se ve en la vista previa.

**Lo que hay que saber.**

- La pantalla **nombra sus piezas** y dice en qué orden van; cada pieza recibe lo que necesita y avisa de lo que pasa ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)). `BotonSonar` avisa con `onSonar`; `Estado` recibe el `texto`.
- `estado` se guarda con `rememberSaveable`: no se pierde al girar ([UD2, apartado 4](../../UD2-aplicaciones-e-interfaces/apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)). Por ahora, el aviso del botón no hace nada: lo de sus llaves está vacío.
- **`@Preview`** dibuja una función de Compose en el panel de diseño (*Split* o *Design*, arriba a la derecha del editor), sin ejecutar la app.

**Qué hay que hacer.**

1. En `MainActivity.kt`, borra `Greeting` y `GreetingPreview` y, dentro del `Scaffold`, cambia `Greeting(…)` por `PantallaSonido(modifier = Modifier.padding(innerPadding))`.
2. Debajo de la clase `MainActivity`, añade el contenido del desplegable.

<details>
<summary>El esqueleto, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla: el botón y, debajo, el estado. Guarda el estado y decide qué pasa al pulsar
@Composable
fun PantallaSonido(modifier: Modifier = Modifier) {
    var estado by rememberSaveable { mutableStateOf("Listo") } // Listo, Sonando… o Terminado
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        BotonSonar(onSonar = { })
        Estado(texto = estado)
    }
}

// El botón Sonar: solo avisa de que se ha pulsado
@Composable
fun BotonSonar(onSonar: () -> Unit) {
    Provisional("BotonSonar")
}

// El estado del sonido, en palabras
@Composable
fun Estado(texto: String) {
    Provisional("Estado")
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
fun PantallaSonidoPreview() {
    SonidoTheme {
        PantallaSonido()
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var estado by rememberSaveable { mutableStateOf("Listo") }` | El estado: en qué punto está el sonido |
| `BotonSonar(onSonar = { … })` | El botón; lo de las llaves es lo que pasa al pulsarlo |
| `Estado(texto = estado)` | Muestra el estado |
| `Provisional("BotonSonar")` | Ocupa el sitio de la pieza hasta que se haga |

3. Importa lo que salga en rojo con **Alt + Intro**. `Color` es el de `androidx.compose.ui.graphics`.

**Comprueba que…** la vista previa muestra, en el centro, dos paneles grises, **BotonSonar** encima de **Estado**.

---

## Paso 3 · Las piezas: el botón y el estado

**Qué se consigue.** `BotonSonar` y `Estado` de verdad. La pantalla no cambia: solo cambian las dos piezas por dentro.

**Lo que hay que saber.**

- `BotonSonar` es un `Button` que llama a `onSonar` al pulsarlo: no sabe qué hará la pantalla con el aviso. `Estado` es un `Text` con el texto que recibe.
- Cada pieza cambia sin tocar la pantalla: es lo que da nombrarlas ([UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)).

**Qué hay que hacer.**

1. Sustituye `BotonSonar` y `Estado` por los del desplegable, y borra `Provisional`: ya no hace falta.

<details>
<summary>Las piezas, en <code>MainActivity.kt</code></summary>

```kotlin
// El botón Sonar: solo avisa de que se ha pulsado
@Composable
fun BotonSonar(onSonar: () -> Unit) {
    Button(onClick = onSonar) {
        Text("Sonar")
    }
}

// El estado del sonido, en palabras
@Composable
fun Estado(texto: String) {
    Text(texto)
}
```

</details>

2. Quita los `import` que salgan en gris (**Ctrl + Alt + O**).

**Comprueba que…** la vista previa muestra el botón **Sonar** y, debajo, `Listo`.

---

## Paso 4 · La pieza que reproduce el sonido

**Qué se consigue.** `Sonido.kt`: la función `reproducirSonido`, que hace sonar `ding.wav` con `MediaPlayer` y avisa al acabar.

**Lo que hay que saber.**

- `MediaPlayer.create(context, R.raw.ding)` **crea y prepara** el reproductor: lee el archivo y lo deja listo para sonar. Necesita el contexto, como todo lo que usa los recursos de la app ([apartado 3](../apuntes.md#3-reproducir-un-sonido)).
- **`setOnCompletionListener { … }`** da la función que se ejecuta cuando el sonido acaba: el evento. Recibe el propio reproductor (`it`), que se libera con **`release()`**.
- **`start()`** empieza a sonar y vuelve enseguida.
- `alTerminar` es la función que da quien usa la pieza: la pieza no sabe qué hará con el aviso.

**Qué hay que hacer.**

En `dam.sonido` (clic derecho > *New > Kotlin Class/File > File*), crea `Sonido.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/sonido/Sonido.kt</code></summary>

```kotlin
package dam.sonido

// Reproduce ding.wav, de res/raw, y llama a alTerminar cuando acaba.
// Cada vez se crea un MediaPlayer nuevo, que se libera al terminar
fun reproducirSonido(context: Context, alTerminar: () -> Unit) {
    val reproductor = MediaPlayer.create(context, R.raw.ding) // crea el reproductor y carga el archivo
    reproductor.setOnCompletionListener {
        it.release() // libera el reproductor: ya no hace falta
        alTerminar()
    }
    reproductor.start() // empieza a sonar
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `MediaPlayer.create(context, R.raw.ding)` | Crea el reproductor con `res/raw/ding.wav`, ya preparado |
| `reproductor.setOnCompletionListener { … }` | Lo que se hace cuando el sonido acaba: el evento |
| `it.release()` | Libera el reproductor |
| `alTerminar()` | Avisa a quien usa la pieza |
| `reproductor.start()` | Empieza a sonar |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`. Si `R.raw.ding` sale en rojo, `ding.wav` no está en `res/raw` (paso 1).

---

## Paso 5 · El detalle: sonar al pulsar

**Qué se consigue.** Al pulsar **Sonar**, la pantalla pasa a `Sonando…`, suena el «ding» y, al acabar, pasa a `Terminado`.

**Lo que hay que saber.**

- `LocalContext.current` da el contexto que necesita `reproducirSonido`.
- La función entre llaves, después de `reproducirSonido(context)`, es `alTerminar`: en Kotlin, si el último parámetro es una función, se puede escribir fuera de los paréntesis. Se ejecuta **después**, cuando acaba el sonido ([UD3, apartado 4](../../UD3-persistencia-y-servicios/apuntes.md#4-lo-que-tarda-asincronía)).
- Solo cambia lo que pasa al pulsar: las piezas siguen igual.

**Qué hay que hacer.**

1. En `PantallaSonido`, añade la primera línea del desplegable al principio y cambia la línea de `BotonSonar` por el resto.

<details>
<summary>Los cambios en <code>PantallaSonido</code></summary>

```kotlin
    val context = LocalContext.current
```

```kotlin
        BotonSonar(onSonar = {
            estado = "Sonando…"
            reproducirSonido(context) {
                estado = "Terminado"
            }
        })
```

</details>

| Pieza | Qué hace |
|---|---|
| `estado = "Sonando…"` | Al pulsar, antes de que suene |
| `reproducirSonido(context) { … }` | Hace sonar `ding.wav`; lo de las llaves se ejecuta al acabar |
| `estado = "Terminado"` | Al acabar el sonido |

2. Elige el Pixel 9 en la lista de dispositivos (arriba, junto a ▶) y pulsa ▶.
3. Pulsa **Sonar**, espera un segundo y vuelve a pulsarlo. Para parar la app, ■.

**Comprueba que…**

- al abrirse la app sale `Listo`;
- al pulsar **Sonar**, el texto pasa a `Sonando…`, se oye el «ding» y, medio segundo después, el texto pasa a `Terminado`, como en la imagen de la introducción;
- al pulsarlo otra vez, vuelve a pasar por `Sonando…` y `Terminado`.

**Si falla…** Si el texto pasa a `Terminado` pero no se oye nada, sube el volumen del emulador (sus botones de volumen, en la barra lateral) y el del ordenador.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No se oye nada, pero el texto pasa a `Terminado` | El sonido se ha reproducido: sube el volumen del emulador y del ordenador |
| `Copy-Item` no encuentra `ding.wav` | `A41-sonido.zip` no se descomprimió en `Descargas\sonido` (paso 1) |
| `Unresolved reference 'raw'` o `'ding'` | `ding.wav` no está en `app\src\main\res\raw` (paso 1) |
| `Unresolved reference` en otro nombre, como `Button` o `MediaPlayer` | Falta su `import`: cursor encima y **Alt + Intro** |
| La vista previa no se ve | Falta *Build > Make Project*, o la anotación `@Preview` (paso 2) |
| Se queda en `Sonando…` | No llega el aviso: falta `setOnCompletionListener` o la llamada a `alTerminar()` (paso 4) |
| El texto no pasa de `Listo` | Falta `estado = "Sonando…"` en lo que hace el botón (paso 5) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `sonido` está creado, con `ding.wav` en `res/raw` (paso 1) |  |
| La vista previa del esqueleto muestra los paneles **BotonSonar** y **Estado** (paso 2) |  |
| La vista previa muestra el botón **Sonar** y `Listo` (paso 3) |  |
| `Sonido.kt` compila, y en él se localizan dónde se crea, dónde avisa y dónde se libera el reproductor (paso 4) |  |
| En el emulador, al pulsar **Sonar** se oye el sonido, el texto pasa por `Sonando…` y `Terminado` (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Mientras suena, el botón **Sonar** está desactivado (gris): no se puede pulsar otra vez hasta que el sonido acaba.

**Pista.** La pantalla ya sabe si está sonando: lo dice su estado. `BotonSonar` necesita saberlo; en Compose, un botón con `enabled = false` está desactivado.

**Debe salir**, al pulsar **Sonar**, el botón en gris mientras el texto dice `Sonando…`; al pulsarlo varias veces seguidas muy deprisa, se oye un solo «ding».

<details>
<summary>Solución</summary>

En `PantallaSonido`:

```kotlin
        BotonSonar(activo = estado != "Sonando…", onSonar = {
```

Y en `BotonSonar`:

```kotlin
fun BotonSonar(activo: Boolean, onSonar: () -> Unit) {
    Button(enabled = activo, onClick = onSonar) {
```

- El estado ya tenía la información: la pantalla se la da a la pieza, y la pieza solo la usa. Al cambiar a `Sonando…`, la pantalla se vuelve a dibujar con el botón desactivado; al llegar el aviso, `Terminado` lo vuelve a activar.
- Sin el cambio, cada pulsación crea otro reproductor, y los sonidos se oyen a la vez, uno encima de otro.

</details>

---

## Más práctica

### 1. Muchos sonidos a la vez

En el proyecto terminado (sin el «Hazlo tú»), pulsa **Sonar** cinco veces muy deprisa, escuchando y mirando el texto.

<details>
<summary>Explicación</summary>

Se oyen varios «ding», unos encima de otros: cada pulsación crea su reproductor, y los sonidos suenan a la vez. La pantalla pone `Terminado` en cuanto acaba el primero, aunque los demás sigan sonando: un solo estado no basta para varios sonidos a la vez (el «Hazlo tú» lo evita). Para efectos que se repiten mucho, como en un juego, `SoundPool` carga el sonido una sola vez y lo reproduce las veces que haga falta, sin crear un reproductor cada vez ([apartado 3](../apuntes.md#3-reproducir-un-sonido)).

</details>

### 2. Un sonido que no existe

En `Sonido.kt`, cambia `R.raw.ding` por `R.raw.otro` y pulsa *Build > Make Project*. Después, déjalo como estaba.

<details>
<summary>Explicación</summary>

El proyecto no compila: `R.raw.otro` sale en rojo (`Unresolved reference 'otro'`), porque `R` solo tiene los archivos que hay en `res/raw`. Android comprueba el nombre del sonido al compilar, antes de que la app llegue a ejecutarse: un nombre mal escrito no puede fallar en el móvil.

</details>

---

## Para ampliar

- **Más control del sonido:** `setVolume(izquierdo, derecho)` (de 0 a 1), `isLooping = true` para repetirlo sin parar, y `pause()` y `seekTo()` para pararlo e ir a un punto.
- **Música de Internet:** `MediaPlayer` acepta una URL (*Uniform Resource Locator*), con el permiso `INTERNET`; para listas de canciones y reproducción en segundo plano, Media3, el mismo reproductor que usa [`video`](A45-video.md).
- **Dónde consultar:** los [apuntes de la UD4](../apuntes.md), con las referencias a los libros al final.
