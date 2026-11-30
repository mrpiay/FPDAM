# DI · Cuestionario C1 · soluciones

Las salidas son las reales: las que da cada programa al ejecutarlo, con el entorno del proyecto, sobre los archivos del paso que dice la pregunta (o sobre la aplicación de partida del `bugtracker`) y con el cambio que pide.

## Cuestiones sobre los proyectos

### `listareas`

**1.** Sobre el diseño de `listareas` (D1 y D2):

- a) Di si cada requisito es funcional o no funcional, y reescribe el que no se puede comprobar para que se pueda: «Se puede marcar una tarea como hecha»; «La aplicación es fácil de usar»; «Todo se puede hacer solo con el teclado».
- b) ¿Por qué el wireframe no lleva colores ni fuentes? ¿Por qué se dibuja antes de programar?
- c) ¿Por qué el botón se llama «Editar…», con puntos suspensivos, y «Eliminar» no?
- d) ¿Por qué si una tarea está hecha se indica con una casilla en cada fila, y no con un botón «Marcar como hecha» debajo de la lista?

**Respuesta.**

- a) «Se puede marcar una tarea como hecha» es **funcional**: dice qué hace la aplicación. Los otros dos son **no funcionales**: dicen cómo tiene que hacerlo. «Todo se puede hacer solo con el teclado» se comprueba haciendo cada tarea sin ratón. «La aplicación es fácil de usar» no se puede comprobar así escrito. Se puede reescribir, por ejemplo, así: «Una persona que no conoce la aplicación añade, marca y elimina una tarea sin ayuda y en menos de un minuto cada una». Eso se comprueba en la prueba de usabilidad del paso 8.
- b) Un wireframe decide la **estructura**: qué hay en la ventana y dónde. Los colores y las fuentes se deciden después (en `listareas`, en el paso 7), y ponerlos antes desvía la atención de lo que se está decidiendo. Se dibuja antes de programar porque cambiar un dibujo cuesta minutos, y cambiar una aplicación hecha, horas.
- c) Los puntos suspensivos avisan de que la orden **abre un diálogo** que pide algo más antes de hacerse: «Editar…» pide el texto nuevo. «Eliminar» actúa sobre la tarea seleccionada sin pedir ningún dato; la confirmación solo pregunta si se hace.
- d) Si está hecha o no es un dato de sí o no, y el control para eso es la casilla. Con una casilla en cada fila, el estado de **todas** las tareas se ve a la vez y se cambia sin salir de la lista (visibilidad del estado y reconocer mejor que recordar). Con un botón aparte habría que elegir antes la tarea, y no se vería cuáles están hechas.

