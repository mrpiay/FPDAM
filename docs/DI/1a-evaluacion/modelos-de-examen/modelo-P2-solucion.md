# DI · Modelo de examen del P2 · soluciones

El modelo de examen sin soluciones: [modelo de examen del P2](modelo-P2.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae el trozo de código o de diseño al que se refiere. No hay que escribir código.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

---

**1.** Las líneas de la izquierda son de `ui_conversor.py`, generado con `pyside6-uic conversor.ui -o ui_conversor.py`. `Conversor` es la ventana (un `QWidget`) que recibe `setupUi`; `self.lblCelsius` es un `QLabel`, `self.spnCelsius` un `QDoubleSpinBox` y `self.btnConvertir` un `QPushButton`. Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `class Ui_Conversor(object):` | a | Con `Tab`, desde el número se pasa al botón |
| 2 | `self.lblCelsius.setBuddy(self.spnCelsius)` | b | Pone los textos, aparte, para poder cambiar de idioma |
| 3 | `QWidget.setTabOrder(self.spnCelsius, self.btnConvertir)` | c | La clase generada; su nombre sale del `objectName` de la ventana |
| 4 | `def retranslateUi(self, Conversor):` | d | Conecta el botón con `convertir`, para que calcule al pulsarlo |
| | | e | `Alt` + la letra con `&` de la etiqueta lleva el foco al número |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `setupUi` crea cada control con su padre y su `objectName`, lo mete en su layout y une los *buddies* y el orden de tabulación; `retranslateUi` pone los textos. La conexión del botón **no** está en el archivo generado: es lógica, y va en `ventana.py`, que no se regenera nunca. *(En la actividad: [A26, paso 4](../UD2-pyside6-y-qt-designer/actividades/A26-qt-designer.md#paso-4--el-ui-es-xml-y-pyside6-uic-lo-convierte-en-python).)*

**2.** La primera línea es de `retranslateUi`, en `ui_conversor.py`, y lo demás, de `ventana.py`; `celsius` es un `float`. Si en `ui_conversor.py` se cambia `u"Sin calcular"` por `u"Pulsa el botón"` y después se regenera con `pyside6-uic`, la etiqueta sigue diciendo «Pulsa el botón», igual que `convertir` sigue igual.

```python
        self.lblResultado.setText(QCoreApplication.translate("Conversor", u"Sin calcular", None))

    def convertir(self):
        celsius = self.ui.spnCelsius.value()
        self.ui.lblResultado.setText(f"{celsius * 9 / 5 + 32:.1f} °F")
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `pyside6-uic` **sobrescribe entero** `ui_conversor.py`: al regenerar, la etiqueta vuelve a decir «Sin calcular», lo que dice `conversor.ui`. Lo dice su cabecera: *All changes made in this file will be lost when recompiling UI file!* `convertir`, en cambio, está en `ventana.py`, que no se regenera, y sigue igual. Los cambios del diseño, en Designer; la lógica, en `ventana.py`. *(En la actividad: [A26, paso 6](../UD2-pyside6-y-qt-designer/actividades/A26-qt-designer.md#paso-6--cambiar-el-diseño-sin-perder-lo-propio).)*

**3.** `self.ui` es el `Ui_VentanaPrincipal` que llena `setupUi`, y `self.spins` un `dict` de `str` a `QSpinBox`. Si en Designer se cambia el `objectName` de `spnMateriales` por `spnMat`, se guarda y se regenera `ui_ventana.py`, valora da un `AttributeError` al abrirse, porque `agrupar_controles` sigue pidiendo `self.ui.spnMateriales`.

```python
    def agrupar_controles(self):
        # Los controles de cada categoría, por su nombre interno: los bucles no repiten código
        self.spins = {
            "docente": self.ui.spnDocente,
            "materiales": self.ui.spnMateriales,
            "clases": self.ui.spnClases,
        }
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `objectName` de cada control es su nombre en el código: `setupUi` crea `self.ui.spnMat`, y ya no existe `self.ui.spnMateriales`. Por eso se eligen los nombres al dibujar, con su prefijo (`lbl`, `spn`, `btn`, `grp`, `action`), y no se cambian después sin cambiar también `ventana.py`. *(En la guía: [valora, semana 8](../proyectos/valora/guia.md#semana-8--la-ventana-en-qt-designer).)*

**4.** `self.tabla` es un `QTableView` que mira el proxy, un `QSortFilterProxyModel`. Sin la última línea, al abrir el inventario los productos saldrían ordenados por la columna 0, «Producto», de la Z a la A: Webcam, Teclado, Ratón…

```python
        # Un clic en una cabecera ordena por esa columna. Al activarlo, Qt ordena ya por la columna 0;
        # la columna -1 quiere decir «sin ordenar»: al abrir, en el orden del modelo
        self.tabla.setSortingEnabled(True)
        self.tabla.sortByColumn(-1, Qt.SortOrder.AscendingOrder)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Al activar `setSortingEnabled(True)`, Qt ordena enseguida por la columna 0, de la Z a la A. `sortByColumn(-1, …)`, con la columna -1, que quiere decir «ninguna», deja la tabla en el orden del modelo al abrir. valora hace lo mismo en `crear_tabla`, para que la tabla salga en el orden en que se guardó. *(En la actividad: [A27, paso 2](../UD2-pyside6-y-qt-designer/actividades/A27-model-view.md#paso-2--ordenar-con-el-proxy); en la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas).)*

**5.** `producto` es una tupla `(str, str, int)`, como `("Teclado", "Periféricos", 12)`, y `celda` un `QStandardItem`. Si las celdas se crearan con `QStandardItem(str(valor))`, un clic en «Unidades» las ordenaría igual: 2, 3, 4, 7, 9, 12, 25 y 40.

```python
        for producto in PRODUCTOS:
            fila = []
            for valor in producto:
                celda = QStandardItem()
                # El dato tal cual: las unidades son números, y se ordenan como números
                celda.setData(valor, Qt.ItemDataRole.DisplayRole)
                fila.append(celda)
            self.modelo.appendRow(fila)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Como texto, el proxy compara letra a letra, como en un diccionario: 12, 2, 25, 3, 4, 40, 7 y 9. `setData(valor, Qt.ItemDataRole.DisplayRole)` guarda el número como número, y así el 2 va antes que el 12. Es lo mismo que hace `mostrar_tabla` en valora con el «Nº». *(En la actividad: [A27, paso 1](../UD2-pyside6-y-qt-designer/actividades/A27-model-view.md#paso-1--el-modelo-y-la-vista).)*

**6.** En el inventario de A27, `self.modelo` es un `QStandardItemModel`, `self.proxy` un `QSortFilterProxyModel` y `self.campo_buscar` un `QLineEdit`, cuya señal `textChanged` envía el texto nuevo, un `str`. Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `self.proxy.setSourceModel(self.modelo)` | a | Borra del modelo las filas que no contienen el texto |
| 2 | `self.proxy.setFilterKeyColumn(-1)` | b | Mientras se escribe, la tabla se filtra con el texto nuevo |
| 3 | `self.campo_buscar.textChanged.connect(self.proxy.setFilterFixedString)` | c | Las filas que deja ver el proxy, ya filtradas |
| 4 | `self.proxy.rowCount()`, en `mostrar_recuento` | d | El proxy lee los datos de `self.modelo`, sin cambiarlo |
| | | e | Se busca el texto en todas las columnas del modelo |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* El proxy se pone entre el modelo y la vista: enseña una versión ordenada o filtrada **sin cambiar el modelo**. Las filas que no pasan el filtro siguen en el modelo; la vista no las recibe (la a no pasa nunca). La señal envía un `str` y `setFilterFixedString` lo recibe: se conectan directamente. `self.modelo.rowCount()` serían todas. *(En la actividad: [A27, paso 3](../UD2-pyside6-y-qt-designer/actividades/A27-model-view.md#paso-3--buscar).)*

**7.** Si se cambia el orden de estas dos líneas, `mostrar_recuento` sigue contando con el filtro nuevo: al escribir `cable`, el recuento dice «Se ven 2 de 8 productos».

```python
    def conectar_senales(self):
        # Primero filtra y después cuenta: en el orden en que se conectan
        self.campo_buscar.textChanged.connect(self.proxy.setFilterFixedString)
        self.campo_buscar.textChanged.connect(self.mostrar_recuento)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Los slots de una misma señal se ejecutan **en el orden en que se conectan**. Al revés, `mostrar_recuento` cuenta antes de que se aplique el filtro nuevo, con el anterior: al pegar `cable` de una vez, diría «Se ven 8 de 8 productos», y el recuento iría siempre un paso por detrás. *(En la actividad: [A27, paso 3](../UD2-pyside6-y-qt-designer/actividades/A27-model-view.md#paso-3--buscar).)*

**8.** `filas` es una lista de `QModelIndex`, e `indice_vista` e `indice_modelo` son `QModelIndex`. Con `monitor` escrito y la tabla ordenada por «Unidades», la primera fila de la vista es la fila 6 del modelo, «Monitor de 27 pulgadas». Si se leyera `self.modelo.item(indice_vista.row(), 0)`, sin `mapToSource`, saldría «Teclado», sin ningún error.

```python
    def mostrar_seleccion(self):
        filas = self.tabla.selectionModel().selectedRows()
        if not filas:
            self.etiqueta_seleccion.setText("Ninguna fila seleccionada")
            return
        # La fila seleccionada es del proxy; mapToSource la traduce a la del modelo
        indice_vista = filas[0]
        indice_modelo = self.proxy.mapToSource(indice_vista)
        producto = self.modelo.item(indice_modelo.row(), 0).text()
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La vista numera las filas que enseña el proxy, ya filtradas y ordenadas; el modelo, las suyas, en el orden en que se cargaron. La fila 0 de la vista es la 6 del modelo, y la fila 0 del modelo es «Teclado». Sin filtro ni orden las dos numeraciones coinciden, y por eso el error de mezclarlas no se ve al probar. *(En la actividad: [A27, paso 4](../UD2-pyside6-y-qt-designer/actividades/A27-model-view.md#paso-4--la-fila-de-la-vista-y-la-del-modelo).)*

**9.** Con este proxy y `2` escrito en el campo de búsqueda, quedan solo los dos monitores, «Monitor de 24 pulgadas» y «Monitor de 27 pulgadas».

```python
    def crear_proxy(self):
        # El proxy se pone entre el modelo y la vista: filtra y ordena sin tocar el modelo
        self.proxy = QSortFilterProxyModel(self)
        self.proxy.setSourceModel(self.modelo)
        # Sin distinguir mayúsculas («cable» encuentra «Cable») y en todas las columnas (-1)
        self.proxy.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.proxy.setFilterKeyColumn(-1)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con `setFilterKeyColumn(-1)` se busca en **todas** las columnas: quedan cinco, los dos monitores, «Portátil» (2 unidades), «Teclado» (12) y «Cable HDMI» (25). Solo los dos monitores quedarían con `setFilterKeyColumn(0)`, que busca únicamente en «Producto». *(En la actividad: [A27, paso 3 y Hazlo tú](../UD2-pyside6-y-qt-designer/actividades/A27-model-view.md#paso-3--buscar).)*

**10.** `texto` es un `str` y `self._caja` un `QLineEdit`. Si `textoCambiado` se declarara dentro de `__init__`, como `self.textoCambiado = Signal(str)`, la ventana podría conectarla igual con `self.campo.textoCambiado.connect(self._mostrar_texto)`.

```python
class CampoContador(QWidget):
    # La señal propia se declara en la clase, no en __init__: así Qt la convierte
    # en una señal de verdad de cada CampoContador, con su connect y su emit
    textoCambiado = Signal(str)

    # …

    def _al_cambiar_texto(self, texto):
        self._actualizar_contador()
        # El componente reenvía el cambio con su propia señal: fuera no se sabe
        # que dentro hay un QLineEdit
        self.textoCambiado.emit(texto)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Dentro de `__init__`, `Signal(str)` se queda en un objeto `Signal` sin conectar a nada, y `connect` da `AttributeError: 'PySide6.QtCore.Signal' object has no attribute 'connect'`. La señal propia se declara en el cuerpo de la clase, y Qt la convierte en una señal de cada objeto, con su `connect` y su `emit`. *(En la actividad: [A31, paso 3](../UD3-componentes-reutilizables/actividades/A31-un-componente-propio.md#paso-3--su-api-propiedades-método-y-señal).)*

**11.** Las líneas de la izquierda son de A31. `self._caja` es un `QLineEdit`, `evento` un `QKeyEvent` y el `Interruptor`, una etiqueta que se enciende y se apaga. Une cada línea con lo que significa.

| | Línea | | Qué significa |
|---|---|---|---|
| 1 | `class Interruptor(QLabel):` | a | Las teclas que no son `Espacio` siguen su camino hacia la ventana |
| 2 | `self._caja = QLineEdit()`, en `CampoContador._crear_piezas` | b | Ninguna tecla más llega a la ventana mientras el componente tiene el foco |
| 3 | `self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)`, en el `Interruptor` | c | Un componente por herencia: es una etiqueta, y añade su estado, su propiedad y su señal |
| 4 | `super().keyPressEvent(evento)`, en el `else` de `Interruptor.keyPressEvent` | d | Una etiqueta, que no recibía el foco, lo recibe con `Tab` y con un clic |
| | | e | Un componente por composición: una pieza interna, que quien usa el componente no toca |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* El `Interruptor` **es** una `QLabel` y amplía lo que ya hace; el `CampoContador` **junta** controles, y sus piezas empiezan por `_` porque son internas. Una `QLabel` no recibe el foco: `StrongFocus` hace que llegue con `Tab` y con un clic. Las teclas que el componente no usa se pasan a `super()` y siguen hacia la ventana (la b es lo contrario). *(En la actividad: [A31, pasos 4 y 5](../UD3-componentes-reutilizables/actividades/A31-un-componente-propio.md#paso-4--un-componente-por-herencia-y-el-ratón).)*

**12.** `interruptor` es un `Interruptor` apagado: `encendido` es `False`. `interruptor.encendido = False` lo vuelve a dibujar y emite `encendidoCambiado(False)`.

```python
    def _set_encendido(self, valor):
        if valor == self._encendido:
            return                      # sin cambios: no se avisa
        self._encendido = valor
        self._dibujar()
        self.encendidoCambiado.emit(valor)

    encendido = Property(bool, _get_encendido, _set_encendido, notify=encendidoCambiado)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `interruptor.encendido = False` ejecuta `_set_encendido(False)`, y como el valor es el mismo, termina en el `return`: no dibuja ni emite nada. El componente solo avisa cuando el dato cambia de verdad, y la prueba lo comprueba con `qtbot.assertNotEmitted`. *(En la actividad: [A31, paso 4](../UD3-componentes-reutilizables/actividades/A31-un-componente-propio.md#paso-4--un-componente-por-herencia-y-el-ratón).)*

**13.** `campo` es un `CampoContador`, cuyo setter es `_set_texto(self, valor)`, con `valor` un `str`. Esta prueba pasa aunque `_set_texto` no compare el valor nuevo con el de antes: `setText` con el mismo texto no hace que el `QLineEdit` emita `textChanged`, y sin esa señal `_al_cambiar_texto` no emite `textoCambiado`.

```python
def test_el_mismo_texto_no_vuelve_a_avisar(qtbot):
    # Valor límite: si el texto no cambia, no hay señal
    campo = crear(qtbot)
    campo.texto = "Hola"
    with qtbot.assertNotEmitted(campo.textoCambiado):
        campo.texto = "Hola"

# … (en campo_contador.py)

    def _set_texto(self, valor):
        self._caja.setText(valor)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La señal del componente llega en cadena: el setter hace `setText` en la caja, la caja emite `textChanged` y `_al_cambiar_texto` emite `textoCambiado`. Un `QLineEdit` solo emite `textChanged` si el texto cambia, así que el mismo texto otra vez no avisa. `assertNotEmitted` hace fallar la prueba si la señal se emite dentro del bloque. *(En la actividad: [A32, paso 1](../UD3-componentes-reutilizables/actividades/A32-probar-documentar-y-empaquetar.md#paso-1--las-pruebas-del-campocontador).)*

**14.** `ajustes` es un `QSettings` y `self.ui.interruptor` un `Interruptor`. Sin `type=bool`, un interruptor que se guardó apagado volvería encendido al abrir: lo guardado vuelve como el texto `"false"`, y un texto que no está vacío cuenta como verdadero.

```python
    def _restaurar_estado(self):
        ajustes = QSettings("DAM2", "componentes")
        # La segunda parte es el valor por defecto: el de la primera vez, cuando no hay nada guardado
        self.ui.campo.texto = ajustes.value("campo/texto", "")
        # type=bool: lo guardado vuelve como texto, "true" o "false", y hay que convertirlo
        self.ui.interruptor.encendido = ajustes.value("interruptor/encendido", False, type=bool)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Al volver a abrir, `value` sin tipo devuelve `'false'`, un `str` que no está vacío y cuenta como verdadero. Con `type=bool`, devuelve `False`. valora hace lo mismo con los pesos y `type=int`: sin él, volverían como `'60'`. *(En la actividad: [A32, paso 3](../UD3-componentes-reutilizables/actividades/A32-probar-documentar-y-empaquetar.md#paso-3--recordar-el-estado-con-qsettings); en la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación).)*

**15.** El `.whl` que crea `python -m build` con este `pyproject.toml` lleva también `main.py` y `ventana.py`, porque están en la misma carpeta que `pyproject.toml`.

```toml
[project]
name = "componentes-dam"
version = "0.1.0"
description = "Dos componentes para PySide6: CampoContador e Interruptor"
readme = "README.md"
requires-python = ">=3.12"
dependencies = ["PySide6-Essentials"]

[tool.setuptools]
py-modules = ["campo_contador", "interruptor"]
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Solo entra lo que se dice en `py-modules`: `campo_contador.py` e `interruptor.py`, y la carpeta `componentes_dam-0.1.0.dist-info`. Ni `main.py` ni `ventana.py` ni las pruebas van en el paquete; por eso un componente no puede importar nada de la aplicación. `dependencies` dice qué instala `pip` con él. *(En la actividad: [A32, paso 5](../UD3-componentes-reutilizables/actividades/A32-probar-documentar-y-empaquetar.md#paso-5--empaquetar-los-componentes).)*

**16.** El primer método es de `SelectorNota` y el segundo, de la ventana de valora; `evento` es un `QKeyEvent` y `tecla`, un `int`. Si en el selector la última línea, `super().keyPressEvent(evento)`, se cambia por `pass`, `Intro` en las estrellas deja de guardar, y la prueba `test_intro_en_las_estrellas_guarda` falla.

```python
    def keyPressEvent(self, evento):
        tecla = evento.key()
        if Qt.Key.Key_1 <= tecla <= Qt.Key.Key_5:
            self._set_nota(tecla - Qt.Key.Key_0)
        elif tecla == Qt.Key.Key_Right:
            self._set_nota(max(1, self._nota + 1))
        elif tecla == Qt.Key.Key_Left:
            self._set_nota(max(1, self._nota - 1))
        else:
            super().keyPressEvent(evento)   # las demás teclas (Intro…) siguen hacia la ventana

    # … (en ventana.py)

    def keyPressEvent(self, evento):
        if evento.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.guardar()
        else:
            super().keyPressEvent(evento)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El selector no usa `Intro`: lo pasa a `super()`, y el evento sigue hacia el padre hasta llegar al `keyPressEvent` de la ventana, que guarda. Con `pass`, el evento se queda en el selector. Es la regresión a propósito de la semana 12: `python -m pytest` da `1 failed, 27 passed`, y la que falla es `test_intro_en_las_estrellas_guarda`. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas) y [semana 12](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos).)*

**17.** Con el mismo `keyPressEvent` de `SelectorNota` y `self._nota` un `int`: sin nota (0), la flecha izquierda deja la nota en 0, porque no hay ninguna estrella que quitar.

```python
        elif tecla == Qt.Key.Key_Left:
            self._set_nota(max(1, self._nota - 1))

    # …

    def _set_nota(self, valor):
        valor = max(0, min(5, valor))       # siempre entre 0 y 5
        if valor == self._nota:
            return                          # sin cambios: no se redibuja ni se avisa
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `max(1, 0 - 1)` es 1: la flecha izquierda nunca baja de 1, así que desde «sin nota» pone un 1 y emite `notaCambiada(1)`. Lo mismo hace la flecha derecha desde 0. Solo `limpiar()` vuelve a 0. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas).)*

**18.** Las líneas de la izquierda son de las pruebas de valora (semana 10). `qtbot` es la *fixture* de pytest-qt, `selector` un `SelectorNota`, `VALORAS` una lista de `Valora` y `nota_global(valoras, pesos)` devuelve un `float`. Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `qtbot.addWidget(selector)` | a | La prueba falla si la señal se emite dentro del bloque |
| 2 | `with qtbot.waitSignal(selector.notaCambiada, timeout=1000) as espera:` | b | Hace clic en la cuarta estrella del selector |
| 3 | `with qtbot.assertNotEmitted(selector.notaCambiada):` | c | Compara con un margen mínimo, porque con decimales el ordenador no da exactamente 3.7 |
| 4 | `assert nota_global(VALORAS, Pesos(40, 30, 30)) == pytest.approx(3.7)` | d | Cierra el selector al terminar la prueba, y la siguiente empieza con uno nuevo |
| | | e | Espera, como mucho un segundo, a que la señal llegue dentro del bloque; `espera.args` guarda sus valores |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* `addWidget` hace que cada prueba empiece con un selector nuevo. `waitSignal` comprueba que la señal llega y con qué valor; `assertNotEmitted` es lo contrario, y sirve para los valores límite. Con decimales, `==` fallaría por una diferencia mínima; `pytest.approx` lo evita. El clic lo hace `qtbot.mouseClick`. *(En la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación).)*

**19.** `ajustes` es un `QSettings` y `por_defecto` un `Pesos`. La primera vez que se abre valora no hay nada guardado: `value` devuelve el valor por defecto de cada peso, y `self.pesos` queda en 40, 30 y 30.

```python
    def restaurar_ajustes(self):
        ajustes = abrir_ajustes()
        # La primera vez no hay nada guardado: value devuelve el valor por defecto
        geometria = ajustes.value("ventana/geometria")
        if geometria is not None:
            self.restoreGeometry(geometria)
        # type=int: lo guardado puede volver como texto, y los pesos son números
        por_defecto = Pesos()                   # 40, 30 y 30, los de partida
        self.pesos = Pesos(*(ajustes.value(f"pesos/{categoria}", por_defecto.peso(categoria), type=int)
                             for categoria in CATEGORIAS))
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El segundo parámetro de `value` es el valor por defecto, el de la primera vez: `por_defecto.peso(categoria)`, 40, 30 y 30. Los pesos se guardan en `closeEvent`, al cerrar, y desde entonces `value` devuelve lo guardado; `type=int` asegura que vuelven como números. *(En la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación).)*

**20.** `gesto` es un `str` o `None`, `self._repeticiones` un `int`, `UMBRAL` es 0.6 y `CONFIRMAR`, 5. Con el pulgar arriba mantenido 30 fotogramas seguidos (dos segundos), el detector emite `gestoDetectado("Thumb_Up")` seis veces, una cada 5 fotogramas.

```python
    def _procesar(self, gesto):
        """Emite el gesto solo cuando se repite CONFIRMAR fotogramas y es distinto del anterior."""
        if gesto == self._candidato:
            self._repeticiones += 1
        else:
            self._candidato, self._repeticiones = gesto, 1
        if self._repeticiones == self.CONFIRMAR:
            if gesto is not None and gesto != self._ultimo:
                self.gestoDetectado.emit(gesto)
            self._ultimo = gesto
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Lo emite **una vez**: `_repeticiones` solo vale 5 en el quinto fotograma, y después sigue creciendo. Para repetirlo hay que bajar la mano: `None` durante 5 fotogramas pone `_ultimo` a `None`, y el gesto vuelve a ser distinto del anterior. Es la prueba `test_mantener_el_gesto_cuenta_una_sola_vez`. *(En la guía: [valora, semana 11](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano).)*

**21.** `categoria` es un `str`, `CATEGORIAS` la tupla `("docente", "materiales", "clases")` y `selector` un `SelectorNota`. Con el foco en las estrellas de clases, el gesto victoria lleva el foco a las de docente, y la barra de estado dice «Victoria: Docente, sin nota» si docente no tiene nota.

```python
        elif gesto == "Victory":
            # La categoría siguiente; después de la última, vuelve a la primera (%)
            categoria = CATEGORIAS[(CATEGORIAS.index(categoria) + 1) % len(CATEGORIAS)]
            selector = self.selectores[categoria]
            selector.setFocus()

        # …

        # Lo que ha entendido la aplicación, para que se vea que el gesto ha llegado
        nota = f"{selector.nota} de 5" if selector.nota else "sin nota"
        self.ui.statusbar.showMessage(f"{gestos.NOMBRES[gesto].capitalize()}: {NOMBRES[categoria]}, {nota}", 3000)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `CATEGORIAS.index("clases")` es 2, y `(2 + 1) % 3` es 0: vuelve a docente. `gestos.NOMBRES["Victory"]` es «victoria», que `capitalize()` escribe con mayúscula, y con la nota 0 el mensaje dice «sin nota». La barra de estado dice qué ha entendido la aplicación: es la retroalimentación de una interfaz natural. *(En la guía: [valora, semana 11](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano).)*

**22.** En la ventana de A41, `self.UMBRAL` es 0.8, `clase` un `str`, `confianza` un `float` de 0 a 1, `self.resultado` un `QLabel` y `self.lista` un `QListWidget`. Con una confianza de 0.75, no cambian ni el texto de `self.resultado` ni la fila elegida de `self.lista`.

```python
    def procesar(self, imagen):
        """Muestra la imagen y, si el modelo está seguro, marca en la lista la clase que ve."""
        self.mostrar(imagen)
        clase, confianza = modelo.clasificar(self.red, self.clases, imagen)
        self.resultado.setText(f"Modelo: {clase} ({confianza:.2f})")
        if confianza >= self.UMBRAL:
            self.lista.setCurrentRow(self.clases.index(clase))
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El texto de `self.resultado` cambia **siempre**, con lo que ve el modelo y su confianza («Modelo: Bolígrafo (0.75)»); el umbral solo decide si la lista marca esa clase. Con 0.75 < 0.8, la lista no cambia. *(En la actividad: [A41, paso 7](../UD4-interfaces-naturales/actividades/A41-teachable-machine.md#paso-7--el-modelo-en-la-ventana).)*

**23.** `resultado` es un `str` con el JSON de un resultado de Vosk y `ORDENES` la lista `["rojo", "verde", "azul"]`. `ordenes_en('{"text" : "rojo [unk] azul"}')` devuelve `["rojo", "azul"]`: «[unk]», que recoge lo que no es una orden, se descarta.

```python
def ordenes_en(resultado):
    """Las órdenes que hay en un resultado de Vosk, un texto JSON como '{"text" : "rojo"}'."""
    texto = json.loads(resultado)["text"]
    return [palabra for palabra in texto.split() if palabra in ORDENES]
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `json.loads` convierte el texto en un diccionario, y `["text"]` es `"rojo [unk] azul"`. `split()` lo parte en tres palabras, y solo quedan las que están en `ORDENES`, en el orden en que se dijeron. La gramática del reconocedor, `ORDENES + ["[unk]"]`, hace que todo lo que no es una orden salga como «[unk]». *(En la actividad: [A43, paso 3](../UD4-interfaces-naturales/actividades/A43-la-voz.md#paso-3--las-órdenes-de-la-grabación).)*

**24.** Cada línea es de una actividad de la UD4: `imagen` es una imagen de OpenCV (un `numpy.ndarray` en BGR), `modelo` un `vosk.Model`, `frecuencia` un `int`, `gramatica` un `str` con las órdenes y `"[unk]"`, y `puntos`, una lista con tres puntos `(x, y)`: el hombro, el codo y la muñeca. Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `cv2.dnn.blobFromImage(imagen, 1 / 127.5, (TAMANO, TAMANO), (127.5, 127.5, 127.5), swapRB=True, crop=True)`, en A41 | a | Los grados del codo, de 0 a 180 |
| 2 | `vosk.KaldiRecognizer(modelo, frecuencia, gramatica)`, en A43 | b | Encuentra los marcadores impresos de la imagen: sus esquinas y sus números |
| 3 | `DETECTOR.detectMarkers(imagen)`, en A45 | c | Prepara la imagen como las muestras del entrenamiento: el cuadrado del centro, de 224 × 224, en RGB y con valores de -1 a 1 |
| 4 | `angulo(*puntos)`, en A44 | d | Reconoce el gesto de la mano y su confianza |
| | | e | Un reconocedor que solo busca unas palabras; todo lo demás sale como «desconocido» |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* El modelo de Teachable Machine espera las imágenes como las de su entrenamiento, y `blobFromImage` las prepara. Con una gramática, Vosk solo elige entre las órdenes y «[unk]». ArUco encuentra los marcadores de su diccionario y da sus cuatro esquinas. `angulo` calcula el ángulo en el codo entre los segmentos hacia el hombro y hacia la muñeca. Los gestos de la mano los reconoce MediaPipe, en A42. *(En las actividades: [A41](../UD4-interfaces-naturales/actividades/A41-teachable-machine.md), [A43](../UD4-interfaces-naturales/actividades/A43-la-voz.md), [A44](../UD4-interfaces-naturales/actividades/A44-el-cuerpo.md) y [A45](../UD4-interfaces-naturales/actividades/A45-realidad-aumentada.md).)*

**25.** `grados` es un `float`, `self.repeticiones` un `int` y `self.doblado` un `bool`. Con los ángulos 170, 95, 89, 91, 88, 92 y 170 (una sola flexión, poco marcada), `repeticiones` termina en 2.

```python
class Contador:
    """Cuenta repeticiones: una cada vez que el codo pasa de doblado a estirado."""

    UMBRAL = 90             # grados: por debajo, el codo está doblado

    def __init__(self):
        self.repeticiones = 0
        self.doblado = False

    def actualizar(self, grados):
        doblado = grados < self.UMBRAL
        if self.doblado and not doblado:        # cambio de estado: de doblado a estirado
            self.repeticiones += 1
        self.doblado = doblado
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con 89 pasa a doblado y con 91 vuelve a estirado (suma 1); con 88, doblado otra vez, y con 92, estirado (suma otra). Cerca del umbral, el ángulo baila unos grados de una imagen a otra, y con un solo umbral cada baile cuenta. Con dos umbrales, 70 y 110 (histéresis), contaría 0. *(En la actividad: [A44, Hazlo tú y Más práctica](../UD4-interfaces-naturales/actividades/A44-el-cuerpo.md#hazlo-tú).)*
