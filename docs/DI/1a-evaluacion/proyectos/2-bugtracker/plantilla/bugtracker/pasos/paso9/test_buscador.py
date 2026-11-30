"""Las pruebas del componente Buscador, con pytest y pytest-qt.

Se ejecutan desde la carpeta del proyecto, con el entorno activado: python -m pytest -v
"""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QLineEdit, QPushButton

from buscador import Buscador


def crear(qtbot):
    # Cada prueba, con un Buscador nuevo. qtbot lo cierra al terminar la prueba
    buscador = Buscador()
    qtbot.addWidget(buscador)
    return buscador


def test_valor_por_defecto(qtbot):
    buscador = crear(qtbot)
    assert buscador.texto == ""


def test_escribir_cambia_la_propiedad(qtbot):
    buscador = crear(qtbot)
    caja = buscador.findChild(QLineEdit)
    # Escribe «Error» tecla a tecla, como una persona
    qtbot.keyClicks(caja, "Error")
    assert buscador.texto == "Error"


def test_cambiar_la_propiedad_emite_la_senal(qtbot):
    buscador = crear(qtbot)
    # Espera, como mucho un segundo, a que se emita la señal dentro del bloque with
    with qtbot.waitSignal(buscador.busquedaCambiada, timeout=1000) as espera:
        buscador.texto = "Pendiente"
    # La señal lleva el texto nuevo
    assert espera.args == ["Pendiente"]


def test_limpiar_borra_el_texto_y_avisa(qtbot):
    buscador = crear(qtbot)
    buscador.show()
    buscador.texto = "Crítica"
    boton = buscador.findChild(QPushButton)
    with qtbot.waitSignal(buscador.busquedaCambiada, timeout=1000) as espera:
        qtbot.mouseClick(boton, Qt.MouseButton.LeftButton)
    assert buscador.texto == ""
    assert espera.args == [""]


def test_el_mismo_texto_no_vuelve_a_avisar(qtbot):
    # Valor límite: si el texto no cambia, no hay señal (la tabla no se filtra dos veces)
    buscador = crear(qtbot)
    buscador.texto = "Alta"
    with qtbot.assertNotEmitted(buscador.busquedaCambiada):
        buscador.texto = "Alta"


def test_los_espacios_se_conservan(qtbot):
    # Valor límite: el Buscador no recorta el texto; decide quien lo usa
    buscador = crear(qtbot)
    buscador.texto = "  Media  "
    assert buscador.texto == "  Media  "


def test_un_texto_muy_largo_se_conserva_entero(qtbot):
    # Valor límite: 1000 caracteres
    buscador = crear(qtbot)
    buscador.texto = "a" * 1000
    assert len(buscador.texto) == 1000


def test_la_etiqueta_lleva_a_la_caja(qtbot):
    # Accesibilidad: la etiqueta tiene su atajo (Alt+B) y su buddy es la caja
    buscador = crear(qtbot)
    etiqueta = buscador.findChild(QLabel)
    assert etiqueta.text() == "&Buscar:"
    assert etiqueta.buddy() is buscador.findChild(QLineEdit)


def test_limpiar_solo_se_activa_con_texto(qtbot):
    # Valor límite: con la caja vacía no hay nada que limpiar
    buscador = crear(qtbot)
    boton = buscador.findChild(QPushButton)
    assert not boton.isEnabled()
    buscador.texto = "x"
    assert boton.isEnabled()
    buscador.texto = ""
    assert not boton.isEnabled()
