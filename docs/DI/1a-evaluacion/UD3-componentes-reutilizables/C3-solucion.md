# DI · Cuestionario C3 · soluciones

Las salidas son las reales: las que dan `python -m pytest -v` y `python main.py` al ejecutarlos, con el entorno de cada proyecto, en una copia recién hecha de la semana de valora o del proyecto terminado de la actividad que dice la pregunta, y con el cambio que pide.

## Cuestiones sobre las actividades y el proyecto

### A31 · El `CampoContador` y el `Interruptor`

**1.** De [A31, paso 3](actividades/A31-un-componente-propio.md#paso-3--su-api-propiedades-método-y-señal), `campo_contador.py`. `CampoContador` hereda de `QWidget`; `self._caja` es un `QLineEdit` y `self._contador`, una `QLabel`; `textoCambiado` es una señal `Signal(str)`; `_conectar_piezas(self) -> None` hace la conexión interna; `_al_cambiar_texto(self, texto: str) -> None` es el slot de la señal `textChanged(str)` de la caja, y `_actualizar_contador(self) -> None` escribe en `self._contador` la longitud del texto y el máximo, «4/40».

```python
class CampoContador(QWidget):
    # La señal propia se declara en la clase, no en __init__: así Qt la convierte
    # en una señal de verdad de cada CampoContador, con su connect y su emit
    textoCambiado = Signal(str)

    # …

    def _crear_piezas(self):
        # Empiezan por _ porque son internas: quien usa el componente no las toca
        self._caja = QLineEdit()
        self._caja.setMaxLength(40)     # el valor por defecto de la propiedad maximo
        self._contador = QLabel()

    # …

    def _conectar_piezas(self):
        self._caja.textChanged.connect(self._al_cambiar_texto)

    def _al_cambiar_texto(self, texto):
        self._actualizar_contador()
        # El componente reenvía el cambio con su propia señal: fuera no se sabe
        # que dentro hay un QLineEdit
        self.textoCambiado.emit(texto)
```

- a) ¿Es un componente por composición o por herencia? ¿En qué se nota en este código?
- b) ¿Por qué `_caja` y `_contador` empiezan por `_`? ¿Qué gana con ello la ventana que usa el componente?
- c) ¿Por qué el componente reenvía el cambio con su propia señal, `textoCambiado`, en lugar de que la ventana se conecte directamente a la señal `textChanged` de la caja?
- d) La ventana de A31 hace `self.campo.textoCambiado.connect(self._mostrar_texto)`. Cuando se escribe una letra en la caja, ¿qué se ejecuta, y en qué orden, hasta que cambia la etiqueta de la ventana?

**Respuesta.**

- a) Por **composición**: `CampoContador` hereda de `QWidget`, que no añade nada, y todo lo que hace lo hacen dos controles de Qt que crea dentro, un `QLineEdit` y una `QLabel`, que coordina con una conexión interna (`textChanged` → `_al_cambiar_texto`).
- b) Porque son **internos**: no forman parte de la API pública (las propiedades `texto` y `maximo`, el método `limpiar()` y la señal `textoCambiado`). La ventana que usa el componente no los toca, así que el componente puede cambiar por dentro (otro control, otro nombre, otro dibujo del contador) sin que haya que tocar ninguna ventana.
- c) Para que la ventana no dependa de lo de dentro: si se conectara a `_caja.textChanged`, tendría que saber que dentro hay un `QLineEdit` llamado `_caja`, y cualquier cambio interno la rompería. Con `textoCambiado`, el aviso forma parte de la API del componente; además, el componente actualiza antes su contador, de modo que, cuando la ventana se entera, el componente ya está al día.
- d) La caja emite `textChanged` con el texto nuevo → se ejecuta `_al_cambiar_texto(texto)`, que primero llama a `_actualizar_contador()` (el contador pasa, por ejemplo, a «1/20») y después emite `textoCambiado(texto)` → la ventana recibe la señal en `_mostrar_texto(texto)`, que escribe «Texto: «…»» en su etiqueta.

([A31, paso 2](actividades/A31-un-componente-propio.md#paso-2--un-componente-por-composición), [A31, paso 3](actividades/A31-un-componente-propio.md#paso-3--su-api-propiedades-método-y-señal), [UD3, apartado 1](apuntes.md#1-qué-es-un-componente-reutilizable) y [apartado 2](apuntes.md#2-propiedades-métodos-y-señales-propias).)

**2.** En una copia del **proyecto terminado de A31**. En `campo_contador.py`, la propiedad `maximo` es así ([A31, paso 3](actividades/A31-un-componente-propio.md#paso-3--su-api-propiedades-método-y-señal)). `maximo` es una propiedad de tipo `int`; `_get_maximo(self) -> int` la lee, `_set_maximo(self, valor: int) -> None` la cambia, y `_actualizar_contador(self) -> None` escribe «longitud/máximo» en el contador. En `ventana.py`, `_ajustar_componentes` hace `self.ui.campo.maximo = 20` justo después de `setupUi`.

```python
    def _get_maximo(self):
        return self._caja.maxLength()

    def _set_maximo(self, valor):
        self._caja.setMaxLength(valor)
        self._actualizar_contador()

    maximo = Property(int, _get_maximo, _set_maximo)
```

Borra la línea `self._actualizar_contador()` de `_set_maximo` y ejecuta `python main.py`. Mira el contador al abrir; después escribe «Hola» y, por último, pulsa «Limpiar».

- a) ¿Qué dice el contador en cada uno de esos tres momentos?
- b) ¿Por qué al abrir el contador no coincide con lo que admite la caja, y por qué se arregla solo en cuanto se escribe?
- c) `self.ui.campo.maximo = 20` parece una asignación a un atributo. ¿Qué se ejecuta en realidad, y qué gana el componente al ser `maximo` una propiedad con su setter?

**Respuesta.**

- a) Al abrir, «**0/40**», aunque la caja ya no admite más de 20 caracteres; con «Hola», «**4/20**»; y después de «Limpiar», «**0/20**».
- b) El contador solo se reescribe cuando alguien llama a `_actualizar_contador()`. Se llama en el `__init__` del componente, cuando el máximo aún era 40 (de ahí el «0/40»), y en `_al_cambiar_texto`, con cada cambio del texto. Sin la llamada en `_set_maximo`, `maximo = 20` cambia el límite de la caja, pero nadie vuelve a escribir el contador hasta el primer cambio del texto: lo que se ve deja de coincidir con el dato. Al escribir, `_al_cambiar_texto` lo recalcula con el máximo nuevo y vuelve a coincidir.
- c) Se ejecuta el setter, `_set_maximo(20)`: `Property(int, _get_maximo, _set_maximo)` convierte la asignación en una llamada. Así el componente controla cada cambio de su estado y puede hacer lo que haga falta además de guardarlo: aquí, volver a escribir el contador para que lo que se ve coincida siempre con el dato. Con un atributo normal no habría ningún sitio donde hacerlo.

