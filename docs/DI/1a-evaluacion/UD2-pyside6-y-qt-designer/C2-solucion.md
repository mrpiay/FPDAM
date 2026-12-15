# DI · Cuestionario C2 · soluciones

Las salidas son las reales: las que da cada programa al ejecutarlo, con el entorno del proyecto, sobre la copia que dice la pregunta y con el cambio que pide. En los errores se copia solo la última línea, que dice qué ha fallado.

## Cuestiones sobre las actividades y el proyecto

### Las actividades

**1.** De [A21, paso 2](actividades/A21-minidi-y-su-ejecutable.md#paso-2--la-ventana), `main.py`. `VentanaMini` es la clase de `ventana.py`, que hereda de `QWidget`; `app` es la `QApplication`, y `app.exec()` devuelve un `int`, el código con el que termina el programa.

```python
def main():
    app = QApplication(sys.argv)
    ventana = VentanaMini()
    ventana.show()
    sys.exit(app.exec())
```

- a) ¿Qué hace cada una de las cuatro líneas de `main`?
- b) ¿Por qué `app` se crea antes que `ventana`, y por qué hay una sola `QApplication`?
- c) Si se borrara la línea `sys.exit(app.exec())`, ¿qué pasaría al ejecutar `python main.py`, y por qué?
- d) En los pasos 3 y 4, PyInstaller recibe `main.py`. ¿Por qué ese archivo? ¿Qué diferencia hay entre el ejecutable hecho con `--onefile` y el que se hace sin él?

**Respuesta.**

- a) `QApplication(sys.argv)` crea el objeto que gestiona la pantalla y los eventos. `VentanaMini()` crea la ventana, pero todavía no se ve. `ventana.show()` la hace visible. `app.exec()` arranca el **bucle de eventos**, que espera clics y teclas y los reparte hasta que se cierra la última ventana; entonces devuelve el código de salida, y `sys.exit` termina el programa con él.
- b) Un `QWidget` necesita que ya exista la `QApplication`, que es la que conecta con la pantalla: por eso va antes que cualquier ventana. Hay una sola porque es única para todo el programa: un solo bucle de eventos reparte los eventos de todas las ventanas.
- c) La ventana se crearía y se mostraría, pero sin bucle de eventos `main` terminaría enseguida, el programa acabaría (al probarlo, en menos de medio segundo y sin ningún error) y la ventana desaparecería sin dar tiempo a usarla. Es el bucle de eventos el que mantiene viva la aplicación.
- d) `main.py` es el archivo por el que empieza el programa: desde ahí PyInstaller sigue los `import` y mete en el ejecutable lo que hace falta. Sin `--onefile`, el resultado es una carpeta, con el `.exe` y, a su lado, `_internal`, con Python y las librerías: para llevarlo a otro equipo se copia la carpeta entera. Con `--onefile`, todo va en un solo `.exe`, que al abrirse se descomprime en una carpeta temporal: tarda algo más en arrancar.

([A21, paso 2](actividades/A21-minidi-y-su-ejecutable.md#paso-2--la-ventana), [paso 3](actividades/A21-minidi-y-su-ejecutable.md#paso-3--el-ejecutable-en-una-carpeta) y [paso 4](actividades/A21-minidi-y-su-ejecutable.md#paso-4--el-ejecutable-en-un-solo-archivo); [UD2, apartado 9](apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos) y [apartado 20](apuntes.md#20-el-ejecutable-pyinstaller).)

**2.** De [A22](actividades/A22-controles-y-layouts.md), `ventana.py`: tres trozos, de `crear_grupo_dias` ([paso 4](actividades/A22-controles-y-layouts.md#paso-4--una-rejilla)), de `colocar_controles` ([paso 5](actividades/A22-controles-y-layouts.md#paso-5--el-espacio-que-sobra)) y de `crear_fila_botones`. `rejilla` es un `QGridLayout`; `principal`, un `QVBoxLayout`, y `fila`, un `QHBoxLayout`. `self.casillas_dias` es una lista de cinco `QCheckBox`, de lunes a viernes; `self.boton_todos` y `self.boton_resumen` son `QPushButton`, y `self.texto_observaciones`, un `QTextEdit`.

```python
        rejilla.addWidget(self.casillas_dias[3], 1, 0)  # Jueves: fila 1, columna 0
        rejilla.addWidget(self.casillas_dias[4], 1, 1)  # Viernes: fila 1, columna 1
        # El botón, en la fila 2 desde la columna 0, ocupa 1 fila y 3 columnas: todo el ancho
        rejilla.addWidget(self.boton_todos, 2, 0, 1, 3)
```

```python
        # El 1 es el factor de estiramiento: el alto que sobra en la ventana es para este control
        principal.addWidget(self.texto_observaciones, 1)
```

```python
        fila = QHBoxLayout()
        fila.addStretch()
        fila.addWidget(self.boton_resumen)
```

- a) ¿Qué dice cada uno de los cuatro números de `addWidget(self.boton_todos, 2, 0, 1, 3)`? ¿Dónde quedaría el botón con `addWidget(self.boton_todos, 2, 0)`?
- b) ¿Qué pasa con «Observaciones» al hacer la ventana más alta, y por qué?
- c) ¿Para qué sirve `addStretch()` delante del botón «Resumen»?

**Respuesta.**

- a) Fila 2 y columna 0 (se cuentan desde 0: la tercera fila, empezando por la izquierda), y ocupa 1 fila y 3 columnas: todo el ancho de la rejilla, debajo de los cinco días. Con `addWidget(self.boton_todos, 2, 0)` ocuparía solo la columna 0: quedaría debajo de lunes y jueves, con el ancho de esa columna (al probarlo, 182 píxeles en lugar de 456).
- b) Se queda con todo el alto que sobra: el `1` es su factor de estiramiento, y es el único control del layout que lo tiene. Al probarlo, al hacer la ventana 200 píxeles más alta, «Observaciones» pasa de 116 a 316 píxeles de alto, y los demás controles conservan el suyo. Sin ningún control que pueda crecer, el layout repartiría el alto que sobra entre los controles, y se separarían.
- c) Es un espacio elástico: ocupa todo el ancho que sobra a la izquierda y empuja el botón a la derecha, donde se espera encontrar el botón que termina un formulario.

