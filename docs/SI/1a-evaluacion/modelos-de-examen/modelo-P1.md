# SI · Modelo de examen del P1

Sobre las actividades A11 a A16, A21 y A31 y las semanas 1 a 6 de [valora](../proyectos/valora/guia.md). Las soluciones, con su explicación: [soluciones del modelo de examen del P1](modelo-P1-solucion.md).

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan. La letra de cada pareja se escribe en la línea de debajo de la tabla.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae la orden, la salida, el ajuste o el fragmento de documento al que se refiere. No hay que escribir código ni órdenes.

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**2.** En `~/dam/si/valora`, estas dos órdenes dan números distintos porque `wc -l` cuenta también las dos líneas que no son valoraciones: la del `[` y la del `]`.

```bash
wc -l publicadas/valora1.json
grep -c nota publicadas/valora1.json
```

```
15 publicadas/valora1.json
13
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** Esta orden, escrita sin las comillas simples, muestra igualmente las tres valoraciones de `valora1.json` que tienen un 5.

```bash
grep "nota": 5 publicadas/valora1.json
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**4.** Después de estas dos órdenes, `cat docs/resumen.txt` muestra dos líneas, `13` y `13`: una por cada archivo.

```bash
grep -c nota publicadas/valora1.json > docs/resumen.txt
grep -c nota publicadas/valora2.json > docs/resumen.txt
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**5.** Con estas órdenes, desde `~/dam/si/valora`, se recupera la copia en `restaurado`: queda `restaurado/publicadas`, con los dos JSON, y `../copias/publicadas.tar.gz` es la copia de la carpeta de arriba de `restaurado`.

```bash
mkdir restaurado
cd restaurado
tar -xzf ../copias/publicadas.tar.gz
ls -R
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**8.** En esta orden de A21, `apt update` descarga la lista de paquetes de los repositorios, `apt upgrade` actualiza lo instalado, y el `&&` hace que la segunda solo se ejecute si la primera ha ido bien.

```bash
sudo apt update && sudo apt upgrade
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**9.** Según lo que dice el paso 3 de A11 de esta propiedad, el equipo que da esta salida es un sobremesa.

```powershell
Get-CimInstance Win32_ComputerSystem | Format-List Manufacturer, Model, PCSystemType
```

```
Manufacturer : …
Model        : …
PCSystemType : 2
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** En esta fila de la tabla de A11, el cajero automático es un sistema embebido de propósito específico, aunque tenga pantalla y teclado, porque no se le instalan programas nuevos.

```markdown
| Equipo | Tipo | Propósito | Para qué se usa |
|---|---|---|---|
| Cajero automático | Sistema embebido | Específico | Sacar dinero y consultar la cuenta: siempre las mismas tareas |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**11.** En el Administrador de tareas, **Performance → CPU**, salen estos datos. Como **Logical processors** es el doble que **Cores**, cada núcleo lleva dos hilos.

```
Cores:               4
Logical processors:  8
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**13.** En esta jerarquía de memoria de la ficha de A12, el disco va al final, pero la CPU lee de él directamente las instrucciones de los programas, sin que pasen por la RAM.

```markdown
Jerarquía de memoria: caché L1 (320 KiB) → L2 (5 MiB) → L3 (8 MiB) → RAM (16 GB) → disco (512 GB)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**14.** En la ficha del servidor de valora (semana 3), esta tabla está bien rellena.

```markdown
| Tipo de software | Qué necesita el servidor |
|---|---|
| De sistema | El servidor web, que entrega los archivos por la red |
| De aplicación | Un sistema operativo |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**15.** En la ficha de valora (semana 4), `ls -l` dice que `valora1.json` ocupa 345 bytes, y 345 / 13 da 26,5: cada valoración ocupa unos 26 bytes porque la línea del `id` 1 tiene 25 caracteres y cada línea termina en un salto de línea, que también es un byte.

```
[
  { "id": 1, "nota": 4 },
  { "id": 2, "nota": 5 },
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**16.** En `valora1.json`, la nota `5` de la línea del `id` 2 ocupa 3 bits, porque 5 en binario es `101`.

```
  { "id": 2, "nota": 5 },
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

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

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**18.** En la ficha de valora, un millón de valoraciones de 32 bytes son 32 000 000 bytes: 32 MB, que son unos 30,5 MiB. Salen menos MiB que MB porque parte del espacio se pierde al guardar los archivos.

```markdown
| Dato | Cálculo | Resultado |
|---|---|---|
| Un millón de valoraciones | 1 000 000 × 32 bytes = 32 000 000 bytes | 32 MB; 32 000 000 / 1 048 576 ≈ 30,5 MiB |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**19.** En esta resta de A13, con 8 bits, el resultado empieza por 1, así que es negativo, y su valor se obtiene haciendo el complemento a 2 de `11101110`: es −18.

```
27 − 45:  27             00011011
        + (−45)        + 11010011
        =                11101110   → empieza por 1: negativo
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**20.** En esta línea de `ipconfig /all`, la dirección física de la tarjeta Wi-Fi, su MAC, tiene 12 cifras hexadecimales: 48 bits, 4 por cifra.

```
   Physical Address. . . . . . . . . : 3C-52-82-1A-7F-09
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**21.** En A15, el ratón USB tiene esta primera línea en **Hardware Ids**. Windows usa los dos números para buscar su driver: `046D` es el producto y `C077`, el fabricante.

```
HID\VID_046D&PID_C077
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**22.** Son normas de la tabla del paso 1 de A16 y de la ficha de valora (semana 6). Une cada norma con el riesgo que evita.

| | Norma | | Riesgo que evita |
|---|---|---|---|
| 1 | Ponerse la pulsera antiestática con la pinza en el chasis | a | Una descarga electrostática que estropee un chip |
| 2 | Coger los componentes por los bordes y guardarlos en su bolsa antiestática | b | Que un cable roce un ventilador y lo frene |
| 3 | No abrir nunca la fuente de alimentación | c | Dañar los contactos al tocarlos |
| 4 | Antes de cerrar, comprobar los cables y que no tocan los ventiladores | d | Perder un tornillo dentro de la caja |
| | | e | La descarga de sus condensadores, aunque esté desconectada |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**23.** En A15, después de instalar la impresora, `Get-Printer` da esta línea. La impresora nueva usa el mismo driver que **Microsoft Print to PDF**, y su puerto, `PORTPROMPT:`, pregunta dónde guardar el PDF.

```
Name               DriverName              PortName
----               ----------              --------
PDF de prácticas   Microsoft Print To PDF  PORTPROMPT:
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**24.** En el montaje mínimo de A16, sin RAM, el equipo pita al encenderlo. Quiere decir que la placa está estropeada, y no tiene sentido seguir montando.

```
1. Montaje mínimo: el 24 pines, el 4/8 pines del procesador, el ventilador del disipador (CPU_FAN)
   y el botón de encendido (PWR_SW). Sin RAM, sin discos y sin tarjetas.
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**25.** En la tabla de periféricos de la ficha de valora (semana 5), la tarjeta de red es el único periférico que el servidor usa siempre; el teclado, el monitor y el pendrive de la instalación solo hacen falta un momento.

```markdown
| Periférico | Tipo | Cómo se conecta | Cuándo hace falta |
|---|---|---|---|
| Tarjeta de red | Entrada/salida | Interna, por cable de red | Siempre: por ella llegan las peticiones |
| Teclado | Entrada | USB | Solo para instalar o reparar |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
