# SI · Repaso · simulacro del P2

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Un acierto suma 1, un fallo resta 0,5 y una pregunta en blanco es 0.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada par bien unido vale 0,25.
- Una pregunta nunca baja de 0.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.
- Para practicar más, el [banco de preguntas](banco-preguntas.md), con sus [soluciones](banco-preguntas-solucion.md).

---

## UD2 · Sistemas operativos. Instalación

### Funciones, tipos, arquitectura, licencias y comparación de sistemas operativos

**1.** La única función de un sistema operativo es ofrecer una interfaz para usar el equipo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Tiene dos: ofrecer una **interfaz** para usar el equipo y **gestionar los recursos** (procesador, memoria, dispositivos, archivos) entre los programas.

**2.** El kernel es la parte del sistema operativo que siempre está en memoria y que habla con el hardware.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es la parte central del sistema operativo.

**3.** Une cada término con lo que es.

| | Término | | Qué es |
|---|---|---|---|
| 1 | Kernel monolítico | a | Un driver que el kernel carga solo cuando hace falta |
| 2 | Microkernel | b | Todo el sistema, también los drivers, funciona dentro del kernel: rápido, pero un fallo puede tirarlo todo |
| 3 | Kernel de Linux | c | El kernel hace lo mínimo y el resto son programas aparte: más estable, pero más lento |
| 4 | Módulo del kernel | d | Monolítico, pero modular |
| | | e | Un hipervisor que funciona directamente sobre el hardware |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Linux es monolítico, pero muchos de sus drivers son **módulos** que el kernel carga solo cuando hacen falta. La e es un hipervisor de tipo 1, no una parte del kernel.

**4.** El software libre se puede usar, estudiar, modificar y redistribuir.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Para poder estudiarlo, su código está disponible. El **propietario** no da el código y limita el uso.

**5.** Una distribución de Linux es el kernel Linux solo, sin programas ni gestor de paquetes.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Una **distribución** es un sistema operativo basado en el kernel Linux que incluye programas, herramientas, un sistema de gestión de paquetes y, normalmente, un entorno de escritorio: Debian, Ubuntu, Linux Mint, Fedora, Arch, Manjaro, Kali o Parrot.

**6.** Una empresa quiere cifrar los discos de sus portátiles con BitLocker. Le sirve Windows 11 Home.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Home no tiene BitLocker. Le sirve **Pro** (o Enterprise, si es una empresa mediana o grande).

### Planificar, virtualizar, actualizar, recuperar e instalar aplicaciones

**7.** VirtualBox es un hipervisor de tipo 1, porque funciona directamente sobre el hardware.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es de **tipo 2**: funciona como un programa dentro de un sistema operativo. El de **tipo 1** funciona directamente sobre el hardware, sin sistema operativo debajo, y se usa en servidores.

**8.** WSL (*Windows Subsystem for Linux*, el subsistema de Windows para Linux) ejecuta un Linux dentro de Windows sin crear un ordenador virtual completo, con su firmware, su disco y su arranque, como hace VirtualBox.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* **WSL** (*Windows Subsystem for Linux*) ejecuta un Linux de verdad dentro de Windows, sin máquina virtual aparte ni arranque dual. Con VirtualBox se crea un ordenador virtual completo y en él se instala el sistema.

**9.** Un disco con tabla MBR (*Master Boot Record*, registro de arranque principal) admite como máximo 4 particiones principales.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* MBR admite **4**; GPT (*GUID Partition Table*, tabla de particiones GUID [*Globally Unique Identifier*, identificador único global]), hasta **128** en Windows.

**10.** Con firmware UEFI (*Unified Extensible Firmware Interface*) se usa la tabla de particiones GPT, y con BIOS (*Basic Input/Output System*, sistema básico de entrada y salida), MBR.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada firmware va con su tabla: BIOS con **MBR** y UEFI con **GPT**.

**11.** Un archivo de 6 GB se puede guardar en un pendrive formateado en FAT32 (*File Allocation Table*, tabla de asignación de archivos).

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* En FAT32, un archivo puede ocupar como máximo **4 GB**. NTFS (*New Technology File System*, el sistema de archivos de Windows) no tiene ese límite y, además, permite poner permisos a archivos y carpetas.

