# DI · Modelo de examen del F · soluciones

El enunciado: [modelo de examen del F](modelo-F.md).

- El examen final tiene dos pruebas, las dos en clase y de la mitad de la nota cada una: la **prueba práctica**, en el ordenador, y la **prueba en papel**. La nota del F es la media de las dos.
- En el examen real, la prueba práctica no tiene solución previa: amplía o cambia [valora](../proyectos/valora/guia.md), tal como queda en la semana 12, con algo nuevo. Este modelo de examen le añade una exportación a CSV.

## Prueba práctica · solución

La exportación lee lo guardado y lo escribe en un archivo: va en el almacén, `almacen.py`, la capa que sabe dónde y cómo se guardan los datos. La ventana solo la pide y dice cómo ha ido, y la opción del menú es diseño: va en `ventana.ui`.

En Qt Designer, en el **Action Editor**, la acción nueva, que se arrastra al menú «Valoración», detrás de «Pesos…»:

| Acción | `text` | `shortcut` | Otras |
|---|---|---|---|
| `actionExportar` | &Exportar a CSV | Ctrl+E | `enabled`: desmarcado |

Se guarda (`Ctrl + S`) y se regenera `ui_ventana.py` con `.venv\Scripts\pyside6-uic ventana.ui -o ui_ventana.py`. En `ventana.ui` quedan, dentro de `menuValora`:

```xml
    <addaction name="actionGuardar"/>
    <addaction name="actionPesos"/>
    <addaction name="actionExportar"/>
    <addaction name="separator"/>
    <addaction name="actionSalir"/>
```

y la acción:

```xml
  <action name="actionExportar">
   <property name="enabled">
    <bool>false</bool>
   </property>
   <property name="text">
    <string>&amp;Exportar a CSV</string>
   </property>
   <property name="shortcut">
    <string>Ctrl+E</string>
   </property>
  </action>
```

En `almacen.py`, debajo de `RUTA_BD`, la ruta del archivo:

```python
# El archivo CSV de la exportación, también junto a este archivo
RUTA_CSV = Path(__file__).with_name("valoraciones.csv")
```

y, al final, la función (`CATEGORIAS`, que es nuevo en este archivo, lo importa `Ctrl + .`):

```python
def exportar_csv(valoras):
    """Escribe las valoraciones en RUTA_CSV: una cabecera y una fila por valoración, separadas por ;."""
    # "w": el archivo se escribe de nuevo entero en cada exportación
    with open(RUTA_CSV, "w", encoding="utf-8") as archivo:
        archivo.write(";".join(["numero", *CATEGORIAS]) + "\n")
        for numero, valora in enumerate(valoras, start=1):
            notas = [str(valora.nota(categoria)) for categoria in CATEGORIAS]
            archivo.write(";".join([str(numero), *notas]) + "\n")
```

En `ventana.py`, al final de `conectar_senales`, la conexión:

```python
        self.ui.actionExportar.triggered.connect(self.exportar)
```

al final de `actualizar_resumen`, la línea que activa la opción, y, detrás, el método nuevo:

```python
        # Sin valoraciones no hay nada que exportar: la opción, desactivada
        self.ui.actionExportar.setEnabled(len(valoras) > 0)

    def exportar(self):
        valoras = almacen.leer_valoras()
        almacen.exportar_csv(valoras)
        self.ui.statusbar.showMessage(f"Valoraciones exportadas a valoraciones.csv ({len(valoras)})", 3000)
```

**Por qué salen esas comprobaciones:**

