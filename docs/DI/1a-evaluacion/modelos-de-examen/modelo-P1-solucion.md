# DI · Modelo de examen del P1 · soluciones

El modelo de examen sin soluciones: [modelo de examen del P1](modelo-P1.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae el trozo de código o de diseño al que se refiere. No hay que escribir código.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

---

**1.** En `main.py` de valora (semana 4), `almacen.crear_bd()` no recibe nada ni devuelve nada, `app` es la `QApplication` y `ventana`, una `VentanaPrincipal`, que hereda de `QWidget`. Une cada línea con lo que hace.

```python
def main():
    # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
    almacen.crear_bd()
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())
```

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `almacen.crear_bd()` | a | Hace visible la ventana, que ya está creada con sus controles |
| 2 | `app = QApplication(sys.argv)` | b | Crea la tabla `valora` si todavía no existe, antes de que la ventana la lea al abrirse |
| 3 | `ventana.show()` | c | Crea la ventana y la muestra a la vez |
| 4 | `sys.exit(app.exec())` | d | Crea el objeto que gestiona los eventos de toda la aplicación; tiene que existir antes que cualquier ventana |
| | | e | Arranca el bucle de eventos y, cuando se cierra la última ventana, termina el programa con el código que devuelve |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **e**

*Por qué:* La tabla tiene que existir **antes** de crear la ventana, porque `VentanaPrincipal` llama a `actualizar_resumen` en su `__init__` y lee la base de datos; `CREATE TABLE IF NOT EXISTS` solo la crea la primera vez. La `QApplication` es única y va antes que cualquier ventana. Crear la ventana (`VentanaPrincipal()`) y mostrarla (`show()`) son dos cosas distintas: la c no es ninguna de las cuatro líneas. `app.exec()` se queda atendiendo clics y teclas hasta que se cierra la última ventana, y `sys.exit` termina con el código que devuelve. *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas).)*

**2.** Con esta orden, en `C:\dam\di\valora` y con el entorno activado, se crea `dist\valora\valora.exe`, que abre valora con doble clic. Si después se cambia `ventana.py`, el cambio se ve al abrir `valora.exe`, sin volver a ejecutar `pyinstaller`.

```powershell
pyinstaller --windowed --name valora main.py
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El ejecutable es una **copia**: PyInstaller sigue los `import` desde `main.py` y mete en `dist\valora` lo que hay en ese momento. Los cambios posteriores no llegan a él hasta que se vuelve a crear. `--windowed` evita la ventana de la consola y `--name` da el nombre; sin `--onefile`, el resultado es una carpeta con el `.exe` y `_internal`. *(En la actividad: [A21, paso 3](../UD2-pyside6-y-qt-designer/actividades/A21-minidi-y-su-ejecutable.md#paso-3--el-ejecutable-en-una-carpeta); en la guía: [valora, semana 3](../proyectos/valora/guia.md#semana-3--la-primera-ventana).)*

**3.** Según este criterio de la auditoría de A12, un título blanco de 24 píxeles sobre `#2196f3` (contraste 3,12:1) lo cumple, y un botón con el texto blanco de 16 píxeles sobre el mismo fondo no lo cumple.

```markdown
| Criterio de WCAG 2.2 | Nivel | Qué pide |
|---|---|---|
| 1.4.3 Contraste mínimo | AA | Texto normal con al menos 4,5:1 con su fondo; texto grande, 3:1 |
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un título de 24 píxeles es **texto grande**, y le basta 3:1: 3,12:1 llega. El texto del botón, de 16 píxeles, es **texto normal** y necesita 4,5:1: 3,12:1 no llega. Con `#1976d2`, el contraste con blanco sube a 4,60:1 y valdría para los dos. *(En la actividad: [A12, Hazlo tú](../UD1-diseno-usabilidad-y-accesibilidad/actividades/A12-auditoria-de-accesibilidad.md#hazlo-tú).)*

**4.** Las tareas de este guion de valora están bien escritas para una prueba con usuarios: dicen lo que hay que conseguir y ninguna usa las palabras de un botón. Por eso T2 no dice «abre Pesos… y pon 50, 25 y 25».

