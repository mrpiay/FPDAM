# SI · A11 · Historia y tipos de sistemas informáticos

## Introducción
Antes de mirar por dentro el propio ordenador, conviene saber de dónde viene y qué otros sistemas informáticos hay. Esta actividad hace tres cosas, cada una en un documento: una **línea del tiempo** de los ordenadores, con sus generaciones y sus hitos; el recorrido de un programa muy corto por los **elementos funcionales** del modelo de Von Neumann, instrucción a instrucción, como lo hace la CPU (*Central Processing Unit*, unidad central de proceso); y la **clasificación** de los equipos que tienes en casa y en el aula.

El flujo es de lo general a lo concreto: **cómo se llegó al ordenador actual → cómo funciona por dentro cualquier ordenador → qué tipos de ordenador hay a tu alrededor**. En la actividad siguiente, [A12 · Hardware y software del equipo](A12-hardware-y-software-del-equipo.md), ese modelo se busca ya en tu propio equipo.

| Qué | Para qué |
|---|---|
| VS Code | Escribir el documento `sistemas.md`, en `C:\dam\si\sistemas-informaticos`. Se crea en el paso 0 |
| El terminal de Windows (PowerShell) | Preguntar a Windows de qué tipo es tu equipo (paso 3) |
| El navegador | Buscar el año de tu ordenador y de tu móvil (paso 1) y los datos de un supercomputador (paso 3) |

La guía está probada con **Windows 11** en inglés: los nombres de menús y botones van en inglés y, entre paréntesis, en español.

**En el libro:** Paraninfo, *Sistemas informáticos*, capítulo 1: 1.1.1 «Breve introducción histórica», 1.1.2 «Clasificación de los sistemas informáticos» y 1.1.3 «Arquitectura de un ordenador y elementos funcionales». McGraw-Hill, unidad 1 «Introducción a los sistemas informáticos»: «Elementos funcionales» y «Arquitectura». La orden de PowerShell del paso 3 no está en los libros.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **cada paso lo haces tú**, sabiendo **dónde** y **para qué**. El objetivo es que lo que hagas **cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **qué está pasando en cada momento**.

---

## Paso 0 · Preparar el documento

**Qué se consigue.** Un archivo `sistemas.md` con un apartado para cada paso, para rellenarlo en los siguientes.

**Lo que hay que saber.**

