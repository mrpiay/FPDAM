"""Pruebas del diálogo de pesos con pytest-qt: «Aceptar», solo si los pesos suman 100.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
from PySide6.QtWidgets import QDialogButtonBox, QLabel, QSpinBox

from dialogo_pesos import DialogoPesos
from modelo import Pesos


def crear(qtbot, pesos):
    dialogo = DialogoPesos(pesos)
    qtbot.addWidget(dialogo)
    return dialogo


def aceptar(dialogo):
    """El botón «Aceptar» del diálogo."""
    return dialogo.findChild(QDialogButtonBox).button(QDialogButtonBox.Ok)


def textos(dialogo):
    """Los textos de todas las etiquetas del diálogo, también la del aviso."""
    return [etiqueta.text() for etiqueta in dialogo.findChildren(QLabel)]


def test_empieza_con_los_pesos_que_recibe(qtbot):
    dialogo = crear(qtbot, Pesos(50, 25, 25))
    assert dialogo.pesos() == Pesos(50, 25, 25)
    assert aceptar(dialogo).isEnabled()


def test_si_no_suman_100_no_se_puede_aceptar(qtbot):
    dialogo = crear(qtbot, Pesos())
    docente, materiales, clases = dialogo.findChildren(QSpinBox)
    clases.setValue(20)
    assert not aceptar(dialogo).isEnabled()
    assert "Faltan 10 puntos para llegar a 100 %" in textos(dialogo)


def test_al_volver_a_100_se_puede_aceptar(qtbot):
    dialogo = crear(qtbot, Pesos())
    docente, materiales, clases = dialogo.findChildren(QSpinBox)
    docente.setValue(50)
    assert "Sobran 10 puntos: la suma pasa de 100 %" in textos(dialogo)
    clases.setValue(20)
    assert aceptar(dialogo).isEnabled()
    assert dialogo.pesos() == Pesos(50, 30, 20)
