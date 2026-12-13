# DI · A45 · Realidad aumentada con marcadores ArUco

**Para descargar:** el [programa terminado](A45-realidad-aumentada.zip), con `marcadores.py`, `generar_marcador.py`, `ventana.py`, `main.py`, `requirements.txt` y los dos marcadores para imprimir, `marcador-0.png` y `marcador-1.png`, para compararlo con el propio al terminar.

## Introducción

La **realidad aumentada** dibuja información sobre la imagen real de la cámara, en el sitio donde está aquello de lo que habla. Para saber dónde dibujar necesita una referencia en la imagen. La más sencilla es un **marcador ArUco**: un cuadrado impreso de cuadros blancos y negros con un número, que **OpenCV** encuentra en la imagen aunque esté girado o inclinado.

En esta actividad, dos marcadores van pegados a dos objetos del aula, una planta y una impresora. La ventana muestra la cámara y, sobre cada marcador, su contorno y el nombre del objeto; al lado, la descripción del objeto que ve. La misma descripción se elige también en una lista desplegable, con el ratón o con el teclado (`Alt + O` y las flechas): sin marcador, o sin cámara, la información sigue al alcance.

**Qué hace falta:** una cámara web y una impresora para los marcadores.

El flujo, de principio a fin:

```text
generar_marcador.py ──→ marcador-0.png, marcador-1.png ──imprimir──→ pegados en los objetos
                                                                            │
cámara ──cada 66 ms──→ imagen ──ArucoDetector──→ número y 4 esquinas ──→ contorno y nombre encima
                                                        │
                                                        └──→ la lista elige ese objeto ←── ratón o teclado
```

Son cuatro pasos: el proyecto, los marcadores para imprimir, detectar y dibujar en una imagen, y la ventana con la cámara.

## Paso 1 · El proyecto y su entorno

**Qué se consigue.** La carpeta `C:\dam\di\realidad-aumentada`, abierta en VS Code, con su entorno virtual, PySide6 y OpenCV.

**Lo que hay que saber.**

