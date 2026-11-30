# El aspecto de listareas: la hoja de estilo, en el lenguaje QSS de Qt.
# Cada regla dice a qué controles se aplica (el selector) y, entre llaves, qué propiedades cambia.
# Todos los colores de texto tienen un contraste de al menos 4,5:1 con su fondo (nivel AA).
ESTILO = """
QMainWindow {
    background-color: #f5f5f5;
}
QLabel {
    color: #1a1a1a;
}
QLineEdit, QListWidget {
    background-color: #ffffff;
    color: #1a1a1a;
    border: 1px solid #767676;
    padding: 4px;
}
QLineEdit {
    placeholder-text-color: #595959;
}
QLineEdit:focus, QListWidget:focus {
    border: 2px solid #1f5fbf;
}
QListWidget::item:selected {
    background-color: #1f5fbf;
    color: #ffffff;
}
QPushButton {
    background-color: #1f5fbf;
    color: #ffffff;
    border: 2px solid #1f5fbf;
    padding: 6px 12px;
}
QPushButton:hover {
    background-color: #174a94;
    border-color: #174a94;
}
#boton_eliminar {
    background-color: #b3261e;
    border-color: #b3261e;
}
QPushButton:focus, #boton_eliminar:focus {
    border-color: #1a1a1a;
}
QPushButton:disabled, #boton_eliminar:disabled {
    background-color: #ebebeb;
    color: #595959;
    border: 2px dashed #595959;
}
"""
