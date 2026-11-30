# DI · Cuestionario C3 · soluciones

Las salidas son las reales: las que dan Python y pytest al ejecutar cada cambio sobre una copia del paso que indica la pregunta. Los tiempos de pytest y las direcciones de memoria cambian de un ordenador a otro.

## Cuestiones sobre los proyectos

### El Buscador del `bugtracker`

**1.** Parte del paso 7. Crea `senal.py` con este código y ejecútalo con `python senal.py`. Copia lo que sale por pantalla.

```python
import sys

from PySide6.QtWidgets import QApplication, QPushButton

from buscador import Buscador

app = QApplication(sys.argv)
buscador = Buscador()
boton = buscador.findChild(QPushButton)
buscador.busquedaCambiada.connect(lambda texto: print("Señal:", repr(texto)))

print("Limpiar activado:", boton.isEnabled())
buscador.texto = "Error"
buscador.texto = "Error"
print("Texto:", buscador.texto, "· Limpiar activado:", boton.isEnabled())
buscador.limpiar()
buscador.limpiar()
print("Después de limpiar:", repr(buscador.texto), "· Limpiar activado:", boton.isEnabled())
```

Se cambia el texto dos veces y se limpia dos veces: ¿por qué solo salen dos líneas `Señal:`? ¿Qué cadena de llamadas hay desde `buscador.texto = "Error"` hasta que se ejecuta la `lambda`? ¿Quién activa y desactiva «Limpiar»?

**Respuesta.**

```
Limpiar activado: False
Señal: 'Error'
Texto: Error · Limpiar activado: True
Señal: ''
Después de limpiar: '' · Limpiar activado: False
```

