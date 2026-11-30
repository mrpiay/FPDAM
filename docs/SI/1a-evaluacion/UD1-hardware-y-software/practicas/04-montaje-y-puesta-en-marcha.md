# SI · Práctica guiada · Montaje y puesta en marcha

## Introducción
Se abre un ordenador de sobremesa, se identifica cada componente, se desmonta y se vuelve a montar **con las normas de seguridad**, y después se pone en marcha: el POST (*Power-On Self Test*, la autoprueba de encendido), la configuración del firmware UEFI (*Unified Extensible Firmware Interface*) o BIOS (*Basic Input/Output System*), el orden de arranque y la comprobación de que el sistema arranca. Todo lo que se identifica se apunta en una ficha.

Se hace en el aula de informática, con sus equipos de prácticas: ordenadores de sobremesa que se pueden abrir, con las herramientas, la pulsera antiestática y el manual de la placa base de la tabla de abajo.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1 (son las páginas impresas; en el lector hay que sumar 12): 1.3 «Hardware de un sistema informático» (pp. 37–64), con la caja y la fuente (pp. 38–40), 1.3.3 «Placa base o *motherboard*» (pp. 40–41), 1.3.4 «Memoria» (pp. 42–44), el procesador (pp. 45–46), los discos y las tarjetas en 1.3.6 (pp. 46–52), 1.3.9 «Mantenimiento y reparación del hardware de los equipos» (pp. 56–61) y 1.3.10 «Proceso de arranque del sistema informático» (pp. 61–64); y 1.5 «Normas y recomendaciones de seguridad» (pp. 65–69). McGraw-Hill, unidad 3 «Montaje y mantenimiento»: «Prevención de riesgos y normas de seguridad» y «Montaje de un equipo».

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **cada paso lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento**.

## Lo que hace falta

| Qué |
|---|
| Un ordenador de sobremesa de prácticas con su cable de corriente, un monitor y un teclado |
| Destornillador de estrella de la medida de los tornillos, pulsera antiestática, bolsas antiestáticas y un recipiente para los tornillos |
| El **manual de la placa base** del equipo de prácticas en PDF (*Portable Document Format*), descargado de la web de su fabricante |
| Un archivo `montaje.md` con la ficha, en `C:\dam\si\montaje`, abierto en VS Code |

**Siglas que aparecen en la práctica**

| Sigla | Qué significa |
|---|---|
| RAM | *Random Access Memory*, memoria de acceso aleatorio |
| DIMM | *Dual In-line Memory Module*, el módulo de RAM de sobremesa |
| DDR | *Double Data Rate*, la RAM que hace dos transferencias por ciclo |
| SSD | *Solid State Drive*, unidad de estado sólido |
| SATA | *Serial ATA*, la conexión de los discos por cable |
| NVMe | *Non-Volatile Memory Express*, la conexión de los SSD por PCI Express (*Peripheral Component Interconnect Express*) |
| PCIe | *PCI Express*, el bus de las ranuras de expansión |
| LGA y PGA | *Land Grid Array* (contactos en la placa) y *Pin Grid Array* (patillas en el procesador) |
| LED | *Light-Emitting Diode*, diodo emisor de luz |
| CSM | *Compatibility Support Module*, el modo de UEFI que imita a la BIOS antigua (*Legacy*) |

Crea `montaje.md` con este contenido; se rellena en los pasos siguientes:

```markdown
# Montaje y puesta en marcha

Equipo: (fabricante y modelo, o «sobremesa sin marca»)

## Normas de seguridad

## Componentes

| Nº | Componente | Dónde está | Fabricante y modelo | Datos que se ven | Cómo se conecta |
|---|---|---|---|---|---|

## Orden de desmontaje

| Nº | Qué se quita | Cómo se suelta | Cuidado con |
|---|---|---|---|

## Orden de montaje

## Puesta en marcha
```

---

## Paso 1 · Las normas de seguridad

**Qué se consigue.** Tener claras, y por escrito, las normas que se siguen antes de tocar un componente.

**Lo que hay que saber.**

