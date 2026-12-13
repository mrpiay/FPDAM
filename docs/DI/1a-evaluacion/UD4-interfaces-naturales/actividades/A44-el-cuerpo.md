# DI · A44 · El cuerpo: contar flexiones del brazo

**Para descargar:** el [programa terminado](A44-contar-repeticiones.zip), con `postura.py`, `ventana.py`, `main.py` y `requirements.txt`, para compararlo con el propio al terminar. El modelo, `pose_landmarker_lite.task`, se descarga en el paso 1.

## Introducción

**Pose Landmarker**, de MediaPipe, es un modelo ya entrenado que localiza a una persona en una imagen y marca 33 puntos de su cuerpo: hombros, codos, muñecas, caderas, rodillas… Con tres de ellos, el **hombro**, el **codo** y la **muñeca**, se calcula cuánto está doblado el codo.

En esta actividad se cuentan **flexiones del brazo** ante la cámara, sentado delante del portátil: el brazo derecho estirado hacia abajo, se dobla hasta la altura del hombro y se vuelve a estirar. Un **umbral** de 90° decide si el codo está doblado o estirado, y cada vez que pasa de doblado a estirado se suma una repetición. Los botones «Sumar una» y «Poner a cero» hacen lo mismo con el ratón o con el teclado (`Alt + S`, `Alt + P`).

**Qué hace falta:** una cámara web, con espacio para que se vean el hombro, el codo y la mano.

El flujo, de principio a fin:

```text
cámara ──cada 66 ms──→ imagen ──MediaPipe──→ hombro, codo, muñeca ──→ ángulo del codo
                                                                          │
                       estirado ──(< 90°)──→ doblado ──(≥ 90°)──→ estirado: +1 repetición
```

Son cuatro pasos: el proyecto y el modelo, el ángulo del codo en una foto, el contador de repeticiones y la ventana con la cámara.

## Paso 1 · El proyecto, su entorno y el modelo

**Qué se consigue.** La carpeta `C:\dam\di\contar-repeticiones`, abierta en VS Code, con su entorno virtual, PySide6, MediaPipe y OpenCV, y el modelo `pose_landmarker_lite.task`.

**Lo que hay que saber.**

- **MediaPipe** da modelos ya entrenados que funcionan en el propio equipo. De la postura hay tres tamaños: *lite*, *full* y *heavy*; el pequeño, *lite*, es el más rápido y basta para un brazo ante la cámara. [UD4, apartado 5](../apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).
- Con MediaPipe va la versión completa de OpenCV, `opencv-contrib-python`, y no `opencv-python`: las dos a la vez chocan.

**Qué hay que hacer.**

1. En una terminal PowerShell:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\contar-repeticiones
   cd C:\dam\di\contar-repeticiones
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
   Invoke-WebRequest https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/latest/pose_landmarker_lite.task -OutFile pose_landmarker_lite.task
   ```

**Comprueba que…** la línea de la terminal empieza por `(.venv)`, `pip show mediapipe` dice `Version: 1.4…` y en la carpeta está `pose_landmarker_lite.task`, de unos 5 MB.

## Paso 2 · El ángulo del codo en una foto

**Qué se consigue.** `python postura.py pose.jpg` escribe el ángulo del codo de la persona de la foto, sin cámara ni ventana.

**Lo que hay que saber.**

- Cada uno de los 33 puntos tiene un número: 11, 13 y 15 son el hombro, el codo y la muñeca izquierdos. Trae `x` e `y` de 0 a 1 (fracción del ancho y del alto de la imagen) y `visibility`, lo seguro que está de que se ve. Si un punto está tapado o fuera de la imagen, el modelo se lo inventa con poca visibilidad: por debajo de 0,5, se descarta. [UD4, apartado 13](../apuntes-reconocer-disenar-y-probar.md#13-puntos-del-cuerpo-un-ángulo-un-umbral-y-repeticiones).
- El **ángulo** del codo es el que forman el segmento del codo al hombro y el del codo a la muñeca. `math.atan2(dy, dx)` da la dirección de cada segmento; la diferencia entre las dos es el ángulo, que se deja entre 0 y 180 grados. Los puntos se pasan antes a píxeles: si no, en una imagen más ancha que alta los ángulos salen deformados.
- En la cámara, la imagen irá **en espejo**, y el modelo verá como izquierdo el brazo derecho de quien está delante: por eso se mide el brazo derecho con los puntos 11, 13 y 15.
- `puntos_del_brazo` recibe una imagen y no sabe de dónde viene: con una foto se prueba sin cámara. [UD4, apartado 11](../apuntes-reconocer-disenar-y-probar.md#11-la-cámara-en-una-ventana-de-qt).

**Qué hay que hacer.** Crea `postura.py`:

```python
"""La postura con MediaPipe Pose Landmarker: los puntos del brazo, el ángulo del codo y las repeticiones.

El modelo, pose_landmarker_lite.task, ya viene entrenado: marca 33 puntos del cuerpo.
Aquí se usan tres, el hombro, el codo y la muñeca, para medir cuánto se dobla el codo.

Se prueba con una foto, sin cámara:  python postura.py foto.jpg
"""
import math
import sys
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

