# DI · Cuestionario C4 · soluciones

Las salidas son las reales: las que dan Python y pytest al ejecutar cada cambio sobre una copia de los archivos de `pasos\pasoN\` de `valora-qt`, sin cámara. Los tiempos de pytest (`in 2.57s`) cambian de un equipo a otro y de una vez a otra.

## Cuestiones sobre los proyectos

### Ver qué reconoce el modelo y el detector de gestos

**1.** En una copia del **paso 6**, crea `probar_describir.py` con este código y ejecútalo. Hace con `describir` lo mismo que `ver_modelo.py` con cada fotograma, pero con resultados inventados, sin cámara ni modelo:

```python
from types import SimpleNamespace

from ver_modelo import describir


def resultado(*gestos):
    """Un resultado como el del modelo: una mano con sus gestos, del más probable al menos."""
    if not gestos:
        return SimpleNamespace(gestures=[])
    return SimpleNamespace(gestures=[[SimpleNamespace(category_name=g, score=s) for g, s in gestos]])


print(describir(resultado()))
print(describir(resultado(("Thumb_Up", 0.83), ("Victory", 0.1))))
print(describir(resultado(("None", 0.71))))
print(describir(resultado(("Victory", 0.42))))
```

Copia lo que sale. ¿Qué significa cada resultado? ¿Cuál de los cuatro daría por bueno el detector del paso 7, y por qué no los otros? ¿Por qué `from ver_modelo import describir` no abre la cámara? ¿Por qué `ver_modelo.py` puede leer la cámara con un `while True` y `gestos.py` no?

**Respuesta.**

```
('Sin mano', 0.0)
('Thumb_Up', 0.83)
('None', 0.71)
('Victory', 0.42)
```

| Resultado | Qué significa |
|---|---|
| `('Sin mano', 0.0)` | `gestures` está vacía: no hay ninguna mano en la imagen |
| `('Thumb_Up', 0.83)` | De la primera mano, el gesto **más probable** (`gestures[0][0]`): pulgar arriba, con confianza 0,83. La victoria, con 0,1, no se mira |
| `('None', 0.71)` | Hay una mano, pero no hace ninguno de los siete gestos conocidos: el modelo lo dice con la clase `None` |
| `('Victory', 0.42)` | Una victoria, pero el modelo no está seguro: confianza 0,42 |

El detector solo se queda con el pulgar arriba: `_leer_fotograma` exige `mejor.category_name != "None"` y `mejor.score > 0.6`. `None` es una clase más del modelo, con su confianza, y no es un gesto; la victoria con 0,42 no pasa el **umbral**. Y aun el pulgar, solo cuenta si se ve en cinco fotogramas seguidos. Importar no abre la cámara porque la cámara se abre en `main()`, y `main()` solo se llama dentro de `if __name__ == "__main__":`, que es falso cuando el archivo se importa. `ver_modelo.py` no tiene ventana de Qt: puede quedarse dando vueltas en su bucle. Dentro de una aplicación de Qt, mientras el `while True` gira, el bucle de eventos no atiende los clics ni redibuja, y la ventana se congela: por eso `gestos.py` usa un `QTimer`, que llama a `_leer_fotograma` cada 66 ms y deja trabajar a Qt entre una llamada y otra ([apuntes, apartado 2](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo) y [apartado 8](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#8-una-interfaz-natural-dentro-de-una-aplicación-de-qt)).

**2.** En una copia del **paso 7**, cambia en `gestos.py` la línea

```python
    CONFIRMAR = 5          # fotogramas seguidos con el mismo gesto para darlo por bueno
```

por

```python
    CONFIRMAR = 3          # fotogramas seguidos con el mismo gesto para darlo por bueno
```

Ejecuta `python -m pytest test_gestos.py -v` y copia las seis líneas que empiezan por `test_gestos.py::` y la última. ¿Por qué fallan esas dos pruebas y las demás no? Con la cámara, ¿qué se notaría con `CONFIRMAR = 3`: más falsos positivos o menos? ¿Cuánto tiempo hay que mantener ahora un gesto, a unos 15 fotogramas por segundo?

**Respuesta.**

```
test_gestos.py::test_un_gesto_cuenta_al_quinto_fotograma FAILED          [ 16%]
test_gestos.py::test_mantener_el_gesto_cuenta_una_sola_vez PASSED        [ 33%]
test_gestos.py::test_para_repetirlo_hay_que_bajar_la_mano PASSED         [ 50%]
test_gestos.py::test_un_fotograma_suelto_no_cuenta FAILED                [ 66%]
test_gestos.py::test_con_poca_confianza_no_cuenta PASSED                 [ 83%]
test_gestos.py::test_con_confianza_suficiente_cuenta PASSED              [100%]
========================= 2 failed, 4 passed in 1.99s =========================
```

Las dos que fallan esperan que **menos de cinco** fotogramas no avisen: `test_un_gesto_cuenta_al_quinto_fotograma` da cuatro pulgares y espera `[]`, y `test_un_fotograma_suelto_no_cuenta` da tres pulgares, una victoria y otros tres. Con `CONFIRMAR = 3`, los tres primeros pulgares ya bastan y las dos reciben `['Thumb_Up']`. Las otras cuatro usan cinco fotogramas o más (5, 10 o 30), y con tres también avisan una vez. Con la cámara habría **más falsos positivos**: un gesto que el modelo ve un momento al pasar la mano de un gesto a otro tiene más fácil durar tres fotogramas que cinco. Tres fotogramas cada 66 ms son unos 0,2 segundos, en lugar de un tercio de segundo. La prueba que falla es la que protege la decisión de diseño: si alguien cambia la confirmación sin querer, la batería lo dice ([apuntes, apartado 4](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#4-los-gestos-de-la-mano)).

**3.** En una copia del **paso 7**, crea `secuencias.py` con este código y ejecútalo. Cada secuencia es lo que el modelo ve en fotogramas seguidos (`None`: ningún gesto):

```python
from PySide6.QtCore import QCoreApplication

