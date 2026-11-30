# DI · 1ª evaluación

Las unidades UD1 a UD4: diseño, usabilidad y accesibilidad; interfaces gráficas con PySide6 y Qt Designer; componentes visuales reutilizables; e interfaces naturales. Suman el 71 % del módulo. En la 1ª evaluación se trabaja toda la UD4 que cabe; lo demás, al final del curso.

## Cómo se trabaja

DI se aprende **construyendo tres proyectos**, de menos a más. Cada funcionalidad de un proyecto es el motivo para explicar su teoría, justo cuando hace falta, y cada paso enlaza al apartado de los apuntes que la amplía.

- **Proyectos con plantilla y carpeta `pasos/`.** La plantilla de cada proyecto trae, en `pasos/pasoN/`, los archivos tal como quedan al final de cada paso, y vacíos los archivos nuevos que el paso pide mover a su sitio. Cada paso explica qué cambia respecto al anterior y por qué, tiene su «Comprueba que…» y termina con **«Hazlo tú»**: un cambio pequeño que se hace sin copiar.
- **Cuestionarios.** Uno por unidad (**C1** a **C4**), sobre sus apuntes y lo hecho en los proyectos. Cada uno está en el plan en la semana en que ya está hecho todo lo que pregunta.
- **Exámenes.** Un examen parcial al terminar cada proyecto (**P1**, **P2** y **P3**), con todo lo de ese proyecto, y el examen final (**F**), con todo. Para cada examen parcial hay un **simulacro**, del mismo tamaño que el examen y con las respuestas debajo de cada pregunta, y el [banco de preguntas](repaso/banco-preguntas.md), con sus [soluciones](repaso/banco-preguntas-solucion.md), tiene más preguntas del mismo tipo para practicar; en el plan, junto a cada examen parcial, se enlazan su simulacro y las preguntas del banco que le corresponden.

## Cómo se califica

| Parte | Qué es | Peso |
|---|---|---|
| **P** · Exámenes parciales | Uno al terminar cada proyecto: **P1**, **P2** y **P3** | 40 % |
| **A** · Actividades guiadas | Los proyectos: **A1** `listareas`, **A2** `bugtracker` y **A3** `valora-qt` | 20 % |
| **F** · Examen final | Toda la evaluación | 30 % |
| **R** · Autoevaluación | Una hoja de cálculo por estudiante con su nivel en cada tema, el tipo de fallo, los hábitos de estudio y qué mejorar. Se entrega la semana del examen final | 10 % |

- **Cada A** se califica una vez terminada:
  - la mitad es la **implementación**: cada una de las 12 comprobaciones de su lista final que sale bien suma por sí misma;
  - la otra mitad es la **comprensión**: 4 preguntas sobre su diseño, de 2,5 puntos cada una.
- **Los exámenes P y F** duran 1 hora y 30 minutos y tienen 25 preguntas de verdadero o falso y de unir pares, de 1 punto cada una. Con 20 puntos se obtiene un 10: la nota es puntos × 10 / 20 y no pasa de 10.
  - en verdadero o falso, un acierto suma 1, un fallo resta 0,5 y en blanco es 0;
  - en unir pares, cada par vale 0,25;
  - una pregunta nunca baja de 0.
- **Los cuestionarios (C)** son obligatorios, pero no tienen nota propia. Si falta alguno, la autoevaluación (R) es un 0.
- Para aprobar hace falta al menos un 4 en la media de los P, en la de las A y en el F. Si no se llega, la nota de la evaluación es, como mucho, un 4.
- Los C y la R se entregan en la tarea de Teams de cada uno. Las A no se entregan: cada una se califica en el ordenador de cada estudiante, al terminarla, con su lista final de comprobaciones y sus 4 preguntas.
- Los C se entregan al terminar la semana en que aparecen en el plan.
- La autoevaluación (R) se hace en esta plantilla: [`autoevaluacion.xlsx`](autoevaluacion.xlsx). Tiene un tema por cada apartado de los apuntes que aparece en la columna Temas del plan.

