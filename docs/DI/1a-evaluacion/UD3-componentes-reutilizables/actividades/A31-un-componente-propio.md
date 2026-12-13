# DI · A31 · Un componente propio

**Para descargar:** el [proyecto terminado](A31-componentes.zip), con `main.py`, `ventana.py`, `ventana.ui`, `ui_ventana.py`, `campo_contador.py`, `interruptor.py` y `requirements.txt`, para compararlo con el propio al terminar.

## Introducción

Un **componente** es un control propio, hecho una vez y usado en cualquier ventana sin mirar cómo está hecho por dentro. Quien lo usa solo conoce su **API pública** (*Application Programming Interface*, interfaz de programación): sus **propiedades**, sus **métodos** y sus **señales**.

Un componente se crea de dos formas, y en esta actividad se hace uno de cada:

- **`CampoContador`, por composición:** junta dos controles de Qt, una caja de texto y, debajo, una etiqueta que cuenta los caracteres: «4/40».
- **`Interruptor`, por herencia:** es una `QLabel` que, además, se enciende y se apaga con el ratón o con la barra espaciadora: «○ Apagado» o «● Encendido».

El programa, `componentes`, es una ventana de prueba con los dos. El flujo, de principio a fin:

```text
campo_contador.py ──┐
interruptor.py ─────┴──import──→ ventana.py ──→ main.py ──python main.py──→ la ventana con los dos componentes
                                    ↑
ventana.ui ──pyside6-uic──→ ui_ventana.py   (paso 6: la ventana, dibujada en Qt Designer con Promote to)
```

La ventana nunca toca lo de dentro de un componente: le cambia una propiedad (`campo.maximo = 20`), llama a un método (`campo.limpiar()`) y se conecta a una señal (`campo.textoCambiado`).

Son seis pasos: el proyecto, el componente por composición, su API, el componente por herencia con el ratón, su teclado y su foco, y los dos en Qt Designer.

## Paso 1 · El proyecto y su entorno

**Qué se consigue.** La carpeta `C:\dam\di\componentes`, abierta en VS Code, con su entorno virtual y PySide6 instalado.

**Lo que hay que saber.**

