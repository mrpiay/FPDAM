# PMDM · A27 · `intents`

**Para descargar:** el [proyecto terminado](A27-intents.zip), la carpeta `intents`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`intents`** es una pantalla con cinco botones, y cada uno pide a Android que abra algo:

1. **Abrir la segunda pantalla:** otra actividad de la propia app, que muestra el mensaje que le llega.
2. **Compartir un texto:** sale la lista de apps que pueden compartirlo, para elegir una.
3. **Abrir una web:** se abre el navegador con esa dirección.
4. **Marcar un teléfono:** se abre el marcador con el número escrito, sin llamar.
5. **Ver una dirección en el mapa:** se abre la app de mapas en esa dirección.

El concepto es uno: el **intent**, el mensaje con el que se pide a Android que abra algo. Si dice **qué actividad** se abre, es un intent **explícito** (el botón 1); si dice **qué se quiere hacer** y con qué datos, es **implícito**, y Android busca una app que sepa hacerlo (los botones 2 a 5). Si no hay ninguna, la app lo dice en lugar de cerrarse.

Se da por hecho lo visto en [`estrellas`](A21-estrellas.md) y la pila de pantallas de [`navegacion`](A24-navegacion.md). Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37), con Google Play
```

### El flujo

Al pulsar **Ver una dirección en el mapa** pasa esto, en este orden:

1. **Se crea el intent**: la acción `ACTION_VIEW` («ver») y los datos, la dirección `geo:0,0?q=Puerta del Sol, Madrid`.
2. **Se lanza** con `startActivity(intent)`. La app no sabe qué app de mapas hay en el móvil: se lo pide a Android.
3. **Android busca** las apps que atienden esa acción con ese tipo de dirección (las que lo dicen en su manifiesto) y abre una. Si hay varias, pregunta cuál.
4. **Se abre la app de mapas** en esa dirección, encima de `intents`. Con «atrás», se vuelve a `intents`.
5. **Si no hay ninguna app** que lo atienda, `startActivity` lanza un error, `ActivityNotFoundException`; la app lo captura y muestra un aviso, `No hay ninguna app para esto`.

```
botón ──► Intent(ACTION_VIEW, geo:…) ──► startActivity ──► Android busca ──► app de mapas, encima
                                                                       └──► ninguna ──► aviso
```

Con el intent explícito, el paso 3 no hace falta: el intent ya dice qué actividad abrir.

Los pasos van de lo grande a lo pequeño: primero, el **esqueleto**, la pantalla con los cinco botones, que todavía no hacen nada; después, una **pieza** por botón: la segunda actividad, compartir y los tres que abren otras apps.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `android` o `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `intents`

**Qué se consigue.** El proyecto `intents`, creado con el asistente como `estrellas`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)). El tema se llama `IntentsTheme`.
- No hace falta ninguna biblioteca más: los intents son de Android.

**Qué hay que hacer.**

Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `intents`, Package name `dam.intents`, Save location `C:\dam\pmdm\intents`.

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 2 · El esqueleto: la pantalla con los botones

**Qué se consigue.** La pantalla con los cinco botones, uno debajo de otro, que de momento no hacen nada.

**Lo que hay que saber.**

