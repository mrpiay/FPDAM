# SI · Cuestionario C1 · soluciones

Las salidas son las de las actividades y de la guía de valora. Las órdenes de Ubuntu se han comprobado en WSL, con la plantilla de valora y con la carpeta de A31 rehecha; las de PowerShell, en un portátil con Windows 11, y donde la salida depende del equipo se dice. Lo que pasa al montar un equipo y en su firmware es lo que dice A16.

## Cuestiones sobre las actividades y el proyecto

### Las actividades

**1.** De [A21, paso 2](../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-2--jdk-las-herramientas-para-programar-en-java), la instalación del JDK en el terminal de Ubuntu, y de la [Más práctica](../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#más-práctica) de la actividad:

```bash
sudo apt update
sudo apt install openjdk-21-jdk zip unzip
```

En el terminal de Ubuntu (WSL), ejecuta:

```bash
javac -version
java -version
which javac
readlink -f "$(which javac)"
```

- a) ¿Qué es cada una de las dos herramientas que muestran su versión, y qué diferencia hay entre el JDK y el JRE? Si `java -version` funcionara y `javac -version` dijera `command not found`, ¿qué estaría instalado y qué faltaría?
- b) ¿Qué dicen `which javac` y `readlink -f "$(which javac)"`? ¿Qué relación tiene esa carpeta con `sudo apt install openjdk-21-jdk`?
- c) Según «Dónde guardar tus proyectos» del [paso 1](../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-1--wsl-linux-dentro-de-windows), ¿por qué los proyectos van en `~/dam/prog` y no en `/mnt/c`? ¿Qué se comprueba al ver **WSL: Ubuntu-24.04** abajo a la izquierda de VS Code?

**Respuesta.**

- a) `javac` es el **compilador**: traduce el `.java` a un `.class`. `java` **ejecuta** lo compilado. Las dos muestran la versión 21 (`javac 21.0.x` y `openjdk version "21.0.x"`), la del paquete `openjdk-21-jdk`. El **JDK** (*Java Development Kit*) trae las dos herramientas; el **JRE** (*Java Runtime Environment*) es solo la parte que ejecuta programas ya compilados, sin el compilador. El JDK incluye el JRE: si `java -version` funciona y `javac -version` no, solo está instalado el JRE, y falta el JDK (`sudo apt install openjdk-21-jdk`).
- b) `which javac` dice qué archivo se ejecuta al escribir `javac`: `/usr/bin/javac`. Ese archivo es un enlace, y `readlink -f` dice a dónde lleva: `/usr/lib/jvm/java-21-openjdk-amd64/bin/javac`. Es la carpeta en la que `apt` instaló el paquete `openjdk-21-jdk`, con sus dependencias. Por eso `apt install` necesitó `sudo`: escribe en carpetas del sistema, fuera de la carpeta personal.
- c) Porque las herramientas de Linux trabajan mucho más rápido con los archivos de la carpeta personal de Linux, `~`, que con los de `/mnt/c`, que es el disco C: de Windows visto desde Ubuntu. Desde Windows se siguen viendo en **Linux > Ubuntu**, en el Explorador, o con `explorer.exe .`. **WSL: Ubuntu-24.04** abajo a la izquierda dice que VS Code está **conectado a Ubuntu** con la extensión WSL: edita los archivos de Ubuntu y su terminal integrado es un bash de Ubuntu. Si no sale, VS Code trata los archivos como si fueran de Windows.

([A21, pasos 1 y 2](../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-2--jdk-las-herramientas-para-programar-en-java), [paso 3](../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-3--vs-code-el-editor-conectado-a-linux), [Más práctica](../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#más-práctica) y [apuntes de la terminal, apartados 2 y 3](../UD3-linux-introduccion/apuntes.md#3-el-sistema-de-archivos).)

**2.** De [A31, paso 1](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-1--dónde-estás-y-qué-hay) y [paso 3](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-3--escribir-en-archivos---y-cat). En el terminal de Ubuntu (WSL), ejecuta:

```bash
cd /etc
ls -l hostname
cd ..
pwd
```

Y en el paso 3, en `~/dam/si/terminal`:

```bash
echo "Vigo" > ciudades.txt
echo "Ourense" >> ciudades.txt
echo "Lugo" >> ciudades.txt
```

```text
-rw-r--r-- 1 ana ana   18 Nov 27 22:11 ciudades.txt
```

- a) Lee la línea de `ls -l hostname` de tu equipo: ¿qué indican el primer carácter, `root root` y el número que va antes de la fecha? ¿Qué dice `pwd`, y por qué?
- b) ¿Por qué `cd /etc` funciona desde cualquier carpeta y `cd ..` no lleva siempre al mismo sitio? ¿Es absoluta o relativa la ruta `~/dam/si/terminal/proyecto/docs` del [paso 2](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-2--la-carpeta-de-prácticas-rutas-absolutas-y-relativas)?
- c) ¿Por qué `ciudades.txt` ocupa 18 bytes? ¿Qué tendría el archivo, y cuánto ocuparía, si la tercera orden llevara `>` en lugar de `>>`?

**Respuesta.**

- a) La línea es como `-rw-r--r-- 1 root root 6 Nov 27 22:11 hostname`, con la fecha de cada equipo. El primer carácter, `-`, dice que es un **archivo** (`d` sería una carpeta y `l`, un enlace). `root root` son el usuario y el grupo dueños del archivo: `root`, el administrador. El número antes de la fecha es el **tamaño en bytes**: `6`. `pwd` dice `/`: `cd ..` sube una carpeta, y la de encima de `/etc` es la raíz.
- b) `/etc` es una **ruta absoluta**: empieza por `/`, la raíz, y lleva al mismo sitio desde cualquier carpeta. `..` es una **ruta relativa**: es la carpeta de encima de la que se está, así que depende de dónde esté el terminal. `~/dam/si/terminal/proyecto/docs` es **absoluta**, aunque no empiece por `/`: el terminal cambia `~` por `/home/ana` antes de ejecutarla, y funciona desde cualquier carpeta.
- c) Porque cada carácter es un byte: «Vigo», «Ourense» y «Lugo» son 4 + 7 + 4 = 15 letras, y cada `echo` añade un salto de línea al final, 3 más: 18. `>` crea el archivo o **sustituye** lo que tenía, y `>>` **añade** al final. Si la tercera llevara `>`, borraría «Vigo» y «Ourense»: el archivo tendría solo `Lugo`, 5 bytes.