- **1:** la acción empieza desactivada en `ventana.ui`, y `actualizar_resumen`, que se llama al abrir, la deja así porque no hay valoraciones. Una acción desactivada no responde a su atajo: `Ctrl + E` no hace nada. Es prevención de errores (heurística 5): no se puede exportar un archivo sin filas. «Gestos de la mano» queda después de la línea de separación porque `VentanaConGestos` la inserta antes de «Salir».
- **2:** `guardar` llama a `actualizar_resumen`, que activa la opción en cuanto hay una valoración. El mensaje dice cuántas se han exportado, y se ve que la orden ha llegado (heurística 1).
- **3:** `";".join` junta los textos con `;`, y por eso los números se pasan antes a texto con `str`; cada fila termina en `"\n"`, y va en su línea. `enumerate(valoras, start=1)` da el número de cada valoración, como la columna «Nº» de la tabla.
- **4:** el proxy ordena solo lo que se ve: la tabla pone primero la valoración 2, la de docente 2, pero `leer_valoras` devuelve lo guardado en el orden de `id` (`ORDER BY id`), y el archivo sale en ese orden. Con `"w"`, el archivo se escribe de nuevo entero: no se añaden las filas detrás de las de antes, como haría `"a"`.
- **5:** la opción nueva solo se añade, y no cambia nada de lo que comprueban las pruebas: el menú, el resumen, la tabla, los ajustes y los gestos siguen igual.

## Prueba en papel · soluciones

- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

---

**1.** Así se describe el diseño de valora en Penpot, en la semana 2. Une cada pieza del diseño con lo que decide o enseña.

```text
«Principal · vacía»: el menú, la barra de herramientas, «Nueva valoración» con las tres categorías y el botón,
«Resumen» con «Aún no hay valoraciones», la tabla vacía y la barra de estado;
«Principal · con datos»: lo mismo con dos valoraciones guardadas;
«Pesos»: el diálogo con los tres pesos, el aviso de cuánto falta o sobra, «Aceptar» y «Cancelar».
```

