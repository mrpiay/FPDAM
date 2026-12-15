# SI · Proyecto guiado · valora

**Para descargar:**

- La [plantilla](valora-plantilla.zip): la carpeta `valora`, con los dos archivos de las valoraciones publicadas, `valora1.json` y `valora2.json`, y las plantillas vacías de los dos documentos del proyecto, `ficha-servidor.md` y `instalacion-servidor.md` (ver [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)).
- El [proyecto terminado](valora-terminado.zip), para compararlo con el propio al final: la carpeta `valora` tal como queda en la semana 12, con la ficha y el documento de instalación rellenos, la copia de seguridad y, en `config/`, los archivos de configuración del servidor, de ejemplo.
- El terminado también se descomprime en una carpeta `valora`. Para no pisar la propia, va aparte: `unzip /mnt/c/Users/<tu-usuario>/Downloads/valora-terminado.zip -d ~/dam/si/terminado`. `<tu-usuario>` es el nombre de tu usuario de Windows, el de tu carpeta en `C:\Users` (la que tiene la carpeta *Descargas*, `Downloads`), y se escribe sin `<` ni `>`: por ejemplo, `/mnt/c/Users/ana/Downloads/valora-terminado.zip`.

Ninguno de los dos zips trae la máquina virtual: se crea en el ordenador de cada estudiante, en la semana 9.

## Introducción

**valora** es el proyecto de la 1ª evaluación: **el servidor de las valoraciones**. Las valoraciones de un módulo que ya se han publicado están en dos archivos JSON, `valora1.json` (1ª evaluación) y `valora2.json` (2ª evaluación), con 13 valoraciones cada uno: un número (`id`) y una nota del 1 al 5. Son los mismos archivos que descarga la app valora de PMDM, el módulo de 2º. El proyecto de SI es el equipo que los sirve: una máquina virtual con **Ubuntu Server** que los entrega por la red, con un mini servidor web, a quien los pide desde Windows.

Se presenta entero en la semana 1, con lo que tiene que hacer y sus requisitos, y **se construye semana a semana**: cada semana, después de las actividades de su tema, se da el paso de valora que esas actividades permiten dar, con las mismas órdenes y los mismos nombres. En las semanas 1 y 2 se preparan y se ordenan los archivos en el terminal de Ubuntu; de la 3 a la 6, con la UD1, se escribe la **ficha del hardware** del servidor: qué tipo de sistema es, cuánto ocupan los datos, qué componentes y periféricos lleva, cuánto cuesta y cómo se monta con seguridad. En la 8 se elige su sistema operativo; en la 9 se instala en una máquina virtual; en la 10 se configura su arranque, se le da red y **sirve los archivos**; en la 11 se actualiza y se documenta su instalación; y en la 12 se rompe y se recupera, y se cierra el documento.

Cada semana dice **qué se consigue**, **lo que hay que saber** (con el enlace a las actividades y a los apuntes de ese tema) y **qué hay que hacer**. Después, **Qué cambia y por qué** explica lo que se ha añadido al servidor; **Comprueba que…** dice qué tiene que verse, con datos concretos; y **Hazlo tú** propone una tarea corta para hacer sin ayuda, con su solución en un desplegable, para mirarla **después** de intentarlo.