- **OpenCV** lee la cámara, trata las imágenes y, en su módulo `cv2.aruco`, genera y detecta marcadores ArUco. Desde la versión 4.7, ArUco viene en el paquete normal, `opencv-python`. [UD4, apartado 14](../apuntes-reconocer-disenar-y-probar.md#14-marcadores-aruco-realidad-aumentada-con-opencv).
- El entorno virtual se crea y se activa como en la [A21](../../UD2-pyside6-y-qt-designer/actividades/A21-minidi-y-su-ejecutable.md#paso-1--el-proyecto-y-su-entorno).

**Qué hay que hacer.**

1. En una terminal PowerShell:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\realidad-aumentada
   cd C:\dam\di\realidad-aumentada
   code .
   ```

2. Crea `requirements.txt`:

   ```text
   PySide6-Essentials==6.12.*
   opencv-python==5.1.*
   ```

3. En la terminal de VS Code:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

**Comprueba que…** la línea de la terminal empieza por `(.venv)` y `pip show opencv-python` dice `Version: 5.1…`.

## Paso 2 · Los marcadores para imprimir

**Qué se consigue.** Los archivos `marcador-0.png` y `marcador-1.png`, impresos y pegados en dos objetos.

**Lo que hay que saber.**

- Los marcadores se agrupan en **diccionarios**: `DICT_4X4_50` tiene 50, del 0 al 49, de 4 × 4 cuadros. Con pocos cuadros, cada cuadro es más grande y se reconoce desde más lejos. [UD4, apartado 14](../apuntes-reconocer-disenar-y-probar.md#14-marcadores-aruco-realidad-aumentada-con-opencv).
- `cv2.aruco.generateImageMarker(diccionario, número, lado)` dibuja el marcador de ese número. Necesita un **borde blanco** alrededor, porque el detector busca el contorno negro sobre blanco: `cv2.copyMakeBorder` se lo añade.
- `OBJETOS` dice qué objeto lleva cada número: su nombre, que se dibujará sobre la imagen, y su descripción, que irá en la ventana. `cv2.putText` solo escribe letras sin tilde: por eso los nombres no llevan ninguna, y la descripción, que la escribe Qt, sí.
- `generar_marcador.py` toma el diccionario y los objetos de `marcadores.py`: así están en un solo sitio, y el programa que detecta usa los mismos.

**Qué hay que hacer.** Crea `marcadores.py`, de momento con el diccionario y los objetos:

```python
"""Marcadores ArUco con OpenCV: el diccionario y qué objeto lleva cada marcador."""
import cv2

# Diccionario de 50 marcadores de 4 × 4 cuadros: cada número, del 0 al 49, es un dibujo distinto
DICCIONARIO = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)

# Qué objeto lleva pegado cada marcador: el nombre se dibuja sobre la imagen; la descripción va en la ventana.
# OpenCV solo dibuja letras sin tilde: por eso los nombres no llevan ninguna
OBJETOS = {
    0: ("Planta", "Planta del aula: se riega los lunes y los jueves."),
    1: ("Impresora", "Impresora del aula: el tóner de repuesto está en el armario."),
}
```

Crea `generar_marcador.py`:

```python
"""Crea los marcadores ArUco para imprimir: marcador-0.png y marcador-1.png.

Se ejecuta con:  python generar_marcador.py
"""
from pathlib import Path

import cv2

from marcadores import DICCIONARIO, OBJETOS

CARPETA = Path(__file__).parent
LADO = 400                  # píxeles del marcador
BORDE = 50                  # margen blanco alrededor: sin él, el detector no ve dónde empieza el marcador


def main():
    for numero in OBJETOS:
        marcador = cv2.aruco.generateImageMarker(DICCIONARIO, numero, LADO)
        con_borde = cv2.copyMakeBorder(marcador, BORDE, BORDE, BORDE, BORDE, cv2.BORDER_CONSTANT, value=255)
        cv2.imwrite(str(CARPETA / f"marcador-{numero}.png"), con_borde)
        print(f"marcador-{numero}.png: {OBJETOS[numero][0]}")


if __name__ == "__main__":
    main()
```

Después, en la terminal:

```powershell
python generar_marcador.py
```

Imprime los dos marcadores, cada uno de unos 6 cm de lado como mínimo, sin recortar el margen blanco. Pega `marcador-0.png` en una planta (o en una maceta, un libro, lo que haga de planta) y `marcador-1.png` en una impresora.

**Comprueba que…** la terminal escribe `marcador-0.png: Planta` y `marcador-1.png: Impresora`, y que en la carpeta hay dos imágenes de 500 × 500 píxeles con un cuadrado negro de dibujos distintos y un margen blanco.

## Paso 3 · Detectar y dibujar en una imagen

**Qué se consigue.** `python marcadores.py marcador-0.png` escribe los números de los marcadores que hay en la imagen y guarda `resultado.png`, con el contorno y el nombre dibujados encima.

**Lo que hay que saber.**

- `cv2.aruco.ArucoDetector(diccionario).detectMarkers(imagen)` devuelve, para cada marcador que ve, sus **cuatro esquinas** en píxeles y su **número**. Si no ve ninguno, los números son `None`. `detectar` los devuelve como una lista de `(número, esquinas)`, solo de los marcadores que tienen objeto. [UD4, apartado 14](../apuntes-reconocer-disenar-y-probar.md#14-marcadores-aruco-realidad-aumentada-con-opencv).
- Con las esquinas, `cv2.polylines` dibuja el contorno del marcador, que puede estar girado o inclinado. El nombre va justo encima, sobre un **rectángulo negro**: así se lee sobre cualquier fondo, que es la imagen real y cambia. Es el criterio de legibilidad de la realidad aumentada. [UD4, apartado 5](../apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).
- `cv2.getTextSize` dice cuánto ocupa el texto, para hacer el rectángulo a su medida.
- `detectar` y `dibujar` reciben una imagen y no saben de dónde viene: se prueban con un archivo, sin cámara.

**Qué hay que hacer.** Sustituye `marcadores.py` por esta versión, que añade el detector, las funciones `detectar` y `dibujar`, y la prueba con una imagen:

```python
"""Marcadores ArUco con OpenCV: dónde está cada marcador en la imagen y una etiqueta dibujada encima.

Se prueba con una imagen, sin cámara:  python marcadores.py marcador-0.png
(guarda resultado.png, con lo que se ha dibujado encima)
"""
import sys
from pathlib import Path

import cv2

# Diccionario de 50 marcadores de 4 × 4 cuadros: cada número, del 0 al 49, es un dibujo distinto
DICCIONARIO = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
DETECTOR = cv2.aruco.ArucoDetector(DICCIONARIO)

# Qué objeto lleva pegado cada marcador: el nombre se dibuja sobre la imagen; la descripción va en la ventana.
# OpenCV solo dibuja letras sin tilde: por eso los nombres no llevan ninguna
OBJETOS = {
    0: ("Planta", "Planta del aula: se riega los lunes y los jueves."),
    1: ("Impresora", "Impresora del aula: el tóner de repuesto está en el armario."),
}

VERDE = (0, 200, 0)         # en OpenCV, los colores van en orden azul, verde y rojo
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)


