# DI · UD3 · Componentes visuales reutilizables

Lo básico que hay que saber de la UD3. Cada apartado tiene la idea clave, lo que tienes que saber y, cuando hay conceptos que se confunden, una tabla para compararlos. Los ejemplos son de un componente `Buscador`, con una etiqueta, una caja de texto y un botón, que filtra la tabla de una aplicación para apuntar incidencias (errores de un programa), y, en los apartados 7 y 8, de un componente `SelectorNota`, cinco estrellas para dar una nota del 1 al 5. Las preguntas para comprobar que lo entiendes están en el [cuestionario C3](C3.md).

---

## 1. Qué es un componente reutilizable

**En una frase:** un componente es un control propio que junta aspecto y comportamiento y se puede usar en cualquier aplicación sin saber cómo está hecho por dentro.

**Lo que tienes que saber**

- Se usa a través de su **API pública** (*Application Programming Interface*, interfaz de programación): sus **propiedades**, sus **métodos** y sus **señales**. La del `Buscador`: la propiedad `texto`, el método `limpiar()` y la señal `busquedaCambiada(str)`.
- Lo interno empieza por **`_`** (`_caja`, `_boton`): quien usa el componente no lo toca. Así se puede cambiar por dentro sin afectar a las aplicaciones que lo usan.
- Se puede crear de dos formas:
  - **por herencia:** se hereda de un control que ya existe y se cambia o amplía su comportamiento;
  - **por composición:** un `QWidget` que contiene otros controles y los coordina. El `Buscador` es así: una etiqueta, una caja de texto y un botón.
- Las herramientas para diseñarlo y probarlo: Qt Designer para la parte visual, el propio código Python, y **pytest** con **pytest-qt** para probarlo.

**Compara**

| | Herencia | Composición |
|---|---|---|
| Qué es | Una versión ampliada de un control existente | Un control nuevo hecho de otros |
| Ejemplo | Un `QLineEdit` que solo admite números | El `Buscador`: etiqueta, caja y botón |

---

## 2. Propiedades, métodos y señales propias

**En una frase:** las propiedades guardan su estado, los métodos son lo que sabe hacer y las señales avisan de lo que pasa.

**Lo que tienes que saber**

- Una **propiedad** se declara con `Property`, con su tipo, un método para leerla y otro para cambiarla: `texto = Property(str, _get_texto, _set_texto, notify=busquedaCambiada)`. Se usa como un atributo: `buscador.texto = "Error"`. `notify` indica qué señal avisa de sus cambios.
- Cada propiedad tiene un **valor por defecto** (el texto del `Buscador`, vacío).
- Un **método** es una función de la clase que forma parte de la API: `limpiar()` borra el texto y devuelve el foco a la caja.
- Una **señal propia** se declara **en la clase**, no dentro de `__init__`: `busquedaCambiada = Signal(str)`. Se lanza con `self.busquedaCambiada.emit(texto)`.
- La aplicación solo se conecta a la señal: `self.buscador.busquedaCambiada.connect(self.proxy.setFilterFixedString)`. No sabe que dentro hay un `QLineEdit`.

### Componentes: API pública, propiedades y señales propias

**La idea.** Un componente reutilizable, como un selector de estrellas o un buscador, se usa como una caja con mandos, sin mirar dentro. Esos mandos son su **API pública**:

- **propiedades**: valores que se leen y se cambian, como la nota (`selector.nota`);
- **señales**: avisos de que algo ha cambiado, como `notaCambiada`;
- **métodos**: acciones, como `limpiar()`.

Lo de dentro, con nombres que empiezan por `_`, es **interno**: quien usa el componente no debe tocarlo, porque puede cambiar en otra versión.

**Herencia o composición.** Un componente se crea de dos formas, que a menudo se combinan:

- por **herencia**, cuando un widget de Qt ya hace casi lo que hace falta y se le añaden cosas: el selector **es un** `QFrame`, y aprovecha su marco;
- por **composición**, cuando se **juntan varios widgets** en uno: el buscador junta una etiqueta, una caja de texto y un botón; el selector, cinco botones de estrella y una etiqueta.

