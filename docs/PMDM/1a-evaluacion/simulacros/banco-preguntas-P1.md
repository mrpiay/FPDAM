# PMDM · Repaso · banco de preguntas del P1

- Preguntas para practicar el **P1**: la UD1 y la UD2, con las miniapps `hola`, `estrellas`, `giro`, `formulario`, `navegacion` y `tableta`, y el proyecto 1 de `valora`.
- Son del mismo tipo que las del examen: **verdadero o falso** y **unir pares**. En las de verdadero o falso, lo que se marca es si la **Afirmación** es verdadera o falsa. En las de unir pares, cada elemento de la izquierda va con uno de la derecha, y la derecha tiene una opción de más, que no va con ninguno.
- El título de cada pregunta dice de qué miniapp o proyecto es, y el texto, de qué archivo. El código va sin los `import`.
- En el examen, cada acierto de verdadero o falso suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0; en unir pares, cada pareja bien unida vale 0,25. Tiene 25 preguntas como estas, dura 1 hora y 30 minutos, y con 20 puntos se obtiene un 10.
- Las respuestas, con su porqué, están en las [soluciones](banco-preguntas-P1-solucion.md).

---

### 1. `hola` · Las piezas de las dos apps

Une cada pieza de `hola-flutter` o de `hola-android` con lo que hace.

| | Pieza | | Qué hace |
|---|---|---|---|
| 1 | `runApp(const HolaApp())` | a | Dice cuál es la pantalla de inicio y el título de la lista de apps recientes |
| 2 | `MaterialApp(title: …, home: …)` | b | Arranca la app de Flutter con el widget que recibe |
| 3 | `setContent { … }` | c | Es el nombre que se ve debajo del icono |
| 4 | `android:label` | d | Dice qué dibuja la actividad de Android al crearse |
| | | e | Compila el proyecto con Gradle e instala la app |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

### 2. `hola` · Guardar con la app en marcha

`hola-flutter` está en marcha en el emulador, ejecutada con **Run** desde VS Code. En `lib/main.dart`:

```dart
body: Center(
  child: Text('Hola, Flutter'),
),
```

Se cambia `'Hola, Flutter'` por `'Hola, mundo'` y se guarda con **Ctrl + S**.

**Afirmación:** la app se cierra, se vuelve a instalar y se abre con el texto nuevo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 3. `hola` · Un punto y coma de menos

En `lib/main.dart` de `hola-flutter`, con la app en marcha, se borra el `;` del final de esta línea y se guarda:

```dart
runApp(const HolaApp());
```

La *Debug Console* dice:

```
lib/main.dart:5:25: Error: Expected ';' after this.
```

**Afirmación:** mientras no se corrija, el emulador sigue mostrando la última versión que compiló, **Hola, Flutter**.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 4. `hola` · Saludar a otro

En `MainActivity.kt` de `hola-android`:

```kotlin
// en onCreate
Greeting(
    name = "Android",
    modifier = Modifier.padding(innerPadding)
)

@Composable
fun Greeting(name: String, modifier: Modifier = Modifier) {
    Text(
        text = "Hola, $name",
        modifier = modifier
    )
}

@Preview(showBackground = true)
@Composable
fun GreetingPreview() {
    HolaandroidTheme {
        Greeting("Android")
    }
}
```

En la llamada de `onCreate`, se cambia `"Android"` por `"Kotlin"`.

**Afirmación:** al pulsar ▶, el emulador dice «Hola, Kotlin», y la vista previa de Android Studio también.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 5. `hola` · Las dos apps en el mismo móvil

Los dos proyectos se crearon así:

- `hola-flutter`: `flutter create --org dam --project-name hola_flutter --platforms android hola-flutter`
- `hola-android`: asistente **Empty Activity**, con el *Package name* `dam.hola`

**Afirmación:** las dos apps pueden estar instaladas a la vez en el emulador, porque sus identificadores son distintos: `dam.hola_flutter` y `dam.hola`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 6. `hola` · Un nombre que no existe

En `Greeting`, de `hola-android`, se cambia `Text(` por `Txt(` y se pulsa ▶. La ventana **Build** dice:

