# DI · A26 · Qt Designer: un conversor de temperaturas

**Para descargar:** el [proyecto terminado](A26-conversor.zip), con `conversor.ui`, `ui_conversor.py`, `ventana.py`, `main.py` y `requirements.txt`, para compararlo con el propio al terminar.

## Introducción

**`conversor`** pasa grados Celsius a Fahrenheit y, al final, también a Kelvin: un número, una lista desplegable, un botón «Convertir» y una etiqueta con el resultado. La ventana no se escribe en código, sino que se **dibuja en Qt Designer**, el editor visual de Qt, que viene con PySide6.

Qt Designer guarda el diseño en un archivo `.ui`; la aplicación no lo lee directamente, sino el código Python que genera **`pyside6-uic`** a partir de él. La lógica (qué pasa al pulsar el botón) va en una clase propia, en otro archivo, que no se regenera nunca.

El flujo, cada vez que se cambia algo:

```text
Qt Designer ──guardar──→ conversor.ui ──pyside6-uic──→ ui_conversor.py ──setupUi──→ ventana.py ──→ python main.py
 (se dibuja)              (XML)                         (generado: no se toca)       (la lógica)
```

Son seis pasos: el proyecto y Designer, los controles y sus layouts, el teclado, el `.ui` y el código generado, la lógica en su clase, y un cambio en el diseño sin perder lo propio.

## Paso 1 · El proyecto y Qt Designer

**Qué se consigue.** La carpeta `C:\dam\di\conversor`, con su entorno, Qt Designer abierto y un formulario vacío, «Conversor», guardado como `conversor.ui`.

**Lo que hay que saber.**

