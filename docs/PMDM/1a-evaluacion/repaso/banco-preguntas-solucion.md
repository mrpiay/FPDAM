# PMDM · Repaso · banco de preguntas · soluciones

Las 80 preguntas del [simulacro](banco-preguntas.md), con la respuesta correcta marcada y una breve explicación, con el enlace al apartado de los apuntes en que se apoya.

- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares ni del resto del examen. Conviene contestar aunque haya dudas: compensa en cuanto se acierta más de una de cada tres veces.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.

## Qué entra en cada examen

Las preguntas van por unidades. Cada examen parcial pregunta lo de su proyecto: las unidades que junta y sus miniapps.

| Examen | Semana del plan | Qué entra | Preguntas de este banco |
|---|---|---|---|
| **P1** | 6 | UD1 y UD2: `hola`, `estrellas`, `giro`, `formulario`, `navegacion` y `tableta`, y el proyecto 1 de `valora` (A1) | 1 a 30 (30 preguntas) |
| **P2** | 11 | UD3: `almacen`, `ajustes`, `descarga`, `sensores`, `ubicacion` y `aviso`, el proyecto 2 de `valora` (A2) y los apuntes de Bluetooth, mapas e instalar en un móvil real | 31 a 55 (25 preguntas) |
| **P3** | 14 | UD4: `sonido` (con su APK [*Android Package*] y Logcat), `animacion`, `camara` y `video`, el proyecto 3 de `valora` (A3: el APK, Logcat y la documentación) y los apuntes de convertir y procesar audio y vídeo | 56 a 80 (25 preguntas) |
| **F** | 15 | Toda la evaluación, UD1 a UD4, con los tres proyectos | 1 a 80 (80 preguntas) |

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

**5.** En `runApp(const MaterialApp(home: Text('Hola')))`, quitar `const` delante de `MaterialApp` es un error de compilación que `flutter analyze` marca en rojo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `flutter analyze` dice `No issues found!` y la app se ve igual. `const` solo dice que el widget no cambia nunca, para que Flutter lo cree una sola vez. *([UD1, apartado 3](../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter).)*

