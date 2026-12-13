# SI · A22 · Los sistemas operativos del equipo

## Introducción
En el equipo ya hay dos sistemas operativos funcionando: **Windows**, el anfitrión, y **Ubuntu en WSL** (*Windows Subsystem for Linux*, el subsistema de Windows para Linux), el de la [semana 1](A21-ubuntu-wsl-java-y-vscode.md). Esta práctica los mira por dentro y los compara: de dónde viene cada uno, qué hace un sistema operativo (sus cinco funciones, vistas una a una en los dos), de qué tipo es cada uno, qué kernel tiene, con qué licencia se usa, qué pide al equipo y cómo se actualiza. Todo se apunta en una ficha con una columna para cada sistema.

El flujo es siempre el mismo: se lee la idea en los apuntes, se busca dónde se ve en Windows y con qué orden se ve en Ubuntu, y se apunta en la ficha lo que sale **en tu equipo**. En esta práctica no se instala nada nuevo: se mira lo que hay y, en el último paso, se actualiza Ubuntu.

| Qué | Para qué |
|---|---|
| `winver`, el **Task Manager** (*Administrador de tareas*), el **Device Manager** (*Administrador de dispositivos*) y **Settings** (*Configuración*) de Windows | Windows |
| El terminal de **Ubuntu** (WSL) | Ubuntu en WSL |
| `sistemas-operativos.md` | La ficha, en `C:\dam\si\sistemas-operativos`. Se crea en el paso 0 |

La guía está probada con **Windows 11** en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 2, apartados 2.1 a 2.3: qué es un sistema operativo, sus funciones y sus tipos. El origen de Linux está en 2.5.2 (p. 105) y el de Windows en 2.5.3 (p. 122), en páginas impresas (en el lector hay que sumar 12). Las licencias están en el capítulo 1, 1.4.2 «Licencias de *software*» (p. 65). Las órdenes de cada sistema no están en el libro.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **cada paso lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento**.

---

## Paso 0 · Preparar la ficha

**Qué se consigue.** Un archivo `sistemas-operativos.md` con la ficha vacía: una columna por sistema y una tabla para las funciones.

**Lo que hay que saber.**