([A31, paso 3](actividades/A31-un-componente-propio.md#paso-3--su-api-propiedades-método-y-señal) y [Componentes: API pública, propiedades y señales propias](apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)

**3.** De [A31, paso 4](actividades/A31-un-componente-propio.md#paso-4--un-componente-por-herencia-y-el-ratón), `interruptor.py`. `Interruptor` hereda de `QLabel`; `self._encendido` es un `bool`; `encendidoCambiado` es una señal `Signal(bool)`; `_get_encendido(self) -> bool` y `_set_encendido(self, valor: bool) -> None` son el getter y el setter de la propiedad `encendido`; `alternar(self) -> None` hace `self.encendido = not self._encendido`; `mousePressEvent(self, evento: QMouseEvent) -> None` recibe cada pulsación del ratón, y `evento.button()` devuelve el botón pulsado, un `Qt.MouseButton`.

```python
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

- a) Con el interruptor apagado, ¿qué pasa al hacer `interruptor.encendido = True`? ¿Y si se vuelve a hacer, ya encendido?
- b) ¿Por qué el `Interruptor` redefine `mousePressEvent` en lugar de conectar una señal `clicked`? ¿Quién llama a ese método?
- c) ¿Por qué el clic izquierdo llama a `alternar()`, en lugar de cambiar `_encendido` y el texto ahí mismo?
- d) ¿Qué hace el clic derecho, y para qué sirve la línea del `else`?

**Respuesta.**

- a) Se ejecuta el setter, `_set_encendido(True)`: como el valor cambia, guarda `True` en `_encendido`, llama a `_dibujar()`, que pone «● Encendido», y emite `encendidoCambiado(True)`. La segunda vez el valor es el mismo, así que termina en el `return`: ni redibuja ni emite la señal. Así, quien está conectado solo se entera de los cambios de verdad.
- b) Porque el `Interruptor` es una `QLabel` y no tiene ningún botón dentro: no hay ninguna señal `clicked` que conectar, y la etiqueta entera es la zona del clic. `mousePressEvent` es un **manejador de evento**: lo llama Qt con cada pulsación del ratón sobre el componente, sin `connect`; basta con redefinirlo con ese nombre exacto.
- c) Para que el clic, la tecla (en el paso 5, `Espacio`) y el código de la ventana hagan exactamente lo mismo: `alternar()` cambia la propiedad, la propiedad pasa por el setter, y el setter redibuja y avisa. Si el clic cambiara `_encendido` directamente, se saltaría `_dibujar()` y la señal.
- d) No cambia el interruptor: con cualquier botón que no sea el izquierdo, se pasa el evento a `super().mousePressEvent(evento)`, que hace lo que haría una `QLabel` normal. El componente se queda solo con el botón que le interesa y el resto se comporta como en la clase de la que hereda.

([A31, paso 4](actividades/A31-un-componente-propio.md#paso-4--un-componente-por-herencia-y-el-ratón) y [UD3, apartado 9](apuntes.md#9-el-ratón-con-un-manejador-de-evento-mousepressevent).)

**4.** En una copia del **proyecto terminado de A31**. En `interruptor.py`, el `__init__` y el teclado son así ([A31, paso 5](actividades/A31-un-componente-propio.md#paso-5--teclado-foco-y-nombre-accesible)). `keyPressEvent(self, evento: QKeyEvent) -> None` recibe cada tecla y `evento.key()` devuelve la tecla, un `Qt.Key`; `focusInEvent(self, evento: QFocusEvent) -> None` y `focusOutEvent(self, evento: QFocusEvent) -> None` se llaman al recibir y al perder el foco, y `setFrameShape(forma: QFrame.Shape) -> None` pone o quita el marco.

```python
    def __init__(self, parent=None):
        # Primero, la parte de QLabel: sin esta línea no sería un control válido
        super().__init__(parent)
        # Una QLabel no recibe el foco; StrongFocus: se llega con Tab y con un clic
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self._encendido = False         # el valor por defecto
        self._dibujar()

    # …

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
```

Borra la línea `self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)` y ejecuta `python main.py`.

1. Haz clic en la caja y pulsa `Tab` varias veces: ¿por qué controles pasa el foco?
2. Haz clic en la caja; después, un clic en el interruptor, y pulsa `Espacio`. ¿Qué dicen el interruptor, el contador y la etiqueta de abajo? ¿Aparece el marco?

- a) Explica lo que pasa en cada caso y qué hacía el proyecto sin el cambio.
- b) ¿Por qué `Espacio` no llega al `keyPressEvent` del interruptor?
- c) ¿Qué dos criterios de accesibilidad deja de cumplir el componente sin esa línea?

**Respuesta.**

1. `Tab` va de la caja a «Limpiar» y de «Limpiar» otra vez a la caja: **nunca llega al interruptor**. Sin el cambio, iba de la caja a «Limpiar», de «Limpiar» al interruptor (que se rodeaba con un marco) y de nuevo a la caja.
2. El clic sigue funcionando: el interruptor dice «● Encendido» y la etiqueta, «Avisos activados». Pero **no aparece el marco** y el foco se queda en la caja; `Espacio` escribe entonces un espacio en la caja: el contador dice «**1/20**», la etiqueta «Texto: « »» y el interruptor sigue «● Encendido». Sin el cambio, el clic le daba el foco, aparecía el marco y `Espacio` lo apagaba.

- a) Una `QLabel` no recibe el foco nunca: su política de foco es `NoFocus`. `setFocusPolicy(Qt.FocusPolicy.StrongFocus)` es lo que hace que el interruptor lo reciba con `Tab` y con un clic. Sin esa línea, el clic llega igual (`mousePressEvent` no depende del foco), pero el foco no se mueve.
- b) Qt solo entrega las teclas al control que tiene el foco. Como el interruptor ya no lo recibe, `keyPressEvent` nunca se llama para él, y la tecla la recibe el control que tiene el foco, la caja. Por lo mismo, `focusInEvent` tampoco se llama y no se dibuja el marco.
- c) **Todo se puede usar con el teclado** (el interruptor ya no se puede encender ni apagar sin ratón) y **el foco es visible** (el marco que enseña dónde está el teclado no aparece nunca).

([A31, paso 5](actividades/A31-un-componente-propio.md#paso-5--teclado-foco-y-nombre-accesible) y [UD3, apartado 8](apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio).)

**5.** De [A31, paso 6](actividades/A31-un-componente-propio.md#paso-6--los-componentes-en-qt-designer-con-promote-to): `ui_ventana.py`, generado con `pyside6-uic` a partir de `ventana.ui`, y el `ventana.py` que lo usa. `setupUi(self, Ventana: QWidget) -> None` crea todos los controles dentro de `Ventana`; `retranslateUi(self, Ventana: QWidget) -> None` pone los textos del diseño; `self.campo` es un `CampoContador` y `self.interruptor`, un `Interruptor`; en `ventana.py`, `self.ui` es el `Ui_Ventana` y `_ajustar_componentes(self) -> None` se llama justo después de `setupUi`.

```python
from campo_contador import CampoContador
from interruptor import Interruptor
```

```python
        self.campo = CampoContador(Ventana)
        self.campo.setObjectName(u"campo")

        # …

        self.interruptor = Interruptor(Ventana)
        self.interruptor.setObjectName(u"interruptor")
```

```python
    def retranslateUi(self, Ventana):
        Ventana.setWindowTitle(QCoreApplication.translate("Ventana", u"Componentes", None))
        self.btnLimpiar.setText(QCoreApplication.translate("Ventana", u"&Limpiar", None))
        self.lblAviso.setText(QCoreApplication.translate("Ventana", u"Sin cambios", None))
```

```python
    def _ajustar_componentes(self):
        # Las propiedades propias no salen en Qt Designer: se ponen aquí
        self.ui.campo.maximo = 20
        # El nombre accesible lo pone quien usa el componente: solo la ventana sabe qué enciende
        self.ui.interruptor.setAccessibleName("Avisos")
```

- a) ¿De qué dato de **Promote to** salen los dos `import`? ¿Qué pasaría si en Qt Designer se hubiera dejado la cabecera que propone, `campocontador.h`?
- b) ¿Por qué el `__init__` de los dos componentes tiene `parent` como primer parámetro?
- c) ¿Por qué `retranslateUi` no tiene ninguna línea `self.interruptor.setText(…)`? ¿Qué pasaría si el Label del interruptor hubiera conservado el texto «TextLabel»?
- d) ¿Por qué `maximo = 20` se pone en `ventana.py` y no en el *Property Editor* de Qt Designer?

**Respuesta.**

- a) De la **cabecera** (*Header file*) de la promoción: `campo_contador.h` e `interruptor.h`. Viene de C++; en Python solo da el nombre del módulo, y `pyside6-uic` escribe `from campo_contador import CampoContador`. Con `campocontador.h`, el código generado haría `from campocontador import CampoContador` y la aplicación no arrancaría: `ModuleNotFoundError: No module named 'campocontador'`.
- b) Porque el código que genera Qt Designer crea cada control pasándole su padre como primer argumento: `CampoContador(Ventana)`, `Interruptor(Ventana)`, igual que `QPushButton(Ventana)`. Si el primer parámetro fuera otro, la ventana llegaría donde no toca.
- c) Porque en Qt Designer se dejó el Label **sin texto** (la propiedad `text`, devuelta a su valor por defecto), y `pyside6-uic` solo escribe lo que se ha cambiado. El orden de `setupUi` importa: primero crea el `Interruptor`, cuyo `__init__` ya se dibuja («○ Apagado»), y al final llama a `retranslateUi`. Si el Label conservara «TextLabel», `retranslateUi` tendría `self.interruptor.setText(…"TextLabel"…)`, que taparía el dibujo del componente sin dar ningún error: diría «TextLabel» hasta el primer clic.
- d) Porque Qt Designer solo enseña las propiedades de la **clase base** de la promoción (un `QWidget` para el campo y una `QLabel` para el interruptor); no conoce las propias del componente, como `maximo`. Se ponen en `ventana.py`, después de `setupUi`, cuando los componentes ya existen. Lo mismo pasa con el nombre accesible del interruptor: lo pone la ventana, que es quien sabe qué enciende.

([A31, paso 6](actividades/A31-un-componente-propio.md#paso-6--los-componentes-en-qt-designer-con-promote-to), [UD3, apartado 10](apuntes.md#10-promocionar-un-control-con-texto-la-clase-base-y-retranslateui) y [Usar un componente propio desde Qt Designer](../UD2-pyside6-y-qt-designer/apuntes-ampliacion.md#2-usar-un-componente-propio-desde-qt-designer).)

### A32 · Las pruebas, los ajustes y el paquete

**6.** De [A32, paso 1](actividades/A32-probar-documentar-y-empaquetar.md#paso-1--las-pruebas-del-campocontador), `test_campo_contador.py`. `qtbot` es la *fixture* `QtBot` de pytest-qt; `crear(qtbot: QtBot) -> CampoContador`; `campo.texto` es la propiedad `str` del componente y `campo.textoCambiado`, su señal `Signal(str)`; `qtbot.addWidget(control: QWidget) -> None`; `qtbot.waitSignal(señal, timeout: int)` y `qtbot.assertNotEmitted(señal)` se usan con `with`, y `espera.args` es la lista de valores con que se emitió la señal.

```python
def crear(qtbot):
    # Cada prueba, con un componente nuevo. qtbot lo cierra al terminar la prueba
    campo = CampoContador()
    qtbot.addWidget(campo)
    return campo
```

```python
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
```

- a) `qtbot` no se importa en ningún sitio. ¿De dónde sale? ¿Qué hace `qtbot.addWidget(campo)`, y por qué cada prueba empieza con un componente nuevo?
- b) ¿Qué comprueba cada una de las dos pruebas? ¿Cuándo falla cada una?
- c) En la segunda prueba, ¿por qué no se emite la señal la segunda vez? (El setter de `texto` hace `self._caja.setText(valor)`.)
- d) ¿Qué tipo de caso de la estrategia de pruebas es la segunda, y por qué se prueba algo que **no** tiene que pasar?

**Respuesta.**

- a) Lo añade el plugin **pytest-qt**: es una *fixture*, y pytest se la pasa a cada prueba que tiene un parámetro con ese nombre. Prepara Qt y hace de persona (clics, teclas, esperar señales). `qtbot.addWidget(campo)` hace que el componente se cierre al terminar la prueba. Cada prueba crea el suyo con `crear(qtbot)` para que no se mezclen: lo que haga una no cambia el punto de partida de la siguiente.
- b) La primera comprueba que cambiar `texto` por código emite `textoCambiado`, y con el texto nuevo: falla si la señal no llega en un segundo (`waitSignal` da un error de tiempo agotado) o si llega con otro valor (`espera.args` distinto de `["Hola"]`). La segunda comprueba que poner otra vez el mismo texto no emite nada: falla si la señal se emite dentro del `with`.
- c) Porque la señal del componente se emite en `_al_cambiar_texto`, que solo se ejecuta cuando la caja emite `textChanged`, y un `QLineEdit` no emite `textChanged` cuando `setText` le pone el texto que ya tiene.
- d) Es un **valor límite**: el borde entre «cambia» y «no cambia». Se prueba lo que no debe pasar porque también es comportamiento: si el componente avisara sin cambios, quien está conectado reaccionaría de más (redibujar, recalcular, escribir mensajes) sin ningún error que lo delate.

([A32, paso 1](actividades/A32-probar-documentar-y-empaquetar.md#paso-1--las-pruebas-del-campocontador), [UD3, apartado 3](apuntes.md#3-pruebas-unitarias) y [Pruebas que no engañan](apuntes.md#pruebas-que-no-engañan).)

**7.** En una copia del **proyecto terminado de A32**. En `interruptor.py`, el setter de la propiedad `encendido` es así ([A31, paso 4](actividades/A31-un-componente-propio.md#paso-4--un-componente-por-herencia-y-el-ratón)). `self._encendido` es un `bool`; `_set_encendido(self, valor: bool) -> None`; `_dibujar(self) -> None` pone el texto y la descripción accesible, y `encendidoCambiado` es una señal `Signal(bool)`.

```python
    def _set_encendido(self, valor):
        if valor == self._encendido:
            return                      # sin cambios: no se avisa
        self._encendido = valor
        self._dibujar()
        self.encendidoCambiado.emit(valor)
```

Cambia la línea `return` por `pass` (deja el comentario como está), ejecuta `python -m pytest -v` y copia la última línea.

- a) ¿Qué hace ahora `interruptor.encendido = False` si el interruptor ya estaba apagado?
- b) ¿Por qué ninguna de las 13 pruebas falla, si el componente se comporta distinto?
- c) ¿Qué prueba de `test_campo_contador.py` comprueba esto mismo en el `CampoContador`, y cómo sería la que le falta al `Interruptor`, dicho con palabras?
- d) La ventana de A32 restaura el estado al abrirse con `self.ui.interruptor.encendido = ajustes.value("interruptor/encendido", False, type=bool)`. Con el cambio, ¿qué diría la etiqueta de abajo al abrir la ventana la primera vez, cuando no hay nada guardado, y por qué?

**Respuesta.**

```
============================= 13 passed in 0.10s ==============================
```

(El tiempo puede variar.)

- a) Ya no se para: guarda otra vez `False`, vuelve a dibujar «○ Apagado» y **emite `encendidoCambiado(False)`** aunque no haya cambiado nada.
- b) Porque ninguna prueba del `Interruptor` comprueba que no avisa cuando no cambia: las pruebas solo detectan lo que comprueban. Todas siguen siendo ciertas (el valor por defecto, el clic, `Espacio`, las otras teclas, el foco y la descripción accesible), y el error pasa sin que nada avise.
- c) `test_el_mismo_texto_no_vuelve_a_avisar`. La que le falta al `Interruptor` sería: con un interruptor nuevo (apagado), poner `encendido = False` dentro de `with qtbot.assertNotEmitted(interruptor.encendidoCambiado):`. Con el `pass` fallaría, y con el `return`, pasaría.
- d) «**Avisos desactivados**», en lugar de «Sin cambios». Al restaurar se pone `encendido = False`, el mismo valor que ya tenía; con el `pass`, el setter emite `encendidoCambiado(False)` y la ventana, que ya está conectada, escribe «Avisos desactivados» sin que nadie haya tocado el interruptor.

([A31, paso 4](actividades/A31-un-componente-propio.md#paso-4--un-componente-por-herencia-y-el-ratón), [A32, paso 2](actividades/A32-probar-documentar-y-empaquetar.md#paso-2--las-pruebas-del-interruptor-ratón-teclado-y-foco) y [Pruebas que no engañan](apuntes.md#pruebas-que-no-engañan).)

**8.** De [A32, paso 3](actividades/A32-probar-documentar-y-empaquetar.md#paso-3--recordar-el-estado-con-qsettings), `ventana.py`. `ajustes` es un `QSettings`; `value(clave: str, por_defecto, type=…)` lee una clave y `setValue(clave: str, valor) -> None` la guarda; `self.ui.campo.texto` es la propiedad `str` del `CampoContador` y `self.ui.interruptor.encendido`, la propiedad `bool` del `Interruptor`; `closeEvent(self, evento: QCloseEvent) -> None`. El `__init__` llama a `self._restaurar_estado()` en su última línea.

```python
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

- a) ¿Qué se guarda, dónde se guarda en Windows y cuándo? ¿Para qué es la última línea de `closeEvent`?
- b) Si se quita `, type=bool`, se escribe «Hola», se apaga el interruptor y se cierra, ¿cómo está el interruptor al volver a abrir? ¿Por qué?
- c) ¿Por qué `_restaurar_estado()` es lo último del `__init__`?
- d) ¿Por qué guarda la ventana, y no cada componente lo suyo?

