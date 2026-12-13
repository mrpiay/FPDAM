# DI · UD1 · Diseño de interfaces, usabilidad y accesibilidad

Lo básico que hay que saber de la UD1. Cada apartado tiene la idea clave, lo que tienes que saber y, cuando hay conceptos que se confunden, una tabla para compararlos. Los ejemplos son de una aplicación de escritorio para apuntar incidencias (errores de un programa), con una tabla, un diálogo para añadirlas y una barra de estado. Las preguntas para comprobar que lo entiendes están en el [cuestionario C1](C1.md).

---

## 1. Usabilidad, accesibilidad y experiencia de usuario

**En una frase:** una interfaz es buena si se entiende sin explicaciones, la puede usar cualquier persona y resulta agradable.

**Lo que tienes que saber**

- **Usabilidad:** lo fácil que es usar la aplicación para conseguir algo: que se aprenda rápido, se cometan pocos errores y se trabaje sin esfuerzo.
- **Accesibilidad:** que la pueda usar cualquier persona, también con una discapacidad: sin ver bien, sin ratón, con un lector de pantalla…
- **Interfaz de usuario (UI):** lo que se ve y se toca: ventanas, controles, textos y colores.
- **Experiencia de usuario (UX):** todo lo que siente la persona al usarla: si le resulta útil, cómoda y agradable. Incluye las dos anteriores.
- Una interfaz se diseña para quien la va a usar, no para quien la programa.

**Compara**

| | Usabilidad | Accesibilidad |
|---|---|---|
| Pregunta | ¿Es fácil de usar? | ¿La puede usar todo el mundo? |
| Ejemplo | Un mensaje dice qué se ha guardado | Todo se puede hacer con el teclado |

---

## 2. Las heurísticas de Nielsen

**En una frase:** diez reglas generales para encontrar problemas de usabilidad revisando la interfaz.

**Lo que tienes que saber**

| Heurística | Idea | Ejemplo |
|---|---|---|
| 1. Visibilidad del estado del sistema | La aplicación dice qué está pasando | «Incidencia añadida» en la barra de estado |
| 2. Relación con el mundo real | Usa las palabras del usuario | «Incidencia», «Prioridad», no términos técnicos |
| 3. Control y libertad | Se puede deshacer o cancelar | Cancelar en el diálogo y al confirmar un borrado |
| 4. Coherencia y estándares | Lo mismo se llama y funciona igual en todas partes | `Ctrl+N` es «Nuevo», como en cualquier programa |
| 5. Prevención de errores | Mejor evitar el error que avisarlo | «Eliminar» desactivado si no hay nada seleccionado |
| 6. Reconocer mejor que recordar | Las opciones a la vista | Tipo y prioridad en listas desplegables |
| 7. Flexibilidad y eficiencia | Atajos para quien tiene práctica | Atajos de teclado y doble clic para editar |
| 8. Diseño estético y minimalista | Solo lo necesario | Sin campos ni botones que no se usan |
| 9. Ayudar a reconocer y corregir errores | Mensajes claros que dicen qué hacer | «Falta el título» y el foco en ese campo |
| 10. Ayuda y documentación | Ayuda fácil de encontrar | Textos de ayuda (*tooltips*) en los botones |

- Una **evaluación heurística** consiste en revisar la interfaz con estas reglas y apuntar cada problema, la heurística que incumple y cómo arreglarlo.

---

## 3. Accesibilidad

**En una frase:** la accesibilidad se consigue con normas concretas: buen contraste, todo usable con el teclado y cada control con un nombre.

**Lo que tienes que saber**

