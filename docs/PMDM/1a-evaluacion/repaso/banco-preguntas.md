# PMDM · Repaso · banco de preguntas

80 preguntas del mismo tipo que las de los exámenes P1, P2, P3 y F, sobre los apuntes de la UD1 a la UD4, las miniapps y los tres proyectos de `valora`. Las respuestas, con su porqué, están en las [soluciones](banco-preguntas-solucion.md).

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**2.** Gradle es el entorno de desarrollo oficial de Android, donde se escribe y se edita el código Kotlin.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** Une cada herramienta con lo que es.

| | Herramienta | | Qué es |
|---|---|---|---|
| 1 | AVD (*Android Virtual Device*) | a | Busca errores y avisos en el código sin ejecutarlo |
| 2 | SDK (*Software Development Kit*) de Android | b | Un móvil Android que funciona dentro del ordenador |
| 3 | Gradle | c | Revisa el equipo y dice qué falta para usar Flutter |
| 4 | `flutter doctor` | d | Las bibliotecas y programas para compilar apps de Android e instalarlas |
| | | e | Compila el código, descarga las bibliotecas y genera el APK |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**4.** En un proyecto de Flutter, la carpeta `android` es un proyecto de Android completo, y al compilar el código de `lib` se mete en él.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**5.** En `runApp(const MaterialApp(home: Text('Hola')))`, quitar `const` delante de `MaterialApp` es un error de compilación que `flutter analyze` marca en rojo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**6.** Con la app de Flutter en marcha, el *hot reload* vuelve a arrancar la app desde `main`, y lo que había en pantalla vuelve a su valor inicial.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**7.** Une cada cosa que se ve con lo que quiere decir.

| | Lo que se ve | | Qué quiere decir |
|---|---|---|---|
| 1 | `lib/main.dart:5:25: Error: Expected ';' after this.` | a | La app está compilada en modo de depuración |
| 2 | `FATAL EXCEPTION` en Logcat | b | La app está instalada en un móvil real |
| 3 | `[!]` en la salida de `flutter doctor` | c | Un error de compilación: falta un punto y coma |
| 4 | La cinta **DEBUG** arriba a la derecha de la app | d | Falta algo por instalar o configurar |
| | | e | Un error de ejecución: la app ha fallado mientras funcionaba |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**8.** Mientras el código tiene un error de compilación, en el emulador sigue la última versión que compiló bien.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**9.** `minSdk = 24` quiere decir que la app se puede instalar en Android 7.0 y en las versiones más recientes, pero no en las anteriores.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** Dos apps con el mismo `applicationId` pueden estar instaladas a la vez si una está hecha con Flutter y la otra con Android Studio.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

---

## UD2 · Aplicaciones móviles e interfaces de usuario

**11.** En una interfaz declarativa, para que cambie el texto `Nota: 3`, se busca el `Text` en la pantalla y se le cambia el contenido.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**12.** Con esta definición, el componente `Estrellas` guarda la nota elegida: al tocar una estrella, cambia su propia nota y se vuelve a dibujar.

