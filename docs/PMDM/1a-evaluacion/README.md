# PMDM · 1ª evaluación

Las unidades UD1 a UD4: tecnologías y entornos de desarrollo; aplicaciones móviles e interfaces de usuario; persistencia, conectividad y servicios del dispositivo móvil; y aplicaciones multimedia. Suman el 70 % del módulo. De la UD4 se trabaja en la 1ª evaluación lo que cuenta en ella (el 15 % del módulo); la app integrada, al final del curso.

## Cómo se trabaja

PMDM se aprende con **miniapps** y **tres proyectos**. Cada miniapp enseña un solo concepto, con lo mínimo necesario, y explica su **flujo** (qué ocurre y en qué orden) antes de los pasos. Después, las piezas ya entendidas se juntan en la app `valora`, que crece de un proyecto a otro.

- **Miniapps, dos veces seguidas.** Cada miniapp se hace primero en **Flutter** (Dart y VS Code) y, a continuación, en **Kotlin con Jetpack Compose** (Android Studio), y la guía termina comparando las dos. Cada guía da cada archivo completo y un zip con los dos proyectos terminados; al final, «Hazlo tú» pide un cambio pequeño sin copiar.
- **Proyectos con plantilla y carpeta `pasos/`.** Cada proyecto parte de una plantilla que trae, en `pasos/pasoN/`, los archivos tal como quedan al final de cada paso. Los proyectos no explican nada nuevo: usan tal cual las piezas de las miniapps, primero en `valora-flutter` y después en `valora-android`.
- **Cuestionarios.** Uno por unidad (**C1** a **C4**), sobre lo que hacen las miniapps y los proyectos y sobre los apuntes. Cada uno está en el plan en la semana en que ya está hecho todo lo que pregunta.
- **Exámenes.** Un examen parcial al terminar cada proyecto (**P1**, **P2** y **P3**), con todo lo de ese proyecto y sus unidades, y el examen final (**F**), con todo. Para cada examen parcial hay un **simulacro**, del mismo tamaño que el examen y con las respuestas debajo de cada pregunta, y el [banco de preguntas](repaso/banco-preguntas.md), con sus [soluciones](repaso/banco-preguntas-solucion.md), tiene más preguntas del mismo tipo para practicar; en el plan, junto a cada examen parcial, se enlazan su simulacro y las preguntas del banco que le corresponden.

## Cómo se califica

| Parte | Qué es | Peso |
|---|---|---|
| **P** · Exámenes parciales | Uno al terminar cada proyecto: **P1**, **P2** y **P3** | 40 % |
| **A** · Actividades guiadas | Los proyectos de `valora`: **A1** (proyecto 1), **A2** (proyecto 2) y **A3** (proyecto 3) | 20 % |
| **F** · Examen final | Toda la evaluación | 30 % |
| **R** · Autoevaluación | Una hoja de cálculo por estudiante con su nivel en cada tema, el tipo de fallo, los hábitos de estudio y qué mejorar. Se entrega la semana del examen final | 10 % |

- **Cada A** se califica una vez terminada:
  - la mitad es la **implementación**: cada una de las 12 comprobaciones de su lista final que sale bien suma por sí misma;
  - la otra mitad es la **comprensión**: 4 preguntas sobre su diseño, de 2,5 puntos cada una.
- **Los exámenes P y F** duran 1 hora y 30 minutos y tienen 25 preguntas de verdadero o falso y de unir pares, de 1 punto cada una. Con 20 puntos se obtiene un 10: la nota es puntos × 10 / 20 y no pasa de 10.
  - en verdadero o falso, un acierto suma 1, un fallo resta 0,5 y en blanco es 0;
  - en unir pares, cada par vale 0,25;
  - una pregunta nunca baja de 0.
- **Los cuestionarios (C)** son obligatorios, pero no tienen nota propia. Si falta alguno, la autoevaluación (R) es un 0.
- Para aprobar hace falta al menos un 4 en la media de los P, en la de las A y en el F. Si no se llega, la nota de la evaluación es, como mucho, un 4.
- Los C y la R se entregan en la tarea de Teams de cada uno. Las A no se entregan: cada una se califica en el ordenador de cada estudiante, al terminarla, con su lista final de comprobaciones y sus 4 preguntas.
- Los C se entregan al terminar la semana en que aparecen en el plan.
- La autoevaluación (R) se hace en esta plantilla: [`autoevaluacion.xlsx`](autoevaluacion.xlsx). Tiene un tema por cada apartado de los apuntes que aparece en la columna Temas del plan.

## Plan semanal

