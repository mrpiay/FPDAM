# PMDM · Cuestionario C4 · soluciones

Los errores y avisos de compilación son los reales: los que da Gradle al compilar cada cambio sobre una copia del proyecto terminado de cada actividad o de `valora-pasos\semanaNN\` de valora (en la ventana **Build** salen con la ruta de la copia). Lo que pasa en el emulador se explica con lo que dicen las actividades, sus «Más práctica» y la guía de valora.

## Cuestiones sobre las actividades y el proyecto

### Las actividades

**1.** De [A41](actividades/A41-sonido.md): `reproducirSonido`, de `Sonido.kt` ([paso 4](actividades/A41-sonido.md#paso-4--la-pieza-que-reproduce-el-sonido)), y lo que hace el botón en `PantallaSonido`, de `MainActivity.kt` ([paso 5](actividades/A41-sonido.md#paso-5--el-detalle-sonar-al-pulsar)). `reproducirSonido(context: Context, alTerminar: () -> Unit)` no devuelve nada; `reproductor` es un `MediaPlayer`; `R.raw.ding` es un `Int`, el identificador de `res/raw/ding.wav`; `estado` es un `String` guardado con `var estado by rememberSaveable { mutableStateOf("Listo") }`, y `context`, el `Context` de `LocalContext.current`.

```kotlin
fun reproducirSonido(context: Context, alTerminar: () -> Unit) {
    val reproductor = MediaPlayer.create(context, R.raw.ding) // crea el reproductor y carga el archivo
    reproductor.setOnCompletionListener {
        it.release() // libera el reproductor: ya no hace falta
        alTerminar()
    }
    reproductor.start() // empieza a sonar
}
```

```kotlin
        BotonSonar(onSonar = {
            estado = "Sonando…"
            reproducirSonido(context) {
                estado = "Terminado"
            }
        })
```

En una copia del proyecto terminado de A41, pulsa ▶ y después **Sonar** cinco veces muy deprisa, escuchando y mirando el texto.

- a) Al pulsar **Sonar** una vez, ¿en qué orden se ejecutan `estado = "Sonando…"`, `reproductor.start()`, `it.release()` y `estado = "Terminado"`? ¿Por qué `estado = "Terminado"` no se ejecuta enseguida, si está escrito justo debajo?
- b) ¿Qué es `it` dentro de `setOnCompletionListener`? ¿Por qué `release()` va ahí, y no en la línea siguiente a `reproductor.start()`?
- c) ¿Qué se oye y qué dice el texto al pulsar cinco veces muy deprisa, y por qué? ¿Qué clase se usa para muchos efectos cortos que se repiten?

**Respuesta.**

- a) Primero `estado = "Sonando…"`; después `reproducirSonido` crea el reproductor y llama a `reproductor.start()`, que empieza a sonar y vuelve enseguida: `reproducirSonido` termina y la pantalla se vuelve a dibujar con `Sonando…`. Medio segundo después, cuando el sonido acaba, el reproductor avisa (el evento) y se ejecuta lo que se le dio con `setOnCompletionListener`: `it.release()` y, después, `alTerminar()`, que es `estado = "Terminado"`. Esa línea está dentro de unas llaves: es una función que se le **da** a `reproducirSonido` como su último parámetro, `alTerminar`, y no se ejecuta al escribirla, sino cuando la pieza la llama, al acabar el sonido.
- b) `it` es el propio reproductor, el `MediaPlayer` que avisa de que ha terminado. `release()` va en el aviso porque solo se puede liberar cuando el sonido ha acabado: en la línea siguiente a `start()`, el reproductor se liberaría mientras empieza a sonar, el «ding» se cortaría y no llegaría el aviso de «terminado», así que la pantalla se quedaría en `Sonando…`.
- c) Se oyen varios «ding», unos encima de otros: cada pulsación crea su propio `MediaPlayer`, y suenan a la vez. El texto pasa a `Terminado` en cuanto acaba el primero, aunque los demás sigan sonando: un solo estado no basta para varios sonidos a la vez. Para muchos efectos cortos que se repiten se usa `SoundPool`, que carga el sonido una vez y lo reproduce las veces que haga falta.

([A41, paso 4](actividades/A41-sonido.md#paso-4--la-pieza-que-reproduce-el-sonido), [paso 5](actividades/A41-sonido.md#paso-5--el-detalle-sonar-al-pulsar) y [«Muchos sonidos a la vez»](actividades/A41-sonido.md#1-muchos-sonidos-a-la-vez); [UD4, apartado 3](apuntes.md#3-reproducir-un-sonido).)

**2.** De [A42](actividades/A42-animacion.md): `Crecer`, de `Crecer.kt` ([paso 4](actividades/A42-animacion.md#paso-4--la-pieza-que-anima)), y cómo la usa `Estrella`, de `MainActivity.kt` ([paso 5](actividades/A42-animacion.md#paso-5--el-detalle-la-estrella-animada)). `Crecer(grande: Boolean, escala: Float, alTerminar: () -> Unit, content: @Composable () -> Unit)` no devuelve nada; `actual` es un `Float` que da `animateFloatAsState`; en `Estrella(grande: Boolean, alTerminar: () -> Unit)`, `grande` viene del estado de `PantallaAnimacion`, y `alTerminar` suma uno a `terminadas`, un `Int` guardado con `mutableIntStateOf(0)`.

```kotlin
    val actual by animateFloatAsState(
        targetValue = if (grande) escala else 1f, // el valor final; los intermedios los pone la animación
        animationSpec = tween(durationMillis = 500, easing = LinearEasing),
        finishedListener = { alTerminar() },
        label = "crecer"
    )
    Box(modifier = Modifier.scale(actual)) {
        content()
    }
```

```kotlin
        Crecer(grande = grande, escala = 2f, alTerminar = alTerminar) {
            Text("★", fontSize = 60.sp)
        }
