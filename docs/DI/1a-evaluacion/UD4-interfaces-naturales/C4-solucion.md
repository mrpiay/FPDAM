# DI · Cuestionario C4 · soluciones

Las salidas son las reales: las que dan Python y pytest al ejecutar cada cambio sobre una copia del programa terminado de cada actividad o de `pasos\semanaNN\` de valora, sin cámara ni micrófono. Los tiempos de pytest (`in 2.13s`) cambian de un equipo a otro y de una vez a otra.

## Cuestiones sobre las actividades y el proyecto

### Las actividades

**1.** De [A41, paso 6](actividades/A41-teachable-machine.md#paso-6--el-modelo-con-una-foto), `modelo.py`. `ETIQUETAS` es la ruta (`Path`) de `labels.txt`; `lineas` y `clases`, dos `list[str]`; `red`, la red del modelo (`cv2.dnn.Net`); `imagen`, una imagen de OpenCV (`numpy.ndarray`, en BGR); `entrada`, la imagen preparada para el modelo (`numpy.ndarray`), y `confianzas`, un `numpy.ndarray` con una confianza por clase. `TAMANO` es el `int` 224, y `clasificar(red, clases, imagen)` devuelve una tupla `(str, float)`.

```python
    lineas = ETIQUETAS.read_text(encoding="utf-8").splitlines()
    clases = [linea.split(" ", 1)[1] for linea in lineas if linea.strip()]
    return red, clases


def clasificar(red, clases, imagen):
    """La clase más probable de una imagen de OpenCV y su confianza, de 0 a 1."""
    # La imagen se prepara como las muestras con las que se entrenó: un cuadrado del centro,
    # de 224 × 224, en RGB (OpenCV la tiene en BGR) y con cada valor llevado de 0..255 a -1..1
    entrada = cv2.dnn.blobFromImage(imagen, 1 / 127.5, (TAMANO, TAMANO), (127.5, 127.5, 127.5),
                                    swapRB=True, crop=True)
    red.setInput(entrada)
    confianzas = red.forward()[0]           # una confianza por clase, en el orden de labels.txt
    mejor = int(np.argmax(confianzas))
    return clases[mejor], float(confianzas[mejor])
```

- a) `labels.txt` tiene las líneas `0 Bolígrafo`, `1 Libreta` y `2 Nada`. ¿Qué queda en `clases`? ¿Para qué sirve `if linea.strip()`?
- b) ¿Qué es `mejor`, y por qué `clases[mejor]` es el nombre de la clase que ve el modelo?
- c) ¿Por qué la imagen se prepara con un cuadrado del centro de 224 × 224, con `swapRB=True` y con valores de -1 a 1 antes de dársela al modelo?
- d) Si en Teachable Machine se añade una cuarta clase y se copian a la carpeta el modelo y el `labels.txt` nuevos, ¿qué hay que cambiar en este código? ¿Por qué?

**Respuesta.**

- a) `clases` es `["Bolígrafo", "Libreta", "Nada"]`. `linea.split(" ", 1)` parte cada línea solo por el **primer** espacio, en el número y el resto, y `[1]` se queda con el nombre (así, un nombre con espacios llegaría entero). `if linea.strip()` salta las líneas vacías, como una última línea en blanco: con ella, `split(" ", 1)` daría una lista de un solo elemento y `[1]` un `IndexError`.
- b) `mejor` es la **posición** de la confianza más alta (`np.argmax`). El modelo da las confianzas en el orden de `labels.txt`, el mismo orden en que se ha llenado `clases`: la posición de la confianza más alta es la posición del nombre de esa clase. Se devuelven el nombre y su confianza, de 0 a 1.
- c) El modelo reconoce bien lo que se parece a sus muestras, y Teachable Machine entrenó con imágenes cuadradas de 224 × 224, en RGB y con valores de -1 a 1. `blobFromImage` hace la imagen igual: `crop=True` recorta el cuadrado del centro, `swapRB=True` pasa de BGR, el orden de OpenCV, a RGB, y restar 127,5 y multiplicar por 1/127,5 lleva cada valor de 0..255 a -1..1. Con otra preparación, el modelo recibiría algo distinto de lo que aprendió y se equivocaría más.
- d) Nada. El código no sabe cuántas clases hay ni cómo se llaman: los nombres salen de `labels.txt`, y las confianzas del modelo, que siempre van juntos. `cargar_modelo` leería cuatro nombres, y la ventana llenaría su lista con ellos.

([A41, paso 6](actividades/A41-teachable-machine.md#paso-6--el-modelo-con-una-foto), su [«Más práctica»](actividades/A41-teachable-machine.md#más-práctica) y [UD4, apartado 10](apuntes-reconocer-disenar-y-probar.md#10-entrenar-un-modelo-propio-con-teachable-machine).)

**2.** De [A41, paso 7](actividades/A41-teachable-machine.md#paso-7--el-modelo-en-la-ventana), `ventana.py`. `UMBRAL` es un `float` de la clase `VentanaModelo`; `imagen`, una imagen de OpenCV (`numpy.ndarray`); `self.red`, la red del modelo, y `self.clases`, una `list[str]`; `modelo.clasificar(red, clases, imagen)` devuelve `(clase, confianza)`, un `str` y un `float`; `self.resultado` y `self.imagen` son `QLabel`; `self.lista`, un `QListWidget`; `self.camara`, un `cv2.VideoCapture`; `self.temporizador`, un `QTimer`, y `self.mostrar(imagen)` pone la imagen en `self.imagen`. `encender_camara(self, encender)`, con `encender` un `bool`, está conectado con la señal `toggled` del botón marcable `self.boton_camara` (`QPushButton`).

```python
    UMBRAL = 0.8            # por debajo de esta confianza, la lista no cambia

    def encender_camara(self, encender):
        if encender:
            self.camara = cv2.VideoCapture(0)
            if not self.camara.isOpened():
                self.resultado.setText("No se ha podido abrir la cámara")
                self.boton_camara.setChecked(False)     # vuelve a llamar a este método, con False
                return
            self.temporizador.start(66)                 # unas 15 imágenes por segundo

    def procesar(self, imagen):
        """Muestra la imagen y, si el modelo está seguro, marca en la lista la clase que ve."""
        self.mostrar(imagen)
        clase, confianza = modelo.clasificar(self.red, self.clases, imagen)
        self.resultado.setText(f"Modelo: {clase} ({confianza:.2f})")
        if confianza >= self.UMBRAL:
            self.lista.setCurrentRow(self.clases.index(clase))
