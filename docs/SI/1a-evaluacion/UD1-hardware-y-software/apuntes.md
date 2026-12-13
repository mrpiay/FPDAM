# SI · UD1 · Sistemas informáticos: hardware y software

Lo básico que hay que saber de la UD1. Cada apartado tiene la idea clave, lo que tienes que saber y, cuando hay conceptos que se confunden, una tabla para compararlos. Las preguntas para comprobar que lo entiendes están en el [cuestionario C1](C1.md), en «Cuestiones sobre los apuntes». Lo de los apartados 10, 11 y 12 se practica en [A11 · Historia y tipos de sistemas informáticos](actividades/A11-historia-y-tipos-de-sistemas-informaticos.md); lo de los apartados 1, 2, 3, 5, 6 y 7, en [A12 · Hardware y software del equipo](actividades/A12-hardware-y-software-del-equipo.md); lo del apartado 13, en [A15 · Periféricos](actividades/A15-perifericos.md) (y pasar un USB a una máquina virtual, en la UD2, en [A23 · Ubuntu Server en una máquina virtual](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md), paso 6); y lo de los apartados 4, 8 y 9, en [A16 · Montaje y puesta en marcha](actividades/A16-montaje-y-puesta-en-marcha.md).

---

## 1. El sistema informático

**En una frase:** un sistema informático recibe datos, los procesa y da resultados; su parte física es el hardware y su parte lógica, el software.

**Lo que tienes que saber**

- **Hardware:** lo que se puede tocar (procesador, memoria, discos, periféricos). **Software:** los programas y los datos.
- Casi todos los ordenadores siguen el **modelo de Von Neumann**: una CPU (*Central Processing Unit*, unidad central de proceso), una memoria donde están juntos los programas y los datos, y dispositivos de entrada/salida.
- Las piezas se comunican por el **bus del sistema**, que tiene tres partes: **datos**, **direcciones** (a qué posición de memoria se accede) y **control** (señales de lectura, escritura, reloj…).
- El **modelo Harvard** separa la memoria de instrucciones de la de datos, y así puede leer las dos a la vez. Los procesadores actuales lo usan dentro, en la caché.

**Compara**

| | Von Neumann | Harvard |
|---|---|---|
| Instrucciones y datos | En la misma memoria y por el mismo camino | En memorias y caminos separados |
| Ventaja | Más sencillo | Más rápido: lee instrucción y dato a la vez |

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1 (son las páginas impresas; en el lector hay que sumar 12): 1.3 «Hardware de un sistema informático» (p. 37), para el hardware como los elementos físicos, y 1.4 «Software de un sistema informático» (p. 64), para el software como la parte lógica: los programas y los datos.

---

## 2. El procesador

**En una frase:** el procesador ejecuta las instrucciones de los programas; dentro, cada núcleo tiene su propia CPU.

**Lo que tienes que saber**

- La **CPU** tiene tres partes: la **unidad de control** (lee e interpreta cada instrucción y da las órdenes), la **unidad aritmético-lógica, ALU** (hace las cuentas y las comparaciones) y los **registros** (memorias diminutas y rapidísimas).
- Dos registros clave: el **contador de programa** (dónde está la siguiente instrucción) y el **registro de instrucción** (la que se está ejecutando).
- Un procesador actual tiene varios **núcleos**, que trabajan en paralelo, y cada uno puede llevar dos **hilos**.
- Sus características: **frecuencia** (GHz, ciclos por segundo), número de núcleos e hilos, **caché** (L1, L2 y L3), tamaño de fabricación (nm), consumo y **TDP** (el calor que hay que disipar).
- **Juego de instrucciones:** **CISC** (*Complex Instruction Set Computer*, juego de instrucciones complejo; muchas instrucciones complejas: x86, de Intel y AMD) o **RISC** (*Reduced Instruction Set Computer*, juego de instrucciones reducido; pocas y simples, menos consumo: ARM [*Advanced RISC Machines*], en móviles y en los Apple M).
- Una **interrupción** es un aviso (de un periférico o del sistema) que hace que el procesador pare lo que hace, lo atienda y después siga.