```
MainActivity.kt:35:5 Unresolved reference 'Txt'.
```

**Afirmación:** el mensaje dice que en la línea 35 hay un paréntesis sin cerrar.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 7. `estrellas` · Las estrellas llenas

En `lib/estrellas.dart` de `estrellas-flutter`:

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
          GestureDetector(
            onTap: () => onChanged(i),
            child: Text(
              i <= nota ? '★' : '☆',
              style: const TextStyle(fontSize: 40),
            ),
          ),
      ],
    );
  }
}
```

**Afirmación:** con `nota: 3`, salen tres `★` seguidas de dos `☆`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 8. `estrellas` · Quién guarda la nota

El mismo `Estrellas` de la pregunta anterior. Una pantalla lo usa así:

```dart
Estrellas(
  nota: 0,
  onChanged: (nueva) {},
)
```

**Afirmación:** al tocar la cuarta estrella, se llenan cuatro estrellas, porque `Estrellas` guarda la nota tocada.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 9. `estrellas` · El aviso sin redibujar

En `lib/main.dart` de `estrellas-flutter`, en el `State` de la pantalla:

```dart
int _nota = 0; // el estado: la nota elegida

@override
Widget build(BuildContext context) {
  debugPrint('pantalla: nota $_nota');
  // …
  Estrellas(
    nota: _nota,
    onChanged: (nueva) {
      debugPrint('toque: estrella $nueva');
      setState(() => _nota = nueva);
    },
  ),
  // …
}
```

Se cambia `setState(() => _nota = nueva);` por `_nota = nueva;`.

**Afirmación:** al tocar la cuarta estrella, la *Debug Console* escribe `toque: estrella 4`, pero la pantalla no cambia.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 10. `estrellas` · El orden de los mensajes

El mismo código de la pregunta anterior, con `setState`. La app está abierta con la nota en 0.

**Afirmación:** al tocar la cuarta estrella, la *Debug Console* escribe primero `pantalla: nota 4` y después `toque: estrella 4`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 11. `estrellas` · Lo mismo en las dos tecnologías

Une cada pieza de `estrellas-flutter` con la que hace lo mismo en `estrellas-android`.

| | Flutter | | Compose |
|---|---|---|---|
| 1 | `ValueChanged<int>` | a | `nota = nueva`, con `var nota by remember { mutableStateOf(0) }` |
| 2 | `GestureDetector(onTap: …)` | b | `Modifier.clickable { … }` |
| 3 | `setState(() => _nota = nueva)` | c | `(Int) -> Unit` |
| 4 | `debugPrint(…)` | d | `Log.d("estrellas", …)` |
| | | e | `@Preview` |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

### 12. `estrellas` · Girar con la nota puesta

En `MainActivity.kt` de `estrellas-android`:

```kotlin
@Composable
fun PantallaEstrellas(modifier: Modifier = Modifier) {
    var nota by remember { mutableStateOf(0) } // el estado: la nota elegida
    // …
}
```

**Afirmación:** con la nota en 4, al girar el móvil la nota sigue en 4.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 13. `estrellas` · *Hot reload* y *hot restart*

`estrellas-flutter` está en marcha con la nota en 4. En `lib/main.dart` se cambia el texto `'Nota: $_nota'` por `'Has elegido: $_nota'` y se guarda. Después se pulsa **Restart** (la flecha circular verde).

**Afirmación:** al guardar, sale «Has elegido: 4»; después del **Restart**, «Has elegido: 0».

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 14. `estrellas` · Tocar la misma estrella

En `Estrellas`, el aviso de cada estrella se cambia por este:

```dart
onTap: () => onChanged(i == nota ? 0 : i),
```

**Afirmación:** con la nota en 3, al tocar la tercera estrella, las cinco quedan vacías.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 15. `giro` · Lo que escribe Logcat al girar

En `MainActivity.kt` de `giro-android`, cada método del ciclo de vida escribe su nombre:

```kotlin
override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    Log.d("giro", "ciclo: onCreate")
    // …
}

