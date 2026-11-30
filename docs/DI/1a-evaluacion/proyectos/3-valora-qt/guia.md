# DI · Proyecto 3 · valora-qt

**Para descargar:** la [plantilla](valora-qt-plantilla.zip), con lo que hace falta en todos los pasos, y el [proyecto terminado](valora-qt-terminado.zip), para compararlo con el propio al final.

## Introducción

**`valora-qt`** recoge valoraciones **anónimas** de un módulo: cada persona da de 1 a 5 estrellas al **docente**, a los **materiales** y a las **clases**, y la aplicación guarda las valoraciones en una base de datos SQLite y muestra la media de cada categoría y una **nota global ponderada**, en la que cada categoría cuenta según un peso (en %) que se puede cambiar. Al final, las estrellas también se eligen con **gestos de la mano** ante la cámara.

Este proyecto parte de lo hecho en `listareas` y en el `bugtracker`: el entorno virtual, lo básico de Python, Qt Designer, SQLite, *Promote to* y pytest-qt **se dan por sabidos**, y cada paso enlaza a los apuntes donde están. Lo nuevo es un componente **por herencia**, una **interfaz natural** con un modelo de aprendizaje automático y las pruebas, el manual y la documentación de una aplicación terminada.

Como en los proyectos anteriores, cada **funcionalidad** es el motivo para aprender la teoría que hace falta para ella, justo en ese momento, y cada paso enlaza al apartado de los apuntes que la amplía.

El proyecto tiene tres partes:

- **Parte 1 · Las estrellas y la ventana (UD3).** Cinco pasos: el modelo y el almacén, el componente de las estrellas, su ratón, teclado y foco, la ventana en Qt Designer y el diálogo de pesos.
- **Parte 2 · Valorar con gestos (UD4).** Tres pasos: ver qué reconoce el modelo de gestos, el detector y la ventana que se maneja también con la mano.
- **Parte 3 · Probar y documentar (UD4).** Tres pasos: las pruebas de integración, las de regresión y el manual con la estructura de los datos.

### Qué hace

```
┌──────────────────────────────────────────────────────────┐
│ valora-qt                                                │
│ Valoración                                               │  ← menú: guardar, pesos, gestos y salir
│ ┌ Nueva valoración ────────────────────────────────────┐ │
│ │ Docente:      ★ ★ ★ ★ ☆   4                          │ │  ← cinco estrellas por categoría
│ │ Materiales:   ★ ★ ★ ☆ ☆   3                          │ │
│ │ Clases:       ★ ★ ★ ★ ★   5                          │ │
│ │                              [ Guardar valoración ]  │ │  ← solo con las tres notas
│ └──────────────────────────────────────────────────────┘ │
│ ┌ Resumen ─────────────────────────────────────────────┐ │
│ │ 13 valoraciones                         [ Pesos… ]   │ │  ← abre el diálogo de pesos
│ │ Docente: 4.2                                         │ │  ← media de cada categoría
│ │ Materiales: 3.6                                      │ │
│ │ Clases: 3.9                                          │ │
│ │ Nota global: 3.9                                     │ │  ← media ponderada
│ └──────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────┘
```

| Nº | Requisito |
|---|---|
| R1 | Al abrir, la aplicación muestra el resumen de lo guardado. Si no hay nada, dice «Aún no hay valoraciones». |
| R2 | Cada categoría se valora de **1 a 5 estrellas**, con el ratón o con el teclado. «Guardar valoración» está desactivado hasta que las tres categorías tienen nota. |
| R3 | Al guardar, la valoración se guarda en la base de datos, el formulario se vacía para la siguiente persona y el resumen se actualiza. |
| R4 | El resumen muestra el **número de valoraciones**, la **media** de cada categoría con un decimal y la **nota global ponderada**. |
| R5 | Los pesos se cambian en un **diálogo** aparte. Tienen que sumar 100 %: si no, «Aceptar» está desactivado y un aviso dice cuánto falta o sobra. Los pesos se guardan. |
| R6 | Al cambiar los pesos, la nota global se recalcula sola, sin volver a introducir ninguna valoración. |
| R7 | Todo se puede hacer **solo con el teclado**: `Tab` para moverse, `Alt` + letra para ir a cada categoría, las teclas `1` a `5` o las flechas para elegir la nota, `Intro` o `Ctrl + S` para guardar y `Ctrl + P` para los pesos. Cada control tiene un nombre que lee el lector de pantalla. |
| R8 | Las valoraciones son **anónimas**: solo se guardan las tres notas. |
| R9 | Con la opción **Gestos de la mano** (`Ctrl + G`), las notas también se eligen con gestos ante la cámara: pulgar arriba o abajo para una estrella más o menos, victoria para pasar a la categoría siguiente y palma abierta para guardar. |

La **nota global** es una media ponderada: la media de cada categoría por su peso, sumadas, y entre 100. Con las medias 4.0, 3.0 y 5.0 y los pesos de partida (40, 30 y 30): (4.0 · 40 + 3.0 · 30 + 5.0 · 30) / 100 = 4.0. Por eso los pesos tienen que sumar 100: si no, la nota global no estaría entre 1 y 5.

### Las capas