([D1](../proyectos/1-listareas/guia.md#d1--qué-tiene-que-hacer-y-para-quién), [D2](../proyectos/1-listareas/guia.md#d2--el-wireframe) y [del boceto al prototipo](../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#1-del-boceto-al-prototipo).)

**2.** Parte del **paso 7**. Crea en la copia `contraste.py` con este código, que calcula el contraste con la fórmula de D3:

```python
# Calcula el contraste entre dos colores con la fórmula de D3 (WCAG)
import sys

def luminancia(color):
    # "#rrggbb" -> los tres componentes, de 0 a 255, divididos entre 255
    componentes = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lineales = []
    for c in componentes:
        if c <= 0.04045:
            lineales.append(c / 12.92)
        else:
            lineales.append(((c + 0.055) / 1.055) ** 2.4)
    rojo, verde, azul = lineales
    return 0.2126 * rojo + 0.7152 * verde + 0.0722 * azul

def contraste(color1, color2):
    claro, oscuro = sorted([luminancia(color1), luminancia(color2)], reverse=True)
    return (claro + 0.05) / (oscuro + 0.05)

# Cada argumento es un par «texto/fondo», por ejemplo #ffffff/#1f5fbf
for par in sys.argv[1:]:
    texto, fondo = par.split("/")
    valor = contraste(texto, fondo)
    if valor >= 4.5:
        nivel = "AA para texto"
    elif valor >= 3:
        nivel = "solo bordes y controles (3:1)"
    else:
        nivel = "no cumple"
    print(f"{texto} sobre {fondo}: {valor:.2f}:1 -> {nivel}")
```

Ejecútalo con estos pares y copia lo que sale:

```powershell
python contraste.py '#1a1a1a/#f5f5f5' '#595959/#ebebeb' '#ffffff/#b3261e' '#767676/#f5f5f5' '#ffffff/#ff0000' '#a0a0a0/#f0f0f0' '#767676/#ffffff' '#767676/#f0f0f0'
```

Busca en `estilos.py` dónde se usa cada uno de los cuatro primeros pares. ¿Por qué `#767676` le vale a `listareas` para el borde del campo y no le vale al `bugtracker` de partida para su texto gris de ayuda, que está sobre `#f0f0f0`? ¿Por qué el botón «Eliminar» es `#b3261e` y no el rojo puro, `#ff0000`?

**Respuesta.**

```
#1a1a1a sobre #f5f5f5: 15.96:1 -> AA para texto
#595959 sobre #ebebeb: 5.88:1 -> AA para texto
#ffffff sobre #b3261e: 6.54:1 -> AA para texto
#767676 sobre #f5f5f5: 4.17:1 -> solo bordes y controles (3:1)
#ffffff sobre #ff0000: 4.00:1 -> solo bordes y controles (3:1)
#a0a0a0 sobre #f0f0f0: 2.29:1 -> no cumple
#767676 sobre #ffffff: 4.54:1 -> AA para texto
#767676 sobre #f0f0f0: 3.99:1 -> solo bordes y controles (3:1)
```

En `estilos.py`, los cuatro primeros pares son:

- el texto de las etiquetas (`QLabel`) sobre el fondo de la ventana (`QMainWindow`);
- el texto de un botón desactivado sobre su fondo (`QPushButton:disabled`);
- el texto blanco del botón «Eliminar» sobre su rojo (`#boton_eliminar`);
- el borde del campo y de la lista sobre el fondo de la ventana.

El texto necesita **4,5:1**, pero un borde que hace falta para ver un control solo necesita **3:1**. En `listareas`, `#767676` es un **borde**: sobre la ventana da 4,17:1 y cumple. En el `bugtracker` de partida, `#767676` sería un **texto** sobre `#f0f0f0`: da 3,99:1 y no llega a 4,5:1. Sobre blanco sí llegaría (4,54:1). El contraste se calcula siempre con el fondo real, no con el blanco. El gris que tiene ahora, `#a0a0a0`, ni siquiera llega a 3:1. El texto blanco sobre el rojo puro da 4,00:1, por debajo de 4,5:1. El rojo oscuro `#b3261e` sigue viéndose rojo y da 6,54:1 ([D3](../proyectos/1-listareas/guia.md#d3--los-criterios-de-accesibilidad), [E2](../proyectos/2-bugtracker/guia.md#e2--evaluación-heurística-y-auditoría-de-accesibilidad) y [apuntes, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad)).

**3.** Parte del **paso 7**, en la misma copia de la pregunta 2. En `estilos.py`, cambia todos los `#1f5fbf` por `#4a90e2`, un azul más claro (en VS Code, `Ctrl + H` y «Reemplazar todo»). Ejecuta `python main.py` y mira la ventana. Después, con el `contraste.py` de la pregunta anterior, ejecuta:

```powershell
python contraste.py '#ffffff/#4a90e2' '#4a90e2/#ffffff' '#4a90e2/#f5f5f5'
```

Copia lo que sale. Con la tabla de contrastes del paso 7, di qué filas dejan de cumplir y cuáles siguen cumpliendo, y por qué el mismo número, 3,29:1, no cumple en unas y sí en otras.

**Respuesta.**

```
#ffffff sobre #4a90e2: 3.29:1 -> solo bordes y controles (3:1)
#4a90e2 sobre #ffffff: 3.29:1 -> solo bordes y controles (3:1)
#4a90e2 sobre #f5f5f5: 3.02:1 -> solo bordes y controles (3:1)
```

En la ventana, «Añadir», «Editar…» y la tarea seleccionada son de un azul más claro, y su texto blanco se lee peor. Así queda la tabla del paso 7:

| Fila | Con `#4a90e2` | Mínimo | ¿Cumple? |
|---|---|---|---|
| Tarea seleccionada (texto blanco sobre el azul) | 3,29:1 | 4,5:1 | No |
| Botones «Añadir» y «Editar…» (texto blanco sobre el azul) | 3,29:1 | 4,5:1 | No |
| Borde del foco del campo y de la lista, sobre blanco | 3,29:1 | 3:1 | Sí |
| Borde del foco del campo y de la lista, sobre la ventana | 3,02:1 | 3:1 | Sí, por muy poco |

El número es el mismo porque son los mismos dos colores, pero el mínimo depende de **para qué** se usan. En el botón y en la fila seleccionada, el azul es el fondo de un **texto**, que pide 4,5:1. En el foco es un **borde** que marca dónde está el foco, y le basta 3:1. Con `#4a90e2`, `listareas` incumple el criterio AC1 de D3 ([paso 7](../proyectos/1-listareas/guia.md#paso-7--los-colores) y [D3](../proyectos/1-listareas/guia.md#d3--los-criterios-de-accesibilidad)).

**4.** Parte del **paso 6**, con una base de datos vacía. Crea en la copia `teclado.py` con este código, que recorre la ventana con el teclado:

```python
# Recorre listareas con el teclado y dice dónde está el foco después de cada tecla
import sys

from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication

import bd
from ventana import VentanaListareas

def pulsar(tecla, modificador=Qt.KeyboardModifier.NoModifier):
    # Pulsa una tecla en el control que tiene el foco y dice adónde ha ido el foco
    QTest.keyClick(app.focusWidget(), tecla, modificador)
    return app.focusWidget().accessibleName()

bd.crear_bd()
app = QApplication(sys.argv)
ventana = VentanaListareas()
ventana.show()
QTest.qWaitForWindowActive(ventana)

# Dos tareas, escritas y añadidas con Intro
ventana.campo.setFocus()
for texto in ("Comprar pilas", "Repasar SQL"):
    QTest.keyClicks(ventana.campo, texto)
    pulsar(Qt.Key.Key_Return)
print("Título:", ventana.windowTitle(), "| Barra de estado:", ventana.statusBar().currentMessage())

# Tab, cuatro veces, desde el campo, sin ninguna tarea seleccionada
print("Al empezar:", app.focusWidget().accessibleName())
for vez in range(1, 5):
    print("Tab ->", pulsar(Qt.Key.Key_Tab))

# Los atajos de las etiquetas
print("Alt+T ->", pulsar(Qt.Key.Key_T, Qt.KeyboardModifier.AltModifier))
print("Flecha abajo ->", pulsar(Qt.Key.Key_Down), "| Seleccionadas:", len(ventana.lista.selectedItems()))
for vez in range(1, 4):
    print("Tab ->", pulsar(Qt.Key.Key_Tab))
print("Alt+N ->", pulsar(Qt.Key.Key_N, Qt.KeyboardModifier.AltModifier))
print("Alt+T ->", pulsar(Qt.Key.Key_T, Qt.KeyboardModifier.AltModifier))
```

Ejecútalo con `python teclado.py` y copia lo que sale. Después, en `ventana.py`, borra la línea `etiqueta_lista.setBuddy(self.lista)`, borra `tareas.db` y vuelve a ejecutarlo. Copia lo que sale.

- a) En la primera ejecución, ¿por qué las cuatro primeras `Tab` no pasan por «Editar…» ni «Eliminar», y las de después sí?
- b) ¿Por qué lo que se escribe en la terminal son los textos «Nueva tarea», «Lista de tareas»…, y quién los usa al manejar la aplicación?
- c) ¿Qué cambia en la segunda ejecución? ¿Qué criterio de D3 deja de cumplirse?

**Respuesta.** Con el paso 6 tal cual:

```
Título: listareas (2) | Barra de estado: Tarea añadida
Al empezar: Nueva tarea
Tab -> Añadir tarea
Tab -> Lista de tareas
Tab -> Nueva tarea
Tab -> Añadir tarea
Alt+T -> Lista de tareas
Flecha abajo -> Lista de tareas | Seleccionadas: 1
Tab -> Editar tarea
Tab -> Eliminar tarea
Tab -> Nueva tarea
Alt+N -> Nueva tarea
Alt+T -> Lista de tareas
```

Sin `etiqueta_lista.setBuddy(self.lista)`:

```
Título: listareas (2) | Barra de estado: Tarea añadida
Al empezar: Nueva tarea
Tab -> Añadir tarea
Tab -> Lista de tareas
Tab -> Nueva tarea
Tab -> Añadir tarea
Alt+T -> Añadir tarea
Flecha abajo -> Lista de tareas | Seleccionadas: 0
Tab -> Nueva tarea
Tab -> Añadir tarea
Tab -> Lista de tareas
Alt+N -> Nueva tarea
Alt+T -> Nueva tarea
```

- a) Mientras no hay ninguna tarea seleccionada, `actualizar_botones` desactiva «Editar…» y «Eliminar», y `Tab` se salta los controles desactivados. La flecha abajo elige una tarea (`Seleccionadas: 1`): los botones se activan y `Tab` ya pasa por ellos. Después de «Eliminar», `Tab` vuelve al campo, porque los menús no están en el orden de tabulación: se abren con `Alt + A` y `Alt + E`.
- b) Son los **nombres accesibles** (`setAccessibleName`), lo que lee el **lector de pantalla** de quien no ve la ventana. También los usa quien maneja el ordenador con la voz: por eso contienen el texto que se ve.
- c) `Alt + T` ya no lleva a la lista. La «T» de «&Tareas:» sigue subrayada, pero la etiqueta no tiene *buddy* y el atajo no lleva a ningún sitio: el foco se queda en «Añadir tarea», y al final, en «Nueva tarea». La flecha abajo, en un botón, pasa el foco al control siguiente: llega a la lista sin elegir ninguna tarea (`Seleccionadas: 0`), así que `Tab` vuelve a saltarse «Editar…» y «Eliminar». Deja de cumplirse el criterio **AC4** de D3 («Las etiquetas tienen atajo y llevan a su campo»): quien no usa el ratón tiene que llegar a la lista con `Tab`.

