# PMDM · Repaso · simulacro del P1

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares ni del resto del examen. Conviene contestar aunque haya dudas: compensa en cuanto se acierta más de una de cada tres veces.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.
- Para practicar más, el [banco de preguntas](banco-preguntas.md), con sus [soluciones](banco-preguntas-solucion.md).

---

## UD1 · Tecnologías y entornos de desarrollo

**1.** Una app de Flutter dibuja su interfaz con los controles de cada sistema operativo; por eso se ve distinta en Android y en iOS.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Flutter **dibuja él mismo** la interfaz con su motor gráfico, así que se ve igual en todos los sistemas. En una app nativa de Android, quien dibuja la pantalla es Android. *([UD1, apartado 1](../UD1-tecnologias-y-entornos/apuntes.md#1-nativo-y-multiplataforma).)*

**2.** Gradle es el entorno de desarrollo oficial de Android, donde se escribe y se edita el código Kotlin.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El entorno de desarrollo (IDE) es **Android Studio**. **Gradle** es la herramienta que construye la app: compila, descarga las bibliotecas y genera el APK. La usan Android Studio y Flutter. *([UD1, apartado 2](../UD1-tecnologias-y-entornos/apuntes.md#2-las-herramientas).)*

**3.** Une cada herramienta con lo que es.

| | Herramienta | | Qué es |
|---|---|---|---|
| 1 | AVD (*Android Virtual Device*) | a | Busca errores y avisos en el código sin ejecutarlo |
| 2 | SDK (*Software Development Kit*) de Android | b | Un móvil Android que funciona dentro del ordenador |
| 3 | Gradle | c | Revisa el equipo y dice qué falta para usar Flutter |
| 4 | `flutter doctor` | d | Las bibliotecas y programas para compilar apps de Android e instalarlas |
| | | e | Compila el código, descarga las bibliotecas y genera el APK |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* La opción que sobra, buscar errores sin ejecutar, es `flutter analyze`. El AVD (*Android Virtual Device*) se crea en el *Device Manager* de Android Studio. *([UD1, apartado 2](../UD1-tecnologias-y-entornos/apuntes.md#2-las-herramientas).)*

**4.** En un proyecto de Flutter, la carpeta `android` es un proyecto de Android completo, y al compilar el código de `lib` se mete en él.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Por eso Flutter también usa Gradle, y el manifiesto de la app está en `android/app/src/main/AndroidManifest.xml`. *([UD1, apartado 3](../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter).)*

**5.** Con la app de Flutter en marcha, el *hot reload* vuelve a arrancar la app desde `main`, y lo que había en pantalla vuelve a su valor inicial.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Eso es el ***hot restart***. El *hot reload* compila solo lo que ha cambiado, lo mete en la app que ya funciona y vuelve a dibujar la pantalla sin cerrarla: el estado se conserva. *([UD1, apartado 5](../UD1-tecnologias-y-entornos/apuntes.md#5-el-flujo-de-trabajo).)*

**6.** Une cada cosa que se ve con lo que quiere decir.

| | Lo que se ve | | Qué quiere decir |
|---|---|---|---|
| 1 | `lib/main.dart:5:25: Error: Expected ';' after this.` | a | La app está compilada en modo de depuración |
| 2 | `FATAL EXCEPTION` en Logcat | b | La app está instalada en un móvil real |
| 3 | `[!]` en la salida de `flutter doctor` | c | Un error de compilación: falta un punto y coma |
| 4 | La cinta **DEBUG** arriba a la derecha de la app | d | Falta algo por instalar o configurar |
| | | e | Un error de ejecución: la app ha fallado mientras funcionaba |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Un error de compilación dice archivo, línea y columna, y qué espera el compilador; uno de ejecución sale con el código ya compilado. La cinta **DEBUG** no dice nada del dispositivo, solo del modo de compilación. *([UD1, apartado 6](../UD1-tecnologias-y-entornos/apuntes.md#6-leer-un-error).)*

**7.** Mientras el código tiene un error de compilación, en el emulador sigue la última versión que compiló bien.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La app no cambia hasta que el código vuelve a compilar. *([UD1, apartado 6](../UD1-tecnologias-y-entornos/apuntes.md#6-leer-un-error).)*

**8.** `minSdk = 24` quiere decir que la app se puede instalar en Android 7.0 y en las versiones más recientes, pero no en las anteriores.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `minSdk` es la versión de Android más antigua en la que se puede instalar, dada por su nivel de API (*Application Programming Interface*): 24 es Android 7.0. *([UD1, apartado 4](../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android).)*

## UD2 · Aplicaciones móviles e interfaces de usuario

**9.** En una interfaz declarativa, para que cambie el texto `Nota: 3`, se busca el `Text` en la pantalla y se le cambia el contenido.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* No se toca la pantalla: se cambia **el dato**, y Flutter o Compose vuelven a ejecutar `build` o la función `@Composable` y dibujan el resultado nuevo. *([UD2, apartado 1](../UD2-aplicaciones-e-interfaces/apuntes.md#1-la-interfaz-declarativa).)*

**10.** Con esta definición, el componente `Estrellas` guarda la nota elegida: al tocar una estrella, cambia su propia nota y se vuelve a dibujar.

```dart
class Estrellas extends StatelessWidget {
  const Estrellas({super.key, required this.nota, required this.onChanged});

  final int nota;
  final ValueChanged<int> onChanged;
  …
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `Estrellas` **recibe** la nota y **avisa** con `onChanged(i)` al tocar una estrella; quien la guarda es la pantalla. El estado baja y los eventos suben. *([UD2, apartado 2](../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan).)*

**11.** Une cada pieza de Flutter con la que hace lo mismo en Compose.

| | Flutter | | Compose |
|---|---|---|---|
| 1 | `class Estrellas extends StatelessWidget` | a | `navController.popBackStack()` |
| 2 | `final ValueChanged<int> onChanged;` | b | `Modifier.clickable { … }` |
| 3 | `GestureDetector(onTap: …)` | c | `@Composable fun Estrellas(…)` |
| 4 | `setState(() => _nota = nueva);` | d | `nota = nueva`, con `var nota by remember { mutableStateOf(0) }` |
| | | e | `onChanged: (Int) -> Unit` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `popBackStack()` es de la navegación, y su pareja en Flutter sería `Navigator.pop`. *([UD2, apartado 2](../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan).)*

**12.** Una pantalla de Flutter con cinco estrellas escribe en la consola `toque: estrella N` al tocar la estrella N, y `pantalla: nota N` cada vez que se ejecuta su `build`. Si se cambia `setState(() => _nota = nueva);` por `_nota = nueva;`, al tocar la cuarta estrella sale en la consola `toque: estrella 4`, pero no `pantalla: nota 4`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `_nota` vale 4, pero nadie avisa a Flutter y `build` no se vuelve a ejecutar: el flujo se corta. `setState` une el cambio del dato con el redibujado. *([UD2, apartado 3](../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado).)*

**13.** Una pantalla de Flutter con cinco estrellas guarda la nota en un campo de su clase `State`, `int _nota = 0;`, y cada toque hace `setState(() => _nota = nueva);`. Si la línea `int _nota = 0;` se mueve dentro de `build`, al tocar la cuarta estrella `build` no se vuelve a ejecutar.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `setState` sí hace que `build` se vuelva a ejecutar (sale `pantalla: nota 0`), pero la variable se crea otra vez a 0 en cada `build`. El estado tiene que vivir en la clase `State`. *([UD2, apartado 3](../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado).)*

**14.** En Compose, sin `remember`, el estado creado con `mutableStateOf(0)` volvería a empezar en 0 cada vez que se vuelve a ejecutar la función.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `remember` conserva el valor entre recomposiciones. *([UD2, apartado 3](../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado).)*

**15.** Une cada momento con lo que se ejecuta.

| | Momento | | Lo que se ejecuta |
|---|---|---|---|
| 1 | Se abre la app (actividad de Android) | a | `onPause` y `onStop` |
| 2 | Se pulsa el botón de inicio con la app abierta (Android) | b | Solo `build`, en el mismo `State` |
| 3 | Se gira el móvil (Android) | c | `createState`, `initState` y `build` otra vez |
| 4 | Se gira el móvil (Flutter) | d | `onPause`, `onStop`, `onDestroy` y otra vez `onCreate`, `onStart` y `onResume` |
| | | e | `onCreate`, `onStart` y `onResume` |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* Al girar, Android destruye la actividad y crea otra; la de Flutter no se destruye (`configChanges`), y solo se vuelve a ejecutar `build`. `initState` solo se ejecuta una vez, al crear el `State`. *([UD2, apartado 5](../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla).)*

**16.** Una actividad de Android con Compose obtiene su ViewModel con `viewModel()`, y el ViewModel escribe `viewmodel: creado` en Logcat al crearse. Al girar el móvil sale otra vez `viewmodel: creado` en Logcat, porque la actividad nueva crea su propio ViewModel.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `viewModel()` devuelve **el mismo** ViewModel a la actividad nueva: por eso la nota se conserva. `viewmodel: creado` sale solo al abrir la app. *([UD2, apartado 6](../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad).)*

**17.** Un ViewModel conserva el estado al girar el móvil y también al cerrar la app y volver a abrirla.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sobrevive al giro, pero **no** a que se cierre la app: para eso hay que guardar los datos en el móvil, como en la UD3. *([UD2, apartado 6](../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad).)*

**18.** En una app de Android con Compose, una lista de módulos abre el detalle de cada uno, donde se eligen tres notas y se envía la valoración. Las notas que se están eligiendo solo las usa el detalle, y nada se pierde al girar el móvil. Une cada dato con dónde se guarda.

| | Dato | | Dónde se guarda |
|---|---|---|---|
| 1 | Las notas que se están eligiendo en el detalle | a | En la ruta: `detalle/{modulo}` |
| 2 | Todas las valoraciones enviadas | b | En `remember`, que se pierde al girar |
| 3 | Las pantallas abiertas (la pila) | c | En el `NavController` |
| 4 | El módulo del detalle que se abre | d | En `rememberSaveable` |
| | | e | En el ViewModel de la app, en un `StateFlow` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Lo que elige la persona en una pantalla, en `rememberSaveable`; el estado de la app, compartido entre pantallas, en el ViewModel. Nada del proyecto se guarda solo con `remember`. *([UD2, apartado 6](../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad).)*

**19.** Con esta función, `validarComentario("Mi número: 600-123-456")` devuelve `null`: el comentario se acepta.

```dart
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

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `(\d\s?){9}` pide nueve cifras seguidas, con un espacio entre ellas como mucho: los guiones cortan la secuencia en grupos de tres. La expresión describe una forma de texto. *([UD2, apartado 7](../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar).)*

**20.** Con esta función, `validarComentario("Escríbeme a ana@correo")` devuelve `Sin correos: la valoración es anónima`.

```dart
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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Devuelve `null`: `\S+@\S+\.\S+` pide un punto después de la arroba, y `ana@correo` no lo tiene. *([UD2, apartado 7](../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar).)*

**21.** En un formulario de Flutter, con un `Form` y un `TextFormField`, el texto lo guarda un `TextEditingController`, y `validate()` del `Form` llama al `validator` de cada campo y pinta sus errores.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Por eso, si se quita `validator: validarComentario`, `validate()` devuelve `true` y se acepta cualquier texto. *([UD2, apartado 7](../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar).)*

**22.** Con `Navigator.push`, la lista se destruye y el detalle ocupa su lugar; al volver, la lista se crea otra vez desde cero.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El detalle se pone **encima** de la pila y la lista sigue debajo, tal como estaba; `pop` quita el detalle y se ve otra vez. *([UD2, apartado 8](../UD2-aplicaciones-e-interfaces/apuntes.md#8-navegación-entre-pantallas).)*

**23.** Un móvil girado mide más de 600 de ancho; por eso una app que elige entre el diseño de móvil y el de tableta decide con el lado más corto de la pantalla, que no cambia al girar.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con el lado más corto, un Pixel 9 (412) es un móvil gire como gire, y una Pixel Tablet (800), una tableta. *([UD2, apartado 9](../UD2-aplicaciones-e-interfaces/apuntes.md#9-pantallas-de-distintos-tamaños).)*

**24.** Una app de Flutter tiene una lista de módulos y un detalle para valorar cada uno, y la lista muestra las valoraciones enviadas desde cualquier detalle. Para eso, cada detalle crea su propio objeto `Valoraciones` al abrirse.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Lo crea **una sola vez** el `State` de la pantalla principal, y se pasa el mismo a todos los detalles. Si cada detalle creara el suyo, las valoraciones se perderían al volver a la lista. *([UD2, apartado 2](../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan).)*

**25.** En una pantalla para valorar con tres notas y un comentario, el botón tiene `onPressed: completo ? _enviar : null`, donde `completo` es verdadero cuando las tres notas tienen valor, y `_enviar` valida el comentario. Así, **Enviar** está desactivado hasta que las tres notas tienen valor, y el comentario se valida al pulsarlo.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El botón tiene `onPressed: completo ? _enviar : null` (`enabled` en Compose), y `_enviar` llama a la validación. Cada comprobación va donde se puede hacer. *([UD2, apartado 7](../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar).)*