**El modelo calcula, el almacén guarda y la interfaz dibuja**, como en el `bugtracker` ([UD2, apartado 17](../../UD2-pyside6-y-qt-designer/apuntes.md#17-una-aplicación-por-capas-quién-importa-a-quién-y-la-interfaz-de-un-módulo)). El componente de las estrellas no sabe para qué se usa, y el detector de gestos no sabe nada de valoraciones: solo avisa, con una señal, del gesto que ve.

```
┌──────────────────────────────────────────────────────────────┐
│ GESTOS          gestos.py         la cámara y el modelo       │  pasos 6 y 7
└──────────────────────────────┬───────────────────────────────┘
                               │ gestoDetectado("Thumb_Up")
┌──────────────────────────────▼───────────────────────────────┐
│ INTERFAZ  ventana.ui → ui_ventana.py   el diseño (Designer)  │  pasos 4, 5 y 8
│           ventana.py                   recoge lo pulsado     │
│           dialogo_pesos.py             pide los pesos        │
│           ventana_gestos.py            la ventana, con gestos│
│           main.py                      abre la ventana       │
└───────┬───────▲────────────────┬─────────────────┬───────────┘
        │ usa   │ notaCambiada   │ resumir()       │ guarda y lee
        │ ×3    │                │                 │
┌───────▼───────┴────┐  ┌────────▼────────┐  ┌─────▼───────────┐
│ COMPONENTE         │  │ MODELO          │  │ ALMACÉN         │
│ selector_nota.py   │  │ modelo.py       │  │ almacen.py      │
│ pasos 2 y 3        │  │ paso 1          │  │ paso 1          │
└────────────────────┘  └─────────────────┘  └────────┬────────┘
                                                      ▼
                                                  valora.db
```

### Cómo se trabaja con la plantilla

La [plantilla](valora-qt-plantilla.zip) es la carpeta `valora-qt`. La carpeta del proyecto empieza casi vacía, y los archivos llegan en el paso que los necesita:

```
valora-qt
├── requirements.txt          las librerías del proyecto
├── pytest.ini                la configuración de pytest: no busca pruebas en pasos
└── pasos
    ├── modelo.py                 vacío: se mueve a su sitio en el paso 1
    ├── almacen.py, test_modelo.py y test_almacen.py   … también en el paso 1
    ├── selector_nota.py          … en el paso 2
    ├── test_selector_nota.py     … en el paso 3
    ├── ventana.py, main.py y test_ventana.py          … en el paso 4
    ├── dialogo_pesos.py y test_dialogo_pesos.py       … en el paso 5
    ├── ver_modelo.py             … en el paso 6
    ├── gestos.py y test_gestos.py                     … en el paso 7
    ├── ventana_gestos.py y test_ventana_gestos.py     … en el paso 8
    ├── test_integracion.py       … en el paso 9
    ├── MANUAL.md y DATOS.md      … en el paso 11
    ├── paso1                     los archivos tal como quedan al final del paso 1
    ├── paso2                     … del paso 2
    ├── …
    └── paso11                    … del paso 11: la aplicación terminada
```

- `pasos\pasoN\` tiene **todos los archivos del proyecto tal como quedan al final del paso N**, completos. En cada paso, la tabla «Qué cambia» dice qué archivos cambian.
- **El proyecto se recorre en orden: cada paso parte de cómo queda el anterior.** El paso 1 empieza con la plantilla recién descomprimida. Para retomarlo en otro paso (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), primero se comprueba que en la carpeta del proyecto está el entorno virtual (`.venv`): si no está, se crea y se instalan los requisitos como en el [paso 1](#paso-1--el-modelo-y-el-almacén) (`python -m venv .venv`, `.venv\Scripts\Activate.ps1` y `pip install -r requirements.txt`). Después se parte del final del paso anterior: con la aplicación cerrada, desde la carpeta del proyecto, la orden `Copy-Item pasos\paso4\* . -Recurse -Force` deja todos los archivos como quedan al final del paso 4, para seguir en el paso 5 (con otro paso, se cambia el número). Desde ahí se hace ese paso y los siguientes, en orden.
- **El código no se escribe.** Los archivos de Python (`.py`) y de texto (`.md`) que cambian se abren en `pasos\pasoN\`, se copia todo su contenido (`Ctrl + A` y `Ctrl + C`) y se pega en el archivo del mismo nombre de la carpeta del proyecto, en lugar de lo que había (`Ctrl + A`, `Ctrl + V` y `Ctrl + S`).
- En la guía, el desplegable de un archivo que ya existía muestra **solo lo que cambia**, con la clase y el método donde está; `# …` (`<!-- … -->` en un `.ui`) marca lo que se omite porque sigue igual. El archivo completo, el que se copia, es el de `pasos\pasoN\`. Los archivos nuevos se muestran enteros.
- Los archivos **nuevos** que no son diseños están **vacíos** en `pasos\`. Cuando el paso lo pide, se mueven a la carpeta del proyecto con `Move-Item` y se rellenan con el contenido de `pasos\pasoN\`.
- **El diseño** (`ventana.ui`) **no se copia: se hace en Qt Designer**, con las tablas de los pasos 4 y 5. El de `pasos\pasoN\` es el diseño tal como tiene que quedar: se abre en Qt Designer (*File > Open*) para compararlo con el propio.
- **El código generado** (`ui_ventana.py`) **no se copia ni se edita**: lo crea `pyside6-uic` a partir del `.ui`. El de `pasos\pasoN\` sirve para compararlo.
- Lo único que se hace a mano son el diseño y los «Hazlo tú».
- La aplicación y las pruebas se ejecutan siempre desde la carpeta del proyecto, con el entorno activado: `python main.py` y `python -m pytest -v`. Los archivos de `pasos\` no se ejecutan: solo se leen y se copian.
- `pytest.ini` le dice a pytest que no busque pruebas en `pasos\` (donde están, repetidas, las de cada paso) ni en `.venv\`: así `python -m pytest -v`, desde la carpeta del proyecto, pasa solo las pruebas del proyecto. No se toca.

### Cómo es cada paso

| Parte | Qué tiene |
|---|---|
| **Qué se consigue** | La funcionalidad nueva, en una frase |
| **Lo que hay que saber** | La teoría que hace falta para ella, breve, con el enlace al apartado de los apuntes que la amplía |
| **Qué hay que hacer** | Lo que se hace en Qt Designer, paso a paso, y qué archivos se copian de `pasos\pasoN\` y, desplegable, lo que cambia en cada uno |
| **Qué cambia y por qué** | Una tabla con lo que había antes y lo que hay ahora, y el motivo de cada cambio |
| **Comprueba que…** | Lo que tiene que pasar al ejecutar la aplicación y las pruebas. No se pasa al paso siguiente hasta que se cumple |
| **Hazlo tú** | Un cambio pequeño que se hace **sin copiar**, con una pista. La solución está en un desplegable, para comprobarla después |

El cambio de cada «Hazlo tú» ya viene incluido en los archivos del paso siguiente: si estaba bien hecho, al copiarlos no cambia nada en esa parte.

Lo importante no es que la aplicación funcione, sino **saber dónde está cada cosa, para qué sirve y qué habría que tocar para cambiarla**. Por eso el código lleva sus comentarios y cada paso explica sus cambios: hay que leerlos, no solo copiarlos.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Las estrellas y la ventana](#parte-1--las-estrellas-y-la-ventana)
  - [Paso 1 · El modelo y el almacén](#paso-1--el-modelo-y-el-almacén)
  - [Paso 2 · Las estrellas: un componente por herencia](#paso-2--las-estrellas-un-componente-por-herencia)
  - [Paso 3 · Ratón, teclado y foco](#paso-3--ratón-teclado-y-foco)
  - [Paso 4 · La ventana en Qt Designer](#paso-4--la-ventana-en-qt-designer)
  - [Paso 5 · El diálogo de pesos](#paso-5--el-diálogo-de-pesos)
- [Parte 2 · Valorar con gestos](#parte-2--valorar-con-gestos)
  - [Paso 6 · Ver qué reconoce el modelo](#paso-6--ver-qué-reconoce-el-modelo)
  - [Paso 7 · El detector de gestos](#paso-7--el-detector-de-gestos)
  - [Paso 8 · Valorar con gestos](#paso-8--valorar-con-gestos)
- [Parte 3 · Probar y documentar](#parte-3--probar-y-documentar)
  - [Paso 9 · Pruebas de integración](#paso-9--pruebas-de-integración)
  - [Paso 10 · Pruebas de regresión](#paso-10--pruebas-de-regresión)
  - [Paso 11 · El manual y los datos](#paso-11--el-manual-y-los-datos)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Calificación](#calificación)

---

# Parte 1 · Las estrellas y la ventana

Primero, lo que no se ve: los datos y los cálculos. Después, el componente de las estrellas, que la ventana usa tres veces, y la ventana con su diálogo.

## Paso 1 · El modelo y el almacén

**Qué se consigue.** El proyecto instalado y las dos capas de abajo: el **modelo** (`modelo.py`), con qué es una valoración, qué son los pesos y todos los cálculos, y el **almacén** (`almacen.py`), con todo el SQL (*Structured Query Language*, el lenguaje de las bases de datos). Con sus pruebas, que pasan sin abrir ninguna ventana.

**Lo que hay que saber.**

- **Entorno y librerías**, como en el `bugtracker`: [UD2, apartado 1](../../UD2-pyside6-y-qt-designer/apuntes.md#1-herramientas-y-librerías). `requirements.txt` añade **MediaPipe** (`mediapipe`), la librería de los gestos de la parte 2, que instala también **OpenCV** (`cv2`), la que lee la cámara. MediaPipe falla en Windows con rutas largas o con ñ, tildes o espacios: por eso la carpeta es `C:\dam\di\valora-qt`.
- **El modelo no usa Qt ni SQL.** `Valora` y `Pesos` son **clases de datos** (`@dataclass(frozen=True)`): Python les escribe el método que las crea (`Valora(4, 3, 5)`), el que las compara (`==`) y el que las muestra, y `frozen=True` impide cambiarlas. `Pesos.validos` y `Pesos.aviso` dicen si los pesos suman 100 y qué falta o sobra: **la regla está en el modelo**, y el diálogo del paso 5 solo la muestra. `resumir` devuelve el resumen entero, con sus textos ya escritos («3 valoraciones», «4.0», «–»): la ventana no hace ninguna cuenta. [UD2, apartado 17](../../UD2-pyside6-y-qt-designer/apuntes.md#17-una-aplicación-por-capas-quién-importa-a-quién-y-la-interfaz-de-un-módulo).
- **El almacén**: `RUTA_BD` junto a `almacen.py`, una conexión por operación cerrada en `finally`, `?` para cada valor y `commit()` para guardar. Las restricciones `CHECK` hacen que SQLite rechace una nota fuera de 1 a 5, aunque el código intentara guardarla. [UD2, apartado 11](../../UD2-pyside6-y-qt-designer/apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas) y [apartado 16](../../UD2-pyside6-y-qt-designer/apuntes.md#16-la-inyección-sql).
- **Las pruebas** con pytest, como las del `Buscador`: [UD3, apartado 3](../../UD3-componentes-reutilizables/apuntes.md#3-pruebas-unitarias). Las del almacén cambian `RUTA_BD` por una base de datos temporal (`tmp_path` y `monkeypatch`): `valora.db` no se toca.

**Qué hay que hacer.**

1. Descarga [`valora-qt-plantilla.zip`](valora-qt-plantilla.zip) en la carpeta *Descargas*. En una terminal **PowerShell**, una línea cada vez:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di
   Expand-Archive $HOME\Downloads\valora-qt-plantilla.zip -DestinationPath C:\dam\di
   cd C:\dam\di\valora-qt
   code .
   ```

2. En la terminal de VS Code (`Ctrl + ñ`), crea el entorno, actívalo e instala las librerías. La instalación tarda unos minutos, porque MediaPipe y OpenCV son grandes:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Elige el intérprete del entorno: `Ctrl + Mayús + P` → «Python: Select Interpreter» → el que tiene `.venv` en su ruta.
4. Mueve a la carpeta del proyecto los cuatro archivos vacíos del paso:

   ```powershell
   Move-Item pasos\modelo.py .
   Move-Item pasos\almacen.py .
   Move-Item pasos\test_modelo.py .
   Move-Item pasos\test_almacen.py .
   ```

5. Copia en cada uno el contenido del de `pasos\paso1\` y pasa las pruebas:

   ```powershell
   python -m pytest -v
   ```

<details>
<summary><code>pasos\paso1\modelo.py</code></summary>

```python
"""El modelo de valora-qt: los datos y todos los cálculos.

Este módulo no usa Qt ni SQL: solo Python. Por eso se puede probar con pytest
sin abrir ninguna ventana. La ventana le pide el resumen ya calculado y lo dibuja.
"""
from dataclasses import dataclass

# ── Las categorías ───────────────────────────────────────────────────────
# El nombre interno (el de las columnas de la base de datos) y el que se ve
CATEGORIAS = ("docente", "materiales", "clases")
NOMBRES = {"docente": "Docente", "materiales": "Materiales", "clases": "Clases"}

NOTA_MINIMA = 1
NOTA_MAXIMA = 5


# ── Una valoración: una nota de 1 a 5 para cada categoría ────────────────
@dataclass(frozen=True)
class Valora:
    docente: int
    materiales: int
    clases: int

    def nota(self, categoria):
        """La nota de una categoría: valora.nota("docente")."""
        return getattr(self, categoria)


# ── Los pesos: cuánto cuenta cada categoría en la nota global, en % ──────
@dataclass(frozen=True)
class Pesos:
    docente: int = 40
    materiales: int = 30
    clases: int = 30

    def peso(self, categoria):
        return getattr(self, categoria)

    @property
    def suma(self):
        return self.docente + self.materiales + self.clases

    @property
    def validos(self):
        """Los pesos solo son válidos si suman exactamente 100."""
        return self.suma == 100

    @property
    def aviso(self):
        """El mensaje para quien los está cambiando: cuánto falta o sobra."""
        if self.suma < 100:
            return f"Faltan {100 - self.suma} puntos para llegar a 100 %"
        if self.suma > 100:
            return f"Sobran {self.suma - 100} puntos: la suma pasa de 100 %"
        return ""


# ── El resumen, ya calculado y en texto: la ventana solo lo copia ──────
@dataclass(frozen=True)
class Resumen:
    total: str          # "3 valoraciones"
    medias: dict        # la media de cada categoría, con un decimal: {"docente": "4.0", ...}
    nota_global: str    # la media ponderada, con un decimal: "3.7"


# ── Los cálculos ─────────────────────────────────────────────────────────
def formatear(numero):
    """Un número con un decimal y punto decimal (3.8). Sin número, una raya."""
    return "–" if numero is None else f"{numero:.1f}"


def media(valoras, categoria):
    """La media de una categoría. None si no hay valoraciones."""
    if not valoras:
        return None
    return sum(v.nota(categoria) for v in valoras) / len(valoras)


def nota_global(valoras, pesos):
    """La media ponderada: cada media por su peso, y la suma entre 100.

    Con docente 4.0 (40 %), materiales 3.0 (30 %) y clases 5.0 (30 %):
    (4.0 · 40 + 3.0 · 30 + 5.0 · 30) / 100 = 4.0
    """
    if not valoras:
        return None
    return sum(media(valoras, c) * pesos.peso(c) for c in CATEGORIAS) / 100


def resumir(valoras, pesos):
    """Todo lo que muestra el resumen, ya en texto. Sin valoraciones, las notas son «–»."""
    if not valoras:
        total = "Aún no hay valoraciones"
    elif len(valoras) == 1:
        total = "1 valoración"
    else:
        total = f"{len(valoras)} valoraciones"
    medias = {c: formatear(media(valoras, c)) for c in CATEGORIAS}
    return Resumen(total, medias, formatear(nota_global(valoras, pesos)))
```

</details>

<details>
<summary><code>pasos\paso1\almacen.py</code></summary>

```python
"""El almacén de valora-qt: guarda y lee las valoraciones y los pesos con SQLite.

Aquí está todo el SQL. Este módulo no usa Qt: si algo falla, lanza sqlite3.Error
y es la ventana quien muestra el mensaje.
"""
import sqlite3
from pathlib import Path

from modelo import Pesos, Valora

# La base de datos se guarda junto a este archivo, se ejecute desde donde se ejecute
RUTA_BD = Path(__file__).with_name("valora.db")


def conectar():
    conexion = sqlite3.connect(RUTA_BD)
    conexion.row_factory = sqlite3.Row   # acceso por nombre: fila["docente"]
    return conexion


# ── Crear las tablas (solo la primera vez) ───────────────────────────────
def crear_bd():
    conexion = conectar()
    try:
        # Una fila por valoración. CHECK: la base de datos no acepta notas fuera de 1 a 5
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS valora (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                docente    INTEGER NOT NULL CHECK (docente BETWEEN 1 AND 5),
                materiales INTEGER NOT NULL CHECK (materiales BETWEEN 1 AND 5),
                clases     INTEGER NOT NULL CHECK (clases BETWEEN 1 AND 5)
            )
        """)
        # Una sola fila (id = 1) con los pesos de la nota global
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS pesos (
                id         INTEGER PRIMARY KEY CHECK (id = 1),
                docente    INTEGER NOT NULL,
                materiales INTEGER NOT NULL,
                clases     INTEGER NOT NULL
            )
        """)
        conexion.commit()
    finally:
        conexion.close()


# ── Las valoraciones ─────────────────────────────────────────────────────
def guardar_valora(valora):
    conexion = conectar()
    try:
        # Los ? se sustituyen por los valores, en orden: nunca se pegan al texto del SQL
        conexion.execute(
            "INSERT INTO valora (docente, materiales, clases) VALUES (?, ?, ?)",
            (valora.docente, valora.materiales, valora.clases),
        )
        conexion.commit()
    finally:
        conexion.close()


def leer_valoras():
    conexion = conectar()
    try:
        filas = conexion.execute("SELECT docente, materiales, clases FROM valora ORDER BY id").fetchall()
        return [Valora(f["docente"], f["materiales"], f["clases"]) for f in filas]
    finally:
        conexion.close()


# ── Los pesos ────────────────────────────────────────────────────────────
def leer_pesos():
    """Los pesos guardados o, si aún no se han cambiado nunca, los de por defecto."""
    conexion = conectar()
    try:
        fila = conexion.execute("SELECT docente, materiales, clases FROM pesos WHERE id = 1").fetchone()
        return Pesos() if fila is None else Pesos(fila["docente"], fila["materiales"], fila["clases"])
    finally:
        conexion.close()


def guardar_pesos(pesos):
    conexion = conectar()
    try:
        # INSERT OR REPLACE: si ya hay una fila con id = 1, la sustituye
        conexion.execute(
            "INSERT OR REPLACE INTO pesos (id, docente, materiales, clases) VALUES (1, ?, ?, ?)",
            (pesos.docente, pesos.materiales, pesos.clases),
        )
        conexion.commit()
    finally:
        conexion.close()
```

</details>

<details>
<summary><code>pasos\paso1\test_modelo.py</code></summary>

```python
"""Pruebas del modelo: los cálculos, sin ventanas ni base de datos.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
import pytest

from modelo import Pesos, Valora, formatear, media, nota_global, resumir

# Tres valoraciones de ejemplo
VALORAS = [Valora(4, 3, 5), Valora(5, 2, 4), Valora(3, 4, 3)]


def test_media_de_una_categoria():
    assert media(VALORAS, "docente") == 4.0          # (4 + 5 + 3) / 3
    assert media(VALORAS, "materiales") == 3.0       # (3 + 2 + 4) / 3


def test_sin_valoraciones_no_hay_media_ni_nota_global():
    assert media([], "docente") is None
    assert nota_global([], Pesos()) is None


def test_nota_global_ponderada():
    # docente 4.0 · 40 + materiales 3.0 · 30 + clases 4.0 · 30 = 370 → 3.7
    assert nota_global(VALORAS, Pesos(40, 30, 30)) == pytest.approx(3.7)


def test_cambiar_los_pesos_cambia_la_nota_global():
    # Solo cuenta docente: la nota global es la media de docente
    assert nota_global(VALORAS, Pesos(100, 0, 0)) == pytest.approx(4.0)


def test_pesos_validos_y_aviso():
    assert Pesos(40, 30, 30).validos
    assert Pesos(40, 30, 30).aviso == ""
    assert not Pesos(40, 30, 20).validos
    assert Pesos(40, 30, 20).aviso == "Faltan 10 puntos para llegar a 100 %"
    assert Pesos(50, 30, 30).aviso == "Sobran 10 puntos: la suma pasa de 100 %"


def test_resumen_y_textos():
    resumen = resumir(VALORAS, Pesos())
    assert resumen.total == "3 valoraciones"
    assert resumen.medias == {"docente": "4.0", "materiales": "3.0", "clases": "4.0"}
    assert resumen.nota_global == "3.7"
    assert resumir([Valora(5, 5, 5)], Pesos()).total == "1 valoración"
    assert resumir([], Pesos()).total == "Aún no hay valoraciones"
    assert resumir([], Pesos()).nota_global == formatear(None) == "–"
```

</details>

<details>
<summary><code>pasos\paso1\test_almacen.py</code></summary>

```python
"""Pruebas del almacén: guardar y leer con SQLite, en una base de datos de prueba.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
import sqlite3

import pytest

import almacen
from modelo import Pesos, Valora


@pytest.fixture(autouse=True)
def bd_de_prueba(tmp_path, monkeypatch):
    # Cada prueba usa una base de datos nueva en una carpeta temporal: valora.db no se toca
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    almacen.crear_bd()


def test_guardar_y_leer_valoraciones():
    almacen.guardar_valora(Valora(4, 3, 5))
    almacen.guardar_valora(Valora(5, 2, 4))
    assert almacen.leer_valoras() == [Valora(4, 3, 5), Valora(5, 2, 4)]


def test_la_base_de_datos_no_acepta_notas_fuera_de_1_a_5():
    with pytest.raises(sqlite3.IntegrityError):
        almacen.guardar_valora(Valora(6, 3, 5))


def test_pesos_por_defecto_y_guardados():
    assert almacen.leer_pesos() == Pesos(40, 30, 30)
    almacen.guardar_pesos(Pesos(50, 25, 25))
    almacen.guardar_pesos(Pesos(60, 20, 20))        # sustituye, no añade otra fila
    assert almacen.leer_pesos() == Pesos(60, 20, 20)
```

</details>

**La interfaz del modelo y del almacén.** Para usarlos, la ventana solo necesita esto:

| Qué | Qué recibe | Qué devuelve |
|---|---|---|
| `Valora(docente, materiales, clases)` | Las tres notas, de 1 a 5 | Una valoración. `valora.nota("docente")` da una de sus notas |
| `Pesos(docente, materiales, clases)` | Los tres pesos, en %; sin nada, 40, 30 y 30 | Unos pesos. `pesos.validos` dice si suman 100 y `pesos.aviso`, cuánto falta o sobra |
| `resumir(valoras, pesos)` | La lista de valoraciones y los pesos | Un `Resumen`, ya en texto: `total` («3 valoraciones»), `medias` (la de cada categoría: `{"docente": "4.0", …}`) y `nota_global` («3.7») |
| `almacen.crear_bd()` | Nada | Nada: crea las tablas `valora` y `pesos` si no existen |
| `almacen.guardar_valora(valora)` y `almacen.leer_valoras()` | Una `Valora`, o nada | Nada, o la lista de todas las valoraciones |
| `almacen.guardar_pesos(pesos)` y `almacen.leer_pesos()` | Unos `Pesos`, o nada | Nada, o los pesos guardados (si no hay, los de partida) |

Cualquier función del almacén puede fallar con `sqlite3.Error`: como en el `bugtracker`, el almacén no muestra mensajes, y es la ventana quien avisa.

**Qué cambia y por qué**

| Archivo | Antes | Ahora (paso 1) | Por qué |
|---|---|---|---|
| `modelo.py` | No existía | `Valora`, `Pesos`, `Resumen` y los cálculos | Todo lo que se calcula, en un sitio que se prueba sin ventanas |
| `almacen.py` | No existía | Las tablas y las funciones para guardar y leer | Todo el SQL, en un solo archivo |
| `test_modelo.py` y `test_almacen.py` | No existían | Seis pruebas del modelo y tres del almacén | Saber, con una orden, si los cálculos y el SQL siguen bien |

**Comprueba que…**

- `pip list` muestra `PySide6-Essentials` 6.12, `pytest` 9.2, `pytest-qt` 4.5 y `mediapipe` 1.2.
- `python -m pytest -v` da `9 passed`.
- Sabes decir, sin mirar, dónde se decide que los pesos son válidos (`Pesos.validos`, en el modelo), qué impide guardar un 6 (el `CHECK` de la tabla `valora`) y por qué `valora.db` no aparece al pasar las pruebas (usan una base de datos temporal).

**Hazlo tú.** Escribe una séptima prueba en `test_modelo.py`, `test_solo_cuentan_los_materiales`: con todo el peso en materiales, la nota global de `VALORAS` tiene que ser la media de materiales. Tiene que salir `10 passed`.

*Pista:* copia `test_cambiar_los_pesos_cambia_la_nota_global` y cambia los pesos y el resultado. ¿Cuánto vale la media de materiales de `VALORAS`?

<details>
<summary>Solución</summary>

Después de `test_cambiar_los_pesos_cambia_la_nota_global`:

```python
def test_solo_cuentan_los_materiales():
    # Valor límite: todo el peso en materiales, y la nota global es la media de materiales
    assert nota_global(VALORAS, Pesos(0, 100, 0)) == pytest.approx(3.0)
```

La media de materiales es (3 + 2 + 4) / 3 = 3.0. `pytest.approx` compara números decimales sin exigir que coincidan hasta el último decimal: con decimales, `0.1 + 0.2 == 0.3` es falso.

</details>

## Paso 2 · Las estrellas: un componente por herencia

**Qué se consigue.** El componente **`SelectorNota`**: cinco estrellas y la nota en número, que se ven llenas hasta la nota. Todavía solo **se ve**: la nota se cambia desde el código, y el ratón y el teclado llegan en el paso 3. Se prueba solo, con `python selector_nota.py`.

**Lo que hay que saber.**

- **Por herencia.** `class SelectorNota(QFrame)`: el selector **es** un `QFrame` (un control que puede llevar un marco) y tiene todo lo suyo sin escribirlo; dentro, coloca cinco `QToolButton` y una `QLabel` en un `QHBoxLayout`. El `Buscador` del `bugtracker`, en cambio, era composición pura: un `QWidget` vacío con controles dentro. [UD3, apartado 1](../../UD3-componentes-reutilizables/apuntes.md#1-qué-es-un-componente-reutilizable) y [apartado 7](../../UD3-componentes-reutilizables/apuntes.md#7-un-componente-por-herencia-selectornota).
- **`super().__init__(parent)`** crea primero la parte de `QFrame`. El `parent` va primero, como en todos los controles de Qt: en el paso 4, el código generado lo creará con `SelectorNota(self.grpNueva)`.
- **El estado y el dibujo.** `_nota` guarda la nota (con `_`: es interno) y `_dibujar()` pone cada estrella llena (★) o vacía (☆) y el número. Cada vez que cambia la nota, se redibuja.
- **Una propiedad de Qt.** `nota = Property(int, _get_nota, _set_nota)` se usa como un atributo, `selector.nota = 4`, pero ejecuta `_set_nota`, que deja el valor entre 0 y 5. El 0 es «sin nota». `Property`, de `PySide6.QtCore`, registra la nota en Qt con su tipo (`int`), como las propiedades de los controles de Qt. En el paso 3 se le añade la señal que avisa de cada cambio. [UD3, apartado 2](../../UD3-componentes-reutilizables/apuntes.md#2-propiedades-métodos-y-señales-propias).
- **Probar el componente solo.** El bloque `if __name__ == "__main__":` del final solo se ejecuta con `python selector_nota.py`, no cuando otro archivo lo importa: abre una ventana de prueba con cuatro selectores. [UD2, apartado 9](../../UD2-pyside6-y-qt-designer/apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos).

**Qué hay que hacer.**

1. Mueve el archivo vacío `selector_nota.py` a la carpeta del proyecto:

   ```powershell
   Move-Item pasos\selector_nota.py .
   ```

2. Copia en él el contenido de `pasos\paso2\selector_nota.py`, y `pasos\paso2\test_modelo.py` en `test_modelo.py`.
3. Ejecuta la prueba del componente:

   ```powershell
   python selector_nota.py
   ```

<details>
<summary><code>pasos\paso2\selector_nota.py</code></summary>

```python
"""Componente reutilizable SelectorNota: cinco estrellas para elegir una nota de 1 a 5."""
from PySide6.QtCore import Property
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QToolButton


class SelectorNota(QFrame):
    """Cinco estrellas que muestran una nota de 1 a 5.

    Propiedad:
        nota (int): la nota, de 1 a 5. 0 si aún no se ha elegido ninguna.

    Ejemplo:
        selector = SelectorNota()
        selector.nota = 4
    """

    LLENA = "★"
    VACIA = "☆"

    def __init__(self, parent=None):
        super().__init__(parent)
        self._nota = 0

        # ── Composición: cinco botones-estrella y la nota en número ──────
        disposicion = QHBoxLayout(self)
        disposicion.setContentsMargins(4, 2, 4, 2)
        disposicion.setSpacing(0)
        self._estrellas = []
        for valor in range(1, 6):
            estrella = QToolButton()
            estrella.setAutoRaise(True)                # sin borde de botón
            estrella.setStyleSheet("font-size: 20px;")
            disposicion.addWidget(estrella)
            self._estrellas.append(estrella)
        self._numero = QLabel()
        self._numero.setMinimumWidth(24)
        disposicion.addSpacing(8)
        disposicion.addWidget(self._numero)
        disposicion.addStretch()

        self._dibujar()

    # ── La propiedad «nota» ──────────────────────────────────────────────
    def _get_nota(self):
        return self._nota

    def _set_nota(self, valor):
        valor = max(0, min(5, valor))      # siempre entre 0 y 5
        self._nota = valor
        self._dibujar()

    nota = Property(int, _get_nota, _set_nota)

    # ── Dibujar: estrellas llenas hasta la nota y el número ──────────────
    def _dibujar(self):
        for valor, estrella in enumerate(self._estrellas, start=1):
            estrella.setText(self.LLENA if valor <= self._nota else self.VACIA)
        self._numero.setText(str(self._nota) if self._nota else "–")


if __name__ == "__main__":
    # Prueba del componente solo, sin la ventana de valora-qt: python selector_nota.py
    import sys

    from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

    app = QApplication(sys.argv)
    ventana = QWidget()
    ventana.setWindowTitle("Prueba de SelectorNota")
    capa = QVBoxLayout(ventana)
    for nota in (0, 3, 5, 9):
        selector = SelectorNota()
        selector.nota = nota               # 9 se queda en 5
        capa.addWidget(selector)
    ventana.show()
    sys.exit(app.exec())
```

</details>

**Qué hace cada pieza**

| Pieza | Qué hace |
|---|---|
| `class SelectorNota(QFrame):` | Un control nuevo que hereda de `QFrame`: es un `QFrame`, con todo lo suyo, y se le añaden la nota y las estrellas |
| `LLENA = "★"` y `VACIA = "☆"` | Atributos de la clase: los dos caracteres, compartidos por todos los selectores |
| `QToolButton()` y `setAutoRaise(True)` | Cada estrella, un botón pequeño sin borde |
| `setStyleSheet("font-size: 20px;")` | Estrellas más grandes, con una hoja de estilo (QSS, *Qt Style Sheets*) |
| `self._estrellas` | La lista de las cinco estrellas, para redibujarlas |
| `disposicion.addStretch()` | Un espacio elástico al final: las estrellas se quedan a la izquierda aunque el selector se haga ancho |
| `_set_nota` | Limita la nota a 0–5 con `max(0, min(5, valor))`, la guarda y redibuja |
| `nota = Property(int, _get_nota, _set_nota)` | La nota, como propiedad de Qt de tipo `int`: se usa como un atributo y ejecuta el getter y el setter |
| `_dibujar` | Recorre las estrellas con `enumerate(…, start=1)`: llenas las que tienen un número menor o igual que la nota. Con nota 0, el número es «–» |

**Qué cambia y por qué**

| Archivo | Antes (paso 1) | Ahora (paso 2) | Por qué |
|---|---|---|---|
| `test_modelo.py` | Seis pruebas | Siete | El «Hazlo tú» del paso 1 |
| `selector_nota.py` | No existía | `SelectorNota`, que hereda de `QFrame`, con la nota y el dibujo, y su prueba en `__main__` | El componente de las estrellas, primero lo que se ve |

**Comprueba que…**

- `python selector_nota.py` abre «Prueba de SelectorNota» con cuatro filas de estrellas: ninguna llena y «–»; tres y «3»; cinco y «5»; y otra vez cinco y «5», porque `selector.nota = 9` se queda en 5.
- Un clic en una estrella no cambia nada: todavía no reaccionan. Y `Tab` va de **estrella en estrella** (cinco paradas por fila), porque cada `QToolButton` acepta el foco con `Tab` y el selector todavía no lo recibe; en el paso 3, `NoFocus` en las estrellas y `StrongFocus` en el selector hacen que `Tab` vaya de categoría en categoría.
- `python -m pytest -v` da `10 passed`.

**Hazlo tú.** Haz que, al dejar el ratón encima de cada estrella, salga cuánto vale: «1 de 5», «2 de 5»…

*Pista:* es una propiedad de cada estrella, la misma que el `toolTip` de Qt Designer. Va en el bucle que las crea, donde se conoce `valor`.

<details>
<summary>Solución</summary>

En el bucle de `__init__`, antes de `setStyleSheet`:

```python
            estrella.setToolTip(f"{valor} de 5")
```

La f-string escribe el número de cada vuelta del bucle. Así, quien usa el ratón sabe qué nota da cada estrella antes de hacer clic.

</details>

## Paso 3 · Ratón, teclado y foco

**Qué se consigue.** El `SelectorNota` ya **responde**: un clic en una estrella da esa nota; con el foco, las teclas `1` a `5` y las flechas la cambian; se ve un marco alrededor del selector que tiene el foco; avisa con la señal **`notaCambiada`**; y el lector de pantalla dice su nota. Con sus pruebas, con pytest-qt.

**Lo que hay que saber.**

- **La propiedad de Qt y la señal.** `notaCambiada = Signal(int)` se declara en la clase, y `notify=notaCambiada` se la añade a la propiedad: `nota = Property(int, _get_nota, _set_nota, notify=notaCambiada)`. El setter emite la señal **solo si la nota cambia**. [UD3, apartado 2](../../UD3-componentes-reutilizables/apuntes.md#2-propiedades-métodos-y-señales-propias) y [apartado 7](../../UD3-componentes-reutilizables/apuntes.md#7-un-componente-por-herencia-selectornota).
- **El ratón:** la señal `clicked` de cada estrella, conectada con una `lambda` a `_set_nota(valor)`; `valor=valor` hace que cada estrella recuerde su número. [UD2, apartado 4](../../UD2-pyside6-y-qt-designer/apuntes.md#4-señales-y-slots).
- **El teclado:** `keyPressEvent` es un **manejador de evento**, un método que Qt llama con cada tecla; las teclas que el selector no usa se pasan a `super().keyPressEvent(evento)`, para que sigan su camino hasta la ventana: así, en el paso 4, `Intro` en las estrellas guarda. [UD3, apartado 8](../../UD3-componentes-reutilizables/apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio).
- **El foco:** `StrongFocus` en el selector y `NoFocus` en cada estrella, para que `Tab` vaya de categoría en categoría; `focusInEvent` y `focusOutEvent` ponen y quitan el marco, y así se ve dónde está el teclado.
- **Accesibilidad:** la descripción accesible, «4 de 5» o «Sin nota», la pone el componente; el nombre («Nota de docente»), quien lo usa, porque solo la ventana sabe qué se valora. [UD2, apartado 14](../../UD2-pyside6-y-qt-designer/apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).
- **Las pruebas** con `qtbot`: `mouseClick`, `keyClick` y `waitSignal`, como en el `Buscador`. [UD3, apartado 3](../../UD3-componentes-reutilizables/apuntes.md#3-pruebas-unitarias).

**Qué hay que hacer.**

1. Copia `pasos\paso3\selector_nota.py` en `selector_nota.py`.
2. Mueve `test_selector_nota.py` a la carpeta del proyecto y cópiale el contenido de `pasos\paso3\test_selector_nota.py`:

   ```powershell
   Move-Item pasos\test_selector_nota.py .
   ```

3. Pasa las pruebas y ejecuta la prueba del componente:

   ```powershell
   python -m pytest -v
   python selector_nota.py
   ```

<details>
<summary><code>pasos\paso3\selector_nota.py</code>: lo que cambia</summary>

```python
"""Componente reutilizable SelectorNota: cinco estrellas para elegir una nota de 1 a 5."""
from PySide6.QtCore import Property, Qt, Signal
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QToolButton


class SelectorNota(QFrame):
    """Cinco estrellas para elegir una nota de 1 a 5, con el ratón o con el teclado.

    Propiedad:
        nota (int): la nota elegida, de 1 a 5. 0 si aún no se ha elegido ninguna.
    Señal:
        notaCambiada(int): se emite cada vez que cambia la nota.
    Método:
        limpiar(): vuelve a «sin nota» (0).
    Teclado (con el foco en el componente):
        teclas 1 a 5 → esa nota; flecha derecha → una más; flecha izquierda → una menos.

    Ejemplo:
        selector = SelectorNota()
        selector.notaCambiada.connect(lambda n: print("Nota:", n))
    """

    # La señal propia se declara en la CLASE, no dentro de __init__
    notaCambiada = Signal(int)
    # …
    def __init__(self, parent=None):
        # …
        # ── El foco: el componente entero recibe el teclado ──────────────
        # StrongFocus: se llega con Tab y con un clic
        self.setFocusPolicy(Qt.StrongFocus)
            # …
            estrella.setAutoRaise(True)                # sin borde de botón
            estrella.setFocusPolicy(Qt.NoFocus)        # el foco lo tiene el componente, no cada estrella
            estrella.setToolTip(f"{valor} de 5")
            estrella.setStyleSheet("font-size: 20px;")
            # valor=valor: cada estrella recuerda su propio número
            estrella.clicked.connect(lambda _=False, valor=valor: self._set_nota(valor))
            disposicion.addWidget(estrella)
    # …
    def _set_nota(self, valor):
        valor = max(0, min(5, valor))      # siempre entre 0 y 5
        if valor == self._nota:
            return                          # sin cambios: no se avisa
        self._nota = valor
        self._dibujar()
        self.notaCambiada.emit(valor)

    nota = Property(int, _get_nota, _set_nota, notify=notaCambiada)

    def limpiar(self):
        self._set_nota(0)
    # …
    def _dibujar(self):
        # …
        self._numero.setText(str(self._nota) if self._nota else "–")
        # Lo que lee el lector de pantalla, además del nombre accesible
        self.setAccessibleDescription(f"{self._nota} de 5" if self._nota else "Sin nota")

    # ── El teclado ───────────────────────────────────────────────────────
    def keyPressEvent(self, evento):
        tecla = evento.key()
        if Qt.Key_1 <= tecla <= Qt.Key_5:
            self._set_nota(tecla - Qt.Key_0)
        elif tecla == Qt.Key_Right:
            self._set_nota(max(1, self._nota + 1))
        elif tecla == Qt.Key_Left:
            self._set_nota(max(1, self._nota - 1))
        else:
            super().keyPressEvent(evento)   # las demás teclas (Intro…), a la ventana

    # Un marco alrededor cuando tiene el foco, para que se vea dónde está el teclado
    def focusInEvent(self, evento):
        self.setFrameShape(QFrame.StyledPanel)
        super().focusInEvent(evento)

    def focusOutEvent(self, evento):
        self.setFrameShape(QFrame.NoFrame)
        super().focusOutEvent(evento)
    # …
    capa = QVBoxLayout(ventana)
    ultima = QLabel("Aún no ha cambiado ninguna nota")
    for nombre in ("Docente", "Materiales", "Clases"):
        selector = SelectorNota()
        selector.setAccessibleName(f"Nota de {nombre.lower()}")
        # La señal llega con la nota nueva; nombre=nombre: cada selector recuerda el suyo
        selector.notaCambiada.connect(lambda nota, nombre=nombre: ultima.setText(f"{nombre}: {nota}"))
        capa.addWidget(selector)
    capa.addWidget(ultima)
    ventana.show()
    # …
```

</details>

<details>
<summary><code>pasos\paso3\test_selector_nota.py</code></summary>

```python
"""Pruebas del componente SelectorNota con pytest-qt.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QToolButton

from selector_nota import SelectorNota


def test_empieza_sin_nota(qtbot):
    selector = SelectorNota()
    qtbot.addWidget(selector)
    assert selector.nota == 0


def test_clic_en_la_cuarta_estrella(qtbot):
    selector = SelectorNota()
    qtbot.addWidget(selector)
    estrellas = selector.findChildren(QToolButton)
    assert len(estrellas) == 5
    with qtbot.waitSignal(selector.notaCambiada, timeout=1000) as espera:
        qtbot.mouseClick(estrellas[3], Qt.LeftButton)   # la cuarta (se cuenta desde 0)
    assert espera.args == [4]
    assert selector.nota == 4


def test_teclado(qtbot):
    selector = SelectorNota()
    qtbot.addWidget(selector)
    qtbot.keyClick(selector, Qt.Key_3)
    assert selector.nota == 3
    qtbot.keyClick(selector, Qt.Key_Right)
    assert selector.nota == 4
    qtbot.keyClick(selector, Qt.Key_Left)
    qtbot.keyClick(selector, Qt.Key_Left)
    assert selector.nota == 2


def test_limpiar(qtbot):
    selector = SelectorNota()
    qtbot.addWidget(selector)
    selector.nota = 5
    selector.limpiar()
    assert selector.nota == 0


def test_lo_que_lee_el_lector_de_pantalla(qtbot):
    selector = SelectorNota()
    qtbot.addWidget(selector)
    assert selector.accessibleDescription() == "Sin nota"
    selector.nota = 3
    assert selector.accessibleDescription() == "3 de 5"
```

</details>

**Qué hace cada pieza nueva**

| Pieza | Qué hace |
|---|---|
| `notaCambiada = Signal(int)` | La señal propia, en la clase. Lleva la nota nueva |
| `self.setFocusPolicy(Qt.StrongFocus)` | El selector entero recibe el foco, con `Tab` y con un clic |
| `estrella.setFocusPolicy(Qt.NoFocus)` | Las estrellas no reciben el foco: lo tiene el selector |
| `estrella.clicked.connect(lambda _=False, valor=valor: self._set_nota(valor))` | El clic en una estrella da su nota. `_=False` recoge el valor que envía `clicked`, que no se usa |
| `if valor == self._nota: return` | Si la nota no cambia, no se redibuja ni se avisa |
| `self.notaCambiada.emit(valor)` | Avisa de la nota nueva a todo lo que esté conectado |
| `nota = Property(int, _get_nota, _set_nota, notify=notaCambiada)` | La propiedad, ahora con la señal que avisa de cada cambio |
| `limpiar()` | El método público para volver a «sin nota» |
| `setAccessibleDescription(…)` | Lo que lee el lector de pantalla, además del nombre: «3 de 5» o «Sin nota» |
| `keyPressEvent` | `1` a `5`: esa nota (`tecla - Qt.Key_0` da el número); flecha derecha y flecha izquierda: una más o una menos, sin bajar de 1 ni pasar de 5; el resto, a `super()` |
| `focusInEvent` y `focusOutEvent` | El marco (`StyledPanel`) al recibir el foco, y sin marco (`NoFrame`) al perderlo. Los dos terminan llamando a `super()` |

**Qué comprueba cada prueba**

| Prueba | Qué comprueba |
|---|---|
| `test_empieza_sin_nota` | El valor por defecto: 0 |
| `test_clic_en_la_cuarta_estrella` | Hay cinco estrellas, y un clic en la cuarta emite `notaCambiada` con 4 |
| `test_teclado` | `3`, la flecha derecha y la izquierda dan la nota esperada |
| `test_limpiar` | `limpiar()` deja la nota en 0 |
| `test_lo_que_lee_el_lector_de_pantalla` | La descripción accesible, sin nota y con nota |

**Qué cambia y por qué**

| Archivo | Antes (paso 2) | Ahora (paso 3) | Por qué |
|---|---|---|---|
| `selector_nota.py` | — | El `toolTip` de cada estrella | El «Hazlo tú» del paso 2 |
| `selector_nota.py` | `nota = Property(int, …)` | `notaCambiada` y `nota = Property(…, notify=notaCambiada)`; el setter avisa | La ventana necesita enterarse de cada cambio |
| `selector_nota.py` | — | `clicked` de cada estrella, `keyPressEvent`, `limpiar()` | El ratón, el teclado y un método para vaciarlo |
| `selector_nota.py` | — | `StrongFocus`, `NoFocus`, `focusInEvent` y `focusOutEvent` | `Tab` de categoría en categoría y el foco a la vista |
| `selector_nota.py` | — | `setAccessibleDescription` en `_dibujar` | El lector de pantalla dice la nota |
| `selector_nota.py` | Cuatro selectores en `__main__` | Tres, con su nombre accesible, y una etiqueta con el último cambio | Ver la señal en marcha |
| `test_selector_nota.py` | No existía | Cinco pruebas | El componente, comprobado de forma automática |

**Comprueba que…**

- `python -m pytest -v` da `15 passed`.
- En `python selector_nota.py`, un clic en la cuarta estrella de la primera fila deja cuatro llenas y la etiqueta de abajo dice «Docente: 4».
- `Tab` va de una fila a otra, y la que tiene el foco lleva un marco. En ella, `2` da dos estrellas, la flecha derecha una más, y la izquierda no baja de 1.
- En Accessibility Insights (Live Inspect), la primera fila se llama «Nota de docente».

**Hazlo tú.** Escribe una sexta prueba, `test_en_el_limite_no_pasa_de_5_ni_avisa`: con la nota en 5, la flecha derecha la deja en 5 y **no** emite `notaCambiada`. Tiene que salir `16 passed`.

*Pista:* `qtbot.assertNotEmitted(señal)` se usa como `waitSignal`, con `with`, y falla si la señal llega dentro del bloque.

<details>
<summary>Solución</summary>

Al final de `test_selector_nota.py`:

```python
def test_en_el_limite_no_pasa_de_5_ni_avisa(qtbot):
    # Valor límite: con 5 estrellas, la flecha derecha no cambia nada y no avisa
    selector = SelectorNota()
    qtbot.addWidget(selector)
    selector.nota = 5
    with qtbot.assertNotEmitted(selector.notaCambiada):
        qtbot.keyClick(selector, Qt.Key_Right)
    assert selector.nota == 5
```

Comprueba dos cosas del límite: que la nota no pasa de 5 (`_set_nota` la limita) y que no hay aviso (el setter sale antes de emitir si no cambia).

</details>

## Paso 4 · La ventana en Qt Designer

**Qué se consigue.** La ventana de `valora-qt`, dibujada en Qt Designer, con los tres `SelectorNota` colocados con *Promote to*: se valora, se guarda y el resumen se actualiza (R1 a R4, R7 y R8). Los pesos llegan en el paso 5.

**Lo que hay que saber.**

- **Qt Designer**, sus zonas, los layouts, los *buddies*, el orden de tabulación y las acciones, como en el `bugtracker`: [UD2, apartado 18](../../UD2-pyside6-y-qt-designer/apuntes.md#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones). El ciclo: guardar, regenerar con `pyside6-uic` y ejecutar. [UD2, apartado 2](../../UD2-pyside6-y-qt-designer/apuntes.md#2-del-diseño-al-código).
- **Promote to.** Se pone un **Widget** donde va cada selector y se promociona a `SelectorNota`, con *Header file* `selector_nota.h`: el código generado hace `from selector_nota import SelectorNota` y `SelectorNota(self.grpNueva)`. En Designer se ve un rectángulo vacío. [Usar un componente propio desde Qt Designer](../../UD2-pyside6-y-qt-designer/apuntes-ampliacion.md#2-usar-un-componente-propio-desde-qt-designer).
- **El *buddy* de un componente propio.** Designer solo deja unir una etiqueta a un control que recibe el foco: por eso cada Widget lleva `focusPolicy` `StrongFocus`. El nombre accesible («Nota de docente») se pone en Designer, porque es de esta ventana y no del componente.
- **La ventana usa el componente por su API** (*Application Programming Interface*, interfaz de programación): se conecta a `notaCambiada`, lee `nota` y llama a `limpiar()`. No sabe que dentro hay botones. [UD3, apartado 5](../../UD3-componentes-reutilizables/apuntes.md#5-usar-el-componente-en-una-aplicación).
- **`autoDefault` e `Intro`.** En una ventana principal, `Intro` no pulsa ningún botón por defecto. `autoDefault` hace que lo pulse el botón que tiene el foco; y con el foco en las estrellas, el selector pasa `Intro` a `super()` y llega al `keyPressEvent` de la ventana, que guarda.

**Qué hay que hacer.** En la terminal, con el entorno activado, abre Qt Designer:

```powershell
Start-Process .venv\Scripts\pyside6-designer.exe -WindowStyle Hidden
```

Si Windows lo bloquea («Una directiva de Control de aplicaciones bloqueó este archivo»), ábrelo y genera el código como en el [paso 1 del `bugtracker`](../2-bugtracker/guia.md#paso-1--la-ventana-en-qt-designer).

1. **New Form** → **Main Window** → **Create**.
2. **El grupo «Nueva valoración».** Arrastra un **Group Box** (*Containers*) a la parte de arriba. Dentro, tres **Label** uno debajo de otro y, a la derecha de cada uno, un **Widget** (*Containers*). Selecciona los seis → clic derecho → *Lay out* → **Lay Out in a Form Layout**. Debajo, dentro del grupo, un **Horizontal Spacer** (*Spacers*) y, a su derecha, un **Push Button**; selecciona los dos → **Lay Out Horizontally**. Clic en una zona vacía del grupo → **Lay Out Vertically**.
3. **El grupo «Resumen».** Otro **Group Box** debajo. Dentro, cinco **Label**, una debajo de otra. Clic en una zona vacía del grupo → **Lay Out in a Grid**: quedan en una columna, y en el paso 5 se añade otra para el botón de los pesos.
4. Clic en una zona vacía de la ventana, fuera de los grupos → **Lay Out Vertically**.
5. **Nombres y propiedades** (los layouts pueden quedarse con el nombre que les pone Designer):

   | Control | `objectName` | Otras propiedades |
   |---|---|---|
   | La ventana | `VentanaPrincipal` | `windowTitle`: `valora-qt`; `geometry`: ancho 480 y alto 460 |
   | Group Box de arriba | `grpNueva` | `title`: `Nueva valoración` |
   | Label 1, 2 y 3 | `lblDocente`, `lblMateriales` y `lblClases` | `text`: `&Docente:`, `&Materiales:` y `&Clases:` |
   | Widget 1, 2 y 3 | `selDocente`, `selMateriales` y `selClases` | `focusPolicy`: `StrongFocus`; `accessibleName`: `Nota de docente`, `Nota de materiales` y `Nota de clases` |
   | Push Button | `btnGuardar` | `text`: `&Guardar valoración`; `enabled`: sin marcar; `autoDefault`: marcado; `toolTip`: `Guarda la valoración (Ctrl+S). Se activa cuando las tres categorías tienen nota` |
   | Group Box de abajo | `grpResumen` | `title`: `Resumen` |
   | Label 1 del resumen | `lblTotal` | `text`: `Aún no hay valoraciones` |
   | Label 2, 3 y 4 del resumen | `lblMediaDocente`, `lblMediaMateriales` y `lblMediaClases` | `text`: `Docente: –`, `Materiales: –` y `Clases: –` |
   | Label 5 del resumen | `lblGlobal` | `text`: `Nota global: –`; `styleSheet`: `font-weight: bold;` |

   La raya es `–` (la raya corta, la que escribe el modelo cuando no hay valoraciones): cópiala de esta tabla.

6. **Promote to.** Clic derecho en `selDocente` → **Promote to…** → *Base class name*: `QWidget`; *Promoted class name*: `SelectorNota`; *Header file*: `selector_nota.h` → **Add** → **Promote**. Después, clic derecho en `selMateriales` → *Promote to* → **SelectorNota** (ya sale en la lista), y lo mismo con `selClases`.
7. **Buddies y tabulación.** En *Edit* → **Edit Buddies**, une cada etiqueta con su selector. En *Edit* → **Edit Tab Order**, haz clic en `selDocente`, `selMateriales`, `selClases` y `btnGuardar`, en ese orden. Vuelve a *Edit Widgets*.
8. **El menú.** Doble clic en *Type Here* → `&Valoración` → Intro. En el menú, escribe `Guardar valoración` e Intro; después, **Add Separator**; después, `Salir` e Intro. En el **Action Editor**, cambia cada acción:

   | Acción | *Object name* | *Shortcut* | Otras propiedades |
   |---|---|---|---|
   | Guardar valoración | `actionGuardar` | `Ctrl+S` | `enabled`: sin marcar, como el botón |
   | Salir | `actionSalir` | `Ctrl+Q` | — |

   En el *Object Inspector*, cambia el `objectName` del menú (`menuValoraci_n`) por `menuValora`.

9. Guarda con *File* → **Save As…** → `ventana.ui`, en la carpeta del proyecto, y genera el código:

   ```powershell
   pyside6-uic ventana.ui -o ui_ventana.py
   ```

10. Mueve los tres archivos vacíos del paso, cópiales el contenido de `pasos\paso4\` y copia también `pasos\paso4\test_selector_nota.py` en `test_selector_nota.py`:

    ```powershell
    Move-Item pasos\ventana.py .
    Move-Item pasos\main.py .
    Move-Item pasos\test_ventana.py .
    ```

11. Ejecuta la aplicación y las pruebas:

    ```powershell
    python main.py
    python -m pytest -v
    ```

<details>
<summary><code>pasos\paso4\ventana.py</code></summary>

```python
"""La ventana principal de valora-qt.

Regla de separación: aquí no hay SQL (está en almacen.py) ni cálculos (están en
modelo.py). La ventana recoge lo que se pulsa, pide el resumen y lo dibuja.
"""
import sqlite3

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QMessageBox

import almacen
from modelo import CATEGORIAS, NOMBRES, Valora, resumir
from ui_ventana import Ui_VentanaPrincipal


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)

        # ── Los controles de cada categoría, por su nombre interno ───────
        self.selectores = {
            "docente": self.ui.selDocente,
            "materiales": self.ui.selMateriales,
            "clases": self.ui.selClases,
        }
        self.etiquetas_media = {
            "docente": self.ui.lblMediaDocente,
            "materiales": self.ui.lblMediaMateriales,
            "clases": self.ui.lblMediaClases,
        }

        # ── Conexiones: qué pasa al pulsar cada cosa ─────────────────────
        for selector in self.selectores.values():
            selector.notaCambiada.connect(self.actualizar_guardar)
        self.ui.btnGuardar.clicked.connect(self.guardar)
        self.ui.actionGuardar.triggered.connect(self.guardar)
        self.ui.actionSalir.triggered.connect(self.close)

        # ── Al abrir: los pesos guardados y el resumen de lo guardado ────
        self.pesos = self.leer(almacen.leer_pesos)
        self.actualizar_resumen()
        self.ui.selDocente.setFocus()

    # ── El formulario ────────────────────────────────────────────────────
    def actualizar_guardar(self):
        """«Guardar» solo se activa cuando las tres categorías tienen nota."""
        completo = all(s.nota > 0 for s in self.selectores.values())
        self.ui.btnGuardar.setEnabled(completo)
        self.ui.actionGuardar.setEnabled(completo)

    def guardar(self):
        if not self.ui.btnGuardar.isEnabled():
            return
        valora = Valora(*(self.selectores[c].nota for c in CATEGORIAS))
        try:
            almacen.guardar_valora(valora)
        except sqlite3.Error as e:
            QMessageBox.critical(self, "Error", f"No se ha podido guardar la valoración:\n{e}")
            return
        # Formulario vacío para la siguiente persona, y el foco en la primera categoría
        for selector in self.selectores.values():
            selector.limpiar()
        self.ui.selDocente.setFocus()
        self.ui.statusbar.showMessage("Valoración guardada", 3000)
        self.actualizar_resumen()

    # Intro en las estrellas guarda, como al enviar un formulario. (Con el foco en
    # un botón, Intro lo pulsa él mismo: autoDefault, en ventana.ui)
    def keyPressEvent(self, evento):
        if evento.key() in (Qt.Key_Return, Qt.Key_Enter):
            self.guardar()          # si falta alguna nota, guardar() no hace nada
        else:
            super().keyPressEvent(evento)

    # ── El resumen: lo calcula el modelo; aquí solo se dibuja ────────────
    def actualizar_resumen(self):
        resumen = resumir(self.leer(almacen.leer_valoras), self.pesos)
        self.ui.lblTotal.setText(resumen.total)
        for categoria, etiqueta in self.etiquetas_media.items():
            etiqueta.setText(f"{NOMBRES[categoria]}: {resumen.medias[categoria]}")
        self.ui.lblGlobal.setText(f"Nota global: {resumen.nota_global}")

    # ── Leer del almacén avisando si falla ───────────────────────────────
    def leer(self, funcion):
        try:
            return funcion()
        except sqlite3.Error as e:
            QMessageBox.critical(self, "Error", f"No se ha podido leer la base de datos:\n{e}")
            raise SystemExit(1)
```

</details>

<details>
<summary><code>pasos\paso4\main.py</code></summary>

```python
"""valora-qt: valoraciones anónimas de docente, materiales y clases, con nota global ponderada.

Se ejecuta desde la carpeta del proyecto, con el entorno virtual activado:
    python main.py
"""
import sys

from PySide6.QtWidgets import QApplication

import almacen
from ventana import VentanaPrincipal


def main():
    almacen.crear_bd()                 # crea las tablas la primera vez
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary><code>pasos\paso4\test_ventana.py</code></summary>

```python
"""Pruebas de la ventana con pytest-qt: el formulario completo, con el teclado.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
import pytest
from PySide6.QtCore import Qt

import almacen
from ventana import VentanaPrincipal


@pytest.fixture
def ventana(qtbot, tmp_path, monkeypatch):
    # Una base de datos nueva en una carpeta temporal: valora.db no se toca
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    almacen.crear_bd()
    v = VentanaPrincipal()
    qtbot.addWidget(v)
    return v


def test_intro_sin_las_tres_notas_no_guarda(ventana, qtbot):
    qtbot.keyClick(ventana.ui.selDocente, Qt.Key_4)
    qtbot.keyClick(ventana.ui.selDocente, Qt.Key_Return)
    assert almacen.leer_valoras() == []


def test_intro_con_las_tres_notas_guarda(ventana, qtbot):
    qtbot.keyClick(ventana.ui.selDocente, Qt.Key_4)
    qtbot.keyClick(ventana.ui.selMateriales, Qt.Key_3)
    qtbot.keyClick(ventana.ui.selClases, Qt.Key_5)
    qtbot.keyClick(ventana.ui.selClases, Qt.Key_Return)
    assert len(almacen.leer_valoras()) == 1
    assert ventana.ui.lblTotal.text() == "1 valoración"
    assert ventana.ui.selDocente.nota == 0          # el formulario se vacía


def test_intro_en_el_boton_guardar(ventana, qtbot):
    for selector in (ventana.ui.selDocente, ventana.ui.selMateriales, ventana.ui.selClases):
        selector.nota = 5
    qtbot.keyClick(ventana.ui.btnGuardar, Qt.Key_Return)
    assert len(almacen.leer_valoras()) == 1
```

</details>

**Qué hace cada pieza de `ventana.py`**

| Pieza | Qué hace |
|---|---|
| `self.ui.setupUi(self)` | Crea los controles del diseño, también los tres `SelectorNota` |
| `self.selectores` y `self.etiquetas_media` | Diccionarios de categoría a control: un bucle recorre las tres categorías sin repetir código |
| `selector.notaCambiada.connect(self.actualizar_guardar)` | Cada cambio de nota, venga de donde venga, comprueba si ya se puede guardar |
| `actualizar_guardar` | Activa el botón y la acción solo si las tres notas son mayores que 0 |
| `guardar` | Crea la `Valora`, la guarda con el almacén, vacía los selectores con `limpiar()`, lleva el foco a docente, dice «Valoración guardada» y actualiza el resumen |
| `keyPressEvent` | Un `Intro` que llega a la ventana (desde las estrellas) guarda; si falta una nota, `guardar` no hace nada |
| `actualizar_resumen` | Pide las valoraciones, el modelo calcula el resumen, y la ventana pone cada texto en su etiqueta, con el nombre de la categoría delante (`NOMBRES`, del modelo) |
| `leer` | Lee del almacén; si falla, avisa con un `QMessageBox` y cierra, porque sin datos la ventana no tiene sentido |

**Qué cambia y por qué**

| Archivo | Antes (paso 3) | Ahora (paso 4) | Por qué |
|---|---|---|---|
| `test_selector_nota.py` | Cinco pruebas | Seis | El «Hazlo tú» del paso 3 |
| `ventana.ui` y `ui_ventana.py` | No existían | La ventana, con los tres selectores promocionados | El diseño, en Designer |
| `ventana.py` | No existía | `VentanaPrincipal`: las conexiones, guardar y el resumen | Une el componente, el modelo y el almacén, sin SQL ni cálculos |
| `main.py` | No existía | Crea las tablas, la aplicación y la ventana | El punto de entrada |
| `test_ventana.py` | No existía | Tres pruebas de la ventana, con el teclado | El formulario completo, comprobado |

**Comprueba que…**

- En el *Object Inspector*, `selDocente`, `selMateriales` y `selClases` son de clase `SelectorNota`, y en `ui_ventana.py` están `from selector_nota import SelectorNota` y `self.selDocente = SelectorNota(self.grpNueva)`.
- `python main.py` abre «valora-qt», con las estrellas vacías, «Guardar valoración» en gris y «Aún no hay valoraciones». Aparece `valora.db` en la carpeta.
- Docente 4, materiales 3 y clases 5, y «Guardar valoración»: abajo, «Valoración guardada»; las estrellas se vacían; el resumen dice «1 valoración», «Docente: 4.0», «Materiales: 3.0», «Clases: 5.0» y «Nota global: 4.0». Otra con 2, 3 y 3: «2 valoraciones» y «Nota global: 3.3».
- Sin el ratón: `Tab` pasa por las tres categorías y el botón, `Alt + M` lleva a materiales, e `Intro` con las tres notas guarda. `Ctrl + Q` cierra.
- `python -m pytest -v` da `19 passed`.

**Hazlo tú.** Pon, **desde Qt Designer**, la ayuda «La media de las tres categorías, cada una con su peso» a la nota global (`lblGlobal`), regenera y busca en `ui_ventana.py` cómo se aplica.

*Pista:* es la misma propiedad que se puso a `btnGuardar`. ¿En qué método de `ui_ventana.py` aparecen los textos?

<details>
<summary>Solución</summary>

Con `lblGlobal` seleccionada, la propiedad `toolTip`. Guarda y regenera: en `retranslateUi` aparece `self.lblGlobal.setToolTip(…)`. Los textos van en `retranslateUi`, aparte, para poder traducirlos.

</details>

## Paso 5 · El diálogo de pesos

**Qué se consigue.** El botón «Pesos…» y su acción (`Ctrl + P`), que abren un **diálogo** con los tres pesos: si no suman 100, «Aceptar» está desactivado y un aviso dice cuánto falta o sobra; al aceptar, los pesos se guardan y la nota global se recalcula (R5 y R6).

**Lo que hay que saber.**

- **El diálogo** es un `QDialog` modal: `exec()` lo abre, espera y devuelve si se aceptó. Esta vez está hecho **en código**: es pequeño, y sus tres campos se crean con un bucle, uno por categoría. [UD2, apartado 6](../../UD2-pyside6-y-qt-designer/apuntes.md#6-diálogos-y-validación).
- **La validación está en el modelo.** Con cada cambio, el diálogo crea unos `Pesos` y pregunta al modelo: `validos` activa o desactiva «Aceptar», y `aviso` es el texto que se muestra. El diálogo no sabe que la regla es «suman 100»: si cambiara, solo cambiaría `modelo.py`. Por eso «Aceptar» desactivado, y no un mensaje al pulsarlo: el error no se puede cometer (prevención de errores).
- **`QSpinBox`** es un campo numérico: `setRange(0, 100)`, `setSingleStep(5)` (las flechas suben de 5 en 5) y `setSuffix(" %")`. `addRow(texto, campo)` crea la etiqueta, con su `&`, y la une al campo.
- **El aviso no mueve nada.** Con `fontMetrics().horizontalAdvance(…)` se reserva desde el principio el sitio del aviso más largo: el diálogo no cambia de tamaño al aparecer el texto. El rojo oscuro `#B00020` tiene buen contraste sobre el fondo claro.

**Qué hay que hacer.**

1. En Qt Designer, en `ventana.ui`:
   - Arrastra un **Push Button** al grupo «Resumen», a la derecha de `lblTotal`, en una columna nueva (una línea azul vertical marca el sitio).
   - En el **Action Editor**, con *New*, crea la acción y arrástrala al menú *Valoración*, entre «Guardar valoración» y el separador.
   - En *Edit Tab Order*, el orden es `selDocente`, `selMateriales`, `selClases`, `btnGuardar` y `btnPesos`.

   | Control | `objectName` | Otras propiedades |
   |---|---|---|
   | Push Button | `btnPesos` | `text`: `&Pesos…`; `autoDefault`: marcado; `toolTip`: `Cambia cuánto cuenta cada categoría en la nota global (Ctrl+P)` |
   | Acción | `actionPesos` | *Text*: `Pesos…`; *Shortcut*: `Ctrl+P` |

   Guarda y regenera (`pyside6-uic ventana.ui -o ui_ventana.py`).

2. Mueve los dos archivos vacíos del paso y cópiales el contenido de `pasos\paso5\`; copia también `pasos\paso5\ventana.py` en `ventana.py`:

   ```powershell
   Move-Item pasos\dialogo_pesos.py .
   Move-Item pasos\test_dialogo_pesos.py .
   ```

<details>
<summary><code>pasos\paso5\dialogo_pesos.py</code></summary>

```python
"""Diálogo modal «Pesos»: cuánto cuenta cada categoría en la nota global."""
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QFormLayout, QLabel, QSpinBox

from modelo import CATEGORIAS, NOMBRES, Pesos


class DialogoPesos(QDialog):
    """Pide los tres pesos, en %. «Aceptar» solo se activa si suman 100."""

    def __init__(self, pesos, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Pesos de la nota global")

        # ── Un campo por categoría, de 0 a 100 % ─────────────────────────
        formulario = QFormLayout(self)
        self._campos = {}
        for categoria in CATEGORIAS:
            campo = QSpinBox()
            campo.setRange(0, 100)
            campo.setSingleStep(5)
            campo.setSuffix(" %")
            campo.setValue(pesos.peso(categoria))
            campo.setAccessibleName(f"Peso de {NOMBRES[categoria].lower()}")
            campo.valueChanged.connect(self._comprobar)
            # addRow(texto, campo) crea la etiqueta y la une al campo (buddy): Alt+letra lleva al campo
            formulario.addRow(f"&{NOMBRES[categoria]}:", campo)
            self._campos[categoria] = campo

        # ── El aviso: cuánto falta o sobra para 100 % ────────────────────
        self._aviso = QLabel()
        self._aviso.setStyleSheet("color: #B00020;")   # rojo oscuro: buen contraste sobre fondo claro
        # Sitio reservado desde el principio para el aviso más largo (los tres pesos al 100 %),
        # para que el diálogo no cambie de tamaño al aparecer o cambiar el mensaje
        medidas = self._aviso.fontMetrics()
        self._aviso.setMinimumSize(medidas.horizontalAdvance(Pesos(100, 100, 100).aviso), medidas.height())
        formulario.addRow(self._aviso)

        # ── Aceptar y Cancelar ───────────────────────────────────────────
        self._botones = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        # Qt los escribe en inglés («OK», «Cancel») si no se le dice otra cosa
        self._botones.button(QDialogButtonBox.Ok).setText("Aceptar")
        self._botones.button(QDialogButtonBox.Cancel).setText("Cancelar")
        self._botones.accepted.connect(self.accept)
        self._botones.rejected.connect(self.reject)
        formulario.addRow(self._botones)

        self._comprobar()

    def pesos(self):
        """Los pesos que hay escritos ahora en el diálogo."""
        return Pesos(*(self._campos[c].value() for c in CATEGORIAS))

    def _comprobar(self):
        # El modelo dice si son válidos y qué falta; el diálogo solo lo muestra
        pesos = self.pesos()
        self._aviso.setText(pesos.aviso)
        self._botones.button(QDialogButtonBox.Ok).setEnabled(pesos.validos)
```

</details>

<details>
<summary><code>pasos\paso5\ventana.py</code>: lo que cambia</summary>

```python
# …
import almacen
from dialogo_pesos import DialogoPesos
from modelo import CATEGORIAS, NOMBRES, Valora, resumir
# …
class VentanaPrincipal(QMainWindow):
    def __init__(self):
        # …
        self.ui.actionGuardar.triggered.connect(self.guardar)
        self.ui.btnPesos.clicked.connect(self.cambiar_pesos)
        self.ui.actionPesos.triggered.connect(self.cambiar_pesos)
        self.ui.actionSalir.triggered.connect(self.close)
    # …
    # ── Los pesos ────────────────────────────────────────────────────────
    def cambiar_pesos(self):
        dialogo = DialogoPesos(self.pesos, self)
        if dialogo.exec() != DialogoPesos.Accepted:
            return                                  # Cancelar: no cambia nada
        nuevos = dialogo.pesos()
        try:
            almacen.guardar_pesos(nuevos)
        except sqlite3.Error as e:
            QMessageBox.critical(self, "Error", f"No se han podido guardar los pesos:\n{e}")
            return
        self.pesos = nuevos
        self.ui.statusbar.showMessage("Pesos guardados", 3000)
        self.actualizar_resumen()
        # …
```

</details>

<details>
<summary><code>pasos\paso5\test_dialogo_pesos.py</code></summary>

```python
"""Pruebas del diálogo de pesos con pytest-qt: «Aceptar», solo si los pesos suman 100.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
from PySide6.QtWidgets import QDialogButtonBox, QLabel, QSpinBox

from dialogo_pesos import DialogoPesos
from modelo import Pesos


def crear(qtbot, pesos):
    dialogo = DialogoPesos(pesos)
    qtbot.addWidget(dialogo)
    return dialogo


def aceptar(dialogo):
    """El botón «Aceptar» del diálogo."""
    return dialogo.findChild(QDialogButtonBox).button(QDialogButtonBox.Ok)


def textos(dialogo):
    """Los textos de todas las etiquetas del diálogo, también la del aviso."""
    return [etiqueta.text() for etiqueta in dialogo.findChildren(QLabel)]


def test_empieza_con_los_pesos_que_recibe(qtbot):
    dialogo = crear(qtbot, Pesos(50, 25, 25))
    assert dialogo.pesos() == Pesos(50, 25, 25)
    assert aceptar(dialogo).isEnabled()


def test_si_no_suman_100_no_se_puede_aceptar(qtbot):
    dialogo = crear(qtbot, Pesos())
    docente, materiales, clases = dialogo.findChildren(QSpinBox)
    clases.setValue(20)
    assert not aceptar(dialogo).isEnabled()
    assert "Faltan 10 puntos para llegar a 100 %" in textos(dialogo)


def test_al_volver_a_100_se_puede_aceptar(qtbot):
    dialogo = crear(qtbot, Pesos())
    docente, materiales, clases = dialogo.findChildren(QSpinBox)
    docente.setValue(50)
    assert "Sobran 10 puntos: la suma pasa de 100 %" in textos(dialogo)
    clases.setValue(20)
    assert aceptar(dialogo).isEnabled()
    assert dialogo.pesos() == Pesos(50, 30, 20)
```

</details>

**Qué hace cada pieza**

| Pieza | Qué hace |
|---|---|
| `DialogoPesos(pesos, parent)` | Recibe los pesos actuales, para empezar con ellos |
| `campo.valueChanged.connect(self._comprobar)` | Cada cambio de un peso vuelve a preguntar al modelo |
| `_comprobar` | Escribe el aviso del modelo y activa «Aceptar» solo si los pesos son válidos |
| `pesos()` | Los pesos escritos ahora: `Pesos(*(…))` reparte los tres valores como los tres datos de `Pesos` |
| `button(QDialogButtonBox.Ok).setText("Aceptar")` | Los botones, en español |
| `cambiar_pesos`, en `ventana.py` | Abre el diálogo con `self` como padre (modal sobre la ventana); si se acepta, guarda los pesos, dice «Pesos guardados» y redibuja el resumen; si se cancela, no hace nada |

**Qué cambia y por qué**

| Archivo | Antes (paso 4) | Ahora (paso 5) | Por qué |
|---|---|---|---|
| `ventana.ui` | — | El `toolTip` de `lblGlobal` | El «Hazlo tú» del paso 4 |
| `ventana.ui` | — | `btnPesos`, `actionPesos` y el orden de tabulación con el botón | La orden de los pesos, en el resumen y en el menú |
| `dialogo_pesos.py` | No existía | `DialogoPesos` | Pedir los pesos, con la regla del modelo |
| `ventana.py` | — | `from dialogo_pesos import DialogoPesos`, las dos conexiones y `cambiar_pesos` | Abrir el diálogo, guardar y recalcular |
| `test_dialogo_pesos.py` | No existía | Tres pruebas | «Aceptar» y el aviso, comprobados |

**Comprueba que…**

- «Pesos…» (o `Ctrl + P`, o `Alt + P`) abre «Pesos de la nota global» con 40 %, 30 % y 30 %. Con clases a 20 %, sale «Faltan 10 puntos para llegar a 100 %» y «Aceptar» se desactiva; el diálogo no cambia de tamaño.
- Con las dos valoraciones del paso 4 y los pesos 60, 20 y 20, «Aceptar»: «Pesos guardados» y la nota global pasa a 3.2. Al cerrar y abrir otra vez, sigue igual.
- «Cancelar» o `Esc` no cambian nada. Dentro del diálogo, `Tab` pasa de un peso a otro e `Intro` acepta.
- `python -m pytest -v` da `22 passed`.

**Hazlo tú.** Si se pulsa «Aceptar» sin cambiar nada, la barra dice «Pesos guardados», y no se ha cambiado nada. Haz que diga «Los pesos no han cambiado» y que no los guarde.

*Pista:* `Pesos` es una clase de datos: dos `Pesos` con los mismos números son iguales con `==`. Va en `cambiar_pesos`, después de leer los nuevos.

<details>
<summary>Solución</summary>

En `cambiar_pesos`, después de `nuevos = dialogo.pesos()`:

```python
        if nuevos == self.pesos:
            # Aceptar sin cambiar nada: no se guarda, y el mensaje no dice que se haya guardado
            self.ui.statusbar.showMessage("Los pesos no han cambiado", 3000)
            return
```

El `==` funciona porque `@dataclass` escribe el método que compara: dos `Pesos` son iguales si tienen los mismos tres números. Sin `@dataclass`, `==` diría si son **el mismo objeto**, y aquí no lo son.

</details>

---

# Parte 2 · Valorar con gestos

`valora-qt` ya funciona con el ratón y con el teclado. En esta parte se le añade una **interfaz natural**: las estrellas también se eligen con **gestos de la mano** ante la cámara del portátil (R9). Primero se mira qué reconoce el modelo, después se mete en un detector que avisa con una señal y, por último, la ventana lo usa, sin dejar de funcionar con el ratón y el teclado.

La carpeta del proyecto tiene que seguir en `C:\dam\di\valora-qt`: MediaPipe y OpenCV fallan en Windows con rutas largas o con ñ, tildes o espacios.

## Paso 6 · Ver qué reconoce el modelo

**Qué se consigue.** El modelo de gestos, `gesture_recognizer.task`, y un programa pequeño, `ver_modelo.py`, que abre la cámara y escribe sobre la imagen el gesto que ve el modelo y con cuánta confianza. Todavía no tiene nada que ver con la ventana de `valora-qt`.

**Lo que hay que saber.**

- **Aprendizaje automático.** Nadie ha escrito las reglas de «esto es un pulgar arriba»: el modelo se **entrenó** con miles de fotos de manos con su gesto, y aquí solo se **usa**. Recibe una imagen y devuelve qué gesto cree que es y con qué **confianza**, de 0 a 1. Funciona en el propio ordenador: la imagen no sale de él. [Introducción a la UD4](../../UD4-interfaces-naturales/apuntes.md#1-interfaces-naturales-tipos-ventajas-y-límites) y [UD4, apartado 2](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo).
- **El reconocedor de gestos de MediaPipe** reconoce siete: `Closed_Fist` (puño), `Open_Palm` (palma abierta), `Pointing_Up` (índice arriba), `Thumb_Down` (pulgar abajo), `Thumb_Up` (pulgar arriba), `Victory` (victoria) e `ILoveYou` («te quiero» en lengua de signos). Si ve una mano pero ningún gesto conocido, dice `None`. [UD4, apartado 4](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#4-los-gestos-de-la-mano).
- **La voz**, la otra gran interfaz natural, convierte lo que se dice en texto (dictado u órdenes), y la síntesis de voz hace lo contrario: es la base de los lectores de pantalla. `valora-qt` no la usa porque en un aula, con todo el grupo hablando a la vez, se equivoca. [UD4, apartado 3](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#3-la-voz).
- **El cuerpo y la realidad aumentada.** El modelo de postura de MediaPipe hace con el cuerpo lo que el de gestos con la mano: marca 33 puntos en lugar de 21. La **realidad aumentada** dibuja información sobre la imagen real de la cámara; `ver_modelo.py`, al escribir el gesto encima de la imagen, hace un caso sencillo de lo mismo. [UD4, apartado 5](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).
- **OpenCV** (`cv2`) abre la cámara (`VideoCapture(0)`), lee cada **fotograma** (`read()`), le da la vuelta como un espejo (`flip`), escribe encima (`putText`) y lo enseña en una ventana suya (`imshow`). Trabaja en BGR (azul, verde y rojo, en ese orden) y MediaPipe en RGB (rojo, verde y azul): por eso `cvtColor`.
- **El modo vídeo.** `recognize_for_video(imagen, instante)` necesita el instante de cada fotograma, en milisegundos y siempre creciente: así el modelo sigue la mano de una imagen a la siguiente.
- **Un bucle `while True`.** `ver_modelo.py` no usa Qt: lee, reconoce y enseña, una y otra vez, hasta `Esc`. Para mirar qué ve el modelo, basta; dentro de una aplicación de Qt, no, y se ve por qué en el paso 7.

**Qué hay que hacer.**

1. Descarga el modelo, unos 8 MB, en la carpeta del proyecto:

   ```powershell
   Invoke-WebRequest https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/latest/gesture_recognizer.task -OutFile gesture_recognizer.task
   ```

2. Mueve el archivo vacío `ver_modelo.py` a la carpeta del proyecto, cópiale el contenido de `pasos\paso6\ver_modelo.py` y copia también `pasos\paso6\ventana.py` en `ventana.py`:

   ```powershell
   Move-Item pasos\ver_modelo.py .
   ```

3. Ejecútalo y prueba con la mano a unos 50 cm de la cámara. Se cierra con `Esc`:

   ```powershell
   python ver_modelo.py
   ```

<details>
<summary><code>pasos\paso6\ver_modelo.py</code></summary>

```python
"""Qué reconoce el modelo de gestos de MediaPipe, en directo: el gesto y su confianza.

El modelo, gesture_recognizer.task, ya viene entrenado: aquí solo se usa. Recibe cada
imagen de la cámara y devuelve el gesto más probable de la mano y su confianza, de 0 a 1.
No usa Qt: un bucle lee la cámara, pregunta al modelo y escribe la respuesta en la imagen.

Se ejecuta desde la carpeta del proyecto:  python ver_modelo.py    (Esc para salir)
"""
import time
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision

MODELO = Path(__file__).with_name("gesture_recognizer.task")
BLANCO = (255, 255, 255)        # en OpenCV, los colores van en orden azul, verde y rojo
TECLA_ESC = 27


def crear_reconocedor():
    """El reconocedor de gestos, con el modelo ya entrenado, para las imágenes de un vídeo."""
    opciones = vision.GestureRecognizerOptions(
        # Python lee el archivo y se lo pasa a MediaPipe: en Windows, MediaPipe no abre rutas con ñ o tildes
        base_options=mp_python.BaseOptions(model_asset_buffer=MODELO.read_bytes()),
        running_mode=vision.RunningMode.VIDEO,
        num_hands=1,
    )
    return vision.GestureRecognizer.create_from_options(opciones)


def describir(resultado):
    """El gesto más probable y su confianza. Si no hay ninguna mano en la imagen, ("Sin mano", 0.0)."""
    if not resultado.gestures:
        return "Sin mano", 0.0
    mejor = resultado.gestures[0][0]        # de la primera mano, el gesto más probable
    return mejor.category_name, mejor.score


def main():
    reconocedor = crear_reconocedor()
    camara = cv2.VideoCapture(0)
    if not camara.isOpened():
        print("No se ha podido abrir la cámara.")
        return
    inicio = time.monotonic()
    # El bucle no termina hasta que se pulsa Esc: mientras, el programa no hace otra cosa
    while True:
        ok, imagen = camara.read()
        if not ok:
            break
        imagen = cv2.flip(imagen, 1)                              # como un espejo
        rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)             # MediaPipe trabaja en RGB
        instante = int((time.monotonic() - inicio) * 1000)        # milisegundos, siempre creciente
        resultado = reconocedor.recognize_for_video(
            mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), instante)
        gesto, confianza = describir(resultado)
        # OpenCV solo escribe letras sin tilde: por eso los gestos salen con su nombre en inglés
        cv2.putText(imagen, f"{gesto}  {confianza:.2f}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, BLANCO, 2)
        cv2.imshow("ver_modelo - Esc para salir", imagen)
        if cv2.waitKey(1) == TECLA_ESC:
            break
    camara.release()
    reconocedor.close()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
```

</details>

**Qué hace cada pieza**

| Pieza | Qué hace |
|---|---|
| `MODELO = Path(__file__).with_name("gesture_recognizer.task")` | El modelo, junto al programa, se ejecute desde donde se ejecute |
| `model_asset_buffer=MODELO.read_bytes()` | Python lee el archivo y se lo pasa a MediaPipe ya leído: MediaPipe, escrito en C++, no abre en Windows rutas con ñ o tildes |
| `running_mode=vision.RunningMode.VIDEO` y `num_hands=1` | Imágenes de un vídeo, y una sola mano |
| `describir(resultado)` | Del resultado, el gesto más probable de la primera mano y su confianza (`score`); sin mano, «Sin mano» |
| `time.monotonic()` | Un reloj que siempre avanza: de él sale el instante de cada fotograma |
| `cv2.waitKey(1) == TECLA_ESC` | Espera una tecla un milisegundo; si es `Esc` (27), sale del bucle |
| `release()`, `close()` y `destroyAllWindows()` | Al salir, se apagan la cámara y el modelo y se cierra la ventana |

**Qué cambia y por qué**

| Archivo | Antes (paso 5) | Ahora (paso 6) | Por qué |
|---|---|---|---|
| `ventana.py` | — | «Los pesos no han cambiado» al aceptar sin cambios | El «Hazlo tú» del paso 5 |
| `gesture_recognizer.task` | No existía | El modelo ya entrenado | Lo que reconoce los gestos |
| `ver_modelo.py` | No existía | La cámara, el modelo y el resultado escrito sobre la imagen | Ver qué hace el modelo antes de usarlo |

**Comprueba que…**

- `python ver_modelo.py` abre la imagen de la cámara, como un espejo, y arriba a la izquierda dice lo que ve: «Sin mano  0.00» sin la mano; «Thumb_Up  0.8…» con el pulgar arriba; `None` con la mano abierta de lado o a medio cerrar.
- Los siete gestos salen con su nombre. Con poca luz o la mano lejos, la confianza baja; al pasar de un gesto a otro, a veces sale un instante un gesto que nadie ha hecho: un **falso positivo**.
- `python -m pytest -v` sigue dando `22 passed`: `ver_modelo.py` no tiene pruebas, porque necesita la cámara.

**Hazlo tú.** Haz que el texto salga en **verde** si la confianza pasa de 0.6 y en **rojo** si no, para ver de un vistazo qué gestos se darían por buenos.

*Pista:* hacen falta dos colores en lugar de `BLANCO`, y elegir uno antes de `putText`. En OpenCV, los colores van en orden azul, verde y rojo: el rojo es `(0, 0, 255)`.

<details>
<summary>Solución</summary>

En lugar de la línea de `BLANCO`:

```python
VERDE = (0, 200, 0)             # en OpenCV, los colores van en orden azul, verde y rojo
ROJO = (0, 0, 255)
```

Y en el bucle, en lugar de la línea de `putText`:

```python
        # En verde, si la confianza pasa de 0.6; si no, en rojo
        color = VERDE if confianza > 0.6 else ROJO
        cv2.putText(imagen, f"{gesto}  {confianza:.2f}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
```

`VERDE if … else ROJO` es una expresión condicional: vale uno u otro según la condición. Ese 0.6 es el **umbral** que usa el detector del paso 7.

</details>

## Paso 7 · El detector de gestos

**Qué se consigue.** `gestos.py`, el **detector**: un objeto de Qt que lee la cámara sin parar la ventana, pasa cada fotograma al modelo y avisa con su señal **`gestoDetectado`** de cada gesto nuevo, solo si lo ve con confianza suficiente y en varios fotogramas seguidos. Con sus pruebas, sin cámara.

**Lo que hay que saber.**

- **Un `QTimer`, no un bucle.** Con `while True`, el bucle de eventos de Qt no puede atender la ventana. El detector usa un **`QTimer`** que llama a `_leer_fotograma` cada 66 ms (unos 15 fotogramas por segundo); entre una llamada y otra, Qt sigue con la ventana. [UD4, apartado 8](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#8-una-interfaz-natural-dentro-de-una-aplicación-de-qt).
- **Un `QObject` con señales.** `DetectorGestos` no tiene ventana, pero puede tener señales propias, como el `SelectorNota`: `gestoDetectado(str)` y `error(str)`. Su API: `iniciar()` (carga el modelo y abre la cámara; devuelve si ha podido) y `detener()`. No sabe nada de valoraciones.
- **Umbral y confirmación** contra los falsos positivos: un gesto solo cuenta con confianza de más de 0.6, si se ve en 5 fotogramas seguidos (un tercio de segundo), y se avisa solo cuando **cambia**: mantener el pulgar arriba dos segundos cuenta una vez. Para repetir un gesto, se baja la mano. [UD4, apartado 4](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#4-los-gestos-de-la-mano).
- **Probar sin cámara.** Las pruebas llaman a `_procesar` con gestos inventados, y a `_leer_fotograma` con una cámara y un modelo falsos, que devuelven lo que se les dice. Las pruebas de un componente pueden entrar en lo suyo interno (`_`); la aplicación que lo usa, no.

**Qué hay que hacer.**

1. Mueve los dos archivos vacíos del paso y cópiales el contenido de `pasos\paso7\`; copia también `pasos\paso7\ver_modelo.py` en `ver_modelo.py`:

   ```powershell
   Move-Item pasos\gestos.py .
   Move-Item pasos\test_gestos.py .
   ```

2. Prueba el detector solo y pasa las pruebas:

   ```powershell
   python gestos.py
   python -m pytest -v
   ```

<details>
<summary><code>pasos\paso7\gestos.py</code></summary>

```python
"""Detector de gestos de la mano con la cámara, para usarlo en una ventana de Qt.

Usa el reconocedor de gestos de MediaPipe (MediaPipe Tasks), que ya viene entrenado y
reconoce siete gestos: puño (Closed_Fist), palma abierta (Open_Palm), dedo índice hacia
arriba (Pointing_Up), pulgar abajo (Thumb_Down), pulgar arriba (Thumb_Up), victoria
(Victory) y «te quiero» en lengua de signos (ILoveYou).

Interfaz:
    DetectorGestos(parent=None)
    iniciar() / detener()          enciende y apaga la cámara
    gestoDetectado(str)            señal: el nombre del gesto, una vez por gesto nuevo
    error(str)                     señal: no se pudo abrir la cámara o cargar el modelo

Prueba del detector solo, sin la ventana de valora-qt:  python gestos.py (Ctrl + C para salir)
"""
import time
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision
from PySide6.QtCore import QObject, QTimer, Signal

MODELO = Path(__file__).with_name("gesture_recognizer.task")     # el modelo ya entrenado, junto a este archivo

NOMBRES = {"Closed_Fist": "puño", "Open_Palm": "palma abierta", "Pointing_Up": "índice arriba",
           "Thumb_Down": "pulgar abajo", "Thumb_Up": "pulgar arriba", "Victory": "victoria",
           "ILoveYou": "te quiero"}


class DetectorGestos(QObject):
    gestoDetectado = Signal(str)
    error = Signal(str)

    CONFIRMAR = 5          # fotogramas seguidos con el mismo gesto para darlo por bueno

    def __init__(self, parent=None, camara=0):
        super().__init__(parent)
        self._camara = camara
        self._captura = None
        self._reconocedor = None
        self._temporizador = QTimer(self)
        self._temporizador.timeout.connect(self._leer_fotograma)
        self._candidato, self._repeticiones, self._ultimo = None, 0, None

    def iniciar(self):
        try:
            opciones = vision.GestureRecognizerOptions(
                # El archivo del modelo lo abre Python, que entiende la ñ y las tildes, y se le pasa
                # a MediaPipe ya leído: MediaPipe (en C++) no abre en Windows rutas con esos caracteres
                base_options=mp_python.BaseOptions(model_asset_buffer=MODELO.read_bytes()),
                running_mode=vision.RunningMode.VIDEO,
                num_hands=1,
            )
            self._reconocedor = vision.GestureRecognizer.create_from_options(opciones)
        except Exception as e:
            self.error.emit(f"No se ha podido cargar el modelo de gestos: {e}")
            return False
        self._captura = cv2.VideoCapture(self._camara)
        if not self._captura.isOpened():
            self.error.emit("No se ha podido abrir la cámara.")
            self.detener()
            return False
        self._inicio = time.monotonic()
        self._temporizador.start(66)       # unos 15 fotogramas por segundo
        return True

    def detener(self):
        self._temporizador.stop()
        if self._captura is not None:
            self._captura.release()
            self._captura = None
        if self._reconocedor is not None:
            self._reconocedor.close()
            self._reconocedor = None
        self._candidato, self._repeticiones, self._ultimo = None, 0, None

    def _leer_fotograma(self):
        ok, imagen = self._captura.read()
        if not ok:
            return
        imagen = cv2.flip(imagen, 1)                              # como un espejo
        rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)             # MediaPipe trabaja en RGB
        instante = int((time.monotonic() - self._inicio) * 1000)  # milisegundos, siempre creciente
        resultado = self._reconocedor.recognize_for_video(
            mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), instante)
        gesto = None
        if resultado.gestures:
            mejor = resultado.gestures[0][0]                      # el gesto más probable de la mano
            if mejor.category_name != "None" and mejor.score > 0.6:
                gesto = mejor.category_name
        self._procesar(gesto)

    def _procesar(self, gesto):
        """Emite el gesto solo cuando se repite varios fotogramas y es distinto del anterior."""
        if gesto == self._candidato:
            self._repeticiones += 1
        else:
            self._candidato, self._repeticiones = gesto, 1
        if self._repeticiones == self.CONFIRMAR:
            if gesto is not None and gesto != self._ultimo:
                self.gestoDetectado.emit(gesto)
            self._ultimo = gesto


if __name__ == "__main__":
    # Prueba del detector solo, sin ventana: escribe en la terminal cada gesto nuevo
    import signal
    import sys
    from PySide6.QtCore import QCoreApplication

    signal.signal(signal.SIGINT, signal.SIG_DFL)     # Ctrl + C termina el programa
    app = QCoreApplication(sys.argv)
    detector = DetectorGestos()
    detector.gestoDetectado.connect(lambda g: print(f"Gesto: {NOMBRES.get(g, g)} ({g})"))
    detector.error.connect(print)
    if detector.iniciar():
        sys.exit(app.exec())
```

</details>

<details>
<summary><code>pasos\paso7\test_gestos.py</code></summary>

```python
"""Pruebas del detector de gestos, sin cámara ni modelo: se le dan resultados inventados.

El detector solo avisa de un gesto cuando el modelo lo ve con confianza suficiente,
en varios fotogramas seguidos, y es distinto del anterior. Eso es lo que se prueba.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
from types import SimpleNamespace

import numpy as np

from gestos import DetectorGestos


def crear(qtbot):
    """Un detector y la lista de los gestos de los que va avisando."""
    detector = DetectorGestos()
    avisos = []
    detector.gestoDetectado.connect(avisos.append)
    return detector, avisos


def ver(detector, gesto, veces):
    """Como si el modelo viera el mismo gesto (o ninguno, None) en varios fotogramas seguidos."""
    for _ in range(veces):
        detector._procesar(gesto)


def test_un_gesto_cuenta_al_quinto_fotograma(qtbot):
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 4)
    assert avisos == []
    ver(detector, "Thumb_Up", 1)
    assert avisos == ["Thumb_Up"]


def test_mantener_el_gesto_cuenta_una_sola_vez(qtbot):
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 30)            # dos segundos con el pulgar arriba
    assert avisos == ["Thumb_Up"]