**Respuesta.**

- a) El texto del campo y el estado del interruptor, en el registro de Windows, en `HKEY_CURRENT_USER\Software\DAM2\componentes` (claves `campo/texto` e `interruptor/encendido`), al cerrar la ventana: `closeEvent` es el manejador de evento que Qt llama entonces (con la X, con `Alt + F4`…). `super().closeEvent(evento)` deja que la ventana se cierre como siempre después de guardar.
- b) **Encendido** («● Encendido»), aunque se dejó apagado; el texto sí vuelve bien, «Hola». Lo guardado vuelve como texto, `"false"`, y en Python cualquier texto no vacío cuenta como verdadero, así que el interruptor se enciende. Con `type=bool`, `value` devuelve un `bool` de verdad, `False`.
- c) Porque al restaurar, el campo emite `textoCambiado` y el interruptor `encendidoCambiado`, y lo que reacciona a esas señales (la etiqueta de abajo, a través de `_mostrar_texto` y `_mostrar_interruptor`) tiene que estar ya creado y conectado. Si se restaurara antes de `_conectar_piezas`, la ventana no se enteraría de lo restaurado.
- d) Porque un componente reutilizable no sabe en qué aplicación está ni dónde guarda ella sus cosas: el mismo `Interruptor` se usa en `mensaje` con otro significado. La ventana usa solo la API de cada componente, sus propiedades `texto` y `encendido`, para leer y para restaurar.

