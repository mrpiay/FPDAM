# SI · A14 · Mi equipo por dentro

## Introducción
Antes de comprar, ampliar o reparar un ordenador hay que saber qué tiene dentro: qué procesador, cuánta memoria y de qué tipo, qué disco, qué se le puede añadir. Esta práctica lo averigua **sin abrir el equipo**, con las herramientas del sistema operativo, sobre tu propio ordenador, y lo añade a la ficha de la práctica [A12 · Hardware y software del equipo](A12-hardware-y-software-del-equipo.md): lo que ya está en ella no se vuelve a apuntar, solo se le suma el detalle. Después lo compara con el de tu móvil, que tiene las mismas partes que un ordenador, pero casi todas en un solo chip.

Es la **UD1 · Sistemas informáticos. Hardware y software**: componentes, memorias, periféricos y seguridad, en un equipo real. Esta misma ficha se usa en la UD2, en [A23 · Ubuntu Server en una máquina virtual](../../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md), para comparar el equipo con el hardware de una máquina virtual: guárdala.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **lo que se mira en el equipo lo miras tú**, y los datos de la ficha son **los de tu ordenador**. El objetivo es que lo que hagas **cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué significa cada dato** de tu equipo.

**El objetivo es entender cada paso:** es lo que necesitas para responder el [cuestionario C1](../C1.md) y preparar los exámenes.

---

## Las herramientas

| Herramienta | Qué es | Pasos |
|---|---|---|
| **Las herramientas de Windows** | **Task Manager** (*Administrador de tareas*), **System Information** (*Información del sistema*, `msinfo32`), **Device Manager** (*Administrador de dispositivos*) y el terminal | 1, 2, 3 y 4 |
| **Tu móvil** | Sus ajustes y la ficha técnica de su modelo, en la web del fabricante. Sirve Android o iPhone | 4 |
| **`ficha.md`** | La ficha de tu equipo de la práctica [A12 · Hardware y software del equipo](A12-hardware-y-software-del-equipo.md), en `C:\dam\si\hardware-y-software`. En el paso 0 se le añade un apartado para el detalle | Todos |

Cada herramienta, con qué dato muestra, está en el [apartado 7 de los apuntes](../apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo).

En esta práctica **solo se mira**: no se cambia ninguna opción de Windows, del firmware ni de los dispositivos, y no se abre el ordenador.

La guía está probada con **Windows 11** en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español.

## Qué se trabaja

| Qué | Pasos |
|---|---|
| El procesador y la memoria de un equipo real, y qué significa cada dato | 1 |
| La placa base, el firmware y los discos | 2 |
| La gráfica, la red y los dispositivos con su driver | 3 |
| El hardware del móvil (SoC, memoria unificada, almacenamiento, sensores y batería), comparado con el del ordenador | 4 |
| Qué se puede ampliar en un equipo y cómo se manipula con seguridad | 5 |

Cómo reconoce Windows un periférico, como el móvil conectado por USB, se ve en la actividad siguiente, [A15 · Periféricos](A15-perifericos.md).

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

## El móvil por dentro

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
   - **Virtualization** (*Virtualización*): `Enabled` (*Habilitado*): es lo que permitirá crear máquinas virtuales en la UD2.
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
- *Hay varios adaptadores que no conoces* (*Bluetooth*, *Hyper-V*, *vEthernet (WSL)*…): son tarjetas de red virtuales, creadas por programas. Apunta solo las físicas: Wi-Fi y Ethernet.

---

## Paso 4 · El móvil por dentro

**Qué se consigue.** El hardware de tu móvil al lado del de tu ordenador, y saber por qué un móvil, con las mismas partes, es tan distinto por dentro.

**Lo que hay que saber.**

