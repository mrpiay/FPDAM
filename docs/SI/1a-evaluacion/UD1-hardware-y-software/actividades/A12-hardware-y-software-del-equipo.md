# SI · A12 · Hardware y software del equipo

## Introducción
Se hace una primera ficha del propio ordenador: qué procesador tiene, cuánta memoria, qué almacenamiento, qué periféricos, qué drivers usa y qué software tiene instalado. Cada dato se mira con las herramientas de Windows: el Administrador de tareas, Información del sistema, el Administrador de dispositivos y Aplicaciones instaladas. Cada dato de la ficha se relaciona con el apartado de los apuntes que lo explica.

En esta práctica **solo se mira**: no se cambia ninguna opción de Windows ni de los dispositivos, y no se abre el ordenador. El detalle de cada componente (tipos de memoria, ranuras, qué se puede ampliar) se añade más adelante a esta misma ficha, en [A14 · Mi equipo por dentro](A14-mi-equipo-por-dentro.md): guárdala.

| Qué | Para qué |
|---|---|
| Las herramientas de Windows | El **Task Manager** (*Administrador de tareas*), **System Information** (*Información del sistema*, `msinfo32`), el **Device Manager** (*Administrador de dispositivos*) y **Installed apps** (*Aplicaciones instaladas*) |
| El terminal de **Ubuntu** (WSL, *Windows Subsystem for Linux*, el subsistema de Windows para Linux) | Ver el sistema y el compilador instalados en Ubuntu (paso 6). Es el de la práctica [A21 · Ubuntu, WSL, Java y VS Code](../../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md) |
| Un dispositivo USB (*Universal Serial Bus*): un ratón, un teclado o unos auriculares | Ver cómo el sistema lo reconoce al conectarlo (paso 5) |
| `ficha.md` | La ficha del equipo, en `C:\dam\si\hardware-y-software`. Se crea en el paso 0 |

La guía está probada con **Windows 11** en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1 (páginas impresas; en el lector hay que sumar 12): 1.3 «Hardware de un sistema informático» (p. 37), con el procesador en 1.3.5 (pp. 45–46), la memoria en 1.3.4 (pp. 42–44), el almacenamiento en 1.3.6 (pp. 46–47) y los periféricos en 1.3.7 (pp. 52–55); y 1.4.1 «Tipos de *software*» (pp. 64–65). Las herramientas de Windows no están en el libro.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **cada paso lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento**.

---

## Paso 0 · Preparar la ficha

**Qué se consigue.** Un archivo `ficha.md` con la ficha vacía del equipo, para rellenarla en los pasos siguientes.

**Lo que hay que saber.**