**6.** Con la app de Flutter en marcha, el *hot reload* vuelve a arrancar la app desde `main`, y lo que había en pantalla vuelve a su valor inicial.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Eso es el ***hot restart***. El *hot reload* compila solo lo que ha cambiado, lo mete en la app que ya funciona y vuelve a dibujar la pantalla sin cerrarla: el estado se conserva. *([UD1, apartado 5](../UD1-tecnologias-y-entornos/apuntes.md#5-el-flujo-de-trabajo).)*

**7.** Une cada cosa que se ve con lo que quiere decir.

| | Lo que se ve | | Qué quiere decir |
|---|---|---|---|
| 1 | `lib/main.dart:5:25: Error: Expected ';' after this.` | a | La app está compilada en modo de depuración |
| 2 | `FATAL EXCEPTION` en Logcat | b | La app está instalada en un móvil real |
| 3 | `[!]` en la salida de `flutter doctor` | c | Un error de compilación: falta un punto y coma |
| 4 | La cinta **DEBUG** arriba a la derecha de la app | d | Falta algo por instalar o configurar |
| | | e | Un error de ejecución: la app ha fallado mientras funcionaba |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Un error de compilación dice archivo, línea y columna, y qué espera el compilador; uno de ejecución sale con el código ya compilado. La cinta **DEBUG** no dice nada del dispositivo, solo del modo de compilación. *([UD1, apartado 6](../UD1-tecnologias-y-entornos/apuntes.md#6-leer-un-error).)*

**8.** Mientras el código tiene un error de compilación, en el emulador sigue la última versión que compiló bien.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La app no cambia hasta que el código vuelve a compilar. *([UD1, apartado 6](../UD1-tecnologias-y-entornos/apuntes.md#6-leer-un-error).)*

**9.** `minSdk = 24` quiere decir que la app se puede instalar en Android 7.0 y en las versiones más recientes, pero no en las anteriores.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `minSdk` es la versión de Android más antigua en la que se puede instalar, dada por su nivel de API (*Application Programming Interface*): 24 es Android 7.0. *([UD1, apartado 4](../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android).)*

**10.** Dos apps con el mismo `applicationId` pueden estar instaladas a la vez si una está hecha con Flutter y la otra con Android Studio.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El `applicationId` identifica la app en el móvil, sea cual sea la herramienta: con el mismo, la segunda sustituye a la primera. Por eso `hola-flutter` es `dam.hola_flutter` y `hola-android`, `dam.hola`. *([UD1, apartado 4](../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android).)*

---

## UD2 · Aplicaciones móviles e interfaces de usuario

**11.** En una interfaz declarativa, para que cambie el texto `Nota: 3`, se busca el `Text` en la pantalla y se le cambia el contenido.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* No se toca la pantalla: se cambia **el dato**, y Flutter o Compose vuelven a ejecutar `build` o la función `@Composable` y dibujan el resultado nuevo. *([UD2, apartado 1](../UD2-aplicaciones-e-interfaces/apuntes.md#1-la-interfaz-declarativa).)*

**12.** Con esta definición, el componente `Estrellas` guarda la nota elegida: al tocar una estrella, cambia su propia nota y se vuelve a dibujar.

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

**13.** Une cada pieza de Flutter con la que hace lo mismo en Compose.

| | Flutter | | Compose |
|---|---|---|---|
| 1 | `class Estrellas extends StatelessWidget` | a | `navController.popBackStack()` |
| 2 | `final ValueChanged<int> onChanged;` | b | `Modifier.clickable { … }` |
| 3 | `GestureDetector(onTap: …)` | c | `@Composable fun Estrellas(…)` |
| 4 | `setState(() => _nota = nueva);` | d | `nota = nueva`, con `var nota by remember { mutableStateOf(0) }` |
| | | e | `onChanged: (Int) -> Unit` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `popBackStack()` es de la navegación, y su pareja en Flutter sería `Navigator.pop`. *([UD2, apartado 2](../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan).)*

**14.** Una pantalla de Flutter con cinco estrellas escribe en la consola `toque: estrella N` al tocar la estrella N, y `pantalla: nota N` cada vez que se ejecuta su `build`. Si se cambia `setState(() => _nota = nueva);` por `_nota = nueva;`, al tocar la cuarta estrella sale en la consola `toque: estrella 4`, pero no `pantalla: nota 4`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `_nota` vale 4, pero nadie avisa a Flutter y `build` no se vuelve a ejecutar: el flujo se corta. `setState` une el cambio del dato con el redibujado. *([UD2, apartado 3](../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado).)*

**15.** Una pantalla de Flutter con cinco estrellas guarda la nota en un campo de su clase `State`, `int _nota = 0;`, y cada toque hace `setState(() => _nota = nueva);`. Si la línea `int _nota = 0;` se mueve dentro de `build`, al tocar la cuarta estrella `build` no se vuelve a ejecutar.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `setState` sí hace que `build` se vuelva a ejecutar (sale `pantalla: nota 0`), pero la variable se crea otra vez a 0 en cada `build`. El estado tiene que vivir en la clase `State`. *([UD2, apartado 3](../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado).)*

**16.** En Compose, sin `remember`, el estado creado con `mutableStateOf(0)` volvería a empezar en 0 cada vez que se vuelve a ejecutar la función.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `remember` conserva el valor entre recomposiciones. *([UD2, apartado 3](../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado).)*

**17.** Una pantalla de Flutter con cinco estrellas escribe `toque: estrella N` en la consola al tocar la estrella N, justo antes de llamar a `setState`, y `pantalla: nota N` cada vez que se ejecuta su `build`. Al tocar la cuarta estrella, en la consola sale primero `pantalla: nota 4` y después `toque: estrella 4`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El orden es siempre el del flujo: primero el toque (`toque: estrella 4`) y después el dibujo con el valor nuevo (`pantalla: nota 4`). *([UD2, apartado 4](../UD2-aplicaciones-e-interfaces/apuntes.md#4-ver-el-flujo-en-la-consola).)*

**18.** Une cada momento con lo que se ejecuta.

| | Momento | | Lo que se ejecuta |
|---|---|---|---|
| 1 | Se abre la app (actividad de Android) | a | `onPause` y `onStop` |
| 2 | Se pulsa el botón de inicio con la app abierta (Android) | b | Solo `build`, en el mismo `State` |
| 3 | Se gira el móvil (Android) | c | `createState`, `initState` y `build` otra vez |
| 4 | Se gira el móvil (Flutter) | d | `onPause`, `onStop`, `onDestroy` y otra vez `onCreate`, `onStart` y `onResume` |
| | | e | `onCreate`, `onStart` y `onResume` |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* Al girar, Android destruye la actividad y crea otra; la de Flutter no se destruye (`configChanges`), y solo se vuelve a ejecutar `build`. `initState` solo se ejecuta una vez, al crear el `State`. *([UD2, apartado 5](../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla).)*

**19.** Una actividad de Android con Compose obtiene su ViewModel con `viewModel()`, y el ViewModel escribe `viewmodel: creado` en Logcat al crearse. Al girar el móvil sale otra vez `viewmodel: creado` en Logcat, porque la actividad nueva crea su propio ViewModel.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `viewModel()` devuelve **el mismo** ViewModel a la actividad nueva: por eso la nota se conserva. `viewmodel: creado` sale solo al abrir la app. *([UD2, apartado 6](../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad).)*

**20.** Un ViewModel conserva el estado al girar el móvil y también al cerrar la app y volver a abrirla.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sobrevive al giro, pero **no** a que se cierre la app: para eso hay que guardar los datos en el móvil, como en la UD3. *([UD2, apartado 6](../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad).)*

**21.** En una app de Android con Compose, una lista de módulos abre el detalle de cada uno, donde se eligen tres notas y se envía la valoración. Las notas que se están eligiendo solo las usa el detalle, y nada se pierde al girar el móvil. Une cada dato con dónde se guarda.

| | Dato | | Dónde se guarda |
|---|---|---|---|
| 1 | Las notas que se están eligiendo en el detalle | a | En la ruta: `detalle/{modulo}` |
| 2 | Todas las valoraciones enviadas | b | En `remember`, que se pierde al girar |
| 3 | Las pantallas abiertas (la pila) | c | En el `NavController` |
| 4 | El módulo del detalle que se abre | d | En `rememberSaveable` |
| | | e | En el ViewModel de la app, en un `StateFlow` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Lo que elige la persona en una pantalla, en `rememberSaveable`; el estado de la app, compartido entre pantallas, en el ViewModel. Nada del proyecto se guarda solo con `remember`. *([UD2, apartado 6](../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad).)*

**22.** Con esta función, `validarComentario("Mi número: 600-123-456")` devuelve `null`: el comentario se acepta.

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

**23.** Con esta función, `validarComentario("Escríbeme a ana@correo")` devuelve `Sin correos: la valoración es anónima`.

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

**24.** En un formulario de Flutter, con un `Form` y un `TextFormField`, el texto lo guarda un `TextEditingController`, y `validate()` del `Form` llama al `validator` de cada campo y pinta sus errores.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Por eso, si se quita `validator: validarComentario`, `validate()` devuelve `true` y se acepta cualquier texto. *([UD2, apartado 7](../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar).)*

**25.** En Compose, `OutlinedTextField` guarda él mismo el texto que se escribe, y la pantalla lo lee al enviar.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `OutlinedTextField` no guarda nada: muestra `value` y avisa con `onValueChange`. El texto y el error los guarda la pantalla en su estado. *([UD2, apartado 7](../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar).)*

**26.** Con `Navigator.push`, la lista se destruye y el detalle ocupa su lugar; al volver, la lista se crea otra vez desde cero.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El detalle se pone **encima** de la pila y la lista sigue debajo, tal como estaba; `pop` quita el detalle y se ve otra vez. *([UD2, apartado 8](../UD2-aplicaciones-e-interfaces/apuntes.md#8-navegación-entre-pantallas).)*

**27.** En Navigation Compose, si la ruta de `navigate("detalles/SI")` no coincide con ningún destino del `NavHost`, el compilador lo detecta.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Las rutas son textos: compila, y la app se cierra con una excepción al navegar, porque el `NavController` no encuentra el destino. Es un error de ejecución. *([UD2, apartado 8](../UD2-aplicaciones-e-interfaces/apuntes.md#8-navegación-entre-pantallas).)*

**28.** Un móvil girado mide más de 600 de ancho; por eso una app que elige entre el diseño de móvil y el de tableta decide con el lado más corto de la pantalla, que no cambia al girar.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con el lado más corto, un Pixel 9 (412) es un móvil gire como gire, y una Pixel Tablet (800), una tableta. *([UD2, apartado 9](../UD2-aplicaciones-e-interfaces/apuntes.md#9-pantallas-de-distintos-tamaños).)*

**29.** Una app de Flutter tiene una lista de módulos y un detalle para valorar cada uno, y la lista muestra las valoraciones enviadas desde cualquier detalle. Para eso, cada detalle crea su propio objeto `Valoraciones` al abrirse.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Lo crea **una sola vez** el `State` de la pantalla principal, y se pasa el mismo a todos los detalles. Si cada detalle creara el suyo, las valoraciones se perderían al volver a la lista. *([UD2, apartado 2](../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan).)*

**30.** En una pantalla para valorar con tres notas y un comentario, el botón tiene `onPressed: completo ? _enviar : null`, donde `completo` es verdadero cuando las tres notas tienen valor, y `_enviar` valida el comentario. Así, **Enviar** está desactivado hasta que las tres notas tienen valor, y el comentario se valida al pulsarlo.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El botón tiene `onPressed: completo ? _enviar : null` (`enabled` en Compose), y `_enviar` llama a la validación. Cada comprobación va donde se puede hacer. *([UD2, apartado 7](../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar).)*

---

## UD3 · Persistencia, conectividad y servicios del dispositivo móvil

**31.** Une cada cosa con dónde se guarda.

| | Qué se guarda | | Dónde |
|---|---|---|---|
| 1 | El peso de una nota, que tiene que seguir al cerrar la app | a | En un servidor, con un POST |
| 2 | Las valoraciones de todos los módulos | b | En un archivo |
| 3 | Una foto | c | En las preferencias (shared_preferences o DataStore) |
| 4 | La nota que se está eligiendo, mientras se usa la pantalla | d | En el estado de la pantalla, en memoria |
| | | e | En una base de datos (sqflite o Room) |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* Las preferencias, para unos pocos valores sueltos con su clave; la base de datos, para muchos registros con la misma forma; los archivos, para fotos y documentos. Lo que no tiene que seguir al cerrar la app basta con tenerlo en memoria. *([UD3, apartado 1](../UD3-persistencia-y-servicios/apuntes.md#1-lo-que-se-guarda-en-el-móvil).)*

**32.** Una app de Flutter guarda notas en SQLite con `sqflite` y dibuja la lista con lo que lee de la base de datos. Si después de `insertar` no se vuelven a leer las notas, la nota no se guarda en la base de datos.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se guarda, pero **no se ve** hasta que se vuelve a leer (al abrir otra vez la app sale `leer: [Comprar pan]`). El flujo es escribir, volver a leer y dibujar con lo leído. *([UD3, apartado 2](../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room).)*

**33.** En Room, la entidad (`@Entity`) es la tabla, el DAO (`@Dao`) tiene las operaciones y la base de datos (`@Database`) los une, con una sola instancia para toda la app.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Room escribe el SQL (*Structured Query Language*) repetitivo a partir de esas tres piezas, y genera su código al compilar con KSP (*Kotlin Symbol Processing*). *([UD3, apartado 2](../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room).)*

**34.** Una consulta de Room que devuelve un `Flow` avisa con la lista nueva cada vez que cambia la tabla, sin que haya que volver a llamarla.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En el ViewModel, `stateIn` lo convierte en un `StateFlow` que la pantalla lee con `collectAsState()`. En sqflite, en cambio, se vuelve a leer a mano. *([UD3, apartado 2](../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room).)*

**35.** Una app lee la clave `peso` de `shared_preferences` y, si no está, usa `?? 1`. La primera vez que se abre la app la clave `peso` todavía no existe, y la lectura da el valor por defecto: 1.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La lectura da `null` y la app usa `?? 1`. Al cerrar y volver a abrir, la clave ya existe y se lee lo guardado. *([UD3, apartado 3](../UD3-persistencia-y-servicios/apuntes.md#3-preferencias-shared_preferences-y-datastore).)*

**36.** Llamar a una función `suspend` de Room desde una función normal del ViewModel compila, pero congela la pantalla mientras espera.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* **No compila**: una función `suspend` solo se puede llamar desde una corrutina u otra función `suspend` (`can only be called from a coroutine or another suspend function`). Se llama dentro de `viewModelScope.launch { … }`. *([UD3, apartado 4](../UD3-persistencia-y-servicios/apuntes.md#4-lo-que-tarda-asincronía).)*

**37.** Una app descarga de un servidor el JSON de una evaluación. Mientras espera muestra `Cargando…`; con los datos, cuántas valoraciones hay y su media; y si algo falla, `Error:` y el motivo. Une cada situación con lo que muestra la pantalla.

| | Situación | | Lo que muestra |
|---|---|---|---|
| 1 | El servidor responde 200 con el JSON (*JavaScript Object Notation*) de la 1ª evaluación | a | `Error: sin conexión` |
| 2 | Se pide el JSON de la 3ª evaluación, que no existe | b | La app se cierra |
| 3 | El emulador está en modo avión | c | `Cargando…` |
| 4 | La respuesta todavía no ha llegado | d | `13 valoraciones, media 3.8` |
| | | e | `Error: código 404` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Son los tres estados de una descarga: cargando, datos y error. La app no se cierra en ninguno. *([UD3, apartado 5](../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json).)*

**38.** Una app de Flutter descarga con `http` el JSON de cada evaluación. Si la respuesta no es 200, `descargarNotas` lanza el motivo, y un `FutureBuilder` dibuja los datos o el error. Al pedir la 3ª evaluación, que no existe, la app se cierra con una excepción.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El servidor responde con el código 404, `descargarNotas` lanza el motivo y `FutureBuilder` dibuja el error: `Error: código 404`. *([UD3, apartado 5](../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json).)*

**39.** Retrofit necesita que la URL (*Uniform Resource Locator*) base termine en `/`; si no, lanza una excepción al crear el servicio, antes de hacer ninguna petición.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `IllegalArgumentException: baseUrl must end in /`. La URL base es la parte común de todas las direcciones, a la que se añade el archivo. *([UD3, apartado 5](../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json).)*

**40.** El permiso `INTERNET` es peligroso: la app lo pide con un diálogo la primera vez que descarga.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es un permiso **normal**: se declara en el manifiesto y se concede al instalar, sin preguntar. *([UD3, apartado 6](../UD3-persistencia-y-servicios/apuntes.md#6-permisos).)*

**41.** Con el móvil quieto encima de la mesa, el módulo de la aceleración vale 0, porque no se mueve.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Quieto, el acelerómetro mide la **gravedad**: el módulo vale unos 9,8 m/s², 1 gravedad. *([UD3, apartado 7](../UD3-persistencia-y-servicios/apuntes.md#7-sensores).)*

**42.** Con esta función, `esSacudida(20, 10, 10)` es verdadero: el módulo pasa de 2,7 gravedades.

```dart
const umbral = 2.7;

bool esSacudida(double x, double y, double z) =>
    sqrt(x * x + y * y + z * z) / 9.80665 > umbral;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `√(400 + 100 + 100) = √600 ≈ 24,5`, que entre 9,8 son unas 2,5 gravedades: no llega a 2,7. `esSacudida(20, 15, 10)` sí lo pasa (unas 2,74). *([UD3, apartado 7](../UD3-persistencia-y-servicios/apuntes.md#7-sensores).)*

**43.** En una pantalla de Flutter que muestra los valores del acelerómetro, la suscripción al acelerómetro se cancela en `dispose`, para dejar de escuchar al salir de la pantalla y no gastar batería.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Se empieza a escuchar en `initState` y se cancela en `dispose`; en Compose, `DisposableEffect` registra al entrar y quita en `onDispose`. *([UD3, apartado 7](../UD3-persistencia-y-servicios/apuntes.md#7-sensores).)*

**44.** Une cada permiso con lo que es.

| | Permiso | | Qué es |
|---|---|---|---|
| 1 | `INTERNET` | a | La ubicación con la app cerrada |
| 2 | `ACCESS_COARSE_LOCATION` | b | Peligroso desde Android 13: avisar a la persona fuera de la app |
| 3 | `POST_NOTIFICATIONS` | c | Normal: se concede solo al instalar |
| 4 | `BLUETOOTH_SCAN` | d | Buscar dispositivos Bluetooth cercanos |
| | | e | Peligroso: la ubicación con una precisión de cientos de metros |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* La ubicación con la app cerrada es `ACCESS_BACKGROUND_LOCATION`, que se pide aparte y solo si hace falta. *([UD3, apartado 6](../UD3-persistencia-y-servicios/apuntes.md#6-permisos).)*

**45.** Desde Android 12, aunque la app pida la ubicación precisa y la aproximada, la persona puede dar solo la aproximada, y la app tiene que funcionar igual.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Por eso `ubicacion` comprueba solo el permiso de la aproximada: para medir la distancia al centro basta. *([UD3, apartado 8](../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación).)*

**46.** `adb emu geo fix -8.5446 42.8806` (adb, *Android Debug Bridge*) pone el emulador en la plaza del Obradoiro: primero va la longitud y después la latitud.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es el centro de `ubicacion` y de `valora`: latitud 42,8806 y longitud −8,5446. *([UD3, apartado 8](../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación).)*

**47.** Una app solo deja enviar una valoración desde el centro: calcula la distancia de la posición al centro y se queda con un sí o un no. Su tabla tiene el módulo, las tres notas y el comentario. Así, guarda en cada valoración la posición desde la que se envió, para poder comprobar después que se hizo desde el centro.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La posición no sale de `ComprobarCentro`: se calcula la distancia y se queda con un sí o un no. La tabla solo tiene el módulo, las tres notas y el comentario. Es la minimización de datos. *([UD3, apartado 8](../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación).)*

**48.** Una notificación programada con WorkManager llega aunque la app se haya cerrado, porque Android ejecuta el trabajo en segundo plano cuando toca.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Si la app estaba cerrada, Android la arranca sin pantalla, solo para ejecutar el trabajo (`doWork`). *([UD3, apartado 9](../UD3-persistencia-y-servicios/apuntes.md#9-notificaciones-y-segundo-plano).)*

**49.** Para que la música siga sonando con la app fuera de la vista, lo adecuado es WorkManager.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Algo largo que la persona **ve** que sigue es un **servicio de primer plano**, con su notificación visible. WorkManager es para lo que tiene que hacerse, aunque sea más tarde, como el recordatorio. *([UD3, apartado 9](../UD3-persistencia-y-servicios/apuntes.md#9-notificaciones-y-segundo-plano).)*

**50.** Una app calcula la media global de las valoraciones con un peso para cada una de las tres notas: cada nota cuenta tantas veces como su peso. Con una sola valoración de 4, 5 y 3 y los pesos 2, 1 y 1, la media global es 4,0.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada nota cuenta tantas veces como su peso: `(4·2 + 5 + 3) / 4 = 16 / 4 = 4,0`. Con los pesos 1, 1 y 1 también saldría 4,0; con 1, 3 y 1, 4,4. *([UD3, apartado 3](../UD3-persistencia-y-servicios/apuntes.md#3-preferencias-shared_preferences-y-datastore).)*

**51.** Una app que usa Bluetooth se puede probar entera en el emulador de Android Studio.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El emulador **no tiene Bluetooth**: para probarlo hacen falta dos dispositivos reales. *([UD3, apartado 10](../UD3-persistencia-y-servicios/apuntes.md#10-bluetooth).)*

**52.** Una pulsera de actividad, que envía pocos datos y tiene que gastar poca batería, usa Bluetooth de baja energía (BLE, *Bluetooth Low Energy*).

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **BLE** es para pocos datos con poco consumo (pulseras, sensores); el **clásico**, para mucho tráfico continuo, como el audio de unos auriculares. *([UD3, apartado 10](../UD3-persistencia-y-servicios/apuntes.md#10-bluetooth).)*

**53.** Une cada pieza de Bluetooth en Android con lo que es.

| | Pieza | | Qué es |
|---|---|---|---|
| 1 | `BluetoothAdapter` | a | Un dispositivo encontrado |
| 2 | `BluetoothDevice` | b | El permiso para buscar dispositivos |
| 3 | `BluetoothSocket` | c | El Bluetooth del móvil: si existe, si está encendido y cuáles están vinculados |
| 4 | `BLUETOOTH_SCAN` | d | El permiso para hacerse visible |
| | | e | El canal para enviar y recibir datos |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* Desde Android 12, buscar pide `BLUETOOTH_SCAN`, conectar con los vinculados `BLUETOOTH_CONNECT` y hacerse visible (la d) `BLUETOOTH_ADVERTISE`. *([UD3, apartado 10](../UD3-persistencia-y-servicios/apuntes.md#10-bluetooth).)*

**54.** Para mostrar un mapa en una app hace falta siempre una clave de API de Google.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La clave la pide el mapa de **Google** (Maps SDK for Android o `google_maps_flutter`). Hay alternativas libres con **OpenStreetMap**, como `osmdroid` (Android) o `flutter_map` (Flutter), sin clave de Google. *([UD3, apartado 11](../UD3-persistencia-y-servicios/apuntes.md#11-mapas).)*

**55.** Para instalar la app con ▶ en un móvil real conectado por USB (*Universal Serial Bus*), hay que activar en él las opciones de desarrollador y la depuración USB.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Las **opciones de desarrollador** se activan tocando siete veces el número de compilación, en los ajustes. Con la **depuración USB** activada, el móvil aparece en la lista de dispositivos de VS Code y de Android Studio. *([UD3, apartado 12](../UD3-persistencia-y-servicios/apuntes.md#12-instalar-la-app-en-un-móvil-real).)*

---

## UD4 · Desarrollo de aplicaciones multimedia

**56.** Une cada formato con aquello para lo que sirve.

| | Formato | | Para qué sirve |
|---|---|---|---|
| 1 | JPEG (*Joint Photographic Experts Group*) | a | Un contenedor de vídeo, con las imágenes y el sonido codificados dentro |
| 2 | PNG (*Portable Network Graphics*) | b | Un dibujo vectorial que se ve igual a cualquier tamaño |
| 3 | WAV (*Waveform Audio File Format*) | c | Una foto: con pérdida, pesa poco |
| 4 | MP4 (*MPEG-4 Part 14*) | d | Un sonido corto sin comprimir, que se reproduce sin decodificar |
| | | e | Un icono con transparencia, sin pérdida |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Ninguno de los cuatro es vectorial: JPEG y PNG son mapas de bits. *([UD4, apartado 1](../UD4-multimedia/apuntes.md#1-qué-es-una-aplicación-multimedia).)*

**57.** Al ampliar mucho una foto se ven sus píxeles; un dibujo vectorial, en cambio, se ve igual a cualquier tamaño.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una foto es un **mapa de bits**: una matriz de puntos (píxeles), cada uno con su color. Un dibujo **vectorial** guarda figuras, como líneas y curvas. *([UD4, apartado 1](../UD4-multimedia/apuntes.md#1-qué-es-una-aplicación-multimedia).)*

**58.** En Flutter, basta con poner `ding.wav` en la carpeta `assets` del proyecto para que entre en el APK.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Además, hay que **declararlo** en `pubspec.yaml`, en `flutter:` → `assets:`. Lo que no está declarado no entra en el APK, y al pedirlo sale `Unable to load asset`. *([UD4, apartado 2](../UD4-multimedia/apuntes.md#2-los-medios-de-la-app-assets-y-resraw).)*

**59.** En Android, `ding.wav` en `res/raw` se nombra en el código como `R.raw.ding`, y un nombre como `Ding-1.wav` no vale.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada archivo se convierte en un identificador de la clase `R`, así que el nombre solo puede llevar minúsculas, números y `_`. *([UD4, apartado 2](../UD4-multimedia/apuntes.md#2-los-medios-de-la-app-assets-y-resraw).)*

**60.** Un vídeo largo que reproduce la app conviene ponerlo en `assets` o en `res/raw`, para no tener que descargarlo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Todo lo que va en `assets` o `res/raw` **se empaqueta en el APK** y lo hace más grande. Está bien para sonidos cortos y vídeos de pocos segundos; la música y los vídeos largos se descargan de Internet (*streaming*). *([UD4, apartado 2](../UD4-multimedia/apuntes.md#2-los-medios-de-la-app-assets-y-resraw).)*

**61.** En una app que reproduce un sonido al pulsar un botón, la función que lanza el sonido espera a que termine antes de devolver el control a la pantalla.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Reproducir es asíncrono: la función termina enseguida, la pantalla se dibuja con `Sonando…` y el aviso de «terminado» llega después. *([UD4, apartado 3](../UD4-multimedia/apuntes.md#3-reproducir-un-sonido).)*

**62.** Une cada momento del ciclo de vida de `MediaPlayer` con lo que se usa.

| | Momento | | Lo que se usa |
|---|---|---|---|
| 1 | Crear el reproductor y cargar el archivo | a | `release()` |
| 2 | Empezar a sonar | b | `seekTo()` |
| 3 | Saber que ha acabado | c | `setOnCompletionListener { … }` |
| 4 | Liberarlo | d | `MediaPlayer.create(context, R.raw.ding)` |
| | | e | `start()` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `seekTo()` va a un punto del sonido, y en `sonido` no se usa. Después de `release()` el reproductor ya no se puede usar. *([UD4, apartado 3](../UD4-multimedia/apuntes.md#3-reproducir-un-sonido).)*

**63.** `SoundPool` es más adecuado que `MediaPlayer` para muchos efectos cortos que se repiten, como los de un juego.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Carga los sonidos una vez y los reproduce varias veces, incluso a la vez. Para un sonido de vez en cuando, `MediaPlayer` es más sencillo. *([UD4, apartado 3](../UD4-multimedia/apuntes.md#3-reproducir-un-sonido).)*

**64.** En una animación implícita hay que decir en el código cuándo empieza y cuándo acaba.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Solo se cambia el **valor final** (un estado), y el sistema dibuja los intermedios. Lo de decir cuándo empieza, se para o se repite es de las explícitas. *([UD4, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones).)*

**65.** Una pantalla de Flutter agranda un botón con `AnimatedScale` durante medio segundo cada vez que se pulsa. Durante ese medio segundo, el `build` de la pantalla se ejecuta en cada fotograma.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se ejecuta **una vez** por pulsación (una sola línea `pantalla:`), con el valor final; los fotogramas intermedios los dibuja `AnimatedScale`. *([UD4, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones).)*

**66.** Con una curva lineal, a la mitad del tiempo una estrella que crece de 1 a 2 va por 1,5.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Lineal es lo mismo en cada fotograma: a la mitad del tiempo, a la mitad del camino. *([UD4, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones).)*

**67.** Cuando una estrella escalada con `AnimatedScale` crece al doble, empuja hacia abajo el botón que tiene debajo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Escalar cambia cómo se dibuja, no el sitio que ocupa: el botón no se mueve, y la estrella puede taparlo. Por eso se le deja sitio alrededor. *([UD4, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones).)*

**68.** Una app de Android hace una foto abriendo la app de cámara del sistema con `TakePicturePreview`. Tiene que declarar y pedir el permiso `CAMERA`, porque hace una foto.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Pide la foto a la **app de cámara del sistema** (`TakePicturePreview`), que es quien usa la cámara. `CAMERA` hace falta con la cámara dentro de la app, con CameraX. *([UD4, apartado 5](../UD4-multimedia/apuntes.md#5-la-cámara-y-las-imágenes).)*

**69.** Una foto de 4000 × 3000 píxeles ocupa en memoria, como `Bitmap`, unos 48 MB.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* 12 millones de píxeles a 4 bytes cada uno. Por eso se reduce antes de mostrarla o guardarla. *([UD4, apartado 5](../UD4-multimedia/apuntes.md#5-la-cámara-y-las-imágenes).)*

**70.** Con `bitmap.compress(Bitmap.CompressFormat.JPEG, 80, salida)`, cuanto menor es la calidad, más pesa el archivo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Al revés: a menos calidad, **menos** peso y más defectos. *([UD4, apartado 5](../UD4-multimedia/apuntes.md#5-la-cámara-y-las-imágenes).)*

**71.** Une cada estado del vídeo con cómo se reconoce en Media3 (ExoPlayer).

| | Estado | | En Media3 |
|---|---|---|---|
| 1 | Preparando | a | `playerError != null` |
| 2 | En pausa | b | `isPlaying` |
| 3 | Terminado | c | `STATE_ENDED` |
| 4 | Error | d | `STATE_BUFFERING` (o `STATE_IDLE`) |
| | | e | `STATE_READY` y `!isPlaying` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `isPlaying` es el estado que falta, reproduciendo. En `estadoVideo`, el error se mira el primero, porque puede llegar en cualquier estado. *([UD4, apartado 6](../UD4-multimedia/apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores).)*

**72.** Si el reproductor de vídeo da un error (el archivo no está o no se puede decodificar), la app se cierra.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El error llega como **un estado más**, y la pantalla lo muestra: `Vídeo: error: …`. *([UD4, apartado 6](../UD4-multimedia/apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores).)*

**73.** En una app de Flutter que reproduce un vídeo con `video_player`, al acabar el vídeo llega primero el aviso de que ya no reproduce y después el de que ha terminado; la app tiene que funcionar con cualquier orden de avisos.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Por eso sale `vídeo: en pausa` justo antes de `vídeo: terminado`. *([UD4, apartado 6](../UD4-multimedia/apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores).)*

**74.** Media3 Transformer sirve para recortar un vídeo o pasarlo de H.265 a H.264, y escribe el resultado en un archivo.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Hace las dos cosas, procesar y convertir, y avisa al terminar o con un error. Tarda: se hace fuera del hilo principal. *([UD4, apartado 7](../UD4-multimedia/apuntes.md#7-convertir-y-procesar-audio-y-vídeo).)*

**75.** Grabar sonido con `MediaRecorder` necesita el permiso `RECORD_AUDIO`, que es peligroso.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Se elige la fuente, el formato de salida y el códec, se prepara (`prepare`), se graba (`start`) y se para (`stop`). `RECORD_AUDIO`, y `CAMERA` para el vídeo, son permisos **peligrosos**. *([UD4, apartado 7](../UD4-multimedia/apuntes.md#7-convertir-y-procesar-audio-y-vídeo).)*

**76.** El APK de depuración se firma con una clave propia que hay que guardar, porque sin ella no se puede actualizar la app.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Esa es la clave del de **publicación**. El de depuración se firma solo, con una clave de depuración que Android Studio crea en el ordenador. *([UD4, apartado 8](../UD4-multimedia/apuntes.md#8-generar-el-apk).)*

**77.** Une cada orden con lo que hace.

| | Orden | | Qué hace |
|---|---|---|---|
| 1 | `flutter build apk --debug` | a | Instala el APK en el móvil o el emulador, reemplazando la app que hubiera |
| 2 | `.\gradlew.bat assembleDebug` | b | Genera el APK de depuración de un proyecto de Android |
| 3 | `adb install -r app-debug.apk` | c | Borra lo que hay en Logcat |
| 4 | `adb logcat -c` | d | Genera el AAB (*Android App Bundle*) para publicar en Google Play |
| | | e | Genera el APK de depuración de un proyecto de Flutter |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Las dos primeras dejan un `app-debug.apk`, cada una en su carpeta, y se instala con `adb install`. El AAB (la d) es el formato para Google Play, y se firma con la clave propia de publicación. *([UD4, apartado 8](../UD4-multimedia/apuntes.md#8-generar-el-apk) y [apartado 9](../UD4-multimedia/apuntes.md#9-depurar-logcat).)*

**78.** Une cada cosa que se quiere ver en Logcat con cómo se consigue.

| | Lo que se quiere | | Cómo |
|---|---|---|---|
| 1 | Solo los mensajes de la app, en Android Studio | a | `adb logcat -d` |
| 2 | Solo los errores, en la terminal | b | `adb logcat -s flutter` |
| 3 | Lo que hay, y que la orden termine | c | `adb logcat -c` |
| 4 | Solo los `debugPrint` de Flutter, en la terminal | d | `package:mine` |
| | | e | `adb logcat *:E` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `adb logcat -c` borra lo que hay: se usa antes de empezar, para ver solo lo nuevo. *([UD4, apartado 9](../UD4-multimedia/apuntes.md#9-depurar-logcat).)*

**79.** En una pantalla para valorar, **Enviar** va dentro de un widget `Crecer` con `grande: activo`, y `activo` es verdadero con las tres notas elegidas y después de comprobar que se está en el centro. Así, **Enviar** crece cuando se activa: con las tres notas elegidas y después de comprobar que se está en el centro.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `BotonEnviar` pone el botón dentro de `Crecer` con `grande: activo`; al enviar, las notas vuelven a 0, se desactiva y vuelve a su tamaño. *([UD4, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones).)*

**80.** En el código, `// libera el reproductor: ya no hace falta` es mejor comentario que `// llama a release`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Los comentarios dicen **por qué** se hace algo, no lo que ya se lee en el código. *([UD4, apartado 10](../UD4-multimedia/apuntes.md#10-documentar).)*