`buscador.texto = "Error"` ejecuta el setter de la propiedad, `_set_texto`, que hace `self._caja.setText("Error")`; la caja cambia y emite `textChanged`; esa señal está conectada a `_al_cambiar_texto`, que emite `busquedaCambiada("Error")`, y la `lambda` conectada a ella imprime. La segunda vez el texto ya es «Error»: la caja no cambia, no emite `textChanged` y no hay señal. Con `limpiar()` pasa lo mismo: la primera vez el texto pasa a `''` y se avisa; la segunda ya estaba vacío. «Limpiar» lo gestiona el propio componente: empieza desactivado (`setEnabled(False)` en `__init__`) y `_al_cambiar_texto` hace `setEnabled(texto != "")` con cada cambio ([apuntes, apartado 2](../UD3-componentes-reutilizables/apuntes.md#2-propiedades-métodos-y-señales-propias)).

**2.** Parte del paso 7. Crea `etiqueta.py` con este código, que crea el `Buscador` como lo crea el código que genera Qt Designer, con el padre como primer argumento:

```python
import sys

from PySide6.QtWidgets import QApplication, QLabel, QWidget

from buscador import Buscador

app = QApplication(sys.argv)
padre = QWidget()
buscador = Buscador(padre)          # así lo crea el código que genera Qt Designer
print("Etiqueta:", repr(buscador.findChild(QLabel).text()))
print("¿Está dentro de padre?", buscador.parent() is padre)
```

Ejecútalo y copia lo que sale. Después, en `buscador.py`, vuelve a poner el `__init__` del paso 6:

```python
    def __init__(self, etiqueta="&Buscar:", parent=None):
```

Ejecuta otra vez `python etiqueta.py` y copia lo que sale. ¿Qué recibe ahora `etiqueta`, y qué recibe `parent`? ¿Por qué no hay ningún error?

**Respuesta.**

Con el `__init__` del paso 7:

```
Etiqueta: '&Buscar:'
¿Está dentro de padre? True
```

Con el del paso 6:

```
Etiqueta: ''
¿Está dentro de padre? False
```

`Buscador(padre)` pasa un solo argumento, por posición: va al **primer** parámetro. Con el orden del paso 6, `etiqueta` recibe el widget `padre` y `parent` se queda en `None`, así que el `Buscador` no está dentro de nadie. Y `QLabel(etiqueta)` es `QLabel(padre)`: crear una etiqueta pasándole un widget es crearla **vacía** con ese padre, algo que Qt permite. Por eso no hay error: todo es válido, pero «Buscar:» no sale. Por eso un componente que se va a colocar en Qt Designer recibe `parent` primero, como todos los controles de Qt ([paso 7](../proyectos/2-bugtracker/guia.md#paso-7--el-buscador-en-qt-designer) y [ampliación de la UD2, apartado 2](../UD2-pyside6-y-qt-designer/apuntes-ampliacion.md#2-usar-un-componente-propio-desde-qt-designer)).

**3.** Parte del paso 8. Crea `test_pregunta.py` con este código y ejecútalo con `python -m pytest test_pregunta.py -v`. Copia las dos líneas que empiezan por `test_pregunta.py::`, la línea que empieza por `E       AssertionError` y la última línea.

```python
from PySide6.QtWidgets import QLineEdit

from buscador import Buscador


def test_cada_tecla_avisa(qtbot):
    buscador = Buscador()
    qtbot.addWidget(buscador)
    recibidos = []
    buscador.busquedaCambiada.connect(recibidos.append)
    qtbot.keyClicks(buscador.findChild(QLineEdit), "Error")
    assert recibidos == ["E", "Er", "Err", "Erro", "Error"]


def test_quita_los_espacios(qtbot):
    buscador = Buscador()
    qtbot.addWidget(buscador)
    buscador.texto = "  Media  "
    assert buscador.texto == "Media"
```

¿Por qué `busquedaCambiada` llega cinco veces al teclear «Error»? La prueba que falla, ¿descubre un error del `Buscador` o está mal planteada? ¿Qué prueba de `test_buscador.py` dice lo contrario?

**Respuesta.**

```
test_pregunta.py::test_cada_tecla_avisa PASSED                           [ 50%]
test_pregunta.py::test_quita_los_espacios FAILED                         [100%]
E       AssertionError: assert '  Media  ' == 'Media'
========================= 1 failed, 1 passed in 0.12s =========================
```

`qtbot.keyClicks` escribe tecla a tecla, como una persona: cada letra cambia el texto de la caja, y cada cambio emite `textChanged` y, con él, `busquedaCambiada`. Por eso llegan cinco avisos, cada uno con el texto que hay en ese momento. La prueba que falla está mal planteada: el `Buscador` no recorta los espacios, y no tiene que hacerlo. Lo dice `test_los_espacios_se_conservan`, uno de los valores límite: el componente da el texto tal cual y decide quien lo usa. Una prueba comprueba lo que el componente **debe** hacer, y por eso primero hay que tener claro qué debe hacer ([apuntes, apartado 3](../UD3-componentes-reutilizables/apuntes.md#3-pruebas-unitarias)). Al terminar, se borra `test_pregunta.py`: si no, `python -m pytest` también la ejecuta.

**4.** Parte del paso 8. En `buscador.py`, dentro de `_al_cambiar_texto`, cambia la línea

```python
        self.busquedaCambiada.emit(texto)
```

por

```python
        pass
```

Ejecuta `python -m pytest -v` y copia las ocho líneas que empiezan por `test_buscador.py::` y la última línea. ¿Por qué fallan esas dos pruebas? `test_el_mismo_texto_no_vuelve_a_avisar` también trata de la señal: ¿por qué sigue pasando, si el `Buscador` ya no avisa nunca?

**Respuesta.**

```
test_buscador.py::test_valor_por_defecto PASSED                          [ 12%]
test_buscador.py::test_escribir_cambia_la_propiedad PASSED               [ 25%]
test_buscador.py::test_cambiar_la_propiedad_emite_la_senal FAILED        [ 37%]
test_buscador.py::test_limpiar_borra_el_texto_y_avisa FAILED             [ 50%]
test_buscador.py::test_el_mismo_texto_no_vuelve_a_avisar PASSED          [ 62%]
test_buscador.py::test_los_espacios_se_conservan PASSED                  [ 75%]
test_buscador.py::test_un_texto_muy_largo_se_conserva_entero PASSED      [ 87%]
test_buscador.py::test_la_etiqueta_lleva_a_la_caja PASSED                [100%]
========================= 2 failed, 6 passed in 2.19s =========================
```

Las dos que fallan esperan la señal con `qtbot.waitSignal(…, timeout=1000)`: la señal no llega, y al pasar un segundo fallan con `pytestqt.exceptions.TimeoutError: Signal  not emitted after 1000 ms`. Por eso tardan más. La propiedad sigue funcionando (la caja tiene el texto), pero la ventana ya no se enteraría de nada: la tabla no se filtraría. `test_el_mismo_texto_no_vuelve_a_avisar` comprueba con `assertNotEmitted` que **no** llega la señal, y ahora no llega nunca: pasa aunque el componente esté roto. Por eso se necesitan las dos clases de prueba, la que espera la señal y la que comprueba que no sobra, y por eso hay que ver fallar cada prueba alguna vez ([apuntes, apartado 3](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan)).

**5.** Parte del paso 9, con las incidencias de ejemplo. Sin cambiar nada, ejecuta `python main.py`, escribe `error` en el Buscador y cierra la ventana. Después, en el `__init__` de `main.py`, mueve la línea `self.restaurar_estado()` (con sus dos comentarios) de donde está, al final, a justo antes de `self.cargar_incidencias()`. Vuelve a ejecutar `python main.py`. ¿Qué dice el Buscador, qué filas tiene la tabla y qué dice la barra de estado? ¿Por qué el recuento no coincide con la tabla?

**Respuesta.** El Buscador dice `error` y la tabla está filtrada: tiene una fila, «Error al abrir la base de datos», de las cinco. Pero la barra de estado dice **«Incidencias con «error»: 0»**. Con el orden original decía «Incidencias con «error»: 1».

Al restaurar, `self.buscador.texto = "error"` emite `busquedaCambiada`, y eso llama, en este orden, a `setFilterFixedString` del proxy y a `mostrar_resultados`, que cuenta las filas del proxy. Si se restaura antes de `cargar_incidencias()`, el modelo todavía está vacío: el proxy cuenta 0 y la barra escribe 0. Después se cargan las incidencias, y el filtro, que el proxy conserva, se aplica a las filas nuevas: la tabla sale bien filtrada, pero nadie vuelve a contar. Por eso el estado se restaura lo último, con los datos cargados y todo conectado ([apuntes, apartado 6](../UD3-componentes-reutilizables/apuntes.md#restaurar-el-estado-al-final)).

**6.** Parte del paso 9, con las incidencias de ejemplo. Sin cambiar nada, ejecuta `python main.py`, escribe `error` en el Buscador y cierra la ventana. Después, en `main.py`, cambia el nombre del método `closeEvent` por `close_event`:

```python
    def close_event(self, evento):
```

Ejecuta `python main.py`, cambia el texto del Buscador por `csv`, cierra la ventana y vuelve a abrirla. ¿Qué texto tiene el Buscador al abrirse la segunda vez? ¿Por qué ya no se guarda nada, si el código del método no ha cambiado? ¿Por qué no hay ningún error?

**Respuesta.** Al abrirse la primera vez con el cambio, el Buscador dice `error`, y al escribir `csv` la barra dice «Incidencias con «csv»: 1». Pero al volver a abrir, el Buscador vuelve a decir **`error`**, no `csv`: lo último que se guardó fue antes del cambio.

`closeEvent` es un **manejador de evento**: Qt llama al método con ese nombre exacto al cerrar la ventana. No se conecta con `connect`; Qt lo busca por su nombre. `close_event` es, para Qt, un método más que nadie llama, y al cerrar se ejecuta el `closeEvent` de `QMainWindow`, que cierra sin guardar. No hay error porque añadir a una clase un método con cualquier nombre es válido ([apuntes, apartado 6](../UD3-componentes-reutilizables/apuntes.md#6-recordar-el-estado-qsettings-y-closeevent) y [apartado 8](../UD3-componentes-reutilizables/apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio)).

**7.** Parte del paso 10. Ejecuta esta orden y copia lo que sale:

```powershell
python -c "import buscador; print(buscador.Buscador.limpiar.__doc__); print(buscador.Buscador.texto.__doc__); print(buscador.Buscador._al_cambiar_texto.__doc__)"
```

¿De qué parte de `buscador.py` sale cada uno de los tres textos? ¿Por qué el último es `None`, y por qué no hace falta documentarlo? ¿Dónde se ve esta misma documentación, junta, sin abrir el archivo?

**Respuesta.**

```
Borra el texto y devuelve el foco a la caja.

        Como el texto cambia, se emite busquedaCambiada con "" (si ya estaba vacío, no).
        
El texto que se busca (str). Valor por defecto: "" (vacío).
None
```

El primero es el *docstring* de `limpiar()`, el texto entre `"""` justo debajo de su `def`. El segundo, el `doc=` de `texto = Property(…)`. `_al_cambiar_texto` no tiene *docstring*: solo lleva comentarios (`#`), que Python no guarda, y por eso da `None`. No hace falta documentarlo para quien usa el componente porque empieza por `_`: es interno y no forma parte de la API pública (*Application Programming Interface*, interfaz de programación). Todo junto, con el *docstring* de la clase, lo enseña `python -c "import buscador; help(buscador.Buscador)"`, y lo completa `README-buscador.md` ([apuntes, apartado 4](../UD3-componentes-reutilizables/apuntes.md#4-documentar-y-empaquetar)).

**8.** Parte del paso 10. Construye el paquete y mira qué lleva:

```powershell
python -m build
python -m zipfile -l dist\buscador_dam-0.1.0-py3-none-any.whl
```

Copia la última línea de `python -m build` y los nombres de los archivos que lleva el `.whl`. La copia tiene también `main.py`, `bd.py` y `test_buscador.py`: ¿por qué no están en el paquete? Al instalar el `.whl` en otro proyecto con `pip install`, ¿qué se instala además del `Buscador`, y qué línea de `pyproject.toml` lo dice?

**Respuesta.**

```
Successfully built buscador_dam-0.1.0.tar.gz and buscador_dam-0.1.0-py3-none-any.whl
```

Los archivos del `.whl` (en la lista salen también la fecha y el tamaño de cada uno):

```
buscador.py
buscador_dam-0.1.0.dist-info/METADATA
buscador_dam-0.1.0.dist-info/WHEEL
buscador_dam-0.1.0.dist-info/top_level.txt
buscador_dam-0.1.0.dist-info/RECORD
```

En el paquete solo entra lo que dice `pyproject.toml`: `py-modules = ["buscador"]`. `main.py`, `bd.py` y las pruebas son de la aplicación, no del componente; por eso el `Buscador` no puede importar nada de ellos, o no funcionaría en otro proyecto. La carpeta `dist-info` describe el paquete: su nombre, su versión y sus dependencias. Al instalarlo, `pip` instala también **PySide6-Essentials**, por la línea `dependencies = ["PySide6-Essentials"]` ([apuntes, apartado 4](../UD3-componentes-reutilizables/apuntes.md#4-documentar-y-empaquetar)).

### El `SelectorNota` de `valora-qt`

**9.** Crea `propiedad.py` con este código:

```python
import sys

from PySide6.QtWidgets import QApplication

from selector_nota import SelectorNota

app = QApplication(sys.argv)
selector = SelectorNota()
selector.nota = 9
print("Con selector.nota = 9:", selector.nota)
selector.setProperty("nota", 2)
print("Con setProperty:", selector.nota, "· property:", selector.property("nota"))
meta = selector.metaObject()
propiedad = meta.property(meta.indexOfProperty("nota"))
print("¿Qt conoce «nota»?", propiedad.isValid(), "· ¿avisa de sus cambios?", propiedad.hasNotifySignal())
```

Ejecútalo con `python propiedad.py` en una copia del paso 2 y en una copia del paso 3, y copia lo que sale en cada una. ¿Por qué `selector.nota = 9` da 5 en las dos? ¿Por qué `setProperty("nota", 2)` cambia la nota en los dos pasos? ¿Qué añade, en el paso 3, `notify=notaCambiada` en la línea `nota = Property(…)`?

**Respuesta.**

En el paso 2:

```
Con selector.nota = 9: 5
Con setProperty: 2 · property: 2
¿Qt conoce «nota»? True · ¿avisa de sus cambios? False
```

En el paso 3:

```
Con selector.nota = 9: 5
Con setProperty: 2 · property: 2
¿Qt conoce «nota»? True · ¿avisa de sus cambios? True
```

En los dos pasos, `selector.nota = 9` ejecuta el setter, `_set_nota`, que limita el valor con `max(0, min(5, valor))`: se queda en 5. Desde el paso 2, `nota = Property(int, _get_nota, _set_nota)` es una propiedad **de Qt**: Qt la conoce (`metaObject()` la encuentra), y `setProperty("nota", 2)` pasa por el setter, así que la nota pasa a 2. Con `property` de Python, Qt no la conocería y `setProperty` no pasaría por el setter. En el paso 3, `notify=notaCambiada` dice a Qt qué señal avisa de los cambios de la propiedad: por eso `hasNotifySignal()` da `True`. La ventana conecta esa señal, `notaCambiada`, con `actualizar_guardar` ([apuntes, apartado 7](../UD3-componentes-reutilizables/apuntes.md#7-un-componente-por-herencia-selectornota)).

**10.** Parte del paso 3. En el bucle de `__init__` de `selector_nota.py`, quita `valor=valor` de la `lambda`:

```python
            estrella.clicked.connect(lambda _=False: self._set_nota(valor))
```

Ejecuta `python -m pytest test_selector_nota.py -v` y copia las cinco líneas que empiezan por `test_selector_nota.py::`, la línea que empieza por `E       AssertionError` y la última línea. ¿Por qué el clic en la cuarta estrella da un 5? ¿Qué nota daría un clic en la primera?

**Respuesta.**

```
test_selector_nota.py::test_empieza_sin_nota PASSED                      [ 20%]
test_selector_nota.py::test_clic_en_la_cuarta_estrella FAILED            [ 40%]
test_selector_nota.py::test_teclado PASSED                               [ 60%]
test_selector_nota.py::test_limpiar PASSED                               [ 80%]
test_selector_nota.py::test_lo_que_lee_el_lector_de_pantalla PASSED      [100%]
E       AssertionError: assert [5] == [4]
========================= 1 failed, 4 passed in 0.14s =========================
```

Sin `valor=valor`, la `lambda` no guarda el número de su vuelta: usa la variable `valor` del bucle cuando se ejecuta, al hacer clic. Para entonces el bucle ya ha terminado y `valor` vale 5, el último. Las cinco estrellas dan un 5: también la primera. Con `valor=valor`, el valor se copia en un parámetro de la `lambda` en el momento de crearla, y cada estrella recuerda el suyo. El teclado no se entera, porque no usa las `lambda` ([apuntes, apartado 8](../UD3-componentes-reutilizables/apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio)).

**11.** Parte del paso 3. Crea `teclas.py` con este código, una ventana que dice qué teclas le llegan:

```python
import sys

from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

from selector_nota import SelectorNota


class Ventana(QWidget):
    # La ventana también tiene su keyPressEvent: dice qué teclas le llegan
    def keyPressEvent(self, evento):
        print("  A la ventana le llega:", Qt.Key(evento.key()).name)


app = QApplication(sys.argv)
ventana = Ventana()
selector = SelectorNota()
QVBoxLayout(ventana).addWidget(selector)
selector.notaCambiada.connect(lambda nota: print("  notaCambiada:", nota))

print("Tecla 4:")
QTest.keyClick(selector, Qt.Key_4)
print("Intro:")
QTest.keyClick(selector, Qt.Key_Return)
print("Nota final:", selector.nota)
```

`QTest.keyClick` pulsa una tecla con el foco en el selector. Ejecútalo y copia lo que sale. Después, en el `keyPressEvent` de `selector_nota.py`, cambia la última línea, `super().keyPressEvent(evento)`, por `pass`, vuelve a ejecutarlo y copia lo que sale. ¿Por qué el `4` no llega nunca a la ventana? ¿Qué deja de funcionar en `valora-qt` si el `Intro` no llega a la ventana?

**Respuesta.**

Con el `keyPressEvent` del paso 3:

```
Tecla 4:
  notaCambiada: 4
Intro:
  A la ventana le llega: Key_Return
Nota final: 4
```

Con `pass`:

```
Tecla 4:
  notaCambiada: 4
Intro:
Nota final: 4
```

Las teclas llegan primero al control con el foco. El `4` lo usa el selector (`Qt.Key_1 <= tecla <= Qt.Key_5`): cambia la nota y no lo pasa a nadie. El `Intro` no lo usa, y `super().keyPressEvent(evento)` lo deja seguir su camino hasta el control que lo contiene, la ventana. Con `pass`, el selector se queda con todas las teclas y la ventana no recibe el `Intro`, sin ningún error. En `valora-qt`, `Intro` en las estrellas guarda la valoración: con el foco en un selector, dejaría de guardar ([apuntes, apartado 8](../UD3-componentes-reutilizables/apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio)).

**12.** Parte del paso 3. Crea `paradas.py` con este código: una ventana con dos selectores y un botón, que recorre los controles en el orden de `Tab` y apunta en cuáles se para.

```python
import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QPushButton, QVBoxLayout, QWidget

from selector_nota import SelectorNota

app = QApplication(sys.argv)
ventana = QWidget()
capa = QVBoxLayout(ventana)
for nombre in ("docente", "materiales"):
    selector = SelectorNota()
    selector.setAccessibleName(f"Nota de {nombre}")
    capa.addWidget(selector)
capa.addWidget(QPushButton("Guardar"))
ventana.show()

# Recorre la cadena de foco, como Tab, y apunta los controles que se paran con Tab
paradas = []
control = ventana.nextInFocusChain()
while control is not ventana:
    if control.focusPolicy() & Qt.FocusPolicy.TabFocus:
        paradas.append(control.accessibleName() or control.text() or type(control).__name__)
    control = control.nextInFocusChain()
print("Paradas con Tab:", len(paradas))
print(paradas)
```

Ejecútalo y copia lo que sale. Después, en el bucle de `__init__` de `selector_nota.py`, borra la línea `estrella.setFocusPolicy(Qt.NoFocus)`, vuelve a ejecutarlo y copia lo que sale. ¿De dónde salen las paradas nuevas? ¿Por qué es peor para quien usa el teclado o un lector de pantalla?

**Respuesta.**

Con el paso 3:

```
Paradas con Tab: 3
['Nota de docente', 'Nota de materiales', 'Guardar']
```

Sin `NoFocus` en las estrellas:

```
Paradas con Tab: 13
['Nota de docente', '☆', '☆', '☆', '☆', '☆', 'Nota de materiales', '☆', '☆', '☆', '☆', '☆', 'Guardar']
```

Un `QToolButton` recibe el foco con `Tab` de serie. Sin `NoFocus`, cada estrella es una parada: cinco por selector, además del propio selector (`StrongFocus`). Para llegar a «Guardar» hacen falta 13 pulsaciones en lugar de 3, y cada estrella, para el lector de pantalla, es un botón sin nombre que solo dice «☆», sin la nota ni la categoría. Con `NoFocus`, el foco lo tiene el selector entero, que se maneja con `1` a `5` y las flechas, tiene nombre («Nota de docente») y descripción («Sin nota», «4 de 5») ([apuntes, apartado 8](../UD3-componentes-reutilizables/apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio)).

## Cuestiones sobre los apuntes

**13.** ¿Qué diferencia hay entre crear un componente por herencia y por composición? ¿Cómo está hecho el `Buscador` y cómo el `SelectorNota`? ¿Por qué lo interno de los dos empieza por `_`?

**Respuesta.** *([apuntes, apartado 1](../UD3-componentes-reutilizables/apuntes.md#1-qué-es-un-componente-reutilizable) y [apartado 7](../UD3-componentes-reutilizables/apuntes.md#7-un-componente-por-herencia-selectornota))* Por herencia, se parte de un control que ya existe y se amplía: la clase hija tiene todo lo de la madre sin escribirlo. Por composición, se hace un control nuevo que contiene otros y los coordina. El `Buscador` es composición pura: hereda de `QWidget`, que no añade nada, y contiene una etiqueta, una caja de texto y un botón. El `SelectorNota` usa las dos: hereda de `QFrame` (es un `QFrame`, con su marco) y contiene cinco `QToolButton` y una `QLabel`. Lo interno (`_caja`, `_boton`, `_nota`, `_dibujar`) empieza por `_` porque no forma parte de la API pública: quien usa el componente solo usa sus propiedades, sus métodos y sus señales, y así el componente se puede cambiar por dentro sin romper las aplicaciones que lo usan.

**14.** ¿Qué diferencia hay entre una señal, como `notaCambiada`, y un manejador de evento, como `keyPressEvent` o `closeEvent`? ¿Por qué un manejador de evento no se conecta con `connect`?

**Respuesta.** *([apuntes, apartado 8](../UD3-componentes-reutilizables/apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio))* Una señal avisa hacia fuera de que ha pasado algo: se conecta con `connect`, y la pueden recibir todos los que se conecten (la ventana se entera de que ha cambiado la nota). Un manejador de evento es un método que Qt llama en la propia clase cuando pasa algo (una tecla, recibir el foco, cerrar la ventana): se redefine con ese nombre exacto, y solo hay uno, el de la clase, que decide qué hacer y pasa a `super()` lo que no usa. No se conecta porque Qt ya sabe a qué método llamar por su nombre.

**15.** ¿Qué tiene que incluir una estrategia de pruebas de un componente? Propón tres casos de prueba para el `SelectorNota` que no estén en `test_selector_nota.py`, y di qué hace falta de `qtbot` para cada uno.

**Respuesta.** *([apuntes, apartado 3](../UD3-componentes-reutilizables/apuntes.md#3-pruebas-unitarias))* Qué se prueba: el valor por defecto, cada propiedad, cada señal, cada método y los valores límite, con una prueba para cada cosa y un nombre que diga cuál. Tres casos, por ejemplo:

| Caso | Qué se comprueba | Qué se usa de `qtbot` |
|---|---|---|
| `selector.nota = -3` | Se queda en 0 (valor límite por abajo) | `addWidget` |
| Con la nota en 1, la flecha izquierda | Sigue en 1 y no emite `notaCambiada` | `keyClick` y `assertNotEmitted` |
| `selector.nota = 3` | Emite `notaCambiada` con 3 | `waitSignal` y `espera.args` |

Cualquier caso del mismo tipo vale si comprueba una sola cosa y no repite los cinco del archivo ni el de la flecha derecha con la nota en 5.

**16.** ¿Qué se guarda con `QSettings` y qué en la base de datos? Pon un ejemplo de cada uno en el `bugtracker`. ¿Qué diferencia hay entre `pyproject.toml` y `requirements.txt`?

**Respuesta.** *([apuntes, apartado 6](../UD3-componentes-reutilizables/apuntes.md#6-recordar-el-estado-qsettings-y-closeevent) y [apartado 4](../UD3-componentes-reutilizables/apuntes.md#4-documentar-y-empaquetar))* `QSettings` guarda las preferencias y el estado de la interfaz: en el `bugtracker`, el tamaño y la posición de la ventana, la última búsqueda y el orden de la tabla. Si se pierden, la aplicación abre como la primera vez. La base de datos guarda los datos de la aplicación, las incidencias: si se pierde, se pierde el trabajo. `pyproject.toml` describe un **paquete** que se va a instalar en otros proyectos: su nombre, versión, dependencias y módulos, y con él `python -m build` crea el `.whl`. `requirements.txt` es la lista de librerías de una **aplicación**, para reproducir su entorno con `pip install -r requirements.txt`.
