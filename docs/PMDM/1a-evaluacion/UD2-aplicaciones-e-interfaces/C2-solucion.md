# PMDM · Cuestionario C2 · soluciones

Los errores de compilación y las salidas de Flutter son los reales: los que dan Gradle (Kotlin 2.2.10) y Flutter 3.50.1 sobre la copia que dice la pregunta, con el cambio que pide; en las rutas de los errores, la copia está en `C:\dam\pmdm\c2`. Lo que se ve en el emulador es lo que dicen las actividades y la guía de valora. En los errores se copia solo la línea que empieza por `e:`, que dice qué ha fallado.

## Cuestiones sobre las actividades y el proyecto

### Las actividades

**1.** De [A21](actividades/A21-estrellas.md): el componente, de `Estrellas.kt` ([paso 3](actividades/A21-estrellas.md#paso-3--la-pieza-el-componente-estrellas)), y el estado, de `PantallaEstrellas` en `MainActivity.kt` ([paso 4](actividades/A21-estrellas.md#paso-4--el-detalle-el-estado)). `Estrellas(nota: Int, onChanged: (Int) -> Unit, modifier: Modifier = Modifier)` no devuelve nada; `i` es un `Int`, de 1 a 5; `nota`, en la pantalla, es un `Int` guardado en un estado, y `nueva`, el `Int` que llega con el aviso.

```kotlin
            Text(
                text = if (i <= nota) "★" else "☆",
                fontSize = 40.sp,
                modifier = Modifier.clickable { onChanged(i) }
            )
```

```kotlin
    var nota by remember { mutableStateOf(0) } // el estado: la nota elegida
```

```kotlin
        Estrellas(nota = nota, onChanged = { nueva -> nota = nueva })
```

- a) ¿Qué es `(Int) -> Unit`? Al tocar la cuarta estrella, ¿qué hace el componente y qué hace la pantalla, y en qué orden?
- b) ¿Por qué `Estrellas` no guarda la nota ni la cambia? ¿Qué quiere decir «el estado baja y los eventos suben» en estas dos líneas?
- c) En una copia del proyecto terminado de A21, cambia la línea del estado por `var nota by mutableStateOf(0) // el estado: la nota elegida`. ¿Compila? Pulsa ▶ y toca la cuarta estrella: ¿qué sale, y por qué? ¿Qué hace cada una de las dos piezas, `mutableStateOf` y `remember`?

**Respuesta.**

- a) `(Int) -> Unit` es el tipo de una función que recibe un `Int` y no devuelve nada: es la forma de **avisar**. Al tocar la cuarta estrella, primero el componente llama a `onChanged(4)` y no cambia nada más; después la pantalla recibe el aviso en `{ nueva -> nota = nueva }` y guarda 4 en su estado; por último, Compose vuelve a ejecutar `PantallaEstrellas`, que lee `nota` (recomposición), y se dibujan cuatro estrellas llenas y `Nota: 4`.
- b) Para que sirva en cualquier pantalla: el componente solo recibe lo que tiene que mostrar y avisa de lo que pasa, y quien lo usa decide qué hacer con el aviso (en valora, el mismo `Estrellas` avisa al ViewModel). El estado **baja** en `nota = nota`: la pantalla le pasa al componente la nota que tiene que dibujar. El evento **sube** en `onChanged = { nueva -> nota = nueva }`: el componente le avisa a la pantalla, que es quien guarda el dato.
- c) Compila (Android Studio lo subraya, pero no es un error de compilación). Al tocar la cuarta estrella no cambia nada: siguen las cinco vacías y `Nota: 0`. El toque asigna 4 al estado y Compose vuelve a ejecutar `PantallaEstrellas`, pero esa ejecución vuelve a crear el estado, otra vez con 0, y dibuja ese. `mutableStateOf` hace que Compose vigile el valor y vuelva a dibujar al cambiarlo; `remember` hace que el valor dure de una ejecución a la siguiente. Hacen falta los dos.

([A21, paso 3](actividades/A21-estrellas.md#paso-3--la-pieza-el-componente-estrellas), [paso 4](actividades/A21-estrellas.md#paso-4--el-detalle-el-estado) y [«Sin `remember`»](actividades/A21-estrellas.md#2-sin-remember); [UD2, apartado 2](apuntes.md#2-componentes-reciben-datos-y-avisan) y [apartado 3](apuntes.md#3-el-estado-y-el-redibujado).)

**2.** De [A22](actividades/A22-giro.md): el contador de actividades, de `MainActivity.kt` ([paso 2](actividades/A22-giro.md#paso-2--el-esqueleto-la-pantalla-y-el-contador-de-actividades)); el ViewModel, de `GiroViewModel.kt` ([paso 3](actividades/A22-giro.md#paso-3--la-pieza-el-viewmodel)), y la pantalla que lo lee, `PantallaGiro` ([paso 4](actividades/A22-giro.md#paso-4--el-detalle-la-pantalla-lee-el-viewmodel)). `actividadesCreadas` es un `Int`; `GiroUiState` es una `data class` con `val nota: Int`; `cambiarNota(nueva: Int)` no devuelve nada; `viewModel()` devuelve el `GiroViewModel` de la pantalla, y `uiState`, dentro de `PantallaGiro`, es un `GiroUiState`.

```kotlin
// Cuántas actividades se han creado desde que se abrió la app
var actividadesCreadas = 0
```

```kotlin
class GiroViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(GiroUiState())
    val uiState: StateFlow<GiroUiState> = _uiState.asStateFlow()

    fun cambiarNota(nueva: Int) {
        _uiState.update { it.copy(nota = nueva) }
    }
}
```

```kotlin
    viewModel: GiroViewModel = viewModel()
) {
    val uiState by viewModel.uiState.collectAsState()
```

```kotlin
        Estrellas(nota = uiState.nota, onChanged = viewModel::cambiarNota)
```

- a) Con la nota en 4, se gira el emulador y, después, se va a la pantalla de inicio y se vuelve a la app. ¿Qué dicen la nota y el número de la actividad cada vez, y por qué?
- b) ¿Por qué hay dos propiedades, `_uiState`, privada, y `uiState`, de tipo `StateFlow`? ¿Qué hace `collectAsState()`?
- c) En una copia del proyecto terminado de A22, cambia la última línea por `Estrellas(nota = uiState.nota, onChanged = { nueva -> uiState.nota = nueva })` y pulsa ▶. Copia el error de la ventana **Build**. ¿Por qué no se puede cambiar la nota así, y quién es el único que puede cambiarla?

**Respuesta.**

- a) Al girar: `Nota: 4` y `Actividad nº 2`. Android destruye la actividad nº 1 y crea otra, cuyo `onCreate` suma uno al contador; la pantalla nueva pide el ViewModel con `viewModel()` y recibe **el mismo**, con la nota en 4. Al ir a la pantalla de inicio y volver: `Nota: 4` y el número **no cambia**, `Actividad nº 2`: la actividad solo se para (`onPause`, `onStop`) y vuelve (`onStart`, `onResume`), sin destruirse, y `onCreate` no se vuelve a ejecutar.
- b) `_uiState` es un `MutableStateFlow`, que se puede cambiar, y es privado: solo el ViewModel lo cambia. `uiState` es el mismo estado como `StateFlow`, de solo lectura: la pantalla lo puede leer, pero no cambiar. `collectAsState()` convierte ese `StateFlow` en un estado de Compose: cada vez que cambia, la pantalla se vuelve a dibujar.
- c) No compila:

  ```
  e: file:///C:/dam/pmdm/c2/giro/app/src/main/java/dam/giro/MainActivity.kt:59:71 'val' cannot be reassigned.
  ```

  La columna 71 es `nota`, en `uiState.nota = nueva`: `nota` es un `val` de `GiroUiState`, que no se puede cambiar, y la pantalla solo tiene el estado de solo lectura. El único que puede cambiar la nota es el ViewModel, con `cambiarNota`, que pone en `_uiState` una copia con la nota nueva (`it.copy(nota = nueva)`). Por eso la pantalla le **pide** el cambio con `viewModel::cambiarNota`: el estado baja del ViewModel y el evento sube hasta él.

