# SI · A24 · El arranque por dentro

## Introducción
Cuando un ordenador no arranca, la pregunta es siempre la misma: ¿en qué momento del arranque falla? Para responderla hay que saber qué pasa desde que se pulsa el botón de encendido hasta que aparece el inicio de sesión. Esta práctica lo mira por dentro en la máquina `ubuntu-arranque` de [A23 · Ubuntu Server en una máquina virtual](A23-ubuntu-server-en-una-maquina-virtual.md), un ordenador que se puede romper sin miedo.

**El flujo.** Cada vez que se enciende la máquina pasa lo mismo y en el mismo orden: el **firmware** (UEFI, *Unified Extensible Firmware Interface*) comprueba el hardware y ejecuta su entrada de arranque → el **gestor de arranque**, GRUB (*GRand Unified Bootloader*), muestra su menú y carga el **kernel** con sus parámetros → el kernel arranca **systemd**, el proceso 1, que pone en marcha los servicios → **inicio de sesión**. La práctica sigue ese orden: primero se localiza la pieza de cada fase (paso 1); después se configura el menú de GRUB (paso 2) y se usa para elegir kernel y entrar en el modo de recuperación (paso 3); se rompe la fase de GRUB y se recupera con una instantánea (paso 4); y, por último, se pide al firmware que arranque desde otro medio (paso 5). Teoría: [apuntes de la UD2, apartado 8 · El arranque y los gestores de arranque](../apuntes.md#8-el-arranque-y-los-gestores-de-arranque).

Es la **UD2 · Sistemas operativos. Instalación**: el gestor de arranque y las técnicas de recuperación del sistema.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **lo que se hace en la máquina lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento del arranque**.

**El objetivo es entender cada paso:** es lo que necesitas para responder el [cuestionario C2](../C2.md) y preparar los exámenes.

---

## Antes de empezar

- La máquina es `ubuntu-arranque`, con Ubuntu Server instalado, actualizado y con la instantánea `Actualizado` ([A23 · Ubuntu Server en una máquina virtual](A23-ubuntu-server-en-una-maquina-virtual.md), paso 4). Antes de encenderla, haz clic en **Current State**.
- El terminal de la máquina es el de esa práctica: **cada línea es una orden**, con su **Intro**; las órdenes se escriben (no se puede pegar); el **tabulador** completa y la **flecha arriba** recupera la orden anterior. Si no ves el *prompt*, pulsa **Intro**.
- El teclado y el ratón pasan a la máquina al hacer clic dentro de su ventana, y vuelven a tu ordenador con la **tecla anfitrión**.

## Qué se trabaja

| Qué | Pasos |
|---|---|
| Las fases del arranque, vistas desde dentro del sistema | 1 |
| El menú de GRUB: hacerlo aparecer y configurarlo | 2 |
| Opciones avanzadas, parámetros del kernel y modo de recuperación | 3 |
| Un arranque que falla y cómo recuperarlo con una instantánea | 4 |
| Arrancar desde otro medio sin tocar lo instalado | 5 |

**Los pasos se hacen en orden**: cada paso usa lo del anterior.

---

## Paso 1 · Las piezas del arranque

**Qué se consigue.** Ver, desde el sistema ya arrancado, dónde está la pieza de cada fase del arranque: firmware, GRUB, kernel y systemd ([apartado 8 de los apuntes de la UD2](../apuntes.md#8-el-arranque-y-los-gestores-de-arranque)).

**Lo que hay que saber.**

- El arranque tiene fases: **firmware** → **gestor de arranque** (GRUB) → **kernel** (con el initrd) → **systemd**, el proceso 1 → inicio de sesión.
- Cada fase tiene su pieza en un sitio: la entrada de arranque en el firmware, GRUB en la partición EFI (*Extensible Firmware Interface*), el kernel en `/boot`.
- Teoría: [apuntes de la UD2, «Las piezas del arranque de Ubuntu con UEFI»](../apuntes.md#las-piezas-del-arranque-de-ubuntu-con-uefi).

**Qué hay que hacer.** Arranca la máquina y entra con tu usuario. Escribe estas cinco órdenes, una a una. Debajo de cada una, qué mirar. Las que llevan `sudo` piden tu contraseña (`[sudo: authenticate] Password:`).

1. **El disco y sus particiones:**

   ```bash
   lsblk
   ```

   ```
   NAME   MAJ:MIN RM  SIZE RO TYPE MOUNTPOINTS
   loop0    7:0    0 50.1M  1 loop /snap/snapd/27710
   …
   sda      8:0    0   25G  0 disk
   ├─sda1   8:1    0    1G  0 part /boot/efi
   └─sda2   8:2    0 23.9G  0 part /
   sr0     11:0    1 1024M  0 rom
   ```

   `sda` es el disco; `sda1`, la **partición EFI**, montada en `/boot/efi`; `sda2`, la **raíz**, montada en `/`. `sr0` es el DVD (*Digital Versatile Disc*), vacío. Los `loop` no son discos, son programas (*snaps*): no hace falta mirarlos.

2. **La entrada de arranque que guarda el firmware:**

   ```bash
   sudo efibootmgr
   ```

   ```
   BootCurrent: 0003
   BootOrder: 0003,0000,0001
   Boot0000* UiApp        …
   Boot0001* UEFI VBOX HARDDISK VB…   …
   Boot0003* Ubuntu       HD(1,GPT,…)/\EFI\ubuntu\shimx64.efi
   ```

   `Boot0003* Ubuntu` es la entrada que creó el instalador: le dice al firmware que arranque el archivo `shimx64.efi` de la **partición 1** (la EFI). `BootOrder` es el orden en que el firmware prueba las entradas: primero Ubuntu.

3. **El programa de GRUB, en la partición EFI:**

   ```bash
   sudo ls /boot/efi/EFI/ubuntu
   ```

   ```
   BOOTX64.CSV  grub.cfg  grubx64.efi  mmx64.efi  shimx64.efi
   ```

   El firmware ejecuta `shimx64.efi`, que está firmado para **Secure Boot** y arranca `grubx64.efi`, que es **GRUB**. El `grub.cfg` de aquí solo le dice a GRUB dónde está su configuración de verdad: `/boot/grub/grub.cfg`.

4. **Lo que carga GRUB: el kernel y el initrd:**

   ```bash
   ls /boot
   ```

   ```
   config-7.0.0-43-generic  grub  initrd.img-7.0.0-43-generic  vmlinuz-7.0.0-43-generic  …
   ```

   `vmlinuz-…` es el **kernel** e `initrd.img-…`, el **initrd**; `grub` es la carpeta de configuración de GRUB. Hay dos versiones de cada uno: la que traía la ISO (*imagen ISO*: un archivo con la copia exacta de un disco) y la que instalaron las actualizaciones durante la instalación (los números pueden ser otros en tu máquina).

5. **El primer programa que arranca el kernel:**

   ```bash
   ps -p 1
   ```

   ```
       PID TTY          TIME CMD
         1 ?        00:00:03 systemd
   ```

   El proceso número 1 es **systemd**, que arranca todos los servicios.

**Resumen:**

| Fase | Pieza | Dónde se ve |
|---|---|---|
| Firmware | La entrada `Ubuntu`, que apunta a `shimx64.efi` | `sudo efibootmgr` |
| Firmware → GRUB | `shimx64.efi` y `grubx64.efi`, en la partición EFI (`sda1`, `/boot/efi`) | `lsblk` y `sudo ls /boot/efi/EFI/ubuntu` |
| GRUB → kernel | `vmlinuz` (el kernel) e `initrd.img`, en `/boot`, dentro de la raíz (`sda2`) | `ls /boot` |
| Kernel → servicios | `systemd`, el proceso 1 | `ps -p 1` |

Qué es cada pieza, dónde está y para qué sirve: [apuntes de la UD2, «Las piezas del arranque de Ubuntu con UEFI»](../apuntes.md#las-piezas-del-arranque-de-ubuntu-con-uefi).

**Comprueba que…** sabes señalar, en la salida de estas órdenes, la partición EFI, la raíz, la entrada de Ubuntu en el firmware, el programa de GRUB, el kernel y systemd, y a qué fase del arranque corresponde cada uno.

**Si falla…**

- *`sudo: … incorrect password` o `Authentication failure`*: es la contraseña de tu usuario, la de la instalación.
- *`lsblk` muestra `ubuntu--vg-ubuntu--lv` en lugar de `sda2`*: en la instalación quedó marcado LVM (*Logical Volume Manager*, el gestor de volúmenes lógicos). Todo funciona igual; la raíz está dentro de LVM, un sistema de volúmenes que permite cambiar los tamaños más adelante.

---

## Paso 2 · El menú de GRUB

**Qué se consigue.** Hacer aparecer el menú de GRUB, que Ubuntu oculta, y configurarlo para que se vea durante 10 segundos en cada arranque.

**Lo que hay que saber.**

- Con un solo sistema, Ubuntu se instala con el menú **oculto** y sin espera: arranca directamente. Un menú oculto se hace aparecer **interrumpiendo el arranque**: con UEFI, pulsando **Esc** una vez justo cuando termina el logo del firmware. Es lo que se hace en un equipo real para elegir otro kernel o entrar en el modo de recuperación.
- La configuración de GRUB se cambia en `/etc/default/grub` y se aplica con `sudo update-grub`, que genera `/boot/grub/grub.cfg`, lo que GRUB lee al arrancar. **`GRUB_TIMEOUT_STYLE`** dice si se ve el menú (`menu`) o no (`hidden`), y **`GRUB_TIMEOUT`**, cuántos segundos espera.
- Antes de cambiar un archivo de configuración del sistema, se hace una copia. `/etc` es de `root`: copiar en él necesita `sudo` ([apuntes de la UD3, apartado 1](../../UD3-linux-introduccion/apuntes.md#1-usuario-normal-y-administrador-sudo)).
- Teoría: [apuntes de la UD2, «GRUB, el gestor de arranque de Linux»](../apuntes.md#grub-el-gestor-de-arranque-de-linux).

**Qué hay que hacer.**

1. **Hacer aparecer el menú una vez.** Reinicia (`sudo reboot`) y haz clic dentro de la ventana de la máquina para que el teclado vaya a ella. Justo cuando desaparece el logo de VirtualBox, **pulsa Esc una vez**. Aparece el menú de GRUB, sin cuenta atrás: espera a que se elija una entrada. **Ubuntu** está marcado con `*`: arráncalo con **Intro** y entra.
2. **La configuración actual.** Muestra las dos líneas que controlan el menú:

   ```bash
   grep GRUB_TIMEOUT /etc/default/grub
   ```

   ```
   GRUB_TIMEOUT_STYLE=hidden
   GRUB_TIMEOUT=0
   ```

   Menú oculto (`hidden`) y sin espera (`0`): por eso en el punto 1 hubo que pulsar **Esc**.
3. **La copia de seguridad:**

   ```bash
   sudo cp /etc/default/grub /etc/default/grub.bak
   ```

   Para volver al original: `sudo cp /etc/default/grub.bak /etc/default/grub` y `sudo update-grub`.
4. **Cambiar la configuración.** Edita el archivo con **nano**, el editor de texto del terminal. Se maneja solo con el teclado: las **flechas** mueven el cursor, se escribe donde está el cursor y **Retroceso** o **Supr** borran; abajo salen sus atajos (`^` es **Ctrl**):

   ```bash
   sudo nano /etc/default/grub
   ```

   Cambia esas dos líneas por estas:

   ```
   GRUB_TIMEOUT_STYLE=menu
   GRUB_TIMEOUT=10
   ```

   Guarda (**Ctrl+O**, **Intro**) y sal (**Ctrl+X**).
5. **Aplicarla.** Genera de nuevo la configuración que lee GRUB al arrancar:

   ```bash
   sudo update-grub
   ```

   ```
   Sourcing file `/etc/default/grub'
   Sourcing file `/etc/default/grub.d/kdump-tools.cfg'
   Generating grub configuration file ...
   Found linux image: /boot/vmlinuz-7.0.0-43-generic
   Found initrd image: /boot/initrd.img-7.0.0-43-generic
   Found linux image: /boot/vmlinuz-7.0.0-30-generic
   Found initrd image: /boot/initrd.img-7.0.0-30-generic
   Warning: os-prober will not be executed to detect other bootable partitions.
   …
   Adding boot menu entry for UEFI Firmware Settings ...
   done
   ```

   `update-grub` lee `/etc/default/grub` (y los archivos de `/etc/default/grub.d/`), encuentra los dos kernels y escribe `/boot/grub/grub.cfg`. El aviso de `os-prober` dice que GRUB no busca otros sistemas en otras particiones (un Windows en el mismo disco, por ejemplo): aquí no hay otro, así que es normal.
6. Reinicia:

   ```bash
   sudo reboot
   ```

**Comprueba que…**

- en el punto 1, con **Esc**, salió el menú aunque estaba oculto;
- existe la copia: `ls /etc/default/grub.bak` la muestra; y `grep GRUB_TIMEOUT /etc/default/grub` muestra `menu` y `10`;
- al arrancar, sin pulsar nada, aparece el menú de GRUB, con una cuenta atrás y estas entradas:

![El menú de GRUB](img/16-menu-grub.png)

Si no tocas nada, al acabar la cuenta atrás arranca la primera, la marcada con `*`. Con las flechas se mueve la selección, y entonces la cuenta atrás se para.

**Si falla…**

- *En el punto 1 arranca directamente, sin menú*: la tecla llegó tarde o la ventana no tenía el teclado. Reinicia, haz clic dentro antes de que salga el logo y pulsa **Esc** en cuanto desaparezca.
- *Sale `grub>` en lugar del menú*: se pulsó **Esc** más de una vez. Escribe `normal` e **Intro**.
- *En el punto 1 sale el menú sin pulsar nada*: si dice **«Try or Install Ubuntu Server»**, es el GRUB de la ISO, que sigue en la unidad óptica: quítala con **Devices → Optical Drives → Remove Disk From Virtual Drive** (*Dispositivos → Unidades ópticas → Eliminar disco de la unidad virtual*) y reinicia. Si es el de **Ubuntu**, con 30 segundos de espera, el arranque anterior no terminó bien (por ejemplo, porque se cerró la ventana de la máquina): arranca **Ubuntu** y repite el punto 1.
- *Después de reiniciar no aparece el menú*: no ejecutaste `sudo update-grub`, o lo hiciste antes de guardar. Vuelve a abrir el archivo, comprueba las dos líneas y repite.
- *`update-grub` da un error de sintaxis*: hay algo mal escrito en el archivo (por ejemplo, un espacio alrededor del `=`). Corrígelo y repite.
- *La cuenta atrás es de 30 segundos, no de 10*: el arranque anterior no terminó bien (por ejemplo, porque apagaste la máquina a mano) y GRUB da más tiempo para elegir. En cuanto un arranque termine bien, vuelve a los 10.

---

## Paso 3 · Opciones avanzadas, parámetros y modo de recuperación

**Qué se consigue.** Ver los parámetros que GRUB pasa al kernel, los kernels instalados y usar el modo de recuperación para cambiar una contraseña, como si se hubiera olvidado.

**Lo que hay que saber.**

- Cada entrada de GRUB carga un kernel con unos **parámetros**; en *Advanced options* están todos los kernels instalados.
- El **modo de recuperación** arranca un sistema mínimo, como administrador, para reparar lo que impide el arranque normal.
- Teoría: [apuntes de la UD2, apartado 8 · El arranque y los gestores de arranque](../apuntes.md#8-el-arranque-y-los-gestores-de-arranque).

**Qué hay que hacer.**

1. **Lo que hace una entrada.** Reinicia (`sudo reboot`). En el menú de GRUB, pulsa una **flecha** (abajo y arriba) para parar la cuenta atrás y, con *Ubuntu* seleccionado, pulsa **e**. Se ve lo que hace esa entrada:

   ![Una entrada de GRUB por dentro](img/17-grub-editar-entrada.png)

   - `set root='hd0,gpt2'`: GRUB busca los archivos en el disco 0, partición 2 GPT (*GUID Partition Table*, tabla de particiones GUID [*Globally Unique Identifier*, identificador único global]; la raíz, `sda2`);
   - `linux /boot/vmlinuz-… root=UUID=… ro crashkernel=…`: el kernel y los parámetros que GRUB le pasa;
   - `initrd /boot/initrd.img-…`: su ayudante;
   - `recordfail`: GRUB anota el arranque, y Ubuntu lo da por bueno cuando termina. Por eso, tras un arranque que no terminó, el menú espera más.

   Aquí se podría cambiar algo **solo para este arranque**, sin guardarlo (abajo dice cómo: **Ctrl+X** arranca con los cambios). No cambies nada: pulsa **Esc** para volver al menú.
2. **Las opciones avanzadas.** Entra en **Advanced options for Ubuntu**:

   ![Opciones avanzadas](img/18-grub-opciones-avanzadas.png)

   Hay una entrada para cada kernel instalado y, debajo de cada una, la misma con `(recovery mode)`. El primero es el actual (aquí, `7.0.0-43`); el otro es el **anterior** (`7.0.0-30`): si una actualización instala un kernel que falla, se arranca desde aquí con el anterior.
3. **El modo de recuperación.** Elige **`Ubuntu, with Linux 7.0.0-43-generic (recovery mode)`**. Arranca un sistema mínimo y aparece el **Recovery Menu**:

   ![El modo de recuperación](img/19-recovery-menu.png)

   Arriba dice `filesystem state: read-only`: el disco está en **solo lectura** (el `ro` de los parámetros). Las opciones sirven para reparar: `fsck` (comprobar el disco), `clean` (liberar espacio), `dpkg` (reparar paquetes), `grub` (actualizar GRUB), `network` (activar la red), `system-summary` (un resumen del sistema)… Elige **`root`** (*Drop to root shell prompt*). Sale `Press Enter for system maintenance`: pulsa **Intro**. Quedas en un terminal como administrador (`root@ubuntu-arranque:~#`), sin contraseña: por eso este modo solo está al alcance de quien tiene el ordenador delante.
4. **Cambiar la contraseña.** Primero hay que poder escribir en el disco. Después se cambia la contraseña de tu usuario (sustituye `ana` por tu nombre de usuario). Son **dos órdenes**, cada una con su **Intro**:

   ```bash
   mount -o remount,rw /
   passwd ana
   ```

   `mount` no dice nada si va bien. `passwd` pide la contraseña nueva dos veces (no se ve al escribirla) y termina con `passwd: password updated successfully`.
5. Sal con `exit`: vuelve el *Recovery Menu*. Elige **`resume`** (*Resume normal boot*) para seguir con el arranque normal y entra con la **contraseña nueva**.

**Comprueba que…**

- has visto la línea `linux` con los parámetros del kernel y las entradas de los dos kernels;
- en el modo de recuperación cambiaste la contraseña, y después entras con la contraseña **nueva**.

**Si falla…**

- *En «Advanced options» solo hay un kernel*: el instalador no instaló actualizaciones del kernel. Todo lo demás funciona igual; el kernel anterior aparecerá cuando una actualización instale uno nuevo.
- *`mount: bad usage`*: has escrito las dos órdenes en la misma línea. Escribe `mount -o remount,rw /`, **Intro**, y después `passwd` con tu usuario.
- *`passwd: Authentication token manipulation error`*: el disco sigue en solo lectura. Falta `mount -o remount,rw /`.
- *`passwd: user 'ana' does not exist`*: escribe tu nombre de usuario, el de la instalación.
- *Al pulsar `root` pide una contraseña de mantenimiento*: pulsa **Intro**. Si no deja continuar, sal con **Ctrl+D**, elige `resume` y repite desde el menú de GRUB.

---

## Paso 4 · Romper el arranque y recuperarlo

**Qué se consigue.** Ver qué pasa cuando GRUB no encuentra su configuración y volver al estado anterior con una instantánea.

**Lo que hay que saber.**

- Lo que aparece en pantalla dice en qué fase falla el arranque: `grub>` es la fase 2, GRUB sin su configuración.
- Volver a una **instantánea** tira los cambios hechos desde que se tomó. Por eso, antes de romper, se toma una nueva, `Antes de romper`, que guarda lo de los pasos 2 y 3; `Actualizado` es la de la instalación.
- Teoría: [apuntes de la UD2, apartado 8, «qué se ve cuando falla cada fase»](../apuntes.md#8-el-arranque-y-los-gestores-de-arranque) y [«Instantáneas y estado actual»](../apuntes.md#instantáneas-y-estado-actual).

**Qué hay que hacer.**

1. **Toma otra instantánea**, como en el [paso 4 de Ubuntu Server en una máquina virtual](A23-ubuntu-server-en-una-maquina-virtual.md#paso-4--actualizar-instalar-programas-y-tomar-una-instantánea): apaga con `sudo poweroff` y, en la pestaña *Snapshots*, **Take**, con el nombre **`Antes de romper`** y, en *Description*, `Paso 4: menú de GRUB de 10 s (paso 2) y contraseña nueva (paso 3). Arranque sin romper`.
2. **Rompe el arranque a propósito.** Antes de iniciar, haz clic en **Current State** en la lista de instantáneas, para trabajar sobre el estado actual y no sobre `Antes de romper`. Inicia la máquina, entra y cambia el nombre del archivo de configuración de GRUB, para que no lo encuentre. Después, reinicia:

   ```bash
   sudo mv /boot/grub/grub.cfg /boot/grub/grub.cfg.roto
   sudo reboot
   ```

3. En lugar del menú aparece **`grub>`**: GRUB ha arrancado (la **fase 2** empieza), pero sin su configuración no sabe qué kernel cargar. Es la consola de GRUB. Escribe `ls` e **Intro**:

   ![La consola de GRUB](img/20-grub-consola.png)

   Lista lo que ve: `(hd0)`, el disco; `(hd0,gpt1)`, la partición EFI; `(hd0,gpt2)`, la raíz; `(cd0)`, el DVD; y `(memdisk)` y `(proc)`, discos internos del propio GRUB, en memoria.

   `grub>` dice que GRUB ha arrancado pero no tiene su configuración: el fallo está en la fase 2. Qué se ve cuando falla cada fase: «Compara», en el [apartado 8 de los apuntes de la UD2](../apuntes.md#8-el-arranque-y-los-gestores-de-arranque).

4. **Apaga la máquina:** **File → Close… → Power off the machine**.
5. **Restaura la instantánea.** En la ventana principal de VirtualBox, pestaña *Snapshots*: clic derecho en **`Antes de romper`** → **Restore…** (*Restaurar*). El cuadro ofrece guardar antes el estado actual (**Create a snapshot of the current machine state**): déjalo **desmarcado**, porque el estado actual es el roto, y pulsa **Restore**.

   ![Restaurar la instantánea](img/21-restaurar-instantanea.png)

6. **Inicia la máquina.** Restaurar no la enciende: la deja apagada, como estaba al tomar la instantánea. Haz clic en **Current State** y pulsa **Start**: con una instantánea seleccionada, *Start* sale en gris.

**Comprueba que…**

- después de romperlo sale `grub>` en lugar del menú;
- después de restaurar, arranca otra vez con el menú de GRUB del paso 2 y entras con la contraseña nueva del paso 3.

**Si falla…**

- *Después de romperlo arranca igual que siempre*: no has escrito bien la ruta en `mv`. Comprueba con `ls /boot/grub` que ya no existe `grub.cfg`.
- *Después de restaurar sigue saliendo `grub>`*: has restaurado otra instantánea o no la has restaurado. Apaga la máquina y restaura `Antes de romper`.
- *No tienes la instantánea `Antes de romper`, o al restaurarla también sale `grub>`*: la instantánea se tomó **después** del `mv`, o al restaurar se marcó la casilla *Create a snapshot of the current machine state*, que guarda el estado roto. Una instantánea es una foto del disco en el momento de tomarla, y todo lo que se hace con la máquina encendida va al estado actual (*Current State*): por eso el orden es apagar, **Take**, iniciar y, solo entonces, romper; y, al restaurar, esa casilla desmarcada. Restaura `Actualizado`, la instantánea de [A23 · Ubuntu Server en una máquina virtual](A23-ubuntu-server-en-una-maquina-virtual.md#paso-4--actualizar-instalar-programas-y-tomar-una-instantánea), y repite desde el paso 2: se pierden los cambios de los pasos 2 y 3.
- *Al iniciar sale `Failed to load unit 'vga'`*: la instantánea se tomó con la máquina encendida y VirtualBox no puede recuperar lo que había en memoria. En la ventana principal, pulsa **Discard** (*Descartar*), confirma y vuelve a iniciarla: el disco está bien.

---

## Paso 5 · Arrancar desde la ISO sin tocar lo instalado

**Qué se consigue.** Arrancar la máquina desde otro medio, la ISO, eligiéndolo en el menú de arranque del firmware, sin cambiar nada de lo instalado.

**Lo que hay que saber.**

- El **menú de arranque** del firmware arranca desde otro medio una sola vez, sin cambiar el orden de arranque.
- Es lo que en un ordenador real se hace para arrancar desde un USB (*Universal Serial Bus*): instalar otro sistema, usar uno de rescate o probar uno sin instalarlo.
- Teoría: [apuntes de la UD2, «El firmware: BIOS y UEFI»](../apuntes.md#el-firmware-bios-y-uefi) (BIOS: *Basic Input/Output System*, sistema básico de entrada y salida).

**Qué hay que hacer.**

**Este paso necesita la máquina con UEFI**, como se pidió al crearla ([A23 · Ubuntu Server en una máquina virtual, paso 1](A23-ubuntu-server-en-una-maquina-virtual.md#paso-1--crear-la-máquina-virtual)): la opción **UEFI Firmware Settings** de GRUB y el *Boot Manager* son del firmware UEFI. Compruébalo con la máquina apagada: en **Settings → System → Motherboard**, la casilla **Enable EFI** tiene que estar marcada.

1. Apaga la máquina (`sudo poweroff`) y vuelve a meter la ISO en el DVD virtual, como en el [paso 3 de Ubuntu Server en una máquina virtual](A23-ubuntu-server-en-una-maquina-virtual.md#paso-3--instalar-ubuntu-server).
2. Inicia la máquina y, en el menú de GRUB, elige **UEFI Firmware Settings**: se abre la configuración del firmware, la que se vio con la máquina vacía ([A23 · Ubuntu Server en una máquina virtual, paso 2](A23-ubuntu-server-en-una-maquina-virtual.md#paso-2--arrancar-sin-sistema)).
3. Entra en **Boot Manager**. Ahora hay cinco opciones, más que con la máquina vacía:

   ![El menú de arranque, con la ISO](img/22-boot-manager-con-iso.png)

   - **`Ubuntu`**: la entrada del sistema instalado. A la derecha, su ruta termina en `\EFI\ubuntu\shimx64.efi`, como en `efibootmgr` (paso 1);
   - `UEFI VBOX HARDDISK …`: el disco;
   - **`UEFI VBOX CD-ROM …`**: el **DVD**, con la ISO;
   - `UEFI PXEv4` y `UEFI PXEv6`: la red.
4. Elige el **DVD** (`UEFI VBOX CD-ROM …`). Arranca la ISO y aparece su GRUB, el de la instalación: **Try or Install Ubuntu Server**. Es otro GRUB, el que va dentro de la ISO, no el del disco. También tiene cuenta atrás: pulsa una **flecha** para pararla y no elijas nada.
5. Quita la ISO: **Devices → Optical Drives → Remove Disk From Virtual Drive** y **Force Unmount**. Después apaga: **File → Close… → Power off the machine**.
6. Inicia la máquina: arranca, como siempre, desde el disco, con el menú de GRUB del paso 2.

Lo mismo valdría con la ISO de cualquier otro sistema, por ejemplo la de Windows: el firmware la arranca desde el DVD, igual que un USB de instalación en un ordenador real.

**Comprueba que…**

- en el *Boot Manager* aparecen la entrada `Ubuntu`, el disco, el DVD y la red, y sabes por qué ahora hay más que con la máquina vacía;
- desde el DVD arranca el GRUB de la ISO (*Try or Install Ubuntu Server*);
- sin la ISO, la máquina arranca otra vez desde el disco, con el menú de GRUB del paso 2.

**Si falla…**

- *En el menú de GRUB no está «UEFI Firmware Settings»*: la máquina no tiene UEFI. Se creó sin marcar **Use EFI** y arranca con BIOS heredada, que no tiene *Boot Manager*. Compruébalo en **Settings → System → Motherboard**: **Enable EFI** está desmarcada. **No la marques ahora**: Ubuntu se instaló para BIOS y dejaría de arrancar. Hay que crear la máquina de nuevo con **Use EFI** marcado y reinstalar ([A23 · Ubuntu Server en una máquina virtual, pasos 1 y 3](A23-ubuntu-server-en-una-maquina-virtual.md#paso-1--crear-la-máquina-virtual)).
- *En el Boot Manager no aparece el DVD*: no está puesta la ISO. Apaga, ponla y repite.
- *Del GRUB de la ISO pasa al instalador*: se acabó la cuenta atrás. No pasa nada: quita la ISO y apaga la máquina, como en el punto 5; el instalador no toca el disco hasta que se confirma en *Confirm destructive action*.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Al pulsar **Esc** arranca directamente, sin menú | La tecla llegó tarde o la ventana no tenía el teclado. Haz clic dentro y pulsa **Esc** en cuanto desaparezca el logo (paso 2) |
| Sale `grub>` al pulsar **Esc** | Se pulsó **Esc** más de una vez. Escribe `normal` e **Intro** (paso 2) |
| No aparece el menú de GRUB después de cambiarlo | Falta `sudo update-grub` después de guardar `/etc/default/grub` (paso 2) |
| `update-grub` da un error de sintaxis | Hay algo mal escrito en `/etc/default/grub` (por ejemplo, un espacio alrededor del `=`). Corrígelo y repite (paso 2) |
| `passwd: Authentication token manipulation error` | El disco sigue en solo lectura: falta `mount -o remount,rw /` (paso 3) |
| Después de restaurar sigue saliendo `grub>` | Restaura la instantánea `Antes de romper`, con la máquina apagada (paso 4) |
| En el *Boot Manager* no aparece el DVD | No está puesta la ISO. Apaga, ponla y repite (paso 5) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| Se sabe nombrar las cinco fases del arranque, en orden, y qué hace cada una |  |
| Se sabe señalar el programa de GRUB, la entrada de Ubuntu en el firmware, el kernel y systemd con las órdenes del paso 1 |  |
| Pulsando **Esc** al desaparecer el logo de VirtualBox, aparece el menú de GRUB aunque esté oculto |  |
| Existe la copia `/etc/default/grub.bak` |  |
| GRUB muestra su menú durante 10 segundos, y se sabe por qué hace falta `sudo update-grub` después de editar `/etc/default/grub` |  |
| Se sabe para qué sirve tener dos kernels y se han visto los dos en las opciones avanzadas |  |
| Se ha cambiado una contraseña desde el modo de recuperación |  |
| Se ha roto el arranque, se ha visto `grub>` y se ha recuperado con una instantánea |  |
| Se ha arrancado la ISO desde el menú de arranque del firmware sin tocar lo instalado |  |
| Se sabe distinguir el GRUB de la ISO («Try or Install Ubuntu Server») del GRUB del sistema instalado («Ubuntu») |  |

---

## Hazlo tú

Dos tareas cortas, sin pasos, en la máquina `ubuntu-arranque`, para comprobar que se ha entendido la práctica. Cada una lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### 1 · Un menú de 5 segundos

Haz que el menú de GRUB espere 5 segundos en lugar de 10, compruébalo en un reinicio y déjalo después otra vez en 10.

**Pista.** Lo mismo que en el paso 2: qué línea se cambia, en qué archivo y qué orden hace que GRUB lo lea.

**Comprueba que…** `grep GRUB_TIMEOUT /etc/default/grub` muestra

```
GRUB_TIMEOUT_STYLE=menu
GRUB_TIMEOUT=5
```

y, al reiniciar, la cuenta atrás del menú empieza en 5. Al terminar, el mismo `grep` vuelve a mostrar `GRUB_TIMEOUT=10`.

<details>
<summary>Solución</summary>

```bash
sudo nano /etc/default/grub
```

Se cambia `GRUB_TIMEOUT=10` por `GRUB_TIMEOUT=5`, se guarda (**Ctrl+O**, **Intro**) y se sale (**Ctrl+X**). Después:

```bash
sudo update-grub
sudo reboot
```

Sin `sudo update-grub`, el menú seguiría esperando 10 segundos: GRUB no lee `/etc/default/grub`, sino el `/boot/grub/grub.cfg` que genera esa orden. Para volver a 10, lo mismo con `GRUB_TIMEOUT=10`.

</details>

### 2 · Arrancar con el kernel anterior

Arranca una vez la máquina con el kernel **anterior**, sin el modo de recuperación, y comprueba con qué kernel está funcionando. Después reinicia sin tocar nada y comprueba que vuelve al actual.

**Pista.** Los dos kernels están en el menú de GRUB del paso 3. Qué kernel está en marcha lo dice el mensaje de bienvenida al entrar.

**Comprueba que…** al entrar, el mensaje de bienvenida dice `GNU/Linux 7.0.0-30-generic` (el anterior; en tu máquina, el número que salga en segundo lugar en *Advanced options*), y después del reinicio dice otra vez el actual, `7.0.0-43-generic`.

<details>
<summary>Solución</summary>

1. `sudo reboot`. En el menú de GRUB, una flecha para parar la cuenta atrás.
2. **Advanced options for Ubuntu** → **`Ubuntu, with Linux 7.0.0-30-generic`** (la entrada sin `(recovery mode)`) e **Intro**.
3. Entra con tu usuario: la primera línea de la bienvenida es `Welcome to Ubuntu … (GNU/Linux 7.0.0-30-generic x86_64)`.
4. `sudo reboot` sin tocar nada en el menú: al acabar la cuenta atrás arranca la primera entrada, *Ubuntu*, que usa el kernel más nuevo, y la bienvenida dice `7.0.0-43-generic`.

Elegir una entrada en el menú cambia solo ese arranque: la configuración no cambia. Es lo que se hace cuando una actualización instala un kernel que falla.

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** Ordena las piezas del arranque de Ubuntu con UEFI: `grubx64.efi`, systemd, la entrada de arranque `Ubuntu`, el kernel y el initrd, `shimx64.efi`.

<details>
<summary>Solución</summary>

La entrada de arranque `Ubuntu` → `shimx64.efi` → `grubx64.efi` → el kernel y el initrd → systemd ([apuntes de la UD2, «Las piezas del arranque de Ubuntu con UEFI»](../apuntes.md#las-piezas-del-arranque-de-ubuntu-con-uefi)).

</details>

**2.** Se cambia `GRUB_TIMEOUT=10` por `GRUB_TIMEOUT=3` en `/etc/default/grub`, se guarda y se reinicia, pero el menú sigue esperando 10 segundos. ¿Qué falta?

<details>
<summary>Solución</summary>

Falta `sudo update-grub`: GRUB lee `/boot/grub/grub.cfg`, y ese archivo solo cambia al generarlo de nuevo.

</details>

**3.** Al encender sale `grub>`. ¿En qué fase del arranque está el fallo y qué archivo no encuentra GRUB?

<details>
<summary>Solución</summary>

En la fase 2, el gestor de arranque: GRUB arranca, pero no encuentra su configuración, `/boot/grub/grub.cfg` ([apuntes de la UD2, apartado 8](../apuntes.md#8-el-arranque-y-los-gestores-de-arranque)).

</details>
