# DI · Cuestionario C2 · soluciones

Las salidas son las reales: las que dan Python y PySide6 al ejecutar cada cambio sobre el paso que indica la pregunta, con las acciones que dice. En los mensajes de error, la ruta de cada archivo es la de la copia del paso (`C:\dam\di\c2\listareas-pasoN` o `C:\dam\di\c2\bugtracker-pasoN`).

## Cuestiones sobre los proyectos

### `listareas`

**1.** Parte del **paso 2**. En `ventana.py`, cambia la conexión del botón:

```python
        self.boton_anadir.clicked.connect(self.anadir_tarea)
```

por esta, con paréntesis:

```python
        self.boton_anadir.clicked.connect(self.anadir_tarea())
```

Ejecuta `python main.py` y copia lo que sale. ¿Por qué no llega a abrirse la ventana? ¿Se ha ejecutado `anadir_tarea` alguna vez?

**Respuesta.**

```
Traceback (most recent call last):
  File "C:\dam\di\c2\listareas-paso2\main.py", line 19, in <module>
    main()
  File "C:\dam\di\c2\listareas-paso2\main.py", line 12, in main
    ventana = VentanaListareas()
              ^^^^^^^^^^^^^^^^^^
  File "C:\dam\di\c2\listareas-paso2\ventana.py", line 35, in __init__
    self.boton_anadir.clicked.connect(self.anadir_tarea())
TypeError: Expected signal or callable, got "NoneType"
```

