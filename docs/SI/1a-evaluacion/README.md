# SI · 1ª evaluación

Las unidades UD1 (Sistemas informáticos: hardware y software) y UD2 (Sistemas operativos: instalación), y una introducción a la terminal de Linux (el comienzo de la UD3), que se usa desde el principio en Programación y entra en el P2 y en el F. Las dos unidades suman el 35 % del módulo.

## Cómo se trabaja

- **Prácticas guiadas.** Cada tema se aprende con una práctica paso a paso, en el propio equipo o en una máquina virtual, con un «Comprueba que…» en cada paso. Cuando un paso necesita una explicación, enlaza al apartado de los apuntes que la tiene: a los apuntes se llega desde las prácticas.
- **Proyecto.** Al final, en las semanas 12 y 13, un proyecto junta las dos unidades sin nada nuevo que explicar: dos sistemas operativos en la misma máquina virtual, con arranque dual y documentados. Es la actividad guiada (**A1**) que se califica.
- **Cuestionarios.** Uno por cada unidad completa (**C1** de la UD1 y **C2** de la UD2), sobre sus apuntes y sus prácticas. La UD3 no tiene cuestionario propio en esta evaluación: las preguntas de su introducción a la terminal están en el C2.
- **Exámenes.** Un examen parcial al terminar la UD1 (**P1**), otro al terminar la UD2 (**P2**, con la introducción a la terminal) y el examen final (**F**), con todo. Para cada examen parcial hay un **simulacro**, del mismo tamaño que el examen y con las respuestas debajo de cada pregunta, y el [banco de preguntas](repaso/banco-preguntas.md), con sus [soluciones](repaso/banco-preguntas-solucion.md), tiene más preguntas del mismo tipo para practicar; en el plan, junto a cada examen parcial, se enlazan su simulacro y las preguntas del banco que le corresponden.

## Cómo se califica

| Parte | Qué es | Peso |
|---|---|---|
| **P** · Exámenes parciales | Uno al terminar la UD1 (**P1**) y otro al terminar la UD2 (**P2**, con la introducción a la terminal) | 40 % |
| **A** · Actividades guiadas | El proyecto: **A1**, el arranque dual | 20 % |
| **F** · Examen final | Toda la evaluación: UD1, UD2 y la introducción a la terminal | 30 % |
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

Las semanas van desde el principio del curso hasta el cierre de la evaluación. El mes es orientativo: sirve para comprobar que el plan va en plazo. SI tiene 6 sesiones por semana.

Siglas del plan: WSL (*Windows Subsystem for Linux*, el subsistema de Windows para Linux), RAM (*Random Access Memory*, memoria de acceso aleatorio), MAC (*Media Access Control*, la dirección física de la tarjeta de red), IP (*Internet Protocol*, la dirección en la red), GRUB (*GRand Unified Bootloader*, el gestor de arranque de Linux), ISO (la imagen ISO, un archivo con la copia exacta de un disco), NAT (*Network Address Translation*, traducción de direcciones de red), MBR (*Master Boot Record*) y GPT (*GUID Partition Table*; GUID es *Globally Unique Identifier*, identificador único global), las tablas de particiones, y FAT32 (*File Allocation Table*) y NTFS (*New Technology File System*), sistemas de archivos.

