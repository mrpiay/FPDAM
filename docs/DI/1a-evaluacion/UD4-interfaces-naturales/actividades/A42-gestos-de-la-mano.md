# DI · A42 · Gestos de la mano: una luz que se enciende con la palma

**Para descargar:** el [programa terminado](A42-gestos-mano.zip), con `reconocedor.py`, `ventana.py`, `main.py` y `requirements.txt`, para compararlo con el propio al terminar. El modelo, `gesture_recognizer.task`, se descarga en el paso 1.

## Introducción

El reconocedor de gestos de **MediaPipe** es un modelo ya entrenado por Google: recibe una imagen, localiza la mano y dice qué gesto hace de entre siete (puño, palma abierta, índice arriba, pulgar arriba, pulgar abajo, victoria y «te quiero»), con una **confianza** de 0 a 1.

En esta actividad se usa en una ventana pequeña: una **luz** que se enciende al enseñar la **palma abierta** y se apaga con el **puño**. La ventana muestra la cámara y escribe el gesto que ve y su confianza; solo hace caso al gesto si la confianza llega a un **umbral**. Los botones «Encender» y «Apagar» hacen lo mismo con el ratón o con el teclado (`Alt + E`, `Alt + A`): el gesto es un atajo, no la única forma.

**Qué hace falta:** una cámara web.

El flujo, de principio a fin:

```text
cámara ──cada 66 ms──→ imagen ──MediaPipe──→ («Open_Palm», 0.87) ──≥ 0.6──→ encender()
                                                                              ↑
                                                       botón «Encender» ──────┘
```

Son cuatro pasos: el proyecto y el modelo, el reconocedor con una foto, la cámara en la ventana, y el umbral y la acción.

## Paso 1 · El proyecto, su entorno y el modelo

**Qué se consigue.** La carpeta `C:\dam\di\gestos-mano`, abierta en VS Code, con su entorno virtual, PySide6, MediaPipe y OpenCV, y el modelo `gesture_recognizer.task`.

**Lo que hay que saber.**

- **MediaPipe** da modelos ya entrenados para manos, gestos, cuerpo y cara, que funcionan en el propio equipo: la imagen no sale de él. Cada modelo es un archivo `.task` que se descarga una vez. [UD4, apartado 2](../apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo).
- MediaPipe instala con él **OpenCV** en su versión completa, `opencv-contrib-python`: se pone esa en `requirements.txt` y no `opencv-python`, porque las dos a la vez chocan.

**Qué hay que hacer.**

1. En una terminal PowerShell:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\gestos-mano
   cd C:\dam\di\gestos-mano
   code .
   ```

2. Crea `requirements.txt`:

   ```text
   PySide6-Essentials==6.12.*
   mediapipe==1.4.*
   opencv-contrib-python==5.1.*
   ```

3. En la terminal de VS Code, crea el entorno, instala y descarga el modelo de la web oficial de MediaPipe:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   Invoke-WebRequest https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/latest/gesture_recognizer.task -OutFile gesture_recognizer.task
   ```

**Comprueba que…** la línea de la terminal empieza por `(.venv)`, `pip show mediapipe` dice `Version: 1.4…` y en la carpeta está `gesture_recognizer.task`, de unos 8 MB.

## Paso 2 · El reconocedor con una foto

**Qué se consigue.** `python reconocedor.py fist.jpg` escribe el gesto de la foto y su confianza, sin cámara ni ventana.

**Lo que hay que saber.**

