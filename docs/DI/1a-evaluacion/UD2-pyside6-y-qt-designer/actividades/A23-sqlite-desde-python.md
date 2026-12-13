# DI · A23 · SQLite desde Python: una lista de lecturas

**Para descargar:** el [proyecto terminado](A23-lecturas.zip), con `main.py`, `ventana.py`, `bd.py` y `requirements.txt`, para compararlo con el propio al terminar. No trae `lecturas.db`: la crea el programa la primera vez.

## Introducción

**`lecturas`** es una ventana con un campo, un botón «Añadir» y una lista de los libros leídos. Lo que se añade se guarda en una base de datos **SQLite**, `lecturas.db`, y al volver a abrir la aplicación sigue ahí.

SQLite es una base de datos en un solo archivo, sin servidor, y Python la trae: `import sqlite3`. Todo el SQL (*Structured Query Language*, el lenguaje de las bases de datos) va en `bd.py`, que no usa Qt; la ventana le pide lo que necesita y no sabe cómo se guarda.

El flujo, cada vez que se añade una lectura:

```text
clic en «Añadir» → anadir_lectura() → bd.insertar_lectura(titulo)
                                         └→ INSERT … VALUES (?)  con el título aparte
                 → cargar_lecturas() → bd.obtener_lecturas()
                                         └→ SELECT id, titulo … → [(1, 'Rayuela'), (2, …)]
                 → la lista se vacía y se vuelve a llenar, una fila por tupla
```

Primero se escribe y se prueba `bd.py` solo, desde el intérprete de Python, sin ninguna ventana; después se pone la ventana encima. Son cinco pasos: la base de datos, insertar, leer, la lista y la inyección SQL.

## Paso 1 · El proyecto y la base de datos

**Qué se consigue.** La carpeta `C:\dam\di\lecturas`, con su entorno, y `bd.py`, que crea el archivo `lecturas.db` con una tabla `lecturas`.

**Lo que hay que saber.**

