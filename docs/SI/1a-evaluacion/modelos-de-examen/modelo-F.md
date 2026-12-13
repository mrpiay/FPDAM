# SI · Modelo de examen del F

Las soluciones, con su explicación: [soluciones del modelo de examen del F](modelo-F-solucion.md).

- El examen final tiene dos pruebas, las dos en clase y de la mitad de la nota cada una: la **prueba práctica**, en el ordenador, y la **prueba en papel**. La nota del F es la media de las dos.
- En el examen real, la prueba práctica no tiene solución previa: amplía o cambia el servidor [valora](../proyectos/valora/guia.md), tal como queda en la semana 12, con algo nuevo. Este modelo de examen le añade una versión de pruebas, servida en otro puerto.

## Prueba práctica

- **Duración:** 50 minutos, en el ordenador.
- Se parte del servidor valora tal como queda en la semana 12: la máquina `valora-servidor`, con la instantánea `Terminado`, los dos JSON en `~/dam/si/valora/publicadas`, la copia `~/dam/si/valora/copias/publicadas.tar.gz` y la red con los dos adaptadores; y, en Ubuntu (WSL), la carpeta `~/dam/si/valora`, con el documento `docs/instalacion-servidor.md`. La IP del servidor es la de cada equipo: aquí se escribe `192.168.56.101`.
- Al terminar, se hacen las cinco comprobaciones de abajo, en orden. Cada una que sale bien vale 2 puntos.

### Lo que hay que hacer

Una **versión de pruebas** de la 3ª evaluación: antes de publicar sus valoraciones, el servidor las sirve aparte, desde la carpeta `~/dam/si/valora/pruebas` y en el puerto **8081**, mientras sigue sirviendo lo publicado en el 8000. Así se comprueban desde Windows sin tocar lo publicado.

- Antes de tocar nada, con la máquina apagada, la instantánea `Antes del final`, con la descripción `Examen final: servidor terminado, antes de la versión de pruebas`.
- En el servidor, `~/dam/si/valora/pruebas/valora3.json`, con las tres primeras valoraciones de `valora2.json`, sin teclearlas, y el mismo formato que los publicados: `[`, una línea por valoración, la última sin coma, y `]`.
- Una copia comprimida de la carpeta `pruebas`, en `~/dam/si/valora/copias/pruebas.tar.gz`.
- Los dos servidores web en marcha a la vez, desde el mismo terminal y en segundo plano: el de `publicadas` en el puerto 8000 y el de `pruebas` en el 8081. Cuando se ha comprobado desde el navegador de Windows, el de pruebas se para con `kill`, y el del 8000 sigue en marcha.
- En Ubuntu (WSL), en `docs/instalacion-servidor.md`, un apartado nuevo, **11. La versión de pruebas**: la carpeta y el archivo, el puerto, cómo se arranca y cómo se para, la copia y la instantánea, cada cosa con su porqué.

### Comprobaciones

| Nº | Qué se hace | Qué tiene que salir |
|---|---|---|
| 1 | Se abre la pestaña **Snapshots** de `valora-servidor` | La instantánea `Antes del final`, con su descripción, debajo de `Terminado`, y **Current State** colgando de ella |
| 2 | En el servidor, en `~/dam/si/valora`: `cat pruebas/valora3.json`, `ls -l pruebas`, `grep -c nota pruebas/valora3.json`, `tar -tzf copias/pruebas.tar.gz` y `ls publicadas` | Las cinco líneas: `[`, `{ "id": 1, "nota": 5 },`, `{ "id": 2, "nota": 4 },`, `{ "id": 3, "nota": 5 }` y `]`; `valora3.json` de `81` bytes; `3`; `pruebas/` y `pruebas/valora3.json`; y en `publicadas`, solo `valora1.json` y `valora2.json` |
| 3 | Con los dos servidores en marcha, en el servidor, `ps -o pid,stat,cmd`; en el navegador de Windows, `http://192.168.56.101:8000/valora1.json`, `http://192.168.56.101:8000/valora3.json`, `http://192.168.56.101:8081/valora3.json` y `http://192.168.56.101:8081/` | Dos líneas `python3 -m http.server`, una con `8000` y otra con `8081`, cada una con su PID y en `S`. En el navegador: `valora1.json`; un error 404; las tres valoraciones de pruebas; y la lista de la carpeta, solo con `valora3.json`. En el terminal del servidor, una línea por petición, con `192.168.56.1` y `200`, menos la de `valora3.json` en el 8000, con `404` |
| 4 | En el servidor, `kill` con el PID del 8081 y otra vez `ps -o pid,stat,cmd`; en el navegador, otra vez `http://192.168.56.101:8081/valora3.json` y `http://192.168.56.101:8000/valora1.json` | Solo queda la línea del 8000. El 8081 ya no carga, y `valora1.json` sigue saliendo, con su línea `200` en el terminal |
| 5 | En Ubuntu (WSL), se abre `~/dam/si/valora/docs/instalacion-servidor.md` | El apartado 11 tiene la carpeta y el archivo, el puerto 8081, cómo se arranca (`&`) y cómo se para (`kill` con el PID), la copia y la instantánea, cada una con su porqué |

