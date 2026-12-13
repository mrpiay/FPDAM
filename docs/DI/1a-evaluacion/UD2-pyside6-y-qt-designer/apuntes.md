# DI · UD2 · Interfaces gráficas con PySide6 y Qt Designer

Lo básico que hay que saber de la UD2. Cada apartado tiene la idea clave, lo que tienes que saber y, cuando hay conceptos que se confunden, una tabla para compararlos. Los ejemplos de los apartados 1 a 8 y 17 a 19 son de una aplicación para apuntar incidencias (errores de un programa), con una tabla, un diálogo para añadirlas y una base de datos; los de los apartados 9 a 16, de una lista de tareas. Las actividades que trabajan cada apartado se indican debajo de su título. Las preguntas para comprobar que lo entiendes están en el [cuestionario C2](C2.md).

---

## 1. Herramientas y librerías

**En una frase:** para crear una interfaz gráfica se usa una librería de controles y, a menudo, un editor visual para dibujarla.

**Lo que tienes que saber**

- **Qt** es una librería de interfaces gráficas, escrita en C++, que funciona en Windows, Linux y macOS. **PySide6** es Qt para Python, la oficial, con licencia LGPL (*GNU Lesser General Public License*). **PyQt6** es otra versión de Qt para Python, con licencia GPL (*GNU General Public License*) o comercial.
- Otras librerías: **Tkinter** (viene con Python, sencilla), **JavaFX** (Java), **WPF** (*Windows Presentation Foundation*) y **WinUI** (Windows), **GTK** (*GIMP Toolkit*, Linux), y las web (HTML, *HyperText Markup Language*; CSS, *Cascading Style Sheets*, y JavaScript).
- Un **editor visual** permite colocar los controles con el ratón. El de Qt es **Qt Designer**, que viene con PySide6.
- En los proyectos se trabaja dentro de un **entorno virtual** (`.venv`) con las librerías de `requirements.txt`.

**Compara**

| | PySide6 | PyQt6 | Tkinter |
|---|---|---|---|
| Base | Qt | Qt | Tk |
| Licencia | LGPL | GPL o comercial | Libre, viene con Python |
| Editor visual | Qt Designer | Qt Designer | No tiene uno oficial |

### Qt, PySide6 y el entorno virtual

**Qt y PySide6.** **Qt** es un framework, escrito en C++, para crear interfaces gráficas **multiplataforma**: el mismo programa funciona en Windows, Linux y macOS. Desde Python se usa a través de una librería que da acceso a sus clases:

- **PySide6**, la versión **oficial**, de The Qt Company, con licencia LGPL (*GNU Lesser General Public License*);
- **PyQt6**, de otra empresa, con licencia GPL (*GNU General Public License*) o comercial.

Las dos tienen las mismas clases de Qt; lo que más las distingue es la licencia. **Tkinter** viene ya con Python y es más sencilla, pero no tiene un editor visual oficial como Qt Designer.

**El entorno virtual.** Es una carpeta del proyecto, normalmente `.venv`, con su propio Python y sus propias librerías. Sirve para que cada proyecto tenga las versiones que necesita sin mezclarse con los demás. Se crea una vez y se **activa** en cada terminal que se abre; se nota porque el indicador de la terminal empieza por `(.venv)`.

Un caso típico: ayer se instaló PySide6 y la aplicación funcionaba. Hoy, en una terminal nueva, `python main.py` dice que no encuentra el módulo `PySide6`. No se ha borrado nada: la terminal nueva no tiene el entorno activado, y `python` es el del sistema, que no tiene PySide6. Se activa el entorno y vuelve a funcionar.

**`requirements.txt`** lista las librerías del proyecto. Con `pip install -r requirements.txt`, otro equipo **reproduce** el mismo entorno.

---

## 2. Del diseño al código

**En una frase:** en Qt Designer se dibuja la ventana, `pyside6-uic` la convierte en Python y la aplicación carga ese código.

**Lo que tienes que saber**

```
incidencias.ui  ──(pyside6-uic)──►  ui_incidencias.py  ──(import y setupUi)──►  main.py
  (Designer)                            (generado)                               (tu lógica)
```

- `incidencias.ui` es un archivo XML (*Extensible Markup Language*, texto con etiquetas) con el diseño; solo lo lee Qt Designer.
- `pyside6-uic incidencias.ui -o ui_incidencias.py` genera la clase `Ui_VentanaPrincipal`. **No se edita a mano:** se sobrescribe cada vez que se regenera.
- `main.py` importa esa clase y llama a `setupUi(self)`, que crea los controles. La lógica (qué hace cada botón) va en `main.py`.
- Después de cambiar algo en Designer: guardar, regenerar con `pyside6-uic` y volver a ejecutar.

---

## 3. Controles, propiedades y layouts

**En una frase:** cada control tiene un nombre y unas propiedades, y los layouts los colocan para que se adapten al tamaño de la ventana.

**Lo que tienes que saber**

- **`objectName`**: el nombre con el que se usa el control desde el código, con un prefijo que dice qué es: `txtTitulo`, `cmbTipo`, `btnAnadir`, `tblIncidencias`.
- Propiedades habituales: `text`, `enabled` (activado o no), `toolTip` (ayuda al pasar el ratón), `accessibleName`, `placeholderText` (texto de ejemplo dentro del campo) y `tabChangesFocus` (que `Tab` salte de campo en lugar de escribir un tabulador).
- **Layouts:** `QVBoxLayout` (en vertical), `QHBoxLayout` (en horizontal), `QGridLayout` (en rejilla) y `QFormLayout` (etiqueta y campo). Sin layouts, la ventana no se adapta al cambiar de tamaño.
- **Atajo de una etiqueta:** `&Título` subraya la T y `Alt+T` lleva el foco a su **buddy**, el campo asociado.

### Construir la interfaz: controles, layouts, Qt Designer y hojas de estilo

**Elegir el control según el dato.** Un buen control impide escribir un valor imposible, y así casi no hace falta validar: es **prevención de errores**.

| Dato | Control |
|---|---|
| Uno de varios valores fijos (un aula de seis) | `QComboBox`, lista desplegable |
| Una fecha | `QDateEdit` |
| Un número con límites (de 1 a 30) | `QSpinBox` con `setRange(1, 30)` |
| Sí o no | `QCheckBox` |
| Un texto corto | `QLineEdit` |
| Un texto largo | `QTextEdit` |

**Layouts.** Un layout coloca los controles solo y los recoloca al cambiar el tamaño de la ventana.

- `QVBoxLayout`: uno debajo de otro.
- `QHBoxLayout`: uno al lado de otro.
- `QFormLayout`: parejas de etiqueta y campo; `addRow` crea la etiqueta y la une al campo.
- Un layout puede ir **dentro de otro** con `addLayout`.
- `addStretch()` añade un **espacio elástico** que ocupa lo que sobra. Delante de dos botones en un `QHBoxLayout`, los empuja a la derecha.

```python
botones = QHBoxLayout()
botones.addStretch()
botones.addWidget(self.btnAceptar)
botones.addWidget(self.btnCancelar)
```

**Qt Designer y el código generado.** Qt Designer permite dibujar la ventana en lugar de escribirla:

1. El diseño se guarda en un archivo **`.ui`**.
2. **`pyside6-uic`** lo convierte en código Python: `pyside6-uic ventana.ui -o ui_ventana.py`.
3. La clase propia de la ventana llama a **`setupUi(self)`**, que crea los controles en `self.ui`.

Cada vez que se cambia el diseño, `pyside6-uic` **regenera el archivo entero**: lo que se hubiera escrito a mano en `ui_ventana.py` se pierde. Por eso los controles se añaden en Qt Designer y la **lógica** (los `connect` y los métodos) va en la clase propia, que no se regenera.

**Hojas de estilo (QSS, *Qt Style Sheets*).** Dicen el aspecto de los controles con **reglas** parecidas al CSS (*Cascading Style Sheets*) de las páginas web. Se aplican con `setStyleSheet`; en la ventana, valen para ella y para todo lo que contiene. Conviene tenerlas en un archivo aparte, separadas de la lógica.

```css
QPushButton { padding: 6px; }
#boton_eliminar { background-color: #b3261e; color: #ffffff; }
#boton_eliminar:disabled { background-color: #ebebeb; color: #595959; }
```

- `QPushButton` se aplica a todos los botones.
- `#boton_eliminar` se aplica solo al control cuyo **`objectName`** es `boton_eliminar`. Ese nombre se le da con `setObjectName("boton_eliminar")`.
- `:disabled` es un **estado**: la regla solo vale cuando el control está desactivado.
- Estos colores, blanco sobre `#b3261e` y gris `#595959` sobre `#ebebeb` llegan al contraste mínimo de las WCAG (*Web Content Accessibility Guidelines*); el blanco sobre `red` o `lightcoral`, no.

---

## 4. Señales y slots

**En una frase:** cuando pasa algo en un control, emite una **señal**, y se ejecuta el **slot** (la función) conectado a ella.

**Lo que tienes que saber**

- Se conecta así: `self.ui.btnAnadir.clicked.connect(self.anadir_incidencia)`.
- La función se pasa **sin paréntesis**: con paréntesis (`self.anadir_incidencia()`) se ejecutaría en ese momento, y después `connect` recibiría lo que devuelve (normalmente `None`) y daría un error: `TypeError: Expected signal or callable, got "NoneType"`.
- Señales habituales: `clicked` (botón), `triggered` (acción), `textChanged` (campo de texto), `currentIndexChanged` (lista desplegable), `doubleClicked` (tabla), `selectionChanged` (selección de la tabla).
- Una **lambda** sirve para conectar algo corto o pasar un dato: `boton.clicked.connect(lambda: print("Hola"))`.
- Una señal puede conectarse a varios slots, y varios controles a un mismo slot.

**Compara**

