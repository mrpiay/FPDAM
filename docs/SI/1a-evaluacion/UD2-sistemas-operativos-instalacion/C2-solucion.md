# SI · Cuestionario C2 · soluciones

Las salidas de las máquinas virtuales (`ubuntu-arranque`, `valora-servidor`, `windows11` y `arranque-dual`) son las de las actividades y de la guía de valora. Las de Ubuntu (WSL) y de Windows son las de un equipo de prueba: los números que dependen del equipo (los PID, cuántos procesos hay, los núcleos) pueden ser otros en cada uno.

## Cuestiones sobre las actividades y el proyecto

### Las actividades

**1.** De [A22, paso 2](actividades/A22-los-sistemas-operativos-del-equipo.md#paso-2--los-procesos): un proceso creado y terminado a mano en Ubuntu. En el terminal de Ubuntu (WSL), ejecuta:

```bash
ps -e --no-headers | wc -l
sleep 300 &
ps -o pid,user,stat,cmd
```

Después, `kill` con el PID que haya salido en la línea de `sleep 300`, y otra vez `ps -o pid,user,stat,cmd`. En la actividad salió esto:

```text
[1] 438
    PID USER     STAT CMD
    407 ana      Ss   -bash
    438 ana      S    sleep 300
    439 ana      R+   ps -o pid,user,stat,cmd
```

- a) ¿Qué dice `ps -e --no-headers | wc -l` en tu equipo, y qué hace cada una de las dos órdenes unidas por la tubería?
- b) ¿Qué quieren decir la `S` de `sleep 300` y la `R` de `ps`? ¿Por qué `ps` sale siempre en `R`?
- c) ¿Para qué sirve el `&` del final de `sleep 300 &`? ¿Qué pasa después de `kill`, y por qué hay que usar el PID de tu salida y no el `438` de la actividad?

**Respuesta.**

- a) Depende del equipo: en el de prueba, `64`; en la actividad salían unos cuantos más. `ps -e --no-headers` escribe todos los procesos, uno por línea y sin la línea de títulos, y `wc -l` cuenta las líneas que le llegan por la tubería (`|`): el resultado es el número de procesos en marcha.
- b) `S` es **esperando** (*sleeping*): `sleep 300` no hace nada hasta que pasen los 300 segundos, y mientras tanto no gasta procesador. `R` es **en ejecución** (*running*). `ps` sale siempre en `R` porque es el proceso que se está ejecutando en el momento de hacer la lista: se ve a sí mismo trabajando.
- c) El `&` lo arranca **en segundo plano**: el terminal no espera a que termine y devuelve el *prompt*, así que se puede seguir escribiendo; `[1] 438` es el número de trabajo y el PID. Después de `kill`, `sleep 300` ya no aparece en `ps` y el terminal avisa con `Terminated`. Cada proceso recibe su PID al arrancar, distinto en cada equipo y cada vez: con un PID que no existe, `kill` responde `No such process`, y con uno que existe, terminaría otro proceso.

([A22, paso 2](actividades/A22-los-sistemas-operativos-del-equipo.md#paso-2--los-procesos) y [UD2, «Las funciones, una a una»](apuntes.md#las-funciones-una-a-una).)

**2.** De [A22, paso 5](actividades/A22-los-sistemas-operativos-del-equipo.md#paso-5--la-seguridad): la seguridad en Ubuntu. En el terminal de Ubuntu (WSL), ejecuta:

```bash
id
ls -l /etc/shadow
cat /etc/shadow
```

En la actividad, `sudo wc -l /etc/shadow` respondió además `33 /etc/shadow`.

- a) En la salida de `id`, ¿qué grupo es el que deja administrar el sistema con `sudo`?
- b) ¿Qué dicen el propietario y los permisos `rw-r-----` de `/etc/shadow`? ¿Por qué `cat /etc/shadow` responde `Permission denied`?
- c) ¿Quién impide leer el archivo, el programa `cat` o el kernel? ¿Por qué `sudo wc -l /etc/shadow` sí puede leerlo, y qué contraseña pide?

**Respuesta.**

- a) El grupo **`sudo`** (`27(sudo)` en la salida de `id`): quien está en él puede ejecutar órdenes como administrador con `sudo`. El usuario creado al instalar Ubuntu entra en ese grupo.
- b) El propietario es `root` (y el grupo, `shadow`). `rw-r-----` son tres grupos de permisos: el propietario puede leer y escribir (`rw-`); el grupo `shadow`, solo leer (`r--`); los demás, nada (`---`). Un usuario normal está en «los demás», así que no puede ni leerlo: es el archivo de las contraseñas cifradas.
- c) El **kernel**: `cat` pide abrir el archivo y el kernel comprueba los permisos antes de dejarlo; como no los hay, devuelve el error y `cat` solo lo escribe. Con `sudo`, `wc` se ejecuta como `root`, que sí tiene permiso, y cuenta sus líneas (una por usuario del sistema). `sudo` pide la contraseña del **usuario de Ubuntu**, la que se puso al instalar WSL, no la de Windows.

([A22, paso 5](actividades/A22-los-sistemas-operativos-del-equipo.md#paso-5--la-seguridad) y [UD2, «Las funciones, una a una»](apuntes.md#las-funciones-una-a-una).)

**3.** De [A23, paso 2](actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-2--arrancar-sin-sistema) y [paso 3](actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-3--instalar-ubuntu-server). Al encender `ubuntu-arranque` sin nada instalado, el firmware escribe:

```text
BdsDxe: failed to load Boot0001 "UEFI VBOX HARDDISK VB…" from PciRoot(0x0)/…: Not Found
BdsDxe: No bootable option or device was found.
BdsDxe: Press any key to enter the Boot Manager Menu.
```

Y después, al instalar, la pantalla **Storage configuration** muestra dos particiones: la **ESP**, de 1 GB, `fat32`, montada en `/boot/efi`, y la **raíz**, el resto, `ext4`, montada en `/`.

- a) ¿En qué fase del arranque se para la máquina, y por qué no encuentra nada que arrancar en el disco? ¿Por qué el *Boot Manager* ofrece el disco y la red, pero no el DVD?
- b) ¿Por qué la partición EFI va en FAT32 y la raíz en ext4?
- c) ¿Por qué **Use EFI** tiene que estar marcado antes de instalar, y qué pasaría si se marcara después?

