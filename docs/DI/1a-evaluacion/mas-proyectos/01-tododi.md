# DI · Proyectos no guiados · TodoDI

## Introducción

**TodoDI** es un **proyecto no guiado**: aquí está lo que tiene que hacer la aplicación y cómo se comprueba, pero no los pasos. Sirve para practicar sin guía, como en la prueba práctica del examen final.

Es una lista de tareas de escritorio, hecha con Python, **PySide6** (Qt para Python) y **SQLite**: se escribe una tarea, se añade a la lista, se guarda en una base de datos y se puede eliminar. Se parece a `lecturas`, la aplicación de la actividad [A23 · SQLite desde Python](../UD2-pyside6-y-qt-designer/actividades/A23-sqlite-desde-python.md), con algo que allí no se hace: **eliminar justo la fila elegida**, aunque haya otra con el mismo texto.

Está fuera del plan de la evaluación y no se califica. Se puede hacer al terminar la semana 5 del plan, con los controles, SQLite y las hojas de estilo ya vistos.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas o por qué falla algo, no la aplicación entera. El objetivo es que la aplicación cumpla los requisitos y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Los requisitos

| Nº | Requisito |
|---|---|
| R1 | La ventana se titula «TodoDI» y tiene, de arriba abajo: un campo de texto, el botón «Añadir tarea», la lista de tareas y el botón «Eliminar tarea» |
| R2 | «Añadir tarea» pone lo escrito al final de la lista y vacía el campo. Si el campo está vacío o solo tiene espacios, no añade nada |
| R3 | Las tareas **se guardan** en una base de datos SQLite, `tareas.db`: al cerrar y volver a abrir, siguen ahí y en el mismo orden |
| R4 | «Eliminar tarea» borra **solo la tarea elegida**, de la lista y de la base de datos, aunque haya otra con el mismo texto |
| R5 | «Eliminar tarea» solo está **activado** cuando hay una tarea elegida |
| R6 | Cualquier texto se guarda tal cual, también con apóstrofos o con trozos de SQL (*Structured Query Language*, el lenguaje de las bases de datos) |
| R7 | Los **colores**: el campo, blanco; «Añadir tarea», azul con el texto blanco; la lista, gris; «Eliminar tarea», rojo con el texto blanco, y rojo claro cuando está desactivado |
| R8 | **Cada cosa en su archivo:** la ventana en `ventana.py`, todo el SQL en `bd.py`, los colores en `estilos.py` y el arranque en `main.py` |

## Con qué se empieza

No hay plantilla: se parte de **MiniDI**, la ventana vacía de la actividad [A21](../UD2-pyside6-y-qt-designer/actividades/A21-minidi-y-su-ejecutable.md). En PowerShell:

```powershell
New-Item -ItemType Directory -Force C:\dam\di\tododi
Copy-Item C:\dam\di\minidi\main.py, C:\dam\di\minidi\ventana.py, C:\dam\di\minidi\requirements.txt C:\dam\di\tododi
cd C:\dam\di\tododi
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
code .
```

El entorno `.venv` no se copia de MiniDI: se crea nuevo, porque no funciona en otra carpeta. La aplicación se ejecuta desde `C:\dam\di\tododi`, con `python main.py`.

## Dónde repasar

| Para | Apuntes |
|---|---|
| Los controles y su distribución (R1) | [UD2, apartado 3](../UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts) |
| Conectar un botón con un método (R2, R4 y R5) | [UD2, apartado 4](../UD2-pyside6-y-qt-designer/apuntes.md#4-señales-y-slots) |
| SQLite desde Python (R3) | [UD2, apartado 11](../UD2-pyside6-y-qt-designer/apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas) |
| Guardar un dato oculto en cada fila (R4) | [UD2, apartado 12](../UD2-pyside6-y-qt-designer/apuntes.md#12-las-filas-de-una-lista-roles-y-casillas) |
| Los datos, aparte del SQL (R6) | [UD2, apartado 16](../UD2-pyside6-y-qt-designer/apuntes.md#16-la-inyección-sql) |
| Las hojas de estilo (R7) | [UD2, apartado 15](../UD2-pyside6-y-qt-designer/apuntes.md#15-hojas-de-estilo-qss) |

<details>
<summary>Pista: eliminar la tarea elegida (R4 y R5)</summary>

- Por el texto no se puede saber qué tarea borrar, porque puede haber dos iguales. Lo que las distingue es el `id` que les pone la base de datos.
- Cada fila de un `QListWidget` es un `QListWidgetItem`, que puede guardar un dato que no se ve, en el rol `UserRole`: ahí va el `id`.
- Si después de añadir o eliminar se vacía la lista y se vuelve a cargar desde la base de datos, cada fila tiene siempre su `id`, también la recién añadida.
- La lista emite la señal `itemSelectionChanged` cada vez que cambia la fila elegida.

</details>

## Cómo se comprueba

Se empieza con la lista vacía y se hacen las pruebas en orden:

| Requisito | Qué se hace | Qué tiene que pasar |
|---|---|---|
| R1, R5 y R7 | Abrir la aplicación | Están los cuatro controles, en su orden y con sus colores; «Eliminar tarea» está desactivado, en rojo claro |
| R2 | Añadir «Estudiar SI», «Repasar DI» y otra vez «Estudiar SI» | La lista tiene las tres, en ese orden, y el campo queda vacío después de cada una |
| R2 | Pulsar «Añadir tarea» con el campo vacío y con tres espacios | No se añade nada |
| R3 | Cerrar la ventana y volver a abrirla | Las tres tareas siguen ahí, en el mismo orden |
| R5 y R7 | Elegir la última «Estudiar SI» | «Eliminar tarea» se activa y pasa a rojo |
| R4 y R5 | Pulsar «Eliminar tarea» | Desaparece solo la última; quedan «Estudiar SI» y «Repasar DI», y el botón se desactiva |
| R4 | Añadir «Comprar pan» y, sin cerrar la ventana, elegirla y eliminarla | Desaparece solo esa |
| R6 | Añadir `Revisar l'agenda` y `x'); DELETE FROM tareas; --` | Las dos se añaden como tareas normales y las demás siguen ahí |
| R3 y R4 | Cerrar y volver a abrir | Están las mismas cuatro tareas; las eliminadas no vuelven |
| R8 | Buscar `SELECT`, `INSERT` y `DELETE` en `ventana.py` | No hay ninguno: todo el SQL está en `bd.py` |

## La solución

La [solución](01-tododi-solucion.md) resuelve el proyecto paso a paso, con una tabla que dice qué paso corresponde a cada requisito, y trae el proyecto terminado. Se mira **después** de intentarlo.

Con la aplicación terminada, sus apartados [Hazlo tú](01-tododi-solucion.md#hazlo-tú) y [Más práctica](01-tododi-solucion.md#más-práctica) proponen tres ampliaciones, cada una con lo que debe pasar y su solución en un desplegable.
