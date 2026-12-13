# PMDM · UD4 · Desarrollo de aplicaciones multimedia

Lo mínimo que hace falta para las miniapps de la unidad y para el proyecto `valora`: qué es una aplicación multimedia y de dónde salen sus medios (apartados 1 y 2); cómo se reproduce un sonido ([`sonido`](actividades/A41-sonido.md), 3); qué es una animación implícita ([`animacion`](actividades/A42-animacion.md), 4); cómo se dibuja con `Canvas` y se reconocen los gestos táctiles ([`pizarra`](actividades/A43-canvas-y-gestos.md), 11 y 12); cómo se hace una foto, con la cámara del sistema y con CameraX, se convierte a JPEG (*Joint Photographic Experts Group*) y se muestra ([`camara`](actividades/A44-camara.md), 5); cómo se reproduce un vídeo y se siguen sus estados, eventos y errores ([`video`](actividades/A45-video.md), 6); y cómo se graba audio con el micrófono ([`grabadora`](actividades/A46-grabar-audio.md), 13). La conversión y el procesado de audio y vídeo (7) se estudian solo aquí. Generar el APK (*Android Package*; 8), depurar (9) y documentar (10) se practican en el proyecto `valora`, en la semana 12.

---

## 1. Qué es una aplicación multimedia

*Para la actividad: todas las de la unidad, de [A41 · `sonido`](actividades/A41-sonido.md) a [A46 · Grabar audio](actividades/A46-grabar-audio.md).*

**En una frase:** una aplicación multimedia usa, además de texto, **imagen, sonido, vídeo o animación**, y con cada uno de esos medios hace una o varias de estas cuatro cosas: **capturarlo, guardarlo, procesarlo o reproducirlo**.

- **Los medios y sus formatos.** Un formato es la forma de guardar el medio en un archivo:
  - **imagen**: **JPEG** (con pérdida: pesa poco y sirve para fotos), **PNG** (*Portable Network Graphics*; sin pérdida y con transparencia: iconos y dibujos), **WebP** (los dos modos);
  - **audio**: **WAV** (*Waveform Audio File Format*; PCM, *Pulse Code Modulation*, sin comprimir: pesa mucho, pero se reproduce sin decodificar), **MP3**, **AAC** (*Advanced Audio Coding*) y **Ogg** (comprimidos);
  - **vídeo**: un **contenedor** (**MP4**, **WebM**) que lleva dentro las imágenes y el sonido codificados con un **códec** (H.264 o H.265, VP8 o VP9, AV1 [*AOMedia Video 1*]). El reproductor abre el contenedor y decodifica cada pista con su códec. Un MP4 que solo lleva sonido suele tener la extensión `.m4a`.
- **Las cuatro operaciones:**
  - **capturar**: la cámara (fotos y vídeo) y el micrófono (sonido);
  - **guardar**: en la carpeta privada de la app o en la galería compartida del móvil (apartado 5);
  - **procesar y convertir**: reducir una foto, girarla, pasarla a otro formato, recortar un vídeo (apartados 5 y 7);
  - **reproducir**: sonar, mostrar, poner en marcha un vídeo o una animación.
- **Mapa de bits y vectorial.** Una foto es un **mapa de bits**: una matriz de puntos (píxeles), cada uno con su color; al ampliarla se ven los píxeles. Un dibujo **vectorial** guarda figuras (líneas, círculos, curvas) y se ve igual a cualquier tamaño (apartado 11).

| Operación | Android (Kotlin y Compose) |
|---|---|
| Sonido corto | `MediaPlayer` (o `SoundPool`, para muchos efectos) |
| Animación | `animate…AsState` |
| Dibujo vectorial | `Canvas`, con `drawLine`, `drawCircle` y `drawPath` |
| Gestos táctiles | `Modifier.pointerInput`, con `detectTapGestures` y `detectDragGestures` |
| Foto con la cámara del sistema | `ActivityResultContracts.TakePicturePreview` |
| Cámara dentro de la app | CameraX: `Preview`, `ImageCapture` y `PreviewView` |
| Imagen en memoria y a JPEG | `Bitmap`, `BitmapFactory`, `compress` |
| Vídeo | Media3 (ExoPlayer) |
| Grabar audio | `MediaRecorder` |
| Convertir audio y vídeo | Media3 Transformer |

---

## 2. Los medios de la app: assets y res/raw

