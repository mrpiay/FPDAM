# SI · Cuestionario C2 · soluciones

Entre paréntesis, dónde está la respuesta para repasarla.

## Funciones, tipos y licencias de los sistemas operativos

**1.** ¿Cuáles son las dos funciones de un sistema operativo? ¿Qué es el kernel?

**Respuesta.** *([UD2, apartado 1](../UD2-sistemas-operativos-instalacion/apuntes.md#1-qué-es-un-sistema-operativo))* Ofrecer una **interfaz** para usar el equipo y **gestionar los recursos** (procesador, memoria, dispositivos, archivos) entre los programas. El **kernel** es la parte central: siempre está en memoria y es quien habla con el hardware.

**2.** Clasifica Ubuntu Server según el número de usuarios, el número de tareas, su interfaz y la forma de ofrecer sus servicios. ¿Qué tipo de sistema necesita el airbag de un coche y por qué?

**Respuesta.** *([UD2, apartado 2](../UD2-sistemas-operativos-instalacion/apuntes.md#2-tipos-de-sistemas-operativos))* Ubuntu Server es **multiusuario**, **multitarea**, de interfaz **textual** (sin escritorio) y **en red** (da servicios a otros equipos). El airbag necesita un sistema **de tiempo real**, porque tiene que responder siempre dentro de un plazo garantizado.

**3.** ¿En qué se diferencian un kernel monolítico y un microkernel? ¿De qué tipo es el de Linux? ¿Y el de Windows?

**Respuesta.** *([UD2, apartado 3](../UD2-sistemas-operativos-instalacion/apuntes.md#el-kernel-monolítico-microkernel-o-híbrido))* En el **monolítico**, todo el sistema (también los drivers) funciona dentro del kernel: es rápido, pero un fallo puede tirar todo el sistema. En el **microkernel**, el kernel hace lo mínimo y el resto funciona como programas aparte: más estable, pero más lento. Linux es **monolítico**; Windows, **híbrido**.

**4.** ¿Qué diferencia hay entre software libre, freeware y software propietario? VirtualBox tiene licencia GPL (*GNU General Public License*, licencia pública general de GNU): ¿puedes publicar una versión modificada? ¿Con qué condición?

**Respuesta.** *([UD2, apartado 4](../UD2-sistemas-operativos-instalacion/apuntes.md#4-licencias-de-software))* El **libre** se puede usar, estudiar (el código está disponible), modificar y redistribuir. El **freeware** es gratis, pero sin código ni permiso para modificarlo. El **propietario** no da el código y limita el uso, y normalmente es de pago. Sí puedes publicar una versión modificada de VirtualBox, con la condición de que tu versión también sea **GPL** (*copyleft*).

## Virtualización y VirtualBox

**5.** En la práctica [Ubuntu Server en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md), ¿quién es el anfitrión, quién el invitado y quién el hipervisor? ¿De qué tipo es VirtualBox y en qué se diferencia de uno de tipo 1? ¿Qué hay que activar en el firmware del ordenador para que una máquina virtual vaya rápida?

**Respuesta.** *([UD2, apartado 5](../UD2-sistemas-operativos-instalacion/apuntes.md#5-máquinas-virtuales); [práctica Ubuntu Server en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md), pasos 0 y 1)* El anfitrión es el ordenador real; el invitado, la máquina virtual con Ubuntu Server; el hipervisor, VirtualBox. VirtualBox es de **tipo 2**: funciona como un programa dentro de un sistema operativo, mientras que uno de tipo 1 funciona directamente sobre el hardware (en servidores). Hay que activar la **virtualización por hardware**, Intel VT-x (*Virtualization Technology*) o AMD-V.

## Instalar programas: `apt`, Java y VS Code

**6.** ¿Qué diferencia hay entre `sudo apt update` y `sudo apt upgrade`? ¿Con qué órdenes se instala y se quita un programa en Ubuntu? ¿Y desde el terminal de Windows?

**Respuesta.** *([UD2, apartado 9](../UD2-sistemas-operativos-instalacion/apuntes.md#9-actualizaciones-y-aplicaciones); [UD3, apartado 2](../UD3-linux-introduccion/apuntes.md#2-instalar-programas-apt))* `apt update` solo descarga la lista actualizada de paquetes de los repositorios; `apt upgrade` actualiza los paquetes instalados. Se instala con `sudo apt install paquete` y se quita con `sudo apt remove paquete`. En Windows, con `winget install programa` y `winget uninstall programa`.

**7.** Ejecuta estas dos órdenes. Copia lo que sale por pantalla. ¿Qué diferencia hay entre el JDK (*Java Development Kit*, el kit de desarrollo de Java) y el JRE (*Java Runtime Environment*, el entorno de ejecución de Java)?

```bash
javac -version
java -version
```

**Respuesta.** *([práctica Ubuntu, WSL, Java y VS Code](../UD2-sistemas-operativos-instalacion/practicas/01-ubuntu-wsl-java-y-vscode.md#paso-2--jdk-las-herramientas-para-programar-en-java), paso 2)* Algo así (la versión exacta cambia según el ordenador):

```
javac 21.0.x
openjdk version "21.0.x" …
```

Los dos tienen que mostrar la versión 21. El JRE (*Java Runtime Environment*, entorno de ejecución de Java) solo ejecuta programas Java ya compilados (`java`); el JDK (*Java Development Kit*, kit de desarrollo de Java) incluye el JRE y añade las herramientas para programar, como el compilador `javac`. Por eso, si `java -version` funciona y `javac` no, solo está instalado el JRE.

## El arranque: firmware, GRUB y Windows Boot Manager

**8.** Escribe en orden las fases del arranque. En la práctica [Ubuntu Server en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md), ¿qué opciones ofrecía el *Boot Manager* de la máquina antes de instalar nada, y por qué no pudo arrancar con ninguna? Si al encender sale `grub>`, ¿en qué fase falla?

**Respuesta.** *([UD2, apartado 8](../UD2-sistemas-operativos-instalacion/apuntes.md#8-el-arranque-y-los-gestores-de-arranque); [práctica Ubuntu Server en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md), paso 2; [práctica El arranque por dentro](../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md), paso 4)* Firmware (POST [*Power-On Self-Test*, autoprueba de encendido] y búsqueda en el orden de arranque) → gestor de arranque (GRUB, *GRand Unified Bootloader*) → kernel → systemd → inicio de sesión. Antes de instalar, el *Boot Manager* ofrecía el disco (`UEFI VBOX HARDDISK`) y la red (`UEFI PXEv4` y `UEFI PXEv6`); el DVD (*Digital Versatile Disc*) no salía porque estaba vacío. El disco falló (`failed to load Boot0001 … Not Found`) porque estaba vacío, sin partición EFI (*Extensible Firmware Interface*) ni programa de arranque, y por la red no había ningún servidor que ofreciera un sistema. `grub>` aparece cuando falla la fase del **gestor de arranque**: GRUB arranca, pero no encuentra su configuración.

**9.** ¿Dónde se cambia la configuración de GRUB, qué orden la aplica y por qué no se edita `/boot/grub/grub.cfg`? En el modo de recuperación, ¿por qué hizo falta `mount -o remount,rw /` antes de cambiar la contraseña?

**Respuesta.** *([UD2, apartado 8](../UD2-sistemas-operativos-instalacion/apuntes.md#grub-el-gestor-de-arranque-de-linux); [práctica El arranque por dentro](../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md), pasos 2 y 3)* Se cambia en `/etc/default/grub` y se aplica con `sudo update-grub`, que genera `/boot/grub/grub.cfg`. Ese archivo no se edita a mano porque se vuelve a generar en cada `update-grub` (y en las actualizaciones) y se perdería lo escrito. En el modo de recuperación la raíz está montada en **solo lectura** (el parámetro `ro`), así que `passwd` no podría guardar la contraseña nueva hasta volver a montarla en lectura y escritura.

**10.** ¿Cómo se llama el gestor de arranque de Windows, dónde guarda su configuración y con qué orden se consulta? ¿Por qué Windows 11 no se instala en algunos ordenadores antiguos?

**Respuesta.** *([UD2, apartados 6 y 8](../UD2-sistemas-operativos-instalacion/apuntes.md#las-piezas-del-arranque-de-windows-con-uefi))* **Windows Boot Manager** (`bootmgfw.efi`, en la partición EFI). Guarda su configuración en el **BCD** (*Boot Configuration Data*, datos de configuración del arranque), que se consulta con `bcdedit` (como administrador). Windows 11 pide **UEFI (*Unified Extensible Firmware Interface*) con Secure Boot** y un chip **TPM (*Trusted Platform Module*, módulo de plataforma segura) 2.0**, que muchos ordenadores antiguos no tienen.

## Instalar Windows en una máquina virtual

**11.** ¿Qué ajustes de la máquina `windows11` son obligatorios para que se pueda instalar Windows 11, y cuáles se eligen para que funcione mejor? ¿Por qué el disco es dinámico y no de tamaño fijo?

**Respuesta.** *([Instalar Windows, apartados 2 y 3](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#3-la-máquina-virtual-para-windows-11-en-virtualbox); [práctica Windows en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md), paso 1)* **Obligatorios**, porque son los requisitos mínimos de Windows 11: **EFI** habilitado, **TPM v2.0** y **arranque seguro** (*Enable Secure Boot*), al menos **4096 MB** de memoria, **2 procesadores** y un disco de al menos **64 GB**. Además, para poder arrancar el instalador, la **ISO** tiene que estar en la unidad óptica y la **óptica** delante del disco duro en el orden de arranque. **Para que funcione mejor**: un disco de **80 GB** en vez de 64, para que quepan las actualizaciones y las aplicaciones, y, si el anfitrión lo permite, **256 MB** de memoria de vídeo y la **aceleración 3D**; sin pasar nunca de la zona verde, porque lo que se da a la máquina se le quita al equipo real. El disco es **dinámico** (*reservado dinámicamente*, sin marcar *Pre-allocate Full Size*) porque el archivo `.vdi` empieza pequeño y crece a medida que Windows lo llena: no ocupa de golpe 80 GB del disco del anfitrión. Uno de tamaño fijo reservaría los 80 GB desde el principio.

**12.** ¿Para qué se marca *Skip Unattended Installation*? ¿Qué haría VirtualBox si no se marcara?

**Respuesta.** *([Instalar Windows, apartado 3](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#3-la-máquina-virtual-para-windows-11-en-virtualbox); [práctica Windows en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md), paso 1)* Se marca para que la instalación sea **interactiva**: Windows va preguntando y se ve cada pantalla, que es lo que se documenta. Si no se marcara, como la ISO se elige al crear la máquina, VirtualBox haría una **instalación desatendida**: instalaría Windows solo, con el usuario, la contraseña y el nombre del equipo que se le dieran, sin mostrar las pantallas.

**13.** En la pantalla «¿Qué tipo de instalación quieres?», ¿por qué se elige *Personalizada* y no *Actualización*? En «¿Dónde quieres instalar Windows?», ¿por qué no hace falta crear particiones?

**Respuesta.** *([Instalar Windows, apartado 4](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#4-el-proceso-de-instalación); [práctica Windows en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md), paso 2)* *Actualización* conserva lo que haya en el disco, un Windows anterior con sus programas y archivos; aquí el disco está **vacío** y no hay nada que conservar, así que se hace una instalación nueva: **Personalizada: instalar solo Windows (avanzado)**. No hace falta crear particiones porque, si se elige el **espacio sin asignar** de la unidad 0 y se pulsa Siguiente, **Windows crea él solo las que necesita** (la EFI, la reservada, `C:` y la de recuperación).

**14.** ¿Qué cambia en la máquina después de instalar las Guest Additions? ¿En qué sistema se instalan, en el anfitrión o en el invitado?

**Respuesta.** *([Instalar Windows, apartados 3 y 5](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#3-la-máquina-virtual-para-windows-11-en-virtualbox); [práctica Windows en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md), paso 4)* Se instalan **en el invitado**, el Windows de la máquina virtual (con **Dispositivos → Insertar imagen de CD de las «Guest Additions»…**, que mete en la máquina un CD [*Compact Disc*] virtual, y `VBoxWindowsAdditions.exe`). Lo integran con el anfitrión: la pantalla se adapta al tamaño de la ventana, el ratón entra y sale sin la tecla anfitrión, se pueden compartir carpetas y portapapeles y arrastrar y soltar, y se sincroniza la hora. En el Administrador de dispositivos, el **Adaptador de pantalla básico de Microsoft** se sustituye por el de VirtualBox.

**15.** ¿Qué es el TPM y qué versión pide Windows 11? ¿Con qué herramienta se comprueba si un equipo lo tiene y está listo? ¿Qué otro requisito del firmware pide Windows 11?

**Respuesta.** *([Instalar Windows, apartado 2](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#2-los-requisitos-de-windows-11-y-cómo-se-comprueban))* El **TPM** (*Trusted Platform Module*, módulo de plataforma segura) es un chip de la placa base que guarda claves de cifrado y ayuda a comprobar que el equipo arranca sin manipulaciones. Windows 11 pide la **versión 2.0**. Se comprueba con **`tpm.msc`** (Windows+R): tiene que decir «TPM está listo para usarse» y «Versión de la especificación: 2.0». El otro requisito del firmware es **UEFI con arranque seguro** (*Secure Boot*), que solo deja arrancar programas de arranque firmados. Los dos se activan en el firmware.

**16.** Un equipo tiene un procesador de doble núcleo a 2 GHz, 4 GB de RAM (*Random Access Memory*, memoria de acceso aleatorio), un disco de 128 GB, firmware UEFI con arranque seguro y sin TPM. ¿Puede instalar Windows 11? ¿Y Windows 10? Justifica la respuesta con los requisitos mínimos.

**Respuesta.** *([Instalar Windows, apartado 2](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#2-los-requisitos-de-windows-11-y-cómo-se-comprueban))* **Windows 11, no**: cumple el procesador (doble núcleo, 1 GHz o más), la memoria (4 GB), el disco (64 GB) y el firmware (UEFI con arranque seguro), pero le falta el **TPM 2.0**, que es obligatorio. **Windows 10, sí**: pide 1 GHz, 2 GB de RAM y 20 GB de disco (en 64 bits), y no pide TPM ni UEFI.

**17.** Una empresa necesita cifrar los discos de sus portátiles con BitLocker y unirlos a un dominio. ¿Qué edición de Windows 11 no le sirve y cuál sí? ¿Qué edición usan los centros educativos?

**Respuesta.** *([Instalar Windows, apartado 1](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#1-windows-versiones-y-ediciones))* No le sirve **Home**, la más básica, que no tiene BitLocker ni se une a un dominio. Le sirve **Pro**, que añade el cifrado de unidades con BitLocker, el escritorio remoto y unirse a un dominio. Los centros educativos usan **Education** y **Pro for Education**.

**18.** ¿Qué indica una marca amarilla en el Administrador de dispositivos? ¿Qué se puede hacer desde el botón secundario sobre ese dispositivo?

**Respuesta.** *([Instalar Windows, apartado 5](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#5-después-de-instalar))* Que el dispositivo **está mal reconocido**: le falta el controlador o no funciona bien. Con el botón secundario se puede **actualizar el controlador** (buscándolo en Internet o en el equipo), **deshabilitar** el dispositivo o **desinstalarlo**. En **Propiedades**, la pestaña **General** dice si funciona bien y la pestaña **Controlador**, qué archivo y qué versión usa.

## Discos, particiones y sistemas de archivos

**19.** ¿En qué se diferencian las tablas de particiones MBR (*Master Boot Record*, registro de arranque principal) y GPT (*GUID Partition Table*, tabla de particiones GUID [*Globally Unique Identifier*, identificador único global])? ¿Por qué en un disco GPT no hay particiones lógicas? ¿Qué contiene la partición EFI y dónde está montada en Ubuntu?

**Respuesta.** *([UD2, apartado 7](../UD2-sistemas-operativos-instalacion/apuntes.md#7-discos-y-particiones); [práctica El arranque por dentro](../UD2-sistemas-operativos-instalacion/practicas/04-el-arranque-por-dentro.md), paso 1)* MBR admite 4 particiones principales y discos de hasta 2 TB, y va con BIOS (*Basic Input/Output System*, sistema básico de entrada y salida); GPT admite hasta 128 particiones, discos mucho mayores y guarda una copia de la tabla al final del disco, y va con UEFI. En GPT no hay particiones lógicas porque no las necesita: las lógicas eran el truco de MBR para pasar de 4 particiones. La partición EFI contiene los programas de arranque (en Ubuntu, `EFI/ubuntu/shimx64.efi` y `grubx64.efi`) y está montada en `/boot/efi`.

**20.** ¿Qué particiones creó Windows en el disco de la máquina `windows11`, para qué sirve cada una y en qué sistema de archivos está? ¿Por qué el disco es GPT?

**Respuesta.** *([Instalar Windows, apartado 5](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#5-después-de-instalar), [MBR y GPT](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#mbr-y-gpt) y [FAT32 y NTFS](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#fat32-y-ntfs); [práctica Windows en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md), paso 5)* Creó cuatro:

| Partición | Tamaño aproximado | Para qué | Sistema de archivos |
|---|---|---|---|
| Partición de sistema **EFI** | 100 MB | Los programas de arranque | **FAT32** (*File Allocation Table*, tabla de asignación de archivos), porque el firmware UEFI solo sabe leer FAT |
| Reservada, **MSR** (*Microsoft Reserved Partition*, la partición reservada de Microsoft) | Pequeña | Reservada por Windows; Administración de discos no la muestra, solo `list partition` | — |
| **C:** | El resto del disco | Windows, los programas y los datos | **NTFS** (*New Technology File System*, el sistema de archivos de Windows): Windows 11 solo se instala en NTFS |
| De **recuperación** | Unos 600 MB | Las herramientas para reparar Windows | **NTFS** |

El disco es **GPT** porque la máquina arranca con **UEFI** (EFI habilitado), y UEFI va con GPT: Windows 11 exige UEFI, así que se instala siempre en un disco GPT, con su partición EFI. Se comprueba con el `*` de la columna **Gpt** en `list disk`.

**21.** ¿Qué hacen las órdenes `list disk`, `select disk 0`, `list partition` y `list volume` de `diskpart`? ¿Cómo se sabe con `list disk` si un disco es GPT?

**Respuesta.** *([Instalar Windows, apartado 5](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#5-después-de-instalar); [práctica Windows en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md), paso 5)* `diskpart` se ejecuta como administrador. `list disk` lista los discos; `select disk 0` selecciona el disco 0, sobre el que actúan las órdenes siguientes; `list partition` lista las particiones del disco seleccionado (también la reservada, MSR); `list volume` lista los volúmenes, con su letra, su sistema de archivos y su tamaño. Un disco es GPT si `list disk` le pone un **`*` en la columna Gpt**.

## Documentar una instalación

**22.** ¿Para qué se documenta la instalación de un sistema operativo? ¿Qué debe recoger el documento como mínimo? ¿Por qué conviene escribirlo mientras se instala y no al terminar?

**Respuesta.** *([Instalar Windows, apartado 6](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#6-documentar-la-instalación); [práctica Windows en una máquina virtual](../UD2-sistemas-operativos-instalacion/practicas/06-windows-en-una-maquina-virtual.md), pasos 0 y 6)* Para el **mantenimiento** y las **futuras actualizaciones**: quien tenga que reparar, actualizar o repetir la instalación (otra persona, o quien la hizo, meses después) sabe cómo está el equipo sin tener que adivinarlo. Como mínimo recoge: el **equipo** (o la máquina virtual) y su **configuración**; lo que se **eligió** en cada paso, con su **porqué**; las **incidencias** y cómo se resolvieron; las **comprobaciones** hechas después y su resultado; y las **particiones** que se crearon. Se escribe **mientras se instala** porque los detalles, como un mensaje de error o un valor, se olvidan enseguida y al final ya no se recuerdan bien.

## Redes de la máquina virtual: el mini servidor web

**23.** En la práctica [Mini servidor web](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md), ¿por qué la máquina `ubuntu-arranque` lleva dos adaptadores de red? ¿En qué modo está cada uno y qué hay en el otro extremo de cada uno? Si solo tuviera el adaptador en NAT, ¿se podría abrir la página desde Windows? ¿Por qué?

**Respuesta.** *([práctica Mini servidor web](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#introducción), introducción y [paso 1](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#paso-1--los-adaptadores-nat-y-solo-anfitrión); [Las tarjetas de red, apartados 4 a 6](../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#6-nat-y-host-only-a-la-vez))* Cada adaptador da una cosa: el **1**, en **NAT**, da a Ubuntu salida a Internet; el **2**, en **solo-anfitrión** (*host-only*), deja que Windows llegue a Ubuntu. En el otro extremo del adaptador 1 está el **router virtual de VirtualBox** (`10.0.2.2`); en el del adaptador 2, el **adaptador *VirtualBox Host-Only*** de Windows (`192.168.56.1`). Con NAT solo, **no**: el router NAT está dentro del programa VirtualBox, Windows no tiene ninguna tarjeta en la red `10.0.2.0/24` y no llega a la máquina.

**24.** Después de configurar el adaptador 2, `ip -br addr` muestra esto en Ubuntu:

```
lo               UNKNOWN        127.0.0.1/8 ::1/128
enp0s3           UP             10.0.2.15/24 fe80::a00:27ff:fe4e:66a1/64
enp0s8           UP             192.168.56.101/24 fe80::a00:27ff:fe12:3456/64
```

¿Qué es cada interfaz y qué IP tiene? ¿Qué IP se escribe en el navegador de Windows para abrir la página, y qué indica el `/24`? ¿Por qué `enp0s8` no tenía dirección al añadir el adaptador, y qué se hizo para que la tuviera?

**Respuesta.** *([práctica Mini servidor web, paso 2](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#paso-2--la-dirección-ip-de-ubuntu); [Las tarjetas de red, apartado 6](../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#6-nat-y-host-only-a-la-vez))* `lo` es la interfaz de bucle (*loopback*), la máquina hablando consigo misma, con `127.0.0.1`; `enp0s3` es el adaptador 1, en NAT, con `10.0.2.15`; `enp0s8` es el adaptador 2, solo-anfitrión, con `192.168.56.101`. En el navegador de Windows se escribe la de `enp0s8`, `192.168.56.101` (en cada equipo puede acabar en otro número). El `/24` es la máscara: los 24 primeros bits son la red; no se escribe al conectarse. `enp0s8` no tenía dirección porque Ubuntu Server, al instalarse, configuró solo el adaptador que había entonces, el 1. Se configura con **netplan**, la configuración de red de Ubuntu: un archivo `/etc/netplan/60-hostonly.yaml` que pide IP por `enp0s8` con `dhcp4: true`, es decir, por DHCP (*Dynamic Host Configuration Protocol*, el protocolo que da la IP automáticamente), y `sudo netplan apply` para aplicarlo. El archivo se queda, y la IP vuelve a asignarse en cada arranque.

**25.** ¿Cuáles de estas pruebas responden y cuáles no, y por qué? `ping 192.168.56.101` desde Windows; `ping 10.0.2.15` desde Windows; `ping -c 4 8.8.8.8` desde Ubuntu; `ping -c 4 192.168.56.1` desde Ubuntu. ¿Por qué adaptador sale Ubuntu a Internet, y qué orden lo muestra?

**Respuesta.** *([práctica Mini servidor web, paso 2](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#paso-2--la-dirección-ip-de-ubuntu); [Las tarjetas de red, apartados 4 y 5](../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#5-host-only-adaptador-solo-anfitrión))*

| Prueba | ¿Responde? | Por qué |
|---|---|---|
| `ping 192.168.56.101` desde Windows | Sí | Windows y Ubuntu tienen cada uno una tarjeta en la red solo-anfitrión, `192.168.56.0/24`. Es la prueba fiable de que Windows llega a Ubuntu |
| `ping 10.0.2.15` desde Windows | No | Windows no tiene ninguna tarjeta en la red `10.0.2.0/24` del NAT |
| `ping -c 4 8.8.8.8` desde Ubuntu | Sí | Sale a Internet por el adaptador 1, el de NAT |
| `ping -c 4 192.168.56.1` desde Ubuntu | Lo normal es que no | La conexión existe, pero el cortafuegos de Windows no contesta a los `ping` que le llegan |

Ubuntu sale a Internet por el **adaptador 1, el de NAT** (`enp0s3`): lo muestra `ip route`, con una sola línea `default via 10.0.2.2 dev enp0s3`. Esa es la puerta de enlace, el router virtual de VirtualBox.

**26.** En la dirección `http://192.168.56.101:8000`, ¿qué indica la IP y qué el puerto? ¿Por qué el servidor de la práctica usa el puerto 8000 y no el 80? Al abrir la página, en la terminal de Ubuntu aparece esta línea:

```
192.168.56.1 - - [...] "GET / HTTP/1.1" 200 -
```

¿De quién es la IP `192.168.56.1` y qué indica el `200`? ¿Qué código saldría al pedir una página que no existe?

**Respuesta.** *([práctica Mini servidor web, pasos 3 y 4](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#paso-3--la-página-y-el-servidor); [UD2, «Los puertos: a qué programa se llega»](../UD2-sistemas-operativos-instalacion/apuntes.md#los-puertos-a-qué-programa-se-llega))* La **IP** indica a qué máquina se llega; el **puerto**, a qué programa de esa máquina (aquí, el servidor web que arranca `python3 -m http.server 8000`). Se usa el 8000 porque en Linux los puertos por debajo de 1024 solo los puede abrir `root`: con un usuario normal, un servidor en el 80 falla con `Permission denied`. Para pruebas se usan puertos altos, como el 8000. `192.168.56.1` es la IP de **Windows** en la red solo-anfitrión: es quien pide la página. `200` es el código de la respuesta: se ha entregado la página. Una página que no existe da el código **`404`**.

## La terminal de Linux

Las salidas son las que da un terminal de Ubuntu. Lo que hace cada orden está en la [UD3, apartados 4](../UD3-linux-introduccion/apuntes.md#4-órdenes-básicas) y [5](../UD3-linux-introduccion/apuntes.md#5-redirección-y-tuberías), y se practica en [Gestión de archivos en la terminal](../UD3-linux-introduccion/practicas/01-gestion-de-archivos-en-la-terminal.md).

**27.** Ejecuta estas órdenes. Copia lo que sale por pantalla.

```bash
mkdir -p ~/dam/si/c2/a/b
cd ~/dam/si/c2
ls -R
```

**Respuesta.**

```
.:
a

./a:
b

./a/b:
```

`mkdir -p` crea `c2`, `a` y `b` de una vez: `-p` crea también las carpetas intermedias que falten (sin él, `mkdir` daría error porque `~/dam/si/c2/a` no existe). `cd` entra en la carpeta. `ls -R` lista la carpeta y, de forma recursiva, todas las de dentro: `.` es la carpeta actual, que tiene `a`; `a` tiene `b`; y `b` está vacía.

**28.** Ejecuta estas órdenes. Copia lo que sale por pantalla.

```bash
touch notas.txt datos.txt
ls
```

**Respuesta.**

```
a  datos.txt  notas.txt
```

`touch` crea los archivos vacíos (si ya existieran, solo actualizaría su fecha). `ls` lista lo que hay en la carpeta, por orden alfabético.

**29.** Ejecuta estas órdenes. Copia lo que sale por pantalla.

```bash
echo "uno" > notas.txt
echo "dos" > notas.txt
cat notas.txt
```

**Respuesta.**

```
dos
```

`>` manda la salida de `echo` a un archivo y **sustituye** lo que tuviera: el segundo `echo` borra el `uno` y deja solo `dos`. `cat` muestra el contenido del archivo.

**30.** Ejecuta estas órdenes. Copia lo que sale por pantalla.

```bash
echo "uno" > lista.txt
echo "dos" >> lista.txt
echo "tres" >> lista.txt
cat lista.txt
```

**Respuesta.**

```
uno
dos
tres
```

`>` crea `lista.txt` con `uno`; `>>` **añade** al final sin borrar lo que había.

**31.** Ejecuta esta orden. Copia lo que sale por pantalla.

```bash
cat lista.txt | sort
```

**Respuesta.**

```
dos
tres
uno
```

`|` (tubería) manda la salida de la primera orden a la entrada de la segunda: `cat` saca las tres líneas y `sort` las ordena alfabéticamente.

**32.** Ejecuta estas órdenes. Copia lo que sale por pantalla.

```bash
mv lista.txt numeros.txt
mv numeros.txt a/b/
ls
ls a/b
```

**Respuesta.**

```
a  datos.txt  notas.txt
numeros.txt
```

`mv` sirve para cambiar el nombre (`lista.txt` pasa a ser `numeros.txt`) y para mover a otra carpeta (`numeros.txt` va a `a/b/`). Por eso `ls` ya no lo muestra en `~/dam/si/c2` y `ls a/b` sí.

**33.** Ejecuta estas órdenes. Copia lo que sale por pantalla.

```bash
rm a
rm -r a
ls
```

**Respuesta.**

```
rm: cannot remove 'a': Is a directory
datos.txt  notas.txt
```

`rm` solo borra archivos: con una carpeta da error. `rm -r` borra de forma recursiva la carpeta y todo lo que contiene (`b` y `numeros.txt`). Lo que se borra con `rm` no va a ninguna papelera.

**34.** Abre un archivo largo con `less /etc/services`. ¿Cómo bajas y subes por el archivo? ¿Cómo buscas una palabra? ¿Cómo sales? ¿Para qué sirve `less` si ya existe `cat`?

**Respuesta.** *([UD3, apartado 4](../UD3-linux-introduccion/apuntes.md#4-órdenes-básicas))* Con las flechas (o `Espacio` para bajar una pantalla y `b` para subirla). Se busca con `/` seguido de la palabra e `Intro` (`n` va a la siguiente coincidencia). Se sale con `q`. `cat` saca todo el archivo de golpe; con uno largo, el principio se pierde por arriba. `less` lo muestra pantalla a pantalla, sin cambiarlo.

**35.** ¿Qué es `sudo`? ¿Por qué `sudo apt install zip` lo necesita y `mkdir -p ~/dam/si/c2` no?

**Respuesta.** *([UD3, apartado 1](../UD3-linux-introduccion/apuntes.md#1-usuario-normal-y-administrador-sudo))* `sudo` (*superuser do*) ejecuta una sola orden con permisos de administrador (`root`); pide tu contraseña de Linux. Instalar programas cambia el sistema, y eso solo lo puede hacer el administrador. Crear carpetas en tu carpeta personal (`~`) no cambia el sistema: tu usuario ya tiene permiso.
