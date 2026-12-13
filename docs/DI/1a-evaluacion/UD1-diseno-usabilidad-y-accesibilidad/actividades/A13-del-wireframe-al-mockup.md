# DI · A13 · Del wireframe al mockup y al prototipo, en Penpot

## Introducción

Antes de programar una interfaz se dibuja, porque cambiar un dibujo es mucho más barato que cambiar código. Se hace por fases, cada una más parecida a la aplicación final:

- el **wireframe**, la estructura de cada pantalla, con cajas y textos en grises;
- el **mockup**, el mismo dibujo con su aspecto final: color, tipografía e iconos;
- el **prototipo**, el mockup con las pantallas unidas, que ya se puede usar haciendo clic.

En esta actividad se dibujan las tres fases de **Biblio**, una aplicación de escritorio pequeña para buscar un libro en la biblioteca del centro y reservarlo, con **Penpot**: una herramienta de diseño gratuita que funciona en el navegador. Tiene tres pantallas, **Buscar**, **Ficha** y **Reserva hecha**, y tres estados: la búsqueda **vacía** antes de empezar, **cargando** mientras busca y un **error** al reservar.

El flujo, de principio a fin:

```text
página «Wireframe»: Buscar, Ficha, Reserva hecha (grises)
        │
        └──copiar a la página «Mockup»──→ + color, tipografía, iconos
                  │
                  └──+ estados (vacío, cargando, error)──→ 6 tableros
                            │
                            └──interacciones + View mode + Share──→ el enlace del prototipo
```

Son siete pasos: la cuenta y el archivo, el wireframe, el color, la tipografía, los iconos, los estados y el prototipo. Las decisiones (colores, tamaños, créditos de los iconos y el enlace) se apuntan en `C:\dam\di\a13\biblio-diseno.md`.