**Compara**

| | CISC | RISC |
|---|---|---|
| Instrucciones | Muchas y complejas | Pocas y simples |
| Consumo | Mayor | Menor |
| Dónde | La mayoría de PC (Intel, AMD) | Móviles, tabletas, Apple M |

**En el libro:** Paraninfo, capítulo 1, 1.3.5 «CPU o microprocesador»: la frecuencia, los núcleos y los hilos (p. 45), la caché L1, L2 y L3 y el recuadro «Recuerda» sobre RISC y CISC (p. 46). El tamaño de fabricación, el TDP y las interrupciones no aparecen en 1.3.

---

## 3. La memoria

**En una frase:** la CPU solo trabaja con lo que está en memoria; cuanto más cerca de ella, más rápida y más pequeña.

**Lo que tienes que saber**

- De más rápida a más lenta: **registros → caché (L1, L2, L3) → RAM (*Random Access Memory*, memoria de acceso aleatorio) → almacenamiento** (SSD [*Solid State Drive*, unidad de estado sólido], disco duro). En la caché, la L1 es la más rápida y pequeña, y la L3, la más lenta y grande.
- La **RAM es volátil**: al apagar, se borra. El almacenamiento no.
- Las memorias **ROM** (*Read-Only Memory*, memoria de solo lectura) y sus variantes (**PROM** [*Programmable ROM*], **EPROM** [*Erasable PROM*] y **EEPROM** [*Electrically Erasable PROM*]) **no son volátiles** y guardan el firmware de la placa. La **flash**, la de los pendrives y los SSD, es un tipo especial de memoria no volátil, sucesora de la EEPROM.
- De la RAM importan la **capacidad** (GB), la **velocidad** (MT/s [*megatransferencias por segundo*], como DDR5-5600 [*Double Data Rate*, doble tasa de datos]), la **latencia** (el retardo en el acceso; CL [*CAS Latency*, la latencia en ciclos]: cuanto menor, mejor) y el **tipo**: **DDR5** en los equipos nuevos y DDR4 en muchos que aún se usan. No son intercambiables.
- **Doble canal:** con dos módulos iguales en las ranuras indicadas, la placa lee de los dos a la vez y aumenta el ancho de banda.
- Si falta RAM, el sistema usa el disco como **memoria virtual**, y todo va más lento.

**Compara**

| | RAM | ROM y flash |
|---|---|---|
| ¿Se borra al apagar? | Sí | No |
| ¿Para qué? | Los programas en uso y sus datos | El firmware y el almacenamiento |

**En el libro:** Paraninfo, capítulo 1, 1.3.4 «Memoria» (pp. 42–44): la RAM, volátil, y la ROM y sus tipos, con la flash (p. 42); y las memorias más usadas hoy, DDR4 y DDR5 (Figura 1.44 y Tabla 1.10), la latencia y el doble canal (p. 44); y 1.3.5, «Memoria caché» (p. 46), para la caché entre el procesador y la RAM, con sus niveles L1, L2 y L3: cuanto más cerca del procesador, más rápida y más pequeña. La jerarquía completa (registros, caché, RAM y almacenamiento) y la memoria virtual no aparecen en 1.3.

---

## 4. La placa base

**En una frase:** la placa base conecta todos los componentes, y su chipset y su zócalo deciden qué se le puede poner.

**Lo que tienes que saber**