def test_para_repetirlo_hay_que_bajar_la_mano(qtbot):
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 5)
    ver(detector, None, 5)                   # sin gesto: la mano baja
    ver(detector, "Thumb_Up", 5)
    assert avisos == ["Thumb_Up", "Thumb_Up"]


def test_un_fotograma_suelto_no_cuenta(qtbot):
    # Mientras la mano pasa de un gesto a otro, el modelo puede ver otro gesto en un fotograma
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 3)
    ver(detector, "Victory", 1)
    ver(detector, "Thumb_Up", 3)
    assert avisos == []


class CamaraFalsa:
    """Hace de cv2.VideoCapture: cada read() da una imagen negra."""

    def read(self):
        return True, np.zeros((48, 64, 3), dtype=np.uint8)


class ReconocedorFalso:
    """Hace del modelo: ve siempre el mismo gesto, con la confianza que se le diga."""

    def __init__(self, gesto, confianza):
        self.categoria = SimpleNamespace(category_name=gesto, score=confianza)

    def recognize_for_video(self, imagen, instante):
        return SimpleNamespace(gestures=[[self.categoria]])


def con_confianza(qtbot, confianza):
    """Los gestos de los que avisa el detector tras diez fotogramas con esa confianza."""
    detector, avisos = crear(qtbot)
    detector._captura = CamaraFalsa()
    detector._reconocedor = ReconocedorFalso("Victory", confianza)
    detector._inicio = 0
    for _ in range(10):
        detector._leer_fotograma()
    return avisos


