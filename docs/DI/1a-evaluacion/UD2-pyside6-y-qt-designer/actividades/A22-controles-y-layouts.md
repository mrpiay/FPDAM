# DI · A22 · Controles y layouts: un formulario de inscripción

**Para descargar:** el [proyecto terminado](A22-inscripcion.zip), con `main.py`, `ventana.py` y `requirements.txt`, para compararlo con el propio al terminar.

## Introducción

**`inscripcion`** es una ventana con un formulario para apuntarse a un curso: nombre, ciclo, edad, fecha de inicio, turno, avisos, nivel, días y observaciones. No guarda nada; al pulsar «Resumen», escribe debajo lo que se ha elegido.

Lo importante no es el formulario, sino dos ideas de cualquier interfaz:

- **Cada dato, con su control.** Una edad se pide con un `QSpinBox` que no deja escribir letras ni un 200; un ciclo, con un `QComboBox` que no deja escribir otro. Un buen control impide el error antes de que ocurra.
- **Los layouts colocan los controles.** No se dan coordenadas: se dice «uno debajo de otro», «uno al lado de otro», «etiqueta y campo» o «en esta fila y esta columna», y el layout los recoloca cuando cambia el tamaño de la ventana.

El flujo, de principio a fin:

```text
crear_controles()   →  cada control, con sus límites (rango, opciones, fecha)
colocar_controles() →  los layouts, unos dentro de otros, dicen dónde va cada uno
conectar_senales()  →  qué pasa al mover el deslizador o pulsar un botón
mostrar_resumen()   →  se lee el valor de cada control con su método
```

Son cinco pasos: el formulario, las opciones, leer los controles, una rejilla y el espacio que sobra.

## Paso 1 · El proyecto y un formulario

**Qué se consigue.** La carpeta `C:\dam\di\inscripcion`, con su entorno virtual, y una ventana «Inscripción» con cuatro filas de etiqueta y campo: nombre, ciclo, edad y fecha de inicio.

**Lo que hay que saber.**

