"""Pruebas del componente SelectorNota con pytest-qt.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QToolButton

from selector_nota import SelectorNota


def test_empieza_sin_nota(qtbot):
    selector = SelectorNota()
    qtbot.addWidget(selector)
    assert selector.nota == 0


def test_clic_en_la_cuarta_estrella(qtbot):
    selector = SelectorNota()
    qtbot.addWidget(selector)
    estrellas = selector.findChildren(QToolButton)
    assert len(estrellas) == 5
    with qtbot.waitSignal(selector.notaCambiada, timeout=1000) as espera:
        qtbot.mouseClick(estrellas[3], Qt.LeftButton)   # la cuarta (se cuenta desde 0)
    assert espera.args == [4]
    assert selector.nota == 4


def test_teclado(qtbot):
    selector = SelectorNota()
    qtbot.addWidget(selector)
    qtbot.keyClick(selector, Qt.Key_3)
    assert selector.nota == 3
    qtbot.keyClick(selector, Qt.Key_Right)
    assert selector.nota == 4
    qtbot.keyClick(selector, Qt.Key_Left)
    qtbot.keyClick(selector, Qt.Key_Left)
    assert selector.nota == 2


def test_limpiar(qtbot):
    selector = SelectorNota()
    qtbot.addWidget(selector)
    selector.nota = 5
    selector.limpiar()
    assert selector.nota == 0


def test_lo_que_lee_el_lector_de_pantalla(qtbot):
    selector = SelectorNota()
    qtbot.addWidget(selector)
    assert selector.accessibleDescription() == "Sin nota"
    selector.nota = 3
    assert selector.accessibleDescription() == "3 de 5"


def test_en_el_limite_no_pasa_de_5_ni_avisa(qtbot):
    # Valor límite: con 5 estrellas, la flecha derecha no cambia nada y no avisa
    selector = SelectorNota()
    qtbot.addWidget(selector)
    selector.nota = 5
    with qtbot.assertNotEmitted(selector.notaCambiada):
        qtbot.keyClick(selector, Qt.Key_Right)
    assert selector.nota == 5


def test_inicio_y_fin(qtbot):
    # Inicio y Fin llevan a los extremos, como en cualquier control deslizante
    selector = SelectorNota()
    qtbot.addWidget(selector)
    qtbot.keyClick(selector, Qt.Key_End)
    assert selector.nota == 5
    qtbot.keyClick(selector, Qt.Key_Home)
    assert selector.nota == 1