override fun onStart() { super.onStart(); Log.d("giro", "ciclo: onStart") }
override fun onResume() { super.onResume(); Log.d("giro", "ciclo: onResume") }
override fun onPause() { super.onPause(); Log.d("giro", "ciclo: onPause") }
override fun onStop() { super.onStop(); Log.d("giro", "ciclo: onStop") }
override fun onDestroy() { super.onDestroy(); Log.d("giro", "ciclo: onDestroy") }
```

**Afirmación:** al girar el móvil, Logcat escribe `onPause`, `onStop` y `onDestroy`, y después `onCreate`, `onStart` y `onResume`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 16. `giro` · Cuántas veces se crea

En `GiroViewModel.kt`:

```kotlin
class GiroViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(GiroUiState())
    val uiState: StateFlow<GiroUiState> = _uiState.asStateFlow()

    init {
        Log.d("giro", "viewmodel: creado")
    }
    // …
}
```

Y la pantalla lo pide así: `fun PantallaGiro(modifier: Modifier = Modifier, viewModel: GiroViewModel = viewModel())`.

**Afirmación:** al girar el móvil, Logcat vuelve a escribir `viewmodel: creado`, porque la actividad se crea de nuevo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 17. `giro` · Quién cambia la nota

El mismo `GiroViewModel` de la pregunta anterior, con su función:

```kotlin
fun cambiarNota(nueva: Int) {
    _uiState.update { it.copy(nota = nueva) }
}
```

**Afirmación:** la pantalla puede cambiar la nota escribiendo directamente en `uiState`, porque es público.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 18. `giro` · Una copia del estado

En `GiroViewModel.kt`:

```kotlin
data class GiroUiState(val nota: Int = 0)

// en GiroViewModel
fun cambiarNota(nueva: Int) {
    _uiState.update { it.copy(nota = nueva) }
}
```

**Afirmación:** `it.copy(nota = nueva)` cambia la nota del objeto `GiroUiState` que ya había.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 19. `giro` · Sin dos valores del manifiesto

En el `AndroidManifest.xml` de `giro-flutter`, la actividad tiene esta línea, que pone `flutter create`:

```xml
android:configChanges="orientation|keyboardHidden|keyboard|screenSize|smallestScreenSize|locale|layoutDirection|fontScale|screenLayout|density|uiMode"
```

Se borran `orientation|` y `screenSize|`, se ejecuta otra vez con **Run** y se pone la nota en 4.

**Afirmación:** al girar, la nota vuelve a 0 y la *Debug Console* escribe otra vez `ciclo: initState`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 20. `giro` · Cerrar y volver a abrir

En `giro-android` la nota vive en `GiroViewModel`, que se pide con `viewModel()`.

**Afirmación:** con la nota en 4, si se cierra la app desde las recientes y se vuelve a abrir, la nota sigue en 4.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 21. `giro` · Cuándo se ejecuta cada uno

Une cada método de `giro-flutter` o de `giro-android` con cuándo se ejecuta.

| | Método | | Cuándo se ejecuta |
|---|---|---|---|
| 1 | `build`, en el `State` | a | Una sola vez, al crear el `State` |
| 2 | `dispose`, en el `State` | b | Cada vez que hay que dibujar la pantalla |
| 3 | `onResume`, en la actividad | c | Al quitar la pantalla, para liberar lo que se creó |
| 4 | `initState`, en el `State` | d | Cuando la actividad pasa a primer plano |
| | | e | Al pulsar una estrella, antes de avisar |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

### 22. `giro` · Pasar la función del ViewModel

En `MainActivity.kt` de `giro-android`:

```kotlin
@Composable
fun PantallaGiro(modifier: Modifier = Modifier, viewModel: GiroViewModel = viewModel()) {
    val uiState by viewModel.uiState.collectAsState()
    // …
    Estrellas(nota = uiState.nota, onChanged = viewModel::cambiarNota)
    // …
}
```

- `cambiarNota` es `fun cambiarNota(nueva: Int)`, de `GiroViewModel`.

**Afirmación:** `viewModel::cambiarNota` pasa la función sin llamarla: `Estrellas` la llama con el número de la estrella que se toca.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 23. `formulario` · Un comentario de espacios

En `lib/comentario.dart` de `formulario-flutter`:

```dart
// Devuelve el error del comentario, o null si es correcto
String? validarComentario(String? texto) {
  final limpio = (texto ?? '').trim();
  if (limpio.isEmpty) {
    return 'Escribe un comentario';
  }
  if (RegExp(r'\S+@\S+\.\S+').hasMatch(limpio)) {
    return 'Sin correos: la valoración es anónima';
  }
  if (RegExp(r'(\d\s?){9}').hasMatch(limpio)) {
    return 'Sin teléfonos: la valoración es anónima';
  }
  return null;
}
```

**Afirmación:** con un comentario de solo tres espacios, la función devuelve `null` y el comentario se acepta.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 24. `formulario` · Un número con espacios

La misma `validarComentario` de la pregunta anterior.

**Afirmación:** con el comentario `Llámame al 600 123 456`, la función devuelve `Sin teléfonos: la valoración es anónima`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 25. `formulario` · Cuándo sale el error

En `lib/main.dart` de `formulario-flutter`:

```dart
void _enviar() {
  debugPrint('enviar: ${_controller.text}');
  final correcto = _formKey.currentState!.validate();
  // …
}

