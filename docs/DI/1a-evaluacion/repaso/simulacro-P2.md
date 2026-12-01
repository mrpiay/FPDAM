# DI · Repaso · simulacro del P2

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares ni del resto del examen.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.
- Para practicar más, el [banco de preguntas](banco-preguntas.md), con sus [soluciones](banco-preguntas-solucion.md).

---

**1.** Si se quitara la segunda línea, Tab en la descripción pasaría el foco al control siguiente.

```python
self.txtDescripcion = QTextEdit()
self.txtDescripcion.setTabChangesFocus(True)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sin ella, un `QTextEdit` **escribe un tabulador** en el texto: con Tab no se podría salir del campo, y quien usa solo el **teclado** se quedaría atascado. *(En los apuntes: [UD2, apartado 3](../UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts).)*

**2.** Une cada cosa que se quiere conseguir con cómo se hace en Qt.

| | Qué se quiere | | Cómo se hace |
|---|---|---|---|
| 1 | Hacer algo cuando se pulsa un botón | a | Sobrescribir `keyPressEvent` en la clase del componente |
| 2 | Preguntar «¿Salir sin guardar?» al cerrar la ventana | b | Declarar una `Signal` en el cuerpo de la clase y emitirla |
| 3 | Que un componente propio avise a la ventana de que ha cambiado | c | Conectar la señal `clicked` con un método |
| 4 | Que las flechas suban y bajen la nota de un selector | d | Conectar `closeEvent` con un método usando `connect` |
| | | e | Sobrescribir `closeEvent` en la clase de la ventana |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Pulsar un botón llega como una **señal**, `clicked`, y se **conecta**. Cerrar la ventana y pulsar una tecla llegan como **eventos**, que se tratan **sobrescribiendo** el método de nombre fijo y no se conectan: por eso la d no vale. Un componente avisa a la ventana con una **señal propia**. *(En los apuntes: [UD2, apartado 4, «Señales, slots y eventos, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso) y [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**3.** Un botón que se añade a mano en el archivo generado por `pyside6-uic` se conserva al regenerarlo tras cambiar el diseño en Qt Designer.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `pyside6-uic` **regenera el archivo entero** a partir del `.ui`, y lo escrito a mano se pierde. Los controles se añaden en Qt Designer, y la lógica va en la **clase propia** de la ventana. *(En los apuntes: [UD2, apartado 3, «Construir la interfaz: controles, layouts, Qt Designer y hojas de estilo»](../UD2-pyside6-y-qt-designer/apuntes.md#construir-la-interfaz-controles-layouts-qt-designer-y-hojas-de-estilo).)*

**4.** Con esta validación, un título de 101 letras con dos espacios detrás (103 caracteres) se rechaza por largo.

```python
titulo = self.txtTitulo.text().strip()
if not titulo:
    ...   # avisa y return
if len(titulo) > 100:
    ...   # avisa y return