```

- a) Con «Bolígrafo» marcado en la lista, el modelo da `("Libreta", 0.55)`. ¿Qué cambia en la ventana y qué no? ¿Para qué sirve el umbral?
- b) ¿Por qué el modelo marca la clase con `setCurrentRow`, el mismo método con el que la lista se marca con el ratón o con las flechas?
- c) Si la cámara no se abre, ¿qué pasa al llamar a `self.boton_camara.setChecked(False)`? ¿Por qué la cámara está apagada al abrir la ventana y solo se enciende con el botón?

**Respuesta.**

- a) La etiqueta pasa a decir `Modelo: Libreta (0.55)`, pero la lista sigue con «Bolígrafo» marcado: 0,55 no llega a 0,8. El umbral evita que una imagen dudosa haga algo: por debajo, el modelo no está seguro, y la ventana solo lo escribe (retroalimentación) sin cambiar nada.
- b) Porque así la ventana no distingue de dónde llega la elección: del modelo, del ratón o del teclado, es la misma fila marcada. El modelo es un atajo, y la lista se puede usar siempre sin él: es la **alternativa** de teclado y ratón.
- c) `setChecked(False)` desmarca el botón, eso emite `toggled(False)` y vuelve a llamar a `encender_camara`, ahora con `False`: para el temporizador, suelta la cámara y la etiqueta de la imagen dice «Cámara apagada», mientras `self.resultado` sigue diciendo «No se ha podido abrir la cámara». Así el botón nunca se queda marcado con la cámara cerrada. La cámara empieza apagada por **privacidad**: solo se enciende cuando se pide, y el botón marcado dice que está encendida.

([A41, paso 7](actividades/A41-teachable-machine.md#paso-7--el-modelo-en-la-ventana), [UD4, apartado 2](apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo) y [apartado 6](apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).)

**3.** De [A42, paso 2](actividades/A42-gestos-de-la-mano.md#paso-2--el-reconocedor-con-una-foto), `reconocedor.py`. `reconocedor` es el reconocedor de gestos de MediaPipe (`vision.GestureRecognizer`); `imagen`, una imagen de OpenCV (`numpy.ndarray`); `rgb`, la imagen que se le pasa a MediaPipe (`numpy.ndarray`); `resultado`, lo que devuelve `recognize` (un `GestureRecognizerResult`, con `gestures`, una lista con la lista de gestos de cada mano), y `mejor`, un gesto, con `category_name` (`str`) y `score` (`float`). `reconocer` devuelve `(str, float)`.

```python
def reconocer(reconocedor, imagen):
    """El gesto más probable de una imagen de OpenCV y su confianza. Sin mano: ("Sin mano", 0.0)."""
    rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)           # OpenCV da BGR; MediaPipe trabaja en RGB
    resultado = reconocedor.recognize(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
    if not resultado.gestures:
        return "Sin mano", 0.0
    mejor = resultado.gestures[0][0]                        # de la primera mano, el gesto más probable
    return mejor.category_name, mejor.score
```

En una copia del programa terminado de A42, con `gesture_recognizer.task`, `fist.jpg` y `thumb_up.jpg`, ejecuta `python reconocedor.py fist.jpg` y `python reconocedor.py thumb_up.jpg`, y copia la última línea de cada una. Después cambia la línea

```python
    rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)           # OpenCV da BGR; MediaPipe trabaja en RGB
```

por `rgb = imagen`, vuelve a ejecutar las dos órdenes y copia la última línea de cada una.

- a) ¿Qué cambia, y por qué?
- b) ¿Cuándo devuelve `reconocer` la tupla `("Sin mano", 0.0)` y cuándo un gesto llamado `"None"`?
- c) ¿Por qué `reconocer` se puede probar con una foto, sin cámara ni ventana, y después usarse igual con la cámara?

**Respuesta.**

Sin cambiar nada:

```
Closed_Fist  0.90
Thumb_Up  0.74
```

Con `rgb = imagen`:

```
Sin mano  0.00
Sin mano  0.00
```

- a) Con el cambio, el modelo ya no encuentra la mano en ninguna de las dos fotos. OpenCV guarda los colores en orden **BGR** (azul, verde, rojo) y MediaPipe los lee en **RGB**: sin `cvtColor`, el rojo y el azul se intercambian, la piel sale azulada y la imagen ya no se parece a las manos con las que se entrenó el modelo. `resultado.gestures` llega vacío y `reconocer` devuelve `("Sin mano", 0.0)`.
- b) `("Sin mano", 0.0)`, cuando el modelo no localiza ninguna mano: la lista de gestos viene vacía. `"None"` llega cuando sí hay una mano, pero no hace ninguno de los siete gestos; puede llegar incluso con mucha confianza.
- c) Porque recibe una imagen y no sabe de dónde viene: una foto leída con `cv2.imread` y un fotograma de la cámara son el mismo tipo de imagen de OpenCV. Con una foto, el resultado es siempre el mismo, y se comprueba sin depender de la luz ni de la cámara.

([A42, paso 2](actividades/A42-gestos-de-la-mano.md#paso-2--el-reconocedor-con-una-foto), [UD4, apartado 4](apuntes-reconocer-disenar-y-probar.md#4-los-gestos-de-la-mano) y [apartado 11](apuntes-reconocer-disenar-y-probar.md#11-la-cámara-en-una-ventana-de-qt).)

**4.** De [A43, paso 3](actividades/A43-la-voz.md#paso-3--las-órdenes-de-la-grabación), `voz.py`. `ORDENES` es una `list[str]`; `modelo`, el modelo de voz (`vosk.Model`); `frecuencia`, un `int` (muestras por segundo); `gramatica`, un `str` con una lista en JSON; `resultado`, un `str` con el JSON que devuelve Vosk; `texto`, un `str`, y `palabra`, un `str`. `crear_reconocedor` devuelve un `vosk.KaldiRecognizer`, y `ordenes_en`, una `list[str]`.

```python
ORDENES = ["rojo", "verde", "azul"]


def crear_reconocedor(modelo, frecuencia=FRECUENCIA):
    """Un reconocedor que solo busca las órdenes; «[unk]» (desconocido) recoge todo lo demás."""
    gramatica = json.dumps(ORDENES + ["[unk]"])
    return vosk.KaldiRecognizer(modelo, frecuencia, gramatica)


def ordenes_en(resultado):
    """Las órdenes que hay en un resultado de Vosk, un texto JSON como '{"text" : "rojo"}'."""
    texto = json.loads(resultado)["text"]
    return [palabra for palabra in texto.split() if palabra in ORDENES]
