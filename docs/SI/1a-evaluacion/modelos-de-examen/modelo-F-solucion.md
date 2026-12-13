# SI · Modelo de examen del F · soluciones

El enunciado: [modelo de examen del F](modelo-F.md).

- El examen final tiene dos pruebas, las dos en clase y de la mitad de la nota cada una: la **prueba práctica**, en el ordenador, y la **prueba en papel**. La nota del F es la media de las dos.
- En el examen real, la prueba práctica no tiene solución previa: amplía o cambia el servidor [valora](../proyectos/valora/guia.md), tal como queda en la semana 12, con algo nuevo. Este modelo de examen le añade una versión de pruebas, servida en otro puerto.

## Prueba práctica · solución

Lo publicado no se toca: la versión de pruebas va en su propia carpeta, `pruebas`, y la sirve otro programa, en otro puerto. Es lo de la semana 10: el servidor web entrega lo que hay en la carpeta en la que se arranca, y el puerto dice a qué programa se llega.

**La instantánea.** Con la máquina apagada (`sudo poweroff`), en la pestaña **Snapshots** de `valora-servidor`, con *Current State* seleccionado, **Take**: nombre `Antes del final`; *Description*: `Examen final: servidor terminado, antes de la versión de pruebas`. Después, clic en *Current State* y **Start**.

**El archivo de pruebas.** En el servidor, con `head`, que da las primeras líneas: el `[` y las tres primeras valoraciones son las 4 primeras líneas de `valora2.json`.

```bash
cd ~/dam/si/valora
mkdir pruebas
head -n 4 publicadas/valora2.json > pruebas/valora3.json
nano pruebas/valora3.json
```

En `nano`, se borra la coma del final de la última línea y se escribe debajo `]`, con su **Intro**; se guarda (**Ctrl+O**, **Intro**) y se sale (**Ctrl+X**). Queda:

```
[
  { "id": 1, "nota": 5 },
  { "id": 2, "nota": 4 },
  { "id": 3, "nota": 5 }
]
```

Se comprueba y se hace la copia:

```bash
ls -l pruebas
grep -c nota pruebas/valora3.json
tar -czf copias/pruebas.tar.gz pruebas
tar -tzf copias/pruebas.tar.gz
```

**Los dos servidores a la vez.** Cada uno se arranca en su carpeta y con `&`, en segundo plano, para que el terminal quede libre:

```bash
cd ~/dam/si/valora/publicadas
python3 -m http.server 8000 &
cd ~/dam/si/valora/pruebas
python3 -m http.server 8081 &
ps -o pid,stat,cmd
```

Cada servidor escribe `Serving HTTP on 0.0.0.0 port …`, que puede quedar encima del *prompt*: con **Intro** vuelve a salir. En el navegador de Windows se abren, con la IP del servidor, `http://192.168.56.101:8000/valora1.json`, `http://192.168.56.101:8000/valora3.json`, `http://192.168.56.101:8081/valora3.json` y `http://192.168.56.101:8081/`. Después, con el PID que dio `ps` en la línea del 8081 (aquí, 1234):

```bash
kill 1234
ps -o pid,stat,cmd
```

**El documento.** En Ubuntu (WSL), `cd ~/dam/si/valora` y `code .`, y al final de `docs/instalacion-servidor.md`:

```markdown
## 11. La versión de pruebas

| Qué | Valor | Por qué |
|---|---|---|
| Carpeta | `~/dam/si/valora/pruebas`, con `valora3.json` (3 valoraciones, 81 bytes) | Aparte de `publicadas`: lo publicado no cambia |
| Cómo se hizo el archivo | `head -n 4 publicadas/valora2.json > pruebas/valora3.json` y, con `nano`, sin la última coma y con `]` | Sin teclear las valoraciones, con el formato de los publicados |
| Puerto | 8081, con `python3 -m http.server 8081 &` arrancado en `pruebas` | Otro programa, en otro puerto: el 8000 sigue sirviendo lo publicado |
| Cómo se para | `ps -o pid,stat,cmd` y `kill` con el PID de la línea del 8081 | Está en segundo plano: **Ctrl+C** no le llega |
| Copia | `~/dam/si/valora/copias/pruebas.tar.gz`, dentro del servidor | Para recuperar el archivo sin restaurar nada |
| Instantánea | `Antes del final`, con la máquina apagada | Para volver al servidor de la semana 12 |
```