from gestos import DetectorGestos

app = QCoreApplication([])


def avisos(secuencia):
    """Los gestos de los que avisa un detector nuevo, si el modelo ve esta secuencia de fotogramas."""
    detector = DetectorGestos()
    lista = []
    detector.gestoDetectado.connect(lista.append)
    for gesto in secuencia:
        detector._procesar(gesto)
    return lista


print("A:", avisos(["Thumb_Up"] * 7 + ["Victory"] * 5 + ["Thumb_Up"] * 5))
print("B:", avisos(["Thumb_Up"] * 5 + ["Victory"] * 2 + ["Thumb_Up"] * 5))
print("C:", avisos(["Thumb_Up"] * 5 + [None] * 4 + ["Thumb_Up"] * 5))
print("D:", avisos(["Thumb_Up"] * 5 + [None] * 5 + ["Thumb_Up"] * 5))
```

Copia lo que sale. Explica cada resultado con `_candidato`, `_repeticiones` y `_ultimo`. ¿Por qué en B el segundo pulgar no cuenta, si entre los dos hay una victoria? ¿Qué diferencia hay entre C y D?

**Respuesta.**

```
A: ['Thumb_Up', 'Victory', 'Thumb_Up']
B: ['Thumb_Up']
C: ['Thumb_Up']
D: ['Thumb_Up', 'Thumb_Up']
```

`_candidato` es el gesto que se está contando, `_repeticiones` cuántas veces seguidas se ha visto y `_ultimo` el último gesto **confirmado**. Se avisa solo cuando `_repeticiones` llega a 5 y el gesto es distinto de `_ultimo`.

- **A.** Al quinto pulgar se avisa y `_ultimo` pasa a `Thumb_Up`; el sexto y el séptimo no avisan (6 y 7 no son 5). Las cinco victorias llegan a 5 y son distintas de `_ultimo`: aviso. Los cinco pulgares del final, distintos de `Victory`: aviso.
- **B.** Las dos victorias cambian `_candidato`, pero se quedan en 2 repeticiones: no se confirman y `_ultimo` sigue siendo `Thumb_Up`. Al quinto pulgar del final, el gesto es igual a `_ultimo`: no se avisa. Una victoria de dos fotogramas es como un falso positivo al mover la mano, y por eso no cuenta.
- **C y D.** «Bajar la mano» también se tiene que confirmar: con `None` cinco veces seguidas, `_ultimo` pasa a `None` (sin aviso, porque `gesto is not None` es falso), y el pulgar siguiente vuelve a avisar. Con solo cuatro, `_ultimo` sigue siendo `Thumb_Up`, y el segundo pulgar no cuenta.

Con la cámara, a 15 fotogramas por segundo, hay que bajar la mano al menos un tercio de segundo para repetir un gesto ([apuntes, apartado 8](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#8-una-interfaz-natural-dentro-de-una-aplicación-de-qt)).

### Valorar con gestos

**4.** Crea `emitir.py` con este código, que emite la señal del detector como si hubiera visto cada gesto, y ejecútalo en una copia del **paso 8** y en otra del **paso 9**:

```python
"""Los gestos, sin cámara: se emite la señal del detector como si los hubiera visto."""
import sys
import tempfile
from pathlib import Path

from PySide6.QtWidgets import QApplication

import almacen

almacen.RUTA_BD = Path(tempfile.mkdtemp()) / "prueba.db"     # valora.db no se toca
almacen.crear_bd()

from ventana_gestos import VentanaConGestos

app = QApplication(sys.argv)
ventana = VentanaConGestos()
ventana.show()

for gesto in ["Thumb_Down", "Thumb_Up", "Thumb_Up", "Pointing_Up", "Closed_Fist", "Victory", "Victory", "Victory"]:
    ventana.detector.gestoDetectado.emit(gesto)
    notas = [s.nota for s in ventana.selectores.values()]
    print(f"{gesto:12} {notas}  {ventana.ui.statusbar.currentMessage()}")