```

- a) ¿Qué es la gramática que recibe el reconocedor? ¿Para qué está `"[unk]"` en ella?
- b) ¿Qué devuelve `ordenes_en('{"text" : "[unk] verde"}')`? ¿Y `ordenes_en('{"text" : ""}')`? ¿Por qué?
- c) ¿Por qué las órdenes son tres palabras cortas y distintas entre sí, y no frases como «pon el panel en rojo»?

**Respuesta.**

- a) La gramática es la **lista cerrada** de palabras entre las que puede elegir el reconocedor: las tres órdenes y `"[unk]"`. Con pocas palabras posibles, acierta más con las órdenes. `"[unk]"`, la palabra desconocida, recoge todo lo que no es una orden: sin ella, el reconocedor tendría que convertir cualquier cosa que se diga en «rojo», «verde» o «azul».
- b) `['verde']` y `[]`. `json.loads` saca el texto del JSON, `split()` lo parte en palabras, y solo se quedan las que están en `ORDENES`: `"[unk]"` se descarta, y un texto vacío no tiene ninguna palabra.
- c) Son los criterios de la voz: **pocas órdenes, cortas y distintas entre sí**. Con palabras que no se parecen, el reconocedor las confunde menos, y la persona las recuerda sin leer nada. Una frase larga tiene más partes que se pueden reconocer mal. Además, cada orden hace lo mismo que su botón, así que todo se puede hacer también sin voz.

([A43, paso 3](actividades/A43-la-voz.md#paso-3--las-órdenes-de-la-grabación), [UD4, apartado 3](apuntes-reconocer-disenar-y-probar.md#3-la-voz) y [apartado 12](apuntes-reconocer-disenar-y-probar.md#12-órdenes-de-voz-con-vosk).)

**5.** De [A43, paso 5](actividades/A43-la-voz.md#paso-5--el-micrófono), `ventana.py`. sounddevice llama a `recibir_audio` con cada trozo de audio del micrófono: `datos`, el trozo (un *buffer* de bytes); `muestras`, un `int`; `instante`, los tiempos del trozo, y `estado`, un `sd.CallbackFlags`. `self.cola` es una `queue.Queue`; `self.temporizador`, un `QTimer` que llama a `escuchar` cada 100 ms; `self.reconocedor`, un `vosk.KaldiRecognizer`, y `self.aplicar(resultado)`, con `resultado` un `str` en JSON, escribe lo oído y pone el color de cada orden. `probar_wav(self, ruta)` (del paso 4) lee una grabación WAV a trozos y le pasa cada trozo a `procesar_audio`.

```python
    def recibir_audio(self, datos, muestras, instante, estado):
        # sounddevice llama a este método desde su propio hilo, no desde el de la ventana:
        # por eso no toca ningún control, solo deja el trozo de audio en la cola
        self.cola.put(bytes(datos))

    def escuchar(self):
        while not self.cola.empty():
            self.procesar_audio(self.cola.get())

    def procesar_audio(self, datos):
        """Da un trozo de audio al reconocedor; al terminar una frase, aplica sus órdenes."""
        if self.reconocedor.AcceptWaveform(datos):
            self.aplicar(self.reconocedor.Result())
```

- a) ¿Por qué `recibir_audio` solo deja el trozo en la cola y no le pasa el audio al reconocedor ni cambia el panel?
- b) ¿Qué hace `escuchar`, desde qué hilo se ejecuta, y por qué es un `QTimer` el que la llama?
- c) ¿Cuándo devuelve `True` `AcceptWaveform`, y qué tiene que hacer la persona que habla para que se aplique una orden?
- d) ¿Por qué la grabación (`probar_wav`) y el micrófono usan el mismo `procesar_audio`?

**Respuesta.**

- a) Porque sounddevice llama a `recibir_audio` desde **otro hilo**, no desde el de la ventana, y desde otro hilo no se deben tocar los controles de Qt. La cola sirve de buzón entre los dos hilos: el del micrófono deja los trozos y la ventana los recoge.
- b) `escuchar` vacía la cola: pasa cada trozo que haya a `procesar_audio`. La llama el `QTimer` de la ventana cada 100 ms, así que se ejecuta en el hilo de la ventana, y ahí sí se pueden cambiar el panel y la etiqueta. Entre una llamada y otra, la ventana sigue atendiendo los clics y las teclas, como con la cámara de las otras actividades.
- c) Cuando el reconocedor detecta un silencio y da por terminada una frase; entonces `Result()` da su texto en JSON y `aplicar` hace las órdenes. Por eso hay que hacer una **pausa** después de cada orden: mientras no hay silencio, la frase no termina y no se aplica nada.
- d) Para que la grabación pruebe exactamente el mismo camino que seguirá el micrófono: si con `python main.py grabacion.wav` el panel acaba en azul, `procesar_audio` y `aplicar` funcionan, y lo único que añade el micrófono es la cola y el temporizador. Una grabación da siempre el mismo resultado, sin depender del ruido.

([A43, paso 4](actividades/A43-la-voz.md#paso-4--la-ventana-con-la-grabación), [paso 5](actividades/A43-la-voz.md#paso-5--el-micrófono) y [UD4, apartado 12](apuntes-reconocer-disenar-y-probar.md#12-órdenes-de-voz-con-vosk).)

**6.** De [A44, paso 3](actividades/A44-el-cuerpo.md#paso-3--contar-repeticiones), `postura.py`. `UMBRAL` es un `int` de la clase `Contador`; `grados`, un `float` (el ángulo del codo); `self.repeticiones`, un `int`, y `self.doblado` y `doblado`, dos `bool`.

```python
class Contador:
    """Cuenta repeticiones: una cada vez que el codo pasa de doblado a estirado."""

    UMBRAL = 90             # grados: por debajo, el codo está doblado

    def __init__(self):
        self.repeticiones = 0
        self.doblado = False

    def actualizar(self, grados):
        doblado = grados < self.UMBRAL
        if self.doblado and not doblado:        # cambio de estado: de doblado a estirado
            self.repeticiones += 1
        self.doblado = doblado
```

En una copia del programa terminado de A44, ejecuta la orden del paso 3 y copia lo que sale:

```powershell
python -c "import postura; c = postura.Contador(); [c.actualizar(g) for g in (170, 60, 45, 165, 50, 170)]; print(c.repeticiones)"
```

Después cambia la línea `if self.doblado and not doblado:        # cambio de estado: de doblado a estirado` por `if doblado:`, vuelve a ejecutar la orden y copia lo que sale.

- a) ¿Qué sale antes y después del cambio? ¿Por qué?
- b) Con la cámara, que da unas 15 imágenes por segundo, ¿qué pasaría con el cambio al mantener el brazo doblado un segundo? ¿Para qué sirve guardar el estado anterior en `self.doblado`?
- c) ¿Por qué el contador se puede probar con una lista de números, sin cámara ni MediaPipe?

**Respuesta.**

Antes del cambio sale `2`; después, `3`.

- a) Los seis ángulos son estirado, doblado, doblado, estirado, doblado y estirado. Sin cambiar nada, se suma una repetición solo cuando el codo **pasa** de doblado a estirado: en 165 y en el último 170, dos veces. Con `if doblado:`, se suma una por cada ángulo por debajo de 90: 60, 45 y 50, tres veces, aunque las dos primeras son la misma flexión.
- b) Con el cambio, se sumaría una repetición por cada imagen con el brazo doblado: unas 15 por una sola flexión. `self.doblado` recuerda cómo estaba el codo en la imagen anterior, y así se cuenta el **cambio de estado**, no cada imagen.
- c) Porque `Contador` no sabe nada de cámaras ni de MediaPipe: recibe ángulos, números. Una lista inventada de ángulos hace de las imágenes, y la prueba da siempre lo mismo.