([Paso 6](../proyectos/1-listareas/guia.md#paso-6--el-teclado-y-los-mensajes) y [apuntes, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).)

**5.** Parte del **paso 6**, con una base de datos vacía. Crea en la copia `supr.py` con este código:

```python
# Pulsa Supr en el campo y en la lista de listareas, y responde a la confirmación con Intro
import sys

from PySide6.QtCore import QLibraryInfo, Qt, QTimer, QTranslator
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication

import bd
from ventana import VentanaListareas

def responder_con_intro():
    # La ventana de confirmación, abierta: qué dice, qué botones tiene y cuál está elegido
    mensaje = app.activeModalWidget()
    print("  Pregunta:", mensaje.windowTitle(), "|", mensaje.text())
    elegido = [boton.text() for boton in mensaje.buttons() if boton.isDefault()]
    print("  Botones:", [boton.text() for boton in mensaje.buttons()], "| Elegido:", elegido)
    QTest.keyClick(mensaje, Qt.Key.Key_Return)

bd.crear_bd()
app = QApplication(sys.argv)
# Los textos de Qt en español, como en main.py
traductor = QTranslator()
traductor.load("qtbase_es", QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath))
app.installTranslator(traductor)
ventana = VentanaListareas()
ventana.show()
QTest.qWaitForWindowActive(ventana)

for texto in ("Comprar pilas", "Repasar SQL"):
    QTest.keyClicks(ventana.campo, texto)
    QTest.keyClick(ventana.campo, Qt.Key.Key_Return)

# Supr con el foco en el campo, que tiene escrito «abc» y el cursor al principio
QTest.keyClicks(ventana.campo, "abc")
QTest.keyClick(ventana.campo, Qt.Key.Key_Home)
QTest.keyClick(ventana.campo, Qt.Key.Key_Delete)
print("Supr en el campo -> campo:", repr(ventana.campo.text()), "|", ventana.windowTitle())

# Supr con el foco en la lista y la primera tarea seleccionada
ventana.lista.setFocus()
ventana.lista.setCurrentRow(0)
print("Supr en la lista:")
QTimer.singleShot(200, responder_con_intro)
QTest.keyClick(ventana.lista, Qt.Key.Key_Delete)
print("Después ->", ventana.windowTitle(), "| Barra de estado:", repr(ventana.statusBar().currentMessage()))
```

Ejecútalo con `python supr.py` y copia lo que sale. Después, en `eliminar_tarea`, de `ventana.py`, borra el último argumento de `QMessageBox.question`, la línea `QMessageBox.StandardButton.No,` que va justo antes del paréntesis que cierra. Borra `tareas.db`, vuelve a ejecutarlo y copia lo que sale.

- a) ¿Por qué `Supr` en el campo no elimina ninguna tarea, si `accion_eliminar` tiene el atajo `Del`?
- b) ¿Qué cambia en la segunda ejecución, y por qué? ¿Qué heurísticas de Nielsen cumplen la pregunta y su botón por defecto?