```

Copia lo que sale con cada paso. ¿Por qué el primer pulgar abajo da una estrella, si no había nota? ¿Por qué `Pointing_Up` no cambia el mensaje de la barra de estado? ¿Qué hace el puño en cada paso, y por qué? ¿Adónde va el foco con la tercera victoria? ¿Por qué el gesto cambia la nota igual que el teclado, sin que `ventana.py` sepa nada de gestos?

**Respuesta.**

Con el paso 8:

```
Thumb_Down   [1, 0, 0]  Pulgar abajo: Docente, 1 de 5
Thumb_Up     [2, 0, 0]  Pulgar arriba: Docente, 2 de 5
Thumb_Up     [3, 0, 0]  Pulgar arriba: Docente, 3 de 5
Pointing_Up  [3, 0, 0]  Pulgar arriba: Docente, 3 de 5
Closed_Fist  [3, 0, 0]  Pulgar arriba: Docente, 3 de 5
Victory      [3, 0, 0]  Victoria: Materiales, sin nota
Victory      [3, 0, 0]  Victoria: Clases, sin nota
Victory      [3, 0, 0]  Victoria: Docente, 3 de 5
```

Con el paso 9:

```
Thumb_Down   [1, 0, 0]  Pulgar abajo: Docente, 1 de 5
Thumb_Up     [2, 0, 0]  Pulgar arriba: Docente, 2 de 5
Thumb_Up     [3, 0, 0]  Pulgar arriba: Docente, 3 de 5
Pointing_Up  [3, 0, 0]  Pulgar arriba: Docente, 3 de 5
Closed_Fist  [0, 0, 0]  Puño: Docente, sin nota
Victory      [0, 0, 0]  Victoria: Materiales, sin nota
Victory      [0, 0, 0]  Victoria: Clases, sin nota
Victory      [0, 0, 0]  Victoria: Docente, sin nota
```

- **El primer pulgar abajo:** `max(1, selector.nota - 1)` es `max(1, -1)`, 1. Como la flecha izquierda, nunca baja de 1: para quitar la nota hay otro camino.
- **`Pointing_Up`:** cae en el último `else`, que hace `return` antes del `showMessage`: no cambia nada y se queda el mensaje anterior.
- **El puño:** en el paso 8 tampoco hace nada, por el mismo `else`. En el paso 9 llega el «Hazlo tú» del paso 8: `selector.limpiar()`, que deja la nota en 0, y el mensaje «Puño: Docente, sin nota».
- **La tercera victoria:** después de clases vuelve a docente, por el `%`: `(2 + 1) % 3` es 0.
- **La misma puerta:** `aplicar_gesto` cambia `selector.nota`, la propiedad del componente, la misma que usan el ratón y el teclado: el selector se redibuja, emite `notaCambiada` y la ventana activa o desactiva «Guardar» con la conexión que ya tenía. `VentanaConGestos` **hereda** de `VentanaPrincipal` y solo añade lo suyo: la aplicación es **multimodal** sin tocar `ventana.py` ([apuntes, apartado 8](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#8-una-interfaz-natural-dentro-de-una-aplicación-de-qt)).

**5.** En una copia del **paso 8**, crea `sin_camara.py` con este código y ejecútalo. Sustituye `iniciar()` del detector por una función que devuelve `False`, como si la cámara no se pudiera abrir, y marca la opción «Gestos de la mano»:

```python
"""Qué pasa al marcar «Gestos de la mano» si la cámara no se puede abrir."""
import sys
import tempfile
from pathlib import Path

from PySide6.QtWidgets import QApplication

import almacen

almacen.RUTA_BD = Path(tempfile.mkdtemp()) / "prueba.db"     # valora.db no se toca
almacen.crear_bd()

from ventana_gestos import VentanaConGestos

app = QApplication(sys.argv)
ventana = VentanaConGestos()
ventana.detector.iniciar = lambda: False          # como si la cámara no se pudiera abrir
ventana.accion_gestos.toggled.connect(lambda marcada: print("toggled:", marcada))

