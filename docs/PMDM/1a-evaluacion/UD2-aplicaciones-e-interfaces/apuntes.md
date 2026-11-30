# PMDM · UD2 · Aplicaciones móviles e interfaces de usuario

Lo mínimo que hace falta para las miniapps de la unidad: cómo se describe una pantalla, cómo se divide en componentes y qué pasa, en orden, cuando la persona toca algo ([`estrellas`](miniapps/01-estrellas.md), apartados 1 a 4); qué pasa al girar y dónde se guarda el estado ([`giro`](miniapps/02-giro.md), 5 y 6); cómo se valida un campo ([`formulario`](miniapps/03-formulario.md), 7); cómo se pasa de una pantalla a otra ([`navegacion`](miniapps/04-navegacion.md), 8), y cómo se adapta la interfaz a una tableta ([`tableta`](miniapps/05-tableta.md), 9).

---

## 1. La interfaz declarativa

**En una frase:** la pantalla no se modifica a mano: se **describe** a partir de los datos, y cuando los datos cambian se vuelve a describir.

- En Flutter, la pantalla es lo que devuelve el método **`build`** de un widget; en Compose, lo que dibuja una función **`@Composable`**.
- Las dos se escriben como una función de los datos: «con la nota 3, tres estrellas llenas y el texto `Nota: 3`».
- Para que cambie la pantalla, no se busca el texto para cambiarlo: se cambia **el dato**, y Flutter o Compose vuelven a ejecutar esa función y dibujan el resultado nuevo.

```
datos (nota = 3) ──► build / @Composable ──► pantalla: ★★★☆☆  Nota: 3
```

---

## 2. Componentes: reciben datos y avisan

**En una frase:** un componente es un trozo de pantalla reutilizable que **recibe** lo que tiene que mostrar y **avisa** de lo que pasa, sin decidir él qué hacer.

- En Flutter, un componente es una clase que hereda de `StatelessWidget` (si no guarda nada) con sus datos como campos `final`. En Compose, una función `@Composable` con sus datos como parámetros.
- Para **avisar** de un evento, el componente recibe una **función** y la llama cuando pasa algo. Por convenio se llama `onChanged` (algo ha cambiado) u `onClick`:
  - en Dart, `final ValueChanged<int> onChanged;` es una función que recibe un `int`;
  - en Kotlin, `onChanged: (Int) -> Unit` es lo mismo: una función que recibe un `Int` y no devuelve nada.
- Así, el componente no sabe quién lo usa ni qué hará con el aviso: se puede usar en cualquier pantalla.
- **El estado baja y los eventos suben:** la pantalla le pasa el dato al componente (baja) y el componente le avisa con `onChanged` (sube). Quien guarda el dato es la pantalla.
- Para que algo responda al toque: en Flutter, se envuelve en un **`GestureDetector`** con `onTap`; en Compose, se le pone **`Modifier.clickable { … }`**.

| | Flutter | Compose |
|---|---|---|
| Un componente | `class Estrellas extends StatelessWidget` | `@Composable fun Estrellas(…)` |
| Sus datos | Campos `final` y constructor | Parámetros de la función |
| Avisar de un evento | `final ValueChanged<int> onChanged;` | `onChanged: (Int) -> Unit` |
| Responder al toque | `GestureDetector(onTap: …)` | `Modifier.clickable { … }` |
| Elementos en fila / en columna | `Row` / `Column` | `Row` / `Column` |

---

## 3. El estado y el redibujado

**En una frase:** el **estado** es un dato que cambia mientras se usa la app; al cambiarlo de la forma correcta, la pantalla se vuelve a dibujar sola.

- **En Flutter**, un **`StatefulWidget`** tiene dos clases: el widget y su **`State`**, donde se guarda el dato (`int _nota = 0;`). El dato se cambia dentro de **`setState(() { … })`**: `setState` avisa a Flutter de que algo ha cambiado, y Flutter vuelve a ejecutar `build`. Si se cambia `_nota` sin `setState`, el dato cambia pero la pantalla no.
- **En Compose**, el estado es un valor observado: `var nota by remember { mutableStateOf(0) }`.
  - **`mutableStateOf(0)`** crea un valor que Compose vigila: cuando se le asigna otro, Compose vuelve a ejecutar las funciones que lo leen. Eso es la **recomposición**.
  - **`remember`** conserva el valor entre recomposiciones: sin él, cada vez que se vuelve a ejecutar la función, la nota volvería a 0.
  - **`by`** permite leer y asignar `nota` como una variable normal (`nota = nueva`).
- En los dos, **solo se vuelve a dibujar lo que depende del dato**, y lo hace el sistema, no el código.
- Al **girar el móvil**, Android destruye la actividad y la crea otra vez: lo guardado con `remember` se pierde. **`rememberSaveable`** lo conserva. En Flutter, la app ocupa una sola actividad que no se vuelve a crear al girar, y el `State` sigue.

