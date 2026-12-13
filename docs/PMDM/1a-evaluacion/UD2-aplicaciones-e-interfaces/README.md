# PMDM · UD2 · Desarrollo de aplicaciones móviles e interfaces de usuario

20 % del módulo. Semanas 3 a 6 de la 1ª evaluación.

Cómo se construye la interfaz de una app con Jetpack Compose: la pantalla se **describe** a partir de unos datos, se divide en **componentes** que reciben datos y avisan de lo que pasa, y el **estado** hace que se vuelva a dibujar cuando cambia. Después, el giro y el ViewModel, los formularios, la navegación, los diálogos y el tema de Material 3, las pantallas de tableta y los intents. Al final, la misma idea en Flutter, para compararla.

## Qué se consigue

Los resultados de aprendizaje (RA) y los criterios de evaluación (CA) de la programación que trabaja esta unidad:

- **RA1.** Aplica tecnologías de desarrollo para dispositivos móviles evaluando sus características y sus capacidades.
- **RA2.** Desarrolla aplicaciones para dispositivos móviles analizando y empleando las tecnologías y librerías específicas.

Y sus criterios:

- **CA1.2** Se han identificado las tecnologías de desarrollo de aplicaciones para dispositivos móviles.
- **CA2.1** Se ha generado la estructura de clases necesaria para la aplicación.
- **CA2.2** Se han analizado y utilizado las clases que modelan ventanas, menús, alertas y controles para el desarrollo de aplicaciones gráficas sencillas.
- **CA2.7** Se han realizado pruebas de interacción usuario-aplicación para optimizar las aplicaciones desarrolladas a partir de emuladores.
- **CA2.9** Se han documentado los procesos necesarios para el desarrollo de las aplicaciones.

## Dónde se trabaja

| Semana | Actividad | Qué se aprende | Criterios |
|---|---|---|---|
| 3 | [A21 · `estrellas`](actividades/A21-estrellas.md) | Interfaz declarativa, componente y estado: cinco estrellas que cambian la nota al tocarlas (`remember` y `mutableStateOf`) | CA2.1, CA2.2, CA2.7 |
| 3 | [A22 · `giro`](actividades/A22-giro.md) | El ciclo de vida y el giro: la actividad se vuelve a crear y la nota se guarda en un ViewModel | CA2.1, CA2.7 |
| 4 | [A23 · `formulario`](actividades/A23-formulario.md) | Validar al enviar, con el error junto al campo | CA2.2, CA2.7 |
| 4 | [A24 · `navegacion`](actividades/A24-navegacion.md) | La pila de pantallas con Navigation Compose: de la lista al detalle y vuelta atrás | CA2.1, CA2.2, CA2.7 |
| 4 | [A25 · Diálogos y Material](actividades/A25-dialogos-y-material.md) | `AlertDialog`, `Snackbar`, menú en la barra superior, botón flotante y el tema de Material 3 | CA2.2, CA2.7 |
| 5 | [A26 · `tableta`](actividades/A26-tableta.md) | Adaptar la interfaz al tamaño de la pantalla, probado en dos emuladores | CA2.2, CA2.7 |
| 5 | [A27 · Intents](actividades/A27-intents.md) | Abrir otra pantalla de la app y otras apps: compartir, una web, el teléfono y un mapa | CA2.1, CA2.2 |
| 6 | [A28 · Flutter](actividades/A28-flutter.md) | La app de `estrellas` en Flutter, comparada pieza a pieza con Compose | CA1.2, CA2.9 |

## Apuntes

- [Apuntes de la UD2](apuntes.md): la interfaz declarativa, los componentes, el estado, el ciclo de vida y el giro, el ViewModel, los formularios, la navegación, las pantallas de distintos tamaños, los diálogos y los menús, el tema de Material 3, los intents y Flutter.

## Después

- El [cuestionario C2](C2.md), al terminar la unidad (semana 6). Se entrega por Teams y cuenta en la nota de actividades.
- Cada semana de la unidad, después de sus actividades, se aplica al [proyecto valora](../proyectos/valora/guia.md): valorar con estrellas y ViewModel (semana 3), las pantallas de valorar y de resumen con diálogo y tema propio (4), el resumen en tableta y compartirlo (5) y el repaso del código antes del examen (6).
- Lo de la unidad entra en el examen parcial **P1**.
