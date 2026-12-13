# SI · A23 · Ubuntu Server en una máquina virtual

**Para descargar:** la ISO (*imagen ISO*: un archivo con la copia exacta de un disco) de **Ubuntu Server 26.04 LTS** (*Long Term Support*, con soporte a largo plazo), [ubuntu-26.04.1-live-server-amd64.iso](https://releases.ubuntu.com/26.04/ubuntu-26.04.1-live-server-amd64.iso), de unos 2,7 GB (se descarga en el paso 0), y [VirtualBox](https://www.virtualbox.org/wiki/Downloads) **7.2.x**, para Windows (*Windows hosts*). Si la página ya ofrece una versión posterior, se instala esa: los pasos son los mismos, aunque algún menú puede cambiar de sitio o de nombre.

## Introducción
Instalar un sistema operativo sigue siempre el mismo flujo: se **planifica** (requisitos, firmware y cómo se reparte el disco), se arranca desde el **medio de instalación**, se **particiona** el disco, se **copia** el sistema y, al terminar, se **actualiza**. Esta práctica hace ese flujo entero sobre un ordenador que se puede romper sin miedo: una **máquina virtual**.

Vas a crear una máquina virtual en VirtualBox, ver qué hace su firmware cuando todavía no tiene nada que arrancar, instalar en ella Ubuntu Server, actualizarlo, instalar y desinstalar un programa con `apt` y guardar el resultado en una instantánea. Después verás su hardware con las órdenes de Linux, lo compararás con el de tu ordenador y le pasarás un dispositivo USB, el móvil. Al final, compararás la máquina virtual con la otra forma de virtualizar, los **contenedores**, abriendo uno muy sencillo dentro de la propia máquina. Tu ordenador no se toca: todo pasa dentro de la máquina virtual. Es la máquina que usan las prácticas siguientes; cómo arranca por dentro se trabaja en [A24 · El arranque por dentro](A24-el-arranque-por-dentro.md).

Es la **UD2 · Sistemas operativos. Instalación**: virtualización (máquinas virtuales y contenedores), planificar e instalar un sistema operativo, particiones, y actualizar el sistema y sus aplicaciones.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **lo que se hace en la máquina lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué se está haciendo en cada momento de la instalación**.

**El objetivo es entender cada paso:** es lo que necesitas para responder el [cuestionario C2](../C2.md) y preparar los exámenes.

---

## Las herramientas

| Herramienta | Qué es | Pasos |
|---|---|---|
| **VirtualBox** | El hipervisor: crea y ejecuta la máquina virtual. Gratuito, para Windows, Linux y macOS | Todos |
| **Ubuntu Server 26.04 LTS** | El sistema que se instala, en una ISO de unos 2,7 GB. Es Ubuntu sin escritorio: todo se hace en el terminal | 3 a 7 |
| **El terminal de la máquina** | Dentro de la ventana de la máquina virtual. No tiene ratón: se maneja con el teclado | 3 a 7 |
| **La ficha de tu equipo y `perifericos.md`** | Los documentos de [A14 · Mi equipo por dentro](../../UD1-hardware-y-software/actividades/A14-mi-equipo-por-dentro.md) y [A15 · Periféricos](../../UD1-hardware-y-software/actividades/A15-perifericos.md), en `C:\dam\si\hardware-y-software` y `C:\dam\si\perifericos` | 5 y 6 |
| **Tu móvil y su cable USB** (*Universal Serial Bus*) | El dispositivo que se pasa a la máquina. Sirve Android o iPhone; el cable tiene que ser de datos | 6 |

La guía está probada con **VirtualBox 7.2** y **Windows 11**, los dos en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español, por si los tuyos están en español.

**El teclado dentro de la máquina.** Al hacer clic dentro de la ventana de la máquina virtual, el teclado y el ratón pasan a la máquina. Para devolverlos a tu ordenador se pulsa la **tecla anfitrión**: en Windows y Linux, **Ctrl derecho** (VirtualBox la indica abajo a la derecha de la ventana). Si tu teclado no tiene Ctrl derecho, como pasa en muchos portátiles, en el paso 0 la cambias por **Ctrl + Alt** de la izquierda.

**El terminal de la máquina:**

- En los bloques de órdenes, **cada línea es una orden**: escríbela y pulsa **Intro** antes de escribir la siguiente.
- **No se puede pegar**: las órdenes se escriben. Dos ayudas: el **tabulador** completa nombres de archivos y órdenes, y la **flecha arriba** recupera las órdenes anteriores.
- Si la pantalla se queda quieta y no ves el *prompt* (`ana@ubuntu-arranque:~$`) o el `login:`, pulsa **Intro**: algún mensaje del sistema lo ha tapado.

**Requisitos de tu ordenador:** Windows 11, la virtualización activada, unos 30 GB libres en el disco y 4 GB de memoria o más (la máquina usa 2 GB).

## Qué se trabaja

| Qué | Pasos |
|---|---|
| Qué es una máquina virtual; crearla y configurarla (memoria, procesadores, firmware, disco); su hardware, comparado con el de un ordenador real | 1 |
| El firmware UEFI (*Unified Extensible Firmware Interface*), el orden de arranque y su menú de arranque | 2 |
| Planificar e instalar un sistema operativo; particiones GPT (*GUID Partition Table*, tabla de particiones GUID [*Globally Unique Identifier*, identificador único global]) y la partición EFI (*Extensible Firmware Interface*) | 3 |
| Actualizar el sistema e instalar y desinstalar programas con `apt` | 4 |
| Instantáneas para volver a un estado anterior | 4 |
| El hardware de la máquina con las órdenes de Linux, comparado con el del equipo real | 5 |
| Pasar un dispositivo USB, el móvil, a la máquina virtual | 6 |
| Los contenedores: qué son y en qué se diferencian de una máquina virtual | 7 |

**Los pasos se hacen en orden**: cada paso usa lo del anterior.

Cada paso tiene **Qué se consigue**, **Lo que hay que saber** (lo justo para entenderlo, con el enlace al apartado de los apuntes), **Qué hay que hacer**, **Comprueba que…** y **Si falla…** (errores típicos y cómo resolverlos). Las capturas son de una instalación real: en tu máquina saldrá tu usuario en lugar del de las capturas.

---

## Paso 0 · Preparar

**Qué se consigue.** Tener VirtualBox instalado, la virtualización activada, la tecla anfitrión elegida y la ISO de Ubuntu Server descargada.

**Lo que hay que saber.**

- Una **máquina virtual** es un ordenador simulado dentro de otro: el **anfitrión** es el real, el **invitado** la máquina, y el **hipervisor** (VirtualBox, de tipo 2) la crea y le reparte los recursos.
- Para que vaya rápida, el procesador necesita la **virtualización por hardware** activada en el firmware (Intel VT-x [*Virtualization Technology*] o AMD-V).
- Teoría: [apuntes de la UD2, apartado 5 · Máquinas virtuales](../apuntes.md#5-máquinas-virtuales).

**Qué hay que hacer.**

1. **Empieza la descarga de la ISO**, que tarda: la de **Ubuntu Server 26.04 LTS**, directamente desde el servidor de Ubuntu: [ubuntu-26.04.1-live-server-amd64.iso](https://releases.ubuntu.com/26.04/ubuntu-26.04.1-live-server-amd64.iso). Windows la muestra con unos **2,7 GB**. Mientras baja, sigue con los puntos siguientes y lee el apartado 5 de los apuntes de la UD2 («Máquinas virtuales»).
2. **Comprueba que la virtualización está activada:** clic derecho en el botón Inicio (o **Windows + X**) → **Task Manager** (*Administrador de tareas*) → **Performance** (*Rendimiento*) → **CPU** (*Central Processing Unit*, unidad central de proceso): abajo a la derecha, **Virtualisation: Enabled** o **Virtualization: Enabled** (*Virtualización: Habilitado*).
3. **Instala VirtualBox**, si no lo tienes: en [virtualbox.org](https://www.virtualbox.org/wiki/Downloads), *Windows hosts*; ejecuta el instalador con las opciones por defecto. Si pide instalar *Python* o *win32api* para las «Python bindings», no hacen falta: continúa sin ellas.
4. Abre VirtualBox y, en **Help → About VirtualBox…** (*Ayuda → Acerca de VirtualBox…*), mira su versión. Esta guía está hecha con la 7.2.
5. **Mira si tu teclado tiene Ctrl derecho**, la tecla anfitrión de VirtualBox. Si no lo tiene, cámbiala: en VirtualBox, **File → Preferences… → Input → Virtual Machine** (*Archivo → Preferencias → Entrada → Máquina virtual*), haz clic en el valor de **Host Key Combo** (*Combinación de tecla anfitrión*), pulsa a la vez **Ctrl** y **Alt** de la izquierda y pulsa **OK**. No elijas **AltGr**: dentro de Ubuntu hace falta para escribir `@`, `#` o `|`.

**Comprueba que…**

- la virtualización está activada;
- VirtualBox se abre y es la versión 7.2;
- tienes una tecla anfitrión que existe en tu teclado: Ctrl derecho o, si no lo hay, Ctrl + Alt de la izquierda;
- la ISO está descargada y ocupa unos 2,7 GB (si ocupa bastante menos, la descarga se ha cortado: vuelve a descargarla).

**Si falla…**

- *Virtualización: Deshabilitado*: hay que activarla en la BIOS/UEFI (BIOS: *Basic Input/Output System*, sistema básico de entrada y salida) de tu ordenador (la opción se llama *Intel Virtualization Technology*, *VT-x*, *SVM* [*Secure Virtual Machine*] o *AMD-V*, según el fabricante). Se entra al encender, con **Supr**, **F2** o **Esc**.

---

## Paso 1 · Crear la máquina virtual

**Qué se consigue.** Una máquina virtual con UEFI, 2 GB de memoria, 2 procesadores y un disco de 25 GB, todavía sin sistema operativo.

**Lo que hay que saber.**

- Esta máquina usa **UEFI**, como un ordenador actual: por eso tendrá partición EFI (paso 3) y *Boot Manager* (paso 2), y arranca como se ve en [A24 · El arranque por dentro](A24-el-arranque-por-dentro.md). Qué es UEFI, qué significan sus siglas y en qué se diferencia de la BIOS: [apuntes de la UD2, «El firmware: BIOS y UEFI»](../apuntes.md#el-firmware-bios-y-uefi).
- Una máquina son unos pocos archivos: su configuración (`.vbox`) y su **disco virtual** (`.vdi`), que puede ser **dinámico** (crece según se usa).
- Cada ajuste de la máquina corresponde a un componente de un ordenador real: memoria, procesadores, firmware, disco.
- Teoría: [apuntes de la UD2, apartado 5 · Máquinas virtuales](../apuntes.md#5-máquinas-virtuales) y [«El hardware de una máquina virtual»](../apuntes.md#el-hardware-de-una-máquina-virtual).

**Qué hay que hacer.** En VirtualBox, botón **New** (*Nueva*). El asistente tiene tres páginas; se pasa de una a otra con **Next** (*Siguiente*):

1. **Virtual machine name and operating system:**
   - **VM Name:** `ubuntu-arranque`;
   - **VM Folder:** la que viene (`VirtualBox VMs`, en tu carpeta personal);
   - **ISO Image:** déjala **vacía** (`<not selected>`). La ISO se pone en el paso 3: primero vas a ver qué hace la máquina sin nada que arrancar;
   - **OS:** *Linux*; **OS Distribution:** *Ubuntu*; **OS Version:** *Ubuntu (64-bit)*;
   - la casilla **Proceed with Unattended Installation**, **desmarcada**.

   ![Primera página del asistente](img/01-nueva-maquina-nombre.png)

2. **Specify virtual hardware:**
   - **Base Memory:** 2048 MB;
   - **Number of CPUs:** 2;
   - **Disk Size:** 25.00 GB. El disco es **dinámico**: ocupa en tu ordenador solo lo que se use;
   - marca **Use EFI**. Es lo que hace que la máquina arranque con firmware UEFI, como un ordenador actual. **Es imprescindible**: sin EFI la máquina arranca con BIOS heredada, y ni los pasos 2 y 3 ni la práctica [A24 · El arranque por dentro](A24-el-arranque-por-dentro.md) salen como se describen (no hay partición EFI, ni `efibootmgr`, ni *Boot Manager*). Además, **después de instalar Ubuntu ya no se puede cambiar** sin reinstalar.

   ![Segunda página del asistente](img/02-nueva-maquina-hardware.png)

3. **Summary:** el resumen. Comprueba los datos y pulsa **Finish** (*Terminar*).

Con la máquina seleccionada en la lista, la pestaña **Details** (*Detalles*) muestra cómo ha quedado:

![Detalles de la máquina](img/03-detalles-maquina.png)

- *System → Boot Order*: el **orden de arranque**, *Floppy, Optical, Hard Disk* (disquete, DVD [*Digital Versatile Disc*] y disco); y **EFI: Enabled**;
- *Storage*: el DVD virtual (*[Optical Drive] Empty*, vacío) en el controlador IDE (*Integrated Drive Electronics*, la interfaz de disco antigua), y el disco `ubuntu-arranque.vdi` (25.00 GB) en el SATA (*Serial ATA*).

En el **IDE** está la unidad de DVD, donde se mete la ISO (paso 3); en el **SATA**, el disco duro, que es el archivo `ubuntu-arranque.vdi`. Qué son IDE y SATA: [apuntes de la UD2, «Los controladores de disco: IDE y SATA»](../apuntes.md#los-controladores-de-disco-ide-y-sata).

Los archivos de la máquina están en la carpeta *VirtualBox VMs*, dentro de tu carpeta personal: `ubuntu-arranque.vbox` (la configuración) y `ubuntu-arranque.vdi` (el disco).

**El hardware de la máquina.** Cada ajuste de la máquina virtual es un componente de un ordenador. Para verlos, con la máquina seleccionada, pulsa **Settings** (*Configuración*) y, arriba a la izquierda, **Expert** (*Experto*): salen todos los ajustes. **Solo mira: no cambies nada** y sal con **Cancel**.

Localiza cada ajuste en la tabla «[El hardware de una máquina virtual](../apuntes.md#el-hardware-de-una-máquina-virtual)» de los apuntes de la UD2, que dice a qué componente de un ordenador corresponde.

**Comprueba que…** la máquina aparece en la lista de VirtualBox, con EFI habilitado, 2048 MB de memoria, 2 procesadores, el disco de 25 GB y el DVD vacío, y sabes a qué componente de un ordenador corresponde cada ajuste de la tabla.

**Si falla…**

- *Solo aparecen versiones de 32 bits en «OS Version»*: la virtualización no está activada (paso 0).
- *No marcaste «Use EFI»*: márcalo en **Settings → System → Motherboard** (*Configuración → Sistema → Placa base*), en *Features*, casilla **UEFI**.
- *Cambiaste algún ajuste sin querer*: pulsa **Cancel** al salir de *Settings* y no se guarda nada.

---

## Paso 2 · Arrancar sin sistema

**Qué se consigue.** Ver qué hace el firmware cuando no tiene nada que arrancar, y conocer su configuración y su menú de arranque.

**Lo que hay que saber.**

- Al encender, el **firmware** comprueba el hardware y busca algo que arrancar siguiendo el **orden de arranque**; si no encuentra nada, se para con un mensaje.
- UEFI tiene su propia configuración y su **Boot Manager** (*menú de arranque*), para elegir con qué arrancar una sola vez.
- Teoría: [apuntes de la UD2, apartado 8 · El arranque y los gestores de arranque](../apuntes.md#8-el-arranque-y-los-gestores-de-arranque) y [«El firmware: BIOS y UEFI»](../apuntes.md#el-firmware-bios-y-uefi).

**Qué hay que hacer.**

1. Con la máquina seleccionada, pulsa **Start** (*Iniciar*). Se abre su ventana: es la pantalla del ordenador virtual.
2. VirtualBox muestra dos avisos suyos, no de la máquina:
   - un recuadro a la derecha, **Auto capture keyboard**: explica lo del teclado. Ciérralo;
   - un cuadro **The virtual machine failed to boot**, que ofrece meter una ISO en el DVD. Marca **Do not show this dialog again** y pulsa **Cancel**: en este paso no se usa ninguna ISO.
3. Arriba, el **firmware** ha escrito esto:

   ```
   BdsDxe: failed to load Boot0001 "UEFI VBOX HARDDISK VB…" from PciRoot(0x0)/…: Not Found
   BdsDxe: No bootable option or device was found.
   BdsDxe: Press any key to enter the Boot Manager Menu.
   ```

   ![El firmware sin nada que arrancar](img/04-firmware-sin-sistema.png)

   Es la **fase 1** del arranque. El firmware UEFI ha probado el disco (`Boot0001`, *UEFI VBOX HARDDISK*), pero el disco está vacío: no tiene partición EFI ni ningún programa de arranque (`Not Found`). La unidad de DVD tampoco tiene nada. Así que no hay nada que arrancar.
4. Haz clic dentro de la ventana. VirtualBox avisa de que el teclado y el ratón pasan a la máquina (**You have clicked the mouse inside…**): marca **Do not show this message again** y pulsa **Capture**.
5. Pulsa **Intro**: se abre la **configuración del firmware**, como la BIOS/UEFI de un ordenador real. Se maneja con las flechas, **Intro** y **Esc**. Arriba pone `0 MB RAM`: es un fallo de cómo lo muestra el firmware de VirtualBox; la máquina tiene sus 2048 MB.

   ![La configuración del firmware](img/06-firmware-menu.png)

   | Opción | Qué es |
   |---|---|
   | *Device Manager* | La configuración de los dispositivos |
   | *Boot Manager* | El **menú de arranque**: elegir con qué arrancar esta vez |
   | *Boot Maintenance Manager* | Cambiar las entradas de arranque y su orden |
   | *Continue* / *Reset* | Seguir con el arranque / reiniciar |

6. Entra en **Boot Manager**. Hay tres opciones:

   ![El menú de arranque, sin ISO](img/07-boot-manager-sin-iso.png)

   - `UEFI VBOX HARDDISK VB…`: el **disco**. El firmware lo ve, pero ya sabes que no tiene nada que arrancar;
   - `UEFI PXEv4 (MAC:…)` y `UEFI PXEv6 (MAC:…)`: **arrancar por la red** (PXE [*Preboot Execution Environment*], con IPv4 o IPv6), por si en la red hubiera un servidor que ofreciera un sistema. En esta red no lo hay.

   El DVD no aparece porque está vacío. No elijas ninguna: sal con **Esc**.
7. Apaga la máquina. Suelta el ratón con la tecla anfitrión y, en el menú de la ventana, **File → Close…** (*Archivo → Cerrar…*). El cuadro tiene tres opciones:

   ![Cerrar la máquina](img/08-cerrar-maquina.png)

   - **Save the machine state** (*Guardar el estado*): congela la máquina tal como está, como hibernar;
   - **Send the shutdown signal** (*Enviar la señal de apagado*): pide al sistema que se apague ordenadamente, como pulsar el botón de apagado;
   - **Power off the machine** (*Apagar la máquina*): como desenchufarla.

   Elige **Power off the machine** y **OK**: sin sistema, desenchufarla no estropea nada.

**El motor de VirtualBox.** En la barra de abajo de la ventana de la máquina hay un icono con un chip verde. Si pasas el ratón por encima, dice cómo funciona: si en **Execution Engine** pone **native API**, VirtualBox está funcionando a través de **Hyper-V**, el hipervisor de Windows, porque está activo (lo usan WSL [*Windows Subsystem for Linux*, el subsistema de Windows para Linux] y algunas funciones de seguridad de Windows). Funciona igual, pero más despacio en los momentos de mucho trabajo, como la instalación del paso 3 (por qué: [apuntes de la UD2, apartado 5](../apuntes.md#5-máquinas-virtuales)).

![El motor de VirtualBox](img/05-motor-native-api.png)

**Comprueba que…** has visto el mensaje `No bootable option or device was found`, las tres opciones del *Boot Manager*, y sabes por qué el disco no arranca y por qué no aparece el DVD.

**Si falla…**

- *No sale el mensaje y la pantalla se queda en negro con un cursor*: espera unos segundos; si sigue igual, apaga la máquina y comprueba en **Settings → System → Motherboard**, en *Features*, que la casilla **UEFI** está marcada.
- *Las teclas no hacen nada*: haz clic dentro de la ventana de la máquina para que el teclado vaya a ella.
- *El ratón se queda dentro de la máquina y no sale*: pulsa la tecla anfitrión. Si no tienes Ctrl derecho y aún no la has cambiado, pulsa **Ctrl + Alt + Supr** y, en la pantalla de Windows, **Cancel** (*Cancelar*): recuperas el ratón. Después cámbiala como dice el punto 5 del paso 0.
- *El cuadro «The virtual machine failed to boot» sale una y otra vez*: es porque el firmware reintenta el arranque. Marca **Do not show this dialog again** y pulsa **Cancel**.
- *Error al iniciar que habla de VT-x o AMD-V*: la virtualización no está activada (paso 0).

---

## Paso 3 · Instalar Ubuntu Server

**Qué se consigue.** Ubuntu Server instalado en el disco de la máquina, en dos particiones: la EFI y la raíz.

**Lo que hay que saber.**

- Antes de instalar se **planifica**: requisitos, datos que conservar, UEFI o BIOS, cómo se reparte el disco y medio de instalación.
- Con UEFI, la tabla de particiones es **GPT** y hace falta una **partición EFI** en FAT32 (*File Allocation Table*, tabla de asignación de archivos); la raíz de Linux va en **ext4**.
- Particionar es el paso delicado: aquí se borran datos.
- Teoría: [apuntes de la UD2, apartado 6 · Instalar un sistema operativo](../apuntes.md#6-instalar-un-sistema-operativo) y [apartado 7 · Discos y particiones](../apuntes.md#7-discos-y-particiones).

**Qué hay que hacer.**

**Antes de instalar, comprueba que la máquina tiene UEFI**: con la máquina apagada, en **Settings → System → Motherboard**, la casilla **Enable EFI** tiene que estar marcada. Si no lo está, márcala ahora: el instalador prepara el disco para el firmware que encuentra, y después ya no se puede cambiar sin reinstalar.

1. **Mete la ISO en el DVD virtual.** Con la máquina apagada: **Settings → Storage** (*Configuración → Almacenamiento*). En *Controller: IDE*, selecciona la unidad **Empty** (*Vacío*); a la derecha, junto a *Optical Drive*, pulsa el **icono pequeño del disco** y elige **Choose a Disk File…** (*Seleccionar un archivo de disco…*): la ISO descargada. Pulsa **OK**.

   ![Elegir la ISO](img/09-elegir-iso.png)

   En *Details*, en *Storage*, el DVD tiene ahora la ISO (`ubuntu-26.04.1-live-server-amd64.iso`).
2. **Inicia la máquina.** Ahora el firmware encuentra la ISO y arranca desde ella. Lo primero que aparece es **el GRUB (*GRand Unified Bootloader*) de la ISO**: elige **Try or Install Ubuntu Server** y pulsa **Intro**.

   ![El GRUB de la ISO](img/10-grub-de-la-iso.png)

   GRUB es el **gestor de arranque**: muestra un menú y carga el kernel del sistema elegido. La ISO trae el suyo; al instalar, Ubuntu pondrá otro en el disco, el que se configura en [A24 · El arranque por dentro](A24-el-arranque-por-dentro.md). Qué es GRUB y qué significan sus siglas: [apuntes de la UD2, «GRUB, el gestor de arranque de Linux»](../apuntes.md#grub-el-gestor-de-arranque-de-linux).

   Salen muchos mensajes del kernel, que carga los drivers de los dispositivos virtuales. Tarda **un par de minutos** hasta la primera pantalla del instalador.
3. **Sigue el instalador.** Se maneja con las flechas, el **tabulador**, la **barra espaciadora** (marcar y desmarcar) e **Intro**; para avanzar, **Done** (*Hecho*). Puedes elegir el idioma del instalador que quieras; aquí van los nombres en inglés:
   - **Language:** *English* o *Español*;
   - si sale **Installer update available**, elige **Continue without updating**;
   - **Keyboard configuration:** **Layout** *Spanish*, **Variant** *Spanish*;
   - **Choose the type of installation:** deja **Ubuntu Server** y **no marques** *Search for third-party drivers*;
   - **Network configuration:** la máquina recibe una dirección automáticamente. Junto a `enp0s3`, la tarjeta de red virtual, salen dos: **`10.0.2.15/24`** (*DHCPv4*) y otra que empieza por **`fd`** (*DHCPv6*): las dos llegan por DHCP (*Dynamic Host Configuration Protocol*, el protocolo que da la IP automáticamente), la primera en IPv4 y la segunda en IPv6, las versiones 4 y 6 de IP. Qué son: «[La red de la máquina: NAT](../apuntes.md#la-red-de-la-máquina-nat)», en los apuntes de la UD2 (NAT: *Network Address Translation*, traducción de direcciones de red). No cambies nada;
   - **Proxy configuration:** vacío;
   - **Ubuntu archive mirror configuration:** el instalador comprueba la réplica de la que descargará los paquetes (`es.archive.ubuntu.com`). Cuando arriba diga **This mirror location passed tests**, pulsa **Done**, aunque el registro de abajo termine en `Reading package lists...`;
   - **Guided storage configuration:** deja marcado **Use an entire disk**, el de 25 GB, y **desmarca** **Set up this disk as an LVM group** (LVM: *Logical Volume Manager*, el gestor de volúmenes lógicos). Así las particiones quedan simples y se ven tal cual;

     ![Almacenamiento sin LVM](img/11-almacenamiento-sin-lvm.png)

   - **Storage configuration:** el resumen muestra dos particiones: la **EFI**, que el instalador llama **ESP** (*EFI System Partition*), de 1 GB, `fat32`, montada en `/boot/efi`; y la **raíz**, el resto (unos 24 GB), `ext4`, montada en `/`. Pulsa **Done** y, en **Confirm destructive action**, **Continue**: borra el disco, y es el disco virtual, vacío;

     ![Resumen de las particiones](img/12-resumen-particiones.png)

     La EFI va en **FAT32** porque es el sistema de archivos que lee el firmware UEFI; la raíz, en **ext4**, el de Linux. Qué son: [apuntes de la UD2, «Sistemas de archivos: FAT32, ext4 y NTFS»](../apuntes.md#sistemas-de-archivos-fat32-ext4-y-ntfs) (NTFS: *New Technology File System*, el sistema de archivos de Windows).

   - **Profile configuration:** tu nombre, el nombre del servidor (`ubuntu-arranque`), un nombre de usuario y una contraseña. **Apúntalos:** los necesitas para entrar y para `sudo`;

     ![El perfil](img/25-perfil.png)

   - **Upgrade to Ubuntu Pro:** **Skip for now** y **Continue**;
   - **SSH configuration:** la conexión remota segura a un terminal, SSH (*Secure Shell*); deja **Install OpenSSH server** sin marcar;
   - **Featured server snaps:** no marques ninguno.
4. **Empieza la instalación.** Formatear, copiar el sistema e instalar el kernel y GRUB tarda unos **5 minutos**. Después, *downloading and installing security updates* (las actualizaciones) tarda unos **20 minutos**. Pueden salir en rojo avisos como `watchdog: BUG: soft lockup - CPU#0 stuck for 90s!`: el kernel avisa de que un procesador virtual ha estado parado, por el modo *native API* del paso 2. **No pasa nada: espera.** Mientras tanto, abajo sale el botón **Cancel update and reboot**: no lo pulses, espera a que salga **Reboot Now**. Es posible que la instalación se bloquee y no avance nada durante mucho rato: en ese caso, reiniciar el sistema operativo anfitrión (Windows) y volver a abrir la máquina suele desbloquearla.

   ![Instalando, con avisos de soft lockup](img/13-instalando-soft-lockup.png)

5. Cuando termina, abajo aparece **Reboot Now**. **Antes de pulsarlo, quita la ISO:** suelta el ratón y, en el menú de la ventana, **Devices → Optical Drives → Remove Disk From Virtual Drive** (*Dispositivos → Unidades ópticas → Eliminar disco de la unidad virtual*). Como el instalador aún la está usando, pregunta: **Force Unmount**.

   ![Quitar la ISO](img/14-quitar-iso.png)

6. Ahora sí, **Reboot Now**.
7. La máquina arranca desde el disco. En este **primer arranque**, **cloud-init** termina de configurar el sistema y escribe muchos mensajes (las claves de la máquina, con unos dibujos de símbolos), que suelen tapar el `login:`. Pulsa **Intro** y sale `ubuntu-arranque login:`. Escribe tu usuario y tu contraseña (la contraseña no se ve al escribirla).

**Comprueba que…**

- arranca sin la ISO y llegas al `login:`;
- entras con tu usuario y aparece el *prompt*, algo como `ana@ubuntu-arranque:~$`, con un mensaje de bienvenida que muestra la versión del kernel, el uso del disco y la dirección `10.0.2.15`.

**Si falla…**

- *El instalador no reconoce las teclas como en tu teclado (por ejemplo, la `ñ` o los símbolos)*: en **Keyboard configuration** no elegiste *Spanish*. Sigue: se puede cambiar después con `sudo dpkg-reconfigure keyboard-configuration`.
- *Después de «Reboot Now» la pantalla se queda en negro con un cursor parpadeando*: la instalación ya ha terminado; lo que se ha quedado colgado es el reinicio. Espera dos minutos; si sigue igual, **File → Close… → Power off the machine** y **Start**.
- *Al reiniciar vuelve a salir el instalador*: no has quitado la ISO. Apaga la máquina, quítala en **Settings → Storage** (icono del disco → **Remove Disk From Virtual Drive**) y vuelve a iniciarla.
- *Login incorrect*: revisa la contraseña, y que no tienes las mayúsculas activadas.

---

## Paso 4 · Actualizar, instalar programas y tomar una instantánea

**Qué se consigue.** Dejar el sistema actualizado, instalar y desinstalar un programa con `apt`, y guardar ese estado en una instantánea para poder volver a él.

**Lo que hay que saber.**

- Se actualiza sobre todo por **seguridad**. `sudo apt update` descarga la lista de paquetes y `sudo apt upgrade` actualiza lo instalado.
- Una **instantánea** guarda el estado de la máquina para volver a él; mejor tomarla con la máquina **apagada**. No es una copia de seguridad.
- Teoría: [apuntes de la UD2, apartado 9 · Actualizaciones y aplicaciones](../apuntes.md#9-actualizaciones-y-aplicaciones) y [«Instantáneas y estado actual»](../apuntes.md#instantáneas-y-estado-actual).

**Qué hay que hacer.**

1. **Actualiza el sistema.** Primero se descarga la lista de paquetes de los repositorios y después se actualiza lo instalado:

   ```bash
   sudo apt update
   sudo apt upgrade
   ```

   `apt update` no instala nada: solo dice cuántos paquetes se pueden actualizar. `apt upgrade` los actualiza; cuando pregunte `Do you want to continue? [Y/n]`, escribe `Y` e **Intro**. Tarda **unos 10 minutos**. Al final, **needrestart** mira qué hay que reiniciar después de actualizar: `Running kernel seems to be up-to-date` (el kernel en marcha ya es el último), los servicios que ha reiniciado (`Restarting services`) y los que deja para más tarde (`Service restarts being deferred`). Si no vuelve a salir el *prompt*, pulsa **Intro**.
2. **Instala un programa.** `tree` muestra una carpeta y lo que tiene dentro, en forma de árbol:

   ```bash
   sudo apt install tree
   tree -L 1 /boot
   ```

   `apt install` puede avisar de que hay paquetes que ya no hacen falta (`The following packages were automatically installed and are no longer required: linux-image-…-7.0.0-30… Use 'sudo apt autoremove' to remove them`). Son los del **kernel anterior**: **no ejecutes `autoremove`**, porque ese kernel se usa en [A24 · El arranque por dentro](A24-el-arranque-por-dentro.md).

   `-L 1` dice que muestre solo un nivel:

   ```
   /boot
   ├── config-7.0.0-30-generic
   ├── config-7.0.0-43-generic
   ├── efi
   ├── grub
   ├── initrd.img -> initrd.img-7.0.0-43-generic
   ├── initrd.img-7.0.0-30-generic
   ├── initrd.img-7.0.0-43-generic
   ├── initrd.img.old -> initrd.img-7.0.0-30-generic
   ├── System.map-7.0.0-30-generic
   ├── System.map-7.0.0-43-generic
   ├── vmlinuz -> vmlinuz-7.0.0-43-generic
   ├── vmlinuz-7.0.0-30-generic
   ├── vmlinuz-7.0.0-43-generic
   └── vmlinuz.old -> vmlinuz-7.0.0-30-generic

   3 directories, 12 files
   ```

   Las flechas (`->`) son **enlaces**: `vmlinuz` apunta al kernel nuevo y `vmlinuz.old`, al anterior. Se ven también la carpeta `grub` y la carpeta `efi`, donde está montada la partición EFI.
3. **Desinstálalo:**

   ```bash
   sudo apt remove tree
   tree -L 1 /boot
   ```

   Al quitar, `apt` siempre pregunta (`Continue? [Y/n]`): escribe `Y`. Después, `tree` ya no existe: sale `-bash: /usr/bin/tree: No such file or directory`, porque bash recuerda dónde encontró la orden la última vez. En una sesión nueva sale `Command 'tree' not found`.
4. **Toma una instantánea, con la máquina apagada.** Apágala desde Ubuntu:

   ```bash
   sudo poweroff
   ```

   Es la forma correcta de apagar Linux (como *Send the shutdown signal*). En la ventana principal de VirtualBox, selecciona la máquina, abre la pestaña **Snapshots** (*Instantáneas*): es el icono de la cámara, justo a la derecha del de *Details*. Arriba aparecen los botones **Take** (*Tomar*), **Delete**, **Restore**… Con *Current State* seleccionado, pulsa **Take**. Nombre: `Actualizado`; en *Description* (*Descripción*): `Paso 4: sistema actualizado, sin tree. GRUB sin tocar`; y **OK**. Con la máquina apagada, al volver a ella arranca limpia (cómo funciona una instantánea: [apuntes de la UD2, apartado 5](../apuntes.md#5-máquinas-virtuales)).

   ![La lista de instantáneas](img/15-instantaneas.png)

   En la lista, la máquina pasa a llamarse `ubuntu-arranque (Actualizado)`: muestra su última instantánea. El icono de cada instantánea dice cómo se tomó: con una flecha verde, con la máquina encendida; sin ella, apagada.

**Instantáneas y estado actual.** Cada instantánea es una foto fija; **Current State** es la máquina tal como está ahora, y todo lo que se hace con ella encendida se guarda ahí. Qué se puede hacer con cada una: [apuntes de la UD2, «Instantáneas y estado actual»](../apuntes.md#instantáneas-y-estado-actual).

Reglas prácticas:

- **Antes de encender la máquina, haz clic en Current State.**
- Toma y restaura las instantáneas con la máquina **apagada**: así guardan solo el disco y la configuración, y al volver a ellas la máquina arranca limpia.
- Ponles un nombre y una descripción que digan qué estado guardan: al restaurar hay que saber cuál elegir.

`Actualizado` es el punto al que volver si algo se estropea sin arreglo en las prácticas que usan esta máquina.

**Comprueba que…**

- `apt update` termina sin errores y dice cuántos paquetes se pueden actualizar (o que todos están al día);
- con `tree` instalado ves el árbol de `/boot`, y después de quitarlo la orden ya no existe;
- en la pestaña *Snapshots* aparece `Actualizado` y, debajo, **Current State** (*Estado actual*).

**Si falla…**

- *`Temporary failure resolving…` o `Could not resolve…`*: la máquina no tiene red. Comprueba en **Settings → Network** que el adaptador 1 está conectado a **NAT** y reinicia la máquina.
- *`Could not get lock /var/lib/dpkg/lock…`*: el sistema está instalando actualizaciones por su cuenta. Espera unos minutos y repite.
- *No ves el botón «Take»*: con la pestaña *Snapshots* abierta, usa el menú **Snapshot → Take…** (*Instantánea → Tomar…*), o **Ctrl+Mayús+T**.

---

## Paso 5 · El hardware de la máquina, comparado con el real

**Qué se consigue.** Ver el hardware de `ubuntu-arranque` con las órdenes de Linux y compararlo con el de tu ordenador, el de la ficha de [A14 · Mi equipo por dentro](../../UD1-hardware-y-software/actividades/A14-mi-equipo-por-dentro.md).

**Lo que hay que saber.**

- Linux muestra el hardware con `lscpu` (procesador), `free` (memoria), `lsblk` (discos), `lspci` (lo conectado al bus PCI), e `ip -br link` e `ip -br addr` (la MAC [*Media Access Control*, la dirección física de la tarjeta] y la IP [*Internet Protocol*, la dirección en la red] de cada tarjeta de red).
- Una máquina virtual usa el **procesador real**, pero el resto de su hardware lo crea el hipervisor: discos, gráfica y red virtuales.
- Teoría: [apuntes de la UD1, «El equipo por dentro», apartado 7 · Ver el hardware de un equipo](../../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo).

**Qué hay que hacer.** Con **Current State** seleccionado, inicia la máquina y entra. Escribe estas órdenes, una a una:

1. **El procesador:**

   ```bash
   lscpu
   ```

   Mira **Architecture** (`x86_64`), **Model name** (el modelo: ¡es el de tu procesador real!), **CPU(s)** (los procesadores de la máquina: 2, los que le diste en el paso 1), **Thread(s) per core**, **Hypervisor vendor** (`KVM`: Linux sabe que está en una máquina virtual) y las cachés.
2. **La memoria y el disco:**

   ```bash
   free -h
   lsblk -d -o NAME,SIZE,ROTA,TRAN,MODEL
   ```

   `free -h`: unos 2 GB (`Mem: total`). `lsblk`: el disco `sda`, de 25 GB, por `sata` y con modelo `VBOX HARDDISK`.
3. **El resto del hardware:**

   ```bash
   lspci
   ```

   El chipset (`440FX`, `PIIX3`), la gráfica (`VMware SVGA II`), la red (`82540EM`), los controladores IDE y SATA, los de USB y uno propio de VirtualBox.
4. **La red:**

   ```bash
   ip -br link
   ip -br addr
   ```

   `ip -br link` muestra la **MAC** de cada tarjeta: la de `enp0s3` empieza por `08:00:27`, el fabricante VirtualBox. `ip -br addr` muestra su **IP**, por ejemplo `10.0.2.15/24`. `lo` no es una tarjeta: es la conexión de la máquina consigo misma, y se ignora.
5. Abre en VS Code la ficha de tu equipo, `C:\dam\si\hardware-y-software\ficha.md`, y añade al final un apartado **La máquina virtual** con esta tabla. La columna **Equipo real** sale de lo que ya tiene la ficha:

   ```markdown
   ## La máquina virtual

   | Componente | Equipo real | Máquina virtual |
   |---|---|---|
   | Procesador | | |
   | Núcleos o procesadores | | |
   | Memoria | | |
   | Disco | | |
   | Gráfica | | |
   | Red | | |
   ```

   En la fila **Red**, la MAC y la IP de la máquina no coinciden con las de `ipconfig`: son dos tarjetas distintas. Qué es cada dato y dónde se mira, en la ampliación [Las tarjetas de red con una máquina virtual](../../UD1-hardware-y-software/apuntes-tarjetas-de-red.md).

**Comprueba que…**

- la tabla de la ficha compara los seis componentes del equipo real y de la máquina virtual;
- sabes explicar qué componente es el mismo en los dos (el modelo del procesador) y por qué los demás son distintos ([apuntes de la UD1, apartado 7](../../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo)).

**Si falla…**

- *`lsblk` no conoce alguna de las columnas*: escribe `lsblk -d -o NAME,MODEL`; sale el modelo.

---

## Paso 6 · Un USB en la máquina: el móvil

**Qué se consigue.** Pasar el móvil a la máquina virtual y ver cómo lo reconoce Linux, con los mismos números de fabricante y de producto que vio Windows en [A15 · Periféricos](../../UD1-hardware-y-software/actividades/A15-perifericos.md).

**Lo que hay que saber.**

- VirtualBox puede **pasar** un dispositivo USB (*Universal Serial Bus*) del ordenador a la máquina virtual: mientras lo tiene la máquina, Windows deja de verlo, y la máquina lo reconoce con sus propios drivers.
- `lsusb` muestra los dispositivos USB con dos números, el del **fabricante** y el del **producto** (`ID 18d1:4ee1`), los mismos VID (*Vendor ID*) y PID (*Product ID*) que Windows; `dmesg`, lo que vio el kernel al conectarlo.
- Teoría: [apuntes de la UD1, apartado 13 · Instalar y configurar periféricos](../../UD1-hardware-y-software/apuntes.md#13-instalar-y-configurar-periféricos) y [«El móvil como periférico»](../../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#el-móvil-como-periférico).

**Qué hay que hacer.**

1. Conecta el móvil al ordenador con su cable de datos, desbloquéalo y elige **Transferencia de archivos**. Con la máquina encendida y dentro de ella, mira primero qué USB tiene:

   ```bash
   lsusb
   ```

   Solo salen los controladores USB de la máquina (`Linux Foundation … root hub`) y, quizá, la tableta de VirtualBox.
2. Pasa el móvil a la máquina: en el menú de la ventana, **Devices → USB** (*Dispositivos → USB*) y marca el nombre de tu móvil. En el Administrador de dispositivos de Windows, el móvil desaparece.
3. En la máquina:

   ```bash
   lsusb
   sudo dmesg | tail -20
   ```

   `lsusb` muestra una línea nueva: el fabricante y el móvil, con dos números, por ejemplo `ID 18d1:4ee1`. Compáralos con el VID y el PID que apuntaste en `perifericos.md`, en A15: son los mismos. `dmesg` muestra lo que vio el kernel al conectarlo: `New USB device found`, el fabricante (*Manufacturer*), el producto (*Product*) y la velocidad.
4. Con un **Android**, cambia el modo a **Compartir conexión por USB** (el móvil se desconecta y se vuelve a conectar solo) y repite:

   ```bash
   lsusb
   ip -br link
   ```

   El número de producto de `lsusb` ha cambiado, y `ip -br link` muestra una **tarjeta de red nueva** (con un nombre como `usb0` o `enx…`): Linux también lo ve ahora como una tarjeta de red. Vuelve a dejar el móvil en **Sin transferencia de datos**.
5. **Devuelve el móvil a Windows:** **Devices → USB** y desmarca el móvil.
6. Apunta en `C:\dam\si\perifericos\perifericos.md`, en **El móvil como periférico**, la línea de `lsusb` de cada modo y la tarjeta de red nueva.

**Comprueba que…**

- `perifericos.md` tiene la línea de `lsusb` del móvil, con los mismos números que en Windows, y lo que mostró `dmesg` al conectarlo;
- con un Android, están los dos números de `lsusb` de cada modo y la tarjeta de red de `ip -br link`, y sabes explicar por qué cambia el número de producto;
- el móvil ha vuelto a Windows.

**Si falla…**

- *En **Devices → USB** no sale el móvil, o sale en gris*: en **Settings → USB** (*Configuración → USB*) de la máquina tiene que estar marcado **Enable USB Controller** (*Habilitar controlador USB*). Apaga la máquina para cambiarlo.
- *Sale `Failed to attach the USB device`*: otro programa de Windows está usando el móvil (el Explorador de archivos, un programa del fabricante). Ciérralos y repite.
- *Sigue saliendo `Failed to attach the USB device`, aunque el Explorador esté cerrado*: Windows ya tiene el móvil con su driver y no lo suelta. Apaga la máquina; con el móvil conectado en **Transferencia de archivos**, en **Settings → USB** marca **Enable USB Controller**, elige **USB 3.0 (xHCI)** (si no va, **USB 2.0**), pulsa el icono del enchufe con **+** (*Add new USB filter…*) y elige el móvil. Desconecta el móvil, arranca la máquina y vuelve a conectarlo: entra directamente en ella.
- *En **Compartir conexión** el móvil ya no entra en la máquina*: al cambiar de modo cambia el número de producto. Edita el filtro (doble clic) y vacía **Product ID**, dejando solo **Vendor ID**.
- *`lsusb: command not found`*: instálalo con `sudo apt install usbutils`.

---

## Paso 7 · Máquina virtual y contenedor

**Qué se consigue.** Ver en qué se diferencia un contenedor de una máquina virtual, abriendo dentro de `ubuntu-arranque` un entorno aislado como los de los contenedores.

**Lo que hay que saber.**

- Una **máquina virtual**, como `ubuntu-arranque`, simula hardware y lleva **su propio sistema operativo**, con su kernel: por eso hubo que instalarlo, y ocupa gigabytes.
- Un **contenedor** no simula hardware ni lleva kernel: ejecuta una aplicación aislada de las demás, pero **usando el kernel del sistema en el que funciona**. El motor de contenedores más usado es **Docker**.
- El kernel de Linux aísla los procesos con **espacios de nombres** (*namespaces*): un grupo de procesos ve solo sus propios procesos y su propio nombre de equipo. La orden `unshare` abre un programa en espacios de nombres nuevos: es la pieza básica con la que Docker construye sus contenedores.
- Teoría: [apuntes de la UD2, «Los contenedores»](../apuntes.md#los-contenedores).

**Qué hay que hacer.**

1. Con **Current State** seleccionado, inicia la máquina y entra con tu usuario.
2. Mira tres datos de la máquina: su nombre, la versión de su kernel y cuántos procesos tiene en marcha.

   ```bash
   hostname
   uname -r
   ps -e --no-headers | wc -l
   ```

   ```
   ubuntu-arranque
   7.0.0-43-generic
   128
   ```

3. Abre una `bash` en espacios de nombres nuevos, como si fuera un contenedor:

   ```bash
   sudo unshare --pid --fork --mount-proc --uts bash
   ```

   | Opción | Qué hace |
   |---|---|
   | `--pid` y `--fork` | Un espacio de procesos nuevo: dentro, `bash` es el proceso 1 y no ve los de fuera |
   | `--mount-proc` | Prepara `/proc`, de donde `ps` lee los procesos, para que muestre solo los de dentro |
   | `--uts` | Un nombre de equipo propio, que se puede cambiar sin tocar el de la máquina |

   El *prompt* cambia a `root@ubuntu-arranque:/home/ana#`: estás dentro, como `root`.
4. Dentro, mira los mismos tres datos y cambia el nombre del equipo:

   ```bash
   ps -e
   uname -r
   hostname contenedor
   hostname
   ```

   ```
       PID TTY          TIME CMD
         1 tty1     00:00:00 bash
         5 tty1     00:00:00 ps
   7.0.0-43-generic
   contenedor
   ```

   Dentro solo hay **dos procesos**, `bash` (el 1) y el propio `ps`: los otros cien siguen funcionando, pero no se ven. El **kernel es el mismo**, `7.0.0-43-generic`: no se ha arrancado ningún sistema nuevo. Y el nombre del equipo ha cambiado solo dentro.
5. Sal con `exit` y vuelve a mirar el nombre:

   ```bash
   exit
   hostname
   ```

   Vuelve a ser `ubuntu-arranque`: lo de dentro no ha tocado la máquina, y al salir no queda nada.

**Comprueba que…**

- dentro, `ps -e` mostró solo `bash` y `ps`, y `uname -r` mostró el mismo kernel que fuera;
- después de `exit`, `hostname` vuelve a decir `ubuntu-arranque`;
- sabes explicar, con lo que has hecho, dos diferencias entre una máquina virtual y un contenedor: qué kernel usa cada uno y lo que costó tener cada uno en marcha (instalar un sistema completo frente a una orden que se abre al instante).

**Si falla…**

- *`unshare: unrecognized option`*: revisa que cada opción lleva dos guiones (`--pid`, no `-pid`).
- *Después de `exit` sigue saliendo `contenedor`*: no has salido; el *prompt* acaba en `#`. Escribe `exit` otra vez.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| *Virtualización: Deshabilitado* | Actívala en la BIOS/UEFI del ordenador (*VT-x*, *SVM* o *AMD-V*) (paso 0) |
| Solo aparecen versiones de 32 bits en «OS Version» | La virtualización no está activada (paso 0) |
| La pantalla se queda en negro con un cursor al arrancar la máquina | Comprueba en **Settings → System → Motherboard** (*Configuración → Sistema → Placa base*) que **UEFI** está marcada (paso 2) |
| Después de «Reboot Now» la pantalla se queda en negro | La instalación ya terminó. Espera dos minutos; si sigue, **File → Close… → Power off the machine** (*Archivo → Cerrar… → Apagar la máquina*) y **Start** (*Iniciar*) (paso 3) |
| `Temporary failure resolving…` | La máquina no tiene red: el adaptador 1 tiene que estar en **NAT** (paso 4) |
| `Could not get lock /var/lib/dpkg/lock…` | El sistema está instalando actualizaciones. Espera unos minutos y repite (paso 4) |
| No ves el botón **Take** (*Tomar*) en la pestaña *Snapshots* | Usa el menú **Snapshot → Take…** (*Instantánea → Tomar…*), o **Ctrl+Mayús+T** (paso 4) |
| `lsblk` no conoce alguna de las columnas | Escribe `lsblk -d -o NAME,MODEL` (paso 5) |
| En **Devices → USB** (*Dispositivos → USB*) no sale el móvil, o sale en gris | Marca **Enable USB Controller** (*Habilitar controlador USB*) en **Settings → USB** (*Configuración → USB*), con la máquina apagada (paso 6) |
| Sale `Failed to attach the USB device` | Otro programa de Windows está usando el móvil. Ciérralo y repite (paso 6) |
| `unshare: unrecognized option` | Cada opción lleva dos guiones: `--pid`, `--fork`, `--mount-proc`, `--uts` (paso 7) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| Se sabe qué son el anfitrión, el hipervisor y el invitado, y qué archivos forman una máquina virtual |  |
| Se sabe a qué componente de un ordenador corresponde cada ajuste de la máquina |  |
| La máquina usa UEFI, y se ha visto qué hace el firmware sin nada que arrancar |  |
| Ubuntu Server está instalado, con la partición EFI en `/boot/efi` y la raíz en `/` |  |
| El sistema está actualizado, y se ha instalado y desinstalado un programa con `apt` |  |
| La máquina tiene la instantánea `Actualizado`, tomada con la máquina apagada |  |
| El hardware de la máquina está comparado con el del equipo real en la ficha, y se sabe por qué solo coincide el procesador |  |
| El móvil se ha pasado a la máquina, se ha visto con `lsusb` y `dmesg`, con los mismos números que en Windows, y se ha devuelto a Windows |  |
| Se sabe qué es un contenedor y en qué se diferencia de una máquina virtual, comprobado con `unshare` |  |

---

## Hazlo tú

Una tarea corta, sin pasos, en la máquina `ubuntu-arranque`, para comprobar que se ha entendido la práctica. Lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### Volver a la instantánea

Instala otra vez `tree` y comprueba que funciona. Después, deja la máquina como estaba en la instantánea `Actualizado`, **sin** desinstalar `tree` con `apt`.

**Pista.** Lo que hace restaurar una instantánea está en [«Instantáneas y estado actual»](../apuntes.md#instantáneas-y-estado-actual), en los apuntes de la UD2. Se restaura con la máquina apagada, igual que se toma.

**Comprueba que…** después de restaurar e iniciar la máquina, `tree` ya no existe (`Command 'tree' not found`) y, en la pestaña *Snapshots*, **Current State** cuelga de `Actualizado`.

<details>
<summary>Solución</summary>

```bash
sudo apt install tree
tree -L 1 /boot
sudo poweroff
```

En la ventana principal de VirtualBox, pestaña *Snapshots*: clic derecho en `Actualizado` → **Restore…** (*Restaurar*), con la casilla **Create a snapshot of the current machine state** desmarcada, y **Restore**. Después, clic en **Current State** y **Start**. Al entrar, `tree` ya no existe: restaurar tira todo lo que se hizo desde que se tomó la instantánea, también instalar `tree`.

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** Al encender una máquina sale `No bootable option or device was found`. ¿En qué fase del arranque se ha parado y qué se revisa?

<details>
<summary>Solución</summary>

En la fase 1, el firmware: no encuentra nada que arrancar. Se revisan el orden de arranque, el disco y la partición EFI ([apuntes de la UD2, apartado 8](../apuntes.md#8-el-arranque-y-los-gestores-de-arranque)).

</details>

**2.** ¿Por qué una instantánea no sirve como copia de seguridad?

<details>
<summary>Solución</summary>

Porque depende del disco original, en el mismo ordenador: si se borra o se estropea el `.vdi`, se pierden la máquina y sus instantáneas. Una copia de seguridad es copiar los archivos de la máquina a otro sitio, o exportarla ([apuntes de la UD2, apartado 5](../apuntes.md#5-máquinas-virtuales)).

</details>

**3.** Una empresa quiere probar su aplicación web, que funciona en Linux, en Windows 11 y en Ubuntu, y además necesita ejecutar diez copias de esa aplicación en su servidor Linux. ¿Qué usaría para cada cosa, máquinas virtuales o contenedores? ¿Por qué?

<details>
<summary>Solución</summary>

Para probar en Windows 11 y en Ubuntu, **máquinas virtuales**: cada una lleva su propio sistema operativo, y un contenedor no puede llevar otro sistema distinto. Para las diez copias en el servidor Linux, **contenedores**: comparten el kernel del servidor, ocupan megabytes y arrancan al instante, mientras que diez máquinas virtuales serían diez sistemas completos ([apuntes de la UD2, «Los contenedores»](../apuntes.md#los-contenedores)).

</details>