([A32, paso 3](actividades/A32-probar-documentar-y-empaquetar.md#paso-3--recordar-el-estado-con-qsettings), [UD3, apartado 6](apuntes.md#6-recordar-el-estado-qsettings-y-closeevent) y [apartado 11](apuntes.md#11-leer-de-qsettings-con-su-tipo).)

### valora · El `SelectorNota` y la semana 10

**9.** De la [semana 9 de valora](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas), `selector_nota.py`. `SelectorNota` hereda de `QFrame`, y su `__init__` hace `self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)`; `self._estrellas` es una `list` de `QToolButton`; `self._nota` es un `int` de 0 a 5; `self._numero` es una `QLabel`; `LLENA` y `VACIA` son `str` («★» y «☆»); `_set_nota(self, valor: int) -> None` es el setter de la propiedad `nota`; la señal `clicked` de un `QToolButton` se emite con un `bool`, y `_dibujar(self) -> None` se llama cada vez que cambia la nota.

```python
        for valor in range(1, 6):
            estrella = QToolButton()
            estrella.setAutoRaise(True)                         # sin borde de botón
            estrella.setFocusPolicy(Qt.FocusPolicy.NoFocus)     # el foco lo tiene el componente
            estrella.setToolTip(f"{valor} de 5")
            estrella.setStyleSheet("font-size: 20px;")
            # valor=valor: cada estrella recuerda su propio número
            estrella.clicked.connect(lambda _=False, valor=valor: self._set_nota(valor))
            disposicion.addWidget(estrella)
            self._estrellas.append(estrella)
```

```python
    def _dibujar(self):
        for valor, estrella in enumerate(self._estrellas, start=1):
            estrella.setText(self.LLENA if valor <= self._nota else self.VACIA)
        self._numero.setText(str(self._nota) if self._nota else "–")
        # Lo que dice el lector de pantalla, además del nombre, que lo pone la ventana
        self.setAccessibleDescription(f"{self._nota} de 5" if self._nota else "Sin nota")
```

- a) ¿Por qué cada estrella tiene `NoFocus` y el componente entero `StrongFocus`? ¿Cómo se recorre la ventana con `Tab`?
- b) ¿Para qué es el primer parámetro de la `lambda`, `_=False`? Si se quitara y quedara `lambda valor=valor: self._set_nota(valor)`, ¿qué llegaría a `valor` al hacer clic?
- c) Con la nota en 3, ¿qué se ve y qué dice el lector de pantalla en docente? ¿Quién pone cada parte de lo que dice?
- d) ¿Es el `SelectorNota` un componente por herencia o por composición?

