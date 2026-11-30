# SI · Repaso · simulacro del P1

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Un acierto suma 1, un fallo resta 0,5 y una pregunta en blanco es 0.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada par bien unido vale 0,25.
- Una pregunta nunca baja de 0.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.
- Para practicar más, el [banco de preguntas](banco-preguntas.md), con sus [soluciones](banco-preguntas-solucion.md).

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

**6.** La memoria de un equipo aparece así en el Administrador de tareas: DDR4, 3200 MT/s, ranuras usadas 1 de 2, factor de forma SODIMM (*Small Outline DIMM*, el módulo pequeño de los portátiles). Es la memoria de un portátil, y se puede ampliar.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* **SODIMM** es el módulo pequeño de los portátiles; los de sobremesa usan **DIMM**. Se puede ampliar porque hay una ranura libre.

**7.** Los dos discos de un servidor están en RAID (*Redundant Array of Independent Disks*, conjunto redundante de discos) 1. Si alguien borra un archivo por error, se puede recuperar del otro disco.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En **RAID 1** (espejo), los dos discos tienen los mismos datos: el archivo se borra en los dos a la vez. Un RAID protege del fallo de un disco, no de los errores, y por eso no sustituye a las copias de seguridad.

**8.** Una fuente de alimentación se puede abrir sin peligro si está desconectada.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Sus **condensadores** guardan una carga eléctrica peligrosa aunque esté desconectada. No se abre nunca.

**9.** Un procesador tiene 8 núcleos y 16 procesadores lógicos: cada núcleo lleva 2 hilos.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un **procesador lógico** es cada unidad de procesamiento que el sistema operativo reconoce y puede usar para ejecutar hilos. Con 2 hilos por núcleo, reconoce 8 × 2 = 16.

