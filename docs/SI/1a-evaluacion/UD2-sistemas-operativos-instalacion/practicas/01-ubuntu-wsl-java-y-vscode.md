# SI · Práctica guiada · Ubuntu, WSL, Java y VS Code

## Introducción

**El entorno de desarrollo para el módulo de Programación**

Para empezar a programar en Java hace falta un entorno de desarrollo con tres piezas, instaladas en este orden:

1. **WSL (*Windows Subsystem for Linux*, el subsistema de Windows para Linux) con Ubuntu:** un Linux dentro de Windows, donde viven tus proyectos y tu terminal.
2. **JDK** (*Java Development Kit*, el kit de desarrollo de Java): las herramientas de Java (`javac` y `java`), instaladas dentro de Ubuntu.
3. **VS Code:** el editor, instalado en Windows y conectado a Ubuntu con la extensión WSL.

Al final, escribes el código en VS Code y compilas y ejecutas desde su terminal, que es un terminal de Ubuntu.

Se trabaja con VS Code y el terminal, y no con un IDE (*Integrated Development Environment*, entorno de desarrollo: Eclipse, IntelliJ IDEA, NetBeans), para ver qué hace cada paso.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **cada paso lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento**.

## Paso 1 · WSL: Linux dentro de Windows

**Qué se consigue.** Ubuntu 24.04 instalado dentro de Windows, con WSL2, y actualizado.

**Lo que hay que saber.**