([A22, paso 4](actividades/A22-controles-y-layouts.md#paso-4--una-rejilla) y [paso 5](actividades/A22-controles-y-layouts.md#paso-5--el-espacio-que-sobra); [UD2, apartado 21](apuntes.md#21-rejillas-y-espacio-que-sobra-qgridlayout-stretch-y-sizepolicy).)

**3.** En una copia del proyecto terminado de [A22](actividades/A22-controles-y-layouts.md#paso-5--el-espacio-que-sobra), ejecuta `python main.py`, haz clic en «Observaciones», escribe `hola` y pulsa `Tab`: ¿adónde va el foco? Cierra la ventana y, en `crear_controles` de `ventana.py`, borra esta línea (`self.texto_observaciones` es un `QTextEdit`; `setTabChangesFocus` recibe un `bool`):

```python
        self.texto_observaciones.setTabChangesFocus(True)
```

Vuelve a ejecutarlo y repite lo mismo.

- a) ¿Qué pasa al pulsar `Tab` con la línea, y qué pasa sin ella?
- b) ¿Por qué importa esa línea a quien maneja la aplicación solo con el teclado?

**Respuesta.**

- a) Con la línea, `Tab` lleva el foco al botón «Resumen», el control siguiente, y el texto sigue siendo `hola`. Sin ella, `Tab` escribe un tabulador dentro del texto (queda `hola` seguido de una tabulación) y el foco **se queda** en «Observaciones»: un `QTextEdit` es un texto de varias líneas, y por defecto usa `Tab` para escribir.
- b) Con el teclado, `Tab` es la forma de pasar al control siguiente. Sin la línea, desde «Observaciones» no se llega a «Resumen» con `Tab`: hay que volver atrás con `Mayús + Tab` o saber un atajo con `Alt`. Con `setTabChangesFocus(True)`, el recorrido con `Tab` pasa por todos los controles, en orden.

([A22, paso 5](actividades/A22-controles-y-layouts.md#paso-5--el-espacio-que-sobra); [UD2, apartado 14](apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).)

**4.** De [A23, paso 2](actividades/A23-sqlite-desde-python.md#paso-2--insertar-con-parámetros), `bd.py`. `ejecutar_sql(sql, valores=())` recibe la consulta, un `str`, y sus valores, una tupla con un valor por cada `?`, y devuelve las filas, una lista de tuplas; `titulo` es un `str`.

```python
def insertar_lectura(titulo):
    # El título va en el ?, nunca pegado dentro del SQL. (titulo,) es una tupla de un valor
    ejecutar_sql("INSERT INTO lecturas (titulo) VALUES (?)", (titulo,))
```

En una copia del proyecto terminado de A23, quita la coma de la tupla: cambia `(titulo,)` por `(titulo)`. Ejecuta `python main.py` y añade, uno detrás de otro, los títulos `Rayuela`, `X` e `Io`. Copia la última línea de cada error que sale en la terminal y di qué títulos quedan en la lista.

- a) ¿Por qué `Rayuela` da error y `X` se guarda?
- b) ¿Por qué el título va en un `?` y no pegado dentro del texto del SQL?

**Respuesta.**

Al añadir `Rayuela`:

```
sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 1, and there are 7 supplied.
```

`X` se guarda: la lista dice `1. X`. Al añadir `Io`:

```
sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 1, and there are 2 supplied.
```

En la lista solo queda `1. X`, y `Rayuela` e `Io` se quedan escritos en el campo, porque el error corta `anadir_lectura` antes de `clear()`.

- a) Sin la coma, los paréntesis solo agrupan: `(titulo)` es el propio texto, no una tupla. `execute` toma ese texto como la lista de valores, y un texto es una secuencia de caracteres: `Rayuela` son 7 valores para un solo `?`, e `Io`, 2. `X` tiene un solo carácter, así que da justo un valor y funciona por casualidad. Con la coma, `(titulo,)` es una tupla de un valor, sea cual sea el título.
- b) Con `?`, la orden y el dato van por separado, y el título se guarda tal cual, sea cual sea. Pegado dentro del SQL, el texto pasa a formar parte de la orden: un apóstrofo, como en `L'Odissea`, rompe la consulta, y un texto preparado, como `x'); DELETE FROM lecturas; --`, borra todas las lecturas. Es la inyección SQL del paso 5.