Los widgets internos se guardan con `_` delante, porque no forman parte de la API.

```python
class Selector(QFrame):
    notaCambiada = Signal(int)

    def _get_nota(self):
        return self._nota

    def _set_nota(self, valor):
        valor = max(0, min(5, valor))
        if valor == self._nota:
            return
        self._nota = valor
        self._dibujar()
        self.notaCambiada.emit(valor)

    nota = Property(int, _get_nota, _set_nota, notify=notaCambiada)
```

**La señal se declara en el cuerpo de la clase.** `notaCambiada = Signal(int)` va fuera de los métodos. Al crear la clase, Qt la convierte en una señal de verdad de cada objeto, con `connect` y `emit`. Si se escribiera dentro de `__init__` (`self.notaCambiada = Signal(int)`), sería un atributo normal, sin `connect`, y conectarla daría un `AttributeError`.

**Una propiedad parece un atributo, pero ejecuta código.** `selector.nota = 9` no guarda el 9 directamente: ejecuta el **setter**, `_set_nota(9)`, y leer `selector.nota` ejecuta el getter. Así el componente controla cada cambio. Paso a paso, empezando con la nota a 0:

| Se escribe | Qué hace el setter | Se emite |
|---|---|---|
| `selector.nota = 9` | Recorta: `min(5, 9)` da 5. Cambia, redibuja y avisa | 5 |
| `selector.nota = 3` | Está entre 0 y 5. Cambia, redibuja y avisa | 3 |
| `selector.nota = 3` | Ya valía 3: termina con `return` antes de avisar | nada |

Solo se avisa **cuando cambia**, para no disparar trabajo inútil en quien escucha.

**Usar la API, no lo interno.** `selector._nota = 0` cambia el dato interno sin pasar por el setter: no se redibujan las estrellas ni se emite la señal, y la ventana no se entera. `selector.limpiar()`, que hace `self.nota = 0`, sí pasa por el setter, y todo queda coherente.

**Una cadena de señales.** Un buscador tiene dentro una caja de texto, `_caja`, y reenvía sus cambios con su propia señal:

```python
self._caja.textChanged.connect(self._al_cambiar_texto)

def _al_cambiar_texto(self, texto):
    self.busquedaCambiada.emit(texto)

def _set_texto(self, valor):
    self._caja.setText(valor)
```

`buscador.texto = "Error"` no llama a `emit`, pero la señal llega igual, en cadena: el setter hace `setText` en la caja, la caja emite `textChanged` porque su texto ha cambiado, y `_al_cambiar_texto` emite `busquedaCambiada`. De ahí salen dos consecuencias:

- Si el texto **no cambia** (la caja ya estaba vacía y se escribe `""`), la caja no emite nada y no llega ninguna señal.
- Teclear «Error» tecla a tecla, como hace una persona o `qtbot.keyClicks`, cambia el texto cinco veces: «E», «Er», «Err», «Erro» y «Error». Son cinco señales.

**El orden de los parámetros.** Qt Designer crea los componentes colocados con *Promote to* pasándoles **el padre como primer argumento**: `Buscador(self.centralwidget)`. Por eso `parent` tiene que ser el primer parámetro del constructor. Si fuera otro, el padre llegaría donde no toca, sin ningún error, y el componente se vería mal.

---

## 3. Pruebas unitarias

**En una frase:** una prueba unitaria comprueba automáticamente que una parte pequeña (un componente) hace lo que debe.

**Lo que tienes que saber**

