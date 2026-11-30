# PMDM · UD4 · Desarrollo de aplicaciones multimedia

Lo mínimo que hace falta para las miniapps de la unidad y para cerrar el proyecto 3: qué es una aplicación multimedia y de dónde salen sus medios (apartados 1 y 2); cómo se reproduce un sonido ([`sonido`](miniapps/01-sonido.md), 3); qué es una animación implícita ([`animacion`](miniapps/02-animacion.md), 4); cómo se hace una foto, se convierte a JPEG (*Joint Photographic Experts Group*) y se muestra ([`camara`](miniapps/03-camara.md), 5); cómo se reproduce un vídeo y se siguen sus estados, eventos y errores ([`video`](miniapps/04-video.md), 6). La conversión y el procesado de audio y vídeo (7) se estudian solo aquí. Generar el APK (*Android Package*; 8), depurar con Logcat (9) y documentar (10) se hacen en el [proyecto 3](../proyectos/3-valora/guia.md).

---

## 1. Qué es una aplicación multimedia

**En una frase:** una aplicación multimedia usa, además de texto, **imagen, sonido, vídeo o animación**, y con cada uno de esos medios hace una o varias de estas cuatro cosas: **capturarlo, guardarlo, procesarlo o reproducirlo**.

- **Los medios y sus formatos.** Un formato es la forma de guardar el medio en un archivo:
  - **imagen**: **JPEG** (con pérdida: pesa poco y sirve para fotos), **PNG** (*Portable Network Graphics*; sin pérdida y con transparencia: iconos y dibujos), **WebP** (los dos modos);
  - **audio**: **WAV** (*Waveform Audio File Format*; PCM, *Pulse Code Modulation*, sin comprimir: pesa mucho, pero se reproduce sin decodificar), **MP3**, **AAC** (*Advanced Audio Coding*) y **Ogg** (comprimidos);
  - **vídeo**: un **contenedor** (**MP4**, **WebM**) que lleva dentro las imágenes y el sonido codificados con un **códec** (H.264 o H.265, VP8 o VP9, AV1 [*AOMedia Video 1*]). El reproductor abre el contenedor y decodifica cada pista con su códec.
- **Las cuatro operaciones:**
  - **capturar**: la cámara (fotos y vídeo) y el micrófono (sonido);
  - **guardar**: en la carpeta privada de la app o en la galería compartida del móvil (apartado 5);
  - **procesar y convertir**: reducir una foto, girarla, pasarla a otro formato, recortar un vídeo (apartados 5 y 7);
  - **reproducir**: sonar, mostrar, poner en marcha un vídeo o una animación.
- **Mapa de bits y vectorial.** Una foto es un **mapa de bits**: una matriz de puntos (píxeles), cada uno con su color; al ampliarla se ven los píxeles. Un dibujo **vectorial** guarda figuras (líneas, curvas) y se ve igual a cualquier tamaño.

| Operación | Android | Flutter |
|---|---|---|
| Sonido corto | `MediaPlayer` (o `SoundPool`, para muchos efectos) | audioplayers |
| Animación | Compose: `animate…AsState` | Widgets `Animated…` |
| Foto con la cámara del sistema | `ActivityResultContracts.TakePicturePreview` | image_picker |
| Cámara dentro de la app | CameraX | camera |
| Imagen en memoria y a JPEG | `Bitmap`, `BitmapFactory`, `compress` | image_picker (`maxWidth`, `imageQuality`) |
| Vídeo | Media3 (ExoPlayer) | video_player |
| Convertir audio y vídeo | Media3 Transformer | Paquetes de terceros |

---

## 2. Los medios de la app: assets y res/raw

**En una frase:** un sonido o un vídeo que la app trae de serie se pone en una carpeta del proyecto, se **empaqueta dentro del APK** y se abre por su nombre.

