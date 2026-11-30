# SI · Proyecto · Dos sistemas en la misma máquina: el arranque dual

## Introducción
En las prácticas de la UD2 se instaló Ubuntu Server en una máquina virtual y Windows 11 en otra. En un equipo real es habitual tener **los dos en el mismo disco** y elegir cuál arranca cada vez: es el **arranque dual**. Este proyecto lo hace en una sola máquina virtual de VirtualBox: se planifica el disco, se instala primero Windows 11 dejando espacio libre, después Ubuntu Server en ese espacio, y se configura **GRUB** (*GRand Unified Bootloader*, el gestor de arranque de Linux) para que ofrezca los dos. Todo se documenta mientras se hace, como en la práctica de Windows.

El proyecto **no explica nada nuevo**: junta lo de la unidad didáctica 1, **UD1** (el hardware de la máquina, el firmware y la puesta en marcha), y lo de la **UD2** (planificar e instalar, particiones, tablas **MBR** —*Master Boot Record*— y **GPT** —*GUID Partition Table* [*Globally Unique Identifier*, identificador único global]—, firmware **UEFI** —*Unified Extensible Firmware Interface*—, GRUB e instantáneas). Lo que hace falta en cada paso está en una práctica o en los apuntes, y cada paso dice dónde, en «Lo que hay que saber». A diferencia de las prácticas, aquí no se dan todas las órdenes ni todas las pantallas: cada paso dice **qué se consigue** y lo que tiene que quedar al terminarlo, da las indicaciones justas en «Qué hay que hacer» y termina con un **«Comprueba que…»**, lo que se tiene que ver en pantalla o lo que tiene que devolver una orden.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **lo que se hace en la máquina lo haces tú**, y el documento cuenta **tu instalación**, con sus decisiones y sus incidencias.

