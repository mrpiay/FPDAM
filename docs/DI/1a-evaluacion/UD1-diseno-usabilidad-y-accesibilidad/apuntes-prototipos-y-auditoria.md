# DI · UD1 · Prototipos y auditoría de accesibilidad

Prototipos, auditoría de accesibilidad y rediseño de una interfaz, y la ventana principal de una aplicación. El apartado 4, sobre `QMainWindow` y `QFileDialog`, amplía la UD2. Lo que se explica en los [apuntes de la UD1](apuntes.md) y en los [de la UD2](../UD2-pyside6-y-qt-designer/apuntes.md) solo se menciona aquí, con su enlace.

---

## 1. Del boceto al prototipo

**En una frase:** una interfaz se diseña por fases, con prototipos cada vez más parecidos al producto final; cuanto antes se prueba, más barato es cambiarla.

**Lo que tienes que saber**

- **Boceto** (*sketch*): a mano o muy simple, para ordenar las ideas. Muy baja fidelidad.
- **Wireframe**: la **estructura** de cada pantalla: qué hay y dónde, con cajas y textos, **sin colores, fuentes ni imágenes**. Baja fidelidad.
- **Mockup**: el wireframe con el **aspecto final** (colores, tipografía, iconos, imágenes), pero **sin funcionar**. Media fidelidad.
- **Prototipo**: ya se puede **usar en parte**, por ejemplo navegar entre pantallas. Alta fidelidad.
- El **mapa de navegación** dibuja las pantallas y cómo se pasa de una a otra.
- Herramientas habituales: draw.io, Figma, Pencil o papel y lápiz.

**Compara**

| | Boceto | Wireframe | Mockup | Prototipo |
|---|---|---|---|---|
| Aspecto final (colores, fuentes) | No | No | Sí | Sí |
| Se puede usar | No | No | No | En parte |
| Para qué | Ordenar ideas | Decidir la estructura | Decidir el aspecto | Probar con usuarios |

---

## 2. Auditoría de accesibilidad

**En una frase:** auditar la accesibilidad es buscar las barreras de una interfaz con una herramienta automática, que encuentra lo que se puede detectar solo, y con una revisión manual, que encuentra el resto.

**Lo que tienes que saber**

- La **herramienta automática** revisa la interfaz abierta y da la lista de problemas: un control sin nombre, un campo sin etiqueta, un texto sin contraste suficiente con el fondo. En una **aplicación de escritorio** se usa **Accessibility Insights for Windows** (apartado 6). Para páginas web existe **WAVE**, una extensión del navegador que marca los problemas sobre la propia página.
- Una herramienta automática **no lo detecta todo**. Hace falta una **revisión manual**:
  - recorrer la interfaz **solo con el teclado** (Tab, Mayús+Tab, Intro): ¿se llega a todo y se ve dónde está el foco?;
  - ampliar al **200 %**: ¿se sigue leyendo y usando?;
  - comprobar que los nombres y las etiquetas **dicen algo útil**.
- Cada problema se describe con **qué ocurre**, **cómo se ha detectado**, **a quién afecta** y **cómo se corrige**.

**Compara**

| | Herramienta automática | Revisión manual |
|---|---|---|
| Detecta | Controles sin nombre, etiquetas, contraste | Uso con teclado, foco visible, ampliación, si los textos tienen sentido |
| No detecta | Si el nombre es útil, si el orden de tabulación es lógico | Lo que solo se ve en el código |

