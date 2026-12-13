# PMDM · A26 · `tableta`

**Para descargar:** el [proyecto terminado](A26-tableta.zip), la carpeta `tableta`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`tableta`** muestra dos cajas, **Lista** y **Detalle**, y las coloca según el tamaño de la pantalla: en un **móvil**, una debajo de otra (en columna); en una **tableta**, una al lado de otra (en fila). Arriba dice qué forma está usando: `Móvil: en columna` o `Tableta: en fila`.

| `tableta` en la Pixel Tablet |
|---|
| ![tableta en la Pixel Tablet: «Tableta: en fila» arriba y las cajas Lista y Detalle, una al lado de otra](../img/tableta-android.png) |

El concepto es uno: **adaptar la interfaz al tamaño de la pantalla**. La app mide la pantalla y, según lo que mide, coloca las mismas piezas de una forma u otra. Las cajas no tienen nada dentro: solo sirven para ver dónde se colocan.

Se da por hecho lo visto en [`estrellas`](A21-estrellas.md) y la `TopAppBar` de [`navegacion`](A24-navegacion.md). Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emuladores Pixel 9 y Pixel Tablet, con Android 17 (API 37)
```

### El flujo

Cada vez que se dibuja la pantalla pasa esto, en este orden:

1. **Se mide la pantalla.** Su lado más corto, en `dp`: 412 en el Pixel 9 y 800 en la Pixel Tablet, gire como gire.
2. **Se decide la forma.** Con 600 o más es una tableta; con menos, un móvil.
3. **Se dibuja.** En el móvil, las dos cajas en columna; en la tableta, en fila. El título dice cuál de las dos.

```
medir el lado más corto ──► < 600 ──► móvil:   Lista
                        │                      Detalle
                        └─► ≥ 600 ──► tableta: Lista │ Detalle
```

Los pasos van de lo grande a lo pequeño: primero, el emulador de la tableta y el proyecto; después, el **esqueleto** de la pantalla, con su barra y la pieza `Caja`, en columna; al final, el **detalle** que decide la forma según lo que mide la pantalla.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · El emulador de tableta

**Qué se consigue.** Un segundo emulador, una **Pixel Tablet**, para probar la app en una pantalla grande.

**Lo que hay que saber.**

- Un emulador simula un dispositivo concreto: su tamaño de pantalla, su densidad y su versión de Android ([apartado 8](../apuntes.md#8-pantallas-de-distintos-tamaños)).
- Con dos emuladores se ve la misma app en dos tamaños sin cambiar el código.

**Qué hay que hacer.**

1. En Android Studio, *View > Tool Windows > Device Manager* → **+** → **Create Virtual Device** → en *Tablet*, **Pixel Tablet** → **Next**. Elige la misma versión de Android que en el Pixel 9 → **Finish**.
2. Pulsa ▶ junto a la Pixel Tablet y espera a la pantalla de inicio. Después, ciérrala.

**Comprueba que…** en el *Device Manager* están **Pixel 9** y **Pixel Tablet**.

---

## Paso 2 · Crear `tableta`

**Qué se consigue.** El proyecto `tableta`, creado con el asistente como `estrellas`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). No hace falta ninguna biblioteca más.
- El tema se llama `TabletaTheme`.

**Qué hay que hacer.**

Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `tableta`, Package name `dam.tableta`, Save location `C:\dam\pmdm\tableta`.

**Comprueba que…** al pulsar ▶ con el Pixel 9, el emulador muestra **Hello Android!**.

---

## Paso 3 · El esqueleto: la barra y las cajas

**Qué se consigue.** La pantalla con su barra y las dos cajas, de momento siempre en columna.

**Lo que hay que saber.**

- `Column` coloca sus hijos uno debajo de otro, y `Row`, uno al lado de otro ([apartado 8](../apuntes.md#8-pantallas-de-distintos-tamaños)).
- `Modifier.weight(1f)` hace que cada caja ocupe una parte igual del espacio: la mitad del alto en una columna y la mitad del ancho en una fila. Solo se puede escribir dentro de un `Row` o de un `Column`, y por eso `Caja` recibe su `modifier` de quien la coloca.
- `Card` es la caja, con su fondo y sus esquinas redondeadas, y el `Box` con `Alignment.Center` pone el texto en su centro.
- La barra de arriba es un `TopAppBar`, como en `navegacion`, con su `@OptIn(ExperimentalMaterial3Api::class)`.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.tableta`), por el del desplegable, y añade los `import`.