([A22, paso 2](actividades/A22-giro.md#paso-2--el-esqueleto-la-pantalla-y-el-contador-de-actividades), [paso 3](actividades/A22-giro.md#paso-3--la-pieza-el-viewmodel) y [paso 4](actividades/A22-giro.md#paso-4--el-detalle-la-pantalla-lee-el-viewmodel); [UD2, apartado 4](apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla) y [apartado 5](apuntes.md#5-el-viewmodel-el-estado-fuera-de-la-actividad).)

**3.** De [A23](actividades/A23-formulario.md): `validarComentario`, de `Comentario.kt` ([paso 3](actividades/A23-formulario.md#paso-3--el-detalle-la-validación)), y dos trozos de `PantallaFormulario` ([paso 2](actividades/A23-formulario.md#paso-2--la-pantalla-y-el-campo) y paso 3). `validarComentario(texto: String): String?` devuelve el mensaje de error o `null`; `texto`, `error` y `enviado` son estados de la pantalla, de tipo `String`, `String?` y `String`.

```kotlin
fun validarComentario(texto: String): String? {
    val limpio = texto.trim()
    return when {
        limpio.isEmpty() -> "Escribe un comentario"
        Regex("""\S+@\S+\.\S+""").containsMatchIn(limpio) -> "Sin correos: el buzón es anónimo"
        Regex("""(\d\s?){9}""").containsMatchIn(limpio) -> "Sin teléfonos: el buzón es anónimo"
        else -> null
    }
}
```

```kotlin
    var error by rememberSaveable { mutableStateOf<String?>(null) } // el error, o null
```

```kotlin
        Button(onClick = {
            error = validarComentario(texto)
            if (error == null) {
                enviado = texto
                texto = ""
            }
        }) {
```

- a) ¿Por qué `validarComentario` devuelve `String?` y no `Boolean`? ¿Qué devuelve con un texto de tres espacios, y por qué?
- b) Al pulsar **Enviar** con un teléfono, ¿qué se ve en el campo y debajo de él? ¿Por qué el texto no se borra, y por qué el error no desaparece al corregirlo hasta que se vuelve a pulsar **Enviar**?
- c) En una copia del proyecto terminado de A23, cambia `mutableStateOf<String?>(null)` por `mutableStateOf(null)` y pulsa ▶. Copia el error de la ventana **Build**. ¿Por qué hace falta escribir `<String?>`?

**Respuesta.**

- a) Porque tiene que decir **qué** falla, no solo si falla: devuelve el mensaje que se muestra debajo del campo, o `null` si el comentario es correcto. Con tres espacios devuelve `"Escribe un comentario"`: `trim()` quita los espacios del principio y del final, `limpio` queda vacío y se cumple la primera condición del `when`.
- b) El campo se pone en rojo (`isError`) y debajo sale `Sin teléfonos: el buzón es anónimo`. El texto se queda porque solo se vacía dentro de `if (error == null)`: con error, se deja para corregirlo. El error solo cambia cuando se le asigna, y eso solo pasa al pulsar **Enviar** (`error = validarComentario(texto)`): se valida al enviar, no mientras se escribe.
- c) No compila:

  ```
  e: file:///C:/dam/pmdm/c2/formulario/app/src/main/java/dam/formulario/MainActivity.kt:50:21 Assignment type mismatch: actual type is 'String?', but 'Nothing?' was expected.
  ```

  La línea 50 es `error = validarComentario(texto)`. Con `mutableStateOf(null)`, Kotlin deduce el tipo del estado a partir del valor inicial, `null`, y el tipo de `null` solo es `Nothing?`: un estado que solo puede valer `null`. `<String?>` dice que el estado puede ser un `String` o `null`, que es lo que devuelve `validarComentario`.

([A23, paso 2](actividades/A23-formulario.md#paso-2--la-pantalla-y-el-campo) y [paso 3](actividades/A23-formulario.md#paso-3--el-detalle-la-validación); [UD2, apartado 6](apuntes.md#6-formularios-validar-al-enviar).)

**4.** De [A24, paso 2](actividades/A24-navegacion.md#paso-2--el-esqueleto-dos-pantallas-y-la-pila), `AppModulos`, de `MainActivity.kt`. `navController` es el `NavHostController` que da `rememberNavController()`; `navigate(ruta: String)` y `popBackStack()` son sus funciones; `PantallaLista(onElegido: (String) -> Unit)` y `PantallaDetalle(modulo: String, onVolver: () -> Unit)` son las dos pantallas, y `entrada` es la `NavBackStackEntry` del destino.

```kotlin
    NavHost(navController = navController, startDestination = "lista") {
        composable("lista") {
            PantallaLista(onElegido = { modulo -> navController.navigate("detalle/$modulo") })
        }
        composable("detalle/{modulo}") { entrada ->
            val modulo = entrada.arguments?.getString("modulo") ?: ""
            PantallaDetalle(modulo = modulo, onVolver = { navController.popBackStack() })
        }
    }
```

- a) Se abre la app, se toca **SI** y se pulsa «atrás» dos veces. ¿Qué pantallas hay en la pila después de cada paso, y qué pasa con el segundo «atrás»?
- b) ¿Cómo llega `SI` hasta `PantallaDetalle`? ¿Por qué `PantallaLista` no recibe el `navController`?
- c) En una copia del proyecto terminado de A24, cambia `"detalle/$modulo"` por `"detalles/$modulo"`. ¿Compila? Pulsa ▶ y toca **SI**: ¿qué pasa? ¿Es un error de compilación o de ejecución, y por qué?

