"""bugtracker: gestión de incidencias con SQLite.

La ventana principal y su lógica. El diseño de la ventana está en bugtracker.ui (Qt Designer).
Regla de separación: main.py nunca contiene SQL y bd.py nunca usa widgets de Qt.
"""
import sys
import sqlite3

from PySide6.QtCore import QLibraryInfo, QSettings, QSortFilterProxyModel, Qt, QTranslator
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QApplication, QHeaderView, QMainWindow, QMessageBox

import bd
from dialogo import DialogoIncidencia
from ui_bugtracker import Ui_VentanaPrincipal

# Los campos de cada incidencia que se ven en la tabla, en el orden de sus columnas
CAMPOS = ("id", "titulo", "tipo", "prioridad", "estado")


class VentanaPrincipal(QMainWindow):
    """La ventana principal: la lista de incidencias, con su menú y su barra de herramientas."""

    def __init__(self):
        # Primero, el constructor de QMainWindow: crea la ventana de Qt
        super().__init__()
        # El diseño de Qt Designer: setupUi crea en self.ui cada control y cada acción
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)

        # El modelo, el proxy y la vista: antes de conectar nada que los use
        self.configurar_tabla()
        # El Buscador, encima de la tabla, conectado al filtro del proxy
        self.configurar_buscador()

        # Las acciones: cada una se conecta una sola vez, y vale en el menú, en la barra y con su atajo
        self.ui.actionNueva.triggered.connect(self.nueva_incidencia)
        self.ui.actionEditar.triggered.connect(self.editar_incidencia)
        self.ui.actionEliminar.triggered.connect(self.eliminar_incidencia)
        self.ui.actionSalir.triggered.connect(self.close)
        # Doble clic en una fila: editarla, como con la acción
        self.ui.tblIncidencias.doubleClicked.connect(self.editar_incidencia)
        # La selección de un QTableView está en su modelo de selección, que existe después de setModel
        self.ui.tblIncidencias.selectionModel().selectionChanged.connect(self.actualizar_acciones)

        # Las incidencias guardadas, al abrir
        self.cargar_incidencias()
        # Lo que se guardó al cerrar, lo último: con los datos cargados y todo conectado,
        # el filtro restaurado se aplica a la tabla y la barra de estado cuenta bien
        self.restaurar_estado()

    def configurar_tabla(self):
        # El modelo guarda los datos: una fila por incidencia y una columna por campo
        self.modelo = QStandardItemModel(0, len(CAMPOS), self)
        self.modelo.setHorizontalHeaderLabels(["ID", "Título", "Tipo", "Prioridad", "Estado"])
        # El proxy se pone entre el modelo y la vista: filtra y ordena sin tocar los datos
        self.proxy = QSortFilterProxyModel(self)
        self.proxy.setSourceModel(self.modelo)
        # Sin distinguir mayúsculas («error» encuentra «Error») y solo en la columna 1, la del título
        self.proxy.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.proxy.setFilterKeyColumn(1)
        # La vista no mira el modelo, sino el proxy
        tabla = self.ui.tblIncidencias
        tabla.setModel(self.proxy)
        # El ID no se enseña, pero sigue en el modelo. Va después de setModel: antes no hay columnas
        tabla.setColumnHidden(0, True)
        # El título ocupa el espacio que sobra
        tabla.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        # Un clic en una cabecera ordena por esa columna; al abrir, por ID: en el orden en que se crearon
        tabla.setSortingEnabled(True)
        tabla.sortByColumn(0, Qt.SortOrder.AscendingOrder)

    def cargar_incidencias(self):
        # Las filas las da bd.py; si la base de datos falla, se avisa y no se sigue
        try:
            incidencias = bd.obtener_incidencias()
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se han podido cargar las incidencias.")
            return

        # El modelo se vacía y se vuelve a llenar; la tabla lo muestra sola, a través del proxy
        self.modelo.removeRows(0, self.modelo.rowCount())
        for incidencia in incidencias:
            fila = []
            for campo in CAMPOS:
                celda = QStandardItem()
                # El dato tal cual: el id es un número y se ordena como número (el 2 antes que el 10)
                celda.setData(incidencia[campo], Qt.ItemDataRole.DisplayRole)
                fila.append(celda)
            self.modelo.appendRow(fila)
        # Después de recargar no hay nada seleccionado
        self.actualizar_acciones()

    def id_seleccionado(self):
        """Devuelve el id de la incidencia seleccionada, o None si no hay ninguna."""
        filas = self.ui.tblIncidencias.selectionModel().selectedRows()
        if not filas:
            return None
        # La fila seleccionada es una fila del proxy (filtrada y ordenada):
        # mapToSource la traduce a la fila del modelo, que es donde están los datos
        fila = self.proxy.mapToSource(filas[0]).row()
        # El id, de la columna 0 de esa fila del modelo
        return self.modelo.item(fila, 0).data(Qt.ItemDataRole.DisplayRole)

    def actualizar_acciones(self):
        # Editar y Eliminar necesitan una incidencia seleccionada: sin ella, se desactivan
        # (en el menú, en la barra y en su atajo a la vez)
        hay_seleccion = self.id_seleccionado() is not None
        self.ui.actionEditar.setEnabled(hay_seleccion)
        self.ui.actionEliminar.setEnabled(hay_seleccion)

    def configurar_buscador(self):
        # El Buscador ya lo crea setupUi: está en bugtracker.ui, promocionado (Promote to)
        self.buscador = self.ui.buscador
        # La ventana solo usa la señal del Buscador, no lo que tiene dentro: cada vez que
        # cambia el texto, el proxy filtra y la barra de estado dice cuántas quedan
        self.buscador.busquedaCambiada.connect(self.proxy.setFilterFixedString)
        self.buscador.busquedaCambiada.connect(self.mostrar_resultados)

    def mostrar_resultados(self, texto):
        # Cuántas filas deja ver el proxy con el texto buscado (sin texto, ningún mensaje)
        if texto:
            self.statusBar().showMessage(f"Incidencias con «{texto}»: {self.proxy.rowCount()}")
        else:
            self.statusBar().clearMessage()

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


    def restaurar_estado(self):
        # Los ajustes de esta aplicación, con el nombre de la organización y el de la aplicación.
        # En Windows se guardan en el registro: HKEY_CURRENT_USER\Software\DAM2\bugtracker
        ajustes = QSettings("DAM2", "bugtracker")
        # El tamaño y la posición de la ventana. La primera vez no hay nada guardado: None
        geometria = ajustes.value("ventana/geometria")
        if geometria is not None:
            self.restoreGeometry(geometria)
        # La cabecera de la tabla: por qué columna se ordenaba y el ancho de cada una
        cabecera = ajustes.value("tabla/cabecera")
        if cabecera is not None:
            self.ui.tblIncidencias.horizontalHeader().restoreState(cabecera)
        # El último texto buscado ("" si no hay): el Buscador emite su señal y la tabla se filtra
        self.buscador.texto = ajustes.value("buscador/texto", "")

    def closeEvent(self, evento):
        # Qt llama a closeEvent al cerrar la ventana (con la X, con Ctrl+Q…): se guarda el estado
        ajustes = QSettings("DAM2", "bugtracker")
        ajustes.setValue("ventana/geometria", self.saveGeometry())
        ajustes.setValue("tabla/cabecera", self.ui.tblIncidencias.horizontalHeader().saveState())
        ajustes.setValue("buscador/texto", self.buscador.texto)
        # Y después, lo que hace QMainWindow al cerrarse
        super().closeEvent(evento)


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