Con paréntesis, `self.anadir_tarea()` **se ejecuta en ese momento**, dentro del `__init__`: sí se ejecuta una vez, al crear la ventana, pero con el campo vacío, así que no añade nada. Lo que recibe `connect` es lo que devuelve el método, `None`, que no es una función: `TypeError`. El error salta al crear la ventana, antes de `show()` y de `app.exec()`, y el programa termina sin llegar a abrirla. Al conectar, el método va **sin paréntesis**: se pasa el método, y Qt lo llama cada vez que se emite la señal ([apuntes, apartado 4](../UD2-pyside6-y-qt-designer/apuntes.md#4-señales-y-slots)).

**2.** Parte del **paso 2**. En el `__init__` de `ventana.py`, quita el `self.` del campo en sus tres líneas, para que sea una variable normal:

```python
        campo = QLineEdit()
        ...
        fila.addWidget(campo)
        ...
        campo.returnPressed.connect(self.anadir_tarea)
```

Ejecuta, escribe `Repasar SQL` en el campo y pulsa «Añadir». Copia lo que sale en la terminal. ¿Por qué la ventana se ve igual que antes y, sin embargo, no se puede añadir ninguna tarea? ¿Se cierra la aplicación?

**Respuesta.**

```
Traceback (most recent call last):
  File "C:\dam\di\c2\listareas-paso2\ventana.py", line 40, in anadir_tarea
    texto = self.campo.text().strip()
            ^^^^^^^^^^
AttributeError: 'VentanaListareas' object has no attribute 'campo'
```

Sale lo mismo cada vez que se pulsa «Añadir» o Intro en el campo; la lista sigue vacía y `Repasar SQL` se queda escrito. Dentro del `__init__`, `campo` existe: se crea, se mete en la fila y se conecta, así que la ventana se ve igual. Pero es una variable normal, que solo existe mientras se ejecuta el `__init__`; `anadir_tarea` es **otro método** y busca `self.campo`, que la ventana no tiene. Lo que se usa desde otros métodos se guarda en `self`. La aplicación no se cierra: un error dentro de un slot se muestra en la terminal, el slot se interrumpe y el bucle de eventos sigue esperando ([apuntes, apartado 10](../UD2-pyside6-y-qt-designer/apuntes.md#10-lo-básico-de-python-para-una-ventana-clases-self-y-métodos)).

**3.** Parte del **paso 8**, con una base de datos vacía. En `bd.py`, cambia la ruta:

```python
RUTA = Path(__file__).with_name("tareas.db")
```

por una relativa:

```python
RUTA = "tareas.db"
```

Ejecuta, añade dos tareas y cierra. Después, desde la carpeta de arriba, vuelve a abrirla:

```powershell
cd C:\dam\di\c2
python listareas-paso8\main.py
```

¿Qué dice el título de la ventana? ¿Qué archivo nuevo aparece en `C:\dam\di\c2`? ¿Se han perdido las dos tareas? Al terminar, borra ese archivo y vuelve con `cd listareas-paso8`.

**Respuesta.** Desde la copia, al añadir las dos tareas, el título pasa de `listareas (0)` a `listareas (2)`. Desde `C:\dam\di\c2`, la ventana se abre con el título `listareas (0)` y la lista vacía, y aparece un archivo nuevo, `C:\dam\di\c2\tareas.db`. Las dos tareas no se han perdido: siguen en `C:\dam\di\c2\listareas-paso8\tareas.db`. Una ruta relativa se busca en la carpeta **desde la que se lanza** el programa, no en la del código: desde `C:\dam\di\c2`, `sqlite3.connect` no encuentra `tareas.db`, crea uno nuevo y vacío, y `crear_bd` le pone la tabla. Con `Path(__file__).with_name(...)`, la base de datos siempre está junto a `bd.py` ([apuntes, apartado 11](../UD2-pyside6-y-qt-designer/apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas)).

**4.** Parte del **paso 8**, con una base de datos vacía. En `eliminar_tarea`, de `ventana.py`, cambia la línea que borra:

```python
            bd.eliminar_tarea(elemento.data(Qt.ItemDataRole.UserRole))
```

por esta, que usa el número de la fila seleccionada:

```python
            bd.eliminar_tarea(self.lista.currentRow())
```

Ejecuta y añade, por este orden, `Primera`, `Segunda` y `Tercera`. Elimina `Segunda` (y responde «Sí»). Después elimina `Tercera`. Apunta qué dice cada vez el mensaje de confirmación, qué dice la barra de estado y qué tareas quedan en la lista. ¿Por qué se borra una tarea que no era? ¿Por qué la segunda vez no se borra ninguna?

**Respuesta.**

| Se elimina | Mensaje de confirmación | Barra de estado | Quedan en la lista | Título |
|---|---|---|---|---|
| `Segunda` | ¿Eliminar la tarea «Segunda»? | Tarea eliminada | **`Segunda`**, `Tercera` | `listareas (2)` |
| `Tercera` | ¿Eliminar la tarea «Tercera»? | Tarea eliminada | `Segunda`, `Tercera` | `listareas (2)` |

El mensaje dice la tarea correcta, porque sale de `elemento.text()`, pero lo que se borra es otra. `currentRow()` es la **posición** de la fila en la lista, que empieza en 0, y `eliminar_tarea` borra por **`id`**, el que puso SQLite, que empieza en 1. `Segunda` está en la fila 1, y se borra la tarea con `id` 1: `Primera`. Después, `Tercera` está en la fila 1 otra vez, y se intenta borrar el `id` 1, que ya no existe: el `DELETE … WHERE id = ?` no encuentra ninguna fila, no da error y no borra nada, pero la barra de estado dice igualmente «Tarea eliminada». Por eso cada fila guarda su `id` en el rol `UserRole`, que no se ve, y se borra por ese `id`, no por la posición ([apuntes, apartado 12](../UD2-pyside6-y-qt-designer/apuntes.md#12-las-filas-de-una-lista-roles-y-casillas)).

**5.** Parte del **paso 8**. En `actualizar_botones`, de `ventana.py`, borra la línea:

```python
        self.accion_editar.setEnabled(hay_seleccion)
```

Ejecuta, añade una tarea y, sin seleccionar ninguna, pulsa `F2`. Copia lo que sale en la terminal. Haz lo mismo sin el cambio: ¿qué pasa ahora al pulsar `F2`? ¿Por qué el botón «Editar…» no tiene el mismo problema?

**Respuesta.**

```
Traceback (most recent call last):
  File "C:\dam\di\c2\listareas-paso8\ventana.py", line 147, in editar_tarea
    elemento = self.lista.selectedItems()[0]
               ~~~~~~~~~~~~~~~~~~~~~~~~~~^^^
IndexError: list index out of range
```

Sin ninguna tarea seleccionada, `selectedItems()` devuelve una lista vacía, y `[0]` no existe. Con el cambio, la acción «Editar tarea…» se queda siempre activada, así que su atajo `F2` llama a `editar_tarea` aunque no haya selección. Sin el cambio, al pulsar `F2` no pasa nada: una acción desactivada no responde a su atajo, y en el menú se ve en gris. El botón «Editar…» sigue desactivándose con su propia línea, `self.boton_editar.setEnabled(hay_seleccion)`: botón y acción son dos objetos distintos, y cada uno se activa o se desactiva por su cuenta. Por eso `editar_tarea` puede dar por hecho que siempre hay una fila seleccionada ([apuntes, apartado 14](../UD2-pyside6-y-qt-designer/apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles)).

**6.** Parte del **paso 8**. En `estilos.py`, quita `#boton_eliminar:disabled` de la regla de los botones desactivados, para que quede así:

```css
QPushButton:disabled {
    background-color: #ebebeb;
    color: #595959;
    border: 2px dashed #595959;
}
```

Ejecuta y, sin seleccionar ninguna tarea, compara cómo se ven «Editar…» y «Eliminar». ¿Por qué «Eliminar» no se ve como «Editar…», si los dos son `QPushButton` y están desactivados? Calcula con el comprobador de contraste de WebAIM el contraste del texto `#595959` sobre el fondo `#b3261e`: ¿cumple el nivel AA?

**Respuesta.** «Editar…» se ve como siempre que está desactivado: fondo gris claro (`#ebebeb`), texto gris (`#595959`) y borde gris discontinuo. «Eliminar» se queda con el **fondo rojo** (`#b3261e`) y el **borde rojo**, como si estuviera activado, pero con el texto gris `#595959`, que casi no se lee. Contraste de `#595959` sobre `#b3261e`: **1,07:1**, muy lejos del 4,5:1 del nivel AA. Una regla con `#` pesa más que una con la clase, esté donde esté: `#boton_eliminar` gana a `QPushButton:disabled` en lo que pone las dos (el fondo y el color del borde), y la de `:disabled` solo aplica lo que la de `#` no dice (el color del texto y el estilo discontinuo). Por eso los estados del control con `#` se repiten con su `#`: `#boton_eliminar:disabled` pesa más que `#boton_eliminar` ([apuntes, apartado 15](../UD2-pyside6-y-qt-designer/apuntes.md#15-hojas-de-estilo-qss)).

**7.** Parte del **paso 8**, con una base de datos vacía. En `insertar_tarea`, de `bd.py`, quita la coma de la tupla:

```python
    ejecutar_sql("INSERT INTO tareas (texto) VALUES (?)", (texto))
```

Ejecuta, añade `x` y después `Repasar SQL`. Copia la última línea que sale en la terminal y di qué se ve en la lista y en el campo. Después, deshaz el cambio, vuelve a ejecutar y añade `Revisar l'agenda`. ¿Por qué `x` se guarda y `Repasar SQL` no? ¿Qué número es el 11 del mensaje? ¿Por qué, con `?`, `Revisar l'agenda` se guarda tal cual, y qué pasaría si el texto se pegara dentro del SQL (*Structured Query Language*, el lenguaje de las bases de datos), como en el «Comprueba que…» del paso 3?

**Respuesta.** `x` se añade a la lista. Con `Repasar SQL`, la tarea no se añade, el texto se queda en el campo y la terminal termina con:

```
sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 1, and there are 11 supplied.
```

Sin la coma, `(texto)` no es una tupla: son unos paréntesis que no hacen nada, y `valores` es el propio texto. `sqlite3` recorre el texto como una lista de valores, uno por cada carácter: `Repasar SQL` tiene **11 caracteres** (con el espacio), y la consulta solo tiene un `?`. `x` funciona por casualidad, porque tiene un solo carácter. Con `(texto,)`, la coma hace una tupla de un elemento, el texto entero, para el único `?`. Con la versión buena, `Revisar l'agenda` se guarda tal cual: con `?`, la orden SQL y el dato van por separado, y el apóstrofo es solo un carácter del valor. Pegado dentro del SQL, el apóstrofo cerraría el texto antes de tiempo y daría `near "agenda": syntax error`; y un texto preparado a propósito podría cambiar lo que hace la consulta: es la inyección SQL ([apuntes, apartado 11](../UD2-pyside6-y-qt-designer/apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas) y [apartado 16](../UD2-pyside6-y-qt-designer/apuntes.md#16-la-inyección-sql)).

### `bugtracker`

**8.** Parte del **paso 5**. En `ui_bugtracker.py`, cambia a mano el título de la ventana:

```python
        VentanaPrincipal.setWindowTitle(QCoreApplication.translate("VentanaPrincipal", u"bugtracker", None))
```

por `u"bugtracker 2"`. Ejecuta y apunta el título de la ventana. Después, regenera el código y vuelve a ejecutar:

```powershell
pyside6-uic bugtracker.ui -o ui_bugtracker.py
python main.py
```

¿Qué título tiene ahora? Busca el aviso que trae el archivo generado y copia lo que sale:

```powershell
Select-String -Path ui_bugtracker.py -Pattern "WARNING"
```

¿Dónde había que cambiar el título para que no se perdiera?

**Respuesta.** Con el cambio a mano, la ventana se titula `bugtracker 2`: la aplicación no lee el `.ui`, sino `ui_bugtracker.py`. Después de regenerar, vuelve a titularse `bugtracker`.

```
ui_bugtracker.py:8:## WARNING! All changes made in this file will be lost when recompiling UI file!
```

`pyside6-uic` escribe `ui_bugtracker.py` entero a partir de `bugtracker.ui`, cada vez, y lo que se había escrito a mano se pierde; el propio archivo lo avisa en su cabecera («todos los cambios hechos en este archivo se perderán al recompilar el archivo UI»). El título se cambia en Qt Designer, en la propiedad `windowTitle` de la ventana; después se guarda y se regenera. Lo que no se puede hacer en Designer va en `main.py`, después de `setupUi` ([apuntes, apartado 2](../UD2-pyside6-y-qt-designer/apuntes.md#2-del-diseño-al-código)).

**9.** Parte del **paso 5**. Crea en la copia `acciones.py` con este código, ejecútalo con `python acciones.py` y copia lo que sale:

```python
import sys

from PySide6.QtWidgets import QApplication

import bd
from main import VentanaPrincipal

app = QApplication(sys.argv)
bd.crear_bd()
ventana = VentanaPrincipal()
ui = ventana.ui

for menu in (ui.menuArchivo, ui.menuEditar):
    print(menu.title())
    for accion in menu.actions():
        print("   ", accion.text(), "|", accion.shortcut().toString(), "|", accion.isEnabled())
print("Barra:", [accion.text() for accion in ui.toolBarPrincipal.actions()])
print("¿La misma?", ui.toolBarPrincipal.actions()[2] is ui.menuEditar.actions()[1])
```

¿Por qué no se abre ninguna ventana, si se crea una `VentanaPrincipal`? ¿Qué es la línea que sale vacía en el menú *Archivo*? ¿Por qué «Editar» y «Eliminar» salen con `False`? ¿Qué quiere decir el `True` de la última línea, y qué ventaja tiene?

**Respuesta.**

```
&Archivo
    &Nueva incidencia… | Ctrl+N | True
     |  | True
    &Salir | Ctrl+Q | True
&Editar
    &Editar incidencia… | F2 | False
    E&liminar incidencia | Del | False
Barra: ['&Nueva incidencia…', '&Editar incidencia…', 'E&liminar incidencia']
¿La misma? True
```

No se abre ninguna ventana porque nadie llama a `show()` ni a `app.exec()`: el programa crea la ventana, imprime y termina. Al importar `main`, su bloque `if __name__ == "__main__":` no se ejecuta, así que tampoco arranca la aplicación. La línea vacía es el **separador** entre «Nueva incidencia…» y «Salir»: en Qt, un separador también es una acción, sin texto. «Editar» y «Eliminar» están desactivadas porque, al cargar las incidencias, `actualizar_acciones` las desactiva mientras no haya ninguna seleccionada. El `True` dice que el tercer botón de la barra y la segunda orden del menú *Editar* son **el mismo objeto**, `actionEliminar`: se conecta una sola vez, y su texto, su atajo y si está activada valen a la vez en el menú, en la barra y con `Supr` ([apuntes, apartado 5](../UD2-pyside6-y-qt-designer/apuntes.md#5-acciones-menús-y-barras-de-herramientas)).

**10.** Parte del **paso 5**, con una base de datos vacía. En `dialogo.py`, cambia el nombre del método `accept` por `validar`:

```python
    def validar(self):
```

Ejecuta, pulsa `Ctrl+N` y, sin escribir nada, pulsa «Aceptar». ¿Qué pasa con el diálogo? ¿Qué sale en la tabla y en la barra de estado? Haz lo mismo sin el cambio y compara. ¿Por qué, con el cambio, ya no se valida nada, si el método sigue en la clase?

**Respuesta.** Con el cambio, el diálogo **se cierra** sin ningún aviso, y en la tabla aparece una incidencia con el título vacío, de tipo `Error`, prioridad `Baja` y estado `Pendiente` (los primeros valores de cada lista). La barra de estado dice `Incidencia añadida`. Sin el cambio, sale el aviso «Falta el título» («Escribe el título de la incidencia: es obligatorio.»), el diálogo sigue abierto y no se guarda nada. El código generado conecta «Aceptar» con `accept`. Al llamarse `accept`, el método de `DialogoIncidencia` **redefine** el de `QDialog`, y se ejecuta el propio: valida y solo llama a `super().accept()` si todo está bien. Con otro nombre, `validar` no lo llama nadie, y se ejecuta el `accept()` de `QDialog`, que cierra el diálogo como aceptado sin mirar nada. La columna `titulo` es `NOT NULL`, pero un texto vacío no es `NULL`: la base de datos lo guarda ([apuntes, apartado 19](../UD2-pyside6-y-qt-designer/apuntes.md#19-un-diálogo-hecho-en-qt-designer)).

**11.** Parte del **paso 5**. Crea en la copia `dialogo_prueba.py` con este código, ejecútalo con `python dialogo_prueba.py` y copia lo que sale:

```python
import sys

from PySide6.QtWidgets import QApplication

from dialogo import DialogoIncidencia

app = QApplication(sys.argv)

nuevo = DialogoIncidencia()
print(nuevo.windowTitle(), nuevo.datos())

incidencia = {"titulo": "  Exportar a CSV  ", "tipo": "Mejora", "prioridad": "Alta",
              "estado": "Resuelta", "descripcion": None}
editar = DialogoIncidencia(None, incidencia)
print(editar.windowTitle(), editar.datos())

editar.ui.cmbEstado.setCurrentText("Cerrada")
print("Estado:", editar.ui.cmbEstado.currentText())
```

¿Por qué el título sale sin los espacios, y la descripción, `None` en la incidencia, sale como `''`? ¿Por qué el estado no cambia a `Cerrada`? ¿Qué ventaja tiene un solo diálogo para crear y editar?

**Respuesta.**

```
Nueva incidencia ('', 'Error', 'Baja', 'Pendiente', '')
Editar incidencia ('Exportar a CSV', 'Mejora', 'Alta', 'Resuelta', '')
Estado: Resuelta
```

Sin incidencia, el diálogo sale vacío y con el título del diseño, «Nueva incidencia»; con una, el `__init__` cambia el título a «Editar incidencia» y rellena cada campo. `datos()` devuelve el título con `strip()`, que quita los espacios del principio y del final. La descripción se rellena con `incidencia["descripcion"] or ""`: `None or ""` da `""`, porque `setPlainText` necesita un texto. `cmbEstado` es una lista desplegable no editable: `setCurrentText` solo elige un texto que ya está entre sus opciones (`Pendiente`, `En proceso` y `Resuelta`); con otro, no cambia nada. Así no se puede guardar un estado que no existe. Con un solo diálogo, la validación y el diseño están escritos una vez: lo que se mejora sirve para crear y para editar ([apuntes, apartado 19](../UD2-pyside6-y-qt-designer/apuntes.md#19-un-diálogo-hecho-en-qt-designer)).

**12.** Parte del **paso 5**, con los datos de ejemplo. En `id_seleccionado`, de `main.py`, cambia la línea:

```python
        fila = self.proxy.mapToSource(filas[0]).row()
```

por esta:

```python
        fila = filas[0].row()
```

Ejecuta, haz clic en la cabecera «Título» para ordenar la tabla, selecciona la primera fila que se ve y pulsa `Supr`. Copia el texto del mensaje de confirmación y responde «No». Haz lo mismo sin el cambio y compara. ¿Por qué, con el cambio, pregunta por otra incidencia? ¿Qué habría pasado si se hubiera respondido «Sí»?

**Respuesta.** Ordenada por título, la primera fila que se ve es «Atajo de teclado para eliminar». Con el cambio:

```
¿Eliminar la incidencia «El botón Guardar no responde»?
```

Sin el cambio:

```
¿Eliminar la incidencia «Atajo de teclado para eliminar»?
```

La selección es una fila **del proxy**, la de la vista, ya ordenada. Sin traducirla, se usa ese número, 0, como fila **del modelo**, y la fila 0 del modelo es la primera que se cargó, «El botón Guardar no responde», la de `id` 1. `mapToSource` traduce la fila de la vista a la del modelo, y de esa fila se lee el `id`. Con «Sí», se habría borrado «El botón Guardar no responde», una incidencia que no se había seleccionado. Aquí el mensaje lo deja ver porque dice el título; sin él, el error pasaría desapercibido ([apuntes, apartado 8](../UD2-pyside6-y-qt-designer/apuntes.md#8-modelview)).

**13.** Parte del **paso 5**, con los datos de ejemplo. Crea en la copia `filtro.py` con este código, que escribe en «Buscar:» varios textos, uno detrás de otro, ejecútalo con `python filtro.py` y copia lo que sale:

```python
import sys

from PySide6.QtWidgets import QApplication

from main import VentanaPrincipal

app = QApplication(sys.argv)
ventana = VentanaPrincipal()
for texto in ["error", "ERROR", "pendiente", "3"]:
    ventana.ui.txtBuscar.setText(texto)
    print(texto, "| modelo:", ventana.modelo.rowCount(), "| proxy:", ventana.proxy.rowCount(),
          "|", ventana.statusBar().currentMessage())
print("Se ve:", ventana.proxy.index(0, 1).data(), "| id:", ventana.proxy.index(0, 0).data())
```

¿Por qué el modelo tiene siempre 5 filas y el proxy no? ¿Por qué `ERROR` encuentra lo mismo que `error`? ¿Por qué `pendiente` encuentra 3, si no está en ningún título? ¿Por qué `3` encuentra una incidencia, si en la tabla no se ve ningún 3, y qué habría que cambiar para que no la encontrara?

**Respuesta.**

```
error | modelo: 5 | proxy: 2 | Incidencias con «error»: 2
ERROR | modelo: 5 | proxy: 2 | Incidencias con «ERROR»: 2
pendiente | modelo: 5 | proxy: 3 | Incidencias con «pendiente»: 3
3 | modelo: 5 | proxy: 1 | Incidencias con «3»: 1
Se ve: Mejorar el contraste de la tabla | id: 3
```

El **modelo** guarda los datos y no cambia al buscar: siempre tiene las cinco incidencias. El **proxy** está entre el modelo y la vista y deja pasar solo las filas que contienen el texto, sin tocar los datos; la vista enseña las del proxy, y `mostrar_resultados` las cuenta con `proxy.rowCount()`. `ERROR` encuentra lo mismo porque el filtro no distingue mayúsculas (`setFilterCaseSensitivity(…CaseInsensitive)`). `pendiente` encuentra 3 porque `setFilterKeyColumn(-1)` busca en **todas** las columnas del modelo, también en la del estado. Y `3` encuentra «Mejorar el contraste de la tabla» porque su `id` es 3: la columna 0, el ID (el identificador), está oculta en la vista, pero sigue en el modelo, y el proxy busca en el modelo. Con `setFilterKeyColumn(1)`, solo se buscaría en el título, y `3` no encontraría nada: es el «Hazlo tú» del paso 5 ([apuntes, apartado 8](../UD2-pyside6-y-qt-designer/apuntes.md#8-modelview)).

## Cuestiones sobre los apuntes

**14.** ¿En qué se diferencian PySide6, PyQt6 y Tkinter? ¿Qué es el entorno virtual `.venv` y por qué cada proyecto tiene el suyo?

**Respuesta.** *([apuntes, apartado 1](../UD2-pyside6-y-qt-designer/apuntes.md#1-herramientas-y-librerías))* PySide6 y PyQt6 son dos versiones de Qt para Python: PySide6 es la oficial, con licencia LGPL (*GNU Lesser General Public License*); PyQt6 tiene licencia GPL (*GNU General Public License*) o comercial. Las dos usan Qt Designer como editor visual. Tkinter usa otra librería, Tk, viene con Python y es más sencilla, pero no tiene un editor visual oficial. El entorno virtual es una carpeta del proyecto con su propio Python y las librerías de ese proyecto, las de `requirements.txt`, con sus versiones; cada proyecto tiene el suyo para que lo que se instala en uno no cambie ni rompa los demás.

**15.** ¿Qué diferencia hay entre usar un `QTableWidget` y usar Model/View? ¿Qué hace cada pieza (el modelo, el proxy y la vista)? ¿Por qué en el `bugtracker` el modelo es un `QStandardItemModel` y no un `QSqlTableModel`?

**Respuesta.** *([apuntes, apartado 8](../UD2-pyside6-y-qt-designer/apuntes.md#8-modelview))* Un `QTableWidget` guarda los datos dentro de la propia tabla, celda a celda: es sencillo, pero mezcla datos y vista, y ordenar o filtrar es limitado. Con Model/View, el **modelo** (`QStandardItemModel`) guarda los datos; la **vista** (`QTableView`) solo los dibuja; y el **proxy** (`QSortFilterProxyModel`), entre los dos, ordena y filtra sin tocar los datos. Un `QSqlTableModel` lee la tabla directamente de la base de datos, y así la ventana tendría SQL y se saltaría `bd.py`; con un `QStandardItemModel`, que se rellena con lo que da `bd.py`, se mantiene la regla de separación: `main.py` sin SQL.

**16.** ¿Cómo se coloca un componente propio en Qt Designer con *Promote to*? ¿Qué se ve en Qt Designer en su lugar, y qué le exige al `__init__` del componente?

**Respuesta.** *([ampliación, apartado 2](../UD2-pyside6-y-qt-designer/apuntes-ampliacion.md#2-usar-un-componente-propio-desde-qt-designer))* Qt Designer solo conoce los controles de Qt: se coloca un `QWidget` donde irá el componente, se le da su `objectName` y, con clic derecho → *Promote to…*, se indica su clase (`Buscador`) y su archivo de cabecera (`buscador.h`, del que en Python solo se usa el nombre del módulo: el código generado hace `from buscador import Buscador`). En el diseño se ve un recuadro vacío, porque Designer no sabe dibujarlo; el componente de verdad aparece al ejecutar. El código generado lo crea con el padre como primer parámetro, `Buscador(self.centralwidget)`, así que su `__init__` tiene que aceptar `parent` como primer parámetro, como todos los controles de Qt.
