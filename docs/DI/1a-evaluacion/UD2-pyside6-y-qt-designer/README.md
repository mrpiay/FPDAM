# DI · UD2 · Desarrollo de interfaces gráficas con PySide6 y Qt Designer

20 % del módulo. Semanas 3 a 5, 8 y 9 de la 1ª evaluación.

Cómo funciona una aplicación de escritorio con PySide6: el entorno, el bucle de eventos, los widgets y los layouts, las señales y los slots, los datos en SQLite, los estilos, y después el editor visual Qt Designer, el código que genera, los menús, las acciones, los diálogos y el Model/View.

## Qué se consigue

Los resultados de aprendizaje (RA) y los criterios de evaluación (CA) de la programación que trabaja esta unidad:

- **RA1.** Genera interfaces gráficas de usuario mediante editores visuales utilizando las funcionalidades del editor y adaptando el código generado.
- **RA4.** Diseña interfaces gráficas identificando y aplicando criterios de usabilidad y accesibilidad.

Y sus criterios:

- **CA1.1** Se han analizado las herramientas y las librerías disponibles para la generación de interfaces gráficas.
- **CA1.2** Se ha creado una interfaz gráfica utilizando las herramientas de un editor visual.
- **CA1.3** Se han utilizado las funciones del editor para ubicar los componentes de la interfaz.
- **CA1.4** Se han modificado las propiedades de los componentes para adecuarlas a las necesidades de la aplicación.
- **CA1.5** Se ha analizado el código generado por el editor visual.
- **CA1.6** Se ha modificado el código generado por el editor visual.
- **CA1.7** Se han asociado a los eventos las acciones correspondientes.
- **CA1.8** Se ha desarrollado una aplicación que incluye la interfaz gráfica obtenida.
- Y, aplicados a la aplicación, los de la UD1: **CA4.2** a **CA4.8**.

## Dónde se trabaja

| Semana | Actividad | Qué se aprende | Criterios |
|---|---|---|---|
| 3 | [A21 · MiniDI: una ventana y su ejecutable](actividades/A21-minidi-y-su-ejecutable.md) | La primera ventana: entorno, `QApplication`, controles, señales y slots, y su `.exe` con PyInstaller | CA1.1, CA1.7 |
| 4 | [A22 · Controles y layouts](actividades/A22-controles-y-layouts.md) | Formularios, rejillas y políticas de tamaño; casillas, botones de opción, deslizador, listas desplegables y fechas | CA1.3, CA1.4 |
| 4 | [A23 · SQLite desde Python](actividades/A23-sqlite-desde-python.md) | Crear, insertar con parámetros y leer filas, mostradas en una lista; la inyección SQL | CA1.8 |
| 5 | [A24 · Menús, diálogos y ventanas](actividades/A24-menus-dialogos-y-ventanas.md) | `QMainWindow` con acciones, menú, barras y atajos; diálogos estándar y propios; una segunda ventana; iconos en `.qrc` | CA1.4–1.7, CA4.4 |
| 5 | [A25 · Hojas de estilo](actividades/A25-hojas-de-estilo.md) | QSS: selectores, colores con contraste suficiente y estados | CA1.4, CA4.7 |
| 8 | [A26 · Qt Designer](actividades/A26-qt-designer.md) | Diseñar en Qt Designer, el `.ui` por dentro, `pyside6-uic` y la lógica aparte | CA1.2–1.6 |
| 9 | [A27 · Model/View](actividades/A27-model-view.md) | `QStandardItemModel`, `QTableView` y `QSortFilterProxyModel` para buscar y ordenar | CA1.8 |

## Apuntes

- [Apuntes de la UD2](apuntes.md): PySide6 y Qt Designer, del `.ui` al código, propiedades, layouts, señales y slots, acciones, diálogos, SQLite y Model/View.
- [Ampliación](apuntes-ampliacion.md): el componente en Qt Designer (Promote to) y, para ampliar, contar con SQL (`GROUP BY`), de la UD5.

## Después

- El [cuestionario C2](C2.md), al terminar la unidad (semana 9). Se entrega por Teams y cuenta en la nota de actividades.
- Cada semana de la unidad, después de sus actividades, se aplica al [proyecto valora](../proyectos/valora/guia.md): la primera ventana (semana 3), el formulario y SQLite (4), el menú, el diálogo de pesos y los colores (5), la ventana en Qt Designer (8) y la tabla con Model/View (9).
- Lo de las semanas 3 a 5 entra en el examen parcial **P1**, y lo de las semanas 8 y 9, en el **P2**.