**Respuesta.**

- a) En la **fase 1, el firmware**. El firmware UEFI ha probado el disco (`Boot0001`), pero está vacío: no tiene partición EFI ni ningún programa de arranque (`Not Found`), y por eso dice `No bootable option or device was found`. El *Boot Manager* ofrece el disco (que ve, aunque no tenga nada) y el arranque por red (PXE); el DVD no sale porque está vacío: la ISO todavía no se ha metido.
- b) La EFI va en **FAT32** porque es el sistema de archivos que el estándar UEFI obliga a leer al firmware: de ahí ejecuta el programa de arranque. La raíz va en **ext4**, el sistema de archivos de Linux, con permisos y diario.
- c) Porque el instalador prepara el disco para el firmware que encuentra: con UEFI hace la tabla GPT y la partición EFI. Sin EFI, la máquina arranca con BIOS heredada, y no hay partición EFI, ni `efibootmgr`, ni *Boot Manager*. Si se marcara después, Ubuntu, instalado para BIOS, dejaría de arrancar: habría que reinstalar.

([A23, pasos 1, 2 y 3](actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-2--arrancar-sin-sistema), [UD2, «El firmware: BIOS y UEFI»](apuntes.md#el-firmware-bios-y-uefi) y [«Sistemas de archivos: FAT32, ext4 y NTFS»](apuntes.md#sistemas-de-archivos-fat32-ext4-y-ntfs).)

**4.** De [A23, paso 7](actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-7--máquina-virtual-y-contenedor): en `ubuntu-arranque`, fuera y dentro de un entorno aislado como el de un contenedor.

```text
$ hostname ; uname -r ; ps -e --no-headers | wc -l
ubuntu-arranque
7.0.0-43-generic
128
$ sudo unshare --pid --fork --mount-proc --uts bash
# ps -e ; uname -r ; hostname contenedor ; hostname
    PID TTY          TIME CMD
      1 tty1     00:00:00 bash
      5 tty1     00:00:00 ps
7.0.0-43-generic
contenedor
# exit
$ hostname
ubuntu-arranque
```

- a) Dentro solo se ven dos procesos. ¿Han dejado de funcionar los otros? ¿Qué opciones de `unshare` lo consiguen?
- b) ¿Por qué `uname -r` da el mismo kernel dentro y fuera? ¿Qué diferencia eso a un contenedor de una máquina virtual como `ubuntu-arranque`?
- c) ¿Por qué después de `exit` el nombre vuelve a ser `ubuntu-arranque`? ¿Qué costó tener en marcha `ubuntu-arranque` y qué costó el entorno de `unshare`?

**Respuesta.**

- a) No: los otros siguen funcionando, pero no se ven. Lo consiguen `--pid` y `--fork`, que abren un espacio de procesos nuevo en el que `bash` es el proceso 1, y `--mount-proc`, que prepara `/proc` (de donde lee `ps`) para que muestre solo los de dentro.
- b) Porque no se ha arrancado ningún sistema nuevo: el entorno de `unshare` usa **el mismo kernel** que la máquina. Un contenedor solo aísla la aplicación y comparte el kernel del sistema en el que funciona; una máquina virtual simula hardware y lleva **su propio sistema operativo**, con su kernel.
- c) Porque `--uts` dio al entorno un nombre de equipo propio: `hostname contenedor` lo cambió solo dentro, y al salir no queda nada. Tener `ubuntu-arranque` costó crear una máquina e instalar un sistema completo, de gigabytes; el entorno de `unshare` es una orden que se abre al instante, porque es arrancar un proceso.

([A23, paso 7](actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-7--máquina-virtual-y-contenedor) y [UD2, «Los contenedores»](apuntes.md#los-contenedores).)

**5.** De [A24, paso 1](actividades/A24-el-arranque-por-dentro.md#paso-1--las-piezas-del-arranque) y [paso 2](actividades/A24-el-arranque-por-dentro.md#paso-2--el-menú-de-grub), en `ubuntu-arranque`:

```text
$ sudo efibootmgr
BootCurrent: 0003
BootOrder: 0003,0000,0001
Boot0003* Ubuntu       HD(1,GPT,…)/\EFI\ubuntu\shimx64.efi
$ grep GRUB_TIMEOUT /etc/default/grub
GRUB_TIMEOUT_STYLE=hidden
GRUB_TIMEOUT=0
```

Después se cambian esas dos líneas por `GRUB_TIMEOUT_STYLE=menu` y `GRUB_TIMEOUT=10` con `sudo nano /etc/default/grub`, y se ejecuta `sudo update-grub`.

- a) ¿Qué guarda el firmware en `Boot0003* Ubuntu`, y qué dice `BootOrder`? ¿Dónde está el archivo `shimx64.efi` y qué arranca?
- b) ¿Qué hace el arranque con `hidden` y `0`, y qué hace con `menu` y `10`? ¿Cómo se hace aparecer el menú cuando está oculto?
- c) ¿Para qué sirve `sudo update-grub`? ¿Por qué se cambia `/etc/default/grub` y no `/boot/grub/grub.cfg`, y qué pasa si se reinicia sin ejecutarlo?

**Respuesta.**