([A31, pasos 1, 2 y 3](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-1--dónde-estás-y-qué-hay) y [apuntes de la terminal, apartados 3](../UD3-linux-introduccion/apuntes.md#3-el-sistema-de-archivos) y [5](../UD3-linux-introduccion/apuntes.md#5-redirección-y-tuberías).)

**3.** De [A31, paso 5](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-5--ver-y-buscar-dentro-de-los-archivos), [paso 6](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-6--copiar-mover-renombrar-y-borrar) y [paso 7](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-7--comprimir-una-carpeta-con-tar), con `ciudades.txt` ya editado con `nano` (12 líneas). En el terminal de Ubuntu (WSL), en `~/dam/si/terminal`, ejecuta:

```bash
grep -c Vigo ciudades.txt
grep -i vigo ciudades.txt | wc -l
uniq ciudades.txt | wc -l
sort ciudades.txt | uniq | wc -l
```

Y del paso 6 y del paso 7:

```text
$ cp proyecto proyecto-copia
cp: -r not specified; omitting directory 'proyecto'
$ rmdir proyecto-viejo
rmdir: failed to remove 'proyecto-viejo': Directory not empty
```

```bash
tar -czf proyecto.tar.gz proyecto
tar -tzf proyecto.tar.gz
```

- a) ¿Qué sale en cada una de las cuatro órdenes, y por qué la primera da 3 y la segunda 4? ¿Por qué `uniq` sin `sort` no quita ninguna línea?
- b) ¿Qué dice cada uno de los dos errores, y qué orden de la actividad hace lo que se quería? ¿Por qué, antes de un `rm -r`, se mira con `ls` lo que hay dentro?
- c) ¿Qué indican la `c`, la `z` y la `f` de `tar -czf`, y por qué el nombre del archivo va justo después de la `f`? ¿Para qué sirve `tar -tzf`, si no extrae nada?

**Respuesta.**

- a) Salen `3`, `4`, `12` y `8`. `grep -c Vigo` cuenta las líneas que contienen «Vigo» **distinguiendo mayúsculas**: las tres `Vigo`. Con `-i` no las distingue y también entra `vigo`: cuatro líneas, que `wc -l` cuenta al recibirlas por la tubería. `uniq` solo quita las líneas repetidas **seguidas**, y en `ciudades.txt` no hay dos iguales seguidas: siguen siendo 12. `sort` deja juntas las repetidas, y entonces `uniq` deja las 8 distintas (`Vigo` y `vigo` cuentan como dos).
- b) El primero dice que `cp` no copia una carpeta sin `-r` (recursivo), y por eso la omite: lo que se quería es `cp -r proyecto proyecto-copia`. El segundo dice que `rmdir` no borra `proyecto-viejo` porque **no está vacía**: `rmdir` solo borra carpetas vacías, y la que se usa es `rm -r proyecto-viejo`. Antes del `rm -r` se mira con `ls` porque `rm -r` borra la carpeta con todo lo que tiene dentro, **sin preguntar y sin papelera**.
- c) `-c` **crea** un archivo `tar`, que junta la carpeta entera en uno solo; `-z` lo **comprime** con gzip (por eso `.tar.gz`); `-f` dice el **nombre del archivo**, que tiene que ir justo después de la `f` porque es el valor de esa opción. `tar -tzf` **lista** lo que hay dentro sin extraerlo: sirve para comprobar que la copia tiene lo que se quería (`proyecto/`, `proyecto/src/Main.java`…) antes de necesitarla.

([A31, pasos 5, 6 y 7](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-5--ver-y-buscar-dentro-de-los-archivos) y [Gestión de archivos, apartados 1](../UD3-linux-introduccion/apuntes-gestion-de-archivos.md#1-copiar-mover-y-borrar-carpetas), [3](../UD3-linux-introduccion/apuntes-gestion-de-archivos.md#3-consultar-y-buscar-dentro-de-los-archivos) y [4](../UD3-linux-introduccion/apuntes-gestion-de-archivos.md#4-comprimir-y-hacer-copias-de-seguridad).)

**4.** De [A11, paso 2](actividades/A11-historia-y-tipos-de-sistemas-informaticos.md#paso-2--un-programa-dentro-de-la-cpu), el programa que suma dos números, y la primera fila de su tabla:

| Dirección | Contenido |
|---|---|
| 0 | CARGAR A, [10] |
| 1 | SUMAR A, [11] |
| 2 | GUARDAR A, [12] |
| 3 | PARAR |
| 10 | 7 |
| 11 | 5 |
| 12 | |

| Instrucción | PC al buscarla | RI | Qué hace en la ejecución | A después | PC después |
|---|---|---|---|---|---|
| 1 | `0` | `CARGAR A, [10]` | La unidad de control pide la dirección 10 por el bus de direcciones y el 7 llega por el bus de datos | `7` | `1` |

Y del [paso 3](actividades/A11-historia-y-tipos-de-sistemas-informaticos.md#paso-3--clasificar-los-sistemas-informáticos). En el terminal de Windows (PowerShell), ejecuta:

```powershell
Get-CimInstance Win32_ComputerSystem | Format-List Manufacturer, Model, PCSystemType
```

- a) Escribe la fila de `SUMAR A, [11]` y la de `GUARDAR A, [12]`. ¿Qué elemento de la CPU hace la suma, y qué viaja por cada bus en `GUARDAR`?
- b) ¿Por qué el PC vale 1 al ejecutar `CARGAR`, que está en la dirección 0, y 4 al terminar, si no hay nada en la dirección 4? ¿Qué demuestra el programa sobre el modelo de Von Neumann?
- c) ¿Qué dice `PCSystemType` en tu equipo, y qué tipo de sistema informático es según la actividad?

**Respuesta.**

- a)

  | Instrucción | PC al buscarla | RI | Qué hace en la ejecución | A después | PC después |
  |---|---|---|---|---|---|
  | 2 | `1` | `SUMAR A, [11]` | La unidad de control pide la dirección 11, el 5 llega por el bus de datos y la **ALU** suma 7 + 5 | `12` | `2` |
  | 3 | `2` | `GUARDAR A, [12]` | La unidad de control pone la dirección 12 en el bus de direcciones y el 12 de `A` va por el bus de datos a la memoria | `12` | `3` |

  La suma la hace la **ALU** (unidad aritmético-lógica). En `GUARDAR`, por el **bus de direcciones** va el 12, la posición en la que se escribe, y por el **bus de datos**, el valor de `A`, otro 12. Al llegar a `PARAR` (PC al buscarla `3`, PC después `4`), en la dirección 12 queda un `12`.
