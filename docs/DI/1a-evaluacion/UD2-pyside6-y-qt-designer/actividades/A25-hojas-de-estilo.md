# DI · A25 · Hojas de estilo: colores con contraste y estados

**Para descargar:** el [proyecto terminado](A25-colores.zip), con `main.py`, `ventana.py`, `estilos.py`, `contraste.py` y `requirements.txt`, para compararlo con el propio al terminar.

## Introducción

**`colores`** es una ventana pequeña: un campo «Nombre», una casilla «Permitir eliminar» y dos botones, «Guardar» y «Eliminar». «Eliminar» está desactivado hasta que se marca la casilla. La ventana no hace nada más: sirve para darle aspecto con una **hoja de estilo QSS** (*Qt Style Sheets*) y ver tres cosas:

- **los selectores**: a qué controles se aplica cada regla;
- **el contraste**: que cada texto se lea bien sobre su fondo, calculado con la fórmula de las WCAG (*Web Content Accessibility Guidelines*);
- **los estados**: que se note dónde está el ratón (`:hover`), dónde está el foco (`:focus`) y qué está desactivado (`:disabled`), y no solo por el color.

El flujo:

```text
estilos.py: ESTILO, un texto con las reglas
      │
      └──setStyleSheet(estilos.ESTILO) en la ventana──→ vale para ella y para todo lo que contiene
                                                        cada control usa las reglas que le tocan:
                                                        su clase, su objectName y su estado de ese momento
```

Son cuatro pasos: la ventana sin estilo, la hoja con sus selectores, el contraste y los estados.

## Paso 1 · El proyecto y la ventana sin estilo

**Qué se consigue.** La carpeta `C:\dam\di\colores`, con su entorno, y la ventana «Colores» con el aspecto de Windows: el campo, la casilla y los dos botones, con «Eliminar» desactivado hasta marcar la casilla.

**Lo que hay que saber.**