```

En una copia del proyecto terminado de A42, pulsa ▶, pulsa **Crecer** y, enseguida, antes de que termine, **Encoger**. Mira la estrella y el contador.

- a) ¿Qué recibe `animateFloatAsState` y qué devuelve? Al pulsar **Crecer**, ¿quién dibuja los tamaños intermedios, y qué se vuelve a ejecutar en cada fotograma: `PantallaAnimacion` o `Crecer`?
- b) ¿Qué hacen la estrella y el contador al pulsar **Encoger** a mitad de la animación, y por qué?
- c) ¿Qué cambiaría si se quitara `easing = LinearEasing`? ¿Seguiría tardando medio segundo?

**Respuesta.**

- a) Recibe el **valor final** (`targetValue`: 2 si `grande` es `true`, 1 si no), cómo llegar a él (`tween`: en 500 ms y en línea recta) y qué hacer al llegar (`finishedListener`). Devuelve un estado, `actual`, que va cambiando fotograma a fotograma hasta el valor final. Los tamaños intermedios los pone la animación, no la pantalla: `PantallaAnimacion` se vuelve a dibujar una sola vez, al cambiar `grande`; en cada fotograma se vuelve a ejecutar `Crecer`, que es quien lee `actual` en `Modifier.scale(actual)`.
- b) La estrella no salta: empieza a encoger desde el tamaño al que había llegado, y vuelve a su tamaño en otro medio segundo. El contador suma **uno solo**, al terminar de encoger: la primera animación no llega al valor final, así que no termina ni avisa; la segunda sale del valor de ese momento. Una animación implícita siempre va hacia el último valor final.
- c) Seguiría tardando medio segundo (lo dice `durationMillis = 500`), pero cambiaría cómo se reparte el cambio: sin `easing`, `tween` usa la curva de Compose, que arranca deprisa y frena al final (a la mitad del tiempo ya ha recorrido más de la mitad del camino), en lugar de ir en línea recta.

([A42, paso 4](actividades/A42-animacion.md#paso-4--la-pieza-que-anima), [paso 5](actividades/A42-animacion.md#paso-5--el-detalle-la-estrella-animada), [«Pulsar a mitad de la animación»](actividades/A42-animacion.md#1-pulsar-a-mitad-de-la-animación) y [«Otra curva»](actividades/A42-animacion.md#2-otra-curva); [UD4, apartado 4](apuntes.md#4-animaciones).)

**3.** De [A43, paso 4](actividades/A43-canvas-y-gestos.md#paso-4--dibujar-con-canvas): dos funciones de `Dibujo.kt` y el `Canvas` de `Lienzo.kt`. `dibujarRenglon()` y `dibujarTrazo(puntos: List<Offset>)` son funciones de `DrawScope` y no devuelven nada; `size` es el tamaño del lienzo, un `Size` en píxeles; `ruta` es un `Path`; `puntos` (en `Lienzo`) es una `List<Offset>`, y `trazos`, una `List<List<Offset>>`.

```kotlin
fun DrawScope.dibujarRenglon() {
    val y = size.height / 2
    drawLine(color = Color.LightGray, start = Offset(0f, y), end = Offset(size.width, y), strokeWidth = 4f)
}
```

```kotlin
fun DrawScope.dibujarTrazo(puntos: List<Offset>) {
    if (puntos.size < 2) return // con un solo punto todavía no hay línea
    val ruta = Path()
    ruta.moveTo(puntos.first().x, puntos.first().y) // el lápiz, al primer punto
    for (punto in puntos.drop(1)) {
        ruta.lineTo(punto.x, punto.y) // una recta hasta el siguiente
    }
    drawPath(path = ruta, color = Color.Blue, style = Stroke(width = 10f, cap = StrokeCap.Round, join = StrokeJoin.Round))
}
```

```kotlin
    Canvas(modifier = modifier) {
        dibujarRenglon()
        for (punto in puntos) dibujarPunto(punto)
        for (trazo in trazos) dibujarTrazo(trazo)
    }