def test_con_poca_confianza_no_cuenta(qtbot):
    assert con_confianza(qtbot, 0.5) == []


def test_con_confianza_suficiente_cuenta(qtbot):
    assert con_confianza(qtbot, 0.9) == ["Victory"]
```

</details>

**Qué hace cada pieza**

| Pieza | Qué hace |
|---|---|
| `NOMBRES` | El nombre en español de cada gesto, para los mensajes |
| `class DetectorGestos(QObject)` y sus dos señales | El detector, un objeto de Qt sin ventana |
| `CONFIRMAR = 5` | Cuántos fotogramas seguidos tiene que verse un gesto |
| `self._temporizador = QTimer(self)` y `timeout.connect(self._leer_fotograma)` | El temporizador, hijo del detector, y qué llama cada vez |
| `iniciar()` | Crea el reconocedor, como `ver_modelo.py`, y abre la cámara; si algo falla, emite `error` con el motivo y devuelve `False`. Si va bien, arranca el temporizador |
| `detener()` | Para el temporizador y apaga la cámara y el modelo |
| `_leer_fotograma()` | Lo mismo que una vuelta del bucle de `ver_modelo.py`, sin la ventana de OpenCV: lee, da la vuelta, reconoce, y se queda con el gesto solo si la confianza pasa de 0.6 |
| `_procesar(gesto)` | Cuenta cuántas veces seguidas se ve el mismo gesto (`_candidato` y `_repeticiones`); a la quinta, si es distinto del último aviso (`_ultimo`), emite `gestoDetectado` |
| `if __name__ == "__main__":` | La prueba del detector solo: un `QCoreApplication` (la aplicación de Qt sin ventanas) con su bucle de eventos, y cada gesto nuevo escrito en la terminal. `signal.SIG_DFL` hace que `Ctrl + C` lo termine |

**Qué comprueba cada prueba**

| Prueba | Qué comprueba |
|---|---|
| `test_un_gesto_cuenta_al_quinto_fotograma` | Cuatro fotogramas no avisan; el quinto, sí |
| `test_mantener_el_gesto_cuenta_una_sola_vez` | Treinta fotogramas seguidos: un solo aviso |
| `test_para_repetirlo_hay_que_bajar_la_mano` | Gesto, nada, el mismo gesto: dos avisos |
| `test_un_fotograma_suelto_no_cuenta` | Un fotograma de otro gesto en medio corta la cuenta: no hay aviso |
| `test_con_poca_confianza_no_cuenta` | Con confianza 0.5, nada |
| `test_con_confianza_suficiente_cuenta` | Con 0.9, un aviso |

**Qué cambia y por qué**

| Archivo | Antes (paso 6) | Ahora (paso 7) | Por qué |
|---|---|---|---|
| `ver_modelo.py` | Texto en blanco | Verde o rojo según la confianza | El «Hazlo tú» del paso 6 |
| `gestos.py` | No existía | `DetectorGestos`, con `QTimer`, umbral y confirmación | Los gestos, como señales de Qt |
| `test_gestos.py` | No existía | Seis pruebas, sin cámara | La confirmación y el umbral, comprobados |

**Comprueba que…**

- `python gestos.py` enciende la cámara y escribe en la terminal «Gesto: pulgar arriba (Thumb_Up)» cuando se mantiene el pulgar un momento. Si se mantiene, no escribe nada más; al bajar la mano y volver a hacerlo, lo vuelve a escribir. `Ctrl + C` lo termina.
- `python -m pytest -v` da `28 passed`.

**Hazlo tú.** El 0.6 del umbral está escrito en medio de `_leer_fotograma`. Sácalo a una constante de la clase, `UMBRAL`, como `CONFIRMAR`, para que se vea y se pueda cambiar.

*Pista:* hacen falta dos cambios: la constante, debajo de `CONFIRMAR`, y usarla en la comparación. Dentro de un método, una constante de la clase se lee con `self.`.

<details>
<summary>Solución</summary>

Debajo de `CONFIRMAR`:

```python
    UMBRAL = 0.6           # confianza mínima, de 0 a 1, para aceptar un gesto