- WSL (*Windows Subsystem for Linux*) ejecuta un Linux de verdad dentro de Windows, sin máquina virtual aparte ni arranque dual. Ubuntu tiene su propio terminal (bash), sus propios programas y sus propios archivos.
- Requisitos: Windows 10 versión 2004 o superior (build 19041 o superior) o Windows 11, con la virtualización activada.
- `sudo` ejecuta una orden como administrador; `apt` instala y actualiza programas desde los repositorios de Ubuntu.
- Teoría: [apuntes de la UD3, apartado 1 · Usuario normal y administrador](../../UD3-linux-introduccion/apuntes.md#1-usuario-normal-y-administrador-sudo) y [apartado 2 · Instalar programas](../../UD3-linux-introduccion/apuntes.md#2-instalar-programas-apt).

**Qué hay que hacer.**

1. Abre PowerShell como administrador: escribe *PowerShell* en el menú Inicio, clic derecho > **Ejecutar como administrador** y acepta el aviso de Windows.
2. Ejecuta:

   ```powershell
   wsl --install -d Ubuntu-24.04
   ```

   `-d Ubuntu-24.04` elige la versión de Ubuntu: así la versión es la misma para todos, y con ella Java 21.

3. Reinicia el ordenador. Al volver, a veces Ubuntu se abre solo para terminar la instalación: si es así, sigue con el paso 4 en esa ventana.
4. Abre **Ubuntu** desde el menú Inicio. La primera vez te pide un nombre de usuario y una contraseña de Linux. Son independientes de los de Windows, y la contraseña es la que te pedirá `sudo`. Al escribirla no se ve nada en pantalla: es normal.
5. Actualiza los paquetes de Ubuntu:

   ```bash
   sudo apt update && sudo apt upgrade
   ```

   Si pregunta `Do you want to continue? [Y/n]`, pulsa Intro para aceptar.

`sudo` pide tu contraseña de Linux. `&&` ejecuta la segunda orden solo si la primera ha ido bien.

**WSL2 y VirtualBox.** Con WSL2 activo, VirtualBox funciona sobre la virtualización de Windows (Hyper-V) y las máquinas virtuales van más lentas. Es normal: siguen funcionando igual.

**Dónde guardar tus proyectos**

- Guárdalos en tu carpeta personal de Linux, `~`, por ejemplo en `~/dam/prog`, y no en `/mnt/c` (el disco C: de Windows), donde todo va más lento. Qué son `~` y `/mnt/c`: [apuntes de la UD3, apartado 3](../../UD3-linux-introduccion/apuntes.md#3-el-sistema-de-archivos).
- Desde el Explorador de Windows puedes ver tus archivos de Linux en **Linux > Ubuntu**, en el panel izquierdo, o escribiendo `explorer.exe .` en el terminal de Ubuntu.

**Comprueba que…**

- en PowerShell, `wsl --list --verbose` muestra `Ubuntu-24.04` con `VERSION 2`:

  ```
    NAME            STATE           VERSION
  * Ubuntu-24.04    Running         2
  ```

- Ubuntu se abre desde el menú Inicio con tu usuario de Linux, y `sudo apt update && sudo apt upgrade` termina sin errores.

## Paso 2 · JDK: las herramientas para programar en Java

**Qué se consigue.** El JDK de Java 21 instalado en Ubuntu, con `zip` y `unzip`.

**Lo que hay que saber.**

- El JDK (*Java Development Kit*, kit de desarrollo de Java) trae `javac`, el compilador, y `java`, que ejecuta lo compilado.
- El JRE (*Java Runtime Environment*, entorno de ejecución de Java) es solo la parte que ejecuta programas ya compilados (`java`), sin el compilador. El JDK incluye el JRE: por eso, si `java -version` funciona y `javac -version` no, solo está instalado el JRE.
- Se instala con `apt`, como cualquier programa de Ubuntu: es un **paquete** del repositorio, con sus dependencias.
- Teoría: [apuntes de la UD3, apartado 2 · Instalar programas](../../UD3-linux-introduccion/apuntes.md#2-instalar-programas-apt).

**Qué hay que hacer.** En el terminal de Ubuntu, no en PowerShell:

```bash
sudo apt update
sudo apt install openjdk-21-jdk zip unzip
```

- `openjdk-21-jdk` instala el JDK de Java 21, una versión de soporte largo, LTS (*Long Term Support*).
- `zip` y `unzip` no son parte de Java, pero los necesitarás para entregar los proyectos.

Si `apt install` pregunta `[Y/n]`, pulsa **Intro** para aceptar.

**Comprueba que…** las dos órdenes muestran la versión 21: `javac 21.0.x` y `openjdk version "21.0.x"`.

```bash
javac -version
java -version
```

## Paso 3 · VS Code: el editor, conectado a Linux

**Qué se consigue.** VS Code instalado en Windows y conectado a Ubuntu, con su terminal de Ubuntu.

**Lo que hay que saber.**

- VS Code (*Visual Studio Code*) es un editor de código gratuito de Microsoft. Se instala en Windows, y con la extensión WSL edita los archivos de Ubuntu y abre un terminal de Ubuntu dentro del propio editor.
- Es una **aplicación de Windows** que trabaja sobre los archivos de otro sistema, Ubuntu: por eso necesita la extensión que los conecta.
- Es **software de programación**: sirve para crear programas ([apuntes de la UD1, apartado 7 · El software](../../UD1-hardware-y-software/apuntes.md#7-el-software)).

**Qué hay que hacer.**

**Instalación**

1. Descarga VS Code para Windows desde [code.visualstudio.com](https://code.visualstudio.com) e instálalo en Windows, no dentro de Ubuntu.
2. Durante la instalación, deja marcada la opción **Add to PATH**. Es la que permite abrir VS Code con `code` desde el terminal de Ubuntu.
3. En VS Code, abre Extensiones (**Ctrl+Shift+X**) e instala **WSL**, de Microsoft (`ms-vscode-remote.remote-wsl`).

**Uso desde Linux**

1. Abre el terminal de Ubuntu y entra en la carpeta del proyecto:

   ```bash
   mkdir -p ~/dam/prog/hola-java
   cd ~/dam/prog/hola-java
   code .
   ```

2. La primera vez, VS Code descarga lo que necesita dentro de Ubuntu (el servidor de VS Code). Tarda unos segundos.
3. Abajo a la izquierda debe aparecer **WSL: Ubuntu-24.04**. Si no aparece, estás editando como si fueran archivos de Windows: cierra y vuelve a abrir con `code .` desde Ubuntu.
4. Abre el terminal integrado con **Terminal > New Terminal** (en español, **Terminal > Nuevo terminal**) o **Ctrl+ñ** (en teclado inglés, ``Ctrl+` ``). Es un bash de Ubuntu: desde ahí compilas con `javac` y ejecutas con `java`.

**Extensiones**

Con la conexión WSL, la mayoría de las extensiones se instalan dentro de Ubuntu. En la vista de Extensiones salen en dos grupos: **Local - Installed** (Windows) y **WSL: Ubuntu-24.04**. Si una extensión sale atenuada, pulsa **Install in WSL: Ubuntu-24.04**.

> **Nota:** mientras aprendes, conviene no instalar extensiones que escriben código por ti (autocompletado, asistentes) ni que marcan los errores mientras escribes. Así te encuentras los errores al compilar, lees lo que dice `javac` y aprendes de cada fallo.

**Comprueba que…**

- abajo a la izquierda de VS Code pone **WSL: Ubuntu-24.04**;
- en **Extensiones**, la extensión **WSL** sale en **Local - Installed**.

## Paso 4 · El terminal

**Qué se consigue.** Moverse por las carpetas de Ubuntu desde el terminal de VS Code.

**Lo que hay que saber.**

- `~` es la carpeta personal de Linux (`/home/tu-usuario`); los proyectos van dentro, en `~/dam/prog`.
- Las órdenes básicas (`ls`, `cd`, `mkdir`, `touch`, `cat`, `mv`, `rm`, `less`…) están en los [apuntes de la UD3, apartado 4](../../UD3-linux-introduccion/apuntes.md#4-órdenes-básicas), y la redirección (`>`, `>>`) y las tuberías (`|`), en el [apartado 5](../../UD3-linux-introduccion/apuntes.md#5-redirección-y-tuberías).

**Qué hay que hacer.** No hay que instalar nada más. En el terminal de VS Code, abierto en `~/dam/prog/hola-java`:

```bash
pwd
cd ..
ls
cd hola-java
```

**Comprueba que…** el primer `pwd` dice `/home/ana/dam/prog/hola-java` (con tu usuario) y `ls`, desde `~/dam/prog`, muestra la carpeta `hola-java`.

---

## Si algo falla

| Qué pasa | Qué hacer |
| --- | --- |
| `wsl --install` se queda parado en 0.0 % | Cancela con **Ctrl+C** y ejecuta `wsl --install --web-download -d Ubuntu-24.04` |
| `wsl --list --verbose` muestra Ubuntu con `VERSION 1` | En PowerShell: `wsl --set-version Ubuntu-24.04 2` |
| `javac` dice `command not found` | Falta el JDK: `sudo apt install openjdk-21-jdk` |
| `E: Unable to locate package openjdk-21-jdk` | Falta actualizar la lista: `sudo apt update` y repite la instalación |
| `code .` dice `command not found` | Cierra el terminal de Ubuntu y ábrelo de nuevo después de instalar VS Code. Si sigue, en PowerShell `wsl --shutdown` y vuelve a abrir Ubuntu |
| `wsl --install` da el error `0x80370102` | La virtualización está desactivada: actívala en la BIOS/UEFI (BIOS: *Basic Input/Output System*, sistema básico de entrada y salida) (Intel VT-x [*Virtualization Technology*], AMD-V o SVM [*Secure Virtual Machine*]) y repite |
| Abajo a la izquierda de VS Code no pone **WSL: Ubuntu-24.04** | Cierra VS Code y vuelve a abrirlo con `code .` desde el terminal de Ubuntu |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `wsl --list --verbose` muestra `Ubuntu-24.04` con `VERSION 2` |  |
| Ubuntu está actualizado con `sudo apt update && sudo apt upgrade` |  |
| `javac -version` y `java -version` muestran la versión 21 |  |
| VS Code se abre con `code .` desde Ubuntu y pone **WSL: Ubuntu-24.04** abajo a la izquierda |  |
| Se sabe guardar los proyectos en `~/dam/prog`, y no en `/mnt/c`, y verlos desde el Explorador de Windows |  |

---

## Hazlo tú

Una tarea corta, sin pasos, para comprobar que el entorno funciona entero. Lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### Un primer programa en el entorno

Crea en Ubuntu la carpeta `~/dam/prog/prueba-java`, ábrela en VS Code conectado a WSL y escribe en ella `Hola.java`, un programa que muestre una frase con tu nombre. Compílalo y ejecútalo desde el terminal de VS Code. Después, abre esa carpeta en el Explorador de Windows y localiza los dos archivos.

**Pista.** La carpeta y VS Code, como en «Uso desde Linux» del paso 3. `javac` compila el `.java` y crea un `.class`; `java` ejecuta la clase, sin escribir la extensión. El Explorador se abre desde el terminal, con lo que dice «Dónde guardar tus proyectos».

**Comprueba que…**

- abajo a la izquierda de VS Code pone **WSL: Ubuntu-24.04**;
- en el terminal de VS Code, `ls` muestra `Hola.class` y `Hola.java`, y `java Hola` escribe tu frase;
- el Explorador de Windows muestra la carpeta `prueba-java` de Ubuntu, con los dos archivos.

<details>
<summary>Solución</summary>

En el terminal de Ubuntu:

```bash
mkdir -p ~/dam/prog/prueba-java
cd ~/dam/prog/prueba-java
code .
```

En VS Code, **File > New File…** (*Archivo > Nuevo archivo…*), `Hola.java`:

```java
public class Hola {
    public static void main(String[] args) {
        System.out.println("Hola, soy Ana y programo en Ubuntu");
    }
}
```

En el terminal de VS Code (**Ctrl+ñ**):

```bash
javac Hola.java
ls
java Hola
explorer.exe .
```

```
Hola.class  Hola.java
Hola, soy Ana y programo en Ubuntu
```

El nombre del archivo tiene que ser el de la clase (`Hola`), con mayúscula. `explorer.exe .` abre en Windows la carpeta en la que está el terminal, dentro de **Linux > Ubuntu**.

</details>

---

## Más práctica

Ejercicios cortos para conocer mejor el entorno. Cada uno tiene la solución en un desplegable, para mirarla después de hacerlo.

### Qué Ubuntu y qué Java hay instalados

En el terminal de Ubuntu, averigua qué versión de Ubuntu tiene WSL y en qué carpeta está el `javac` que se ejecuta.

<details>
<summary>Solución</summary>

```bash
cat /etc/os-release
which javac
readlink -f "$(which javac)"
```

`/etc/os-release` es el archivo con el nombre y la versión del sistema: sale `PRETTY_NAME="Ubuntu 24.04…"`. `which` dice qué archivo se ejecuta al escribir una orden: `/usr/bin/javac`. Ese archivo es un enlace, y `readlink -f` muestra a dónde lleva: `/usr/lib/jvm/java-21-openjdk-amd64/bin/javac`, la carpeta en la que `apt` instaló el JDK.

</details>

### Tus archivos de Linux, desde Windows

Crea en Ubuntu el archivo `~/dam/prog/nota.txt` con una línea de texto. Después, desde PowerShell, muestra su contenido sin abrir Ubuntu.

<details>
<summary>Solución</summary>

En el terminal de Ubuntu:

```bash
mkdir -p ~/dam/prog
echo "Escrito desde Ubuntu" > ~/dam/prog/nota.txt
```

En PowerShell:

```powershell
wsl --exec cat /home/ana/dam/prog/nota.txt
```

Con tu usuario en lugar de `ana`. `wsl --exec` ejecuta una orden de Linux desde Windows y devuelve lo que sale: `Escrito desde Ubuntu`. El mismo archivo se ve en el Explorador de Windows, en **Linux > Ubuntu-24.04 > home >** tu usuario **> dam > prog**.

</details>
