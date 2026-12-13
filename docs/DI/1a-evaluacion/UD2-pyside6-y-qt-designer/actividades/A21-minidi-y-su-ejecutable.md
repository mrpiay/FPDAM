# DI · A21 · MiniDI: una ventana y su ejecutable

**Para descargar:** el [proyecto terminado](A21-minidi.zip), con `main.py`, `ventana.py` y `requirements.txt`, para compararlo con el propio al terminar.

## Introducción

**MiniDI** es la aplicación de escritorio más pequeña posible con PySide6: una ventana vacía, titulada «MiniDI», de 400 × 300 píxeles. Lo importante no es la ventana, sino lo que se hace después con ella: convertirla en un **ejecutable**, un `.exe` que se abre con doble clic en cualquier equipo con Windows, **sin tener Python instalado**.

Mientras se programa, la aplicación se lanza con `python main.py`, y eso necesita Python, el entorno virtual y PySide6. Quien solo quiere usar la aplicación no tiene nada de eso. **PyInstaller** lo resuelve: junta el programa, el intérprete de Python y las librerías en un ejecutable.

El flujo, de principio a fin:

```text
main.py + ventana.py ──python main.py──→ la ventana, en el equipo de quien programa
        │
        └──pyinstaller──→ dist\…\MiniDI-….exe ──doble clic──→ la ventana, en cualquier equipo
```

Son cuatro pasos: el proyecto y su entorno, la ventana, el ejecutable en una carpeta y el ejecutable en un solo archivo.

## Paso 1 · El proyecto y su entorno

**Qué se consigue.** La carpeta `C:\dam\di\minidi`, abierta en VS Code, con su entorno virtual y PySide6 instalado.

**Lo que hay que saber.**

