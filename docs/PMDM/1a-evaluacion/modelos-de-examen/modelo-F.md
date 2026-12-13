# PMDM · Modelo de examen del F

Las soluciones, con su explicación: [soluciones del modelo de examen del F](modelo-F-solucion.md).

- El examen final tiene dos pruebas, las dos en clase y de la mitad de la nota cada una: la **prueba práctica**, en el ordenador, y la **prueba en papel**. La nota del F es la media de las dos.
- En el examen real, la prueba práctica no tiene solución previa: amplía o cambia [valora](../proyectos/valora/guia.md), tal como queda en la semana 12, con algo nuevo. Este modelo de examen le añade borrar una valoración guardada.

## Prueba práctica

- **Duración:** 50 minutos, en el ordenador.
- Se parte de valora tal como queda en la semana 12, que ya está en `C:\dam\pmdm\valora`. Para no tocarla, se trabaja en una copia, sin `build`, `.gradle` ni `.idea`, en PowerShell:

```powershell
Copy-Item -Recurse C:\dam\pmdm\valora C:\dam\pmdm\final-valora
cd C:\dam\pmdm\final-valora
Remove-Item -Recurse -Force build, app\build, .gradle, .idea -ErrorAction SilentlyContinue
```

- La copia se abre en Android Studio con *File > Open*. En `app/build.gradle.kts`, `applicationId = "dam.valora"` pasa a ser `applicationId = "dam.valorafinal"`, como en la semana 13: así es otra app en el emulador, con su base de datos vacía, y la valora de la semana 12 no se toca.
- Se ejecuta en el Pixel 9, con la ubicación del emulador en `Praza do Obradoiro, Santiago de Compostela` (*Extended controls* → **Location** → **Set location**). Los `import` que falten se añaden con **Alt + Intro**.
- Al terminar, se hacen las cinco comprobaciones de abajo, en orden. Cada una que sale bien vale 2 puntos.

### Lo que hay que hacer

Añadir a valora **borrar una valoración guardada**. En el resumen, cada valoración de la lista tiene a la derecha un botón **Borrar**. Al pulsarlo, un diálogo pregunta «¿Borrar la valoración?», con sus tres notas («Docente 2 · Materiales 3 · Clases 3») y los botones **Cancelar** y **Borrar**. **Cancelar** cierra el diálogo sin borrar nada; **Borrar** la quita de la base de datos, y la lista y las medias cambian solas. Cada borrado se escribe en Logcat, con la etiqueta `valora`: `borrar:` y la valoración.

- En `ValoraBd.kt`, en `ValoracionDao`, la operación `borrar(valoracion: Valoracion)`, `suspend`, con la anotación `@Delete` de Room, que borra la fila con el mismo `id` que la valoración que recibe.
- En `ValoraViewModel.kt`, la función `borrar(valoracion: Valoracion)`, que escribe el mensaje de Logcat y llama al DAO en una corrutina, como `guardar`.
- En `PantallaResumen.kt`: `ListaValoraciones(valoraciones: List<Valoracion>, onBorrar: (Valoracion) -> Unit)`, con el botón de cada fila; el diálogo, `DialogoBorrar(valoracion: Valoracion, onConfirmar: () -> Unit, onCancelar: () -> Unit)`; y, en `PantallaResumen`, el estado de la valoración que se va a borrar, o `null` si no hay diálogo.

### Comprobaciones

| Nº | Qué se hace | Qué tiene que salir |
|---|---|---|
| 1 | Se abre la copia, sin valoraciones, y se pulsa **Resumen** | «Valoraciones: 0», las cuatro medias con «—» y «Aún no hay valoraciones», sin ningún botón **Borrar** |
| 2 | En **Centro**, se comprueba la ubicación («Estás en el centro: ya puedes guardar»). Se guardan `4`, `3`, `5` (Docente, Materiales, Clases) con «Muy claras las clases» y `2`, `3`, `3` con «Faltan ejemplos», y se abre **Resumen**, con los tres pesos en 1 | «Valoraciones: 2», «Docente: 3.0», «Materiales: 3.0», «Clases: 4.0» y «Global: 3.3»; dos filas, «Docente 4 · Materiales 3 · Clases 5» y «Docente 2 · Materiales 3 · Clases 3», cada una con su comentario debajo y **Borrar** a la derecha |
| 3 | Se pulsa **Borrar** en la segunda fila y, en el diálogo, **Cancelar** | El diálogo dice «¿Borrar la valoración?» y «Docente 2 · Materiales 3 · Clases 3». Al cancelar, todo sigue igual que en la comprobación 2 |
| 4 | Otra vez **Borrar** en la segunda fila y, en el diálogo, **Borrar**. Después, se cierra valora desde las recientes, se vuelve a abrir y se pulsa **Resumen** | Una sola fila, «Docente 4 · Materiales 3 · Clases 5», con «Valoraciones: 1», «Docente: 4.0», «Materiales: 3.0», «Clases: 5.0» y «Global: 4.0». Al volver a abrir valora, sigue igual |
| 5 | En Android Studio, en **Logcat**, con el filtro `tag:valora` | Detrás de las dos líneas de `guardar:`, la línea `borrar: Valoracion(docente=2, materiales=3, clases=3, comentario=Faltan ejemplos, id=2)` |