ventana.accion_gestos.trigger()                   # lo mismo que Ctrl + G o un clic en el menú
print("Marcada al final:", ventana.accion_gestos.isChecked())
print("Barra de estado:", repr(ventana.ui.statusbar.currentMessage()))
```

Copia lo que sale. ¿Cuántas veces se ejecuta `activar_gestos`, y con qué valor cada vez? ¿Por qué `toggled: False` sale **antes** que `toggled: True`? ¿Qué criterio de diseño de una interfaz natural cumple que la opción se desmarque sola? En la aplicación de verdad, ¿qué más vería la persona, que aquí no sale?

**Respuesta.**

```
toggled: False
toggled: True
Marcada al final: False
Barra de estado: 'Gestos desactivados'
```

`activar_gestos` se ejecuta **dos veces**. `trigger()` marca la acción y emite `toggled(True)`. Su primer slot es `activar_gestos(True)`, conectado en `__init__`: `iniciar()` devuelve `False`, y `setChecked(False)` desmarca la acción, que emite **en ese momento** `toggled(False)`. Esa segunda señal llama otra vez a `activar_gestos`, ahora con `False` (apaga el detector y escribe «Gestos desactivados»), y después a la `lambda` del programa, que escribe `toggled: False`. Solo cuando todo eso termina, la primera señal sigue con su segundo slot, la `lambda`, que escribe `toggled: True`. Los slots de una señal se llaman en el orden en que se conectaron, y una señal emitida dentro de un slot se atiende entera antes de seguir. Que la opción se desmarque cumple la **retroalimentación** y la **privacidad**: el menú no dice que la cámara está encendida si no lo está. En la aplicación, `iniciar()` emite antes `error` con el motivo, y `avisar_error` lo enseña en un aviso («No se ha podido abrir la cámara.»); aquí no sale porque `iniciar` se ha sustituido por una función que solo devuelve `False` ([apuntes, apartado 6](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio)).

### Pruebas de integración y de regresión

**6.** En una copia del **paso 9**, pon un `#` delante de esta línea del *fixture* `ventana` de `test_integracion.py`, para que las pruebas usen el `valora.db` de la carpeta:

```python
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
```

Ejecuta una vez `python -m pytest test_integracion.py -v` y copia las cinco líneas que empiezan por `test_integracion.py::` y la última. Después, mira qué ha quedado en la base de datos con la consulta de `DATOS.md`:

```powershell
python -c "import sqlite3; c = sqlite3.connect('valora.db'); print(c.execute('SELECT * FROM valora').fetchall()); print(c.execute('SELECT * FROM pesos').fetchall())"
```

Copia lo que sale. ¿Por qué pasa la primera prueba y fallan las demás, si el código de la aplicación no ha cambiado? ¿Qué le pasaría al `valora.db` del proyecto si las pruebas se pasaran así? ¿Para qué sirven `tmp_path` y `monkeypatch`?

**Respuesta.**

```
test_integracion.py::test_lo_que_se_guarda_en_la_ventana_llega_a_la_base_de_datos PASSED [ 20%]
test_integracion.py::test_el_resumen_de_la_ventana_es_el_del_modelo FAILED [ 40%]
test_integracion.py::test_los_pesos_del_dialogo_se_guardan_y_cambian_la_nota_global FAILED [ 60%]
test_integracion.py::test_lo_guardado_sigue_al_volver_a_abrir FAILED     [ 80%]
test_integracion.py::test_un_gesto_de_la_camara_cambia_la_nota_y_guarda FAILED [100%]
========================= 4 failed, 1 passed in 2.30s =========================
```

```
[(1, 4, 3, 5), (2, 4, 3, 5), (3, 2, 3, 3), (4, 4, 3, 5), (5, 2, 3, 3), (6, 5, 4, 3), (7, 1, 3, 3)]
[(1, 60, 20, 20)]
```

Todas las pruebas comparten ahora la misma base de datos. La primera empieza con `valora.db` vacío y pasa; cada una deja sus valoraciones, y la siguiente las encuentra: `test_el_resumen_de_la_ventana_es_el_del_modelo` espera `2 valoraciones` y ve 3 (`assert '3 valoraciones' == '2 valoraciones'`); la de los pesos calcula la nota global con más valoraciones (`'Nota global: 3.4' == 'Nota global: 3.2'`); la de volver a abrir ve `6 valoraciones`. Las siete filas son las de las cinco pruebas, y los pesos se han quedado en 60, 20 y 20. En el proyecto, las pruebas llenarían el `valora.db` de verdad con valoraciones inventadas y cambiarían sus pesos, y cada vez que se pasaran fallarían de otra forma. `tmp_path` es una carpeta temporal nueva para cada prueba, y `monkeypatch.setattr` cambia `almacen.RUTA_BD` solo mientras dura la prueba y lo deja como estaba al terminar: cada prueba empieza con una base de datos vacía y no depende de lo que hayan dejado otras ([apuntes, apartado 9](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural)).

**7.** En una copia del **paso 10**, cambia en `ventana_gestos.py` la línea de la victoria

```python
            categoria = CATEGORIAS[(CATEGORIAS.index(categoria) + 1) % len(CATEGORIAS)]
```

por esta, sin el `%`:

```python
            categoria = CATEGORIAS[CATEGORIAS.index(categoria) + 1]
```

Pasa la batería con `python -m pytest` y copia la última línea. Después crea `tres_victorias.py` con este código, ejecútalo y copia lo que sale:

```python
import sys
import tempfile
from pathlib import Path

from PySide6.QtWidgets import QApplication

import almacen

almacen.RUTA_BD = Path(tempfile.mkdtemp()) / "prueba.db"     # valora.db no se toca
almacen.crear_bd()

from ventana_gestos import VentanaConGestos

app = QApplication(sys.argv)
ventana = VentanaConGestos()
ventana.show()
for _ in range(3):
    ventana.detector.gestoDetectado.emit("Victory")
    print(ventana.ui.statusbar.currentMessage())
```