def detectar(imagen):
    """Los marcadores conocidos de la imagen: una lista de (número, esquinas), con 4 esquinas (x, y)."""
    esquinas, numeros, _ = DETECTOR.detectMarkers(imagen)
    if numeros is None:
        return []
    return [(int(numero), cuatro.reshape(4, 2)) for numero, cuatro in zip(numeros.flatten(), esquinas)
            if int(numero) in OBJETOS]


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


if __name__ == "__main__":
    imagen = cv2.imread(sys.argv[1])
    detecciones = detectar(imagen)
    print("Marcadores:", [numero for numero, _ in detecciones])
    dibujar(imagen, detecciones)
    cv2.imwrite(str(Path(__file__).with_name("resultado.png")), imagen)
```

Después, en la terminal:

```powershell
python marcadores.py marcador-0.png
```

Haz también una foto con la aplicación **Cámara** de Windows en la que se vean los dos marcadores impresos, cópiala a la carpeta del proyecto como `foto.jpg` y pruébala:

```powershell
python marcadores.py foto.jpg
```

**Comprueba que…** con `marcador-0.png` escribe `Marcadores: [0]` y `resultado.png` tiene el contorno verde y la etiqueta «Planta» encima; y con `foto.jpg`, los dos números, `[0, 1]` o `[1, 0]`, y cada marcador con su contorno y su nombre en `resultado.png`.

## Paso 4 · La ventana con la cámara

**Qué se consigue.** Con `python main.py`, una ventana con la cámara y, al lado, la lista de objetos y la descripción: al enseñar un marcador, se dibuja su nombre encima y la lista elige su objeto; sin marcador, la lista se usa con el ratón o con el teclado.

**Lo que hay que saber.**

- Un **`QTimer`** lee la cámara cada 66 ms, y `procesar` detecta, dibuja y muestra la imagen. Aquí la imagen **no** va en espejo: las letras de la etiqueta saldrían al revés. [UD4, apartado 11](../apuntes-reconocer-disenar-y-probar.md#11-la-cámara-en-una-ventana-de-qt).
- Cuando ve un marcador, `procesar` elige su objeto en la lista con `setCurrentIndex`, igual que lo elige el ratón, y la señal `currentIndexChanged` pone la descripción. La ventana no distingue de dónde llega la elección: es la **alternativa** de teclado y ratón. [UD4, apartado 6](../apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).
- La etiqueta «&Objeto:» tiene la lista como **compañera** (`setBuddy`): `Alt + O` lleva el foco a la lista.
- Si el marcador se tapa o sale de la imagen, deja de dibujarse, pero la lista conserva el último objeto: la información no desaparece de golpe.

**Qué hay que hacer.** Crea `ventana.py` y `main.py`:

```python
"""La ventana: la cámara con una etiqueta sobre cada marcador y la descripción del objeto, que también se elige en la lista."""
import cv2
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtWidgets import QComboBox, QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

