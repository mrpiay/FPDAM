# PMDM · Cuestionario C4 · soluciones

Las salidas de Flutter son las reales: las de Flutter 3.50.1 al hacer cada cambio sobre la copia del proyecto terminado, con las acciones que dice la pregunta. Lo demás sale del código de la copia, de las guías y de los apuntes.

## Cuestiones sobre las miniapps

### `sonido`

**1.** Parte de **`sonido-flutter`**, **sin ejecutar**. Lee `lib/main.dart` y `lib/sonido.dart`. Al abrir la app y pulsar **Sonar**, salen en la consola `pantalla: Listo`, `toque: sonar`, `pantalla: Sonando…`, `sonido: terminado` y `pantalla: Terminado`, en este orden. ¿Por qué `pantalla: Sonando…` sale antes que `sonido: terminado`, si `reproducirSonido` se llama dentro de `_sonar`? ¿Quién llama a la función que escribe `sonido: terminado`, y cuándo?

**Respuesta.** Porque reproducir es **asíncrono**: `reproducirSonido` crea el reproductor, se apunta al aviso de «terminado» (`onPlayerComplete.listen`) y empieza a sonar, y `_sonar` termina enseguida, sin esperar a que acabe el sonido. Al terminar `_sonar`, Flutter vuelve a ejecutar `build` por el `setState` (`pantalla: Sonando…`). Medio segundo después, cuando el sonido acaba, el **reproductor** avisa con un evento: llama a la función que se le dio en `listen`, que lo libera (`dispose`) y llama a `alTerminar`, la función de la pantalla, que escribe `sonido: terminado` y cambia el estado a `Terminado`. Es como una descarga: se pide, la pantalla sigue, y el resultado llega después ([apuntes, apartado 3](../UD4-multimedia/apuntes.md#3-reproducir-un-sonido)).

**2.** Parte de **`sonido-flutter`**. En `pubspec.yaml`, borra estas dos líneas de la sección `flutter:` (el archivo `assets/ding.wav` sigue en su carpeta):

```yaml
  assets:
    - assets/ding.wav
```

Para la app (**Stop**) y vuelve a pulsar **Run**: el *hot reload* no vuelve a empaquetar los medios. Pulsa **Sonar**. ¿Qué sale en la *Debug Console* y en qué estado se queda la pantalla? ¿Por qué no se encuentra un archivo que está en la carpeta? ¿Hace falta algo así en Android con `res/raw`?

**Respuesta.** Sale `Unhandled Exception: Unable to load asset: "assets/ding.wav"`, con la pila de llamadas debajo, y la pantalla se queda en `Sonando…`: el aviso de «terminado» no llega nunca. En Flutter, cada medio **se declara** en `pubspec.yaml`; lo que no está declarado **no entra en el APK** (*Android Package*), aunque esté en la carpeta del proyecto, y al pedirlo no se encuentra. En Android no se declara: basta con poner el archivo en `res/raw`, y se nombra por su identificador, `R.raw.ding`, que el compilador comprueba ([apuntes, apartado 2](../UD4-multimedia/apuntes.md#2-los-medios-de-la-app-assets-y-resraw)).

**3.** Parte de **`sonido-android`**, **sin ejecutar**. En `Sonido.kt`, ¿qué pasaría si se quitara `it.release()` del aviso de «terminado»? ¿Se oiría distinto? ¿Por qué cada pulsación crea un `MediaPlayer` nuevo, y qué clase se usa cuando hay muchos efectos cortos que se repiten?

**Respuesta.** Se oiría igual, y el aviso seguiría llegando. Pero cada pulsación crea un `MediaPlayer` (`MediaPlayer.create`) que, al acabar, se quedaría **sin liberar**, ocupando memoria y una parte del sistema de sonido; con muchas pulsaciones, se acumulan. Liberarlo con `release()` al terminar es el último paso de su ciclo de vida: crear y preparar, `start()`, el aviso de `setOnCompletionListener` y `release()`, después del cual ya no se puede usar. Crear uno cada vez es lo más sencillo para un sonido de vez en cuando; para muchos efectos cortos que se repiten, como en un juego, **`SoundPool`** los carga una vez y los reproduce las veces que haga falta, incluso a la vez ([apuntes, apartado 3](../UD4-multimedia/apuntes.md#3-reproducir-un-sonido)).

### `animacion`

**4.** Parte de **`animacion-flutter`**. Pulsa **Run**, pulsa **Crecer**, espera a que termine y pulsa **Encoger**. Copia lo que sale en la *Debug Console*. ¿Cuántas veces se ejecuta `build` en cada pulsación? ¿Quién dibuja los tamaños intermedios? ¿Quién escribe `animación: terminada`?

**Respuesta.** ```
pantalla: grande false
toque: crecer
pantalla: grande true
animación: terminada
toque: encoger
pantalla: grande false
animación: terminada
```

`build` se ejecuta **una vez** en cada pulsación (una línea `pantalla:`), con el valor final: `grande` en `true` y la escala final en 2, o en `false` y en 1. Los tamaños intermedios, unos 30 fotogramas en medio segundo, los dibuja `AnimatedScale` por su cuenta, sin volver a ejecutar `build` de la pantalla. Al llegar al valor final, `AnimatedScale` avisa con `onEnd`, que es la función `alTerminar` que recibe `Crecer`: ella escribe `animación: terminada`. Es una animación **implícita**: solo se cambia el valor final ([apuntes, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones)).

**5.** Parte de **`animacion-android`**. En `MainActivity.kt`, haz que la estrella crezca al triple:

```kotlin
            Crecer(grande = grande, escala = 3f, alTerminar = { Log.d("animacion", "animación: terminada") }) {
```

Pulsa ▶ y pulsa **Crecer**. ¿Se mueve el botón al crecer la estrella? ¿Por qué la estrella puede tapar el botón? ¿Qué habría que cambiar para que no lo tape?

**Respuesta.** El botón **no se mueve**: la estrella crece al triple y puede quedar por encima del botón. `Modifier.scale` (como `AnimatedScale` en Flutter) cambia **cómo se dibuja** la estrella, no el sitio que ocupa: para la columna, la estrella sigue midiendo lo mismo, y el botón sigue donde estaba. Por eso la miniapp la pone en una caja de 160 dp, con sitio para el doble; para el triple habría que dar más altura a esa caja (`Modifier.height(…)`) ([apuntes, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones)).

### `camara`

**6.** Parte de **`camara-flutter`**, **sin ejecutar**. Lee `_hacerFoto` en `lib/main.dart`. Con una foto ya hecha en pantalla, se pulsa **Hacer foto** y, en la app Cámara, se vuelve con «atrás» sin disparar. ¿Qué líneas salen en la consola? ¿Qué se ve en la pantalla? ¿Por qué no sale ninguna línea `pantalla:`?

**Respuesta.** Salen `toque: hacer foto` y `cámara: cancelada`. La pantalla sigue con la **foto anterior** y su texto (`JPEG de 640 × 853 píxeles, …`). `hacerFoto` devuelve `null` cuando no hay foto, y `_hacerFoto` escribe `cámara: cancelada` y termina con `return` **antes** de `setState`: el estado no cambia, Flutter no vuelve a ejecutar `build` y no sale `pantalla:`. Que la persona cancele es un caso normal, y la app lo trata sin cerrarse ([apuntes, apartado 5](../UD4-multimedia/apuntes.md#5-la-cámara-y-las-imágenes)).

**7.** Parte de **`camara-android`**, **sin ejecutar**. En `Foto.kt`, si se cambiara la conversión por

```kotlin
        foto.compress(Bitmap.CompressFormat.PNG, 80, salida)
```

¿pesaría más o menos el archivo? ¿Qué hace el número 80 con JPEG (*Joint Photographic Experts Group*), y por qué con PNG (*Portable Network Graphics*) no sirve? ¿Por qué `camara` no necesita el permiso `CAMERA`?

**Respuesta.** Pesaría **más**: PNG es un formato **sin pérdida**, que guarda cada píxel tal cual; JPEG es **con pérdida**: con calidad 80 (de 0 a 100) quita detalle que apenas se nota y pesa mucho menos, y a menos calidad, menos peso y más defectos. Por eso las fotos se guardan en JPEG y los iconos y dibujos, en PNG. Con PNG, el 80 no cuenta: al no perder nada, no hay calidad que elegir. `camara` no necesita `CAMERA` porque no usa la cámara ella misma: con `TakePicturePreview` se la pide a la **app de cámara del sistema**, que es quien la usa, y recibe la foto como `Bitmap`. La necesitaría con la cámara dentro de la app, con CameraX ([apuntes, apartados 1 y 5](../UD4-multimedia/apuntes.md#5-la-cámara-y-las-imágenes)).

### `video`

**8.** Parte de **`video-android`**, **sin ejecutar**. Lee la función `estadoVideo` de `EstadoVideo.kt`. ¿Qué texto devuelve en cada uno de estos casos, y por qué el error se mira el primero?

| | `estado` | `reproduciendo` | `error` |
|---|---|---|---|
| a | `Player.STATE_BUFFERING` | `false` | `null` |
| b | `Player.STATE_READY` | `false` | `null` |
| c | `Player.STATE_READY` | `true` | `null` |
| d | `Player.STATE_ENDED` | `false` | `null` |
| e | `Player.STATE_IDLE` | `false` | un error con `ERROR_CODE_DECODING_FAILED` |

**Respuesta.** a) `preparando…`; b) `en pausa`; c) `reproduciendo`; d) `terminado`; e) `error: ERROR_CODE_DECODING_FAILED`. El `when` mira las condiciones en orden y se queda con la primera que se cumple. El **error** va el primero porque puede llegar en cualquier estado, y es lo que más importa mostrar: un reproductor con error suele estar en `STATE_IDLE`, que sin esa comprobación saldría como `preparando…`. Después, `STATE_ENDED`; `isPlaying`, que solo es `true` reproduciendo; `STATE_READY` sin reproducir es «en pausa», y lo demás, «preparando…» ([apuntes, apartado 6](../UD4-multimedia/apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).

**9.** Parte de **`video-flutter`**, **sin ejecutar**. Al llegar al final del vídeo, en la consola salen `vídeo: en pausa` y justo después `vídeo: terminado`. ¿Por qué? ¿Qué tiene que hacer la app con el orden de los avisos? ¿Por qué el botón **Reproducir** no se puede pulsar mientras dice `preparando…`, y qué hace al pulsarlo con el vídeo terminado?

**Respuesta.** video_player avisa **primero** de que ha dejado de reproducir (`isPlaying` pasa a `false`, que `estadoVideo` lee como `en pausa`) y **después** de que ha terminado (`isCompleted`). Los eventos no siempre llegan en el orden que se espera, y la app tiene que funcionar con **cualquier orden**: por eso el oyente calcula el estado a partir del valor completo del reproductor cada vez, y solo cambia la pantalla si el texto es distinto. El botón tiene `onPressed: _video.value.isInitialized ? _alternar : null`: mientras el reproductor no está preparado, es `null` y el botón está desactivado. Con el vídeo terminado, `_alternar` vuelve al principio (`seekTo(Duration.zero)`) y lo reproduce otra vez ([apuntes, apartado 6](../UD4-multimedia/apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores)).

## Cuestiones sobre el proyecto 3 de `valora`

**10.** Parte del proyecto 3 terminado (descomprime `valora-3-terminado.zip` en `C:\dam\pmdm\c4\valora`), **sin ejecutar**. Lee `BotonEnviar` (`lib/boton_enviar.dart` y `BotonEnviar.kt`). En la consola del flujo de la guía, `animación: Enviar activo` sale después de `centro: a 0.0 km`, y no al elegir la tercera nota. ¿Por qué? ¿Cuándo sale `animación: Enviar inactivo`?

**Respuesta.** Porque **Enviar** se activa, y crece, cuando se cumplen **las dos cosas**: las tres notas elegidas **y** estar en el centro (`activo: completo && _enCentro`, en Flutter; `docente > 0 && materiales > 0 && clases > 0 && enCentro`, en Android). En el flujo, las notas se eligen antes de comprobar la ubicación, así que `activo` pasa a `true` al llegar `En el centro`; `Crecer` anima de 1 a 1,2 y, al terminar, avisa con `animación: Enviar activo`. Al enviar, las notas vuelven a 0, `activo` pasa a `false`, el botón se desactiva y **encoge**, y al terminar sale `animación: Enviar inactivo` ([apuntes, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones)).

**11.** ¿Con qué orden se genera el APK de depuración de `valora-flutter` y de `valora-android`, y dónde queda cada uno? ¿Cómo se instala sin **Run** ni ▶? ¿Por qué el de Flutter pesa unos 200 MB y el de Android, unos 14?

**Respuesta.** *([apuntes, apartado 8](../UD4-multimedia/apuntes.md#8-generar-el-apk))* En Flutter, `flutter build apk --debug`, que deja `build\app\outputs\flutter-apk\app-debug.apk`; en Android, `.\gradlew.bat assembleDebug` en la terminal de Android Studio, que deja `app\build\outputs\apk\debug\app-debug.apk`. Los dos se firman solos con la clave de depuración, y se instalan con `adb install -r` (adb, *Android Debug Bridge*) y la ruta del APK (`-r` sustituye la app que hubiera). El de depuración de Flutter lleva el **motor de Flutter** para varios tipos de procesador y lo necesario para el *hot reload*; el de publicación pesa mucho menos.

**12.** En el paso 8 de `sonido` y en el paso 4 del proyecto 3 se usan `adb logcat -c` y `adb logcat -d -s flutter`. ¿Qué hace cada opción? ¿Cómo se ven en Android Studio solo los mensajes de `valora-android`, y solo sus errores? Si la app se cierra con una excepción, ¿qué línea de Logcat dice dónde ha fallado?

**Respuesta.** *([apuntes, apartado 9](../UD4-multimedia/apuntes.md#9-depurar-logcat))* `-c` **borra** lo que hay en Logcat, para empezar de cero; `-d` muestra lo que hay **y termina**; `-s flutter`, solo los mensajes con la etiqueta `flutter`, que es la de los `debugPrint`. En la ventana Logcat de Android Studio, `tag:valora` (la etiqueta de sus `Log.d`) o `package:mine`, y `level:error` para los errores (se juntan: `package:mine level:error`). En una excepción, la primera línea dice su tipo y su mensaje, y debajo va la pila de llamadas (`at …`), de la más reciente a la más antigua: la **primera línea `at` con un archivo propio** (como `DetalleValora.kt:45`) dice dónde ha fallado.

**13.** ¿Qué secciones tiene el `README.md` de `valora-flutter` y para qué sirve cada una? ¿Qué debe decir un comentario en el código? ¿Por qué `valora` no usa la foto de `camara` ni el vídeo de `video`?

**Respuesta.** *([apuntes, apartado 10](../UD4-multimedia/apuntes.md#10-documentar), y la [introducción del proyecto 3](../proyectos/3-valora/guia.md#sin-foto-ni-vídeo))* Tiene qué hace la app (en el párrafo de entrada), **Cómo se ejecuta**, **Cómo se genera el APK** (con lo que pesa), **Estructura** (cada archivo, qué hace y de dónde viene), **Permisos** (cada uno y para qué), **Cómo se depura** (la etiqueta en Logcat y los mensajes del flujo) y **Cómo se ha probado** (las pruebas automáticas y lo comprobado a mano): lo que otra persona necesita para usar y cambiar el proyecto sin leer todo el código. Un comentario dice **por qué** se hace algo, no lo que ya se lee. La foto y el vídeo se quedan fuera porque las valoraciones son **anónimas**: una foto o un vídeo podrían mostrar a personas o decir quién ha valorado, y guardarlos iría contra la minimización de datos.

## Cuestiones sobre los apuntes

**14.** ¿Para qué sirve cada formato: JPEG, PNG, WAV (*Waveform Audio File Format*) y MP4 (*MPEG-4 Part 14*)? En un vídeo, ¿qué diferencia hay entre el contenedor y el códec? ¿Qué diferencia hay entre un mapa de bits y un dibujo vectorial?

**Respuesta.** *([apuntes, apartado 1](../UD4-multimedia/apuntes.md#1-qué-es-una-aplicación-multimedia))* **JPEG**, imagen con pérdida, que pesa poco: fotos. **PNG**, imagen sin pérdida y con transparencia: iconos y dibujos. **WAV** (PCM), audio sin comprimir: pesa mucho, pero se reproduce sin decodificar, bien para un sonido corto. **MP4** es un **contenedor**: lleva dentro las imágenes y el sonido, cada pista codificada con su **códec** (H.264, H.265, AV1 [*AOMedia Video 1*]…); el reproductor abre el contenedor y decodifica cada pista con su códec. Un **mapa de bits** (una foto) es una matriz de píxeles, y al ampliarlo se ven; un dibujo **vectorial** guarda figuras y se ve igual a cualquier tamaño.

**15.** ¿Dónde van los medios que la app lleva dentro, en Flutter y en Android, y cómo se nombran en el código? ¿Valdría `Ding-1.wav` como nombre en `res/raw`? ¿Por qué la música y los vídeos largos no se meten en la app?

**Respuesta.** *([apuntes, apartado 2](../UD4-multimedia/apuntes.md#2-los-medios-de-la-app-assets-y-resraw))* En Flutter, en la carpeta `assets`, declarados en `pubspec.yaml`, y se nombran por su ruta (`'ding.wav'` en audioplayers, `'assets/video.mp4'`). En Android, en `app/src/main/res/raw`, sin declararlos, y cada archivo es un identificador de la clase `R`: `R.raw.ding`. `Ding-1.wav` **no vale**: los nombres de `res/raw` solo pueden llevar minúsculas, números y `_`, porque se convierten en un identificador. Todo lo que va dentro hace más grande el APK: la música y los vídeos largos se descargan de Internet y se reproducen mientras llegan (*streaming*).

**16.** ¿Qué diferencia hay entre una animación implícita y una explícita? ¿Cuántos fotogramas tiene una animación de medio segundo? ¿Qué cambia entre una curva lineal y una con aceleración y frenada?

**Respuesta.** *([apuntes, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones))* En la **implícita** solo se cambia el **valor final** (un estado decide el tamaño), y el sistema dibuja los intermedios durante un tiempo: no hay que decir cuándo empieza ni cuándo acaba (`AnimatedScale`, `animateFloatAsState`). En la **explícita**, la app la controla: cuándo empieza, se para, se repite o va hacia atrás (`AnimationController`, `rememberInfiniteTransition`); hace falta para lo que se repite o sigue al dedo. La pantalla se dibuja unas 60 veces por segundo: medio segundo son unos **30 fotogramas**. Con una curva **lineal**, el cambio es igual en cada fotograma (a la mitad del tiempo, a la mitad del camino: 1,5 al crecer de 1 a 2); con aceleración y frenada, empieza y acaba más despacio, y se ve más natural.

**17.** ¿Qué diferencia hay entre `TakePicturePreview`, `TakePicture` y CameraX? ¿Cuánta memoria ocupa una foto de 4000 × 3000 píxeles como `Bitmap`, y qué se hace por eso antes de guardarla o mostrarla? ¿Dónde se puede guardar una foto?

**Respuesta.** *([apuntes, apartado 5](../UD4-multimedia/apuntes.md#5-la-cámara-y-las-imágenes))* `TakePicturePreview` le pide la foto a la app de cámara del sistema y devuelve un `Bitmap` **pequeño** (una miniatura), o `null`; `TakePicture` también usa la cámara del sistema, pero escribe la foto a **tamaño completo** en un archivo que hay que preparar antes; **CameraX** pone la cámara **dentro de la app**, con su vista previa y sus botones, y necesita el permiso `CAMERA`. Como `Bitmap`, a 4 bytes por píxel, una foto de 4000 × 3000 ocupa unos **48 MB**: por eso se **reduce** antes (`createScaledBitmap`, o `maxWidth` en image_picker). Se guarda en la **carpeta privada** de la app (`filesDir`), que solo ve ella y se borra al desinstalarla, o en la **galería compartida**, con `MediaStore`.

**18.** ¿Qué diferencia hay entre convertir y procesar un medio? ¿Qué clase de Android hace las dos cosas con el audio y el vídeo, y cuál graba? ¿Por qué en un móvil se procesa lo justo?

**Respuesta.** *([apuntes, apartado 7](../UD4-multimedia/apuntes.md#7-convertir-y-procesar-audio-y-vídeo))* **Convertir** es pasar un medio de un formato a otro (un vídeo de H.265 a H.264, un WAV a AAC [*Advanced Audio Coding*]); **procesar** es cambiarlo (recortar, reducir, girar, quitar el sonido). Las dos cosas leen el medio, lo decodifican, lo cambian y lo vuelven a codificar. **Media3 Transformer** hace las dos: recibe un `MediaItem` y lo que se quiere, escribe el resultado en un archivo y avisa al terminar o con un error. Para **grabar**, `MediaRecorder` (o CameraX para el vídeo), con el permiso `RECORD_AUDIO` (y `CAMERA`). Convertir un vídeo largo puede llevar minutos y gastar mucha batería: en el móvil se hace lo justo (reducir una foto) y lo pesado, en un servidor.

**19.** ¿Qué diferencia hay entre el APK de depuración y el de publicación? ¿Qué pasa si se pierde la clave de publicación? ¿Qué lleva dentro un APK?

**Respuesta.** *([apuntes, apartado 8](../UD4-multimedia/apuntes.md#8-generar-el-apk))* El de **depuración** se firma con una **clave de depuración** que Android Studio crea en el ordenador: se puede instalar y depurar, pero no se publica. El de **publicación** se firma con una **clave propia**, que se crea una vez (un almacén de claves, *keystore*, con su contraseña) y se guarda: **sin ella no se puede actualizar** la app. Para Google Play se genera un AAB (*Android App Bundle*). Un APK es un zip con el código compilado, los recursos (imágenes, `res/raw`, `assets`), el manifiesto y la firma: se puede abrir con *Build > Analyze APK…*.
