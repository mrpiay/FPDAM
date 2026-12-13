# SI · UD1 · Ampliación: las tarjetas de red con una máquina virtual

Al comparar la red del equipo real con la de la máquina virtual (paso 5 de la práctica [A23 · Ubuntu Server en una máquina virtual](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md), de la UD2), `ipconfig` y Ubuntu muestran MAC (*Media Access Control*, la dirección física de la tarjeta) e IP (*Internet Protocol*, la dirección en la red) distintas. Es lo esperado: los apartados 1 y 2 explican qué es cada dato y dónde se mira. Los apartados 3 a 7 explican los **modos de red** de VirtualBox, para la práctica [A25 · Mini servidor web](../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md) de la UD2, que usa NAT (*Network Address Translation*, traducción de direcciones de red) y Host-only. Continúa el [apartado 5 de los apuntes de la UD1](apuntes-el-equipo-por-dentro.md#5-tarjetas-de-expansión) (la tarjeta de red y la MAC).

---

## 1. Dos equipos, dos tarjetas

Con la máquina virtual encendida hay **dos ordenadores**, y cada uno tiene su tarjeta de red:

- **El anfitrión** (*host*): el equipo real, con Windows, y su tarjeta de verdad, la Wi-Fi o la Ethernet de la placa.
- **El invitado** (*guest*): la máquina virtual, con Ubuntu, y una tarjeta **inventada por VirtualBox**, que se presenta como una Intel `82540EM`.

De cada tarjeta interesan dos datos:

| Dato | Qué es | ¿Cambia? |
|---|---|---|
| **MAC** | El número que identifica a la tarjeta: 48 bits, escritos como 12 cifras hexadecimales | No: es de la tarjeta, esté donde esté |
| **IP** | La dirección que la red da a esa tarjeta para comunicarse | Sí: depende de la red a la que se conecte |

Como son dos tarjetas distintas, hay **dos MAC distintas** y **dos IP distintas**.

## 2. Dónde se mira cada cosa, con un ejemplo

| Dónde | Qué se ve | De qué tarjeta |
|---|---|---|
| `ipconfig /all`, en el terminal de Windows | La MAC (*Dirección física*) y la IP de cada adaptador | De las tarjetas **del equipo real** |
| VirtualBox: **Settings → Network → Adapter 1 → Advanced → MAC Address** (*Configuración → Red → Adaptador 1 → Avanzadas → Dirección MAC*) | La MAC que VirtualBox **ha dado** a la tarjeta de la máquina | De la tarjeta **de la máquina virtual** |
| `ip -br link` (MAC) e `ip -br addr` (IP), en el terminal de Ubuntu | La MAC y la IP que Ubuntu **ve** en su tarjeta | De la tarjeta **de la máquina virtual** |

**En Windows, `ipconfig /all`:**

```
Adaptador de LAN inalámbrica Wi-Fi:
   Descripción . . . . . . : Intel(R) Wi-Fi 6 AX201
   Dirección física. . . . : A4-5E-60-12-34-56      ← MAC de la tarjeta real
   Dirección IPv4. . . . . : 192.168.1.35           ← IP del equipo real en la red del aula o de casa
```

**En VirtualBox, Adapter 1 → Advanced:**

```
MAC Address: 080027A1B2C3                           ← MAC que VirtualBox dio a la tarjeta de la máquina
```

**En Ubuntu:**

```
$ ip -br link
lo       UNKNOWN  00:00:00:00:00:00
enp0s3   UP       08:00:27:a1:b2:c3                 ← la misma MAC que en VirtualBox

$ ip -br addr
lo       UNKNOWN  127.0.0.1/8
enp0s3   UP       10.0.2.15/24                      ← IP de la máquina virtual
```

- **VirtualBox y `ip -br link` coinciden**: miran la misma tarjeta. `080027A1B2C3` y `08:00:27:a1:b2:c3` son el mismo número, escrito de otra forma (Windows lo escribiría con guiones: `08-00-27-A1-B2-C3`).
- **`ipconfig` y la máquina virtual no coinciden**: son tarjetas distintas.
- Los **tres primeros bytes** de una MAC identifican al **fabricante**: `08:00:27` es VirtualBox; `A4-5E-60`, el de la tarjeta real.
- `lo` (*loopback*) no es una tarjeta: es la conexión del equipo consigo mismo, siempre con `127.0.0.1`. Se ignora.

## 3. Los modos de red: qué hay en el otro extremo

Para que dos dispositivos se comuniquen hace falta una conexión entre ellos, como un cable, y una conexión tiene **un dispositivo de red en cada extremo**. La tarjeta del invitado es siempre uno de los dos. Lo que se elige en VirtualBox, en **Settings → Network → Adapter 1 → Attached to** (*Configuración → Red → Adaptador 1 → Conectado a*), es el **modo de red**: **qué dispositivo hay en el otro extremo**. De eso depende la IP que recibe la máquina y con quién se puede comunicar. Una máquina puede tener hasta cuatro tarjetas (Adapter 1 a 4); la de la práctica [A23 · Ubuntu Server en una máquina virtual](../UD2-sistemas-operativos-instalacion/actividades/A23-ubuntu-server-en-una-maquina-virtual.md) tiene una, y la práctica Mini servidor web le añade la segunda.

El modo solo se puede cambiar con la máquina **apagada** (`sudo poweroff`). Para ver cómo está la red en cada modo se usan estas órdenes:

| Orden | Dónde | Qué muestra o hace |
|---|---|---|
| `ip -br addr` | Ubuntu | La IP de cada tarjeta |
| `ip route` | Ubuntu | La **tabla de rutas**: a qué red pertenece la tarjeta (`10.0.2.0/24 …`) y por dónde salen los paquetes que van a otras redes. La línea `default via …` es la **puerta de enlace** |
| `ping -c 4 <IP>` | Ubuntu | Envía 4 paquetes a esa IP y espera respuesta. Si llegan (`64 bytes from …`), hay comunicación; si no, `100% packet loss` |
| `ipconfig` y `ping <IP>` | Windows (CMD o PowerShell) | Las IP de las tarjetas de Windows, y lo mismo que `ping` en Ubuntu |

Las IP de los ejemplos son las de este documento: la de Windows cambia de un equipo a otro, pero las de VirtualBox (`10.0.2.x` y `192.168.56.x`) salen casi siempre iguales.

## 4. NAT

NAT (*Network Address Translation*, traducción de direcciones de red) es el modo de la máquina de la práctica Ubuntu Server en una máquina virtual, como se vio al instalarla («[La red de la máquina: NAT](../UD2-sistemas-operativos-instalacion/apuntes.md#la-red-de-la-máquina-nat)», en los apuntes de la UD2).

- **El otro extremo** es un **router virtual que crea VirtualBox**, con la IP `10.0.2.2`. Le da a la máquina la IP `10.0.2.15` y la saca a Internet por la tarjeta real de Windows, como a cualquier otro programa.
- Ese router **está dentro del programa VirtualBox**: Windows no lo ve ni tiene ninguna tarjeta en esa red. Por eso **la máquina tiene Internet, pero desde Windows no se llega a ella**.
- Cada máquina en NAT tiene su propio router, aislado: dos máquinas en NAT no se ven entre sí.
- **Para qué se usa:** lo habitual, una máquina que solo necesita Internet (instalar paquetes, navegar).

Así se ve en Ubuntu:

```
$ ip -br addr
lo       UNKNOWN  127.0.0.1/8 ::1/128
enp0s3   UP       10.0.2.15/24 …
$ ip route
default via 10.0.2.2 dev enp0s3 proto dhcp …
10.0.2.0/24 dev enp0s3 proto kernel scope link src 10.0.2.15 …
```

Desde Ubuntu, `ping -c 4 10.0.2.2` responde (es el router de VirtualBox), y `ping -c 4 8.8.8.8` también (es un servidor de Internet, el DNS, *Domain Name System*, de Google). Desde Windows, `ping 10.0.2.15` **no responde**. Estas comprobaciones están en el [paso 2 de la actividad A25](../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md#paso-2--la-dirección-ip-de-ubuntu).

**Comprueba que lo entiendes.** Contesta antes de abrir las respuestas:

1. ¿Cuál es la IP de Windows, y cuál la de Ubuntu?
2. ¿Cuál es la puerta de enlace de Ubuntu, y qué es en realidad?
3. ¿Qué quiere decir `10.0.2.0/24` en la salida de `ip route`?
4. ¿Por qué Ubuntu llega a `8.8.8.8`, y Windows no llega a Ubuntu?

<details>
<summary>Respuestas</summary>

1. Windows, la de su tarjeta real: `192.168.1.35` en el ejemplo. Ubuntu, `10.0.2.15`. Son de redes distintas.
2. `10.0.2.2`, la de la línea `default via`. Es el router virtual de VirtualBox, que está dentro del programa: por él sale todo lo que Ubuntu envía fuera de su red.
3. Es **la red** a la que pertenece la tarjeta de Ubuntu: todas las IP que empiezan por `10.0.2.` (`/24` quiere decir que los tres primeros números son los de la red). No es la IP de ningún equipo.
4. Ubuntu envía todo lo que no es de su red a su puerta de enlace, el router de VirtualBox, que lo saca a Internet por la tarjeta real de Windows. Windows, en cambio, no tiene ninguna tarjeta en la red `10.0.2.0/24`: el router NAT no es una tarjeta de Windows, sino una parte del programa VirtualBox.

</details>

## 5. Host-only (adaptador solo anfitrión)

- **El otro extremo** es el **adaptador *VirtualBox Host-Only*** de Windows, con la IP `192.168.56.1` (en `ipconfig` puede salir con ese nombre o como *Ethernet 2*, *Ethernet 3*…; `ipconfig /all` muestra su descripción, *VirtualBox Host-Only Ethernet Adapter*): una tarjeta de red virtual que el instalador de VirtualBox añade a Windows. La máquina recibe una IP de esa red, por ejemplo `192.168.56.101`.
- **Windows y la máquina se comunican**, porque cada uno tiene su tarjeta en la misma red. Pero **no hay Internet**: la conexión acaba en Windows, y la máquina no tiene puerta de enlace. Una máquina con su única tarjeta en Host-only no tiene línea `default via` en `ip route`, y `ping -c 4 8.8.8.8` da `Network is unreachable` (la red no se puede alcanzar): Ubuntu no sabe por dónde enviar lo que no es de su red.
- Las máquinas que estén en Host-only se ven entre sí.
- **Para qué se usa:** entrar en la máquina desde Windows (un terminal remoto, una web que se sirve dentro) sin exponerla al resto de la red.

**El adaptador Host-Only en `ipconfig`.** Sale **siempre** en `ipconfig`, desde que se instala VirtualBox, esté la máquina en el modo que esté:

```
Adaptador de Ethernet VirtualBox Host-Only Network:
   Dirección física. . . . : 0A-00-27-00-00-0B
   Dirección IPv4. . . . . : 192.168.56.1
```

Por el nombre parece la tarjeta de la máquina virtual, pero **no lo es**: es la punta de Windows del cable de la red solo anfitrión. Con una tarjeta de la máquina en Host-only, al otro extremo está la máquina; con la máquina solo en NAT, **no hay nadie al otro extremo** y ese adaptador no interviene.

**El cortafuegos de Windows.** Desde Ubuntu, `ping -c 4 192.168.56.1` lo normal es que **no responda**, aunque la conexión exista: el cortafuegos de Windows no contesta a los `ping` que le llegan, y suele tratar el adaptador Host-Only como una red pública. No es un fallo: la prueba fiable es el `ping` desde Windows a la IP de Ubuntu.

**Comprueba que lo entiendes.** Contesta antes de abrir las respuestas:

1. ¿Cuál es la IP del adaptador Host-Only de Windows, y cuál la de Ubuntu?
2. ¿Cuál es la red, y por qué las dos IP están en ella?
3. ¿Por qué Ubuntu no tiene Internet si su única tarjeta está en Host-only?
4. Si `ping 192.168.56.1` desde Ubuntu no responde, ¿quiere decir que Ubuntu y Windows no están conectados?

<details>
<summary>Respuestas</summary>

1. Windows, `192.168.56.1`, en su adaptador *VirtualBox Host-Only*. Ubuntu, `192.168.56.101`. La tarjeta real de Windows sigue con su IP de siempre.
2. `192.168.56.0/24`: todas las IP que empiezan por `192.168.56.`. Las dos tarjetas son los dos extremos de la misma conexión, la red solo anfitrión, y por eso están en la misma red y se comunican directamente.
3. Porque la conexión acaba en el adaptador Host-Only de Windows, y no hay puerta de enlace: `ip route` no tiene línea `default via`. Para Ubuntu, fuera de `192.168.56.0/24` no hay nada.
4. No. El `ping` de Windows a Ubuntu responde, así que la conexión funciona. Lo que pasa es que el cortafuegos de Windows no contesta a los `ping`.

</details>

## 6. NAT y Host-only a la vez

Con **dos tarjetas** en la máquina, una en NAT y otra en Host-only, se tienen las dos cosas: Internet por la primera y comunicación con Windows por la segunda. Es la configuración de la práctica [A25 · Mini servidor web](../UD2-sistemas-operativos-instalacion/actividades/A25-mini-servidor-web.md) (pasos 1 y 2). Cada tarjeta tiene su otro extremo, y cada uno está en una parte distinta del anfitrión:

```
   WINDOWS (el sistema)               VIRTUALBOX (el programa)          INVITADO (Ubuntu)

 tarjeta real (Wi-Fi) 192.168.1.35 ◄── sale por ella, como
   └── Internet                        cualquier programa
                                      router NAT 10.0.2.2  ◄─────────►  tarjeta 1 (NAT)        10.0.2.15

 adaptador Host-Only 192.168.56.1 ◄──────────────────────────────────►  tarjeta 2 (Host-only)  192.168.56.101
   (sale en ipconfig)                 (VirtualBox solo instaló
                                       este adaptador)
```

- En Ubuntu, `ip -br addr` muestra **dos tarjetas**: `enp0s3` con `10.0.2.15` y `enp0s8` con `192.168.56.101`.
- `ping -c 4 8.8.8.8` desde Ubuntu responde: sale por la tarjeta NAT, la única con `default via` en `ip route`.
- `ping 192.168.56.101` desde Windows responde: llega por la tarjeta Host-only.

## 7. Los modos, de un vistazo

VirtualBox tiene más modos de red. Las prácticas usan NAT y Host-only; los otros dos, en una línea:

| Modo | Otro extremo | IP de la máquina | Internet | Windows → máquina | Entre máquinas | Otros equipos de la red → máquina |
|---|---|---|---|---|---|---|
| **NAT** | Router de VirtualBox, `10.0.2.2` | `10.0.2.15` | Sí | No | No | No |
| **Host-only** | Adaptador Host-Only de Windows, `192.168.56.1` | `192.168.56.101` | No | Sí | Sí | No |
| **Adaptador puente** (*Bridged Adapter*): la máquina, como un equipo más de la red real | Router de la red real (el del aula o el de casa) | De la red real, como la de Windows | Sí | Sí | Sí | **Sí** |
| **Red interna** (*Internal Network*): una red solo entre máquinas virtuales | Las otras máquinas con el mismo nombre de red | La que se ponga a mano | No | No | Sí | No |

**Para terminar, explica con tus palabras** por qué la misma máquina tiene una IP en su tarjeta NAT y otra distinta en su tarjeta Host-only. (Pista: ¿quién está en el otro extremo en cada modo, y quién le da la IP?)

---

## En resumen

- `ipconfig` muestra la red **del equipo real**. La red **de la máquina** se mira en **VirtualBox** y con **`ip -br link` / `ip -br addr` en Ubuntu**, y esos dos sí coinciden.
- Cada conexión tiene **un dispositivo de red en cada extremo**. Uno es la tarjeta del invitado; el **modo de red** decide cuál es el otro, y con él la IP de la máquina y con quién se comunica.
- **NAT:** el otro extremo es el router de VirtualBox, que está dentro del programa y Windows no ve. La máquina sale a Internet, pero desde Windows no se llega a ella.
- **Host-only:** el otro extremo es el adaptador *VirtualBox Host-Only*, que es de Windows y sale en `ipconfig`. Se comunican entre ellos, pero no hay Internet.
- **Las dos cosas a la vez:** dos tarjetas, una en NAT y otra en Host-only.
- **Adaptador puente** y **red interna**: los otros dos modos, en la tabla del apartado 7.
- Para ver cómo está la red: `ip -br addr` e `ip route` en Ubuntu, `ipconfig` en Windows, y `ping` en los dos sentidos.