([A23, paso 2](actividades/A23-sqlite-desde-python.md#paso-2--insertar-con-parámetros) y [paso 5](actividades/A23-sqlite-desde-python.md#paso-5--la-inyección-sql); [UD2, apartado 11](apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas) y [apartado 16](apuntes.md#16-la-inyección-sql).)

**5.** De [A24](actividades/A24-menus-dialogos-y-ventanas.md): `nuevo`, de `ventana.py` ([paso 3](actividades/A24-menus-dialogos-y-ventanas.md#paso-3--diálogos-estándar-confirmar-y-pedir-un-texto)), y la validación del diálogo de propiedades, de `dialogo.py`, con `cambiar_propiedades`, de `ventana.py` ([paso 4](actividades/A24-menus-dialogos-y-ventanas.md#paso-4--un-diálogo-propio)). `self.texto` es un `QPlainTextEdit`; `QMessageBox.question(...)` devuelve el `QMessageBox.StandardButton` pulsado; `self.botones` es un `QDialogButtonBox`; `self.campo_titulo`, un `QLineEdit`; `validar(self)` no devuelve nada; `dialogo.exec()` devuelve un `int` (1 si se ha aceptado, 0 si no), y `dialogo.datos()`, una tupla `(str, int)`.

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
```

```python
        # Aceptar no cierra directamente: antes valida. Cancelar cierra sin más
        self.botones.accepted.connect(self.validar)
        self.botones.rejected.connect(self.reject)
```

```python
    def validar(self):
        # Sin título, avisa y sigue abierto, con lo escrito; con título, se cierra como aceptado
        if not self.campo_titulo.text().strip():
            QMessageBox.warning(self, "Falta el título", "Escribe un título: es obligatorio.")
            self.campo_titulo.setFocus()
            return
        self.accept()
```

```python
        # exec() muestra el diálogo y espera a que se cierre: True si se aceptó
        if dialogo.exec():
            self.titulo_documento, tamano = dialogo.datos()
```

- a) ¿Por qué el último argumento de `QMessageBox.question` es `No`? ¿Qué pasa si se pulsa `Intro` en la pregunta sin mirar?
- b) ¿Por qué `accepted` se conecta con `validar`, y no directamente con `accept`, como `rejected` con `reject`?
- c) ¿Por qué `exec()` va dentro del `if`, y por qué los datos se leen con `dialogo.datos()` después de cerrarse el diálogo?

**Respuesta.**

- a) Es el **botón por defecto**, el que se pulsa con `Intro`. Borrar el texto no se puede deshacer, así que la respuesta que se da sin pensar es la que no hace nada: al probarlo, con `Intro` se elige «No» y el texto sigue ahí. Es la prevención de errores de las heurísticas de Nielsen.
- b) Conectado con `accept`, «Aceptar» cerraría el diálogo siempre, aunque no hubiera título. Con `validar` en medio, primero se comprueba: sin título, sale el aviso «Escribe un título: es obligatorio.», el foco vuelve al campo y el diálogo **sigue abierto**, con lo escrito; solo con título se llama a `accept()`. «Cancelar» no tiene nada que comprobar: cierra sin más.
- c) `exec()` abre el diálogo de forma **modal**: espera a que se cierre y devuelve si se ha aceptado (1) o no (0). Así, el `if` solo cambia el título y la letra al aceptar; con «Cancelar» no cambia nada. Los datos se leen después porque hasta que se cierra no se sabe cuáles son los definitivos ni si se van a usar; el objeto `dialogo`, con sus campos, sigue existiendo aunque ya no se vea.

([A24, paso 3](actividades/A24-menus-dialogos-y-ventanas.md#paso-3--diálogos-estándar-confirmar-y-pedir-un-texto) y [paso 4](actividades/A24-menus-dialogos-y-ventanas.md#paso-4--un-diálogo-propio); [UD2, apartado 6](apuntes.md#6-diálogos-y-validación) y [apartado 13](apuntes.md#13-diálogos-estándar-confirmar-y-pedir-un-texto).)

**6.** De [A24, paso 5](actividades/A24-menus-dialogos-y-ventanas.md#paso-5--una-segunda-ventana), `estadisticas.py`. `parent` es la ventana principal, un `VentanaBloc`, que hereda de `QMainWindow`.

```python
class VentanaEstadisticas(QWidget):
    def __init__(self, parent):
        # Con padre y la marca Window: es una ventana aparte, y se cierra al cerrar la principal
        super().__init__(parent, Qt.WindowType.Window)
```

En una copia del proyecto terminado de A24, cambia esa última línea por esta:

```python
        super().__init__(parent)
```

Ejecuta `python main.py`, escribe `uno dos tres` y pulsa `Ctrl+E` (*Ver › Estadísticas*). Después, sigue escribiendo.

- a) ¿Qué se ve al pulsar `Ctrl+E`, y dónde? ¿Se pone al día al seguir escribiendo?
- b) ¿Por qué pasa eso? ¿Qué hace cada una de las dos cosas, el padre y la marca `Qt.WindowType.Window`, en la versión de la actividad?
- c) `mostrar_estadisticas` la enseña con `show()`, y no con `exec()`. ¿Qué diferencia hay?

**Respuesta.**

- a) No se abre ninguna ventana nueva. Las dos etiquetas, «Palabras: 3» y «Líneas: 1», se dibujan **dentro** de la ventana principal, en su esquina de arriba a la izquierda, encima del menú y de la barra de herramientas, sin marco ni título. Siguen poniéndose al día: al escribir otra palabra, dicen «Palabras: 4».
- b) Un `QWidget` con padre y sin la marca `Window` es un control hijo: se dibuja dentro de su padre, en la posición (0, 0). En la actividad, el **padre** hace que la ventana de estadísticas se cierre al cerrar la principal, y la **marca** `Qt.WindowType.Window` hace que sea una ventana aparte, con su marco y su título «Estadísticas». Se sigue poniendo al día porque `actualizar_estado` llama a `self.estadisticas.actualizar(texto)` igual que antes.
- c) `exec()` abre una ventana **modal**: espera a que se cierre, y mientras tanto no se puede usar la principal. `show()` la enseña y vuelve enseguida: la ventana es **no modal**, y se puede seguir escribiendo en la principal mientras las estadísticas cambian.

([A24, paso 5](actividades/A24-menus-dialogos-y-ventanas.md#paso-5--una-segunda-ventana); [UD2, apartado 25](apuntes.md#25-varias-ventanas-diálogo-modal-y-segunda-ventana).)

**7.** De [A25](actividades/A25-hojas-de-estilo.md): un trozo de `ventana.py` y unas reglas de `estilos.py` ([paso 2](actividades/A25-hojas-de-estilo.md#paso-2--una-hoja-de-estilo-selectores) y [paso 4](actividades/A25-hojas-de-estilo.md#paso-4--los-estados-hover-focus-y-disabled)). `self.boton_eliminar` es un `QPushButton`; `setObjectName` recibe un `str`; `estilos.ESTILO` es un `str` con toda la hoja, y la ventana la aplica con `self.setStyleSheet(estilos.ESTILO)`.

```python
        self.boton_eliminar = QPushButton("&Eliminar")
        # Desactivado hasta que se marque la casilla
        self.boton_eliminar.setEnabled(False)
        # El nombre de objeto: la regla #boton_eliminar de la hoja se aplica solo a este botón
        self.boton_eliminar.setObjectName("boton_eliminar")
```

```css
QPushButton {
    background-color: #1f5fbf;
    color: #ffffff;
    border: 2px solid #1f5fbf;
    padding: 6px 12px;
}
#boton_eliminar {
    background-color: #b3261e;
    border-color: #b3261e;
}
QPushButton:disabled, #boton_eliminar:disabled {
    background-color: #ebebeb;
    color: #595959;
    border: 2px dashed #595959;
}
```

- a) ¿Por qué «Eliminar» es rojo oscuro si también es un `QPushButton`? ¿De qué color sería sin la línea `setObjectName`?
- b) ¿Por qué el estado desactivado se escribe también con `#boton_eliminar:disabled`, y no basta con `QPushButton:disabled`?
- c) ¿Por qué desactivado el borde es `dashed`, y no basta con el gris?
- d) Con `contraste.py`, del paso 3, el blanco sobre `#b3261e` da 6.54:1 y sobre el rojo puro, `#ff0000`, 4.00:1. ¿Por qué se usa `#b3261e`?

