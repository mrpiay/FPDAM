# SI · Repaso · banco de preguntas · soluciones

Las respuestas del [banco de preguntas](banco-preguntas.md), cada una con su porqué.

---

## UD1 · Sistemas informáticos. Hardware y software

### Componentes, memorias, sistemas de numeración y seguridad

**1.** Une cada parte del equipo con lo que hace.

| | Parte | | Qué hace |
|---|---|---|---|
| 1 | Unidad de control | a | Hace las operaciones aritméticas y lógicas |
| 2 | ALU (*Arithmetic Logic Unit*, unidad aritmético-lógica) | b | Lee e interpreta cada instrucción y da las órdenes para ejecutarla |
| 3 | Registros | c | Guarda el firmware de la placa y no se borra al apagar |
| 4 | RAM (*Random Access Memory*, memoria de acceso aleatorio) | d | Memorias diminutas y muy rápidas dentro de la CPU (*Central Processing Unit*, unidad central de proceso), con los datos con los que trabaja en cada momento |
| | | e | Guarda los programas que se están ejecutando, que pasan a ella desde el almacenamiento |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **e**

*Por qué:* La unidad de control, la ALU y los registros son las tres partes de la CPU. Para ejecutarse, un programa pasa del almacenamiento a la **RAM**, y de ahí la CPU lee sus instrucciones. La c es la **ROM** (*Read-Only Memory*, memoria de solo lectura) o la **flash**, que no son volátiles.

**2.** De más rápida a más lenta, el orden es: registros, caché L1, caché L3, RAM y SSD (*Solid State Drive*, unidad de estado sólido).

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Registros → caché (L1 la más rápida, L3 la más lenta de las tres) → RAM → almacenamiento.

**3.** Al apagar el equipo se borran la RAM y el SSD, porque los dos son memorias.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se borran los registros, las cachés y la RAM, porque son **volátiles**. El SSD es almacenamiento, y lo que guarda sigue ahí al apagar.

**4.** Una memoria DDR4-3600 (*Double Data Rate*, doble tasa de datos) tiene un reloj de 3600 MHz.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Va a **1800 MHz**. La DDR hace dos transferencias por ciclo, así que los MT/s (*megatransferencias por segundo*) son el doble de los MHz: 3600 / 2.

**5.** Una memoria DDR4-3600 CL18 (*CAS Latency*, la latencia en ciclos) tiene una latencia de unos 10 ns.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El reloj va a 1800 MHz, así que un ciclo dura 1 / 1800 MHz ≈ 0,556 ns, y 18 ciclos son **10 ns**.

**6.** Una memoria DDR4-2133 CL15 tiene menos latencia que una DDR4-3200 CL16, porque su CL es más bajo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El CL se da en **ciclos**, y cada memoria tiene un ciclo de distinta duración. La DDR4-2133 va a unos 1066 MHz: 15 ciclos de unos 0,94 ns son unos **14,1 ns**. La DDR4-3200 va a 1600 MHz: 16 ciclos de 0,625 ns son **10 ns**. Tarda menos la DDR4-3200, aunque su CL sea más alto: para comparar dos memorias, la latencia se pasa a nanosegundos. ([UD1, «El equipo por dentro», apartado 3](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle))

**7.** La memoria de un equipo aparece así en el Administrador de tareas: DDR4, 3200 MT/s (*megatransferencias por segundo*), ranuras usadas 1 de 2, factor de forma SODIMM (*Small Outline DIMM*, el módulo pequeño de los portátiles). Es la memoria de un portátil, y se puede ampliar.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* **SODIMM** es el módulo pequeño de los portátiles; los de sobremesa usan **DIMM**. Se puede ampliar porque hay una ranura libre.

**8.** El doble canal necesita dos módulos de RAM iguales en las ranuras que indica la placa: con un solo módulo, el procesador no puede leer de dos a la vez.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con **doble canal**, el procesador lee de los dos módulos a la vez y el ancho de banda se duplica. Hacen falta **dos módulos iguales** en las ranuras que indica la placa, que suelen ser del mismo color. Con un solo módulo, la memoria funciona, pero en un solo canal. ([UD1, «El equipo por dentro», apartado 3](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle))

**9.** Los dos discos de un servidor están en RAID (*Redundant Array of Independent Disks*, conjunto redundante de discos) 1. Si alguien borra un archivo por error, se puede recuperar del otro disco.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En **RAID 1** (espejo), los dos discos tienen los mismos datos: el archivo se borra en los dos a la vez. Un RAID protege del fallo de un disco, no de los errores, y por eso no sustituye a las copias de seguridad.

