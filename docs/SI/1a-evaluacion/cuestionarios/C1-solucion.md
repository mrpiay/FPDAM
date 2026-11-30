# SI · Cuestionario C1 · soluciones

Entre paréntesis, dónde está la respuesta para repasarla.

## Sistemas de numeración

**1.** Convierte el número decimal 45 a binario y a hexadecimal. Explica cómo lo haces.

**Respuesta.** *([práctica Sistemas de numeración](../UD1-hardware-y-software/practicas/02-sistemas-de-numeracion.md))* **45 = `101101` en binario = `2D` en hexadecimal.** A binario, se divide entre 2 una y otra vez y se apuntan los restos: 45 / 2 = 22, resto 1; 22 / 2 = 11, resto 0; 11 / 2 = 5, resto 1; 5 / 2 = 2, resto 1; 2 / 2 = 1, resto 0; 1 / 2 = 0, resto 1. Los restos, leídos de abajo arriba, dan `101101`. Comprobación: 32 + 8 + 4 + 1 = 45. A hexadecimal, se agrupan los bits de 4 en 4 desde la derecha (`0010 1101`) y cada grupo es una cifra: `0010` = 2 y `1101` = 13 = D. También se puede dividir entre 16: 45 / 16 = 2, resto 13 (D).

**2.** Convierte el número binario `11010110` a decimal y a hexadecimal. ¿Por qué el paso de binario a hexadecimal se hace de 4 en 4 bits?

**Respuesta.** *([práctica Sistemas de numeración](../UD1-hardware-y-software/practicas/02-sistemas-de-numeracion.md))* **`11010110` = 214 en decimal = `D6` en hexadecimal.** A decimal, se suma el peso de cada posición con un 1: 128 + 64 + 16 + 4 + 2 = 214. A hexadecimal: `1101 0110`, y `1101` = 13 = D, `0110` = 6. Se agrupa de 4 en 4 porque con 4 bits hay exactamente 16 combinaciones (de `0000` a `1111`), las mismas que cifras tiene el hexadecimal (de 0 a F): cada cifra hexadecimal es un grupo de 4 bits.

**3.** Convierte el número hexadecimal `3F` a binario y a decimal. Una dirección MAC (*Media Access Control*, la dirección física de la tarjeta) se escribe con 12 cifras hexadecimales: ¿cuántos bits tiene?