```

En una copia del proyecto terminado de A43, en `Lienzo.kt`, saca la línea `dibujarRenglon()` del `Canvas`: bórrala de dentro de las llaves y escríbela justo encima de `Canvas(`. Pulsa *Build > Make Project* y copia la primera línea del error.

- a) ¿Qué hacen `moveTo` y `lineTo`? ¿Por qué `dibujarTrazo` no dibuja nada si recibe una sola posición?
- b) ¿Dónde queda el renglón si el lienzo mide 1000 píxeles de alto? ¿Por qué se dibuja antes que los puntos y los trazos?
- c) ¿Por qué no compila con `dibujarRenglon()` fuera del `Canvas`? ¿Qué quiere decir `DrawScope.` delante del nombre de la función?

**Respuesta.**

- a) Una ruta se construye como si se moviera un lápiz: `moveTo` lo lleva al primer punto **sin dibujar**, y cada `lineTo` dibuja una recta desde donde está hasta el punto siguiente. Con una sola posición no hay ninguna recta que dibujar, y el `return` del principio sale sin hacer nada.
- b) A 500 píxeles desde arriba (`size.height / 2`), de lado a lado (de `x` = 0 a `size.width`): las coordenadas son píxeles desde la esquina de arriba a la izquierda. Se dibuja primero porque lo que se dibuja después queda encima: así los puntos y los trazos tapan el renglón, y no al revés.
- c) La primera línea del error, en la ventana **Build**, es:

  ```
  e: file:///C:/dam/pmdm/c4/pizarra/app/src/main/java/dam/pizarra/Lienzo.kt:28:5 Unresolved reference 'dibujarRenglon'.
  ```

  `fun DrawScope.dibujarRenglon()` es una función **de `DrawScope`**: solo se puede llamar dentro de un `Canvas`, que es quien da el `DrawScope`, con su `size` y sus órdenes de dibujo (`drawLine`…). Fuera de las llaves del `Canvas` no hay ningún `DrawScope`, y para Kotlin esa función no existe ahí.

([A43, paso 4](actividades/A43-canvas-y-gestos.md#paso-4--dibujar-con-canvas); [UD4, apartado 11](apuntes.md#11-dibujar-con-canvas).)

**4.** De [A43, paso 5](actividades/A43-canvas-y-gestos.md#paso-5--el-detalle-los-gestos), `Lienzo.kt`: el trazo que se está dibujando y los dos detectores de gestos. `actual` es una `List<Offset>` guardada con `remember { mutableStateOf(listOf<Offset>()) }`; `onToque` es un `(Offset) -> Unit`, y `onTrazo`, un `(List<Offset>) -> Unit`; `posicion` es un `Offset`, y `cambio`, un `PointerInputChange`, con la posición nueva en `cambio.position`, un `Offset`.

```kotlin
            .pointerInput(Unit) {
                detectTapGestures(onTap = { posicion -> onToque(posicion) })
            }
            .pointerInput(Unit) {
                detectDragGestures(
                    onDragStart = { posicion -> actual = listOf(posicion) },
                    onDragEnd = {
                        onTrazo(actual)
                        actual = listOf()
                    }
                ) { cambio, _ -> actual = actual + cambio.position }
            }
```

```kotlin
        dibujarTrazo(actual)
```

En una copia del proyecto terminado de A43, borra la línea `dibujarTrazo(actual)` del final del `Canvas`. Pulsa ▶ y dibuja un trazo con el ratón.

- a) ¿Qué se ve mientras se arrastra, y qué al soltar? ¿Por qué?
- b) ¿Por qué `actual` es estado del propio `Lienzo` y no de la pantalla? ¿Por qué cada movimiento hace `actual = actual + cambio.position`, que crea una lista nueva?
- c) Con los dos detectores en el mismo lienzo, ¿cómo se sabe si un movimiento del dedo es un toque o un arrastre? ¿Puede contar como las dos cosas?

**Respuesta.**

- a) Mientras se arrastra no se ve nada: el trazo que se está haciendo está en `actual`, y ya no se dibuja. Al soltar, `onDragEnd` avisa con `onTrazo(actual)`, la pantalla lo añade a `trazos`, y el trazo aparece entero, de golpe, y el resumen suma un trazo.
- b) Mientras el dedo se mueve, solo le importa al lienzo, que es quien lo dibuja; la pantalla solo necesita el trazo terminado, que le llega al soltar. `actual + cambio.position` crea una lista nueva, con una posición más, y la guarda en el estado: al cambiar el estado, el lienzo se vuelve a dibujar con cada movimiento y el trazo sigue al dedo. Añadir la posición a la misma lista no cambiaría el valor del estado, y no se volvería a dibujar.
- c) Por la distancia: el detector de arrastre solo empieza cuando el dedo se ha movido una distancia mínima (en inglés, *touch slop*); por debajo, es un toque. El mismo movimiento es una cosa o la otra, nunca las dos: si es un arrastre, el toque no cuenta.

([A43, paso 5](actividades/A43-canvas-y-gestos.md#paso-5--el-detalle-los-gestos) y [«Un trazo de una sola posición»](actividades/A43-canvas-y-gestos.md#2-un-trazo-de-una-sola-posición); [UD4, apartado 12](apuntes.md#12-la-pantalla-táctil-y-los-gestos).)

**5.** De [A44, paso 5](actividades/A44-camara.md#paso-5--el-detalle-la-foto-de-la-cámara-del-sistema): `guardarJpeg`, de `Foto.kt`, y la función `mostrar`, de `PantallaCamara`. `guardarJpeg(context: Context, foto: Bitmap): File`; `recibida` y `leida` son `Bitmap`; `kb` es un `Long`; `foto` es un `Bitmap?` y `texto`, un `String`, los dos estado de la pantalla.

```kotlin
fun guardarJpeg(context: Context, foto: Bitmap): File {
    val archivo = File(context.filesDir, "foto.jpg")
    archivo.outputStream().use { salida ->
        foto.compress(Bitmap.CompressFormat.JPEG, 80, salida) // del mapa de bits al JPEG
    }
    return archivo
}
```

```kotlin
    fun mostrar(recibida: Bitmap) {
        val archivo = guardarJpeg(context, recibida)
        val leida = BitmapFactory.decodeFile(archivo.path) // lee el JPEG
        val kb = archivo.length() / 1024
        foto = leida
        texto = "JPEG de ${leida.width} × ${leida.height} píxeles, $kb KB"
    }
```

- a) ¿Qué es un `Bitmap`, y qué hace `compress(Bitmap.CompressFormat.JPEG, 80, salida)`? ¿Qué cambiaría con una calidad de 20?
- b) ¿Por qué `mostrar` lee la foto del archivo con `decodeFile`, en lugar de mostrar directamente `recibida`?
- c) La foto de la cámara del sistema sale como `JPEG de 180 × 240 píxeles, 3 KB`, y la de CameraX, como `JPEG de 960 × 1280 píxeles` y unos 80 KB. ¿Por qué?
- d) ¿Dónde está `foto.jpg`, quién puede verlo y qué le pasa al hacer otra foto o al desinstalar la app?

**Respuesta.**

- a) Un `Bitmap` es la imagen en memoria, píxel a píxel. `compress` la **convierte** a JPEG con calidad 80 (de 0 a 100) y la escribe en `salida`, que es `foto.jpg` abierto para escribir. Con calidad 20, el archivo pesaría menos y la foto tendría más defectos: JPEG pierde información, y más cuanto menor es la calidad.
- b) Para mostrar lo que de verdad se ha guardado: la foto que se ve y el texto (formato, píxeles y KB) salen del archivo JPEG, no del mapa de bits que llegó. Si la conversión o el guardado fallaran, no se vería una foto que no está en el archivo.
- c) La cámara del sistema, con `TakePicturePreview()`, devuelve solo una **miniatura**, un `Bitmap` pequeño; CameraX entrega la foto a **tamaño completo**. Con más píxeles, el JPEG pesa más.
- d) En la **carpeta privada** de la app, `context.filesDir` (en el emulador, `data/data/dam.camara/files`, que se ve con *Device Explorer*). Solo la ve `camara`: ni las demás apps ni la galería. Cada foto nueva, venga de donde venga, sustituye a `foto.jpg`, y al desinstalar la app se borra.

([A44, paso 5](actividades/A44-camara.md#paso-5--el-detalle-la-foto-de-la-cámara-del-sistema), [paso 7](actividades/A44-camara.md#paso-7--el-detalle-la-foto-con-camerax) y [«Dónde está la foto»](actividades/A44-camara.md#1-dónde-está-la-foto); [UD4, apartado 5](apuntes.md#5-la-cámara-y-las-imágenes).)

**6.** De [A44](actividades/A44-camara.md), `Camara.kt`: `abrirCamara` ([paso 6](actividades/A44-camara.md#paso-6--el-detalle-la-vista-previa-con-camerax)) y `hacerFoto` ([paso 7](actividades/A44-camara.md#paso-7--el-detalle-la-foto-con-camerax)), y la línea del permiso del manifiesto ([paso 1](actividades/A44-camara.md#paso-1--crear-camara-con-camerax-y-el-permiso)). `abrirCamara(context: Context, propietario: LifecycleOwner, vista: PreviewView, captura: ImageCapture)` y `hacerFoto(context: Context, captura: ImageCapture, alHacer: (Bitmap) -> Unit)` no devuelven nada; `proveedor` es un `ProcessCameraProvider`; `previa`, un `Preview`; `imagen`, un `ImageProxy`, y `girar(foto: Bitmap, grados: Int): Bitmap`, la función de `Foto.kt`.

```kotlin
        proveedor.unbindAll()
        proveedor.bindToLifecycle(propietario, CameraSelector.DEFAULT_BACK_CAMERA, previa, captura)
```

```kotlin
        override fun onCaptureSuccess(imagen: ImageProxy) {
            val foto = girar(imagen.toBitmap(), imagen.imageInfo.rotationDegrees)
            imagen.close() // libera la imagen: la cámara la necesita para la siguiente
            alHacer(foto)
        }
```

```xml
<uses-permission android:name="android.permission.CAMERA" />
```

En una copia del proyecto terminado de A44, desinstala `camara` del emulador (mantén pulsado su icono > *Desinstalar*), pulsa ▶ y, en el diálogo del permiso, elige **No permitir**.

- a) ¿Qué une `bindToLifecycle`, y por qué la app no tiene que cerrar la cámara al salir de la pantalla?
- b) ¿Por qué la foto de CameraX pasa por `girar` antes de guardarla? ¿Para qué es `imagen.close()`?
- c) ¿Qué se ve sin el permiso? ¿Por qué también está desactivado **Cámara del sistema**, si quien usa la cámara en ese caso es otra app?

**Respuesta.**

- a) Une la cámara trasera (`CameraSelector.DEFAULT_BACK_CAMERA`) y sus dos casos de uso, la vista previa (`previa`) y las fotos (`captura`), al **ciclo de vida** de la pantalla (`propietario`). La cámara se abre cuando la pantalla se ve y se cierra sola cuando deja de verse: por eso la app no la cierra. `unbindAll()`, antes, suelta lo que hubiera unido de antes.
- b) El sensor de la cámara no siempre está en la misma posición que la pantalla, y la foto puede llegar girada: `imageInfo.rotationDegrees` dice cuántos grados hay que girarla para que se vea derecha, y `girar` la gira antes de guardarla. `imagen.close()` libera la imagen de la cámara, que la necesita para la foto siguiente.
- c) La vista previa es el panel gris con `Sin permiso de cámara`, y los dos botones están desactivados (`activos = permiso`); la app no se cierra. **Cámara del sistema** depende también del permiso porque el manifiesto declara `CAMERA`: sin esa línea, abrir la app Cámara no necesitaría permiso, pero si el manifiesto lo declara, Android exige que esté concedido también para eso.

([A44, paso 1](actividades/A44-camara.md#paso-1--crear-camara-con-camerax-y-el-permiso), [paso 5](actividades/A44-camara.md#paso-5--el-detalle-la-foto-de-la-cámara-del-sistema), [paso 6](actividades/A44-camara.md#paso-6--el-detalle-la-vista-previa-con-camerax), [paso 7](actividades/A44-camara.md#paso-7--el-detalle-la-foto-con-camerax) y [«Denegar el permiso»](actividades/A44-camara.md#2-denegar-el-permiso); [UD4, apartado 5](apuntes.md#5-la-cámara-y-las-imágenes).)

**7.** De [A45](actividades/A45-video.md): `estadoVideo`, de `EstadoVideo.kt` ([paso 2](actividades/A45-video.md#paso-2--la-pieza-de-los-estados)), y el principio de `PantallaVideo`, de `MainActivity.kt` ([paso 5](actividades/A45-video.md#paso-5--el-detalle-el-reproductor-y-su-oyente)). `estadoVideo(estado: Int, reproduciendo: Boolean, error: PlaybackException?): String`; `crearReproductor(context: Context): ExoPlayer` crea el reproductor, le da `R.raw.video` y llama a `prepare()`; `video` es ese `ExoPlayer`; `estado`, en la pantalla, es un `String` guardado con `remember { mutableStateOf("preparando…") }`, y `oyente`, un `Player.Listener`.

```kotlin
fun estadoVideo(estado: Int, reproduciendo: Boolean, error: PlaybackException?): String = when {
    error != null -> "error: ${error.errorCodeName}"
    estado == Player.STATE_ENDED -> "terminado"
    reproduciendo -> "reproduciendo"
    estado == Player.STATE_READY -> "en pausa"
    else -> "preparando…"
}
```

```kotlin
    val video = remember { crearReproductor(context) } // se crea una vez, no en cada recomposición
    // El oyente recibe cada cambio del reproductor; al salir, se libera el reproductor
    DisposableEffect(Unit) {
        val oyente = object : Player.Listener {
            override fun onEvents(player: Player, events: Player.Events) {
                estado = estadoVideo(player.playbackState, player.isPlaying, player.playerError)
            }
        }
        video.addListener(oyente)
        onDispose { video.release() }
    }
```

En una copia del proyecto terminado de A45, en `app/build.gradle.kts`, cambia `targetSdk = 36` por `targetSdk = 37`, pulsa **Sync Now** y ▶.

- a) ¿Por qué el error es la primera condición del `when`, y `terminado` va antes que `reproduciendo` y `en pausa`?
- b) ¿Qué dice la pantalla con `targetSdk = 37`? ¿Se cierra la app? ¿Por qué?
- c) ¿Por qué `crearReproductor` va dentro de `remember`? ¿Qué hace `onDispose`, y cuándo se ejecuta?
- d) ¿Por qué `onEvents` vuelve a calcular el estado entero con lo que dice el reproductor, en lugar de cambiarlo según el aviso que acaba de llegar?

**Respuesta.**

- a) Un `when` sin argumento se queda con la primera condición que se cumple. El error va primero porque puede llegar en cualquier estado, y es lo que hay que mostrar. `terminado` va antes que los otros dos porque, al llegar al final, el reproductor también está parado: preguntando antes por `STATE_ENDED`, sale `terminado` y no otra cosa.
- b) `Vídeo: error: ERROR_CODE_DECODING_FAILED`. La app no se cierra: el decodificador de vídeo del emulador falla con `targetSdk = 37`, el reproductor avisa con un error (`playerError` deja de ser `null`), y la pantalla lo muestra como un estado más. Es el control de errores del reproductor.
- c) Cada cambio de `estado` vuelve a ejecutar `PantallaVideo`; sin `remember`, cada vez se crearía y se prepararía otro reproductor. Con `remember`, se crea una sola vez. `onDispose` se ejecuta cuando `PantallaVideo` deja de mostrarse (por ejemplo, al cerrar la app), y libera el reproductor con `release()`, y con él su oyente y el decodificador.
- d) Los avisos no siempre llegan en el orden que se espera (al acabar, puede avisar primero de que ya no reproduce y después de que ha terminado), y `onEvents` puede traer varios cambios juntos. Preguntando cada vez por el estado entero (`playbackState`, `isPlaying` y `playerError`), la pantalla dice siempre lo que es verdad, llegue como llegue.

([A45, paso 1](actividades/A45-video.md#paso-1--crear-video-con-media3-y-poner-el-vídeo), [paso 2](actividades/A45-video.md#paso-2--la-pieza-de-los-estados), [paso 5](actividades/A45-video.md#paso-5--el-detalle-el-reproductor-y-su-oyente) y [«Un error del reproductor»](actividades/A45-video.md#1-un-error-del-reproductor); [UD4, apartado 6](apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores).)

**8.** De [A46, paso 5](actividades/A46-grabar-audio.md#paso-5--el-detalle-grabar): `empezarGrabacion`, de `Grabadora.kt`, y la función `parar`, de `PantallaGrabadora`. `empezarGrabacion(context: Context): MediaRecorder`; `archivoGrabacion(context: Context): File` es `grabacion.m4a`, en `context.filesDir`; `pararGrabacion(grabador: MediaRecorder)` llama a `stop()` y a `release()`; en la pantalla, `grabador` es un `MediaRecorder?`, `hayGrabacion` un `Boolean` y `estado` un `String`, los tres guardados con `remember`.

```kotlin
fun empezarGrabacion(context: Context): MediaRecorder {
    val grabador = if (Build.VERSION.SDK_INT >= 31) MediaRecorder(context) else @Suppress("DEPRECATION") MediaRecorder()
    grabador.setAudioSource(MediaRecorder.AudioSource.MIC) // de dónde: el micrófono
    grabador.setOutputFormat(MediaRecorder.OutputFormat.MPEG_4) // el contenedor: MP4
    grabador.setAudioEncoder(MediaRecorder.AudioEncoder.AAC) // el códec: AAC
    grabador.setOutputFile(archivoGrabacion(context).path) // adónde
    grabador.prepare()
    grabador.start()
    return grabador
}
```

```kotlin
    fun parar() {
        grabador?.let { pararGrabacion(it) }
        grabador = null
        hayGrabacion = true
        val kb = archivoGrabacion(context).length() / 1024
        estado = "Grabación: $kb KB"
    }
```

En una copia del proyecto terminado de A46, borra `@Suppress("DEPRECATION") ` de la línea de `val grabador` y pulsa *Build > Make Project*. Mira la ventana **Build**.

- a) ¿Qué dicen `setOutputFormat` y `setAudioEncoder`? ¿Qué diferencia hay entre el contenedor y el códec, y por qué el archivo es `.m4a`?
- b) Sin `@Suppress("DEPRECATION")`, ¿compila? ¿Qué sale en **Build**? ¿Por qué hay dos formas de crear el `MediaRecorder`?
- c) ¿Por qué la pantalla guarda el grabador en `grabador` mientras graba, y lo pone a `null` en `parar`? ¿Qué cambia en los botones con eso?
- d) Si se pulsa **Grabar** y, enseguida, **Parar**, la app se cierra. ¿Qué línea falla, y por qué?

**Respuesta.**

- a) `setOutputFormat(MPEG_4)` dice el **contenedor**, MP4: el archivo que lleva dentro la pista de sonido. `setAudioEncoder(AAC)` dice el **códec**, AAC: cómo se codifica y se comprime el sonido dentro de esa pista. `.m4a` es la extensión de un MP4 que solo lleva sonido.
- b) Compila (`BUILD SUCCESSFUL`), pero **Build** muestra un aviso:

  ```
  w: file:///C:/dam/pmdm/c4/grabadora/app/src/main/java/dam/grabadora/Grabadora.kt:21:81 'constructor(): MediaRecorder' is deprecated. Deprecated in Java.
  ```

  `MediaRecorder()`, sin contexto, está en desuso desde Android 12 (API 31), donde se usa `MediaRecorder(context)`. La app funciona desde la API 24, y en esas versiones solo existe el constructor antiguo: `Build.VERSION.SDK_INT` dice en qué versión está y se usa el que toca. `@Suppress("DEPRECATION")` solo le dice al compilador que se sabe, y quita el aviso.
- c) Porque `parar` necesita el mismo grabador para pararlo y liberarlo. Ponerlo a `null` dice que ya no se graba: `grabando = grabador != null` pasa a `false`, el primer botón vuelve a decir **Grabar**, y **Escuchar** se activa (`puedeEscuchar = hayGrabacion && grabador == null`).
- d) Falla `grabador.stop()`, en `pararGrabacion`: sin ningún sonido grabado, el archivo no se puede cerrar como un MP4 válido, y `MediaRecorder` lo avisa con un `RuntimeException` que nadie captura, así que la app se cierra.

([A46, paso 5](actividades/A46-grabar-audio.md#paso-5--el-detalle-grabar) y [«Parar sin haber grabado»](actividades/A46-grabar-audio.md#1-parar-sin-haber-grabado); [UD4, apartado 13](apuntes.md#13-grabar-audio).)

### valora

**9.** De la [semana 11](../proyectos/valora/guia.md#semana-11--el-sonido-y-la-animación-al-guardar) de valora, `PantallaValorar.kt`: la fila de **Guardar**, el diálogo y la pieza `Estrella`. `uiState` es el estado del `ValoraViewModel`; `completa(v: Valoracion): Boolean` dice si tiene las tres notas; `error` es un `String?` y `preguntando` y `celebrando` son `Boolean`, los tres guardados con `rememberSaveable`; `validarComentario(texto: String): String?` devuelve el error o `null`; `viewModel.guardar()` no recibe ni devuelve nada, y `reproducirSonido(context: Context, alTerminar: () -> Unit)` y `Crecer(grande: Boolean, escala: Float, alTerminar: () -> Unit, content: @Composable () -> Unit)` son los de A41 y A42, tal cual.

```kotlin
            Row(verticalAlignment = Alignment.CenterVertically) {
                BotonGuardar(activo = completa(uiState.nueva) && uiState.enCentro, onGuardar = {
                    error = validarComentario(uiState.nueva.comentario)
                    if (error == null) preguntando = true
                })
                Estrella(grande = celebrando, alTerminar = { celebrando = false })
            }
```

```kotlin
        DialogoGuardar(
            onConfirmar = {
                preguntando = false
                viewModel.guardar()
                reproducirSonido(context) {}
                celebrando = true
            },
            onCancelar = { preguntando = false }
        )
```

```kotlin
@Composable
fun Estrella(grande: Boolean, alTerminar: () -> Unit) {
    Box(modifier = Modifier.size(80.dp), contentAlignment = Alignment.Center) {
        Crecer(grande = grande, escala = 2f, alTerminar = alTerminar) {
            Text("★", fontSize = 30.sp, color = MaterialTheme.colorScheme.primary)
        }
    }
}
```

- a) ¿Por qué el sonido y la animación van en `onConfirmar`, y no en el `onGuardar` de `BotonGuardar`?
- b) ¿Qué es el `{}` de `reproducirSonido(context) {}`? ¿Se libera el reproductor igualmente?
- c) Al confirmar, la estrella crece al doble y vuelve a su tamaño. ¿Qué pasa, paso a paso, con `celebrando` y con el valor final de `Crecer` para que vuelva sola?
- d) ¿Por qué la estrella va en una `Box` de 80 dp?

**Respuesta.**

- a) El sonido y la animación celebran que se ha **guardado**, no que se ha pulsado. Al pulsar **Guardar** todavía puede no guardarse nada: si el comentario tiene un error, no se pregunta; y en el diálogo se puede cancelar. `onConfirmar` es el único sitio donde se guarda de verdad (`viewModel.guardar()`).
- b) Es el `alTerminar` de `reproducirSonido`: una función que no hace nada, porque a valora no le hace falta saber cuándo acaba el «ding». El reproductor se libera igualmente: `it.release()` está dentro de `setOnCompletionListener`, antes de llamar a `alTerminar()`.
- c) `celebrando = true` cambia el valor final de `Crecer` de 1 a 2, y la estrella crece en medio segundo. Al llegar, `Crecer` avisa con `alTerminar`, que pone `celebrando = false`: el valor final vuelve a ser 1 y la estrella encoge en otro medio segundo. Al terminar de encoger vuelve a avisar, y `celebrando = false` no cambia nada, porque ya lo era.
- d) `Modifier.scale` cambia cómo se dibuja la estrella, no el sitio que ocupa. La `Box` de 80 dp le reserva sitio para crecer al doble sin empujar ni tapar **Guardar**.

([semana 11](../proyectos/valora/guia.md#semana-11--el-sonido-y-la-animación-al-guardar); [A41, paso 4](actividades/A41-sonido.md#paso-4--la-pieza-que-reproduce-el-sonido) y [A42, paso 4](actividades/A42-animacion.md#paso-4--la-pieza-que-anima); [UD4, apartado 4](apuntes.md#4-animaciones).)

**10.** De la [semana 11](../proyectos/valora/guia.md#semana-11--el-sonido-y-la-animación-al-guardar) de valora, la misma línea de `PantallaValorar` (`celebrando` es un `Boolean` guardado con `rememberSaveable`):

```kotlin
                Estrella(grande = celebrando, alTerminar = { celebrando = false })
```

En una copia recién hecha de la semana 11, cambia `alTerminar = { celebrando = false }` por `alTerminar = { }`. Pulsa ▶ y, desde el centro, como en la semana 11, guarda dos valoraciones seguidas.

- a) ¿Qué hace la estrella con la primera valoración, y qué con la segunda? ¿Suena el «ding» las dos veces?
- b) ¿Por qué la segunda vez la estrella no se anima? ¿Qué tendría que cambiar para que una animación implícita vuelva a empezar?

**Respuesta.**

- a) Con la primera valoración, suena el «ding» y la estrella crece al doble y **se queda grande**. Con la segunda, vuelve a sonar el «ding», pero la estrella no hace nada: sigue grande.
- b) Nadie vuelve a poner `celebrando = false`, así que el valor final de `Crecer` se queda en 2. La segunda vez, `celebrando = true` no cambia el estado (ya era `true`): no cambia el valor final y no empieza ninguna animación. Una animación implícita solo empieza cuando cambia su valor final; para volver a crecer, antes tiene que volver a 1, que es lo que hace `alTerminar = { celebrando = false }`. El sonido no depende de ningún estado: `reproducirSonido` se llama en cada confirmación.

([semana 11](../proyectos/valora/guia.md#semana-11--el-sonido-y-la-animación-al-guardar); [UD4, apartado 4](apuntes.md#4-animaciones).)

**11.** De la [semana 11](../proyectos/valora/guia.md#semana-11--el-sonido-y-la-animación-al-guardar) de valora: `ding.wav`, copiado de A41 a `app\src\main\res\raw`, y la línea de `Sonido.kt` que lo usa. `MediaPlayer.create(context: Context, resid: Int)` devuelve un `MediaPlayer`, y `R.raw.ding` es un `Int`.

```kotlin
    val reproductor = MediaPlayer.create(context, R.raw.ding) // crea el reproductor y carga el archivo
```

En una copia recién hecha de la semana 11, borra el archivo `app\src\main\res\raw\ding.wav` (deja la carpeta y `Sonido.kt` como están) y pulsa *Build > Make Project*. Copia la primera línea del error.

- a) ¿Qué falla, y por qué es un error de compilación y no de ejecución?
- b) `Sonido.kt` es el de A41 tal cual, pero en valora empieza por `package dam.valora`. ¿De qué `R` es entonces `R.raw.ding`? ¿Por qué hay que copiar también `ding.wav`?

**Respuesta.**

- a) La primera línea del error, en la ventana **Build**, es:

  ```
  e: file:///C:/dam/pmdm/c4/valora-semana11/app/src/main/java/dam/valora/Sonido.kt:9:53 Unresolved reference 'raw'.
  ```

  Debajo salen otras tres (`setOnCompletionListener`, `it` y `start`) en las líneas siguientes: son consecuencia de la primera, porque sin `R.raw.ding` Kotlin no sabe qué es `reproductor`. Sin ningún archivo en `res/raw`, la clase `R` no tiene `raw`, y lo que no está en `R` no compila. Es un error de compilación porque los identificadores de `R` se generan al compilar, a partir de lo que hay en `res`: un medio que falta se descubre antes de que la app llegue al móvil, y no puede fallar allí.
- b) Del `R` de valora, `dam.valora.R`: cada app tiene su propia clase `R`, con sus propios recursos, y `R.raw.ding` se refiere al de su paquete. El código de A41 no lleva el sonido consigo; el `R.raw.ding` de valora solo existe si `ding.wav` está en el `res/raw` de valora. Por eso el paso 1 de la semana 11 copia el archivo.

([semana 11](../proyectos/valora/guia.md#semana-11--el-sonido-y-la-animación-al-guardar); [A41, «Un sonido que no existe»](actividades/A41-sonido.md#2-un-sonido-que-no-existe); [UD4, apartado 2](apuntes.md#2-los-medios-de-la-app-assets-y-resraw).)

**12.** De la [semana 12](../proyectos/valora/guia.md#semana-12--el-apk-logcat-y-la-documentación) de valora: las dos órdenes del APK, en la terminal de Android Studio, en la carpeta del proyecto.

```powershell
.\gradlew.bat assembleDebug
& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" install -r app\build\outputs\apk\debug\app-debug.apk
```

En una copia recién hecha de la semana 12, en la terminal de Android Studio, ejecuta la primera orden. Después, abre el APK con *Build > Analyze APK…* (elige `app\build\outputs\apk\debug\app-debug.apk`).

- a) ¿Qué hace cada orden, y qué quiere decir el `-r`? ¿En qué se diferencia `assembleDebug` de pulsar ▶?
- b) En el APK, ¿dónde está `ding.wav`? ¿Qué más lleva un APK dentro?
- c) ¿Con qué clave está firmado `app-debug.apk`? ¿Por qué no sirve para publicar valora, y qué haría falta para hacerlo?

**Respuesta.**

- a) `.\gradlew.bat assembleDebug` compila valora con Gradle y genera el APK de depuración, `app\build\outputs\apk\debug\app-debug.apk` (al probarlo, `BUILD SUCCESSFUL` y un archivo de unos 14 MB). `adb install -r` lo instala en el emulador en marcha; el `-r` reemplaza la valora que hubiera, conservando lo que tenía guardado. ▶ hace lo mismo que `assembleDebug` y además lo instala y lo abre; con la orden, el APK queda en un archivo que se puede instalar en otro móvil o en otro ordenador sin Android Studio.
- b) En `res/raw/ding.wav`, tal cual, con los 22 094 bytes del archivo: los medios de `res/raw` se empaquetan dentro del APK. Un APK es un zip con el código compilado (`classes.dex`, `classes2.dex`…), los recursos (`res/` y `resources.arsc`), el manifiesto (`AndroidManifest.xml`), las bibliotecas nativas (`lib/`) y la firma.
- c) Con la **clave de depuración** que Android Studio crea en el ordenador (al comprobarlo, el certificado dice `CN=Android Debug`). Sirve para instalar y depurar, pero no se publica: para publicar hace falta un APK de publicación (*release*), o un AAB para Google Play, firmado con una **clave propia**, que se crea una vez en un almacén de claves con su contraseña y se guarda, porque sin ella no se puede actualizar la app.

([semana 12](../proyectos/valora/guia.md#semana-12--el-apk-logcat-y-la-documentación); [UD4, apartado 8](apuntes.md#8-generar-el-apk) y [apartado 2](apuntes.md#2-los-medios-de-la-app-assets-y-resraw).)

**13.** De la [semana 12](../proyectos/valora/guia.md#semana-12--el-apk-logcat-y-la-documentación) de valora: dos filas del apartado «Permisos» de `README.md` y un comentario de `Sonido.kt` (de la semana 11).

```markdown
| `ACCESS_FINE_LOCATION` y `ACCESS_COARSE_LOCATION` | Saber si se está en el centro. La posición no se guarda: solo se calcula la distancia |
| `POST_NOTIFICATIONS` | Mostrar el recordatorio (desde Android 13 se pide al pulsar el botón) |
```

```kotlin
        it.release() // libera el reproductor: ya no hace falta
```

En una copia recién hecha de la semana 12, abre `app\src\main\AndroidManifest.xml` y `README.md` y compara los permisos del manifiesto con la tabla del README.

- a) ¿Cuántos permisos declara el manifiesto? ¿Están todos en la tabla? ¿Por qué el README dice para qué es cada uno, y no solo cuáles son?
- b) valora reproduce `ding.wav` y no pide ningún permiso para ello. ¿Por qué? Si en la semana 13 un equipo añade a valora una foto con CameraX, como en A44, ¿qué tiene que cambiar en el manifiesto y en el README?
- c) ¿Por qué el comentario de `it.release()` dice «ya no hace falta», y no «llama a release»?

**Respuesta.**

- a) Cinco: `INTERNET`, `ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION`, `POST_NOTIFICATIONS` y `ACCESS_NETWORK_STATE`. Están todos en la tabla, que tiene cuatro filas porque los dos de la ubicación van juntos. El README dice para qué es cada uno porque es lo que necesita saber quien lo lee (y quien instala la app): por qué la app pide la ubicación y qué hace con ella («la posición no se guarda»). Una lista de nombres no explica nada.
- b) Reproducir un sonido que va dentro de la app no necesita ningún permiso: `MediaPlayer` es parte de Android, y `ding.wav` va en el APK. Con una foto con CameraX, el manifiesto tendría que declarar `CAMERA` (y la app pedirlo mientras se usa, porque es peligroso), y el README, añadir esa fila a «Permisos», con su para qué, y los archivos nuevos a «Estructura».
- c) Un comentario dice **por qué** se hace algo, no lo que ya se lee en el código: que la línea llama a `release` se ve; lo que no se ve es que el reproductor se libera porque, al acabar el sonido, ya no se va a usar.

([semana 12](../proyectos/valora/guia.md#semana-12--el-apk-logcat-y-la-documentación); [A41, paso 1](actividades/A41-sonido.md#paso-1--crear-sonido-y-poner-el-sonido) y [A44, paso 1](actividades/A44-camara.md#paso-1--crear-camara-con-camerax-y-el-permiso); [UD4, apartado 10](apuntes.md#10-documentar).)

## Cuestiones sobre los apuntes

Estas preguntas aplican los [apuntes de la UD4](apuntes.md) a lo hecho en las actividades y en valora.

**14.** Con el [apartado 1 de los apuntes](apuntes.md#1-qué-es-una-aplicación-multimedia), sobre los medios y sus formatos, y los cuatro archivos multimedia de las actividades: `ding.wav` ([A41](actividades/A41-sonido.md#paso-1--crear-sonido-y-poner-el-sonido)), `foto.jpg` ([A44](actividades/A44-camara.md#paso-5--el-detalle-la-foto-de-la-cámara-del-sistema)), `video.mp4` ([A45](actividades/A45-video.md#paso-1--crear-video-con-media3-y-poner-el-vídeo)) y `grabacion.m4a` ([A46](actividades/A46-grabar-audio.md#paso-5--el-detalle-grabar)). En A43, en cambio, lo dibujado son dos listas, `puntos`, una `List<Offset>`, y `trazos`, una `List<List<Offset>>`.

- a) ¿Cuáles de los cuatro archivos son un contenedor con una pista codificada dentro, y con qué códec? ¿Qué formato tiene `ding.wav`, y por qué le va bien a un sonido de medio segundo?
- b) ¿Por qué `foto.jpg` es JPEG, y no PNG? ¿Para qué usaría una app PNG?
- c) El dibujo de `pizarra`, ¿es un mapa de bits o vectorial? ¿Qué pasa con él al hacer el lienzo más grande?

**Respuesta.**

- a) `video.mp4` y `grabacion.m4a`: los dos son un contenedor MP4. `video.mp4` lleva dentro una pista de vídeo H.264 (sin sonido), y `grabacion.m4a`, una pista de sonido AAC. `ding.wav` es WAV, con el sonido en PCM sin comprimir: pesa mucho para su duración, pero se reproduce sin decodificar, y en medio segundo lo que pesa no importa.
- b) JPEG comprime con pérdida: pesa poco y la pérdida apenas se nota en una foto, con muchos colores y sin bordes nítidos. PNG no pierde nada y admite transparencia, pero en una foto pesaría mucho más: se usa para iconos y dibujos.
- c) Vectorial: lo dibujado son posiciones (puntos y listas de puntos), y el `Canvas` lo vuelve a dibujar con órdenes (`drawCircle`, `drawPath`) cada vez. Por eso no se pixela: con un lienzo más grande, las líneas se dibujan otra vez, igual de nítidas. Las posiciones son píxeles, así que siguen en el mismo sitio contando desde arriba a la izquierda.

([UD4, apartado 1](apuntes.md#1-qué-es-una-aplicación-multimedia) y [apartado 11](apuntes.md#11-dibujar-con-canvas); [A41, paso 1](actividades/A41-sonido.md#paso-1--crear-sonido-y-poner-el-sonido), [A43, paso 4](actividades/A43-canvas-y-gestos.md#paso-4--dibujar-con-canvas), [A44, paso 5](actividades/A44-camara.md#paso-5--el-detalle-la-foto-de-la-cámara-del-sistema), [A45, paso 1](actividades/A45-video.md#paso-1--crear-video-con-media3-y-poner-el-vídeo) y [A46, paso 5](actividades/A46-grabar-audio.md#paso-5--el-detalle-grabar).)

**15.** Con el [apartado 2 de los apuntes](apuntes.md#2-los-medios-de-la-app-assets-y-resraw), sobre `res/raw` y `assets`, y cómo abren su medio A41 ([paso 4](actividades/A41-sonido.md#paso-4--la-pieza-que-reproduce-el-sonido)) y A45 ([paso 5](actividades/A45-video.md#paso-5--el-detalle-el-reproductor-y-su-oyente)). `R.raw.ding` y `R.raw.video` son `Int`; `context.packageName` es un `String` (`dam.video`), y `MediaItem.fromUri(uri: String)` devuelve un `MediaItem`.

```kotlin
    val reproductor = MediaPlayer.create(context, R.raw.ding) // crea el reproductor y carga el archivo
```

```kotlin
    video.setMediaItem(MediaItem.fromUri("android.resource://${context.packageName}/${R.raw.video}"))
```

- a) ¿Qué tienen en común los dos medios: dónde están en el proyecto, cómo se nombran en el código y dónde acaban al generar el APK?
- b) Si `ding.wav` estuviera en `assets`, ¿cómo se abriría? ¿Qué pasaría entonces con un nombre mal escrito?
- c) `video.mp4` pesa unos 125 KB y dura cinco segundos. ¿Por qué no se mete en `res/raw` un vídeo de media hora, y qué se hace con él?

**Respuesta.**

- a) Los dos están en `app/src/main/res/raw`, sin declararlos en ninguna parte; en el código se nombran por su identificador de la clase `R` (`R.raw.ding`, `R.raw.video`), un `Int`, y no por su ruta; y al generar el APK se empaquetan dentro de él, en `res/raw`. En A45, el número de `R.raw.video` va dentro de una dirección `android.resource://dam.video/…`, porque `MediaItem` recibe una dirección.
- b) Por su ruta, con `context.assets.open("ding.wav")`: los archivos de `assets` no tienen identificador. Un nombre mal escrito compilaría, y el error saldría al ejecutar, al intentar abrirlo; con `res/raw`, el proyecto no compila.
- c) Todo lo que va en `res/raw` va dentro del APK y lo hace más grande: un vídeo de media hora haría enorme la app. Los vídeos largos y la música se descargan de Internet y se reproducen mientras llegan (*streaming*): Media3 acepta también una URL.