- La referencia son las pautas **WCAG** (*Web Content Accessibility Guidelines*), del W3C (*World Wide Web Consortium*), con cuatro principios: la información tiene que ser **perceptible**, la interfaz **operable**, el contenido **comprensible** y el código **robusto** (que funcione con las ayudas técnicas). Tienen tres niveles: **A**, **AA** (el que se suele exigir) y **AAA**.
- **Contraste:** el texto normal necesita una relación de al menos **4,5:1** con el fondo (nivel AA). Se comprueba con herramientas como el comprobador de contraste de WebAIM.
- **Teclado:** todo se tiene que poder hacer sin ratón. Hacen falta un **orden de tabulación** lógico, **atajos** con `&` en las etiquetas (`&Título` es `Alt+T`), el **buddy** de cada etiqueta (el campo al que lleva su atajo) y que `Tab` no se quede atrapado en un campo de texto o una tabla.
- **Nombres accesibles:** cada control tiene que tener un nombre que lea el lector de pantalla (`accessibleName`), sobre todo los que solo tienen icono.
- **No depender solo del color:** un error no se indica solo en rojo; también con un texto.

**Compara**

| Problema | Quién lo sufre | Solución en Qt |
|---|---|---|
| Poco contraste | Personas con baja visión, o con mucha luz en la pantalla | Cambiar los colores hasta 4,5:1 |
| No se puede usar sin ratón | Personas con movilidad reducida o que usan lector de pantalla | Orden de tabulación, `&`, *buddy*, atajos |
| Un botón con solo un icono | Personas que usan lector de pantalla | `accessibleName` y *tooltip* |

---

## 4. Estándares

**En una frase:** seguir los estándares hace que la interfaz se entienda a la primera, porque funciona como las que ya se conocen.

**Lo que tienes que saber**

- **ISO 9241:** norma internacional de la ISO (Organización Internacional de Normalización) de ergonomía de la interacción; define la usabilidad como eficacia, eficiencia y satisfacción.
- **WCAG 2.2:** las pautas de accesibilidad del W3C. En Europa se exigen a través de la norma europea (EN) **EN 301 549**, y en España, a las webs y aplicaciones del sector público, con el **Real Decreto 1112/2018**.
- Las **guías de cada sistema** (Windows, macOS, GNOME, Material Design) fijan menús, atajos y aspecto habituales.
- Seguir los estándares reduce lo que hay que aprender, evita errores y, en accesibilidad, a veces es obligatorio.

---

## 5. Distribuir los controles, elegirlos y darles aspecto

**En una frase:** cada control en su sitio, el adecuado para cada dato, legible y con mensajes claros.

**Lo que tienes que saber**

- **Distribución:** agrupar lo relacionado, alinear, seguir el orden de lectura (de arriba abajo y de izquierda a derecha) y dejar los botones principales donde se esperan (Aceptar y Cancelar, abajo a la derecha). En Qt, con **layouts**, para que se adapte al cambiar el tamaño.
- **Elegir el control:**

| Dato | Control (Qt) |
|---|---|
| Texto de una línea | `QLineEdit` |
| Texto largo | `QTextEdit` / `QPlainTextEdit` |
| Uno entre pocas opciones fijas | `QComboBox` o `QRadioButton` |
| Sí o no | `QCheckBox` |
| Un número en un rango | `QSpinBox` |
| Una fecha | `QDateEdit` |
| Una lista de registros | `QTableView` |

- **Aspecto:** pocos colores y con buen contraste, una o dos tipografías legibles y tamaños suficientes. El color destaca lo importante, no decora.
- **Mensajes:** breves, en el idioma del usuario, que digan qué ha pasado y qué hacer («Falta el título», no «Error 23»). Si piden confirmación, que se vea qué se va a hacer («¿Eliminar la incidencia 4?»).

---

## 6. Menús, barras de herramientas y atajos

**En una frase:** cada orden de la aplicación está en el menú, en la barra de herramientas y en un atajo, y en los tres sitios es la misma.

**Lo que tienes que saber**