**Respuesta.**

- a) La regla `#boton_eliminar` se aplica al control cuyo `objectName` es `boton_eliminar`, y una regla con `#` pesa más que una con el nombre de la clase, esté donde esté. Sin `setObjectName`, el botón no tiene ese nombre, la regla no se le aplica y se queda con la de `QPushButton`: azul, `#1f5fbf`, igual que «Guardar» (al probarlo, el fondo de los dos botones es `#1f5fbf`).
- b) Porque `#boton_eliminar` pesa más que `QPushButton:disabled`, aunque esta tenga un estado: «Eliminar» desactivado seguiría rojo. Con `#boton_eliminar:disabled` en la misma regla, el estado desactivado también gana en ese botón.
- c) Para no depender solo del color: activado, el borde es continuo; desactivado, discontinuo. Quien no distingue bien los colores ve igualmente que el botón está desactivado.
- d) Las pautas WCAG (*Web Content Accessibility Guidelines*) piden al menos 4,5:1 para el texto normal (nivel AA). El blanco sobre `#b3261e` lo cumple con 6.54:1; sobre el rojo puro, 4.00:1 solo sirve para bordes y controles (3:1), no para texto.

([A25, paso 2](actividades/A25-hojas-de-estilo.md#paso-2--una-hoja-de-estilo-selectores), [paso 3](actividades/A25-hojas-de-estilo.md#paso-3--el-contraste) y [paso 4](actividades/A25-hojas-de-estilo.md#paso-4--los-estados-hover-focus-y-disabled); [UD2, apartado 15](apuntes.md#15-hojas-de-estilo-qss).)

**8.** De [A27](actividades/A27-model-view.md), `ventana.py`: `conectar_senales` ([paso 3](actividades/A27-model-view.md#paso-3--buscar)) y `mostrar_recuento`. `self.campo_buscar` es un `QLineEdit`, y su señal `textChanged` envía el texto nuevo, un `str`; `self.proxy` es un `QSortFilterProxyModel`, y `setFilterFixedString` recibe un `str`; `self.modelo` es un `QStandardItemModel`; `rowCount()` devuelve un `int`, y `self.etiqueta_recuento` es un `QLabel`.

```python
        # Primero filtra y después cuenta: en el orden en que se conectan
        self.campo_buscar.textChanged.connect(self.proxy.setFilterFixedString)
        self.campo_buscar.textChanged.connect(self.mostrar_recuento)
```

```python
    def mostrar_recuento(self):
        # El proxy cuenta las filas que deja ver; el modelo, todas
        self.etiqueta_recuento.setText(
            f"Se ven {self.proxy.rowCount()} de {self.modelo.rowCount()} productos"
        )
```

En una copia del proyecto terminado de A27, cambia el orden de las dos líneas con `connect`, para que `mostrar_recuento` vaya primero. Ejecuta `python main.py`, escribe `x` en el buscador y después bórrala con la tecla de retroceso. Copia lo que dice la etiqueta cada vez y cuenta las filas de la tabla.

- a) ¿Qué sale, y por qué?
- b) ¿Por qué `self.proxy.rowCount()` y `self.modelo.rowCount()` no dan lo mismo?

**Respuesta.**

Con `x`:

```
Se ven 8 de 8 productos
```

y la tabla está vacía. Después de borrarla:

```
Se ven 0 de 8 productos
```

y la tabla tiene las 8 filas. Sin el cambio, sale «Se ven 0 de 8 productos» con `x` y «Se ven 8 de 8 productos» al borrarla.

- a) Cuando una señal tiene varios slots conectados, se llaman en el orden en que se conectaron. Con el cambio, `mostrar_recuento` cuenta **antes** de que el proxy aplique el filtro nuevo, así que la etiqueta enseña el recuento del texto anterior: siempre va un paso por detrás de la tabla.
- b) El modelo tiene todos los productos, siempre 8; el proxy está entre el modelo y la vista y cuenta solo las filas que deja ver con el filtro. El filtro no quita nada del modelo.

([A27, paso 3](actividades/A27-model-view.md#paso-3--buscar); [UD2, apartado 4](apuntes.md#4-señales-y-slots) y [«Proxy, filtros y `mapToSource`»](apuntes.md#proxy-filtros-y-maptosource).)

### valora

**9.** De la [semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas) de valora: `main` de `main.py` y `crear_bd` de `almacen.py`. `almacen.crear_bd()` no recibe nada ni devuelve nada. El `__init__` de `VentanaPrincipal` llama a `actualizar_resumen()`, que lee lo guardado con `almacen.leer_valoras()`, que devuelve una lista de `Valora`.

```python
def main():
    # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
    almacen.crear_bd()
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
```

```python
def crear_bd():
    # Una fila por valoración, solo con las tres notas: es anónima.
    # CHECK: la base de datos no acepta una nota fuera de 1 a 5, aunque el código lo intente
    ejecutar_sql("""
        CREATE TABLE IF NOT EXISTS valora (
```

En una copia recién hecha de la semana 4, borra la línea `almacen.crear_bd()` de `main.py` y ejecuta `python main.py`. Copia la última línea del error.

- a) ¿Qué falla, y en qué orden se llega hasta ahí (qué funciones aparecen en el error)?
- b) Después del error, ¿existe `valora.db` en la copia? ¿Por qué?
- c) Con la línea en su sitio, `crear_bd()` se ejecuta cada vez que se abre valora. ¿Por qué no borra las valoraciones guardadas?

**Respuesta.**

```
sqlite3.OperationalError: no such table: valora
```

