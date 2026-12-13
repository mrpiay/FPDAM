# PMDM · UD2 · Aplicaciones móviles e interfaces de usuario

Lo mínimo que hace falta para las actividades de la unidad, en Kotlin y Compose: cómo se describe una pantalla, cómo se divide en componentes y qué pasa, en orden, cuando la persona toca algo ([`estrellas`](actividades/A21-estrellas.md), apartados 1 a 3); qué pasa al girar y dónde se guarda el estado ([`giro`](actividades/A22-giro.md), 4 y 5); cómo se valida un campo ([`formulario`](actividades/A23-formulario.md), 6); cómo se pasa de una pantalla a otra ([`navegacion`](actividades/A24-navegacion.md), 7); cómo se adapta la interfaz a una tableta ([`tableta`](actividades/A26-tableta.md), 8); cómo se pregunta, se avisa y se da aspecto a la app con Material 3 ([`dialogos-y-material`](actividades/A25-dialogos-y-material.md), 9 y 10); cómo se abren otras pantallas y otras apps con intents ([`intents`](actividades/A27-intents.md), 11), y la misma idea con otra tecnología y otro lenguaje, para la A28 (12).

---

## 1. La interfaz declarativa

*Para la actividad: [A21 · `estrellas`](actividades/A21-estrellas.md).*

**En una frase:** la pantalla no se modifica a mano: se **describe** a partir de los datos, y cuando los datos cambian se vuelve a describir.

- En Compose, la pantalla es lo que dibuja una función **`@Composable`**.
- Se escribe como una función de los datos: «con la nota 3, tres estrellas llenas y el texto `Nota: 3`».
- Para que cambie la pantalla, no se busca el texto para cambiarlo: se cambia **el dato**, y Compose vuelve a ejecutar esa función y dibuja el resultado nuevo.

```
datos (nota = 3) ──► @Composable ──► pantalla: ★★★☆☆  Nota: 3
```

---

## 2. Componentes: reciben datos y avisan

*Para la actividad: [A21 · `estrellas`](actividades/A21-estrellas.md), y todas las siguientes, que dividen la pantalla en piezas con nombre.*

**En una frase:** un componente es un trozo de pantalla reutilizable que **recibe** lo que tiene que mostrar y **avisa** de lo que pasa, sin decidir él qué hacer.

- En Compose, un componente es una función `@Composable` con sus datos como parámetros.
- Para **avisar** de un evento, el componente recibe una **función** y la llama cuando pasa algo. Por convenio se llama `onChanged` (algo ha cambiado) u `onClick`: `onChanged: (Int) -> Unit` es una función que recibe un `Int` y no devuelve nada.
- Así, el componente no sabe quién lo usa ni qué hará con el aviso: se puede usar en cualquier pantalla.
- **El estado baja y los eventos suben:** la pantalla le pasa el dato al componente (baja) y el componente le avisa con `onChanged` (sube). Quien guarda el dato es la pantalla.
- Para que algo responda al toque, se le pone **`Modifier.clickable { … }`**.

| | Compose |
|---|---|
| Un componente | `@Composable fun Estrellas(…)`, en su propio archivo |
| Sus datos | Parámetros de la función: `nota: Int` |
| Avisar de un evento | Un parámetro función: `onChanged: (Int) -> Unit` |
| Responder al toque | `Modifier.clickable { onChanged(i) }` |
| Elementos en fila / en columna | `Row` / `Column` |

---

## 3. El estado y el redibujado

*Para la actividad: [A21 · `estrellas`](actividades/A21-estrellas.md), paso 4.*

**En una frase:** el **estado** es un dato que cambia mientras se usa la app; al cambiarlo de la forma correcta, la pantalla se vuelve a dibujar sola.

- En Compose, el estado es un valor observado: `var nota by remember { mutableStateOf(0) }`.
  - **`mutableStateOf(0)`** crea un valor que Compose vigila: cuando se le asigna otro, Compose vuelve a ejecutar las funciones que lo leen. Eso es la **recomposición**.
  - **`remember`** conserva el valor entre recomposiciones: sin él, cada vez que se vuelve a ejecutar la función, la nota volvería a 0.
  - **`by`** permite leer y asignar `nota` como una variable normal (`nota = nueva`).
