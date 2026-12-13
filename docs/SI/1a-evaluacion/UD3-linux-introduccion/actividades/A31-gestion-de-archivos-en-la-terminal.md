# SI · A31 · Gestión de archivos en el terminal

## Introducción
En el terminal de Ubuntu (dentro de WSL, *Windows Subsystem for Linux*, el subsistema de Windows para Linux) se monta una carpeta de prácticas, `~/dam/si/terminal`, y dentro de ella se hace lo que se usa a diario en el terminal, también para programar:

- moverse por el sistema de archivos con rutas absolutas y relativas;
- crear, copiar, mover, renombrar y borrar archivos y carpetas;
- escribir en archivos con la redirección (`>` y `>>`) y editarlos con `nano`;
- ver y buscar dentro de los archivos, y encadenar órdenes con tuberías (`|`);
- comprimir una carpeta con `tar`.

Todo se hace **sin** `sudo`: trabajar con tus archivos, dentro de tu carpeta personal, no necesita permisos de administrador. `sudo` y `apt` se usan en la práctica [A21 · Ubuntu, WSL, Java y VS Code](../../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md#paso-2--jdk-las-herramientas-para-programar-en-java).

Es la introducción a la UD3. Usuarios, permisos, procesos y el resto de la unidad se trabajan en la UD3 completa.

Hace falta Ubuntu en WSL, instalado como en la práctica [A21 · Ubuntu, WSL, Java y VS Code](../../UD2-sistemas-operativos-instalacion/actividades/A21-ubuntu-wsl-java-y-vscode.md). Para abrir el terminal: menú Inicio → **Ubuntu**.

En las salidas de esta guía, el usuario se llama `ana`: en tu equipo sale el tuyo. Las fechas y horas de `ls -l` son las del momento en que se crea cada archivo.

Dos trucos que ahorran mucho: el **tabulador** completa nombres de órdenes, carpetas y archivos (escribe `cd ~/da` y pulsa **Tab**), y la **flecha arriba** recupera las órdenes anteriores.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **cada paso lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento**.

---

## Paso 1 · Dónde estás y qué hay

**Qué se consigue.** Saber en qué carpeta se está y moverse por el sistema de archivos, desde la raíz hasta la carpeta personal.

**Lo que hay que saber.**

- En Linux todo cuelga de una sola carpeta raíz, **`/`**; **`~`** es la carpeta personal (`/home/ana`).
- `pwd` dice en qué carpeta se está, `ls` lista lo que hay y `cd` cambia de carpeta: `cd ..` sube una y `cd` solo vuelve a la personal.
- Teoría: [apuntes, apartado 3 · El sistema de archivos](../apuntes.md#3-el-sistema-de-archivos) y [apartado 4 · Órdenes básicas](../apuntes.md#4-órdenes-básicas).

**Qué hay que hacer.**

```bash
pwd
ls -l /
cd /etc
pwd
ls -l hostname
cd ..
pwd
cd
pwd
```

| Orden | Qué hace |
|---|---|
| `pwd` | Dice en qué carpeta estás (*print working directory*). Al abrir el terminal, en tu carpeta personal |
| `ls -l /` | Lista la raíz, `/`, en formato largo (`-l`): una línea por archivo o carpeta, con sus datos |
| `cd /etc` | Entra en `/etc`, la carpeta de configuración del sistema. Es una **ruta absoluta**: empieza por `/` |
| `cd ..` | Sube a la carpeta de arriba. `..` es una **ruta relativa**: depende de dónde estés |
| `cd` | Sin nada más, vuelve a tu carpeta personal, `~` |

La salida de `ls -l /` empieza así (en tu equipo pueden cambiar los números y las fechas):

```
total 2732
lrwxrwxrwx   1 root root       7 Apr 20  2026 bin -> usr/bin
drwxr-xr-x   2 root root    4096 Apr 20  2026 boot
drwxr-xr-x  15 root root    3840 Nov 27 22:11 dev
drwxr-xr-x  91 root root    4096 Nov 27 22:11 etc
drwxr-xr-x   3 root root    4096 Nov  5 11:14 home
...
```

**Cómo se lee una línea de `ls -l`**, con la de `cd /etc` y `ls -l hostname`:

```
-rw-r--r-- 1 root root 6 Nov 27 22:11 hostname
```

| Parte | Valor | Qué es |
|---|---|---|
| 1er carácter | `-` | El tipo: `-` archivo, `d` carpeta (*directory*), `l` enlace (un acceso directo, como `bin -> usr/bin`) |
| Los 9 siguientes | `rw-r--r--` | Los permisos (se ven en la UD3 completa) |
| Usuario y grupo | `root root` | De quién es: `root` es el administrador |
| Tamaño | `6` | En bytes |
| Fecha y hora | `Nov 27 22:11` | La última modificación |
| Nombre | `hostname` | |

**Comprueba que…** las cuatro órdenes `pwd` muestran, por este orden:

```
/home/ana
/etc
/
/home/ana
```

---

## Paso 2 · La carpeta de prácticas: rutas absolutas y relativas

**Qué se consigue.** La carpeta de prácticas `~/dam/si/terminal`, con su estructura, y moverse por ella con rutas absolutas y relativas.

**Lo que hay que saber.**

- Una ruta que empieza por `/` es **absoluta** (desde la raíz); si no, es **relativa** a la carpeta en la que se está. `..` es la carpeta de arriba.
- `mkdir -p` crea también las carpetas intermedias que falten.
- Teoría: [apuntes, apartado 3 · El sistema de archivos](../apuntes.md#3-el-sistema-de-archivos) y [apartado 4 · Órdenes básicas](../apuntes.md#4-órdenes-básicas).

**Qué hay que hacer.**

```bash
mkdir -p ~/dam/si/terminal
cd ~/dam/si/terminal
pwd
mkdir -p proyecto/src proyecto/docs
touch proyecto/README.txt proyecto/src/Main.java
ls
ls -R
```

| Orden | Qué hace |
|---|---|
| `mkdir -p ~/dam/si/terminal` | Crea la carpeta y, con `-p`, también las intermedias que falten (`dam` y `si`). Sin `-p`, daría error porque `~/dam` no existe |
| `touch` | Crea archivos vacíos. Se le pueden dar varios a la vez |
| `ls -R` | Lista también lo que hay dentro de cada subcarpeta (`-R`, recursivo) |

**Comprueba que…** `pwd` dice `/home/ana/dam/si/terminal`, `ls` dice `proyecto` y `ls -R` muestra:

```
.:
proyecto

./proyecto:
README.txt  docs  src

./proyecto/docs:

./proyecto/src:
Main.java
```

Ahora muévete con los dos tipos de ruta:

```bash
cd proyecto/src
pwd
cd ../..
pwd
cd ~/dam/si/terminal/proyecto/docs
pwd
cd ~/dam/si/terminal
```

- `cd proyecto/src` es una ruta **relativa**: parte de la carpeta en la que estás.
- `cd ../..` sube dos carpetas.
- `cd ~/dam/si/terminal/proyecto/docs` es una ruta **absoluta**, aunque empiece por `~`: el terminal cambia `~` por `/home/ana` antes de ejecutarla, así que funciona estés donde estés.

**Comprueba que…** los tres `pwd` muestran:

```
/home/ana/dam/si/terminal/proyecto/src
/home/ana/dam/si/terminal
/home/ana/dam/si/terminal/proyecto/docs
```

Desde aquí, **todos los pasos se hacen dentro de `~/dam/si/terminal`**. Si en algún momento no sabes dónde estás, `pwd`; para volver, `cd ~/dam/si/terminal`.

---

## Paso 3 · Escribir en archivos: `>`, `>>` y `cat`

**Qué se consigue.** Escribir en archivos desde el terminal, sustituyendo o añadiendo, y ver su contenido.

**Lo que hay que saber.**

- `>` manda lo que sale de una orden a un archivo, **sustituyendo** lo que tuviera; `>>`, **añadiendo** al final.
- `cat` muestra el contenido de un archivo.
- Teoría: [apuntes, apartado 5 · Redirección y tuberías](../apuntes.md#5-redirección-y-tuberías).

**Qué hay que hacer.**

```bash
echo "Vigo" > ciudades.txt
echo "Ourense" >> ciudades.txt
echo "Lugo" >> ciudades.txt
cat ciudades.txt
```

`echo` escribe un texto; `>` manda lo que sale a un archivo (lo crea si no existe) y `>>` lo **añade al final**. `cat` muestra el archivo:

```
Vigo
Ourense
Lugo
```

Ahora, la diferencia entre los dos:

```bash
echo "primera" > prueba.txt
echo "segunda" > prueba.txt
cat prueba.txt
ls -l
```

**Comprueba que…** `cat prueba.txt` muestra solo `segunda` (el segundo `>` borró lo que había), y `ls -l` muestra los dos archivos y la carpeta:

```
total 12
-rw-r--r-- 1 ana ana   18 Nov 27 22:11 ciudades.txt
drwxr-xr-x 4 ana ana 4096 Nov 27 22:11 proyecto
-rw-r--r-- 1 ana ana    8 Nov 27 22:11 prueba.txt
```

`ciudades.txt` ocupa 18 bytes: las 15 letras de «Vigo», «Ourense» y «Lugo» más un salto de línea al final de cada una. `proyecto` empieza por `d`: es una carpeta.

---

## Paso 4 · Editar con `nano`

**Qué se consigue.** Editar un archivo con `nano`, el editor más sencillo del terminal.

**Lo que hay que saber.**

- `nano archivo` abre (o crea) el archivo. **Ctrl+O** e **Intro** guarda; **Ctrl+X** sale. Los atajos se ven abajo (`^` es Ctrl).
- Teoría: [Gestión de archivos, apartado 2 · Editar un archivo desde el terminal](../apuntes-gestion-de-archivos.md#2-editar-un-archivo-desde-el-terminal).

**Qué hay que hacer.**

```bash
nano ciudades.txt
```

`nano` abre el archivo en el terminal. Con las flechas, baja al final, detrás de `Lugo`, y escribe estas nueve líneas, una por línea (con **Intro** al final de cada una, también de la última):

```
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

Guarda con **Ctrl+O** e **Intro** (abajo pide confirmar el nombre) y sal con **Ctrl+X**. Los atajos están en las dos líneas de abajo: `^` es **Ctrl**.

`vigo` va en minúsculas a propósito: se usa en el paso siguiente.

**Comprueba que…** `cat ciudades.txt` muestra las 12 líneas:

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

**Si falla…**

- *Al salir, `nano` pregunta `Save modified buffer?`*: no se guardó. Pulsa **Y** (sí) e **Intro**.
- *Hay una línea en blanco de más al final*: se pulsó **Intro** dos veces. Vuelve a abrirlo y bórrala; si no, `wc -l` del paso 5 cuenta 13.

---

## Paso 5 · Ver y buscar dentro de los archivos

**Qué se consigue.** Ver, contar y buscar dentro de los archivos, y encadenar órdenes con tuberías.

**Lo que hay que saber.**

- `head` y `tail` muestran el principio y el final; `wc -l` cuenta las líneas; `grep` muestra las que contienen un texto.
- `sort` ordena y `uniq` quita las líneas repetidas seguidas: por eso va después de `sort`.
- `|` pasa lo que sale de una orden como entrada de la siguiente; `less` muestra un archivo largo página a página.
- Teoría: [Gestión de archivos, apartado 3 · Consultar y buscar dentro de los archivos](../apuntes-gestion-de-archivos.md#3-consultar-y-buscar-dentro-de-los-archivos).

**Qué hay que hacer.**

```bash
head -n 3 ciudades.txt
tail -n 3 ciudades.txt
wc -l ciudades.txt
grep Vigo ciudades.txt
grep -i vigo ciudades.txt
grep -c Vigo ciudades.txt
```

| Orden | Salida | Qué hace |
|---|---|---|
| `head -n 3 ciudades.txt` | `Vigo` `Ourense` `Lugo` | Las 3 primeras líneas (sin `-n`, 10) |
| `tail -n 3 ciudades.txt` | `Vigo` `Ferrol` `Ourense` | Las 3 últimas |
| `wc -l ciudades.txt` | `12 ciudades.txt` | Cuenta las líneas (*word count*, con `-l` de *lines*) |
| `grep Vigo ciudades.txt` | `Vigo` tres veces | Las líneas que contienen «Vigo»; distingue mayúsculas |
| `grep -i vigo ciudades.txt` | `Vigo`, `Vigo`, `vigo`, `Vigo` | Con `-i`, sin distinguir mayúsculas: cuatro líneas |
| `grep -c Vigo ciudades.txt` | `3` | Con `-c`, cuántas líneas coinciden |

Ahora, **tuberías**: lo que sale de una orden entra en la siguiente.

```bash
grep -i vigo ciudades.txt | wc -l
sort ciudades.txt | uniq
sort ciudades.txt | uniq | wc -l
sort ciudades.txt | uniq > distintas.txt
```

- `sort` ordena las líneas; `uniq` quita las repetidas **seguidas**, por eso va después de `sort`.
- La última orden no muestra nada: su salida va al archivo `distintas.txt`.

**Comprueba que…** `grep -i vigo ciudades.txt | wc -l` da `4`, `sort ciudades.txt | uniq | wc -l` da `8`, y `cat distintas.txt` muestra:

```
A Coruña
Ferrol
Lugo
Ourense
Pontevedra
Santiago
Vigo
vigo
```

`Vigo` y `vigo` salen las dos: para `uniq`, son líneas distintas.

Por último, un archivo largo con `less`:

```bash
less /etc/services
```

Es la lista de puertos de red del sistema. Muévete con las flechas y **Espacio**; escribe `/ssh` e **Intro** para buscar, `n` para ir a la siguiente coincidencia, y `q` para salir.

**Comprueba que…** buscando `/ssh` llegas a la línea `ssh  22/tcp  # SSH Remote Login Protocol`.

---

## Paso 6 · Copiar, mover, renombrar y borrar

**Qué se consigue.** Copiar, mover, renombrar y borrar archivos y carpetas.

**Lo que hay que saber.**

- `cp -r` copia una carpeta con todo lo que tiene dentro; sin `-r`, `cp` no copia carpetas.
- `mv` mueve **o renombra**; `rmdir` borra una carpeta solo si está vacía; `rm -r` la borra con todo su contenido, sin papelera.
- Teoría: [Gestión de archivos, apartado 1 · Copiar, mover y borrar carpetas](../apuntes-gestion-de-archivos.md#1-copiar-mover-y-borrar-carpetas).

**Qué hay que hacer.**

```bash
cp ciudades.txt proyecto/docs/
cp proyecto proyecto-copia
cp -r proyecto proyecto-copia
ls
```

El primer `cp` copia un archivo dentro de `proyecto/docs`. El segundo falla:

```
cp: -r not specified; omitting directory 'proyecto'
```

`cp` no copia carpetas sin `-r` (recursivo); el tercero sí. **Comprueba que…** `ls` muestra:

```
ciudades.txt  distintas.txt  proyecto  proyecto-copia  prueba.txt
```

`mv` mueve **y** renombra:

```bash
mv distintas.txt proyecto/docs/
mv proyecto-copia proyecto-viejo
ls
ls -R proyecto
```

- `mv distintas.txt proyecto/docs/`: el destino es una carpeta, así que lo **mueve** dentro.
- `mv proyecto-copia proyecto-viejo`: el destino no existe, así que la **renombra**.

**Comprueba que…** `ls` dice `ciudades.txt  proyecto  proyecto-viejo  prueba.txt` y `ls -R proyecto` muestra:

```
proyecto:
README.txt  docs  src

proyecto/docs:
ciudades.txt  distintas.txt

proyecto/src:
Main.java
```

Por último, borrar:

```bash
mkdir vacia
rmdir vacia
rmdir proyecto-viejo
ls proyecto-viejo
rm -r proyecto-viejo
rm prueba.txt
ls
```

- `rmdir` solo borra carpetas **vacías**: con `vacia` funciona; con `proyecto-viejo` falla con `rmdir: failed to remove 'proyecto-viejo': Directory not empty`.
- Antes de un `rm -r`, se mira con `ls` qué hay dentro: `rm -r` lo borra todo, sin preguntar y sin papelera.
- `rm` sin `-r` borra un archivo.

**Comprueba que…** el último `ls` dice:

```
ciudades.txt  proyecto
```

---

## Paso 7 · Comprimir una carpeta con `tar`

**Qué se consigue.** Una copia comprimida de una carpeta, y recuperarla.

**Lo que hay que saber.**

- `tar -czf copia.tar.gz carpeta` crea la copia comprimida; `tar -tzf` lista lo que hay dentro y `tar -xzf` lo extrae.
- Teoría: [Gestión de archivos, apartado 4 · Comprimir y hacer copias de seguridad](../apuntes-gestion-de-archivos.md#4-comprimir-y-hacer-copias-de-seguridad).

**Qué hay que hacer.**

```bash
tar -czf proyecto.tar.gz proyecto
ls -l
tar -tzf proyecto.tar.gz
```

| Opción | Qué indica |
|---|---|
| `-c` | **C**rear un archivo `tar`, que junta toda la carpeta en uno solo |
| `-z` | Comprimirlo con gzip (por eso la extensión `.tar.gz`) |
| `-f proyecto.tar.gz` | El nombre del archivo (*file*). Va siempre justo después de la `f` |
| `-t` | Lis**t**ar lo que hay dentro, sin extraerlo |

**Comprueba que…** `ls -l` muestra `proyecto.tar.gz`, de unos cientos de bytes, y `tar -tzf proyecto.tar.gz` lista:

```
proyecto/
proyecto/README.txt
proyecto/docs/
proyecto/docs/distintas.txt
proyecto/docs/ciudades.txt
proyecto/src/
proyecto/src/Main.java
```

Ahora, se recupera en otra carpeta, como se haría con una copia de seguridad:

```bash
mkdir restaurado
cd restaurado
tar -xzf ../proyecto.tar.gz
ls -R
cd ..
```

`-x` e**x**trae en la carpeta en la que estás; `../proyecto.tar.gz` es el archivo de la carpeta de arriba.

**Comprueba que…** `ls -R` muestra la misma estructura que el original:

```
.:
proyecto

./proyecto:
README.txt  docs  src

./proyecto/docs:
ciudades.txt  distintas.txt

./proyecto/src:
Main.java
```

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `mkdir` dice `No such file or directory` | Faltan carpetas intermedias: `mkdir -p` las crea (paso 2) |
| Al salir, `nano` pregunta `Save modified buffer?` | No se guardó. Pulsa **Y** (sí) e **Intro** (paso 4) |
| `wc -l` cuenta una línea de más | Hay una línea en blanco al final: ábrelo con `nano` y bórrala (paso 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| Se sabe decir en qué carpeta se está con `pwd` y leer una línea de `ls -l` (tipo, propietario, tamaño, nombre) |  |
| Se distingue una ruta absoluta de una relativa, y se sabe qué son `~` y `..` |  |
| `~/dam/si/terminal` está creada con `mkdir -p` y la estructura `proyecto/src` y `proyecto/docs` |  |
| Se sabe la diferencia entre `>` y `>>` |  |
| `ciudades.txt` está editado con `nano`, guardado con **Ctrl+O**, y se ha salido con **Ctrl+X** |  |
| Se usan `head`, `tail`, `wc -l`, `grep` (con `-i` y `-c`) y `less`, y se encadenan órdenes con `\|` |  |
| Se sabe copiar una carpeta (`cp -r`), mover y renombrar (`mv`) y borrar (`rm`, `rmdir`, `rm -r`), y por qué se mira con `ls` antes de `rm -r` |  |
| `proyecto` está comprimido con `tar -czf`, se ha listado su contenido y se ha recuperado en `restaurado` |  |

---

## Hazlo tú

Dos tareas cortas, sin pasos, en `~/dam/si/terminal` y solo con las órdenes de la práctica. Cada una lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### 1 · Un resumen sin escribirlo a mano

Crea la carpeta `informe` y, dentro, `resumen.txt` con tres datos de `ciudades.txt`, **sin escribir a mano ningún número ni ninguna ciudad**: en la primera línea, cuántas líneas tiene; en la segunda, en cuántas aparece «vigo», sin distinguir mayúsculas; y después, las tres primeras ciudades distintas en orden alfabético. Al final, comprime la carpeta en `informe.tar.gz`.

**Pista.** Cada dato sale de una orden de los pasos 5 y 7; la primera va con `>` y las demás con `>>`. `wc -l` con el nombre del archivo escribe también el nombre: si le llega el texto por una tubería, solo escribe el número.

**Comprueba que…** `cat informe/resumen.txt` y `tar -tzf informe.tar.gz` muestran:

```
12
4
A Coruña
Ferrol
Lugo
```

```
informe/
informe/resumen.txt
```

<details>
<summary>Solución</summary>

```bash
cd ~/dam/si/terminal
mkdir informe
cat ciudades.txt | wc -l > informe/resumen.txt
grep -ic vigo ciudades.txt >> informe/resumen.txt
sort ciudades.txt | uniq | head -n 3 >> informe/resumen.txt
cat informe/resumen.txt
tar -czf informe.tar.gz informe
tar -tzf informe.tar.gz
```

`grep -ic` junta las dos opciones del paso 5: `-i` (sin distinguir mayúsculas) y `-c` (contar). Si la primera orden llevara `>>` y `resumen.txt` ya existiera, el resumen se añadiría detrás del anterior; con `>`, empieza de cero.

</details>

### 2 · Sin moverse de `src`

Entra en `~/dam/si/terminal/proyecto/src` y, **sin usar `cd` otra vez**, copia `ciudades.txt` de `~/dam/si/terminal` a `proyecto/docs` con el nombre `ciudades-2.txt`, y mueve `README.txt` de `proyecto` a `proyecto/docs`. Usa solo rutas relativas.

**Pista.** Desde `src`, `..` es `proyecto` y `../..` es `terminal` (paso 2).

**Comprueba que…** sin salir de `src`, `pwd` dice `/home/ana/dam/si/terminal/proyecto/src` (con tu usuario), `ls ..` muestra `docs  src` y `ls ../docs` muestra:

```
README.txt  ciudades-2.txt  ciudades.txt  distintas.txt
```

<details>
<summary>Solución</summary>

```bash
cd ~/dam/si/terminal/proyecto/src
cp ../../ciudades.txt ../docs/ciudades-2.txt
mv ../README.txt ../docs/
pwd
ls ..
ls ../docs
```

En `cp`, el destino `../docs/ciudades-2.txt` no existe, así que la copia toma ese nombre; en `mv`, el destino `../docs/` es una carpeta, así que el archivo va dentro con su nombre (paso 6).

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno. Se pueden comprobar en una carpeta de pruebas, como `~/dam/si/terminal`.

**1.** ¿Qué muestra `cat x.txt` después de estas tres órdenes?

```bash
echo a > x.txt
echo b >> x.txt
echo c > x.txt
```

<details>
<summary>Solución</summary>

```
c
```

El segundo `>` sustituye todo lo que había (`a` y `b`) por `c` ([apuntes, apartado 5](../apuntes.md#5-redirección-y-tuberías)).

</details>

**2.** Desde `/home/ana/dam/si/terminal/proyecto/src`, ¿en qué carpeta se queda el terminal con `cd ../../..`?

<details>
<summary>Solución</summary>

En `/home/ana/dam/si`: cada `..` sube una carpeta, de `src` a `proyecto`, de `proyecto` a `terminal` y de `terminal` a `si`.

</details>

**3.** `c.txt` tiene cinco líneas: `Lugo`, `Vigo`, `Lugo`, `Ourense` y `Vigo`. ¿Qué dan `grep -c Vigo c.txt`, `uniq c.txt | wc -l` y `sort c.txt | uniq | wc -l`?

<details>
<summary>Solución</summary>

`2`, `5` y `3`. `uniq` solo quita las líneas repetidas **seguidas**, y en `c.txt` no hay ninguna seguida: por eso, sin `sort` delante, siguen siendo 5. Ordenadas, las repetidas quedan juntas y `uniq` deja las 3 distintas ([Gestión de archivos, apartado 3](../apuntes-gestion-de-archivos.md#3-consultar-y-buscar-dentro-de-los-archivos)).

</details>
