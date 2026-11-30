# listareas: el punto de entrada. Se ejecuta con «python main.py»
import sys

from PySide6.QtWidgets import QApplication

import bd
from ventana import VentanaListareas


def main():
    # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
    bd.crear_bd()
    # La aplicación de Qt: solo una, y antes que cualquier ventana
    app = QApplication(sys.argv)
    ventana = VentanaListareas()
    ventana.show()
    # El bucle de eventos: espera clics y teclas hasta que se cierra la ventana
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