- **Solo se vuelve a dibujar lo que depende del dato**, y lo hace Compose, no el código.
- Al **girar el móvil**, Android destruye la actividad y la crea otra vez: lo guardado con `remember` se pierde. **`rememberSaveable`** lo conserva (apartado 4).

| | Compose |
|---|---|
| Dónde vive el estado | En la función, con `remember` |
| Declararlo | `var nota by remember { mutableStateOf(0) }` |
| Cambiarlo | `nota = nueva` |
| Qué se vuelve a ejecutar | Las funciones que leen `nota` (recomposición) |
| Al girar el móvil | Se pierde (con `rememberSaveable`, se conserva) |

**El flujo, en la pantalla.** Cada toque pasa por los mismos pasos, siempre en el mismo orden, y el resultado se ve en el emulador:

1. **Se toca la cuarta estrella.** El componente no cambia nada: llama a `onChanged(4)`, para avisar.
2. **La pantalla cambia su estado:** recibe el aviso y asigna `nota = 4`.
3. **Compose vuelve a dibujar** lo que lee `nota`: cuatro estrellas llenas y `Nota: 4`.

```
toque en la 4ª estrella ──► onChanged(4) ──► la pantalla guarda nota = 4 ──► se vuelve a dibujar ──► ★★★★☆  Nota: 4
```

Si la pantalla no cambia al tocar, el flujo se ha cortado en uno de los tres pasos: el componente no avisa, la pantalla no guarda el valor o lo guarda en algo que no es un estado.

---

## 4. El ciclo de vida y el giro de pantalla

*Para la actividad: [A22 · `giro`](actividades/A22-giro.md).*

**En una frase:** el sistema crea, pausa, para y destruye las pantallas según lo que pasa en el móvil, y al girarlo Android destruye la actividad y crea otra.

- En **Android**, una **actividad** pasa por estos métodos, en este orden: **`onCreate`** (se crea) → `onStart` (se ve) → **`onResume`** (está en primer plano y responde) … `onPause` (deja de estar en primer plano) → `onStop` (deja de verse) → **`onDestroy`** (se destruye). Al ir a la pantalla de inicio se llega a `onStop`; al volver, `onStart` y `onResume`.
- **Al girar el móvil**, la configuración cambia (el tamaño y la orientación) y Android **destruye la actividad y crea otra**: `onPause`, `onStop`, `onDestroy`, y otra vez `onCreate`, `onStart`, `onResume`. Lo guardado en la actividad o con `remember` se pierde.
- `onCreate` se ejecuta **una vez por actividad**: si se cuenta cuántas veces se ejecuta, el número sube con cada giro.

| | La actividad |
|---|---|
| Al abrir la app | `onCreate`, `onStart`, `onResume` |
| Al ir a la pantalla de inicio | `onPause`, `onStop` |
| Al volver | `onStart`, `onResume` |
| Al girar | Se destruye (`onPause`, `onStop`, `onDestroy`) y se crea otra (`onCreate`, `onStart`, `onResume`) |
| Para no perder el estado al girar | `rememberSaveable` o un ViewModel (apartado 5) |

---

## 5. El ViewModel: el estado fuera de la actividad

*Para la actividad: [A22 · `giro`](actividades/A22-giro.md), pasos 3 y 4.*

**En una frase:** un ViewModel guarda el estado de una pantalla y su lógica fuera de la actividad, y Android lo conserva cuando la actividad se vuelve a crear.

