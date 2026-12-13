# SI · A25 · Mini servidor web

## Introducción
En la máquina virtual con Ubuntu se sirve una página web muy sencilla, y se abre desde el navegador de Windows, el equipo **anfitrión**. Para eso, la máquina virtual lleva **dos adaptadores de red**:

- el 1 en **NAT** (*Network Address Translation*, traducción de direcciones de red), para que Ubuntu salga a Internet;
- el 2 en **solo-anfitrión** (*host-only*), para que Windows pueda llegar a Ubuntu. Con NAT solo, no puede.

Sirve la máquina `ubuntu-arranque` de la práctica [A23 · Ubuntu Server en una máquina virtual](A23-ubuntu-server-en-una-maquina-virtual.md). No hay que instalar nada: Python 3 ya viene con Ubuntu. La página se guarda en `~/dam/si/web`.

Es la **UD2 · Sistemas operativos. Instalación**: la red de la máquina virtual y un servicio en marcha en el sistema instalado.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **cada paso lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento**.

**El objetivo es entender cada paso:** es lo que necesitas para responder el [cuestionario C2](../C2.md) y preparar los exámenes.

---

## Lo que necesitas

| Qué | Para qué | Pasos |
|---|---|---|
| **La máquina virtual `ubuntu-arranque`** | La de la práctica [A23 · Ubuntu Server en una máquina virtual](A23-ubuntu-server-en-una-maquina-virtual.md), con Ubuntu Server instalado. Trae Python 3, que hace de servidor web | 1 a 4 |
| **VirtualBox 7** | El hipervisor, el de la práctica Ubuntu Server en una máquina virtual: en él se añade el adaptador 2 | 1 |
| **Un terminal de Windows** (PowerShell o CMD) | `ping` e `ipconfig` desde el anfitrión | 2 |
| **El navegador de Windows** | Abrir la página que sirve Ubuntu | 4 |

La guía está probada con **VirtualBox 7.2** y **Windows 11**, los dos en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español.

## Qué se trabaja

| Qué | Pasos |
|---|---|
| Los dos adaptadores de red de la máquina: NAT para salir a Internet y solo-anfitrión para llegar desde Windows | 1 |
| La IP de cada tarjeta, con `ip -br addr`, y el adaptador 2 configurado con netplan | 2 |
| Un servidor web en un puerto de Ubuntu | 3 |
| La página abierta desde Windows: la IP, el puerto y el código de la respuesta | 4 |

**Los pasos se hacen en orden.**

---

## Paso 1 · Los adaptadores: NAT y solo-anfitrión

**Qué se consigue.** La máquina virtual con dos adaptadores de red: el 1 en NAT y el 2 en solo-anfitrión.

**Lo que hay que saber.**