| | Flutter | Compose |
|---|---|---|
| Dónde vive el estado | En la clase `State` de un `StatefulWidget` | En la función, con `remember` |
| Declararlo | `int _nota = 0;` | `var nota by remember { mutableStateOf(0) }` |
| Cambiarlo | `setState(() => _nota = nueva);` | `nota = nueva` |
| Qué se vuelve a ejecutar | `build` | Las funciones que leen `nota` (recomposición) |
| Al girar el móvil | Se conserva | Se pierde (con `rememberSaveable`, se conserva) |

---

## 4. Ver el flujo en la consola

**En una frase:** un mensaje en cada momento del flujo deja ver qué se ejecuta y en qué orden.

- En Flutter, **`debugPrint('…')`** escribe en la *Debug Console* de VS Code. Se usa en lugar de `print` porque `flutter analyze` avisa de los `print` en el código de una app.
- En Android, **`Log.d("etiqueta", "…")`** escribe en **Logcat**, en Android Studio. La etiqueta sirve para filtrar: con `tag:estrellas` en el filtro de Logcat solo salen esos mensajes.
- Con un mensaje al tocar y otro al dibujar, el orden que se ve es siempre el mismo: primero el toque, después el dibujo con el valor nuevo.

```
toque: estrella 4
pantalla: nota 4
```

---

## 5. El ciclo de vida y el giro de pantalla

**En una frase:** el sistema crea, pausa, para y destruye las pantallas según lo que pasa en el móvil, y al girarlo Android destruye la actividad y crea otra.

- En **Android**, una **actividad** pasa por estos métodos, en este orden: **`onCreate`** (se crea) → `onStart` (se ve) → **`onResume`** (está en primer plano y responde) … `onPause` (deja de estar en primer plano) → `onStop` (deja de verse) → **`onDestroy`** (se destruye). Al ir a la pantalla de inicio se llega a `onStop`; al volver, `onStart` y `onResume`.
- **Al girar el móvil**, la configuración cambia (el tamaño y la orientación) y Android **destruye la actividad y crea otra**: `onPause`, `onStop`, `onDestroy`, y otra vez `onCreate`, `onStart`, `onResume`. Lo guardado en la actividad o con `remember` se pierde.
- Una app de **Flutter** para Android es **una sola actividad**. En su manifiesto, `android:configChanges` incluye `orientation` y `screenSize`: Android no la destruye al girar, le avisa del tamaño nuevo, y Flutter vuelve a ejecutar `build`.
- En Flutter, lo que tiene ciclo de vida es el **`State`** de un `StatefulWidget`: `createState` (una vez) → **`initState`** (una vez, para preparar lo que haga falta) → **`build`** (cada vez que hay que dibujar: tras `setState`, al girar…) → **`dispose`** (al quitarlo de la pantalla, para liberar lo que se creó, como un `TextEditingController`).
- Flutter **reutiliza el `State`** mientras el widget siga en el mismo sitio del árbol y sea del mismo tipo; con otra **`key`**, crea uno nuevo.

| | Android (actividad) | Flutter (`State`) |
|---|---|---|
| Al crear | `onCreate`, `onStart`, `onResume` | `createState`, `initState`, `build` |
| Al girar | Se destruye y se crea otra | Solo `build`, con el tamaño nuevo |
| Al quitar la pantalla | `onPause`, `onStop`, `onDestroy` | `dispose` |
| Para no perder el estado al girar | `rememberSaveable` o un ViewModel | No hace falta nada |

---

## 6. El ViewModel: el estado fuera de la actividad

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

## 7. Formularios: validar al enviar

**En una frase:** validar es comprobar lo que se ha escrito antes de aceptarlo; al enviar, cada campo con un error lo muestra junto a él.

- La comprobación va en una **función** que recibe el texto y devuelve el **mensaje de error**, o `null` si es correcto (`String?`). Así se puede usar en cualquier pantalla y probar sola.
- Las **expresiones regulares** describen la forma de un texto: `\S+@\S+\.\S+` (algo, arroba, algo, punto, algo) parece un correo; `(\d\s?){9}` (nueve cifras, con un espacio entre ellas como mucho) parece un teléfono. Dart: `RegExp(r'…').hasMatch(texto)`; Kotlin: `Regex("""…""").containsMatchIn(texto)`.
- El error se muestra **junto al campo**, con un mensaje que dice qué falla, y el texto se queda para corregirlo.
- En **Flutter**, `TextFormField` recibe la función en `validator`; los campos van dentro de un **`Form`** con una `GlobalKey<FormState>`, y `validate()` valida todos y pinta sus errores. El texto lo guarda un `TextEditingController`. `maxLength` limita los caracteres y muestra el contador.
- En **Compose**, `OutlinedTextField` no guarda nada: muestra `value` y avisa con `onValueChange`. La pantalla guarda el texto y el error en su estado; `isError` pone el campo en rojo y `supportingText` muestra el mensaje debajo.

