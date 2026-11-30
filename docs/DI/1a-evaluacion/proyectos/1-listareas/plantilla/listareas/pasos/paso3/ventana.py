# La ventana principal de listareas
from PySide6.QtWidgets import (
    QHBoxLayout, QLineEdit, QListWidget, QMainWindow, QPushButton, QVBoxLayout, QWidget,
)

import bd


class VentanaListareas(QMainWindow):
    """La ventana principal: escribir una tarea, añadirla y guardarla."""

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

        # La distribución: el campo y el botón en una fila; debajo, la lista
        fila = QHBoxLayout()
        fila.addWidget(self.campo)
        fila.addWidget(self.boton_anadir)
        capa = QVBoxLayout()
        capa.addLayout(fila)
        capa.addWidget(self.lista)
        # Una QMainWindow no admite un layout: se pone en un widget, que pasa a ser el central
        central = QWidget()
        central.setLayout(capa)
        self.setCentralWidget(central)

        # Las señales: el botón y la tecla Intro en el campo llaman al mismo método
        self.boton_anadir.clicked.connect(self.anadir_tarea)
        self.campo.returnPressed.connect(self.anadir_tarea)

        # Las tareas guardadas, al abrir
        self.cargar_tareas()

    def cargar_tareas(self):
        # Vacía la lista y la vuelve a llenar con lo que hay en la base de datos
        self.lista.clear()
        for fila in bd.obtener_tareas():
            # Cada fila es una tupla con una sola columna, el texto: ('Repasar SQL',)
            self.lista.addItem(fila[0])

    def anadir_tarea(self):
        # El texto escrito, sin espacios al principio ni al final
        texto = self.campo.text().strip()
        # Solo si queda algo escrito
        if texto:
            bd.insertar_tarea(texto)
            # La lista se vuelve a cargar: muestra siempre lo que hay guardado
            self.cargar_tareas()
            self.campo.clear()