**Evaluación.** Es la actividad guiada **A1**. Se califica, una vez terminada, por su **nivel de implementación** (lo que funciona en la máquina y está en el documento: la «[Lista final de comprobaciones](#lista-final-de-comprobaciones)») y por su **nivel de comprensión** (saber por qué se hizo cada cosa).

---

## Lo que necesitas

| Qué | Para qué |
|---|---|
| **VirtualBox 7**, el de las prácticas | El hipervisor. Hace falta la versión 7 o posterior por el **TPM** 2.0 (*Trusted Platform Module*, módulo de plataforma segura) |
| **La ISO (*imagen ISO*: un archivo con la copia exacta de un disco) de Windows 11 Enterprise de evaluación**, en español, la de la práctica de Windows | El primer sistema. Una **ISO** es la imagen de un disco de instalación en un solo archivo |
| **La ISO de Ubuntu Server**, la de la [práctica de Ubuntu Server](../../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md#paso-0--preparar) | El segundo sistema |
| **Unos 40 GB libres** en el disco del anfitrión y **8 GB de RAM** (*Random Access Memory*, la memoria principal) o más | El disco virtual es dinámico: crece con lo que se instala (Windows ocupa unos 20 GB y Ubuntu Server, varios GB más) |
| **`instalacion-arranque-dual.md`** | El documento de la instalación. Se crea en el paso 0 y se rellena en todos |

Los nombres de menús y botones de VirtualBox van en inglés y, entre paréntesis, en español, como en las prácticas. Windows se instala desde la ISO en español, así que los nombres de Windows dentro de la máquina van en español, como salen en su pantalla.

## Qué se trabaja

| Qué | Unidad | Pasos |
|---|---|---|
| Comprobar el anfitrión y los requisitos de los dos sistemas | UD1 y UD2 | 0 |
| Planificar el disco: tamaños, particiones, tabla (MBR o GPT) y firmware | UD2 | 0 |
| Crear una máquina virtual que sirva a los dos sistemas | UD1 y UD2 | 1 |
| Instalar un sistema propietario dejando sitio para otro | UD2 | 2 |
| Instalar un sistema libre en el espacio que queda, sin tocar el primero | UD2 | 3 |
| El firmware UEFI, sus entradas de arranque y el menú de arranque | UD1 y UD2 | 3 y 4 |
| Configurar GRUB para elegir entre los dos sistemas | UD2 | 5 y 6 |
| Ver el mismo disco desde los dos sistemas, y el arranque de Windows comparado con el de Ubuntu | UD2 | 7 |
| Instantáneas antes de cada paso delicado | UD2 | 2, 4, 5 y 8 |
| Documentar la instalación | UD2 | Todos, y 8 |

**Los pasos se hacen en orden**: cada uno parte de lo que dejó el anterior.

## Las instantáneas del proyecto

Antes de cada paso que puede estropear lo hecho, se toma una instantánea **con la máquina apagada**, como en las prácticas. Estas son las del proyecto:

| Instantánea | Se toma al final del paso | Qué guarda | Para qué sirve |
|---|---|---|---|
| `windows-instalado` | 2 | Windows instalado, con el espacio libre para Ubuntu | Volver aquí si la instalación de Ubuntu estropea el disco |
| `ubuntu-instalado` | 4 | Los dos sistemas instalados, con GRUB sin tocar | Volver aquí si un cambio de GRUB deja la máquina sin arrancar |
| `dual-terminado` | 8 | Todo terminado y comprobado | El estado final del proyecto |

Apúntalas en el documento a medida que las tomes. Cómo se toma, se restaura y se examina una instantánea: [Ubuntu Server en una máquina virtual, paso 4](../../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md#paso-4--actualizar-instalar-programas-y-tomar-una-instantánea).

---

## Paso 0 · Planificar

**Qué se consigue.** Decidir, antes de tocar nada, cómo va a ser la máquina y cómo se va a repartir el disco, y dejarlo por escrito.

Al terminar el paso: el documento `instalacion-arranque-dual.md` con el equipo anfitrión y la planificación completa: requisitos de los dos sistemas, firmware, tabla de particiones, orden de instalación y reparto del disco, cada decisión con su porqué.

**Lo que hay que saber.**

- Se hizo algo parecido en [Windows en una máquina virtual, paso 0](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-0--comprobar-el-equipo-y-preparar-el-documento) y [Mi equipo por dentro, pasos 1 y 2](../../UD1-hardware-y-software/practicas/03-mi-equipo-por-dentro.md#paso-1--el-procesador-y-la-memoria).
- Teoría: [UD2, 6 · Instalar un sistema operativo](../../UD2-sistemas-operativos-instalacion/apuntes.md#6-instalar-un-sistema-operativo), [7 · Discos y particiones](../../UD2-sistemas-operativos-instalacion/apuntes.md#7-discos-y-particiones), [requisitos de Windows 11](../../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#2-los-requisitos-de-windows-11-y-cómo-se-comprueban) y [MBR y GPT](../../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#mbr-y-gpt).

**Qué hay que hacer.**

1. Comprueba el anfitrión como en el [paso 0 de la práctica de Windows](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-0--comprobar-el-equipo-y-preparar-el-documento): virtualización habilitada, memoria libre y espacio en el disco.
2. Crea la carpeta `C:\dam\si\arranque-dual`, ábrela en VS Code y crea dentro `instalacion-arranque-dual.md` con esta plantilla:

   ```markdown
   # Instalación de Windows 11 y Ubuntu Server con arranque dual

   Autor o autora:

   ## 1. El equipo anfitrión

   | Dato | Valor |
   |---|---|
   | Procesador (núcleos / procesadores lógicos) | |
   | Virtualización | |
   | Memoria total / en uso | |
   | Espacio libre en C: | |
   | VirtualBox (versión) | |

   ## 2. La planificación

   ### Requisitos

   | Requisito | Windows 11 | Ubuntu Server | La máquina virtual |
   |---|---|---|---|
   | Procesador | | | |
   | Memoria | | | |
   | Disco | | | |
   | Firmware | | | |
   | TPM | | | |

   ### Decisiones

   | Decisión | Qué se decidió | Por qué |
   |---|---|---|
   | Firmware (BIOS o UEFI) | | |
   | Tabla de particiones (MBR o GPT) | | |
   | Qué sistema se instala primero | | |
   | Tamaño del disco virtual | | |
   | Espacio para Windows | | |
   | Espacio para Ubuntu | | |

   ### El disco, previsto

   | Partición | Para qué sistema | Tamaño previsto | Sistema de archivos | Quién la crea |
   |---|---|---|---|---|

   ## 3. La máquina virtual

   | Ajuste | Valor | Por qué |
   |---|---|---|

   ## 4. La instalación de Windows, pantalla a pantalla

   | Pantalla | Qué se eligió | Por qué |
   |---|---|---|

   ## 5. La instalación de Ubuntu Server, pantalla a pantalla

   | Pantalla | Qué se eligió | Por qué |
   |---|---|---|

   ## 6. El arranque y GRUB

   | Qué | Antes | Después | Por qué |
   |---|---|---|---|

   ## 7. Las particiones, vistas desde los dos sistemas

   | Partición | Tamaño | Sistema de archivos | Cómo la ve Windows | Cómo la ve Ubuntu |
   |---|---|---|---|---|

   ## 8. Incidencias

   | Qué pasó | En qué paso | Cómo se resolvió |
   |---|---|---|

   ## 9. Comprobaciones

   | Qué | Cómo se comprobó | Resultado |
   |---|---|---|

   ## 10. Instantáneas

   | Nombre | Cuándo se tomó | Qué guarda |
   |---|---|---|
   ```

3. Rellena **1. El equipo anfitrión** y **2. La planificación**. Para decidir:
   - **Requisitos.** Los de Windows 11 están en los [apuntes](../../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#2-los-requisitos-de-windows-11-y-cómo-se-comprueban); para Ubuntu Server, usa como referencia la máquina de la [práctica de Ubuntu Server](../../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md#paso-1--crear-la-máquina-virtual) (2 GB de memoria y 25 GB de disco). Piensa qué pasa con la memoria: ¿hace falta sumar la de los dos, si nunca funcionan a la vez?
   - **Firmware y tabla.** Windows 11 decide las dos cosas: [MBR y GPT](../../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#mbr-y-gpt). Ubuntu se adapta a lo que encuentra.
   - **Orden de instalación.** Lo dice el punto 4 de «Planificar» en el [apartado 6 de los apuntes de la UD2](../../UD2-sistemas-operativos-instalacion/apuntes.md#6-instalar-un-sistema-operativo).
   - **El disco.** Esta guía usa un disco virtual de **120 GB**: **80 GB para Windows** (más de los 64 GB que pide) y **unos 40 GB sin particionar para Ubuntu** (más de los 25 GB de la práctica). En la tabla «El disco, previsto», escribe las particiones que esperas: las que crea Windows (las del [paso 5 de la práctica de Windows](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-5--las-particiones-de-windows)) y la raíz de Ubuntu. Piensa si Ubuntu necesita su propia partición EFI (*Extensible Firmware Interface*) o puede usar la que ya hay ([las piezas del arranque de Ubuntu](../../UD2-sistemas-operativos-instalacion/apuntes.md#las-piezas-del-arranque-de-ubuntu-con-uefi)).

**Comprueba que…**

- la virtualización está habilitada y el anfitrión tiene 4 GB de RAM libres y unos 40 GB libres en el disco;
- los apartados 1 y 2 del documento están completos y cada decisión tiene su porqué;
- la tabla «El disco, previsto» suma, como mucho, los 120 GB del disco.

---

## Paso 1 · Crear la máquina virtual

**Qué se consigue.** Una máquina `arranque-dual` que cumpla los requisitos de Windows 11, que son los más exigentes, con un disco en el que quepan los dos sistemas.

Al terminar el paso: la misma máquina que la de la práctica de Windows, pero con el disco ampliado y otro nombre:

| Ajuste | Valor |
|---|---|
| Nombre | `arranque-dual` |
| Tipo y versión | `Microsoft Windows`, `Windows 11 (64-bit)` |
| Instalación desatendida | Omitida (**Skip Unattended Installation**) |
| Memoria base | 4096 MB |
| Procesadores | 2 |
| EFI (*Extensible Firmware Interface*, el nombre que usa VirtualBox para UEFI) | Habilitado |
| TPM | v2.0 |
| Arranque seguro | Habilitado |
| Disco | VDI (*VirtualBox Disk Image*), **120 GB**, dinámico (sin *Pre-allocate Full Size*) |
| Orden de arranque | Óptica delante de disco duro |
| Unidad óptica | La ISO de Windows 11 |

**Lo que hay que saber.**

- Se hizo algo parecido en [Windows en una máquina virtual, paso 1](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-1--crear-la-máquina-virtual).
- Teoría: [La máquina virtual para Windows 11](../../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#3-la-máquina-virtual-para-windows-11-en-virtualbox) y [el hardware de una máquina virtual](../../UD2-sistemas-operativos-instalacion/apuntes.md#el-hardware-de-una-máquina-virtual).

**Qué hay que hacer.**

- Repasa el [paso 1 de la práctica de Windows](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-1--crear-la-máquina-virtual): son los mismos menús. El tipo se elige para Windows porque es el sistema que pone las condiciones (TPM y arranque seguro); Ubuntu arranca igual en esta máquina.
- **EFI tiene que quedar marcado antes de instalar nada**: los dos instaladores preparan el disco para el firmware que encuentran, y después no se puede cambiar sin reinstalar ([el firmware: BIOS [*Basic Input/Output System*, sistema básico de entrada y salida] y UEFI](../../UD2-sistemas-operativos-instalacion/apuntes.md#el-firmware-bios-y-uefi)).
- Rellena **3. La máquina virtual** del documento: cada ajuste, su valor y su porqué. Relaciona cada uno con el componente de un ordenador al que corresponde, como en la [tabla de los apuntes](../../UD2-sistemas-operativos-instalacion/apuntes.md#el-hardware-de-una-máquina-virtual).

**Comprueba que…**

- en la pestaña **Details** (*Detalles*) de `arranque-dual` salen 4096 MB, 2 procesadores, EFI, TPM 2.0, arranque seguro, un disco VDI de 120 GB y la ISO de Windows en la unidad óptica;
- el apartado 3 del documento tiene todos los ajustes con su porqué.

---

## Paso 2 · Instalar Windows dejando espacio libre

**Qué se consigue.** Windows 11 instalado en una partición de 80 GB, con el resto del disco **sin asignar**, para Ubuntu.

Al terminar el paso: Windows arranca hasta el escritorio con el usuario local `dam`, sin la ISO, y en **Administración de discos** queda un espacio **No asignado** de unos 40 GB al final del disco.

**Lo que hay que saber.**

- Se hizo algo parecido en [Windows en una máquina virtual, pasos 2, 3 y 5](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-2--instalar-windows).
- Teoría: [El proceso de instalación](../../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#4-el-proceso-de-instalación) y [Después de instalar](../../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#5-después-de-instalar).

**Qué hay que hacer.**

1. La instalación es la de los [pasos 2 y 3 de la práctica de Windows](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-2--instalar-windows), con **una diferencia**, en la pantalla de **dónde instalar**: no se pulsa *Siguiente* sobre todo el espacio, sino que se crea primero la partición de Windows.
   - Con **Espacio sin asignar en la unidad 0** seleccionado, pulsa **Nuevo** (en algunas versiones del instalador, *Crear partición*), escribe el tamaño en MB y **Aplicar**. 80 GB son 80 × 1024 = **81920 MB**.
   - Windows avisa de que puede crear **particiones adicionales** para los archivos del sistema: acepta. Son las que se vieron en la práctica.
   - Selecciona la partición **principal** que acabas de crear (la grande, no la de sistema ni la reservada) y **Siguiente**. El espacio que queda, sin asignar, no se toca.
2. En la configuración inicial, el usuario local `dam`, como en la práctica. Quita la ISO cuando llegues al escritorio.
3. Apunta en **4. La instalación de Windows** cada pantalla, sobre todo la de **dónde instalar**: qué tamaño diste y qué particiones creó Windows. Lo que no salga a la primera, en **8. Incidencias**.
4. Comprueba las particiones con **Administración de discos** (botón secundario sobre **Inicio**), como en el [paso 5 de la práctica de Windows](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-5--las-particiones-de-windows). Mira en `C:` que no ponga **Cifrado con BitLocker**: el cifrado se ve en [Si algo falla](#windows-pide-la-clave-de-recuperación-de-bitlocker).
5. Apaga Windows desde **Inicio → Apagar** y toma la instantánea `windows-instalado`. Apúntala en **10. Instantáneas**.

**Comprueba que…**

- Windows arranca sin la ISO hasta el escritorio, con el usuario local `dam`;
- en **Administración de discos**, el **Disco 0** tiene la partición de sistema EFI, `C:` de unos 80 GB y, al final, un espacio **No asignado** de unos 40 GB (y, según la versión del instalador, una partición de recuperación: mira si está y dónde);
- en `diskpart`, `list disk` marca el disco con `*` en la columna **Gpt**;
- la máquina tiene la instantánea `windows-instalado`.

Si Windows ocupó todo el disco: [Si algo falla](#no-queda-espacio-sin-asignar-después-de-instalar-windows).

---

## Paso 3 · Instalar Ubuntu Server en el espacio libre

**Qué se consigue.** Ubuntu Server instalado en el espacio sin asignar, **sin tocar ninguna partición de Windows**.

Al terminar el paso: una partición nueva, `ext4`, montada en `/`, que ocupa el espacio libre; la partición EFI de Windows usada también por Ubuntu (montada en `/boot/efi`, **sin formatear**); y Ubuntu arrancando hasta el `login:`.

**Lo que hay que saber.**

- Se hizo algo parecido en [Ubuntu Server en una máquina virtual, paso 3](../../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md#paso-3--instalar-ubuntu-server) y [El arranque por dentro, paso 5](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-5--arrancar-desde-la-iso-sin-tocar-lo-instalado).
- Teoría: [Sistemas de archivos](../../UD2-sistemas-operativos-instalacion/apuntes.md#sistemas-de-archivos-fat32-ext4-y-ntfs) y [el firmware: BIOS y UEFI](../../UD2-sistemas-operativos-instalacion/apuntes.md#el-firmware-bios-y-uefi).

**Qué hay que hacer.**

1. **Arrancar desde la ISO de Ubuntu.** Después de instalar Windows, el firmware tiene la entrada **Windows Boot Manager** y la usa antes que la unidad óptica, aunque la ISO esté puesta. Hay que elegir el DVD (*Digital Versatile Disc*) en el **menú de arranque del firmware**, como en el [paso 5 de la práctica El arranque por dentro](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-5--arrancar-desde-la-iso-sin-tocar-lo-instalado):
   - con Windows arrancado, mete la ISO de Ubuntu Server en la unidad óptica: **Devices → Optical Drives → Choose/Create a Disk Image…** (*Dispositivos → Unidades ópticas → Seleccionar imagen de disco…*);
   - en **Terminal (Administrador)**, `shutdown /r /fw /t 0`: Windows se reinicia y entra en la **configuración del firmware** (la del [paso 2 de la práctica de Ubuntu Server](../../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md#paso-2--arrancar-sin-sistema));
   - en **Boot Manager**, mira qué entradas hay ahora (apúntalas: se comparan en el paso 4) y elige el DVD (`UEFI VBOX CD-ROM …`). Sale el GRUB de la ISO: **Try or Install Ubuntu Server**.
2. **El instalador.** Las pantallas son las del [paso 3 de la práctica de Ubuntu Server](../../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md#paso-3--instalar-ubuntu-server), salvo el almacenamiento. Como nombre del servidor, `ubuntu-dual`, y como usuario, `dam`.
3. **El almacenamiento, el paso delicado.** En **Guided storage configuration**, **no** elijas **Use an entire disk**: borraría Windows. Elige **Custom storage layout** y, en la pantalla siguiente:
   - en la lista de dispositivos sale el disco con las particiones de Windows y una línea **free space**: selecciónala y crea en ella una partición (**Add GPT Partition**) con todo el tamaño libre, formato **ext4** y punto de montaje **`/`**;
   - Ubuntu necesita también la partición EFI montada en `/boot/efi`. Usa **la que ya existe** (la de Windows, de unos 100 MB y `fat32`), **sin formatearla**: es la que guarda el arranque de Windows. Mira qué opciones ofrece el instalador sobre el disco o sobre esa partición (por ejemplo, *Use As Boot Device*) y comprueba el resultado en el resumen;
   - en el resumen (**FILE SYSTEM SUMMARY**) tiene que haber dos líneas: `/` en la partición nueva, que se formatea, y `/boot/efi` en la partición EFI existente, que **no** se formatea. Las particiones de Windows no aparecen.
   - Antes de **Continue** en **Confirm destructive action**, lee qué va a formatear: si nombra alguna partición de Windows, vuelve atrás con **Back**.
4. Apunta en **5. La instalación de Ubuntu Server** cada pantalla y, sobre todo, lo que elegiste en el almacenamiento y por qué.
5. Antes de **Reboot Now**, quita la ISO (**Force Unmount**), como en la práctica.

**Comprueba que…**

- el resumen del almacenamiento tenía `/` en una partición nueva `ext4` y `/boot/efi` en la partición EFI existente, sin formatear;
- después de **Reboot Now**, sin la ISO, la máquina llega a `ubuntu-dual login:` y entras con tu usuario;
- `lsblk` muestra el disco con las particiones de Windows y, además, la de Ubuntu montada en `/` y la EFI montada en `/boot/efi`.

Si el instalador no muestra el espacio libre: [Si algo falla](#el-instalador-de-ubuntu-no-ve-el-espacio-libre). Si la ISO no arranca con el arranque seguro: [Si algo falla](#la-iso-de-ubuntu-no-arranca-con-el-arranque-seguro).

---

## Paso 4 · El primer arranque con dos sistemas

**Qué se consigue.** Saber qué ha cambiado en el arranque después de instalar Ubuntu, y comprobar que Windows sigue arrancando.

Al terminar el paso: las entradas del firmware y las entradas de GRUB apuntadas en el documento, y los dos sistemas arrancados al menos una vez.

**Lo que hay que saber.**

- Se hizo algo parecido en [El arranque por dentro, pasos 1, 2 y 5](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-1--las-piezas-del-arranque).
- Teoría: [8 · El arranque y los gestores de arranque](../../UD2-sistemas-operativos-instalacion/apuntes.md#8-el-arranque-y-los-gestores-de-arranque).

**Qué hay que hacer.**

1. **Las entradas del firmware.** En Ubuntu, `sudo efibootmgr`, como en el [paso 1 de la práctica El arranque por dentro](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-1--las-piezas-del-arranque). Mira qué entradas hay, a qué archivo apunta cada una (`shimx64.efi`, `bootmgfw.efi`) y cuál va primera en `BootOrder`.
2. **Los dos sistemas en la partición EFI.** `sudo ls /boot/efi/EFI` muestra una carpeta por sistema. Mira cuáles salen y relaciónalas con [las piezas del arranque de Ubuntu y de Windows](../../UD2-sistemas-operativos-instalacion/apuntes.md#las-piezas-del-arranque-de-windows-con-uefi).
3. **El menú de GRUB.** Reinicia y mira si sale el menú. Con un Ubuntu Server recién instalado suele estar oculto: hazlo aparecer con **Esc**, como en el [paso 2 de la práctica El arranque por dentro](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-2--el-menú-de-grub). Apunta qué entradas tiene: ¿está Windows?
4. **Las entradas que GRUB tiene configuradas**, desde Ubuntu:

   ```bash
   grep -E "^(menuentry|submenu)" /boot/grub/grub.cfg
   ```

   Cada línea es una entrada del menú principal, con su título entre comillas simples.
5. **Que Windows sigue arrancando.** Sin tocar GRUB, se puede arrancar Windows desde el menú del firmware: en Ubuntu, `sudo systemctl reboot --firmware-setup` reinicia y entra en la configuración del firmware; en **Boot Manager**, elige **Windows Boot Manager**. Al terminar, apaga Windows.
6. Rellena **6. El arranque y GRUB** con lo que viste (columna «Antes») y toma la instantánea `ubuntu-instalado`, con la máquina apagada.

**Comprueba que…**

- `sudo efibootmgr` muestra una entrada `ubuntu` (o `Ubuntu`) que apunta a `\EFI\ubuntu\shimx64.efi` y una `Windows Boot Manager` que apunta a `\EFI\Microsoft\Boot\bootmgfw.efi`, y sabes cuál arranca primero;
- `sudo ls /boot/efi/EFI` muestra la carpeta `Microsoft` y la carpeta `ubuntu` en la misma partición;
- Windows arranca desde el **Boot Manager** del firmware y llega al escritorio;
- sabes decir si el menú de GRUB ofrece Windows y, si no lo ofrece, que la línea de Windows no está en la salida del `grep`;
- la máquina tiene la instantánea `ubuntu-instalado`.

---

## Paso 5 · Que GRUB encuentre Windows

**Qué se consigue.** Que el menú de GRUB tenga una entrada para Windows, además de las de Ubuntu.

Al terminar el paso: `sudo update-grub` dice que ha encontrado Windows (`Found Windows Boot Manager on …`) y el `grep` del paso 4 muestra una línea `menuentry 'Windows Boot Manager …'`.

**Lo que hay que saber.**

- Se hizo algo parecido en [El arranque por dentro, paso 2](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-2--el-menú-de-grub).
- Teoría: [Las piezas del arranque de Ubuntu](../../UD2-sistemas-operativos-instalacion/apuntes.md#las-piezas-del-arranque-de-ubuntu-con-uefi) y [de Windows](../../UD2-sistemas-operativos-instalacion/apuntes.md#las-piezas-del-arranque-de-windows-con-uefi).

**Qué hay que hacer.**

- Quien busca otros sistemas para el menú es **`os-prober`**: `update-grub` lo usa, si está instalado y si no está desactivado. Ya se vio su aviso en el [paso 2 de la práctica El arranque por dentro](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-2--el-menú-de-grub): `Warning: os-prober will not be executed to detect other bootable partitions.`
- Comprueba primero si está instalado: `sudo os-prober`. Si dice que no encuentra la orden, instálalo con `apt`. Cuando está instalado, `sudo os-prober` escribe los sistemas que encuentra, una línea por sistema, con la partición y el archivo de arranque.
- Desde la versión 2.06 de GRUB, `os-prober` viene **desactivado**: para activarlo, en `/etc/default/grub` hace falta la línea

  ```
  GRUB_DISABLE_OS_PROBER=false
  ```

  Mira con `grep OS_PROBER /etc/default/grub` si ya está, comentada (con `#` delante) o no está. Antes de editar el archivo, haz la copia `/etc/default/grub.bak`, como en el [paso 2 de la práctica El arranque por dentro](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-2--el-menú-de-grub).
- Después de cambiar el archivo, `sudo update-grub`, y lee su salida: ya no tiene que salir el aviso de `os-prober`.
- Apunta en **6. El arranque y GRUB** qué cambiaste y la línea de la salida de `update-grub` que nombra Windows.

**Comprueba que…**

- `sudo os-prober` devuelve una línea con `Windows Boot Manager` y la ruta `/EFI/Microsoft/Boot/bootmgfw.efi`;
- `grep OS_PROBER /etc/default/grub` muestra `GRUB_DISABLE_OS_PROBER=false`, sin `#` delante;
- `sudo update-grub` termina en `done` y, en su salida, hay una línea `Found Windows Boot Manager on …`;
- `grep -E "^(menuentry|submenu)" /boot/grub/grub.cfg` muestra una línea con `Windows Boot Manager`.

Si Windows sigue sin aparecer: [Si algo falla](#windows-no-aparece-en-el-menú-de-grub).

---

## Paso 6 · Ajustar el menú de GRUB

**Qué se consigue.** Que GRUB muestre siempre su menú, con tiempo para elegir, y que arranque Windows si no se toca nada.

Al terminar el paso: al encender, el menú de GRUB sale con una cuenta atrás de **10 segundos** y con **Windows** seleccionado; al acabar la cuenta, arranca Windows. Desde el mismo menú, eligiendo **Ubuntu**, arranca Ubuntu.

**Lo que hay que saber.**

- Se hizo algo parecido en [El arranque por dentro, paso 2](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-2--el-menú-de-grub).
- Teoría: [Las piezas del arranque de Ubuntu](../../UD2-sistemas-operativos-instalacion/apuntes.md#las-piezas-del-arranque-de-ubuntu-con-uefi) y [de Windows](../../UD2-sistemas-operativos-instalacion/apuntes.md#las-piezas-del-arranque-de-windows-con-uefi).

**Qué hay que hacer.**

- Son las líneas del [paso 2 de la práctica El arranque por dentro](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-2--el-menú-de-grub) (`GRUB_TIMEOUT_STYLE` y `GRUB_TIMEOUT`) y una más, **`GRUB_DEFAULT`**, la entrada que arranca por defecto ([apuntes de la UD2, apartado 8](../../UD2-sistemas-operativos-instalacion/apuntes.md#8-el-arranque-y-los-gestores-de-arranque)). Ahora vale `0`: la primera entrada del menú.
- `GRUB_DEFAULT` admite el **número** de la entrada (empezando por `0`) o su **título exacto**, entre comillas. El título es más seguro, porque el número cambia si cambian las entradas. Cópialo tal cual de la salida del `grep` del paso 5, por ejemplo:

  ```
  GRUB_DEFAULT="Windows Boot Manager (on /dev/sda1)"
  ```

  En tu máquina, el texto entre paréntesis puede ser otro (por ejemplo, si el disco se llama `nvme0n1`): usa el tuyo.
- Después de editar, `sudo update-grub` y reinicia. Prueba los dos arranques: deja que acabe la cuenta atrás, y en otro reinicio elige **Ubuntu** con las flechas.
- Antes de cambiar nada, recuerda que tienes la instantánea `ubuntu-instalado`. Apunta en **6. El arranque y GRUB** cada línea, con su valor antes y después y por qué.

**Comprueba que…**

- `grep -E "GRUB_DEFAULT|GRUB_TIMEOUT|OS_PROBER" /etc/default/grub` muestra el título de Windows en `GRUB_DEFAULT`, `menu` en `GRUB_TIMEOUT_STYLE`, `10` en `GRUB_TIMEOUT` y `false` en `GRUB_DISABLE_OS_PROBER`;
- al encender sale el menú de GRUB con la cuenta atrás y **Windows Boot Manager** seleccionado;
- sin tocar nada arranca Windows hasta el escritorio;
- eligiendo **Ubuntu** en el menú arranca Ubuntu hasta el `login:`.

Si arranca siempre Windows, sin pasar por GRUB: [Si algo falla](#arranca-siempre-windows-sin-el-menú-de-grub).

---

## Paso 7 · Las particiones, vistas desde los dos sistemas

**Qué se consigue.** Ver el mismo disco desde Windows y desde Ubuntu, saber qué es cada partición y qué sistema la usa, y comparar el arranque de Windows con el de Ubuntu.

Al terminar el paso: el apartado **7. Las particiones** del documento con todas las particiones del disco: su tamaño, su sistema de archivos, cómo la muestra cada sistema y para qué sirve.

**Lo que hay que saber.**

- Se hizo algo parecido en [Windows en una máquina virtual, paso 5](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-5--las-particiones-de-windows) y [El arranque por dentro, paso 1](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-1--las-piezas-del-arranque).
- Windows arranca con las mismas fases que Ubuntu: la partición EFI, el **Windows Boot Manager** (el equivalente a GRUB) y su configuración, el **BCD** (*Boot Configuration Data*, datos de configuración del arranque), que se ve con `bcdedit`.
- Teoría: [7 · Discos y particiones](../../UD2-sistemas-operativos-instalacion/apuntes.md#7-discos-y-particiones) y [las piezas del arranque de Windows con UEFI](../../UD2-sistemas-operativos-instalacion/apuntes.md#las-piezas-del-arranque-de-windows-con-uefi).

**Qué hay que hacer.**

1. **Desde Ubuntu:**

   ```bash
   lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
   sudo fdisk -l
   ```

   `lsblk` dice el sistema de archivos (`vfat`, `ntfs`, `ext4`…) y dónde está montada cada partición. `sudo fdisk -l` dice el tipo de tabla (`Disklabel type`) y el **tipo** de cada partición en la tabla (`EFI System`, `Microsoft reserved`, `Microsoft basic data`, `Linux filesystem`…). Ignora los dispositivos `loop`, como en la práctica.
2. **Desde Windows:** **Administración de discos** y `diskpart` (`list disk`, `select disk 0`, `list partition`, `list volume`), como en el [paso 5 de la práctica de Windows](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-5--las-particiones-de-windows). Mira cómo muestra Windows la partición de Ubuntu: qué tamaño, qué tipo y si tiene letra o sistema de archivos. **No hagas clic en ninguna opción de esa partición**: Windows no entiende `ext4` y, si se formatea o se elimina, Ubuntu desaparece.
3. **El arranque de Windows, desde Windows.** En **Terminal (Administrador)**, escribe:

   ```
   bcdedit
   ```

   Muestra el **BCD**, la configuración del arranque, en dos bloques:

   - **Windows Boot Manager** (*Administrador de arranque de Windows*): su `path` es `\EFI\Microsoft\Boot\bootmgfw.efi`, en la partición EFI. Es el equivalente a GRUB;
   - **Windows Boot Loader** (*Cargador de arranque de Windows*): su `path` es `\windows\system32\winload.efi`, que carga el kernel de Windows desde `C:`, como la línea `linux` de GRUB. En `recoverysequence` está el entorno de recuperación, como el *recovery mode* de GRUB.

   `bcdedit` solo **muestra** si se escribe solo. Con otras opciones (`/set`, `/delete`, `/default`…) cambia el arranque: **no las uses aquí**. Después, en el mismo terminal:

   ```
   bcdedit /enum firmware
   ```

   La primera parte, **Firmware Boot Manager**, tiene un `displayorder` con las entradas de arranque de UEFI, en orden: es lo mismo que muestra `sudo efibootmgr` en Ubuntu. Compara su `displayorder` con el `BootOrder` de `sudo efibootmgr` y apunta en **6. El arranque y GRUB** cada pieza de Windows con su equivalente en Ubuntu.
4. Para entender qué ves: [7 · Discos y particiones](../../UD2-sistemas-operativos-instalacion/apuntes.md#7-discos-y-particiones) y [sistemas de archivos](../../UD2-sistemas-operativos-instalacion/apuntes.md#sistemas-de-archivos-fat32-ext4-y-ntfs).

**Comprueba que…**

- `sudo fdisk -l` dice `Disklabel type: gpt` y muestra, en el mismo disco, particiones de tipo `EFI System`, `Microsoft reserved`, `Microsoft basic data` y `Linux filesystem`;
- `lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS` muestra la EFI en `vfat` montada en `/boot/efi` y la de Ubuntu en `ext4` montada en `/`;
- el apartado 7 del documento tiene cada partición con su tamaño, su sistema de archivos y cómo la ve cada sistema, y la tabla «El disco, previsto» del apartado 2 se puede comparar con lo que salió de verdad;
- sabes decir qué partición comparten los dos sistemas y por qué solo hace falta una;
- sabes decir cuál es el gestor de arranque de Windows, dónde está su configuración (el BCD) y cuál es el equivalente de cada uno en Ubuntu.

---

## Paso 8 · Cerrar la documentación

**Qué se consigue.** Un documento con el que otra persona podría entender cómo está la máquina y repetir la instalación sin adivinar nada, y la máquina guardada en su estado final.

Al terminar el paso: los diez apartados de `instalacion-arranque-dual.md` completos y la instantánea `dual-terminado`.

**Lo que hay que saber.**

- Se hizo algo parecido en [Windows en una máquina virtual, paso 6](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-6--cerrar-el-documento-y-la-instantánea).
- Teoría: [Documentar la instalación](../../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#6-documentar-la-instalación).

**Qué hay que hacer.**

- Repasa el documento de arriba abajo, como en el [paso 6 de la práctica de Windows](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md#paso-6--cerrar-el-documento-y-la-instantánea). Lo que debe recoger, en los [apuntes de documentar la instalación](../../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#6-documentar-la-instalación).
- En **2. La planificación**, compara lo previsto con lo que salió (por ejemplo, el tamaño real de cada partición) y explica las diferencias.
- En **8. Incidencias**, lo que pasó de verdad, con el paso y la solución; si no hubo ninguna, escríbelo.
- En **9. Comprobaciones**, una fila por cada «Comprueba que…» de los pasos 2 a 7: qué se comprobó, con qué orden o pantalla, y el resultado.
- Apaga la máquina y toma la instantánea `dual-terminado`.

**Comprueba que…**

- los diez apartados del documento están completos y cada decisión tiene su porqué;
- la máquina tiene las tres instantáneas del proyecto: `windows-instalado`, `ubuntu-instalado` y `dual-terminado`.

---

## Si algo falla

Apunta cada incidencia en el apartado **8. Incidencias** del documento, aunque se resuelva enseguida. Los fallos de cada instalación por separado (la ISO que no arranca, el ratón dentro de la máquina, la cuenta de Microsoft…) están en los «Si falla…» de la [práctica de Windows](../../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md), de la [práctica de Ubuntu Server](../../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md) y de [El arranque por dentro](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md). Estos son los propios del arranque dual.

### No queda espacio sin asignar después de instalar Windows

Windows se instaló en todo el disco. No hace falta reinstalar: la partición `C:` se puede **reducir** desde Windows. En **Administración de discos**, botón secundario sobre `C:` → **Reducir volumen…** y, en «Tamaño del espacio que desea reducir, en MB», unos `40960` (40 GB). Después, apaga y toma de nuevo la instantánea `windows-instalado` (bórrala antes si ya la tenías). Si queda una partición de recuperación **detrás** de `C:`, el espacio liberado queda entre las dos: no pasa nada, el instalador de Ubuntu lo ve igual.

### El instalador de Ubuntu no ve el espacio libre

- Comprueba que hay espacio: arranca Windows (instantánea `windows-instalado`) y mira en **Administración de discos** que hay un **No asignado** de unos 40 GB. Si no lo hay, el apartado anterior.
- Comprueba que estás en **Custom storage layout** y no en **Use an entire disk**: el espacio libre solo sale como línea propia (**free space**) en el particionado a mano.
- **Nunca** elijas **Use an entire disk** para salir del paso: borra el disco entero, Windows incluido. Si ya se hizo, restaura `windows-instalado` y repite el paso 3.

### La ISO de Ubuntu no arranca con el arranque seguro

Si al elegir el DVD en el **Boot Manager** sale un error de verificación o de acceso denegado, o vuelve al menú del firmware, el firmware no acepta la firma del arranque de la ISO. Con la máquina apagada, en **Settings → System → Motherboard** (*Configuración → Sistema → Placa base*), pulsa **Reset Keys to Default** (*Restablecer claves por defecto*) y vuelve a probar. Si sigue sin arrancar, desmarca **Enable Secure Boot** para instalar Ubuntu: Windows lo exige para instalarse, no para arrancar. Apunta en el documento cómo quedó y por qué.

### Windows no aparece en el menú de GRUB

- **`os-prober` no está instalado:** `sudo os-prober` dice que no encuentra la orden. Instálalo con `apt` y repite `sudo update-grub`.
- **`os-prober` está desactivado:** la salida de `update-grub` dice `Warning: os-prober will not be executed…`. Falta la línea `GRUB_DISABLE_OS_PROBER=false` en `/etc/default/grub`, o está con `#` delante, o tiene un espacio alrededor del `=`. Corrígela y repite `sudo update-grub`.
- **Se editó el archivo pero no se aplicó:** el menú sale de `/boot/grub/grub.cfg`, que solo cambia con `sudo update-grub` ([práctica El arranque por dentro, paso 2](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-2--el-menú-de-grub)).
- **`os-prober` no encuentra Windows:** `sudo os-prober` no devuelve nada. Comprueba con `sudo ls /boot/efi/EFI/Microsoft/Boot` que `bootmgfw.efi` está en la partición EFI. Si no está, la partición EFI de Ubuntu no es la de Windows (se creó otra en el paso 3): compáralo con `lsblk` y apúntalo como incidencia; Windows se sigue pudiendo arrancar desde el **Boot Manager** del firmware.

### Arranca siempre Windows, sin el menú de GRUB

El firmware prueba primero la entrada **Windows Boot Manager** (Windows puede volver a ponerla primera, por ejemplo al actualizarse). GRUB no llega a ejecutarse, así que no sirve de nada tocar `/etc/default/grub`: hay que cambiar el orden **del firmware**.

1. Desde Windows, `shutdown /r /fw /t 0` en **Terminal (Administrador)** y, en el **Boot Manager** del firmware, elige `ubuntu`.
2. En Ubuntu, `sudo efibootmgr`: apunta el número de la entrada de Ubuntu y el de la de Windows (los `Boot000X`).
3. Pon Ubuntu primero con `sudo efibootmgr -o` y los números separados por comas, el de Ubuntu delante; por ejemplo, `sudo efibootmgr -o 0004,0003` (usa los tuyos, y deja detrás los demás que había en `BootOrder`).
4. Comprueba con `sudo efibootmgr` que `BootOrder` empieza por la entrada de Ubuntu y reinicia: tiene que salir el menú de GRUB.

### Sale `grub>` o la máquina no arranca después de cambiar GRUB

GRUB arranca pero no encuentra su configuración: es lo que se provocó en el [paso 4 de la práctica El arranque por dentro](../../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md#paso-4--romper-el-arranque-y-recuperarlo). Lo más rápido es restaurar la instantánea `ubuntu-instalado` y repetir los pasos 5 y 6, comprobando cada línea con `grep` antes de `update-grub`.

### Windows pide la clave de recuperación de BitLocker

Si `C:` está cifrado, Windows puede pedir la clave de recuperación al cambiar el arranque. Restaura `windows-instalado`, arranca Windows y desactiva el cifrado antes de instalar Ubuntu: en **Configuración → Privacidad y seguridad → Cifrado de dispositivos**, o en **Panel de control → Cifrado de unidad BitLocker**, según lo que muestre tu Windows. Espera a que termine de descifrar, apaga y toma de nuevo `windows-instalado`.

### La hora de Windows y la de Ubuntu no coinciden

Los dos sistemas leen el mismo reloj de la placa base, pero lo interpretan distinto: Windows lo toma como hora local y Ubuntu, como hora universal coordinada (UTC, *Coordinated Universal Time*). En Ubuntu, `timedatectl` lo muestra en la línea `RTC in local TZ`. Para que Ubuntu lo lea como Windows, `sudo timedatectl set-local-rtc 1`; vuelve a mirar con `timedatectl`. Apúntalo como incidencia.

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| El documento tiene el anfitrión y la planificación: requisitos de los dos sistemas, firmware, tabla, orden de instalación y reparto del disco, con su porqué |  |
| La máquina `arranque-dual` tiene 4096 MB, 2 procesadores, EFI, TPM 2.0, arranque seguro y un disco VDI dinámico de 120 GB |  |
| Windows 11 está instalado en una partición de unos 80 GB y arranca hasta el escritorio con el usuario local `dam` |  |
| Ubuntu Server está instalado en el espacio que dejó Windows, con su raíz en `ext4` y la partición EFI de Windows en `/boot/efi`, sin formatear |  |
| `sudo efibootmgr` muestra las entradas de Ubuntu y de Windows, y `/boot/efi/EFI` tiene las carpetas `Microsoft` y `ubuntu` |  |
| `sudo update-grub` encuentra Windows y `grub.cfg` tiene su entrada |  |
| `/etc/default/grub` tiene `GRUB_DISABLE_OS_PROBER=false`, `GRUB_TIMEOUT_STYLE=menu`, `GRUB_TIMEOUT=10` y Windows en `GRUB_DEFAULT` |  |
| Al encender sale el menú de GRUB con la cuenta atrás y, sin tocar nada, arranca Windows |  |
| Desde el menú de GRUB arranca Ubuntu hasta el `login:` |  |
| `sudo fdisk -l` y `lsblk` muestran el disco GPT con las particiones de los dos sistemas, y Administración de discos y `diskpart` muestran las mismas desde Windows |  |
| La máquina tiene las instantáneas `windows-instalado`, `ubuntu-instalado` y `dual-terminado` |  |
| `instalacion-arranque-dual.md` tiene la máquina, las dos instalaciones pantalla a pantalla, los cambios de GRUB, las particiones vistas desde los dos sistemas, las incidencias, las comprobaciones y las instantáneas |  |

---

## Calificación

No se entrega ningún archivo: el proyecto se califica en el ordenador de cada estudiante, al terminarlo.

- **Qué se comprueba:** la máquina virtual con el arranque dual y el documento `instalacion-arranque-dual.md`, con sus diez apartados completos: se arranca cada sistema y se hacen las 12 comprobaciones de la [lista final](#lista-final-de-comprobaciones) (la mitad de la nota de la A1).
- **Cuándo:** en la semana 13 del [plan](../../README.md#plan-semanal).
- **Preguntas:** después, se responden por escrito 4 preguntas sobre el diseño de la instalación (la otra mitad de la nota). Tratan de la planificación del disco (firmware, tabla de particiones y orden de instalación), la partición EFI que comparten los dos sistemas, cómo GRUB encuentra Windows y las instantáneas.
