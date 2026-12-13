# DI · UD3 · Creación de componentes visuales reutilizables

13 % del módulo. Semanas 9 y 10 de la 1ª evaluación.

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

| Semana | Actividad | Qué se aprende | Criterios |
|---|---|---|---|
| 9 | [A31 · Un componente propio](actividades/A31-un-componente-propio.md) | Un componente por composición y otro por herencia, con propiedades, métodos y señales propias, ratón, teclado y foco, y en Qt Designer con *Promote to* | CA3.1–3.4, CA3.8 |
| 10 | [A32 · Probar, documentar y empaquetar](actividades/A32-probar-documentar-y-empaquetar.md) | Pruebas con pytest-qt, `QSettings`, documentación y un paquete `.whl` usado desde otro proyecto | CA3.5–3.7, CA6.2, CA8.1 |

## Apuntes

- [Apuntes de la UD3](apuntes.md): API pública, herencia y composición, propiedades y señales, pruebas con pytest y pytest-qt, documentación, empaquetado, QSettings, un componente por herencia (`SelectorNota`) y su ratón, teclado y foco.
- Promote to, en la [ampliación de la UD2](../UD2-pyside6-y-qt-designer/apuntes-ampliacion.md).

## Después

- El [cuestionario C3](C3.md), al terminar la unidad (semana 10). Se entrega por Teams y cuenta en la nota de actividades.
- Cada semana de la unidad, después de sus actividades, se aplica al [proyecto valora](../proyectos/valora/guia.md): el componente de las estrellas (semana 9) y sus pruebas, `QSettings` y su documentación (10).
- La unidad entra en el examen parcial **P2**, junto con la UD4.