- b) Porque el PC se incrementa en la **búsqueda**, antes de la ejecución: al copiar la instrucción en el RI, el PC pasa a la siguiente. Al ejecutar `CARGAR` ya apunta a la 1, y al buscar `PARAR` pasa a 4, aunque la CPU se detenga y no busque nada en la 4. El programa (direcciones 0 a 3) y los datos (10 a 12) están **juntos en la misma memoria** y van por los mismos buses: es lo que define el modelo de Von Neumann.
- c) Depende de cada equipo: `1` es un sobremesa, `2` un portátil, `3` una estación de trabajo y `4` un servidor, y con `0` el fabricante no lo ha rellenado. En este equipo, un portátil HP, sale `PCSystemType : 2`. Por tamaño y uso es un **ordenador personal**, de propósito general.

([A11, pasos 2 y 3](actividades/A11-historia-y-tipos-de-sistemas-informaticos.md#paso-2--un-programa-dentro-de-la-cpu) y [UD1, apartados 12](apuntes.md#12-cómo-ejecuta-un-programa-la-cpu) y [2](apuntes.md#2-el-procesador).)

**5.** De [A12, paso 1](actividades/A12-hardware-y-software-del-equipo.md#paso-1--las-partes-del-sistema-informático), [paso 2](actividades/A12-hardware-y-software-del-equipo.md#paso-2--el-procesador) y [paso 6](actividades/A12-hardware-y-software-del-equipo.md#paso-6--el-software). La tabla del paso 1:

| Pieza del modelo | En el Administrador de tareas |
|---|---|
| CPU | **CPU** |
| Memoria | **Memory** |
| Entrada/salida | **Disk 0**, **Wi-Fi** o **Ethernet** y **GPU 0** |

En **Performance → CPU**, un procesador Intel muestra **Cores** `8` y **Logical processors** `16`. Y en el paso 6, en el terminal de Ubuntu:

```bash
grep PRETTY_NAME /etc/os-release
javac -version
```

- a) ¿Por qué **Disk 0** está en la fila de entrada/salida y no en la de la memoria, si guarda datos?
- b) ¿Qué quiere decir que haya el doble de **Logical processors** que de **Cores**? ¿Es CISC o RISC ese procesador, y por qué?
- c) ¿De qué tipo es el software que muestra cada una de las dos órdenes? ¿Y VS Code, que es una aplicación de Windows?

**Respuesta.**

- a) Porque la «memoria» del modelo de Von Neumann es la que usa la CPU directamente, la **RAM**, donde están el programa que se ejecuta y sus datos. El disco es **almacenamiento**: guarda los datos aunque se apague, pero la CPU no trabaja con él directamente. Los datos entran en la RAM desde el disco y salen de ella al disco, así que, para la CPU, el disco es un dispositivo de **entrada/salida**, como la tarjeta de red.
- b) Que cada núcleo lleva **dos hilos**: el sistema operativo ve dos procesadores lógicos por cada núcleo físico, y puede repartir el trabajo entre los 16. Un procesador Intel es **x86**, de juego de instrucciones **CISC**, como los de AMD; los ARM (Qualcomm, Apple) son RISC.
- c) La primera muestra la versión de Ubuntu, un sistema operativo: **software de sistema**. La segunda, la del compilador `javac`, del JDK: **software de programación**. VS Code también es **de programación**: sirve para crear programas, aunque sea una aplicación de Windows que trabaja, con la extensión WSL, sobre los archivos de Ubuntu. El tipo lo decide para qué sirve, no dónde está instalado.

([A12, pasos 1, 2 y 6](actividades/A12-hardware-y-software-del-equipo.md#paso-1--las-partes-del-sistema-informático) y [UD1, apartados 1](apuntes.md#1-el-sistema-informático), [2](apuntes.md#2-el-procesador) y [7](apuntes.md#7-el-software).)

**6.** De [A13, paso 3](actividades/A13-sistemas-de-numeracion.md#paso-3--de-decimal-a-binario-octal-y-hexadecimal), [paso 4](actividades/A13-sistemas-de-numeracion.md#paso-4--entre-binario-octal-y-hexadecimal) y [paso 6](actividades/A13-sistemas-de-numeracion.md#paso-6--la-resta-en-complemento-a-2). En la calculadora de Windows, en modo **Programmer**:

- con **DEC** y `45`, la línea **BIN** dice `10 1101`;
- con **BIN** y `11010111`, salen `HEX D7` y `OCT 327`;
- con el tamaño de palabra en **BYTE**, `27` **−** `45` **=** da `-18`, con **BIN** `1110 1110`.

- a) ¿Por qué la calculadora escribe `10 1101` y no `101101`? Pasa `101101` a hexadecimal agrupando bits, y di qué grupo hay que completar con ceros.
- b) Haz los grupos de `11010111` para el hexadecimal y para el octal. ¿Por qué el grupo de la izquierda del octal es `011`?
- c) ¿Por qué `1110 1110` es un número negativo con 8 bits? Calcula su valor con el complemento a 2. ¿Por qué, al terminar, el paso pide volver de **BYTE** a **QWORD**?

**Respuesta.**

