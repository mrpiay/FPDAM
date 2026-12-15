# SI · UD1 · El equipo por dentro

Continuación de los [apuntes de la UD1](apuntes.md), que tienen lo general: el modelo de Von Neumann, las partes de la CPU (*Central Processing Unit*, unidad central de proceso), la jerarquía de memoria, la placa base, los drivers y la seguridad en el puesto de trabajo. Aquí, cada componente en detalle, cómo se averigua el de un equipo real y cómo se manipula con seguridad. Las preguntas para comprobar que lo entiendes están en el [cuestionario C1](C1.md), en «Cuestiones sobre los apuntes». Lo de los apartados 2 a 9 se practica en [A14 · Mi equipo por dentro](actividades/A14-mi-equipo-por-dentro.md), y «El móvil como periférico», del apartado 6, en [A15 · Periféricos](actividades/A15-perifericos.md).

Hay tres tipos de contenido:

- Lo que no lleva marca es lo **imprescindible**: hay que entenderlo y saber explicarlo con tus palabras.
- > **Para saber más.** Lo que va en un recuadro como este ayuda a entender, pero no hay que aprenderlo de memoria.
- *Para la práctica: paso N.* Los apartados que empiezan así recogen los detalles que se usan en ese paso. Se aprenden haciéndolo: vuelve a ellos cuando la práctica te lo pida.

---

## 1. Caja, fuente y placa: que todo encaje

**En una frase:** la caja, la fuente y la placa base tienen que ser de **factores de forma** compatibles, y la fuente tiene que dar la potencia y los conectores que piden los componentes.

**Lo que tienes que saber**

- El **factor de forma** de una placa indica su tamaño y otras características: cuántas ranuras de memoria y de expansión tiene, qué conectores y dónde van los tornillos. Los factores de forma de la caja, la fuente y la placa tienen que ser **compatibles entre sí**: por eso cualquier caja y cualquier fuente del mismo formato sirven para la placa. En los portátiles no hay estándar: cada fabricante hace sus propias placas.
- La **caja** (o **chasis**) se elige según la placa: el tamaño de una condiciona el de la otra. De mayor a menor: torre, semitorre, minitorre, sobremesa (*desktop*), *slim* (formato pequeño), *barebone* (caja con placa y fuente ya montadas) y *all in one* (todo dentro de la pantalla).
- La **fuente de alimentación** convierte la corriente alterna de la red en continua de varios voltajes. En los sobremesa va dentro de la caja (formatos **ATX** [*Advanced Technology eXtended*], **SFX** [*Small Form Factor*] y **TFX** [*Thin Form Factor*]); en los portátiles y equipos pequeños es externa, el cargador.
- La fuente tiene que dar **potencia** (en vatios) suficiente para todo lo instalado: si se queda corta, el equipo no arranca o no funciona bien. Una fuente **modular** no trae los cables conectados: se ponen solo los que se usan, y así no sobran cables dentro de la caja.

**Compara: los factores de forma de placa más usados**

| Factor de forma | Medidas | Uso | Dónde se suele ver |
|---|---|---|---|
| E-ATX | 30,5 × 33 cm | Servidores y equipos de alto rendimiento | Una estación de trabajo para 3D o edición de vídeo, o un servidor en torre |
| ATX | 30,5 × 24,4 cm | El más usado en sobremesa | Un PC para jugar, en una semitorre, con una gráfica grande y sitio para ampliar |
| Micro-ATX | 24,4 × 24,4 cm | Compatible con cajas y fuentes ATX, con menos ranuras | El ordenador de una oficina o de un aula, en una minitorre |
| Mini-ITX | 17 × 17 cm | Equipos pequeños | Un PC de salón conectado a la tele, un NAS casero o la caja de una tienda (TPV) |
| Nano-ITX | 12 × 12 cm | Equipos integrados | El quiosco de pedidos de un restaurante de comida rápida, o una pantalla de publicidad |
| Pico-ITX | 10 × 7,2 cm | Equipos integrados muy pequeños | Dentro de una máquina: de venta automática, industrial o en un vehículo |
| Propio del fabricante | Cada uno, las suyas | Equipos que no siguen un estándar | Un portátil, un mini-PC, un *all in one* o una consola |

![Cinco placas base a la misma escala, de mayor a menor: ATX, Micro-ATX, Mini-ITX, Nano-ITX y Pico-ITX, junto a una pluma](img/factores-de-forma.jpg)