- Una **descarga electrostática** (ESD, *Electrostatic Discharge*) es el paso brusco a un componente de la electricidad estática que acumula el cuerpo al moverse. Puede estropear un chip aunque no se note ni se vea chispa.
- La **pulsera antiestática** mantiene el cuerpo al mismo potencial que el chasis, así que no hay descarga.
- Antes de abrir: apagar, desconectar el cable de corriente y pulsar el botón de encendido unos segundos para descargar lo que queda.
- Teoría: [El equipo por dentro, apartado 8 · Mantenimiento y seguridad al manipular un equipo](../apuntes-el-equipo-por-dentro.md#8-mantenimiento-y-seguridad-al-manipular-un-equipo) y [UD1, apartado 9 · Seguridad y prevención de riesgos](../apuntes.md#9-seguridad-y-prevención-de-riesgos).

**Qué hay que hacer.**

1. Lee el apartado 8 de [El equipo por dentro](../apuntes-el-equipo-por-dentro.md#8-mantenimiento-y-seguridad-al-manipular-un-equipo).
2. En el apartado **Normas de seguridad** de la ficha, escribe la lista en orden, **con tus palabras** y, en cada norma, **qué riesgo evita**:

| Norma | Qué riesgo evita |
|---|---|
| Apagar desde el sistema y desconectar el cable de corriente | |
| Con el cable quitado, mantener pulsado el botón de encendido unos segundos | |
| Ponerse la pulsera antiestática con la pinza en el chasis, o tocar una parte metálica sin pintar | |
| Manos secas; mesa despejada, seca, bien iluminada y sin alfombra; tornillos ordenados | |
| Coger los componentes por los bordes y guardarlos en su bolsa antiestática | |
| No forzar ningún conector ni componente | |
| No abrir nunca la fuente de alimentación | |
| Antes de cerrar, comprobar los cables y que no tocan los ventiladores | |

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1, 1.5 «Normas y recomendaciones de seguridad», «Manipulación en el interior de un equipo» (p. 67): herramientas adecuadas y el equipo desconectado de la red eléctrica, que es la primera norma. El mismo apartado trata la postura, la carga de peso, las conexiones eléctricas y los residuos (pp. 65–69). En 1.3.9, «Reparación» (p. 58), está el cuidado con los tornillos: cada uno con el destornillador de su medida. Las demás normas de la tabla (el botón de encendido, la electricidad estática, las manos secas y la mesa, coger por los bordes, no forzar, no abrir la fuente y revisar los cables) no aparecen en el libro.

**Comprueba que…** la ficha tiene las ocho normas en orden y, en cada una, el riesgo que evita (descarga eléctrica, descarga electrostática, romper un conector, perder un tornillo dentro de la caja…).

---

## Paso 2 · Abrir el equipo e identificar lo que se ve

**Qué se consigue.** Abrir la caja con seguridad y reconocer las piezas grandes antes de soltar nada.

**Lo que hay que saber.**

- La caja, la fuente y la placa tienen que ser del mismo **factor de forma** (ATX [*Advanced Technology eXtended*], Micro-ATX, Mini-ITX), que se reconoce por las medidas de la placa.
- La **fuente** convierte la corriente alterna en continua de **3,3 V, 5 V y 12 V**, y tiene que dar **potencia** suficiente para todo lo instalado.
- Teoría: [El equipo por dentro, apartado 1 · Caja, fuente y placa](../apuntes-el-equipo-por-dentro.md#1-caja-fuente-y-placa-que-todo-encaje) y [UD1, apartado 4 · La placa base](../apuntes.md#4-la-placa-base).

**Qué hay que hacer.**

1. Aplica las normas del paso 1: apagado, desconectado, botón pulsado unos segundos y pulsera puesta.
2. **Haz una foto de la parte trasera** con todos los cables puestos y otra de cada conector que vayas a soltar: sirven para volver a montarlo.
3. Quita los tornillos de la **tapa lateral** (la del lado contrario a la placa; mirando el equipo de frente, casi siempre la izquierda) y deslízala hacia atrás.
4. Tumba la caja sobre la mesa, con la placa hacia arriba.
5. Sin tocar nada todavía, localiza: la **fuente**, la **placa base**, el **disipador** del procesador, los **módulos de RAM**, los **discos**, las **tarjetas de expansión** y el **panel frontal** (los cables finos que van del frontal a la placa).
6. Lee la **etiqueta de la fuente** (en un lateral): su **potencia** en vatios y las corrientes de cada tensión (**+3,3 V**, **+5 V** y **+12 V**).
7. Mide la placa con una regla o comprueba su modelo (está serigrafiado sobre la propia placa, a menudo entre las ranuras PCIe) y busca su manual en la web del fabricante.

**Comprueba que…** en la tabla **Componentes** de la ficha están, al menos, la fuente (con su potencia), la placa (con su modelo y su **factor de forma**: ATX, Micro-ATX o Mini-ITX, por sus medidas) y la caja (torre, semitorre, minitorre…).

**Si falla…**

- *La placa no tiene modelo a la vista*: en el paso 5 se ve en el firmware; apúntalo entonces.
- *La tapa no sale*: algunas cajas tienen un cierre a presión o un tornillo de mano detrás. Mira la parte de atrás antes de hacer fuerza.

---

## Paso 3 · Desmontar en orden, identificando cada pieza

**Qué se consigue.** Quitar los componentes en el orden que no daña nada y apuntar cada uno.

**Lo que hay que saber.**

- Cada generación de RAM (DDR3, DDR4, DDR5) tiene la **muesca** en otro sitio: un módulo solo entra en la ranura de su generación y en una posición.
- Un SSD **M.2** puede ser SATA o NVMe; las ranuras de expansión son **PCI Express** (x1, x4, x8, x16).
- El procesador va en su **zócalo** (LGA o PGA), con el **disipador** encima y **pasta térmica** entre los dos.
- Teoría: El equipo por dentro, apartados [2 · El procesador](../apuntes-el-equipo-por-dentro.md#2-el-procesador-en-detalle), [3 · La memoria RAM](../apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle), [4 · El almacenamiento](../apuntes-el-equipo-por-dentro.md#4-el-almacenamiento-en-detalle) y [5 · Tarjetas de expansión](../apuntes-el-equipo-por-dentro.md#5-tarjetas-de-expansión).

**Qué hay que hacer.**

Se desmonta **de lo exterior a lo interior**: primero lo que tapa o se conecta a otras piezas. En cada componente, antes de soltarlo, apunta en la tabla **Componentes** dónde está, qué dice su etiqueta y cómo se conecta; y en **Orden de desmontaje**, cómo se ha soltado.

| Orden | Qué se quita | Cómo se suelta | Qué se apunta | Cuidado con |
|---|---|---|---|---|
| 1 | Las **tarjetas de expansión** (gráfica, red, sonido) | Tornillo de la chapa trasera y pestaña de la ranura PCIe; tirar recto hacia arriba | Qué tarjeta es y en qué ranura (x1, x16) va | La pestaña de la ranura x16: hay que apretarla antes de tirar |
| 2 | Los **cables de datos y de alimentación** de los discos | Tirar del conector, no del cable | Qué cables lleva cada disco (SATA de datos y SATA de alimentación) | Los conectores SATA tienen forma de «L»: solo entran en una posición |
| 3 | Los **discos** (disco duro, SSD SATA) | Tornillos o bandeja de la bahía | Tipo, capacidad y conexión (en la etiqueta) | Un disco duro no se golpea: tiene piezas móviles |
| 4 | El **SSD M.2**, si lo hay | Tornillo del extremo; sale en ángulo | Su formato (2280: 22 mm de ancho y 80 de largo) y si es NVMe o SATA | El tornillo es diminuto: guárdalo aparte |
| 5 | Los **módulos de RAM** | Abrir las pestañas de los extremos de la ranura: el módulo sale solo | Generación (DDR4, DDR5), capacidad y velocidad, en la etiqueta; en qué ranuras estaba | Cogerlo por los bordes, sin tocar los contactos dorados |
| 6 | El **cable del panel frontal**, de los USB (*Universal Serial Bus*) frontales y del audio | Tirar recto de cada conector | Fotografía antes cómo estaban: son pequeños y fáciles de confundir | Doblar los pines |
| 7 | Los **cables de alimentación** de la placa | Apretar la pestaña de cada conector y tirar recto | 24 pines (placa) y 4 u 8 pines (procesador) | Los de 24 pines cuestan: se balancea con suavidad, sin tirar de los cables |

Cada pieza que se quita va a su **bolsa antiestática** o, si no hay, sobre una superficie no conductora, nunca encima de la caja ni de otra pieza. Los tornillos de cada componente, juntos y separados de los demás.

**El procesador y el disipador** no se quitan si no hay **pasta térmica** para volver a ponerla: al levantar el disipador, la pasta se estropea y hay que limpiarla y renovarla (Paraninfo, 1.3.9 «Mantenimiento y reparación del hardware de los equipos»: la renovación de la pasta térmica, p. 57, y la Actividad resuelta 1.17, pp. 59–60). Sin quitarlos, apunta del disipador si es de serie o de otro fabricante y a qué conector de la placa va su ventilador (`CPU_FAN`), y del procesador, el modelo que aparece en el paso 5.

**Comprueba que…**

- la tabla **Componentes** de la ficha tiene, al menos, fuente, placa, procesador, disipador, cada módulo de RAM, cada disco, cada tarjeta y los cables de alimentación, cada uno con lo que dice su etiqueta;
- la tabla **Orden de desmontaje** tiene, en orden, cómo se ha soltado cada pieza;
- sabes señalar en la placa el **zócalo**, las ranuras **DIMM**, las ranuras **PCIe**, los conectores **SATA** y **M.2**, el conector de **24 pines**, el de **4/8 pines** del procesador, el **chipset** (bajo un disipador plano) y la **pila** del firmware.

---

## Paso 4 · Volver a montar y primera prueba

**Qué se consigue.** Montar el equipo en el orden inverso y comprobar que el POST detecta un fallo cuando falta una pieza.

**Lo que hay que saber.**

- Al encender, el **POST** comprueba el procesador, la memoria y la gráfica; si algo falla, avisa con **pitidos** o **códigos**, que se explican en el manual de la placa.
- Con dos módulos de RAM iguales en las ranuras que indica el manual, la placa trabaja en **doble canal**.
- Se monta en el orden inverso al desmontaje, empezando por un **montaje mínimo** que permite probar la placa.
- Teoría: [UD1, apartado 8 · La puesta en marcha](../apuntes.md#8-la-puesta-en-marcha) y [El equipo por dentro, apartado 3 · La memoria RAM](../apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle).

**Qué hay que hacer.**

1. **Montaje mínimo.** Con el procesador y el disipador en su sitio, conecta a la placa solo el **24 pines**, el **4/8 pines** del procesador, el ventilador del disipador (`CPU_FAN`) y el cable del botón de encendido del panel frontal (`PWR_SW`; si es difícil, el panel completo, como estaba en la foto). **Sin RAM**, sin discos y sin tarjetas. Si la placa no tiene salida de vídeo (el procesador no tiene gráfica integrada), pon también la gráfica.
2. Conecta el monitor, el teclado y el cable de corriente, y enciende. **No toques nada dentro de la caja mientras está encendida.**
3. Apunta qué pasa: **pitidos** (cuántos y de qué duración), un **LED** de la placa encendido (algunas placas tienen LED de diagnóstico marcados `CPU`, `DRAM`, `VGA`, `BOOT`) o nada en pantalla. Busca en el manual de la placa qué significa.
4. Apaga con el botón, **desconecta el cable de corriente** y espera unos segundos.
5. **Pon la RAM:** los módulos en las ranuras que indica el manual para el doble canal; la muesca del módulo tiene que coincidir con la de la ranura; se aprieta con los dos pulgares, recto, hasta que las pestañas cierran solas con un clic.
6. Monta el resto en el orden inverso al desmontaje: SSD M.2, discos con sus cables, tarjetas de expansión (hasta que la pestaña cierre, y con su tornillo) y el resto del panel frontal.
7. Revisa, antes de cerrar: todos los conectores enchufados como en las fotos, ningún tornillo suelto dentro de la caja y ningún cable que toque un ventilador.
8. Apunta en **Orden de montaje** de la ficha el orden que has seguido.

**Comprueba que…**

- en la ficha está lo que pasó al encender sin RAM y qué significa según el manual de la placa;
- en la ficha está el orden de montaje, que es el inverso del de desmontaje y empieza por el montaje mínimo;
- con la RAM puesta, el equipo enciende y el monitor muestra el logo del fabricante o la pantalla del firmware. Esa es la prueba de que el POST ha terminado bien: sigue en el paso 5.

**Si falla…**

| Qué pasa | Qué mirar |
|---|---|
| No hace nada al pulsar el botón (ni ventiladores) | El cable de corriente, el interruptor trasero de la fuente y el conector `PWR_SW` del panel frontal |
| Los ventiladores giran, pero no hay imagen ni pitidos | La RAM: sácala y vuelve a ponerla hasta que cierren las pestañas. El monitor, en la salida de la gráfica dedicada si la hay, no en la de la placa |
| Se enciende y se apaga enseguida | El conector de 4/8 pines del procesador y que el disipador esté bien asentado |
| Pitidos con la RAM puesta | Su significado, en el manual. Casi siempre es la RAM mal asentada o en una ranura que no toca |

---

## Paso 5 · La puesta en marcha: POST, firmware y arranque

**Qué se consigue.** Ver lo que pasa desde que se pulsa el botón hasta que arranca el sistema, entrar en la configuración del firmware y mirar el orden de arranque, **sin cambiar nada**.

**Lo que hay que saber.**

- Al encender, el **firmware** (UEFI en los equipos actuales, BIOS en los antiguos) hace el **POST** y busca el sistema en el **orden de arranque**.
- A su configuración se entra con una tecla al encender (**Supr**, **F2**…), antes de que se cargue el sistema operativo.
- Teoría: [UD1, apartado 8 · La puesta en marcha](../apuntes.md#8-la-puesta-en-marcha) y [UD2, «El firmware: BIOS y UEFI»](../../UD2-sistemas-operativos-instalacion/apuntes.md#el-firmware-bios-y-uefi).

**Qué hay que hacer.**

Se hace con el equipo montado en el paso 4. Si el equipo de prácticas no tiene un disco con sistema operativo, el punto 6 termina en el mensaje del firmware de que no encuentra con qué arrancar: es lo esperado.

1. **El POST.** Enciende y observa: el logo del fabricante, quizá un pitido corto. Mientras dura el logo, el firmware está comprobando el procesador, la memoria y la gráfica. Muchos equipos actuales tienen el **arranque rápido** activado y el logo apenas dura un segundo.
2. **Entrar en el firmware.** Pulsa la tecla varias veces nada más encender, mientras sale el logo. Según el fabricante es **Supr**, **F2**, **F1** o **F10** (en portátiles, a veces con **Fn**). La pantalla del logo suele decirla («Press DEL to enter Setup»).
3. **La información del equipo.** En la pantalla principal del firmware (*Main*, *Information* o *System Information*), apunta en la tabla de abajo lo que muestre.
4. **El orden de arranque.** Busca la sección **Boot** (*Arranque*) y apunta el orden: qué dispositivo va primero (en un equipo con Windows, **Windows Boot Manager**; con Ubuntu, **ubuntu**) y cuáles le siguen. Mira también si **Secure Boot** está activado y si la **virtualización** (Intel VT-x [*Virtualization Technology*], AMD-V o SVM [*Secure Virtual Machine*]) está activada.
5. **Salir sin guardar.** Elige **Exit → Discard Changes and Exit** (*Salir sin guardar*), o pulsa **Esc** y responde que no se guarde. No cambies ninguna opción.
6. El equipo arranca el sistema operativo.

| Dato | Lo que muestra el firmware |
|---|---|
| Fabricante del firmware y versión (AMI, Phoenix, Insyde…) | |
| Modelo de la placa o del equipo | |
| Procesador y su frecuencia | |
| Memoria total | |
| Discos detectados | |
| Modo de arranque (UEFI o *Legacy*/CSM) | |
| Orden de arranque (1º, 2º, 3º) | |
| Secure Boot (activado o no) | |
| Virtualización (activada o no) | |
| Tecla para entrar en el firmware y tecla del menú de arranque (F12, F8, F11…) | |

Copia la tabla, rellena, en el apartado **Puesta en marcha** de la ficha.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1, 1.3.10 «Proceso de arranque del sistema informático» (pp. 61–64): el POST y los pitidos según el fabricante (p. 61); «Entrar en la BIOS UEFI», con los fabricantes de firmware, AMI y Phoenix (p. 62), y las teclas, Supr, F2, F1, F10 o F12, y en portátiles con Fn (p. 63); la información del equipo, la prioridad de arranque y la virtualización en la UEFI (p. 63, Figuras 1.71 y 1.72); y la entrada desde Windows, en la Actividad resuelta 1.19 (p. 64), que en el libro va por Configuración → Recuperación (en Windows 11, Configuración → Sistema → Recuperación). El menú de arranque, Secure Boot, el modo *Legacy*/CSM, el arranque rápido y las tensiones de la etiqueta de la fuente no aparecen en el libro.

**Comprueba que…**

- la tabla está rellena con los datos de tu equipo, y la memoria y el procesador coinciden con lo apuntado en la tabla **Componentes**;
- sabes ordenar lo que pasa al encender: firmware → POST → busca en el orden de arranque → gestor de arranque → sistema operativo ([UD2, apartado 8](../../UD2-sistemas-operativos-instalacion/apuntes.md#8-el-arranque-y-los-gestores-de-arranque));
- has salido del firmware **sin guardar** y el equipo sigue con su arranque normal.

**Si falla…**

| Qué pasa | Qué mirar |
|---|---|
| La tecla no hace nada y arranca Windows | El arranque rápido no da tiempo: entra desde Windows, en **Settings → System → Recovery → Advanced startup → Restart now** (*Configuración → Sistema → Recuperación → Inicio avanzado → Reiniciar ahora*), y después **Troubleshoot → Advanced options → UEFI Firmware Settings → Restart** (*Solucionar problemas → Opciones avanzadas → Configuración del firmware UEFI → Reiniciar*) |
| En **Advanced options** (*Opciones avanzadas*) no sale **UEFI Firmware Settings** (*Configuración del firmware UEFI*) | El equipo arranca en modo *Legacy* (BIOS). Usa la tecla al encender |
| Sale una pantalla con un menú de dispositivos en vez del firmware | Es el **menú de arranque** (una sola vez, sin cambiar el orden). Elige el primer dispositivo, o reinicia y prueba la otra tecla |
| Al salir pregunta si se guardan los cambios | Responde que no (**No**, **Discard**) |

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| La tapa no sale | Algunas cajas tienen un cierre a presión o un tornillo de mano detrás. Mira la parte de atrás antes de hacer fuerza (paso 2) |
| No hace nada al pulsar el botón (ni ventiladores) | El cable de corriente, el interruptor trasero de la fuente y el conector `PWR_SW` del panel frontal (paso 4) |
| Los ventiladores giran, pero no hay imagen ni pitidos | La RAM, bien asentada, y el monitor en la salida de la gráfica dedicada si la hay (paso 4) |
| Se enciende y se apaga enseguida | El conector de 4/8 pines del procesador y que el disipador esté bien asentado (paso 4) |
| Pitidos con la RAM puesta | Su significado, en el manual de la placa. Casi siempre es la RAM mal asentada (paso 4) |
| La tecla del firmware no hace nada y arranca Windows | El arranque rápido no da tiempo: entra desde Windows, por **Advanced startup** (*Inicio avanzado*) (paso 5) |
| Al salir del firmware pregunta si se guardan los cambios | Responde que no (**No**, **Discard**) (paso 5) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| Se saben las normas de seguridad antes de abrir un equipo, en orden, y qué riesgo evita cada una |  |
| Se sabe qué es una descarga electrostática y cómo la evita la pulsera |  |
| Se identifican la fuente, la placa y su factor de forma, el procesador, el disipador, la RAM, los discos, las tarjetas de expansión y los conectores y cables de alimentación |  |
| Se sabe señalar en una placa el zócalo, las ranuras DIMM y PCIe, los conectores SATA, M.2, 24 pines y 4/8 pines, el chipset y la pila |  |
| La ficha tiene el orden de desmontaje, con cómo se suelta cada pieza y qué cuidado necesita |  |
| La ficha tiene el orden de montaje, que empieza por el montaje mínimo, y se sabe qué indica el POST cuando falta la RAM |  |
| Se ha entrado en el firmware, se han apuntado la información del equipo y el orden de arranque, y se ha salido sin guardar |  |
| Se sabe ordenar las fases del arranque, desde el firmware hasta el sistema operativo |  |

---

## Hazlo tú

Una tarea corta, sin pasos, para comprobar que se ha entendido la práctica. Lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### Un disco que desaparece

Desconecta el disco del equipo (el cable de datos SATA si es un disco SATA, o el SSD M.2 si es M.2), comprueba en el firmware que ya no lo detecta y vuelve a conectarlo. Apunta en el apartado **Puesta en marcha** de la ficha qué cambió en el firmware en cada momento.

**Pista.** Antes de tocar nada, las normas del paso 1; para entrar en el firmware y salir sin guardar, el paso 5.

**Comprueba que…** sin el disco, la información del firmware ya no lo muestra entre los discos detectados; con él conectado otra vez, vuelve a salir y el equipo arranca como antes.

<details>
<summary>Solución</summary>

1. Apagar desde el sistema, quitar el cable de corriente, mantener pulsado el botón de encendido unos segundos y ponerse la pulsera con la pinza en el chasis.
2. Soltar el cable de datos SATA tirando del conector, no del cable (o quitar el tornillo del M.2 y sacarlo en ángulo, cogiéndolo por los bordes, a su bolsa antiestática).
3. Conectar el cable de corriente, encender sin tocar nada dentro de la caja y entrar en el firmware con su tecla: en la información del equipo, el disco ya no está entre los detectados.
4. Salir sin guardar, apagar con el botón y desconectar el cable de corriente.
5. Volver a conectar el disco como estaba en la foto (el conector SATA, en «L», solo entra en una posición; el M.2, en ángulo y con su tornillo).
6. Encender, entrar en el firmware: el disco vuelve a salir. Salir sin guardar: el equipo arranca como en el paso 5.

El firmware detecta los discos en el POST, en cada encendido: por eso basta con desconectarlo para que desaparezca, sin cambiar ninguna opción.

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** Ordena lo que pasa al encender un equipo: el gestor de arranque, el POST, el sistema operativo, el firmware se carga desde la memoria flash, la búsqueda en el orden de arranque.

<details>
<summary>Solución</summary>

El firmware se carga desde la memoria flash → el POST → la búsqueda en el orden de arranque → el gestor de arranque → el sistema operativo ([UD1, apartado 8](../apuntes.md#8-la-puesta-en-marcha)).

</details>

**2.** Di qué alimenta cada conector de la fuente: ATX de 24 pines, EPS (*Entry-level Power Supply*) de 8 pines, PCIe de 8 pines, SATA.

<details>
<summary>Solución</summary>

ATX de 24 pines: la placa base. EPS de 8 pines: el procesador. PCIe de 8 pines: la tarjeta gráfica. SATA: los discos y las unidades ópticas ([El equipo por dentro, apartado 1](../apuntes-el-equipo-por-dentro.md#1-caja-fuente-y-placa-que-todo-encaje)).

</details>

**3.** Un equipo enciende los ventiladores, pero no da imagen y pita. ¿Qué se mira primero, y dónde se busca qué significan los pitidos?

<details>
<summary>Solución</summary>

Los pitidos son el aviso del POST: su significado está en el **manual de la placa**, porque cambia según el fabricante. Lo primero que se mira es la **RAM**: se apaga, se desconecta, se saca el módulo y se vuelve a poner hasta que cierren las pestañas.

</details>
