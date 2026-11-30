# DI · Proyecto 2 · bugtracker

**Para descargar:** la [plantilla](bugtracker-plantilla.zip), con la aplicación de partida y lo que hace falta en todos los pasos, y el [proyecto terminado](bugtracker-terminado.zip), para compararlo con el propio al final.

## Introducción

Un ***bug*** es un fallo de un programa, y un ***bug tracker*** (gestor de incidencias) es la aplicación donde un equipo de desarrollo apunta los fallos, las mejoras y las ideas de su programa, para no olvidarlos, decidir cuáles van primero y saber en qué estado está cada uno. Los equipos reales usan herramientas como GitHub Issues o Jira.

**`bugtracker`** es uno pequeño, de escritorio, hecho con **Python**, **PySide6** y **SQLite**: cada incidencia tiene un título, un tipo, una prioridad, un estado y una descripción, y se guarda en una base de datos en el propio ordenador. Este proyecto **no empieza de cero**: parte de una versión que ya funciona, pero que tiene problemas de usabilidad y de accesibilidad. Se evalúa como lo haría una persona experta, se rediseña y se vuelve a construir, esta vez con el editor visual **Qt Designer**. Después se le añade un componente propio, el **Buscador**, que se prueba, se documenta y se empaqueta para usarlo en otras aplicaciones.

Como en `listareas`, cada **funcionalidad** es el motivo para aprender la teoría que hace falta para ella, justo en ese momento, y cada paso enlaza al apartado de los apuntes que la amplía.

El proyecto tiene tres partes:

- **Parte 1 · Evaluar y rediseñar (UD1), sin programar.** Instalar la aplicación de partida y entender cómo está hecha (E1), evaluarla con las heurísticas y una auditoría de accesibilidad (E2) y dibujar cómo será la nueva (E3).
- **Parte 2 · La nueva interfaz con Qt Designer (UD2).** Cinco pasos: la ventana, el teclado, los menús, un solo diálogo para crear y editar, y la tabla con búsqueda y orden.
- **Parte 3 · El Buscador (UD3).** Cinco pasos: el componente, colocarlo en Qt Designer, probarlo, recordar el estado de la ventana, y documentarlo y empaquetarlo.

### Cómo se trabaja con la plantilla

La [plantilla](bugtracker-plantilla.zip) es la carpeta `bugtracker`, con esto:

```
bugtracker
├── requirements.txt      las librerías del proyecto
├── pytest.ini            la configuración de pytest: no busca pruebas en pasos
├── main.py               la aplicación de partida: la ventana y lo que hace
├── bugtracker.ui         … el diseño de la ventana, para Qt Designer
├── ui_bugtracker.py      … el código generado a partir de bugtracker.ui
├── dialogo.py            … el diálogo «Nueva incidencia»
├── bd.py                 … la base de datos: todo el SQL
├── datos_ejemplo.py      cinco incidencias para probar
└── pasos
    ├── buscador.py           vacío: se mueve a su sitio en el paso 6
    ├── test_buscador.py      vacío: se mueve a su sitio en el paso 8
    ├── README-buscador.md    vacío: se mueve a su sitio en el paso 10
    ├── pyproject.toml        vacío: se mueve a su sitio en el paso 10
    ├── paso1                 los archivos tal como quedan al final del paso 1
    ├── paso2                 … del paso 2
    ├── …
    └── paso10                … del paso 10: la aplicación terminada
```

- `pasos\pasoN\` tiene **todos los archivos del proyecto tal como quedan al final del paso N**, completos. En cada paso, la tabla «Qué cambia» dice qué archivos cambian.
- **El proyecto se recorre en orden: cada paso parte de cómo queda el anterior.** El paso 1 empieza con la plantilla recién descomprimida. Para retomarlo en otro paso (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), primero se comprueba que en la carpeta del proyecto está el entorno virtual (`.venv`): si no está, se crea y se instalan los requisitos como en el [E1](#e1--la-aplicación-de-partida) (`python -m venv .venv`, `.venv\Scripts\Activate.ps1` y `pip install -r requirements.txt`). Después se parte del final del paso anterior: con la aplicación cerrada, desde la carpeta del proyecto, la orden `Copy-Item pasos\paso4\* . -Recurse -Force` deja todos los archivos como quedan al final del paso 4, para seguir en el paso 5 (con otro paso, se cambia el número). Desde ahí se hace ese paso y los siguientes, en orden.
- **Los archivos de Python** (`.py`) que cambian se abren en `pasos\pasoN\`, se copia todo su contenido (`Ctrl + A` y `Ctrl + C`) y se pega en el archivo del mismo nombre de la carpeta del proyecto, en lugar de lo que había (`Ctrl + A`, `Ctrl + V` y `Ctrl + S`).
- En la guía, el desplegable de un archivo que ya existía muestra **solo lo que cambia**, con la clase y el método donde está; `# …` marca lo que se omite porque sigue igual. El archivo completo, el que se copia, es el de `pasos\pasoN\`. Los archivos nuevos se muestran enteros.
- **Los diseños** (`.ui`) **no se copian: se hacen en Qt Designer**, con las tablas de cada paso. El `.ui` de `pasos\pasoN\` es el diseño tal como tiene que quedar: se abre en Qt Designer (*File > Open*) para compararlo con el propio.
- **El código generado** (`ui_bugtracker.py` y, desde el paso 4, `ui_dialogo.py`) **no se copia ni se edita**: lo crea `pyside6-uic` a partir del `.ui`. El de `pasos\pasoN\` sirve para compararlo.
- Los archivos **nuevos** que no son diseños (`buscador.py`, `test_buscador.py`, `README-buscador.md` y `pyproject.toml`) están **vacíos** en `pasos\`. Cuando el paso lo pide, se mueven a la carpeta del proyecto y se rellenan con el contenido de `pasos\pasoN\`.
- La aplicación se ejecuta siempre desde la carpeta del proyecto, con `python main.py`. Los archivos de `pasos\` no se ejecutan: solo se leen y se copian.
- `pytest.ini` le dice a pytest que no busque pruebas en `pasos\` (donde están, repetidas, las de cada paso) ni en `.venv\`: así `python -m pytest -v`, desde la carpeta del proyecto, pasa solo las pruebas del proyecto. No se toca.

### Cómo es cada paso

| Parte | Qué tiene |
|---|---|
| **Qué se consigue** | La funcionalidad nueva, en una frase |
| **Lo que hay que saber** | La teoría que hace falta para ella, breve, con el enlace al apartado de los apuntes que la amplía |
| **Qué hay que hacer** | Lo que se hace en Qt Designer, paso a paso, y qué archivos se copian de `pasos\pasoN\`, con lo que cambia en cada uno en un desplegable |
| **Qué cambia y por qué** | Una tabla con lo que había antes y lo que hay ahora, y el motivo de cada cambio |
| **Comprueba que…** | Lo que tiene que pasar al ejecutar la aplicación. No se pasa al paso siguiente hasta que se cumple |
| **Hazlo tú** | Un cambio pequeño que se hace **sin copiar**, con una pista. La solución está en un desplegable, para comprobarla después |

El cambio de cada «Hazlo tú» ya viene incluido en los archivos del paso siguiente: si estaba bien hecho, al copiarlos no cambia nada en esa parte.

Lo importante no es que la aplicación funcione, sino **saber dónde está cada cosa, para qué sirve y qué habría que tocar para cambiarla**. Por eso el código nuevo lleva sus comentarios y cada paso explica sus cambios: hay que leerlos, no solo copiarlos.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Evaluar y rediseñar](#parte-1--evaluar-y-rediseñar)
  - [E1 · La aplicación de partida](#e1--la-aplicación-de-partida)
  - [E2 · Evaluación heurística y auditoría de accesibilidad](#e2--evaluación-heurística-y-auditoría-de-accesibilidad)
  - [E3 · El rediseño](#e3--el-rediseño)
- [Parte 2 · La nueva interfaz con Qt Designer](#parte-2--la-nueva-interfaz-con-qt-designer)
  - [Paso 1 · La ventana en Qt Designer](#paso-1--la-ventana-en-qt-designer)
  - [Paso 2 · El teclado y los nombres accesibles](#paso-2--el-teclado-y-los-nombres-accesibles)
  - [Paso 3 · Menús, barra de herramientas y atajos](#paso-3--menús-barra-de-herramientas-y-atajos)
  - [Paso 4 · Un solo diálogo para crear y editar](#paso-4--un-solo-diálogo-para-crear-y-editar)
  - [Paso 5 · Buscar y ordenar: Model/View](#paso-5--buscar-y-ordenar-modelview)
- [Parte 3 · El Buscador](#parte-3--el-buscador)
  - [Paso 6 · El componente Buscador](#paso-6--el-componente-buscador)
  - [Paso 7 · El Buscador en Qt Designer](#paso-7--el-buscador-en-qt-designer)
  - [Paso 8 · Probar el Buscador con pytest-qt](#paso-8--probar-el-buscador-con-pytest-qt)
  - [Paso 9 · Recordar el tamaño y la última búsqueda](#paso-9--recordar-el-tamaño-y-la-última-búsqueda)
  - [Paso 10 · Documentar y empaquetar el Buscador](#paso-10--documentar-y-empaquetar-el-buscador)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Calificación](#calificación)

---

# Parte 1 · Evaluar y rediseñar

Antes de cambiar una aplicación que ya existe, hay que saber cómo está hecha, qué problemas tiene y cómo tendría que ser. Lo que se decide aquí se construye en las partes 2 y 3.

Cada paso de esta parte produce un documento, en una carpeta `diseno` dentro de la del proyecto: `E2-evaluacion.md`, el wireframe `bugtracker-wireframe.drawio` (con sus imágenes `.png`) y `E3-rediseno.md`.

## E1 · La aplicación de partida

**Qué se consigue.** La aplicación de partida instalada y funcionando, y lo que hace falta para leerla: sus capas, quién usa a quién y la interfaz de cada módulo.

**Lo que hay que saber.**

- **Entorno virtual y `requirements.txt`.** El entorno virtual, `.venv`, es una carpeta del proyecto con su propio Python y sus librerías; se crea una vez y se activa en cada terminal nueva. `requirements.txt` dice qué librerías instalar, con la versión con la que está probado el proyecto (el `*` acepta sus correcciones): **PySide6-Essentials**, para las ventanas y Qt Designer; **pytest** y **pytest-qt**, para las pruebas del paso 8; y **build**, para empaquetar en el paso 10. [UD2, apartado 1](../../UD2-pyside6-y-qt-designer/apuntes.md#1-herramientas-y-librerías).
- **Las capas.** La **presentación** es lo que se ve y lo que hace la ventana: `main.py` (la clase de la ventana y su lógica), `bugtracker.ui` y su código generado, `ui_bugtracker.py` (el diseño de la ventana), y `dialogo.py` (el diálogo). Los **datos**, dónde y cómo se guardan: `bd.py` y la base de datos, `bugtracker.db`. La **regla de separación**: `main.py` nunca tiene SQL (*Structured Query Language*, el lenguaje de las bases de datos) y `bd.py` nunca usa Qt. [UD2, apartado 17](../../UD2-pyside6-y-qt-designer/apuntes.md#17-una-aplicación-por-capas-quién-importa-a-quién-y-la-interfaz-de-un-módulo).
- **El diseño y su código.** Qt Designer guarda el diseño en `bugtracker.ui`, un archivo XML (*Extensible Markup Language*, texto con etiquetas) que Python no ejecuta; `pyside6-uic` lo convierte en `ui_bugtracker.py`, y `main.py` lo carga con `setupUi`. [UD2, apartado 2](../../UD2-pyside6-y-qt-designer/apuntes.md#2-del-diseño-al-código).
- **La interfaz de un módulo** es lo que hay que saber para usarlo sin leer cómo está hecho: qué funciones o clases tiene, qué reciben, qué devuelven y qué puede fallar. Se documenta con *docstrings*, y `help()` los muestra. [UD2, apartado 17](../../UD2-pyside6-y-qt-designer/apuntes.md#17-una-aplicación-por-capas-quién-importa-a-quién-y-la-interfaz-de-un-módulo).

**Qué hay que hacer.** Hace falta tener instalados Python 3.12 y VS Code, con la extensión **Python** de Microsoft, como en `listareas`.

1. Descarga [`bugtracker-plantilla.zip`](bugtracker-plantilla.zip) en la carpeta *Descargas*. Abre una terminal **PowerShell** (menú Inicio → «Terminal») y escribe, una línea cada vez:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di
   Expand-Archive $HOME\Downloads\bugtracker-plantilla.zip -DestinationPath C:\dam\di
   cd C:\dam\di\bugtracker
   code .
   ```

   | Orden | Qué hace |
   |---|---|
   | `New-Item -ItemType Directory -Force C:\dam\di` | Crea la carpeta `C:\dam\di`, si no existe: una ruta corta y fuera de OneDrive, donde la instalación de PySide6 no falla |
   | `Expand-Archive … -DestinationPath C:\dam\di` | Descomprime la plantilla: aparece `C:\dam\di\bugtracker` |
   | `cd C:\dam\di\bugtracker` | La terminal pasa a trabajar en la carpeta del proyecto |
   | `code .` | Abre VS Code en esa carpeta. Si pregunta si confías en los autores, *Yes, I trust the authors* |

2. En VS Code, abre su terminal (*Terminal > New Terminal*, `Ctrl + ñ`), que es PowerShell y ya está en la carpeta del proyecto, y escribe, una línea cada vez:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   La línea pasa a empezar por `(.venv)`, y la instalación tarda unos minutos. Si al activar sale «la ejecución de scripts está deshabilitada en este sistema», se permite una sola vez, solo para tu usuario, y se vuelve a activar:

   ```powershell
   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
   .venv\Scripts\Activate.ps1
   ```

3. Elige el intérprete del entorno: `Ctrl + Mayús + P` → «Python: Select Interpreter» → el que tiene `.venv` en su ruta.
4. Crea la base de datos con las cinco incidencias de ejemplo (**una sola vez**: cada vez que se ejecuta, añade otras cinco) y arranca la aplicación:

   ```powershell
   python datos_ejemplo.py
   python main.py
   ```

5. **Úsala antes de leerla.** Haz esto, en orden, y fíjate en lo que pasa:

   | Nº | Qué se hace | Qué pasa |
   |---|---|---|
   | 1 | Clic en una fila de la tabla | El formulario de arriba se rellena con sus datos y se activan «Modificar» y «Eliminar» |
   | 2 | Cambia su estado a «Resuelta» y pulsa «Modificar» | La tabla cambia, la barra de estado dice «Incidencia modificada» y el formulario se vacía |
   | 3 | «Limpiar», escribe un título y pulsa «Añadir» | Se añade una incidencia. Sin título, sale un aviso |
   | 4 | «Nueva…» | Se abre un **diálogo** con los mismos campos. Prueba a aceptarlo sin título |
   | 5 | Selecciona una fila y pulsa «Eliminar» | Pide confirmación antes de borrar |
   | 6 | Cierra y vuelve a ejecutar `python main.py` | Los cambios siguen ahí: están en `bugtracker.db` |

6. **Léela por capas.** Abre cada archivo en VS Code y busca lo que dice esta tabla:

   | Archivo | Qué tiene | Para qué sirve |
   |---|---|---|
   | `main.py` | La clase `VentanaPrincipal` y el bloque `if __name__ == "__main__":` | El programa principal: crea la ventana, conecta cada botón con su método y usa los demás módulos |
   | `bugtracker.ui` | XML con el diseño de la ventana | Lo abre y lo cambia Qt Designer |
   | `ui_bugtracker.py` | La clase `Ui_VentanaPrincipal`, con el método `setupUi` | `bugtracker.ui` traducido a Python. No se edita a mano: se vuelve a generar |
   | `dialogo.py` | La clase `DialogoIncidencia` | El diálogo «Nueva incidencia», hecho en código |
   | `bd.py` | Las funciones `conectar`, `crear_bd`, `obtener_incidencias`, `obtener_incidencia`, `insertar_incidencia`, `actualizar_incidencia` y `eliminar_incidencia` | Todo el SQL. No usa nada de Qt |
   | `datos_ejemplo.py` | Una lista de cinco incidencias | Las mete en la base de datos para probar |

   Quién usa a quién se ve en los `import` del principio de cada archivo:

   ```
    main.py ──── importa ────► ui_bugtracker.py ◄──── se genera de ──── bugtracker.ui
    main.py ──── importa ────► dialogo.py
    main.py ──── importa ────► bd.py ──── crea, lee y escribe ────► bugtracker.db
    datos_ejemplo.py ─ importa ─► bd.py
   ```