- **`ViewModel`** es una clase de la biblioteca *lifecycle* de Android. Desde un composable se pide con **`viewModel()`**: la primera vez lo crea; si la actividad se vuelve a crear (al girar), devuelve **el mismo**.
- El **estado de la interfaz** (*UI State*; UI, *User Interface*) se agrupa en una `data class`: todo lo que la pantalla necesita para dibujarse.
- El ViewModel lo guarda en un **`MutableStateFlow`** privado (`_uiState`) y lo ofrece como **`StateFlow`** público (`uiState`), de solo lectura. Solo el ViewModel lo cambia: `_uiState.update { it.copy(nota = nueva) }`.
- La pantalla lo lee con **`collectAsState()`**: cada vez que el `StateFlow` cambia, Compose vuelve a dibujar lo que lo lee.
- **Flujo unidireccional de datos:** el estado **baja** del ViewModel a la pantalla, y los eventos **suben** de la pantalla al ViewModel, que es quien cambia el estado (`onChanged = viewModel::cambiarNota`).
- El ViewModel **no** sobrevive a que se cierre la app: para eso hay que guardar los datos en el móvil (UD3).

| | `remember` | `rememberSaveable` | ViewModel |
|---|---|---|---|
| ¿Sobrevive al redibujado? | Sí | Sí | Sí |
| ¿Sobrevive al giro? | No | Sí | Sí |
| Qué guarda | Cualquier cosa | Datos sencillos: números, textos… | Cualquier cosa: listas de objetos… |
| Para qué | El estado de un componente | Lo que escribe o elige la persona en una pantalla | El estado de la app y su lógica, compartido entre pantallas |

---

## 6. Formularios: validar al enviar

*Para la actividad: [A23 · `formulario`](actividades/A23-formulario.md).*

**En una frase:** validar es comprobar lo que se ha escrito antes de aceptarlo; al enviar, cada campo con un error lo muestra junto a él.