- Cada botón será un intent. La pantalla solo los coloca: lo que hace cada uno irá en una función con nombre, en otro archivo ([apartado 11](../apuntes.md#11-intents-abrir-otra-pantalla-y-otras-apps)).
- `Arrangement.spacedBy(8.dp, Alignment.CenterVertically)` separa los botones 8 `dp` y los centra en vertical.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.intents`), por el del desplegable, y añade los `import`.

<details>
<summary><code>app/src/main/java/dam/intents/MainActivity.kt</code></summary>

```kotlin
// intents: abrir otra actividad de la app y pedir cosas a otras apps
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            IntentsTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaIntents(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla, de arriba abajo: un botón por intent
@Composable
fun PantallaIntents(modifier: Modifier = Modifier) {
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterVertically),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Button(onClick = {}) { Text("Abrir la segunda pantalla") }
        Button(onClick = {}) { Text("Compartir un texto") }
        Button(onClick = {}) { Text("Abrir una web") }
        Button(onClick = {}) { Text("Marcar un teléfono") }
        Button(onClick = {}) { Text("Ver una dirección en el mapa") }
    }
}
```

</details>

2. Pulsa ▶.

**Comprueba que…** salen los cinco botones, uno debajo de otro y centrados. Al pulsarlos no pasa nada.

---

## Paso 3 · Intent explícito: la segunda actividad

**Qué se consigue.** Una segunda actividad, `SegundaActivity`, que el primer botón abre con un mensaje.

**Lo que hay que saber.**

- Una app puede tener **varias actividades**, y cada una tiene que estar declarada en el manifiesto. Android Studio la declara solo al crearla con *New > Activity* ([apartado 11](../apuntes.md#11-intents-abrir-otra-pantalla-y-otras-apps)).
- **Intent explícito**: `Intent(context, SegundaActivity::class.java)` dice qué actividad se abre. `::class.java` es la clase de la actividad, como la pide Android.
- **Los extras** son datos que viajan con el intent: `putExtra("mensaje", …)` los pone, y la actividad que se abre los lee con `intent.getStringExtra("mensaje")`. Si no viniera, devuelve `null`, y `?: "Sin mensaje"` da un texto en su lugar.
- `startActivity(intent)` lanza el intent. Lo tiene el **`Context`**, que en un composable da `LocalContext.current`.
- La actividad nueva se pone **encima** de la anterior, como una pantalla de navegación ([apartado 7](../apuntes.md#7-navegación-entre-pantallas)). `finish()` la cierra y se vuelve a la de debajo, igual que «atrás».

**Qué hay que hacer.**

1. En el panel *Project*, clic derecho sobre `dam.intents` → *New > Activity > Empty Activity* → Activity Name `SegundaActivity`, sin marcar *Launcher Activity* → **Finish**.
2. Sustituye todo `SegundaActivity.kt`, menos la primera línea, por el del desplegable, y añade los `import`.

<details>
<summary><code>app/src/main/java/dam/intents/SegundaActivity.kt</code></summary>

```kotlin
// La segunda actividad: muestra el mensaje que trae el intent que la abrió
class SegundaActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val mensaje = intent.getStringExtra("mensaje") ?: "Sin mensaje"
        enableEdgeToEdge()
        setContent {
            IntentsTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaSegunda(
                        mensaje = mensaje,
                        onVolver = { finish() },
                        modifier = Modifier.padding(innerPadding)
                    )
                }
            }
        }
    }
}

