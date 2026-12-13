# SI · Modelo de examen del P1 · soluciones

El modelo de examen sin soluciones: [modelo de examen del P1](modelo-P1.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae la orden, la salida, el ajuste o el fragmento de documento al que se refiere. No hay que escribir código ni órdenes.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.

---

**1.** En la semana 2 de valora, en `~/dam/si/valora`, se ordenan los archivos con estas órdenes. Une cada orden con lo que hace.

```bash
mkdir publicadas docs copias
mv valora1.json valora2.json publicadas/
mv ficha-servidor.md instalacion-servidor.md docs/
ls -R
tar -czf copias/publicadas.tar.gz publicadas
tar -tzf copias/publicadas.tar.gz
```

| | Orden | | Qué hace |
|---|---|---|---|
| 1 | `mv ficha-servidor.md instalacion-servidor.md docs/` | a | Lista lo que hay dentro de la copia, sin extraerlo |
| 2 | `ls -R` | b | Mueve los dos documentos dentro de la carpeta `docs` |
| 3 | `tar -czf copias/publicadas.tar.gz publicadas` | c | Extrae la copia en la carpeta en la que está el terminal |
| 4 | `tar -tzf copias/publicadas.tar.gz` | d | Junta la carpeta `publicadas` entera en un solo archivo comprimido, dentro de `copias` |
| | | e | Lista lo que hay en la carpeta y también lo que hay dentro de cada subcarpeta |

1 → **b** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **d** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* `mv` con una carpeta como destino mueve los archivos dentro de ella. `ls -R` es recursivo. En `tar`, `-c` crea, `-z` comprime con gzip y `-f` da el nombre del archivo; `-t` lista sin extraer. La c es `tar -xzf`, que no está entre las cuatro. *(En la guía: [valora, semana 2](../proyectos/valora/guia.md#semana-2--ordenar-los-archivos-del-servidor); en la actividad: [A31, paso 7](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-7--comprimir-una-carpeta-con-tar).)*

**2.** En `~/dam/si/valora`, estas dos órdenes dan números distintos porque `wc -l` cuenta también las dos líneas que no son valoraciones: la del `[` y la del `]`.

```bash
wc -l publicadas/valora1.json
grep -c nota publicadas/valora1.json
```

```
15 publicadas/valora1.json
13
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `wc -l` cuenta todas las líneas del archivo; `grep -c nota`, solo las que contienen `nota`, y en `valora1.json` hay una por valoración. 15 − 13 = 2: el `[` del principio y el `]` del final. *(En la guía: [valora, semana 2](../proyectos/valora/guia.md#semana-2--ordenar-los-archivos-del-servidor).)*

**3.** Esta orden, escrita sin las comillas simples, muestra igualmente las tres valoraciones de `valora1.json` que tienen un 5.

```bash
grep "nota": 5 publicadas/valora1.json
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El terminal quita las comillas dobles y separa por los espacios: `grep` recibe el texto `nota:` y dos archivos, `5` y `publicadas/valora1.json`. Responde `grep: 5: No such file or directory`, y en el JSON no hay ninguna línea con `nota:` seguido, porque entre `nota` y `:` hay unas comillas. Con `grep '"nota": 5'`, las comillas simples hacen que `grep` reciba el texto tal cual, y salen las líneas de los `id` 2, 6 y 10. *(En la guía: [valora, semana 2](../proyectos/valora/guia.md#semana-2--ordenar-los-archivos-del-servidor).)*

**4.** Después de estas dos órdenes, `cat docs/resumen.txt` muestra dos líneas, `13` y `13`: una por cada archivo.

```bash
grep -c nota publicadas/valora1.json > docs/resumen.txt
grep -c nota publicadas/valora2.json > docs/resumen.txt
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `>` sustituye lo que tuviera el archivo: el segundo `>` borra el `13` de la primera orden y escribe el suyo, y queda una sola línea. Para añadir la segunda línea al final, la segunda orden lleva `>>`. *(En la guía: [valora, semana 2, «Hazlo tú»](../proyectos/valora/guia.md#semana-2--ordenar-los-archivos-del-servidor); en los apuntes: [UD3, apartado 5](../UD3-linux-introduccion/apuntes.md#5-redirección-y-tuberías).)*

**5.** Con estas órdenes, desde `~/dam/si/valora`, se recupera la copia en `restaurado`: queda `restaurado/publicadas`, con los dos JSON, y `../copias/publicadas.tar.gz` es la copia de la carpeta de arriba de `restaurado`.

```bash
mkdir restaurado
cd restaurado
tar -xzf ../copias/publicadas.tar.gz
ls -R
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `tar -xzf` extrae en la carpeta en la que está el terminal, y la copia guarda la carpeta con su nombre: dentro de `restaurado` aparece `publicadas` con `valora1.json` y `valora2.json`. `..` es la carpeta de arriba, `~/dam/si/valora`, donde está `copias`. *(En la guía: [valora, semana 2](../proyectos/valora/guia.md#semana-2--ordenar-los-archivos-del-servidor); en la actividad: [A31, paso 7](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-7--comprimir-una-carpeta-con-tar).)*

**6.** En A31, `ciudades.txt` tiene estas 12 líneas, y `sort ciudades.txt | uniq | wc -l` da `8`. Sin el `sort`, `uniq ciudades.txt | wc -l` también daría `8`, porque `uniq` quita todas las líneas repetidas del archivo.

```
Vigo
Ourense
Lugo
Vigo
A Coruña
vigo
Pontevedra
Lugo
Santiago
Vigo
Ferrol
Ourense
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `uniq` solo quita las líneas repetidas **seguidas**. En `ciudades.txt` no hay ninguna repetida seguida, así que sin `sort` daría `12`. `sort` pone juntas las iguales, y entonces `uniq` deja las 8 distintas (`Vigo` y `vigo` cuentan como dos). *(En la actividad: [A31, paso 5](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-5--ver-y-buscar-dentro-de-los-archivos).)*

**7.** Así sale `ls -l` en `~/dam/si/terminal`, en el paso 3 de A31. Une cada parte con lo que dice.

```
-rw-r--r-- 1 ana ana   18 Nov 27 22:11 ciudades.txt
drwxr-xr-x 4 ana ana 4096 Nov 27 22:11 proyecto
```

| | Parte | | Qué dice |
|---|---|---|---|
| 1 | El `-` del principio de la línea de `ciudades.txt` | a | De quién es: el usuario y el grupo |
| 2 | `ana ana` | b | Cuántas líneas tiene |
| 3 | `18`, en la línea de `ciudades.txt` | c | Es una carpeta |
| 4 | La `d` del principio de la línea de `proyecto` | d | Es un archivo |
| | | e | El tamaño en bytes: las letras de las tres ciudades y un salto de línea al final de cada una |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* El primer carácter es el tipo: `-` archivo, `d` carpeta, `l` enlace. Después van los permisos, el usuario y el grupo, y el tamaño en bytes: «Vigo», «Ourense» y «Lugo» son 15 letras, más 3 saltos de línea, 18. `ls -l` no cuenta líneas: eso lo hace `wc -l`. *(En la actividad: [A31, paso 1](../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-1--dónde-estás-y-qué-hay).)*

**8.** En esta orden de A21, `apt update` descarga la lista de paquetes de los repositorios, `apt upgrade` actualiza lo instalado, y el `&&` hace que la segunda solo se ejecute si la primera ha ido bien.

```bash
sudo apt update && sudo apt upgrade
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `update` no instala nada: dice qué se puede actualizar. `upgrade` actualiza con esa lista, y por eso va después. `sudo` ejecuta cada orden como administrador y pide la contraseña de Linux. *(En la actividad: [A21, paso 1](../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-1--wsl-linux-dentro-de-windows).)*

**9.** Según lo que dice el paso 3 de A11 de esta propiedad, el equipo que da esta salida es un sobremesa.

```powershell
Get-CimInstance Win32_ComputerSystem | Format-List Manufacturer, Model, PCSystemType
```

```
Manufacturer : …
Model        : …
PCSystemType : 2
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* **PCSystemType** es `1` en un sobremesa, `2` en un portátil, `3` en una estación de trabajo y `4` en un servidor. Si sale `0`, el fabricante no lo ha rellenado. *(En la actividad: [A11, paso 3](../UD1-hardware-y-software/actividades/A11-historia-y-tipos-de-sistemas-informaticos.md#paso-3--clasificar-los-sistemas-informáticos).)*

**10.** En esta fila de la tabla de A11, el cajero automático es un sistema embebido de propósito específico, aunque tenga pantalla y teclado, porque no se le instalan programas nuevos.

```markdown
| Equipo | Tipo | Propósito | Para qué se usa |
|---|---|---|---|
| Cajero automático | Sistema embebido | Específico | Sacar dinero y consultar la cuenta: siempre las mismas tareas |
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un sistema de propósito específico está hecho para una tarea, y un sistema embebido es un ordenador dentro de otro aparato. Que se vea más que el de los frenos ABS no cambia nada: hace siempre lo mismo. *(En la actividad: [A11, «Hazlo tú»](../UD1-hardware-y-software/actividades/A11-historia-y-tipos-de-sistemas-informaticos.md#hazlo-tú).)*

**11.** En el Administrador de tareas, **Performance → CPU**, salen estos datos. Como **Logical processors** es el doble que **Cores**, cada núcleo lleva dos hilos.

```
Cores:               4
Logical processors:  8
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un procesador lógico es cada unidad que el sistema operativo puede usar para ejecutar hilos. Con 2 hilos por núcleo, 4 núcleos dan 8 procesadores lógicos; si el procesador no tiene dos hilos por núcleo, los dos números son iguales. *(En la actividad: [A12, paso 2](../UD1-hardware-y-software/actividades/A12-hardware-y-software-del-equipo.md#paso-2--el-procesador).)*

**12.** En el paso 2 de A11, la CPU ejecuta este programa, guardado en la memoria con sus datos. `A` es un registro de la CPU. Une cada elemento con lo que hace o lo que guarda en este programa.

```markdown
| Dirección | Contenido |
|---|---|
| 0 | CARGAR A, [10] |
| 1 | SUMAR A, [11] |
| 2 | GUARDAR A, [12] |
| 3 | PARAR |
| 10 | 7 |
| 11 | 5 |
| 12 | |
```

| | Elemento | | Qué hace o qué guarda |
|---|---|---|---|
| 1 | El contador de programa (PC) | a | Al llegar a `PARAR`, contiene 12 |
| 2 | El registro de instrucción (RI) | b | Hace la suma 7 + 5 |
| 3 | La ALU | c | La instrucción que se acaba de buscar, por ejemplo `SUMAR A, [11]` |
| 4 | La dirección 12 | d | Al llegar a `PARAR`, contiene 7 |
| | | e | Dónde está la instrucción siguiente: va de 0 a 4 |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* En la búsqueda, el PC dice dónde está la instrucción, que se copia en el RI, y el PC pasa a la siguiente. La suma la hace la ALU, y `GUARDAR A, [12]` copia el resultado, 12, en la dirección 12. El programa y los datos están juntos en la memoria: es el modelo de Von Neumann. *(En la actividad: [A11, paso 2](../UD1-hardware-y-software/actividades/A11-historia-y-tipos-de-sistemas-informaticos.md#paso-2--un-programa-dentro-de-la-cpu).)*

**13.** En esta jerarquía de memoria de la ficha de A12, el disco va al final, pero la CPU lee de él directamente las instrucciones de los programas, sin que pasen por la RAM.

```markdown
Jerarquía de memoria: caché L1 (320 KiB) → L2 (5 MiB) → L3 (8 MiB) → RAM (16 GB) → disco (512 GB)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La CPU solo trabaja con lo que está en memoria: para ejecutarse, un programa pasa del almacenamiento a la **RAM**, y de ahí la CPU lee sus instrucciones. Por eso el navegador ocupa RAM solo mientras está abierto. Cuanto más cerca de la CPU, más rápida y más pequeña es cada memoria. *(En la actividad: [A12, pasos 3](../UD1-hardware-y-software/actividades/A12-hardware-y-software-del-equipo.md#paso-3--la-memoria) y [6](../UD1-hardware-y-software/actividades/A12-hardware-y-software-del-equipo.md#paso-6--el-software).)*

**14.** En la ficha del servidor de valora (semana 3), esta tabla está bien rellena.

```markdown
| Tipo de software | Qué necesita el servidor |
|---|---|
| De sistema | El servidor web, que entrega los archivos por la red |
| De aplicación | Un sistema operativo |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Está al revés. El sistema operativo es software **de sistema**: hace funcionar el equipo. El programa que entrega los archivos, un servidor web, es software **de aplicación**: es el trabajo del servidor. *(En la guía: [valora, semana 3](../proyectos/valora/guia.md#semana-3--qué-tipo-de-sistema-es-un-servidor).)*

**15.** En la ficha de valora (semana 4), `ls -l` dice que `valora1.json` ocupa 345 bytes, y 345 / 13 da 26,5: cada valoración ocupa unos 26 bytes porque la línea del `id` 1 tiene 25 caracteres y cada línea termina en un salto de línea, que también es un byte.

```
[
  { "id": 1, "nota": 4 },
  { "id": 2, "nota": 5 },
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En un archivo de texto, cada carácter es un byte, también los espacios y el salto de línea. Las líneas de los `id` de dos cifras tienen un carácter más, y el `[` y el `]` con sus saltos suman 4 bytes: por eso la división no da exacta. *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--cuánto-ocupan-las-valoraciones).)*

**16.** En `valora1.json`, la nota `5` de la línea del `id` 2 ocupa 3 bits, porque 5 en binario es `101`.

```
  { "id": 2, "nota": 5 },
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El JSON es texto: el `5` es un carácter y ocupa un byte, 8 bits. Los 3 bits son lo que necesitaría la nota guardada en binario, que es otra forma de guardar el mismo número. *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--cuánto-ocupan-las-valoraciones).)*

**17.** Estos datos de la memoria de un equipo salen en A14, en el Administrador de tareas y en PowerShell. Une cada dato con lo que dice.

```
Slots used:      2 of 2
Form factor:     SODIMM
Virtualization:  Enabled
Capacity:        8589934592
```

| | Dato | | Qué dice |
|---|---|---|---|
| 1 | `Slots used: 2 of 2` | a | El procesador permite crear máquinas virtuales |
| 2 | `Form factor: SODIMM` | b | La memoria va soldada a la placa |
| 3 | `Capacity: 8589934592`, de un módulo | c | Ese módulo es de 8 GiB |
| 4 | `Virtualization: Enabled`, en **CPU** | d | Hay dos módulos y la placa no tiene ninguna ranura libre |
| | | e | Los módulos son de portátil |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **c** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* **Slots used** dice cuántos módulos hay y cuántas ranuras tiene la placa. SO-DIMM es el formato de portátil, y DIMM el de sobremesa; si va soldada, sale `Row of chips` o no sale nada. 8 589 934 592 / 1024³ = 8 GiB. Sin la virtualización activada no se pueden crear las máquinas virtuales de la UD2. *(En la actividad: [A14, paso 1](../UD1-hardware-y-software/actividades/A14-mi-equipo-por-dentro.md#paso-1--el-procesador-y-la-memoria).)*

**18.** En la ficha de valora, un millón de valoraciones de 32 bytes son 32 000 000 bytes: 32 MB, que son unos 30,5 MiB. Salen menos MiB que MB porque parte del espacio se pierde al guardar los archivos.

```markdown
| Dato | Cálculo | Resultado |
|---|---|---|
| Un millón de valoraciones | 1 000 000 × 32 bytes = 32 000 000 bytes | 32 MB; 32 000 000 / 1 048 576 ≈ 30,5 MiB |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* No se pierde nada: son los mismos bytes, contados con otra unidad. 1 MB son 1000² bytes y 1 MiB son 1024² = 1 048 576 bytes; como el MiB es más grande, salen menos. Es lo mismo que un disco de 500 GB que Windows muestra como unos 465 «GB». *(En la guía: [valora, semana 4](../proyectos/valora/guia.md#semana-4--cuánto-ocupan-las-valoraciones); en la actividad: [A13, paso 8](../UD1-hardware-y-software/actividades/A13-sistemas-de-numeracion.md#paso-8--las-unidades-por-qué-500-gb-son-465-gib).)*

**19.** En esta resta de A13, con 8 bits, el resultado empieza por 1, así que es negativo, y su valor se obtiene haciendo el complemento a 2 de `11101110`: es −18.

```
27 − 45:  27             00011011
        + (−45)        + 11010011
        =                11101110   → empieza por 1: negativo
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La ALU resta sumando el complemento a 2. Un resultado que empieza por 1 es negativo; para leerlo, se invierten sus bits (`00010001`) y se suma 1: `00010010`, 18. El resultado es −18. *(En la actividad: [A13, paso 6](../UD1-hardware-y-software/actividades/A13-sistemas-de-numeracion.md#paso-6--la-resta-en-complemento-a-2).)*

**20.** En esta línea de `ipconfig /all`, la dirección física de la tarjeta Wi-Fi, su MAC, tiene 12 cifras hexadecimales: 48 bits, 4 por cifra.

```
   Physical Address. . . . . . . . . : 3C-52-82-1A-7F-09
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una cifra hexadecimal son 4 bits, y la MAC, 6 bytes: dos cifras por byte, 12 cifras, 48 bits. Es una dirección fija de la tarjeta. *(En la actividad: [A14, paso 3](../UD1-hardware-y-software/actividades/A14-mi-equipo-por-dentro.md#paso-3--la-gráfica-la-red-y-los-dispositivos).)*

**21.** En A15, el ratón USB tiene esta primera línea en **Hardware Ids**. Windows usa los dos números para buscar su driver: `046D` es el producto y `C077`, el fabricante.

```
HID\VID_046D&PID_C077
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es al revés: **VID** (*Vendor ID*) es el fabricante, `046D`, y **PID** (*Product ID*) el producto, `C077`. Con esos dos números, Windows busca el driver que les corresponde: es el Plug and Play. *(En la actividad: [A15, paso 2](../UD1-hardware-y-software/actividades/A15-perifericos.md#paso-2--cómo-reconoce-windows-un-periférico).)*

**22.** Son normas de la tabla del paso 1 de A16 y de la ficha de valora (semana 6). Une cada norma con el riesgo que evita.

| | Norma | | Riesgo que evita |
|---|---|---|---|
| 1 | Ponerse la pulsera antiestática con la pinza en el chasis | a | Una descarga electrostática que estropee un chip |
| 2 | Coger los componentes por los bordes y guardarlos en su bolsa antiestática | b | Que un cable roce un ventilador y lo frene |
| 3 | No abrir nunca la fuente de alimentación | c | Dañar los contactos al tocarlos |
| 4 | Antes de cerrar, comprobar los cables y que no tocan los ventiladores | d | Perder un tornillo dentro de la caja |
| | | e | La descarga de sus condensadores, aunque esté desconectada |

1 → **a** &nbsp;&nbsp;&nbsp; 2 → **c** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* La pulsera mantiene el cuerpo al mismo potencial que el chasis, y no hay descarga. Los contactos no se tocan. Los condensadores de la fuente guardan carga peligrosa aunque esté desconectada. La d la evita tener los tornillos ordenados, otra norma de la tabla. *(En la actividad: [A16, paso 1](../UD1-hardware-y-software/actividades/A16-montaje-y-puesta-en-marcha.md#paso-1--las-normas-de-seguridad); en la guía: [valora, semana 6](../proyectos/valora/guia.md#semana-6--presupuesto-montaje-y-seguridad).)*

**23.** En A15, después de instalar la impresora, `Get-Printer` da esta línea. La impresora nueva usa el mismo driver que **Microsoft Print to PDF**, y su puerto, `PORTPROMPT:`, pregunta dónde guardar el PDF.

```
Name               DriverName              PortName
----               ----------              --------
PDF de prácticas   Microsoft Print To PDF  PORTPROMPT:
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Una impresora es un driver, un puerto y un nombre. Las dos tienen el mismo driver, que crea un PDF en lugar de imprimir, y el mismo puerto; solo cambia el nombre. *(En la actividad: [A15, paso 4](../UD1-hardware-y-software/actividades/A15-perifericos.md#paso-4--instalar-una-impresora).)*

**24.** En el montaje mínimo de A16, sin RAM, el equipo pita al encenderlo. Quiere decir que la placa está estropeada, y no tiene sentido seguir montando.

```
1. Montaje mínimo: el 24 pines, el 4/8 pines del procesador, el ventilador del disipador (CPU_FAN)
   y el botón de encendido (PWR_SW). Sin RAM, sin discos y sin tarjetas.
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es lo esperado: el POST comprueba el procesador, la memoria y la gráfica, y avisa con pitidos o con un LED de que falta la memoria. Lo que significa cada aviso está en el manual de la placa. Que avise demuestra que la placa y el procesador funcionan; después se pone la RAM. *(En la actividad: [A16, paso 4](../UD1-hardware-y-software/actividades/A16-montaje-y-puesta-en-marcha.md#paso-4--volver-a-montar-y-primera-prueba).)*

**25.** En la tabla de periféricos de la ficha de valora (semana 5), la tarjeta de red es el único periférico que el servidor usa siempre; el teclado, el monitor y el pendrive de la instalación solo hacen falta un momento.

```markdown
| Periférico | Tipo | Cómo se conecta | Cuándo hace falta |
|---|---|---|---|
| Tarjeta de red | Entrada/salida | Interna, por cable de red | Siempre: por ella llegan las peticiones |
| Teclado | Entrada | USB | Solo para instalar o reparar |
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un servidor se usa por la red, sin pantalla ni teclado. Los periféricos de la instalación son temporales y no se compran, y la tarjeta de red, de entrada/salida, es la que trabaja siempre. *(En la guía: [valora, semana 5](../proyectos/valora/guia.md#semana-5--los-componentes-y-los-periféricos).)*