- a) La ventana no llega a abrirse. `main` crea `VentanaPrincipal()`; su `__init__` llama a `actualizar_resumen()`, que llama a `almacen.leer_valoras()`, que ejecuta `SELECT … FROM valora` con `ejecutar_sql`. La tabla `valora` no existe, porque nadie la ha creado: por eso `crear_bd()` tiene que ir antes de crear la ventana.
- b) Sí, `valora.db` existe, pero está vacío (0 bytes). `sqlite3.connect(RUTA_BD)` crea el archivo si no existe; lo que no crea es la tabla.
- c) Por `IF NOT EXISTS`: la tabla solo se crea la primera vez; si ya existe, la orden no hace nada, y las filas siguen ahí.

([semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas); [A23, paso 1](actividades/A23-sqlite-desde-python.md#paso-1--el-proyecto-y-la-base-de-datos); [UD2, apartado 11](apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas).)

**10.** De la [semana 5](../proyectos/valora/guia.md#semana-5--la-ventana-principal-el-diálogo-de-pesos-y-el-estilo) de valora: `crear_nota`, parte de `crear_acciones` y `actualizar_guardar`, de `ventana.py`, y una línea de `crear_bd`, de `almacen.py` (desde la [semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas)). `crear_nota(categoria)` recibe un `str` y devuelve un `QSpinBox`; `self.spins` es un diccionario de categoría (`str`) a `QSpinBox`; `value()` devuelve un `int`; `self.boton_guardar` es un `QPushButton`, y `self.accion_guardar`, una `QAction` que está en el menú y en la barra de herramientas y está conectada con `guardar`.

```python
    def crear_nota(self, categoria):
        # De 0 a 5: el 0 es «sin nota» y se ve escrito así, con setSpecialValueText
        spin = QSpinBox()
        spin.setRange(0, 5)
        spin.setSpecialValueText("Sin nota")
```

```python
        self.accion_guardar = QAction(QIcon(":/iconos/guardar.png"), "&Guardar valoración", self)
        self.accion_guardar.setShortcut("Ctrl+S")
        self.accion_guardar.setEnabled(False)   # como el botón
```

```python
    def actualizar_guardar(self):
        """«Guardar» solo se activa cuando las tres categorías tienen nota."""
        completo = all(spin.value() > 0 for spin in self.spins.values())
        self.boton_guardar.setEnabled(completo)
        self.accion_guardar.setEnabled(completo)
```

```python
            docente    INTEGER NOT NULL CHECK (docente BETWEEN 1 AND 5),
```

En una copia recién hecha de la semana 5, borra la línea `self.accion_guardar.setEnabled(False)   # como el botón`. Ejecuta `python main.py` y, sin tocar ninguna nota, pulsa `Ctrl+S`. Copia la última línea del error y mira el resumen.

- a) ¿Por qué las notas van de 0 a 5, con «Sin nota», y no de 1 a 5, como en la semana 3?
- b) ¿Qué pasa al pulsar `Ctrl+S`? ¿Por qué el botón está desactivado y la acción no?
- c) ¿Qué evita el `CHECK`? ¿Qué pasa con la acción en cuanto se cambia una nota, aunque se vuelva a dejar en «Sin nota»?

**Respuesta.**

```
sqlite3.IntegrityError: CHECK constraint failed: docente BETWEEN 1 AND 5
```

El resumen sigue diciendo «Aún no hay valoraciones», las notas no cambian y la barra de estado no dice nada: `guardar` se corta en `almacen.guardar_valora` y no llega a vaciar el formulario ni a actualizar el resumen. La ventana sigue abierta.

- a) Con 1 a 5, cada nota empezaría en 1, y no se distinguiría «no ha elegido nota» de «ha elegido un 1»: alguien podría guardar un 1 sin haberlo elegido. Con el 0 como «Sin nota», el formulario empieza vacío, y quien lo usa ve escrito «Sin nota», no un número.
- b) `Ctrl+S` llama a `guardar` con las tres notas a 0, y la base de datos rechaza la fila. El botón está desactivado porque `crear_controles` lo crea desactivado; la acción, sin la línea borrada, empieza activada: `actualizar_guardar` las pone de acuerdo, pero solo se llama cuando cambia una nota, no al abrir. Por eso la acción se crea desactivada, «como el botón».
- c) El `CHECK` hace que la propia base de datos rechace una nota fuera de 1 a 5, aunque el código tenga un error, como este: no se guarda la valoración con ceros. En cuanto se cambia una nota, `actualizar_guardar` se ejecuta y, si falta alguna nota, desactiva el botón y la acción: al volver a «Sin nota», la acción queda desactivada, como debía estar desde el principio.

([semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas) y [semana 5](../proyectos/valora/guia.md#semana-5--la-ventana-principal-el-diálogo-de-pesos-y-el-estilo); [A24, paso 2](actividades/A24-menus-dialogos-y-ventanas.md#paso-2--acciones-menú-barra-de-herramientas-y-atajos); [UD2, apartado 23](apuntes.md#23-la-ventana-principal-en-código-qmainwindow-acciones-y-barras).)

**11.** De la [semana 5](../proyectos/valora/guia.md#semana-5--la-ventana-principal-el-diálogo-de-pesos-y-el-estilo) de valora: dos métodos de `dialogo_pesos.py` y `cambiar_pesos`, de `ventana.py`. `self.campos` es un diccionario de categoría (`str`) a `QSpinBox`, y `comprobar` está conectado con la señal `valueChanged` de cada uno; `Pesos` es una `dataclass` de `modelo.py` con tres `int`, `validos` (un `bool`: si suman 100) y `aviso` (un `str`: cuánto falta o sobra); `self.aviso` es un `QLabel`, y `self.boton_aceptar`, el `QPushButton` «Aceptar». En la ventana, `self.pesos` es un `Pesos`; `dialogo.exec()` devuelve un `int` (1 si se ha aceptado, 0 si no), y `actualizar_resumen()` no recibe ni devuelve nada.

```python
    def pesos(self):
        """Los pesos que hay escritos ahora en el diálogo."""
        return Pesos(*(self.campos[categoria].value() for categoria in CATEGORIAS))

    def comprobar(self):
        # El modelo dice si son válidos y qué falta: el diálogo solo lo muestra
        pesos = self.pesos()
        self.aviso.setText(pesos.aviso)
        self.boton_aceptar.setEnabled(pesos.validos)
```

```python
    def cambiar_pesos(self):
        dialogo = DialogoPesos(self.pesos, self)
        # exec() abre el diálogo y espera a que se cierre: True si se ha aceptado
        if not dialogo.exec():
            return                              # Cancelar: no cambia nada
        self.pesos = dialogo.pesos()
        self.actualizar_resumen()
```

- a) ¿Cuándo se ejecuta `comprobar`? En el diálogo, con Docente al 50 %, Materiales al 30 % y Clases al 30 %, ¿qué dice el aviso y cómo está «Aceptar»? ¿Y con 30, 30 y 30?
- b) ¿Por qué la regla de que los pesos sumen 100 está en `Pesos`, en `modelo.py`, y no en el diálogo?
- c) ¿Qué hace el `*` de `Pesos(*(...))`?
- d) ¿Qué pasa con los pesos de la ventana si se pulsa «Cancelar», y por qué?