**12.** Las fases del arranque de Ubuntu, en orden, son: firmware, gestor de arranque (GRUB, *GRand Unified Bootloader*), kernel, systemd e inicio de sesión.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El firmware hace el POST y busca en el orden de arranque; después vienen GRUB, el kernel, systemd y el inicio de sesión.

**13.** Si al encender sale `grub>`, el fallo está en la fase del kernel.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Falla la fase del **gestor de arranque**: GRUB arranca, pero no encuentra su configuración.

**14.** Une cada orden con lo que hace.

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

**15.** Una máquina virtual con Ubuntu tiene la IP (*Internet Protocol*, la dirección en la red) `10.0.2.15` en NAT, y `192.168.56.101` en Host-only. Une cada `ping` con lo que pasa.

| | `ping` | | Qué pasa |
|---|---|---|---|
| 1 | En NAT, desde Ubuntu: `ping -c 4 8.8.8.8` | a | Responde: el router virtual de VirtualBox saca la máquina a Internet por la tarjeta real de Windows |
| 2 | En NAT, desde Windows: `ping 10.0.2.15` | b | No responde: Windows no tiene ninguna tarjeta en la red `10.0.2.0/24` |
| 3 | En Host-only, desde Windows: `ping 192.168.56.101` | c | Responde: el adaptador *VirtualBox Host-Only* de Windows y la máquina están en la misma red, `192.168.56.0/24` |
| 4 | En Host-only, desde Ubuntu: `ping -c 4 8.8.8.8` | d | `Network is unreachable`: sin puerta de enlace, Ubuntu no sabe por dónde enviar lo que no es de su red |
| | | e | Responde: el adaptador *VirtualBox Host-Only* de Windows está conectado con la máquina en cualquier modo de red |

1 → **a** &nbsp;&nbsp;&nbsp; 2 → **b** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* En **NAT**, el otro extremo es un router virtual de VirtualBox (`10.0.2.2`), que saca la máquina a Internet, pero Windows no está en esa red. En **Host-only**, el otro extremo es el adaptador *VirtualBox Host-Only* de Windows (`192.168.56.1`): Windows y la máquina se ven, pero no hay salida a Internet. La e es falsa: ese adaptador sale siempre en `ipconfig`, pero con la máquina en NAT no hay nadie al otro extremo.

**16.** Con la máquina en Host-only, `ping -c 4 192.168.56.1` desde Ubuntu no responde. Eso quiere decir que Ubuntu y Windows no están conectados.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La conexión existe: desde Windows, `ping 192.168.56.101` sí responde. Lo normal es que el **cortafuegos de Windows** no conteste a los `ping` que le llegan, porque suele tratar el adaptador Host-Only como una red pública.

**17.** Con la máquina en NAT, `ping -c 4 10.0.2.2` desde Ubuntu responde.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `10.0.2.2` es el **router virtual de VirtualBox**, la puerta de enlace de la máquina en NAT (la línea `default via 10.0.2.2` de `ip route`). Por él sale todo lo que Ubuntu envía fuera de su red.

