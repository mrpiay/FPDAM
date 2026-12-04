# DI · Repaso · banco de preguntas · soluciones

Las cien preguntas del [banco de preguntas](banco-preguntas.md), con la respuesta correcta marcada y una breve explicación. Cada respuesta enlaza el apartado de los apuntes donde se explica.

- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares ni del resto del examen.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.

Algunas preguntas usan el código de otra y lo dicen con su número.

---

**1.** Cinco personas hacen una prueba de usabilidad con el ratón, y todas terminan sus tareas rápido y sin dudar. Eso demuestra que la aplicación también es accesible.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La prueba mide la **usabilidad** para esas personas y con esa forma de usarla. La **accesibilidad** es que la pueda usar cualquiera, también quien solo usa el teclado o un lector de pantalla, y eso se comprueba aparte: solo con el teclado, con un lector de pantalla y revisando el contraste. *(En los apuntes: [UD1, apartado 1](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#1-usabilidad-accesibilidad-y-experiencia-de-usuario).)*

**2.** Un formulario de alta guarda siempre bien los datos, pero cada alta exige seis clics y escribir la fecha a mano. Según la ISO 9241 (de la ISO, Organización Internacional de Normalización), lo que falla es la eficacia.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El objetivo se consigue, porque el registro queda bien guardado: es **eficaz**. Lo que falla es la **eficiencia**, porque cuesta demasiado esfuerzo. Con un `QDateEdit` y menos pasos se arreglaría. *(En los apuntes: [UD1, apartado 4](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#4-estándares).)*

**3.** Une cada situación con el estándar o el nivel que corresponde.

| | Situación | | Estándar o nivel |
|---|---|---|---|
| 1 | La web de un ayuntamiento español tiene que ser accesible por ley | a | Nivel AAA de las WCAG (*Web Content Accessibility Guidelines*) |
| 2 | Se mide si la gente consigue dar de alta un registro, cuánto le cuesta y si se frustra | b | WCAG |
| 3 | El texto normal de los botones tiene que llegar al menos a un contraste de 4,5:1 | c | ISO 9241 |
| 4 | Se revisa la interfaz con cuatro principios: perceptible, operable, comprensible y robusto | d | EN 301 549 (EN, norma europea) |
| | | e | Nivel AA de las WCAG |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* La **EN 301 549** es la norma europea con la que se exigen las WCAG, que en España se exigen al sector público por el Real Decreto 1112/2018. La **ISO 9241** define la usabilidad como eficacia, eficiencia y satisfacción. El 4,5:1 es el del **AA**, el nivel que se suele exigir; el AAA pide más. *(En los apuntes: [UD1, apartado 4](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#4-estándares).)*

**4.** Un comprobador da 4,3:1 para el texto blanco de un botón verde. Como está muy cerca de 4,5:1, el botón cumple el nivel AA de las WCAG para el texto normal.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* 4,5:1 es un **mínimo**, y 4,3 no llega a él aunque esté cerca. Hay que oscurecer el verde hasta superarlo. *(En los apuntes: [UD1, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).)*

**5.** Un texto con poco contraste solo es un problema para las personas con baja visión.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* También lo sufre cualquiera que mire la pantalla con **mucha luz**, por ejemplo al sol. Por eso el contraste mínimo (4,5:1 para el texto normal, en el nivel AA) se pide para todos los textos. *(En los apuntes: [UD1, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).)*

**6.** Un botón «Eliminar» se ve rojo cuando está activado y rojo claro cuando está desactivado, y nada más cambia. Quien no distingue bien los colores puede no saber si se puede pulsar.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Depende **solo del color**: si solo cambia el tono, quien no distingue bien los colores no ve la diferencia. Conviene que cambie algo más, como el color del texto o el borde. *(En los apuntes: [UD1, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).)*

**7.** Este código está bien: cada etiqueta tiene su propio atajo de teclado.

```python
formulario.addRow("&Título:", self.txtTitulo)
formulario.addRow("&Prioridad:", self.cmbPrioridad)
formulario.addRow("&Estado:", self.cmbEstado)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La `&` crea el atajo con la letra que va detrás: Alt+T, Alt+P y Alt+E son tres letras distintas, y cada una lleva a su campo, que es su *buddy*. Solo habría un problema si dos etiquetas usaran la misma letra, como `&Título` y `&Tipo`. *(En los apuntes: [UD2, apartado 14](../UD2-pyside6-y-qt-designer/apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).)*

**8.** Une cada mejora con a quién ayuda.

| | Mejora | | A quién ayuda |
|---|---|---|---|
| 1 | Nombre accesible (`setAccessibleName`) | a | A quien quiere llegar a un campo con Alt y una letra |
| 2 | Un marco en el control que tiene el foco | b | A quien usa el teclado, que así sabe dónde está |
| 3 | *Tooltip* con el nombre y el atajo | c | A quien no distingue bien los colores, que así puede leer el texto sobre el fondo |
| 4 | `&` en la etiqueta, con el campo como *buddy* | d | A quien usa un lector de pantalla, que así puede decir qué hace el control |
| | | e | A quien usa el ratón y no reconoce un botón que solo tiene un icono |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **a**

*(En los apuntes: [UD1, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).)*

**9.** Si se quitara la segunda línea, Tab en la descripción pasaría el foco al control siguiente.

```python
self.txtDescripcion = QTextEdit()
self.txtDescripcion.setTabChangesFocus(True)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sin ella, un `QTextEdit` **escribe un tabulador** en el texto: con Tab no se podría salir del campo, y quien usa solo el **teclado** se quedaría atascado. *(En los apuntes: [UD2, apartado 3](../UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts).)*

**10.** En un menú, asignar Ctrl+N a la orden que elimina el registro seleccionado respeta la heurística de coherencia y estándares.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En cualquier programa, Ctrl+N es **Nuevo** (y Supr, eliminar): quien lo pulse esperando crear un registro, lo borra. Los atajos tienen que ser los **habituales**. *(En los apuntes: [UD1, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)*

**11.** Desactivar «Guardar» hasta que estén rellenos todos los campos obligatorios es un ejemplo de la heurística de prevención de errores.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* No se puede guardar un registro incompleto: es mejor **evitar el error** que avisar después. *(En los apuntes: [UD1, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)*

**12.** Une cada heurística de Nielsen con un ejemplo.

| | Heurística | | Ejemplo |
|---|---|---|---|
| 1 | Visibilidad del estado del sistema | a | Al añadir un registro, la barra de estado lo confirma |
| 2 | Control y libertad | b | Todos los diálogos tienen un botón «Cancelar» |
| 3 | Prevención de errores | c | «Eliminar» está desactivado si no hay ninguna fila seleccionada |
| 4 | Flexibilidad y eficiencia de uso | d | Los mensajes de error usan las palabras de quien usa la aplicación, no las del programa |
| | | e | Intro en el campo de texto hace lo mismo que el botón «Añadir», sin ir a él |

1 → **a** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **e**

*(En los apuntes: [UD1, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)*

**13.** Si falla al guardar, una aplicación muestra «No se ha podido guardar: CHECK constraint failed: nota BETWEEN 1 AND 5». Es un buen mensaje, porque dice exactamente qué ha fallado.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es **técnico, en inglés**, y **no dice qué hacer**: incumple **ayudar a reconocer y corregir errores**. Mejor: «La nota tiene que estar entre 1 y 5», y el detalle técnico aparte. *(En los apuntes: [UD1, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)*

**14.** Una evaluación heurística se hace con personas que no conocen la aplicación, que hacen tareas y piensan en voz alta.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Eso es una **prueba de usabilidad**. La **evaluación heurística** revisa la interfaz con las **heurísticas de Nielsen**. *(En los apuntes: [UD1, apartado 7](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#7-evaluar-la-usabilidad-y-la-accesibilidad).)*

**15.** Ctrl+S añade un registro si no hay ninguno seleccionado y modifica el seleccionado si lo hay, y nada indica qué va a hacer. Esto incumple la visibilidad del estado del sistema.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Quien selecciona un registro para crear otro parecido **lo modifica sin saberlo**. Habría que mostrar el modo («Editando…») o separar las acciones de añadir y de modificar. *(En los apuntes: [UD1, apartado 2](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).)*

**16.** Una aplicación de rehabilitación tiene que contar cuántas veces una persona levanta el brazo por encima del hombro. Basta con el reconocedor de gestos de la mano, porque la mano sube con el brazo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El reconocedor de gestos dice **qué forma tiene la mano** a partir de sus 21 puntos, pero no sabe dónde está el **hombro**. Para saber si la muñeca está por encima del hombro hace falta el **modelo de postura**, con los 33 puntos del cuerpo. *(En los apuntes: [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**17.** Ayer la aplicación funcionaba. Hoy, en una terminal nueva, `python main.py` dice que no encuentra el módulo `PySide6`. Lo más probable es que el entorno virtual no esté activado.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Sin activarlo, `python` es el del sistema, que no tiene PySide6. El **entorno virtual** **aísla** las librerías de cada proyecto: hay que activarlo en cada terminal nueva. *(En los apuntes: [UD2, apartado 1, «Qt, PySide6 y el entorno virtual»](../UD2-pyside6-y-qt-designer/apuntes.md#qt-pyside6-y-el-entorno-virtual).)*

**18.** Une cada línea con lo que hace.

| | Línea | | Qué hace |
|---|---|---|---|
| 1 | `app = QApplication()` | a | Ejecuta el constructor de la clase madre, que crea la parte de Qt del objeto |
| 2 | `ventana.show()` | b | Crea el objeto único que gestiona la pantalla y los eventos; va antes que cualquier ventana |
| 3 | `app.exec()` | c | Arranca el bucle de eventos, que reparte clics y teclas hasta que se cierra la última ventana |
| 4 | `super().__init__()` | d | Hace visible una ventana que ya existe |
| | | e | Crea la ventana, pero todavía no la muestra |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*(En los apuntes: [UD2, apartado 9](../UD2-pyside6-y-qt-designer/apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos) y [UD2, apartado 10](../UD2-pyside6-y-qt-designer/apuntes.md#10-lo-básico-de-python-para-una-ventana-clases-self-y-métodos).)*

**19.** Si se quita `app.exec()`, la ventana se muestra y se queda abierta hasta que alguien la cierra.

```python
app = QApplication()
ventana = Ventana()
ventana.show()
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sin el **bucle de eventos** no hay nada que espere: el programa llega al final y termina, y la ventana desaparece nada más mostrarse. `show()` solo hace visible la ventana. Lo que mantiene viva la aplicación, atendiendo clics y teclas, es `app.exec()`. *(En los apuntes: [UD2, apartado 9](../UD2-pyside6-y-qt-designer/apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos).)*

**20.** Para contar sentadillas con el modelo de postura, se suma una sentadilla cada vez que una imagen de la cámara muestra la rodilla doblada.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Una sentadilla dura **muchas imágenes** con la rodilla doblada, así que cada una contaría decenas de veces. Hay que contar el **cambio de estado**: de pie, agachado y otra vez de pie. Es lo mismo que hace el detector de gestos, que solo emite cuando cambia el gesto confirmado (`_ultimo`). *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación) y [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**21.** Con este código, `bloquear()` desactiva el botón.

```python
def __init__(self):
    super().__init__()
    boton = QPushButton("Añadir")
    distribucion = QVBoxLayout(self)
    distribucion.addWidget(boton)

def bloquear(self):
    boton.setEnabled(False)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `boton` es una **variable local** del `__init__`: solo existe mientras se ejecuta. En `bloquear` no existe, y da un `NameError`. Lo que se usa desde otros métodos se guarda en `self`, como `self.boton`. *(En los apuntes: [UD2, apartado 10](../UD2-pyside6-y-qt-designer/apuntes.md#10-lo-básico-de-python-para-una-ventana-clases-self-y-métodos).)*

**22.** Une cada cosa que se quiere conseguir con cómo se hace en Qt.

| | Qué se quiere | | Cómo se hace |
|---|---|---|---|
| 1 | Hacer algo cuando se pulsa un botón | a | Sobrescribir `keyPressEvent` en la clase del componente |
| 2 | Preguntar «¿Salir sin guardar?» al cerrar la ventana | b | Declarar una `Signal` en el cuerpo de la clase y emitirla |
| 3 | Que un componente propio avise a la ventana de que ha cambiado | c | Conectar la señal `clicked` con un método |
| 4 | Que las flechas suban y bajen la nota de un selector | d | Conectar `closeEvent` con un método usando `connect` |
| | | e | Sobrescribir `closeEvent` en la clase de la ventana |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Pulsar un botón llega como una **señal**, `clicked`, y se **conecta**. Cerrar la ventana y pulsar una tecla llegan como **eventos**, que se tratan **sobrescribiendo** el método de nombre fijo y no se conectan: por eso la d no vale. Un componente avisa a la ventana con una **señal propia**. *(En los apuntes: [UD2, apartado 4, «Señales, slots y eventos, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso) y [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**23.** Esta línea está en el `__init__` de la ventana, y `anadir_fila` no devuelve nada. Con ella, `anadir_fila` se ejecuta cada vez que se pulsa el botón.

```python
self.boton.clicked.connect(self.anadir_fila())
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con paréntesis, el método **se ejecuta una vez, al conectar**, y se intenta conectar lo que devuelve, `None`: `connect` da un `TypeError` y el programa termina antes de abrir la ventana. Se pasa **sin paréntesis**. *(En los apuntes: [UD2, apartado 4, «Señales, slots y eventos, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso).)*

**24.** Si por error se conecta dos veces el mismo slot con `clicked`, cada pulsación del botón lo ejecuta dos veces.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El slot se ejecuta una vez por cada **conexión**. A veces no se nota: si la primera llamada vacía el campo, una **validación** como `if texto:` frena la segunda. *(En los apuntes: [UD2, apartado 4, «Señales, slots y eventos, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso).)*

**25.** Se intenta arreglar el problema de las lambdas en un bucle con un valor por defecto. Al pulsar «Baja», la etiqueta muestra «Baja».

```python
for nombre in ["Baja", "Media", "Alta"]:
    boton = QPushButton(nombre)
    capa.addWidget(boton)
    boton.clicked.connect(lambda texto=nombre: self.etiqueta.setText(texto))
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El valor por defecto sí guarda «Baja», pero `clicked` **envía `checked`**, que vale `False`, y PySide6 lo pasa al primer parámetro. Entonces `texto` vale `False`, `setText(False)` da un `TypeError` y la etiqueta no cambia. Hace falta un primer parámetro que recoja `checked`: `lambda _=False, texto=nombre: …`. *(En los apuntes: [UD2, apartado 4, «Lambdas en un bucle y el argumento checked»](../UD2-pyside6-y-qt-designer/apuntes.md#lambdas-en-un-bucle-y-el-argumento-checked).)*

**26.** `keyPressEvent` y `closeEvent` se conectan con `connect`, igual que las señales.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Son **eventos**: Qt los manda al widget, que los trata en esos métodos de nombre fijo, **sobrescribiéndolos** en la clase. No se conectan. *(En los apuntes: [UD2, apartado 4, «Señales, slots y eventos, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso).)*

**27.** Si no hay ninguna fila seleccionada en la lista, `self.lista.selectedItems()[0]` devuelve `None`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `selectedItems()` devuelve una **lista vacía**, que no tiene elemento `[0]`: da un **`IndexError`**. Por eso conviene desactivar «Eliminar» mientras no haya selección. *(En los apuntes: [UD2, apartado 17, «Organizar la aplicación: capas, lista recargada y dataclass»](../UD2-pyside6-y-qt-designer/apuntes.md#organizar-la-aplicación-capas-lista-recargada-y-dataclass).)*

**28.** Une cada dato de un formulario de reserva de aula con el control más adecuado.

| | Dato | | Control |
|---|---|---|---|
| 1 | El aula, una de seis | a | `QDateEdit` |
| 2 | La fecha | b | `QCheckBox` |
| 3 | El número de asistentes, de 1 a 30 | c | `QSpinBox` con `setRange(1, 30)` |
| 4 | Si hace falta proyector | d | `QComboBox` |
| | | e | `QLineEdit` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **b**

*(En los apuntes: [UD2, apartado 3, «Construir la interfaz: controles, layouts, Qt Designer y hojas de estilo»](../UD2-pyside6-y-qt-designer/apuntes.md#construir-la-interfaz-controles-layouts-qt-designer-y-hojas-de-estilo).)*

**29.** Una aplicación de realidad aumentada usa un marcador impreso para saber dónde dibujar las instrucciones de montaje sobre una pieza. Si una mano tapa el marcador, la aplicación puede perder el sitio donde dibujarlas.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **marcador** es la referencia que reconoce la cámara para colocar el dibujo **en el sitio correcto**: si no lo ve, no sabe dónde está la pieza. La realidad aumentada **sin marcadores** reconoce superficies, caras o manos, pero le pasa lo mismo si deja de verlas. *(En los apuntes: [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**30.** Un botón que se añade a mano en el archivo generado por `pyside6-uic` se conserva al regenerarlo tras cambiar el diseño en Qt Designer.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `pyside6-uic` **regenera el archivo entero** a partir del `.ui`, y lo escrito a mano se pierde. Los controles se añaden en Qt Designer, y la lógica va en la **clase propia** de la ventana. *(En los apuntes: [UD2, apartado 3, «Construir la interfaz: controles, layouts, Qt Designer y hojas de estilo»](../UD2-pyside6-y-qt-designer/apuntes.md#construir-la-interfaz-controles-layouts-qt-designer-y-hojas-de-estilo).)*

**31.** Con esta validación, un título de 101 letras con dos espacios detrás (103 caracteres) se rechaza por largo.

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

**32.** Si «Aceptar» se conectara directamente con `self.accept`, sin validar, y el título fuera `"   "`, el `NOT NULL` de la columna `titulo` impediría guardarlo. `datos()` devuelve el título con `strip()`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Tras `strip()`, el título es `""`, un **texto vacío**, que no es `NULL`: se guardaría un registro sin título. Por eso `accepted` se conecta con `validar`. *(En los apuntes: [UD2, apartado 6, «Diálogos y validación, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#diálogos-y-validación-paso-a-paso).)*

**33.** Después de cerrar un diálogo con «Aceptar», `dialogo.datos()` sigue devolviendo lo que se escribió.

```python
dialogo = Dialogo(self)
if not dialogo.exec():
    return
bd.insertar(*dialogo.datos())
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cerrar el diálogo lo **oculta**, no lo destruye: el **objeto** existe mientras la variable `dialogo` lo guarda, con sus campos. *(En los apuntes: [UD2, apartado 6, «Diálogos y validación, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#diálogos-y-validación-paso-a-paso).)*

**34.** Una aplicación hace todas sus consultas con esta función. Une cada síntoma con su causa.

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

**35.** Una aplicación de realidad aumentada pone etiquetas de texto blanco, sin fondo, sobre la imagen de la cámara. Si en una prueba el texto contrasta bien con lo que se ve detrás, se leerá bien siempre.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En la realidad aumentada, el fondo es la **imagen real**, y cambia: delante de una pared blanca o del cielo, el texto blanco no se lee. La etiqueta necesita su propio fondo o un borde, para ser **legible sobre cualquier fondo**, y no debe **tapar** lo importante. Es el contraste de la UD1 con un fondo que la aplicación no controla. *(En los apuntes: [UD1, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad) y [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**36.** En la función de la pregunta 34, si `filas = cursor.fetchall()` se mueve a después de `conexion.close()`, `ejecutar_sql` sigue funcionando sin errores con los `INSERT`, porque no devuelven filas.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `fetchall()` lee **a través de la conexión**, y ya está cerrada: da un error en todas las consultas, también con un `INSERT` (la fila llega a guardarse, porque el `commit` va antes, pero la función se interrumpe). *(En los apuntes: [UD2, apartado 11, «SQLite paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#sqlite-paso-a-paso).)*

**37.** `(id_registro,)`, con la coma, es una tupla de un elemento; `(texto)`, sin coma, no lo es.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Sin la coma, los paréntesis solo agrupan: `(texto)` es el propio texto. `sqlite3` lo tomaría como una **secuencia de caracteres**, un valor por letra, y daría un error si hay más letras que `?`. Los valores de una consulta van en una **tupla**, y la coma es lo que hace una tupla de un elemento. *(En los apuntes: [UD2, apartado 16, «Los valores de una consulta y la inyección SQL»](../UD2-pyside6-y-qt-designer/apuntes.md#los-valores-de-una-consulta-y-la-inyección-sql).)*

**38.** La tabla tiene los registros 1, 2, 3, 4 y 5, y se eliminan el 2 y el 5. Sin `AUTOINCREMENT`, el siguiente registro recibe el `id` 2, el primer hueco libre.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sin `AUTOINCREMENT`, el `id` nuevo es **el mayor que existe más uno**. El mayor es el 4, así que recibe el **5**, que es el de un registro borrado. Los huecos de en medio no se rellenan. Con `AUTOINCREMENT` recibiría el **6**, porque nunca reutiliza un `id` que ya ha dado. *(En los apuntes: [UD2, apartado 11, «SQLite paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#sqlite-paso-a-paso).)*

**39.** Una tabla hecha con Model/View (modelo, proxy y vista) tiene cinco registros, con el ID (el identificador) en la columna 0, oculta en la vista, y el título en la columna 1. Solo uno de los ID tiene un 4; ningún otro dato lo tiene. Une cada acción con lo que pasa.

| | Acción | | Qué pasa |
|---|---|---|---|
| 1 | `proxy.setFilterFixedString("4")`, con `proxy.setFilterKeyColumn(-1)` | a | El modelo sigue en el orden en que se cargó, y la vista enseña otro orden |
| 2 | `proxy.setFilterKeyColumn(1)` | b | Da la fila del modelo que hay detrás de la fila que se ve |
| 3 | Un clic en la cabecera «Título» | c | Aparece la fila con ID 4, aunque en la tabla no se vea ningún 4 |
| 4 | `proxy.mapToSource(indice_vista).row()` | d | Las filas que no contienen el texto se borran del modelo |
| | | e | El filtro busca solo en la columna 1 del modelo, la del título |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* El proxy filtra y ordena **sin cambiar el modelo**: ninguna fila se borra (la d no vale). Con `-1` busca en **todas** las columnas del modelo, también en la del ID, aunque la vista la oculte; con `1`, solo en la del título. Al ordenar, cambia lo que enseña el proxy, no el modelo, y por eso la vista y el modelo numeran sus filas por separado: `mapToSource` traduce la fila de la vista a la del modelo. *(En los apuntes: [UD2, apartado 8, «Proxy, filtros y mapToSource»](../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).)*

**40.** Si en este `UPDATE` el `id` se pusiera el primero en la tupla, se produciría un error.

```python
conexion.execute(
    """UPDATE registros
       SET titulo = ?, tipo = ?, prioridad = ?, estado = ?, descripcion = ?
       WHERE id = ?""",
    (titulo, tipo, prioridad, estado, descripcion, id_registro)
)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Los valores se **desplazan** y el `WHERE` busca `id = descripcion`: **no da error**, pero **ninguna fila** cumple la condición y no cambia nada. *(En los apuntes: [UD2, apartado 16, «Los valores de una consulta y la inyección SQL»](../UD2-pyside6-y-qt-designer/apuntes.md#los-valores-de-una-consulta-y-la-inyección-sql).)*

**41.** Una aplicación guarda lo que se escribe con `conexion.execute("INSERT INTO registros (texto) VALUES (?)", (texto,))`. Alguien escribe `x'); DELETE FROM registros; --`. Ese texto se guarda tal cual, como un registro más, y no se borra nada.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En una **consulta parametrizada**, la orden y el dato viajan **por separado**: el texto se guarda como texto, con sus comillas y su punto y coma, y **nunca se ejecuta como SQL**. Si se pegara con `+` y se ejecutara con `executescript`, se borrarían todos los registros. *(En los apuntes: [UD2, apartado 16, «Los valores de una consulta y la inyección SQL»](../UD2-pyside6-y-qt-designer/apuntes.md#los-valores-de-una-consulta-y-la-inyección-sql).)*

**42.** Con esta consulta, escribir `admin' --` como nombre, y cualquier contraseña, permite entrar como `admin`.

```python
sql = "SELECT * FROM usuarios WHERE nombre = '" + nombre + "' AND clave = '" + clave + "'"
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `'` cierra el nombre y el **`--`** convierte en **comentario** la condición de la clave: basta con que exista `admin`. *(En los apuntes: [UD2, apartado 16, «Los valores de una consulta y la inyección SQL»](../UD2-pyside6-y-qt-designer/apuntes.md#los-valores-de-una-consulta-y-la-inyección-sql).)*

**43.** Con `RUTA = "datos.db"`, si se lanza `main.py` desde otra carpeta, la aplicación abre una base de datos distinta de la de siempre.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es una **ruta relativa**: se busca en la **carpeta desde la que se lanza** el programa, y allí se crea una nueva y vacía. `Path(__file__).with_name("datos.db")` la pone junto al archivo de código. *(En los apuntes: [UD2, apartado 11, «SQLite paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#sqlite-paso-a-paso).)*

**44.** Añadir una columna nueva en `CREATE TABLE IF NOT EXISTS registros (…)` la añade también a una base de datos que ya existía.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `IF NOT EXISTS` **no hace nada** si la tabla ya existe, aunque su definición haya cambiado. Hay que cambiar la tabla existente con `ALTER TABLE … ADD COLUMN`. *(En los apuntes: [UD2, apartado 11, «SQLite paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#sqlite-paso-a-paso).)*

**45.** Si se quitara `self.lista.clear()`, al añadir un registro se verían filas repetidas en la lista, pero en la base de datos no habría ningún registro repetido.

```python
def cargar_filas(self):
    self.lista.clear()
    for id_registro, texto in bd.obtener_registros():
        elemento = QListWidgetItem(texto)
        elemento.setData(Qt.ItemDataRole.UserRole, id_registro)
        self.lista.addItem(elemento)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Las filas que ya estaban siguen, y debajo se cargan todas otra vez: la repetición está solo en la **vista**, no en los **datos**. *(En los apuntes: [UD2, apartado 17, «Organizar la aplicación: capas, lista recargada y dataclass»](../UD2-pyside6-y-qt-designer/apuntes.md#organizar-la-aplicación-capas-lista-recargada-y-dataclass).)*

**46.** Une cada cosa que hay que conseguir con lo que se hace en Model/View.

| | Qué hay que conseguir | | Qué se hace |
|---|---|---|---|
| 1 | Que un registro nuevo aparezca en la tabla | a | Pedir al proxy `mapToSource` con la fila seleccionada |
| 2 | Que la columna ID no se vea, sin quitarla de los datos | b | Borrar del modelo las filas que no coinciden con la búsqueda |
| 3 | Que solo se vean los registros que contienen el texto buscado | c | Añadir la fila al modelo |
| 4 | Saber qué registro hay detrás de la fila seleccionada, con la tabla ordenada | d | Darle al proxy el texto con `setFilterFixedString` |
| | | e | Ocultar la columna en la vista con `setColumnHidden` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* El **modelo** guarda los datos, la **vista** los dibuja (y puede ocultar columnas) y el **proxy** filtra y ordena **sin tocarlos**. Por eso la b es un error: al borrar la búsqueda, las filas borradas ya no volverían. *(En los apuntes: [UD2, apartado 8, «Proxy, filtros y mapToSource»](../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).)*

**47.** La vista oculta la columna ID, y el proxy busca solo en la columna Título (`setFilterKeyColumn(1)`). Al buscar «4», aparece la fila con ID 4, aunque su título no tenga ningún 4.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Con `setFilterKeyColumn(1)`, el proxy solo mira la columna 1 **del modelo**, la del título. Que la vista oculte o no la columna ID no cambia nada, porque eso es cosa de la vista. Con `setFilterKeyColumn(-1)`, el proxy buscaría en todas las columnas del modelo, también en la oculta, y entonces sí aparecería. *(En los apuntes: [UD2, apartado 8, «Proxy, filtros y mapToSource»](../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).)*

**48.** Con la tabla ordenada por título a través de un proxy, la fila que se ve en primer lugar puede no ser la fila 0 del modelo.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **proxy** ordena y filtra **solo en la vista**, y la vista y el modelo numeran sus filas por separado. Para pasar de una a otra se usa **`mapToSource`**. *(En los apuntes: [UD2, apartado 8, «Proxy, filtros y mapToSource»](../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).)*

**49.** Si `busquedaCambiada` se conecta primero con `mostrar_resultados`, que cuenta las filas del proxy, y después con el filtro, la barra de estado cuenta las filas antes de aplicar la búsqueda nueva.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una señal conectada con **varios slots** los ejecuta **en el orden en que se conectaron**. `mostrar_resultados` cuenta las filas cuando el proxy todavía tiene el filtro anterior, y el filtro nuevo se aplica después. El filtro tiene que conectarse primero. *(En los apuntes: [UD3, apartado 6, «Restaurar el estado al final»](../UD3-componentes-reutilizables/apuntes.md#restaurar-el-estado-al-final).)*

**50.** En el manual de usuario de una aplicación con buscador conviene explicar que el `Buscador` emite `busquedaCambiada` y que la tabla usa un `QSortFilterProxyModel`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El **manual de usuario** es para quien **usa** la aplicación: cómo buscar un registro, qué atajos hay y qué hacer si algo falla, con capturas. La API (*Application Programming Interface*, interfaz de programación) y la arquitectura son para quien **programa**, y van en el docstring y en la documentación técnica. *(En los apuntes: [UD3, apartado 4, «Documentar y empaquetar un componente»](../UD3-componentes-reutilizables/apuntes.md#documentar-y-empaquetar-un-componente) y [UD4, apartado 7](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación).)*

**51.** El manual de usuario explica también cómo se instala y cómo se abre la aplicación, y no solo cómo se hace cada tarea.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El manual es para quien **usa** la aplicación, y lo primero que necesita es tenerla en marcha: qué hace, cómo se instala y se abre, cómo se hace cada tarea paso a paso y qué hacer ante los problemas frecuentes. *(En los apuntes: [UD4, apartado 7](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación).)*

**52.** Une cada necesidad con la tecnología que la resuelve.

| | Necesidad | | Tecnología |
|---|---|---|---|
| 1 | Contar las repeticiones de un ejercicio de brazos | a | Reconocimiento de gestos de la mano |
| 2 | Escribir la descripción de un registro hablando, con las manos ocupadas | b | Realidad aumentada |
| 3 | Ver en la imagen de la cámara, sobre cada caja del almacén, qué contiene | c | Síntesis de voz |
| 4 | Pasar al registro siguiente con el pulgar arriba | d | Modelo de postura |
| | | e | Reconocimiento de voz, para dictar |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Escribir hablando es **reconocimiento** de voz, de la voz al texto; la **síntesis** hace lo contrario. Los brazos necesitan los puntos del **cuerpo**, y el pulgar, los de la **mano**. Dibujar sobre la imagen real, en su sitio, es **realidad aumentada**. *(En los apuntes: [UD4, apartado 3](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#3-la-voz) y [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**53.** Una aplicación tiene `main.py`, `ventana.py` (sin SQL) y `bd.py` (sin widgets). Si los datos pasaran a guardarse en un servidor, solo habría que cambiar `bd.py`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es la **separación de responsabilidades**: la ventana pide los datos a las mismas funciones y **no sabe dónde se guardan**. *(En los apuntes: [UD2, apartado 17, «Organizar la aplicación: capas, lista recargada y dataclass»](../UD2-pyside6-y-qt-designer/apuntes.md#organizar-la-aplicación-capas-lista-recargada-y-dataclass).)*

**54.** Al ejecutar la última línea, la nota cambia a 5.

```python
@dataclass
class Registro:
    nota: int

r = Registro(4)
r.nota = 5
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Sin `frozen=True`, el objeto se puede cambiar, y la nota pasa a 5. Con `@dataclass(frozen=True)` sería **inmutable** y la última línea daría un error. En los dos casos, `@dataclass` escribe el `__init__`, el `__repr__` y el `__eq__`. *(En los apuntes: [UD2, apartado 17, «Organizar la aplicación: capas, lista recargada y dataclass»](../UD2-pyside6-y-qt-designer/apuntes.md#organizar-la-aplicación-capas-lista-recargada-y-dataclass).)*

**55.** Para usar el componente `Buscador` en otra aplicación basta con conocer su API pública, sin cambiar `buscador.py`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es un **componente reutilizable**: sus **propiedades**, **señales** y **métodos públicos** son lo que se usa desde fuera, y el interior no importa. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**56.** `self.buscador` es un componente propio, `Buscador`, con la señal `busquedaCambiada`, una `Signal(str)`, y `_caja` es el `QLineEdit` que tiene dentro; `self.filtrar` es un método de la ventana que recibe el texto, un `str`. Para saber cuándo cambia la búsqueda, la ventana usa `self.buscador._caja.textChanged.connect(self.filtrar)` en lugar de `self.buscador.busquedaCambiada.connect(self.filtrar)`. Las dos funcionan igual, así que el `Buscador` se puede cambiar por dentro sin que la ventana deje de funcionar.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Hoy funcionan igual, pero `_caja` es una parte **interna**: la ventana se salta la **API pública** y rompe la **encapsulación**. Si una versión nueva del componente cambia o renombra `_caja`, la ventana da un `AttributeError`; con `busquedaCambiada`, no notaría nada. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**57.** Une cada cosa que necesita la ventana con lo que usa del `Buscador`.

| | Qué necesita la ventana | | Qué usa |
|---|---|---|---|
| 1 | Enterarse de cada cambio en la búsqueda | a | `help(Buscador)` |
| 2 | Volver a poner, al abrirse, la última búsqueda guardada con `QSettings` | b | `buscador.limpiar()` |
| 3 | Vaciar la búsqueda desde una opción del menú | c | `buscador._caja.textChanged.connect(…)` |
| 4 | Consultar la API del componente sin abrir su código | d | `buscador.busquedaCambiada.connect(…)` |
| | | e | `buscador.texto = valor` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Desde fuera solo se usa la **API pública**, la señal, la propiedad y los métodos, documentada en el docstring que muestra `help()`. La c funciona hoy, pero usa un widget **interno**, `_caja`: rompe la encapsulación. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**58.** Con este código, `buscador.busquedaCambiada.connect(…)` funciona.

```python
class Buscador(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.busquedaCambiada = Signal(str)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Una **señal** se declara **en el cuerpo de la clase**, fuera de los métodos: así Qt la convierte en una señal de cada objeto, con `connect` y `emit`. Declarada **dentro de `__init__`**, es un atributo normal, que no tiene `connect`, y da un `AttributeError`. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**59.** El selector empieza con la nota a 0. Con este setter, `selector.nota = 8` emite `notaCambiada` con el valor 8.

```python
def _set_nota(self, valor):
    valor = max(0, min(5, valor))
    if valor == self._nota:
        return
    self._nota = valor
    self._dibujar()
    self.notaCambiada.emit(valor)

nota = Property(int, _get_nota, _set_nota, notify=notaCambiada)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Escribir en la **propiedad** ejecuta el **setter**, que **recorta** el valor antes que nada: `max(0, min(5, 8))` da 5. La nota queda en 5 y se emite **5**, no 8, así que quien escucha nunca recibe un valor fuera de 0 a 5. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**60.** Con el setter de la pregunta 59 y la nota ya en 5, `selector.nota = 9` no emite `notaCambiada`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El 9 se recorta a 5, que es **el valor que ya tenía**, y el setter termina con `return` antes de emitir. Solo se avisa cuando la nota **cambia de verdad**. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**61.** Une cada ejemplo con el concepto que muestra.

| | Ejemplo | | Concepto |
|---|---|---|---|
| 1 | `SelectorNota` hereda de `QFrame` para aprovechar su marco | a | `notify` |
| 2 | El `Buscador` junta una etiqueta, una caja de texto y un botón | b | Encapsulación |
| 3 | `selector.nota = 4` ejecuta `_set_nota(4)` | c | Herencia |
| 4 | La señal que se indica en `Property(…, notify=…)` avisa de que la propiedad ha cambiado | d | Composición |
| | | e | `Property` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* La herencia es **ser** un widget que ya existe y añadirle cosas; la composición, **juntar** varios. Una `Property` se usa como un atributo, pero ejecuta su getter y su setter, y `notify` dice qué señal avisa de sus cambios. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**62.** Con este componente, al teclear «Error» con `qtbot.keyClicks`, `busquedaCambiada` se emite cinco veces.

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

**63.** Con el componente de la pregunta 62, `buscador.texto = "Error"` emite `busquedaCambiada`, aunque `_set_texto` no llame a `emit`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es una **cadena de señales**: `setText` cambia la caja, la caja emite `textChanged` y `_al_cambiar_texto` emite `busquedaCambiada`. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**64.** Si el `keyPressEvent` de un componente no llamara a `super().keyPressEvent(evento)` con las teclas que no usa, esas teclas no llegarían a la ventana que lo contiene.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con `super()`, la tecla que nadie usa se ignora y el **evento sube al widget padre**. Sin esa línea, el componente se queda con ella: por ejemplo, Intro no guardaría. *(En los apuntes: [UD2, apartado 4, «Señales, slots y eventos, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso).)*

**65.** Una ventana tiene dos selectores de cinco estrellas y un botón «Guardar». Si cada estrella pudiera recibir el foco, recorrer la ventana con Tab necesitaría 11 paradas en lugar de 3.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Serían 5 + 5 estrellas más «Guardar»: 11 paradas. Con `NoFocus` en las estrellas y el foco en cada selector, quedan 3, porque cada selector es **una sola pieza** para el **teclado** y el lector de pantalla, que se maneja con las flechas. *(En los apuntes: [UD3, apartado 8](../UD3-componentes-reutilizables/apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio).)*

**66.** El `Buscador` está colocado en Qt Designer con *Promote to*, y su constructor pasa a ser este. La aplicación no arranca.

```python
def __init__(self, etiqueta="&Buscar:", parent=None):
    super().__init__(parent)
    self._etiqueta = QLabel(etiqueta)
    ...
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* *Promote to* crea el componente **pasándole el padre como primer argumento**, `Buscador(self.centralwidget)`, y ahora ese padre llega en `etiqueta`. `QLabel(widget)` también es válido: crea una etiqueta **sin texto** cuyo padre es ese widget. La aplicación arranca, pero la etiqueta **sale vacía, sin ningún aviso**. Por eso `parent` va primero. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**67.** Une cada tarea con lo que hay que hacer.

| | Tarea | | Qué se hace |
|---|---|---|---|
| 1 | Indicar que el paquete pasa a ser la versión 0.2.0 | a | `python -m build` |
| 2 | Generar el archivo que se reparte | b | Añadir PySide6 a `requirements.txt` |
| 3 | Usar el componente en otro proyecto | c | Cambiar `version` en `pyproject.toml` |
| 4 | Que al instalar el paquete se instale también PySide6 | d | `pip install` con la ruta del `.whl` |
| | | e | Añadir PySide6 a `dependencies`, en `pyproject.toml` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **e**

*Por qué:* `pyproject.toml` describe el paquete, `python -m build` crea el `.whl` en `dist/` y `pip install` lo instala con sus **dependencias**. `requirements.txt` es de una **aplicación**, no del paquete: `pip` no lo lee al instalar el `.whl`. *(En los apuntes: [UD3, apartado 4, «Documentar y empaquetar un componente»](../UD3-componentes-reutilizables/apuntes.md#documentar-y-empaquetar-un-componente).)*

**68.** El paquete del buscador lleva solo el módulo `buscador` (`py-modules = ["buscador"]`). Si `buscador.py` hace `import bd`, con el `bd.py` de la aplicación, el paquete incluye también `bd.py`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Solo entra lo que dice `py-modules`: en otro proyecto, **no encuentra el módulo `bd`**. Un componente reutilizable **no depende de la aplicación**. *(En los apuntes: [UD3, apartado 4, «Documentar y empaquetar un componente»](../UD3-componentes-reutilizables/apuntes.md#documentar-y-empaquetar-un-componente).)*

**69.** `limpiar()` borra la caja del buscador. Esta prueba pasa.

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

**70.** Une cada comprobación con la herramienta que hace falta para ella.

| | Comprobación | | Herramienta |
|---|---|---|---|
| 1 | Que `error_titulo("")` devuelve un mensaje de error | a | `pytest.approx` |
| 2 | Que guardar una nota de 6 hace que la base de datos lance un `IntegrityError` | b | Una *fixture* con `tmp_path` |
| 3 | Que la media ponderada de unas notas da 3,7 | c | `assert`, sin nada más |
| 4 | Que al escribir en el buscador se emite `busquedaCambiada` | d | `pytest.raises` |
| | | e | `qtbot.waitSignal` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **e**

*Por qué:* Los decimales se comparan con un margen (`approx`). Un error que **tiene que** producirse se espera con `raises`, y una señal, con `waitSignal`, que falla si no llega a tiempo. La *fixture* con `tmp_path` no comprueba nada: prepara una base de datos aparte para cada prueba. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**71.** Con el `Buscador` de la pregunta 62, recién creado y con la caja vacía, esta prueba pasa.

```python
with qtbot.waitSignal(buscador.busquedaCambiada, timeout=1000):
    buscador.texto = ""
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El texto **no cambia**: la caja no emite `textChanged` ni se emite `busquedaCambiada`. **`waitSignal`** espera un segundo y falla por tiempo agotado. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**72.** La clase `Registro` no comprueba nada, pero la tabla tiene `CHECK (… BETWEEN 1 AND 5)` en cada nota. Esta prueba pasa.

```python
def test_la_base_de_datos_no_acepta_notas_fuera_de_1_a_5():
    with pytest.raises(sqlite3.IntegrityError):
        almacen.guardar(Registro(6, 3, 5))
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **`CHECK`** hace que la base de datos rechace el 6 con un `IntegrityError`, que es lo que espera **`pytest.raises`**. Sin el `CHECK`, se guardaría y la prueba fallaría. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**73.** `media` divide entre `3` en lugar de entre `len(registros)`, y todas las pruebas pasan. Por tanto, `media` está bien.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Si las pruebas usan siempre **tres registros**, el error **no se nota**. Hay que **variar los datos** (uno, dos, ninguno): una prueba que pasa no demuestra que el código esté bien. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**74.** Las pruebas usan la base de datos de verdad, que al principio está vacía. Una prueba guarda dos registros y comprueba que se leen exactamente esos dos: pasa la primera vez y falla la segunda.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La primera vez se leen 2; la segunda ya están **los de la vez anterior** y se leen 4. Cada prueba tiene que estar **aislada** y empezar **desde cero**. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**75.** Una media ponderada se compara con `pytest.approx(3.7)` y no con `== 3.7` porque los decimales se guardan de forma aproximada.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En binario, `0.1 + 0.2` da `0.30000000000000004`. **`approx`** compara con un **margen** muy pequeño. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**76.** Una ventana restaura con `QSettings` la última búsqueda, «Error», que coincide con 3 de sus 8 registros. `busquedaCambiada` está conectada primero con el filtro y después con `mostrar_resultados`, que cuenta las filas del proxy. Si `restaurar_estado()` se llama antes de cargar los registros, la barra de estado dice «0 registros» y la tabla también se queda vacía.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La barra sí dice 0, porque se contó con el modelo aún vacío y nadie vuelve a contar. Pero la tabla muestra **3**: el proxy **guarda el filtro** y lo aplica a las filas que llegan después. El filtro es un estado y el recuento, una foto. Por eso el estado se restaura al final de `__init__`. *(En los apuntes: [UD3, apartado 6, «Restaurar el estado al final»](../UD3-componentes-reutilizables/apuntes.md#restaurar-el-estado-al-final).)*

**77.** Sacar la comprobación del título a una función sin widgets, `error_titulo(titulo)`, permite probar la regla sin abrir el diálogo.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es la **separación de responsabilidades**: la lógica, fuera de la interfaz. Una **prueba unitaria** la comprueba rápido y aislada, sin un `QMessageBox` que espere un clic. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**78.** Para reconocer tres signos de la lengua de signos que no están entre los gestos de un modelo ya entrenado, hay que entrenar un modelo propio.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un **modelo ya entrenado** solo reconoce lo que decidió quien lo entrenó. Hay que entrenar uno **propio**, con muchos ejemplos de cada signo, por ejemplo con Teachable Machine. *(En los apuntes: [UD4, apartado 2](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo).)*

**79.** El detector acepta un gesto con una confianza mayor que 0,6. Une cada situación con el concepto que la describe.

| | Situación | | Concepto |
|---|---|---|---|
| 1 | El modelo da «Thumb_Up» con 0,58 | a | Modelo propio, con Teachable Machine |
| 2 | El 0,6 a partir del cual se acepta un gesto | b | Falso positivo |
| 3 | Mientras la mano pasa del puño a la victoria, el modelo ve un instante «Thumb_Up» | c | Confirmación durante varias imágenes seguidas |
| 4 | Hay que reconocer tres signos que el modelo no conoce | d | Umbral |
| | | e | Confianza |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* El 0,58 es la **confianza** del modelo, que no llega al **umbral**. Ver un gesto que nadie ha hecho es un **falso positivo**; la **confirmación** lo evita, pero no lo describe. Para signos nuevos hace falta un modelo **propio**. *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**80.** Para dictar las notas de los pacientes de un hospital, el reconocimiento de voz en el propio equipo protege más la privacidad que en la nube.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La voz, con **datos de salud**, **no sale del ordenador**, y funciona sin conexión. En la nube puede acertar más, pero envía la voz fuera. *(En los apuntes: [UD4, apartado 2](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo).)*

**81.** Con este código, si el gesto más probable es `Thumb_Up` con 0,55, `gesto` vale `"Thumb_Up"`.

```python
gesto = None
if mejor.category_name != "None" and mejor.score > 0.6:
    gesto = mejor.category_name
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* 0,55 **no supera el umbral** de 0,6: `gesto` sigue siendo `None`. La aplicación solo acepta lo que supera el umbral de **confianza**. *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**82.** Con el código de la pregunta 81, si el resultado es `"None"` (la clase del modelo para una mano sin ningún gesto conocido) con 0,9, la aplicación lo toma como un gesto, porque supera el umbral.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La condición descarta `"None"` **aunque el modelo esté muy seguro**: `gesto` vale `None`, «sin gesto». *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**83.** Con este código y `CONFIRMAR = 5`, la secuencia de imágenes 5 pulgares arriba, 6 sin gesto y 5 pulgares arriba emite `gestoDetectado` dos veces.

```python
def _procesar(self, gesto):
    if gesto == self._candidato:
        self._repeticiones += 1
    else:
        self._candidato, self._repeticiones = gesto, 1
    if self._repeticiones == self.CONFIRMAR:
        if gesto is not None and gesto != self._ultimo:
            self.gestoDetectado.emit(gesto)
        self._ultimo = gesto
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Las 6 imágenes sin gesto llegan a 5 y **confirman «sin gesto»**: `_ultimo` pasa a `None`, aunque no se emite nada. Así, el segundo pulgar es distinto del último y se emite. Con solo 2 imágenes sin gesto, `_ultimo` seguiría siendo el pulgar y se emitiría una sola vez. *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**84.** Con el código de la pregunta 83, la secuencia 6 pulgares arriba, 1 victoria y 6 pulgares arriba emite `gestoDetectado` dos veces.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El primer pulgar se confirma y se emite, y `_ultimo` pasa a ser el pulgar. La victoria **reinicia la cuenta**, pero dura una sola imagen y no se confirma: `_ultimo` sigue siendo el pulgar. El segundo pulgar llega a 5, pero es igual que el último y no se emite. Se emite una vez. *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**85.** Si `CONFIRMAR` pasa de 5 a 10 y la cámara se lee al mismo ritmo, hay que mantener un gesto más o menos el doble de tiempo para que cuente.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El tiempo depende del número de imágenes seguidas y del intervalo del temporizador: con el doble de imágenes, más o menos el doble de tiempo. Con una imagen cada 66 ms, entre la primera y la última imagen hay 4 intervalos con 5 (unos 0,26 s) y 9 con 10 (unos 0,59 s). Habrá menos falsos positivos, pero la aplicación responderá más lenta. *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**86.** Subir el umbral de confianza de 0,6 a 0,9 hace que, con poca luz, se reconozcan más gestos reales.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Al revés: con un umbral más alto hay menos falsos positivos, pero **más gestos reales sin reconocer**, sobre todo con poca luz. Ajustar el umbral es un **equilibrio**. *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**87.** Une cada elemento del código de las preguntas 83 y 92 con su papel.

| | Elemento | | Papel |
|---|---|---|---|
| 1 | `CONFIRMAR` | a | Evita que un gesto mantenido dispare la acción muchas veces |
| 2 | `_ultimo` | b | Lee una imagen de la cámara cada poco tiempo, sin bloquear la ventana |
| 3 | `gestoDetectado` | c | Desmarca la opción del menú si la cámara no se puede abrir |
| 4 | `setChecked(False)` | d | Señal con la que el detector avisa a la aplicación |
| | | e | Nº de imágenes seguidas que tiene que durar un gesto |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **c**

*(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**88.** Leer la cámara con un bucle `while` que no para, en lugar de con un `QTimer`, deja la ventana sin responder.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `while` **bloquea el bucle de eventos**. Con el **`QTimer`**, se lee una imagen cada poco tiempo y, entre una y otra, la ventana sigue atendiendo clics y teclas. *(En los apuntes: [UD2, apartado 9](../UD2-pyside6-y-qt-designer/apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos).)*

**89.** El detector de gestos tiene que heredar de `QWidget` para tener señales propias.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El detector **no se ve**: con **`QObject`** basta para tener señales propias y un `QTimer`. Si se crea con la ventana como **padre**, se destruye con ella. *(En los apuntes: [UD4, apartado 8, «La ventana con gestos: detector, herencia, acción marcable y nota»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).)*

**90.** El mismo detector de gestos sirve en dos aplicaciones distintas porque solo detecta y avisa con una señal: el significado de cada gesto lo pone cada aplicación.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El detector **no sabe nada de la ventana**: cada aplicación conecta su señal con su propio slot. Es **desacoplamiento**, y por eso es **reutilizable**. *(En los apuntes: [UD4, apartado 8, «La ventana con gestos: detector, herencia, acción marcable y nota»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).)*

**91.** En esta clase, si `super().__init__()` se moviera al final del constructor, la línea que crea el detector daría un error.

```python
class VentanaConGestos(VentanaPrincipal):
    def __init__(self):
        super().__init__()
        self.detector = gestos.DetectorGestos(self)
        self.accion_gestos = QAction("Gestos de la mano", self)
        self.ui.menuArchivo.insertAction(self.ui.actionSalir, self.accion_gestos)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `super().__init__()` crea la parte de Qt de la ventana y `self.ui`. Antes de esa línea, el detector no puede usar la ventana como padre: da un `RuntimeError`. *(En los apuntes: [UD4, apartado 8, «La ventana con gestos: detector, herencia, acción marcable y nota»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).)*

**92.** Se marca la opción «Gestos de la mano», cuyo `toggled` está conectado con este método, y la cámara no se puede abrir. `activar_gestos` se ejecuta dos veces.

```python
def activar_gestos(self, activar):
    if not activar:
        self.detector.detener()
        self.ui.statusbar.showMessage("Gestos desactivados", 3000)
    elif self.detector.iniciar():
        self.ui.statusbar.showMessage("Gestos activados", 3000)
    else:
        self.accion_gestos.setChecked(False)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `setChecked(False)` desmarca la opción, y eso emite otra vez **`toggled`**, ahora con `False`: `activar_gestos` se ejecuta de nuevo y apaga el detector. *(En los apuntes: [UD4, apartado 8, «La ventana con gestos: detector, herencia, acción marcable y nota»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).)*

**93.** En una ventana que se maneja con gestos, cada categoría tiene un selector de estrellas que guarda una nota de 1 a 5, o 0 si está sin nota. La categoría que tiene el foco está sin nota (0). Con este trozo de `aplicar_gesto`, un pulgar abajo la deja sin nota.

```python
if gesto == "Thumb_Up":
    selector.nota = max(1, selector.nota + 1)       # como la flecha derecha
elif gesto == "Thumb_Down":
    selector.nota = max(1, selector.nota - 1)       # como la flecha izquierda
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `max(1, 0 - 1)` da **1**: el pulgar abajo nunca baja de una estrella, así que deja la nota en 1. Por arriba recorta el propio selector, que guarda como mucho 5. Para volver a «sin nota» está el puño, con `limpiar()`. *(En los apuntes: [UD4, apartado 8, «La ventana con gestos: detector, herencia, acción marcable y nota»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).)*

**94.** Con `CATEGORIAS = ("docente", "materiales", "clases", "instalaciones")` y el foco en «materiales», cinco gestos de victoria seguidos dejan el foco en «clases».

```python
categoria = CATEGORIAS[(CATEGORIAS.index(categoria) + 1) % len(CATEGORIAS)]
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Desde «materiales», la posición 1, pasa a «clases» (2), a «instalaciones» (3), a «docente» (0, porque (3 + 1) % 4 da 0), a «materiales» (1) y a «clases» (2). El **resto (`%`)** recorre la lista **en círculo**: cuatro pasos vuelven al mismo sitio. *(En los apuntes: [UD4, apartado 8, «La ventana con gestos: detector, herencia, acción marcable y nota»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).)*

**95.** El selector es el de la pregunta 59, y su método público `limpiar()` hace `self.nota = 0`. Para dejar el selector sin nota, `selector._nota = 0` también redibuja las estrellas y avisa a la ventana, igual que `selector.limpiar()`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `_nota` es **interno**: cambiarlo no redibuja las estrellas ni emite la señal, y la ventana no se entera. Hay que usar la **API pública**, `limpiar()`. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**96.** Une cada pregunta que se hace una aplicación con lo que necesita para responderla.

| | Pregunta | | Lo que necesita |
|---|---|---|---|
| 1 | ¿Tiene la persona los brazos levantados? | a | Un marcador o una superficie reconocida en la imagen |
| 2 | ¿Es un pulgar arriba? | b | El ángulo entre la cadera, la rodilla y el tobillo |
| 3 | ¿Dónde se dibuja la etiqueta del objeto? | c | El texto que ha reconocido el modelo de voz |
| 4 | ¿Está la rodilla doblada? | d | La posición de las muñecas respecto a los hombros, con el modelo de postura |
| | | e | La forma de la mano, con sus 21 puntos |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* El modelo de postura da 33 puntos del cuerpo, con los que se comparan posiciones, como la muñeca y el hombro, o se calculan ángulos, como el de la rodilla. La forma de la mano la da el reconocedor de gestos. La realidad aumentada necesita una referencia en la imagen para dibujar en el sitio correcto. *(En los apuntes: [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**97.** Una aplicación de escritorio que se maneje solo con gestos, sin teclado, es más accesible.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* No todo el mundo puede hacer gestos, y el reconocimiento se equivoca: siempre tiene que haber una **alternativa**, y todo debe poder hacerse **con el teclado**. *(En los apuntes: [UD4, apartado 6](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).)*

**98.** En un almacén ruidoso conviene usar órdenes de voz cortas, pocas y distintas entre sí, y pedir confirmación antes de eliminar.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **ruido** provoca errores de reconocimiento, y con pocas órdenes distintas es más fácil acertar. Antes de algo **irreversible**, se confirma diciendo cuál; si no entiende la respuesta, no hace nada. *(En los apuntes: [UD4, apartado 3](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#3-la-voz).)*

**99.** Une cada criterio de diseño de interfaces naturales con un ejemplo.

| | Criterio | | Ejemplo |
|---|---|---|---|
| 1 | Alternativa | a | Tras cada gesto, la barra de estado dice qué ha entendido la aplicación |
| 2 | Retroalimentación | b | Mantener el brazo levantado durante horas cansa |
| 3 | Privacidad | c | «¿Eliminar el registro "Exportar a CSV"? Di sí o no» (CSV, *Comma-Separated Values*: valores separados por comas) |
| 4 | Confirmación | d | Todo lo que se hace con gestos se puede hacer también con el teclado |
| | | e | La cámara solo se enciende al marcar una opción del menú |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **c**

*(En los apuntes: [UD4, apartado 6](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).)*

**100.** Une cada prueba con su tipo.

| | Prueba | | Tipo |
|---|---|---|---|
| 1 | Tras cambiar el orden de los parámetros del `Buscador`, se vuelven a pasar todas las pruebas | a | Unitaria |
| 2 | Se comprueba que `media([4, 2])` da 3, sin ventana ni base de datos | b | De integración |
| 3 | Se escribe un registro en la ventana y se comprueba que queda en la base de datos | c | De usabilidad |
| 4 | Una persona que no conoce la aplicación intenta añadir y eliminar un registro sin ayuda | d | De humo |
| | | e | De regresión |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* El tipo depende de **qué** se comprueba: una pieza sola (unitaria), varias piezas juntas (integración), que lo que funcionaba sigue funcionando tras un cambio (regresión) o que las personas consiguen usarla (usabilidad). *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*
