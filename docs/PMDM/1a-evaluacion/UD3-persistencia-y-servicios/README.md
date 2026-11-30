# PMDM · UD3 · Persistencia, conectividad y servicios del dispositivo móvil

18 % del módulo.

Cómo una app usa lo que el móvil tiene además de la pantalla: guarda datos que siguen ahí al cerrarla (una base de datos y unas preferencias), descarga datos de Internet, lee el acelerómetro y la ubicación con los permisos que hacen falta, y avisa con una notificación aunque esté cerrada. Cada miniapp trata una sola de estas cosas, primero en Flutter y después en Kotlin con Compose. Al final, las piezas se juntan en la app `valora` del proyecto 2.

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

| Miniapp | Qué se aprende | Criterios |
|---|---|---|
| [`almacen`](miniapps/01-almacen.md) | Una base de datos en el móvil: una lista de notas que se añaden y siguen ahí al cerrar la app, con sqflite en Flutter y con Room (entidad, DAO [*Data Access Object*] y base de datos) en Android | CA2.6 |
| [`ajustes`](miniapps/02-ajustes.md) | Una preferencia: un peso de 1 a 5 que se cambia con − y + y sobrevive al cierre, con shared_preferences y con DataStore | CA2.6 |
| [`descarga`](miniapps/03-descarga.md) | Datos de Internet: las valoraciones publicadas de cada evaluación, en JSON (*JavaScript Object Notation*), con los estados cargando, error y datos; con http y con Retrofit | CA2.5, CA2.10 |
| [`sensores`](miniapps/04-sensores.md) | El acelerómetro: contar las veces que se agita el móvil, escuchando el sensor solo mientras se ve la pantalla; con sensors_plus y con `SensorManager` | CA2.4 |
| [`ubicacion`](miniapps/05-ubicacion.md) | El permiso de ubicación y la posición: la distancia hasta un punto fijo, con geolocator y con el proveedor de ubicación combinada | CA2.4, CA2.10 |
| [`aviso`](miniapps/06-aviso.md) | Una notificación con su permiso, programada en segundo plano con WorkManager: llega a los 10 segundos aunque la app esté cerrada | CA2.10 |
| [Proyecto 2 · `valora`](../proyectos/2-valora/guia.md) (**A2**) | Las piezas de las miniapps, juntas en `valora`: las valoraciones y los pesos guardados en el móvil, las valoraciones publicadas de cada evaluación, agitar para recargarlas, valorar solo desde el centro y un recordatorio | CA2.4, CA2.5, CA2.6, CA2.10 |

Bluetooth (CA2.3) y la instalación en un móvil real (CA2.8) se estudian en los apuntes: el emulador no tiene Bluetooth, y las dos cosas necesitan dispositivos reales.

## Apuntes

- [Apuntes de la UD3](apuntes.md): qué se guarda en el móvil y dónde, la base de datos (sqflite y Room), las preferencias (shared_preferences y DataStore), la asincronía, HTTP (*Hypertext Transfer Protocol*) y JSON, los permisos, los sensores, la ubicación y la minimización de datos, las notificaciones y el segundo plano, Bluetooth, los mapas y la instalación en un móvil real.

## Después

- Cada pieza de las miniapps está en su propio archivo (`FilaPeso` y las funciones de `ajustes`, `descargarNotas`, la detección de sacudidas, las funciones de `ubicacion` y las de `aviso`) para usarla tal cual en una app más grande. En el [proyecto 2](../proyectos/2-valora/guia.md) se juntan en `valora`; la base de datos se escribe para las valoraciones con la misma forma que la de `almacen`.