- **PySide6** es la forma oficial de usar Qt desde Python; `PySide6-Essentials` trae sus módulos básicos y Qt Designer. [UD2, apartado 1](../../UD2-pyside6-y-qt-designer/apuntes.md#1-herramientas-y-librerías).
- El **entorno virtual**, `.venv`, guarda el Python y las librerías de este proyecto. Se crea una vez y se activa en cada terminal nueva: la línea empieza entonces por `(.venv)`.

**Qué hay que hacer.**

1. En una terminal **PowerShell**:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\componentes
   cd C:\dam\di\componentes
   code .
   ```

2. En VS Code, crea `requirements.txt` con esta línea:

   ```text
   PySide6-Essentials==6.12.*
   ```

3. En la terminal de VS Code (*Terminal > New Terminal*):

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

**Comprueba que…** la línea de la terminal empieza por `(.venv)` y `pip show PySide6-Essentials` dice `Version: 6.12…`.

**Si falla…** si al activar el entorno sale «la ejecución de scripts está deshabilitada», se permite una vez para tu usuario con `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y se vuelve a activar.

## Paso 2 · Un componente por composición

**Qué se consigue.** Con `python main.py`, una ventana titulada «Componentes» con una caja de texto y, debajo, «0/40». Al escribir, el contador sube, y la caja no admite más de 40 caracteres.

**Lo que hay que saber.**

- Un componente junta aspecto y comportamiento, y se usa sin saber cómo está hecho por dentro. [UD3, apartado 1](../apuntes.md#1-qué-es-un-componente-reutilizable).
- **Por composición:** la clase hereda de `QWidget`, que no añade nada, y dentro crea otros controles y los coordina. El `CampoContador` tiene un `QLineEdit` y una `QLabel`, una debajo de otra en un `QVBoxLayout`.
- **Lo interno empieza por `_`:** `_caja` y `_contador` no forman parte de la API. Quien usa el componente no los toca, y así se pueden cambiar sin romper las ventanas que lo usan.
- **Una conexión interna:** la señal `textChanged` de la caja llama a `_actualizar_contador`, que escribe en la etiqueta «longitud/máximo». `setMaxLength(40)` hace que la caja no admita más.
- **De arriba abajo:** `__init__` solo dice qué se hace, en orden (crear, colocar, conectar, actualizar), y cada método hace una de esas cosas.

**Qué hay que hacer.** Crea estos tres archivos en la carpeta del proyecto:

```python
# campo_contador.py: un componente por composición, una caja de texto y su contador
from PySide6.QtWidgets import QLabel, QLineEdit, QVBoxLayout, QWidget


class CampoContador(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._crear_piezas()
        self._colocar_piezas()
        self._conectar_piezas()
        self._actualizar_contador()

    def _crear_piezas(self):
        # Empiezan por _ porque son internas: quien usa el componente no las toca
        self._caja = QLineEdit()
        self._caja.setMaxLength(40)
        self._contador = QLabel()

    def _colocar_piezas(self):
        # La caja y, debajo, el contador. Sin márgenes: la ventana ya pone los suyos
        capa = QVBoxLayout(self)
        capa.setContentsMargins(0, 0, 0, 0)
        capa.addWidget(self._caja)
        capa.addWidget(self._contador)

    def _conectar_piezas(self):
        # Una conexión interna: cada vez que cambia el texto, se recuenta
        self._caja.textChanged.connect(self._actualizar_contador)

    def _actualizar_contador(self):
        self._contador.setText(f"{len(self._caja.text())}/{self._caja.maxLength()}")
```

```python
# ventana.py: una ventana de prueba que usa los componentes propios
from PySide6.QtWidgets import QVBoxLayout, QWidget

from campo_contador import CampoContador


class Ventana(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Componentes")
        self.resize(360, 200)
        self._crear_piezas()
        self._colocar_piezas()

    def _crear_piezas(self):
        # El componente se crea como cualquier control de Qt
        self.campo = CampoContador()

    def _colocar_piezas(self):
        capa = QVBoxLayout(self)
        capa.addWidget(self.campo)
        capa.addStretch()
```

```python
# main.py: el punto de entrada. Se ejecuta con «python main.py»
import sys

from PySide6.QtWidgets import QApplication

from ventana import Ventana


def main():
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

Después, en la terminal:

```powershell
python main.py
```

**Comprueba que…** la ventana «Componentes» muestra una caja vacía y, debajo, «0/40»; al escribir «Hola», el contador dice «4/40»; y si se sigue escribiendo, la caja se para en 40 caracteres y el contador dice «40/40».

## Paso 3 · Su API: propiedades, método y señal

**Qué se consigue.** La ventana usa el `CampoContador` solo por su API: lo limita a 20 caracteres con la propiedad `maximo`, el botón «Limpiar» llama a su método `limpiar()` y, con cada cambio, su señal `textoCambiado` hace que una etiqueta muestre el texto.

**Lo que hay que saber.**

- **La API pública** de un componente son sus propiedades (lo que se lee y se cambia), sus métodos (lo que sabe hacer) y sus señales (lo que avisa). [UD3, apartado 2](../apuntes.md#2-propiedades-métodos-y-señales-propias).
- **Una propiedad** se declara con `Property(tipo, getter, setter)` y se usa como un atributo: `campo.maximo = 20` ejecuta `_set_maximo(20)`, y leer `campo.maximo` ejecuta `_get_maximo()`. Así el componente controla cada cambio: aquí, además de cambiar el máximo, vuelve a escribir el contador. [Componentes: API pública, propiedades y señales propias](../apuntes.md#componentes-api-pública-propiedades-y-señales-propias).
- **Valores por defecto:** `maximo` vale 40 si nadie lo cambia (lo pone `_crear_piezas`), y `texto`, vacío.
- **La señal propia** se declara **en la clase**, fuera de los métodos: `textoCambiado = Signal(str)`. Se emite con `self.textoCambiado.emit(texto)`. Llega también cuando se cambia por código (`campo.texto = "Hola"`), en cadena: el setter hace `setText` en la caja, la caja emite `textChanged` y `_al_cambiar_texto` emite `textoCambiado`.
- **`parent` va primero** en `__init__`, como en todos los controles de Qt: así lo crea el código que genera Qt Designer, en el paso 6.

**Qué hay que hacer.** Cambia `campo_contador.py` y `ventana.py` por estos:

```python
# campo_contador.py: un componente por composición, una caja de texto y su contador
from PySide6.QtCore import Property, Signal
from PySide6.QtWidgets import QLabel, QLineEdit, QVBoxLayout, QWidget


class CampoContador(QWidget):
    # La señal propia se declara en la clase, no en __init__: así Qt la convierte
    # en una señal de verdad de cada CampoContador, con su connect y su emit
    textoCambiado = Signal(str)

    # parent va primero, como en todos los controles de Qt: así lo crea
    # el código que genera Qt Designer, CampoContador(padre)
    def __init__(self, parent=None):
        super().__init__(parent)
        self._crear_piezas()
        self._colocar_piezas()
        self._conectar_piezas()
        self._actualizar_contador()

    def _crear_piezas(self):
        # Empiezan por _ porque son internas: quien usa el componente no las toca
        self._caja = QLineEdit()
        self._caja.setMaxLength(40)     # el valor por defecto de la propiedad maximo
        self._contador = QLabel()

    def _colocar_piezas(self):
        # La caja y, debajo, el contador. Sin márgenes: la ventana ya pone los suyos
        capa = QVBoxLayout(self)
        capa.setContentsMargins(0, 0, 0, 0)
        capa.addWidget(self._caja)
        capa.addWidget(self._contador)

    def _conectar_piezas(self):
        self._caja.textChanged.connect(self._al_cambiar_texto)

    def _al_cambiar_texto(self, texto):
        self._actualizar_contador()
        # El componente reenvía el cambio con su propia señal: fuera no se sabe
        # que dentro hay un QLineEdit
        self.textoCambiado.emit(texto)

    def _actualizar_contador(self):
        self._contador.setText(f"{len(self._caja.text())}/{self._caja.maxLength()}")

    # ── El método público ────────────────────────────────────────────────
    def limpiar(self):
        self._caja.clear()
        self._caja.setFocus()

    # ── La propiedad «texto»: se usa como un atributo, campo.texto = "Hola" ──
    def _get_texto(self):
        return self._caja.text()

    def _set_texto(self, valor):
        self._caja.setText(valor)

    texto = Property(str, _get_texto, _set_texto, notify=textoCambiado)

    # ── La propiedad «maximo»: cuántos caracteres admite ─────────────────
    def _get_maximo(self):
        return self._caja.maxLength()

    def _set_maximo(self, valor):
        self._caja.setMaxLength(valor)
        self._actualizar_contador()

    maximo = Property(int, _get_maximo, _set_maximo)
```

```python
# ventana.py: una ventana de prueba que usa los componentes propios
from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from campo_contador import CampoContador


class Ventana(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Componentes")
        self.resize(360, 200)
        self._crear_piezas()
        self._colocar_piezas()
        self._conectar_piezas()

    def _crear_piezas(self):
        self.campo = CampoContador()
        self.campo.maximo = 20          # la propiedad, como un atributo
        self.btnLimpiar = QPushButton("&Limpiar")
        self.lblAviso = QLabel("Sin cambios")

    def _colocar_piezas(self):
        capa = QVBoxLayout(self)
        capa.addWidget(self.campo)
        capa.addWidget(self.btnLimpiar)
        capa.addWidget(self.lblAviso)
        capa.addStretch()

    def _conectar_piezas(self):
        # La ventana solo usa la API del componente: su señal y su método
        self.campo.textoCambiado.connect(self._mostrar_texto)
        self.btnLimpiar.clicked.connect(self.campo.limpiar)

    def _mostrar_texto(self, texto):
        self.lblAviso.setText(f"Texto: «{texto}»")
```

`main.py` no cambia. Ejecuta `python main.py`.

**Comprueba que…**

- al abrir, el contador dice «0/20» y la etiqueta de abajo, «Sin cambios»;
- al escribir «Hola», el contador dice «4/20» y la etiqueta, «Texto: «Hola»»; y la caja no admite más de 20 caracteres;
- «Limpiar» (o `Alt + L`) vacía la caja, el contador vuelve a «0/20», la etiqueta dice «Texto: «»» y el cursor vuelve a la caja, listo para escribir.

**Si falla…** `AttributeError: 'PySide6.QtCore.Signal' object has no attribute 'connect'` quiere decir que la señal se ha escrito dentro de `__init__` (`self.textoCambiado = Signal(str)`). Va en el cuerpo de la clase, como en el código de arriba.

## Paso 4 · Un componente por herencia y el ratón

**Qué se consigue.** Debajo de «Limpiar», el `Interruptor`: dice «○ Apagado» y, con un clic izquierdo, «● Encendido»; otro clic lo apaga. Con cada cambio, la etiqueta de abajo dice «Avisos activados» o «Avisos desactivados». El clic derecho no lo cambia.

**Lo que hay que saber.**

- **Por herencia:** `class Interruptor(QLabel)` **es** una `QLabel`. Tiene todo lo suyo sin escribirlo (`setText`, la alineación, el marco) y añade lo propio: su estado, su propiedad, su señal y cómo responde al ratón. `super().__init__(parent)` crea primero la parte de `QLabel`. [UD3, apartado 7](../apuntes.md#7-un-componente-por-herencia-selectornota).
- **Composición o herencia:** el `CampoContador` junta controles; el `Interruptor` amplía uno que ya existe. [UD3, apartado 1](../apuntes.md#1-qué-es-un-componente-reutilizable).
- **El estado y el dibujo, separados:** `_encendido` guarda el dato y `_dibujar()` pone el texto que le corresponde. Cada vez que cambia el dato, se dibuja: lo que se ve siempre coincide con él.
- **El setter avisa solo si cambia:** `interruptor.encendido = False`, si ya estaba apagado, termina con `return` y no emite nada.
- **El ratón:** el `Interruptor` no tiene botones dentro, así que no hay ninguna señal `clicked` que conectar. Redefine **`mousePressEvent`**, el método que Qt llama con cada pulsación sobre él: con el botón izquierdo, `alternar()`; con los demás, lo que haría una `QLabel` (`super()`). [UD3, apartado 9](../apuntes.md#9-el-ratón-con-un-manejador-de-evento-mousepressevent).

**Qué hay que hacer.** Crea `interruptor.py` y cambia `ventana.py` por este:

```python
# interruptor.py: un componente por herencia, una etiqueta que se enciende y se apaga
from PySide6.QtCore import Property, Qt, Signal
from PySide6.QtWidgets import QLabel


class Interruptor(QLabel):
    encendidoCambiado = Signal(bool)

    def __init__(self, parent=None):
        # Primero, la parte de QLabel: sin esta línea no sería un control válido
        super().__init__(parent)
        self._encendido = False         # el valor por defecto
        self._dibujar()

    # ── El método público ────────────────────────────────────────────────
    def alternar(self):
        self.encendido = not self._encendido

    # ── La propiedad «encendido» ─────────────────────────────────────────
    def _get_encendido(self):
        return self._encendido

    def _set_encendido(self, valor):
        if valor == self._encendido:
            return                      # sin cambios: no se avisa
        self._encendido = valor
        self._dibujar()
        self.encendidoCambiado.emit(valor)

    encendido = Property(bool, _get_encendido, _set_encendido, notify=encendidoCambiado)

    # ── El dibujo: lo que se ve siempre coincide con el dato ─────────────
    def _dibujar(self):
        # setText lo hereda de QLabel: no hay que escribirlo
        self.setText("● Encendido" if self._encendido else "○ Apagado")

    # ── El ratón: Qt llama a este método con cada pulsación sobre la etiqueta ──
    def mousePressEvent(self, evento):
        if evento.button() == Qt.MouseButton.LeftButton:
            self.alternar()
        else:
            super().mousePressEvent(evento)     # los demás botones, como en una QLabel
```

```python
# ventana.py: una ventana de prueba que usa los componentes propios
from PySide6.QtWidgets import QLabel, QPushButton, QVBoxLayout, QWidget

from campo_contador import CampoContador
from interruptor import Interruptor


class Ventana(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Componentes")
        self.resize(360, 200)
        self._crear_piezas()
        self._colocar_piezas()
        self._conectar_piezas()

    def _crear_piezas(self):
        self.campo = CampoContador()
        self.campo.maximo = 20          # la propiedad, como un atributo
        self.btnLimpiar = QPushButton("&Limpiar")
        self.interruptor = Interruptor()
        self.lblAviso = QLabel("Sin cambios")

    def _colocar_piezas(self):
        capa = QVBoxLayout(self)
        capa.addWidget(self.campo)
        capa.addWidget(self.btnLimpiar)
        capa.addWidget(self.interruptor)
        capa.addWidget(self.lblAviso)
        capa.addStretch()

    def _conectar_piezas(self):
        # La ventana solo usa la API de cada componente: sus señales y sus métodos
        self.campo.textoCambiado.connect(self._mostrar_texto)
        self.btnLimpiar.clicked.connect(self.campo.limpiar)
        self.interruptor.encendidoCambiado.connect(self._mostrar_interruptor)

    def _mostrar_texto(self, texto):
        self.lblAviso.setText(f"Texto: «{texto}»")

    def _mostrar_interruptor(self, encendido):
        self.lblAviso.setText("Avisos activados" if encendido else "Avisos desactivados")
```

Ejecuta `python main.py`.

**Comprueba que…** debajo de «Limpiar» se lee «○ Apagado»; un clic izquierdo encima lo cambia a «● Encendido» y la etiqueta de abajo dice «Avisos activados»; otro clic lo devuelve a «○ Apagado», con «Avisos desactivados»; y un clic derecho no cambia nada.

## Paso 5 · Teclado, foco y nombre accesible

**Qué se consigue.** El `Interruptor` se usa también sin ratón: `Tab` llega a él, que muestra un marco mientras tiene el foco, y la barra espaciadora lo enciende y lo apaga. Las demás teclas siguen su camino hacia la ventana. Y el lector de pantalla recibe su nombre, «Avisos», y su estado, «Apagado» o «Encendido».

**Lo que hay que saber.**

- **El teclado:** se redefine **`keyPressEvent`**, que Qt llama con cada tecla mientras el componente tiene el foco. La tecla propia, `Espacio` (la de las casillas de Qt), llama a `alternar()`; las demás se pasan a `super().keyPressEvent(evento)`, para que sigan hasta la ventana. [UD3, apartado 8](../apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio).
- **El foco:** una `QLabel` no lo recibe nunca. `setFocusPolicy(Qt.FocusPolicy.StrongFocus)` hace que llegue con `Tab` y con un clic. El orden de `Tab` es el orden en que se crean los controles: la caja, «Limpiar» y el interruptor.
- **El foco, visible:** `focusInEvent` pone un marco y `focusOutEvent` lo quita (una `QLabel` hereda de `QFrame`, así que tiene marco). Así se ve dónde está el teclado, como piden las pautas de accesibilidad.
- **Nombre y descripción accesibles:** el **nombre** («Avisos») lo pone la ventana, porque solo ella sabe qué enciende el interruptor; la **descripción** («Apagado» o «Encendido») la pone el componente, porque es su estado. [UD2, apartado 14](../../UD2-pyside6-y-qt-designer/apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).

**Qué hay que hacer.**

1. Cambia `interruptor.py` por este:

   ```python
   # interruptor.py: un componente por herencia, una etiqueta que se enciende y se apaga
   from PySide6.QtCore import Property, Qt, Signal
   from PySide6.QtWidgets import QFrame, QLabel


   class Interruptor(QLabel):
       encendidoCambiado = Signal(bool)

       def __init__(self, parent=None):
           # Primero, la parte de QLabel: sin esta línea no sería un control válido
           super().__init__(parent)
           # Una QLabel no recibe el foco; StrongFocus: se llega con Tab y con un clic
           self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
           self._encendido = False         # el valor por defecto
           self._dibujar()

       # ── El método público ────────────────────────────────────────────────
       def alternar(self):
           self.encendido = not self._encendido

       # ── La propiedad «encendido» ─────────────────────────────────────────
       def _get_encendido(self):
           return self._encendido

       def _set_encendido(self, valor):
           if valor == self._encendido:
               return                      # sin cambios: no se avisa
           self._encendido = valor
           self._dibujar()
           self.encendidoCambiado.emit(valor)

       encendido = Property(bool, _get_encendido, _set_encendido, notify=encendidoCambiado)

       # ── El dibujo: lo que se ve siempre coincide con el dato ─────────────
       def _dibujar(self):
           estado = "Encendido" if self._encendido else "Apagado"
           # setText lo hereda de QLabel: no hay que escribirlo
           self.setText(("● " if self._encendido else "○ ") + estado)
           # El estado, para el lector de pantalla. El nombre lo pone la ventana
           self.setAccessibleDescription(estado)

       # ── El ratón: Qt llama a este método con cada pulsación sobre la etiqueta ──
       def mousePressEvent(self, evento):
           if evento.button() == Qt.MouseButton.LeftButton:
               self.alternar()
           else:
               super().mousePressEvent(evento)     # los demás botones, como en una QLabel

       # ── El teclado: Qt llama a este método con cada tecla, si tiene el foco ──
       def keyPressEvent(self, evento):
           if evento.key() == Qt.Key.Key_Space:
               self.alternar()
           else:
               super().keyPressEvent(evento)       # las demás teclas siguen hacia la ventana

       # ── El foco: un marco mientras lo tiene, para que se vea dónde está el teclado ──
       def focusInEvent(self, evento):
           self.setFrameShape(QFrame.Shape.Box)    # QLabel hereda de QFrame: tiene marco
           super().focusInEvent(evento)

       def focusOutEvent(self, evento):
           self.setFrameShape(QFrame.Shape.NoFrame)
           super().focusOutEvent(evento)
   ```

2. En `ventana.py`, en `_crear_piezas`, añade el nombre accesible justo después de crear el interruptor:

   ```python
           self.interruptor = Interruptor()
           # El nombre accesible lo pone quien usa el componente: solo la ventana sabe qué enciende
           self.interruptor.setAccessibleName("Avisos")
   ```

3. Ejecuta `python main.py`.

**Comprueba que…**

- con el cursor en la caja, `Tab` pasa a «Limpiar» y después al interruptor, que se rodea con un marco; otro `Tab` vuelve a la caja y el marco desaparece;
- con el marco puesto, `Espacio` lo enciende y lo apaga, y la etiqueta de abajo cambia; una letra no lo cambia;
- un clic en el interruptor, además de cambiarlo, le da el foco: aparece el marco;
- el nombre y la descripción accesibles son los esperados. Con la ventana cerrada, esta orden escribe `Avisos Apagado`:

  ```powershell
  python -c "from PySide6.QtWidgets import QApplication; app = QApplication(); from ventana import Ventana; v = Ventana(); print(v.interruptor.accessibleName(), v.interruptor.accessibleDescription())"
  ```

## Paso 6 · Los componentes en Qt Designer con Promote to

**Qué se consigue.** La misma ventana, dibujada en Qt Designer: `ventana.ui` tiene los dos componentes, colocados con **Promote to**, y `ventana.py` ya no crea ninguna pieza: solo ajusta los componentes y conecta sus señales.

**Lo que hay que saber.**

- **Promote to.** Qt Designer solo conoce los controles de Qt. Para un componente propio se coloca el control del que hereda y se **promociona**: se le dice a Designer que, en el código generado, sea de la clase propia. La cabecera (*header file*), `campo_contador.h`, viene de C++; en Python solo da el nombre del módulo, y el código generado hace `from campo_contador import CampoContador`. [Usar un componente propio desde Qt Designer](../../UD2-pyside6-y-qt-designer/apuntes-ampliacion.md#2-usar-un-componente-propio-desde-qt-designer).
- **La clase base** es la clase de la que hereda el componente: un **Widget** para el `CampoContador` y un **Label** para el `Interruptor`. Designer enseña las propiedades de esa clase base; las propias (`maximo`) se ponen en `ventana.py`, después de `setupUi`. [UD3, apartado 10](../apuntes.md#10-promocionar-un-control-con-texto-la-clase-base-y-retranslateui).
- **El Label del interruptor, sin texto.** `setupUi` crea el `Interruptor`, que se dibuja («○ Apagado»), y después `retranslateUi` pone los textos del diseño. Si el Label conserva «TextLabel», ese texto tapa el del componente.
- **El ciclo de Designer:** guardar el `.ui`, regenerar con `pyside6-uic` y ejecutar. `ui_ventana.py` no se edita a mano: se sobrescribe entero cada vez. [UD2, apartado 2](../../UD2-pyside6-y-qt-designer/apuntes.md#2-del-diseño-al-código).

**Qué hay que hacer.**

1. **Abre Qt Designer**, en la terminal de VS Code, con el entorno activado:

   ```powershell
   Start-Process .venv\Scripts\pyside6-designer.exe -WindowStyle Hidden
   ```

   Si Windows lo bloquea con «Una directiva de Control de aplicaciones bloqueó este archivo», los programas firmados están en `.venv\Lib\site-packages\PySide6`: Designer se abre con la primera orden y el código se genera con la segunda (en el punto 9).

   ```powershell
   & ".venv\Lib\site-packages\PySide6\designer.exe"
   & ".venv\Lib\site-packages\PySide6\uic.exe" -g python ventana.ui -o ui_ventana.py
   ```

2. En **New Form**, elige **Widget** y pulsa **Create**.
3. Desde **Widget Box**, arrastra al formulario, de arriba abajo: un **Widget** (*Containers*), un **Push Button** (*Buttons*) y dos **Label** (*Display Widgets*).
4. Haz clic en una zona vacía del formulario → clic derecho → *Lay out* → **Lay Out Vertically**.
5. Cambia estas propiedades en el *Property Editor* (selecciona cada control en el formulario o en el *Object Inspector*):

   | Control | `objectName` | Otras propiedades |
   |---|---|---|
   | El formulario | `Ventana` | `windowTitle`: `Componentes`; `geometry`: ancho 360 y alto 200 |
   | Widget | `campo` | — |
   | Push Button | `btnLimpiar` | `text`: `&Limpiar` |
   | Primer Label | `interruptor` | `text`: sin texto. Pulsa la flecha roja de la derecha de `text` (*Restore Default Value*), que lo devuelve a su valor por defecto, vacío |
   | Segundo Label | `lblAviso` | `text`: `Sin cambios` |

6. **Promociona el campo:** clic derecho sobre `campo` → **Promote to…**. *Base class name* ya dice `QWidget`. Escribe en *Promoted class name* `CampoContador` y, en *Header file*, `campo_contador.h` (Designer propone `campocontador.h`, sin guion bajo: cámbialo). Pulsa **Add** y después **Promote**.
7. **Promociona el interruptor:** clic derecho sobre `interruptor` → **Promote to…**. *Base class name* dice `QLabel`. *Promoted class name*: `Interruptor`; *Header file*: `interruptor.h`. **Add** y **Promote**.
8. Guarda con *File* → **Save As…**, en la carpeta del proyecto, con el nombre `ventana.ui`.
9. Genera el código, en la terminal:

   ```powershell
   pyside6-uic ventana.ui -o ui_ventana.py
   ```

10. Cambia `ventana.py` por este y ejecuta `python main.py`:

    ```python
    # ventana.py: la ventana, diseñada en Qt Designer (ventana.ui → ui_ventana.py)
    from PySide6.QtWidgets import QWidget

    from ui_ventana import Ui_Ventana


    class Ventana(QWidget):
        def __init__(self):
            super().__init__()
            # setupUi crea todas las piezas, también los dos componentes promocionados
            self.ui = Ui_Ventana()
            self.ui.setupUi(self)
            self._ajustar_componentes()
            self._conectar_piezas()

        def _ajustar_componentes(self):
            # Las propiedades propias no salen en Qt Designer: se ponen aquí
            self.ui.campo.maximo = 20
            # El nombre accesible lo pone quien usa el componente: solo la ventana sabe qué enciende
            self.ui.interruptor.setAccessibleName("Avisos")

        def _conectar_piezas(self):
            # La ventana solo usa la API de cada componente: sus señales y sus métodos
            self.ui.campo.textoCambiado.connect(self._mostrar_texto)
            self.ui.btnLimpiar.clicked.connect(self.ui.campo.limpiar)
            self.ui.interruptor.encendidoCambiado.connect(self._mostrar_interruptor)

        def _mostrar_texto(self, texto):
            self.ui.lblAviso.setText(f"Texto: «{texto}»")

        def _mostrar_interruptor(self, encendido):
            self.ui.lblAviso.setText("Avisos activados" if encendido else "Avisos desactivados")
    ```

**Comprueba que…**

- en Qt Designer, el *Object Inspector* da `campo` de clase `CampoContador` e `interruptor` de clase `Interruptor`; el campo se ve como un recuadro vacío, porque Designer no sabe dibujarlo;
- `ui_ventana.py` tiene `from campo_contador import CampoContador`, `from interruptor import Interruptor`, `self.campo = CampoContador(Ventana)` y `self.interruptor = Interruptor(Ventana)`, y **ninguna** línea `self.interruptor.setText`;
- al ejecutar, la ventana hace lo mismo que en el paso 5: «0/20», «Limpiar», «○ Apagado», el clic, `Tab` y `Espacio`.

**Si falla…** si al ejecutar el interruptor dice «TextLabel» hasta el primer clic, el Label conserva su texto: vuelve al punto 5, devuelve `text` a su valor por defecto, guarda y regenera.

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `ModuleNotFoundError: No module named 'PySide6'` | El entorno no está activado en esa terminal: `.venv\Scripts\Activate.ps1`, desde la carpeta del proyecto |
| `AttributeError: 'PySide6.QtCore.Signal' object has no attribute 'connect'` | La señal está dentro de `__init__`: se declara en el cuerpo de la clase |
| El contador no cambia al escribir | Falta la conexión interna de `_conectar_piezas`, o se conecta a otro método |
| El interruptor no recibe el foco con `Tab` | Falta `setFocusPolicy(Qt.FocusPolicy.StrongFocus)` en su `__init__` |
| `Espacio` no hace nada | El interruptor no tiene el foco (no hay marco): `Tab` hasta él o un clic encima |
| `ModuleNotFoundError: No module named 'campocontador'` | La cabecera de la promoción es `campocontador.h`: en Designer, *Edit* → **Promoted Widgets…**, corrige la cabecera a `campo_contador.h`, guarda y regenera |
| El interruptor dice «TextLabel» | El Label conserva su texto: `text` a su valor por defecto, guardar y regenerar |
| Los cambios de Designer no se ven al ejecutar | Falta guardar el `.ui` o regenerar con `pyside6-uic` |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\componentes` tiene `main.py`, `ventana.py`, `ventana.ui`, `ui_ventana.py`, `campo_contador.py`, `interruptor.py`, `requirements.txt` y la carpeta `.venv` |
| 2 | `python main.py` abre la ventana «Componentes» con el campo, «Limpiar», el interruptor y la etiqueta «Sin cambios» |
| 3 | El contador empieza en «0/20», sube al escribir y la caja no admite más de 20 caracteres |
| 4 | Cada cambio del texto aparece en la etiqueta de abajo, «Texto: «…»» |
| 5 | «Limpiar» vacía la caja, deja el contador en «0/20» y devuelve el cursor a la caja |
| 6 | Un clic izquierdo en el interruptor lo alterna entre «○ Apagado» y «● Encendido», y la etiqueta dice «Avisos activados» o «Avisos desactivados»; el derecho no lo cambia |
| 7 | `Tab` llega al interruptor, que muestra un marco mientras tiene el foco, y `Espacio` lo alterna |
| 8 | El interruptor tiene el nombre accesible «Avisos» y la descripción accesible de su estado |
| 9 | `ui_ventana.py` importa `CampoContador` e `Interruptor`, los crea con la ventana como padre y no cambia el texto del interruptor |

## Hazlo tú

Añade al `CampoContador` una propiedad `ayuda` (`str`), el texto gris que se ve mientras la caja está vacía (en un `QLineEdit`, `placeholderText`), con valor por defecto vacío. Úsala en la ventana para que el campo diga «Escribe un asunto». ¿Por qué la ventana no debe hacer `self.ui.campo._caja.setPlaceholderText("Escribe un asunto")`, aunque también funcione?

<details>
<summary>Solución</summary>

Al final de la clase, en `campo_contador.py`:

```python
    # ── La propiedad «ayuda»: el texto gris de la caja vacía ─────────────
    def _get_ayuda(self):
        return self._caja.placeholderText()

    def _set_ayuda(self, valor):
        self._caja.setPlaceholderText(valor)

    ayuda = Property(str, _get_ayuda, _set_ayuda)
```

Y en `ventana.py`, en `_ajustar_componentes`:

```python
        self.ui.campo.ayuda = "Escribe un asunto"
```

El valor por defecto es vacío porque es el de `placeholderText` en un `QLineEdit` nuevo. La ventana no debe usar `_caja`: empieza por `_`, así que es interno y puede cambiar (otro control, otro nombre) sin aviso. Con la propiedad, el componente puede cambiar por dentro y la ventana sigue funcionando igual ([UD3, apartado 1](../apuntes.md#1-qué-es-un-componente-reutilizable)).

</details>

## Más práctica

Haz que el contador se ponga en rojo cuando quedan 5 caracteres o menos. ¿Hay que cambiar algo en `ventana.py`?

<details>
<summary>Solución</summary>

En `campo_contador.py`, `_actualizar_contador` queda así:

```python
    def _actualizar_contador(self):
        longitud = len(self._caja.text())
        maximo = self._caja.maxLength()
        self._contador.setText(f"{longitud}/{maximo}")
        # En rojo cuando quedan 5 o menos: un cambio interno, la ventana no se entera
        self._contador.setStyleSheet("color: red;" if maximo - longitud <= 5 else "")
```

Con el máximo de 20, el contador se pone rojo en «15/20». En `ventana.py` no cambia nada: el cambio es interno y la API (`texto`, `maximo`, `limpiar()` y `textoCambiado`) sigue igual. Por eso un componente se usa solo por su API ([UD2, apartado 15](../../UD2-pyside6-y-qt-designer/apuntes.md#15-hojas-de-estilo-qss) para las hojas de estilo).

</details>

## Para ampliar

- **Componentes de usuario**, en el libro de McGraw-Hill, unidad 4: un componente personalizado se crea derivando de un control existente (herencia) o agregando componentes (composición), se comunica con señales y se integra en Qt Designer con la promoción o con un *plugin*.
- **La promoción en Qt Designer**, en la documentación oficial de Qt, en inglés: [Using Custom Widgets with Qt Designer](https://doc.qt.io/qt-6/designer-using-custom-widgets.html), apartado «Promoting Widgets».