- **PySide6** es la forma oficial de usar Qt desde Python; `PySide6-Essentials` instala solo sus módulos básicos, que son los que hacen falta para ventanas y controles. [UD2, apartado 1](../apuntes.md#1-herramientas-y-librerías).
- El **entorno virtual**, `.venv`, guarda el Python y las librerías de este proyecto, separados de los de otros. Se crea una vez y se activa en cada terminal nueva: la línea empieza entonces por `(.venv)`.

**Qué hay que hacer.** Hace falta tener instalados Python 3.12 (en el instalador de [python.org](https://www.python.org/downloads/), con la casilla **Add python.exe to PATH** marcada) y VS Code, con la extensión **Python** de Microsoft.

1. Abre una terminal **PowerShell** (menú Inicio → «Terminal») y escribe, una línea cada vez. `C:\dam\di` es una ruta corta y fuera de OneDrive: con rutas largas, la instalación de PySide6 falla.

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di\minidi
   cd C:\dam\di\minidi
   code .
   ```

2. En VS Code, crea el archivo `requirements.txt` con esta línea:

   ```text
   PySide6-Essentials==6.12.*
   ```

3. Abre la terminal de VS Code (*Terminal > New Terminal*) y escribe:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   | Orden | Qué hace |
   |---|---|
   | `python -m venv .venv` | Crea el entorno virtual en la carpeta `.venv` |
   | `.venv\Scripts\Activate.ps1` | Lo activa: desde ahora, `python` y `pip` son los de `.venv` |
   | `pip install -r requirements.txt` | Instala en el entorno lo que dice `requirements.txt`: PySide6 |

**Comprueba que…** la línea de la terminal empieza por `(.venv)` y `pip show PySide6-Essentials` dice `Version: 6.12…`.

**Si falla…** si al activar el entorno sale «la ejecución de scripts está deshabilitada», se permite una vez para tu usuario con `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y se vuelve a activar.

## Paso 2 · La ventana

**Qué se consigue.** Con `python main.py`, se abre una ventana vacía titulada «MiniDI», de 400 × 300 píxeles.

**Lo que hay que saber.**

- La ventana es una **clase** que hereda de `QWidget`: en su `__init__`, `super().__init__()` crea el widget, y después se le pone el título y el tamaño. [UD2, apartado 10](../apuntes.md#10-lo-básico-de-python-para-una-ventana-clases-self-y-métodos).
- `main.py` es el punto de entrada: crea la `QApplication`, una sola y antes que cualquier ventana, muestra la ventana con `show()` y arranca el **bucle de eventos** con `app.exec()`, que espera clics y teclas hasta que se cierra. [UD2, apartado 9](../apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos).

**Qué hay que hacer.** Crea estos dos archivos en la carpeta del proyecto:

```python
# ventana.py: la ventana de MiniDI
from PySide6.QtWidgets import QWidget


class VentanaMini(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MiniDI")
        self.resize(400, 300)
```

```python
# main.py: el punto de entrada. Se ejecuta con «python main.py»
import sys

from PySide6.QtWidgets import QApplication

from ventana import VentanaMini


def main():
    app = QApplication(sys.argv)
    ventana = VentanaMini()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

Después, en la terminal:

```powershell
python main.py
```

**Comprueba que…** se abre una ventana vacía con el título «MiniDI», y que al cerrarla con la X la terminal vuelve a aceptar órdenes.

**Si falla…** `ModuleNotFoundError: No module named 'PySide6'` quiere decir que el entorno no está activado, o que VS Code usa otro intérprete: `Ctrl + Mayús + P` → «Python: Select Interpreter» → el que tiene `.venv` en su ruta.

## Paso 3 · El ejecutable en una carpeta

**Qué se consigue.** La carpeta `dist\MiniDI-carpeta`, con `MiniDI-carpeta.exe`, que abre la ventana con doble clic.

**Lo que hay que saber.**

- **PyInstaller** se instala en el entorno virtual, para que vea PySide6, y se le da `main.py`, el archivo por el que empieza el programa: desde ahí sigue los `import` y mete en el ejecutable lo que hace falta. [UD2, apartado 20](../apuntes.md#20-el-ejecutable-pyinstaller).
- `--windowed` evita que se abra una terminal detrás de la ventana, y `--name` da el nombre del ejecutable.
- Sin `--onefile`, el resultado es una **carpeta**: el `.exe` y, a su lado, `_internal`, con Python y las librerías. Para llevarlo a otro equipo, se copia la carpeta entera.

**Qué hay que hacer.** En la terminal, con el entorno activado:

```powershell
pip install pyinstaller
pyinstaller --windowed --name MiniDI-carpeta main.py
```

Tarda un minuto. Después, en el Explorador de archivos, abre `C:\dam\di\minidi\dist\MiniDI-carpeta` y haz doble clic en `MiniDI-carpeta.exe`. También se puede lanzar desde la terminal:

```powershell
dist\MiniDI-carpeta\MiniDI-carpeta.exe
```

**Comprueba que…** `dist\MiniDI-carpeta` tiene `MiniDI-carpeta.exe` y la carpeta `_internal`, y que al abrir el `.exe` sale la ventana «MiniDI», sin ninguna terminal.

**Si falla…** si `pyinstaller` no se reconoce como orden, el entorno no está activado: actívalo y vuelve a instalarlo. Si el antivirus bloquea el `.exe` recién creado, se puede permitir desde el aviso: es un ejecutable propio, sin firmar.

## Paso 4 · El ejecutable en un solo archivo

**Qué se consigue.** `dist\MiniDI-unico.exe`, un único archivo que abre la ventana con doble clic y se puede llevar a otro equipo sin nada más.

**Lo que hay que saber.**

- Con **`--onefile`**, todo va dentro de un solo `.exe`. Al abrirlo, se descomprime en una carpeta temporal, que se borra al cerrarlo: por eso tarda algo más en arrancar que el de la carpeta. [UD2, apartado 20](../apuntes.md#20-el-ejecutable-pyinstaller).
- El ejecutable es de Windows, porque se crea en Windows, y funciona en un equipo sin Python.

**Qué hay que hacer.**

```powershell
pyinstaller --onefile --windowed --name MiniDI-unico main.py
dist\MiniDI-unico.exe
```

**Comprueba que…** en `dist` hay, además de la carpeta del paso 3, un archivo `MiniDI-unico.exe`, sin carpeta `_internal` a su lado, y que al abrirlo sale la ventana «MiniDI», sin ninguna terminal.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| `pyinstaller` no se reconoce como orden | No está instalado en el entorno activo | Activa `.venv` y `pip install pyinstaller` |
| Al abrir el `.exe` sale también una terminal | Se creó sin `--windowed` | Vuelve a crearlo con `--windowed` |
| El `.exe` sigue mostrando lo de antes después de cambiar el código | El ejecutable es una copia: no cambia solo | Vuelve a ejecutar `pyinstaller` |
| El `.exe` de la carpeta no arranca al copiarlo solo a otro sitio | Necesita la carpeta `_internal` que tiene al lado | Copia la carpeta entera, o usa el de `--onefile` |
| `ModuleNotFoundError` al ejecutar `python main.py` | El entorno no está activado | `.venv\Scripts\Activate.ps1` |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\minidi` tiene `main.py`, `ventana.py`, `requirements.txt` y la carpeta `.venv` |
| 2 | `python main.py` abre una ventana vacía titulada «MiniDI», de 400 × 300 |
| 3 | `dist\MiniDI-carpeta` tiene `MiniDI-carpeta.exe` y `_internal`, y el `.exe` abre la ventana sin terminal |
| 4 | `dist\MiniDI-unico.exe` es un solo archivo y abre la ventana sin terminal |
| 5 | Sabes decir para qué sirven `--windowed`, `--name` y `--onefile`, y qué hay en `dist` en cada caso |

## Hazlo tú

Copia `dist\MiniDI-unico.exe` al Escritorio y ábrelo desde allí. Después copia al Escritorio **solo** `dist\MiniDI-carpeta\MiniDI-carpeta.exe`, sin su carpeta `_internal`, y ábrelo. ¿Qué pasa en cada caso, y por qué?

<details>
<summary>Solución</summary>

`MiniDI-unico.exe` abre la ventana desde cualquier sitio: lleva dentro el programa, el intérprete y las librerías, y al abrirlo los descomprime en una carpeta temporal.

`MiniDI-carpeta.exe`, solo, no abre la ventana: da un error, porque lo que necesita (el intérprete y PySide6) está en `_internal`, junto a él. El ejecutable en carpeta se copia o se reparte **con toda la carpeta** `dist\MiniDI-carpeta` ([UD2, apartado 20](../apuntes.md#20-el-ejecutable-pyinstaller)).

</details>

## Más práctica

Cambia el título de la ventana a «MiniDI 2» y su tamaño a 600 × 400. Abre `dist\MiniDI-unico.exe` antes y después de volver a crear el ejecutable.

<details>
<summary>Solución</summary>

En `ventana.py`:

```python
        self.setWindowTitle("MiniDI 2")
        self.resize(600, 400)
```

`python main.py` ya muestra el cambio, pero `dist\MiniDI-unico.exe` sigue abriendo la ventana de antes: el ejecutable es una copia del programa tal como estaba al crearlo. Después de volver a ejecutar `pyinstaller --onefile --windowed --name MiniDI-unico main.py`, el `.exe` abre «MiniDI 2», de 600 × 400.

</details>

## Para ampliar

- **Las opciones de PyInstaller**, en su documentación oficial, en inglés: [Using PyInstaller](https://pyinstaller.org/en/stable/usage.html).