- Un **sistema informático** recibe datos, los procesa y da resultados; tiene una parte física, el hardware, y una lógica, el software ([apuntes, apartado 1 · El sistema informático](../apuntes.md#1-el-sistema-informático)).

**Qué hay que hacer.** Crea la carpeta `C:\dam\si\sistemas-informaticos`, ábrela en VS Code (*File > Open Folder…*) y crea dentro `sistemas.md` con este contenido:

```markdown
# Sistemas informáticos

## Línea del tiempo

| Año | Hito | Generación | Qué cambió |
|---|---|---|---|

## Un programa dentro de la CPU

## Tipos de sistemas informáticos

| Equipo | Tipo | Propósito | Para qué se usa |
|---|---|---|---|
```

**Comprueba que…** `sistemas.md` está abierto en VS Code, con los tres apartados y las dos tablas vacías.

---

## Paso 1 · La línea del tiempo

**Qué se consigue.** La tabla **Línea del tiempo**, con los hitos de la historia de los ordenadores ordenados por año, cada uno con su generación, y tu ordenador y tu móvil al final.

**Lo que hay que saber.**

- Las **generaciones** se cuentan por la pieza con la que se fabrica el procesador: **válvulas de vacío** (1ª), **transistor** (2ª), **circuito integrado** (3ª) y **microprocesador** (4ª, hasta hoy).
- Cada generación hizo los ordenadores más pequeños, más rápidos, más baratos y de menos consumo.
- Teoría: [apuntes, apartado 10 · Breve historia de los ordenadores](../apuntes.md#10-breve-historia-de-los-ordenadores).

**Qué hay que hacer.**

1. Rellena una fila de la tabla por cada uno de estos hitos, con su año, su generación (o «antes de la electrónica») y, en «Qué cambió», una frase con lo que aportó:

   - la ENIAC;
   - las tarjetas perforadas de Hollerith en un censo;
   - el modelo de Von Neumann;
   - el primer microprocesador, el Intel 4004;
   - la ley de Moore;
   - el IBM PC;
   - la primera versión de Linux;
   - el primer iPhone.

2. Busca en internet en qué año salió el **modelo de tu ordenador** (el fabricante y el modelo están en la etiqueta de debajo o detrás del equipo) y el **modelo de tu móvil** (en sus ajustes, **Información del teléfono** en Android o **General → Información** en un iPhone). Añade una fila para cada uno, con la generación 4ª.
3. Ordena todas las filas por año, de la más antigua a la más reciente.

**Comprueba que…**

- la tabla tiene diez filas ordenadas por año, y cada hito electrónico tiene su generación;
- sabes explicar qué pieza distingue a cada generación y por qué tu ordenador y tu móvil son de la 4ª.

---

## Paso 2 · Un programa dentro de la CPU

**Qué se consigue.** Seguir, instrucción a instrucción, un programa de cuatro instrucciones que suma dos números, y ver qué hace en cada momento cada elemento funcional del modelo de Von Neumann.

**Lo que hay que saber.**

- En el modelo de Von Neumann, el **programa y los datos están juntos en la memoria**. La CPU tiene la **unidad de control**, la **ALU** (*Arithmetic Logic Unit*, unidad aritmético-lógica) y los **registros**, y se comunica con la memoria por el **bus de direcciones** y el **bus de datos**.
- La CPU repite el **ciclo de instrucción**: **búsqueda** (el **contador de programa**, PC, dice dónde está la instrucción, que se copia en el **registro de instrucción**, RI, y el PC pasa a la siguiente), **decodificación** y **ejecución**.
- Teoría: [apuntes, apartado 12 · Cómo ejecuta un programa la CPU](../apuntes.md#12-cómo-ejecuta-un-programa-la-cpu), y las partes de la CPU, en el [apartado 2 · El procesador](../apuntes.md#2-el-procesador).

**Qué hay que hacer.**

1. Copia en el apartado **Un programa dentro de la CPU** el contenido de la memoria. Las direcciones 0 a 3 tienen el programa; la 10 y la 11, los datos; la 12 está vacía. `A` es un registro de la CPU:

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

   `CARGAR A, [10]` copia en `A` el dato de la dirección 10; `SUMAR A, [11]` suma a `A` el dato de la dirección 11; `GUARDAR A, [12]` copia `A` en la dirección 12.
2. Debajo, haz una tabla con una fila por instrucción, y rellénala siguiendo el ciclo de instrucción:

   ```markdown
   | Instrucción | PC al buscarla | RI | Qué hace en la ejecución | A después | PC después |
   |---|---|---|---|---|---|
   ```

   La primera fila queda así: PC al buscarla `0`, RI `CARGAR A, [10]`, «la unidad de control pide la dirección 10 por el bus de direcciones y el 7 llega por el bus de datos», A después `7`, PC después `1`.
3. Al final, escribe qué hay en la dirección 12 cuando la CPU llega a `PARAR`.

**Comprueba que…**

- la tabla tiene cuatro filas, el PC va de 0 a 4 y en la fila de `SUMAR` dice que la suma la hace la ALU;
- en la dirección 12 queda un `12`;
- sabes explicar dónde están el programa y los datos y para qué sirven el PC y el RI.

---

## Paso 3 · Clasificar los sistemas informáticos

**Qué se consigue.** La tabla **Tipos de sistemas informáticos**, con los equipos de casa y del aula clasificados por tipo y por propósito, y lo que dice Windows del tuyo.

**Lo que hay que saber.**

- **Por tamaño y uso:** supercomputador, mainframe, servidor, ordenador personal (sobremesa o portátil), dispositivo móvil y sistema embebido (un ordenador pequeño dentro de otro aparato).
- **Por propósito:** de **propósito general** (ejecuta cualquier programa que se le instale) o de **propósito específico** (hecho para una tarea).
- Teoría: [apuntes, apartado 11 · Tipos de sistemas informáticos](../apuntes.md#11-tipos-de-sistemas-informáticos).

**Qué hay que hacer.**

1. Pregunta a Windows de qué tipo es tu equipo. En el terminal (clic derecho en Inicio → **Terminal**):

   ```powershell
   Get-CimInstance Win32_ComputerSystem | Format-List Manufacturer, Model, PCSystemType
   ```

   **PCSystemType** es `1` en un sobremesa, `2` en un portátil, `3` en una estación de trabajo y `4` en un servidor. Añade tu ordenador como primera fila de la tabla, con el tipo que dice Windows.
2. Añade los equipos con procesador que haya en tu casa y en el aula, hasta tener al menos **ocho**: el móvil, el router, la televisión, la consola, la lavadora, el ordenador del aula… Para cada uno, escribe su tipo, su propósito (general o específico) y para qué se usa.
3. Añade dos filas más, de equipos que no se ven pero se usan a diario:
   - el **servidor** que guarda tus archivos de Teams;
   - el **supercomputador** MareNostrum, del Barcelona Supercomputing Center: busca en su web para qué se usa.

**Comprueba que…**

- la tabla tiene al menos diez equipos, con al menos un sistema embebido, un dispositivo móvil, un ordenador personal, un servidor y un supercomputador;
- el tipo de tu ordenador coincide con el **PCSystemType** de Windows;
- sabes explicar por qué el router es un sistema embebido y de propósito específico, y el móvil, de propósito general.

**Si falla…**

- *`PCSystemType` da `0`*: el fabricante no lo ha rellenado. Mira el equipo: si tiene batería y pantalla plegable es un portátil; si no, un sobremesa.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| No se encuentra el año de un modelo | Busca el modelo exacto con la palabra «lanzamiento» o *release date* (paso 1) |
| `PCSystemType` da `0` | El fabricante no lo ha rellenado: clasifica el equipo mirándolo (paso 3) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| La línea del tiempo tiene los hitos ordenados por año, con su generación, y se sabe qué pieza distingue a cada generación |  |
| El programa de cuatro instrucciones está seguido paso a paso, con el PC, el RI y el registro `A` de cada instrucción |  |
| Se sabe explicar el ciclo de instrucción (búsqueda, decodificación y ejecución) y qué elemento funcional hace cada cosa |  |
| Los equipos de casa y del aula están clasificados por tipo y por propósito |  |
| Se ha comprobado con PowerShell de qué tipo es el propio ordenador |  |

---

## Hazlo tú

Una tarea corta, sin pasos, para comprobar que se ha entendido la actividad. Lleva una pista y cómo se comprueba; la solución está en el desplegable, para mirarla después de hacerla.

### Tres equipos más

Añade a la tabla **Tipos de sistemas informáticos** estos tres equipos, con su tipo, su propósito y para qué se usa: un **cajero automático**, el sistema que controla los **frenos ABS** de un coche y los equipos con los que **un banco** procesa todos los pagos con tarjeta.

**Pista.** Fíjate en si hacen una sola tarea o muchas, y en cuántas operaciones tienen que atender a la vez ([apuntes, apartado 11](../apuntes.md#11-tipos-de-sistemas-informáticos)).

**Comprueba que…** cada uno tiene su tipo y su propósito, y sabes justificar los dos.

<details>
<summary>Solución</summary>

| Equipo | Tipo | Propósito | Para qué se usa |
|---|---|---|---|
| Cajero automático | Sistema embebido | Específico | Sacar dinero y consultar la cuenta: siempre las mismas tareas |
| Frenos ABS | Sistema embebido | Específico | Evitar que las ruedas se bloqueen al frenar: una sola tarea, dentro del coche |
| Los equipos del banco | Mainframe | General | Millones de pagos al día, sin pararse nunca |

El cajero tiene pantalla y teclado, pero no se le instalan programas nuevos: es un sistema embebido, como el ABS, aunque se vea más.

</details>

---

## Más práctica

Ejercicios para repasar, con la solución en el desplegable de cada uno.

**1.** ¿De qué generación es cada uno? Un ordenador con 18 000 válvulas; un ordenador con todos los componentes en placas de transistores sueltos; un portátil actual.

<details>
<summary>Solución</summary>

1ª (válvulas de vacío), 2ª (transistores) y 4ª (microprocesador) ([apuntes, apartado 10](../apuntes.md#10-breve-historia-de-los-ordenadores)).

</details>

**2.** La ley de Moore dice que los transistores de un chip se duplican cada dos años, más o menos. Si un chip tiene 1000 millones de transistores, ¿cuántos tendría, según esa ley, uno de seis años después?

<details>
<summary>Solución</summary>

Seis años son tres duplicaciones: 1000 × 2 × 2 × 2 = **8000 millones** de transistores.

</details>

**3.** En el paso 2, ¿qué valor tiene el PC justo después de buscar la instrucción `GUARDAR A, [12]`? ¿Por qué no espera a ejecutarla?

<details>
<summary>Solución</summary>

**3**. En la fase de búsqueda, en cuanto la instrucción se copia en el RI, el PC pasa a la siguiente dirección: así, al terminar la ejecución, ya apunta a la próxima instrucción ([apuntes, apartado 12](../apuntes.md#12-cómo-ejecuta-un-programa-la-cpu)).

</details>

**4.** ¿Qué tipo de sistema informático es cada uno? Un reloj inteligente; el ordenador que da las páginas web de un periódico; el ordenador de un ascensor.

<details>
<summary>Solución</summary>

Dispositivo móvil; servidor; sistema embebido.

</details>
