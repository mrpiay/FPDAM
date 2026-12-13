# DI · A41 · Un modelo propio con Teachable Machine

**Para descargar:** el [programa terminado](A41-mi-modelo.zip), con `modelo.py`, `ventana.py`, `main.py` y `requirements.txt`, para compararlo con el propio al terminar. No trae el modelo: cada estudiante entrena y exporta el suyo.

## Introducción

Un modelo de aprendizaje automático reconoce lo que ha aprendido de unos ejemplos. **Teachable Machine** es una web de Google que entrena un modelo **propio** sin programar: se le dan imágenes de cada cosa que se quiere distinguir, entrena con ellas en un minuto y deja descargar el modelo para usarlo en un programa.

En esta actividad se entrena un modelo que distingue un **bolígrafo**, una **libreta** y **nada**, y se usa desde Python en una ventana de Qt: la cámara, a un lado, y al otro la lista de las tres clases, que se marca sola cuando el modelo está seguro de lo que ve. La lista también se marca con el ratón o con las flechas del teclado: el modelo es un atajo, no la única forma de usar la ventana.

**Qué hace falta:** una cámara web y un navegador (Chrome o Edge) con conexión, para abrir Teachable Machine.

El flujo, de principio a fin:

```text
muestras de cada clase ──Train Model──→ el modelo ──Export Model──→ model_unquant.tflite + labels.txt
                                                                              │
cámara ──cada 66 ms──→ imagen ──clasificar──→ «Bolígrafo (0.97)» ──≥ 0.8──→ se marca en la lista
```

Son siete pasos: las clases, las muestras, entrenar y probar, exportar, el proyecto de Python, el modelo con una foto y el modelo en la ventana.

## Paso 1 · El proyecto y sus clases

**Qué se consigue.** Un proyecto de imagen en Teachable Machine con tres clases: «Bolígrafo», «Libreta» y «Nada».

**Lo que hay que saber.**