Los nombres de los menús y botones de Penpot se dan en inglés, como en su [guía oficial](https://help.penpot.app/user-guide/). Si la interfaz sale en español, cada botón está en el mismo sitio, con el nombre traducido.

## Paso 1 · La cuenta y el archivo

**Qué se consigue.** Una cuenta de Penpot y el archivo `biblio`, con dos páginas: «Wireframe» y «Mockup».

**Lo que hay que saber.**

- **Penpot** es gratuito, de código abierto, y funciona en el navegador: no se instala nada, pero hace falta una cuenta. Los archivos que no están en ningún proyecto se guardan en **Drafts**. [Penpot, paso a paso](../apuntes-prototipos-y-auditoria.md#10-penpot-paso-a-paso).
- Un archivo de Penpot tiene **páginas**, como las hojas de un cuaderno; cada página, **tableros** (*boards*), y cada tablero de primer nivel es una **pantalla** de la aplicación.

**Qué hay que hacer.**

1. Entra en [penpot.app](https://penpot.app), pulsa **Sign up for free** y crea la cuenta.
2. Crea la carpeta `C:\dam\di\a13` y, dentro, el archivo `biblio-diseno.md`, vacío por ahora.
3. En Penpot, crea un archivo nuevo en **Drafts** y, desde su tarjeta, cámbiale el nombre a `biblio`.
4. Ábrelo y, en el panel de páginas (a la izquierda), deja dos páginas: cambia el nombre de la primera a «Wireframe» y añade otra, «Mockup».

**Comprueba que…** en **Drafts** aparece el archivo `biblio` y, al abrirlo, el panel de páginas tiene «Wireframe» y «Mockup», y el indicador de estado del archivo dice que los cambios están guardados.

## Paso 2 · El wireframe

**Qué se consigue.** En la página «Wireframe», las tres pantallas de Biblio dibujadas con rectángulos y textos, sin colores ni imágenes.

**Lo que hay que saber.**

- El **wireframe** decide **qué hay y dónde**: sin colores, fuentes ni imágenes, para pensar solo en la estructura. [Del boceto al prototipo](../apuntes-prototipos-y-auditoria.md#1-del-boceto-al-prototipo).
- **Distribución:** lo relacionado, junto; el orden de lectura, de arriba abajo y de izquierda a derecha; la acción principal, donde se espera. Cada dato, con su control: un texto corto, un campo de una línea; muchos elementos del mismo tipo, una lista. [UD1, apartado 5](../apuntes.md#5-distribuir-los-controles-elegirlos-y-darles-aspecto).
- En Penpot, **Board** (`B`) dibuja un tablero, **Rectangle** (`R`) un rectángulo y **Text** (`T`) un texto. El tamaño exacto de lo seleccionado se escribe en el panel de diseño, a la derecha. [Penpot, paso a paso](../apuntes-prototipos-y-auditoria.md#10-penpot-paso-a-paso).

**Qué hay que hacer.** En la página «Wireframe», dibuja tres tableros de **800 × 600** píxeles, uno al lado del otro, y cambia su nombre en el panel de capas a «Buscar», «Ficha» y «Reserva hecha». Dentro de cada uno, con rectángulos grises, textos negros y nada más:

| Tablero | Qué tiene, de arriba abajo |
|---|---|
| Buscar | El título «Biblio»; la etiqueta «Título o autor:», un campo (un rectángulo con borde) y el botón «Buscar» a su derecha; la etiqueta «Resultados:» y una lista de tres libros, cada uno en una fila con su título, su autor y «Disponible» o «Prestado» |
| Ficha | «← Volver», arriba a la izquierda; el título del libro, grande; su autor, su año y «Disponible»; el botón «Reservar», abajo a la derecha |
| Reserva hecha | El texto «Reserva hecha», grande; «Puedes recoger *El Quijote* en la biblioteca durante los próximos tres días.»; el botón «Volver a buscar» |

**Comprueba que…** los tres tableros miden 800 × 600, tienen el nombre de la tabla en el panel de capas y todo lo de su fila; solo hay grises, blanco y negro; y cada botón tiene un texto que dice lo que hace.

## Paso 3 · El color

**Qué se consigue.** Una paleta de cinco colores con su contraste comprobado, y la página «Mockup» con las tres pantallas ya en color.

**Lo que hay que saber.**

- **RGB** (*Red, Green, Blue*: rojo, verde y azul) forma cada color con tres valores de 0 a 255, y se escribe en hexadecimal, `#RRGGBB`. El mismo color se describe con **matiz** (qué color es, de 0° a 360°), **saturación** (lo puro que es) y **brillo** (lo claro que es). Para ganar contraste se mantiene el matiz y se baja el brillo. [El color y la tipografía](../apuntes-prototipos-y-auditoria.md#7-el-color-y-la-tipografía).
- El texto necesita un contraste de al menos **4,5:1** con su fondo (nivel AA de las WCAG, *Web Content Accessibility Guidelines*), y nada se indica solo con el color. [UD1, apartado 3](../apuntes.md#3-accesibilidad).
- En Penpot, al pulsar el color de un relleno (**Fill**) se abre el selector; en su pestaña **HSBA** el color se escribe en **HEX**, **RGB** o **HSB**. [Penpot, paso a paso](../apuntes-prototipos-y-auditoria.md#10-penpot-paso-a-paso).

**Qué hay que hacer.**

1. Mira primero un azul que no sirve: en el [comprobador de WebAIM](https://webaim.org/resources/contrastchecker/), escribe `#ffffff` como texto y `#2196f3` como fondo. Después, en el selector de color de Penpot, escribe `#2196f3`, pasa a **HSB**, baja el brillo hasta 75 sin tocar el matiz y mira el hexadecimal que sale. Comprueba ese color en WebAIM.
2. Copia en `biblio-diseno.md` la paleta de Biblio y completa la columna del contraste con WebAIM:

   | Uso | Color | Sobre | Contraste |
   |---|---|---|---|
   | Fondo | `#ffffff` | — | — |
   | Texto | `#212121` | Fondo | |
   | Texto secundario (autor, año) | `#616161` | Fondo | |
   | Principal (fondo de «Buscar», «Reservar» y «Volver a buscar») | `#1565c0` | Texto blanco `#ffffff` | |
   | Error | `#c62828` | Fondo | |

3. Selecciona los tres tableros de «Wireframe» (`Ctrl + C`), ve a la página «Mockup» y pégalos (`Ctrl + V`).
4. En «Mockup», aplica la paleta: textos en `#212121` o `#616161`, los botones principales con fondo `#1565c0` y texto blanco, y el borde del campo de búsqueda en `#616161`.

**Comprueba que…** las cuatro filas con contraste de la paleta dan al menos 4,5:1 (el principal con texto blanco, 5,75:1), el color obtenido en el punto 1 (alrededor de `#1b75bf`) da con el blanco unos 4,8:1, frente a los 3,12:1 de `#2196f3`, y en «Mockup» no hay ningún color que no esté en la paleta.

## Paso 4 · La tipografía y la jerarquía

**Qué se consigue.** Las tres pantallas del mockup con una sola familia de letra y tres tamaños, de modo que se ve a la primera qué es lo importante.

**Lo que hay que saber.**

- **Jerarquía** es el orden en que se ve cada cosa. Lo importante se distingue por el **tamaño**, el **peso** (negrita), el **color**, la **posición** y el **espacio** que lo rodea. [El color y la tipografía](../apuntes-prototipos-y-auditoria.md#7-el-color-y-la-tipografía).
- Una sola familia sin remates (*sans serif*) y dos o tres tamaños bastan; más familias o tamaños hacen que la pantalla parezca desordenada (heurística 8, diseño estético y minimalista). [UD1, apartado 2](../apuntes.md#2-las-heurísticas-de-nielsen).
- En Penpot, con un texto seleccionado, se cambian **Font family** y **Font size** en el panel de diseño. [Penpot, paso a paso](../apuntes-prototipos-y-auditoria.md#10-penpot-paso-a-paso).

**Qué hay que hacer.**

1. Elige en **Font family** una familia sin remates y úsala en todos los textos del mockup.
2. Aplica estos tamaños y apúntalos en `biblio-diseno.md`:

   | Texto | Tamaño | Peso |
   |---|---|---|
   | Títulos («Biblio», el título del libro en la Ficha, «Reserva hecha») | 24 | Negrita |
   | Texto normal, etiquetas y botones | 16 | Normal (botones, negrita) |
   | Texto secundario (autor, año, «Disponible») | 14 | Normal |

3. Deja al menos 16 píxeles de espacio entre grupos (el buscador, la lista) y alinea todo a la izquierda con el mismo margen.

**Comprueba que…** todos los textos son de la misma familia, solo hay tamaños 24, 16 y 14, ningún texto es menor de 14, y lo primero que se ve en cada pantalla es su título.

## Paso 5 · Los iconos

**Qué se consigue.** Cuatro iconos con licencia libre en el mockup, siempre junto a un texto, el botón principal convertido en componente y la tabla de créditos.

**Lo que hay que saber.**

- Una imagen puede ser de **mapa de bits** (píxeles: se ve borrosa al ampliarla; PNG, JPEG) o **vectorial** (formas: se amplía sin perder calidad; SVG, *Scalable Vector Graphics*). Los iconos van en SVG. [Imágenes e iconos](../apuntes-prototipos-y-auditoria.md#8-imágenes-e-iconos-tipos-formatos-resolución-y-licencias).
- La **resolución** es el número de píxeles de una imagen, y la **profundidad de color**, los bits de cada píxel (24 bits, 16 777 216 colores; 32, con transparencia).
- Toda imagen tiene **derechos de autor**: solo se usa la que tiene una **licencia** que lo permite. Los iconos **Material Symbols**, de Google, tienen licencia **Apache 2.0**, que permite usarlos y cambiarlos conservando el aviso de la licencia, y se descargan en SVG o PNG.
- Un icono solo no basta: va con su texto (WCAG 1.1.1, contenido no textual) y con un objetivo de al menos 24 × 24 píxeles (WCAG 2.5.8). [UD1, apartado 8](../apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22).
- Un **componente** de Penpot es una pieza que se repite: se crea con `Ctrl + K`, y cada copia (`Ctrl + D`) cambia cuando cambia el principal. [Penpot, paso a paso](../apuntes-prototipos-y-auditoria.md#10-penpot-paso-a-paso).

**Qué hay que hacer.**

1. En [fonts.google.com/icons](https://fonts.google.com/icons), busca y descarga en **SVG** estos cuatro iconos: `search`, `arrow_back`, `check_circle` y `error`.
2. Arrastra cada SVG desde el Explorador de archivos al tablero correspondiente del mockup y déjalo de **24 × 24**: `search` dentro del campo de búsqueda, a la izquierda; `arrow_back` delante de «Volver», en la Ficha; `check_circle` delante de «Reserva hecha». (`error` se usa en el paso 6.)
3. En «Buscar», selecciona el botón «Buscar» (su rectángulo y su texto) y conviértelo en componente con `Ctrl + K`. Sustituye «Reservar» y «Volver a buscar» por copias del componente (`Ctrl + D`, arrastra la copia a su tablero y cambia su texto).
4. Añade a `biblio-diseno.md` la tabla de créditos:

   | Recurso | Origen | Licencia | Formato |
   |---|---|---|---|
   | Iconos `search`, `arrow_back`, `check_circle` y `error` | Material Symbols, de Google ([fonts.google.com/icons](https://fonts.google.com/icons)) | Apache 2.0 | SVG |

**Comprueba que…** los tres iconos están en su sitio, miden 24 × 24 y cada uno tiene un texto al lado; al ampliar el lienzo al 400 % (`Ctrl` + rueda) se siguen viendo nítidos; el componente del botón aparece en **Assets** (`Alt + I`); y la tabla de créditos tiene la licencia.

## Paso 6 · Los estados y los mensajes

**Qué se consigue.** Tres tableros más en «Mockup»: la búsqueda vacía, la búsqueda cargando y el error al reservar, cada uno con un mensaje que dice qué pasa y qué hacer.

**Lo que hay que saber.**

- Una pantalla se diseña también para cuando **no hay datos** (vacío), cuando **espera** (cargando) y cuando **algo falla** (error). [Los estados de una pantalla](../apuntes-prototipos-y-auditoria.md#9-los-estados-de-una-pantalla-vacío-cargando-y-error).
- Un buen mensaje es breve, está en el idioma de quien usa la aplicación y dice **qué ha pasado y qué hacer**; un error se indica con palabras y un icono, no solo en rojo (heurística 9; WCAG 1.4.1 y 3.3.1). [UD1, apartado 5](../apuntes.md#5-distribuir-los-controles-elegirlos-y-darles-aspecto).

**Qué hay que hacer.** En «Mockup», duplica tableros con `Ctrl + D` y cambia su nombre y su contenido:

| Tablero nuevo | Sale de | Qué cambia |
|---|---|---|
| Buscar · vacío | Buscar | Sin lista de resultados. En su lugar, en `#616161`: «Escribe el título o el autor de un libro y pulsa Buscar.» |
| Buscar · cargando | Buscar | El campo con «Quijote» escrito y, en lugar de la lista, un círculo (un indicador de carga) y el texto «Buscando…» |
| Ficha · error | Ficha | Encima de «Reservar», el icono `error` y el texto, en `#c62828`: «No se ha podido hacer la reserva. Comprueba la conexión y vuelve a intentarlo.»; el botón «Reservar» pasa a decir «Reintentar» |

**Comprueba que…** «Mockup» tiene seis tableros con su nombre; cada mensaje dice qué pasa y qué hacer; y el error se entiende sin el color: lleva icono y texto, y su texto rojo tiene 5,62:1 sobre blanco.

## Paso 7 · El prototipo navegable

**Qué se consigue.** Los seis tableros unidos con interacciones, probados en el View mode, y el enlace del prototipo apuntado en `biblio-diseno.md`.

**Lo que hay que saber.**

- Un **prototipo** ya se puede usar en parte: aquí, pasar de una pantalla a otra haciendo clic. Sirve para probar el diseño con personas antes de programar. [Del boceto al prototipo](../apuntes-prototipos-y-auditoria.md#1-del-boceto-al-prototipo).
- En Penpot, en el modo **Prototype** (en la barra lateral derecha), se selecciona lo que se pulsa y se **arrastra la conexión** hasta el tablero de destino. Cada interacción tiene un **disparador** (**On click**, o **After delay** en un tablero) y una **acción** (**Navigate to**, o **Previous screen** para volver). La primera conexión crea el **flujo** y su tablero de inicio. [Penpot, paso a paso](../apuntes-prototipos-y-auditoria.md#10-penpot-paso-a-paso).
- El botón de reproducir (▶), arriba a la derecha, abre el **View mode**; su botón **Share**, con **Get link**, crea el enlace para compartir.

**Qué hay que hacer.**

1. En la página «Mockup», activa el modo **Prototype** y crea estas conexiones, empezando por la primera para que «Buscar · vacío» sea el inicio del flujo:

   | Nº | Desde | Disparador | Acción y destino |
   |---|---|---|---|
   | 1 | Botón «Buscar» de «Buscar · vacío» | On click | Navigate to «Buscar · cargando» |
   | 2 | El tablero «Buscar · cargando» | After delay (1500 ms) | Navigate to «Buscar» |
   | 3 | La primera fila de la lista de «Buscar» | On click | Navigate to «Ficha» |
   | 4 | «← Volver» de «Ficha» | On click | Previous screen |
   | 5 | Botón «Reservar» de «Ficha» | On click | Navigate to «Ficha · error» |
   | 6 | Botón «Reintentar» de «Ficha · error» | On click | Navigate to «Reserva hecha» |
   | 7 | Botón «Volver a buscar» de «Reserva hecha» | On click | Navigate to «Buscar · vacío» |

2. Pulsa ▶ para abrir el View mode y recorre el flujo entero haciendo clic, desde «Buscar · vacío» hasta volver a ella.
3. En el View mode, pulsa **Share** y después **Get link**. Copia el enlace y pégalo al final de `biblio-diseno.md`, en una línea «Prototipo: …».

**Comprueba que…** los seis tableros están enlazados (cada uno es destino de al menos una conexión, salvo «Buscar · vacío», que es el inicio, y cada uno tiene al menos una salida); el recorrido del punto 2 llega a «Reserva hecha» pasando por «Buscar · cargando» y «Ficha · error» y vuelve al inicio; y el enlace, abierto en otra pestaña del navegador, muestra el prototipo.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| Al pegar en «Mockup», los tableros salen encima unos de otros | Se han pegado en el mismo sitio | Muévelos arrastrando su nombre, uno al lado del otro |
| El View mode no enseña un tablero | No es de primer nivel: está dentro de otro tablero | Sácalo al lienzo en el panel de capas, fuera de cualquier otro tablero |
| Al hacer clic en el prototipo no pasa nada | La conexión salió de otra capa (el texto, no el botón) o no se ha guardado | En modo **Prototype**, selecciona el botón y comprueba que tiene su interacción |
| El View mode empieza en otro tablero | El flujo empieza donde se hizo la primera conexión | Con «Buscar · vacío» seleccionado, márcalo como inicio con el botón **+** del panel de prototipo |
| Un icono se ve pixelado al ampliar | Se ha descargado en PNG | Descárgalo de nuevo en SVG y sustitúyelo |
| WebAIM no acepta el color | Falta la `#` o sobra algún carácter | Escribe los seis dígitos hexadecimales, con `#` delante |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | El archivo `biblio` de Penpot tiene las páginas «Wireframe» y «Mockup» |
| 2 | «Wireframe» tiene tres tableros de 800 × 600, solo en grises, blanco y negro |
| 3 | `biblio-diseno.md` tiene la paleta con todos los contrastes de 4,5:1 o más |
| 4 | El mockup usa una sola familia de letra y los tamaños 24, 16 y 14 |
| 5 | Los tres iconos son SVG de 24 × 24, cada uno con su texto, y están en la tabla de créditos con su licencia |
| 6 | El botón principal es un componente, y «Reservar» y «Volver a buscar» son copias suyas |
| 7 | «Mockup» tiene seis tableros: las tres pantallas y los tres estados, con sus mensajes |
| 8 | Las siete conexiones funcionan en el View mode y el flujo empieza en «Buscar · vacío» |
| 9 | El enlace del prototipo está en `biblio-diseno.md` y abre el prototipo |

## Hazlo tú

Añade el estado que falta en la búsqueda: **sin resultados**. Crea el tablero «Buscar · sin resultados», con su mensaje, y únelo al prototipo para que se pueda ver.

<details>
<summary>Solución</summary>

Se duplica «Buscar» (`Ctrl + D`), se cambia su nombre a «Buscar · sin resultados» y se sustituye la lista por un mensaje en `#616161`, por ejemplo: «No hay ningún libro con "Quijtoe". Revisa cómo está escrito o busca por el autor.», con el campo de búsqueda mostrando «Quijtoe». El mensaje dice qué ha pasado y qué hacer (heurísticas 1 y 9; [Los estados de una pantalla](../apuntes-prototipos-y-auditoria.md#9-los-estados-de-una-pantalla-vacío-cargando-y-error)).

Para que se vea en el prototipo, una conexión más, por ejemplo desde el botón «Buscar» del propio tablero «Buscar»: **On click** → **Navigate to** «Buscar · sin resultados»; y desde el botón «Buscar» de «Buscar · sin resultados», **On click** → **Navigate to** «Buscar · cargando», para volver a intentarlo.

</details>

## Más práctica

Exporta el tablero «Buscar» del mockup en PNG a **1x** y a **2x** (sección **Export** del panel de diseño, botón **+**). Compara las dos imágenes: su tamaño en píxeles, lo que ocupan y cómo se ven los iconos al ampliarlas.

<details>
<summary>Solución</summary>

- A **1x**, la imagen mide 800 × 600 píxeles, como el tablero; a **2x**, 1600 × 1200: el doble de ancho y de alto, cuatro veces más píxeles. Por eso el archivo a 2x ocupa bastante más.
- Ampliadas en el visor de fotos, la de 1x se ve antes borrosa: es un **mapa de bits**, y al pasar de su resolución cada píxel se hace un cuadro. En Penpot, en cambio, los iconos SVG se ven nítidos a cualquier ampliación, porque son **vectoriales**.
- Las dos imágenes son PNG: compresión **sin pérdida**, con los colores exactos de la paleta. Las versiones a 2x son las que se usan en pantallas de alta densidad ([Imágenes e iconos](../apuntes-prototipos-y-auditoria.md#8-imágenes-e-iconos-tipos-formatos-resolución-y-licencias)).

</details>

## Para ampliar

- **La guía oficial de Penpot**, en inglés: [Prototyping](https://help.penpot.app/user-guide/prototyping-testing/prototyping/) y [View mode](https://help.penpot.app/user-guide/prototyping-testing/testing-view-mode/).
- **En el libro:** Síntesis, *Desarrollo de interfaces*, cap. 1, apartados 1.3 «Herramientas» (prototipos) y 1.5 «El color», y cap. 6 «Imágenes y software de gestión de recursos gráficos».