- Con **NAT**, la máquina sale a Internet a través de Windows, pero queda «escondida» detrás de él: tiene una IP (*Internet Protocol*, la dirección en la red) privada (`10.0.2.15`) a la que Windows no puede llegar.
- La red **solo-anfitrión** es una red entre Windows y las máquinas virtuales, sin salida a Internet, en la que cada una tiene su propia IP y se ven entre sí.
- Con los dos adaptadores a la vez, Ubuntu sale a Internet por el 1 y Windows llega a Ubuntu por el 2.
- Teoría: [Las tarjetas de red con una máquina virtual, apartados 4 · NAT](../../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#4-nat), [5 · Host-only](../../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#5-host-only-adaptador-solo-anfitrión) y [6 · NAT y Host-only a la vez](../../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#6-nat-y-host-only-a-la-vez).

**Qué hay que hacer.**

1. Apaga la máquina virtual de Ubuntu.
2. En VirtualBox, abre **Settings → Network** (*Configuración → Red*) de esa máquina.
3. El **Adapter 1** (*Adaptador 1*) se queda como está, en **NAT**: es el que da a Ubuntu salida a Internet.
4. En la pestaña **Adapter 2** (*Adaptador 2*), marca **Enable Network Adapter** (*Habilitar adaptador de red*) y, en **Attached to** (*Conectado a*), elige **Host-only Adapter** (*Adaptador solo-anfitrión*). En **Name** (*Nombre*) aparece la red solo-anfitrión de VirtualBox (*VirtualBox Host-Only Ethernet Adapter*).
5. Pulsa **OK** (*Aceptar*) y arranca la máquina.

**Comprueba que…** en la pestaña **Details** (*Detalles*) de la máquina, el apartado **Network** (*Red*) muestra los dos adaptadores:

```
Adapter 1:   Intel PRO/1000 MT Desktop (NAT)
Adapter 2:   Intel PRO/1000 MT Desktop (Host-only Adapter, 'VirtualBox Host-Only Ethernet Adapter')
```

**Si falla…**

- *El campo **Name** (*Nombre*) del adaptador 2 está vacío*: falta la red solo-anfitrión. Créala en **File → Tools → Network Manager** (*Archivo → Herramientas → Administrador de red*), pestaña **Host-only Networks** (*Redes solo-anfitrión*), botón **Create** (*Crear*), y vuelve a elegirla.

---

## Paso 2 · La dirección IP de Ubuntu

**Qué se consigue.** El adaptador 2 de Ubuntu con su IP de la red solo-anfitrión, y Windows llegando a ella.

**Lo que hay que saber.**

- `ip addr` muestra las direcciones de cada interfaz de red; con `-br` (*brief*, breve), una línea por interfaz.
- En `192.168.56.101/24`, la IP es lo que va antes de la barra; `/24` es la máscara (los 24 primeros bits son la red) y no se escribe al conectarse.
- Ubuntu Server configuró al instalarse solo el adaptador que había entonces, el 1. El 2 se configura con **netplan**, la configuración de red de Ubuntu.
- En el archivo de netplan, la línea `dhcp4: true` pide la IP por DHCP (*Dynamic Host Configuration Protocol*, el protocolo que da la IP automáticamente), en IPv4 (la versión 4 de IP): en la red solo-anfitrión, la da VirtualBox.
- El archivo de netplan se escribe con `sudo tee archivo <<EOF … EOF`. `tee` escribe en un archivo lo que recibe (y además lo muestra por pantalla). Va con `sudo` porque el archivo es del sistema, de `/etc`; con `sudo echo … > archivo` no bastaría, porque la redirección `>` la hace la terminal con tu usuario y no lleva los permisos de `sudo` ([redirección, en la UD3, apartado 5](../../UD3-linux-introduccion/apuntes.md#5-redirección-y-tuberías)). `<<EOF` es el texto que se le pasa a `tee`: las líneas que siguen, hasta la línea `EOF`.
- Teoría: [Las tarjetas de red con una máquina virtual, apartado 2 · Dónde se mira cada cosa](../../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#2-dónde-se-mira-cada-cosa-con-un-ejemplo).

**Qué hay que hacer.**

1. En Ubuntu, mira las interfaces:

   ```bash
   ip -br addr
   ```

   ```
   lo               UNKNOWN        127.0.0.1/8 ::1/128
   enp0s3           UP             10.0.2.15/24 fe80::a00:27ff:fe4e:66a1/64
   enp0s8           DOWN
   ```

   | Interfaz | Qué es |
   |---|---|
   | `lo` | La interfaz de bucle (*loopback*): la propia máquina hablando consigo misma |
   | `enp0s3` | El adaptador 1, en NAT: `10.0.2.15` |
   | `enp0s8` | El adaptador 2, solo-anfitrión, todavía sin dirección |

2. Indica a Ubuntu que pida IP también por `enp0s8`, con un archivo de netplan:

   ```bash
   sudo tee /etc/netplan/60-hostonly.yaml <<EOF
   network:
     version: 2
     ethernets:
       enp0s8:
         dhcp4: true
   EOF
   sudo chmod 600 /etc/netplan/60-hostonly.yaml
   sudo netplan apply
   ```

   El archivo se queda, y la IP vuelve a asignarse en cada arranque.
3. Vuelve a mirar las interfaces con `ip -br addr`. Ahora `enp0s8` tiene su IP:

   ```
   enp0s8           UP             192.168.56.101/24 fe80::a00:27ff:fe12:3456/64
   ```

   **Esta es la IP a la que se conecta Windows.** En cada equipo puede acabar en otro número: usa la que salga en el tuyo.

**Comprueba que…**

- Windows llega a Ubuntu: en una terminal de Windows, `ping 192.168.56.101` (con tu IP) recibe respuesta;
- en Windows, `ipconfig` muestra el adaptador con `192.168.56.1` (según el equipo se llama *VirtualBox Host-Only Network* o *Ethernet 2*, *Ethernet 3*…; con `ipconfig /all`, su descripción es *VirtualBox Host-Only Ethernet Adapter*), sin puerta de enlace, y la tarjeta real con su IP de siempre;
- en Ubuntu, `ip route` tiene una sola línea `default via 10.0.2.2 dev enp0s3`: la salida a Internet es por el adaptador 1, el de NAT, y `ping -c 4 8.8.8.8` responde;
- desde Ubuntu, `ping -c 4 10.0.2.2` responde: es el router virtual de VirtualBox, la puerta de enlace del NAT;
- desde Windows, `ping 10.0.2.15` **no** responde: Windows no tiene ninguna tarjeta en la red `10.0.2.0/24` del NAT.

Desde Ubuntu, `ping -c 4 192.168.56.1` lo normal es que **no** responda, aunque la conexión exista: el cortafuegos de Windows no contesta a los `ping` que le llegan. La prueba fiable es la de Windows a Ubuntu ([Las tarjetas de red, apartado 5](../../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#5-host-only-adaptador-solo-anfitrión)).

---

## Paso 3 · La página y el servidor

**Qué se consigue.** Una página `index.html` en `~/dam/si/web`, servida por un servidor web en el puerto 8000.

**Lo que hay que saber.**

- La **IP** dice a qué máquina se llega; el **puerto**, a qué programa de esa máquina.
- Para pruebas se usan puertos altos, como el **8000**: los de debajo de 1024 solo los puede abrir `root`.
- Teoría: [apuntes de la UD2, «Los puertos: a qué programa se llega»](../apuntes.md#los-puertos-a-qué-programa-se-llega).

**Qué hay que hacer.** En Ubuntu:

```bash
mkdir -p ~/dam/si/web
cd ~/dam/si/web
echo "<meta charset='utf-8'><h1>Hola desde $(hostname)</h1><p>Servido desde la máquina virtual Ubuntu</p>" > index.html
python3 -m http.server 8000
```

| Orden | Qué hace |
|---|---|
| `mkdir -p ~/dam/si/web` y `cd ~/dam/si/web` | Crea la carpeta `web` (y las de encima que falten) y entra en ella |
| `echo "…" > index.html` | Escribe la página en el archivo `index.html`. `$(hostname)` se sustituye por el nombre de la máquina, para que se vea que la página viene de Ubuntu. `<meta charset='utf-8'>` le dice al navegador que el texto está en UTF-8 (*Unicode Transformation Format*): sin ella, la tilde de «máquina» puede salir estropeada |
| `python3 -m http.server 8000` | Arranca un servidor web que sirve los archivos de la carpeta actual en el puerto 8000. Cuando se pide la carpeta, entrega `index.html` |

El servidor queda en marcha mientras la terminal siga abierta. Se para con **Ctrl+C**.

**Comprueba que…** el servidor dice que está escuchando en el puerto 8000:

```
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
```

`0.0.0.0` quiere decir que atiende por todas las interfaces de la máquina, también por `enp0s8`.

---

## Paso 4 · Abrirla desde Windows

**Qué se consigue.** La página de Ubuntu abierta en el navegador de Windows.

**Lo que hay que saber.**

- La dirección lleva la IP de la máquina y el puerto, separados por dos puntos: `http://IP:puerto`.
- Cada petición que llega al servidor queda en su terminal, con la IP de quien la hace y un **código**: `200`, que se ha entregado la página.
- Teoría: [apuntes de la UD2, «Los puertos: a qué programa se llega»](../apuntes.md#los-puertos-a-qué-programa-se-llega).

**Qué hay que hacer.** En el navegador de Windows, abre:

```
http://192.168.56.101:8000
```

(con la IP de tu máquina). Sale la página «Hola desde …» con el nombre de tu Ubuntu.

**Comprueba que…** en la terminal de Ubuntu aparece una línea por cada petición, con la IP de Windows en la red solo-anfitrión (`192.168.56.1`) y el código `200` (todo bien):

```
192.168.56.1 - - [27/Nov/2026 10:15:02] "GET / HTTP/1.1" 200 -
```

---

## Si algo falla

| Qué pasa | Qué mirar |
|---|---|
| `ping` no responde | Que el adaptador 2 esté en **solo-anfitrión** y que la IP sea la de `enp0s8`, no la `10.0.2.15` |
| `ping` responde, pero la página no carga | Que el servidor siga en marcha en Ubuntu y que la dirección lleve `:8000` al final |
| Sigue sin cargar | El cortafuegos de Ubuntu: `sudo ufw status`. Si sale `active`, abre el puerto con `sudo ufw allow 8000` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| La máquina tiene el adaptador 1 en NAT y el 2 en solo-anfitrión, y se sabe para qué sirve cada uno |  |
| `ip -br addr` muestra la IP de `enp0s8` en la red `192.168.56.x` |  |
| `ping` desde Windows a esa IP recibe respuesta |  |
| La página de `~/dam/si/web` se abre en el navegador de Windows, en el puerto 8000 |  |
| Se sabe qué indican la IP y el puerto de una dirección, y por qué se usa el 8000 y no el 80 |  |
| Se sabe leer en la terminal del servidor la IP de quien pide y el código de la respuesta |  |

---

## Hazlo tú

Dos tareas cortas, sin pasos, para comprobar que se ha entendido la práctica. Cada una lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### 1 · Otra página en el puerto 8080

Sirve desde una carpeta nueva, `~/dam/si/web2`, otra página con el título «Puerto 8080», en el puerto **8080**, y ábrela desde el navegador de Windows.

**Pista.** El servidor del paso 3 ocupa la terminal: se para antes con **Ctrl+C**. El puerto es el número del final de la orden, y en el navegador va detrás de los dos puntos.

**Comprueba que…**

- `http://192.168.56.101:8080` (con tu IP) muestra «Puerto 8080», y en la terminal de Ubuntu sale su línea con el código `200`;
- `http://192.168.56.101:8000` ya no carga: en ese puerto no hay ningún programa escuchando.

<details>
<summary>Solución</summary>

```bash
mkdir -p ~/dam/si/web2
cd ~/dam/si/web2
echo "<h1>Puerto 8080</h1><p>Otra web en $(hostname)</p>" > index.html
python3 -m http.server 8080
```

En el navegador de Windows, `http://192.168.56.101:8080`. En la terminal:

```
192.168.56.1 - - [27/Nov/2026 10:20:41] "GET / HTTP/1.1" 200 -
```

Es la misma máquina, con la misma IP: lo que cambia es el puerto, que dice a qué programa se llega. Si el cortafuegos está activo (`sudo ufw status`), el puerto nuevo también hay que abrirlo: `sudo ufw allow 8080`.

</details>

### 2 · Una página que no existe

Con el servidor del 8080 en marcha, pide desde Windows una página que no está en la carpeta, `nada.html`, y mira qué responde el servidor.

**Pista.** El nombre de la página va en la dirección, detrás del puerto y de una `/`.

**Comprueba que…** el navegador muestra una página de error con `Error code: 404`, y en la terminal de Ubuntu la línea de esa petición termina en `404`, no en `200`.

<details>
<summary>Solución</summary>

En el navegador, `http://192.168.56.101:8080/nada.html`. Sale:

```
Error response
Error code: 404
Message: File not found.
```

y en la terminal de Ubuntu, dos líneas:

```
192.168.56.1 - - [27/Nov/2026 10:21:05] code 404, message File not found
192.168.56.1 - - [27/Nov/2026 10:21:05] "GET /nada.html HTTP/1.1" 404 -
```

El código de la respuesta dice cómo ha ido la petición: `200`, que se ha entregado la página; `404`, que no existe. El servidor sirve los archivos de la carpeta en la que se arrancó, y en `~/dam/si/web2` solo está `index.html`.

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** En `http://192.168.56.101:8080/notas.html`, ¿qué parte dice a qué máquina se llega, cuál a qué programa y cuál qué archivo se pide?

<details>
<summary>Solución</summary>

`192.168.56.101`, la IP, dice la máquina; `8080`, el puerto, el programa (el servidor web); y `/notas.html`, el archivo que se pide.

</details>

**2.** Con la máquina solo en NAT, ¿se podría abrir la página desde Windows? ¿Y con la máquina solo en solo-anfitrión, podría Ubuntu instalar paquetes con `apt`?

<details>
<summary>Solución</summary>

No en los dos casos. Con NAT solo, Windows no llega a la máquina: su router está dentro de VirtualBox. Con solo-anfitrión solo, la máquina no tiene salida a Internet, y `apt` necesita descargar los paquetes ([Las tarjetas de red, apartado 6](../../UD1-hardware-y-software/apuntes-tarjetas-de-red.md#6-nat-y-host-only-a-la-vez)).

</details>

**3.** Con un usuario normal, `python3 -m http.server 80` falla. ¿Qué dice el error y por qué?

<details>
<summary>Solución</summary>

`PermissionError: [Errno 13] Permission denied`: en Linux, los puertos por debajo de 1024 solo los puede abrir `root`.

</details>