- Un sistema informático tiene una parte física, el **hardware**, y una parte lógica, el **software**: la ficha tiene una parte para cada una ([apuntes, apartado 1](../apuntes.md#1-el-sistema-informático)).

**Qué hay que hacer.** Crea la carpeta `C:\dam\si\hardware-y-software`, ábrela en VS Code (*File > Open Folder…*) y crea dentro `ficha.md` con este contenido:

```markdown
# Ficha del equipo

Equipo: (fabricante y modelo)

## Hardware

| Parte | Qué es en este equipo | Dato que lo muestra | Herramienta |
|---|---|---|---|
| Procesador | | | |
| Memoria RAM | | | |
| Almacenamiento | | | |
| Periféricos de entrada | | | |
| Periféricos de salida | | | |
| Periféricos de entrada/salida | | | |

## Drivers

## Software

| Tipo | Programas de este equipo |
|---|---|
| De sistema | |
| De programación | |
| De aplicación | |
```

**Comprueba que…** `ficha.md` está abierto en VS Code, con las tablas vacías.

---

## Paso 1 · Las partes del sistema informático

**Qué se consigue.** Ver en el propio equipo las piezas del modelo de Von Neumann: el procesador, la memoria y la entrada/salida.

**Lo que hay que saber.**

- Un sistema informático **recibe datos, los procesa y da resultados**.
- Casi todos los ordenadores siguen el **modelo de Von Neumann**: una CPU (*Central Processing Unit*, unidad central de proceso), una memoria con los programas y los datos juntos, y dispositivos de entrada/salida, comunicados por el **bus del sistema** (datos, direcciones y control).
- Teoría: [apuntes, apartado 1 · El sistema informático](../apuntes.md#1-el-sistema-informático).

**Qué hay que hacer.**

1. Pulsa `Windows + R`, escribe `msinfo32` e **Intro**. En **System Summary** (*Resumen del sistema*), apunta **System Manufacturer** y **System Model** (*Fabricante* y *Modelo del sistema*) en la línea «Equipo» de la ficha.
2. Abre el **Task Manager** (*Administrador de tareas*) con `Ctrl + Mayús + Esc` y ve a la pestaña **Performance** (*Rendimiento*), el segundo icono de la izquierda. Si se abre pequeño, sin pestañas, pulsa **More details** (*Más detalles*).
3. A la izquierda salen las piezas del equipo que Windows vigila: **CPU**, **Memory** (*Memoria*), **Disk 0** (*Disco 0*), **Wi-Fi** o **Ethernet**, y **GPU 0** (*Graphics Processing Unit*, procesador gráfico). Localiza en esa lista cada pieza del modelo de Von Neumann:

   | Pieza del modelo | En el Administrador de tareas |
   |---|---|
   | CPU | **CPU** |
   | Memoria | **Memory** |
   | Entrada/salida | **Disk 0**, **Wi-Fi** o **Ethernet** y **GPU 0** |

**Comprueba que…**

- la línea «Equipo» de la ficha tiene el fabricante y el modelo;
- sabes decir a qué pieza del modelo de Von Neumann corresponde cada elemento de la lista de **Performance**, y por qué el disco es de entrada/salida y no «la memoria».

---

## Paso 2 · El procesador

**Qué se consigue.** La fila **Procesador** de la ficha, con su modelo, su frecuencia, sus núcleos, sus hilos y su caché.

**Lo que hay que saber.**

- El procesador ejecuta las instrucciones de los programas; tiene varios **núcleos**, que trabajan en paralelo, y cada uno puede llevar dos **hilos**.
- Sus características: **frecuencia** (GHz), núcleos e hilos y **caché** (L1, L2 y L3).
- El **juego de instrucciones** es **CISC** (*Complex Instruction Set Computer*, juego de instrucciones complejo; x86, de Intel y AMD) o **RISC** (*Reduced Instruction Set Computer*, juego de instrucciones reducido; ARM [*Advanced RISC Machines*], en móviles y en los Apple M).
- Teoría: [apuntes, apartado 2 · El procesador](../apuntes.md#2-el-procesador).

**Qué hay que hacer.**

1. En el Administrador de tareas, **Performance → CPU**. Arriba a la derecha está el **modelo**. Abajo, apunta **Base speed** (*Velocidad base*), **Cores** (*Núcleos*), **Logical processors** (*Procesadores lógicos*) y **L1, L2 y L3 cache**.
2. Rellena la fila **Procesador**: el modelo en «Qué es», la frecuencia, los núcleos, los procesadores lógicos y la arquitectura en «Dato que lo muestra» (Intel y AMD son x86, CISC; Qualcomm o Apple, ARM, RISC), y la herramienta.

**Comprueba que…**

- la fila **Procesador** tiene el modelo, la frecuencia, los núcleos, los procesadores lógicos y la caché;
- sabes explicar por qué **Logical processors** es el doble que **Cores** (o igual, si tu procesador no tiene dos hilos por núcleo) y si tu procesador es CISC o RISC.

---

## Paso 3 · La memoria

**Qué se consigue.** La fila **Memoria RAM** (*Random Access Memory*, memoria de acceso aleatorio) de la ficha, y la jerarquía de memoria del equipo con sus tamaños reales.

**Lo que hay que saber.**

- La CPU solo trabaja con lo que está en memoria. De más rápida a más lenta: **registros → caché (L1, L2, L3) → RAM → almacenamiento**; cuanto más cerca de la CPU, más rápida y más pequeña.
- La **RAM es volátil**: al apagar, se borra. De ella importan la **capacidad** (GB), la **velocidad** (MT/s, *megatransferencias por segundo*) y el **tipo** (DDR4 [*Double Data Rate*, doble tasa de datos] o DDR5).
- Si falta RAM, el sistema usa el disco como **memoria virtual**, y todo va más lento.
- Teoría: [apuntes, apartado 3 · La memoria](../apuntes.md#3-la-memoria).

**Qué hay que hacer.**

1. En el Administrador de tareas, **Performance → Memory** (*Memoria*). Apunta la capacidad (arriba a la derecha), la **Speed** (*Velocidad*), en MT/s, y cuánta está **In use** (*En uso*).
2. Escribe en la ficha, debajo de la tabla **Hardware**, la jerarquía de memoria de tu equipo con sus tamaños, de la más rápida a la más lenta:

   ```markdown
   Jerarquía de memoria: caché L1 (… KiB) → L2 (… MiB) → L3 (… MiB) → RAM (… GB) → disco (… GB)
   ```

   Las cachés salen del Administrador de tareas (paso 2), la RAM de este paso y el disco del paso 4.
3. Rellena la fila **Memoria RAM**.

**Comprueba que…**

- la fila **Memoria RAM** tiene la capacidad y la velocidad del Administrador de tareas;
- en tu jerarquía, cada nivel es más grande que el anterior.

---

## Paso 4 · El almacenamiento y los periféricos

**Qué se consigue.** Las filas **Almacenamiento** y de **periféricos** de la ficha, con cada periférico clasificado.

**Lo que hay que saber.**

- El **almacenamiento** guarda los datos aunque se apague el equipo: **SSD** (*Solid State Drive*, unidad de estado sólido; flash, sin piezas móviles y rápido) o **disco duro** magnético (más lento y más barato por GB).
- Los **periféricos** comunican el equipo con el exterior: de **entrada** (teclado, ratón, micrófono), de **salida** (pantalla, impresora, altavoces) y de **entrada/salida** (pantalla táctil, discos, tarjeta de red).
- Teoría: [apuntes, apartado 5 · Almacenamiento, fuente y periféricos](../apuntes.md#5-almacenamiento-fuente-y-periféricos).

**Qué hay que hacer.**

1. En el Administrador de tareas, **Performance → Disk 0** (*Disco 0*). Arriba a la derecha está el modelo; abajo, la **Capacity** (*Capacidad*) y el **Type** (*Tipo*): `HDD`, `SSD` o `SSD (NVMe)`. Si hay más discos, salen como *Disk 1*, *Disk 2*…
2. Rellena la fila **Almacenamiento** con el disco del Administrador de tareas, su tipo y su capacidad.
3. Haz la lista de los periféricos de tu equipo, los de dentro (en un portátil, la pantalla, el teclado, el panel táctil, la cámara, el micrófono, los altavoces, la tarjeta Wi-Fi) y los conectados por cable o por Bluetooth (**Settings → Bluetooth & devices**, *Configuración → Bluetooth y dispositivos*). Clasifícalos en las tres filas de periféricos de la ficha.

**Comprueba que…**

- la fila **Almacenamiento** dice si el disco es SSD o HDD (*Hard Disk Drive*, disco duro) y su capacidad;
- cada periférico está en una sola fila, y sabes explicar por qué el disco y la tarjeta de red son de entrada/salida.

---

## Paso 5 · Los drivers

**Qué se consigue.** El apartado **Drivers** de la ficha: dónde se ven los drivers del equipo y qué pasa al conectar un dispositivo nuevo.

**Lo que hay que saber.**

- El **driver** es el programa que explica al sistema operativo cómo manejar un dispositivo; sin él, no lo usa, o lo usa a medias.
- Los sistemas actuales traen muchos drivers y los instalan solos al conectar el dispositivo: **Plug and Play**.
- En Windows, el **Administrador de dispositivos** muestra cada dispositivo; un aviso amarillo indica que le falta el driver o falla.
- Teoría: [apuntes, apartado 6 · Controladores (*drivers*)](../apuntes.md#6-controladores-drivers).

**Qué hay que hacer.**

1. Abre el **Device Manager** (*Administrador de dispositivos*): clic derecho en Inicio. Despliega **Processors** (*Procesadores*), **Disk drives** (*Unidades de disco*) y **Network adapters** (*Adaptadores de red*): son los componentes de la ficha.
2. Haz doble clic en la tarjeta Wi-Fi (en **Network adapters**) → pestaña **Driver** (*Controlador*). Apunta el **proveedor** y la **versión** del driver. Cierra con **Cancel** (*Cancelar*), sin pulsar ningún botón de la pestaña.
3. Mira si algún dispositivo tiene un **aviso amarillo** y apúntalo.
4. Con el Administrador de dispositivos a la vista, conecta el dispositivo USB. La lista se refresca sola y el dispositivo aparece en su grupo: un ratón en **Mice and other pointing devices** (*Mouse y otros dispositivos señaladores*), un teclado en **Keyboards** (*Teclados*), unos auriculares en **Audio inputs and outputs** (*Entradas y salidas de audio*). Apunta en qué grupo y con qué nombre.
5. En el apartado **Drivers** de la ficha, apunta el driver de la Wi-Fi, si hay avisos amarillos y dónde apareció el dispositivo USB.

**Comprueba que…**

- la ficha tiene el proveedor y la versión del driver de la Wi-Fi;
- el dispositivo USB apareció sin instalar nada, y sabes explicar por qué (Plug and Play).

---

## Paso 6 · El software

**Qué se consigue.** La tabla **Software** de la ficha, con los programas del equipo clasificados en sistema, programación y aplicación.

**Lo que hay que saber.**

- **De sistema:** hace funcionar el equipo (sistema operativo, firmware, drivers, utilidades, software de virtualización).
- **De programación:** sirve para crear programas (editores, compiladores e IDE, *Integrated Development Environment*, entornos de desarrollo).
- **De aplicación:** lo que usa la persona para su trabajo (ofimática, navegador, juegos).
- Para ejecutarse, un programa pasa del almacenamiento a la **RAM**, y de ahí la CPU lee sus instrucciones.
- Teoría: [apuntes, apartado 7 · El software](../apuntes.md#7-el-software).

**Qué hay que hacer.**

1. Abre **Settings → Apps → Installed apps** (*Configuración → Aplicaciones → Aplicaciones instaladas*) y recorre la lista.
2. En el terminal de Ubuntu, mira el sistema y el compilador instalados en la práctica de la semana 1:

   ```bash
   grep PRETTY_NAME /etc/os-release
   javac -version
   ```

   Salen la versión de Ubuntu (la 24.04, la que se instaló) y la 21 de Java; el último número cambia con las actualizaciones:

   ```
   PRETTY_NAME="Ubuntu 24.04.3 LTS"
   javac 21.0.8
   ```

3. Rellena la tabla **Software**, con al menos dos programas en cada fila. Windows, Ubuntu y los drivers del paso 5 van en **De sistema**; VS Code y el JDK (*Java Development Kit*, el kit de desarrollo de Java; `javac`), en **De programación**.
4. Abre el navegador y, en el Administrador de tareas, pestaña **Processes** (*Procesos*), busca su línea: la columna **Memory** (*Memoria*) dice cuánta RAM ocupa. Ciérralo y mira cómo baja **In use** en **Performance → Memory**.

**Comprueba que…**

- la tabla **Software** tiene al menos dos programas en cada tipo;
- sabes explicar por qué el navegador ocupa RAM solo mientras está abierto.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| El Administrador de tareas se abre pequeño, sin pestañas | Pulsa **More details** (*Más detalles*) |
| `javac -version` dice `command not found` | Falta el JDK de la práctica [A21 · Ubuntu, WSL, Java y VS Code](../../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-2--jdk-las-herramientas-para-programar-en-java) (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| Se sabe qué es el hardware y qué es el software, y se señalan en el equipo las piezas del modelo de Von Neumann |  |
| La ficha tiene el procesador con su modelo, su frecuencia, sus núcleos, sus procesadores lógicos y su caché, y se sabe si es CISC o RISC |  |
| La ficha tiene la RAM y la jerarquía de memoria del equipo con sus tamaños |  |
| La ficha tiene el disco con su tipo y los periféricos clasificados en entrada, salida y entrada/salida |  |
| Se sabe ver los drivers en el Administrador de dispositivos y qué es Plug and Play |  |
| Se clasifica el software del equipo en sistema, programación y aplicación |  |

---

## Hazlo tú

Una tarea corta, sin pasos, para comprobar que se ha entendido la práctica. Lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### El móvil, en la ficha

Haz en `ficha.md` un apartado nuevo, **El móvil**, con una tabla como la de **Hardware** para tu móvil: procesador, RAM, almacenamiento y periféricos clasificados, y una fila con su sistema operativo.

**Pista.** Los datos están en los ajustes del móvil (en Android, **Ajustes → Información del teléfono**; en un iPhone, **Ajustes → General → Información**) o en la ficha técnica del modelo en la web del fabricante. Para clasificar el procesador, el apartado 2 de los apuntes dice dónde se usa ARM.

**Comprueba que…** la tabla tiene el procesador con su arquitectura, la RAM, el almacenamiento, al menos un periférico en cada fila de periféricos y el sistema operativo en la fila de software de sistema.

<details>
<summary>Solución</summary>

Un ejemplo, con un Android de gama media:

| Parte | Qué es en el móvil |
|---|---|
| Procesador | Qualcomm Snapdragon de 8 núcleos, **ARM** (RISC: menos consumo, por eso lo usan los móviles) |
| Memoria RAM | 8 GB |
| Almacenamiento | 128 GB de memoria flash (no volátil, como un SSD) |
| Periféricos de entrada | Micrófono, cámaras, sensor de huellas |
| Periféricos de salida | Altavoz, vibración |
| Periféricos de entrada/salida | Pantalla táctil, Wi-Fi, Bluetooth |
| Software de sistema | Android, que usa el kernel Linux |

La pantalla táctil es de entrada/salida: muestra (salida) y recibe los toques (entrada).

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** Clasifica estos periféricos en entrada, salida o entrada/salida: escáner, auriculares con micrófono, impresora multifunción, proyector, lector de huellas, pendrive.

<details>
<summary>Solución</summary>

Entrada: escáner y lector de huellas. Salida: proyector. Entrada/salida: auriculares con micrófono (oyen y graban), impresora multifunción (imprime y escanea) y pendrive (se lee y se escribe).

</details>

**2.** Clasifica este software en sistema, programación o aplicación: Ubuntu, LibreOffice, el compilador `javac`, el driver de la gráfica, VirtualBox (el programa con el que se crean máquinas virtuales en la UD2), un navegador.

<details>
<summary>Solución</summary>

De sistema: Ubuntu, el driver de la gráfica y VirtualBox (software de virtualización). De programación: `javac`. De aplicación: LibreOffice y el navegador.

</details>

**3.** El Administrador de tareas dice **Logical processors: 12** y el procesador tiene dos hilos por núcleo. ¿Cuántos núcleos tiene? ¿Qué dice en **Cores**?

<details>
<summary>Solución</summary>

12 procesadores lógicos / 2 hilos por núcleo = **6 núcleos**: el Administrador de tareas dice **Cores: 6**.

</details>