- Los **menús** siguen el orden estándar: *Archivo* (Nuevo, Guardar, Salir), *Editar*, *Ver*… y *Ayuda* al final.
- La **barra de herramientas** lleva las órdenes más usadas; el resto, solo en el menú.
- Los **atajos** son los habituales: `Ctrl+N` (nuevo), `Ctrl+S` (guardar), `Supr` (eliminar), `Ctrl+Q` (salir).
- Una orden que no se puede hacer en ese momento se **desactiva**, en el menú y en la barra a la vez.
- En Qt, todo esto es una **`QAction`**: una sola acción con su texto, su atajo y su estado, puesta en el menú y en la barra (UD2).

---

## 7. Evaluar la usabilidad y la accesibilidad

**En una frase:** la usabilidad se comprueba revisando la interfaz con reglas y viendo a personas reales usarla.

**Lo que tienes que saber**

- **Evaluación heurística:** una o varias personas revisan la interfaz con las heurísticas de Nielsen y las pautas de accesibilidad, y apuntan cada problema, su gravedad y la mejora.
- **Prueba con usuarios:** una persona hace tareas concretas («crea una incidencia sin usar el ratón») mientras **piensa en voz alta**, sin recibir ayuda. Se apunta si lo consigue, dónde duda y qué falla.
- **Bocetos y prototipos** (*wireframes*, con herramientas como diagrams.net o Figma): se prueban antes de programar, cuando cambiar algo es barato.
- **Herramientas de comprobación:** comprobadores de contraste, y probar la aplicación entera solo con el teclado y con un lector de pantalla.

**Compara**

| | Evaluación heurística | Prueba con usuarios |
|---|---|---|
| Quién | Personas que conocen las reglas | Personas que van a usar la aplicación |
| Qué encuentra | Problemas que incumplen reglas conocidas | Problemas reales, que a veces nadie había previsto |
| Coste | Bajo | Algo mayor |

---

## 8. Tipos de discapacidad y criterios de WCAG 2.2

**En una frase:** cada criterio de las WCAG 2.2 quita una barrera concreta a un grupo de personas; saber quién la sufre ayuda a saber qué hay que comprobar.

**Lo que tienes que saber**

- Las **WCAG 2.2** (*Web Content Accessibility Guidelines*, pautas de accesibilidad para el contenido web) son la versión actual de las pautas del W3C (*World Wide Web Consortium*), y también se aplican a las aplicaciones de escritorio. Cada pauta tiene **criterios de conformidad** numerados (1.4.3, 2.1.1…), cada uno con su nivel: cumplir el **AA** es cumplir todos los de nivel A y todos los de nivel AA.
- Las discapacidades se suelen agrupar en **visuales** (ceguera, baja visión, no distinguir bien los colores), **auditivas**, **motrices** (no poder usar el ratón, temblores) y **cognitivas** (dificultad para leer, recordar o concentrarse). Muchas barreras las sufre también quien tiene una limitación **temporal** (un brazo escayolado) o de **situación** (el sol sobre la pantalla, un sitio con ruido).
- **Texto grande:** el que tiene al menos 18 puntos (unos 24 píxeles), o 14 puntos en negrita. Le basta un contraste de **3:1**; al texto normal, **4,5:1**.

| Tipo | Qué necesita | Criterios de WCAG 2.2 que lo cubren |
|---|---|---|
| Visual | Un lector de pantalla que diga qué es cada cosa; poder ampliar; buen contraste; que nada dependa solo del color | 1.1.1 Contenido no textual (A) · 1.4.1 Uso del color (A) · 1.4.3 Contraste mínimo (AA) · 1.4.4 Cambio de tamaño del texto, hasta el 200 % (AA) · 1.4.11 Contraste no textual, 3:1 en bordes, iconos y foco (AA) · 4.1.2 Nombre, función, valor (A) |
| Auditiva | Que ningún aviso sea solo un sonido; subtítulos en los vídeos | 1.2.2 Subtítulos grabados (A) |
| Motriz | Hacerlo todo con el teclado, sin quedarse atrapado y viendo dónde está el foco; objetivos que no sean diminutos | 2.1.1 Teclado (A) · 2.1.2 Sin trampas para el foco del teclado (A) · 2.4.7 Foco visible (AA) · 2.5.8 Tamaño del objetivo, al menos 24 × 24 píxeles (AA) |
| Cognitiva | Etiquetas e instrucciones claras; errores explicados con palabras | 3.3.1 Identificación de errores (A) · 3.3.2 Etiquetas o instrucciones (A) |