**Respuesta.** Con el paso 6 tal cual:

```
Supr en el campo -> campo: 'bc' | listareas (2)
Supr en la lista:
  Pregunta: Eliminar tarea | ¿Eliminar la tarea «Comprar pilas»?
  Botones: ['&Sí', '&No'] | Elegido: ['&No']
Después -> listareas (2) | Barra de estado: 'Tarea añadida'
```

Sin el último argumento de `QMessageBox.question`:

```
Supr en el campo -> campo: 'bc' | listareas (2)
Supr en la lista:
  Pregunta: Eliminar tarea | ¿Eliminar la tarea «Comprar pilas»?
  Botones: ['&Sí', '&No'] | Elegido: ['&Sí']
Después -> listareas (1) | Barra de estado: 'Tarea eliminada'
```

- a) Mientras se escribe, `Supr` borra la letra de la derecha: el campo **se queda con la tecla** y el atajo de la acción no llega a dispararse. Por eso `abc` pasa a ser `bc`, y siguen las dos tareas. Con el foco en la lista sí se dispara `accion_eliminar`, que pregunta antes de borrar.
- b) El último argumento es el **botón por defecto**, el que responde a Intro. Con `No`, Intro no borra nada: siguen dos tareas, y en la barra sigue el mensaje anterior. Sin él, Qt elige el primer botón que acepta, «Sí»: Intro borra «Comprar pilas» y la barra dice «Tarea eliminada». La pregunta cumple la **5, prevención de errores**: dice qué tarea se va a borrar y, con «No» por defecto, quien pulsa Intro sin leer no pierde nada. También cumple la **3, control y libertad**, porque se puede decir que no, y la **1, visibilidad del estado**, porque después un mensaje dice qué ha pasado.