- a) Una **entrada de arranque**: un nombre (`Ubuntu`) y la ruta de un archivo (`\EFI\ubuntu\shimx64.efi`) en la partición 1, la EFI. Está en la memoria del firmware, no en el disco. `BootOrder` es el orden en que el firmware prueba las entradas: primero la `0003`, Ubuntu. `shimx64.efi` está en la partición EFI (`/boot/efi/EFI/ubuntu`); está firmado para Secure Boot y arranca `grubx64.efi`, que es GRUB.
- b) Con `hidden` y `0`, GRUB no muestra el menú ni espera: arranca directamente la entrada por defecto. Con `menu` y `10`, muestra el menú con una cuenta atrás de 10 segundos y, si no se toca nada, arranca la primera. Un menú oculto se hace aparecer pulsando **Esc** una vez justo cuando desaparece el logo del firmware (más de una vez lleva a `grub>`).
- c) `sudo update-grub` lee `/etc/default/grub` y **genera** `/boot/grub/grub.cfg`, que es lo que lee GRUB al arrancar. `grub.cfg` no se edita a mano porque `update-grub` lo vuelve a escribir entero. Si se reinicia sin ejecutarlo, no cambia nada: GRUB sigue leyendo el `grub.cfg` de antes, con el menú oculto.

([A24, pasos 1 y 2](actividades/A24-el-arranque-por-dentro.md#paso-2--el-menú-de-grub), [UD2, «GRUB, el gestor de arranque de Linux»](apuntes.md#grub-el-gestor-de-arranque-de-linux) y [«Las piezas del arranque de Ubuntu con UEFI»](apuntes.md#las-piezas-del-arranque-de-ubuntu-con-uefi).)

**6.** De [A24, paso 3](actividades/A24-el-arranque-por-dentro.md#paso-3--opciones-avanzadas-parámetros-y-modo-de-recuperación) y [paso 4](actividades/A24-el-arranque-por-dentro.md#paso-4--romper-el-arranque-y-recuperarlo). En el modo de recuperación, el *Recovery Menu* dice `filesystem state: read-only`, y en el terminal de `root` se escribe:

```bash
mount -o remount,rw /
passwd ana
```

Y en el paso 4 se rompe el arranque con `sudo mv /boot/grub/grub.cfg /boot/grub/grub.cfg.roto` y `sudo reboot`: sale `grub>`. Se recupera restaurando la instantánea `Antes de romper`, con la casilla **Create a snapshot of the current machine state** desmarcada.

- a) ¿Por qué hace falta `mount -o remount,rw /` antes de `passwd`? ¿Qué error da `passwd` si falta? ¿Por qué el modo de recuperación entra como `root` sin contraseña?
- b) ¿Qué dice `grub>` de la fase en la que falla el arranque? ¿Qué no encuentra GRUB?
- c) ¿Por qué la instantánea se toma con la máquina apagada y **antes** del `mv`? ¿Por qué la casilla se deja desmarcada al restaurar?

**Respuesta.**

- a) Porque el modo de recuperación arranca con el disco en **solo lectura** (el `ro` de los parámetros del kernel), y `passwd` tiene que escribir la contraseña nueva en `/etc/shadow`. `mount -o remount,rw /` vuelve a montar la raíz en lectura y escritura. Sin ella, `passwd` falla con `Authentication token manipulation error`. Entra como `root` sin contraseña porque es un modo de reparación al que solo se llega con el ordenador delante, desde el menú de GRUB.
- b) Que el fallo está en la **fase 2, el gestor de arranque**: GRUB ha arrancado, pero no encuentra su configuración, `/boot/grub/grub.cfg` (se le cambió el nombre), y sin ella no sabe qué kernel cargar.
- c) Con la máquina apagada, la instantánea guarda solo el disco y la configuración, y al volver a ella la máquina arranca limpia. Se toma antes del `mv` porque una instantánea es una foto del momento en que se toma: tomada después, guardaría el arranque roto. La casilla se deja desmarcada porque guardaría antes el estado actual, que es el roto, en otra instantánea que no sirve para nada.

([A24, pasos 3 y 4](actividades/A24-el-arranque-por-dentro.md#paso-4--romper-el-arranque-y-recuperarlo), [UD2, apartado 8](apuntes.md#8-el-arranque-y-los-gestores-de-arranque) y [«Instantáneas y estado actual»](apuntes.md#instantáneas-y-estado-actual).)

**7.** De [A25, paso 2](actividades/A25-mini-servidor-web.md#paso-2--la-dirección-ip-de-ubuntu) y [paso 3](actividades/A25-mini-servidor-web.md#paso-3--la-página-y-el-servidor), en `ubuntu-arranque`, con el adaptador 1 en NAT y el 2 en solo-anfitrión:

```text
$ ip -br addr
lo               UNKNOWN        127.0.0.1/8 ::1/128
enp0s3           UP             10.0.2.15/24 fe80::a00:27ff:fe4e:66a1/64
enp0s8           DOWN
```

Después de crear `/etc/netplan/60-hostonly.yaml` con `dhcp4: true` para `enp0s8` y de `sudo netplan apply`, `enp0s8` tiene `192.168.56.101/24`. Desde Windows, `ping 192.168.56.101` responde y `ping 10.0.2.15` no.

En un terminal de Windows (PowerShell), ejecuta `ipconfig` y busca el adaptador que tiene `192.168.56.1`. Después, en el terminal de Ubuntu (WSL), ejecuta `python3 -m http.server 80`.

- a) ¿Qué es cada una de las tres interfaces de la primera salida? ¿Por qué `enp0s8` sale `DOWN` y sin IP?
- b) ¿Qué adaptador de tu Windows tiene `192.168.56.1`? ¿Por qué Windows llega a `192.168.56.101` y no a `10.0.2.15`?
- c) ¿Qué responde `python3 -m http.server 80` en WSL, y por qué? ¿Por qué el servidor de la actividad usa el 8000 y la dirección del navegador lleva `:8000`?

