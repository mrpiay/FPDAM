# DI · A27 · Model/View: buscar y ordenar un inventario

**Para descargar:** el [proyecto terminado](A27-inventario.zip), con `main.py`, `ventana.py` y `requirements.txt`, para compararlo con el propio al terminar.

## Introducción

**`inventario`** enseña en una tabla ocho productos de ejemplo, con su categoría y sus unidades. Encima, un campo para buscar; un clic en una cabecera ordena por esa columna; y, debajo, dos líneas dicen cuántos productos se ven y cuál está seleccionado.

La tabla es **Model/View**: los datos están en un **modelo** (`QStandardItemModel`), la **vista** (`QTableView`) solo los dibuja y, entre los dos, un **proxy** (`QSortFilterProxyModel`) filtra y ordena **sin tocar los datos**. El modelo sigue siempre con sus ocho filas, en el orden en que se cargaron.

El flujo, cada vez que se escribe en el campo o se pulsa una cabecera:

```text
modelo (8 filas, siempre igual)  ──→  proxy (filtra y ordena)  ──→  vista (dibuja lo que da el proxy)
          ▲                                                              │
          └──────────── mapToSource: de la fila de la vista a la del modelo ┘
```

Son cuatro pasos: el modelo y la vista, ordenar, buscar y las dos numeraciones de filas.

## Paso 1 · El modelo y la vista

**Qué se consigue.** La carpeta `C:\dam\di\inventario`, con su entorno, y la ventana «Inventario» con una tabla de tres columnas, Producto, Categoría y Unidades, y una fila por producto. Las celdas no se pueden editar, y un clic selecciona la fila entera.

**Lo que hay que saber.**