<details>
<summary><code>app/src/main/java/dam/tableta/MainActivity.kt</code></summary>

```kotlin
// tableta: dos cajas, en columna en un móvil y en fila en una tableta
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            TabletaTheme {
                PantallaTableta()
            }
        }
    }
}

// La pantalla, de arriba abajo: la barra y las dos cajas.
// Provisional: siempre en columna
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaTableta() {
    Scaffold(
        topBar = { TopAppBar(title = { Text("Móvil: en columna") }) }
    ) { innerPadding ->
        Column(modifier = Modifier.padding(innerPadding)) {
            Caja("Lista", Modifier.weight(1f))
            Caja("Detalle", Modifier.weight(1f))
        }
    }
}

// Una caja con un texto en el centro
@Composable
fun Caja(texto: String, modifier: Modifier) {
    Card(modifier = modifier.padding(4.dp).fillMaxSize()) {
        Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
            Text(texto)
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Column(modifier = Modifier.padding(innerPadding)) { … }` | Las cajas, una debajo de otra, debajo de la barra |
| `Caja("Lista", Modifier.weight(1f))` | Una caja, con una parte igual del espacio |
| `fun Caja(texto: String, modifier: Modifier)` | La caja: una `Card` con el texto en el centro |
| `modifier.padding(4.dp).fillMaxSize()` | Un margen alrededor, y que ocupe todo su espacio |

2. Ejecútala en el Pixel 9. Después, elige la **Pixel Tablet** en la lista de dispositivos de arriba y pulsa ▶.

**Comprueba que…** en el Pixel 9, `Móvil: en columna` y las dos cajas una debajo de otra, cada una con la mitad del alto. En la tableta, lo mismo: la app todavía no mide la pantalla.

**Si falla…** Si `weight` sale en rojo dentro de `Caja`, se ha escrito allí: el `Modifier.weight(1f)` va donde se usa `Caja`, dentro del `Column`.

---

## Paso 4 · El detalle: medir la pantalla y decidir

**Qué se consigue.** La pantalla mide su lado más corto y coloca las cajas en columna en el móvil y en fila en la tableta.

**Lo que hay que saber.**