- Una **clase** es cada cosa que el modelo tiene que distinguir. Hace falta una clase para cuando **no hay nada** delante: el modelo siempre elige una de sus clases, y sin ella diría «Bolígrafo» ante una mesa vacía. [UD4, apartado 10](../apuntes-reconocer-disenar-y-probar.md#10-entrenar-un-modelo-propio-con-teachable-machine).
- Teachable Machine funciona en el navegador. La web está en inglés: los nombres de los botones van aquí tal como salen.

**Qué hay que hacer.**

1. Abre [teachablemachine.withgoogle.com/train](https://teachablemachine.withgoogle.com/train) y elige **Image Project** → **Standard image model**.
2. Salen dos clases, «Class 1» y «Class 2». Haz clic en el lápiz de cada una y llámalas **Bolígrafo** y **Libreta**.
3. Pulsa **Add a class** y llama a la tercera **Nada**.

**Comprueba que…** hay tres tarjetas de clase, en este orden: «Bolígrafo», «Libreta» y «Nada».

## Paso 2 · Las muestras

**Qué se consigue.** Unas 200 imágenes de cada clase, grabadas con la cámara.

**Lo que hay que saber.**

- Una **muestra** es cada imagen de ejemplo de una clase. El modelo aprende lo que tienen en común las muestras de cada clase: si todas tienen el mismo fondo y la misma posición, puede aprender el fondo en lugar del objeto. [UD4, apartado 10](../apuntes-reconocer-disenar-y-probar.md#10-entrenar-un-modelo-propio-con-teachable-machine).
- Conviene un número parecido de muestras en cada clase, para que el modelo no tienda a elegir la que tiene más.

**Qué hay que hacer.**

1. En la tarjeta «Bolígrafo», pulsa **Webcam** y permite el uso de la cámara cuando lo pida el navegador.
2. Pon el bolígrafo delante de la cámara y mantén pulsado **Hold to Record** mientras lo mueves: más cerca y más lejos, girado, en las dos manos. Para cuando el contador marque unas 200 muestras.
3. Haz lo mismo en «Libreta», con la libreta abierta y cerrada.
4. En «Nada», graba la mesa, la pared, tu cara y tus manos vacías: todo lo que puede ver la cámara cuando no hay ni bolígrafo ni libreta.

**Comprueba que…** cada tarjeta dice unas 200 *Image Samples* y que, al pasar por las miniaturas, se ven posiciones y distancias distintas.

## Paso 3 · Entrenar y probar

**Qué se consigue.** Un modelo entrenado que, en la vista previa, reconoce el bolígrafo y la libreta con una confianza cercana a 1.

**Lo que hay que saber.**

- Teachable Machine parte de un modelo ya entrenado con millones de imágenes y solo aprende la parte que decide entre las clases propias: por eso entrena en un minuto. [UD4, apartado 10](../apuntes-reconocer-disenar-y-probar.md#10-entrenar-un-modelo-propio-con-teachable-machine).
- Para cada imagen, el modelo da una **confianza** por clase, de 0 a 1, y entre todas suman 1. [UD4, apartado 2](../apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo).
- Un modelo se prueba con lo que **no** estaba en las muestras: otra luz, otro fondo, otro bolígrafo.

**Qué hay que hacer.**

1. Pulsa **Train Model** y espera a que termine, sin cambiar de pestaña: si la pestaña no se ve, el navegador para el entrenamiento.
2. En **Preview**, a la derecha, pon delante de la cámara el bolígrafo, la libreta y nada, y mira las barras de cada clase.
3. Prueba con otro bolígrafo y con otra luz. Si alguna clase falla, graba más muestras de ese caso en su tarjeta y vuelve a pulsar **Train Model**.

**Comprueba que…** en la vista previa, con el bolígrafo delante, la barra «Bolígrafo» pasa del 80 %; con la libreta, la de «Libreta»; y sin nada, la de «Nada».

## Paso 4 · Exportar el modelo

**Qué se consigue.** El archivo `converted_tflite.zip`, con el modelo y los nombres de sus clases, y el proyecto de Teachable Machine guardado.

**Lo que hay que saber.**

- **TensorFlow Lite, Floating point** es la exportación más sencilla para Python: un zip con `model_unquant.tflite`, el modelo, y `labels.txt`, una clase por línea con su número delante (`0 Bolígrafo`). OpenCV lo abre sin instalar nada más. [UD4, apartado 10](../apuntes-reconocer-disenar-y-probar.md#10-entrenar-un-modelo-propio-con-teachable-machine).
- El proyecto, con sus muestras, no se guarda solo: si se cierra la pestaña, se pierde. Se descarga como archivo `.tm`, que se vuelve a abrir en Teachable Machine para añadir muestras o clases.

**Qué hay que hacer.**

1. Pulsa **Export Model**, elige la pestaña **Tensorflow Lite**, marca **Floating point** y pulsa **Download my model**. Tarda un poco: Teachable Machine convierte el modelo antes de descargarlo.
2. En el menú de la izquierda (las tres rayas, arriba), elige **Download project as file** y guarda el `.tm`.

**Comprueba que…** en la carpeta Descargas están `converted_tflite.zip` y el proyecto `.tm`, y que el zip tiene dentro `model_unquant.tflite` y `labels.txt`.

## Paso 5 · El proyecto de Python

**Qué se consigue.** La carpeta `C:\dam\di\mi-modelo`, abierta en VS Code, con su entorno virtual, PySide6 y OpenCV, y los dos archivos del modelo.

**Lo que hay que saber.**

- **OpenCV** (`opencv-python`) lee la cámara, trata las imágenes y, con su módulo `dnn`, ejecuta modelos de TensorFlow Lite. [UD4, apartado 2](../apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo).
- El entorno virtual se crea y se activa como en la [A21](../../UD2-pyside6-y-qt-designer/actividades/A21-minidi-y-su-ejecutable.md#paso-1--el-proyecto-y-su-entorno).

**Qué hay que hacer.**

1. En una terminal PowerShell:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\mi-modelo
   cd C:\dam\di\mi-modelo
   code .
   ```

2. Copia a `C:\dam\di\mi-modelo` los dos archivos de `converted_tflite.zip`: `model_unquant.tflite` y `labels.txt`.
3. Crea `requirements.txt`:

   ```text
   PySide6-Essentials==6.12.*
   opencv-python==5.1.*
   ```

4. En la terminal de VS Code:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

**Comprueba que…** la línea de la terminal empieza por `(.venv)`, `pip show opencv-python` dice `Version: 5.1…` y la carpeta tiene `model_unquant.tflite`, `labels.txt` y `requirements.txt`.

## Paso 6 · El modelo con una foto

**Qué se consigue.** `python modelo.py foto.jpg` escribe la clase que ve el modelo en una foto y su confianza, sin cámara ni ventana.

**Lo que hay que saber.**

- `cv2.dnn.readNetFromTFLite` carga el modelo, y `labels.txt` da los nombres de las clases, en el mismo orden que las confianzas que devuelve el modelo. [UD4, apartado 10](../apuntes-reconocer-disenar-y-probar.md#10-entrenar-un-modelo-propio-con-teachable-machine).
- El modelo espera la imagen como las muestras con las que aprendió: un cuadrado del centro de 224 × 224 píxeles, en RGB y con valores de -1 a 1. `cv2.dnn.blobFromImage` la prepara así en una línea: `crop=True` recorta el centro, `swapRB=True` pasa de BGR (el orden de OpenCV) a RGB, y restar 127,5 y multiplicar por 1/127,5 lleva cada valor de 0..255 a -1..1.
- `np.argmax` da la posición de la confianza más alta: esa posición en la lista de clases es la clase más probable.
- La función `clasificar` no sabe de dónde viene la imagen: sirve igual para una foto que para la cámara, y así se puede probar sin cámara. [UD4, apartado 11](../apuntes-reconocer-disenar-y-probar.md#11-la-cámara-en-una-ventana-de-qt).

**Qué hay que hacer.** Crea `modelo.py`:

```python
"""El modelo entrenado en Teachable Machine, desde Python: qué clase ve en una imagen y con qué confianza.

Usa los dos archivos que exporta Teachable Machine (TensorFlow Lite, Floating point), junto a este:
model_unquant.tflite, el modelo, y labels.txt, los nombres de las clases.

Se prueba con una foto, sin cámara:  python modelo.py foto.jpg
"""
import sys
from pathlib import Path

import cv2
import numpy as np

CARPETA = Path(__file__).parent
MODELO = CARPETA / "model_unquant.tflite"
ETIQUETAS = CARPETA / "labels.txt"
TAMANO = 224                # Teachable Machine entrena con imágenes de 224 × 224 píxeles


def cargar_modelo():
    """La red del modelo y la lista de los nombres de las clases, en el orden de labels.txt."""
    red = cv2.dnn.readNetFromTFLite(str(MODELO))
    # Cada línea de labels.txt es «número nombre», como «0 Bolígrafo»: se queda el nombre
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


if __name__ == "__main__":
    red, clases = cargar_modelo()
    imagen = cv2.imread(sys.argv[1])
    clase, confianza = clasificar(red, clases, imagen)
    print(f"{clase}  {confianza:.2f}")
```

Haz una foto del bolígrafo con la aplicación **Cámara** de Windows (se guarda en *Imágenes > Álbum de cámara*), cópiala a la carpeta del proyecto con el nombre `foto.jpg` y, en la terminal:

```powershell
python modelo.py foto.jpg
```

**Comprueba que…** escribe `Bolígrafo` y una confianza cercana a 1, como `Bolígrafo  0.98`.

**Si falla…** si la confianza sale baja, o la clase no es la que toca, la foto es muy distinta de las muestras (otra luz, otro fondo): vuelve al paso 2, añade muestras parecidas y exporta de nuevo.

## Paso 7 · El modelo en la ventana

**Qué se consigue.** Con `python main.py`, una ventana con la cámara y la lista de las clases: al poner el bolígrafo delante, se marca «Bolígrafo»; y la lista también se marca con el ratón o con las flechas.

**Lo que hay que saber.**

- Un **`QTimer`** lee una imagen de la cámara cada 66 ms; entre una y otra, la ventana sigue atendiendo los clics. La imagen de OpenCV se pasa a una `QPixmap` para mostrarla en un `QLabel`. [UD4, apartado 11](../apuntes-reconocer-disenar-y-probar.md#11-la-cámara-en-una-ventana-de-qt).
- La imagen va **en espejo** (`cv2.flip`), como en la vista previa de Teachable Machine.
- El **umbral**: la lista solo cambia si la confianza llega a 0,8. Por debajo, el modelo duda y la ventana no hace nada, aunque sí escribe lo que ve. [UD4, apartado 2](../apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo).
- El modelo marca la lista con `setCurrentRow`, igual que la marca el ratón: la ventana no distingue de dónde llega la elección. Es la **alternativa** de teclado y ratón. [UD4, apartado 6](../apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).
- La cámara se enciende con un botón marcable, `&Cámara` (`Alt + C`), y está apagada al abrir la ventana: por **privacidad**, solo se enciende cuando se pide. Si no se abre, el botón se desmarca solo.

**Qué hay que hacer.** Crea `ventana.py` y `main.py`:

```python
"""La ventana: la cámara y, a su lado, la lista de clases del modelo, que se marca sola o con el ratón."""
import cv2
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import QHBoxLayout, QLabel, QListWidget, QPushButton, QVBoxLayout, QWidget

import modelo


class VentanaModelo(QWidget):
    UMBRAL = 0.8            # por debajo de esta confianza, la lista no cambia

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mi modelo")
        self.red, self.clases = modelo.cargar_modelo()
        self.camara = None
        # Qt llama a leer_fotograma cada 66 ms; entre una llamada y otra, atiende la ventana
        self.temporizador = QTimer(self)
        self.temporizador.timeout.connect(self.leer_fotograma)
        self.crear_controles()
        self.colocar_controles()

    def crear_controles(self):
        self.imagen = QLabel("Cámara apagada")
        self.imagen.setFixedSize(480, 360)
        self.imagen.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lista = QListWidget()
        self.lista.addItems(self.clases)
        self.resultado = QLabel("Modelo: —")
        self.boton_camara = QPushButton("&Cámara")
        self.boton_camara.setCheckable(True)
        self.boton_camara.toggled.connect(self.encender_camara)

    def colocar_controles(self):
        derecha = QVBoxLayout()
        derecha.addWidget(QLabel("¿Qué hay delante de la cámara?"))
        derecha.addWidget(self.lista)
        derecha.addWidget(self.resultado)
        derecha.addWidget(self.boton_camara)
        principal = QHBoxLayout(self)
        principal.addWidget(self.imagen)
        principal.addLayout(derecha)

    def encender_camara(self, encender):
        if encender:
            self.camara = cv2.VideoCapture(0)
            if not self.camara.isOpened():
                self.resultado.setText("No se ha podido abrir la cámara")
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
            self.procesar(cv2.flip(fotograma, 1))       # en espejo, como en Teachable Machine

    def procesar(self, imagen):
        """Muestra la imagen y, si el modelo está seguro, marca en la lista la clase que ve."""
        self.mostrar(imagen)
        clase, confianza = modelo.clasificar(self.red, self.clases, imagen)
        self.resultado.setText(f"Modelo: {clase} ({confianza:.2f})")
        if confianza >= self.UMBRAL:
            self.lista.setCurrentRow(self.clases.index(clase))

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

from ventana import VentanaModelo


def main():
    app = QApplication(sys.argv)
    ventana = VentanaModelo()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

| Pieza | Qué hace |
|---|---|
| `encender_camara` | Abre la cámara y arranca el temporizador, o lo para y la suelta |
| `leer_fotograma` | Lee una imagen de la cámara, la pone en espejo y se la pasa a `procesar` |
| `procesar` | Muestra la imagen, la clasifica y, si la confianza llega al umbral, marca la clase en la lista |
| `mostrar` | Convierte la imagen de OpenCV en una `QPixmap` y la pone en la etiqueta |
| `closeEvent` | Desmarca el botón al cerrar: se para el temporizador y se suelta la cámara |

Después, en la terminal:

```powershell
python main.py
```

**Comprueba que…** al abrirse, la cámara está apagada; al pulsar «Cámara», se ve la imagen en espejo; con el bolígrafo delante se marca «Bolígrafo» y, debajo, se lee su confianza; y con la cámara apagada, las flechas y el ratón marcan cualquier clase de la lista.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| El entrenamiento no avanza | La pestaña de Teachable Machine no estaba a la vista | Vuelve a la pestaña y deja que termine sin cambiar a otra |
| `cv2.error` al cargar el modelo, o `FileNotFoundError` | `model_unquant.tflite` o `labels.txt` no están junto a `modelo.py` | Copia los dos archivos del zip a la carpeta del proyecto |
| `IndexError` en `cargar_modelo` | `labels.txt` no tiene el formato `0 Bolígrafo` | Usa el `labels.txt` del mismo zip que el modelo, sin cambiarlo |
| Con la foto, el modelo elige casi siempre la misma clase | Esa clase tiene muchas más muestras, o todas sus muestras son muy parecidas | Graba más muestras variadas en las otras clases y vuelve a entrenar y exportar |
| «No se ha podido abrir la cámara» | Otro programa la está usando (Teachable Machine, Teams…) | Cierra la pestaña de Teachable Machine y los demás programas que la usan |
| La cámara tarda unos segundos en encenderse | Windows prepara la cámara la primera vez | Espera: las siguientes veces es más rápido |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | El proyecto de Teachable Machine tiene tres clases, «Bolígrafo», «Libreta» y «Nada», con unas 200 muestras cada una, y está guardado como `.tm` |
| 2 | En la vista previa de Teachable Machine, cada clase pasa del 80 % con su objeto delante |
| 3 | `C:\dam\di\mi-modelo` tiene `model_unquant.tflite`, `labels.txt`, `modelo.py`, `ventana.py`, `main.py`, `requirements.txt` y `.venv` |
| 4 | `python modelo.py foto.jpg`, con una foto del bolígrafo, escribe `Bolígrafo` y una confianza cercana a 1 |
| 5 | En la ventana, la cámara empieza apagada, y al encenderla el modelo marca en la lista lo que tiene delante |
| 6 | Con la cámara apagada, la lista se marca con el ratón y con las flechas |
| 7 | Sabes decir para qué sirven la clase «Nada», el umbral de 0,8 y la preparación de la imagen con `blobFromImage` |

## Hazlo tú

Con la ventana abierta y la cámara encendida, pon delante algo que no está en ninguna clase: el móvil, una taza o una mano con un objeto que no sea el bolígrafo. ¿Qué escribe la ventana debajo de la lista? ¿Cambia la lista? ¿Por qué?

<details>
<summary>Solución</summary>

El modelo **siempre** elige una de sus clases: no sabe decir «esto no lo conozco». Escribe la clase que más se parece, a menudo «Nada» o la del objeto más parecido, con una confianza que puede ser baja o alta.

Si la confianza no llega a 0,8, la lista no cambia: el umbral evita que una imagen dudosa haga algo. Si llega, la lista se marca aunque el modelo se equivoque: es un **falso positivo**. Por eso la clase «Nada» tiene que tener muestras variadas de todo lo que puede ver la cámara, y por eso la lista se puede cambiar siempre con el ratón ([UD4, apartado 10](../apuntes-reconocer-disenar-y-probar.md#10-entrenar-un-modelo-propio-con-teachable-machine)).

</details>

## Más práctica

Añade a tu modelo una cuarta clase, «Móvil», con sus muestras. Vuelve a entrenar, exporta el modelo y sustituye los dos archivos de la carpeta del proyecto. ¿Qué hay que cambiar en el código para que la ventana tenga cuatro clases?

<details>
<summary>Solución</summary>

Nada. En Teachable Machine: **Add a class**, llamarla «Móvil», grabar unas 200 muestras, **Train Model** y **Export Model** (Tensorflow Lite, Floating point). Al copiar el nuevo `model_unquant.tflite` y el nuevo `labels.txt`, `cargar_modelo` lee cuatro nombres, y la lista de la ventana se llena con ellos (`self.lista.addItems(self.clases)`). El código no sabe cuántas clases hay ni cómo se llaman: lo dice `labels.txt`, que siempre va con su modelo.

</details>

## Para ampliar

- **Teachable Machine**, en inglés: [la web](https://teachablemachine.withgoogle.com/) y los [ejemplos de código para usar los modelos exportados](https://github.com/googlecreativelab/teachablemachine-community), con la misma preparación de la imagen (224 × 224, de -1 a 1).
- **El módulo `dnn` de OpenCV**, en inglés: [`readNetFromTFLite` y `blobFromImage`](https://docs.opencv.org/4.x/d6/d0f/group__dnn.html).
