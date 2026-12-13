# SI · UD2 · Sistemas operativos: instalación

Semanas 1 y 8 a 12 de la 1ª evaluación · 20 % del módulo.

Qué es un sistema operativo, cómo funciona y cómo se elige, y cómo se instala: planificar, virtualizar, instalar sistemas libres y propietarios, configurar el arranque, darles red, actualizarlos y recuperarlos, instalar aplicaciones y documentar lo hecho. Empieza en la semana 1, con lo que el equipo necesita para Programación: Linux dentro de Windows, Java y VS Code.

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

Las actividades se hacen en orden. Cada paso enlaza el apartado de los apuntes que lo explica: a los apuntes se llega desde las actividades.

| Semana | Actividad | Qué se aprende | Criterios |
|---|---|---|---|
| 1 | [A21 · Ubuntu, WSL (*Windows Subsystem for Linux*), Java y VS Code](actividades/A21-ubuntu-wsl-java-y-vscode.md) | Instalar Linux dentro de Windows (WSL), instalar aplicaciones con `apt` (el JDK, *Java Development Kit*) y conectar VS Code a Linux | CA2.5, CA2.7, CA2.8 |
| 8 | [A22 · Los sistemas operativos del equipo](actividades/A22-los-sistemas-operativos-del-equipo.md) | La evolución histórica, los tipos y las funciones del sistema operativo, vistas una a una en Windows y en Ubuntu (WSL); comparar sistemas por requisitos, uso y licencia | CA2.1, CA2.2, CA2.3 |
| 9 | [A23 · Ubuntu Server en una máquina virtual](actividades/A23-ubuntu-server-en-una-maquina-virtual.md) | Planificar e instalar un sistema libre en VirtualBox: el firmware de la máquina sin sistema, las particiones, la actualización, `apt` y una instantánea; el hardware virtual comparado con el real, un USB en la máquina y en qué se diferencia un contenedor | CA2.4, CA2.5, CA2.7, CA2.8 |
| 10 | [A24 · El arranque por dentro](actividades/A24-el-arranque-por-dentro.md) | Las fases del arranque; mostrar y configurar el menú de GRUB (*GRand Unified Bootloader*) con `/etc/default/grub` y `update-grub`; el modo de recuperación; romper el arranque y recuperarlo con una instantánea | CA2.6, CA2.7 |
| 10 | [A25 · Mini servidor web](actividades/A25-mini-servidor-web.md) | La red de la máquina virtual: NAT (*Network Address Translation*) y solo-anfitrión, la IP con `ip -br addr`, `ping` desde Ubuntu y desde Windows, y una web servida desde Ubuntu y abierta desde Windows | CA2.7 |
| 11 | [A26 · Windows en una máquina virtual](actividades/A26-windows-en-una-maquina-virtual.md) | Los requisitos de Windows 11 y su instalación; Windows Update; instalar, actualizar y desinstalar aplicaciones; un punto de restauración y volver a él; las particiones y la documentación de la instalación | CA2.4, CA2.5, CA2.6, CA2.8, CA2.9 |
| 12 | [A27 · Dos sistemas en la misma máquina: el arranque dual](actividades/A27-arranque-dual.md) | Windows 11 y Ubuntu Server en la misma máquina virtual, con GRUB configurado para elegir entre los dos y la instalación documentada | CA2.5, CA2.6, CA2.9 |

## Apuntes

- [Apuntes de la UD2](apuntes.md): qué es un sistema operativo y sus funciones, tipos, arquitectura, familias y evolución, licencias, máquinas virtuales y contenedores, instalación, discos y particiones, arranque y recuperación, y actualizaciones y aplicaciones.
- [Instalar Windows en una máquina virtual](apuntes-instalar-windows.md): versiones y requisitos de Windows 11, las pantallas de la instalación, después de instalar (aplicaciones y puntos de restauración) y qué se apunta al documentar.

## Después

- El [cuestionario C2](C2.md), al terminar la unidad (semana 12), sobre sus actividades y la introducción a la terminal. Se entrega por Teams y cuenta en la nota de actividades.
- Cada semana de la unidad, después de sus actividades, se aplica al [proyecto valora](../proyectos/valora/guia.md): elegir el sistema operativo del servidor (semana 8), instalarlo en una máquina virtual (9), su arranque, su red y servir las valoraciones (10), actualizarlo y documentarlo (11) y su copia de seguridad y recuperación (12).
- Lo de la unidad entra en el examen parcial **P2**.