| | Pieza | | Qué decide o enseña |
|---|---|---|---|
| 1 | El wireframe | a | Cómo se ve: los colores de la paleta, la tipografía y los iconos |
| 2 | El mockup | b | La prueba de la aplicación con dos personas que no la conocen |
| 3 | El prototipo | c | Lo que se ve antes de que haya ningún dato: «Aún no hay valoraciones» y el botón de guardar desactivado |
| 4 | El tablero «Principal · vacía» | d | Qué hay en cada pantalla y dónde, en gris |
| | | e | Las pantallas enlazadas, para probar la navegación en el View mode |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* El **wireframe** decide la estructura, sin color; el **mockup**, el aspecto; el **prototipo** enlaza las pantallas («Pesos» abre el diálogo, «Aceptar» y «Cancelar» vuelven). Una pantalla también se diseña **vacía**. La prueba con usuarios es de la semana 6. *(En la guía: [valora, semana 2](../proyectos/valora/guia.md#semana-2--el-diseño-wireframe-mockup-y-prototipo); en la actividad: [A13](../UD1-diseno-usabilidad-y-accesibilidad/actividades/A13-del-wireframe-al-mockup.md).)*

**2.** En esta tabla de A11, el segundo problema, «Un botón con solo un icono», debería tener gravedad 4, igual que el primero, porque los dos obligan a probar qué pasa.

```markdown
| Problema | Heurística | Gravedad |
|---|---|---|
| 1. Se pierde lo escrito al cerrar | 5. Prevención de errores (y 3. Control y libertad: no hay vuelta atrás) | 4: pasa a cualquiera, impide recuperar el trabajo y no tiene arreglo |
| 2. Un botón con solo un icono | 6. Reconocer mejor que recordar y 10. Ayuda y documentación | 2: molesta y obliga a probar, pero no impide nada y se aprende |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La gravedad sale de la frecuencia, el impacto y la persistencia. El primero es grave por el **impacto**: se pierde el trabajo. El segundo es leve: molesta, pero no impide nada y se supera en cuanto se descubre qué hace el botón. *(En la actividad: [A11, Hazlo tú](../UD1-diseno-usabilidad-y-accesibilidad/actividades/A11-heuristicas-de-nielsen.md#hazlo-tú).)*

**3.** Con esta introducción del guion, si durante la prueba la persona pregunta «¿y ahora qué pulso?», quien facilita le indica el botón, para que pueda terminar la tarea y la prueba siga.

```text
INTRODUCCIÓN (se lee en voz alta)
Gracias por participar. Esto es una prueba de una aplicación para valorar un módulo:
se prueba la aplicación, no a ti. Di en voz alta lo que piensas y lo que buscas.
No vas a recibir ayuda. Puedes dejarlo cuando quieras.
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En una prueba con usuarios, quien facilita observa y apunta, **sin ayudar**: la pregunta es un dato de la prueba. Se responde solo «¿Qué harías tú?»; si se acaba explicando cómo se hace, la tarea se apunta como no conseguida. *(En la actividad: [A14, Si algo falla](../UD1-diseno-usabilidad-y-accesibilidad/actividades/A14-prueba-con-usuarios.md#si-algo-falla); en la guía: [valora, semana 6](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras).)*

**4.** Son cuatro criterios de WCAG 2.2 de la auditoría de A12. Une cada criterio con lo que pide.

```markdown
| Criterio de WCAG 2.2 | Nivel | Se comprueba en |
|---|---|---|
| 1.4.3 Contraste mínimo | AA | Paso 2 |
| 2.1.1 Teclado | A | Paso 3 |
| 2.4.7 Foco visible | AA | Paso 3 |
| 4.1.2 Nombre, función, valor | A | Paso 4 |
```

| | Criterio | | Qué pide |
|---|---|---|---|
| 1 | 1.4.3 Contraste mínimo (AA) | a | Siempre se ve qué control tiene el foco |
| 2 | 2.1.1 Teclado (A) | b | Todo lo que se pulsa mide al menos 24 × 24 píxeles |
| 3 | 2.4.7 Foco visible (AA) | c | Cada control da al lector de pantalla su nombre y qué es |
| 4 | 4.1.2 Nombre, función, valor (A) | d | Texto normal con al menos 4,5:1 con su fondo; texto grande, 3:1 |
| | | e | Todo se puede hacer con el teclado |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* En valora se comprueban así: la hoja de estilo con `contraste.py` (1.4.3), valorar y cambiar los pesos sin ratón (2.1.1), el marco de `SelectorNota` y el borde de `:focus` (2.4.7) y `setAccessibleName` en cada nota (4.1.2). El tamaño de 24 × 24 es el criterio 2.5.8, que no está a la izquierda. *(En la actividad: [A12, paso 1](../UD1-diseno-usabilidad-y-accesibilidad/actividades/A12-auditoria-de-accesibilidad.md#paso-1--los-criterios-y-a-quién-protegen).)*

**5.** En la paleta de valora, el aviso del diálogo de pesos, `#b3261e` sobre `#f5f5f5`, da 6,00:1: vale para texto normal.

```css
#aviso {
    color: #b3261e;
}
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* 6,00:1 pasa de los 4,5:1 que piden las WCAG para el texto normal. Además, el aviso no se distingue solo por el color: dice con palabras cuánto falta o sobra (criterio 1.4.1, uso del color). *(En la guía: [valora, semana 2, Hazlo tú](../proyectos/valora/guia.md#semana-2--el-diseño-wireframe-mockup-y-prototipo).)*

**6.** Cada línea es de un archivo de valora (semana 9). `RUTA_BD` es un `Path`, `valoras` una lista de `Valora`, `pesos` un `Pesos`, `c` un `str` y `resumen` un `Resumen`. Une cada línea con el archivo en el que está.

| | Línea | | Archivo |
|---|---|---|---|
| 1 | `RUTA_BD = Path(__file__).with_name("valora.db")` | a | `modelo.py`: los cálculos, sin Qt ni SQL |
| 2 | `return sum(media(valoras, c) * pesos.peso(c) for c in CATEGORIAS) / 100` | b | `ventana.py`: copia en cada etiqueta un texto ya calculado |
| 3 | `self.ui.lblGlobal.setText(f"Nota global: {resumen.nota_global}")` | c | `selector_nota.py`: el componente de las estrellas |
| 4 | `border: 2px dashed #595959;` | d | `estilos.py`: el aspecto, en QSS |
| | | e | `almacen.py`: dónde y cómo se guarda, con SQL |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* valora está por capas: la ventana importa el modelo y el almacén, el almacén importa el modelo, y el modelo no importa a nadie. La ruta de la base de datos es del almacén; la media ponderada, del modelo; la ventana solo copia textos; y el borde discontinuo del botón desactivado es de la hoja de estilo. *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas) y [semana 5](../proyectos/valora/guia.md#semana-5--la-ventana-principal-el-diálogo-de-pesos-y-el-estilo).)*

**7.** Con esta tabla, después de guardar «x» y borrarla con `DELETE FROM lecturas`, el siguiente título que se guarda con `?` no recibe el `id` que tenía «x».

```python
def crear_bd():
    # Solo la crea la primera vez: si la tabla ya existe, no hace nada
    ejecutar_sql("""
        CREATE TABLE IF NOT EXISTS lecturas (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL
        )
    """)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `AUTOINCREMENT` hace que SQLite ponga el `id` de cada fila sin repetir nunca uno ya usado, aunque la fila se haya borrado: guarda el último en `sqlite_sequence`. Por eso, en A23, el título guardado con `?` después de la inyección no tiene el número 1. *(En la actividad: [A23, pasos 1 y 5](../UD2-pyside6-y-qt-designer/actividades/A23-sqlite-desde-python.md#paso-5--la-inyección-sql).)*

**8.** `titulo` es un `str` y `self.campo_titulo` un `QLineEdit`. Con la línea `conexion.commit()` comentada en `ejecutar_sql`, al añadir «Sin commit» la lectura aparece en la lista, y solo desaparece al cerrar y volver a abrir la aplicación.

```python
    def anadir_lectura(self):
        titulo = self.campo_titulo.text().strip()
        if titulo:
            bd.insertar_lectura(titulo)
            # Se recarga: la lista enseña siempre lo que de verdad está guardado
            self.cargar_lecturas()
            self.campo_titulo.clear()
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* «Sin commit» **no aparece** en la lista: sin `commit()`, el `INSERT` se descarta al cerrar la conexión, y `cargar_lecturas` abre otra y lee lo que de verdad hay guardado. Si la lista se llenara con lo escrito en el campo, en lugar de recargarla, parecería guardada y el fallo solo se notaría al volver a abrir. *(En la actividad: [A23, Hazlo tú](../UD2-pyside6-y-qt-designer/actividades/A23-sqlite-desde-python.md#hazlo-tú).)*

**9.** `v` es una `Valora(4, 3, 5)`. `v.docente = 5` cambia la nota de docente de esa valoración.

```python
@dataclass(frozen=True)
class Valora:
    docente: int
    materiales: int
    clases: int

    def nota(self, categoria):
        """La nota de una categoría: valora.nota("docente")."""
        return getattr(self, categoria)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `frozen=True` hace que una valoración no cambie después de crearla: `v.docente = 5` da `dataclasses.FrozenInstanceError: cannot assign to field 'docente'`. La `dataclass` trae hechos el `__init__` y el `==`, que compara los tres datos. *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas).)*

**10.** `self.ui.actionGuardar` es la `QAction` «Guardar valoración», con el atajo `Ctrl+S`, y `self.selectores` un `dict` de `str` a `SelectorNota`. Mientras falte alguna nota, `Ctrl + S` no guarda nada, aunque el menú esté cerrado.

```python
    def actualizar_guardar(self):
        """«Guardar» solo se activa cuando las tres categorías tienen nota."""
        completo = all(selector.nota > 0 for selector in self.selectores.values())
        self.ui.btnGuardar.setEnabled(completo)
        self.ui.actionGuardar.setEnabled(completo)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una acción desactivada lo está en todos sus sitios, el menú y la barra, y **tampoco responde a su atajo**. El atajo funciona con el menú cerrado, pero solo si la acción está activada. Por eso el botón y la acción se activan juntos, y no puede pasar que uno deje guardar y el otro no. *(En la guía: [valora, semana 5](../proyectos/valora/guia.md#semana-5--la-ventana-principal-el-diálogo-de-pesos-y-el-estilo) y [semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas).)*

**11.** `resumen` es un `Resumen` y `self.etiqueta_pesos` un `QLabel`. Al aceptar 60, 20 y 20 % en el diálogo de pesos, la etiqueta sigue diciendo «Pesos: Docente 40 % · Materiales 30 % · Clases 30 %» hasta que se cierra y se vuelve a abrir valora.

```python
    texto_pesos = " · ".join(f"{NOMBRES[c]} {pesos.peso(c)} %" for c in CATEGORIAS)
    return Resumen(total, medias, formatear(nota_global(valoras, pesos)), texto_pesos)

# … (en ventana.py, al final de actualizar_resumen)

        self.etiqueta_pesos.setText(f"Pesos: {resumen.pesos}")
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Al aceptar, `cambiar_pesos` guarda los pesos nuevos en `self.pesos` y llama a `actualizar_resumen`, y `resumir` vuelve a formar el texto con ellos: la línea dice enseguida «Pesos: Docente 60 % · Materiales 20 % · Clases 20 %». Es la mejora M3, la visibilidad del estado del sistema. *(En la guía: [valora, semana 6](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras).)*

**12.** `self.proxy` es el `QSortFilterProxyModel` del inventario. Con `raton`, sin tilde, en el campo de búsqueda, no queda ninguna fila: el filtro no distingue mayúsculas, pero compara letra a letra, y `o` no es `ó`.

```python
        # Sin distinguir mayúsculas («cable» encuentra «Cable») y en todas las columnas (-1)
        self.proxy.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.proxy.setFilterKeyColumn(-1)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `setFilterFixedString` deja pasar las filas que contienen el texto tal cual; `CaseInsensitive` solo iguala mayúsculas y minúsculas («PERIF» encuentra «Periféricos»), no las tildes. «Ratón» no contiene «raton». *(En la actividad: [A27, paso 3](../UD2-pyside6-y-qt-designer/actividades/A27-model-view.md#paso-3--buscar).)*

**13.** `self.ui.actionPesos` es la `QAction` «Pesos…». Para que la barra de estado diga «Cambia cuánto cuenta cada categoría en la nota global» mientras «Pesos…» está señalado en el menú, hay que conectar en `ventana.py` una señal de `actionPesos` con `showMessage`.

```python
        self.ui.actionPesos.triggered.connect(self.cambiar_pesos)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Basta la propiedad **`statusTip`** de la acción, en el Property Editor de Designer: es el texto que una acción enseña en la barra de estado de su `QMainWindow` mientras está señalada en el menú. Se guarda, se regenera `ui_ventana.py` y no hace falta ningún código. `triggered` es la señal de cuando se elige, no de cuando se señala. *(En la guía: [valora, semana 8, Hazlo tú](../proyectos/valora/guia.md#semana-8--la-ventana-en-qt-designer).)*

**14.** `nombre` es un `str` y `aceptado` un `bool`. Con «Ana» escrito en el diálogo y *Cancel*, el texto termina igualmente en `-- Ana`, porque `nombre` ya tiene lo escrito.

```python
    def insertar_firma(self):
        # getText devuelve dos valores: lo escrito y si se pulsó Aceptar
        nombre, aceptado = QInputDialog.getText(self, "Insertar firma", "Nombre:")
        if aceptado and nombre.strip():
            self.texto.appendPlainText(f"-- {nombre.strip()}")
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `getText` devuelve dos valores, y con *Cancel* `aceptado` es `False`: la condición no se cumple y no se añade nada. Tampoco con «Aceptar» y el nombre vacío o de solo espacios. El diálogo es modal: el método espera en esa línea hasta que se responde. *(En la actividad: [A24, paso 3](../UD2-pyside6-y-qt-designer/actividades/A24-menus-dialogos-y-ventanas.md#paso-3--diálogos-estándar-confirmar-y-pedir-un-texto).)*

**15.** En la ventana de valora (semana 9), `selector` es un `SelectorNota` y `nombre` un `str`. Une cada uso del componente con lo que es en su API.

| | Uso | | Qué es |
|---|---|---|---|
| 1 | `selector.notaCambiada.connect(self.actualizar_guardar)` | a | Un método: vuelve a «sin nota» (0) |
| 2 | `selector.nota`, en `actualizar_guardar` | b | Las cinco estrellas de dentro, que la ventana recorre para leer la nota |
| 3 | `selector.limpiar()` | c | El nombre que dice el lector de pantalla; lo pone quien usa el componente |
| 4 | `selector.setAccessibleName(f"Nota de {nombre.lower()}")` | d | Una señal: avisa con la nota nueva cada vez que cambia |
| | | e | Una propiedad: la nota, de 0 a 5, que se lee como un atributo |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Un componente reutilizable se usa por su **interfaz**: una propiedad, una señal y un método; quien lo usa no mira dentro. La ventana nunca toca las estrellas: solo las pruebas las buscan, con `findChildren`. El nombre accesible lo pone quien usa el componente, porque solo él sabe qué nota es; la descripción («4 de 5») la pone el propio componente. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas); en la actividad: [A31](../UD3-componentes-reutilizables/actividades/A31-un-componente-propio.md).)*

**16.** En `SelectorNota`, `self._nota` es un `int` de 0 a 5. Con esta línea, el lector de pantalla recibe el valor («4 de 5» o «Sin nota») del propio componente, y el nombre («Nota de docente») lo pone la ventana que lo usa.

```python
        # Lo que dice el lector de pantalla, además del nombre, que lo pone la ventana
        self.setAccessibleDescription(f"{self._nota} de 5" if self._nota else "Sin nota")
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La **descripción** es el estado del componente, y la pone él en `_dibujar`, cada vez que cambia la nota. El **nombre** depende de para qué se usa, y lo pone la ventana (en Designer, con `accessibleName`). El Interruptor de A31 hace lo mismo: «Avisos», de la ventana, y «Apagado» o «Encendido», del componente. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas).)*

**17.** `valor` es un `int` de 1 a 5 y `estrella` un `QToolButton`. Sin `valor=valor` en la `lambda`, cada estrella seguiría dando su propio número, porque cada `lambda` se crea en una vuelta distinta del `for`.

```python
        for valor in range(1, 6):
            estrella = QToolButton()
            # …
            # valor=valor: cada estrella recuerda su propio número
            estrella.clicked.connect(lambda _=False, valor=valor: self._set_nota(valor))
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sin `valor=valor`, la `lambda` no guarda el número de su vuelta: lee `valor` cuando se pulsa, y entonces el `for` ya ha terminado y vale 5. Las cinco estrellas darían un 5. `valor=valor` copia el número de cada vuelta en un parámetro con valor por defecto. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas).)*

**18.** `tmp_path` es un `Path` a una carpeta temporal y `monkeypatch`, la *fixture* de pytest que cambia algo solo durante una prueba. Con este *fixture*, las pruebas de integración no tocan `valora.db` ni los ajustes de verdad.

```python
@pytest.fixture
def ventana(qtbot, tmp_path, monkeypatch):
    # Una base de datos y unos ajustes nuevos, en una carpeta temporal: los de verdad no se tocan
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    monkeypatch.setattr("ventana.abrir_ajustes",
                        lambda: QSettings(str(tmp_path / "ajustes.ini"), QSettings.Format.IniFormat))
    almacen.crear_bd()
    v = VentanaConGestos()
    qtbot.addWidget(v)
    return v
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada prueba usa una base de datos y unos ajustes nuevos en una carpeta temporal: empieza siempre igual y no depende de lo que haya guardado. Por eso `abrir_ajustes` es una función aparte desde la semana 10: así se puede cambiar por un archivo `.ini`. *(En la guía: [valora, semana 12](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos).)*

**19.** En la ventana de A42, `UMBRAL` es 0.6, `gesto` un `str` y `confianza` un `float` de 0 a 1. Con la palma abierta reconocida con una confianza de 0.55, la luz se enciende igualmente, porque `Open_Palm` es el gesto más probable.

```python
    def procesar(self, imagen):
        """Muestra la imagen, dice qué gesto ve el modelo y, si está seguro, lo aplica."""
        self.mostrar(imagen)
        gesto, confianza = reconocedor.reconocer(self.reconocedor, imagen)
        self.gesto.setText(f"Gesto: {gesto} ({confianza:.2f})")
        if confianza >= self.UMBRAL:
            self.aplicar_gesto(gesto)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El gesto más probable solo se aplica si su confianza llega al umbral: 0.55 < 0.6, y `aplicar_gesto` no se llama. La etiqueta sí dice «Gesto: Open_Palm (0.55)». Con un umbral muy alto casi nada llega; con uno muy bajo, las posiciones intermedias de la mano se toman por otros gestos. *(En la actividad: [A42, paso 4](../UD4-interfaces-naturales/actividades/A42-gestos-de-la-mano.md#paso-4--el-umbral-y-la-acción).)*

**20.** El detector de valora lee la cámara con un `QTimer` cada 66 ms, y no con un `while`: entre una lectura y otra, Qt sigue atendiendo los clics y las teclas de la ventana.

```python
        # Un QTimer, no un bucle: entre una lectura y otra, Qt sigue atendiendo la ventana
        self._temporizador = QTimer(self)
        self._temporizador.timeout.connect(self._leer_fotograma)

    # … (en iniciar)

        self._temporizador.start(66)       # unos 15 fotogramas por segundo
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un `while` no devolvería nunca el control al bucle de eventos, y la ventana se quedaría congelada. Con el `QTimer`, `_leer_fotograma` se ejecuta cada 66 ms y, entre medias, Qt atiende la ventana. El detector solo emite `gestoDetectado`; qué hace cada gesto lo decide la ventana. *(En la guía: [valora, semana 11](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano).)*

**21.** Las líneas de la izquierda son de `DetectorGestos`, en `gestos.py` de valora. `self._temporizador` es un `QTimer` y `self._captura` un `cv2.VideoCapture`. Une cada línea con lo que significa.

| | Línea | | Qué significa |
|---|---|---|---|
| 1 | `UMBRAL = 0.6` | a | Los fotogramas seguidos con el mismo gesto para darlo por bueno |
| 2 | `CONFIRMAR = 5` | b | Cierra la ventana de valora al apagar la cámara |
| 3 | `self._temporizador.start(66)` | c | Suelta la cámara, que no es de Qt, para que otros programas puedan usarla |
| 4 | `self._captura.release()` | d | La confianza mínima, de 0 a 1, para aceptar lo que ve el modelo |
| | | e | Unos 15 fotogramas por segundo |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Un gesto cuenta si su confianza pasa del umbral durante varios fotogramas seguidos, y solo cuando cambia. 1000 / 66 son unos 15 fotogramas por segundo. `detener()` suelta la cámara al desmarcar la opción y al cerrar la ventana, pero no cierra nada más. *(En la guía: [valora, semana 11](../proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano).)*

**22.** Con este `Contador` de dos umbrales, los ángulos 170, 95, 89, 91, 88, 92 y 170 no cuentan ninguna repetición, y los ángulos 170, 60, 45, 165, 50 y 170 cuentan 2.

```python
    DOBLADO = 70            # grados: por debajo, pasa a doblado
    ESTIRADO = 110          # grados: por encima, pasa a estirado; entre los dos, no cambia

    def __init__(self):
        self.repeticiones = 0
        self.doblado = False

    def actualizar(self, grados):
        if grados < self.DOBLADO:
            self.doblado = True
        elif grados > self.ESTIRADO and self.doblado:
            self.doblado = False
            self.repeticiones += 1          # cambio de estado: de doblado a estirado
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En la primera lista ninguno baja de 70: el brazo nunca llega a estar doblado. En la segunda, 60 y 50 lo doblan, y 165 y 170 lo estiran: dos repeticiones. Entre los dos umbrales el estado no cambia (**histéresis**), y el baile del ángulo cerca de 90 ya no cuenta. Con un solo umbral, la primera lista contaba 2. *(En la actividad: [A44, Más práctica](../UD4-interfaces-naturales/actividades/A44-el-cuerpo.md#más-práctica).)*

**23.** `datos` son los bytes de un trozo de audio y `self.cola` una `queue.Queue`. `recibir_audio` lo llama sounddevice desde su propio hilo; por eso solo deja el audio en la cola, y `escuchar`, que se ejecuta en el hilo de la ventana con un `QTimer`, es quien lo procesa.

```python
    def recibir_audio(self, datos, muestras, instante, estado):
        # sounddevice llama a este método desde su propio hilo, no desde el de la ventana:
        # por eso no toca ningún control, solo deja el trozo de audio en la cola
        self.cola.put(bytes(datos))

    def escuchar(self):
        while not self.cola.empty():
            self.procesar_audio(self.cola.get())
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Los controles de Qt solo se tocan desde el hilo de la ventana. El micrófono entrega el audio en otro hilo: `recibir_audio` lo deja en la cola, y `escuchar`, llamado por el `QTimer` cada 100 ms, lo saca y se lo da al reconocedor, que ya puede cambiar el color. *(En la actividad: [A43, paso 5](../UD4-interfaces-naturales/actividades/A43-la-voz.md#paso-5--el-micrófono).)*

**24.** En OpenCV, `(255, 0, 0)` es rojo, igual que `#ff0000` en una hoja de estilo.

```python
VERDE = (0, 200, 0)         # en OpenCV, los colores van en orden azul, verde y rojo
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* OpenCV ordena los colores en **BGR**, azul, verde y rojo: `(255, 0, 0)` es azul, y el rojo es `(0, 0, 255)`. Por eso, para enseñar una imagen de OpenCV en Qt, se pasa antes a RGB con `cv2.cvtColor`. *(En la actividad: [A45, paso 3](../UD4-interfaces-naturales/actividades/A45-realidad-aumentada.md#paso-3--detectar-y-dibujar-en-una-imagen).)*

**25.** `otra` es una `VentanaConGestos` nueva, con la misma base de datos temporal. Con una sola valoración, 5, 4 y 3, y los pesos 40, 30 y 30, la prueba pasa: la nota global es 4.1.

```python
def test_lo_guardado_sigue_al_volver_a_abrir(ventana, qtbot):
    valorar(qtbot, ventana, 5, 4, 3)
    ventana.close()
    otra = VentanaConGestos()                                    # la misma base de datos temporal
    qtbot.addWidget(otra)
    assert otra.ui.lblTotal.text() == "1 valoración"
    assert otra.ui.lblGlobal.text() == "Nota global: 4.1"       # (5 · 40 + 4 · 30 + 3 · 30) / 100
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* (5 · 40 + 4 · 30 + 3 · 30) / 100 = (200 + 120 + 90) / 100 = 4.1. La prueba junta la ventana, el almacén y el modelo: lo guardado con el teclado y un clic llega a la base de datos, y la ventana nueva lo lee al abrirse. Es una prueba de integración, y sirve de regresión. *(En la guía: [valora, semana 12](../proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos).)*