// La pantalla, de arriba abajo: el mensaje recibido y el botón de volver
@Composable
fun PantallaSegunda(mensaje: String, onVolver: () -> Unit, modifier: Modifier = Modifier) {
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterVertically),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text("Recibido: $mensaje")
        Button(onClick = onVolver) { Text("Volver") }
    }
}
```

</details>

3. Crea en `dam.intents` el archivo `Intents` (*New > Kotlin Class/File* → **File**), con el contenido del desplegable debajo de la línea `package`, y añade los `import`.

<details>
<summary><code>app/src/main/java/dam/intents/Intents.kt</code></summary>

```kotlin
// Intent explícito: abre SegundaActivity, de esta app, y le pasa un mensaje
fun abrirSegunda(context: Context) {
    val intent = Intent(context, SegundaActivity::class.java)
    intent.putExtra("mensaje", "Hola desde la primera pantalla")
    context.startActivity(intent)
}
```

</details>

4. En `PantallaIntents`, añade como primera línea, antes de la `Column`:

   ```kotlin
       val context = LocalContext.current
   ```

   y cambia el primer botón por:

   ```kotlin
           Button(onClick = { abrirSegunda(context) }) { Text("Abrir la segunda pantalla") }
   ```

5. Pulsa ▶, pulsa **Abrir la segunda pantalla** y después **Volver**. Ábrela otra vez y vuelve con «atrás».

**Comprueba que…**

- en `AndroidManifest.xml` hay un `<activity android:name=".SegundaActivity" …>`: lo puso Android Studio;
- el botón abre una pantalla que dice `Recibido: Hola desde la primera pantalla`;
- **Volver** y «atrás» vuelven a los cinco botones.

**Si falla…** Si la app se cierra al pulsar el botón, `SegundaActivity` no está en el manifiesto: se creó como archivo de Kotlin y no con *New > Activity*.

---

## Paso 4 · Intent implícito: compartir un texto

**Qué se consigue.** El segundo botón comparte un texto con la app que se elija.

**Lo que hay que saber.**

- **Intent implícito**: dice qué se quiere hacer, y Android busca quién lo hace ([apartado 11](../apuntes.md#11-intents-abrir-otra-pantalla-y-otras-apps)). Para compartir, la acción es **`ACTION_SEND`** («enviar»).
- `type = "text/plain"` dice qué se envía, texto; el texto va en el extra **`EXTRA_TEXT`**.
- **`Intent.createChooser(intent, "Compartir con")`** envuelve el intent en el **selector**: la lista de apps que pueden hacerlo, con ese título, para elegir una cada vez. Si no hay ninguna, lo dice el propio selector.

**Qué hay que hacer.**

1. En `Intents.kt`, añade la función del desplegable.

<details>
<summary><code>compartir</code>, en <code>Intents.kt</code></summary>

```kotlin
// Intent implícito: pide compartir un texto, y Android muestra el selector de apps
fun compartir(context: Context, texto: String) {
    val intent = Intent(Intent.ACTION_SEND)
    intent.type = "text/plain"
    intent.putExtra(Intent.EXTRA_TEXT, texto)
    context.startActivity(Intent.createChooser(intent, "Compartir con"))
}
```

</details>

2. En `PantallaIntents`, cambia el segundo botón por:

   ```kotlin
           Button(onClick = { compartir(context, "Estoy aprendiendo intents en Android") }) { Text("Compartir un texto") }
   ```

3. Pulsa ▶ y pulsa **Compartir un texto**. Elige una app de la lista, mira el texto y vuelve con «atrás» sin enviar nada.

**Comprueba que…** sale el selector con el título **Compartir con** y las apps del emulador que comparten texto (por ejemplo, Mensajes o Gmail), y que la app elegida se abre con el texto `Estoy aprendiendo intents en Android` ya escrito.

---

## Paso 5 · Intents implícitos: web, teléfono y mapa

**Qué se consigue.** Los tres últimos botones abren el navegador, el marcador y los mapas; si un intent no tiene app, sale un aviso.

**Lo que hay que saber.**

- Los datos de estos intents van en una dirección, un **`Uri`**, cuyo esquema dice qué es: `https:` una web, `tel:` un teléfono, `geo:0,0?q=…` un sitio que buscar en el mapa. `Uri.parse("…")` convierte el texto en `Uri`, y `Uri.encode(…)` prepara la dirección para ir dentro de él (los espacios y las comas) ([apartado 11](../apuntes.md#11-intents-abrir-otra-pantalla-y-otras-apps)).
- **`ACTION_VIEW`** es «ver»: la web en el navegador, la dirección en el mapa. **`ACTION_DIAL`** abre el marcador con el número escrito, sin llamar: llamar directamente necesita un permiso, y así decide la persona.
- **Si no hay ninguna app** para un intent implícito, `startActivity` lanza **`ActivityNotFoundException`** y, si nadie lo captura, la app se cierra. `lanzar` lo captura con `try { … } catch (e: ActivityNotFoundException) { … }` y muestra un aviso.
- El aviso es un **`Toast`**: un texto que sale un momento abajo y se va solo ([apartado 9](../apuntes.md#9-diálogos-avisos-y-menús)).

**Qué hay que hacer.**

1. En `Intents.kt`, añade las funciones del desplegable. Si `Uri` ofrece varias, elige `android.net.Uri`.

<details>
<summary><code>abrirWeb</code>, <code>marcar</code>, <code>abrirMapa</code> y <code>lanzar</code>, en <code>Intents.kt</code></summary>

```kotlin
// Intents implícitos: ver una web, marcar un número y ver una dirección en un mapa
fun abrirWeb(context: Context, url: String) {
    lanzar(context, Intent(Intent.ACTION_VIEW, Uri.parse(url)))
}

