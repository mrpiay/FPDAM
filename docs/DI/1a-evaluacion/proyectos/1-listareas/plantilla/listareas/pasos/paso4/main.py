# listareas: el punto de entrada. Se ejecuta con «python main.py»
import sys

from PySide6.QtCore import QLibraryInfo, QTranslator
from PySide6.QtWidgets import QApplication

import bd
from ventana import VentanaListareas


def main():
    # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
    bd.crear_bd()
    # La aplicación de Qt: solo una, y antes que cualquier ventana
    app = QApplication(sys.argv)
    # Los textos de Qt en español: «Sí», «No», «Cancelar»… en los diálogos
    traductor = QTranslator()
    traductor.load("qtbase_es", QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath))
    app.installTranslator(traductor)
    ventana = VentanaListareas()
    ventana.show()
    # El bucle de eventos: espera clics y teclas hasta que se cierra la ventana
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