*Para la actividad: [A41 · `sonido`](actividades/A41-sonido.md) y [A45 · `video`](actividades/A45-video.md).*

**En una frase:** un sonido o un vídeo que la app trae de serie se pone en una carpeta del proyecto, se **empaqueta dentro del APK** y se abre por su nombre.

- **`res/raw`**, en `app/src/main`, es la carpeta de los medios de la app. Cada archivo se convierte en un identificador de la clase `R`: `ding.wav` es **`R.raw.ding`**. Por eso los nombres solo pueden llevar minúsculas, números y `_`, sin extensión en el identificador. No hay que declararlo en ninguna parte: basta con ponerlo en la carpeta.
- **Se comprueba al compilar:** si el nombre está mal escrito (`R.raw.otro`), el proyecto no compila. Un medio que falta no puede fallar en el móvil.
- **`assets`**, en `app/src/main/assets`, es otra carpeta que también va en el APK. Sus archivos no tienen identificador: se abren por su ruta, con `context.assets.open("ding.wav")`, y se pueden organizar en subcarpetas. Las miniapps usan `res/raw`.
- **Lo que pesan cuenta:** todo lo que va en `res/raw` o `assets` hace más grande el APK. Para sonidos cortos y vídeos de pocos segundos está bien; la música y los vídeos largos se descargan de Internet (*streaming*: se reproduce mientras llega, sin esperar a tener el archivo entero).

| | `res/raw` | `assets` |
|---|---|---|
| Carpeta | `app/src/main/res/raw/` | `app/src/main/assets/` |
| Cómo se nombra en el código | Por su identificador: `R.raw.ding` | Por su ruta: `"ding.wav"` |
| Si el nombre está mal | Error al compilar | Error al ejecutar, al abrirlo |
| Subcarpetas | No | Sí |

---

## 3. Reproducir un sonido

*Para la actividad: [A41 · `sonido`](actividades/A41-sonido.md), y la reproducción de la grabación en [A46 · Grabar audio](actividades/A46-grabar-audio.md).*

**En una frase:** un **reproductor** carga el archivo, suena y avisa con un **evento** cuando acaba; después hay que **liberarlo**, porque ocupa memoria y una parte del sistema de sonido.

- **El ciclo de vida de `MediaPlayer`**, como estados por los que pasa:
  - **crearlo y prepararlo**: `MediaPlayer.create(context, R.raw.ding)` hace las dos cosas (lee el archivo y lo deja listo). Para un archivo, como una grabación, se crea con `MediaPlayer()`, se le da el archivo con `setDataSource(ruta)` y se prepara con `prepare()`;
  - **reproducir**: `start()`; también `pause()`, `stop()` y `seekTo()` (ir a un punto);
  - **terminar**: al acabar, llama a la función que se le dio con **`setOnCompletionListener`**;
  - **liberar**: `release()`. Después ya no se puede usar.
