"""Qué reconoce el modelo de gestos de MediaPipe, en directo: el gesto y su confianza.

El modelo, gesture_recognizer.task, ya viene entrenado: aquí solo se usa. Recibe cada
imagen de la cámara y devuelve el gesto más probable de la mano y su confianza, de 0 a 1.
No usa Qt: un bucle lee la cámara, pregunta al modelo y escribe la respuesta en la imagen.

Se ejecuta desde la carpeta del proyecto:  python ver_modelo.py    (Esc para salir)
"""
import time
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

MODELO = Path(__file__).with_name("gesture_recognizer.task")
VERDE = (0, 200, 0)             # en OpenCV, los colores van en orden azul, verde y rojo
ROJO = (0, 0, 255)
TECLA_ESC = 27


def crear_reconocedor():
    """El reconocedor de gestos, con el modelo ya entrenado, para las imágenes de un vídeo."""
    opciones = vision.GestureRecognizerOptions(
        # Python lee el archivo y se lo pasa a MediaPipe: en Windows, MediaPipe no abre rutas con ñ o tildes
        base_options=mp_python.BaseOptions(model_asset_buffer=MODELO.read_bytes()),
        running_mode=vision.RunningMode.VIDEO,
        num_hands=1,
    )
    return vision.GestureRecognizer.create_from_options(opciones)


def describir(resultado):
    """El gesto más probable y su confianza. Si no hay ninguna mano en la imagen, ("Sin mano", 0.0)."""
    if not resultado.gestures:
        return "Sin mano", 0.0
    mejor = resultado.gestures[0][0]        # de la primera mano, el gesto más probable
    return mejor.category_name, mejor.score


def main():
    reconocedor = crear_reconocedor()
    camara = cv2.VideoCapture(0)
    if not camara.isOpened():
        print("No se ha podido abrir la cámara.")
        return
    inicio = time.monotonic()
    # El bucle no termina hasta que se pulsa Esc: mientras, el programa no hace otra cosa
    while True:
        ok, imagen = camara.read()
        if not ok:
            break
        imagen = cv2.flip(imagen, 1)                              # como un espejo
        rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)             # MediaPipe trabaja en RGB
        instante = int((time.monotonic() - inicio) * 1000)        # milisegundos, siempre creciente
        resultado = reconocedor.recognize_for_video(
            mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), instante)
        gesto, confianza = describir(resultado)
        # OpenCV solo escribe letras sin tilde: por eso los gestos salen con su nombre en inglés
        # En verde, si la confianza pasa de 0.6; si no, en rojo
        color = VERDE if confianza > 0.6 else ROJO
        cv2.putText(imagen, f"{gesto}  {confianza:.2f}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
        cv2.imshow("ver_modelo - Esc para salir", imagen)
        if cv2.waitKey(1) == TECLA_ESC:
            break
    camara.release()
    reconocedor.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