**Por qué salen esas comprobaciones:**

- **1:** la instantánea se toma desde el estado actual, que colgaba de `Terminado`: queda debajo de ella, y lo que se hace después con la máquina encendida va a **Current State**, que ahora cuelga de `Antes del final`.
- **2:** en un archivo de texto cada carácter es un byte: `[` y su salto, 2; dos líneas con coma, 26 cada una; la última, sin coma, 25; y `]` con su salto, 2. 2 + 26 + 26 + 25 + 2 = 81. `grep -c nota` cuenta una línea por valoración. `tar -tzf` lista la carpeta y su archivo, sin extraer nada, y `publicadas` no ha cambiado porque todo se hizo en `pruebas`.
- **3:** el servidor sirve la carpeta en la que estaba el terminal **al arrancarlo**: el `cd` de después no cambia la del 8000. Cada uno es un proceso, con su PID, y los dos están en `S`, esperando peticiones sin gastar procesador. El 8000 no tiene `valora3.json`, y da `404`; el 8081 lo entrega con `200`, y sin `index.html` la dirección `/` lista lo que hay en `pruebas`. En cada línea del terminal sale la IP de Windows, `192.168.56.1`.
- **4:** `kill` termina solo el proceso de ese PID. En el 8081 ya no escucha ningún programa y el navegador no carga; el 8000 es otro proceso y sigue sirviendo. Es lo de la semana 10: la misma IP, y el puerto dice a qué programa se llega.
- **5:** el documento se escribe para que otra persona pueda mantener el servidor sin adivinar nada: dónde está cada cosa, cómo se arranca y se para, y a qué volver si algo falla.

## Prueba en papel · soluciones

- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

---

**1.** En el paso 6 de A31, en `~/dam/si/terminal`, se escriben estas órdenes. Une cada una con lo que pasa.

```
ciudades.txt  distintas.txt  proyecto  proyecto-copia  prueba.txt
```

| | Orden | | Qué pasa |
|---|---|---|---|
| 1 | `cp proyecto proyecto-copia` | a | La renombra, porque el destino no existe |
| 2 | `mv proyecto-copia proyecto-viejo` | b | La borra con todo lo que tiene, sin papelera |
| 3 | `mv distintas.txt proyecto/docs/` | c | Falla: sin `-r`, `cp` no copia carpetas |
| 4 | `rmdir proyecto-viejo` | d | Falla: solo borra carpetas vacías |
| | | e | Lo mueve dentro de la carpeta |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* `cp` responde `cp: -r not specified; omitting directory 'proyecto'`. `mv` mueve **o** renombra: si el destino es una carpeta que existe, mueve dentro; si no existe, renombra. `rmdir` responde `Directory not empty`; la b es `rm -r`. *(En la actividad: [A31, paso 6](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-6--copiar-mover-renombrar-y-borrar).)*

**2.** Esta orden de A31 usa una ruta relativa, porque no empieza por `/`: solo funciona si el terminal está en la carpeta personal.

```bash
cd ~/dam/si/terminal/proyecto/docs
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es una ruta **absoluta**, aunque empiece por `~`: el terminal cambia `~` por `/home/ana` antes de ejecutarla, así que funciona estés donde estés. Una relativa parte de la carpeta en la que se está, como `proyecto/src` o `../..`. *(En la actividad: [A31, paso 2](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-2--la-carpeta-de-prácticas-rutas-absolutas-y-relativas).)*

**3.** Esta orden de A31 da `4`: `-i` busca «vigo» sin distinguir mayúsculas, y `wc -l` cuenta las líneas que le llegan por la tubería.

```bash
grep -i vigo ciudades.txt | wc -l
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `grep -i` da las tres líneas `Vigo` y la de `vigo`. `|` pasa lo que sale de `grep` como entrada de `wc -l`, que cuenta 4. Sin `-i`, serían 3. *(En la actividad: [A31, paso 5](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-5--ver-y-buscar-dentro-de-los-archivos).)*