- a) Porque la calculadora agrupa los bits de 4 en 4 empezando por la derecha, para leerlos mejor, y no muestra los ceros de la izquierda. A hexadecimal: `10 1101` → `0010 1101`; el grupo de la izquierda, `10`, se completa con dos ceros. `0010` = 2 y `1101` = 13 = D: **`2D`**. Comprobación: 2 × 16 + 13 = 45.
- b) Hexadecimal, grupos de 4 desde la derecha: `1101 0111` → D y 7: **`D7`**. Octal, grupos de 3 desde la derecha: `11 010 111`; al último grupo de la izquierda le falta un bit y se completa con un cero, `011`: 3, 2 y 7, **`327`**. Se completa por la izquierda porque un cero a la izquierda no cambia el valor.
- c) Con un número fijo de bits, el de la izquierda dice el signo: si es 1, el número es **negativo**. Su valor es el complemento a 2 del resultado: invertido, `00010001`; más 1, `00010010` = 16 + 2 = **18**. Así que es −18 (27 − 45 = −18). Se vuelve a **QWORD** porque con **BYTE** la calculadora solo guarda 8 bits y corta los números mayores de 127.

([A13, pasos 3, 4 y 6](actividades/A13-sistemas-de-numeracion.md#paso-3--de-decimal-a-binario-octal-y-hexadecimal) y [Sistemas de numeración, apartados 2](apuntes-sistemas-de-numeracion.md#2-cambios-de-base) y [3](apuntes-sistemas-de-numeracion.md#3-operaciones-aritméticas-suma-y-resta).)

**7.** De [A14, paso 1](actividades/A14-mi-equipo-por-dentro.md#paso-1--el-procesador-y-la-memoria) y [paso 3](actividades/A14-mi-equipo-por-dentro.md#paso-3--la-gráfica-la-red-y-los-dispositivos). En un portátil, **Performance → Memory** dice **Speed** `3200 MT/s`, **Slots used** `1 of 2` y **Form factor** `SODIMM`, y en PowerShell:

```powershell
Get-CimInstance Win32_PhysicalMemory | Format-Table Manufacturer, PartNumber, Speed, Capacity
```

```text
Manufacturer PartNumber       Speed   Capacity
------------ ----------       -----   --------
Samsung      M471A1K43DB1-CWE  3200 8589934592
```

Y en `ipconfig /all`, el adaptador Wi-Fi tiene `Physical Address. . . . . . . . . : 3C-91-80-1A-2B-4F`.

- a) ¿Cuántos módulos hay y de cuánta capacidad? ¿Por qué 8589934592 bytes son 8 GB de RAM? ¿A cuántos MHz va el reloj de la memoria, y por qué?
- b) Según el [paso 5](actividades/A14-mi-equipo-por-dentro.md#paso-5--qué-se-puede-ampliar-y-cómo-se-haría-con-seguridad), ¿se le puede ampliar la memoria? ¿Qué módulo admitiría? ¿Qué cambiaría si **Form factor** dijera `Row of chips`?
- c) ¿Qué es la `Physical Address` y cuántos bits tiene? ¿Por qué el paso 3 pide apuntar solo las tarjetas Wi-Fi y Ethernet, y no `vEthernet (WSL)`?
- d) Ejecuta la orden de PowerShell en tu equipo: ¿cuántas líneas salen y qué capacidad tiene cada módulo?

**Respuesta.**

- a) Hay **un módulo**, una línea por módulo, de 8589934592 bytes. La RAM se fabrica en potencias de 2: 8 × 1024³ = 8 × 1 073 741 824 = 8 589 934 592 bytes, es decir, 8 GiB, que Windows y el fabricante llaman «8 GB». El reloj va a **1600 MHz**: la DDR hace dos transferencias por ciclo, así que los MT/s son el doble de los MHz (3200 / 2).
- b) **Sí**: `1 of 2` quiere decir que hay una ranura libre. Admitiría un módulo **DDR4** (la referencia es de un módulo DDR4) **SO-DIMM**, porque `SODIMM` es el formato de los portátiles, de **3200 MT/s**, y mejor de la misma capacidad, 8 GB, para que los dos trabajen en doble canal. Con `Row of chips`, la memoria iría **soldada** a la placa: no habría módulos ni ranuras, y no se podría ampliar.
- c) Es la **MAC**, la dirección física fija de la tarjeta de red. Tiene 12 cifras hexadecimales y cada una son 4 bits: **48 bits**. `vEthernet (WSL)`, *Hyper-V* y otros adaptadores parecidos son **tarjetas de red virtuales**, creadas por programas: no son piezas del equipo, y la ficha recoge el hardware.
- d) Depende de cada equipo: sale una línea por cada módulo, con su capacidad en bytes. En este equipo salen dos líneas, cada una de 8589934592 bytes (8 GB), a `5500`.

([A14, pasos 1, 3 y 5](actividades/A14-mi-equipo-por-dentro.md#paso-1--el-procesador-y-la-memoria), [El equipo por dentro, apartados 3](apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle) y [5](apuntes-el-equipo-por-dentro.md#5-tarjetas-de-expansión), y [Sistemas de numeración, apartado 5](apuntes-sistemas-de-numeracion.md#5-unidades-de-información).)

**8.** De [A15, paso 2](actividades/A15-perifericos.md#paso-2--cómo-reconoce-windows-un-periférico), [paso 3](actividades/A15-perifericos.md#paso-3--configurar-el-ratón-y-el-teclado) y [paso 4](actividades/A15-perifericos.md#paso-4--instalar-una-impresora). El ratón USB tiene, en **Hardware Ids**, `HID\VID_046D&PID_C077`. Después de añadir el teclado de Estados Unidos, en un Windows en español:

```powershell
Get-WinUserLanguageList | Format-List LanguageTag, InputMethodTips
```

```text
LanguageTag     : es-ES
InputMethodTips : {0C0A:0000040A, 0C0A:00000409}
```

Y `Get-Printer | Format-Table Name, DriverName, PortName`, con la impresora del paso 4 instalada:

```text
Name                   DriverName             PortName
----                   ----------             --------
PDF de prácticas       Microsoft Print To PDF PORTPROMPT:
Microsoft Print to PDF Microsoft Print To PDF PORTPROMPT:
```

- a) ¿Qué son `046D` y `C077`, y para qué los usa Windows al conectar el ratón? ¿Cómo se llama eso?
- b) ¿Qué teclado es cada código de `InputMethodTips`? Con cada uno, ¿qué carácter da la tecla de la derecha de la L? ¿Por qué cambiar de teclado es configurar y no instalar?
- c) ¿Qué tienen en común las dos impresoras y en qué se diferencian? ¿Qué hace el puerto `PORTPROMPT:`? Ejecuta `Get-Printer | Format-Table Name, DriverName, PortName` en tu equipo: ¿sigue apareciendo `PDF de prácticas`?