- Un móvil sigue el mismo modelo que un ordenador, pero casi todo va en un solo chip, el **SoC** (*System on a Chip*, sistema en un chip): la CPU **ARM**, la GPU, el módem y otras unidades.
- Su RAM es **LPDDR** (*Low Power DDR*), soldada junto al SoC y compartida por la CPU y la GPU: la **memoria unificada**. Su almacenamiento es flash soldada, **UFS** (*Universal Flash Storage*) en Android y NVMe en el iPhone.
- Tiene muchos **sensores**, que son periféricos de entrada, y una **batería** cuya capacidad se da en **mAh**; para compararla con la de un portátil se pasa a **Wh**: Wh = mAh × V / 1000.
- Teoría: [apuntes, apartado 9 · El hardware de los dispositivos móviles](../apuntes-el-equipo-por-dentro.md#9-el-hardware-de-los-dispositivos-móviles).

**Qué hay que hacer.**

1. En el apartado **El móvil por dentro** de la ficha, añade esta tabla:

   ```markdown
   | Componente | Ordenador | Móvil |
   |---|---|---|
   | Modelo | | |
   | Procesador (chip) | | |
   | Arquitectura | | |
   | Gráfica | | |
   | Memoria RAM | | |
   | Almacenamiento | | |
   | Sensores | | |
   | Batería | | |
   | Refrigeración | | |
   ```

   La columna **Ordenador** se rellena con lo que ya está en la ficha; en **Batería**, en un sobremesa, escribe «no tiene: fuente de alimentación». En la columna **Móvil**, copia lo que ya tiene el apartado **El móvil** de la ficha, del «Hazlo tú» de A12; el resto se completa en los puntos siguientes.
2. En el móvil, abre los ajustes. En Android, **Ajustes → Información del teléfono**; en un iPhone, **Ajustes → General → Información**. Apunta el **modelo** exacto y lo que salga del procesador, la RAM y el almacenamiento.
3. Busca en internet la **ficha técnica** de ese modelo en la web de su fabricante. Apunta el **SoC** (por ejemplo, *Snapdragon 7s Gen 2* o *Apple A16*), sus núcleos, la **GPU**, el tipo de **RAM** (LPDDR4X, LPDDR5…), el tipo de **almacenamiento** (UFS 2.2, UFS 3.1…; en un iPhone, NVMe), la **batería** en mAh y la lista de **sensores**.
4. Pasa la batería del móvil a Wh, con 3,85 V si la ficha no da otra tensión, y escríbelo junto a los mAh.
5. Si tu ordenador es un portátil, abre el terminal (clic derecho en Inicio → **Terminal**) y escribe:

   ```powershell
   powercfg /batteryreport /output C:\dam\si\hardware-y-software\bateria.html
   ```

   Abre `bateria.html` en el navegador. En **Installed batteries** (*Baterías instaladas*), **DESIGN CAPACITY** es la capacidad original, en mWh (1000 mWh son 1 Wh), y **FULL CHARGE CAPACITY**, la que le queda. Apunta las dos en la fila **Batería**, columna **Ordenador**.
6. Mira el estado de la batería del móvil: en Android, **Ajustes → Batería**; en un iPhone, **Ajustes → Batería → Estado y carga**. Apúntalo si sale.
7. Debajo de la tabla, escribe tres diferencias entre los dos equipos y su motivo: qué se puede ampliar en cada uno, por qué el móvil no lleva ventilador y por qué usa ARM.

**Comprueba que…**

- la tabla tiene las dos columnas rellenas, con el SoC, el tipo de RAM y de almacenamiento del móvil, al menos tres sensores y su batería en mAh y en Wh;
- sabes explicar qué es un SoC y qué es la memoria unificada, y por qué no se le puede añadir RAM a un móvil ([apuntes, apartado 9](../apuntes-el-equipo-por-dentro.md#9-el-hardware-de-los-dispositivos-móviles)).

**Si falla…**

- *Los ajustes del móvil no dicen el procesador ni la RAM*: depende del fabricante. Salen en la ficha técnica del modelo, la del punto 3.
- *`powercfg` dice que no hay batería*: el equipo es un sobremesa. Escribe en la fila **Batería** que funciona con la fuente de alimentación.

---

## Paso 5 · Qué se puede ampliar, y cómo se haría con seguridad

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
| Hay adaptadores de red que no conoces (*Bluetooth*, *Hyper-V*, *vEthernet (WSL)*…) | Son tarjetas de red virtuales, creadas por programas. Apunta solo las físicas: Wi-Fi y Ethernet (paso 3) |
| Los ajustes del móvil no dicen el procesador ni la RAM | Búscalos en la ficha técnica del modelo, en la web del fabricante (paso 4) |
| `powercfg` dice que no hay batería | El equipo es un sobremesa: funciona con la fuente de alimentación (paso 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| La ficha tiene, del procesador, los sockets, la virtualización y los hilos por núcleo, y se sabe la diferencia entre núcleo y procesador lógico |  |
| La ficha tiene la memoria con su tipo, módulos, ranuras y factor de forma, y se sabe pasar de MT/s a MHz |  |
| La ficha tiene la placa, el firmware y si el disco va por SATA o por NVMe, y se sabe en qué se diferencian |  |
| La ficha tiene la gráfica (integrada o dedicada) con su driver |  |
| La ficha tiene las tarjetas de red con su MAC, y se sabe cuántos bits tiene una MAC |  |
| El hardware del móvil está comparado con el del ordenador, y se sabe qué es un SoC y la memoria unificada |  |
| La batería del móvil está en mAh y en Wh |  |
| Se sabe qué se le puede ampliar al equipo y los pasos para hacerlo con seguridad |  |

---

## Hazlo tú

Dos tareas cortas, sin pasos, para comprobar que se ha entendido la práctica. Cada una lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### 1 · La memoria, en GiB

Pasa a GiB la capacidad de cada módulo que dio `Get-CimInstance Win32_PhysicalMemory` en el paso 1 (está en bytes), súmalas y compara el total con **Installed Physical Memory (RAM)** (*Memoria física instalada*) de `msinfo32`. Apúntalo en la fila **Memoria RAM** de **El equipo por dentro**.

**Pista.** 1 GiB son 1024³ = 1 073 741 824 bytes ([sistemas de numeración, paso 8](A13-sistemas-de-numeracion.md#paso-8--las-unidades-por-qué-500-gb-son-465-gib)). Windows escribe «GB», pero cuenta en GiB.

**Comprueba que…** la suma de los módulos coincide con lo que dice `msinfo32` en **Installed Physical Memory (RAM)**.

<details>
<summary>Solución</summary>

Por ejemplo, con dos módulos de `8589934592` bytes: 8 589 934 592 / 1 073 741 824 = **8 GiB** cada uno, **16 GiB** en total, y `msinfo32` dice `16.0 GB`. Se compara con **Installed Physical Memory** y no con **Total Physical Memory** (*Memoria física total*), que es algo menor porque descuenta la memoria que se reserva el hardware, como la gráfica integrada.

</details>

### 2 · ¿Qué se le puede ampliar al móvil?

Haz para tu móvil lo mismo que en el paso 5 para el ordenador: escribe, debajo de la tabla de **El móvil por dentro**, qué se le podría ampliar (memoria RAM, almacenamiento, batería) y por qué.

**Pista.** Mira en la ficha técnica del paso 4 cómo va cada pieza: soldada, en una ranura o cambiable ([apuntes, apartado 9](../apuntes-el-equipo-por-dentro.md#9-el-hardware-de-los-dispositivos-móviles)).

**Comprueba que…** la ficha dice, para la RAM, el almacenamiento y la batería, si se puede ampliar o cambiar y el motivo.

<details>
<summary>Solución</summary>

- **RAM:** no se puede ampliar: es LPDDR soldada junto al SoC, sin ranuras.
- **Almacenamiento:** el interno, no, porque la flash UFS va soldada a la placa. Si el móvil tiene ranura **microSD**, se le puede añadir una tarjeta; si no la tiene (todos los iPhone y muchos Android), hay que elegir la capacidad al comprarlo.
- **Batería:** no se amplía, pero se puede **cambiar** por otra igual cuando se gasta, en un servicio técnico: va pegada dentro.

Es lo contrario que en un sobremesa, en el que casi todo va en ranuras o conectores y se cambia por piezas.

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

**4.** Un móvil tiene una batería de **4500 mAh** a 3,85 V, y el informe de `powercfg` de un portátil dice **DESIGN CAPACITY 41,040 mWh**. ¿Cuántos Wh tiene cada uno? ¿Cuántas veces cabe la batería del móvil en la del portátil?

<details>
<summary>Solución</summary>

Móvil: 4500 × 3,85 / 1000 = **17,3 Wh**. Portátil: 41 040 mWh / 1000 = **41 Wh** (la coma de `41,040` separa los miles, en inglés). 41 / 17,3 ≈ **2,4 veces**: el portátil necesita más energía porque su procesador, su pantalla y su disco gastan más ([apuntes, apartado 9](../apuntes-el-equipo-por-dentro.md#9-el-hardware-de-los-dispositivos-móviles)).

</details>
