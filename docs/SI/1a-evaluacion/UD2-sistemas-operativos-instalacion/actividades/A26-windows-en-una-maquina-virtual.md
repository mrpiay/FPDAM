# SI · A26 · Windows en una máquina virtual

**Para descargar:** la ISO (*imagen ISO*: un archivo con la copia exacta de un disco) de **Windows 11 Enterprise de evaluación**, en español, del [Centro de evaluación de Microsoft](https://www.microsoft.com/es-es/evalcenter/download-windows-11-enterprise) (unos 5–6 GB; cómo se elige el enlace, en «Lo que necesitas»).

## Introducción
En la práctica [A23 · Ubuntu Server en una máquina virtual](A23-ubuntu-server-en-una-maquina-virtual.md) instalaste un sistema libre, Ubuntu Server, en una máquina virtual. Ahora toca un sistema **propietario**: Windows 11, el que exige más al equipo (TPM [*Trusted Platform Module*, módulo de plataforma segura] 2.0 y arranque seguro). Lo instalas en una máquina virtual nueva, lo **actualizas**, creas un **punto de restauración**, **instalas, actualizas y desinstalas aplicaciones**, vuelves al punto de restauración y **documentas todo** mientras lo haces: cómo es la máquina, qué se decide en cada pantalla, qué incidencias salen y cómo se comprueba que todo funciona.

Es la **UD2 · Sistemas operativos. Instalación**: planificar, instalar y actualizar un sistema propietario, instalar y desinstalar aplicaciones, recuperar el sistema y documentar el proceso.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **lo que se hace en la máquina lo haces tú**, y el documento cuenta **tu instalación**, con sus incidencias. El objetivo es que lo que hagas **cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **por qué** se hace cada cosa.

**El objetivo es entender cada paso:** es lo que necesitas para responder el [cuestionario C2](../C2.md) y preparar los exámenes.

---

## Lo que necesitas

| Qué | Para qué | Pasos |
|---|---|---|
| **La ISO de Windows 11 Enterprise de evaluación**, en español (unos 5–6 GB) | El medio de instalación. Es gratuita y funciona 90 días | 1 |
| **VirtualBox 7** | El hipervisor, el de la práctica Ubuntu Server en una máquina virtual | 1 a 10 |
| **Unos 30 GB libres** en el disco de tu ordenador y **8 GB de RAM** (*Random Access Memory*, memoria de acceso aleatorio) o más | El disco virtual es dinámico: crece hasta unos 20 GB con Windows instalado | 0 y 1 |
| **`instalacion-windows.md`** | El documento de la instalación. Se crea en el paso 0 y se rellena en todos | Todos |

**Dónde se descarga la ISO.** En el [Centro de evaluación de Microsoft](https://www.microsoft.com/es-es/evalcenter/download-windows-11-enterprise) («Selecciona la descarga de Windows 11 Empresas»): en la sección **Español**, el enlace **Edición de 64 bits** de **ISO: descarga de Empresas** (no el de la versión LTSC, *Long-Term Servicing Channel*, el canal de soporte a largo plazo). La descarga es gratuita y no pide clave de producto; la evaluación dura **90 días**, y al terminar el fondo se pone negro y el equipo se apaga cada hora, lo que en una máquina virtual de prácticas no importa. Se descarga una sola vez y se guarda: sirve también para [A27 · Dos sistemas en la misma máquina: el arranque dual](A27-arranque-dual.md).

La guía está probada con **Windows 11** como anfitrión y **VirtualBox 7.2**, los dos en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español. Windows 11 de la máquina virtual se instala en español, así que lo que se hace dentro de la máquina (pasos 2 a 10) va con los nombres en español, como salen en su pantalla.

## Qué se trabaja

| Qué | Pasos |
|---|---|
| Comprobar que el equipo puede con Windows 11 en una máquina virtual | 0 |
| Crear una máquina virtual que cumpla los requisitos de Windows 11 | 1 |
| Instalar Windows: las pantallas y lo que se decide en cada una | 2 y 3 |
| Integrar la máquina y comprobar controladores y TPM | 4 |
| Las particiones que crea Windows | 5 |
| Actualizar Windows con Windows Update | 6 |
| Crear un punto de restauración | 7 |
| Instalar, actualizar y desinstalar aplicaciones con `winget` y Configuración | 8 |
| Volver al punto de restauración | 9 |
| Documentar el proceso | Todos, y 10 |

**Los pasos se hacen en orden.**

---

## Paso 0 · Comprobar el equipo y preparar el documento

**Qué se consigue.** Saber si tu ordenador puede con una máquina virtual de Windows 11 y tener el documento de la instalación listo para rellenar.

**Lo que hay que saber.**

- Windows 11 exige, además de procesador, memoria y disco, un firmware **UEFI (*Unified Extensible Firmware Interface*) con arranque seguro** y un chip **TPM 2.0**.
- En una máquina virtual hace falta, además, la **virtualización asistida por hardware** (Intel VT [*Virtualization Technology*] o AMD-V), y lo que se da a la máquina se quita al equipo real.
- La instalación se **documenta mientras se hace**: los detalles se olvidan enseguida.
- Teoría: [Instalar Windows, apartado 2 · Los requisitos de Windows 11](../apuntes-instalar-windows.md#2-los-requisitos-de-windows-11-y-cómo-se-comprueban) y [apartado 6 · Documentar la instalación](../apuntes-instalar-windows.md#6-documentar-la-instalación).

**Qué hay que hacer.**

1. Abre el **Task Manager** (*Administrador de tareas*, `Ctrl + Mayús + Esc`), pestaña **Performance** (*Rendimiento*):
   - en **CPU** (*Central Processing Unit*, unidad central de proceso), comprueba que **Virtualization** (*Virtualización*) dice **Enabled** (*Habilitado*) y apunta los **Cores** (*Núcleos*) y los **Logical processors** (*Procesadores lógicos*);
   - en **Memory** (*Memoria*), apunta la memoria total y la que está **In use** (*En uso*): a la máquina se le darán 4 GB, que tienen que quedar libres;
   - en el **File Explorer** (*Explorador de archivos*), comprueba que `C:` tiene **30 GB libres** o más.
2. Crea la carpeta `C:\dam\si\windows`, ábrela en VS Code (*File > Open Folder…*) y crea dentro el archivo `instalacion-windows.md` con este contenido:

```markdown
# Instalación de Windows 11 en una máquina virtual

Fecha:
Autor o autora:

## 1. El equipo anfitrión

| Dato | Valor |
|---|---|
| Procesador (núcleos / procesadores lógicos) | |
| Virtualización | |
| Memoria total / en uso | |
| Espacio libre en C: | |
| VirtualBox (versión) | |

## 2. La máquina virtual

| Ajuste | Valor | Por qué |
|---|---|---|
| Nombre | | |
| Sistema operativo | | |
| Memoria base | | |
| Procesadores | | |
| EFI | | |
| TPM | | |
| Arranque seguro | | |
| Disco | | |
| Orden de arranque | | |
| ISO | | |

## 3. La instalación, pantalla a pantalla

| Pantalla | Qué se eligió | Por qué |
|---|---|---|

## 4. Incidencias

| Qué pasó | Cómo se resolvió |
|---|---|

## 5. Comprobaciones después de instalar

| Qué | Cómo se comprobó | Resultado |
|---|---|---|

## 6. Las particiones de Windows

| Partición | Tamaño | Sistema de archivos | Para qué |
|---|---|---|---|

## 7. Actualizaciones

| Actualización (código KB) | Tipo | Estado |
|---|---|---|

## 8. Aplicaciones

| Aplicación | Qué se hizo | Cómo (orden o menú) | Resultado |
|---|---|---|---|

## 9. Puntos de restauración

| Punto | Cuándo y por qué se creó | Se volvió a él | Qué cambió al volver |
|---|---|---|---|
```

3. Rellena el apartado **1. El equipo anfitrión**. La versión de VirtualBox está en su menú **Help → About VirtualBox…** (*Ayuda → Acerca de VirtualBox…*).

**Comprueba que…**

- la virtualización está habilitada y tu equipo tiene 4 GB de RAM y 30 GB de disco libres para la máquina;
- el apartado 1 del documento está completo.

**Si falla…**

- *Virtualization: Disabled* (*Virtualización: Deshabilitado*): hay que activarla en el firmware (Intel VT-x o AMD-V) antes de seguir, porque sin ella la máquina no arranca ([apuntes, apartado 2](../apuntes-instalar-windows.md#2-los-requisitos-de-windows-11-y-cómo-se-comprueban)).
- *Hay menos de 4 GB de RAM libres*: cierra los programas que no uses (el navegador con muchas pestañas consume mucho) y vuelve a mirar.

---

## Paso 1 · Crear la máquina virtual

**Qué se consigue.** Una máquina `windows11` que cumpla los requisitos de Windows 11, con la ISO en su unidad óptica.

**Lo que hay que saber.**

- La máquina tiene que cumplir los requisitos de Windows 11: UEFI con arranque seguro, TPM 2.0, memoria y disco suficientes.
- Si se elige la ISO al crear la máquina y no se marca **Skip Unattended Installation**, VirtualBox instala Windows solo, sin que se vean las pantallas.
- Teoría: [Instalar Windows, apartado 3 · La máquina virtual para Windows 11 en VirtualBox](../apuntes-instalar-windows.md#3-la-máquina-virtual-para-windows-11-en-virtualbox).

**Qué hay que hacer.**

1. En VirtualBox, **Machine → New…** (*Máquina → Nueva…*, `Ctrl + N`) y, si no lo está, pulsa **Expert Mode** (*Modo experto*).
2. En **Name and Operating System** (*Nombre y sistema operativo*):
   - **Name** (*Nombre*): `windows11`;
   - **ISO Image** (*Imagen ISO*): la ISO de Windows 11;
   - **Type** (*Tipo*): `Microsoft Windows`; **Version** (*Versión*): `Windows 11 (64-bit)`;
   - marca **Skip Unattended Installation** (*Omitir la instalación desatendida*): la instalación será **interactiva**, para ver y documentar cada pantalla.
3. En **Hardware**: **Base Memory** (*Memoria base*) `4096 MB`, **Processors** (*Procesadores*) `2` y **Enable EFI** (*Habilitar EFI*) marcado.
4. En **Hard Disk** (*Disco duro*): **Create a Virtual Hard Disk Now** (*Crear un disco duro virtual ahora*), `80 GB`, tipo **VDI** (*VirtualBox Disk Image*, el formato de disco de VirtualBox), con **Pre-allocate Full Size** (*Reservar el tamaño completo*) **sin marcar**: disco dinámico.
5. Pulsa **Finish** (*Terminar*). Con la máquina seleccionada, **Settings** (*Configuración*):
   - **System → Motherboard** (*Sistema → Placa base*): **TPM** `v2.0`, **Enable Secure Boot** (*Habilitar arranque seguro*) marcado y, en **Boot Order** (*Orden de arranque*), **Optical** (*Óptica*) delante de **Hard Disk** (*Disco duro*);
   - **Storage** (*Almacenamiento*): la unidad óptica tiene la ISO de Windows.
6. Rellena el apartado **2. La máquina virtual** del documento: cada ajuste, su valor y por qué (por ejemplo, «TPM v2.0: lo exige Windows 11»).

**Comprueba que…**

- la máquina `windows11` tiene 4096 MB, 2 procesadores, EFI, TPM 2.0, arranque seguro y un disco VDI dinámico de 80 GB, y la ISO en la unidad óptica, que va primera en el orden de arranque;
- el apartado 2 del documento tiene todos los ajustes con su porqué.

**Si falla…**

- *VirtualBox marca la memoria o los procesadores en rojo*: el anfitrión no puede darlos. Baja la memoria a la zona verde (mínimo 4096 MB para Windows 11) o cierra programas.
- *No aparece la opción TPM*: tu VirtualBox es anterior a la versión 7. Actualízalo antes de seguir.

---

## Paso 2 · Instalar Windows

**Qué se consigue.** Windows 11 copiado en el disco de la máquina, con cada decisión apuntada en el documento.

**Lo que hay que saber.**

- La instalación sigue el proceso de casi todos los sistemas: arrancar desde el medio, idioma y teclado, **particionar** el disco, copiar el sistema y reiniciar.
- Teoría: [Instalar Windows, apartado 4 · El proceso de instalación](../apuntes-instalar-windows.md#4-el-proceso-de-instalación) y [apuntes de la UD2, apartado 6 · Instalar un sistema operativo](../apuntes.md#6-instalar-un-sistema-operativo).

**Qué hay que hacer.**

1. Pulsa **Start** (*Iniciar*). Si sale el mensaje para arrancar desde el CD o el DVD (*Compact Disc*, *Digital Versatile Disc*), **Press any key to boot from CD or DVD…**, pulsa una tecla enseguida: si no, la máquina intenta arrancar desde el disco vacío.
2. Sigue las pantallas del [apartado 4 de los apuntes](../apuntes-instalar-windows.md#4-el-proceso-de-instalación):
   - **idioma, formato de hora y moneda, y teclado**: Español (España);
   - **Instalar ahora**;
   - **términos de la licencia**: acéptalos;
   - **tipo de instalación**: **Personalizada: instalar solo Windows (avanzado)**;
   - **dónde instalar**: **Espacio sin asignar en la unidad 0** y **Siguiente**, sin crear particiones: Windows crea las que necesita.
3. Windows copia los archivos y se reinicia solo. **Mientras copia** (tarda entre 10 y 20 minutos), apunta en el apartado **3. La instalación, pantalla a pantalla** cada pantalla, qué elegiste y por qué, y en **4. Incidencias**, cualquier cosa que no saliera a la primera.

**Comprueba que…**

- la instalación avanza por «Copiando archivos de Windows» e «Instalando características»;
- el apartado 3 del documento tiene las pantallas, de la del idioma a la de dónde instalar, con lo elegido y su porqué.

**Si falla…**

- *Sale «Este equipo no puede ejecutar Windows 11»*: falta TPM 2.0 o arranque seguro. Apaga la máquina (**File → Close… → Power off the machine**, *Archivo → Cerrar… → Apagar la máquina*), revisa **System → Motherboard** y vuelve a empezar. Apúntalo en Incidencias.
- *Sale la consola de UEFI (`Shell>`) o «No bootable medium found»*: no se pulsó una tecla a tiempo o la ISO no está en la unidad óptica. Reinicia la máquina (**Machine → Reset**, *Máquina → Reiniciar*) y pulsa una tecla en cuanto salga el mensaje.
- *El ratón se queda dentro de la máquina*: suéltalo con la **tecla anfitrión**, `Ctrl` derecho.

---

## Paso 3 · La configuración inicial

**Qué se consigue.** Entrar en el escritorio de Windows 11 con un **usuario local**, sin cuenta de Microsoft.

**Lo que hay que saber.**

- Después de copiar el sistema, Windows pide la configuración inicial: región, teclado, red y usuario.
- Teoría: [Instalar Windows, apartado 4 · El proceso de instalación](../apuntes-instalar-windows.md#4-el-proceso-de-instalación).

**Qué hay que hacer.**

1. Tras el reinicio, Windows pregunta la **región** (España), la **distribución de teclado** (Español) y si quieres otra (**Omitir**). Después configura la red: la máquina tiene Internet por NAT (*Network Address Translation*, traducción de direcciones de red).
2. En la pantalla de la cuenta, pulsa **Opciones de inicio de sesión** y elige **Unirse a un dominio** (o **Unirse al dominio en su lugar**). Así se crea un **usuario local**: escribe `dam` como nombre, una contraseña que recuerdes y las tres **preguntas de seguridad**.
3. En las pantallas de **privacidad** (ubicación, encontrar mi dispositivo, datos de diagnóstico, publicidad…), elige **No** en todas: se pueden cambiar después.
4. Espera a que Windows termine de configurarse, sin apagar la máquina. Cuando salga el escritorio, si pregunta si el equipo puede ser **detectable en la red**, responde **No**: la red de la máquina es NAT, no una red de confianza.
5. **Quita la ISO** de la unidad óptica: en la ventana de la máquina, **Devices → Optical Drives → Remove disk from virtual drive** (*Dispositivos → Unidades ópticas → Quitar disco de la unidad virtual*).
6. Sigue apuntando en el documento: las pantallas de este paso en el apartado 3 y lo que no salió a la primera en el 4.

**Comprueba que…**

- estás en el escritorio de Windows 11, con el menú Inicio en el centro de la barra de tareas, y has entrado con el usuario local `dam`;
- la ISO ya no está en la unidad óptica;
- el apartado 3 del documento llega hasta el escritorio.

**Si falla…**

- *No sale «Opciones de inicio de sesión» y pide una cuenta de Microsoft*: no es la ISO de evaluación de Enterprise, sino una de Home o Pro, que no permiten crear un usuario local. Apúntalo en Incidencias y repite la instalación desde el paso 1 con la ISO de evaluación.

---

## Paso 4 · Después de instalar

**Qué se consigue.** Integrar la máquina con el anfitrión y comprobar que Windows funciona: controladores y TPM.

**Lo que hay que saber.**

- Las **Guest Additions** se instalan en el sistema invitado para integrarlo con el anfitrión: el ratón, la pantalla, el portapapeles.
- Sin ellas, en una máquina recién instalada suele faltar el controlador de pantalla: aparece el **Adaptador de pantalla básico de Microsoft**.
- Teoría: [Instalar Windows, apartado 5 · Después de instalar](../apuntes-instalar-windows.md#5-después-de-instalar).

**Qué hay que hacer.**

1. **Guest Additions:** en la ventana de la máquina, **Devices → Insert Guest Additions CD image…** (*Dispositivos → Insertar imagen de CD de las «Guest Additions»…*). En el Explorador de archivos de Windows, abre la unidad de CD y ejecuta **`VBoxWindowsAdditions.exe`**, acepta las preguntas y **reinicia** la máquina. Después, la pantalla se ajusta al tamaño de la ventana y el ratón entra y sale sin la tecla anfitrión.
2. **Controladores:** botón secundario sobre **Inicio → Administrador de dispositivos**. Comprueba que ningún dispositivo tiene **marca amarilla** y, en **Adaptadores de pantalla**, que ya no sale el **Adaptador de pantalla básico de Microsoft**, sino el de VirtualBox.
3. **TPM:** `Windows + R`, escribe `tpm.msc` e Intro: tiene que decir **«TPM está listo para usarse»** y **«Versión de la especificación: 2.0»**.
4. Rellena el apartado **5. Comprobaciones después de instalar**: qué comprobaste, cómo y el resultado de cada una.

**Comprueba que…**

- la pantalla se adapta a la ventana y el Administrador de dispositivos no tiene avisos amarillos;
- `tpm.msc` muestra el TPM listo, versión 2.0;
- el apartado 5 del documento tiene las tres comprobaciones con su resultado.

**Si falla…**

- *Al insertar el CD de las Guest Additions no aparece nada*: abre el Explorador de archivos y entra en la unidad de CD (`D:`) a mano.

---

## Paso 5 · Las particiones de Windows

**Qué se consigue.** Ver qué particiones creó Windows en el disco vacío y para qué sirve cada una.

**Lo que hay que saber.**

- En un disco **GPT** (*GUID Partition Table*, tabla de particiones GUID [*Globally Unique Identifier*, identificador único global]), Windows crea la partición de sistema **EFI**, la **reservada**, MSR (*Microsoft Reserved Partition*, la partición reservada de Microsoft), **C:** en **NTFS** (*New Technology File System*, el sistema de archivos de Windows) y la de **recuperación**.
- `diskpart` muestra lo mismo que Administración de discos desde la línea de comandos, también la partición reservada.
- Teoría: [Instalar Windows, «MBR y GPT»](../apuntes-instalar-windows.md#mbr-y-gpt) y [«FAT32 y NTFS»](../apuntes-instalar-windows.md#fat32-y-ntfs) (MBR: *Master Boot Record*, registro de arranque principal; FAT32: *File Allocation Table*, tabla de asignación de archivos).

**Qué hay que hacer.**

1. Botón secundario sobre **Inicio → Administración de discos**. En el **Disco 0** salen las particiones: la **partición de sistema EFI**, **`C:`** y la **partición de recuperación**. Apunta el tamaño y el sistema de archivos de cada una.
2. Abre el **Terminal** como administrador (botón secundario sobre **Inicio → Terminal (Administrador)**) y escribe:

   ```text
   diskpart
   list disk
   select disk 0
   list partition
   list volume
   exit
   ```

   `list disk` marca el disco con `*` en la columna **Gpt**: el disco es GPT. `list partition` muestra además la partición **reservada** (MSR), que Administración de discos no enseña.
3. Rellena el apartado **6. Las particiones de Windows** del documento, con todas las particiones de `list partition`, su tamaño, su sistema de archivos y para qué sirve cada una.

**Comprueba que…**

- el apartado 6 del documento tiene las particiones EFI, reservada, `C:` y recuperación, con su tamaño y su uso;
- sabes decir por qué el disco es GPT y no MBR.

---

## Paso 6 · Actualizar Windows

**Qué se consigue.** Windows con todas las actualizaciones instaladas, y cada una apuntada en el documento con su código.

**Lo que hay que saber.**

- **Windows Update** busca, descarga e instala las actualizaciones: corrigen fallos, cierran agujeros de seguridad y añaden funciones. Cada una tiene un código **KB** (*Knowledge Base*, el artículo de Microsoft que la explica).
- Cada mes llega una **actualización acumulativa**, que incluye todas las anteriores. Muchas necesitan **reiniciar** para terminar de instalarse.
- Se pueden **pausar** (no se aconseja) y, en **Opciones avanzadas**, elegir cuándo se instalan.
- Teoría: [Instalar Windows, apartado 5 · Después de instalar](../apuntes-instalar-windows.md#5-después-de-instalar) y [apuntes de la UD2, apartado 9 · Actualizaciones y aplicaciones](../apuntes.md#9-actualizaciones-y-aplicaciones).

**Qué hay que hacer.**

1. **Configuración → Windows Update → Buscar actualizaciones**. Sale la lista de lo que encuentra: la actualización acumulativa, la de seguridad de .NET, la herramienta de eliminación de software malintencionado… Pulsa **Descargar e instalar todo** si no empiezan solas. En una máquina recién instalada tarda entre 20 y 40 minutos.
2. Cuando diga **Es necesario reiniciar**, pulsa **Reiniciar ahora**. Al volver, entra otra vez en **Windows Update** y pulsa **Buscar actualizaciones** hasta que diga **Estás al día**.
3. Abre **Windows Update → Historial de actualizaciones**: las actualizaciones instaladas, agrupadas por tipo (de calidad, de controladores, de definiciones…), con su código **KB** y su fecha.
4. Mira **Windows Update → Opciones avanzadas**: las **horas activas** (cuándo no reinicia solo) y si recibe actualizaciones de otros productos de Microsoft. Solo mira: no cambies nada.
5. Rellena el apartado **7. Actualizaciones** del documento con lo que dice el historial: cada actualización, su tipo y su estado. Si alguna falló, apúntala también en **4. Incidencias**.

**Comprueba que…**

- **Windows Update** dice **Estás al día**;
- el apartado 7 del documento tiene las actualizaciones del historial, con su código KB;
- sabes explicar por qué basta con instalar la última actualización acumulativa.

**Si falla…**

- *Una actualización se queda en «Pendiente de instalación» o falla con un código de error*: reinicia la máquina y vuelve a **Buscar actualizaciones**. Apunta el código del error en Incidencias.

---

## Paso 7 · Crear un punto de restauración

**Qué se consigue.** La protección del sistema activada en `C:` y un punto de restauración `antes-de-aplicaciones`, al que volver si lo que se instale después estropea Windows.

**Lo que hay que saber.**

- Un **punto de restauración** guarda los archivos del sistema, el registro, los drivers y los programas instalados en un momento. **Restaurar sistema** vuelve a ese momento **sin tocar los archivos personales**.
- Hay que tener activada la **protección del sistema** en la unidad. Con ella, Windows crea puntos solo antes de las actualizaciones; antes de un cambio arriesgado, se crea uno a mano.
- No es una copia de seguridad: está en el mismo disco y no guarda los documentos.
- Teoría: [Instalar Windows, «Puntos de restauración»](../apuntes-instalar-windows.md#puntos-de-restauración).

**Qué hay que hacer.**

1. En Inicio, escribe `Crear un punto de restauración` y ábrelo: es la pestaña **Protección del sistema** de **Propiedades del sistema**. En **Configuración de protección**, la unidad **Disco local (C:) (Sistema)** dice si la protección está **Activada** o **Desactivada**.
2. Si está desactivada, selecciona `C:`, pulsa **Configurar…**, marca **Activar protección del sistema**, mueve **Uso máximo** a un 5 % y pulsa **Aceptar**. Ahora `C:` dice **Activada**.
3. Pulsa **Crear…**, escribe `antes-de-aplicaciones` y pulsa **Crear**. Al terminar: **El punto de restauración se creó correctamente**.
4. Pulsa **Restaurar sistema…** → **Siguiente** solo para ver la lista: está `antes-de-aplicaciones`, de tipo **Manual**, con la fecha y la hora de ahora. Sal con **Cancelar**: todavía no se restaura nada.
5. Apunta en el apartado **9. Puntos de restauración** del documento el punto, cuándo y por qué lo creaste.

**Comprueba que…**

- la unidad `C:` dice **Activada** en **Protección del sistema**;
- en la lista de **Restaurar sistema** está el punto `antes-de-aplicaciones`, de tipo Manual;
- sabes explicar en qué se diferencia un punto de restauración de la instantánea que se toma en VirtualBox.

**Si falla…**

- *El botón **Crear…** está en gris*: la protección no está activada en `C:`. Repite el punto 2.

---

## Paso 8 · Instalar, actualizar y desinstalar aplicaciones

**Qué se consigue.** Una aplicación, 7-Zip, instalada con `winget`, vista en **Configuración → Aplicaciones**, desinstalada desde allí e instalada otra vez; y la lista de aplicaciones que tienen actualizaciones.

**Lo que hay que saber.**

- **`winget`** es el gestor de paquetes de Windows, como `apt` en Ubuntu: busca el programa en un repositorio, descarga su instalador oficial y lo instala. Cada programa tiene un **identificador** (`Id`).
- **Configuración → Aplicaciones → Aplicaciones instaladas** lista todos los programas y deja desinstalarlos.
- Instalar o desinstalar cambia el sistema: Windows pide confirmación con el **Control de cuentas de usuario**.
- Teoría: [Instalar Windows, «Instalar, actualizar y desinstalar aplicaciones»](../apuntes-instalar-windows.md#instalar-actualizar-y-desinstalar-aplicaciones).

**Qué hay que hacer.**

1. Botón secundario sobre **Inicio → Terminal** (sin administrador) y busca 7-Zip, un compresor de archivos libre:

   ```powershell
   winget search 7zip
   ```

   La primera vez pregunta si aceptas las condiciones de los repositorios: escribe `Y` e **Intro**. Sale una tabla con **Nombre**, **Id**, **Versión** y **Origen**; el de 7-Zip es `7zip.7zip`.
2. Instálalo con su `Id`:

   ```powershell
   winget install --id 7zip.7zip -e
   ```

   `winget` descarga el instalador, comprueba su firma (*hash*) y lo ejecuta. Cuando salga el **Control de cuentas de usuario**, pulsa **Sí**. Termina con **Instalado correctamente**.
3. Comprueba que está, de dos formas:
   - en el Terminal, `winget list 7zip`: sale con su versión;
   - en **Configuración → Aplicaciones → Aplicaciones instaladas**: está en la lista, con su tamaño y su versión.
4. **Las actualizaciones de las aplicaciones.** En el Terminal:

   ```powershell
   winget upgrade
   ```

   Lista las aplicaciones instaladas que tienen una versión nueva: la columna **Versión** es la instalada y **Disponible**, la nueva. `winget upgrade --all` las actualizaría todas. Apunta cuántas salen; no hace falta actualizarlas.
5. **Desinstálalo desde Configuración.** En **Aplicaciones instaladas**, botón **···** de 7-Zip → **Desinstalar** → **Desinstalar**, y **Sí** en el Control de cuentas de usuario. En el Terminal, `winget list 7zip` responde ahora **No se encontró ningún paquete instalado que coincida con los criterios de entrada**.
6. **Vuelve a instalarlo** con la orden del punto 2 (la **flecha arriba** del Terminal la recupera): es el cambio que el paso 9 deshará con el punto de restauración.
7. Rellena el apartado **8. Aplicaciones** del documento: cada cosa que hiciste con 7-Zip, con qué orden o menú y el resultado, y cuántas aplicaciones tenían actualizaciones.

**Comprueba que…**

- `winget list 7zip` muestra 7-Zip instalado;
- has visto 7-Zip en **Aplicaciones instaladas** y lo has desinstalado desde allí;
- el apartado 8 del documento tiene la instalación, la desinstalación y la segunda instalación, con su orden o menú;
- sabes decir qué orden de `apt` hace lo mismo que cada orden de `winget` que has usado.

**Si falla…**

- *`winget` no se reconoce como orden*: en una instalación nueva, el **Instalador de aplicación** se registra unos minutos después del primer inicio de sesión. Abre la **Microsoft Store**, entra en **Biblioteca → Obtener actualizaciones**, espera a que termine y abre un Terminal nuevo.
- *`winget install` falla al descargar*: la máquina no tiene Internet. Comprueba que el adaptador de red de VirtualBox está en NAT y que en Windows hay conexión.

---

## Paso 9 · Volver al punto de restauración

**Qué se consigue.** Windows devuelto al punto `antes-de-aplicaciones`: 7-Zip ya no está, y un archivo personal creado después sigue en su sitio.

**Lo que hay que saber.**

- **Restaurar sistema** deshace los cambios del sistema hechos desde el punto: los programas instalados después se quitan. Los archivos personales no se tocan.
- Antes de restaurar, **Buscar programas afectados** dice qué programas se quitarán.
- La restauración reinicia el equipo y no se puede interrumpir.
- Teoría: [Instalar Windows, «Puntos de restauración»](../apuntes-instalar-windows.md#puntos-de-restauración).

**Qué hay que hacer.**

1. En el **Escritorio**, crea un archivo de texto (botón secundario → **Nuevo → Documento de texto**) llamado `despues-del-punto.txt`. Es un archivo personal creado después del punto.
2. Pulsa `Windows + R`, escribe `rstrui` e **Intro**: es **Restaurar sistema**. Pulsa **Siguiente**, selecciona `antes-de-aplicaciones` y pulsa **Buscar programas afectados**: en **Programas y controladores que se eliminarán** sale **7-Zip**. Cierra esa ventana.
3. Pulsa **Siguiente** → **Finalizar** y, en el aviso de que no se puede interrumpir, **Sí**. Windows se reinicia y restaura; tarda unos minutos.
4. Al entrar otra vez, sale **Restaurar sistema se completó correctamente**. Comprueba:
   - en el Terminal, `winget list 7zip`: **No se encontró ningún paquete instalado…**;
   - en el Escritorio, `despues-del-punto.txt` sigue ahí.
5. Rellena el apartado **9. Puntos de restauración** del documento: que volviste al punto, y qué cambió al volver (7-Zip) y qué no (el archivo personal). Bórralo después: era solo para la prueba.

**Comprueba que…**

- después de restaurar, 7-Zip ya no está instalado y `despues-del-punto.txt` sigue en el Escritorio;
- el apartado 9 del documento dice qué cambió al volver y qué no;
- sabes explicar por qué un punto de restauración no sirve para recuperar un documento borrado.

**Si falla…**

- *Sale «Restaurar sistema no se completó correctamente»*: Windows vuelve al estado de antes de intentarlo. Reinicia, repite desde el punto 2 y apunta el mensaje en Incidencias.

---

## Paso 10 · Cerrar el documento y la instantánea

**Qué se consigue.** El documento de la instalación completo y la máquina guardada en un estado limpio.

**Lo que hay que saber.**

- El documento recoge el equipo y su configuración, lo que se eligió en cada paso, las incidencias, las comprobaciones, las particiones y lo que se cambió después: actualizaciones, aplicaciones y puntos de restauración.
- Una **instantánea** con la máquina apagada guarda un estado limpio al que volver.
- Teoría: [Instalar Windows, apartado 6 · Documentar la instalación](../apuntes-instalar-windows.md#6-documentar-la-instalación) y [apuntes de la UD2, «Instantáneas y estado actual»](../apuntes.md#instantáneas-y-estado-actual).

**Qué hay que hacer.**

1. Repasa `instalacion-windows.md` de arriba abajo: que cada apartado esté completo y que el apartado **4. Incidencias** recoja lo que pasó de verdad (si no hubo ninguna, escríbelo).
2. Apaga Windows desde **Inicio → Apagar**.
3. Con la máquina apagada, toma una **instantánea** llamada `windows-instalado` (**Snapshots → Take**, *Instantáneas → Tomar*): es el punto al que volver en las prácticas de Windows de la 2ª evaluación.

**Comprueba que…**

- los nueve apartados del documento están completos;
- la máquina `windows11` tiene la instantánea `windows-instalado`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| *Virtualization: Disabled* (*Virtualización: Deshabilitado*) | Actívala en el firmware (Intel VT-x o AMD-V) antes de seguir (paso 0) |
| VirtualBox marca la memoria o los procesadores en rojo | Baja la memoria a la zona verde (mínimo 4096 MB) o cierra programas (paso 1) |
| No aparece la opción TPM | VirtualBox es anterior a la versión 7: actualízalo (paso 1) |
| Sale «Este equipo no puede ejecutar Windows 11» | Falta TPM 2.0 o arranque seguro: revisa **System → Motherboard** (*Sistema → Placa base*) (paso 2) |
| Sale `Shell>` o «No bootable medium found» | No se pulsó una tecla a tiempo o la ISO no está puesta. **Machine → Reset** (*Máquina → Reiniciar*) y pulsa una tecla en cuanto salga el mensaje (paso 2) |
| Pide una cuenta de Microsoft y no deja crear un usuario local | No es la ISO de evaluación de Enterprise: repite desde el paso 1 con ella (paso 3) |
| Al insertar el CD de las Guest Additions no aparece nada | Abre el Explorador de archivos y entra en la unidad de CD (`D:`) a mano (paso 4) |
| Una actualización se queda pendiente o falla | Reinicia y vuelve a **Buscar actualizaciones**; apunta el código del error en Incidencias (paso 6) |
| El botón **Crear…** de Protección del sistema está en gris | Activa la protección en `C:` con **Configurar…** (paso 7) |
| `winget` no se reconoce como orden | **Microsoft Store → Biblioteca → Obtener actualizaciones**, y abre un Terminal nuevo (paso 8) |
| «Restaurar sistema no se completó correctamente» | Reinicia, repite la restauración y apunta el mensaje en Incidencias (paso 9) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| Está comprobado que el equipo tiene la virtualización habilitada y memoria y disco suficientes |  |
| La máquina `windows11` tiene 4096 MB, 2 procesadores, EFI, TPM 2.0, arranque seguro y un disco VDI dinámico de 80 GB |  |
| Windows 11 está instalado y arranca sin la ISO hasta el escritorio, con el usuario local `dam` |  |
| Las Guest Additions están instaladas y el Administrador de dispositivos no tiene avisos amarillos |  |
| `tpm.msc` muestra el TPM listo, versión 2.0 |  |
| Windows Update dice **Estás al día** y se sabe leer el historial de actualizaciones |  |
| La protección del sistema está activada en `C:` y se ha creado el punto `antes-de-aplicaciones` |  |
| Se ha instalado 7-Zip con `winget`, se ha desinstalado desde Configuración y se sabe ver qué aplicaciones tienen actualizaciones |  |
| Se ha vuelto al punto de restauración: 7-Zip desapareció y el archivo personal se quedó |  |
| Se sabe qué particiones creó Windows, para qué sirve cada una y por qué el disco es GPT |  |
| `instalacion-windows.md` tiene la máquina, las pantallas con lo elegido y su porqué, las incidencias, las comprobaciones, las particiones, las actualizaciones, las aplicaciones y los puntos de restauración |  |
| La máquina tiene la instantánea `windows-instalado` |  |

---

## Hazlo tú

Una tarea corta, sin pasos, para comprobar que se ha entendido la práctica. Lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### Las particiones de tu ordenador

En tu propio ordenador (el anfitrión, no la máquina virtual), averigua con `diskpart` si su disco es GPT y qué particiones tiene, y añade al apartado **6. Las particiones de Windows** del documento una tabla igual con las de tu ordenador. En este caso **solo se mira**: es tu disco real.

**Pista.** Las mismas órdenes de `diskpart` del paso 5, en un **Terminal (Admin)** (*Terminal (Administrador)*) de tu ordenador. Ninguna de ellas cambia nada; las que cambian el disco (`clean`, `create`, `delete`, `format`…) no se escriben.

**Comprueba que…** la tabla nueva tiene todas las particiones de `list partition` de tu disco, con su tamaño y para qué sirve cada una, y sabes decir en qué se parecen a las de la máquina y por qué los tamaños no son iguales.

<details>
<summary>Solución</summary>

```text
diskpart
list disk
select disk 0
list partition
exit
```

En `list disk`, el disco 0 tiene un `*` en la columna **Gpt**: es GPT, como el de la máquina, porque Windows 11 arranca con UEFI. `list partition` muestra las mismas cuatro particiones que en la máquina: la de sistema **EFI**, la **reservada** (MSR), la principal, que es `C:`, y la de **recuperación**. Por ejemplo, en un portátil con un SSD (*Solid State Drive*, unidad de estado sólido) de 512 GB: la EFI de 260 MB, `C:` de unos 475 GB y la de recuperación de 905 MB ([apuntes, «MBR y GPT»](../apuntes-instalar-windows.md#mbr-y-gpt)). Los tamaños de la EFI y de la recuperación dependen de quién instaló Windows, el fabricante o el instalador de Microsoft; las particiones son las mismas. Si el fabricante añadió la suya de herramientas, sale una más.

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** Un ordenador tiene 8 GB de RAM, un procesador de 64 bits y UEFI con arranque seguro, pero `tpm.msc` dice que no encuentra un TPM compatible. ¿Se puede instalar Windows 11? ¿Qué se mira antes de dar el equipo por descartado?

<details>
<summary>Solución</summary>

No, tal como está: Windows 11 pide **TPM 2.0**. Antes de descartarlo, se mira en el firmware si el chip está desactivado: muchas placas lo traen y hay que activarlo ([Instalar Windows, apartado 2](../apuntes-instalar-windows.md#2-los-requisitos-de-windows-11-y-cómo-se-comprueban)).

</details>

**2.** En un disco GPT recién instalado con Windows 11, di para qué sirve cada partición: EFI, MSR, `C:` y recuperación.

<details>
<summary>Solución</summary>

**EFI:** guarda el gestor de arranque, lo que lee el firmware. **MSR:** reservada para Windows, sin archivos. **`C:`:** Windows, los programas y los datos, en NTFS. **Recuperación:** WinRE (*Windows Recovery Environment*, el entorno de recuperación de Windows; [Instalar Windows, apartado 5](../apuntes-instalar-windows.md#5-después-de-instalar)).

</details>

**3.** ¿Por qué el documento de una instalación se escribe mientras se instala y no al terminar?

<details>
<summary>Solución</summary>

Porque los detalles (un mensaje de error, un valor elegido, cómo se resolvió una incidencia) se olvidan enseguida, y son justo lo que hace falta para repetir la instalación o mantener el equipo ([Instalar Windows, apartado 6](../apuntes-instalar-windows.md#6-documentar-la-instalación)).

</details>

**4.** Después de instalar un driver nuevo, Windows se cuelga cada poco. Se creó un punto de restauración el día antes. ¿Qué se hace, y qué pasa con las fotos que se guardaron ayer por la tarde?

<details>
<summary>Solución</summary>

Se vuelve al punto con **Restaurar sistema** (`rstrui`; si Windows no llega a arrancar, desde WinRE: **Solucionar problemas → Opciones avanzadas → Restaurar sistema**). Se quita el driver instalado después del punto. Las fotos se quedan: Restaurar sistema no toca los archivos personales ([Instalar Windows, «Puntos de restauración»](../apuntes-instalar-windows.md#puntos-de-restauración)).

</details>

**5.** Escribe las órdenes de `winget` para buscar VLC, instalarlo con su `Id` (`VideoLAN.VLC`), ver si tiene una versión nueva y desinstalarlo. ¿Qué orden de `apt` hace lo mismo que cada una?

<details>
<summary>Solución</summary>

```powershell
winget search vlc
winget install --id VideoLAN.VLC -e
winget upgrade
winget uninstall --id VideoLAN.VLC -e
```

En Ubuntu: `apt search vlc`, `sudo apt install vlc`, `apt list --upgradable` y `sudo apt remove vlc` ([Instalar Windows, «Instalar, actualizar y desinstalar aplicaciones»](../apuntes-instalar-windows.md#instalar-actualizar-y-desinstalar-aplicaciones)).

</details>