**Respuesta.**

- a) Cada vez que cambia uno de los tres campos (`valueChanged`), y una vez al abrir el diálogo, desde el `__init__`. Con 50, 30 y 30, el aviso dice «Sobran 10 puntos: la suma pasa de 100 %» y «Aceptar» está desactivado; con 30, 30 y 30, «Faltan 10 puntos para llegar a 100 %», también desactivado. Con 40, 30 y 30 el aviso queda vacío y «Aceptar» se activa. No se puede aceptar unos pesos que no valen, y el aviso dice cómo arreglarlo.
- b) Es una regla de los datos, no de la pantalla: por capas, el modelo dice qué es válido y la ventana o el diálogo solo lo enseñan. Así la regla está en un solo sitio, se puede usar desde cualquier parte y se prueba sin abrir ninguna ventana.
- c) Reparte los tres valores, uno por categoría y en el orden de `CATEGORIAS`, en los tres datos de `Pesos`: equivale a `Pesos(docente, materiales, clases)`.
- d) No cambian: con «Cancelar», `exec()` devuelve 0, `not dialogo.exec()` es verdadero y `cambiar_pesos` termina con `return`, antes de leer los pesos del diálogo.

([semana 5](../proyectos/valora/guia.md#semana-5--la-ventana-principal-el-diálogo-de-pesos-y-el-estilo); [A24, paso 4](actividades/A24-menus-dialogos-y-ventanas.md#paso-4--un-diálogo-propio); [UD2, apartado 6](apuntes.md#6-diálogos-y-validación) y [apartado 17](apuntes.md#17-una-aplicación-por-capas-quién-importa-a-quién-y-la-interfaz-de-un-módulo).)

**12.** De la [semana 8](../proyectos/valora/guia.md#semana-8--la-ventana-en-qt-designer) de valora: el principio de `__init__`, de `ventana.py`, y una línea de `ui_ventana.py`, el archivo que genera `pyside6-uic ventana.ui -o ui_ventana.py`. `Ui_VentanaPrincipal` es la clase generada, y su método `setupUi(VentanaPrincipal)` recibe la ventana, un `QMainWindow`, y crea en ella todos los controles de `ventana.ui`; `retranslateUi`, también generado, pone sus textos.

```python
        # El diseño: setupUi crea en self.ui cada control de ventana.ui, con su objectName
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)
```

```python
        VentanaPrincipal.setWindowTitle(QCoreApplication.translate("VentanaPrincipal", u"valora", None))
```

En una copia recién hecha de la semana 8, cambia en esa línea de `ui_ventana.py` el texto `u"valora"` por `u"valora 2"`. Ejecuta `python main.py` y mira el título de la ventana. Ciérrala, regenera el archivo con `pyside6-uic ventana.ui -o ui_ventana.py` y vuelve a ejecutarlo.

- a) ¿Qué título tiene la ventana cada vez, y por qué?
- b) ¿Dónde se cambia, entonces, el título de la ventana?
- c) ¿Por qué la lógica (las conexiones y los métodos) va en `ventana.py` y no en `ui_ventana.py`? ¿De dónde salen nombres como `self.ui.btnGuardar`?

**Respuesta.**

- a) La primera vez, «valora 2»: `ui_ventana.py` es Python, y se ejecuta tal como está. Después de regenerarlo, otra vez «valora»: `pyside6-uic` escribe `ui_ventana.py` entero a partir de `ventana.ui`, y el cambio hecho a mano se pierde (al probarlo, el archivo regenerado es idéntico al de la plantilla).
- b) En Qt Designer: la propiedad `windowTitle` de la ventana, en `ventana.ui`. Después se guarda y se regenera `ui_ventana.py`. El archivo generado no se edita nunca.
- c) Porque `ui_ventana.py` se regenera entero después de cada cambio en Designer, y todo lo escrito en él se perdería. `ventana.py` no se regenera nunca: crea `self.ui`, llama a `setupUi(self)` y conecta las señales. Los nombres son el `objectName` de cada control en Designer; un prefijo dice qué es: `btn` botón, `spn` *spin box*, `lbl` etiqueta.