import marcadores


class VentanaRealidadAumentada(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Realidad aumentada")
        self.camara = None
        self.temporizador = QTimer(self)
        self.temporizador.timeout.connect(self.leer_fotograma)
        self.crear_controles()
        self.colocar_controles()
        self.mostrar_descripcion(0)

    def crear_controles(self):
        self.imagen = QLabel("Cámara apagada")
        self.imagen.setFixedSize(480, 360)
        self.imagen.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.objetos = QComboBox()
        for nombre, _ in marcadores.OBJETOS.values():
            self.objetos.addItem(nombre)
        self.objetos.currentIndexChanged.connect(self.mostrar_descripcion)
        self.descripcion = QLabel()
        self.descripcion.setWordWrap(True)
        self.boton_camara = QPushButton("&Cámara")
        self.boton_camara.setCheckable(True)
        self.boton_camara.toggled.connect(self.encender_camara)

    def colocar_controles(self):
        derecha = QVBoxLayout()
        etiqueta = QLabel("&Objeto:")
        etiqueta.setBuddy(self.objetos)                 # Alt + O lleva a la lista
        derecha.addWidget(etiqueta)
        derecha.addWidget(self.objetos)
        derecha.addWidget(self.descripcion)
        derecha.addStretch()
        derecha.addWidget(self.boton_camara)
        principal = QHBoxLayout(self)
        principal.addWidget(self.imagen)
        principal.addLayout(derecha)

    def mostrar_descripcion(self, indice):
        numero = list(marcadores.OBJETOS)[indice]
        self.descripcion.setText(marcadores.OBJETOS[numero][1])

    def encender_camara(self, encender):
        if encender:
            self.camara = cv2.VideoCapture(0)
            if not self.camara.isOpened():
                self.descripcion.setText("No se ha podido abrir la cámara")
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
            self.procesar(fotograma)                    # sin espejo: el texto de la etiqueta se lee bien

    def procesar(self, imagen):
        """Dibuja sobre cada marcador y elige en la lista el objeto del primero que ve."""
        detecciones = marcadores.detectar(imagen)
        marcadores.dibujar(imagen, detecciones)
        if detecciones:
            numero = detecciones[0][0]
            self.objetos.setCurrentIndex(list(marcadores.OBJETOS).index(numero))
        self.mostrar(imagen)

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

from ventana import VentanaRealidadAumentada


def main():
    app = QApplication(sys.argv)
    ventana = VentanaRealidadAumentada()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

| Pieza | Qué hace |
|---|---|
| `mostrar_descripcion` | Pone la descripción del objeto elegido en la lista; la llama la señal `currentIndexChanged` |
| `procesar` | Detecta los marcadores, los dibuja, elige en la lista el objeto del primero y muestra la imagen |
| `encender_camara`, `leer_fotograma`, `mostrar` y `closeEvent` | La cámara, como en las actividades anteriores, sin espejo |

Después, en la terminal:

```powershell
python main.py
```

**Comprueba que…** la ventana se abre con «Planta» en la lista, su descripción y la cámara apagada; `Alt + O` y las flechas cambian el objeto y su descripción; y, con la cámara encendida, al enseñar el marcador de la impresora se dibuja «Impresora» encima, girándolo el contorno lo sigue, y la lista cambia a «Impresora».

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| `AttributeError: module 'cv2' has no attribute 'aruco'` | Hay una versión antigua de OpenCV en el entorno | `pip install -r requirements.txt` con el entorno activado; `pip show opencv-python` tiene que decir 5.1 |
| El marcador impreso no se detecta | Muy pequeño, muy lejos, con brillos o sin el margen blanco | Imprímelo más grande, con su margen, en papel mate, y acércalo a la cámara |
| Se detecta a ratos | Poca luz, o el marcador se mueve rápido | Más luz y movimientos más lentos |
| La etiqueta se lee al revés | La imagen está en espejo | En `leer_fotograma`, `procesar(fotograma)`, sin `cv2.flip` |
| `resultado.png` no cambia | Se está mirando un archivo abierto antes | Ciérralo y vuelve a abrirlo después de ejecutar `marcadores.py` |
| «No se ha podido abrir la cámara» | Otro programa la está usando | Cierra los demás programas que usan la cámara |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\realidad-aumentada` tiene `marcadores.py`, `generar_marcador.py`, `ventana.py`, `main.py`, `requirements.txt`, `marcador-0.png`, `marcador-1.png` y `.venv` |
| 2 | Los dos marcadores están impresos, con su margen blanco |
| 3 | `python marcadores.py marcador-0.png` escribe `Marcadores: [0]` y `resultado.png` tiene el contorno y «Planta» |
| 4 | Con una foto de los dos marcadores impresos, detecta los dos números |
| 5 | En la ventana, con la cámara, cada marcador lleva su nombre encima y la lista elige su objeto |
| 6 | Sin cámara, `Alt + O` y las flechas eligen el objeto y muestran su descripción |
| 7 | Sabes decir para qué sirven el margen blanco, el rectángulo negro detrás del nombre y la lista de objetos |

## Hazlo tú

Con la ventana abierta y la cámara encendida, tapa con la mano una esquina del marcador, después dóblalo un poco y, por último, aléjalo hasta que deje de detectarse. ¿Qué pasa con el dibujo y con la lista en cada caso? ¿Por qué la lista no vuelve a «Planta» cuando el marcador desaparece?

<details>
<summary>Solución</summary>

Con una esquina tapada o el papel doblado, el detector ya no encuentra el cuadrado completo y deja de dibujar el contorno y el nombre: sin la referencia, no sabe dónde dibujar. Al alejarlo, los cuadros se hacen tan pequeños que no se distinguen, y pasa lo mismo ([UD4, apartado 5](../apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada)).

La lista no cambia porque `procesar` solo la toca cuando **hay** detecciones (`if detecciones:`). Así, la descripción del último objeto visto se queda a la vista aunque el marcador se pierda un instante, y se puede seguir leyendo o cambiar con el teclado.

</details>

## Más práctica

Añade un tercer objeto, «Pizarra», con el marcador número 2 y la descripción «Pizarra del aula: los rotuladores están en el cajón de la mesa.». ¿Qué hay que cambiar en el código? Genera e imprime su marcador y pruébalo.

<details>
<summary>Solución</summary>

Solo `OBJETOS`, en `marcadores.py`:

```python
OBJETOS = {
    0: ("Planta", "Planta del aula: se riega los lunes y los jueves."),
    1: ("Impresora", "Impresora del aula: el tóner de repuesto está en el armario."),
    2: ("Pizarra", "Pizarra del aula: los rotuladores están en el cajón de la mesa."),
}
```

`python generar_marcador.py` crea ahora también `marcador-2.png`, porque recorre `OBJETOS`. La lista de la ventana se llena con los nombres de `OBJETOS`, y `detectar` acepta los números que están en `OBJETOS`: los tres programas toman los objetos del mismo sitio, y no hay que tocar nada más.

</details>

## Para ampliar

- **ArUco en OpenCV**, en inglés: [detección de marcadores ArUco](https://docs.opencv.org/5.x/d5/dae/tutorial_aruco_detection.html), con los diccionarios, los parámetros del detector y cómo calcular la posición del marcador en 3D.
