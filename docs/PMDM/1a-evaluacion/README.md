# PMDM · 1ª evaluación

Las unidades UD1 a UD4: tecnologías y entornos de desarrollo; aplicaciones móviles e interfaces de usuario; persistencia, conectividad y servicios del dispositivo móvil; y aplicaciones multimedia. Suman el 70 % del módulo. De la UD4 se trabaja en la 1ª evaluación lo que cuenta en ella (el 15 % del módulo).

## Cómo se trabaja

PMDM se aprende **construyendo**, en Kotlin con Jetpack Compose y Android Studio. Cada actividad explica la teoría que usa, justo cuando hace falta, y enlaza al apartado de los apuntes que la amplía.

- **Actividades.** Todo lo que se hace en el ordenador es una actividad: **Axy** es la actividad nº y de la unidad x (A31 es la primera de la UD3). Cada tema se aprende con una app pequeña que enseña un solo concepto, con lo mínimo necesario, y explica su **flujo** (qué ocurre y en qué orden) antes de los pasos. Se prueba en cada paso («Comprueba que…»), y al final «Hazlo tú» pide un cambio pequeño sin copiar. Flutter tiene su propia actividad, la A28, para compararlo con Compose.
- **El proyecto valora.** Un único proyecto guiado para toda la evaluación: una app que recoge valoraciones anónimas del módulo y muestra un resumen. Se presenta en la semana 1, con lo que tiene que hacer y sus requisitos, y se construye semana a semana: cada semana, después de las actividades de su tema, se añade a valora lo que ese tema permite hacer. Su [guía](proyectos/valora/guia.md) tiene un apartado por semana, con la solución de cada una. Su plantilla trae, en `valora-pasos/semanaNN/`, el proyecto tal como queda al final de cada semana.
- **El proyecto integrado.** En la semana 13, por equipos de 2 o 3, cada equipo amplía su valora con una función multimedia propia y sin solución: la planifica, se reparte el trabajo, la prueba, la documenta y la defiende en la semana 14.
- **Cuestionarios.** Uno por unidad (**C1** a **C4**), al terminarla, con preguntas sobre lo hecho en sus actividades y en valora. Hace falta tener las actividades en el ordenador.
- **Exámenes.** Un examen parcial a mitad de la evaluación (**P1**, UD1 y UD2), otro al final (**P2**, UD3 y UD4) y, dos semanas después, el examen final (**F**), con una prueba práctica y una en papel.
- **Modelos de examen.** Cada examen tiene su modelo, igual que el examen real: se enlaza en el plan, junto al examen, con sus soluciones explicadas.
- **Autoevaluación.** Entre el P2 y el final: se corrigen los fallos de los cuestionarios y de los parciales y se reflexiona sobre ellos, para preparar el final.

## Cómo se califica

| Parte | Qué es | Peso |
|---|---|---|
| **A** · Actividades | De la A11 a la A46, el proyecto valora y su ampliación en equipo. La mitad de la nota es tenerlas **instaladas** (y, la ampliación, defendida); la otra mitad, **entendidas**: los cuestionarios C1 a C4 | 20 % |
| **P** · Exámenes parciales | **P1** (UD1 y UD2) y **P2** (UD3 y UD4), en papel | 40 % |
| **R** · Autoevaluación | Una hoja de cálculo por estudiante: la corrección de los fallos de los cuestionarios, del P1 y del P2, y la reflexión sobre ellos. Se entrega antes del examen final | 10 % |
| **F** · Examen final | Una prueba práctica y una en papel, las dos en clase | 30 % |