- **En Flutter**, la carpeta `assets` del proyecto, y cada archivo **se declara** en `pubspec.yaml`, en la sección `flutter:` → `assets:`. Lo que no está declarado no entra en el APK, y al abrirlo da un error de que no se encuentra.
- **En Android**, la carpeta **`res/raw`** de `app/src/main`. Cada archivo se convierte en un identificador de la clase `R`: `ding.wav` es **`R.raw.ding`**. Por eso los nombres solo pueden llevar minúsculas, números y `_`, sin extensión en el identificador.
- **Lo que pesan cuenta:** todo lo que va en `assets` o `res/raw` hace más grande el APK. Para sonidos cortos y vídeos de pocos segundos está bien; la música y los vídeos largos se descargan de Internet (*streaming*: se reproduce mientras llega, sin esperar a tener el archivo entero).

| | Flutter | Android |
|---|---|---|
| Carpeta | `assets/` | `app/src/main/res/raw/` |
| Hay que declararlo | Sí, en `pubspec.yaml` | No: basta con ponerlo en la carpeta |
| Cómo se nombra en el código | Por su ruta: `'ding.wav'`, `'assets/video.mp4'` | Por su identificador: `R.raw.ding` |

---

## 3. Reproducir un sonido

**En una frase:** un **reproductor** carga el archivo, suena y avisa con un **evento** cuando acaba; después hay que **liberarlo**, porque ocupa memoria y una parte del sistema de sonido.

- **El ciclo de vida de `MediaPlayer`** (Android), como estados por los que pasa:
  - **crearlo y prepararlo**: `MediaPlayer.create(context, R.raw.ding)` hace las dos cosas (lee el archivo y lo deja listo);
  - **reproducir**: `start()`; también `pause()`, `stop()` y `seekTo()` (ir a un punto);
  - **terminar**: al acabar, llama a la función que se le dio con **`setOnCompletionListener`**;
  - **liberar**: `release()`. Después ya no se puede usar.
