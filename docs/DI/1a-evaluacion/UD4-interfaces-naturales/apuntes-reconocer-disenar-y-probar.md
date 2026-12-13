# DI · UD4 · Reconocer, diseñar y probar una interfaz natural

Continuación de la [introducción a la UD4](apuntes.md#1-interfaces-naturales-tipos-ventajas-y-límites) (apartado 1: tipos, ventajas y límites). Aquí, cómo reconoce un ordenador la voz, los gestos y el cuerpo, qué herramientas hay, qué criterios seguir al diseñar una interfaz natural y cómo se documenta y se prueba una aplicación. Las preguntas para comprobar que lo entiendes están en el [cuestionario C4](C4.md).

**Qué hay que saber de estos apuntes:** qué se puede hacer con cada tecnología, para qué sirve, con qué criterios se usa y cómo se lleva a una ventana de Qt. Las librerías cambian mucho de un año a otro; lo que dura es el criterio. Cada tecnología se practica en su actividad: un modelo propio en [A41 · Teachable Machine](actividades/A41-teachable-machine.md), los gestos en [A42 · Gestos de la mano](actividades/A42-gestos-de-la-mano.md), la voz en [A43 · La voz](actividades/A43-la-voz.md), el cuerpo en [A44 · El cuerpo](actividades/A44-el-cuerpo.md) y los marcadores en [A45 · Realidad aumentada](actividades/A45-realidad-aumentada.md). En el proyecto [valora](../proyectos/valora/guia.md) se valora con gestos de la mano. Los ejemplos de documentación y pruebas son de una aplicación para apuntar incidencias (errores de un programa) y de una aplicación de valoraciones como valora.

Hay tres tipos de contenido:

- Lo que no lleva marca es lo **imprescindible**: hay que entenderlo y saber explicarlo con tus palabras.
- > **Para saber más.** Lo que va en un recuadro como este ayuda a entender, pero no hay que aprenderlo de memoria.
- *Para la actividad…* o *Para valora…* Los apartados que empiezan así recogen los detalles que se usan en esa actividad o en el proyecto valora.

---

## 2. Cómo reconoce un ordenador la voz, los gestos y el cuerpo

**En una frase:** un **modelo** de aprendizaje automático, entrenado antes con muchos ejemplos, recibe la imagen de la cámara o el sonido del micrófono y devuelve qué ha reconocido y con cuánta **confianza**.

**Lo que tienes que saber**

- Nadie programa a mano «si los píxeles son así, es un pulgar arriba». Se reúnen miles de ejemplos etiquetados (imágenes de manos con su gesto, grabaciones con su texto) y un algoritmo **entrena un modelo** que aprende a reconocerlos. Después, la aplicación solo **usa** el modelo ya entrenado.
- El modelo no está seguro de nada: da cada resultado con una **puntuación de confianza**, de 0 a 1. La aplicación decide a partir de qué confianza lo acepta (por ejemplo, 0,6) y qué hace con los resultados dudosos.
- **Funcionamiento en el equipo o en la nube.** Algunos modelos se ejecutan en el propio ordenador (MediaPipe, Vosk): funcionan sin conexión y la imagen o la voz no salen del equipo. Otros, en servidores de internet (los asistentes de voz comerciales): suelen acertar más, pero necesitan conexión y envían los datos fuera, y eso afecta a la **privacidad**.

**Las herramientas**

| Herramienta | Qué hace | Cómo se usa |
|---|---|---|
| **MediaPipe** (Google) | Modelos ya entrenados para manos, gestos, cuerpo y cara, que funcionan en el equipo | Librería para Python, Android, iOS y la web |
| **Teachable Machine** (Google) | Entrenar un modelo **propio** sin programar: se graban ejemplos de cada clase (por ejemplo, tres gestos inventados) con la cámara o el micrófono, y la web entrena el modelo | Desde el navegador; el modelo se exporta para usarlo en una aplicación |
| **Vosk**, **Whisper** | Reconocimiento de voz que funciona en el equipo, sin conexión | Librerías para Python y otros lenguajes |
| **OpenCV** | Leer la cámara y tratar las imágenes (girarlas, dibujar sobre ellas) | Librería para Python, C++ y otros |

**Compara**

| | Modelo ya entrenado (MediaPipe) | Modelo propio (Teachable Machine) |
|---|---|---|
| Qué reconoce | Lo que decidió quien lo entrenó (siete gestos de la mano, por ejemplo) | Lo que tú quieras, si le das ejemplos |
| Qué hace falta | Instalar la librería y el modelo | Grabar ejemplos de cada clase y entrenar |
| Cuándo conviene | Si lo que reconoce encaja con lo que necesitas | Si necesitas algo propio (gestos de una lengua de signos, sonidos de una máquina) |

---

## 3. La voz

**En una frase:** el **reconocimiento de voz** convierte lo que se dice en texto; la **síntesis de voz** convierte un texto en voz.

**Lo que tienes que saber**

- Dos usos del reconocimiento: **dictado** (todo lo que se dice se convierte en texto: la descripción de una incidencia) y **órdenes** (unas pocas frases fijas que disparan acciones: «nueva incidencia», «guardar»).
- **Límites:** el ruido, varias personas hablando a la vez, los acentos y las palabras técnicas hacen que se equivoque. En un aula con todo el grupo hablando a la vez, falla: por eso valora se maneja con gestos y no con la voz.
- **A quién ayuda:** a personas que no pueden usar el teclado o el ratón, y a cualquiera que tenga las manos ocupadas. La síntesis de voz es la base de los **lectores de pantalla** para personas ciegas.
- **Criterios:** pocas órdenes, cortas y distintas entre sí; confirmar lo que se ha entendido antes de hacer algo que no se puede deshacer («¿Eliminar la incidencia 7?»); y que se pueda hacer todo también con el teclado.

---

## 4. Los gestos de la mano

*Para la actividad [A42 · Gestos de la mano](actividades/A42-gestos-de-la-mano.md) y para valora: valorar con gestos.*

**En una frase:** el modelo localiza la mano en la imagen de la cámara, marca 21 puntos (las articulaciones de los dedos y la muñeca) y, a partir de su posición, dice qué gesto es.

**Lo que tienes que saber**

- El reconocedor de gestos de MediaPipe reconoce siete gestos: **puño**, **palma abierta**, **índice hacia arriba**, **pulgar arriba**, **pulgar abajo**, **victoria** y **«te quiero»** de la lengua de signos.
- **Falsos positivos:** el modelo puede «ver» un gesto que nadie ha hecho, por ejemplo mientras la mano se mueve de un gesto a otro. Por eso un gesto solo se da por bueno si se **repite varios fotogramas seguidos** y con confianza suficiente; y la misma acción no se repite hasta que el gesto cambia.
- **Límites:** la luz (a contraluz o con poca luz falla), la distancia a la cámara, la **fatiga** (mantener el brazo levantado cansa: no sirve para trabajar horas) y la **privacidad** (la cámara encendida).
- **Criterios:**
  - **pocos gestos, distintos entre sí y cómodos**, y asociados a acciones que se entiendan (pulgar arriba y abajo para siguiente y anterior);
  - **retroalimentación:** la aplicación dice qué gesto ha entendido (en la barra de estado, por ejemplo);
  - la cámara se **activa y se desactiva** a voluntad, y se ve cuándo está activa;
  - **siempre una alternativa** con teclado y ratón: el gesto es un atajo, no la única forma de hacer algo.

---

## 5. El cuerpo y la realidad aumentada

**En una frase:** la **detección del cuerpo** localiza la postura de una persona en la imagen; la **realidad aumentada** superpone información generada por el ordenador sobre la imagen real.

**Lo que tienes que saber**

- **El cuerpo.** El modelo de postura de MediaPipe marca 33 puntos del cuerpo (hombros, codos, muñecas, caderas, rodillas, tobillos…). Con ellos se **comparan posiciones** (si la muñeca está por encima del hombro, el brazo está levantado) o se **calculan ángulos** (el de la rodilla, entre la cadera, la rodilla y el tobillo, dice si alguien está de pie o agachado). El reconocedor de gestos, en cambio, solo mira la mano: sabe qué forma tiene, pero no dónde está respecto al cuerpo. Usos: aplicaciones de ejercicio y rehabilitación que cuentan repeticiones o corrigen la postura, juegos, y controlar una aplicación con movimientos amplios.
- **Contar repeticiones es contar cambios.** Una sentadilla dura muchas imágenes con la rodilla doblada. Si se sumara una por imagen, una sola sentadilla contaría decenas de veces. Se cuenta el **cambio de estado**: de pie, agachado y otra vez de pie es una repetición. Es la misma idea que `_ultimo` en el detector de gestos ([apartado 8](#reconocer-gestos-confianza-umbral-y-confirmación)): se actúa cuando cambia el estado confirmado, no mientras dura.
- **La realidad aumentada (RA).** Se dibuja algo sobre la imagen de la cámara en el sitio correcto: una etiqueta sobre cada objeto, unas gafas sobre una cara, las instrucciones de montaje sobre una pieza. Para saber dónde, necesita una **referencia** en la imagen: un **marcador** (un código impreso que la cámara reconoce) o, **sin marcadores**, una superficie, una cara o una mano que reconoce. Si la cámara deja de verla, porque la tapa una mano o sale de la imagen, no sabe dónde dibujar.
- **Criterios:** los mismos que con los gestos (luz, espacio, fatiga, privacidad, alternativa), y además dos propios de la realidad aumentada:
  - lo que se dibuja **no debe tapar** la información real importante;
  - tiene que ser **legible sobre cualquier fondo**. El fondo es la imagen real y cambia: un texto blanco sin fondo se pierde delante de una pared blanca. Se le pone un fondo o un borde, que es el contraste de la [UD1, apartado 3](../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).

**Compara**

| | Gestos de la mano | Cuerpo | Realidad aumentada |
|---|---|---|---|
| Qué detecta o hace | La forma de la mano | La postura de todo el cuerpo | Dibuja sobre la imagen real |
| Puntos que localiza (MediaPipe) | 21 | 33 | — (usa los de la mano, la cara o el cuerpo) |
| Ejemplo | Subir una estrella con el pulgar | Contar sentadillas | Una etiqueta sobre cada objeto que ve la cámara |

---

## 6. Diseñar una interfaz natural con criterio

**En una frase:** una interfaz natural se añade cuando **ayuda** a alguien en una situación concreta, y siempre como alternativa, nunca como la única forma de usar la aplicación.

**Lo que tienes que saber**

| Criterio | Pregunta que hay que hacerse |
|---|---|
| **Para quién** | ¿A quién ayuda y en qué situación? (manos ocupadas, movilidad reducida, distancia) |
| **Alternativa** | ¿Se puede hacer lo mismo con teclado y ratón? (WCAG, *Web Content Accessibility Guidelines*: toda la funcionalidad, también desde el teclado) |
| **Retroalimentación** | ¿Sabe la persona qué ha entendido la aplicación? |
| **Errores** | ¿Qué pasa si el reconocimiento se equivoca? ¿Se puede deshacer? ¿Se pide confirmación antes de lo irreversible? |
| **Entorno** | ¿Funciona con ruido, con poca luz, con más gente alrededor? |
| **Privacidad** | ¿Se avisa de que la cámara o el micrófono están activos? ¿Los datos salen del equipo? |
| **Esfuerzo** | ¿Cansa? ¿Se puede usar durante mucho rato? |

Se comprueba con una **prueba de usabilidad**, como la de la actividad [A14 · Prueba con usuarios](../UD1-diseno-usabilidad-y-accesibilidad/actividades/A14-prueba-con-usuarios.md): una persona que no conoce la aplicación hace tareas concretas sin ayuda, y se anota dónde duda o se equivoca.

---

## 7. Documentar y probar una aplicación

*Para valora: el manual y las pruebas.*

**En una frase:** una aplicación se entrega con su **documentación** (para quien la usa y para quien la mantiene) y **probada**, también después de cada cambio.

**Lo que tienes que saber**

- **La información persistente** es lo que se guarda aunque se cierre la aplicación: en una aplicación de incidencias, la base de datos (`incidencias.db`) y los ajustes de `QSettings`. Se **documenta su estructura**: qué tablas y campos hay, de qué tipo, qué valores admiten (la tabla `incidencias`, con sus seis campos, en `bd.py`).
- **El manual de usuario** explica a quien **usa** la aplicación cómo hacer sus tareas, no cómo está programada. La **documentación técnica** (docstrings, README) es para quien la programa o la mantiene. La **guía de referencia** es más breve: la lista de órdenes, opciones y atajos para consultar.

| | Manual de usuario | Documentación técnica (docstring, README) |
|---|---|---|
| Para quién | Quien usa la aplicación | Quien la programa o la mantiene |
| Qué cuenta | Qué hace la aplicación, cómo se instala y se abre, cómo se hace cada tarea, paso a paso y con capturas; los atajos; qué hacer ante los problemas frecuentes | La API de los componentes, la estructura de los datos y cómo está organizado el código |
| Ejemplo | «Para buscar un registro, escribe en Buscar (Alt+B)» | «`busquedaCambiada(str)` se emite cada vez que cambia el texto» |

- Hoy se suele escribir en **Markdown** y publicarse como **PDF** (*Portable Document Format*) o como **web estática** (GitHub Pages, Read the Docs): se escribe el contenido y la herramienta le da el formato.
- **Tipos de pruebas funcionales** (comprueban que la aplicación hace lo que debe):

| Prueba | Qué comprueba | Ejemplo |
|---|---|---|
| **Unitaria** | Una pieza sola, aislada del resto | Las pruebas de un componente, como un `Buscador`, con pytest-qt |
| **De integración** | Que las piezas funcionan **juntas** | En una aplicación de valoraciones: que una valoración guardada desde la ventana llega a la base de datos y que el resumen de la ventana es el que calcula el modelo |
| **De regresión** | Que lo que funcionaba **sigue funcionando** después de un cambio | Volver a pasar todas las pruebas después de cambiar el orden de los parámetros de un componente para colocarlo en Qt Designer |
| **De humo** | Lo mínimo, rápido: ¿arranca y abre la ventana? El nombre viene de la electrónica: se enchufa el aparato y se mira si sale humo | Abrir la aplicación y ver su ventana principal |
| **De aceptación** | Que hace lo que pidió quien la encargó | Recorrer con esa persona sus tareas reales |

- Las **no funcionales** comprueban cómo lo hace: rendimiento, carga, seguridad, compatibilidad, **usabilidad**…
- Las pruebas automáticas (como las de pytest) se pueden repetir en segundos después de cada cambio: por eso son la base de las pruebas de regresión.

> **Para saber más.** En el **desarrollo guiado por pruebas** (TDD), primero se escribe una prueba que falla, después el código mínimo para que pase y después se mejora el código. Con la **integración continua**, las pruebas se ejecutan solas cada vez que se sube un cambio al repositorio.

---

## 8. Una interfaz natural dentro de una aplicación de Qt

*Para la actividad [A42 · Gestos de la mano](actividades/A42-gestos-de-la-mano.md) y para valora.*

**En una frase:** el reconocimiento se mete en un objeto aparte, el **detector**, que lee la cámara sin parar la ventana y avisa con una **señal** de cada gesto, igual que un botón avisa de un clic.

**Lo que tienes que saber**

- **Un bucle o un temporizador.** Un programa sin ventana puede leer la cámara con `while True`: lee una imagen, pregunta al modelo y repite. En una aplicación de Qt eso no sirve: mientras el bucle gira, el **bucle de eventos** de Qt no puede atender los clics ni redibujar, y la ventana se queda congelada. Con un **`QTimer`**, Qt llama a un método cada pocos milisegundos (66 ms: unas 15 imágenes por segundo) y, entre una llamada y otra, sigue atendiendo la ventana.
- **El detector es un `QObject`**, un objeto de Qt sin ventana que puede tener señales propias: `gestoDetectado(str)` con el nombre del gesto y `error(str)` si no se puede abrir la cámara o cargar el modelo. No sabe nada de la aplicación que lo usa: solo dice qué gesto ha visto.
- **Umbral y confirmación.** El detector acepta un gesto solo si la confianza pasa de un **umbral** (0,6) y si se ve en **varios fotogramas seguidos** (5, un tercio de segundo); y avisa solo cuando el gesto **cambia**. Así una imagen mal reconocida no hace nada, y un gesto mantenido cuenta una sola vez.
- **Multimodal.** La ventana recibe la señal y cambia la nota por la **misma propiedad** que usan el ratón y el teclado. Desde ahí todo sigue igual: el selector se redibuja, emite su señal y se activa «Guardar». La aplicación no distingue de dónde ha llegado la nota.
- **Añadir sin tocar lo que funciona.** Los gestos van en una clase que **hereda** de la ventana (`VentanaConGestos(VentanaPrincipal)`): la ventana de antes y sus pruebas no cambian, y la nueva solo añade lo suyo.

**Compara**

| | `while True` (`ver_modelo.py`) | `QTimer` (`gestos.py`) |
|---|---|---|
| Quién decide cuándo se lee la cámara | El bucle, sin parar | Qt, cada 66 ms |
| La ventana mientras tanto | No responde (no hay bucle de eventos) | Responde con normalidad |
| Para qué sirve | Un programa pequeño para mirar qué ve el modelo | Una aplicación con interfaz gráfica |

### Reconocer gestos: confianza, umbral y confirmación

**La idea.** El modelo que reconoce gestos no está seguro de nada: para cada imagen **estima** cuál es el gesto más probable y da una **confianza**, un número de 0 a 1 que dice lo seguro que está. La aplicación decide qué hacer con esa estimación.

**El umbral.** La aplicación solo acepta el gesto si la confianza supera un **umbral**, por ejemplo 0,6:

```python
gesto = None
if mejor.category_name != "None" and mejor.score > 0.6:
    gesto = mejor.category_name
```

- `Thumb_Up` con 0,55 no supera 0,6: no cuenta.
- `"None"` es la clase del modelo para una mano sin ningún gesto conocido. Se descarta siempre, aunque venga con 0,9: el modelo está muy seguro de que **no** hay gesto.

Elegir el umbral es un **equilibrio**. Un umbral alto acepta solo lo muy seguro: hay menos **falsos positivos** (gestos que nadie ha hecho), pero más gestos reales sin reconocer, sobre todo con poca luz. Un umbral bajo hace lo contrario.

**La confirmación.** Al pasar de un gesto a otro, la mano pasa por posiciones intermedias, y el modelo puede ver un instante un gesto que nadie ha hecho. Por eso un gesto solo cuenta si se repite `CONFIRMAR` imágenes **seguidas**:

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

- `_candidato` es el gesto que se está contando, y `_repeticiones`, cuántas imágenes seguidas lleva. Si llega uno distinto, la cuenta **vuelve a empezar** desde 1.
- Al llegar a `CONFIRMAR`, el gesto queda confirmado. Se emite solo si es un gesto (no `None`) y **distinto del último confirmado**, `_ultimo`. Así, mantener el pulgar arriba no dispara la acción una y otra vez.
- «Sin gesto» (`None`) también se confirma: cambia `_ultimo` a `None`, aunque no se emite nada. Así, bajar la mano un rato permite repetir el mismo gesto.

Con `CONFIRMAR = 5` (U es pulgar arriba; V, victoria; «–», sin gesto):

| Secuencia | Qué pasa | Emisiones |
|---|---|---|
| 5 U, 2 «–», 5 U | Los 5 U se confirman y se emiten. Las 2 «–» no llegan a 5, así que `_ultimo` sigue siendo U, y el segundo pulgar, igual que el último, no se emite | 1 |
| 5 U, 5 «–», 5 U | Las 5 «–» confirman «sin gesto» y `_ultimo` pasa a `None`: el segundo pulgar es distinto del último y se emite | 2 |
| 4 U, 1 V, 4 U | La V corta la cuenta del pulgar y los 4 U siguientes empiezan desde 1: ningún gesto llega a 5 | 0 |

El tiempo mínimo que hay que mantener un gesto depende de `CONFIRMAR` y del intervalo del temporizador que lee la cámara: con 5 imágenes, una cada 66 ms, entre la primera y la quinta hay 4 intervalos, unos 0,26 s. Un `CONFIRMAR` mayor da menos falsos positivos, pero la aplicación responde más lenta.

### La ventana con gestos: detector, herencia, acción marcable y nota

**Un detector que no se ve.** El detector de gestos lee la cámara con un `QTimer` ([UD2, apartado 9](../UD2-pyside6-y-qt-designer/apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos)) y avisa con señales: `gestoDetectado(str)` y `error(str)`. No es un widget, porque no se ve: hereda de **`QObject`**, que basta para tener señales propias y un temporizador. Se crea con la ventana como **padre**, `DetectorGestos(self)`, así que se destruye con ella. La cámara no es de Qt, y hay que soltarla a mano al cerrar la ventana, en `closeEvent`.

**Reutilizable porque solo avisa.** El detector no sabe nada de la ventana: detecta el gesto y emite la señal. El significado lo pone cada aplicación en el slot que conecta: en una, el pulgar arriba pasa a la fila siguiente de una tabla; en otra, suma una estrella. Es **desacoplamiento** ([UD2, apartado 4](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso)). Y conviene que cada gesto haga lo mismo que una tecla que ya existía, como una flecha: es coherencia.

**La ventana con gestos hereda de la ventana normal.**

```python
class VentanaConGestos(VentanaPrincipal):
    def __init__(self):
        super().__init__()
        self.detector = gestos.DetectorGestos(self)
```

Se **reutiliza** la ventana entera por herencia y se le añaden los gestos **sin tocar** la original. `super().__init__()` va lo primero ([UD2, apartado 10](../UD2-pyside6-y-qt-designer/apuntes.md#10-lo-básico-de-python-para-una-ventana-clases-self-y-métodos)): crea la ventana, su diseño y sus conexiones. Si fuera al final, el detector usaría como padre una ventana aún no creada y daría un `RuntimeError`.

**Una opción marcable para encender la cámara.** Los gestos se activan con una opción marcable del menú, no están siempre encendidos: por **privacidad**, la cámara solo se enciende cuando se pide, y los gestos son solo un atajo.

**Cuando la cámara no se abre: una señal que se vuelve a emitir desde su propio slot.** Cuando el código cambia el estado de un control, el control emite **la misma señal** que si lo hubiera cambiado una persona. Si eso pasa dentro del slot de esa señal, el slot se vuelve a ejecutar.

Una opción marcable del menú, «Gestos de la mano», tiene su señal `toggled` conectada con este método, que recibe `True` al marcarla y `False` al desmarcarla:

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

Se marca la opción, pero la cámara no se puede abrir:

1. Al marcarla, `toggled` se emite con `True` y empieza la **primera** ejecución de `activar_gestos`.
2. `iniciar()` intenta abrir la cámara, no puede y devuelve `False`. Se entra en el `else`.
3. `setChecked(False)` desmarca la opción. Para Qt, la opción ha cambiado, así que emite otra vez `toggled`, ahora con `False`.
4. Empieza la **segunda** ejecución: `activar` es `False`, se entra en el primer `if`, se apaga el detector y la barra dice «Gestos desactivados».

Al final, la opción queda sin marcar, de acuerdo con la cámara apagada: el menú no engaña sobre lo que pasa (**visibilidad del estado del sistema**). Funciona bien, pero hay que tenerlo en cuenta al escribir el slot: tiene que hacer lo correcto en las dos llamadas.

**Cambiar la nota sin salirse de 1 a 5.** El pulgar arriba y el pulgar abajo hacen lo mismo que las flechas del selector:

```python
if gesto == "Thumb_Up":
    selector.nota = max(1, selector.nota + 1)       # como la flecha derecha
elif gesto == "Thumb_Down":
    selector.nota = max(1, selector.nota - 1)       # como la flecha izquierda
```

- `selector` es el `SelectorNota` de la categoría que tiene el foco; si no lo tiene ninguna, el de la primera.
- `max(1, …)` impide bajar de 1: con «sin nota» (0), tanto el pulgar arriba como el abajo dan 1, y con 1, el pulgar abajo deja 1. Para volver a «sin nota» está el puño, con `limpiar()`.
- Por arriba recorta el propio selector: su propiedad `nota` guarda `max(0, min(5, valor))` ([UD3, apartado 2](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias)). Con 5 estrellas, el pulgar arriba da 6, y el selector lo deja en 5: la nota no se sale de 1 a 5.

**Recorrer una lista en círculo.** Para pasar a la siguiente categoría y, tras la última, volver a la primera, se usa el **resto** de la división:

```python
CATEGORIAS = ("docente", "materiales", "clases")
siguiente = CATEGORIAS[(CATEGORIAS.index(actual) + 1) % len(CATEGORIAS)]
```

Desde «clases», la posición 2: (2 + 1) % 3 da 0, y vuelve a «actividades». Tres pasos seguidos desde «actividades» vuelven a «actividades».

---

## 9. Probar una aplicación con interfaz natural

*Para valora.*

**En una frase:** las pruebas automáticas no pueden hacer gestos ante la cámara, pero sí emitir la señal del detector como si los hubiera visto; con eso se prueba todo lo que hay después de la cámara.

**Lo que tienes que saber**

- **De integración, en una aplicación de valoraciones:** la ventana, el modelo y el almacén **juntos**. Se valora con el teclado o con un clic, y se comprueba que la valoración llega a la base de datos y que el resumen de la ventana es el que calcula el modelo con lo guardado.
- **Una base de datos temporal.** Cada prueba usa una base de datos nueva en una carpeta temporal (`tmp_path` y `monkeypatch`): no toca la de verdad y no depende de lo que haya dejado otra prueba.
- **Los gestos, sin cámara.** `ventana.detector.gestoDetectado.emit("Thumb_Up")` hace llegar el gesto por el mismo camino que con la cámara: la señal, la conexión y `aplicar_gesto`. Lo que queda sin probar es lo de antes de la señal (que la cámara se abra y que el modelo acierte), que se prueba a mano.
- **De regresión:** después de **cada** cambio se pasa **toda** la batería (`python -m pytest -v`), no solo las pruebas de lo que se ha tocado. Un cambio en un componente puede romper la ventana que lo usa: si `SelectorNota` dejara de pasar a `super()` las teclas que no usa, `Intro` ya no llegaría a la ventana, y lo detecta una prueba de la ventana, no una del componente.
- **La documentación también se prueba.** Una prueba puede comprobar que cada atajo del menú está en el manual y que cada columna de la base de datos está en su descripción: si se cambia el código y no la documentación, falla.

---

## 10. Entrenar un modelo propio con Teachable Machine

*Para la actividad A41.*

**En una frase:** en Teachable Machine se dan ejemplos de cada cosa que se quiere reconocer, la web entrena con ellos un modelo y se descarga para usarlo en un programa.

**Lo que tienes que saber**

- **Clases y muestras.** Una **clase** es cada cosa que el modelo tiene que distinguir («Bolígrafo», «Libreta»); una **muestra**, cada imagen de ejemplo de una clase. Hace falta también una clase para **cuando no hay nada**: el modelo siempre elige una de sus clases, y sin ella diría «Bolígrafo» delante de una mesa vacía.
- **Muestras variadas.** El modelo aprende lo que tienen en común las muestras de una clase. Si todas las del bolígrafo tienen la misma luz y el mismo fondo, puede aprender el fondo en lugar del bolígrafo. Se graban con distintas posiciones, distancias y giros, y con un número parecido de muestras en cada clase (unas 200).
- **Entrenar.** Teachable Machine no parte de cero: usa un modelo ya entrenado con millones de imágenes, que sabe reconocer formas y texturas, y solo aprende la última parte, la que decide entre las clases propias. Por eso entrena en un minuto con pocas muestras. Es el **aprendizaje por transferencia**.
- **Probar.** La vista previa (*Preview*) muestra, con la cámara, la confianza de cada clase. Se prueba con lo que **no** estaba en las muestras: otra luz, otro fondo, otro bolígrafo. Si falla, se añaden muestras de ese caso y se vuelve a entrenar.
- **Exportar.** El modelo se descarga en varios formatos. Para Python, el más sencillo es **TensorFlow Lite, Floating point**: un zip con el modelo, `model_unquant.tflite`, y los nombres de las clases, `labels.txt`, una por línea y con su número delante (`0 Bolígrafo`). OpenCV lo abre sin instalar nada más, con `cv2.dnn.readNetFromTFLite`.
- **Preparar la imagen como en el entrenamiento.** El modelo espera la imagen igual que las muestras con las que aprendió: un cuadrado de **224 × 224** píxeles recortado del centro, en **RGB** y con cada valor llevado de 0..255 a **-1..1**. `cv2.dnn.blobFromImage` lo hace en una línea. Si la imagen llega de otra forma, el modelo da resultados sin sentido aunque no haya ningún error.
- **Privacidad.** Las muestras se graban y se entrenan en el propio navegador: no se suben a ningún servidor salvo que se guarde el proyecto en Google Drive.

**Compara**

| Exportación | Qué hay en el zip | Qué hace falta en Python |
|---|---|---|
| TensorFlow Lite, Floating point | `model_unquant.tflite` y `labels.txt` | OpenCV (`cv2.dnn`) |
| TensorFlow Lite, Quantized | `model.tflite` (más pequeño, valores enteros) y `labels.txt` | Un intérprete de TensorFlow Lite |
| TensorFlow, Keras | `keras_model.h5` y `labels.txt` | TensorFlow, una instalación de cientos de megas |
| TensorFlow.js | Archivos para una página web | No es para Python |

> **Para saber más.** «Floating point» quiere decir que los pesos del modelo se guardan como números decimales; «Quantized», como enteros de 8 bits: el modelo ocupa cuatro veces menos y va más rápido en un móvil, a cambio de un poco de precisión.

---

## 11. La cámara en una ventana de Qt

*Para las actividades A41, A42, A44 y A45.*

**En una frase:** un `QTimer` lee una imagen de la cámara con OpenCV cada 66 ms, se la da al modelo y la muestra en un `QLabel`; entre una imagen y otra, la ventana sigue respondiendo.

**Lo que tienes que saber**

- **El temporizador**, no un `while True`: es lo del [apartado 8](#8-una-interfaz-natural-dentro-de-una-aplicación-de-qt). Con 66 ms entre imagen e imagen salen unas 15 por segundo: suficiente para reconocer gestos o posturas, y deja tiempo al modelo.
- **Leer la cámara.** `cv2.VideoCapture(0)` abre la primera cámara del equipo, y `isOpened()` dice si lo ha conseguido; `read()` devuelve `(ok, imagen)`; `release()` la suelta para que la puedan usar otros programas. Se suelta al apagarla y al cerrar la ventana, en `closeEvent`.
- **Una imagen es una tabla de números.** OpenCV da cada imagen como una tabla de NumPy de `alto × ancho × 3`: tres valores de 0 a 255 por píxel, en orden **BGR** (azul, verde, rojo). MediaPipe y Qt la quieren en **RGB**: `cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)`.
- **De OpenCV a Qt.** Un `QLabel` muestra una `QPixmap`. Se pasa por una `QImage`, que se crea con los datos de la tabla, su ancho, su alto y los bytes de cada fila (3 por píxel):

  ```python
  qimagen = QImage(rgb.data, ancho, alto, 3 * ancho, QImage.Format.Format_RGB888)
  self.imagen.setPixmap(QPixmap.fromImage(qimagen))
  ```

- **En espejo.** `cv2.flip(imagen, 1)` gira la imagen de izquierda a derecha. Con gestos y posturas se usa así, porque es lo natural al mirarse en una pantalla: al mover la mano derecha, se mueve la de la derecha. Con texto encima (la realidad aumentada) no se gira, porque las letras saldrían al revés.
- **Encender y apagar la cámara.** Un botón marcable (`setCheckable(True)`) enciende y apaga la cámara y, marcado o no, dice si está encendida (**privacidad** y **visibilidad del estado**). Si la cámara no se abre, el método lo desmarca, y eso vuelve a llamar al mismo método con `False`, como en el [apartado 8](#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).
- **Separar el reconocimiento de la cámara.** El método que lee la cámara solo lee y pasa la imagen a otro, `procesar(imagen)`, que no sabe de dónde viene. Así se prueba con una foto, sin cámara, y el resultado es el mismo que con la cámara.

---

## 12. Órdenes de voz con Vosk

*Para la actividad A43.*

**En una frase:** Vosk recibe el audio del micrófono a trozos y, cada vez que se termina una frase, devuelve el texto reconocido; el programa busca en él las órdenes y hace la acción de cada una.

**Lo que tienes que saber**

- **Sin conexión.** Vosk funciona en el propio equipo con un **modelo** que se descarga una vez. El pequeño en español, `vosk-model-small-es-0.42`, ocupa unos 40 MB y basta para órdenes cortas. La voz no sale del equipo.
- **El audio.** El micrófono da **muestras**: números que dicen cómo vibra el sonido en cada instante. Vosk lo quiere en **un canal** (mono), con **16 bits** por muestra (enteros, `int16`) y con la **frecuencia** con la que se grabó: 16 000 muestras por segundo es lo habitual para voz. Un archivo **WAV** guarda exactamente eso, con una cabecera que dice el formato.
- **Por frases.** `AcceptWaveform(trozo)` devuelve `True` cuando detecta un silencio después de hablar: entonces `Result()` da el texto de esa frase, en JSON (`{"text" : "rojo"}`). `FinalResult()` da lo que queda al terminar el audio. Por eso la acción llega al hacer una pausa, no a mitad de la palabra.
- **Una lista cerrada de palabras.** Con una **gramática**, la lista de las órdenes y `"[unk]"` (desconocido), el reconocedor solo elige entre esas palabras: acierta más con las órdenes, y lo demás sale como `[unk]` y se descarta. Es el criterio del [apartado 3](#3-la-voz): pocas órdenes, cortas y distintas entre sí.
- **El micrófono en otro hilo.** La librería `sounddevice` llama a un método propio cada vez que tiene un trozo de audio, pero desde **otro hilo** (otra línea de ejecución, a la vez que la de la ventana). Desde otro hilo no se deben tocar los controles de Qt: ese método solo deja el trozo en una **cola** (`queue.Queue`, segura entre hilos), y un `QTimer` de la ventana la vacía cada 100 ms y se lo da a Vosk.
- **Probar con una grabación.** El mismo audio, guardado en un WAV, se puede pasar al reconocedor tantas veces como haga falta: el resultado no depende del ruido del momento, y se comprueba que el programa hace lo que debe antes de probarlo en un aula con ruido.

> **Para saber más.** `SetWords(True)` hace que el resultado traiga también la confianza de cada palabra (`"conf"`, de 0 a 1), y con ella se puede poner un umbral, como con los gestos. Para dictar textos largos, sin lista de palabras, se usa un modelo grande o **Whisper**, que acierta más y necesita más memoria y tiempo.

---

## 13. Puntos del cuerpo: un ángulo, un umbral y repeticiones

*Para la actividad A44.*

**En una frase:** de los 33 puntos que da el modelo de postura se toman tres, se calcula el ángulo que forman y, con un umbral, se decide el estado (doblado o estirado); cada cambio de estado completo es una repetición.

**Lo que tienes que saber**

- **Los puntos.** Pose Landmarker de MediaPipe da, para cada persona, 33 puntos numerados: 11 y 12 son los hombros; 13 y 14, los codos; 15 y 16, las muñecas; 23 y 24, las caderas; 25 y 26, las rodillas. Cada punto trae `x` e `y` de 0 a 1 (fracción del ancho y del alto de la imagen), y `visibility`, de 0 a 1, lo seguro que está de que se ve. Si un punto está tapado o fuera de la imagen, el modelo se lo inventa con poca visibilidad: se descarta.
- **El ángulo de tres puntos.** El del codo es el que forman el segmento del codo al hombro y el del codo a la muñeca. `math.atan2(dy, dx)` da la dirección de cada segmento; la diferencia entre las dos es el ángulo, que se deja entre 0 y 180 grados. Para medirlo bien, las coordenadas se pasan antes a píxeles: si no, en una imagen más ancha que alta los ángulos salen deformados.
- **El umbral decide el estado.** Con el brazo estirado, el codo está cerca de 180°; al doblarlo del todo, baja de 50°. Con un **umbral** de 90°, por debajo está «doblado» y por encima, «estirado».
- **Contar cambios de estado.** El brazo está doblado durante muchas imágenes seguidas. Se cuenta solo cuando el estado **pasa** de doblado a estirado: es lo del [apartado 5](#5-el-cuerpo-y-la-realidad-aumentada).

| Imagen | Ángulo | Estado | Repeticiones |
|---|---|---|---|
| 1 | 170° | estirado | 0 |
| 2 | 60° | doblado | 0 |
| 3 | 45° | doblado | 0 |
| 4 | 165° | estirado: pasa de doblado a estirado | 1 |

> **Para saber más.** Cerca del umbral, el ángulo sube y baja unos grados de una imagen a otra, y con un solo umbral podría contar dos veces. Se evita con **dos umbrales** (histéresis): se pasa a doblado por debajo de 70° y a estirado por encima de 110°; entre los dos, el estado no cambia.

---

## 14. Marcadores ArUco: realidad aumentada con OpenCV

*Para la actividad A45.*

**En una frase:** un marcador ArUco es un cuadrado impreso de cuadros blancos y negros con un número; OpenCV lo encuentra en la imagen, dice su número y sus cuatro esquinas, y con ellas se dibuja encima en el sitio exacto.

**Lo que tienes que saber**

- **El diccionario.** Los marcadores se agrupan en **diccionarios**: `DICT_4X4_50` tiene 50 marcadores, del 0 al 49, de 4 × 4 cuadros. Con pocos cuadros, cada cuadro es más grande y se reconoce desde más lejos; con más marcadores en el diccionario, hay más números distintos.
- **Generar e imprimir.** `cv2.aruco.generateImageMarker(diccionario, número, lado)` dibuja un marcador. Necesita un **borde blanco** alrededor: el detector busca el contorno negro del marcador sobre el blanco. Se imprime sin doblarlo y sin brillos.
- **Detectar.** `cv2.aruco.ArucoDetector(diccionario).detectMarkers(imagen)` devuelve, para cada marcador que ve, sus **cuatro esquinas** en píxeles y su **número**. Funciona aunque el marcador esté girado o inclinado, porque lo que busca es el cuadrado y su dibujo interior.
- **Dibujar encima.** Con las esquinas se dibuja el contorno (`cv2.polylines`) y, encima, una etiqueta. La etiqueta lleva un **rectángulo de fondo**, para que se lea sobre cualquier imagen (los criterios del [apartado 5](#5-el-cuerpo-y-la-realidad-aumentada)). `cv2.putText` solo escribe letras sin tilde: los textos con tildes van en los controles de Qt.
- **El número dice qué es.** El programa guarda qué objeto lleva cada número (`0`: la planta; `1`: la impresora): la realidad aumentada muestra la información de ese objeto en el sitio donde está.
- **Si no se ve, no hay nada.** Tapado, demasiado lejos, con poca luz o con reflejos, el detector no lo encuentra y no se dibuja nada: por eso la misma información se puede elegir también en la ventana.

> **Para saber más.** Con las esquinas y los datos de la cámara (su calibración), OpenCV calcula también la **posición en 3D** del marcador (`solvePnP`), y con ella se dibujan objetos en 3D que se giran con el marcador. La realidad aumentada sin marcadores de los móviles (ARCore, ARKit) reconoce superficies, como el suelo o una mesa, en lugar de un marcador impreso.

---

## Dónde consultar

- **MediaPipe**, documentación oficial, en inglés: [reconocedor de gestos](https://ai.google.dev/edge/mediapipe/solutions/vision/gesture_recognizer), [puntos de la mano](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker) y [postura del cuerpo](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker).
- **MediaPipe en Python**, en inglés: [reconocedor de gestos](https://ai.google.dev/edge/mediapipe/solutions/vision/gesture_recognizer/python) y [postura del cuerpo](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker/python).
- **Teachable Machine:** [teachablemachine.withgoogle.com](https://teachablemachine.withgoogle.com/), con sus tutoriales, y los [ejemplos de código para usar los modelos exportados](https://github.com/googlecreativelab/teachablemachine-community), en inglés.
- **Vosk**, en inglés: [documentación](https://alphacephei.com/vosk/), [modelos](https://alphacephei.com/vosk/models) y [ejemplo con el micrófono en Python](https://github.com/alphacep/vosk-api/blob/master/python/example/test_microphone.py). El micrófono, con [sounddevice](https://python-sounddevice.readthedocs.io/).
- **OpenCV**, en inglés: [detección de marcadores ArUco](https://docs.opencv.org/5.x/d5/dae/tutorial_aruco_detection.html) y [el módulo `dnn`](https://docs.opencv.org/4.x/d6/d0f/group__dnn.html) (`readNetFromTFLite`, `blobFromImage`).
- **Qt para Python**, en inglés: [`QTimer`](https://doc.qt.io/qtforpython-6/PySide6/QtCore/QTimer.html) y [`QImage`](https://doc.qt.io/qtforpython-6/PySide6/QtGui/QImage.html).
- **Accesibilidad:** las pautas WCAG, en español: [resumen de las WCAG](https://www.w3.org/WAI/standards-guidelines/wcag/es), del W3C (*World Wide Web Consortium*).
- **Qt Designer y los componentes propios** (*Promote to*), en inglés: [Using Custom Widgets with Qt Designer](https://doc.qt.io/qt-6/designer-using-custom-widgets.html).
- **Pruebas:** [documentación de pytest](https://docs.pytest.org/) y de [pytest-qt](https://pytest-qt.readthedocs.io/), en inglés.
- **Libro:** McGraw-Hill, *Desarrollo de interfaces*, U6 «Pruebas, distribución e implantación de aplicaciones» (tipos de pruebas) y U7 «Documentación de proyectos» (Markdown, manual, publicación).