## Prueba en papel

- **Duración:** 1 hora y 30 minutos.
- **Contexto:** las preguntas son sobre las actividades de UD1 a UD4 y sobre [valora](../proyectos/valora/guia.md), las valoraciones anónimas de un módulo, en Kotlin con Compose: `Valoracion.kt` hace los cálculos, `ValoraBd.kt` guarda en Room, `Ajustes.kt` guarda los pesos con DataStore, `ValoraViewModel.kt` tiene el estado, y cada pantalla va en su archivo.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan. La letra de cada pareja se escribe en la línea de debajo de la tabla.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae el trozo de código o de diseño al que se refiere. No hay que escribir código.

---

**1.** Son cuatro archivos de valora, tal como quedan en la semana 12. Une cada archivo con lo que hay en él.

```text
ValoraBd.kt   Ajustes.kt   Publicadas.kt   Crecer.kt
```

| | Archivo | | Qué hay en él |
|---|---|---|---|
| 1 | `ValoraBd.kt` | a | La animación que hace crecer la estrella de **Guardar** hasta el doble |
| 2 | `Ajustes.kt` | b | Las medias de cada evaluación, descargadas de internet, con sus tres estados: cargando, error y datos |
| 3 | `Publicadas.kt` | c | La última posición del móvil, que se guarda para no tener que pedirla otra vez |
| 4 | `Crecer.kt` | d | El DAO de la tabla «valoraciones» y la base de datos `valora.db` |
| | | e | Los pesos de las tres categorías, como pares clave y valor, con DataStore |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**2.** En `faro` (A14), `res/values/strings.xml` tiene todos los textos de la app. Se añade `res/values-gl/strings.xml` solo con esta línea y se pone el gallego como primer idioma del emulador. La descripción sale en gallego, y los demás textos de `faro` salen vacíos, porque no están en `values-gl`.

