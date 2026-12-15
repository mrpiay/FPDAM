# SI · 1ª evaluación

Las unidades UD1 (Sistemas informáticos: hardware y software) y UD2 (Sistemas operativos: instalación), y una introducción a la terminal de Linux (el comienzo de la UD3), que se usa desde el principio en Programación y entra en el P1 y en el F. Las dos unidades suman el 35 % del módulo.

## Cómo se trabaja

- **Actividades.** Todo lo que se hace en el equipo o en una máquina virtual es una actividad: **Axy** es la actividad nº y de la unidad x (A21 es la primera de la UD2). Cada tema se aprende con actividades pequeñas, paso a paso, con un «Comprueba que…» en cada paso. Cuando un paso necesita una explicación, enlaza al apartado de los apuntes que la tiene: a los apuntes se llega desde las actividades.
- **El proyecto valora.** Un único proyecto guiado para toda la evaluación: el **servidor de las valoraciones**, una máquina virtual con Ubuntu Server que sirve los archivos de las valoraciones publicadas. Se presenta en la semana 1, con lo que tiene que hacer y sus requisitos, y se construye semana a semana: cada semana, después de las actividades de su tema, se añade a valora lo que ese tema permite hacer. En la UD1 se elige y se justifica su hardware; en la UD2 se instala, se le da red, sirve las valoraciones, se recupera y se documenta. Su [guía](proyectos/valora/guia.md) tiene un apartado por semana, con la solución de cada una.
- **Cuestionarios.** Uno por cada unidad (**C1** de la UD1, con la introducción a la terminal, y **C2** de la UD2), al terminarla, con preguntas sobre lo hecho en sus actividades y en valora. Hace falta tener las actividades en el equipo.
- **Exámenes.** Un examen parcial al terminar la UD1 (**P1**, con la introducción a la terminal), otro al terminar la UD2 (**P2**) y, dos semanas después, el examen final (**F**), con una prueba práctica y una en papel.
- **Modelos de examen.** Cada examen tiene su modelo, igual que el examen real: se enlaza en el plan, junto al examen, con sus soluciones explicadas.
- **Autoevaluación.** Entre el P2 y el final: se corrigen los fallos de los cuestionarios y de los parciales y se reflexiona sobre ellos, para preparar el final.

## Cómo se califica

| Parte | Qué es | Peso |
|---|---|---|
| **A** · Actividades | De la A11 a la A31 y el proyecto valora. La mitad de la nota es tenerlas **instaladas**; la otra mitad, **entendidas**: los cuestionarios C1 y C2 | 20 % |
| **P** · Exámenes parciales | **P1** (UD1 y la introducción a la terminal) y **P2** (UD2), en papel | 40 % |
| **R** · Autoevaluación | Una hoja de cálculo por estudiante: la corrección de los fallos de los cuestionarios, del P1 y del P2, y la reflexión sobre ellos. Se entrega antes del examen final | 10 % |
| **F** · Examen final | Una prueba práctica y una en papel, las dos en clase | 30 % |

- **Las actividades instaladas:** cada una, y también valora, está hecha en el equipo o en su máquina virtual, con lo que dice su lista final de comprobaciones y, si lo pide, su documento en la carpeta de la actividad. Se comprueba en el ordenador de cada estudiante en la semana 14, antes del examen final: no se entrega ningún archivo.
- **Los cuestionarios (C)** se entregan en la tarea de Teams de cada uno, al terminar la semana en que aparecen en el plan.
- **Los exámenes P** duran 1 hora y 30 minutos y tienen 25 preguntas de verdadero o falso y de unir pares, de 1 punto cada una. Con 20 puntos se obtiene un 10: la nota es puntos × 10 / 20 y no pasa de 10.
  - en verdadero o falso, un acierto suma 1, un fallo resta 0,5 y en blanco es 0;
  - en unir pares, cada par vale 0,25;
  - la parte de verdadero o falso nunca baja de 0 y sus fallos no restan de unir pares.
- **El examen F** tiene dos partes, de la mitad de la nota cada una:
  - **la prueba práctica**, de 50 minutos, en el ordenador y sin solución previa: se amplía o se cambia el servidor valora con algo nuevo. Se califica con su lista de comprobaciones: cada una que sale bien suma;
  - **la prueba en papel**, de 1 hora y 30 minutos, sobre las actividades y el proyecto valora, con las mismas reglas que los P.
- La autoevaluación (R) se hace en esta plantilla: [`autoevaluacion.xlsx`](autoevaluacion.xlsx), y se entrega en su tarea de Teams.

