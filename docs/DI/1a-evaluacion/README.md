# DI · 1ª evaluación

Las unidades UD1 a UD4: diseño, usabilidad y accesibilidad; interfaces gráficas con PySide6 y Qt Designer; componentes visuales reutilizables; e interfaces naturales. Suman el 71 % del módulo.

## Cómo se trabaja

DI se aprende **construyendo**. Cada actividad explica la teoría que usa, justo cuando hace falta, y enlaza al apartado de los apuntes que la amplía.

- **Actividades.** Todo lo que se hace en el ordenador es una actividad: **Axy** es la actividad nº y de la unidad x (A31 es la primera de la UD3). Cada tema se aprende con actividades pequeñas, paso a paso, que se prueban en cada paso («Comprueba que…»).
- **El proyecto valora.** Un único proyecto guiado para toda la evaluación: una aplicación que recoge valoraciones anónimas del módulo y muestra un resumen. Se presenta en la semana 1, con lo que tiene que hacer y sus requisitos, y se construye semana a semana: cada semana, después de las actividades de su tema, se añade a valora lo que ese tema permite hacer. Su [guía](proyectos/valora/guia.md) tiene un apartado por semana, con la solución de cada una. Su plantilla trae, en `pasos/semanaNN/`, los archivos tal como quedan al final de cada semana.
- **El proyecto integrado.** En la semana 13, por equipos de 2 o 3, cada equipo amplía su valora con una interacción natural propia y sin solución: la planifica, se reparte el trabajo, la prueba, la documenta y la defiende en la semana 14.
- **Cuestionarios.** Uno por unidad (**C1** a **C4**), al terminarla, con preguntas sobre lo hecho en sus actividades y en valora. Hace falta tener las actividades en el ordenador.
- **Exámenes.** Un examen parcial a mitad de la evaluación (**P1**, UD1 y UD2), otro al final (**P2**, UD3 y UD4) y, dos semanas después, el examen final (**F**), con una prueba práctica y una en papel.
- **Modelos de examen.** Cada examen tiene su modelo, igual que el examen real: se enlaza en el plan, junto al examen, con sus soluciones explicadas.
- **Autoevaluación.** Entre el P2 y el final: se corrigen los fallos de los cuestionarios y de los parciales y se reflexiona sobre ellos, para preparar el final.

## Cómo se califica

| Parte | Qué es | Peso |
|---|---|---|
| **A** · Actividades | De la A11 a la A45, el proyecto valora y su ampliación en equipo. La mitad de la nota es tenerlas **instaladas** (y, la ampliación, defendida); la otra mitad, **entendidas**: los cuestionarios C1 a C4 | 20 % |
| **P** · Exámenes parciales | **P1** (UD1 y UD2) y **P2** (UD3 y UD4), en papel | 40 % |
| **R** · Autoevaluación | Una hoja de cálculo por estudiante: la corrección de los fallos de los cuestionarios, del P1 y del P2, y la reflexión sobre ellos. Se entrega antes del examen final | 10 % |
| **F** · Examen final | Una prueba práctica y una en papel, las dos en clase | 30 % |