- La comprobación va en una **función** que recibe el texto y devuelve el **mensaje de error**, o `null` si es correcto (`String?`). Así se puede usar en cualquier pantalla y probar sola.
- Las **expresiones regulares** describen la forma de un texto: `\S+@\S+\.\S+` (algo, arroba, algo, punto, algo) parece un correo; `(\d\s?){9}` (nueve cifras, con un espacio entre ellas como mucho) parece un teléfono. `Regex("""…""").containsMatchIn(texto)` dice si esa forma aparece en el texto; con tres comillas, la `\` se escribe tal cual.
- El error se muestra **junto al campo**, con un mensaje que dice qué falla, y el texto se queda para corregirlo.
- `OutlinedTextField` no guarda nada: muestra `value` y avisa con `onValueChange`. La pantalla guarda el texto y el error en su estado, con `rememberSaveable` para que sigan al girar; `isError` pone el campo en rojo y `supportingText` muestra el mensaje debajo.

| | Compose |
|---|---|
| El campo | `OutlinedTextField` |
| El texto | Un estado: `var texto by rememberSaveable { mutableStateOf("") }` |
| El error | Otro estado, que puede ser `null`: `mutableStateOf<String?>(null)` |
| Validar al enviar | `error = validarComentario(texto)` |
| Mostrar el error | `isError` y `supportingText` |

---

## 7. Navegación entre pantallas

*Para la actividad: [A24 · `navegacion`](actividades/A24-navegacion.md).*

**En una frase:** las pantallas se guardan en una pila: abrir una la pone encima, y volver la quita.

- La pantalla que se ve es la de **encima de la pila**. Las de debajo siguen ahí, tal como estaban.
- En Compose, la navegación está en la biblioteca **Navigation Compose**. Un **`NavHost`** reúne los destinos, cada uno con una **ruta** (`"lista"`, `"detalle/{modulo}"`); el **`NavController`** (`rememberNavController()`) guarda la pila: `navigate("detalle/SI")` pone encima, `popBackStack()` quita.
- El dato que necesita la pantalla nueva se pasa en la ruta, como argumento entre llaves: `"detalle/{modulo}"`, y el destino lo lee con `entrada.arguments?.getString("modulo")`.
- El botón **«atrás»** del móvil quita la pantalla de encima sin programarlo. En la primera pantalla, cierra la app.
- La **lista** no sabe nada de la navegación: avisa de lo que se toca (`onElegido`), y es la pantalla quien decide abrir otra. Se dibuja con `LazyColumn` y un `ListItem` por elemento.

| | Compose |
|---|---|
| Quién guarda la pila | `NavController`, con `rememberNavController()` |
| Los destinos | `NavHost`, con un `composable("ruta") { … }` por pantalla |
| Abrir | `navController.navigate("detalle/SI")` |
| Volver | `navController.popBackStack()` |
| Pasar un dato | En la ruta |

---

## 8. Pantallas de distintos tamaños

*Para la actividad: [A26 · `tableta`](actividades/A26-tableta.md).*

**En una frase:** la app mide la pantalla cada vez que se dibuja y, según su tamaño, coloca las mismas piezas de una forma u otra.

- Los tamaños se miden en **`dp`**: miden igual a la vista en pantallas de distinta densidad. Un Pixel 9 mide 412 × 915; una Pixel Tablet, 1280 × 800.
- Con el **lado más corto** de la pantalla se distingue un móvil de una tableta, gire como gire: desde **600**, tableta. En Compose, `LocalConfiguration.current.smallestScreenWidthDp`. Es la misma medida que usan las carpetas de recursos `sw600dp` de Android.
- Las mismas piezas se colocan una debajo de otra con **`Column`** y una al lado de otra con **`Row`**. **`Modifier.weight(1f)`** reparte el espacio en partes iguales.
- **Lista y detalle** es el uso habitual. En el móvil van en dos pantallas, con navegación (apartado 7). En la tableta caben juntos: la lista a un lado y, al otro, el detalle del elemento elegido, que pasa a ser un estado de la pantalla; tocar un elemento no abre otra pantalla, cambia ese estado y se vuelve a dibujar el detalle.
- Se prueba en **varios emuladores**, uno por tamaño: el móvil y la tableta, en vertical y en horizontal.

---

## 9. Diálogos, avisos y menús

*Para la actividad: [A25 · Diálogos y Material](actividades/A25-dialogos-y-material.md), pasos 2 a 4.*

**En una frase:** Material 3 trae piezas hechas para preguntar, avisar y ofrecer acciones, y cada una tiene su sitio en el armazón de la pantalla.

- **`Scaffold`** es el armazón de una pantalla de Material, con un hueco con nombre para cada pieza: `topBar` (la barra de arriba), `floatingActionButton` (el botón flotante), `snackbarHost` (donde salen los avisos) y el contenido, que recibe `innerPadding` para no quedar debajo de las barras.
- **`FloatingActionButton`** (FAB, *Floating Action Button*) es el botón redondo de abajo a la derecha, para la acción principal de la pantalla. Lleva un `Icon`, y su `contentDescription` es lo que leen los lectores de pantalla. Los iconos de Material (`Icons.Filled.Add`, `Icons.Filled.MoreVert`…) están en la biblioteca *material-icons-core*.
- **Un menú de opciones** va en la barra de arriba, en `actions` de `TopAppBar`: un `IconButton` con los tres puntos y un **`DropdownMenu`**, con un `DropdownMenuItem` por opción. El menú se ve mientras su `expanded` sea `true`; `onDismissRequest` avisa de que se ha tocado fuera.
- **`AlertDialog`** es un diálogo: una ventana encima de la pantalla que pide una decisión, con un título (`title`), un texto (`text`) y dos botones (`confirmButton` y `dismissButton`). `onDismissRequest` avisa de que se ha tocado fuera o se ha pulsado «atrás».
- **En Compose, abrir y cerrar es cambiar un estado.** El menú y el diálogo se ven mientras un `Boolean` sea `true` (`if (preguntando) { AlertDialog(…) }`); para cerrarlos, se pone a `false`. Si ese estado está en `rememberSaveable`, el diálogo sigue abierto al girar.
- **`Snackbar`** es un aviso breve que sale abajo y se va solo, con una acción opcional, como **Deshacer**. Lo muestra un **`SnackbarHostState`**: `showSnackbar("…", actionLabel = "Deshacer")` espera a que el aviso se vaya y devuelve `SnackbarResult.ActionPerformed` si se ha pulsado la acción. Como espera, es una función `suspend`, y se llama dentro de `ambito.launch { … }`, con un ámbito de `rememberCoroutineScope()` (lo que tarda se ve en la UD3).
- **`Toast`** es el aviso más sencillo de Android: un texto que sale un momento abajo, sin acción y sin `Scaffold`: `Toast.makeText(context, "…", Toast.LENGTH_SHORT).show()`.
- **Diálogo o aviso:** el diálogo **interrumpe** y espera una respuesta; el aviso **informa** sin interrumpir. Antes de algo que no se puede deshacer, se pregunta con un diálogo; después de algo que se puede deshacer, basta un aviso con **Deshacer**.

| Pieza | Para qué | Dónde va |
|---|---|---|
| `TopAppBar` | El título y las acciones de la pantalla | `topBar` del `Scaffold` |
| `DropdownMenu` | Un menú de opciones | En `actions` de `TopAppBar` |
| `FloatingActionButton` | La acción principal | `floatingActionButton` del `Scaffold` |
| `Snackbar` | Un aviso breve, con una acción | `snackbarHost` del `Scaffold` |
| `AlertDialog` | Una pregunta que hay que contestar | Fuera del `Scaffold`: encima de todo |
| `Toast` | Un aviso breve, sin acción | No va en la pantalla: lo muestra Android |

---

## 10. El tema de Material 3

*Para la actividad: [A25 · Diálogos y Material](actividades/A25-dialogos-y-material.md), paso 5.*

**En una frase:** el tema reúne los colores y los estilos de texto de la app en un solo sitio; las piezas se los piden al tema en lugar de escribirlos.

- El asistente crea la carpeta `ui.theme` con tres archivos: `Color.kt` (los colores), `Type.kt` (los estilos de texto) y `Theme.kt`, con la función `…Theme` que los junta en un **`MaterialTheme`**. `MainActivity` envuelve la pantalla en esa función.
- **Los colores** van en un esquema, `ColorScheme`, con nombres **por función**, no por color: `primary` (el color principal), `onPrimary` (lo que va encima de `primary`), `primaryContainer` (el fondo de las piezas destacadas, como el botón flotante), `surface` (el fondo de las superficies), `error`… Hay un esquema claro (`lightColorScheme`) y uno oscuro (`darkColorScheme`), y `Theme.kt` elige según el modo del móvil (`isSystemInDarkTheme()`).
- **El color dinámico:** desde Android 12, con `dynamicColor = true`, el tema toma los colores del fondo de pantalla del móvil y no usa los del esquema. Para ver los colores propios, `dynamicColor = false`.
- Un color se escribe `Color(0xFF2E6B30)`: `FF` es la opacidad, y `2E6B30`, el color en hexadecimal, como en una web.
- **Los estilos de texto** van en `Typography`, también con nombres por función: `displayLarge` (lo más grande), `titleLarge` (títulos), `bodyLarge` (el texto normal), `labelSmall` (etiquetas)… Cada uno es un `TextStyle`, con la familia de letra (`fontFamily`), el grosor (`fontWeight`) y el tamaño (`fontSize`).
- Una pieza los pide así: `MaterialTheme.colorScheme.primary` y `MaterialTheme.typography.displayLarge`. Los componentes de Material 3 (`Button`, `TopAppBar`, `FloatingActionButton`…) ya los usan. Si se cambia el tema, cambian todas las pantallas, sin tocarlas.

| Archivo | Qué tiene | Se usa con |
|---|---|---|
| `Color.kt` | Los colores, como constantes: `val Verde40 = Color(0xFF2E6B30)` | En los esquemas de `Theme.kt` |
| `Theme.kt` | Los esquemas claro y oscuro, y la función del tema | `MaterialTheme.colorScheme.primary` |
| `Type.kt` | Los estilos de texto, en `Typography` | `MaterialTheme.typography.displayLarge` |

---

## 11. Intents: abrir otra pantalla y otras apps

*Para la actividad: [A27 · Intents](actividades/A27-intents.md).*

**En una frase:** un intent es un mensaje con el que se pide a Android que abra algo: una actividad concreta de la app, o cualquier app que sepa hacer una acción.

- Una app puede tener **varias actividades**, y cada una tiene que estar declarada en el manifiesto (`<activity android:name=".SegundaActivity" … />`). Android Studio la declara solo al crearla con *New > Activity*.
- **Intent explícito:** dice **qué actividad** se abre: `Intent(context, SegundaActivity::class.java)`. Se usa dentro de la propia app.
- **Intent implícito:** dice **qué se quiere hacer** y con qué datos, y Android busca una app que lo haga: `Intent(Intent.ACTION_VIEW, Uri.parse("https://…"))`. Cada app dice qué acciones atiende con los `<intent-filter>` de su manifiesto, como el de `MainActivity`, con `MAIN` y `LAUNCHER`, que la pone en la lista de apps.
- **Las acciones habituales:** `ACTION_VIEW` (ver: una web, un sitio en el mapa), `ACTION_DIAL` (abrir el marcador con un número, sin llamar; llamar directamente, `ACTION_CALL`, necesita un permiso), `ACTION_SEND` (enviar o compartir) y `ACTION_SENDTO` (escribir a alguien, como un correo).
- **Los datos** van en una dirección, un `Uri`, cuyo esquema dice qué es: `https:` (una web), `tel:` (un teléfono), `mailto:` (un correo), `geo:0,0?q=dirección` (un sitio que buscar en el mapa). `Uri.parse("…")` convierte el texto en `Uri`, y `Uri.encode(…)` prepara un texto con espacios o comas para ir dentro.
- **Los extras** son más datos que viajan con el intent: `putExtra("clave", valor)` al crearlo, y `intent.getStringExtra("clave")` en la actividad que lo recibe. Para compartir, el texto va en `EXTRA_TEXT`, y `type = "text/plain"` dice que es texto.
- **El selector:** `Intent.createChooser(intent, "Compartir con")` muestra siempre la lista de apps que pueden hacerlo, con ese título, para elegir una.
- **`startActivity(intent)`** lanza el intent. Lo tiene el `Context`, que en un composable da `LocalContext.current`. La actividad que se abre se pone **encima**, como en la pila de la navegación (apartado 7); «atrás» o `finish()` la cierran.
- **Si ninguna app atiende un intent implícito**, `startActivity` lanza `ActivityNotFoundException` y, si nadie lo captura, la app se cierra. Con `try { … } catch (e: ActivityNotFoundException) { … }` se avisa en su lugar. El selector no falla: si no hay ninguna app, lo dice él.

| | Explícito | Implícito |
|---|---|---|
| Qué dice | Qué actividad abrir | Qué acción hacer y con qué datos |
| Ejemplo | `Intent(context, SegundaActivity::class.java)` | `Intent(Intent.ACTION_DIAL, Uri.parse("tel:600000000"))` |
| Quién lo atiende | Esa actividad, de la propia app | La app que encuentre Android, o la que se elija |
| Si no hay quien lo atienda | No pasa: la actividad es de la app | `ActivityNotFoundException` |

---

## 12. Flutter: la misma idea, en Dart

*Para la actividad: [A28 · Flutter](actividades/A28-flutter.md).*

**En una frase:** Flutter también describe la pantalla a partir de los datos; cambian el lenguaje, Dart, y el nombre de cada pieza.

- **Flutter** es la tecnología multiplataforma de Google: con el mismo código se hacen apps para Android y para iOS. Se escribe en **Dart** y se trabaja en VS Code. Su SDK trae Dart y usa el SDK de Android y el emulador de Android Studio; `flutter doctor` dice qué falta en el equipo.
- `flutter create` genera el proyecto: el código va en `lib/` y empieza en `main()`, que llama a `runApp` con la app (`MaterialApp`); las bibliotecas van en `pubspec.yaml`, y se buscan en [pub.dev](https://pub.dev); la carpeta `android` es un proyecto de Android que Flutter genera y en el que mete el código al compilar.
- El nombre del proyecto de Dart va en minúsculas y con `_` (`estrellas_flutter`): es el nombre del paquete. La carpeta puede llamarse de otra forma (`estrellas-flutter`).
- En Flutter todo es un **widget**: una clase con un método **`build`** que devuelve lo que se dibuja, como una función `@Composable`. Los widgets van anidados: cada uno recibe a sus hijos en `child` o en `children`.
- **`StatelessWidget`** no guarda nada: sus datos son campos `final` que se dan en el constructor (`required this.nota`). Es un composable que solo recibe parámetros.
- **`StatefulWidget`** tiene estado, en dos clases: el widget y su **`State`**, donde vive el dato (`int _nota = 0;`). El dato se cambia dentro de **`setState(() { … })`**, que avisa a Flutter para que vuelva a ejecutar `build`. Es `remember { mutableStateOf(…) }`. El `_` hace privado el nombre.
- Los avisos son funciones, como en Kotlin: `final ValueChanged<int> onChanged;` es `onChanged: (Int) -> Unit`.
- Al guardar con la app en marcha, el ***hot reload*** mete el código nuevo en la app que ya funciona y conserva el estado; en Android hay que pulsar ▶ otra vez, y la app empieza de nuevo.
- Una app de Flutter para Android es una sola actividad que Android no destruye al girar: su manifiesto declara `android:configChanges` con `orientation` y `screenSize`, y Flutter solo vuelve a ejecutar `build` con el tamaño nuevo. El `State` sigue, sin `rememberSaveable` ni ViewModel (apartado 4).
- El `State` tiene su propio ciclo de vida: `initState` (una vez, al crearlo), `build` (cada vez que hay que dibujar) y `dispose` (al quitarlo de la pantalla, para liberar lo que se creó).
- Lo que tarda devuelve un **`Future`**, y **`await`** lo espera dentro de una función **`async`**, sin bloquear: es la función `suspend` de Kotlin.
- Las demás piezas de la unidad también tienen su equivalente: la navegación, con `Navigator.push` y `Navigator.pop` en lugar de `NavController`; las listas, con `ListView` en lugar de `LazyColumn`; los formularios, con `Form` y `TextFormField`, que recibe la función de validar en `validator`, en lugar de `OutlinedTextField`.
- `flutter test` prueba un widget sin emulador: la prueba lo dibuja, lo toca y comprueba lo que sale.

| | Compose | Flutter |
|---|---|---|
| Lenguaje y editor | Kotlin, en Android Studio | Dart, en VS Code |
| Lo que se dibuja | Una función `@Composable` | El método `build` de un widget |
| Un componente sin estado | `@Composable fun Estrellas(nota: Int, …)` | `class Estrellas extends StatelessWidget`, con campos `final` |
| Una pantalla con estado | `var nota by remember { mutableStateOf(0) }` | `StatefulWidget` y su `State`, con `int _nota = 0;` |
| Cambiar el estado | `nota = nueva` | `setState(() => _nota = nueva)` |
| Responder al toque | `Modifier.clickable { … }` | `GestureDetector(onTap: …)` |
| Ver un cambio de código | ▶ otra vez | Guardar: *hot reload* |
| Las bibliotecas | `libs.versions.toml` y `build.gradle.kts` | `pubspec.yaml` |

---

## Dónde consultar

- **Síntesis**, *Programación multimedia y dispositivos móviles*: cap. 3, apartados 3.3 «Ciclo de vida de una aplicación» (pág. 57) y 3.5 «Conservar el estado de una aplicación» (pág. 62); cap. 4, apartado 4.2 «Interfaces de usuario. Clases asociadas» (pág. 75).
- **Síntesis**, para los apartados 9 a 11: cap. 3 «Las actividades en Android» (los intents explícitos e implícitos y sus filtros), cap. 6 «Listados y menús», cap. 7 «Preferencias, diálogos y notificaciones» (el `Toast` y los diálogos) y cap. 8 «Material Design» (los colores y la tipografía, el botón flotante y el `SnackBar`).
- **McGraw-Hill**, *Programación multimedia y dispositivos móviles*: unidad 1, apartado «Actividades, ciclo de vida y depuración»; unidad 2, apartados «Notificaciones y diálogos» y «Navegación entre actividades: Intents y Menús»; unidad 3, apartado «Componentes de Arquitectura Android y MVVM» (MVVM, *Model-View-ViewModel*).
- Para la A28 (apartado 12): **McGraw-Hill**, unidad 4, apartados «Introducción a Flutter», «El lenguaje de programación Dart», «Widgets» y «Navegación, listas y bibliotecas».