- **Cada consulta, los mismos pasos:** abrir la conexión (`connect`, que crea el archivo si no existe), ejecutar (`execute`), leer las filas (`fetchall`, antes de cerrar), confirmar los cambios (`commit`) y cerrar (`close`). Van una sola vez, en `ejecutar_sql`, y las demás funciones la usan. [UD2, apartado 11](../apuntes.md#sqlite-paso-a-paso).
- **`try` / `finally`:** lo que va en `finally` se ejecuta siempre, también si la consulta falla. Así la conexión se cierra pase lo que pase.
- **La ruta:** `Path(__file__).with_name("lecturas.db")` pone la base de datos junto a `bd.py`, se lance el programa desde donde se lance. Con `"lecturas.db"` a secas, se buscaría en la carpeta desde la que se lanza. [UD2, apartado 11](../apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas).
- **`CREATE TABLE IF NOT EXISTS`** crea la tabla solo la primera vez. `INTEGER PRIMARY KEY AUTOINCREMENT` hace que SQLite ponga solo el `id` de cada fila, sin repetir nunca uno ya usado.
- **El intérprete de Python** (`python` a secas) ejecuta cada línea al pulsar Intro y enseña lo que devuelve. Sirve para probar `bd.py` antes de que exista ninguna ventana.

**Qué hay que hacer.**

1. Crea la carpeta, ábrela en VS Code y prepara el entorno como en [A21, paso 1](A21-minidi-y-su-ejecutable.md#paso-1--el-proyecto-y-su-entorno), con `requirements.txt` con la línea `PySide6-Essentials==6.12.*`:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\lecturas
   cd C:\dam\di\lecturas
   code .
   ```

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Crea `bd.py`:

   ```python
   # bd.py: la base de datos de lecturas. Aquí está todo el SQL; no usa Qt
   import sqlite3
   from pathlib import Path

   # El archivo de la base de datos, junto a este bd.py, se ejecute desde donde se ejecute
   RUTA = Path(__file__).with_name("lecturas.db")


   def ejecutar_sql(sql, valores=()):
       """Ejecuta una consulta y devuelve sus filas: una lista de tuplas, vacía si no hay ninguna."""
       # Abre la conexión: si el archivo no existe, lo crea vacío
       conexion = sqlite3.connect(RUTA)
       try:
           # Ejecuta la consulta, con cada valor en el lugar de su ?
           cursor = conexion.execute(sql, valores)
           # Lee todas las filas del resultado, antes de cerrar
           filas = cursor.fetchall()
           # Confirma los cambios: sin commit, al cerrar se pierden
           conexion.commit()
           return filas
       finally:
           # Se ejecuta siempre, también si la consulta falla: el archivo no queda bloqueado
           conexion.close()


   def crear_bd():
       # Solo la crea la primera vez: si la tabla ya existe, no hace nada
       ejecutar_sql("""
           CREATE TABLE IF NOT EXISTS lecturas (
               id     INTEGER PRIMARY KEY AUTOINCREMENT,
               titulo TEXT NOT NULL
           )
       """)
   ```

3. Pruébalo en el intérprete. En la terminal, con el entorno activado, escribe `python` y, detrás de cada `>>>`, una línea (lo que no lleva `>>>` es lo que responde Python):

   ```pycon
   >>> import bd
   >>> bd.crear_bd()
   >>> bd.ejecutar_sql("SELECT name FROM sqlite_master")
   [('lecturas',), ('sqlite_sequence',)]
   >>> exit()
   ```

   `sqlite_master` es la tabla en la que SQLite apunta lo que hay en la base de datos.

**Comprueba que…**

- En la carpeta del proyecto ha aparecido `lecturas.db`.
- La consulta a `sqlite_master` devuelve `lecturas`, la tabla creada, y `sqlite_sequence`, donde SQLite guarda el último `id` usado por `AUTOINCREMENT`.
- Volver a llamar a `bd.crear_bd()` no da ningún error: la tabla ya existe y `IF NOT EXISTS` no hace nada.

## Paso 2 · Insertar con parámetros

**Qué se consigue.** La función `insertar_lectura(titulo)`, que guarda un título en la tabla, también si lleva un apóstrofo, como «L'Odissea».

**Lo que hay que saber.**

- **Los valores van en `?`**, nunca pegados en el texto del SQL. Cada `?` se rellena, por orden, con un valor de la tupla que va aparte. La orden y el dato viajan por separado, y el dato se guarda tal cual, contenga lo que contenga. [UD2, apartado 16](../apuntes.md#los-valores-de-una-consulta-y-la-inyección-sql).
- **Una tupla de un valor lleva coma:** `(titulo,)`. `(titulo)`, sin coma, es solo `titulo` entre paréntesis.
- **`commit()`** confirma los cambios. Sin él, al cerrar la conexión, lo que ha hecho el `INSERT` se descarta.

**Qué hay que hacer.**

1. Añade al final de `bd.py`:

   ```python
   def insertar_lectura(titulo):
       # El título va en el ?, nunca pegado dentro del SQL. (titulo,) es una tupla de un valor
       ejecutar_sql("INSERT INTO lecturas (titulo) VALUES (?)", (titulo,))
   ```

2. Pruébalo en el intérprete (`python`):

   ```pycon
   >>> import bd
   >>> bd.insertar_lectura("Rayuela")
   >>> bd.insertar_lectura("L'Odissea")
   >>> bd.ejecutar_sql("SELECT * FROM lecturas")
   [(1, 'Rayuela'), (2, "L'Odissea")]
   >>> exit()
   ```

**Comprueba que…**

- La consulta devuelve las dos lecturas, cada una con su `id`, 1 y 2, que ha puesto SQLite.
- «L'Odissea» se ha guardado con su apóstrofo. Python la escribe entre comillas dobles precisamente porque lleva una comilla simple dentro.
- Al salir y volver a entrar en el intérprete, `bd.ejecutar_sql("SELECT * FROM lecturas")` devuelve lo mismo: está guardado en `lecturas.db`.

## Paso 3 · Leer las filas

**Qué se consigue.** La función `obtener_lecturas()`, que devuelve todas las lecturas como una lista de tuplas, y saber sacar cada valor de una tupla.

**Lo que hay que saber.**

- **`fetchall()`** devuelve una lista con una **tupla por fila**, con las columnas en el orden del `SELECT`: `SELECT id, titulo` da `[(1, 'Rayuela'), (2, "L'Odissea")]`. [UD2, apartado 11](../apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas).
- `filas[0]` es la primera tupla, y `filas[0][1]`, su segundo valor, el título.
- **`for id_lectura, titulo in filas:`** reparte cada tupla en dos variables, en orden: es lo que hará la ventana.
- `ORDER BY id` las devuelve en el orden en que se añadieron.

**Qué hay que hacer.**

1. Añade al final de `bd.py`:

   ```python
   def obtener_lecturas():
       # Una tupla por lectura, en el orden en que se añadieron: [(1, 'Rayuela'), ...]
       return ejecutar_sql("SELECT id, titulo FROM lecturas ORDER BY id")
   ```

2. Pruébalo en el intérprete:

   ```pycon
   >>> import bd
   >>> filas = bd.obtener_lecturas()
   >>> filas
   [(1, 'Rayuela'), (2, "L'Odissea")]
   >>> filas[0]
   (1, 'Rayuela')
   >>> filas[0][1]
   'Rayuela'
   >>> for id_lectura, titulo in filas:
   ...     print(id_lectura, titulo)
   ...
   1 Rayuela
   2 L'Odissea
   >>> exit()
   ```

   El `for` ocupa varias líneas: después de `print(…)`, que va con cuatro espacios delante, se pulsa Intro en la línea vacía (`...`) para que se ejecute.

**Comprueba que…** `filas` es una lista de tuplas, `filas[0][1]` es el título de la primera lectura y el `for` escribe una línea por lectura, con su `id` y su título.

## Paso 4 · Las filas en una lista

**Qué se consigue.** La ventana «Lecturas»: al escribir un título y pulsar «Añadir» (o Intro), se guarda y aparece en la lista con su número, «3. Cien años de soledad». Al cerrar y volver a abrir, la lista sigue igual.

**Lo que hay que saber.**

- **`QListWidget`** es una lista de textos: `addItem(texto)` añade una fila al final y `clear()` las borra todas. [UD2, apartado 12](../apuntes.md#12-las-filas-de-una-lista-roles-y-casillas).
- **Recargar desde la base de datos.** Después de guardar, la lista se vacía y se vuelve a llenar con lo que devuelve `obtener_lecturas()`. Así enseña siempre lo que de verdad está guardado, con el `id` que ha puesto SQLite. Sin `clear()`, las filas de antes se repetirían debajo. [UD2, apartado 17](../apuntes.md#organizar-la-aplicación-capas-lista-recargada-y-dataclass).
- **Separación:** `ventana.py` llama a `bd.insertar_lectura` y `bd.obtener_lecturas`, y no escribe SQL; `bd.py` no usa Qt.
- `main.py` llama a `bd.crear_bd()` **antes** de crear la ventana, porque la ventana lee la tabla al abrirse.
- `returnPressed` es la señal de Intro en un `QLineEdit`: conectada al mismo método que el botón, Intro hace lo mismo que «Añadir».

**Qué hay que hacer.**

1. Crea `ventana.py`:

   ```python
   # ventana.py: la ventana de lecturas. Pide los datos a bd.py y no escribe SQL
   from PySide6.QtWidgets import QHBoxLayout, QLineEdit, QListWidget, QPushButton, QVBoxLayout, QWidget

   import bd


   class VentanaLecturas(QWidget):
       def __init__(self):
           super().__init__()
           self.setWindowTitle("Lecturas")
           self.resize(400, 300)
           self.crear_controles()
           self.colocar_controles()
           self.conectar_senales()
           # Las lecturas guardadas, al abrir
           self.cargar_lecturas()

       def crear_controles(self):
           self.campo_titulo = QLineEdit()
           self.campo_titulo.setPlaceholderText("Título del libro")
           self.boton_anadir = QPushButton("&Añadir")
           self.lista = QListWidget()

       def colocar_controles(self):
           # Arriba, el campo y el botón, uno al lado del otro; debajo, la lista
           fila = QHBoxLayout()
           fila.addWidget(self.campo_titulo)
           fila.addWidget(self.boton_anadir)
           principal = QVBoxLayout(self)
           principal.addLayout(fila)
           principal.addWidget(self.lista)

       def conectar_senales(self):
           self.boton_anadir.clicked.connect(self.anadir_lectura)
           # Intro en el campo hace lo mismo que el botón
           self.campo_titulo.returnPressed.connect(self.anadir_lectura)

       def cargar_lecturas(self):
           # Vacía la lista y la vuelve a llenar con lo que hay guardado
           self.lista.clear()
           for id_lectura, titulo in bd.obtener_lecturas():
               # Cada fila es una tupla (id, titulo): el for la reparte en dos variables
               self.lista.addItem(f"{id_lectura}. {titulo}")

       def anadir_lectura(self):
           titulo = self.campo_titulo.text().strip()
           if titulo:
               bd.insertar_lectura(titulo)
               # Se recarga: la lista enseña siempre lo que de verdad está guardado
               self.cargar_lecturas()
               self.campo_titulo.clear()
   ```

2. Crea `main.py`:

   ```python
   # main.py: el punto de entrada. Se ejecuta con «python main.py»
   import sys

   from PySide6.QtWidgets import QApplication

   import bd
   from ventana import VentanaLecturas


   def main():
       # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
       bd.crear_bd()
       app = QApplication(sys.argv)
       ventana = VentanaLecturas()
       ventana.show()
       sys.exit(app.exec())


   if __name__ == "__main__":
       main()
   ```

3. Ejecuta `python main.py`.

**Comprueba que…**

- Al abrir, la lista tiene las dos lecturas de los pasos anteriores: «1. Rayuela» y «2. L'Odissea».
- Al escribir «Cien años de soledad» y pulsar Intro, aparece «3. Cien años de soledad» y el campo se vacía.
- Un título vacío o de solo espacios no añade nada.
- Al cerrar y volver a abrir, las tres lecturas siguen ahí, en el mismo orden.
- Desde otra carpeta, `cd C:\dam` y `python C:\dam\di\lecturas\main.py`, salen las mismas lecturas y no aparece ningún `lecturas.db` en `C:\dam`. Vuelve después a la carpeta del proyecto: `cd C:\dam\di\lecturas`.

## Paso 5 · La inyección SQL

**Qué se consigue.** Ver qué pasa si el título se **pega** dentro del SQL en lugar de ir en `?`: un apóstrofo rompe la consulta, y un texto preparado borra todas las lecturas. Después se vuelve a `?`.

**Lo que hay que saber.**

- Si el texto que se escribe se pega dentro del SQL, **pasa a formar parte de la orden**, y quien lo escribe puede cambiar lo que hace la consulta: es la **inyección SQL**. [UD2, apartado 16](../apuntes.md#16-la-inyección-sql).
- Con el título `x'); DELETE FROM lecturas; --`, la consulta pegada queda `INSERT INTO lecturas (titulo) VALUES ('x'); DELETE FROM lecturas; --')`: la `'` cierra el texto, `;` termina la sentencia, `DELETE FROM lecturas;` es una sentencia nueva que borra todas las filas y `--` convierte en comentario lo que sobraba. Primero se guarda «x», y después se borra todo, «x» incluida.
- **`executescript`** ejecuta todas las sentencias de un texto. Se usa aquí solo para ver el problema.
- La única forma segura es la **consulta parametrizada**: los datos, siempre en `?`.

**Qué hay que hacer.**

1. Cierra la aplicación. En `bd.py`, cambia `insertar_lectura` por esta versión, que pega el título dentro del SQL:

   ```python
   def insertar_lectura(titulo):
       # MAL, solo para ver el problema: el título se pega dentro del SQL
       conexion = sqlite3.connect(RUTA)
       conexion.executescript("INSERT INTO lecturas (titulo) VALUES ('" + titulo + "')")
       conexion.close()
   ```

2. Ejecuta `python main.py` y añade, uno detrás de otro, estos tres títulos, mirando la lista y la terminal después de cada uno:
   - `Ficciones`
   - `L'Odissea`
   - `x'); DELETE FROM lecturas; --`
3. Cierra la aplicación, vuelve a poner en `bd.py` la versión del paso 2, con `?`, y añade otra vez `x'); DELETE FROM lecturas; --`.

**Comprueba que…**

- Con el SQL pegado, `Ficciones` se guarda bien: con un texto normal, el fallo no se ve.
- `L'Odissea` no se guarda: el título se queda en el campo y en la terminal sale `sqlite3.OperationalError: near "Odissea": syntax error`. El apóstrofo ha cerrado el texto antes de tiempo.
- `x'); DELETE FROM lecturas; --` **vacía la lista**: se han borrado todas las lecturas, sin ningún error.
- Con `?`, el mismo texto se guarda tal cual, como un título más, y su número no es el 1, sino el siguiente al de la fila «x» que se insertó y se borró: `AUTOINCREMENT` no reutiliza los `id` de las filas borradas.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| `sqlite3.OperationalError: no such table: lecturas` | No se ha llamado a `crear_bd()` antes de leer | En `main.py`, `bd.crear_bd()` antes de crear la ventana |
| Al volver a abrir, la lista está vacía | Falta `commit()`, o la base de datos se ha creado en otra carpeta | Revisa `ejecutar_sql` y que `RUTA` use `Path(__file__)` |
| `sqlite3.ProgrammingError: Incorrect number of bindings supplied` | Los valores no van en una tupla: `(titulo)` sin coma | `(titulo,)`, con la coma |
| Las filas salen repetidas | `cargar_lecturas` no vacía la lista antes de llenarla | `self.lista.clear()` al principio |
| `sqlite3.OperationalError: near "…": syntax error` al añadir | El título va pegado en el SQL | Los valores, siempre en `?` |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\lecturas` tiene `main.py`, `ventana.py`, `bd.py`, `requirements.txt`, `.venv` y, tras la primera ejecución, `lecturas.db` |
| 2 | `bd.py` no importa nada de PySide6, y `ventana.py` no tiene SQL |
| 3 | Al añadir un título, aparece en la lista con su número, y el campo se vacía |
| 4 | Un título vacío o de solo espacios no se añade |
| 5 | Al cerrar y volver a abrir, las lecturas siguen ahí, en el mismo orden |
| 6 | Lanzado desde `C:\dam`, salen las mismas lecturas |
| 7 | `insertar_lectura` usa `?`, y un título con apóstrofo o con `DELETE` se guarda tal cual |

## Hazlo tú

En `ejecutar_sql`, comenta la línea `conexion.commit()` poniéndole `#` delante. Abre la aplicación, añade «Sin commit» y fíjate en la lista. Ciérrala y vuelve a abrirla. ¿Qué ha pasado, y por qué la lista parecía correcta? Después, vuelve a quitar el `#`.

<details>
<summary>Solución</summary>

Al añadir, «Sin commit» **no aparece** en la lista: `cargar_lecturas` abre una conexión nueva, y el `INSERT` de la conexión anterior se descartó al cerrarla, sin confirmar. Al volver a abrir la aplicación, tampoco está. Si la lista se llenara directamente con lo escrito en el campo, en lugar de recargarla desde la base de datos, se vería la lectura y parecería guardada: el fallo solo se notaría al volver a abrir. Recargar desde la base de datos enseña lo que de verdad hay guardado ([UD2, apartado 11](../apuntes.md#sqlite-paso-a-paso)).

</details>

## Más práctica

Añade a `bd.py` una función `contar_lecturas()` que devuelva cuántas lecturas hay, con `SELECT COUNT(*) FROM lecturas`, y haz que el título de la ventana diga «Lecturas (3)», y cambie al añadir una.

<details>
<summary>Solución</summary>

En `bd.py`:

```python
def contar_lecturas():
    # Una sola fila con una sola columna: [(3,)]. [0][0] saca el número
    return ejecutar_sql("SELECT COUNT(*) FROM lecturas")[0][0]
```

Al final de `cargar_lecturas`, en `ventana.py`, que se ejecuta al abrir y después de cada cambio:

```python
        self.setWindowTitle(f"Lecturas ({bd.contar_lecturas()})")
```

`COUNT(*)` devuelve una fila con un valor: una lista con una tupla de un elemento, `[(3,)]`. El primer `[0]` saca la tupla, y el segundo, el número.

</details>

## Para ampliar

- **El módulo `sqlite3`**, en la documentación oficial de Python, en inglés: [sqlite3 — DB-API 2.0 interface for SQLite databases](https://docs.python.org/3/library/sqlite3.html).