- El examen parcial **P1** pregunta por lo hecho en valora hasta la semana 6; el **P2**, por todo.
- La prueba práctica del examen final es una ampliación de valora: algo nuevo, sin solución previa, sobre este mismo servidor.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **lo que se hace en el terminal y en la máquina lo haces tú**, y la ficha y el documento cuentan **tu servidor**, sabiendo **dónde** va cada cosa y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada semana («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Qué hay que construir](#parte-1--qué-hay-que-construir)
  - [1. Qué hace el servidor](#1-qué-hace-el-servidor)
  - [2. Los requisitos](#2-los-requisitos)
  - [3. Cómo crece, semana a semana](#3-cómo-crece-semana-a-semana)
- [Parte 2 · Semana a semana](#parte-2--semana-a-semana)
  - [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)
  - [Semana 1 · El proyecto y sus archivos](#semana-1--el-proyecto-y-sus-archivos)
  - [Semana 2 · Ordenar los archivos del servidor](#semana-2--ordenar-los-archivos-del-servidor)
  - [Semana 3 · Qué tipo de sistema es un servidor](#semana-3--qué-tipo-de-sistema-es-un-servidor)
  - [Semana 4 · Cuánto ocupan las valoraciones](#semana-4--cuánto-ocupan-las-valoraciones)
  - [Semana 5 · Los componentes y los periféricos](#semana-5--los-componentes-y-los-periféricos)
  - [Semana 6 · Presupuesto, montaje y seguridad](#semana-6--presupuesto-montaje-y-seguridad)
  - [Semana 8 · El sistema operativo del servidor](#semana-8--el-sistema-operativo-del-servidor)
  - [Semana 9 · Instalar el servidor en una máquina virtual](#semana-9--instalar-el-servidor-en-una-máquina-virtual)
  - [Semana 10 · GRUB, instantáneas, la red y los archivos servidos](#semana-10--grub-instantáneas-la-red-y-los-archivos-servidos)
  - [Semana 11 · Actualizar el servidor y documentar su instalación](#semana-11--actualizar-el-servidor-y-documentar-su-instalación)
  - [Semana 12 · Romper, recuperar y cerrar el documento](#semana-12--romper-recuperar-y-cerrar-el-documento)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Calificación](#calificación)

---

# Parte 1 · Qué hay que construir

## 1. Qué hace el servidor

Así funciona al terminar la semana 12. El servidor es la máquina virtual `valora-servidor`, con dos tarjetas de red: la 1, en NAT, para salir a Internet; la 2, en solo-anfitrión, para que Windows llegue a ella.

```
   WINDOWS (el anfitrión)                          valora-servidor (Ubuntu Server, en VirtualBox)

 navegador:                                       ~/dam/si/valora/publicadas
 http://192.168.56.101:8000/valora1.json            ├── valora1.json   (13 valoraciones)
        │                                           └── valora2.json   (13 valoraciones)
        │
 adaptador Host-Only 192.168.56.1 ◄─────────────►  enp0s8 (adaptador 2, solo-anfitrión)  192.168.56.101
                                                    enp0s3 (adaptador 1, NAT)            10.0.2.15 ──► Internet
```

En el servidor, en la carpeta de los archivos, se arranca el servidor web en el puerto 8000:

```
ana@valora-servidor:~$ cd ~/dam/si/valora/publicadas
ana@valora-servidor:~/dam/si/valora/publicadas$ python3 -m http.server 8000
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
192.168.56.1 - - […] "GET /valora1.json HTTP/1.1" 200 -
192.168.56.1 - - […] code 404, message File not found
192.168.56.1 - - […] "GET /valora3.json HTTP/1.1" 404 -
```

En el navegador de Windows, `http://192.168.56.101:8000/valora1.json` muestra el archivo:

```
[
  { "id": 1, "nota": 4 },
  { "id": 2, "nota": 5 },
  …
  { "id": 13, "nota": 4 }
]
```

Cada petición deja una línea en el terminal del servidor, con la IP de quien la hace (`192.168.56.1`, Windows) y su código: `200`, entregado; `404`, no existe (la 3ª evaluación aún no está publicada).

Además del servidor en marcha, valora tiene:

- en Ubuntu (WSL), la carpeta `~/dam/si/valora`, con los archivos ordenados, su **copia de seguridad** comprimida y los dos documentos del proyecto;
- la **ficha del servidor** (`docs/ficha-servidor.md`): qué tipo de sistema es, cuánto ocupan los datos, sus componentes y periféricos justificados, el presupuesto, el montaje con sus normas de seguridad y el sistema operativo elegido;
- el **documento de instalación** (`docs/instalacion-servidor.md`): la máquina, cada pantalla de la instalación, las incidencias, las comprobaciones, las particiones, GRUB, la red, las actualizaciones y las instantáneas;
- un arranque **sin menú de GRUB**, que se sabe hacer aparecer y volver a ocultar;
- **instantáneas** para volver atrás, probadas: se ha roto el arranque y se ha recuperado.

## 2. Los requisitos

| Nº | Requisito | Semana |
|---|---|---|
| R1 | La carpeta del proyecto es `~/dam/si/valora`, en Ubuntu (WSL), con los archivos de las valoraciones en `publicadas`, los documentos en `docs` y una copia de seguridad comprimida en `copias`. | 1 y 2 |
| R2 | La **ficha del servidor** dice qué tipo de sistema es y qué hardware y software necesita, y calcula cuánto ocupan las valoraciones. | 3 y 4 |
| R3 | La ficha tiene los **componentes** y los **periféricos** del servidor, cada uno con su porqué, el **presupuesto**, el **montaje** en orden y las **normas de seguridad**. | 5 y 6 |
| R4 | La ficha compara dos sistemas operativos por su tipo, sus requisitos y su licencia, y **justifica** el elegido. | 8 |
| R5 | El servidor es una máquina virtual, `valora-servidor`, con Ubuntu Server instalado y actualizado, y los dos archivos en `~/dam/si/valora/publicadas`. | 9 y 11 |
| R6 | El menú de **GRUB** se sabe mostrar y volver a ocultar; el servidor arranca con el menú oculto. | 10 |
| R7 | La máquina tiene el **adaptador 1 en NAT** y el **2 en solo-anfitrión**: desde el servidor, `ping -c 4 8.8.8.8` responde, y desde Windows, `ping` a la IP del servidor. | 10 |
| R8 | El servidor **sirve los archivos** con `python3 -m http.server 8000`, y se abren desde el navegador de Windows: los publicados con `200` y uno que no existe con `404`. | 10 |
| R9 | Hay **instantáneas** con nombre y descripción, y se ha vuelto a una de ellas para deshacer un error y para recuperar un arranque roto. | 9, 10 y 12 |
| R10 | El **documento de instalación** recoge la máquina, la instalación, las incidencias, las comprobaciones, las particiones, GRUB, la red, las actualizaciones y las instantáneas. | 11 y 12 |

## 3. Cómo crece, semana a semana

| Semana | Actividades de la semana | Lo que se añade a valora |
|---|---|---|
| 1 | A21 · Ubuntu, WSL, Java y VS Code | La carpeta `~/dam/si/valora`, con los dos JSON vistos en el terminal |
| 2 | A31 · Gestión de archivos en el terminal | Los archivos ordenados en carpetas, buscados por dentro y con una copia de seguridad comprimida |
| 3 | A11 · Historia y tipos de sistemas informáticos; A12 · Hardware y software del equipo | En la ficha: qué tipo de sistema es un servidor y qué hardware y software necesita |
| 4 | A13 · Sistemas de numeración | En la ficha: cuánto ocupan los datos, en bytes, en binario y en hexadecimal, y cuánto ocuparía un millón de valoraciones |
| 5 | A14 · Mi equipo por dentro; A15 · Periféricos | En la ficha: los componentes del servidor y los periféricos de un servidor sin pantalla |
| 6 | A16 · Montaje y puesta en marcha | En la ficha: el presupuesto, el montaje y las normas de seguridad. Repaso para el P1 |
| 7 | Examen parcial P1 | — |
| 8 | A22 · Los sistemas operativos del equipo | En la ficha: el sistema operativo del servidor, comparado y justificado |
| 9 | A23 · Ubuntu Server en una máquina virtual | La máquina `valora-servidor` instalada, con los JSON dentro y la instantánea `Instalado` |
| 10 | A24 · El arranque por dentro; A25 · Mini servidor web | GRUB mostrado y ocultado, una instantánea tomada y restaurada, los dos adaptadores de red y los JSON servidos a Windows |
| 11 | A26 · Windows en una máquina virtual | El servidor actualizado y el documento de instalación |
| 12 | A27 · Dos sistemas en la misma máquina: el arranque dual | Las particiones en detalle, el arranque roto y recuperado con una instantánea, y el documento cerrado |

---

# Parte 2 · Semana a semana

Cada semana deja el servidor un paso más allá, y la anterior tiene que estar terminada. Intenta cada semana con lo que dicen **Lo que hay que saber** y **Qué hay que hacer**; cuando se cumpla todo lo de **Comprueba que…**, haz el **Hazlo tú**. No pases a la siguiente hasta que se cumpla.

## Cómo se trabaja con la plantilla

La [plantilla](valora-plantilla.zip) es la carpeta `valora`, con esto:

```
valora
├── valora1.json             las valoraciones publicadas de la 1ª evaluación
├── valora2.json             las de la 2ª evaluación
├── ficha-servidor.md        la ficha del servidor, vacía: se rellena de la semana 3 a la 8
└── instalacion-servidor.md  el documento de instalación, vacío: se rellena en las semanas 11 y 12
```

- La plantilla se descomprime en `~/dam/si/`, en Ubuntu (WSL), en la semana 1. La carpeta `valora` queda en `~/dam/si/valora`, junto a la de A31, `~/dam/si/terminal`.
- En la semana 2 se ordena en tres carpetas: `publicadas` (los JSON), `docs` (los dos documentos) y `copias` (la copia de seguridad).
- Los dos documentos se escriben con VS Code, conectado a Ubuntu: `code .` desde `~/dam/si/valora`, como en [A21, paso 3](../../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-3--vs-code-el-editor-conectado-a-linux).
- Desde la semana 9, el servidor es una máquina virtual de VirtualBox, `valora-servidor`, distinta de `ubuntu-arranque`, la de las actividades. Los JSON se descargan dentro de ella, de la dirección de las valoraciones, en la misma ruta que en WSL: `~/dam/si/valora/publicadas`.
- **Dirección de las valoraciones:** `https://mrpiay.github.io/FPDAM/PMDM/1a-evaluacion/proyectos/valora/publicadas/`. Cada archivo publicado es esa dirección seguida de su nombre: `valora1.json` y `valora2.json`. `valora3.json` no existe: la 3ª evaluación aún no está publicada.
- El [proyecto terminado](valora-terminado.zip) tiene la carpeta tal como queda en la semana 12. Su ficha y su documento son **un ejemplo**: los datos del anfitrión, las incidencias y los precios son los de otro equipo. Los de cada estudiante son los suyos.
- **Cada semana parte de cómo quedó la anterior.** Para retomarlo en otra semana (al incorporarse más tarde), se hacen primero las semanas 1 y 2, que son unos minutos en el terminal, y después cada documento se rellena desde el apartado de la semana en la que se está, con lo que dicen las semanas anteriores.

## Semana 1 · El proyecto y sus archivos

**Qué se consigue.** La carpeta del proyecto, `~/dam/si/valora`, en Ubuntu (WSL), con los dos archivos de las valoraciones vistos desde el terminal.

**Lo que hay que saber.**

- Es lo de la actividad [A21 · Ubuntu, WSL, Java y VS Code](../../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md): los proyectos van en la carpeta personal de Linux, `~`, y no en `/mnt/c`, el disco C: de Windows. Repasa [UD3, apartado 3 · El sistema de archivos](../../UD3-linux-introduccion/apuntes.md#3-el-sistema-de-archivos).
- `mkdir -p` crea una carpeta y las de encima que falten; `cd` entra en ella; `ls` lista lo que hay; `cat` muestra un archivo, y `less`, un archivo largo página a página. Repasa [UD3, apartado 4 · Órdenes básicas](../../UD3-linux-introduccion/apuntes.md#4-órdenes-básicas).
- `unzip`, instalado en [A21, paso 2](../../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-2--jdk-las-herramientas-para-programar-en-java), descomprime un zip en la carpeta en la que está el terminal. Los archivos descargados en Windows se ven desde Ubuntu en `/mnt/c/Users/<tu-usuario>/Downloads`.
- Un archivo **JSON** es texto: se lee con `cat`, como cualquier otro. Cada línea de `valora1.json` es una valoración, con su número (`id`) y su nota.

**Qué hay que hacer.**

1. Lee la [Parte 1](#parte-1--qué-hay-que-construir) entera: qué hace el servidor, sus requisitos y cómo crece.
2. Descarga la [plantilla](valora-plantilla.zip) y, en el terminal de Ubuntu, descomprímela en `~/dam/si/`:

   ```bash
   mkdir -p ~/dam/si
   cd ~/dam/si
   unzip /mnt/c/Users/<tu-usuario>/Downloads/valora-plantilla.zip
   cd ~/dam/si/valora
   pwd
   ls
   ```

3. Mira los dos archivos y su tamaño:

   ```bash
   cat valora1.json
   cat valora2.json
   ls -l
   ```

4. Abre la carpeta en VS Code, conectado a Ubuntu:

   ```bash
   code .
   ```

**Qué cambia y por qué.**

- Es el punto de partida: los archivos que servirá el servidor ya existen, y desde ahora viven en `~/dam/si/valora`, dentro de Ubuntu, donde se trabajan con el terminal.
- `cat` muestra que un JSON es texto que se lee tal cual: un `[` al principio, una línea por valoración y un `]` al final. Es lo que entregará el servidor en la semana 10, sin cambiar nada.
- `ls -l` dice que cada archivo ocupa **345 bytes**: en la semana 4 se calcula de dónde salen.

**Comprueba que…**

- `pwd` dice `/home/ana/dam/si/valora` (con tu usuario) y `ls` muestra los cuatro archivos:

  ```
  ficha-servidor.md  instalacion-servidor.md  valora1.json  valora2.json
  ```

- `cat valora1.json` empieza por `[` y `{ "id": 1, "nota": 4 },` y termina en `{ "id": 13, "nota": 4 }` y `]`;
- `ls -l` muestra `345` como tamaño de `valora1.json` y de `valora2.json`;
- abajo a la izquierda de VS Code pone **WSL: Ubuntu-24.04**, y en el Explorador de VS Code están los cuatro archivos.

**Hazlo tú.** Abre la carpeta `~/dam/si/valora` en el **Explorador de Windows**, sin buscarla a mano, y localiza los cuatro archivos. Después, desde PowerShell, muestra `valora2.json` sin abrir Ubuntu.

<details><summary>Solución</summary>

En el terminal de Ubuntu, en `~/dam/si/valora`:

```bash
explorer.exe .
```

Se abre la carpeta en Windows, dentro de **Linux > Ubuntu-24.04 > home >** tu usuario **> dam > si > valora**. En PowerShell, con tu usuario de Linux en lugar de `ana`:

```powershell
wsl --exec cat /home/ana/dam/si/valora/valora2.json
```

Es lo de «Dónde guardar tus proyectos» y «Más práctica» de [A21](../../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md): los archivos de Linux se ven desde Windows, y `wsl --exec` ejecuta una orden de Linux desde PowerShell.

</details>

## Semana 2 · Ordenar los archivos del servidor

**Qué se consigue.** Los archivos de valora ordenados en tres carpetas, buscados por dentro sin abrirlos y con una copia de seguridad comprimida, recuperada para comprobarla.

**Lo que hay que saber.**

- Es lo de la actividad [A31 · Gestión de archivos en el terminal](../../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md), con las mismas órdenes.
- `mv` mueve un archivo a una carpeta; `ls -R` lista también lo que hay dentro de cada carpeta. Repasa [Gestión de archivos, apartado 1](../../UD3-linux-introduccion/apuntes-gestion-de-archivos.md#1-copiar-mover-y-borrar-carpetas).
- `wc -l` cuenta las líneas; `grep` muestra las que contienen un texto, y `grep -c` cuenta cuántas son; `head` y `tail`, el principio y el final. Repasa [Gestión de archivos, apartado 3](../../UD3-linux-introduccion/apuntes-gestion-de-archivos.md#3-consultar-y-buscar-dentro-de-los-archivos).
- `tar -czf` crea una copia comprimida de una carpeta, `tar -tzf` la lista y `tar -xzf` la extrae. Repasa [Gestión de archivos, apartado 4](../../UD3-linux-introduccion/apuntes-gestion-de-archivos.md#4-comprimir-y-hacer-copias-de-seguridad).
- Cuando el texto que se busca lleva comillas dobles y espacios, como `"nota": 5`, se escribe entre comillas simples: `grep '"nota": 5'`. Así `grep` lo recibe tal cual.

**Qué hay que hacer.** En el terminal de Ubuntu:

1. Crea las tres carpetas y mueve cada archivo a la suya:

   ```bash
   cd ~/dam/si/valora
   mkdir publicadas docs copias
   mv valora1.json valora2.json publicadas/
   mv ficha-servidor.md instalacion-servidor.md docs/
   ls -R
   ```

2. Busca dentro de los archivos, sin abrirlos:

   ```bash
   wc -l publicadas/valora1.json
   grep -c nota publicadas/valora1.json
   head -n 3 publicadas/valora1.json
   tail -n 2 publicadas/valora1.json
   grep '"nota": 5' publicadas/valora1.json
   grep -c '"nota": 5' publicadas/valora2.json
   ```

3. Haz la copia de seguridad de `publicadas` en `copias` y mira qué tiene:

   ```bash
   tar -czf copias/publicadas.tar.gz publicadas
   ls -l copias
   tar -tzf copias/publicadas.tar.gz
   ```

4. Recupérala en otra carpeta, como se haría con una copia de seguridad, y bórrala después de mirar qué hay dentro:

   ```bash
   mkdir restaurado
   cd restaurado
   tar -xzf ../copias/publicadas.tar.gz
   ls -R
   cd ..
   ls restaurado
   rm -r restaurado
   ls
   ```

**Qué cambia y por qué.**

- Cada cosa en su carpeta: `publicadas` tiene **solo** lo que se va a servir. En la semana 10, el servidor web se arranca dentro de esa carpeta y entrega lo que hay en ella: si los documentos estuvieran al lado, también los entregaría.
- `grep -c nota` cuenta las valoraciones sin contarlas a mano: hay una línea con `nota` por valoración. `wc -l` da dos más, las del `[` y el `]`.
- La copia `copias/publicadas.tar.gz` es un solo archivo con la carpeta entera. Se ha comprobado de la única forma segura: recuperándola. En la semana 12 se ve por qué esta copia, que está fuera del servidor, vale más que una instantánea.
- Antes del `rm -r` se mira con `ls` qué hay dentro: `rm -r` borra sin preguntar y sin papelera.

**Comprueba que…**

- `ls -R` muestra:

  ```
  .:
  copias  docs  publicadas

  ./copias:

  ./docs:
  ficha-servidor.md  instalacion-servidor.md

  ./publicadas:
  valora1.json  valora2.json
  ```

- `wc -l publicadas/valora1.json` da `15 publicadas/valora1.json` y `grep -c nota publicadas/valora1.json`, `13`;
- `grep '"nota": 5' publicadas/valora1.json` muestra tres líneas, las de los `id` 2, 6 y 10, y `grep -c '"nota": 5' publicadas/valora2.json` da `6`;
- `tar -tzf copias/publicadas.tar.gz` lista:

  ```
  publicadas/
  publicadas/valora1.json
  publicadas/valora2.json
  ```

- el último `ls` dice `copias  docs  publicadas`.

**Hazlo tú.** Crea `docs/resumen.txt` con el número de valoraciones de cada evaluación, una por línea, **sin escribir a mano ningún número**: la primera línea, las de `valora1.json`, y la segunda, las de `valora2.json`.

<details><summary>Solución</summary>

```bash
cd ~/dam/si/valora
grep -c nota publicadas/valora1.json > docs/resumen.txt
grep -c nota publicadas/valora2.json >> docs/resumen.txt
cat docs/resumen.txt
```

```
13
13
```

La primera orden va con `>`, que empieza el archivo de cero; la segunda con `>>`, que añade al final ([UD3, apartado 5](../../UD3-linux-introduccion/apuntes.md#5-redirección-y-tuberías)). Es lo del «Hazlo tú» de [A31](../../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md).

</details>

## Semana 3 · Qué tipo de sistema es un servidor

**Qué se consigue.** En la ficha, los dos primeros apartados: qué tipo de sistema informático es el servidor de valora, y qué hardware y software necesita.

**Lo que hay que saber.**

- Es lo de las actividades [A11 · Historia y tipos de sistemas informáticos](../../UD1-hardware-y-software/actividades/A11-historia-y-tipos-de-sistemas-informaticos.md) (paso 3) y [A12 · Hardware y software del equipo](../../UD1-hardware-y-software/actividades/A12-hardware-y-software-del-equipo.md).
- Los sistemas informáticos se clasifican por **tamaño y uso** (supercomputador, mainframe, servidor, ordenador personal, dispositivo móvil y sistema embebido) y por **propósito** (general o específico). Un **servidor** da un servicio a otros equipos por la red, sin pantalla ni teclado, y puede ser también una máquina virtual. Repasa [UD1, apartado 11 · Tipos de sistemas informáticos](../../UD1-hardware-y-software/apuntes.md#11-tipos-de-sistemas-informáticos).
- Un servidor y un PC tienen las mismas piezas; lo que cambia es su tamaño, su fiabilidad y que el servidor atiende a muchos a la vez.
- El hardware tiene procesador, memoria, almacenamiento y periféricos; el software es **de sistema**, **de programación** o **de aplicación**. Repasa [UD1, apartado 1 · El sistema informático](../../UD1-hardware-y-software/apuntes.md#1-el-sistema-informático) y [apartado 7 · El software](../../UD1-hardware-y-software/apuntes.md#7-el-software).

**Qué hay que hacer.** Abre la carpeta del proyecto en VS Code (`cd ~/dam/si/valora` y `code .`) y, en `docs/ficha-servidor.md`:

1. Rellena **Qué tipo de sistema es**: su tipo por tamaño y uso, su propósito, qué servicio da y a quién, en qué se parece a un ordenador personal y en qué se diferencia.
2. Rellena la primera tabla de **Hardware y software**: qué necesita el servidor de cada parte y por qué. Piensa en lo que hace: entregar dos archivos de 345 bytes a quien los pida por la red.
3. Rellena la segunda tabla: qué software de sistema y de aplicación necesita. El sistema operativo concreto se elige en la semana 8: de momento, «un sistema operativo».

**Qué cambia y por qué.**

- valora deja de ser una carpeta y pasa a ser un **sistema informático** con nombre: un servidor, de propósito general, que da un servicio por la red. Todo lo de las semanas siguientes sale de aquí.
- La tabla de hardware no tiene todavía modelos ni números: dice **qué hace falta y por qué**. En la semana 5 se convierte en componentes concretos.
- Lo que más pesa en el «por qué» es el trabajo del servidor: dos archivos pequeños, para pocos equipos a la vez. Por eso casi todo es «poco» o «sencillo».

**Comprueba que…**

- **Qué tipo de sistema es** dice «servidor», de propósito **general**, y explica qué servicio da (entregar los archivos de las valoraciones por la red);
- la tabla de hardware tiene las cinco partes con su porqué, y en periféricos dice que casi no hacen falta, porque se usa por la red;
- en la tabla de software, el sistema operativo va en **De sistema** y el programa que entrega los archivos, un servidor web, en **De aplicación**;
- sabes explicar por qué un servidor puede ser una máquina virtual.

**Hazlo tú.** Debajo de la primera tabla, añade una frase que compare el servidor con el ordenador desde el que se piden los archivos (tu portátil o el ordenador del aula): qué tipo es cada uno, qué propósito tiene y qué periféricos usa.

<details><summary>Solución</summary>

> El ordenador desde el que se piden los archivos es un **ordenador personal**, de propósito general, como el servidor; los dos tienen procesador, memoria, almacenamiento y red. El ordenador personal lo usa una persona, con pantalla, teclado y ratón; el servidor atiende por la red a muchos equipos a la vez, sin pantalla ni teclado, y está siempre encendido.

Es lo que dice el [apartado 11 de los apuntes de la UD1](../../UD1-hardware-y-software/apuntes.md#11-tipos-de-sistemas-informáticos): las mismas piezas, distinto uso.

</details>

## Semana 4 · Cuánto ocupan las valoraciones

**Qué se consigue.** En la ficha, el apartado **Los datos**: cuánto ocupa cada archivo y cada valoración, el tamaño en binario y en hexadecimal, cuántos bits necesita una nota y cuánto ocuparía un millón de valoraciones, en MB y en MiB.

**Lo que hay que saber.**

- Es lo de la actividad [A13 · Sistemas de numeración](../../UD1-hardware-y-software/actividades/A13-sistemas-de-numeracion.md), sobre todo los pasos 2, 3 y 8.
- Un **byte** son 8 bits, lo que ocupa un carácter sencillo como la letra «A». En un archivo de texto, **cada carácter es un byte**, también los espacios y el salto de línea del final de cada línea. Repasa [Sistemas de numeración, apartado 5 · Unidades de información](../../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#5-unidades-de-información).
- Los prefijos del SI van de 1000 en 1000 (1 MB = 1000² bytes) y los binarios, de 1024 en 1024 (1 MiB = 1024² bytes = 1 048 576 bytes).
- Un número decimal se pasa a binario por divisiones sucesivas entre 2, o restando potencias de 2, y de binario a hexadecimal por grupos de 4 bits. Repasa [Sistemas de numeración, apartado 2 · Cambios de base](../../UD1-hardware-y-software/apuntes-sistemas-de-numeracion.md#2-cambios-de-base).
- Cada resultado se comprueba con la calculadora de Windows, en modo **Programmer** (*Programador*), como en A13.

**Qué hay que hacer.**

1. En el terminal de Ubuntu, mira el tamaño de los archivos y el de una línea:

   ```bash
   cd ~/dam/si/valora
   ls -l publicadas
   head -n 2 publicadas/valora1.json
   ```

2. Cuenta los caracteres de la línea `  { "id": 1, "nota": 4 },`, con los dos espacios del principio. Súmale 1, el salto de línea: son los bytes que ocupa una valoración. Comprueba que 345 / 13 da algo muy parecido.
3. Pasa 345 a binario y a hexadecimal, a mano, y compruébalo con la calculadora.
4. Calcula cuántos bits hacen falta para guardar una nota del 1 al 5: el número mayor, 5, en binario.
5. Calcula cuánto ocuparía un millón de valoraciones. Con un millón, el `id` tiene hasta 7 cifras: la línea `  { "id": 1000000, "nota": 4 },` tiene 6 caracteres más que la del `id` 1. Pásalo a MB (entre 1000²) y a MiB (entre 1024²), como el disco de 500 GB del [paso 8 de A13](../../UD1-hardware-y-software/actividades/A13-sistemas-de-numeracion.md#paso-8--las-unidades-por-qué-500-gb-son-465-gib).
6. Rellena la tabla **Los datos** de la ficha, con el cálculo de cada fila, y escribe debajo una frase: ¿pesan los datos al elegir el disco del servidor?

**Qué cambia y por qué.**

- Los «345 bytes» de la semana 1 ya tienen explicación: 13 líneas de 26 o 27 bytes, más el `[` y el `]` con sus saltos de línea. Contados a mano, cuadran con `ls -l`.
- La nota es un ejemplo de las dos formas de guardar un número: en binario le bastan 3 bits (`101`); en el JSON, que es texto, ocupa un byte, el carácter `5`.
- El cálculo del millón de valoraciones es el que decide el almacenamiento de la semana 5: unos 30 MiB caben en cualquier disco, así que el disco lo decide el sistema operativo, no los datos.

**Comprueba que…**

- la línea del `id` 1 tiene 25 caracteres: con su salto de línea, 26 bytes, y 345 / 13 da 26,5;
- 345 es `101011001` en binario y `159` en hexadecimal, y la calculadora en modo **Programmer** lo confirma (con `345` en **DEC**, salen **BIN** `1 0101 1001` y **HEX** `159`);
- una nota del 1 al 5 necesita 3 bits;
- un millón de valoraciones de 32 bytes son 32 000 000 bytes: 32 MB, que son unos 30,5 MiB.

**Hazlo tú.** Añade dos filas a la tabla **Los datos**: cuántos bits hacen falta para guardar el `id` mayor de `valora1.json`, y cómo se escribe en hexadecimal.

<details><summary>Solución</summary>

| Dato | Cálculo | Resultado |
|---|---|---|
| Bits para el `id` mayor, 13 | 13 = 8 + 4 + 1 = `1101` | 4 bits |
| El `id` 13 en hexadecimal | `1101` es un solo grupo de 4 bits: 13 | `D` |

Con 4 bits se llega hasta 15 (`1111`, `F`): con un `id` 16 harían falta 5 bits ([A13, paso 3](../../UD1-hardware-y-software/actividades/A13-sistemas-de-numeracion.md#paso-3--de-decimal-a-binario-octal-y-hexadecimal)).

</details>

## Semana 5 · Los componentes y los periféricos

**Qué se consigue.** En la ficha, los componentes concretos del servidor, cada uno con su porqué, y los periféricos que necesita un servidor sin pantalla, clasificados.

**Lo que hay que saber.**

- Es lo de las actividades [A14 · Mi equipo por dentro](../../UD1-hardware-y-software/actividades/A14-mi-equipo-por-dentro.md) y [A15 · Periféricos](../../UD1-hardware-y-software/actividades/A15-perifericos.md). Allí se miraba lo que tiene un equipo; aquí se decide lo que tiene que tener.
- Del procesador importan la arquitectura (x86 o ARM), los núcleos y los hilos; de la RAM, la capacidad y el tipo (DDR4 o DDR5); del disco, si es SSD o disco duro y su conexión (SATA o NVMe). Repasa [El equipo por dentro, apartados 2 · El procesador](../../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#2-el-procesador-en-detalle), [3 · La memoria RAM](../../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#3-la-memoria-ram-en-detalle) y [4 · El almacenamiento](../../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#4-el-almacenamiento-en-detalle).
- La caja, la fuente y la placa tienen que ser del mismo **factor de forma** (ATX, Micro-ATX, Mini-ITX). Repasa [El equipo por dentro, apartado 1](../../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#1-caja-fuente-y-placa-que-todo-encaje).
- Los periféricos son de **entrada**, de **salida**, de **entrada/salida** o de **almacenamiento**, y se conectan por un puerto (USB, HDMI…), sin cables o por dentro. Repasa [El equipo por dentro, apartado 6 · Periféricos y conectores](../../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#6-periféricos-y-conectores).

**Qué hay que hacer.** En `docs/ficha-servidor.md`:

1. Rellena **Los componentes**, partiendo de la tabla de hardware de la semana 3 y de los datos de la semana 4. Para cada componente, qué lleva (sin marca ni modelo: «2 núcleos», «4 GB DDR4», «SSD SATA de 120 GB») y por qué. Ten en cuenta:
   - que el servidor de la semana 9 será una máquina virtual de VirtualBox en el ordenador del aula, que es x86 de 64 bits;
   - que, según la semana 4, los datos no deciden el disco;
   - que un servidor va por cable y no necesita gráfica dedicada.
2. Debajo de la tabla, una frase sobre la fiabilidad: un servidor grande lleva fuente y discos duplicados y memoria con corrección de errores ([UD1, apartado 11](../../UD1-hardware-y-software/apuntes.md#11-tipos-de-sistemas-informáticos)); ¿le hacen falta a este?
3. Rellena **Los periféricos**, como la tabla de [A15, paso 1](../../UD1-hardware-y-software/actividades/A15-perifericos.md#paso-1--clasificar-los-periféricos), con una columna más: **Cuándo hace falta** cada uno. Incluye lo que hace falta para instalarlo: con qué se ve la instalación, con qué se escribe y desde dónde arranca el instalador.

**Qué cambia y por qué.**

- La tabla de la semana 3 («poco», «sencillo») se convierte en componentes concretos, y cada uno lleva su porqué: así se puede defender la ficha y cambiarla si cambia el trabajo del servidor.
- Los periféricos de un servidor son casi todos **temporales**: teclado, monitor y el pendrive de la instalación se conectan un momento y se quitan. El único que trabaja siempre es la tarjeta de red, de entrada/salida.
- Los componentes de la ficha y la máquina virtual de la semana 9 se corresponden: 2 núcleos, la memoria y el disco que pida el sistema operativo, y una tarjeta de red.

**Comprueba que…**

- **Los componentes** tiene las siete filas, cada una con lo que lleva y su porqué, y la placa, la fuente y la caja son del mismo factor de forma;
- el procesador es x86 de 64 bits y la red, por cable;
- **Los periféricos** tiene al menos un periférico de entrada, uno de salida, uno de entrada/salida y uno de almacenamiento, cada uno con cómo se conecta y cuándo hace falta;
- sabes explicar por qué la tarjeta de red es el único periférico que el servidor usa siempre.

**Hazlo tú.** Como en el [paso 5 de A14](../../UD1-hardware-y-software/actividades/A14-mi-equipo-por-dentro.md#paso-5--qué-se-puede-ampliar-y-cómo-se-haría-con-seguridad), añade a la ficha qué se le podría ampliar al servidor si un día tuviera que atender a muchos más equipos, y qué no haría falta ampliar aunque las valoraciones fueran un millón.

<details><summary>Solución</summary>

> Si tuviera que atender a muchos más equipos a la vez, lo primero sería la **memoria**: un segundo módulo DDR4 en la ranura libre de la placa, que además trabaja en doble canal. El **disco** no haría falta ampliarlo por los datos: un millón de valoraciones son unos 30 MiB (semana 4). Un segundo disco solo tendría sentido para guardar una copia de los datos, como los servidores grandes.

</details>

## Semana 6 · Presupuesto, montaje y seguridad

**Qué se consigue.** La ficha del hardware cerrada: el presupuesto, el orden de montaje del servidor y las normas de seguridad para montarlo. Y un repaso de todo lo de valora antes del examen parcial P1.

**Lo que hay que saber.**

- Es lo de la actividad [A16 · Montaje y puesta en marcha](../../UD1-hardware-y-software/actividades/A16-montaje-y-puesta-en-marcha.md): las normas de seguridad del paso 1 y el orden de montaje del paso 4.
- Antes de abrir un equipo, se apaga y se desconecta, y se descarga la electricidad estática; los componentes se cogen por los bordes y no se fuerzan. Repasa [El equipo por dentro, apartado 8](../../UD1-hardware-y-software/apuntes-el-equipo-por-dentro.md#8-mantenimiento-y-seguridad-al-manipular-un-equipo) y [UD1, apartado 9 · Seguridad y prevención de riesgos](../../UD1-hardware-y-software/apuntes.md#9-seguridad-y-prevención-de-riesgos).
- Al encender, el **POST** comprueba el procesador, la memoria y la gráfica, y el firmware muestra lo que ha encontrado. Repasa [UD1, apartado 8 · La puesta en marcha](../../UD1-hardware-y-software/apuntes.md#8-la-puesta-en-marcha).

**Qué hay que hacer.** En `docs/ficha-servidor.md`:

1. Rellena **El presupuesto**: cada componente de la semana 5 con lo que se compra y su precio, consultado en una tienda en línea, y el total. Los periféricos temporales no se compran: se usan los del aula un momento.
2. Escribe **El montaje**: los pasos, en orden, para montar el servidor con los componentes de la ficha, desde el procesador en la placa hasta la primera prueba. Es el orden del [paso 4 de A16](../../UD1-hardware-y-software/actividades/A16-montaje-y-puesta-en-marcha.md#paso-4--volver-a-montar-y-primera-prueba), con las piezas de este servidor: sin tarjetas de expansión ni SSD M.2.
3. Rellena **Las normas de seguridad** como la tabla del [paso 1 de A16](../../UD1-hardware-y-software/actividades/A16-montaje-y-puesta-en-marcha.md#paso-1--las-normas-de-seguridad): cada norma con el riesgo que evita.
4. Repasa la ficha de arriba abajo con la lista de **Comprueba que…**: es lo de valora que entra en el P1.

**Qué cambia y por qué.**

- La ficha está completa para el hardware: qué es el servidor, qué datos guarda, qué lleva, cuánto cuesta y cómo se monta sin riesgo. Con ella, otra persona podría comprarlo y montarlo.
- El montaje acaba en la **primera prueba**: el POST y el firmware mostrando la memoria y el disco. Es la forma de saber que todo está bien conectado antes de instalar nada.
- El presupuesto se queda corto en una cosa: el sistema operativo. Se elige en la semana 8, y su licencia también cuenta.

**Comprueba que…**

- el presupuesto tiene un precio para cada componente y el total, y no incluye los periféricos temporales;
- el montaje empieza con la placa fuera de la caja y el procesador en su zócalo, y termina con la primera prueba;
- las normas de seguridad empiezan por desconectar el equipo e incluyen la pulsera antiestática, coger los componentes por los bordes y no abrir la fuente, cada una con su riesgo;
- sabes explicar, con la ficha delante: por qué el servidor es de propósito general; por qué 345 bytes son 13 valoraciones de unos 26 bytes; la diferencia entre 32 MB y 30,5 MiB; qué periféricos son temporales; y por qué no lleva gráfica dedicada.

**Hazlo tú.** Un servidor grande lleva los datos en dos discos iguales, para no perderlos si uno falla. Recalcula el presupuesto del servidor con un segundo disco, y añade al montaje dónde va y cómo se conecta.

<details><summary>Solución</summary>

Una fila más en el presupuesto, con el mismo disco, y el total sube con su precio (en el ejemplo del terminado, de 230 € a 250 €). En el montaje, el segundo SSD va en otra bahía, con su propio cable SATA de datos a la placa y otro de corriente a la fuente: hay que comprobar que la placa tiene dos conectores SATA libres y la fuente, dos de corriente SATA. En la primera prueba, el firmware tiene que mostrar los dos discos.

</details>

## Semana 8 · El sistema operativo del servidor

**Qué se consigue.** En la ficha, el apartado **El sistema operativo**: Ubuntu Server y Windows 11 comparados por su tipo, sus requisitos, su licencia y su campo de aplicación, y el elegido, justificado.

**Lo que hay que saber.**

- Es lo de la actividad [A22 · Los sistemas operativos del equipo](../../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md), pasos 7 y 8, con los mismos criterios.
- Un sistema operativo se clasifica por **tareas** (monotarea o multitarea), **usuarios** (monousuario o multiusuario), **procesadores**, **interfaz** (textual o gráfica) y **servicios** (de escritorio, en red o distribuido). Repasa [UD2, apartado 2 · Tipos de sistemas operativos](../../UD2-sistemas-operativos-instalacion/apuntes.md#2-tipos-de-sistemas-operativos).
- Para elegirlo se miran sus **requisitos**, su **campo de aplicación**, su **licencia** y su **interfaz**. Los requisitos se leen en la web del fabricante. Repasa [«Comparar sistemas: requisitos, uso y licencia»](../../UD2-sistemas-operativos-instalacion/apuntes.md#comparar-sistemas-requisitos-uso-y-licencia).
- **Software libre** no es lo mismo que gratis; la GPL obliga a que las copias sigan siendo libres. Repasa [UD2, apartado 4 · Licencias de software](../../UD2-sistemas-operativos-instalacion/apuntes.md#4-licencias-de-software).

**Qué hay que hacer.** En `docs/ficha-servidor.md`, en **El sistema operativo**:

1. Rellena las cinco primeras filas, el tipo de cada sistema, con la tabla del apartado 2 de los apuntes de la UD2.
2. En **Requisitos**, los de Windows 11 salen de los apuntes. Los de Ubuntu Server se buscan en su web, en la página de requisitos del sistema de la documentación de Ubuntu Server (*System requirements*): la memoria y el disco mínimos para instalar desde la ISO, y los recomendados. Escribe de dónde salen.
3. En **¿Los cumple el servidor?**, compáralos con los componentes de la semana 5.
4. Rellena **Licencia** y **Campo de aplicación**.
5. Debajo de la tabla, en **Elegido:**, escribe cuál y por qué, en dos o tres frases que usen la tabla.

**Qué cambia y por qué.**

- El servidor ya tiene hardware y software decididos: la ficha está completa.
- La comparación tiene que **decidir**, no solo describir: el servidor no tiene pantalla, así que una interfaz gráfica gasta memoria que nadie usa; da un servicio en red; y un sistema libre y gratis no suma nada al presupuesto de la semana 6.
- Los requisitos de Ubuntu Server deciden la máquina virtual de la semana 9: la memoria que se le da y el tamaño del disco.

**Comprueba que…**

- la tabla clasifica los dos sistemas con los cinco criterios: Ubuntu Server, multitarea, multiusuario, multiprocesador simétrico, de interfaz textual y en red;
- **Requisitos** tiene los de Ubuntu Server con su fuente (la memoria mínima para instalar desde la ISO es de 1,5 GB, y el disco recomendado, de 25 GB) y los de Windows 11 con el TPM 2.0 y el arranque seguro;
- **Licencia** dice que Ubuntu Server es libre y Windows 11 propietario;
- **Elegido** nombra Ubuntu Server y lo justifica con la tabla.

**Hazlo tú.** Añade a la tabla una columna para **Ubuntu Desktop** y explica en una frase por qué tampoco es la mejor elección para este servidor, aunque sea libre y gratis.

<details><summary>Solución</summary>

| | Ubuntu Desktop |
|---|---|
| Tareas, usuarios, procesadores | Multitarea, multiusuario, multiprocesador simétrico |
| Interfaz | Gráfica |
| Servicios | De escritorio |
| Licencia | Libre, gratis |
| Campo de aplicación | Equipos personales, desarrollo de software, centros educativos |

> Ubuntu Desktop es libre y gratis como Ubuntu Server, pero trae escritorio: su interfaz gráfica pide más memoria y más disco, y un servidor sin pantalla no la usa ([«Comparar sistemas»](../../UD2-sistemas-operativos-instalacion/apuntes.md#comparar-sistemas-requisitos-uso-y-licencia)).

</details>

## Semana 9 · Instalar el servidor en una máquina virtual

**Qué se consigue.** La máquina virtual `valora-servidor`, con Ubuntu Server instalado y el hardware de la ficha, los dos JSON descargados dentro con `wget`, en `~/dam/si/valora/publicadas`, y una instantánea, `Instalado`.

**Lo que hay que saber.**

- Es lo de la actividad [A23 · Ubuntu Server en una máquina virtual](../../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md): se repiten sus pasos 1, 3, 4 y 5 en una máquina nueva, con otro nombre. La de A23, `ubuntu-arranque`, sigue siendo la de las actividades.
- Antes de instalar se **planifica**: requisitos, firmware, cómo se reparte el disco y el medio de instalación. Con UEFI, el disco lleva tabla **GPT**, una **partición EFI** en FAT32 y la raíz en ext4. Repasa [UD2, apartado 6 · Instalar un sistema operativo](../../UD2-sistemas-operativos-instalacion/apuntes.md#6-instalar-un-sistema-operativo) y [apartado 7 · Discos y particiones](../../UD2-sistemas-operativos-instalacion/apuntes.md#7-discos-y-particiones).
- Cada ajuste de la máquina es un componente de un ordenador: memoria, procesadores, firmware, disco. Repasa [UD2, «El hardware de una máquina virtual»](../../UD2-sistemas-operativos-instalacion/apuntes.md#el-hardware-de-una-máquina-virtual).
- `wget` seguido de una dirección descarga ese archivo de Internet y lo deja, con su nombre, en la carpeta en la que está el terminal. Funciona con la red de la máquina tal como queda al instalarla, en NAT, que tiene salida a Internet ([«La red de la máquina: NAT»](../../UD2-sistemas-operativos-instalacion/apuntes.md#la-red-de-la-máquina-nat)). Si el archivo no existe, dice `ERROR 404: Not Found` y no descarga nada.
- Una **instantánea** guarda el estado de la máquina para volver a él; se toma con la máquina apagada. Repasa [«Instantáneas y estado actual»](../../UD2-sistemas-operativos-instalacion/apuntes.md#instantáneas-y-estado-actual).

**Qué hay que hacer.**

1. **Crea la máquina**, como en [A23, paso 1](../../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-1--crear-la-máquina-virtual), con estos datos:
   - **VM Name:** `valora-servidor`; **ISO Image:** vacía; **OS:** *Linux*, *Ubuntu*, *Ubuntu (64-bit)*; **Proceed with Unattended Installation**, desmarcada;
   - **Base Memory:** 2048 MB; **Number of CPUs:** 2; **Disk Size:** 25.00 GB; **Use EFI**, marcada.
2. **Instala Ubuntu Server**, como en [A23, paso 3](../../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-3--instalar-ubuntu-server): la ISO en el DVD virtual, las mismas opciones en cada pantalla y, en **Profile configuration**, el nombre del servidor **`valora-servidor`**, tu nombre de usuario y tu contraseña. Antes de **Reboot Now**, quita la ISO. Mientras instalas, **apunta en un papel o en `docs/instalacion-servidor.md`** lo que eliges en cada pantalla y lo que pase: en la semana 11 se escribe el documento con esas notas.
3. **Comprueba el hardware**, como en [A23, paso 5](../../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-5--el-hardware-de-la-máquina-comparado-con-el-real). Entra con tu usuario y escribe:

   ```bash
   hostname
   lscpu
   free -h
   lsblk -d -o NAME,SIZE,ROTA,TRAN,MODEL
   ```

4. **Descarga los JSON en el servidor.** Crea la misma carpeta que en Ubuntu (WSL) y descarga en ella los dos archivos con `wget`. Detrás de `wget` va la [dirección de las valoraciones](#cómo-se-trabaja-con-la-plantilla), entera y sin espacios, seguida del nombre del archivo; aquí se escribe `<dirección>` en su lugar:

   ```bash
   mkdir -p ~/dam/si/valora/publicadas
   cd ~/dam/si/valora/publicadas
   wget <dirección>valora1.json
   wget <dirección>valora2.json
   wget <dirección>valora3.json
   ls -l
   grep -c nota valora1.json
   grep -c nota valora2.json
   ```

   El terminal de la máquina no deja pegar: la dirección se escribe. Con la flecha arriba se recupera la orden anterior y basta con cambiar el `1` por un `2` o un `3`.
5. **Toma la instantánea**, como en [A23, paso 4](../../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-4--actualizar-instalar-programas-y-tomar-una-instantánea): apaga con `sudo poweroff` y, en la pestaña **Snapshots** de `valora-servidor`, con *Current State* seleccionado, **Take**. Nombre: `Instalado`; *Description*: `Semana 9: Ubuntu Server instalado, con los JSON en ~/dam/si/valora/publicadas`.

**Qué cambia y por qué.**

- El servidor de la ficha existe: es una máquina virtual, que según la [semana 3](#semana-3--qué-tipo-de-sistema-es-un-servidor) también puede ser un servidor. Sus 2 procesadores y su disco de 25 GB son los de la ficha; la memoria es de 2 GB, más que el mínimo de Ubuntu Server para instalar desde la ISO (1,5 GB), y sin quitarle al anfitrión la que necesita.
- `hostname` dice `valora-servidor`: el nombre que se puso en **Profile configuration** es el que sale en el *prompt*, `ana@valora-servidor:~$`, y así se sabe siempre en qué máquina se está.
- Los JSON del servidor salen de la dirección de las valoraciones, la misma de la que los descarga la app valora de PMDM: son **los mismos**, byte a byte, y por eso ocupan lo mismo que en WSL, 345 bytes (la [semana 4](#semana-4--cuánto-ocupan-las-valoraciones)). `valora3.json` da `404` porque aún no se ha publicado: es lo mismo que contestará el servidor de valora en la semana 10.
- La instantánea `Instalado` es el punto al que volver si algo se estropea sin arreglo en las semanas siguientes.

**Comprueba que…**

- la máquina `valora-servidor` aparece en VirtualBox con EFI habilitado, 2048 MB, 2 procesadores y el disco de 25 GB, y arranca sin la ISO hasta `valora-servidor login:`;
- `hostname` dice `valora-servidor`; `lscpu` dice `CPU(s): 2`; `free -h`, unos 2 GB en `Mem: total`; y `lsblk`, el disco `sda` de 25 GB, modelo `VBOX HARDDISK`;
- cada `wget` de los dos publicados termina con `saved [345/345]`: los 345 bytes del archivo, y el de `valora3.json`, con `ERROR 404: Not Found`;
- en `~/dam/si/valora/publicadas`, `ls -l` muestra solo los dos archivos, con `345` de tamaño, y `grep -c nota` da `13` en cada uno;
- en la pestaña **Snapshots** están `Instalado` y, debajo, **Current State**.

**Hazlo tú.** Comprueba, sin abrirlos, que las notas de los archivos del servidor son las mismas que las de Ubuntu (WSL): cuántas valoraciones tienen un 5 en cada uno, en los dos sitios.

<details><summary>Solución</summary>

En el servidor, en `~/dam/si/valora/publicadas`:

```bash
grep -c '"nota": 5' valora1.json
grep -c '"nota": 5' valora2.json
```

Y en el terminal de Ubuntu (WSL), en `~/dam/si/valora`:

```bash
grep -c '"nota": 5' publicadas/valora1.json
grep -c '"nota": 5' publicadas/valora2.json
```

En los dos sitios, `3` y `6`, como en la [semana 2](#semana-2--ordenar-los-archivos-del-servidor): son los mismos archivos, descargados de la misma dirección.

</details>

## Semana 10 · GRUB, instantáneas, la red y los archivos servidos

**Qué se consigue.** El servidor terminado y funcionando: el menú de GRUB mostrado y vuelto a ocultar; una instantánea tomada y restaurada; los dos adaptadores de red, NAT y solo-anfitrión, comprobados con `ping` desde Ubuntu y desde Windows; y los JSON servidos y abiertos desde el navegador de Windows.

**Lo que hay que saber.**

- Es lo de las actividades [A24 · El arranque por dentro](../../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md) (pasos 2 y 4) y [A25 · Mini servidor web](../../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md), con las mismas órdenes.
- La configuración de GRUB se cambia en `/etc/default/grub` y se aplica con `sudo update-grub`. `GRUB_TIMEOUT_STYLE` dice si se ve el menú (`menu`) o no (`hidden`), y `GRUB_TIMEOUT`, cuántos segundos espera. Un menú oculto se hace aparecer pulsando **Esc** una vez, justo cuando desaparece el logo. Repasa [UD2, «GRUB, el gestor de arranque de Linux»](../../UD2-sistemas-operativos-instalacion/apuntes.md#grub-el-gestor-de-arranque-de-linux).
- **Restaurar** una instantánea tira lo hecho desde que se tomó; se toma y se restaura con la máquina apagada, y la casilla *Create a snapshot of the current machine state* se deja desmarcada. Repasa [«Instantáneas y estado actual»](../../UD2-sistemas-operativos-instalacion/apuntes.md#instantáneas-y-estado-actual).
- Con **NAT**, el servidor sale a Internet, pero Windows no llega a él; con **solo-anfitrión**, Windows y el servidor se ven, sin Internet. Con los dos adaptadores, las dos cosas. Repasa [Las tarjetas de red, apartados 4 · NAT](../../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#4-nat), [5 · Host-only](../../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#5-host-only-adaptador-solo-anfitrión) y [6 · NAT y Host-only a la vez](../../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#6-nat-y-host-only-a-la-vez).
- La **IP** dice a qué máquina se llega y el **puerto**, a qué programa. `python3 -m http.server 8000` sirve los archivos de la carpeta en la que se arranca, en el puerto 8000; cada petición queda en su terminal con un código: `200`, entregado; `404`, no existe. Repasa [UD2, «Los puertos: a qué programa se llega»](../../UD2-sistemas-operativos-instalacion/apuntes.md#los-puertos-a-qué-programa-se-llega).

**Qué hay que hacer.**

**GRUB: mostrar el menú y volver a ocultarlo**, como en [A24, paso 2](../../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md#paso-2--el-menú-de-grub). Con *Current State* seleccionado, inicia `valora-servidor` y entra.

1. Mira cómo está el menú y haz la copia de la configuración:

   ```bash
   grep GRUB_TIMEOUT /etc/default/grub
   sudo cp /etc/default/grub /etc/default/grub.bak
   ```

2. Muestra el menú: edita el archivo, cambia las dos líneas por `GRUB_TIMEOUT_STYLE=menu` y `GRUB_TIMEOUT=10`, guarda (**Ctrl+O**, **Intro**) y sal (**Ctrl+X**). Aplícalo y reinicia:

   ```bash
   sudo nano /etc/default/grub
   sudo update-grub
   sudo reboot
   ```

3. Ocúltalo otra vez: deja las dos líneas como estaban, `GRUB_TIMEOUT_STYLE=hidden` y `GRUB_TIMEOUT=0`, con las mismas órdenes:

   ```bash
   sudo nano /etc/default/grub
   sudo update-grub
   sudo reboot
   ```

4. Haz aparecer el menú una sola vez: `sudo reboot`, haz clic dentro de la ventana y pulsa **Esc** una vez justo cuando desaparece el logo de VirtualBox. Arranca **Ubuntu** con **Intro**.

**Una instantánea, tomada y restaurada**, como en [A24, paso 4](../../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md#paso-4--romper-el-arranque-y-recuperarlo).

5. Apaga con `sudo poweroff` y, en **Snapshots**, con *Current State* seleccionado, **Take**: nombre `GRUB oculto`; *Description*: `Semana 10: GRUB oculto, antes de cambiar la red`.
6. Con *Current State* seleccionado, inicia la máquina, entra y comete un error a propósito: borra uno de los archivos.

   ```bash
   cd ~/dam/si/valora/publicadas
   rm valora2.json
   ls
   sudo poweroff
   ```

7. En **Snapshots**, clic derecho en `GRUB oculto` → **Restore…**, con la casilla **Create a snapshot of the current machine state** desmarcada, y **Restore**. La máquina se queda apagada.

**La red: NAT y solo-anfitrión**, como en [A25, pasos 1 y 2](../../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md#paso-1--los-adaptadores-nat-y-solo-anfitrión).

8. Con la máquina apagada, en **Settings → Network**: el **Adapter 1** se queda en **NAT**; en **Adapter 2**, marca **Enable Network Adapter** y, en **Attached to**, **Host-only Adapter**. **OK**.
9. Con *Current State* seleccionado, inicia la máquina, entra y comprueba que `valora2.json` ha vuelto. Después, mira las tarjetas, configura la 2 con netplan y vuelve a mirarlas:

   ```bash
   ls ~/dam/si/valora/publicadas
   ip -br addr
   sudo tee /etc/netplan/60-hostonly.yaml <<EOF
   network:
     version: 2
     ethernets:
       enp0s8:
         dhcp4: true
   EOF
   sudo chmod 600 /etc/netplan/60-hostonly.yaml
   sudo netplan apply
   ip -br addr
   ```

   La IP de `enp0s8`, por ejemplo `192.168.56.101`, es la del servidor. En cada equipo puede acabar en otro número: usa la que salga en el tuyo.
10. Comprueba la conectividad desde el terminal del servidor:

    ```bash
    ping -c 4 8.8.8.8
    ```

11. Y desde un terminal de Windows (PowerShell), con la IP de tu servidor:

    ```powershell
    ipconfig
    ping 192.168.56.101
    ```

**Los archivos, servidos**, como en [A25, pasos 3 y 4](../../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md#paso-3--la-página-y-el-servidor).

12. En el servidor, arranca el servidor web en la carpeta de los archivos:

    ```bash
    cd ~/dam/si/valora/publicadas
    python3 -m http.server 8000
    ```

13. En el navegador de Windows, abre, con la IP de tu servidor:
    - `http://192.168.56.101:8000/valora1.json`
    - `http://192.168.56.101:8000/valora2.json`
    - `http://192.168.56.101:8000/valora3.json`
    - `http://192.168.56.101:8000/`
14. Para el servidor con **Ctrl+C** y apaga la máquina con `sudo poweroff`.

**Qué cambia y por qué.**

- **GRUB oculto.** Con un solo sistema, Ubuntu oculta el menú y no espera: es lo que conviene a un servidor, que tiene que arrancar solo y cuanto antes, sin nadie delante. Mostrarlo diez segundos sirve para comprobar que se sabe cambiar; dejarlo oculto, para que arranque como un servidor. Si un día hace falta, **Esc** lo hace aparecer. `/etc/default/grub.bak` permite volver al original.
- **La instantánea, probada.** Restaurar `GRUB oculto` ha deshecho el `rm`: la máquina volvió a estar como en la foto, con GRUB oculto y los dos archivos. Por eso se toma **antes** de cambiar algo, con la máquina apagada.
- **Dos tarjetas, dos caminos.** El servidor sale a Internet por `enp0s3`, la de NAT (`10.0.2.15`), y Windows llega a él por `enp0s8`, la de solo-anfitrión (`192.168.56.101`). El archivo de netplan se queda, así que la IP vuelve a asignarse en cada arranque.
- **El servidor sirve.** `python3 -m http.server 8000`, arrancado en `publicadas`, entrega lo que hay en esa carpeta, y solo eso: por eso en la [semana 2](#semana-2--ordenar-los-archivos-del-servidor) los documentos se llevaron a `docs`. Sin `index.html`, la dirección sin archivo (`/`) muestra la lista de los archivos de la carpeta.

**Comprueba que…**

- hay una máquina virtual con Ubuntu Server, `valora-servidor`;
- **GRUB:** con `menu` y `10`, el arranque muestra el menú con su cuenta atrás; con `hidden` y `0`, arranca sin menú, y con **Esc** sale una vez. Al terminar, `grep GRUB_TIMEOUT /etc/default/grub` muestra:

  ```
  GRUB_TIMEOUT_STYLE=hidden
  GRUB_TIMEOUT=0
  ```

- **Instantáneas:** en **Snapshots** están `Instalado` y `GRUB oculto`, y **Current State** cuelga de `GRUB oculto`; después de restaurar, `ls ~/dam/si/valora/publicadas` vuelve a mostrar `valora1.json  valora2.json`;
- **Adaptadores:** en **Details → Network** salen los dos:

  ```
  Adapter 1:   Intel PRO/1000 MT Desktop (NAT)
  Adapter 2:   Intel PRO/1000 MT Desktop (Host-only Adapter, 'VirtualBox Host-Only Ethernet Adapter')
  ```

- **Conectividad desde Ubuntu:** `ip -br addr` muestra `enp0s3` con `10.0.2.15/24` y `enp0s8` con una IP `192.168.56.x/24`, y `ping -c 4 8.8.8.8` recibe los 4 paquetes;
- **Conectividad desde Windows:** `ipconfig` muestra el adaptador con `192.168.56.1` (según el equipo se llama *VirtualBox Host-Only Network* o *Ethernet 2*, *Ethernet 3*…; con `ipconfig /all`, su descripción es *VirtualBox Host-Only Ethernet Adapter*), y `ping 192.168.56.x` (la IP del servidor) recibe respuesta;
- **Los archivos:** el navegador muestra `valora1.json` y `valora2.json`; `valora3.json` da un error 404; y `/` muestra la lista con los dos archivos. En el terminal del servidor sale una línea por petición, con la IP `192.168.56.1` y su código:

  ```
  192.168.56.1 - - […] "GET /valora1.json HTTP/1.1" 200 -
  192.168.56.1 - - […] "GET /valora2.json HTTP/1.1" 200 -
  192.168.56.1 - - […] code 404, message File not found
  192.168.56.1 - - […] "GET /valora3.json HTTP/1.1" 404 -
  ```

**Hazlo tú.** Sirve los mismos archivos en el puerto **8080** y abre `valora2.json` desde el navegador de Windows. ¿Qué pasa si se pide en el 8000?

<details><summary>Solución</summary>

```bash
cd ~/dam/si/valora/publicadas
python3 -m http.server 8080
```

En el navegador de Windows, `http://192.168.56.101:8080/valora2.json` (con tu IP): sale el archivo, y en el terminal, su línea con `200`. En el 8000 ya no carga: en ese puerto no hay ningún programa escuchando. Es la misma máquina, con la misma IP: lo que cambia es el puerto, que dice a qué programa se llega ([A25, «Hazlo tú»](../../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md)). Si el cortafuegos de Ubuntu está activo (`sudo ufw status`), el puerto nuevo hay que abrirlo: `sudo ufw allow 8080`.

</details>

## Semana 11 · Actualizar el servidor y documentar su instalación

**Qué se consigue.** El servidor actualizado y su documento de instalación, `docs/instalacion-servidor.md`, escrito con lo hecho en las semanas 9 y 10: la máquina, cada pantalla de la instalación, las incidencias, las comprobaciones, las particiones, GRUB, la red y las actualizaciones.

**Lo que hay que saber.**

- Es lo de la actividad [A26 · Windows en una máquina virtual](../../UD2-sistemas-operativos-instalacion/actividades/A26-windows-en-una-maquina-virtual.md): su documento, `instalacion-windows.md`, es el modelo del de valora.
- Se actualiza sobre todo por **seguridad**: `sudo apt update` descarga la lista de paquetes y `sudo apt upgrade` actualiza lo instalado. Repasa [UD2, apartado 9 · Actualizaciones y aplicaciones](../../UD2-sistemas-operativos-instalacion/apuntes.md#9-actualizaciones-y-aplicaciones).
- El documento de una instalación recoge el equipo y su configuración, lo que se eligió en cada paso con su porqué, las incidencias y cómo se resolvieron, las comprobaciones, las particiones y lo que se cambió después. Se escribe para que otra persona pueda mantener el equipo sin adivinar nada. Repasa [Instalar Windows, apartado 6 · Documentar la instalación](../../UD2-sistemas-operativos-instalacion/apuntes-instalar-windows.md#6-documentar-la-instalación).
- `lsblk` muestra los discos y sus particiones, con su tamaño y dónde está montada cada una, y `df -hT /`, el sistema de archivos de `/`, como en [A22, paso 4](../../UD2-sistemas-operativos-instalacion/actividades/A22-los-sistemas-operativos-del-equipo.md#paso-4--la-entradasalida-y-los-archivos). Repasa [UD2, «Sistemas de archivos: FAT32, ext4 y NTFS»](../../UD2-sistemas-operativos-instalacion/apuntes.md#sistemas-de-archivos-fat32-ext4-y-ntfs).

**Qué hay que hacer.**

1. **Actualiza el servidor.** Inicia `valora-servidor`, entra y escribe:

   ```bash
   sudo apt update
   sudo apt upgrade
   sudo apt update
   ```

   Cuando `apt upgrade` pregunte `Do you want to continue? [Y/n]`, escribe `Y` e **Intro**. Apunta cuántos paquetes dijo el primer `apt update` que se podían actualizar.
2. **Mira las particiones:**

   ```bash
   lsblk
   df -hT /
   ```

3. **Escribe el documento.** Abre `~/dam/si/valora` en VS Code y, en `docs/instalacion-servidor.md`, rellena los apartados con tus notas de la semana 9 y lo hecho en la 10:
   - **1. El equipo anfitrión**, como en [A26, paso 0](../../UD2-sistemas-operativos-instalacion/actividades/A26-windows-en-una-maquina-virtual.md#paso-0--comprobar-el-equipo-y-preparar-el-documento): el procesador, la virtualización y la memoria del Administrador de tareas, el espacio libre de `C:` y la versión de VirtualBox;
   - **2. La máquina virtual**: cada ajuste con su valor y su porqué, también los dos adaptadores de red;
   - **3. La instalación, pantalla a pantalla**: cada pantalla del instalador de [A23, paso 3](../../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-3--instalar-ubuntu-server), con lo que elegiste y por qué;
   - **4. Incidencias**: lo que pasó de verdad, y cómo se resolvió;
   - **5. Comprobaciones después de instalar**: una fila por cada «Comprueba que…» de las semanas 9 y 10, con la orden o la pantalla y el resultado;
   - **6. Las particiones**: las de `lsblk`, con su tamaño, su sistema de archivos (el que dijo el instalador en **Storage configuration**), dónde está montada y para qué;
   - **7. El arranque y GRUB**: la copia, las dos líneas que se cambiaron y cómo han quedado, y por qué;
   - **8. La red**: cada tarjeta con su modo, su IP y para qué sirve;
   - **9. Actualizaciones y aplicaciones**: las del instalador, las de este paso y el servidor web, que no se instaló;
   - **10. Instantáneas**: `Instalado` y `GRUB oculto`, con cuándo y por qué se tomaron, y lo que cambió al volver a `GRUB oculto`.

**Qué cambia y por qué.**

- El servidor está al día: el segundo `apt update` lo confirma. Un servidor está siempre encendido y en la red, y por eso se actualiza antes que cualquier otro equipo.
- El servidor ya no depende de quien lo instaló: con el documento, otra persona sabe cómo es la máquina, por qué se hizo cada cosa, qué falló y cómo se arregló, y en qué estado está.
- El documento se ha escrito con las notas tomadas **mientras** se instalaba: un mensaje de error o una IP, de memoria, no se recuerdan.

**Comprueba que…**

- el segundo `sudo apt update` termina con `All packages are up to date.`;
- `lsblk` muestra el disco `sda`, de 25 GB, con dos particiones: `sda1`, de 1 GB, montada en `/boot/efi`, y `sda2`, el resto, montada en `/`; y `df -hT /` dice `ext4`;
- los diez apartados del documento tienen datos, y cada ajuste y cada elección tienen su porqué;
- en **4. Incidencias** está lo que pasó de verdad (o que no hubo ninguna);
- en **5. Comprobaciones** hay al menos una fila por cada cosa de la semana 10: GRUB, la instantánea, los dos adaptadores, el `ping` desde Ubuntu, el `ping` desde Windows y los archivos servidos.

**Hazlo tú.** Instala `tree`, muestra con él la carpeta `~/dam/si/valora` del servidor, desinstálalo y apúntalo en el apartado **9** del documento.

<details><summary>Solución</summary>

Como en [A23, paso 4](../../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md#paso-4--actualizar-instalar-programas-y-tomar-una-instantánea):

```bash
sudo apt install tree
tree ~/dam/si/valora
sudo apt remove tree
```

```
/home/ana/dam/si/valora
└── publicadas
    ├── valora1.json
    └── valora2.json

2 directories, 2 files
```

En el apartado 9, dos filas: «Instalar `tree`», con `sudo apt install tree` y el árbol que mostró; y «Desinstalar `tree`», con `sudo apt remove tree` y que la orden ya no existe.

</details>

## Semana 12 · Romper, recuperar y cerrar el documento

**Qué se consigue.** Las particiones del servidor vistas con su tabla y su tipo; el arranque roto a propósito y recuperado con una instantánea; una copia de los archivos dentro del servidor, distinta de la copia de seguridad de fuera; y el documento de instalación cerrado, con la instantánea final, `Terminado`.

**Lo que hay que saber.**

- Es lo de la actividad [A27 · Dos sistemas en la misma máquina: el arranque dual](../../UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md): sus pasos 7 (las particiones) y 8 (cerrar la documentación), y sus instantáneas antes de cada paso delicado. El arranque roto es el del [paso 4 de A24](../../UD2-sistemas-operativos-instalacion/actividades/A24-el-arranque-por-dentro.md#paso-4--romper-el-arranque-y-recuperarlo).
- `lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS` dice el sistema de archivos de cada partición y dónde está montada; `sudo fdisk -l`, el tipo de tabla (`Disklabel type`) y el tipo de cada partición. Repasa [UD2, apartado 7 · Discos y particiones](../../UD2-sistemas-operativos-instalacion/apuntes.md#7-discos-y-particiones).
- Lo que aparece en pantalla dice en qué fase falla el arranque: `grub>` es GRUB sin su configuración. Repasa [UD2, apartado 8 · El arranque y los gestores de arranque](../../UD2-sistemas-operativos-instalacion/apuntes.md#8-el-arranque-y-los-gestores-de-arranque).
- Una instantánea depende del disco de la máquina, en el mismo ordenador: **no es una copia de seguridad**. Repasa [UD2, apartado 5 · Máquinas virtuales](../../UD2-sistemas-operativos-instalacion/apuntes.md#5-máquinas-virtuales).

**Qué hay que hacer.**

1. **Las particiones**, como en [A27, paso 7](../../UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md#paso-7--las-particiones-vistas-desde-los-dos-sistemas). Inicia `valora-servidor`, entra y escribe:

   ```bash
   lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS
   sudo fdisk -l
   ```

   Completa el apartado **6. Las particiones** del documento con el tipo de tabla y el sistema de archivos de cada partición. Ignora los dispositivos `loop`, como en A27.
2. **Una copia dentro del servidor**, con `tar`, como en la [semana 2](#semana-2--ordenar-los-archivos-del-servidor):

   ```bash
   cd ~/dam/si/valora
   mkdir copias
   tar -czf copias/publicadas.tar.gz publicadas
   tar -tzf copias/publicadas.tar.gz
   ```

3. **La instantánea antes de romper.** Apaga con `sudo poweroff` y, en **Snapshots**, con *Current State* seleccionado, **Take**: nombre `Antes de romper`; *Description*: `Semana 12: servidor terminado, actualizado y con la red. Arranque sin romper`.
4. **Rompe el arranque.** Con *Current State* seleccionado, inicia la máquina, entra y cambia el nombre de la configuración de GRUB, para que no la encuentre:

   ```bash
   sudo mv /boot/grub/grub.cfg /boot/grub/grub.cfg.roto
   sudo reboot
   ```

   En lugar de arrancar sale `grub>`. Escribe `ls` e **Intro** y mira qué discos y particiones ve GRUB.
5. **Recupéralo.** Apaga con **File → Close… → Power off the machine**. En **Snapshots**, clic derecho en `Antes de romper` → **Restore…**, con la casilla **Create a snapshot of the current machine state** desmarcada, y **Restore**. Haz clic en *Current State* y **Start**.
6. **Comprueba que vuelve a servir.** Entra y arranca el servidor web, como en la semana 10:

   ```bash
   cd ~/dam/si/valora/publicadas
   python3 -m http.server 8000
   ```

   Abre `http://192.168.56.101:8000/valora1.json` (con tu IP) en el navegador de Windows. Para el servidor con **Ctrl+C**.
7. **La copia de fuera.** En el terminal de Ubuntu (WSL), mira la copia de seguridad de la semana 2:

   ```bash
   cd ~/dam/si/valora
   tar -tzf copias/publicadas.tar.gz
   ```

8. **Cierra el documento**, como en [A27, paso 8](../../UD2-sistemas-operativos-instalacion/actividades/A27-arranque-dual.md#paso-8--cerrar-la-documentación): repásalo de arriba abajo; añade en **4. Incidencias** lo que haya pasado esta semana, en **5. Comprobaciones** la recuperación del arranque, y en **10. Instantáneas** `Antes de romper`, con lo que cambió al volver a ella. Debajo de la tabla de instantáneas, escribe dónde está la copia de seguridad de los archivos y por qué las instantáneas no lo son.
9. **La instantánea final.** En el servidor, `sudo poweroff`, y en **Snapshots**, **Take**: nombre `Terminado`; *Description*: `Semana 12: servidor terminado, comprobado y documentado`. Añádela al apartado 10.

**Qué cambia y por qué.**

- **Las particiones, completas.** `sudo fdisk -l` confirma lo que eligió el instalador: tabla GPT, una partición `EFI System` y otra `Linux filesystem`. Con UEFI, el firmware lee la partición EFI, en FAT32 (`vfat`), y desde ella arranca GRUB.
- **El arranque, recuperado.** `grub>` dice que GRUB ha arrancado, pero sin su configuración no sabe qué kernel cargar: el fallo está en la fase de GRUB. La instantánea, tomada justo antes, lo deja como estaba en un minuto, sin reinstalar nada.
- **Tres copias, tres usos.** Las instantáneas vuelven a un estado de la máquina; la copia de `tar` del servidor recupera un archivo borrado sin tocar nada más; las dos están **dentro** del disco de la máquina, así que si ese disco se pierde, se pierden con él. La copia de la semana 2, en Ubuntu (WSL), está **fuera**: es la copia de seguridad de verdad de los archivos.
- **El documento, cerrado.** Con él, cualquiera puede saber cómo está el servidor, a qué instantánea volver y dónde está la copia de los datos.

**Comprueba que…**

- `sudo fdisk -l` dice `Disklabel type: gpt` y muestra una partición `EFI System` y otra `Linux filesystem`; `lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS` muestra la EFI en `vfat` montada en `/boot/efi` y la raíz en `ext4` montada en `/`;
- `tar -tzf copias/publicadas.tar.gz` lista los dos archivos, en el servidor y en Ubuntu (WSL);
- después de romperlo salió `grub>`, y después de restaurar `Antes de romper`, el servidor arranca sin menú y sirve `valora1.json` con `200`;
- en **Snapshots** están `Instalado`, `GRUB oculto`, `Antes de romper` y `Terminado`;
- los diez apartados del documento están completos, y el apartado 10 dice dónde está la copia de seguridad.

**Hazlo tú.** En el servidor, borra `valora1.json` y recupéralo **sin restaurar ninguna instantánea**.

<details><summary>Solución</summary>

Con la copia de `tar` del paso 2, como en [A31, paso 7](../../UD3-linux-introduccion/actividades/A31-gestion-de-archivos-en-la-terminal.md#paso-7--comprimir-una-carpeta-con-tar):

```bash
cd ~/dam/si/valora
rm publicadas/valora1.json
ls publicadas
tar -xzf copias/publicadas.tar.gz
ls -l publicadas
```

`tar -xzf` extrae en la carpeta en la que se está: vuelve a crear `publicadas/valora1.json`, con sus 345 bytes, y escribe encima de `valora2.json` la misma copia. Restaurar una instantánea habría deshecho todo lo hecho desde que se tomó; la copia de `tar` solo devuelve los archivos.

</details>

## Si algo falla

| Síntoma | Qué mirar |
|---|---|
| `unzip: cannot find or open …valora-plantilla.zip` | La ruta: `/mnt/c/Users/<tu-usuario>/Downloads/`, con tu usuario de Windows y sin `<` ni `>` |
| `mv: cannot stat 'valora1.json'` | Se está en otra carpeta: `cd ~/dam/si/valora` y `ls` antes de mover |
| `grep '"nota": 5'` no encuentra nada | Las comillas: el texto, entre comillas simples, con las dobles dentro y un espacio después de `:` |
| `wget` da `Temporary failure in name resolution` (o `unable to resolve host address`) | El servidor no tiene red: `ping -c 4 8.8.8.8` no responde. El adaptador 1 tiene que estar en **NAT**; reinicia la máquina y repite |
| `wget` da `ERROR 404: Not Found` con `valora1.json` o `valora2.json` | La dirección está mal escrita: compárala letra a letra con la [dirección de las valoraciones](#cómo-se-trabaja-con-la-plantilla), con mayúsculas y minúsculas |
| En el servidor hay un `valora1.json.1` | Se descargó dos veces: borra el `.1` con `rm` |
| Al reiniciar el servidor vuelve a salir el instalador | La ISO sigue en el DVD virtual: quítala en **Settings → Storage** (A23, paso 3) |
| Después de cambiar GRUB no aparece el menú | Falta `sudo update-grub` después de guardar `/etc/default/grub` |
| Sale `grub>` sin haber roto nada | Se pulsó **Esc** más de una vez: escribe `normal` e **Intro** |
| Después de restaurar, el archivo borrado no vuelve | Se restauró otra instantánea, o la instantánea se tomó después del `rm`: el orden es apagar, **Take**, iniciar y solo entonces el cambio |
| **Start** sale en gris | Hay una instantánea seleccionada: haz clic en **Current State** |
| El campo **Name** del adaptador 2 está vacío | Falta la red solo-anfitrión: **File → Tools → Network Manager**, **Host-only Networks**, **Create** (A25, paso 1) |
| `enp0s8` sigue `DOWN` y sin IP | El archivo de netplan: `sudo cat /etc/netplan/60-hostonly.yaml`, con los espacios de A25, y otra vez `sudo netplan apply` |
| `ping` desde Windows no responde | Que la IP sea la de `enp0s8` (`192.168.56.x`), no la `10.0.2.15` del NAT |
| `ping -c 4 8.8.8.8` no responde | El adaptador 1 tiene que estar en **NAT** |
| `ping` responde, pero el navegador no abre el archivo | Que el servidor web siga en marcha y que la dirección lleve `:8000`; si sigue, `sudo ufw status` y, si está `active`, `sudo ufw allow 8000` |
| El navegador muestra la lista de archivos con otros archivos | El servidor web se arrancó en otra carpeta: se para con **Ctrl+C** y se arranca en `~/dam/si/valora/publicadas` |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | En Ubuntu (WSL), `~/dam/si/valora` tiene `publicadas` con los dos JSON, `docs` con los dos documentos y `copias` con `publicadas.tar.gz`, que se ha recuperado para comprobarla |
| 2 | La ficha del servidor tiene sus nueve apartados: el tipo de sistema, el hardware y el software, los datos, los componentes, los periféricos, el presupuesto, el montaje, las normas de seguridad y el sistema operativo elegido, cada cosa con su porqué |
| 3 | Hay una máquina virtual con Ubuntu Server, `valora-servidor`, actualizada, con los dos JSON descargados con `wget` de la dirección de las valoraciones, de 345 bytes, en `~/dam/si/valora/publicadas` |
| 4 | Se sabe mostrar el menú de GRUB y volver a ocultarlo (`sudo nano /etc/default/grub`, `GRUB_TIMEOUT_STYLE` y `GRUB_TIMEOUT`, `sudo update-grub` y reiniciar), y el servidor arranca con el menú oculto |
| 5 | Se sabe tomar y restaurar una instantánea, y la máquina tiene `Instalado`, `GRUB oculto`, `Antes de romper` y `Terminado` |
| 6 | La máquina tiene el adaptador 1 en NAT y el 2 en solo-anfitrión |
| 7 | Desde el servidor, `ip -br addr` muestra las dos IP y `ping -c 4 8.8.8.8` responde; desde Windows, `ipconfig` muestra `192.168.56.1` y `ping 192.168.56.x` responde |
| 8 | `python3 -m http.server 8000`, en `publicadas`, sirve los dos JSON al navegador de Windows con `200`, y `valora3.json` da `404` |
| 9 | El documento de instalación tiene sus diez apartados completos, con las incidencias de verdad y la copia de seguridad |
| 10 | Sabes decir dónde está cada cosa (en WSL, en la máquina o en VirtualBox) y qué habría que tocar para servir un `valora3.json`, cambiar el puerto o volver a ver el menú de GRUB |

## Calificación

valora es una actividad más: cuenta en la nota de actividades (**A**), como las demás.

- **Instalada:** la carpeta `~/dam/si/valora` y la máquina `valora-servidor` están en el ordenador de cada estudiante y cumplen la lista final de comprobaciones. Se comprueba en ese ordenador en la semana 14: no se entrega ningún archivo.
- **Entendida:** los cuestionarios de cada unidad, C1 y C2, tienen preguntas sobre lo que se ha añadido a valora en sus semanas.
- Los exámenes parciales preguntan por valora: el **P1**, por lo hecho hasta la semana 6; el **P2**, por todo. La prueba práctica del examen final (**F**) es una ampliación de valora.