**Respuesta.**

- a) `lo` es la interfaz de bucle: la máquina hablando consigo misma, no es una tarjeta. `enp0s3` es el adaptador 1, en NAT, con `10.0.2.15`. `enp0s8` es el adaptador 2, solo-anfitrión. Sale `DOWN` y sin IP porque Ubuntu Server configuró al instalarse solo la tarjeta que había entonces, la 1: la 2 se añadió después y nadie le pidió una IP, hasta el archivo de netplan con `dhcp4: true`.
- b) El adaptador de VirtualBox para la red solo-anfitrión: en el equipo de prueba, `ipconfig` lo llama `Ethernet adapter Ethernet 2` (su descripción, que se ve con `ipconfig /all`, es `VirtualBox Host-Only Ethernet Adapter`), con `192.168.56.1` y sin puerta de enlace; el nombre puede cambiar en cada equipo. Windows tiene una tarjeta en la red `192.168.56.x`, la misma que `enp0s8`, y por eso llega a `192.168.56.101`. En la red `10.0.2.x` del NAT no tiene ninguna: esa red está dentro de VirtualBox, detrás de su router virtual, y desde fuera no se ve.
- c) Falla con `PermissionError: [Errno 13] Permission denied`: en Linux, los puertos por debajo de 1024 solo los puede abrir `root`, y el terminal es de un usuario normal. Por eso la actividad usa un puerto alto, el 8000, que no necesita permisos especiales. El navegador da por hecho el 80, el estándar de HTTP; cualquier otro se escribe detrás de la IP y de dos puntos: `http://192.168.56.101:8000`.

([A25, pasos 2 y 3](actividades/A25-mini-servidor-web.md#paso-2--la-dirección-ip-de-ubuntu), [Las tarjetas de red, apartados 4](../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#4-nat) y [5](../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#5-host-only-adaptador-solo-anfitrión), y [UD2, «Los puertos: a qué programa se llega»](apuntes.md#los-puertos-a-qué-programa-se-llega).)

**8.** De [A26, paso 1](actividades/A26-windows-en-una-maquina-virtual.md#paso-1--crear-la-máquina-virtual), [paso 5](actividades/A26-windows-en-una-maquina-virtual.md#paso-5--las-particiones-de-windows) y [paso 9](actividades/A26-windows-en-una-maquina-virtual.md#paso-9--volver-al-punto-de-restauración), la máquina `windows11`:

| Ajuste | Valor |
|---|---|
| Skip Unattended Installation | Marcado |
| TPM | v2.0 |
| Enable Secure Boot | Marcado |
| Disco | VDI, 80 GB, sin *Pre-allocate Full Size* |

En `diskpart`, `list disk` marca el disco con `*` en la columna **Gpt**, y `list partition` muestra una partición **reservada** que Administración de discos no enseña. En el paso 9, después de restaurar el punto `antes-de-aplicaciones`, 7-Zip ya no está y `despues-del-punto.txt` sigue en el Escritorio.

- a) ¿Qué pasaría si no se marcara **Skip Unattended Installation**? ¿Por qué hacen falta el TPM v2.0 y el arranque seguro?
- b) ¿Qué cuatro particiones crea Windows en el disco GPT, y para qué sirve cada una?
- c) ¿Por qué el punto de restauración quita 7-Zip y no toca el archivo del Escritorio? ¿Por qué no sirve para recuperar un documento borrado?

**Respuesta.**

- a) VirtualBox haría una **instalación desatendida**: instalaría Windows solo, con un archivo de respuestas, sin que se vean las pantallas, y no se podrían ver ni documentar. El TPM 2.0 y el arranque seguro son **requisitos de Windows 11**: sin ellos, el instalador dice «Este equipo no puede ejecutar Windows 11».
- b) La **partición de sistema EFI** (FAT32, con el Windows Boot Manager), la **reservada**, MSR (sin sistema de archivos, para uso interno de Windows), **`C:`** (NTFS, el sistema y los programas) y la de **recuperación** (con WinRE, el entorno de recuperación). El disco es GPT porque la máquina arranca con UEFI, y Windows con UEFI exige GPT.
- c) Porque un punto de restauración guarda los archivos del sistema, el registro, los drivers y los programas instalados, pero **no los archivos personales**: deshace lo instalado después (7-Zip) y deja los documentos como estén. Por eso un documento borrado no vuelve: el punto nunca lo guardó. Además está en el mismo disco: no es una copia de seguridad.

([A26, pasos 1, 5, 7 y 9](actividades/A26-windows-en-una-maquina-virtual.md#paso-1--crear-la-máquina-virtual), [Instalar Windows, apartado 3](apuntes-instalar-windows.md#3-la-máquina-virtual-para-windows-11-en-virtualbox), [«MBR y GPT»](apuntes-instalar-windows.md#mbr-y-gpt) y [«Puntos de restauración»](apuntes-instalar-windows.md#puntos-de-restauración).)

**9.** De [A27, paso 4](actividades/A27-arranque-dual.md#paso-4--el-primer-arranque-con-dos-sistemas), [paso 5](actividades/A27-arranque-dual.md#paso-5--que-grub-encuentre-windows) y [paso 6](actividades/A27-arranque-dual.md#paso-6--ajustar-el-menú-de-grub), en `ubuntu-dual`, con Windows y Ubuntu en el mismo disco:

```text
$ sudo ls /boot/efi/EFI
Microsoft  ubuntu
$ grep -E "GRUB_DEFAULT|GRUB_TIMEOUT|OS_PROBER" /etc/default/grub
GRUB_DEFAULT="Windows Boot Manager (on /dev/sda1)"
GRUB_TIMEOUT_STYLE=menu
GRUB_TIMEOUT=10
GRUB_DISABLE_OS_PROBER=false
```

Antes del paso 5, `sudo update-grub` avisaba `Warning: os-prober will not be executed to detect other bootable partitions.`; después, dice `Found Windows Boot Manager on …`.

- a) ¿Por qué en la partición EFI hay dos carpetas? ¿Por qué Ubuntu no necesita su propia partición EFI?
- b) ¿Qué hace `os-prober`, y para qué sirve `GRUB_DISABLE_OS_PROBER=false`? ¿Por qué antes Windows no salía en el menú de GRUB?
- c) ¿Qué consigue `GRUB_DEFAULT` con el título de Windows? ¿Por qué el título es más seguro que el número de la entrada?

