"""Pruebas de integración: la ventana, el modelo y el almacén, juntos y con una base de
datos temporal; y los gestos, emitiendo la señal del detector como si llegara de la cámara.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
import pytest
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QApplication, QSpinBox

import almacen
from modelo import Pesos, Valora, resumir
from ventana_gestos import VentanaConGestos


@pytest.fixture
def ventana(qtbot, tmp_path, monkeypatch):
    # Una base de datos nueva en una carpeta temporal: valora.db no se toca
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    almacen.crear_bd()
    v = VentanaConGestos()
    qtbot.addWidget(v)
    return v


def valorar(qtbot, ventana, docente, materiales, clases):
    """Una valoración entera, con el teclado: las tres notas y «Guardar valoración»."""
    qtbot.keyClick(ventana.ui.selDocente, Qt.Key_0 + docente)
    qtbot.keyClick(ventana.ui.selMateriales, Qt.Key_0 + materiales)
    qtbot.keyClick(ventana.ui.selClases, Qt.Key_0 + clases)
    qtbot.mouseClick(ventana.ui.btnGuardar, Qt.LeftButton)


def test_lo_que_se_guarda_en_la_ventana_llega_a_la_base_de_datos(ventana, qtbot):
    valorar(qtbot, ventana, 4, 3, 5)
    assert almacen.leer_valoras() == [Valora(4, 3, 5)]


def test_el_resumen_de_la_ventana_es_el_del_modelo(ventana, qtbot):
    valorar(qtbot, ventana, 4, 3, 5)
    valorar(qtbot, ventana, 2, 3, 3)
    # Lo que calcula el modelo con lo que hay en la base de datos...
    esperado = resumir(almacen.leer_valoras(), almacen.leer_pesos())
    # ...es lo que se ve en la ventana
    assert ventana.ui.lblTotal.text() == esperado.total == "2 valoraciones"
    assert ventana.ui.lblMediaClases.text() == f"Clases: {esperado.medias['clases']}" == "Clases: 4.0"
    assert ventana.ui.lblGlobal.text() == f"Nota global: {esperado.nota_global}" == "Nota global: 3.3"


def test_los_pesos_del_dialogo_se_guardan_y_cambian_la_nota_global(ventana, qtbot):
    valorar(qtbot, ventana, 4, 3, 5)
    valorar(qtbot, ventana, 2, 3, 3)

    def rellenar_y_aceptar():
        # Se ejecuta con el diálogo ya abierto: exec() espera a que se cierre
        dialogo = QApplication.activeModalWidget()
        for campo, peso in zip(dialogo.findChildren(QSpinBox), (60, 20, 20)):
            campo.setValue(peso)
        dialogo.accept()

    QTimer.singleShot(0, rellenar_y_aceptar)
    qtbot.mouseClick(ventana.ui.btnPesos, Qt.LeftButton)
    assert almacen.leer_pesos() == Pesos(60, 20, 20)
    assert ventana.ui.lblGlobal.text() == "Nota global: 3.2"    # (3.0 · 60 + 3.0 · 20 + 4.0 · 20) / 100


def test_lo_guardado_sigue_al_volver_a_abrir(ventana, qtbot):
    valorar(qtbot, ventana, 5, 4, 3)
    ventana.close()
    otra = VentanaConGestos()                            # la misma base de datos temporal
    qtbot.addWidget(otra)
    assert otra.ui.lblTotal.text() == "1 valoración"
    assert otra.ui.lblGlobal.text() == "Nota global: 4.1"   # (5 · 40 + 4 · 30 + 3 · 30) / 100


def test_un_gesto_de_la_camara_cambia_la_nota_y_guarda(ventana):
    ventana.ui.selMateriales.nota = 3
    ventana.ui.selClases.nota = 3
    # El detector avisa como lo haría con la cámara: emite su señal con el nombre del gesto
    ventana.detector.gestoDetectado.emit("Thumb_Up")
    assert ventana.ui.selDocente.nota == 1
    assert ventana.ui.btnGuardar.isEnabled()             # notaCambiada → actualizar_guardar
    assert ventana.ui.statusbar.currentMessage() == "Pulgar arriba: Docente, 1 de 5"
    ventana.detector.gestoDetectado.emit("Open_Palm")
    assert almacen.leer_valoras() == [Valora(1, 3, 3)]


def test_una_valoracion_entera_solo_con_gestos(ventana):
    # Sin ratón ni teclado: cada nota con pulgares, victoria para cambiar de categoría y palma
    # para guardar. Aquí se emite la señal seguida; con la cámara, habría que bajar la mano
    gestos_hechos = (["Thumb_Up"] * 4 + ["Victory"] + ["Thumb_Up"] * 3 + ["Victory"]
                     + ["Thumb_Up"] * 5 + ["Open_Palm"])
    for gesto in gestos_hechos:
        ventana.detector.gestoDetectado.emit(gesto)
    assert almacen.leer_valoras() == [Valora(4, 3, 5)]
    assert ventana.ui.lblTotal.text() == "1 valoración"