```

Y en `_leer_fotograma`, la comparación pasa a ser `mejor.score > self.UMBRAL`. Así el umbral se ve junto a la confirmación, que es lo que hay que ajustar si el detector se equivoca demasiado, y una prueba puede cambiarlo.

</details>

## Paso 8 · Valorar con gestos

**Qué se consigue.** **`VentanaConGestos`**, la ventana de siempre con la opción **Valoración → Gestos de la mano** (`Ctrl + G`), que enciende y apaga la cámara: pulgar arriba o abajo da una estrella más o menos en la categoría que tiene el foco, victoria pasa a la siguiente y palma abierta guarda. El ratón y el teclado siguen funcionando: la aplicación es **multimodal**.

**Lo que hay que saber.**

- **Herencia, otra vez.** `class VentanaConGestos(VentanaPrincipal)`: es la ventana del paso 5, con todo lo que hace (`self.ui`, `self.selectores`, `guardar()`), más los gestos. `super().__init__()` monta la ventana de siempre y después se añade lo nuevo. `ventana.py` y sus pruebas no cambian, y no dependen de MediaPipe. [UD3, apartado 7](../../UD3-componentes-reutilizables/apuntes.md#7-un-componente-por-herencia-selectornota) y [UD4, apartado 8](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#8-una-interfaz-natural-dentro-de-una-aplicación-de-qt).
- **El gesto, por la misma puerta.** `aplicar_gesto` cambia la nota con la propiedad `nota` del selector, como el teclado: se redibuja, emite `notaCambiada` y se activa «Guardar» sin conectar nada nuevo.
- **Criterios de una interfaz natural** que cumple: pocos gestos, distintos y parecidos a lo que hacen; **retroalimentación** (la barra de estado dice qué ha entendido); la cámara **se enciende y se apaga** a voluntad y se ve en el menú; y siempre una **alternativa** con teclado y ratón. [UD4, apartado 6](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).
- **Una acción marcable**, creada en el código: `setCheckable(True)`, y su señal `toggled(bool)` dice si se ha marcado o desmarcado. Si la cámara no se abre, se desmarca: el menú no dice que los gestos están encendidos si no lo están.

**Qué hay que hacer.**

1. Mueve los dos archivos vacíos del paso y cópiales el contenido de `pasos\paso8\`; copia también `pasos\paso8\main.py` en `main.py` y `pasos\paso8\gestos.py` en `gestos.py`:

   ```powershell
   Move-Item pasos\ventana_gestos.py .
   Move-Item pasos\test_ventana_gestos.py .
   ```

2. Pasa las pruebas y ejecuta la aplicación:

   ```powershell
   python -m pytest -v
   python main.py
   ```

<details>
<summary><code>pasos\paso8\ventana_gestos.py</code></summary>

```python
"""La ventana de valora-qt con gestos de la mano.

VentanaConGestos hereda de VentanaPrincipal: es la misma ventana, con todo lo que ya
hace, y le añade los gestos. ventana.py no se toca. Los gestos los reconoce
DetectorGestos (gestos.py), con el modelo ya entrenado de MediaPipe.

Gestos, sobre la categoría que tiene el foco:
    pulgar arriba  → una estrella más
    pulgar abajo   → una estrella menos
    victoria       → la categoría siguiente
    palma abierta  → guardar la valoración, si están las tres notas
Para repetir el mismo gesto, se baja la mano y se vuelve a hacer.
"""
from PySide6.QtGui import QAction, QKeySequence
from PySide6.QtWidgets import QMessageBox