**Respuesta.**

- a) Porque la partición EFI guarda los programas de arranque de **cada sistema instalado**: `Microsoft`, con el Windows Boot Manager (`bootmgfw.efi`), y `ubuntu`, con `shimx64.efi` y GRUB. Ubuntu usa la que ya creó Windows, sin formatearla: con una basta, porque el firmware tiene una entrada para cada sistema que apunta a su carpeta.
- b) `os-prober` busca otros sistemas en las demás particiones para que `update-grub` les añada una entrada en el menú. Desde GRUB 2.06 viene desactivado: `GRUB_DISABLE_OS_PROBER=false` lo activa. Antes, `update-grub` no lo ejecutaba (es lo que decía el aviso), así que no sabía que había un Windows y no escribía su entrada en `grub.cfg`.
- c) Que, si no se toca nada, al acabar la cuenta atrás de 10 segundos arranque **Windows**, y no la primera entrada, Ubuntu (`0`). El número de una entrada cambia si cambian las entradas (por ejemplo, con un kernel nuevo o con otro sistema); el título exacto sigue señalando la misma.

([A27, pasos 4, 5 y 6](actividades/A27-arranque-dual.md#paso-5--que-grub-encuentre-windows), [UD2, «Las piezas del arranque de Windows con UEFI»](apuntes.md#las-piezas-del-arranque-de-windows-con-uefi) y [apartado 8](apuntes.md#8-el-arranque-y-los-gestores-de-arranque).)

### valora

**10.** De la [semana 8 de valora](../proyectos/valora/guia.md#semana-8--el-sistema-operativo-del-servidor), la comparación de la ficha del servidor:

| | Ubuntu Server | Windows 11 |
|---|---|---|
| Tareas, usuarios, procesadores | Multitarea, multiusuario, multiprocesador simétrico | Multitarea, multiusuario, multiprocesador simétrico |
| Interfaz | Textual | Gráfica |
| Servicios | En red | De escritorio |
| Requisitos | 1,5 GB de memoria mínima para instalar desde la ISO; 25 GB de disco recomendados | 4 GB de memoria, 64 GB de disco, UEFI con arranque seguro y TPM 2.0 |
| Licencia | Libre, gratis | Propietaria, de pago |

- a) ¿Por qué la interfaz textual es una ventaja para este servidor, que no tiene pantalla?
- b) ¿Qué decide la fila de requisitos de Ubuntu Server en la máquina virtual de la semana 9?
- c) ¿Qué suma la licencia de cada uno al presupuesto de la semana 6? ¿Por qué «gratis» no basta para decir que Ubuntu Server es libre?

**Respuesta.**

- a) El servidor se usa por la red, sin nadie delante: una interfaz gráfica gastaría memoria y disco en algo que nadie ve, y además necesita más actualizaciones. La textual es ligera y se maneja con el terminal, que es lo que hace falta para administrarlo.
- b) Los ajustes de la máquina `valora-servidor`: la memoria, 2048 MB, más que los 1,5 GB mínimos para instalar desde la ISO y sin quitarle al anfitrión lo que necesita; y el disco de 25 GB, el recomendado.
- c) Ubuntu Server no suma nada: es gratis. Windows 11 sumaría su licencia, que es de pago. «Libre» habla de las cuatro libertades (usar, estudiar, modificar y redistribuir), no del precio: hay programas gratis que no son libres (Chrome) y programas libres que se pagan (Red Hat Enterprise Linux). Ubuntu Server es libre por su licencia, la GPL y otras.

([valora, semana 8](../proyectos/valora/guia.md#semana-8--el-sistema-operativo-del-servidor), [UD2, «Comparar sistemas»](apuntes.md#comparar-sistemas-requisitos-uso-y-licencia) y [apartado 4](apuntes.md#4-licencias-de-software).)

**11.** De la [semana 9 de valora](../proyectos/valora/guia.md#semana-9--instalar-el-servidor-en-una-máquina-virtual): la máquina `valora-servidor` (2048 MB, 2 procesadores, disco de 25 GB, **Use EFI** marcado), con los dos JSON descargados dentro con `wget` desde la dirección de las valoraciones, `https://mrpiay.github.io/FPDAM/PMDM/1a-evaluacion/proyectos/valora/publicadas/`. Las órdenes, en el servidor, y el final de lo que escriben los tres `wget`:

```bash
hostname
cd ~/dam/si/valora/publicadas
wget https://mrpiay.github.io/FPDAM/PMDM/1a-evaluacion/proyectos/valora/publicadas/valora1.json
wget https://mrpiay.github.io/FPDAM/PMDM/1a-evaluacion/proyectos/valora/publicadas/valora2.json
wget https://mrpiay.github.io/FPDAM/PMDM/1a-evaluacion/proyectos/valora/publicadas/valora3.json
```

```text
‘valora1.json’ saved [345/345]
‘valora2.json’ saved [345/345]
ERROR 404: Not Found.
```

- a) ¿Qué dice `hostname`, y de dónde sale ese nombre? ¿Para qué sirve que salga también en el *prompt*?
- b) ¿Qué quiere decir `saved [345/345]`? ¿Por qué el archivo del servidor ocupa lo mismo que el de Ubuntu (WSL)? ¿Por qué `valora3.json` da `ERROR 404: Not Found`, y qué queda en la carpeta?
- c) ¿Por qué `wget` puede descargar de Internet con la red tal como queda la máquina al instalarla? ¿Para qué se toma después la instantánea `Instalado`, y por qué con `sudo poweroff` antes?

