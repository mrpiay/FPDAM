# PMDM · Cuestionario C2 · soluciones

Las salidas de Flutter son las reales: las que dan Flutter 3.50.1 y `flutter test` al hacer cada cambio sobre la copia del proyecto terminado, con las acciones que dice la pregunta. Las de Android salen del código de la copia, que compila con cada cambio, y de los apuntes.

## Cuestiones sobre las miniapps

### `estrellas`

**1.** Parte de **`estrellas-flutter`**. En `lib/estrellas.dart`, cambia la condición que decide si una estrella está llena:

```dart
              i < nota ? '★' : '☆',
```

Pulsa **Run** y toca la cuarta estrella. Copia lo que sale en la *Debug Console* desde el toque. ¿Cuántas estrellas llenas se ven y qué dice el texto? ¿Por qué la pantalla guarda bien la nota y, sin embargo, se dibuja mal?

**Respuesta.** ```
toque: estrella 4
pantalla: nota 4
```

Se ven **tres** estrellas llenas, y el texto dice `Nota: 4`. El flujo está entero: el componente avisa con `onChanged(4)`, la pantalla guarda 4 con `setState` y se vuelve a dibujar. Lo que falla es solo cómo `Estrellas` **muestra** lo que recibe: con `<`, la estrella 4 ya no cumple `4 < 4`. El componente no guarda nada: dibuja la nota que le pasan, así que el fallo está en su `build`, no en el estado ([apuntes, apartados 2 y 3](../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)).

**2.** Parte de **`estrellas-flutter`**. En `lib/main.dart`, mueve la línea `int _nota = 0;` desde la clase `_PantallaEstrellasState` al principio de `build`:

```dart
  @override
  Widget build(BuildContext context) {
    int _nota = 0;
    debugPrint('pantalla: nota $_nota');
```

`flutter analyze` solo da un aviso por el nombre con `_`. Pulsa **Run**, toca la cuarta estrella y copia lo que sale desde el toque. ¿Se ha llamado a `setState`? ¿Por qué la pantalla sigue en `Nota: 0`?

**Respuesta.** ```
toque: estrella 4
pantalla: nota 0
```

`setState` **sí** se llama, y Flutter vuelve a ejecutar `build`: por eso sale otra línea `pantalla:`. Pero ahora `_nota` es una variable de `build`, que se crea otra vez a 0 cada vez que se ejecuta; el 4 se guardó en la variable del `build` anterior, que ya no existe. El estado tiene que vivir en la clase `State`, que Flutter conserva entre un `build` y el siguiente. Es lo mismo que pasa en Compose sin `remember` ([apuntes, apartado 3](../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado)).

**3.** Parte de **`estrellas-android`**. En `MainActivity.kt`, cambia el estado por una variable normal:

```kotlin
    var nota = 0 // el estado: la nota elegida
```

Compila sin errores. Pulsa ▶, toca la cuarta estrella y mira Logcat (`tag:estrellas`) y la pantalla. ¿Qué sale y qué no? ¿Qué hacía `mutableStateOf` que no hace una variable normal?

**Respuesta.** En Logcat sale `toque: estrella 4`, pero **no** sale `pantalla: nota 4`, y la pantalla sigue con `Nota: 0` y las cinco estrellas vacías. La variable cambia a 4, pero Compose no la vigila: nadie le avisa de que ha cambiado y no vuelve a ejecutar `PantallaEstrellas` (no hay **recomposición**). `mutableStateOf` crea un valor que Compose vigila: al asignarle otro, vuelve a ejecutar las funciones que lo leen; y `remember` lo conserva entre una ejecución y la siguiente ([apuntes, apartado 3](../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado)).

### `giro`

**4.** Parte de **`giro-flutter`**, **sin ejecutar**. Lee `lib/main.dart`. Al abrir la app, tocar la cuarta estrella y girar el móvil dos veces, ¿cuántas veces sale `ciclo: initState` en la *Debug Console*? ¿Y qué líneas `pantalla:` salen desde el toque, en orden? ¿Por qué no se pierde la nota?