```text
TAREAS (se leen una a una)
T1. Valora el módulo: al docente le das un 4, a los materiales un 3 y a las clases un 5.
    Hazlo sin usar el ratón.
T2. Ahora el docente tiene que contar el doble que cada una de las otras dos categorías.
T3. Di qué nota global tiene el módulo y cómo se ha calculado.
T4. Valora otra vez: 2, 3 y 3, como prefieras.
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una tarea dice **qué** quiere conseguir la persona, no **cómo**: si nombrara el botón o el diálogo, ya no se probaría si se encuentra. T2 obliga a descubrir que los pesos están en «Pesos…» y a calcular que el doble de cada una de las otras es 50, 25 y 25. *(En la actividad: [A14, paso 3](../UD1-diseno-usabilidad-y-accesibilidad/actividades/A14-prueba-con-usuarios.md#paso-3--el-guion-de-la-prueba); en la guía: [valora, semana 6](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras).)*

**5.** En el diseño de valora en Penpot, el wireframe ya lleva los colores de esta paleta, y el mockup solo decide qué hay en cada pantalla y dónde va cada zona.

```markdown
| Uso | Color | Sobre | Contraste |
|---|---|---|---|
| Texto | `#1a1a1a` | `#f5f5f5` | 15,96:1 |
| Botón: fondo, y su texto blanco | `#1f5fbf` | texto `#ffffff` | 6,09:1 |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es al revés. El **wireframe** decide qué hay en cada pantalla y dónde, solo en grises; el **mockup** decide cómo se ve, con los colores de la paleta, la tipografía y los iconos; y el **prototipo** enlaza las pantallas para probar la navegación. *(En la guía: [valora, semana 2](../proyectos/valora/guia.md#semana-2--el-diseño-wireframe-mockup-y-prototipo); en la actividad: [A13](../UD1-diseno-usabilidad-y-accesibilidad/actividades/A13-del-wireframe-al-mockup.md).)*

**6.** Las líneas de la izquierda son de `ventana.py` de valora (semanas 4 a 6). `barra` es una `QToolBar`, `self.boton_guardar` un `QPushButton`, `self.etiqueta_pesos` un `QLabel` y `resumen.pesos` un `str`. Une cada línea con la heurística de Nielsen que atiende.

| | Línea | | Heurística |
|---|---|---|---|
| 1 | `barra.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)` | a | 1. Visibilidad del estado del sistema |
| 2 | `self.boton_guardar.setToolTip("Se activa cuando las tres categorías tienen nota (Ctrl+S)")` | b | 8. Diseño estético y minimalista |
| 3 | `self.etiqueta_pesos.setText(f"Pesos: {resumen.pesos}")` | c | 5. Prevención de errores |
| 4 | `self.boton_guardar.setEnabled(False)`, hasta que las tres categorías tienen nota | d | 6. Reconocer mejor que recordar |
| | | e | 10. Ayuda y documentación |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Son las mejoras de la prueba con usuarios. **M1**: con el texto junto al icono, cada botón de la barra se reconoce sin adivinarlo (6). **M2**: el *tooltip* explica por qué «Guardar valoración» está desactivado y recuerda el atajo (10). **M3**: la línea de los pesos dice con qué pesos se ha calculado la nota global (1). Y no dejar guardar una valoración a medias evita el error en lugar de avisar después (5). *(En la guía: [valora, semana 6](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras) y [semana 1](../proyectos/valora/guia.md#semana-1--para-quién-es-valora-y-qué-tiene-que-hacer).)*

**7.** `crear_nota(self)` devuelve el `QSpinBox` de cada nota. Con `setRange(1, 5)`, `calcular_media` no necesita comprobar si alguien ha escrito un 7 o una letra: el control no deja escribirlos, y su `value()` siempre es un `int` de 1 a 5.

```python
    def crear_nota(self):
        # Un número del 1 al 5: el QSpinBox no deja escribir letras ni un 7
        spin = QSpinBox()
        spin.setRange(1, 5)
        return spin
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Elegir el control adecuado ya evita el error: un `QSpinBox` solo admite números, y `setRange` los limita. Es prevención de errores (heurística 5): no hay que comprobar nada después, porque el valor no puede salir del rango. Además, `crear_nota` está escrito una vez y se usa tres veces: un cambio del rango se hace en un solo sitio. *(En la guía: [valora, semana 3](../proyectos/valora/guia.md#semana-3--la-primera-ventana).)*

**8.** `self.spin_docente`, `self.spin_materiales` y `self.spin_clases` son `QSpinBox` y `self.etiqueta_media` un `QLabel`. Con docente 4, materiales 3 y clases 4, la etiqueta dice «Media: 3.6», porque `:.1f` corta los decimales que sobran de 11 / 3 = 3.666…

```python
    def calcular_media(self):
        notas = [self.spin_docente.value(), self.spin_materiales.value(), self.spin_clases.value()]
        media = sum(notas) / len(notas)
        # :.1f escribe el número con un decimal: 3.6666… sale 3.7
        self.etiqueta_media.setText(f"Media: {media:.1f}")
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `:.1f` **redondea** a un decimal, no corta: 3.666… sale «3.7», como dice el propio comentario. Con 4, 3 y 5, 12 / 3 = 4.0 sale «Media: 4.0». *(En la guía: [valora, semana 3](../proyectos/valora/guia.md#semana-3--la-primera-ventana).)*

**9.** En la ventana de inscripción de A22, `principal` es el `QVBoxLayout` de la ventana, `fila` un `QHBoxLayout`, `rejilla` un `QGridLayout` y `formulario` un `QFormLayout`; `self.boton_todos` es un `QPushButton`, `self.casilla_avisos` un `QCheckBox` y `self.texto_observaciones` un `QTextEdit`. Une cada línea con lo que consigue.

| | Línea | | Qué consigue |
|---|---|---|---|
| 1 | `fila.addStretch()`, delante de `fila.addWidget(self.boton_resumen)` | a | El control ocupa la fila entera del formulario, sin etiqueta |
| 2 | `rejilla.addWidget(self.boton_todos, 2, 0, 1, 3)` | b | El control se queda con todo el alto que sobra al agrandar la ventana |
| 3 | `formulario.addRow(self.casilla_avisos)` | c | Crea un segundo layout propio de la ventana, al lado del principal |
| 4 | `principal.addWidget(self.texto_observaciones, 1)` | d | El botón queda a la derecha, empujado por un espacio elástico que ocupa lo que sobra |
| | | e | El botón va en la fila 2, desde la columna 0, y ocupa 1 fila y 3 columnas: todo el ancho del recuadro |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `addStretch()` añade un espacio elástico; delante del botón, en una fila horizontal, lo empuja a la derecha, y sigue ahí al ensanchar la ventana. En un `QGridLayout`, los dos últimos números de `addWidget` dicen cuántas filas y columnas ocupa el control. `addRow` con un solo control lo pone en la fila entera. El segundo parámetro de `addWidget` es el factor de estiramiento: el `QTextEdit`, que puede crecer, se lleva el alto que sobra. Una ventana tiene un solo layout propio; los demás van dentro con `addLayout`. *(En la actividad: [A22, pasos 3 a 5](../UD2-pyside6-y-qt-designer/actividades/A22-controles-y-layouts.md#paso-3--leer-los-controles).)*

**10.** `self.opcion_manana` y `self.opcion_tarde` son `QRadioButton`, `grupo` un `QGroupBox` y `fila` un `QHBoxLayout`. Si `self.opcion_tarde` se pusiera en otro `QGroupBox`, distinto del de `self.opcion_manana`, se podrían tener marcadas las dos opciones a la vez.

```python
    def crear_grupo_turno(self):
        # Los dos botones de opción, dentro del mismo recuadro: al marcar uno, se desmarca el otro
        grupo = QGroupBox("Turno")
        fila = QHBoxLayout(grupo)
        fila.addWidget(self.opcion_manana)
        fila.addWidget(self.opcion_tarde)
        return grupo
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Los botones de opción se excluyen entre los que tienen **el mismo padre**. Por eso van juntos dentro del mismo `QGroupBox`: con padres distintos, marcar uno no desmarca el otro. Una `QCheckBox`, en cambio, es independiente de las demás. *(En la actividad: [A22, paso 2](../UD2-pyside6-y-qt-designer/actividades/A22-controles-y-layouts.md#paso-2--casillas-botones-de-opción-y-un-deslizador).)*

**11.** En `bd.py` de A23, `RUTA` es un `Path`, `sql` un `str` y `valores` una tupla; `conexion` es una `sqlite3.Connection` y `cursor`, el cursor que devuelve `execute`. Une cada línea con lo que hace.

```python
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
```

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `conexion = sqlite3.connect(RUTA)` | a | Confirma los cambios; sin esta línea, lo que ha hecho un `INSERT` se descarta al cerrar |
| 2 | `filas = cursor.fetchall()` | b | Abre el archivo de la base de datos y, si no existe, lo crea vacío |
| 3 | `conexion.commit()` | c | Cierra la conexión siempre, también si la consulta falla, y el archivo no queda bloqueado |
| 4 | `conexion.close()`, dentro de `finally` | d | Deshace los cambios de la consulta si ha fallado |
| | | e | Da las filas del resultado como una lista de tuplas; se piden antes de cerrar |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Cada consulta sigue los mismos pasos, escritos una sola vez en `ejecutar_sql`: abrir, ejecutar, leer las filas, confirmar y cerrar. Lo que va en `finally` se ejecuta siempre, aunque la consulta lance un error. Ninguna de las cuatro líneas deshace cambios. *(En la actividad: [A23, paso 1](../UD2-pyside6-y-qt-designer/actividades/A23-sqlite-desde-python.md#paso-1--el-proyecto-y-la-base-de-datos).)*

**12.** `titulo` es un `str`. Si se escribe `(titulo)` en lugar de `(titulo,)`, `insertar_lectura("Rayuela")` guarda la lectura igual, porque los paréntesis solos ya forman una tupla de un valor.

```python
def insertar_lectura(titulo):
    # El título va en el ?, nunca pegado dentro del SQL. (titulo,) es una tupla de un valor
    ejecutar_sql("INSERT INTO lecturas (titulo) VALUES (?)", (titulo,))
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `(titulo)`, sin coma, es solo `titulo` entre paréntesis: un `str`. SQLite toma cada letra como un valor, y da `sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 1, and there are 7 supplied.` Una tupla de un valor lleva coma: `(titulo,)`. *(En la actividad: [A23, paso 2](../UD2-pyside6-y-qt-designer/actividades/A23-sqlite-desde-python.md#paso-2--insertar-con-parámetros).)*

**13.** Con esta versión de `insertar_lectura`, el título `x'); DELETE FROM lecturas; --` guarda primero la lectura «x» y después borra todas las filas de `lecturas`, «x» incluida, sin dar ningún error.

```python
def insertar_lectura(titulo):
    # MAL, solo para ver el problema: el título se pega dentro del SQL
    conexion = sqlite3.connect(RUTA)
    conexion.executescript("INSERT INTO lecturas (titulo) VALUES ('" + titulo + "')")
    conexion.close()
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Pegado, el texto pasa a formar parte de la orden: `INSERT INTO lecturas (titulo) VALUES ('x'); DELETE FROM lecturas; --')`. La `'` cierra el texto, el `;` termina la sentencia, `DELETE FROM lecturas;` es una sentencia nueva y `--` convierte en comentario lo que sobra. Es la **inyección SQL**. Con `?`, el mismo texto se guarda tal cual, como un título más. *(En la actividad: [A23, paso 5](../UD2-pyside6-y-qt-designer/actividades/A23-sqlite-desde-python.md#paso-5--la-inyección-sql).)*

**14.** `self.lista` es un `QListWidget`, y `bd.obtener_lecturas()` devuelve una lista de tuplas `(id_lectura, titulo)`, con un `int` y un `str`. Si se quitara `self.lista.clear()`, al añadir una lectura se verían filas repetidas en la lista, y también quedarían lecturas repetidas en la base de datos.

```python
    def cargar_lecturas(self):
        # Vacía la lista y la vuelve a llenar con lo que hay guardado
        self.lista.clear()
        for id_lectura, titulo in bd.obtener_lecturas():
            # Cada fila es una tupla (id, titulo): el for la reparte en dos variables
            self.lista.addItem(f"{id_lectura}. {titulo}")
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sin `clear()`, las filas de antes **se repiten en la lista**, porque se vuelven a añadir debajo. La base de datos no cambia: `cargar_lecturas` solo lee. Cada lectura se guarda una vez, en `anadir_lectura`, con `bd.insertar_lectura`. *(En la actividad: [A23, paso 4](../UD2-pyside6-y-qt-designer/actividades/A23-sqlite-desde-python.md#paso-4--las-filas-en-una-lista).)*

**15.** `Valora` tiene tres `int`: `docente`, `materiales` y `clases`. Si, por un error del código, se llama a `guardar_valora(Valora(7, 3, 5))`, SQLite da un error (`sqlite3.IntegrityError`) y la fila no se guarda.

```python
def crear_bd():
    # Una fila por valoración, solo con las tres notas: es anónima.
    # CHECK: la base de datos no acepta una nota fuera de 1 a 5, aunque el código lo intente
    ejecutar_sql("""
        CREATE TABLE IF NOT EXISTS valora (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            docente    INTEGER NOT NULL CHECK (docente BETWEEN 1 AND 5),
            materiales INTEGER NOT NULL CHECK (materiales BETWEEN 1 AND 5),
            clases     INTEGER NOT NULL CHECK (clases BETWEEN 1 AND 5)
        )
    """)


def guardar_valora(valora):
    ejecutar_sql(
        "INSERT INTO valora (docente, materiales, clases) VALUES (?, ?, ?)",
        (valora.docente, valora.materiales, valora.clases),
    )
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `CHECK (docente BETWEEN 1 AND 5)` hace que la propia base de datos rechace la fila: da `sqlite3.IntegrityError: CHECK constraint failed: docente BETWEEN 1 AND 5`, y la tabla sigue vacía. Es una segunda barrera, por si el código tuviera un error, además del control que no deja elegir un 7. *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas).)*

**16.** `valoras` es una lista de `Valora` y `pesos` un `Pesos`. Sin ninguna valoración guardada, `resumir([], Pesos())` devuelve un `Resumen` cuyo `medias` es `{"docente": "0.0", "materiales": "0.0", "clases": "0.0"}`.

```python
def formatear(numero):
    """Un número con un decimal (3.8). Sin número, una raya."""
    return "–" if numero is None else f"{numero:.1f}"


def media(valoras, categoria):
    """La media de una categoría. None si no hay valoraciones."""
    if not valoras:
        return None
    return sum(v.nota(categoria) for v in valoras) / len(valoras)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con la lista vacía, `media` devuelve `None` (no divide entre 0), y `formatear(None)` da una raya: `medias` es `{"docente": "–", "materiales": "–", "clases": "–"}`, y la nota global también es «–». Así la pantalla vacía no enseña ceros que parecen notas (heurística 1). *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas).)*

**17.** `self.spins` es un `dict` de `str` (la categoría) a `QSpinBox`, de 0 a 5, con el 0 como «Sin nota», y `self.boton_guardar` un `QPushButton`. Con docente 4, materiales 3 y clases «Sin nota», el botón está activado, porque `all` mira si alguna de las notas pasa de 0.

```python
    def actualizar_guardar(self):
        """«Guardar» solo se activa cuando las tres categorías tienen nota."""
        completo = all(spin.value() > 0 for spin in self.spins.values())
        self.boton_guardar.setEnabled(completo)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `all` es verdadero solo si **todas** las condiciones lo son: con clases a 0, `completo` es `False` y el botón sigue desactivado. «Alguna» sería `any`. Como `actualizar_guardar` está conectado a `valueChanged` de cada nota, el botón se activa en cuanto la tercera tiene valor. *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas).)*

**18.** Para que, con una sola valoración, el resumen diga «1 valoración» en lugar de «1 valoraciones», el cambio va en `resumir`, en `modelo.py`, y `actualizar_resumen`, en `ventana.py`, no cambia: solo copia `resumen.total` (un `str`) en `self.etiqueta_total`, un `QLabel`.

```python
    def actualizar_resumen(self):
        # El modelo calcula con lo guardado; la ventana solo copia cada texto en su etiqueta
        resumen = resumir(almacen.leer_valoras(), self.pesos)
        self.etiqueta_total.setText(resumen.total)
        for categoria, etiqueta in self.etiquetas_media.items():
            etiqueta.setText(f"{NOMBRES[categoria]}: {resumen.medias[categoria]}")
        self.etiqueta_global.setText(f"Nota global: {resumen.nota_global}")
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Por capas, cada una sabe lo suyo: el texto del total lo decide el **modelo**, y la ventana solo lo copia. El cambio es un `elif len(valoras) == 1:` en `resumir`. Así, además, se puede probar sin abrir ninguna ventana. *(En la guía: [valora, semana 4, Hazlo tú](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas).)*

**19.** En el bloc de notas de A24, `self.botones` es un `QDialogButtonBox` de `DialogoPropiedades` (un `QDialog`), `dialogo` un `DialogoPropiedades` y `parent`, la ventana principal (`VentanaBloc`, una `QMainWindow`). Une cada línea con lo que consigue.

| | Línea | | Qué consigue |
|---|---|---|---|
| 1 | `self.botones.accepted.connect(self.validar)` | a | Abre el diálogo modal, espera a que se cierre y es verdadero si se ha aceptado |
| 2 | `self.botones.rejected.connect(self.reject)` | b | «Aceptar» no cierra directamente: antes se revisa el título, y sin título el diálogo sigue abierto |
| 3 | `if dialogo.exec():` | c | «Cancelar» (o `Esc`) cierra el diálogo como cancelado |
| 4 | `super().__init__(parent, Qt.WindowType.Window)`, en `VentanaEstadisticas` | d | Una ventana aparte, que no se dibuja dentro de la principal y se cierra al cerrar la principal |
| | | e | El diálogo se cierra como aceptado aunque el título esté vacío |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* Si `accepted` se conectara con `accept`, «Aceptar» cerraría sin revisar nada (la e); con `validar`, solo se llama a `accept()` si hay título. `exec()` abre el diálogo **modal**: el método se queda esperando en esa línea, y después `datos()` lee lo escrito. Con padre y la marca `Window`, la segunda ventana es aparte y se cierra con la principal. *(En la actividad: [A24, pasos 4 y 5](../UD2-pyside6-y-qt-designer/actividades/A24-menus-dialogos-y-ventanas.md#paso-4--un-diálogo-propio).)*

**20.** `self.texto` es un `QPlainTextEdit`. Con texto escrito, si se elige «Nuevo» y después se pulsa Intro sin leer la pregunta, el texto se borra.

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
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El último parámetro de `QMessageBox.question` es el botón **por defecto**: «No». Intro sin leer responde «No», `respuesta` no es `Yes` y el método termina con `return` sin borrar nada (`Esc` también responde «No»). Para una acción que destruye trabajo, el botón por defecto es el que no la hace (heurística 5). *(En la actividad: [A24, paso 3](../UD2-pyside6-y-qt-designer/actividades/A24-menus-dialogos-y-ventanas.md#paso-3--diálogos-estándar-confirmar-y-pedir-un-texto).)*

**21.** `self.estadisticas` es `None` o una `VentanaEstadisticas`. Como la ventana se guarda en `self.estadisticas`, sigue existiendo cuando termina `mostrar_estadisticas`, y `actualizar_estado` la pone al día cada vez que cambia el texto, mientras se sigue escribiendo en la principal.

```python
    def mostrar_estadisticas(self):
        # Se crea una sola vez y se guarda en self, para poder ponerla al día después
        if self.estadisticas is None:
            self.estadisticas = VentanaEstadisticas(self)
        self.estadisticas.actualizar(self.texto.toPlainText())
        # show() la enseña y vuelve enseguida: las dos ventanas se usan a la vez
        self.estadisticas.show()
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `show()` abre una ventana **no modal** y vuelve enseguida. Si se guardara en una variable del método, sin padre, Python la borraría al terminar el método y la ventana desaparecería. En `self` sigue existiendo, se crea una sola vez y `actualizar_estado` puede llamar a su `actualizar(texto)`. *(En la actividad: [A24, paso 5 y Hazlo tú](../UD2-pyside6-y-qt-designer/actividades/A24-menus-dialogos-y-ventanas.md#paso-5--una-segunda-ventana).)*

**22.** `self.pesos` es un `Pesos` y `dialogo` un `DialogoPesos` (un `QDialog`), cuyo `exec()` es verdadero solo si se acepta. Si en el diálogo se cambian los pesos y se pulsa «Cancelar», `self.pesos` no cambia y la barra de estado no dice nada.

```python
    def cambiar_pesos(self):
        dialogo = DialogoPesos(self.pesos, self)
        # exec() abre el diálogo y espera a que se cierre: True si se ha aceptado
        if not dialogo.exec():
            return                              # Cancelar: no cambia nada
        self.pesos = dialogo.pesos()
        self.actualizar_resumen()
        self.statusBar().showMessage("Pesos cambiados", 3000)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con «Cancelar», `exec()` devuelve un valor falso y el método termina en el `return`: no lee los pesos del diálogo, no recalcula el resumen y no escribe «Pesos cambiados». Cancelar sin consecuencias es la heurística 3, control y libertad. *(En la guía: [valora, semana 5](../proyectos/valora/guia.md#semana-5--la-ventana-principal-el-diálogo-de-pesos-y-el-estilo).)*

**23.** `pesos` es un `Pesos`, `self.aviso` un `QLabel` y `self.boton_aceptar` el `QPushButton` «Aceptar». Con 40, 30 y 20 en el diálogo, «Aceptar» se puede pulsar, y el aviso dice «Faltan 10 puntos para llegar a 100 %» para que se corrija después.

```python
    @property
    def validos(self):
        """Los pesos solo son válidos si suman exactamente 100."""
        return self.suma == 100

    # … (en DialogoPesos)

    def comprobar(self):
        # El modelo dice si son válidos y qué falta: el diálogo solo lo muestra
        pesos = self.pesos()
        self.aviso.setText(pesos.aviso)
        self.boton_aceptar.setEnabled(pesos.validos)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con 40, 30 y 20, la suma es 90: `validos` es `False` y «Aceptar» se **desactiva**; el aviso dice «Faltan 10 puntos para llegar a 100 %». No se puede aceptar unos pesos que no valen: el diálogo dice qué falta (heurística 9) y evita el error (heurística 5). `comprobar` está conectado a `valueChanged` de cada campo, así que todo cambia mientras se escribe. *(En la guía: [valora, semana 5](../proyectos/valora/guia.md#semana-5--la-ventana-principal-el-diálogo-de-pesos-y-el-estilo).)*

**24.** `self.boton_eliminar` es un `QPushButton` con `setObjectName("boton_eliminar")`. Con estas reglas en la hoja, cuando está desactivado sale gris (`#ebebeb`) con el borde discontinuo, porque la regla `:disabled` va después de `#boton_eliminar`.

```css
#boton_eliminar {
    background-color: #b3261e;
    border-color: #b3261e;
}
QPushButton:disabled {
    background-color: #ebebeb;
    color: #595959;
    border: 2px dashed #595959;
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Una regla con `#` **pesa más** que una con el nombre de la clase, aunque esta tenga un estado y vaya después: «Eliminar» desactivado sigue rojo (`#b3261e`) y no se distingue si se puede pulsar. El orden solo decide entre reglas que pesan lo mismo. Por eso la regla se escribe `QPushButton:disabled, #boton_eliminar:disabled`. *(En la actividad: [A25, Hazlo tú](../UD2-pyside6-y-qt-designer/actividades/A25-hojas-de-estilo.md#hazlo-tú).)*

**25.** Según estas dos líneas de `contraste.py`, `#767676` vale para el borde de los recuadros sobre el fondo de la ventana (`#f5f5f5`), pero no valdría para un texto sobre ese mismo fondo.

```text
#767676 sobre #ffffff: 4.54:1 -> AA para texto
#767676 sobre #f5f5f5: 4.17:1 -> solo bordes y controles (3:1)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Las WCAG, nivel AA, piden al menos **4,5:1** para el texto normal y **3:1** para los bordes y las marcas que hacen falta para usar un control. 4,17:1 llega a 3:1 pero no a 4,5:1. Sobre el blanco del campo, 4,54:1, valdría para las dos cosas. *(En la actividad: [A25, paso 3](../UD2-pyside6-y-qt-designer/actividades/A25-hojas-de-estilo.md#paso-3--el-contraste).)*