- La ventana es como las de A22: controles, un `QVBoxLayout` y, abajo, los botones a la derecha con `addStretch()`. [UD2, apartado 3](../apuntes.md#construir-la-interfaz-controles-layouts-qt-designer-y-hojas-de-estilo).
- **`toggled`** es la señal de una casilla al marcarse o desmarcarse, y envía `True` o `False`; **`setEnabled`** recibe `True` o `False`. Conectadas directamente, la casilla activa y desactiva el botón. [UD2, apartado 4](../apuntes.md#4-señales-y-slots).

**Qué hay que hacer.**

1. Crea la carpeta, ábrela en VS Code y prepara el entorno como en [A21, paso 1](A21-minidi-y-su-ejecutable.md#paso-1--el-proyecto-y-su-entorno), con `requirements.txt` con la línea `PySide6-Essentials==6.12.*`:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\colores
   cd C:\dam\di\colores
   code .
   ```

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Crea `main.py`:

   ```python
   # main.py: el punto de entrada. Se ejecuta con «python main.py»
   import sys

   from PySide6.QtWidgets import QApplication

   from ventana import VentanaColores


   def main():
       app = QApplication(sys.argv)
       ventana = VentanaColores()
       ventana.show()
       sys.exit(app.exec())


   if __name__ == "__main__":
       main()
   ```

3. Crea `ventana.py`:

   ```python
   # ventana.py: una ventana pequeña para ver lo que hace una hoja de estilo
   from PySide6.QtWidgets import QCheckBox, QHBoxLayout, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget


   class VentanaColores(QWidget):
       def __init__(self):
           super().__init__()
           self.setWindowTitle("Colores")
           self.crear_controles()
           self.colocar_controles()
           self.conectar_senales()

       def crear_controles(self):
           self.etiqueta_nombre = QLabel("&Nombre:")
           self.campo_nombre = QLineEdit()
           self.campo_nombre.setPlaceholderText("Escribe un nombre")
           self.etiqueta_nombre.setBuddy(self.campo_nombre)
           self.casilla_permitir = QCheckBox("&Permitir eliminar")
           self.boton_guardar = QPushButton("&Guardar")
           self.boton_eliminar = QPushButton("&Eliminar")
           # Desactivado hasta que se marque la casilla
           self.boton_eliminar.setEnabled(False)

       def colocar_controles(self):
           botones = QHBoxLayout()
           botones.addStretch()
           botones.addWidget(self.boton_guardar)
           botones.addWidget(self.boton_eliminar)
           principal = QVBoxLayout(self)
           principal.addWidget(self.etiqueta_nombre)
           principal.addWidget(self.campo_nombre)
           principal.addWidget(self.casilla_permitir)
           principal.addLayout(botones)

       def conectar_senales(self):
           # toggled envía True o False, y setEnabled lo recibe: la casilla activa o desactiva el botón
           self.casilla_permitir.toggled.connect(self.boton_eliminar.setEnabled)
   ```

4. Ejecuta `python main.py`.

**Comprueba que…** la ventana tiene los colores de Windows, «Eliminar» sale gris y no responde, y al marcar «Permitir eliminar» se activa; al desmarcarla, vuelve a desactivarse.

## Paso 2 · Una hoja de estilo: selectores

**Qué se consigue.** La ventana con sus propios colores: fondo gris muy claro, campo blanco con borde gris, «Guardar» azul y «Eliminar» rojo oscuro, los dos con el texto blanco.

**Lo que hay que saber.**

- **Una hoja de estilo** son **reglas**: el **selector** dice a qué controles se aplica y, entre llaves, las **propiedades** que cambia: `background-color` (fondo), `color` (texto), `border` (grosor, estilo y color del borde), `padding` (margen interior) y `placeholder-text-color` (el texto de ejemplo de un campo). Los colores van como `#rrggbb`. [UD2, apartado 15](../apuntes.md#15-hojas-de-estilo-qss).
- **Selectores:** el nombre de una clase, `QPushButton`, se aplica a todos los botones; **`#boton_eliminar`**, solo al control cuyo `objectName` es `boton_eliminar`, que se le da con `setObjectName`. `QWidget` se aplica a todos los controles, porque todos son `QWidget`.
- **`setStyleSheet`** en la ventana aplica la hoja a ella y a todo lo que contiene. La hoja va en su propio archivo, `estilos.py`, como un texto de varias líneas (`"""`): el aspecto, separado de la lógica.
- Una regla con `#` **pesa más** que una con el nombre de la clase, esté donde esté: «Eliminar» es rojo aunque también sea un `QPushButton`.

**Qué hay que hacer.**

1. Crea `estilos.py`:

   ```python
   # estilos.py: el aspecto de la ventana, en QSS. Cada regla: un selector y, entre llaves, sus propiedades.
   # Cada color de texto tiene al menos 4,5:1 de contraste con su fondo, y cada borde, al menos 3:1
   ESTILO = """
   QWidget {
       background-color: #f5f5f5;
       color: #1a1a1a;
   }
   QLineEdit {
       background-color: #ffffff;
       border: 1px solid #767676;
       padding: 4px;
       placeholder-text-color: #595959;
   }
   QPushButton {
       background-color: #1f5fbf;
       color: #ffffff;
       border: 2px solid #1f5fbf;
       padding: 6px 12px;
   }
   #boton_eliminar {
       background-color: #b3261e;
       border-color: #b3261e;
   }
   """
   ```

2. En `ventana.py`, debajo del `import` de PySide6, importa la hoja:

   ```python
   import estilos
   ```

3. En `crear_controles`, al final, el nombre de objeto del botón:

   ```python
           # El nombre de objeto: la regla #boton_eliminar de la hoja se aplica solo a este botón
           self.boton_eliminar.setObjectName("boton_eliminar")
   ```

4. Al final del `__init__`, la hoja:

   ```python
           # El aspecto: la hoja de estilo vale para la ventana y para todo lo que contiene
           self.setStyleSheet(estilos.ESTILO)
   ```

**Comprueba que…**

- La ventana es gris muy claro; el campo, blanco con un borde gris fino; «Guardar», azul con el texto blanco; y «Eliminar», rojo oscuro con el texto blanco.
- «Eliminar» es rojo **también cuando está desactivado**, igual que activado: con la hoja, el aspecto del estado desactivado se ha perdido, y no se distingue si se puede pulsar. Se arregla en el paso 4.

## Paso 3 · El contraste

**Qué se consigue.** El programa `contraste.py`, que calcula el contraste de cada pareja de colores de la hoja, y saber por qué «Eliminar» es `#b3261e` y no el rojo puro, `#ff0000`.

**Lo que hay que saber.**

- **El contraste** entre dos colores va de 1:1 (iguales) a 21:1 (negro sobre blanco). Las WCAG, nivel AA, piden **al menos 4,5:1** para el texto normal y **3:1** para los bordes y las marcas que hacen falta para usar un control. [UD1, apartado 3](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).
- **Se calcula con la luminancia** de cada color, de 0 (negro) a 1 (blanco): cada componente (rojo, verde y azul) se pasa a la escala de la luz y se suman con pesos, porque el ojo ve más claro el verde que el azul. El contraste es (la más clara + 0,05) / (la más oscura + 0,05). [UD2, apartado 15](../apuntes.md#15-hojas-de-estilo-qss).
- **`sys.argv`** es la lista de lo que se escribe detrás de `python contraste.py`: `sys.argv[1:]`, todo menos el nombre del programa. Cada argumento es una pareja `texto/fondo`, y `split("/")` la parte en dos.
- En PowerShell, cada pareja va entre comillas simples: sin ellas, el `#` empezaría un comentario.

**Qué hay que hacer.**

1. Crea `contraste.py`:

   ```python
   # contraste.py: el contraste entre dos colores, con la fórmula de las WCAG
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

2. Ejecútalo con las parejas de la hoja y con el rojo puro:

   ```powershell
   python contraste.py '#1a1a1a/#f5f5f5' '#ffffff/#1f5fbf' '#ffffff/#b3261e' '#767676/#ffffff' '#767676/#f5f5f5' '#ffffff/#ff0000'
   ```

**Comprueba que…** sale esto, y que cada línea corresponde a una regla de `estilos.py`:

```text
#1a1a1a sobre #f5f5f5: 15.96:1 -> AA para texto
#ffffff sobre #1f5fbf: 6.09:1 -> AA para texto
#ffffff sobre #b3261e: 6.54:1 -> AA para texto
#767676 sobre #ffffff: 4.54:1 -> AA para texto
#767676 sobre #f5f5f5: 4.17:1 -> solo bordes y controles (3:1)
#ffffff sobre #ff0000: 4.00:1 -> solo bordes y controles (3:1)
```

| Dónde | Texto o borde | Fondo | Contraste | Mínimo |
|---|---|---|---|---|
| Etiqueta y casilla | `#1a1a1a` | `#f5f5f5` (ventana) | 15,96:1 | 4,5:1 |
| «Guardar» | `#ffffff` | `#1f5fbf` | 6,09:1 | 4,5:1 |
| «Eliminar» | `#ffffff` | `#b3261e` | 6,54:1 | 4,5:1 |
| Borde del campo | `#767676` | `#ffffff` (campo) y `#f5f5f5` (ventana) | 4,54:1 y 4,17:1 | 3:1 |

El texto blanco sobre el rojo puro, `#ff0000`, se queda en 4,00:1: no llega a 4,5:1. Por eso «Eliminar» es un rojo más oscuro, `#b3261e`. `#767676` no valdría para un **texto** sobre `#f5f5f5` (4,17:1), pero sí para un **borde** (al menos 3:1).

## Paso 4 · Los estados: `:hover`, `:focus` y `:disabled`

**Qué se consigue.** Los botones se oscurecen al pasar el ratón; el control con el foco tiene un borde que se ve; y «Eliminar» desactivado es gris, con el texto gris oscuro y el **borde discontinuo**, así que se distingue también sin ver los colores.

**Lo que hay que saber.**

- **Un estado** va detrás del selector, con `:`: `QPushButton:hover` vale solo mientras el ratón está encima; `:focus`, mientras el control tiene el foco; `:disabled`, mientras está desactivado. Varios selectores, separados por comas, comparten la regla. [UD2, apartado 15](../apuntes.md#15-hojas-de-estilo-qss).
- **El peso de las reglas.** Una regla con `#` pesa más que una con la clase, aunque esta tenga un estado: `QPushButton:disabled` no puede con `#boton_eliminar`. Por eso cada estado del botón «Eliminar» se escribe también con su `#`: `QPushButton:disabled, #boton_eliminar:disabled`. Entre reglas que pesan lo mismo, gana la que va **después**: las de `:hover` van antes que las de `:focus` y `:disabled`, para no taparlas.
- **No solo el color.** Activado, el borde es continuo (`solid`); desactivado, discontinuo (`dashed`). Se distinguen aunque no se vea la diferencia de color. [UD1, apartado 3](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).
- Los colores nuevos también tienen su contraste: blanco sobre `#174a94`, 8,59:1; sobre `#8c1d18`, 9,11:1; `#595959` sobre `#ebebeb`, 5,88:1; y el borde del foco, `#1a1a1a` y `#1f5fbf`, más de 3:1 con su fondo.

**Qué hay que hacer.** En `estilos.py`, añade estas reglas al final de la hoja, delante de las `"""` que la cierran:

```css
QPushButton:hover {
    background-color: #174a94;
    border-color: #174a94;
}
#boton_eliminar:hover {
    background-color: #8c1d18;
    border-color: #8c1d18;
}
QLineEdit:focus {
    border: 2px solid #1f5fbf;
}
QPushButton:focus, #boton_eliminar:focus {
    border-color: #1a1a1a;
}
QPushButton:disabled, #boton_eliminar:disabled {
    background-color: #ebebeb;
    color: #595959;
    border: 2px dashed #595959;
}
```

Comprueba los contrastes nuevos:

```powershell
python contraste.py '#ffffff/#174a94' '#ffffff/#8c1d18' '#595959/#ebebeb' '#1f5fbf/#ffffff'
```

**Comprueba que…**

- Con la casilla desmarcada, «Eliminar» es gris claro, con el texto gris oscuro y el borde a rayas; al marcarla, vuelve a ser rojo con el borde continuo.
- Al pasar el ratón por «Guardar», se oscurece a `#174a94`; por «Eliminar» activado, a `#8c1d18`. Con «Eliminar» desactivado, pasar el ratón no lo cambia.
- Al recorrer la ventana con `Tab`, el campo tiene un borde azul más grueso, y cada botón, un borde casi negro: siempre se ve dónde está el foco.
- `contraste.py` da 8.59, 9.11, 5.88 y 6.09: todos AA.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| La hoja no cambia nada | Falta `self.setStyleSheet(estilos.ESTILO)`, o se ha escrito otro nombre de variable | Revisa el final del `__init__` y que `estilos.py` defina `ESTILO` |
| La hoja deja de aplicarse, entera o en parte, después de un cambio | Una llave sin cerrar o un `;` que falta: Qt no entiende la hoja, y en la terminal puede salir `Could not parse stylesheet of object VentanaColores` | Revisa las llaves y los `;` de lo último que se ha cambiado |
| «Eliminar» no es rojo | El `objectName` no coincide con el selector | `setObjectName("boton_eliminar")` y `#boton_eliminar`, iguales |
| «Eliminar» desactivado sigue rojo | La regla `:disabled` no lleva `#boton_eliminar:disabled` | Añade el selector con `#` a la regla |
| `contraste.py` no escribe nada | Faltan las comillas simples: PowerShell toma el `#` como comentario | `'#ffffff/#1f5fbf'`, entre comillas simples |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\colores` tiene `main.py`, `ventana.py`, `estilos.py`, `contraste.py`, `requirements.txt` y `.venv` |
| 2 | La hoja está en `estilos.py`, y `ventana.py` la aplica con `setStyleSheet` |
| 3 | «Guardar» es azul y «Eliminar», rojo oscuro, con el texto blanco |
| 4 | «Eliminar» desactivado es gris con el borde discontinuo, y activado, rojo con el borde continuo |
| 5 | Los botones se oscurecen al pasar el ratón |
| 6 | Con `Tab`, siempre se ve qué control tiene el foco |
| 7 | `contraste.py` da al menos 4,5:1 en todos los textos de la hoja y al menos 3:1 en los bordes |

## Hazlo tú

En `estilos.py`, cambia la última regla para que solo diga `QPushButton:disabled {`, sin `#boton_eliminar:disabled`. Ejecuta y desmarca la casilla. ¿Cómo se ve «Eliminar»? ¿Y «Guardar» si lo desactivas, cambiando en `crear_controles` `self.boton_guardar` para que empiece con `setEnabled(False)`? Explica la diferencia y deja la hoja como estaba.

<details>
<summary>Solución</summary>

«Eliminar» desactivado **sigue rojo**, con el texto blanco: la regla `#boton_eliminar` pesa más que `QPushButton:disabled`, aunque esta tenga un estado y vaya después. «Guardar» desactivado **sí** sale gris con el borde discontinuo: no tiene ninguna regla con `#` que pese más. Por eso los estados de un control con `#` se repiten con su `#`: `QPushButton:disabled, #boton_eliminar:disabled` ([UD2, apartado 15](../apuntes.md#15-hojas-de-estilo-qss)).

</details>

## Más práctica

Haz que la etiqueta «Nombre:» vaya en negrita y que el texto de la casilla sea azul, `#1f5fbf`, y comprueba con `contraste.py` que el azul sobre el fondo de la ventana llega a 4,5:1.

<details>
<summary>Solución</summary>

Al final de la hoja, delante de las `"""`:

```css
QLabel {
    font-weight: bold;
}
QCheckBox {
    color: #1f5fbf;
}
```

`python contraste.py '#1f5fbf/#f5f5f5'` da 5.59:1, AA para texto. La regla `QCheckBox` pesa más que `QWidget`, que va antes y es más general: las dos tienen solo una clase, pero `QCheckBox` va después.

</details>

## Para ampliar

- **Todas las propiedades y los estados de QSS**, en la documentación oficial de Qt, en inglés: [Qt Style Sheets Reference](https://doc.qt.io/qt-6/stylesheet-reference.html).
- **El comprobador de contraste de WebAIM**, para probar colores sin programar: [Contrast Checker](https://webaim.org/resources/contrastchecker/).