- `LocalConfiguration.current.smallestScreenWidthDp` es el lado más corto de la pantalla, en `dp`. No cambia al girar: un móvil girado sigue siendo un móvil, y una tableta sigue siendo una tableta ([apartado 8](../apuntes.md#8-pantallas-de-distintos-tamaños)).
- **600** es el límite habitual: por debajo, un móvil; desde 600, una tableta. Es la misma medida que usan las carpetas de recursos `sw600dp` de Android.
- Con un `if`, la pantalla dibuja un `Row` o un `Column` con las mismas dos cajas.
- Al girar, Android vuelve a crear la actividad y `PantallaTableta` se vuelve a ejecutar con el tamaño nuevo ([apartado 4](../apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)).

**Qué hay que hacer.**

1. Sustituye `PantallaTableta` por la del desplegable.

<details>
<summary><code>PantallaTableta</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla, de arriba abajo: la barra, que dice la forma, y las dos cajas
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaTableta() {
    // Tableta: el lado más corto de la pantalla mide al menos 600 dp
    val tableta = LocalConfiguration.current.smallestScreenWidthDp >= 600
    Scaffold(
        topBar = { TopAppBar(title = { Text(if (tableta) "Tableta: en fila" else "Móvil: en columna") }) }
    ) { innerPadding ->
        if (tableta) {
            Row(modifier = Modifier.padding(innerPadding)) {
                Caja("Lista", Modifier.weight(1f))
                Caja("Detalle", Modifier.weight(1f))
            }
        } else {
            Column(modifier = Modifier.padding(innerPadding)) {
                Caja("Lista", Modifier.weight(1f))
                Caja("Detalle", Modifier.weight(1f))
            }
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `LocalConfiguration.current.smallestScreenWidthDp >= 600` | ¿Es una tableta? El lado más corto, en `dp` |
| `Text(if (tableta) "Tableta: en fila" else "Móvil: en columna")` | El título dice qué forma se usa |
| `if (tableta) { Row(…) { … } } else { Column(…) { … } }` | Según el tamaño, en fila o en columna |

2. Ejecútala en el Pixel 9 y gíralo. Después, en la **Pixel Tablet**, y gírala.

**Comprueba que…**

- en el Pixel 9, `Móvil: en columna` y las cajas una debajo de otra; al girarlo, sigue en columna;
- en la tableta, `Tableta: en fila` y las cajas una al lado de otra, como en la imagen de la introducción; al girarla, sigue en fila.

**Si falla…** Si en la tableta sale `Móvil: en columna`, la app se está ejecutando en el Pixel 9: mira el dispositivo elegido en la lista de arriba de Android Studio.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No está la Pixel Tablet en la lista de dispositivos | Créala en el *Device Manager* (paso 1) |
| En la tableta sale `Móvil: en columna` | La app se ejecuta en el Pixel 9: elige la tableta como dispositivo (paso 4) |
| Las cajas no ocupan toda la pantalla | Falta `Modifier.weight(1f)` en cada caja (paso 3) |
| `weight` en rojo | Se ha escrito fuera de un `Row` o de un `Column` (paso 3) |
| `This material API is experimental` | Falta `@OptIn(ExperimentalMaterial3Api::class)` encima de `PantallaTableta` (paso 3) |
| `Unresolved reference 'TabletaTheme'` | El proyecto no se llamó `tableta` en el asistente: deja el nombre del tema que hay en tu `ui.theme/Theme.kt` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| La Pixel Tablet está en el *Device Manager* y arranca (paso 1) |  |
| `tableta` está creado con el asistente (paso 2) |  |
| La pantalla tiene la barra y las dos cajas, cada una con la mitad del espacio (paso 3) |  |
| En el Pixel 9, en columna; en la tableta, en fila; al girar, no cambia (paso 4) |  |
| Se localizan en el código la medida, el límite y las dos formas (paso 4) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Haz que la caja **Detalle** ocupe el doble que la caja **Lista**, en las dos formas.

**Pista.** Ahora las dos cajas tienen el mismo peso. Si una tiene más peso, el espacio se reparte según los pesos.

**Debe salir:** en el móvil, **Detalle** ocupa dos tercios del alto; en la tableta, dos tercios del ancho.

<details>
<summary>Solución</summary>

Cambia `Caja("Detalle", Modifier.weight(1f))` por `Caja("Detalle", Modifier.weight(2f))`, en el `Row` y en el `Column`.

- Con pesos 1 y 2, el espacio se reparte en tres partes: una para **Lista** y dos para **Detalle**.
- Hay que cambiarlo en los dos sitios, porque la fila y la columna son dos bloques distintos.

</details>

---

## Más práctica

### 1. El móvil girado

En el Pixel 9, gira el emulador. ¿Las cajas se ponen en fila? Mira cuánto mide el lado más corto.

<details>
<summary>Explicación</summary>

No: el Pixel 9 mide 412 × 915 `dp`, y girado, 915 × 412. Su lado más corto sigue siendo 412, menos de 600, y la app sigue siendo de móvil.

</details>

### 2. Decidir con el ancho

Cambia `smallestScreenWidthDp` por `screenWidthDp`, ejecútala en el Pixel 9 y gíralo. Después, déjalo como estaba.

<details>
<summary>Explicación</summary>

Girado, el Pixel 9 mide 915 de ancho, y con el ancho la app decide que es una tableta: `Tableta: en fila`. Con el lado más corto, la decisión depende del dispositivo y no de cómo se sujeta.

</details>

---

## Para ampliar

- **Lista y detalle juntos:** en una tableta, la caja **Lista** podría ser la lista de módulos de [`navegacion`](A24-navegacion.md), y la caja **Detalle**, el detalle del módulo elegido, sin cambiar de pantalla ([apartado 8](../apuntes.md#8-pantallas-de-distintos-tamaños)).
- **Clases de tamaño de ventana:** Material 3 llama *compacta* a la ventana de menos de 600 `dp` de ancho, *mediana* a la de 600 a 840 y *expandida* a la de más; Compose las da en la biblioteca `material3-adaptive`.
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