| | `connect(self.guardar)` | `connect(self.guardar())` |
|---|---|---|
| Qué se conecta | El método | Lo que devuelve el método (normalmente `None`) |
| Cuándo se ejecuta `guardar` | Al emitirse la señal | En ese momento, una sola vez |
| Resultado | Correcto | Error o no hace nada |

### Señales, slots y eventos, paso a paso

**La idea.** Una **señal** es como un timbre, y un **slot**, lo que se hace al oírlo. El botón no sabe qué va a hacer la aplicación: solo avisa de que lo han pulsado. Es la ventana la que decide qué hacer, conectando ese aviso con uno de sus métodos. Así, el mismo botón sirve en cualquier aplicación: es el **desacoplamiento**.

```python
self.boton.clicked.connect(self.anadir_fila)
```

Se lee así: «cuando el botón emita `clicked`, ejecuta `anadir_fila`».

**Sin paréntesis.** `connect` necesita **la función misma**, para guardarla y llamarla más tarde, en cada clic. `self.anadir_fila` es la función; `self.anadir_fila()` es **llamarla ahora** y quedarse con lo que devuelve. Con paréntesis pasa esto:

1. `anadir_fila` se ejecuta una vez, en ese momento, sin que nadie haya pulsado nada.
2. Devuelve `None`, porque no tiene `return`.
3. `connect` recibe `None`, que no es una función, y da un `TypeError`. Como esto pasa en el `__init__`, la ventana ni siquiera llega a abrirse.

**Una señal, varios slots.** Una señal se puede conectar con varios slots, y al emitirse los ejecuta uno detrás de otro, **en el orden en que se conectaron**. En un buscador:

```python
self.buscador.busquedaCambiada.connect(self.proxy.setFilterFixedString)
self.buscador.busquedaCambiada.connect(self.mostrar_resultados)
```

Al escribir, primero se filtra la tabla y después `mostrar_resultados` cuenta las filas que quedan. Si se conectaran al revés, se contarían antes de filtrar, con el filtro anterior, y el número no coincidiría con lo que se ve. Por lo mismo, si un slot se conecta dos veces, se ejecuta dos veces en cada clic.

**Los eventos no se conectan.** Algunas cosas no llegan como señal, sino como **evento**: pulsar una tecla o cerrar la ventana. Qt llama directamente a un método del widget con un **nombre fijo**: `keyPressEvent` para las teclas y `closeEvent` para el cierre. Para cambiar lo que hacen, se escribe ese método en la clase (se **sobrescribe**); no hay nada que conectar.

```python
def keyPressEvent(self, evento):
    if evento.key() == Qt.Key_Right:
        self.subir_nota()
    else:
        super().keyPressEvent(evento)
```

Las teclas que el widget no usa se pasan a `super().keyPressEvent(evento)`. La clase madre no las usa y las deja pasar, y Qt las manda al **widget padre**, por ejemplo a la ventana. Así, Intro puede llegar a la ventana y guardar aunque el foco esté en un componente. Sin esa línea, el componente se quedaría con todas las teclas, también las que no usa.

### Lambdas en un bucle y el argumento `checked`

**Qué es una lambda.** Es una función pequeña, sin nombre, escrita en una línea. Estas dos formas hacen lo mismo:

```python
def mostrar():
    self.etiqueta.setText("Baja")

lambda: self.etiqueta.setText("Baja")
```