**Respuesta.** *([práctica Sistemas de numeración](../UD1-hardware-y-software/practicas/02-sistemas-de-numeracion.md); [El equipo por dentro, apartado 5](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#5-tarjetas-de-expansión))* **`3F` = `0011 1111` en binario = 63 en decimal.** Cada cifra se pasa a sus 4 bits: 3 = `0011` y F = 15 = `1111`. En decimal: 3 × 16 + 15 = 63. Una MAC tiene 12 × 4 = **48 bits**.

**4.** Suma en binario `10110110` + `01011011`, con sus acarreos. Comprueba el resultado pasándolo todo a decimal. ¿Qué pasa si el resultado se tiene que guardar en solo 8 bits?

**Respuesta.** *([práctica Sistemas de numeración](../UD1-hardware-y-software/practicas/02-sistemas-de-numeracion.md))* Se suma de derecha a izquierda, como en decimal: 0 + 0 = 0, 0 + 1 = 1, 1 + 1 = 0 y se lleva 1, y 1 + 1 + 1 (con el acarreo) = 1 y se lleva 1.

```
  1111111       ← acarreos
   10110110
 + 01011011
 ----------
  100010001
```

El resultado es **`100010001`**, con 9 bits. En decimal: `10110110` = 182, `01011011` = 91, y 182 + 91 = 273 = 256 + 16 + 1 = `100010001`. Si solo hay 8 bits, el último acarreo no cabe y se pierde (**desbordamiento**): queda `00010001` = 17, un resultado equivocado. Con 8 bits, el número más grande es `11111111` = 255.

## El sistema informático y el procesador

**5.** ¿En qué se diferencian el modelo de Von Neumann y el de Harvard? ¿Qué viaja por cada uno de los tres buses del sistema?

**Respuesta.** *([UD1, apartado 1](../UD1-hardware-y-software/apuntes.md#1-el-sistema-informático))* En Von Neumann, las instrucciones y los datos están en la misma memoria y van por el mismo camino; en Harvard, en memorias y caminos separados, así que puede leer una instrucción y un dato a la vez. Por el bus de **datos** viajan los datos (y, en Von Neumann, también las instrucciones); por el de **direcciones**, la posición de memoria a la que se quiere acceder; por el de **control**, las señales que coordinan (leer, escribir, reloj, interrupciones…).

**6.** ¿Cuáles son las tres partes de la CPU (*Central Processing Unit*, unidad central de proceso) y qué hace cada una? ¿Qué guarda el contador de programa?

**Respuesta.** *([UD1, apartado 2](../UD1-hardware-y-software/apuntes.md#2-el-procesador))* La **unidad de control** lee e interpreta cada instrucción y da las órdenes; la **ALU** hace las operaciones aritméticas y lógicas; los **registros** son memorias diminutas y muy rápidas dentro de la CPU. El contador de programa guarda la dirección de la **siguiente instrucción** que hay que ejecutar.

**7.** En el Administrador de tareas, un procesador muestra 8 núcleos y 16 procesadores lógicos. ¿Qué es un núcleo y qué es un procesador lógico? ¿Cuántos hilos lleva cada núcleo? ¿Qué muestra tu equipo?

**Respuesta.** *([El equipo por dentro, apartado 2](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#2-el-procesador-en-detalle); [práctica Mi equipo por dentro](../UD1-hardware-y-software/practicas/03-mi-equipo-por-dentro.md), paso 1)* Un **núcleo** es una CPU completa dentro del chip, que ejecuta su propio programa a la vez que las demás. Un **procesador lógico** es cada unidad de procesamiento que el sistema operativo reconoce y puede utilizar para ejecutar hilos de software: con 2 hilos por núcleo, el sistema reconoce el doble de procesadores lógicos que núcleos. Con 8 núcleos y 16 procesadores lógicos, cada núcleo lleva **2 hilos**. La última parte depende de cada equipo: los datos son los de *Rendimiento → CPU* del propio ordenador.

## La memoria

**8.** Ordena de más rápida a más lenta: RAM (*Random Access Memory*, memoria de acceso aleatorio), caché L3, SSD (*Solid State Drive*, unidad de estado sólido), registros, caché L1. ¿Cuáles se borran al apagar el equipo?

**Respuesta.** *([UD1, apartado 3](../UD1-hardware-y-software/apuntes.md#3-la-memoria))* Registros → caché L1 → caché L3 → RAM → SSD. Se borran al apagar los registros, las cachés y la RAM (son volátiles); el SSD no.

**9.** Un compañero quiere ampliar la RAM de su ordenador, que lleva DDR4 (*Double Data Rate*, doble tasa de datos). ¿Puede ponerle un módulo DDR5? ¿Qué cuatro características de un módulo de RAM tiene que mirar?

**Respuesta.** *([UD1, apartado 3](../UD1-hardware-y-software/apuntes.md#3-la-memoria))* No: DDR4 y DDR5 no son intercambiables (la muesca está en distinto sitio y la placa solo admite un tipo). Tiene que mirar el **tipo** (DDR4), la **capacidad** (GB), la **velocidad** (MT/s, *megatransferencias por segundo*) y la **latencia** (CL, *CAS Latency*, la latencia en ciclos), además de que sea del formato adecuado (DIMM [*Dual In-line Memory Module*] en sobremesa, SO-DIMM [*Small Outline DIMM*, el módulo pequeño de los portátiles] en portátil). Para el doble canal, mejor módulos iguales.

**10.** La memoria de un portátil aparece así: DDR4, 3200 MT/s, ranuras usadas 1 de 2, factor de forma SODIMM. ¿A cuántos MHz va su reloj, y por qué? ¿Se puede ampliar? ¿Qué módulo habría que comprar? ¿Qué querría decir que el factor de forma fuera *Row of chips*?

**Respuesta.** *([El equipo por dentro, apartado 3](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle); [práctica Mi equipo por dentro](../UD1-hardware-y-software/practicas/03-mi-equipo-por-dentro.md), pasos 1 y 7)* El reloj va a **1600 MHz**: la DDR hace dos transferencias por ciclo, así que los MT/s son el doble de los MHz (3200 / 2). **Se puede ampliar**: hay una ranura libre. Habría que comprar un módulo **DDR4 SO-DIMM** (SO-DIMM porque es un portátil), de **3200 MT/s**, y mejor de la misma capacidad que el que tiene, para que funcionen en doble canal. *Row of chips* querría decir que la memoria va **soldada** a la placa: no hay módulos ni ranuras, y no se puede ampliar.

**11.** Calcula la latencia en nanosegundos de una DDR5-6000 CL30 y de una DDR4-3200 CL16. ¿Cuál responde antes? ¿Por qué no basta con comparar el CL?

**Respuesta.** *([El equipo por dentro, apartado 3](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle))* DDR5-6000: el reloj va a 3000 MHz, un ciclo dura 1 / 3000 MHz ≈ 0,333 ns, y 30 ciclos son **10 ns**. DDR4-3200: 1600 MHz, 0,625 ns por ciclo, y 16 ciclos son **10 ns**. **Responden igual de rápido.** No basta con el CL porque es un número de **ciclos**, y lo que dura un ciclo depende de la frecuencia: una memoria más rápida tiene ciclos más cortos, y un CL más alto puede ser el mismo tiempo.

## Placa base, caja, fuente y almacenamiento

**12.** ¿Qué decide el chipset de una placa base? ¿Y el zócalo? Si un procesador nuevo no se puede montar en una placa, ¿qué no se comprobó?

**Respuesta.** *([UD1, apartado 4](../UD1-hardware-y-software/apuntes.md#4-la-placa-base))* El **chipset** decide qué procesadores, cuánta RAM y qué puertos y ranuras admite la placa. El **zócalo** es el conector físico del procesador (LGA [*Land Grid Array*] o PGA [*Pin Grid Array*]). Si no se puede montar, no se comprobó que el zócalo y el chipset de la placa admiten ese procesador.

**13.** ¿Se puede montar una placa Mini-ITX en una caja ATX (*Advanced Technology eXtended*)? ¿Y una ATX en una caja para Mini-ITX? ¿Qué conector de la fuente alimenta la placa base y cuál el procesador? ¿Qué pasa si la fuente no tiene potencia suficiente?

**Respuesta.** *([El equipo por dentro, apartado 1](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#1-caja-fuente-y-placa-que-todo-encaje))* **Sí**: una caja ATX admite placas más pequeñas del mismo estándar (Micro-ATX, Mini-ITX), porque coinciden los tornillos. **No** al revés: una placa ATX no cabe en una caja para Mini-ITX. La placa se alimenta con el conector **ATX de 24 pines** y el procesador, con el de **4 u 8 pines** (EPS, *Entry-level Power Supply*). Si la fuente no tiene potencia suficiente, el equipo no arranca o se apaga cuando trabaja con carga.

**14.** Para el disco del sistema, ¿qué elegirías: un SSD NVMe (*Non-Volatile Memory Express*), un SSD SATA (*Serial ATA*) o un disco duro? ¿Y para guardar copias de seguridad de mucha capacidad? ¿Por qué?

**Respuesta.** *([UD1, apartados 4 y 5](../UD1-hardware-y-software/apuntes.md#5-almacenamiento-fuente-y-periféricos))* Para el sistema, un **SSD NVMe**: es el más rápido (varios GB/s frente a unos 550 MB/s del SATA), y el sistema arranca y abre los programas antes. Para copias de seguridad grandes, un **disco duro**: es más lento, pero mucho más barato por GB.

**15.** ¿Con qué herramienta de Windows se ven el fabricante y el modelo de la placa base y la versión del firmware? ¿Y si el disco es HDD (*Hard Disk Drive*, disco duro), SSD o SSD NVMe? ¿Qué diferencia hay entre un SSD SATA y uno NVMe?

**Respuesta.** *([El equipo por dentro, apartados 4 y 7](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo); [práctica Mi equipo por dentro](../UD1-hardware-y-software/practicas/03-mi-equipo-por-dentro.md), paso 2)* La placa base y el firmware se ven en **Información del sistema** (`msinfo32`): *Fabricante* y *Producto de placa base*, y *Versión y fecha de BIOS* (*Basic Input/Output System*, sistema básico de entrada y salida). El tipo de disco, en el **Administrador de tareas**, *Rendimiento → Disco*: el campo *Tipo*. Un SSD **SATA** usa el bus SATA y llega a unos 550 MB/s; un SSD **NVMe** va por **PCI Express** (*Peripheral Component Interconnect Express*), en formato M.2, y llega a varios GB/s.

**16.** Una pequeña empresa quiere que, si se estropea un disco de su servidor, no se pierda nada. ¿Qué RAID (*Redundant Array of Independent Disks*, conjunto redundante de discos) usaría con 2 discos? ¿Y con 3? ¿Por qué un RAID no sustituye a las copias de seguridad?

**Respuesta.** *([El equipo por dentro, apartado 4](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#4-el-almacenamiento-en-detalle))* Con 2 discos, **RAID 1** (espejo): los dos tienen los mismos datos y, si uno falla, el otro sigue. Con 3 discos, **RAID 5**: reparte los datos y la paridad y aguanta el fallo de un disco, con más capacidad útil que un espejo. Un RAID no es una copia de seguridad porque protege del fallo de un disco, no de los errores: si se borra o se estropea un archivo, se borra o se estropea en todos los discos a la vez.

## Periféricos y controladores

**17.** ¿Qué es un driver? ¿Qué significa Plug and Play? En Windows, ¿dónde se ve si a un dispositivo le falta el driver?

**Respuesta.** *([UD1, apartado 6](../UD1-hardware-y-software/apuntes.md#6-controladores-drivers))* Un driver es el programa que explica al sistema operativo cómo manejar un dispositivo. **Plug and Play** significa que, al conectarlo, el sistema lo reconoce e instala su driver solo. En Windows se ve en el **Administrador de dispositivos**: un aviso amarillo indica que falta el driver o que falla.

**18.** Un pendrive USB (*Universal Serial Bus*) 3.2 Gen 1 se conecta a un puerto USB 2.0: ¿a qué velocidad máxima funciona? ¿Cómo se distinguen esos puertos a simple vista? Clasifica como de entrada, de salida o de entrada/salida: una pantalla táctil, una *webcam*, una impresora multifunción, unos altavoces y un móvil conectado al ordenador.

**Respuesta.** *([El equipo por dentro, apartado 6](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#6-periféricos-y-conectores))* A la velocidad del más lento: **480 Mb/s**, la de USB 2.0. Por fuera, el puerto USB 2.0 suele ser **negro** (o blanco) y el USB 3.2 Gen 1, **azul**. **Entrada:** la *webcam*. **Salida:** los altavoces. **Entrada/salida:** la pantalla táctil (muestra y recibe), la impresora multifunción (imprime y escanea) y el móvil conectado (envía y recibe datos).

**19.** Un móvil Android aparece en Windows en *Dispositivos portátiles* en el modo de transferencia de archivos, y en *Adaptadores de red* en el de compartir conexión. ¿Por qué? En la práctica [Mi equipo por dentro](../UD1-hardware-y-software/practicas/03-mi-equipo-por-dentro.md), ¿con qué órdenes se ve en la máquina virtual, y qué cambia al cambiar de modo?

**Respuesta.** *([El equipo por dentro, apartado 6](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#el-móvil-como-periférico); [práctica Mi equipo por dentro](../UD1-hardware-y-software/practicas/03-mi-equipo-por-dentro.md), pasos 5 y 6)* Porque, según el modo que se elige en el móvil, **el móvil se presenta como un dispositivo distinto**: en transferencia de archivos, como un dispositivo portátil (MTP); al compartir conexión, como una **tarjeta de red**. Para el sistema son dispositivos distintos, cada uno con su driver. En la máquina virtual se ve con `lsusb` (el fabricante y el producto, con sus números `ID fabricante:producto`) y `sudo dmesg` (lo que vio el kernel al conectarlo). Al cambiar a compartir conexión, cambia el **número de producto** de `lsusb` y aparece una **tarjeta de red nueva** en `ip -br link`.

## El software

**20.** Di de qué tipo es cada uno de estos programas (de sistema, de programación o de aplicación): VirtualBox, un navegador web, el compilador `javac`, el firmware UEFI (*Unified Extensible Firmware Interface*), LibreOffice y VS Code.

**Respuesta.** *([UD1, apartado 7](../UD1-hardware-y-software/apuntes.md#7-el-software))* De sistema: VirtualBox y el firmware UEFI. De programación: el compilador `javac` y VS Code. De aplicación: el navegador y LibreOffice.

## El hardware de una máquina virtual

**21.** En la máquina virtual, `lscpu` muestra el mismo modelo de procesador que tu ordenador, pero `lspci` muestra una gráfica `VMware SVGA II` y un chipset `440FX`, y `lsblk` un disco `VBOX HARDDISK`. ¿Por qué coincide el procesador y lo demás no? ¿Por qué la MAC y la IP (*Internet Protocol*, la dirección en la red) de la máquina no coinciden con las de `ipconfig`, y dónde se mira cada una?

**Respuesta.** *([El equipo por dentro, apartado 7](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#7-ver-el-hardware-de-un-equipo); [UD2, apartado 5](../UD2-sistemas-operativos-instalacion/apuntes.md#5-máquinas-virtuales); [Las tarjetas de red con una máquina virtual, apartados 1 y 2](../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#2-dónde-se-mira-cada-cosa-con-un-ejemplo); [práctica Mi equipo por dentro](../UD1-hardware-y-software/practicas/03-mi-equipo-por-dentro.md), paso 4)* El **procesador** de la máquina virtual es el real: el hipervisor deja que la máquina ejecute sus instrucciones directamente en él (virtualización por hardware), aunque solo con los procesadores que se le dieron. El resto del hardware lo **simula** VirtualBox: la gráfica, el chipset y el disco son dispositivos virtuales, que no existen en el ordenador. El disco, por ejemplo, es el archivo `.vdi`. Con la red pasa lo mismo: la máquina tiene su propia tarjeta, inventada por VirtualBox, con su MAC (empieza por `08:00:27`, el fabricante VirtualBox) y su IP (`10.0.2.15` en NAT, *Network Address Translation*, traducción de direcciones de red), distintas de las de la tarjeta real. `ipconfig` en Windows muestra la tarjeta real; la de la máquina se mira en VirtualBox (**Settings → Network → Adapter 1 → Advanced**) y en Ubuntu con `ip -br link` (MAC) e `ip -br addr` (IP), y esos dos coinciden.

## La puesta en marcha y el firmware

**22.** ¿Qué es el POST (*Power-On Self-Test*, autoprueba de encendido)? Al encender un ordenador pita y no da imagen: ¿en qué momento de la puesta en marcha falla y dónde se mira qué significan esos pitidos?

**Respuesta.** *([UD1, apartado 8](../UD1-hardware-y-software/apuntes.md#8-la-puesta-en-marcha))* El POST (*Power-On Self Test*, autocomprobación al encender) es la comprobación del hardware que hace el firmware al encender (procesador, memoria, gráfica). Si pita y no da imagen, falla en el **POST**, antes de buscar el sistema. El significado de los pitidos está en el **manual del fabricante** de la placa; suelen indicar fallo de la memoria o de la gráfica.

## Seguridad y prevención de riesgos

**23.** Di tres normas de un puesto de trabajo con pantalla y dos precauciones antes de cambiar un componente dentro de un ordenador. ¿Qué norma regula los puestos con pantallas?

**Respuesta.** *([UD1, apartado 9](../UD1-hardware-y-software/apuntes.md#9-seguridad-y-prevención-de-riesgos))* Por ejemplo: pantalla sin reflejos, a la altura de los ojos o algo por debajo y a más de 40 cm; teclado con espacio delante para apoyar las manos; silla regulable con apoyo lumbar y pies apoyados. Antes de cambiar un componente: apagar y desenchufar el equipo, y descargarse de electricidad estática (pulsera antiestática). Los puestos con pantallas los regula el **Real Decreto 488/1997**, dentro de la Ley 31/1995 de Prevención de Riesgos Laborales.

**24.** Escribe en orden los pasos para cambiar un módulo de RAM de un ordenador de sobremesa con seguridad. ¿Por qué no se debe abrir nunca la fuente de alimentación?

**Respuesta.** *([El equipo por dentro, apartado 8](../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#8-mantenimiento-y-seguridad-al-manipular-un-equipo); [UD1, apartado 9](../UD1-hardware-y-software/apuntes.md#9-seguridad-y-prevención-de-riesgos))* Apagar desde el sistema y **desconectar** el cable de corriente; pulsar unos segundos el botón de encendido para descargar lo que queda; **descargarse de electricidad estática** (pulsera antiestática al chasis o tocar una parte metálica sin pintar); abrir la caja en una mesa despejada y seca, guardando los tornillos; abrir las pestañas de la ranura y sacar el módulo **cogiéndolo por los bordes**; colocar el nuevo con la **muesca** alineada, sin forzar, hasta que cierren las pestañas; cerrar y comprobar en el sistema (Administrador de tareas o `msinfo32`) que reconoce la memoria. La fuente no se abre porque sus **condensadores** guardan una carga peligrosa aunque esté desconectada.
