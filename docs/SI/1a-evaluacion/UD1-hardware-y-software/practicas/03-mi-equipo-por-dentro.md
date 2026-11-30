# SI · Práctica guiada · Mi equipo por dentro

## Introducción
Antes de comprar, ampliar o reparar un ordenador hay que saber qué tiene dentro: qué procesador, cuánta memoria y de qué tipo, qué disco, qué se le puede añadir. Esta práctica lo averigua **sin abrir el equipo**, con las herramientas del sistema operativo, sobre tu propio ordenador, y lo añade a la ficha de la práctica [Hardware y software del equipo](01-hardware-y-software-del-equipo.md): lo que ya está en ella no se vuelve a apuntar, solo se le suma el detalle. Después lo compara con el hardware de la máquina virtual de la práctica [Ubuntu Server en una máquina virtual](../../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md) y conecta un periférico, el móvil, para ver cómo lo reconocen Windows y Linux.

Es la **UD1 · Sistemas informáticos. Hardware y software**: componentes, memorias, periféricos y seguridad, en un equipo real.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **lo que se mira en el equipo lo miras tú**, y los datos de la ficha son **los de tu ordenador**. El objetivo es que lo que hagas **cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué significa cada dato** de tu equipo.

**El objetivo es entender cada paso:** es lo que necesitas para responder el [cuestionario C1](../../cuestionarios/C1.md) y preparar los exámenes.

---

## Las herramientas

| Herramienta | Qué es | Pasos |
|---|---|---|
| **Las herramientas de Windows** | **Task Manager** (*Administrador de tareas*), **System Information** (*Información del sistema*, `msinfo32`), **Device Manager** (*Administrador de dispositivos*) y el terminal | 1, 2, 3 y 5 |
| **La máquina virtual `ubuntu-arranque`** | La de la práctica [Ubuntu Server en una máquina virtual](../../UD2-sistemas-operativos-instalacion/practicas/02-ubuntu-server-en-una-maquina-virtual.md), en VirtualBox | 4 y 6 |
| **Tu móvil y su cable USB** (*Universal Serial Bus*) | El periférico. Sirve Android o iPhone; el cable tiene que ser de datos (el de la caja del móvil lo es) | 5 y 6 |
| **`ficha.md`** | La ficha de tu equipo de la práctica [Hardware y software del equipo](01-hardware-y-software-del-equipo.md), en `C:\dam\si\hardware-y-software`. En el paso 0 se le añade un apartado para el detalle | Todos |

Cada herramienta, con qué dato muestra, está en el [apartado 7 de los apuntes](../apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo).

En esta práctica **solo se mira**: no se cambia ninguna opción de Windows, del firmware ni de los dispositivos, y no se abre el ordenador.

La guía está probada con **Windows 11** y **VirtualBox 7.2**, los dos en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español.

## Qué se trabaja

| Qué | Pasos |
|---|---|
| El procesador y la memoria de un equipo real, y qué significa cada dato | 1 |
| La placa base, el firmware y los discos | 2 |
| La gráfica, la red y los dispositivos con su driver | 3 |
| El hardware de una máquina virtual, comparado con el real | 4 |
| Un periférico USB: cómo cambia el dispositivo y el driver según su modo, en Windows y en Linux | 5 y 6 |
| Qué se puede ampliar en un equipo y cómo se manipula con seguridad | 7 |

**Los pasos se hacen en orden.**

---

## Paso 0 · Ampliar la ficha

**Qué se consigue.** La ficha de tu equipo, `ficha.md`, con un apartado nuevo para el detalle, vacío, para rellenarlo en los pasos siguientes.

**Lo que hay que saber.**

- La ficha ya tiene el equipo, el procesador (modelo, frecuencia, núcleos, procesadores lógicos y caché), la RAM (capacidad y velocidad), el disco (modelo, tipo y capacidad), los periféricos, los drivers y el software. Esos datos no se vuelven a apuntar.
- El apartado nuevo recoge, para cada componente, **lo que hace falta para ampliarlo o repararlo** y la herramienta con la que se ha visto: así se puede comprobar después cada dato.
- Teoría: [apuntes, apartado 7 · Ver el hardware de un equipo](../apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo).