([Paso 6](../proyectos/1-listareas/guia.md#paso-6--el-teclado-y-los-mensajes), [D2](../proyectos/1-listareas/guia.md#d2--el-wireframe) y [apuntes, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)

**6.** En la prueba de usabilidad de `listareas` (paso 8), la persona que prueba hace esto:

- En la T2 dice «¿Dónde se marca como hecha?», recorre los menús y, al cabo de un minuto, hace clic en la casilla por casualidad.
- En la T5 añade la tarea con Intro, pero para eliminarla pulsa `Supr` con el foco en el campo, y no pasa nada.
- En la T6 cierra con `Ctrl + Q` a la primera.

Escribe la tabla de hallazgos (qué pasa, dónde, heurística o criterio, gravedad y mejora) con los problemas que salen de aquí, ordenados de más a menos grave. ¿Por qué la persona que prueba no tiene que conocer la aplicación, y por qué no se le ayuda?

**Respuesta.**

| Nº | Qué pasa | Dónde | Heurística o criterio | Gravedad | Mejora |
|---|---|---|---|---|---|
| H1 | No encuentra cómo marcar una tarea como hecha; la busca en los menús y tarda un minuto | T2 | 6. Reconocer mejor que recordar; 10. Ayuda (el *tooltip* de la lista solo sale con el ratón) | Grave: casi no termina la tarea | Una acción «&Marcar como hecha» en el menú *Editar*, con su atajo, como en el «Hazlo tú» del paso 8 |
| H2 | Pulsa `Supr` con el foco en el campo y no pasa nada, sin ningún aviso | T5 | 6. Reconocer mejor que recordar; criterio AC3 de D3 (todo con el teclado) | Molesta: termina cuando descubre cómo llegar a la lista | Que la ayuda del campo diga cómo se llega a la lista («`Alt + T`: ir a la lista») o que lo diga el mensaje de la barra de estado al añadir |

La T6 no da ningún hallazgo: `Ctrl + Q` es el atajo habitual y lo encuentra a la primera (4, coherencia y estándares).

Quien ha hecho la aplicación ya sabe dónde está cada cosa y no ve lo que a otra persona le cuesta. Si se le ayuda, el problema queda tapado y no se apunta. Por eso, si se atasca más de un minuto, la tarea cuenta como no conseguida ([paso 8](../proyectos/1-listareas/guia.md#paso-8--la-prueba-de-usabilidad) y [apuntes, apartado 7](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#7-evaluar-la-usabilidad-y-la-accesibilidad)).

### `bugtracker`

**7.** Parte de la **aplicación de partida**. Crea en su carpeta `inspeccion.py` con este código, que enseña lo que sabe un lector de pantalla de algunos controles, como Live Inspect de Accessibility Insights:

```python
# Lo que sabe un lector de pantalla de cada control del bugtracker, y por dónde pasa Tab
import sys

from PySide6.QtCore import Qt
from PySide6.QtGui import QAccessible
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication

import bd
from dialogo import DialogoIncidencia
from main import VentanaPrincipal

def nombre(control):
    # El nombre accesible que recibe el lector de pantalla (el «Name» de Live Inspect)
    return QAccessible.queryAccessibleInterface(control).text(QAccessible.Text.Name)

bd.crear_bd()
app = QApplication(sys.argv)
ventana = VentanaPrincipal()
ventana.show()
QTest.qWaitForWindowActive(ventana)
ui = ventana.ui

print("== La ventana")
for control in (ui.txtTitulo, ui.cmbTipo, ui.txtDescripcion, ui.btnNueva, ui.tblIncidencias):
    print(f"{control.objectName():15} Name: {nombre(control)!r}")
print("Tab en Descripción cambia de control:", ui.txtDescripcion.tabChangesFocus())
print("Tab en la tabla va de celda en celda:", ui.tblIncidencias.tabKeyNavigation())

print("== Tab, desde el título")
ui.txtTitulo.setFocus()
for vez in range(6):
    QTest.keyClick(app.focusWidget(), Qt.Key.Key_Tab)
    print(app.focusWidget().objectName(), end=" -> ")
print()
print("Lo que hay escrito en Descripción:", repr(ui.txtDescripcion.toPlainText()))

print("== Tab, desde el botón «Nueva…»")
ui.btnNueva.setFocus()
for vez in range(5):
    QTest.keyClick(app.focusWidget(), Qt.Key.Key_Tab)
    print(app.focusWidget().objectName(), end=" -> ")
print()

print("== El diálogo «Nueva…»")
dialogo = DialogoIncidencia(ventana)
for control in (dialogo.txtTitulo, dialogo.cmbTipo, dialogo.txtDescripcion):
    print(f"{type(control).__name__:15} Name: {nombre(control)!r}")
```

Ejecútalo con `python inspeccion.py` y copia lo que sale. Relaciona cada parte de la salida con un problema de accesibilidad de E2: qué pasa, a quién afecta y cómo se corrige. ¿Por qué el botón «Nueva…» y los campos del diálogo tienen nombre, y los campos de la ventana no?

**Respuesta.**

```
== La ventana
txtTitulo       Name: ''
cmbTipo         Name: ''
txtDescripcion  Name: ''
btnNueva        Name: 'Nueva…'
tblIncidencias  Name: ''
Tab en Descripción cambia de control: False
Tab en la tabla va de celda en celda: True
== Tab, desde el título
cmbTipo -> cmbPrioridad -> cmbEstado -> txtDescripcion -> txtDescripcion -> txtDescripcion -> 
Lo que hay escrito en Descripción: '\t\t'
== Tab, desde el botón «Nueva…»
btnAnadir -> btnLimpiar -> tblIncidencias -> tblIncidencias -> tblIncidencias -> 
== El diálogo «Nueva…»
QLineEdit       Name: 'Título (obligatorio):'
QComboBox       Name: 'Tipo:'
QTextEdit       Name: 'Descripción:'
```

| Lo que sale | Qué pasa | A quién afecta | Corrección |
|---|---|---|---|
| `Name: ''` en el título, el tipo, la descripción y la tabla | El lector de pantalla dice que hay un campo, pero no cuál | A quien usa un lector de pantalla | Unir cada etiqueta a su campo con *buddy* (y darle un atajo con `&`) o poner `accessibleName` |
| `Tab en Descripción cambia de control: False` y `'\t\t'` | `Tab` escribe un tabulador en «Descripción» y no sale del campo | A quien no usa el ratón | Marcar `tabChangesFocus` en Descripción |
| `Tab en la tabla va de celda en celda: True` y `tblIncidencias -> tblIncidencias` | En la tabla, `Tab` va de celda en celda y no sale | A quien no usa el ratón | Desmarcar `tabKeyNavigation` en la tabla |
| La tabla llega después de todos los botones | Lo principal de la ventana es lo último del orden de tabulación | A quien no usa el ratón | Un orden de tabulación lógico; en el rediseño, la tabla es casi lo único que hay |

«Modificar» y «Eliminar» no salen en el recorrido porque están desactivados: no hay ninguna fila seleccionada. Un botón tiene nombre porque el lector de pantalla usa **su propio texto**, «Nueva…». Un campo no tiene texto propio, y su nombre sale de la etiqueta **solo si está unida a él** con *buddy*. En el diálogo, `QFormLayout.addRow("&Título (obligatorio):", campo)` crea la etiqueta y la une al campo. En la ventana, las etiquetas de Qt Designer no tienen *buddy* ([E2](../proyectos/2-bugtracker/guia.md#e2--evaluación-heurística-y-auditoría-de-accesibilidad) y [Accessibility Insights for Windows, paso a paso](../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#6-accessibility-insights-for-windows-paso-a-paso)).

**8.** Parte de la **aplicación de partida**, con los datos de ejemplo recién creados (borra `bugtracker.db` y ejecuta `python datos_ejemplo.py`). Crea en su carpeta `sin_titulo.py` con este código, que intenta crear una incidencia sin título de las dos formas que tiene la aplicación:

```python
# Intenta crear una incidencia sin título, con el formulario y con «Nueva…»
import sys

from PySide6.QtCore import Qt, QTimer
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication

import bd
from main import VentanaPrincipal

def pulsar_intro():
    # La ventana que está abierta encima: qué es y qué dice; después, Intro
    abierta = app.activeModalWidget()
    print("  Se abre:", type(abierta).__name__, "|", abierta.windowTitle())
    if hasattr(abierta, "text"):
        print("  Dice:", abierta.text())
    QTest.keyClick(abierta, Qt.Key.Key_Return)

def ultima_fila():
    # Cuántas filas tiene la tabla y el título de la última
    tabla = ventana.ui.tblIncidencias
    titulo = tabla.item(tabla.rowCount() - 1, 1).text()
    return f"{tabla.rowCount()} filas; la última, {titulo!r}"

bd.crear_bd()
app = QApplication(sys.argv)
ventana = VentanaPrincipal()
ventana.show()
QTest.qWaitForWindowActive(ventana)
print("Al abrir:", ultima_fila())

print("Con el formulario: título vacío y «Añadir»")
QTimer.singleShot(200, pulsar_intro)
ventana.ui.btnAnadir.click()
print("  Después:", ultima_fila())

print("Con «Nueva…»: título vacío e Intro")
QTimer.singleShot(200, pulsar_intro)
ventana.ui.btnNueva.click()
print("  Después:", ultima_fila())
print("  Barra de estado:", ventana.statusBar().currentMessage())
```

Ejecútalo con `python sin_titulo.py` y copia lo que sale. ¿Qué heurísticas de Nielsen incumple la aplicación, según esta salida? ¿Qué cambio del rediseño (E3) lo resuelve, y por qué resolverlo así evita también tener los tipos, las prioridades y los estados escritos dos veces?

**Respuesta.**

```
Al abrir: 5 filas; la última, 'Atajo de teclado para eliminar'
Con el formulario: título vacío y «Añadir»
  Se abre: QMessageBox | Falta el título
  Dice: El título es obligatorio.
  Después: 5 filas; la última, 'Atajo de teclado para eliminar'
Con «Nueva…»: título vacío e Intro
  Se abre: DialogoIncidencia | Nueva incidencia
  Después: 6 filas; la última, ''
  Barra de estado: Incidencia añadida
```

Hay dos formas de hacer lo mismo, con **reglas distintas**:

- El formulario no deja añadir una incidencia sin título y avisa de qué falta.
- El diálogo dice «Título (obligatorio)», pero acepta un título vacío: guarda una incidencia sin título, y la barra dice «Incidencia añadida».

Incumple la **4, coherencia y estándares**, y la **5, prevención de errores**. El cambio que lo resuelve es el **C5** de E3: un solo diálogo, para crear y para editar, que no acepta un título vacío. Con una sola forma de escribir los datos, hay una sola validación, y las listas de tipos, prioridades y estados están en un solo sitio, el diálogo. La ventana ya no tiene formulario, solo la tabla ([E2](../proyectos/2-bugtracker/guia.md#e2--evaluación-heurística-y-auditoría-de-accesibilidad), [E3](../proyectos/2-bugtracker/guia.md#e3--el-rediseño) y [apuntes, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen)).

**9.** Parte de la **aplicación de partida**, con los datos de ejemplo recién creados (borra `bugtracker.db` y ejecuta `python datos_ejemplo.py`). Crea en su carpeta `confirmar.py` con este código:

```python
# Elimina la primera incidencia del bugtracker y responde a la confirmación con Intro
import sys

from PySide6.QtCore import Qt, QTimer
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication

import bd
from main import VentanaPrincipal

def responder_con_intro():
    mensaje = app.activeModalWidget()
    print("Pregunta:", mensaje.windowTitle(), "|", mensaje.text())
    elegido = [boton.text() for boton in mensaje.buttons() if boton.isDefault()]
    print("Botones:", [boton.text() for boton in mensaje.buttons()], "| Elegido:", elegido)
    QTest.keyClick(mensaje, Qt.Key.Key_Return)

bd.crear_bd()
app = QApplication(sys.argv)
ventana = VentanaPrincipal()
ventana.show()
QTest.qWaitForWindowActive(ventana)
tabla = ventana.ui.tblIncidencias
print("Al abrir:", tabla.rowCount(), "incidencias")

tabla.selectRow(0)
print("Seleccionada:", tabla.item(0, 1).text())
QTimer.singleShot(200, responder_con_intro)
ventana.ui.btnEliminar.click()
print("Después:", tabla.rowCount(), "incidencias | Barra de estado:", ventana.statusBar().currentMessage())
```

Ejecútalo con `python confirmar.py` y copia lo que sale. Compáralo con lo que salió en la pregunta 5 con `listareas`: di tres diferencias, la heurística que incumple cada una en el `bugtracker` y cómo es la confirmación del rediseño (el cambio C4 de E3).

**Respuesta.**

```
Al abrir: 5 incidencias
Seleccionada: El botón Guardar no responde
Pregunta: Eliminar incidencia | ¿Seguro que quieres eliminar la incidencia seleccionada?
Botones: ['&Yes', '&No'] | Elegido: ['&Yes']
Después: 4 incidencias | Barra de estado: Incidencia eliminada
```

| En el `bugtracker` de partida | En `listareas` | Heurística que incumple el `bugtracker` |
|---|---|---|
| El texto no dice qué incidencia se va a borrar | Dice qué tarea: «¿Eliminar la tarea «Comprar pilas»?» | 5. Prevención de errores (y 1. Visibilidad del estado) |
| Los botones dicen «Yes» y «No», en inglés: no carga la traducción de Qt | «Sí» y «No» | 2. Relación con el mundo real |
| El botón por defecto es «Yes»: Intro borra la incidencia sin leer | El botón por defecto es «No»: Intro no borra nada | 5. Prevención de errores |

Lo que sí cumple: después dice «Incidencia eliminada» (1, visibilidad del estado). En el rediseño (cambio C4), la confirmación dice el título de la incidencia, los botones están en español y «No» es el botón por defecto ([E2](../proyectos/2-bugtracker/guia.md#e2--evaluación-heurística-y-auditoría-de-accesibilidad) y [E3](../proyectos/2-bugtracker/guia.md#e3--el-rediseño)).

**10.** Sobre el rediseño del `bugtracker` (E3):

- a) ¿Qué tres preguntas se hacen para decidir la prioridad de un problema? Con ellas, di qué prioridad le darías a estos dos y por qué: «`Tab` no sale de Descripción» y «“Limpiar” no tiene *tooltip*».
- b) ¿Por qué el diseño nuevo, con la lista en la ventana y un único diálogo para crear y editar, resuelve a la vez varios problemas de E2? Di cuáles.
- c) En el rediseño, cada orden está en el menú, en la barra de herramientas y con su atajo. ¿Por qué *Salir* no está en la barra de herramientas? ¿Por qué «Editar incidencia» y «Eliminar incidencia» se desactivan cuando no hay ninguna incidencia seleccionada, y dónde?

**Respuesta.**

- a) Para decidir la prioridad se pregunta:
  - la **gravedad**: ¿impide terminar la tarea?;
  - la **frecuencia**: ¿pasa siempre o a veces?;
  - **a cuántas personas afecta**.

  «`Tab` no sale de Descripción» tiene prioridad **alta**. Impide terminar la tarea sin ratón, pasa siempre y afecta a todas las personas que usan el teclado, entre ellas las que usan lector de pantalla. «“Limpiar” no tiene *tooltip*» tiene prioridad **baja**. Molesta, pero el botón se ve y se puede probar: no impide hacer nada.
- b) Con un único diálogo hay **una sola forma** de crear y de editar. Así se resuelven varios problemas de E2 a la vez:
  - se acaban las dos reglas distintas para el título (coherencia y prevención de errores);
  - las listas dejan de estar escritas dos veces;
  - desaparece el formulario que se vaciaba después de «Modificar»;
  - desaparece el botón «Limpiar», que no decía qué limpiaba;
  - desaparece el texto gris de ayuda, que no tenía contraste suficiente.

  Además, la ventana deja más sitio a la tabla y queda más sencilla (8, diseño estético y minimalista).
- c) La barra de herramientas lleva solo las órdenes **más usadas**; el resto, como *Salir*, va solo en el menú (y con su atajo, `Ctrl + Q`). Una orden que no se puede hacer en ese momento **se desactiva**, y a la vez en el menú, en la barra y en su atajo: sin una incidencia seleccionada no hay nada que editar ni que eliminar, y es mejor no dejar pulsarlas que dar un error después (5, prevención de errores). En Qt es una sola `QAction`, así que basta con desactivarla una vez.

([E3](../proyectos/2-bugtracker/guia.md#e3--el-rediseño), [del análisis al rediseño](../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#3-del-análisis-al-rediseño) y [apuntes, apartado 6](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#6-menús-barras-de-herramientas-y-atajos).)

## Cuestiones sobre los apuntes

**11.** ¿Qué diferencia hay entre usabilidad, accesibilidad, interfaz de usuario (UI, *user interface*) y experiencia de usuario (UX, *user experience*)? Pon un ejemplo de cada una en `listareas`.

**Respuesta.** *([apuntes, apartado 1](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#1-usabilidad-accesibilidad-y-experiencia-de-usuario))*

- La **usabilidad** es lo fácil que es usar la aplicación para conseguir algo. En `listareas`, una tarea se añade escribiéndola y pulsando Intro.
- La **accesibilidad** es que la pueda usar cualquier persona, también con una discapacidad. En `listareas`, todo se hace con el teclado y cada control tiene un nombre accesible.
- La **interfaz de usuario** es lo que se ve y se toca: la ventana, el campo, la lista, los botones y los colores.
- La **experiencia de usuario** es todo lo que siente la persona al usarla: si le resulta útil, cómoda y agradable, por ejemplo que no pierda tareas y que sepa siempre qué ha pasado. Incluye la usabilidad y la accesibilidad.

**12.** Di qué heurística de Nielsen cumple o incumple cada situación:

- a) En `listareas`, después de añadir una tarea, la barra de estado dice «Tarea añadida».
- b) En `listareas`, el campo de la tarea nueva no deja escribir más de 100 caracteres.
- c) En `listareas`, en el diálogo de editar, «Cancelar» cierra sin cambiar nada.
- d) En `listareas`, una tarea se edita con el botón, con `F2` o con doble clic.
- e) En el `bugtracker` de partida, el botón «Limpiar» no dice qué limpia ni tiene *tooltip*.
- f) Una aplicación muestra «Error 23» cuando falta un dato.

**Respuesta.** *([apuntes, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen))*

- a) Cumple la **1, visibilidad del estado del sistema**.
- b) Cumple la **5, prevención de errores**: mejor impedir un texto larguísimo que avisar después.
- c) Cumple la **3, control y libertad**.
- d) Cumple la **7, flexibilidad y eficiencia**: atajos para quien tiene práctica, sin quitarle el botón a quien no la tiene.
- e) Incumple la **2, relación con el mundo real** (no dice qué limpia) y la **10, ayuda y documentación** (no tiene *tooltip*).
- f) Incumple la **9, ayudar a reconocer y corregir errores**, y la 2: el mensaje tendría que decir qué falta y qué hacer, por ejemplo «Falta el título».