([UD4, apartado 2](apuntes.md#2-los-medios-de-la-app-assets-y-resraw) y [apartado 6](apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores); [A41, paso 4](actividades/A41-sonido.md#paso-4--la-pieza-que-reproduce-el-sonido) y [A45, paso 5](actividades/A45-video.md#paso-5--el-detalle-el-reproductor-y-su-oyente).)

**16.** Con el [apartado 5 de los apuntes](apuntes.md#5-la-cámara-y-las-imágenes), sobre procesar y convertir una imagen, y el [apartado 7](apuntes.md#7-convertir-y-procesar-audio-y-vídeo), sobre el audio y el vídeo: `girar`, de `Foto.kt`, en [A44, paso 7](actividades/A44-camara.md#paso-7--el-detalle-la-foto-con-camerax). `girar(foto: Bitmap, grados: Int): Bitmap`; `matriz` es una `Matrix`, y `postRotate` recibe un `Float`.

```kotlin
fun girar(foto: Bitmap, grados: Int): Bitmap {
    if (grados == 0) return foto
    val matriz = Matrix()
    matriz.postRotate(grados.toFloat())
    return Bitmap.createBitmap(foto, 0, 0, foto.width, foto.height, matriz, true)
}
```

- a) En A44, ¿qué línea **procesa** la foto y cuál la **convierte**? ¿Qué diferencia hay entre las dos cosas?
- b) ¿Por qué se gira antes de guardar, y no después? ¿Cuánto ocupa en memoria la foto de CameraX del emulador, de 960 × 1280, y una de 4000 × 3000?
- c) En A46, ¿se convierte algo al grabar? Si se quisiera recortar el vídeo de A45 a sus dos primeros segundos, ¿con qué se haría, y por qué no conviene hacerlo en el hilo principal?