- El **factor de forma** indica su tamaño y otras características, como cuántas ranuras de memoria y de expansión tiene y qué conectores: **ATX** (*Advanced Technology eXtended*; el más usado), **Micro-ATX** y **Mini-ITX** (más pequeños y con menos ranuras). Tiene que ser compatible con el de la caja y el de la fuente.
- El **chipset** se encarga de comunicar los componentes de la placa con el procesador, y decide qué procesadores, cuánta RAM y qué puertos admite la placa.
- El **zócalo** (*socket*) es donde va el procesador: **LGA** (los contactos están en la placa) o **PGA** (las patillas están en el procesador).
- **Ranuras:** de **RAM** (DIMM [*Dual In-line Memory Module*]; con colores para el doble canal) y de **expansión**, **PCI Express** (*Peripheral Component Interconnect Express*; x1, x4, x8, x16), para la tarjeta gráfica y otras.
- El **firmware** (BIOS [*Basic Input/Output System*, sistema básico de entrada y salida] o UEFI [*Unified Extensible Firmware Interface*]) está en una memoria flash de la placa. Su configuración se guarda en una memoria **CMOS** (*Complementary Metal-Oxide-Semiconductor*, el tipo de chip que guarda la configuración) que mantiene una **pila** (CR2032, de 3 V), que también mantiene el reloj.
- **Conectores internos:** **SATA** (*Serial ATA*; discos; el antiguo IDE [*Integrated Drive Electronics*, la interfaz de disco antigua] ya no se usa), **M.2** (SSD, sobre todo **NVMe**, *Non-Volatile Memory Express*), alimentación (24 pines para la placa, 4/8 para el procesador), ventiladores, USB (*Universal Serial Bus*) y panel frontal. **Externos:** USB (A y C), HDMI (*High-Definition Multimedia Interface*) y DisplayPort, red RJ45 (*Registered Jack 45*, el conector del cable de red), audio, Thunderbolt (por USB-C).

**Compara**

| | SSD SATA | SSD NVMe (M.2) |
|---|---|---|
| Conexión | Bus SATA | PCI Express |
| Velocidad aproximada | Unos 550 MB/s | Varios GB/s |

**En el libro:** Paraninfo, capítulo 1: 1.3 (p. 37, Figura 1.36), para el chipset; 1.3.3 «Placa base o *motherboard*» (pp. 40–41), con la Figura 1.40 (zócalo, ranuras de RAM y PCIe [*PCI Express*], zócalos M.2, SATA, alimentación, chipset y pila), los factores de forma, con ATX, Micro-ATX y Mini-ITX y sus medidas (p. 41), los conectores de alimentación y los conectores internos SATA e IDE; 1.3.5 «CPU o microprocesador» (p. 45), para el zócalo PGA o LGA; 1.3.6, «Ranuras y puertos de expansión diversos» (p. 51), para los tipos de PCIe; 1.3.7 (pp. 52–53, Figuras 1.53 y 1.54), para los conectores externos; y 1.3.10 (p. 61), para el firmware en memoria flash, la CMOS y la pila. Que el chipset decida qué procesadores, cuánta RAM y qué puertos admite la placa, que la pila mantenga el reloj y las velocidades de SATA y NVMe no aparecen en el libro.

---

## 5. Almacenamiento, fuente y periféricos

**En una frase:** el almacenamiento guarda los datos aunque se apague el equipo, la fuente da la energía y los periféricos comunican el equipo con el exterior.

**Lo que tienes que saber**

- **Almacenamiento:** **SSD** (flash, sin piezas móviles, rápido y resistente), **disco duro** magnético (más lento, pero barato por GB: copias de seguridad), **ópticos** (CD [*Compact Disc*], DVD [*Digital Versatile Disc*], Blu-ray, en desuso) y memorias **USB** y **SD** (*Secure Digital*, las tarjetas de memoria).
- La **fuente de alimentación** convierte la corriente alterna de la red (230 V) en continua de **3,3 V, 5 V y 12 V**, protege frente a picos y ayuda a sacar el calor.
- **Periféricos:** son los medios por los que se comunican la persona usuaria y el sistema. De **entrada** (teclado, ratón, micrófono), de **salida** (pantalla, impresora, altavoces) y de **entrada/salida** (pantalla táctil, impresora multifunción, discos, tarjeta de red).
- Un **adaptador** conecta un periférico a un conector distinto (USB-C a HDMI, por ejemplo).

**Compara**

