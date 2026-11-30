# SI · UD1 · Sistemas informáticos: hardware y software

Lo básico que hay que saber de la UD1. Cada apartado tiene la idea clave, lo que tienes que saber y, cuando hay conceptos que se confunden, una tabla para compararlos. Las preguntas para comprobar que lo entiendes están en el [cuestionario C1](../cuestionarios/C1.md), en «Cuestiones sobre los apuntes». Lo de los apartados 1, 2, 3, 5, 6 y 7 se practica en [Hardware y software del equipo](practicas/01-hardware-y-software-del-equipo.md), y lo de los apartados 4, 8 y 9, en [Montaje y puesta en marcha](practicas/04-montaje-y-puesta-en-marcha.md).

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
