"""El diálogo de una incidencia: el mismo para crearla y para editarla.

El diseño está en dialogo.ui (Qt Designer); aquí está lo que hace: rellenarse y validar.
"""
from PySide6.QtWidgets import QDialog, QMessageBox

from ui_dialogo import Ui_DialogoIncidencia


class DialogoIncidencia(QDialog):
    """Pide los datos de una incidencia.

    Sin «incidencia», sirve para crear una: sale vacío y se titula «Nueva incidencia».
    Con una incidencia de bd.obtener_incidencia(), sirve para editarla: sale relleno
    y se titula «Editar incidencia».
    """

    def __init__(self, parent=None, incidencia=None):
        # parent es la ventana que lo abre: el diálogo sale centrado sobre ella
        super().__init__(parent)
        # El diseño de Qt Designer: setupUi crea los campos en self.ui y conecta
        # Aceptar con accept() y Cancelar con reject()
        self.ui = Ui_DialogoIncidencia()
        self.ui.setupUi(self)

        # Para editar: el título de la ventana y cada campo con lo que tiene la incidencia
        if incidencia is not None:
            self.setWindowTitle("Editar incidencia")
            self.ui.txtTitulo.setText(incidencia["titulo"])
            self.ui.cmbTipo.setCurrentText(incidencia["tipo"])
            self.ui.cmbPrioridad.setCurrentText(incidencia["prioridad"])
            self.ui.cmbEstado.setCurrentText(incidencia["estado"])
            self.ui.txtDescripcion.setPlainText(incidencia["descripcion"] or "")

    def accept(self):
        """Aceptar (o Intro) llama a este método: solo cierra el diálogo si los datos son válidos."""
        # El título, sin los espacios del principio y del final
        titulo = self.ui.txtTitulo.text().strip()
        if not titulo:
            # Qué pasa y qué hacer; el foco, en el campo que hay que corregir.
            # Con return, el diálogo sigue abierto, con lo que había escrito
            QMessageBox.warning(self, "Falta el título",
                                "Escribe el título de la incidencia: es obligatorio.")
            self.ui.txtTitulo.setFocus()
            return
        if len(titulo) < 5:
            # Un título tan corto no explica qué pasa. El mensaje dice cuántos caracteres tiene
            QMessageBox.warning(self, "Título demasiado corto",
                                f"El título tiene {len(titulo)} caracteres: tiene que tener al menos 5.")
            self.ui.txtTitulo.setFocus()
            return
        # Todo correcto: el accept() de QDialog cierra el diálogo como aceptado
        super().accept()

    def datos(self):
        """Devuelve (titulo, tipo, prioridad, estado, descripcion), en el orden de bd.insertar_incidencia."""
        return (self.ui.txtTitulo.text().strip(),
                self.ui.cmbTipo.currentText(),
                self.ui.cmbPrioridad.currentText(),
                self.ui.cmbEstado.currentText(),
                self.ui.txtDescripcion.toPlainText().strip())