**Respuesta.**

- a) Al abrir, la pila tiene solo la lista. Al tocar **SI**, `navigate("detalle/SI")` pone el detalle encima: lista y detalle de SI, y se ve el detalle. Con el primer «atrás», el detalle se quita y queda la lista, tal como estaba. Con el segundo «atrás», se quita la lista, que era la única pantalla de la pila, y la app se cierra.
- b) Va en la ruta: `"detalle/SI"` encaja con el destino `"detalle/{modulo}"`, y la parte entre llaves es un argumento, `modulo`, que vale `SI`; el destino lo lee con `entrada.arguments?.getString("modulo")` y se lo pasa a `PantallaDetalle`. `PantallaLista` no recibe el `navController` porque no decide adónde se va: solo avisa con `onElegido` del módulo que se ha tocado, y `AppModulos` decide. Así la lista no depende de la navegación.
- c) Compila. Al tocar **SI**, la app se cierra. Es un error de ejecución: para el compilador, las rutas son textos, y `"detalles/SI"` es un texto tan válido como `"detalle/SI"`; pero al ejecutarse, el `NavController` busca en el `NavHost` un destino con esa ruta y no hay ninguno. Por eso cada ruta se escribe igual en el `composable(…)` y en el `navigate(…)`.

([A24, paso 2](actividades/A24-navegacion.md#paso-2--el-esqueleto-dos-pantallas-y-la-pila) y [«Una ruta mal escrita»](actividades/A24-navegacion.md#2-una-ruta-mal-escrita); [UD2, apartado 7](apuntes.md#7-navegación-entre-pantallas).)

**5.** De [A25, paso 4](actividades/A25-dialogos-y-material.md#paso-4--las-piezas-el-aviso-con-deshacer), parte de `PantallaContador`, de `MainActivity.kt`. `cuenta` es un `Int` y `preguntando`, un `Boolean`, los dos en `rememberSaveable`; `avisos` es un `SnackbarHostState`, y su función `suspend fun showSnackbar(message: String, actionLabel: String? = null, …): SnackbarResult` muestra el aviso y espera a que se vaya; `ambito` es el `CoroutineScope` que da `rememberCoroutineScope()`; `DialogoPonerACero(onConfirmar: () -> Unit, onCancelar: () -> Unit)` es el `AlertDialog`.

```kotlin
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
```

- a) ¿Cuándo se ve el diálogo, y qué hay que hacer para cerrarlo? ¿Por qué `preguntando` está en `rememberSaveable`?
- b) ¿Por qué `val anterior = cuenta` va antes de `cuenta = 0`? ¿Qué pasa con la cuenta si se pulsa **Deshacer**, y si no?
- c) En una copia del proyecto terminado de A25, quita `ambito.launch {` y su `}`, y deja las dos líneas de dentro donde estaban. Pulsa ▶ y copia el error de la ventana **Build**. ¿Por qué `showSnackbar` necesita ir dentro de `ambito.launch`?
- d) ¿Por qué se usan aquí las dos piezas, el diálogo antes y el aviso después?

**Respuesta.**

- a) Mientras `preguntando` sea `true`: en Compose, el diálogo es un estado, y el `if` solo lo dibuja entonces. Para cerrarlo se pone `preguntando` a `false`, que es lo que hacen los dos botones y `onDismissRequest` (tocar fuera o «atrás»). Está en `rememberSaveable` para que el diálogo siga abierto al girar el móvil: con `remember`, al volver a crearse la actividad, `preguntando` volvería a `false` y el diálogo se cerraría.
- b) Para guardar la cuenta que había antes de borrarla: después de `cuenta = 0`, `anterior` valdría 0 y **Deshacer** no devolvería nada. Si se pulsa **Deshacer**, `showSnackbar` devuelve `SnackbarResult.ActionPerformed` y la cuenta vuelve a la de antes (3, por ejemplo); si no, el aviso se va solo a los pocos segundos y la cuenta se queda en 0.
- c) No compila:

  ```
  e: file:///C:/dam/pmdm/c2/dialogos-y-material/app/src/main/java/dam/dialogos/MainActivity.kt:58:44 Suspend function 'suspend fun showSnackbar(message: String, actionLabel: String? = ..., withDismissAction: Boolean = ..., duration: SnackbarDuration = ...): SnackbarResult' can only be called from a coroutine or another suspend function.
  ```

  `showSnackbar` **espera** a que el aviso se vaya para devolver qué ha pasado: es una función `suspend`, y solo se puede llamar desde una corrutina. `onConfirmar` es una función normal; `ambito.launch { … }` abre una corrutina en el ámbito de la pantalla, que espera al aviso mientras la pantalla sigue respondiendo.
- d) Porque hacen cosas distintas: el diálogo **interrumpe** y pide una decisión antes de poner a cero; el aviso **informa** sin interrumpir y, por si acaso, deja deshacerlo después.

([A25, paso 3](actividades/A25-dialogos-y-material.md#paso-3--las-piezas-el-menú-y-el-diálogo), [paso 4](actividades/A25-dialogos-y-material.md#paso-4--las-piezas-el-aviso-con-deshacer) y [«Girar con el diálogo abierto»](actividades/A25-dialogos-y-material.md#1-girar-con-el-diálogo-abierto); [UD2, apartado 9](apuntes.md#9-diálogos-avisos-y-menús).)

**6.** De [A26, paso 4](actividades/A26-tableta.md#paso-4--el-detalle-medir-la-pantalla-y-decidir), `MainActivity.kt`: el principio de `PantallaTableta`, la fila y la pieza `Caja`. `tableta` es un `Boolean`; `smallestScreenWidthDp` es un `Int`, en `dp`; `innerPadding` es el `PaddingValues` que da el `Scaffold`, y `Caja(texto: String, modifier: Modifier)` no devuelve nada.

```kotlin
    // Tableta: el lado más corto de la pantalla mide al menos 600 dp
    val tableta = LocalConfiguration.current.smallestScreenWidthDp >= 600
```

```kotlin
            Row(modifier = Modifier.padding(innerPadding)) {
                Caja("Lista", Modifier.weight(1f))
                Caja("Detalle", Modifier.weight(1f))
            }
```

```kotlin
@Composable
fun Caja(texto: String, modifier: Modifier) {
    Card(modifier = modifier.padding(4.dp).fillMaxSize()) {
```

- a) ¿Qué forma usa la app en el Pixel 9 (412 × 915 `dp`) y en la Pixel Tablet (1280 × 800 `dp`)? ¿Cambia al girarlos? ¿Por qué se mide el lado más corto y no el ancho?
- b) ¿Qué hace `Modifier.weight(1f)` en la fila y en la columna?
- c) En una copia del proyecto terminado de A26, cambia en `Caja` la línea de la `Card` por `Card(modifier = Modifier.weight(1f).padding(4.dp).fillMaxSize()) {` y pulsa ▶. Copia el error de la ventana **Build**. ¿Por qué `weight` se escribe donde se usa `Caja` y llega a ella por su parámetro `modifier`?

