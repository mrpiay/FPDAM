# SI · A15 · Periféricos

## Introducción
Un periférico no sirve solo con enchufarlo: el sistema tiene que reconocerlo, ponerle su driver y, después, ajustarlo a quien lo usa. Esta actividad **clasifica** los periféricos de tu puesto, mira **cómo los reconoce** Windows (con los dos números que identifican a cada uno), **configura** el ratón y el teclado, **instala** una impresora y, por último, conecta el móvil por USB (*Universal Serial Bus*) para ver que un mismo aparato es para Windows un periférico distinto según su modo. En la UD2, en [A23 · Ubuntu Server en una máquina virtual](../../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md), el mismo móvil se pasa a una máquina virtual con Linux: guarda el documento de esta actividad.

El flujo de cada periférico es siempre el mismo: **se conecta → se presenta con su número de fabricante y de producto → el sistema le pone el driver → se configura**. Los pasos recorren ese flujo con periféricos distintos.

En la ficha de [A12 · Hardware y software del equipo](A12-hardware-y-software-del-equipo.md) ya están los periféricos clasificados en entrada, salida y entrada/salida, y el driver de la Wi-Fi: aquí no se repite, se parte de ahí.

| Qué | Para qué |
|---|---|
| Las herramientas de Windows | El **Device Manager** (*Administrador de dispositivos*), **Settings** (*Configuración*) y el terminal (PowerShell) |
| Un ratón USB | Ver cómo se reconoce (paso 2) y configurarlo (paso 3). En un portátil, lo del paso 3 vale también para el panel táctil |
| Tu móvil y su cable USB | El periférico del paso 5. Sirve Android o iPhone; el cable tiene que ser de datos (el de la caja del móvil lo es) |
| `perifericos.md` | El documento de la actividad, en `C:\dam\si\perifericos`. Se crea en el paso 0 |

En esta actividad se cambian ajustes del ratón, del teclado y de las impresoras, y **cada cambio se deshace en el mismo paso**: el equipo queda como estaba.

La guía está probada con **Windows 11** en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1, 1.3.7 «Periféricos» (p. 52; son las páginas impresas, en el lector hay que sumar 12): qué es un periférico, sus tres tipos y cómo se conecta, con conectores y cables o por *bluetooth*. Síntesis, *Sistemas informáticos*, capítulo 1: los controladores de dispositivos en Windows y en Ubuntu. Instalar una impresora no está en los libros.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **cada paso lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento**.

---

## Paso 0 · Preparar el documento

**Qué se consigue.** Un archivo `perifericos.md` con un apartado para cada paso, para rellenarlo en los siguientes.

**Lo que hay que saber.**

