# DI · Repaso · simulacro del P1

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares ni del resto del examen. Conviene contestar aunque haya dudas: compensa en cuanto se acierta más de una de cada tres veces.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.
- Para practicar más, el [banco de preguntas](banco-preguntas.md), con sus [soluciones](banco-preguntas-solucion.md).

---

**1.** Cinco personas hacen una prueba de usabilidad con el ratón, y todas terminan sus tareas rápido y sin dudar. Eso demuestra que la aplicación también es accesible.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La prueba mide la **usabilidad** para esas personas y con esa forma de usarla. La **accesibilidad** es que la pueda usar cualquiera, también quien solo usa el teclado o un lector de pantalla, y eso se comprueba aparte: solo con el teclado, con un lector de pantalla y revisando el contraste. *(En los apuntes: [UD1, apartado 1](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#1-usabilidad-accesibilidad-y-experiencia-de-usuario).)*

**2.** Une cada situación con el estándar o el nivel que corresponde.

| | Situación | | Estándar o nivel |
|---|---|---|---|
| 1 | La web de un ayuntamiento español tiene que ser accesible por ley | a | Nivel AAA de las WCAG (*Web Content Accessibility Guidelines*) |
| 2 | Se mide si la gente consigue dar de alta un registro, cuánto le cuesta y si se frustra | b | WCAG |
| 3 | El texto normal de los botones tiene que llegar al menos a un contraste de 4,5:1 | c | ISO 9241 |
| 4 | Se revisa la interfaz con cuatro principios: perceptible, operable, comprensible y robusto | d | EN 301 549 (EN, norma europea) |
| | | e | Nivel AA de las WCAG |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* La **EN 301 549** es la norma europea con la que se exigen las WCAG, que en España se exigen al sector público por el Real Decreto 1112/2018. La **ISO 9241** define la usabilidad como eficacia, eficiencia y satisfacción. El 4,5:1 es el del **AA**, el nivel que se suele exigir; el AAA pide más. *(En los apuntes: [UD1, apartado 4](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#4-estándares).)*

**3.** Un texto con poco contraste solo es un problema para las personas con baja visión.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* También lo sufre cualquiera que mire la pantalla con **mucha luz**, por ejemplo al sol. Por eso el contraste mínimo (4,5:1 para el texto normal, en el nivel AA) se pide para todos los textos. *(En los apuntes: [UD1, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).)*

**4.** Un botón «Eliminar» se ve rojo cuando está activado y rojo claro cuando está desactivado, y nada más cambia. Quien no distingue bien los colores puede no saber si se puede pulsar.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Depende **solo del color**: si solo cambia el tono, quien no distingue bien los colores no ve la diferencia. Conviene que cambie algo más, como el color del texto o el borde. *(En los apuntes: [UD1, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).)*

**5.** Este código está bien: cada etiqueta tiene su propio atajo de teclado.

```python
formulario.addRow("&Título:", self.txtTitulo)
formulario.addRow("&Prioridad:", self.cmbPrioridad)
formulario.addRow("&Estado:", self.cmbEstado)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La `&` crea el atajo con la letra que va detrás: Alt+T, Alt+P y Alt+E son tres letras distintas, y cada una lleva a su campo, que es su *buddy*. Solo habría un problema si dos etiquetas usaran la misma letra, como `&Título` y `&Tipo`. *(En los apuntes: [UD2, apartado 14](../UD2-pyside6-y-qt-designer/apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).)*

**6.** Une cada mejora con a quién ayuda.

| | Mejora | | A quién ayuda |
|---|---|---|---|
| 1 | Nombre accesible (`setAccessibleName`) | a | A quien quiere llegar a un campo con Alt y una letra |
| 2 | Un marco en el control que tiene el foco | b | A quien usa el teclado, que así sabe dónde está |
| 3 | *Tooltip* con el nombre y el atajo | c | A quien no distingue bien los colores, que así puede leer el texto sobre el fondo |
| 4 | `&` en la etiqueta, con el campo como *buddy* | d | A quien usa un lector de pantalla, que así puede decir qué hace el control |
| | | e | A quien usa el ratón y no reconoce un botón que solo tiene un icono |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **a**

*(En los apuntes: [UD1, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).)*

**7.** En un menú, asignar Ctrl+N a la orden que elimina el registro seleccionado respeta la heurística de coherencia y estándares.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En cualquier programa, Ctrl+N es **Nuevo** (y Supr, eliminar): quien lo pulse esperando crear un registro, lo borra. Los atajos tienen que ser los **habituales**. *(En los apuntes: [UD1, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)*

**8.** Desactivar «Guardar» hasta que estén rellenos todos los campos obligatorios es un ejemplo de la heurística de prevención de errores.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* No se puede guardar un registro incompleto: es mejor **evitar el error** que avisar después. *(En los apuntes: [UD1, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)*

**9.** Une cada heurística de Nielsen con un ejemplo.

| | Heurística | | Ejemplo |
|---|---|---|---|
| 1 | Visibilidad del estado del sistema | a | Al añadir un registro, la barra de estado lo confirma |
| 2 | Control y libertad | b | Todos los diálogos tienen un botón «Cancelar» |
| 3 | Prevención de errores | c | «Eliminar» está desactivado si no hay ninguna fila seleccionada |
| 4 | Flexibilidad y eficiencia de uso | d | Los mensajes de error usan las palabras de quien usa la aplicación, no las del programa |
| | | e | Intro en el campo de texto hace lo mismo que el botón «Añadir», sin ir a él |

1 → **a** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **e**

*(En los apuntes: [UD1, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)*

**10.** Si falla al guardar, una aplicación muestra «No se ha podido guardar: CHECK constraint failed: nota BETWEEN 1 AND 5». Es un buen mensaje, porque dice exactamente qué ha fallado.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es **técnico, en inglés**, y **no dice qué hacer**: incumple **ayudar a reconocer y corregir errores**. Mejor: «La nota tiene que estar entre 1 y 5», y el detalle técnico aparte. *(En los apuntes: [UD1, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)*

**11.** Una evaluación heurística se hace con personas que no conocen la aplicación, que hacen tareas y piensan en voz alta.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Eso es una **prueba de usabilidad**. La **evaluación heurística** revisa la interfaz con las **heurísticas de Nielsen**. *(En los apuntes: [UD1, apartado 7](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#7-evaluar-la-usabilidad-y-la-accesibilidad).)*

**12.** Ctrl+S añade un registro si no hay ninguno seleccionado y modifica el seleccionado si lo hay, y nada indica qué va a hacer. Esto incumple la visibilidad del estado del sistema.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Quien selecciona un registro para crear otro parecido **lo modifica sin saberlo**. Habría que mostrar el modo («Editando…») o separar las acciones de añadir y de modificar. *(En los apuntes: [UD1, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)*

**13.** Ayer la aplicación funcionaba. Hoy, en una terminal nueva, `python main.py` dice que no encuentra el módulo `PySide6`. Lo más probable es que el entorno virtual no esté activado.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Sin activarlo, `python` es el del sistema, que no tiene PySide6. El **entorno virtual** **aísla** las librerías de cada proyecto: hay que activarlo en cada terminal nueva. *(En los apuntes: [UD2, apartado 1, «Qt, PySide6 y el entorno virtual»](../UD2-pyside6-y-qt-designer/apuntes.md#qt-pyside6-y-el-entorno-virtual).)*

**14.** Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `app = QApplication()` | a | Ejecuta el constructor de la clase madre, que crea la parte de Qt del objeto |
| 2 | `ventana.show()` | b | Crea el objeto único que gestiona la pantalla y los eventos; va antes que cualquier ventana |
| 3 | `app.exec()` | c | Arranca el bucle de eventos, que reparte clics y teclas hasta que se cierra la última ventana |
| 4 | `super().__init__()` | d | Hace visible una ventana que ya existe |
| | | e | Crea la ventana, pero todavía no la muestra |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*(En los apuntes: [UD2, apartado 9](../UD2-pyside6-y-qt-designer/apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos) y [UD2, apartado 10](../UD2-pyside6-y-qt-designer/apuntes.md#10-lo-básico-de-python-para-una-ventana-clases-self-y-métodos).)*

**15.** Si se quita `app.exec()`, la ventana se muestra y se queda abierta hasta que alguien la cierra.

```python
app = QApplication()
ventana = Ventana()
ventana.show()
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sin el **bucle de eventos** no hay nada que espere: el programa llega al final y termina, y la ventana desaparece nada más mostrarse. `show()` solo hace visible la ventana. Lo que mantiene viva la aplicación, atendiendo clics y teclas, es `app.exec()`. *(En los apuntes: [UD2, apartado 9](../UD2-pyside6-y-qt-designer/apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos).)*

**16.** Esta línea está en el `__init__` de la ventana, y `anadir_fila` no devuelve nada. Con ella, `anadir_fila` se ejecuta cada vez que se pulsa el botón.

```python
self.boton.clicked.connect(self.anadir_fila())
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con paréntesis, el método **se ejecuta una vez, al conectar**, y se intenta conectar lo que devuelve, `None`: `connect` da un `TypeError` y el programa termina antes de abrir la ventana. Se pasa **sin paréntesis**. *(En los apuntes: [UD2, apartado 4, «Señales, slots y eventos, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso).)*

**17.** Si por error se conecta dos veces el mismo slot con `clicked`, cada pulsación del botón lo ejecuta dos veces.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El slot se ejecuta una vez por cada **conexión**. A veces no se nota: si la primera llamada vacía el campo, una **validación** como `if texto:` frena la segunda. *(En los apuntes: [UD2, apartado 4, «Señales, slots y eventos, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso).)*

**18.** Si no hay ninguna fila seleccionada en la lista, `self.lista.selectedItems()[0]` devuelve `None`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `selectedItems()` devuelve una **lista vacía**, que no tiene elemento `[0]`: da un **`IndexError`**. Por eso conviene desactivar «Eliminar» mientras no haya selección. *(En los apuntes: [UD2, apartado 17, «Organizar la aplicación: capas, lista recargada y dataclass»](../UD2-pyside6-y-qt-designer/apuntes.md#organizar-la-aplicación-capas-lista-recargada-y-dataclass).)*

**19.** Une cada dato de un formulario de reserva de aula con el control más adecuado.

| | Dato | | Control |
|---|---|---|---|
| 1 | El aula, una de seis | a | `QDateEdit` |
| 2 | La fecha | b | `QCheckBox` |
| 3 | El número de asistentes, de 1 a 30 | c | `QSpinBox` con `setRange(1, 30)` |
| 4 | Si hace falta proyector | d | `QComboBox` |
| | | e | `QLineEdit` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **b**

*(En los apuntes: [UD2, apartado 3, «Construir la interfaz: controles, layouts, Qt Designer y hojas de estilo»](../UD2-pyside6-y-qt-designer/apuntes.md#construir-la-interfaz-controles-layouts-qt-designer-y-hojas-de-estilo).)*

**20.** `(id_registro,)`, con la coma, es una tupla de un elemento; `(texto)`, sin coma, no lo es.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Sin la coma, los paréntesis solo agrupan: `(texto)` es el propio texto. `sqlite3` lo tomaría como una **secuencia de caracteres**, un valor por letra, y daría un error si hay más letras que `?`. Los valores de una consulta van en una **tupla**, y la coma es lo que hace una tupla de un elemento. *(En los apuntes: [UD2, apartado 16, «Los valores de una consulta y la inyección SQL»](../UD2-pyside6-y-qt-designer/apuntes.md#los-valores-de-una-consulta-y-la-inyección-sql).)*

**21.** La tabla tiene los registros 1, 2, 3, 4 y 5, y se eliminan el 2 y el 5. Sin `AUTOINCREMENT`, el siguiente registro recibe el `id` 2, el primer hueco libre.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sin `AUTOINCREMENT`, el `id` nuevo es **el mayor que existe más uno**. El mayor es el 4, así que recibe el **5**, que es el de un registro borrado. Los huecos de en medio no se rellenan. Con `AUTOINCREMENT` recibiría el **6**, porque nunca reutiliza un `id` que ya ha dado. *(En los apuntes: [UD2, apartado 11, «SQLite paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#sqlite-paso-a-paso).)*

**22.** Con esta consulta, escribir `admin' --` como nombre, y cualquier contraseña, permite entrar como `admin`.

```python
sql = "SELECT * FROM usuarios WHERE nombre = '" + nombre + "' AND clave = '" + clave + "'"
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `'` cierra el nombre y el **`--`** convierte en **comentario** la condición de la clave: basta con que exista `admin`. *(En los apuntes: [UD2, apartado 16, «Los valores de una consulta y la inyección SQL»](../UD2-pyside6-y-qt-designer/apuntes.md#los-valores-de-una-consulta-y-la-inyección-sql).)*

**23.** Con `RUTA = "datos.db"`, si se lanza `main.py` desde otra carpeta, la aplicación abre una base de datos distinta de la de siempre.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es una **ruta relativa**: se busca en la **carpeta desde la que se lanza** el programa, y allí se crea una nueva y vacía. `Path(__file__).with_name("datos.db")` la pone junto al archivo de código. *(En los apuntes: [UD2, apartado 11, «SQLite paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#sqlite-paso-a-paso).)*

**24.** Añadir una columna nueva en `CREATE TABLE IF NOT EXISTS registros (…)` la añade también a una base de datos que ya existía.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `IF NOT EXISTS` **no hace nada** si la tabla ya existe, aunque su definición haya cambiado. Hay que cambiar la tabla existente con `ALTER TABLE … ADD COLUMN`. *(En los apuntes: [UD2, apartado 11, «SQLite paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#sqlite-paso-a-paso).)*

**25.** Una aplicación tiene `main.py`, `ventana.py` (sin SQL) y `bd.py` (sin widgets). Si los datos pasaran a guardarse en un servidor, solo habría que cambiar `bd.py`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es la **separación de responsabilidades**: la ventana pide los datos a las mismas funciones y **no sabe dónde se guardan**. *(En los apuntes: [UD2, apartado 17, «Organizar la aplicación: capas, lista recargada y dataclass»](../UD2-pyside6-y-qt-designer/apuntes.md#organizar-la-aplicación-capas-lista-recargada-y-dataclass).)*
