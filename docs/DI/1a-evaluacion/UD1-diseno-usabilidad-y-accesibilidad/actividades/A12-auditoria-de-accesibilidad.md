# DI · A12 · Una auditoría de accesibilidad

## Introducción

Una aplicación es **accesible** cuando la puede usar cualquier persona, también quien ve poco, quien no puede usar el ratón o quien usa un **lector de pantalla**, un programa que lee en voz alta lo que hay en la pantalla. La referencia para comprobarlo son las **WCAG 2.2** (*Web Content Accessibility Guidelines*, pautas de accesibilidad para el contenido web), del W3C (*World Wide Web Consortium*): una lista de criterios numerados, cada uno con su nivel (A, AA o AAA).

En esta actividad se hace una **auditoría** pequeña de una aplicación real, **Notepad++** (la de la [A11](A11-heuristicas-de-nielsen.md); si no está instalada, se descarga gratis de [notepad-plus-plus.org](https://notepad-plus-plus.org/downloads/)). Se comprueban tres cosas, cada una con su herramienta: el **contraste** de los textos, el uso **solo con el teclado** y los **nombres** que oye quien usa un lector de pantalla.

El flujo, de principio a fin:

```text
los criterios que se van a comprobar, y a quién protegen
        │
        ├──Color Contrast + comprobador de WebAIM──→ el contraste de tres textos
        ├──solo el teclado──→ si se llega a todo y se ve el foco
        └──Live Inspect + Narrador──→ el nombre de cada control
                  │
                  └──→ el informe: cada problema con su criterio, a quién afecta y cómo se corrige
```

Son cinco pasos: los criterios, el contraste, el teclado, los nombres y el informe. Todo se escribe en `C:\dam\di\a12\auditoria.md`.

## Paso 1 · Los criterios y a quién protegen

**Qué se consigue.** `auditoria.md` con la lista de criterios de WCAG 2.2 que se van a comprobar, y quién sufre la barrera que evita cada uno.

**Lo que hay que saber.**

- Las WCAG tienen cuatro principios: la información tiene que ser **perceptible**, la interfaz **operable**, el contenido **comprensible** y el código **robusto**. El nivel que se suele exigir es el **AA**, que incluye todos los criterios de nivel A. [UD1, apartado 3](../apuntes.md#3-accesibilidad).
- Las discapacidades se suelen agrupar en **visuales**, **auditivas**, **motrices** y **cognitivas**, y cada criterio protege sobre todo a uno de esos grupos. [UD1, apartado 8](../apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22).
- En Europa, las WCAG se exigen a través de la norma EN 301 549, y en España, a las webs y aplicaciones del sector público, con el Real Decreto 1112/2018. [UD1, apartado 4](../apuntes.md#4-estándares).

**Qué hay que hacer.** Crea la carpeta `C:\dam\di\a12` y, dentro, `auditoria.md`. Copia esta tabla y rellena la columna «A quién protege» con el tipo de discapacidad y una persona concreta (por ejemplo, «visual: una persona con baja visión que trabaja con mucha luz»):

| Criterio de WCAG 2.2 | Nivel | Qué pide | A quién protege | Se comprueba en |
|---|---|---|---|---|
| 1.4.3 Contraste mínimo | AA | Texto normal con al menos 4,5:1 con su fondo; texto grande, 3:1 | | Paso 2 |
| 2.1.1 Teclado | A | Todo se puede hacer con el teclado | | Paso 3 |
| 2.1.2 Sin trampas para el foco del teclado | A | Con el teclado se puede salir de cualquier control | | Paso 3 |
| 2.4.7 Foco visible | AA | Siempre se ve qué control tiene el foco | | Paso 3 |
| 1.1.1 Contenido no textual | A | Lo que no es texto (un icono) tiene un texto que dice qué es | | Paso 4 |
| 4.1.2 Nombre, función, valor | A | Cada control da al lector de pantalla su nombre y qué es | | Paso 4 |

**Comprueba que…** la tabla tiene los seis criterios y cada uno, en «A quién protege», un tipo de discapacidad y una persona concreta.

## Paso 2 · El contraste

**Qué se consigue.** El contraste de tres textos de Notepad++ con su fondo, medido, y si cumple o no el nivel AA.

**Lo que hay que saber.**

- El **contraste** es la relación entre lo claro de dos colores: va de 1:1 (dos colores iguales) a 21:1 (negro sobre blanco). El nivel AA pide **4,5:1** al texto normal y **3:1** al texto grande (desde 18 puntos, unos 24 píxeles, o 14 puntos en negrita). [UD1, apartado 3](../apuntes.md#3-accesibilidad) y [apartado 8](../apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22).
- **Accessibility Insights for Windows**, de Microsoft, tiene la herramienta **Color Contrast**: con un cuentagotas se elige el color del texto y el del fondo, y da el contraste. [Accessibility Insights for Windows, paso a paso](../apuntes-prototipos-y-auditoria.md#6-accessibility-insights-for-windows-paso-a-paso).
- El [comprobador de contraste de WebAIM](https://webaim.org/resources/contrastchecker/) da el mismo cálculo a partir de los dos colores en hexadecimal (`#RRGGBB`), y sirve para confirmar la medida.

**Qué hay que hacer.**

1. Descarga Accessibility Insights for Windows de [accessibilityinsights.io](https://accessibilityinsights.io/downloads/) (la versión para Windows) e instálalo.
2. Abre Notepad++ con un archivo de varias líneas (el `prueba.txt` de la A11 o uno nuevo) y, después, Accessibility Insights for Windows.
3. En **Color Contrast**, mide estos tres pares de colores: el texto del archivo sobre su fondo; los **números de línea** del margen izquierdo sobre su fondo; y el texto de la **barra de estado** (abajo) sobre su fondo.
4. Pasa uno de los tres pares, con los dos colores en hexadecimal, al comprobador de WebAIM, para confirmar la medida.
5. Apunta los resultados en `auditoria.md`:

   | Texto | Color del texto | Color del fondo | Contraste | ¿Cumple el AA (4,5:1)? |
   |---|---|---|---|---|
   | Texto del archivo | | | | |
   | Números de línea | | | | |
   | Barra de estado | | | | |

**Comprueba que…** las tres filas tienen los dos colores en hexadecimal y el contraste con dos decimales, el «¿Cumple?» es «Sí» solo si el contraste es 4,5:1 o más, y el par confirmado en WebAIM da la misma cifra que Color Contrast (o una que se diferencia en menos de 0,1).

## Paso 3 · Solo con el teclado

**Qué se consigue.** Lo que pasa al usar Notepad++ sin tocar el ratón: a qué se llega, en qué orden y si se ve siempre dónde está el foco.

**Lo que hay que saber.**

- El **foco** es el control que recibe lo que se teclea. `Tab` lo pasa al siguiente control y `Mayús + Tab` al anterior; `Alt` abre la barra de menús y las flechas se mueven por ella; `Esc` cierra un diálogo; `Intro` pulsa el botón elegido y `Espacio` marca una casilla. [UD1, apartado 3](../apuntes.md#3-accesibilidad).
- Hay tres barreras típicas: algo a lo que **no se llega** (incumple 2.1.1), un control del que **no se sale** con el teclado, una **trampa** (incumple 2.1.2), y un foco que **no se ve** (incumple 2.4.7). [Auditoría de accesibilidad](../apuntes-prototipos-y-auditoria.md#2-auditoría-de-accesibilidad).

**Qué hay que hacer.** Sin tocar el ratón, haz en Notepad++ estas tareas y apunta cada una en `auditoria.md`:

| Tarea con el teclado | ¿Se consigue? | Teclas usadas | ¿Se ve siempre el foco? | Qué ha pasado |
|---|---|---|---|---|
| K1 · Abrir el menú *Buscar* y elegir *Reemplazar…* | | | | |
| K2 · En el diálogo de reemplazar, recorrer todos los controles con `Tab` hasta volver al primero | | | | |
| K3 · Marcar la casilla de coincidir mayúsculas y minúsculas y cerrar el diálogo | | | | |
| K4 · Abrir *Configuración → Preferencias…*, cambiar de sección en la lista de la izquierda y cerrar sin cambiar nada | | | | |
| K5 · Usar un botón de la barra de herramientas sin el ratón | | | | |

**Comprueba que…** las cinco tareas tienen las teclas concretas usadas (`Alt`, flechas, `Tab`…), la columna del foco dice «Sí» o «No» en cada una y, en las que no se consiguen, «Qué ha pasado» dice dónde se ha atascado.

## Paso 4 · Los nombres para el lector de pantalla

**Qué se consigue.** El nombre que da Notepad++ a cinco controles, visto con Live Inspect y oído con el Narrador.

**Lo que hay que saber.**

- Un **lector de pantalla** no ve la pantalla: lee el **nombre accesible** de cada control y su tipo («Reemplazar, botón»). Si un botón solo tiene un icono y no tiene nombre, quien lo usa oye «botón» y no sabe qué hace (incumple 1.1.1 y 4.1.2). [UD1, apartado 3](../apuntes.md#3-accesibilidad).
- En Accessibility Insights for Windows, **Live Inspect** marca el control que hay bajo el ratón y enseña sus propiedades; la importante es **Name**, el nombre accesible. [Accessibility Insights for Windows, paso a paso](../apuntes-prototipos-y-auditoria.md#6-accessibility-insights-for-windows-paso-a-paso).
- El **Narrador** es el lector de pantalla que trae Windows. Se enciende y se apaga con `Windows + Ctrl + Intro`.

**Qué hay que hacer.**

1. Con Notepad++ y Accessibility Insights for Windows abiertos, entra en **Live Inspect** y pasa el ratón por encima de tres botones de la barra de herramientas (por ejemplo, el de guardar, el de buscar y el de ampliar), del área de texto y de la barra de estado. Apunta la propiedad **Name** de cada uno.
2. Abre el diálogo de reemplazar (`Ctrl + H`), enciende el Narrador con `Windows + Ctrl + Intro` y recorre el diálogo con `Tab`. Escucha qué dice en cada control y apaga el Narrador con la misma combinación.
3. Apunta los resultados en `auditoria.md`:

   | Control | Name en Live Inspect | Lo que dice el Narrador | ¿Dice qué es y qué hace? |
   |---|---|---|---|
   | Botón de la barra: … | | — | |
   | Botón de la barra: … | | — | |
   | Botón de la barra: … | | — | |
   | Área de texto | | — | |
   | Barra de estado | | — | |
   | Diálogo de reemplazar: el campo de buscar | — | | |
   | Diálogo de reemplazar: el botón de reemplazar | — | | |

**Comprueba que…** cada fila tiene el nombre copiado tal como sale (o «vacío» si no tiene) y un «Sí» o «No» en la última columna, y que el Narrador está apagado al terminar.

**Si falla…** si el Narrador no se apaga con `Windows + Ctrl + Intro`, se cierra desde su propia ventana, que se abre al encenderlo, o desde *Configuración → Accesibilidad → Narrador*.

## Paso 5 · El informe

**Qué se consigue.** La lista de problemas de accesibilidad de Notepad++, cada uno con el criterio que incumple, cómo se ha detectado, a quién afecta y cómo se corregiría.

**Lo que hay que saber.**

- Cada problema de una auditoría se describe con **qué ocurre**, **cómo se ha detectado**, **a quién afecta** y **cómo se corrige**. [Auditoría de accesibilidad](../apuntes-prototipos-y-auditoria.md#2-auditoría-de-accesibilidad).
- Una herramienta automática no lo detecta todo: un nombre puede existir y no decir nada útil («button1»), y eso solo se ve leyéndolo.

**Qué hay que hacer.** Con lo apuntado en los pasos 2, 3 y 4, añade esta tabla a `auditoria.md`, con un problema en cada fila, y debajo una frase que diga cuál es el más grave y por qué:

| Nº | Qué ocurre | Cómo se ha detectado | Criterio de WCAG 2.2 | A quién afecta | Cómo se corrige |
|---|---|---|---|---|---|
| AC1 | | | | | |

**Comprueba que…** cada «No» de los pasos 2, 3 y 4 tiene su fila; cada fila dice el criterio por su número y nombre (por ejemplo, «1.4.3 Contraste mínimo»), cómo se ha detectado (Color Contrast, teclado, Live Inspect o Narrador) y una corrección concreta (un color nuevo con su contraste, un nombre accesible escrito entre comillas); y debajo hay una frase que elige el problema más grave.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| Color Contrast da una cifra distinta de WebAIM | El cuentagotas ha cogido un píxel del borde de la letra, de un color intermedio | Amplía con `Ctrl` + rueda del ratón en Notepad++ y vuelve a elegir el color en el centro de una letra gruesa |
| Live Inspect no marca nada al pasar el ratón | No está en modo Live Inspect o la ventana no está delante | Elige **Live Inspect** en Accessibility Insights y pon Notepad++ delante |
| El Narrador sigue hablando al terminar el paso 4 | Sigue encendido hasta que se apaga | `Windows + Ctrl + Intro` lo apaga |
| En el paso 3 se ha usado el ratón «sin querer» | La costumbre | Vuelve a empezar la tarea con las manos solo en el teclado |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\a12\auditoria.md` existe y tiene las cinco tablas |
| 2 | La tabla de criterios tiene los seis, cada uno con a quién protege |
| 3 | Los tres contrastes tienen sus colores en hexadecimal y su cifra, y uno está confirmado en WebAIM |
| 4 | Las cinco tareas con el teclado tienen sus teclas y si se ve el foco |
| 5 | Los siete controles tienen su nombre, de Live Inspect o del Narrador |
| 6 | Cada «No» de los pasos 2 a 4 es un problema del informe, con su criterio, a quién afecta y su corrección |

## Hazlo tú

Con el comprobador de WebAIM, calcula el contraste del texto blanco (`#ffffff`) sobre estos dos azules y di si cada uno sirve para el texto de un botón de 16 píxeles y para un título de 24 píxeles: `#2196f3` y `#1976d2`.

<details>
<summary>Solución</summary>

| Fondo | Contraste con blanco | Botón de 16 px (texto normal, 4,5:1) | Título de 24 px (texto grande, 3:1) |
|---|---|---|---|
| `#2196f3` | 3,12:1 | No | Sí |
| `#1976d2` | 4,60:1 | Sí, por poco | Sí |

Un mismo color puede servir para un título y no para el texto de un botón: el texto grande (desde 18 puntos, unos 24 píxeles) solo necesita 3:1 ([UD1, apartado 8](../apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22)). Para que el botón cumpla con holgura, se baja el brillo del azul sin cambiar su matiz ([El color y la tipografía](../apuntes-prototipos-y-auditoria.md#7-el-color-y-la-tipografía)).

</details>

## Más práctica

Un formulario de alta tiene esto. Di qué criterio de WCAG 2.2 incumple cada punto y cómo se corrige:

1. Los campos no tienen etiqueta: solo un texto gris dentro («Nombre», «Correo») que desaparece al escribir.
2. Si el correo está mal escrito, el borde del campo se pone rojo, sin ningún texto.
3. El botón de enviar es un icono de avión de papel, sin texto.
4. El texto de ayuda es `#9e9e9e` sobre blanco.
5. El enlace «¿Has olvidado la contraseña?» es un texto de 10 × 12 píxeles, pegado a otro enlace.

<details>
<summary>Solución</summary>

| Punto | Criterio que incumple | Corrección |
|---|---|---|
| 1 | 3.3.2 Etiquetas o instrucciones (A): al escribir, desaparece lo que pide el campo | Una etiqueta visible encima de cada campo, unida a él |
| 2 | 1.4.1 Uso del color (A) y 3.3.1 Identificación de errores (A): el error se indica solo con el color y sin palabras | Un texto junto al campo: «El correo tiene que tener una @», y un icono de error |
| 3 | 1.1.1 Contenido no textual (A) y 4.1.2 Nombre, función, valor (A): el lector de pantalla no sabe qué hace | El texto «Enviar» junto al icono, o al menos un nombre accesible «Enviar» |
| 4 | 1.4.3 Contraste mínimo (AA): da 2,68:1, por debajo de 4,5:1 | Un gris más oscuro, como `#616161`, que da 6,19:1 sobre blanco |
| 5 | 2.5.8 Tamaño del objetivo (AA): menos de 24 × 24 píxeles y sin espacio alrededor | Un objetivo de al menos 24 × 24 píxeles, separado del otro enlace |

Los criterios y sus niveles, en [UD1, apartado 8](../apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22).

</details>

## Para ampliar

- **Las pautas completas**, en inglés: [WCAG 2.2](https://www.w3.org/TR/WCAG22/), del W3C. Un resumen en español: [Sumario de WCAG 2](https://www.w3.org/WAI/standards-guidelines/wcag/es).
- **El Narrador**, en la ayuda de Microsoft: [Guía completa del Narrador](https://support.microsoft.com/es-es/windows/gu%C3%ADa-completa-del-narrador-e4397a0d-ef4f-b386-d8ae-c172f109bdb1).
- **En el libro:** Síntesis, *Desarrollo de interfaces*, cap. 7, apartado 7.3 «Accesibilidad» (el consorcio W3C y los tipos de discapacidad).