```dart
class Estrellas extends StatelessWidget {
  const Estrellas({super.key, required this.nota, required this.onChanged});

  final int nota;
  final ValueChanged<int> onChanged;
  …
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**13.** Une cada pieza de Flutter con la que hace lo mismo en Compose.

| | Flutter | | Compose |
|---|---|---|---|
| 1 | `class Estrellas extends StatelessWidget` | a | `navController.popBackStack()` |
| 2 | `final ValueChanged<int> onChanged;` | b | `Modifier.clickable { … }` |
| 3 | `GestureDetector(onTap: …)` | c | `@Composable fun Estrellas(…)` |
| 4 | `setState(() => _nota = nueva);` | d | `nota = nueva`, con `var nota by remember { mutableStateOf(0) }` |
| | | e | `onChanged: (Int) -> Unit` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**14.** Una pantalla de Flutter con cinco estrellas escribe en la consola `toque: estrella N` al tocar la estrella N, y `pantalla: nota N` cada vez que se ejecuta su `build`. Si se cambia `setState(() => _nota = nueva);` por `_nota = nueva;`, al tocar la cuarta estrella sale en la consola `toque: estrella 4`, pero no `pantalla: nota 4`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**15.** Una pantalla de Flutter con cinco estrellas guarda la nota en un campo de su clase `State`, `int _nota = 0;`, y cada toque hace `setState(() => _nota = nueva);`. Si la línea `int _nota = 0;` se mueve dentro de `build`, al tocar la cuarta estrella `build` no se vuelve a ejecutar.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**16.** En Compose, sin `remember`, el estado creado con `mutableStateOf(0)` volvería a empezar en 0 cada vez que se vuelve a ejecutar la función.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**17.** Una pantalla de Flutter con cinco estrellas escribe `toque: estrella N` en la consola al tocar la estrella N, justo antes de llamar a `setState`, y `pantalla: nota N` cada vez que se ejecuta su `build`. Al tocar la cuarta estrella, en la consola sale primero `pantalla: nota 4` y después `toque: estrella 4`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**18.** Une cada momento con lo que se ejecuta.

| | Momento | | Lo que se ejecuta |
|---|---|---|---|
| 1 | Se abre la app (actividad de Android) | a | `onPause` y `onStop` |
| 2 | Se pulsa el botón de inicio con la app abierta (Android) | b | Solo `build`, en el mismo `State` |
| 3 | Se gira el móvil (Android) | c | `createState`, `initState` y `build` otra vez |
| 4 | Se gira el móvil (Flutter) | d | `onPause`, `onStop`, `onDestroy` y otra vez `onCreate`, `onStart` y `onResume` |
| | | e | `onCreate`, `onStart` y `onResume` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**19.** Una actividad de Android con Compose obtiene su ViewModel con `viewModel()`, y el ViewModel escribe `viewmodel: creado` en Logcat al crearse. Al girar el móvil sale otra vez `viewmodel: creado` en Logcat, porque la actividad nueva crea su propio ViewModel.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**20.** Un ViewModel conserva el estado al girar el móvil y también al cerrar la app y volver a abrirla.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**21.** En una app de Android con Compose, una lista de módulos abre el detalle de cada uno, donde se eligen tres notas y se envía la valoración. Las notas que se están eligiendo solo las usa el detalle, y nada se pierde al girar el móvil. Une cada dato con dónde se guarda.

| | Dato | | Dónde se guarda |
|---|---|---|---|
| 1 | Las notas que se están eligiendo en el detalle | a | En la ruta: `detalle/{modulo}` |
| 2 | Todas las valoraciones enviadas | b | En `remember`, que se pierde al girar |
| 3 | Las pantallas abiertas (la pila) | c | En el `NavController` |
| 4 | El módulo del detalle que se abre | d | En `rememberSaveable` |
| | | e | En el ViewModel de la app, en un `StateFlow` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**24.** En un formulario de Flutter, con un `Form` y un `TextFormField`, el texto lo guarda un `TextEditingController`, y `validate()` del `Form` llama al `validator` de cada campo y pinta sus errores.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**25.** En Compose, `OutlinedTextField` guarda él mismo el texto que se escribe, y la pantalla lo lee al enviar.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**26.** Con `Navigator.push`, la lista se destruye y el detalle ocupa su lugar; al volver, la lista se crea otra vez desde cero.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**27.** En Navigation Compose, si la ruta de `navigate("detalles/SI")` no coincide con ningún destino del `NavHost`, el compilador lo detecta.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**28.** Un móvil girado mide más de 600 de ancho; por eso una app que elige entre el diseño de móvil y el de tableta decide con el lado más corto de la pantalla, que no cambia al girar.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**29.** Una app de Flutter tiene una lista de módulos y un detalle para valorar cada uno, y la lista muestra las valoraciones enviadas desde cualquier detalle. Para eso, cada detalle crea su propio objeto `Valoraciones` al abrirse.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**30.** En una pantalla para valorar con tres notas y un comentario, el botón tiene `onPressed: completo ? _enviar : null`, donde `completo` es verdadero cuando las tres notas tienen valor, y `_enviar` valida el comentario. Así, **Enviar** está desactivado hasta que las tres notas tienen valor, y el comentario se valida al pulsarlo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**32.** Una app de Flutter guarda notas en SQLite con `sqflite` y dibuja la lista con lo que lee de la base de datos. Si después de `insertar` no se vuelven a leer las notas, la nota no se guarda en la base de datos.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**33.** En Room, la entidad (`@Entity`) es la tabla, el DAO (`@Dao`) tiene las operaciones y la base de datos (`@Database`) los une, con una sola instancia para toda la app.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**34.** Una consulta de Room que devuelve un `Flow` avisa con la lista nueva cada vez que cambia la tabla, sin que haya que volver a llamarla.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**35.** Una app lee la clave `peso` de `shared_preferences` y, si no está, usa `?? 1`. La primera vez que se abre la app la clave `peso` todavía no existe, y la lectura da el valor por defecto: 1.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**36.** Llamar a una función `suspend` de Room desde una función normal del ViewModel compila, pero congela la pantalla mientras espera.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**37.** Una app descarga de un servidor el JSON de una evaluación. Mientras espera muestra `Cargando…`; con los datos, cuántas valoraciones hay y su media; y si algo falla, `Error:` y el motivo. Une cada situación con lo que muestra la pantalla.

| | Situación | | Lo que muestra |
|---|---|---|---|
| 1 | El servidor responde 200 con el JSON (*JavaScript Object Notation*) de la 1ª evaluación | a | `Error: sin conexión` |
| 2 | Se pide el JSON de la 3ª evaluación, que no existe | b | La app se cierra |
| 3 | El emulador está en modo avión | c | `Cargando…` |
| 4 | La respuesta todavía no ha llegado | d | `13 valoraciones, media 3.8` |
| | | e | `Error: código 404` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**38.** Una app de Flutter descarga con `http` el JSON de cada evaluación. Si la respuesta no es 200, `descargarNotas` lanza el motivo, y un `FutureBuilder` dibuja los datos o el error. Al pedir la 3ª evaluación, que no existe, la app se cierra con una excepción.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**39.** Retrofit necesita que la URL (*Uniform Resource Locator*) base termine en `/`; si no, lanza una excepción al crear el servicio, antes de hacer ninguna petición.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**40.** El permiso `INTERNET` es peligroso: la app lo pide con un diálogo la primera vez que descarga.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**41.** Con el móvil quieto encima de la mesa, el módulo de la aceleración vale 0, porque no se mueve.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**42.** Con esta función, `esSacudida(20, 10, 10)` es verdadero: el módulo pasa de 2,7 gravedades.

```dart
const umbral = 2.7;

