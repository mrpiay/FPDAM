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

*Para el proyecto: `bugtracker`, E2.*

**En una frase:** Accessibility Insights for Windows, de Microsoft, revisa una aplicación de escritorio abierta: enseña lo que el lector de pantalla sabe de cada control, hace comprobaciones automáticas y mide el contraste.

**Lo que tienes que saber**

- Se descarga gratis de [accessibilityinsights.io](https://accessibilityinsights.io/downloads/), en su versión para Windows, y se abre con la aplicación que se quiere revisar ya abierta.
- **Live Inspect:** al pasar el ratón por encima de un control, lo marca y enseña sus propiedades de accesibilidad. La más importante es **Name**, el nombre que lee el lector de pantalla: en Qt sale del `accessibleName` o, si no lo tiene, de la etiqueta unida con *buddy*. Si sale vacío, quien usa un lector de pantalla no sabe qué es ese campo.
- **FastPass:** primero, las **comprobaciones automáticas** sobre la ventana elegida, con la lista de las reglas que no se cumplen (por ejemplo, un control que recibe el foco y no tiene nombre); después, una guía para revisar a mano los **Tab stops**: que `Tab` llegue a todo, en un orden lógico, sin quedarse atrapado.
- **Color Contrast:** con el cuentagotas se elige el color del texto y el del fondo, y da su contraste y si cumple el nivel AA (4,5:1 para el texto normal).
- Como en toda auditoría (apartado 2), lo automático no basta: se completa recorriendo la aplicación solo con el teclado.

**Compara**

| Herramienta | Qué revisa | Ejemplo en el `bugtracker` de partida |
|---|---|---|
| Live Inspect | El nombre y el tipo de cada control | El campo del título, sin nombre |
| FastPass | Reglas automáticas y orden de tabulación | La tabla, la última al pulsar `Tab` |
| Color Contrast | El contraste entre dos colores | El texto gris de ayuda, por debajo de 4,5:1 |