**Respuesta.**

- a) Para que `Tab` lleve al **selector entero**, de una categoría a la siguiente (`selDocente`, `selMateriales`, `selClases`…), y no de estrella en estrella: con cinco paradas por categoría habría quince `Tab` solo para las notas. El componente recibe el foco con `Tab` y con un clic, y sus teclas (de `1` a `5` y las flechas) cambian la nota.
- b) La señal `clicked` se emite con un `bool` (si el botón está marcado): ese valor entra en el primer parámetro de la `lambda`, `_`, que no se usa. Sin él, el `bool` (`False`) entraría en `valor` en lugar del número de la estrella, `_set_nota(False)` lo dejaría en 0, y un clic en cualquier estrella no daría ninguna nota.
- c) Las tres primeras estrellas llenas y las dos últimas vacías («★★★☆☆») y, al lado, «3». El lector de pantalla dice «Nota de docente» y «3 de 5»: el **nombre** lo pone quien usa el componente (en valora, el `accessibleName` de `selDocente` en Qt Designer), porque solo la ventana sabe qué se valora; la **descripción** la pone el propio componente en `_dibujar`, porque es su estado. Como `_dibujar` se llama con cada cambio, la descripción siempre coincide con lo que se ve.
- d) Por las dos cosas: **hereda** de `QFrame` (aprovecha su marco, que pone y quita al recibir y perder el foco) y **compone** cinco `QToolButton` y una `QLabel`.

([Semana 9 de valora](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas), [UD3, apartado 7](apuntes.md#7-un-componente-por-herencia-selectornota) y [apartado 8](apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio).)

**10.** En una copia de la **semana 10 de valora**. En `crear_estrellas`, de `selector_nota.py`, está esta línea, dentro del bucle `for valor in range(1, 6):` que crea las cinco estrellas ([semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas)); `estrella` es un `QToolButton` y `_set_nota(self, valor: int) -> None`, el setter de la propiedad `nota`:

```python
            estrella.clicked.connect(lambda _=False, valor=valor: self._set_nota(valor))
```

Y esta es una de las pruebas de `test_selector_nota.py` ([semana 10](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación)). `crear(qtbot: QtBot) -> SelectorNota` crea un selector nuevo; `selector.findChildren(QToolButton)` devuelve la `list` de sus `QToolButton`, y `selector.notaCambiada` es su señal `Signal(int)`.

```python
def test_clic_en_la_cuarta_estrella(qtbot):
    selector = crear(qtbot)
    # Para hacer clic hay que encontrar las estrellas: la prueba mira dentro; la ventana, nunca
    estrellas = selector.findChildren(QToolButton)
    assert len(estrellas) == 5
    with qtbot.waitSignal(selector.notaCambiada, timeout=1000) as espera:
        qtbot.mouseClick(estrellas[3], Qt.MouseButton.LeftButton)   # la cuarta (se cuenta desde 0)
    assert espera.args == [4]
    assert selector.nota == 4
```

Cambia la línea de la `lambda` por esta, sin `valor=valor`:

```python
            estrella.clicked.connect(lambda _=False: self._set_nota(valor))
```

Ejecuta `python -m pytest -v` y copia la línea que empieza por `E       AssertionError` y la última línea.

- a) ¿Qué nota da ahora un clic en cualquier estrella? ¿Por qué?
- b) ¿Por qué las otras cinco pruebas del selector siguen pasando?
- c) ¿Por qué la prueba busca las estrellas con `findChildren`, si la ventana de valora nunca lo hace?