- **pytest** busca los archivos `test_*.py` y ejecuta sus funciones `test_*`. Cada **`assert`** es una comprobación: si es falsa, la prueba falla y pytest muestra qué esperaba y qué ha obtenido.
- **`qtbot`** no es parte de la aplicación, sino de las pruebas: lo añade el plugin **pytest-qt** (`pip install pytest-qt`). No se importa: es una *fixture* de pytest. Cuando una función de prueba tiene un parámetro llamado `qtbot`, pytest le pasa uno ya preparado. Si el plugin no está instalado, pytest da el error `fixture 'qtbot' not found`.
- **Por qué hace falta.** Un widget de Qt no se prueba como una función normal:
  - Qt necesita un `QApplication` antes de crear cualquier widget, y `qtbot` se asegura de que exista;
  - las señales y los eventos pasan por el bucle de eventos de Qt, que en una prueba no está en marcha, y `qtbot` lo hace girar mientras espera;
  - en una prueba automática nadie teclea ni hace clic, así que `qtbot` fabrica esos eventos.
- Una **estrategia de pruebas** dice qué se prueba: el valor por defecto, cada propiedad, cada señal, cada método y los **valores límite** (texto vacío, solo espacios, muy largo, con tildes…).
- Cada prueba comprueba una sola cosa y su nombre dice cuál: `test_limpiar_borra_el_texto`.
- Se ejecutan con `python -m pytest -v`. Si alguien cambia el componente y rompe algo, las pruebas lo avisan.

**Qué hace cada llamada de `qtbot` en `test_buscador.py`**

| Llamada | Para qué sirve |
|---|---|
| `qtbot.addWidget(buscador)` | Registra el widget para cerrarlo y liberarlo al terminar la prueba, y que no se mezcle con la siguiente |
| `qtbot.keyClicks(caja, "Error")` | Escribe «Error» en el `QLineEdit` tecla a tecla, como una persona; así se comprueba que la propiedad `texto` cambia al teclear |
| `qtbot.mouseClick(boton, Qt.MouseButton.LeftButton)` | Hace un clic izquierdo en el botón «Limpiar» |
| `with qtbot.waitSignal(señal, timeout=1000) as espera:` | Espera, como mucho un segundo, a que la señal se emita dentro del bloque `with`; si no llega, la prueba falla. Después, `espera.args` tiene los valores con los que se emitió |

En resumen, `qtbot` hace de usuario y de árbitro: prepara Qt, pulsa teclas y botones, y comprueba que el componente responde con las señales correctas. El componente (`buscador.py`) no sabe nada de él.

### Pruebas que no engañan

**La idea.** Una prueba es un ejemplo de uso con su resultado esperado: «con estos datos, la media tiene que dar 3». El `assert` lo comprueba, y si no se cumple, la prueba falla. Pero que una prueba **pase no demuestra** que el código esté bien: solo que funciona **con esos datos**.

**Variar los datos.** Una función `media` divide por error entre 3, en lugar de entre el número de datos:

```python
def media(notas):
    return sum(notas) / 3
```

Si todas las pruebas usan tres notas, dividir entre 3 o entre `len(notas)` da lo mismo, y todas pasan. Con dos notas, 4 y 2, la media es 3,0, pero la función da 2,0. Hay que probar con datos distintos: uno, dos, ninguno, los valores límite.

**Cada prueba, aislada.** Una prueba tiene que dar lo mismo cada vez que se repite, sin depender de lo que dejaron otras. Si las pruebas usan la base de datos real, una prueba que guarda dos registros y comprueba que hay dos pasa la primera vez y falla la segunda, porque ya están los de la vez anterior y hay cuatro. Además, mezcla datos de prueba con los de verdad. Una *fixture* con `tmp_path` da a cada prueba una base de datos nueva, en una carpeta temporal que se borra al terminar.

**Comparar decimales.** El ordenador guarda los decimales en binario, y muchos no se pueden guardar exactos: `0.1 + 0.2` da `0.30000000000000004`. Por eso `== 0.3` fallaría aunque la cuenta esté bien. `pytest.approx(0.3)` compara admitiendo un margen muy pequeño.

**Comprobar que algo se rechaza.** A veces lo correcto es que el código **dé un error**, como al guardar una nota de 6 en una columna con `CHECK (nota BETWEEN 1 AND 5)`. `with pytest.raises(sqlite3.IntegrityError):` da la prueba por buena solo si el código de dentro lanza ese error; si no lo lanza, la prueba falla.