**Respuesta.**

- a) `046D` es el número del **fabricante** (*Vendor ID*, VID) y `C077`, el del **producto** (*Product ID*, PID), en hexadecimal. Al conectarlo, el ratón se presenta con esos dos números y Windows busca el driver que les corresponde y lo pone solo: es el **Plug and Play**.
- b) El número tras los dos puntos es la distribución: `0000040A` es el teclado **español** y `00000409`, el de **Estados Unidos** (`0C0A`, delante, es el idioma, español de España). La tecla de la derecha de la L da `ñ` con el español y `;` con el de Estados Unidos: la tecla es la misma, y la distribución dice qué carácter da. Es **configurar** porque cambia cómo funciona el teclado para el usuario, sin tocar su driver; se guarda para cada usuario.
- c) Las dos usan el **mismo driver**, `Microsoft Print To PDF`, que crea un PDF en lugar de imprimir en papel, y el **mismo puerto**, `PORTPROMPT:`, que pregunta dónde guardar el archivo. Se diferencian en el **nombre**: son dos impresoras distintas, la que trae Windows y la instalada a mano en el paso 4. Al final del paso se quita `PDF de prácticas`, así que `Get-Printer` ya no la muestra. En este equipo salen `Microsoft Print to PDF`, con su driver y `PORTPROMPT:`, y `OneNote (Desktop)`.

([A15, pasos 2, 3 y 4](actividades/A15-perifericos.md#paso-2--cómo-reconoce-windows-un-periférico) y [UD1, apartados 13](apuntes.md#13-instalar-y-configurar-periféricos) y [6](apuntes.md#6-controladores-drivers).)

**9.** De [A16, paso 4](actividades/A16-montaje-y-puesta-en-marcha.md#paso-4--volver-a-montar-y-primera-prueba) y [paso 5](actividades/A16-montaje-y-puesta-en-marcha.md#paso-5--la-puesta-en-marcha-post-firmware-y-arranque):

> **Montaje mínimo.** Con el procesador y el disipador en su sitio, conecta a la placa solo el **24 pines**, el **4/8 pines** del procesador, el ventilador del disipador (`CPU_FAN`) y el cable del botón de encendido del panel frontal (`PWR_SW`). **Sin RAM**, sin discos y sin tarjetas.

| Qué pasa | Qué mirar |
|---|---|
| Los ventiladores giran, pero no hay imagen ni pitidos | La RAM: sácala y vuelve a ponerla hasta que cierren las pestañas |
| Se enciende y se apaga enseguida | El conector de 4/8 pines del procesador y que el disipador esté bien asentado |

> **Salir sin guardar.** Elige **Exit → Discard Changes and Exit** (*Salir sin guardar*), o pulsa **Esc** y responde que no se guarde. No cambies ninguna opción.

- a) ¿Para qué se enciende primero sin RAM? ¿Qué hace el POST, y cómo avisa de que falta algo?
- b) Explica cada fila de la tabla: ¿por qué sin imagen ni pitidos se mira la RAM, y por qué apagarse enseguida lleva al conector de 4/8 pines y al disipador?
- c) En el firmware, ¿qué dice el orden de arranque en un equipo con Windows? ¿Por qué se sale sin guardar, y qué se comprueba al ver el logo o la pantalla del firmware con la RAM puesta?

**Respuesta.**

- a) Para comprobar con lo mínimo que la placa, el procesador y la fuente funcionan, y que el POST **detecta un fallo** cuando falta una pieza. El POST es la comprobación que hace el firmware al encender: el procesador, la memoria y la gráfica. Si algo falla, avisa con **pitidos**, **códigos** o un **LED** de la placa (`DRAM`…), que se explican en el manual de la placa.
- b) Si los ventiladores giran, la fuente y el botón funcionan; si no hay imagen ni pitidos, lo más habitual es que el POST se pare en la memoria, porque un módulo mal asentado no hace contacto: se saca y se vuelve a poner hasta que las pestañas cierren con un clic. Si se enciende y se apaga enseguida, el procesador no recibe su alimentación (el conector de **4/8 pines**) o se calienta en seguida porque el disipador no está bien apoyado sobre él.
- c) En un equipo con Windows, el primero del orden de arranque es **Windows Boot Manager**. Se sale **sin guardar** porque solo se mira: cambiar una opción por error (el orden de arranque, Secure Boot…) podría impedir que arranque el sistema. El logo o la pantalla del firmware con la RAM puesta demuestran que el **POST ha terminado bien**: todo está conectado y reconocido. Después, el firmware busca en el orden de arranque el gestor de arranque, y este carga el sistema operativo.

([A16, pasos 4 y 5](actividades/A16-montaje-y-puesta-en-marcha.md#paso-4--volver-a-montar-y-primera-prueba) y [UD1, apartado 8](apuntes.md#8-la-puesta-en-marcha).)

### valora

**10.** De la [semana 1](../proyectos/valora/guia.md#semana-1--el-proyecto-y-sus-archivos) y la [semana 2](../proyectos/valora/guia.md#semana-2--ordenar-los-archivos-del-servidor) de valora. En el terminal de Ubuntu (WSL), en `~/dam/si/valora`, ejecuta:

```bash
ls -R
wc -l publicadas/valora1.json
grep -c nota publicadas/valora1.json
grep '"nota": 5' publicadas/valora1.json
tar -tzf copias/publicadas.tar.gz
```

- a) ¿Qué dicen `wc -l` y `grep -c nota`, y por qué no dan lo mismo? ¿Cuál de las dos cuenta las valoraciones?
- b) ¿Qué muestra `grep '"nota": 5'`? ¿Por qué el texto va entre comillas simples? Si se escribiera `grep -c "nota": 5 publicadas/valora1.json`, sale `grep: 5: No such file or directory` y `publicadas/valora1.json:0`: ¿por qué?
- c) ¿Por qué `publicadas` tiene solo los dos JSON, y los documentos van en `docs`? ¿Cómo se comprobó en la semana 2 que la copia `copias/publicadas.tar.gz` sirve?