([A44, paso 3](actividades/A44-el-cuerpo.md#paso-3--contar-repeticiones), [UD4, apartado 5](apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada) y [apartado 13](apuntes-reconocer-disenar-y-probar.md#13-puntos-del-cuerpo-un-ángulo-un-umbral-y-repeticiones).)

**7.** De [A45, paso 2](actividades/A45-realidad-aumentada.md#paso-2--los-marcadores-para-imprimir), `generar_marcador.py`. `CARPETA` es la carpeta del programa (`Path`); `LADO` y `BORDE`, dos `int`; `OBJETOS`, un `dict[int, tuple[str, str]]` (número del marcador → nombre y descripción) y `DICCIONARIO`, el diccionario de marcadores de OpenCV, los dos importados de `marcadores.py`; `numero`, un `int`, y `marcador` y `con_borde`, dos imágenes de OpenCV (`numpy.ndarray`).

```python
LADO = 400                  # píxeles del marcador
BORDE = 50                  # margen blanco alrededor: sin él, el detector no ve dónde empieza el marcador


def main():
    for numero in OBJETOS:
        marcador = cv2.aruco.generateImageMarker(DICCIONARIO, numero, LADO)
        con_borde = cv2.copyMakeBorder(marcador, BORDE, BORDE, BORDE, BORDE, cv2.BORDER_CONSTANT, value=255)
        cv2.imwrite(str(CARPETA / f"marcador-{numero}.png"), con_borde)
        print(f"marcador-{numero}.png: {OBJETOS[numero][0]}")
```

En una copia del programa terminado de A45, ejecuta `python generar_marcador.py` y `python marcadores.py marcador-0.png`, y copia lo que sale. Después cambia `BORDE = 50` por `BORDE = 0` (deja el comentario), vuelve a ejecutar las dos órdenes y copia lo que sale.

- a) ¿Qué cambia, y por qué?
- b) ¿Qué tamaño, en píxeles, tiene `marcador-0.png` en cada caso?
- c) ¿Por qué `generar_marcador.py` importa `DICCIONARIO` y `OBJETOS` de `marcadores.py` en lugar de escribirlos otra vez?

**Respuesta.**

Sin cambiar nada:

```
marcador-0.png: Planta
marcador-1.png: Impresora
Marcadores: [0]
```

Con `BORDE = 0`:

```
marcador-0.png: Planta
marcador-1.png: Impresora
Marcadores: []
```

- a) Con `BORDE = 0`, los marcadores se generan igual, pero el detector ya no encuentra ninguno en `marcador-0.png`. El detector busca el contorno **negro sobre blanco** del marcador; sin margen blanco, el cuadrado negro llega hasta el borde de la imagen y no hay contorno que encontrar. Por eso se imprime sin recortar el margen.
- b) 500 × 500 con el borde (400 del marcador y 50 por cada lado) y 400 × 400 sin él.
- c) Para que el diccionario y los objetos estén en **un solo sitio**: el programa que genera los marcadores y el que los detecta usan los mismos. Si se añade un objeto o se cambia el diccionario, se cambia en `marcadores.py` y vale para los dos.

([A45, paso 2](actividades/A45-realidad-aumentada.md#paso-2--los-marcadores-para-imprimir), [paso 3](actividades/A45-realidad-aumentada.md#paso-3--detectar-y-dibujar-en-una-imagen) y [UD4, apartado 14](apuntes-reconocer-disenar-y-probar.md#14-marcadores-aruco-realidad-aumentada-con-opencv).)

**8.** De [A45, paso 3](actividades/A45-realidad-aumentada.md#paso-3--detectar-y-dibujar-en-una-imagen), `marcadores.py`, y del [paso 4](actividades/A45-realidad-aumentada.md#paso-4--la-ventana-con-la-cámara), `ventana.py`. `imagen` es una imagen de OpenCV (`numpy.ndarray`); `detecciones`, una `list[tuple[int, numpy.ndarray]]` con el número y las cuatro esquinas de cada marcador; `numero`, un `int`; `esquinas` y `puntos`, dos `numpy.ndarray` de 4 × 2; `nombre`, un `str`; `x`, `y`, `ancho` y `alto`, cuatro `int`; `VERDE`, `NEGRO` y `BLANCO`, tres tuplas de colores; `OBJETOS` (y `marcadores.OBJETOS`), un `dict[int, tuple[str, str]]`; `self.objetos`, un `QComboBox` con los nombres de los objetos, cuya señal `currentIndexChanged` está conectada con un método que pone la descripción del objeto en un `QLabel`, y `self.mostrar(imagen)` pone la imagen en la ventana.

```python
def dibujar(imagen, detecciones):
    """Sobre cada marcador, su contorno y el nombre del objeto, con fondo para que se lea sobre cualquier color."""
    for numero, esquinas in detecciones:
        puntos = esquinas.astype(int)
        cv2.polylines(imagen, [puntos], True, VERDE, 3)
        nombre = OBJETOS[numero][0]
        x, y = puntos[:, 0].min(), puntos[:, 1].min() - 10          # justo encima del marcador
        (ancho, alto), _ = cv2.getTextSize(nombre, cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2)
        cv2.rectangle(imagen, (x, y - alto - 8), (x + ancho + 8, y + 4), NEGRO, -1)
        cv2.putText(imagen, nombre, (x + 4, y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, BLANCO, 2)
```

```python
    def procesar(self, imagen):
        """Dibuja sobre cada marcador y elige en la lista el objeto del primero que ve."""
        detecciones = marcadores.detectar(imagen)
        marcadores.dibujar(imagen, detecciones)
        if detecciones:
            numero = detecciones[0][0]
            self.objetos.setCurrentIndex(list(marcadores.OBJETOS).index(numero))
        self.mostrar(imagen)
```

- a) ¿Por qué el contorno se dibuja con `polylines` y las cuatro esquinas, y no con un rectángulo? ¿Por qué el nombre va sobre un rectángulo negro relleno, hecho a la medida del texto con `getTextSize`?
- b) ¿Por qué los nombres de `OBJETOS` no llevan tildes y sus descripciones sí?
- c) Cuando la cámara ve un marcador, ¿cómo llega su descripción a la ventana? ¿Por qué se elige con `setCurrentIndex`, como con el ratón?
- d) Si el marcador se tapa, ¿qué pasa con el contorno y con la lista? ¿Por qué esta ventana no pone la imagen en espejo, y las de A42 y A44 sí?