- **Qt Designer** se abre desde el entorno virtual: viene con PySide6. Tiene cuatro zonas: **Widget Box** (a la izquierda, los controles para arrastrar), **Object Inspector** (arriba a la derecha, el árbol de controles con su `objectName` y su clase), **Property Editor** (debajo, las propiedades del control seleccionado) y, abajo a la derecha, el **Action Editor** y el **Signal/Slot Editor**. [UD2, apartado 18](../apuntes.md#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones).
- **Un formulario** es la ventana que se diseña. *Widget* crea un `QWidget` vacío; *Main Window*, una `QMainWindow`; *Dialog…*, un `QDialog`. [UD2, apartado 2](../apuntes.md#2-del-diseño-al-código).
- El **`objectName`** de la ventana da nombre a la clase que generará `pyside6-uic`: `Conversor` → `Ui_Conversor`.

**Qué hay que hacer.**

1. Crea la carpeta, ábrela en VS Code y prepara el entorno como en [A21, paso 1](A21-minidi-y-su-ejecutable.md#paso-1--el-proyecto-y-su-entorno), con `requirements.txt` con la línea `PySide6-Essentials==6.12.*`:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\conversor
   cd C:\dam\di\conversor
   code .
   ```

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Abre Qt Designer, en la terminal de VS Code, con el entorno activado. `Start-Process` lo abre aparte y deja libre la terminal; `-WindowStyle Hidden` evita que se abra también una terminal vacía:

   ```powershell
   Start-Process .venv\Scripts\pyside6-designer.exe -WindowStyle Hidden
   ```

3. En **New Form**, elige **Widget** y pulsa **Create**.
4. Con la ventana seleccionada (clic en una zona vacía), cambia en el **Property Editor** (el filtro de arriba ayuda a encontrar cada propiedad; doble clic para cambiar un valor):
   - `objectName`: `Conversor`;
   - `geometry`: ancho 320 y alto 160;
   - `windowTitle`: `Conversor`.
5. Guarda con *File* → **Save As…**, en `C:\dam\di\conversor`, con el nombre `conversor.ui`. Deja Designer abierto.

**Comprueba que…** el *Object Inspector* muestra una sola fila, `Conversor` de clase `QWidget`; que *Form* → **Preview** (`Ctrl + R`) abre una ventana vacía titulada «Conversor»; y que en la carpeta del proyecto está `conversor.ui`.

**Si falla…** si Windows bloquea Designer con «Una directiva de Control de aplicaciones bloqueó este archivo», es que solo deja abrir programas firmados, y `.venv\Scripts\pyside6-designer.exe` es un acceso directo sin firmar que crea `pip`. Los programas firmados están en `.venv\Lib\site-packages\PySide6`: durante toda la actividad, Designer se abre con la primera orden y el código se genera con la segunda (el `&` hace falta porque la ruta va entre comillas):

```powershell
& ".venv\Lib\site-packages\PySide6\designer.exe"
& ".venv\Lib\site-packages\PySide6\uic.exe" -g python conversor.ui -o ui_conversor.py
```

## Paso 2 · Los controles, sus nombres y sus layouts

**Qué se consigue.** El formulario con una fila «Celsius:» y su número, debajo el botón «Convertir» y debajo la etiqueta «Sin calcular», colocados con layouts: al agrandar la vista previa, el número y el botón se estiran con ella.

**Lo que hay que saber.**

- **Los controles se arrastran** desde el *Widget Box*, por grupos: *Display Widgets* (`Label`), *Input Widgets* (`Double Spin Box`) y *Buttons* (`Push Button`). [UD2, apartado 18](../apuntes.md#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones).
- **El `objectName`** es el nombre con el que se usará el control desde el código, con un prefijo que dice qué es: `lbl` para una etiqueta, `spn` para un número, `btn` para un botón. Si se deja el que pone Designer (`doubleSpinBox`, `pushButton`), el código no sabrá qué es cada uno. [UD2, apartado 3](../apuntes.md#3-controles-propiedades-y-layouts).
- **Los layouts se ponen al final**: se seleccionan los controles que van juntos → clic derecho → *Lay out*. Una etiqueta y su campo, *Lay Out in a Form Layout*; y toda la ventana, con clic en una zona vacía → *Lay out* → *Lay Out Vertically*. Sin el layout de la ventana, los controles se quedan donde se soltaron y no se adaptan al tamaño.
- **`QDoubleSpinBox`** es un número con decimales y límites: `minimum`, `maximum`, `decimals` y `suffix`, el texto que va detrás del número.

**Qué hay que hacer.** En Qt Designer, en `conversor.ui`:

1. Arrastra a la ventana, de arriba abajo: un **Label** y, a su derecha, un **Double Spin Box**; debajo, un **Push Button**; y debajo, otro **Label**.
2. Selecciona cada control (en la ventana o en el *Object Inspector*) y cambia sus propiedades:

   | Control | `objectName` | Otras propiedades |
   |---|---|---|
   | Primer Label | `lblCelsius` | `text`: `&Celsius:` |
   | Double Spin Box | `spnCelsius` | `minimum`: `-273,15`; `maximum`: `1000,00`; `suffix`: ` °C` (con un espacio delante) |
   | Push Button | `btnConvertir` | `text`: `C&onvertir` |
   | Segundo Label | `lblResultado` | `text`: `Sin calcular` |

3. Selecciona `lblCelsius` y `spnCelsius` (clic en uno y `Ctrl` + clic en el otro) → clic derecho → *Lay out* → **Lay Out in a Form Layout**.
4. Haz clic en una zona vacía de la ventana → clic derecho → *Lay out* → **Lay Out Vertically**.
5. Guarda (`Ctrl + S`).

**Comprueba que…**

- El *Object Inspector* muestra este árbol (los layouts, con el nombre que les pone Designer):

  ```text
  Conversor               QWidget
  ├── formLayout          QFormLayout
  │   ├── lblCelsius      QLabel
  │   └── spnCelsius      QDoubleSpinBox
  ├── btnConvertir        QPushButton
  └── lblResultado        QLabel
  ```

- En la vista previa (`Ctrl + R`), el número no baja de −273,15 ni sube de 1000, y lleva « °C» detrás; al agrandar la ventana, el número y el botón se estiran.
- La etiqueta dice «&Celsius:», con la `&` a la vista: todavía no tiene *buddy*, y sin él la `&` no se convierte en atajo.

## Paso 3 · El teclado: *buddy* y orden de tabulación

**Qué se consigue.** «Celsius:» se ve con la C subrayada y `Alt + C` lleva el foco al número; `Tab` va del número al botón.

**Lo que hay que saber.**

- **El *buddy*** de una etiqueta es el control al que lleva su atajo. En Designer se une en el modo **Edit Buddies** (*Edit* → *Edit Buddies*), arrastrando de la etiqueta a su control; se vuelve al modo normal con *Edit* → *Edit Widgets* (`F3`). [UD2, apartado 14](../apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).
- **El orden de tabulación** se fija en el modo **Edit Tab Order**: se hace clic en los controles en el orden que seguirá `Tab`, y cada uno muestra su número. [UD2, apartado 18](../apuntes.md#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones).
- En el botón, `C&onvertir` hace que `Alt + O` lo pulse; la `C` ya es de «Celsius».

**Qué hay que hacer.** En Qt Designer:

1. *Edit* → **Edit Buddies**. Arrastra desde «&Celsius:» hasta el número: aparece una línea entre los dos, y la etiqueta pasa a «Celsius:».
2. *Edit* → **Edit Tab Order**. Haz clic en el número y después en el botón: muestran un 1 y un 2.
3. *Edit* → **Edit Widgets** (`F3`) y guarda (`Ctrl + S`).

**Comprueba que…** en la vista previa (`Ctrl + R`), la etiqueta dice «Celsius:» con la C subrayada (en Windows, se ve al pulsar `Alt`), `Alt + C` lleva el cursor al número y, desde el número, `Tab` lleva al botón.

## Paso 4 · El `.ui` es XML, y `pyside6-uic` lo convierte en Python

**Qué se consigue.** Ver qué hay dentro de `conversor.ui` y generar `ui_conversor.py`, la clase `Ui_Conversor` que crea la ventana.

**Lo que hay que saber.**

- **El `.ui` es un archivo XML** (*Extensible Markup Language*, texto con etiquetas): cada control es un `<widget>` con su clase y su nombre, cada propiedad cambiada es un `<property>` y cada layout es un `<layout>` con sus `<item>`. Solo lo lee Qt Designer. [UD2, apartado 26](../apuntes.md#26-el-archivo-ui-por-dentro-y-la-clase-propia).
- **`pyside6-uic conversor.ui -o ui_conversor.py`** genera una clase con dos métodos: `setupUi`, que crea cada control con su padre y su `objectName`, lo mete en su layout y une los *buddies* y el orden de tabulación; y `retranslateUi`, que pone los textos. [UD2, apartado 2](../apuntes.md#2-del-diseño-al-código).
- **`ui_conversor.py` no se edita nunca a mano**: se sobrescribe entero cada vez que se regenera. Lo dice su cabecera: *All changes made in this file will be lost when recompiling UI file!*

**Qué hay que hacer.**

1. Abre `conversor.ui` en VS Code (sin cambiar nada) y busca el número. Es así:

   ```xml
   <widget class="QDoubleSpinBox" name="spnCelsius">
    <property name="suffix">
     <string> °C</string>
    </property>
    <property name="minimum">
     <double>-273.149999999999977</double>
    </property>
    <property name="maximum">
     <double>1000.000000000000000</double>
    </property>
   </widget>
   ```

   Busca también `<property name="buddy">` y `<tabstops>`: son el paso 3.

2. Genera el código, en la terminal, con el entorno activado:

   ```powershell
   pyside6-uic conversor.ui -o ui_conversor.py
   ```

   Si va bien, no dice nada.

3. Abre `ui_conversor.py` y busca estas piezas:

   | Pieza | Qué hace |
   |---|---|
   | `class Ui_Conversor(object):` | La clase generada; el nombre sale del `objectName` de la ventana |
   | `self.spnCelsius = QDoubleSpinBox(Conversor)` | Crea el control con su padre, la ventana |
   | `self.spnCelsius.setMinimum(-273.149999999999977)` | Una propiedad cambiada en Designer, con su método |
   | `self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.spnCelsius)` | Lo mete en su sitio del layout: fila 0, columna del campo |
   | `self.lblCelsius.setBuddy(self.spnCelsius)` | El *buddy* del paso 3 |
   | `QWidget.setTabOrder(self.spnCelsius, self.btnConvertir)` | El orden de tabulación del paso 3 |
   | `def retranslateUi(self, Conversor):` | Pone los textos, aparte, para poder cambiar de idioma |

**Comprueba que…** `ui_conversor.py` empieza por la cabecera que avisa de que los cambios se pierden, y que cada `objectName` de la tabla del paso 2 aparece en él como `self.lblCelsius`, `self.spnCelsius`, `self.btnConvertir` y `self.lblResultado`.

## Paso 5 · La lógica, en su clase

**Qué se consigue.** `python main.py` abre el conversor: con 100 y «Convertir», la etiqueta dice «212.0 °F».

**Lo que hay que saber.**

- **La clase propia** hereda de la clase de Qt del formulario (`QWidget`), crea `self.ui = Ui_Conversor()` y llama a **`self.ui.setupUi(self)`**: desde ese momento, cada control está en `self.ui` con su `objectName`, `self.ui.spnCelsius`. [UD2, apartado 26](../apuntes.md#26-el-archivo-ui-por-dentro-y-la-clase-propia).
- **La lógica va aquí**: los `connect` y los métodos. `ventana.py` no se regenera nunca, así que se puede cambiar el diseño las veces que haga falta sin perderla. [UD2, apartado 3](../apuntes.md#construir-la-interfaz-controles-layouts-qt-designer-y-hojas-de-estilo).
- `value()` da el número del `QDoubleSpinBox`, ya como número con decimales (`float`). La fórmula: °F = °C × 9 / 5 + 32. `:.1f`, en la f-string, lo escribe con un decimal.

**Qué hay que hacer.**

1. Crea `ventana.py`:

   ```python
   # ventana.py: la lógica del conversor. El diseño está en conversor.ui (Qt Designer)
   from PySide6.QtWidgets import QWidget

   from ui_conversor import Ui_Conversor


   class VentanaConversor(QWidget):
       def __init__(self):
           super().__init__()
           # El diseño: setupUi crea en self.ui cada control, con su objectName
           self.ui = Ui_Conversor()
           self.ui.setupUi(self)
           # La lógica va aquí, y no en ui_conversor.py, que se regenera entero
           self.ui.btnConvertir.clicked.connect(self.convertir)

       def convertir(self):
           celsius = self.ui.spnCelsius.value()
           self.ui.lblResultado.setText(f"{celsius * 9 / 5 + 32:.1f} °F")
   ```

2. Crea `main.py`:

   ```python
   # main.py: el punto de entrada. Se ejecuta con «python main.py»
   import sys

   from PySide6.QtWidgets import QApplication

   from ventana import VentanaConversor


   def main():
       app = QApplication(sys.argv)
       ventana = VentanaConversor()
       ventana.show()
       sys.exit(app.exec())


   if __name__ == "__main__":
       main()
   ```

3. Ejecuta `python main.py`.

**Comprueba que…**

- La ventana es la de la vista previa de Designer, con «Sin calcular» debajo del botón.
- Con 100, «Convertir» escribe «212.0 °F»; con 0, «32.0 °F»; con −40, «-40.0 °F». `Alt + O` hace lo mismo que el botón.
- El número puede salir con coma decimal, «100,00 °C», según la configuración de Windows; el resultado sale con punto, porque lo escribe Python.

## Paso 6 · Cambiar el diseño sin perder lo propio

**Qué se consigue.** Una fila nueva, «Escala:», con una lista desplegable con Fahrenheit y Kelvin, añadida en Designer. Con Kelvin, 0 °C da «273.15 K». La lógica de `ventana.py` se amplía, pero no se pierde nada al regenerar.

**Lo que hay que saber.**

- **Para añadir un control a un layout** que ya existe, se arrastra hasta él: una línea azul (o un recuadro rojo, en un `QFormLayout`) marca dónde quedará. [UD2, apartado 18](../apuntes.md#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones).
- **Los elementos de un `QComboBox`** se escriben con doble clic en él: en el diálogo *Edit Combobox*, el botón **+** añade uno.
- **El orden de tabulación se revisa** después de añadir un control: el que se había fijado en el paso 3 no sabe nada del control nuevo.
- **Después de cada cambio en Designer:** guardar, **regenerar** con `pyside6-uic` y volver a ejecutar. `ventana.py` no se toca para cambiar el diseño, solo para la lógica nueva. [UD2, apartado 26](../apuntes.md#26-el-archivo-ui-por-dentro-y-la-clase-propia).

**Qué hay que hacer.**

1. En Qt Designer, arrastra un **Label** al formulario, justo debajo de «Celsius:», hasta que se marque una fila nueva en el layout; y un **Combo Box** (*Input Widgets*) a su derecha, en la misma fila.
2. Sus propiedades: el Label, `objectName` `lblEscala` y `text` `&Escala:`; el Combo Box, `objectName` `cmbEscala`. Doble clic en el Combo Box y, con **+**, dos elementos: `Fahrenheit` y `Kelvin`. **OK**.
3. *Edit* → **Edit Buddies**: arrastra de «&Escala:» a la lista. *Edit* → **Edit Tab Order**: clic en el número, la lista y el botón, por ese orden. *Edit* → **Edit Widgets** (`F3`) y guarda.
4. Regenera:

   ```powershell
   pyside6-uic conversor.ui -o ui_conversor.py
   ```

5. En `ventana.py`, cambia `convertir` para que mire la escala:

   ```python
       def convertir(self):
           celsius = self.ui.spnCelsius.value()
           if self.ui.cmbEscala.currentText() == "Kelvin":
               self.ui.lblResultado.setText(f"{celsius + 273.15:.2f} K")
           else:
               self.ui.lblResultado.setText(f"{celsius * 9 / 5 + 32:.1f} °F")
   ```

6. Ejecuta `python main.py`.

**Comprueba que…**

- La fila «Escala:» está entre «Celsius:» y el botón, con Fahrenheit elegido, y `Alt + E` lleva a la lista.
- Desde el número, `Tab` va a la lista y después al botón.
- Con 100 y Fahrenheit, «212.0 °F»; con 0 y Kelvin, «273.15 K»; con −273,15 y Kelvin, «0.00 K».
- **Lo escrito a mano en el código generado se pierde.** En `ui_conversor.py`, en `retranslateUi`, cambia `u"Sin calcular"` por `u"Pulsa el botón"` y ejecuta: la etiqueta dice «Pulsa el botón». Vuelve a regenerar con `pyside6-uic` y ejecuta: vuelve a decir «Sin calcular». En cambio, `convertir`, en `ventana.py`, sigue igual después de regenerar.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| `python main.py` no muestra el último cambio de Designer | No se ha guardado, o no se ha regenerado | `Ctrl + S` en Designer y `pyside6-uic conversor.ui -o ui_conversor.py` |
| `AttributeError: 'Ui_Conversor' object has no attribute 'spnCelsius'` | El `objectName` de un control no es el que usa `ventana.py` | Ponle en Designer el nombre de la tabla del paso 2, guarda y regenera |
| `ModuleNotFoundError: No module named 'ui_conversor'` | No se ha generado, o se generó en otra carpeta | Ejecuta `pyside6-uic` en la carpeta del proyecto |
| Los controles no se estiran al agrandar la ventana | Falta el layout de la ventana | Clic en una zona vacía → *Lay out* → *Lay Out Vertically* |
| La etiqueta enseña la `&` | No tiene *buddy* | *Edit Buddies* y arrastra de la etiqueta a su control |
| `Tab` salta del número al botón y la lista va la última | El orden de tabulación es el de antes de añadirla | *Edit Tab Order*, clic en el orden correcto, guarda y regenera |
| Un cambio hecho en `ui_conversor.py` ha desaparecido | Se ha regenerado | Los cambios del diseño, en Designer; la lógica, en `ventana.py` |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\conversor` tiene `conversor.ui`, `ui_conversor.py`, `ventana.py`, `main.py`, `requirements.txt` y `.venv` |
| 2 | Los controles se llaman `lblCelsius`, `spnCelsius`, `lblEscala`, `cmbEscala`, `btnConvertir` y `lblResultado` |
| 3 | La ventana usa layouts: el número, la lista y el botón se estiran al agrandarla |
| 4 | `Alt + C` y `Alt + E` llevan al número y a la lista, y `Tab` sigue el orden número, lista, botón |
| 5 | Con 100 y Fahrenheit sale «212.0 °F», y con 0 y Kelvin, «273.15 K» |
| 6 | `ui_conversor.py` no tiene nada escrito a mano: regenerarlo no cambia nada |
| 7 | La conexión del botón y `convertir` están en `ventana.py` |

## Hazlo tú

Haz, **en Qt Designer**, que el número no pase de 500 y empiece en 20. Después, regenera y busca en `ui_conversor.py` las líneas que lo hacen. ¿Qué pasa si se ejecuta `python main.py` sin regenerar?

<details>
<summary>Solución</summary>

En el *Property Editor* de `spnCelsius`: `maximum` 500 y `value` 20. Guarda y regenera; en `setupUi` aparecen:

```python
        self.spnCelsius.setMaximum(500.000000000000000)
        self.spnCelsius.setValue(20.000000000000000)
```

Sin regenerar, la aplicación sigue igual: lee `ui_conversor.py`, no `conversor.ui` ([UD2, apartado 2](../apuntes.md#2-del-diseño-al-código)).

</details>

## Más práctica

Añade, en Designer, un tercer elemento a la lista, `Rankine`, y haz que el conversor lo calcule: °R = °C × 9 / 5 + 491,67, con dos decimales y la unidad «°R».

<details>
<summary>Solución</summary>

En Designer, doble clic en la lista → **+** → `Rankine` → **OK**; guarda y regenera. En `ventana.py`:

```python
    def convertir(self):
        celsius = self.ui.spnCelsius.value()
        escala = self.ui.cmbEscala.currentText()
        if escala == "Kelvin":
            self.ui.lblResultado.setText(f"{celsius + 273.15:.2f} K")
        elif escala == "Rankine":
            self.ui.lblResultado.setText(f"{celsius * 9 / 5 + 491.67:.2f} °R")
        else:
            self.ui.lblResultado.setText(f"{celsius * 9 / 5 + 32:.1f} °F")
```

Con 0 °C, «491.67 °R». El diseño cambia en Designer, y la lógica, en `ventana.py`: cada cosa en su sitio.

</details>

## Para ampliar

- **El manual de Qt Designer**, en la documentación oficial, en inglés: [Qt Widgets Designer Manual](https://doc.qt.io/qt-6/qtdesigner-manual.html).
- **Usar un `.ui` desde Python**, en inglés: [Using .ui files from Designer or QtCreator with QUiLoader and pyside6-uic](https://doc.qt.io/qtforpython-6/tutorials/basictutorial/uifiles.html).
