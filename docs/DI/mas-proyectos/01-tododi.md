# DI · Más proyectos · TodoDI: una lista de tareas paso a paso, de MiniDI a SQLite

**Para descargar:** el [proyecto terminado](01-tododi-terminado.zip), tal como queda al final del paso 5, para compararlo con el propio al terminar. Es la carpeta `tododi`, con `main.py`, `ventana.py`, `bd.py`, `estilos.py`, `requirements.txt` y un `.gitignore` (deja fuera de git `.venv`, `__pycache__` y `tareas.db`, por si el proyecto se sube a un repositorio). No trae el entorno virtual ni la base de datos: el entorno se crea como en el paso 1, y `tareas.db` aparece sola al ejecutar la aplicación. Para no pisar la carpeta propia, se descomprime aparte, por ejemplo en `C:\dam\di\terminado`.

No hace falta plantilla: TodoDI se empieza copiando MiniDI.

## Introducción

Está fuera del plan de la evaluación y no se califica: es para practicar más. Se puede hacer al terminar la semana 4 del plan, con las actividades A21, MiniDI, y A23, SQLite desde Python, ya hechas.

**TodoDI** es una lista de tareas de escritorio, hecha con Python, **PySide6** (Qt para Python) y **SQLite**: se escribe una tarea, se añade a la lista, se guarda en una base de datos y se puede eliminar. Se construye a partir de **MiniDI**, la ventana vacía de la actividad A21 de la UD2, [MiniDI: una ventana y su ejecutable](../1a-evaluacion/UD2-pyside6-y-qt-designer/actividades/A21-minidi-y-su-ejecutable.md), añadiéndole **una sola cosa en cada paso**. Así se ve, de principio a fin, cómo crece una aplicación con interfaz gráfica, y cada paso se prueba antes de pasar al siguiente.

Lo que se aprende:

- A colocar **controles** (un botón, un campo de texto y una lista) en una **distribución** (*layout*), y a conectar un botón con un método mediante **señales y slots**.
- A **guardar** los datos en una base de datos SQLite, con todo el SQL en un archivo aparte, `bd.py`.
- A guardar en cada fila de la lista el `id` de su tarea (los **roles**), para **eliminar** justo la elegida, y a activar o desactivar un botón según haya o no una tarea elegida.
- A dar **color** a la ventana con una **hoja de estilo** QSS, en otro archivo aparte, `estilos.py`.
- Qué es la **inyección SQL**, viéndola con un experimento, y por qué los datos van siempre en `?`.

### El flujo

La aplicación hace siempre lo mismo, en este orden:

1. **Al arrancar**, `main.py` crea la tabla de la base de datos si no existe, crea la ventana y la muestra.
2. **Al crearse**, la ventana coloca sus controles, conecta cada señal con su método y **carga** las tareas guardadas en la lista.
3. **Espera** a que pase algo (el bucle de eventos de Qt). Cada acción ejecuta su método:
   - pulsar «Añadir tarea» → se **guarda** la tarea en la base de datos y se vuelve a cargar la lista;
   - elegir una tarea → se **activa** el botón «Eliminar tarea»;
   - pulsar «Eliminar tarea» → se **borra** de la base de datos la tarea elegida, por su `id`, y se vuelve a cargar la lista.

```
main.py ── crear_bd() ──► tareas.db
   └── VentanaTodo() ── cargar_tareas() ◄── obtener_tareas() ── tareas.db

«Añadir tarea»   ──► anadir_tarea()   ──► insertar_tarea(texto) ──► cargar_tareas()
elegir una tarea ──► actualizar_boton_eliminar() ──► botón activado o desactivado
«Eliminar tarea» ──► eliminar_tarea() ──► eliminar_tarea(id)    ──► cargar_tareas()
```

La ventana nunca escribe SQL: le pide a `bd.py` lo que necesita. Y `bd.py` no sabe nada de la ventana.

### Con qué se trabaja

| Archivo | Qué es | Pasos |
|---|---|---|
| `main.py` | El punto de entrada: crea la base de datos, la aplicación y la ventana. Viene de MiniDI | 1 y 3 |
| `ventana.py` | La clase `VentanaTodo`: qué controles tiene la ventana y qué hace cada uno. Viene de MiniDI | 1 a 5 |
| `bd.py` | Todo lo que tiene que ver con la base de datos: crear la tabla, guardar, leer y borrar tareas | 3, 4 y 6 |
| `estilos.py` | La hoja de estilo, con los colores de cada control | 5 |
| `requirements.txt` | Las librerías del proyecto: `PySide6-Essentials==6.12.*`. Viene de MiniDI y no cambia | 1 |
| `tareas.db` | La base de datos. No se escribe a mano: la crea la aplicación la primera vez | 3 |

En cada paso, los cambios se muestran uno a uno, con lo que había antes y cómo queda, y el archivo completo va en un desplegable, para comparar. La aplicación se ejecuta siempre **desde la carpeta del proyecto**, con `python main.py`, y con el entorno virtual activado.

**Los pasos se hacen en orden**: cada paso parte de cómo queda el anterior. Al terminar cada uno, la aplicación tiene que abrirse y cumplir su «Comprueba que…».

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Un botón

**Qué se consigue.** La carpeta `C:\dam\di\tododi`, creada a partir de MiniDI, con su entorno virtual, y una ventana titulada «TodoDI» con un botón «Añadir tarea». Todavía no hay lista ni base de datos: al pulsar el botón, la aplicación escribe «Añadir tarea» en la terminal. Así se comprueba que el botón está conectado con el código que se ejecuta al pulsarlo.

**Lo que hay que saber.**

