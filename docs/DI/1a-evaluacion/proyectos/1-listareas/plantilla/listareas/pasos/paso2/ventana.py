# La ventana principal de listareas
from PySide6.QtWidgets import (
    QHBoxLayout, QLineEdit, QListWidget, QMainWindow, QPushButton, QVBoxLayout, QWidget,
)


class VentanaListareas(QMainWindow):
    """La ventana principal: escribir una tarea y añadirla a la lista."""

    def __init__(self):
        # Primero, el constructor de QMainWindow: crea la ventana de Qt
        super().__init__()
        self.setWindowTitle("listareas")
        self.resize(480, 360)
        self.setMinimumSize(320, 240)

        # Los controles, en self para usarlos desde los otros métodos
        self.campo = QLineEdit()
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

    def anadir_tarea(self):
        # El texto escrito, sin espacios al principio ni al final
        texto = self.campo.text().strip()
        # Solo si queda algo escrito
        if texto:
            self.lista.addItem(texto)
            self.campo.clear()