import gestos
from modelo import CATEGORIAS, NOMBRES
from ventana import VentanaPrincipal


class VentanaConGestos(VentanaPrincipal):
    def __init__(self):
        super().__init__()          # la ventana de siempre: el diseño, las conexiones y el resumen

        # ── El detector: avisa con una señal de cada gesto nuevo ─────────
        self.detector = gestos.DetectorGestos(self)
        self.detector.gestoDetectado.connect(self.aplicar_gesto)
        self.detector.error.connect(self.avisar_error)

        # ── Una opción nueva en el menú, marcable y con atajo ────────────
        # Marcada, la cámara está encendida; desmarcada, apagada
        self.accion_gestos = QAction("Gestos de la mano", self)
        self.accion_gestos.setCheckable(True)
        self.accion_gestos.setShortcut(QKeySequence("Ctrl+G"))
        self.accion_gestos.toggled.connect(self.activar_gestos)
        self.ui.menuValora.insertAction(self.ui.actionSalir, self.accion_gestos)   # antes de «Salir»

    # ── Encender y apagar la cámara ──────────────────────────────────────
    def activar_gestos(self, activar):
        if not activar:
            self.detector.detener()
            self.ui.statusbar.showMessage("Gestos desactivados", 3000)
        elif self.detector.iniciar():
            self.ui.statusbar.showMessage(
                "Gestos activados: pulgar arriba o abajo, victoria para cambiar de categoría "
                "y palma abierta para guardar")
        else:
            self.accion_gestos.setChecked(False)    # no se ha podido: la opción se desmarca

    def avisar_error(self, mensaje):
        QMessageBox.warning(self, "Gestos de la mano", mensaje)

    # ── Qué hace cada gesto ──────────────────────────────────────────────
    def categoria_activa(self):
        """La categoría cuyas estrellas tienen el foco; si no lo tiene ninguna, la primera."""
        foco = self.focusWidget()
        for categoria in CATEGORIAS:
            if self.selectores[categoria] is foco:
                return categoria
        return CATEGORIAS[0]

    def aplicar_gesto(self, gesto):
        categoria = self.categoria_activa()
        selector = self.selectores[categoria]
        if gesto == "Thumb_Up":
            selector.nota = max(1, selector.nota + 1)       # como la flecha derecha
        elif gesto == "Thumb_Down":
            selector.nota = max(1, selector.nota - 1)       # como la flecha izquierda
        elif gesto == "Victory":
            # La siguiente categoría; después de la última, vuelve a la primera (%)
            categoria = CATEGORIAS[(CATEGORIAS.index(categoria) + 1) % len(CATEGORIAS)]
            selector = self.selectores[categoria]
            selector.setFocus()
        elif gesto == "Open_Palm":
            if self.ui.btnGuardar.isEnabled():
                self.guardar()                              # dice «Valoración guardada»
            else:
                self.ui.statusbar.showMessage("Palma abierta: faltan notas para guardar", 3000)
            return
        else:
            return                                          # los demás gestos no hacen nada
        # Lo que ha entendido la app, para que se vea que el gesto ha llegado
        nota = f"{selector.nota} de 5" if selector.nota else "sin nota"
        self.ui.statusbar.showMessage(f"{gestos.NOMBRES[gesto].capitalize()}: {NOMBRES[categoria]}, {nota}", 3000)

    # ── Al cerrar la ventana, la cámara se apaga ─────────────────────────
    def closeEvent(self, evento):
        self.detector.detener()
        super().closeEvent(evento)
```

</details>

<details>
<summary><code>pasos\paso8\main.py</code>: lo que cambia</summary>

```python
# …
import almacen
from ventana_gestos import VentanaConGestos
# …
def main():
    # …
    app = QApplication(sys.argv)
    ventana = VentanaConGestos()
    ventana.show()
    # …