self.accept()
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `strip()` quita los dos espacios **antes de medir**, pero quedan 101 caracteres, más de 100, y se rechaza. `strip()` solo quita los espacios del principio y del final, nunca letras. *(En los apuntes: [UD2, apartado 6, «Diálogos y validación, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#diálogos-y-validación-paso-a-paso).)*

**5.** Si «Aceptar» se conectara directamente con `self.accept`, sin validar, y el título fuera `"   "`, el `NOT NULL` de la columna `titulo` impediría guardarlo. `datos()` devuelve el título con `strip()`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Tras `strip()`, el título es `""`, un **texto vacío**, que no es `NULL`: se guardaría un registro sin título. Por eso `accepted` se conecta con `validar`. *(En los apuntes: [UD2, apartado 6, «Diálogos y validación, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#diálogos-y-validación-paso-a-paso).)*

**6.** Después de cerrar un diálogo con «Aceptar», `dialogo.datos()` sigue devolviendo lo que se escribió.

```python
dialogo = Dialogo(self)
if not dialogo.exec():
    return
bd.insertar(*dialogo.datos())
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cerrar el diálogo lo **oculta**, no lo destruye: el **objeto** existe mientras la variable `dialogo` lo guarda, con sus campos. *(En los apuntes: [UD2, apartado 6, «Diálogos y validación, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#diálogos-y-validación-paso-a-paso).)*

**7.** Una aplicación hace todas sus consultas con esta función. Une cada síntoma con su causa.

```python
def ejecutar_sql(sql, valores=()):
    conexion = sqlite3.connect(RUTA)
    cursor = conexion.execute(sql, valores)
    filas = cursor.fetchall()
    conexion.commit()
    conexion.close()
    return filas
```

| | Síntoma | | Causa |
|---|---|---|---|
| 1 | Lo añadido se ve en la lista, pero al volver a abrir la aplicación no está | a | Al buscar, el valor se pasa como `(texto)`, sin coma |
| 2 | Buscar «Error» da «Incorrect number of bindings supplied… there are 5 supplied» | b | El texto se pega en el SQL (*Structured Query Language*) con `+`, en lugar de usar `?` |
| 3 | Buscar «O'Brien» da un error de sintaxis de SQL | c | Falta `AUTOINCREMENT` en la clave primaria |
| 4 | Con la tabla ordenada por título, «Eliminar» borra otro registro, sin ningún error | d | Alguien ha quitado `conexion.commit()` de la función |
| | | e | La fila de la vista se usa en el modelo sin `mapToSource` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **e**

*Por qué:* Sin **`commit`**, los cambios se descartan al cerrar la conexión. `(texto)` sin coma no es una tupla, y `sqlite3` toma cada una de las 5 letras de «Error» como un valor. El apóstrofo de O'Brien **cierra la comilla** del SQL pegado: es el mismo hueco por el que entra la inyección SQL. Y la vista y el modelo numeran sus filas por separado. *(En los apuntes: [UD2, apartado 11, «SQLite paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#sqlite-paso-a-paso), [UD2, apartado 16, «Los valores de una consulta y la inyección SQL»](../UD2-pyside6-y-qt-designer/apuntes.md#los-valores-de-una-consulta-y-la-inyección-sql) y [UD2, apartado 8, «Proxy, filtros y mapToSource»](../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).)*

**8.** Una tabla hecha con Model/View (modelo, proxy y vista) tiene cinco registros, con el ID (el identificador) en la columna 0, oculta en la vista, y el título en la columna 1. Solo uno de los ID tiene un 4; ningún otro dato lo tiene. Une cada acción con lo que pasa.

| | Acción | | Qué pasa |
|---|---|---|---|
| 1 | `proxy.setFilterFixedString("4")`, con `proxy.setFilterKeyColumn(-1)` | a | El modelo sigue en el orden en que se cargó, y la vista enseña otro orden |
| 2 | `proxy.setFilterKeyColumn(1)` | b | Da la fila del modelo que hay detrás de la fila que se ve |
| 3 | Un clic en la cabecera «Título» | c | Aparece la fila con ID 4, aunque en la tabla no se vea ningún 4 |
| 4 | `proxy.mapToSource(indice_vista).row()` | d | Las filas que no contienen el texto se borran del modelo |
| | | e | El filtro busca solo en la columna 1 del modelo, la del título |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* El proxy filtra y ordena **sin cambiar el modelo**: ninguna fila se borra (la d no vale). Con `-1` busca en **todas** las columnas del modelo, también en la del ID, aunque la vista la oculte; con `1`, solo en la del título. Al ordenar, cambia lo que enseña el proxy, no el modelo, y por eso la vista y el modelo numeran sus filas por separado: `mapToSource` traduce la fila de la vista a la del modelo. *(En los apuntes: [UD2, apartado 8, «Proxy, filtros y mapToSource»](../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).)*

**9.** Une cada cosa que hay que conseguir con lo que se hace en Model/View.

| | Qué hay que conseguir | | Qué se hace |
|---|---|---|---|
| 1 | Que un registro nuevo aparezca en la tabla | a | Pedir al proxy `mapToSource` con la fila seleccionada |
| 2 | Que la columna ID no se vea, sin quitarla de los datos | b | Borrar del modelo las filas que no coinciden con la búsqueda |
| 3 | Que solo se vean los registros que contienen el texto buscado | c | Añadir la fila al modelo |
| 4 | Saber qué registro hay detrás de la fila seleccionada, con la tabla ordenada | d | Darle al proxy el texto con `setFilterFixedString` |
| | | e | Ocultar la columna en la vista con `setColumnHidden` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* El **modelo** guarda los datos, la **vista** los dibuja (y puede ocultar columnas) y el **proxy** filtra y ordena **sin tocarlos**. Por eso la b es un error: al borrar la búsqueda, las filas borradas ya no volverían. *(En los apuntes: [UD2, apartado 8, «Proxy, filtros y mapToSource»](../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).)*

**10.** La vista oculta la columna ID, y el proxy busca solo en la columna Título (`setFilterKeyColumn(1)`). Al buscar «4», aparece la fila con ID 4, aunque su título no tenga ningún 4.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con `setFilterKeyColumn(1)`, el proxy solo mira la columna 1 **del modelo**, la del título. Que la vista oculte o no la columna ID no cambia nada, porque eso es cosa de la vista. Con `setFilterKeyColumn(-1)`, el proxy buscaría en todas las columnas del modelo, también en la oculta, y entonces sí aparecería. *(En los apuntes: [UD2, apartado 8, «Proxy, filtros y mapToSource»](../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).)*

**11.** Con la tabla ordenada por título a través de un proxy, la fila que se ve en primer lugar puede no ser la fila 0 del modelo.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **proxy** ordena y filtra **solo en la vista**, y la vista y el modelo numeran sus filas por separado. Para pasar de una a otra se usa **`mapToSource`**. *(En los apuntes: [UD2, apartado 8, «Proxy, filtros y mapToSource»](../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).)*

**12.** Si `busquedaCambiada` se conecta primero con `mostrar_resultados`, que cuenta las filas del proxy, y después con el filtro, la barra de estado cuenta las filas antes de aplicar la búsqueda nueva.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una señal conectada con **varios slots** los ejecuta **en el orden en que se conectaron**. `mostrar_resultados` cuenta las filas cuando el proxy todavía tiene el filtro anterior, y el filtro nuevo se aplica después. El filtro tiene que conectarse primero. *(En los apuntes: [UD3, apartado 6, «Restaurar el estado al final»](../UD3-componentes-reutilizables/apuntes.md#restaurar-el-estado-al-final).)*

**13.** En el manual de usuario de una aplicación con buscador conviene explicar que el `Buscador` emite `busquedaCambiada` y que la tabla usa un `QSortFilterProxyModel`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El **manual de usuario** es para quien **usa** la aplicación: cómo buscar un registro, qué atajos hay y qué hacer si algo falla, con capturas. La API (*Application Programming Interface*, interfaz de programación) y la arquitectura son para quien **programa**, y van en el docstring y en la documentación técnica. *(En los apuntes: [UD3, apartado 4, «Documentar y empaquetar un componente»](../UD3-componentes-reutilizables/apuntes.md#documentar-y-empaquetar-un-componente) y [UD4, apartado 7](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación).)*

**14.** Para usar el componente `Buscador` en otra aplicación basta con conocer su API pública, sin cambiar `buscador.py`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es un **componente reutilizable**: sus **propiedades**, **señales** y **métodos públicos** son lo que se usa desde fuera, y el interior no importa. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**15.** `self.buscador` es un componente propio, `Buscador`, con la señal `busquedaCambiada`, una `Signal(str)`, y `_caja` es el `QLineEdit` que tiene dentro; `self.filtrar` es un método de la ventana que recibe el texto, un `str`. Para saber cuándo cambia la búsqueda, la ventana usa `self.buscador._caja.textChanged.connect(self.filtrar)` en lugar de `self.buscador.busquedaCambiada.connect(self.filtrar)`. Las dos funcionan igual, así que el `Buscador` se puede cambiar por dentro sin que la ventana deje de funcionar.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Hoy funcionan igual, pero `_caja` es una parte **interna**: la ventana se salta la **API pública** y rompe la **encapsulación**. Si una versión nueva del componente cambia o renombra `_caja`, la ventana da un `AttributeError`; con `busquedaCambiada`, no notaría nada. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**16.** Une cada cosa que necesita la ventana con lo que usa del `Buscador`.

| | Qué necesita la ventana | | Qué usa |
|---|---|---|---|
| 1 | Enterarse de cada cambio en la búsqueda | a | `help(Buscador)` |
| 2 | Volver a poner, al abrirse, la última búsqueda guardada con `QSettings` | b | `buscador.limpiar()` |
| 3 | Vaciar la búsqueda desde una opción del menú | c | `buscador._caja.textChanged.connect(…)` |
| 4 | Consultar la API del componente sin abrir su código | d | `buscador.busquedaCambiada.connect(…)` |
| | | e | `buscador.texto = valor` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Desde fuera solo se usa la **API pública**, la señal, la propiedad y los métodos, documentada en el docstring que muestra `help()`. La c funciona hoy, pero usa un widget **interno**, `_caja`: rompe la encapsulación. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**17.** Con este código, `buscador.busquedaCambiada.connect(…)` funciona.

```python
class Buscador(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.busquedaCambiada = Signal(str)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Una **señal** se declara **en el cuerpo de la clase**, fuera de los métodos: así Qt la convierte en una señal de cada objeto, con `connect` y `emit`. Declarada **dentro de `__init__`**, es un atributo normal, que no tiene `connect`, y da un `AttributeError`. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**18.** Con este componente, al teclear «Error» con `qtbot.keyClicks`, `busquedaCambiada` se emite cinco veces.

```python
class Buscador(QWidget):
    busquedaCambiada = Signal(str)
    def __init__(self, parent=None, etiqueta="&Buscar:"):
        ...
        self._caja = QLineEdit()
        self._caja.textChanged.connect(self._al_cambiar_texto)
    def _al_cambiar_texto(self, texto):
        self.busquedaCambiada.emit(texto)
    def _set_texto(self, valor):
        self._caja.setText(valor)
    texto = Property(str, _get_texto, _set_texto, notify=busquedaCambiada)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `keyClicks` pulsa **tecla a tecla**, como una persona, y cada tecla cambia el texto: «E», «Er», «Err», «Erro» y «Error». *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**19.** Con el componente de la pregunta 18, `buscador.texto = "Error"` emite `busquedaCambiada`, aunque `_set_texto` no llame a `emit`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es una **cadena de señales**: `setText` cambia la caja, la caja emite `textChanged` y `_al_cambiar_texto` emite `busquedaCambiada`. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**20.** El `Buscador` está colocado en Qt Designer con *Promote to*, y su constructor pasa a ser este. La aplicación no arranca.

```python
def __init__(self, etiqueta="&Buscar:", parent=None):
    super().__init__(parent)
    self._etiqueta = QLabel(etiqueta)
    ...
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* *Promote to* crea el componente **pasándole el padre como primer argumento**, `Buscador(self.centralwidget)`, y ahora ese padre llega en `etiqueta`. `QLabel(widget)` también es válido: crea una etiqueta **sin texto** cuyo padre es ese widget. La aplicación arranca, pero la etiqueta **sale vacía, sin ningún aviso**. Por eso `parent` va primero. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**21.** Une cada tarea con lo que hay que hacer.

| | Tarea | | Qué se hace |
|---|---|---|---|
| 1 | Indicar que el paquete pasa a ser la versión 0.2.0 | a | `python -m build` |
| 2 | Generar el archivo que se reparte | b | Añadir PySide6 a `requirements.txt` |
| 3 | Usar el componente en otro proyecto | c | Cambiar `version` en `pyproject.toml` |
| 4 | Que al instalar el paquete se instale también PySide6 | d | `pip install` con la ruta del `.whl` |
| | | e | Añadir PySide6 a `dependencies`, en `pyproject.toml` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **e**

*Por qué:* `pyproject.toml` describe el paquete, `python -m build` crea el `.whl` en `dist/` y `pip install` lo instala con sus **dependencias**. `requirements.txt` es de una **aplicación**, no del paquete: `pip` no lo lee al instalar el `.whl`. *(En los apuntes: [UD3, apartado 4, «Documentar y empaquetar un componente»](../UD3-componentes-reutilizables/apuntes.md#documentar-y-empaquetar-un-componente).)*

**22.** El paquete del buscador lleva solo el módulo `buscador` (`py-modules = ["buscador"]`). Si `buscador.py` hace `import bd`, con el `bd.py` de la aplicación, el paquete incluye también `bd.py`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Solo entra lo que dice `py-modules`: en otro proyecto, **no encuentra el módulo `bd`**. Un componente reutilizable **no depende de la aplicación**. *(En los apuntes: [UD3, apartado 4, «Documentar y empaquetar un componente»](../UD3-componentes-reutilizables/apuntes.md#documentar-y-empaquetar-un-componente).)*

**23.** `limpiar()` borra la caja del buscador. Esta prueba pasa.

```python
def test_limpiar(qtbot):
    buscador = Buscador()
    qtbot.addWidget(buscador)
    buscador.texto = "error"
    buscador.limpiar()
    assert buscador.texto == "error"
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Tras `limpiar()`, `texto` vale `""`: el **`assert`** es falso y la prueba falla. Debería comprobar `== ""`. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**24.** Con el `Buscador` de la pregunta 18, recién creado y con la caja vacía, esta prueba pasa.

```python
with qtbot.waitSignal(buscador.busquedaCambiada, timeout=1000):
    buscador.texto = ""
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El texto **no cambia**: la caja no emite `textChanged` ni se emite `busquedaCambiada`. **`waitSignal`** espera un segundo y falla por tiempo agotado. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**25.** Sacar la comprobación del título a una función sin widgets, `error_titulo(titulo)`, permite probar la regla sin abrir el diálogo.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es la **separación de responsabilidades**: la lógica, fuera de la interfaz. Una **prueba unitaria** la comprueba rápido y aislada, sin un `QMessageBox` que espere un clic. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*