**10.** Los procesadores ARM (*Advanced RISC Machines*) de los móviles son CISC (*Complex Instruction Set Computer*): tienen muchas instrucciones complejas.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* ARM es **RISC** (*Reduced Instruction Set Computer*): pocas instrucciones simples y menos consumo, en móviles, tabletas y los Apple M. **CISC** es x86, el de Intel y AMD, en la mayoría de PC. ([UD1, apartado 2](../UD1-hardware-y-software/apuntes.md#2-el-procesador))

**11.** Un SSD NVMe (*Non-Volatile Memory Express*) en un zócalo M.2 se conecta por PCI Express y es mucho más rápido que un SSD SATA (*Serial ATA*).

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **SSD SATA** va por el bus SATA, a unos 550 MB/s; el **NVMe** va por **PCI Express**, a varios GB/s. ([UD1, apartado 4](../UD1-hardware-y-software/apuntes.md#4-la-placa-base))

**12.** La pila de la placa base guarda el firmware (BIOS o UEFI): si se agota, el equipo se queda sin firmware.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El **firmware** está en una memoria **flash** de la placa, que no se borra. La **pila** (CR2032, de 3 V) mantiene la memoria **CMOS**, donde se guarda la configuración del firmware, y el reloj. ([UD1, apartado 4](../UD1-hardware-y-software/apuntes.md#4-la-placa-base))

**13.** Une cada elemento de la placa base con lo que es.

| | Elemento | | Qué es |
|---|---|---|---|
| 1 | Chipset | a | El tamaño de la placa, con sus ranuras y conectores; tiene que ser compatible con la caja y la fuente |
| 2 | Zócalo LGA | b | Donde va el procesador, con los contactos en la placa |
| 3 | Ranura PCI Express x16 | c | Comunica los componentes de la placa con el procesador, y decide qué procesadores, cuánta RAM y qué puertos admite la placa |
| 4 | Factor de forma ATX (*Advanced Technology eXtended*) | d | Una ranura de expansión, la que se usa para la tarjeta gráfica |
| | | e | Guarda la configuración del firmware, y la mantiene una pila |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* En el zócalo **PGA**, al revés que en el LGA, las patillas están en el procesador. La e es la memoria **CMOS**. ([UD1, apartado 4](../UD1-hardware-y-software/apuntes.md#4-la-placa-base))

**14.** En un puesto con pantalla, la pantalla tiene que estar sin reflejos, a la altura de los ojos o algo por debajo y a más de 40 cm.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Lo regula el **Real Decreto 488/1997**, el de los puestos con pantallas de visualización. Además: teclado separado y con espacio delante para apoyar las manos, silla regulable con apoyo lumbar, pies apoyados y buena luz. ([UD1, apartado 9](../UD1-hardware-y-software/apuntes.md#9-seguridad-y-prevención-de-riesgos))

**15.** 10110110₂ vale 182 en decimal.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Por la suma de potencias de 2, cada 1 vale lo de su posición: 128 + 32 + 16 + 4 + 2 = **182**. ([UD1, «Sistemas de numeración», apartado 2](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#2-cambios-de-base))

**16.** Con 8 bits en complemento a 2 se escriben los números del −128 al 255.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En complemento a 2, con 8 bits, van del **−128 al 127**. Del 0 al 255 es el binario puro, sin signo. ([UD1, «Sistemas de numeración», apartado 3](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#3-operaciones-aritméticas-suma-y-resta))

**17.** Une cada operación con su resultado.

| | Operación | | Resultado |
|---|---|---|---|
| 1 | 11001010 AND 10100110 | a | 11100101 |
| 2 | 1011 XOR 1111 | b | 0100 |
| 3 | NOT 00011011 | c | 10000010 |
| 4 | El complemento a 2 de 00011011 | d | 11100100 |
| | | e | 11111111 |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Las operaciones lógicas van **bit a bit**: AND da 1 solo si los dos son 1, y XOR, si son distintos (con un 1, invierte el bit). NOT invierte todos los bits, que es el complemento a 1; sumándole 1 sale el complemento a 2, que es −27. ([UD1, «Sistemas de numeración», apartado 3](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#3-operaciones-aritméticas-suma-y-resta) y [apartado 4](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#4-operaciones-lógicas))

**18.** Un disco de 500 GB aparece en Windows como unos 465 GB porque el sistema reserva para él parte del espacio.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* No falta espacio: es la misma cantidad de bytes contada con otra unidad. El fabricante cuenta 500 × 1000³ bytes, y Windows calcula con potencias de 2, aunque escribe «GB»: 500 000 000 000 / 1024³ ≈ **465,66 GiB**. ([UD1, «Sistemas de numeración», apartado 5](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#5-unidades-de-información))

**19.** Con un bus de direcciones de 12 bits, si en cada dirección cabe un byte, se pueden direccionar 4 KiB de memoria.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Con **n bits** de dirección hay **2ⁿ direcciones** distintas. 2¹² = 2² × 2¹⁰ = 4 × 1024 = 4096 direcciones, y con un byte en cada una son **4 KiB**. Con 16 bits serían 64 KiB, y con 32 bits, 4 GiB. ([UD1, «Sistemas de numeración», apartado 5](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#5-unidades-de-información))

**20.** Una puerta XOR funciona como un inversor controlado: si su entrada de control vale 1, la salida es la otra entrada invertida, y si vale 0, la deja pasar igual.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En la tabla de verdad de la XOR, **A XOR 1 = NOT A** y **A XOR 0 = A**: la entrada de control decide si el bit se invierte o no. Así hace el mismo circuito la suma y la resta: con la señal a 1, la XOR invierte los bits de B para el complemento a 2. ([UD1, «Sistemas de numeración», apartado 4](../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#4-operaciones-lógicas))

### Puesta en marcha de un equipo

**21.** Un ordenador pita al encenderlo y no da imagen. Falla en el POST (*Power-On Self-Test*, autoprueba de encendido), y lo que significan los pitidos se mira en el manual del fabricante de la placa base.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **POST** es la comprobación del hardware (procesador, memoria, gráfica) que hace el firmware al encender, antes de buscar el sistema. Los códigos de pitidos dependen del fabricante de la placa.

**22.** Para entrar en la configuración del firmware se pulsa una tecla al encender, antes de que se cargue el sistema operativo, y es la misma en todos los fabricantes.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La tecla **depende del fabricante**: Supr, F2… para la configuración, y F12, F8… para el menú de arranque. ([UD1, apartado 8](../UD1-hardware-y-software/apuntes.md#8-la-puesta-en-marcha))

### Periféricos: clasificar, instalar y configurar

**23.** En Windows, un dispositivo al que le falta el driver aparece con una marca amarilla en el Administrador de dispositivos.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **driver** es el programa que explica al sistema operativo cómo manejar un dispositivo; sin él, el **Administrador de dispositivos** lo marca en amarillo.

**24.** Una impresora con escáner es un periférico de salida.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es de **entrada/salida**: imprime (salida) y escanea (entrada).

**25.** Una pantalla táctil es un periférico de entrada/salida.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Muestra la imagen (salida) y recibe los toques (entrada).