([semana 8](../proyectos/valora/guia.md#semana-8--la-ventana-en-qt-designer); [A26, paso 4](actividades/A26-qt-designer.md#paso-4--el-ui-es-xml-y-pyside6-uic-lo-convierte-en-python) y [paso 6](actividades/A26-qt-designer.md#paso-6--cambiar-el-diseño-sin-perder-lo-propio); [UD2, apartado 26](apuntes.md#26-el-archivo-ui-por-dentro-y-la-clase-propia).)

**13.** De la [semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas) de valora, la tabla: `crear_tabla` y `mostrar_tabla`, de `ventana.py`. `self.modelo_tabla` es un `QStandardItemModel`; `self.proxy`, un `QSortFilterProxyModel`; `self.ui.tblValoraciones`, el `QTableView` de Designer; `valoras` es una lista de `Valora`, y `valora.nota(categoria)` recibe un `str` y devuelve un `int`; `celda` es un `QStandardItem`, y `fila`, una lista de ellos.

```python
    def crear_tabla(self):
        # Model/View: el modelo guarda las filas; la tabla de Designer solo las dibuja
        self.modelo_tabla = QStandardItemModel(0, 4, self)
        self.modelo_tabla.setHorizontalHeaderLabels(["Nº", "Docente", "Materiales", "Clases"])
        # El proxy, entre el modelo y la vista, ordena sin tocar el modelo
        self.proxy = QSortFilterProxyModel(self)
        self.proxy.setSourceModel(self.modelo_tabla)
        self.ui.tblValoraciones.setModel(self.proxy)
        # Un clic en una cabecera ordena por esa columna; al abrir (-1), en el orden del modelo
        self.ui.tblValoraciones.setSortingEnabled(True)
        self.ui.tblValoraciones.sortByColumn(-1, Qt.SortOrder.AscendingOrder)
```

```python
    def mostrar_tabla(self, valoras):
        # Se vacía y se vuelve a llenar: la tabla enseña siempre lo que hay guardado
        self.modelo_tabla.setRowCount(0)
        for numero, valora in enumerate(valoras, start=1):
            datos = [numero] + [valora.nota(categoria) for categoria in CATEGORIAS]
            fila = []
            for dato in datos:
                celda = QStandardItem()
                # El dato tal cual, como número: se ordena como número (el 2 antes que el 12)
                celda.setData(dato, Qt.ItemDataRole.DisplayRole)
                fila.append(celda)
            self.modelo_tabla.appendRow(fila)
```

En una copia recién hecha de la semana 9, borra la línea `self.modelo_tabla.setRowCount(0)`. Ejecuta `python main.py` y guarda dos valoraciones: 4, 3 y 5, y después 2, 5 y 4. Copia las filas de la tabla y lo que dice el resumen. Después, cierra valora y vuelve a abrirla.

- a) ¿Qué filas tiene la tabla después de la segunda valoración, y por qué? ¿Y al volver a abrir valora?
- b) ¿Por qué cada celda guarda el dato con `setData(dato, Qt.ItemDataRole.DisplayRole)`, como número, y no como texto?
- c) ¿Para qué está el proxy, y qué quiere decir el `-1` de `sortByColumn`?

**Respuesta.**

Después de la primera valoración, la tabla tiene una fila: 1, 4, 3, 5. Después de la segunda, tres:

| Nº | Docente | Materiales | Clases |
|---|---|---|---|
| 1 | 4 | 3 | 5 |
| 1 | 4 | 3 | 5 |
| 2 | 2 | 5 | 4 |

y el resumen dice «2 valoraciones». Al volver a abrir valora, la tabla tiene dos filas, las correctas: 1, 4, 3, 5 y 2, 2, 5, 4.

- a) `actualizar_resumen` llama a `mostrar_tabla` con **todas** las valoraciones guardadas cada vez que se guarda una. Sin vaciar antes el modelo, las filas nuevas se añaden detrás de las que ya había: la primera valoración aparece dos veces, y la tabla ya no dice lo mismo que el resumen. La base de datos está bien: al volver a abrir, la tabla se llena una sola vez y enseña las dos.
- b) Así la tabla los ordena como números: el 2 antes que el 12. Como texto, se ordenarían letra a letra, y «12» iría antes que «2».
- c) El proxy está entre el modelo y la vista, y ordena sin tocar el modelo: al hacer clic en una cabecera cambia el orden en que la vista enseña las filas, pero el modelo sigue en el orden en que se guardaron. Al activar `setSortingEnabled`, Qt ordenaría ya por la columna 0; la columna `-1` quiere decir «sin ordenar», así que al abrir se ve el orden del modelo.

([semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas); [A27, paso 1](actividades/A27-model-view.md#paso-1--el-modelo-y-la-vista) y [paso 2](actividades/A27-model-view.md#paso-2--ordenar-con-el-proxy); [UD2, apartado 8](apuntes.md#8-modelview).)

## Cuestiones sobre los apuntes

**14.** Con [«Proxy, filtros y `mapToSource`»](apuntes.md#proxy-filtros-y-maptosource), del apartado 8 de los apuntes, y [A27, paso 4](actividades/A27-model-view.md#paso-4--la-fila-de-la-vista-y-la-del-modelo): `mostrar_seleccion`, de `ventana.py`. `filas` es una lista de `QModelIndex`; `indice_vista` e `indice_modelo` son `QModelIndex`, y `row()` devuelve un `int`; `self.proxy.mapToSource` recibe un `QModelIndex` del proxy y devuelve el del modelo; `self.modelo.item(fila, columna)` recibe dos `int` y devuelve un `QStandardItem`.

```python
        # La fila seleccionada es del proxy; mapToSource la traduce a la del modelo
        indice_vista = filas[0]
        indice_modelo = self.proxy.mapToSource(indice_vista)
        producto = self.modelo.item(indice_modelo.row(), 0).text()
```

- a) En A27, ¿qué es el modelo, qué es el proxy y qué es la vista, y cuál de los tres guarda los datos?
- b) Con la tabla ordenada por «Unidades», de menos a más, se selecciona la primera fila. La etiqueta dice «Fila 0 de la vista = fila 4 del modelo: Portátil, 2 unidades». ¿Por qué no coinciden los dos números?
- c) ¿Qué producto saldría si se usara `self.modelo.item(indice_vista.row(), 0)`, sin `mapToSource`?

**Respuesta.**

- a) El modelo, un `QStandardItemModel`, guarda los datos: una fila por producto, en el orden de `PRODUCTOS`. El proxy, un `QSortFilterProxyModel`, se pone entre el modelo y la vista: filtra y ordena sin tocar el modelo. La vista, un `QTableView`, solo dibuja lo que le da el proxy. Solo el modelo guarda los datos.
- b) La vista cuenta las filas en el orden que enseña, después de ordenar o filtrar; el modelo las tiene en su orden de siempre. Portátil es la primera de la vista, porque tiene menos unidades (2), y la quinta del modelo (fila 4, contando desde 0). `mapToSource` traduce la una a la otra.
- c) El de la fila 0 del modelo: Teclado, que no es el seleccionado. Sin traducir, el número de fila de la vista se usa en el modelo, y en cuanto se ordena o se filtra se lee un producto equivocado. En valora, la tabla de la semana 9 tiene las mismas tres piezas: modelo, proxy y vista.