MODELO = Path(__file__).with_name("pose_landmarker_lite.task")
# Números de los puntos en MediaPipe: 11, 13 y 15 son el hombro, el codo y la muñeca izquierdos.
# Con la imagen en espejo, el modelo ve como izquierdo el brazo derecho de quien está delante
HOMBRO, CODO, MUNECA = 11, 13, 15


def crear_detector():
    """El detector de postura, con el modelo ya entrenado, para una persona."""
    opciones = vision.PoseLandmarkerOptions(
        # Python lee el archivo y se lo pasa a MediaPipe: en Windows, MediaPipe no abre rutas con ñ o tildes
        base_options=mp_python.BaseOptions(model_asset_buffer=MODELO.read_bytes()),
        num_poses=1,
    )
    return vision.PoseLandmarker.create_from_options(opciones)


def puntos_del_brazo(detector, imagen):
    """El hombro, el codo y la muñeca, en píxeles (x, y), o None si no se ve el brazo."""
    rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)           # OpenCV da BGR; MediaPipe trabaja en RGB
    resultado = detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
    if not resultado.pose_landmarks:
        return None                                         # no hay nadie en la imagen
    cuerpo = resultado.pose_landmarks[0]
    brazo = [cuerpo[HOMBRO], cuerpo[CODO], cuerpo[MUNECA]]
    if min(punto.visibility for punto in brazo) < 0.5:
        return None                                         # algún punto está tapado o fuera de la imagen
    # MediaPipe da x e y de 0 a 1 (fracción del ancho y del alto): se pasan a píxeles
    alto, ancho, _ = imagen.shape
    return [(punto.x * ancho, punto.y * alto) for punto in brazo]


def angulo(a, b, c):
    """El ángulo en b, en grados de 0 a 180, entre los segmentos que van de b a a y de b a c."""
    grados = abs(math.degrees(math.atan2(c[1] - b[1], c[0] - b[0]) - math.atan2(a[1] - b[1], a[0] - b[0])))
    return 360 - grados if grados > 180 else grados


if __name__ == "__main__":
    puntos = puntos_del_brazo(crear_detector(), cv2.imread(sys.argv[1]))
    print("No se ve el brazo" if puntos is None else f"Codo: {angulo(*puntos):.0f} grados")