bool esSacudida(double x, double y, double z) =>
    sqrt(x * x + y * y + z * z) / 9.80665 > umbral;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**43.** En una pantalla de Flutter que muestra los valores del acelerómetro, la suscripción al acelerómetro se cancela en `dispose`, para dejar de escuchar al salir de la pantalla y no gastar batería.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**44.** Une cada permiso con lo que es.

| | Permiso | | Qué es |
|---|---|---|---|
| 1 | `INTERNET` | a | La ubicación con la app cerrada |
| 2 | `ACCESS_COARSE_LOCATION` | b | Peligroso desde Android 13: avisar a la persona fuera de la app |
| 3 | `POST_NOTIFICATIONS` | c | Normal: se concede solo al instalar |
| 4 | `BLUETOOTH_SCAN` | d | Buscar dispositivos Bluetooth cercanos |
| | | e | Peligroso: la ubicación con una precisión de cientos de metros |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**45.** Desde Android 12, aunque la app pida la ubicación precisa y la aproximada, la persona puede dar solo la aproximada, y la app tiene que funcionar igual.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**46.** `adb emu geo fix -8.5446 42.8806` (adb, *Android Debug Bridge*) pone el emulador en la plaza del Obradoiro: primero va la longitud y después la latitud.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**47.** Una app solo deja enviar una valoración desde el centro: calcula la distancia de la posición al centro y se queda con un sí o un no. Su tabla tiene el módulo, las tres notas y el comentario. Así, guarda en cada valoración la posición desde la que se envió, para poder comprobar después que se hizo desde el centro.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**48.** Una notificación programada con WorkManager llega aunque la app se haya cerrado, porque Android ejecuta el trabajo en segundo plano cuando toca.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**49.** Para que la música siga sonando con la app fuera de la vista, lo adecuado es WorkManager.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**50.** Una app calcula la media global de las valoraciones con un peso para cada una de las tres notas: cada nota cuenta tantas veces como su peso. Con una sola valoración de 4, 5 y 3 y los pesos 2, 1 y 1, la media global es 4,0.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**51.** Una app que usa Bluetooth se puede probar entera en el emulador de Android Studio.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**52.** Una pulsera de actividad, que envía pocos datos y tiene que gastar poca batería, usa Bluetooth de baja energía (BLE, *Bluetooth Low Energy*).

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**53.** Une cada pieza de Bluetooth en Android con lo que es.

| | Pieza | | Qué es |
|---|---|---|---|
| 1 | `BluetoothAdapter` | a | Un dispositivo encontrado |
| 2 | `BluetoothDevice` | b | El permiso para buscar dispositivos |
| 3 | `BluetoothSocket` | c | El Bluetooth del móvil: si existe, si está encendido y cuáles están vinculados |
| 4 | `BLUETOOTH_SCAN` | d | El permiso para hacerse visible |
| | | e | El canal para enviar y recibir datos |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**54.** Para mostrar un mapa en una app hace falta siempre una clave de API de Google.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**55.** Para instalar la app con ▶ en un móvil real conectado por USB (*Universal Serial Bus*), hay que activar en él las opciones de desarrollador y la depuración USB.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**57.** Al ampliar mucho una foto se ven sus píxeles; un dibujo vectorial, en cambio, se ve igual a cualquier tamaño.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**58.** En Flutter, basta con poner `ding.wav` en la carpeta `assets` del proyecto para que entre en el APK.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**59.** En Android, `ding.wav` en `res/raw` se nombra en el código como `R.raw.ding`, y un nombre como `Ding-1.wav` no vale.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**60.** Un vídeo largo que reproduce la app conviene ponerlo en `assets` o en `res/raw`, para no tener que descargarlo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**61.** En una app que reproduce un sonido al pulsar un botón, la función que lanza el sonido espera a que termine antes de devolver el control a la pantalla.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**62.** Une cada momento del ciclo de vida de `MediaPlayer` con lo que se usa.

