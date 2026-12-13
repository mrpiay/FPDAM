# SI · Modelo de examen del P2 · soluciones

El modelo de examen sin soluciones: [modelo de examen del P2](modelo-P2.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae la orden, la salida, el ajuste o el fragmento de documento al que se refiere. No hay que escribir código ni órdenes.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

---

**1.** En A22, estas órdenes se escriben en el terminal de Ubuntu (WSL) para rellenar la tabla de funciones del sistema operativo. Une cada orden con la función que muestra.

| | Orden | | Función que muestra |
|---|---|---|---|
| 1 | `ps -e --no-headers \| wc -l` | a | Archivos: el tipo de sistema de archivos de `/`, su tamaño y lo libre |
| 2 | `free -h` | b | Seguridad: sin permiso, el sistema no deja leer el archivo |
| 3 | `df -hT /` | c | Memoria: la usada, la disponible y la memoria virtual |
| 4 | `cat /etc/shadow`, que responde `Permission denied` | d | Procesos: cuántos programas hay en ejecución |
| | | e | Arranque: qué kernel carga el gestor de arranque |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `ps -e` lista los procesos, uno por línea, y `wc -l` los cuenta. `free -h` muestra la memoria y el swap. `df -hT /` da el sistema de archivos de la raíz, `ext4`. `/etc/shadow` es de `root` y los demás no pueden leerlo. El arranque no es una de las funciones de la tabla: se ve en la máquina virtual, en A24. *(En la actividad: [A22, pasos 2](../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md#paso-2--los-procesos), [3](../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md#paso-3--la-memoria), [4](../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md#paso-4--la-entradasalida-y-los-archivos) y [5](../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md#paso-5--la-seguridad).)*

**2.** En esta salida de A22, `sleep 300` está en estado `S`, esperando sin gastar procesador, y se termina con `kill 438`.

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

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `&` arranca la orden en segundo plano y el terminal escribe su PID, 438. `S` es esperando y `R`, en ejecución: `ps` es el que se está ejecutando. `kill` con el PID termina el proceso, y el terminal avisa con `Terminated`. *(En la actividad: [A22, paso 2](../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md#paso-2--los-procesos).)*

**3.** Según esta salida de `free -h` en A22, la línea `Swap` dice que este Ubuntu no tiene memoria virtual.

```
               total        used        free      shared  buff/cache   available
Mem:           7.4Gi       552Mi       6.5Gi       3.5Mi       480Mi       6.8Gi
Swap:          2.0Gi          0B       2.0Gi
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Tiene 2 GiB de swap, la memoria virtual en el disco. `0B` usados quiere decir que la RAM sobra y no ha hecho falta. Lo que podría usar un programa nuevo es `available`, no `free`. *(En la actividad: [A22, paso 3](../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md#paso-3--la-memoria).)*

**4.** En A22, la orden `cat` responde así porque el programa `cat` no sabe leer ese archivo; con otro programa, como `less`, se podría leer sin `sudo`.

```
-rw-r----- 1 root shadow 776 Nov  5 11:14 /etc/shadow
cat: /etc/shadow: Permission denied
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Lo impide el **kernel**, que comprueba los permisos antes de dejar abrir el archivo: `rw-r-----` dice que solo `root` lo escribe y el grupo `shadow` lo lee, y los demás no pueden ni leerlo. Pasa con cualquier programa. Con `sudo`, que da permisos de administrador, sí se puede: `sudo wc -l /etc/shadow`. *(En la actividad: [A22, paso 5](../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md#paso-5--la-seguridad).)*

**5.** Esta línea de A22 dice que `bash` tiene licencia GPL versión 3 o posterior: si alguien distribuye una versión modificada de `bash`, tiene que seguir siendo libre.

```bash
grep -m1 "^License" /usr/share/doc/bash/copyright
```

```
License: GPL-3+
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La GPL es una licencia libre con *copyleft*: obliga a que las copias y las versiones modificadas sigan siendo libres. El `+` es «o posterior». Libre no quiere decir gratis: un sistema libre se puede vender. *(En la actividad: [A22, paso 8](../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md#paso-8--comparar-licencia-requisitos-y-uso); en la guía: [valora, semana 8](../proyectos/valora/guia.md#semana-8--el-sistema-operativo-del-servidor).)*

**6.** Son ajustes de la máquina `valora-servidor`, en la semana 9. Une cada ajuste con el componente de un ordenador al que corresponde.

| | Ajuste | | Componente |
|---|---|---|---|
| 1 | **Base Memory:** 2048 MB | a | El disco duro: un archivo `.vdi` que en el anfitrión ocupa solo lo que se usa |
| 2 | **Number of CPUs:** 2 | b | La tarjeta de red |
| 3 | **Use EFI**, marcada | c | El firmware: arranca con UEFI, como un ordenador actual |
| 4 | **Disk Size:** 25.00 GB, dinámico | d | La memoria RAM |
| | | e | El procesador: los núcleos que se le dan a la máquina |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Cada ajuste de la máquina es un componente: memoria, procesadores, firmware y disco. Son los de la ficha: 2 núcleos, 2 GB (más que el mínimo de 1,5 GB de Ubuntu Server) y los 25 GB recomendados. La red está en otro apartado, **Network**, y no es ninguno de los cuatro. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--instalar-el-servidor-en-una-máquina-virtual); en la actividad: [A23, paso 1](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-1--crear-la-máquina-virtual).)*

**7.** En A23, la máquina recién creada, con el disco vacío y sin ISO, escribe esto al encenderla. El arranque se para en la fase de GRUB, que no encuentra su configuración.

```
BdsDxe: failed to load Boot0001 "UEFI VBOX HARDDISK VB…" from PciRoot(0x0)/…: Not Found
BdsDxe: No bootable option or device was found.
BdsDxe: Press any key to enter the Boot Manager Menu.
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se para en la **fase 1**, la del firmware: ha probado el disco, que está vacío (sin partición EFI ni programa de arranque), y el DVD no tiene nada. Todavía no hay ningún GRUB. Cuando GRUB arranca y no encuentra su configuración, lo que sale es `grub>`. *(En la actividad: [A23, paso 2](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-2--arrancar-sin-sistema).)*

**8.** En la pantalla **Storage configuration** del instalador de Ubuntu Server salen estas dos particiones. La EFI va en FAT32 porque es el sistema de archivos que lee el firmware UEFI.

```
ESP   1 GB      fat32   /boot/efi
      24 GB     ext4    /
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con UEFI, el disco lleva tabla GPT y una partición EFI (ESP, *EFI System Partition*) en FAT32, de donde el firmware arranca el programa de arranque. La raíz va en ext4, el sistema de archivos de Linux. *(En la actividad: [A23, paso 3](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-3--instalar-ubuntu-server); en la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--instalar-el-servidor-en-una-máquina-virtual).)*

**9.** En la semana 9, en `~/dam/si/valora/publicadas` del servidor, el `wget` de `valora3.json` termina así porque ese archivo no está en la dirección de las valoraciones: la 3ª evaluación aún no está publicada, y no se descarga nada.

```
HTTP request sent, awaiting response... 404 Not Found
ERROR 404: Not Found.
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `wget` pide el archivo a un servidor web, y el código `404` dice que no existe. Los dos publicados terminan con `saved [345/345]`, y `ls -l` muestra solo esos dos. Es el mismo `404` que dará el servidor de valora en la semana 10 cuando se le pida `valora3.json`. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--instalar-el-servidor-en-una-máquina-virtual).)*

**10.** La instantánea `Instalado`, en la pestaña **Snapshots** de `valora-servidor`, sirve también de copia de seguridad: si se estropea el archivo `.vdi` de la máquina, se vuelve a ella.

```
Instalado     Semana 9: Ubuntu Server instalado, con los JSON en ~/dam/si/valora/publicadas
  Current State
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Una instantánea depende del disco de la máquina, en el mismo ordenador: si se borra o se estropea el `.vdi`, se pierden la máquina y sus instantáneas. Sirve para volver a un estado, no de copia de seguridad. *(En la actividad: [A23, paso 4](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-4--actualizar-instalar-programas-y-tomar-una-instantánea); en la guía: [valora, semana 12](../proyectos/valora/guia.md#semana-12--romper-recuperar-y-cerrar-el-documento).)*

**11.** Son líneas de las órdenes del paso 1 de A24. Une cada línea con la pieza del arranque que muestra.

```bash
sudo efibootmgr
sudo ls /boot/efi/EFI/ubuntu
ls /boot
ps -p 1
```

| | Línea | | Pieza del arranque |
|---|---|---|---|
| 1 | `Boot0003* Ubuntu   HD(1,GPT,…)/\EFI\ubuntu\shimx64.efi` | a | El kernel, que GRUB carga desde `/boot` |
| 2 | `grubx64.efi` | b | La entrada de arranque que guarda el firmware |
| 3 | `vmlinuz-7.0.0-43-generic` | c | El proceso 1, que arranca todos los servicios |
| 4 | `1 ?        00:00:03 systemd` | d | GRUB, en la partición EFI |
| | | e | El archivo que se edita para cambiar el menú de GRUB |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Las fases son firmware → GRUB → kernel → systemd. El firmware guarda la entrada `Ubuntu`, que apunta a `shimx64.efi` de la partición 1; `shimx64.efi` arranca `grubx64.efi`, que es GRUB; GRUB carga `vmlinuz` y su initrd; y el kernel arranca systemd, el proceso 1. El archivo que se edita es `/etc/default/grub`, que no sale en estas órdenes. *(En la actividad: [A24, paso 1](../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md#paso-1--las-piezas-del-arranque).)*

**12.** En la semana 10, se cambian estas dos líneas en `/etc/default/grub`, se guarda y se reinicia con `sudo reboot`, sin hacer nada más. Al arrancar, el menú de GRUB sale con su cuenta atrás de 10 segundos.

```
GRUB_TIMEOUT_STYLE=menu
GRUB_TIMEOUT=10
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* GRUB no lee `/etc/default/grub` al arrancar, sino `/boot/grub/grub.cfg`, que se genera con `sudo update-grub`. Sin esa orden, el arranque sigue como antes, sin menú. *(En la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos); en la actividad: [A24, paso 2](../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md#paso-2--el-menú-de-grub).)*

**13.** Con estas dos líneas en `/etc/default/grub`, como queda el servidor, el menú de GRUB se puede hacer aparecer una vez sin cambiar nada: pulsando **Esc** una vez justo cuando desaparece el logo de VirtualBox.

```
GRUB_TIMEOUT_STYLE=hidden
GRUB_TIMEOUT=0
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `hidden` oculta el menú y `0` no espera: el servidor arranca solo y cuanto antes, sin nadie delante. Interrumpiendo el arranque con **Esc** sale el menú, sin cuenta atrás. Si se pulsa más de una vez, sale `grub>`, y se vuelve con `normal`. *(En la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos); en la actividad: [A24, paso 2](../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md#paso-2--el-menú-de-grub).)*

**14.** En la semana 10, con la instantánea `GRUB oculto` ya tomada, se borra un archivo y después se restaura la instantánea. Al restaurar, vuelve `valora2.json` y se conserva todo lo demás que se hizo con la máquina desde que se tomó la instantánea.

```bash
cd ~/dam/si/valora/publicadas
rm valora2.json
ls
sudo poweroff
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Restaurar una instantánea deja la máquina como estaba al tomarla, y tira **todo** lo hecho desde entonces, no solo el `rm`. Por eso se toma justo antes de un cambio, con la máquina apagada. *(En la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos); en la actividad: [A23, «Hazlo tú»](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#hazlo-tú).)*

**15.** En la semana 12, después de estas órdenes, la máquina muestra `grub>`: GRUB ha arrancado, pero sin su configuración no sabe qué kernel cargar, así que el fallo está en la fase de GRUB.

```bash
sudo mv /boot/grub/grub.cfg /boot/grub/grub.cfg.roto
sudo reboot
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Lo que aparece en pantalla dice en qué fase falla: el firmware ha hecho su parte y GRUB está en marcha, pero falta `/boot/grub/grub.cfg`. Se recupera restaurando `Antes de romper`, tomada justo antes. *(En la guía: [valora, semana 12](../proyectos/valora/guia.md#semana-12--romper-recuperar-y-cerrar-el-documento); en la actividad: [A24, paso 4](../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md#paso-4--romper-el-arranque-y-recuperarlo).)*

**16.** Son direcciones de la red de `valora-servidor` en la semana 10: las tres primeras, de `ip -br addr` en el servidor, y la última, de `ipconfig` en Windows. Une cada una con lo que es.

```
lo               UNKNOWN        127.0.0.1/8 ::1/128
enp0s3           UP             10.0.2.15/24 …
enp0s8           UP             192.168.56.101/24 …
```

| | Dirección | | Qué es |
|---|---|---|---|
| 1 | `10.0.2.15`, de `enp0s3` | a | El adaptador 2, solo-anfitrión: la IP a la que se conecta Windows |
| 2 | `192.168.56.101`, de `enp0s8` | b | La propia máquina, hablando consigo misma |
| 3 | `127.0.0.1`, de `lo` | c | Windows en la red solo-anfitrión: la IP que sale en el registro del servidor |
| 4 | `192.168.56.1`, del adaptador *VirtualBox Host-Only Network* | d | El router virtual del NAT, la puerta de enlace |
| | | e | El adaptador 1, en NAT: por él sale el servidor a Internet |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Con NAT, el servidor sale a Internet pero Windows no llega a él; con solo-anfitrión, Windows y el servidor se ven. Cada petición del navegador deja en el terminal del servidor la IP de Windows, `192.168.56.1`. La puerta de enlace del NAT es `10.0.2.2`, que no está en la lista. *(En la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos); en la actividad: [A25, paso 2](../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md#paso-2--la-dirección-ip-de-ubuntu).)*

**17.** En la semana 10, el archivo de netplan se escribe con `sudo tee`. Se conseguiría lo mismo con `sudo echo … > /etc/netplan/60-hostonly.yaml`, porque `sudo` da permisos de administrador a toda la línea, también a la redirección.

```bash
sudo tee /etc/netplan/60-hostonly.yaml <<EOF
network:
  version: 2
  ethernets:
    enp0s8:
      dhcp4: true
EOF
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La redirección `>` la hace el terminal con el usuario normal, antes de ejecutar `sudo echo`, y no puede escribir en `/etc`. Con `tee`, es el propio programa, ejecutado con `sudo`, el que escribe el archivo. `dhcp4: true` pide la IP por DHCP a VirtualBox en cada arranque. *(En la actividad: [A25, paso 2](../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md#paso-2--la-dirección-ip-de-ubuntu); en la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos).)*

**18.** Desde una terminal de Windows, esta orden no recibe respuesta, aunque el servidor esté encendido y con la red bien configurada, porque Windows no tiene ninguna tarjeta en la red del NAT.

```powershell
ping 10.0.2.15
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con NAT, la máquina queda escondida detrás de VirtualBox, en la red `10.0.2.0/24`, a la que Windows no llega. Windows llega al servidor por el adaptador 2, a su IP `192.168.56.x`. *(En la actividad: [A25, paso 2](../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md#paso-2--la-dirección-ip-de-ubuntu).)*

**19.** Estas líneas salen en el terminal del servidor, con `python3 -m http.server 8000` arrancado en `~/dam/si/valora/publicadas`. La petición de `valora3.json` da `404` porque ese archivo no está en la carpeta en la que se arrancó el servidor.

```
192.168.56.1 - - […] "GET /valora1.json HTTP/1.1" 200 -
192.168.56.1 - - […] code 404, message File not found
192.168.56.1 - - […] "GET /valora3.json HTTP/1.1" 404 -
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El servidor entrega lo que hay en la carpeta en la que se arranca, y solo eso. `200` es entregado; `404`, no existe. La IP del principio es la de quien pide: Windows en la red solo-anfitrión. *(En la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos); en la actividad: [A25, «Hazlo tú»](../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md#hazlo-tú).)*

**20.** En la semana 11, `lsblk` en el servidor da estas líneas. La raíz del sistema, `/`, está en `sda1`.

```
sda      8:0    0   25G  0 disk
├─sda1   8:1    0    1G  0 part /boot/efi
└─sda2   8:2    0 23.9G  0 part /
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `sda1`, de 1 GB, es la partición EFI, montada en `/boot/efi`. La raíz es `sda2`, el resto del disco, montada en `/`, y `df -hT /` dice que es `ext4`. *(En la guía: [valora, semana 11](../proyectos/valora/guia.md#semana-11--actualizar-el-servidor-y-documentar-su-instalación); en la actividad: [A24, paso 1](../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md#paso-1--las-piezas-del-arranque).)*

**21.** Son órdenes y herramientas de la semana 11 de valora y de A26. Une cada una con lo que hace.

| | Orden o herramienta | | Qué hace |
|---|---|---|---|
| 1 | `sudo apt update` | a | Actualiza los paquetes instalados |
| 2 | `sudo apt upgrade` | b | Vuelve a un estado anterior del sistema sin tocar los archivos personales |
| 3 | `winget install --id 7zip.7zip -e` | c | Guarda una copia de los documentos de cada usuario |
| 4 | El punto de restauración `antes-de-aplicaciones` | d | Instala un programa en Windows desde un repositorio, como `apt install` en Ubuntu |
| | | e | Descarga la lista de paquetes, sin instalar nada |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `update` va siempre antes que `upgrade`, que actualiza con esa lista. `winget` es el gestor de paquetes de Windows: busca el programa por su `Id`, descarga el instalador oficial y lo instala. Un punto de restauración no guarda los documentos: al volver a él, un archivo personal creado después sigue en su sitio. *(En la guía: [valora, semana 11](../proyectos/valora/guia.md#semana-11--actualizar-el-servidor-y-documentar-su-instalación); en la actividad: [A26, pasos 8](../UD2-sistemas-operativos-instalacion/actividades/A26-windows-en-una-maquina-virtual.md#paso-8--instalar-actualizar-y-desinstalar-aplicaciones) y [9](../UD2-sistemas-operativos-instalacion/actividades/A26-windows-en-una-maquina-virtual.md#paso-9--volver-al-punto-de-restauración).)*

**22.** En la semana 12 se hace esta copia dentro del servidor. Si se pierde el disco de la máquina virtual, los archivos se recuperan de esta copia.

```bash
cd ~/dam/si/valora
mkdir copias
tar -czf copias/publicadas.tar.gz publicadas
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Esta copia está **dentro** del disco de la máquina, como las instantáneas: si el disco se pierde, se pierde con él. Sirve para recuperar un archivo borrado sin tocar nada más. La copia de seguridad de verdad es la de la semana 2, en Ubuntu (WSL), **fuera** de la máquina. *(En la guía: [valora, semana 12](../proyectos/valora/guia.md#semana-12--romper-recuperar-y-cerrar-el-documento).)*

**23.** En A27, con esta línea en `/etc/default/grub` y después de `sudo update-grub`, la salida dice `Found Windows Boot Manager on …`. Sin la línea, `update-grub` avisa de que `os-prober` no se ejecuta, y el menú de GRUB no ofrece Windows aunque esté instalado.

```
GRUB_DISABLE_OS_PROBER=false
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Quien busca otros sistemas para el menú es `os-prober`, y desde la versión 2.06 de GRUB viene desactivado. Es el aviso que ya salía en A24: `Warning: os-prober will not be executed to detect other bootable partitions.` *(En la actividad: [A27, paso 5](../UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md#paso-5--que-grub-encuentre-windows).)*

**24.** En la máquina `arranque-dual` de A27, esta orden muestra, entre otras, una carpeta `Microsoft` y otra `ubuntu`, porque el instalador de Ubuntu creó su propia partición EFI, distinta de la de Windows.

```bash
sudo ls /boot/efi/EFI
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Las dos carpetas están en **la misma** partición EFI, la que creó Windows: Ubuntu la usa montada en `/boot/efi`, sin formatearla. Solo hace falta una, y cada sistema guarda en ella su programa de arranque: `bootmgfw.efi` Windows y `shimx64.efi` y `grubx64.efi` Ubuntu. *(En la actividad: [A27, pasos 3](../UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md#paso-3--instalar-ubuntu-server-en-el-espacio-libre) y [4](../UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md#paso-4--el-primer-arranque-con-dos-sistemas).)*

**25.** En A27, la máquina arranca siempre Windows, sin pasar por el menú de GRUB. Según esta salida, cambiar `/etc/default/grub` no lo arregla: hay que poner primero la entrada de Ubuntu en el orden del firmware.

```
BootOrder: 0000,0004,0001
Boot0000* Windows Boot Manager   HD(1,GPT,…)/\EFI\Microsoft\Boot\bootmgfw.efi
Boot0004* ubuntu                 HD(1,GPT,…)/\EFI\ubuntu\shimx64.efi
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El firmware prueba primero `Boot0000`, la de Windows, así que GRUB no llega a ejecutarse y su configuración no sirve de nada. Con `sudo efibootmgr -o` y los números, el de Ubuntu delante (`sudo efibootmgr -o 0004,0000,0001`), vuelve a salir el menú de GRUB. *(En la actividad: [A27, «Si algo falla»](../UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md#arranca-siempre-windows-sin-el-menú-de-grub).)*