**Respuesta.**

- a) `valora-servidor`: es el nombre del servidor que se escribió en **Profile configuration** al instalar. Sale también en el *prompt* (`ana@valora-servidor:~$`), y así se sabe en todo momento en qué máquina se está escribiendo: en `valora-servidor`, en `ubuntu-arranque` o en WSL.
- b) Que se han recibido 345 bytes de los 345 que tiene el archivo: la descarga está completa. Ocupa lo mismo que en WSL porque es **el mismo archivo**, byte a byte: sale de la misma dirección, la misma de la que descarga las valoraciones la app valora de PMDM, y 345 bytes son las 13 valoraciones de unos 26 bytes de la semana 4. `valora3.json` da `404` porque no existe en esa dirección: la 3ª evaluación aún no está publicada. `wget` no descarga nada, y en la carpeta quedan solo `valora1.json` y `valora2.json`. Es la misma respuesta que dará el servidor de valora en la semana 10 a quien pida un archivo que no tiene.
- c) Porque la máquina queda con su adaptador 1 en **NAT**, que tiene salida a Internet a través del anfitrión. La instantánea `Instalado` es el punto al que volver si algo se estropea sin arreglo en las semanas siguientes: el servidor recién instalado, con los JSON dentro. Se apaga antes con `sudo poweroff` porque, con la máquina apagada, la instantánea guarda solo el disco y la configuración, y al volver a ella la máquina arranca limpia.

Los tres `wget` se han comprobado en Ubuntu (WSL) con esas mismas direcciones: los dos publicados terminan en `saved [345/345]` y el tercero, en `ERROR 404: Not Found.`

([valora, semana 9](../proyectos/valora/guia.md#semana-9--instalar-el-servidor-en-una-máquina-virtual), [UD2, «La red de la máquina: NAT»](apuntes.md#la-red-de-la-máquina-nat) y [«Instantáneas y estado actual»](apuntes.md#instantáneas-y-estado-actual).)

**12.** De la [semana 10 de valora](../proyectos/valora/guia.md#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos). En `valora-servidor`, ejecuta:

```bash
grep GRUB_TIMEOUT /etc/default/grub
ls ~/dam/si/valora/publicadas
```

En la guía, con el servidor web arrancado en esa carpeta, el terminal muestra:

```text
192.168.56.1 - - […] "GET /valora1.json HTTP/1.1" 200 -
192.168.56.1 - - […] code 404, message File not found
192.168.56.1 - - […] "GET /valora3.json HTTP/1.1" 404 -
```

- a) ¿Qué dicen las dos líneas de GRUB de tu servidor? ¿Por qué un servidor arranca con el menú oculto?
- b) En la semana 10 se borra `valora2.json` y se restaura la instantánea `GRUB oculto`. ¿Por qué vuelve el archivo? ¿Qué muestra `ls` en tu servidor?
- c) ¿Qué dicen la IP y el código de cada línea del servidor web? ¿Por qué el servidor se arranca en `publicadas`, y qué se vería en `http://192.168.56.101:8000/` si los documentos estuvieran en la misma carpeta?

**Respuesta.**

- a) Al terminar la semana 10: `GRUB_TIMEOUT_STYLE=hidden` y `GRUB_TIMEOUT=0`, menú oculto y sin espera. Un servidor tiene que arrancar solo y cuanto antes, sin nadie delante que elija una entrada. Si un día hace falta el menú, **Esc** lo hace aparecer una vez, y `/etc/default/grub.bak` permite volver al original.
- b) Porque la instantánea `GRUB oculto` se tomó con la máquina apagada **antes** del `rm`: restaurarla hace que el estado actual vuelva a ser una copia de esa foto, en la que el archivo existía, y tira lo hecho después. En el servidor, `ls` muestra `valora1.json  valora2.json`.
- c) `192.168.56.1` es la IP de Windows en la red solo-anfitrión: quien hace la petición. `200` quiere decir que el archivo se ha entregado; `404`, que no existe (`valora3.json`, la 3ª evaluación, no está publicada). El servidor entrega lo que hay en la carpeta en la que se arranca, y solo eso: por eso en la semana 2 los documentos se llevaron a `docs`. Sin `index.html`, `/` muestra la lista de los archivos de la carpeta: con los documentos al lado, la lista los enseñaría y se podrían descargar. Comprobado en WSL con `python3 -m http.server 8000` en una copia de `publicadas`: `valora1.json` dio `200`, `valora3.json` dio `404` con las dos líneas de arriba, y `/` listó solo los dos JSON.

([valora, semana 10](../proyectos/valora/guia.md#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos), [UD2, «GRUB, el gestor de arranque de Linux»](apuntes.md#grub-el-gestor-de-arranque-de-linux) y [«Los puertos: a qué programa se llega»](apuntes.md#los-puertos-a-qué-programa-se-llega).)

**13.** De la [semana 11](../proyectos/valora/guia.md#semana-11--actualizar-el-servidor-y-documentar-su-instalación) y la [semana 12 de valora](../proyectos/valora/guia.md#semana-12--romper-recuperar-y-cerrar-el-documento). En `valora-servidor`, ejecuta `lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS` (sin mirar los `loop`). En la semana 12, además, `sudo fdisk -l` dice `Disklabel type: gpt`, y se recupera `valora1.json` borrado sin restaurar ninguna instantánea:

```bash
cd ~/dam/si/valora
rm publicadas/valora1.json
tar -xzf copias/publicadas.tar.gz
ls -l publicadas
```

- a) ¿Qué particiones tiene el disco `sda` de tu servidor, con su tamaño, su sistema de archivos y dónde está montada cada una? ¿Por qué el disco es GPT?
- b) ¿Por qué `tar -xzf` devuelve `valora1.json` sin restaurar ninguna instantánea? ¿Qué se habría perdido restaurando una?
- c) Las instantáneas y la copia `copias/publicadas.tar.gz` del servidor están dentro del disco de la máquina; la copia de la semana 2 está en Ubuntu (WSL). ¿Cuál es la copia de seguridad de verdad, y por qué?