```xml
<resources>
    <string name="descripcion">Faro romano do século II, na Coruña. Segue funcionando: é o faro romano máis antigo en uso.</string>
</resources>
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** Esta es `categoria(paginas: Int): String`, de `kotlin-basico` (A13). `categoria(100)` devuelve «medio».

```kotlin
fun categoria(paginas: Int): String = when {
    paginas < 100 -> "corto"
    paginas < 500 -> "medio"
    else -> "largo"
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**4.** En `kotlin-basico` (A13), `libros` es una `List<Libro>` con Lazarillo (80 páginas), Quijote (1200) y Platero (150). Después de llamar a `listas()`, `libros` tiene solo Quijote y Platero: `filter` quita de la lista los libros que no cumplen la condición.

```kotlin
fun listas(): String {
    val largos: List<Libro> = libros.filter { it.paginas > 100 }
    val titulos: List<String> = largos.map { it.titulo }
    var total: Int = 0
    libros.forEach { total += it.paginas }
    return "largos: $titulos · total: $total páginas"
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**5.** Este es `Estrellas(nota: Int, onChanged: (Int) -> Unit, modifier: Modifier = Modifier)`, de la A21, con el cambio del Hazlo tú. Con `Nota: 4`, tocar la cuarta estrella deja `Nota: 0` y las cinco vacías, y la pantalla, `PantallaEstrellas`, no ha cambiado.

```kotlin
@Composable
fun Estrellas(nota: Int, onChanged: (Int) -> Unit, modifier: Modifier = Modifier) {
    Row(modifier = modifier) {
        for (i in 1..5) {
            Text(
                text = if (i <= nota) "★" else "☆",
                fontSize = 40.sp,
                modifier = Modifier.clickable { onChanged(if (i == nota) 0 else i) }
            )
        }
    }
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**6.** Son líneas de `formulario` (A23). `CampoComentario(texto: String, error: String?, onTextoChange: (String) -> Unit, modifier: Modifier = Modifier)` es el campo, y `texto`, `error` y `enviado` son estado de la pantalla, en `rememberSaveable`. Une cada línea con lo que hace.

```kotlin
    OutlinedTextField(
        value = texto,
        onValueChange = { nuevo -> if (nuevo.length <= 280) onTextoChange(nuevo) },
        label = { Text("Comentario") },
        isError = error != null,
        supportingText = { Text(error ?: "${texto.length}/280") },
        …
    )
```

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `onValueChange = { nuevo -> if (nuevo.length <= 280) onTextoChange(nuevo) }` | a | El campo sale en rojo mientras hay un error |
| 2 | `isError = error != null` | b | El campo guarda lo escrito, y por eso se conserva al girar |
| 3 | `supportingText = { Text(error ?: "${texto.length}/280") }` | c | Más de 280 caracteres no se pueden escribir: ese cambio no se avisa |
| 4 | `CampoComentario(texto = texto, error = error, onTextoChange = { texto = it })`, en la pantalla | d | El estado baja al campo, y cada cambio sube a la pantalla, que es quien lo guarda |
| | | e | Debajo del campo, el error o, si es `null`, el contador |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**7.** En `navegacion` (A24), `navController` es el `NavHostController` y `modulo` un `String`. Si en `PantallaLista(onElegido = { modulo -> navController.navigate("detalles/$modulo") })` se escribe `detalles` en lugar de `detalle`, el proyecto no compila: la ruta no coincide con ningún `composable(…)`.

```kotlin
    NavHost(navController = navController, startDestination = "lista") {
        composable("lista") {
            PantallaLista(onElegido = { modulo -> navController.navigate("detalles/$modulo") })
        }
        composable("detalle/{modulo}") { entrada -> … }
    }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**8.** En `navegacion` (A24), `entrada` es la entrada de la pila del destino. Al tocar SI se navega a `detalle/SI`, y `modulo` vale «SI»; el `?: ""` solo da un texto vacío si el argumento no estuviera.

```kotlin
        composable("detalle/{modulo}") { entrada ->
            val modulo = entrada.arguments?.getString("modulo") ?: ""
            …
        }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**9.** En `tableta` (A26), `Caja(texto: String, modifier: Modifier)` dibuja una caja con su texto. Con este `Column`, en el móvil, **Detalle** ocupa dos tercios del alto y **Lista**, uno.

```kotlin
            Column(modifier = Modifier.padding(innerPadding)) {
                Caja("Lista", Modifier.weight(1f))
                Caja("Detalle", Modifier.weight(2f))
            }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** En valora (semana 5), con una sola valoración, el texto que se comparte dice «valora: 1 valoraciones …». Para que diga «1 valoración», el cambio va en `PantallaResumen`, porque es donde está el botón **Compartir**.

```kotlin
// El resumen en una línea de texto, para compartirlo (en Valoracion.kt)
fun textoResumen(valoraciones: List<Valoracion>, pesos: List<Int>): String =
    "valora: ${valoraciones.size} valoraciones" + …
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**11.** Este es el widget `Estrellas` de `estrellas-flutter` (A28). Une cada pieza de Flutter con lo que es en `Estrellas.kt`, de Compose.

```dart
class Estrellas extends StatelessWidget {
  const Estrellas({super.key, required this.nota, required this.onChanged});
  final int nota;
  final ValueChanged<int> onChanged;

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        for (var i = 1; i <= 5; i++)
          GestureDetector(onTap: () => onChanged(i), child: Text(i <= nota ? '★' : '☆', …)),
      ],
    );
  }
}
```

| | En Flutter | | En Compose |
|---|---|---|---|
| 1 | `class Estrellas extends StatelessWidget` | a | El parámetro `onChanged: (Int) -> Unit` |
| 2 | `final ValueChanged<int> onChanged` | b | `@Composable fun Estrellas(…)`: un componente sin estado |
| 3 | `GestureDetector(onTap: () => onChanged(i), …)` | c | `viewModel()`, que conserva la nota al girar |
| 4 | `Widget build(BuildContext context)` | d | El cuerpo de la función: lo que se dibuja |
| | | e | `Modifier.clickable { onChanged(i) }` |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**12.** Con la nota en 4 en `estrellas-flutter` (A28) y en `estrellas` (A21), donde la nota es `var nota by remember { mutableStateOf(0) }`, al girar el emulador `estrellas-flutter` sigue con la nota en 4 y `estrellas` vuelve a 0.

```xml
<!-- android/app/src/main/AndroidManifest.xml de estrellas-flutter -->
<activity android:name=".MainActivity"
    android:configChanges="orientation|keyboardHidden|keyboard|screenSize|…" …>
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**13.** En `almacen` (A31), las notas se leen de `notas.db` a través de `NotasViewModel`, y lo que se escribe en el campo está en `var texto by rememberSaveable { mutableStateOf("") }`. Con dos notas guardadas y `A medias` escrito sin pulsar **Añadir**, al girar el emulador siguen las dos notas y `A medias`.

```kotlin
fun PantallaNotas(modifier: Modifier = Modifier, viewModel: NotasViewModel = viewModel()) {
    val notas by viewModel.notas.collectAsState()
    …
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**14.** En `ajustes` (A32), `guardarPeso(context: Context, peso: Int)` es `suspend`, `context` es un `Context` y `alcance` el de `rememberCoroutineScope()`. Si se escribe `onChanged = { nuevo -> guardarPeso(context, nuevo) }`, sin `alcance.launch`, la app compila y guarda igual; solo que la pantalla se queda parada mientras se escribe el archivo.

```kotlin
suspend fun guardarPeso(context: Context, peso: Int) {
    context.ajustes.edit { it[PESO] = peso }
}
```

```kotlin
        FilaPeso(
            peso = peso,
            onChanged = { nuevo -> alcance.launch { guardarPeso(context, nuevo) } }
        )
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**15.** En `sensores` (A34), `x`, `y` y `z` son los `Float` de la aceleración, en m/s². Si se cambia `UMBRAL` de `2.7f` a `1.1f`, la aceleración (0, 9,8, 5) cuenta como sacudida, y con `2.7f` no.

```kotlin
private const val UMBRAL = 2.7f

// ¿Es una sacudida? El módulo de la aceleración, en gravedades: en reposo vale 1
fun esSacudida(x: Float, y: Float, z: Float): Boolean =
    sqrt(x * x + y * y + z * z) / SensorManager.GRAVITY_EARTH > UMBRAL
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**16.** En `ubicacion` (A35), `latitud` y `longitud` son `Double`. Si se quita `.clipToBounds()` y se deja `modifier = modifier`, el mapa ya no se ve: `AndroidView` solo dibuja vistas recortadas.

```kotlin
@Composable
fun MapaOsm(latitud: Double, longitud: Double, modifier: Modifier = Modifier) {
    AndroidView(
        // clipToBounds: el mapa se dibuja solo dentro de su sitio; sin él, tapa lo que tiene encima
        modifier = modifier.clipToBounds(),
        …
    )
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**17.** Son líneas de `conectividad` (A37). `gestor` es el `ConnectivityManager`, `capacidades` las `NetworkCapabilities` de la red activa y `avisos` un `ConnectivityManager.NetworkCallback`. Une cada línea con lo que hace.

```kotlin
    DisposableEffect(Unit) {
        val gestor = context.getSystemService(ConnectivityManager::class.java)
        val avisos = object : ConnectivityManager.NetworkCallback() { … }
        gestor.registerDefaultNetworkCallback(avisos)
        onDispose { gestor.unregisterNetworkCallback(avisos) }
    }
```

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `capacidades.hasTransport(NetworkCapabilities.TRANSPORT_WIFI)` | a | Apunta la app a los avisos de cambio de la red por defecto |
| 2 | `gestor.registerDefaultNetworkCallback(avisos)` | b | Es un permiso normal: se concede al instalar, sin preguntar |
| 3 | `onDispose { gestor.unregisterNetworkCallback(avisos) }` | c | ¿Va por Wi-Fi la red que usa ahora el móvil? |
| 4 | `<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />` | d | Pregunta cada segundo qué red hay, aunque no cambie nada |
| | | e | Al salir de la pantalla, deja de recibir los avisos |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**18.** En `aviso` (A36), `context` es un `Context` y hay permiso de notificaciones. Si se llama a `mostrarAviso(context)` tres veces seguidas, en la barra de notificaciones queda una sola «Recordatorio».

```kotlin
    val notificacion = NotificationCompat.Builder(context, "avisos")
        .setSmallIcon(R.drawable.ic_launcher_foreground)
        .setContentTitle("Recordatorio")
        .setContentText("Es hora de estirar las piernas")
        .build()
    gestor.notify(1, notificacion)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**19.** En `sonido` (A41), si se llama a `reproducirSonido(context) {}`, con un `alTerminar` que no hace nada, el reproductor no se libera nunca: `release()` lo tiene que llamar quien usa la pieza.

```kotlin
fun reproducirSonido(context: Context, alTerminar: () -> Unit) {
    val reproductor = MediaPlayer.create(context, R.raw.ding) // crea el reproductor y carga el archivo
    reproductor.setOnCompletionListener {
        it.release() // libera el reproductor: ya no hace falta
        alTerminar()
    }
    reproductor.start() // empieza a sonar
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**20.** En `animacion` (A42), la estrella se anima con `Crecer(grande = grande, escala = 2f, …)`, y `grande` es un `Boolean`. Al pulsar **Crecer**, a los 250 milisegundos la estrella mide 1,5 veces su tamaño; sin `easing`, a ese tiempo mediría más, porque la curva de Compose arranca deprisa y frena al final.

```kotlin
@Composable
fun Crecer(grande: Boolean, escala: Float, alTerminar: () -> Unit, content: @Composable () -> Unit) {
    val actual by animateFloatAsState(
        targetValue = if (grande) escala else 1f,
        animationSpec = tween(durationMillis = 500, easing = LinearEasing),
        finishedListener = { alTerminar() },
        label = "crecer"
    )
    Box(modifier = Modifier.scale(actual)) {
        content()
    }
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**21.** En `pizarra` (A43), con unos puntos y un trazo dibujados, al girar el emulador el dibujo sigue igual: `puntos` y `trazos` son estado de Compose.

```kotlin
    val puntos = remember { mutableStateListOf<Offset>() }
    val trazos = remember { mutableStateListOf<List<Offset>>() }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**22.** Son líneas de `video` (A45). `video` es el `ExoPlayer`, `context` un `Context` y `oyente` un `Player.Listener`. Une cada línea con lo que hace.

```kotlin
    val video = remember { crearReproductor(context) } // se crea una vez, no en cada recomposición
    DisposableEffect(Unit) {
        …
        video.addListener(oyente)
        onDispose { video.release() }
    }
```

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `video.prepare()`, en `crearReproductor` | a | El reproductor se crea una sola vez, no en cada recomposición |
| 2 | `if (video.playbackState == Player.STATE_ENDED) video.seekTo(0)`, en `alternar` | b | Vuelve a cargar el vídeo cada vez que se pulsa **Reproducir** |
| 3 | `onDispose { video.release() }` | c | Empieza a cargar el vídeo, que queda listo, en pausa |
| 4 | `remember { crearReproductor(context) }` | d | Al quitar la pantalla, libera el reproductor, y con él el oyente |
| | | e | Si había terminado, vuelve al principio antes de reproducir |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**23.** En `video` (A45), con el vídeo en marcha, al ir a la pantalla de inicio del emulador el vídeo se para solo, porque `onDispose { video.release() }` libera el reproductor.

```kotlin
    DisposableEffect(Unit) {
        …
        video.addListener(oyente)
        onDispose { video.release() }
    }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**24.** En `grabadora` (A46), `context` es un `Context`. En un móvil con Android 11 (API 30), esta línea crea el grabador con `MediaRecorder()`, sin contexto, y `@Suppress("DEPRECATION")` solo calla el aviso de que esa forma está en desuso.

```kotlin
    val grabador = if (Build.VERSION.SDK_INT >= 31) MediaRecorder(context) else @Suppress("DEPRECATION") MediaRecorder()
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**25.** En valora (semana 12), `.\gradlew.bat assembleDebug` genera `app\build\outputs\apk\debug\app-debug.apk` sin firmar; para instalarlo con `adb install -r`, antes hay que crear una clave propia en Android Studio y firmarlo.

```powershell
.\gradlew.bat assembleDebug
& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" install -r app\build\outputs\apk\debug\app-debug.apk
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