**4.** En la semana 2 de valora, antes de `rm -r restaurado` se mira con `ls` qué hay dentro. Si se borra algo por error, se recupera de la papelera.

```bash
cd ..
ls restaurado
rm -r restaurado
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `rm -r` borra sin preguntar y **sin papelera**: por eso se mira antes qué hay dentro. Lo único que permite recuperar algo es una copia, como `copias/publicadas.tar.gz`. *(En la guía: [valora, semana 2](../proyectos/valora/guia.md#semana-2--ordenar-los-archivos-del-servidor).)*

**5.** En A13, `11010111` pasa a hexadecimal agrupando los bits de 4 en 4 desde la derecha: `1101` es `D` y `0111` es `7`, y queda `D7`.

```
| Hexadecimal: grupos de 4 | 1101 | 0111 |
|---|---|---|
| Cifra | D | 7 |
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cuatro bits son una cifra hexadecimal y tres, una octal: se pasa entre las tres bases sin pasar por decimal. Si al último grupo de la izquierda le faltan bits, se completa con ceros. *(En la actividad: [A13, paso 4](../UD1-hardware-y-software/actividades/A13-sistemas-de-numeracion.md#paso-4--entre-binario-octal-y-hexadecimal).)*

**6.** Es el resuelto 12 de A13, con A = `11001010` y B = `10100110`. Une cada operación con cuándo da 1 cada bit del resultado.

```
A        11001010
B        10100110
A AND B  10000010
A OR B   11101110
A XOR B  01101100
NOT A    00110101
```

| | Operación | | Cuándo da 1 |
|---|---|---|---|
| 1 | AND | a | Cuando los dos bits son distintos |
| 2 | OR | b | Cuando alguno de los dos bits es 1 |
| 3 | XOR | c | Cuando el bit es 0: invierte cada bit |
| 4 | NOT | d | Cuando los dos bits son 1 |
| | | e | Cuando los dos bits son 0 |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Las operaciones lógicas van bit a bit, cada columna por separado y sin acarreos. AND, OR y NOT son las básicas; XOR es una derivada. Ninguna de las cuatro da 1 solo cuando los dos bits son 0. *(En la actividad: [A13, paso 7](../UD1-hardware-y-software/actividades/A13-sistemas-de-numeracion.md#paso-7--las-operaciones-lógicas).)*

**7.** En esta suma de A13, con 8 bits, hay desbordamiento: se suman dos positivos y el resultado empieza por 1, negativo, porque 200 no cabe en 8 bits con signo.

```
   100    01100100
 + 100  + 01100100
 = 200    11001000   → empieza por 1: −56
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con 8 bits en complemento a 2 caben los números de −128 a 127. Hay desbordamiento cuando dos positivos dan negativo, o dos negativos dan positivo; con números de distinto signo, nunca. *(En la actividad: [A13, paso 6](../UD1-hardware-y-software/actividades/A13-sistemas-de-numeracion.md#paso-6--la-resta-en-complemento-a-2).)*

**8.** En el paso 5 de A12, al conectar un ratón USB, aparece solo en el Administrador de dispositivos, sin instalar nada, porque Windows ya trae su driver y lo instala solo: es el Plug and Play.

```
Mice and other pointing devices
    HID-compliant mouse
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El driver es el programa que explica al sistema operativo cómo manejar un dispositivo. Los sistemas actuales traen muchos y los instalan al conectar el dispositivo; si falta o falla, sale un aviso amarillo. *(En la actividad: [A12, paso 5](../UD1-hardware-y-software/actividades/A12-hardware-y-software-del-equipo.md#paso-5--los-drivers).)*

**9.** En la ficha de A14, el disco de esta fila va por PCI Express, en una ranura M.2, y es mucho más rápido que un SSD SATA, que llega a unos 550 MB/s.

```markdown
| Disco | SSD (NVMe) de 512 GB, en una ranura M.2 | Administrador de tareas |
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El Administrador de tareas dice `SSD (NVMe)` en **Type**: va por NVMe, en formato M.2 por PCI Express, a varios GB/s. `SSD` o `HDD` van por SATA. *(En la actividad: [A14, paso 2](../UD1-hardware-y-software/actividades/A14-mi-equipo-por-dentro.md#paso-2--la-placa-base-el-firmware-y-los-discos).)*

**10.** Según esta fila de la tabla de A14, a este móvil se le puede añadir RAM, como a un sobremesa, porque la LPDDR va en ranuras.

```markdown
| Memoria RAM | 16 GB DDR4, 2 módulos SO-DIMM | 8 GB LPDDR5 |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La RAM del móvil es LPDDR **soldada** junto al SoC, sin ranuras, y compartida por la CPU y la GPU: la memoria unificada. No se puede ampliar. *(En la actividad: [A14, paso 4](../UD1-hardware-y-software/actividades/A14-mi-equipo-por-dentro.md#paso-4--el-móvil-por-dentro).)*

**11.** En A15, con el móvil en **Transferencia de archivos**, aparece así en Windows y sin letra de unidad: Windows no ve su disco, sino que le pide los archivos con MTP.

```
Portable Devices
    (nombre del móvil)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Conectado por USB, el móvil decide qué dispositivo es según el modo: ninguno (solo carga), un dispositivo portátil (MTP) o una tarjeta de red (compartir conexión). Un pendrive, en cambio, sale en **Disk drives** con su letra, porque Windows lee su sistema de archivos. *(En la actividad: [A15, paso 5](../UD1-hardware-y-software/actividades/A15-perifericos.md#paso-5--el-móvil-en-windows).)*

**12.** En el paso 5 de A16, al salir de la configuración del firmware con esta opción se guardan los cambios hechos.

```
Exit → Discard Changes and Exit
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* *Discard Changes and Exit* es **salir sin guardar**: en A16 se entra en el firmware solo para mirar la información del equipo y el orden de arranque, sin cambiar nada. *(En la actividad: [A16, paso 5](../UD1-hardware-y-software/actividades/A16-montaje-y-puesta-en-marcha.md#paso-5--la-puesta-en-marcha-post-firmware-y-arranque).)*

**13.** En A23, al cerrar la ventana de la máquina (**File → Close…**) salen tres opciones. Une cada opción, y la orden de Ubuntu de la última fila, con lo que hace.

| | Opción u orden | | Qué hace |
|---|---|---|---|
| 1 | **Save the machine state** | a | Como desenchufarla |
| 2 | **Send the shutdown signal** | b | Congela la máquina tal como está, como hibernar |
| 3 | **Power off the machine** | c | Reinicia la máquina desde el propio Ubuntu |
| 4 | `sudo reboot`, dentro de Ubuntu | d | Toma una instantánea de la máquina |
| | | e | Pide al sistema que se apague ordenadamente, como pulsar el botón de apagado |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Sin sistema instalado, desenchufarla no estropea nada; con Ubuntu instalado, la forma correcta de apagar es `sudo poweroff`. `sudo reboot` reinicia desde Ubuntu. Las instantáneas se toman en la pestaña **Snapshots**, con la máquina apagada. *(En la actividad: [A23, pasos 2](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-2--arrancar-sin-sistema) y [4](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-4--actualizar-instalar-programas-y-tomar-una-instantánea).)*

**14.** En A22, si se escribe esta orden sin haber hecho antes `sudo apt update`, `apt` descarga primero por su cuenta la lista nueva de paquetes, así que el orden da igual.

```bash
sudo apt upgrade
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `apt upgrade` actualiza con la lista que ya tiene, la del último `apt update`: sin él, no ve las versiones nuevas. Por eso `update` va siempre antes. *(En la actividad: [A22, paso 9](../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md#paso-9--las-actualizaciones).)*

**15.** En el paso 7 de A23, dentro de esta `bash`, `uname -r` muestra un kernel distinto del de la máquina, porque se ha arrancado un sistema nuevo, como en una máquina virtual.

```bash
sudo unshare --pid --fork --mount-proc --uts bash
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Dentro sale el **mismo** kernel, `7.0.0-43-generic`: un contenedor no lleva kernel, usa el del sistema en el que funciona. Lo que cambia es lo que se ve: solo sus procesos y su propio nombre de equipo. Una máquina virtual sí lleva su propio sistema, con su kernel. *(En la actividad: [A23, paso 7](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-7--máquina-virtual-y-contenedor).)*

**16.** En el servidor, en `~/dam/si/valora/publicadas`, si se repite el `wget` de la semana 9 de un archivo que ya está, el nuevo sustituye al anterior.

```bash
wget <dirección>valora1.json
ls
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `wget` no escribe encima de un archivo que ya existe: guarda el nuevo como `valora1.json.1`, y la orden termina con `‘valora1.json.1’ saved [345/345]`. En la carpeta quedaría un archivo de más, que el servidor web también entregaría. *(En la guía: [valora, semana 9](../proyectos/valora/guia.md#semana-9--instalar-el-servidor-en-una-máquina-virtual).)*

**17.** En el modo de recuperación de A24, `passwd` da este error si antes no se ha escrito `mount -o remount,rw /`, porque el disco está en solo lectura.

```
passwd: Authentication token manipulation error
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El modo de recuperación arranca con `filesystem state: read-only`: el `ro` de los parámetros del kernel. Para cambiar la contraseña hay que poder escribir en el disco, y eso hace `mount -o remount,rw /`. *(En la actividad: [A24, paso 3](../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md#paso-3--opciones-avanzadas-parámetros-y-modo-de-recuperación).)*

**18.** En el paso 5 de A24, con la ISO puesta, elegir el DVD en el **Boot Manager** del firmware arranca la ISO una sola vez, sin cambiar el orden de arranque: sin la ISO, la máquina vuelve a arrancar desde el disco.

```
Ubuntu
UEFI VBOX HARDDISK …
UEFI VBOX CD-ROM …
UEFI PXEv4 (MAC:…)
UEFI PXEv6 (MAC:…)
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El menú de arranque del firmware sirve para arrancar desde otro medio una vez, como un USB en un ordenador real. Arranca el GRUB de la ISO, *Try or Install Ubuntu Server*, que no es el del disco. *(En la actividad: [A24, paso 5](../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md#paso-5--arrancar-desde-la-iso-sin-tocar-lo-instalado).)*

**19.** En A26, `despues-del-punto.txt` se creó en el Escritorio después del punto de restauración. Al volver a `antes-de-aplicaciones` con `rstrui`, Restaurar sistema borra 7-Zip y también ese archivo.

```
Programas y controladores que se eliminarán:
7-Zip
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Restaurar sistema deshace los cambios del **sistema**: quita los programas instalados después del punto. Los archivos personales no se tocan, y `despues-del-punto.txt` sigue en el Escritorio. Por eso un punto de restauración no sirve para recuperar un documento borrado. *(En la actividad: [A26, paso 9](../UD2-sistemas-operativos-instalacion/actividades/A26-windows-en-una-maquina-virtual.md#paso-9--volver-al-punto-de-restauración).)*

**20.** En A27, `sudo fdisk -l` muestra en el mismo disco GPT particiones de estos tipos. Une cada tipo con lo que es.

```
Disklabel type: gpt
```

| | Tipo | | Qué es |
|---|---|---|---|
| 1 | `EFI System` | a | `C:`, la de Windows, en NTFS |
| 2 | `Microsoft reserved` | b | La raíz de Ubuntu, en ext4, montada en `/` |
| 3 | `Microsoft basic data` | c | La partición de arranque que comparten los dos sistemas, en FAT32 |
| 4 | `Linux filesystem` | d | La memoria virtual de Linux, el swap |
| | | e | La MSR, la reservada, que Administración de discos no enseña |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS` muestra la EFI en `vfat`, montada en `/boot/efi`, y la de Ubuntu en `ext4`, montada en `/`. La reservada solo se ve con `diskpart` (`list partition`). En esta instalación no hay partición de swap. *(En la actividad: [A27, paso 7](../UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md#paso-7--las-particiones-vistas-desde-los-dos-sistemas).)*

**21.** En el paso 3 de A27, en **Guided storage configuration**, se elige esta opción, que instala Ubuntu en el espacio libre sin tocar las particiones de Windows.

```
Use an entire disk
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* *Use an entire disk* borra el disco entero, Windows incluido. Se elige **Custom storage layout**: una partición nueva `ext4` en `/`, en el *free space*, y la partición EFI que ya existe en `/boot/efi`, sin formatear. *(En la actividad: [A27, paso 3](../UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md#paso-3--instalar-ubuntu-server-en-el-espacio-libre).)*

**22.** En A27, `bcdedit` muestra este bloque. El **Windows Boot Manager**, en la partición EFI, es el equivalente de GRUB en Windows.

```
Windows Boot Manager
--------------------
path                    \EFI\Microsoft\Boot\bootmgfw.efi
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Windows arranca con las mismas fases que Ubuntu: la partición EFI, su gestor de arranque y su configuración, el BCD. El **Windows Boot Loader** (`winload.efi`) carga el kernel de Windows desde `C:`, como la línea `linux` de GRUB. *(En la actividad: [A27, paso 7](../UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md#paso-7--las-particiones-vistas-desde-los-dos-sistemas).)*

**23.** En el «Hazlo tú» de la semana 10, el servidor se arranca así. Desde Windows, `http://192.168.56.101:8000/valora2.json` sigue cargando, porque la IP del servidor es la misma.

```bash
cd ~/dam/si/valora/publicadas
python3 -m http.server 8080
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La IP dice a qué máquina se llega, y el **puerto**, a qué programa. El servidor escucha ahora en el 8080, y en el 8000 no hay ningún programa: no carga. Con `http://192.168.56.101:8080/valora2.json` sí. *(En la guía: [valora, semana 10](../proyectos/valora/guia.md#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos); en la actividad: [A25, «Hazlo tú»](../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md#hazlo-tú).)*

**24.** En el «Hazlo tú» de la semana 12, estas órdenes recuperan `valora1.json` en el servidor sin restaurar ninguna instantánea: `tar -xzf` vuelve a crear `publicadas/valora1.json`, con sus 345 bytes.

```bash
cd ~/dam/si/valora
rm publicadas/valora1.json
tar -xzf copias/publicadas.tar.gz
ls -l publicadas
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `tar -xzf` extrae en la carpeta en la que se está, y la copia guarda la carpeta `publicadas` con los dos archivos: vuelve `valora1.json`, y `valora2.json` se escribe encima con la misma copia. Restaurar una instantánea habría deshecho todo lo hecho desde que se tomó. *(En la guía: [valora, semana 12](../proyectos/valora/guia.md#semana-12--romper-recuperar-y-cerrar-el-documento).)*

**25.** Son cosas del servidor valora al terminar la semana 12. Une cada una con lo que hay que saber de ella.

| | Dónde está | | Qué hay que saber |
|---|---|---|---|
| 1 | `/etc/default/grub`, en la máquina | a | La copia de seguridad de verdad de los archivos, fuera del disco de la máquina |
| 2 | `/etc/netplan/60-hostonly.yaml`, en la máquina | b | El puerto en el que escucha el servidor web |
| 3 | `~/dam/si/valora/copias/publicadas.tar.gz`, en Ubuntu (WSL) | c | Lo que da a `enp0s8` su IP en cada arranque |
| 4 | La instantánea `Antes de romper`, en VirtualBox | d | El estado de la máquina justo antes de quitar `grub.cfg`, para volver a él |
| | | e | Lo que se cambia para volver a ver el menú de GRUB |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* La configuración de GRUB se cambia en `/etc/default/grub` y se aplica con `sudo update-grub`; el archivo de netplan se queda, y la IP vuelve en cada arranque. El puerto no está en ningún archivo: es el número de la orden `python3 -m http.server`. *(En la guía: [valora, «Lista final de comprobaciones»](../proyectos/valora/guia.md#lista-final-de-comprobaciones) y [semana 12](../proyectos/valora/guia.md#semana-12--romper-recuperar-y-cerrar-el-documento).)*