**Respuesta.**

- a) Según la guía: `sda`, de 25 GB, con `sda1`, de 1 GB, en `vfat` (FAT32), montada en `/boot/efi`, la partición EFI; y `sda2`, el resto, en `ext4`, montada en `/`, la raíz. Los tamaños exactos pueden variar un poco en cada servidor. El disco es GPT porque la máquina se creó con **Use EFI**, y con UEFI el instalador hace una tabla GPT con su partición EFI.
- b) Porque `copias/publicadas.tar.gz` tiene la carpeta `publicadas` entera, y `tar -xzf` la extrae en la carpeta en la que se está: vuelve a crear `publicadas/valora1.json`, con sus 345 bytes (y escribe encima de `valora2.json` la misma copia). Restaurar una instantánea habría deshecho **todo** lo hecho desde que se tomó, no solo el archivo borrado. Comprobado en WSL con una copia de la carpeta: después de `rm` y `tar -xzf`, `ls -l publicadas` vuelve a mostrar los dos archivos de 345 bytes.
- c) La de la semana 2, en Ubuntu (WSL): está **fuera** del servidor. Las instantáneas y la copia de `tar` del servidor dependen del disco de la máquina (`.vdi`), en el mismo ordenador: si ese disco se estropea o se borra, se pierden con él. Las instantáneas sirven para volver a un estado de la máquina, y la copia de dentro, para recuperar un archivo sin tocar nada más; ninguna de las dos es una copia de seguridad.

([valora, semana 11](../proyectos/valora/guia.md#semana-11--actualizar-el-servidor-y-documentar-su-instalación) y [semana 12](../proyectos/valora/guia.md#semana-12--romper-recuperar-y-cerrar-el-documento), [UD2, apartado 5](apuntes.md#5-máquinas-virtuales) y [apartado 7](apuntes.md#7-discos-y-particiones).)

## Cuestiones sobre los apuntes

Estas preguntas se responden con los [apuntes de la UD2](apuntes.md) y los de [Instalar Windows](apuntes-instalar-windows.md), aplicados a lo hecho en las actividades y en valora.

**14.** Según el [apartado 2 de los apuntes](apuntes.md#2-tipos-de-sistemas-operativos), un sistema operativo se clasifica por tareas, usuarios, procesadores, interfaz y servicios. En [A22, paso 7](actividades/A22-los-sistemas-operativos-del-equipo.md#paso-7--el-tipo-de-cada-sistema) se comprueba en Ubuntu. En el terminal de Ubuntu (WSL), ejecuta:

```bash
ps -eo user= | sort | uniq -c
nproc
lscpu | grep -E "^CPU\(s\)|Thread|Core|Socket"
```

- a) ¿De qué usuarios hay procesos en tu Ubuntu? ¿Qué criterio de la clasificación comprueba esa salida, y por qué todo sistema multiusuario es también multitarea?
- b) ¿Cuántos procesadores lógicos, núcleos e hilos por núcleo salen en tu equipo? ¿Qué quiere decir que Ubuntu sea multiprocesador **simétrico**?
- c) Clasifica `valora-servidor`, el Ubuntu Server de la [semana 9](../proyectos/valora/guia.md#semana-9--instalar-el-servidor-en-una-máquina-virtual), con los cinco criterios.

**Respuesta.**

- a) En el equipo de prueba salieron procesos de `_chrony`, `messagebus`, el usuario propio, `root`, `syslog` y `systemd-resolve`: los de cada equipo pueden ser otros. Comprueba que es **multiusuario**: hay procesos de varios usuarios a la vez (la persona, `root` y un usuario para cada servicio). Todo sistema multiusuario es multitarea porque varias personas a la vez significa varios programas a la vez, y para eso el sistema tiene que repartir el procesador entre ellos.
- b) En el equipo de prueba, `nproc` da `8`, y `lscpu`, `CPU(s): 8`, `Thread(s) per core: 2`, `Core(s) per socket: 4` y `Socket(s): 1`: un chip con 4 núcleos y 2 hilos por núcleo, 8 procesadores lógicos, los mismos que dice el Administrador de tareas. **Simétrico** (SMP) quiere decir que todos los núcleos son iguales y cualquiera ejecuta cualquier proceso, también el kernel: con `top` y la tecla **1** se ve que los usa todos.
- c) Multitarea, multiusuario, multiprocesador simétrico (sus 2 procesadores), de interfaz **textual** y **en red**: da un servicio, los archivos de las valoraciones, a otros equipos. Es también interactivo y de kernel monolítico (modular), como dice el apartado 2 de Ubuntu Server.