**Respuesta.**

- a) `wc -l` da `15 publicadas/valora1.json` y `grep -c nota`, `13`. `wc -l` cuenta todas las líneas, también la del `[` del principio y la del `]` del final; `grep -c nota` cuenta solo las que contienen `nota`, y hay una por valoración. Las valoraciones las cuenta `grep -c nota`: **13**.
- b) Las tres líneas con nota 5, las de los `id` 2, 6 y 10, como `  { "id": 2, "nota": 5 },`. El texto lleva comillas dobles y un espacio: entre comillas simples, `grep` lo recibe tal cual, como un solo texto. Sin ellas, el terminal quita las comillas dobles y corta en el espacio: `grep` recibe `nota:` como texto que buscar y `5` como otro archivo en el que buscar. Por eso dice que el archivo `5` no existe, y en `valora1.json` cuenta `0`: en el archivo, entre `nota` y `:` hay unas comillas, y `nota:` no aparece.
- c) Porque en la semana 10 el servidor web se arranca dentro de `publicadas` y entrega lo que hay en ella: si los documentos estuvieran al lado, también los entregaría. La copia se comprobó **recuperándola**: se extrajo con `tar -xzf ../copias/publicadas.tar.gz` en una carpeta aparte, `restaurado`, se miró con `ls -R` que tenía los dos JSON, y se borró después.

Comprobado en Ubuntu (WSL) con la plantilla de valora: `15`, `13`, las tres líneas, y los dos mensajes de `grep` sin las comillas simples.

([valora, semana 1](../proyectos/valora/guia.md#semana-1--el-proyecto-y-sus-archivos), [semana 2](../proyectos/valora/guia.md#semana-2--ordenar-los-archivos-del-servidor) y [Gestión de archivos, apartados 3](../UD3-linux-introduccion/apuntes-gestion-de-archivos.md#3-consultar-y-buscar-dentro-de-los-archivos) y [4](../UD3-linux-introduccion/apuntes-gestion-de-archivos.md#4-comprimir-y-hacer-copias-de-seguridad).)

**11.** De la [semana 5](../proyectos/valora/guia.md#semana-5--los-componentes-y-los-periféricos) de valora, lo que se tiene en cuenta al rellenar **Los componentes**:

> - que el servidor de la semana 9 será una máquina virtual de VirtualBox en el ordenador del aula, que es x86 de 64 bits;
> - que, según la semana 4, los datos no deciden el disco;
> - que un servidor va por cable y no necesita gráfica dedicada.

Y en **Qué cambia y por qué**: «Los periféricos de un servidor son casi todos **temporales**: teclado, monitor y el pendrive de la instalación se conectan un momento y se quitan. El único que trabaja siempre es la tarjeta de red, de entrada/salida.»

- a) ¿Por qué el procesador del servidor tiene que ser x86 de 64 bits, y no ARM?
- b) ¿Por qué no lleva gráfica dedicada? ¿Por qué la placa, la fuente y la caja tienen que ser del mismo factor de forma?
- c) ¿Qué periféricos necesita el servidor solo para instalarlo, y de qué tipo es cada uno? ¿Por qué la tarjeta de red es el único que usa siempre, y por qué es de entrada/salida?

**Respuesta.**

- a) Porque una máquina virtual usa el procesador real del anfitrión: el servidor será una máquina virtual de VirtualBox en el ordenador del aula, que es x86 de 64 bits, y su sistema operativo tiene que ser para esa arquitectura. Los componentes de la ficha y la máquina de la semana 9 se corresponden.
- b) Porque el servidor no tiene pantalla: se usa por la red y nadie mira lo que muestra. La gráfica integrada en el procesador basta para el momento de la instalación. La placa, la fuente y la caja tienen que ser del mismo **factor de forma** (ATX, Micro-ATX, Mini-ITX) para que la placa quepa y se atornille en la caja y la fuente encaje en su hueco.
- c) Para instalarlo: el **monitor**, de salida, para ver la instalación; el **teclado**, de entrada, para escribir; y el **pendrive** de la instalación, de almacenamiento, desde el que arranca el instalador. Se conectan un momento y se quitan. La tarjeta de red es por donde el servidor da su servicio, entregar los archivos, así que trabaja siempre. Es de **entrada/salida** porque recibe las peticiones y envía los archivos.

([valora, semana 5](../proyectos/valora/guia.md#semana-5--los-componentes-y-los-periféricos), [El equipo por dentro, apartados 1](apuntes-el-equipo-por-dentro.md#1-caja-fuente-y-placa-que-todo-encaje) y [6](apuntes-el-equipo-por-dentro.md#6-periféricos-y-conectores).)

**12.** De la [semana 4](../proyectos/valora/guia.md#semana-4--cuánto-ocupan-las-valoraciones) de valora: `ls -l publicadas` dice que cada JSON ocupa `345` bytes, y `head -n 2 publicadas/valora1.json` muestra:

```text
[
  { "id": 1, "nota": 4 },
```

- a) ¿Cuántos bytes ocupa la línea del `id` 1, y por qué se suma 1 a sus caracteres? ¿Por qué 345 / 13 da 26,5 y no 26 justos?
- b) Pasa 345 a binario y a hexadecimal. ¿Cuántos bits hacen falta para guardar una nota del 1 al 5, y por qué en el JSON ocupa un byte entero?
- c) Un millón de valoraciones de 32 bytes son 32 000 000 bytes. ¿Cuántos MB y cuántos MiB son, y por qué son cifras distintas? ¿Pesan los datos al elegir el disco del servidor?

