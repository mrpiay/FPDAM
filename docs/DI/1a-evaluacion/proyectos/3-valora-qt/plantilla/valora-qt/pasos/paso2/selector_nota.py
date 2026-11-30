"""Componente reutilizable SelectorNota: cinco estrellas para elegir una nota de 1 a 5."""
from PySide6.QtCore import Property
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QToolButton


class SelectorNota(QFrame):
    """Cinco estrellas que muestran una nota de 1 a 5.

    Propiedad:
        nota (int): la nota, de 1 a 5. 0 si aún no se ha elegido ninguna.

    Ejemplo:
        selector = SelectorNota()
        selector.nota = 4
    """

    LLENA = "★"
    VACIA = "☆"

    def __init__(self, parent=None):
        super().__init__(parent)
        self._nota = 0

        # ── Composición: cinco botones-estrella y la nota en número ──────
        disposicion = QHBoxLayout(self)
        disposicion.setContentsMargins(4, 2, 4, 2)
        disposicion.setSpacing(0)
        self._estrellas = []
        for valor in range(1, 6):
            estrella = QToolButton()
            estrella.setAutoRaise(True)                # sin borde de botón
            estrella.setStyleSheet("font-size: 20px;")
            disposicion.addWidget(estrella)
            self._estrellas.append(estrella)
        self._numero = QLabel()
        self._numero.setMinimumWidth(24)
        disposicion.addSpacing(8)
        disposicion.addWidget(self._numero)
        disposicion.addStretch()

        self._dibujar()

    # ── La propiedad «nota» ──────────────────────────────────────────────
    def _get_nota(self):
        return self._nota

    def _set_nota(self, valor):
        valor = max(0, min(5, valor))      # siempre entre 0 y 5
        self._nota = valor
        self._dibujar()

    nota = Property(int, _get_nota, _set_nota)

    # ── Dibujar: estrellas llenas hasta la nota y el número ──────────────
    def _dibujar(self):
        for valor, estrella in enumerate(self._estrellas, start=1):
            estrella.setText(self.LLENA if valor <= self._nota else self.VACIA)
        self._numero.setText(str(self._nota) if self._nota else "–")


if __name__ == "__main__":
    # Prueba del componente solo, sin la ventana de valora-qt: python selector_nota.py
    import sys

    from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

    app = QApplication(sys.argv)
    ventana = QWidget()
    ventana.setWindowTitle("Prueba de SelectorNota")
    capa = QVBoxLayout(ventana)
    for nota in (0, 3, 5, 9):
        selector = SelectorNota()
        selector.nota = nota               # 9 se queda en 5
        capa.addWidget(selector)
    ventana.show()
    sys.exit(app.exec())