| Semana | Mes | Unidad | Temas | Actividades | Cuestionario | Entregas y calificación | Examen |
|---|---|---|---|---|---|---|---|
| 1 | Septiembre | [UD2](UD2-sistemas-operativos-instalacion/README.md) y [UD3](UD3-linux-introduccion/README.md) | Usuario normal y administrador: `sudo`; Instalar programas: `apt` | [Ubuntu, WSL, Java y VS Code](UD2-sistemas-operativos-instalacion/practicas/01-ubuntu-wsl-java-y-vscode.md) (pasos 1 a 4) | — | — | — |
| 2 | Septiembre | [UD3](UD3-linux-introduccion/README.md) (introducción) | El sistema de archivos; Órdenes básicas; Redirección y tuberías; Copiar, mover y borrar carpetas; Editar un archivo desde el terminal; Consultar y buscar dentro de los archivos; Comprimir y hacer copias de seguridad | [Gestión de archivos en la terminal](UD3-linux-introduccion/practicas/01-gestion-de-archivos-en-la-terminal.md) (pasos 1 a 7) | — | — | — |
| 3 | Septiembre | [UD1](UD1-hardware-y-software/README.md) | El sistema informático; El procesador; La memoria; Almacenamiento, fuente y periféricos; Controladores (*drivers*); El software | [Hardware y software del equipo](UD1-hardware-y-software/practicas/01-hardware-y-software-del-equipo.md) (pasos 0 a 6) | — | — | — |
| 4 | Septiembre-octubre | [UD1](UD1-hardware-y-software/README.md) | Los sistemas de numeración; Cambios de base; Operaciones aritméticas: suma y resta; Operaciones lógicas; Unidades de información | [Sistemas de numeración](UD1-hardware-y-software/practicas/02-sistemas-de-numeracion.md) (pasos 1 a 8) | — | — | — |
| 5 | Octubre | [UD2](UD2-sistemas-operativos-instalacion/README.md) | Máquinas virtuales; Instalar un sistema operativo; Discos y particiones; El arranque y los gestores de arranque (el firmware y el orden de arranque); Actualizaciones y aplicaciones | [Ubuntu Server en una máquina virtual](UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md) (pasos 0 a 4: preparar, crear la máquina, arrancarla sin sistema, instalar Ubuntu Server y actualizarlo, con una instantánea). Es la máquina que usan las prácticas siguientes | — | — | — |
| 6 | Octubre | [UD1](UD1-hardware-y-software/README.md) | Caja, fuente y placa: que todo encaje; El procesador en detalle; La memoria RAM en detalle; El almacenamiento en detalle; Tarjetas de expansión; Periféricos y conectores; Ver el hardware de un equipo (también la MAC y la IP de la máquina virtual); Mantenimiento y seguridad al manipular un equipo | [Mi equipo por dentro](UD1-hardware-y-software/practicas/03-mi-equipo-por-dentro.md) (pasos 0 a 7) | — | — | — |
| 7 | Octubre | [UD1](UD1-hardware-y-software/README.md) | La placa base; La puesta en marcha; Seguridad y prevención de riesgos | [Montaje y puesta en marcha](UD1-hardware-y-software/practicas/04-montaje-y-puesta-en-marcha.md) (pasos 1 a 5), con los equipos de prácticas del aula de informática | [C1](cuestionarios/C1.md) | C1 | **P1** (UD1; [simulacro](repaso/simulacro-P1.md) y [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |
| 8 | Octubre | [UD2](UD2-sistemas-operativos-instalacion/README.md) | Qué es un sistema operativo; Tipos de sistemas operativos; Arquitectura y familias; Licencias de software; Actualizaciones y aplicaciones | [Los sistemas operativos del equipo](UD2-sistemas-operativos-instalacion/practicas/03-los-sistemas-operativos-del-equipo.md) (pasos 0 a 5) | — | — | — |
| 9 | Noviembre | [UD2](UD2-sistemas-operativos-instalacion/README.md) | El arranque y los gestores de arranque (las piezas del arranque, el modo de recuperación y la recuperación de un arranque roto); GRUB, el gestor de arranque de Linux (el menú oculto y su configuración) | [El arranque por dentro](UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md) (pasos 1 a 5: las piezas del arranque, el menú de GRUB, el modo de recuperación, romper y recuperar el arranque, y arrancar desde la ISO) | — | — | — |
| 10 | Noviembre | [UD2](UD2-sistemas-operativos-instalacion/README.md) | NAT; Host-only (adaptador solo anfitrión); NAT y Host-only a la vez; Los puertos: a qué programa se llega; Los requisitos de Windows 11 y cómo se comprueban; La máquina virtual para Windows 11 en VirtualBox; El proceso de instalación | [Mini servidor web](UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md) (pasos 1 a 4) · Windows en una máquina virtual: [pasos 0 a 3](UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-0--comprobar-el-equipo-y-preparar-el-documento) (comprobar el equipo, crear la máquina, instalar Windows y la configuración inicial) | — | — | — |
| 11 | Noviembre | [UD2](UD2-sistemas-operativos-instalacion/README.md) | Después de instalar (actualizaciones, MBR y GPT, FAT32 y NTFS); Documentar la instalación | Windows en una máquina virtual: [pasos 4 a 6](UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-4--después-de-instalar) (después de instalar, las particiones y cerrar el documento) | [C2](cuestionarios/C2.md) | C2 | — |
| 12 | Noviembre | [UD1](UD1-hardware-y-software/README.md) y [UD2](UD2-sistemas-operativos-instalacion/README.md) | Instalar un sistema operativo; Discos y particiones (dos sistemas en el mismo disco); El proceso de instalación | **Proyecto** (arranque dual): [introducción](proyectos/proyecto-arranque-dual/guia.md#introducción) y [pasos 0 a 3](proyectos/proyecto-arranque-dual/guia.md#paso-0--planificar) (planificar, crear la máquina e instalar Windows y Ubuntu Server) | — | — | — |
| 13 | Diciembre | [UD1](UD1-hardware-y-software/README.md) y [UD2](UD2-sistemas-operativos-instalacion/README.md) | El arranque y los gestores de arranque (el arranque dual con GRUB); Documentar la instalación | **Proyecto** (arranque dual): [pasos 4 a 8](proyectos/proyecto-arranque-dual/guia.md#paso-4--el-primer-arranque-con-dos-sistemas) (el primer arranque, GRUB, las particiones desde los dos sistemas y cerrar el documento) | — | **A1** ([calificación](proyectos/proyecto-arranque-dual/guia.md#calificación)) | — |
| 14 | Diciembre | — | Repaso de la UD1, la UD2 y la introducción a la terminal | — | — | — | **P2** (UD2 y la introducción a la terminal; [simulacro](repaso/simulacro-P2.md) y [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |
| 15 | Diciembre | — | Repaso de la UD1, la UD2 y la introducción a la terminal | — | — | **R** ([autoevaluación](autoevaluacion.xlsx)) | **F** (UD1, UD2 y la introducción a la terminal; [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |

## Unidades

| Unidad | Peso en el módulo | Semanas |
|---|---|---|
| [UD1 · Sistemas informáticos: hardware y software](UD1-hardware-y-software/README.md) | 15 % | 3, 4, 6 y 7 |
| [UD2 · Sistemas operativos: instalación](UD2-sistemas-operativos-instalacion/README.md) | 20 % | 1, 5 y 8 a 11 |
| [UD3 · Linux: introducción a la terminal](UD3-linux-introduccion/README.md) | La introducción entra en el P2 y en el F; la unidad completa, con su peso, es de la 2ª evaluación | 1 y 2 |

El proyecto (semanas 12 y 13) y el repaso (semanas 14 y 15) juntan las dos unidades.