- Las pautas completas, en inglés: [WCAG 2.2](https://www.w3.org/TR/WCAG22/). Un resumen en español: [Sumario de WCAG 2](https://www.w3.org/WAI/standards-guidelines/wcag/es).

**En el libro:** Síntesis, *Desarrollo de interfaces*, cap. 7, apartado 7.3 «Accesibilidad» (el W3C y los tipos de discapacidad).

---

## 9. La gravedad de un problema de usabilidad

**En una frase:** no todos los problemas valen lo mismo; la gravedad dice cuáles hay que arreglar primero.

**Lo que tienes que saber**

- La escala más usada es la de **Jakob Nielsen**, de 0 a 4:

| Gravedad | Qué quiere decir |
|---|---|
| 0 | No es un problema de usabilidad |
| 1 | Solo estético: se arregla si sobra tiempo |
| 2 | Menor: se arregla, con prioridad baja |
| 3 | Grave: es importante arreglarlo, con prioridad alta |
| 4 | Catástrofe: hay que arreglarlo antes de que la aplicación se use |

- La gravedad sale de tres cosas: la **frecuencia** (¿pasa a menudo o rara vez?), el **impacto** (¿cuesta superarlo o impide terminar la tarea?) y la **persistencia** (¿se aprende a evitarlo o molesta cada vez?).
- Ejemplo: perder lo escrito al cerrar sin que la aplicación pregunte es un 4 (impide, pasa a cualquiera y no tiene arreglo); un icono algo desalineado, un 1.
- La explicación original, en inglés: [Severity Ratings for Usability Problems](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/), de Nielsen Norman Group.

---

## 10. La prueba con usuarios, paso a paso

**En una frase:** se prepara un guion con tareas, se observa a personas reales hacerlas sin ayudarlas, se apunta lo que pasa y se decide qué cambiar.

**Lo que tienes que saber**

1. **Para quién y para qué.** Se decide qué se quiere averiguar («¿encuentran cómo reservar?») y con qué personas: las que van a usar la aplicación, no quien la ha hecho.
2. **Las tareas.** Cada tarea es algo que la persona querría hacer de verdad, escrito **sin decir cómo** ni usar las palabras de los botones: «consigue que te guarden el libro», no «pulsa Reservar».
3. **El guion.** El texto que se lee al empezar, igual para todas: se prueba la aplicación, no a la persona; se pide que **piense en voz alta**; y se avisa de que no se le va a ayudar. Después, las tareas, una a una, y unas preguntas finales.
4. **Los papeles.** Quien **facilita** lee el guion y da las tareas; quien **observa** apunta, en cada tarea, si se consigue, cuánto tarda, dónde duda y lo que dice. Ninguno ayuda: si alguien se atasca más de un minuto, la tarea cuenta como no conseguida y se pasa a la siguiente.
5. **Los problemas.** Lo observado se convierte en una lista de problemas, cada uno con su heurística o criterio, su **gravedad** (apartado 9) y a cuántas personas les ha pasado.
6. **La mejora.** Se cambia el diseño empezando por lo más grave y se vuelve a probar la tarea en la que salió el problema.

**Compara**

| | Lo que se apunta | Lo que no se hace |
|---|---|---|
| Durante la prueba | Lo que la persona hace y dice, tal cual | Explicar, señalar la pantalla, corregir |
| Después | Problemas, gravedad, mejora | Culpar a la persona («no se ha fijado») |

**En el libro:** Síntesis, *Desarrollo de interfaces*, cap. 7, apartado 7.4 «Análisis y verificación de la usabilidad» (evaluación heurística y test con usuarios).