*Los factores de forma, a la misma escala. Las placas de la foto son antiguas, pero las medidas no han cambiado. Foto: [VIA Gallery](https://commons.wikimedia.org/wiki/File:VIA_Mini-ITX_Form_Factor_Comparison.jpg), CC BY 2.0.*

Son dos familias: **ATX**, creada por Intel, para los equipos de sobremesa y los servidores, e **ITX**, creada por VIA Technologies, para los equipos pequeños.

Una placa más pequeña entra en una caja más grande, porque comparten la posición de varios tornillos: una Mini-ITX se puede montar en una caja ATX. Al revés, no.

**Cómo se elige:** se empieza por el equipo que se quiere, no por la placa. Si hace falta una gráfica grande y sitio para ampliar, ATX; si es un ordenador normal y barato, Micro-ATX; si tiene que ocupar poco, Mini-ITX, con una sola ranura de expansión y, casi siempre, dos de memoria.

**Los ejemplos, en fotos**

| Foto | Qué es |
|---|---|
| ![Cuatro servidores en torre, de distintos tamaños](img/ejemplo-servidor-en-torre.jpg) | **Servidores en torre.** Cajas grandes, con sitio para una placa E-ATX o una propia del fabricante y para muchos discos. La puerta lleva cerradura, para que nadie saque un disco. *Foto: [Trique303](https://commons.wikimedia.org/wiki/File:Tower_Server_Fujitsu_Primergy.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).* |
| ![Interior de un PC para jugar, con una tarjeta gráfica grande en horizontal](img/ejemplo-pc-para-jugar.jpg) | **PC para jugar**, en una semitorre, con una placa grande. La tarjeta gráfica va en la ranura PCIe x16 y ocupa el hueco de varias. A la derecha del disipador, las ranuras de RAM; debajo de él, un SSD M.2. *Foto: [PantheraLeo1359531](https://commons.wikimedia.org/wiki/File:Das_Innenleben_eines_Gaming-PCs_aus_2021_20211126_HOF08240_RAW-Export_20220714004132.png), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).* |
| ![Minitorre junto a un monitor, en la mesa de una biblioteca](img/ejemplo-ordenador-de-oficina.jpg) | **Ordenador de oficina o de aula**, en una minitorre. Es el tamaño habitual de la Micro-ATX, aunque algunas marcas ponen una placa propia. *Foto: [Toni Hermoso Pulido](https://commons.wikimedia.org/wiki/File:HP_ProDesk_and_HP_Compaq_monitor_in_library.jpg), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/).* |
| ![Placa Mini-ITX atornillada en una caja mucho más grande que ella](img/ejemplo-mini-itx.jpg) | **Placa Mini-ITX en una caja Micro-ATX.** Sobra casi todo el sitio, pero los tornillos coinciden. El procesador va soldado, bajo el disipador de cobre, y la memoria es SO-DIMM, la de los portátiles. *Foto: [Hans Haase](https://commons.wikimedia.org/wiki/File:J1900_SoC_ITX_Mainboard_in_Micro-ATX_Computer_Case_IMG_1957.JPG), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).* |
| ![Cuatro quioscos de pedidos con pantalla táctil en un restaurante](img/ejemplo-quiosco-de-pedidos.jpg) | **Quioscos de pedidos** de un restaurante. Dentro del mueble hay un ordenador pequeño, con una placa como la Mini-ITX o la Nano-ITX. *Foto: [JIP](https://commons.wikimedia.org/wiki/File:Hesburger_automated_order_machines.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).* |
| ![Placa Pico-ITX, con los conectores en los bordes](img/ejemplo-pico-itx.jpg) | **Placa Pico-ITX**, de 10 × 7,2 cm. Es un ordenador entero que cabe en la palma de la mano y se monta dentro de una máquina. *Foto: [VIA Gallery](https://commons.wikimedia.org/wiki/File:VIA_EPIA-P820_Pico-ITX_Board_%284246215717%29.jpg), [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/).* |
| ![Portátil abierto, con la placa arriba y la batería abajo](img/ejemplo-portatil-abierto.jpg) | **Portátil abierto.** La placa, propia del fabricante, ocupa la parte de arriba, alrededor del ventilador; debajo de él, un SSD M.2, y en la mitad inferior, la batería. *Foto: [Ogidya](https://commons.wikimedia.org/wiki/File:Framework_Laptop_13_-_2023_AMD_Ryzen_-_Internal_motherboard_and_component_view.jpg), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).* |

*Las fotos son de Wikimedia Commons y están reducidas de tamaño.*

**Compara: los conectores de la fuente**

| Conector | Qué alimenta |
|---|---|
| ATX de 24 pines | La placa base |
| ATX de 4 pines o EPS (*Entry-level Power Supply*) de 8 pines | El procesador |
| PCIe (*PCI Express*) de 6 u 8 pines | La tarjeta gráfica |
| SATA (*Serial ATA*) | Discos y unidades ópticas |
| Molex de 4 pines | En desuso: discos y unidades IDE (*Integrated Drive Electronics*, la interfaz de disco antigua) antiguos |

### El chipset hoy

- Antes la placa tenía dos chips: el **puente norte** (procesador con RAM [*Random Access Memory*, memoria de acceso aleatorio] y gráfica, lo más rápido) y el **puente sur** (discos, USB [*Universal Serial Bus*], audio, red, firmware).
- Hoy **el puente norte está dentro del procesador**: la RAM y la ranura PCIe x16 de la gráfica se conectan directamente a él. Lo que hacía el puente sur lo hace un único chip, el **chipset** (Intel lo llama PCH, *Platform Controller Hub*, y AMD, FCH, *Fusion Controller Hub*).
- Por eso el chipset decide sobre todo cuántos USB, SATA, M.2 y ranuras PCIe tiene la placa.

![Esquema: al procesador se conectan la RAM, la tarjeta gráfica, el SSD NVMe principal y el monitor de la gráfica integrada; al chipset, los USB, los discos SATA, la red, el audio, el firmware, otras tarjetas y otro SSD NVMe; un enlace une el procesador y el chipset](img/chipset.svg)

*Un ejemplo habitual en un PC de sobremesa. Lo más rápido va directo al procesador; lo demás pasa por el chipset y comparte un solo enlace. En cada placa cambia qué ranura M.2 va a cada sitio: lo dice su manual.*

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1 (son las páginas impresas; en el lector hay que sumar 12): 1.3 «Hardware de un sistema informático» (p. 37, Figura 1.36), para el chipset y los puentes norte y sur; 1.3.1 «Carcasa o caja del ordenador» (p. 38, Figura 1.37), con «Tipos de carcasas», de torre a *all in one*; 1.3.2 «Fuente de alimentación» (pp. 38–40), para la conversión a continua, la fuente interna (ATX, SFX y TFX) y la externa (p. 39, Figura 1.38), la modular (Figura 1.39), la potencia (p. 39) y los conectores de 24 pines, del procesador, *molex*, de la gráfica y SATA (p. 40); y 1.3.3 «Placa base o *motherboard*», con «Factores de forma de las placas base» (pp. 40–41: qué indica el factor de forma, en la p. 40; los estándares y sus medidas, de AT [*Advanced Technology*] a E-ATX, y el recuadro «Recuerda» sobre la compatibilidad, en la p. 41) y «Conectores de alimentación» (p. 41). Los nombres PCH y FCH del chipset, los tornillos como parte del factor de forma y que los portátiles no tengan estándar no aparecen en el libro.

---

## 2. El procesador en detalle

*Para la práctica: pasos 1 y 4.*

**En una frase:** de un procesador importan su zócalo, su arquitectura, sus núcleos e hilos, su frecuencia, su caché y lo que consume.

**Lo que tienes que saber**

| Característica | Qué es |
|---|---|
| **Zócalo** (*socket*) | Dónde se conecta a la placa: **LGA** (los contactos están en la placa; lo usa Intel) o **PGA** (las patillas están en el procesador). Placa y procesador tienen que tener el mismo |
| **Arquitectura** | **x86_64** (AMD64 e Intel64, también llamada x64): Intel y AMD, en PC y servidores. **ARM** (*Advanced RISC Machines*): móviles, tabletas y los Mac con Apple M. Un programa compilado para una no funciona en la otra sin traducción |
| **32 o 64 bits** | El tamaño de los datos con los que trabaja: uno de 32 bits lee los datos de 32 en 32 y uno de 64, de 64 en 64. Con 32 bits solo se pueden usar 4 GB de RAM. Hoy casi todo es de 64 bits: un sistema de 64 bits necesita un procesador de 64 bits, y para aprovechar el procesador, el sistema y las aplicaciones tienen que ser de 64 bits |
| **Núcleos** (*cores*) | Microprocesadores independientes dentro del mismo chip: cada uno carga y ejecuta sus propias instrucciones a la vez que los demás. De 2 a más de 64 |
| **Hilos** (*threads*) | Subprocesos dentro de un núcleo: cada hilo puede hacer una tarea distinta en paralelo con el otro. Con 2 hilos por núcleo, el sistema ve el doble de **procesadores lógicos** |
| **Procesadores lógicos** | Cada unidad de procesamiento que el sistema operativo reconoce y puede utilizar para ejecutar hilos de software. Con 8 núcleos y 2 hilos por núcleo, el sistema reconoce 16 procesadores lógicos |
| **Frecuencia** | Ciclos de reloj por segundo, en hercios (hoy, GHz). Hay una **base** y una **turbo** (la máxima, durante poco tiempo). Más GHz no siempre es más rápido: cuentan también los núcleos, los hilos, la caché y la generación |
| **Caché** | **L1** y **L2**, propias de cada núcleo; **L3**, compartida por todos |
| **TDP** | El calor que hay que sacar, en vatios. Decide qué refrigeración necesita: disipador con ventilador o refrigeración líquida |

- **Overclocking:** subir la frecuencia del procesador (o de la GPU [*Graphics Processing Unit*, procesador gráfico] de la gráfica) por encima de lo que indica el fabricante: más rendimiento, más calor y menos vida útil. **Underclocking:** lo contrario, para que dure más, consuma menos y se caliente menos, a costa de rendimiento.
- **Refrigeración:** el procesador lleva encima un **disipador** con **ventilador** (refrigeración por aire). Donde se genera mucho calor (equipos *gaming* o con *overclocking*) se usa **refrigeración líquida**: enfría mejor, pero es más cara y necesita más mantenimiento.
- Fabricantes: **Intel** (Core i3, i5, i7 e i9, y Core Ultra; Xeon para servidores) y **AMD** (Ryzen; Epyc para servidores), con x86_64; **Qualcomm** (Snapdragon), **Apple** (M1, M2…), **MediaTek** y **Samsung**, con ARM.

> **Para saber más.** Un procesador tiene miles de millones de **transistores**, interruptores diminutos que solo tienen dos estados: por eso todo se guarda en binario. La **ley de Moore** (1965) predijo que su número se duplicaría cada dos años; hoy se acercan a los 3–5 nanómetros y el ritmo se frena por los límites de la física. El rendimiento también se mide en **MIPS** (millones de instrucciones por segundo) y **FLOPS** (operaciones con decimales por segundo).

**En el libro:** Paraninfo, capítulo 1, 1.3.5 «CPU o microprocesador» (pp. 45–46): el zócalo, PGA o LGA, la refrigeración y los fabricantes y arquitecturas (p. 45), «Frecuencia», con el *overclocking* y el *underclocking*, «*Cores* o núcleos» e «Hilos o *threads*» (p. 45), «Memoria caché», con los niveles L1, L2 y L3, y los recuadros «Recuerda» sobre RISC (*Reduced Instruction Set Computer*, juego de instrucciones reducido) y CISC (*Complex Instruction Set Computer*, juego de instrucciones complejo) y sobre los 32 y los 64 bits (p. 46); los procesadores lógicos solo se nombran en la Actividad resuelta 1.16 (p. 46). Qué niveles de caché son de cada núcleo y cuál es compartido, la frecuencia base y turbo y el TDP no aparecen en el libro.

---

## 3. La memoria RAM en detalle

*Para la práctica: pasos 1 y 4.*

**En una frase:** la RAM actual es DDR4 (*Double Data Rate*, doble tasa de datos) o DDR5, va en módulos DIMM (*Dual In-line Memory Module*; sobremesa) o SO-DIMM (*Small Outline DIMM*, portátil), y de ella importan la capacidad, la velocidad y la latencia.

**Lo que tienes que saber**

- La RAM es **DRAM** (dinámica): sus celdas pierden la carga y hay que refrescarlas continuamente. La **SRAM** (estática) no necesita refresco y es mucho más rápida, pero más grande y cara: se usa para la **caché** y los **registros**. Las tarjetas gráficas usan **GDDR**, una variante de DDR para mover muchos datos a la vez.
- **DDR** (*Double Data Rate*) hace **dos transferencias por ciclo** de reloj. Por eso una **DDR4-3200** hace 3200 millones de transferencias por segundo (**MT/s**) con un reloj de 1600 MHz: los MT/s son el doble de los MHz.
- Cada generación (DDR3, DDR4, DDR5) tiene la **muesca** en otro sitio, otra velocidad y frecuencia y, casi siempre, distinto número de contactos: **no son intercambiables**. Un módulo solo entra en la ranura de su generación y en una posición.
- **Módulos:** **DIMM** (*Dual In-line Memory Module*: los contactos de cada cara van por separado) en sobremesa y **SO-DIMM**, más pequeño, en portátiles y equipos pequeños. En muchos portátiles la RAM va **soldada** a la placa y no se puede ampliar.
- **ECC:** RAM que detecta y corrige errores: más fiable, pero más cara. Se usa en servidores y estaciones de trabajo; en los equipos personales, RAM sin ECC.
- **Doble canal:** con dos módulos iguales en las ranuras indicadas por la placa (suelen ser del mismo color), el procesador lee de los dos a la vez y el ancho de banda se duplica. Algunas placas tienen cuatro canales.
- **Latencia:** el retardo en el acceso. La **latencia CAS (CL)** son los ciclos de reloj que pasan desde que se pide un dato hasta que empieza a llegar. Como se mide en ciclos, para comparar dos memorias hay que pasarla a nanosegundos (el cálculo está debajo).

**Compara: las generaciones de RAM**

| | DDR3 | DDR4 | DDR5 |
|---|---|---|---|
| Contactos (DIMM / SO-DIMM) | 240 / 204 | 288 / 260 | 288 / 262 |
| Voltaje | 1,5 V | 1,2 V | 1,1 V |
| Velocidad | 800–2400 MT/s | 1600–3200 MT/s | 4800 MT/s o más |

![Módulos DIMM de DDR, DDR2, DDR3 y DDR4, uno debajo de otro: la muesca de cada uno está en un sitio distinto](img/muescas-ddr.png)

*La muesca de cada generación, en módulos DIMM. Dibujo: [Martini](https://commons.wikimedia.org/wiki/File:Desktop_DDR_Memory_Comparison.svg), dominio público.*

DDR4 y DDR5 tienen los mismos 288 contactos, pero la muesca no coincide: un módulo DDR5 no entra en una ranura DDR4. Lo primero que se mira al ampliar la memoria es la generación, no los contactos.

**Cómo se calcula la latencia en nanosegundos.** Una DDR4-3200 CL16:

1. Transferencias: 3200 MT/s. El reloj va a la mitad: **1600 MHz**.
2. Un ciclo dura 1 / 1600 MHz = **0,625 ns**.
3. La latencia son 16 ciclos: 16 × 0,625 ns = **10 ns**.

Una DDR4-2666 CL16 tarda 16 × 0,75 ns = 12 ns, y una DDR4-2133 CL15, 15 × 0,94 ns ≈ 14,1 ns: aunque tenga el CL más bajo, es la más lenta.

> **Para saber más.** La **NVRAM** combina RAM y memoria no volátil: es donde el firmware UEFI (*Unified Extensible Firmware Interface*) guarda sus entradas de arranque. El **bit de paridad** es la forma más sencilla de detectar errores: se añade un bit para que el número de unos sea par (o impar, si la paridad es impar); se calcula con XOR. Detecta un error, pero no lo corrige, y si hay dos errores no lo detecta.

**En el libro:** Paraninfo, capítulo 1, 1.3.4 «Memoria» (pp. 42–44): la RAM y la ROM (*Read-Only Memory*, memoria de solo lectura), la SRAM y la DRAM, y la ECC (p. 42); los factores de forma DIMM y SODIMM y la incompatibilidad entre tipos (p. 43, Figura 1.43); y la Tabla 1.10 con las generaciones, contactos y velocidades, la DDR y los MT/s, la latencia, el doble canal y el recuadro «Sabías que» del bit de paridad (p. 44). La GDDR, el cálculo de la latencia en nanosegundos, los voltajes, la RAM soldada y la NVRAM no aparecen en el libro.

---

## 4. El almacenamiento en detalle

*Para la práctica: pasos 2 y 4.*

**En una frase:** un disco duro guarda los datos magnéticamente en platos que giran; un SSD (*Solid State Drive*, unidad de estado sólido), en chips de memoria flash, sin piezas móviles; y los dos se conectan por SATA o, los SSD más rápidos, por NVMe (*Non-Volatile Memory Express*).

**Lo que tienes que saber**

- **Disco duro (HDD):** grabación **magnética** en varios **platos** que giran a una velocidad que se expresa en revoluciones por minuto (de 5400 a 15 000 rpm) y un **cabezal** que lee y escribe en ellos. Por dentro se organiza en **pistas** (círculos), **sectores** (trozos de pista con una cantidad fija de datos), **cilindros** (la misma pista en todos los platos) y **clústeres** (grupos de sectores: lo mínimo que usa el sistema de archivos).
- **SSD:** memoria **flash**, sin piezas móviles: mucho más rápido, silencioso y resistente a golpes. Cada celda guarda 1 bit (**SLC**), 2 (**MLC**), 3 (**TLC**) o 4 (**QLC**): cuantos más bits, más capacidad y menos duración. Su vida útil se mide en **TBW** (terabytes que se pueden escribir).
- **Conexiones:** un SSD **SATA** va por cable o en formato **M.2** y llega a unos 550 MB/s. Un SSD **NVMe** va en formato **M.2** por **PCI Express** (*Peripheral Component Interconnect Express*) y llega a varios GB/s. Una ranura M.2 puede admitir SATA, NVMe o los dos: hay que mirar el manual de la placa.
- **Ópticos:** CD (*Compact Disc*; 700 MB), DVD (*Digital Versatile Disc*; 4,7–17 GB) y Blu-ray (25–128 GB), leídos con un láser. En desuso.
- **Almacenamiento en red:** **NAS** (un equipo con discos al que se accede por la red, con su sistema de archivos: típico para copias de seguridad en pequeñas empresas), **SAN** (una red de discos de alta velocidad, que los servidores usan como si fueran discos propios) y la **nube** (Google Drive, OneDrive, iCloud…).

### Forma, conexión y protocolo

Son tres cosas distintas, y se confunden porque las tres salen en el nombre de un disco:

| Qué | A qué responde | Ejemplos |
|---|---|---|
| **Forma** | ¿Qué tamaño tiene y dónde cabe? | 3,5″, 2,5″ y M.2 |
| **Conexión** | ¿Por dónde viajan los datos? | SATA y PCI Express |
| **Protocolo** | ¿Cómo se piden los datos? | AHCI (*Advanced Host Controller Interface*), con SATA; NVMe, con PCI Express |

Por eso «un disco M.2» no dice si es rápido: M.2 es solo la forma.

| Disco | Forma | Conexión | Protocolo | Velocidad máxima aproximada |
|---|---|---|---|---|
| Disco duro | 3,5″ o 2,5″ | SATA | AHCI | 250 MB/s |
| SSD SATA de 2,5″ | 2,5″ | SATA | AHCI | 550 MB/s |
| SSD M.2 SATA | M.2 | SATA | AHCI | 550 MB/s |
| SSD M.2 NVMe | M.2 | PCI Express x4 | NVMe | 3500 MB/s (PCIe 3.0) o 7000 MB/s (PCIe 4.0) |

El número de un M.2 son sus medidas en milímetros: un **2280** tiene 22 de ancho y 80 de largo; un 2242, 42 de largo.

![Las muescas del conector M.2: B, con seis contactos a un lado; M, con cinco al otro lado; y B y M, con las dos muescas](img/muescas-m2.png)

*Las muescas (keys) del M.2: arriba, los zócalos; debajo, los bordes de las tarjetas. Dibujo: [NikNaks](https://commons.wikimedia.org/wiki/File:M2_Edge_Connector_Keying.svg), CC BY-SA 3.0.*

- **Muesca M:** la habitual de los SSD NVMe, con cuatro líneas PCI Express. No entra en un zócalo B.
- **Muescas B y M, las dos:** la habitual de los SSD M.2 SATA. Entra en los dos zócalos.
- **Que entre no significa que funcione:** un SSD M.2 SATA entra en un zócalo M, pero si ese zócalo solo lleva PCI Express, la placa no lo detecta. Lo dice el manual de la placa.

**RAID (*Redundant Array of Independent Disks*, conjunto redundante de discos): varios discos que trabajan juntos**

Un **RAID** (*Redundant Array of Independent Disks*, matriz redundante de discos independientes) agrupa discos para ganar velocidad, tolerancia a fallos o las dos. La **redundancia** es duplicar datos (o incluso componentes) para que el sistema siga funcionando si algo falla; la **paridad** es un cálculo con los datos guardados que permite detectar errores o reconstruir lo perdido. Se monta por **hardware** (una tarjeta controladora o una placa que lo admita, activándolo en el firmware) o por **software**. Su inconveniente es el coste: hacen falta más discos. **Un RAID no es una copia de seguridad:** si se borra un archivo, se borra en todos los discos.

| Nivel | Cómo funciona | Si falla un disco | Discos mínimos |
|---|---|---|---|
| RAID 0 | Reparte los datos entre los discos: más velocidad | Se pierde todo | 2 |
| RAID 1 | Copia los mismos datos en cada disco (espejo) | Sigue funcionando | 2 |
| RAID 5 | Reparte los datos y un cálculo de **paridad** que permite reconstruir lo perdido | Aguanta el fallo de 1 disco | 3 |
| RAID 6 | Como el 5, con doble paridad | Aguanta el fallo de 2 discos | 4 |
| RAID 10 | Un RAID 0 de varios RAID 1 | Aguanta un fallo en cada espejo | 4 |

**En el libro:** Paraninfo, capítulo 1, 1.3.6 «Memorias auxiliares y dispositivos de almacenamiento»: los magnéticos, los ópticos (CD y DVD) y los de memoria flash (p. 47); el disco duro, con sus discos, las revoluciones por minuto, el cabezal, los sectores y las pistas, y el SSD, en «Unidades de almacenamiento principal» (p. 47, Figura 1.46: HDD, SSD SATA y SSD NVMe M.2); el SSD SATA o NVMe M.2 y el adaptador a PCIe (p. 48, Figura 1.47); y «RAID» (pp. 48–50): la definición, el coste, el recuadro «Recuerda» de redundancia y paridad, el RAID por hardware o software (p. 48), el RAID 0 y la Figura 1.49 (p. 49), y el RAID 1, el RAID 5, el RAID 6 y los RAID anidados, con el RAID 10 (p. 50). Los cilindros y clústeres, el intervalo de rpm, los tipos de celda y el TBW, las velocidades de SATA y NVMe, la diferencia entre forma, conexión y protocolo, las muescas del M.2, las capacidades de los ópticos y el Blu-ray, el almacenamiento en red y que un RAID no sea una copia de seguridad no aparecen en el libro.

---

## 5. Tarjetas de expansión

**En una frase:** las ranuras **PCI Express** permiten añadir tarjetas a la placa: gráfica, red, sonido o más puertos.

**Lo que tienes que saber**

- **PCI Express (PCIe)** es el bus de alta velocidad de las ranuras de expansión y de los SSD NVMe. Las ranuras son **x1, x4, x8 o x16** según cuántas líneas (carriles) tengan: más líneas, más velocidad y ranura más larga. Cada versión (PCIe 3.0, 4.0, 5.0) duplica la velocidad de la anterior. Las antiguas **PCI** (*Peripheral Component Interconnect*) y **AGP** (*Accelerated Graphics Port*) ya no se usan.
- **Tarjeta gráfica.** Envía al monitor lo que se tiene que ver. Tiene su propio procesador, la **GPU** (*Graphics Processing Unit*), cuyo rendimiento se mide en FLOPS, y su propia memoria (GDDR). Puede ser **integrada** (dentro del procesador, compartiendo la RAM) o **dedicada** (una tarjeta en la ranura PCIe x16, mucho más potente). Salidas: HDMI (*High-Definition Multimedia Interface*), DisplayPort, USB-C y, en equipos antiguos, DVI (*Digital Visual Interface*) y VGA (*Video Graphics Array*). Fabricantes: NVIDIA, AMD e Intel.
- **Tarjeta de red** (*NIC*, *Network Interface Card*). Conecta el equipo a una red y a internet, por cable (RJ-45) o inalámbrica (wifi); puede ser interna o externa, por USB. Tiene una dirección física fija, la **MAC** (*Media Access Control*), única para cada tarjeta e independiente de la dirección IP (*Internet Protocol*, la dirección en la red): 48 bits escritos como 12 cifras hexadecimales, por ejemplo `A4-5E-60-12-34-56`, `A4:5E:60:12:34:56` o `A45E60123456`.
- Otras: **sonido**, **capturadoras de vídeo** y **tarjetas de ampliación**, que añaden puertos USB, SATA o M.2.

![Ranuras amarillas de una placa base, de arriba abajo: PCIe x4, x16, x1 y x16, y una PCI antigua](img/ranuras-pcie.jpg)

*De arriba abajo: PCIe x4, x16, x1, x16 y, la última, una PCI antigua. Foto: [snickerdo](https://commons.wikimedia.org/wiki/File:PCIExpress.jpg), CC BY-SA 3.0.*

- **Una tarjeta corta entra en una ranura más larga:** una x1 funciona en una x16, con una sola línea. Una x16 no entra en una x1 normal, cerrada por el extremo.
- **Las versiones son compatibles:** una tarjeta PCIe 4.0 funciona en una ranura 3.0, a la velocidad de la 3.0. Siempre manda la más lenta de las dos.

| Versión | Por cada línea, aproximadamente | Con x4 | Con x16 |
|---|---|---|---|
| PCIe 3.0 | 1 GB/s | 4 GB/s | 16 GB/s |
| PCIe 4.0 | 2 GB/s | 8 GB/s | 32 GB/s |
| PCIe 5.0 | 4 GB/s | 16 GB/s | 64 GB/s |

**En el libro:** Paraninfo, capítulo 1, 1.3.6 «Memorias auxiliares y dispositivos de almacenamiento», que incluye las tarjetas: «Tarjeta gráfica» (p. 50, Figura 1.50: la GPU y los FLOPS, y las salidas VGA, DVI, HDMI, DisplayPort y USB-C), «Tarjeta de red» (pp. 50–51: por cable o inalámbrica, interna o por USB, en la Figura 1.51; la MAC, en la p. 51) y «Ranuras y puertos de expansión diversos» (p. 51: PCIe x1, x4, x8 y x16, y AGP y PCI en desuso; p. 52: las versiones de PCIe, cada una más rápida que la anterior, y la Figura 1.52, tarjeta de puertos USB). El libro dice que la gráfica integrada va en la placa base; hoy va dentro del procesador, como dicen estos apuntes. La GDDR, que cada versión de PCIe duplique la velocidad, la velocidad por línea, las tarjetas de sonido y capturadoras y los fabricantes no aparecen en el libro.

---

## 6. Periféricos y conectores

*Para la práctica: paso 3; y en [A15 · Periféricos](actividades/A15-perifericos.md), paso 5.*

**En una frase:** los periféricos comunican el equipo con el exterior; se conectan por un puerto, casi siempre USB, o sin cables, y cada uno necesita su driver.

**Lo que tienes que saber**

- **Clasificación:**

  | De entrada | De salida | De entrada/salida (mixtos) |
  |---|---|---|
  | Teclado, ratón, *touchpad*, escáner, *webcam*, micrófono, *joystick* | Monitor, impresora, impresora 3D, altavoces y auriculares | Pantalla táctil, impresora multifunción (con escáner), auriculares con micrófono, gafas de realidad virtual, discos externos, pendrive, el móvil conectado al equipo |

- **USB** (*Universal Serial Bus*) es el conector por excelencia: transmite datos y corriente, y admite conectar y desconectar en marcha. Los conectores son **tipo A** (el rectangular), **tipo C** (reversible, el actual), **micro-USB** y **mini-USB** (antiguos).
- **Otros conectores externos:** vídeo (**HDMI**, **DisplayPort**; antiguos, VGA y DVI), red (**RJ-45**, Ethernet), audio (**minijack** de 3,5 mm: verde salida, rosa micrófono, azul entrada de línea; **S/PDIF**, digital) y **Thunderbolt** (por USB-C: datos, vídeo y carga). **PS/2** (*Personal System*), para teclado y ratón, ya no se usa.
- **Bluetooth:** conexión inalámbrica de corto alcance, para auriculares, teclados, ratones o el móvil.
- **Monitor:** **tamaño** (diagonal en pulgadas, 1″ = 2,54 cm), **resolución** (píxeles horizontales × verticales: Full HD [*High Definition*, alta definición] 1920 × 1080, 4K 3840 × 2160), **profundidad del color** (la información de color de cada píxel), **densidad** (píxeles por pulgada, ppp o ppi), **frecuencia de refresco** (Hz: veces por segundo que se redibuja la imagen) y **tecnología**: **LCD** (*Liquid Crystal Display*, pantalla de cristal líquido) con retroiluminación LED (*Light-Emitting Diode*, diodo emisor de luz; asequible, pero no logra el negro puro) u **OLED** (cada píxel emite su luz: negro puro y más contraste, más caro).
- **Impresora:** de **inyección de tinta** (cartuchos) o **láser** (tóner: más rápida y más barata por página). La calidad se mide en **ppp** y la velocidad, en páginas por minuto (**ppm**).

**Compara: las versiones de USB**

| Versión | Velocidad máxima | Color del puerto (habitual) |
|---|---|---|
| USB 2.0 | 480 Mb/s | Negro o blanco |
| USB 3.2 Gen 1 (antes USB 3.0) | 5 Gb/s | Azul |
| USB 3.2 Gen 2 (antes USB 3.1) | 10 Gb/s | Azul claro o turquesa |
| USB 3.2 Gen 2x2 | 20 Gb/s | Solo USB-C |
| USB4 | 40 Gb/s | Solo USB-C |

Un puerto rojo o amarillo suele indicar que da carga aunque el equipo esté apagado. Un dispositivo USB funciona en cualquier puerto, pero a la velocidad del más lento de los dos. **Mb/s** son megabits por segundo; un byte son 8 bits.

### El móvil como periférico

- Un móvil tiene el mismo esquema que un ordenador (procesador, RAM, almacenamiento flash, pantalla), pensado para **gastar poco**: procesador **ARM**, todo integrado en un solo chip, batería y sin ventilador.
- Conectado por USB, **el móvil decide qué tipo de dispositivo es**, según el modo que se elija en su pantalla. Para el ordenador, cada modo es un dispositivo distinto, con su propio driver:

| Modo en Android | Qué es para el ordenador | Dónde aparece en Windows |
|---|---|---|
| Solo carga (*sin transferencia de datos*) | Ningún dispositivo de datos: solo toma corriente | En ningún sitio |
| **Transferencia de archivos** (MTP, *Media Transfer Protocol*, protocolo de transferencia de archivos multimedia) | Un **dispositivo portátil**: se ven sus carpetas, pero no es un disco | *Dispositivos portátiles* |
| Fotos (PTP) | Una **cámara** | *Dispositivos portátiles* o *Cámaras* |
| **Compartir conexión por USB** | Una **tarjeta de red**: el ordenador sale a internet por el móvil | *Adaptadores de red* |

En un iPhone, al conectarlo pregunta **¿Confiar en este ordenador?**; sin aceptar, solo carga.

**En el libro:** Paraninfo, capítulo 1, 1.3.7 «Periféricos» (pp. 52–55): la clasificación, el *bluetooth* y los conectores externos (p. 52, Figura 1.53); los colores de los puertos USB, PS/2 en desuso, el audio S/PDIF, los cables y la Figura 1.54 con los conectores USB tipo A, C, micro B y mini B, HDMI, DisplayPort, Thunderbolt, Ethernet y *jack*, y los periféricos de entrada (p. 53); los de salida y las características de la pantalla (p. 54); las impresoras, de inyección o láser, que se miden en páginas por minuto (pp. 54–55); y la impresora 3D, los altavoces y los de entrada y salida (p. 55). Del móvil, que funciona con batería, gasta poco, no necesita refrigeración y lleva procesador ARM: 1.3.8 «*Hardware* de dispositivos móviles» (p. 56). El libro da los colores de USB con los nombres antiguos (azul para el 3.0, azul claro o turquesa para el 3.1, rojo para más velocidad o carga); la tabla de arriba usa los nombres actuales. Las velocidades de USB, LCD y OLED, los colores del *minijack*, la calidad de impresión en ppp, el coste por página del láser y los modos del móvil por USB no aparecen en el libro.

---

## 7. Ver el hardware de un equipo

*Para la práctica: pasos 1 a 3. Las órdenes de Linux y el hardware de una máquina virtual se usan en la UD2, en [A23 · Ubuntu Server en una máquina virtual](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md), pasos 5 y 6.*

**En una frase:** el sistema operativo sabe qué hardware tiene el equipo y lo muestra con sus herramientas; no hace falta abrirlo.

**En Windows**

| Herramienta | Cómo se abre | Qué muestra |
|---|---|---|
| **Administrador de tareas**, pestaña **Rendimiento** | `Ctrl + Mayús + Esc` | **CPU:** modelo, velocidad base, zócalos, núcleos, procesadores lógicos, caché y si la virtualización está activada. **Memoria:** capacidad, velocidad (MT/s), ranuras usadas y factor de forma (DIMM o SO-DIMM). **Disco:** capacidad y tipo (HDD, SSD o SSD NVMe). **GPU:** modelo y su memoria |
| **Información del sistema** | `Windows + R`, `msinfo32` | Fabricante y modelo del equipo, procesador, fabricante y modelo de la placa base, versión del firmware, modo de arranque (UEFI) y memoria instalada |
| **Administrador de dispositivos** | Clic derecho en Inicio, o `devmgmt.msc` | Todos los dispositivos, agrupados por tipo, con su driver. Un aviso amarillo: falta el driver o falla |
| **Administración de discos** | Clic derecho en Inicio, o `diskmgmt.msc` | Los discos y sus particiones |
| `ipconfig /all` | En el terminal | Las tarjetas de red, con su **dirección física** (la MAC) |
| `Get-CimInstance Win32_PhysicalMemory` | En el terminal (PowerShell) | Cada módulo de RAM: fabricante, referencia (*PartNumber*), velocidad y capacidad |

**En Linux**

| Orden | Qué muestra |
|---|---|
| `lscpu` | El procesador: arquitectura, modelo, núcleos, hilos por núcleo, caché y, si es una máquina virtual, el hipervisor |
| `free -h` | La memoria: total, usada y libre |
| `lsblk -d -o NAME,SIZE,ROTA,TRAN,MODEL` | Los discos: tamaño, si es de platos (`ROTA` 1) o no (0), cómo se conecta (`TRAN`: sata, nvme, usb) y su modelo |
| `lspci` | Los dispositivos conectados por PCI Express: chipset, gráfica, red, controladores de disco y de USB |
| `lsusb` | Los dispositivos USB conectados |
| `sudo dmesg` | Los mensajes del kernel: entre ellos, lo que pasa al conectar un dispositivo |
| `ip -br link` | Las tarjetas de red, con su MAC |

En una **máquina virtual**, estas herramientas muestran el hardware que **simula el hipervisor**, no el del ordenador real: un disco `VBOX HARDDISK`, una gráfica `VMware SVGA II`, un chipset de los años 90 (UD2, «El hardware de una máquina virtual»). El procesador sí es el real, aunque solo con los núcleos que se le han dado.

**En el libro:** Paraninfo, capítulo 1, Actividad resuelta 1.16 (p. 46): el Administrador de tareas, pestaña Rendimiento, CPU, con la velocidad, los zócalos, los núcleos y procesadores lógicos, la virtualización y las cachés. Las demás herramientas no aparecen en el libro.

---

## 8. Mantenimiento y seguridad al manipular un equipo

*Para la práctica: paso 5.*

**En una frase:** antes de abrir un equipo se desconecta y se descarga la electricidad estática; los componentes se cogen por los bordes y no se fuerzan.

**Lo que tienes que saber**

- **Mantenimiento preventivo**, para evitar averías: limpiar por fuera, protegerlo del polvo y la suciedad, mantener en la sala una temperatura y una humedad no extremas, y protegerlo de los cortes de corriente con un **SAI** (*Sistema de Alimentación Ininterrumpida*), que da corriente durante un corte y corrige los picos y las fluctuaciones de tensión.
- **Mantenimiento activo**, con el equipo abierto: limpiar el polvo del interior con pincel o aire comprimido y cambiar la **pasta térmica** del procesador, que transmite el calor al disipador y se seca con los años.
- **Herramientas:** destornilladores de la medida de cada tornillo, pinzas, **multímetro** o *tester* (mide tensión en voltios, corriente en amperios y resistencia en ohmios: por ejemplo, la pila de la placa, una CR2032, debe dar unos 3 V), **probador de fuentes** (comprueba que la fuente funciona y que sus salidas dan las tensiones nominales: si el equipo no arranca, descarta que sea la fuente) y soldador de estaño, para reparar circuitos.

**Antes de abrir y al manipular**

1. **Apagar** desde el sistema y **desconectar** el cable de corriente (y, en un portátil, la batería si se puede). Pulsar el botón de encendido unos segundos con el equipo desconectado descarga lo que queda.
2. **Descargar la electricidad estática** del cuerpo: pulsera antiestática conectada al chasis, o tocar una parte metálica sin pintar de la caja. Una descarga que no se nota puede estropear un chip.
3. Trabajar con las **manos secas**, en una mesa **despejada, seca y bien iluminada**, sin alfombra, y guardar los tornillos ordenados.
4. Coger los componentes **por los bordes**, sin tocar los contactos ni los chips, y guardarlos en su **bolsa antiestática**.
5. **No forzar nada:** la RAM entra en una sola posición, por la muesca; las patillas de un procesador PGA se doblan con facilidad.
6. **No abrir nunca la fuente de alimentación:** sus condensadores guardan carga peligrosa aunque esté desconectada.
7. Antes de cerrar, comprobar que todos los cables están conectados y no tocan los ventiladores.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1, 1.3.9 «Mantenimiento y reparación del hardware de los equipos» (pp. 56–61; son las páginas impresas, en el lector hay que sumar 12): el mantenimiento preventivo (p. 56) y el SAI, que da corriente durante un corte y corrige las fluctuaciones y los picos de tensión (pp. 56–57, Figura 1.60); el mantenimiento activo, con la limpieza y la renovación de la pasta térmica (p. 57, Figuras 1.61 y 1.62); en «Reparación», los destornilladores de la medida de cada tornillo y las pinzas, el multímetro y el probador de fuentes (p. 58) y el soldador (p. 59, Figura 1.65); el cambio de pasta térmica, en la Actividad resuelta 1.17 (pp. 59–60); la medida de una pila con el multímetro, en la Actividad resuelta 1.18 (p. 61); y 1.3.10 (p. 61), para la pila CR2032 de 3 V. Y 1.5 «Normas y recomendaciones de seguridad», «Manipulación en el interior de un equipo» (p. 67), para la norma 1 y las herramientas adecuadas: el equipo se manipula desconectado de la red eléctrica y con las herramientas de cada caso. Las normas 2 a 7 (electricidad estática, manos secas, coger por los bordes, no forzar, no abrir la fuente y revisar los cables) y que la pasta se seque con los años no aparecen en el libro.

---

## 9. El hardware de los dispositivos móviles

*Para la práctica: paso 4.*

**En una frase:** un móvil tiene las mismas partes que un ordenador, pero casi todas dentro de un solo chip, el SoC, y pensadas para gastar poco, porque funciona con batería y no tiene ventilador.

**Lo que tienes que saber**

- **SoC** (*System on a Chip*, sistema en un chip): un solo chip con la **CPU** (*Central Processing Unit*, unidad central de proceso), la **GPU** (*Graphics Processing Unit*, procesador gráfico), el **módem** (4G o 5G) y unidades para tareas concretas, como la **NPU** (*Neural Processing Unit*, para la inteligencia artificial) o la de la cámara. La CPU es **ARM** (RISC, de bajo consumo) y mezcla núcleos **de alto rendimiento** y núcleos **de bajo consumo**: el sistema usa unos u otros según la tarea. Ejemplos: Qualcomm Snapdragon, MediaTek Dimensity, Samsung Exynos, Google Tensor y Apple A (en el iPhone).
- **Memoria unificada:** la RAM es **LPDDR** (*Low Power DDR*, DDR de bajo consumo: LPDDR4X, LPDDR5), va **soldada** junto al SoC y la **comparten** la CPU y la GPU. No se puede ampliar. En un ordenador con gráfica dedicada, la GPU tiene su propia memoria ([apartado 5](#5-tarjetas-de-expansión)).
- **Almacenamiento:** memoria flash soldada a la placa, **UFS** (*Universal Flash Storage*) en Android (UFS 2.2, 3.1, 4.0: cada versión, más rápida) y NVMe en el iPhone. Algunos Android tienen ranura para una tarjeta **microSD**: es la única forma de ampliarlo.
- **Sensores:** periféricos de entrada que miden sin que nadie escriba nada: **acelerómetro** (gira la pantalla), **giroscopio** (el giro), **magnetómetro** (la brújula), **GPS** (*Global Positioning System*, la posición), **proximidad** (apaga la pantalla al acercar el móvil a la oreja), **luz ambiental** (ajusta el brillo), **huella** y **barómetro**.
- **Batería:** de ion de litio. Su capacidad se da en **mAh** (miliamperios hora) a unos 3,85 V. Para compararla con la de un portátil, que se da en vatios hora, se pasa a **Wh**: Wh = mAh × V / 1000. Una batería de 5000 mAh a 3,85 V son 5000 × 3,85 / 1000 = **19,25 Wh**. Con cada ciclo de carga se gasta un poco: el móvil muestra su **estado**, la capacidad que le queda frente a la original.
- **Sin ventilador:** si el SoC se calienta, baja su frecuencia para no pasarse de temperatura, y el móvil va más lento.

**Compara**

| | Ordenador de sobremesa | Móvil |
|---|---|---|
| Procesador | CPU x86 en su propio chip, en un zócalo; la gráfica, dentro de la CPU o en una tarjeta | SoC ARM: CPU, GPU, módem y más en un solo chip, soldado |
| Memoria RAM | Módulos DDR4 o DDR5 en ranuras: se amplía | LPDDR soldada y compartida con la GPU: no se amplía |
| Almacenamiento | SSD o disco duro, por SATA o NVMe: se cambia | UFS o NVMe soldado; a veces, microSD |
| Energía | Fuente de alimentación, de la red de 230 V | Batería, en mAh |
| Refrigeración | Disipador y ventiladores | Ninguna: baja la frecuencia si se calienta |
| Sensores | Casi ninguno | Muchos |

**Dónde se mira en el móvil.** En Android, **Ajustes → Información del teléfono** (el modelo, la versión de Android y, en muchos, el procesador, la RAM y el almacenamiento) y **Ajustes → Batería**; en un iPhone, **Ajustes → General → Información** y **Ajustes → Batería → Estado y carga**. Lo demás (el SoC, el tipo de RAM y de almacenamiento, la batería y los sensores) está en la **ficha técnica** del modelo, en la web del fabricante. En un portátil con Windows, `powercfg /batteryreport` crea un informe con la capacidad de la batería en mWh (milivatios hora): **DESIGN CAPACITY**, la original, y **FULL CHARGE CAPACITY**, la que tiene ahora.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1, 1.3.8 «*Hardware* de dispositivos móviles» (p. 56; son las páginas impresas, en el lector hay que sumar 12): funcionan con una batería interna, con un hardware que gasta menos, ocupa menos y se calienta menos, para no necesitar refrigeración, y con procesadores ARM; y la Figura 1.59, un móvil desmontado.

---

## Dónde consultar

- **Intel**: fichas de cada procesador en [Intel ARK](https://ark.intel.com/content/www/es/es/ark.html); **AMD**: [especificaciones de procesadores](https://www.amd.com/es/products/specifications/processors.html).
- **Android**: [usar el móvil para compartir conexión por USB](https://support.google.com/android/answer/9059108?hl=es).
- **Prevención de riesgos**: [Real Decreto 488/1997](https://www.boe.es/buscar/act.php?id=BOE-A-1997-8671) (pantallas de visualización), del apartado 9 de los [apuntes de la UD1](apuntes.md).