**10.** Une cada nivel de RAID con cómo funciona.

| | Nivel | | Cómo funciona |
|---|---|---|---|
| 1 | RAID 0 | a | Copia los mismos datos en cada disco (espejo): sigue funcionando si falla uno |
| 2 | RAID 1 | b | Reparte los datos y un cálculo de paridad: aguanta el fallo de 1 disco y necesita al menos 3 |
| 3 | RAID 5 | c | Guarda una copia de los archivos borrados para poder recuperarlos |
| 4 | RAID 6 | d | Reparte los datos entre los discos: más velocidad, pero si falla un disco se pierde todo |
| | | e | Como el 5, con doble paridad: aguanta el fallo de 2 discos y necesita al menos 4 |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **e**

*Por qué:* **RAID 0** reparte los datos para ganar velocidad, sin redundancia. **RAID 1** es el espejo. **RAID 5** reparte los datos y la **paridad**, un cálculo que permite reconstruir lo perdido si falla un disco; **RAID 6** lleva doble paridad. La c no tiene pareja: un RAID no es una copia de seguridad, y lo que se borra se borra en todos los discos. ([UD1, «El equipo por dentro», apartado 4](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#4-el-almacenamiento-en-detalle))

**11.** Una fuente de alimentación se puede abrir sin peligro si está desconectada.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sus **condensadores** guardan una carga eléctrica peligrosa aunque esté desconectada. No se abre nunca.

**12.** Antes de tocar los componentes de un equipo abierto, se descarga la electricidad estática del cuerpo con una pulsera antiestática conectada al chasis o tocando una parte metálica sin pintar de la caja.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una descarga de electricidad estática que ni se nota puede estropear un chip. Después de apagar y desconectar el equipo, se descarga el cuerpo con una **pulsera antiestática** conectada al chasis o tocando una parte metálica sin pintar. Los componentes se cogen **por los bordes**, sin tocar los contactos, y se guardan en su bolsa antiestática. ([UD1, «El equipo por dentro», apartado 8](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#8-mantenimiento-y-seguridad-al-manipular-un-equipo))

**13.** Un procesador tiene 8 núcleos y 16 procesadores lógicos: cada núcleo lleva 2 hilos.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un **procesador lógico** es cada unidad de procesamiento que el sistema operativo reconoce y puede usar para ejecutar hilos. Con 2 hilos por núcleo, reconoce 8 × 2 = 16.

**14.** Los procesadores ARM (*Advanced RISC Machines*) de los móviles son CISC (*Complex Instruction Set Computer*): tienen muchas instrucciones complejas.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* ARM es **RISC** (*Reduced Instruction Set Computer*): pocas instrucciones simples y menos consumo, en móviles, tabletas y los Apple M. **CISC** es x86, el de Intel y AMD, en la mayoría de PC. ([UD1, apartado 2](../UD1-hardware-y-software/apuntes.md#2-el-procesador))

**15.** Un SSD NVMe (*Non-Volatile Memory Express*) en un zócalo M.2 se conecta por PCI Express y es mucho más rápido que un SSD SATA (*Serial ATA*).

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **SSD SATA** va por el bus SATA, a unos 550 MB/s; el **NVMe** va por **PCI Express**, a varios GB/s. ([UD1, apartado 4](../UD1-hardware-y-software/apuntes.md#4-la-placa-base))

**16.** La pila de la placa base guarda el firmware (BIOS o UEFI): si se agota, el equipo se queda sin firmware.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El **firmware** está en una memoria **flash** de la placa, que no se borra. La **pila** (CR2032, de 3 V) mantiene la memoria **CMOS**, donde se guarda la configuración del firmware, y el reloj. ([UD1, apartado 4](../UD1-hardware-y-software/apuntes.md#4-la-placa-base))

**17.** Une cada elemento de la placa base con lo que es.

| | Elemento | | Qué es |
|---|---|---|---|
| 1 | Chipset | a | El tamaño de la placa, con sus ranuras y conectores; tiene que ser compatible con la caja y la fuente |
| 2 | Zócalo LGA | b | Donde va el procesador, con los contactos en la placa |
| 3 | Ranura PCI Express x16 | c | Comunica los componentes de la placa con el procesador, y decide qué procesadores, cuánta RAM y qué puertos admite la placa |
| 4 | Factor de forma ATX (*Advanced Technology eXtended*) | d | Una ranura de expansión, la que se usa para la tarjeta gráfica |
| | | e | Guarda la configuración del firmware, y la mantiene una pila |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* En el zócalo **PGA**, al revés que en el LGA, las patillas están en el procesador. La e es la memoria **CMOS**. ([UD1, apartado 4](../UD1-hardware-y-software/apuntes.md#4-la-placa-base))

**18.** En un puesto con pantalla, la pantalla tiene que estar sin reflejos, a la altura de los ojos o algo por debajo y a más de 40 cm.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Lo regula el **Real Decreto 488/1997**, el de los puestos con pantallas de visualización. Además: teclado separado y con espacio delante para apoyar las manos, silla regulable con apoyo lumbar, pies apoyados y buena luz. ([UD1, apartado 9](../UD1-hardware-y-software/apuntes.md#9-seguridad-y-prevención-de-riesgos))

**19.** Una MAC (*Media Access Control*, la dirección física de una tarjeta de red) tiene 48 bits y se escribe con 6 cifras hexadecimales.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Una cifra hexadecimal son **4 bits**, así que 48 bits son **12 cifras** hexadecimales: dos por cada byte. ([UD1, «Sistemas de numeración», apartado 1](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#1-los-sistemas-de-numeración))

**20.** 10110110₂ vale 182 en decimal.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Por la suma de potencias de 2, cada 1 vale lo de su posición: 128 + 32 + 16 + 4 + 2 = **182**. ([UD1, «Sistemas de numeración», apartado 2](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#2-cambios-de-base))

**21.** Con 8 bits en complemento a 2 se escriben los números del −128 al 255.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En complemento a 2, con 8 bits, van del **−128 al 127**. Del 0 al 255 es el binario puro, sin signo. ([UD1, «Sistemas de numeración», apartado 3](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#3-operaciones-aritméticas-suma-y-resta))

**22.** Une cada operación con su resultado.

| | Operación | | Resultado |
|---|---|---|---|
| 1 | 11001010 AND 10100110 | a | 11100101 |
| 2 | 1011 XOR 1111 | b | 0100 |
| 3 | NOT 00011011 | c | 10000010 |
| 4 | El complemento a 2 de 00011011 | d | 11100100 |
| | | e | 11111111 |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Las operaciones lógicas van **bit a bit**: AND da 1 solo si los dos son 1, y XOR, si son distintos (con un 1, invierte el bit). NOT invierte todos los bits, que es el complemento a 1; sumándole 1 sale el complemento a 2, que es −27. ([UD1, «Sistemas de numeración», apartado 3](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#3-operaciones-aritméticas-suma-y-resta) y [apartado 4](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#4-operaciones-lógicas))

**23.** Un disco de 500 GB aparece en Windows como unos 465 GB porque el sistema reserva para él parte del espacio.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* No falta espacio: es la misma cantidad de bytes contada con otra unidad. El fabricante cuenta 500 × 1000³ bytes, y Windows calcula con potencias de 2, aunque escribe «GB»: 500 000 000 000 / 1024³ ≈ **465,66 GiB**. ([UD1, «Sistemas de numeración», apartado 5](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#5-unidades-de-información))

**24.** Un USB (*Universal Serial Bus*) 2.0 de 480 Mb/s mueve como mucho 60 MB/s.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Las velocidades de red y de USB se dan en **bits** por segundo (Mb, megabits), y un byte son 8 bits: 480 / 8 = **60 MB/s** (MB, megabytes). ([UD1, «Sistemas de numeración», apartado 5](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#5-unidades-de-información))

**25.** Con un bus de direcciones de 12 bits, si en cada dirección cabe un byte, se pueden direccionar 4 KiB de memoria.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con **n bits** de dirección hay **2ⁿ direcciones** distintas. 2¹² = 2² × 2¹⁰ = 4 × 1024 = 4096 direcciones, y con un byte en cada una son **4 KiB**. Con 16 bits serían 64 KiB, y con 32 bits, 4 GiB. ([UD1, «Sistemas de numeración», apartado 5](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#5-unidades-de-información))

**26.** Una puerta XOR funciona como un inversor controlado: si su entrada de control vale 1, la salida es la otra entrada invertida, y si vale 0, la deja pasar igual.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En la tabla de verdad de la XOR, **A XOR 1 = NOT A** y **A XOR 0 = A**: la entrada de control decide si el bit se invierte o no. Así hace el mismo circuito la suma y la resta: con la señal a 1, la XOR invierte los bits de B para el complemento a 2. ([UD1, «Sistemas de numeración», apartado 4](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#4-operaciones-lógicas))

### Puesta en marcha de un equipo

**27.** Un ordenador pita al encenderlo y no da imagen. Falla en el POST (*Power-On Self-Test*, autoprueba de encendido), y lo que significan los pitidos se mira en el manual del fabricante de la placa base.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **POST** es la comprobación del hardware (procesador, memoria, gráfica) que hace el firmware al encender, antes de buscar el sistema. Los códigos de pitidos dependen del fabricante de la placa.

**28.** Para entrar en la configuración del firmware se pulsa una tecla al encender, antes de que se cargue el sistema operativo, y es la misma en todos los fabricantes.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La tecla **depende del fabricante**: Supr, F2… para la configuración, y F12, F8… para el menú de arranque. ([UD1, apartado 8](../UD1-hardware-y-software/apuntes.md#8-la-puesta-en-marcha))

### Periféricos: clasificar, instalar y configurar

**29.** En Windows, un dispositivo al que le falta el driver aparece con una marca amarilla en el Administrador de dispositivos.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **driver** es el programa que explica al sistema operativo cómo manejar un dispositivo; sin él, el **Administrador de dispositivos** lo marca en amarillo.

**30.** Una impresora con escáner es un periférico de salida.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es de **entrada/salida**: imprime (salida) y escanea (entrada).

**31.** Una pantalla táctil es un periférico de entrada/salida.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Muestra la imagen (salida) y recibe los toques (entrada).

**32.** Un dispositivo USB 3.2 Gen 1, conectado a un puerto USB 2.0, funciona, pero a 480 Mb/s como mucho.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un dispositivo USB funciona en cualquier puerto USB, pero **a la velocidad del más lento de los dos**. USB 2.0 llega a 480 Mb/s, y USB 3.2 Gen 1 (antes USB 3.0), a 5 Gb/s. ([UD1, «El equipo por dentro», apartado 6](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#6-periféricos-y-conectores))

**33.** En Linux, `lsusb` muestra los dispositivos conectados por PCI Express (*Peripheral Component Interconnect Express*) y `lspci`, los dispositivos USB.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es al revés: **`lspci`** muestra los dispositivos conectados por **PCI Express** (chipset, gráfica, red, controladores de disco y de USB), y **`lsusb`**, los dispositivos **USB** conectados. El nombre de cada orden lleva el bus que lista. ([UD1, «El equipo por dentro», apartado 7](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo))

**34.** Un móvil Android se conecta al ordenador por USB. Une cada modo elegido en el móvil con lo que es para el ordenador.

| | Modo en Android | | Qué es para el ordenador |
|---|---|---|---|
| 1 | Solo carga | a | Una cámara |
| 2 | Transferencia de archivos (MTP, *Media Transfer Protocol*) | b | Una tarjeta de red, por la que el ordenador sale a Internet |
| 3 | Fotos (PTP, *Picture Transfer Protocol*) | c | Un disco, con su letra de unidad |
| 4 | Compartir conexión por USB | d | Ningún dispositivo de datos: solo toma corriente |
| | | e | Un dispositivo portátil: se ven sus carpetas, pero no es un disco |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* Conectado por USB, **el móvil decide qué tipo de dispositivo es**, según el modo elegido en su pantalla, y para el ordenador cada modo es un dispositivo distinto, con su propio driver. La c no tiene pareja: en modo transferencia de archivos se ven las carpetas del móvil, pero no es un disco ni tiene letra de unidad. ([UD1, «El equipo por dentro», «El móvil como periférico»](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#el-móvil-como-periférico))

## UD2 · Sistemas operativos. Instalación

### Funciones, tipos, arquitectura, licencias y comparación de sistemas operativos

**35.** La única función de un sistema operativo es ofrecer una interfaz para usar el equipo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Tiene dos: ofrecer una **interfaz** para usar el equipo y **gestionar los recursos** (procesador, memoria, dispositivos, archivos) entre los programas.

**36.** El kernel es la parte del sistema operativo que siempre está en memoria y que habla con el hardware.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es la parte central del sistema operativo.

**37.** Une cada término con lo que es.

| | Término | | Qué es |
|---|---|---|---|
| 1 | Kernel monolítico | a | Un driver que el kernel carga solo cuando hace falta |
| 2 | Microkernel | b | Todo el sistema, también los drivers, funciona dentro del kernel: rápido, pero un fallo puede tirarlo todo |
| 3 | Kernel de Linux | c | El kernel hace lo mínimo y el resto son programas aparte: más estable, pero más lento |
| 4 | Módulo del kernel | d | Monolítico, pero modular |
| | | e | Un hipervisor que funciona directamente sobre el hardware |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Linux es monolítico, pero muchos de sus drivers son **módulos** que el kernel carga solo cuando hacen falta. La e es un hipervisor de tipo 1, no una parte del kernel.

**38.** Todo sistema operativo multitarea es también multiusuario.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es al revés: **todo sistema multiusuario es multitarea**, pero un sistema multitarea puede ser **monousuario**. Windows 11 es multitarea y admite varias cuentas, pero está pensado para que lo use una persona cada vez; un servidor Linux con muchos usuarios conectados por la red es multiusuario. ([UD2, apartado 2](../UD2-sistemas-operativos-instalacion/apuntes.md#2-tipos-de-sistemas-operativos))

**39.** El software libre se puede usar, estudiar, modificar y redistribuir.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Para poder estudiarlo, su código está disponible. El **propietario** no da el código y limita el uso.

**40.** Google Chrome se descarga gratis, así que es software libre.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* **Gratis no es lo mismo que libre.** Chrome es **freeware**: propietario, pero gratis; su código no está disponible y no se puede modificar ni redistribuir. Red Hat Enterprise Linux, en cambio, es libre y es de pago. ([UD2, apartado 4](../UD2-sistemas-operativos-instalacion/apuntes.md#4-licencias-de-software))

**41.** La versión base de VirtualBox tiene licencia GPL (*GNU General Public License*, licencia pública general de GNU). Una versión modificada se puede publicar como software propietario, sin dar su código.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La GPL obliga a que la versión modificada también sea **GPL** y se distribuya con su código fuente: es el *copyleft*.

**42.** Una distribución de Linux es el kernel Linux solo, sin programas ni gestor de paquetes.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Una **distribución** es un sistema operativo basado en el kernel Linux que incluye programas, herramientas, un sistema de gestión de paquetes y, normalmente, un entorno de escritorio: Debian, Ubuntu, Linux Mint, Fedora, Arch, Manjaro, Kali o Parrot.

**43.** Una empresa quiere cifrar los discos de sus portátiles con BitLocker. Le sirve Windows 11 Home.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Home no tiene BitLocker. Le sirve **Pro** (o Enterprise, si es una empresa mediana o grande).

### Planificar, virtualizar, actualizar, recuperar e instalar aplicaciones

**44.** VirtualBox es un hipervisor de tipo 1, porque funciona directamente sobre el hardware.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es de **tipo 2**: funciona como un programa dentro de un sistema operativo. El de **tipo 1** funciona directamente sobre el hardware, sin sistema operativo debajo, y se usa en servidores.

**45.** WSL (*Windows Subsystem for Linux*, el subsistema de Windows para Linux) ejecuta un Linux dentro de Windows sin crear un ordenador virtual completo, con su firmware, su disco y su arranque, como hace VirtualBox.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* **WSL** (*Windows Subsystem for Linux*) ejecuta un Linux de verdad dentro de Windows, sin máquina virtual aparte ni arranque dual. Con VirtualBox se crea un ordenador virtual completo y en él se instala el sistema.

**46.** Un disco con tabla MBR (*Master Boot Record*, registro de arranque principal) admite como máximo 4 particiones principales.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* MBR admite **4**; GPT (*GUID Partition Table*, tabla de particiones GUID [*Globally Unique Identifier*, identificador único global]), hasta **128** en Windows.

**47.** En un disco GPT (*GUID Partition Table*, tabla de particiones GUID [*Globally Unique Identifier*, identificador único global]), para tener más de 4 particiones hay que crear particiones lógicas.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* GPT no las necesita: admite hasta 128 particiones. Las lógicas eran el truco de MBR para pasar de 4.

**48.** Con firmware UEFI (*Unified Extensible Firmware Interface*) se usa la tabla de particiones GPT, y con BIOS (*Basic Input/Output System*, sistema básico de entrada y salida), MBR.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada firmware va con su tabla: BIOS con **MBR** y UEFI con **GPT**.

**49.** Un archivo de 6 GB se puede guardar en un pendrive formateado en FAT32 (*File Allocation Table*, tabla de asignación de archivos).

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En FAT32, un archivo puede ocupar como máximo **4 GB**. NTFS (*New Technology File System*, el sistema de archivos de Windows) no tiene ese límite y, además, permite poner permisos a archivos y carpetas.

**50.** Las fases del arranque de Ubuntu, en orden, son: firmware, gestor de arranque (GRUB, *GRand Unified Bootloader*), kernel, systemd e inicio de sesión.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El firmware hace el POST y busca en el orden de arranque; después vienen GRUB, el kernel, systemd y el inicio de sesión.

**51.** Si el firmware no encuentra nada que arrancar, se para con un mensaje como `No bootable option or device was found`: el fallo está en la fase del firmware.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Lo que sale en pantalla dice en qué fase falla el arranque. Ese mensaje es del **firmware**, que no encuentra nada que arrancar en el orden de arranque: se revisan el orden de arranque, el disco y la partición EFI. Si apareciera `grub>`, el fallo estaría en la fase siguiente, el gestor de arranque. ([UD2, apartado 8](../UD2-sistemas-operativos-instalacion/apuntes.md#8-el-arranque-y-los-gestores-de-arranque))

**52.** Si al encender sale `grub>`, el fallo está en la fase del kernel.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Falla la fase del **gestor de arranque**: GRUB arranca, pero no encuentra su configuración.

**53.** Para cambiar la configuración de GRUB, se edita `/boot/grub/grub.cfg` y después se ejecuta `sudo update-grub`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se edita **`/etc/default/grub`**. `update-grub` vuelve a generar `grub.cfg` (también en las actualizaciones), así que lo escrito a mano en él se perdería.

**54.** Une cada orden con lo que hace.

| | Orden | | Qué hace |
|---|---|---|---|
| 1 | `sudo apt update` | a | Ejecuta la orden con permisos de administrador (`root`) |
| 2 | `sudo apt upgrade` | b | Vuelve a generar la configuración de arranque a partir de `/etc/default/grub` |
| 3 | `sudo` | c | Descarga la lista actualizada de paquetes de los repositorios |
| 4 | `sudo update-grub` | d | Actualiza los paquetes instalados |
| | | e | Borra los paquetes que ya no hacen falta |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* `update` solo descarga la lista; `upgrade` es la que actualiza. Las dos necesitan `sudo` porque instalar y actualizar cambia el sistema.

### La red de la máquina virtual

**55.** En VirtualBox, la máquina virtual se comunica con Windows en el modo de red NAT (*Network Address Translation*, traducción de direcciones de red), a través del adaptador *VirtualBox Host-Only*.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Ese es el modo **Host-only**. En **NAT**, la máquina tiene Internet: un router virtual de VirtualBox la saca a Internet por la tarjeta real de Windows.

**56.** Una máquina virtual con Ubuntu tiene la IP (*Internet Protocol*, la dirección en la red) `10.0.2.15` en NAT, y `192.168.56.101` en Host-only. Une cada `ping` con lo que pasa.

| | `ping` | | Qué pasa |
|---|---|---|---|
| 1 | En NAT, desde Ubuntu: `ping -c 4 8.8.8.8` | a | Responde: el router virtual de VirtualBox saca la máquina a Internet por la tarjeta real de Windows |
| 2 | En NAT, desde Windows: `ping 10.0.2.15` | b | No responde: Windows no tiene ninguna tarjeta en la red `10.0.2.0/24` |
| 3 | En Host-only, desde Windows: `ping 192.168.56.101` | c | Responde: el adaptador *VirtualBox Host-Only* de Windows y la máquina están en la misma red, `192.168.56.0/24` |
| 4 | En Host-only, desde Ubuntu: `ping -c 4 8.8.8.8` | d | `Network is unreachable`: sin puerta de enlace, Ubuntu no sabe por dónde enviar lo que no es de su red |
| | | e | Responde: el adaptador *VirtualBox Host-Only* de Windows está conectado con la máquina en cualquier modo de red |

1 → **a** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* En **NAT**, el otro extremo es un router virtual de VirtualBox (`10.0.2.2`), que saca la máquina a Internet, pero Windows no está en esa red. En **Host-only**, el otro extremo es el adaptador *VirtualBox Host-Only* de Windows (`192.168.56.1`): Windows y la máquina se ven, pero no hay salida a Internet. La e es falsa: ese adaptador sale siempre en `ipconfig`, pero con la máquina en NAT no hay nadie al otro extremo.

**57.** Con la máquina en Host-only, `ping -c 4 192.168.56.1` desde Ubuntu no responde. Eso quiere decir que Ubuntu y Windows no están conectados.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La conexión existe: desde Windows, `ping 192.168.56.101` sí responde. Lo normal es que el **cortafuegos de Windows** no conteste a los `ping` que le llegan, porque suele tratar el adaptador Host-Only como una red pública.

**58.** Con la máquina en NAT, `ping -c 4 10.0.2.2` desde Ubuntu responde.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `10.0.2.2` es el **router virtual de VirtualBox**, la puerta de enlace de la máquina en NAT (la línea `default via 10.0.2.2` de `ip route`). Por él sale todo lo que Ubuntu envía fuera de su red.

**59.** En la dirección `http://192.168.56.101:8000`, `192.168.56.101` dice a qué programa de la máquina se llega, y `8000`, a qué máquina.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es al revés. La **IP** dice a qué máquina se llega, y el **puerto**, a qué programa de esa máquina: `8000` es el servidor web de Python ([apuntes de la UD2, «Los puertos: a qué programa se llega»](../UD2-sistemas-operativos-instalacion/apuntes.md#los-puertos-a-qué-programa-se-llega); [Mini servidor web, paso 4](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#paso-4--abrirla-desde-windows)).

**60.** En una máquina virtual con Ubuntu funciona un servidor web con `python3 -m http.server 8000`. Desde el navegador de Windows, `http://192.168.56.101` es lo mismo que `http://192.168.56.101:8000`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Si no se escribe el puerto, el navegador usa el **80**, el estándar de HTTP (*Hypertext Transfer Protocol*, el protocolo de la web): `http://192.168.56.101` es lo mismo que `http://192.168.56.101:80`, y este servidor escucha en el 8000. Por eso la dirección tiene que llevar `:8000` al final. ([apuntes de la UD2, «Los puertos: a qué programa se llega»](../UD2-sistemas-operativos-instalacion/apuntes.md#los-puertos-a-qué-programa-se-llega))

**61.** Una máquina virtual de VirtualBox con Ubuntu sirve una página web que se abre desde el navegador de Windows. Tiene el adaptador 1 en NAT y el 2 en solo-anfitrión. Une cada parte de lo que muestra `ip -br addr` en Ubuntu con lo que es.

| | En `ip -br addr` | | Qué es |
|---|---|---|---|
| 1 | `lo`, con `127.0.0.1/8` | a | El adaptador 1, en NAT: la IP con la que Ubuntu sale a Internet, a la que Windows no llega |
| 2 | `enp0s3`, con `10.0.2.15/24` | b | El adaptador 2, en solo-anfitrión: la IP que se escribe en el navegador de Windows |
| 3 | `enp0s8`, con `192.168.56.101/24` | c | La interfaz de bucle (*loopback*): la máquina hablando consigo misma |
| 4 | El `/24` del final | d | La máscara: los 24 primeros bits son la red; no se escribe al conectarse |
| | | e | El puerto en el que escucha el servidor web |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* Cada adaptador es una tarjeta de red de la máquina, con su IP: `enp0s3` está en la red del NAT, `10.0.2.0/24`, en la que Windows no tiene ninguna tarjeta; `enp0s8`, en la red solo-anfitrión, `192.168.56.0/24`, la misma que el adaptador *VirtualBox Host-Only* de Windows. La e es falsa: `ip -br addr` no muestra puertos; el puerto va en la dirección, detrás de la IP y de dos puntos ([Mini servidor web, paso 2](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#paso-2--la-dirección-ip-de-ubuntu); [Las tarjetas de red, apartado 6](../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#6-nat-y-host-only-a-la-vez)).

**62.** Con un usuario normal, `python3 -m http.server 80` arranca un servidor web en el puerto 80.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Falla con `Permission denied`: en Linux, los puertos por debajo de **1024** solo los puede abrir `root`. Por eso la práctica usa el **8000** ([apuntes de la UD2, «Los puertos: a qué programa se llega»](../UD2-sistemas-operativos-instalacion/apuntes.md#los-puertos-a-qué-programa-se-llega); [Mini servidor web, «Más práctica» 3](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#más-práctica)).

**63.** Al abrir la página desde Windows, en la terminal del servidor de Ubuntu sale `192.168.56.1 - - […] "GET / HTTP/1.1" 200 -`. Quiere decir que Windows, desde su IP en la red solo-anfitrión, ha pedido la página y el servidor la ha entregado.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada petición deja una línea en la terminal del servidor: primero la IP de quien pide, `192.168.56.1`, la del adaptador *VirtualBox Host-Only* de Windows; al final, el **código** de la respuesta. `200` quiere decir que se ha entregado la página; `404`, que no existe ([Mini servidor web, paso 4](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#paso-4--abrirla-desde-windows); [apuntes de la UD2, «Los puertos: a qué programa se llega»](../UD2-sistemas-operativos-instalacion/apuntes.md#los-puertos-a-qué-programa-se-llega)).

### Instalar y actualizar sistemas libres y propietarios

**64.** Windows 11 pide un TPM (*Trusted Platform Module*, módulo de plataforma segura) 2.0, y con `tpm.msc` se comprueba si está listo para usarse.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **TPM** es un chip de la placa base que guarda claves de cifrado y ayuda a comprobar que el equipo arranca sin manipulaciones.

**65.** Un equipo tiene un procesador compatible con Windows 11 de cuatro núcleos a 2,5 GHz, 8 GB de RAM, un SSD de 256 GB y firmware UEFI con arranque seguro, pero no tiene TPM. Puede instalar Windows 11.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Cumple el procesador, la memoria, el disco y UEFI con arranque seguro, pero le falta el **TPM 2.0**.

**66.** La partición EFI (*Extensible Firmware Interface*) que crea Windows 11 tiene las herramientas para reparar Windows.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La **EFI** guarda los programas de arranque. Las herramientas para reparar Windows están en la partición de **recuperación**.

**67.** La partición EFI que crea Windows 11 está en FAT32, porque el firmware UEFI solo sabe leer FAT.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `C:` y la partición de recuperación son **NTFS** (*New Technology File System*, el sistema de archivos de Windows), pero la **EFI**, la de los programas de arranque, es **FAT32**: la tiene que leer el firmware UEFI antes de que arranque Windows, y el firmware solo entiende FAT. ([UD2, «Instalar Windows», «FAT32 y NTFS»](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#fat32-y-ntfs))

**68.** Las Guest Additions de VirtualBox se instalan en el sistema anfitrión, para que la pantalla de la máquina virtual se adapte a la ventana.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Las **Guest Additions** se instalan **en el sistema invitado**, el de la máquina virtual, para integrarlo con el anfitrión: la pantalla se adapta a la ventana, el ratón entra y sale sin la tecla anfitrión, se comparten carpetas y portapapeles y se sincroniza la hora. Hasta instalarlas, Windows usa el «Adaptador de pantalla básico de Microsoft». ([UD2, «Instalar Windows», apartado 3](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#3-la-máquina-virtual-para-windows-11-en-virtualbox) y [apartado 5](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#5-después-de-instalar))

**69.** Une cada orden de `diskpart` con lo que hace.

| | Orden | | Qué hace |
|---|---|---|---|
| 1 | `list disk` | a | Lista los volúmenes, con su letra, sistema de archivos y tamaño |
| 2 | `select disk 0` | b | Lista los discos; un `*` en la columna Gpt indica que el disco es GPT |
| 3 | `list partition` | c | Muestra el modo de arranque, UEFI o Heredado (BIOS) |
| 4 | `list volume` | d | Selecciona el disco 0 |
| | | e | Lista las particiones del disco seleccionado |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `list partition` lista las particiones **del disco elegido antes** con `select disk`. La c no es de `diskpart`: el modo de arranque se ve en **Información del sistema** (`msinfo32`) → **Resumen del sistema** → **Modo de BIOS**. ([UD2, «Instalar Windows», apartado 5](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#5-después-de-instalar))

### Documentar los procesos

**70.** El documento de una instalación se escribe al terminarla, de memoria, cuando ya se sabe cómo ha quedado todo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se escribe **mientras se instala**: los detalles, como un mensaje de error o un valor, se olvidan enseguida. Sirve para mantener y actualizar el equipo después. ([UD2, «Instalar Windows», apartado 6](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#6-documentar-la-instalación))

**71.** Une cada cosa que recoge el documento de una instalación con para qué sirve.

| | Qué se recoge | | Para qué sirve |
|---|---|---|---|
| 1 | El equipo y su configuración | a | Si vuelven a pasar, ya se sabe la solución |
| 2 | Lo que se eligió en cada paso, con su porqué | b | Para que la instalación vaya más rápida |
| 3 | Las incidencias y cómo se resolvieron | c | Para tocar el disco sin perder datos |
| 4 | Las particiones que se crearon | d | Para saber en qué hardware funciona y con qué ajustes |
| | | e | Para repetir la instalación igual o entender una decisión |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* El documento sirve para que quien tenga que reparar, actualizar o repetir la instalación sepa cómo está el equipo sin tener que adivinarlo. Recoge también las **comprobaciones** hechas después y su resultado. La b no tiene pareja: documentar no acelera la instalación. ([UD2, «Instalar Windows», apartado 6](../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#6-documentar-la-instalación))

## UD3 · Linux: introducción a la terminal

**72.** Al ejecutar estas órdenes, la última muestra las frutas en el orden en que se escribieron: pera, manzana y kiwi.

```bash
echo "pera" > frutas.txt
echo "manzana" >> frutas.txt
echo "kiwi" >> frutas.txt
cat frutas.txt | sort
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El `|` es una **tubería**: pasa lo que sale de `cat` (el contenido del archivo) como entrada de `sort`, que ordena las líneas. Sale `kiwi`, `manzana` y `pera`, cada una en una línea.
