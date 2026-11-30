"""Pruebas del detector de gestos, sin cámara ni modelo: se le dan resultados inventados.

El detector solo avisa de un gesto cuando el modelo lo ve con confianza suficiente,
en varios fotogramas seguidos, y es distinto del anterior. Eso es lo que se prueba.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
from types import SimpleNamespace

import numpy as np

from gestos import DetectorGestos


def crear(qtbot):
    """Un detector y la lista de los gestos de los que va avisando."""
    detector = DetectorGestos()
    avisos = []
    detector.gestoDetectado.connect(avisos.append)
    return detector, avisos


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


def test_para_repetirlo_hay_que_bajar_la_mano(qtbot):
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 5)
    ver(detector, None, 5)                   # sin gesto: la mano baja
    ver(detector, "Thumb_Up", 5)
    assert avisos == ["Thumb_Up", "Thumb_Up"]


def test_un_fotograma_suelto_no_cuenta(qtbot):
    # Mientras la mano pasa de un gesto a otro, el modelo puede ver otro gesto en un fotograma
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 3)
    ver(detector, "Victory", 1)
    ver(detector, "Thumb_Up", 3)
    assert avisos == []


class CamaraFalsa:
    """Hace de cv2.VideoCapture: cada read() da una imagen negra."""

    def read(self):
        return True, np.zeros((48, 64, 3), dtype=np.uint8)


class ReconocedorFalso:
    """Hace del modelo: ve siempre el mismo gesto, con la confianza que se le diga."""

    def __init__(self, gesto, confianza):
        self.categoria = SimpleNamespace(category_name=gesto, score=confianza)

    def recognize_for_video(self, imagen, instante):
        return SimpleNamespace(gestures=[[self.categoria]])


def con_confianza(qtbot, confianza):
    """Los gestos de los que avisa el detector tras diez fotogramas con esa confianza."""
    detector, avisos = crear(qtbot)
    detector._captura = CamaraFalsa()
    detector._reconocedor = ReconocedorFalso("Victory", confianza)
    detector._inicio = 0
    for _ in range(10):
        detector._leer_fotograma()
    return avisos


def test_con_poca_confianza_no_cuenta(qtbot):
    assert con_confianza(qtbot, 0.5) == []


def test_con_confianza_suficiente_cuenta(qtbot):
    assert con_confianza(qtbot, 0.9) == ["Victory"]