Las pautas de accesibilidad (WCAG, *Web Content Accessibility Guidelines*) y el contraste: [UD1, apartado 3](apuntes.md#3-accesibilidad).

---

## 3. Del análisis al rediseño

**En una frase:** rediseñar una interfaz es encontrar sus problemas, decidir cuáles arreglar primero y proponer una versión mejor que los resuelva.

**Lo que tienes que saber**

1. **Analizar**: hacer las tareas habituales de la aplicación y anotar los problemas de **usabilidad** (cada uno con la **heurística de Nielsen** que incumple) y de **accesibilidad** (auditoría con Accessibility Insights for Windows, o con WAVE si es una web, y revisión manual).
2. **Priorizar**: ordenar los problemas por **gravedad** (¿impide terminar la tarea?), **frecuencia** (¿pasa siempre o a veces?) y **a cuántas personas afecta**.
3. **Rediseñar**: un wireframe o un mockup de cada pantalla que resuelva los problemas, empezando por los más urgentes.
4. **Justificar**: para cada cambio, qué problema resuelve y qué heurística o pauta cumple ahora.

Las diez heurísticas de Nielsen: [UD1, apartado 2](apuntes.md#2-las-heurísticas-de-nielsen). Cómo evaluar la usabilidad y la accesibilidad: [UD1, apartado 7](apuntes.md#7-evaluar-la-usabilidad-y-la-accesibilidad).

---

## 4. La ventana principal: `QMainWindow`

**En una frase:** `QMainWindow` es la ventana típica de una aplicación de escritorio, con zonas ya preparadas para el menú, la barra de herramientas, el contenido y la barra de estado.

**Lo que tienes que saber**

- Sus zonas, de arriba abajo:
  - **barra de menús** (`menuBar()`);
  - **barras de herramientas** (`QToolBar`);
  - **widget central** (`setCentralWidget(...)`), que es el contenido, por ejemplo un `QTextEdit` en un editor de notas;
  - **barra de estado** (`statusBar()`), para mensajes breves: `self.statusBar().showMessage("Guardado", 3000)` lo muestra 3 segundos.
- Una **acción** (`QAction`) es una orden con su texto, su icono y su **atajo** (`Ctrl+S`). La **misma acción** se pone en el menú y en la barra de herramientas, y su señal `triggered` se conecta una sola vez.
- **Diálogo propio**: una ventana `QDialog` hecha en Designer con un **`QDialogButtonBox`** (Aceptar / Cancelar). Sus señales `accepted` y `rejected` se conectan a `accept()` y `reject()`, y **`exec()`** abre el diálogo y espera: devuelve si se aceptó.
- **Diálogos ya hechos**: `QMessageBox` para avisar o preguntar, y **`QFileDialog`** para elegir un archivo.

```python
ruta, _ = QFileDialog.getOpenFileName(self, "Abrir nota", "", "Texto (*.txt)")
if ruta:                                   # vacía si se cancela
    with open(ruta, encoding="utf-8") as f:
        self.ui.texto.setPlainText(f.read())
    self.statusBar().showMessage("Nota abierta", 3000)
```

Acciones, menús y barras de herramientas: [UD2, apartado 5](../UD2-pyside6-y-qt-designer/apuntes.md#5-acciones-menús-y-barras-de-herramientas). Diálogos y validación: [UD2, apartado 6](../UD2-pyside6-y-qt-designer/apuntes.md#6-diálogos-y-validación).

---

## 5. Lo demás, en los apuntes de la UD1 y la UD2

| Tema | Dónde |
|---|---|
| Usabilidad, accesibilidad y experiencia de usuario | [UD1, apartado 1](apuntes.md#1-usabilidad-accesibilidad-y-experiencia-de-usuario) |
| Estándares | [UD1, apartado 4](apuntes.md#4-estándares) |
| Distribuir y elegir los controles; colores y fuentes | [UD1, apartado 5](apuntes.md#5-distribuir-los-controles-elegirlos-y-darles-aspecto) |
| Menús, barras de herramientas y atajos (diseño) | [UD1, apartado 6](apuntes.md#6-menús-barras-de-herramientas-y-atajos) |
| Qt Designer, archivos `.ui` y `pyside6-uic` | [UD2, apartado 2](../UD2-pyside6-y-qt-designer/apuntes.md#2-del-diseño-al-código) |
| Controles, propiedades y layouts | [UD2, apartado 3](../UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts) |
| Señales y slots | [UD2, apartado 4](../UD2-pyside6-y-qt-designer/apuntes.md#4-señales-y-slots) |
| Datos con SQLite | [UD2, apartado 7](../UD2-pyside6-y-qt-designer/apuntes.md#7-datos-con-sqlite) |

---

## 6. Accessibility Insights for Windows, paso a paso

*Para la actividad: [A12 · Auditoría de accesibilidad](actividades/A12-auditoria-de-accesibilidad.md).*

**En una frase:** Accessibility Insights for Windows, de Microsoft, revisa una aplicación de escritorio abierta: enseña lo que el lector de pantalla sabe de cada control, hace comprobaciones automáticas y mide el contraste.

**Lo que tienes que saber**

- Se descarga gratis de [accessibilityinsights.io](https://accessibilityinsights.io/downloads/), en su versión para Windows, y se abre con la aplicación que se quiere revisar ya abierta.
- **Live Inspect:** al pasar el ratón por encima de un control, lo marca y enseña sus propiedades de accesibilidad. La más importante es **Name**, el nombre que lee el lector de pantalla: en Qt sale del `accessibleName` o, si no lo tiene, de la etiqueta unida con *buddy*. Si sale vacío, quien usa un lector de pantalla no sabe qué es ese campo.
- **FastPass:** primero, las **comprobaciones automáticas** sobre la ventana elegida, con la lista de las reglas que no se cumplen (por ejemplo, un control que recibe el foco y no tiene nombre); después, una guía para revisar a mano los **Tab stops**: que `Tab` llegue a todo, en un orden lógico, sin quedarse atrapado.
- **Color Contrast:** con el cuentagotas se elige el color del texto y el del fondo, y da su contraste y si cumple el nivel AA (4,5:1 para el texto normal).
- Como en toda auditoría (apartado 2), lo automático no basta: se completa recorriendo la aplicación solo con el teclado.

**Compara**

| Herramienta | Qué revisa | Ejemplo en una aplicación de incidencias sin revisar |
|---|---|---|
| Live Inspect | El nombre y el tipo de cada control | El campo del título, sin nombre |
| FastPass | Reglas automáticas y orden de tabulación | La tabla, la última al pulsar `Tab` |
| Color Contrast | El contraste entre dos colores | El texto gris de ayuda, por debajo de 4,5:1 |

---

## 7. El color y la tipografía

**En una frase:** pocos colores, elegidos por lo que significan y con contraste comprobado, y una sola familia de letra con dos o tres tamaños, bastan para que se vea qué es lo importante.

**Lo que tienes que saber**

- **RGB** (*Red, Green, Blue*: rojo, verde y azul): la pantalla forma cada color mezclando luz de esos tres colores, cada uno de 0 a 255. Se escribe en **hexadecimal**, `#RRGGBB`: `#ffffff` es blanco (los tres al máximo), `#000000` negro y `#ff0000` rojo puro. Con 256 valores por componente salen 256 × 256 × 256 = 16 777 216 colores.
- El mismo color se describe también con **matiz, saturación y brillo** (HSB, *Hue, Saturation, Brightness*), que es como se piensa al elegirlo:
  - **matiz**: qué color es, en grados de la rueda de color (0° rojo, 120° verde, 240° azul);
  - **saturación**: lo puro que es, de 0 % (gris) a 100 % (color intenso);
  - **brillo**: lo claro que es, de 0 % (negro) a 100 %.
- **Contraste:** depende sobre todo de lo claro u oscuro que sea cada color. Si un color no llega a 4,5:1 con su texto, se mantiene el **matiz** y se baja el **brillo**: el azul `#2196f3` (matiz 207°, saturación 86 %, brillo 95 %) con texto blanco da 3,12:1, y el azul `#1565c0` (212°, 89 %, 75 %), 5,75:1. El contraste se mide con el [comprobador de WebAIM](https://webaim.org/resources/contrastchecker/). Los mínimos: [UD1, apartado 3](apuntes.md#3-accesibilidad).
- **Una paleta mínima:** fondo, texto, texto secundario, un color **principal** para la acción más importante y un color de **error**. Cada color significa siempre lo mismo, y nada se indica solo con el color.
- **Tipografía:** una sola familia sin remates (*sans serif*), que se lee mejor en pantalla, y dos o tres tamaños, por ejemplo 24 píxeles el título, 16 el texto y 14 lo secundario; la negrita, para lo que se tiene que ver primero.
- **Jerarquía:** lo importante se distingue por el **tamaño**, el **peso** de la letra, el **color**, la **posición** (arriba y a la izquierda se ve antes) y el **espacio** que lo rodea.

| Color de ejemplo | RGB | Matiz, saturación, brillo | Con texto blanco |
|---|---|---|---|
| `#2196f3` | 33, 150, 243 | 207°, 86 %, 95 % | 3,12:1, no llega al AA |
| `#1565c0` | 21, 101, 192 | 212°, 89 %, 75 % | 5,75:1, cumple el AA |
| `#ff0000` | 255, 0, 0 | 0°, 100 %, 100 % | 4,00:1, no llega al AA |
| `#c62828` | 198, 40, 40 | 0°, 80 %, 78 % | 5,62:1, cumple el AA |

**En el libro:** Síntesis, *Desarrollo de interfaces*, cap. 1, apartados 1.2 «Diseño de una interfaz. El diseño gráfico» y 1.5 «El color» (sistema RGB; matiz, saturación y brillo).

---

## 8. Imágenes e iconos: tipos, formatos, resolución y licencias

**En una frase:** los iconos van en un formato vectorial, las fotos en uno de mapa de bits, y ninguna imagen se usa sin saber qué licencia tiene.

**Lo que tienes que saber**

- **Tipos de imagen:**
  - **mapa de bits** (o *ráster*): una cuadrícula de píxeles, cada uno de un color; al ampliarla se ven los cuadros. Es lo propio de las fotos;
  - **vectorial**: formas descritas con coordenadas (líneas, curvas, rellenos); se amplía sin perder calidad. Es lo propio de iconos y logotipos.
- **Formatos:**

| Formato | Tipo | Compresión | Para qué |
|---|---|---|---|
| PNG (*Portable Network Graphics*) | Mapa de bits | Sin pérdida; admite transparencia | Capturas, iconos ya dibujados a un tamaño |
| JPEG (*Joint Photographic Experts Group*) | Mapa de bits | Con pérdida | Fotos |
| WEBP | Mapa de bits | Con o sin pérdida | Fotos y gráficos en la web |
| SVG (*Scalable Vector Graphics*) | Vectorial | Es texto | Iconos y logotipos a cualquier tamaño |

- **Resolución:** el número de píxeles de una imagen (800 × 600). Una imagen de mapa de bits ampliada por encima de su tamaño se ve borrosa; por eso, en pantallas de alta densidad se exporta al doble de tamaño (2x). En la impresión se habla de puntos por pulgada (ppp).
- **Profundidad de color:** los bits que guarda cada píxel. Con 8 bits, 256 colores; con 24 bits (8 por cada componente RGB), 16 777 216; con 32 bits, los 24 del color y 8 de transparencia (canal **alfa**).
- **Tamaño y compresión:** sin compresión, una imagen ocupa ancho × alto × bytes por píxel. La compresión **sin pérdida** (PNG) recupera la imagen exacta; la compresión **con pérdida** (JPEG) quita detalles que apenas se ven y ocupa mucho menos.
- **Propiedad intelectual:** una imagen tiene **derechos de autor** desde que se crea, aunque no lo diga: encontrarla en internet no da permiso para usarla. Se usa lo que tiene una **licencia** que lo permite, y se cumple lo que pide:
  - **Creative Commons**: CC0 (sin condiciones), CC BY (citando a quien la creó), CC BY-SA (citando y compartiendo lo que se haga con la misma licencia);
  - licencias de software libre, como **Apache 2.0** o **MIT**, que permiten usar y cambiar los iconos conservando el aviso de la licencia.
- Ejemplo: los iconos **Material Symbols**, de Google, tienen licencia Apache 2.0 y se descargan en SVG o PNG desde [fonts.google.com/icons](https://fonts.google.com/icons).
- Los recursos que se usan se apuntan en una tabla de **créditos**: qué es, de dónde sale y con qué licencia.

**En el libro:** Síntesis, *Desarrollo de interfaces*, cap. 6, apartados 6.1 «Imágenes» (tipos, formatos, resolución y profundidad de color, tamaño y compresión) y 6.3 «Las imágenes y la ley de propiedad intelectual» (derechos de autor y licencias).

---

## 9. Los estados de una pantalla: vacío, cargando y error

**En una frase:** una pantalla no se diseña solo con datos de ejemplo, sino también para cuando no hay datos, cuando está esperando y cuando algo sale mal.

**Lo que tienes que saber**

| Estado | Cuándo | Qué tiene que tener | Heurística o criterio |
|---|---|---|---|
| Normal | Hay datos | Los datos, ordenados como se esperan | 8. Diseño minimalista |
| Vacío | Todavía no hay nada (primera vez, búsqueda sin resultados) | Por qué está vacía y qué hacer para que deje de estarlo | 1. Visibilidad del estado, 10. Ayuda |
| Cargando | La aplicación está esperando | Un indicador y un texto que diga qué está haciendo («Buscando…») | 1. Visibilidad del estado |
| Error | Algo ha fallado | Qué ha pasado y qué hacer, con palabras y un icono, no solo en rojo, y un botón para volver a intentarlo | 9. Reconocer y corregir errores · WCAG 1.4.1 y 3.3.1 |
| Hecho | La acción ha terminado | Una confirmación con lo que se ha hecho | 1. Visibilidad del estado |

- Los mensajes, breves, en el idioma de quien usa la aplicación y diciendo qué hacer: [UD1, apartado 5](apuntes.md#5-distribuir-los-controles-elegirlos-y-darles-aspecto).

---

## 10. Penpot, paso a paso

**En una frase:** Penpot es una herramienta de diseño gratuita, de código abierto, que funciona en el navegador; con ella se hacen el wireframe, el mockup y el prototipo navegable de una aplicación.

**Lo que tienes que saber**

- **La cuenta:** se crea en [penpot.app](https://penpot.app), con **Sign up for free**. Los nombres de este apartado son los de la interfaz en inglés, como en la [guía oficial de Penpot](https://help.penpot.app/user-guide/).
- **Dónde está cada archivo:** los archivos que no están en ningún proyecto se guardan en **Drafts**. Desde la tarjeta de un archivo se puede cambiar el nombre, duplicarlo, descargarlo o borrarlo. El indicador de estado del archivo, en el espacio de trabajo, dice si los últimos cambios están guardados.
- **Las piezas de un archivo:**
  - **páginas** (*pages*): como hojas del archivo; aquí, una para el wireframe y otra para el mockup;
  - **tableros** (*boards*): cada tablero de primer nivel es una **pantalla** de la aplicación, y es lo que se ve en el prototipo;
  - **capas** (*layers*): todo lo que hay dentro de un tablero (rectángulos, textos, imágenes), en el panel de capas;
  - **componentes**: una pieza que se repite (un botón). Se crea seleccionándola y pulsando `Ctrl + K`; la original es el **componente principal**, y al duplicarla salen **copias** enlazadas que cambian cuando cambia el principal. Están en la biblioteca de recursos (**Assets**).
- **Herramientas y atajos:**

| Para | Herramienta | Atajo |
|---|---|---|
| Una pantalla | Board | `B` |
| Un rectángulo (botones, campos, cajas) | Rectangle | `R` |
| Un texto | Text | `T` |
| Una imagen del equipo (también se puede arrastrar al tablero) | Image | `Mayús + K` |
| Duplicar lo seleccionado | Duplicate | `Ctrl + D` |
| Agrupar | Group | `Ctrl + G` |
| Crear un componente | Create component | `Ctrl + K` |
| Cambiar el nombre de la capa seleccionada | Rename | `Alt + N` |
| Ver el prototipo | View mode | `G`, después `V` |

- **El color:** al pulsar en el color de un relleno (*Fill*) o de un borde (*Stroke*) se abre el selector. En su pestaña **HSBA** se escribe el color en **HEX**, **RGB**, **HSB** o **HSL**; el **cuentagotas** toma el color de cualquier capa.
- **El texto:** con un texto seleccionado, se cambian **Font family**, **Font size** y **Line height** en el panel de diseño.
- **El prototipo:** en la barra lateral derecha se activa el modo **Prototype**. Se selecciona la capa que se pulsa (un botón), se **arrastra la conexión** hasta el tablero de destino y se eligen:
  - el **disparador**: **On click** (al hacer clic) o **After delay** (pasado un tiempo, solo en tableros);
  - la **acción**: **Navigate to** (ir a un tablero) o **Previous screen** (volver al anterior).

  La primera conexión crea el **flujo** (*flow*) y su tablero de inicio.
- **Probarlo y compartirlo:** el botón de reproducir (▶), arriba a la derecha, abre el **View mode**: el prototipo se usa como la aplicación, y con `→` y `←` se pasa de tablero en tablero. Su botón **Share** abre la ventana de compartir: **Get link** crea el enlace, que se copia; **Manage permissions** elige las páginas que se ven (**Pages shared**) y si se puede comentar; **Destroy link** lo anula.
- **Exportar:** en el panel de diseño, la sección **Export**, con su botón **+**, exporta lo seleccionado en PNG, JPEG, WEBP, SVG o PDF, y a varios tamaños (1x, 2x…).

**Compara**

| | Wireframe | Mockup | Prototipo |
|---|---|---|---|
| En Penpot | Tableros con rectángulos y textos en grises | Los mismos tableros con color, tipografía e iconos | Los tableros del mockup, unidos con interacciones |
| Se usa | No | No | Sí, en el View mode |