## Plan semanal

Las semanas van desde el principio del curso hasta el cierre de la evaluación. El mes es orientativo: sirve para comprobar que el plan va en plazo. SI tiene 6 sesiones por semana.

Siglas del plan: WSL (*Windows Subsystem for Linux*, el subsistema de Windows para Linux), RAM (*Random Access Memory*, memoria de acceso aleatorio), MAC (*Media Access Control*, la dirección física de la tarjeta de red), IP (*Internet Protocol*, la dirección en la red), GRUB (*GRand Unified Bootloader*, el gestor de arranque de Linux), ISO (la imagen ISO, un archivo con la copia exacta de un disco), NAT (*Network Address Translation*, traducción de direcciones de red), MBR (*Master Boot Record*) y GPT (*GUID Partition Table*; GUID es *Globally Unique Identifier*, identificador único global), las tablas de particiones, y FAT32 (*File Allocation Table*) y NTFS (*New Technology File System*), sistemas de archivos.

| Semana | Mes | Unidad | Temas | Actividades | Cuestionario | Entregas y calificación | Examen |
|---|---|---|---|---|---|---|---|
| 1 | Septiembre | [UD2](UD2-sistemas-operativos-instalacion/README.md) y [UD3](UD3-linux-introduccion/README.md) | Usuario normal y administrador: `sudo`; Instalar programas: `apt`; Linux dentro de Windows: WSL | [A21 · Ubuntu, WSL, Java y VS Code](UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md) · [Proyecto valora: qué hay que construir](proyectos/valora/guia.md) · [Proyecto valora, semana 1](proyectos/valora/guia.md#semana-1--el-proyecto-y-sus-archivos) | — | — | — |
| 2 | Septiembre | [UD3](UD3-linux-introduccion/README.md) | El sistema de archivos; Órdenes básicas; Redirección y tuberías; Copiar, mover y borrar carpetas; Editar un archivo desde el terminal; Consultar y buscar dentro de los archivos; Comprimir y hacer copias de seguridad | [A31 · Gestión de archivos en la terminal](UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md) · [Proyecto valora, semana 2](proyectos/valora/guia.md#semana-2--ordenar-los-archivos-del-servidor) | — | — | — |
| 3 | Septiembre | [UD1](UD1-hardware-y-software/README.md) | Breve historia de los ordenadores; Tipos de sistemas informáticos; Cómo ejecuta un programa la CPU; El sistema informático; El procesador; La memoria; Almacenamiento, fuente y periféricos; Controladores (*drivers*); El software | [A11 · Historia y tipos de sistemas informáticos](UD1-hardware-y-software/actividades/A11-historia-y-tipos-de-sistemas-informaticos.md) · [A12 · Hardware y software del equipo](UD1-hardware-y-software/actividades/A12-hardware-y-software-del-equipo.md) · [Proyecto valora, semana 3](proyectos/valora/guia.md#semana-3--qué-tipo-de-sistema-es-un-servidor) | — | — | — |
| 4 | Septiembre-octubre | [UD1](UD1-hardware-y-software/README.md) | Los sistemas de numeración; Cambios de base; Operaciones aritméticas: suma y resta; Operaciones lógicas; Unidades de información | [A13 · Sistemas de numeración](UD1-hardware-y-software/actividades/A13-sistemas-de-numeracion.md) · [Proyecto valora, semana 4](proyectos/valora/guia.md#semana-4--cuánto-ocupan-las-valoraciones) | — | — | — |
| 5 | Octubre | [UD1](UD1-hardware-y-software/README.md) | Caja, fuente y placa; El procesador, la memoria RAM y el almacenamiento en detalle; Tarjetas de expansión; Periféricos y conectores; Ver el hardware de un equipo; El hardware de los dispositivos móviles; Instalar y configurar periféricos | [A14 · Mi equipo por dentro](UD1-hardware-y-software/actividades/A14-mi-equipo-por-dentro.md) · [A15 · Periféricos](UD1-hardware-y-software/actividades/A15-perifericos.md) · [Proyecto valora, semana 5](proyectos/valora/guia.md#semana-5--los-componentes-y-los-periféricos) | — | — | — |
| 6 | Octubre | [UD1](UD1-hardware-y-software/README.md) | La placa base; La puesta en marcha; Mantenimiento y seguridad al manipular un equipo; Seguridad y prevención de riesgos | [A16 · Montaje y puesta en marcha](UD1-hardware-y-software/actividades/A16-montaje-y-puesta-en-marcha.md), con los equipos de prácticas del aula de informática · [Proyecto valora, semana 6](proyectos/valora/guia.md#semana-6--presupuesto-montaje-y-seguridad) | [C1](UD1-hardware-y-software/C1.md) | C1 | — |
| 7 | Octubre | — | Repaso de la UD1 y de la introducción a la terminal | — | — | — | **P1** (UD1 y la introducción a la terminal; [modelo de examen](modelos-de-examen/modelo-P1.md)) |
| 8 | Octubre-noviembre | [UD2](UD2-sistemas-operativos-instalacion/README.md) | Qué es un sistema operativo: sus funciones, una a una; Tipos de sistemas operativos; Arquitectura y familias; La evolución histórica; Comparar sistemas: requisitos, uso y licencia; Licencias de software | [A22 · Los sistemas operativos del equipo](UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md) · [Proyecto valora, semana 8](proyectos/valora/guia.md#semana-8--el-sistema-operativo-del-servidor) | — | — | — |
| 9 | Noviembre | [UD2](UD2-sistemas-operativos-instalacion/README.md) | Máquinas virtuales; Los contenedores; Instalar un sistema operativo; Discos y particiones; Actualizaciones y aplicaciones | [A23 · Ubuntu Server en una máquina virtual](UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md) · [Proyecto valora, semana 9](proyectos/valora/guia.md#semana-9--instalar-el-servidor-en-una-máquina-virtual) | — | — | — |
| 10 | Noviembre | [UD2](UD2-sistemas-operativos-instalacion/README.md) y [UD1](UD1-hardware-y-software/README.md) | El arranque y los gestores de arranque; GRUB, el gestor de arranque de Linux; Los modos de red: NAT y Host-only; Comprobar la conectividad con `ping`; Los puertos | [A24 · El arranque por dentro](UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md) · [A25 · Mini servidor web](UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md) · [Proyecto valora, semana 10](proyectos/valora/guia.md#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos) | — | — | — |
| 11 | Noviembre | [UD2](UD2-sistemas-operativos-instalacion/README.md) | Windows: versiones y requisitos; La máquina virtual para Windows 11; El proceso de instalación; Después de instalar: actualizaciones, aplicaciones y puntos de restauración; Documentar la instalación | [A26 · Windows en una máquina virtual](UD2-sistemas-operativos-instalacion/actividades/A26-windows-en-una-maquina-virtual.md) · [Proyecto valora, semana 11](proyectos/valora/guia.md#semana-11--actualizar-el-servidor-y-documentar-su-instalación) | — | — | — |
| 12 | Noviembre-diciembre | [UD2](UD2-sistemas-operativos-instalacion/README.md) | Discos y particiones: dos sistemas en el mismo disco; El arranque dual con GRUB; Documentar la instalación | [A27 · El arranque dual](UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md) · [Proyecto valora, semana 12](proyectos/valora/guia.md#semana-12--romper-recuperar-y-cerrar-el-documento) | [C2](UD2-sistemas-operativos-instalacion/C2.md) | C2 | — |
| 13 | Diciembre | — | Repaso de la UD2 | — | — | — | **P2** (UD2, con lo de la UD1 y de la terminal que usa; [modelo de examen](modelos-de-examen/modelo-P2.md)) |
| 14 | Diciembre | — | Autoevaluación: corregir los fallos de los cuestionarios, del P1 y del P2 | — | — | **A** (comprobación de las actividades y de valora en el ordenador de cada estudiante) · **R** ([autoevaluación](autoevaluacion.xlsx)) | — |
| 15 | Diciembre | — | Repaso de la UD1, la UD2 y la introducción a la terminal | — | — | — | **F** (prueba práctica: una ampliación del servidor valora; prueba en papel de la UD1, la UD2 y la introducción a la terminal; [modelo de examen](modelos-de-examen/modelo-F.md)) |

## Unidades

| Unidad | Peso en el módulo | Semanas |
|---|---|---|
| [UD1 · Sistemas informáticos: hardware y software](UD1-hardware-y-software/README.md) | 15 % | 3 a 6 |
| [UD2 · Sistemas operativos: instalación](UD2-sistemas-operativos-instalacion/README.md) | 20 % | 1 y 8 a 12 |
| [UD3 · Linux: introducción a la terminal](UD3-linux-introduccion/README.md) | La introducción entra en el P1 y en el F; la unidad completa, con su peso, es de la 2ª evaluación | 1 y 2 |

El proyecto valora crece con todas las unidades, de la semana 1 a la 12. El repaso y los exámenes (semanas 7 y 13 a 15) juntan varias unidades.
