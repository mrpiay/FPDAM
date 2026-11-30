# DI · UD2 · Desarrollo de interfaces gráficas con PySide6 y Qt Designer

20 % del módulo. Se trabaja en `listareas`, escrito en código (semanas 3 a 6), en el `bugtracker`, con Qt Designer y Model/View (semanas 6, 8 y 9; la 7, con su evaluación y su rediseño, es de la UD1), y en `valora-qt`: el modelo y el almacén (semana 10) y la ventana en Qt Designer (semana 11).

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

| Proyecto y paso | Qué se hace | Criterios |
|---|---|---|
| [`listareas`](../proyectos/1-listareas/guia.md), paso 1 | `hola-qt`, la primera ventana: entorno, lo básico de Python y bucle de eventos | CA1.1 |
| `listareas`, paso 2 | Añadir tareas: widgets, layouts, señales y slots | CA1.7 |
| `listareas`, pasos 3 a 5 | Guardar (con `?`, y qué pasa si el texto se pega dentro del SQL (*Structured Query Language*, el lenguaje de las bases de datos)), eliminar con confirmación, editar y marcar como hecha: SQLite y mensajes | CA1.7, CA1.8, CA4.8 |
| `listareas`, pasos 6 y 7 | Teclado, mensajes y colores (QSS, *Qt Style Sheets*) | CA4.4, CA4.7 |
| [`bugtracker`](../proyectos/2-bugtracker/guia.md), E1 y pasos 1 a 5 | La aplicación por capas, la interfaz en Qt Designer, el código generado, menús, acciones, un solo diálogo y Model/View | CA1.2–1.8, CA4.3–4.6 |
| [`valora-qt`](../proyectos/3-valora-qt/guia.md), paso 1 | El modelo y el almacén: una aplicación por capas, SQLite con parámetros y sus pruebas | CA1.8 |
| `valora-qt`, paso 4 | La ventana en Qt Designer: layouts, *buddies*, orden de tabulación, acciones y el código generado con `pyside6-uic` | CA1.2–1.8 |

## Apuntes

- [Apuntes de la UD2](apuntes.md): PySide6 y Qt Designer, del `.ui` al código, propiedades, layouts, señales y slots, acciones, diálogos, SQLite y Model/View.
- [Ampliación](apuntes-ampliacion.md): el componente en Qt Designer (Promote to) y, para ampliar, contar con SQL (`GROUP BY`), de la UD5.

## Después

- El [cuestionario C2](../cuestionarios/C2.md), al terminar el Buscador en Qt Designer del `bugtracker` (paso 7, semana 9).
- La parte de `listareas` entra en el examen parcial **P1**; la del `bugtracker`, en el **P2**, y la de `valora-qt`, en el **P3**.