([A22, paso 7](actividades/A22-los-sistemas-operativos-del-equipo.md#paso-7--el-tipo-de-cada-sistema), [UD2, apartado 2](apuntes.md#2-tipos-de-sistemas-operativos) y [valora, semana 8](../proyectos/valora/guia.md#semana-8--el-sistema-operativo-del-servidor).)

**15.** Según el [apartado 7 de los apuntes](apuntes.md#7-discos-y-particiones) y [«Sistemas de archivos: FAT32, ext4 y NTFS»](apuntes.md#sistemas-de-archivos-fat32-ext4-y-ntfs). En [A27, paso 7](actividades/A27-arranque-dual.md#paso-7--las-particiones-vistas-desde-los-dos-sistemas), en el mismo disco GPT, `sudo fdisk -l` muestra particiones de tipo `EFI System`, `Microsoft reserved`, `Microsoft basic data` y `Linux filesystem`, y la actividad avisa:

> Mira cómo muestra Windows la partición de Ubuntu: qué tamaño, qué tipo y si tiene letra o sistema de archivos. **No hagas clic en ninguna opción de esa partición**: Windows no entiende `ext4` y, si se formatea o se elimina, Ubuntu desaparece.

- a) ¿Qué es la tabla de particiones, y qué diferencias hay entre MBR y GPT? ¿Por qué en un disco GPT no hacen falta particiones lógicas?
- b) ¿Qué sistema de archivos lleva cada una de las cuatro particiones de la lista, y qué sistema la usa?
- c) ¿Por qué Windows no muestra el contenido de la partición de Ubuntu? ¿Por qué Ubuntu sí puede leer la partición EFI?

**Respuesta.**

- a) La tabla de particiones es la lista de las particiones del disco: dónde empieza y acaba cada una, y de qué tipo es; está al principio del disco. **MBR** es la antigua, de la BIOS: como mucho 4 particiones principales y discos de hasta 2 TB, sin copia de la tabla. **GPT** es la de UEFI: hasta 128 particiones, discos enormes y una copia de la tabla al final del disco. Las lógicas son un truco de MBR para pasar de 4; con 128 no hacen falta.
- b) `EFI System`: FAT32 (`vfat`), la comparten los dos sistemas para arrancar. `Microsoft reserved`: sin sistema de archivos, de uso interno de Windows. `Microsoft basic data`: NTFS, `C:`, la de Windows. `Linux filesystem`: ext4, la raíz de Ubuntu (`/`).
- c) Porque Windows no entiende ext4: ve una partición de un tamaño, pero sin letra ni sistema de archivos que pueda leer, y por eso es fácil que alguien la formatee o la elimine pensando que está vacía. La partición EFI, en cambio, es FAT32, que entienden casi todos: Windows, Linux y el firmware UEFI.

([A27, paso 7](actividades/A27-arranque-dual.md#paso-7--las-particiones-vistas-desde-los-dos-sistemas), [UD2, apartado 7](apuntes.md#7-discos-y-particiones) y [«Sistemas de archivos: FAT32, ext4 y NTFS»](apuntes.md#sistemas-de-archivos-fat32-ext4-y-ntfs).)

**16.** Según el [apartado 9 de los apuntes](apuntes.md#9-actualizaciones-y-aplicaciones) y [«Instalar, actualizar y desinstalar aplicaciones»](apuntes-instalar-windows.md#instalar-actualizar-y-desinstalar-aplicaciones), Ubuntu y Windows instalan y actualizan de forma parecida. En [A22, paso 9](actividades/A22-los-sistemas-operativos-del-equipo.md#paso-9--las-actualizaciones) y en la [semana 11 de valora](../proyectos/valora/guia.md#semana-11--actualizar-el-servidor-y-documentar-su-instalación) se actualiza con `sudo apt update` y `sudo apt upgrade`, y el segundo `sudo apt update` termina en `All packages are up to date.`; en [A26, paso 8](actividades/A26-windows-en-una-maquina-virtual.md#paso-8--instalar-actualizar-y-desinstalar-aplicaciones), con Windows:

```powershell
winget search 7zip
winget install --id 7zip.7zip -e
winget upgrade
```

- a) ¿Qué hace cada una de las dos órdenes de `apt`, y por qué `update` va siempre antes? ¿Qué confirma el segundo `sudo apt update`?
- b) Di la orden de `apt` que hace lo mismo que cada orden de `winget` de la lista, y qué es el `Id` `7zip.7zip`.
- c) ¿Por qué un servidor como `valora-servidor` se actualiza antes que cualquier otro equipo? ¿Por qué los programas se instalan desde los repositorios o con `winget`, y no con un instalador de cualquier web?

**Respuesta.**

- a) `sudo apt update` descarga la lista actualizada de paquetes de los repositorios y no instala nada; `sudo apt upgrade` actualiza los paquetes instalados. `update` va antes porque, sin la lista nueva, `apt` no sabe que hay versiones nuevas y `upgrade` no actualizaría nada. El segundo `update` confirma que, con la lista al día, ya no queda nada pendiente.
- b) `winget search 7zip` busca el programa en el repositorio, como `apt search`; `winget install --id 7zip.7zip -e` lo instala, como `sudo apt install`; `winget upgrade` lista lo que tiene versión nueva, como `apt list --upgradable` (y `winget upgrade --all` lo actualiza todo, como `sudo apt upgrade`). `7zip.7zip` es el **identificador** del programa en el repositorio de `winget`, y `-e` pide que coincida exactamente.
- c) Porque un servidor está siempre encendido y en la red: un fallo de seguridad sin su parche es una vía de ataque abierta a todas horas. Los repositorios del sistema y `winget` descargan programas revisados y firmados (`winget` comprueba la firma del instalador); un instalador de cualquier web puede traer programas maliciosos.

([UD2, apartado 9](apuntes.md#9-actualizaciones-y-aplicaciones), [Instalar Windows, «Instalar, actualizar y desinstalar aplicaciones»](apuntes-instalar-windows.md#instalar-actualizar-y-desinstalar-aplicaciones), [A22, paso 9](actividades/A22-los-sistemas-operativos-del-equipo.md#paso-9--las-actualizaciones), [A26, paso 8](actividades/A26-windows-en-una-maquina-virtual.md#paso-8--instalar-actualizar-y-desinstalar-aplicaciones) y [valora, semana 11](../proyectos/valora/guia.md#semana-11--actualizar-el-servidor-y-documentar-su-instalación).)