```

Descarga dos imágenes de prueba de MediaPipe, una con el brazo estirado y otra con el codo doblado, y pásaselas:

```powershell
Invoke-WebRequest https://storage.googleapis.com/mediapipe-assets/tasks/testdata/vision/pose.jpg -OutFile pose.jpg
Invoke-WebRequest https://storage.googleapis.com/mediapipe-assets/tasks/testdata/vision/male_full_height_hands.jpg -OutFile doblado.jpg
python postura.py pose.jpg
python postura.py doblado.jpg
```

**Comprueba que…** la primera orden termina con la línea `Codo: 172 grados` y la segunda con `Codo: 68 grados` (pueden variar en un grado o dos). Antes, MediaPipe escribe líneas `INFO` y `WARNING`: son mensajes internos, no errores.

## Paso 3 · Contar repeticiones

**Qué se consigue.** Una clase `Contador` que, dada la sucesión de ángulos del codo, cuenta una repetición cada vez que el brazo se dobla y se vuelve a estirar.

**Lo que hay que saber.**

- El **umbral** decide el estado: por debajo de 90°, el codo está doblado; por encima, estirado. [UD4, apartado 13](../apuntes-reconocer-disenar-y-probar.md#13-puntos-del-cuerpo-un-ángulo-un-umbral-y-repeticiones).
- El brazo pasa muchas imágenes seguidas doblado: si se sumara una por imagen, una flexión contaría decenas de veces. Se cuenta el **cambio de estado**: solo cuando pasa de doblado a estirado. Para eso, el contador recuerda el estado anterior en `self.doblado`. [UD4, apartado 5](../apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).
- El contador no sabe nada de cámaras ni de MediaPipe: recibe números. Se prueba con una lista de ángulos inventada.

**Qué hay que hacer.** En `postura.py`, añade la clase `Contador` después de la función `angulo`:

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

Pruébalo en la terminal con seis ángulos: estirado, doblado, doblado, estirado, doblado y estirado.

```powershell
python -c "import postura; c = postura.Contador(); [c.actualizar(g) for g in (170, 60, 45, 165, 50, 170)]; print(c.repeticiones)"
```

**Comprueba que…** escribe `2`.

## Paso 4 · La ventana con la cámara

**Qué se consigue.** Con `python main.py`, una ventana con la cámara, el brazo dibujado encima, el ángulo del codo y el número de repeticiones, que sube con cada flexión y también con el botón «Sumar una».

**Lo que hay que saber.**

- Un **`QTimer`** lee la cámara cada 66 ms, y `procesar` hace el resto: los puntos, el ángulo, el dibujo y el contador. [UD4, apartado 11](../apuntes-reconocer-disenar-y-probar.md#11-la-cámara-en-una-ventana-de-qt).
- Se dibujan las dos líneas del brazo sobre la imagen (`cv2.line`, `cv2.circle`) antes de mostrarla: es la **retroalimentación**, que dice qué brazo se mide y si el modelo lo está viendo bien. La etiqueta dice el ángulo, o que no se ve el brazo. [UD4, apartado 6](../apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).
- «Sumar una» y «Poner a cero» son la **alternativa** de ratón y teclado: cambian la misma cuenta, `self.contador.repeticiones`, que la cámara.
- La cámara empieza apagada y se enciende con el botón marcable `&Cámara` (`Alt + C`): por **privacidad**, solo se enciende cuando se pide.

**Qué hay que hacer.** Crea `ventana.py` y `main.py`:

```python
"""La ventana: cuenta las flexiones del brazo ante la cámara; también se cuentan con un botón."""
import cv2
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

import postura

AMARILLO = (0, 220, 255)    # en OpenCV, los colores van en orden azul, verde y rojo


