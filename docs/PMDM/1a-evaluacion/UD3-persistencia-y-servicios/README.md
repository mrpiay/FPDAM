# PMDM · UD3 · Persistencia, conectividad y servicios del dispositivo móvil

18 % del módulo. Semanas 8 a 10 de la 1ª evaluación.

Cómo una app usa lo que el móvil tiene además de la pantalla: guarda datos que siguen ahí al cerrarla (una base de datos y unas preferencias), descarga datos de Internet, lee el acelerómetro y la ubicación con los permisos que hacen falta, muestra un mapa, avisa con una notificación aunque esté cerrada y conoce el estado de la red y del Bluetooth. Cada actividad trata una sola de estas cosas.

## Qué se consigue

Los resultados de aprendizaje (RA) y los criterios de evaluación (CA) de la programación que trabaja esta unidad:

- **RA2.** Desarrolla aplicaciones para dispositivos móviles analizando y empleando las tecnologías y librerías específicas.

Y sus criterios:

- **CA2.3** Se han utilizado las clases necesarias para la conexión y la comunicación con dispositivos inalámbricos.
- **CA2.4** Se han desarrollado aplicaciones que hacen uso de las funcionalidades proporcionadas por los sensores.
- **CA2.5** Se han utilizado las clases necesarias para establecer conexiones y comunicaciones HTTP y HTTPS.
- **CA2.6** Se han utilizado las clases necesarias para establecer conexiones con almacenes de datos garantizando la persistencia.
- **CA2.8** Se han empaquetado y desplegado las aplicaciones desarrolladas en dispositivos móviles reales.
- **CA2.10** Se han establecido los permisos requeridos para el funcionamiento de las aplicaciones.

## Dónde se trabaja

| Semana | Actividad | Qué se aprende | Criterios |
|---|---|---|---|
| 8 | [A31 · `almacen`](actividades/A31-almacen.md) | Una base de datos con Room: entidad, DAO y base de datos, y la lista que se actualiza sola con un `Flow` | CA2.6 |
| 8 | [A32 · `ajustes`](actividades/A32-ajustes.md) | Preferencias con DataStore: un valor que sigue ahí al cerrar la app | CA2.6 |
| 9 | [A33 · `descarga`](actividades/A33-descarga.md) | HTTP y JSON con Retrofit: los estados cargando, error y datos | CA2.5, CA2.10 |
| 9 | [A34 · `sensores`](actividades/A34-sensores.md) | El acelerómetro: contar sacudidas, escuchando solo mientras se ve la pantalla | CA2.4 |
| 9 | [A35 · `ubicacion`](actividades/A35-ubicacion.md) | El permiso en tiempo de ejecución, la posición y un mapa de OpenStreetMap con un marcador | CA2.4, CA2.10 |
| 10 | [A36 · `aviso`](actividades/A36-aviso.md) | Notificaciones: canal, permiso, aviso inmediato y aviso programado con WorkManager | CA2.10 |
| 10 | [A37 · `conectividad`](actividades/A37-conectividad.md) | El estado de la red y del Bluetooth, con sus permisos | CA2.3, CA2.10 |

## Apuntes

- [Apuntes de la UD3](apuntes.md): qué se guarda en el móvil y dónde, la base de datos con Room, las preferencias con DataStore, la asincronía, HTTP (*Hypertext Transfer Protocol*) y JSON, los permisos, los sensores, la ubicación, las notificaciones y el segundo plano, los mapas de OpenStreetMap y el estado de la red y del Bluetooth.

## Después

- El [cuestionario C3](C3.md), al terminar la unidad (semana 10). Se entrega por Teams y cuenta en la nota de actividades.
- Cada semana de la unidad, después de sus actividades, se aplica al [proyecto valora](../proyectos/valora/guia.md): las valoraciones en Room y los pesos en DataStore (semana 8), las publicadas, agitar para recargar y el centro en un mapa (9), y el recordatorio y el aviso sin conexión (10).
- Lo de la unidad entra en el examen parcial **P2**.