¿Por qué pasan todas las pruebas, si hay un error? ¿Qué error sale con la tercera victoria, y por qué la aplicación no se cierra? ¿Qué prueba añadirías a `test_ventana_gestos.py` para que la batería lo detecte?

**Respuesta.**

```
============================= 37 passed in 2.16s ==============================
```

```
Victoria: Materiales, sin nota
Victoria: Clases, sin nota
Traceback (most recent call last):
  File "C:\dam\di\c4\valora-qt-paso10\ventana_gestos.py", line 73, in aplicar_gesto
    categoria = CATEGORIAS[CATEGORIAS.index(categoria) + 1]
                ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
IndexError: tuple index out of range
Victoria: Clases, sin nota
```

(La ruta de la línea `File` es la de la copia.) Ninguna prueba hace una victoria **desde clases**: la única que usa victorias, `test_una_valoracion_entera_solo_con_gestos`, hace dos (de docente a materiales y de materiales a clases). Que pase toda la batería no quiere decir que no haya errores, sino que no hay errores **en lo que se prueba**. Con el foco en clases, el índice es 2, y `CATEGORIAS[3]` no existe en una tupla de tres: `IndexError`. La excepción salta dentro de un slot: PySide escribe el error y el programa sigue, pero `aplicar_gesto` se corta en esa línea, el foco no cambia y la barra repite el mensaje anterior. Para la persona, la victoria «deja de funcionar» al llegar a clases. La prueba que lo detecta, al final de `test_ventana_gestos.py`:

```python
def test_despues_de_clases_la_victoria_vuelve_a_docente(ventana):
    for _ in range(3):
        ventana.aplicar_gesto("Victory")
    assert ventana.ui.statusbar.currentMessage() == "Victoria: Docente, sin nota"
```

Con el `%` quitado da `1 failed, 37 passed` (`IndexError: tuple index out of range`); con el `%` en su sitio, `38 passed`. Es un **valor límite**: la última categoría ([apuntes, apartado 7](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación)).

**8.** En una copia del **paso 10**, cambia el orden de las tres últimas líneas de `_set_nota` en `selector_nota.py`, para que la señal se emita **antes** de cambiar la nota:

```python
        self.notaCambiada.emit(valor)
        self._nota = valor
        self._dibujar()
```

Pasa la batería con `python -m pytest` y copia las ocho líneas del principio, una por archivo de pruebas con sus `.` y sus `F`, y la última. ¿Falla alguna prueba de `test_selector_nota.py`? ¿Por qué fallan las de la ventana y las de integración, que no se han tocado? (Pista: ¿qué lee `actualizar_guardar` cuando le llega la señal?) ¿Qué enseña esto sobre las pruebas de regresión?

**Respuesta.**

```
test_almacen.py ...                                                      [  8%]
test_dialogo_pesos.py ...                                                [ 16%]
test_gestos.py ......                                                    [ 32%]
test_integracion.py FFFFF.                                               [ 48%]
test_modelo.py .......                                                   [ 67%]
test_selector_nota.py ......                                             [ 83%]
test_ventana.py .FF                                                      [ 91%]
test_ventana_gestos.py .F.                                               [100%]
======================== 8 failed, 29 passed in 2.30s =========================
```

Las seis del selector pasan: comprueban la nota **después** de cada acción y el valor que lleva la señal, y las dos cosas siguen bien. Lo que ha cambiado es **cuándo** se avisa: la señal sale cuando `_nota` todavía tiene el valor de antes. La ventana conecta `notaCambiada` con `actualizar_guardar`, que lee `s.nota` de los tres selectores: al poner la tercera nota, ese selector todavía dice 0, y «Guardar» se queda desactivado. Por eso `Intro`, el clic y la palma abierta no guardan, y las pruebas fallan con `assert 0 == 1` (ninguna valoración guardada). La única de integración que pasa, `test_una_valoracion_entera_solo_con_gestos`, sube las clases de una en una con pulgares: desde el segundo, el valor de antes ya no es 0, y «Guardar» se activa con un paso de retraso. Un cambio en un componente rompe a **quien lo usa**, y solo lo detectan las pruebas de la ventana y las de integración: por eso, después de cada cambio, se pasa **toda** la batería, no solo las pruebas de lo que se ha tocado. Y la señal de una propiedad se emite cuando la propiedad ya tiene el valor nuevo ([apuntes, apartado 9](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural)).

### El manual y los datos

**9.** En una copia del **paso 11**, crea `atajos.py` con este código y ejecútalo. Escribe cada orden del menú *Valoración* con el atajo que le pone la aplicación, y si ese atajo está escrito en `MANUAL.md`:

```python
"""Los atajos del menú de la aplicación, y si están en la guía de referencia de MANUAL.md."""
import sys
import tempfile
from pathlib import Path

from PySide6.QtWidgets import QApplication

import almacen

almacen.RUTA_BD = Path(tempfile.mkdtemp()) / "prueba.db"     # valora.db no se toca
almacen.crear_bd()

from ventana_gestos import VentanaConGestos

app = QApplication(sys.argv)
ventana = VentanaConGestos()
manual = Path("MANUAL.md").read_text(encoding="utf-8")
for accion in ventana.ui.menuValora.actions():
    if accion.isSeparator():
        continue
    atajo = accion.shortcut().toString()                 # "Ctrl+S"
    en_el_manual = f"`{atajo.replace('+', ' + ')}`" in manual  # en el manual se escribe `Ctrl + S`
    print(f"{accion.text():20} {atajo:8} en el manual: {en_el_manual}")
```

Copia lo que sale. ¿De dónde saca el programa cada atajo: de `MANUAL.md`, de `ventana.ui` o de `ventana_gestos.py`? La guía de referencia del manual tiene más teclas que estas cuatro (`Alt + D`, `1` a `5`, `Inicio`, `Intro`…): ¿dónde están en el código, y por qué no salen aquí? Si en Qt Designer se cambiara el atajo de «Pesos…» a `Ctrl+W` (y se regenerara `ui_ventana.py`), ¿qué diría el programa, y qué habría que cambiar en `MANUAL.md`?

**Respuesta.**

```
Guardar valoración   Ctrl+S   en el manual: True
Pesos…               Ctrl+P   en el manual: True
Gestos de la mano    Ctrl+G   en el manual: True
Salir                Ctrl+Q   en el manual: True
```

El programa lee los atajos de la **aplicación**, no del manual: recorre las acciones del menú `menuValora` y pide a cada una su `shortcut()`. Los de «Guardar valoración», «Pesos…» y «Salir» están en `ventana.ui` (el *Action Editor* de Qt Designer), y llegan a la ventana por `ui_ventana.py`; el de «Gestos de la mano» lo pone `ventana_gestos.py`, que crea esa acción en el código con `setShortcut("Ctrl+G")`. Después busca cada atajo en `MANUAL.md`, escrito como lo escribe el manual (`` `Ctrl + S` ``). Las demás teclas de la guía de referencia no son acciones del menú: `Alt + D`, `Alt + M` y `Alt + C` salen de la `&` de las etiquetas y de sus *buddies*, en `ventana.ui`; `1` a `5`, las flechas, `Inicio` y `Fin`, del `keyPressEvent` de `selector_nota.py`; `Intro`, del `keyPressEvent` de `ventana.py` (y del `autoDefault` de los botones); y `Tab`, del orden de tabulación. Con `Ctrl+W`, el programa diría `Pesos…               Ctrl+W   en el manual: False`: la aplicación y el manual ya no coinciden. En `MANUAL.md` habría que cambiar `Ctrl + P` en los dos sitios donde sale, el apartado «Cambiar los pesos» y la tabla del teclado de la guía de referencia. El manual describe la aplicación tal como es: cada cambio en lo que se ve o en las teclas lleva su cambio en el manual ([apuntes, apartado 7](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación)).

**10.** En una copia del **paso 11**, crea `restricciones.py` con este código y ejecútalo:

```python
"""Lo que dice DATOS.md, comprobado en una base de datos temporal: valora.db no se toca."""
import sqlite3
import tempfile
from pathlib import Path

import almacen
from modelo import Pesos, Valora

almacen.RUTA_BD = Path(tempfile.mkdtemp()) / "prueba.db"
almacen.crear_bd()

print("Pesos sin guardar:", almacen.leer_pesos())
almacen.guardar_valora(Valora(4, 3, 5))
for valora in (Valora(6, 3, 3), Valora(0, 3, 3)):
    try:
        almacen.guardar_valora(valora)
        print("Guardada:", valora)
    except sqlite3.IntegrityError as e:
        print("Rechazada:", valora, "→", e)
almacen.guardar_pesos(Pesos(50, 30, 30))
print("Pesos guardados:", almacen.leer_pesos(), "válidos:", almacen.leer_pesos().validos)
print("Valoraciones:", almacen.leer_valoras())
```

Copia lo que sale. Para cada línea, di qué frase de `DATOS.md` la explica. ¿Por qué la base de datos acepta unos pesos que suman 110? ¿Quién impide que eso pase en la aplicación? ¿Para quién se escribe `DATOS.md` y para quién `MANUAL.md`?

**Respuesta.**

```
Pesos sin guardar: Pesos(docente=40, materiales=30, clases=30)
Rechazada: Valora(docente=6, materiales=3, clases=3) → CHECK constraint failed: docente BETWEEN 1 AND 5
Rechazada: Valora(docente=0, materiales=3, clases=3) → CHECK constraint failed: docente BETWEEN 1 AND 5
Pesos guardados: Pesos(docente=50, materiales=30, clases=30) válidos: False
Valoraciones: [Valora(docente=4, materiales=3, clases=5)]
```