| | SSD | Disco duro (HDD) |
|---|---|---|
| Piezas móviles | No | Sí (platos y cabezal) |
| Velocidad | Mucho mayor | Menor |
| Precio por GB | Mayor | Menor |

**En el libro:** Paraninfo, capítulo 1: 1.3.6 «Memorias auxiliares y dispositivos de almacenamiento» (pp. 46–47), para los ópticos (CD y DVD), las tarjetas de memoria, los pendrives USB, el disco duro magnético con sus discos y su cabezal, y el SSD con memoria flash; 1.3.2 «Fuente de alimentación» (p. 38), para la conversión de alterna a continua de varios voltajes; y 1.3.7 «Periféricos» (pp. 52–55), para la definición y los tres tipos. El Blu-ray, el precio por GB, las tensiones concretas de la fuente (3,3 V, 5 V y 12 V) y sus otras funciones, y los adaptadores no aparecen en 1.3.

---

## 6. Controladores (*drivers*)

**En una frase:** el driver es el programa que explica al sistema operativo cómo manejar un dispositivo.

**Lo que tienes que saber**

- Sin su driver, el sistema operativo no sabe usar un dispositivo, o lo usa a medias.
- Los sistemas actuales traen muchos drivers y los instalan solos al conectar el dispositivo (**Plug and Play**).
- Conviene instalar los del fabricante para la gráfica, la red y la placa, y siempre los de la versión del sistema y la arquitectura (64 bits) adecuadas.
- En **Windows**: el **Administrador de dispositivos** muestra cada dispositivo; un aviso amarillo indica que le falta el driver o falla. Desde ahí se actualiza, se desactiva o se desinstala.
- En **Linux**: la mayoría de drivers vienen con el kernel. `lspci`, `lsusb` y `sudo lshw` muestran el hardware detectado.

---

## 7. El software

**En una frase:** el software son los programas, y se clasifica según para qué sirve.

**Lo que tienes que saber**

- **De sistema:** hace funcionar el equipo (sistema operativo, firmware, drivers, utilidades, software de virtualización como VirtualBox).
- **De programación:** sirve para crear programas (editores, compiladores e IDE, *Integrated Development Environment*, entornos de desarrollo).
- **De aplicación:** lo que usa la persona para su trabajo (ofimática, como LibreOffice o Microsoft Office; navegador; juegos).
- Para ejecutarse, un programa pasa del almacenamiento a la **RAM**, y de ahí la CPU lee sus instrucciones.

---

## 8. La puesta en marcha

**En una frase:** al encender, el firmware comprueba el hardware (POST, *Power-On Self-Test*, autoprueba de encendido) y después busca desde dónde arrancar el sistema.

**Lo que tienes que saber**

- El arranque desde el equipo apagado se llama *bootstrapping*, *boot* o *booting*.
- La fuente da tensión y se carga desde una memoria flash el **firmware** de la placa, encargado de comprobar el hardware: la **UEFI** (*Unified Extensible Firmware Interface*) en los equipos actuales, a la que por costumbre se sigue llamando BIOS, o la **BIOS** (*Basic Input/Output System*) en los antiguos.
- Lo primero es el **POST** (*Power-On Self Test*, autocomprobación de arranque): comprueba procesador, memoria y gráfica.
- Si algo falla, avisa con **pitidos** cortos y largos o **códigos** en la pantalla o en la placa; varían según el fabricante y su significado está en su manual.
- Después inicializa el resto de dispositivos y busca el sistema en el **orden de arranque** configurado.
- Con una tecla al encender, antes de que se cargue el sistema operativo, se entra en la **configuración del firmware** (Supr, F2…) o en su **menú de arranque** (F12, F8…), según el fabricante.