- Una **distribución** (*layout*) coloca los controles y los adapta al tamaño de la ventana. `QVBoxLayout` los pone uno debajo de otro, en el orden en que se añaden con `addWidget`. Sin distribución, el botón quedaría en una esquina. [UD2, apartado 3](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts).
- Cuando pasa algo en un control, este emite una **señal**, y se ejecuta el **slot** (el método) conectado a ella: `self.boton.clicked.connect(self.anadir_tarea)` se lee «cuando el botón emita `clicked`, ejecuta `anadir_tarea`». El método se pasa **sin paréntesis**: con paréntesis se ejecutaría una vez, al crear la ventana, y `connect` recibiría lo que devuelve, `None`, y daría un `TypeError`. [UD2, apartado 4](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#4-señales-y-slots).
- Lo que se guarda con **`self`** (`self.boton`) es parte de la ventana y se puede usar desde otros métodos; una variable sin `self` (`capa`) solo existe dentro del método donde se crea. [UD2, apartado 10](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#10-lo-básico-de-python-para-una-ventana-clases-self-y-métodos).
- Un **entorno virtual** (`.venv`) no funciona si se copia a otra carpeta: al copiar MiniDI se copian solo los tres archivos del proyecto y se crea un entorno nuevo.

**Qué hay que hacer.**

1. **Crea la carpeta y copia MiniDI.** Abre una terminal **PowerShell** (menú Inicio → «Terminal») y escribe, una línea cada vez:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\tododi
   Copy-Item C:\dam\di\minidi\main.py, C:\dam\di\minidi\ventana.py, C:\dam\di\minidi\requirements.txt C:\dam\di\tododi
   cd C:\dam\di\tododi
   code .
   ```

   | Orden | Qué hace |
   |---|---|
   | `New-Item -ItemType Directory -Force C:\dam\di\tododi` | Crea la carpeta del proyecto (y `C:\dam\di`, si no existe) |
   | `Copy-Item … C:\dam\di\tododi` | Copia en ella los tres archivos de MiniDI, separados por comas. No se copia `.venv`: el entorno se crea nuevo |
   | `cd C:\dam\di\tododi` | La terminal pasa a trabajar en la carpeta del proyecto: la línea empieza por `PS C:\dam\di\tododi>` |
   | `code .` | Abre VS Code en la carpeta actual (el `.`). Si pregunta si confías en los autores, *Yes, I trust the authors* |

   Si no tienes MiniDI en `C:\dam\di\minidi`, crea la carpeta `C:\dam\di\tododi` y, dentro, estos tres archivos:

   <details>
   <summary>Los tres archivos de MiniDI</summary>

   `requirements.txt`:

   ```
   PySide6-Essentials==6.12.*
   ```

   `main.py`:

   ```python
   import sys

   from PySide6.QtWidgets import QApplication

   from ventana import VentanaMini


   def main():
       app = QApplication(sys.argv)
       ventana = VentanaMini()
       ventana.show()
       sys.exit(app.exec())


   if __name__ == "__main__":
       main()
   ```

   `ventana.py`:

   ```python
   from PySide6.QtWidgets import QWidget


   class VentanaMini(QWidget):
       def __init__(self):
           super().__init__()
           self.setWindowTitle("MiniDI")
           self.resize(400, 300)
   ```

   </details>

2. **Crea el entorno virtual.** En VS Code, abre su terminal (*Terminal > New Terminal*, `Ctrl + ñ`). Es PowerShell y ya está en la carpeta del proyecto. Escribe, una línea cada vez:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   | Orden | Qué hace |
   |---|---|
   | `python -m venv .venv` | Crea el entorno virtual en la carpeta `.venv` |
   | `.venv\Scripts\Activate.ps1` | Lo activa: desde ahora, `python` y `pip` son los de `.venv`, y la línea empieza por `(.venv)` |
   | `pip install -r requirements.txt` | Instala en el entorno las librerías de `requirements.txt`. La primera vez tarda unos minutos |

   Después, elige el intérprete del entorno, para que VS Code reconozca PySide6: `Ctrl + Mayús + P` → «Python: Select Interpreter» → el que tiene `.venv` en su ruta.

3. **Cambia `ventana.py`.** Son cinco cambios:

   | Cambio | Antes (MiniDI) | Ahora | Por qué |
   |---|---|---|---|
   | Importación | `from PySide6.QtWidgets import QWidget` | `from PySide6.QtWidgets import QPushButton, QVBoxLayout, QWidget` | `QPushButton` es el botón, y `QVBoxLayout`, la distribución vertical. Van en orden alfabético |
   | Clase y título | `class VentanaMini(QWidget):` y `"MiniDI"` | `class VentanaTodo(QWidget):` y `"TodoDI"` | La aplicación ya no es MiniDI |
   | El botón | — | `self.boton = QPushButton("Añadir tarea")`, detrás de `resize` | Con `self`, para usarlo desde otros métodos |
   | La distribución | — | `capa = QVBoxLayout(self)` y `capa.addWidget(self.boton)` | La distribución se crea sobre la ventana, y se le añade el botón |
   | La conexión y el método | — | `self.boton.clicked.connect(self.anadir_tarea)` y un método `anadir_tarea` que hace `print("Añadir tarea")` | Por ahora, el método solo escribe en la terminal, para comprobar que el botón funciona |

   <details>
   <summary><code>ventana.py</code> completo</summary>

   ```python
   from PySide6.QtWidgets import QPushButton, QVBoxLayout, QWidget


   class VentanaTodo(QWidget):
       def __init__(self):
           super().__init__()
           self.setWindowTitle("TodoDI")
           self.resize(400, 300)
           self.boton = QPushButton("Añadir tarea")
           capa = QVBoxLayout(self)
           capa.addWidget(self.boton)
           self.boton.clicked.connect(self.anadir_tarea)

       def anadir_tarea(self):
           print("Añadir tarea")
   ```

   </details>

4. **Cambia `main.py`.** Solo cambia el nombre de la clase, en dos líneas: `from ventana import VentanaTodo` y `ventana = VentanaTodo()`. `main.py` solo arranca la aplicación; lo que es la ventana va en `ventana.py`.

   <details>
   <summary><code>main.py</code> completo</summary>

   ```python
   import sys

   from PySide6.QtWidgets import QApplication

   from ventana import VentanaTodo


   def main():
       app = QApplication(sys.argv)
       ventana = VentanaTodo()
       ventana.show()
       sys.exit(app.exec())


   if __name__ == "__main__":
       main()
   ```

   </details>

5. Ejecuta la aplicación:

   ```powershell
   python main.py
   ```

**Comprueba que…**

- `pip list` muestra `PySide6-Essentials` en la versión 6.12.
- La ventana se titula «TodoDI» y tiene el botón «Añadir tarea», que ocupa el ancho de la ventana.
- Cada vez que se pulsa el botón, aparece `Añadir tarea` en la terminal.
- Al cerrar la ventana, la terminal vuelve a quedar libre.

**Si falla…**

- «La ejecución de scripts está deshabilitada en este sistema» al activar el entorno: Windows no deja ejecutar scripts de PowerShell, y `Activate.ps1` lo es. Se permite una sola vez, solo para tu usuario, con `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, y se vuelve a activar.
- `ImportError: cannot import name 'VentanaMini'` (o `'VentanaTodo'`): el nombre de la clase no coincide en `ventana.py` y en `main.py`.
- `TypeError: Expected signal or callable, got "NoneType"` y la ventana no se abre: el método se ha conectado con paréntesis, `connect(self.anadir_tarea())`.

---

## Paso 2 · La lista de tareas

**Qué se consigue.** Un campo de texto, para escribir la tarea, y una lista, donde se van mostrando. Al pulsar el botón, lo escrito pasa a la lista y el campo se vacía. Todavía no hay base de datos: las tareas solo existen mientras la ventana está abierta.

**Lo que hay que saber.**

- **`QLineEdit`** es un campo de texto de una línea: `text()` devuelve lo escrito y `clear()` lo vacía. **`QListWidget`** es una lista: `addItem(texto)` añade una fila al final. [UD2, apartado 3](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts).
- `QVBoxLayout` coloca los controles **en el orden en que se añaden**: cambiando el orden de los `addWidget`, cambia la ventana sin tocar nada más.
- `strip()` quita los espacios del principio y del final: «  Repasar DI  » se guarda como «Repasar DI», y un texto con solo espacios se queda vacío. En Python, un texto vacío cuenta como falso: `if texto:` significa «si hay algo escrito».
- Las tareas están en la memoria del programa. Al cerrar la ventana, el programa termina y se pierden: guardarlas es el paso 3.

**Qué hay que hacer.** Todo el cambio va en `ventana.py`; `main.py` se queda igual.

1. Añade `QLineEdit` y `QListWidget` a la importación, en orden alfabético:

   ```python
   from PySide6.QtWidgets import QLineEdit, QListWidget, QPushButton, QVBoxLayout, QWidget
   ```

2. En el `__init__`, crea el campo antes del botón y la lista después, los dos con `self`, porque `anadir_tarea` los va a usar:

   ```python
           self.campo = QLineEdit()
           self.boton = QPushButton("Añadir tarea")
           self.lista = QListWidget()
   ```

3. Añádelos a la distribución en el orden en que se ven, de arriba abajo:

   ```python
           capa = QVBoxLayout(self)
           capa.addWidget(self.campo)
           capa.addWidget(self.boton)
           capa.addWidget(self.lista)
   ```

   La conexión del botón **no cambia**: sigue llamando a `anadir_tarea`. Lo que cambia es lo que hace ese método.

4. Cambia `anadir_tarea`: en lugar de escribir en la terminal, lee el campo y, si hay algo escrito, lo añade a la lista y vacía el campo:

   ```python
       def anadir_tarea(self):
           texto = self.campo.text().strip()
           if texto:
               self.lista.addItem(texto)
               self.campo.clear()
   ```

<details>
<summary><code>ventana.py</code> completo</summary>

```python
from PySide6.QtWidgets import QLineEdit, QListWidget, QPushButton, QVBoxLayout, QWidget


class VentanaTodo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TodoDI")
        self.resize(400, 300)
        self.campo = QLineEdit()
        self.boton = QPushButton("Añadir tarea")
        self.lista = QListWidget()
        capa = QVBoxLayout(self)
        capa.addWidget(self.campo)
        capa.addWidget(self.boton)
        capa.addWidget(self.lista)
        self.boton.clicked.connect(self.anadir_tarea)

    def anadir_tarea(self):
        texto = self.campo.text().strip()
        if texto:
            self.lista.addItem(texto)
            self.campo.clear()
```

</details>

**Comprueba que…** con `python main.py`:

- La ventana tiene, de arriba abajo, el campo de texto, el botón y la lista, que ocupa el resto del espacio.
- Al escribir una tarea y pulsar el botón, la tarea aparece al final de la lista y el campo se vacía.
- Con el campo vacío, o con solo espacios, el botón no añade nada.
- Al cerrar la ventana y volver a abrirla, la lista está vacía: las tareas no se guardan.

**Si falla…** `AttributeError: 'VentanaTodo' object has no attribute 'campo'`: el campo se ha creado sin `self` (`campo = QLineEdit()`), y `anadir_tarea`, que es otro método, no llega a él.

---

## Paso 3 · Guardar las tareas en SQLite

**Qué se consigue.** Cada tarea que se añade se guarda en una base de datos SQLite, el archivo `tareas.db`, y al abrir la aplicación se cargan las que ya había. Hacen falta las dos cosas: si solo se guardaran, la lista seguiría saliendo vacía al abrir.

**Lo que hay que saber.**

- **SQLite** es una base de datos en un solo archivo, sin servidor. Python la trae: `import sqlite3`, sin instalar nada. Todo el SQL va en un archivo aparte, `bd.py`: la ventana se ocupa de la interfaz y `bd.py`, de los datos. [UD2, apartado 7](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#7-datos-con-sqlite).
- Cualquier consulta son los mismos pasos: abrir la conexión (`connect`), ejecutar la consulta (`execute`), leer las filas (`fetchall`), confirmar (`commit`; sin él, los cambios se descartan) y cerrar (`close`). Van una sola vez en una **función auxiliar**, `ejecutar_sql`, y las demás la usan. [UD2, apartado 11](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas).
- `fetchall()` devuelve una lista con una **tupla** por fila: `SELECT texto FROM tareas` da `[('Estudiar SI',), ('Repasar DI',)]`, y un `INSERT` o un `CREATE TABLE`, `[]`. `fila[0]` es el primer valor de la tupla.
- Los datos van en un **`?`**, en una tupla aparte, nunca pegados en el SQL. La tupla lleva coma aunque tenga un solo valor: `(texto,)`; `(texto)` es solo `texto` entre paréntesis. Por qué es tan importante se ve en el paso 6.
- `CREATE TABLE IF NOT EXISTS` crea la tabla la primera vez y, las siguientes, como ya existe, no hace nada. El `id` con `AUTOINCREMENT` lo numera la base de datos sola; todavía no se usa, pero hará falta para eliminar, en el paso 4.

**Qué hay que hacer.**

1. **Crea `bd.py`** en la carpeta del proyecto:

   | Función | Qué hace |
   |---|---|
   | `ejecutar_sql(sql, valores=())` | La auxiliar: abre la conexión, ejecuta la consulta con sus valores, confirma, cierra y devuelve las filas (ninguna, si no es un `SELECT`). `valores=()` quiere decir que, si no se pasan valores, no hay ninguno |
   | `crear_bd()` | Crea la tabla `tareas`, con un `id` que la base de datos numera sola y el `texto` de la tarea |
   | `insertar_tarea(texto)` | Guarda una tarea nueva. El texto va en el `?` |
   | `obtener_tareas()` | Devuelve una lista con los textos de todas las tareas, en el orden en que se añadieron: de cada tupla `('Estudiar SI',)` se queda con `fila[0]` |

   <details>
   <summary><code>bd.py</code> (nuevo)</summary>

   ```python
   import sqlite3

   RUTA = "tareas.db"


   def ejecutar_sql(sql, valores=()):
       # Abre la conexión con la base de datos (si el archivo no existe, lo crea)
       conexion = sqlite3.connect(RUTA)
       # Ejecuta la consulta, con los valores en el lugar de los ?
       cursor = conexion.execute(sql, valores)
       # Lee todas las filas del resultado ([] si la consulta no devuelve filas)
       filas = cursor.fetchall()
       # Confirma los cambios: sin esto, no se guardan
       conexion.commit()
       # Cierra la conexión
       conexion.close()
       return filas


   def crear_bd():
       # Crea la tabla, si no existe: un id que se numera solo y el texto de la tarea
       ejecutar_sql("CREATE TABLE IF NOT EXISTS tareas (id INTEGER PRIMARY KEY AUTOINCREMENT, texto TEXT NOT NULL)")


   def insertar_tarea(texto):
       # Guarda una tarea nueva; el texto va en el ?
       ejecutar_sql("INSERT INTO tareas (texto) VALUES (?)", (texto,))


   def obtener_tareas():
       # Devuelve una lista con los textos de las tareas, en el orden en que se añadieron
       filas = ejecutar_sql("SELECT texto FROM tareas ORDER BY id")
       return [fila[0] for fila in filas]
   ```

   </details>

2. **En `main.py`**, importa `bd` y llama a `bd.crear_bd()` al principio de `main()`, **antes de crear la ventana**: la ventana lee de la tabla nada más crearse, y si la tabla no existiera, fallaría. Va en `main.py` porque es preparar la aplicación antes de arrancarla, no parte de la ventana.

   <details>
   <summary><code>main.py</code> completo</summary>

   ```python
   import sys

   from PySide6.QtWidgets import QApplication

   import bd
   from ventana import VentanaTodo


   def main():
       # La tabla tiene que existir antes de crear la ventana, que lee de ella al abrirse
       bd.crear_bd()
       app = QApplication(sys.argv)
       ventana = VentanaTodo()
       ventana.show()
       sys.exit(app.exec())


   if __name__ == "__main__":
       main()
   ```

   </details>

3. **En `ventana.py`**, tres cambios:

   | Cambio | Dónde | Código |
   |---|---|---|
   | Importar `bd` | Debajo de la línea de PySide6 | `import bd` |
   | Cargar las tareas al abrir | Al final del `__init__`, cuando la lista ya existe | `for texto in bd.obtener_tareas():` y, dentro, `self.lista.addItem(texto)` |
   | Guardar al añadir | En `anadir_tarea`, dentro del `if`, antes de añadir a la lista | `bd.insertar_tarea(texto)` |

   <details>
   <summary><code>ventana.py</code> completo</summary>

   ```python
   from PySide6.QtWidgets import QLineEdit, QListWidget, QPushButton, QVBoxLayout, QWidget

   import bd


   class VentanaTodo(QWidget):
       def __init__(self):
           super().__init__()
           self.setWindowTitle("TodoDI")
           self.resize(400, 300)
           self.campo = QLineEdit()
           self.boton = QPushButton("Añadir tarea")
           self.lista = QListWidget()
           capa = QVBoxLayout(self)
           capa.addWidget(self.campo)
           capa.addWidget(self.boton)
           capa.addWidget(self.lista)
           self.boton.clicked.connect(self.anadir_tarea)
           # Las tareas guardadas, al abrir
           for texto in bd.obtener_tareas():
               self.lista.addItem(texto)

       def anadir_tarea(self):
           texto = self.campo.text().strip()
           if texto:
               # Primero se guarda en la base de datos y después se añade a la lista
               bd.insertar_tarea(texto)
               self.lista.addItem(texto)
               self.campo.clear()
   ```

   </details>

**Comprueba que…** con `python main.py`, lanzado desde la carpeta del proyecto:

- La primera vez, la lista está vacía y aparece el archivo `tareas.db` en la carpeta del proyecto.
- Al añadir tareas, aparecen en la lista como en el paso 2.
- Al cerrar la ventana y volver a abrirla, **las tareas siguen ahí**, en el mismo orden.
- Una tarea vacía, o con solo espacios, sigue sin añadirse, ni a la lista ni a la base de datos.

**Si falla…**

- `sqlite3.OperationalError: no such table: tareas`: falta `bd.crear_bd()` en `main.py`, o va después de crear la ventana.
- Las tareas se ven, pero al volver a abrir no están: falta `conexion.commit()` en `ejecutar_sql`.
- La lista sale vacía aunque se habían guardado tareas: la aplicación se ha lanzado desde otra carpeta. Con `RUTA = "tareas.db"`, el archivo se busca en la carpeta desde la que se ejecuta `python main.py`, y desde otra se crea uno nuevo, vacío. Se lanza desde `C:\dam\di\tododi`.
- `ProgrammingError` con «Incorrect number of bindings»: falta la coma en `(texto,)`.

---

## Paso 4 · Eliminar tareas

**Qué se consigue.** Un botón «Eliminar tarea», debajo de la lista, que borra la tarea elegida de la lista y de la base de datos. El botón solo está **activado** cuando hay una tarea elegida.

**Lo que hay que saber.**

- Para borrar una tarea hay que decirle a la base de datos **qué `id`** borrar. Por el texto no sirve: con dos tareas que se llaman «Estudiar SI» (los `id` 1 y 3), `DELETE … WHERE texto = ?` borraría las dos. Hay que borrar **la que tiene el `id` 3**.
- La lista solo muestra el texto, pero cada fila es un **`QListWidgetItem`** que guarda varios datos, cada uno con su **rol**: en `DisplayRole`, el texto que se ve; en `UserRole`, un hueco libre que no se ve, donde va el `id`. Se escribe con `elemento.setData(Qt.ItemDataRole.UserRole, id_tarea)` y se lee con `elemento.data(Qt.ItemDataRole.UserRole)`. [UD2, apartado 12](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#12-las-filas-de-una-lista-roles-y-casillas).
- **Recargar:** después de añadir o eliminar, la lista se vacía (`clear()`) y se vuelve a llenar desde la base de datos. Así cada fila tiene siempre su `id`, también la de una tarea recién añadida, cuyo `id` lo pone la base de datos al guardarla.
- `selectedItems()` devuelve las filas elegidas (una lista vacía si no hay ninguna), y la lista emite la señal **`itemSelectionChanged`** cada vez que cambia la selección. `setEnabled(True)` activa un botón y `setEnabled(False)` lo desactiva. Desactivar lo que no se puede hacer es más claro que dejarlo pulsar y mostrar un error.
- `for id_tarea, texto in bd.obtener_tareas():` reparte cada tupla `(id, texto)` en dos variables. [UD2, apartado 11](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas).

**Qué hay que hacer.** `main.py` se queda igual.

1. **En `bd.py`**, `obtener_tareas` devuelve ahora el `id` y el texto de cada tarea, tal cual llegan: `[(1, 'Estudiar SI'), (2, 'Repasar DI')]`. Y una función nueva borra por `id`:

   ```python
   def obtener_tareas():
       # Devuelve una tupla (id, texto) por tarea, en el orden en que se añadieron
       return ejecutar_sql("SELECT id, texto FROM tareas ORDER BY id")


   def eliminar_tarea(id_tarea):
       # Borra solo la tarea con ese id
       ejecutar_sql("DELETE FROM tareas WHERE id = ?", (id_tarea,))
   ```

2. **En `ventana.py`**, estos cambios:

   | Cambio | Qué se hace | Por qué |
   |---|---|---|
   | Importaciones | `from PySide6.QtCore import Qt` y `QListWidgetItem` en la línea de `QtWidgets` | `QListWidgetItem` es una fila, que se crea a mano para guardar en ella el `id`; `Qt` tiene las constantes de los roles |
   | Dos botones con nombre | `self.boton` pasa a ser `self.boton_anadir` (también en su `connect`), y se crea `self.boton_eliminar = QPushButton("Eliminar tarea")` después de la lista, con su `addWidget` debajo de ella | Con dos botones, `self.boton` ya no dice cuál es |
   | Dos conexiones nuevas | `self.boton_eliminar.clicked.connect(self.eliminar_tarea)` y `self.lista.itemSelectionChanged.connect(self.actualizar_boton_eliminar)` | El botón borra; cada cambio de selección activa o desactiva el botón |
   | `cargar_tareas` | El `for` del final del `__init__` pasa a este método nuevo, que el `__init__` llama con `self.cargar_tareas()` | Hay que cargar también después de añadir y de eliminar. Empieza con `clear()` para no repetir las tareas, y cada fila guarda su `id` en `UserRole` |
   | `actualizar_boton_eliminar` | Método nuevo: activa el botón si hay alguna fila elegida | Lo llaman la señal de la selección y `cargar_tareas` (después de cargar no hay ninguna elegida) |
   | `anadir_tarea` | Después de `bd.insertar_tarea(texto)`, `self.cargar_tareas()` en lugar de `self.lista.addItem(texto)` | Para que la fila nueva lleve el `id` que le ha dado la base de datos |
   | `eliminar_tarea` | Método nuevo: toma la fila elegida, lee su `id`, la borra de la base de datos y recarga | No comprueba si hay una elegida: si no la hubiera, el botón estaría desactivado |

<details>
<summary><code>bd.py</code> completo</summary>

```python
import sqlite3

RUTA = "tareas.db"


def ejecutar_sql(sql, valores=()):
    # Abre la conexión con la base de datos (si el archivo no existe, lo crea)
    conexion = sqlite3.connect(RUTA)
    # Ejecuta la consulta, con los valores en el lugar de los ?
    cursor = conexion.execute(sql, valores)
    # Lee todas las filas del resultado ([] si la consulta no devuelve filas)
    filas = cursor.fetchall()
    # Confirma los cambios: sin esto, no se guardan
    conexion.commit()
    # Cierra la conexión
    conexion.close()
    return filas


def crear_bd():
    # Crea la tabla, si no existe: un id que se numera solo y el texto de la tarea
    ejecutar_sql("CREATE TABLE IF NOT EXISTS tareas (id INTEGER PRIMARY KEY AUTOINCREMENT, texto TEXT NOT NULL)")


def insertar_tarea(texto):
    # Guarda una tarea nueva; el texto va en el ?
    ejecutar_sql("INSERT INTO tareas (texto) VALUES (?)", (texto,))


def obtener_tareas():
    # Devuelve una tupla (id, texto) por tarea, en el orden en que se añadieron
    return ejecutar_sql("SELECT id, texto FROM tareas ORDER BY id")


def eliminar_tarea(id_tarea):
    # Borra solo la tarea con ese id
    ejecutar_sql("DELETE FROM tareas WHERE id = ?", (id_tarea,))
```

</details>

<details>
<summary><code>ventana.py</code> completo</summary>

```python
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLineEdit, QListWidget, QListWidgetItem, QPushButton, QVBoxLayout, QWidget

import bd


class VentanaTodo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TodoDI")
        self.resize(400, 300)
        # Los controles, de arriba abajo
        self.campo = QLineEdit()
        self.boton_anadir = QPushButton("Añadir tarea")
        self.lista = QListWidget()
        self.boton_eliminar = QPushButton("Eliminar tarea")
        # La distribución: uno debajo de otro, en este orden
        capa = QVBoxLayout(self)
        capa.addWidget(self.campo)
        capa.addWidget(self.boton_anadir)
        capa.addWidget(self.lista)
        capa.addWidget(self.boton_eliminar)
        # Las señales: qué método se ejecuta con cada acción
        self.boton_anadir.clicked.connect(self.anadir_tarea)
        self.boton_eliminar.clicked.connect(self.eliminar_tarea)
        self.lista.itemSelectionChanged.connect(self.actualizar_boton_eliminar)
        # Las tareas guardadas, al abrir
        self.cargar_tareas()

    def cargar_tareas(self):
        # Vacía la lista, para no repetir las tareas que ya estaban
        self.lista.clear()
        # Cada tarea llega como una tupla (id, texto), que se reparte en dos variables
        for id_tarea, texto in bd.obtener_tareas():
            # Una fila nueva con el texto que se ve (DisplayRole)
            elemento = QListWidgetItem(texto)
            # En la casilla oculta de la fila (UserRole), el id de la tarea
            elemento.setData(Qt.ItemDataRole.UserRole, id_tarea)
            self.lista.addItem(elemento)
        # Después de cargar no hay ninguna tarea elegida: el botón se desactiva
        self.actualizar_boton_eliminar()

    def actualizar_boton_eliminar(self):
        # selectedItems() devuelve las filas elegidas: una lista vacía si no hay ninguna
        hay_seleccion = len(self.lista.selectedItems()) > 0
        # True activa el botón; False lo desactiva
        self.boton_eliminar.setEnabled(hay_seleccion)

    def anadir_tarea(self):
        # El texto escrito, sin espacios al principio ni al final
        texto = self.campo.text().strip()
        # Solo si hay algo escrito
        if texto:
            bd.insertar_tarea(texto)
            # Se vuelve a cargar, para que la fila nueva lleve el id que le ha dado la base de datos
            self.cargar_tareas()
            self.campo.clear()

    def eliminar_tarea(self):
        # La fila elegida (siempre hay una: si no, el botón estaría desactivado)
        elemento = self.lista.selectedItems()[0]
        # El id guardado en su casilla oculta (UserRole)
        id_tarea = elemento.data(Qt.ItemDataRole.UserRole)
        # Se borra de la base de datos
        bd.eliminar_tarea(id_tarea)
        # Y se vuelve a cargar la lista, ya sin ella
        self.cargar_tareas()
```

</details>

**Comprueba que…** con `python main.py`:

- Debajo de la lista está el botón «Eliminar tarea», **desactivado** (en gris).
- Al hacer clic en una tarea, el botón se activa; al pulsarlo, la tarea desaparece y el botón vuelve a desactivarse.
- `Ctrl + clic` en la tarea elegida quita la selección, y el botón se desactiva. Un clic normal en la misma tarea o en la zona vacía de la lista no la quita: así funcionan las listas de Qt, igual que el Explorador de Windows.
- Con dos tareas que se llaman igual, se elimina **solo la elegida**.
- Al cerrar la ventana y volver a abrirla, la tarea eliminada sigue sin estar: se ha borrado también de la base de datos.

**Si falla…**

- `ValueError: too many values to unpack` en el `for` de `cargar_tareas`: `obtener_tareas` en `bd.py` todavía devuelve solo los textos.
- `AttributeError: … has no attribute 'boton'`: queda algún `self.boton` sin cambiar por `self.boton_anadir`.
- Una tarea recién añadida no se puede eliminar hasta volver a abrir: `anadir_tarea` sigue haciendo `self.lista.addItem(texto)` en lugar de `self.cargar_tareas()`, y esa fila no tiene `id`.
- Cada vez que se añade, la lista repite todas las tareas: falta `self.lista.clear()` al principio de `cargar_tareas`.

---

## Paso 5 · Los colores

**Qué se consigue.** Color en la ventana, con una hoja de estilo en un archivo propio, `estilos.py`:

| Control | Aspecto |
|---|---|
| El campo de texto | Fondo blanco |
| El botón «Añadir tarea» | Fondo azul y texto blanco |
| La lista | Fondo gris |
| El botón «Eliminar tarea» | Fondo rojo y texto blanco; rojo claro cuando está desactivado |

**Lo que hay que saber.**

- Qt da color y forma a los controles con **hojas de estilo**, en un lenguaje llamado **QSS** (*Qt Style Sheets*), muy parecido al CSS de las páginas web. Cada regla tiene un **selector** (a qué control se aplica) y, entre llaves, sus **propiedades**, cada una con su valor y un `;`. [UD2, apartado 15](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#15-hojas-de-estilo-qss).
- `#boton_anadir` elige el control cuyo **nombre de objeto** (*objectName*) es `boton_anadir`. Ese nombre se le pone con `setObjectName("boton_anadir")`. El nombre de la variable (`self.boton_anadir`) es para Python; el de objeto, para Qt y su hoja de estilo. Aquí se ponen iguales para no liarse, pero son dos cosas distintas.
- Un **estado** va detrás de `:`. `#boton_eliminar:disabled` solo se aplica mientras el botón está desactivado: el botón cambia de aspecto solo, sin código, cada vez que `setEnabled` lo activa o lo desactiva.
- `setStyleSheet` aplicado a la ventana vale para ella y para todo lo que contiene: basta una línea. Los colores van en `estilos.py` por lo mismo que el SQL va en `bd.py`: para cambiar un color se toca un solo archivo.

**Qué hay que hacer.** `main.py` y `bd.py` se quedan igual.

1. **Crea `estilos.py`** en la carpeta del proyecto. Solo tiene una variable, `ESTILO`, con la hoja de estilo en un texto de varias líneas, entre `"""` triples:

   <details>
   <summary><code>estilos.py</code> (nuevo)</summary>

   ```python
   # La hoja de estilo de TodoDI: el aspecto de cada control, en el lenguaje QSS de Qt.
   # Cada regla empieza por # y el nombre del control (su objectName), y entre llaves sus propiedades.
   ESTILO = """
   #campo {
       background-color: white;
   }
   #boton_anadir {
       background-color: royalblue;
       color: white;
       border: none;
       padding: 6px;
   }
   #lista {
       background-color: lightgray;
   }
   #boton_eliminar {
       background-color: red;
       color: white;
       border: none;
       padding: 6px;
   }
   #boton_eliminar:disabled {
       background-color: lightcoral;
   }
   """
   ```

   </details>

   | Propiedad | Qué hace |
   |---|---|
   | `background-color` | El color de fondo. Los colores se escriben por su nombre en inglés (`white`, `royalblue`, `lightgray`…) o en hexadecimal (`#ff0000` es rojo) |
   | `color` | El color del texto |
   | `border: none` | Quita el borde del sistema: el botón queda plano, solo con su color. Con algunos estilos del sistema, el borde tapa el color de fondo de un botón; sin borde, se ve igual en todos |
   | `padding: 6px` | Deja 6 píxeles de margen entre el texto y el borde del botón |

   Con un rojo más claro, el botón desactivado sigue pareciendo desactivado; si fuera del mismo rojo, parecería que se puede pulsar.

   Estos colores, por su nombre, sirven para ver cómo funciona la hoja, pero no llegan al contraste mínimo de las WCAG (*Web Content Accessibility Guidelines*): el blanco sobre `red` da 4,0:1, y hacen falta 4,5:1. Estos otros sí llegan: blanco sobre `#b3261e` y, desactivado, `#595959` sobre `#ebebeb` ([UD2, apartado 15](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#15-hojas-de-estilo-qss)).

2. **En `ventana.py`**, importa `estilos` debajo de `import bd` y, en el `__init__`, después de crear los controles y antes de la distribución, pon a cada control su nombre de objeto y aplica la hoja a la ventana:

   ```python
           # El nombre de cada control, para que la hoja de estilo sepa a cuál se refiere cada regla
           self.campo.setObjectName("campo")
           self.boton_anadir.setObjectName("boton_anadir")
           self.lista.setObjectName("lista")
           self.boton_eliminar.setObjectName("boton_eliminar")
           # Los colores: la hoja de estilo de estilos.py se aplica a la ventana y a todo lo que contiene
           self.setStyleSheet(estilos.ESTILO)
   ```

<details>
<summary><code>ventana.py</code> completo</summary>

```python
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLineEdit, QListWidget, QListWidgetItem, QPushButton, QVBoxLayout, QWidget

import bd
import estilos


class VentanaTodo(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("TodoDI")
        self.resize(400, 300)
        # Los controles, de arriba abajo
        self.campo = QLineEdit()
        self.boton_anadir = QPushButton("Añadir tarea")
        self.lista = QListWidget()
        self.boton_eliminar = QPushButton("Eliminar tarea")
        # El nombre de cada control, para que la hoja de estilo sepa a cuál se refiere cada regla
        self.campo.setObjectName("campo")
        self.boton_anadir.setObjectName("boton_anadir")
        self.lista.setObjectName("lista")
        self.boton_eliminar.setObjectName("boton_eliminar")
        # Los colores: la hoja de estilo de estilos.py se aplica a la ventana y a todo lo que contiene
        self.setStyleSheet(estilos.ESTILO)
        # La distribución: uno debajo de otro, en este orden
        capa = QVBoxLayout(self)
        capa.addWidget(self.campo)
        capa.addWidget(self.boton_anadir)
        capa.addWidget(self.lista)
        capa.addWidget(self.boton_eliminar)
        # Las señales: qué método se ejecuta con cada acción
        self.boton_anadir.clicked.connect(self.anadir_tarea)
        self.boton_eliminar.clicked.connect(self.eliminar_tarea)
        self.lista.itemSelectionChanged.connect(self.actualizar_boton_eliminar)
        # Las tareas guardadas, al abrir
        self.cargar_tareas()

    def cargar_tareas(self):
        # Vacía la lista, para no repetir las tareas que ya estaban
        self.lista.clear()
        # Cada tarea llega como una tupla (id, texto), que se reparte en dos variables
        for id_tarea, texto in bd.obtener_tareas():
            # Una fila nueva con el texto que se ve (DisplayRole)
            elemento = QListWidgetItem(texto)
            # En la casilla oculta de la fila (UserRole), el id de la tarea
            elemento.setData(Qt.ItemDataRole.UserRole, id_tarea)
            self.lista.addItem(elemento)
        # Después de cargar no hay ninguna tarea elegida: el botón se desactiva
        self.actualizar_boton_eliminar()

    def actualizar_boton_eliminar(self):
        # selectedItems() devuelve las filas elegidas: una lista vacía si no hay ninguna
        hay_seleccion = len(self.lista.selectedItems()) > 0
        # True activa el botón; False lo desactiva
        self.boton_eliminar.setEnabled(hay_seleccion)

    def anadir_tarea(self):
        # El texto escrito, sin espacios al principio ni al final
        texto = self.campo.text().strip()
        # Solo si hay algo escrito
        if texto:
            bd.insertar_tarea(texto)
            # Se vuelve a cargar, para que la fila nueva lleve el id que le ha dado la base de datos
            self.cargar_tareas()
            self.campo.clear()

    def eliminar_tarea(self):
        # La fila elegida (siempre hay una: si no, el botón estaría desactivado)
        elemento = self.lista.selectedItems()[0]
        # El id guardado en su casilla oculta (UserRole)
        id_tarea = elemento.data(Qt.ItemDataRole.UserRole)
        # Se borra de la base de datos
        bd.eliminar_tarea(id_tarea)
        # Y se vuelve a cargar la lista, ya sin ella
        self.cargar_tareas()
```

</details>

**Comprueba que…** con `python main.py`:

- El campo de texto tiene el fondo blanco, y la lista, gris.
- El botón «Añadir tarea» es azul, con el texto blanco.
- Sin ninguna tarea elegida, el botón «Eliminar tarea» es rojo claro; al elegir una, pasa a rojo, y al eliminarla vuelve a rojo claro.
- Todo lo demás funciona igual que en el paso 4.

Con esto, TodoDI está terminado: compáralo con el [proyecto terminado](01-tododi-terminado.zip).

**Si falla…**

- Un control no cambia de color: su `setObjectName` no coincide con el nombre de la regla (sin el `#`), o falta.
- Ningún control cambia de color: falta `self.setStyleSheet(estilos.ESTILO)`, o `import estilos`.
- Ningún color se aplica aunque todo lo anterior está bien: falta una llave `}` o sobra algún carácter en la hoja. Qt no da ningún error: si no entiende la hoja, simplemente no la aplica. Se compara `estilos.py` con el del desplegable.

---

## Paso 6 · La inyección SQL, como experimento

**Qué se consigue.** Ver qué pasa cuando el texto que escribe quien usa la aplicación se **pega** dentro de una consulta SQL: se estropea TodoDI a propósito, se prueba y se vuelve a dejar bien.

**Lo que hay que saber.**

- Desde el paso 3, `insertar_tarea` pasa el texto en un `?`. Con `?`, `sqlite3` manda el texto **aparte**, como un valor, y nunca lo trata como SQL. Si el texto se pega dentro de la consulta, quien escribe la tarea puede escribir SQL, y la base de datos lo ejecuta: es la **inyección SQL**, uno de los fallos de seguridad más conocidos y más graves. [UD2, apartado 16](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#16-la-inyección-sql).
- En SQL, los textos van entre comillas simples: un apóstrofo en el texto **cierra el texto** antes de tiempo.
- `;` termina una sentencia, y `--` empieza un **comentario**: lo que sigue se ignora.
- **`executescript`** ejecuta todas las sentencias que haya en el texto, una detrás de otra; **`execute`**, solo una. `executescript` solo es seguro con un SQL fijo, escrito por el programa, nunca con texto que venga de quien usa la aplicación.

**Qué hay que hacer.**

1. **Haz una copia de la base de datos**, porque el experimento borra todas las tareas. Con la aplicación cerrada, en la terminal de VS Code, desde la carpeta del proyecto:

   ```powershell
   Copy-Item tareas.db tareas-copia.db
   ```

2. **La versión mal hecha.** En `bd.py`, sustituye `insertar_tarea` por esta versión, con una función nueva, `ejecutar_script`, encima:

   ```python
   def ejecutar_script(sql):
       # MAL: executescript ejecuta todas las sentencias SQL que haya en el texto, una detrás de otra
       conexion = sqlite3.connect(RUTA)
       conexion.executescript(sql)
       conexion.close()


   def insertar_tarea(texto):
       # MAL: el texto de la tarea se pega dentro del SQL, entre comillas simples
       ejecutar_script("INSERT INTO tareas (texto) VALUES ('" + texto + "')")
   ```

   Hay **dos** errores, y hacen falta los dos para que el ataque funcione:

   | Error | Qué hace |
   |---|---|
   | El texto se **pega** dentro del SQL con `+` | Lo que escribe quien usa la aplicación pasa a formar parte de la consulta |
   | Se ejecuta con **`executescript`** | Ejecuta todas las sentencias que haya en el texto, separadas por `;` |

3. **Prueba 1 · Un apóstrofo.** Ejecuta la aplicación, añade un par de tareas normales y después `Revisar l'agenda`. La tarea no se añade, el texto se queda en el campo y en la terminal aparece `sqlite3.OperationalError: near "agenda": syntax error`; la aplicación sigue abierta. Al pegar el texto, la consulta queda así:

   ```sql
   INSERT INTO tareas (texto) VALUES ('Revisar l'agenda')
   ```

   Para SQL, el texto es `'Revisar l'`, y después viene `agenda')`, que no significa nada: error de sintaxis.

4. **Prueba 2 · Un texto que borra todas las tareas.** Borra el campo y añade `x'); DELETE FROM tareas; --`. La lista se queda **vacía**, y al cerrar y volver a abrir sigue vacía. La consulta queda así:

   ```sql
   INSERT INTO tareas (texto) VALUES ('x'); DELETE FROM tareas; --')
   ```

   | Trozo | Qué es para SQL |
   |---|---|
   | `INSERT INTO tareas (texto) VALUES ('x');` | Una sentencia completa: guarda la tarea `x`. El `'` y el `)` del texto cierran el valor y el paréntesis, y el `;` termina la sentencia |
   | `DELETE FROM tareas;` | **Una sentencia nueva**, escrita por quien usa la aplicación: sin `WHERE`, borra todas las filas de la tabla |
   | `--')` | Un comentario: el `')` que añadía el programa se ignora y no da error |

   La tabla queda vacía, pero sigue existiendo: se pueden añadir tareas nuevas. Con `DROP TABLE tareas` en lugar del `DELETE`, el ataque borraría la tabla entera.

5. **Vuelve a la versión buena.** En `bd.py`, borra `ejecutar_script` y deja `insertar_tarea` como estaba:

   ```python
   def insertar_tarea(texto):
       # Guarda una tarea nueva; el texto va en el ?
       ejecutar_sql("INSERT INTO tareas (texto) VALUES (?)", (texto,))
   ```

   Con la aplicación cerrada, recupera las tareas desde la copia (`-Force` sobrescribe `tareas.db` sin preguntar):

   ```powershell
   Copy-Item tareas-copia.db tareas.db -Force
   ```

6. Vuelve a ejecutar la aplicación y prueba los dos textos.

Lo que pasa con cada texto, según cómo se haga la consulta:

| Cómo se hace la consulta | `Revisar l'agenda` | `x'); DELETE FROM tareas; --` |
|---|---|---|
| Texto pegado, con `executescript` (la versión mal hecha) | Error de sintaxis | **Borra todas las tareas** |
| Texto pegado, con `execute` | Error de sintaxis | Error: `You can only execute one statement at a time` |
| Con `?` (la versión de TodoDI) | Se guarda tal cual | Se guarda tal cual |

`execute` frena este ataque concreto, porque solo admite una sentencia, pero el apóstrofo sigue rompiendo la consulta y hay inyecciones que caben en una sola sentencia, por ejemplo cambiando la condición de un `WHERE` para que se cumpla siempre. La única forma segura es la de la tercera fila: **los datos siempre en `?`, nunca pegados en el SQL**.

**Comprueba que…**

- Con la versión mal hecha, `Revisar l'agenda` da el error de sintaxis en la terminal y `x'); DELETE FROM tareas; --` deja la lista vacía.
- Con la versión buena, los dos textos se añaden como **tareas normales**, con su apóstrofo y su punto y coma, y las demás tareas siguen ahí.
- Después de recuperar la copia, están las tareas que había antes del experimento.
- `bd.py` vuelve a ser igual que al final del paso 4, sin `ejecutar_script`.

**Si falla…**

- La prueba 2 no borra nada y sale `You can only execute one statement at a time`: `insertar_tarea` llama a `ejecutar_sql` (que usa `execute`) en lugar de a `ejecutar_script`.
- `Copy-Item` dice que el archivo está en uso: la aplicación sigue abierta y tiene `tareas.db` abierta. Se cierra la ventana y se repite.
- La copia no existe: el punto 1 se hizo desde otra carpeta. `Copy-Item` trabaja en la carpeta en la que está la terminal, que tiene que ser `C:\dam\di\tododi`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `python` no se reconoce, o abre la Microsoft Store | Python no está instalado o no está en el PATH: se instala desde python.org con la casilla **Add python.exe to PATH** marcada |
| `ModuleNotFoundError: No module named 'PySide6'` | El entorno no está activado (la línea no empieza por `(.venv)`) o no se instalaron los requisitos: `.venv\Scripts\Activate.ps1` y `pip install -r requirements.txt` (paso 1) |
| VS Code subraya `PySide6` en rojo, pero la aplicación funciona | No usa el intérprete del entorno: `Ctrl + Mayús + P` → «Python: Select Interpreter» → el de `.venv` (paso 1) |
| `ModuleNotFoundError: No module named 'bd'` o `'estilos'` | El archivo no está en la carpeta del proyecto, tiene otro nombre (por ejemplo, `bd.py.txt`) o la aplicación se lanza desde otra carpeta (pasos 3 y 5) |
| `ImportError: cannot import name …` | El nombre de la clase o de la función no coincide entre el archivo que la define y el que la importa |
| `TypeError: Expected signal or callable, got "NoneType"` | Un método se ha conectado con paréntesis: `connect(self.metodo)`, sin ellos (paso 1) |
| `AttributeError: 'VentanaTodo' object has no attribute …` | Un control se ha creado sin `self`, o tiene otro nombre en otro método (pasos 2 y 4) |
| `sqlite3.OperationalError: no such table: tareas` | Falta `bd.crear_bd()` en `main()`, antes de crear la ventana (paso 3) |
| Las tareas no están al volver a abrir | Falta `commit()` en `ejecutar_sql`, o se ha lanzado desde otra carpeta y se ha creado otro `tareas.db` (paso 3) |
| La lista repite las tareas | Falta `clear()` al principio de `cargar_tareas` (paso 4) |
| Se borran dos tareas con el mismo texto | El `DELETE` usa el texto en lugar del `id` (paso 4) |
| Un color no se aplica | El `setObjectName` no coincide con la regla, o falta una llave o un `;` en la hoja (paso 5) |
| Las tareas tienen un error con un apóstrofo | `insertar_tarea` sigue con la versión mal hecha del paso 6 |

---

## Lista final de comprobaciones

Con el proyecto terminado, se comprueba:

| Comprobación | Hecho |
|---|---|
| La carpeta `C:\dam\di\tododi` tiene su propio `.venv`, y `pip list` muestra `PySide6-Essentials` 6.12 (paso 1) |  |
| La ventana se titula «TodoDI» y tiene, de arriba abajo, el campo, «Añadir tarea», la lista y «Eliminar tarea» (pasos 1, 2 y 4) |  |
| Una tarea escrita se añade al final de la lista y el campo se vacía; una vacía o con solo espacios, no (paso 2) |  |
| Las tareas siguen ahí al cerrar y volver a abrir, en el mismo orden (paso 3) |  |
| `ventana.py` no tiene SQL: todo está en `bd.py`, y los datos van en `?` (pasos 3 y 6) |  |
| «Eliminar tarea» solo está activado con una tarea elegida, y borra solo esa, también si hay otra con el mismo texto (paso 4) |  |
| Los colores son los de la tabla del paso 5, y el botón desactivado se ve rojo claro (paso 5) |  |
| `Revisar l'agenda` y `x'); DELETE FROM tareas; --` se guardan como tareas normales (paso 6) |  |

---

## Hazlo tú

Un cambio pequeño en el proyecto terminado, para comprobar que se han entendido las señales. Se hace **sin copiar**; la solución está en el desplegable, para comprobarla después.

**Enunciado.** En `ventana.py`:

1. Que el campo, mientras está vacío, muestre en gris el texto de ejemplo **«Escribe una tarea»**.
2. Que, al pulsar **Intro** en el campo, la tarea se añada igual que con el botón.

**Pista.** Un texto de ejemplo es la propiedad `placeholderText` del campo, que se pone con su método `set…` ([UD2, apartado 3](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts)). Al pulsar Intro, un `QLineEdit` emite la señal `returnPressed`. ¿Con qué método se conecta, si tiene que hacer lo mismo que el botón? No hace falta ningún método nuevo.

**Debe pasar:** al abrir, el campo vacío muestra «Escribe una tarea» en gris; al escribir, desaparece. Al escribir `Comprar pan` y pulsar Intro, la tarea aparece al final de la lista, se guarda y el campo se vacía. Con el campo vacío, Intro no añade nada.

<details>
<summary>Solución</summary>

En el `__init__`, debajo de `self.campo = QLineEdit()`:

```python
        self.campo.setPlaceholderText("Escribe una tarea")
```

Y junto a las otras señales, debajo de la conexión de `boton_anadir`:

```python
        self.campo.returnPressed.connect(self.anadir_tarea)
```

- Una señal se conecta con el slot que haga falta, y varias señales pueden ir al mismo slot: el botón y la tecla Intro ejecutan el mismo `anadir_tarea`, así que hacen exactamente lo mismo, también no añadir nada con el campo vacío ([UD2, apartado 4](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#4-señales-y-slots)).
- El texto de ejemplo no es el texto del campo: `self.campo.text()` sigue devolviendo `""` mientras se ve «Escribe una tarea».

</details>

---

## Más práctica

Dos cambios más en el proyecto terminado, con lo visto en los pasos. Cada uno se hace por separado, partiendo del proyecto terminado. Primero se resuelve sin mirar; la solución está en el desplegable.

### 1. Cuántas tareas hay

Añade, debajo del botón «Eliminar tarea», una etiqueta (`QLabel`) que diga cuántas tareas hay: `Tareas: 3`. Tiene que estar siempre al día: al abrir, al añadir y al eliminar.

**Pista.** La lista sabe cuántas filas tiene: `self.lista.count()`. Hay un método por el que pasan siempre las tres situaciones. Un número se mete en un texto con una *f-string*: `f"Tareas: {numero}"`.

**Debe pasar:** con dos tareas guardadas, al abrir sale `Tareas: 2`; al añadir una, `Tareas: 3`; al eliminar una, `Tareas: 2`. Con la lista vacía, `Tareas: 0`.

<details>
<summary>Solución</summary>

En `ventana.py`, `QLabel` en la importación:

```python
from PySide6.QtWidgets import QLabel, QLineEdit, QListWidget, QListWidgetItem, QPushButton, QVBoxLayout, QWidget
```

En el `__init__`, la etiqueta junto a los demás controles, y en la distribución, después de `boton_eliminar`:

```python
        self.etiqueta_total = QLabel()
```

```python
        capa.addWidget(self.etiqueta_total)
```

Y en `cargar_tareas`, después del `for`:

```python
        # Cuántas tareas hay, después de cargarlas
        self.etiqueta_total.setText(f"Tareas: {self.lista.count()}")
```

- Va en `cargar_tareas` porque por ahí pasan el `__init__`, `anadir_tarea` y `eliminar_tarea`: un solo sitio y siempre al día. Por eso se recarga la lista después de cada cambio ([UD2, apartado 12](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#12-las-filas-de-una-lista-roles-y-casillas)).
- La etiqueta tiene que existir antes de la primera llamada a `cargar_tareas`, al final del `__init__`; si se crea después, da `AttributeError`.

</details>

### 2. Eliminar todas

Añade un botón **«Eliminar todas»**, debajo de «Eliminar tarea», que borra todas las tareas de la lista y de la base de datos. Solo está activado si la lista tiene alguna tarea.

**Pista.** En `bd.py`, una función nueva, `eliminar_todas()`, con un `DELETE` sin `WHERE` (el del paso 6, pero bien hecho: es un SQL fijo, sin texto de nadie). En `ventana.py`, el botón, su conexión con un método nuevo de la ventana y, en `cargar_tareas`, su `setEnabled` según `self.lista.count()`.

**Debe pasar:** con tareas en la lista, el botón está activado; al pulsarlo, la lista se queda vacía y el botón se desactiva. Al cerrar y volver a abrir, sigue vacía y el botón sigue desactivado. Al añadir una tarea, se vuelve a activar.

<details>
<summary>Solución</summary>

En `bd.py`, al final:

```python
def eliminar_todas():
    # Sin WHERE, el DELETE borra todas las filas de la tabla
    ejecutar_sql("DELETE FROM tareas")
```

En `ventana.py`, en el `__init__`: el botón junto a los demás controles, su `addWidget` debajo del de `boton_eliminar` y su conexión junto a las otras señales:

```python
        self.boton_vaciar = QPushButton("Eliminar todas")
```

```python
        capa.addWidget(self.boton_vaciar)
```

```python
        self.boton_vaciar.clicked.connect(self.eliminar_todas)
```

En `cargar_tareas`, después del `for`:

```python
        # Solo se puede vaciar la lista si tiene alguna tarea
        self.boton_vaciar.setEnabled(self.lista.count() > 0)
```

Y un método nuevo en la clase:

```python
    def eliminar_todas(self):
        # Se borran todas de la base de datos y se vuelve a cargar la lista, ya vacía
        bd.eliminar_todas()
        self.cargar_tareas()
```

- El SQL va en `bd.py` y la ventana solo lo pide, como en el paso 3. Las dos funciones se llaman igual, `eliminar_todas`, pero no se confunden: una es `bd.eliminar_todas` y la otra, `self.eliminar_todas`.
- El botón se activa o desactiva en `cargar_tareas` por lo mismo que la etiqueta del ejercicio 1: es el sitio por el que pasan todos los cambios.
- Borrar todo de golpe es peligroso: en una aplicación de verdad, se pediría confirmación antes (está en «Para ampliar»).

</details>

---

## Para ampliar

- **Confirmar antes de borrar.** Con `QMessageBox.question`, «Eliminar tarea» y «Eliminar todas» pueden preguntar antes de hacerlo, con «No» como botón por defecto: [UD2, apartado 13](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#13-diálogos-estándar-confirmar-y-pedir-un-texto).
- **La base de datos siempre junto al código.** Con `RUTA = Path(__file__).with_name("tareas.db")`, `tareas.db` se encuentra aunque la aplicación se lance desde otra carpeta, y con `try` / `finally` la conexión se cierra aunque la consulta falle: [UD2, apartado 11](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas).
- **Las capas de una aplicación.** TodoDI ya separa la presentación (`ventana.py`, `estilos.py`) de los datos (`bd.py`); cómo se lee una aplicación por capas, siguiendo sus `import`: [UD2, apartado 17](../1a-evaluacion/UD2-pyside6-y-qt-designer/apuntes.md#17-una-aplicación-por-capas-quién-importa-a-quién-y-la-interfaz-de-un-módulo).
- **Una lista con tabla, búsqueda y orden.** La actividad [A27 · Model/View](../1a-evaluacion/UD2-pyside6-y-qt-designer/actividades/A27-model-view.md) muestra los datos en una tabla con un modelo, y permite buscar y ordenar.