- **`QStandardItemModel`** guarda los datos en celdas, `QStandardItem`, por filas y columnas: `appendRow` añade una fila, con una celda por columna, y `setHorizontalHeaderLabels` pone las cabeceras. **`QTableView`** no guarda nada: `setModel` le dice qué modelo dibujar. [UD2, apartado 8](../apuntes.md#8-modelview).
- **El dato, tal cual:** `celda.setData(valor, Qt.ItemDataRole.DisplayRole)` guarda el valor con su tipo. Las unidades se guardan como números, y así se ordenarán como números (el 2 antes que el 12).
- **La vista, solo para ver:** `NoEditTriggers` impide escribir en las celdas; `SelectRows` selecciona la fila entera; `SingleSelection`, de una en una; y `Stretch` hace que la columna del producto ocupe el ancho que sobra.
- `PRODUCTOS` es una lista de tuplas, una por producto, como las filas que devuelve SQLite ([A23](A23-sqlite-desde-python.md)); aquí van escritas en el código para no mezclar dos cosas.

**Qué hay que hacer.**

1. Crea la carpeta, ábrela en VS Code y prepara el entorno como en [A21, paso 1](A21-minidi-y-su-ejecutable.md#paso-1--el-proyecto-y-su-entorno), con `requirements.txt` con la línea `PySide6-Essentials==6.12.*`:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\inventario
   cd C:\dam\di\inventario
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

   from ventana import VentanaInventario


   def main():
       app = QApplication(sys.argv)
       ventana = VentanaInventario()
       ventana.show()
       sys.exit(app.exec())


   if __name__ == "__main__":
       main()
   ```

3. Crea `ventana.py`:

   ```python
   # ventana.py: el inventario en Model/View. Los datos, en un modelo; la tabla solo los dibuja
   from PySide6.QtCore import Qt
   from PySide6.QtGui import QStandardItem, QStandardItemModel
   from PySide6.QtWidgets import QAbstractItemView, QHeaderView, QTableView, QVBoxLayout, QWidget

   COLUMNAS = ["Producto", "Categoría", "Unidades"]
   # Los datos de ejemplo: una tupla por producto, con un valor por columna
   PRODUCTOS = [
       ("Teclado", "Periféricos", 12),
       ("Ratón", "Periféricos", 3),
       ("Monitor de 24 pulgadas", "Pantallas", 7),
       ("Cable HDMI", "Cables", 25),
       ("Portátil", "Equipos", 2),
       ("Cable USB-C", "Cables", 40),
       ("Monitor de 27 pulgadas", "Pantallas", 4),
       ("Webcam", "Periféricos", 9),
   ]


   class VentanaInventario(QWidget):
       def __init__(self):
           super().__init__()
           self.setWindowTitle("Inventario")
           self.resize(520, 380)
           self.crear_modelo()
           self.crear_controles()
           self.colocar_controles()

       def crear_modelo(self):
           # El modelo guarda los datos: una fila por producto y una columna por dato
           self.modelo = QStandardItemModel(0, len(COLUMNAS), self)
           self.modelo.setHorizontalHeaderLabels(COLUMNAS)
           for producto in PRODUCTOS:
               fila = []
               for valor in producto:
                   celda = QStandardItem()
                   # El dato tal cual: las unidades son números, y se ordenan como números
                   celda.setData(valor, Qt.ItemDataRole.DisplayRole)
                   fila.append(celda)
               self.modelo.appendRow(fila)

       def crear_controles(self):
           self.tabla = QTableView()
           # La vista dibuja lo que tiene el modelo
           self.tabla.setModel(self.modelo)
           # Solo para ver: no se escribe en las celdas, y se selecciona la fila entera, de una en una
           self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
           self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
           self.tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
           # El producto ocupa el ancho que sobra
           self.tabla.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)

       def colocar_controles(self):
           principal = QVBoxLayout(self)
           principal.addWidget(self.tabla)
   ```

4. Ejecuta `python main.py`.

**Comprueba que…**

- La tabla tiene las cabeceras Producto, Categoría y Unidades, y los ocho productos en el orden de `PRODUCTOS`, de «Teclado» a «Webcam».
- Un doble clic en una celda no deja escribir, y un clic selecciona la fila entera.
- Un clic en una cabecera todavía no ordena nada.

## Paso 2 · Ordenar con el proxy

**Qué se consigue.** Un clic en la cabecera «Unidades» ordena de menos a más (2, 3, 4… 40); otro, de más a menos. Lo mismo con las otras columnas. Los datos del modelo no cambian de orden.

**Lo que hay que saber.**

- **El proxy** se pone entre el modelo y la vista: `setSourceModel(self.modelo)` le dice de dónde leer, y la vista pasa a mirar el proxy, `setModel(self.proxy)`. Enseña una versión ordenada (o filtrada) del modelo, **sin cambiarlo**: como unas gafas. [UD2, apartado 8](../apuntes.md#proxy-filtros-y-maptosource).
- **`setSortingEnabled(True)`** hace que un clic en una cabecera ordene por esa columna, y otro, al revés. Al activarlo, Qt ordena enseguida por la columna 0, de la Z a la A; **`sortByColumn(-1, …)`**, con la columna -1, que quiere decir «ninguna», deja la tabla en el orden del modelo al abrir.
- El proxy ordena por el dato de cada celda: como las unidades son números, el 2 va antes que el 12. Si fueran textos, «12» iría antes que «2», como en un diccionario.

**Qué hay que hacer.** En `ventana.py`:

1. Añade `QSortFilterProxyModel` al `import` de `QtCore`:

   ```python
   from PySide6.QtCore import QSortFilterProxyModel, Qt
   ```

2. En el `__init__`, detrás de `self.crear_modelo()`, la llamada `self.crear_proxy()`; y, detrás de `crear_modelo`, el método:

   ```python
       def crear_proxy(self):
           # El proxy se pone entre el modelo y la vista: filtra y ordena sin tocar el modelo
           self.proxy = QSortFilterProxyModel(self)
           self.proxy.setSourceModel(self.modelo)
   ```

3. En `crear_controles`, la vista pasa a mirar el proxy:

   ```python
           # La vista no mira el modelo, sino el proxy
           self.tabla.setModel(self.proxy)
   ```

4. Al final de `crear_controles`:

   ```python
           # Un clic en una cabecera ordena por esa columna. Al activarlo, Qt ordena ya por la columna 0;
           # la columna -1 quiere decir «sin ordenar»: al abrir, en el orden del modelo
           self.tabla.setSortingEnabled(True)
           self.tabla.sortByColumn(-1, Qt.SortOrder.AscendingOrder)
   ```

**Comprueba que…**

- Al abrir, los productos siguen en el orden de `PRODUCTOS`, y ninguna cabecera tiene la flecha de ordenar.
- Un clic en «Unidades» las ordena 2, 3, 4, 7, 9, 12, 25 y 40, con la flecha en la cabecera; otro clic, al revés: 40, 25, 12…
- Un clic en «Producto» ordena por orden alfabético, de «Cable HDMI» a «Webcam».

## Paso 3 · Buscar

**Qué se consigue.** Un campo «Escribe para buscar» encima de la tabla: al escribir `cable`, quedan los dos cables; con `PERIF`, los tres periféricos. Debajo, «Se ven 2 de 8 productos».

**Lo que hay que saber.**

- **`setFilterFixedString(texto)`** deja pasar solo las filas que contienen ese texto; las demás no se borran: siguen en el modelo, pero la vista no las recibe. `setFilterCaseSensitivity(…CaseInsensitive)` no distingue mayúsculas, y `setFilterKeyColumn(-1)` busca en todas las columnas **del modelo**. [UD2, apartado 8](../apuntes.md#proxy-filtros-y-maptosource).
- **`textChanged`** del campo envía el texto nuevo, y `setFilterFixedString` lo recibe: se conectan directamente, y la tabla se filtra mientras se escribe.
- **Una señal, dos slots, por orden.** La misma señal se conecta también con `mostrar_recuento`, que se ejecuta **después** de filtrar porque se conecta después: si fuera al revés, contaría con el filtro anterior. [UD2, apartado 4](../apuntes.md#señales-slots-y-eventos-paso-a-paso).
- `self.proxy.rowCount()` son las filas que deja ver el proxy, y `self.modelo.rowCount()`, todas.

**Qué hay que hacer.** En `ventana.py`:

1. Cambia el `import` de `QtWidgets` para añadir `QLabel` y `QLineEdit` (con paréntesis, porque no cabe en una línea):

   ```python
   from PySide6.QtWidgets import (
       QAbstractItemView, QHeaderView, QLabel, QLineEdit, QTableView, QVBoxLayout, QWidget,
   )
   ```

2. Al final del `__init__`, dos llamadas más:

   ```python
           self.conectar_senales()
           self.mostrar_recuento()
   ```

3. Al final de `crear_proxy`, cómo se busca:

   ```python
           # Sin distinguir mayúsculas («cable» encuentra «Cable») y en todas las columnas (-1)
           self.proxy.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
           self.proxy.setFilterKeyColumn(-1)
   ```

4. Al principio de `crear_controles`, el campo; y, al final, la etiqueta del recuento:

   ```python
           self.campo_buscar = QLineEdit()
           self.campo_buscar.setPlaceholderText("Escribe para buscar")
   ```

   ```python
           self.etiqueta_recuento = QLabel()
   ```

5. Sustituye `colocar_controles` por esta versión, con el campo arriba y el recuento abajo, y añade detrás los dos métodos nuevos:

   ```python
       def colocar_controles(self):
           principal = QVBoxLayout(self)
           principal.addWidget(self.campo_buscar)
           principal.addWidget(self.tabla)
           principal.addWidget(self.etiqueta_recuento)

       def conectar_senales(self):
           # Primero filtra y después cuenta: en el orden en que se conectan
           self.campo_buscar.textChanged.connect(self.proxy.setFilterFixedString)
           self.campo_buscar.textChanged.connect(self.mostrar_recuento)

       def mostrar_recuento(self):
           # El proxy cuenta las filas que deja ver; el modelo, todas
           self.etiqueta_recuento.setText(
               f"Se ven {self.proxy.rowCount()} de {self.modelo.rowCount()} productos"
           )
   ```

**Comprueba que…**

- Al abrir, debajo de la tabla dice «Se ven 8 de 8 productos».
- Con `cable`, quedan «Cable HDMI» y «Cable USB-C» y dice «Se ven 2 de 8 productos»; con `PERIF`, los tres periféricos; con `monitor`, los dos monitores. Al borrar el texto, vuelven los ocho.
- Con `raton`, sin tilde, no queda ninguno: el filtro compara letra a letra, y `o` no es `ó`.
- Con `2`, quedan cinco: también los que tienen un 2 en las unidades (12 y 25), porque se busca en todas las columnas.
- Se puede buscar y ordenar a la vez: con `monitor`, un clic en «Unidades» pone primero el de 27 pulgadas, que tiene 4.

## Paso 4 · La fila de la vista y la del modelo

**Qué se consigue.** Al seleccionar una fila, la última línea dice qué fila es en la vista y cuál en el modelo, y qué producto hay: con `monitor` y ordenado por unidades, la primera fila dice «Fila 0 de la vista = fila 6 del modelo: Monitor de 27 pulgadas, 4 unidades».

**Lo que hay que saber.**

- **Dos numeraciones de filas.** La vista numera las filas que enseña el proxy, ya filtradas y ordenadas; el modelo, las suyas, en el orden en que se cargaron. Sin filtro ni orden coinciden, y por eso el error de mezclarlas no se ve al probar. [UD2, apartado 8](../apuntes.md#proxy-filtros-y-maptosource).
- **`mapToSource`** traduce un índice de la vista (del proxy) al del modelo: el proxy sabe qué fila del modelo hay detrás de cada fila que enseña. Con el índice del modelo, se leen sus celdas: `self.modelo.item(fila, columna)`.
- **La selección de un `QTableView`** está en su modelo de selección: `selectionModel().selectedRows()` da los índices de las filas seleccionadas, y la señal `selectionModel().selectionChanged` avisa cuando cambia. Ese modelo de selección existe después de `setModel`.
- Si la fila seleccionada desaparece al filtrar, deja de estar seleccionada, y `selectedRows()` devuelve una lista vacía: por eso se comprueba `if not filas`.

**Qué hay que hacer.** En `ventana.py`:

1. Al final de `crear_controles`, la etiqueta de la selección; y, en `colocar_controles`, debajo del recuento:

   ```python
           self.etiqueta_seleccion = QLabel("Ninguna fila seleccionada")
   ```

   ```python
           principal.addWidget(self.etiqueta_seleccion)
   ```

2. Al final de `conectar_senales`:

   ```python
           # La selección de un QTableView está en su modelo de selección, que existe después de setModel
           self.tabla.selectionModel().selectionChanged.connect(self.mostrar_seleccion)
   ```

3. Al final de la clase:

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
           unidades = self.modelo.item(indice_modelo.row(), 2).data(Qt.ItemDataRole.DisplayRole)
           self.etiqueta_seleccion.setText(
               f"Fila {indice_vista.row()} de la vista = fila {indice_modelo.row()} del modelo: "
               f"{producto}, {unidades} unidades"
           )
   ```

**Comprueba que…**

- Sin buscar ni ordenar, al seleccionar «Portátil» dice «Fila 4 de la vista = fila 4 del modelo: Portátil, 2 unidades»: las dos numeraciones coinciden.
- Con `monitor` y ordenado por «Unidades», al seleccionar la primera fila dice «Fila 0 de la vista = fila 6 del modelo: Monitor de 27 pulgadas, 4 unidades». La fila 0 del modelo es «Teclado»: sin `mapToSource`, se habría leído otro producto, sin ningún error.
- Con una fila seleccionada, al buscar algo que la deja fuera, dice «Ninguna fila seleccionada».

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| La tabla sale vacía | `setModel` está antes de crear el modelo, o se le da otro objeto | En el `__init__`, `crear_modelo` y `crear_proxy` antes que `crear_controles` |
| Al abrir, la tabla sale ordenada de la Z a la A | Falta `sortByColumn(-1, …)` después de `setSortingEnabled(True)` | Añádelo |
| Las unidades se ordenan 12, 2, 25, 3… | Se guardaron como texto, con `QStandardItem(str(valor))` | `setData(valor, Qt.ItemDataRole.DisplayRole)`, con el número |
| Buscar no filtra nada | La vista mira el modelo y no el proxy, o falta la conexión de `textChanged` | `self.tabla.setModel(self.proxy)` y revisa `conectar_senales` |
| El recuento va un paso por detrás | `mostrar_recuento` se conecta antes que `setFilterFixedString` | Conecta primero el filtro |
| `AttributeError: 'NoneType' object has no attribute 'selectionChanged'` | `selectionModel()` se pide antes de `setModel` | Conecta la selección después de `crear_controles` |
| Al ordenar, la etiqueta enseña otro producto | Se lee la fila de la vista en el modelo, sin `mapToSource` | `self.proxy.mapToSource(indice_vista)` |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\inventario` tiene `main.py`, `ventana.py`, `requirements.txt` y `.venv` |
| 2 | La tabla enseña los ocho productos en el orden de `PRODUCTOS`, sin dejar editar las celdas |
| 3 | Un clic en «Unidades» ordena 2, 3, 4, 7, 9, 12, 25, 40, y otro, al revés |
| 4 | Al escribir `cable` quedan dos productos y dice «Se ven 2 de 8 productos» |
| 5 | La búsqueda no distingue mayúsculas: `PERIF` encuentra los tres periféricos |
| 6 | Con `monitor` y ordenado por unidades, la primera fila dice «Fila 0 de la vista = fila 6 del modelo: Monitor de 27 pulgadas, 4 unidades» |
| 7 | `ventana.py` usa `mapToSource` para pasar de la fila de la vista a la del modelo |

## Hazlo tú

Haz que la búsqueda mire solo la columna **Producto**, para que `2` no encuentre el teclado ni el cable HDMI por sus unidades. ¿Cuántos productos quedan con `2`, y cuántos con `cables`?

<details>
<summary>Solución</summary>

En `crear_proxy`:

```python
        self.proxy.setFilterKeyColumn(0)
```

La columna 0 del modelo es Producto. Con `2` quedan los dos monitores, «Monitor de 24 pulgadas» y «Monitor de 27 pulgadas»: son los únicos con un 2 en el nombre. Con `cables`, ninguno: «Cables» es la categoría, y ya no se busca en ella. `setFilterKeyColumn` dice en qué columna **del modelo** se busca ([UD2, apartado 8](../apuntes.md#proxy-filtros-y-maptosource)).

</details>

## Más práctica

En `crear_modelo`, cambia las dos líneas de la celda por `celda = QStandardItem(str(valor))`, que guarda cada valor como texto, y ordena por «Unidades». ¿En qué orden salen? Después, vuelve a la versión con `setData`.

<details>
<summary>Solución</summary>

Salen 12, 2, 25, 3, 4, 40, 7 y 9: como textos, se comparan letra a letra, como en un diccionario, y «12» va antes que «2» porque «1» va antes que «2». Con `setData(valor, Qt.ItemDataRole.DisplayRole)`, la celda guarda un número, y el proxy los ordena como números: 2, 3, 4, 7, 9, 12, 25 y 40.

</details>

## Para ampliar

- **La arquitectura Model/View de Qt**, en la documentación oficial, en inglés: [Model/View Programming](https://doc.qt.io/qt-6/model-view-programming.html).
- **El proxy para ordenar y filtrar**, en inglés: [QSortFilterProxyModel](https://doc.qt.io/qtforpython-6/PySide6/QtCore/QSortFilterProxyModel.html).