- Los dos son sistemas operativos completos, cada uno con su kernel: Windows funciona en el equipo real y Ubuntu, en una máquina virtual ligera que WSL crea dentro de Windows ([apuntes, apartado 1](../apuntes.md#1-qué-es-un-sistema-operativo)).

**Qué hay que hacer.** Crea la carpeta `C:\dam\si\sistemas-operativos`, ábrela en VS Code (*File > Open Folder…*) y crea dentro `sistemas-operativos.md` con este contenido:

```markdown
# Los sistemas operativos del equipo

| | Windows | Ubuntu en WSL |
|---|---|---|
| De dónde viene | | |
| Versión | | |
| Familia | | |
| Kernel y su versión | | |
| Tipo de kernel (estructura) | | |
| Tareas a la vez | | |
| Usuarios a la vez | | |
| Procesadores | | |
| Interfaz | | |
| Licencia | | |
| Requisitos | | |
| Campo de aplicación | | |
| Cómo se actualiza | | |
| Actualizaciones pendientes | | |

## Las funciones en mi equipo

| Función | Windows: dónde se ve y qué dato sale | Ubuntu: qué orden y qué dato sale |
|---|---|---|
| Procesos | | |
| Memoria | | |
| Entrada/salida | | |
| Archivos | | |
| Seguridad | | |
```

**Comprueba que…** `sistemas-operativos.md` está abierto en VS Code, con las dos tablas vacías.

---

## Paso 1 · De dónde viene cada sistema

**Qué se consigue.** La fila **De dónde viene** de la ficha: la rama de la historia de la que sale cada sistema, comprobada en el propio sistema.

**Lo que hay que saber.**

- Los sistemas operativos nacieron para no tener la máquina parada entre un trabajo y otro, y cada etapa añadió una idea: **por lotes** (años 50), **multitarea** y **multiusuario** con el tiempo compartido (años 60 y 70), **ordenadores personales** con interfaz gráfica (años 80), **redes** y software libre (años 90) y **móviles, virtualización y nube** (desde los 2000).
- Los sistemas de hoy vienen de dos ramas: la de **UNIX** (1969), de la que salen Linux (1991), macOS, Android e iOS, y la de **Windows NT** (1993), de la que salen todos los Windows actuales.
- Ubuntu es **GNU/Linux**: las herramientas del proyecto GNU con el kernel Linux.
- Teoría: [apuntes, «De dónde vienen: la evolución histórica»](../apuntes.md#de-dónde-vienen-la-evolución-histórica).

**Qué hay que hacer.**

1. **Windows.** Abre **PowerShell** (en Inicio, escribe `PowerShell`) y escribe:

   ```powershell
   [Environment]::OSVersion.VersionString
   ```

   ```
   Microsoft Windows NT 10.0.26300.0
   ```

   Aunque sea Windows 11, el sistema se presenta como **Windows NT**, versión 10.0 del kernel: es la rama de Windows NT.
2. **Ubuntu en WSL.** En el terminal de Ubuntu:

   ```bash
   uname -o
   ```

   ```
   GNU/Linux
   ```

   `uname -o` dice el nombre del sistema: GNU (las herramientas) más Linux (el kernel), de la rama de UNIX.
3. Rellena la fila **De dónde viene**: la rama y el año en que empezó, y la etapa de la historia a la que pertenece cada sistema.

**Comprueba que…**

- la fila dice que Windows viene de Windows NT y Ubuntu de UNIX, a través de Linux y GNU;
- sabes explicar qué idea añadió cada etapa de la tabla de los apuntes y cuáles de ellas tienen los dos sistemas de tu equipo.

---

## Paso 2 · Los procesos

**Qué se consigue.** La fila **Procesos** de la tabla de funciones: los procesos vistos en los dos sistemas, y un proceso creado y terminado a mano.

**Lo que hay que saber.**

- Un **proceso** es un programa en ejecución, con su número, el **PID** (*Process Identifier*, identificador de proceso), y su usuario.
- El **planificador** da a cada proceso turnos muy cortos del procesador: es la **multitarea**. Cada proceso está **en ejecución**, **listo** o **bloqueado** (esperando algo); casi todos están esperando.
- Teoría: [apuntes, «Las funciones, una a una»: Procesos](../apuntes.md#las-funciones-una-a-una).

**Qué hay que hacer.**

1. **Windows.** Abre el **Task Manager** (*Administrador de tareas*, `Ctrl + Mayús + Esc`):
   - en la pestaña **Performance** (*Rendimiento*) → **CPU**, mira **Processes** (*Procesos*): cuántos hay en marcha, y el uso del procesador, que casi siempre es bajo;
   - en la pestaña **Details** (*Detalles*), cada proceso con su **PID**, su **Status** (*Estado*) y su **User name** (*Nombre de usuario*): unos son tuyos y otros, de `SYSTEM` y de otros usuarios del sistema.
2. **Ubuntu.** En el terminal:

   ```bash
   ps -e --no-headers | wc -l
   top
   ```

   `ps -e` lista todos los procesos, uno por línea, y `wc -l` cuenta las líneas. `top` muestra la lista **en directo**, ordenada por uso del procesador:

   ```
   Tasks:  34 total,   1 running,  33 sleeping,   0 stopped,   0 zombie
   %Cpu(s):  0.0 us,  1.2 sy,  0.0 ni, 98.8 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st
   …
       PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND
         1 root      20   0   24544  14696  11112 S   0.0   0.2   0:01.33 systemd
   ```

   La línea `Tasks` dice cuántos procesos hay, cuántos están en ejecución (`running`) y cuántos esperando (`sleeping`); `%Cpu(s)` dice que el procesador está casi todo el tiempo sin trabajo (`id`, *idle*). En la lista, la columna `S` es el estado: `R`, en ejecución; `S`, esperando. Sal de `top` con la tecla **q**.
3. **Un proceso a mano.** Arranca un proceso que espera 300 segundos, en segundo plano (`&`), y míralo:

   ```bash
   sleep 300 &
   ps -o pid,user,stat,cmd
   ```

   ```
   [1] 438
       PID USER     STAT CMD
       407 ana      Ss   -bash
       438 ana      S    sleep 300
       439 ana      R+   ps -o pid,user,stat,cmd
   ```

   `sleep` está en estado `S`: esperando, sin gastar procesador. `ps` está en `R`: es el que se está ejecutando. Termínalo con `kill` y el PID que te haya salido a ti:

   ```bash
   kill 438
   ps -o pid,user,stat,cmd
   ```

   Ya no aparece `sleep 300`, y el terminal avisa con `Terminated`.
4. Rellena la fila **Procesos**: dónde se ven en cada sistema y cuántos había en el tuyo.

**Comprueba que…**

- la fila **Procesos** tiene el número de procesos de los dos sistemas;
- has visto `sleep 300` con su PID en `ps` y ha desaparecido después de `kill`;
- sabes explicar por qué un equipo con cientos de procesos tiene el procesador casi parado.

**Si falla…**

- *`kill` dice `No such process`*: el número no es el PID de tu `sleep`. Usa el que salió en tu `ps`, en la línea de `sleep 300`.

---

## Paso 3 · La memoria

**Qué se consigue.** La fila **Memoria** de la tabla de funciones: la memoria usada, la disponible y la memoria virtual de los dos sistemas.

**Lo que hay que saber.**

- El sistema operativo da a cada proceso su parte de la memoria RAM y la protege de los demás.
- La **memoria virtual** usa una zona del disco cuando la RAM no alcanza: el **swap** en Linux y el **archivo de paginación** en Windows.
- La memoria que no usan los procesos se aprovecha como **caché**: lo que importa es la memoria **disponible**.
- Teoría: [apuntes, «Las funciones, una a una»: Memoria](../apuntes.md#las-funciones-una-a-una).

**Qué hay que hacer.**

1. **Windows.** En el **Task Manager**, **Performance** (*Rendimiento*) → **Memory** (*Memoria*): apunta el total, lo que está **In use** (*En uso*), lo **Available** (*Disponible*) y lo **Cached** (*En caché*).
2. **Ubuntu.** En el terminal:

   ```bash
   free -h
   ```

   ```
                  total        used        free      shared  buff/cache   available
   Mem:           7.4Gi       552Mi       6.5Gi       3.5Mi       480Mi       6.8Gi
   Swap:          2.0Gi          0B       2.0Gi
   ```

   `-h` (*human*) pone las cifras en Gi y Mi. `used` es la memoria de los procesos; `buff/cache`, la caché de archivos; `available`, lo que podría usar un programa nuevo. La línea `Swap` es la memoria virtual: `0B` usados quiere decir que la RAM sobra.
3. Abre `top` otra vez y pulsa **M** (mayúscula): la lista se ordena por memoria (`%MEM`). Mira qué proceso usa más y sal con **q**.
4. Rellena la fila **Memoria**: en uso, disponible y memoria virtual de cada sistema.

**Comprueba que…**

- la fila **Memoria** tiene los datos de los dos sistemas;
- sabes explicar por qué Ubuntu en WSL tiene menos memoria total que Windows (WSL le da una parte de la del equipo) y por qué se mira `available` y no `free`.

---

## Paso 4 · La entrada/salida y los archivos

**Qué se consigue.** Las filas **Entrada/salida** y **Archivos** de la tabla de funciones: los dispositivos con sus drivers y los sistemas de archivos de los dos sistemas.

**Lo que hay que saber.**

- Cada dispositivo se maneja con su **driver**, y el sistema ofrece a los programas una forma igual para todos de usarlos. Los dispositivos avisan al procesador con **interrupciones**.
- En Linux, cada dispositivo aparece como un archivo en `/dev`.
- Los datos de cada partición se organizan en archivos y carpetas con un **sistema de archivos**: NTFS en Windows, ext4 en Linux.
- Teoría: [apuntes, «Las funciones, una a una»: Entrada/salida y Archivos](../apuntes.md#las-funciones-una-a-una) y [apartado 7 · Sistemas de archivos](../apuntes.md#sistemas-de-archivos-fat32-ext4-y-ntfs).

**Qué hay que hacer.**

1. **Windows, entrada/salida.** Clic derecho en Inicio → **Device Manager** (*Administrador de dispositivos*). Despliega **Disk drives** (*Unidades de disco*) y **Network adapters** (*Adaptadores de red*). Doble clic en tu disco → pestaña **Driver** (*Controlador*): el proveedor y la versión del driver. Sal con **Cancel** (*Cancelar*), sin cambiar nada.
2. **Windows, archivos.** En el **File Explorer** (*Explorador de archivos*), **This PC** (*Este equipo*): clic derecho en `C:` → **Properties** (*Propiedades*): el **File system** (*Sistema de archivos*), NTFS, y el espacio usado y libre.
3. **Ubuntu.** En el terminal:

   ```bash
   lsblk
   ls -l /dev/sd*
   df -hT /
   ```

   ```
   NAME MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
   sda    8:0    0 388.4M  1 disk
   sdb    8:16   0   186M  1 disk
   sdc    8:32   0     2G  0 disk [SWAP]
   sdd    8:48   0     1T  0 disk /mnt/wslg/distro
                                  /
   brw-rw---- 1 root disk 8,  0 Dec 13 11:08 /dev/sda
   …
   Filesystem     Type  Size  Used Avail Use% Mounted on
   /dev/sdd       ext4 1007G  3.2G  953G   1% /
   ```

   | Orden | Qué muestra | Qué función |
   |---|---|---|
   | `lsblk` | Los discos que ve Ubuntu. En WSL son discos virtuales: uno es el swap y otro, el de `/` | Entrada/salida |
   | `ls -l /dev/sd*` | Cada disco es un **archivo** de `/dev`; la `b` del principio dice que es un dispositivo de bloques (un disco) | Entrada/salida |
   | `df -hT /` | El sistema de archivos de `/`: su tipo (`ext4`), su tamaño y lo que queda libre | Archivos |

4. Rellena las filas **Entrada/salida** y **Archivos**.

**Comprueba que…**

- la fila **Entrada/salida** tiene el driver del disco en Windows y los discos de `lsblk` en Ubuntu;
- la fila **Archivos** dice que Windows usa NTFS en `C:` y Ubuntu, ext4 en `/`;
- sabes explicar qué hace el sistema operativo cuando un programa escribe en el disco, sin saber de qué tipo es.

**Si falla…**

- *`lsblk` muestra otros tamaños o más discos*: dependen de la versión de WSL y del equipo. Lo que importa es encontrar el disco de `/` y el del swap.

---

## Paso 5 · La seguridad

**Qué se consigue.** La fila **Seguridad** de la tabla de funciones: el usuario, sus permisos y lo que pasa cuando falta permiso, en los dos sistemas.

**Lo que hay que saber.**

- El sistema **autentica** a cada persona (usuario y contraseña) y comprueba los **permisos** de cada archivo antes de dejar usarlo.
- El día a día se hace con un usuario normal; lo que cambia el sistema pide permiso de administrador: `sudo` en Linux y el **Control de cuentas de usuario** (UAC, *User Account Control*) en Windows.
- Teoría: [apuntes, «Las funciones, una a una»: Seguridad](../apuntes.md#las-funciones-una-a-una).

**Qué hay que hacer.**

1. **Ubuntu.** En el terminal:

   ```bash
   id
   ls -l /etc/shadow
   cat /etc/shadow
   sudo wc -l /etc/shadow
   ```

   ```
   uid=1000(ana) gid=1000(ana) groups=1000(ana),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
   -rw-r----- 1 root shadow 776 Nov  5 11:14 /etc/shadow
   cat: /etc/shadow: Permission denied
   33 /etc/shadow
   ```

   | Orden | Qué muestra |
   |---|---|
   | `id` | Tu usuario y sus grupos. Estar en `sudo` es lo que te deja administrar |
   | `ls -l /etc/shadow` | El archivo de las contraseñas (cifradas): su propietario es `root`, y los permisos `rw-r-----` dicen que los demás usuarios no pueden ni leerlo |
   | `cat /etc/shadow` | El kernel lo impide: `Permission denied` |
   | `sudo wc -l /etc/shadow` | Con `sudo`, y tu contraseña, sí se puede: cuenta sus líneas, una por usuario del sistema |

2. **Windows, los permisos.** En el **File Explorer**, clic derecho en la carpeta `C:\Windows` → **Properties** (*Propiedades*) → pestaña **Security** (*Seguridad*): la lista de usuarios y grupos, y qué puede hacer cada uno. Haz clic en **Users** (*Usuarios*): pueden leer, pero no modificar. Sal con **Cancel**.
3. **Windows, el administrador.** Clic derecho en Inicio → **Terminal (Admin)** (*Terminal (Administrador)*): sale la ventana del **Control de cuentas de usuario**, que pide confirmación antes de dar permisos de administrador. Pulsa **No**: solo se trataba de verla.
4. Rellena la fila **Seguridad**.

**Comprueba que…**

- `cat /etc/shadow` respondió `Permission denied` y con `sudo` sí se pudo leer;
- has visto la pestaña **Security** de `C:\Windows` y la ventana del Control de cuentas de usuario;
- sabes explicar quién impide leer `/etc/shadow`: el programa `cat` o el kernel.

**Si falla…**

- *`sudo` dice `Sorry, try again.`*: es la contraseña del usuario de Ubuntu, la que se puso al instalar WSL, no la de Windows.

---

## Paso 6 · La versión, la familia y el kernel

**Qué se consigue.** Las filas **Versión**, **Familia**, **Kernel y su versión** y **Tipo de kernel** de la ficha.

**Lo que hay que saber.**

- El kernel puede ser **monolítico** (Linux: casi todo dentro del kernel; es **modular**, porque carga drivers como **módulos** cuando hacen falta), **microkernel** (lo mínimo dentro) o **híbrido** (Windows y macOS). Es la clasificación por **estructura**.
- Hay tres grandes familias: **Windows**, **Linux** y las de **Apple**. Linux es solo el kernel: lo que se instala es una **distribución**, como Ubuntu, con su versión **LTS** (*Long Term Support*, con soporte a largo plazo).
- Teoría: [apuntes, apartado 3 · Arquitectura y familias](../apuntes.md#3-arquitectura-y-familias).

**Qué hay que hacer.**

1. **Windows.** Pulsa `Windows + R`, escribe `winver` e **Intro**: sale la versión (por ejemplo, *Version 25H2*) y el número de compilación (*OS Build*); la edición (Home, Pro…) está en el párrafo de debajo. Windows 11 es siempre de 64 bits.
2. **Ubuntu en WSL.** En el terminal de Ubuntu:

   ```bash
   grep PRETTY_NAME /etc/os-release
   uname -a
   lsmod | wc -l
   ```

   ```
   PRETTY_NAME="Ubuntu 24.04.3 LTS"
   Linux portatil 6.6.87.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun  5 18:30:46 UTC 2025 x86_64 GNU/Linux
   18
   ```

   `/etc/os-release` dice la **distribución** y su versión. `uname -a` dice el **kernel**: `Linux`, el nombre del equipo, la versión del kernel (`6.6.87.2-microsoft-standard-WSL2`: un kernel Linux que Microsoft prepara para WSL), la arquitectura (`x86_64`) y `GNU/Linux`. `lsmod` lista los **módulos** cargados, uno por línea más la cabecera: son pocos porque el kernel de WSL lleva casi todos sus drivers dentro; en un Ubuntu instalado en una máquina, como el de [A23 · Ubuntu Server en una máquina virtual](A23-ubuntu-server-en-una-maquina-virtual.md), salen varias decenas.
3. Rellena las cuatro filas de la ficha. En **Tipo de kernel**: Windows, híbrido; Ubuntu, monolítico y modular.

**Comprueba que…**

- la ficha tiene la versión y el kernel de los dos sistemas;
- sabes explicar qué indica que `lsmod` muestre módulos, y por qué Ubuntu en WSL es de la familia Linux aunque funcione dentro de Windows.

**Si falla…**

- *`lsmod` muestra otro número*: depende del equipo y de la versión del kernel de WSL. Lo que importa es que hay módulos.

---

## Paso 7 · El tipo de cada sistema

**Qué se consigue.** Las filas **Tareas a la vez**, **Usuarios a la vez**, **Procesadores** e **Interfaz** de la ficha, comprobadas en cada sistema.

**Lo que hay que saber.**

- **Monotarea** o **multitarea**: uno o varios programas a la vez. **Monousuario** o **multiusuario**: una o varias personas a la vez, cada una con su sesión. Todo sistema multiusuario es multitarea.
- **Monoprocesador** o **multiprocesador**: si aprovecha uno o varios procesadores (o núcleos), que trabajan de verdad a la vez. El multiprocesador **simétrico** (SMP, *Symmetric Multiprocessing*) usa todos los núcleos por igual.
- La **interfaz** puede ser **textual** (terminal) o **gráfica** (ventanas).
- Un mismo sistema se clasifica con todos los criterios a la vez.
- Teoría: [apuntes, apartado 2 · Tipos de sistemas operativos](../apuntes.md#2-tipos-de-sistemas-operativos).

**Qué hay que hacer.**

1. **Multitarea.** El número de procesos del paso 2 ya lo dice para los dos sistemas.
2. **Multiusuario.**
   - En Ubuntu, cuenta los procesos de cada usuario:

     ```bash
     ps -eo user= | sort | uniq -c
     ```

     ```
           2 _chrony
           1 messagebus
           9 ana
          23 root
           1 syslog
           1 systemd-resolve
     ```

     `ps -eo user=` escribe el usuario de cada proceso; `sort` los ordena y `uniq -c` cuenta cuántos hay de cada uno. Hay procesos de **varios usuarios a la vez**: tú, `root` y usuarios del sistema para cada servicio.
   - Abre una segunda pestaña de Ubuntu en el Terminal (la flecha junto a la pestaña → **Ubuntu**) y escribe `who`: sale una línea por cada sesión abierta. Cierra esa pestaña con `exit`.
   - En Windows, el **Task Manager**, pestaña **Users** (*Usuarios*): las personas con sesión abierta en el equipo y lo que consume cada una.
3. **Procesadores.**
   - En Windows, **Task Manager** → **Performance** (*Rendimiento*) → **CPU**: **Sockets** (los chips), **Cores** (*Núcleos*) y **Logical processors** (*Procesadores lógicos*).
   - En Ubuntu:

     ```bash
     nproc
     lscpu | grep -E "^CPU\(s\)|Thread|Core|Socket"
     ```

     ```
     8
     CPU(s):                               8
     Thread(s) per core:                   2
     Core(s) per socket:                   4
     Socket(s):                            1
     ```

     Un chip (`Socket`) con 4 núcleos y 2 hilos por núcleo: 8 procesadores lógicos, los mismos que dice el Administrador de tareas.
   - Abre `top` y pulsa **1**: la línea `%Cpu(s)` se convierte en una por procesador (`%Cpu0`, `%Cpu1`…). El sistema los usa todos: es **multiprocesador simétrico**. Sal con **q**.
4. **La interfaz.** Ubuntu en WSL se usa con el terminal; Windows, con ventanas.
5. Rellena las cuatro filas para los dos sistemas.

**Comprueba que…**

- `ps -eo user=` mostró procesos de varios usuarios y `who` mostró las sesiones abiertas;
- la fila **Procesadores** tiene los núcleos y procesadores lógicos de tu equipo, y coinciden en Windows y en Ubuntu;
- la ficha clasifica los dos sistemas por tareas, usuarios, procesadores e interfaz, y sabes explicar por qué Windows 11 admite varias cuentas pero está pensado para que lo use una persona cada vez.

**Si falla…**

- *`who` no muestra ninguna línea*: hay versiones de WSL que no registran las sesiones. El recuento de `ps -eo user=` basta para ver procesos de varios usuarios a la vez.

---

## Paso 8 · Comparar: licencia, requisitos y uso

**Qué se consigue.** Las filas **Licencia**, **Requisitos** y **Campo de aplicación** de la ficha: los dos sistemas comparados como se compara al elegir uno.

**Lo que hay que saber.**

- Al instalar un programa se acepta una **licencia**, que dice qué se puede hacer con él. **Software libre:** las cuatro libertades (usar, estudiar, modificar y redistribuir); la **GPL** (*GNU General Public License*, licencia pública general de GNU), la de Linux, obliga a que las copias y versiones modificadas sigan siendo libres (*copyleft*). **Propietario:** el código no está disponible y la licencia limita el uso. **Gratis no es lo mismo que libre.**
- Los **requisitos** se leen en la documentación del fabricante y son lo primero que se mira al planificar una instalación.
- Teoría: [apuntes, apartado 4 · Licencias de software](../apuntes.md#4-licencias-de-software) y [«Comparar sistemas: requisitos, uso y licencia»](../apuntes.md#comparar-sistemas-requisitos-uso-y-licencia).

**Qué hay que hacer.**

1. **La licencia de Windows.** En la ventana de `winver` del paso 6, la última frase dice que el producto tiene licencia según los **Microsoft Software License Terms** (*términos de licencia del software de Microsoft*), y a nombre de quién. En **Settings → System → Activation** (*Configuración → Sistema → Activación*), mira si Windows está activado.
2. **La licencia de Ubuntu.** Cada paquete instalado deja su licencia en `/usr/share/doc`. En el terminal de Ubuntu:

   ```bash
   grep -m1 "^License" /usr/share/doc/bash/copyright
   grep -m1 "^License" /usr/share/doc/coreutils/copyright
   ```

   ```
   License: GPL-3+
   License: GPL-3+
   ```

   `bash`, el terminal, y `coreutils`, las órdenes básicas (`ls`, `cp`…), son **GPL** versión 3 (con `+`, «o posterior»).
3. **Los requisitos.** Los de Windows 11 están en la tabla de los apuntes. Los de Ubuntu Desktop, en su página oficial de descarga, [ubuntu.com/download/desktop](https://ubuntu.com/download/desktop): búscalos (procesador, memoria y disco). Compara los dos con tu equipo: los núcleos y la memoria del paso 7 y del paso 3.
4. Rellena las filas **Licencia** (el tipo, libre o propietario, y la licencia concreta), **Requisitos** (los del fabricante, y si tu equipo los cumple) y **Campo de aplicación** (para qué se usa cada sistema, según la tabla de los apuntes).

**Comprueba que…**

- la fila **Licencia** dice que Windows es propietario y Ubuntu libre, con la GPL;
- la fila **Requisitos** tiene los de los dos sistemas, con la fuente de los de Ubuntu, y dice si tu equipo los cumple;
- sabes explicar por qué un sistema libre se puede vender, por qué uno gratis puede no ser libre y qué sistema elegirías para un servidor web y por qué.

---

## Paso 9 · Las actualizaciones

**Qué se consigue.** Las filas **Cómo se actualiza** y **Actualizaciones pendientes** de la ficha, y Ubuntu actualizado.

**Lo que hay que saber.**

- Se actualiza sobre todo por **seguridad**: cada fallo descubierto se corrige con un **parche**.
- **Windows Update** instala cada mes una **actualización acumulativa**, que incluye todas las anteriores.
- En Ubuntu, `sudo apt update` descarga la lista de paquetes y `sudo apt upgrade` actualiza los instalados: `update` va siempre antes.
- Teoría: [apuntes, apartado 9 · Actualizaciones y aplicaciones](../apuntes.md#9-actualizaciones-y-aplicaciones).

**Qué hay que hacer.**

1. **Windows.** Abre **Settings → Windows Update → Update history** (*Configuración → Windows Update → Historial de actualizaciones*) y mira las últimas: cada actualización tiene un código `KB…`, y las de seguridad (*Security Update*, *Actualización de seguridad*) son parches de seguridad.
2. **Ubuntu en WSL.** En el terminal de Ubuntu:

   ```bash
   sudo apt update
   apt list --upgradable
   ```

   `apt update` termina con una línea como `42 packages can be upgraded`, y `apt list --upgradable` los lista, uno por línea, con la versión nueva y la instalada:

   ```
   Listing...
   base-files/noble-updates 13ubuntu10.3 amd64 [upgradable from: 13ubuntu10.2]
   distro-info/noble-updates 1.7build1.1 amd64 [upgradable from: 1.7build1]
   …
   ```

   Apunta cuántos paquetes hay pendientes y actualiza:

   ```bash
   sudo apt upgrade
   apt list --upgradable
   ```

   Ahora `apt list --upgradable` solo escribe `Listing...`: no queda nada pendiente.
3. Rellena las dos filas para los dos sistemas.

**Comprueba que…**

- la ficha dice cómo se actualiza cada sistema y cuántas actualizaciones tenía pendientes;
- en Ubuntu, `apt list --upgradable` ya no muestra paquetes;
- sabes explicar qué pasaría si se ejecuta `sudo apt upgrade` sin `sudo apt update` antes.

**Si falla…**

- *`sudo apt update` da errores de conexión*: Ubuntu en WSL sale a Internet a través de Windows. Comprueba que Windows tiene conexión y repite.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `kill` dice `No such process` | Usa el PID que salió en tu `ps`, en la línea de `sleep 300` (paso 2) |
| `lsblk` muestra otros tamaños o más discos | Dependen de la versión de WSL. Busca el disco de `/` y el del swap (paso 4) |
| `sudo` dice `Sorry, try again.` | Es la contraseña del usuario de Ubuntu, no la de Windows (pasos 5 y 9) |
| `who` no muestra ninguna línea | El recuento de `ps -eo user=` basta para ver procesos de varios usuarios (paso 7) |
| `sudo apt update` da errores de conexión | Comprueba que Windows tiene conexión a Internet y repite (paso 9) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| Se sabe de qué rama de la historia viene cada sistema y qué idea añadió cada etapa |  |
| Se saben ver los procesos de los dos sistemas, y se ha creado y terminado un proceso con `sleep` y `kill` |  |
| Se sabe qué memoria usa cada sistema, cuál está disponible y qué es la memoria virtual |  |
| Se saben ver los dispositivos con su driver y el sistema de archivos de cada sistema |  |
| Se sabe cómo protege cada sistema sus archivos y qué hace falta para administrarlo |  |
| Se sabe ver la versión y el kernel de los dos sistemas, qué tipo de kernel tiene cada uno y qué es un módulo |  |
| Se clasifica cada sistema por tareas, usuarios, procesadores e interfaz, comprobado en cada uno |  |
| Se comparan los dos sistemas por licencia, requisitos y campo de aplicación |  |
| Se sabe cómo se actualiza cada sistema, y Ubuntu está actualizado |  |

---

## Hazlo tú

Una tarea corta, sin pasos, para comprobar que se ha entendido la práctica. Lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### Un tercer sistema: el del móvil

Añade a la ficha una columna **Móvil** con el sistema operativo de tu móvil: de dónde viene, versión, familia, kernel, tipo, procesadores, interfaz, licencia y cómo se actualiza.

**Pista.** La versión está en los ajustes del móvil (en Android, **Ajustes → Información del teléfono → Versión de Android**; en un iPhone, **Ajustes → General → Información**). Las familias, qué kernel usa Android y de qué rama viene cada sistema están en el apartado 3 de los apuntes.

**Comprueba que…** la columna tiene todas las filas, y la familia, la rama y la licencia son coherentes con lo que dicen los apuntes.

<details>
<summary>Solución</summary>

Con un Android:

| | Android |
|---|---|
| De dónde viene | De la rama de UNIX, a través del kernel Linux (2008) |
| Familia | Usa el kernel Linux, aunque no es una distribución como las demás |
| Tipo de kernel | Monolítico y modular, el de Linux |
| Tareas a la vez | Multitarea |
| Usuarios a la vez | Lo usa una persona cada vez |
| Procesadores | Multiprocesador: los móviles tienen varios núcleos |
| Interfaz | Gráfica, táctil |
| Licencia | Su kernel, Linux, es libre, con la GPL |
| Cómo se actualiza | Desde los ajustes del móvil |

Con un iPhone, iOS (2007) es de la familia de Apple, de la rama de UNIX, y propietario, como macOS; también es multitarea, multiprocesador, de interfaz gráfica y táctil, y se actualiza desde los ajustes.

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** Clasifica con todos los criterios del apartado 2 de los apuntes el sistema de un cajero automático, que atiende a una persona cada vez, responde a lo que pulsa y muestra pantallas con botones.

<details>
<summary>Solución</summary>

Multitarea (como todos los actuales), monousuario, interactivo, de interfaz gráfica y en red (se comunica con el banco). Por procesadores, depende del equipo: si tiene varios núcleos, multiprocesador.

</details>

**2.** `uname -a` dice `Linux servidor 6.8.0-49-generic … x86_64 GNU/Linux`. ¿Qué es `6.8.0-49-generic`? ¿Y `x86_64`? ¿Qué orden dice qué distribución es?

<details>
<summary>Solución</summary>

`6.8.0-49-generic` es la versión del kernel Linux; `x86_64`, la arquitectura del procesador (CISC [*Complex Instruction Set Computer*, juego de instrucciones complejo], Intel o AMD). La distribución la dice `/etc/os-release`: `grep PRETTY_NAME /etc/os-release`.

</details>

**3.** En `top`, un proceso aparece con `S` en la columna de estado y `0.0` en `%CPU`. ¿Qué está haciendo? ¿Gasta memoria?

<details>
<summary>Solución</summary>

Está **esperando** (bloqueado): un dato, una tecla, que pase un tiempo… Mientras espera no usa el procesador, pero sí sigue ocupando su memoria (la columna `RES` o `%MEM`), porque sigue en marcha ([apuntes, «Las funciones, una a una»](../apuntes.md#las-funciones-una-a-una)).

</details>

**4.** `free -h` dice `used 7.1Gi`, `available 300Mi` y, en `Swap`, `used 1.8Gi`. ¿Qué está pasando y qué se nota?

<details>
<summary>Solución</summary>

La RAM está casi llena y el sistema está usando mucho la **memoria virtual**: lleva al disco las partes de memoria que menos se usan. Como el disco es mucho más lento que la RAM, el equipo va lento. Se cierran programas o se añade memoria.

</details>

**5.** Para cada programa, di si es libre, freeware o propietario de pago: Ubuntu, Google Chrome, Windows 11, VirtualBox, Microsoft Office.

<details>
<summary>Solución</summary>

Libres: Ubuntu y VirtualBox. Freeware: Google Chrome. Propietarios de pago: Windows 11 y Microsoft Office.

</details>

**6.** Ordena en el tiempo y di qué idea aportó cada uno: Windows NT, MS-DOS, UNIX, Linux, el procesamiento por lotes.

<details>
<summary>Solución</summary>

Por lotes (años 50: trabajos en serie, sin la persona), UNIX (1969: multitarea y multiusuario, escrito en C), MS-DOS (1981: ordenador personal, monotarea y textual), Linux (1991: un kernel libre) y Windows NT (1993: la base de los Windows actuales) ([apuntes, «De dónde vienen»](../apuntes.md#de-dónde-vienen-la-evolución-histórica)).

</details>