([A27, paso 4](actividades/A27-model-view.md#paso-4--la-fila-de-la-vista-y-la-del-modelo); [UD2, apartado 8](apuntes.md#8-modelview) y [«Proxy, filtros y `mapToSource`»](apuntes.md#proxy-filtros-y-maptosource).)

**15.** Con el [apartado 17 de los apuntes](apuntes.md#17-una-aplicación-por-capas-quién-importa-a-quién-y-la-interfaz-de-un-módulo), sobre las capas, y la [semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas) de valora: el principio de cada uno de sus tres archivos. `resumir(valoras, pesos)` recibe una lista de `Valora` y un `Pesos` y devuelve un `Resumen`, con los textos ya calculados; `almacen.leer_valoras()` devuelve una lista de `Valora`, y `almacen.guardar_valora(valora)` recibe una `Valora` y no devuelve nada.

```python
"""El modelo de valora: qué es una valoración, qué son los pesos y todos los cálculos.

No usa Qt ni SQL: solo Python. La ventana le pide el resumen ya calculado y lo copia.
"""
from dataclasses import dataclass
```

```python
"""El almacén de valora: guarda y lee las valoraciones en SQLite.

Aquí está todo el SQL. No usa Qt: la ventana le pide lo que necesita y no sabe cómo se guarda.
"""
import sqlite3
from pathlib import Path

from modelo import Valora
```

```python
import almacen
from modelo import CATEGORIAS, NOMBRES, Pesos, Valora, resumir
```

- a) ¿Quién importa a quién? ¿Por qué el modelo no importa a nadie?
- b) ¿En qué archivo habría que cambiar algo si la nota global se calculara de otra forma? ¿Y si las valoraciones se guardaran en otro sitio, en lugar de SQLite? ¿Cambiaría la ventana en alguno de los dos casos?
- c) ¿Qué ventaja tiene que el modelo no use Qt ni SQL a la hora de probarlo?

**Respuesta.**

- a) La ventana importa el almacén y el modelo; el almacén importa el modelo (para crear las `Valora` a partir de las filas); el modelo no importa a nadie. Es la capa de abajo: dice qué es una valoración, qué son los pesos y cómo se calcula todo, y no necesita saber ni cómo se guarda ni cómo se enseña.
- b) La nota global, solo en `modelo.py` (en `nota_global`). El sitio donde se guardan, solo en `almacen.py`, mientras `leer_valoras` y `guardar_valora` sigan recibiendo y devolviendo lo mismo. La ventana no cambia en ninguno de los dos casos: solo usa lo que le dan los otros dos por su interfaz, y no tiene SQL ni cálculos.
- c) Se prueba con Python solo, sin abrir ventanas ni crear una base de datos: se le dan unas `Valora` y unos `Pesos` y se mira el resultado.

([semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas); [UD2, apartado 17](apuntes.md#17-una-aplicación-por-capas-quién-importa-a-quién-y-la-interfaz-de-un-módulo) y [«Organizar la aplicación»](apuntes.md#organizar-la-aplicación-capas-lista-recargada-y-dataclass).)

**16.** Con el [apartado 26 de los apuntes](apuntes.md#26-el-archivo-ui-por-dentro-y-la-clase-propia), sobre el archivo `.ui` y la clase propia, y [A26, paso 5](actividades/A26-qt-designer.md#paso-5--la-lógica-en-su-clase): `ventana.py` del conversor. `Ui_Conversor` es la clase que genera `pyside6-uic conversor.ui -o ui_conversor.py`, y `setupUi` recibe la ventana, un `QWidget`; `self.ui.spnCelsius` es un `QDoubleSpinBox`, y `value()` devuelve un `float`; `self.ui.cmbEscala`, un `QComboBox`; `self.ui.btnConvertir`, un `QPushButton`, y `self.ui.lblResultado`, un `QLabel`.

```python
class VentanaConversor(QWidget):
    def __init__(self):
        super().__init__()
        # El diseño: setupUi crea en self.ui cada control, con su objectName
        self.ui = Ui_Conversor()
        self.ui.setupUi(self)
        # La lógica va aquí, y no en ui_conversor.py, que se regenera entero
        self.ui.btnConvertir.clicked.connect(self.convertir)

    def convertir(self):
        celsius = self.ui.spnCelsius.value()
        if self.ui.cmbEscala.currentText() == "Kelvin":
            self.ui.lblResultado.setText(f"{celsius + 273.15:.2f} K")
        else:
            self.ui.lblResultado.setText(f"{celsius * 9 / 5 + 32:.1f} °F")
```

- a) ¿Qué hay dentro de `conversor.ui`, qué hace `pyside6-uic` con él y qué hace `setupUi(self)`?
- b) Con 0 y «Kelvin», ¿qué escribe `convertir` en la etiqueta?
- c) Si en Designer se cambiara el `objectName` del botón de `btnConvertir` a `btnCalcular`, se guardara y se regenerara `ui_conversor.py` sin tocar `ventana.py`, ¿qué pasaría al ejecutar `python main.py`, y por qué?

**Respuesta.**

- a) `conversor.ui` es XML: la descripción de cada control (su clase, su `objectName` y sus propiedades) y de sus layouts, tal como se dibujaron en Designer. `pyside6-uic` lo convierte en Python, `ui_conversor.py`, con la clase `Ui_Conversor`. `setupUi(self)` crea en la ventana todos esos controles, con sus layouts, y los guarda en `self.ui` con su `objectName`: por eso el botón es `self.ui.btnConvertir`.
- b) «273.15 K»: con «Kelvin» se suma 273.15 a los grados Celsius y se escribe con dos decimales.
- c) La ventana no se abre, y el error termina así:

  ```
  AttributeError: 'Ui_Conversor' object has no attribute 'btnConvertir'
  ```

  `setupUi` ya crea el botón como `self.ui.btnCalcular`, pero `ventana.py`, que no se regenera, sigue usando el nombre antiguo. El `objectName` es el nombre del control en el código: cambiarlo en Designer obliga a cambiarlo también en la lógica.

([A26, paso 4](actividades/A26-qt-designer.md#paso-4--el-ui-es-xml-y-pyside6-uic-lo-convierte-en-python), [paso 5](actividades/A26-qt-designer.md#paso-5--la-lógica-en-su-clase) y [paso 6](actividades/A26-qt-designer.md#paso-6--cambiar-el-diseño-sin-perder-lo-propio); [UD2, apartado 26](apuntes.md#26-el-archivo-ui-por-dentro-y-la-clase-propia).)
