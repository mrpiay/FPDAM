# La ventana principal de listareas
from PySide6.QtWidgets import QMainWindow


class VentanaListareas(QMainWindow):
    """La ventana principal. De momento, vacía: es el «hola» de Qt."""

    def __init__(self):
        # Primero, el constructor de QMainWindow: crea la ventana de Qt
        super().__init__()
        # El «hola» de Qt: el programa más pequeño posible, para comprobar que todo funciona
        self.setWindowTitle("hola-qt")
        self.resize(480, 360)