**Respuesta.**

- a) El marcador puede estar girado o inclinado: sus cuatro esquinas no forman un rectángulo recto, y `polylines` une las cuatro esquinas tal como están. El nombre va sobre un rectángulo negro relleno (`-1`) porque el fondo es la imagen real de la cámara, que cambia: con el texto blanco sobre negro, se lee sobre cualquier color. Es el criterio de **legibilidad** de la realidad aumentada. `getTextSize` dice cuánto ocupa el texto, para que el rectángulo lo cubra entero.
- b) Los nombres los dibuja OpenCV con `putText`, que solo escribe letras sin tilde. Las descripciones las escribe Qt en un `QLabel`, que escribe cualquier letra.
- c) `procesar` toma el número del primer marcador, busca su posición entre las claves de `OBJETOS` (`list(marcadores.OBJETOS).index(numero)`) y la elige en la lista con `setCurrentIndex`. Eso emite `currentIndexChanged`, y el método conectado pone la descripción. Es el mismo camino que cuando se elige con el ratón o con el teclado: la ventana no distingue de dónde llega la elección, y sin marcador o sin cámara la información sigue al alcance (**alternativa**).
- d) El contorno y el nombre dejan de dibujarse, porque `detecciones` llega vacía; pero `if detecciones:` no cambia la lista, que conserva el último objeto: la información no desaparece de golpe. La imagen no va en espejo porque las letras de la etiqueta dibujada se verían al revés; en A42 y A44 no se dibuja texto sobre la imagen, y el espejo hace que la mano o el brazo se muevan hacia el mismo lado que en la pantalla.

([A45, paso 3](actividades/A45-realidad-aumentada.md#paso-3--detectar-y-dibujar-en-una-imagen), [paso 4](actividades/A45-realidad-aumentada.md#paso-4--la-ventana-con-la-cámara), [UD4, apartado 5](apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada) y [apartado 14](apuntes-reconocer-disenar-y-probar.md#14-marcadores-aruco-realidad-aumentada-con-opencv).)

### valora

**9.** De la [semana 11 de valora](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano), `gestos.py`. `UMBRAL` es un `float` y `CONFIRMAR` un `int` de la clase `DetectorGestos`; `gestoDetectado` es una señal, `Signal(str)`; `gesto` es el nombre del gesto que ve el modelo en un fotograma con confianza suficiente (`str`), o `None` si no ve ninguno; `self._candidato` y `self._ultimo` son un `str` o `None`, y `self._repeticiones`, un `int`. `_leer_fotograma` llama a `_procesar` con cada fotograma de la cámara, unos 15 por segundo.

```python
    UMBRAL = 0.6           # confianza mínima, de 0 a 1, para aceptar un gesto
    CONFIRMAR = 5          # fotogramas seguidos con el mismo gesto para darlo por bueno

    def _procesar(self, gesto):
        """Emite el gesto solo cuando se repite CONFIRMAR fotogramas y es distinto del anterior."""
        if gesto == self._candidato:
            self._repeticiones += 1
        else:
            self._candidato, self._repeticiones = gesto, 1
        if self._repeticiones == self.CONFIRMAR:
            if gesto is not None and gesto != self._ultimo:
                self.gestoDetectado.emit(gesto)
            self._ultimo = gesto
```

- a) ¿Para qué sirve contar fotogramas seguidos hasta `CONFIRMAR`? ¿Qué problema evita mientras la mano pasa de un gesto a otro?
- b) ¿Para qué sirve `gesto != self._ultimo`? ¿Qué pasa al mantener el pulgar arriba dos segundos?
- c) `self._ultimo = gesto` también se hace cuando `gesto` es `None`. ¿Qué permite eso?
- d) ¿Por qué el detector solo emite el nombre del gesto, y no cambia él la nota?

**Respuesta.**

- a) Un gesto solo cuenta si se ve en 5 fotogramas seguidos (unos 0,3 segundos). Mientras la mano pasa de un gesto a otro, el modelo puede ver otro gesto en un fotograma suelto: como no se repite, `_repeticiones` vuelve a 1 y no llega a 5. Es la **confirmación**: evita acciones que nadie ha pedido (falsos positivos).
- b) Que un gesto solo se emita cuando es **distinto** del último aceptado. Con el pulgar arriba dos segundos (unos 30 fotogramas), `_repeticiones` llega a 5 una sola vez, y aunque siguiera, el gesto ya es `_ultimo`: se emite una sola vez y la nota sube una estrella, no treinta.
- c) Cuando la mano baja, el modelo deja de ver gestos y llegan `None`; a los 5, `_ultimo` pasa a ser `None`. Así, al volver a hacer el pulgar arriba, es distinto del último y se emite otra vez: para repetir un gesto, se baja la mano y se vuelve a hacer. `None` nunca se emite (`gesto is not None`).
- d) Porque qué significa cada gesto lo decide la ventana: el detector no sabe nada de valoraciones. Así se prueba solo, sin ventana, y se podría usar en otra aplicación con otros significados.

([Semana 11 de valora](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano), [UD4, apartado 8](apuntes-reconocer-disenar-y-probar.md#8-una-interfaz-natural-dentro-de-una-aplicación-de-qt) y [«Reconocer gestos: confianza, umbral y confirmación»](apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)

**10.** De la [semana 11 de valora](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano), `test_gestos.py`. `detector` es un `DetectorGestos`; `avisos`, una `list[str]` con los gestos que va emitiendo `gestoDetectado`; `gesto`, un `str` o `None`; `veces`, un `int`; `qtbot`, el *fixture* de pytest-qt, y `crear(qtbot)` devuelve la tupla `(detector, avisos)`.

```python
def ver(detector, gesto, veces):
    """Como si el modelo viera el mismo gesto (o ninguno, None) en varios fotogramas seguidos."""
    for _ in range(veces):
        detector._procesar(gesto)


def test_un_gesto_cuenta_al_quinto_fotograma(qtbot):
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 4)
    assert avisos == []
    ver(detector, "Thumb_Up", 1)
    assert avisos == ["Thumb_Up"]


def test_mantener_el_gesto_cuenta_una_sola_vez(qtbot):
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 30)            # dos segundos con el pulgar arriba
    assert avisos == ["Thumb_Up"]


def test_un_fotograma_suelto_no_cuenta(qtbot):
    # Mientras la mano pasa de un gesto a otro, el modelo puede ver otro gesto en un fotograma
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 3)
    ver(detector, "Victory", 1)
    ver(detector, "Thumb_Up", 3)
    assert avisos == []
```

En una copia de la semana 11, ejecuta `python -m pytest -v` y copia la última línea. Después, en `gestos.py`, cambia `CONFIRMAR = 5` por `CONFIRMAR = 1` (deja el comentario), vuelve a ejecutar las pruebas y copia las líneas que terminan en `FAILED` (sin el porcentaje) y la última línea.

- a) ¿Qué pruebas fallan, y por qué cada una?
- b) ¿Por qué `test_mantener_el_gesto_cuenta_una_sola_vez` sigue pasando?
- c) ¿Qué notaría al valorar con la cámara una persona que usara valora con este cambio?