En `connect` se usa para **envolver** una llamada que lleva un dato. `connect(self.etiqueta.setText("Baja"))` no sirve, porque ejecutaría `setText` en ese momento ([apartado 4](#señales-slots-y-eventos-paso-a-paso)). La lambda envuelve la llamada para que espere al clic.

**El problema del bucle.**

```python
for nombre in ["Baja", "Media", "Alta"]:
    boton = QPushButton(nombre)
    boton.clicked.connect(lambda: self.etiqueta.setText(nombre))
```

Se esperaría que cada botón mostrara su texto, pero los tres muestran «Alta». La lambda **no copia** el valor de `nombre` al crearse: guarda **la variable** y la lee **al ejecutarse**, es decir, al pulsar el botón.

- Vuelta 1: se crea la lambda del botón «Baja»; `nombre` vale «Baja».
- Vuelta 2: se crea la lambda de «Media»; la **misma** variable `nombre` vale ahora «Media».
- Vuelta 3: se crea la lambda de «Alta»; `nombre` vale «Alta».
- El bucle termina y `nombre` se queda con «Alta».

Al pulsar cualquier botón, su lambda lee `nombre` en ese momento, y vale «Alta». Es como si las tres lambdas miraran la misma caja, y en la caja quedó lo último que se metió.

**Primer arreglo: un valor por defecto.** En Python, el valor por defecto de un parámetro se calcula **una sola vez, al crear la función**, no al llamarla:

```python
lambda texto=nombre: self.etiqueta.setText(texto)
```

Ahora cada lambda tiene su propio `texto`, que guarda el valor que tenía `nombre` en su vuelta: «Baja», «Media» o «Alta». Ya no depende de la variable del bucle.

**Pero aparece otro problema: `checked`.** La señal `clicked` **envía un dato** al emitirse: `checked`, que dice si el botón está marcado. Sirve para los botones que se quedan pulsados, como un interruptor; en un botón normal siempre vale `False`. PySide6 pasa a la lambda tantos datos de la señal como esta pueda recibir, empezando por el primer parámetro. Esta lambda tiene un parámetro, `texto`, así que `checked` entra ahí y **pisa** el valor por defecto: `texto` vale `False`, y `setText(False)` da un error, porque espera un texto.

**Arreglo completo: dos parámetros.**

```python
lambda _=False, texto=nombre: self.etiqueta.setText(texto)
```

El primer parámetro recoge `checked`; se llama `_` porque en Python ese nombre indica «aquí llega algo que no se va a usar». El segundo, `texto`, no recibe nada y conserva su valor por defecto.

| Lambda | Al pulsar «Baja» |
|---|---|
| `lambda: self.etiqueta.setText(nombre)` | Muestra «Alta»: lee `nombre` al pulsar |
| `lambda texto=nombre: self.etiqueta.setText(texto)` | `checked` pisa `texto`: error |
| `lambda _=False, texto=nombre: self.etiqueta.setText(texto)` | Muestra «Baja» |

---

## 5. Acciones, menús y barras de herramientas

**En una frase:** una `QAction` es una orden con su texto, atajo y estado, que se pone a la vez en el menú y en la barra de herramientas.

**Lo que tienes que saber**

- Se crea en Qt Designer, en el **Action Editor**, con su texto (`&Nueva incidencia...`), su atajo (`Ctrl+N`) y su ayuda.
- Se arrastra al menú y a la barra de herramientas: es la misma acción en los dos sitios.
- Su señal es **`triggered`**, que se conecta una sola vez: `self.ui.actionNueva.triggered.connect(self.nueva_incidencia)`.
- `setEnabled(False)` la desactiva en el menú y en la barra a la vez (por ejemplo, «Eliminar» si no hay nada seleccionado).
- Los puntos suspensivos («Nueva incidencia…») indican que la orden abre un diálogo.

---

## 6. Diálogos y validación

**En una frase:** un diálogo modal pide datos y bloquea la ventana principal hasta que se acepta o se cancela; antes de aceptar, se validan los datos.

**Lo que tienes que saber**

- Un diálogo es una clase que hereda de **`QDialog`**. `exec()` lo muestra en modo **modal** y devuelve verdadero si se aceptó y falso si se canceló.
- **`accept()`** y **`reject()`** lo cierran. El botón Aceptar se conecta a un método de **validación**, que solo llama a `accept()` si los datos son correctos.
- Si algo está mal, se avisa (por ejemplo, con `QMessageBox.warning`), se pone el foco en el campo y el diálogo **sigue abierto**.
- **`QMessageBox`** da los mensajes estándar: `information`, `warning`, `critical` y `question` (para confirmar).
- El mismo diálogo puede servir para **crear** (vacío) y para **editar** (con los datos ya rellenos).

### Diálogos y validación, paso a paso

**Diálogos modales.** Un diálogo **modal** bloquea la ventana principal hasta que se cierra: no se puede tocar nada más.

```python
dialogo = Dialogo(self)
if not dialogo.exec():
    return
bd.insertar(*dialogo.datos())
```

- `exec()` muestra el diálogo y **espera** a que se cierre. Devuelve verdadero si se acepta y falso si se cancela.
- Cerrar el diálogo lo **oculta**, no lo destruye. El objeto sigue existiendo mientras la variable `dialogo` lo guarde, con sus campos y lo que se escribió en ellos. Por eso `dialogo.datos()` funciona después de cerrarlo.
- `datos()` devuelve una tupla con los valores. El `*` la **desempaqueta**: pasa cada valor como un argumento separado, en orden. `insertar(*("Hola", "Alta"))` es lo mismo que `insertar("Hola", "Alta")`.

**`strip()` antes de comprobar.** Lo que se escribe en un campo puede llevar espacios al principio o al final sin que se vean. `strip()` los quita:

| Se escribe | Tras `strip()` | Longitud |
|---|---|---|
| `"   "` | `""` | 0 |
| `"  hola  "` | `"hola"` | 4 |
| dos espacios, 99 letras y dos espacios | las 99 letras | 99 |

Por eso se aplica **antes** de comprobar si el campo está vacío o es demasiado largo: si no, un título de solo espacios pasaría por bueno, y uno con espacios de más se rechazaría por largo.

**Un texto vacío no es `NULL`.** `NULL` significa «no hay ningún dato». `""` es un dato: un texto que no tiene letras. Una columna `NOT NULL` frena el primero, pero **no el segundo**. Si un título de solo espacios llega a la base de datos, tras `strip()` es `""`, el `NOT NULL` no protesta y se guarda un registro sin título. Por eso los datos se validan en el código, antes de guardarlos.

**Validar en un diálogo.** «Aceptar» no se conecta directamente con `accept()`, que cerraría el diálogo siempre, sino con un método `validar`:

```python
def validar(self):
    titulo = self.txtTitulo.text().strip()
    if not titulo:
        QMessageBox.warning(self, "Falta el título", "Escribe un título: es obligatorio.")
        return
    self.accept()
```

Si falta algo, avisa y hace `return`, sin `accept()`: el diálogo **sigue abierto** con lo escrito, para corregirlo. Solo cuando todo está bien llama a `accept()`, que lo cierra como aceptado.

---

## 7. Datos con SQLite

**En una frase:** la aplicación guarda los datos en una base de datos SQLite, y todo el SQL (*Structured Query Language*, el lenguaje de las bases de datos) va en un archivo aparte.

**Lo que tienes que saber**

- **SQLite** es una base de datos en un solo archivo (`incidencias.db`), sin servidor. Python la trae: `import sqlite3`.
- Las operaciones básicas, **CRUD** (*Create, Read, Update, Delete*): crear (`INSERT`), leer (`SELECT`), actualizar (`UPDATE`) y borrar (`DELETE`).
- Los datos se pasan con **`?`** y no pegados en el texto de la consulta: así no se rompe con una comilla y se evita la **inyección SQL**.
- `row_factory = sqlite3.Row` permite leer cada columna por su nombre (`fila["titulo"]`); `CREATE TABLE IF NOT EXISTS` crea la tabla solo si no existe; y **`commit()`** guarda los cambios: sin él, lo que hacen `INSERT`, `UPDATE` y `DELETE` se pierde.
- **Separación:** `bd.py` tiene todo el SQL y no usa ningún control; `main.py` tiene la interfaz y no tiene SQL. Si se cambia de base de datos, solo se toca `bd.py`.

---

## 8. Model/View

**En una frase:** los datos están en un **modelo** y la **vista** solo los muestra; entre los dos, un **proxy** ordena y filtra sin tocar los datos.

**Lo que tienes que saber**

- **`QTableWidget`**: la tabla guarda los datos dentro, celda a celda. Sencillo, pero mezcla datos y vista.
- **Model/View**: un modelo (`QStandardItemModel`) con los datos, una vista (`QTableView`) que los dibuja y, entre los dos, un **`QSortFilterProxyModel`** que ordena y filtra.
- Al ordenar o filtrar, la fila que se ve no es la misma que la del modelo. **`mapToSource`** traduce la fila de la vista a la del modelo, para modificar o borrar la incidencia correcta.
- La columna del **ID** (el identificador) se oculta (`setColumnHidden`), pero sigue en el modelo: identifica la incidencia aunque cambie su posición.
- El modelo puede ser un **`QStandardItemModel`**, que se rellena con los datos que da `bd.py` (así `main.py` sigue sin SQL), o un **`QSqlTableModel`** (módulo `QtSql`), que lee la tabla directamente de la base de datos, pero se salta `bd.py`.

**Compara**

| | `QTableWidget` | Model/View (`QTableView` + modelo + proxy) |
|---|---|---|
| Dónde están los datos | Dentro de la tabla | En el modelo |
| Ordenar y filtrar | Limitado | Con el proxy, sin tocar los datos |
| Uso | Tablas pequeñas y sencillas | Aplicaciones con datos que cambian |

### Proxy, filtros y `mapToSource`

**La idea.** En Model/View, los datos y lo que se ve están separados en piezas:

```
modelo  ──►  proxy  ──►  vista (la tabla)
(datos)     (filtra y    (dibuja lo que
             ordena)      le da el proxy)
```

- El **modelo** guarda **todos** los datos.
- La **vista** solo **dibuja** filas y gestiona la selección. No guarda datos.
- El **proxy** se pone en medio. La vista no mira el modelo, sino el proxy, y el proxy le enseña una versión **filtrada u ordenada** del modelo, **sin cambiarlo**. Es como unas gafas: los datos son los mismos y lo que cambia es cómo se ven.

```python
proxy = QSortFilterProxyModel()
proxy.setSourceModel(modelo)
tabla.setModel(proxy)
```

**Filtrar.** Cada vez que cambia el texto del filtro, el proxy recorre las filas **del modelo** y deja pasar solo las que lo contienen. Las demás no se borran: siguen en el modelo, pero la vista no las recibe. De ahí salen tres consecuencias:

- Si la vista **oculta** una columna, por ejemplo el ID, la columna sigue en el modelo y, si el proxy busca en todas las columnas (`-1`), **sigue buscando en ella**. Al buscar «4», aparece la fila con ID 4, aunque no se vea ningún 4.
- Si un dato no está en el modelo, sino solo en la base de datos, como una descripción larga, el proxy **no puede encontrarlo**.
- `setFilterKeyColumn` dice en qué columna **del modelo** se busca: `-1`, en todas; `1`, solo en la columna 1. Lo que oculte la vista no cambia nada.

**Ordenar.** Al pulsar la cabecera de una columna, el proxy reordena lo que enseña. El modelo sigue en el orden en que se cargó.

**Dos numeraciones de filas.** Como el proxy filtra y reordena, la vista y el modelo **numeran sus filas por separado**. Con cinco registros cargados por orden de `id`, filtrados por «Pendiente» y ordenados por título:

| Fila del modelo | `id` | Título | Estado |
|---|---|---|---|
| 0 | 1 | Botón no responde | Pendiente |
| 1 | 2 | Exportar a CSV | Pendiente |
| 2 | 3 | Mejorar contraste | En proceso |
| 3 | 4 | Fallo al abrir | Resuelta |
| 4 | 5 | Ordenar por fecha | Pendiente |

| Fila de la vista | `id` | Título | Fila del modelo |
|---|---|---|---|
| 0 | 1 | Botón no responde | 0 |
| 1 | 2 | Exportar a CSV | 1 |
| 2 | 5 | Ordenar por fecha | **4** |

Se elige «Ordenar por fecha» y se pulsa «Eliminar». La selección dice «fila 2», pero es la fila 2 **de la vista**. Si se lee la fila 2 del modelo, se obtiene el `id` 3, y se borra «Mejorar contraste», que ni siquiera se ve, **sin ningún error**. Hay que traducir la fila con **`mapToSource`**:

```python
indice_vista = tabla.selectionModel().selectedRows()[0]
fila = proxy.mapToSource(indice_vista).row()
```

El proxy sabe qué fila del modelo hay detrás de cada fila que enseña, y `mapToSource` se lo pregunta: aquí devuelve la 4, el `id` 5.

**Por qué el fallo no se ve al probar.** Sin filtro y sin ordenar, las dos numeraciones coinciden (0 con 0, 1 con 1…), y el código sin `mapToSource` funciona por casualidad. El fallo solo aparece al filtrar u ordenar. Por eso conviene probar así: buscar algo, ordenar por una columna y entonces eliminar.

---

## 9. Cómo arranca una aplicación: `QApplication` y el bucle de eventos

*Para la actividad: [A21 · MiniDI: una ventana y su ejecutable](actividades/A21-minidi-y-su-ejecutable.md).*

**En una frase:** una aplicación con ventanas no termina al llegar al final del código: se queda en el **bucle de eventos**, esperando clics y teclas, hasta que se cierra la ventana.

**Lo que tienes que saber**

```python
def main():
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

- **`QApplication(sys.argv)`** conecta el programa con el sistema (pantalla, ratón, teclado). Solo hay una, y tiene que existir **antes que cualquier ventana**. `sys.argv` son las opciones con las que se lanzó el programa, que Qt también lee.
- Crear la ventana no la enseña: **`show()`** la hace visible.
- **`app.exec()`** arranca el bucle de eventos: espera un evento, ejecuta el slot que le corresponde y vuelve a esperar. El programa se queda en esa línea hasta que se cierra la última ventana. Sin `exec()`, el programa llegaría al final y la ventana desaparecería nada más abrirse.
- **Mientras se ejecuta un slot, el bucle está parado:** si un slot tarda mucho, la ventana se queda congelada.
- **`sys.exit(…)`** termina el programa con el resultado de `exec()` (0 si todo ha ido bien).
- **`if __name__ == "__main__":`** solo se cumple al ejecutar el archivo (`python main.py`). Al importarlo desde otro (`import main`), no, y no se abre ninguna ventana.

**Compara**

| | Programa de terminal | Aplicación con ventanas |
|---|---|---|
| Cómo se ejecuta | De arriba abajo, y termina | Prepara la ventana y se queda en `app.exec()` |
| Quién decide qué se ejecuta | El orden del código | Los eventos: cada clic o tecla llama a su slot |
| Cuándo termina | Al llegar al final | Al cerrar la última ventana |

---

## 10. Lo básico de Python para una ventana: clases, `self` y métodos

*Para la actividad: [A21 · MiniDI: una ventana y su ejecutable](actividades/A21-minidi-y-su-ejecutable.md), y todas las siguientes.*

**En una frase:** cada ventana es una **clase** que hereda de una de Qt; en su `__init__` se crean sus controles, y sus **métodos** son lo que hace.

**Lo que tienes que saber**

```python
from PySide6.QtWidgets import QMainWindow, QPushButton


class VentanaPrincipal(QMainWindow):

    def __init__(self):
        super().__init__()
        self.boton_anadir = QPushButton("Añadir")
        self.boton_anadir.clicked.connect(self.anadir_tarea)

    def anadir_tarea(self):
        print("Añadir")
```

- **`import bd`** trae un módulo entero (se usa como `bd.insertar_tarea`); **`from PySide6.QtWidgets import QPushButton`** trae solo un nombre, que se usa directamente. Un archivo propio, como `bd.py` o `ventana.py`, es un módulo más.
- **`class VentanaPrincipal(QMainWindow):`** crea una clase que **hereda** de `QMainWindow`: ya sabe ser una ventana, y se le añade lo propio.
- **`__init__`** es el **constructor**: se ejecuta al crear el objeto, `VentanaPrincipal()`. **`super().__init__()`** ejecuta antes el de `QMainWindow`, que crea de verdad la ventana de Qt; por eso va lo primero.
- **`self`** es el propio objeto, la ventana. Todo método lo recibe como primer parámetro.
- Lo que se guarda en **`self`** (`self.boton_anadir`) queda en la ventana y se puede usar desde **otros métodos**. Lo que se guarda en una variable normal (`fila = QHBoxLayout()`) solo existe mientras se ejecuta ese método.
- Un **método** es una función de la clase. `self.anadir_tarea` (sin paréntesis) es el método; `self.anadir_tarea()` lo ejecuta.

**Compara**

| | `self.campo = QLineEdit()` | `fila = QHBoxLayout()` |
|---|---|---|
| Dónde queda | En la ventana | Solo dentro del `__init__` |
| Se puede usar desde otro método | Sí | No (`NameError`) |
| Para qué | Controles que se leen o se cambian después | Lo que solo hace falta para montar la ventana |

---

## 11. SQLite desde Python: ruta, conexión y tuplas

*Para la actividad: [A23 · SQLite desde Python](actividades/A23-sqlite-desde-python.md).*

**En una frase:** la base de datos va junto al código, cada consulta abre y cierra la conexión pase lo que pase, y las filas llegan como tuplas.

**Lo que tienes que saber**

```python
RUTA = Path(__file__).with_name("tareas.db")


def ejecutar_sql(sql, valores=()):
    conexion = sqlite3.connect(RUTA)
    try:
        cursor = conexion.execute(sql, valores)
        filas = cursor.fetchall()
        conexion.commit()
        return filas
    finally:
        conexion.close()
```

- **`Path(__file__).with_name("tareas.db")`**: `__file__` es la ruta del propio archivo de código, y `with_name` cambia su nombre por `tareas.db`. Con una ruta relativa, `"tareas.db"`, el archivo se buscaría en la carpeta desde la que se lanza el programa, y desde otra carpeta se crearía una base de datos nueva y vacía.
- **`try` / `finally`**: lo que va en `finally` se ejecuta siempre, también si la consulta falla. La conexión se cierra y el archivo no queda bloqueado. El `return` dentro del `try` también pasa por el `finally`.
- **`fetchall()`** devuelve una lista con una **tupla** por fila: `SELECT id, texto FROM tareas` da `[(1, 'Estudiar'), (2, 'Repasar')]`. `fila[0]` es el primer valor; `for id_tarea, texto in filas:` reparte cada tupla en dos variables.
- Los valores van en una tupla aunque sea uno: `(texto,)`, con la coma. `(texto)` es solo `texto` entre paréntesis.
- **`CREATE TABLE IF NOT EXISTS`** no cambia una tabla que ya existe: si se añade una columna al `CREATE TABLE`, una base de datos antigua no la tiene. Se borra el archivo (si los datos son de prueba) o se cambia la tabla con `ALTER TABLE … ADD COLUMN`.

**Compara**

| | `RUTA = "tareas.db"` | `RUTA = Path(__file__).with_name("tareas.db")` |
|---|---|---|
| Dónde se busca | En la carpeta desde la que se lanza el programa | Junto a `bd.py` |
| Lanzado desde otra carpeta | Crea otra base de datos, vacía | Usa la de siempre |

### SQLite paso a paso

**La idea.** Trabajar con una base de datos se parece a trabajar con un documento: se abre, se hacen cambios, se guarda y se cierra. Esta función hace esos pasos para cualquier consulta:

```python
def ejecutar_sql(sql, valores=()):
    conexion = sqlite3.connect(RUTA)
    cursor = conexion.execute(sql, valores)
    filas = cursor.fetchall()
    conexion.commit()
    conexion.close()
    return filas
```

1. **`connect`** abre la base de datos, que es un archivo. Si el archivo no existe, lo crea vacío.
2. **`execute`** ejecuta la consulta y devuelve un **cursor**. El cursor es como un marcador que señala los resultados, pero **todavía no los ha leído**.
3. **`fetchall()`** lee todos los resultados y los devuelve como una lista de tuplas, una por fila. Los lee **a través de la conexión**, así que tiene que ir **antes de cerrarla**. Si se pone después de `close()`, da un error con cualquier consulta, también con un `INSERT`.
4. **`commit()`** confirma los cambios: es el «guardar» del documento. Sin él, al cerrar la conexión los cambios **se descartan**, como al cerrar un documento sin guardar. La aplicación parece funcionar, pero al volver a abrirla no hay nada.
5. **`close()`** cierra la conexión.

Como todas las consultas pasan por esta función, esos pasos se escriben una sola vez.

**`CREATE TABLE IF NOT EXISTS`.** La tabla se crea al arrancar la aplicación. Sin `IF NOT EXISTS`, la segunda vez daría un error, porque la tabla ya existe. Con él, solo se crea la primera vez. Pero ojo: si la tabla ya existe, **no hace nada, aunque su definición haya cambiado**. Si se añade una columna en el `CREATE TABLE`, en un equipo nuevo funciona, pero en uno que ya tenía la base de datos la columna no existe y las consultas que la usan fallan. Una tabla existente se cambia con `ALTER TABLE … ADD COLUMN`.

**`AUTOINCREMENT`.** Con `id INTEGER PRIMARY KEY`, la base de datos pone sola el `id` de cada fila nueva: el siguiente al mayor que existe. Con `AUTOINCREMENT`, además, **nunca reutiliza** un `id` borrado. Con los registros 1, 2 y 3, si se borra el 3:

- con `AUTOINCREMENT`, el siguiente es el **4**;
- sin él, el siguiente es otra vez el **3**.

Importa porque, si algo guardaba todavía el `id` 3 (una lista sin recargar, otro programa), con el 3 reutilizado apuntaría a un registro distinto.

**Rutas relativas.** Con `RUTA = "datos.db"`, el archivo se busca en la **carpeta desde la que se lanza** el programa, no en la carpeta del código. Si se lanza desde la carpeta del proyecto, encuentra los datos. Si se lanza desde otra carpeta, no encuentra el archivo, `connect` crea uno nuevo y vacío, y parece que los datos se han perdido. `Path(__file__).with_name("datos.db")` usa la ruta del propio archivo de código (`__file__`) y pone la base de datos siempre a su lado.

---

## 12. Las filas de una lista: roles y casillas

*Para la actividad: [A23 · SQLite desde Python](actividades/A23-sqlite-desde-python.md).*

**En una frase:** cada fila de un `QListWidget` es un `QListWidgetItem` que guarda varios datos, cada uno con su **rol**, y puede tener una casilla.

**Lo que tienes que saber**

```python
elemento = QListWidgetItem(texto)                        # DisplayRole: lo que se ve
elemento.setData(Qt.ItemDataRole.UserRole, id_tarea)     # UserRole: no se ve
elemento.setFlags(elemento.flags() | Qt.ItemFlag.ItemIsUserCheckable)
elemento.setCheckState(Qt.CheckState.Unchecked)
self.lista.addItem(elemento)
```

- **`DisplayRole`** es el texto que se ve; **`UserRole`**, un hueco libre para la aplicación, que no se ve: ahí va el `id` de la tarea, para borrar o cambiar **esa** y no otra con el mismo texto. Se lee con `elemento.data(Qt.ItemDataRole.UserRole)`.
- **`ItemIsUserCheckable`** permite cambiar la casilla de la fila; **`setCheckState`** le da su estado (`Checked` o `Unchecked`) y hace que se vea. `checkState()` lo lee.
- La señal **`itemChanged`** avisa de que una fila ha cambiado (por ejemplo, su casilla) y pasa esa fila. Una fila que **todavía no está en la lista** no la emite: por eso se prepara entera antes de `addItem`.
- Con el foco en la lista, **`Espacio`** cambia la casilla de la fila actual.
- **`selectedItems()`** devuelve las filas seleccionadas; `itemSelectionChanged` avisa cuando cambia la selección; `itemDoubleClicked`, del doble clic en una fila.
- **Recargar:** después de cada cambio en la base de datos, `clear()` y volver a llenar. Así cada fila tiene su `id` y la lista enseña lo que hay guardado. Dentro del slot de `itemChanged` no se recarga: vaciar la lista mientras emite la señal borraría la fila que la está emitiendo.

**Compara**

| Rol | Qué guarda | Se ve | Ejemplo en una lista de tareas |
|---|---|---|---|
| `DisplayRole` | El texto | Sí | «Repasar SQL» |
| `UserRole` | Lo que necesite la aplicación | No | El `id`, 3 |
| `CheckStateRole` | El estado de la casilla | Sí, como casilla | Hecha o pendiente |

---

## 13. Diálogos estándar: confirmar y pedir un texto

*Para la actividad: [A24 · Menús, diálogos y ventanas](actividades/A24-menus-dialogos-y-ventanas.md).*

**En una frase:** Qt trae diálogos ya hechos para preguntar y para pedir un dato; los dos son **modales**: esperan la respuesta antes de seguir.

**Lo que tienes que saber**

```python
respuesta = QMessageBox.question(
    self, "Eliminar tarea", "¿Eliminar la tarea «Repasar SQL»?",
    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
    QMessageBox.StandardButton.No,
)
texto, aceptado = QInputDialog.getText(
    self, "Editar tarea", "Tarea:", QLineEdit.EchoMode.Normal, "Repasar SQL"
)
```

- **`QMessageBox.question`** recibe la ventana, el título, el texto, los botones (unidos con `|`) y el botón **por defecto**, y devuelve el que se ha pulsado. Para borrar, el de por defecto es «No»: Intro sin leer no borra nada. `Esc` también responde «No».
- **`QInputDialog.getText`** recibe la ventana, el título, la etiqueta, cómo se ve lo escrito (`Normal`) y el texto inicial; devuelve **dos valores**: el texto y si se pulsó «Aceptar».
- Los textos de los botones salen en inglés si no se carga la traducción de Qt. Con `QTranslator` y el archivo `qtbase_es` (viene con PySide6, en la carpeta que da `QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)`), instalado en la aplicación con `installTranslator`, salen «Sí», «No», «Aceptar» y «Cancelar».
- Para un diálogo con varios campos, un `QDialog` propio (apartado 6).

---

## 14. El teclado en el código: atajos, buddy y nombres accesibles

*Para las actividades: [A22 · Controles y layouts](actividades/A22-controles-y-layouts.md), [A24 · Menús, diálogos y ventanas](actividades/A24-menus-dialogos-y-ventanas.md) y [A26 · Qt Designer](actividades/A26-qt-designer.md).*

**En una frase:** lo que en Qt Designer son propiedades, en código son métodos: `setBuddy`, `setShortcut`, `setAccessibleName`, `setToolTip` y `setPlaceholderText`.

**Lo que tienes que saber**

```python
etiqueta = QLabel("&Nueva tarea:")
etiqueta.setBuddy(self.campo)
self.campo.setAccessibleName("Nueva tarea")
self.campo.setPlaceholderText("Escribe una tarea y pulsa Intro")
self.accion_eliminar = QAction("E&liminar tarea", self)
self.accion_eliminar.setShortcut("Del")
self.menuBar().addMenu("&Editar").addAction(self.accion_eliminar)
self.statusBar().showMessage("Tarea eliminada", 3000)
```

- La **`&`** de una etiqueta subraya la letra; `Alt` más esa letra lleva el foco a su ***buddy***. En un menú, abre el menú. Cada atajo de la ventana, con una letra distinta.
- **`setShortcut`** da a una acción su atajo: `"Del"` (`Supr`), `"F2"`, `"Ctrl+Q"`. Una acción desactivada no responde a su atajo. Un campo de texto con el foco se queda con las teclas que usa al escribir (`Supr` borra una letra).
- **`setAccessibleName`** es lo que lee el lector de pantalla. Tiene que contener el texto que se ve (si el botón dice «Editar…», «Editar tarea»), para que quien maneja el ordenador con la voz pueda nombrarlo.
- **`setToolTip`** es la ayuda que sale con el ratón encima; es buen sitio para decir el atajo. **`setPlaceholderText`** es un ejemplo dentro del campo vacío: desaparece al escribir, así que no sustituye a la etiqueta.
- **`statusBar().showMessage(texto, milisegundos)`** deja un mensaje en la barra de estado de la `QMainWindow`.

**Compara**

| | Etiqueta con `&` y *buddy* | Acción con `setShortcut` |
|---|---|---|
| Qué hace el atajo | Lleva el foco a un control | Ejecuta una orden |
| Tecla | `Alt` + la letra subrayada | La que se elija (`Supr`, `F2`, `Ctrl+Q`) |
| Dónde se ve | La letra subrayada | En el menú, junto a la orden |

---

## 15. Hojas de estilo (QSS)

*Para la actividad: [A25 · Hojas de estilo](actividades/A25-hojas-de-estilo.md).*

**En una frase:** el aspecto de los controles se escribe en una hoja de estilo QSS (*Qt Style Sheets*), con reglas parecidas al CSS de las páginas web, en un archivo aparte.

**Lo que tienes que saber**

```css
QPushButton { background-color: #1f5fbf; color: #ffffff; border: 2px solid #1f5fbf; }
#boton_eliminar { background-color: #b3261e; border-color: #b3261e; }
QPushButton:disabled, #boton_eliminar:disabled { color: #595959; border: 2px dashed #595959; }
```

- Cada regla tiene un **selector** y, entre llaves, sus **propiedades**: `background-color` (fondo), `color` (texto), `border` (grosor, estilo y color del borde), `padding` (margen interior), `placeholder-text-color` (el texto de ejemplo de un campo).
- Selectores: el nombre de una clase (`QPushButton`, todos los botones); `#nombre`, el control con ese **`objectName`** (`setObjectName`); un **estado** detrás de `:` (`:disabled`, `:focus`, `:hover`); una **parte** detrás de `::` (`QListWidget::item:selected`, la fila seleccionada). Varios selectores, separados por comas.
- **`setStyleSheet`** en la ventana aplica la hoja a ella y a todo lo que contiene. La hoja va en su propio archivo (`estilos.py`): el aspecto, separado de la lógica.
- Una regla con `#` **pesa más** que una con la clase, esté donde esté; entre reglas que pesan lo mismo, gana la última. Por eso los estados del control con `#` se repiten con su `#`.
- Cada color de texto, con al menos **4,5:1** de contraste con su fondo, y que ningún estado se distinga solo por el color ([UD1, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad)).

**Compara**

| Selector | A qué se aplica |
|---|---|
| `QPushButton` | A todos los botones |
| `#boton_eliminar` | Al control con `objectName` `boton_eliminar` |
| `QPushButton:disabled` | A los botones, solo mientras están desactivados |
| `QListWidget::item:selected` | A la fila seleccionada de las listas |

---

## 16. La inyección SQL

*Para la actividad: [A23 · SQLite desde Python](actividades/A23-sqlite-desde-python.md).*

**En una frase:** si el texto que se escribe se **pega** dentro del SQL, quien lo escribe puede cambiar la consulta; con `?`, el texto nunca es SQL.

**Lo que tienes que saber**

```python
# MAL: el texto forma parte de la orden
conexion.executescript("INSERT INTO tareas (texto) VALUES ('" + texto + "')")
# BIEN: la orden y el dato van por separado
conexion.execute("INSERT INTO tareas (texto) VALUES (?)", (texto,))
```

- Con el texto `x'); DELETE FROM tareas; --`, la versión mal hecha ejecuta `INSERT INTO tareas (texto) VALUES ('x'); DELETE FROM tareas; --')`: la `'` cierra el texto, el `;` termina la sentencia, `DELETE FROM tareas;` es una sentencia nueva que borra todas las filas y `--` convierte en comentario el `')` que añadía el programa.
- Sin mala intención también falla: un apóstrofo, como en `Revisar l'agenda`, cierra el texto antes de tiempo y da un error de sintaxis.
- **`executescript`** ejecuta todas las sentencias del texto; **`execute`**, solo una (con dos, da `You can only execute one statement at a time`). Pero `execute` no basta: el apóstrofo sigue rompiendo la consulta y hay inyecciones que caben en una sentencia, como `' OR '1'='1` en un `WHERE`.
- La única forma segura es la **consulta parametrizada**: los datos siempre en `?`, en una tupla aparte.

**Compara**

| Cómo se hace la consulta | `Revisar l'agenda` | `x'); DELETE FROM tareas; --` |
|---|---|---|
| Texto pegado, con `executescript` | Error de sintaxis | Borra todas las tareas |
| Texto pegado, con `execute` | Error de sintaxis | Error: una sola sentencia |
| Con `?` | Se guarda tal cual | Se guarda tal cual |

### Los valores de una consulta y la inyección SQL

**La idea.** Una consulta tiene dos partes: la **orden** (el SQL) y los **datos** (lo que escribe quien usa la aplicación). Mientras vayan separados, no hay problema. Si se mezclan, los datos pueden convertirse en órdenes.

**Los `?` y la tupla.** Cada `?` es un hueco que se rellena con un valor de la tupla, **por orden**: el primer `?` con el primer valor, el segundo con el segundo, y así.

```python
conexion.execute(
    "UPDATE registros SET titulo = ?, estado = ? WHERE id = ?",
    (titulo, estado, id_registro)
)
```

Si se pone el `id` el primero, `(id_registro, titulo, estado)`, todo se desplaza: el título recibe el `id`, el estado recibe el título y el `WHERE` busca `id = estado`. SQLite no da ningún error al comparar un número con un texto: simplemente ninguna fila cumple la condición y **no se cambia nada**, en silencio.

Los valores van siempre en una **tupla**, aunque sea uno solo. `(id_registro,)`, con la coma, es una tupla de un elemento. `(texto)`, sin coma, **no es una tupla**: los paréntesis solo agrupan y queda el texto tal cual. `sqlite3` lo tomaría como una secuencia de letras, un valor por letra, y daría un error porque hay más valores que huecos.

**La inyección SQL.** Aparece cuando lo que se escribe se **pega** dentro del SQL:

```python
conexion.executescript("INSERT INTO registros (texto) VALUES ('" + texto + "')")
```

Con un texto normal, como `Comprar pan`, queda `INSERT INTO registros (texto) VALUES ('Comprar pan')`, y funciona. Pero si alguien escribe `x'); DELETE FROM registros; --`, queda:

```sql
INSERT INTO registros (texto) VALUES ('x'); DELETE FROM registros; --')
```

1. `'x'` y `);` cierran el `INSERT`: se guarda un registro con el texto «x».
2. `DELETE FROM registros;` es una **orden nueva**, que borra todos los registros. La tabla sigue existiendo, vacía; `DROP TABLE` la borraría.
3. `--` empieza un **comentario**: el `')` que añadía el programa detrás deja de contar y no da error.

`executescript` ejecuta varias sentencias seguidas. `execute` solo admite una, pero el comentario basta para hacer daño. Un formulario de acceso que pega el nombre:

```sql
SELECT * FROM usuarios WHERE nombre = 'admin' --' AND clave = '…'
```

Con el nombre `admin' --`, el `'` cierra el nombre y todo lo que va detrás de `--`, incluida la comprobación de la clave, es un comentario. Se entra como `admin` con cualquier contraseña.

No hace falta mala intención para que falle: un nombre con apóstrofo, como `O'Brien`, cierra la comilla antes de tiempo y la consulta da un error de sintaxis.

**La solución: una consulta parametrizada.**

```python
conexion.execute("INSERT INTO registros (texto) VALUES (?)", (texto,))
```

La orden y el dato viajan **por separado**: `sqlite3` recibe el SQL con su hueco y, aparte, el valor. El valor se guarda tal cual, como texto, aunque contenga comillas, punto y coma o guiones: **nunca se ejecuta como SQL**. El formulario de acceso buscaría a alguien llamado literalmente `admin' --`, y no lo hay.

---

## 17. Una aplicación por capas: quién importa a quién y la interfaz de un módulo

*Para la actividad: [A23 · SQLite desde Python](actividades/A23-sqlite-desde-python.md).*

**En una frase:** una aplicación se lee por capas, siguiendo sus `import`; y para usar un módulo basta con conocer su **interfaz**: qué ofrece, qué recibe, qué devuelve y qué puede fallar.

**Lo que tienes que saber**

```
 main.py ── importa ──► ui_incidencias.py ◄── se genera de ── incidencias.ui
 main.py ── importa ──► dialogo.py
 main.py ── importa ──► bd.py ── crea, lee y escribe ──► incidencias.db
```

- **Las capas:** la **presentación** es lo que se ve y la lógica de la ventana (`main.py`, el diseño de `incidencias.ui` y su código generado, el diálogo); los **datos**, dónde y cómo se guardan (`bd.py` y la base de datos). La **regla de separación**: `main.py` no tiene SQL y `bd.py` no usa Qt. Así se puede cambiar una capa sin tocar la otra.
- **Quién importa a quién** se ve en las primeras líneas de cada archivo: `import bd` en `main.py` quiere decir que la ventana usa las funciones de `bd.py`. Nadie importa `main.py`: es el que arranca.
- **Interfaz e implementación.** La interfaz de un módulo es lo que hay que saber para usarlo: sus funciones y clases, sus parámetros, lo que devuelven y los errores que pueden lanzar. La implementación es cómo lo hace por dentro. Mientras la interfaz no cambie, la implementación se puede rehacer entera sin que se entere quien la usa.
- Un módulo **documenta su interfaz** con *docstrings*, el texto entre `"""` debajo de `def` o `class`. `help(bd)`, en el intérprete de Python, los muestra sin abrir el archivo.
- Las funciones de `bd.py` pueden fallar con **`sqlite3.Error`**: `bd.py` no muestra mensajes (no usa Qt), así que quien las llama las pone en un `try`/`except` y avisa con un `QMessageBox`.

**Compara**

| | Interfaz | Implementación |
|---|---|---|
| Qué es | Qué ofrece el módulo y cómo se usa | Cómo lo hace por dentro |
| Ejemplo | `bd.obtener_incidencia(id)` devuelve la incidencia o `None` | El `SELECT … WHERE id = ?` y la conexión |
| Quién la necesita | Quien usa el módulo | Quien lo programa |

### Organizar la aplicación: capas, lista recargada y dataclass

**Cada archivo, una responsabilidad.** Una aplicación sencilla se reparte así:

| Archivo | Responsabilidad | Qué no hace |
|---|---|---|
| `main.py` | El arranque: crea la aplicación y la ventana | — |
| `ventana.py` | La interfaz: controles, señales y lo que se ve | No escribe SQL |
| `bd.py` | Los datos: guardar y leer | No sabe nada de widgets |

Es la **separación de responsabilidades**. La ventana pide los datos a funciones de `bd.py` y **no sabe dónde se guardan**. Si mañana se guardaran en un servidor, solo cambiaría `bd.py`. Escribir SQL en la ventana rompe esta separación.

**El flujo al pulsar «Añadir».**

```python
self.boton_anadir.clicked.connect(self.anadir_fila)

def anadir_fila(self):
    texto = self.campo.text().strip()
    if texto:
        bd.insertar(texto)
        self.cargar_filas()
        self.campo.clear()
```

1. El botón emite `clicked` y se ejecuta el slot `anadir_fila`.
2. Lee el texto y lo valida: si está vacío, no hace nada.
3. Pide a `bd.py` que lo **guarde**.
4. **Recarga** la lista entera desde la base de datos y vacía el campo.

**Por qué se recarga la lista.** El `id` de cada registro lo pone **la base de datos** al guardarlo. Recargando, la fila nueva aparece con su `id`, y la lista muestra siempre lo que de verdad hay guardado.

```python
def cargar_filas(self):
    self.lista.clear()
    for id_registro, texto in bd.obtener_registros():
        elemento = QListWidgetItem(texto)
        elemento.setData(Qt.ItemDataRole.UserRole, id_registro)
        self.lista.addItem(elemento)
```

- `clear()` vacía la lista antes de volver a llenarla. Sin él, las filas que ya estaban seguirían y debajo se cargarían todas otra vez: se verían repetidas, aunque en la base de datos no hay nada repetido. La repetición estaría solo en la **vista**.
- Cada fila guarda su `id` con `setData` en un **rol** que no se ve, `UserRole`; el texto va en el rol que se ve. Para eliminar, se recupera con `data(UserRole)`. El texto no sirve, porque puede haber dos registros con el mismo texto: hace falta el **identificador único**, la clave primaria.

**Sin selección, lista vacía.** `selectedItems()` devuelve la lista de filas seleccionadas. Si no hay ninguna, es una lista vacía, y `selectedItems()[0]` da un **`IndexError`**: una lista vacía no tiene elemento 0. Por eso el botón «Eliminar» se desactiva mientras no haya selección (**prevención de errores**).

**Un modelo para los cálculos.** Si la aplicación calcula algo (medias, notas ponderadas), esos cálculos van en una capa aparte, sin widgets ni SQL. Así se pueden **probar** sin abrir ninguna ventana ([UD3, apartado 3](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan)).

**`@dataclass`.** Genera automáticamente, a partir de los atributos declarados, el `__init__`, el `__repr__` y el `__eq__` de una clase de datos. Con `frozen=True`, el objeto es **inmutable**: después de crearlo, cambiar un atributo da un error.

```python
@dataclass(frozen=True)
class Registro:
    nota: int

r = Registro(4)
r.nota = 5
```

La última línea da un error.

---

## 18. Qt Designer paso a paso: zonas, layouts, buddies y acciones

*Para la actividad: [A26 · Qt Designer](actividades/A26-qt-designer.md).*

**En una frase:** en Qt Designer se arrastran los controles a la ventana, se colocan con layouts y se cambian sus propiedades; cada modo de edición sirve para una cosa.

**Lo que tienes que saber**

| Zona | Dónde | Para qué |
|---|---|---|
| **Widget Box** | Izquierda | Los controles, por grupos (*Layouts*, *Buttons*, *Item Widgets*, *Containers*…). Se arrastran a la ventana |
| **Object Inspector** | Arriba a la derecha | El árbol de controles de la ventana, con su `objectName` y su clase |
| **Property Editor** | Debajo | Las propiedades del control seleccionado, agrupadas por la clase de la que vienen |
| **Action Editor** y **Signal/Slot Editor** | Abajo a la derecha, en pestañas | Las acciones de los menús y las conexiones hechas en el diseño |

- **Layouts.** Se seleccionan los controles que van juntos (clic y `Ctrl` + clic) → clic derecho → *Lay out* → *Lay Out Horizontally*, *Vertically*, *in a Grid* o *in a Form Layout*. Al final, clic en una zona vacía de la ventana → *Lay out* → el de la ventana entera: sin él, los controles no se adaptan al cambiar el tamaño.
- **Modos de edición** (menú *Edit*): *Edit Widgets* (el normal), *Edit Buddies* (se arrastra de cada etiqueta a su control), *Edit Tab Order* (se hace clic en los controles en el orden que seguirá `Tab`) y *Edit Signals/Slots*.
- **Acciones.** En el *Action Editor*, el botón *New* crea una con su `objectName`, su texto, su atajo y su `statusTip`. Se arrastran al menú (que se crea escribiendo en *Type Here*) y a la barra de herramientas (clic derecho en la ventana → *Add Tool Bar*). Es la misma acción en los dos sitios.
- **Morph into.** Clic derecho en un control → *Morph into* lo cambia por otro parecido (un `QTableWidget` por un `QTableView`) sin perder su nombre, su sitio ni las propiedades que comparten.
- **Probar sin programar:** *Form* → *Preview* (`Ctrl + R`) abre la ventana tal como se verá.
- **El código generado.** `pyside6-uic` crea una clase `Ui_…` con dos métodos: `setupUi`, que crea cada control con su padre y su `objectName`, lo mete en su layout y une buddies, orden de tabulación y conexiones; y `retranslateUi`, que pone los textos. Tras `self.ui.setupUi(self)`, cada control está en `self.ui` con su nombre: `self.ui.tblIncidencias`.

**Compara:** el prefijo del `objectName` dice qué es el control.

| Prefijo | Control | Ejemplo |
|---|---|---|
| `lbl` | `QLabel` | `lblIncidencias` |
| `txt` | `QLineEdit`, `QPlainTextEdit` | `txtTitulo` |
| `cmb` | `QComboBox` | `cmbEstado` |
| `btn` | `QPushButton` | `btnAnadir` |
| `tbl` | `QTableWidget`, `QTableView` | `tblIncidencias` |
| `action`, `menu` | `QAction`, `QMenu` | `actionNueva`, `menuArchivo` |

---

## 19. Un diálogo hecho en Qt Designer

*Para las actividades: [A24 · Menús, diálogos y ventanas](actividades/A24-menus-dialogos-y-ventanas.md) (el diálogo, con un método `validar`) y [A26 · Qt Designer](actividades/A26-qt-designer.md) (el formulario dibujado en Qt Designer).*

**En una frase:** el diálogo se dibuja en Qt Designer y su clase redefine `accept()` para no cerrarse hasta que los datos son válidos.

**Lo que tienes que saber**

```python
class DialogoIncidencia(QDialog):
    def __init__(self, parent=None, incidencia=None):
        super().__init__(parent)
        self.ui = Ui_DialogoIncidencia()
        self.ui.setupUi(self)

    def accept(self):
        if not self.ui.txtTitulo.text().strip():
            QMessageBox.warning(self, "Falta el título", "Escribe el título: es obligatorio.")
            self.ui.txtTitulo.setFocus()
            return
        super().accept()
```

- La plantilla **Dialog with Buttons Bottom** de Qt Designer trae un `QDialogButtonBox` con *OK* y *Cancel* ya conectados: `accepted` con `accept()` y `rejected` con `reject()` (se ven en el *Signal/Slot Editor*).
- Una clase hija puede **redefinir** un método de su clase madre escribiendo uno con el mismo nombre. Cuando el código generado conecta *Aceptar* con `accept`, se ejecuta el de la clase propia: valida y, solo si todo está bien, llama al de `QDialog` con **`super().accept()`**, que cierra el diálogo como aceptado. Intro, que pulsa el botón por defecto, pasa por el mismo sitio.
- Si algo está mal: aviso, foco en el campo y `return`. El diálogo **sigue abierto** con lo escrito.
- Las propiedades evitan errores antes de validar: `maxLength` limita lo que se puede escribir; `tabChangesFocus`, en un campo de varias líneas, hace que `Tab` salte al siguiente control.
- **Un solo diálogo para crear y para editar:** sin datos, sale vacío; con una incidencia, relleno y con otro título. La validación está escrita una sola vez.

**Compara**

| | Conectar *Aceptar* con un método `validar` | Redefinir `accept()` |
|---|---|---|
| La conexión | Se hace en el código, en lugar de la del diseño | La del diseño sirve tal cual |
| Qué se llama al final | `self.accept()` | `super().accept()` |
| Lo que puede fallar | Si queda también la conexión del diseño con `accept()`, el diálogo se cierra sin validar | Nada: la conexión del diseño ya lleva a la validación |

## 20. El ejecutable: PyInstaller

*Para la actividad: [A21 · MiniDI: una ventana y su ejecutable](actividades/A21-minidi-y-su-ejecutable.md).*

**En una frase:** PyInstaller junta el programa, el intérprete de Python y las librerías en un ejecutable, `.exe`, que funciona en un equipo sin Python instalado.

**Lo que tienes que saber**

```powershell
pip install pyinstaller
pyinstaller --windowed --name MiniDI-carpeta main.py
pyinstaller --onefile --windowed --name MiniDI-unico main.py
```

- PyInstaller se instala con `pip`, **en el entorno virtual** del proyecto: así ve las mismas librerías que el programa, PySide6 incluida. No va en `requirements.txt`, porque el programa no lo necesita para funcionar; solo hace falta para crear el ejecutable.
- Se le da el archivo por el que empieza el programa, **`main.py`**. Desde ahí sigue los `import` y mete en el ejecutable todo lo que hace falta.
- **`--windowed`** hace que, al abrir el ejecutable, salga solo la ventana de la aplicación, sin una terminal detrás.
- **`--name`** da el nombre del ejecutable. Sin él, se llama como el archivo de entrada: `main.exe`.
- El resultado queda en la carpeta **`dist`**. En `build` quedan archivos intermedios, y el `.spec` guarda las opciones usadas: ninguno de los dos hace falta para usar el ejecutable.
- El ejecutable es de **Windows**, porque se ha creado en Windows: para Linux o macOS, se crea en cada sistema.

**Compara**

| | Sin `--onefile` | Con `--onefile` |
|---|---|---|
| Qué queda en `dist` | Una carpeta, con el `.exe` y la carpeta `_internal` | Un solo archivo `.exe` |
| Para llevarlo a otro equipo | Se copia la carpeta entera | Se copia el archivo |
| Al abrirlo | Arranca enseguida | Tarda algo más: cada vez descomprime lo que lleva dentro en una carpeta temporal |
| Dónde está el programa mientras funciona | En la carpeta de `dist` | En esa carpeta temporal, que se borra al cerrar |

Por eso, en un ejecutable de un solo archivo, la base de datos no se guarda junto a `__file__`, que está en la carpeta temporal, sino en la carpeta desde la que se abre la aplicación: con una ruta relativa, como `RUTA = "datos.db"`, al abrir el `.exe` con doble clic queda junto a él.

---

## 21. Rejillas y espacio que sobra: `QGridLayout`, *stretch* y `sizePolicy`

*Para la actividad: [A22 · Controles y layouts](actividades/A22-controles-y-layouts.md), pasos 4 y 5.*

**En una frase:** un `QGridLayout` coloca cada control en su fila y su columna, y al cambiar el tamaño de la ventana, la **política de tamaño** de cada control y el **factor de estiramiento** deciden quién se queda con el espacio que sobra.

**Lo que tienes que saber**

```python
rejilla = QGridLayout(grupo)
rejilla.addWidget(self.casillas_dias[0], 0, 0)      # fila 0, columna 0
rejilla.addWidget(self.casillas_dias[3], 1, 0)      # fila 1, columna 0
rejilla.addWidget(self.boton_todos, 2, 0, 1, 3)     # fila 2, columna 0, ocupa 1 fila y 3 columnas
principal.addWidget(self.texto_observaciones, 1)    # factor de estiramiento 1
```

- **`QGridLayout`**: `addWidget(control, fila, columna)`, contando desde 0. Con dos números más, `filas` y `columnas`, el control ocupa varias celdas. Los controles de una misma columna quedan alineados.
- **La política de tamaño (`sizePolicy`)** dice, a lo ancho y a lo alto, si un control puede crecer: `Fixed` (se queda en su tamaño), `Preferred` (prefiere su tamaño, pero puede crecer), `Expanding` (quiere todo el espacio que pueda). Cada control trae la suya: un `QLineEdit` crece a lo ancho, pero su alto es `Fixed`; un `QTextEdit`, una lista o una tabla son `Expanding` en los dos sentidos. Se cambia con `setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)` (ancho, alto).
- **El factor de estiramiento** (*stretch*), el segundo número de `addWidget(control, 1)` o `addLayout(layout, 1)`, reparte el espacio que sobra entre los controles que pueden crecer: con factores 1 y 2, el segundo se lleva el doble. Con un solo control `Expanding`, se lo lleva todo aunque su factor sea 0.
- **`addStretch()`** añade un espacio elástico, sin control, que ocupa lo que sobra: delante de unos botones, en un `QHBoxLayout`, los empuja a la derecha; al final de un `QVBoxLayout`, deja todo arriba.
- Si **ningún** control puede crecer, el layout reparte el espacio que sobra **entre** los controles, y se separan.
- En Qt Designer, lo mismo está en el *Property Editor*: `sizePolicy`, y en el layout, `layoutStretch`; el espacio elástico es el *Horizontal Spacer* o el *Vertical Spacer* del *Widget Box*.

**Compara**

| Layout | Cómo coloca | Para qué |
|---|---|---|
| `QVBoxLayout` | Uno debajo de otro | La ventana entera, por zonas |
| `QHBoxLayout` | Uno al lado de otro | Una fila de botones |
| `QFormLayout` | Etiqueta y campo, por filas | Un formulario |
| `QGridLayout` | En filas y columnas, y un control puede ocupar varias celdas | Controles que tienen que quedar alineados en las dos direcciones |

---

## 22. Elegir entre opciones: casillas, botones de opción y deslizador

*Para la actividad: [A22 · Controles y layouts](actividades/A22-controles-y-layouts.md), pasos 2 y 3.*

**En una frase:** una casilla es un sí o un no; los botones de opción, una opción entre varias; un deslizador, un valor en una escala corta; y cada control da su valor con su propio método.

**Lo que tienes que saber**

- **`QCheckBox`**: un sí o un no, independiente de los demás. `isChecked()` lo lee, `setChecked(True)` lo marca, y la señal `toggled` envía `True` o `False` al cambiar.
- **`QRadioButton`**: una opción entre varias. Los que tienen el **mismo widget padre** se excluyen: al marcar uno, se desmarca el que estaba marcado, y un clic en el marcado no lo desmarca. Por eso cada grupo va dentro de su propio **`QGroupBox`**, un recuadro con título. Conviene dejar uno marcado al empezar.
- **`QSlider`**: un número en una escala corta, con `setRange`. Con el foco, las flechas lo mueven de uno en uno, e `Inicio` y `Fin`, a los extremos. No enseña el número: se pone una etiqueta al lado, conectada a `valueChanged`.
- **Leer los controles:**

| Control | Método | Devuelve |
|---|---|---|
| `QLineEdit` | `text()` | El texto, `str` |
| `QComboBox` | `currentText()` / `currentIndex()` | El texto elegido / su posición, desde 0 |
| `QSpinBox`, `QSlider` | `value()` | El número, `int` |
| `QDoubleSpinBox` | `value()` | El número, `float` |
| `QDateEdit` | `date()` | Un `QDate`; `toString("dd/MM/yyyy")` lo pasa a texto |
| `QCheckBox`, `QRadioButton` | `isChecked()` | `True` o `False` |

**Compara**

| | `QCheckBox` | `QRadioButton` |
|---|---|---|
| Cuántas se pueden marcar | Las que se quiera | Una por grupo |
| Un clic en la marcada | La desmarca | No hace nada |
| Ejemplo | «Quiero recibir avisos» | Turno de mañana o de tarde |

---

## 23. La ventana principal en código: `QMainWindow`, acciones y barras

*Para la actividad: [A24 · Menús, diálogos y ventanas](actividades/A24-menus-dialogos-y-ventanas.md), pasos 1 y 2.*

**En una frase:** una `QMainWindow` tiene sitio para la barra de menús, las barras de herramientas, la barra de estado y un control central; las órdenes son `QAction` que se ponen a la vez en el menú y en la barra.

**Lo que tienes que saber**

```python
self.setCentralWidget(self.texto)
self.accion_nuevo = QAction(QIcon(":/iconos/nuevo.png"), "&Nuevo", self)
self.accion_nuevo.setShortcut("Ctrl+N")
menu_archivo = self.menuBar().addMenu("&Archivo")
menu_archivo.addAction(self.accion_nuevo)
self.addToolBar("Archivo").addAction(self.accion_nuevo)
self.accion_nuevo.triggered.connect(self.nuevo)
self.statusBar().addPermanentWidget(self.etiqueta_estado)
```

- **`setCentralWidget`** pone el control que ocupa el centro. A una `QMainWindow` no se le pone un layout: si hacen falta varios controles en el centro, van en un `QWidget` con su layout, y ese es el central.
- **`menuBar().addMenu("&Archivo")`** crea un menú, y `addAction` le añade una acción; `addSeparator()` pone una raya entre grupos. **`addToolBar("Archivo")`** crea una barra de herramientas, que también recibe acciones con `addAction`.
- **Una acción, en varios sitios.** La misma `QAction` va en el menú y en la barra; su **`triggered`** se conecta una sola vez, y su atajo funciona aunque el menú esté cerrado. `setEnabled(False)` la desactiva en todos los sitios a la vez.
- El padre de la acción (`self`) la mantiene viva mientras exista la ventana.
- **La barra de estado:** `addPermanentWidget` pone un control fijo a la derecha; `showMessage(texto, milisegundos)`, un mensaje temporal a la izquierda.
- En Qt Designer, todo esto se hace con el formulario *Main Window* y el *Action Editor* ([apartado 18](#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones)).

**Compara**

| | `QWidget` | `QMainWindow` |
|---|---|---|
| Cómo se colocan los controles | Con un layout | Un control central, con `setCentralWidget` |
| Menú, barras de herramientas y de estado | No trae | Trae su sitio: `menuBar()`, `addToolBar()`, `statusBar()` |
| Para qué | Ventanas sencillas y diálogos | La ventana principal de una aplicación |

---

## 24. Iconos en un archivo de recursos: `.qrc` y `pyside6-rcc`

*Para la actividad: [A24 · Menús, diálogos y ventanas](actividades/A24-menus-dialogos-y-ventanas.md), paso 6.*

**En una frase:** un archivo `.qrc` lista los iconos e imágenes que la aplicación lleva dentro; `pyside6-rcc` los mete en un módulo de Python, y desde el programa se abren con rutas que empiezan por `:/`.

**Lo que tienes que saber**

```xml
<!DOCTYPE RCC>
<RCC version="1.0">
    <qresource prefix="/">
        <file>iconos/nuevo.png</file>
    </qresource>
</RCC>
```

```powershell
pyside6-rcc recursos.qrc -o recursos_rc.py
```

```python
import recursos_rc  # noqa: F401
icono = QIcon(":/iconos/nuevo.png")
```

- El **`.qrc`** es un XML con un `<file>` por archivo, con su ruta relativa a la carpeta del `.qrc`. El `prefix` se pone delante de la ruta: con `/`, el archivo es `:/iconos/nuevo.png`.
- **`pyside6-rcc`** genera `recursos_rc.py`, con el contenido de cada archivo escrito como bytes. Como `pyside6-uic`, regenera el archivo entero: no se edita a mano, y se vuelve a ejecutar cada vez que cambia el `.qrc` o un icono.
- **`import recursos_rc`** registra los archivos en Qt al ejecutarse; no hace falta usar nada del módulo. Sin ese `import`, las rutas `:/…` no encuentran nada y los iconos salen vacíos, sin ningún error.
- **Por qué dentro del código:** la ruta `:/…` no depende de la carpeta desde la que se lanza el programa, y PyInstaller mete `recursos_rc.py` en el ejecutable como un módulo más, sin tener que añadir la carpeta de los iconos ([apartado 20](#20-el-ejecutable-pyinstaller)).
- En Qt Designer, el *Resource Browser* abre el `.qrc` y deja elegir el icono de cada acción o botón.

**Compara**

| | `QIcon("iconos/nuevo.png")` | `QIcon(":/iconos/nuevo.png")` |
|---|---|---|
| De dónde lo lee | De la carpeta desde la que se lanza el programa | De `recursos_rc.py`, ya cargado |
| Lanzado desde otra carpeta | No lo encuentra | Lo encuentra |
| En el ejecutable | Hay que añadir la carpeta aparte | Va dentro, como un módulo |

---

## 25. Varias ventanas: diálogo modal y segunda ventana

*Para la actividad: [A24 · Menús, diálogos y ventanas](actividades/A24-menus-dialogos-y-ventanas.md), pasos 4 y 5.*

**En una frase:** un diálogo **modal** se abre con `exec()`, bloquea la ventana principal y espera la respuesta; una ventana **no modal** se abre con `show()`, no espera, y se usa a la vez que la principal, así que hay que guardarla en `self`.

**Lo que tienes que saber**

```python
# Modal: espera aquí hasta que se cierra
dialogo = DialogoPropiedades(self, titulo, tamano)
if dialogo.exec():
    titulo, tamano = dialogo.datos()

# No modal: show() vuelve enseguida
if self.estadisticas is None:
    self.estadisticas = VentanaEstadisticas(self)
self.estadisticas.show()
```

- **`exec()`** muestra el diálogo y se queda esperando en esa línea; devuelve verdadero si se cerró con `accept()` y falso con `reject()`. Mientras, no se puede tocar la ventana principal. El objeto sigue existiendo después de cerrarse, y sus métodos leen lo escrito ([apartado 6](#6-diálogos-y-validación)).
- **`show()`** enseña la ventana y vuelve enseguida: el método termina, y las dos ventanas se usan a la vez.
- **Una ventana no modal se guarda en `self`.** Si solo la guarda una variable del método, al terminar el método nada la guarda, Python la borra y la ventana desaparece nada más abrirse. Con `exec()` no pasa, porque el método espera.
- **Se crea una vez** y después solo se vuelve a enseñar: así conserva su estado y la principal la puede poner al día.
- **El padre**: con la ventana principal como padre, un diálogo se abre centrado encima de ella y una segunda ventana se cierra al cerrar la principal. Un `QWidget` con padre se dibuja **dentro** del padre; para que sea una ventana aparte, se le añade la marca `Qt.WindowType.Window`: `super().__init__(parent, Qt.WindowType.Window)`. Un `QDialog` ya es siempre una ventana aparte.
- El programa termina al cerrar la última ventana **sin padre**: con padre, la segunda ventana no lo mantiene abierto.

**Compara**

| | Diálogo modal | Segunda ventana no modal |
|---|---|---|
| Cómo se abre | `exec()` | `show()` |
| La ventana principal, mientras | Bloqueada | Se sigue usando |
| El código que la abre | Espera a que se cierre | Sigue enseguida |
| Dónde se guarda | En una variable del método basta | En `self` |
| Ejemplo | Propiedades: pedir datos y aceptar o cancelar | Estadísticas: ver datos que cambian |

---

## 26. El archivo `.ui` por dentro y la clase propia

*Para la actividad: [A26 · Qt Designer](actividades/A26-qt-designer.md), pasos 4 a 6.*

**En una frase:** el `.ui` es un XML con el árbol de controles y sus propiedades; `pyside6-uic` lo convierte en una clase `Ui_…`, y la clase propia la usa con `setupUi` y pone la lógica en su propio archivo, que no se regenera.

**Lo que tienes que saber**

```xml
<widget class="QWidget" name="Conversor">
 <layout class="QVBoxLayout" name="verticalLayout">
  <item>
   <widget class="QPushButton" name="btnConvertir">
    <property name="text">
     <string>C&amp;onvertir</string>
    </property>
   </widget>
  </item>
 </layout>
</widget>
```

```python
class VentanaConversor(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Conversor()
        self.ui.setupUi(self)
        self.ui.btnConvertir.clicked.connect(self.convertir)
```

- **En el `.ui`**, cada control es un `<widget>` con su clase y su `name` (el `objectName`); cada propiedad que se ha cambiado en Designer, un `<property>`; cada layout, un `<layout>` con un `<item>` por control. Los *buddies* son la propiedad `buddy`, y el orden de tabulación, la lista `<tabstops>`. La `&` se escribe `&amp;`, porque en XML la `&` sola tiene otro significado.
- **El código generado** traduce cada pieza: el `<widget>`, a `QPushButton(Conversor)` y `setObjectName`; cada `<property>`, a su método (`setMinimum`, `setText`…); el `<layout>`, a `addWidget` o `setWidget`; `buddy` y `<tabstops>`, a `setBuddy` y `setTabOrder`. Los textos van aparte, en `retranslateUi`.
- **La clase propia** hereda de la clase de Qt del formulario (`QWidget`, `QMainWindow` o `QDialog`), crea el objeto `Ui_…` y llama a `setupUi(self)`: los controles se crean en la propia ventana y quedan en `self.ui` con su `objectName`.
- **Cambiar el diseño sin perder lo propio.** El diseño se cambia en Designer, se guarda y se regenera: `ui_….py` se sobrescribe entero, y lo escrito a mano en él se pierde. La lógica está en la clase propia, que no se regenera, y sigue igual. Si cambia un `objectName`, hay que cambiarlo también en la clase propia, o dará un `AttributeError`.

**Compara**

| | `conversor.ui` | `ui_conversor.py` | `ventana.py` |
|---|---|---|---|
| Qué es | El diseño, en XML | El código del diseño, generado | La lógica |
| Quién lo escribe | Qt Designer | `pyside6-uic` | Quien programa |
| Se edita a mano | No: con Designer | Nunca | Sí |
| Al regenerar | No cambia | Se sobrescribe entero | No cambia |
