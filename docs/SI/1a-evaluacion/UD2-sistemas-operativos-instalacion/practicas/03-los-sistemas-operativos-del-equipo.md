# SI · Práctica guiada · Los sistemas operativos del equipo

## Introducción
En el equipo ya hay tres sistemas operativos funcionando: **Windows**, el anfitrión; **Ubuntu en WSL** (*Windows Subsystem for Linux*, el subsistema de Windows para Linux), el de la [semana 1](01-ubuntu-wsl-java-y-vscode.md); y **Ubuntu Server** en la máquina virtual `ubuntu-arranque`, la de [Ubuntu Server en una máquina virtual](02-ubuntu-server-en-una-maquina-virtual.md). Esta práctica los compara: qué hace cada uno, de qué tipo es, qué kernel tiene, con qué licencia se usa y cómo se actualiza. Todo se apunta en una ficha con una columna para cada sistema.

En esta práctica no se instala nada nuevo: se mira lo que hay y, en el último paso, se actualizan los dos Ubuntu.

| Qué | Para qué |
|---|---|
| `winver`, el **Task Manager** (*Administrador de tareas*) y **Settings** (*Configuración*) de Windows | Windows |
| El terminal de **Ubuntu** (WSL) | Ubuntu en WSL |
| La máquina virtual `ubuntu-arranque`, en VirtualBox | Ubuntu Server |
| `sistemas-operativos.md` | La ficha, en `C:\dam\si\sistemas-operativos`. Se crea en el paso 0 |

La guía está probada con **Windows 11** en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1 (páginas impresas; en el lector hay que sumar 12): 1.4.1 «Tipos de *software*» (p. 64), con los sistemas operativos dentro del software de sistema, y 1.4.2 «Licencias de *software*» (p. 65), con el software propietario (Windows) y el libre, con la licencia GPL (*GNU General Public License*, licencia pública general de GNU) de GNU/Linux. Las órdenes de cada sistema no están en el libro.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **cada paso lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento**.

---

## Paso 0 · Preparar la ficha

**Qué se consigue.** Un archivo `sistemas-operativos.md` con la ficha vacía, una columna por sistema.

**Lo que hay que saber.**