## Prueba en papel

- **Duración:** 1 hora y 30 minutos.
- **Contexto:** las preguntas son sobre las actividades de la UD1, de la UD2 y de la introducción a la terminal, y sobre [valora](../proyectos/valora/guia.md), el servidor de las valoraciones: una máquina virtual de VirtualBox, `valora-servidor`, con Ubuntu Server, que sirve los JSON de `~/dam/si/valora/publicadas` con `python3 -m http.server 8000` al navegador de Windows por la red solo-anfitrión, y la carpeta `~/dam/si/valora` de Ubuntu (WSL), con la ficha, el documento de instalación y la copia de seguridad.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan. La letra de cada pareja se escribe en la línea de debajo de la tabla.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae la orden, la salida, el ajuste o el fragmento de documento al que se refiere. No hay que escribir código ni órdenes.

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**2.** Esta orden de A31 usa una ruta relativa, porque no empieza por `/`: solo funciona si el terminal está en la carpeta personal.

```bash
cd ~/dam/si/terminal/proyecto/docs
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** Esta orden de A31 da `4`: `-i` busca «vigo» sin distinguir mayúsculas, y `wc -l` cuenta las líneas que le llegan por la tubería.

```bash
grep -i vigo ciudades.txt | wc -l
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**4.** En la semana 2 de valora, antes de `rm -r restaurado` se mira con `ls` qué hay dentro. Si se borra algo por error, se recupera de la papelera.

```bash
cd ..
ls restaurado
rm -r restaurado
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**5.** En A13, `11010111` pasa a hexadecimal agrupando los bits de 4 en 4 desde la derecha: `1101` es `D` y `0111` es `7`, y queda `D7`.

```
| Hexadecimal: grupos de 4 | 1101 | 0111 |
|---|---|---|
| Cifra | D | 7 |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**7.** En esta suma de A13, con 8 bits, hay desbordamiento: se suman dos positivos y el resultado empieza por 1, negativo, porque 200 no cabe en 8 bits con signo.

```
   100    01100100
 + 100  + 01100100
 = 200    11001000   → empieza por 1: −56
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**8.** En el paso 5 de A12, al conectar un ratón USB, aparece solo en el Administrador de dispositivos, sin instalar nada, porque Windows ya trae su driver y lo instala solo: es el Plug and Play.

```
Mice and other pointing devices
    HID-compliant mouse
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**9.** En la ficha de A14, el disco de esta fila va por PCI Express, en una ranura M.2, y es mucho más rápido que un SSD SATA, que llega a unos 550 MB/s.

```markdown
| Disco | SSD (NVMe) de 512 GB, en una ranura M.2 | Administrador de tareas |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** Según esta fila de la tabla de A14, a este móvil se le puede añadir RAM, como a un sobremesa, porque la LPDDR va en ranuras.

```markdown
| Memoria RAM | 16 GB DDR4, 2 módulos SO-DIMM | 8 GB LPDDR5 |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**11.** En A15, con el móvil en **Transferencia de archivos**, aparece así en Windows y sin letra de unidad: Windows no ve su disco, sino que le pide los archivos con MTP.

```
Portable Devices
    (nombre del móvil)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**12.** En el paso 5 de A16, al salir de la configuración del firmware con esta opción se guardan los cambios hechos.

```
Exit → Discard Changes and Exit
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**13.** En A23, al cerrar la ventana de la máquina (**File → Close…**) salen tres opciones. Une cada opción, y la orden de Ubuntu de la última fila, con lo que hace.