**Respuesta.** `ciclo: initState` sale **una sola vez**, al abrir la app. Desde el toque salen, en este orden,

```
pantalla: nota 4, vertical
pantalla: nota 4, horizontal
pantalla: nota 4, vertical
```

Una app de Flutter es una sola actividad, y su manifiesto (`android:configChanges` con `orientation` y `screenSize`) hace que Android **no la destruya** al girar: le avisa del tamaño nuevo, y Flutter vuelve a ejecutar `build` en el **mismo** `State`, con `_nota` en 4. `initState` es solo para cuando se crea el `State` ([apuntes, apartado 5](../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).

**5.** Parte de **`giro-android`**. Pulsa ▶, pon la nota en 4 y, con Logcat filtrado por `tag:giro`, pulsa el botón de inicio del emulador (el círculo). Después vuelve a abrir la app desde las recientes (el cuadrado). Copia las líneas `ciclo:` que salen desde que pulsas el botón de inicio. ¿Se ha destruido la actividad? ¿Sale otra vez `viewmodel: creado`? Compáralo con lo que sale al girar.

**Respuesta.** Al pulsar el botón de inicio, `ciclo: onPause` y `ciclo: onStop`; al volver, `ciclo: onStart` y `ciclo: onResume`. La actividad **no se destruye**: deja de estar en primer plano y de verse, y vuelve. No sale `viewmodel: creado` ni hace falta: la nota sigue en 4. Al **girar**, en cambio, salen también `onDestroy` y `onCreate`, porque Android destruye la actividad y crea otra; tampoco entonces sale `viewmodel: creado`, porque `viewModel()` devuelve **el mismo** ViewModel a la actividad nueva ([apuntes, apartados 5 y 6](../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).

### `formulario`

**6.** Parte de **`formulario-flutter`**. En `lib/comentario.dart`, quita esta línea de `CampoComentario`:

```dart
      validator: validarComentario,
```

Pulsa **Run**, escribe `Mi correo: ana@correo.es` y pulsa **Enviar**. Copia lo que sale en la *Debug Console* y lo que se ve debajo del botón. ¿Por qué la consola dice que hay un error y, sin embargo, el comentario se acepta?

**Respuesta.** ```
enviar: Mi correo: ana@correo.es
validación: Sin correos: la valoración es anónima
```

y debajo del botón, `Enviado: Mi correo: ana@correo.es`, con el campo vacío y sin ningún error junto a él. La línea `validación:` llama a `validarComentario` por su cuenta, solo para escribirla; quien decide si se acepta es `_formKey.currentState!.validate()`, que valida cada campo con **su** `validator`. Sin `validator`, el campo no tiene nada que comprobar, `validate()` devuelve `true` y el comentario se acepta. La función de validación está bien; lo que falta es **conectarla** al campo ([apuntes, apartado 7](../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar)).

**7.** Parte de **`formulario-flutter`**, **sin ejecutar la app**. Crea en la copia `test/validar_test.dart` con este código y ejecútalo con `flutter test test/validar_test.dart`. Copia lo que sale y explica por qué tres de los textos se aceptan aunque parezcan un correo o un teléfono, o lleven números.

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:formulario_flutter/comentario.dart';

void main() {
  test('validar', () {
    for (final t in ['   ', 'Escríbeme a ana@correo', 'Llámame al 600 12 34 56',
        'Mi número: 600-123-456', 'Un 10 de 10, y 5 estrellas', 'ana@correo.es']) {
      print('[$t] -> ${validarComentario(t)}');
    }
  });
}
```

**Respuesta.** ```
[   ] -> Escribe un comentario
[Escríbeme a ana@correo] -> null
[Llámame al 600 12 34 56] -> Sin teléfonos: la valoración es anónima
[Mi número: 600-123-456] -> null
[Un 10 de 10, y 5 estrellas] -> null
[ana@correo.es] -> Sin correos: la valoración es anónima
```

(`flutter analyze` avisa del `print` en la prueba, pero se ejecuta). Tres espacios, tras `trim()`, son un texto vacío. `\S+@\S+\.\S+` pide algo, arroba, algo, **un punto** y algo: `ana@correo` no tiene punto después de la arroba. `(\d\s?){9}` pide **nueve cifras seguidas**, con un espacio entre ellas como mucho: `600 12 34 56` lo cumple, pero en `600-123-456` el guion corta la secuencia en grupos de tres; y `10`, `10` y `5` son cifras sueltas. La expresión regular describe una **forma** de texto, no si algo es de verdad un correo o un teléfono ([apuntes, apartado 7](../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar)).

### `navegacion`

**8.** Parte de **`navegacion-flutter`**. Pulsa **Run**, toca SI, vuelve con la flecha y toca DI. Copia lo que sale en la *Debug Console*, en orden. ¿Por qué al volver atrás no sale ninguna línea? ¿Qué hay en la pila en cada momento?

**Respuesta.** ```
lista: toque en SI
detalle: SI
lista: toque en DI
detalle: DI
```

Al tocar SI, `Navigator.push` pone el detalle encima de la pila: `[lista, detalle SI]`, y el detalle se dibuja. Al volver, `pop` lo **quita**: `[lista]`. La lista estaba debajo, tal como estaba, y se ve otra vez sin volver a crearse; además, `PantallaLista` no escribe nada al dibujarse. Al tocar DI, otro `push` crea otro detalle: `[lista, detalle DI]` ([apuntes, apartado 8](../UD2-aplicaciones-e-interfaces/apuntes.md#8-navegación-entre-pantallas)).

**9.** Parte de **`navegacion-android`**, **sin ejecutar**. En `AppModulos`, alguien escribe mal la ruta al navegar:

```kotlin
                navController.navigate("detalles/$modulo")
```

¿Lo detecta el compilador? ¿Qué pasaría al tocar SI? ¿Dónde se vería el problema?

**Respuesta.** No: las rutas son **textos**, y para el compilador `"detalles/SI"` es un texto tan válido como `"detalle/SI"`. Compila y la lista se ve bien. Al tocar SI, el `NavController` busca en el `NavHost` un destino con esa ruta y no hay ninguno (`"detalle/{modulo}"` empieza por `detalle`, sin `s`): lanza una excepción y la app **se cierra**. Es un error de ejecución: se ve en Logcat como `FATAL EXCEPTION`, con la línea del `navigate`. Por eso cada ruta se escribe igual en el `composable(…)` y en el `navigate(…)` ([apuntes, apartado 8](../UD2-aplicaciones-e-interfaces/apuntes.md#8-navegación-entre-pantallas), y [UD1, apartado 6](../UD1-tecnologias-y-entornos/apuntes.md#6-leer-un-error)).

### `tableta`

**10.** Parte de **`tableta-flutter`**. En `lib/main.dart`, cambia el límite de la tableta:

```dart
    final tableta = MediaQuery.sizeOf(context).shortestSide >= 900;
```

Ejecuta `flutter test`. ¿Qué prueba falla y qué dice? ¿Qué se vería en la Pixel Tablet? ¿Por qué se usa el lado más corto y no el ancho?

**Respuesta.** Falla la prueba `tableta: en fila`:

```
Expected: exactly one matching candidate
  Actual: _TextWidgetFinder:<Found 0 widgets with text "Tableta: en fila": []>
```

y la de `móvil: en columna` pasa. La Pixel Tablet mide 1280 × 800, y su lado más corto, 800, ya no llega a 900: la app la toma por un móvil y pone `Móvil: en columna`, con las cajas una debajo de otra. Se usa el **lado más corto** porque no cambia al girar: un móvil girado tiene más de 600 de ancho, pero sigue siendo un móvil. 600 es la misma medida que usan las carpetas `sw600dp` de Android ([apuntes, apartado 9](../UD2-aplicaciones-e-interfaces/apuntes.md#9-pantallas-de-distintos-tamaños)).

## Cuestiones sobre el proyecto 1 de `valora`

**11.** Parte de **`valora-flutter`** del proyecto 1 terminado (descomprime `valora-1-terminado.zip` en `C:\dam\pmdm\c2\valora`). En `lib/main.dart`, cambia lo que se le pasa al detalle:

```dart
              builder: (context) => PantallaDetalle(modulo: elegido, valoraciones: Valoraciones()),
```

Pulsa **Run**, valora SI con 4, 5 y 3 y un comentario correcto, vuelve a la lista y entra otra vez en SI. ¿Qué dice el resumen justo después de enviar? ¿Y al volver a entrar? ¿Dónde tienen que vivir las valoraciones, y por qué ahí?

**Respuesta.** Justo después de enviar, `Valoraciones: 1`, con sus medias; al volver a entrar, `Valoraciones: 0` y `—`. En la consola, al volver a entrar, sale `detalle: SI, valoraciones 0`. `Valoraciones()` crea un objeto **nuevo cada vez que se abre un detalle**: la valoración se guarda en el del primer detalle, que desaparece al volver. En el proyecto, el objeto lo crea **una sola vez** el `State` de la pantalla principal (`final _valoraciones = Valoraciones();`), que sigue vivo mientras la app está abierta, y se le pasa el mismo a todos los detalles. El estado que comparten varias pantallas vive en quien está por encima de todas ellas ([apuntes, apartado 2](../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)).

**12.** Parte de **`valora-flutter`** del proyecto 1 terminado. En `lib/detalle_valora.dart`, haz que **Enviar** esté siempre activo:

```dart
            onPressed: _enviar,
```

Pulsa **Run**, entra en SI, escribe `Buenos ejemplos` sin tocar ninguna estrella y pulsa **Enviar**. Copia lo que sale en la consola desde `enviar:` y lo que dice el resumen. ¿Qué comprobación se ha saltado? ¿Por qué `validarComentario` no lo evita?

**Respuesta.** ```
enviar: SI 0 0 0
validación: correcto
detalle: SI, valoraciones 1
```

y el resumen dice `Valoraciones: 1`, `Docente: 0.0`, `Materiales: 0.0` y `Clases: 0.0`: se ha guardado una valoración con notas que no existen (las notas van de 1 a 5). La comprobación de las notas no está en `validarComentario`, que solo mira el comentario, sino en el botón: `completo ? _enviar : null` lo deja desactivado (`null`) hasta que las tres notas son mayores que 0. Cada comprobación va donde se puede hacer: el texto, al enviar; las notas, antes de dejar enviar.

**13.** Parte de **`valora-android`** del proyecto 1 terminado. En `DetalleValora.kt`, cambia `rememberSaveable` por `remember` **solo** en el texto del comentario, y añade su `import`:

```kotlin
    var texto by remember { mutableStateOf("") }
```

```kotlin
import androidx.compose.runtime.remember
```

Pulsa ▶. Entra en SI, envía una valoración correcta y, después, elige tres notas, escribe medio comentario y gira el móvil. ¿Qué se conserva y qué se pierde: el resumen, las notas elegidas y el comentario? ¿Por qué cada uno?

**Respuesta.** Compila sin errores. Al girar, el **resumen** sigue con `Valoraciones: 1`: las valoraciones están en el `ValoraViewModel`, que Android conserva cuando la actividad se vuelve a crear. Las **notas** elegidas también siguen: están en `rememberSaveable`. El **comentario** a medias se pierde y el campo queda vacío: con `remember`, el valor dura mientras se vuelve a dibujar la pantalla, pero no sobrevive a que la actividad se destruya al girar. Cada cosa va donde le corresponde: lo que escribe o elige la persona, en `rememberSaveable`; el estado de la app, en el ViewModel ([apuntes, apartados 5 y 6](../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad)).

## Cuestiones sobre los apuntes

**14.** Explica con el componente `Estrellas` qué quiere decir «el estado baja y los eventos suben». ¿Quién guarda la nota? ¿Qué recibe `Estrellas` y cómo avisa? ¿Por qué así se puede usar en cualquier pantalla?

**Respuesta.** *([apuntes, apartado 2](../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan))* La nota la guarda **la pantalla**. Se la pasa a `Estrellas` (el estado **baja**), y `Estrellas` dibuja tantas estrellas llenas como diga. Cuando se toca una, `Estrellas` no cambia nada: llama a la función que recibió, `onChanged(i)` (el evento **sube**), y es la pantalla quien decide guardar la nota nueva. Como el componente no sabe quién lo usa ni qué hará con el aviso, sirve tal cual en `estrellas`, en `giro` y tres veces en el detalle de `valora`.

**15.** ¿Qué diferencia hay entre `remember`, `rememberSaveable` y un ViewModel? En `valora-android`, ¿dónde está cada cosa (las notas que se eligen, el comentario y las valoraciones) y por qué?

**Respuesta.** *([apuntes, apartados 3 y 6](../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad))* Los tres sobreviven a que la pantalla se vuelva a dibujar. `remember` **no** sobrevive al giro; `rememberSaveable` sí, para datos sencillos (números, textos); el **ViewModel** también, para cualquier cosa (listas de objetos) y para la lógica, y se comparte entre pantallas. En `valora-android`, las notas y el comentario, que elige o escribe la persona en el detalle, van en `rememberSaveable`; las valoraciones, que son el estado de toda la app y se ven en todos los detalles, van en el `ValoraViewModel`, en un `StateFlow` que la pantalla lee con `collectAsState()`.

**16.** ¿Por qué métodos pasa una actividad de Android al abrir la app, al girar el móvil y al cerrarla? ¿Qué tiene ciclo de vida en Flutter, y por qué métodos pasa?

**Respuesta.** *([apuntes, apartado 5](../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla))* Al abrir: `onCreate`, `onStart` y `onResume`. Al girar, Android **destruye** la actividad y crea otra: `onPause`, `onStop`, `onDestroy`, y otra vez `onCreate`, `onStart` y `onResume`. Al cerrarla: `onPause`, `onStop` y `onDestroy`. En Flutter, lo que tiene ciclo de vida es el **`State`** de un `StatefulWidget`: `createState` y `initState` (una vez), `build` (cada vez que hay que dibujar, también al girar) y `dispose` (al quitarlo de la pantalla, para liberar lo que se creó).

**17.** Compara la navegación de Flutter y la de Compose: quién guarda la pila, cómo se abre una pantalla, cómo se vuelve y cómo se le pasa un dato a la pantalla nueva. ¿Por qué `ListaModulos` no navega ella misma?

**Respuesta.** *([apuntes, apartado 8](../UD2-aplicaciones-e-interfaces/apuntes.md#8-navegación-entre-pantallas))* En Flutter, la pila la guarda el `Navigator` (lo trae `MaterialApp`): se abre con `Navigator.push(context, MaterialPageRoute(…))` y se vuelve con `Navigator.pop(context)`; el dato va en el **constructor** de la pantalla nueva. En Compose, el `NavController` (`rememberNavController()`) guarda la pila de los destinos del `NavHost`: se abre con `navigate("detalle/SI")` y se vuelve con `popBackStack()`; el dato va en la **ruta**, entre llaves, y se lee con `entrada.arguments?.getString("modulo")`. `ListaModulos` solo avisa con `onElegido`: así no sabe nada de la navegación y la pantalla decide qué hacer, como en `valora`, que abre el detalle con el resumen.

**18.** ¿Qué miden los `dp` de Android y los puntos de Flutter? ¿Cómo distingue `tableta` un móvil de una tableta? ¿Cómo se colocan las mismas piezas en cada uno?

**Respuesta.** *([apuntes, apartado 9](../UD2-aplicaciones-e-interfaces/apuntes.md#9-pantallas-de-distintos-tamaños))* Son la misma medida: miden igual a la vista en pantallas de distinta densidad (un Pixel 9 mide 412 × 915; una Pixel Tablet, 1280 × 800). `tableta` mide el **lado más corto** cada vez que se dibuja (`MediaQuery.sizeOf(context).shortestSide` en Flutter y `LocalConfiguration.current.smallestScreenWidthDp` en Compose): desde **600**, tableta. En el móvil, las dos cajas van en `Column` (una debajo de otra); en la tableta, en `Row` (una al lado de otra), y `Expanded` o `Modifier.weight(1f)` les dan el mismo espacio.
