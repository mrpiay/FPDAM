# PMDM · UD2 · Desarrollo de aplicaciones móviles e interfaces de usuario

20 % del módulo.

Cómo se construye la interfaz de una app con Flutter y con Jetpack Compose: la pantalla se **describe** a partir de unos datos, se divide en **componentes** que reciben datos y avisan de lo que pasa, y el **estado** hace que la pantalla se vuelva a dibujar cuando cambia. Después, qué pasa con el estado al girar el móvil, cómo se valida un formulario, cómo se pasa de una pantalla a otra y cómo se adapta la app a una tableta. Al final, las piezas se juntan en la app `valora`.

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

| Miniapp | Qué se aprende | Criterios |
|---|---|---|
| [`estrellas`](miniapps/01-estrellas.md) | Interfaz declarativa, componente y estado: cinco estrellas que, al tocarlas, cambian la nota; en Flutter (`StatefulWidget` y `setState`) y en Compose (`remember` y `mutableStateOf`) | CA1.2, CA2.1, CA2.2, CA2.7 |
| [`giro`](miniapps/02-giro.md) | El ciclo de vida y el giro de pantalla: en Android, la actividad se vuelve a crear y la nota se guarda en un ViewModel (`StateFlow`); en Flutter, la actividad sigue y solo se vuelve a ejecutar `build` | CA1.2, CA2.1, CA2.7 |
| [`formulario`](miniapps/03-formulario.md) | Validar al enviar: un comentario de hasta 280 caracteres que no puede tener un correo ni un teléfono, con el error junto al campo | CA2.2, CA2.7 |
| [`navegacion`](miniapps/04-navegacion.md) | La pila de pantallas: de la lista de módulos al detalle y vuelta atrás, con `Navigator` y con Navigation Compose | CA2.1, CA2.2, CA2.7 |
| [`tableta`](miniapps/05-tableta.md) | Adaptar la interfaz al tamaño: dos cajas, en columna en un móvil y en fila en una tableta, según el lado más corto de la pantalla, probado en dos emuladores | CA2.2, CA2.7 |
| [Proyecto 1 · `valora`](../proyectos/1-valora/guia.md) (**A1**) | Las piezas de las miniapps, juntas en una app para valorar los módulos: lista, detalle con el resumen de medias, formulario validado y giro | CA2.1, CA2.2, CA2.7 |

## Apuntes

- [Apuntes de la UD2](apuntes.md): la interfaz declarativa, los componentes que reciben datos y avisan, el estado y cómo se vuelve a dibujar la pantalla, cómo se ve ese flujo en la consola, el ciclo de vida y el giro, el ViewModel, la validación de formularios, la navegación y las pantallas de distintos tamaños.

## Después

- Cada pieza de las miniapps está en su propio archivo (`Estrellas`, `validarComentario` y `CampoComentario`, `ListaModulos`) para usarla tal cual en una app más grande: recibe lo que tiene que mostrar y avisa de lo que pasa, sin saber nada de la pantalla que la usa. En el [proyecto `valora`](../proyectos/1-valora/guia.md) se juntan.
- Las valoraciones de `valora` se pierden al cerrar la app. Guardarlas en el móvil es lo que se hace en la UD3.