**Respuesta.**

- a) La línea tiene 25 caracteres, con los dos espacios del principio, y se suma 1 por el **salto de línea** del final, que también es un carácter: **26 bytes**. No da 26 justos porque no todas las líneas son iguales: las de los `id` 10 a 12 tienen una cifra más (27 bytes), la del 13 no lleva coma final, y están también el `[` y el `]` con sus saltos de línea. Contado: 9 × 26 + 3 × 27 + 26 + 2 + 2 = 345.
- b) 345 = 256 + 64 + 16 + 8 + 1 = **`101011001`** en binario. En grupos de 4 desde la derecha, `1 0101 1001`: 1, 5 y 9, **`159`** en hexadecimal (1 × 256 + 5 × 16 + 9 = 345). Una nota del 1 al 5 necesita **3 bits**: el mayor, 5, es `101`. En el JSON ocupa un byte porque el JSON es **texto**: la nota se guarda como el carácter `5`, y cada carácter es un byte.
- c) 32 000 000 / 1000² = **32 MB**, y 32 000 000 / 1024² = 32 000 000 / 1 048 576 ≈ **30,5 MiB**. Son los mismos bytes contados con dos unidades: el MB es de 1000² bytes y el MiB, de 1024² bytes, más grande, así que salen menos. No pesan: unos 30 MiB caben en cualquier disco, así que el disco lo decide el sistema operativo, no los datos.

Comprobado en Ubuntu (WSL) con la plantilla: `wc -c` da 26 bytes para la línea del `id` 1 y 27 para la del 10.

([valora, semana 4](../proyectos/valora/guia.md#semana-4--cuánto-ocupan-las-valoraciones), [A13, paso 8](actividades/A13-sistemas-de-numeracion.md#paso-8--las-unidades-por-qué-500-gb-son-465-gib) y [Sistemas de numeración, apartados 2](apuntes-sistemas-de-numeracion.md#2-cambios-de-base) y [5](apuntes-sistemas-de-numeracion.md#5-unidades-de-información).)

**13.** De la [semana 6](../proyectos/valora/guia.md#semana-6--presupuesto-montaje-y-seguridad) de valora:

> - el presupuesto tiene un precio para cada componente y el total, y no incluye los periféricos temporales;
> - el montaje empieza con la placa fuera de la caja y el procesador en su zócalo, y termina con la primera prueba;
> - las normas de seguridad empiezan por desconectar el equipo e incluyen la pulsera antiestática, coger los componentes por los bordes y no abrir la fuente, cada una con su riesgo.

Y su **Hazlo tú**: un segundo disco igual, para no perder los datos si uno falla.

- a) ¿Por qué el presupuesto no incluye el teclado, el monitor ni el pendrive de la instalación? ¿Qué le falta todavía al presupuesto, según la guía?
- b) ¿En qué consiste la primera prueba, y para qué sirve antes de instalar nada?
- c) Di el riesgo que evita cada una de las cuatro normas de la lista. Para el segundo disco, ¿qué hay que comprobar en la placa y en la fuente?

**Respuesta.**

- a) Porque son **temporales**: se usan los del aula un momento, para la instalación, y no se compran. Al presupuesto le falta el **sistema operativo**: se elige en la semana 8, y su licencia también cuenta.
- b) La primera prueba es encender y ver el **POST** y el firmware mostrando la memoria y el disco. Sirve para saber que todo está bien conectado y reconocido **antes** de instalar nada: si algo falla, se sabe que es del montaje y no del sistema.
- c) **Desconectar el equipo:** evita una descarga eléctrica y dañar componentes con corriente. **La pulsera antiestática:** evita una descarga electrostática que estropee un chip aunque no se vea. **Coger los componentes por los bordes:** evita tocar los contactos y los chips, y dañarlos con la electricidad estática o la suciedad. **No abrir la fuente:** sus condensadores guardan una carga peligrosa aunque esté desconectada. Para el segundo disco, que la placa tenga **dos conectores SATA** libres y la fuente, **dos conectores de corriente SATA**; en la primera prueba, el firmware tiene que mostrar los dos discos.

([valora, semana 6](../proyectos/valora/guia.md#semana-6--presupuesto-montaje-y-seguridad), [A16, paso 1](actividades/A16-montaje-y-puesta-en-marcha.md#paso-1--las-normas-de-seguridad) y [El equipo por dentro, apartado 8](apuntes-el-equipo-por-dentro.md#8-mantenimiento-y-seguridad-al-manipular-un-equipo).)

## Cuestiones sobre los apuntes

Estas preguntas se responden con los [apuntes de la UD1](apuntes.md) y los de la [terminal](../UD3-linux-introduccion/apuntes.md), aplicados a lo hecho en las actividades y en valora.

**14.** Según los [apartados 1 y 2 de los apuntes de la terminal](../UD3-linux-introduccion/apuntes.md#1-usuario-normal-y-administrador-sudo), sobre `sudo` y `apt`. En [A21, paso 1](../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-1--wsl-linux-dentro-de-windows) se ejecuta:

```bash
sudo apt update && sudo apt upgrade
```

y en la introducción de [A31](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md) se dice: «Todo se hace **sin** `sudo`: trabajar con tus archivos, dentro de tu carpeta personal, no necesita permisos de administrador».

- a) ¿Qué hace cada una de las dos órdenes de `apt`, y por qué van en ese orden? ¿Qué hace el `&&`?
- b) ¿Qué contraseña pide `sudo`, y por qué no se ve nada al escribirla? Si pregunta `Do you want to continue? [Y/n]`, ¿qué hace **Intro**, y por qué?
- c) ¿Por qué `sudo apt install openjdk-21-jdk zip unzip` necesita `sudo`, y `mkdir -p ~/dam/si/terminal` o `tar -czf proyecto.tar.gz proyecto`, no?

**Respuesta.**