- **Las actividades instaladas:** cada una, y también valora, está en su carpeta de `C:\dam\di\`, se ejecuta y hace lo que dice su lista final de comprobaciones. Se comprueba en el ordenador de cada estudiante en la semana 14, antes del examen final: no se entrega ningún archivo.
- **Los cuestionarios (C)** se entregan en la tarea de Teams de cada uno, al terminar la semana en que aparecen en el plan.
- **Los exámenes P** duran 1 hora y 30 minutos y tienen 25 preguntas de verdadero o falso y de unir pares, de 1 punto cada una. Con 20 puntos se obtiene un 10: la nota es puntos × 10 / 20 y no pasa de 10.
  - en verdadero o falso, un acierto suma 1, un fallo resta 0,5 y en blanco es 0;
  - en unir pares, cada par vale 0,25;
  - la parte de verdadero o falso nunca baja de 0 y sus fallos no restan de unir pares.
- **El examen F** tiene dos partes, de la mitad de la nota cada una:
  - **la prueba práctica**, de 50 minutos, en el ordenador y sin solución previa: se amplía o se cambia el proyecto valora con algo nuevo. Se califica con su lista de comprobaciones: cada una que sale bien suma;
  - **la prueba en papel**, de 1 hora y 30 minutos, sobre las actividades y el proyecto valora, con las mismas reglas que los P.
- La autoevaluación (R) se hace en esta plantilla: [`autoevaluacion.xlsx`](autoevaluacion.xlsx), y se entrega en su tarea de Teams.

## Plan semanal

Las semanas van desde el principio del curso hasta el cierre de la evaluación. El mes es orientativo: sirve para comprobar que el plan va en plazo. DI tiene 7 sesiones por semana.

| Semana | Mes | Unidad | Temas | Actividades | Cuestionario | Entregas y calificación | Examen |
|---|---|---|---|---|---|---|---|
| 1 | Septiembre | [UD1](UD1-diseno-usabilidad-y-accesibilidad/README.md) | Usabilidad y experiencia de usuario; Las heurísticas de Nielsen | [A11 · Heurísticas de Nielsen](UD1-diseno-usabilidad-y-accesibilidad/actividades/A11-heuristicas-de-nielsen.md) · [Proyecto valora: qué hay que construir](proyectos/valora/guia.md#parte-1--qué-hay-que-construir) · [Proyecto valora, semana 1](proyectos/valora/guia.md#semana-1--para-quién-es-valora-y-qué-tiene-que-hacer) | — | — | — |
| 2 | Septiembre | [UD1](UD1-diseno-usabilidad-y-accesibilidad/README.md) | Accesibilidad: WCAG 2.2 y tipos de discapacidad; Del wireframe al mockup y al prototipo; Color, tipografía, imágenes e iconos | [A12 · Auditoría de accesibilidad](UD1-diseno-usabilidad-y-accesibilidad/actividades/A12-auditoria-de-accesibilidad.md) · [A13 · Del wireframe al mockup](UD1-diseno-usabilidad-y-accesibilidad/actividades/A13-del-wireframe-al-mockup.md) · [Proyecto valora, semana 2](proyectos/valora/guia.md#semana-2--el-diseño-wireframe-mockup-y-prototipo) | — | — | — |
| 3 | Septiembre | [UD2](UD2-pyside6-y-qt-designer/README.md) | Herramientas y librerías; `QApplication` y el bucle de eventos; Controles, propiedades y layouts; Señales y slots; El ejecutable: PyInstaller | [A21 · MiniDI: una ventana y su ejecutable](UD2-pyside6-y-qt-designer/actividades/A21-minidi-y-su-ejecutable.md) · [Proyecto valora, semana 3](proyectos/valora/guia.md#semana-3--la-primera-ventana) | — | — | — |
| 4 | Septiembre-octubre | [UD2](UD2-pyside6-y-qt-designer/README.md) | Controles y layouts: rejilla, formularios y políticas de tamaño; SQLite desde Python; La inyección SQL | [A22 · Controles y layouts](UD2-pyside6-y-qt-designer/actividades/A22-controles-y-layouts.md) · [A23 · SQLite desde Python](UD2-pyside6-y-qt-designer/actividades/A23-sqlite-desde-python.md) · [Proyecto valora, semana 4](proyectos/valora/guia.md#semana-4--el-formulario-sqlite-y-las-capas) | — | — | — |
| 5 | Octubre | [UD2](UD2-pyside6-y-qt-designer/README.md) | La ventana principal: acciones, menús, barras y atajos; Diálogos y varias ventanas; Iconos en un archivo de recursos; Hojas de estilo (QSS) | [A24 · Menús, diálogos y ventanas](UD2-pyside6-y-qt-designer/actividades/A24-menus-dialogos-y-ventanas.md) · [A25 · Hojas de estilo](UD2-pyside6-y-qt-designer/actividades/A25-hojas-de-estilo.md) · [Proyecto valora, semana 5](proyectos/valora/guia.md#semana-5--la-ventana-principal-el-diálogo-de-pesos-y-el-estilo) | — | — | — |
| 6 | Octubre | [UD1](UD1-diseno-usabilidad-y-accesibilidad/README.md) | La prueba con usuarios; Evaluar la usabilidad y la accesibilidad | [A14 · Prueba con usuarios](UD1-diseno-usabilidad-y-accesibilidad/actividades/A14-prueba-con-usuarios.md) · [Proyecto valora, semana 6](proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras) | [C1](UD1-diseno-usabilidad-y-accesibilidad/C1.md) | C1 | — |
| 7 | Octubre | — | Repaso de UD1 y UD2 | — | — | — | **P1** (UD1 y UD2; [modelo de examen](modelos-de-examen/modelo-P1.md)) |
| 8 | Octubre-noviembre | [UD2](UD2-pyside6-y-qt-designer/README.md) | Qt Designer: zonas, layouts, nombres y buddies; El archivo `.ui` y `pyside6-uic` | [A26 · Qt Designer](UD2-pyside6-y-qt-designer/actividades/A26-qt-designer.md) · [Proyecto valora, semana 8](proyectos/valora/guia.md#semana-8--la-ventana-en-qt-designer) | — | — | — |
| 9 | Noviembre | [UD2](UD2-pyside6-y-qt-designer/README.md) y [UD3](UD3-componentes-reutilizables/README.md) | Model/View; Qué es un componente reutilizable; Propiedades, métodos y señales propias; Ratón, teclado y foco; Un componente propio en Qt Designer | [A27 · Model/View](UD2-pyside6-y-qt-designer/actividades/A27-model-view.md) · [A31 · Un componente propio](UD3-componentes-reutilizables/actividades/A31-un-componente-propio.md) · [Proyecto valora, semana 9](proyectos/valora/guia.md#semana-9--la-tabla-y-las-estrellas) | [C2](UD2-pyside6-y-qt-designer/C2.md) | C2 | — |
| 10 | Noviembre | [UD3](UD3-componentes-reutilizables/README.md) | Pruebas unitarias con pytest-qt; Recordar el estado: `QSettings`; Documentar y empaquetar | [A32 · Probar, documentar y empaquetar](UD3-componentes-reutilizables/actividades/A32-probar-documentar-y-empaquetar.md) · [Proyecto valora, semana 10](proyectos/valora/guia.md#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación) | [C3](UD3-componentes-reutilizables/C3.md) | C3 | — |
| 11 | Noviembre | [UD4](UD4-interfaces-naturales/README.md) | Interfaces naturales: tipos, ventajas y límites; Entrenar un modelo propio; La cámara en una ventana de Qt; Los gestos de la mano | [A41 · Teachable Machine](UD4-interfaces-naturales/actividades/A41-teachable-machine.md) · [A42 · Gestos de la mano](UD4-interfaces-naturales/actividades/A42-gestos-de-la-mano.md) · [Proyecto valora, semana 11](proyectos/valora/guia.md#semana-11--valorar-con-gestos-de-la-mano) | — | — | — |
| 12 | Noviembre-diciembre | [UD4](UD4-interfaces-naturales/README.md) | Órdenes de voz; El cuerpo como entrada; Realidad aumentada con marcadores; Probar y documentar una aplicación | [A43 · La voz](UD4-interfaces-naturales/actividades/A43-la-voz.md) · [A44 · El cuerpo](UD4-interfaces-naturales/actividades/A44-el-cuerpo.md) · [A45 · Realidad aumentada](UD4-interfaces-naturales/actividades/A45-realidad-aumentada.md) · [Proyecto valora, semana 12](proyectos/valora/guia.md#semana-12--pruebas-de-integración-manual-y-datos) | [C4](UD4-interfaces-naturales/C4.md) | C4 | — |
| 13 | Diciembre | [UD4](UD4-interfaces-naturales/README.md) | Proyecto integrado: diseñar una interacción multimodal con alternativas equivalentes | [Proyecto valora, semana 13: el proyecto integrado en equipo](proyectos/valora/guia.md#semana-13--el-proyecto-integrado-en-equipo) | — | — | **P2** (UD3 y UD4, con lo de UD1 y UD2 que usan; [modelo de examen](modelos-de-examen/modelo-P2.md)) |
| 14 | Diciembre | — | Defensa del proyecto integrado; Autoevaluación: corregir los fallos de los cuestionarios, del P1 y del P2 | [Proyecto valora, semana 14: la defensa](proyectos/valora/guia.md#semana-14--la-defensa) | — | **A** (comprobación de las actividades y de valora instalados, y defensa del proyecto integrado) · **R** ([autoevaluación](autoevaluacion.xlsx)) | — |
| 15 | Diciembre | — | Repaso de UD1 a UD4 | — | — | — | **F** (prueba práctica: una ampliación de valora; prueba en papel de UD1 a UD4; [modelo de examen](modelos-de-examen/modelo-F.md)) |

## Unidades

| Unidad | Peso en el módulo | Semanas |
|---|---|---|
| [UD1 · Diseño de interfaces, experiencia de usuario y accesibilidad](UD1-diseno-usabilidad-y-accesibilidad/README.md) | 12 % | 1, 2 y 6 |
| [UD2 · Interfaces gráficas con PySide6 y Qt Designer](UD2-pyside6-y-qt-designer/README.md) | 20 % | 3 a 5, 8 y 9 |
| [UD3 · Componentes visuales reutilizables](UD3-componentes-reutilizables/README.md) | 13 % | 9 y 10 |
| [UD4 · Interfaces naturales y multimodales](UD4-interfaces-naturales/README.md) | 26 % | 11 a 13 |

El proyecto valora crece con todas las unidades, de la semana 1 a la 13, y en la 13 y la 14 se amplía y se defiende en equipo. El repaso y los exámenes (semanas 7 y 13 a 15) juntan varias unidades.