- **`SoundPool`** es para **muchos efectos cortos** que se repiten (los de un juego): carga los sonidos una vez y los reproduce varias veces, incluso a la vez. Para un solo sonido de vez en cuando, `MediaPlayer` es más sencillo.
- **Asincronía:** reproducir no bloquea la pantalla. La función que lanza el sonido termina enseguida, y el aviso de «terminado» llega después, como el de una descarga ([UD3, apartado 4](../UD3-persistencia-y-servicios/apuntes.md#4-lo-que-tarda-asincronía)).
- **En el emulador** el sonido sale por los altavoces del ordenador. Que haya sonado entero se comprueba con el aviso de «terminado», que la app puede mostrar en pantalla.

| Paso | `MediaPlayer` |
|---|---|
| Crear y preparar, desde `res/raw` | `MediaPlayer.create(context, R.raw.ding)` |
| Crear y preparar, desde un archivo | `MediaPlayer()`, `setDataSource(ruta)` y `prepare()` |
| Sonar | `start()` |
| Aviso al acabar | `setOnCompletionListener { … }` |
| Liberar | `release()` |

---

## 4. Animaciones

*Para la actividad: [A42 · `animacion`](actividades/A42-animacion.md).*

**En una frase:** en una **animación implícita** solo se cambia el **valor final** (un tamaño, un color, una posición), y el sistema dibuja los valores intermedios durante un tiempo, fotograma a fotograma.

- **Fotogramas:** la pantalla se dibuja unas 60 veces por segundo. Una animación de medio segundo son unos 30 fotogramas, cada uno con un valor un poco más cerca del final.
- **La duración y la curva:** la duración dice cuánto tarda (500 ms); la **curva** (*easing*), cómo se reparte el cambio: **lineal** (lo mismo en cada fotograma; a la mitad del tiempo, a la mitad del camino) o con aceleración y frenada, que se ve más natural.
- **Implícita**, la de la miniapp: un estado (`grande`) decide el valor final, y al cambiar el estado empieza la animación. No hay que decir cuándo empieza ni cuándo acaba.
  - **`animateFloatAsState`** (y `animateDpAsState`, `animateColorAsState`…) devuelve un estado que va cambiando, fotograma a fotograma, hasta el valor final; **`tween(durationMillis, easing)`** da la duración y la curva, y **`finishedListener`** avisa al acabar. Lo que lee ese estado se vuelve a dibujar en cada fotograma; la pantalla que cambió el estado, no.
- **Explícita:** la app controla la animación: cuándo empieza, se para, se repite o va hacia atrás (`Animatable` o `rememberInfiniteTransition`). Hace falta para animaciones que se repiten o que siguen al dedo.
- **Escalar no mueve lo de alrededor:** `Modifier.scale` cambia cómo se dibuja, no el sitio que ocupa. Si algo crece al doble, se deja sitio alrededor para que no tape lo demás.

| | Compose |
|---|---|
| El valor final | `targetValue = if (grande) escala else 1f` |
| Duración y curva | `tween(durationMillis = 500, easing = LinearEasing)` |
| Aviso al acabar | `finishedListener` |
| Qué se vuelve a dibujar en cada fotograma | Lo que lee el estado animado |

---

## 5. La cámara y las imágenes

*Para la actividad: [A44 · `camara`](actividades/A44-camara.md).*

**En una frase:** la forma más sencilla de hacer una foto es pedírsela a la **app de cámara del sistema**; para tener la cámara dentro de la propia app se usa **CameraX**. En los dos casos, la app recibe la imagen como **mapa de bits** y la **convierte a JPEG** para guardarla en su carpeta.

- **Dos formas de usar la cámara:**
  - **la app de cámara del sistema**, con un *intent*: la app pide una foto, Android abre la cámara, la persona dispara y acepta, y la foto vuelve a la app. Si el manifiesto de la app no declara el permiso `CAMERA`, no lo necesita, porque quien usa la cámara es la otra app; si lo declara, Android exige que esté concedido también para esto;
  - **la cámara dentro de la app**, con **CameraX**: la app muestra la vista previa y decide cuándo disparar, con sus botones. Necesita el permiso **`CAMERA`**, que es peligroso ([UD3, apartado 6](../UD3-persistencia-y-servicios/apuntes.md#6-permisos)). Sirve también para grabar vídeo o leer códigos.
- **La cámara del sistema en Compose:** el lanzador `rememberLauncherForActivityResult` con **`ActivityResultContracts.TakePicturePreview()`** abre la cámara y devuelve un **`Bitmap`** pequeño (una miniatura), o `null` si se cancela. Para la foto a tamaño completo se usa `TakePicture`, que la escribe en un archivo que hay que preparar antes.
- **CameraX**, la biblioteca de Jetpack para la cámara, se reparte en partes: **camera-camera2** (habla con la cámara del móvil), **camera-lifecycle** (la abre y la cierra con el ciclo de vida) y **camera-view** (la vista de la vista previa). Se trabaja con **casos de uso**, cada uno una cosa que se hace con la cámara:
  - **`Preview`**, la vista previa; se dibuja en una **`PreviewView`**, que es una vista clásica de Android y se mete en Compose con **`AndroidView`**;
  - **`ImageCapture`**, las fotos: **`takePicture`** dispara y entrega la foto como **`ImageProxy`** (con `toBitmap()` pasa a `Bitmap`) o la escribe en un archivo; si falla, avisa con un error;
  - otros, como `ImageAnalysis` (analizar cada fotograma) y `VideoCapture` (grabar vídeo).

  **`ProcessCameraProvider`** da acceso a las cámaras, y **`bindToLifecycle(propietario, cámara, casos de uso…)`** une una cámara (`CameraSelector.DEFAULT_BACK_CAMERA`, la trasera) y sus casos de uso al **ciclo de vida** de la pantalla: la cámara se abre cuando se ve y se cierra sola cuando deja de verse.
- **La foto puede llegar girada:** el sensor de la cámara no siempre está en la misma posición que la pantalla. CameraX dice cuántos grados hay que girarla (`imageInfo.rotationDegrees`), y la app la gira antes de guardarla.
- **`Bitmap`** es la imagen en memoria, píxel a píxel; **`BitmapFactory`** la crea a partir de un recurso, un archivo (`decodeFile`) o unos bytes. Una foto de 4000 × 3000 píxeles ocupa en memoria unos 48 MB (4 bytes por píxel): por eso se reduce antes de mostrarla o guardarla.
- **Convertir:** `bitmap.compress(Bitmap.CompressFormat.JPEG, 80, salida)` escribe el mapa de bits como JPEG con **calidad** 80 (de 0 a 100): a menos calidad, menos peso y más defectos. Con `PNG`, sin pérdida y más peso.
- **Procesar:** reducir (`Bitmap.createScaledBitmap`), recortar (`Bitmap.createBitmap` con un trozo) o girar (`Bitmap.createBitmap` con una `Matrix` y `postRotate`). Se hace antes de guardar, para guardar menos y bien.
- **Dónde se guarda:**
  - en la **carpeta privada** de la app (`context.filesDir`, o la caché): solo la ve la app y se borra al desinstalarla;
  - en la **galería compartida** del móvil, con **`MediaStore`**, para que la vean las demás apps.
- **En el emulador**, la cámara trasera es una **escena virtual**: un escenario en 3D que sale en la vista previa y en la foto, y por el que se mueve con **Alt** y **W**, **A**, **S** y **D**.

| | La cámara del sistema | CameraX |
|---|---|---|
| Quién maneja la cámara | La app Cámara | La propia app |
| Permiso `CAMERA` | Solo si el manifiesto lo declara | Sí |
| Pedir la foto | `TakePicturePreview()`, con un lanzador | `takePicture`, con un `ImageCapture` |
| Qué llega | Un `Bitmap` pequeño (miniatura) | Un `ImageProxy` a tamaño completo, que puede llegar girado |
| Vista previa en la app | No | `Preview` en una `PreviewView`, con `AndroidView` |
| Convertir a JPEG | `compress(JPEG, 80, …)` | `compress(JPEG, 80, …)`, después de girarla |

---

## 6. Reproducir vídeo: estados, eventos y errores

*Para la actividad: [A45 · `video`](actividades/A45-video.md).*

**En una frase:** el **reproductor** pasa por unos **estados** (preparando, listo, reproduciendo, terminado o error) y avisa con un **evento** cada vez que cambia; la pantalla escucha esos avisos y se dibuja según el estado.

- **Los estados**, en orden:
  1. **preparando**: abre el archivo, lee el contenedor y prepara el decodificador;
  2. **listo, en pausa**: puede empezar en cuanto se pida;
  3. **reproduciendo**;
  4. **terminado**: ha llegado al final. Para verlo otra vez, se vuelve al principio (`seekTo(0)`) y se reproduce;
  5. **error**, en cualquier momento: el archivo no existe, el formato no se puede decodificar, se corta la red. La app **no se cierra**: muestra el error, como con una descarga.
- **Media3 (ExoPlayer)** es el reproductor recomendado en Android: `ExoPlayer.Builder(context).build()` lo crea; `setMediaItem` le da el vídeo (un recurso, un archivo o una URL [*Uniform Resource Locator*]), `prepare()` lo carga, `play()` y `pause()`. Su estado es `playbackState` (`STATE_IDLE`, `STATE_BUFFERING`, `STATE_READY`, `STATE_ENDED`) junto con `isPlaying`; el error, `playerError` (una `PlaybackException`). Un **`Player.Listener`** recibe los cambios en `onEvents`. **`PlayerSurface`** (de media3-ui-compose) es la superficie de Compose donde se dibuja el vídeo. Al salir, **`release()`**.
- **Los eventos no siempre llegan en el orden que se espera:** al acabar, un reproductor puede avisar primero de que ya no reproduce y después de que ha terminado. Por eso la app no cuenta avisos: en cada uno pregunta al reproductor por su estado entero y lo traduce a palabras.
- **El libro** usa `VideoView` con un `MediaController` (los botones), y `MediaPlayer` con una `SurfaceView`: son las clases antiguas de Android, con el mismo ciclo de estados.
- **En el emulador de Android 17**, el decodificador de vídeo del emulador falla con las apps que declaran `targetSdk = 37` (sale `ERROR_CODE_DECODING_FAILED`): `video` declara `targetSdk = 36`.

| Estado | Media3 (ExoPlayer) |
|---|---|
| Preparando | `STATE_BUFFERING` (o `STATE_IDLE`) |
| En pausa | `STATE_READY` y `!isPlaying` |
| Reproduciendo | `isPlaying` |
| Terminado | `STATE_ENDED` |
| Error | `playerError != null` |
| Escuchar los cambios | `Player.Listener`, `onEvents` |

---

## 7. Convertir y procesar audio y vídeo

*Para la actividad: ninguna; amplía [A45 · `video`](actividades/A45-video.md) y [A46 · Grabar audio](actividades/A46-grabar-audio.md), y se estudia solo aquí.*

**En una frase:** **convertir** es pasar un medio de un formato a otro (un vídeo de H.265 a H.264, un WAV a AAC); **procesar** es cambiarlo (recortar, reducir, girar, quitar el sonido). Las dos cosas leen el medio, lo decodifican, lo cambian y lo vuelven a codificar.

- **Media3 Transformer** (Android) hace las dos cosas: se le da un `MediaItem` y lo que se quiere (recortar entre dos tiempos con `ClippingConfiguration`, cambiar la resolución, quitar el audio, otro códec), y escribe el resultado en un archivo, avisando al terminar o con un error. Tarda: se hace fuera del hilo principal y se muestra el progreso.
- **Grabar** sonido o vídeo también es convertir: lo que entra por el micrófono o la cámara se codifica con un códec y se guarda en un contenedor. El sonido se graba con **`MediaRecorder`** (apartado 13); el vídeo, con `MediaRecorder` o con CameraX (`VideoCapture`), con el permiso `CAMERA` además de `RECORD_AUDIO`.
- **Pesa y tarda:** convertir un vídeo largo puede llevar minutos y gastar mucha batería. En un móvil se procesa lo justo (reducir la foto antes de enviarla); lo pesado se hace en un servidor.

---

## 8. Generar el APK

*Para la actividad: [proyecto valora, semana 12](../proyectos/valora/guia.md#semana-12--el-apk-logcat-y-la-documentación).*

**En una frase:** el **APK** (*Android Package*) es el archivo que se instala; el de **depuración** se genera con una orden y se firma solo, y se instala en cualquier móvil o emulador con `adb install` (adb, *Android Debug Bridge*).

- **Generarlo:** **`.\gradlew.bat assembleDebug`**, en la terminal de Android Studio, en la carpeta del proyecto. Deja `app\build\outputs\apk\debug\app-debug.apk`. **Gradle** es la herramienta que compila; `gradlew.bat` es su lanzador, que viene con el proyecto. Es lo mismo que hace ▶ antes de instalar la app.
- **Qué lleva dentro:** el código compilado, los recursos (imágenes, `res/raw`, `assets`), el manifiesto y la **firma**. Es un zip: se puede abrir con *Build > Analyze APK…* en Android Studio.
- **Depuración y publicación:**
  - el APK de **depuración** (*debug*) se firma con una **clave de depuración** que Android Studio crea en el ordenador. Se puede instalar y depurar, pero no se publica;
  - el de **publicación** (*release*) se firma con una **clave propia**, que se crea una vez (un almacén de claves, *keystore*, con su contraseña) y se guarda: sin ella no se puede actualizar la app. Para Google Play se genera un **AAB** (*Android App Bundle*), el formato de publicación, con el que la tienda genera un APK a medida de cada móvil.
- **Instalarlo:** `adb install -r app-debug.apk` (`-r`, reemplazando la que hubiera), con el emulador en marcha. La app aparece en el emulador como si se hubiera instalado con ▶.
- **Generarlo desde el menú:** *Build > Generate App Bundles or APKs > Generate APKs* hace lo mismo y lo deja en la misma carpeta.

---

## 9. Depurar: Logcat

*Para la actividad: [proyecto valora, semana 12](../proyectos/valora/guia.md#semana-12--el-apk-logcat-y-la-documentación).*

**En una frase:** **Logcat** es el registro de mensajes de todo el móvil; cada mensaje lleva una **etiqueta**, un **nivel** y el proceso que lo escribe, y se **filtra** para ver solo los de la app.

- **Escribir:** `Log.d("valora", "enviar: …")`: la etiqueta y el mensaje.
- **Los niveles**, de menos a más grave: **V** (*verbose*), **D** (*debug*), **I** (*info*), **W** (*warning*, aviso), **E** (*error*) y **A** (*assert*). `Log.d` es D; `Log.e`, E. Los errores de la app (una excepción que la cierra) salen con nivel E.
- **Filtrar:**
  - en la ventana **Logcat** de Android Studio: `tag:valora` (una etiqueta), `package:mine` (solo la app), `level:error` (de error para arriba); se pueden juntar: `package:mine level:error`;
  - en la terminal: **`adb logcat -s valora`** (solo esa etiqueta), `adb logcat -d` (lo que hay y termina), `adb logcat -c` (lo borra).
- **Leer un error:** la **excepción** (su tipo y su mensaje) va en la primera línea; debajo, la **pila de llamadas** (`at …`), de la más reciente a la más antigua. La primera línea `at` con un archivo propio (`DetalleValora.kt:45`) dice dónde falló ([UD1, apartado 5](../UD1-tecnologias-y-entornos/apuntes.md#5-leer-un-error)).
- **Seguir el flujo:** si cada paso de la app escribe un mensaje, Logcat muestra qué ha pasado y en qué orden; el paso que falta es donde se corta el flujo.
- **Puntos de interrupción** (*breakpoints*): un clic en el margen de una línea, y ejecutar con **Debug** (el insecto) en lugar de **Run**: la app se para en esa línea y se ven los valores de las variables. Con **Step Over** se avanza línea a línea.

| | Android Studio | Terminal (`adb`) |
|---|---|---|
| Solo los mensajes de la app | `package:mine` o `tag:valora` | `adb logcat -s valora` |
| Solo los errores | `level:error` | `adb logcat *:E` |
| Ver lo que hay y terminar | — | `adb logcat -d` |
| Borrarlo | El icono de la papelera | `adb logcat -c` |

---

## 10. Documentar

*Para la actividad: [proyecto valora, semana 12](../proyectos/valora/guia.md#semana-12--el-apk-logcat-y-la-documentación), y el proyecto integrado de la semana 13.*

**En una frase:** la documentación de un proyecto dice **qué hace, cómo se ejecuta y cómo está hecho**, para que otra persona (o la misma, meses después) pueda usarlo y cambiarlo sin leer todo el código.

- **El `README.md`**, en la raíz del proyecto, en Markdown. Lo mínimo:
  - **qué hace** la app, en dos o tres frases;
  - **cómo se ejecuta** y **cómo se genera el APK**, con las órdenes exactas;
  - **la estructura**: cada archivo y qué hace;
  - **los permisos** que pide y **para qué**;
  - **cómo se ha probado**: las pruebas automáticas y lo que se ha comprobado a mano;
  - **cómo se depura**: la etiqueta de sus mensajes (apartado 9).
- **Los comentarios en el código** dicen **por qué** se hace algo, no lo que ya se lee: `// libera el reproductor: ya no hace falta`, mejor que `// llama a release`.
- **Comentarios de documentación:** `/** … */` (KDoc), encima de una clase o función. Android Studio los muestra al pasar el ratón por encima, y herramientas como Dokka generan con ellos una web de documentación.

---

## 11. Dibujar con Canvas

*Para la actividad: [A43 · Canvas y gestos](actividades/A43-canvas-y-gestos.md).*

**En una frase:** un **`Canvas`** es una superficie en la que la app dibuja con órdenes (una línea, un círculo, una ruta), con un color y un grosor; es un dibujo **vectorial**, y se vuelve a dibujar entero cada vez que cambia lo que lee.

- **`Canvas(modifier) { … }`** es una pieza de Compose. Lo de las llaves se ejecuta cada vez que hay que dibujarla, y dentro (en su **`DrawScope`**) están las órdenes de dibujo y **`size`**, el tamaño de la superficie.
- **Las coordenadas** son píxeles desde la esquina de **arriba a la izquierda**: `x` crece hacia la derecha e `y` hacia abajo. Un punto es un **`Offset(x, y)`**.
- **Las órdenes básicas:**
  - **`drawLine(color, start, end, strokeWidth)`**: una línea recta de un punto a otro;
  - **`drawCircle(color, radius, center)`**: un círculo, relleno;
  - **`drawRect`**, **`drawArc`**, **`drawImage`** (un mapa de bits) y **`drawText`**: rectángulos, arcos, imágenes y texto;
  - **`drawPath(path, color, style)`**: una **ruta**, una figura hecha de tramos.
- **La ruta (`Path`)** se construye como si se moviera un lápiz: **`moveTo(x, y)`** lo lleva a un punto sin dibujar, **`lineTo(x, y)`** dibuja una recta hasta otro, y hay curvas (`quadraticTo`, `cubicTo`). Con **`style = Stroke(width, cap, join)`** se dibuja solo la línea, con su grosor y la forma de las puntas y las esquinas; sin `Stroke`, la figura se rellena.
- **El orden importa:** lo que se dibuja después queda encima.
- **Funciones de dibujo con nombre:** `fun DrawScope.dibujarPunto(…)` es una función que solo se puede llamar dentro de un `Canvas`, y por eso puede usar `size` y las órdenes de dibujo. Así el `Canvas` se lee de arriba abajo, una figura por línea.
- **Lo dibujado no se guarda:** el `Canvas` dibuja a partir del estado (por ejemplo, una lista de puntos). Para que cambie el dibujo, cambia el estado, y el `Canvas` se vuelve a dibujar con él.
- **El libro** dibuja en el método `onDraw` de una vista propia, con un `Canvas` y un pincel, **`Paint`**, que lleva el color, el grosor y el estilo. En Compose, el color y el estilo van en cada orden.

| | Compose |
|---|---|
| La superficie | `Canvas(modifier) { … }` |
| Su tamaño | `size.width` y `size.height` |
| Una línea | `drawLine(color, start, end, strokeWidth)` |
| Un círculo | `drawCircle(color, radius, center)` |
| Una ruta | `Path()`, `moveTo`, `lineTo` y `drawPath(path, color, style = Stroke(…))` |
| El pincel del libro (`Paint`) | El `color` y el `style` de cada orden |

---

## 12. La pantalla táctil y los gestos

*Para la actividad: [A43 · Canvas y gestos](actividades/A43-canvas-y-gestos.md).*

**En una frase:** cada vez que un dedo baja, se mueve o sube, la pieza que está debajo recibe un **evento** con la posición; un **detector de gestos** convierte esos eventos sueltos en un gesto con nombre (un toque, un arrastre, un pellizco).

- **Los eventos** de la pantalla táctil son tres: el dedo **baja**, se **mueve** y **sube**; cada uno con su posición y su momento. Con varios dedos (*multitouch*), cada uno es un **puntero** con su número.
- **`Modifier.pointerInput(clave) { … }`** recibe esos eventos sobre una pieza. Las posiciones son las de la propia pieza, en píxeles desde su esquina de arriba a la izquierda. Lo de las llaves se prepara una vez, al mostrarse la pieza, y otra vez si cambia la `clave`; con `Unit`, una sola vez.
- **Los detectores** de Compose, dentro de `pointerInput`:
  - **`detectTapGestures`**: el toque (`onTap`), la doble pulsación (`onDoubleTap`) y la pulsación larga (`onLongPress`), cada uno con su posición;
  - **`detectDragGestures`**: el arrastre. `onDragStart` recibe dónde empieza; la función del final, cada movimiento (`cambio.position` es la posición nueva); `onDragEnd`, al soltar;
  - **`detectTransformGestures`**: pellizcar para ampliar y girar con dos dedos.
- **Toque o arrastre:** el arrastre solo empieza cuando el dedo se ha movido una distancia mínima (en inglés, *touch slop*); por debajo, es un toque. Por eso dos detectores en la misma pieza no se confunden.
- **Más sencillo, si basta:** `Modifier.clickable` reconoce un toque sin posición, como el de un botón ([UD2, apartado 2](../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)).
- **En el emulador**, el ratón hace de dedo: un clic es un toque, y mover el ratón con el botón pulsado es arrastrar.
- **El libro** recibe los eventos en `onTouchEvent`, con un `MotionEvent` (`ACTION_DOWN`, `ACTION_MOVE`, `ACTION_UP`, `getX()`, `getY()`), y los gestos con la clase `GestureDetector`.

| Gesto | Compose | El libro (vistas clásicas) |
|---|---|---|
| Los eventos sueltos | `pointerInput` | `onTouchEvent` y `MotionEvent` |
| Un toque | `detectTapGestures(onTap = { … })` | `ACTION_DOWN` y `ACTION_UP` |
| Un arrastre | `detectDragGestures(…)` | `ACTION_MOVE` |
| Gestos con nombre | Los detectores `detect…Gestures` | `GestureDetector` |

---

## 13. Grabar audio

*Para la actividad: [A46 · Grabar audio](actividades/A46-grabar-audio.md).*

**En una frase:** un **grabador** (`MediaRecorder`) se configura (de dónde graba, en qué contenedor y con qué códec, y en qué archivo), se prepara, graba y, al parar, cierra el archivo y se libera; el micrófono necesita el permiso **`RECORD_AUDIO`**.

- **El ciclo de vida de `MediaRecorder`**, como estados por los que pasa, siempre en este orden:
  1. **crearlo**: `MediaRecorder(context)` desde Android 12 (API 31); `MediaRecorder()` en las versiones anteriores;
  2. **configurarlo**, en este orden: **`setAudioSource`** (de dónde: `MediaRecorder.AudioSource.MIC`, el micrófono), **`setOutputFormat`** (el contenedor: `MPEG_4`), **`setAudioEncoder`** (el códec: `AAC`) y **`setOutputFile`** (el archivo). En otro orden, da un `IllegalStateException`;
  3. **prepararlo**: `prepare()`;
  4. **grabar**: `start()`; también `pause()` y `resume()`;
  5. **parar**: `stop()`, que cierra el archivo. Si no se ha grabado nada, falla con un `RuntimeException`;
  6. **liberarlo**: `release()`, que deja el micrófono para otras apps.
- **El permiso `RECORD_AUDIO`** es **peligroso**: se declara en el manifiesto y se pide con un lanzador mientras se usa la app ([UD3, apartado 6](../UD3-persistencia-y-servicios/apuntes.md#6-permisos)).
- **Dónde se guarda:** en la **carpeta privada** de la app (`context.filesDir`), sin ningún permiso más. Un MP4 con sonido AAC lleva la extensión `.m4a` y se abre con cualquier reproductor.
- **Reproducir la grabación:** un `MediaPlayer` con `setDataSource(ruta)` y `prepare()` (apartado 3).
- **En el emulador**, el micrófono es el del ordenador, y llega apagado: se enciende en los controles extendidos (**⋯**) > **Microphone** > **Virtual microphone uses host audio input**, cada vez que se arranca el emulador.
- **El libro** graba en formato 3GP con el códec AMR (*Adaptive Multi-Rate*), pensados para la voz en los móviles antiguos; hoy se usa MP4 con AAC.

| Paso | `MediaRecorder` |
|---|---|
| Crear | `MediaRecorder(context)` (API 31 o más) o `MediaRecorder()` |
| De dónde | `setAudioSource(MediaRecorder.AudioSource.MIC)` |
| Contenedor y códec | `setOutputFormat(MPEG_4)` y `setAudioEncoder(AAC)` |
| Adónde | `setOutputFile(ruta)` |
| Grabar | `prepare()` y `start()` |
| Parar y liberar | `stop()` y `release()` |

---

## Dónde consultar

- **Síntesis**, *Programación multimedia y dispositivos móviles*: cap. 11 «Librerías multimedia en Android», apartados 11.1 «Introducción» (pág. 263), 11.2.4 «La clase BitMap» (pág. 266), 11.3 «Los dibujos en Android» (pág. 267), con 11.3.2 «La clase Canvas y la clase Paint» (pág. 268) y 11.3.3 «La clase Path» (pág. 271), 11.4 «Grabación/reproductor de audio» (pág. 272), con 11.4.1 «La clase SoundPool» (pág. 272), 11.4.2 «La clase MediaPlayer» (pág. 274) y 11.4.3 «La clase MediaRecorder» (pág. 276), 11.5 «Grabación/reproductor de vídeo» (pág. 277), 11.6 «La clase MediaStore» (pág. 281) y 11.7 «La pantalla táctil» (pág. 283), con 11.7.1 «Eventos de pantalla» (pág. 284) y 11.7.3 «Las gestures» (pág. 285). El libro usa Java y vistas XML (*Extensible Markup Language*): sirve para los conceptos; el código actual, en la documentación oficial (Media3, CameraX, los gráficos y los gestos de Compose y las animaciones de Compose, en Android Developers).
- **McGraw-Hill**, *Programación multimedia y dispositivos móviles*: unidad 1, apartado «Actividades, ciclo de vida y depuración».