**Respuesta.**

Sin cambiar nada, la última línea es `22 passed in 1.62s`. Con `CONFIRMAR = 1`:

```
test_gestos.py::test_un_gesto_cuenta_al_quinto_fotograma FAILED
test_gestos.py::test_un_fotograma_suelto_no_cuenta FAILED
2 failed, 20 passed in 2.13s
```

- a) `test_un_gesto_cuenta_al_quinto_fotograma`: con `CONFIRMAR = 1`, el gesto se emite en el **primer** fotograma, así que después de 4 fotogramas `avisos` ya es `['Thumb_Up']` y no `[]`. `test_un_fotograma_suelto_no_cuenta`: cada gesto cuenta en cuanto aparece, también la victoria de un solo fotograma; `avisos` acaba siendo `['Thumb_Up', 'Victory', 'Thumb_Up']` en lugar de `[]`.
- b) Porque mantener el gesto no lo repite gracias a `gesto != self._ultimo`, no a `CONFIRMAR`: el pulgar arriba se emite en el primer fotograma y, en los 29 siguientes, ya es el último gesto aceptado.
- c) Que un gesto se aplicaría con un solo fotograma: al pasar la mano de un gesto a otro, algún fotograma intermedio reconocido como otro gesto haría su acción (una estrella de más o de menos, cambiar de categoría) sin que nadie la haya pedido. Las pruebas lo detectan sin cámara: para eso están.

([Semana 11 de valora](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano) y [«Reconocer gestos: confianza, umbral y confirmación»](apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)

**11.** De la [semana 11 de valora](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano), `ventana_gestos.py`. `VentanaConGestos` hereda de `VentanaPrincipal`, la ventana de `ventana.py`; `self.detector` es un `DetectorGestos`; `gesto`, un `str`; `categoria_activa()` devuelve la categoría que tiene el foco, un `str` de `CATEGORIAS` (`list[str]`); `self.selectores` es un `dict[str, SelectorNota]`; `selector`, un `SelectorNota`, con la propiedad `nota` (`int`, 0 sin nota); `self.ui.btnGuardar`, un `QPushButton`; `self.ui.statusbar`, un `QStatusBar`; `self.guardar()`, el método de `VentanaPrincipal` que guarda la valoración y dice «Valoración guardada»; `gestos.NOMBRES` y `NOMBRES`, dos `dict[str, str]` con el nombre en español de cada gesto y de cada categoría, y `evento`, un `QCloseEvent`.

```python
class VentanaConGestos(VentanaPrincipal):
    def __init__(self):
        super().__init__()          # lo primero: la ventana de siempre, con su diseño y sus conexiones
        self.crear_detector()
        self.crear_accion_gestos()

    def aplicar_gesto(self, gesto):
        categoria = self.categoria_activa()
        selector = self.selectores[categoria]
        if gesto == "Thumb_Up":
            selector.nota = max(1, selector.nota + 1)       # como la flecha derecha
        elif gesto == "Thumb_Down":
            selector.nota = max(1, selector.nota - 1)       # como la flecha izquierda
        elif gesto == "Victory":
            # La categoría siguiente; después de la última, vuelve a la primera (%)
            categoria = CATEGORIAS[(CATEGORIAS.index(categoria) + 1) % len(CATEGORIAS)]
            selector = self.selectores[categoria]
            selector.setFocus()
        elif gesto == "Open_Palm":
            if self.ui.btnGuardar.isEnabled():
                self.guardar()                              # dice «Valoración guardada»
            else:
                self.ui.statusbar.showMessage("Palma abierta: faltan notas para guardar", 3000)
            return
        else:
            return                                          # los demás gestos no hacen nada
        # Lo que ha entendido la aplicación, para que se vea que el gesto ha llegado
        nota = f"{selector.nota} de 5" if selector.nota else "sin nota"
        self.ui.statusbar.showMessage(f"{gestos.NOMBRES[gesto].capitalize()}: {NOMBRES[categoria]}, {nota}", 3000)

    # ── Al cerrar la ventana, la cámara se apaga ─────────────────────────
    def closeEvent(self, evento):
        self.detector.detener()
        super().closeEvent(evento)          # la de VentanaPrincipal: guarda los pesos y el tamaño
```

- a) ¿Qué se gana con que `VentanaConGestos` herede de `VentanaPrincipal`? ¿Por qué `super().__init__()` va lo primero?
- b) ¿A qué tecla equivale cada gesto? ¿Por qué cada gesto hace lo mismo que una tecla, y no algo que solo se pueda hacer con gestos?
- c) ¿Para qué sirve el mensaje de la barra de estado del final? ¿Por qué la rama de la palma abierta termina con `return`?
- d) ¿Qué hace `closeEvent`, y por qué llama a `super().closeEvent(evento)`?

**Respuesta.**

- a) `VentanaConGestos` es la misma ventana, con su diseño, sus conexiones y sus ajustes, y solo le añade lo de los gestos: `ventana.py` no se toca, y lo que ya funcionaba sigue igual. `super().__init__()` va lo primero porque crea la ventana de siempre (`self.ui`, `self.selectores`, el menú): `crear_detector` y `crear_accion_gestos` usan cosas que todavía no existirían.
- b) Pulgar arriba es la flecha derecha; pulgar abajo, la flecha izquierda; victoria, `Tab` entre categorías, y la palma abierta, «Guardar valoración» (`Intro` o `Ctrl + S`). Así, los gestos son una **alternativa**: todo lo que se hace con ellos se puede hacer también con el teclado y el ratón, y nadie depende de la cámara.
- c) Es la **retroalimentación**: dice qué ha entendido la aplicación («Pulgar arriba: Docente, 1 de 5»), para que se vea que el gesto ha llegado y a qué categoría ha ido. La rama de la palma termina con `return` porque ya ha dejado su propio mensaje («Valoración guardada» o «Palma abierta: faltan notas para guardar»): sin él, el mensaje del final lo taparía y diría «Palma abierta: Docente, sin nota», porque al guardar las estrellas se vacían.
- d) Apaga la cámara con `detener()` al cerrar la ventana: la cámara no es de Qt y hay que soltarla a mano, para que otros programas puedan usarla. Después llama al `closeEvent` de `VentanaPrincipal`, que guarda los pesos y el tamaño de la ventana: sin esa llamada, la ventana con gestos dejaría de recordar los ajustes.