class VentanaRepeticiones(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Contar repeticiones")
        self.detector = postura.crear_detector()
        self.contador = postura.Contador()
        self.camara = None
        self.temporizador = QTimer(self)
        self.temporizador.timeout.connect(self.leer_fotograma)
        self.crear_controles()
        self.colocar_controles()

    def crear_controles(self):
        self.imagen = QLabel("Cámara apagada")
        self.imagen.setFixedSize(480, 360)
        self.imagen.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.repeticiones = QLabel("0")
        self.repeticiones.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.repeticiones.setStyleSheet("font-size: 48px;")
        self.codo = QLabel("Codo: —")
        self.boton_sumar = QPushButton("&Sumar una")
        self.boton_sumar.clicked.connect(self.sumar_una)
        self.boton_cero = QPushButton("&Poner a cero")
        self.boton_cero.clicked.connect(self.poner_a_cero)
        self.boton_camara = QPushButton("&Cámara")
        self.boton_camara.setCheckable(True)
        self.boton_camara.toggled.connect(self.encender_camara)

    def colocar_controles(self):
        derecha = QVBoxLayout()
        derecha.addWidget(QLabel("Repeticiones"))
        derecha.addWidget(self.repeticiones)
        derecha.addWidget(self.boton_sumar)
        derecha.addWidget(self.boton_cero)
        derecha.addWidget(self.codo)
        derecha.addWidget(self.boton_camara)
        principal = QHBoxLayout(self)
        principal.addWidget(self.imagen)
        principal.addLayout(derecha)

    def sumar_una(self):
        self.contador.repeticiones += 1
        self.repeticiones.setText(str(self.contador.repeticiones))

    def poner_a_cero(self):
        self.contador.repeticiones = 0
        self.repeticiones.setText("0")

    def encender_camara(self, encender):
        if encender:
            self.camara = cv2.VideoCapture(0)
            if not self.camara.isOpened():
                self.codo.setText("No se ha podido abrir la cámara")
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
            self.procesar(cv2.flip(fotograma, 1))       # en espejo, como al mirarse

    def procesar(self, imagen):
        """Mide el ángulo del codo, lo dibuja sobre la imagen y actualiza la cuenta."""
        puntos = postura.puntos_del_brazo(self.detector, imagen)
        if puntos is None:
            self.codo.setText("Codo: no se ve el brazo")
        else:
            grados = postura.angulo(*puntos)
            self.codo.setText(f"Codo: {grados:.0f} grados")
            self.dibujar_brazo(imagen, puntos)
            self.contador.actualizar(grados)
            self.repeticiones.setText(str(self.contador.repeticiones))
        self.mostrar(imagen)

    def dibujar_brazo(self, imagen, puntos):
        """Dos líneas, del hombro al codo y del codo a la muñeca, para ver qué brazo se mide."""
        hombro, codo, muneca = [(int(x), int(y)) for x, y in puntos]
        cv2.line(imagen, hombro, codo, AMARILLO, 4)
        cv2.line(imagen, codo, muneca, AMARILLO, 4)
        for punto in (hombro, codo, muneca):
            cv2.circle(imagen, punto, 8, AMARILLO, -1)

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

from ventana import VentanaRepeticiones


def main():
    app = QApplication(sys.argv)
    ventana = VentanaRepeticiones()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

| Pieza | Qué hace |
|---|---|
| `procesar` | Pide los puntos del brazo; si se ve, calcula el ángulo, lo dibuja y se lo da al contador |
| `dibujar_brazo` | Dibuja sobre la imagen las dos líneas del brazo que se mide |
| `sumar_una` y `poner_a_cero` | La alternativa de ratón y teclado: cambian la misma cuenta |
| `encender_camara`, `leer_fotograma`, `mostrar` y `closeEvent` | La cámara, como en las actividades anteriores |

Después, en la terminal:

```powershell
python main.py
```

**Comprueba que…** la cámara empieza apagada; al encenderla, sentado de frente y a un metro de la cámara, se ve tu brazo derecho dibujado en amarillo, a la derecha de la imagen; la etiqueta dice el ángulo del codo, cerca de 170° con el brazo estirado; cada flexión completa suma una repetición, y mantener el brazo doblado no suma más; y «Sumar una» y «Poner a cero» (también con `Alt + S` y `Alt + P`) cambian el número.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| `FileNotFoundError: ... pose_landmarker_lite.task` | El modelo no está junto a `postura.py` | Descárgalo en la carpeta del proyecto con la orden del paso 1 |
| La etiqueta dice siempre «no se ve el brazo» | El hombro, el codo o la mano quedan fuera de la imagen | Aléjate de la cámara hasta que se vean el hombro, el codo y la mano |
| Se dibuja el brazo izquierdo, no el derecho | La imagen no está en espejo en `leer_fotograma` | Comprueba que `leer_fotograma` llama a `procesar` con `cv2.flip(fotograma, 1)` |
| A veces una flexión cuenta dos | Cerca de 90°, el ángulo sube y baja unos grados de una imagen a otra | Dobla el brazo del todo y estíralo del todo; en **Más práctica**, la solución con dos umbrales |
| No cuenta nada aunque el ángulo cambia | El codo no baja de 90° | Dobla más el brazo: la mano tiene que subir hasta cerca del hombro |
| «No se ha podido abrir la cámara» | Otro programa la está usando | Cierra los demás programas que usan la cámara |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\contar-repeticiones` tiene `postura.py`, `ventana.py`, `main.py`, `requirements.txt`, `pose_landmarker_lite.task` y `.venv` |
| 2 | `python postura.py pose.jpg` escribe un ángulo cercano a 172 grados, y con `doblado.jpg`, cercano a 68 |
| 3 | La prueba del contador del paso 3 escribe `2` |
| 4 | En la ventana, la cámara empieza apagada y, al encenderla, se dibuja el brazo derecho y se lee el ángulo del codo |
| 5 | Cada flexión completa suma una repetición; mantener el brazo doblado no suma más |
| 6 | «Sumar una» y «Poner a cero» funcionan con el ratón y con `Alt + S` y `Alt + P` |
| 7 | Sabes decir por qué se cuentan los cambios de estado y no las imágenes con el codo doblado, y para qué sirve la visibilidad |

## Hazlo tú

¿Cuántas repeticiones cuenta el `Contador` con estos ángulos? Piénsalo antes de probarlo en la terminal, como en el paso 3.

```text
170, 95, 89, 91, 88, 92, 170
```

<details>
<summary>Solución</summary>

Cuenta **2**, aunque solo hay una flexión. Con 95 sigue estirado; con 89 pasa a doblado; con 91 vuelve a estirado (de doblado a estirado: suma 1); con 88, doblado otra vez; con 92, estirado (suma otra); y con 170 sigue estirado.

```powershell
python -c "import postura; c = postura.Contador(); [c.actualizar(g) for g in (170, 95, 89, 91, 88, 92, 170)]; print(c.repeticiones)"
```

Cerca del umbral, el ángulo que mide el modelo baila unos grados de una imagen a otra, y con un solo umbral cada baile cuenta como una repetición ([UD4, apartado 13](../apuntes-reconocer-disenar-y-probar.md#13-puntos-del-cuerpo-un-ángulo-un-umbral-y-repeticiones)).

</details>

## Más práctica

Cambia el `Contador` para que use **dos umbrales**: pasa a doblado por debajo de 70° y a estirado por encima de 110°; entre los dos, el estado no cambia. ¿Cuántas cuenta ahora con los ángulos de **Hazlo tú**? ¿Y con los del paso 3?

<details>
<summary>Solución</summary>

```python
class Contador:
    """Cuenta repeticiones: una cada vez que el codo pasa de doblado a estirado."""

    DOBLADO = 70            # grados: por debajo, pasa a doblado
    ESTIRADO = 110          # grados: por encima, pasa a estirado; entre los dos, no cambia

    def __init__(self):
        self.repeticiones = 0
        self.doblado = False

    def actualizar(self, grados):
        if grados < self.DOBLADO:
            self.doblado = True
        elif grados > self.ESTIRADO and self.doblado:
            self.doblado = False
            self.repeticiones += 1          # cambio de estado: de doblado a estirado
```

Con los ángulos de **Hazlo tú** cuenta **0**: ninguno baja de 70°, así que el brazo nunca llega a estar doblado. Para contar, la flexión tiene que ser completa. Con los del paso 3 (170, 60, 45, 165, 50, 170) sigue contando **2**. Los dos umbrales dejan en medio una zona en la que el estado no cambia: es la **histéresis**, y evita que el baile del ángulo cerca de un umbral cuente varias veces ([UD4, apartado 13](../apuntes-reconocer-disenar-y-probar.md#13-puntos-del-cuerpo-un-ángulo-un-umbral-y-repeticiones)).

</details>

## Para ampliar

- **Pose Landmarker de MediaPipe**, en inglés: [qué hace, con el dibujo de los 33 puntos y sus números](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker), y [cómo se usa en Python](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker/python).