- **`SoundPool`** es para **muchos efectos cortos** que se repiten (los de un juego): carga los sonidos una vez y los reproduce varias veces, incluso a la vez. Para un solo sonido de vez en cuando, `MediaPlayer` es más sencillo.
- **En Flutter**, **audioplayers**: un `AudioPlayer` reproduce con `play(AssetSource('ding.wav'))` y avisa al acabar con el `Stream` **`onPlayerComplete`**; `dispose()` lo libera.
- **Asincronía:** reproducir no bloquea la pantalla. La función que lanza el sonido termina enseguida, y el aviso de «terminado» llega después, como el de una descarga ([UD3, apartado 4](../UD3-persistencia-y-servicios/apuntes.md#4-lo-que-tarda-asincronía)).
- **En el emulador** el sonido sale por los altavoces del ordenador. Que haya sonado se comprueba con el aviso de «terminado» en la consola.

| | `MediaPlayer` (Android) | audioplayers (Flutter) |
|---|---|---|
| Crear | `MediaPlayer.create(context, R.raw.ding)` | `AudioPlayer()` |
| Sonar | `start()` | `play(AssetSource('ding.wav'))` |
| Aviso al acabar | `setOnCompletionListener { … }` | `onPlayerComplete.listen(…)` |
| Liberar | `release()` | `dispose()` |

---

## 4. Animaciones

**En una frase:** en una **animación implícita** solo se cambia el **valor final** (un tamaño, un color, una posición), y el sistema dibuja los valores intermedios durante un tiempo, fotograma a fotograma.

- **Fotogramas:** la pantalla se dibuja unas 60 veces por segundo. Una animación de medio segundo son unos 30 fotogramas, cada uno con un valor un poco más cerca del final.
- **La duración y la curva:** la duración dice cuánto tarda (500 ms); la **curva** (*easing*), cómo se reparte el cambio: **lineal** (lo mismo en cada fotograma; a la mitad del tiempo, a la mitad del camino) o con aceleración y frenada, que se ve más natural.
- **Implícita**, la de la miniapp: un estado (`grande`) decide el valor final, y al cambiar el estado empieza la animación. No hay que decir cuándo empieza ni cuándo acaba.
  - En **Flutter**, los widgets **`Animated…`**: `AnimatedScale` (tamaño), `AnimatedOpacity` (transparencia), `AnimatedContainer` (tamaño, color, márgenes). Reciben el valor final y la `duration`, y avisan al acabar con **`onEnd`**. `build` se ejecuta una vez con el valor final; los fotogramas intermedios los dibuja el widget.
  - En **Compose**, **`animateFloatAsState`** (y `animateDpAsState`, `animateColorAsState`…): devuelve un estado que va cambiando, fotograma a fotograma, hasta el valor final; **`tween(durationMillis, easing)`** da la duración y la curva, y **`finishedListener`** avisa al acabar. Lo que lee ese estado se vuelve a dibujar en cada fotograma.
- **Explícita:** la app controla la animación: cuándo empieza, se para, se repite o va hacia atrás (`AnimationController` en Flutter, `Animatable` o `rememberInfiniteTransition` en Compose). Hace falta para animaciones que se repiten o que siguen al dedo.
- **Escalar no mueve lo de alrededor:** `AnimatedScale` y `Modifier.scale` cambian cómo se dibuja, no el sitio que ocupa. Si algo crece al doble, se deja sitio alrededor para que no tape lo demás.

| | Flutter | Compose |
|---|---|---|
| El valor final | `scale: grande ? escala : 1` | `targetValue = if (grande) escala else 1f` |
| Duración y curva | `duration: Duration(milliseconds: 500)` (lineal) | `tween(durationMillis = 500, easing = LinearEasing)` |
| Aviso al acabar | `onEnd` | `finishedListener` |
| Qué se vuelve a dibujar en cada fotograma | Solo el widget animado | Lo que lee el estado animado |

---

## 5. La cámara y las imágenes

**En una frase:** la forma más sencilla de hacer una foto es pedírsela a la **app de cámara del sistema**; la app recibe la imagen como **mapa de bits** y la **convierte a JPEG** para guardarla en su carpeta.

- **Dos formas de usar la cámara:**
  - **la app de cámara del sistema**, con un *intent*: la app pide una foto, Android abre la cámara, la persona dispara y acepta, y la foto vuelve a la app. La app no necesita el permiso `CAMERA` (si no lo declara en el manifiesto), porque quien usa la cámara es la otra app;
  - **la cámara dentro de la app**, con **CameraX** (Android) o el paquete **camera** (Flutter): la app muestra la vista previa y decide cuándo disparar, con sus botones. Necesita el permiso **`CAMERA`**, que es peligroso ([UD3, apartado 6](../UD3-persistencia-y-servicios/apuntes.md#6-permisos)). Sirve para grabar vídeo o leer códigos.
- **En Compose**, el lanzador `rememberLauncherForActivityResult` con **`ActivityResultContracts.TakePicturePreview()`** abre la cámara y devuelve un **`Bitmap`** pequeño (una miniatura), o `null` si se cancela. Para la foto a tamaño completo se usa `TakePicture`, que la escribe en un archivo que hay que preparar antes.
- **En Flutter**, **image_picker**: `pickImage(source: ImageSource.camera)` abre la cámara y devuelve el archivo de la foto, o `null`. Con **`maxWidth`** la reduce y con **`imageQuality`** la guarda en JPEG con esa calidad.
- **`Bitmap`** es la imagen en memoria, píxel a píxel; **`BitmapFactory`** la crea a partir de un recurso, un archivo (`decodeFile`) o unos bytes. Una foto de 4000 × 3000 píxeles ocupa en memoria unos 48 MB (4 bytes por píxel): por eso se reduce antes de mostrarla o guardarla.
- **Convertir:** `bitmap.compress(Bitmap.CompressFormat.JPEG, 80, salida)` escribe el mapa de bits como JPEG con **calidad** 80 (de 0 a 100): a menos calidad, menos peso y más defectos. Con `PNG`, sin pérdida y más peso.
- **Procesar:** reducir (`Bitmap.createScaledBitmap`), recortar (`Bitmap.createBitmap` con un trozo) o girar (con una `Matrix`). Se hace antes de guardar, para guardar menos.
- **Dónde se guarda:**
  - en la **carpeta privada** de la app (`context.filesDir`, o la caché): solo la ve la app y se borra al desinstalarla;
  - en la **galería compartida** del móvil, con **`MediaStore`**, para que la vean las demás apps.
- **En el emulador**, la cámara trasera es una **escena virtual**: un escenario en 3D que sale en la foto.

| | `camara-android` | `camara-flutter` |
|---|---|---|
| Pedir la foto | `TakePicturePreview()`, con un lanzador | `ImagePicker().pickImage(source: ImageSource.camera)` |
| Qué llega | Un `Bitmap` pequeño (miniatura) | El archivo de la foto, ya reducido a 640 píxeles de ancho |
| Convertir a JPEG | `compress(JPEG, 80, …)` | `imageQuality: 80` |
| Leer el JPEG | `BitmapFactory.decodeFile` | `decodeImageFromList` (para saber el tamaño) e `Image.file` |

---

## 6. Reproducir vídeo: estados, eventos y errores

**En una frase:** el **reproductor** pasa por unos **estados** (preparando, listo, reproduciendo, terminado o error) y avisa con un **evento** cada vez que cambia; la pantalla escucha esos avisos y se dibuja según el estado.

- **Los estados**, en orden:
  1. **preparando**: abre el archivo, lee el contenedor y prepara el decodificador;
  2. **listo, en pausa**: puede empezar en cuanto se pida;
  3. **reproduciendo**;
  4. **terminado**: ha llegado al final. Para verlo otra vez, se vuelve al principio (`seekTo(0)`) y se reproduce;
  5. **error**, en cualquier momento: el archivo no existe, el formato no se puede decodificar, se corta la red. La app **no se cierra**: muestra el error, como con una descarga.
- **Media3 (ExoPlayer)** es el reproductor recomendado en Android: `ExoPlayer.Builder(context).build()` lo crea; `setMediaItem` le da el vídeo (un recurso, un archivo o una URL [*Uniform Resource Locator*]), `prepare()` lo carga, `play()` y `pause()`. Su estado es `playbackState` (`STATE_IDLE`, `STATE_BUFFERING`, `STATE_READY`, `STATE_ENDED`) junto con `isPlaying`; el error, `playerError` (una `PlaybackException`). Un **`Player.Listener`** recibe los cambios en `onEvents`. **`PlayerSurface`** (de media3-ui-compose) es la superficie de Compose donde se dibuja el vídeo. Al salir, **`release()`**.
- **En Flutter**, **video_player** (que en Android usa ExoPlayer por debajo): `VideoPlayerController.asset(…)` crea el reproductor, **`initialize()`** lo prepara, `play()` y `pause()`; su **`value`** (`isInitialized`, `isPlaying`, `isCompleted`, `hasError`) es el estado, y **`addListener`** avisa en cada cambio. El widget `VideoPlayer` lo dibuja, y `dispose()` lo libera.
- **Los eventos no siempre llegan en el orden que se espera:** al acabar, el reproductor puede avisar primero de que ya no reproduce (en pausa) y después de que ha terminado. La app tiene que funcionar con cualquier orden.
- **El libro** usa `VideoView` con un `MediaController` (los botones), y `MediaPlayer` con una `SurfaceView`: son las clases antiguas de Android, con el mismo ciclo de estados.
- **En el emulador de Android 17**, el decodificador de vídeo del emulador falla con las apps que declaran `targetSdk = 37` (sale `ERROR_CODE_DECODING_FAILED`): `video-android` declara `targetSdk = 36`.

| Estado | Media3 (ExoPlayer) | video_player |
|---|---|---|
| Preparando | `STATE_BUFFERING` (o `STATE_IDLE`) | `!isInitialized` |
| En pausa | `STATE_READY` y `!isPlaying` | `isInitialized` y `!isPlaying` |
| Reproduciendo | `isPlaying` | `isPlaying` |
| Terminado | `STATE_ENDED` | `isCompleted` |
| Error | `playerError != null` | `hasError` |
| Escuchar los cambios | `Player.Listener`, `onEvents` | `addListener` |

---

## 7. Convertir y procesar audio y vídeo

**En una frase:** **convertir** es pasar un medio de un formato a otro (un vídeo de H.265 a H.264, un WAV a AAC); **procesar** es cambiarlo (recortar, reducir, girar, quitar el sonido). Las dos cosas leen el medio, lo decodifican, lo cambian y lo vuelven a codificar.

- **Media3 Transformer** (Android) hace las dos cosas: se le da un `MediaItem` y lo que se quiere (recortar entre dos tiempos con `ClippingConfiguration`, cambiar la resolución, quitar el audio, otro códec), y escribe el resultado en un archivo, avisando al terminar o con un error. Tarda: se hace fuera del hilo principal y se muestra el progreso.
- **Grabar** sonido o vídeo se hace con **`MediaRecorder`** (o CameraX para el vídeo): se elige la fuente (micrófono, cámara), el formato de salida (MP4, 3GP) y el códec, se prepara (`prepare`), se graba (`start`) y se para (`stop`). Necesita el permiso **`RECORD_AUDIO`** (y `CAMERA` para el vídeo), que son peligrosos.
- **Pesa y tarda:** convertir un vídeo largo puede llevar minutos y gastar mucha batería. En un móvil se procesa lo justo (reducir la foto antes de enviarla); lo pesado se hace en un servidor.
- **En Flutter** no hay un paquete oficial para convertir vídeo; se usan paquetes de terceros o el código nativo de Android.

---

## 8. Generar el APK

**En una frase:** el **APK** (*Android Package*) es el archivo que se instala; el de **depuración** se genera con una orden y se firma solo, y se instala en cualquier móvil o emulador con `adb install` (adb, *Android Debug Bridge*).

- **Generarlo:**
  - Flutter: **`flutter build apk --debug`**, en la carpeta del proyecto. Deja `build\app\outputs\flutter-apk\app-debug.apk`;
  - Android: **`.\gradlew.bat assembleDebug`**, en la terminal de Android Studio. Deja `app\build\outputs\apk\debug\app-debug.apk`. **Gradle** es la herramienta que compila; `gradlew.bat` es su lanzador, que viene con el proyecto.
- **Qué lleva dentro:** el código compilado, los recursos (imágenes, `res/raw`, `assets`), el manifiesto y la **firma**. Es un zip: se puede abrir con *Build > Analyze APK…* en Android Studio.
- **Depuración y publicación:**
  - el APK de **depuración** (*debug*) se firma con una **clave de depuración** que Android Studio crea en el ordenador. Se puede instalar y depurar, pero no se publica;
  - el de **publicación** (*release*) se firma con una **clave propia**, que se crea una vez (un almacén de claves, *keystore*, con su contraseña) y se guarda: sin ella no se puede actualizar la app. Para Google Play se genera un **AAB** (*Android App Bundle*) en lugar de un APK ([UD3, apartado 12](../UD3-persistencia-y-servicios/apuntes.md#12-instalar-la-app-en-un-móvil-real)).
- **Instalarlo:** `adb install -r app-debug.apk` (`-r`, reemplazando la que hubiera). En un móvil real, con la depuración USB (*Universal Serial Bus*) activada, o copiando el APK al móvil.
- **Por qué pesa más el de Flutter:** el APK de depuración de Flutter lleva el motor de Flutter para varios tipos de procesador y lo necesario para el *hot reload*; el de publicación pesa mucho menos.

---

## 9. Depurar: Logcat

**En una frase:** **Logcat** es el registro de mensajes de todo el móvil; cada mensaje lleva una **etiqueta**, un **nivel** y el proceso que lo escribe, y se **filtra** para ver solo los de la app.

- **Escribir:** en Android, `Log.d("valora", "enviar: …")`: la etiqueta y el mensaje. En Flutter, `debugPrint("…")` escribe con la etiqueta **`flutter`**.
- **Los niveles**, de menos a más grave: **V** (*verbose*), **D** (*debug*), **I** (*info*), **W** (*warning*, aviso), **E** (*error*) y **A** (*assert*). `Log.d` es D; `Log.e`, E. Los errores de la app (una excepción que la cierra) salen con nivel E.
- **Filtrar:**
  - en la ventana **Logcat** de Android Studio: `tag:valora` (una etiqueta), `package:mine` (solo la app), `level:error` (de error para arriba); se pueden juntar: `package:mine level:error`;
  - en la terminal: **`adb logcat -s flutter`** (solo esa etiqueta), `adb logcat -d` (lo que hay y termina), `adb logcat -c` (lo borra).
- **Leer un error:** la **excepción** (su tipo y su mensaje) va en la primera línea; debajo, la **pila de llamadas** (`at …`), de la más reciente a la más antigua. La primera línea `at` con un archivo propio (`DetalleValora.kt:45`) dice dónde falló ([UD1, apartado 6](../UD1-tecnologias-y-entornos/apuntes.md#6-leer-un-error)).
- **Seguir el flujo:** si cada paso escribe un mensaje (como en todas las miniapps), Logcat muestra qué ha pasado y en qué orden; el paso que falta es donde se corta el flujo.
- **Puntos de interrupción** (*breakpoints*): un clic en el margen de una línea, y ejecutar con **Debug** (el insecto) en lugar de **Run**: la app se para en esa línea y se ven los valores de las variables. Con **Step Over** se avanza línea a línea.

| | Android Studio | Terminal (`adb`) |
|---|---|---|
| Solo los mensajes de la app | `package:mine` o `tag:valora` | `adb logcat -s valora` (Flutter: `-s flutter`) |
| Solo los errores | `level:error` | `adb logcat *:E` |
| Ver lo que hay y terminar | — | `adb logcat -d` |
| Borrarlo | El icono de la papelera | `adb logcat -c` |

---

## 10. Documentar

**En una frase:** la documentación de un proyecto dice **qué hace, cómo se ejecuta y cómo está hecho**, para que otra persona (o la misma, meses después) pueda usarlo y cambiarlo sin leer todo el código.

- **El `README.md`**, en la raíz del proyecto, en Markdown. Lo mínimo:
  - **qué hace** la app, en dos o tres frases;
  - **cómo se ejecuta** y **cómo se genera el APK**, con las órdenes exactas;
  - **la estructura**: cada archivo y qué hace;
  - **los permisos** que pide y **para qué**;
  - **cómo se ha probado**: las pruebas automáticas y lo que se ha comprobado a mano;
  - **cómo se depura**: la etiqueta de sus mensajes en Logcat.
- **Los comentarios en el código** dicen **por qué** se hace algo, no lo que ya se lee: `// libera el reproductor: ya no hace falta`, mejor que `// llama a release`.
- **Comentarios de documentación:** `///` en Dart y `/** … */` (KDoc) en Kotlin, encima de una clase o función. Los editores los muestran al pasar el ratón por encima, y herramientas como `dart doc` o Dokka generan con ellos una web de documentación.

---

## Dónde consultar

- **Síntesis**, *Programación multimedia y dispositivos móviles*: cap. 11 «Librerías multimedia en Android», apartados 11.1 «Introducción» (pág. 263), 11.2.4 «La clase BitMap» (pág. 266), 11.4 «Grabación/reproductor de audio» (pág. 272), con 11.4.1 «La clase SoundPool» (pág. 272) y 11.4.2 «La clase MediaPlayer» (pág. 274), 11.5 «Grabación/reproductor de vídeo» (pág. 277) y 11.6 «La clase MediaStore» (pág. 281). El libro usa Java y vistas XML (*Extensible Markup Language*): sirve para los conceptos; el código actual, en la documentación oficial (Media3, CameraX y las animaciones de Compose, en Android Developers).
- **McGraw-Hill**, *Programación multimedia y dispositivos móviles*: unidad 1, apartado «Actividades, ciclo de vida y depuración».