**En el libro:** Paraninfo, capítulo 1, 1.3.10 «Proceso de arranque del sistema informático» (pp. 61–64): el nombre del arranque, la UEFI y la BIOS, el POST y el recuadro «Sabías que» de los pitidos (p. 61); el orden de arranque, en el que el firmware busca el gestor de arranque (*bootloader*) en la unidad indicada (p. 62); «Entrar en la BIOS UEFI» (pp. 62–63), con la tecla antes de que se cargue el sistema operativo, que depende del fabricante: Supr, F2, F1, F10 o F12 (p. 63); y la prioridad de arranque en la UEFI (p. 63, Figura 1.71). Qué comprueba el POST, los códigos de error y el menú de arranque no aparecen en el libro.

---

## 9. Seguridad y prevención de riesgos

**En una frase:** trabajar con ordenadores tiene riesgos (posturas, vista, electricidad) que se previenen con normas sencillas.

**Lo que tienes que saber**

- La norma general es la **Ley 31/1995 de Prevención de Riesgos Laborales**; para los puestos con ordenador, el **Real Decreto 488/1997** (pantallas de visualización).
- La empresa evalúa los riesgos, informa y forma; el trabajador usa bien los equipos y las protecciones y no anula los dispositivos de seguridad.
- **Puesto con pantalla:** pantalla sin reflejos, a la altura de los ojos o algo por debajo y a más de 40 cm; teclado separado, con espacio delante para apoyar las manos; silla regulable con apoyo lumbar; pies apoyados; buena luz.
- **Electricidad:** desconectar el equipo antes de abrirlo, descargarse de electricidad estática (pulsera antiestática) antes de tocar componentes, manos secas y no mover equipos encendidos.

---

## 10. Breve historia de los ordenadores

**En una frase:** los ordenadores han pasado de ocupar una sala a caber en un bolsillo porque cada generación usó una pieza electrónica más pequeña, más rápida, más barata y que gasta menos.

**Lo que tienes que saber**

- **Antes de la electrónica:** máquinas mecánicas de calcular, como la de Pascal (siglo XVII); la **máquina analítica** de Charles Babbage (siglo XIX), un diseño que ya tenía unidad de cálculo, memoria, entrada y salida, para la que Ada Lovelace escribió el primer programa; y las **tarjetas perforadas** de Hollerith para el censo de Estados Unidos de 1890, que se usaron como entrada de datos hasta los años 70.
- Las **generaciones** se cuentan por la pieza con la que se fabrica el procesador:

  | Generación | Años (aprox.) | Pieza | Un ejemplo |
  |---|---|---|---|
  | 1ª | 1940–1956 | **Válvulas de vacío**: enormes, gastan mucho y se funden | **ENIAC** (1946): unas 18 000 válvulas y 27 toneladas |
  | 2ª | 1956–1964 | **Transistor** (inventado en 1947): más pequeño, fiable y frío | IBM 7090 |
  | 3ª | 1964–1971 | **Circuito integrado**: muchos transistores en un solo chip | IBM System/360 (1964) |
  | 4ª | 1971–hoy | **Microprocesador**: toda la CPU en un chip | Intel 4004 (1971), el IBM PC (1981) |