**Respuesta.**

```
E       AssertionError: assert [5] == [4]
======================== 1 failed, 11 passed in 0.18s =========================
```

(El tiempo puede variar.)

- a) Un **5**, en cualquier estrella. La `lambda` no guarda el número de su estrella: lee la variable `valor` cuando se ejecuta, al hacer clic, y para entonces el bucle ya ha terminado y `valor` vale 5. Con `valor=valor`, el valor por defecto del parámetro se fija al crear cada `lambda`, y cada estrella recuerda el suyo.
- b) Porque ninguna usa el clic: prueban el valor de partida, el teclado (`3`, las flechas, `Inicio` y `Fin`), `limpiar()` y la descripción accesible, que pasan por `keyPressEvent` o por la propiedad, no por las `lambda` de las estrellas. Las seis de `test_modelo.py` no tocan el componente.
- c) Para hacer clic en una estrella hay que tenerla, y las estrellas son internas (`_estrellas`). La prueba mira dentro solo para hacer de persona y comprobar el resultado; la ventana usa el componente solo por su API (`nota`, `notaCambiada` y `limpiar()`), así que las estrellas pueden cambiar por dentro sin tocarla.

([Semana 9 de valora](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas), [semana 10](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación) y [UD3, apartado 8](apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio).)

**11.** De la [semana 9 de valora](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas): el teclado de `selector_nota.py` y, en `ventana.py`, el de la ventana y el principio de `guardar`. `keyPressEvent(self, evento: QKeyEvent) -> None`, en las dos clases; `evento.key()` devuelve la tecla, un `Qt.Key` que se compara como un `int`; `self._nota` es un `int` de 0 a 5; `_set_nota(self, valor: int) -> None` limita el valor a 0–5 y solo avisa si cambia; `guardar(self) -> None`; `self.ui.btnGuardar` es un `QPushButton` que solo está activo cuando las tres categorías tienen nota.

```python
    def keyPressEvent(self, evento):
        tecla = evento.key()
        if Qt.Key.Key_1 <= tecla <= Qt.Key.Key_5:
            self._set_nota(tecla - Qt.Key.Key_0)
        elif tecla == Qt.Key.Key_Right:
            self._set_nota(max(1, self._nota + 1))
        elif tecla == Qt.Key.Key_Left:
            self._set_nota(max(1, self._nota - 1))
        else:
            super().keyPressEvent(evento)   # las demás teclas (Intro…) siguen hacia la ventana
```

```python
    def guardar(self):
        if not self.ui.btnGuardar.isEnabled():
            return                              # falta alguna nota: Intro no guarda
        # …

    # Intro en las estrellas guarda: el selector pasa a super() las teclas que no usa,
    # y llegan hasta aquí. (Con el foco en un botón, Intro lo pulsa el propio botón)
    def keyPressEvent(self, evento):
        if evento.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.guardar()
        else:
            super().keyPressEvent(evento)
```

- a) ¿Por qué `tecla - Qt.Key.Key_0` da la nota de la tecla pulsada?
- b) Con un selector sin nota (0), ¿qué nota da la flecha izquierda? ¿Y la derecha? ¿Por qué el `max(1, …)`?
- c) Con el foco en las estrellas de clases, se pulsa `Intro`. ¿Por qué camino llega la tecla al `keyPressEvent` de la ventana?
- d) ¿Por qué `guardar` empieza comprobando si el botón está activo, si cuando falta una nota el botón ya no se puede pulsar?

**Respuesta.**

- a) Los códigos de las teclas `0` a `9` son consecutivos: `Key_1` es `Key_0 + 1`, `Key_2` es `Key_0 + 2`… La resta da directamente el número de la tecla, de 1 a 5.
- b) Las dos dan un **1**: la izquierda, `max(1, 0 - 1)`, y la derecha, `max(1, 0 + 1)`. El `max(1, …)` hace que las flechas nunca dejen el selector «sin nota» (0): sin nota solo se queda con `limpiar()`, al guardar. Por arriba, el setter ya limita a 5.
- c) El selector no usa `Intro`: va al `else` y se pasa a `super().keyPressEvent(evento)`. La implementación de Qt no la usa tampoco y la deja seguir hacia el control padre, hasta la ventana principal, cuyo `keyPressEvent` llama a `guardar()`. Si el selector no pasara a `super()` las teclas que no usa, la ventana no las recibiría.
- d) Porque `guardar` no solo se llama desde el botón: también desde `Intro`, en el `keyPressEvent` de la ventana, que no mira si el botón está activo. La comprobación hace que `Intro`, igual que el botón, no guarde nada mientras falte alguna nota.

([Semana 9 de valora](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas) y [UD3, apartado 8](apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio).)

**12.** En una copia de la **semana 9 de valora**. En el `keyPressEvent` de `selector_nota.py` (el de la pregunta anterior), cambia la última línea:

```python
            super().keyPressEvent(evento)   # las demás teclas (Intro…) siguen hacia la ventana
```

por esta:

```python
            pass                            # las demás teclas (Intro…) siguen hacia la ventana
```

Ejecuta `python main.py`. Con el teclado, da un 4 a docente, `Tab`, un 3 a materiales, `Tab` y un 5 a clases (las teclas `4`, `3` y `5`), y pulsa `Intro`. Después, pulsa `Ctrl + S`.

- a) ¿Qué pasa al pulsar `Intro`? ¿Y con `Ctrl + S`? ¿Siguen funcionando `Tab` y el botón «Guardar»?
- b) ¿Por qué `Intro` deja de guardar, sin que salga ningún error?
- c) ¿Por qué `Tab` y `Ctrl + S` siguen funcionando, si tampoco son teclas del selector?

**Respuesta.**

- a) Con `Intro` **no pasa nada**: las estrellas siguen con 4, 3 y 5, la tabla sigue vacía y el resumen, «Aún no hay valoraciones». Con `Ctrl + S` se guarda: la tabla tiene una fila y el resumen dice «1 valoración». `Tab` sigue llevando de un selector al siguiente, y el botón «Guardar» también guarda.
- b) El selector recibe todas las teclas mientras tiene el foco. Antes, las que no usaba se pasaban a `super()` y seguían hasta la ventana; ahora el `else` no hace nada con ellas: `Intro` se queda en el selector y el `keyPressEvent` de la ventana no llega a enterarse. Tragarse una tecla no es un error para Python ni para Qt, así que no sale ningún mensaje.
- c) Porque Qt las atiende **antes** de llamar a `keyPressEvent`: `Tab` lo usa para mover el foco, y `Ctrl + S` es el atajo de la acción «Guardar» del menú, que Qt reconoce primero y dispara la acción, conectada a `guardar`. Solo las teclas que no son de nadie llegan al `keyPressEvent` del control con el foco.

