# PMDM · UD4 · Desarrollo de aplicaciones multimedia

15 % del módulo en la 1ª evaluación.

Cómo una app usa imagen, sonido, vídeo y animación: reproduce un sonido que lleva dentro, anima un elemento al cambiar su estado, hace una foto con la cámara del sistema y la convierte a JPEG (*Joint Photographic Experts Group*), y reproduce un vídeo siguiendo sus estados y sus errores. Cada miniapp trata una sola de estas cosas, primero en Flutter y después en Kotlin con Compose. Al final, el sonido y la animación se juntan en la app `valora`, y se cierra el ciclo de una app: generar el APK (*Android Package*), depurar con Logcat y documentar.

## Qué se consigue

Los resultados de aprendizaje (RA) y los criterios de evaluación (CA) de la programación que trabaja esta unidad en la 1ª evaluación:

- **RA2.** Desarrolla aplicaciones para dispositivos móviles analizando y empleando las tecnologías y librerías específicas.
- **RA3.** Desarrolla programas que integran contenidos multimedia analizando y empleando las tecnologías y las librerías específicas.

Y sus criterios:

- **CA2.8** Se han empaquetado y desplegado las aplicaciones desarrolladas en dispositivos móviles reales.
- **CA2.9** Se han documentado los procesos necesarios para el desarrollo de las aplicaciones.
- **CA3.1** Se han analizado entornos de desarrollo multimedia.
- **CA3.2** Se han reconocido las clases que permiten la captura, el procesamiento y el almacenamiento de datos multimedia.
- **CA3.3** Se han utilizado clases para la conversión de datos multimedia de un formato a otro.
- **CA3.4** Se han utilizado clases para procesar datos multimedia.
- **CA3.5** Se han utilizado clases para el control de eventos, tipos de media, excepciones etc.
- **CA3.6** Se han utilizado clases para la creación y control de animaciones.
- **CA3.7** Se han utilizado clases para reproducir contenidos multimedia.
- **CA3.8** Se han depurado y documentado los programas desarrollados.

## Dónde se trabaja

| Miniapp | Qué se aprende | Criterios |
|---|---|---|
| [`sonido`](miniapps/01-sonido.md) | Un sonido corto que va dentro de la app: el reproductor se crea, suena, avisa al acabar y se libera; con audioplayers y con `MediaPlayer`. Al final, el APK de depuración, instalado con `adb install -r` (adb, *Android Debug Bridge*) y seguido en Logcat | CA2.8, CA3.5, CA3.7, CA3.8 |
| [`animacion`](miniapps/02-animacion.md) | Una animación implícita: una estrella que crece al doble en medio segundo al cambiar un estado, y el aviso al terminar; con `AnimatedScale` y con `animateFloatAsState` | CA3.5, CA3.6 |
| [`camara`](miniapps/03-camara.md) | Una foto con la cámara del sistema, convertida a JPEG, guardada en la carpeta de la app y leída para mostrarla; con image_picker y con un lanzador de Compose | CA3.2, CA3.3, CA3.4 |
| [`video`](miniapps/04-video.md) | Un vídeo corto que va dentro de la app, con los estados del reproductor (preparando, en pausa, reproduciendo, terminado, error) y su oyente; con video_player y con Media3 | CA3.5, CA3.7 |
| [Proyecto 3 · `valora`](../proyectos/3-valora/guia.md) (**A3**) | Las piezas de `sonido` y `animacion`, juntas en `valora`: un sonido al enviar y el botón **Enviar** que crece al activarse; y el cierre del ciclo: el APK, Logcat y la documentación del proyecto | CA2.8, CA2.9, CA3.5, CA3.6, CA3.7, CA3.8 |

Los entornos y formatos multimedia (CA3.1) y la conversión y el procesado de audio y vídeo con Media3 Transformer (CA3.3, CA3.4) se estudian en los apuntes: convertir vídeo es lento y pesado para el emulador. En `sonido` y en el proyecto 3, el APK de depuración se genera y se instala en el emulador con `adb install -r`. En un móvil real (CA2.8) se instala ese mismo APK; lo que cambia es que antes se activan en el móvil las opciones de desarrollador y la depuración USB (*Universal Serial Bus*) y se conecta al ordenador ([UD3, apuntes, apartado 12](../UD3-persistencia-y-servicios/apuntes.md#12-instalar-la-app-en-un-móvil-real)).

## Apuntes

- [Apuntes de la UD4](apuntes.md): qué es una aplicación multimedia, los medios de la app (assets y res/raw), reproducir un sonido, las animaciones, la cámara y las imágenes, el vídeo con sus estados, eventos y errores, la conversión y el procesado de audio y vídeo, el APK, Logcat y la documentación.

## Después

- Cada pieza de las miniapps está en su propio archivo (`reproducirSonido`, `Crecer`, la conversión a JPEG y los estados del vídeo) para usarla tal cual en una app más grande. En el [proyecto 3](../proyectos/3-valora/guia.md), `reproducirSonido` y `Crecer` se juntan en `valora`. La foto y el vídeo se quedan fuera: las valoraciones son anónimas, y una foto o un vídeo podrían identificar a quien valora.