**18.** En la dirección `http://192.168.56.101:8000`, `192.168.56.101` dice a qué programa de la máquina se llega, y `8000`, a qué máquina.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es al revés. La **IP** dice a qué máquina se llega, y el **puerto**, a qué programa de esa máquina: `8000` es el servidor web de Python ([apuntes de la UD2, «Los puertos: a qué programa se llega»](../UD2-sistemas-operativos-instalacion/apuntes.md#los-puertos-a-qué-programa-se-llega); [Mini servidor web, paso 4](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#paso-4--abrirla-desde-windows)).

**19.** Una máquina virtual de VirtualBox con Ubuntu sirve una página web que se abre desde el navegador de Windows. Tiene el adaptador 1 en NAT y el 2 en solo-anfitrión. Une cada parte de lo que muestra `ip -br addr` en Ubuntu con lo que es.

| | En `ip -br addr` | | Qué es |
|---|---|---|---|
| 1 | `lo`, con `127.0.0.1/8` | a | El adaptador 1, en NAT: la IP con la que Ubuntu sale a Internet, a la que Windows no llega |
| 2 | `enp0s3`, con `10.0.2.15/24` | b | El adaptador 2, en solo-anfitrión: la IP que se escribe en el navegador de Windows |
| 3 | `enp0s8`, con `192.168.56.101/24` | c | La interfaz de bucle (*loopback*): la máquina hablando consigo misma |
| 4 | El `/24` del final | d | La máscara: los 24 primeros bits son la red; no se escribe al conectarse |
| | | e | El puerto en el que escucha el servidor web |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* Cada adaptador es una tarjeta de red de la máquina, con su IP: `enp0s3` está en la red del NAT, `10.0.2.0/24`, en la que Windows no tiene ninguna tarjeta; `enp0s8`, en la red solo-anfitrión, `192.168.56.0/24`, la misma que el adaptador *VirtualBox Host-Only* de Windows. La e es falsa: `ip -br addr` no muestra puertos; el puerto va en la dirección, detrás de la IP y de dos puntos ([Mini servidor web, paso 2](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#paso-2--la-dirección-ip-de-ubuntu); [Las tarjetas de red, apartado 6](../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#6-nat-y-host-only-a-la-vez)).

**20.** Con un usuario normal, `python3 -m http.server 80` arranca un servidor web en el puerto 80.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Falla con `Permission denied`: en Linux, los puertos por debajo de **1024** solo los puede abrir `root`. Por eso la práctica usa el **8000** ([apuntes de la UD2, «Los puertos: a qué programa se llega»](../UD2-sistemas-operativos-instalacion/apuntes.md#los-puertos-a-qué-programa-se-llega); [Mini servidor web, «Más práctica» 3](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#más-práctica)).

**21.** Al abrir la página desde Windows, en la terminal del servidor de Ubuntu sale `192.168.56.1 - - […] "GET / HTTP/1.1" 200 -`. Quiere decir que Windows, desde su IP en la red solo-anfitrión, ha pedido la página y el servidor la ha entregado.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada petición deja una línea en la terminal del servidor: primero la IP de quien pide, `192.168.56.1`, la del adaptador *VirtualBox Host-Only* de Windows; al final, el **código** de la respuesta. `200` quiere decir que se ha entregado la página; `404`, que no existe ([Mini servidor web, paso 4](../UD2-sistemas-operativos-instalacion/practicas/05-mini-servidor-web.md#paso-4--abrirla-desde-windows); [apuntes de la UD2, «Los puertos: a qué programa se llega»](../UD2-sistemas-operativos-instalacion/apuntes.md#los-puertos-a-qué-programa-se-llega)).

### Instalar y actualizar sistemas libres y propietarios

**22.** Windows 11 pide un TPM (*Trusted Platform Module*, módulo de plataforma segura) 2.0, y con `tpm.msc` se comprueba si está listo para usarse.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **TPM** es un chip de la placa base que guarda claves de cifrado y ayuda a comprobar que el equipo arranca sin manipulaciones.

**23.** Un equipo tiene un procesador compatible con Windows 11 de cuatro núcleos a 2,5 GHz, 8 GB de RAM, un SSD de 256 GB y firmware UEFI con arranque seguro, pero no tiene TPM. Puede instalar Windows 11.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Cumple el procesador, la memoria, el disco y UEFI con arranque seguro, pero le falta el **TPM 2.0**.

**24.** La partición EFI (*Extensible Firmware Interface*) que crea Windows 11 tiene las herramientas para reparar Windows.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La **EFI** guarda los programas de arranque. Las herramientas para reparar Windows están en la partición de **recuperación**.

## UD3 · Linux: introducción a la terminal

**25.** Al ejecutar estas órdenes, la última muestra las frutas en el orden en que se escribieron: pera, manzana y kiwi.

```bash
echo "pera" > frutas.txt
echo "manzana" >> frutas.txt
echo "kiwi" >> frutas.txt
cat frutas.txt | sort
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El `|` es una **tubería**: pasa lo que sale de `cat` (el contenido del archivo) como entrada de `sort`, que ordena las líneas. Sale `kiwi`, `manzana` y `pera`, cada una en una línea.