// en build
Form(
  key: _formKey,
  child: Column(
    children: [
      CampoComentario(controller: _controller),
      FilledButton(onPressed: _enviar, child: const Text('Enviar')),
      Text('Enviado: $_enviado'),
    ],
  ),
),
```

**Afirmación:** al escribir un correo en el campo, el error en rojo sale en cuanto se escribe la arroba.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 26. `formulario` · Un comentario rechazado

En `lib/main.dart` de `formulario-flutter`:

```dart
void _enviar() {
  debugPrint('enviar: ${_controller.text}');
  final correcto = _formKey.currentState!.validate();
  debugPrint('validación: ${validarComentario(_controller.text) ?? 'correcto'}');
  if (correcto) {
    setState(() => _enviado = _controller.text);
    _controller.clear();
  }
}
```

- `_controller` es el `TextEditingController` del campo.

**Afirmación:** con un correo en el comentario, al pulsar **Enviar** el campo se vacía igualmente.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 27. `formulario` · Un campo que no guarda el texto

En `Comentario.kt` de `formulario-android`:

```kotlin
@Composable
fun CampoComentario(
    texto: String,
    error: String?,
    onTextoChange: (String) -> Unit,
    modifier: Modifier = Modifier
) {
    OutlinedTextField(
        value = texto,
        onValueChange = { nuevo -> if (nuevo.length <= 280) onTextoChange(nuevo) },
        // …
    )
}
```

La pantalla lo usa así, con `var texto by rememberSaveable { mutableStateOf("") }`:

```kotlin
CampoComentario(texto = texto, error = error, onTextoChange = { texto = it })
```

Se cambia `onTextoChange = { texto = it }` por `onTextoChange = { }`.

**Afirmación:** al escribir en el campo, no aparece ninguna letra.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 28. `formulario` · El límite de caracteres

El mismo `CampoComentario` de la pregunta anterior, con su aviso original:

```kotlin
onValueChange = { nuevo -> if (nuevo.length <= 280) onTextoChange(nuevo) },
```

**Afirmación:** con 280 caracteres escritos, al pulsar una tecla más, el campo muestra los 281 y el error en rojo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 29. `formulario` · Liberar el controlador

En `lib/main.dart` de `formulario-flutter`, en el `State` de la pantalla:

```dart
final _controller = TextEditingController(); // el texto escrito