| | Momento | | Lo que se usa |
|---|---|---|---|
| 1 | Crear el reproductor y cargar el archivo | a | `release()` |
| 2 | Empezar a sonar | b | `seekTo()` |
| 3 | Saber que ha acabado | c | `setOnCompletionListener { … }` |
| 4 | Liberarlo | d | `MediaPlayer.create(context, R.raw.ding)` |
| | | e | `start()` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**63.** `SoundPool` es más adecuado que `MediaPlayer` para muchos efectos cortos que se repiten, como los de un juego.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**64.** En una animación implícita hay que decir en el código cuándo empieza y cuándo acaba.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**65.** Una pantalla de Flutter agranda un botón con `AnimatedScale` durante medio segundo cada vez que se pulsa. Durante ese medio segundo, el `build` de la pantalla se ejecuta en cada fotograma.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**66.** Con una curva lineal, a la mitad del tiempo una estrella que crece de 1 a 2 va por 1,5.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**67.** Cuando una estrella escalada con `AnimatedScale` crece al doble, empuja hacia abajo el botón que tiene debajo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**68.** Una app de Android hace una foto abriendo la app de cámara del sistema con `TakePicturePreview`. Tiene que declarar y pedir el permiso `CAMERA`, porque hace una foto.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**69.** Una foto de 4000 × 3000 píxeles ocupa en memoria, como `Bitmap`, unos 48 MB.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**70.** Con `bitmap.compress(Bitmap.CompressFormat.JPEG, 80, salida)`, cuanto menor es la calidad, más pesa el archivo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**71.** Une cada estado del vídeo con cómo se reconoce en Media3 (ExoPlayer).

| | Estado | | En Media3 |
|---|---|---|---|
| 1 | Preparando | a | `playerError != null` |
| 2 | En pausa | b | `isPlaying` |
| 3 | Terminado | c | `STATE_ENDED` |
| 4 | Error | d | `STATE_BUFFERING` (o `STATE_IDLE`) |
| | | e | `STATE_READY` y `!isPlaying` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**72.** Si el reproductor de vídeo da un error (el archivo no está o no se puede decodificar), la app se cierra.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**73.** En una app de Flutter que reproduce un vídeo con `video_player`, al acabar el vídeo llega primero el aviso de que ya no reproduce y después el de que ha terminado; la app tiene que funcionar con cualquier orden de avisos.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**74.** Media3 Transformer sirve para recortar un vídeo o pasarlo de H.265 a H.264, y escribe el resultado en un archivo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**75.** Grabar sonido con `MediaRecorder` necesita el permiso `RECORD_AUDIO`, que es peligroso.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**76.** El APK de depuración se firma con una clave propia que hay que guardar, porque sin ella no se puede actualizar la app.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**77.** Une cada orden con lo que hace.

| | Orden | | Qué hace |
|---|---|---|---|
| 1 | `flutter build apk --debug` | a | Instala el APK en el móvil o el emulador, reemplazando la app que hubiera |
| 2 | `.\gradlew.bat assembleDebug` | b | Genera el APK de depuración de un proyecto de Android |
| 3 | `adb install -r app-debug.apk` | c | Borra lo que hay en Logcat |
| 4 | `adb logcat -c` | d | Genera el AAB (*Android App Bundle*) para publicar en Google Play |
| | | e | Genera el APK de depuración de un proyecto de Flutter |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**78.** Une cada cosa que se quiere ver en Logcat con cómo se consigue.

| | Lo que se quiere | | Cómo |
|---|---|---|---|
| 1 | Solo los mensajes de la app, en Android Studio | a | `adb logcat -d` |
| 2 | Solo los errores, en la terminal | b | `adb logcat -s flutter` |
| 3 | Lo que hay, y que la orden termine | c | `adb logcat -c` |
| 4 | Solo los `debugPrint` de Flutter, en la terminal | d | `package:mine` |
| | | e | `adb logcat *:E` |

1 → ☐ &nbsp;&nbsp;&nbsp; 2 → ☐ &nbsp;&nbsp;&nbsp; 3 → ☐ &nbsp;&nbsp;&nbsp; 4 → ☐

**79.** En una pantalla para valorar, **Enviar** va dentro de un widget `Crecer` con `grande: activo`, y `activo` es verdadero con las tres notas elegidas y después de comprobar que se está en el centro. Así, **Enviar** crece cuando se activa: con las tres notas elegidas y después de comprobar que se está en el centro.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**80.** En el código, `// libera el reproductor: ya no hace falta` es mejor comentario que `// llama a release`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