```

</details>

<details>
<summary><code>pasos\paso8\test_ventana_gestos.py</code></summary>

```python
"""Pruebas de los gestos, sin cámara: se llama a aplicar_gesto como si el gesto
lo hubiera enviado el detector.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
import pytest

import almacen
from ventana_gestos import VentanaConGestos


@pytest.fixture
def ventana(qtbot, tmp_path, monkeypatch):
    # Una base de datos nueva en una carpeta temporal: valora.db no se toca
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    almacen.crear_bd()
    v = VentanaConGestos()
    qtbot.addWidget(v)
    return v


def test_pulgar_arriba_y_pulgar_abajo(ventana):
    ventana.aplicar_gesto("Thumb_Up")
    ventana.aplicar_gesto("Thumb_Up")
    assert ventana.ui.selDocente.nota == 2
    ventana.aplicar_gesto("Thumb_Down")
    assert ventana.ui.selDocente.nota == 1


def test_palma_abierta_guarda_solo_con_las_tres_notas(ventana):
    ventana.aplicar_gesto("Open_Palm")
    assert almacen.leer_valoras() == []
    for selector in (ventana.ui.selDocente, ventana.ui.selMateriales, ventana.ui.selClases):
        selector.nota = 4
    ventana.aplicar_gesto("Open_Palm")
    assert len(almacen.leer_valoras()) == 1


def test_la_opcion_del_menu(ventana):
    assert ventana.accion_gestos in ventana.ui.menuValora.actions()
    assert ventana.accion_gestos.isCheckable()
    assert ventana.accion_gestos.shortcut().toString() == "Ctrl+G"
```

</details>

**Qué hace cada pieza**

| Pieza | Qué hace |
|---|---|
| `super().__init__()` | La ventana del paso 5: el diseño, las conexiones y el resumen |
| `gestos.DetectorGestos(self)` y sus dos `connect` | El detector, hijo de la ventana; cada gesto va a `aplicar_gesto` y cada error, a `avisar_error` |
| `QAction("Gestos de la mano", self)`, `setCheckable(True)` y `setShortcut` | La opción del menú, marcable, con `Ctrl + G` |
| `self.ui.menuValora.insertAction(self.ui.actionSalir, …)` | La mete en el menú, justo antes de «Salir» |
| `activar_gestos(activar)` | Marcada: enciende el detector y explica los gestos en la barra de estado; si no puede, la desmarca. Desmarcada: lo apaga |
| `categoria_activa()` | La categoría cuyo selector tiene el foco (`focusWidget()`); si no lo tiene ninguna, docente |
| `aplicar_gesto(gesto)` | Pulgar arriba o abajo: `nota` más o menos uno, sin bajar de 1; victoria: el foco a la siguiente categoría (con `%`, después de clases vuelve a docente); palma abierta: guarda si se puede o dice que faltan notas. Al final, escribe lo que ha entendido |
| `closeEvent` | Al cerrar la ventana, apaga la cámara |

**Qué cambia y por qué**

| Archivo | Antes (paso 7) | Ahora (paso 8) | Por qué |
|---|---|---|---|
| `gestos.py` | `mejor.score > 0.6` | `UMBRAL = 0.6` y `mejor.score > self.UMBRAL` | El «Hazlo tú» del paso 7 |
| `ventana_gestos.py` | No existía | `VentanaConGestos`, que hereda de `VentanaPrincipal` | Los gestos, sin tocar la ventana de antes |
| `main.py` | `VentanaPrincipal` | `VentanaConGestos` | La aplicación abre la ventana con gestos |
| `test_ventana_gestos.py` | No existía | Tres pruebas: los pulgares, la palma y la opción del menú | Lo que hace cada gesto, sin cámara: se llama a `aplicar_gesto` directamente |

**Comprueba que…** con `python main.py`, en orden:

| Nº | Qué se hace | Qué tiene que pasar |
|---|---|---|
| 1 | `Ctrl + G` | Se enciende la luz de la cámara, «Gestos de la mano» sale marcada en el menú y la barra de estado explica los gestos |
| 2 | Con la cámara encendida, mover la ventana y cambiar su tamaño | La ventana no se congela: el `QTimer` del detector deja trabajar al bucle de eventos |
| 3 | Pulgar arriba, bajar la mano, pulgar arriba | Docente con dos estrellas; abajo, «Pulgar arriba: Docente, 2 de 5» |
| 4 | Victoria | El marco del foco pasa a materiales; abajo, «Victoria: Materiales, sin nota» |
| 5 | Palma abierta | «Palma abierta: faltan notas para guardar», y no se guarda |
| 6 | En materiales y en clases, notas con pulgares y victoria; después, palma abierta | «Valoración guardada», las estrellas se vacían y el resumen cuenta una más |
| 7 | En docente, `4` con el teclado y pulgar arriba | Cinco estrellas: el teclado, el ratón y la mano cambian la misma nota |
| 8 | `Ctrl + G` otra vez | Se apaga la luz de la cámara y la barra dice «Gestos desactivados» |

Y `python -m pytest -v` da `31 passed`. Si la cámara no se abre, sale el aviso con el motivo y la opción se queda sin marcar.

**Hazlo tú.** Haz que el **puño** quite la nota de la categoría que tiene el foco, con el mensaje «Puño: Docente, sin nota». Apúntalo también en la lista de gestos del principio del archivo.

*Pista:* `SelectorNota` ya tiene un método público para quitar la nota. El mensaje sale solo si el gesto no hace `return`. ¿De dónde sale «puño»?

<details>
<summary>Solución</summary>

En `aplicar_gesto`, antes de la palma abierta:

```python
        elif gesto == "Closed_Fist":
            selector.limpiar()                              # vuelve a «sin nota»
```

Y en el *docstring* del módulo, debajo de la palma abierta:

```
    puño           → quitar la nota de esa categoría
```

«Puño» sale de `gestos.NOMBRES["Closed_Fist"]`, con `capitalize()`, y «sin nota», de la última línea de `aplicar_gesto`. `limpiar()` emite `notaCambiada`, y «Guardar» se desactiva solo.

</details>

---

# Parte 3 · Probar y documentar

Hasta aquí, cada pieza tiene sus pruebas unitarias. En esta parte se prueba que **funcionan juntas**, que un cambio no rompe lo que ya funcionaba y se escribe la documentación: el manual para quien usa `valora-qt` y la estructura de los datos para quien la mantiene.

## Paso 9 · Pruebas de integración

**Qué se consigue.** `test_integracion.py`: pruebas de la ventana, el modelo y el almacén **juntos**, con una base de datos temporal, y de los gestos emitiendo la señal del detector, como si llegaran de la cámara.

**Lo que hay que saber.**

- **Unitaria o de integración.** Una prueba unitaria comprueba una pieza sola (el selector, el modelo); una **de integración**, que las piezas funcionan juntas: que lo que se valora en la ventana llega a la base de datos, y que el resumen que se ve es el que calcula el modelo con lo guardado. [UD4, apartado 7](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación).
- **Una base de datos temporal** para cada prueba, con `tmp_path` y `monkeypatch`, como en `test_almacen.py`: `valora.db` no se toca, y ninguna prueba depende de lo que dejó otra.
- **Los gestos, sin cámara.** `ventana.detector.gestoDetectado.emit("Thumb_Up")` hace llegar el gesto por el mismo camino que la cámara: la señal, la conexión de `VentanaConGestos` y `aplicar_gesto`. Lo único que queda fuera es lo de antes de la señal (la cámara y el modelo), que se prueba a mano, como en el paso 8. [UD4, apartado 9](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural).
- **Un diálogo modal en una prueba.** `exec()` no vuelve hasta que el diálogo se cierra: con `QTimer.singleShot(0, función)`, la función se ejecuta en cuanto el diálogo está abierto, y es ella quien escribe los pesos y lo acepta.

**Qué hay que hacer.**

1. Mueve el último archivo de pruebas vacío y cópiale el contenido de `pasos\paso9\test_integracion.py`; copia también `pasos\paso9\ventana_gestos.py` en `ventana_gestos.py`:

   ```powershell
   Move-Item pasos\test_integracion.py .
   ```

2. Pasa toda la batería:

   ```powershell
   python -m pytest -v
   ```

<details>
<summary><code>pasos\paso9\test_integracion.py</code></summary>

```python
"""Pruebas de integración: la ventana, el modelo y el almacén, juntos y con una base de
datos temporal; y los gestos, emitiendo la señal del detector como si llegara de la cámara.

