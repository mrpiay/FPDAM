# SI · UD2 · Sistemas operativos: instalación

Semanas 1, 5 y 8 a 11 de la 1ª evaluación · 20 % del módulo.

Qué es un sistema operativo y cómo se elige, y cómo se instala: planificar, virtualizar, instalar sistemas libres y propietarios, actualizarlos y recuperarlos, instalar aplicaciones y documentar lo hecho. Empieza en la semana 1, con lo que el equipo necesita para Programación: Linux dentro de Windows, Java y VS Code.

## Qué se consigue

Los resultados de aprendizaje (RA) y los criterios de evaluación (CA) de la programación que trabaja esta unidad:

**RA2.** Instala sistemas operativos, previa planificación del proceso, para lo que interpreta documentación técnica.

- **CA2.1** Se han identificado los elementos funcionales de un sistema informático.
- **CA2.2** Se han analizado las características, las funciones y la arquitectura de un sistema operativo.
- **CA2.3** Se han comparado sistemas operativos en base a sus requisitos, a sus características, a sus campos de aplicación y a sus licencias de uso.
- **CA2.4** Se ha planificado el proceso de la instalación de sistemas operativos.
- **CA2.5** Se han instalado y actualizado sistemas operativos libres y propietarios.
- **CA2.6** Se han aplicado técnicas de actualización y recuperación del sistema.
- **CA2.7** Se han utilizado tecnologías de virtualización para instalar y probar sistemas operativos.
- **CA2.8** Se han instalado, desinstalado y actualizado aplicaciones.
- **CA2.9** Se han documentado los procesos realizados.

## Dónde se trabaja

Las prácticas se hacen en orden. Cada paso enlaza el apartado de los apuntes que lo explica: a los apuntes se llega desde las prácticas.

| Semana | Práctica guiada | Qué se aprende | CA |
|---|---|---|---|
| 1 | [Ubuntu, WSL (*Windows Subsystem for Linux*, el subsistema de Windows para Linux), Java y VS Code](practicas/01-ubuntu-wsl-java-y-vscode.md) | Instalar Linux dentro de Windows (WSL), instalar aplicaciones con `apt` (el JDK, *Java Development Kit*, el kit de desarrollo de Java) y conectar VS Code a Linux | CA2.5, CA2.7, CA2.8 |
| 5 | [Ubuntu Server en una máquina virtual](practicas/02-ubuntu-server-en-una-maquina-virtual.md) | Planificar e instalar un sistema libre en VirtualBox: el firmware de la máquina sin sistema, la instalación con sus particiones, la actualización, instalar y desinstalar programas con `apt`, y una instantánea. Es la máquina que usan las prácticas siguientes, también Mi equipo por dentro, de la UD1 | CA2.4, CA2.5, CA2.7, CA2.8 |
| 8 | [Los sistemas operativos del equipo](practicas/03-los-sistemas-operativos-del-equipo.md) | Funciones, tipos, kernel, licencias y actualizaciones de Windows, Ubuntu en WSL y Ubuntu Server, comprobados en cada uno | CA2.1, CA2.2, CA2.3, CA2.5 |
| 9 | [El arranque por dentro](practicas/04-el-arranque-por-dentro.md) | La pieza de cada fase del arranque; el menú de GRUB (*GRand Unified Bootloader*; hacerlo aparecer y configurarlo con `/etc/default/grub` y `update-grub`); el modo de recuperación; romper el arranque y recuperarlo con una instantánea; arrancar desde la ISO (*imagen ISO*: un archivo con la copia exacta de un disco) con el menú del firmware | CA2.6, CA2.7 |
| 10 | [Mini servidor web](practicas/05-mini-servidor-web.md) | La red de la máquina virtual: NAT (*Network Address Translation*, traducción de direcciones de red) y solo-anfitrión, la IP (*Internet Protocol*, la dirección en la red) con `ip -br addr` y una web servida desde Ubuntu y abierta desde Windows | CA2.7 |
| 10 y 11 | [Windows en una máquina virtual](practicas/06-windows-en-una-maquina-virtual.md) | Semana 10, pasos 0 a 3: los requisitos de Windows 11 (TPM [*Trusted Platform Module*, módulo de plataforma segura] y arranque seguro) y su instalación. Semana 11, pasos 4 a 6: la actualización, las particiones (MBR [*Master Boot Record*, registro de arranque principal] y GPT [*GUID Partition Table*, tabla de particiones GUID, de *Globally Unique Identifier*, identificador único global], FAT32 [*File Allocation Table*, tabla de asignación de archivos] y NTFS [*New Technology File System*, el sistema de archivos de Windows]) y la documentación de la instalación | CA2.4, CA2.5, CA2.6, CA2.9 |

## Apuntes

- [Apuntes de la UD2](apuntes.md): sistemas operativos, distribuciones, virtualización, instalación, arranque y recuperación.
- [Instalar Windows en una máquina virtual](apuntes-instalar-windows.md): versiones y requisitos de Windows 11, las pantallas de la instalación, las particiones y qué se apunta al documentar.

## Después

- El [cuestionario C2](../cuestionarios/C2.md), al terminar la unidad, y el examen parcial **P2**.
- Lo de esta unidad se aplica, junto con la UD1, en el [proyecto](../proyectos/proyecto-arranque-dual/guia.md).