**13.** ¿Cuáles son los cuatro principios de las pautas WCAG (*Web Content Accessibility Guidelines*), y qué significa cada uno? ¿Qué nivel se suele exigir y qué contraste mínimo pide para el texto normal? ¿Qué son ISO 9241 (ISO, Organización Internacional de Normalización), EN 301 549 (EN, norma europea) y el Real Decreto 1112/2018, y por qué conviene seguir los estándares?

**Respuesta.** *([apuntes, apartados 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad) y [4](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#4-estándares))*

- **Los cuatro principios de las WCAG:**
  - **perceptible**: la información se puede ver u oír, por ejemplo con buen contraste;
  - **operable**: la interfaz se puede manejar, por ejemplo con el teclado;
  - **comprensible**: el contenido y el funcionamiento se entienden;
  - **robusto**: el código funciona con las ayudas técnicas, como el lector de pantalla.
- **Niveles:** hay tres, A, AA y AAA, y se suele exigir el **AA**. En él, el texto normal necesita un contraste de al menos **4,5:1**.
- **ISO 9241** es la norma internacional de ergonomía de la interacción. Define la usabilidad como eficacia, eficiencia y satisfacción.
- **EN 301 549** es la norma europea con la que se exigen las WCAG.
- **El Real Decreto 1112/2018** las exige en España a las webs y aplicaciones del sector público.
- **Por qué seguir los estándares:** la interfaz funciona como las que ya se conocen, así que hay menos que aprender y se cometen menos errores. En accesibilidad, a veces es obligatorio.

**14.** ¿En qué se diferencian un boceto, un wireframe, un mockup y un prototipo? ¿Qué es un mapa de navegación? ¿Qué serían los dibujos de D2 de `listareas`, y qué haría falta para que fueran un mockup?

**Respuesta.** *([del boceto al prototipo](../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#1-del-boceto-al-prototipo))*

| | Qué es | Fidelidad |
|---|---|---|
| Boceto | Un dibujo a mano o muy simple, para ordenar las ideas | Muy baja |
| Wireframe | La estructura: qué hay en cada pantalla y dónde, sin colores, fuentes ni imágenes | Baja |
| Mockup | El wireframe con el aspecto final, pero sin funcionar | Media |
| Prototipo | Se puede usar en parte, por ejemplo para navegar entre pantallas | Alta |

El **mapa de navegación** dibuja las pantallas y cómo se pasa de una a otra. En `listareas`, de la ventana principal se pasa al diálogo de editar y a la confirmación de eliminar. Los dibujos de D2 son **wireframes**. Para que fueran un mockup habría que darles el aspecto final: los colores de `estilos.py`, las fuentes y los iconos.

**15.** Sobre la auditoría de accesibilidad del `bugtracker` (E2):

- a) ¿Por qué una auditoría de accesibilidad combina una herramienta automática con una revisión manual?
- b) En una aplicación de escritorio, ¿en qué consiste la revisión manual? Di cuatro cosas que se apuntan al hacerla en el `bugtracker` de partida.
- c) ¿Qué herramienta se usa con el `bugtracker`, y qué revisa cada una de sus tres partes (Live Inspect, FastPass y Color Contrast)?
- d) ¿Qué cuatro cosas se dicen de cada problema que se encuentra?

