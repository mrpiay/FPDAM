# La ventana principal de listareas
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout, QLineEdit, QListWidget, QListWidgetItem, QMainWindow, QMessageBox,
    QPushButton, QVBoxLayout, QWidget,
)

import bd


class VentanaListareas(QMainWindow):
    """La ventana principal: añadir, guardar y eliminar tareas."""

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
        self.boton_eliminar = QPushButton("Eliminar")

        # La distribución: el campo y el botón en una fila; debajo, la lista
        fila = QHBoxLayout()
        fila.addWidget(self.campo)
        fila.addWidget(self.boton_anadir)
        # Debajo de la lista, los botones de la tarea seleccionada, a la derecha
        botones = QHBoxLayout()
        botones.addStretch()
        botones.addWidget(self.boton_eliminar)
        capa = QVBoxLayout()
        capa.addLayout(fila)
        capa.addWidget(self.lista)
        capa.addLayout(botones)
        # Una QMainWindow no admite un layout: se pone en un widget, que pasa a ser el central
        central = QWidget()
        central.setLayout(capa)
        self.setCentralWidget(central)

        # Las señales: el botón y la tecla Intro en el campo llaman al mismo método
        self.boton_anadir.clicked.connect(self.anadir_tarea)
        self.campo.returnPressed.connect(self.anadir_tarea)
        self.boton_eliminar.clicked.connect(self.eliminar_tarea)
        # Cada vez que cambia la selección, se activan o desactivan los botones
        self.lista.itemSelectionChanged.connect(self.actualizar_botones)

        # Las tareas guardadas, al abrir
        self.cargar_tareas()

    def cargar_tareas(self):
        # Vacía la lista y la vuelve a llenar con lo que hay en la base de datos
        self.lista.clear()
        # Cada tarea llega como una tupla (id, texto), que se reparte en dos variables
        for id_tarea, texto in bd.obtener_tareas():
            # Una fila con el texto que se ve (DisplayRole)...
            elemento = QListWidgetItem(texto)
            # ...y el id guardado en un rol que no se ve (UserRole)
            elemento.setData(Qt.ItemDataRole.UserRole, id_tarea)
            self.lista.addItem(elemento)
        # El número de tareas, en el título
        self.setWindowTitle(f"listareas ({self.lista.count()})")
        # Después de cargar no hay ninguna tarea seleccionada
        self.actualizar_botones()

    def actualizar_botones(self):
        # selectedItems() devuelve las filas seleccionadas: una lista vacía si no hay ninguna
        hay_seleccion = len(self.lista.selectedItems()) > 0
        self.boton_eliminar.setEnabled(hay_seleccion)

    def anadir_tarea(self):
        # El texto escrito, sin espacios al principio ni al final
        texto = self.campo.text().strip()
        # Solo si queda algo escrito
        if texto:
            bd.insertar_tarea(texto)
            # La lista se vuelve a cargar: la fila nueva llega con el id que le ha dado SQLite
            self.cargar_tareas()
            self.campo.clear()

    def eliminar_tarea(self):
        # La fila seleccionada (siempre hay una: si no, el botón estaría desactivado)
        elemento = self.lista.selectedItems()[0]
        # Antes de borrar, se pregunta. El botón por defecto es «No»
        respuesta = QMessageBox.question(
            self,
            "Eliminar tarea",
            "¿Eliminar la tarea seleccionada?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if respuesta == QMessageBox.StandardButton.Yes:
            bd.eliminar_tarea(elemento.data(Qt.ItemDataRole.UserRole))
            self.cargar_tareas()
