"""bugtracker: gestión de incidencias con SQLite.

La ventana principal y su lógica. El diseño de la ventana está en bugtracker.ui (Qt Designer).
Regla de separación: main.py nunca contiene SQL y bd.py nunca usa widgets de Qt.
"""
import sys
import sqlite3

from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem

import bd
from ui_bugtracker import Ui_VentanaPrincipal


class VentanaPrincipal(QMainWindow):
    """La ventana principal: la lista de incidencias."""

    def __init__(self):
        # Primero, el constructor de QMainWindow: crea la ventana de Qt
        super().__init__()
        # El diseño de Qt Designer: setupUi crea en self.ui cada control, con su objectName
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)

        # Las incidencias guardadas, al abrir
        self.cargar_incidencias()

    def cargar_incidencias(self):
        # Las filas las da bd.py; si la base de datos falla, se avisa y no se sigue
        try:
            incidencias = bd.obtener_incidencias()
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se han podido cargar las incidencias.")
            return

        # La tabla se vacía y se vuelve a llenar, una fila por incidencia y una celda por dato
        tabla = self.ui.tblIncidencias
        tabla.setRowCount(0)
        for incidencia in incidencias:
            fila = tabla.rowCount()
            tabla.insertRow(fila)
            tabla.setItem(fila, 0, QTableWidgetItem(str(incidencia["id"])))
            tabla.setItem(fila, 1, QTableWidgetItem(incidencia["titulo"]))
            tabla.setItem(fila, 2, QTableWidgetItem(incidencia["tipo"]))
            tabla.setItem(fila, 3, QTableWidgetItem(incidencia["prioridad"]))
            tabla.setItem(fila, 4, QTableWidgetItem(incidencia["estado"]))
        # El ID no se enseña, pero sigue en la tabla: identifica cada incidencia
        tabla.setColumnHidden(0, True)


if __name__ == "__main__":
    # La aplicación de Qt: solo una, y antes que cualquier ventana
    app = QApplication(sys.argv)
    # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
    try:
        bd.crear_bd()
    except sqlite3.Error:
        QMessageBox.critical(None, "Error", "No se ha podido preparar la base de datos.")
        sys.exit(1)

    ventana = VentanaPrincipal()
    ventana.show()
    # El bucle de eventos: espera clics y teclas hasta que se cierra la ventana
    sys.exit(app.exec())