- **Elegir el control según el dato:** `QLineEdit` para un texto corto, `QComboBox` para uno de varios valores fijos, `QSpinBox` con `setRange` para un número con límites y `QDateEdit` para una fecha. [UD2, apartado 3](../apuntes.md#construir-la-interfaz-controles-layouts-qt-designer-y-hojas-de-estilo).
- **`QFormLayout`** coloca parejas de etiqueta y campo, con las etiquetas alineadas. `addRow("&Edad:", self.spin_edad)` crea la etiqueta y la une a su campo, su ***buddy***: `Alt + E` lleva el foco a la edad. [UD2, apartado 14](../apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).
- Un layout creado con la ventana como parámetro, `QFormLayout(self)`, es **el layout de la ventana**: ocupa toda la ventana y la recoloca al cambiar de tamaño.
- La ventana se reparte en métodos con nombre: `crear_controles` crea cada control y `colocar_controles`, los layouts. El `__init__` solo los llama, en orden.

**Qué hay que hacer.**

1. En una terminal PowerShell, crea la carpeta y ábrela en VS Code:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\inscripcion
   cd C:\dam\di\inscripcion
   code .
   ```

2. Crea `requirements.txt` con la línea `PySide6-Essentials==6.12.*` y, en la terminal de VS Code, el entorno, como en [A21, paso 1](A21-minidi-y-su-ejecutable.md#paso-1--el-proyecto-y-su-entorno):

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Crea `main.py`, igual que el de A21 salvo la clase de la ventana:

   ```python
   # main.py: el punto de entrada. Se ejecuta con «python main.py»
   import sys

   from PySide6.QtWidgets import QApplication

   from ventana import VentanaInscripcion


   def main():
       app = QApplication(sys.argv)
       ventana = VentanaInscripcion()
       ventana.show()
       sys.exit(app.exec())


   if __name__ == "__main__":
       main()
   ```

4. Crea `ventana.py`:

   ```python
   # ventana.py: la ventana de inscripción. Cada dato, con el control que le corresponde
   from PySide6.QtCore import QDate
   from PySide6.QtWidgets import QComboBox, QDateEdit, QFormLayout, QLineEdit, QSpinBox, QWidget


   class VentanaInscripcion(QWidget):
       def __init__(self):
           super().__init__()
           self.setWindowTitle("Inscripción")
           self.crear_controles()
           self.colocar_controles()

       def crear_controles(self):
           # Un texto corto: el nombre
           self.campo_nombre = QLineEdit()
           self.campo_nombre.setPlaceholderText("Nombre y apellidos")
           # Uno de varios valores fijos: el ciclo. No se puede escribir otro
           self.combo_ciclo = QComboBox()
           self.combo_ciclo.addItems(["DAM", "DAW", "ASIR"])
           # Un número con límites: la edad, de 16 a 99. No se puede escribir una letra ni un 200
           self.spin_edad = QSpinBox()
           self.spin_edad.setRange(16, 99)
           # Una fecha: hoy, para empezar, con un calendario desplegable
           self.fecha_inicio = QDateEdit(QDate.currentDate())
           self.fecha_inicio.setCalendarPopup(True)

       def colocar_controles(self):
           # Un QFormLayout: cada fila, una etiqueta y su campo. Con «self», es el layout de la ventana
           formulario = QFormLayout(self)
           # addRow crea la etiqueta y la une al campo: Alt + la letra con & lleva el foco a él
           formulario.addRow("&Nombre:", self.campo_nombre)
           formulario.addRow("&Ciclo:", self.combo_ciclo)
           formulario.addRow("&Edad:", self.spin_edad)
           formulario.addRow("&Fecha de inicio:", self.fecha_inicio)
   ```

5. Ejecuta `python main.py`.

**Comprueba que…**

- Sale la ventana «Inscripción» con cuatro filas, y las etiquetas, alineadas a la izquierda de sus campos, con una letra subrayada al pulsar `Alt`.
- El nombre muestra en gris «Nombre y apellidos» mientras está vacío.
- El ciclo solo deja elegir DAM, DAW o ASIR.
- La edad empieza en 16; con las flechas no baja de 16 ni sube de 99, y no deja escribir letras. Al escribir `200`, se queda en un valor de dos cifras.
- La fecha es la de hoy, y la flecha de la derecha abre un calendario.
- `Alt + E` lleva el cursor a la edad, y `Alt + N`, al nombre.

**Si falla…** si `Alt + E` no hace nada, la `&` falta en el texto de `addRow` o está delante de otra letra.

## Paso 2 · Casillas, botones de opción y un deslizador

**Qué se consigue.** Debajo de la fecha, un recuadro «Turno» con dos botones de opción, Mañana y Tarde, una casilla «Quiero recibir avisos» y un deslizador del 1 al 5 con el número elegido a su lado.

**Lo que hay que saber.**

- **`QRadioButton`**: una opción entre varias. Los que tienen el mismo widget padre se excluyen: al marcar uno, se desmarca el otro. Por eso van juntos dentro de un **`QGroupBox`**, un recuadro con título. **`QCheckBox`**: un sí o un no, independiente de los demás. **`QSlider`**: un valor en una escala corta, con `setRange`. [UD2, apartado 22](../apuntes.md#22-elegir-entre-opciones-casillas-botones-de-opción-y-deslizador).
- **Un layout dentro de otro.** El `QGroupBox` tiene su propio layout, un `QHBoxLayout` (uno al lado de otro), y el recuadro entero va en una fila del formulario. `addRow` también admite un layout en lugar de un control: así van el deslizador y su número en la misma fila. [UD2, apartado 3](../apuntes.md#construir-la-interfaz-controles-layouts-qt-designer-y-hojas-de-estilo).
- **`addRow` con un solo control** lo pone en la fila entera, sin etiqueta.
- **Una señal conectada al método de otro control.** `valueChanged` del deslizador envía el valor nuevo, un número; `setNum` de la etiqueta recibe un número y lo escribe. Se conectan directamente, sin un método propio en medio. [UD2, apartado 4](../apuntes.md#4-señales-y-slots).

**Qué hay que hacer.** En `ventana.py`:

1. Amplía el `import` de `QtCore` con `Qt`, y el de `QtWidgets` con los controles nuevos (en un `import` largo, los nombres van entre paréntesis y se pueden repartir en varias líneas):

   ```python
   from PySide6.QtCore import QDate, Qt
   from PySide6.QtWidgets import (
       QCheckBox, QComboBox, QDateEdit, QFormLayout, QGroupBox, QHBoxLayout, QLabel, QLineEdit,
       QRadioButton, QSlider, QSpinBox, QWidget,
   )
   ```

2. Al final del `__init__`, añade la llamada `self.conectar_senales()`.
3. Al final de `crear_controles`, añade los controles nuevos:

   ```python
           # Una opción entre dos: el turno. La de mañana, marcada al empezar
           self.opcion_manana = QRadioButton("&Mañana")
           self.opcion_tarde = QRadioButton("&Tarde")
           self.opcion_manana.setChecked(True)
           # Sí o no: los avisos
           self.casilla_avisos = QCheckBox("Quiero recibir &avisos")
           # Un valor en una escala corta, de 1 a 5, y una etiqueta que dice cuál es
           self.deslizador_nivel = QSlider(Qt.Orientation.Horizontal)
           self.deslizador_nivel.setRange(1, 5)
           self.etiqueta_nivel = QLabel("1")
   ```

4. Al final de `colocar_controles`, las tres filas nuevas; y, detrás de `colocar_controles`, tres métodos nuevos:

   ```python
           # Con un solo control, addRow lo pone en la fila entera, sin etiqueta
           formulario.addRow(self.crear_grupo_turno())
           formulario.addRow(self.casilla_avisos)
           # En lugar de un control, un layout: el deslizador y su número, uno al lado del otro
           formulario.addRow("Nivel de programación:", self.crear_fila_nivel())

       def crear_grupo_turno(self):
           # Los dos botones de opción, dentro del mismo recuadro: al marcar uno, se desmarca el otro
           grupo = QGroupBox("Turno")
           fila = QHBoxLayout(grupo)
           fila.addWidget(self.opcion_manana)
           fila.addWidget(self.opcion_tarde)
           return grupo

       def crear_fila_nivel(self):
           fila = QHBoxLayout()
           fila.addWidget(self.deslizador_nivel)
           fila.addWidget(self.etiqueta_nivel)
           return fila

       def conectar_senales(self):
           # Cada vez que se mueve el deslizador, su valor (un número) va a la etiqueta
           self.deslizador_nivel.valueChanged.connect(self.etiqueta_nivel.setNum)
   ```

5. Cierra la ventana anterior y ejecuta `python main.py`.

**Comprueba que…**

- Mañana sale marcada; al pulsar Tarde, Mañana se desmarca, y al volver a pulsar Tarde sigue marcada: un botón de opción no se desmarca solo.
- `Alt + M` marca Mañana, y `Alt + T`, Tarde.
- La casilla de avisos se marca y se desmarca con cada clic.
- Al mover el deslizador, el número de su derecha cambia de 1 a 5. Con el foco en él, las flechas lo mueven de uno en uno, `Fin` lo lleva al 5 y no pasa de ahí.

## Paso 3 · Leer los controles

**Qué se consigue.** Un botón «Resumen», a la derecha, y debajo una etiqueta que, al pulsarlo, dice todo lo elegido, por ejemplo: «Ana Pérez, 19 años, DAW, turno de tarde, desde el 15/09/2000. Nivel 4. Avisos: sí.»

**Lo que hay que saber.**

- **Cada control da su valor con su método:** `text()` en un `QLineEdit`, `currentText()` en un `QComboBox`, `value()` en un `QSpinBox` y en un `QSlider`, `date()` en un `QDateEdit` (y `toString("dd/MM/yyyy")` lo convierte en texto) e `isChecked()` en una casilla o un botón de opción. [UD2, apartado 22](../apuntes.md#22-elegir-entre-opciones-casillas-botones-de-opción-y-deslizador).
- **El layout de la ventana pasa a ser un `QVBoxLayout`**, uno debajo de otro: el formulario, la fila del botón y el resumen. Una ventana tiene un solo layout propio; los demás van dentro de él con `addLayout` (un layout) o `addWidget` (un control). Por eso el formulario ya no se crea con `self`. [UD2, apartado 3](../apuntes.md#construir-la-interfaz-controles-layouts-qt-designer-y-hojas-de-estilo).
- **`addStretch()`** añade un espacio elástico que ocupa lo que sobra: delante del botón, en un `QHBoxLayout`, lo empuja a la derecha.
- `setWordWrap(True)` deja que el texto de una etiqueta ocupe varias líneas cuando no cabe en una.

**Qué hay que hacer.** En `ventana.py`:

1. Añade al `import` de `QtWidgets` `QPushButton` y `QVBoxLayout`.
2. Al final de `crear_controles`:

   ```python
           # El botón que lee todos los controles, y la etiqueta donde se escribe lo leído
           self.boton_resumen = QPushButton("&Resumen")
           self.etiqueta_resumen = QLabel()
           self.etiqueta_resumen.setWordWrap(True)
   ```

3. Sustituye el método `colocar_controles` entero por estos dos, `colocar_controles` y `crear_formulario`. El formulario es el de antes, pero se crea sin `self` y se devuelve:

   ```python
       def colocar_controles(self):
           # El layout de la ventana: en vertical, el formulario, los botones y el resumen
           principal = QVBoxLayout(self)
           principal.addLayout(self.crear_formulario())
           principal.addLayout(self.crear_fila_botones())
           principal.addWidget(self.etiqueta_resumen)

       def crear_formulario(self):
           # Un QFormLayout: cada fila, una etiqueta y su campo
           formulario = QFormLayout()
           # addRow crea la etiqueta y la une al campo: Alt + la letra con & lleva el foco a él
           formulario.addRow("&Nombre:", self.campo_nombre)
           formulario.addRow("&Ciclo:", self.combo_ciclo)
           formulario.addRow("&Edad:", self.spin_edad)
           formulario.addRow("&Fecha de inicio:", self.fecha_inicio)
           # Con un solo control, addRow lo pone en la fila entera, sin etiqueta
           formulario.addRow(self.crear_grupo_turno())
           formulario.addRow(self.casilla_avisos)
           # En lugar de un control, un layout: el deslizador y su número, uno al lado del otro
           formulario.addRow("Nivel de programación:", self.crear_fila_nivel())
           return formulario
   ```

4. Detrás de `crear_fila_nivel`, el método de la fila del botón:

   ```python
       def crear_fila_botones(self):
           # El espacio elástico ocupa lo que sobra a la izquierda y empuja el botón a la derecha
           fila = QHBoxLayout()
           fila.addStretch()
           fila.addWidget(self.boton_resumen)
           return fila
   ```

5. En `conectar_senales`, la conexión del botón; y, al final de la clase, el método que lee los controles:

   ```python
           self.boton_resumen.clicked.connect(self.mostrar_resumen)

       def mostrar_resumen(self):
           # Cada control da su valor con su propio método
           nombre = self.campo_nombre.text().strip()
           ciclo = self.combo_ciclo.currentText()
           edad = self.spin_edad.value()
           fecha = self.fecha_inicio.date().toString("dd/MM/yyyy")
           turno = "mañana" if self.opcion_manana.isChecked() else "tarde"
           avisos = "sí" if self.casilla_avisos.isChecked() else "no"
           nivel = self.deslizador_nivel.value()
           self.etiqueta_resumen.setText(
               f"{nombre}, {edad} años, {ciclo}, turno de {turno}, desde el {fecha}. "
               f"Nivel {nivel}. Avisos: {avisos}."
           )
   ```

   `"mañana" if … else "tarde"` es una **expresión condicional**: vale el primer texto si la condición se cumple, y el segundo si no.

**Comprueba que…**

- «Resumen» está abajo a la derecha, y sigue a la derecha al hacer la ventana más ancha.
- Con el nombre «Ana Pérez», DAW, 19 años, el 15/09/2000, turno de tarde, avisos y nivel 4, al pulsar «Resumen» (o `Alt + R`) sale «Ana Pérez, 19 años, DAW, turno de tarde, desde el 15/09/2000. Nivel 4. Avisos: sí.»
- Con espacios delante o detrás del nombre, el resumen sale sin ellos: los quita `strip()`.

## Paso 4 · Una rejilla

**Qué se consigue.** Un recuadro «Días» con una casilla por día, de lunes a viernes, en dos filas, y debajo un botón «Todos los días» que ocupa todo el ancho y las marca todas. El resumen termina con los días marcados.

**Lo que hay que saber.**

- **`QGridLayout`** coloca cada control en una celda: `addWidget(control, fila, columna)`, contando desde 0. Con dos números más, `addWidget(control, fila, columna, filas, columnas)`, el control ocupa varias celdas: es lo que hace el botón, en 1 fila y 3 columnas. [UD2, apartado 21](../apuntes.md#21-rejillas-y-espacio-que-sobra-qgridlayout-stretch-y-sizepolicy).
- **Una lista de controles.** Las cinco casillas se guardan en una lista, `self.casillas_dias`, y se recorren con un `for` para marcarlas o para leerlas. `[QCheckBox(dia) for dia in DIAS]` crea una casilla por cada texto de `DIAS`.
- `", ".join(…)` junta textos separándolos con una coma: aquí, los de las casillas marcadas.

**Qué hay que hacer.** En `ventana.py`:

1. Añade `QGridLayout` al `import` de `QtWidgets` y, entre los `import` y la clase, la lista de los días:

   ```python
   DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]
   ```

2. En `crear_controles`, detrás de `self.etiqueta_nivel`:

   ```python
           # Varios sí o no: una casilla por día, en una lista, y un botón que las marca todas
           self.casillas_dias = [QCheckBox(dia) for dia in DIAS]
           self.boton_todos = QPushButton("To&dos los días")
   ```

3. En `colocar_controles`, detrás de la línea del formulario, el recuadro de los días; y, detrás de `crear_fila_nivel`, su método:

   ```python
           principal.addWidget(self.crear_grupo_dias())
   ```

   ```python
       def crear_grupo_dias(self):
           # Una rejilla: cada control, en su fila y su columna (se cuentan desde 0)
           grupo = QGroupBox("Días")
           rejilla = QGridLayout(grupo)
           rejilla.addWidget(self.casillas_dias[0], 0, 0)  # Lunes: fila 0, columna 0
           rejilla.addWidget(self.casillas_dias[1], 0, 1)  # Martes: fila 0, columna 1
           rejilla.addWidget(self.casillas_dias[2], 0, 2)  # Miércoles: fila 0, columna 2
           rejilla.addWidget(self.casillas_dias[3], 1, 0)  # Jueves: fila 1, columna 0
           rejilla.addWidget(self.casillas_dias[4], 1, 1)  # Viernes: fila 1, columna 1
           # El botón, en la fila 2 desde la columna 0, ocupa 1 fila y 3 columnas: todo el ancho
           rejilla.addWidget(self.boton_todos, 2, 0, 1, 3)
           return grupo
   ```

4. En `conectar_senales`, la conexión del botón y, detrás, su método:

   ```python
           self.boton_todos.clicked.connect(self.marcar_todos)

       def marcar_todos(self):
           for casilla in self.casillas_dias:
               casilla.setChecked(True)
   ```

5. En `mostrar_resumen`, los días, antes de escribir el texto, y al final del texto:

   ```python
           # Los textos de las casillas marcadas, separados por comas
           dias = ", ".join(casilla.text() for casilla in self.casillas_dias if casilla.isChecked())
           self.etiqueta_resumen.setText(
               f"{nombre}, {edad} años, {ciclo}, turno de {turno}, desde el {fecha}. "
               f"Nivel {nivel}. Avisos: {avisos}. Días: {dias or 'ninguno'}."
           )
   ```

   `dias or 'ninguno'` vale `dias` si tiene algo, y «ninguno» si es un texto vacío.

**Comprueba que…**

- Lunes, Martes y Miércoles están en la primera fila; Jueves y Viernes, en la segunda, debajo de Lunes y Martes; y el botón, debajo, de lado a lado del recuadro.
- Sin ningún día marcado, el resumen termina en «Días: ninguno.».
- «Todos los días» marca las cinco casillas, y el resumen termina en «Días: Lunes, Martes, Miércoles, Jueves, Viernes.».

## Paso 5 · El espacio que sobra

**Qué se consigue.** Un campo «Observaciones», de varias líneas, que se queda con todo el alto que sobra al agrandar la ventana. Los demás controles conservan su alto.

**Lo que hay que saber.**

- **La política de tamaño (`sizePolicy`)** de cada control dice si puede crecer. Un `QLineEdit` o un botón tienen el alto fijo (`Fixed`); un `QTextEdit` puede crecer a lo ancho y a lo alto (`Expanding`). Se cambia con `setSizePolicy`. [UD2, apartado 21](../apuntes.md#21-rejillas-y-espacio-que-sobra-qgridlayout-stretch-y-sizepolicy).
- **El factor de estiramiento (*stretch*)**, el segundo parámetro de `addWidget(control, 1)`, dice qué parte del espacio que sobra se lleva cada control. Con un solo control con factor, se lo lleva entero.
- Sin nada que pueda crecer, el layout reparte el alto que sobra **entre** los controles, y se separan. Pruébalo antes de empezar: con el programa del paso 4, haz la ventana más alta.
- **`QTextEdit`** es un texto largo, de varias líneas. Con `setTabChangesFocus(True)`, `Tab` salta al siguiente control en lugar de escribir un tabulador.

**Qué hay que hacer.** En `ventana.py`:

1. Añade `QTextEdit` al `import` de `QtWidgets`.
2. En `crear_controles`, detrás del botón «Todos los días»:

   ```python
           # Un texto largo: las observaciones. Tab salta al control siguiente, en lugar de escribirse
           self.texto_observaciones = QTextEdit()
           self.texto_observaciones.setTabChangesFocus(True)
   ```

3. En `colocar_controles`, detrás de la línea de los días:

   ```python
           principal.addWidget(QLabel("Observaciones:"))
           # El 1 es el factor de estiramiento: el alto que sobra en la ventana es para este control
           principal.addWidget(self.texto_observaciones, 1)
   ```

**Comprueba que…**

- Al hacer la ventana 200 píxeles más alta, el campo «Observaciones» crece esos 200 píxeles, y el nombre, los recuadros y el botón «Resumen» siguen igual de altos y en su sitio.
- Al hacerla más ancha, crecen los cuatro campos del formulario y las observaciones, pero «Resumen» conserva su ancho, a la derecha.
- Con el foco en «Observaciones», `Tab` lleva al botón «Resumen» y no escribe nada.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| En la terminal sale `QLayout: Attempting to add QLayout "" to VentanaInscripcion "", which already has a layout` | Se ha creado con `self` un segundo layout: la ventana solo tiene uno | Solo el layout principal lleva `self`; los demás se crean sin parámetro y se meten con `addLayout` |
| `NameError: name 'QGridLayout' is not defined` (u otro control) | Falta en el `import` | Añádelo al `import` de `QtWidgets` |
| Los dos botones de opción se pueden marcar a la vez | Tienen distinto padre | Ponlos en el mismo `QGroupBox` |
| El número del deslizador no cambia | Falta la conexión, o el `__init__` no llama a `conectar_senales` | Revisa `conectar_senales` y el `__init__` |
| Al agrandar la ventana, los controles se separan | Ninguno puede crecer a lo alto | Un control `Expanding` con factor de estiramiento, o `addStretch()` al final |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\inscripcion` tiene `main.py`, `ventana.py`, `requirements.txt` y la carpeta `.venv` |
| 2 | La edad no baja de 16 ni sube de 99, el ciclo solo admite DAM, DAW o ASIR y la fecha abre un calendario |
| 3 | `Alt + N`, `Alt + E` y `Alt + F` llevan el foco al nombre, la edad y la fecha |
| 4 | Solo uno de los dos turnos está marcado a la vez |
| 5 | El número junto al deslizador cambia al moverlo, de 1 a 5 |
| 6 | Los días forman una rejilla de dos filas, y «Todos los días» ocupa todo el ancho y los marca todos |
| 7 | «Resumen» está a la derecha y escribe todo lo elegido, con los días |
| 8 | Al agrandar la ventana, solo crecen a lo alto las observaciones |