| Línea | Lo que dice `DATOS.md` |
|---|---|
| `Pesos sin guardar` | «Mientras nadie cambia los pesos, la tabla está vacía y `almacen.leer_pesos()` devuelve los de partida, `Pesos(40, 30, 30)`» |
| Las dos `Rechazada` | «Con `CHECK`, SQLite rechaza una nota fuera de 1 a 5 (`sqlite3.IntegrityError`), aunque el código intentara guardarla. "Sin nota" (0) solo existe en la ventana» |
| `Pesos guardados` | «Que sumen 100 lo comprueba el modelo (`Pesos.validos`), no la base de datos» |
| `Valoraciones` | La tabla `valora`: solo queda la valoración válida, y solo con sus tres notas, sin nada que diga quién valoró |

La tabla `pesos` solo tiene `NOT NULL` en sus columnas: no hay un `CHECK` de la suma. En la aplicación lo impide el diálogo de pesos, que desactiva «Aceptar» mientras `Pesos.validos` es falso (R5), así que la ventana nunca llama a `guardar_pesos` con unos pesos que no suman 100. `DATOS.md` es para quien **mantiene** `valora-qt` (qué se guarda, dónde y con qué estructura, sin leer `almacen.py`); `MANUAL.md`, para quien la **usa** (cómo se hace cada tarea, sin saber cómo está programada) ([apuntes, apartado 7](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación)).

## Cuestiones sobre los apuntes

**11.** ¿Qué es una interfaz natural? Di sus tipos, una ventaja y tres límites. ¿Qué es la **confianza** de un resultado de un modelo de aprendizaje automático? ¿Qué cambia, para la privacidad, que el modelo funcione en el propio equipo o en la nube?