// Al quitar la pantalla, se libera el controlador
@override
void dispose() {
  _controller.dispose();
  super.dispose();
}
```

**Afirmación:** `_controller.dispose()` se ejecuta cada vez que se pulsa **Enviar**.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 30. `formulario` · Las piezas del formulario

Une cada pieza de `formulario-flutter` o de `formulario-android` con lo que hace.

| | Pieza | | Qué hace |
|---|---|---|---|
| 1 | `TextFormField` | a | Guarda el texto escrito, para poder leerlo y vaciarlo |
| 2 | `GlobalKey<FormState>` | b | Un campo de Flutter que pinta debajo el error que devuelve su `validator` |
| 3 | `TextEditingController` | c | Da acceso al `Form` para validar todos sus campos a la vez |
| 4 | `supportingText` | d | El texto de debajo del campo en Compose: el error o el contador |
| | | e | Comprueba si el texto es un correo |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

### 31. `formulario` · Una comprobación más

En `Comentario.kt` de `formulario-android`, se añade una comprobación a `validarComentario`. Queda así:

```kotlin
fun validarComentario(texto: String): String? {
    val limpio = texto.trim()
    return when {
        limpio.length < 10 -> "Escribe al menos 10 caracteres"
        limpio.isEmpty() -> "Escribe un comentario"
        Regex("""\S+@\S+\.\S+""").containsMatchIn(limpio) -> "Sin correos: la valoración es anónima"
        Regex("""(\d\s?){9}""").containsMatchIn(limpio) -> "Sin teléfonos: la valoración es anónima"
        else -> null
    }
}
```

**Afirmación:** con el campo vacío, al pulsar **Enviar** sale `Escribe al menos 10 caracteres`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 32. `navegacion` · Atrás desde la primera pantalla

`navegacion-flutter` empieza en la lista de módulos. Se toca **SI**, se abre su detalle, y se pulsa el botón «atrás» del móvil dos veces.

**Afirmación:** con la segunda pulsación, la app vuelve a abrir el detalle de SI.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 33. `navegacion` · Quién abre el detalle

En `navegacion-flutter`:

```dart
// lib/lista_modulos.dart
class ListaModulos extends StatelessWidget {
  const ListaModulos({super.key, required this.onElegido});

  final ValueChanged<String> onElegido;

  @override
  Widget build(BuildContext context) {
    return ListView(
      children: [
        for (final modulo in modulos)
          ListTile(
            title: Text(modulo),
            onTap: () => onElegido(modulo),
          ),
      ],
    );
  }
}

// lib/main.dart, en PantallaLista
body: ListaModulos(
  onElegido: (modulo) {
    debugPrint('lista: toque en $modulo');
    Navigator.push(
      context,
      MaterialPageRoute(builder: (context) => PantallaDetalle(modulo: modulo)),
    );
  },
),
```

**Afirmación:** al tocar **SI**, `ListaModulos` llama a `Navigator.push`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 34. `navegacion` · Cómo llega el módulo

El mismo `PantallaLista` de la pregunta anterior, y la pantalla del detalle:

```dart
class PantallaDetalle extends StatelessWidget {
  const PantallaDetalle({super.key, required this.modulo});

