"""Detector de gestos de la mano con la cámara, para usarlo en una ventana de Qt.

Usa el reconocedor de gestos de MediaPipe (MediaPipe Tasks), que ya viene entrenado y
reconoce siete gestos: puño (Closed_Fist), palma abierta (Open_Palm), dedo índice hacia
arriba (Pointing_Up), pulgar abajo (Thumb_Down), pulgar arriba (Thumb_Up), victoria
(Victory) y «te quiero» en lengua de signos (ILoveYou).

Interfaz:
    DetectorGestos(parent=None)
    iniciar() / detener()          enciende y apaga la cámara
    gestoDetectado(str)            señal: el nombre del gesto, una vez por gesto nuevo
    error(str)                     señal: no se pudo abrir la cámara o cargar el modelo

Prueba del detector solo, sin la ventana de valora-qt:  python gestos.py (Ctrl + C para salir)
"""
import time
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision
from PySide6.QtCore import QObject, QTimer, Signal

MODELO = Path(__file__).with_name("gesture_recognizer.task")     # el modelo ya entrenado, junto a este archivo

NOMBRES = {"Closed_Fist": "puño", "Open_Palm": "palma abierta", "Pointing_Up": "índice arriba",
           "Thumb_Down": "pulgar abajo", "Thumb_Up": "pulgar arriba", "Victory": "victoria",
           "ILoveYou": "te quiero"}


class DetectorGestos(QObject):
    gestoDetectado = Signal(str)
    error = Signal(str)

    CONFIRMAR = 5          # fotogramas seguidos con el mismo gesto para darlo por bueno
    UMBRAL = 0.6           # confianza mínima, de 0 a 1, para aceptar un gesto

    def __init__(self, parent=None, camara=0):
        super().__init__(parent)
        self._camara = camara
        self._captura = None
        self._reconocedor = None
        self._temporizador = QTimer(self)
        self._temporizador.timeout.connect(self._leer_fotograma)
        self._candidato, self._repeticiones, self._ultimo = None, 0, None

    def iniciar(self):
        try:
            opciones = vision.GestureRecognizerOptions(
                # El archivo del modelo lo abre Python, que entiende la ñ y las tildes, y se le pasa
                # a MediaPipe ya leído: MediaPipe (en C++) no abre en Windows rutas con esos caracteres
                base_options=mp_python.BaseOptions(model_asset_buffer=MODELO.read_bytes()),
                running_mode=vision.RunningMode.VIDEO,
                num_hands=1,
            )
            self._reconocedor = vision.GestureRecognizer.create_from_options(opciones)
        except Exception as e:
            self.error.emit(f"No se ha podido cargar el modelo de gestos: {e}")
            return False
        self._captura = cv2.VideoCapture(self._camara)
        if not self._captura.isOpened():
            self.error.emit("No se ha podido abrir la cámara.")
            self.detener()
            return False
        self._inicio = time.monotonic()
        self._temporizador.start(66)       # unos 15 fotogramas por segundo
        return True

    def detener(self):
        self._temporizador.stop()
        if self._captura is not None:
            self._captura.release()
            self._captura = None
        if self._reconocedor is not None:
            self._reconocedor.close()
            self._reconocedor = None
        self._candidato, self._repeticiones, self._ultimo = None, 0, None

    def _leer_fotograma(self):
        ok, imagen = self._captura.read()
        if not ok:
            return
        imagen = cv2.flip(imagen, 1)                              # como un espejo
        rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)             # MediaPipe trabaja en RGB
        instante = int((time.monotonic() - self._inicio) * 1000)  # milisegundos, siempre creciente
        resultado = self._reconocedor.recognize_for_video(
            mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), instante)
        gesto = None
        if resultado.gestures:
            mejor = resultado.gestures[0][0]                      # el gesto más probable de la mano
            if mejor.category_name != "None" and mejor.score > self.UMBRAL:
                gesto = mejor.category_name
        self._procesar(gesto)

    def _procesar(self, gesto):
        """Emite el gesto solo cuando se repite varios fotogramas y es distinto del anterior."""
        if gesto == self._candidato:
            self._repeticiones += 1
        else:
            self._candidato, self._repeticiones = gesto, 1
        if self._repeticiones == self.CONFIRMAR:
            if gesto is not None and gesto != self._ultimo:
                self.gestoDetectado.emit(gesto)
            self._ultimo = gesto


if __name__ == "__main__":
    # Prueba del detector solo, sin ventana: escribe en la terminal cada gesto nuevo
    import signal
    import sys
    from PySide6.QtCore import QCoreApplication

    signal.signal(signal.SIGINT, signal.SIG_DFL)     # Ctrl + C termina el programa
    app = QCoreApplication(sys.argv)
    detector = DetectorGestos()
    detector.gestoDetectado.connect(lambda g: print(f"Gesto: {NOMBRES.get(g, g)} ({g})"))
    detector.error.connect(print)
    if detector.iniciar():
        sys.exit(app.exec())