**Respuesta.**

- a) En el Pixel 9, el lado más corto mide 412, menos de 600: `Móvil: en columna`, y girado sigue igual, porque girado mide 915 × 412 y su lado más corto sigue siendo 412. En la Pixel Tablet mide 800: `Tableta: en fila`, también girada. Se mide el lado más corto porque no cambia al girar: la forma depende del dispositivo y no de cómo se sujeta. Con el ancho, el Pixel 9 girado (915) se tomaría por una tableta.
- b) Reparte el espacio entre las cajas según su peso: con las dos a `1f`, cada una ocupa la mitad del ancho en la fila y la mitad del alto en la columna.
- c) No compila:

  ```
  e: file:///C:/dam/pmdm/c2/tableta/app/src/main/java/dam/tableta/MainActivity.kt:63:30 Unresolved reference 'weight'.
  ```

  `weight` solo existe dentro de un `Row` o de un `Column`, porque reparte el espacio de la fila o de la columna; dentro de `Caja` no hay ninguno. Por eso se escribe donde se coloca la caja, dentro del `Row` o del `Column`, y llega a `Caja` por su parámetro `modifier`. Así la misma `Caja` sirve en las dos formas.

([A26, paso 3](actividades/A26-tableta.md#paso-3--el-esqueleto-la-barra-y-las-cajas), [paso 4](actividades/A26-tableta.md#paso-4--el-detalle-medir-la-pantalla-y-decidir) y [«Decidir con el ancho»](actividades/A26-tableta.md#2-decidir-con-el-ancho); [UD2, apartado 8](apuntes.md#8-pantallas-de-distintos-tamaños).)

**7.** De [A27](actividades/A27-intents.md), `Intents.kt` y `SegundaActivity.kt`: `abrirSegunda` ([paso 3](actividades/A27-intents.md#paso-3--intent-explícito-la-segunda-actividad)), la línea que lee el mensaje en `onCreate` de `SegundaActivity` y `abrirMapa` con `lanzar` ([paso 5](actividades/A27-intents.md#paso-5--intents-implícitos-web-teléfono-y-mapa)). `context` es un `Context`; `intent` es un `Intent`; `getStringExtra(name: String)` devuelve un `String?`; `direccion` es un `String`, y `lanzar(context: Context, intent: Intent)` no devuelve nada.

```kotlin
fun abrirSegunda(context: Context) {
    val intent = Intent(context, SegundaActivity::class.java)
    intent.putExtra("mensaje", "Hola desde la primera pantalla")
    context.startActivity(intent)
}
```

```kotlin
        val mensaje = intent.getStringExtra("mensaje") ?: "Sin mensaje"
```

```kotlin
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

- a) ¿Cuál de los dos intents es explícito y cuál implícito? ¿Qué dice cada uno, y quién decide qué se abre?
- b) En una copia del proyecto terminado de A27, cambia en `abrirSegunda` la clave `"mensaje"` por `"texto"`. Pulsa ▶ y pulsa **Abrir la segunda pantalla**: ¿qué dice? ¿Qué hace el `?:`?
- c) ¿Por qué `abrirMapa` pasa por `lanzar` y `abrirSegunda` no? ¿Qué pasaría sin el `catch` en un móvil sin ninguna app de mapas?

**Respuesta.**

- a) El de `abrirSegunda` es **explícito**: dice qué actividad se abre, `SegundaActivity`, de la propia app, y no hay nada que decidir. El de `abrirMapa` es **implícito**: dice qué se quiere hacer, `ACTION_VIEW` («ver»), y con qué datos, la dirección `geo:0,0?q=…`; Android busca las apps que dicen en su manifiesto que atienden esa acción con ese tipo de dirección, y abre una (si hay varias, pregunta cuál).
- b) `Recibido: Sin mensaje`. El extra viaja con la clave `"texto"`, pero `SegundaActivity` lo busca con `"mensaje"`: `getStringExtra` no lo encuentra y devuelve `null`. El `?:` da el valor de la derecha cuando el de la izquierda es `null`, y así `mensaje` es siempre un `String`. Las claves tienen que escribirse igual al ponerlas y al leerlas.
- c) Porque el intent implícito puede no tener ninguna app que lo atienda, y entonces `startActivity` lanza `ActivityNotFoundException`. `SegundaActivity` es de la propia app y está en su manifiesto: siempre existe. Sin el `catch`, en un móvil sin app de mapas, nadie capturaría el error y la app se cerraría; con él, sale el `Toast` `No hay ninguna app para esto` y la app sigue abierta.

([A27, paso 3](actividades/A27-intents.md#paso-3--intent-explícito-la-segunda-actividad), [paso 5](actividades/A27-intents.md#paso-5--intents-implícitos-web-teléfono-y-mapa) y [«Una dirección que nadie abre»](actividades/A27-intents.md#1-una-dirección-que-nadie-abre); [UD2, apartado 11](apuntes.md#11-intents-abrir-otra-pantalla-y-otras-apps).)

**8.** De [A28](actividades/A28-flutter.md): el toque, de `lib/estrellas.dart` ([paso 3](actividades/A28-flutter.md#paso-3--la-pieza-el-widget-estrellas)), y el estado de la pantalla, de `lib/main.dart` ([paso 4](actividades/A28-flutter.md#paso-4--el-detalle-la-pantalla-con-estado)). `onChanged` es un `ValueChanged<int>`, una función que recibe un `int`; `i` es un `int`, de 1 a 5; `_nota` es un `int`, campo de `_PantallaEstrellasState`, y `setState(VoidCallback fn)` recibe una función sin parámetros.

```dart
          GestureDetector(
            onTap: () => onChanged(i),
```

```dart
  int _nota = 0; // el estado: la nota elegida
```

```dart
            Estrellas(
              nota: _nota,
              onChanged: (nueva) => setState(() => _nota = nueva),
            ),
```

En una copia del proyecto terminado de A28, ejecuta `flutter analyze` y `flutter test`. Después cambia `onChanged: (nueva) => setState(() => _nota = nueva),` por `onChanged: (nueva) => _nota = nueva,` y vuelve a ejecutar los dos. Copia lo que dice `flutter analyze` y, de `flutter test`, las líneas `Expected` y `Actual`.

- a) ¿Qué sale cada vez? ¿Por qué `flutter analyze` no se queja, y la prueba falla?
- b) ¿Qué hace `setState`? ¿Qué es lo que hace lo mismo en `estrellas`, la de Kotlin?
- c) ¿Qué es en Compose el `GestureDetector` con `onTap`, y qué es `ValueChanged<int>`?
- d) Con la nota en 4, al girar el emulador, ¿qué pasa con la nota en `estrellas-flutter` y en `estrellas`, y por qué?

**Respuesta.**

- a) Con el proyecto tal cual, `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`. Con el cambio, `flutter analyze` sigue diciendo `No issues found!`, y la prueba falla:

  ```
  Expected: exactly one matching candidate
    Actual: _TextWidgetFinder:<Found 0 widgets with text "Nota: 4": []>
  ```

  `_nota = nueva` es Dart correcto, y `flutter analyze` solo mira si el código está bien escrito. Pero la prueba toca la cuarta estrella y no encuentra `Nota: 4`: `_nota` vale 4, pero nadie ha avisado a Flutter, `build` no se vuelve a ejecutar y la pantalla sigue diciendo `Nota: 0`.
- b) `setState` cambia el dato **y avisa** a Flutter, que vuelve a ejecutar `build` con el valor nuevo. En `estrellas` lo hace el propio estado: asignar `nota = nueva` a un estado de `mutableStateOf` (con `remember`) hace que Compose vuelva a ejecutar la función que lo lee.
- c) `GestureDetector(onTap: …)` es `Modifier.clickable { … }`: hace que el texto responda al toque. `ValueChanged<int>` es `(Int) -> Unit`: una función que recibe un número y no devuelve nada, la del aviso.
- d) En `estrellas-flutter` la nota sigue en 4: la app es una sola actividad que Android no destruye al girar (su manifiesto declara `android:configChanges` con `orientation` y `screenSize`), y Flutter solo vuelve a ejecutar `build`, con el mismo `State`. En `estrellas` vuelve a 0: Android destruye la actividad y crea otra, y lo guardado con `remember` se pierde.

([A28, paso 3](actividades/A28-flutter.md#paso-3--la-pieza-el-widget-estrellas), [paso 4](actividades/A28-flutter.md#paso-4--el-detalle-la-pantalla-con-estado), [paso 5](actividades/A28-flutter.md#paso-5--comparar-con-estrellas), [«Sin `setState`»](actividades/A28-flutter.md#1-sin-setstate) y [«Girar el móvil»](actividades/A28-flutter.md#2-girar-el-móvil); [UD2, apartado 12](apuntes.md#12-flutter-la-misma-idea-en-dart).)

### valora

**9.** De la [semana 3](../proyectos/valora/guia.md#semana-3--las-estrellas-y-el-viewmodel) de valora: `cambiarDocente`, de `ValoraViewModel.kt`, y `FilaCategoria`, de `MainActivity.kt`, con una de las líneas que la usan en `PantallaValora`. `ValoraUiState` es una `data class` con `val nueva: Valoracion`; `Valoracion`, una `data class` con `val docente: Int`, `val materiales: Int` y `val clases: Int`; `_uiState` es un `MutableStateFlow<ValoraUiState>`; `FilaCategoria(nombre: String, nota: Int, onChanged: (Int) -> Unit)` y `Estrellas(nota: Int, onChanged: (Int) -> Unit, modifier: Modifier = Modifier)` no devuelven nada, y `uiState`, en la pantalla, es un `ValoraUiState`.

```kotlin
    fun cambiarDocente(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(docente = nota)) }
    }
```

```kotlin
@Composable
fun FilaCategoria(nombre: String, nota: Int, onChanged: (Int) -> Unit) {
    Text(
        text = nombre,
        style = MaterialTheme.typography.titleMedium,
        modifier = Modifier.padding(top = 16.dp)
    )
    Estrellas(nota = nota, onChanged = onChanged)
}
```

```kotlin
        FilaCategoria(stringResource(R.string.docente), uiState.nueva.docente, viewModel::cambiarDocente)
```

En una copia recién hecha de la semana 3, cambia la línea de dentro de `cambiarDocente` por `_uiState.value.nueva.copy(docente = nota)`. Comprueba que compila, pulsa ▶ y toca la cuarta estrella de Docente y la tercera de Materiales.

- a) ¿Qué pasa en cada categoría, y por qué? ¿Qué hace `copy` y qué hace `update`?
- b) ¿Por qué `FilaCategoria` se escribe una vez y se usa tres? ¿Qué cambia de una fila a otra?
- c) Sigue el camino del toque en la cuarta estrella de Docente, con la versión de la guía, desde `Estrellas` hasta que se vuelve a dibujar.

**Respuesta.**

- a) Compila. Docente no cambia: siguen sus cinco estrellas vacías. Materiales sí: tres llenas. `copy` no cambia la valoración: crea **otra**, igual pero con `docente` cambiado. Con el cambio, esa copia se crea y se tira, y `_uiState` sigue con la valoración de antes; nadie se entera. `update` es lo que **pone** en `_uiState` lo que devuelve la función (el estado copiado con la valoración nueva): al cambiar, el `StateFlow` avisa y la pantalla se vuelve a dibujar.
- b) Porque las tres categorías son iguales y solo cambian en tres cosas, que son sus parámetros: el nombre (`stringResource(R.string.docente)`), la nota que se dibuja (`uiState.nueva.docente`) y a quién avisa (`viewModel::cambiarDocente`).
- c) El toque en la cuarta estrella → `Estrellas` llama a `onChanged(4)` → `FilaCategoria` lo pasa tal cual → `viewModel.cambiarDocente(4)` → `_uiState.update { … docente = 4 … }` → `collectAsState()` avisa a `PantallaValora` → se vuelve a dibujar, con cuatro estrellas llenas en Docente.

([semana 3](../proyectos/valora/guia.md#semana-3--las-estrellas-y-el-viewmodel) y el camino de un toque de la [semana 6](../proyectos/valora/guia.md#semana-6--repaso-antes-del-p1); [UD2, apartado 5](apuntes.md#5-el-viewmodel-el-estado-fuera-de-la-actividad).)

**10.** De la [semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema) de valora, `AppValora`, de `MainActivity.kt`. `viewModel()` devuelve un `ValoraViewModel`; `PantallaValorar(viewModel: ValoraViewModel, onResumen: () -> Unit)` y `PantallaResumen(viewModel: ValoraViewModel, onVolver: () -> Unit)` son las dos pantallas.

```kotlin
@Composable
fun AppValora() {
    val navController = rememberNavController()
    val viewModel: ValoraViewModel = viewModel()
    NavHost(navController = navController, startDestination = "valorar") {
        composable("valorar") {
            PantallaValorar(viewModel = viewModel, onResumen = { navController.navigate("resumen") })
        }
        composable("resumen") {
            PantallaResumen(viewModel = viewModel, onVolver = { navController.popBackStack() })
        }
    }
}
```

En una copia recién hecha de la semana 4, borra la línea `val viewModel: ValoraViewModel = viewModel()` y, en los dos destinos, cambia `viewModel = viewModel` por `viewModel = viewModel()`. Comprueba que compila, pulsa ▶, guarda una valoración (4, 3 y 5 estrellas, con el comentario «Muy claras las clases») y abre **Resumen**.

- a) ¿Qué dice el resumen, y por qué?
- b) ¿Por qué en la versión de la guía el ViewModel se crea en `AppValora`, y no dentro de cada pantalla?
- c) ¿Por qué la flecha del resumen usa `popBackStack()`, y no `navigate("valorar")`?

**Respuesta.**

- a) Compila, pero el resumen dice `Valoraciones: 0` y las medias, `—`. Cada `viewModel()` está ahora dentro de un destino, y cada destino de la navegación tiene el suyo: la pantalla de valorar guarda en su ViewModel, y el resumen lee otro, vacío.
- b) Porque las dos pantallas tienen que ver las mismas valoraciones: se crea **una vez**, en `AppValora`, y se pasa como parámetro a las dos.
- c) `popBackStack()` quita el resumen de la pila y se vuelve a la pantalla de valorar que había debajo, tal como estaba. `navigate("valorar")` pondría **otra** pantalla de valorar encima: la pila crecería con cada vuelta, y «atrás» recorrería todas.

([semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema); [A24, «Abrir el mismo detalle dos veces»](actividades/A24-navegacion.md#1-abrir-el-mismo-detalle-dos-veces); [UD2, apartado 7](apuntes.md#7-navegación-entre-pantallas).)

**11.** De la [semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema) de valora: tres trozos de `PantallaValorar.kt` y `guardar`, de `ValoraViewModel.kt`. `error` es un `String?` y `preguntando`, un `Boolean`, los dos en `rememberSaveable`; `completa(valoracion: Valoracion): Boolean` dice si tiene las tres notas; `validarComentario(texto: String): String?` devuelve el error del comentario o `null`; `BotonGuardar(activo: Boolean, onGuardar: () -> Unit)` es el botón; `DialogoGuardar(onConfirmar: () -> Unit, onCancelar: () -> Unit)`, el `AlertDialog`; `viewModel` es el `ValoraViewModel` y `uiState`, su `ValoraUiState`; `_valoraciones` es un `MutableStateFlow<List<Valoracion>>`.

```kotlin
    var error by rememberSaveable { mutableStateOf<String?>(null) } // el error del comentario, o null
    var preguntando by rememberSaveable { mutableStateOf(false) } // ¿se ve el diálogo?
```

```kotlin
            BotonGuardar(activo = completa(uiState.nueva), onGuardar = {
                error = validarComentario(uiState.nueva.comentario)
                if (error == null) preguntando = true
            })
```

```kotlin
    if (preguntando) {
        DialogoGuardar(
            onConfirmar = {
                preguntando = false
                viewModel.guardar()
            },
            onCancelar = { preguntando = false }
        )
    }
```

```kotlin
    fun guardar() {
        _valoraciones.update { it + _uiState.value.nueva }
        _uiState.update { ValoraUiState() }
    }
```

- a) Escribe en orden lo que tiene que pasar desde que se elige la última estrella hasta que la valoración queda guardada. ¿Qué pasa si se pulsa **Guardar** con el comentario `escribe a ana@correo.es`?
- b) ¿Por qué la valoración nueva y las guardadas están en el ViewModel, y `error` y `preguntando` en la pantalla?
- c) ¿Qué hace cada línea de `guardar`? ¿Qué se ve en la pantalla de valorar justo después?
- d) Después de guardar, se cierra la app deslizándola fuera de las recientes y se vuelve a abrir. ¿Qué dice el resumen, y por qué?

**Respuesta.**

- a) Con las tres notas, `completa` da `true` y **Guardar** se activa → al pulsarlo, se valida el comentario → si no hay error, `preguntando = true` y se abre el diálogo → **Guardar** en el diálogo cierra el diálogo y llama a `viewModel.guardar()`. Con `escribe a ana@correo.es`, `error` pasa a ser `Sin correos: la valoración es anónima`: el campo se pone en rojo con ese mensaje debajo, el diálogo no se abre y no se guarda nada.
- b) La valoración nueva y las guardadas las necesitan las dos pantallas y tienen que sobrevivir al giro: son el estado de la app, y van en el ViewModel. El error del comentario y si se ve el diálogo solo le importan a esta pantalla: son datos sencillos de la pantalla, en `rememberSaveable`, que también sobreviven al giro.
- c) La primera añade la valoración nueva a la lista de las guardadas (`it + …` es otra lista, con una más). La segunda vuelve al estado del principio, `ValoraUiState()`, con las tres notas a 0 y el comentario vacío. En la pantalla de valorar, justo después, las estrellas salen vacías, el comentario vacío y **Guardar** desactivado: lista para la siguiente persona.
- d) `Valoraciones: 0`. Las valoraciones están en una lista del ViewModel, **en memoria**: sobreviven al giro, pero al cerrar la app se pierden con ella. La semana 8 las pasa a una base de datos.

([semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema) y el camino de guardar de la [semana 6](../proyectos/valora/guia.md#semana-6--repaso-antes-del-p1); [UD2, apartado 5](apuntes.md#5-el-viewmodel-el-estado-fuera-de-la-actividad) y [apartado 6](apuntes.md#6-formularios-validar-al-enviar).)

**12.** De la [semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema) de valora: dos funciones de `Valoracion.kt` y dos líneas de `Medias`, de `PantallaResumen.kt`. `notas` es una `List<Int>`; `valoraciones`, una `List<Valoracion>`; `pesos`, una `List<Int>`, y `mediaGlobal(valoraciones: List<Valoracion>, pesos: List<Int>): String` devuelve la media global ya escrita.

```kotlin
// ¿Tiene las tres notas? Solo entonces se puede guardar
fun completa(valoracion: Valoracion): Boolean =
    valoracion.docente > 0 && valoracion.materiales > 0 && valoracion.clases > 0

// La media de unas notas, con un decimal; «—» si no hay ninguna
fun media(notas: List<Int>): String =
    if (notas.isEmpty()) "—" else String.format(Locale.ROOT, "%.1f", notas.average())
```

```kotlin
        Text("${stringResource(R.string.docente)}: ${media(valoraciones.map { it.docente })}")
        Text("Global: ${mediaGlobal(valoraciones, pesos)}", style = MaterialTheme.typography.titleMedium)
```

- a) ¿Por qué `completa` mira si cada nota es mayor que 0? ¿Dónde se usa su resultado?
- b) Sin ninguna valoración guardada, ¿qué dice el resumen en cada media, y por qué no da un error al hacer la media de una lista vacía? ¿Para qué está `Locale.ROOT`?
- c) ¿Por qué `media` y `mediaGlobal` están en `Valoracion.kt`, reciben listas y devuelven el texto, en lugar de calcularse dentro de `Medias`? ¿Qué otra función de la semana 5 las usa?

**Respuesta.**

- a) Porque el 0 quiere decir «sin elegir»: la valoración nueva empieza con las tres notas a 0, ninguna estrella llena. El resultado se usa en `BotonGuardar(activo = completa(uiState.nueva), …)`: el botón solo se puede pulsar cuando las tres categorías tienen nota.
- b) `Valoraciones: 0` y `—` en Docente, Materiales, Clases y Global. `media` mira primero si la lista está vacía y, si lo está, devuelve `—` sin hacer la media; `mediaGlobal` hace lo mismo. `Locale.ROOT` escribe el decimal con punto (`3.3`), sea cual sea el idioma del móvil; sin él, en un móvil en español saldría con coma.
- c) Porque son cálculos, no piezas de la pantalla: `Medias` solo copia en pantalla los textos que le dan. Al recibir listas y devolver el texto, se pueden usar en cualquier sitio y comprobar sin abrir la app. En la semana 5, `textoResumen` las usa para preparar el texto que se comparte.

([semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema) y [semana 5](../proyectos/valora/guia.md#semana-5--el-resumen-en-una-tableta-y-compartirlo).)

**13.** De la [semana 5](../proyectos/valora/guia.md#semana-5--el-resumen-en-una-tableta-y-compartirlo) de valora: tres trozos de `PantallaResumen` y `compartir`, de `Intents.kt`. `valoraciones` es una `List<Valoracion>`; `context`, un `Context`; `tableta`, un `Boolean`; `textoResumen(valoraciones: List<Valoracion>, pesos: List<Int>): String` devuelve el resumen en una línea; `PESOS` es una `List<Int>`; `innerPadding` es el `PaddingValues` que da el `Scaffold`; `Medias(valoraciones: List<Valoracion>, pesos: List<Int>)` y `ListaValoraciones(valoraciones: List<Valoracion>)` son las dos piezas.

```kotlin
    val context = LocalContext.current
    // Tableta: el lado más corto de la pantalla mide al menos 600 dp
    val tableta = LocalConfiguration.current.smallestScreenWidthDp >= 600
```

```kotlin
                actions = {
                    TextButton(onClick = { compartir(context, textoResumen(valoraciones, PESOS)) }) {
                        Text("Compartir")
                    }
                }
```

```kotlin
        if (tableta) {
            Row(modifier = Modifier.padding(innerPadding)) {
                Column(modifier = Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                    Medias(valoraciones = valoraciones, pesos = PESOS)
                }
                Column(modifier = Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                    ListaValoraciones(valoraciones = valoraciones)
                }
            }
        } else {
```

```kotlin
fun compartir(context: Context, texto: String) {
    val intent = Intent(Intent.ACTION_SEND)
    intent.type = "text/plain"
    intent.putExtra(Intent.EXTRA_TEXT, texto)
    context.startActivity(Intent.createChooser(intent, "Compartir con"))
}
```

En una copia recién hecha de la semana 5, pulsa ▶ en el Pixel 9 y después en la Pixel Tablet; en cada uno, abre **Resumen** y gíralo.

- a) ¿Cómo se colocan las medias y la lista en cada dispositivo, en vertical y girado, y por qué?
- b) ¿Por qué `Medias` y `ListaValoraciones` no saben si están en un móvil o en una tableta? ¿Qué pieza de la A26 hace lo mismo?
- c) ¿Qué intent lanza **Compartir**, explícito o implícito? ¿Sabe valora qué app recibirá el texto? ¿Por qué no hace falta un `try` y un `catch`, como en `lanzar` de la A27?

**Respuesta.**

- a) En el Pixel 9, el lado más corto mide 412: las medias arriba y la lista debajo, en una columna, en vertical y girado. En la Pixel Tablet mide 800: las medias a la izquierda y la lista a la derecha, cada una con la mitad del ancho (`weight(1f)`), también girada. Cada columna se desplaza con `verticalScroll`.
- b) Porque `PantallaResumen` decide **dónde** va cada pieza, y las piezas solo reciben las valoraciones que tienen que mostrar: son las mismas en las dos formas. Es lo que hace `Caja` en la A26.
- c) Un intent **implícito**: `ACTION_SEND`, con el texto en `EXTRA_TEXT` y `type = "text/plain"`. valora no sabe qué app lo recibirá: lo elige la persona en el selector **Compartir con**. No hace falta el `catch` porque `createChooser` muestra siempre el selector, y el selector no falla: si no hay ninguna app que comparta texto, lo dice él.

([semana 5](../proyectos/valora/guia.md#semana-5--el-resumen-en-una-tableta-y-compartirlo); [A26, paso 4](actividades/A26-tableta.md#paso-4--el-detalle-medir-la-pantalla-y-decidir); [A27, paso 4](actividades/A27-intents.md#paso-4--intent-implícito-compartir-un-texto); [UD2, apartado 8](apuntes.md#8-pantallas-de-distintos-tamaños) y [apartado 11](apuntes.md#11-intents-abrir-otra-pantalla-y-otras-apps).)

## Cuestiones sobre los apuntes

Estas preguntas aplican los [apuntes de la UD2](apuntes.md) a lo hecho en las actividades y en valora.

**14.** Con el [apartado 5 de los apuntes](apuntes.md#5-el-viewmodel-el-estado-fuera-de-la-actividad) y su tabla de `remember`, `rememberSaveable` y ViewModel: cuatro estados de las actividades y de valora. `abierto`, en `BarraSuperior` de la [A25](actividades/A25-dialogos-y-material.md#paso-3--las-piezas-el-menú-y-el-diálogo), es un `Boolean`; `preguntando`, en `PantallaValorar` de la [semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema), un `Boolean`; `_valoraciones`, en `ValoraViewModel`, un `MutableStateFlow<List<Valoracion>>`, y `nota`, en `PantallaEstrellas` de la [A21](actividades/A21-estrellas.md#paso-4--el-detalle-el-estado), un `Int`.

```kotlin
    var abierto by remember { mutableStateOf(false) } // ¿se ve el menú?
```

```kotlin
    var preguntando by rememberSaveable { mutableStateOf(false) } // ¿se ve el diálogo?
```

```kotlin
    private val _valoraciones = MutableStateFlow(listOf<Valoracion>())
```

```kotlin
    var nota by remember { mutableStateOf(0) } // el estado: la nota elegida
```

- a) ¿Cuáles de los cuatro sobreviven al giro, y cuáles no?
- b) ¿Por qué el menú de la A25 puede usar `remember` y el diálogo de valora usa `rememberSaveable`?
- c) ¿Por qué las valoraciones guardadas van en el ViewModel, y no en un `rememberSaveable` de `PantallaResumen`? ¿Sobreviven a cerrar la app?

**Respuesta.**

- a) Sobreviven al giro `preguntando`, en `rememberSaveable`, y `_valoraciones`, en el ViewModel. No sobreviven `abierto` ni `nota`, en `remember`: al girar, Android crea otra actividad y vuelven a su valor inicial.
- b) `abierto` es el estado de un componente, la barra, y nadie más lo necesita: si el menú se cierra al girar, no se pierde nada. `preguntando` es una decisión que la persona tiene a medias en la pantalla: con `rememberSaveable`, el diálogo sigue abierto después de girar.
- c) Porque es una lista de objetos que comparten las dos pantallas, con su lógica (`guardar`): es el estado de la app, y eso va en el ViewModel. `rememberSaveable` es para datos sencillos de una pantalla, y el resumen se quita de la pila cada vez que se vuelve a valorar. No sobreviven a cerrar la app: para eso hay que guardarlas en el móvil, en la UD3.

([UD2, apartado 3](apuntes.md#3-el-estado-y-el-redibujado) y [apartado 5](apuntes.md#5-el-viewmodel-el-estado-fuera-de-la-actividad); [A25, paso 3](actividades/A25-dialogos-y-material.md#paso-3--las-piezas-el-menú-y-el-diálogo); [A21, paso 4](actividades/A21-estrellas.md#paso-4--el-detalle-el-estado); [semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema).)

**15.** Con el [apartado 10 de los apuntes](apuntes.md#10-el-tema-de-material-3), sobre el tema, la pieza `Cuenta` de la [A25](actividades/A25-dialogos-y-material.md#paso-2--el-esqueleto-el-scaffold-con-sus-piezas) y el tema de valora de la [semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema). `cuenta` es un `Int`; `Azul40` y `Azul90` son `Color`, de `ui.theme/Color.kt`, y `dynamicColor` es un parámetro `Boolean` de `ValoraTheme`, en `ui.theme/Theme.kt`.

```kotlin
        Text(
            text = "$cuenta",
            style = MaterialTheme.typography.displayLarge,
            color = MaterialTheme.colorScheme.primary
        )
```

```kotlin
val Azul40 = Color(0xFF1F5FBF)
val Azul90 = Color(0xFFD8E2FF)
```

```kotlin
    primary = Azul40,
    primaryContainer = Azul90,
```

- a) En valora, ¿por qué los botones y la barra se ven azules si ninguna pieza escribe un color? En la A25, ¿por qué la cuenta cambia de color y de letra en el paso 5 sin tocar `Cuenta`?
- b) ¿Qué quieren decir los nombres `primary` y `primaryContainer`? ¿Qué son el `FF` y el `1F5FBF` de `Color(0xFF1F5FBF)`?
- c) ¿Por qué en los dos proyectos se cambia `dynamicColor` a `false`? ¿Qué se vería en un emulador con Android 12 o más si se dejara en `true`?

**Respuesta.**

- a) Porque los componentes de Material 3 (`Button`, `TopAppBar`, `TextButton`…) toman `primary` del tema: al cambiar el esquema en `Theme.kt`, cambia toda la app sin tocar las pantallas. En la A25, `Cuenta` no dice ningún color ni ninguna letra: los pide al tema (`colorScheme.primary` y `typography.displayLarge`), y el paso 5 los cambia en `Theme.kt` y `Type.kt`.
- b) Son nombres **por función**, no por color: `primary` es el color principal, y `primaryContainer`, el de fondo de las piezas destacadas, como el botón flotante. En `Color(0xFF1F5FBF)`, `FF` es la opacidad (opaco del todo) y `1F5FBF`, el color en hexadecimal, como en una web.
- c) Para que se vean los colores propios. Con `dynamicColor = true`, desde Android 12 el tema toma los colores del fondo de pantalla del móvil y no usa los del esquema: no se verían ni el azul de valora ni el verde de la A25.

([UD2, apartado 10](apuntes.md#10-el-tema-de-material-3); [A25, paso 2](actividades/A25-dialogos-y-material.md#paso-2--el-esqueleto-el-scaffold-con-sus-piezas) y [paso 5](actividades/A25-dialogos-y-material.md#paso-5--los-detalles-el-tema); [semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema).)

**16.** Con el [apartado 9 de los apuntes](apuntes.md#9-diálogos-avisos-y-menús), sobre diálogos y avisos: `DialogoGuardar`, de `PantallaValorar.kt` ([semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema)), y el aviso de la [A25, paso 4](actividades/A25-dialogos-y-material.md#paso-4--las-piezas-el-aviso-con-deshacer). `onConfirmar` y `onCancelar` son `() -> Unit`; `avisos` es un `SnackbarHostState`.

```kotlin
@Composable
fun DialogoGuardar(onConfirmar: () -> Unit, onCancelar: () -> Unit) {
    AlertDialog(
        onDismissRequest = onCancelar,
        title = { Text("¿Guardar la valoración?") },
        text = { Text("Después ya no se puede cambiar.") },
        confirmButton = { TextButton(onClick = onConfirmar) { Text("Guardar") } },
        dismissButton = { TextButton(onClick = onCancelar) { Text("Cancelar") } }
    )
}
```

```kotlin
                    val resultado = avisos.showSnackbar("Contador a cero", actionLabel = "Deshacer")
```

- a) ¿Qué diferencia hay entre un diálogo y un aviso? ¿Por qué valora pregunta con un diálogo antes de guardar, y la A25 avisa con un `Snackbar` después de poner a cero?
- b) ¿Qué pasa si, con el diálogo de valora abierto, se toca fuera de él o se pulsa «atrás»? ¿Qué parámetro lo decide?
- c) ¿En qué hueco del `Scaffold` va el `Snackbar`, y dónde va el `AlertDialog`? ¿Qué diferencia hay con un `Toast`, como el de `lanzar` en la A27?

**Respuesta.**

- a) El diálogo **interrumpe** y espera una respuesta; el aviso **informa** sin interrumpir. Guardar una valoración no se puede deshacer («Después ya no se puede cambiar»), y por eso valora pregunta antes. Poner a cero la cuenta sí se puede deshacer, y basta un aviso con **Deshacer** después (la A25 además pregunta antes).
- b) Es como pulsar **Cancelar**: el diálogo se cierra y no se guarda nada. Lo decide `onDismissRequest = onCancelar`, que avisa de que se ha tocado fuera o se ha pulsado «atrás».
- c) El `Snackbar` va en el hueco `snackbarHost` del `Scaffold`, con un `SnackbarHost(avisos)`. El `AlertDialog` va fuera del `Scaffold`, encima de todo. El `Toast` no va en ningún hueco ni tiene acción: lo muestra Android, con `Toast.makeText(…).show()`, y se va solo.

([UD2, apartado 9](apuntes.md#9-diálogos-avisos-y-menús); [A25, paso 4](actividades/A25-dialogos-y-material.md#paso-4--las-piezas-el-aviso-con-deshacer); [A27, paso 5](actividades/A27-intents.md#paso-5--intents-implícitos-web-teléfono-y-mapa); [semana 4](../proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema).)