- **Las actividades instaladas:** cada una, y también valora, está en su carpeta de `C:\dam\pmdm\`, se ejecuta en el emulador y hace lo que dice su lista final de comprobaciones. Se comprueba en el ordenador de cada estudiante en la semana 14, antes del examen final: no se entrega ningún archivo.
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

Las semanas van desde el principio del curso hasta el cierre de la evaluación. El mes es orientativo: sirve para comprobar que el plan va en plazo. PMDM tiene 7 sesiones por semana.

| Semana | Mes | Unidad | Temas | Actividades | Cuestionario | Entregas y calificación | Examen |
|---|---|---|---|---|---|---|---|
| 1 | Septiembre | [UD1](UD1-tecnologias-y-entornos/README.md) | Las herramientas; Un proyecto de Android; El flujo de trabajo; Leer un error; Los dispositivos móviles; Perfiles de dispositivo y emuladores | [A11 · `hola`](UD1-tecnologias-y-entornos/actividades/A11-hola.md) · [A12 · Tecnologías móviles](UD1-tecnologias-y-entornos/actividades/A12-tecnologias-moviles.md) · [Proyecto valora: qué hay que construir](proyectos/valora/guia.md#parte-1--qué-hay-que-construir) · [Proyecto valora, semana 1](proyectos/valora/guia.md#semana-1--qué-es-valora-y-su-proyecto) | — | — | — |
| 2 | Septiembre | [UD1](UD1-tecnologias-y-entornos/README.md) | Kotlin imprescindible; El manifiesto y los permisos; Los recursos; El ciclo de vida de una actividad; Los niveles de API | [A13 · Kotlin imprescindible](UD1-tecnologias-y-entornos/actividades/A13-kotlin-imprescindible.md) · [A14 · Anatomía de una app](UD1-tecnologias-y-entornos/actividades/A14-anatomia-de-una-app.md) · [Proyecto valora, semana 2](proyectos/valora/guia.md#semana-2--una-pantalla-fija-con-sus-recursos) | [C1](UD1-tecnologias-y-entornos/C1.md) | C1 | — |
| 3 | Septiembre | [UD2](UD2-aplicaciones-e-interfaces/README.md) | La interfaz declarativa; Componentes: reciben datos y avisan; El estado y el redibujado; El ciclo de vida y el giro de pantalla; El ViewModel | [A21 · `estrellas`](UD2-aplicaciones-e-interfaces/actividades/A21-estrellas.md) · [A22 · `giro`](UD2-aplicaciones-e-interfaces/actividades/A22-giro.md) · [Proyecto valora, semana 3](proyectos/valora/guia.md#semana-3--las-estrellas-y-el-viewmodel) | — | — | — |
| 4 | Septiembre-octubre | [UD2](UD2-aplicaciones-e-interfaces/README.md) | Formularios: validar al enviar; Navegación entre pantallas; Diálogos, avisos y menús; El tema de Material 3 | [A23 · `formulario`](UD2-aplicaciones-e-interfaces/actividades/A23-formulario.md) · [A24 · `navegacion`](UD2-aplicaciones-e-interfaces/actividades/A24-navegacion.md) · [A25 · Diálogos y Material](UD2-aplicaciones-e-interfaces/actividades/A25-dialogos-y-material.md) · [Proyecto valora, semana 4](proyectos/valora/guia.md#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema) | — | — | — |
| 5 | Octubre | [UD2](UD2-aplicaciones-e-interfaces/README.md) | Pantallas de distintos tamaños; Intents: abrir otra pantalla y otras apps | [A26 · `tableta`](UD2-aplicaciones-e-interfaces/actividades/A26-tableta.md) · [A27 · Intents](UD2-aplicaciones-e-interfaces/actividades/A27-intents.md) · [Proyecto valora, semana 5](proyectos/valora/guia.md#semana-5--el-resumen-en-una-tableta-y-compartirlo) | — | — | — |
| 6 | Octubre | [UD2](UD2-aplicaciones-e-interfaces/README.md) | Flutter: la misma idea, en Dart; Repaso del código de valora | [A28 · Flutter](UD2-aplicaciones-e-interfaces/actividades/A28-flutter.md) · [Proyecto valora, semana 6](proyectos/valora/guia.md#semana-6--repaso-antes-del-p1) | [C2](UD2-aplicaciones-e-interfaces/C2.md) | C2 | — |
| 7 | Octubre | — | Repaso de UD1 y UD2 | — | — | — | **P1** (UD1 y UD2; [modelo de examen](modelos-de-examen/modelo-P1.md)) |
| 8 | Octubre-noviembre | [UD3](UD3-persistencia-y-servicios/README.md) | Lo que se guarda en el móvil; Una base de datos: Room; Lo que tarda: asincronía; Preferencias: DataStore | [A31 · `almacen`](UD3-persistencia-y-servicios/actividades/A31-almacen.md) · [A32 · `ajustes`](UD3-persistencia-y-servicios/actividades/A32-ajustes.md) · [Proyecto valora, semana 8](proyectos/valora/guia.md#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore) | — | — | — |
| 9 | Noviembre | [UD3](UD3-persistencia-y-servicios/README.md) | Datos de Internet: HTTP y JSON; Permisos; Sensores; La ubicación; Mapas de OpenStreetMap | [A33 · `descarga`](UD3-persistencia-y-servicios/actividades/A33-descarga.md) · [A34 · `sensores`](UD3-persistencia-y-servicios/actividades/A34-sensores.md) · [A35 · `ubicacion`](UD3-persistencia-y-servicios/actividades/A35-ubicacion.md) · [Proyecto valora, semana 9](proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa) | — | — | — |
| 10 | Noviembre | [UD3](UD3-persistencia-y-servicios/README.md) | Notificaciones y segundo plano; El estado de la red y del Bluetooth | [A36 · `aviso`](UD3-persistencia-y-servicios/actividades/A36-aviso.md) · [A37 · `conectividad`](UD3-persistencia-y-servicios/actividades/A37-conectividad.md) · [Proyecto valora, semana 10](proyectos/valora/guia.md#semana-10--el-recordatorio-y-el-aviso-sin-conexión) | [C3](UD3-persistencia-y-servicios/C3.md) | C3 | — |
| 11 | Noviembre | [UD4](UD4-multimedia/README.md) | Qué es una aplicación multimedia; Los medios de la app; Reproducir un sonido; Animaciones; Dibujar con Canvas; La pantalla táctil y los gestos | [A41 · `sonido`](UD4-multimedia/actividades/A41-sonido.md) · [A42 · `animacion`](UD4-multimedia/actividades/A42-animacion.md) · [A43 · Canvas y gestos](UD4-multimedia/actividades/A43-canvas-y-gestos.md) · [Proyecto valora, semana 11](proyectos/valora/guia.md#semana-11--el-sonido-y-la-animación-al-guardar) | — | — | — |
| 12 | Noviembre-diciembre | [UD4](UD4-multimedia/README.md) | La cámara y las imágenes; Reproducir vídeo: estados, eventos y errores; Grabar audio; Generar el APK; Depurar: Logcat; Documentar | [A44 · `camara`](UD4-multimedia/actividades/A44-camara.md) · [A45 · `video`](UD4-multimedia/actividades/A45-video.md) · [A46 · Grabar audio](UD4-multimedia/actividades/A46-grabar-audio.md) · [Proyecto valora, semana 12](proyectos/valora/guia.md#semana-12--el-apk-logcat-y-la-documentación) | [C4](UD4-multimedia/C4.md) | C4 | — |
| 13 | Diciembre | [UD4](UD4-multimedia/README.md) | Proyecto integrado: ampliar valora en equipo con una función multimedia propia | [Proyecto valora, semana 13: el proyecto integrado en equipo](proyectos/valora/guia.md#semana-13--el-proyecto-integrado-en-equipo) | — | — | **P2** (UD3 y UD4, con lo de UD1 y UD2 que usan; [modelo de examen](modelos-de-examen/modelo-P2.md)) |
| 14 | Diciembre | — | Defensa del proyecto integrado; Autoevaluación: corregir los fallos de los cuestionarios, del P1 y del P2 | [Proyecto valora, semana 14: la defensa](proyectos/valora/guia.md#semana-14--la-defensa) | — | **A** (comprobación de las actividades y de valora instalados, y defensa del proyecto integrado) · **R** ([autoevaluación](autoevaluacion.xlsx)) | — |
| 15 | Diciembre | — | Repaso de UD1 a UD4 | — | — | — | **F** (prueba práctica: una ampliación de valora; prueba en papel de UD1 a UD4; [modelo de examen](modelos-de-examen/modelo-F.md)) |

## Unidades

| Unidad | Peso en el módulo | Semanas |
|---|---|---|
| [UD1 · Tecnologías y entornos de desarrollo para dispositivos móviles](UD1-tecnologias-y-entornos/README.md) | 10 % | 1 y 2 |
| [UD2 · Desarrollo de aplicaciones móviles e interfaces de usuario](UD2-aplicaciones-e-interfaces/README.md) | 20 % | 3 a 6 |
| [UD3 · Persistencia, conectividad y servicios del dispositivo móvil](UD3-persistencia-y-servicios/README.md) | 18 % | 8 a 10 |
| [UD4 · Desarrollo de aplicaciones multimedia](UD4-multimedia/README.md) | 22 % (en la 1ª evaluación, 15 %: la parte que se da) | 11 a 13 |

El proyecto valora crece con todas las unidades, de la semana 1 a la 12, y en la 13 y la 14 se amplía y se defiende en equipo. El repaso y los exámenes (semanas 7 y 13 a 15) juntan varias unidades.