**Respuesta.** *([introducción, apartado 1](../UD4-interfaces-naturales/apuntes.md#1-interfaces-naturales-tipos-ventajas-y-límites) y [apuntes, apartado 2](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo))* Una interfaz que usa formas de comunicarse propias de las personas, como la voz o los gestos, en lugar del teclado y el ratón. Tipos: voz, gestos, tacto, mirada y realidad aumentada. Ventaja: puede ser más rápida y cómoda y mejorar la accesibilidad (dictar si no se pueden usar las manos). Límites: el ruido, la privacidad, la precisión del reconocimiento, el cansancio, la luz o el idioma; por eso siempre hace falta una alternativa con teclado o ratón. La confianza es la puntuación, de 0 a 1, con la que el modelo da cada resultado: el modelo no está seguro de nada, y la aplicación decide a partir de qué confianza lo acepta (el umbral, 0,6 en `valora-qt`). Un modelo que funciona en el equipo (MediaPipe, Vosk) no necesita conexión y la imagen o la voz no salen del ordenador; uno en la nube suele acertar más, pero envía los datos fuera.

**12.** ¿En qué se diferencia usar un modelo ya entrenado, como el reconocedor de gestos de MediaPipe, de entrenar uno propio con Teachable Machine? Di cuál usarías en cada caso, y por qué: pasar las diapositivas de una presentación con la mano; reconocer cinco signos de la lengua de signos que usa una asociación; distinguir por el sonido si una máquina de un taller funciona bien o hace un ruido raro.

**Respuesta.** *([apuntes, apartado 2](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo))* El modelo ya entrenado reconoce lo que decidió quien lo entrenó (siete gestos de la mano): basta con instalar la librería y el modelo, y conviene si lo que reconoce encaja con lo que se necesita. Con Teachable Machine se entrena un modelo **propio**, sin programar, grabando ejemplos de cada clase con la cámara o el micrófono: reconoce lo que se quiera, si se le dan ejemplos. Las diapositivas, con el modelo ya entrenado: pulgar arriba y pulgar abajo, o la victoria, sirven para siguiente y anterior. Los signos de la asociación, con un modelo propio: no están entre los siete gestos, y se graban ejemplos de cada signo. El ruido de la máquina, también con un modelo propio, de sonido: se graban ejemplos de la máquina cuando va bien y cuando falla.

**13.** ¿Qué diferencia hay entre el reconocimiento de voz para **dictar** y para dar **órdenes**, y qué es la síntesis de voz? Una persona que trabaja en un almacén, con las manos ocupadas, quiere registrar la salida de cada caja hablando. Di tres criterios de diseño que seguirías y un límite que tendría. ¿Por qué `valora-qt` no usa la voz?

**Respuesta.** *([apuntes, apartado 3](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#3-la-voz))* Al dictar, todo lo que se dice se convierte en texto (una descripción); con órdenes, unas pocas frases fijas disparan acciones («nueva salida», «guardar»). La síntesis de voz hace lo contrario: convierte un texto en voz, y es la base de los lectores de pantalla. Para el almacén: pocas órdenes, cortas y distintas entre sí; decir o enseñar lo que se ha entendido antes de registrarlo, y pedir confirmación antes de lo que no se puede deshacer; y que todo se pueda hacer también con el teclado. Límite: el ruido del almacén y otras personas hablando hacen que se equivoque (también los acentos y las palabras técnicas). `valora-qt` no la usa porque en un aula, con todo el grupo hablando a la vez, falla; y porque hablar en voz alta no casa con unas valoraciones anónimas.

**14.** ¿Qué detecta el modelo de postura del cuerpo de MediaPipe y en qué se diferencia del de la mano? Pon un ejemplo de uso. ¿Qué es la realidad aumentada, y qué diferencia hay entre usarla con marcadores y sin ellos? ¿Qué criterio añade la realidad aumentada a los de los gestos?

**Respuesta.** *([apuntes, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada))* Marca 33 puntos de todo el cuerpo (hombros, codos, muñecas, caderas, rodillas…) y, con ellos, se calcula la postura: si los brazos están levantados, el ángulo de una rodilla. El de la mano marca 21 puntos de una mano y dice su forma. Ejemplo: una aplicación de rehabilitación que cuenta cuántas veces se levanta el brazo por encima del hombro, o que corrige la postura de una sentadilla. La realidad aumentada superpone información generada por el ordenador sobre la imagen real, en el sitio correcto: una etiqueta sobre cada objeto, las instrucciones de montaje sobre una pieza. Con marcadores, un código impreso que la cámara reconoce dice dónde dibujar (si algo lo tapa, se pierde el sitio); sin marcadores, se reconocen superficies, caras o manos. Además de los criterios de los gestos (luz, espacio, fatiga, privacidad, alternativa), lo que se superpone no tiene que tapar la información real importante y tiene que ser legible sobre cualquier fondo.

**15.** Repasa la tabla de criterios del [apartado 6 de los apuntes](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio) con los gestos de `valora-qt`. Para cada criterio (para quién, alternativa, retroalimentación, errores, entorno, privacidad y esfuerzo), di qué hace `valora-qt` para cumplirlo o qué le falta.

**Respuesta.** *([apuntes, apartado 6](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio) y [apartado 4](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#4-los-gestos-de-la-mano))*

| Criterio | En `valora-qt` |
|---|---|
| Para quién | Para quien no puede o no quiere usar el ratón y el teclado, o valora desde un poco lejos del portátil |
| Alternativa | Todo lo que se hace con gestos se hace también con el ratón y el teclado (R7): el gesto es un atajo |
| Retroalimentación | La barra de estado dice qué ha entendido («Pulgar arriba: Docente, 2 de 5»), y las estrellas y el marco del foco cambian |
| Errores | Umbral (0,6) y confirmación (5 fotogramas) contra los falsos positivos; una nota equivocada se corrige con otro pulgar o con el puño. Le falta algo: la palma abierta guarda sin confirmar, y una valoración guardada no se puede deshacer |
| Entorno | Depende de la luz y de la distancia: el manual pide unos 50 cm y luz, y explica qué hacer si un gesto no hace nada |
| Privacidad | El modelo funciona en el equipo: la imagen no sale del ordenador ni se guarda. La cámara se enciende y se apaga con `Ctrl + G`, la opción sale marcada mientras está encendida y se apaga al cerrar. Le falta ver la imagen de la cámara en la ventana, como en `python gestos.py` |
| Esfuerzo | Pocos gestos (cinco), distintos y parecidos a lo que hacen. Mantener el brazo levantado cansa, pero una valoración son tres notas: no es para usarlo horas |

**16.** ¿En qué se diferencian una prueba unitaria, una de integración, una de regresión, una de humo y una de aceptación? Pon un ejemplo de cada una en `valora-qt`. ¿Qué parte de los gestos no se puede probar con pytest, y cómo se prueba? ¿Qué diferencia hay entre el manual de usuario y la guía de referencia?

**Respuesta.** *([apuntes, apartado 7](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación) y [apartado 9](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural))*

| Prueba | Qué comprueba | En `valora-qt` |
|---|---|---|
| Unitaria | Una pieza sola | `test_gestos.py`: la confirmación y el umbral del detector, sin ventana ni cámara |
| De integración | Que las piezas funcionan juntas | `test_integracion.py`: lo que se valora en la ventana llega a la base de datos, y el resumen es el que calcula el modelo |
| De regresión | Que lo que funcionaba sigue funcionando después de un cambio | Pasar toda la batería después de cada cambio: con `pass` en lugar de `super().keyPressEvent(evento)` en el selector, falla una prueba de la ventana (paso 10) |
| De humo | Lo mínimo: ¿arranca? | `python main.py` y ver que se abre la ventana con el resumen |
| De aceptación | Que hace lo que pidió quien la encargó | Recorrer con esa persona los requisitos R1 a R9 |

Pytest no puede hacer gestos ante la cámara: emite la señal `gestoDetectado` como si el detector los hubiera visto, y con eso prueba todo lo que hay después. Lo de antes de la señal (que la cámara se abra y que el modelo acierte) se prueba a mano, con la tabla del paso 8. El manual de usuario explica a quien usa la aplicación cómo hacer cada tarea, paso a paso, y qué hacer ante los problemas frecuentes; la guía de referencia es la parte breve, para consultar: las teclas, los gestos y cómo se calcula el resumen.
