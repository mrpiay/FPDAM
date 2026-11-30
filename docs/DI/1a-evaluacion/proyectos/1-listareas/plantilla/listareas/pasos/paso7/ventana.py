# La ventana principal de listareas
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QHBoxLayout, QInputDialog, QLabel, QLineEdit, QListWidget, QListWidgetItem, QMainWindow,
    QMessageBox, QPushButton, QVBoxLayout, QWidget,
)

import bd
import estilos


class VentanaListareas(QMainWindow):
    """La ventana principal: añadir, editar, marcar y eliminar tareas, también con el teclado."""

    def __init__(self):
        # Primero, el constructor de QMainWindow: crea la ventana de Qt
        super().__init__()
        self.setWindowTitle("listareas")
        self.resize(480, 360)
        self.setMinimumSize(320, 240)

        # Los controles, en self para usarlos desde los otros métodos
        self.campo = QLineEdit()
        self.campo.setMaxLength(100)
        self.boton_anadir = QPushButton("Añadir")
        self.lista = QListWidget()
        self.boton_editar = QPushButton("Editar…")
        self.boton_eliminar = QPushButton("Eliminar")

        # Las etiquetas: la & marca el atajo (Alt+N, Alt+T) y setBuddy, a qué control lleva
        etiqueta_campo = QLabel("&Nueva tarea:")
        etiqueta_campo.setBuddy(self.campo)
        etiqueta_lista = QLabel("&Tareas:")
        etiqueta_lista.setBuddy(self.lista)

        # Las ayudas: un texto de ejemplo, los nombres para el lector de pantalla y los tooltips
        self.campo.setPlaceholderText("Escribe una tarea y pulsa Intro")
        self.campo.setAccessibleName("Nueva tarea")
        self.lista.setAccessibleName("Lista de tareas")
        self.boton_anadir.setAccessibleName("Añadir tarea")
        self.boton_editar.setAccessibleName("Editar tarea")
        self.boton_eliminar.setAccessibleName("Eliminar tarea")
        self.boton_anadir.setToolTip("Añade la tarea escrita (Intro)")
        self.boton_editar.setToolTip("Cambia el texto de la tarea seleccionada (F2)")
        self.boton_eliminar.setToolTip("Elimina la tarea seleccionada (Supr)")
        self.lista.setToolTip("Espacio marca o desmarca la tarea seleccionada")

        # La distribución: la etiqueta, el campo y el botón en una fila; debajo, la lista
        fila = QHBoxLayout()
        fila.addWidget(etiqueta_campo)
        fila.addWidget(self.campo)
        fila.addWidget(self.boton_anadir)
        # Debajo de la lista, los botones de la tarea seleccionada, a la derecha
        botones = QHBoxLayout()
        botones.addStretch()
        botones.addWidget(self.boton_editar)
        botones.addWidget(self.boton_eliminar)
        capa = QVBoxLayout()
        capa.addLayout(fila)
        capa.addWidget(etiqueta_lista)
        capa.addWidget(self.lista)
        capa.addLayout(botones)
        # Una QMainWindow no admite un layout: se pone en un widget, que pasa a ser el central
        central = QWidget()
        central.setLayout(capa)
        self.setCentralWidget(central)

        # El aspecto: la hoja de estilo de estilos.py vale para la ventana y todo lo que contiene.
        # El botón Eliminar lleva un nombre de objeto para que la hoja le dé su propio color
        self.boton_eliminar.setObjectName("boton_eliminar")
        self.setStyleSheet(estilos.ESTILO)

        # Las acciones: cada orden, con su texto y su atajo, en el menú
        self.accion_salir = QAction("&Salir", self)
        self.accion_salir.setShortcut("Ctrl+Q")
        self.accion_editar = QAction("&Editar tarea…", self)
        self.accion_editar.setShortcut("F2")
        self.accion_eliminar = QAction("E&liminar tarea", self)
        self.accion_eliminar.setShortcut("Del")
        menu_archivo = self.menuBar().addMenu("&Archivo")
        menu_archivo.addAction(self.accion_salir)
        menu_editar = self.menuBar().addMenu("&Editar")
        menu_editar.addAction(self.accion_editar)
        menu_editar.addAction(self.accion_eliminar)

        # Las señales: cada orden llama a un solo método, la pida quien la pida
        self.boton_anadir.clicked.connect(self.anadir_tarea)
        self.campo.returnPressed.connect(self.anadir_tarea)
        self.boton_editar.clicked.connect(self.editar_tarea)
        self.accion_editar.triggered.connect(self.editar_tarea)
        self.lista.itemDoubleClicked.connect(self.editar_tarea)
        self.boton_eliminar.clicked.connect(self.eliminar_tarea)
        self.accion_eliminar.triggered.connect(self.eliminar_tarea)
        self.accion_salir.triggered.connect(self.close)
        # Cada vez que cambia la selección, se activan o desactivan los botones y las acciones
        self.lista.itemSelectionChanged.connect(self.actualizar_botones)
        # Cada vez que cambia una fila (por ejemplo, al marcar su casilla)
        self.lista.itemChanged.connect(self.marcar_tarea)

        # Las tareas guardadas, al abrir
        self.cargar_tareas()

    def cargar_tareas(self):
        # Vacía la lista y la vuelve a llenar con lo que hay en la base de datos
        self.lista.clear()
        # Cada tarea llega como una tupla (id, texto, hecha), que se reparte en tres variables
        for id_tarea, texto, hecha in bd.obtener_tareas():
            # Una fila con el texto que se ve (DisplayRole)...
            elemento = QListWidgetItem(texto)
            # ...y el id guardado en un rol que no se ve (UserRole)
            elemento.setData(Qt.ItemDataRole.UserRole, id_tarea)
            # La fila se puede marcar, y su casilla empieza como está en la base de datos
            elemento.setFlags(elemento.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            if hecha:
                elemento.setCheckState(Qt.CheckState.Checked)
            else:
                elemento.setCheckState(Qt.CheckState.Unchecked)
            # Se añade a la lista ya preparada: así, prepararla no emite itemChanged
            self.lista.addItem(elemento)
        # El número de tareas, en el título
        self.setWindowTitle(f"listareas ({self.lista.count()})")
        # Después de cargar no hay ninguna tarea seleccionada
        self.actualizar_botones()

    def actualizar_botones(self):
        # selectedItems() devuelve las filas seleccionadas: una lista vacía si no hay ninguna
        hay_seleccion = len(self.lista.selectedItems()) > 0
        self.boton_editar.setEnabled(hay_seleccion)
        self.boton_eliminar.setEnabled(hay_seleccion)
        self.accion_editar.setEnabled(hay_seleccion)
        self.accion_eliminar.setEnabled(hay_seleccion)

    def anadir_tarea(self):
        # El texto escrito, sin espacios al principio ni al final
        texto = self.campo.text().strip()
        # Solo si queda algo escrito
        if texto:
            bd.insertar_tarea(texto)
            # La lista se vuelve a cargar: la fila nueva llega con el id que le ha dado SQLite
            self.cargar_tareas()
            self.campo.clear()
            # Un mensaje en la barra de estado, durante 3 segundos (3000 milisegundos)
            self.statusBar().showMessage("Tarea añadida", 3000)

    def editar_tarea(self):
        # La fila seleccionada (siempre hay una: si no, el botón estaría desactivado)
        elemento = self.lista.selectedItems()[0]
        # Un diálogo que pide un texto, con el actual ya escrito. Devuelve el texto y si se aceptó
        texto, aceptado = QInputDialog.getText(
            self, "Editar tarea", "Tarea:", QLineEdit.EchoMode.Normal, elemento.text()
        )
        texto = texto.strip()
        # Solo si se pulsa «Aceptar» y queda algo escrito
        if aceptado and texto:
            bd.editar_tarea(elemento.data(Qt.ItemDataRole.UserRole), texto)
            self.cargar_tareas()
            self.statusBar().showMessage("Tarea modificada", 3000)

    def marcar_tarea(self, elemento):
        # itemChanged pasa la fila que ha cambiado: se guarda si su casilla está marcada
        hecha = elemento.checkState() == Qt.CheckState.Checked
        bd.marcar_tarea(elemento.data(Qt.ItemDataRole.UserRole), hecha)
        if hecha:
            self.statusBar().showMessage("Tarea marcada como hecha", 3000)
        else:
            self.statusBar().showMessage("Tarea marcada como pendiente", 3000)

    def eliminar_tarea(self):
        # La fila seleccionada (siempre hay una: si no, el botón estaría desactivado)
        elemento = self.lista.selectedItems()[0]
        # Antes de borrar, se pregunta, con el texto de la tarea. El botón por defecto es «No»
        respuesta = QMessageBox.question(
            self,
            "Eliminar tarea",
            f"¿Eliminar la tarea «{elemento.text()}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if respuesta == QMessageBox.StandardButton.Yes:
            bd.eliminar_tarea(elemento.data(Qt.ItemDataRole.UserRole))
            self.cargar_tareas()
            self.statusBar().showMessage("Tarea eliminada", 3000)