  final String modulo;
  // …
}
```

**Afirmación:** el módulo elegido llega al detalle en el constructor de `PantallaDetalle`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 35. `navegacion` · Un módulo más

En `MainActivity.kt` de `navegacion-android`:

```kotlin
NavHost(navController = navController, startDestination = "lista") {
    composable("lista") {
        PantallaLista(onElegido = { modulo ->
            navController.navigate("detalle/$modulo")
        })
    }
    composable("detalle/{modulo}") { entrada ->
        val modulo = entrada.arguments?.getString("modulo") ?: ""
        PantallaDetalle(modulo = modulo, onVolver = { navController.popBackStack() })
    }
}
```

Y en `ListaModulos.kt`, `val modulos = listOf("PROG", "SI", "DI", "PMDM")`. Se añade `"IPE"` a la lista.

**Afirmación:** para que el detalle de IPE se abra, hay que añadir al `NavHost` un `composable("detalle/IPE")`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 36. `navegacion` · La flecha de volver

En `navegacion-flutter`, el detalle es `Scaffold(appBar: AppBar(title: Text(modulo)), …)`. En `navegacion-android`:

```kotlin
TopAppBar(
    title = { Text(modulo) },
    navigationIcon = {
        IconButton(onClick = onVolver) {
            Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
        }
    }
)
```

**Afirmación:** en Flutter, la flecha de volver la pone sola el `AppBar`; en Compose, la pone el código, con `navigationIcon`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 37. `navegacion` · Las piezas de la navegación

Une cada pieza de `navegacion-flutter` o de `navegacion-android` con lo que hace.

| | Pieza | | Qué hace |
|---|---|---|---|
| 1 | `Navigator.push` | a | Crea el controlador que guarda la pila de pantallas en Compose |
| 2 | `navController.popBackStack()` | b | Reúne las pantallas de Compose, cada una con su ruta |
| 3 | `NavHost` | c | Pone una pantalla encima de la pila |
| 4 | `rememberNavController()` | d | Quita la pantalla de encima, y se ve la de debajo |
| | | e | Hace que la lista se desplace si no cabe |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

### 38. `navegacion` · Una fila nueva

En `lib/lista_modulos.dart` de `navegacion-flutter`:

```dart
const modulos = ['PROG', 'SI', 'DI', 'PMDM'];
```

`ListaModulos` crea una fila por cada elemento de `modulos`, y cada fila avisa con su nombre.

**Afirmación:** para que salga IPE en la lista y se abra su detalle al tocarlo, basta con añadir `'IPE'` a `modulos`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 39. `tableta` · El móvil girado

En `lib/main.dart` de `tableta-flutter`:

```dart
// Tableta: el lado más corto de la pantalla mide al menos 600 puntos
final tableta = MediaQuery.sizeOf(context).shortestSide >= 600;
const cajas = [
  Expanded(child: Card(child: Center(child: Text('Lista')))),
  Expanded(child: Card(child: Center(child: Text('Detalle')))),
];
return Scaffold(
  appBar: AppBar(title: Text(tableta ? 'Tableta: en fila' : 'Móvil: en columna')),
  body: tableta ? const Row(children: cajas) : const Column(children: cajas),
);
```

- El Pixel 9 mide 412 × 915 puntos.

**Afirmación:** al girar el Pixel 9 a horizontal, el ancho pasa de 600, y la app muestra `Tableta: en fila`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 40. `tableta` · En la tableta

El mismo código de la pregunta anterior.

- La Pixel Tablet mide 1280 × 800 puntos.

**Afirmación:** en la Pixel Tablet, las cajas **Lista** y **Detalle** salen una al lado de la otra.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 41. `tableta` · Dos partes y una

En `MainActivity.kt` de `tableta-android`, en la tableta:

```kotlin
Row(modifier = Modifier.padding(innerPadding)) {
    Caja("Lista", Modifier.weight(1f))
    Caja("Detalle", Modifier.weight(2f))
}
```

**Afirmación:** **Detalle** ocupa dos terceras partes del ancho, y **Lista**, una.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 42. `tableta` · Dónde se escribe el peso

En `MainActivity.kt` de `tableta-android`:

```kotlin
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

Y se usa así: `Caja("Lista", Modifier.weight(1f))`, dentro de un `Row` o de un `Column`.

**Afirmación:** `Caja` podría escribir `Modifier.weight(1f)` dentro de su propia función, en lugar de recibirlo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 43. `valora` (proyecto 1) · Las piezas de `valora-flutter`

Une cada pieza de `valora-flutter` con lo que hace.

| | Pieza | | Qué hace |
|---|---|---|---|
| 1 | `Resumen` | a | Guarda todas las valoraciones enviadas, en una lista privada |
| 2 | `PantallaValora` | b | Muestra cuántas valoraciones tiene un módulo y la media de cada nota |
| 3 | `Valoraciones` | c | Las tres filas de estrellas, el comentario y **Enviar** de un módulo |
| 4 | `DetalleValora` | d | La primera pantalla: la lista de módulos, y crea un solo `Valoraciones` |
| | | e | La flecha de volver de la barra de arriba |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

### 44. `valora` (proyecto 1) · Enviar sin las tres notas

En `lib/detalle_valora.dart` de `valora-flutter`, en el `State` de `DetalleValora`:

```dart
int _docente = 0;
int _materiales = 0;
int _clases = 0;

// en build
final completo = _docente > 0 && _materiales > 0 && _clases > 0;
// …
FilledButton(
  onPressed: completo ? _enviar : null,
  child: const Text('Enviar'),
),
```

Se eligen las notas de Docente y Materiales, y la de Clases no.

**Afirmación:** al pulsar **Enviar**, sale el error del comentario debajo del campo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 45. `valora` (proyecto 1) · La media de unas notas

En `lib/valoracion.dart` de `valora-flutter`:

```dart
// La media de unas notas, con un decimal; «—» si no hay ninguna
String media(Iterable<int> notas) {
  if (notas.isEmpty) {
    return '—';
  }
  final suma = notas.reduce((a, b) => a + b);
  return (suma / notas.length).toStringAsFixed(1);
}
```

**Afirmación:** `media([4, 5])` devuelve `'4.5'`, y `media([])`, `'—'`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 46. `valora` (proyecto 1) · Volver a entrar en un módulo

En `lib/main.dart` de `valora-flutter`:

```dart
class _PantallaValoraState extends State<PantallaValora> {
  final _valoraciones = Valoraciones(); // todas las valoraciones: se crea una sola vez

  @override
  Widget build(BuildContext context) {
    // … al tocar un módulo:
    Navigator.push(
      context,
      MaterialPageRoute(
        builder: (context) => PantallaDetalle(modulo: elegido, valoraciones: _valoraciones),
      ),
    );
    // …
  }
}
```

Se envía una valoración de SI, se vuelve a la lista y se entra otra vez en SI.

**Afirmación:** el resumen de SI sigue diciendo `Valoraciones: 1`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 47. `valora` (proyecto 1) · Quién guarda la valoración en Android

En `DetalleValora.kt` de `valora-android`:

```kotlin
@Composable
fun DetalleValora(
    modulo: String,
    valoraciones: List<Valoracion>,
    onEnviar: (Valoracion) -> Unit,
    modifier: Modifier = Modifier
) {
    // … al pulsar Enviar, si no hay error:
    onEnviar(Valoracion(modulo, docente, materiales, clases, texto))
    // …
}
```

**Afirmación:** al enviar, `DetalleValora` añade la valoración a la lista que recibe en `valoraciones`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 48. `valora` (proyecto 1) · Girar con el formulario a medias

En `DetalleValora.kt` de `valora-android`:

```kotlin
var docente by rememberSaveable { mutableStateOf(0) }
var materiales by rememberSaveable { mutableStateOf(0) }
var clases by rememberSaveable { mutableStateOf(0) }
var texto by rememberSaveable { mutableStateOf("") }
var error by rememberSaveable { mutableStateOf<String?>(null) }
```

En el detalle de DI, se eligen dos notas y se escribe `A medias` en el comentario.

**Afirmación:** al girar el móvil, se pierden las estrellas, pero el comentario se conserva.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 49. `valora` (proyecto 1) · Añadir a la lista

En `ValoraViewModel.kt` de `valora-android`:

```kotlin
data class ValoraUiState(
    val valoraciones: List<Valoracion> = emptyList()
) {
    fun de(modulo: String): List<Valoracion> = valoraciones.filter { it.modulo == modulo }
}

class ValoraViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(ValoraUiState())
    val uiState: StateFlow<ValoraUiState> = _uiState.asStateFlow()

    fun enviar(valoracion: Valoracion) {
        _uiState.update { it.copy(valoraciones = it.valoraciones + valoracion) }
    }
}
```

**Afirmación:** `it.valoraciones + valoracion` crea una lista nueva con la valoración al final, y la lista anterior no cambia.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 50. `valora` (proyecto 1) · Las valoraciones de un módulo

El mismo `ValoraUiState` de la pregunta anterior. En `MainActivity.kt`:

```kotlin
composable("detalle/{modulo}") { entrada ->
    val modulo = entrada.arguments?.getString("modulo") ?: ""
    PantallaDetalle(
        modulo = modulo,
        valoraciones = uiState.de(modulo),
        onEnviar = viewModel::enviar,
        onVolver = { navController.popBackStack() }
    )
}
```

Hay tres valoraciones de SI y una de DI.

**Afirmación:** en el detalle de DI, `valoraciones` trae solo la de DI, y el resumen dice `Valoraciones: 1`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### 51. `valora` (proyecto 1) · La media en Kotlin

En `Valoracion.kt` de `valora-android`:

```kotlin
// La media de unas notas, con un decimal; «—» si no hay ninguna
fun media(notas: List<Int>): String =
    if (notas.isEmpty()) "—" else String.format(Locale.ROOT, "%.1f", notas.average())
```

**Afirmación:** con las notas 4, 4 y 5, `media` devuelve `"4.3"`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
