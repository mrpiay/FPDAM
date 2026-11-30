# PMDM · Repaso · simulacro del P3

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares ni del resto del examen. Conviene contestar aunque haya dudas: compensa en cuanto se acierta más de una de cada tres veces.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.
- Para practicar más, el [banco de preguntas](banco-preguntas.md), con sus [soluciones](banco-preguntas-solucion.md).

---

## UD4 · Desarrollo de aplicaciones multimedia

**1.** Une cada formato con aquello para lo que sirve.

| | Formato | | Para qué sirve |
|---|---|---|---|
| 1 | JPEG (*Joint Photographic Experts Group*) | a | Un contenedor de vídeo, con las imágenes y el sonido codificados dentro |
| 2 | PNG (*Portable Network Graphics*) | b | Un dibujo vectorial que se ve igual a cualquier tamaño |
| 3 | WAV (*Waveform Audio File Format*) | c | Una foto: con pérdida, pesa poco |
| 4 | MP4 (*MPEG-4 Part 14*) | d | Un sonido corto sin comprimir, que se reproduce sin decodificar |
| | | e | Un icono con transparencia, sin pérdida |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Ninguno de los cuatro es vectorial: JPEG y PNG son mapas de bits. *([UD4, apartado 1](../UD4-multimedia/apuntes.md#1-qué-es-una-aplicación-multimedia).)*

**2.** Al ampliar mucho una foto se ven sus píxeles; un dibujo vectorial, en cambio, se ve igual a cualquier tamaño.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una foto es un **mapa de bits**: una matriz de puntos (píxeles), cada uno con su color. Un dibujo **vectorial** guarda figuras, como líneas y curvas. *([UD4, apartado 1](../UD4-multimedia/apuntes.md#1-qué-es-una-aplicación-multimedia).)*

**3.** En Flutter, basta con poner `ding.wav` en la carpeta `assets` del proyecto para que entre en el APK.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Además, hay que **declararlo** en `pubspec.yaml`, en `flutter:` → `assets:`. Lo que no está declarado no entra en el APK, y al pedirlo sale `Unable to load asset`. *([UD4, apartado 2](../UD4-multimedia/apuntes.md#2-los-medios-de-la-app-assets-y-resraw).)*

**4.** En Android, `ding.wav` en `res/raw` se nombra en el código como `R.raw.ding`, y un nombre como `Ding-1.wav` no vale.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada archivo se convierte en un identificador de la clase `R`, así que el nombre solo puede llevar minúsculas, números y `_`. *([UD4, apartado 2](../UD4-multimedia/apuntes.md#2-los-medios-de-la-app-assets-y-resraw).)*

**5.** Un vídeo largo que reproduce la app conviene ponerlo en `assets` o en `res/raw`, para no tener que descargarlo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Todo lo que va en `assets` o `res/raw` **se empaqueta en el APK** y lo hace más grande. Está bien para sonidos cortos y vídeos de pocos segundos; la música y los vídeos largos se descargan de Internet (*streaming*). *([UD4, apartado 2](../UD4-multimedia/apuntes.md#2-los-medios-de-la-app-assets-y-resraw).)*

**6.** En una app que reproduce un sonido al pulsar un botón, la función que lanza el sonido espera a que termine antes de devolver el control a la pantalla.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Reproducir es asíncrono: la función termina enseguida, la pantalla se dibuja con `Sonando…` y el aviso de «terminado» llega después. *([UD4, apartado 3](../UD4-multimedia/apuntes.md#3-reproducir-un-sonido).)*

**7.** Une cada momento del ciclo de vida de `MediaPlayer` con lo que se usa.

| | Momento | | Lo que se usa |
|---|---|---|---|
| 1 | Crear el reproductor y cargar el archivo | a | `release()` |
| 2 | Empezar a sonar | b | `seekTo()` |
| 3 | Saber que ha acabado | c | `setOnCompletionListener { … }` |
| 4 | Liberarlo | d | `MediaPlayer.create(context, R.raw.ding)` |
| | | e | `start()` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `seekTo()` va a un punto del sonido, y en `sonido` no se usa. Después de `release()` el reproductor ya no se puede usar. *([UD4, apartado 3](../UD4-multimedia/apuntes.md#3-reproducir-un-sonido).)*

**8.** `SoundPool` es más adecuado que `MediaPlayer` para muchos efectos cortos que se repiten, como los de un juego.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Carga los sonidos una vez y los reproduce varias veces, incluso a la vez. Para un sonido de vez en cuando, `MediaPlayer` es más sencillo. *([UD4, apartado 3](../UD4-multimedia/apuntes.md#3-reproducir-un-sonido).)*

**9.** En una animación implícita hay que decir en el código cuándo empieza y cuándo acaba.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Solo se cambia el **valor final** (un estado), y el sistema dibuja los intermedios. Lo de decir cuándo empieza, se para o se repite es de las explícitas. *([UD4, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones).)*

**10.** Una pantalla de Flutter agranda un botón con `AnimatedScale` durante medio segundo cada vez que se pulsa. Durante ese medio segundo, el `build` de la pantalla se ejecuta en cada fotograma.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se ejecuta **una vez** por pulsación (una sola línea `pantalla:`), con el valor final; los fotogramas intermedios los dibuja `AnimatedScale`. *([UD4, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones).)*

**11.** Con una curva lineal, a la mitad del tiempo una estrella que crece de 1 a 2 va por 1,5.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Lineal es lo mismo en cada fotograma: a la mitad del tiempo, a la mitad del camino. *([UD4, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones).)*

**12.** Cuando una estrella escalada con `AnimatedScale` crece al doble, empuja hacia abajo el botón que tiene debajo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Escalar cambia cómo se dibuja, no el sitio que ocupa: el botón no se mueve, y la estrella puede taparlo. Por eso se le deja sitio alrededor. *([UD4, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones).)*

**13.** Una app de Android hace una foto abriendo la app de cámara del sistema con `TakePicturePreview`. Tiene que declarar y pedir el permiso `CAMERA`, porque hace una foto.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Pide la foto a la **app de cámara del sistema** (`TakePicturePreview`), que es quien usa la cámara. `CAMERA` hace falta con la cámara dentro de la app, con CameraX. *([UD4, apartado 5](../UD4-multimedia/apuntes.md#5-la-cámara-y-las-imágenes).)*

**14.** Una foto de 4000 × 3000 píxeles ocupa en memoria, como `Bitmap`, unos 48 MB.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* 12 millones de píxeles a 4 bytes cada uno. Por eso se reduce antes de mostrarla o guardarla. *([UD4, apartado 5](../UD4-multimedia/apuntes.md#5-la-cámara-y-las-imágenes).)*

**15.** Con `bitmap.compress(Bitmap.CompressFormat.JPEG, 80, salida)`, cuanto menor es la calidad, más pesa el archivo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Al revés: a menos calidad, **menos** peso y más defectos. *([UD4, apartado 5](../UD4-multimedia/apuntes.md#5-la-cámara-y-las-imágenes).)*

**16.** Une cada estado del vídeo con cómo se reconoce en Media3 (ExoPlayer).

| | Estado | | En Media3 |
|---|---|---|---|
| 1 | Preparando | a | `playerError != null` |
| 2 | En pausa | b | `isPlaying` |
| 3 | Terminado | c | `STATE_ENDED` |
| 4 | Error | d | `STATE_BUFFERING` (o `STATE_IDLE`) |
| | | e | `STATE_READY` y `!isPlaying` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `isPlaying` es el estado que falta, reproduciendo. En `estadoVideo`, el error se mira el primero, porque puede llegar en cualquier estado. *([UD4, apartado 6](../UD4-multimedia/apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores).)*

**17.** Si el reproductor de vídeo da un error (el archivo no está o no se puede decodificar), la app se cierra.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El error llega como **un estado más**, y la pantalla lo muestra: `Vídeo: error: …`. *([UD4, apartado 6](../UD4-multimedia/apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores).)*

**18.** En una app de Flutter que reproduce un vídeo con `video_player`, al acabar el vídeo llega primero el aviso de que ya no reproduce y después el de que ha terminado; la app tiene que funcionar con cualquier orden de avisos.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Por eso sale `vídeo: en pausa` justo antes de `vídeo: terminado`. *([UD4, apartado 6](../UD4-multimedia/apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores).)*

**19.** Media3 Transformer sirve para recortar un vídeo o pasarlo de H.265 a H.264, y escribe el resultado en un archivo.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Hace las dos cosas, procesar y convertir, y avisa al terminar o con un error. Tarda: se hace fuera del hilo principal. *([UD4, apartado 7](../UD4-multimedia/apuntes.md#7-convertir-y-procesar-audio-y-vídeo).)*

**20.** Grabar sonido con `MediaRecorder` necesita el permiso `RECORD_AUDIO`, que es peligroso.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Se elige la fuente, el formato de salida y el códec, se prepara (`prepare`), se graba (`start`) y se para (`stop`). `RECORD_AUDIO`, y `CAMERA` para el vídeo, son permisos **peligrosos**. *([UD4, apartado 7](../UD4-multimedia/apuntes.md#7-convertir-y-procesar-audio-y-vídeo).)*

**21.** El APK de depuración se firma con una clave propia que hay que guardar, porque sin ella no se puede actualizar la app.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Esa es la clave del de **publicación**. El de depuración se firma solo, con una clave de depuración que Android Studio crea en el ordenador. *([UD4, apartado 8](../UD4-multimedia/apuntes.md#8-generar-el-apk).)*

**22.** Une cada orden con lo que hace.

| | Orden | | Qué hace |
|---|---|---|---|
| 1 | `flutter build apk --debug` | a | Instala el APK en el móvil o el emulador, reemplazando la app que hubiera |
| 2 | `.\gradlew.bat assembleDebug` | b | Genera el APK de depuración de un proyecto de Android |
| 3 | `adb install -r app-debug.apk` | c | Borra lo que hay en Logcat |
| 4 | `adb logcat -c` | d | Genera el AAB (*Android App Bundle*) para publicar en Google Play |
| | | e | Genera el APK de depuración de un proyecto de Flutter |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Las dos primeras dejan un `app-debug.apk`, cada una en su carpeta, y se instala con `adb install`. El AAB (la d) es el formato para Google Play, y se firma con la clave propia de publicación. *([UD4, apartado 8](../UD4-multimedia/apuntes.md#8-generar-el-apk) y [apartado 9](../UD4-multimedia/apuntes.md#9-depurar-logcat).)*

**23.** Une cada cosa que se quiere ver en Logcat con cómo se consigue.

| | Lo que se quiere | | Cómo |
|---|---|---|---|
| 1 | Solo los mensajes de la app, en Android Studio | a | `adb logcat -d` |
| 2 | Solo los errores, en la terminal | b | `adb logcat -s flutter` |
| 3 | Lo que hay, y que la orden termine | c | `adb logcat -c` |
| 4 | Solo los `debugPrint` de Flutter, en la terminal | d | `package:mine` |
| | | e | `adb logcat *:E` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `adb logcat -c` borra lo que hay: se usa antes de empezar, para ver solo lo nuevo. *([UD4, apartado 9](../UD4-multimedia/apuntes.md#9-depurar-logcat).)*

**24.** En una pantalla para valorar, **Enviar** va dentro de un widget `Crecer` con `grande: activo`, y `activo` es verdadero con las tres notas elegidas y después de comprobar que se está en el centro. Así, **Enviar** crece cuando se activa: con las tres notas elegidas y después de comprobar que se está en el centro.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `BotonEnviar` pone el botón dentro de `Crecer` con `grande: activo`; al enviar, las notas vuelven a 0, se desactiva y vuelve a su tamaño. *([UD4, apartado 4](../UD4-multimedia/apuntes.md#4-animaciones).)*

**25.** En el código, `// libera el reproductor: ya no hace falta` es mejor comentario que `// llama a release`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Los comentarios dicen **por qué** se hace algo, no lo que ya se lee en el código. *([UD4, apartado 10](../UD4-multimedia/apuntes.md#10-documentar).)*
