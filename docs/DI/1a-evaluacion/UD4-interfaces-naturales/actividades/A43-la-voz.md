# DI · A43 · La voz: órdenes que cambian un color

**Para descargar:** el [programa terminado](A43-ordenes-voz.zip), con `grabar.py`, `voz.py`, `ventana.py`, `main.py` y `requirements.txt`, para compararlo con el propio al terminar. El modelo de voz se descarga en el paso 1.

## Introducción

**Vosk** reconoce la voz en el propio equipo, sin conexión: recibe el audio del micrófono y devuelve el texto de lo que se ha dicho. Con un modelo pequeño en español basta para entender unas pocas **órdenes**.

En esta actividad, tres órdenes, «rojo», «verde» y «azul», cambian el color de un panel. Tres botones hacen lo mismo con el ratón o con el teclado (`Alt + R`, `Alt + V`, `Alt + A`), y una etiqueta dice lo que ha oído el programa. Antes de usar el micrófono, el programa se prueba con una **grabación**: un archivo WAV da siempre el mismo resultado, haya o no ruido alrededor.

**Qué hace falta:** un micrófono (los auriculares con micrófono del aula sirven) y, para grabar la prueba, un sitio sin ruido.

El flujo, de principio a fin:

```text
grabar.py ──→ grabacion.wav ──┐
                              ├──trozos de audio──→ Vosk ──«rojo»──→ poner_color("rojo")
micrófono ──cola, cada 100 ms─┘                                              ↑
                                                         botón «Rojo» ───────┘
```

Son cinco pasos: el proyecto y el modelo, una grabación de prueba, las órdenes de la grabación, la ventana con la grabación y el micrófono.

## Paso 1 · El proyecto, su entorno y el modelo

**Qué se consigue.** La carpeta `C:\dam\di\ordenes-voz`, abierta en VS Code, con su entorno virtual, PySide6, Vosk y sounddevice, y el modelo pequeño en español.

**Lo que hay que saber.**

