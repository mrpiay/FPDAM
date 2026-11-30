# DI · UD3 · Creación de componentes visuales reutilizables

13 % del módulo. Se trabaja con el Buscador del `bugtracker` (semanas 9 y 10) y con las estrellas de `valora-qt` (semana 11) y su diálogo de pesos (semana 12).

Cómo se crea un componente propio y se reutiliza: su API pública, la interfaz de programación (*Application Programming Interface*: propiedades, métodos y señales), por composición y por herencia, en Qt Designer con Promote to, sus pruebas con pytest-qt, recordar su estado con QSettings, su documentación y su empaquetado.

## Qué se consigue

Los resultados de aprendizaje (RA) y los criterios de evaluación (CA) de la programación que trabaja esta unidad:

- **RA3.** Crea componentes visuales valorando y empleando herramientas específicas.
- **RA1.** Genera interfaces gráficas de usuario mediante editores visuales utilizando las funcionalidades del editor y adaptando el código generado.
- **RA4.** Diseña interfaces gráficas identificando y aplicando criterios de usabilidad y accesibilidad.
- **RA6.** Documenta aplicaciones seleccionando y utilizando herramientas específicas.
- **RA8.** Evalúa el funcionamiento de aplicaciones diseñando y ejecutando pruebas.

Y sus criterios:

- **CA3.1** Se han identificado las herramientas para diseño y prueba de componentes.
- **CA3.2** Se han creado componentes visuales.
- **CA3.3** Se han definido sus métodos y sus propiedades con asignación de valores por defecto.
- **CA3.4** Se han determinado los eventos a los que debe responder el componente y se les han asociado las acciones correspondientes.
- **CA3.5** Se han realizado pruebas unitarias sobre los componentes desarrollados.
- **CA3.6** Se han documentado los componentes creados.
- **CA3.7** Se han empaquetado componentes.
- **CA3.8** Se han programado aplicaciones cuya interfaz gráfica utiliza los componentes creados.
- **CA6.2** Se han generado ayudas en los formatos habituales.
- **CA8.1** Se ha establecido una estrategia de pruebas.
- Y, aplicados al componente: **CA1.3**, **CA1.7**, **CA4.2**, **CA4.5** a **CA4.7**.

## Dónde se trabaja

| Proyecto y paso | Qué se hace | Criterios |
|---|---|---|
| [`bugtracker`](../proyectos/2-bugtracker/guia.md), el Buscador | Un componente por composición, con propiedad, método y señal; Promote to | CA3.1–3.4, CA3.8 |
| `bugtracker`, el Buscador | Sus pruebas con pytest-qt, QSettings, su documentación y su paquete | CA3.5–3.7, CA6.2, CA8.1 |
| [`valora-qt`](../proyectos/3-valora-qt/guia.md), las estrellas (pasos 2 a 4) | Un componente por herencia de `QFrame`, con ratón, teclado, foco, propiedad y señal, sus pruebas con pytest-qt, y colocado en Qt Designer con Promote to | CA3.2–3.5, CA3.8 |
| `valora-qt`, paso 5 | El diálogo de pesos: un diálogo propio que valida que los pesos sumen 100, usado desde la ventana, con sus pruebas | CA3.4, CA3.5, CA3.8 |

## Apuntes

- [Apuntes de la UD3](apuntes.md): API pública, herencia y composición, propiedades y señales, pruebas con pytest y pytest-qt, documentación, empaquetado, QSettings, un componente por herencia (`SelectorNota`) y su ratón, teclado y foco.
- Promote to, en la [ampliación de la UD2](../UD2-pyside6-y-qt-designer/apuntes-ampliacion.md).

## Después

- El [cuestionario C3](../cuestionarios/C3.md), al terminar el ratón, el teclado y el foco del `SelectorNota` de `valora-qt` (paso 3, semana 11).
- La parte del `bugtracker` entra en el examen parcial **P2**, y la de `valora-qt`, en el **P3**.