**Respuesta.**

- a) `Bitmap.createBitmap(…, matriz, true)`, en `girar`, **procesa** la foto: la cambia (la gira) y sigue siendo un mapa de bits. `foto.compress(Bitmap.CompressFormat.JPEG, 80, salida)`, en `guardarJpeg`, la **convierte**: la pasa de mapa de bits a otro formato, JPEG. Procesar es cambiar el medio; convertir, pasarlo de un formato a otro.
- b) Para guardar la foto ya bien, derecha, y que se vea así al leerla del archivo. En memoria, un `Bitmap` ocupa 4 bytes por píxel: 960 × 1280 × 4 = 4 915 200 bytes, unos 4,7 MB; una de 4000 × 3000, unos 48 MB. Por eso las fotos grandes se reducen antes de mostrarlas o guardarlas.
- c) Sí: grabar también es convertir. Lo que entra por el micrófono se codifica con un códec, AAC, y se guarda en un contenedor, MP4. Para recortar el vídeo se usaría Media3 Transformer, con un `ClippingConfiguration` entre los dos tiempos: lee el vídeo, lo decodifica, lo recorta, lo vuelve a codificar y lo escribe en un archivo. Tarda, y en el hilo principal la pantalla se quedaría parada hasta terminar: se hace fuera de él, mostrando el progreso.

([UD4, apartado 5](apuntes.md#5-la-cámara-y-las-imágenes) y [apartado 7](apuntes.md#7-convertir-y-procesar-audio-y-vídeo); [A44, paso 5](actividades/A44-camara.md#paso-5--el-detalle-la-foto-de-la-cámara-del-sistema) y [paso 7](actividades/A44-camara.md#paso-7--el-detalle-la-foto-con-camerax); [A46, paso 5](actividades/A46-grabar-audio.md#paso-5--el-detalle-grabar).)