7. **La interfaz de `bd.py` y de `dialogo.py`.** Para usarlos, `main.py` solo necesita esto:

   | Qué | Qué recibe | Qué devuelve |
   |---|---|---|
   | `bd.crear_bd()` | Nada | Nada: crea la tabla `incidencias` si no existe |
   | `bd.obtener_incidencias()` | Nada | Una lista con todas las incidencias, por orden de `id`. Cada una se lee por el nombre del campo: `incidencia["titulo"]` |
   | `bd.obtener_incidencia(id_incidencia)` | El `id` | Esa incidencia, o `None` si no existe |
   | `bd.insertar_incidencia(titulo, tipo, prioridad, estado, descripcion)` | Los cinco datos, en ese orden | Nada |
   | `bd.actualizar_incidencia(id_incidencia, titulo, tipo, prioridad, estado, descripcion)` | El `id` y los cinco datos | Nada |
   | `bd.eliminar_incidencia(id_incidencia)` | El `id` | Nada |
   | `DialogoIncidencia(parent, incidencia)` | La ventana que lo abre y, para editar, una incidencia | El diálogo |
   | `dialogo.exec()` | Nada | Verdadero si se acepta y falso si se cancela |
   | `dialogo.datos()` | Nada | Los cinco datos, en el orden de `insertar_incidencia` |

   Cualquier función de `bd.py` puede fallar con `sqlite3.Error`. `bd.py` no muestra mensajes, porque no usa Qt: por eso en `main.py` cada llamada a `bd` va dentro de un `try`, y el `except` avisa con un `QMessageBox`.

8. **La interfaz, desde Python.** En la terminal, `python` abre el intérprete, que ejecuta cada línea al pulsar Intro (la línea empieza por `>>>`). Escribe, una por una:

   ```python
   import bd
   help(bd)
   bd.obtener_incidencia(2)["estado"]
   print(bd.obtener_incidencia(99))
   exit()
   ```

   En la ayuda, `Espacio` avanza y `q` sale. `help(bd)` enseña las funciones, pero casi ninguna explica qué hace: `bd.py` documenta poco su interfaz. Después salen el estado de la incidencia 2 y `None`, porque no hay ninguna con `id` 99. `exit()` vuelve a PowerShell.

**Comprueba que…**

- `pip list` muestra `PySide6-Essentials` 6.12, `pytest` 9.2, `pytest-qt` 4.5 y `build` 1.6.
- `python main.py` abre el `bugtracker` con las cinco incidencias, y has hecho las seis pruebas del punto 5.
- Sabes decir, sin mirar, qué archivo hay que tocar para cambiar una consulta SQL (`bd.py`), qué archivo no se edita nunca a mano (`ui_bugtracker.py`) y cómo sabe `main.py` si en el diálogo se pulsó «OK» o «Cancel» (`exec()` devuelve verdadero o falso).

**Hazlo tú.** Sin ejecutar nada, apunta qué archivos habría que tocar para: **a)** cambiar el texto del botón «Añadir»; **b)** que haya un estado nuevo, «Cerrada»; **c)** guardar también la fecha de cada incidencia. Después, compruébalo buscando en todos los archivos con `Ctrl + Mayús + F` en VS Code (por ejemplo, busca `Resuelta`).

*Pista:* sigue los datos por las capas: dónde se ven, dónde se escriben y dónde se guardan.

<details>
<summary>Solución</summary>

| Cambio | Archivos | Por qué |
|---|---|---|
| a) El texto de «Añadir» | `bugtracker.ui`, en Qt Designer, y volver a generar `ui_bugtracker.py` | El texto es parte del diseño. Si se cambiara en `ui_bugtracker.py`, se perdería al regenerarlo |
| b) El estado «Cerrada» | `bugtracker.ui` (la lista desplegable del estado) y `dialogo.py` (la lista `ESTADOS`) | **Los estados están escritos dos veces**, una en el formulario y otra en el diálogo: es fácil cambiar uno y olvidar el otro. `bd.py` no cambia: el estado es un texto cualquiera |
| c) La fecha | `bd.py` (la columna y las consultas), `bugtracker.ui` (un campo), `main.py` (leer el campo, rellenarlo y la columna de la tabla) y `dialogo.py` (otro campo) | Un dato nuevo atraviesa todas las capas. Además, `CREATE TABLE IF NOT EXISTS` no cambia una tabla que ya existe: habría que borrar `bugtracker.db` |

Lo de b) y c) es el primer problema de diseño de la aplicación: el formulario de la ventana y el diálogo hacen lo mismo, por duplicado. Se analiza en E2.

</details>

## E2 · Evaluación heurística y auditoría de accesibilidad

**Qué se consigue.** `E2-evaluacion.md`: la aplicación de partida revisada con las diez heurísticas de Nielsen y con una auditoría de accesibilidad, con cada problema y su mejora.

**Lo que hay que saber.**