- Instalar un periférico es conectarlo y que el sistema le ponga su driver; configurarlo es ajustar cómo funciona, sin tocar el driver ([apuntes, apartado 13 · Instalar y configurar periféricos](../apuntes.md#13-instalar-y-configurar-periféricos)).

**Qué hay que hacer.** Crea la carpeta `C:\dam\si\perifericos`, ábrela en VS Code (*File > Open Folder…*) y crea dentro `perifericos.md` con este contenido:

```markdown
# Periféricos

## Clasificación

| Periférico | Tipo | Cómo se conecta |
|---|---|---|

## Cómo se reconocen

## Configuración

## Impresora

## El móvil como periférico
```

**Comprueba que…** `perifericos.md` está abierto en VS Code, con los cinco apartados vacíos.

---

## Paso 1 · Clasificar los periféricos

**Qué se consigue.** La tabla **Clasificación**, con los periféricos de tu puesto en cuatro grupos y por dónde se conecta cada uno.

**Lo que hay que saber.**

- Los periféricos son de **entrada**, de **salida** o de **entrada/salida**. Los de **almacenamiento** (disco externo, pendrive, tarjeta SD) se leen y se escriben, pero se suelen poner en un grupo aparte, porque guardan los datos.
- Se conectan por un puerto, casi siempre **USB**, o sin cables, por **Bluetooth**. Los de dentro de un portátil (teclado, panel táctil, cámara) van conectados por dentro.
- Teoría: [apuntes, apartado 13](../apuntes.md#13-instalar-y-configurar-periféricos) y [El equipo por dentro, apartado 6 · Periféricos y conectores](../apuntes-el-equipo-por-dentro.md#6-periféricos-y-conectores).

**Qué hay que hacer.**

1. Copia en la tabla **Clasificación** los periféricos de la ficha de A12, uno por fila.
2. Añade los periféricos de almacenamiento que tengas (un pendrive, una tarjeta SD, un disco externo) y la impresora del aula, si la hay.
3. En la columna **Tipo**, escribe `Entrada`, `Salida`, `Entrada/salida` o `Almacenamiento`.
4. En **Cómo se conecta**, escribe el puerto (USB-A, USB-C, HDMI, *jack* de audio…), `Bluetooth`, `Wi-Fi` o `interno`. Para ver los que van por Bluetooth: **Settings → Bluetooth & devices** (*Configuración → Bluetooth y dispositivos*).

**Comprueba que…**

- la tabla tiene al menos un periférico de cada uno de los cuatro tipos, cada uno con cómo se conecta;
- sabes explicar por qué un pendrive se puede poner en **Entrada/salida** y en **Almacenamiento**.

---

## Paso 2 · Cómo reconoce Windows un periférico

**Qué se consigue.** Los dos números con los que se presenta el ratón USB, y ver en qué puerto y en qué controlador USB está conectado.

**Lo que hay que saber.**

- Al conectarlo, cada periférico se presenta con el número de su **fabricante** (*Vendor ID*, VID) y el de su **producto** (*Product ID*, PID). Windows busca el driver que corresponde a esos números: es el **Plug and Play**.
- Los periféricos USB cuelgan de un **controlador USB** de la placa, como las ramas de un árbol.
- Teoría: [apuntes, apartado 13](../apuntes.md#13-instalar-y-configurar-periféricos) y [apartado 6 · Controladores (*drivers*)](../apuntes.md#6-controladores-drivers).

**Qué hay que hacer.**

1. Conecta el ratón USB y abre el **Device Manager** (*Administrador de dispositivos*): clic derecho en Inicio.
2. Despliega **Mice and other pointing devices** (*Mouse y otros dispositivos señaladores*) y haz doble clic en el ratón (**HID-compliant mouse**, *Mouse compatible con HID*; HID es *Human Interface Device*, dispositivo de interfaz humana).
3. Ve a la pestaña **Details** (*Detalles*) y, en **Property** (*Propiedad*), elige **Hardware Ids** (*Id. de hardware*). La primera línea es como `HID\VID_046D&PID_C077`: el fabricante es `046D` y el producto, `C077`. Apúntalos en el apartado **Cómo se reconocen**. Cierra con **Cancel** (*Cancelar*).
4. En el menú **View** (*Ver*), elige **Devices by connection** (*Dispositivos por conexión*). Despliega el árbol hasta encontrar el ratón: está debajo de **USB Input Device** (*Dispositivo de entrada USB*), que cuelga de un **USB Root Hub** (*Concentrador raíz USB*), que cuelga a su vez del controlador USB de la placa, con un nombre como **… USB 3.10 eXtensible Host Controller**. Apunta la cadena, del controlador al ratón. Vuelve a **View → Devices by type** (*Ver → Dispositivos por tipo*).
5. Lista los dispositivos USB conectados con PowerShell, en el terminal (clic derecho en Inicio → **Terminal**):

   ```powershell
   Get-PnpDevice -PresentOnly | Where-Object InstanceId -like 'USB\VID*' | Format-Table Class, FriendlyName, InstanceId
   ```

   Sale una línea por cada dispositivo USB, con su grupo (**Class**), su nombre y, en **InstanceId**, su `VID_…&PID_…`. Busca el que tiene el mismo VID y PID que el ratón. En un portátil salen también la cámara y el Bluetooth: van por dentro, pero conectados por USB. Apunta los dispositivos de la lista.

**Comprueba que…**

- el apartado **Cómo se reconocen** tiene el VID y el PID del ratón, la cadena del controlador USB al ratón y la lista de dispositivos USB de PowerShell;
- sabes explicar para qué usa Windows esos dos números.

**Si falla…**

- *En **Hardware Ids** no sale `VID_`*: estás mirando un dispositivo que no es USB, como el panel táctil de un portátil (que va por dentro). Elige el ratón USB, el que aparece y desaparece al desconectarlo.

---

## Paso 3 · Configurar el ratón y el teclado

**Qué se consigue.** Cambiar la velocidad del puntero y la distribución del teclado, comprobar el cambio y dejarlos como estaban.

**Lo que hay que saber.**

- Configurar un periférico cambia **cómo funciona** para el usuario, sin tocar su driver; se guarda para cada usuario.
- La **distribución del teclado** dice qué carácter da cada tecla: con la española, la tecla a la derecha de la L da `ñ`; con la inglesa de Estados Unidos, `;`. Con `Windows + Espacio` se cambia entre las instaladas.
- Teoría: [apuntes, apartado 13](../apuntes.md#13-instalar-y-configurar-periféricos).

**Qué hay que hacer.**

1. **El ratón.** Abre **Settings → Bluetooth & devices → Mouse** (*Configuración → Bluetooth y dispositivos → Mouse*). Apunta en **Configuración** el valor de **Mouse pointer speed** (*Velocidad del puntero del mouse*). Muévelo al máximo y prueba el ratón; después, déjalo en el valor apuntado.
2. Comprueba en el terminal el valor que ha guardado Windows:

   ```powershell
   Get-ItemProperty 'HKCU:\Control Panel\Mouse' | Format-List MouseSensitivity
   ```

   `MouseSensitivity` va de 1 a 20; el valor normal es 10. Apunta el que sale.
3. **El teclado.** Abre **Settings → Time & language → Language & region** (*Configuración → Hora e idioma → Idioma y región*). En el idioma de la lista, pulsa **…** → **Language options** (*Opciones de idioma*) y mira la lista **Keyboards** (*Teclados*). Apúntala en **Configuración**.
4. Pulsa **Add a keyboard** (*Agregar un teclado*) y añade uno que no tengas: **United States-English** (*Inglés (Estados Unidos)*) si tienes el español, o **Spanish** (*Español*) si no lo tienes.
5. Abre el Bloc de notas, pulsa `Windows + Espacio` hasta elegir el teclado nuevo y escribe la tecla de la derecha de la L. Vuelve con `Windows + Espacio` al de antes y escríbela otra vez. Apunta los dos caracteres.
6. Comprueba en el terminal los teclados instalados:

   ```powershell
   Get-WinUserLanguageList | Format-List LanguageTag, InputMethodTips
   ```

   Cada código de **InputMethodTips** es un teclado: el número tras los dos puntos es la distribución, como `0000040A` (español) o `00000409` (Estados Unidos).
7. Quita el teclado añadido: en **Keyboards**, **…** junto a él → **Remove** (*Quitar*).

**Comprueba que…**

- en **Configuración** están la velocidad del puntero, el valor de `MouseSensitivity` y los dos caracteres que dio la misma tecla con cada teclado;
- la velocidad del puntero y la lista de teclados vuelven a ser las de antes.

---

## Paso 4 · Instalar una impresora

**Qué se consigue.** Instalar a mano una impresora, ver que es un driver, un puerto y un nombre, imprimir con ella y quitarla.

**Lo que hay que saber.**

- Una impresora se instala con un **driver**, un **puerto** (por dónde se le envía lo que se imprime) y un **nombre**. Lo que se manda a imprimir espera en su **cola de impresión**.
- **Microsoft Print to PDF** es una **impresora virtual**: su driver crea un archivo PDF (*Portable Document Format*) en lugar de imprimir en papel, y su puerto, `PORTPROMPT:`, pregunta dónde guardarlo. Windows la trae instalada; en este paso se instala **otra** con el mismo driver.
- Teoría: [apuntes, apartado 13](../apuntes.md#13-instalar-y-configurar-periféricos).

**Qué hay que hacer.**

1. Mira las impresoras que tiene el equipo, en el terminal:

   ```powershell
   Get-Printer | Format-Table Name, DriverName, PortName
   ```

   Sale, entre otras, `Microsoft Print to PDF`, con el driver `Microsoft Print To PDF` y el puerto `PORTPROMPT:`. Copia la tabla en el apartado **Impresora**.
2. Abre **Settings → Bluetooth & devices → Printers & scanners** (*Configuración → Bluetooth y dispositivos → Impresoras y escáneres*) y pulsa **Add device** (*Agregar dispositivo*). Espera a que termine de buscar y pulsa **Add manually** (*Agregar manualmente*).
3. Elige **Add a local printer or network printer with manual settings** (*Agregar una impresora local o de red con configuración manual*) → **Next** (*Siguiente*).
4. En **Use an existing port** (*Usar un puerto existente*), elige **PORTPROMPT: (Local Port)** → **Next**.
5. En **Manufacturer** (*Fabricante*), elige **Microsoft**; en **Printers** (*Impresoras*), **Microsoft Print To PDF** → **Next**. Si pregunta qué versión del driver usar, deja **Use the driver that is currently installed** (*Usar el controlador instalado actualmente*) → **Next**.
6. En **Printer name** (*Nombre de la impresora*), escribe `PDF de prácticas` → **Next**. En la última pantalla, pulsa **Print a test page** (*Imprimir una página de prueba*): pide dónde guardar el PDF. Guárdalo en `C:\dam\si\perifericos` como `prueba.pdf`. Pulsa **Finish** (*Finalizar*).
7. Vuelve a escribir `Get-Printer | Format-Table Name, DriverName, PortName` y copia la línea nueva en **Impresora**.
8. Abre `prueba.pdf`: es la página de prueba, con el nombre de la impresora y su driver.
9. Quita la impresora: en **Printers & scanners**, pulsa **PDF de prácticas** → **Remove** (*Quitar*) → **Yes** (*Sí*).

**Comprueba que…**

- el apartado **Impresora** tiene la línea de `PDF de prácticas` con su driver y su puerto, y `prueba.pdf` está en la carpeta;
- `Get-Printer` ya no muestra `PDF de prácticas`;
- sabes explicar qué tienen en común `Microsoft Print to PDF` y `PDF de prácticas` y en qué se diferencian.

**Si falla…**

- *No sale **Add manually***: espera a que termine la búsqueda; el enlace aparece al final, en la misma línea que **Add device**.
- *No se crea el PDF*: al imprimir la página de prueba, la ventana para guardarlo puede quedar detrás de las demás. Búscala en la barra de tareas.

---

## Paso 5 · El móvil en Windows

**Qué se consigue.** Ver que un mismo periférico, el móvil, es para Windows un dispositivo distinto, con otro driver, según el modo USB que se elija.

**Lo que hay que saber.**

- Conectado por USB, **el móvil decide qué tipo de dispositivo es**, según el modo que se elija en su pantalla.
- Para el ordenador, cada modo es un dispositivo distinto, con su propio driver: ninguno (solo carga), un dispositivo portátil (MTP, *Media Transfer Protocol*, el protocolo de transferencia de archivos multimedia) o una tarjeta de red (compartir conexión).
- Teoría: [apuntes, «El móvil como periférico»](../apuntes-el-equipo-por-dentro.md#el-móvil-como-periférico).

**Qué hay que hacer.** Conecta el móvil al ordenador con su cable USB y desbloquéalo. Abre el **Device Manager** (*Administrador de dispositivos*) y déjalo a la vista.

1. **Solo carga.** En Android, despliega las notificaciones y pulsa la de **USB** (algo como *Cargando este dispositivo por USB*). Elige **Sin transferencia de datos** (o *Solo carga*). En el Administrador de dispositivos no aparece nada nuevo: el móvil solo toma corriente.
2. **Transferencia de archivos.** Elige **Transferencia de archivos** (*File transfer*, MTP). Aparece en **Portable Devices** (*Dispositivos portátiles*) con el nombre del móvil. Haz doble clic → pestaña **Driver** (*Controlador*) y apunta el **proveedor** del driver; en la pestaña **Details** (*Detalles*), **Hardware Ids** (*Id. de hardware*), apunta el **VID** y el **PID**, como con el ratón en el paso 2. Abre el **Explorador de archivos**: el móvil sale en *Este equipo* y se ven sus carpetas, pero sin letra de unidad: no es un disco.
3. **Compartir conexión.** Elige **Compartir conexión por USB** (*USB tethering*; en algunos móviles está en *Ajustes → Red → Zona Wi-Fi/compartir conexión*). Ahora aparece en **Network adapters** (*Adaptadores de red*), con un nombre como *Remote NDIS based Internet Sharing Device* (NDIS es *Network Driver Interface Specification*): para Windows, el móvil es una tarjeta de red. Desactívalo después.
4. **Con un iPhone:** al conectarlo, en el iPhone pulsa **Confiar** (*Trust*) y escribe el código. Aparece en **Portable Devices** como *Apple iPhone*. Haz el punto 2 y, en lugar del punto 3, apunta solo que en un iPhone el modo no se elige en una notificación.
5. En el apartado **El móvil como periférico** del documento, apunta en una tabla, para cada modo: dónde aparece en el Administrador de dispositivos y con qué nombre.

**Comprueba que…**

- el documento tiene, para cada modo que has probado, dónde aparece el móvil en el Administrador de dispositivos, y el VID y el PID en **Transferencia de archivos**;
- sabes explicar por qué el mismo móvil aparece como dispositivos distintos y qué tiene que ver con los drivers ([apuntes, «El móvil como periférico»](../apuntes-el-equipo-por-dentro.md#el-móvil-como-periférico)).

**Si falla…**

- *No sale la notificación de USB, o no aparece nada en ningún modo*: el cable solo sirve para cargar. Usa el de la caja del móvil u otro de datos.
- *Al elegir transferencia de archivos, el Explorador no muestra carpetas*: desbloquea el móvil; con la pantalla bloqueada no deja ver sus archivos.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| En **Hardware Ids** no sale `VID_` | Es un dispositivo interno, no USB. Elige el ratón USB (paso 2) |
| No sale **Add manually** (*Agregar manualmente*) | Espera a que termine la búsqueda de impresoras (paso 4) |
| No se crea el PDF de la página de prueba | La ventana para guardarlo ha quedado detrás: búscala en la barra de tareas (paso 4) |
| El móvil no aparece al conectarlo, en ningún modo | El cable solo sirve para cargar. Usa uno de datos (paso 5) |
| El Explorador no muestra las carpetas del móvil | Desbloquea el móvil (paso 5) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| Los periféricos del puesto están clasificados en entrada, salida, entrada/salida y almacenamiento, con cómo se conecta cada uno |  |
| Se sabe ver el VID y el PID de un periférico en Windows y para qué sirven, y de qué controlador USB cuelga |  |
| Se ha cambiado la velocidad del puntero y la distribución del teclado, se ha comprobado y se ha dejado como estaba |  |
| Se ha instalado una impresora con su driver, su puerto y su nombre, se ha impreso con ella y se ha quitado |  |
| El móvil se ha visto en Windows en varios modos USB y se sabe por qué cada uno es un dispositivo distinto |  |

---

## Hazlo tú

Una tarea corta, sin pasos, para comprobar que se ha entendido la actividad. Lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### Un pendrive

Conecta un pendrive y averigua en qué grupo del Administrador de dispositivos aparece, su VID y su PID, y si el Explorador de archivos le da letra de unidad. Apunta en el apartado **El móvil como periférico** en qué se diferencia del móvil en **Transferencia de archivos**.

**Pista.** Es un periférico de almacenamiento ([apuntes, apartado 13](../apuntes.md#13-instalar-y-configurar-periféricos)): búscalo en **Disk drives** (*Unidades de disco*), el grupo donde el Administrador de dispositivos muestra el disco del equipo. El VID y el PID se ven como los del ratón en el paso 2.

**Comprueba que…** el documento dice dónde aparece el pendrive, con qué nombre, su VID y su PID, y por qué él tiene letra de unidad y el móvil no.

<details>
<summary>Solución</summary>

El pendrive aparece en **Disk drives** (*Unidades de disco*), junto al disco del equipo, con el nombre de su fabricante seguido de *USB Device*; en **Hardware Ids** sale como `USBSTOR\Disk…`, y el VID y el PID están en el dispositivo USB del que cuelga, **USB Mass Storage Device** (*Dispositivo de almacenamiento masivo USB*), en **Universal Serial Bus controllers** (*Controladoras de bus serie universal*). El Explorador le da una letra (`D:`, `E:`…) en *Este equipo*: para Windows es **un disco**, y lee y escribe directamente en su sistema de archivos. El móvil en transferencia de archivos aparece en **Portable Devices** y no tiene letra: Windows no ve su disco, sino que le pide los archivos con MTP, y es el móvil quien los entrega. Antes de desconectar el pendrive, se expulsa desde el Explorador (clic derecho → **Eject**, *Expulsar*).

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** Clasifica en entrada, salida, entrada/salida o almacenamiento: un lector de códigos de barras, unas gafas de realidad virtual, una tarjeta microSD, un proyector, un mando de videojuegos con vibración.

<details>
<summary>Solución</summary>

Entrada: el lector de códigos de barras. Salida: el proyector. Entrada/salida: las gafas de realidad virtual (muestran la imagen y detectan el movimiento de la cabeza) y el mando con vibración (recibe las pulsaciones y vibra). Almacenamiento: la tarjeta microSD.

</details>

**2.** En **Hardware Ids** de un teclado sale `USB\VID_046D&PID_C31C`. ¿Cuál es el número del fabricante y cuál el del producto? ¿Cómo saldría en `lsusb` en Linux?

<details>
<summary>Solución</summary>

El fabricante es `046D` y el producto, `C31C`. En `lsusb` sale como `ID 046d:c31c`: los mismos números, en minúsculas y separados por dos puntos.

</details>

**3.** Se instala una impresora láser de red en el aula. ¿Qué tres cosas necesita Windows para instalarla? ¿Cuál de ellas cambia respecto a `PDF de prácticas`?

<details>
<summary>Solución</summary>

Un **driver**, un **puerto** y un **nombre**. Cambian el driver (el de esa impresora, que convierte lo impreso en lo que ella entiende) y el puerto: en lugar de `PORTPROMPT:`, que guarda en un archivo, un puerto de red con la dirección IP (*Internet Protocol*) de la impresora ([apuntes, apartado 13](../apuntes.md#13-instalar-y-configurar-periféricos)).

</details>

**4.** Después de añadir el teclado de Estados Unidos, al escribir la contraseña de Windows sale mal. ¿Qué ha pasado y cómo se arregla?

<details>
<summary>Solución</summary>

Está activa la distribución de Estados Unidos, y algunas teclas dan otros caracteres (la `ñ` da `;`, por ejemplo). Se cambia a la española con `Windows + Espacio` y se escribe otra vez.

</details>
