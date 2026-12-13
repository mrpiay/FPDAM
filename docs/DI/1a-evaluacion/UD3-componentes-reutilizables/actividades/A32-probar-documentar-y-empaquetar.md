# DI · A32 · Probar, documentar y empaquetar un componente

**Para descargar:** el [proyecto de partida](A31-componentes.zip), que es el de A31 terminado, y el [proyecto terminado](A32-componentes.zip), con la carpeta `componentes` (los componentes, sus pruebas, su documentación y su paquete) y la carpeta `mensaje` (otro proyecto que los usa), para compararlos con los propios al terminar.

## Introducción

Esta actividad continúa con los dos componentes de [A31](A31-un-componente-propio.md), el `CampoContador` y el `Interruptor`, en la misma carpeta, `C:\dam\di\componentes`. Funcionan; lo que falta para que sean **reutilizables** de verdad es lo que permite usarlos con confianza en otros proyectos:

- **pruebas automáticas**, que dicen en un segundo si un cambio ha roto algo;
- **recordar su configuración** entre ejecuciones, con `QSettings`;
- **documentación**, para usarlos sin leer su código;
- un **paquete**, un archivo `.whl` que se instala con `pip` en cualquier otro proyecto.

El flujo, de principio a fin:

```text
campo_contador.py + interruptor.py
   ├──python -m pytest -v──→ 13 pruebas: dicen si algo se ha roto
   ├──help() y README.md───→ cómo se usan, sin leer el código
   └──python -m build──────→ dist\componentes_dam-0.1.0-py3-none-any.whl
                                   └──pip install──→ C:\dam\di\mensaje, otro proyecto que los usa

ventana.py ──QSettings──→ al volver a abrir, el texto y el interruptor siguen como se dejaron
```

Son seis pasos: las pruebas de cada componente, recordar el estado, la documentación, el paquete y su uso en otro proyecto.

## Paso 1 · Las pruebas del CampoContador

**Qué se consigue.** `test_campo_contador.py`, con seis pruebas automáticas del `CampoContador`, y `python -m pytest -v`, que las ejecuta y da `6 passed`.

**Lo que hay que saber.**