- Hay libros que añaden una **5ª generación**, la de los equipos con muchos procesadores en paralelo y la inteligencia artificial.
- **Hitos que hay que reconocer:**
  - **1945**, el **modelo de Von Neumann**: el programa se guarda en la memoria, junto a los datos, en lugar de cablearlo ([apartado 1](#1-el-sistema-informático)). Es la base de todos los ordenadores desde entonces.
  - **1965**, la **ley de Moore**: el número de transistores de un chip se duplica cada dos años, más o menos. Por eso cada equipo nuevo es más potente que el anterior.
  - **1981**, el **IBM PC**, el ordenador personal del que vienen los PC actuales (x86); **1984**, el Apple Macintosh, con ratón y ventanas.
  - **1991**, la primera versión de **Linux**; en esos años nace también la **web**.
  - **2007**, el primer **iPhone**, y con él el móvil como ordenador de bolsillo, con procesador **ARM** ([apartado 2](#2-el-procesador)).

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1, 1.1.1 «Breve introducción histórica».

---

## 11. Tipos de sistemas informáticos

**En una frase:** todos los sistemas informáticos siguen el mismo modelo de Von Neumann, pero se clasifican por su tamaño y potencia y por el uso para el que están hechos.

**Lo que tienes que saber**

- **Por tamaño y uso**, de más a menos potente:

  | Tipo | Para qué | Cómo es |
  |---|---|---|
  | **Supercomputador** | Cálculo científico: el tiempo, la física, entrenar modelos de inteligencia artificial | Miles de procesadores trabajando a la vez, en armarios que ocupan una sala. El más potente de España es el MareNostrum, del Barcelona Supercomputing Center; la lista TOP500 ordena los 500 más potentes del mundo |
  | **Mainframe** (gran ordenador) | Bancos, aseguradoras, administraciones: millones de operaciones al día, sin pararse nunca | Un equipo grande, con piezas duplicadas para no fallar |
  | **Servidor** | Da un servicio a otros equipos por la red: páginas web, archivos, correo, bases de datos | Sin pantalla ni teclado, en un armario (*rack*), con fuentes y discos duplicados y memoria con corrección de errores. Puede ser también una máquina virtual |
  | **Ordenador personal** | El trabajo de una persona | **Sobremesa** (se puede ampliar y reparar por piezas) o **portátil** (con batería, más integrado y menos ampliable) |
  | **Dispositivo móvil** | Llevarlo encima | Tableta, móvil, reloj inteligente: procesador ARM, batería y todo en un solo chip ([El equipo por dentro, apartado 9](apuntes-el-equipo-por-dentro.md#9-el-hardware-de-los-dispositivos-móviles)) |
  | **Sistema embebido** (o empotrado) | Una sola tarea, dentro de otro aparato | Un ordenador pequeño en un router, una lavadora, un coche, una televisión o un ascensor; casi nunca se ve |

- **Por el propósito:** de **propósito general**, que ejecutan cualquier programa que se les instale (un PC, un servidor, un móvil), o de **propósito específico**, hechos para una tarea (un sistema embebido, una consola de videojuegos).
- **Por cómo representan los datos:** **digitales** (con números, en binario: todos los ordenadores actuales), **analógicos** (con magnitudes continuas, como una tensión) e **híbridos**.
- Un servidor y un PC tienen las mismas piezas (procesador, memoria, almacenamiento, red); lo que cambia es su tamaño, su fiabilidad y que el servidor está pensado para atender a muchos a la vez.
- Windows sabe de qué tipo es el equipo: en PowerShell, `(Get-CimInstance Win32_ComputerSystem).PCSystemType` da `1` en un sobremesa, `2` en un portátil y `4` en un servidor.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1, 1.1.2 «Clasificación de los sistemas informáticos».

---

## 12. Cómo ejecuta un programa la CPU

**En una frase:** la CPU repite sin parar el **ciclo de instrucción**: busca en la memoria la siguiente instrucción, la interpreta y la ejecuta.

**Lo que tienes que saber**

- Los **elementos funcionales** del modelo de Von Neumann son la **CPU** (unidad de control, ALU y registros), la **memoria principal**, las **unidades de entrada/salida** y los **buses** que los unen ([apartado 1](#1-el-sistema-informático) y [apartado 2](#2-el-procesador)).
- Cada instrucción pasa por tres fases:

  | Fase | Qué pasa | Quién lo hace |
  |---|---|---|
  | **1. Búsqueda** | El **contador de programa** (PC, *Program Counter*) dice en qué dirección está la instrucción. Esa dirección sale por el **bus de direcciones**, la instrucción llega por el **bus de datos** y se guarda en el **registro de instrucción**. El PC pasa a la siguiente | Unidad de control |
  | **2. Decodificación** | Se interpreta la instrucción: qué operación es y con qué datos | Unidad de control |
  | **3. Ejecución** | Se hace la operación: una cuenta o una comparación en la ALU, o leer o escribir un dato en la memoria. El resultado queda en un registro o en la memoria | ALU y registros |

- La **frecuencia** del procesador (GHz) es el ritmo del reloj que marca estas fases: 3 GHz son 3000 millones de ciclos por segundo.
- Una **interrupción** corta el ciclo: la CPU guarda dónde estaba, atiende al periférico que ha avisado (una tecla, un paquete de red) y vuelve a donde lo dejó.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1, 1.1.3 «Arquitectura de un ordenador y elementos funcionales».

---

## 13. Instalar y configurar periféricos

**En una frase:** instalar un periférico es conectarlo y que el sistema le ponga su driver; configurarlo es ajustar cómo funciona para la persona que lo usa.

**Lo que tienes que saber**

- **Clasificación:** de **entrada**, de **salida** y de **entrada/salida** ([apartado 5](#5-almacenamiento-fuente-y-periféricos)). Los de **almacenamiento** (disco externo, pendrive, tarjeta SD) se leen y se escriben, así que son de entrada/salida, pero se suelen poner en un grupo aparte porque guardan los datos.
- **Cómo se reconoce un periférico.** Al conectarlo, el periférico se presenta con dos números: el del **fabricante** (*Vendor ID*, VID) y el del **producto** (*Product ID*, PID). El sistema busca el driver que corresponde a esos dos números: es el **Plug and Play** ([apartado 6](#6-controladores-drivers)).
  - En **Windows**, se ven en el **Administrador de dispositivos** → propiedades del dispositivo → pestaña **Details** (*Detalles*) → **Hardware Ids** (*Id. de hardware*): `USB\VID_046D&PID_C077` es el fabricante `046D` y el producto `C077`. En los de PCI Express sale `PCI\VEN_…&DEV_…`.
  - En **Linux**, `lsusb` muestra los mismos dos números de cada dispositivo USB (`ID 046d:c077`), y `lspci`, los conectados por PCI Express.
- **De dónde sale el driver:** del propio sistema (la mayoría), de Windows Update o de la web del fabricante. Nunca de una web desconocida: un driver se ejecuta con todos los permisos del sistema.
- **Una impresora** se instala con tres cosas: el **driver** (cómo convertir lo que se imprime en lo que entiende esa impresora), el **puerto** (por dónde se le envía: USB, la red o, en una impresora virtual, un archivo) y un **nombre**. Lo que se manda a imprimir espera en su **cola de impresión**. Una de ellas es la **predeterminada**, la que se usa si no se elige otra.
  - **Microsoft Print to PDF** es una **impresora virtual**: su driver crea un archivo PDF (*Portable Document Format*) en lugar de imprimir en papel, y su puerto, `PORTPROMPT:`, pregunta el nombre del archivo.
  - En PowerShell, `Get-Printer` lista las impresoras con su driver y su puerto.
- **Configurar** es cambiar cómo funciona el periférico, sin tocar el driver: en el **ratón**, la velocidad del puntero o qué botón es el principal; en el **teclado**, la **distribución** (qué carácter da cada tecla: la española tiene la Ñ; con `Windows + Espacio` se cambia entre las instaladas); en la **pantalla**, la resolución y la escala. Se guarda para cada usuario.
- **En una máquina virtual:** VirtualBox le puede **pasar** un dispositivo USB del ordenador (menú **Devices → USB**, *Dispositivos → USB*). Mientras lo tiene la máquina, Windows deja de verlo, y la máquina lo reconoce con sus propios drivers, como si estuviera conectado a ella.
- Un periférico de almacenamiento se **expulsa** antes de desconectarlo, para que el sistema termine de escribir en él.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1, 1.3.7 «Periféricos» (p. 52; son las páginas impresas, en el lector hay que sumar 12): los tres tipos y que se conectan con conectores y cables o por *bluetooth*. Síntesis, *Sistemas informáticos*, capítulo 1: los controladores de dispositivos en Windows y en Ubuntu. Los números de fabricante y producto, las impresoras virtuales y pasar un USB a una máquina virtual no aparecen en Paraninfo.
