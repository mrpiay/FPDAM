# DI · A24 · Menús, diálogos y ventanas: un bloc de notas

**Para descargar:** el [proyecto terminado](A24-bloc-notas.zip), con `main.py`, `ventana.py`, `dialogo.py`, `estadisticas.py`, `recursos.qrc`, `recursos_rc.py`, la carpeta `iconos` y `requirements.txt`. La carpeta `iconos` hace falta en el paso 6; lo demás, para compararlo con el propio al terminar.

## Introducción

**`bloc-notas`** es un editor de texto mínimo: una zona para escribir, una barra de estado que cuenta los caracteres, un menú, una barra de herramientas y atajos de teclado. No guarda archivos. Sirve para ver las piezas de una ventana principal de escritorio y las formas de abrir otras ventanas desde ella.

| Pieza | Qué es | En `bloc-notas` |
|---|---|---|
| `QMainWindow` | La ventana principal, con sitio para menú, barras y zona central | El texto en el centro |
| `QAction` | Una orden, con su texto, su atajo y su icono | Nuevo, Propiedades, Salir, Insertar firma, Estadísticas |
| Diálogo estándar | Una ventana ya hecha para preguntar o pedir un dato | «¿Borrar todo el texto?» y «Nombre:» |
| Diálogo propio | Un `QDialog` con los campos que hagan falta, **modal** | Propiedades: título y tamaño de letra |
| Segunda ventana | Otra ventana, **no modal**, que se usa a la vez que la principal | Estadísticas: palabras y líneas |
| Archivo de recursos | Los iconos, metidos dentro del código | `recursos.qrc` → `recursos_rc.py` |

El flujo de una orden, se elija como se elija:

```text
menú, botón de la barra o atajo ──→ la acción emite triggered ──→ su slot
                                                                    ├→ cambia el texto o la ventana
                                                                    ├→ exec(): diálogo modal, espera la respuesta
                                                                    └→ show(): segunda ventana, no espera
```

Son seis pasos: la ventana principal, las acciones, los diálogos estándar, un diálogo propio, una segunda ventana y los iconos.

## Paso 1 · El proyecto y la ventana principal

**Qué se consigue.** La carpeta `C:\dam\di\bloc-notas`, con su entorno, y una ventana «Bloc de notas» con una zona de texto que la ocupa entera y, abajo a la derecha, «0 caracteres», que cambia al escribir.

**Lo que hay que saber.**