([Semana 9 de valora](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas) y [UD3, apartado 8](apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio).)

**13.** De la [semana 10 de valora](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación), `ventana.py`. `abrir_ajustes() -> QSettings`; `ajustes` es un `QSettings`; `geometria` es un `QByteArray`, o `None` si no hay nada guardado; `saveGeometry() -> QByteArray` y `restoreGeometry(geometria: QByteArray) -> bool` guardan y aplican el tamaño y la posición de la ventana; `Pesos(docente: int, materiales: int, clases: int)`, con 40, 30 y 30 por defecto, y `peso(categoria: str) -> int`; `CATEGORIAS` es la tupla `("docente", "materiales", "clases")`; `self.pesos` es un `Pesos`, y `closeEvent(self, evento: QCloseEvent) -> None`. Al final del `__init__`, `self.restaurar_ajustes()` va justo antes de `self.actualizar_resumen()`, que calcula el resumen con `self.pesos`.

```python
def abrir_ajustes():
    """Los ajustes de valora. En Windows se guardan en el registro, en la clave DAM2 > valora.

    Va en una función para que las pruebas la cambien por un archivo temporal.
    """
    return QSettings("DAM2", "valora")
```

```python
    def restaurar_ajustes(self):
        ajustes = abrir_ajustes()
        # La primera vez no hay nada guardado: value devuelve el valor por defecto
        geometria = ajustes.value("ventana/geometria")
        if geometria is not None:
            self.restoreGeometry(geometria)
        # type=int: lo guardado puede volver como texto, y los pesos son números
        por_defecto = Pesos()                   # 40, 30 y 30, los de partida
        self.pesos = Pesos(*(ajustes.value(f"pesos/{categoria}", por_defecto.peso(categoria), type=int)
                             for categoria in CATEGORIAS))
```

```python
    # Qt llama a este método al cerrar la ventana (con la X, con Ctrl + Q…)
    def closeEvent(self, evento):
        ajustes = abrir_ajustes()
        ajustes.setValue("ventana/geometria", self.saveGeometry())
        for categoria in CATEGORIAS:
            ajustes.setValue(f"pesos/{categoria}", self.pesos.peso(categoria))
        super().closeEvent(evento)
```

- a) ¿Qué guarda valora con `QSettings` y qué en SQLite? ¿Por qué cada cosa en su sitio?
- b) ¿Qué pesos tiene valora la primera vez que se abre en un ordenador? ¿Por qué hace falta `type=int`?
- c) Si se cambia el orden y `self.actualizar_resumen()` va antes que `self.restaurar_ajustes()`, valora no llega a abrirse: `AttributeError: 'VentanaPrincipal' object has no attribute 'pesos'`. ¿Por qué?
- d) ¿Por qué `QSettings("DAM2", "valora")` está en una función aparte, `abrir_ajustes`, y no escrito directamente en los dos métodos?

**Respuesta.**

- a) Con `QSettings`, las **preferencias** de quien usa valora en ese ordenador: el tamaño y la posición de la ventana y los pesos. En SQLite, los **datos**: las valoraciones, que son de todas las personas que valoran. Si se pierden los ajustes, valora abre como la primera vez; si se pierde la base de datos, se pierden las valoraciones.
- b) 40, 30 y 30 %: como no hay nada guardado, `value` devuelve el valor por defecto de cada categoría, `por_defecto.peso(categoria)`. `type=int` hace falta porque lo guardado puede volver como texto (`"60"`), y los pesos se usan como números para calcular la nota global.
- c) Desde la semana 10, `self.pesos` ya no se crea al principio del `__init__`: lo crea `restaurar_ajustes`. Si `actualizar_resumen()` va antes, calcula el resumen con `self.pesos`, que todavía no existe. Por eso restaurar va lo último, con todo creado, pero antes de lo que usa lo restaurado.
- d) Para que las pruebas (las de integración, de las semanas siguientes) la cambien por una que use un archivo temporal, y no lean ni pisen los ajustes de verdad del registro. Con la clave escrita en cada método no habría un único sitio que cambiar.