Las semanas van desde el principio del curso hasta el cierre de la evaluación. El mes es orientativo: sirve para comprobar que el plan va en plazo. PMDM tiene 7 sesiones por semana.

| Semana | Mes | Unidad | Temas | Actividades | Cuestionario | Entregas y calificación | Examen |
|---|---|---|---|---|---|---|---|
| 1 | Septiembre | [UD1](UD1-tecnologias-y-entornos/README.md) | Nativo y multiplataforma; Las herramientas; Un proyecto de Flutter; Un proyecto de Android; El flujo de trabajo; Leer un error | [`hola`](UD1-tecnologias-y-entornos/miniapps/01-hola.md) | [C1](cuestionarios/C1.md) | C1 | — |
| 2 | Septiembre | [UD2](UD2-aplicaciones-e-interfaces/README.md) | La interfaz declarativa; Componentes: reciben datos y avisan; El estado y el redibujado; Ver el flujo en la consola | [`estrellas`](UD2-aplicaciones-e-interfaces/miniapps/01-estrellas.md) | — | — | — |
| 3 | Septiembre | [UD2](UD2-aplicaciones-e-interfaces/README.md) | El ciclo de vida y el giro de pantalla; El ViewModel: el estado fuera de la actividad; Formularios: validar al enviar | [`giro`](UD2-aplicaciones-e-interfaces/miniapps/02-giro.md) y [`formulario`](UD2-aplicaciones-e-interfaces/miniapps/03-formulario.md) | — | — | — |
| 4 | Septiembre-octubre | [UD2](UD2-aplicaciones-e-interfaces/README.md) | Navegación entre pantallas; Pantallas de distintos tamaños | [`navegacion`](UD2-aplicaciones-e-interfaces/miniapps/04-navegacion.md) y [`tableta`](UD2-aplicaciones-e-interfaces/miniapps/05-tableta.md) | — | — | — |
| 5 | Octubre | [UD2](UD2-aplicaciones-e-interfaces/README.md) | Componentes: reciben datos y avisan; El ViewModel: el estado fuera de la actividad | `valora` (proyecto 1): [introducción](proyectos/1-valora/guia.md#introducción), [pasos 1 a 4, `valora-flutter`](proyectos/1-valora/guia.md#paso-1--abrir-valora-flutter), [pasos 5 a 8, `valora-android`](proyectos/1-valora/guia.md#paso-5--abrir-valora-android) y [paso 9, comparar las dos versiones](proyectos/1-valora/guia.md#paso-9--comparar-las-dos-versiones) | [C2](cuestionarios/C2.md) | C2 y **A1** ([calificación](proyectos/1-valora/guia.md#calificación)) | — |
| 6 | Octubre | [UD3](UD3-persistencia-y-servicios/README.md) | Lo que se guarda en el móvil; Una base de datos en el móvil: sqflite y Room; Lo que tarda: asincronía | [`almacen`](UD3-persistencia-y-servicios/miniapps/01-almacen.md) | — | — | **P1** (proyecto 1 de `valora`: UD1 y UD2; [simulacro](repaso/simulacro-P1.md) y [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |
| 7 | Octubre | [UD3](UD3-persistencia-y-servicios/README.md) | Preferencias: shared_preferences y DataStore; Datos de Internet: HTTP y JSON | [`ajustes`](UD3-persistencia-y-servicios/miniapps/02-ajustes.md) y [`descarga`](UD3-persistencia-y-servicios/miniapps/03-descarga.md) | — | — | — |
| 8 | Octubre | [UD3](UD3-persistencia-y-servicios/README.md) | Sensores; Permisos; La ubicación | [`sensores`](UD3-persistencia-y-servicios/miniapps/04-sensores.md) y [`ubicacion`](UD3-persistencia-y-servicios/miniapps/05-ubicacion.md) | — | — | — |
| 9 | Noviembre | [UD3](UD3-persistencia-y-servicios/README.md) | Notificaciones y segundo plano | [`aviso`](UD3-persistencia-y-servicios/miniapps/06-aviso.md); `valora` (proyecto 2): [introducción](proyectos/2-valora/guia.md#introducción), [paso 1, abrir `valora-flutter`](proyectos/2-valora/guia.md#paso-1--abrir-valora-flutter), [paso 2, las valoraciones en la base de datos](proyectos/2-valora/guia.md#paso-2--las-valoraciones-en-la-base-de-datos) y [paso 3, los pesos y la media global](proyectos/2-valora/guia.md#paso-3--los-pesos-y-la-media-global) | — | — | — |
| 10 | Noviembre | [UD3](UD3-persistencia-y-servicios/README.md) | Bluetooth; Mapas; Instalar la app en un móvil real | `valora` (proyecto 2): [paso 4, las publicadas y agitar para recargar](proyectos/2-valora/guia.md#paso-4--las-publicadas-y-agitar-para-recargar), [paso 5, valorar desde el centro y el recordatorio](proyectos/2-valora/guia.md#paso-5--valorar-desde-el-centro-y-el-recordatorio), [pasos 6 a 10, `valora-android`](proyectos/2-valora/guia.md#paso-6--abrir-valora-android) y [paso 11, comparar las dos versiones](proyectos/2-valora/guia.md#paso-11--comparar-las-dos-versiones); los apuntes de [Bluetooth](UD3-persistencia-y-servicios/apuntes.md#10-bluetooth), [mapas](UD3-persistencia-y-servicios/apuntes.md#11-mapas) e [instalar la app en un móvil real](UD3-persistencia-y-servicios/apuntes.md#12-instalar-la-app-en-un-móvil-real) | [C3](cuestionarios/C3.md) | C3 y **A2** ([calificación](proyectos/2-valora/guia.md#calificación)) | — |
| 11 | Noviembre | [UD4](UD4-multimedia/README.md) | Qué es una aplicación multimedia; Los medios de la app: assets y res/raw; Reproducir un sonido; Generar el APK; Depurar: Logcat; Animaciones | [`sonido`](UD4-multimedia/miniapps/01-sonido.md) y [`animacion`](UD4-multimedia/miniapps/02-animacion.md) | — | — | **P2** (proyecto 2 de `valora`: UD3; [simulacro](repaso/simulacro-P2.md) y [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |
| 12 | Noviembre | [UD4](UD4-multimedia/README.md) | La cámara y las imágenes; Reproducir vídeo: estados, eventos y errores; Convertir y procesar audio y vídeo | [`camara`](UD4-multimedia/miniapps/03-camara.md) y [`video`](UD4-multimedia/miniapps/04-video.md); los apuntes de [convertir y procesar audio y vídeo](UD4-multimedia/apuntes.md#7-convertir-y-procesar-audio-y-vídeo) | — | — | — |
| 13 | Diciembre | [UD4](UD4-multimedia/README.md) | Documentar | `valora` (proyecto 3): [introducción](proyectos/3-valora/guia.md#introducción), [pasos 1 a 5, `valora-flutter`](proyectos/3-valora/guia.md#paso-1--abrir-valora-flutter), [pasos 6 a 10, `valora-android`](proyectos/3-valora/guia.md#paso-6--abrir-valora-android) y [paso 11, comparar las dos versiones](proyectos/3-valora/guia.md#paso-11--comparar-las-dos-versiones) | [C4](cuestionarios/C4.md) | C4 y **A3** ([calificación](proyectos/3-valora/guia.md#calificación)) | — |
| 14 | Diciembre | — | Repaso de UD1 a UD4 | — | — | — | **P3** (proyecto 3 de `valora`: UD4; [simulacro](repaso/simulacro-P3.md) y [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |
| 15 | Diciembre | — | Repaso de UD1 a UD4 | — | — | **R** ([autoevaluación](autoevaluacion.xlsx)) | **F** (UD1 a UD4; [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |

## Unidades

| Unidad | Peso en el módulo | Dónde se trabaja | Semanas |
|---|---|---|---|
| [UD1 · Tecnologías y entornos de desarrollo para dispositivos móviles](UD1-tecnologias-y-entornos/README.md) | 10 % | `hola` | 1 |
| [UD2 · Desarrollo de aplicaciones móviles e interfaces de usuario](UD2-aplicaciones-e-interfaces/README.md) | 20 % | `estrellas`, `giro`, `formulario`, `navegacion` y `tableta`, y el proyecto 1 de `valora` (la lista, el detalle, el formulario y el giro) | 2 a 5 |
| [UD3 · Persistencia, conectividad y servicios del dispositivo móvil](UD3-persistencia-y-servicios/README.md) | 18 % | `almacen`, `ajustes`, `descarga`, `sensores`, `ubicacion` y `aviso`, y el proyecto 2 de `valora` (las valoraciones y los pesos guardados, las publicadas, agitar, valorar desde el centro y el recordatorio) | 6 a 10 |
| [UD4 · Desarrollo de aplicaciones multimedia](UD4-multimedia/README.md) | 22 % (en la 1ª evaluación, 15 %: la parte que se da) | `sonido`, `animacion`, `camara` y `video`, y el proyecto 3 de `valora` (el sonido, la animación, el APK [*Android Package*], Logcat y la documentación) | 11 a 13 |

Cada proyecto junta las miniapps de su unidad, y el repaso (semanas 14 y 15), todas.