**Qué hay que hacer.** Abre en VS Code la carpeta `C:\dam\si\hardware-y-software` (*File > Open Folder…*) y, en `ficha.md`, añade al final:

```markdown
## El equipo por dentro

| Componente | Detalle | Dónde lo he visto |
|---|---|---|
| Procesador | | |
| Memoria RAM | | |
| Placa base | | |
| Firmware | | |
| Disco | | |
| Gráfica | | |
| Red | | |

## La máquina virtual

## El móvil como periférico

## Qué se le puede ampliar
```

**Comprueba que…** `ficha.md` tiene lo de la práctica anterior y, al final, el apartado **El equipo por dentro** con la tabla vacía.

---

## Paso 1 · El procesador y la memoria

**Qué se consigue.** El detalle del procesador y de la memoria de tu equipo, y saber qué significa cada dato.

**Lo que hay que saber.**

- De un procesador importan su arquitectura, sus **núcleos** e **hilos**, su **frecuencia** y su **caché**. Si los procesadores lógicos son el doble que los núcleos, cada núcleo lleva dos hilos.
- La RAM (*Random Access Memory*, memoria de acceso aleatorio) es **DDR4** (*Double Data Rate*, doble tasa de datos) o **DDR5**, en módulos **DIMM** (*Dual In-line Memory Module*; sobremesa) o **SO-DIMM** (*Small Outline DIMM*, portátil), y en muchos portátiles va **soldada**.
- **DDR** hace dos transferencias por ciclo: los **MT/s** (*megatransferencias por segundo*) son el doble de los MHz del reloj.
- Teoría: [apuntes, apartado 2 · El procesador en detalle](../apuntes-el-equipo-por-dentro.md#2-el-procesador-en-detalle) y [apartado 3 · La memoria RAM en detalle](../apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle).

**Qué hay que hacer.**

1. Abre el **Task Manager** (*Administrador de tareas*): `Ctrl + Mayús + Esc`. Ve a la pestaña **Performance** (*Rendimiento*), el segundo icono de la izquierda.
2. Pulsa **CPU** (*Central Processing Unit*, unidad central de proceso). El modelo, la frecuencia, los núcleos, los procesadores lógicos y la caché ya están en la ficha. Abajo, apunta lo que falta:
   - **Sockets** (*Sockets*): cuántos procesadores físicos tiene la placa, casi siempre 1;
   - **Virtualization** (*Virtualización*): `Enabled` (*Habilitado*), como se comprobó para la máquina virtual.
3. Pulsa **Memory** (*Memoria*). La capacidad y la velocidad ya están en la ficha. Abajo, apunta:
   - **Slots used** (*Ranuras usadas*), por ejemplo `2 of 2` (*2 de 2*): cuántos módulos hay y cuántas ranuras tiene la placa;
   - **Form factor** (*Factor de forma*): `DIMM` en un sobremesa, `SODIMM` en un portátil. Si no sale, o sale `Row of chips`, la memoria va **soldada** a la placa.
4. Para saber el **tipo y la referencia** de cada módulo, abre el terminal (clic derecho en Inicio → **Terminal**) y escribe:

   ```powershell
   Get-CimInstance Win32_PhysicalMemory | Format-Table Manufacturer, PartNumber, Speed, Capacity
   ```

   Sale una línea por módulo: fabricante, referencia (*PartNumber*), velocidad y capacidad en bytes (8589934592 bytes son 8 GB). Busca la referencia en internet: la ficha del fabricante dice si es **DDR4 o DDR5** y su **latencia CL** (*CAS Latency*, la latencia en ciclos).
5. Rellena las filas **Procesador** y **Memoria RAM** de **El equipo por dentro**. En «Detalle», escribe los datos y, para el procesador, **cuántos hilos por núcleo** lleva.

**Comprueba que…**

- en **El equipo por dentro** están los sockets, la virtualización y los hilos por núcleo del procesador, y sabes explicar la diferencia entre núcleo y procesador lógico;
- en **El equipo por dentro** están el tipo (DDR4 o DDR5), los módulos, las ranuras y el factor de forma de la memoria, y sabes calcular a cuántos MHz va su reloj con la velocidad que ya estaba en la ficha ([apuntes, apartado 3](../apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle)).

**Si falla…**

- *En `PartNumber` sale vacío o un texto genérico*: algunos fabricantes no lo rellenan, sobre todo con la memoria soldada. Apunta lo que sale en el Administrador de tareas y busca la ficha del modelo del portátil en la web de su fabricante: dice el tipo de memoria.
- *El Administrador de tareas se abre pequeño, sin pestañas*: pulsa **More details** (*Más detalles*).

---

## Paso 2 · La placa base, el firmware y los discos

**Qué se consigue.** La placa base, el firmware y por dónde se conecta el disco.

**Lo que hay que saber.**

- La placa base tiene un **factor de forma** (ATX [*Advanced Technology eXtended*], Micro-ATX, Mini-ITX) que dice su tamaño y cuántas ranuras tiene.
- El **firmware** (UEFI [*Unified Extensible Firmware Interface*] en los equipos actuales) está en una memoria de la placa.
- Un SSD (*Solid State Drive*, unidad de estado sólido) **SATA** (*Serial ATA*) llega a unos 550 MB/s; uno **NVMe** (*Non-Volatile Memory Express*), en formato M.2 por PCI Express (*Peripheral Component Interconnect Express*), a varios GB/s.
- Teoría: [apuntes, apartado 1 · Caja, fuente y placa](../apuntes-el-equipo-por-dentro.md#1-caja-fuente-y-placa-que-todo-encaje) y [apartado 4 · El almacenamiento en detalle](../apuntes-el-equipo-por-dentro.md#4-el-almacenamiento-en-detalle).

**Qué hay que hacer.**

1. Pulsa `Windows + R`, escribe `msinfo32` e **Intro**. En **System Summary** (*Resumen del sistema*), apunta:
   - **BaseBoard Manufacturer** y **BaseBoard Product** (*Fabricante* y *Producto de placa base*): la placa;
   - **BIOS Version/Date** (*Versión y fecha de BIOS*; BIOS es *Basic Input/Output System*, sistema básico de entrada y salida) y **BIOS Mode** (*Modo de BIOS*): el firmware y si arranca con UEFI;
   - **Installed Physical Memory (RAM)** (*Memoria física instalada*): tiene que coincidir con la capacidad que ya está en la ficha.
2. Mira en la fila **Almacenamiento** de la ficha el tipo del disco: `SSD (NVMe)` va por **NVMe**, en una ranura M.2; `SSD` o `HDD`, por **SATA**.
3. Busca en internet el modelo de la placa (o, en un portátil, el del equipo) y abre su **ficha técnica** o su manual en la web del fabricante. Apunta su **factor de forma** (en un sobremesa) y cuántas **ranuras de RAM** y **ranuras M.2** tiene.
4. Rellena las filas **Placa base**, **Firmware** y **Disco** de **El equipo por dentro**: en **Disco**, si va por SATA o por NVMe y las ranuras M.2 de la placa.

**Comprueba que…**

- en **El equipo por dentro** están el fabricante y modelo de la placa, la versión del firmware y su modo (UEFI), y si el disco va por SATA o por NVMe;
- sabes decir qué diferencia hay entre SATA y NVMe ([apuntes, apartado 4](../apuntes-el-equipo-por-dentro.md#4-el-almacenamiento-en-detalle)).

**Si falla…**

- *En `BaseBoard Product` sale «Not Available» o un código*: es habitual en portátiles. Usa el modelo del equipo (`System Model`) para buscar su ficha.

---

## Paso 3 · La gráfica, la red y los dispositivos

**Qué se consigue.** La gráfica, con su driver, y la MAC de las tarjetas de red.

**Lo que hay que saber.**

- La gráfica puede ser **integrada** en el procesador o **dedicada**, con su propia memoria.
- La tarjeta de red tiene una dirección física fija, la **MAC** (*Media Access Control*, la dirección física de la tarjeta): 48 bits escritos como 12 cifras hexadecimales.
- Cada dispositivo funciona con su **driver**, que se ve en el Administrador de dispositivos, como el de la Wi-Fi en la práctica anterior.
- Teoría: [apuntes, apartado 5 · Tarjetas de expansión](../apuntes-el-equipo-por-dentro.md#5-tarjetas-de-expansión) y [apartado 6 · Periféricos y conectores](../apuntes-el-equipo-por-dentro.md#6-periféricos-y-conectores).

**Qué hay que hacer.**

1. En el Administrador de tareas, pestaña **Performance** (*Rendimiento*), pulsa **GPU 0** (*Graphics Processing Unit*, procesador gráfico). Arriba a la derecha está el modelo. Si sale **Dedicated GPU memory** (*Memoria de GPU dedicada*) con varios GB, es una gráfica **dedicada**; si solo tiene **Shared GPU memory** (*Memoria de GPU compartida*), es **integrada** en el procesador. Si hay una *GPU 1*, el equipo tiene las dos.
2. Abre el terminal y escribe:

   ```
   ipconfig /all
   ```

   Busca el adaptador **Wi-Fi** y, si lo tiene, el **Ethernet**. En cada uno, **Description** (*Descripción*) es el modelo de la tarjeta y **Physical Address** (*Dirección física*), su **MAC**. Apunta las dos tarjetas en la fila **Red**.
3. Abre el **Device Manager** (*Administrador de dispositivos*), como para el driver de la Wi-Fi: clic derecho en Inicio. Despliega **Display adapters** (*Adaptadores de pantalla*), haz doble clic en la gráfica → pestaña **Driver** (*Controlador*) y apunta el **proveedor** y la **versión** del driver. Cierra con **Cancel** (*Cancelar*), sin pulsar ningún botón de la pestaña.
4. Rellena las filas **Gráfica** y **Red** de **El equipo por dentro**, y en «Dónde lo he visto» la herramienta de cada dato.

**Comprueba que…**

- en **El equipo por dentro** están la gráfica, si es integrada o dedicada, y su driver, y las tarjetas de red con su MAC;
- sabes explicar qué es la MAC y cuántos bits tiene.

**Si falla…**

- *Ves `Media disconnected` en el adaptador Ethernet*: no tiene cable conectado. La MAC se ve igual.
- *Hay varios adaptadores que no conoces* (*Bluetooth*, *Hyper-V*, *VirtualBox Host-Only*…): son tarjetas de red virtuales, creadas por programas. Apunta solo las físicas: Wi-Fi y Ethernet.

---

## Paso 4 · El mismo inventario en la máquina virtual

**Qué se consigue.** Ver el hardware de la máquina `ubuntu-arranque` con las órdenes de Linux y compararlo con el real.

**Lo que hay que saber.**

- Linux muestra el hardware con `lscpu` (procesador), `free` (memoria), `lsblk` (discos), `lspci` (lo conectado al bus PCI), e `ip -br link` e `ip -br addr` (la MAC y la IP [*Internet Protocol*, la dirección en la red] de cada tarjeta de red).
- Una máquina virtual usa el **procesador real**, pero el resto de su hardware lo crea el hipervisor: discos, gráfica y red virtuales.
- Teoría: [apuntes, apartado 7 · Ver el hardware de un equipo](../apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo).

**Qué hay que hacer.** Arranca la máquina `ubuntu-arranque` (desde **Current State**) y entra. Escribe estas órdenes, una a una:

1. **El procesador:**

   ```bash
   lscpu
   ```

   Mira **Architecture** (`x86_64`), **Model name** (el modelo: ¡es el de tu procesador real!), **CPU(s)** (los procesadores que tiene la máquina: 2, los que le diste en VirtualBox), **Thread(s) per core**, **Hypervisor vendor** (`KVM`: Linux sabe que está en una máquina virtual) y las cachés.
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

   El chipset (`440FX`, `PIIX3`), la gráfica (`VMware SVGA II`), la red (`82540EM`), los controladores IDE (*Integrated Drive Electronics*, la interfaz de disco antigua) y SATA, los de USB y uno propio de VirtualBox.
4. **La red:**

   ```bash
   ip -br link
   ip -br addr
   ```

   `ip -br link` muestra la **MAC** de cada tarjeta: la de `enp0s3` empieza por `08:00:27`, el fabricante VirtualBox. `ip -br addr` muestra su **IP**, por ejemplo `10.0.2.15/24`. `lo` no es una tarjeta: es la conexión de la máquina consigo misma, y se ignora.
5. Completa el apartado **La máquina virtual** de la ficha con una tabla que compare las dos:

   ```markdown
   | Componente | Equipo real | Máquina virtual |
   |---|---|---|
   | Procesador | | |
   | Núcleos o procesadores | | |
   | Memoria | | |
   | Disco | | |
   | Gráfica | | |
   | Red | | |
   ```

   En la fila **Red**, la MAC y la IP de la máquina, las del punto 4, no coinciden con las de `ipconfig`: son dos tarjetas distintas. Qué es cada dato y dónde se mira, en la ampliación [Las tarjetas de red con una máquina virtual](../apuntes-tarjetas-de-red.md).

**Comprueba que…**

- la tabla de la ficha compara los seis componentes del equipo real y de la máquina virtual;
- sabes explicar qué componente es el mismo en los dos (el modelo del procesador) y por qué los demás son distintos ([apuntes, apartado 7](../apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo)).

**Si falla…**

- *`lsblk` no conoce alguna de las columnas*: escribe `lsblk -d` sin el resto; sale el tamaño. El modelo se ve con `lsblk -d -o NAME,MODEL`.

---

## Paso 5 · El móvil en Windows

**Qué se consigue.** Ver que un mismo periférico, el móvil, es para Windows un dispositivo distinto, con otro driver, según el modo USB que se elija.

**Lo que hay que saber.**

- Conectado por USB, **el móvil decide qué tipo de dispositivo es**, según el modo que se elija en su pantalla.
- Para el ordenador, cada modo es un dispositivo distinto, con su propio driver: ninguno (solo carga), un dispositivo portátil (MTP, *Media Transfer Protocol*, el protocolo de transferencia de archivos multimedia) o una tarjeta de red (compartir conexión).
- Teoría: [apuntes, «El móvil como periférico»](../apuntes-el-equipo-por-dentro.md#el-móvil-como-periférico).

**Qué hay que hacer.** Conecta el móvil al ordenador con su cable USB y desbloquéalo. Abre el **Device Manager** (*Administrador de dispositivos*) y déjalo a la vista.

1. **Solo carga.** En Android, despliega las notificaciones y pulsa la de **USB** (algo como *Cargando este dispositivo por USB*). Elige **Sin transferencia de datos** (o *Solo carga*). En el Administrador de dispositivos no aparece nada nuevo: el móvil solo toma corriente.
2. **Transferencia de archivos.** Elige **Transferencia de archivos** (*File transfer*, MTP). Aparece en **Portable Devices** (*Dispositivos portátiles*) con el nombre del móvil. Haz doble clic → pestaña **Driver** (*Controlador*) y apunta el **proveedor** del driver. Abre el **Explorador de archivos**: el móvil sale en *Este equipo* y se ven sus carpetas, pero sin letra de unidad: no es un disco.
3. **Compartir conexión.** Elige **Compartir conexión por USB** (*USB tethering*; en algunos móviles está en *Ajustes → Red → Zona Wi-Fi/compartir conexión*). Ahora aparece en **Network adapters** (*Adaptadores de red*), con un nombre como *Remote NDIS based Internet Sharing Device* (NDIS es *Network Driver Interface Specification*): para Windows, el móvil es una tarjeta de red. Desactívalo después.
4. **Con un iPhone:** al conectarlo, en el iPhone pulsa **Confiar** (*Trust*) y escribe el código. Aparece en **Portable Devices** como *Apple iPhone*. Haz el punto 2 y, en lugar del punto 3, apunta solo que en un iPhone el modo no se elige en una notificación.
5. En el apartado **El móvil como periférico** de la ficha, apunta en una tabla, para cada modo: dónde aparece en el Administrador de dispositivos y con qué nombre.

**Comprueba que…**

- la ficha tiene, para cada modo que has probado, dónde aparece el móvil en el Administrador de dispositivos;
- sabes explicar por qué el mismo móvil aparece como dispositivos distintos y qué tiene que ver con los drivers ([apuntes, apartado 6](../apuntes-el-equipo-por-dentro.md#el-móvil-como-periférico)).

**Si falla…**

- *No sale la notificación de USB, o no aparece nada en ningún modo*: el cable solo sirve para cargar. Prueba con el de la caja del móvil, u otro de datos.
- *Al elegir transferencia de archivos, el Explorador no muestra carpetas*: desbloquea el móvil; con la pantalla bloqueada no deja ver sus archivos.

---

## Paso 6 · El móvil en la máquina virtual

**Qué se consigue.** Pasar el móvil a la máquina virtual y ver cómo lo reconoce Linux.

**Lo que hay que saber.**

- VirtualBox puede **pasar** un dispositivo USB del ordenador a la máquina virtual: mientras lo tiene la máquina, Windows deja de verlo.
- `lsusb` muestra los dispositivos USB con dos números: el del **fabricante** y el del **producto**; `dmesg`, lo que vio el kernel al conectarlo.
- Teoría: [apuntes, «El móvil como periférico»](../apuntes-el-equipo-por-dentro.md#el-móvil-como-periférico) y [apartado 7 · Ver el hardware de un equipo](../apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo).

**Qué hay que hacer.**

1. En el móvil, elige **Transferencia de archivos**. Con la máquina `ubuntu-arranque` encendida y dentro de ella, mira primero qué USB tiene:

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

   `lsusb` muestra una línea nueva: el fabricante y el móvil, con dos números, por ejemplo `ID 18d1:4ee1`. El primero identifica al **fabricante** y el segundo, al **producto** (en este modo). `dmesg` muestra lo que vio el kernel al conectarlo: `New USB device found`, el fabricante (*Manufacturer*), el producto (*Product*) y la velocidad.
4. Con un **Android**, cambia el modo a **Compartir conexión por USB** (el móvil se desconecta y se vuelve a conectar solo) y repite:

   ```bash
   lsusb
   ip -br link
   ```

   El número de producto de `lsusb` ha cambiado, y `ip -br link` muestra una **tarjeta de red nueva** (con un nombre como `usb0` o `enx…`): Linux también lo ve ahora como una tarjeta de red. Vuelve a dejar el móvil en **Sin transferencia de datos**.
5. **Devuelve el móvil a Windows:** **Devices → USB** y desmarca el móvil.
6. Apunta en la ficha la línea de `lsusb` de cada modo y la tarjeta de red nueva.

**Comprueba que…**

- la ficha tiene la línea de `lsusb` del móvil y lo que mostró `dmesg` al conectarlo;
- con un Android, en la ficha están los dos números de `lsusb` de cada modo y la tarjeta de red de `ip -br link`, y sabes explicar por qué cambia el número de producto;
- el móvil ha vuelto a Windows.

**Si falla…**

- *En **Devices → USB** no sale el móvil, o sale en gris*: en **Settings → USB** (*Configuración → USB*) de la máquina tiene que estar marcado **Enable USB Controller** (*Habilitar controlador USB*). Apaga la máquina para cambiarlo.
- *Sale `Failed to attach the USB device`*: otro programa de Windows está usando el móvil (el Explorador de archivos, un programa del fabricante). Ciérralos y repite.
- *Sigue saliendo `Failed to attach the USB device`, aunque el Explorador esté cerrado*: Windows ya tiene el móvil con su driver y no lo suelta. Apaga la máquina; con el móvil conectado en **Transferencia de archivos**, en **Settings → USB** marca **Enable USB Controller**, elige **USB 3.0 (xHCI)** (si no va, **USB 2.0**), pulsa el icono del enchufe con **+** (*Add new USB filter…*) y elige el móvil. Desconecta el móvil, arranca la máquina y vuelve a conectarlo: entra directamente en ella.
- *En **Compartir conexión** el móvil ya no entra en la máquina*: al cambiar de modo cambia el número de producto. Edita el filtro (doble clic) y vacía **Product ID**, dejando solo **Vendor ID**.
- *`lsusb: command not found`*: instálalo con `sudo apt install usbutils`.

---

## Paso 7 · Qué se puede ampliar, y cómo se haría con seguridad

**Qué se consigue.** Decidir, con la ficha, qué se le podría ampliar a tu equipo y escribir cómo se haría con seguridad, **sin abrirlo**.

**Lo que hay que saber.**

- Antes de abrir un equipo se **apaga y se desconecta**, y se descarga la **electricidad estática** (pulsera antiestática o tocar el chasis).
- Los componentes se cogen **por los bordes**, se guardan en su bolsa antiestática y **no se fuerzan**.
- Teoría: [apuntes, apartado 8 · Mantenimiento y seguridad al manipular un equipo](../apuntes-el-equipo-por-dentro.md#8-mantenimiento-y-seguridad-al-manipular-un-equipo).

**Qué hay que hacer.**

1. Con lo apuntado en los pasos 1 y 2, responde en el apartado **Qué se le puede ampliar** de la ficha:
   - **Memoria:** ¿hay ranuras libres? ¿De qué tipo tendría que ser el módulo nuevo (DDR4 o DDR5, DIMM o SO-DIMM) y a qué velocidad? Si va soldada, no se puede ampliar.
   - **Disco:** ¿hay una ranura M.2 libre o una bahía para un disco SATA?
   - **Gráfica** (en un sobremesa): ¿hay una ranura PCIe (*PCI Express*) x16 libre? ¿Tiene la fuente el conector de 6 u 8 pines?
2. Elige **una** de esas ampliaciones (si tu equipo no admite ninguna, la de la RAM) y escribe, en orden, los pasos para hacerla **con seguridad**, desde apagar el equipo hasta comprobar que el sistema la reconoce. Usa el [apartado 8 de los apuntes](../apuntes-el-equipo-por-dentro.md#8-mantenimiento-y-seguridad-al-manipular-un-equipo).
3. Escribe con qué herramienta y en qué dato de los pasos 1 o 2 comprobarías después que la ampliación funciona.

**Comprueba que…**

- la ficha dice qué se puede ampliar en tu equipo, con el tipo exacto de componente que admitiría;
- los pasos de la ampliación elegida empiezan por apagar y desconectar, incluyen descargarse de electricidad estática y coger el componente por los bordes, y terminan comprobando con una herramienta del sistema que funciona.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| En `PartNumber` sale vacío o un texto genérico | Algunos fabricantes no lo rellenan. Busca la ficha del modelo del equipo en la web de su fabricante (paso 1) |
| En `BaseBoard Product` sale «Not Available» o un código | Es habitual en portátiles. Usa el modelo del equipo (`System Model`) para buscar su ficha (paso 2) |
| Hay adaptadores de red que no conoces (*Bluetooth*, *Hyper-V*, *VirtualBox Host-Only*…) | Son tarjetas de red virtuales, creadas por programas. Apunta solo las físicas: Wi-Fi y Ethernet (paso 3) |
| `lsblk` no conoce alguna de las columnas | Escribe `lsblk -d -o NAME,MODEL` (paso 4) |
| El móvil no aparece al conectarlo, en ningún modo | El cable solo sirve para cargar. Usa uno de datos (paso 5) |
| El Explorador no muestra las carpetas del móvil | Desbloquea el móvil (paso 5) |
| En **Devices → USB** (*Dispositivos → USB*) no sale el móvil, o sale en gris | Marca **Enable USB Controller** (*Habilitar controlador USB*) en **Settings → USB** (*Configuración → USB*), con la máquina apagada (paso 6) |
| Sale `Failed to attach the USB device` | Otro programa de Windows está usando el móvil. Ciérralo y repite (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| La ficha tiene, del procesador, los sockets, la virtualización y los hilos por núcleo, y se sabe la diferencia entre núcleo y procesador lógico |  |
| La ficha tiene la memoria con su tipo, módulos, ranuras y factor de forma, y se sabe pasar de MT/s a MHz |  |
| La ficha tiene la placa, el firmware y si el disco va por SATA o por NVMe, y se sabe en qué se diferencian |  |
| La ficha tiene la gráfica (integrada o dedicada) con su driver |  |
| La ficha tiene las tarjetas de red con su MAC, y se sabe cuántos bits tiene una MAC |  |
| El hardware del equipo está comparado con el de la máquina virtual y se sabe por qué solo coincide el procesador |  |
| El móvil se ha visto en Windows en varios modos USB y se sabe por qué cada uno es un dispositivo distinto |  |
| El móvil se ha pasado a la máquina virtual, se ha visto con `lsusb` y `dmesg`, y se ha devuelto a Windows |  |
| Se sabe qué se le puede ampliar al equipo y los pasos para hacerlo con seguridad |  |

---

## Hazlo tú

Dos tareas cortas, sin pasos, para comprobar que se ha entendido la práctica. Cada una lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### 1 · La memoria, en GiB

Pasa a GiB la capacidad de cada módulo que dio `Get-CimInstance Win32_PhysicalMemory` en el paso 1 (está en bytes), súmalas y compara el total con **Installed Physical Memory (RAM)** (*Memoria física instalada*) de `msinfo32`. Apúntalo en la fila **Memoria RAM** de **El equipo por dentro**.

**Pista.** 1 GiB son 1024³ = 1 073 741 824 bytes ([sistemas de numeración, paso 8](02-sistemas-de-numeracion.md#paso-8--las-unidades-por-qué-500-gb-son-465-gib)). Windows escribe «GB», pero cuenta en GiB.

**Comprueba que…** la suma de los módulos coincide con lo que dice `msinfo32` en **Installed Physical Memory (RAM)**.

<details>
<summary>Solución</summary>

Por ejemplo, con dos módulos de `8589934592` bytes: 8 589 934 592 / 1 073 741 824 = **8 GiB** cada uno, **16 GiB** en total, y `msinfo32` dice `16.0 GB`. Se compara con **Installed Physical Memory** y no con **Total Physical Memory** (*Memoria física total*), que es algo menor porque descuenta la memoria que se reserva el hardware, como la gráfica integrada.

</details>

### 2 · Un pendrive

Conecta un pendrive y averigua, con las herramientas del paso 5, en qué grupo del Administrador de dispositivos aparece y si el Explorador de archivos le da letra de unidad. Apunta en el apartado **El móvil como periférico** de la ficha en qué se diferencia del móvil en **Transferencia de archivos**.

**Pista.** Es un periférico de almacenamiento ([apuntes, apartado 6](../apuntes-el-equipo-por-dentro.md#6-periféricos-y-conectores)): búscalo en **Disk drives** (*Unidades de disco*), el grupo donde el Administrador de dispositivos muestra el disco del equipo, como en el [paso 5 de Hardware y software del equipo](01-hardware-y-software-del-equipo.md#paso-5--los-drivers).

**Comprueba que…** la ficha dice dónde aparece el pendrive, con qué nombre, y por qué él tiene letra de unidad y el móvil no.

<details>
<summary>Solución</summary>

El pendrive aparece en **Disk drives** (*Unidades de disco*), junto al disco del equipo, con el nombre de su fabricante seguido de *USB Device*, y el Explorador le da una letra (`D:`, `E:`…) en *Este equipo*: para Windows es **un disco**, y lee y escribe directamente en su sistema de archivos. El móvil en transferencia de archivos aparece en **Portable Devices** y no tiene letra: Windows no ve su disco, sino que le pide los archivos con MTP, y es el móvil quien los entrega. Antes de desconectar el pendrive, se expulsa desde el Explorador (clic derecho → **Eject**, *Expulsar*).

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** El Administrador de tareas dice que la memoria va a **5600 MT/s**. ¿A cuántos MHz va su reloj? ¿Es DDR4 o DDR5?

<details>
<summary>Solución</summary>

Los MT/s son el doble de los MHz, porque la DDR hace dos transferencias por ciclo: 5600 / 2 = **2800 MHz**. Es **DDR5**: la DDR4 llega a 3200 MT/s ([apuntes, apartado 3](../apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle)).

</details>

**2.** En un portátil, **Form factor** dice `Row of chips` y **Slots used** no aparece. ¿Se le puede añadir memoria?

<details>
<summary>Solución</summary>

No: la memoria va **soldada** a la placa, sin ranuras. Para tener más memoria habría que cambiar de equipo, o elegir al comprarlo un modelo con más RAM.

</details>

**3.** `ipconfig /all` da la dirección física `A4-5E-60-12-34-56`. ¿Cuántas cifras hexadecimales tiene? ¿Cuántos bits y cuántos bytes son?

<details>
<summary>Solución</summary>

12 cifras hexadecimales; cada una son 4 bits: 12 × 4 = **48 bits**, que son **6 bytes** (uno por cada pareja de cifras).

</details>
