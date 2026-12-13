# PMDM · Modelo de examen del F · soluciones

El enunciado: [modelo de examen del F](modelo-F.md).

- El examen final tiene dos pruebas, las dos en clase y de la mitad de la nota cada una: la **prueba práctica**, en el ordenador, y la **prueba en papel**. La nota del F es la media de las dos.
- En el examen real, la prueba práctica no tiene solución previa: amplía o cambia [valora](../proyectos/valora/guia.md), tal como queda en la semana 12, con algo nuevo. Este modelo de examen le añade borrar una valoración guardada.

## Prueba práctica · solución

Borrar es una operación con la tabla: va en el DAO, `ValoraBd.kt`, junto a `insertar` y `todas`. El ViewModel la llama en una corrutina, como `guardar`, y escribe el paso en Logcat. La pantalla del resumen solo pregunta antes de borrar y avisa al ViewModel: la lista y las medias cambian solas, porque `todas()` es un `Flow`.

En `ValoraBd.kt`, en `ValoracionDao`, detrás de `todas` (`Delete` se importa con **Alt + Intro**):

```kotlin
    // Borra la fila que tiene el mismo id que la valoración que recibe
    @Delete
    suspend fun borrar(valoracion: Valoracion)
```

En `ValoraViewModel.kt`, detrás de `guardar`:

```kotlin
    // Borra una valoración guardada, en una corrutina: la lista y el resumen cambian solos
    fun borrar(valoracion: Valoracion) {
        Log.d("valora", "borrar: $valoracion")
        viewModelScope.launch { dao.borrar(valoracion) }
    }
```

En `PantallaResumen.kt`, `ListaValoraciones` recibe a quién avisar, y cada fila tiene su botón a la derecha:

```kotlin
// Una fila por valoración: sus tres notas, debajo su comentario y, a la derecha, Borrar,
// que avisa con onBorrar. Sin ninguna, lo dice
@Composable
fun ListaValoraciones(valoraciones: List<Valoracion>, onBorrar: (Valoracion) -> Unit) {
```

```kotlin
                supportingContent = { Text(valoracion.comentario) },
                trailingContent = { TextButton(onClick = { onBorrar(valoracion) }) { Text("Borrar") } }
```

Debajo de `ListaValoraciones`, el diálogo (`AlertDialog` se importa con **Alt + Intro**):

```kotlin
// El diálogo que pregunta antes de borrar una valoración, con sus tres notas
@Composable
fun DialogoBorrar(valoracion: Valoracion, onConfirmar: () -> Unit, onCancelar: () -> Unit) {
    AlertDialog(
        onDismissRequest = onCancelar,
        title = { Text("¿Borrar la valoración?") },
        text = { Text("Docente ${valoracion.docente} · Materiales ${valoracion.materiales} · Clases ${valoracion.clases}") },
        confirmButton = { TextButton(onClick = onConfirmar) { Text("Borrar") } },
        dismissButton = { TextButton(onClick = onCancelar) { Text("Cancelar") } }
    )
}
```

En `PantallaResumen`, el estado de la valoración que se va a borrar (`mutableStateOf` y `setValue`, con **Alt + Intro**), debajo de las otras líneas del principio:

```kotlin
    var borrando by remember { mutableStateOf<Valoracion?>(null) } // la que se va a borrar, o null: ¿se ve el diálogo?
```

en las dos ramas, la de la tableta y la del móvil, la lista avisa cambiando ese estado:

```kotlin
                ListaValoraciones(valoraciones = valoraciones, onBorrar = { borrando = it })
```

y, detrás del `Scaffold`, el diálogo, que solo se ve mientras `borrando` no es `null`:

```kotlin
    borrando?.let { valoracion ->
        DialogoBorrar(
            valoracion = valoracion,
            onConfirmar = {
                borrando = null
                viewModel.borrar(valoracion)
            },
            onCancelar = { borrando = null }
        )
    }
```