Ejecuta desde la carpeta del proyecto:  python -m pytest -v
"""
import pytest
from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QApplication, QSpinBox

import almacen
from modelo import Pesos, Valora, resumir
from ventana_gestos import VentanaConGestos


@pytest.fixture
def ventana(qtbot, tmp_path, monkeypatch):
    # Una base de datos nueva en una carpeta temporal: valora.db no se toca
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    almacen.crear_bd()
    v = VentanaConGestos()
    qtbot.addWidget(v)
    return v


def valorar(qtbot, ventana, docente, materiales, clases):
    """Una valoración entera, con el teclado: las tres notas y «Guardar valoración»."""
    qtbot.keyClick(ventana.ui.selDocente, Qt.Key_0 + docente)
    qtbot.keyClick(ventana.ui.selMateriales, Qt.Key_0 + materiales)
    qtbot.keyClick(ventana.ui.selClases, Qt.Key_0 + clases)
    qtbot.mouseClick(ventana.ui.btnGuardar, Qt.LeftButton)


def test_lo_que_se_guarda_en_la_ventana_llega_a_la_base_de_datos(ventana, qtbot):
    valorar(qtbot, ventana, 4, 3, 5)
    assert almacen.leer_valoras() == [Valora(4, 3, 5)]


def test_el_resumen_de_la_ventana_es_el_del_modelo(ventana, qtbot):
    valorar(qtbot, ventana, 4, 3, 5)
    valorar(qtbot, ventana, 2, 3, 3)
    # Lo que calcula el modelo con lo que hay en la base de datos...
    esperado = resumir(almacen.leer_valoras(), almacen.leer_pesos())
    # ...es lo que se ve en la ventana
    assert ventana.ui.lblTotal.text() == esperado.total == "2 valoraciones"
    assert ventana.ui.lblMediaClases.text() == f"Clases: {esperado.medias['clases']}" == "Clases: 4.0"
    assert ventana.ui.lblGlobal.text() == f"Nota global: {esperado.nota_global}" == "Nota global: 3.3"


def test_los_pesos_del_dialogo_se_guardan_y_cambian_la_nota_global(ventana, qtbot):
    valorar(qtbot, ventana, 4, 3, 5)
    valorar(qtbot, ventana, 2, 3, 3)

    def rellenar_y_aceptar():
        # Se ejecuta con el diálogo ya abierto: exec() espera a que se cierre
        dialogo = QApplication.activeModalWidget()
        for campo, peso in zip(dialogo.findChildren(QSpinBox), (60, 20, 20)):
            campo.setValue(peso)
        dialogo.accept()

    QTimer.singleShot(0, rellenar_y_aceptar)
    qtbot.mouseClick(ventana.ui.btnPesos, Qt.LeftButton)
    assert almacen.leer_pesos() == Pesos(60, 20, 20)
    assert ventana.ui.lblGlobal.text() == "Nota global: 3.2"    # (3.0 · 60 + 3.0 · 20 + 4.0 · 20) / 100


def test_lo_guardado_sigue_al_volver_a_abrir(ventana, qtbot):
    valorar(qtbot, ventana, 5, 4, 3)
    ventana.close()
    otra = VentanaConGestos()                            # la misma base de datos temporal
    qtbot.addWidget(otra)
    assert otra.ui.lblTotal.text() == "1 valoración"
    assert otra.ui.lblGlobal.text() == "Nota global: 4.1"   # (5 · 40 + 4 · 30 + 3 · 30) / 100


def test_un_gesto_de_la_camara_cambia_la_nota_y_guarda(ventana):
    ventana.ui.selMateriales.nota = 3
    ventana.ui.selClases.nota = 3
    # El detector avisa como lo haría con la cámara: emite su señal con el nombre del gesto
    ventana.detector.gestoDetectado.emit("Thumb_Up")
    assert ventana.ui.selDocente.nota == 1
    assert ventana.ui.btnGuardar.isEnabled()             # notaCambiada → actualizar_guardar
    assert ventana.ui.statusbar.currentMessage() == "Pulgar arriba: Docente, 1 de 5"
    ventana.detector.gestoDetectado.emit("Open_Palm")
    assert almacen.leer_valoras() == [Valora(1, 3, 3)]
```

</details>

**Qué comprueba cada prueba**

| Prueba | Qué piezas junta | Qué comprueba |
|---|---|---|
| `test_lo_que_se_guarda_en_la_ventana_llega_a_la_base_de_datos` | Selector, ventana y almacén | Con el teclado y un clic, la valoración está en la base de datos |
| `test_el_resumen_de_la_ventana_es_el_del_modelo` | Ventana, almacén y modelo | Lo que se ve es lo que calcula `resumir` con lo guardado |
| `test_los_pesos_del_dialogo_se_guardan_y_cambian_la_nota_global` | Ventana, diálogo, almacén y modelo | Los pesos del diálogo llegan a la base de datos y la nota global cambia a 3.2 |
| `test_lo_guardado_sigue_al_volver_a_abrir` | Ventana y almacén | Otra ventana, con la misma base de datos, enseña lo guardado |
| `test_un_gesto_de_la_camara_cambia_la_nota_y_guarda` | Detector, ventana con gestos, selector y almacén | La señal del detector cambia la nota, activa «Guardar», dice lo que ha entendido, y la palma guarda |

**Qué cambia y por qué**

| Archivo | Antes (paso 8) | Ahora (paso 9) | Por qué |
|---|---|---|---|
| `ventana_gestos.py` | — | El puño quita la nota | El «Hazlo tú» del paso 8 |
| `test_integracion.py` | No existía | Cinco pruebas de integración | Las piezas, comprobadas juntas |

**Comprueba que…**

- `python -m pytest -v` da `36 passed`, y la lista dice de qué archivo es cada prueba.
- Después de pasarlas, no hay ninguna valoración nueva en `valora.db`: `python main.py` enseña el mismo resumen que antes.
- Si en `ventana_gestos.py` comentas (con `#` delante) la línea `self.detector.gestoDetectado.connect(self.aplicar_gesto)`, falla `test_un_gesto_de_la_camara_cambia_la_nota_y_guarda`, pero las tres de `test_ventana_gestos.py` siguen pasando: llaman a `aplicar_gesto` directamente y no pasan por la conexión. Déjalo bien después.

**Hazlo tú.** Escribe una sexta prueba, `test_una_valoracion_entera_solo_con_gestos`: sin ratón ni teclado, solo con la señal del detector, una valoración de 4, 3 y 5 que llega a la base de datos. Tiene que salir `37 passed`.

*Pista:* una lista con los gestos en orden y un `for` que los emite. Cuántos pulgares arriba hacen falta en cada categoría, y qué gesto pasa de una a otra.

<details>
<summary>Solución</summary>

Al final de `test_integracion.py`:

```python
def test_una_valoracion_entera_solo_con_gestos(ventana):
    # Sin ratón ni teclado: cada nota con pulgares, victoria para cambiar de categoría y palma
    # para guardar. Aquí se emite la señal seguida; con la cámara, habría que bajar la mano
    gestos_hechos = (["Thumb_Up"] * 4 + ["Victory"] + ["Thumb_Up"] * 3 + ["Victory"]
                     + ["Thumb_Up"] * 5 + ["Open_Palm"])
    for gesto in gestos_hechos:
        ventana.detector.gestoDetectado.emit(gesto)
    assert almacen.leer_valoras() == [Valora(4, 3, 5)]
    assert ventana.ui.lblTotal.text() == "1 valoración"
```

`["Thumb_Up"] * 4` es una lista con cuatro pulgares, y `+` junta las listas. Es una prueba de **todo el recorrido** de R9.

</details>

## Paso 10 · Pruebas de regresión

**Qué se consigue.** Un experimento con la batería entera: se estropea a propósito una línea del `SelectorNota` y se ve cómo lo detecta una prueba de **otra** pieza, la ventana, que no se ha tocado.

**Lo que hay que saber.**

- **Una prueba de regresión** comprueba que lo que funcionaba **sigue funcionando** después de un cambio. Con pruebas automáticas, es pasar **todas** después de **cada** cambio: no solo las de lo que se ha tocado. [UD4, apartado 7](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación) y [apartado 9](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural).
- **Un cambio en un componente puede romper a quien lo usa.** El selector pasa a `super()` las teclas que no usa, y por eso `Intro` llega a la ventana, que guarda. Si al cambiar `keyPressEvent` se perdiera esa línea, las pruebas del selector seguirían pasando; la que falla es una de la ventana.
- **La batería**: las pruebas unitarias de cada pieza, las de la ventana y las de integración. Cada cambio nuevo lleva su prueba, que pasa a formar parte de ella. [UD3, apartado 3](../../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).

**Qué hay que hacer.**

1. Copia `pasos\paso10\test_integracion.py` en `test_integracion.py` y pasa la batería entera:

   ```powershell
   python -m pytest -v
   ```

2. **El experimento.** En `selector_nota.py`, cambia la última línea de `keyPressEvent`, `super().keyPressEvent(evento)`, por `pass`, y vuelve a pasar la batería. Prueba también `Intro` en las estrellas con `python main.py`.
3. Deja la línea como estaba y pasa la batería otra vez.

**La batería de `valora-qt`**

| Archivo | Tipo | Qué prueba |
|---|---|---|
| `test_modelo.py` | Unitaria | Las medias, la nota global, los pesos y los textos del resumen |
| `test_almacen.py` | Unitaria | Guardar y leer en SQLite, y el `CHECK` de las notas |
| `test_selector_nota.py` | Unitaria | El componente: valor por defecto, clic, teclado, límites y accesibilidad |
| `test_dialogo_pesos.py` | Unitaria | «Aceptar» y el aviso del diálogo |
| `test_gestos.py` | Unitaria | La confirmación y el umbral del detector |
| `test_ventana.py` | De la ventana | Valorar y guardar con el teclado |
| `test_ventana_gestos.py` | De la ventana | Lo que hace cada gesto |
| `test_integracion.py` | De integración | Ventana, modelo, almacén, diálogo y detector, juntos |

**Qué cambia y por qué**

| Archivo | Antes (paso 9) | Ahora (paso 10) | Por qué |
|---|---|---|---|
| `test_integracion.py` | Cinco pruebas | Seis | El «Hazlo tú» del paso 9 |
| `selector_nota.py`, durante el experimento | `super().keyPressEvent(evento)` | `pass` | Ver qué prueba detecta la regresión |
| `selector_nota.py`, al final | — | Igual que en el paso 9 | El experimento se deshace |

**Comprueba que…**

- Antes del experimento, `python -m pytest -v` da `37 passed`.
- Con `pass`, sale `1 failed, 36 passed`. Falla `test_ventana.py::test_intro_con_las_tres_notas_guarda`, una prueba de la **ventana**, aunque no se ha tocado; las del selector pasan todas. En la aplicación, `Intro` en las estrellas ya no guarda.
- Con la línea otra vez como estaba, `37 passed`.

**Hazlo tú.** Haz que `Inicio` ponga la nota más baja y `Fin`, la más alta, como en cualquier control deslizante, con su prueba, `test_inicio_y_fin`, al final de `test_selector_nota.py`, y apúntalo en el *docstring*. Pasa la batería: tiene que salir `38 passed`, el cambio funciona y no ha roto nada.

*Pista:* las teclas son `Qt.Key_Home` y `Qt.Key_End`, y cada una lleva su `elif` en `keyPressEvent`, antes del `else`. La prueba, como `test_teclado`: `keyClick` y comprobar `nota`.

<details>
<summary>Solución</summary>

En `keyPressEvent`, después de la flecha izquierda:

```python
        elif tecla == Qt.Key_Left:
            self._set_nota(max(1, self._nota - 1))
        elif tecla == Qt.Key_Home:
            self._set_nota(1)               # Inicio: la nota más baja
        elif tecla == Qt.Key_End:
            self._set_nota(5)               # Fin: la más alta
```

En el *docstring*, la línea del teclado pasa a ser:

```
        teclas 1 a 5 → esa nota; flecha derecha → una más; flecha izquierda → una menos;
        Inicio → 1; Fin → 5.
```

Y al final de `test_selector_nota.py`:

```python
def test_inicio_y_fin(qtbot):
    # Inicio y Fin llevan a los extremos, como en cualquier control deslizante
    selector = SelectorNota()
    qtbot.addWidget(selector)
    qtbot.keyClick(selector, Qt.Key_End)
    assert selector.nota == 5
    qtbot.keyClick(selector, Qt.Key_Home)
    assert selector.nota == 1
```

Las teclas nuevas van **antes** del `else`: así siguen llegando a `super()` las que el selector no usa, y `Intro` sigue guardando. Las 37 pruebas de antes siguen pasando: no hay regresión.

</details>

## Paso 11 · El manual y los datos

**Qué se consigue.** La documentación de `valora-qt`: **`MANUAL.md`**, el manual de usuario con su guía de referencia, para quien la **usa**; y **`DATOS.md`**, la estructura de `valora.db`, para quien la **mantiene**.

**Lo que hay que saber.**

- **El manual de usuario** explica cómo hacer cada tarea, no cómo está programada: qué es, cómo se instala y se abre, la ventana, cada tarea paso a paso, los problemas frecuentes. La **guía de referencia** es la parte breve para consultar: las teclas, los gestos y cómo se calcula el resumen. [UD4, apartado 7](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación).
- **La información persistente** es lo que sigue ahí al cerrar la aplicación: en `valora-qt`, `valora.db`. Se documenta su estructura: dónde está, qué tablas tiene, cada columna con su tipo y sus restricciones, qué **no** se guarda y por qué, y un ejemplo.
- **Markdown** (`.md`) es texto con unas pocas marcas (`#` para títulos, `|` para tablas, `` ` `` para código) que VS Code y GitHub enseñan con formato. `Ctrl + Mayús + V` abre la vista previa en VS Code.

**Qué hay que hacer.**

1. Mueve los dos últimos archivos vacíos y cópiales el contenido de `pasos\paso11\`; copia también `pasos\paso11\selector_nota.py` en `selector_nota.py` y `pasos\paso11\test_selector_nota.py` en `test_selector_nota.py`:

   ```powershell
   Move-Item pasos\MANUAL.md .
   Move-Item pasos\DATOS.md .
   ```

2. Ábrelos con la vista previa de VS Code (`Ctrl + Mayús + V`) y pasa la batería:

   ```powershell
   python -m pytest -v
   ```

<details>
<summary><code>pasos\paso11\MANUAL.md</code></summary>

````markdown
# valora-qt · Manual de usuario

`valora-qt` recoge valoraciones **anónimas** de un módulo: cada persona da de 1 a 5 estrellas al **docente**, a los **materiales** y a las **clases**. Con todas las valoraciones guardadas, muestra la media de cada categoría y una **nota global**, en la que cada categoría cuenta según su peso.

Se maneja con el ratón, con el teclado o con gestos de la mano ante la cámara, y las tres formas hacen lo mismo.

## Contenido

- [Instalar y abrir](#instalar-y-abrir)
- [La ventana](#la-ventana)
- [Valorar](#valorar)
- [Valorar con gestos de la mano](#valorar-con-gestos-de-la-mano)
- [Cambiar los pesos](#cambiar-los-pesos)
- [Problemas frecuentes](#problemas-frecuentes)
- [Guía de referencia](#guía-de-referencia)

## Instalar y abrir

Hace falta Python 3.12 y, para los gestos, una cámara. La carpeta de `valora-qt` tiene que estar en una ruta corta y sin ñ, tildes ni espacios, por ejemplo `C:\dam\di\valora-qt`.

1. En PowerShell, en la carpeta de `valora-qt`, la primera vez:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Para los gestos, descarga también el modelo que los reconoce (unos 8 MB), en la misma carpeta:

   ```powershell
   Invoke-WebRequest https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/latest/gesture_recognizer.task -OutFile gesture_recognizer.task
   ```

3. Para abrirla, con el entorno activado (la línea empieza por `(.venv)`):

   ```powershell
   python main.py
   ```

La primera vez se crea `valora.db`, el archivo donde se guardan las valoraciones, en la misma carpeta.

## La ventana

| Zona | Qué tiene |
|---|---|
| Menú **Valoración** | Guardar valoración, Pesos…, Gestos de la mano y Salir |
| **Nueva valoración** | Una fila de cinco estrellas por categoría y el botón «Guardar valoración» |
| **Resumen** | Cuántas valoraciones hay, la media de cada categoría, la nota global y el botón «Pesos…» |
| Barra de estado, abajo | Qué acaba de pasar: «Valoración guardada», el gesto que se ha entendido… |

Si todavía no hay ninguna valoración, el resumen dice «Aún no hay valoraciones» y las medias salen con una raya.

## Valorar

1. Da una nota a cada categoría:
   - **con el ratón**, un clic en la estrella: la cuarta estrella es un 4;
   - **con el teclado**, `Tab` (o `Alt + D`, `Alt + M` y `Alt + C`) lleva a cada categoría, y en ella las teclas `1` a `5` dan esa nota, las flechas suben o bajan una estrella, `Inicio` pone 1 y `Fin` pone 5.
2. «Guardar valoración» se activa cuando las tres categorías tienen nota. Púlsalo, o pulsa `Intro` o `Ctrl + S`.
3. La barra de estado dice «Valoración guardada», las estrellas se vacían para la siguiente persona y el resumen cuenta una valoración más.

Solo se guardan las tres notas: nada dice quién ha valorado.

## Valorar con gestos de la mano

1. Menú **Valoración → Gestos de la mano** (`Ctrl + G`). Se enciende la cámara y la opción sale marcada.
2. Ponte a unos 50 cm de la cámara, con luz, y haz el gesto con la mano entera a la vista:

   | Gesto | Qué hace, en la categoría que tiene el foco |
   |---|---|
   | Pulgar arriba | Una estrella más |
   | Pulgar abajo | Una estrella menos |
   | Victoria (índice y corazón en V) | Pasa a la categoría siguiente; después de clases, vuelve a docente |
   | Puño | Deja la categoría sin nota |
   | Palma abierta | Guarda la valoración, si las tres categorías tienen nota |

3. La barra de estado dice qué ha entendido: «Pulgar arriba: Docente, 4 de 5».
4. Para repetir el mismo gesto, baja la mano y vuelve a hacerlo: mantener el gesto cuenta una sola vez.
5. Para apagar la cámara, otra vez `Ctrl + G`: la barra de estado dice «Gestos desactivados». También se apaga al cerrar `valora-qt`.

El ratón y el teclado siguen funcionando con los gestos encendidos.

## Cambiar los pesos

Los pesos dicen cuánto cuenta cada categoría en la nota global, en %. Al principio son 40 % docente, 30 % materiales y 30 % clases.

1. «Pesos…» o `Ctrl + P`.
2. Cambia los tres pesos: con las flechas suben y bajan de 5 en 5. Tienen que **sumar 100**: si no, el diálogo dice cuánto falta o sobra y «Aceptar» está desactivado.
3. «Aceptar» (o `Intro`) los guarda, y la nota global se recalcula con todas las valoraciones. «Cancelar» (o `Esc`) no cambia nada.

## Problemas frecuentes

| Qué pasa | Qué hacer |
|---|---|
| «Guardar valoración» está en gris | Falta la nota de alguna categoría |
| «No se ha podido abrir la cámara.» | Cierra los otros programas que usan la cámara. En Windows, en *Configuración → Privacidad y seguridad → Cámara*, tienen que estar activados el acceso a la cámara y el de las aplicaciones de escritorio |
| «No se ha podido cargar el modelo de gestos» | Falta `gesture_recognizer.task` en la carpeta de `valora-qt`, o la descarga se cortó: descárgalo otra vez, como en [Instalar y abrir](#instalar-y-abrir) |
| Un gesto no hace nada | Tiene que verse la mano entera, con luz. Para repetir un gesto, baja la mano antes. Mira en la barra de estado qué ha entendido |
| El gesto va a otra categoría | Los gestos van a la categoría que tiene el foco (la que tiene el marco). Cámbiala con victoria, con `Tab` o con un clic |
| «No se ha podido leer la base de datos» o «No se ha podido guardar…» | El mensaje dice el motivo. Si `valora.db` está abierta en otro programa, ciérralo |
| Empezar de cero | Con `valora-qt` cerrada, borra `valora.db`: al abrirla se crea vacía, con los pesos de partida |

## Guía de referencia

**Teclado**

| Tecla | Qué hace |
|---|---|
| `Tab` y `Mayús + Tab` | Pasa a la categoría o al botón siguiente o anterior |
| `Alt + D`, `Alt + M` y `Alt + C` | Van a docente, materiales y clases |
| `1` a `5` | Esa nota, en la categoría que tiene el foco |
| Flecha derecha y flecha izquierda | Una estrella más o una menos (entre 1 y 5) |
| `Inicio` y `Fin` | Nota 1 y nota 5 |
| `Intro` o `Ctrl + S` | Guarda la valoración, si están las tres notas |
| `Ctrl + P` | Abre los pesos |
| `Ctrl + G` | Enciende o apaga los gestos de la mano |
| `Ctrl + Q` | Cierra `valora-qt` |

**Gestos**

| Gesto | Qué hace |
|---|---|
| Pulgar arriba y pulgar abajo | Una estrella más o una menos |
| Victoria | La categoría siguiente |
| Puño | Sin nota |
| Palma abierta | Guarda la valoración |

**El resumen**

| Dato | Cómo se calcula |
|---|---|
| Media de una categoría | La suma de sus notas entre el número de valoraciones, con un decimal |
| Nota global | Cada media por su peso, sumadas, y entre 100. Con medias 4.0, 3.0 y 5.0 y pesos 40, 30 y 30: (160 + 90 + 150) / 100 = 4.0 |
````

</details>

<details>
<summary><code>pasos\paso11\DATOS.md</code></summary>

````markdown
# valora-qt · Los datos guardados

Para quien mantiene `valora-qt`: qué se guarda, dónde y con qué estructura. Lo que se guarda sigue ahí al cerrar la aplicación: es su **información persistente**.

## Dónde se guarda

| Archivo | Qué es | Quién lo crea |
|---|---|---|
| `valora.db` | La base de datos SQLite, con las valoraciones y los pesos | `almacen.crear_bd()`, al abrir `valora-qt` la primera vez. Está junto a `almacen.py` (`RUTA_BD`) |
| `gesture_recognizer.task` | El modelo ya entrenado de MediaPipe. No son datos de la aplicación: se puede borrar y volver a descargar | La orden `Invoke-WebRequest` de la instalación (`MANUAL.md`). `gestos.py` lo lee de su misma carpeta (`MODELO`) |

Todo el SQL está en `almacen.py`; ningún otro archivo abre `valora.db`.

## La tabla `valora`

Una fila por valoración. Es anónima: no hay ninguna columna que diga quién valoró ni cuándo.

| Columna | Tipo | Restricciones | Qué guarda |
|---|---|---|---|
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Un número distinto para cada fila, que pone SQLite |
| `docente` | `INTEGER` | `NOT NULL`, `CHECK (docente BETWEEN 1 AND 5)` | La nota del docente, de 1 a 5 |
| `materiales` | `INTEGER` | `NOT NULL`, `CHECK (materiales BETWEEN 1 AND 5)` | La nota de los materiales, de 1 a 5 |
| `clases` | `INTEGER` | `NOT NULL`, `CHECK (clases BETWEEN 1 AND 5)` | La nota de las clases, de 1 a 5 |

Con `CHECK`, SQLite rechaza una nota fuera de 1 a 5 (`sqlite3.IntegrityError`), aunque el código intentara guardarla. «Sin nota» (0) solo existe en la ventana: una valoración se guarda con las tres notas.

## La tabla `pesos`

Una sola fila, con los pesos de la nota global, en %.

| Columna | Tipo | Restricciones | Qué guarda |
|---|---|---|---|
| `id` | `INTEGER` | `PRIMARY KEY`, `CHECK (id = 1)` | Siempre 1: no puede haber otra fila |
| `docente` | `INTEGER` | `NOT NULL` | El peso del docente |
| `materiales` | `INTEGER` | `NOT NULL` | El peso de los materiales |
| `clases` | `INTEGER` | `NOT NULL` | El peso de las clases |

Mientras nadie cambia los pesos, la tabla está vacía y `almacen.leer_pesos()` devuelve los de partida, `Pesos(40, 30, 30)`, de `modelo.py`. `almacen.guardar_pesos()` usa `INSERT OR REPLACE`: la primera vez inserta la fila 1 y después la sustituye. Que sumen 100 lo comprueba el modelo (`Pesos.validos`), no la base de datos.

## Lo que no se guarda

| Dato | Por qué no |
|---|---|
| Las medias y la nota global | Se calculan cada vez con `modelo.resumir()`: no pueden quedar desactualizadas, y al cambiar los pesos se recalculan solas |
| Quién valoró y cuándo | Las valoraciones son anónimas |
| Si los gestos estaban encendidos | La cámara solo se enciende cuando se pide |

## Un ejemplo

Con dos valoraciones y los pesos cambiados a 60, 20 y 20:

| `valora`: `id` | `docente` | `materiales` | `clases` |
|---|---|---|---|
| 1 | 4 | 3 | 5 |
| 2 | 2 | 3 | 3 |

| `pesos`: `id` | `docente` | `materiales` | `clases` |
|---|---|---|---|
| 1 | 60 | 20 | 20 |

## Consultar los datos

Con `valora-qt` cerrada, en la carpeta del proyecto:

```powershell
python -c "import sqlite3; c = sqlite3.connect('valora.db'); print(c.execute('SELECT * FROM valora').fetchall()); print(c.execute('SELECT * FROM pesos').fetchall())"
```

Con el ejemplo de arriba, sale `[(1, 4, 3, 5), (2, 2, 3, 3)]` y `[(1, 60, 20, 20)]`.
````

</details>

**Qué tiene cada documento**

| Documento | Para quién | Apartados |
|---|---|---|
| `MANUAL.md` | Quien usa `valora-qt` | Instalar y abrir, la ventana, valorar, valorar con gestos, cambiar los pesos, problemas frecuentes y la guía de referencia |
| `DATOS.md` | Quien mantiene `valora-qt` | Dónde se guarda, las tablas `valora` y `pesos` columna a columna, lo que no se guarda, un ejemplo y cómo consultarlo |

**Qué cambia y por qué**

| Archivo | Antes (paso 10) | Ahora (paso 11) | Por qué |
|---|---|---|---|
| `selector_nota.py` y `test_selector_nota.py` | — | `Inicio`, `Fin` y su prueba | El «Hazlo tú» del paso 10 |
| `MANUAL.md` | No existía | El manual de usuario y la guía de referencia | Que se pueda usar sin preguntar a nadie |
| `DATOS.md` | No existía | La estructura de `valora.db` | Que se pueda mantener sin leer `almacen.py` |

**Comprueba que…**

- La vista previa de `MANUAL.md` enseña las tablas con formato, y los enlaces del contenido llevan a cada apartado.
- Todo lo que dice el manual se puede hacer en `python main.py`, en el orden en que lo dice, también los atajos de la guía de referencia.
- La consulta del final de `DATOS.md`, con la aplicación cerrada, enseña las filas de `valora.db`.
- `python -m pytest -v` da `38 passed`.

**Hazlo tú.** Añade al final de `DATOS.md` una consulta que calcule con SQL la media de cada categoría, redondeada a un decimal, para compararla con el resumen de la ventana.

*Pista:* SQLite tiene `AVG` (la media) y `ROUND(valor, decimales)`, y una sola consulta puede devolver las tres en una fila. Usa la misma forma que la consulta de arriba, con `fetchone()`.

<details>
<summary>Solución</summary>

Al final de `DATOS.md`:

````markdown
La media de cada categoría, calculada por SQLite con `AVG` y redondeada a un decimal con `ROUND`, para compararla con el resumen de la ventana. Con el ejemplo de arriba, sale `(3.0, 3.0, 4.0)`:

```powershell
python -c "import sqlite3; c = sqlite3.connect('valora.db'); print(c.execute('SELECT ROUND(AVG(docente), 1), ROUND(AVG(materiales), 1), ROUND(AVG(clases), 1) FROM valora').fetchone())"
```
````

Son las medias del resumen, pero calculadas por la base de datos. `valora-qt` no las guarda ni las pide así: las calcula el modelo (`modelo.media`), que se prueba sin base de datos.

</details>

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Al activar el entorno sale «la ejecución de scripts está deshabilitada en este sistema» | Windows no deja ejecutar scripts de PowerShell, y `Activate.ps1` lo es: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, una sola vez, y se vuelve a activar ([paso 1](#paso-1--el-modelo-y-el-almacén)) |
| `pip install -r requirements.txt` falla al instalar las librerías | La carpeta del proyecto tiene que ser `C:\dam\di\valora-qt`: con rutas largas o dentro de OneDrive, la instalación falla |
| `ModuleNotFoundError: No module named 'PySide6'` | El entorno no está activado en esa terminal: la línea no empieza por `(.venv)`. Desde la carpeta del proyecto, `.venv\Scripts\Activate.ps1` |
| Se ha perdido el hilo o el código propio ya no funciona | Con la aplicación cerrada, desde la carpeta del proyecto, `Copy-Item pasos\pasoN\* . -Recurse -Force`, con el número del paso anterior al que se va a hacer, y desde ahí se sigue en orden |
| VS Code subraya los `import` de PySide6, aunque la aplicación arranca | VS Code usa otro intérprete: `Ctrl + Mayús + P` → «Python: Select Interpreter» → el que tiene `.venv` en su ruta |
| `can't open file '…\main.py'` | La terminal no está en la carpeta del proyecto: `cd C:\dam\di\valora-qt` |
| Los cambios no se notan | El archivo no está guardado (`Ctrl + S`: mientras no lo está, su pestaña de VS Code lleva un punto), se ha pegado en el archivo de `pasos\` en lugar del de la carpeta del proyecto, o la aplicación seguía abierta: ciérrala y vuelve a ejecutar `python main.py` |
| Windows no deja abrir Qt Designer: «Una directiva de Control de aplicaciones bloqueó este archivo» | Designer se abre y el código se genera como en el [paso 1 del `bugtracker`](../2-bugtracker/guia.md#paso-1--la-ventana-en-qt-designer) |
| Después de cambiar el diseño, la ventana sigue igual | Falta guardar en Designer (`Ctrl + S`) o regenerar, en la carpeta del proyecto: `pyside6-uic ventana.ui -o ui_ventana.py` |
| `ModuleNotFoundError: No module named …` con un archivo del proyecto (`selector_nota`, `gestos`…) | Ese archivo sigue en `pasos\`: se mueve a la carpeta del proyecto con `Move-Item`, en el paso que lo pide |
| `python -m pytest -v` da menos pruebas de las que dice el paso | Falta mover o copiar algún archivo `test_….py` del paso: la carpeta del proyecto tiene que tener los mismos archivos que `pasos\pasoN\` |
| «No se ha podido cargar el modelo de gestos: …» | Falta `gesture_recognizer.task` en la carpeta del proyecto ([paso 6](#paso-6--ver-qué-reconoce-el-modelo)), o la ruta del proyecto no es `C:\dam\di\valora-qt` |
| «No se ha podido abrir la cámara.» | Otra aplicación la está usando, o Windows no deja usarla: en *Configuración* → *Privacidad y seguridad* → *Cámara*, **Permitir que las aplicaciones de escritorio accedan a la cámara** tiene que estar activado |

## Lista final de comprobaciones

Con la carpeta del proyecto igual que `pasos\paso11\` (más lo generado: `valora.db` y `gesture_recognizer.task`):

| Nº | Comprobación | Paso |
|---|---|---|
| 1 | El modelo no usa Qt ni SQL, el almacén tiene todo el SQL, y la ventana no tiene ni SQL ni cálculos | 1 y 4 |
| 2 | `SelectorNota` hereda de `QFrame`, tiene la propiedad `nota`, la señal `notaCambiada` y el método `limpiar()` | 2 y 3 |
| 3 | Cada selector responde al ratón y al teclado (`1` a `5`, las flechas, `Inicio` y `Fin`), se ve un marco con el foco, y el lector de pantalla dice su nombre y su nota | 3 y 10 |
| 4 | La ventana está hecha en Qt Designer, con los selectores promocionados, y `ui_ventana.py` se regenera con `pyside6-uic`, sin editarlo a mano | 4 y 5 |
| 5 | Todo se hace con el teclado: `Tab`, `Alt + D`, `Alt + M`, `Alt + C`, `Intro`, `Ctrl + S`, `Ctrl + P`, `Ctrl + G` y `Ctrl + Q` | 4, 5 y 8 |
| 6 | El diálogo de pesos no deja aceptar si no suman 100, dice cuánto falta o sobra, y al aceptar la nota global se recalcula | 5 |
| 7 | `python ver_modelo.py` muestra la imagen de la cámara con el gesto que ve el modelo y su confianza: «Thumb_Up  0.8…» con el pulgar arriba | 6 |
| 8 | El detector lee la cámara con un `QTimer` y avisa con una señal; la ventana con gestos hereda de la ventana y cambia la nota por su propiedad | 7 y 8 |
| 9 | Los cinco gestos hacen lo suyo, la barra de estado dice qué ha entendido, y la cámara se enciende y se apaga desde el menú | 8 |
| 10 | `python -m pytest -v`, desde la carpeta del proyecto, da `38 passed`, y la lista dice de qué archivo es cada prueba | 9, 10 y 11 |
| 11 | Después de pasar las pruebas, `valora.db` no tiene ninguna valoración nueva: `python main.py` enseña el mismo resumen que antes | 9 |
| 12 | `MANUAL.md` y `DATOS.md` están completos y coinciden con la aplicación | 11 |

## Calificación

No se entrega ningún archivo: el proyecto se califica en el ordenador de cada estudiante, al terminarlo.

- **Qué se comprueba:** la aplicación terminada, en `C:\dam\di\valora-qt`: se ejecuta, con sus pruebas, y se hacen las 12 comprobaciones de la [lista final](#lista-final-de-comprobaciones) (la mitad de la nota de la A3).
- **Cuándo:** en la semana 13 del [plan](../../README.md#plan-semanal).
- **Preguntas:** después, se responden por escrito 4 preguntas sobre el diseño de la aplicación (la otra mitad de la nota). Tratan de las capas (modelo, almacén y ventana), el `SelectorNota` como componente por herencia (propiedad, señal, ratón, teclado y foco), el detector de gestos (confianza, umbral, confirmación y `QTimer`) y las pruebas unitarias, de integración y de regresión.