## Plan semanal

Las semanas van desde el principio del curso hasta el cierre de la evaluación. El mes es orientativo: sirve para comprobar que el plan va en plazo. DI tiene 7 sesiones por semana.

| Semana | Mes | Unidad | Temas | Actividades | Cuestionario | Entregas y calificación | Examen |
|---|---|---|---|---|---|---|---|
| 1 | Septiembre | [UD1](UD1-diseno-usabilidad-y-accesibilidad/README.md) | Usabilidad, accesibilidad y experiencia de usuario; Las heurísticas de Nielsen | `listareas`: [introducción](proyectos/1-listareas/guia.md#introducción) y [D1, qué tiene que hacer y para quién](proyectos/1-listareas/guia.md#d1--qué-tiene-que-hacer-y-para-quién) | — | — | — |
| 2 | Septiembre | [UD1](UD1-diseno-usabilidad-y-accesibilidad/README.md) | Del boceto al prototipo; Distribuir los controles, elegirlos y darles aspecto; Menús, barras de herramientas y atajos; Accesibilidad; Estándares | `listareas`: [D2, el wireframe](proyectos/1-listareas/guia.md#d2--el-wireframe) y [D3, los criterios de accesibilidad](proyectos/1-listareas/guia.md#d3--los-criterios-de-accesibilidad) | — | — | — |
| 3 | Septiembre | [UD2](UD2-pyside6-y-qt-designer/README.md) | Herramientas y librerías; Cómo arranca una aplicación: `QApplication` y el bucle de eventos; Lo básico de Python para una ventana: clases, `self` y métodos; Controles, propiedades y layouts; Señales y slots | `listareas`: [paso 1, `hola-qt`: la primera ventana](proyectos/1-listareas/guia.md#paso-1--hola-qt-la-primera-ventana) y [paso 2, añadir tareas](proyectos/1-listareas/guia.md#paso-2--añadir-tareas) | — | — | — |
| 4 | Septiembre-octubre | [UD2](UD2-pyside6-y-qt-designer/README.md) | Datos con SQLite; SQLite desde Python: ruta, conexión y tuplas; La inyección SQL; Las filas de una lista: roles y casillas; Diálogos estándar: confirmar y pedir un texto | `listareas`: [paso 3, guardarlas en SQLite](proyectos/1-listareas/guia.md#paso-3--guardarlas-en-sqlite), [paso 4, eliminar con confirmación](proyectos/1-listareas/guia.md#paso-4--eliminar-con-confirmación) y [paso 5, editar y marcar como hecha](proyectos/1-listareas/guia.md#paso-5--editar-y-marcar-como-hecha) | — | — | — |
| 5 | Octubre | [UD1](UD1-diseno-usabilidad-y-accesibilidad/README.md) y [UD2](UD2-pyside6-y-qt-designer/README.md) | El teclado en el código: atajos, buddy y nombres accesibles; Acciones, menús y barras de herramientas; Hojas de estilo (QSS) | `listareas`: [paso 6, el teclado y los mensajes](proyectos/1-listareas/guia.md#paso-6--el-teclado-y-los-mensajes) y [paso 7, los colores](proyectos/1-listareas/guia.md#paso-7--los-colores) | — | — | — |
| 6 | Octubre | [UD1](UD1-diseno-usabilidad-y-accesibilidad/README.md) y [UD2](UD2-pyside6-y-qt-designer/README.md) | Evaluar la usabilidad y la accesibilidad; Una aplicación por capas: quién importa a quién y la interfaz de un módulo | `listareas`: [paso 8, la prueba de usabilidad](proyectos/1-listareas/guia.md#paso-8--la-prueba-de-usabilidad); `bugtracker`: [introducción](proyectos/2-bugtracker/guia.md#introducción) y [E1, la aplicación de partida](proyectos/2-bugtracker/guia.md#e1--la-aplicación-de-partida) | — | **A1** ([calificación](proyectos/1-listareas/guia.md#calificación)) | — |
| 7 | Octubre | [UD1](UD1-diseno-usabilidad-y-accesibilidad/README.md) | Accessibility Insights for Windows, paso a paso; Del análisis al rediseño | `bugtracker`: [E2, evaluación heurística y auditoría de accesibilidad](proyectos/2-bugtracker/guia.md#e2--evaluación-heurística-y-auditoría-de-accesibilidad) y [E3, el rediseño](proyectos/2-bugtracker/guia.md#e3--el-rediseño) | [C1](cuestionarios/C1.md) | C1 | **P1** (`listareas`: UD1 y UD2; [simulacro](repaso/simulacro-P1.md) y [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |
| 8 | Octubre | [UD2](UD2-pyside6-y-qt-designer/README.md) | Del diseño al código; Qt Designer paso a paso: zonas, layouts, buddies y acciones; Diálogos y validación; Un diálogo hecho en Qt Designer | `bugtracker`: [paso 1, la ventana en Qt Designer](proyectos/2-bugtracker/guia.md#paso-1--la-ventana-en-qt-designer), [paso 2, el teclado y los nombres accesibles](proyectos/2-bugtracker/guia.md#paso-2--el-teclado-y-los-nombres-accesibles), [paso 3, menús, barra de herramientas y atajos](proyectos/2-bugtracker/guia.md#paso-3--menús-barra-de-herramientas-y-atajos) y [paso 4, un solo diálogo para crear y editar](proyectos/2-bugtracker/guia.md#paso-4--un-solo-diálogo-para-crear-y-editar) | — | — | — |
| 9 | Noviembre | [UD2](UD2-pyside6-y-qt-designer/README.md) y [UD3](UD3-componentes-reutilizables/README.md) | Model/View; Qué es un componente reutilizable; Propiedades, métodos y señales propias; Usar el componente en una aplicación; Usar un componente propio desde Qt Designer | `bugtracker`: [paso 5, buscar y ordenar: Model/View](proyectos/2-bugtracker/guia.md#paso-5--buscar-y-ordenar-modelview), [paso 6, el componente Buscador](proyectos/2-bugtracker/guia.md#paso-6--el-componente-buscador) y [paso 7, el Buscador en Qt Designer](proyectos/2-bugtracker/guia.md#paso-7--el-buscador-en-qt-designer) | [C2](cuestionarios/C2.md) | C2 | — |
| 10 | Noviembre | [UD2](UD2-pyside6-y-qt-designer/README.md) y [UD3](UD3-componentes-reutilizables/README.md) | Pruebas unitarias; Recordar el estado: `QSettings` y `closeEvent`; Documentar y empaquetar | `bugtracker`: [paso 8, probar el Buscador con pytest-qt](proyectos/2-bugtracker/guia.md#paso-8--probar-el-buscador-con-pytest-qt), [paso 9, recordar el tamaño y la última búsqueda](proyectos/2-bugtracker/guia.md#paso-9--recordar-el-tamaño-y-la-última-búsqueda) y [paso 10, documentar y empaquetar el Buscador](proyectos/2-bugtracker/guia.md#paso-10--documentar-y-empaquetar-el-buscador); `valora-qt`: [introducción](proyectos/3-valora-qt/guia.md#introducción) y [paso 1, el modelo y el almacén](proyectos/3-valora-qt/guia.md#paso-1--el-modelo-y-el-almacén) | — | **A2** ([calificación](proyectos/2-bugtracker/guia.md#calificación)) | — |
| 11 | Noviembre | [UD2](UD2-pyside6-y-qt-designer/README.md) y [UD3](UD3-componentes-reutilizables/README.md) | Un componente por herencia: `SelectorNota`; Ratón, teclado y foco en un componente propio | `valora-qt`: [paso 2, las estrellas: un componente por herencia](proyectos/3-valora-qt/guia.md#paso-2--las-estrellas-un-componente-por-herencia), [paso 3, ratón, teclado y foco](proyectos/3-valora-qt/guia.md#paso-3--ratón-teclado-y-foco) y [paso 4, la ventana en Qt Designer](proyectos/3-valora-qt/guia.md#paso-4--la-ventana-en-qt-designer) | [C3](cuestionarios/C3.md) | C3 | **P2** (`bugtracker`: UD1, UD2 y UD3; [simulacro](repaso/simulacro-P2.md) y [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |
| 12 | Noviembre | [UD3](UD3-componentes-reutilizables/README.md) y [UD4](UD4-interfaces-naturales/README.md) | Interfaces naturales: tipos, ventajas y límites; Cómo reconoce un ordenador la voz, los gestos y el cuerpo; La voz; Los gestos de la mano; El cuerpo y la realidad aumentada; Una interfaz natural dentro de una aplicación de Qt; Diseñar una interfaz natural con criterio | `valora-qt`: [paso 5, el diálogo de pesos](proyectos/3-valora-qt/guia.md#paso-5--el-diálogo-de-pesos), [paso 6, ver qué reconoce el modelo](proyectos/3-valora-qt/guia.md#paso-6--ver-qué-reconoce-el-modelo), [paso 7, el detector de gestos](proyectos/3-valora-qt/guia.md#paso-7--el-detector-de-gestos) y [paso 8, valorar con gestos](proyectos/3-valora-qt/guia.md#paso-8--valorar-con-gestos) | — | — | — |
| 13 | Diciembre | [UD4](UD4-interfaces-naturales/README.md) | Documentar y probar una aplicación; Probar una aplicación con interfaz natural | `valora-qt`: [paso 9, pruebas de integración](proyectos/3-valora-qt/guia.md#paso-9--pruebas-de-integración), [paso 10, pruebas de regresión](proyectos/3-valora-qt/guia.md#paso-10--pruebas-de-regresión) y [paso 11, el manual y los datos](proyectos/3-valora-qt/guia.md#paso-11--el-manual-y-los-datos) | [C4](cuestionarios/C4.md) | C4 y **A3** ([calificación](proyectos/3-valora-qt/guia.md#calificación)) | — |
| 14 | Diciembre | — | Repaso de UD1 a UD4 | — | — | — | **P3** (`valora-qt`: UD2, UD3 y UD4; [simulacro](repaso/simulacro-P3.md) y [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |
| 15 | Diciembre | — | Repaso de UD1 a UD4 | — | — | **R** ([autoevaluación](autoevaluacion.xlsx)) | **F** (UD1 a UD4; [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |

## Unidades

| Unidad | Peso en el módulo | Dónde se trabaja | Semanas |
|---|---|---|---|
| [UD1 · Diseño de interfaces, experiencia de usuario y accesibilidad](UD1-diseno-usabilidad-y-accesibilidad/README.md) | 12 % | `listareas` (diseño, teclado, colores y prueba de usabilidad) y `bugtracker` (evaluación y rediseño) | 1, 2 y 5 a 7 |
| [UD2 · Interfaces gráficas con PySide6 y Qt Designer](UD2-pyside6-y-qt-designer/README.md) | 20 % | `listareas` (en código), `bugtracker` (con Qt Designer y Model/View) y `valora-qt` (el modelo y el almacén, la ventana en Qt Designer) | 3 a 6 y 8 a 11 |
| [UD3 · Componentes visuales reutilizables](UD3-componentes-reutilizables/README.md) | 13 % | `bugtracker` (el Buscador) y `valora-qt` (las estrellas y el diálogo de pesos) | 9 a 12 |
| [UD4 · Interfaces naturales y multimodales](UD4-interfaces-naturales/README.md) | 26 % (en la 1ª evaluación, la parte que se da) | `valora-qt` (gestos, manual de usuario y pruebas) | 12 y 13 |

Los proyectos juntan varias unidades, y el repaso (semanas 14 y 15), todas.