**Por qué salen esas comprobaciones:**

- **1:** la copia tiene otro `applicationId`, `dam.valorafinal`: en el emulador es otra app, con su propia base de datos, vacía. `ListaValoraciones` sigue diciendo «Aún no hay valoraciones» cuando la lista está vacía, y el botón **Borrar** solo está en cada fila: sin filas, no hay ninguno.
- **2:** guardar no ha cambiado. Cada fila tiene ahora su **Borrar** en `trailingContent`, a la derecha. Con los pesos en 1, la media global es la de las seis notas: (4 + 3 + 5 + 2 + 3 + 3) / 6 = 3,3.
- **3:** **Borrar** de la fila no borra: solo pone esa valoración en `borrando`, y el diálogo se ve porque ya no es `null`. **Cancelar** vuelve a poner `null` y no llama al ViewModel: no se borra nada. Es el mismo patrón del diálogo de guardar.
- **4:** **Borrar** del diálogo llama a `viewModel.borrar`. `@Delete` borra la fila que tiene el mismo `id`: el de la valoración que se ha leído de la tabla. `todas()` es un `Flow`: avisa con la lista nueva, y la lista y las medias se vuelven a dibujar sin volver a leer nada. Lo borrado está en `valora.db`, y por eso sigue borrado al cerrar la app y volver a abrirla.
- **5:** `borrar` escribe en Logcat, con la etiqueta `valora`, la valoración entera, con su `toString` de `data class`. Al guardar, el `id` es 0 (lo pone Room al insertar); al borrar, la valoración viene de la tabla y lleva su `id`, el 2.

## Prueba en papel · soluciones

- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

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

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Cada archivo es una pieza con nombre. Las valoraciones son muchos registros iguales: una **base de datos** con Room, en `ValoraBd.kt`. Los pesos son valores sueltos: **preferencias**, con DataStore, en `Ajustes.kt`. `Publicadas.kt` descarga con Retrofit y convierte el resultado en un estado. `Crecer.kt` es la animación de la semana 11. valora no guarda la posición: la pide cada vez que se comprueba el centro (la c). *(En la guía: [valora, semana 8](../proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore), [semana 9](../proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa) y [semana 11](../proyectos/valora/guia.md#semana-11--el-sonido-y-la-animación-al-guardar).)*

**2.** En `faro` (A14), `res/values/strings.xml` tiene todos los textos de la app. Se añade `res/values-gl/strings.xml` solo con esta línea y se pone el gallego como primer idioma del emulador. La descripción sale en gallego, y los demás textos de `faro` salen vacíos, porque no están en `values-gl`.

```xml
<resources>
    <string name="descripcion">Faro romano do século II, na Coruña. Segue funcionando: é o faro romano máis antigo en uso.</string>
</resources>
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La descripción sí sale en gallego, pero lo demás sigue en castellano: es un **recurso alternativo**. Android elige `values-gl` porque el idioma del móvil es el gallego, y los textos que no están en ella los toma de `values`. El código no cambia. *(En la actividad: [A14, más práctica](../UD1-tecnologias-y-entornos/actividades/A14-anatomia-de-una-app.md#1-faro-en-gallego).)*

**3.** Esta es `categoria(paginas: Int): String`, de `kotlin-basico` (A13). `categoria(100)` devuelve «medio».

```kotlin
fun categoria(paginas: Int): String = when {
    paginas < 100 -> "corto"
    paginas < 500 -> "medio"
    else -> "largo"
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `when` elige el **primer caso que se cumple**, de arriba abajo. `100 < 100` es falso, y se pasa al siguiente: `100 < 500` es verdadero, y devuelve «medio». El segundo caso solo se mira si el primero no se cumplió: va de 100 a 499. *(En la actividad: [A13, paso 8](../UD1-tecnologias-y-entornos/actividades/A13-kotlin-imprescindible.md#paso-8--when).)*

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `filter` **devuelve una lista nueva** con los que cumplen la condición, y la guarda en `largos`; `libros` no cambia, y sigue con los tres. `listOf` crea una lista que no cambia. Por eso `forEach` suma las páginas de los tres: `total: 1430 páginas`. *(En la actividad: [A13, paso 7](../UD1-tecnologias-y-entornos/actividades/A13-kotlin-imprescindible.md#paso-7--listas-y-lambdas).)*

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

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Quien decide qué número se avisa es el componente: si se toca la estrella que ya está elegida, avisa con 0. La pantalla sigue igual: recibe un número y lo guarda. Con la nota 0, ninguna estrella cumple `i <= nota`, y las cinco salen vacías. *(En la actividad: [A21, Hazlo tú](../UD2-aplicaciones-e-interfaces/actividades/A21-estrellas.md#hazlo-tú).)*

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

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `OutlinedTextField` **no guarda nada**: muestra el `value` que recibe y avisa de cada cambio con `onValueChange`, como `Estrellas`. Lo que se conserva al girar es el estado de la pantalla, porque está en `rememberSaveable` (la b). `?:` da el error si no es `null`, y si lo es, lo de la derecha. *(En la actividad: [A23, paso 2](../UD2-aplicaciones-e-interfaces/actividades/A23-formulario.md#paso-2--la-pantalla-y-el-campo).)*

**7.** En `navegacion` (A24), `navController` es el `NavHostController` y `modulo` un `String`. Si en `PantallaLista(onElegido = { modulo -> navController.navigate("detalles/$modulo") })` se escribe `detalles` en lugar de `detalle`, el proyecto no compila: la ruta no coincide con ningún `composable(…)`.

```kotlin
    NavHost(navController = navController, startDestination = "lista") {
        composable("lista") {
            PantallaLista(onElegido = { modulo -> navController.navigate("detalles/$modulo") })
        }
        composable("detalle/{modulo}") { entrada -> … }
    }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* **Compila**: las rutas son textos, y `"detalles/SI"` es un texto tan válido como `"detalle/SI"`. Pero al tocar SI la app se cierra: el `NavController` busca un destino con esa ruta y no hay ninguno. Es un error de ejecución, no de compilación; por eso cada ruta se escribe igual en el `composable(…)` y en el `navigate(…)`. *(En la actividad: [A24, más práctica](../UD2-aplicaciones-e-interfaces/actividades/A24-navegacion.md#2-una-ruta-mal-escrita).)*

**8.** En `navegacion` (A24), `entrada` es la entrada de la pila del destino. Al tocar SI se navega a `detalle/SI`, y `modulo` vale «SI»; el `?: ""` solo da un texto vacío si el argumento no estuviera.

```kotlin
        composable("detalle/{modulo}") { entrada ->
            val modulo = entrada.arguments?.getString("modulo") ?: ""
            …
        }
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La parte de la ruta entre llaves es un **argumento**: en `detalle/SI`, `modulo` vale `SI`. `arguments?.getString("modulo")` lo lee, y puede dar `null`; `?:` da lo de la derecha solo en ese caso. *(En la actividad: [A24, paso 2](../UD2-aplicaciones-e-interfaces/actividades/A24-navegacion.md#paso-2--el-esqueleto-dos-pantallas-y-la-pila).)*

**9.** En `tableta` (A26), `Caja(texto: String, modifier: Modifier)` dibuja una caja con su texto. Con este `Column`, en el móvil, **Detalle** ocupa dos tercios del alto y **Lista**, uno.

```kotlin
            Column(modifier = Modifier.padding(innerPadding)) {
                Caja("Lista", Modifier.weight(1f))
                Caja("Detalle", Modifier.weight(2f))
            }
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `weight` reparte el espacio según los pesos: con 1 y 2, en tres partes, una para **Lista** y dos para **Detalle**. En un `Column`, es el alto; en un `Row`, el ancho. *(En la actividad: [A26, Hazlo tú](../UD2-aplicaciones-e-interfaces/actividades/A26-tableta.md#hazlo-tú).)*

**10.** En valora (semana 5), con una sola valoración, el texto que se comparte dice «valora: 1 valoraciones …». Para que diga «1 valoración», el cambio va en `PantallaResumen`, porque es donde está el botón **Compartir**.

```kotlin
// El resumen en una línea de texto, para compartirlo (en Valoracion.kt)
fun textoResumen(valoraciones: List<Valoracion>, pesos: List<Int>): String =
    "valora: ${valoraciones.size} valoraciones" + …
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El texto lo prepara `textoResumen`, en `Valoracion.kt`; la pantalla solo lo manda con el intent de compartir. El cambio va donde se escribe el texto: con un `if`, que en Kotlin devuelve un valor, dentro de `${…}`. Además, así se puede probar sin pantalla. *(En la guía: [valora, semana 5](../proyectos/valora/guia.md#semana-5--el-resumen-en-una-tableta-y-compartirlo).)*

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

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* En Flutter, un componente es una **clase**; en Compose, una función `@Composable`. Sus datos son campos `final`, que en Compose son los parámetros. `ValueChanged<int>` es el tipo de una función que recibe un entero, y `GestureDetector` hace que su hijo responda al toque. `build` devuelve lo que se dibuja. El widget no tiene ViewModel (la c). *(En la actividad: [A28, paso 3](../UD2-aplicaciones-e-interfaces/actividades/A28-flutter.md#paso-3--la-pieza-el-widget-estrellas).)*

**12.** Con la nota en 4 en `estrellas-flutter` (A28) y en `estrellas` (A21), donde la nota es `var nota by remember { mutableStateOf(0) }`, al girar el emulador `estrellas-flutter` sigue con la nota en 4 y `estrellas` vuelve a 0.

```xml
<!-- android/app/src/main/AndroidManifest.xml de estrellas-flutter -->
<activity android:name=".MainActivity"
    android:configChanges="orientation|keyboardHidden|keyboard|screenSize|…" …>
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En `estrellas`, Android destruye la actividad al girar, y lo guardado con `remember` se pierde. Una app de Flutter es una sola actividad, y su manifiesto, con `android:configChanges`, le dice a Android que no la destruya al girar: Flutter solo vuelve a ejecutar `build` con el tamaño nuevo, y el `State` sigue. *(En la actividad: [A28, más práctica](../UD2-aplicaciones-e-interfaces/actividades/A28-flutter.md#2-girar-el-móvil).)*

**13.** En `almacen` (A31), las notas se leen de `notas.db` a través de `NotasViewModel`, y lo que se escribe en el campo está en `var texto by rememberSaveable { mutableStateOf("") }`. Con dos notas guardadas y `A medias` escrito sin pulsar **Añadir**, al girar el emulador siguen las dos notas y `A medias`.

```kotlin
fun PantallaNotas(modifier: Modifier = Modifier, viewModel: NotasViewModel = viewModel()) {
    val notas by viewModel.notas.collectAsState()
    …
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Son dos formas distintas de conservar algo. Las notas siguen porque están en la base de datos y el ViewModel sobrevive al giro; el texto a medias, porque está en `rememberSaveable`, que Android guarda antes de destruir la actividad. *(En la actividad: [A31, más práctica](../UD3-persistencia-y-servicios/actividades/A31-almacen.md#3-girar-el-móvil).)*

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* **No compila**. Una función `suspend` solo se puede llamar desde una corrutina o desde otra función `suspend`, y `onChanged` es una función normal, `(Int) -> Unit`. El error dice `Suspend function 'suspend fun guardarPeso(context: Context, peso: Int): Unit' can only be called from a coroutine or another suspend function`. `alcance.launch { … }` abre la corrutina, y guarda sin bloquear la pantalla. *(En la actividad: [A32, paso 4](../UD3-persistencia-y-servicios/actividades/A32-ajustes.md#paso-4--el-detalle-la-pantalla-lee-y-guarda-el-peso).)*

**15.** En `sensores` (A34), `x`, `y` y `z` son los `Float` de la aceleración, en m/s². Si se cambia `UMBRAL` de `2.7f` a `1.1f`, la aceleración (0, 9,8, 5) cuenta como sacudida, y con `2.7f` no.

```kotlin
private const val UMBRAL = 2.7f

// ¿Es una sacudida? El módulo de la aceleración, en gravedades: en reposo vale 1
fun esSacudida(x: Float, y: Float, z: Float): Boolean =
    sqrt(x * x + y * y + z * z) / SensorManager.GRAVITY_EARTH > UMBRAL
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El módulo de (0, 9,8, 5) es unos 11 m/s², 1,12 gravedades: pasa de 1,1, pero no de 2,7. Un umbral bajo cuenta como sacudida casi cualquier movimiento; uno alto obliga a agitar el móvil de verdad. *(En la actividad: [A34, más práctica](../UD3-persistencia-y-servicios/actividades/A34-sensores.md#2-un-umbral-más-bajo).)*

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El mapa sí se ve, pero **se sale de su sitio**: la vista de osmdroid dibuja las teselas también fuera de sus bordes, y sin el recorte tapa lo que tiene encima, como el botón. `clipToBounds()` lo recorta a su sitio. *(En la actividad: [A35, paso 5](../UD3-persistencia-y-servicios/actividades/A35-ubicacion.md#paso-5--la-pieza-el-mapa-con-osmdroid).)*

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

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* La app no pregunta cada cierto tiempo (la d): Android **avisa** con `onAvailable`, `onLost` y `onCapabilitiesChanged`, y con cada aviso se vuelve a leer el estado. `DisposableEffect` se apunta a los avisos al mostrarse y se borra al salir, como el oyente del sensor. `ACCESS_NETWORK_STATE` solo deja leer el estado de la red. *(En la actividad: [A37, paso 3](../UD3-persistencia-y-servicios/actividades/A37-conectividad.md#paso-3--la-pieza-el-estado-de-la-red).)*

**18.** En `aviso` (A36), `context` es un `Context` y hay permiso de notificaciones. Si se llama a `mostrarAviso(context)` tres veces seguidas, en la barra de notificaciones queda una sola «Recordatorio».

```kotlin
    val notificacion = NotificationCompat.Builder(context, "avisos")
        .setSmallIcon(R.drawable.ic_launcher_foreground)
        .setContentTitle("Recordatorio")
        .setContentText("Es hora de estirar las piernas")
        .build()
    gestor.notify(1, notificacion)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `notify(1, …)` muestra la notificación con el número 1, y otra con el mismo número **sustituye** a la anterior: las tres llamadas dejan una sola. Con números distintos, saldrían tres. *(En la actividad: [A36, paso 3](../UD3-persistencia-y-servicios/actividades/A36-aviso.md#paso-3--la-pieza-el-permiso-y-la-notificación).)*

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `release()` está dentro de la pieza, en `setOnCompletionListener`: se ejecuta siempre que el sonido acaba, antes de `alTerminar()`. `alTerminar` solo avisa a quien usa la pieza; que no haga nada no cambia la liberación. *(En la actividad: [A41, paso 4](../UD4-multimedia/actividades/A41-sonido.md#paso-4--la-pieza-que-reproduce-el-sonido).)*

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

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `LinearEasing` reparte el cambio en línea recta: a la mitad del tiempo, la mitad del camino. De 1 a 2 en 500 ms, a los 250 ms va por 1,5. La duración dice cuánto tarda; la curva, cómo se reparte. Sin `easing`, Compose usa una curva que arranca deprisa y frena: a la mitad del tiempo ya ha recorrido más de la mitad del camino. *(En la actividad: [A42, paso 4](../UD4-multimedia/actividades/A42-animacion.md#paso-4--la-pieza-que-anima).)*

**21.** En `pizarra` (A43), con unos puntos y un trazo dibujados, al girar el emulador el dibujo sigue igual: `puntos` y `trazos` son estado de Compose.

```kotlin
    val puntos = remember { mutableStateListOf<Offset>() }
    val trazos = remember { mutableStateListOf<List<Offset>>() }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Son estado, pero guardado con `remember`: al girar, Android crea otra vez la actividad y se pierde. El dibujo desaparece y vuelve `Puntos: 0 · Trazos: 0`. Para conservarlo, las listas irían en un ViewModel; aun así, al girar cambian el ancho y el alto del lienzo, y las posiciones, que son píxeles, ya no caerían en el mismo sitio. *(En la actividad: [A43, más práctica](../UD4-multimedia/actividades/A43-canvas-y-gestos.md#1-girar-con-un-dibujo-hecho).)*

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

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* El vídeo se carga una sola vez, al crear el reproductor: **Reproducir** solo llama a `play()` (la b). `prepare()` lo empieza a preparar, y por eso sale `Vídeo: preparando…` y enseguida `Vídeo: en pausa`. `DisposableEffect` escucha mientras se ve la pantalla y libera al salir. *(En la actividad: [A45, paso 5](../UD4-multimedia/actividades/A45-video.md#paso-5--el-detalle-el-reproductor-y-su-oyente).)*

**23.** En `video` (A45), con el vídeo en marcha, al ir a la pantalla de inicio del emulador el vídeo se para solo, porque `onDispose { video.release() }` libera el reproductor.

```kotlin
    DisposableEffect(Unit) {
        …
        video.addListener(oyente)
        onDispose { video.release() }
    }
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El vídeo **sigue** aunque no se vea: al ir a la pantalla de inicio, la actividad no se destruye, la pantalla sigue en la composición y `onDispose` no se ejecuta. Si se vuelve pasados los cinco segundos, dice `Vídeo: terminado`. Para pararlo al salir habría que escuchar el ciclo de vida (`onStop`) y llamar a `pause()`. *(En la actividad: [A45, más práctica](../UD4-multimedia/actividades/A45-video.md#2-salir-con-el-vídeo-en-marcha).)*

**24.** En `grabadora` (A46), `context` es un `Context`. En un móvil con Android 11 (API 30), esta línea crea el grabador con `MediaRecorder()`, sin contexto, y `@Suppress("DEPRECATION")` solo calla el aviso de que esa forma está en desuso.

```kotlin
    val grabador = if (Build.VERSION.SDK_INT >= 31) MediaRecorder(context) else @Suppress("DEPRECATION") MediaRecorder()
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Desde Android 12 (API 31), el grabador se crea con el contexto; antes, sin él. `Build.VERSION.SDK_INT` dice en qué versión está el móvil, y en la API 30 se usa la forma antigua. `@Suppress` no cambia lo que hace el código: le dice a Android Studio que se sabe que está en desuso. *(En la actividad: [A46, paso 5](../UD4-multimedia/actividades/A46-grabar-audio.md#paso-5--el-detalle-grabar).)*

**25.** En valora (semana 12), `.\gradlew.bat assembleDebug` genera `app\build\outputs\apk\debug\app-debug.apk` sin firmar; para instalarlo con `adb install -r`, antes hay que crear una clave propia en Android Studio y firmarlo.

```powershell
.\gradlew.bat assembleDebug
& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" install -r app\build\outputs\apk\debug\app-debug.apk
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El APK de **depuración** sale ya firmado, con la clave de depuración que Android Studio crea sola en el ordenador; `adb install -r` lo instala tal cual, y `-r` sustituye la versión que ya hubiera. Una clave propia hace falta para el APK de publicación, no para este. *(En la guía: [valora, semana 12](../proyectos/valora/guia.md#semana-12--el-apk-logcat-y-la-documentación).)*