**Respuesta.** *([E2](../proyectos/2-bugtracker/guia.md#e2--evaluación-heurística-y-auditoría-de-accesibilidad) y [Accessibility Insights for Windows](../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#6-accessibility-insights-for-windows-paso-a-paso))*

- a) Las herramientas automáticas **no lo detectan todo**: analizan lo que está en el código (un nombre vacío, un contraste bajo), pero no si la aplicación se puede **usar**, por ejemplo si el orden de tabulación es lógico o si `Tab` se queda atrapado. Por eso lo automático se completa recorriendo la aplicación a mano.
- b) La revisión manual es usar la aplicación entera **solo con el teclado**. En el `bugtracker` de partida se apunta por dónde pasa `Tab` y en qué orden, si `Alt` más alguna letra lleva a algún sitio, si `Tab` sale de «Descripción» y de la tabla, y si se ve siempre qué control tiene el foco.
- c) **Accessibility Insights for Windows**, con tres partes:
  - **Live Inspect** enseña el nombre (**Name**) y el tipo de cada control, lo que sabe el lector de pantalla.
  - **FastPass** hace las comprobaciones automáticas y guía la revisión del orden de tabulación (*Tab stops*).
  - **Color Contrast** mide el contraste entre dos colores elegidos con el cuentagotas.