- **`QMainWindow`** es la ventana principal: trae sitio para la barra de menús (`menuBar()`), las barras de herramientas, la barra de estado (`statusBar()`) y, en medio, un control central, que se pone con `setCentralWidget`. No se le pone un layout: el control central ocupa todo lo que queda. [UD2, apartado 23](../apuntes.md#23-la-ventana-principal-en-código-qmainwindow-acciones-y-barras).
- **La barra de estado** puede llevar un control fijo a la derecha, `addPermanentWidget`, y mensajes temporales, `showMessage`. [UD2, apartado 14](../apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).
- **`QPlainTextEdit`** es un texto de varias líneas, sin formato. Su señal `textChanged` avisa de cada cambio.

**Qué hay que hacer.**

1. Crea la carpeta, ábrela en VS Code y prepara el entorno como en [A21, paso 1](A21-minidi-y-su-ejecutable.md#paso-1--el-proyecto-y-su-entorno), con `requirements.txt` con la línea `PySide6-Essentials==6.12.*`:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\bloc-notas
   cd C:\dam\di\bloc-notas
   code .
   ```

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Crea `main.py`:

   ```python
   # main.py: el punto de entrada. Se ejecuta con «python main.py»
   import sys

   from PySide6.QtWidgets import QApplication

   from ventana import VentanaBloc


   def main():
       app = QApplication(sys.argv)
       ventana = VentanaBloc()
       ventana.show()
       sys.exit(app.exec())


   if __name__ == "__main__":
       main()
   ```

3. Crea `ventana.py`:

   ```python
   # ventana.py: la ventana principal del bloc de notas
   from PySide6.QtWidgets import QLabel, QMainWindow, QPlainTextEdit


   class VentanaBloc(QMainWindow):
       def __init__(self):
           super().__init__()
           self.setWindowTitle("Bloc de notas")
           self.resize(600, 400)
           self.crear_zona_central()
           self.conectar_senales()
           self.actualizar_estado()

       def crear_zona_central(self):
           # El texto ocupa el centro de la ventana; la barra de estado, abajo, dice cuánto hay escrito
           self.texto = QPlainTextEdit()
           self.setCentralWidget(self.texto)
           self.etiqueta_estado = QLabel()
           self.statusBar().addPermanentWidget(self.etiqueta_estado)

       def conectar_senales(self):
           # Cada cambio en el texto pone al día la barra de estado
           self.texto.textChanged.connect(self.actualizar_estado)

       def actualizar_estado(self):
           texto = self.texto.toPlainText()
           self.etiqueta_estado.setText(f"{len(texto)} caracteres")
   ```

4. Ejecuta `python main.py`.

**Comprueba que…** la zona de texto ocupa toda la ventana, también al cambiarla de tamaño, y que abajo a la derecha dice «0 caracteres» y, al escribir `Hola`, «4 caracteres».

## Paso 2 · Acciones, menú, barra de herramientas y atajos

**Qué se consigue.** Un menú «Archivo» con «Nuevo» (`Ctrl+N`), que vacía el texto, y «Salir» (`Ctrl+Q`), que cierra la ventana; y una barra de herramientas con las dos mismas órdenes.

**Lo que hay que saber.**

- **`QAction`** es una orden con su texto, su atajo (`setShortcut`) y, más adelante, su icono. La **misma acción** se pone en el menú y en la barra de herramientas con `addAction`, y su señal **`triggered`** se conecta una sola vez: da igual desde dónde se elija. [UD2, apartado 5](../apuntes.md#5-acciones-menús-y-barras-de-herramientas).
- `menuBar().addMenu("&Archivo")` crea un menú; la `&` marca la letra que lo abre con `Alt` (`Alt + A`). `addSeparator()` pone una raya entre grupos de órdenes. `addToolBar("Archivo")` crea una barra de herramientas. [UD2, apartado 23](../apuntes.md#23-la-ventana-principal-en-código-qmainwindow-acciones-y-barras).
- **El atajo** se ve en el menú, junto a la orden, y funciona aunque el menú esté cerrado. [UD2, apartado 14](../apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).
- `showMessage("Documento nuevo", 3000)` deja un mensaje en la barra de estado durante 3000 milisegundos.

**Qué hay que hacer.** Sustituye `ventana.py` entero por este. El `__init__` llama ahora a tres métodos más, uno por pieza:

```python
# ventana.py: la ventana principal del bloc de notas
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QLabel, QMainWindow, QPlainTextEdit


class VentanaBloc(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Bloc de notas")
        self.resize(600, 400)
        self.crear_zona_central()
        self.crear_acciones()
        self.crear_menus()
        self.crear_barra_herramientas()
        self.conectar_senales()
        self.actualizar_estado()

    def crear_zona_central(self):
        # El texto ocupa el centro de la ventana; la barra de estado, abajo, dice cuánto hay escrito
        self.texto = QPlainTextEdit()
        self.setCentralWidget(self.texto)
        self.etiqueta_estado = QLabel()
        self.statusBar().addPermanentWidget(self.etiqueta_estado)

    def crear_acciones(self):
        # Cada acción: su texto (la & marca la letra del menú) y su atajo
        self.accion_nuevo = QAction("&Nuevo", self)
        self.accion_nuevo.setShortcut("Ctrl+N")
        self.accion_salir = QAction("&Salir", self)
        self.accion_salir.setShortcut("Ctrl+Q")

    def crear_menus(self):
        # La misma acción puede ir en el menú y en la barra de herramientas
        menu_archivo = self.menuBar().addMenu("&Archivo")
        menu_archivo.addAction(self.accion_nuevo)
        menu_archivo.addSeparator()
        menu_archivo.addAction(self.accion_salir)

    def crear_barra_herramientas(self):
        barra = self.addToolBar("Archivo")
        barra.addAction(self.accion_nuevo)
        barra.addAction(self.accion_salir)

    def conectar_senales(self):
        # triggered: la acción se ha elegido, desde el menú, la barra o el atajo
        self.accion_nuevo.triggered.connect(self.nuevo)
        self.accion_salir.triggered.connect(self.close)
        self.texto.textChanged.connect(self.actualizar_estado)

    def actualizar_estado(self):
        texto = self.texto.toPlainText()
        self.etiqueta_estado.setText(f"{len(texto)} caracteres")

    def nuevo(self):
        self.texto.clear()
        # Un mensaje temporal en la barra de estado: desaparece a los 3000 ms
        self.statusBar().showMessage("Documento nuevo", 3000)
```

**Comprueba que…**

- El menú «Archivo» tiene «Nuevo», con `Ctrl+N` a su derecha, una raya y «Salir», con `Ctrl+Q`. `Alt + A` lo abre.
- La barra de herramientas tiene dos botones, «Nuevo» y «Salir». Sin icono, enseñan el texto.
- Con texto escrito, `Ctrl+N` (o el menú, o el botón) lo vacía, la barra de estado vuelve a «0 caracteres» y, a la izquierda, sale «Documento nuevo» durante tres segundos.
- `Ctrl+Q` cierra la ventana.

## Paso 3 · Diálogos estándar: confirmar y pedir un texto

**Qué se consigue.** «Nuevo» pregunta «¿Borrar todo el texto?» antes de borrar, si hay algo escrito; y un menú «Editar» con «Insertar firma…» (`Ctrl+Mayús+F`), que pide un nombre y lo añade al final del texto como `-- Ana`.

**Lo que hay que saber.**

- **`QMessageBox.question`** pregunta y devuelve el botón pulsado. Recibe la ventana, el título, el texto, los botones (unidos con `|`) y el botón **por defecto**: para borrar, «No», para que Intro sin leer no borre nada. `Esc` también responde «No». [UD2, apartado 13](../apuntes.md#13-diálogos-estándar-confirmar-y-pedir-un-texto).
- **`QInputDialog.getText`** pide un texto y devuelve **dos valores**: lo escrito y si se pulsó «Aceptar».
- Los dos son **modales**: el programa se queda esperando en esa línea hasta que se responde, y mientras tanto no se puede tocar la ventana principal.
- Los textos de los botones salen en inglés (*Yes*, *No*, *OK*, *Cancel*), porque no se carga la traducción de Qt.
- Los puntos suspensivos de «Insertar firma…» avisan de que la orden abre un diálogo. En el código, `"Ctrl+Shift+F"`: *Shift* es la tecla `Mayús`.

**Qué hay que hacer.** En `ventana.py`:

1. Añade al `import` de `QtWidgets` `QInputDialog` y `QMessageBox`:

   ```python
   from PySide6.QtWidgets import QInputDialog, QLabel, QMainWindow, QMessageBox, QPlainTextEdit
   ```

2. En `crear_acciones`, al final; en `crear_menus`, al final; y en `conectar_senales`, detrás de la conexión de «Salir»:

   ```python
           self.accion_firma = QAction("Insertar &firma…", self)
           self.accion_firma.setShortcut("Ctrl+Shift+F")
   ```

   ```python
           menu_editar = self.menuBar().addMenu("&Editar")
           menu_editar.addAction(self.accion_firma)
   ```

   ```python
           self.accion_firma.triggered.connect(self.insertar_firma)
   ```

3. Sustituye el método `nuevo` por este, y añade detrás `insertar_firma`:

   ```python
       def nuevo(self):
           # Con algo escrito, se pregunta antes de borrarlo. El botón por defecto es «No»
           if self.texto.toPlainText():
               respuesta = QMessageBox.question(
                   self, "Nuevo", "¿Borrar todo el texto?",
                   QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
                   QMessageBox.StandardButton.No,
               )
               if respuesta != QMessageBox.StandardButton.Yes:
                   return
           self.texto.clear()
           # Un mensaje temporal en la barra de estado: desaparece a los 3000 ms
           self.statusBar().showMessage("Documento nuevo", 3000)

       def insertar_firma(self):
           # getText devuelve dos valores: lo escrito y si se pulsó Aceptar
           nombre, aceptado = QInputDialog.getText(self, "Insertar firma", "Nombre:")
           if aceptado and nombre.strip():
               self.texto.appendPlainText(f"-- {nombre.strip()}")
   ```

**Comprueba que…**

- Con el texto vacío, «Nuevo» no pregunta nada.
- Con texto, «Nuevo» pregunta «¿Borrar todo el texto?» con *No* marcado: Intro o `Esc` no borran nada, y *Yes* lo borra.
- Mientras la pregunta está abierta, no se puede escribir en la ventana principal.
- `Ctrl+Mayús+F` pide un nombre: con «Ana» y *OK*, el texto termina en una línea nueva `-- Ana`. Con *Cancel*, o con el nombre vacío, no cambia nada.

## Paso 4 · Un diálogo propio

**Qué se consigue.** «Archivo › Propiedades…» abre un diálogo con dos campos, el título del documento y el tamaño de letra. Al aceptar, la ventana se llama «Apuntes · Bloc de notas» y el texto se ve con el tamaño elegido. Sin título, avisa y no se cierra.

**Lo que hay que saber.**

- Cuando hay que pedir **más de un dato**, se hace un diálogo propio: una clase que hereda de **`QDialog`**, con sus controles y su layout, como cualquier ventana. [UD2, apartado 6](../apuntes.md#6-diálogos-y-validación).
- **`exec()`** lo muestra **modal** y espera a que se cierre: devuelve verdadero si se aceptó (`accept()`) y falso si se canceló (`reject()`). Después de cerrarlo, el objeto sigue existiendo, y `datos()` lee lo escrito. [UD2, apartado 25](../apuntes.md#25-varias-ventanas-diálogo-modal-y-segunda-ventana).
- **`QDialogButtonBox`** pone Aceptar y Cancelar con el orden y el aspecto de cada sistema; sus señales son `accepted` y `rejected`. Aceptar se conecta con un método **`validar`**, que solo llama a `accept()` si los datos son correctos: si no, avisa, pone el foco en el campo y el diálogo sigue abierto.
- Con la ventana principal como **padre** (`super().__init__(parent)`), el diálogo se abre encima de ella.

**Qué hay que hacer.**

1. Crea `dialogo.py`:

   ```python
   # dialogo.py: el diálogo de propiedades del documento, con dos datos: el título y el tamaño de letra
   from PySide6.QtWidgets import QDialog, QDialogButtonBox, QFormLayout, QLineEdit, QMessageBox, QSpinBox


   class DialogoPropiedades(QDialog):
       def __init__(self, parent, titulo, tamano):
           # Con la ventana principal como padre, el diálogo se abre encima de ella
           super().__init__(parent)
           self.setWindowTitle("Propiedades")
           self.crear_controles(titulo, tamano)
           self.colocar_controles()

       def crear_controles(self, titulo, tamano):
           # Los campos salen rellenos con los valores actuales
           self.campo_titulo = QLineEdit(titulo)
           self.spin_tamano = QSpinBox()
           self.spin_tamano.setRange(8, 32)
           self.spin_tamano.setValue(tamano)
           # Aceptar y Cancelar, en el orden y con el aspecto de cada sistema
           self.botones = QDialogButtonBox(
               QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
           )
           # Aceptar no cierra directamente: antes valida. Cancelar cierra sin más
           self.botones.accepted.connect(self.validar)
           self.botones.rejected.connect(self.reject)

       def colocar_controles(self):
           formulario = QFormLayout(self)
           formulario.addRow("&Título:", self.campo_titulo)
           formulario.addRow("Tamaño de &letra:", self.spin_tamano)
           formulario.addRow(self.botones)

       def validar(self):
           # Sin título, avisa y sigue abierto, con lo escrito; con título, se cierra como aceptado
           if not self.campo_titulo.text().strip():
               QMessageBox.warning(self, "Falta el título", "Escribe un título: es obligatorio.")
               self.campo_titulo.setFocus()
               return
           self.accept()

       def datos(self):
           # Una tupla con los dos valores, para leerlos después de cerrar
           return self.campo_titulo.text().strip(), self.spin_tamano.value()
   ```

2. En `ventana.py`, debajo de los `import` de PySide6, importa el diálogo; en el `__init__`, detrás de `self.resize(600, 400)`, el título inicial del documento:

   ```python
   from dialogo import DialogoPropiedades
   ```

   ```python
           self.titulo_documento = "Sin título"
   ```

3. En `crear_acciones`, detrás de «Nuevo», la acción; en `crear_menus`, detrás de `menu_archivo.addAction(self.accion_nuevo)`, su sitio en el menú; y en `conectar_senales`, detrás de la conexión de «Nuevo», su conexión:

   ```python
           self.accion_propiedades = QAction("&Propiedades…", self)
   ```

   ```python
           menu_archivo.addAction(self.accion_propiedades)
   ```

   ```python
           self.accion_propiedades.triggered.connect(self.cambiar_propiedades)
   ```

4. Al final de la clase, el método que abre el diálogo:

   ```python
       def cambiar_propiedades(self):
           dialogo = DialogoPropiedades(self, self.titulo_documento, self.texto.font().pointSize())
           # exec() muestra el diálogo y espera a que se cierre: True si se aceptó
           if dialogo.exec():
               self.titulo_documento, tamano = dialogo.datos()
               self.setWindowTitle(f"{self.titulo_documento} · Bloc de notas")
               fuente = self.texto.font()
               fuente.setPointSize(tamano)
               self.texto.setFont(fuente)
   ```

**Comprueba que…**

- «Archivo › Propiedades…» abre el diálogo «Propiedades» con «Sin título» y el tamaño de letra actual, y mientras está abierto no se puede escribir en la ventana principal.
- Con el título vacío o de solo espacios, *OK* avisa «Falta el título» y, al cerrar el aviso, el diálogo sigue abierto con el cursor en el título.
- Con «Apuntes» y 14, *OK* lo cierra, la ventana se llama «Apuntes · Bloc de notas» y el texto se ve más grande.
- Al volver a abrirlo, salen «Apuntes» y 14; si se cambia algo y se pulsa *Cancel* (o `Esc`), no cambia nada.

## Paso 5 · Una segunda ventana

**Qué se consigue.** «Ver › Estadísticas» (`Ctrl+E`) abre una ventana aparte con el número de palabras y de líneas, que se pone al día mientras se escribe en la principal. Las dos ventanas se usan a la vez.

**Lo que hay que saber.**

- **Modal o no modal.** `exec()` abre una ventana **modal** y espera; **`show()`** la enseña y vuelve enseguida: la ventana es **no modal**, y se puede seguir escribiendo en la principal. [UD2, apartado 25](../apuntes.md#25-varias-ventanas-diálogo-modal-y-segunda-ventana).
- **La ventana se guarda en `self`.** Si se guardara en una variable del método, Python la borraría al terminar el método, y la ventana se cerraría nada más abrirse. En `self.estadisticas` sigue existiendo, y la principal puede ponerla al día cada vez que cambia el texto.
- Se crea **una sola vez**, la primera que se pide (`if self.estadisticas is None`); después solo se vuelve a enseñar.
- **Con padre y la marca `Qt.WindowType.Window`**: el padre hace que se cierre al cerrar la principal, y la marca hace que sea una ventana aparte, en lugar de dibujarse dentro de la principal.
- `split()` parte un texto por los espacios y los saltos de línea, y `splitlines()`, solo por los saltos de línea: `len` de cada resultado da las palabras y las líneas.

**Qué hay que hacer.**

1. Crea `estadisticas.py`:

   ```python
   # estadisticas.py: una segunda ventana, no modal, con el recuento de palabras y líneas
   from PySide6.QtCore import Qt
   from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget


   class VentanaEstadisticas(QWidget):
       def __init__(self, parent):
           # Con padre y la marca Window: es una ventana aparte, y se cierra al cerrar la principal
           super().__init__(parent, Qt.WindowType.Window)
           self.setWindowTitle("Estadísticas")
           self.resize(220, 80)
           self.etiqueta_palabras = QLabel()
           self.etiqueta_lineas = QLabel()
           disposicion = QVBoxLayout(self)
           disposicion.addWidget(self.etiqueta_palabras)
           disposicion.addWidget(self.etiqueta_lineas)

       def actualizar(self, texto):
           # split() parte el texto por los espacios y los saltos de línea: una parte por palabra
           self.etiqueta_palabras.setText(f"Palabras: {len(texto.split())}")
           self.etiqueta_lineas.setText(f"Líneas: {len(texto.splitlines())}")
   ```

2. En `ventana.py`, importa la ventana, debajo del `import` del diálogo; y en el `__init__`, detrás de `self.titulo_documento`, el hueco donde se guardará:

   ```python
   from estadisticas import VentanaEstadisticas
   ```

   ```python
           # La segunda ventana todavía no existe: se crea la primera vez que se pide
           self.estadisticas = None
   ```

3. La acción, al final de `crear_acciones`; el menú «Ver», al final de `crear_menus`; y su conexión, en `conectar_senales`, detrás de la de «Insertar firma»:

   ```python
           self.accion_estadisticas = QAction("&Estadísticas", self)
           self.accion_estadisticas.setShortcut("Ctrl+E")
   ```

   ```python
           menu_ver = self.menuBar().addMenu("&Ver")
           menu_ver.addAction(self.accion_estadisticas)
   ```

   ```python
           self.accion_estadisticas.triggered.connect(self.mostrar_estadisticas)
   ```

4. Al final de `actualizar_estado`, poner al día la segunda ventana; y, al final de la clase, el método que la abre:

   ```python
           # Si la segunda ventana existe, también se pone al día
           if self.estadisticas is not None:
               self.estadisticas.actualizar(texto)
   ```

   ```python
       def mostrar_estadisticas(self):
           # Se crea una sola vez y se guarda en self, para poder ponerla al día después
           if self.estadisticas is None:
               self.estadisticas = VentanaEstadisticas(self)
           self.estadisticas.actualizar(self.texto.toPlainText())
           # show() la enseña y vuelve enseguida: las dos ventanas se usan a la vez
           self.estadisticas.show()
   ```

**Comprueba que…**

- Con `uno dos` escrito, `Ctrl+E` abre «Estadísticas» con «Palabras: 2» y «Líneas: 1».
- Con la ventana de estadísticas abierta, se puede seguir escribiendo en la principal: al escribir Intro y `tres`, cambia a «Palabras: 3» y «Líneas: 2».
- Si se cierra «Estadísticas» y se vuelve a pulsar `Ctrl+E`, vuelve a salir, con los números al día.
- Al cerrar la ventana principal, se cierra también la de estadísticas y termina el programa.

## Paso 6 · Iconos en un archivo de recursos

**Qué se consigue.** «Nuevo» y «Salir» tienen icono, en el menú y en la barra de herramientas. Los iconos van dentro del código, en `recursos_rc.py`, y no hace falta tener la carpeta `iconos` al lado para que se vean.

**Lo que hay que saber.**

- **Un archivo de recursos, `.qrc`**, es un XML (*Extensible Markup Language*, texto con etiquetas) que lista los archivos que la aplicación lleva dentro: iconos, imágenes. **`pyside6-rcc`** lo convierte en un módulo de Python, `recursos_rc.py`, con el contenido de esos archivos. [UD2, apartado 24](../apuntes.md#24-iconos-en-un-archivo-de-recursos-qrc-y-pyside6-rcc).
- **`import recursos_rc`** los registra en Qt. Desde ese momento, cada archivo se abre con una ruta que empieza por **`:/`**: `QIcon(":/iconos/nuevo.png")`. Esa ruta no depende de la carpeta desde la que se lance el programa, y el ejecutable de PyInstaller los lleva dentro, como cualquier módulo.
- El `import` no se usa en ninguna línea; solo hace falta que se ejecute. El comentario `# noqa: F401` le dice al comprobador de VS Code que no avise de que «no se usa».
- `QAction(icono, texto, padre)` crea una acción con su icono. En la barra de herramientas, una acción con icono enseña solo el icono, y su texto sale como ayuda al dejar el ratón encima.
- Cada vez que se cambia el `.qrc` o un icono, se vuelve a ejecutar `pyside6-rcc`: como `pyside6-uic`, regenera el archivo entero, que no se edita a mano.

**Qué hay que hacer.**

1. Copia en la carpeta del proyecto la carpeta `iconos` del [proyecto terminado](A24-bloc-notas.zip), con `nuevo.png` y `salir.png`, dos iconos de 32 × 32 píxeles.
2. Crea `recursos.qrc`:

   ```xml
   <!DOCTYPE RCC>
   <RCC version="1.0">
       <qresource prefix="/">
           <file>iconos/nuevo.png</file>
           <file>iconos/salir.png</file>
       </qresource>
   </RCC>
   ```

3. Genera el módulo, en la terminal, con el entorno activado:

   ```powershell
   pyside6-rcc recursos.qrc -o recursos_rc.py
   ```

4. En `ventana.py`, cambia el `import` de `QtGui` y añade el de los recursos, delante del `import` del diálogo:

   ```python
   from PySide6.QtGui import QAction, QIcon
   ```

   ```python
   import recursos_rc  # noqa: F401  Registra los archivos de recursos.qrc: «:/iconos/…»
   ```

5. En `crear_acciones`, cambia el comentario y las acciones «Nuevo» y «Salir»:

   ```python
           # Cada acción: su icono, su texto (la & marca la letra del menú) y su atajo
           self.accion_nuevo = QAction(QIcon(":/iconos/nuevo.png"), "&Nuevo", self)
   ```

   ```python
           self.accion_salir = QAction(QIcon(":/iconos/salir.png"), "&Salir", self)
   ```

**Comprueba que…**

- `recursos_rc.py` empieza por `# Resource object code (Python 3)` y avisa de que los cambios hechos a mano se pierden.
- En la barra de herramientas, «Nuevo» es una hoja con líneas azules y «Salir», una puerta con una flecha roja; al dejar el ratón encima, sale su nombre. En el menú «Archivo», los dos llevan su icono a la izquierda.
- Con la aplicación cerrada, cambia el nombre de la carpeta `iconos` a `iconos-copia` y vuelve a abrirla: los iconos siguen ahí, porque están dentro de `recursos_rc.py`. Después, devuélvele su nombre.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| El atajo no hace nada | La acción no tiene la conexión de `triggered`, o el atajo está repetido | Revisa `conectar_senales` y que cada atajo sea distinto |
| La segunda ventana se abre y desaparece al momento | Se guarda en una variable del método, no en `self` | `self.estadisticas = …` |
| La segunda ventana sale dibujada dentro de la principal | Tiene padre, pero falta `Qt.WindowType.Window` | `super().__init__(parent, Qt.WindowType.Window)` |
| *OK* cierra el diálogo aunque el título esté vacío | `accepted` está conectado con `accept` y no con `validar` | `self.botones.accepted.connect(self.validar)` |
| `ModuleNotFoundError: No module named 'recursos_rc'` | No se ha generado, o se generó con otro nombre | `pyside6-rcc recursos.qrc -o recursos_rc.py`, en la carpeta del proyecto |
| Los botones de la barra salen sin icono | Falta `import recursos_rc`, o la ruta no coincide con la del `.qrc` | Revisa el `import` y que la ruta sea `:/iconos/nuevo.png` |
| Un icono nuevo no sale | No se ha vuelto a ejecutar `pyside6-rcc` | Añádelo al `.qrc` y regenera |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\bloc-notas` tiene `main.py`, `ventana.py`, `dialogo.py`, `estadisticas.py`, `recursos.qrc`, `recursos_rc.py`, `iconos` y `.venv` |
| 2 | La barra de estado cuenta los caracteres al escribir |
| 3 | El menú «Archivo» tiene Nuevo (`Ctrl+N`), Propiedades… y Salir (`Ctrl+Q`), y la barra de herramientas, Nuevo y Salir con icono |
| 4 | «Nuevo», con texto escrito, pregunta antes de borrar, con «No» por defecto |
| 5 | `Ctrl+Mayús+F` pide un nombre y lo añade al final como `-- nombre` |
| 6 | Propiedades… no se cierra sin título, y al aceptar cambia el título de la ventana y el tamaño de letra |
| 7 | `Ctrl+E` abre «Estadísticas», que se pone al día mientras se escribe en la principal |
| 8 | Al cerrar la ventana principal, termina el programa |

## Hazlo tú

En `mostrar_estadisticas`, cambia el método por esta versión, que guarda la ventana en una variable del método en lugar de en `self`, y pulsa `Ctrl+E`. ¿Qué pasa, y por qué? Después, vuelve a la versión del paso 5.

```python
    def mostrar_estadisticas(self):
        estadisticas = VentanaEstadisticas(None)
        estadisticas.actualizar(self.texto.toPlainText())
        estadisticas.show()
```

<details>
<summary>Solución</summary>

La ventana de estadísticas **no llega a verse**, o parpadea y desaparece. `show()` vuelve enseguida, el método termina y la variable `estadisticas` deja de existir; como nada más guarda esa ventana (no está en `self` y no tiene padre), Python la borra, y con ella desaparece la ventana. Con `exec()` no pasaba, porque el método se queda esperando hasta que se cierra el diálogo. Por eso una ventana no modal se guarda en `self` ([UD2, apartado 25](../apuntes.md#25-varias-ventanas-diálogo-modal-y-segunda-ventana)).

</details>

## Más práctica

Añade un menú «Ayuda» con una acción «Acerca de…» (`F1`) que muestre, con `QMessageBox.information`, el mensaje «Bloc de notas, hecho con PySide6».

<details>
<summary>Solución</summary>

En `crear_acciones`:

```python
        self.accion_acerca = QAction("&Acerca de…", self)
        self.accion_acerca.setShortcut("F1")
```

En `crear_menus`:

```python
        menu_ayuda = self.menuBar().addMenu("A&yuda")
        menu_ayuda.addAction(self.accion_acerca)
```

En `conectar_senales`, `self.accion_acerca.triggered.connect(self.acerca_de)`, y el método:

```python
    def acerca_de(self):
        QMessageBox.information(self, "Acerca de", "Bloc de notas, hecho con PySide6")
```

El menú es «A&yuda» porque la `A` ya abre «Archivo»: cada letra, en un solo menú.

</details>

## Para ampliar

- **La ventana principal y sus barras**, en la documentación oficial de Qt, en inglés: [QMainWindow](https://doc.qt.io/qtforpython-6/PySide6/QtWidgets/QMainWindow.html).
- **El sistema de recursos de Qt**, en inglés: [The Qt Resource System](https://doc.qt.io/qt-6/resources.html).
