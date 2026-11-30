"""bugtracker: gestión de incidencias con SQLite.

La ventana principal y su lógica. El diseño de la ventana está en bugtracker.ui (Qt Designer).
Regla de separación: main.py nunca contiene SQL y bd.py nunca usa widgets de Qt.
"""
import sys
import sqlite3

from PySide6.QtCore import QLibraryInfo, QTranslator
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem

import bd
from dialogo import DialogoIncidencia
from ui_bugtracker import Ui_VentanaPrincipal


class VentanaPrincipal(QMainWindow):
    """La ventana principal: la lista de incidencias, con su menú y su barra de herramientas."""

    def __init__(self):
        # Primero, el constructor de QMainWindow: crea la ventana de Qt
        super().__init__()
        # El diseño de Qt Designer: setupUi crea en self.ui cada control y cada acción
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)

        # Las acciones: cada una se conecta una sola vez, y vale en el menú, en la barra y con su atajo
        self.ui.actionNueva.triggered.connect(self.nueva_incidencia)
        self.ui.actionEditar.triggered.connect(self.editar_incidencia)
        self.ui.actionEliminar.triggered.connect(self.eliminar_incidencia)
        self.ui.actionSalir.triggered.connect(self.close)
        # Doble clic en una fila: editarla, como con la acción
        self.ui.tblIncidencias.doubleClicked.connect(self.editar_incidencia)
        # Cada vez que cambia la selección, se activan o desactivan Editar y Eliminar
        self.ui.tblIncidencias.itemSelectionChanged.connect(self.actualizar_acciones)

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
        # Después de recargar no hay nada seleccionado
        self.actualizar_acciones()

    def id_seleccionado(self):
        """Devuelve el id de la incidencia seleccionada, o None si no hay ninguna."""
        seleccion = self.ui.tblIncidencias.selectedItems()
        if not seleccion:
            return None
        fila = seleccion[0].row()
        # El id se lee de la columna 0 de esa fila: nunca se usa el número de fila como id
        return int(self.ui.tblIncidencias.item(fila, 0).text())

    def actualizar_acciones(self):
        # Editar y Eliminar necesitan una incidencia seleccionada: sin ella, se desactivan
        # (en el menú, en la barra y en su atajo a la vez)
        hay_seleccion = self.id_seleccionado() is not None
        self.ui.actionEditar.setEnabled(hay_seleccion)
        self.ui.actionEliminar.setEnabled(hay_seleccion)

    def nueva_incidencia(self):
        # El diálogo, vacío. exec() lo abre y espera: verdadero si se acepta, falso si se cancela
        dialogo = DialogoIncidencia(self)
        if not dialogo.exec():
            return
        try:
            # El * reparte los cinco datos de datos() en los cinco parámetros de insertar_incidencia
            bd.insertar_incidencia(*dialogo.datos())
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido guardar la incidencia.")
            return
        self.cargar_incidencias()
        self.statusBar().showMessage("Incidencia añadida", 3000)

    def editar_incidencia(self):
        id_incidencia = self.id_seleccionado()
        if id_incidencia is None:
            return
        try:
            incidencia = bd.obtener_incidencia(id_incidencia)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido leer la incidencia.")
            return
        # El mismo diálogo, relleno con los datos de la incidencia
        dialogo = DialogoIncidencia(self, incidencia)
        if not dialogo.exec():
            return
        try:
            bd.actualizar_incidencia(id_incidencia, *dialogo.datos())
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido modificar la incidencia.")
            return
        self.cargar_incidencias()
        self.statusBar().showMessage("Incidencia modificada", 3000)

    def eliminar_incidencia(self):
        id_incidencia = self.id_seleccionado()
        try:
            incidencia = bd.obtener_incidencia(id_incidencia)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido leer la incidencia.")
            return
        # Antes de borrar, se pregunta, con el título de la incidencia. El botón por defecto es «No»
        respuesta = QMessageBox.question(
            self,
            "Eliminar incidencia",
            f"¿Eliminar la incidencia «{incidencia['titulo']}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if respuesta != QMessageBox.StandardButton.Yes:
            return
        try:
            bd.eliminar_incidencia(id_incidencia)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido eliminar la incidencia.")
            return
        self.cargar_incidencias()
        # Qué se ha eliminado, con su título: ya no está en la tabla para comprobarlo
        self.statusBar().showMessage(f"Incidencia «{incidencia['titulo']}» eliminada", 3000)


if __name__ == "__main__":
    # La aplicación de Qt: solo una, y antes que cualquier ventana
    app = QApplication(sys.argv)
    # Los textos de Qt en español: «Sí», «No», «Aceptar», «Cancelar»… en los diálogos
    traductor = QTranslator()
    traductor.load("qtbase_es", QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath))
    app.installTranslator(traductor)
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