- **pytest** busca los archivos `test_*.py` y ejecuta sus funciones `test_*`. Cada **`assert`** es una comprobación: si es falsa, la prueba falla y pytest enseña qué esperaba y qué ha obtenido. [UD3, apartado 3](../apuntes.md#3-pruebas-unitarias).
- **`qtbot`** lo añade el plugin **pytest-qt**. No se importa: es una *fixture*, y pytest se lo pasa a cada prueba que tiene un parámetro con ese nombre. Prepara Qt y hace de persona:

  | Llamada | Qué hace |
  |---|---|
  | `qtbot.addWidget(campo)` | Cierra el componente al terminar la prueba, para que no se mezcle con la siguiente |
  | `qtbot.keyClicks(caja, "Hola")` | Escribe «Hola» tecla a tecla, como una persona |
  | `with qtbot.waitSignal(señal, timeout=1000) as espera:` | Espera, como mucho un segundo, a que la señal se emita dentro del bloque; `espera.args` son sus valores |
  | `with qtbot.assertNotEmitted(señal):` | Falla si la señal se emite dentro del bloque |

- **La estrategia de pruebas** dice qué se prueba: los **valores por defecto**, cada **propiedad**, cada **señal**, cada **método** y los **valores límite** (el mismo texto otra vez, un carácter más del máximo). Cada prueba comprueba una sola cosa y su nombre dice cuál.
- **Una prueba que nunca falla no sirve:** hay que verla fallar una vez, con un error puesto a propósito. [Pruebas que no engañan](../apuntes.md#pruebas-que-no-engañan).
- Para comprobar lo que se ve, las pruebas buscan las piezas de dentro con `findChild(QLineEdit)` y `findChild(QLabel)`. La ventana nunca lo hace: usa la API.

**Qué hay que hacer.**

1. Abre `C:\dam\di\componentes` en VS Code y activa el entorno en la terminal (`.venv\Scripts\Activate.ps1`).
2. Cambia `requirements.txt` por este e instala lo nuevo:

   ```text
   PySide6-Essentials==6.12.*
   pytest==9.2.*
   pytest-qt==4.5.*
   build==1.6.*
   ```

   ```powershell
   pip install -r requirements.txt
   ```

   `pytest` y `pytest-qt` son para las pruebas, y `build`, para el paquete del paso 5.

3. Crea `test_campo_contador.py`:

   ```python
   # test_campo_contador.py: las pruebas del CampoContador. Se ejecutan con «python -m pytest -v»
   from PySide6.QtWidgets import QLabel, QLineEdit

   from campo_contador import CampoContador


   def crear(qtbot):
       # Cada prueba, con un componente nuevo. qtbot lo cierra al terminar la prueba
       campo = CampoContador()
       qtbot.addWidget(campo)
       return campo


   def contador(campo):
       # Lo que muestra el contador: la etiqueta de dentro, solo para comprobar lo que se ve
       return campo.findChild(QLabel).text()


   def test_valores_por_defecto(qtbot):
       campo = crear(qtbot)
       assert campo.texto == ""
       assert campo.maximo == 40
       assert contador(campo) == "0/40"


   def test_escribir_cambia_el_texto_y_el_contador(qtbot):
       campo = crear(qtbot)
       # Escribe «Hola» tecla a tecla, como una persona
       qtbot.keyClicks(campo.findChild(QLineEdit), "Hola")
       assert campo.texto == "Hola"
       assert contador(campo) == "4/40"


   def test_cambiar_el_texto_emite_la_senal(qtbot):
       campo = crear(qtbot)
       # Espera, como mucho un segundo, a que se emita la señal dentro del bloque with
       with qtbot.waitSignal(campo.textoCambiado, timeout=1000) as espera:
           campo.texto = "Hola"
       assert espera.args == ["Hola"]


   def test_el_mismo_texto_no_vuelve_a_avisar(qtbot):
       # Valor límite: si el texto no cambia, no hay señal
       campo = crear(qtbot)
       campo.texto = "Hola"
       with qtbot.assertNotEmitted(campo.textoCambiado):
           campo.texto = "Hola"


   def test_no_admite_mas_del_maximo(qtbot):
       # Valor límite: con un máximo de 5, el sexto carácter no entra
       campo = crear(qtbot)
       campo.maximo = 5
       qtbot.keyClicks(campo.findChild(QLineEdit), "123456")
       assert campo.texto == "12345"
       assert contador(campo) == "5/5"


   def test_limpiar_borra_el_texto(qtbot):
       campo = crear(qtbot)
       campo.texto = "Hola"
       campo.limpiar()
       assert campo.texto == ""
       assert contador(campo) == "0/40"
   ```

4. Ejecuta las pruebas, desde la carpeta del proyecto:

   ```powershell
   python -m pytest -v
   ```

5. **Verla fallar.** En `campo_contador.py`, cambia un momento `setMaxLength(40)` por `setMaxLength(30)`, guarda y vuelve a ejecutar las pruebas. Después, déjalo otra vez en 40.

**Comprueba que…** pytest da `6 passed`; con el máximo en 30, da `3 failed, 3 passed`, y la primera, `test_valores_por_defecto`, dice `assert 30 == 40`; y con el 40 de nuevo, otra vez `6 passed`.

**Si falla…** `fixture 'qtbot' not found` quiere decir que pytest-qt no está instalado en el entorno activo: `pip install -r requirements.txt`, con `(.venv)` en la línea.

## Paso 2 · Las pruebas del Interruptor: ratón, teclado y foco

**Qué se consigue.** `test_interruptor.py`, con siete pruebas del `Interruptor`: su valor por defecto, el clic, la barra espaciadora, las teclas que no son suyas, el foco y lo que recibe el lector de pantalla. En total, `13 passed`.

**Lo que hay que saber.**

- **`qtbot.mouseClick(control, Qt.MouseButton.LeftButton)`** hace un clic, y **`qtbot.keyClick(control, Qt.Key.Key_Space)`** pulsa una tecla. Llegan al componente como los de una persona: a `mousePressEvent` y a `keyPressEvent`. [UD3, apartado 3](../apuntes.md#3-pruebas-unitarias).
- **Lo que no debe pasar también se prueba:** el clic derecho y las teclas que no son `Espacio` no lo cambian. [UD3, apartado 8](../apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio).
- **El foco y la accesibilidad, con su API de Qt:** `focusPolicy()` dice cómo recibe el foco, y `accessibleDescription()`, qué recibe el lector de pantalla.

**Qué hay que hacer.** Crea `test_interruptor.py` y ejecuta `python -m pytest -v`:

```python
# test_interruptor.py: las pruebas del Interruptor. Se ejecutan con «python -m pytest -v»
from PySide6.QtCore import Qt

from interruptor import Interruptor


def crear(qtbot):
    # Cada prueba, con un componente nuevo. qtbot lo cierra al terminar la prueba
    interruptor = Interruptor()
    qtbot.addWidget(interruptor)
    return interruptor


def test_empieza_apagado(qtbot):
    interruptor = crear(qtbot)
    assert interruptor.encendido is False
    assert interruptor.text() == "○ Apagado"


def test_un_clic_lo_enciende_y_avisa(qtbot):
    interruptor = crear(qtbot)
    with qtbot.waitSignal(interruptor.encendidoCambiado, timeout=1000) as espera:
        qtbot.mouseClick(interruptor, Qt.MouseButton.LeftButton)
    assert espera.args == [True]
    assert interruptor.text() == "● Encendido"


def test_el_boton_derecho_no_lo_cambia(qtbot):
    interruptor = crear(qtbot)
    qtbot.mouseClick(interruptor, Qt.MouseButton.RightButton)
    assert interruptor.encendido is False


def test_la_barra_espaciadora_lo_alterna(qtbot):
    interruptor = crear(qtbot)
    qtbot.keyClick(interruptor, Qt.Key.Key_Space)
    assert interruptor.encendido is True
    qtbot.keyClick(interruptor, Qt.Key.Key_Space)
    assert interruptor.encendido is False


def test_las_demas_teclas_no_lo_cambian(qtbot):
    interruptor = crear(qtbot)
    qtbot.keyClick(interruptor, Qt.Key.Key_A)
    qtbot.keyClick(interruptor, Qt.Key.Key_Return)
    assert interruptor.encendido is False


def test_recibe_el_foco_con_tab_y_con_clic(qtbot):
    interruptor = crear(qtbot)
    assert interruptor.focusPolicy() == Qt.FocusPolicy.StrongFocus


def test_el_lector_de_pantalla_recibe_el_estado(qtbot):
    interruptor = crear(qtbot)
    assert interruptor.accessibleDescription() == "Apagado"
    interruptor.encendido = True
    assert interruptor.accessibleDescription() == "Encendido"
```

**Comprueba que…** pytest da `13 passed`: las 6 de `test_campo_contador.py` y las 7 de `test_interruptor.py`.

## Paso 3 · Recordar el estado con QSettings

**Qué se consigue.** Al cerrar la ventana se guardan el texto del campo y el estado del interruptor; al volver a abrirla, siguen como se dejaron.

**Lo que hay que saber.**

- **`QSettings("DAM2", "componentes")`** guarda pares clave–valor que siguen ahí al cerrar la aplicación; en Windows, en el registro, en `HKEY_CURRENT_USER\Software\DAM2\componentes`. `setValue(clave, valor)` guarda y `value(clave, por_defecto)` lee; la primera vez, cuando no hay nada guardado, devuelve el valor por defecto. [UD3, apartado 6](../apuntes.md#6-recordar-el-estado-qsettings-y-closeevent).
- **`closeEvent`** es el manejador de evento que Qt llama al cerrar la ventana: ahí se guarda, y termina con `super().closeEvent(evento)`.
- **Restaurar, lo último de `__init__`:** al restaurar el texto, el campo emite su señal, y lo que reacciona (la etiqueta de abajo) tiene que estar ya creado y conectado.
- **`type=bool`:** lo guardado vuelve como texto, `"true"` o `"false"`, y `"false"` cuenta como verdadero en Python. Con `type=bool`, `value` devuelve un `bool` de verdad. [UD3, apartado 11](../apuntes.md#11-leer-de-qsettings-con-su-tipo).
- **La ventana guarda, no el componente:** usa sus propiedades, `texto` y `encendido`. Un componente reutilizable no sabe en qué aplicación está ni dónde guarda ella sus cosas.

**Qué hay que hacer.** Cambia `ventana.py` por este y ejecuta `python main.py`:

```python
# ventana.py: la ventana, diseñada en Qt Designer (ventana.ui → ui_ventana.py)
from PySide6.QtCore import QSettings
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
        # Lo último: con todo creado y conectado, lo que reacciona al restaurar ve la ventana completa
        self._restaurar_estado()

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

    # ── Recordar el estado entre ejecuciones ─────────────────────────────
    def _restaurar_estado(self):
        ajustes = QSettings("DAM2", "componentes")
        # La segunda parte es el valor por defecto: el de la primera vez, cuando no hay nada guardado
        self.ui.campo.texto = ajustes.value("campo/texto", "")
        # type=bool: lo guardado vuelve como texto, "true" o "false", y hay que convertirlo
        self.ui.interruptor.encendido = ajustes.value("interruptor/encendido", False, type=bool)

    # Qt llama a este método al cerrar la ventana (con la X, con Alt + F4…)
    def closeEvent(self, evento):
        ajustes = QSettings("DAM2", "componentes")
        ajustes.setValue("campo/texto", self.ui.campo.texto)
        ajustes.setValue("interruptor/encendido", self.ui.interruptor.encendido)
        super().closeEvent(evento)
```

**Comprueba que…**

- la primera vez, la ventana abre como antes: caja vacía, «0/20» y «○ Apagado»;
- escribe «Hola», enciende el interruptor y cierra la ventana; al volver a ejecutar `python main.py`, la caja dice «Hola», el contador «4/20» y el interruptor «● Encendido»;
- apaga el interruptor, cierra y vuelve a abrir: sigue «○ Apagado»;
- `python -m pytest -v` sigue dando `13 passed`: las pruebas usan los componentes, no la ventana.

**Si falla…** si el interruptor se guarda apagado y se abre encendido, falta `type=bool` al leerlo: llega el texto `"false"`, que cuenta como verdadero.

## Paso 4 · Documentar los componentes

**Qué se consigue.** Cada componente explica cómo se usa sin abrir su código: `help()` muestra su descripción, sus propiedades con su valor por defecto, sus métodos, sus señales y un ejemplo. Y un `README.md` lo resume para quien llega al paquete por primera vez.

**Lo que hay que saber.**

- **El *docstring*** es el texto entre `"""` justo debajo de `class` o de `def`, y el del módulo, el primero del archivo. Dice qué hace, su API (con tipos y valores por defecto) y un ejemplo. `help()` lo enseña. [Documentar y empaquetar un componente](../apuntes.md#documentar-y-empaquetar-un-componente).
- **`doc=`** en `Property` es la explicación de la propiedad que muestra `help()`.
- **El `README.md`** acompaña al paquete: qué es, cómo se usa, su interfaz, su accesibilidad, cómo se prueba y cómo se instala. Va dirigido a quien programa, no a quien usa la aplicación.

**Qué hay que hacer.**

1. En `campo_contador.py`, cambia la primera línea, el comentario, por el *docstring* del módulo, y añade el de la clase justo debajo de `class CampoContador(QWidget):`:

   ```python
   """El componente CampoContador: una caja de texto con un contador de caracteres debajo.

   Solo depende de PySide6. Se crea por código, CampoContador(), o se coloca en Qt Designer
   con Promote to (clase CampoContador, cabecera campo_contador.h).
   """
   ```

   ```python
   class CampoContador(QWidget):
       """Caja de texto con un contador de caracteres, «5/40», que se actualiza al escribir.

       Propiedades:
           texto (str): el texto escrito. Valor por defecto: "" (vacío).
           maximo (int): cuántos caracteres admite. Valor por defecto: 40.
       Método:
           limpiar(): borra el texto y devuelve el foco a la caja.
       Señal:
           textoCambiado(str): se emite cada vez que cambia el texto, con el texto nuevo.

       Ejemplo:
           campo = CampoContador()
           campo.maximo = 20
           campo.textoCambiado.connect(print)
       """
   ```

2. En el mismo archivo, el *docstring* de `limpiar()` y el `doc` de las dos propiedades:

   ```python
       def limpiar(self):
           """Borra el texto y devuelve el foco a la caja. Si había texto, emite textoCambiado("")."""
   ```

   ```python
       # doc es lo que muestra help() de la propiedad
       texto = Property(str, _get_texto, _set_texto, notify=textoCambiado,
                        doc="El texto escrito (str). Valor por defecto: \"\".")
   ```

   ```python
       maximo = Property(int, _get_maximo, _set_maximo,
                         doc="Cuántos caracteres admite (int). Valor por defecto: 40.")
   ```

3. En `interruptor.py`, lo mismo: el *docstring* del módulo en lugar del comentario de la primera línea, el de la clase, el de `alternar()` y el `doc` de `encendido`:

   ```python
   """El componente Interruptor: una etiqueta que se enciende y se apaga con el ratón o el teclado.

   Solo depende de PySide6. Se crea por código, Interruptor(), o se coloca en Qt Designer
   con Promote to (clase Interruptor, clase base QLabel, cabecera interruptor.h).
   """
   ```

   ```python
   class Interruptor(QLabel):
       """Etiqueta que muestra «○ Apagado» o «● Encendido» y cambia con un clic o con Espacio.

       Propiedad:
           encendido (bool): si está encendido. Valor por defecto: False.
       Método:
           alternar(): lo enciende si está apagado, y al revés.
       Señal:
           encendidoCambiado(bool): se emite cada vez que cambia, con el estado nuevo.
       Ratón y teclado:
           clic izquierdo o Espacio (con el foco) → alternar(). Las demás teclas siguen hacia la ventana.
       Accesibilidad:
           la descripción accesible es el estado («Apagado» o «Encendido»); el nombre accesible
           lo pone quien lo usa, con setAccessibleName().

       Ejemplo:
           interruptor = Interruptor()
           interruptor.setAccessibleName("Avisos")
           interruptor.encendidoCambiado.connect(print)
       """
   ```

   ```python
       def alternar(self):
           """Lo enciende si está apagado, y al revés. Emite encendidoCambiado."""
   ```

   ```python
       # doc es lo que muestra help() de la propiedad
       encendido = Property(bool, _get_encendido, _set_encendido, notify=encendidoCambiado,
                            doc="Si está encendido (bool). Valor por defecto: False.")
   ```

4. Crea `README.md` en la carpeta del proyecto:

   ````markdown
   # componentes-dam

   Dos componentes para PySide6: **CampoContador**, una caja de texto con un contador de caracteres, e **Interruptor**, una etiqueta que se enciende y se apaga con el ratón o con el teclado. Solo dependen de PySide6.

   ## Uso

   ```python
   from campo_contador import CampoContador
   from interruptor import Interruptor

   campo = CampoContador()
   campo.maximo = 20
   campo.textoCambiado.connect(print)

   interruptor = Interruptor()
   interruptor.setAccessibleName("Avisos")
   interruptor.encendidoCambiado.connect(print)
   ```

   En Qt Designer: un *Widget* promocionado a `CampoContador` (cabecera `campo_contador.h`) y un *Label* promocionado a `Interruptor` (cabecera `interruptor.h`), sin texto.

   ## Interfaz

   | Componente | Tipo | Nombre | Qué hace |
   |---|---|---|---|
   | `CampoContador` | Propiedad | `texto` (`str`) | El texto escrito. Por defecto, `""` |
   | `CampoContador` | Propiedad | `maximo` (`int`) | Cuántos caracteres admite. Por defecto, `40` |
   | `CampoContador` | Método | `limpiar()` | Borra el texto y devuelve el foco a la caja |
   | `CampoContador` | Señal | `textoCambiado(str)` | Cada vez que cambia el texto, con el texto nuevo |
   | `Interruptor` | Propiedad | `encendido` (`bool`) | Si está encendido. Por defecto, `False` |
   | `Interruptor` | Método | `alternar()` | Lo enciende si está apagado, y al revés |
   | `Interruptor` | Señal | `encendidoCambiado(bool)` | Cada vez que cambia, con el estado nuevo |

   ## Teclado y accesibilidad

   - El `Interruptor` recibe el foco con `Tab` y con un clic, y muestra un marco mientras lo tiene. `Espacio` lo alterna; las demás teclas siguen hacia la ventana.
   - Su descripción accesible es su estado («Apagado» o «Encendido»). El nombre accesible lo pone quien lo usa, con `setAccessibleName()`.

   ## Pruebas

   `test_campo_contador.py` y `test_interruptor.py`, con pytest y pytest-qt: `python -m pytest -v`.

   ## Instalarlo en otro proyecto

   `python -m build`, en la carpeta de `pyproject.toml`, crea `dist\componentes_dam-0.1.0-py3-none-any.whl`. En el otro proyecto, con su entorno activado: `pip install` y la ruta de ese archivo.
   ````

5. Mira la documentación de cada componente (`Espacio` avanza y `q` sale):

   ```powershell
   python -c "import campo_contador; help(campo_contador.CampoContador)"
   python -c "import interruptor; help(interruptor.Interruptor)"
   ```

**Comprueba que…** `help` muestra, de cada componente, su descripción, sus propiedades con su valor por defecto, su método, su señal y el ejemplo; en *Methods defined here*, `limpiar` (o `alternar`) con su explicación; y en *Data and other attributes*, cada propiedad con su `doc`. `python -m pytest -v` sigue dando `13 passed`.

## Paso 5 · Empaquetar los componentes

**Qué se consigue.** `dist\componentes_dam-0.1.0-py3-none-any.whl`, un paquete con los dos componentes, listo para instalarse con `pip` en cualquier otro proyecto.

**Lo que hay que saber.**

- **`pyproject.toml`** describe el paquete: cómo se construye (`[build-system]`), su nombre, versión, descripción, `README` y **dependencias** (`[project]`), y qué módulos lleva (`py-modules`). [Documentar y empaquetar un componente](../apuntes.md#documentar-y-empaquetar-un-componente).
- **`python -m build`** lo construye y deja en `dist` el `.whl` (*wheel*), el archivo que se instala, y un `.tar.gz` con el código fuente.
- **Solo entra lo que se dice:** `py-modules = ["campo_contador", "interruptor"]`. Ni `main.py` ni `ventana.py` ni las pruebas van en el paquete; por eso un componente no puede importar nada de la aplicación.
- No hay que confundirlo con `requirements.txt`, la lista de librerías de una **aplicación** para reproducir su entorno.

**Qué hay que hacer.**

1. Crea `pyproject.toml` en la carpeta del proyecto:

   ```toml
   [build-system]
   requires = ["setuptools>=61"]
   build-backend = "setuptools.build_meta"

   [project]
   name = "componentes-dam"
   version = "0.1.0"
   description = "Dos componentes para PySide6: CampoContador e Interruptor"
   readme = "README.md"
   requires-python = ">=3.12"
   dependencies = ["PySide6-Essentials"]

   [tool.setuptools]
   py-modules = ["campo_contador", "interruptor"]
   ```

2. Construye el paquete. La primera vez descarga `setuptools`, así que hace falta conexión:

   ```powershell
   python -m build
   ```

3. Mira qué lleva (un `.whl` es un zip):

   ```powershell
   python -m zipfile -l dist\componentes_dam-0.1.0-py3-none-any.whl
   ```

**Comprueba que…** `python -m build` termina con «Successfully built componentes_dam-0.1.0.tar.gz and componentes_dam-0.1.0-py3-none-any.whl»; `dist` tiene esos dos archivos; y la lista del `.whl` tiene `campo_contador.py`, `interruptor.py` y la carpeta `componentes_dam-0.1.0.dist-info`, sin `main.py`, `ventana.py` ni las pruebas.

## Paso 6 · Usar los componentes en otro proyecto

**Qué se consigue.** Otro proyecto, `C:\dam\di\mensaje`, con su propio entorno, instala el paquete con `pip` y usa los dos componentes sin copiar ningún archivo: una ventana «Mensaje» con un asunto de 30 caracteres como mucho y un interruptor «Urgente».

**Lo que hay que saber.**

- **`pip install` con la ruta del `.whl`** instala el paquete en el entorno activo y, con él, sus dependencias: aquí, `PySide6-Essentials`. Desde ese momento, `from campo_contador import CampoContador` funciona en cualquier carpeta con ese entorno. [UD3, apartado 4](../apuntes.md#4-documentar-y-empaquetar).
- **Reutilizable** quiere decir esto: el mismo componente, sin cambiar nada de su código, en otra aplicación, con otros valores. [UD3, apartado 5](../apuntes.md#5-usar-el-componente-en-una-aplicación).

**Qué hay que hacer.**

1. En una terminal **PowerShell** nueva:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\mensaje
   cd C:\dam\di\mensaje
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install C:\dam\di\componentes\dist\componentes_dam-0.1.0-py3-none-any.whl
   code .
   ```

2. En VS Code, crea `main.py` en `C:\dam\di\mensaje`:

   ```python
   # main.py: otro programa, en otra carpeta, que usa los componentes instalados con pip
   import sys

   from PySide6.QtWidgets import QApplication, QFormLayout, QWidget

   from campo_contador import CampoContador
   from interruptor import Interruptor


   def main():
       app = QApplication(sys.argv)
       ventana = crear_ventana()
       ventana.show()
       sys.exit(app.exec())


   def crear_ventana():
       ventana = QWidget()
       ventana.setWindowTitle("Mensaje")
       # Los mismos componentes, con otros valores: sin cambiar nada de su código
       asunto = CampoContador()
       asunto.maximo = 30
       urgente = Interruptor()
       urgente.setAccessibleName("Urgente")
       capa = QFormLayout(ventana)
       capa.addRow("Asunto:", asunto)
       capa.addRow("Urgente:", urgente)
       return ventana


   if __name__ == "__main__":
       main()
   ```

3. En la terminal de VS Code, con el entorno de `mensaje` activado:

   ```powershell
   pip show componentes-dam
   python -c "import campo_contador; print(campo_contador.__file__)"
   python main.py
   ```

**Comprueba que…**

- `pip show componentes-dam` dice `Version: 0.1.0` y `Requires: PySide6-Essentials`;
- la ruta de `campo_contador` está dentro de `C:\dam\di\mensaje\.venv\Lib\site-packages`, y en la carpeta `mensaje` solo hay `main.py` y `.venv`;
- se abre la ventana «Mensaje», con «Asunto:» y su contador «0/30», que no admite más de 30 caracteres, y «Urgente:» con «○ Apagado», que se alterna con un clic y con `Espacio`.

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `fixture 'qtbot' not found` | pytest-qt no está en el entorno activo: activa `.venv` y `pip install -r requirements.txt` |
| `No module named pytest` | pytest no está en el entorno activo: lo mismo |
| pytest no encuentra ninguna prueba | El archivo no se llama `test_….py`, la función no empieza por `test_`, o la terminal no está en la carpeta del proyecto |
| El interruptor se guarda apagado y se abre encendido | Falta `type=bool` al leerlo con `value` |
| `help` no muestra el *docstring* | No está justo debajo de `class` o de `def`, o no va entre `"""` |
| `python -m build` falla al descargar `setuptools` | Hace falta conexión a internet la primera vez |
| `pip install` del `.whl` dice que no encuentra el archivo | La ruta o el nombre no coinciden: está en `C:\dam\di\componentes\dist` |
| `ModuleNotFoundError: No module named 'campo_contador'` en `mensaje` | El paquete no está instalado en el entorno de `mensaje`: actívalo e instala el `.whl` |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\componentes` tiene, además de lo de A31, `test_campo_contador.py`, `test_interruptor.py`, `README.md`, `pyproject.toml` y la carpeta `dist` |
| 2 | `python -m pytest -v` da `13 passed` |
| 3 | Con un error puesto a propósito en un componente, alguna prueba falla y dice qué esperaba |
| 4 | Al cerrar y volver a abrir la ventana, el texto y el interruptor siguen como se dejaron, también el interruptor apagado |
| 5 | `help(campo_contador.CampoContador)` y `help(interruptor.Interruptor)` muestran su API, con los valores por defecto y un ejemplo |
| 6 | `README.md` explica el uso, la interfaz, el teclado y la accesibilidad, las pruebas y la instalación |
| 7 | `dist` tiene `componentes_dam-0.1.0-py3-none-any.whl`, que lleva solo `campo_contador.py`, `interruptor.py` y su `dist-info` |
| 8 | `C:\dam\di\mensaje` tiene su propio entorno con `componentes-dam` instalado y, sin copiar los componentes, `python main.py` abre la ventana «Mensaje» con los dos |

## Hazlo tú

Escribe una prueba más para `test_campo_contador.py`: con «Hola» escrito, al bajar el máximo a 3, el texto se queda en «Hol» y el contador dice «3/3». ¿Qué tipo de caso de la estrategia de pruebas es?

<details>
<summary>Solución</summary>

```python
def test_bajar_el_maximo_recorta_el_texto(qtbot):
    # Valor límite: el texto ya escrito es más largo que el nuevo máximo
    campo = crear(qtbot)
    campo.texto = "Hola"
    campo.maximo = 3
    assert campo.texto == "Hol"
    assert contador(campo) == "3/3"
```

`python -m pytest -v` da `14 passed`. Es un **valor límite**: el máximo pasa a ser menor que el texto que ya hay. `setMaxLength` del `QLineEdit` recorta el texto, y el setter de `maximo` vuelve a escribir el contador ([UD3, apartado 3](../apuntes.md#3-pruebas-unitarias)).

</details>

## Más práctica

Cambia los textos del `Interruptor` a «Activado» y «Desactivado» (en `_dibujar`, la línea de `estado`). Ejecuta las pruebas: ¿cuáles fallan y por qué? Arréglalas, sube la versión del paquete a `0.2.0`, vuelve a construirlo e instálalo en `mensaje`.

<details>
<summary>Solución</summary>

En `interruptor.py`:

```python
        estado = "Activado" if self._encendido else "Desactivado"
```

Fallan tres pruebas: `test_empieza_apagado` y `test_un_clic_lo_enciende_y_avisa`, que comprueban el texto que se ve, y `test_el_lector_de_pantalla_recibe_el_estado`, porque la descripción accesible sale del mismo `estado`. Las pruebas avisan de que el componente ya no se comporta como antes: es una **prueba de regresión**. Como el cambio es el que se quería, se corrigen las pruebas: `"○ Desactivado"`, `"● Activado"`, `"Desactivado"` y `"Activado"`. Con eso, `13 passed`.

En `pyproject.toml`, `version = "0.2.0"`. Después, en `C:\dam\di\componentes`:

```powershell
python -m build
```

Y en `C:\dam\di\mensaje`, con su entorno activado:

```powershell
pip install C:\dam\di\componentes\dist\componentes_dam-0.2.0-py3-none-any.whl
python main.py
```

`pip` desinstala la 0.1.0 e instala la 0.2.0, y «Urgente:» dice «○ Desactivado». `mensaje` no ha cambiado: solo el paquete que usa.

</details>

## Para ampliar

- **pytest-qt**, en su documentación oficial, en inglés: [pytest-qt](https://pytest-qt.readthedocs.io/en/latest/), con todas las llamadas de `qtbot`.
- **Empaquetar un proyecto de Python**, en la guía oficial, en inglés: [Packaging Python Projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
- **`QSettings`**, en la documentación oficial de Qt, en inglés: [QSettings](https://doc.qt.io/qt-6/qsettings.html).