**Cómo encuentra pytest las pruebas.** Ejecuta las funciones cuyo nombre empieza por `test_`, en los archivos que se llaman `test_*.py`.

**Probar widgets con `qtbot`.** pytest-qt añade `qtbot`, que maneja los widgets como una persona: `qtbot.keyClicks` escribe tecla a tecla, `qtbot.keyClick` pulsa una tecla y `qtbot.waitSignal` espera a que llegue una señal; si no llega a tiempo, la prueba falla.

**Sacar las reglas de la interfaz.** Una validación dentro de un diálogo es difícil de probar: si falla, abre un `QMessageBox` que espera un clic. Si la regla se saca a una función sin widgets, como `error_titulo(titulo)`, que devuelve el mensaje de error o un texto vacío, se prueba en un instante y el diálogo solo la usa. Es la separación de responsabilidades.

**Tipos de prueba.**

| Prueba | Qué comprueba | Ejemplo |
|---|---|---|
| Unitaria | Una pieza sola | La función de la media, sin ventana ni base de datos |
| De integración | Varias piezas juntas | Pulsar teclas en la ventana y comprobar que el dato llega a la base de datos |
| De regresión | Que lo que funcionaba sigue funcionando tras un cambio | Volver a pasar todas las pruebas tras cambiar un componente |
| De humo | Lo mínimo, rápido: ¿arranca y abre la ventana? | Abrir la aplicación y ver la tabla |
| De aceptación | Que hace lo que pidió quien la encargó | Recorrer con esa persona sus tareas reales |
| De usabilidad | Que las personas consiguen usarla | Personas que no la conocen hacen tareas ([UD1, apartado 7](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#7-evaluar-la-usabilidad-y-la-accesibilidad)) |

---

## 4. Documentar y empaquetar

**En una frase:** un componente se documenta para que otros sepan usarlo y se empaqueta para instalarlo en otros proyectos.

**Lo que tienes que saber**

- **Documentar:** el **docstring** de la clase explica qué hace, su API pública (propiedades, métodos y señales, con tipos y valores por defecto) y un ejemplo de uso. `help(buscador.Buscador)` lo muestra. Se completa con un `README`.
- **Empaquetar:** un archivo **`pyproject.toml`** describe el paquete (nombre, versión, dependencias, módulos). `python -m build` crea un archivo **`.whl`** (*wheel*) en `dist/`, que se instala en otro proyecto con `pip install`. Lo normal es tener el componente en su propia carpeta, separado de la aplicación que lo usa.
- **Guardar el estado** entre ejecuciones: **`QSettings`** guarda, por ejemplo, el tamaño de la ventana y la última búsqueda; se guarda al cerrar (`closeEvent`) y se recupera al abrir. En Windows lo guarda en el registro, en `HKEY_CURRENT_USER\Software\<organización>\<aplicación>` (en el ejemplo, `DAM2\incidencias`).

### Documentar y empaquetar un componente

**Documentar.** El **docstring**, el texto entre `"""` justo debajo de `class`, explica qué hace el componente, su API y un ejemplo de uso. Es lo que muestra `help(Buscador)`. Va dirigido a quien programa; el **manual de usuario**, en cambio, es para quien usa la aplicación, sin código.

**Empaquetar.** Para usar un componente en otros proyectos sin copiar el archivo a mano, se convierte en un **paquete**:

```toml
[project]
name = "buscador-dam"
version = "0.1.0"
dependencies = ["PySide6-Essentials"]

[tool.setuptools]
py-modules = ["buscador"]
```

1. **`pyproject.toml`** describe el paquete: el nombre, la versión, las **dependencias** y qué módulos lleva.
2. **`python -m build`** crea el paquete, un archivo **`.whl`**, en la carpeta `dist/`.
3. En otro proyecto, **`pip install`** con la ruta del `.whl` lo instala, y además instala sus dependencias.

No hay que confundirlo con `requirements.txt`, que lista las librerías de una **aplicación** para reproducir su entorno.

**Solo entra lo que se dice.** En el paquete va únicamente lo que indica `py-modules`, aquí `buscador`. Si `buscador.py` hiciera `import bd` para usar el `bd.py` de la aplicación, en otro proyecto daría un error: ese módulo no va en el paquete. Un componente reutilizable **no depende de la aplicación**. Si la aplicación quiere guardar algo del componente, conecta su señal o lee su propiedad.

---

## 5. Usar el componente en una aplicación

**En una frase:** se crea, se coloca en un layout y se conecta su señal; el resto de la aplicación no cambia.

**Lo que tienes que saber**

- En la aplicación de incidencias: `self.buscador = Buscador()`, se inserta encima de la tabla en el layout y su señal se conecta al filtro del proxy y a la barra de estado.
- El mismo componente serviría, sin cambiar nada, en otra aplicación (un editor de notas, una lista de contactos): eso es lo que significa **reutilizable**.
- Se coloca y se ajusta igual que cualquier control: con layouts, con un nombre accesible y en el orden de tabulación.

---

## 6. Recordar el estado: `QSettings` y `closeEvent`

*Para la actividad: [A32 · Probar, documentar y empaquetar](actividades/A32-probar-documentar-y-empaquetar.md).*

**En una frase:** `QSettings` guarda pares clave–valor que siguen ahí al cerrar la aplicación; se guardan al cerrar la ventana y se recuperan al abrirla, lo último.

**Lo que tienes que saber**

```python
def restaurar_estado(self):
    ajustes = QSettings("DAM2", "incidencias")
    geometria = ajustes.value("ventana/geometria")
    if geometria is not None:
        self.restoreGeometry(geometria)
    self.buscador.texto = ajustes.value("buscador/texto", "")

def closeEvent(self, evento):
    ajustes = QSettings("DAM2", "incidencias")
    ajustes.setValue("ventana/geometria", self.saveGeometry())
    ajustes.setValue("buscador/texto", self.buscador.texto)
    super().closeEvent(evento)
```

- `QSettings("DAM2", "incidencias")` recibe el nombre de la organización y el de la aplicación. En Windows guarda en el registro, en `HKEY_CURRENT_USER\Software\DAM2\incidencias`; en Linux, en `~/.config/DAM2/incidencias.conf`.
- **`setValue(clave, valor)`** guarda; **`value(clave, por_defecto)`** lee, y si la clave no existe (la primera vez) devuelve el valor por defecto, o `None` si no se le da ninguno. La `/` de la clave agrupa: `ventana/geometria` y `buscador/texto`.
- **`saveGeometry()`** devuelve el tamaño y la posición de la ventana en un solo dato, y **`restoreGeometry()`** los aplica. La cabecera de una tabla tiene lo mismo: `horizontalHeader().saveState()` y `restoreState()`, con el ancho de las columnas y por cuál se ordena.
- **`closeEvent`** no es una señal: es un **manejador de evento**, un método que Qt llama al cerrar la ventana (con la X, con `Ctrl + Q`…). Se redefine con ese nombre exacto y termina llamando al de la clase madre, `super().closeEvent(evento)`.
- **El orden al restaurar:** al final de `__init__`, con los datos cargados y las señales conectadas. Restaurar el texto del Buscador lo hace emitir su señal, y todo lo que reacciona (el filtro, el recuento de la barra de estado) tiene que encontrar la aplicación completa. Por qué falla si se hace antes: [Restaurar el estado al final](#restaurar-el-estado-al-final), más abajo.

**Compara**

| | `QSettings` | La base de datos (SQLite) |
|---|---|---|
| Qué guarda | Preferencias y estado de la interfaz | Los datos de la aplicación |
| Ejemplo | El tamaño de la ventana, la última búsqueda | Las incidencias |
| Si se pierde | La aplicación abre como la primera vez | Se pierde el trabajo |

### Restaurar el estado al final

**La situación.** La aplicación de incidencias guarda con `QSettings`, al cerrarse, la última búsqueda: `error`. Con las cinco incidencias de ejemplo (`datos_ejemplo.py`), solo el título «Error al abrir la base de datos» la contiene, porque el filtro mira solo la columna del título y sin distinguir mayúsculas. Al abrirse, `restaurar_estado()` vuelve a escribir `error` en el `Buscador`, que emite `busquedaCambiada`. Esa señal está conectada, por este orden, con el filtro del proxy (`setFilterFixedString`) y con `mostrar_resultados`, que escribe en la barra de estado cuántas filas quedan ([UD2, apartado 4](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso)).

**Si se restaura antes de cargar los datos:**

```python
self.restaurar_estado()
self.cargar_incidencias()
```

1. `restaurar_estado()` escribe `error` y se emite `busquedaCambiada`.
2. El proxy **guarda el filtro** `error`. El modelo todavía está vacío, así que no hay nada que filtrar.
3. `mostrar_resultados` pregunta al proxy cuántas filas hay: **0**. La barra dice «Incidencias con «error»: 0».
4. `cargar_incidencias()` mete las 5 incidencias en el modelo.
5. El proxy **sigue teniendo el filtro** y lo aplica a las filas que llegan: deja pasar 1. La tabla muestra 1.
6. Nadie vuelve a contar: la señal del `Buscador` ya se emitió en el paso 1, y cargar datos no la emite.

El resultado es contradictorio: la tabla muestra 1 fila y la barra dice 0. La diferencia está en que el **filtro** es un **estado** que el proxy conserva y aplica siempre, también a lo que llega después, mientras que el **recuento** es una foto tomada en un momento, el paso 3, cuando aún no había nada.

**Si se restaura al final:**

```python
self.cargar_incidencias()
self.restaurar_estado()
```

Primero se cargan las 5 incidencias; después se escribe `error`, el proxy filtra y queda 1, y `mostrar_resultados` cuenta 1: «Incidencias con «error»: 1». La tabla y la barra coinciden. Por eso el estado guardado se restaura **al final de `__init__`**, como en el código del apartado: con la ventana montada y los datos cargados, todo lo que reacciona a la restauración ve la aplicación completa.

---

## 7. Un componente por herencia: `SelectorNota`

*Para la actividad: [A31 · Un componente propio](actividades/A31-un-componente-propio.md).*

**En una frase:** `SelectorNota` **hereda** de `QFrame`, así que ya es un control de Qt con marco, y dentro coloca cinco botones-estrella; lo que se le añade es su nota, cómo se dibuja y cómo responde.

**Lo que tienes que saber**

```python
class SelectorNota(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)          # primero, la parte de QFrame
        self._nota = 0
        disposicion = QHBoxLayout(self)
        for valor in range(1, 6):
            estrella = QToolButton()
            disposicion.addWidget(estrella)
```

- **`class SelectorNota(QFrame)`**: la clase hija tiene todo lo de la madre sin escribirlo (`setFrameShape`, `setToolTip`, `setFocus`, `show`…) y añade lo suyo. **`super().__init__(parent)`** crea primero la parte de `QFrame`; sin esa línea, el objeto no sería un control válido. El `parent` va primero, como en todos los controles de Qt, para que se pueda crear desde el código que genera Qt Designer.
- **Herencia y composición, a la vez.** Hereda de `QFrame` (es un `QFrame`) y contiene cinco `QToolButton` y una `QLabel` (los tiene dentro). El `Buscador` solo usa composición: hereda de `QWidget`, que no añade nada, y todo lo que hace lo hacen los controles de dentro.
- **El estado y el dibujo, separados.** `_nota` guarda la nota y `_dibujar()` pone cada estrella llena (★) o vacía (☆) según ella. Cada vez que cambia la nota, se llama a `_dibujar()`: lo que se ve siempre coincide con el dato.
- **Una propiedad de Qt.** `nota = Property(int, _get_nota, _set_nota)` se usa como un atributo (`selector.nota = 4`) y ejecuta el setter, que limita el valor a 0–5; además, Qt la conoce: la encuentran `setProperty("nota", 4)`, `metaObject()` y las animaciones de Qt. Con `property` de Python se usaría igual, pero Qt no la conocería. `notify=notaCambiada` le añade la señal que avisa de sus cambios.

**Compara**

| | `property` (de Python) | `Property` (de Qt) |
|---|---|---|
| Se usa como un atributo | Sí | Sí |
| La conoce Qt (`setProperty`, `metaObject()`) | No | Sí |
| Lleva tipo y señal de aviso | No | Sí: `Property(int, …, notify=notaCambiada)` |

---

## 8. Ratón, teclado y foco en un componente propio

*Para la actividad: [A31 · Un componente propio](actividades/A31-un-componente-propio.md).*

**En una frase:** un componente responde al ratón con las señales de sus controles internos, al teclado redefiniendo `keyPressEvent`, y muestra dónde está el foco redefiniendo `focusInEvent` y `focusOutEvent`.

**Lo que tienes que saber**

- **Un manejador de evento** es un método que Qt llama cuando pasa algo: `keyPressEvent(evento)` con cada tecla, `focusInEvent` al recibir el foco, `closeEvent` al cerrar. Se redefine con ese nombre exacto. No se conecta con `connect`: Qt ya sabe llamarlo.
- **Las teclas que no usa, a `super()`.** En `keyPressEvent`, las teclas propias (de `1` a `5`, las flechas) cambian la nota; todas las demás se pasan con `super().keyPressEvent(evento)`. Así siguen su camino hasta la ventana: `Intro` llega a la ventana, que guarda, y `Esc` o los atajos siguen funcionando. Si se quedara con todas, la ventana dejaría de recibirlas sin dar ningún error. (`Tab` no llega a `keyPressEvent`: Qt lo usa antes para mover el foco.)
- **El foco.** `setFocusPolicy(Qt.StrongFocus)` hace que el componente entero reciba el foco con `Tab` y con un clic; cada estrella lleva `Qt.NoFocus`, para que `Tab` salte de una categoría a la siguiente y no de estrella en estrella. Con `focusInEvent` y `focusOutEvent` se pone y se quita un marco: así se **ve** dónde está el teclado (las WCAG, *Web Content Accessibility Guidelines*, piden que el foco sea visible).
- **El ratón.** Cada estrella es un botón: su señal `clicked` se conecta a `_set_nota(valor)`. Con una `lambda` dentro de un bucle, `valor=valor` hace que cada estrella recuerde su número; sin eso, las cinco usarían el último.
- **La señal propia**, `notaCambiada = Signal(int)`, se emite en el setter **solo si la nota cambia**. Da igual cómo cambie (clic, tecla, código o, más adelante, un gesto): todo pasa por el setter y todo avisa igual.
- **Nombre y descripción accesibles.** El nombre («Nota de docente») lo pone quien usa el componente, porque solo la ventana sabe qué se valora; la descripción («4 de 5») la pone el componente, porque es su estado. Sin ellas, el lector de pantalla no podría decir nada de cinco estrellas sin texto.

**Compara**

| | Señal (`clicked`, `notaCambiada`) | Manejador de evento (`keyPressEvent`) |
|---|---|---|
| Quién lo usa | Cualquiera que se conecte con `connect` | La propia clase, redefiniendo el método |
| Cuántos pueden recibirla | Todos los que se conecten | Uno: el método de la clase |
| Ejemplo | La ventana se entera de que la nota ha cambiado | El selector decide qué hace cada tecla |

---

## 9. El ratón con un manejador de evento: `mousePressEvent`

*Para la actividad: A31, el `Interruptor`.*

**En una frase:** un componente que no tiene botones dentro responde al ratón redefiniendo `mousePressEvent`, el método que Qt llama con cada pulsación sobre él.

**Lo que tienes que saber**

```python
def mousePressEvent(self, evento):
    if evento.button() == Qt.MouseButton.LeftButton:
        self.alternar()
    else:
        super().mousePressEvent(evento)
```

- **`mousePressEvent(evento)`** es un manejador de evento, como `keyPressEvent` o `closeEvent` ([apartado 8](#8-ratón-teclado-y-foco-en-un-componente-propio)): se redefine con ese nombre exacto y Qt lo llama solo, sin `connect`.
- **`evento.button()`** dice qué botón se ha pulsado. El componente decide qué hace con el que le interesa (aquí, el izquierdo) y pasa los demás a **`super()`**, para que se comporten como en el control del que hereda.
- **Lo que hace el clic va en un método público**, `alternar()`, y no dentro de `mousePressEvent`: así el clic, la tecla y el código de la ventana hacen exactamente lo mismo, porque todos llaman a `alternar()`, que pasa por el setter y emite la señal.
- **El `SelectorNota` no lo necesita:** sus estrellas son botones, y cada botón ya tiene su señal `clicked`. Un `Interruptor` que hereda de `QLabel` no tiene botones dentro: la etiqueta entera es la zona del clic.

**Compara**

| | Señal `clicked` de un botón interno | `mousePressEvent` del propio componente |
|---|---|---|
| Cuándo se usa | El componente tiene botones dentro | El componente entero es la zona del clic |
| Cómo se usa | `boton.clicked.connect(…)` | Redefiniendo el método |
| Ejemplo | Las estrellas del `SelectorNota` | El `Interruptor`, que hereda de `QLabel` |

---

## 10. Promocionar un control con texto: la clase base y `retranslateUi`

*Para la actividad: A31, los componentes en Qt Designer.*

**En una frase:** se promociona el control de Qt del que hereda el componente, y lo que se le pone en Qt Designer se aplica **después** de su `__init__`.

**Lo que tienes que saber**

- **La clase base** de la promoción es la clase de la que hereda el componente: un **Widget** para el `CampoContador`, que hereda de `QWidget`, y un **Label** para el `Interruptor`, que hereda de `QLabel`. Qt Designer enseña en su *Property Editor* las propiedades de esa clase base, no las propias del componente (`maximo`, `encendido`): esas se ponen en el código de la ventana, después de `setupUi`.
- **El orden en `setupUi`:** primero crea cada control, `Interruptor(Ventana)`, que ejecuta su `__init__` y se dibuja («○ Apagado»); después, `retranslateUi` pone los textos del diseño. Si el Label promocionado conserva el texto «TextLabel», el código generado tiene `self.interruptor.setText("TextLabel")`, que tapa el dibujo del componente sin dar ningún error. Por eso ese Label se deja **sin texto**: con la propiedad `text` devuelta a su valor por defecto, el código generado no tiene ningún `setText` para él.
- La regla del `parent` primero sigue igual para los dos: [Usar un componente propio desde Qt Designer](../UD2-pyside6-y-qt-designer/apuntes-ampliacion.md#2-usar-un-componente-propio-desde-qt-designer).

---

## 11. Leer de `QSettings` con su tipo

*Para la actividad: A32, recordar el texto y el interruptor.*

**En una frase:** lo que se guarda con `QSettings` puede volver como texto, así que lo que no es texto se lee indicando su tipo: `value(clave, por_defecto, type=bool)`.

**Lo que tienes que saber**

- `setValue("interruptor/encendido", True)` guarda en el registro de Windows (o en el archivo `.conf` de Linux) el texto `true`. En la ejecución siguiente, `value("interruptor/encendido", False)` devuelve el **texto** `"false"` o `"true"`, no un `bool`.
- Un texto no vacío cuenta como verdadero en Python: `bool("false")` es `True`. Si se asigna sin convertir, un interruptor guardado apagado se abre **encendido**.
- **`type=bool`** hace la conversión: `value("interruptor/encendido", False, type=bool)` devuelve `True` o `False`. El texto no necesita tipo.
- El valor por defecto, el segundo argumento, es el de la primera ejecución, cuando todavía no hay nada guardado.

**Compara**

| Se lee con | Si se guardó `False` | Qué hace el `Interruptor` |
|---|---|---|
| `value("interruptor/encendido", False)` | `"false"` (texto) | Se abre encendido: `"false"` cuenta como verdadero |
| `value("interruptor/encendido", False, type=bool)` | `False` | Se abre apagado, como se dejó |