| | Flutter | Compose |
|---|---|---|
| El campo | `TextFormField` | `OutlinedTextField` |
| El texto | `TextEditingController` | Un estado: `var texto by rememberSaveable { … }` |
| Validar al enviar | `_formKey.currentState!.validate()` | `error = validarComentario(texto)` |
| Mostrar el error | Solo, con `validator` | `isError` y `supportingText` |

---

## 8. Navegación entre pantallas

**En una frase:** las pantallas se guardan en una pila: abrir una la pone encima, y volver la quita.

- La pantalla que se ve es la de **encima de la pila**. Las de debajo siguen ahí, tal como estaban.
- En **Flutter**, la pila la guarda el **`Navigator`**, que ya trae `MaterialApp`. `Navigator.push(context, MaterialPageRoute(builder: …))` pone una pantalla encima; `Navigator.pop(context)` la quita. El `AppBar` de la pantalla nueva pone sola la flecha de volver.
- En **Compose**, la navegación está en la biblioteca **Navigation Compose**. Un **`NavHost`** reúne los destinos, cada uno con una **ruta** (`"lista"`, `"detalle/{modulo}"`); el **`NavController`** (`rememberNavController()`) guarda la pila: `navigate("detalle/SI")` pone encima, `popBackStack()` quita.
- El dato que necesita la pantalla nueva se pasa en su constructor (Flutter) o en la ruta, como argumento entre llaves (Compose: `entrada.arguments?.getString("modulo")`).
- El botón **«atrás»** del móvil quita la pantalla de encima, en las dos. En la primera pantalla, cierra la app.
- La **lista** no sabe nada de la navegación: avisa de lo que se toca (`onElegido`), y es la pantalla quien decide abrir otra. En Flutter, `ListView` con `ListTile`; en Compose, `LazyColumn` con `ListItem`.

| | Flutter | Compose |
|---|---|---|
| Quién guarda la pila | `Navigator` | `NavController` |
| Abrir | `Navigator.push(…)` | `navController.navigate("ruta")` |
| Volver | `Navigator.pop(context)` | `navController.popBackStack()` |
| Pasar un dato | En el constructor | En la ruta |

---

## 9. Pantallas de distintos tamaños

**En una frase:** la app mide la pantalla cada vez que se dibuja y, según su tamaño, coloca las mismas piezas de una forma u otra.

- Los tamaños se miden en **`dp`** en Android y en **puntos** en Flutter (es lo mismo): miden igual a la vista en pantallas de distinta densidad. Un Pixel 9 mide 412 × 915; una Pixel Tablet, 1280 × 800.
- Con el **lado más corto** de la pantalla se distingue un móvil de una tableta, gire como gire: desde **600**, tableta. En Flutter, `MediaQuery.sizeOf(context).shortestSide`; en Compose, `LocalConfiguration.current.smallestScreenWidthDp`. Es la misma medida que usan las carpetas de recursos `sw600dp` de Android.
- Las mismas piezas se colocan una debajo de otra con **`Column`** y una al lado de otra con **`Row`**. **`Expanded`** en Flutter y **`Modifier.weight(1f)`** en Compose reparten el espacio en partes iguales.
- **Lista y detalle** es el uso habitual. En el móvil van en dos pantallas, con navegación (apartado 8). En la tableta caben juntos: la lista a un lado y, al otro, el detalle del elemento elegido, que pasa a ser un estado de la pantalla; tocar un elemento no abre otra pantalla, cambia ese estado y se vuelve a dibujar el detalle.
- Se prueba en **varios emuladores**, uno por tamaño: el móvil y la tableta, en vertical y en horizontal.

---

## Dónde consultar

- **Síntesis**, *Programación multimedia y dispositivos móviles*: cap. 3, apartados 3.3 «Ciclo de vida de una aplicación» (pág. 57) y 3.5 «Conservar el estado de una aplicación» (pág. 62); cap. 4, apartado 4.2 «Interfaces de usuario. Clases asociadas» (pág. 75).
- **McGraw-Hill**, *Programación multimedia y dispositivos móviles*: unidad 1, apartado «Actividades, ciclo de vida y depuración»; unidad 2, apartado «Navegación entre actividades: Intents y Menús»; unidad 3, apartado «Componentes de Arquitectura Android y MVVM» (MVVM, *Model-View-ViewModel*);
 unidad 4, apartados «Widgets» y «Navegación, listas y bibliotecas».