([Semana 11 de valora](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano) y [«La ventana con gestos: detector, herencia, acción marcable y nota»](apuntes-reconocer-disenar-y-probar.md#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).)

**12.** De la [semana 12 de valora](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos), `test_integracion.py`. `qtbot` es el *fixture* de pytest-qt; `tmp_path`, una carpeta temporal nueva para cada prueba (`pathlib.Path`); `monkeypatch`, el *fixture* de pytest que cambia algo solo durante una prueba; `almacen.RUTA_BD`, la ruta (`Path`) de la base de datos, que en `almacen.py` es `valora.db`, junto a `almacen.py`; `"ventana.abrir_ajustes"`, la función de `ventana.py` que devuelve los `QSettings` de valora, y `v`, una `VentanaConGestos`.

```python
@pytest.fixture
def ventana(qtbot, tmp_path, monkeypatch):
    # Una base de datos y unos ajustes nuevos, en una carpeta temporal: los de verdad no se tocan
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    monkeypatch.setattr("ventana.abrir_ajustes",
                        lambda: QSettings(str(tmp_path / "ajustes.ini"), QSettings.Format.IniFormat))
    almacen.crear_bd()
    v = VentanaConGestos()
    qtbot.addWidget(v)
    return v
```

En una copia de la semana 12, ejecuta `python -m pytest -v` y copia la última línea. Después pon un `#` delante de la línea `monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")` y ejecuta `python -m pytest -v` **dos veces** seguidas; copia la última línea de cada una. Por último, ejecuta la primera orden de consulta de `DATOS.md` y di cuántas filas tiene la tabla:

```powershell
python -c "import sqlite3; c = sqlite3.connect('valora.db'); print(c.execute('SELECT * FROM valora').fetchall())"
```

- a) ¿Dónde guardan ahora sus valoraciones las pruebas de integración? ¿Por qué la primera vez solo pasa una de ellas, y la segunda ninguna?
- b) ¿Qué pasaría si se hiciera este cambio en `C:\dam\di\valora`, la carpeta de verdad?
- c) ¿Por qué cada prueba tiene que empezar con una base de datos nueva y vacía?

**Respuesta.**

Sin cambiar nada, `28 passed`. Con el `#`:

```
5 failed, 23 passed in 2.73s
6 failed, 22 passed in 2.03s
```

Después de las dos ejecuciones, la tabla tiene 16 filas: 8 de cada vez.

- a) En `valora.db`, en la carpeta de la copia, junto a `almacen.py`: ya nadie cambia `RUTA_BD`, y todas las pruebas usan la misma base de datos. La primera vez, la base de datos empieza vacía y la primera prueba (`test_lo_que_se_guarda_en_la_ventana_llega_a_la_base_de_datos`) encuentra solo su valoración y pasa; las cinco siguientes encuentran también las que han dejado las anteriores, y sus comprobaciones (`leer_valoras() == [...]`, «2 valoraciones», la nota global) fallan. La segunda vez, la base de datos ya tiene las 8 filas de la primera, y fallan las seis. Las otras 22 pruebas no usan este *fixture* (las de `test_ventana_gestos.py` tienen el suyo, con `RUTA_BD` cambiada) y siguen pasando.
- b) Cada `python -m pytest -v` añadiría 8 valoraciones inventadas al `valora.db` de verdad, mezcladas con las reales, y el resumen de valora contaría con ellas. Los ajustes no se tocan, porque `abrir_ajustes` sigue cambiada.
- c) Para que cada prueba no dependa de lo que han dejado las demás ni de cuántas veces se han ejecutado: con una base de datos nueva en `tmp_path`, el resultado es siempre el mismo, y los datos de verdad no se tocan.

([Semana 12 de valora](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos) y [UD4, apartado 9](apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural).)

**13.** De la [semana 12 de valora](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos), `test_integracion.py`. `ventana` y `otra` son dos `VentanaConGestos`; `dialogo`, el diálogo de pesos que está abierto (`QDialog`), que devuelve `QApplication.activeModalWidget()`; `campo`, un `QSpinBox`, y `peso`, un `int`; `ventana.ui.actionPesos`, la `QAction` «Pesos…», cuyo slot abre el diálogo con `exec()`; `ventana.ui.lblGlobal` y `otra.ui.lblPesos`, dos `QLabel`; `ventana.detector`, un `DetectorGestos`, con la señal `gestoDetectado` (`Signal(str)`) conectada con `aplicar_gesto`, y `ventana.ui.selDocente`, un `SelectorNota`, con la propiedad `nota` (`int`).

```python
    def rellenar_y_aceptar():
        # Se ejecuta con el diálogo ya abierto: exec() espera a que se cierre
        dialogo = QApplication.activeModalWidget()
        for campo, peso in zip(dialogo.findChildren(QSpinBox), (60, 20, 20)):
            campo.setValue(peso)
        dialogo.accept()

    QTimer.singleShot(0, rellenar_y_aceptar)
    ventana.ui.actionPesos.trigger()
    assert ventana.ui.lblGlobal.text() == "Nota global: 3.2"     # (3.0 · 60 + 3.0 · 20 + 4.0 · 20) / 100
    ventana.close()                                              # closeEvent guarda los ajustes
    otra = VentanaConGestos()                                    # los mismos ajustes temporales
    qtbot.addWidget(otra)
    assert otra.ui.lblPesos.text() == "Pesos: Docente 60 % · Materiales 20 % · Clases 20 %"
```

```python
    # El detector avisa como lo haría con la cámara: emite su señal con el nombre del gesto
    ventana.detector.gestoDetectado.emit("Thumb_Up")
    assert ventana.ui.selDocente.nota == 1
```

- a) ¿Por qué `QTimer.singleShot(0, rellenar_y_aceptar)` se escribe **antes** de `trigger()`, y no después?
- b) ¿Qué comprueban `ventana.close()` y crear `otra` ventana?
- c) ¿Por qué se emite la señal `gestoDetectado` en lugar de llamar directamente a `aplicar_gesto`? ¿Qué parte de los gestos no prueba?

**Respuesta.**

- a) `trigger()` abre el diálogo con `exec()`, que **espera** a que el diálogo se cierre: la línea siguiente no se ejecutaría hasta entonces, y el diálogo no se cerraría nunca. Con `singleShot(0, …)`, rellenar el diálogo queda programado antes de abrirlo, y se ejecuta en cuanto el diálogo está abierto y Qt atiende sus eventos: pone los pesos y lo acepta, `exec()` termina y la prueba sigue.
- b) Que los pesos se **recuerdan**: al cerrar, `closeEvent` guarda los ajustes, y la otra ventana, con los mismos ajustes temporales, los lee al abrirse. Es una prueba de integración: el diálogo, el modelo, la ventana y `QSettings`, juntos.
- c) Porque así el gesto llega por el mismo camino que con la cámara: la señal, la conexión hecha en `crear_detector` y `aplicar_gesto`. Si la conexión faltara, la prueba fallaría; llamando a `aplicar_gesto` no se notaría. Lo que queda sin probar es lo de antes de la señal: que la cámara se abra y que el modelo reconozca bien los gestos. Eso se prueba a mano, con la cámara (`python gestos.py` o la aplicación).