| | Opción u orden | | Qué hace |
|---|---|---|---|
| 1 | **Save the machine state** | a | Como desenchufarla |
| 2 | **Send the shutdown signal** | b | Congela la máquina tal como está, como hibernar |
| 3 | **Power off the machine** | c | Reinicia la máquina desde el propio Ubuntu |
| 4 | `sudo reboot`, dentro de Ubuntu | d | Toma una instantánea de la máquina |
| | | e | Pide al sistema que se apague ordenadamente, como pulsar el botón de apagado |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**14.** En A22, si se escribe esta orden sin haber hecho antes `sudo apt update`, `apt` descarga primero por su cuenta la lista nueva de paquetes, así que el orden da igual.

```bash
sudo apt upgrade
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**15.** En el paso 7 de A23, dentro de esta `bash`, `uname -r` muestra un kernel distinto del de la máquina, porque se ha arrancado un sistema nuevo, como en una máquina virtual.

```bash
sudo unshare --pid --fork --mount-proc --uts bash
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**16.** En el servidor, en `~/dam/si/valora/publicadas`, si se repite el `wget` de la semana 9 de un archivo que ya está, el nuevo sustituye al anterior.

```bash
wget <dirección>valora1.json
ls
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**17.** En el modo de recuperación de A24, `passwd` da este error si antes no se ha escrito `mount -o remount,rw /`, porque el disco está en solo lectura.

```
passwd: Authentication token manipulation error
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**18.** En el paso 5 de A24, con la ISO puesta, elegir el DVD en el **Boot Manager** del firmware arranca la ISO una sola vez, sin cambiar el orden de arranque: sin la ISO, la máquina vuelve a arrancar desde el disco.

```
Ubuntu
UEFI VBOX HARDDISK …
UEFI VBOX CD-ROM …
UEFI PXEv4 (MAC:…)
UEFI PXEv6 (MAC:…)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**19.** En A26, `despues-del-punto.txt` se creó en el Escritorio después del punto de restauración. Al volver a `antes-de-aplicaciones` con `rstrui`, Restaurar sistema borra 7-Zip y también ese archivo.

```
Programas y controladores que se eliminarán:
7-Zip
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**21.** En el paso 3 de A27, en **Guided storage configuration**, se elige esta opción, que instala Ubuntu en el espacio libre sin tocar las particiones de Windows.

```
Use an entire disk
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**22.** En A27, `bcdedit` muestra este bloque. El **Windows Boot Manager**, en la partición EFI, es el equivalente de GRUB en Windows.

```
Windows Boot Manager
--------------------
path                    \EFI\Microsoft\Boot\bootmgfw.efi
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**23.** En el «Hazlo tú» de la semana 10, el servidor se arranca así. Desde Windows, `http://192.168.56.101:8000/valora2.json` sigue cargando, porque la IP del servidor es la misma.

```bash
cd ~/dam/si/valora/publicadas
python3 -m http.server 8080
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**24.** En el «Hazlo tú» de la semana 12, estas órdenes recuperan `valora1.json` en el servidor sin restaurar ninguna instantánea: `tar -xzf` vuelve a crear `publicadas/valora1.json`, con sus 345 bytes.

```bash
cd ~/dam/si/valora
rm publicadas/valora1.json
tar -xzf copias/publicadas.tar.gz
ls -l publicadas
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**25.** Son cosas del servidor valora al terminar la semana 12. Une cada una con lo que hay que saber de ella.

| | Dónde está | | Qué hay que saber |
|---|---|---|---|
| 1 | `/etc/default/grub`, en la máquina | a | La copia de seguridad de verdad de los archivos, fuera del disco de la máquina |
| 2 | `/etc/netplan/60-hostonly.yaml`, en la máquina | b | El puerto en el que escucha el servidor web |
| 3 | `~/dam/si/valora/copias/publicadas.tar.gz`, en Ubuntu (WSL) | c | Lo que da a `enp0s8` su IP en cada arranque |
| 4 | La instantánea `Antes de romper`, en VirtualBox | d | El estado de la máquina justo antes de quitar `grub.cfg`, para volver a él |
| | | e | Lo que se cambia para volver a ver el menú de GRUB |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____