- **Vosk** funciona sin conexión con un **modelo** que se descarga una vez. El pequeño en español, `vosk-model-small-es-0.42`, ocupa unos 40 MB y basta para órdenes cortas. La voz no sale del equipo. [UD4, apartado 12](../apuntes-reconocer-disenar-y-probar.md#12-órdenes-de-voz-con-vosk).
- **sounddevice** lee el micrófono desde Python.

**Qué hay que hacer.**

1. En una terminal PowerShell:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\ordenes-voz
   cd C:\dam\di\ordenes-voz
   code .
   ```

2. Crea `requirements.txt`:

   ```text
   PySide6-Essentials==6.12.*
   vosk==0.3.45
   sounddevice==0.5.*
   ```

3. En la terminal de VS Code, crea el entorno, instala y descarga el modelo de la web oficial de Vosk. El zip trae una carpeta, `vosk-model-small-es-0.42`, que se queda en el proyecto:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   Invoke-WebRequest https://alphacephei.com/vosk/models/vosk-model-small-es-0.42.zip -OutFile modelo.zip
   Expand-Archive modelo.zip -DestinationPath .
   Remove-Item modelo.zip
   ```

**Comprueba que…** la línea de la terminal empieza por `(.venv)`, `pip show vosk` dice `Version: 0.3.45` y en la carpeta del proyecto está la carpeta `vosk-model-small-es-0.42`, con las carpetas `am`, `conf` y `graph`, entre otras.

## Paso 2 · Una grabación de prueba

**Qué se consigue.** El archivo `grabacion.wav`, con tu voz diciendo «rojo», «verde» y «azul».

**Lo que hay que saber.**

- El micrófono da **muestras**: números que dicen cómo vibra el sonido en cada instante. Vosk las quiere en **un canal** (mono), con **16 bits** por muestra y a la **frecuencia** con que se grabaron: 16 000 por segundo es lo habitual para voz. Un archivo **WAV** guarda exactamente eso. [UD4, apartado 12](../apuntes-reconocer-disenar-y-probar.md#12-órdenes-de-voz-con-vosk).
- `sd.rec` graba los segundos que se le pidan, y `sd.wait()` espera a que termine. El módulo `wave`, de Python, escribe el WAV con su cabecera.
- Con una grabación hecha en silencio, el programa se prueba tantas veces como haga falta sin depender del ruido del aula.

**Qué hay que hacer.** Crea `grabar.py`:

```python
"""Graba unos segundos del micrófono en grabacion.wav, en el formato que espera Vosk.

Se ejecuta con:  python grabar.py
"""
import wave
from pathlib import Path

import sounddevice as sd

FRECUENCIA = 16000          # muestras por segundo: la que usan los modelos de Vosk, como en voz.py
ARCHIVO = Path(__file__).with_name("grabacion.wav")
SEGUNDOS = 6


def main():
    print(f"Grabando {SEGUNDOS} segundos: di «rojo», «verde» y «azul», con una pausa entre cada una…")
    audio = sd.rec(SEGUNDOS * FRECUENCIA, samplerate=FRECUENCIA, channels=1, dtype="int16")
    sd.wait()                               # espera a que termine la grabación
    with wave.open(str(ARCHIVO), "wb") as wav:
        wav.setnchannels(1)                 # mono
        wav.setsampwidth(2)                 # 16 bits: 2 bytes por muestra
        wav.setframerate(FRECUENCIA)
        wav.writeframes(audio.tobytes())
    print(f"Guardado en {ARCHIVO.name}")


if __name__ == "__main__":
    main()
```

En un sitio sin ruido, con el micrófono cerca, ejecuta la orden y di las tres palabras despacio, con un segundo de pausa entre cada una:

```powershell
python grabar.py
```

**Comprueba que…** la terminal dice `Guardado en grabacion.wav` y, al abrir `grabacion.wav` con doble clic en el Explorador de archivos, se oyen las tres palabras.

**Si falla…** si no se oye nada, Windows está usando otro micrófono: en *Configuración > Sistema > Sonido > Entrada*, elige el de los auriculares y vuelve a grabar.

## Paso 3 · Las órdenes de la grabación

**Qué se consigue.** `python voz.py grabacion.wav` escribe la lista de órdenes que hay en la grabación: `['rojo', 'verde', 'azul']`.

**Lo que hay que saber.**

- El audio se le da al reconocedor **a trozos**, como llega del micrófono. `AcceptWaveform(trozo)` devuelve `True` cuando acaba una frase (detecta un silencio), y entonces `Result()` da su texto en JSON: `{"text" : "rojo"}`. `FinalResult()` da lo que queda al terminar. [UD4, apartado 12](../apuntes-reconocer-disenar-y-probar.md#12-órdenes-de-voz-con-vosk).
- La **gramática** es la lista cerrada de palabras que puede elegir el reconocedor: las tres órdenes y `"[unk]"`, la palabra desconocida, que recoge todo lo demás. Así acierta más con las órdenes, y lo que no es una orden se descarta. Son los criterios de la voz: pocas órdenes, cortas y distintas entre sí. [UD4, apartado 3](../apuntes-reconocer-disenar-y-probar.md#3-la-voz).
- `ordenes_en` saca del texto las palabras que son órdenes: `"[unk] verde"` da `["verde"]`.

**Qué hay que hacer.** Crea `voz.py`:

```python
"""Órdenes de voz con Vosk, sin conexión: entra el audio y salen las órdenes que se han dicho.

Usa el modelo pequeño en español, la carpeta vosk-model-small-es-0.42, junto a este archivo.
El audio va como lo espera Vosk: un canal (mono), 16 bits por muestra.

Se prueba con una grabación, sin micrófono:  python voz.py grabacion.wav
"""
import json
import sys
import wave
from pathlib import Path

import vosk

MODELO = Path(__file__).with_name("vosk-model-small-es-0.42")
ORDENES = ["rojo", "verde", "azul"]
FRECUENCIA = 16000          # muestras por segundo del micrófono: la que usan los modelos de Vosk

vosk.SetLogLevel(-1)        # sin los mensajes internos de Vosk en la terminal


def cargar_modelo():
    return vosk.Model(str(MODELO))


def crear_reconocedor(modelo, frecuencia=FRECUENCIA):
    """Un reconocedor que solo busca las órdenes; «[unk]» (desconocido) recoge todo lo demás."""
    gramatica = json.dumps(ORDENES + ["[unk]"])
    return vosk.KaldiRecognizer(modelo, frecuencia, gramatica)


def ordenes_en(resultado):
    """Las órdenes que hay en un resultado de Vosk, un texto JSON como '{"text" : "rojo"}'."""
    texto = json.loads(resultado)["text"]
    return [palabra for palabra in texto.split() if palabra in ORDENES]


def ordenes_de_wav(modelo, ruta):
    """Todas las órdenes de una grabación WAV, en el orden en que se dicen."""
    ordenes = []
    with wave.open(str(ruta), "rb") as wav:
        reconocedor = crear_reconocedor(modelo, wav.getframerate())
        # Se le da el audio a trozos, como llega del micrófono; True: ha terminado una frase
        while datos := wav.readframes(4000):
            if reconocedor.AcceptWaveform(datos):
                ordenes += ordenes_en(reconocedor.Result())
        ordenes += ordenes_en(reconocedor.FinalResult())   # lo que quedaba al final del archivo
    return ordenes


if __name__ == "__main__":
    print(ordenes_de_wav(cargar_modelo(), sys.argv[1]))
```

Después, en la terminal:

```powershell
python voz.py grabacion.wav
```

**Comprueba que…** escribe `['rojo', 'verde', 'azul']`.

**Si falla…** si falta o sobra alguna orden, la grabación tiene ruido o las palabras van muy seguidas: vuelve a grabar en silencio, más despacio y con pausas.

## Paso 4 · La ventana, con la grabación

**Qué se consigue.** Con `python main.py grabacion.wav`, una ventana con el panel y sus tres botones: el programa le pasa la grabación al reconocedor, el panel cambia a rojo, a verde y acaba en azul, y la etiqueta dice lo último que ha oído.

**Lo que hay que saber.**

- `procesar_audio` le da un trozo de audio al reconocedor y, cuando acaba una frase, `aplicar` hace la acción de cada orden: llama a `poner_color`, el **mismo método** que los botones. La ventana no distingue si el color llega de la voz o del ratón. [UD4, apartado 6](../apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).
- La etiqueta «Oído» es la **retroalimentación**: dice lo que ha entendido el programa, también cuando no es una orden. [UD4, apartado 3](../apuntes-reconocer-disenar-y-probar.md#3-la-voz).
- `probar_wav` pasa la grabación por `procesar_audio` a trozos, igual que hará el micrófono en el paso 5: se prueba la ventana entera sin micrófono.
- Los botones se crean en un bucle, uno por orden. `lambda _, c=color: …` guarda en `c` el color de **cada** vuelta del bucle; el `_` recoge el valor que envía `clicked`, que aquí no hace falta.

**Qué hay que hacer.** Crea `ventana.py` y `main.py`:

```python
"""La ventana: un panel que cambia de color con la voz («rojo», «verde», «azul») o con sus botones."""
import json
import wave

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

import voz

COLORES = {"rojo": "#c62828", "verde": "#2e7d32", "azul": "#1565c0"}


class VentanaVoz(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Órdenes de voz")
        self.modelo = voz.cargar_modelo()
        self.reconocedor = voz.crear_reconocedor(self.modelo)
        self.crear_controles()
        self.colocar_controles()

    def crear_controles(self):
        self.panel = QLabel("Sin color")
        self.panel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.panel.setMinimumSize(300, 150)
        self.panel.setStyleSheet("font-size: 24px;")
        self.oido = QLabel("Oído: —")
        self.botones = QHBoxLayout()
        for color in voz.ORDENES:
            boton = QPushButton("&" + color.capitalize())       # Alt + R, Alt + V, Alt + A
            boton.clicked.connect(lambda _, c=color: self.poner_color(c))
            self.botones.addWidget(boton)

    def colocar_controles(self):
        principal = QVBoxLayout(self)
        principal.addWidget(self.panel)
        principal.addLayout(self.botones)
        principal.addWidget(self.oido)

    def poner_color(self, color):
        self.panel.setText(color.capitalize())
        self.panel.setStyleSheet(f"font-size: 24px; color: white; background: {COLORES[color]};")

    def procesar_audio(self, datos):
        """Da un trozo de audio al reconocedor; al terminar una frase, aplica sus órdenes."""
        if self.reconocedor.AcceptWaveform(datos):
            self.aplicar(self.reconocedor.Result())

    def aplicar(self, resultado):
        self.oido.setText(f"Oído: {json.loads(resultado)['text'] or '—'}")
        for orden in voz.ordenes_en(resultado):
            self.poner_color(orden)

    def probar_wav(self, ruta):
        """Hace con una grabación lo mismo que con el micrófono, para probar sin depender del ruido."""
        with wave.open(str(ruta), "rb") as wav:
            self.reconocedor = voz.crear_reconocedor(self.modelo, wav.getframerate())
            while datos := wav.readframes(8000):
                self.procesar_audio(datos)
        self.aplicar(self.reconocedor.FinalResult())
```

```python
# main.py: el punto de entrada. Se ejecuta con «python main.py»
# o, para probar con una grabación en lugar del micrófono, con «python main.py grabacion.wav»
import sys

from PySide6.QtWidgets import QApplication

from ventana import VentanaVoz


def main():
    app = QApplication(sys.argv)
    ventana = VentanaVoz()
    ventana.show()
    if len(sys.argv) > 1:
        ventana.probar_wav(sys.argv[1])
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

Después, en la terminal:

```powershell
python main.py grabacion.wav
```

**Comprueba que…** la ventana se abre con el panel en azul, con el texto «Azul», y la etiqueta dice `Oído: azul` (la grabación se procesa en un instante: se ve solo el último color); y que los botones y `Alt + R`, `Alt + V` y `Alt + A` cambian el color.

## Paso 5 · El micrófono

**Qué se consigue.** Con `python main.py`, el botón «Micrófono» enciende el micrófono, y decir «verde» pone el panel en verde al hacer una pausa.

**Lo que hay que saber.**

- `sd.RawInputStream` abre el micrófono y llama a `recibir_audio` con cada trozo de 8000 muestras (medio segundo). Lo llama desde **otro hilo**, no desde el de la ventana, y desde otro hilo no se deben tocar los controles de Qt: `recibir_audio` solo deja el trozo en una **cola** (`queue.Queue`). [UD4, apartado 12](../apuntes-reconocer-disenar-y-probar.md#12-órdenes-de-voz-con-vosk).
- Un **`QTimer`** de la ventana vacía la cola cada 100 ms y pasa cada trozo a `procesar_audio`, el mismo método que usa la grabación. Es la misma idea que la cámara de las actividades anteriores. [UD4, apartado 11](../apuntes-reconocer-disenar-y-probar.md#11-la-cámara-en-una-ventana-de-qt).
- El micrófono se enciende con un botón marcable, `&Micrófono` (`Alt + M`), y empieza apagado: por **privacidad**, solo escucha cuando se pide, y el botón marcado dice que está escuchando. Si no se puede abrir, el método lo desmarca.
- La orden se aplica al terminar la frase, cuando el reconocedor detecta el silencio: hay que hacer una pausa después de cada palabra.

**Qué hay que hacer.** Sustituye `ventana.py` por esta versión. Lo nuevo: los `import` de `queue` y `sounddevice`, en `__init__` el micrófono, la cola y el temporizador, el botón «Micrófono», y los métodos `encender_microfono`, `recibir_audio`, `escuchar` y `closeEvent`.

```python
"""La ventana: un panel que cambia de color con la voz («rojo», «verde», «azul») o con sus botones."""
import json
import queue
import wave

import sounddevice as sd
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QHBoxLayout, QLabel, QPushButton, QVBoxLayout, QWidget

import voz

COLORES = {"rojo": "#c62828", "verde": "#2e7d32", "azul": "#1565c0"}


class VentanaVoz(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Órdenes de voz")
        self.modelo = voz.cargar_modelo()
        self.reconocedor = voz.crear_reconocedor(self.modelo)
        self.microfono = None
        # El micrófono deja aquí el audio, a trozos; la ventana lo recoge cada 100 ms
        self.cola = queue.Queue()
        self.temporizador = QTimer(self)
        self.temporizador.timeout.connect(self.escuchar)
        self.crear_controles()
        self.colocar_controles()

    def crear_controles(self):
        self.panel = QLabel("Sin color")
        self.panel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.panel.setMinimumSize(300, 150)
        self.panel.setStyleSheet("font-size: 24px;")
        self.oido = QLabel("Oído: —")
        self.botones = QHBoxLayout()
        for color in voz.ORDENES:
            boton = QPushButton("&" + color.capitalize())       # Alt + R, Alt + V, Alt + A
            boton.clicked.connect(lambda _, c=color: self.poner_color(c))
            self.botones.addWidget(boton)
        self.boton_microfono = QPushButton("&Micrófono")
        self.boton_microfono.setCheckable(True)
        self.boton_microfono.toggled.connect(self.encender_microfono)

    def colocar_controles(self):
        principal = QVBoxLayout(self)
        principal.addWidget(self.panel)
        principal.addLayout(self.botones)
        principal.addWidget(self.oido)
        principal.addWidget(self.boton_microfono)

    def poner_color(self, color):
        self.panel.setText(color.capitalize())
        self.panel.setStyleSheet(f"font-size: 24px; color: white; background: {COLORES[color]};")

    def encender_microfono(self, encender):
        if encender:
            self.reconocedor = voz.crear_reconocedor(self.modelo)
            try:
                self.microfono = sd.RawInputStream(samplerate=voz.FRECUENCIA, blocksize=8000, channels=1,
                                                   dtype="int16", callback=self.recibir_audio)
                self.microfono.start()
            except sd.PortAudioError:
                self.oido.setText("No se ha podido abrir el micrófono")
                self.boton_microfono.setChecked(False)  # vuelve a llamar a este método, con False
                return
            self.temporizador.start(100)
        else:
            self.temporizador.stop()
            if self.microfono is not None:
                self.microfono.close()
                self.microfono = None

    def recibir_audio(self, datos, muestras, instante, estado):
        # sounddevice llama a este método desde su propio hilo, no desde el de la ventana:
        # por eso no toca ningún control, solo deja el trozo de audio en la cola
        self.cola.put(bytes(datos))

    def escuchar(self):
        while not self.cola.empty():
            self.procesar_audio(self.cola.get())

    def procesar_audio(self, datos):
        """Da un trozo de audio al reconocedor; al terminar una frase, aplica sus órdenes."""
        if self.reconocedor.AcceptWaveform(datos):
            self.aplicar(self.reconocedor.Result())

    def aplicar(self, resultado):
        self.oido.setText(f"Oído: {json.loads(resultado)['text'] or '—'}")
        for orden in voz.ordenes_en(resultado):
            self.poner_color(orden)

    def probar_wav(self, ruta):
        """Hace con una grabación lo mismo que con el micrófono, para probar sin depender del ruido."""
        with wave.open(str(ruta), "rb") as wav:
            self.reconocedor = voz.crear_reconocedor(self.modelo, wav.getframerate())
            while datos := wav.readframes(8000):
                self.procesar_audio(datos)
        self.aplicar(self.reconocedor.FinalResult())

    def closeEvent(self, evento):
        self.boton_microfono.setChecked(False)          # suelta el micrófono al cerrar
        super().closeEvent(evento)
```

| Pieza | Qué hace |
|---|---|
| `encender_microfono` | Abre el micrófono con un reconocedor nuevo y arranca el temporizador, o lo para y cierra el micrófono |
| `recibir_audio` | Desde el hilo de sounddevice, deja cada trozo de audio en la cola |
| `escuchar` | Cada 100 ms, desde la ventana, pasa los trozos de la cola a `procesar_audio` |
| `procesar_audio` y `aplicar` | Los mismos del paso 4: el reconocedor y la acción de cada orden |

Después, en la terminal:

```powershell
python main.py
```

**Comprueba que…** el micrófono empieza apagado; al pulsar «Micrófono» y decir «verde», con una pausa después, el panel se pone verde y la etiqueta dice `Oído: verde`; al decir otra cosa, la etiqueta lo dice (o no cambia) y el color no cambia; y `python main.py grabacion.wav` sigue acabando en azul.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| `Exception: Failed to create a model` al abrir | La carpeta del modelo no está junto a `voz.py` o tiene otro nombre | Comprueba que la carpeta `vosk-model-small-es-0.42` está en la carpeta del proyecto, sin otra carpeta dentro con el mismo nombre |
| La grabación no tiene sonido | Windows usa otro micrófono | *Configuración > Sistema > Sonido > Entrada*: elige el de los auriculares |
| Faltan o sobran órdenes al probar la grabación | Ruido, o palabras muy seguidas | Graba otra vez en silencio, despacio y con pausas |
| Con el micrófono, la orden tarda en aplicarse | El reconocedor espera el silencio que cierra la frase | Haz una pausa después de cada palabra |
| «No se ha podido abrir el micrófono» | No hay micrófono, o lo usa otro programa | Conecta los auriculares y cierra los programas que usan el micrófono (Teams, el navegador) |
| `wave.Error` al abrir un WAV | El archivo no es un WAV sin comprimir (la grabadora de Windows guarda `.m4a`) | Graba con `python grabar.py` |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\ordenes-voz` tiene `grabar.py`, `voz.py`, `ventana.py`, `main.py`, `requirements.txt`, `grabacion.wav`, la carpeta `vosk-model-small-es-0.42` y `.venv` |
| 2 | `python voz.py grabacion.wav` escribe `['rojo', 'verde', 'azul']` |
| 3 | `python main.py grabacion.wav` abre la ventana con el panel en azul |
| 4 | Los botones y `Alt + R`, `Alt + V` y `Alt + A` cambian el color sin micrófono |
| 5 | Con el micrófono encendido, decir una orden cambia el color, y la etiqueta dice lo que se ha oído |
| 6 | Sabes decir para qué sirven la gramática con `"[unk]"`, la grabación de prueba y la cola entre el micrófono y la ventana |

## Hazlo tú

Graba con `python grabar.py` una frase que **no** sea una orden, por ejemplo «buenos días a todo el mundo», y pásala por `python voz.py grabacion.wav`. Después, en `crear_reconocedor`, quita la gramática (`vosk.KaldiRecognizer(modelo, frecuencia)`) y repite con la misma grabación y con la de las tres órdenes. ¿Qué cambia? Al terminar, vuelve a poner la gramática.

<details>
<summary>Solución</summary>

Con la gramática, la frase sale casi siempre como `[unk]` y la lista de órdenes queda vacía, `[]`. A veces el reconocedor confunde algún trozo con la orden más parecida: es un **falso positivo**, y por eso las órdenes tienen que ser distintas entre sí y de las palabras habituales.

Sin la gramática, el reconocedor escribe todo lo que entiende, palabra por palabra: la frase sale escrita, más o menos bien, y no tiene ninguna orden. En cambio, las órdenes sueltas se confunden más a menudo con otras palabras («rojo» puede salir como «ojo» o «debajo»), porque ahora puede elegir entre todo el vocabulario del modelo. Con una lista cerrada, el reconocedor acierta más lo poco que tiene que entender ([UD4, apartado 12](../apuntes-reconocer-disenar-y-probar.md#12-órdenes-de-voz-con-vosk)).

</details>

## Más práctica

Añade una cuarta orden, «negro», con su botón y su color, `#212121`. ¿Dónde hay que tocar? Pruébala con una grabación nueva y con el micrófono.

<details>
<summary>Solución</summary>

En `voz.py`, añadir la palabra a la lista: `ORDENES = ["rojo", "verde", "azul", "negro"]`. La gramática se construye con esa lista, así que el reconocedor ya la busca.

En `ventana.py`, añadir el color al diccionario: `"negro": "#212121"` en `COLORES`. El botón «Negro», con su atajo `Alt + N`, sale solo, porque los botones se crean en un bucle con `voz.ORDENES`. La lista de órdenes está en un solo sitio, y la gramática, los botones y la comprobación de `ordenes_en` salen de ella.

</details>

## Para ampliar

- **Vosk**, en inglés: [documentación](https://alphacephei.com/vosk/), con la lista de [modelos](https://alphacephei.com/vosk/models) de cada idioma, y el [ejemplo oficial con el micrófono en Python](https://github.com/alphacep/vosk-api/blob/master/python/example/test_microphone.py), con la misma cola entre el micrófono y el reconocedor.
- **sounddevice**, en inglés: [documentación](https://python-sounddevice.readthedocs.io/).