## Hazlo tú

Cambia el factor de estiramiento de las observaciones por un `0`, `principal.addWidget(self.texto_observaciones, 0)`, y agranda la ventana. ¿Siguen creciendo? Después quita el campo de observaciones y su etiqueta del layout (comenta esas dos líneas con `#`) y agranda otra vez. ¿Dónde va ahora el alto que sobra? ¿Qué línea, al final de `colocar_controles`, lo deja todo arriba?

<details>
<summary>Solución</summary>

Con factor 0, las observaciones **siguen creciendo**: su política de tamaño es `Expanding`, y es el único control que puede crecer a lo alto, así que el espacio que sobra es para él. El factor solo decide cuando hay **varios** controles que pueden crecer: el espacio se reparte en proporción a sus factores.

Sin las observaciones, nada puede crecer a lo alto, y el `QVBoxLayout` reparte el alto que sobra entre los controles: se separan, y el resumen queda flotando en medio. Con `principal.addStretch()` al final de `colocar_controles`, el espacio elástico se queda con lo que sobra, y todo queda arriba, junto ([UD2, apartado 21](../apuntes.md#21-rejillas-y-espacio-que-sobra-qgridlayout-stretch-y-sizepolicy)).

</details>

## Más práctica

Añade al formulario, detrás de la edad, una fila «Horas por semana» con un `QSpinBox` de 1 a 20 que empiece en 5, y haz que el resumen diga, detrás del ciclo, «5 h/semana».

<details>
<summary>Solución</summary>

En `crear_controles`:

```python
        # Un número con límites: las horas, de 1 a 20, 5 al empezar
        self.spin_horas = QSpinBox()
        self.spin_horas.setRange(1, 20)
        self.spin_horas.setValue(5)
```

En `crear_formulario`, detrás de la edad:

```python
        formulario.addRow("&Horas por semana:", self.spin_horas)
```

En `mostrar_resumen`, `horas = self.spin_horas.value()` y, en el texto, `{ciclo}, {horas} h/semana, turno de…`. `Alt + H` lleva a las horas: la `H` no la usa ningún otro atajo de la ventana.

</details>

## Para ampliar

- **Todos los layouts de Qt**, con dibujos, en la documentación oficial, en inglés: [Layout Management](https://doc.qt.io/qt-6/layout.html).