([Semana 12 de valora](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos) y [UD4, apartado 9](apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural).)

## Cuestiones sobre los apuntes

Estas preguntas se responden con la [introducción a la UD4](apuntes.md) y los [apuntes de la UD4](apuntes-reconocer-disenar-y-probar.md), aplicados a lo hecho en valora.

**14.** Con la tabla de criterios del [apartado 6 de los apuntes](apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio), repasa los gestos de la mano de la [semana 11 de valora](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano). Para cada criterio (para quién, alternativa, retroalimentación, errores, entorno, privacidad y esfuerzo), di qué hace valora para cumplirlo o qué le falta.

**Respuesta.**

| Criterio | En valora |
|---|---|
| **Para quién** | La tarea T4 del diseño: valorar sin tocar el teclado ni el ratón, desde lejos o sin poder usar bien las manos con el ratón |
| **Alternativa** | Cada gesto hace lo mismo que una tecla (flechas, `Tab`, `Intro`): todo se puede hacer con teclado y ratón, también con los gestos encendidos |
| **Retroalimentación** | La barra de estado dice qué se ha entendido («Pulgar arriba: Docente, 1 de 5») y la categoría con el foco tiene un marco |
| **Errores** | Umbral de 0,6 y confirmación de 5 fotogramas contra los gestos que nadie ha hecho; una estrella de más se deshace con el pulgar abajo; la palma solo guarda con las tres notas. Lo que le falta: guardar no se puede deshacer, ni con gestos ni con el teclado |
| **Entorno** | Necesita luz y la mano entera a la vista, a unos 50 cm (lo dice el manual); con contraluz o poca luz, la confianza baja y los gestos no llegan |
| **Privacidad** | La cámara solo se enciende al marcar «Gestos de la mano», la opción marcada dice que está encendida, se apaga al desmarcarla y al cerrar, y MediaPipe reconoce en el propio equipo: la imagen no sale de él |
| **Esfuerzo** | Pocos gestos y conocidos; pero mantener la mano levantada cansa, así que sirve para valorar una vez, no para usarlo mucho rato |

([UD4, apartado 1](apuntes.md#1-interfaces-naturales-tipos-ventajas-y-límites), [apartado 6](apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio), la [semana 1](../proyectos/valora/guia.md#semana-1--para-quién-es-valora-y-qué-tiene-que-hacer) y la [semana 11](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano) de valora.)

**15.** Con los [apartados 7](apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación) y [9](apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural) de los apuntes, clasifica las 28 pruebas de la [semana 12 de valora](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos): ¿qué archivos de pruebas son unitarias y cuáles de integración? ¿Cuál de ellas es una prueba de regresión? Pon un ejemplo de prueba de humo y otro de prueba de aceptación en valora. ¿Por qué después de cambiar `selector_nota.py` se pasan todas las pruebas y no solo `test_selector_nota.py`?

**Respuesta.**

- **Unitarias:** `test_modelo.py` (6, el modelo solo), `test_selector_nota.py` (7, el componente `SelectorNota` solo) y `test_gestos.py` (6, el detector solo, con una cámara y un modelo falsos). `test_ventana_gestos.py` (3) prueba la ventana con gestos llamando directamente a `aplicar_gesto`; como la palma abierta guarda en el almacén, junta ya la ventana y el almacén, pero sin el detector.
- **De integración:** `test_integracion.py` (6): la ventana, el modelo, el almacén, los ajustes y la señal del detector, juntos, como los usa la aplicación.
- **De regresión:** cualquiera de ellas, cuando se vuelve a pasar después de un cambio para ver que no se ha roto nada. No es un archivo aparte: es volver a ejecutar `python -m pytest -v` entero.
- **De humo:** ejecutar `python main.py` y ver que se abre la ventana de valora, con su resumen y su tabla.
- **De aceptación:** recorrer las tareas reales con quien encargó valora (valorar, ver el resumen, cambiar los pesos, valorar con gestos) y ver que hace lo que pidió.
- Porque un cambio en un componente puede romper la ventana que lo usa: en el paso 3 de la semana 12, cambiar `super().keyPressEvent(evento)` por `pass` en `selector_nota.py` no hace fallar ninguna prueba del selector, pero sí `test_intro_en_las_estrellas_guarda`, de integración: `Intro` ya no llega a la ventana.

([UD4, apartado 7](apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación), [apartado 9](apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural) y la [semana 12 de valora](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos).)

**16.** Con el [apartado 7 de los apuntes](apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación), compara `MANUAL.md` y `DATOS.md`, de la [semana 12 de valora](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos). ¿Para quién es cada uno y qué cuenta? ¿Qué es la información persistente de valora? Este es el apartado «Lo que no se guarda» de `DATOS.md`: ¿por qué las medias y la nota global no se guardan en la base de datos? ¿Qué diferencia hay entre el manual y su «Guía de referencia»?

| Dato | Por qué no |
|---|---|
| Las medias y la nota global | Se calculan cada vez con `modelo.resumir()`: no pueden quedar desactualizadas, y al cambiar los pesos se recalculan solas |
| Quién valoró y cuándo | Las valoraciones son anónimas |
| El orden de la tabla | Se ordena al hacer clic en una cabecera; al abrir, sale en el orden en que se guardaron |
| Si los gestos estaban encendidos | La cámara solo se enciende cuando se pide |

**Respuesta.**

- `MANUAL.md` es para quien **usa** valora: cómo se instala y se abre, cómo es la ventana y cómo se hace cada tarea (valorar con el ratón, el teclado o los gestos, cambiar los pesos), los problemas frecuentes y la guía de referencia. Habla de tareas, no de clases ni de archivos de código. `DATOS.md` es para quien la **mantiene**: qué se guarda, dónde y con qué estructura.
- La información persistente es lo que sigue ahí al cerrar la aplicación: la tabla `valora` de `valora.db` (cuatro columnas, con `CHECK` para que las notas vayan de 1 a 5) y los ajustes de `QSettings` (los tres pesos y el tamaño y la posición de la ventana).
- Las medias y la nota global se pueden calcular siempre a partir de las notas guardadas y los pesos: si se guardaran, habría que actualizarlas en cada valoración y en cada cambio de pesos, y podrían quedar desactualizadas. `modelo.resumir()` las calcula cada vez, con lo que hay.
- El manual explica paso a paso cómo se hace cada tarea; la guía de referencia es más breve: las tablas de teclas, gestos y cálculos del resumen, para consultar sin leer el manual entero.

([UD4, apartado 7](apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación) y la [semana 12 de valora](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos).)