([Semana 10 de valora](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación), [UD3, apartado 6](apuntes.md#6-recordar-el-estado-qsettings-y-closeevent) y [apartado 11](apuntes.md#11-leer-de-qsettings-con-su-tipo).)

## Cuestiones sobre los apuntes

**14.** Las tres clases de los componentes empiezan así: `CampoContador` ([A31, paso 3](actividades/A31-un-componente-propio.md#paso-3--su-api-propiedades-método-y-señal)), `Interruptor` ([A31, paso 4](actividades/A31-un-componente-propio.md#paso-4--un-componente-por-herencia-y-el-ratón)) y `SelectorNota` ([semana 9 de valora](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas)).

```python
class CampoContador(QWidget):
```

```python
class Interruptor(QLabel):
```

```python
class SelectorNota(QFrame):
```

Con el [apartado 1](apuntes.md#1-qué-es-un-componente-reutilizable) y el [apartado 7](apuntes.md#7-un-componente-por-herencia-selectornota) de los apuntes: ¿cuál está hecho por herencia, cuál por composición y cuál de las dos formas a la vez? Di qué aprovecha cada uno de la clase de la que hereda. ¿Qué clase base se elige en **Promote to** para el `CampoContador` y para el `Interruptor`, y por qué esa?

**Respuesta.**

- **`CampoContador`, por composición:** hereda de `QWidget`, que no añade nada, y todo lo hacen los dos controles que tiene dentro, un `QLineEdit` y una `QLabel`. De `QWidget` solo aprovecha ser un control que se coloca en un layout.
- **`Interruptor`, por herencia:** **es** una `QLabel` y aprovecha todo lo suyo sin escribirlo: `setText`, la alineación y el marco (una `QLabel` hereda de `QFrame`). Añade su estado, su propiedad, su señal y cómo responde al ratón, al teclado y al foco.
- **`SelectorNota`, de las dos formas:** hereda de `QFrame` (aprovecha su marco, que pone y quita al recibir y perder el foco) y compone cinco `QToolButton` y una `QLabel`.

En **Promote to**, la clase base es la clase de la que hereda el componente: un **Widget** (`QWidget`) para el `CampoContador` y un **Label** (`QLabel`) para el `Interruptor`. Qt Designer dibuja y deja editar las propiedades de esa clase base, y el código generado crea el componente en su lugar; si la base no fuera la de verdad, Designer escribiría propiedades que el componente no tiene.

([A31, paso 4](actividades/A31-un-componente-propio.md#paso-4--un-componente-por-herencia-y-el-ratón), [A31, paso 6](actividades/A31-un-componente-propio.md#paso-6--los-componentes-en-qt-designer-con-promote-to), [semana 9 de valora](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas), [UD3, apartado 1](apuntes.md#1-qué-es-un-componente-reutilizable), [apartado 7](apuntes.md#7-un-componente-por-herencia-selectornota) y [apartado 10](apuntes.md#10-promocionar-un-control-con-texto-la-clase-base-y-retranslateui).)

**15.** En la [semana 9 de valora](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas), la ventana conecta la señal de cada selector (`selector` es un `SelectorNota` y `actualizar_guardar(self) -> None` activa «Guardar» cuando las tres categorías tienen nota):

```python
        for selector in self.selectores.values():
            selector.notaCambiada.connect(self.actualizar_guardar)
```

Y en [A31](actividades/A31-un-componente-propio.md#paso-4--un-componente-por-herencia-y-el-ratón), en la [semana 9](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas) y en la [semana 10](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación) aparecen `mousePressEvent`, `keyPressEvent` y `closeEvent`, que no se conectan con nada.

Con el [apartado 8](apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio) de los apuntes: ¿qué diferencia hay entre una señal, como `notaCambiada` o `encendidoCambiado`, y un manejador de evento, como `mousePressEvent`, `keyPressEvent` o `closeEvent`? ¿Quién llama a cada uno y cuántos pueden recibirlo? ¿Por qué un manejador de evento no se conecta con `connect`, y por qué los de valora y A31 terminan llamando a `super()`?

**Respuesta.**

- Una **señal** es un aviso que emite un objeto (`self.notaCambiada.emit(valor)`) y que recibe **cualquiera que se haya conectado** con `connect`: la ventana de valora conecta las tres `notaCambiada` a `actualizar_guardar`, y podrían conectarse más. Sirve para que quien usa el componente se entere de lo que pasa sin mirar dentro.
- Un **manejador de evento** es un método con un nombre fijo que **llama Qt** cuando pasa algo: `mousePressEvent` con cada pulsación del ratón, `keyPressEvent` con cada tecla si el control tiene el foco, `closeEvent` al cerrar la ventana. Lo recibe **uno**: el método de esa clase. No se conecta porque Qt ya sabe llamarlo; se redefine en la clase, con ese nombre exacto.
- Terminan en `super()` para no perder lo que hace la clase madre: en `mousePressEvent` y `keyPressEvent`, los botones y las teclas que el componente no usa siguen su camino (el `Intro` de las estrellas llega a la ventana, que guarda); en `closeEvent`, después de guardar los ajustes, la ventana se cierra como siempre.

([A31, paso 4](actividades/A31-un-componente-propio.md#paso-4--un-componente-por-herencia-y-el-ratón), [semana 9 de valora](../proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas), [semana 10](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación), [UD3, apartado 8](apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio) y [apartado 9](apuntes.md#9-el-ratón-con-un-manejador-de-evento-mousepressevent).)

**16.** En la [semana 10 de valora](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación), el `SelectorNota` se documenta con *docstrings*; este es el principio del de la clase:

```python
class SelectorNota(QFrame):
    """Cinco estrellas para elegir una nota de 1 a 5, con el ratón o con el teclado.

    Propiedad:
        nota (int): la nota elegida, de 1 a 5; 0 si aún no se ha elegido ninguna.
            Valor por defecto: 0. Un valor fuera de 0 a 5 se queda en el límite.
    Señal:
        notaCambiada(int): se emite cada vez que cambia la nota, con la nota nueva.
    Método:
        limpiar(): vuelve a «sin nota» (0).
```

Y en [A32, paso 5](actividades/A32-probar-documentar-y-empaquetar.md#paso-5--empaquetar-los-componentes), los componentes se empaquetan con este `pyproject.toml`:

```toml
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

Con el [apartado 4](apuntes.md#4-documentar-y-empaquetar) de los apuntes: ¿para quién es el *docstring* del `SelectorNota` y cómo se lee sin abrir el código? ¿Qué módulos lleva el paquete de A32, y por qué no lleva `main.py`, `ventana.py` ni las pruebas? ¿Qué instala `pip install` del `.whl` en el proyecto `mensaje`, además de los dos componentes? ¿Qué diferencia hay entre `pyproject.toml` y el `requirements.txt` que tienen valora y las actividades?

**Respuesta.**

- El *docstring* es para **quien programa** y va a usar el componente sin leer su código: dice su API (la propiedad con su tipo y su valor por defecto, la señal, el método), las teclas y un ejemplo. Se lee con `help()`: `python -c "import selector_nota; help(selector_nota.SelectorNota)"`.
- El paquete lleva solo los módulos que dice `py-modules`: `campo_contador` e `interruptor`. `main.py` y `ventana.py` son la ventana de prueba de esta carpeta, y las pruebas sirven para comprobar los componentes, no para usarlos: ninguno hace falta en otro proyecto. Por eso un componente no puede importar nada de la aplicación: en el paquete no estaría.
- Instala también sus **dependencias**, `dependencies = ["PySide6-Essentials"]`: `pip show componentes-dam` dice `Requires: PySide6-Essentials`.
- `pyproject.toml` describe un **paquete** que se construye (`python -m build`) y se instala en otros proyectos: su nombre, su versión, sus dependencias y qué módulos lleva. `requirements.txt` es la lista de librerías, con su versión, de una **aplicación**, para reproducir su entorno con `pip install -r requirements.txt`; valora es una aplicación, no un paquete para otros proyectos.

([Semana 10 de valora](../proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación), [A32, paso 4](actividades/A32-probar-documentar-y-empaquetar.md#paso-4--documentar-los-componentes), [A32, paso 5](actividades/A32-probar-documentar-y-empaquetar.md#paso-5--empaquetar-los-componentes), [UD3, apartado 4](apuntes.md#4-documentar-y-empaquetar) y [Documentar y empaquetar un componente](apuntes.md#documentar-y-empaquetar-un-componente).)