- Una **evaluación heurística** recorre la interfaz con las diez heurísticas de Nielsen y apunta, de cada problema, qué pasa, dónde, qué heurística incumple, cómo de grave es y cómo se arreglaría. [UD1, apartado 2](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen) y [apartado 7](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#7-evaluar-la-usabilidad-y-la-accesibilidad).
- Una **auditoría de accesibilidad** combina herramientas automáticas con una **revisión manual**: las herramientas no lo detectan todo. En una aplicación de escritorio, la revisión manual es usarla entera **solo con el teclado**, y la herramienta, **Accessibility Insights for Windows**. [Accessibility Insights for Windows, paso a paso](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#6-accessibility-insights-for-windows-paso-a-paso).
- **Qué se mira**, según las pautas **WCAG** (*Web Content Accessibility Guidelines*): el **contraste** del texto con su fondo, al menos 4,5:1 (nivel AA); que **todo se pueda hacer con el teclado**, con un orden de tabulación lógico, atajos con `Alt` en las etiquetas (que llevan a su *buddy*) y sin que `Tab` se quede atrapado en un campo; y que cada control tenga un **nombre accesible**, el que lee el lector de pantalla. [UD1, apartado 3](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad) y [UD2, apartado 14](../../UD2-pyside6-y-qt-designer/apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).

**Qué hay que hacer.**

1. Crea la carpeta `diseno` dentro de la del proyecto y, en ella, el archivo `E2-evaluacion.md`.
2. **La evaluación heurística.** Con el ratón, haz en la aplicación estas tareas: crear una incidencia con el formulario y otra con «Nueva…», las dos primero sin título; modificar una; eliminar otra. Copia la tabla y rellénala: en cada fila, lo que has visto en el `bugtracker` (algo concreto, no «bien» o «mal»), si cumple la heurística y, si no, la mejora.

   | Heurística | Qué se ve en el `bugtracker` | ¿Cumple? | Mejora |
   |---|---|---|---|
   | 1. Visibilidad del estado del sistema | | | |
   | 2. Relación con el mundo real | | | |
   | 3. Control y libertad | | | |
   | 4. Coherencia y estándares | | | |
   | 5. Prevención de errores | | | |
   | 6. Reconocer mejor que recordar | | | |
   | 7. Flexibilidad y eficiencia de uso | | | |
   | 8. Diseño estético y minimalista | | | |
   | 9. Ayudar a reconocer y corregir errores | | | |
   | 10. Ayuda y documentación | | | |

3. **La revisión con el teclado.** Sin tocar el ratón, intenta crear una incidencia con el formulario, seleccionar otra en la tabla y eliminarla. Apunta: por dónde pasa `Tab` y en qué orden, si `Alt` más alguna letra lleva a algún sitio, si `Tab` sale de «Descripción» y de la tabla, y si se ve siempre qué control tiene el foco.
4. **Accessibility Insights for Windows.** Descárgalo de [accessibilityinsights.io](https://accessibilityinsights.io/downloads/) (la versión para Windows), instálalo y ábrelo con el `bugtracker` abierto.
   - En **Live Inspect**, pasa el ratón por encima del campo del título, de una lista desplegable y de la tabla, y mira su propiedad **Name**.
   - En **FastPass**, elige la ventana del `bugtracker` y lanza las comprobaciones automáticas. Apunta las reglas que no se cumplen.
   - En **Color Contrast**, con el cuentagotas, elige el texto gris de ayuda («Haz clic en una incidencia…») y el fondo de la ventana.
5. Apunta los problemas de accesibilidad de los puntos 3 y 4 en otra tabla:

   | Nº | Problema | Cómo se ha detectado | A quién afecta | Corrección |
   |---|---|---|---|---|
   | AC1 | | | | |

**Comprueba que…** la tabla de heurísticas tiene las diez filas, cada una con algo concreto que se ha visto, y la de accesibilidad tiene al menos cinco problemas, cada uno con cómo se ha detectado (teclado, Live Inspect, FastPass o Color Contrast), a quién afecta y su corrección. Cuando la tengas, compárala con esta:

<details>
<summary>Problemas que tiene la aplicación de partida</summary>

| Problema | Heurística o criterio |
|---|---|
| Hay **dos formas de crear una incidencia**, el formulario y «Nueva…», con reglas distintas: el formulario exige el título; el diálogo dice «(obligatorio)», pero guarda una incidencia sin título | 4. Coherencia, 5. Prevención de errores |
| Los estados, los tipos y las prioridades están escritos dos veces, en el formulario y en el diálogo | 4. Coherencia (y un problema de mantenimiento) |
| Después de «Modificar», el formulario se vacía y la fila deja de estar seleccionada: parece que se han perdido los datos | 1. Visibilidad del estado |
| La confirmación de borrar no dice qué incidencia se va a borrar; sus botones dicen «Yes» y «No», en inglés, e Intro responde «Yes» | 5. Prevención de errores, 2. Relación con el mundo real |
| No hay menús, ni atajos (`Ctrl + N`, `Supr`), ni se puede buscar u ordenar | 7. Flexibilidad y eficiencia, 4. Estándares |
| «Limpiar» no dice qué limpia; los botones no tienen ayuda (*tooltip*) | 2. Relación con el mundo real, 10. Ayuda |
| Las etiquetas no tienen atajo (`Alt` + letra) ni *buddy* | Teclado |
| `Tab` escribe un tabulador en «Descripción» y no sale del campo; en la tabla, `Tab` va de celda en celda; y la tabla es la última del orden de tabulación | Teclado |
| Los campos del formulario y la tabla no tienen nombre accesible: en Live Inspect, **Name** sale vacío (los del diálogo sí lo tienen, porque sus etiquetas tienen *buddy*) | Nombres accesibles |
| El texto gris de ayuda tiene un contraste de unos 2,3:1 con el fondo | Contraste (AA pide 4,5:1) |
| Bien: la barra de estado dice qué ha pasado («Incidencia añadida»), y el aviso de título vacío lleva el foco al campo | 1 y 9 se cumplen en parte |

</details>

**Hazlo tú.** El texto de ayuda es `#a0a0a0` sobre un fondo de ventana muy parecido a `#f0f0f0`. Con el [comprobador de contraste de WebAIM](https://webaim.org/resources/contrastchecker/), calcula su contraste y busca un gris que cumpla el AA (4,5:1) sobre ese fondo. Prueba también `#767676`, un gris que se recomienda a menudo «porque cumple sobre blanco».

<details>
<summary>Solución</summary>

| Texto | Sobre `#f0f0f0` | Sobre blanco | ¿AA sobre la ventana? |
|---|---|---|---|
| `#a0a0a0` | 2,29:1 | 2,61:1 | No |
| `#767676` | 3,99:1 | 4,54:1 | **No**: cumple sobre blanco, pero no sobre el gris de la ventana |
| `#595959` | 6,15:1 | 7,00:1 | Sí |

El contraste se calcula siempre con el **fondo real**. Con `#595959` el texto sigue siendo gris y se lee bien. En el rediseño, además, el texto de ayuda deja de hacer falta: la ventana dice lo mismo con los menús, los atajos y los *tooltips*.

</details>

## E3 · El rediseño

**Qué se consigue.** El wireframe del `bugtracker` nuevo (la ventana principal y el diálogo) y la lista de cambios, ordenada por prioridad y con el paso en el que se hace cada uno.

**Lo que hay que saber.**

- **Rediseñar** es analizar (E2), **priorizar** los problemas por gravedad (¿impide terminar la tarea?), frecuencia y a cuántas personas afectan, dibujar la versión nueva y **justificar** cada cambio con el problema que resuelve. [Del análisis al rediseño](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#3-del-análisis-al-rediseño).
- **Lista y diálogo.** Es el diseño habitual en las aplicaciones de gestión: la ventana principal enseña **solo la lista**, con su menú y su barra de herramientas, y todo lo que se escribe pasa por **un único diálogo**, que sale vacío para crear y relleno para editar. Una sola forma de hacer cada cosa (coherencia) y una sola validación (prevención de errores).
- **Wireframe:** la estructura de cada pantalla, sin colores ni fuentes. [Del boceto al prototipo](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#1-del-boceto-al-prototipo). Cada orden, en el menú, en la barra y con su atajo habitual: [UD1, apartado 6](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#6-menús-barras-de-herramientas-y-atajos). El control adecuado para cada dato: [UD1, apartado 5](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#5-distribuir-los-controles-elegirlos-y-darles-aspecto).

| Dato | Control | Por qué |
|---|---|---|
| Las incidencias | Una tabla, una fila por incidencia | Muchos registros con los mismos campos, que se comparan y se ordenan |
| El texto que se busca | Un campo de una línea, con su etiqueta y un botón para borrarlo | Un texto corto; borrarlo de una vez es control y libertad |
| El título | Un campo de una línea, de 100 caracteres como máximo | Un texto corto; mejor impedir uno larguísimo que avisar después |
| Tipo, prioridad y estado | Listas desplegables | Uno entre pocos valores fijos: no se puede escribir uno que no existe |
| La descripción | Un campo de varias líneas | Un texto largo |

**Qué hay que hacer.**

1. En [app.diagrams.net](https://app.diagrams.net), guardando en **Este dispositivo**, crea `bugtracker-wireframe.drawio` en la carpeta `diseno`, con la biblioteca **Mockups** activada (*+ Más formas*).
2. **Página 1, la ventana principal**, de arriba abajo: el título «bugtracker»; la barra de menús (*Archivo* y *Editar*); la barra de herramientas con «Nueva incidencia», «Editar incidencia» y «Eliminar incidencia»; una fila con la etiqueta «Buscar:», el campo y el botón «Limpiar»; la etiqueta «Incidencias:»; la tabla, con las columnas Título, Tipo, Prioridad y Estado y tres filas de ejemplo; y la barra de estado, con un mensaje («Incidencia añadida»). En una nota, al lado: *Archivo* → *Nueva incidencia…* (`Ctrl + N`) y *Salir* (`Ctrl + Q`); *Editar* → *Editar incidencia…* (`F2`, o doble clic en la fila) y *Eliminar incidencia* (`Supr`).
3. **Página 2, el diálogo**: el título «Nueva incidencia» (y, en una nota, «Editar incidencia» cuando sale relleno); las etiquetas «Título (obligatorio):», «Tipo:», «Prioridad:», «Estado:» y «Descripción:», cada una con su control; y «Aceptar» y «Cancelar», abajo a la derecha.
4. Exporta cada página como imagen PNG (*Portable Network Graphics*), con *Archivo > Exportar como > PNG*: `bugtracker-wireframe.png` y `bugtracker-dialogo.png`.
5. Crea `E3-rediseno.md` en `diseno` y copia esta tabla, que es el plan de las partes 2 y 3. Rellena las columnas «Problema de E2 que resuelve» (con el número o la heurística de tu evaluación) y «Prioridad» (alta, media o baja, según la gravedad, la frecuencia y a cuántas personas afecta):

   | Nº | Cambio | Problema de E2 que resuelve | Prioridad | Paso |
   |---|---|---|---|---|
   | C1 | Una ventana con solo la tabla; fuera el formulario, sus botones y el texto gris de ayuda | | | 1 |
   | C2 | Etiquetas con atajo y *buddy*, orden de tabulación, `Tab` sale de la tabla, nombres accesibles | | | 2 |
   | C3 | Menús *Archivo* y *Editar*, barra de herramientas y atajos (`Ctrl + N`, `F2`, `Supr`, `Ctrl + Q`) | | | 3 |
   | C4 | La confirmación de borrar, con el título de la incidencia, «No» por defecto y en español | | | 3 |
   | C5 | Un solo diálogo, para crear y para editar, que no acepta un título vacío | | | 4 |
   | C6 | Buscar y ordenar la tabla | | | 5 |
   | C7 | El Buscador, con su botón «Limpiar» | | | 6 y 7 |
   | C8 | Al volver a abrir, el mismo tamaño y la última búsqueda | | | 9 |

**Comprueba que…** el wireframe tiene las dos páginas con todo lo de los puntos 2 y 3, sin colores; cada orden del menú está también en la barra (salvo *Salir*) y tiene su atajo; «Nueva incidencia…» y «Editar incidencia…» llevan puntos suspensivos, porque abren un diálogo; y `E3-rediseno.md` tiene los ocho cambios con su problema y su prioridad.

**Hazlo tú.** Añade una tercera página con el **mensaje de confirmación** de eliminar: su título, su texto y sus botones. Decide qué botón está elegido por defecto y apúntalo.

<details>
<summary>Solución</summary>

El título «Eliminar incidencia», un icono de pregunta, el texto «¿Eliminar la incidencia «Exportar a CSV»?» (con el título de la incidencia, para ver qué se va a borrar; CSV (*Comma-Separated Values*, un archivo de texto con los valores separados por comas)) y los botones «Sí» y «No». El botón por defecto es **«No»**: si alguien pulsa Intro sin leer, no se borra nada (prevención de errores). Es lo que se construye en el paso 3.

</details>

---

# Parte 2 · La nueva interfaz con Qt Designer

La aplicación de partida se rehace siguiendo el wireframe de E3, esta vez dibujando la interfaz en **Qt Designer** en lugar de escribirla en código, como en `listareas`. `bd.py` y los datos no cambian en todo el proyecto: es la ventaja de la separación en capas.

## Paso 1 · La ventana en Qt Designer

**Qué se consigue.** La ventana nueva, dibujada en Qt Designer partiendo de una vacía: arriba, la fila para buscar; debajo, la tabla de incidencias. Desaparecen el formulario, sus botones y el texto gris de ayuda (cambio C1 de E3). Todavía solo se ven las incidencias: las órdenes llegan en el paso 3.

**Lo que hay que saber.**

- **Del diseño al código.** Qt Designer guarda el diseño en `bugtracker.ui`; `pyside6-uic bugtracker.ui -o ui_bugtracker.py` lo convierte en una clase de Python, `Ui_VentanaPrincipal`; y `main.py` la usa con `self.ui.setupUi(self)`, que crea cada control en `self.ui` con su `objectName`: `self.ui.tblIncidencias`. [UD2, apartado 2](../../UD2-pyside6-y-qt-designer/apuntes.md#2-del-diseño-al-código).
- **El ciclo de Designer.** La aplicación no lee el `.ui`, sino `ui_bugtracker.py`. Después de **cada** cambio en Designer: guardar (`Ctrl + S`), **regenerar** con `pyside6-uic` y volver a ejecutar. `ui_bugtracker.py` no se edita nunca a mano: se sobrescribe entero cada vez que se regenera, y lo escrito se perdería.
- **Las zonas de Designer**, los **layouts** y la **convención de nombres** (un prefijo que dice qué es cada control: `lbl`, `txt`, `tbl`…): [UD2, apartado 18](../../UD2-pyside6-y-qt-designer/apuntes.md#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones) y [apartado 3](../../UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts). Sin un layout en la ventana, los controles no se adaptan a su tamaño.
- **`QTableWidget`** es una tabla que guarda los datos dentro, celda a celda (`setItem`). En el paso 5 se cambia por Model/View. [UD2, apartado 8](../../UD2-pyside6-y-qt-designer/apuntes.md#8-modelview).

![Qt Designer con otro diseño del bugtracker abierto: a la izquierda, Widget Box; en el centro, la ventana que se diseña; a la derecha, Object Inspector, Property Editor y Action Editor](img/qt-designer.png)

*Qt Designer, con otro diseño del `bugtracker` abierto. A la izquierda, **Widget Box**; en el centro, la ventana; a la derecha, **Object Inspector**, **Property Editor** y, abajo, **Action Editor**.*

**Qué hay que hacer.**

1. **Abre Qt Designer**, en la terminal de VS Code, con el entorno activado:

   ```powershell
   Start-Process .venv\Scripts\pyside6-designer.exe -WindowStyle Hidden
   ```

   `Start-Process` lo abre aparte, y la terminal queda libre; `-WindowStyle Hidden` evita que se abra también una terminal vacía.

   Si Windows lo bloquea con «Una directiva de Control de aplicaciones bloqueó este archivo», es que tiene activado un control de aplicaciones (como *Smart App Control*) que solo deja abrir programas firmados. `.venv\Scripts\pyside6-designer.exe` y `.venv\Scripts\pyside6-uic.exe` son accesos directos que crea `pip` al instalar PySide6 y no están firmados; los programas de verdad, firmados por The Qt Company, están en `.venv\Lib\site-packages\PySide6`. En ese caso, durante todo el proyecto, Designer se abre con la primera orden y el código se genera con la segunda, cambiando en ella los nombres cuando sea `dialogo.ui` (el `&` hace falta porque la ruta va entre comillas):

   ```powershell
   & ".venv\Lib\site-packages\PySide6\designer.exe"
   & ".venv\Lib\site-packages\PySide6\uic.exe" -g python bugtracker.ui -o ui_bugtracker.py
   ```

2. En **New Form**, elige **Main Window** y pulsa **Create**: una ventana vacía, con su barra de menús (*Type Here*) y su barra de estado.
3. **Los controles.** Desde **Widget Box**, arrastra a la ventana, de arriba abajo:
   - un **Label** (*Display Widgets*) y, a su derecha, un **Line Edit** (*Input Widgets*);
   - debajo, otro **Label**;
   - debajo, un **Table Widget** (*Item Widgets*).
4. **Los layouts.** Selecciona el primer Label y el Line Edit (clic en uno y `Ctrl` + clic en el otro) → clic derecho → *Lay out* → **Lay Out Horizontally**. Después, haz clic en una zona vacía de la ventana → clic derecho → *Lay out* → **Lay Out Vertically**. Los controles ocupan ya toda la ventana.
5. **Las columnas de la tabla.** Doble clic en la tabla → pestaña *Columns* → con el botón **+**, cinco columnas, con estos textos: `ID`, `Título`, `Tipo`, `Prioridad` y `Estado`. **OK**.
6. **Nombres y propiedades.** Selecciona cada control (en la ventana o en el *Object Inspector*) y cambia, en el *Property Editor*, estas propiedades (el filtro de arriba ayuda a encontrarlas; para cambiar un valor, doble clic):

   | Control | `objectName` | Otras propiedades |
   |---|---|---|
   | La ventana (`MainWindow`) | `VentanaPrincipal` | `windowTitle`: `bugtracker`; `geometry`: ancho 760 y alto 520 |
   | Primer Label | `lblBuscar` | `text`: `Buscar:` |
   | Line Edit | `txtBuscar` | — |
   | Segundo Label | `lblIncidencias` | `text`: `Incidencias:` |
   | Table Widget | `tblIncidencias` | `editTriggers`: todas sin marcar (`NoEditTriggers`), para que no se escriba en las celdas; `selectionMode`: `SingleSelection`; `selectionBehavior`: `SelectRows`, para que se seleccione la fila entera |

7. Mira cómo queda: *Form* → **Preview** (`Ctrl + R`). Cierra la vista previa.
8. **Guarda** con *File* → **Save As…**, en la carpeta del proyecto, con el nombre `bugtracker.ui`. Ya existe el de la aplicación de partida: di que sí, que lo sustituya. Deja Designer abierto.
9. **Genera el código**, en la terminal:

   ```powershell
   pyside6-uic bugtracker.ui -o ui_bugtracker.py
   ```

   Si va bien, no dice nada. `ui_bugtracker.py` ha cambiado entero.
10. **El código de la ventana.** El `main.py` de partida usaba el formulario, que ya no existe. Copia `pasos\paso1\main.py` en `main.py` y ejecuta `python main.py`.

<details>
<summary><code>pasos\paso1\main.py</code>: lo que cambia</summary>

```python
"""bugtracker: gestión de incidencias con SQLite.

La ventana principal y su lógica. El diseño de la ventana está en bugtracker.ui (Qt Designer).
Regla de separación: main.py nunca contiene SQL y bd.py nunca usa widgets de Qt.
"""
# …
class VentanaPrincipal(QMainWindow):
    """La ventana principal: la lista de incidencias."""

    def __init__(self):
        # Primero, el constructor de QMainWindow: crea la ventana de Qt
        super().__init__()
        # El diseño de Qt Designer: setupUi crea en self.ui cada control, con su objectName
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)

        # Las incidencias guardadas, al abrir
        self.cargar_incidencias()

    def cargar_incidencias(self):
        # Las filas las da bd.py; si la base de datos falla, se avisa y no se sigue
        try:
        # …
        # La tabla se vacía y se vuelve a llenar, una fila por incidencia y una celda por dato
        tabla = self.ui.tblIncidencias
            # …
            tabla.setItem(fila, 4, QTableWidgetItem(incidencia["estado"]))
        # El ID no se enseña, pero sigue en la tabla: identifica cada incidencia
        tabla.setColumnHidden(0, True)


if __name__ == "__main__":
    # La aplicación de Qt: solo una, y antes que cualquier ventana
    app = QApplication(sys.argv)
    # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
    try:
    # …
    ventana.show()
    # El bucle de eventos: espera clics y teclas hasta que se cierra la ventana
    sys.exit(app.exec())
```

</details>

**Qué hace cada pieza del código generado.** Abre `ui_bugtracker.py` y busca:

| Pieza | Qué hace |
|---|---|
| `class Ui_VentanaPrincipal(object):` | La clase que ha generado `pyside6-uic`. El nombre sale del `objectName` de la ventana |
| `def setupUi(self, VentanaPrincipal):` | Crea cada control con su padre (`QLabel(self.centralwidget)`), le pone su `objectName`, lo mete en su layout (`self.verticalLayout.addWidget(…)`) y pone el widget central, la barra de menús y la de estado |
| `self.tblIncidencias.setEditTriggers(…)` | Las propiedades que se cambiaron en Designer, cada una con su método |
| `def retranslateUi(self, VentanaPrincipal):` | Pone los textos (el título de la ventana, las etiquetas, las cabeceras de las columnas). Va aparte para poder cambiar de idioma |
| `self.ui.setupUi(self)`, en `main.py` | Llama a lo anterior: desde ahí, `self.ui.lblBuscar`, `self.ui.tblIncidencias`… existen |

**Qué cambia y por qué**

| Archivo | Antes (aplicación de partida) | Ahora (paso 1) | Por qué |
|---|---|---|---|
| `bugtracker.ui` | El formulario, cinco botones, el texto gris y la tabla | La fila para buscar, la etiqueta y la tabla, con dos layouts | Lista y diálogo: la ventana solo enseña la lista (C1) |
| `ui_bugtracker.py` | El código del diseño de partida | El del diseño nuevo | Se regenera con cada cambio del `.ui` |
| `main.py` | `anadir_…`, `modificar_…`, `limpiar_formulario`, `cargar_seleccion`… | Solo `cargar_incidencias`, con comentarios | Los métodos del formulario ya no tienen controles; las órdenes vuelven, con acciones, en el paso 3 |
| `dialogo.py` y `bd.py` | — | Sin cambios; `dialogo.py`, sin usar hasta el paso 3 | Lo que no es la ventana no cambia |

**Comprueba que…**

- El *Object Inspector* muestra este árbol (los layouts salen con el nombre que les pone Designer):

  ```
  VentanaPrincipal        QMainWindow
  ├── centralwidget       QWidget
  │   ├── lblBuscar       QLabel
  │   ├── txtBuscar       QLineEdit
  │   ├── lblIncidencias  QLabel
  │   └── tblIncidencias  QTableWidget
  ├── menubar             QMenuBar
  └── statusbar           QStatusBar
  ```

- `python main.py` abre la ventana «bugtracker» con las incidencias en la tabla, sin la columna ID (el identificador). Al hacerla más grande, la tabla crece con ella.
- Al escribir en «Buscar:» no pasa nada todavía: se conecta en el paso 5.
- Tu diseño se parece a `pasos\paso1\bugtracker.ui` (ábrelo en Designer con *File* → *Open*), y tu `ui_bugtracker.py` tiene los mismos `objectName` que `pasos\paso1\ui_bugtracker.py`.

**Si no ves el cambio**

| Qué pasa | Por qué | Qué hacer |
|---|---|---|
| El título de Designer tiene un `*` | No has guardado | `Ctrl + S` en Designer |
| `python main.py` abre la ventana de partida, con el formulario (la captura de debajo) | No has regenerado, o lo hiciste en otra carpeta | Comprueba que la terminal está en la carpeta del proyecto y repite el punto 9. `dir ui_bugtracker.py` muestra en `LastWriteTime` la hora en que se generó |
| La aplicación seguía abierta | No se recarga sola | Ciérrala y vuelve a ejecutar `python main.py` |
| Cambiaste algo escribiendo en `ui_bugtracker.py` | Se sobrescribe cada vez que regeneras | Los cambios de la interfaz se hacen siempre en Designer |
| `AttributeError: 'Ui_VentanaPrincipal' object has no attribute 'tblIncidencias'` | El `objectName` de un control no es el que usa `main.py`: aquí, la tabla se quedó con el nombre que le pone Designer, `tableWidget` | Pon en Designer el `objectName` de la tabla del punto 6, guarda y regenera |
| Junto a Designer se abre una terminal vacía | Falta `-WindowStyle Hidden` en el punto 1 | Cierra Designer y esa terminal, y vuelve a abrirlo con la orden completa del punto 1 |

![La aplicación sin regenerar: sigue la ventana de partida, con el formulario, los botones y el texto gris encima de la tabla](img/sin-regenerar.png)

*Sin regenerar, `main.py` usa el `ui_bugtracker.py` antiguo: sale la ventana de partida, con el formulario, aunque `bugtracker.ui` ya tenga el diseño nuevo.*

**Hazlo tú.** Haz, **en Qt Designer**, que la ventana no se pueda hacer más pequeña de 480 × 320 píxeles. Después, regenera el código y busca en `ui_bugtracker.py` la línea que lo hace.

*Pista:* es una propiedad de la ventana, en el grupo `QWidget` del *Property Editor*. ¿Qué pasa si te olvidas de regenerar?

<details>
<summary>Solución</summary>

Con la ventana seleccionada, la propiedad `minimumSize`: ancho 480 y alto 320. Guarda, regenera, y en `setupUi` aparece:

```python
        VentanaPrincipal.setMinimumSize(QSize(480, 320))
```

Si no se regenera, la aplicación sigue igual: lee `ui_bugtracker.py`, no `bugtracker.ui`.

</details>

## Paso 2 · El teclado y los nombres accesibles

**Qué se consigue.** Todo lo de la ventana se alcanza con el teclado, y cada control tiene un nombre para el lector de pantalla (cambio C2). Solo cambia el diseño: `main.py` no se toca.

**Lo que hay que saber.**

- **Atajos y buddies.** La `&` de una etiqueta subraya la letra que va detrás, y `Alt` más esa letra lleva el foco a su ***buddy***, el control unido a ella. Además, el lector de pantalla usa el texto de la etiqueta como nombre de su *buddy*. En Designer se unen en el modo *Edit Buddies*. [UD2, apartado 18](../../UD2-pyside6-y-qt-designer/apuntes.md#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones) y [UD2, apartado 14](../../UD2-pyside6-y-qt-designer/apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).
- **El orden de tabulación** es el camino que sigue `Tab`, y se fija en el modo *Edit Tab Order*. En una tabla, `Tab` va por defecto de celda en celda y no sale de ella: con `tabKeyNavigation` sin marcar, sale, y dentro se usan las flechas.
- **`accessibleName`** es el nombre que lee el lector de pantalla; tiene que contener el texto que se ve. **`toolTip`** es la ayuda que sale con el ratón encima. [UD2, apartado 3](../../UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts) y [UD1, apartado 3](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad).

**Qué hay que hacer.** En Qt Designer, con `bugtracker.ui` abierto:

1. **Las etiquetas con atajo:** `text` de `lblBuscar`, `&Buscar:`; de `lblIncidencias`, `&Incidencias:`.
2. **Los buddies:** *Edit* → **Edit Buddies**. Arrastra desde «Buscar:» hasta el campo de al lado, y desde «Incidencias:» hasta la tabla: aparece una línea que los une. *Edit* → **Edit Widgets**, para volver al modo normal.
3. **El orden de tabulación:** *Edit* → **Edit Tab Order**. Sale un número sobre cada control que recibe el foco: haz clic en el campo y después en la tabla, para que sean el 1 y el 2. *Edit* → **Edit Widgets**.
4. **Las propiedades:**

   | Control | Propiedad | Valor |
   |---|---|---|
   | `txtBuscar` | `toolTip` | `Muestra solo las incidencias que contienen este texto` |
   | `txtBuscar` | `accessibleName` | `Buscar incidencias` |
   | `tblIncidencias` | `accessibleName` | `Lista de incidencias` |
   | `tblIncidencias` | `tabKeyNavigation` | Sin marcar |

5. Guarda, regenera (`pyside6-uic bugtracker.ui -o ui_bugtracker.py`) y ejecuta.

**Qué cambia y por qué**

| Archivo | Antes (paso 1) | Ahora (paso 2) | Por qué |
|---|---|---|---|
| `bugtracker.ui` | — | `minimumSize` de 480 × 320 | El «Hazlo tú» del paso 1 |
| `bugtracker.ui` | `Buscar:` e `Incidencias:` | `&Buscar:` e `&Incidencias:`, con su *buddy* | `Alt + B` y `Alt + I` llevan al campo y a la tabla |
| `bugtracker.ui` | — | El orden de tabulación, `tabKeyNavigation` sin marcar, los `accessibleName` y el `toolTip` | `Tab` recorre la ventana y sale de la tabla; el lector de pantalla sabe qué es cada control |
| `ui_bugtracker.py` | — | `setBuddy`, `setTabOrder`, `setTabKeyNavigation(False)`, `setAccessibleName` y `setToolTip` | Lo mismo, en el código generado |
| `main.py` | — | Sin cambios | Todo esto es diseño |

**Comprueba que…** sin tocar el ratón:

- `Alt + I` lleva a la tabla, y las flechas cambian de fila; `Alt + B` vuelve al campo. Las letras B e I salen subrayadas (en Windows, al pulsar `Alt`).
- `Tab` pasa del campo a la tabla, y de la tabla otra vez al campo: no se queda dentro.
- En Accessibility Insights (Live Inspect), el campo se llama «Buscar incidencias» y la tabla, «Lista de incidencias».
- En `ui_bugtracker.py` están `self.lblBuscar.setBuddy(self.txtBuscar)` y `QWidget.setTabOrder(self.txtBuscar, self.tblIncidencias)`.

**Hazlo tú.** Pon en el campo de búsqueda el texto de ejemplo «Escribe para filtrar», que se ve mientras está vacío. ¿Por qué no sirve en lugar de la etiqueta «Buscar:»?

*Pista:* es una propiedad de `QLineEdit` en el *Property Editor*.

<details>
<summary>Solución</summary>

La propiedad `placeholderText` de `txtBuscar`: `Escribe para filtrar`. Guarda y regenera. En `retranslateUi` aparece `self.txtBuscar.setPlaceholderText(…)`.

No sustituye a la etiqueta porque desaparece en cuanto se escribe: entonces ya no se ve para qué era el campo. Además, sin etiqueta no habría atajo `Alt + B`.

</details>

## Paso 3 · Menús, barra de herramientas y atajos

**Qué se consigue.** Las órdenes de la aplicación, como acciones con su atajo, en los menús *Archivo* y *Editar* y en una barra de herramientas (cambio C3). Eliminar pregunta antes, con el título de la incidencia y «No» por defecto, en español (C4). «Nueva incidencia…» y «Editar incidencia…» abren, de momento, el diálogo de la aplicación de partida: en el paso 4 se rehace.

**Lo que hay que saber.**

- Una **`QAction`** es una orden con su texto, su atajo, su ayuda y su estado. La misma acción se pone en el menú y en la barra, y su señal **`triggered`** se conecta **una sola vez**: vale igual el menú, la barra o el atajo. `setEnabled(False)` la desactiva en los tres sitios a la vez. [UD2, apartado 5](../../UD2-pyside6-y-qt-designer/apuntes.md#5-acciones-menús-y-barras-de-herramientas) y [apartado 18](../../UD2-pyside6-y-qt-designer/apuntes.md#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones).
- **`statusTip`** es el texto que sale en la barra de estado al pasar por una opción del menú. Los puntos suspensivos («Nueva incidencia…») avisan de que la orden abre un diálogo. Los atajos, los habituales: `Ctrl + N` crea, `F2` edita, `Supr` (en Qt, `Del`) elimina, `Ctrl + Q` sale. [UD1, apartado 6](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#6-menús-barras-de-herramientas-y-atajos).
- **La selección de un `QTableWidget`**: `selectedItems()` da las celdas seleccionadas, y la señal `itemSelectionChanged` avisa cuando cambia. El `id` se lee de la columna 0 (oculta) de la fila seleccionada: nunca se usa el número de fila como `id`. El doble clic en una fila emite `doubleClicked`.
- **Confirmar:** `QMessageBox.question` con «No» como botón por defecto, y la traducción `qtbase_es` instalada en la aplicación, para que salgan «Sí» y «No». [UD2, apartado 13](../../UD2-pyside6-y-qt-designer/apuntes.md#13-diálogos-estándar-confirmar-y-pedir-un-texto).

**Qué hay que hacer.** En Qt Designer:

1. **Las acciones.** Abre la pestaña **Action Editor** (abajo a la derecha) y, con su botón *New* (el primero), crea estas cuatro. En la ventana que sale, escribe el *Text* (cópialo de la tabla), el *Object name* y, en *Shortcut*, haz clic y **pulsa** la combinación. Después, con la acción seleccionada en el *Action Editor*, escribe su `statusTip` en el *Property Editor*.

   | *Object name* | *Text* | *Shortcut* | `statusTip` |
   |---|---|---|---|
   | `actionNueva` | `&Nueva incidencia…` | `Ctrl+N` | `Abre el diálogo para crear una incidencia` |
   | `actionEditar` | `&Editar incidencia…` | `F2` | `Abre la incidencia seleccionada para cambiarla` |
   | `actionEliminar` | `E&liminar incidencia` | `Del` (la tecla `Supr`) | `Elimina la incidencia seleccionada, después de confirmarlo` |
   | `actionSalir` | `&Salir` | `Ctrl+Q` | `Cierra la aplicación` |

2. **Los menús.** En la barra de menús, doble clic en *Type Here*, escribe `&Archivo` e Intro. Arrastra `actionNueva` desde el *Action Editor* hasta el menú; debajo, haz doble clic en **Add Separator**; debajo, arrastra `actionSalir`. A la derecha de *Archivo*, crea igual el menú `&Editar` y arrastra `actionEditar` y `actionEliminar`. En el *Object Inspector*, los menús se llaman `menuArchivo` y `menuEditar`.
3. **La barra de herramientas.** Clic derecho en la ventana → **Add Tool Bar**. Cambia su `objectName` a `toolBarPrincipal`, su `windowTitle` a `Barra de herramientas` y su `toolButtonStyle` a `ToolButtonTextOnly` (botones con texto, sin icono). Arrastra a ella `actionNueva`, `actionEditar` y `actionEliminar`.
4. Guarda, regenera y copia `pasos\paso3\main.py` en `main.py`.

<details>
<summary><code>pasos\paso3\main.py</code>: lo que cambia</summary>

```python
# …
from PySide6.QtCore import QLibraryInfo, QTranslator
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QTableWidgetItem

import bd
from dialogo import DialogoIncidencia
from ui_bugtracker import Ui_VentanaPrincipal


class VentanaPrincipal(QMainWindow):
    """La ventana principal: la lista de incidencias, con su menú y su barra de herramientas."""

    def __init__(self):
        # Primero, el constructor de QMainWindow: crea la ventana de Qt
        super().__init__()
        # El diseño de Qt Designer: setupUi crea en self.ui cada control y cada acción
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)

        # Las acciones: cada una se conecta una sola vez, y vale en el menú, en la barra y con su atajo
        self.ui.actionNueva.triggered.connect(self.nueva_incidencia)
        self.ui.actionEditar.triggered.connect(self.editar_incidencia)
        self.ui.actionEliminar.triggered.connect(self.eliminar_incidencia)
        self.ui.actionSalir.triggered.connect(self.close)
        # Doble clic en una fila: editarla, como con la acción
        self.ui.tblIncidencias.doubleClicked.connect(self.editar_incidencia)
        # Cada vez que cambia la selección, se activan o desactivan Editar y Eliminar
        self.ui.tblIncidencias.itemSelectionChanged.connect(self.actualizar_acciones)
    # …
    def cargar_incidencias(self):
        # …
        tabla.setColumnHidden(0, True)
        # Después de recargar no hay nada seleccionado
        self.actualizar_acciones()

    def id_seleccionado(self):
        """Devuelve el id de la incidencia seleccionada, o None si no hay ninguna."""
        seleccion = self.ui.tblIncidencias.selectedItems()
        if not seleccion:
            return None
        fila = seleccion[0].row()
        # El id se lee de la columna 0 de esa fila: nunca se usa el número de fila como id
        return int(self.ui.tblIncidencias.item(fila, 0).text())

    def actualizar_acciones(self):
        # Editar y Eliminar necesitan una incidencia seleccionada: sin ella, se desactivan
        # (en el menú, en la barra y en su atajo a la vez)
        hay_seleccion = self.id_seleccionado() is not None
        self.ui.actionEditar.setEnabled(hay_seleccion)
        self.ui.actionEliminar.setEnabled(hay_seleccion)

    def nueva_incidencia(self):
        # El diálogo, vacío. exec() lo abre y espera: verdadero si se acepta, falso si se cancela
        dialogo = DialogoIncidencia(self)
        if not dialogo.exec():
            return
        try:
            # El * reparte los cinco datos de datos() en los cinco parámetros de insertar_incidencia
            bd.insertar_incidencia(*dialogo.datos())
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido guardar la incidencia.")
            return
        self.cargar_incidencias()
        self.statusBar().showMessage("Incidencia añadida", 3000)

    def editar_incidencia(self):
        id_incidencia = self.id_seleccionado()
        if id_incidencia is None:
            return
        try:
            incidencia = bd.obtener_incidencia(id_incidencia)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido leer la incidencia.")
            return
        # El mismo diálogo, relleno con los datos de la incidencia
        dialogo = DialogoIncidencia(self, incidencia)
        if not dialogo.exec():
            return
        try:
            bd.actualizar_incidencia(id_incidencia, *dialogo.datos())
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido modificar la incidencia.")
            return
        self.cargar_incidencias()
        self.statusBar().showMessage("Incidencia modificada", 3000)

    def eliminar_incidencia(self):
        id_incidencia = self.id_seleccionado()
        try:
            incidencia = bd.obtener_incidencia(id_incidencia)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido leer la incidencia.")
            return
        # Antes de borrar, se pregunta, con el título de la incidencia. El botón por defecto es «No»
        respuesta = QMessageBox.question(
            self,
            "Eliminar incidencia",
            f"¿Eliminar la incidencia «{incidencia['titulo']}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if respuesta != QMessageBox.StandardButton.Yes:
            return
        try:
            bd.eliminar_incidencia(id_incidencia)
        except sqlite3.Error:
            QMessageBox.critical(self, "Error", "No se ha podido eliminar la incidencia.")
            return
        self.cargar_incidencias()
        self.statusBar().showMessage("Incidencia eliminada", 3000)
    # …
    app = QApplication(sys.argv)
    # Los textos de Qt en español: «Sí», «No», «Aceptar», «Cancelar»… en los diálogos
    traductor = QTranslator()
    traductor.load("qtbase_es", QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath))
    app.installTranslator(traductor)
    # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
    try:
    # …
```

</details>

**Qué cambia y por qué**

| Archivo | Antes (paso 2) | Ahora (paso 3) | Por qué |
|---|---|---|---|
| `bugtracker.ui` | — | `placeholderText` en `txtBuscar` | El «Hazlo tú» del paso 2 |
| `bugtracker.ui` | Sin menús | Cuatro acciones, los menús *Archivo* y *Editar* y `toolBarPrincipal` | Las órdenes, donde se esperan y con sus atajos (C3) |
| `main.py` | — | `QLibraryInfo` y `QTranslator` en la importación; la traducción, instalada en el bloque del final | «Sí», «No», «Aceptar» y «Cancelar», en español |
| `main.py` | — | `from dialogo import DialogoIncidencia` | Nueva y Editar usan el diálogo |
| `main.py` | — | `triggered` de cada acción, conectado una vez; `actionSalir` a `self.close`; `doubleClicked` a `editar_incidencia` | Una orden, un método, se pida desde donde se pida |
| `main.py` | — | `id_seleccionado` y `actualizar_acciones`, conectado a `itemSelectionChanged` y llamado al final de `cargar_incidencias` | Editar y Eliminar, desactivados sin selección, también en la barra y con su atajo |
| `main.py` | — | `nueva_incidencia` y `editar_incidencia`: el mismo diálogo, vacío o relleno | Las dos formas de escribir pasan por el diálogo |
| `main.py` | La confirmación genérica, con «Yes» por defecto | El título de la incidencia en el texto y «No» como botón por defecto | Se ve qué se borra, e Intro sin leer no borra nada (C4) |

**Comprueba que…**

- `Alt + A` abre *Archivo* y `Alt + E`, *Editar*; cada opción enseña su atajo, y al pasar por ella su `statusTip` sale abajo, en la barra de estado.
- La barra de herramientas tiene «Nueva incidencia», «Editar incidencia» y «Eliminar incidencia». Sin una incidencia seleccionada, las dos últimas están desactivadas (en gris), también en el menú.
- `Ctrl + N` abre el diálogo «Nueva incidencia»; con una incidencia seleccionada, `F2` o un doble clic abren «Editar incidencia», relleno. Los cambios se guardan.
- Con una incidencia seleccionada, `Supr` pregunta «¿Eliminar la incidencia «…»?», con «Sí» y «No» y «No» elegido. Con «No» o `Esc`, no se borra nada.
- Con el foco en el campo de búsqueda, `Supr` borra la letra de la derecha y no elimina ninguna incidencia.
- `Ctrl + Q` cierra la aplicación.
- El diálogo todavía acepta un título vacío: se arregla en el paso 4.

**Hazlo tú.** Después de eliminar, la barra de estado dice «Incidencia eliminada». Haz que diga cuál: «Incidencia «Exportar a CSV» eliminada».

*Pista:* `eliminar_incidencia` ya tiene la incidencia, leída con `bd.obtener_incidencia` antes de preguntar. ¿Se puede leer después de borrarla?

<details>
<summary>Solución</summary>

La última línea de `eliminar_incidencia`, con una f-string:

```python
        self.statusBar().showMessage(f"Incidencia «{incidencia['titulo']}» eliminada", 3000)
```

Se usa la `incidencia` leída antes de borrar: después, `bd.obtener_incidencia` devolvería `None`.

</details>

## Paso 4 · Un solo diálogo para crear y editar

**Qué se consigue.** El diálogo de la incidencia, rehecho en Qt Designer, con atajos en sus etiquetas y un título de 100 caracteres como máximo, que **no se cierra con «Aceptar» hasta que el título es válido** (cambio C5). Sirve para crear y para editar, y `main.py` lo usa exactamente igual que antes.

**Lo que hay que saber.**

- Un **`QDialog`** es una ventana que pide algo y espera: **`exec()`** lo abre en modo **modal** (no deja tocar la ventana principal) y devuelve verdadero si se acepta. **`QDialogButtonBox`** pone «Aceptar» y «Cancelar» en el orden habitual del sistema. [UD2, apartado 6](../../UD2-pyside6-y-qt-designer/apuntes.md#6-diálogos-y-validación).
- **Validar en un diálogo hecho en Designer.** La plantilla de Designer conecta «Aceptar» con `accept()`, que cerraría siempre. La clase del diálogo **redefine** `accept()`: comprueba los datos y, si falta algo, avisa, pone el foco en el campo y hace `return`, con el diálogo abierto; si todo está bien, llama a **`super().accept()`**, el de `QDialog`, que lo cierra. [UD2, apartado 19](../../UD2-pyside6-y-qt-designer/apuntes.md#19-un-diálogo-hecho-en-qt-designer) y [UD2, apartado 6](../../UD2-pyside6-y-qt-designer/apuntes.md#diálogos-y-validación-paso-a-paso).
- **`strip()` antes de comprobar:** un título de solo espacios queda vacío. Y un texto vacío no es `NULL`: la columna `NOT NULL` de la base de datos lo dejaría pasar. Por eso se valida en el código.
- **La interfaz no cambia.** `DialogoIncidencia(parent, incidencia)`, `exec()` y `datos()` siguen igual: el diálogo se rehace por dentro y `main.py` no se entera (E1).

**Qué hay que hacer.** En Qt Designer:

1. *File* → *New* → **Dialog with Buttons Bottom** → *Create*: un diálogo con «OK» y «Cancel» abajo.
2. Arrastra cinco **Label** a la izquierda y, a su derecha, un **Line Edit**, tres **Combo Box** y un **Plain Text Edit** (*Input Widgets*). Selecciona los diez → clic derecho → *Lay out* → **Lay Out in a Form Layout**. Después, clic en una zona vacía del diálogo → *Lay out* → **Lay Out Vertically**: el formulario arriba y los botones debajo.
3. **Las opciones de las listas:** doble clic en cada Combo Box → con **+**, una opción por línea.
4. **Nombres y propiedades:**

   | Control | `objectName` | Otras propiedades |
   |---|---|---|
   | El diálogo | `DialogoIncidencia` | `windowTitle`: `Nueva incidencia`; `geometry`: ancho 440 y alto 340 |
   | Label 1 | `lblTitulo` | `text`: `&Título (obligatorio):` |
   | Line Edit | `txtTitulo` | `maxLength`: `100`; `placeholderText`: `Qué pasa, en una línea` |
   | Label 2 | `lblTipo` | `text`: `T&ipo:` |
   | Combo Box 1 | `cmbTipo` | Opciones: `Error`, `Mejora` y `Nueva funcionalidad` |
   | Label 3 | `lblPrioridad` | `text`: `&Prioridad:` |
   | Combo Box 2 | `cmbPrioridad` | Opciones: `Baja`, `Media`, `Alta` y `Crítica` |
   | Label 4 | `lblEstado` | `text`: `E&stado:` |
   | Combo Box 3 | `cmbEstado` | Opciones: `Pendiente`, `En proceso` y `Resuelta` |
   | Label 5 | `lblDescripcion` | `text`: `&Descripción:` |
   | Plain Text Edit | `txtDescripcion` | `tabChangesFocus`: marcado; `placeholderText`: `Qué se hace, qué pasa y qué tendría que pasar` |

   El cuadro de botones se queda como `buttonBox`. «Tipo» lleva el atajo en la I porque la T ya es de «Título».
5. **Buddies y tabulación:** en *Edit Buddies*, une cada etiqueta con su control; en *Edit Tab Order*, el orden es título, tipo, prioridad, estado y descripción. Vuelve a *Edit Widgets*.
6. **Las conexiones de la plantilla:** en la pestaña **Signal/Slot Editor** están `buttonBox` `accepted()` → `DialogoIncidencia` `accept()` y `rejected()` → `reject()`. No se tocan.
7. *File* → *Save As…* → `dialogo.ui`, en la carpeta del proyecto. Genera su código:

   ```powershell
   pyside6-uic dialogo.ui -o ui_dialogo.py
   ```

8. Copia `pasos\paso4\dialogo.py` en `dialogo.py`, en lugar del diálogo de partida, y `pasos\paso4\main.py` en `main.py`.

<details>
<summary><code>pasos\paso4\dialogo.py</code>: lo que cambia</summary>

```python
"""El diálogo de una incidencia: el mismo para crearla y para editarla.

El diseño está en dialogo.ui (Qt Designer); aquí está lo que hace: rellenarse y validar.
"""
from PySide6.QtWidgets import QDialog, QMessageBox

from ui_dialogo import Ui_DialogoIncidencia


class DialogoIncidencia(QDialog):
    """Pide los datos de una incidencia.

    Sin «incidencia», sirve para crear una: sale vacío y se titula «Nueva incidencia».
    Con una incidencia de bd.obtener_incidencia(), sirve para editarla: sale relleno
    y se titula «Editar incidencia».
    """

    def __init__(self, parent=None, incidencia=None):
        # parent es la ventana que lo abre: el diálogo sale centrado sobre ella
        super().__init__(parent)
        # El diseño de Qt Designer: setupUi crea los campos en self.ui y conecta
        # Aceptar con accept() y Cancelar con reject()
        self.ui = Ui_DialogoIncidencia()
        self.ui.setupUi(self)

        # Para editar: el título de la ventana y cada campo con lo que tiene la incidencia
        if incidencia is not None:
            self.setWindowTitle("Editar incidencia")
            self.ui.txtTitulo.setText(incidencia["titulo"])
            self.ui.cmbTipo.setCurrentText(incidencia["tipo"])
            self.ui.cmbPrioridad.setCurrentText(incidencia["prioridad"])
            self.ui.cmbEstado.setCurrentText(incidencia["estado"])
            self.ui.txtDescripcion.setPlainText(incidencia["descripcion"] or "")

    def accept(self):
        """Aceptar (o Intro) llama a este método: solo cierra el diálogo si los datos son válidos."""
        # El título, sin los espacios del principio y del final
        titulo = self.ui.txtTitulo.text().strip()
        if not titulo:
            # Qué pasa y qué hacer; el foco, en el campo que hay que corregir.
            # Con return, el diálogo sigue abierto, con lo que había escrito
            QMessageBox.warning(self, "Falta el título",
                                "Escribe el título de la incidencia: es obligatorio.")
            self.ui.txtTitulo.setFocus()
            return
        # Todo correcto: el accept() de QDialog cierra el diálogo como aceptado
        super().accept()

    def datos(self):
        """Devuelve (titulo, tipo, prioridad, estado, descripcion), en el orden de bd.insertar_incidencia."""
        return (self.ui.txtTitulo.text().strip(),
                self.ui.cmbTipo.currentText(),
                self.ui.cmbPrioridad.currentText(),
                self.ui.cmbEstado.currentText(),
                self.ui.txtDescripcion.toPlainText().strip())
```

</details>

<details>
<summary><code>pasos\paso4\main.py</code>: lo que cambia</summary>

```python
# …
class VentanaPrincipal(QMainWindow):
    # …
    def eliminar_incidencia(self):
        # …
        self.cargar_incidencias()
        # Qué se ha eliminado, con su título: ya no está en la tabla para comprobarlo
        self.statusBar().showMessage(f"Incidencia «{incidencia['titulo']}» eliminada", 3000)
        # …
```

</details>

**Qué cambia y por qué**

| Archivo | Antes (paso 3) | Ahora (paso 4) | Por qué |
|---|---|---|---|
| `dialogo.ui` y `ui_dialogo.py` | No existían | El diseño del diálogo y su código generado | El diálogo, en Designer, como la ventana |
| `dialogo.py` | Creaba cada campo y el formulario en código; «Aceptar» cerraba siempre | `setupUi` y tres métodos: `__init__` (rellena para editar), `accept` (valida) y `datos` | El diseño en el `.ui`; en la clase, solo lo que hace (C5) |
| `dialogo.py` | `TIPOS`, `PRIORIDADES` y `ESTADOS`, escritos aquí y en el formulario de partida | Solo en `dialogo.ui` | Cada lista, en un solo sitio |
| `main.py` | — | El mensaje con el título al eliminar | El «Hazlo tú» del paso 3 |
| `main.py` | `DialogoIncidencia(self)`, `exec()` y `datos()` | Igual | La interfaz del diálogo no ha cambiado |

**Comprueba que…**

- `Ctrl + N` abre «Nueva incidencia», con los botones «Aceptar» y «Cancelar». `Alt + T`, `Alt + I`, `Alt + P`, `Alt + S` y `Alt + D` llevan a cada campo, y `Tab` sale de la descripción.
- «Aceptar» (o Intro) con el título vacío o de solo espacios avisa «Falta el título», **no cierra el diálogo** y deja el foco en el título, con lo escrito. En el título no caben más de 100 caracteres.
- Con un título, «Aceptar» guarda la incidencia; «Cancelar» o `Esc` cierran sin guardar.
- `F2` (o doble clic) abre «Editar incidencia» con los datos de la seleccionada; vaciar el título tampoco se acepta.
- En `ui_dialogo.py` está `self.buttonBox.accepted.connect(DialogoIncidencia.accept)`: el `accept` que se ejecuta es el de la clase de `dialogo.py`.

**Hazlo tú.** Haz que el diálogo tampoco acepte un título de menos de 5 caracteres, con un aviso que diga cuántos tiene: «El título tiene 4 caracteres: tiene que tener al menos 5.». Prueba los valores límite: 4 caracteres no, 5 sí.

*Pista:* `len(titulo)` es el número de caracteres. Va en `accept`, después de comprobar que no está vacío, con la misma forma: aviso, foco y `return`.

<details>
<summary>Solución</summary>

En `accept`, después del `if not titulo:`:

```python
        if len(titulo) < 5:
            # Un título tan corto no explica qué pasa. El mensaje dice cuántos caracteres tiene
            QMessageBox.warning(self, "Título demasiado corto",
                                f"El título tiene {len(titulo)} caracteres: tiene que tener al menos 5.")
            self.ui.txtTitulo.setFocus()
            return
```

Como `titulo` ya lleva el `strip()`, «  Fall  » cuenta 4 caracteres y no se acepta.

</details>

## Paso 5 · Buscar y ordenar: Model/View

**Qué se consigue.** La tabla pasa a **Model/View**: al escribir en «Buscar:», se queda con las incidencias que contienen ese texto, y la barra de estado dice cuántas; un clic en una cabecera la ordena por esa columna (cambio C6). Editar y eliminar siguen afectando a la incidencia correcta, también con la tabla filtrada y ordenada.

**Lo que hay que saber.**

- **Model/View.** Los datos están en un **modelo** (`QStandardItemModel`), la **vista** (`QTableView`) solo los dibuja y, entre los dos, un **proxy** (`QSortFilterProxyModel`) filtra y ordena **sin tocar los datos**. El modelo se rellena con lo que da `bd.py`, así que `main.py` sigue sin SQL. [UD2, apartado 8](../../UD2-pyside6-y-qt-designer/apuntes.md#8-modelview).
- **Dos numeraciones de filas.** La vista enseña las filas del proxy; los datos están en las del modelo. Con la tabla filtrada u ordenada, no coinciden: **`mapToSource`** traduce la fila seleccionada a la del modelo. Sin él, se editaría o se borraría otra incidencia, sin ningún error. [UD2, apartado 8](../../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).
- **El filtro:** `setFilterFixedString(texto)` deja pasar las filas que contienen el texto; `setFilterCaseSensitivity(…CaseInsensitive)`, sin distinguir mayúsculas; `setFilterKeyColumn(-1)`, buscando en todas las columnas **del modelo**, también en la del ID, que la vista oculta.
- **La selección de un `QTableView`** está en su modelo de selección: `selectionModel().selectedRows()` y la señal `selectionModel().selectionChanged`. Solo existe después de `setModel`.
- **Ordenar números como números.** Con `setData(valor, Qt.ItemDataRole.DisplayRole)`, cada celda guarda el dato tal cual: el `id` es un número, y el 2 va antes que el 10 (como texto, «10» iría antes que «2»).
- **`Morph into`** cambia en Designer un control por otro parecido sin perder su nombre ni su sitio. [UD2, apartado 18](../../UD2-pyside6-y-qt-designer/apuntes.md#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones).

**Qué hay que hacer.**

1. En Qt Designer, en `bugtracker.ui`: clic derecho en la tabla → **Morph into** → **QTableView**. Conserva su nombre, sus propiedades y su *buddy*; las columnas desaparecen, porque ahora las pone el modelo. Guarda y regenera.
2. Copia `pasos\paso5\main.py` en `main.py` y `pasos\paso5\dialogo.py` en `dialogo.py`.

<details>
<summary><code>pasos\paso5\main.py</code>: lo que cambia</summary>

```python
# …
from PySide6.QtCore import QLibraryInfo, QSortFilterProxyModel, Qt, QTranslator
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QApplication, QHeaderView, QMainWindow, QMessageBox
# …
# Los campos de cada incidencia que se ven en la tabla, en el orden de sus columnas
CAMPOS = ("id", "titulo", "tipo", "prioridad", "estado")
# …
class VentanaPrincipal(QMainWindow):
    # …
    def __init__(self):
        # …
        # El modelo, el proxy y la vista: antes de conectar nada que los use
        self.configurar_tabla()
        # …
        self.ui.tblIncidencias.doubleClicked.connect(self.editar_incidencia)
        # La selección de un QTableView está en su modelo de selección, que existe después de setModel
        self.ui.tblIncidencias.selectionModel().selectionChanged.connect(self.actualizar_acciones)
        # Cada vez que cambia el texto de búsqueda, el proxy filtra y la barra de estado dice cuántas quedan
        self.ui.txtBuscar.textChanged.connect(self.proxy.setFilterFixedString)
        self.ui.txtBuscar.textChanged.connect(self.mostrar_resultados)

        # Las incidencias guardadas, al abrir
        self.cargar_incidencias()

    def configurar_tabla(self):
        # El modelo guarda los datos: una fila por incidencia y una columna por campo
        self.modelo = QStandardItemModel(0, len(CAMPOS), self)
        self.modelo.setHorizontalHeaderLabels(["ID", "Título", "Tipo", "Prioridad", "Estado"])
        # El proxy se pone entre el modelo y la vista: filtra y ordena sin tocar los datos
        self.proxy = QSortFilterProxyModel(self)
        self.proxy.setSourceModel(self.modelo)
        # Sin distinguir mayúsculas («error» encuentra «Error») y en todas las columnas (-1)
        self.proxy.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.proxy.setFilterKeyColumn(-1)
        # La vista no mira el modelo, sino el proxy
        tabla = self.ui.tblIncidencias
        tabla.setModel(self.proxy)
        # El ID no se enseña, pero sigue en el modelo. Va después de setModel: antes no hay columnas
        tabla.setColumnHidden(0, True)
        # El título ocupa el espacio que sobra
        tabla.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        # Un clic en una cabecera ordena por esa columna; al abrir, por ID: en el orden en que se crearon
        tabla.setSortingEnabled(True)
        tabla.sortByColumn(0, Qt.SortOrder.AscendingOrder)
        # …
        # El modelo se vacía y se vuelve a llenar; la tabla lo muestra sola, a través del proxy
        self.modelo.removeRows(0, self.modelo.rowCount())
        for incidencia in incidencias:
            fila = []
            for campo in CAMPOS:
                celda = QStandardItem()
                # El dato tal cual: el id es un número y se ordena como número (el 2 antes que el 10)
                celda.setData(incidencia[campo], Qt.ItemDataRole.DisplayRole)
                fila.append(celda)
            self.modelo.appendRow(fila)
        # Después de recargar no hay nada seleccionado
        self.actualizar_acciones()

    def id_seleccionado(self):
        """Devuelve el id de la incidencia seleccionada, o None si no hay ninguna."""
        filas = self.ui.tblIncidencias.selectionModel().selectedRows()
        if not filas:
            return None
        # La fila seleccionada es una fila del proxy (filtrada y ordenada):
        # mapToSource la traduce a la fila del modelo, que es donde están los datos
        fila = self.proxy.mapToSource(filas[0]).row()
        # El id, de la columna 0 de esa fila del modelo
        return self.modelo.item(fila, 0).data(Qt.ItemDataRole.DisplayRole)
    # …
    def mostrar_resultados(self, texto):
        # Cuántas filas deja ver el proxy con el texto buscado (sin texto, ningún mensaje)
        if texto:
            self.statusBar().showMessage(f"Incidencias con «{texto}»: {self.proxy.rowCount()}")
        else:
            self.statusBar().clearMessage()
            # …
```

</details>

<details>
<summary><code>pasos\paso5\dialogo.py</code>: lo que cambia</summary>

```python
# …
class DialogoIncidencia(QDialog):
    # …
    def accept(self):
            # …
            return
        if len(titulo) < 5:
            # Un título tan corto no explica qué pasa. El mensaje dice cuántos caracteres tiene
            QMessageBox.warning(self, "Título demasiado corto",
                                f"El título tiene {len(titulo)} caracteres: tiene que tener al menos 5.")
            self.ui.txtTitulo.setFocus()
            return
        # Todo correcto: el accept() de QDialog cierra el diálogo como aceptado
        super().accept()
        # …
```

</details>

**Qué cambia y por qué**

| Archivo | Antes (paso 4) | Ahora (paso 5) | Por qué |
|---|---|---|---|
| `bugtracker.ui` | `tblIncidencias`, un `QTableWidget` con cinco columnas | `tblIncidencias`, un `QTableView`, sin columnas | La vista no guarda datos |
| `dialogo.py` | — | Al menos 5 caracteres en el título | El «Hazlo tú» del paso 4 |
| `main.py` | `QTableWidgetItem` | `QSortFilterProxyModel`, `Qt`, `QStandardItem`, `QStandardItemModel` y `QHeaderView` | Las piezas de Model/View |
| `main.py` | — | `CAMPOS` y `configurar_tabla`, llamado antes de las conexiones | Crear el modelo y el proxy, y dárselos a la vista; antes, la vista no tiene modelo de selección |
| `main.py` | `setRowCount(0)`, `insertRow` y `setItem`, celda a celda | `removeRows` y `appendRow` en el modelo | Los datos van al modelo, y la vista los enseña sola |
| `main.py` | `selectedItems()` y la fila de la tabla | `selectedRows()` y `mapToSource` | La fila seleccionada es del proxy; los datos, del modelo |
| `main.py` | `itemSelectionChanged` | `selectionModel().selectionChanged` | La señal de selección de un `QTableView` |
| `main.py` | — | `textChanged` de `txtBuscar` → `setFilterFixedString` y `mostrar_resultados` | Buscar al escribir, y decir cuántas quedan |

**Comprueba que…**

- La tabla se ve como antes, sin la columna ID y con el título ocupando el sitio que sobra.
- Al escribir `error` en «Buscar:», quedan las que tienen «error» en alguna columna, sin distinguir mayúsculas, y la barra de estado dice «Incidencias con «error»: 2». Al borrar el texto, vuelven todas.
- Un clic en la cabecera «Título» ordena por título; otro, al revés.
- Con la tabla filtrada **y** ordenada, editar o eliminar una incidencia afecta a esa y no a otra.
- Al escribir `3`, sale una incidencia sin ningún 3 a la vista. ¿Por qué? Lo responde el «Hazlo tú».

**Hazlo tú.** Haz que la búsqueda mire solo el **título**, para que «3» no encuentre una incidencia por su ID oculto.

*Pista:* `setFilterKeyColumn` recibe el número de la columna **del modelo** en la que se busca. ¿Qué número tiene la del título?

<details>
<summary>Solución</summary>

En `configurar_tabla`:

```python
        self.proxy.setFilterKeyColumn(1)
```

La columna 0 es el ID y la 1, el título. Ocultar una columna en la vista no cambia dónde busca el proxy: busca en el modelo. Ahora `3` no encuentra nada, y `csv` encuentra «Exportar a CSV».

</details>

---

# Parte 3 · El Buscador

La fila «Buscar:» funciona, pero está hecha para esta ventana. En esta parte se convierte en un **componente reutilizable**, el `Buscador`, que se puede usar en cualquier aplicación: se crea, se coloca en Qt Designer, se prueba, se documenta y se empaqueta (cambios C7 y C8).

## Paso 6 · El componente Buscador

**Qué se consigue.** El `Buscador`, un control propio hecho de una etiqueta, una caja de texto y un botón «Limpiar», con una propiedad, un método y una señal. Sustituye a la fila «Buscar:» del diseño, se añade por código encima de la tabla y filtra igual que ella.

**Lo que hay que saber.**

- **Un componente reutilizable** junta aspecto y comportamiento, y se usa a través de su **API pública** (*Application Programming Interface*, interfaz de programación), sin saber cómo está hecho: la del `Buscador` es la propiedad `texto`, el método `limpiar()` y la señal `busquedaCambiada(str)`. Lo interno empieza por `_` (`_caja`, `_boton`): quien lo usa no lo toca. [UD3, apartado 1](../../UD3-componentes-reutilizables/apuntes.md#1-qué-es-un-componente-reutilizable).
- **Por composición:** es un `QWidget` que contiene otros controles, colocados con su propio layout, y los coordina. (Por herencia, en cambio, se amplía un control que ya existe.)
- **La señal propia** se declara **en la clase**, fuera de los métodos: `busquedaCambiada = Signal(str)`, y se lanza con `emit`. Dentro de `__init__` sería un atributo normal, sin `connect`. [UD3, apartado 2](../../UD3-componentes-reutilizables/apuntes.md#2-propiedades-métodos-y-señales-propias).
- **La propiedad** se declara con `Property(tipo, getter, setter, notify=señal)`: se usa como un atributo (`buscador.texto = "Error"`), pero ejecuta el getter o el setter, y `notify` dice qué señal avisa de sus cambios. Su valor por defecto es `""`. [UD3, apartado 2](../../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).
- **Una cadena de señales:** el setter cambia el texto de la caja, la caja emite `textChanged` y `_al_cambiar_texto` emite `busquedaCambiada`. Si el texto no cambia, no hay señal.
- **Usarlo en la ventana:** se crea, se mete en el layout del widget central (`insertWidget(0, …)`, arriba del todo) y su señal se conecta con el filtro del proxy. La ventana no sabe que dentro hay un `QLineEdit`. [UD3, apartado 5](../../UD3-componentes-reutilizables/apuntes.md#5-usar-el-componente-en-una-aplicación).

**Qué hay que hacer.**

1. En Qt Designer, en `bugtracker.ui`: en el *Object Inspector*, selecciona `horizontalLayout`, el layout de `lblBuscar` y `txtBuscar`, y pulsa `Supr`: desaparece la fila entera. Guarda y regenera.
2. Con la aplicación cerrada, mueve el archivo vacío `buscador.py` de `pasos` a la carpeta del proyecto:

   ```powershell
   Move-Item pasos\buscador.py .
   ```

3. Copia en él el contenido de `pasos\paso6\buscador.py`. Copia también `pasos\paso6\main.py` en `main.py`.

<details>
<summary><code>pasos\paso6\buscador.py</code></summary>

```python
"""El componente Buscador: una etiqueta, una caja de texto y un botón «Limpiar»."""
from PySide6.QtCore import Property, Signal
from PySide6.QtWidgets import QHBoxLayout, QLabel, QLineEdit, QPushButton, QWidget


class Buscador(QWidget):
    """Campo de búsqueda reutilizable: etiqueta, caja de texto y botón «Limpiar».

    Propiedad:
        texto (str): el texto que se busca. Valor por defecto: "" (vacío).
    Método:
        limpiar(): borra el texto y devuelve el foco a la caja.
    Señal:
        busquedaCambiada(str): se emite cada vez que cambia el texto, con el texto nuevo.
    """

    # La señal propia se declara en la clase, no dentro de __init__: así Qt la convierte
    # en una señal de verdad de cada Buscador, con su connect y su emit
    busquedaCambiada = Signal(str)

    def __init__(self, etiqueta="&Buscar:", parent=None):
        super().__init__(parent)

        # Composición: el componente está hecho de otros tres controles.
        # Empiezan por _ porque son internos: quien usa el Buscador no los toca
        self._etiqueta = QLabel(etiqueta)
        self._caja = QLineEdit()
        self._caja.setPlaceholderText("Escribe para filtrar")
        # El nombre accesible sale de la etiqueta, sin & ni dos puntos («Buscar»): así contiene
        # el texto que se ve, con cualquier etiqueta (WCAG 2.5.3, «Etiqueta en el nombre»)
        self._caja.setAccessibleName(self._etiqueta.text().replace("&", "").rstrip(":"))
        # El atajo de la etiqueta (Alt+B) lleva el foco a la caja
        self._etiqueta.setBuddy(self._caja)
        self._boton = QPushButton("Limpiar")
        self._boton.setAccessibleName("Limpiar búsqueda")
        self._boton.setToolTip("Borra el texto de búsqueda")

        # Los tres en una fila. Sin márgenes: el layout de la ventana ya pone los suyos
        capa = QHBoxLayout(self)
        capa.setContentsMargins(0, 0, 0, 0)
        capa.addWidget(self._etiqueta)
        capa.addWidget(self._caja)
        capa.addWidget(self._boton)

        # Las conexiones internas: la caja avisa al Buscador, y el botón lo limpia
        self._caja.textChanged.connect(self._al_cambiar_texto)
        self._boton.clicked.connect(self.limpiar)

    def _al_cambiar_texto(self, texto):
        # El Buscador reenvía el cambio con su propia señal: fuera solo se conoce busquedaCambiada
        self.busquedaCambiada.emit(texto)

    def limpiar(self):
        """Borra el texto y devuelve el foco a la caja."""
        self._caja.clear()
        self._caja.setFocus()

    # La propiedad «texto»: se lee y se escribe como un atributo (buscador.texto = "Error"),
    # pero por dentro llama a estos dos métodos
    def _get_texto(self):
        return self._caja.text()

    def _set_texto(self, valor):
        self._caja.setText(valor)

    # notify dice qué señal avisa de que la propiedad ha cambiado
    texto = Property(str, _get_texto, _set_texto, notify=busquedaCambiada)
```

</details>

<details>
<summary><code>pasos\paso6\main.py</code>: lo que cambia</summary>

```python
# …
import bd
from buscador import Buscador
from dialogo import DialogoIncidencia
# …
class VentanaPrincipal(QMainWindow):
    # …
    def __init__(self):
        # …
        self.configurar_tabla()
        # El Buscador, encima de la tabla, conectado al filtro del proxy
        self.configurar_buscador()
    # …
    def configurar_tabla(self):
        # …
        self.proxy.setSourceModel(self.modelo)
        # Sin distinguir mayúsculas («error» encuentra «Error») y solo en la columna 1, la del título
        self.proxy.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.proxy.setFilterKeyColumn(1)
        # La vista no mira el modelo, sino el proxy
        tabla = self.ui.tblIncidencias
    # …
    def configurar_buscador(self):
        # El componente se crea por código y se mete arriba del todo (posición 0)
        # en el layout del widget central, el que tiene la tabla
        self.buscador = Buscador()
        self.ui.centralwidget.layout().insertWidget(0, self.buscador)
        # La ventana solo usa la señal del Buscador, no lo que tiene dentro: cada vez que
        # cambia el texto, el proxy filtra y la barra de estado dice cuántas quedan
        self.buscador.busquedaCambiada.connect(self.proxy.setFilterFixedString)
        self.buscador.busquedaCambiada.connect(self.mostrar_resultados)
        # …
```

</details>

**Qué hace cada pieza del `Buscador`**

| Pieza | Qué hace |
|---|---|
| `class Buscador(QWidget):` | Un control nuevo, que es un `QWidget` con otros dentro (composición) |
| `busquedaCambiada = Signal(str)` | La señal propia, en la clase. Lleva un texto |
| `__init__(self, etiqueta="&Buscar:", parent=None)` | Crea la etiqueta, la caja y el botón, une la etiqueta con la caja (*buddy*) y los coloca en un `QHBoxLayout` sin márgenes |
| `self._caja.textChanged.connect(self._al_cambiar_texto)` | Las conexiones internas: la caja avisa al `Buscador` |
| `_al_cambiar_texto` | Reenvía el cambio con `busquedaCambiada.emit(texto)` |
| `limpiar()` | Borra el texto y devuelve el foco a la caja. Borrar el texto también emite la señal |
| `_get_texto`, `_set_texto` y `texto = Property(…)` | La propiedad `texto`: leerla devuelve lo que hay en la caja; cambiarla lo escribe en la caja |

**Qué cambia y por qué**

| Archivo | Antes (paso 5) | Ahora (paso 6) | Por qué |
|---|---|---|---|
| `bugtracker.ui` | La fila `lblBuscar` y `txtBuscar` | Sin ella | La sustituye el componente |
| `main.py` | `setFilterKeyColumn(-1)` | `setFilterKeyColumn(1)` | El «Hazlo tú» del paso 5 |
| `buscador.py` | No existía | La clase `Buscador` | La búsqueda, como componente reutilizable |
| `main.py` | `textChanged` de `txtBuscar` conectado al filtro | `from buscador import Buscador` y `configurar_buscador`, llamado después de `configurar_tabla` | El `Buscador` se crea, se coloca y se conecta; el filtro necesita que el proxy ya exista |

**Comprueba que…**

- Encima de la tabla está el `Buscador`: «Buscar:», la caja (con «Escribe para filtrar») y «Limpiar». En Qt Designer no sale: se añade al ejecutar.
- Al escribir `error`, la tabla se queda con «Error al abrir la base de datos» y la barra de estado dice «Incidencias con «error»: 1».
- «Limpiar» borra el texto, vuelven todas y el foco queda en la caja. `Alt + B` lleva a la caja.
- Con la tabla filtrada, eliminar borra la incidencia seleccionada.
- Al escribir `3` no sale ninguna: se busca solo en el título.

**Hazlo tú.** «Limpiar» no tiene nada que hacer con la caja vacía. Haz que solo esté activado si hay algo escrito (prevención de errores).

*Pista:* hacen falta dos cambios en `buscador.py`: cómo empieza el botón y qué pasa cada vez que cambia el texto. ¿Qué método se ejecuta siempre que cambia?

<details>
<summary>Solución</summary>

Al crear el botón, en `__init__`:

```python
        # Al empezar, la caja está vacía: no hay nada que limpiar
        self._boton.setEnabled(False)
```

Y en `_al_cambiar_texto`, antes de emitir la señal:

```python
        # «Limpiar», activado solo si hay algo escrito
        self._boton.setEnabled(texto != "")
```

Como `_al_cambiar_texto` se ejecuta con cada cambio, al teclear, al cambiar la propiedad `texto` o al limpiar, el botón está siempre al día.

</details>

## Paso 7 · El Buscador en Qt Designer

**Qué se consigue.** El `Buscador` deja de añadirse por código y se coloca en el diseño, en Qt Designer, como cualquier otro control, con **Promote to**. Para eso cambia el orden de los parámetros de su `__init__`.

**Lo que hay que saber.**

- Qt Designer solo conoce los controles de Qt. Para usar uno propio se pone un **Widget** (un `QWidget` vacío) donde tiene que ir y se **promociona**: se dice a Designer que, en el código generado, ese widget sea un `Buscador`. El *header file*, `buscador.h`, es cosa de C++: en Python solo da el nombre del módulo, y el código generado hace `from buscador import Buscador`. En Designer se ve un recuadro vacío; el componente aparece al ejecutar. [Usar un componente propio desde Qt Designer](../../UD2-pyside6-y-qt-designer/apuntes-ampliacion.md#2-usar-un-componente-propio-desde-qt-designer).
- **El detalle de `parent`.** El código generado crea el componente con el padre como **primer** argumento: `Buscador(self.centralwidget)`. Con el `__init__(self, etiqueta="&Buscar:", parent=None)` del paso 6, el padre llegaría como `etiqueta`, y `QLabel(self.centralwidget)` es una etiqueta **vacía**: no da ningún error, pero «Buscar:» no sale. Por eso un componente que se va a usar en Designer recibe `parent` primero, como todos los controles de Qt.
- **Quién lo crea:** ahora `setupUi`, en su sitio del layout. La ventana usa `self.ui.buscador` y ya no lo importa ni lo crea: si lo hiciera, habría dos.

**Qué hay que hacer.**

1. En Qt Designer, en `bugtracker.ui`: desde *Containers*, arrastra un **Widget** encima de la etiqueta «Incidencias:», dentro del mismo layout (una línea azul marca dónde se suelta).
2. Cambia su `objectName` a `buscador`.
3. Clic derecho sobre él → **Promote to…**. Rellena *Base class name*: `QWidget`; *Promoted class name*: `Buscador`; *Header file*: `buscador.h`. Pulsa **Add** y después **Promote**. En el *Object Inspector* sale como `buscador` de clase `Buscador`.
4. Guarda y regenera.
5. Copia `pasos\paso7\buscador.py` en `buscador.py` y `pasos\paso7\main.py` en `main.py`.

<details>
<summary><code>pasos\paso7\buscador.py</code>: lo que cambia</summary>

```python
# …
class Buscador(QWidget):
    # …
    # parent va primero, como en todos los controles de Qt: el código que genera
    # Qt Designer crea el componente así, Buscador(padre)
    def __init__(self, parent=None, etiqueta="&Buscar:"):
        super().__init__(parent)
        # …
        self._boton.setToolTip("Borra el texto de búsqueda")
        # Al empezar, la caja está vacía: no hay nada que limpiar
        self._boton.setEnabled(False)
    # …
    def _al_cambiar_texto(self, texto):
        # «Limpiar», activado solo si hay algo escrito
        self._boton.setEnabled(texto != "")
        # El Buscador reenvía el cambio con su propia señal: fuera solo se conoce busquedaCambiada
        self.busquedaCambiada.emit(texto)
        # …
```

</details>

<details>
<summary><code>pasos\paso7\main.py</code>: lo que cambia</summary>

```python
# …
class VentanaPrincipal(QMainWindow):
    # …
    def configurar_buscador(self):
        # El Buscador ya lo crea setupUi: está en bugtracker.ui, promocionado (Promote to)
        self.buscador = self.ui.buscador
        # La ventana solo usa la señal del Buscador, no lo que tiene dentro: cada vez que
        # cambia el texto, el proxy filtra y la barra de estado dice cuántas quedan
        self.buscador.busquedaCambiada.connect(self.proxy.setFilterFixedString)
        # …
```

</details>

**Qué cambia y por qué**

| Archivo | Antes (paso 6) | Ahora (paso 7) | Por qué |
|---|---|---|---|
| `bugtracker.ui` | — | El widget `buscador`, promocionado a `Buscador`, y el bloque `customwidgets` | El componente, en el diseño |
| `ui_bugtracker.py` | — | `from buscador import Buscador` y `self.buscador = Buscador(self.centralwidget)` | Lo crea `setupUi`, con el padre primero |
| `buscador.py` | `__init__(self, etiqueta="&Buscar:", parent=None)` | `__init__(self, parent=None, etiqueta="&Buscar:")` | El padre llega donde toca |
| `buscador.py` | — | «Limpiar», activado solo con texto | El «Hazlo tú» del paso 6 |
| `main.py` | `from buscador import Buscador`; `Buscador()` e `insertWidget` | `self.buscador = self.ui.buscador` | Ya está en el diseño |

**Comprueba que…**

- En Qt Designer, el `Buscador` es un recuadro encima de «Incidencias:», y el *Object Inspector* lo da como `buscador` de clase `Buscador`.
- `ui_bugtracker.py` tiene `from buscador import Buscador` y `self.buscador = Buscador(self.centralwidget)`.
- Al ejecutar, sale un solo `Buscador`, con «Buscar:», y filtra como antes; `Alt + B` lleva a su caja.
- Si se deja un momento el `__init__` del paso 6 (con `etiqueta` primero), la aplicación arranca sin error, pero sin el texto «Buscar:». Después, se vuelve a dejar como en `pasos\paso7\buscador.py`.

**Hazlo tú.** Pon, **desde Qt Designer**, la ayuda «Filtra la tabla por el título de las incidencias» al `Buscador`, y busca en `ui_bugtracker.py` cómo se aplica. ¿Por qué se puede, si Designer no sabe qué es un `Buscador`?

*Pista:* el *Property Editor* enseña, del widget promocionado, las propiedades de su clase base.

<details>
<summary>Solución</summary>

Con `buscador` seleccionado, la propiedad `toolTip`. Guarda y regenera; en `retranslateUi` aparece `self.buscador.setToolTip(…)`.

Se puede porque el `Buscador` **es** un `QWidget` (hereda de él): tiene todas sus propiedades, y Designer solo enseña esas. Las propias del componente, como `texto`, no salen en Designer.

</details>

## Paso 8 · Probar el Buscador con pytest-qt

**Qué se consigue.** Las pruebas automáticas del `Buscador`, en `test_buscador.py`: su valor por defecto, su propiedad, su señal, su método y unos cuantos **valores límite**. Se ejecutan con una orden y dicen si algo se ha roto.

**Lo que hay que saber.**

- **pytest** busca los archivos `test_*.py` y ejecuta sus funciones `test_*`; cada **`assert`** es una comprobación, y si es falsa, la prueba falla y pytest enseña qué esperaba y qué ha obtenido. [UD3, apartado 3](../../UD3-componentes-reutilizables/apuntes.md#3-pruebas-unitarias).
- **`qtbot`** lo añade **pytest-qt**: es una *fixture*, que pytest pasa a cada prueba que tiene un parámetro con ese nombre. Prepara Qt, hace de persona y espera señales: `addWidget` (cierra el widget al terminar), `keyClicks` (teclea), `mouseClick` (hace clic), `waitSignal` (espera, como mucho un tiempo, a que llegue una señal; `espera.args` son sus valores) y `assertNotEmitted` (falla si la señal llega).
- **Una estrategia de pruebas** dice qué se prueba: el valor por defecto, cada propiedad, cada señal, cada método y los **valores límite**: vacío, el mismo texto otra vez, espacios, un texto muy largo, tildes. Cada prueba comprueba una sola cosa y su nombre dice cuál.
- **Pasar no demuestra que esté bien**, solo que funciona con esos datos; por eso se varían. Y una prueba que nunca falla no sirve: hay que verla fallar una vez. [UD3, apartado 3](../../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).

**Qué hay que hacer.**

1. Mueve `test_buscador.py` a la carpeta del proyecto y cópiale el contenido de `pasos\paso8\test_buscador.py`:

   ```powershell
   Move-Item pasos\test_buscador.py .
   ```

2. Ejecuta las pruebas, con el entorno activado y desde la carpeta del proyecto:

   ```powershell
   python -m pytest -v
   ```

<details>
<summary><code>pasos\paso8\test_buscador.py</code></summary>

```python
"""Las pruebas del componente Buscador, con pytest y pytest-qt.

Se ejecutan desde la carpeta del proyecto, con el entorno activado: python -m pytest -v
"""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QLineEdit, QPushButton

from buscador import Buscador


def crear(qtbot):
    # Cada prueba, con un Buscador nuevo. qtbot lo cierra al terminar la prueba
    buscador = Buscador()
    qtbot.addWidget(buscador)
    return buscador


def test_valor_por_defecto(qtbot):
    buscador = crear(qtbot)
    assert buscador.texto == ""


def test_escribir_cambia_la_propiedad(qtbot):
    buscador = crear(qtbot)
    caja = buscador.findChild(QLineEdit)
    # Escribe «Error» tecla a tecla, como una persona
    qtbot.keyClicks(caja, "Error")
    assert buscador.texto == "Error"


def test_cambiar_la_propiedad_emite_la_senal(qtbot):
    buscador = crear(qtbot)
    # Espera, como mucho un segundo, a que se emita la señal dentro del bloque with
    with qtbot.waitSignal(buscador.busquedaCambiada, timeout=1000) as espera:
        buscador.texto = "Pendiente"
    # La señal lleva el texto nuevo
    assert espera.args == ["Pendiente"]


def test_limpiar_borra_el_texto_y_avisa(qtbot):
    buscador = crear(qtbot)
    buscador.show()
    buscador.texto = "Crítica"
    boton = buscador.findChild(QPushButton)
    with qtbot.waitSignal(buscador.busquedaCambiada, timeout=1000) as espera:
        qtbot.mouseClick(boton, Qt.MouseButton.LeftButton)
    assert buscador.texto == ""
    assert espera.args == [""]


def test_el_mismo_texto_no_vuelve_a_avisar(qtbot):
    # Valor límite: si el texto no cambia, no hay señal (la tabla no se filtra dos veces)
    buscador = crear(qtbot)
    buscador.texto = "Alta"
    with qtbot.assertNotEmitted(buscador.busquedaCambiada):
        buscador.texto = "Alta"


def test_los_espacios_se_conservan(qtbot):
    # Valor límite: el Buscador no recorta el texto; decide quien lo usa
    buscador = crear(qtbot)
    buscador.texto = "  Media  "
    assert buscador.texto == "  Media  "


def test_un_texto_muy_largo_se_conserva_entero(qtbot):
    # Valor límite: 1000 caracteres
    buscador = crear(qtbot)
    buscador.texto = "a" * 1000
    assert len(buscador.texto) == 1000


def test_la_etiqueta_lleva_a_la_caja(qtbot):
    # Accesibilidad: la etiqueta tiene su atajo (Alt+B) y su buddy es la caja
    buscador = crear(qtbot)
    etiqueta = buscador.findChild(QLabel)
    assert etiqueta.text() == "&Buscar:"
    assert etiqueta.buddy() is buscador.findChild(QLineEdit)
```

</details>

**Qué comprueba cada prueba**

| Prueba | Qué comprueba |
|---|---|
| `test_valor_por_defecto` | Recién creado, `texto` vale `""` |
| `test_escribir_cambia_la_propiedad` | Teclear en la caja cambia la propiedad |
| `test_cambiar_la_propiedad_emite_la_senal` | Cambiar la propiedad emite `busquedaCambiada` con el texto nuevo |
| `test_limpiar_borra_el_texto_y_avisa` | Un clic en «Limpiar» deja el texto vacío y emite la señal con `""` |
| `test_el_mismo_texto_no_vuelve_a_avisar` | Valor límite: el mismo texto otra vez no emite nada |
| `test_los_espacios_se_conservan` | Valor límite: el `Buscador` no recorta los espacios |
| `test_un_texto_muy_largo_se_conserva_entero` | Valor límite: 1000 caracteres |
| `test_la_etiqueta_lleva_a_la_caja` | Accesibilidad: la etiqueta es «&Buscar:» y su *buddy* es la caja |

**Qué cambia y por qué**

| Archivo | Antes (paso 7) | Ahora (paso 8) | Por qué |
|---|---|---|---|
| `bugtracker.ui` | — | El `toolTip` del `buscador` | El «Hazlo tú» del paso 7 |
| `test_buscador.py` | No existía | Ocho pruebas | El componente, comprobado de forma automática |

**Comprueba que…**

- `python -m pytest -v` sale con las ocho pruebas en `PASSED` y, al final, `8 passed`. En las primeras líneas sale `plugins: qt-…`: pytest-qt está instalado.
- Si en `test_escribir_cambia_la_propiedad` cambias `"Error"` por `"Erorr"` en el `assert`, esa prueba falla y pytest explica la diferencia. Déjalo bien después.
- Si en `buscador.py` cambias `self.busquedaCambiada.emit(texto)` por `pass`, fallan las pruebas de la señal. Déjalo bien después.

**Hazlo tú.** Escribe una novena prueba para el «Hazlo tú» del paso 6: «Limpiar» está desactivado con la caja vacía, se activa al escribir y se vuelve a desactivar al vaciarla. Tiene que salir `9 passed`.

*Pista:* copia una de las pruebas, cámbiale el nombre y lo que comprueba. `findChild(QPushButton)` da el botón, e `isEnabled()` dice si está activado.

<details>
<summary>Solución</summary>

Al final de `test_buscador.py`:

```python
def test_limpiar_solo_se_activa_con_texto(qtbot):
    # Valor límite: con la caja vacía no hay nada que limpiar
    buscador = crear(qtbot)
    boton = buscador.findChild(QPushButton)
    assert not boton.isEnabled()
    buscador.texto = "x"
    assert boton.isEnabled()
    buscador.texto = ""
    assert not boton.isEnabled()
```

Prueba los dos lados del límite: vacío y un solo carácter.

</details>

## Paso 9 · Recordar el tamaño y la última búsqueda

**Qué se consigue.** Al cerrar, la aplicación guarda el tamaño y la posición de la ventana y el texto del `Buscador`; al volver a abrirla, todo está como se dejó, con la tabla ya filtrada (cambio C8).

**Lo que hay que saber.**

- **`QSettings("DAM2", "bugtracker")`** guarda pares clave–valor que siguen ahí al cerrar la aplicación; en Windows, en el registro, en `HKEY_CURRENT_USER\Software\DAM2\bugtracker`. `setValue(clave, valor)` guarda y `value(clave, por_defecto)` lee: la primera vez no hay nada, y devuelve el valor por defecto (o `None`). [UD3, apartado 6](../../UD3-componentes-reutilizables/apuntes.md#6-recordar-el-estado-qsettings-y-closeevent).
- **`saveGeometry()`** y **`restoreGeometry()`** guardan y aplican el tamaño y la posición de la ventana en un solo dato.
- **`closeEvent`** es el método que Qt llama al cerrar la ventana (con la X o con `Ctrl + Q`): se redefine con ese nombre exacto para guardar, y termina con `super().closeEvent(evento)`.
- **El orden al restaurar.** `restaurar_estado()` va **al final** de `__init__`. Escribir el texto en el `Buscador` emite su señal: el proxy filtra y `mostrar_resultados` cuenta. Si se restaurase antes de cargar las incidencias, el filtro se aplicaría igual (es un estado que el proxy conserva), pero el recuento se haría con la tabla vacía y la barra diría 0. [UD3, apartado 6](../../UD3-componentes-reutilizables/apuntes.md#restaurar-el-estado-al-final).

**Qué hay que hacer.** Copia `pasos\paso9\main.py` en `main.py` y `pasos\paso9\test_buscador.py` en `test_buscador.py`.

<details>
<summary><code>pasos\paso9\main.py</code>: lo que cambia</summary>

```python
# …
from PySide6.QtCore import QLibraryInfo, QSettings, QSortFilterProxyModel, Qt, QTranslator
from PySide6.QtGui import QStandardItem, QStandardItemModel
# …
class VentanaPrincipal(QMainWindow):
    # …
    def __init__(self):
        # …
        self.cargar_incidencias()
        # Lo que se guardó al cerrar, lo último: con los datos cargados y todo conectado,
        # el filtro restaurado se aplica a la tabla y la barra de estado cuenta bien
        self.restaurar_estado()
    # …
    def restaurar_estado(self):
        # Los ajustes de esta aplicación, con el nombre de la organización y el de la aplicación.
        # En Windows se guardan en el registro: HKEY_CURRENT_USER\Software\DAM2\bugtracker
        ajustes = QSettings("DAM2", "bugtracker")
        # El tamaño y la posición de la ventana. La primera vez no hay nada guardado: None
        geometria = ajustes.value("ventana/geometria")
        if geometria is not None:
            self.restoreGeometry(geometria)
        # El último texto buscado ("" si no hay): el Buscador emite su señal y la tabla se filtra
        self.buscador.texto = ajustes.value("buscador/texto", "")

    def closeEvent(self, evento):
        # Qt llama a closeEvent al cerrar la ventana (con la X, con Ctrl+Q…): se guarda el estado
        ajustes = QSettings("DAM2", "bugtracker")
        ajustes.setValue("ventana/geometria", self.saveGeometry())
        ajustes.setValue("buscador/texto", self.buscador.texto)
        # Y después, lo que hace QMainWindow al cerrarse
        super().closeEvent(evento)
        # …
```

</details>

**Qué cambia y por qué**

| Archivo | Antes (paso 8) | Ahora (paso 9) | Por qué |
|---|---|---|---|
| `test_buscador.py` | Ocho pruebas | Nueve | El «Hazlo tú» del paso 8 |
| `main.py` | — | `QSettings` en la importación | Guardar el estado |
| `main.py` | — | `restaurar_estado`, llamado al final de `__init__` | Recuperarlo, con la ventana montada y los datos cargados |
| `main.py` | — | `closeEvent` | Guardarlo al cerrar |

**Comprueba que…**

- Cambia el tamaño de la ventana, muévela, escribe `error` en el `Buscador` y ciérrala. Al volver a abrirla, tiene el mismo tamaño y sitio, el `Buscador` dice `error`, la tabla está filtrada y la barra de estado dice «Incidencias con «error»: 1».
- Lo mismo cerrando con `Ctrl + Q`.
- En el Editor del Registro (menú Inicio → `regedit`), en `HKEY_CURRENT_USER\Software\DAM2\bugtracker`, están `buscador` (con `texto`) y `ventana` (con `geometria`).
- `python -m pytest -v` da `9 passed`.

**Hazlo tú.** Haz que también recuerde por qué columna estaba ordenada la tabla, y en qué sentido.

*Pista:* la cabecera de la tabla, `self.ui.tblIncidencias.horizontalHeader()`, tiene `saveState()` y `restoreState()`, como la ventana tiene `saveGeometry()` y `restoreGeometry()`. Hace falta guardar en un sitio y restaurar en otro.

<details>
<summary>Solución</summary>

En `closeEvent`, junto a la geometría:

```python
        ajustes.setValue("tabla/cabecera", self.ui.tblIncidencias.horizontalHeader().saveState())
```

Y en `restaurar_estado`, después de la geometría:

```python
        # La cabecera de la tabla: por qué columna se ordenaba y el ancho de cada una
        cabecera = ajustes.value("tabla/cabecera")
        if cabecera is not None:
            self.ui.tblIncidencias.horizontalHeader().restoreState(cabecera)
```

La primera vez no hay nada guardado, y `value` devuelve `None`: por eso el `if`. La cabecera guarda también el ancho de cada columna.

</details>

## Paso 10 · Documentar y empaquetar el Buscador

**Qué se consigue.** El `Buscador`, documentado (sus *docstrings*, que enseña `help()`, y un `README-buscador.md`) y empaquetado en un archivo `.whl` que se instala con `pip` en cualquier otro proyecto.

**Lo que hay que saber.**

- **Documentar.** El *docstring* de la clase dice qué hace el componente, sus parámetros, su API (propiedades, métodos y señales, con tipos y valores por defecto) y un ejemplo; el de cada método público, qué hace. `help(buscador.Buscador)` lo enseña sin abrir el archivo. El `README` lo completa para quien llega al componente por primera vez. Va dirigido a quien programa, no a quien usa la aplicación. [UD3, apartado 4](../../UD3-componentes-reutilizables/apuntes.md#documentar-y-empaquetar-un-componente).
- **Empaquetar.** `pyproject.toml` describe el paquete: cómo se construye (`[build-system]`), su nombre, versión, descripción, `README` y dependencias (`[project]`) y qué módulos lleva (`py-modules`). `python -m build` crea en `dist\` el paquete, un `.whl` (*wheel*), que otro proyecto instala con `pip install` y la ruta del archivo, junto con sus dependencias.
- **Solo entra lo que se dice:** `py-modules = ["buscador"]`. Ni `main.py` ni `bd.py` van en el paquete, y por eso el `Buscador` no puede importar nada de la aplicación: un componente reutilizable no depende de ella.
- No hay que confundirlo con `requirements.txt`, que es la lista de librerías de una **aplicación** para reproducir su entorno.

**Qué hay que hacer.**

1. Copia `pasos\paso10\buscador.py` en `buscador.py` y `pasos\paso10\main.py` en `main.py`.
2. Mira la documentación:

   ```powershell
   python -c "import buscador; help(buscador.Buscador)"
   ```

   `Espacio` avanza y `q` sale.
3. Mueve a la carpeta del proyecto los dos archivos vacíos que quedan en `pasos` y rellénalos con los de `pasos\paso10\`:

   ```powershell
   Move-Item pasos\README-buscador.md .
   Move-Item pasos\pyproject.toml .
   ```

4. Construye el paquete (descarga `setuptools` la primera vez: hace falta conexión):

   ```powershell
   python -m build
   ```

   Al final dice «Successfully built …». Deja dos carpetas: `buscador_dam.egg-info`, de trabajo, y `dist`, con `buscador_dam-0.1.0.tar.gz` (el código fuente) y `buscador_dam-0.1.0-py3-none-any.whl` (el paquete que se instala).

5. Mira qué lleva el paquete (un `.whl` es un zip):

   ```powershell
   python -m zipfile -l dist\buscador_dam-0.1.0-py3-none-any.whl
   ```

<details>
<summary><code>pasos\paso10\buscador.py</code>: lo que cambia</summary>

```python
"""El componente Buscador: una etiqueta, una caja de texto y un botón «Limpiar».

Solo depende de PySide6: no sabe nada de la aplicación que lo usa. Se crea por código,
Buscador(), o se coloca en Qt Designer con Promote to (clase Buscador, cabecera buscador.h).
"""
from PySide6.QtCore import Property, Signal
# …
class Buscador(QWidget):
    """Campo de búsqueda reutilizable: etiqueta, caja de texto y botón «Limpiar».

    Parámetros:
        parent (QWidget): el control que lo contiene. Por defecto, None.
        etiqueta (str): el texto de la etiqueta, con & delante de la letra del atajo.
            Por defecto, "&Buscar:" (Alt+B lleva a la caja).

    Propiedad:
        texto (str): el texto que se busca. Valor por defecto: "" (vacío).
    Método:
        limpiar(): borra el texto y devuelve el foco a la caja.
    Señal:
        busquedaCambiada(str): se emite cada vez que cambia el texto, con el texto nuevo.
        Si el texto no cambia, no se emite.

    El botón «Limpiar» solo está activado si hay algo escrito.

    Ejemplo:
        buscador = Buscador()
        buscador.busquedaCambiada.connect(lambda texto: print("Buscando", texto))
        layout.addWidget(buscador)
    """
    # …
    def limpiar(self):
        """Borra el texto y devuelve el foco a la caja.

        Como el texto cambia, se emite busquedaCambiada con "" (si ya estaba vacío, no).
        """
        self._caja.clear()
    # …
    # notify dice qué señal avisa de que la propiedad ha cambiado; doc es lo que muestra help()
    texto = Property(str, _get_texto, _set_texto, notify=busquedaCambiada,
                     doc="El texto que se busca (str). Valor por defecto: \"\" (vacío).")
```

</details>

<details>
<summary><code>pasos\paso10\README-buscador.md</code></summary>

````markdown
# Buscador

Componente de PySide6 para buscar: una etiqueta, una caja de texto y un botón «Limpiar». Avisa con una señal cada vez que cambia el texto, para filtrar con él una tabla, una lista o lo que haga falta. Solo depende de PySide6.

## Uso

```python
from buscador import Buscador

buscador = Buscador()
buscador.busquedaCambiada.connect(lambda texto: print("Buscando", texto))
layout.addWidget(buscador)
```

Para colocarlo en Qt Designer: un *Widget* donde tiene que ir, clic derecho → *Promote to…*, con la clase `Buscador` y la cabecera `buscador.h`.

## Interfaz

| Tipo | Nombre | Qué hace |
|---|---|---|
| Constructor | `Buscador(parent=None, etiqueta="&Buscar:")` | Crea el componente. `etiqueta` es el texto de la etiqueta, con `&` delante de la letra del atajo |
| Propiedad | `texto` (`str`) | El texto que se busca; se lee y se cambia como un atributo. Valor por defecto: `""` |
| Método | `limpiar()` | Borra el texto y devuelve el foco a la caja |
| Señal | `busquedaCambiada(str)` | Se emite cada vez que cambia el texto, con el texto nuevo |

## Accesibilidad

- `Alt` más la letra de la etiqueta (`Alt + B`, por defecto) lleva el foco a la caja.
- La caja y el botón tienen nombre accesible: la caja, el texto de su etiqueta sin `&` ni dos puntos («Buscar» con la etiqueta por defecto), y el botón, «Limpiar búsqueda».
- «Limpiar» solo está activado si hay algo escrito.

## Pruebas

En `test_buscador.py`, con pytest y pytest-qt: `python -m pytest -v`.

## Instalarlo en otro proyecto

`python -m build`, en la carpeta de `pyproject.toml`, crea `dist\buscador_dam-0.1.0-py3-none-any.whl`. En el otro proyecto, con su entorno activado: `pip install` y la ruta de ese archivo.
````

</details>

<details>
<summary><code>pasos\paso10\pyproject.toml</code></summary>

```toml
[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"

[project]
name = "buscador-dam"
version = "0.1.0"
description = "Componente Buscador para PySide6: etiqueta, caja de texto y botón Limpiar"
readme = "README-buscador.md"
requires-python = ">=3.12"
dependencies = ["PySide6-Essentials"]

[tool.setuptools]
py-modules = ["buscador"]
```

</details>

<details>
<summary><code>pasos\paso10\main.py</code>: lo que cambia</summary>

```python
# …
class VentanaPrincipal(QMainWindow):
    # …
    def restaurar_estado(self):
            # …
            self.restoreGeometry(geometria)
        # La cabecera de la tabla: por qué columna se ordenaba y el ancho de cada una
        cabecera = ajustes.value("tabla/cabecera")
        if cabecera is not None:
            self.ui.tblIncidencias.horizontalHeader().restoreState(cabecera)
        # El último texto buscado ("" si no hay): el Buscador emite su señal y la tabla se filtra
        self.buscador.texto = ajustes.value("buscador/texto", "")
    # …
    def closeEvent(self, evento):
        # …
        ajustes.setValue("ventana/geometria", self.saveGeometry())
        ajustes.setValue("tabla/cabecera", self.ui.tblIncidencias.horizontalHeader().saveState())
        ajustes.setValue("buscador/texto", self.buscador.texto)
        # …
```

</details>

**Qué cambia y por qué**

| Archivo | Antes (paso 9) | Ahora (paso 10) | Por qué |
|---|---|---|---|
| `main.py` | — | La cabecera de la tabla, guardada y restaurada | El «Hazlo tú» del paso 9 |
| `buscador.py` | El *docstring* de la clase, con la API | Además, el del módulo, los parámetros, el ejemplo, el de `limpiar()` y el `doc` de la propiedad | Quien lo use no necesita abrir el archivo |
| `README-buscador.md` | No existía | Qué es, cómo se usa, su interfaz, su accesibilidad y cómo se instala | La documentación que acompaña al componente |
| `pyproject.toml` | No existía | La descripción del paquete `buscador-dam` | Empaquetarlo |

**Comprueba que…**

- `help(buscador.Buscador)` enseña la descripción, los parámetros, la propiedad `texto` (con su `doc`), `limpiar()` con su explicación y `busquedaCambiada`.
- `dist` tiene `buscador_dam-0.1.0-py3-none-any.whl`, y su lista de archivos tiene `buscador.py` y la carpeta `buscador_dam-0.1.0.dist-info`, sin `main.py` ni `bd.py`.
- La aplicación funciona igual que en el paso 9, y `python -m pytest -v` da `9 passed`.

**Hazlo tú.** Usa el `Buscador` en **otro proyecto**: en la carpeta `C:\dam\di\contactos`, con su propio entorno, instala el `.whl` y escribe un programa, `prueba_buscador.py`, con una ventana que tenga un `Buscador` con la etiqueta «&Nombre:» y, debajo, una lista de nombres que se filtre al escribir.

*Pista:* en el otro proyecto solo hace falta `from buscador import Buscador` y su señal. Una fila de un `QListWidget` se oculta con `setHidden(True)`.

<details>
<summary>Solución</summary>

En una terminal nueva:

```powershell
New-Item -ItemType Directory -Force C:\dam\di\contactos
cd C:\dam\di\contactos
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install C:\dam\di\bugtracker\dist\buscador_dam-0.1.0-py3-none-any.whl
```

`pip` instala también `PySide6-Essentials`, porque es una dependencia del paquete. Después, `prueba_buscador.py`, en `C:\dam\di\contactos`:

```python
# Otro programa, en otra carpeta, que usa el Buscador instalado con pip: filtra una lista de nombres
import sys

from PySide6.QtWidgets import QApplication, QListWidget, QVBoxLayout, QWidget

from buscador import Buscador

NOMBRES = ["Ana", "Andrés", "Beatriz", "Carlos", "Daniela"]


def filtrar(texto):
    # Cada fila se oculta si no contiene el texto, sin distinguir mayúsculas
    for i in range(lista.count()):
        fila = lista.item(i)
        fila.setHidden(texto.lower() not in fila.text().lower())


app = QApplication(sys.argv)
ventana = QWidget()
ventana.setWindowTitle("Contactos")
# El mismo componente, con otra etiqueta: Alt+N lleva a la caja
buscador = Buscador(etiqueta="&Nombre:")
lista = QListWidget()
lista.addItems(NOMBRES)
capa = QVBoxLayout(ventana)
capa.addWidget(buscador)
capa.addWidget(lista)
# Lo único que el programa sabe del Buscador: su señal
buscador.busquedaCambiada.connect(filtrar)
ventana.show()
sys.exit(app.exec())
```

`python prueba_buscador.py` abre la ventana: `Alt + N` lleva a la caja y, al escribir `an`, quedan «Ana», «Andrés» y «Daniela». El mismo componente, sin cambiar nada, en otra aplicación: eso es **reutilizable**.

</details>

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Al activar el entorno sale «la ejecución de scripts está deshabilitada en este sistema» | Windows no deja ejecutar scripts de PowerShell, y `Activate.ps1` lo es: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, una sola vez, y se vuelve a activar ([E1](#e1--la-aplicación-de-partida)) |
| `pip install -r requirements.txt` falla al instalar las librerías | La carpeta del proyecto tiene que ser `C:\dam\di\bugtracker`: con rutas largas o dentro de OneDrive, la instalación falla |
| `ModuleNotFoundError: No module named 'PySide6'` | El entorno no está activado en esa terminal: la línea no empieza por `(.venv)`. Desde la carpeta del proyecto, `.venv\Scripts\Activate.ps1` |
| Se ha perdido el hilo o el código propio ya no funciona | Con la aplicación cerrada, desde la carpeta del proyecto, `Copy-Item pasos\pasoN\* . -Recurse -Force`, con el número del paso anterior al que se va a hacer, y desde ahí se sigue en orden |
| VS Code subraya los `import` de PySide6, aunque la aplicación arranca | VS Code usa otro intérprete: `Ctrl + Mayús + P` → «Python: Select Interpreter» → el que tiene `.venv` en su ruta |
| `can't open file '…\main.py'` | La terminal no está en la carpeta del proyecto: `cd C:\dam\di\bugtracker` |
| Los cambios no se notan | El archivo no está guardado (`Ctrl + S`: mientras no lo está, su pestaña de VS Code lleva un punto), se ha pegado en el archivo de `pasos\` en lugar del de la carpeta del proyecto, o la aplicación seguía abierta: ciérrala y vuelve a ejecutar `python main.py` |
| Windows no deja abrir Qt Designer: «Una directiva de Control de aplicaciones bloqueó este archivo» | Designer se abre y el código se genera con los programas de `.venv\Lib\site-packages\PySide6`, como dice el [paso 1](#paso-1--la-ventana-en-qt-designer) |
| Después de cambiar el diseño, la ventana sigue igual, o sale `AttributeError: 'Ui_VentanaPrincipal' object has no attribute …` | La tabla «Si no ves el cambio» del [paso 1](#paso-1--la-ventana-en-qt-designer): guardar en Designer, regenerar en la carpeta del proyecto y revisar los `objectName` |
| `ModuleNotFoundError: No module named 'buscador'` | `buscador.py` sigue en `pasos\`: se mueve a la carpeta del proyecto con `Move-Item` ([paso 6](#paso-6--el-componente-buscador)) |
| Las incidencias de ejemplo salen repetidas | `datos_ejemplo.py` se ha ejecutado más de una vez, y cada vez añade cinco. Con la aplicación cerrada, `Remove-Item bugtracker.db` y `python datos_ejemplo.py`, una sola vez |

## Lista final de comprobaciones

Con la carpeta del proyecto igual que `pasos\paso10\` (más lo generado: `bugtracker.db`, `dist` y `buscador_dam.egg-info`) y la carpeta `diseno`:

| Nº | Comprobación | Paso |
|---|---|---|
| 1 | `diseno` tiene `E2-evaluacion.md`, el wireframe (`.drawio` y sus `.png`) y `E3-rediseno.md` | E2 y E3 |
| 2 | La ventana y el diálogo están hechos en Qt Designer, y `ui_bugtracker.py` y `ui_dialogo.py` se regeneran con `pyside6-uic`, sin editarlos a mano | 1 y 4 |
| 3 | Todo se hace con el teclado: `Alt + B`, `Alt + I`, `Tab` (que sale de la tabla), los menús con `Alt + A` y `Alt + E`, `Ctrl + N`, `F2`, `Supr` y `Ctrl + Q`; cada control tiene su nombre accesible | 2 y 3 |
| 4 | Cada orden está en el menú, en la barra de herramientas y en su atajo, con su `statusTip`; Editar y Eliminar se desactivan sin selección | 3 |
| 5 | Eliminar pregunta con el título, «No» por defecto y en español | 3 |
| 6 | Un solo diálogo crea y edita; no se cierra con un título vacío o de menos de 5 caracteres | 4 |
| 7 | El `Buscador` filtra por el título y la barra de estado dice cuántas quedan; un clic en una cabecera ordena | 5, 6 y 7 |
| 8 | Con la tabla filtrada y ordenada, editar y eliminar afectan a la fila correcta (`mapToSource`) | 5 |
| 9 | El `Buscador` está en `bugtracker.ui`, promocionado, y recibe `parent` primero | 7 |
| 10 | `python -m pytest -v`, desde la carpeta del proyecto, da `9 passed` | 8 |
| 11 | Al volver a abrir, la ventana tiene el mismo tamaño, la misma búsqueda y el mismo orden | 9 |
| 12 | `help(buscador.Buscador)` enseña su documentación, `README-buscador.md` está completo y `dist` tiene el `.whl` | 10 |

## Calificación

No se entrega ningún archivo: el proyecto se califica en el ordenador de cada estudiante, al terminarlo.

- **Qué se comprueba:** la aplicación terminada, en `C:\dam\di\bugtracker`: se ejecuta, con sus pruebas, y se hacen las 12 comprobaciones de la [lista final](#lista-final-de-comprobaciones) (la mitad de la nota de la A2).
- **Cuándo:** en la semana 10 del [plan](../../README.md#plan-semanal).
- **Preguntas:** después, se responden por escrito 4 preguntas sobre el diseño de la aplicación (la otra mitad de la nota). Tratan de la evaluación y el rediseño, el código que genera Qt Designer y cómo se usa sin editarlo, Model/View con el proxy (filtrar, ordenar y saber qué incidencia hay detrás de una fila) y el componente `Buscador` (su API pública, Promote to, sus pruebas y `QSettings`).