- a) `sudo apt update` actualiza la **lista** de programas disponibles en los repositorios, sin instalar nada; `sudo apt upgrade` instala las **versiones nuevas** de lo que ya está instalado. Van en ese orden porque `upgrade` necesita la lista al día para saber qué versiones nuevas hay. `&&` une las dos: la segunda solo se ejecuta si la primera termina bien.
- b) La contraseña **de Linux**, la que se creó al instalar Ubuntu, que es independiente de la de Windows. No se ve nada al escribirla, ni asteriscos, para que nadie vea cuántos caracteres tiene: es normal. **Intro** acepta, porque la respuesta por defecto es la que va en mayúscula, `Y`.
- c) Porque instalar un programa cambia el **sistema**: `apt` escribe en carpetas como `/usr`, que el usuario normal no puede tocar, y para eso hace falta el administrador, `root`. `sudo` ejecuta como administrador solo esa orden. `mkdir` y `tar` trabajan con los archivos del propio usuario, dentro de su carpeta personal, `~`, y eso no necesita permisos de administrador. `sudo` se usa solo cuando hace falta.

([Apuntes de la terminal, apartados 1](../UD3-linux-introduccion/apuntes.md#1-usuario-normal-y-administrador-sudo) y [2](../UD3-linux-introduccion/apuntes.md#2-instalar-programas-apt), [A21, paso 1](../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-1--wsl-linux-dentro-de-windows) y [A31](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md).)

**15.** Según el [apartado 3 de los apuntes de la UD1](apuntes.md#3-la-memoria), sobre la memoria. En [A12, paso 3](actividades/A12-hardware-y-software-del-equipo.md#paso-3--la-memoria) se escribe en la ficha la jerarquía de memoria del equipo:

```markdown
Jerarquía de memoria: caché L1 (… KiB) → L2 (… MiB) → L3 (… MiB) → RAM (… GB) → disco (… GB)
```

y en el [paso 6](actividades/A12-hardware-y-software-del-equipo.md#paso-6--el-software) se abre el navegador, se mira su columna **Memory** en **Processes** y, al cerrarlo, baja **In use** en **Performance → Memory**.

- a) ¿Por qué cada nivel de la jerarquía es más grande y más lento que el anterior? ¿Dónde están los registros, que no salen en la línea?
- b) ¿Cuáles de esos niveles se borran al apagar el equipo? ¿Por qué el navegador ocupa RAM solo mientras está abierto, y de dónde lo lee la CPU?
- c) ¿Qué es la memoria virtual, y qué se notaría en el equipo si **In use** llegara a toda la RAM?

**Respuesta.**

- a) Porque cuanto más cerca de la CPU está una memoria, más rápida es, y también más cara y más pequeña: la L1 es la más rápida y pequeña de las cachés, y la L3, la más lenta y grande; después vienen la RAM y el almacenamiento. Los **registros** están dentro de la CPU: son los más rápidos y los más pequeños, y van antes de la caché L1. El Administrador de tareas no los muestra.
- b) Se borran los registros, las cachés y la **RAM**, que son **volátiles**; el disco no. Un programa, para ejecutarse, pasa del almacenamiento a la RAM, y de ahí la CPU lee sus instrucciones. Mientras el navegador está abierto, ocupa RAM con su programa y sus datos; al cerrarlo, la libera, y por eso baja **In use**.
- c) Es usar el disco como si fuera RAM cuando la RAM no basta. Como el disco es mucho más lento que la RAM, el equipo iría **más lento**: los programas tardarían en responder y en cambiar de uno a otro.

([UD1, apartado 3](apuntes.md#3-la-memoria) y [A12, pasos 3 y 6](actividades/A12-hardware-y-software-del-equipo.md#paso-3--la-memoria).)

**16.** Según el [apartado 11 de los apuntes de la UD1](apuntes.md#11-tipos-de-sistemas-informáticos), sobre los tipos de sistemas informáticos. En [A11, paso 3](actividades/A11-historia-y-tipos-de-sistemas-informaticos.md#paso-3--clasificar-los-sistemas-informáticos) se clasifican el router, el móvil, el servidor de los archivos de Teams y el MareNostrum; y en la [semana 3 de valora](../proyectos/valora/guia.md#semana-3--qué-tipo-de-sistema-es-un-servidor), el servidor de las valoraciones:

> **Qué tipo de sistema es** dice «servidor», de propósito **general**, y explica qué servicio da (entregar los archivos de las valoraciones por la red).

- a) ¿Por qué el router es un sistema embebido de propósito específico, y el móvil, de propósito general?
- b) ¿Por qué el servidor de valora es de propósito general, si solo entrega dos archivos? ¿Por qué puede ser una máquina virtual?
- c) ¿En qué se parecen y en qué se diferencian el servidor de valora y el ordenador personal desde el que se piden los archivos? ¿Para qué se usa un supercomputador como el MareNostrum?

**Respuesta.**

- a) El router es un ordenador pequeño **dentro de otro aparato**, hecho para una sola tarea, dirigir el tráfico de la red: es embebido y de propósito específico. El móvil ejecuta cualquier programa que se le instale (aplicaciones de todo tipo): es de propósito general.
- b) Porque es un ordenador que podría ejecutar cualquier programa que se le instale: su sistema operativo y el servidor web son programas como otros. Que ahora solo entregue dos archivos es el uso que se le da, no un límite del equipo. Puede ser una máquina virtual porque un servidor es un **servicio** que se da por la red: a quien pide los archivos le da igual que el equipo sea físico o virtual.
- c) Tienen las **mismas piezas**: procesador, memoria, almacenamiento y red, y los dos son de propósito general. El ordenador personal lo usa una persona, con pantalla, teclado y ratón; el servidor atiende por la red a muchos equipos a la vez, sin pantalla ni teclado, y está siempre encendido. Un supercomputador como el MareNostrum se usa para **cálculo científico** que necesita una potencia enorme, como simulaciones e investigación.

([UD1, apartado 11](apuntes.md#11-tipos-de-sistemas-informáticos), [A11, paso 3](actividades/A11-historia-y-tipos-de-sistemas-informaticos.md#paso-3--clasificar-los-sistemas-informáticos) y [valora, semana 3](../proyectos/valora/guia.md#semana-3--qué-tipo-de-sistema-es-un-servidor).)