- El modelo localiza la mano, marca 21 puntos y, a partir de ellos, da el gesto más probable con su confianza. `"None"` es una mano sin ninguno de los siete gestos; si no hay mano, la lista de gestos viene vacía. [UD4, apartado 4](../apuntes-reconocer-disenar-y-probar.md#4-los-gestos-de-la-mano).
- OpenCV da las imágenes en **BGR** y MediaPipe las quiere en **RGB**: `cv2.cvtColor` las convierte. [UD4, apartado 11](../apuntes-reconocer-disenar-y-probar.md#11-la-cámara-en-una-ventana-de-qt).
- El archivo del modelo lo lee Python y se le pasa a MediaPipe ya leído (`model_asset_buffer`): en Windows, MediaPipe no abre rutas con ñ o tildes.
- La función `reconocer` recibe una imagen y no sabe de dónde viene: con una foto se prueba sin cámara, y con la cámara funciona igual.

**Qué hay que hacer.** Crea `reconocedor.py`:

```python
"""El reconocedor de gestos de MediaPipe: qué gesto hace la mano de una imagen y con qué confianza.

El modelo, gesture_recognizer.task, ya viene entrenado y reconoce siete gestos: Closed_Fist (puño),
Open_Palm (palma abierta), Pointing_Up (índice arriba), Thumb_Down (pulgar abajo), Thumb_Up
(pulgar arriba), Victory (victoria) e ILoveYou («te quiero»); None es una mano sin ninguno de ellos.

Se prueba con una foto, sin cámara:  python reconocedor.py thumbs_up.jpg
"""
import sys
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

MODELO = Path(__file__).with_name("gesture_recognizer.task")


def crear_reconocedor():
    """El reconocedor de gestos, con el modelo ya entrenado, para una mano."""
    opciones = vision.GestureRecognizerOptions(
        # Python lee el archivo y se lo pasa a MediaPipe: en Windows, MediaPipe no abre rutas con ñ o tildes
        base_options=mp_python.BaseOptions(model_asset_buffer=MODELO.read_bytes()),
        num_hands=1,
    )
    return vision.GestureRecognizer.create_from_options(opciones)


def reconocer(reconocedor, imagen):
    """El gesto más probable de una imagen de OpenCV y su confianza. Sin mano: ("Sin mano", 0.0)."""
    rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)           # OpenCV da BGR; MediaPipe trabaja en RGB
    resultado = reconocedor.recognize(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
    if not resultado.gestures:
        return "Sin mano", 0.0
    mejor = resultado.gestures[0][0]                        # de la primera mano, el gesto más probable
    return mejor.category_name, mejor.score


if __name__ == "__main__":
    reconocedor = crear_reconocedor()
    gesto, confianza = reconocer(reconocedor, cv2.imread(sys.argv[1]))
    print(f"{gesto}  {confianza:.2f}")
```

Descarga dos imágenes de prueba de MediaPipe, un puño y un pulgar arriba, y pásaselas al reconocedor:

```powershell
Invoke-WebRequest https://storage.googleapis.com/mediapipe-assets/tasks/testdata/vision/fist.jpg -OutFile fist.jpg
Invoke-WebRequest https://storage.googleapis.com/mediapipe-assets/tasks/testdata/vision/thumb_up.jpg -OutFile thumb_up.jpg
python reconocedor.py fist.jpg
python reconocedor.py thumb_up.jpg
```

**Comprueba que…** la primera orden termina con la línea `Closed_Fist  0.90` y la segunda con `Thumb_Up  0.74` (las cifras pueden variar en el segundo decimal).

**Si falla…** antes del resultado, MediaPipe escribe varias líneas que empiezan por `INFO`, `WARNING` o `W0000`: son mensajes internos, no errores. El resultado es la última línea.

## Paso 3 · La cámara en la ventana

**Qué se consigue.** Con `python main.py`, una ventana con la luz, sus botones y la cámara: al encenderla, se ve la imagen en espejo y, debajo de los botones, el gesto que ve el modelo y su confianza. La luz todavía no hace caso a los gestos.

**Lo que hay que saber.**

- Un **`QTimer`** lee una imagen de la cámara cada 66 ms; entre una y otra, la ventana sigue atendiendo los clics. Con un `while True`, se quedaría congelada. [UD4, apartado 11](../apuntes-reconocer-disenar-y-probar.md#11-la-cámara-en-una-ventana-de-qt).
- `leer_fotograma` solo lee la cámara y pasa la imagen, en espejo, a `procesar`, que no sabe de dónde viene.
- La cámara se enciende con el botón marcable `&Cámara` (`Alt + C`) y empieza apagada (**privacidad**). Si no se abre, el método desmarca el botón, y eso lo vuelve a llamar con `False`. [UD4, apartado 8](../apuntes-reconocer-disenar-y-probar.md#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).
- Los botones «Encender» y «Apagar» van desde el principio: son la **alternativa** de ratón y teclado. Con `&`, la letra que sigue es el atajo con `Alt`. [UD4, apartado 6](../apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).

**Qué hay que hacer.** Crea `ventana.py` y `main.py`:

```python
"""La ventana: una luz que se enciende con la palma abierta y se apaga con el puño, o con sus botones."""
import cv2
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

import reconocedor


class VentanaGestos(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestos de la mano")
        self.reconocedor = reconocedor.crear_reconocedor()
        self.camara = None
        self.temporizador = QTimer(self)
        self.temporizador.timeout.connect(self.leer_fotograma)
        self.crear_controles()
        self.colocar_controles()
        self.apagar()

    def crear_controles(self):
        self.imagen = QLabel("Cámara apagada")
        self.imagen.setFixedSize(480, 360)
        self.imagen.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.luz = QLabel()
        self.luz.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.luz.setMinimumSize(200, 120)
        self.gesto = QLabel("Gesto: —")
        self.boton_encender = QPushButton("&Encender")
        self.boton_encender.clicked.connect(self.encender)
        self.boton_apagar = QPushButton("&Apagar")
        self.boton_apagar.clicked.connect(self.apagar)
        self.boton_camara = QPushButton("&Cámara")
        self.boton_camara.setCheckable(True)
        self.boton_camara.toggled.connect(self.encender_camara)

    def colocar_controles(self):
        derecha = QVBoxLayout()
        derecha.addWidget(self.luz)
        derecha.addWidget(self.boton_encender)
        derecha.addWidget(self.boton_apagar)
        derecha.addWidget(self.gesto)
        derecha.addWidget(self.boton_camara)
        principal = QHBoxLayout(self)
        principal.addWidget(self.imagen)
        principal.addLayout(derecha)

    def encender(self):
        self.luz.setText("Luz encendida")
        self.luz.setStyleSheet("background: #ffd54f; color: black; font-size: 20px;")

    def apagar(self):
        self.luz.setText("Luz apagada")
        self.luz.setStyleSheet("background: #424242; color: white; font-size: 20px;")

    def encender_camara(self, encender):
        if encender:
            self.camara = cv2.VideoCapture(0)
            if not self.camara.isOpened():
                self.gesto.setText("No se ha podido abrir la cámara")
                self.boton_camara.setChecked(False)     # vuelve a llamar a este método, con False
                return
            self.temporizador.start(66)                 # unas 15 imágenes por segundo
        else:
            self.temporizador.stop()
            if self.camara is not None:
                self.camara.release()
                self.camara = None
            self.imagen.setText("Cámara apagada")

    def leer_fotograma(self):
        ok, fotograma = self.camara.read()
        if ok:
            self.procesar(cv2.flip(fotograma, 1))       # en espejo: la mano derecha, a la derecha

    def procesar(self, imagen):
        """Muestra la imagen y dice qué gesto ve el modelo."""
        self.mostrar(imagen)
        gesto, confianza = reconocedor.reconocer(self.reconocedor, imagen)
        self.gesto.setText(f"Gesto: {gesto} ({confianza:.2f})")

    def mostrar(self, imagen):
        """Pasa la imagen de OpenCV (BGR) a una QPixmap (RGB) y la pone en la etiqueta."""
        rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)
        alto, ancho, _ = rgb.shape
        qimagen = QImage(rgb.data, ancho, alto, 3 * ancho, QImage.Format.Format_RGB888)
        self.imagen.setPixmap(QPixmap.fromImage(qimagen).scaled(
            self.imagen.size(), Qt.AspectRatioMode.KeepAspectRatio))

    def closeEvent(self, evento):
        self.boton_camara.setChecked(False)             # suelta la cámara al cerrar
        super().closeEvent(evento)
```

```python
# main.py: el punto de entrada. Se ejecuta con «python main.py»
import sys

from PySide6.QtWidgets import QApplication

from ventana import VentanaGestos


def main():
    app = QApplication(sys.argv)
    ventana = VentanaGestos()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

Después, en la terminal:

```powershell
python main.py
```

**Comprueba que…** la ventana se abre con «Luz apagada» y la cámara apagada; los botones (y `Alt + E`, `Alt + A`) encienden y apagan la luz; al pulsar «Cámara» se ve la imagen en espejo; y, con la mano delante, la etiqueta dice el gesto y su confianza, por ejemplo `Gesto: Open_Palm (0.87)`, y `Gesto: Sin mano (0.00)` sin ella.

## Paso 4 · El umbral y la acción

**Qué se consigue.** La palma abierta enciende la luz y el puño la apaga, solo si la confianza llega a 0,6. Los demás gestos no hacen nada.

**Lo que hay que saber.**

- El **umbral**: por debajo de 0,6, el modelo no está seguro y el gesto no hace nada. Un umbral alto da menos **falsos positivos** (gestos que nadie ha hecho), pero deja sin reconocer más gestos reales, sobre todo con poca luz. [UD4, apartado 8](../apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).
- `"None"` puede llegar con mucha confianza: el modelo está muy seguro de que **no** hay gesto. Pasa el umbral, pero `aplicar_gesto` no tiene ninguna rama para él y no hace nada.
- Cada gesto llama al **mismo método** que su botón (`encender`, `apagar`): la ventana no distingue si la orden llega del ratón, del teclado o de la mano. Así, todo lo que se hace con gestos se puede hacer también sin ellos.
- Encender una luz encendida la deja igual. Por eso aquí no importa que el gesto se repita en muchas imágenes seguidas: no hace falta contar nada. Con una acción que suma (subir una nota, pasar de página), sí haría falta. [UD4, apartado 4](../apuntes-reconocer-disenar-y-probar.md#4-los-gestos-de-la-mano).

**Qué hay que hacer.** En `ventana.py`, añade el umbral al principio de la clase:

```python
class VentanaGestos(QWidget):
    UMBRAL = 0.6            # por debajo de esta confianza, el gesto no hace nada
```

Cambia `procesar` para que, si la confianza llega al umbral, aplique el gesto, y añade el método `aplicar_gesto` debajo:

```python
    def procesar(self, imagen):
        """Muestra la imagen, dice qué gesto ve el modelo y, si está seguro, lo aplica."""
        self.mostrar(imagen)
        gesto, confianza = reconocedor.reconocer(self.reconocedor, imagen)
        self.gesto.setText(f"Gesto: {gesto} ({confianza:.2f})")
        if confianza >= self.UMBRAL:
            self.aplicar_gesto(gesto)

    def aplicar_gesto(self, gesto):
        """Cada gesto hace lo mismo que su botón; los demás gestos no hacen nada."""
        if gesto == "Open_Palm":
            self.encender()
        elif gesto == "Closed_Fist":
            self.apagar()
```

Vuelve a lanzar `python main.py` y enciende la cámara.

**Comprueba que…** la palma abierta enciende la luz y el puño la apaga; la victoria o el pulgar no la cambian; y, si se tapa la cámara o se aleja mucho la mano, la confianza baja de 0,6 y la luz no cambia.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| `FileNotFoundError: ... gesture_recognizer.task` | El modelo no está junto a `reconocedor.py` | Descárgalo en la carpeta del proyecto con la orden del paso 1 |
| Muchas líneas `INFO`, `WARNING` o `W0000` en la terminal | Son mensajes internos de MediaPipe | Nada: no son errores |
| «No se ha podido abrir la cámara» | Otro programa la está usando, o no hay cámara | Cierra los demás programas que usan la cámara (Teams, el navegador) |
| La ventana tarda unos segundos en abrirse | MediaPipe carga el modelo al crear la ventana | Espera: solo pasa al abrirla |
| El gesto casi nunca pasa de 0,6 | Poca luz, contraluz o la mano muy lejos | Ponte de cara a la luz, con la mano a medio metro de la cámara |
| La palma no enciende la luz aunque la etiqueta diga `Open_Palm` | Falta el paso 4, o `procesar` no llama a `aplicar_gesto` | Revisa el paso 4 |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\gestos-mano` tiene `reconocedor.py`, `ventana.py`, `main.py`, `requirements.txt`, `gesture_recognizer.task` y `.venv` |
| 2 | `python reconocedor.py fist.jpg` escribe `Closed_Fist` con una confianza cercana a 0,90 |
| 3 | La ventana se abre con la luz y la cámara apagadas, y los botones y `Alt + E` y `Alt + A` encienden y apagan la luz |
| 4 | Con la cámara encendida, la etiqueta dice el gesto y su confianza |
| 5 | La palma abierta enciende la luz y el puño la apaga; los demás gestos no hacen nada |
| 6 | Sabes decir qué hace el umbral, qué pasa con `"None"` y por qué cada gesto llama al mismo método que su botón |

## Hazlo tú

Añade un contador a la ventana: una etiqueta con un número que empieza en 0 y un botón «&Sumar» que le suma 1. Haz que el **pulgar arriba** también sume 1. Prueba a mantener el pulgar arriba un segundo: ¿cuánto sube el contador? ¿Por qué con la luz no pasaba esto?

<details>
<summary>Solución</summary>

En `crear_controles`, una etiqueta `self.contador = QLabel("0")`, un valor `self.cuenta = 0` y un botón `QPushButton("&Sumar")` conectado con un método `sumar`, que hace `self.cuenta += 1` y `self.contador.setText(str(self.cuenta))`; los dos controles se añaden a `derecha` en `colocar_controles`. En `aplicar_gesto`, una rama más: `elif gesto == "Thumb_Up": self.sumar()`.

Con el pulgar arriba un segundo, el contador sube unas 15 veces: el gesto se reconoce en cada imagen, y se leen unas 15 por segundo. Con la luz no se notaba, porque encender una luz encendida no cambia nada; sumar, sí.

La solución es actuar solo cuando el gesto **cambia**: guardar el último gesto aceptado y sumar solo si el nuevo es distinto. Es lo que hace el detector de gestos de los apuntes con `_ultimo` y, además, pide que el gesto se repita varias imágenes seguidas antes de darlo por bueno ([UD4, apartado 8](../apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación)).

</details>

## Más práctica

Cambia el umbral a 0,9 y prueba la palma y el puño con buena luz y con poca luz. Después, cámbialo a 0,3 y pasa la mano de la palma al puño despacio. ¿Qué cambia en cada caso?

<details>
<summary>Solución</summary>

Con `UMBRAL = 0.9`, la mayoría de las imágenes no llegan: la luz cambia menos veces, sobre todo con poca luz, y hay que hacer el gesto muy claro y de frente. Hay menos falsos positivos, pero más gestos reales sin reconocer.

Con `UMBRAL = 0.3`, casi todo pasa: al pasar de la palma al puño, la mano atraviesa posiciones intermedias, y alguna se puede reconocer como otro gesto. Con esta luz no importa mucho, porque solo la palma y el puño hacen algo; con más gestos con acción, habría acciones que nadie ha pedido. El umbral es un equilibrio ([UD4, apartado 8](../apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación)).

</details>

## Para ampliar

- **El reconocedor de gestos de MediaPipe**, en inglés: [qué hace y qué gestos reconoce](https://ai.google.dev/edge/mediapipe/solutions/vision/gesture_recognizer) y [cómo se usa en Python](https://ai.google.dev/edge/mediapipe/solutions/vision/gesture_recognizer/python), con los modos para imágenes sueltas y para vídeo.