fun marcar(context: Context, telefono: String) {
    lanzar(context, Intent(Intent.ACTION_DIAL, Uri.parse("tel:$telefono")))
}

fun abrirMapa(context: Context, direccion: String) {
    lanzar(context, Intent(Intent.ACTION_VIEW, Uri.parse("geo:0,0?q=" + Uri.encode(direccion))))
}

// Lanza el intent; si no hay ninguna app que lo atienda, lo dice en vez de cerrarse
fun lanzar(context: Context, intent: Intent) {
    try {
        context.startActivity(intent)
    } catch (e: ActivityNotFoundException) {
        Toast.makeText(context, "No hay ninguna app para esto", Toast.LENGTH_SHORT).show()
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Intent(Intent.ACTION_VIEW, Uri.parse(url))` | «Ver esta web»: la abre el navegador |
| `Intent(Intent.ACTION_DIAL, Uri.parse("tel:$telefono"))` | «Marcar este número»: abre el marcador, sin llamar |
| `Uri.parse("geo:0,0?q=" + Uri.encode(direccion))` | «Buscar esta dirección en el mapa» |
| `try { context.startActivity(intent) }` | Lanza el intent |
| `catch (e: ActivityNotFoundException) { Toast… }` | Si ninguna app lo atiende, avisa en vez de cerrarse |

2. En `PantallaIntents`, cambia los tres últimos botones por:

   ```kotlin
           Button(onClick = { abrirWeb(context, "https://developer.android.com") }) { Text("Abrir una web") }
           Button(onClick = { marcar(context, "600000000") }) { Text("Marcar un teléfono") }
           Button(onClick = { abrirMapa(context, "Puerta del Sol, Madrid") }) { Text("Ver una dirección en el mapa") }
   ```

3. Pulsa ▶ y pulsa los tres botones, volviendo con «atrás» después de cada uno.

**Comprueba que…**

- **Abrir una web** abre el navegador en `developer.android.com`;
- **Marcar un teléfono** abre el marcador con `600000000` escrito, sin llamar;
- **Ver una dirección en el mapa** abre la app de mapas buscando la Puerta del Sol; si el emulador no tiene ninguna, sale abajo `No hay ninguna app para esto` y la app sigue abierta;
- con «atrás», cada vez se vuelve a `intents`.

**Si falla…** Si la app se cierra al pulsar uno de los tres, el intent no pasa por `lanzar`: no hay ninguna app para él y nadie captura el error.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Un nombre en rojo (`Unresolved reference`) | Su `import`: **Alt + Intro** › **Import** |
| `Unresolved reference 'context'` en un botón | Falta `val context = LocalContext.current` al principio de `PantallaIntents` (paso 3) |
| La app se cierra al abrir la segunda pantalla | `SegundaActivity` no está en el manifiesto: créala con *New > Activity* (paso 3) |
| La segunda pantalla dice `Recibido: Sin mensaje` | La clave del extra no es igual al ponerlo y al leerlo: `"mensaje"` en los dos (paso 3) |
| `Uri.parse` en rojo, o no existe `encode` | Se importó otro `Uri`: tiene que ser `android.net.Uri` (paso 5) |
| La app se cierra con la web, el teléfono o el mapa | El intent no pasa por `lanzar`, que captura `ActivityNotFoundException` (paso 5) |
| En el selector no sale ninguna app | El emulador no tiene apps que compartan texto: el selector lo dice, y la app sigue abierta |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `intents` está creado y la pantalla tiene los cinco botones (pasos 1 y 2) |  |
| `SegundaActivity` está en el manifiesto y muestra el mensaje recibido; **Volver** y «atrás» vuelven (paso 3) |  |
| **Compartir un texto** abre el selector, y la app elegida recibe el texto (paso 4) |  |
| La web, el teléfono y el mapa abren su app, o sale el aviso si no la hay (paso 5) |  |
| Se distingue en el código el intent explícito de los implícitos (pasos 3 a 5) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Añade un sexto botón, **Escribir un correo**, que abre la app de correo con la dirección `buzon@ejemplo.com` como destinatario.

**Pista.** Es como marcar un teléfono: otra acción y otro esquema. La acción para escribir a alguien es `Intent.ACTION_SENDTO`, y el esquema de los correos, `mailto:`. Pasa por `lanzar`, por si no hay app de correo.

**Debe salir:** al pulsarlo, la app de correo con un mensaje nuevo para `buzon@ejemplo.com`; si no hay ninguna, el aviso `No hay ninguna app para esto`.

<details>
<summary>Solución</summary>

En `Intents.kt`:

```kotlin
fun escribirCorreo(context: Context, correo: String) {
    lanzar(context, Intent(Intent.ACTION_SENDTO, Uri.parse("mailto:$correo")))
}
```

En `PantallaIntents`, después del último botón:

```kotlin
        Button(onClick = { escribirCorreo(context, "buzon@ejemplo.com") }) { Text("Escribir un correo") }
```

- Es un intent implícito más: la acción dice qué se quiere hacer, y el esquema del `Uri`, con qué.
- Pasa por `lanzar` porque no todos los móviles tienen una app de correo configurada.

</details>

---

## Más práctica

### 1. Una dirección que nadie abre

En el botón de la web, cambia `"https://developer.android.com"` por `"dam://developer.android.com"`. Ejecuta y pulsa el botón. Después quita el `try` y el `catch` de `lanzar` (deja solo `context.startActivity(intent)`) y repite. Déjalo todo como estaba.

<details>
<summary>Explicación</summary>

Con `lanzar` completo sale el aviso `No hay ninguna app para esto`: ninguna app dice en su manifiesto que abra direcciones `dam:`. Sin el `catch`, la app se cierra: `startActivity` lanza `ActivityNotFoundException` y nadie lo captura. Con los intents implícitos, la app nunca sabe qué hay instalado en el móvil; por eso se capturan.

</details>

### 2. Compartir sin selector

En `compartir`, cambia `context.startActivity(Intent.createChooser(intent, "Compartir con"))` por `context.startActivity(intent)`. Ejecuta y pulsa **Compartir un texto**. Después déjalo como estaba.

<details>
<summary>Explicación</summary>

Ahora decide Android: si hay varias apps, muestra su propia lista, sin el título **Compartir con**; si solo hay una, la abre directamente; y si no hay ninguna, `startActivity` lanza `ActivityNotFoundException`, como en el experimento anterior. Con `createChooser` sale **siempre** el selector, con un título propio, y si no hay ninguna app lo dice él en lugar de lanzar un error.

</details>

---

## Para ampliar

- **Recibir intents:** una actividad puede anunciar en su manifiesto, con un `<intent-filter>`, que sabe hacer una acción (por ejemplo, recibir textos compartidos con `ACTION_SEND`), y así aparece en el selector de las demás apps.
- **Pedir un resultado:** con `rememberLauncherForActivityResult`, una pantalla abre otra actividad y recibe lo que esta devuelve, como una foto o un contacto elegido.
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
