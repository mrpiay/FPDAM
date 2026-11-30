# SI · Repaso · banco de preguntas

Preguntas del mismo tipo que las de los exámenes P1, P2 y F, sobre los apuntes y las prácticas de la UD1, la UD2 y la introducción a la terminal. Las respuestas, con su porqué, están en las [soluciones](banco-preguntas-solucion.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Un acierto suma 1, un fallo resta 0,5 y una pregunta en blanco es 0.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada par bien unido vale 0,25.
- Una pregunta nunca baja de 0.

## Qué entra en cada examen

| Examen | Semana del plan | Qué entra | Preguntas de este banco |
|---|---|---|---|
| **P1** | 7 | UD1: sus apuntes y sus prácticas guiadas. De «Las tarjetas de red con una máquina virtual», solo los apartados 1 y 2 (la MAC [*Media Access Control*, la dirección física de la tarjeta] y la IP [*Internet Protocol*, la dirección en la red] de cada tarjeta, de la práctica Mi equipo por dentro); los modos de red se trabajan en la semana 10 y entran en el P2 | 1 a 34 (34 preguntas) |
| **P2** | 14 | UD2 y la introducción a la terminal (UD3): sus apuntes, sus prácticas guiadas (también el Mini servidor web, con los modos de red NAT [*Network Address Translation*, traducción de direcciones de red] y Host-only de «Las tarjetas de red con una máquina virtual») y el proyecto del arranque dual | 35 a 72 (38 preguntas) |
| **F** | 15 | Toda la evaluación: UD1, UD2 y la introducción a la terminal, con el proyecto | 1 a 72 (72 preguntas) |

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

**2.** De más rápida a más lenta, el orden es: registros, caché L1, caché L3, RAM y SSD (*Solid State Drive*, unidad de estado sólido).

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** Al apagar el equipo se borran la RAM y el SSD, porque los dos son memorias.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**4.** Una memoria DDR4-3600 (*Double Data Rate*, doble tasa de datos) tiene un reloj de 3600 MHz.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**5.** Una memoria DDR4-3600 CL18 (*CAS Latency*, la latencia en ciclos) tiene una latencia de unos 10 ns.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**6.** Una memoria DDR4-2133 CL15 tiene menos latencia que una DDR4-3200 CL16, porque su CL es más bajo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**7.** La memoria de un equipo aparece así en el Administrador de tareas: DDR4, 3200 MT/s (*megatransferencias por segundo*), ranuras usadas 1 de 2, factor de forma SODIMM (*Small Outline DIMM*, el módulo pequeño de los portátiles). Es la memoria de un portátil, y se puede ampliar.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**8.** El doble canal necesita dos módulos de RAM iguales en las ranuras que indica la placa: con un solo módulo, el procesador no puede leer de dos a la vez.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**9.** Los dos discos de un servidor están en RAID (*Redundant Array of Independent Disks*, conjunto redundante de discos) 1. Si alguien borra un archivo por error, se puede recuperar del otro disco.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** Une cada nivel de RAID con cómo funciona.

| | Nivel | | Cómo funciona |
|---|---|---|---|
| 1 | RAID 0 | a | Copia los mismos datos en cada disco (espejo): sigue funcionando si falla uno |
| 2 | RAID 1 | b | Reparte los datos y un cálculo de paridad: aguanta el fallo de 1 disco y necesita al menos 3 |
| 3 | RAID 5 | c | Guarda una copia de los archivos borrados para poder recuperarlos |
| 4 | RAID 6 | d | Reparte los datos entre los discos: más velocidad, pero si falla un disco se pierde todo |
| | | e | Como el 5, con doble paridad: aguanta el fallo de 2 discos y necesita al menos 4 |

**11.** Una fuente de alimentación se puede abrir sin peligro si está desconectada.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**12.** Antes de tocar los componentes de un equipo abierto, se descarga la electricidad estática del cuerpo con una pulsera antiestática conectada al chasis o tocando una parte metálica sin pintar de la caja.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**13.** Un procesador tiene 8 núcleos y 16 procesadores lógicos: cada núcleo lleva 2 hilos.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**14.** Los procesadores ARM (*Advanced RISC Machines*) de los móviles son CISC (*Complex Instruction Set Computer*): tienen muchas instrucciones complejas.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**15.** Un SSD NVMe (*Non-Volatile Memory Express*) en un zócalo M.2 se conecta por PCI Express y es mucho más rápido que un SSD SATA (*Serial ATA*).

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**16.** La pila de la placa base guarda el firmware (BIOS o UEFI): si se agota, el equipo se queda sin firmware.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**17.** Une cada elemento de la placa base con lo que es.

| | Elemento | | Qué es |
|---|---|---|---|
| 1 | Chipset | a | El tamaño de la placa, con sus ranuras y conectores; tiene que ser compatible con la caja y la fuente |
| 2 | Zócalo LGA | b | Donde va el procesador, con los contactos en la placa |
| 3 | Ranura PCI Express x16 | c | Comunica los componentes de la placa con el procesador, y decide qué procesadores, cuánta RAM y qué puertos admite la placa |
| 4 | Factor de forma ATX (*Advanced Technology eXtended*) | d | Una ranura de expansión, la que se usa para la tarjeta gráfica |
| | | e | Guarda la configuración del firmware, y la mantiene una pila |

**18.** En un puesto con pantalla, la pantalla tiene que estar sin reflejos, a la altura de los ojos o algo por debajo y a más de 40 cm.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**19.** Una MAC (*Media Access Control*, la dirección física de una tarjeta de red) tiene 48 bits y se escribe con 6 cifras hexadecimales.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**20.** 10110110₂ vale 182 en decimal.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**21.** Con 8 bits en complemento a 2 se escriben los números del −128 al 255.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**22.** Une cada operación con su resultado.

| | Operación | | Resultado |
|---|---|---|---|
| 1 | 11001010 AND 10100110 | a | 11100101 |
| 2 | 1011 XOR 1111 | b | 0100 |
| 3 | NOT 00011011 | c | 10000010 |
| 4 | El complemento a 2 de 00011011 | d | 11100100 |
| | | e | 11111111 |

**23.** Un disco de 500 GB aparece en Windows como unos 465 GB porque el sistema reserva para él parte del espacio.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**24.** Un USB (*Universal Serial Bus*) 2.0 de 480 Mb/s mueve como mucho 60 MB/s.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**25.** Con un bus de direcciones de 12 bits, si en cada dirección cabe un byte, se pueden direccionar 4 KiB de memoria.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**26.** Una puerta XOR funciona como un inversor controlado: si su entrada de control vale 1, la salida es la otra entrada invertida, y si vale 0, la deja pasar igual.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### Puesta en marcha de un equipo

**27.** Un ordenador pita al encenderlo y no da imagen. Falla en el POST (*Power-On Self-Test*, autoprueba de encendido), y lo que significan los pitidos se mira en el manual del fabricante de la placa base.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**28.** Para entrar en la configuración del firmware se pulsa una tecla al encender, antes de que se cargue el sistema operativo, y es la misma en todos los fabricantes.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### Periféricos: clasificar, instalar y configurar

**29.** En Windows, un dispositivo al que le falta el driver aparece con una marca amarilla en el Administrador de dispositivos.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**30.** Una impresora con escáner es un periférico de salida.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**31.** Una pantalla táctil es un periférico de entrada/salida.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**32.** Un dispositivo USB 3.2 Gen 1, conectado a un puerto USB 2.0, funciona, pero a 480 Mb/s como mucho.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**33.** En Linux, `lsusb` muestra los dispositivos conectados por PCI Express (*Peripheral Component Interconnect Express*) y `lspci`, los dispositivos USB.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**34.** Un móvil Android se conecta al ordenador por USB. Une cada modo elegido en el móvil con lo que es para el ordenador.

| | Modo en Android | | Qué es para el ordenador |
|---|---|---|---|
| 1 | Solo carga | a | Una cámara |
| 2 | Transferencia de archivos (MTP, *Media Transfer Protocol*) | b | Una tarjeta de red, por la que el ordenador sale a Internet |
| 3 | Fotos (PTP, *Picture Transfer Protocol*) | c | Un disco, con su letra de unidad |
| 4 | Compartir conexión por USB | d | Ningún dispositivo de datos: solo toma corriente |
| | | e | Un dispositivo portátil: se ven sus carpetas, pero no es un disco |

## UD2 · Sistemas operativos. Instalación

### Funciones, tipos, arquitectura, licencias y comparación de sistemas operativos

**35.** La única función de un sistema operativo es ofrecer una interfaz para usar el equipo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**36.** El kernel es la parte del sistema operativo que siempre está en memoria y que habla con el hardware.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**37.** Une cada término con lo que es.

| | Término | | Qué es |
|---|---|---|---|
| 1 | Kernel monolítico | a | Un driver que el kernel carga solo cuando hace falta |
| 2 | Microkernel | b | Todo el sistema, también los drivers, funciona dentro del kernel: rápido, pero un fallo puede tirarlo todo |
| 3 | Kernel de Linux | c | El kernel hace lo mínimo y el resto son programas aparte: más estable, pero más lento |
| 4 | Módulo del kernel | d | Monolítico, pero modular |
| | | e | Un hipervisor que funciona directamente sobre el hardware |

**38.** Todo sistema operativo multitarea es también multiusuario.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**39.** El software libre se puede usar, estudiar, modificar y redistribuir.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**40.** Google Chrome se descarga gratis, así que es software libre.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**41.** La versión base de VirtualBox tiene licencia GPL (*GNU General Public License*, licencia pública general de GNU). Una versión modificada se puede publicar como software propietario, sin dar su código.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**42.** Una distribución de Linux es el kernel Linux solo, sin programas ni gestor de paquetes.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**43.** Una empresa quiere cifrar los discos de sus portátiles con BitLocker. Le sirve Windows 11 Home.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### Planificar, virtualizar, actualizar, recuperar e instalar aplicaciones

**44.** VirtualBox es un hipervisor de tipo 1, porque funciona directamente sobre el hardware.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**45.** WSL (*Windows Subsystem for Linux*, el subsistema de Windows para Linux) ejecuta un Linux dentro de Windows sin crear un ordenador virtual completo, con su firmware, su disco y su arranque, como hace VirtualBox.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**46.** Un disco con tabla MBR (*Master Boot Record*, registro de arranque principal) admite como máximo 4 particiones principales.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**47.** En un disco GPT (*GUID Partition Table*, tabla de particiones GUID [*Globally Unique Identifier*, identificador único global]), para tener más de 4 particiones hay que crear particiones lógicas.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**48.** Con firmware UEFI (*Unified Extensible Firmware Interface*) se usa la tabla de particiones GPT, y con BIOS (*Basic Input/Output System*, sistema básico de entrada y salida), MBR.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**49.** Un archivo de 6 GB se puede guardar en un pendrive formateado en FAT32 (*File Allocation Table*, tabla de asignación de archivos).

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**50.** Las fases del arranque de Ubuntu, en orden, son: firmware, gestor de arranque (GRUB, *GRand Unified Bootloader*), kernel, systemd e inicio de sesión.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**51.** Si el firmware no encuentra nada que arrancar, se para con un mensaje como `No bootable option or device was found`: el fallo está en la fase del firmware.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**52.** Si al encender sale `grub>`, el fallo está en la fase del kernel.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**53.** Para cambiar la configuración de GRUB, se edita `/boot/grub/grub.cfg` y después se ejecuta `sudo update-grub`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**54.** Une cada orden con lo que hace.

| | Orden | | Qué hace |
|---|---|---|---|
| 1 | `sudo apt update` | a | Ejecuta la orden con permisos de administrador (`root`) |
| 2 | `sudo apt upgrade` | b | Vuelve a generar la configuración de arranque a partir de `/etc/default/grub` |
| 3 | `sudo` | c | Descarga la lista actualizada de paquetes de los repositorios |
| 4 | `sudo update-grub` | d | Actualiza los paquetes instalados |
| | | e | Borra los paquetes que ya no hacen falta |

### La red de la máquina virtual

**55.** En VirtualBox, la máquina virtual se comunica con Windows en el modo de red NAT (*Network Address Translation*, traducción de direcciones de red), a través del adaptador *VirtualBox Host-Only*.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**56.** Una máquina virtual con Ubuntu tiene la IP (*Internet Protocol*, la dirección en la red) `10.0.2.15` en NAT, y `192.168.56.101` en Host-only. Une cada `ping` con lo que pasa.

| | `ping` | | Qué pasa |
|---|---|---|---|
| 1 | En NAT, desde Ubuntu: `ping -c 4 8.8.8.8` | a | Responde: el router virtual de VirtualBox saca la máquina a Internet por la tarjeta real de Windows |
| 2 | En NAT, desde Windows: `ping 10.0.2.15` | b | No responde: Windows no tiene ninguna tarjeta en la red `10.0.2.0/24` |
| 3 | En Host-only, desde Windows: `ping 192.168.56.101` | c | Responde: el adaptador *VirtualBox Host-Only* de Windows y la máquina están en la misma red, `192.168.56.0/24` |
| 4 | En Host-only, desde Ubuntu: `ping -c 4 8.8.8.8` | d | `Network is unreachable`: sin puerta de enlace, Ubuntu no sabe por dónde enviar lo que no es de su red |
| | | e | Responde: el adaptador *VirtualBox Host-Only* de Windows está conectado con la máquina en cualquier modo de red |

**57.** Con la máquina en Host-only, `ping -c 4 192.168.56.1` desde Ubuntu no responde. Eso quiere decir que Ubuntu y Windows no están conectados.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**58.** Con la máquina en NAT, `ping -c 4 10.0.2.2` desde Ubuntu responde.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**59.** En la dirección `http://192.168.56.101:8000`, `192.168.56.101` dice a qué programa de la máquina se llega, y `8000`, a qué máquina.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**60.** En una máquina virtual con Ubuntu funciona un servidor web con `python3 -m http.server 8000`. Desde el navegador de Windows, `http://192.168.56.101` es lo mismo que `http://192.168.56.101:8000`.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**61.** Una máquina virtual de VirtualBox con Ubuntu sirve una página web que se abre desde el navegador de Windows. Tiene el adaptador 1 en NAT y el 2 en solo-anfitrión. Une cada parte de lo que muestra `ip -br addr` en Ubuntu con lo que es.

| | En `ip -br addr` | | Qué es |
|---|---|---|---|
| 1 | `lo`, con `127.0.0.1/8` | a | El adaptador 1, en NAT: la IP con la que Ubuntu sale a Internet, a la que Windows no llega |
| 2 | `enp0s3`, con `10.0.2.15/24` | b | El adaptador 2, en solo-anfitrión: la IP que se escribe en el navegador de Windows |
| 3 | `enp0s8`, con `192.168.56.101/24` | c | La interfaz de bucle (*loopback*): la máquina hablando consigo misma |
| 4 | El `/24` del final | d | La máscara: los 24 primeros bits son la red; no se escribe al conectarse |
| | | e | El puerto en el que escucha el servidor web |

**62.** Con un usuario normal, `python3 -m http.server 80` arranca un servidor web en el puerto 80.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**63.** Al abrir la página desde Windows, en la terminal del servidor de Ubuntu sale `192.168.56.1 - - […] "GET / HTTP/1.1" 200 -`. Quiere decir que Windows, desde su IP en la red solo-anfitrión, ha pedido la página y el servidor la ha entregado.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

### Instalar y actualizar sistemas libres y propietarios

**64.** Windows 11 pide un TPM (*Trusted Platform Module*, módulo de plataforma segura) 2.0, y con `tpm.msc` se comprueba si está listo para usarse.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**65.** Un equipo tiene un procesador compatible con Windows 11 de cuatro núcleos a 2,5 GHz, 8 GB de RAM, un SSD de 256 GB y firmware UEFI con arranque seguro, pero no tiene TPM. Puede instalar Windows 11.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**66.** La partición EFI (*Extensible Firmware Interface*) que crea Windows 11 tiene las herramientas para reparar Windows.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**67.** La partición EFI que crea Windows 11 está en FAT32, porque el firmware UEFI solo sabe leer FAT.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**68.** Las Guest Additions de VirtualBox se instalan en el sistema anfitrión, para que la pantalla de la máquina virtual se adapte a la ventana.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**69.** Une cada orden de `diskpart` con lo que hace.

| | Orden | | Qué hace |
|---|---|---|---|
| 1 | `list disk` | a | Lista los volúmenes, con su letra, sistema de archivos y tamaño |
| 2 | `select disk 0` | b | Lista los discos; un `*` en la columna Gpt indica que el disco es GPT |
| 3 | `list partition` | c | Muestra el modo de arranque, UEFI o Heredado (BIOS) |
| 4 | `list volume` | d | Selecciona el disco 0 |
| | | e | Lista las particiones del disco seleccionado |

### Documentar los procesos

**70.** El documento de una instalación se escribe al terminarla, de memoria, cuando ya se sabe cómo ha quedado todo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**71.** Une cada cosa que recoge el documento de una instalación con para qué sirve.

| | Qué se recoge | | Para qué sirve |
|---|---|---|---|
| 1 | El equipo y su configuración | a | Si vuelven a pasar, ya se sabe la solución |
| 2 | Lo que se eligió en cada paso, con su porqué | b | Para que la instalación vaya más rápida |
| 3 | Las incidencias y cómo se resolvieron | c | Para tocar el disco sin perder datos |
| 4 | Las particiones que se crearon | d | Para saber en qué hardware funciona y con qué ajustes |
| | | e | Para repetir la instalación igual o entender una decisión |

## UD3 · Linux: introducción a la terminal

**72.** Al ejecutar estas órdenes, la última muestra las frutas en el orden en que se escribieron: pera, manzana y kiwi.

```bash
echo "pera" > frutas.txt
echo "manzana" >> frutas.txt
echo "kiwi" >> frutas.txt
cat frutas.txt | sort
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
