# DI · UD4 · Interfaces naturales y multimodales

26 % del módulo. Semanas 11 a 13 de la 1ª evaluación, y la defensa del proyecto integrado en la 14.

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

| Semana | Actividad | Qué se aprende | Criterios |
|---|---|---|---|
| 11 | [A41 · Teachable Machine](actividades/A41-teachable-machine.md) | Crear, entrenar y probar un modelo propio con una herramienta visual, y usarlo desde una ventana de Qt | CA2.1, CA2.2 |
| 11 | [A42 · Gestos de la mano](actividades/A42-gestos-de-la-mano.md) | La cámara en Qt, el gesto reconocido, su confianza y un umbral, con su alternativa de teclado y ratón | CA2.2, CA2.5 |
| 12 | [A43 · La voz](actividades/A43-la-voz.md) | Órdenes de voz sin conexión con Vosk, probadas también con una grabación | CA2.3 |
| 12 | [A44 · El cuerpo](actividades/A44-el-cuerpo.md) | Puntos del cuerpo, un ángulo, un umbral y contar repeticiones | CA2.4 |
| 12 | [A45 · Realidad aumentada](actividades/A45-realidad-aumentada.md) | Detectar un marcador ArUco con la cámara y dibujar encima | CA2.6 |
| 13 y 14 | [Proyecto valora: el proyecto integrado](../proyectos/valora/guia.md) | En equipo: ampliar valora con una interacción natural propia, probarla, documentarla y defenderla | CA2.1–2.6, CA6.4, CA6.5, CA8.2, CA8.3 |

## Apuntes

- [Introducción](apuntes.md): qué es una interfaz natural, sus tipos, ventajas y límites.
- [Reconocer, diseñar y probar una interfaz natural](apuntes-reconocer-disenar-y-probar.md): aprendizaje automático, herramientas, voz, gestos, cuerpo, realidad aumentada, criterios de diseño, manual de usuario, tipos de prueba, el detector de gestos en una aplicación de Qt y cómo se prueba sin cámara.

## Después

- El [cuestionario C4](C4.md), al terminar las actividades de la unidad (semana 12). Se entrega por Teams y cuenta en la nota de actividades.
- Cada semana de la unidad, después de sus actividades, se aplica al [proyecto valora](../proyectos/valora/guia.md): valorar con gestos (semana 11), sus pruebas y su manual (12) y la ampliación en equipo (13 y 14).
- La unidad entra en el examen parcial **P2** y en el final.
