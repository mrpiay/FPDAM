"""El componente Buscador: una etiqueta, una caja de texto y un botón «Limpiar».

Solo depende de PySide6: no sabe nada de la aplicación que lo usa. Se crea por código,
Buscador(), o se coloca en Qt Designer con Promote to (clase Buscador, cabecera buscador.h).
"""
from PySide6.QtCore import Property, Signal
from PySide6.QtWidgets import QHBoxLayout, QLabel, QLineEdit, QPushButton, QWidget


class Buscador(QWidget):
    """Campo de búsqueda reutilizable: etiqueta, caja de texto y botón «Limpiar».

    Parámetros:
        parent (QWidget): el control que lo contiene. Por defecto, None.
        etiqueta (str): el texto de la etiqueta, con & delante de la letra del atajo.
            Por defecto, "&Buscar:" (Alt+B lleva a la caja).

    Propiedad:
        texto (str): el texto que se busca. Valor por defecto: "" (vacío).
    Método:
        limpiar(): borra el texto y devuelve el foco a la caja.
    Señal:
        busquedaCambiada(str): se emite cada vez que cambia el texto, con el texto nuevo.
        Si el texto no cambia, no se emite.

    El botón «Limpiar» solo está activado si hay algo escrito.

    Ejemplo:
        buscador = Buscador()
        buscador.busquedaCambiada.connect(lambda texto: print("Buscando", texto))
        layout.addWidget(buscador)
    """

    # La señal propia se declara en la clase, no dentro de __init__: así Qt la convierte
    # en una señal de verdad de cada Buscador, con su connect y su emit
    busquedaCambiada = Signal(str)

    # parent va primero, como en todos los controles de Qt: el código que genera
    # Qt Designer crea el componente así, Buscador(padre)
    def __init__(self, parent=None, etiqueta="&Buscar:"):
        super().__init__(parent)

        # Composición: el componente está hecho de otros tres controles.
        # Empiezan por _ porque son internos: quien usa el Buscador no los toca
        self._etiqueta = QLabel(etiqueta)
        self._caja = QLineEdit()
        self._caja.setPlaceholderText("Escribe para filtrar")
        # El nombre accesible sale de la etiqueta, sin & ni dos puntos («Buscar»): así contiene
        # el texto que se ve, con cualquier etiqueta (WCAG 2.5.3, «Etiqueta en el nombre»)
        self._caja.setAccessibleName(self._etiqueta.text().replace("&", "").rstrip(":"))
        # El atajo de la etiqueta (Alt+B) lleva el foco a la caja
        self._etiqueta.setBuddy(self._caja)
        self._boton = QPushButton("Limpiar")
        self._boton.setAccessibleName("Limpiar búsqueda")
        self._boton.setToolTip("Borra el texto de búsqueda")
        # Al empezar, la caja está vacía: no hay nada que limpiar
        self._boton.setEnabled(False)

        # Los tres en una fila. Sin márgenes: el layout de la ventana ya pone los suyos
        capa = QHBoxLayout(self)
        capa.setContentsMargins(0, 0, 0, 0)
        capa.addWidget(self._etiqueta)
        capa.addWidget(self._caja)
        capa.addWidget(self._boton)

        # Las conexiones internas: la caja avisa al Buscador, y el botón lo limpia
        self._caja.textChanged.connect(self._al_cambiar_texto)
        self._boton.clicked.connect(self.limpiar)

    def _al_cambiar_texto(self, texto):
        # «Limpiar», activado solo si hay algo escrito
        self._boton.setEnabled(texto != "")
        # El Buscador reenvía el cambio con su propia señal: fuera solo se conoce busquedaCambiada
        self.busquedaCambiada.emit(texto)

    def limpiar(self):
        """Borra el texto y devuelve el foco a la caja.

        Como el texto cambia, se emite busquedaCambiada con "" (si ya estaba vacío, no).
        """
        self._caja.clear()
        self._caja.setFocus()

    # La propiedad «texto»: se lee y se escribe como un atributo (buscador.texto = "Error"),
    # pero por dentro llama a estos dos métodos
    def _get_texto(self):
        return self._caja.text()

    def _set_texto(self, valor):
        self._caja.setText(valor)

    # notify dice qué señal avisa de que la propiedad ha cambiado; doc es lo que muestra help()
    texto = Property(str, _get_texto, _set_texto, notify=busquedaCambiada,
                     doc="El texto que se busca (str). Valor por defecto: \"\" (vacío).")
