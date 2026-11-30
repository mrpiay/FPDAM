# DI · UD4 · Interfaces naturales y multimodales

26 % del módulo; en la 1ª evaluación, la parte que se da. Se trabaja en `valora-qt` (semanas 12 y 13).

Cómo se maneja una interfaz sin ratón ni teclado: tipos de interfaces naturales, aprendizaje automático (modelos ya entrenados, confianza y umbral), gestos de la mano con MediaPipe, y en teoría la voz, el cuerpo y la realidad aumentada; con criterios de diseño, manual de usuario y pruebas de integración y de regresión.

## Qué se consigue

Los resultados de aprendizaje (RA) y los criterios de evaluación (CA) de la programación que trabaja esta unidad:

- **RA2.** Genera interfaces naturales de usuario utilizando herramientas visuales.
- **RA1.** Genera interfaces gráficas de usuario mediante editores visuales utilizando las funcionalidades del editor y adaptando el código generado.
- **RA3.** Crea componentes visuales valorando y empleando herramientas específicas.
- **RA4.** Diseña interfaces gráficas identificando y aplicando criterios de usabilidad y accesibilidad.
- **RA6.** Documenta aplicaciones seleccionando y utilizando herramientas específicas.
- **RA8.** Evalúa el funcionamiento de aplicaciones diseñando y ejecutando pruebas.

Y sus criterios:

- **CA2.1** Se han identificado las herramientas disponibles para el aprendizaje automático relacionadas con las interfaces de usuario.
- **CA2.2** Se ha creado una interfaz natural de usuario utilizando las herramientas disponibles.
- **CA2.3** Se ha utilizado el reconocimiento de voz para implementar acciones en las interfaces naturales de usuario.
- **CA2.4** Se ha incorporado la detección del movimiento del cuerpo para implementar acciones en las interfaces naturales de usuario.
- **CA2.5** Se han integrado elementos de detección de partes del cuerpo para implementar acciones en las interfaces naturales de usuario.
- **CA2.6** Se ha integrado la realidad aumentada en las interfaces de usuario.
- **CA6.4** Se ha documentado la estructura de la información persistente.
- **CA6.5** Se ha confeccionado el manual de usuario y la guía de referencia.
- **CA8.2** Se han realizado pruebas de integración de los elementos.
- **CA8.3** Se han realizado pruebas de regresión.
- Y, aplicados a la aplicación: **CA1.1** a **CA1.3**, **CA1.7**, **CA1.8**, **CA3.2** a **CA3.4**, **CA3.8**, **CA4.1**, **CA4.2**, **CA4.4**, **CA4.5**, **CA4.7** a **CA4.9**.

## Dónde se trabaja

| Proyecto y paso | Qué se hace | Criterios |
|---|---|---|
| [`valora-qt`](../proyectos/3-valora-qt/guia.md), los gestos (pasos 6 a 8) | Valorar con gestos de la mano: modelo ya entrenado, confianza, umbral y confirmación; siempre con alternativa de teclado y ratón | CA2.1, CA2.2, CA2.5 |
| `valora-qt`, las pruebas y el manual (pasos 9 a 11) | El manual de usuario, la estructura de los datos guardados y las pruebas de integración y de regresión | CA6.4, CA6.5, CA8.2, CA8.3 |
| `valora-qt`, paso 6, y sus enlaces a los apuntes | La voz, el cuerpo y la realidad aumentada, en teoría | CA2.3, CA2.4, CA2.6 |

## Apuntes

- [Introducción](apuntes.md): qué es una interfaz natural, sus tipos, ventajas y límites.
- [Reconocer, diseñar y probar una interfaz natural](apuntes-reconocer-disenar-y-probar.md): aprendizaje automático, herramientas, voz, gestos, cuerpo, realidad aumentada, criterios de diseño, manual de usuario, tipos de prueba, el detector de gestos en una aplicación de Qt y cómo se prueba sin cámara.

## Después

- El [cuestionario C4](../cuestionarios/C4.md), al terminar el manual y los datos de `valora-qt` (paso 11, semana 13).
- Entra en el examen parcial **P3**, con todo `valora-qt`, y en el final.