- d) De cada problema se dice qué ocurre, cómo se ha detectado (con el teclado, Live Inspect, FastPass o Color Contrast), a quién afecta y cómo se corrige.

**16.** ¿Qué control de Qt usarías para cada dato: el título de una incidencia, su descripción, su prioridad, si es urgente o no, el número de horas estimadas y la fecha límite? Escribe un buen mensaje para cuando falta el título y otro para confirmar que se elimina una incidencia, y di qué tiene que tener un buen mensaje. ¿En qué orden van los menús, y qué atajos estándar tienen «Nuevo», «Guardar», «Eliminar» y «Salir»?

**Respuesta.** *([apuntes, apartados 5](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#5-distribuir-los-controles-elegirlos-y-darles-aspecto) y [6](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#6-menús-barras-de-herramientas-y-atajos))*

- **El control para cada dato:**

  | Dato | Control |
  |---|---|
  | El título | `QLineEdit` |
  | La descripción | `QTextEdit` o `QPlainTextEdit` |
  | La prioridad | `QComboBox` |
  | Si es urgente o no | `QCheckBox` |
  | Las horas estimadas | `QSpinBox` |
  | La fecha límite | `QDateEdit` |

- **Los mensajes:**
  - si falta el título: «Falta el título», con el foco en ese campo;
  - para confirmar: «¿Eliminar la incidencia «Exportar a CSV»?», con «Sí» y «No» (CSV (*Comma-Separated Values*, un archivo de texto con los valores separados por comas)).

  Un buen mensaje es breve y está en el idioma del usuario. Dice qué ha pasado y qué hacer, y, si pide confirmación, deja ver qué se va a hacer.
- **Los menús** van en el orden estándar: *Archivo*, *Editar*, *Ver*… y *Ayuda* al final.
- **Los atajos estándar:** `Ctrl + N` (nuevo), `Ctrl + S` (guardar), `Supr` (eliminar) y `Ctrl + Q` (salir).