- Los tres son sistemas operativos completos: uno en el equipo real y dos virtualizados, cada uno con su kernel ([apuntes, apartado 1](../apuntes.md#1-qué-es-un-sistema-operativo)).

**Qué hay que hacer.** Crea la carpeta `C:\dam\si\sistemas-operativos`, ábrela en VS Code (*File > Open Folder…*) y crea dentro `sistemas-operativos.md` con este contenido:

```markdown
# Los sistemas operativos del equipo

| | Windows | Ubuntu en WSL | Ubuntu Server (máquina virtual) |
|---|---|---|---|
| Versión | | | |
| Familia | | | |
| Kernel y su versión | | | |
| Tipo de kernel | | | |
| Tareas a la vez | | | |
| Usuarios a la vez | | | |
| Interfaz | | | |
| Licencia | | | |
| Cómo se actualiza | | | |
| Actualizaciones pendientes | | | |

## Qué gestiona el sistema operativo
```

**Comprueba que…** `sistemas-operativos.md` está abierto en VS Code, con la tabla vacía.

---

## Paso 1 · Qué gestiona un sistema operativo

**Qué se consigue.** Ver en Ubuntu, con una orden para cada cosa, los recursos que gestiona el sistema operativo.

**Lo que hay que saber.**

- El sistema operativo ofrece una **interfaz** para usar el equipo y **gestiona los recursos**: procesos, memoria, entrada/salida, archivos y seguridad.
- Su parte central es el **kernel**: funciona en **modo núcleo**, con acceso total al hardware. Los programas funcionan en **modo usuario** y le piden lo que necesitan con **llamadas al sistema**.
- Teoría: [apuntes, apartado 1 · Qué es un sistema operativo](../apuntes.md#1-qué-es-un-sistema-operativo).

**Qué hay que hacer.**

1. En el terminal de Ubuntu (WSL), escribe estas órdenes, una a una:

   ```bash
   ps -e --no-headers | wc -l
   free -h
   df -h /
   id
   ```

   ```
   59
                  total        used        free      shared  buff/cache   available
   Mem:           7.4Gi       552Mi       6.5Gi       3.5Mi       480Mi       6.8Gi
   Swap:          2.0Gi          0B       2.0Gi
   Filesystem      Size  Used Avail Use% Mounted on
   /dev/sdd       1007G  3.3G  953G   1% /
   uid=1000(ana) gid=1000(ana) groups=1000(ana),4(adm),24(cdrom),27(sudo),30(dip),46(plugdev),100(users)
   ```

   | Orden | Qué muestra | Qué gestiona el sistema |
   |---|---|---|
   | `ps -e --no-headers \| wc -l` | Cuántos **procesos** hay en marcha (`ps -e` los lista, uno por línea, y `wc -l` cuenta las líneas) | Los procesos |
   | `free -h` | La memoria, usada y libre, y la memoria virtual (`Swap`) | La memoria |
   | `df -h /` | El espacio del sistema de archivos donde está `/` | Los archivos |
   | `id` | Tu usuario y sus grupos: `sudo` es el que deja administrar | La seguridad |

2. En Windows, abre el **Task Manager** (*Administrador de tareas*, `Ctrl + Mayús + Esc`) en la pestaña **Processes** (*Procesos*): es la misma gestión de procesos y de memoria, en una interfaz gráfica.
3. En el apartado **Qué gestiona el sistema operativo** de la ficha, escribe, para cada orden, qué recurso gestiona y qué dato ha salido en tu equipo.

**Comprueba que…**

- la ficha tiene los cuatro recursos (procesos, memoria, archivos y seguridad) con el dato de tu equipo;
- sabes explicar, con el ejemplo de guardar un archivo, qué hace el programa y qué hace el kernel.

---

## Paso 2 · La versión, la familia y el kernel

**Qué se consigue.** Las filas **Versión**, **Familia**, **Kernel y su versión** y **Tipo de kernel** de la ficha, para los tres sistemas.

**Lo que hay que saber.**

- El kernel puede ser **monolítico** (Linux: casi todo dentro del kernel; es **modular**, porque carga drivers como **módulos** cuando hacen falta), **microkernel** (lo mínimo dentro) o **híbrido** (Windows y macOS).
- Hay tres grandes familias: **Windows**, **Linux** y las de **Apple**. Linux es solo el kernel: lo que se instala es una **distribución**, como Ubuntu, con su versión **LTS** (*Long Term Support*, con soporte a largo plazo).
- Teoría: [apuntes, apartado 3 · Arquitectura y familias](../apuntes.md#3-arquitectura-y-familias).

**Qué hay que hacer.**

1. **Windows.** Pulsa `Windows + R`, escribe `winver` e **Intro**: sale la versión (por ejemplo, *Version 25H2*) y el número de compilación (*OS Build*); la edición (Home, Pro…) está en el párrafo de debajo. Windows 11 es siempre de 64 bits.
2. **Ubuntu en WSL.** En el terminal de Ubuntu:

   ```bash
   grep PRETTY_NAME /etc/os-release
   uname -a
   ```

   ```
   PRETTY_NAME="Ubuntu 24.04.3 LTS"
   Linux portatil 6.6.87.2-microsoft-standard-WSL2 #1 SMP PREEMPT_DYNAMIC Thu Jun  5 18:30:46 UTC 2025 x86_64 GNU/Linux
   ```

   `/etc/os-release` dice la **distribución** y su versión. `uname -a` dice el **kernel**: `Linux`, el nombre del equipo, la versión del kernel (`6.6.87.2-microsoft-standard-WSL2`: un kernel Linux que Microsoft prepara para WSL), la arquitectura (`x86_64`) y `GNU/Linux`.
3. **Ubuntu Server.** Arranca la máquina `ubuntu-arranque`, entra con tu usuario y escribe:

   ```bash
   grep PRETTY_NAME /etc/os-release
   uname -a
   lsmod | head -5
   lsmod | wc -l
   ```

   Una salida representativa:

   ```
   PRETTY_NAME="Ubuntu 26.04.1 LTS"
   Linux ubuntu-arranque 7.0.0-43-generic #43-Ubuntu SMP PREEMPT_DYNAMIC … x86_64 GNU/Linux
   Module                  Size  Used by
   tls                   155648  0
   intel_rapl_msr         20480  0
   e1000                 180224  0
   joydev                 32768  0
   58
   ```

   Aquí el kernel es el de Ubuntu (`-generic`), el mismo que se vio en `/boot` en el paso 4 de Ubuntu Server en una máquina virtual. `lsmod` lista los **módulos** cargados: cada línea es un trozo del kernel que se cargó cuando hizo falta, como `e1000`, el driver de la tarjeta de red de la máquina.
4. Rellena las cuatro filas de la ficha. En **Tipo de kernel**: Windows, híbrido; los dos Ubuntu, monolítico y modular.

**Comprueba que…**

- la ficha tiene la versión y el kernel de los tres sistemas;
- sabes explicar por qué los dos Ubuntu son de la familia Linux aunque tengan kernels distintos, y qué indica que `lsmod` muestre módulos.

**Si falla…**

- *En la máquina virtual, `lsmod | head -5` muestra otros módulos*: dependen del hardware de la máquina y del kernel. Lo que importa es que hay varias decenas.

---

## Paso 3 · El tipo de cada sistema

**Qué se consigue.** Las filas **Tareas a la vez**, **Usuarios a la vez** e **Interfaz** de la ficha, comprobadas en cada sistema.

**Lo que hay que saber.**

- **Monotarea** o **multitarea**: uno o varios programas a la vez. **Monousuario** o **multiusuario**: una o varias personas a la vez, cada una con su sesión. Todo sistema multiusuario es multitarea.
- La **interfaz** puede ser **textual** (terminal: ligera y potente) o **gráfica** (ventanas: fácil, pero consume más).
- Un mismo sistema se clasifica con todos los criterios a la vez.
- Teoría: [apuntes, apartado 2 · Tipos de sistemas operativos](../apuntes.md#2-tipos-de-sistemas-operativos).

**Qué hay que hacer.**

1. **Multitarea.** El número de procesos del paso 1 ya lo dice para Ubuntu en WSL. En Windows, la pestaña **Processes** del Administrador de tareas muestra decenas de programas a la vez.
2. **Multiusuario, en Ubuntu Server.** Con la sesión abierta en la máquina, pulsa la **tecla anfitrión + F2**: la máquina pasa a su segunda consola, con otro `login:`. Entra otra vez con tu usuario y escribe:

   ```bash
   who
   ```

   ```
   ana      tty1         2026-11-28 10:02
   ana      tty2         2026-11-28 10:05
   ```

   Hay **dos sesiones a la vez**, una en cada consola (`tty1` y `tty2`). Cierra esta con `exit` y vuelve a la primera con la **tecla anfitrión + F1**.
3. **La interfaz.** Ubuntu Server y Ubuntu en WSL se usan con el terminal; Windows, con ventanas.
4. Rellena las tres filas para los tres sistemas.

**Comprueba que…**

- `who` mostró dos sesiones en Ubuntu Server;
- la ficha clasifica los tres sistemas por tareas, usuarios e interfaz, y sabes explicar por qué Windows 11 admite varias cuentas pero está pensado para que lo use una persona cada vez.

**Si falla…**

- *La tecla anfitrión + F2 no cambia de consola*: haz clic dentro de la ventana de la máquina para que el teclado vaya a ella y repite.

---

## Paso 4 · Las licencias

**Qué se consigue.** La fila **Licencia** de la ficha, vista en cada sistema.

**Lo que hay que saber.**

- Al instalar un programa se acepta una **licencia**, que dice qué se puede hacer con él.
- **Software libre:** las cuatro libertades (usar, estudiar, modificar y redistribuir). La **GPL**, la de Linux, obliga a que las copias y versiones modificadas sigan siendo libres (*copyleft*).
- **Propietario:** el código no está disponible y la licencia limita el uso, como en Windows.
- **Gratis no es lo mismo que libre.**
- Teoría: [apuntes, apartado 4 · Licencias de software](../apuntes.md#4-licencias-de-software).

**Qué hay que hacer.**

1. **Windows.** En la ventana de `winver` del paso 2, la última frase dice que el producto tiene licencia según los **Microsoft Software License Terms** (*términos de licencia del software de Microsoft*), y a nombre de quién. En **Settings → System → Activation** (*Configuración → Sistema → Activación*), mira si Windows está activado.
2. **Ubuntu.** Cada paquete instalado deja su licencia en `/usr/share/doc`. En el terminal de Ubuntu (WSL):

   ```bash
   grep -m1 "^License" /usr/share/doc/bash/copyright
   grep -m1 "^License" /usr/share/doc/coreutils/copyright
   ```

   ```
   License: GPL-3+
   License: GPL-3+
   ```

   `bash`, el terminal, y `coreutils`, las órdenes básicas (`ls`, `cp`…), son **GPL** versión 3 o posterior.
3. Rellena la fila **Licencia**: el tipo (libre o propietario) y la licencia concreta.

**Comprueba que…**

- la fila **Licencia** dice que Windows es propietario y que los dos Ubuntu son libres, con la GPL;
- sabes explicar por qué un sistema libre se puede vender y por qué uno gratis puede no ser libre.

---

## Paso 5 · Las actualizaciones

**Qué se consigue.** Las filas **Cómo se actualiza** y **Actualizaciones pendientes** de la ficha, y los dos Ubuntu actualizados.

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
3. **Ubuntu Server.** Haz lo mismo en la máquina `ubuntu-arranque`.
4. Rellena las dos filas para los tres sistemas.

**Comprueba que…**

- la ficha dice cómo se actualiza cada sistema y cuántas actualizaciones tenía pendientes;
- en los dos Ubuntu, `apt list --upgradable` ya no muestra paquetes;
- sabes explicar qué pasaría si se ejecuta `sudo apt upgrade` sin `sudo apt update` antes.

**Si falla…**

- *`sudo apt update` da errores de conexión en la máquina virtual*: la máquina no tiene red. Comprueba en **Settings → Network** (*Configuración → Red*) que el **Adapter 1** (*Adaptador 1*) está habilitado y en **NAT** (*Network Address Translation*, traducción de direcciones de red).

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `lsmod \| head -5` muestra otros módulos en la máquina virtual | Dependen del hardware y del kernel. Lo que importa es que hay varias decenas (paso 2) |
| La tecla anfitrión + F2 no cambia de consola | Haz clic dentro de la ventana de la máquina y repite (paso 3) |
| `sudo apt update` da errores de conexión en la máquina virtual | En **Settings → Network** (*Configuración → Red*), el **Adapter 1** (*Adaptador 1*) tiene que estar habilitado y en **NAT** (paso 5) |
| `sudo` dice `Sorry, try again.` | Es la contraseña del usuario de Linux de ese sistema (WSL o la máquina virtual), no la de Windows |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| Se sabe qué recursos gestiona un sistema operativo y con qué orden se ve cada uno en Ubuntu |  |
| Se sabe ver la versión y el kernel de Windows, de Ubuntu en WSL y de Ubuntu Server |  |
| Se sabe qué tipo de kernel tiene cada sistema y qué es un módulo |  |
| Se clasifica cada sistema por tareas, usuarios e interfaz, y está comprobado con `who` |  |
| Se sabe qué licencia tiene cada sistema y dónde se ve |  |
| Se sabe cómo se actualiza cada sistema, y los dos Ubuntu están actualizados |  |

---

## Hazlo tú

Una tarea corta, sin pasos, para comprobar que se ha entendido la práctica. Lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### Un cuarto sistema: el del móvil

Añade a la ficha una columna **Móvil** con el sistema operativo de tu móvil: versión, familia, kernel, tipo, interfaz, licencia y cómo se actualiza.

**Pista.** La versión está en los ajustes del móvil (en Android, **Ajustes → Información del teléfono → Versión de Android**; en un iPhone, **Ajustes → General → Información**). Las familias y qué kernel usa Android están en el apartado 3 de los apuntes.

**Comprueba que…** la columna tiene todas las filas, y la familia y la licencia son coherentes con lo que dicen los apuntes.

<details>
<summary>Solución</summary>

Con un Android:

| | Android |
|---|---|
| Familia | Usa el kernel Linux, aunque no es una distribución como las demás |
| Tipo de kernel | Monolítico y modular, el de Linux |
| Tareas a la vez | Multitarea |
| Usuarios a la vez | Lo usa una persona cada vez |
| Interfaz | Gráfica, táctil |
| Licencia | Su kernel, Linux, es libre, con la GPL |
| Cómo se actualiza | Desde los ajustes del móvil |

Con un iPhone, iOS es de la familia de Apple y propietario, como macOS; también es multitarea, de interfaz gráfica y táctil, y se actualiza desde los ajustes.

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** Clasifica con todos los criterios del apartado 2 de los apuntes el sistema de un cajero automático, que atiende a una persona cada vez, responde a lo que pulsa y muestra pantallas con botones.

<details>
<summary>Solución</summary>

Multitarea (como todos los actuales), monousuario, interactivo, de interfaz gráfica y en red (se comunica con el banco).

</details>

**2.** `uname -a` dice `Linux servidor 6.8.0-49-generic … x86_64 GNU/Linux`. ¿Qué es `6.8.0-49-generic`? ¿Y `x86_64`? ¿Qué orden dice qué distribución es?

<details>
<summary>Solución</summary>

`6.8.0-49-generic` es la versión del kernel Linux; `x86_64`, la arquitectura del procesador (CISC [*Complex Instruction Set Computer*, juego de instrucciones complejo], Intel o AMD). La distribución la dice `/etc/os-release`: `grep PRETTY_NAME /etc/os-release`.

</details>

**3.** Para cada programa, di si es libre, freeware o propietario de pago: Ubuntu, Google Chrome, Windows 11, VirtualBox, Microsoft Office.

<details>
<summary>Solución</summary>

Libres: Ubuntu y VirtualBox. Freeware: Google Chrome. Propietarios de pago: Windows 11 y Microsoft Office.

</details>
