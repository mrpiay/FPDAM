# DI · Proyecto guiado · valora

**Para descargar:**

- La [plantilla](valora-plantilla.zip): la carpeta `valora`, con `requirements.txt`, `pytest.ini` y, en `pasos/`, los archivos de cada semana tal como quedan al terminarla (ver [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)).
- El [proyecto terminado](valora-terminado.zip), para compararlo con el propio al final: es el código de la semana 12. También se descomprime en una carpeta `valora`; para no pisar la propia, va aparte: `Expand-Archive "$HOME\Downloads\valora-terminado.zip" C:\dam\di\terminado`.

Ninguno de los dos zips trae el entorno virtual (`.venv`), la base de datos (`valora.db`) ni el modelo de gestos (`gesture_recognizer.task`): se crean o se descargan en el ordenador de cada estudiante.

## Introducción

**valora** es el proyecto de la 1ª evaluación: una aplicación de escritorio, en Python con PySide6, que recoge valoraciones **anónimas** de un módulo. Cada valoración da de 1 a 5 estrellas al **docente**, a los **materiales** y a las **clases**. La aplicación las guarda en una base de datos SQLite y muestra un resumen: la media de cada categoría y una **nota global** en la que cada categoría cuenta según su **peso**, en %. Los pesos se cambian en un diálogo. Al final, también se valora con **gestos de la mano** ante la cámara.

Se presenta entero en la semana 1, con lo que tiene que hacer y sus requisitos, y **se construye semana a semana**: cada semana, después de las actividades de su tema, se añade a valora lo que ese tema permite hacer. En las semanas 1 y 2 se diseña, sin código; en la 3 es una ventana con tres números y su media; en la 4 guarda en SQLite; en la 5 es una ventana principal con menú, diálogo y estilo; en la 6 se prueba con usuarios; en la 8 se dibuja en Qt Designer; en la 9 tiene una tabla y estrellas propias; en la 10, pruebas y ajustes que se recuerdan; en la 11, gestos; y en la 12, pruebas de integración y documentación. En la semana 13, cada equipo lo amplía con una interacción natural propia, y en la 14 la defiende.

Cada semana dice **qué se consigue**, **lo que hay que saber** (con el enlace a los apuntes y a la actividad de ese tema) y **qué hay que hacer**, con el código en desplegables. Las semanas con código explican **qué cambia y por qué**. Después, **Comprueba que…** dice qué tiene que pasar, con datos concretos, y **Hazlo tú** propone un cambio pequeño para hacer sin ayuda, con su solución en un desplegable, para mirarla **después** de intentarlo.

- El examen parcial **P1** pregunta por lo hecho en valora hasta la semana 6; el **P2**, por todo.
- La prueba práctica del examen final es una ampliación de valora: algo nuevo, sin solución previa, sobre este mismo código.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada semana («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Qué hay que construir](#parte-1--qué-hay-que-construir)
  - [1. Qué hace la aplicación](#1-qué-hace-la-aplicación)
  - [2. Los requisitos](#2-los-requisitos)
  - [3. Cómo crece, semana a semana](#3-cómo-crece-semana-a-semana)
- [Parte 2 · Semana a semana](#parte-2--semana-a-semana)
  - [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)
  - [Semana 1 · Para quién es valora y qué tiene que hacer](#semana-1--para-quién-es-valora-y-qué-tiene-que-hacer)
  - [Semana 2 · El diseño: wireframe, mockup y prototipo](#semana-2--el-diseño-wireframe-mockup-y-prototipo)
  - [Semana 3 · La primera ventana](#semana-3--la-primera-ventana)
  - [Semana 4 · El formulario, SQLite y las capas](#semana-4--el-formulario-sqlite-y-las-capas)
  - [Semana 5 · La ventana principal, el diálogo de pesos y el estilo](#semana-5--la-ventana-principal-el-diálogo-de-pesos-y-el-estilo)
  - [Semana 6 · La prueba con usuarios y las mejoras](#semana-6--la-prueba-con-usuarios-y-las-mejoras)
  - [Semana 8 · La ventana en Qt Designer](#semana-8--la-ventana-en-qt-designer)
  - [Semana 9 · La tabla y las estrellas](#semana-9--la-tabla-y-las-estrellas)
  - [Semana 10 · Pruebas, ajustes que se recuerdan y documentación](#semana-10--pruebas-ajustes-que-se-recuerdan-y-documentación)
  - [Semana 11 · Valorar con gestos de la mano](#semana-11--valorar-con-gestos-de-la-mano)
  - [Semana 12 · Pruebas de integración, manual y datos](#semana-12--pruebas-de-integración-manual-y-datos)
  - [Semana 13 · El proyecto integrado en equipo](#semana-13--el-proyecto-integrado-en-equipo)
  - [Semana 14 · La defensa](#semana-14--la-defensa)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Calificación](#calificación)

---

# Parte 1 · Qué hay que construir

## 1. Qué hace la aplicación

Así es valora al terminar la semana 12, de arriba abajo:

```
┌ valora ─────────────────────────────────────────────┐
│ Valoración                                          │  menú: Guardar valoración (Ctrl+S), Pesos… (Ctrl+P),
│ [Guardar valoración] [Pesos]                        │        Gestos de la mano (Ctrl+G), Salir (Ctrl+Q)
│ ┌ Nueva valoración ───────────────────────────────┐ │
│ │ Docente:     ★★★★☆  4                           │ │  cinco estrellas por categoría: clic, teclas 1 a 5,
│ │ Materiales:  ★★★☆☆  3                           │ │  flechas, Inicio y Fin, o gestos de la mano
│ │ Clases:      ☆☆☆☆☆  –                           │ │
│ │                          [ Guardar valoración ] │ │  activo solo con las tres notas
│ └─────────────────────────────────────────────────┘ │
│ ┌ Resumen ────────────────────────────────────────┐ │
│ │ 2 valoraciones                                  │ │
│ │ Docente: 3.0                                    │ │  la media de cada categoría
│ │ Materiales: 3.0                                 │ │
│ │ Clases: 4.0                                     │ │
│ │ Pesos: Docente 40 % · Materiales 30 % · …       │ │  los pesos con que se calcula (sigue: Clases 30 %)
│ │ Nota global: 3.3                                │ │
│ └─────────────────────────────────────────────────┘ │
│ ┌ Valoraciones ───────────────────────────────────┐ │
│ │ Nº │ Docente │ Materiales │ Clases              │ │  un clic en una cabecera ordena por esa columna
│ │  1 │    4    │     3      │   5                 │ │
│ │  2 │    2    │     3      │   3                 │ │
│ └─────────────────────────────────────────────────┘ │
│ Valoración guardada                                 │  barra de estado
└─────────────────────────────────────────────────────┘
```

- Al abrir, el resumen y la tabla enseñan lo que hay guardado. Si no hay nada, «Aún no hay valoraciones».
- Una valoración se guarda con las tres notas: «Guardar valoración», `Intro` o `Ctrl + S`. Las estrellas se vacían para la siguiente persona, y el resumen y la tabla se actualizan.
- La nota global es la media ponderada de las tres medias: con medias 3.0, 3.0 y 4.0 y pesos 40, 30 y 30 %, (3.0 · 40 + 3.0 · 30 + 4.0 · 30) / 100 = 3.3.
- **Pesos…** abre un diálogo con los tres pesos. «Aceptar» solo se activa si suman 100; si no, el diálogo dice cuánto falta o sobra. valora recuerda los pesos y el tamaño de la ventana al volver a abrirla.
- **Gestos de la mano** enciende la cámara: pulgar arriba y abajo suben y bajan una estrella, victoria pasa a la categoría siguiente, el puño quita la nota y la palma abierta guarda. Todo lo que se hace con gestos se puede hacer con el teclado y con el ratón.

## 2. Los requisitos

| Nº | Requisito | Semana |
|---|---|---|
| R1 | **Diseño centrado en las personas usuarias:** valora tiene un documento de diseño, `diseno.md`, con para quién es, sus tareas, un prototipo y los criterios de accesibilidad que se comprueban, y se ha probado con usuarios antes de seguir. | 1, 2 y 6 |
| R2 | Al abrir, muestra el **resumen** de lo guardado. Si aún no hay ninguna valoración, dice «Aún no hay valoraciones» y las medias salen con una raya. | 4 |
| R3 | Cada categoría tiene una **nota de 1 a 5**, que no admite otro valor. «Guardar valoración» está **desactivado** hasta que las tres categorías tienen nota. | 3, 4 y 9 |
| R4 | **Guardar** una valoración la escribe en la base de datos SQLite, vacía el formulario para la siguiente persona y actualiza el resumen. Las valoraciones son **anónimas**: solo tres notas. | 4 |
| R5 | El **resumen** dice cuántas valoraciones hay, la media de cada categoría y la nota global ponderada, con un decimal. Los pesos de partida son 40, 30 y 30 %. | 4 y 6 |
| R6 | Un **diálogo de pesos** cambia los tres pesos, que tienen que sumar 100: si no, dice cuánto falta o sobra y no deja aceptar. Al aceptar, la nota global se recalcula. | 5 |
| R7 | Una **ventana principal** con menú, barra de herramientas con iconos, atajos de teclado y barra de estado. Se usa entera con el teclado, cada control tiene su nombre accesible y los textos tienen un contraste de al menos 4,5:1. | 5 y 6 |
| R8 | La ventana se **dibuja en Qt Designer**, y una **tabla** con todas las valoraciones se ordena al hacer clic en una cabecera. | 8 y 9 |
| R9 | Las notas se eligen con **estrellas**, un componente propio, `SelectorNota`, con el ratón y con el teclado. | 9 |
| R10 | valora **recuerda** los pesos y el tamaño de la ventana, y tiene **pruebas automáticas** del modelo y del componente, que está documentado. | 10 |
| R11 | Se puede valorar con **gestos de la mano**, como alternativa al teclado y al ratón, nunca como única forma. | 11 |
| R12 | Tiene **pruebas de integración** que sirven de pruebas de regresión, un **manual de usuario** (`MANUAL.md`) y la descripción de sus **datos** (`DATOS.md`). | 12 |

## 3. Cómo crece, semana a semana

| Semana | Temas de la semana | Lo que se añade a valora |
|---|---|---|
| 1 | Usabilidad y experiencia de usuario; las heurísticas de Nielsen | Para quién es, sus tareas y sus requisitos, en `diseno.md` |
| 2 | Accesibilidad; del wireframe al mockup y al prototipo; color, tipografía e iconos | El wireframe, el mockup y el prototipo en Penpot, la paleta y los criterios de accesibilidad |
| 3 | Herramientas; `QApplication`; controles y layouts; señales y slots; PyInstaller | La primera ventana, por código: tres notas, un botón y su media |
| 4 | Formularios y políticas de tamaño; SQLite desde Python; la inyección SQL | El formulario, la base de datos y el resumen, repartidos en capas: modelo, almacén y ventana |
| 5 | La ventana principal; diálogos; iconos en un archivo de recursos; QSS | Menú, barra de herramientas, atajos, barra de estado, el diálogo de pesos, iconos y la hoja de estilo |
| 6 | La prueba con usuarios; evaluar la usabilidad y la accesibilidad | La prueba con usuarios y tres mejoras |
| 7 | Examen parcial P1 | — |
| 8 | Qt Designer; el archivo `.ui` y `pyside6-uic` | La misma ventana, dibujada en Qt Designer, con la lógica aparte |
| 9 | Model/View; un componente propio; ratón, teclado y foco; Promote to | La tabla de valoraciones y las estrellas, `SelectorNota` |
| 10 | Pruebas con pytest-qt; `QSettings`; documentar | Las pruebas del modelo y del componente, los ajustes que se recuerdan y la documentación del componente |
| 11 | Interfaces naturales; la cámara en Qt; los gestos de la mano | Valorar con gestos de la mano |
| 12 | Voz, cuerpo y realidad aumentada; probar y documentar una aplicación | Las pruebas de integración y de regresión, `MANUAL.md` y `DATOS.md` |
| 13 | Proyecto integrado; examen parcial P2 | Cada equipo amplía valora con una interacción natural propia |
| 14 | Defensa del proyecto integrado | La defensa |

---

# Parte 2 · Semana a semana

Cada semana deja una aplicación que se ejecuta. Intenta cada semana con lo que dicen **Lo que hay que saber** y **Qué hay que hacer**; cuando se cumpla todo lo de **Comprueba que…**, compara tu código con el de `pasos/`. No pases a la siguiente hasta que se cumpla.

## Cómo se trabaja con la plantilla

La [plantilla](valora-plantilla.zip) es la carpeta `valora`, con esto:

```
valora
├── requirements.txt        las librerías, con su versión
├── pytest.ini              para que pytest no entre en pasos/ ni en .venv/
└── pasos
    ├── semana03            los archivos tal como quedan al terminar la semana 3
    ├── semana04            … la semana 4
    ├── …
    └── semana12            … la semana 12: la aplicación terminada
```

- La plantilla se descomprime en `C:\dam\di`, en la semana 1. Todo se hace en Windows, en PowerShell, desde la carpeta `C:\dam\di\valora`, con el entorno virtual activado (la línea empieza por `(.venv)`).
- `pasos/semanaNN/` tiene **todos los archivos, completos, tal como quedan al terminar esa semana**. Las semanas 1, 2, 6 y 13 tienen trabajo de diseño o de prueba, que va en `diseno.md`, en la carpeta `valora`; `pasos/` solo tiene código. Las semanas 6 y 13 también cambian código.
- Cada semana **se escribe el código en la carpeta `valora`**, con lo que dice «Qué hay que hacer». Para comparar un archivo propio con el de la plantilla, se seleccionan los dos en el Explorador de VS Code (`Ctrl` + clic) y, con el botón derecho, **Compare Selected**.
- Algunos archivos no se escriben: se copian de `pasos/` (los iconos de la semana 5) o se generan con una orden (`recursos_rc.py` con `pyside6-rcc` y `ui_ventana.py` con `pyside6-uic`). Cada semana dice cuáles.
- **Cada semana parte de cómo quedó la anterior.** Para retomarlo en otra semana (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), se copian los archivos de la semana anterior encima de los propios. Por ejemplo, para seguir en la semana 9 se parte de la 8:

  ```powershell
  cd C:\dam\di\valora
  Copy-Item pasos\semana08\* . -Recurse -Force
  ```

  `valora.db`, `diseno.md` y `.venv` no están en `pasos/`, así que no se pisan.
- La aplicación se ejecuta siempre desde la carpeta `valora`, con `python main.py`. Los archivos de `pasos/` no se ejecutan: solo se leen y se copian. Desde la semana 10, las pruebas se ejecutan con `python -m pytest -v`, y `pytest.ini` hace que no entren en `pasos/`.
- **Los `import` no se escriben a mano.** Al usar una clase que aún no está importada, VS Code la subraya: con el cursor encima, `Ctrl + .` propone el `import`. En los desplegables, los archivos completos llevan sus `import` para poder compararlos.


## Semana 1 · Para quién es valora y qué tiene que hacer

**Qué se consigue.** La carpeta `C:\dam\di\valora` con la plantilla, y en ella `diseno.md`, el documento de diseño de valora, con para quién es, sus tareas y sus requisitos.

**Lo que hay que saber.**

- Es lo de la actividad [A11 · Heurísticas de Nielsen](../../UD1-diseno-usabilidad-y-accesibilidad/actividades/A11-heuristicas-de-nielsen.md): una interfaz se diseña para quien la va a usar, con las tareas que esa persona quiere hacer. Repasa [UD1, apartado 1](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#1-usabilidad-accesibilidad-y-experiencia-de-usuario).
- Un **perfil** describe a una persona concreta que usará la aplicación: quién es, en qué situación la usa y qué necesita. Entre esas personas hay también quien tiene una discapacidad **visual**, **auditiva**, **motriz** o **cognitiva**. Repasa [UD1, apartado 8](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22).
- Una **tarea** es algo que la persona quiere conseguir («dejar mi valoración del módulo»), no un botón que pulsa.
- Las **heurísticas de Nielsen** son diez reglas para revisar una interfaz; un buen requisito ya cumple alguna. Repasa [UD1, apartado 2](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).

**Qué hay que hacer.**

1. Descarga la [plantilla](valora-plantilla.zip) y, en PowerShell, descomprímela en `C:\dam\di` y abre la carpeta en VS Code:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di
   Expand-Archive "$HOME\Downloads\valora-plantilla.zip" C:\dam\di
   cd C:\dam\di\valora
   code .
   ```

2. Lee la [Parte 1](#parte-1--qué-hay-que-construir) entera: qué hace valora, sus requisitos y cómo crece.
3. En la carpeta `valora`, crea `diseno.md` con tres apartados:
   - `## Para quién`: tres perfiles, U1 a U3, cada uno con quién es, cuándo y dónde usa valora y qué necesita de ella. Al menos uno tiene una discapacidad.
   - `## Tareas`: las cuatro tareas de valora, T1 a T4 (valorar el módulo, consultar el resumen, cambiar los pesos y valorar con gestos), cada una con quién la hace y cada cuánto.
   - `## Requisitos`: la tabla de requisitos de la Parte 1, R1 a R12, con una columna más, «Heurística», que se rellena en **Hazlo tú**.

<details><summary>Un ejemplo de los dos primeros apartados</summary>

```markdown
# valora · Diseño

## Para quién

| Perfil | Quién es | Cuándo y dónde usa valora | Qué necesita |
|---|---|---|---|
| U1 | Marta, 19 años, estudiante de 2º. Usa el ordenador a diario | Al final de la última clase de la semana, en el ordenador del aula, con prisa | Valorar en menos de un minuto, sin leer instrucciones |
| U2 | Iván, 22 años, estudiante. Es ciego y usa el lector de pantalla NVDA | En el mismo momento, en el ordenador del aula con NVDA | Hacerlo todo con el teclado, y que cada control diga qué es y qué nota tiene |
| U3 | El docente del módulo | Al terminar cada unidad, en su ordenador | Ver de un vistazo cuántas valoraciones hay y la nota de cada categoría, y decidir cuánto cuenta cada una |

## Tareas

| Tarea | Qué quiere conseguir | Quién | Cada cuánto |
|---|---|---|---|
| T1 | Dejar su valoración del módulo, sin que se sepa quién es | U1 y U2 | Una vez por semana |
| T2 | Saber qué tal se valora el módulo | U3 | Al terminar cada unidad |
| T3 | Que una categoría cuente más que las otras en la nota global | U3 | Pocas veces |
| T4 | Valorar sin tocar el teclado ni el ratón | U1, desde lejos, o quien no puede usar bien las manos con el ratón | Una vez por semana |
```

</details>

**Comprueba que…**

- `C:\dam\di\valora` tiene `requirements.txt`, `pytest.ini` y `pasos`, y `pasos` tiene nueve carpetas, de `semana03` a `semana12` (la 7 no tiene código).
- `diseno.md` tiene los tres apartados: tres perfiles, al menos uno con una discapacidad; las cuatro tareas, escritas como lo que se quiere conseguir, sin nombres de botones; y los doce requisitos.

**Hazlo tú.** En la columna «Heurística» de los requisitos, escribe qué heurística de Nielsen cumple R2, R3, R4, R6 y R7, y por qué, en una línea.

<details><summary>Solución</summary>

| Requisito | Heurística | Por qué |
|---|---|---|
| R2 | 1. Visibilidad del estado del sistema | Al abrir se ve lo que hay guardado; sin nada, lo dice («Aún no hay valoraciones») en lugar de enseñar ceros |
| R3 | 5. Prevención de errores | No se puede escribir una nota fuera de 1 a 5, y no se puede guardar una valoración a medias |
| R4 | 1. Visibilidad del estado del sistema | Al guardar, el formulario se vacía y el resumen cambia: se ve que se ha guardado |
| R6 | 9. Ayudar a reconocer y corregir errores (y 5. Prevención de errores) | El diálogo dice cuánto falta o sobra para 100, y no deja aceptar unos pesos que no valen |
| R7 | 7. Flexibilidad y eficiencia (y 4. Coherencia y estándares) | Los atajos aceleran a quien tiene práctica; `Ctrl + S` guarda, como en cualquier programa |

</details>

## Semana 2 · El diseño: wireframe, mockup y prototipo

**Qué se consigue.** El diseño de valora en Penpot: el wireframe y el mockup de la ventana principal y del diálogo de pesos, y un prototipo navegable entre los dos. En `diseno.md`, la paleta con su contraste, el enlace al prototipo y los criterios de accesibilidad que se comprobarán en la aplicación.

**Lo que hay que saber.**

- Es lo de las actividades [A12 · Auditoría de accesibilidad](../../UD1-diseno-usabilidad-y-accesibilidad/actividades/A12-auditoria-de-accesibilidad.md) y [A13 · Del wireframe al mockup](../../UD1-diseno-usabilidad-y-accesibilidad/actividades/A13-del-wireframe-al-mockup.md).
- El **wireframe** decide qué hay en cada pantalla y dónde, en gris; el **mockup**, cómo se ve, con colores, tipografía e iconos; el **prototipo** enlaza las pantallas para probar la navegación. Repasa [Del boceto al prototipo](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#1-del-boceto-al-prototipo) y [Penpot, paso a paso](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#10-penpot-paso-a-paso).
- El texto necesita al menos **4,5:1** de contraste con su fondo, y los bordes, los iconos y la marca del foco, **3:1**. Se mide con el [comprobador de WebAIM](https://webaim.org/resources/contrastchecker/). Repasa [El color y la tipografía](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#7-el-color-y-la-tipografía).
- Los criterios de WCAG 2.2 que se comprueban en una aplicación de escritorio son, sobre todo, el contraste, el teclado, el foco visible y los nombres para el lector de pantalla. Repasa [UD1, apartado 3](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad) y [apartado 8](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22).
- Una pantalla también se diseña **vacía**: lo que se ve antes de que haya datos. Repasa [Los estados de una pantalla](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#9-los-estados-de-una-pantalla-vacío-cargando-y-error).

**Qué hay que hacer.**

1. En Penpot, crea en **Drafts** el archivo `valora`, con dos páginas: «Wireframe» y «Mockup».
2. En «Wireframe», dibuja en gris tres tableros, con las zonas del dibujo de la [Parte 1](#1-qué-hace-la-aplicación):
   - «Principal · vacía»: el menú, la barra de herramientas, «Nueva valoración» con las tres categorías y el botón, «Resumen» con «Aún no hay valoraciones», la tabla vacía y la barra de estado;
   - «Principal · con datos»: lo mismo con dos valoraciones guardadas;
   - «Pesos»: el diálogo con los tres pesos, el aviso de cuánto falta o sobra, «Aceptar» y «Cancelar».
3. En «Mockup», duplica los tres tableros y dales color con esta paleta, que es la que usará la hoja de estilo de la semana 5. Añade un cuarto tablero, «Pesos · no suman 100», con el aviso en rojo y «Aceptar» desactivado.

   | Uso | Color | Sobre | Contraste |
   |---|---|---|---|
   | Fondo de la ventana | `#f5f5f5` | — | — |
   | Texto | `#1a1a1a` | `#f5f5f5` | 15,96:1 |
   | Botón: fondo, y su texto blanco | `#1f5fbf` | texto `#ffffff` | 6,09:1 |
   | Botón con el ratón encima | `#174a94` | texto `#ffffff` | 8,59:1 |
   | Borde de los recuadros | `#767676` | `#f5f5f5` | 4,17:1 |
   | Botón desactivado: texto y borde discontinuo | `#595959` | `#ebebeb` | (Hazlo tú) |
   | Aviso | `#b3261e` | `#f5f5f5` | (Hazlo tú) |

4. Convierte el mockup en un prototipo: «Pesos» en «Principal · con datos» abre «Pesos», y «Aceptar» y «Cancelar» vuelven a la principal. Comprueba la navegación en el **View mode** (▶) y copia el enlace para compartir.
5. En `diseno.md`, añade `## Diseño` con el enlace al prototipo, la paleta y esta tabla de los criterios que se comprobarán en la aplicación:

   | Criterio de WCAG 2.2 | Qué se comprobará en valora | Semana |
   |---|---|---|
   | 1.4.3 Contraste mínimo (AA) | Cada texto de la hoja de estilo con su fondo, 4,5:1 | 5 |
   | 1.4.11 Contraste no textual (AA) | Los bordes y la marca del foco, 3:1 | 5 |
   | 2.1.1 Teclado (A) | Valorar, guardar y cambiar los pesos sin ratón | 5 y 6 |
   | 2.4.7 Foco visible (AA) | Siempre se ve qué control tiene el foco | 6 |
   | 4.1.2 Nombre, función, valor (A) | Cada nota dice su nombre al lector de pantalla | 5 y 6 |
   | 1.4.1 Uso del color (A) | El botón desactivado y el aviso se distinguen sin el color | 5 |

**Comprueba que…**

- El archivo `valora` de Penpot tiene las dos páginas: «Wireframe», con tres tableros, y «Mockup», con cuatro, en los colores de la paleta.
- En el View mode, desde «Principal · con datos», «Pesos» abre el diálogo, y «Aceptar» y «Cancelar» vuelven a la principal.
- «Principal · vacía» dice «Aún no hay valoraciones» y tiene el botón de guardar desactivado.
- En `diseno.md`, `## Diseño` tiene el enlace, la paleta y los seis criterios.

**Hazlo tú.** Completa la columna «Contraste» de las dos últimas filas de la paleta con el comprobador de WebAIM, y di si cada una vale para texto normal.

<details><summary>Solución</summary>

| Uso | Colores | Contraste | ¿Vale para texto normal (4,5:1)? |
|---|---|---|---|
| Botón desactivado | `#595959` sobre `#ebebeb` | 5,88:1 | Sí |
| Aviso | `#b3261e` sobre `#f5f5f5` | 6,00:1 | Sí |

El botón desactivado no se distingue solo por el color: también tiene el borde **discontinuo**, para quien no ve bien la diferencia de gris (criterio 1.4.1).

</details>


## Semana 3 · La primera ventana

**Qué se consigue.** El entorno virtual de valora y su primera ventana, toda en código: tres notas de 1 a 5, una por categoría, un botón y la media de las tres.

**Lo que hay que saber.**

- Es lo de la actividad [A21 · MiniDI: una ventana y su ejecutable](../../UD2-pyside6-y-qt-designer/actividades/A21-minidi-y-su-ejecutable.md): el entorno virtual, `main.py` y una ventana en su propio archivo. Repasa [UD2, apartado 1](../../UD2-pyside6-y-qt-designer/apuntes.md#1-herramientas-y-librerías).
- `main.py` crea la **`QApplication`**, muestra la ventana y entra en el **bucle de eventos** con `app.exec()`: desde ahí, Qt espera clics y teclas y llama a quien los atiende. Repasa [UD2, apartado 9](../../UD2-pyside6-y-qt-designer/apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos).
- La ventana es una clase que hereda de `QWidget`: `self` es la propia ventana, y lo que se guarda en `self.algo` lo ven todos sus métodos. Repasa [UD2, apartado 10](../../UD2-pyside6-y-qt-designer/apuntes.md#10-lo-básico-de-python-para-una-ventana-clases-self-y-métodos).
- Un **`QSpinBox`** con `setRange(1, 5)` no deja escribir otra cosa que un número de 1 a 5. Un **`QFormLayout`** coloca filas de etiqueta y campo: con `addRow("&Docente:", campo)`, `Alt + D` lleva el foco al campo. Repasa [UD2, apartado 3](../../UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts) y [apartado 14](../../UD2-pyside6-y-qt-designer/apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).
- Una **señal** avisa de que algo ha pasado y un **slot** es el método que lo atiende: `boton.clicked.connect(self.calcular_media)`. Repasa [UD2, apartado 4](../../UD2-pyside6-y-qt-designer/apuntes.md#4-señales-y-slots).

**Qué hay que hacer.**

1. En la terminal de VS Code, en `C:\dam\di\valora`, crea el entorno virtual e instala las librerías de `requirements.txt`, como en [A21, paso 1](../../UD2-pyside6-y-qt-designer/actividades/A21-minidi-y-su-ejecutable.md#paso-1--el-proyecto-y-su-entorno). Son las de todo el proyecto: PySide6, pytest y pytest-qt, para las pruebas de la semana 10, y MediaPipe y OpenCV, para los gestos de la semana 11. Tarda unos minutos:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Crea `main.py`, el punto de entrada:

   <details><summary><code>main.py</code></summary>

```python
"""valora: valoraciones anónimas de un módulo.

Se ejecuta desde la carpeta del proyecto, con el entorno virtual activado:
    python main.py
"""
import sys

from PySide6.QtWidgets import QApplication

from ventana import VentanaPrincipal


def main():
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

   </details>

3. Crea `ventana.py`, la ventana, repartida en métodos con nombre: crear los controles, colocarlos, conectar sus señales y calcular la media:

   <details><summary><code>ventana.py</code></summary>

```python
"""La ventana de valora: las tres notas de una valoración, un botón y su media.

Primera versión, toda en código: qué controles hay, cómo se colocan y qué pasa al pulsar.
"""
from PySide6.QtWidgets import QFormLayout, QLabel, QPushButton, QSpinBox, QVBoxLayout, QWidget


class VentanaPrincipal(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("valora")
        # De arriba abajo: los controles, dónde va cada uno y qué hacen
        self.crear_controles()
        self.colocar_controles()
        self.conectar_senales()

    def crear_controles(self):
        self.spin_docente = self.crear_nota()
        self.spin_materiales = self.crear_nota()
        self.spin_clases = self.crear_nota()
        self.boton_media = QPushButton("Calcular la m&edia")
        self.etiqueta_media = QLabel("Media: –")

    def crear_nota(self):
        # Un número del 1 al 5: el QSpinBox no deja escribir letras ni un 7
        spin = QSpinBox()
        spin.setRange(1, 5)
        return spin

    def colocar_controles(self):
        # Cada fila, una etiqueta y su nota; la & hace que Alt + la letra lleve a la nota
        formulario = QFormLayout()
        formulario.addRow("&Docente:", self.spin_docente)
        formulario.addRow("&Materiales:", self.spin_materiales)
        formulario.addRow("&Clases:", self.spin_clases)
        # La ventana, de arriba abajo: el formulario, el botón y la media
        principal = QVBoxLayout(self)
        principal.addLayout(formulario)
        principal.addWidget(self.boton_media)
        principal.addWidget(self.etiqueta_media)

    def conectar_senales(self):
        # Al pulsar el botón (clicked), se llama a calcular_media
        self.boton_media.clicked.connect(self.calcular_media)

    def calcular_media(self):
        notas = [self.spin_docente.value(), self.spin_materiales.value(), self.spin_clases.value()]
        media = sum(notas) / len(notas)
        # :.1f escribe el número con un decimal: 3.6666… sale 3.7
        self.etiqueta_media.setText(f"Media: {media:.1f}")
```

   </details>

4. Ejecuta `python main.py`.

**Qué cambia y por qué.**

- `main.py` solo arranca: crea la aplicación y la ventana y le pasa el control a Qt. Lo que hace valora está en `ventana.py`, y así seguirá: cada semana cambia la ventana, y `main.py` casi nunca.
- El `__init__` de la ventana se lee como un índice: **qué controles hay**, **dónde va cada uno** y **qué pasa con ellos**. Para saber dónde está algo, se busca el método por su nombre.
- `crear_nota` está escrito una vez y se usa tres veces: las tres notas son iguales, y un cambio (el rango) se hace en un solo sitio.
- El `QSpinBox` con `setRange(1, 5)` ya cumple la mitad de R3: no hay que comprobar si alguien escribe un 7 o una letra, porque el control no lo deja.
- La `&` de cada etiqueta y la del botón («Calcular la m&edia») dan los atajos `Alt + D`, `Alt + M`, `Alt + C` y `Alt + E`. Cada letra se usa una sola vez: por eso el botón usa la `e` y no la `m`, que ya es de materiales.
- `f"Media: {media:.1f}"` escribe la media con un decimal: 11 / 3 = 3.666… sale «3.7».

**Comprueba que…**

- Sale la ventana «valora» con tres filas, Docente, Materiales y Clases, cada una con un 1, y debajo el botón y «Media: –».
- Con 4, 3 y 5, al pulsar el botón sale «Media: 4.0»; con 4, 3 y 4, «Media: 3.7».
- Las notas no dejan escribir letras ni un 7, y con la flecha de arriba no pasan de 5.
- `Alt + M` lleva el cursor a materiales y `Alt + C`, a clases; `Alt + E` calcula la media sin tocar el ratón.
- `Tab` recorre docente, materiales, clases y el botón, en ese orden.

**Hazlo tú.** Crea el ejecutable de valora en una carpeta, como en [A21, paso 3](../../UD2-pyside6-y-qt-designer/actividades/A21-minidi-y-su-ejecutable.md#paso-3--el-ejecutable-en-una-carpeta), y ábrelo con doble clic.

<details><summary>Solución</summary>

Con el entorno activado, en `C:\dam\di\valora`:

```powershell
pip install pyinstaller
pyinstaller --windowed --name valora main.py
```

El ejecutable queda en `dist\valora\valora.exe`, junto a las librerías que necesita; la carpeta `dist\valora` entera es lo que se copiaría a otro equipo. `--windowed` evita la ventana negra de la consola. PyInstaller también crea `build` y `valora.spec`, que no hacen falta para ejecutar valora. El ejecutable es una copia: los cambios de las semanas siguientes no llegan a él hasta que se vuelve a crear ([UD2, apartado 20](../../UD2-pyside6-y-qt-designer/apuntes.md#20-el-ejecutable-pyinstaller)).

</details>

## Semana 4 · El formulario, SQLite y las capas

**Qué se consigue.** valora guarda cada valoración en una base de datos SQLite, `valora.db`, y muestra el resumen de todas: cuántas hay, la media de cada categoría y la nota global con los pesos 40, 30 y 30 %. El código está repartido en tres capas: el **modelo** (los datos y los cálculos), el **almacén** (el SQL) y la **ventana**.

**Lo que hay que saber.**

- Es lo de las actividades [A22 · Controles y layouts](../../UD2-pyside6-y-qt-designer/actividades/A22-controles-y-layouts.md) y [A23 · SQLite desde Python](../../UD2-pyside6-y-qt-designer/actividades/A23-sqlite-desde-python.md).
- Un **`QGroupBox`** agrupa controles con un título, y `addStretch()` en un `QHBoxLayout` empuja lo que va detrás a la derecha. Repasa [«Construir la interfaz»](../../UD2-pyside6-y-qt-designer/apuntes.md#construir-la-interfaz-controles-layouts-qt-designer-y-hojas-de-estilo) y [UD2, apartado 21](../../UD2-pyside6-y-qt-designer/apuntes.md#21-rejillas-y-espacio-que-sobra-qgridlayout-stretch-y-sizepolicy).
- **SQLite** guarda toda la base de datos en un archivo. Desde Python: `sqlite3.connect(ruta)`, `execute(sql, valores)`, `fetchall()` (una lista de tuplas), `commit()` y `close()`. Repasa [UD2, apartado 11](../../UD2-pyside6-y-qt-designer/apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas) y [«SQLite, paso a paso»](../../UD2-pyside6-y-qt-designer/apuntes.md#sqlite-paso-a-paso).
- Los valores van siempre con **`?`**, nunca pegados al texto del SQL: así no hay **inyección SQL**. Repasa [UD2, apartado 16](../../UD2-pyside6-y-qt-designer/apuntes.md#16-la-inyección-sql).
- **Por capas:** la ventana importa el modelo y el almacén; el almacén importa el modelo; el modelo no importa a nadie. Una **`dataclass`** es una clase que solo guarda datos, con su `__init__` y su `==` ya hechos. Repasa [UD2, apartado 17](../../UD2-pyside6-y-qt-designer/apuntes.md#17-una-aplicación-por-capas-quién-importa-a-quién-y-la-interfaz-de-un-módulo) y [«Organizar la aplicación»](../../UD2-pyside6-y-qt-designer/apuntes.md#organizar-la-aplicación-capas-lista-recargada-y-dataclass).

**Qué hay que hacer.**

1. Crea `modelo.py`: qué es una valoración (`Valora`), qué son los pesos (`Pesos`) y todos los cálculos. Sin Qt ni SQL:

   <details><summary><code>modelo.py</code></summary>

```python
"""El modelo de valora: qué es una valoración, qué son los pesos y todos los cálculos.

No usa Qt ni SQL: solo Python. La ventana le pide el resumen ya calculado y lo copia.
"""
from dataclasses import dataclass

# ── Las categorías ───────────────────────────────────────────────────────
# El nombre interno (el de las columnas de la base de datos) y el que se ve
CATEGORIAS = ("docente", "materiales", "clases")
NOMBRES = {"docente": "Docente", "materiales": "Materiales", "clases": "Clases"}


# ── Una valoración: una nota de 1 a 5 para cada categoría ────────────────
@dataclass(frozen=True)
class Valora:
    docente: int
    materiales: int
    clases: int

    def nota(self, categoria):
        """La nota de una categoría: valora.nota("docente")."""
        return getattr(self, categoria)


# ── Los pesos: cuánto cuenta cada categoría en la nota global, en % ──────
@dataclass(frozen=True)
class Pesos:
    docente: int = 40
    materiales: int = 30
    clases: int = 30

    def peso(self, categoria):
        return getattr(self, categoria)


# ── El resumen, ya calculado y en texto: la ventana solo lo copia ────────
@dataclass(frozen=True)
class Resumen:
    total: str          # "2 valoraciones"
    medias: dict        # la media de cada categoría, con un decimal: {"docente": "3.0", ...}
    nota_global: str    # la media ponderada, con un decimal: "3.3"


# ── Los cálculos ─────────────────────────────────────────────────────────
def formatear(numero):
    """Un número con un decimal (3.8). Sin número, una raya."""
    return "–" if numero is None else f"{numero:.1f}"


def media(valoras, categoria):
    """La media de una categoría. None si no hay valoraciones."""
    if not valoras:
        return None
    return sum(v.nota(categoria) for v in valoras) / len(valoras)


def nota_global(valoras, pesos):
    """La media ponderada: cada media por su peso, y la suma entre 100.

    Con docente 4.0 (40 %), materiales 3.0 (30 %) y clases 5.0 (30 %):
    (4.0 · 40 + 3.0 · 30 + 5.0 · 30) / 100 = 4.0
    """
    if not valoras:
        return None
    return sum(media(valoras, c) * pesos.peso(c) for c in CATEGORIAS) / 100


def resumir(valoras, pesos):
    """Todo lo que muestra el resumen, ya en texto. Sin valoraciones, las notas son «–»."""
    if not valoras:
        total = "Aún no hay valoraciones"
    else:
        total = f"{len(valoras)} valoraciones"
    medias = {c: formatear(media(valoras, c)) for c in CATEGORIAS}
    return Resumen(total, medias, formatear(nota_global(valoras, pesos)))
```

   </details>

2. Crea `almacen.py`: la tabla `valora` y las dos operaciones, guardar y leer. Todo el SQL de valora está aquí:

   <details><summary><code>almacen.py</code></summary>

```python
"""El almacén de valora: guarda y lee las valoraciones en SQLite.

Aquí está todo el SQL. No usa Qt: la ventana le pide lo que necesita y no sabe cómo se guarda.
"""
import sqlite3
from pathlib import Path

from modelo import Valora

# La base de datos, junto a este archivo, se ejecute desde donde se ejecute
RUTA_BD = Path(__file__).with_name("valora.db")


def ejecutar_sql(sql, valores=()):
    """Ejecuta una consulta y devuelve sus filas: una lista de tuplas, vacía si no hay ninguna."""
    conexion = sqlite3.connect(RUTA_BD)
    try:
        # Cada ? se sustituye por su valor, en orden: los valores nunca se pegan al texto del SQL
        filas = conexion.execute(sql, valores).fetchall()
        conexion.commit()
        return filas
    finally:
        # Siempre, también si la consulta falla: el archivo no queda bloqueado
        conexion.close()


def crear_bd():
    # Una fila por valoración, solo con las tres notas: es anónima.
    # CHECK: la base de datos no acepta una nota fuera de 1 a 5, aunque el código lo intente
    ejecutar_sql("""
        CREATE TABLE IF NOT EXISTS valora (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            docente    INTEGER NOT NULL CHECK (docente BETWEEN 1 AND 5),
            materiales INTEGER NOT NULL CHECK (materiales BETWEEN 1 AND 5),
            clases     INTEGER NOT NULL CHECK (clases BETWEEN 1 AND 5)
        )
    """)


def guardar_valora(valora):
    ejecutar_sql(
        "INSERT INTO valora (docente, materiales, clases) VALUES (?, ?, ?)",
        (valora.docente, valora.materiales, valora.clases),
    )


def leer_valoras():
    """Todas las valoraciones, en el orden en que se guardaron."""
    filas = ejecutar_sql("SELECT docente, materiales, clases FROM valora ORDER BY id")
    # Cada fila es una tupla (4, 3, 5): el * la reparte en los tres datos de Valora
    return [Valora(*fila) for fila in filas]
```

   </details>

3. En `main.py`, crea la tabla antes de la ventana:

   <details><summary><code>main.py</code></summary>

```python
"""valora: valoraciones anónimas de un módulo.

Se ejecuta desde la carpeta del proyecto, con el entorno virtual activado:
    python main.py
"""
import sys

from PySide6.QtWidgets import QApplication

import almacen
from ventana import VentanaPrincipal


def main():
    # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
    almacen.crear_bd()
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

   </details>

4. Reescribe `ventana.py`: el formulario «Nueva valoración» y el «Resumen». La ventana no calcula ni escribe SQL: le pide al almacén lo guardado y al modelo el resumen:

   <details><summary><code>ventana.py</code></summary>

```python
"""La ventana de valora: el formulario de una valoración y el resumen de todas.

Por capas: aquí no hay SQL (está en almacen.py) ni cálculos (están en modelo.py).
La ventana recoge las notas, se las da al almacén y copia el resumen que calcula el modelo.
"""
from PySide6.QtWidgets import (QFormLayout, QGroupBox, QHBoxLayout, QLabel, QPushButton,
                               QSpinBox, QVBoxLayout, QWidget)

import almacen
from modelo import CATEGORIAS, NOMBRES, Pesos, Valora, resumir


class VentanaPrincipal(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("valora")
        self.pesos = Pesos()                    # 40, 30 y 30, los de partida
        self.crear_controles()
        self.colocar_controles()
        self.conectar_senales()
        self.actualizar_resumen()               # al abrir: el resumen de lo guardado

    # ── Los controles ────────────────────────────────────────────────────
    def crear_controles(self):
        # Un diccionario de categoría a control: un bucle recorre las tres sin repetir código
        self.spins = {categoria: self.crear_nota() for categoria in CATEGORIAS}
        self.boton_guardar = QPushButton("&Guardar valoración")
        self.boton_guardar.setEnabled(False)    # hasta que las tres categorías tienen nota
        self.etiqueta_total = QLabel()
        self.etiquetas_media = {categoria: QLabel() for categoria in CATEGORIAS}
        self.etiqueta_global = QLabel()

    def crear_nota(self):
        # De 0 a 5: el 0 es «sin nota» y se ve escrito así, con setSpecialValueText
        spin = QSpinBox()
        spin.setRange(0, 5)
        spin.setSpecialValueText("Sin nota")
        return spin

    # ── Dónde va cada control ────────────────────────────────────────────
    def colocar_controles(self):
        principal = QVBoxLayout(self)
        principal.addWidget(self.crear_grupo_nueva())
        principal.addWidget(self.crear_grupo_resumen())

    def crear_grupo_nueva(self):
        # Una fila por categoría: la etiqueta, con su &, y su nota
        formulario = QFormLayout()
        for categoria in CATEGORIAS:
            formulario.addRow(f"&{NOMBRES[categoria]}:", self.spins[categoria])
        # El espacio elástico empuja el botón a la derecha
        fila = QHBoxLayout()
        fila.addStretch()
        fila.addWidget(self.boton_guardar)
        formulario.addRow(fila)
        grupo = QGroupBox("Nueva valoración")
        grupo.setLayout(formulario)
        return grupo

    def crear_grupo_resumen(self):
        capa = QVBoxLayout()
        capa.addWidget(self.etiqueta_total)
        for etiqueta in self.etiquetas_media.values():
            capa.addWidget(etiqueta)
        capa.addWidget(self.etiqueta_global)
        grupo = QGroupBox("Resumen")
        grupo.setLayout(capa)
        return grupo

    # ── Qué pasa con cada cosa ───────────────────────────────────────────
    def conectar_senales(self):
        for spin in self.spins.values():
            spin.valueChanged.connect(self.actualizar_guardar)
        self.boton_guardar.clicked.connect(self.guardar)

    def actualizar_guardar(self):
        """«Guardar» solo se activa cuando las tres categorías tienen nota."""
        completo = all(spin.value() > 0 for spin in self.spins.values())
        self.boton_guardar.setEnabled(completo)

    def guardar(self):
        notas = [self.spins[categoria].value() for categoria in CATEGORIAS]
        almacen.guardar_valora(Valora(*notas))
        self.vaciar_formulario()
        self.actualizar_resumen()

    def vaciar_formulario(self):
        # Sin notas para la siguiente persona, y el foco en la primera categoría
        for spin in self.spins.values():
            spin.setValue(0)
        self.spins["docente"].setFocus()

    def actualizar_resumen(self):
        # El modelo calcula con lo guardado; la ventana solo copia cada texto en su etiqueta
        resumen = resumir(almacen.leer_valoras(), self.pesos)
        self.etiqueta_total.setText(resumen.total)
        for categoria, etiqueta in self.etiquetas_media.items():
            etiqueta.setText(f"{NOMBRES[categoria]}: {resumen.medias[categoria]}")
        self.etiqueta_global.setText(f"Nota global: {resumen.nota_global}")
```

   </details>

5. Ejecuta `python main.py`.

**Qué cambia y por qué.**

- **Tres capas, y cada una sabe lo suyo.** Si mañana se guardara en otro sitio, solo cambiaría `almacen.py`; si cambiara la fórmula de la nota global, solo `modelo.py`. La ventana solo recoge las notas y copia textos en etiquetas.

  ```
  ventana.py ──→ almacen.py ──→ modelo.py
       └────────────────────────────↑
  ```

- `RUTA_BD = Path(__file__).with_name("valora.db")`: la base de datos va junto a `almacen.py`, se ejecute valora desde donde se ejecute.
- `ejecutar_sql` abre, ejecuta y cierra, con `try`/`finally`: aunque la consulta falle, la conexión se cierra y el archivo no queda bloqueado. Las tres operaciones lo usan, y ninguna repite ese código.
- El `CHECK (docente BETWEEN 1 AND 5)` hace que la propia base de datos rechace una nota que no vale, aunque el código tuviera un error.
- `Valora` es `frozen`: una valoración no cambia después de crearla. `Valora(*fila)` reparte la tupla `(4, 3, 5)` en sus tres notas.
- `resumir` devuelve el resumen ya en texto («3.3», «–»): la ventana no formatea números, y el modelo se puede probar sin abrir ninguna ventana (se hará en la semana 10).
- Las notas van ahora de **0 a 5**, y el 0 se ve como «Sin nota»: el formulario empieza vacío, y «Guardar valoración» no se activa hasta que las tres tienen nota (R3). Con 1 a 5, alguien podría guardar un 1 sin haberlo elegido.
- `self.spins` es un **diccionario** de categoría a control: los bucles recorren las tres categorías, y `CATEGORIAS`, en el modelo, dice cuáles son.
- Después de guardar, `vaciar_formulario` deja las tres notas en «Sin nota» y lleva el foco a docente: la siguiente persona empieza sin tocar el ratón.

**Comprueba que…**

- Al abrir por primera vez, el resumen dice «Aún no hay valoraciones», «Docente: –», «Materiales: –», «Clases: –» y «Nota global: –»; las tres notas dicen «Sin nota» y «Guardar valoración» está desactivado.
- Con docente 4 y materiales 3, sigue desactivado; con clases 5, se activa.
- Al guardar 4, 3 y 5, el resumen dice «Docente: 4.0», «Materiales: 3.0», «Clases: 5.0» y «Nota global: 4.0»; las notas vuelven a «Sin nota», el botón se desactiva y el cursor está en docente.
- Al guardar después 2, 3 y 3, dice «2 valoraciones», «Docente: 3.0», «Materiales: 3.0», «Clases: 4.0» y «Nota global: 3.3».
- Al cerrar y volver a abrir, el resumen sigue diciendo «2 valoraciones».
- En la carpeta está `valora.db`, y con valora cerrada esta orden enseña las dos filas, `[(1, 4, 3, 5), (2, 2, 3, 3)]`:

  ```powershell
  python -c "import sqlite3; print(sqlite3.connect('valora.db').execute('SELECT * FROM valora').fetchall())"
  ```

**Hazlo tú.** Con una sola valoración, el resumen dice «1 valoraciones». Corrígelo para que diga «1 valoración». ¿En qué capa va el cambio?

<details><summary>Solución</summary>

En el **modelo**: el texto del total lo decide `resumir`, y la ventana solo lo copia. En `modelo.py`:

```python
    if not valoras:
        total = "Aún no hay valoraciones"
    elif len(valoras) == 1:
        total = "1 valoración"
    else:
        total = f"{len(valoras)} valoraciones"
```

Para comprobarlo desde cero, con valora cerrada se borra `valora.db` (al abrirla se crea vacía) y se guarda una valoración.

</details>


## Semana 5 · La ventana principal, el diálogo de pesos y el estilo

**Qué se consigue.** valora es una ventana principal (`QMainWindow`) con el menú «Valoración», una barra de herramientas con iconos, atajos de teclado y barra de estado. Un diálogo cambia los pesos, que tienen que sumar 100. Los colores son los del mockup, con una hoja de estilo, y cada nota tiene su nombre para el lector de pantalla.

**Lo que hay que saber.**

- Es lo de las actividades [A24 · Menús, diálogos y ventanas](../../UD2-pyside6-y-qt-designer/actividades/A24-menus-dialogos-y-ventanas.md) y [A25 · Hojas de estilo](../../UD2-pyside6-y-qt-designer/actividades/A25-hojas-de-estilo.md).
- Una **`QMainWindow`** tiene sitio para el menú, las barras de herramientas, la barra de estado y un control central (`setCentralWidget`). Repasa [La ventana principal](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#4-la-ventana-principal-qmainwindow) y [UD2, apartado 23](../../UD2-pyside6-y-qt-designer/apuntes.md#23-la-ventana-principal-en-código-qmainwindow-acciones-y-barras).
- Una **`QAction`** es una orden con su texto, su icono y su atajo: se pone en el menú y en la barra a la vez, y desactivarla la desactiva en los dos sitios. Repasa [UD2, apartado 5](../../UD2-pyside6-y-qt-designer/apuntes.md#5-acciones-menús-y-barras-de-herramientas) y [UD1, apartado 6](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#6-menús-barras-de-herramientas-y-atajos).
- Un **diálogo modal** se abre con `exec()`, que espera a que se cierre y devuelve si se ha aceptado. **`QDialogButtonBox`** pone «Aceptar» y «Cancelar» en el orden de cada sistema. Repasa [UD2, apartado 6](../../UD2-pyside6-y-qt-designer/apuntes.md#6-diálogos-y-validación) y [apartado 25](../../UD2-pyside6-y-qt-designer/apuntes.md#25-varias-ventanas-diálogo-modal-y-segunda-ventana).
- Los iconos van dentro de la aplicación con un archivo de recursos, **`.qrc`**, que `pyside6-rcc` convierte en `recursos_rc.py`; en el código se nombran con `:/`. Repasa [UD2, apartado 24](../../UD2-pyside6-y-qt-designer/apuntes.md#24-iconos-en-un-archivo-de-recursos-qrc-y-pyside6-rcc).
- Una **hoja de estilo QSS** da el aspecto con reglas como las de CSS: `QPushButton:disabled { … }`, y `#aviso` para el control con ese `objectName`. Repasa [UD2, apartado 15](../../UD2-pyside6-y-qt-designer/apuntes.md#15-hojas-de-estilo-qss).
- `setAccessibleName` es lo que dice el lector de pantalla al llegar a un control. Repasa [UD2, apartado 14](../../UD2-pyside6-y-qt-designer/apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).

**Qué hay que hacer.**

1. En `modelo.py`, añade a `Pesos` lo que necesita el diálogo: la suma, si son válidos y el aviso de cuánto falta o sobra:

   <details><summary><code>modelo.py</code>: la clase <code>Pesos</code></summary>

```python
# ── Los pesos: cuánto cuenta cada categoría en la nota global, en % ──────
@dataclass(frozen=True)
class Pesos:
    docente: int = 40
    materiales: int = 30
    clases: int = 30

    def peso(self, categoria):
        return getattr(self, categoria)

    @property
    def suma(self):
        return self.docente + self.materiales + self.clases

    @property
    def validos(self):
        """Los pesos solo son válidos si suman exactamente 100."""
        return self.suma == 100

    @property
    def aviso(self):
        """El mensaje para quien los está cambiando: cuánto falta o sobra."""
        if self.suma < 100:
            return f"Faltan {100 - self.suma} puntos para llegar a 100 %"
        if self.suma > 100:
            return f"Sobran {self.suma - 100} puntos: la suma pasa de 100 %"
        return ""
```

   </details>

2. Copia los iconos de la plantilla, crea `recursos.qrc` y genera `recursos_rc.py`. Los tres iconos son PNG de 32 × 32 píxeles hechos para valora; `recursos_rc.py` no se escribe ni se toca: se vuelve a generar cada vez que cambia el `.qrc` o un icono:

   ```powershell
   Copy-Item pasos\semana05\iconos . -Recurse
   pyside6-rcc recursos.qrc -o recursos_rc.py
   ```

   <details><summary><code>recursos.qrc</code></summary>

```xml
<!DOCTYPE RCC>
<RCC version="1.0">
    <qresource prefix="/">
        <file>iconos/guardar.png</file>
        <file>iconos/pesos.png</file>
        <file>iconos/salir.png</file>
    </qresource>
</RCC>
```

   </details>

3. Crea `estilos.py`, con la hoja de estilo: los colores de la paleta de la semana 2.

   <details><summary><code>estilos.py</code></summary>

```python
"""El aspecto de valora, en QSS: los colores del mockup.

Cada texto tiene al menos 4,5:1 de contraste con su fondo, y cada borde, al menos 3:1.
"""
ESTILO = """
QMainWindow, QDialog {
    background-color: #f5f5f5;
}
QLabel, QGroupBox {
    color: #1a1a1a;
}
QGroupBox {
    border: 1px solid #767676;
    margin-top: 14px;
    padding-top: 6px;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 8px;
    padding: 0 4px;
}
QPushButton {
    background-color: #1f5fbf;
    color: #ffffff;
    border: 2px solid #1f5fbf;
    padding: 6px 12px;
}
QPushButton:hover {
    background-color: #174a94;
    border-color: #174a94;
}
QPushButton:focus {
    border-color: #1a1a1a;
}
QPushButton:disabled {
    background-color: #ebebeb;
    color: #595959;
    border: 2px dashed #595959;
}
#etiqueta_global {
    font-weight: bold;
}
#aviso {
    color: #b3261e;
}
"""
```

   </details>

4. Crea `dialogo_pesos.py`, el diálogo. No calcula nada: le pregunta al modelo si los pesos valen y qué aviso dar:

   <details><summary><code>dialogo_pesos.py</code></summary>

```python
"""El diálogo «Pesos»: cuánto cuenta cada categoría en la nota global."""
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QFormLayout, QLabel, QSpinBox

from modelo import CATEGORIAS, NOMBRES, Pesos


class DialogoPesos(QDialog):
    """Pide los tres pesos, en %. «Aceptar» solo se activa si suman 100."""

    def __init__(self, pesos, parent=None):
        # Con la ventana como padre, el diálogo se abre encima de ella
        super().__init__(parent)
        self.setWindowTitle("Pesos de la nota global")
        self.crear_controles(pesos)
        self.colocar_controles()
        self.comprobar()

    def crear_controles(self, pesos):
        # Un campo por categoría, de 0 a 100 %, que sale con el peso de ahora
        self.campos = {categoria: self.crear_peso(categoria, pesos) for categoria in CATEGORIAS}
        # El aviso: cuánto falta o sobra para 100 %. «aviso» es su nombre en la hoja de estilo
        self.aviso = QLabel()
        self.aviso.setObjectName("aviso")
        # Sitio reservado para el aviso más largo: el diálogo no cambia de tamaño al aparecer
        medidas = self.aviso.fontMetrics()
        self.aviso.setMinimumSize(medidas.horizontalAdvance(Pesos(100, 100, 100).aviso), medidas.height())
        self.botones = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        # Qt los escribe en inglés («OK», «Cancel») si no se le dice otra cosa
        self.boton_aceptar = self.botones.button(QDialogButtonBox.StandardButton.Ok)
        self.boton_aceptar.setText("Aceptar")
        self.botones.button(QDialogButtonBox.StandardButton.Cancel).setText("Cancelar")
        self.botones.accepted.connect(self.accept)
        self.botones.rejected.connect(self.reject)

    def crear_peso(self, categoria, pesos):
        campo = QSpinBox()
        campo.setRange(0, 100)
        campo.setSingleStep(5)                  # las flechas suben y bajan de 5 en 5
        campo.setSuffix(" %")
        campo.setValue(pesos.peso(categoria))
        campo.setAccessibleName(f"Peso de {NOMBRES[categoria].lower()}")
        campo.valueChanged.connect(self.comprobar)
        return campo

    def colocar_controles(self):
        formulario = QFormLayout(self)
        for categoria in CATEGORIAS:
            # addRow crea la etiqueta y la une al campo: Alt + la letra lleva a él
            formulario.addRow(f"&{NOMBRES[categoria]}:", self.campos[categoria])
        formulario.addRow(self.aviso)
        formulario.addRow(self.botones)

    def pesos(self):
        """Los pesos que hay escritos ahora en el diálogo."""
        return Pesos(*(self.campos[categoria].value() for categoria in CATEGORIAS))

    def comprobar(self):
        # El modelo dice si son válidos y qué falta: el diálogo solo lo muestra
        pesos = self.pesos()
        self.aviso.setText(pesos.aviso)
        self.boton_aceptar.setEnabled(pesos.validos)
```

   </details>

5. Reescribe `ventana.py`: ahora es una `QMainWindow`, con la zona central de antes, las acciones, el menú y la barra:

   <details><summary><code>ventana.py</code></summary>

```python
"""La ventana principal de valora: el formulario de una valoración y el resumen de todas.

Por capas: aquí no hay SQL (está en almacen.py) ni cálculos (están en modelo.py).
La ventana recoge las notas, se las da al almacén y copia el resumen que calcula el modelo.
"""
from PySide6.QtGui import QAction, QIcon
from PySide6.QtWidgets import (QFormLayout, QGroupBox, QHBoxLayout, QLabel, QMainWindow,
                               QPushButton, QSpinBox, QVBoxLayout, QWidget)

import almacen
import estilos
import recursos_rc  # noqa: F401  Registra los archivos de recursos.qrc: «:/iconos/…»
from dialogo_pesos import DialogoPesos
from modelo import CATEGORIAS, NOMBRES, Pesos, Valora, resumir


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("valora")
        self.pesos = Pesos()                    # 40, 30 y 30, los de partida
        self.crear_zona_central()
        self.crear_acciones()
        self.crear_menus()
        self.crear_barra_herramientas()
        self.conectar_senales()
        # El aspecto: la hoja de estilo vale para la ventana y para todo lo que contiene
        self.setStyleSheet(estilos.ESTILO)
        self.actualizar_resumen()               # al abrir: el resumen de lo guardado

    # ── La zona central: el formulario y el resumen ──────────────────────
    def crear_zona_central(self):
        self.crear_controles()
        central = QWidget()
        principal = QVBoxLayout(central)
        principal.addWidget(self.crear_grupo_nueva())
        principal.addWidget(self.crear_grupo_resumen())
        self.setCentralWidget(central)

    def crear_controles(self):
        # Un diccionario de categoría a control: un bucle recorre las tres sin repetir código
        self.spins = {categoria: self.crear_nota(categoria) for categoria in CATEGORIAS}
        self.boton_guardar = QPushButton("&Guardar valoración")
        self.boton_guardar.setEnabled(False)    # hasta que las tres categorías tienen nota
        self.etiqueta_total = QLabel()
        self.etiquetas_media = {categoria: QLabel() for categoria in CATEGORIAS}
        self.etiqueta_global = QLabel()
        # Su nombre en la hoja de estilo: #etiqueta_global, en negrita
        self.etiqueta_global.setObjectName("etiqueta_global")

    def crear_nota(self, categoria):
        # De 0 a 5: el 0 es «sin nota» y se ve escrito así, con setSpecialValueText
        spin = QSpinBox()
        spin.setRange(0, 5)
        spin.setSpecialValueText("Sin nota")
        # Lo que dice el lector de pantalla al llegar al campo
        spin.setAccessibleName(f"Nota de {NOMBRES[categoria].lower()}")
        return spin

    def crear_grupo_nueva(self):
        # Una fila por categoría: la etiqueta, con su &, y su nota
        formulario = QFormLayout()
        for categoria in CATEGORIAS:
            formulario.addRow(f"&{NOMBRES[categoria]}:", self.spins[categoria])
        # El espacio elástico empuja el botón a la derecha
        fila = QHBoxLayout()
        fila.addStretch()
        fila.addWidget(self.boton_guardar)
        formulario.addRow(fila)
        grupo = QGroupBox("Nueva valoración")
        grupo.setLayout(formulario)
        return grupo

    def crear_grupo_resumen(self):
        capa = QVBoxLayout()
        capa.addWidget(self.etiqueta_total)
        for etiqueta in self.etiquetas_media.values():
            capa.addWidget(etiqueta)
        capa.addWidget(self.etiqueta_global)
        grupo = QGroupBox("Resumen")
        grupo.setLayout(capa)
        return grupo

    # ── Las órdenes: acciones, menú y barra de herramientas ──────────────
    def crear_acciones(self):
        # Cada acción: su icono, su texto (la & marca la letra del menú) y su atajo
        self.accion_guardar = QAction(QIcon(":/iconos/guardar.png"), "&Guardar valoración", self)
        self.accion_guardar.setShortcut("Ctrl+S")
        self.accion_guardar.setEnabled(False)   # como el botón
        self.accion_pesos = QAction(QIcon(":/iconos/pesos.png"), "&Pesos…", self)
        self.accion_pesos.setShortcut("Ctrl+P")
        self.accion_salir = QAction(QIcon(":/iconos/salir.png"), "&Salir", self)
        self.accion_salir.setShortcut("Ctrl+Q")

    def crear_menus(self):
        menu = self.menuBar().addMenu("&Valoración")
        menu.addAction(self.accion_guardar)
        menu.addAction(self.accion_pesos)
        menu.addSeparator()
        menu.addAction(self.accion_salir)

    def crear_barra_herramientas(self):
        # Las mismas acciones que el menú: se eligen desde donde se quiera
        barra = self.addToolBar("Valoración")
        barra.addAction(self.accion_guardar)
        barra.addAction(self.accion_pesos)

    # ── Qué pasa con cada cosa ───────────────────────────────────────────
    def conectar_senales(self):
        for spin in self.spins.values():
            spin.valueChanged.connect(self.actualizar_guardar)
        self.boton_guardar.clicked.connect(self.guardar)
        self.accion_guardar.triggered.connect(self.guardar)
        self.accion_pesos.triggered.connect(self.cambiar_pesos)
        self.accion_salir.triggered.connect(self.close)

    def actualizar_guardar(self):
        """«Guardar» solo se activa cuando las tres categorías tienen nota."""
        completo = all(spin.value() > 0 for spin in self.spins.values())
        self.boton_guardar.setEnabled(completo)
        self.accion_guardar.setEnabled(completo)

    def guardar(self):
        notas = [self.spins[categoria].value() for categoria in CATEGORIAS]
        almacen.guardar_valora(Valora(*notas))
        self.vaciar_formulario()
        self.actualizar_resumen()
        # Un mensaje en la barra de estado durante 3000 ms: se ve que se ha guardado
        self.statusBar().showMessage("Valoración guardada", 3000)

    def vaciar_formulario(self):
        # Sin notas para la siguiente persona, y el foco en la primera categoría
        for spin in self.spins.values():
            spin.setValue(0)
        self.spins["docente"].setFocus()

    def cambiar_pesos(self):
        dialogo = DialogoPesos(self.pesos, self)
        # exec() abre el diálogo y espera a que se cierre: True si se ha aceptado
        if not dialogo.exec():
            return                              # Cancelar: no cambia nada
        self.pesos = dialogo.pesos()
        self.actualizar_resumen()
        self.statusBar().showMessage("Pesos cambiados", 3000)

    def actualizar_resumen(self):
        # El modelo calcula con lo guardado; la ventana solo copia cada texto en su etiqueta
        resumen = resumir(almacen.leer_valoras(), self.pesos)
        self.etiqueta_total.setText(resumen.total)
        for categoria, etiqueta in self.etiquetas_media.items():
            etiqueta.setText(f"{NOMBRES[categoria]}: {resumen.medias[categoria]}")
        self.etiqueta_global.setText(f"Nota global: {resumen.nota_global}")
```

   </details>

6. Ejecuta `python main.py`.

**Qué cambia y por qué.**

- La ventana hereda de `QMainWindow`: el formulario y el resumen van en un `QWidget` central, y el menú, la barra de herramientas y la barra de estado tienen su sitio fijo, donde se esperan (heurística 4, coherencia y estándares).
- **Guardar** es una acción, y el botón también guarda. `actualizar_guardar` desactiva los dos a la vez: no puede pasar que el menú deje guardar y el botón no.
- La barra de estado dice lo que acaba de pasar, durante 3 segundos: «Valoración guardada», «Pesos cambiados» (heurística 1).
- `DialogoPesos(self.pesos, self)`: el diálogo recibe los pesos de ahora y la ventana como padre, para abrirse encima de ella. `exec()` espera; si se acepta, `pesos()` da los nuevos. Si se cancela, nada cambia (heurística 3, control y libertad).
- Si los pesos válidos o el texto del aviso cambiaran, solo cambiaría `Pesos`, en el modelo. El aviso tiene su sitio reservado (`setMinimumSize`), para que el diálogo no cambie de tamaño al aparecer.
- `import recursos_rc` no se usa por su nombre: al importarlo, registra los iconos, y `QIcon(":/iconos/guardar.png")` los encuentra dentro de la aplicación, sin depender de la carpeta `iconos`.
- `setStyleSheet(estilos.ESTILO)` en la ventana vale para todo lo que contiene, también para el diálogo, que es su hijo. El botón desactivado no se distingue solo por el gris: tiene el borde discontinuo. El aviso lleva `objectName` «aviso» para que su regla, `#aviso`, lo ponga en rojo.
- `crear_nota` pone el **nombre accesible** «Nota de docente»: sin él, el lector de pantalla solo diría «cuadro de número».
- Los pesos viven en `self.pesos`, en memoria: al cerrar valora vuelven a 40, 30 y 30. En la semana 10 se recordarán.

**Comprueba que…**

- La ventana tiene el menú «Valoración» con «Guardar valoración» (`Ctrl+S`), «Pesos…» (`Ctrl+P`), una línea de separación y «Salir» (`Ctrl+Q`), cada uno con su icono, y la barra de herramientas tiene los iconos de guardar y de pesos.
- «Guardar valoración» está desactivado en el menú, en la barra y en el botón hasta que las tres notas tienen valor.
- Con 4, 3 y 5, `Ctrl + S` guarda: la barra de estado dice «Valoración guardada», y el resumen, «1 valoración».
- `Ctrl + P` abre «Pesos de la nota global» con 40 %, 30 % y 30 %, sin aviso y con «Aceptar» activo. La flecha de arriba en docente lo sube a 45 %.
- Con clases a 20 %, el aviso dice, en rojo, «Faltan 10 puntos para llegar a 100 %», y «Aceptar» se desactiva, gris y con el borde discontinuo; con clases a 50 %, «Sobran 20 puntos: la suma pasa de 100 %».
- Con las valoraciones 4, 3, 5 y 2, 3, 3, al aceptar 60, 20 y 20 % el resumen dice «Nota global: 3.2» y la barra de estado, «Pesos cambiados». «Cancelar» no cambia nada.
- Todo se hace con el teclado: `Tab` entre las notas y el botón, `Ctrl + S`, `Ctrl + P` y, en el diálogo, `Alt + D`, `Alt + M`, `Alt + C`, `Intro` y `Esc`. `Ctrl + Q` cierra valora.
- Con el Narrador de Windows (`Ctrl + Windows + Intro` lo enciende y lo apaga), al llegar a la nota de docente dice «Nota de docente».

**Hazlo tú.** Si se abre el diálogo y se pulsa «Aceptar» sin cambiar nada, la barra de estado dice «Pesos cambiados», y no es verdad. Haz que diga «Los pesos no han cambiado».

<details><summary>Solución</summary>

En `cambiar_pesos`, de `ventana.py`, después de leer los pesos nuevos:

```python
        nuevos = dialogo.pesos()
        if nuevos == self.pesos:
            # Aceptar sin cambiar nada: el mensaje no dice que haya cambiado
            self.statusBar().showMessage("Los pesos no han cambiado", 3000)
            return
        self.pesos = nuevos
```

`==` compara los tres pesos uno a uno porque `Pesos` es una `dataclass`, que ya trae su `==`. Con una clase normal, `==` diría si son el mismo objeto, y el diálogo siempre crea uno nuevo.

</details>

## Semana 6 · La prueba con usuarios y las mejoras

**Qué se consigue.** valora revisada con los criterios de accesibilidad de la semana 2 y probada con dos personas que no la conocen. En `diseno.md`, los problemas por prioridad, y en la aplicación, las tres mejoras más urgentes.

**Lo que hay que saber.**

- Es lo de la actividad [A14 · Prueba con usuarios](../../UD1-diseno-usabilidad-y-accesibilidad/actividades/A14-prueba-con-usuarios.md), ahora con la aplicación de verdad en lugar del prototipo: el teclado y el lector de pantalla ya se pueden probar.
- En una **prueba con usuarios**, una persona que no conoce la aplicación hace tareas concretas, escritas sin decir cómo, mientras alguien observa y apunta lo que hace y dice, sin ayudar. Repasa [UD1, apartado 10](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#10-la-prueba-con-usuarios-paso-a-paso) y [apartado 7](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#7-evaluar-la-usabilidad-y-la-accesibilidad).
- **Accessibility Insights for Windows** revisa una ventana abierta: con **FastPass**, comprueba nombres, funciones y el orden del foco de cada control. Repasa [Accessibility Insights, paso a paso](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#6-accessibility-insights-for-windows-paso-a-paso) y [Auditoría de accesibilidad](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#2-auditoría-de-accesibilidad).
- Cada problema lleva su heurística o su criterio de WCAG y su **gravedad**, de 0 a 4; se arreglan primero los más graves y, con la misma gravedad, los que han afectado a más personas. Repasa [UD1, apartado 9](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#9-la-gravedad-de-un-problema-de-usabilidad) y [Del análisis al rediseño](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#3-del-análisis-al-rediseño).

**Qué hay que hacer.**

1. **La revisión.** Con valora abierta, comprueba los seis criterios de la tabla de la semana 2: el contraste, con la paleta; el teclado y el foco, haciendo T1 y T3 sin ratón; y los nombres, con FastPass de Accessibility Insights y con el Narrador. En `diseno.md`, añade `## Prueba` y, dentro, la tabla con una columna más, «¿Cumple? y cómo se ha comprobado».
2. **El guion.** Copia este guion en `diseno.md`. Ninguna tarea usa las palabras de un botón:

   ```text
   INTRODUCCIÓN (se lee en voz alta)
   Gracias por participar. Esto es una prueba de una aplicación para valorar un módulo:
   se prueba la aplicación, no a ti. Di en voz alta lo que piensas y lo que buscas.
   No vas a recibir ayuda. Puedes dejarlo cuando quieras.

   TAREAS (se leen una a una)
   T1. Valora el módulo: al docente le das un 4, a los materiales un 3 y a las clases un 5.
       Hazlo sin usar el ratón.
   T2. Ahora el docente tiene que contar el doble que cada una de las otras dos categorías.
   T3. Di qué nota global tiene el módulo y cómo se ha calculado.
   T4. Valora otra vez: 2, 3 y 3, como prefieras.

   PREGUNTAS FINALES
   1. ¿Qué ha sido lo más difícil?
   2. Del 1 (muy difícil) al 5 (muy fácil), ¿cómo de fácil te ha resultado?
   ```

3. **La prueba.** Antes de empezar, borra `valora.db` con valora cerrada, para empezar sin valoraciones. Prueba con dos personas de otro equipo, por turnos y sin que la segunda vea la prueba de la primera. En `diseno.md`, una tabla por persona: tarea, si la consigue (sí / con dudas / no), el tiempo en segundos y qué hace o dice.
4. **Los problemas, por prioridad.** Junta lo encontrado en la revisión y en la prueba en una tabla: nº, problema, heurística o criterio, gravedad (0–4), personas (de 2) y mejora. Los tres que siguen son los que suele encontrar esta prueba en valora, y son los que se arreglan esta semana; los demás que encuentres quedan en la tabla como mejoras pendientes:

   | Nº | Problema | Heurística o criterio | Mejora |
   |---|---|---|---|
   | M1 | En la barra de herramientas solo hay iconos: no se sabe qué hace cada uno sin dejar el ratón encima | 6. Reconocer mejor que recordar | El texto junto al icono |
   | M2 | «Guardar valoración» está desactivado y no dice por qué | 10. Ayuda y documentación | Un texto de ayuda (*tooltip*) que lo explique |
   | M3 | En T3 nadie sabe con qué pesos se ha calculado la nota global | 1. Visibilidad del estado del sistema | Los pesos, en el resumen |

5. **Las mejoras.** En `modelo.py`, el resumen trae también los pesos, en texto:

   <details><summary><code>modelo.py</code>: <code>Resumen</code> y <code>resumir</code></summary>

```python
# ── El resumen, ya calculado y en texto: la ventana solo lo copia ────────
@dataclass(frozen=True)
class Resumen:
    total: str          # "2 valoraciones"
    medias: dict        # la media de cada categoría, con un decimal: {"docente": "3.0", ...}
    nota_global: str    # la media ponderada, con un decimal: "3.3"
    pesos: str          # con qué pesos se calcula: "Docente 40 % · Materiales 30 % · Clases 30 %"

# …

def resumir(valoras, pesos):
    """Todo lo que muestra el resumen, ya en texto. Sin valoraciones, las notas son «–»."""
    if not valoras:
        total = "Aún no hay valoraciones"
    elif len(valoras) == 1:
        total = "1 valoración"
    else:
        total = f"{len(valoras)} valoraciones"
    medias = {c: formatear(media(valoras, c)) for c in CATEGORIAS}
    texto_pesos = " · ".join(f"{NOMBRES[c]} {pesos.peso(c)} %" for c in CATEGORIAS)
    return Resumen(total, medias, formatear(nota_global(valoras, pesos)), texto_pesos)
```

   </details>

6. En `ventana.py`, la ayuda del botón, la etiqueta de los pesos y el texto en la barra (`Qt`, que es nuevo, lo importa `Ctrl + .`):

   <details><summary><code>ventana.py</code>: lo que cambia</summary>

```python
class VentanaPrincipal(QMainWindow):
    # …

    def crear_controles(self):
        # Un diccionario de categoría a control: un bucle recorre las tres sin repetir código
        self.spins = {categoria: self.crear_nota(categoria) for categoria in CATEGORIAS}
        self.boton_guardar = QPushButton("&Guardar valoración")
        self.boton_guardar.setEnabled(False)    # hasta que las tres categorías tienen nota
        # Mejora de la prueba: por qué está desactivado, al dejar el ratón encima
        self.boton_guardar.setToolTip("Se activa cuando las tres categorías tienen nota (Ctrl+S)")
        self.etiqueta_total = QLabel()
        self.etiquetas_media = {categoria: QLabel() for categoria in CATEGORIAS}
        # Mejora de la prueba: con qué pesos se calcula la nota global
        self.etiqueta_pesos = QLabel()
        self.etiqueta_global = QLabel()
        # Su nombre en la hoja de estilo: #etiqueta_global, en negrita
        self.etiqueta_global.setObjectName("etiqueta_global")

    # …

    def crear_grupo_resumen(self):
        capa = QVBoxLayout()
        capa.addWidget(self.etiqueta_total)
        for etiqueta in self.etiquetas_media.values():
            capa.addWidget(etiqueta)
        capa.addWidget(self.etiqueta_pesos)
        capa.addWidget(self.etiqueta_global)
        grupo = QGroupBox("Resumen")
        grupo.setLayout(capa)
        return grupo

    # …

    def crear_barra_herramientas(self):
        # Las mismas acciones que el menú: se eligen desde donde se quiera
        barra = self.addToolBar("Valoración")
        # Mejora de la prueba: el texto junto al icono, para reconocer cada botón sin adivinarlo
        barra.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
        barra.addAction(self.accion_guardar)
        barra.addAction(self.accion_pesos)

    # …

    def actualizar_resumen(self):
        # El modelo calcula con lo guardado; la ventana solo copia cada texto en su etiqueta
        resumen = resumir(almacen.leer_valoras(), self.pesos)
        self.etiqueta_total.setText(resumen.total)
        for categoria, etiqueta in self.etiquetas_media.items():
            etiqueta.setText(f"{NOMBRES[categoria]}: {resumen.medias[categoria]}")
        self.etiqueta_pesos.setText(f"Pesos: {resumen.pesos}")
        self.etiqueta_global.setText(f"Nota global: {resumen.nota_global}")
```

   </details>

7. Ejecuta `python main.py`.

**Qué cambia y por qué.**

- Las mejoras salen de lo observado, no de lo que parecía bien al programarlo: cada línea nueva arregla un problema de la tabla, con su heurística.
- **M1**: `setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)` pone el texto de cada acción junto a su icono. Es el mismo texto del menú: no hay que escribirlo dos veces.
- **M2**: `setToolTip` explica la regla («las tres categorías tienen nota») y recuerda el atajo. El lector de pantalla también lo lee.
- **M3**: el texto de los pesos lo forma `resumir`, en el modelo, como los demás textos del resumen, y la ventana solo lo copia en `etiqueta_pesos`. Al cambiar los pesos, la línea cambia con ellos.

**Comprueba que…**

- `diseno.md` tiene `## Prueba` con la revisión de los seis criterios, el guion, las dos tablas de la prueba y la tabla de problemas, con M1, M2 y M3 entre ellos.
- La barra de herramientas dice «Guardar valoración» y «Pesos…» junto a sus iconos.
- Con el ratón encima de «Guardar valoración» desactivado sale «Se activa cuando las tres categorías tienen nota (Ctrl+S)».
- El resumen dice «Pesos: Docente 40 % · Materiales 30 % · Clases 30 %»; al aceptar 60, 20 y 20 % en el diálogo, «Pesos: Docente 60 % · Materiales 20 % · Clases 20 %».

**Hazlo tú.** Haz que, con el ratón encima de la nota global, salga «La media de las tres categorías, cada una con su peso».

<details><summary>Solución</summary>

En `crear_controles`, de `ventana.py`, detrás de crear la etiqueta:

```python
        self.etiqueta_global.setToolTip("La media de las tres categorías, cada una con su peso")
```

Es la misma mejora que M2, para otro control: un texto de ayuda donde alguien puede dudar (heurística 10).

</details>


## Semana 8 · La ventana en Qt Designer

**Qué se consigue.** La misma ventana de la semana 6, dibujada en Qt Designer: `ventana.ui` tiene el diseño, `pyside6-uic` lo convierte en `ui_ventana.py`, y `ventana.py` solo tiene la lógica. valora hace exactamente lo mismo que antes.

**Lo que hay que saber.**

- Es lo de la actividad [A26 · Qt Designer](../../UD2-pyside6-y-qt-designer/actividades/A26-qt-designer.md). Repasa [UD2, apartado 18](../../UD2-pyside6-y-qt-designer/apuntes.md#18-qt-designer-paso-a-paso-zonas-layouts-buddies-y-acciones): las zonas de Designer, los layouts, los *buddies*, el orden de tabulación y las acciones.
- El **`objectName`** de cada control es su nombre en el código: `self.ui.btnGuardar`. Un prefijo dice qué es: `lbl` etiqueta, `spn` *spin box*, `btn` botón, `grp` recuadro, `action` acción.
- **`pyside6-uic ventana.ui -o ui_ventana.py`** genera la clase `Ui_VentanaPrincipal`, con `setupUi`, que crea todos los controles. El archivo generado **no se edita**: se vuelve a generar después de cada cambio en Designer. Repasa [UD2, apartado 2](../../UD2-pyside6-y-qt-designer/apuntes.md#2-del-diseño-al-código) y [apartado 26](../../UD2-pyside6-y-qt-designer/apuntes.md#26-el-archivo-ui-por-dentro-y-la-clase-propia).
- La lógica va en una clase propia, en `ventana.py`, que crea `self.ui`, llama a `setupUi(self)` y conecta las señales. `ventana.py` no se regenera nunca.

**Qué hay que hacer.**

1. Abre Qt Designer, con el entorno activado, como en [A26, paso 1](../../UD2-pyside6-y-qt-designer/actividades/A26-qt-designer.md#paso-1--el-proyecto-y-qt-designer). En **New Form**, elige **Main Window**:

   ```powershell
   Start-Process .venv\Scripts\pyside6-designer.exe -WindowStyle Hidden
   ```

2. Con la ventana seleccionada, en el **Property Editor**: `objectName` `VentanaPrincipal`, `windowTitle` `valora` y `geometry` 460 × 440. Guárdala en `C:\dam\di\valora` como `ventana.ui`.
3. Arrastra los controles y cambia sus propiedades. El árbol queda así en el **Object Inspector**:

   | Control | Clase | Propiedades |
   |---|---|---|
   | `grpNueva` | `QGroupBox` | `title`: Nueva valoración |
   | `lblDocente`, `lblMateriales`, `lblClases` | `QLabel` | `text`: &Docente:, &Materiales:, &Clases: |
   | `spnDocente`, `spnMateriales`, `spnClases` | `QSpinBox` | `maximum`: 5; `specialValueText`: Sin nota; `accessibleName`: Nota de docente, Nota de materiales, Nota de clases |
   | `btnGuardar` | `QPushButton` | `text`: &Guardar valoración; `enabled`: desmarcado; `toolTip`: Se activa cuando las tres categorías tienen nota (Ctrl+S) |
   | `grpResumen` | `QGroupBox` | `title`: Resumen |
   | `lblTotal`, `lblMediaDocente`, `lblMediaMateriales`, `lblMediaClases`, `lblPesos`, `lblGlobal` | `QLabel` | `text`: Aún no hay valoraciones, Docente: –, Materiales: –, Clases: –, Pesos: –, Nota global: –. `lblGlobal`, además, el `toolTip` del Hazlo tú de la semana 6 |

4. Los layouts, de dentro afuera: las tres etiquetas y sus notas, en un **Form Layout**; un **Horizontal Spacer** y `btnGuardar`, en un **Horizontal Layout**; los dos, en un **Vertical Layout** dentro de `grpNueva`. Las seis etiquetas del resumen, en un **Vertical Layout** dentro de `grpResumen`. Y la ventana, con clic derecho en una zona vacía → *Lay out* → **Lay Out Vertically**.
5. En el modo **Edit Buddies**, arrastra cada etiqueta hasta su nota. En **Edit Tab Order**, haz clic en `spnDocente`, `spnMateriales`, `spnClases` y `btnGuardar`, en ese orden.
6. En el **Resource Browser** (abajo a la derecha), con el lápiz, abre `recursos.qrc`. En el **Action Editor**, crea las tres acciones, y arrástralas al menú y a la barra de herramientas:

   | Acción | `text` | `icon` (*Choose Resource…*) | `shortcut` | Otras |
   |---|---|---|---|---|
   | `actionGuardar` | &Guardar valoración | `:/iconos/guardar.png` | Ctrl+S | `enabled`: desmarcado |
   | `actionPesos` | &Pesos… | `:/iconos/pesos.png` | Ctrl+P | |
   | `actionSalir` | &Salir | `:/iconos/salir.png` | Ctrl+Q | |

   El menú, `menuValora`, tiene el `title` &Valoración y lleva las tres acciones, con un separador antes de «Salir» (*Add Separator*). La barra, `toolBar`, lleva guardar y pesos, con `toolButtonStyle` `ToolButtonTextBesideIcon`. Guarda (`Ctrl + S`).

7. Genera el código del diseño:

   ```powershell
   pyside6-uic ventana.ui -o ui_ventana.py
   ```

8. En `estilos.py`, la regla de la nota global se llama ahora por el `objectName` de Designer: `#lblGlobal` en lugar de `#etiqueta_global`.
9. Reescribe `ventana.py`: ya no crea ni coloca nada; lo hace `setupUi`. Lo demás es la lógica de la semana 6, con los controles de `self.ui`:

   <details><summary><code>ventana.py</code></summary>

```python
"""La ventana principal de valora: la lógica. El diseño está en ventana.ui (Qt Designer).

Por capas: aquí no hay SQL (está en almacen.py) ni cálculos (están en modelo.py).
La ventana recoge las notas, se las da al almacén y copia el resumen que calcula el modelo.
"""
from PySide6.QtWidgets import QMainWindow

import almacen
import estilos
from dialogo_pesos import DialogoPesos
from modelo import CATEGORIAS, NOMBRES, Pesos, Valora, resumir
from ui_ventana import Ui_VentanaPrincipal


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        # El diseño: setupUi crea en self.ui cada control de ventana.ui, con su objectName
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)
        self.pesos = Pesos()                    # 40, 30 y 30, los de partida
        self.agrupar_controles()
        self.conectar_senales()
        # El aspecto: la hoja de estilo vale para la ventana y para todo lo que contiene
        self.setStyleSheet(estilos.ESTILO)
        self.actualizar_resumen()               # al abrir: el resumen de lo guardado

    def agrupar_controles(self):
        # Los controles de cada categoría, por su nombre interno: los bucles no repiten código
        self.spins = {
            "docente": self.ui.spnDocente,
            "materiales": self.ui.spnMateriales,
            "clases": self.ui.spnClases,
        }
        self.etiquetas_media = {
            "docente": self.ui.lblMediaDocente,
            "materiales": self.ui.lblMediaMateriales,
            "clases": self.ui.lblMediaClases,
        }

    # ── Qué pasa con cada cosa ───────────────────────────────────────────
    def conectar_senales(self):
        for spin in self.spins.values():
            spin.valueChanged.connect(self.actualizar_guardar)
        self.ui.btnGuardar.clicked.connect(self.guardar)
        self.ui.actionGuardar.triggered.connect(self.guardar)
        self.ui.actionPesos.triggered.connect(self.cambiar_pesos)
        self.ui.actionSalir.triggered.connect(self.close)

    def actualizar_guardar(self):
        """«Guardar» solo se activa cuando las tres categorías tienen nota."""
        completo = all(spin.value() > 0 for spin in self.spins.values())
        self.ui.btnGuardar.setEnabled(completo)
        self.ui.actionGuardar.setEnabled(completo)

    def guardar(self):
        notas = [self.spins[categoria].value() for categoria in CATEGORIAS]
        almacen.guardar_valora(Valora(*notas))
        self.vaciar_formulario()
        self.actualizar_resumen()
        # Un mensaje en la barra de estado durante 3000 ms: se ve que se ha guardado
        self.ui.statusbar.showMessage("Valoración guardada", 3000)

    def vaciar_formulario(self):
        # Sin notas para la siguiente persona, y el foco en la primera categoría
        for spin in self.spins.values():
            spin.setValue(0)
        self.ui.spnDocente.setFocus()

    def cambiar_pesos(self):
        dialogo = DialogoPesos(self.pesos, self)
        # exec() abre el diálogo y espera a que se cierre: True si se ha aceptado
        if not dialogo.exec():
            return                              # Cancelar: no cambia nada
        nuevos = dialogo.pesos()
        if nuevos == self.pesos:
            # Aceptar sin cambiar nada: el mensaje no dice que haya cambiado
            self.ui.statusbar.showMessage("Los pesos no han cambiado", 3000)
            return
        self.pesos = nuevos
        self.actualizar_resumen()
        self.ui.statusbar.showMessage("Pesos cambiados", 3000)

    def actualizar_resumen(self):
        # El modelo calcula con lo guardado; la ventana solo copia cada texto en su etiqueta
        resumen = resumir(almacen.leer_valoras(), self.pesos)
        self.ui.lblTotal.setText(resumen.total)
        for categoria, etiqueta in self.etiquetas_media.items():
            etiqueta.setText(f"{NOMBRES[categoria]}: {resumen.medias[categoria]}")
        self.ui.lblPesos.setText(f"Pesos: {resumen.pesos}")
        self.ui.lblGlobal.setText(f"Nota global: {resumen.nota_global}")
```

   </details>

10. Ejecuta `python main.py`. El `ventana.ui` de `pasos/semana08` sirve para comparar el propio: se abre en Designer como cualquier otro.

**Qué cambia y por qué.**

- **El diseño y la lógica, separados.** Para mover un control o cambiar un texto, se abre `ventana.ui` en Designer, se guarda y se regenera `ui_ventana.py`; `ventana.py` no se toca. Para cambiar lo que pasa al pulsar, se cambia `ventana.py`, y el diseño no se toca.
- Desaparecen `crear_zona_central`, `crear_controles`, `crear_acciones`, `crear_menus` y `crear_barra_herramientas`: todo eso lo hace ahora `setupUi`, con lo dibujado.
- `agrupar_controles` junta los controles de Designer en diccionarios, por categoría: los bucles de `actualizar_guardar`, `vaciar_formulario` y el resumen siguen igual que antes.
- `ventana.py` ya no importa `recursos_rc`: como `ventana.ui` usa iconos de `recursos.qrc`, `pyside6-uic` escribe ese `import` en `ui_ventana.py`.
- La barra de estado se llama ahora `self.ui.statusbar`, que es su `objectName` en Designer.

**Comprueba que…**

- valora hace lo mismo que en la semana 6: con 4, 3, 5 y 2, 3, 3, el resumen dice «2 valoraciones», «Clases: 4.0», «Pesos: Docente 40 % · Materiales 30 % · Clases 30 %» y «Nota global: 3.3», y la barra de estado, «Valoración guardada».
- El menú «Valoración» tiene sus tres acciones con su icono y su atajo, y la barra, el texto junto al icono.
- `Alt + D`, `Alt + M` y `Alt + C` llevan a cada nota (los *buddies*), y con las tres notas puestas, `Tab` va de docente a materiales, a clases y al botón.
- Con el ratón encima de la nota global sale su ayuda, y la nota global está en negrita.
- Si se borra `ui_ventana.py` y se vuelve a generar con `pyside6-uic`, valora sigue funcionando igual.

**Hazlo tú.** Haz que, con el ratón encima de «Pesos…» en el menú, la barra de estado diga «Cambia cuánto cuenta cada categoría en la nota global». Sin tocar `ventana.py`.

<details><summary>Solución</summary>

En Designer, en el **Action Editor**, selecciona `actionPesos` y, en el Property Editor, escribe el texto en **`statusTip`**. Guarda y regenera con `pyside6-uic ventana.ui -o ui_ventana.py`. `statusTip` es el texto que una acción enseña en la barra de estado de su `QMainWindow` mientras está señalada en el menú; no hace falta ningún código.

</details>

## Semana 9 · La tabla y las estrellas

**Qué se consigue.** Las notas se eligen con cinco estrellas, `SelectorNota`, un componente propio que se usa con el ratón y con el teclado, colocado en Designer con **Promote to**. Debajo del resumen, una tabla con todas las valoraciones, que se ordena al hacer clic en una cabecera. `Intro` en las estrellas guarda.

**Lo que hay que saber.**

- Es lo de las actividades [A27 · Model/View](../../UD2-pyside6-y-qt-designer/actividades/A27-model-view.md) y [A31 · Un componente propio](../../UD3-componentes-reutilizables/actividades/A31-un-componente-propio.md).
- **Model/View:** el modelo (`QStandardItemModel`) guarda las filas y la vista (`QTableView`) solo las dibuja. Un **proxy** (`QSortFilterProxyModel`), entre los dos, ordena sin tocar el modelo. Repasa [UD2, apartado 8](../../UD2-pyside6-y-qt-designer/apuntes.md#8-modelview) y [«Proxy, filtros y `mapToSource`»](../../UD2-pyside6-y-qt-designer/apuntes.md#proxy-filtros-y-maptosource).
- Un **componente reutilizable** se usa por su interfaz: una **propiedad** (`nota`), una **señal** (`notaCambiada`) y un **método** (`limpiar()`); quien lo usa no mira dentro. Repasa [UD3, apartado 1](../../UD3-componentes-reutilizables/apuntes.md#1-qué-es-un-componente-reutilizable) y [apartado 2](../../UD3-componentes-reutilizables/apuntes.md#2-propiedades-métodos-y-señales-propias).
- `SelectorNota` **hereda** de `QFrame` y **compone** cinco botones-estrella. Qt llama a su `keyPressEvent` con cada tecla; las que no usa, las pasa a `super()`, y siguen hacia la ventana. Repasa [UD3, apartado 7](../../UD3-componentes-reutilizables/apuntes.md#7-un-componente-por-herencia-selectornota) y [apartado 8](../../UD3-componentes-reutilizables/apuntes.md#8-ratón-teclado-y-foco-en-un-componente-propio).
- **Promote to:** en Designer se coloca un `QWidget` y se promociona a la clase propia; la cabecera, `selector_nota.h`, da el nombre del módulo. Repasa [Usar un componente propio desde Qt Designer](../../UD2-pyside6-y-qt-designer/apuntes-ampliacion.md#2-usar-un-componente-propio-desde-qt-designer).

**Qué hay que hacer.**

1. Crea `selector_nota.py`, el componente. Al final tiene una prueba propia: `python selector_nota.py` abre tres selectores solos, sin valora:

   <details><summary><code>selector_nota.py</code></summary>

```python
"""El componente SelectorNota: cinco estrellas para elegir una nota de 1 a 5."""
from PySide6.QtCore import Property, Qt, Signal
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QToolButton


class SelectorNota(QFrame):
    """Cinco estrellas para elegir una nota de 1 a 5, con el ratón o con el teclado.

    Propiedad nota (int): de 1 a 5; 0 si aún no se ha elegido ninguna.
    Señal notaCambiada(int): se emite cada vez que cambia la nota.
    Método limpiar(): vuelve a «sin nota» (0).
    """

    LLENA = "★"
    VACIA = "☆"

    # La señal propia se declara en la CLASE, no dentro de __init__
    notaCambiada = Signal(int)

    def __init__(self, parent=None):
        # Primero, la parte de QFrame: sin esta línea no sería un control válido
        super().__init__(parent)
        self._nota = 0
        # El componente entero recibe el foco, con Tab y con un clic
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.crear_estrellas()
        self._dibujar()

    def crear_estrellas(self):
        # Composición: cinco botones-estrella y la nota en número, en fila
        disposicion = QHBoxLayout(self)
        disposicion.setContentsMargins(4, 2, 4, 2)
        disposicion.setSpacing(0)
        self._estrellas = []
        for valor in range(1, 6):
            estrella = QToolButton()
            estrella.setAutoRaise(True)                         # sin borde de botón
            estrella.setFocusPolicy(Qt.FocusPolicy.NoFocus)     # el foco lo tiene el componente
            estrella.setToolTip(f"{valor} de 5")
            estrella.setStyleSheet("font-size: 20px;")
            # valor=valor: cada estrella recuerda su propio número
            estrella.clicked.connect(lambda _=False, valor=valor: self._set_nota(valor))
            disposicion.addWidget(estrella)
            self._estrellas.append(estrella)
        self._numero = QLabel()
        self._numero.setMinimumWidth(24)
        disposicion.addSpacing(8)
        disposicion.addWidget(self._numero)
        disposicion.addStretch()

    # ── La propiedad «nota» ──────────────────────────────────────────────
    def _get_nota(self):
        return self._nota

    def _set_nota(self, valor):
        valor = max(0, min(5, valor))       # siempre entre 0 y 5
        if valor == self._nota:
            return                          # sin cambios: no se redibuja ni se avisa
        self._nota = valor
        self._dibujar()
        self.notaCambiada.emit(valor)

    nota = Property(int, _get_nota, _set_nota, notify=notaCambiada)

    def limpiar(self):
        self._set_nota(0)

    # ── El dibujo: lo que se ve siempre coincide con la nota ─────────────
    def _dibujar(self):
        for valor, estrella in enumerate(self._estrellas, start=1):
            estrella.setText(self.LLENA if valor <= self._nota else self.VACIA)
        self._numero.setText(str(self._nota) if self._nota else "–")
        # Lo que dice el lector de pantalla, además del nombre, que lo pone la ventana
        self.setAccessibleDescription(f"{self._nota} de 5" if self._nota else "Sin nota")

    # ── El teclado: Qt llama a este método con cada tecla, si tiene el foco ──
    def keyPressEvent(self, evento):
        tecla = evento.key()
        if Qt.Key.Key_1 <= tecla <= Qt.Key.Key_5:
            self._set_nota(tecla - Qt.Key.Key_0)
        elif tecla == Qt.Key.Key_Right:
            self._set_nota(max(1, self._nota + 1))
        elif tecla == Qt.Key.Key_Left:
            self._set_nota(max(1, self._nota - 1))
        else:
            super().keyPressEvent(evento)   # las demás teclas (Intro…) siguen hacia la ventana

    # ── El foco: un marco mientras lo tiene, para que se vea dónde está el teclado ──
    def focusInEvent(self, evento):
        self.setFrameShape(QFrame.Shape.StyledPanel)
        super().focusInEvent(evento)

    def focusOutEvent(self, evento):
        self.setFrameShape(QFrame.Shape.NoFrame)
        super().focusOutEvent(evento)


if __name__ == "__main__":
    # Prueba del componente solo, sin la ventana de valora:  python selector_nota.py
    import sys

    from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

    app = QApplication(sys.argv)
    ventana = QWidget()
    ventana.setWindowTitle("Prueba de SelectorNota")
    capa = QVBoxLayout(ventana)
    ultima = QLabel("Aún no ha cambiado ninguna nota")
    for nombre in ("Docente", "Materiales", "Clases"):
        selector = SelectorNota()
        selector.setAccessibleName(f"Nota de {nombre.lower()}")
        # La señal llega con la nota nueva; nombre=nombre: cada selector recuerda el suyo
        selector.notaCambiada.connect(lambda nota, nombre=nombre: ultima.setText(f"{nombre}: {nota}"))
        capa.addWidget(selector)
    capa.addWidget(ultima)
    ventana.show()
    sys.exit(app.exec())
```

   </details>

2. En Designer, abre `ventana.ui` y cambia las tres notas por estrellas. Para cada una: borra el `QSpinBox`, arrastra en su sitio un **Widget** (*Containers*) y ponle sus propiedades; después, clic derecho → **Promote to…**, *Promoted class name* `SelectorNota` y *Header file* `selector_nota.h` (**Add** la primera vez, y **Promote**):

   | Control | Clase | Propiedades |
   |---|---|---|
   | `selDocente`, `selMateriales`, `selClases` | `SelectorNota` (promocionado desde `QWidget`) | `accessibleName`: Nota de docente, Nota de materiales, Nota de clases; `focusPolicy`: `StrongFocus` |
   | `grpValoraciones` | `QGroupBox` | `title`: Valoraciones; debajo de `grpResumen`, con un **Vertical Layout** |
   | `tblValoraciones` | `QTableView` | `accessibleName`: Valoraciones guardadas; `editTriggers`: `NoEditTriggers`; `selectionMode`: `SingleSelection`; `selectionBehavior`: `SelectRows`; `horizontalHeaderStretchLastSection`: marcado; `verticalHeaderVisible`: desmarcado |

   Vuelve a unir cada etiqueta con su selector en **Edit Buddies**, y en **Edit Tab Order** pon `selDocente`, `selMateriales`, `selClases`, `btnGuardar` y `tblValoraciones`. La ventana, de 480 × 640. Guarda y regenera `ui_ventana.py`.
3. Reescribe `ventana.py`: los selectores en lugar de los *spin boxes*, la tabla y `Intro` para guardar:

   <details><summary><code>ventana.py</code></summary>

```python
"""La ventana principal de valora: la lógica. El diseño está en ventana.ui (Qt Designer).

Por capas: aquí no hay SQL (está en almacen.py) ni cálculos (están en modelo.py).
La ventana recoge las notas, se las da al almacén y copia el resumen que calcula el modelo.
"""
from PySide6.QtCore import QSortFilterProxyModel, Qt
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QMainWindow

import almacen
import estilos
from dialogo_pesos import DialogoPesos
from modelo import CATEGORIAS, NOMBRES, Pesos, Valora, resumir
from ui_ventana import Ui_VentanaPrincipal


class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        # El diseño: setupUi crea en self.ui cada control de ventana.ui, también los SelectorNota
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)
        self.pesos = Pesos()                    # 40, 30 y 30, los de partida
        self.agrupar_controles()
        self.crear_tabla()
        self.conectar_senales()
        # El aspecto: la hoja de estilo vale para la ventana y para todo lo que contiene
        self.setStyleSheet(estilos.ESTILO)
        self.actualizar_resumen()               # al abrir: el resumen de lo guardado
        self.ui.selDocente.setFocus()

    def agrupar_controles(self):
        # Los controles de cada categoría, por su nombre interno: los bucles no repiten código
        self.selectores = {
            "docente": self.ui.selDocente,
            "materiales": self.ui.selMateriales,
            "clases": self.ui.selClases,
        }
        self.etiquetas_media = {
            "docente": self.ui.lblMediaDocente,
            "materiales": self.ui.lblMediaMateriales,
            "clases": self.ui.lblMediaClases,
        }

    def crear_tabla(self):
        # Model/View: el modelo guarda las filas; la tabla de Designer solo las dibuja
        self.modelo_tabla = QStandardItemModel(0, 4, self)
        self.modelo_tabla.setHorizontalHeaderLabels(["Nº", "Docente", "Materiales", "Clases"])
        # El proxy, entre el modelo y la vista, ordena sin tocar el modelo
        self.proxy = QSortFilterProxyModel(self)
        self.proxy.setSourceModel(self.modelo_tabla)
        self.ui.tblValoraciones.setModel(self.proxy)
        # Un clic en una cabecera ordena por esa columna; al abrir (-1), en el orden del modelo
        self.ui.tblValoraciones.setSortingEnabled(True)
        self.ui.tblValoraciones.sortByColumn(-1, Qt.SortOrder.AscendingOrder)

    # ── Qué pasa con cada cosa ───────────────────────────────────────────
    def conectar_senales(self):
        # La ventana usa el componente por su API: su señal, su propiedad y su método
        for selector in self.selectores.values():
            selector.notaCambiada.connect(self.actualizar_guardar)
        self.ui.btnGuardar.clicked.connect(self.guardar)
        self.ui.actionGuardar.triggered.connect(self.guardar)
        self.ui.actionPesos.triggered.connect(self.cambiar_pesos)
        self.ui.actionSalir.triggered.connect(self.close)

    def actualizar_guardar(self):
        """«Guardar» solo se activa cuando las tres categorías tienen nota."""
        completo = all(selector.nota > 0 for selector in self.selectores.values())
        self.ui.btnGuardar.setEnabled(completo)
        self.ui.actionGuardar.setEnabled(completo)

    def guardar(self):
        if not self.ui.btnGuardar.isEnabled():
            return                              # falta alguna nota: Intro no guarda
        notas = [self.selectores[categoria].nota for categoria in CATEGORIAS]
        almacen.guardar_valora(Valora(*notas))
        self.vaciar_formulario()
        self.actualizar_resumen()
        # Un mensaje en la barra de estado durante 3000 ms: se ve que se ha guardado
        self.ui.statusbar.showMessage("Valoración guardada", 3000)

    # Intro en las estrellas guarda: el selector pasa a super() las teclas que no usa,
    # y llegan hasta aquí. (Con el foco en un botón, Intro lo pulsa el propio botón)
    def keyPressEvent(self, evento):
        if evento.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.guardar()
        else:
            super().keyPressEvent(evento)

    def vaciar_formulario(self):
        # Sin notas para la siguiente persona, y el foco en la primera categoría
        for selector in self.selectores.values():
            selector.limpiar()
        self.ui.selDocente.setFocus()

    def cambiar_pesos(self):
        dialogo = DialogoPesos(self.pesos, self)
        # exec() abre el diálogo y espera a que se cierre: True si se ha aceptado
        if not dialogo.exec():
            return                              # Cancelar: no cambia nada
        nuevos = dialogo.pesos()
        if nuevos == self.pesos:
            # Aceptar sin cambiar nada: el mensaje no dice que haya cambiado
            self.ui.statusbar.showMessage("Los pesos no han cambiado", 3000)
            return
        self.pesos = nuevos
        self.actualizar_resumen()
        self.ui.statusbar.showMessage("Pesos cambiados", 3000)

    def actualizar_resumen(self):
        # Lo guardado, leído una vez: el resumen y la tabla enseñan lo mismo
        valoras = almacen.leer_valoras()
        self.mostrar_resumen(resumir(valoras, self.pesos))
        self.mostrar_tabla(valoras)

    def mostrar_resumen(self, resumen):
        # El modelo ya lo ha calculado; la ventana solo copia cada texto en su etiqueta
        self.ui.lblTotal.setText(resumen.total)
        for categoria, etiqueta in self.etiquetas_media.items():
            etiqueta.setText(f"{NOMBRES[categoria]}: {resumen.medias[categoria]}")
        self.ui.lblPesos.setText(f"Pesos: {resumen.pesos}")
        self.ui.lblGlobal.setText(f"Nota global: {resumen.nota_global}")

    def mostrar_tabla(self, valoras):
        # Se vacía y se vuelve a llenar: la tabla enseña siempre lo que hay guardado
        self.modelo_tabla.setRowCount(0)
        for numero, valora in enumerate(valoras, start=1):
            datos = [numero] + [valora.nota(categoria) for categoria in CATEGORIAS]
            fila = []
            for dato in datos:
                celda = QStandardItem()
                # El dato tal cual, como número: se ordena como número (el 2 antes que el 12)
                celda.setData(dato, Qt.ItemDataRole.DisplayRole)
                fila.append(celda)
            self.modelo_tabla.appendRow(fila)
```

   </details>

4. Ejecuta `python main.py`.

**Qué cambia y por qué.**

- **`SelectorNota` se usa por su interfaz.** La ventana conecta `notaCambiada`, lee `nota` y llama a `limpiar()`; nunca toca las estrellas de dentro. Si mañana las estrellas se dibujaran de otra manera, la ventana no cambiaría.
- `_set_nota` limita la nota de 0 a 5 y **solo avisa si cambia**: un clic en la estrella que ya estaba marcada no emite la señal.
- `_dibujar` pone las estrellas, el número y la **descripción accesible** («4 de 5»): el lector de pantalla dice el nombre que pone la ventana («Nota de docente») y el valor que pone el componente.
- Las estrellas tienen `NoFocus` y el componente, `StrongFocus`: `Tab` lleva al selector entero, no a cada estrella, y el marco (`focusInEvent`) enseña dónde está el teclado (criterio 2.4.7, foco visible).
- **`Intro` guarda**: el selector no usa `Intro` y lo pasa a `super()`, así que llega a `keyPressEvent` de la ventana. Por eso `guardar` empieza comprobando el botón: sin las tres notas, `Intro` no hace nada.
- **La tabla:** `mostrar_tabla` vacía el modelo y lo vuelve a llenar con lo guardado, así que la tabla y el resumen siempre coinciden. `setData(dato, DisplayRole)` guarda el número como número: al ordenar, el 2 va antes que el 12. `sortByColumn(-1)` hace que, al abrir, salga en el orden en que se guardó.
- `actualizar_resumen` lee la base de datos una sola vez y se la pasa al resumen y a la tabla.

**Comprueba que…**

- Al abrir, cada categoría tiene cinco estrellas vacías y una raya, el cursor está en docente (con su marco) y la tabla está vacía, con las columnas Nº, Docente, Materiales y Clases.
- Un clic en la cuarta estrella de docente da un 4; en materiales, la tecla `3` da un 3, la flecha derecha lo sube a 4 y la izquierda lo baja a 3.
- Con docente y materiales puestos, `Intro` no guarda nada; con clases a 5, `Intro` guarda: la tabla tiene una fila, las estrellas se vacían y el cursor vuelve a docente.
- Con 12 valoraciones guardadas, dos clics en la cabecera «Nº» las ordenan de mayor a menor como números: 12, 11, 10…; un clic en «Docente», de la nota más baja a la más alta.
- La tabla no deja escribir en sus celdas.
- La barra de estado dice «Cambia cuánto cuenta cada categoría en la nota global» con «Pesos…» señalado en el menú.
- Con el Narrador, en docente con un 4, dice «Nota de docente» y «4 de 5».

**Hazlo tú.** Haz que, en las estrellas, `Inicio` ponga un 1 y `Fin` un 5, como en cualquier control deslizante.

<details><summary>Solución</summary>

En `keyPressEvent`, de `selector_nota.py`, antes del `else`:

```python
        elif tecla == Qt.Key.Key_Home:
            self._set_nota(1)               # Inicio: la nota más baja
        elif tecla == Qt.Key.Key_End:
            self._set_nota(5)               # Fin: la más alta
```

Solo cambia el componente: la ventana recibe la nota nueva por `notaCambiada`, como siempre, y activa el botón si hace falta.

</details>


## Semana 10 · Pruebas, ajustes que se recuerdan y documentación

**Qué se consigue.** Pruebas automáticas del modelo y del componente, con pytest y pytest-qt. valora recuerda los pesos y el tamaño de la ventana al volver a abrirla, con `QSettings`. `SelectorNota` está documentado: `help(SelectorNota)` explica cómo usarlo.

**Lo que hay que saber.**

- Es lo de la actividad [A32 · Probar, documentar y empaquetar](../../UD3-componentes-reutilizables/actividades/A32-probar-documentar-y-empaquetar.md).
- Una **prueba unitaria** es una función `test_…` que prepara algo, hace una acción y comprueba el resultado con `assert`. **pytest-qt** añade `qtbot`, que hace clics y pulsa teclas en un control y espera señales. Repasa [UD3, apartado 3](../../UD3-componentes-reutilizables/apuntes.md#3-pruebas-unitarias) y [«Pruebas que no engañan»](../../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).
- **`QSettings`** guarda preferencias pequeñas (el tamaño de la ventana, los pesos) fuera del programa; en Windows, en el registro. Se guardan en `closeEvent`, al cerrar, y se leen al abrir, con su tipo: `value("pesos/docente", 40, type=int)`. Repasa [UD3, apartado 6](../../UD3-componentes-reutilizables/apuntes.md#6-recordar-el-estado-qsettings-y-closeevent) y [apartado 11](../../UD3-componentes-reutilizables/apuntes.md#11-leer-de-qsettings-con-su-tipo).
- Un componente se documenta con *docstrings*: qué es, sus propiedades, sus señales, sus métodos y un ejemplo. `help()` los enseña. Repasa [UD3, apartado 4](../../UD3-componentes-reutilizables/apuntes.md#4-documentar-y-empaquetar).

**Qué hay que hacer.**

1. Crea `test_modelo.py`, las pruebas de los cálculos, sin ventanas ni base de datos:

   <details><summary><code>test_modelo.py</code></summary>

```python
"""Pruebas del modelo: los cálculos, sin ventanas ni base de datos.

Se ejecutan desde la carpeta del proyecto:  python -m pytest -v
"""
import pytest

from modelo import Pesos, Valora, media, nota_global, resumir

# Tres valoraciones de ejemplo
VALORAS = [Valora(4, 3, 5), Valora(5, 2, 4), Valora(3, 4, 3)]


def test_media_de_una_categoria():
    assert media(VALORAS, "docente") == 4.0          # (4 + 5 + 3) / 3
    assert media(VALORAS, "materiales") == 3.0       # (3 + 2 + 4) / 3


def test_sin_valoraciones_no_hay_media_ni_nota_global():
    assert media([], "docente") is None
    assert nota_global([], Pesos()) is None


def test_nota_global_ponderada():
    # docente 4.0 · 40 + materiales 3.0 · 30 + clases 4.0 · 30 = 370 → 3.7
    # pytest.approx: con decimales, 0.1 + 0.2 no da exactamente 0.3
    assert nota_global(VALORAS, Pesos(40, 30, 30)) == pytest.approx(3.7)


def test_cambiar_los_pesos_cambia_la_nota_global():
    # Valor límite: todo el peso en docente, y la nota global es la media de docente
    assert nota_global(VALORAS, Pesos(100, 0, 0)) == pytest.approx(4.0)


def test_pesos_validos_y_aviso():
    assert Pesos(40, 30, 30).validos
    assert Pesos(40, 30, 30).aviso == ""
    assert not Pesos(40, 30, 20).validos
    assert Pesos(40, 30, 20).aviso == "Faltan 10 puntos para llegar a 100 %"
    assert Pesos(50, 30, 30).aviso == "Sobran 10 puntos: la suma pasa de 100 %"


def test_resumen_y_textos():
    resumen = resumir(VALORAS, Pesos())
    assert resumen.total == "3 valoraciones"
    assert resumen.medias == {"docente": "4.0", "materiales": "3.0", "clases": "4.0"}
    assert resumen.nota_global == "3.7"
    assert resumen.pesos == "Docente 40 % · Materiales 30 % · Clases 30 %"
    assert resumir([Valora(5, 5, 5)], Pesos()).total == "1 valoración"
    assert resumir([], Pesos()).total == "Aún no hay valoraciones"
    assert resumir([], Pesos()).nota_global == "–"
```

   </details>

2. Crea `test_selector_nota.py`, las pruebas del componente, con `qtbot`:

   <details><summary><code>test_selector_nota.py</code></summary>

```python
"""Pruebas del componente SelectorNota con pytest-qt.

Se ejecutan desde la carpeta del proyecto:  python -m pytest -v
"""
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QToolButton

from selector_nota import SelectorNota


def crear(qtbot):
    # Cada prueba, con un selector nuevo. qtbot lo cierra al terminar la prueba
    selector = SelectorNota()
    qtbot.addWidget(selector)
    return selector


def test_empieza_sin_nota(qtbot):
    selector = crear(qtbot)
    assert selector.nota == 0


def test_clic_en_la_cuarta_estrella(qtbot):
    selector = crear(qtbot)
    # Para hacer clic hay que encontrar las estrellas: la prueba mira dentro; la ventana, nunca
    estrellas = selector.findChildren(QToolButton)
    assert len(estrellas) == 5
    with qtbot.waitSignal(selector.notaCambiada, timeout=1000) as espera:
        qtbot.mouseClick(estrellas[3], Qt.MouseButton.LeftButton)   # la cuarta (se cuenta desde 0)
    assert espera.args == [4]
    assert selector.nota == 4


def test_teclado(qtbot):
    selector = crear(qtbot)
    qtbot.keyClick(selector, Qt.Key.Key_3)
    assert selector.nota == 3
    qtbot.keyClick(selector, Qt.Key.Key_Right)
    assert selector.nota == 4
    qtbot.keyClick(selector, Qt.Key.Key_Left)
    qtbot.keyClick(selector, Qt.Key.Key_Left)
    assert selector.nota == 2


def test_inicio_y_fin(qtbot):
    # Inicio y Fin llevan a los extremos, como en cualquier control deslizante
    selector = crear(qtbot)
    qtbot.keyClick(selector, Qt.Key.Key_End)
    assert selector.nota == 5
    qtbot.keyClick(selector, Qt.Key.Key_Home)
    assert selector.nota == 1


def test_limpiar(qtbot):
    selector = crear(qtbot)
    selector.nota = 5
    selector.limpiar()
    assert selector.nota == 0


def test_lo_que_dice_el_lector_de_pantalla(qtbot):
    selector = crear(qtbot)
    assert selector.accessibleDescription() == "Sin nota"
    selector.nota = 3
    assert selector.accessibleDescription() == "3 de 5"
```

   </details>

3. Ejecuta las pruebas, desde la carpeta `valora`:

   ```powershell
   python -m pytest -v
   ```

4. En `selector_nota.py`, documenta el módulo, la clase, la propiedad y `limpiar()`. El código no cambia:

   <details><summary><code>selector_nota.py</code></summary>

```python
"""El componente SelectorNota: cinco estrellas para elegir una nota de 1 a 5.

Solo depende de PySide6. Se crea por código, SelectorNota(), o se coloca en Qt Designer
con Promote to (clase base QWidget, clase SelectorNota, cabecera selector_nota.h).
"""
from PySide6.QtCore import Property, Qt, Signal
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QToolButton


class SelectorNota(QFrame):
    """Cinco estrellas para elegir una nota de 1 a 5, con el ratón o con el teclado.

    Propiedad:
        nota (int): la nota elegida, de 1 a 5; 0 si aún no se ha elegido ninguna.
            Valor por defecto: 0. Un valor fuera de 0 a 5 se queda en el límite.
    Señal:
        notaCambiada(int): se emite cada vez que cambia la nota, con la nota nueva.
    Método:
        limpiar(): vuelve a «sin nota» (0).
    Ratón:
        un clic en una estrella da esa nota.
    Teclado (con el foco en el componente):
        teclas 1 a 5 → esa nota; flecha derecha → una más; flecha izquierda → una menos;
        Inicio → 1; Fin → 5. Las demás teclas (Intro…) siguen hacia la ventana.
    Accesibilidad:
        el componente pone su descripción («4 de 5» o «Sin nota»); el nombre
        («Nota de docente») lo pone quien lo usa, con setAccessibleName.

    Ejemplo:
        selector = SelectorNota()
        selector.setAccessibleName("Nota de docente")
        selector.notaCambiada.connect(lambda nota: print("Nota:", nota))
        selector.nota = 4
    """

    LLENA = "★"
    VACIA = "☆"

    # La señal propia se declara en la CLASE, no dentro de __init__
    notaCambiada = Signal(int)

    def __init__(self, parent=None):
        # Primero, la parte de QFrame: sin esta línea no sería un control válido
        super().__init__(parent)
        self._nota = 0
        # El componente entero recibe el foco, con Tab y con un clic
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.crear_estrellas()
        self._dibujar()

    def crear_estrellas(self):
        # Composición: cinco botones-estrella y la nota en número, en fila
        disposicion = QHBoxLayout(self)
        disposicion.setContentsMargins(4, 2, 4, 2)
        disposicion.setSpacing(0)
        self._estrellas = []
        for valor in range(1, 6):
            estrella = QToolButton()
            estrella.setAutoRaise(True)                         # sin borde de botón
            estrella.setFocusPolicy(Qt.FocusPolicy.NoFocus)     # el foco lo tiene el componente
            estrella.setToolTip(f"{valor} de 5")
            estrella.setStyleSheet("font-size: 20px;")
            # valor=valor: cada estrella recuerda su propio número
            estrella.clicked.connect(lambda _=False, valor=valor: self._set_nota(valor))
            disposicion.addWidget(estrella)
            self._estrellas.append(estrella)
        self._numero = QLabel()
        self._numero.setMinimumWidth(24)
        disposicion.addSpacing(8)
        disposicion.addWidget(self._numero)
        disposicion.addStretch()

    # ── La propiedad «nota» ──────────────────────────────────────────────
    def _get_nota(self):
        return self._nota

    def _set_nota(self, valor):
        valor = max(0, min(5, valor))       # siempre entre 0 y 5
        if valor == self._nota:
            return                          # sin cambios: no se redibuja ni se avisa
        self._nota = valor
        self._dibujar()
        self.notaCambiada.emit(valor)

    nota = Property(int, _get_nota, _set_nota, notify=notaCambiada,
                    doc="La nota elegida, de 1 a 5; 0 si aún no hay ninguna. Por defecto, 0.")

    def limpiar(self):
        """Vuelve a «sin nota» (0)."""
        self._set_nota(0)

    # ── El dibujo: lo que se ve siempre coincide con la nota ─────────────
    def _dibujar(self):
        for valor, estrella in enumerate(self._estrellas, start=1):
            estrella.setText(self.LLENA if valor <= self._nota else self.VACIA)
        self._numero.setText(str(self._nota) if self._nota else "–")
        # Lo que dice el lector de pantalla, además del nombre, que lo pone la ventana
        self.setAccessibleDescription(f"{self._nota} de 5" if self._nota else "Sin nota")

    # ── El teclado: Qt llama a este método con cada tecla, si tiene el foco ──
    def keyPressEvent(self, evento):
        tecla = evento.key()
        if Qt.Key.Key_1 <= tecla <= Qt.Key.Key_5:
            self._set_nota(tecla - Qt.Key.Key_0)
        elif tecla == Qt.Key.Key_Right:
            self._set_nota(max(1, self._nota + 1))
        elif tecla == Qt.Key.Key_Left:
            self._set_nota(max(1, self._nota - 1))
        elif tecla == Qt.Key.Key_Home:
            self._set_nota(1)               # Inicio: la nota más baja
        elif tecla == Qt.Key.Key_End:
            self._set_nota(5)               # Fin: la más alta
        else:
            super().keyPressEvent(evento)   # las demás teclas (Intro…) siguen hacia la ventana

    # ── El foco: un marco mientras lo tiene, para que se vea dónde está el teclado ──
    def focusInEvent(self, evento):
        self.setFrameShape(QFrame.Shape.StyledPanel)
        super().focusInEvent(evento)

    def focusOutEvent(self, evento):
        self.setFrameShape(QFrame.Shape.NoFrame)
        super().focusOutEvent(evento)


if __name__ == "__main__":
    # Prueba del componente solo, sin la ventana de valora:  python selector_nota.py
    import sys

    from PySide6.QtWidgets import QApplication, QVBoxLayout, QWidget

    app = QApplication(sys.argv)
    ventana = QWidget()
    ventana.setWindowTitle("Prueba de SelectorNota")
    capa = QVBoxLayout(ventana)
    ultima = QLabel("Aún no ha cambiado ninguna nota")
    for nombre in ("Docente", "Materiales", "Clases"):
        selector = SelectorNota()
        selector.setAccessibleName(f"Nota de {nombre.lower()}")
        # La señal llega con la nota nueva; nombre=nombre: cada selector recuerda el suyo
        selector.notaCambiada.connect(lambda nota, nombre=nombre: ultima.setText(f"{nombre}: {nota}"))
        capa.addWidget(selector)
    capa.addWidget(ultima)
    ventana.show()
    sys.exit(app.exec())
```

   </details>

5. En `ventana.py`, los ajustes: una función que los abre, `restaurar_ajustes` al final del `__init__` y `closeEvent`. `self.pesos` ya no empieza en `Pesos()`: lo pone `restaurar_ajustes`:

   <details><summary><code>ventana.py</code>: lo que cambia</summary>

```python
def abrir_ajustes():
    """Los ajustes de valora. En Windows se guardan en el registro, en la clave DAM2 > valora.

    Va en una función para que las pruebas la cambien por un archivo temporal.
    """
    return QSettings("DAM2", "valora")

# …

class VentanaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        # El diseño: setupUi crea en self.ui cada control de ventana.ui, también los SelectorNota
        self.ui = Ui_VentanaPrincipal()
        self.ui.setupUi(self)
        self.agrupar_controles()
        self.crear_tabla()
        self.conectar_senales()
        # El aspecto: la hoja de estilo vale para la ventana y para todo lo que contiene
        self.setStyleSheet(estilos.ESTILO)
        # Lo último, con todo creado: los pesos y el tamaño de la última vez, y el resumen
        self.restaurar_ajustes()
        self.actualizar_resumen()
        self.ui.selDocente.setFocus()

    # …

    # ── Recordar los pesos y el tamaño de la ventana entre ejecuciones ───
    def restaurar_ajustes(self):
        ajustes = abrir_ajustes()
        # La primera vez no hay nada guardado: value devuelve el valor por defecto
        geometria = ajustes.value("ventana/geometria")
        if geometria is not None:
            self.restoreGeometry(geometria)
        # type=int: lo guardado puede volver como texto, y los pesos son números
        por_defecto = Pesos()                   # 40, 30 y 30, los de partida
        self.pesos = Pesos(*(ajustes.value(f"pesos/{categoria}", por_defecto.peso(categoria), type=int)
                             for categoria in CATEGORIAS))

    # …

    # Qt llama a este método al cerrar la ventana (con la X, con Ctrl + Q…)
    def closeEvent(self, evento):
        ajustes = abrir_ajustes()
        ajustes.setValue("ventana/geometria", self.saveGeometry())
        for categoria in CATEGORIAS:
            ajustes.setValue(f"pesos/{categoria}", self.pesos.peso(categoria))
        super().closeEvent(evento)
```

   </details>

6. Ejecuta `python main.py`, y la documentación del componente:

   ```powershell
   python -c "import selector_nota; help(selector_nota.SelectorNota)"
   ```

**Qué cambia y por qué.**

- **Las pruebas del modelo no abren ninguna ventana**: como los cálculos están en `modelo.py`, sin Qt ni SQL, se prueban con tres valoraciones de ejemplo. Es lo que se ganó al repartir valora en capas en la semana 4.
- `pytest.approx(3.7)`: con decimales, el ordenador no da exactamente 3.7, y `==` fallaría por una diferencia mínima.
- `qtbot.addWidget(selector)` hace que el selector se cierre al terminar cada prueba, y cada prueba empieza con uno nuevo. `waitSignal` comprueba que la señal llega y con qué valor. La prueba busca las estrellas con `findChildren`; la ventana nunca lo hace.
- **Las preferencias, en `QSettings`; los datos, en SQLite.** Los pesos y el tamaño son de quien usa valora en ese ordenador; las valoraciones, de todos.
- `closeEvent` lo llama Qt al cerrar la ventana, con la X o con `Ctrl + Q`: es el único momento en que hay que guardar. `super().closeEvent(evento)` deja que la ventana se cierre como siempre.
- `restaurar_ajustes` da el valor por defecto si no hay nada guardado (la primera vez), y `type=int` asegura que los pesos vuelven como números, no como texto.
- `abrir_ajustes` es una función aparte para que las pruebas de las semanas 11 y 12 la cambien por un archivo temporal y no toquen los ajustes de verdad.
- El *docstring* de la clase es lo que lee quien va a usar el componente sin abrir el código: qué propiedad, qué señal, qué método, qué teclas y un ejemplo.

**Comprueba que…**

- `python -m pytest -v` dice `12 passed`: seis pruebas de `test_modelo.py` y seis de `test_selector_nota.py`.
- Con dos valoraciones, 4, 3, 5 y 2, 3, 3, al cambiar los pesos a 60, 20 y 20 %, agrandar la ventana y cerrarla, al volver a abrir valora el resumen dice «Pesos: Docente 60 % · Materiales 20 % · Clases 20 %» y «Nota global: 3.2», y la ventana tiene el tamaño en que se dejó.
- `help(selector_nota.SelectorNota)` enseña el *docstring*, con la propiedad `nota`, la señal `notaCambiada`, el método `limpiar()`, las teclas y el ejemplo.

**Hazlo tú.** Escribe en `test_selector_nota.py` una prueba de valor límite: con la nota en 5, la flecha derecha la deja en 5 y **no emite** `notaCambiada`. Comprueba que pasa, y que falla si en `_set_nota` se quita el `return` de «sin cambios».

<details><summary>Solución</summary>

```python
def test_en_el_limite_no_pasa_de_5_ni_avisa(qtbot):
    # Valor límite: con 5 estrellas, la flecha derecha no cambia nada y no avisa
    selector = crear(qtbot)
    selector.nota = 5
    with qtbot.assertNotEmitted(selector.notaCambiada):
        qtbot.keyClick(selector, Qt.Key.Key_Right)
    assert selector.nota == 5
```

`assertNotEmitted` es lo contrario de `waitSignal`: la prueba falla si la señal se emite dentro del `with`. Sin el `return`, `_set_nota(6)` se queda en 5, pero redibuja y emite `notaCambiada(5)`, y la prueba falla aunque la nota sea correcta: comprueba también lo que no se ve. `python -m pytest -v` dice `13 passed`.

</details>

## Semana 11 · Valorar con gestos de la mano

**Qué se consigue.** Con «Gestos de la mano» (`Ctrl + G`) se enciende la cámara, y se valora con gestos: pulgar arriba y abajo suben y bajan una estrella, victoria pasa a la categoría siguiente y la palma abierta guarda. El teclado y el ratón siguen haciendo lo mismo. `ventana.py` no cambia.

**Lo que hay que saber.**

- Es lo de las actividades [A41 · Teachable Machine](../../UD4-interfaces-naturales/actividades/A41-teachable-machine.md) y [A42 · Gestos de la mano](../../UD4-interfaces-naturales/actividades/A42-gestos-de-la-mano.md). Repasa [UD4, apartado 1](../../UD4-interfaces-naturales/apuntes.md#1-interfaces-naturales-tipos-ventajas-y-límites): una interfaz natural es una alternativa, nunca la única forma.
- El **reconocedor de gestos de MediaPipe** ya viene entrenado: en cada imagen dice qué gesto ve y con qué **confianza**, de 0 a 1. Repasa [Los gestos de la mano](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#4-los-gestos-de-la-mano) y [«Reconocer gestos: confianza, umbral y confirmación»](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).
- Un gesto cuenta si su confianza pasa del **umbral** (0,6) durante varios fotogramas seguidos (**confirmación**, 5), y solo cuando cambia: mantenerlo no lo repite.
- El detector es un `QObject` que lee la cámara con un **`QTimer`**, no con un bucle, para que la ventana siga respondiendo, y **solo emite una señal** con el gesto. Qué significa cada gesto lo decide la ventana. Repasa [UD4, apartado 8](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#8-una-interfaz-natural-dentro-de-una-aplicación-de-qt) y [«La ventana con gestos»](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).
- Una interfaz natural se diseña con criterio: para quién, alternativa, retroalimentación, errores, entorno, privacidad y esfuerzo. Repasa [UD4, apartado 6](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).

**Qué hay que hacer.**

1. Descarga el modelo de gestos (unos 8 MB) en la carpeta `valora`:

   ```powershell
   Invoke-WebRequest https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/latest/gesture_recognizer.task -OutFile gesture_recognizer.task
   ```

2. Crea `gestos.py`, el detector. Al final tiene su propia prueba, sin ventana: `python gestos.py` escribe en la terminal cada gesto nuevo (`Ctrl + C` para salir):

   <details><summary><code>gestos.py</code></summary>

```python
"""El detector de gestos de la mano con la cámara, para usarlo en una ventana de Qt.

Usa el reconocedor de gestos de MediaPipe, que ya viene entrenado y reconoce siete gestos:
Closed_Fist (puño), Open_Palm (palma abierta), Pointing_Up (índice arriba), Thumb_Down
(pulgar abajo), Thumb_Up (pulgar arriba), Victory (victoria) e ILoveYou («te quiero»).

Interfaz:
    DetectorGestos(parent=None)
    iniciar() / detener()      enciende y apaga la cámara; iniciar() devuelve si ha podido
    gestoDetectado(str)        señal: el nombre del gesto, una vez por gesto nuevo
    error(str)                 señal: no se ha podido abrir la cámara o cargar el modelo

No sabe nada de valoraciones: solo avisa del gesto que ve. El significado lo pone la ventana.
"""
import time
from pathlib import Path

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision
from PySide6.QtCore import QObject, QTimer, Signal

# El modelo ya entrenado, junto a este archivo
MODELO = Path(__file__).with_name("gesture_recognizer.task")

# El nombre en español de cada gesto, para los mensajes
NOMBRES = {"Closed_Fist": "puño", "Open_Palm": "palma abierta", "Pointing_Up": "índice arriba",
           "Thumb_Down": "pulgar abajo", "Thumb_Up": "pulgar arriba", "Victory": "victoria",
           "ILoveYou": "te quiero"}


class DetectorGestos(QObject):
    gestoDetectado = Signal(str)
    error = Signal(str)

    UMBRAL = 0.6           # confianza mínima, de 0 a 1, para aceptar un gesto
    CONFIRMAR = 5          # fotogramas seguidos con el mismo gesto para darlo por bueno

    def __init__(self, parent=None):
        super().__init__(parent)
        self._captura = None
        self._reconocedor = None
        # Un QTimer, no un bucle: entre una lectura y otra, Qt sigue atendiendo la ventana
        self._temporizador = QTimer(self)
        self._temporizador.timeout.connect(self._leer_fotograma)
        self._candidato, self._repeticiones, self._ultimo = None, 0, None

    # ── Encender y apagar ────────────────────────────────────────────────
    def iniciar(self):
        try:
            self._reconocedor = self._crear_reconocedor()
        except Exception as e:
            self.error.emit(f"No se ha podido cargar el modelo de gestos: {e}")
            return False
        self._captura = cv2.VideoCapture(0)
        if not self._captura.isOpened():
            self.error.emit("No se ha podido abrir la cámara.")
            self.detener()
            return False
        self._inicio = time.monotonic()
        self._temporizador.start(66)       # unos 15 fotogramas por segundo
        return True

    def detener(self):
        self._temporizador.stop()
        if self._captura is not None:
            self._captura.release()        # la cámara no es de Qt: se suelta a mano
            self._captura = None
        if self._reconocedor is not None:
            self._reconocedor.close()
            self._reconocedor = None
        self._candidato, self._repeticiones, self._ultimo = None, 0, None

    def _crear_reconocedor(self):
        opciones = vision.GestureRecognizerOptions(
            # Python lee el archivo y se lo pasa a MediaPipe: en Windows, MediaPipe no abre rutas con ñ o tildes
            base_options=mp_python.BaseOptions(model_asset_buffer=MODELO.read_bytes()),
            running_mode=vision.RunningMode.VIDEO,     # imágenes seguidas de un vídeo
            num_hands=1,
        )
        return vision.GestureRecognizer.create_from_options(opciones)

    # ── Cada fotograma: leer, reconocer y decidir ────────────────────────
    def _leer_fotograma(self):
        ok, imagen = self._captura.read()
        if not ok:
            return
        imagen = cv2.flip(imagen, 1)                              # como un espejo
        rgb = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)             # MediaPipe trabaja en RGB
        instante = int((time.monotonic() - self._inicio) * 1000)  # milisegundos, siempre creciente
        resultado = self._reconocedor.recognize_for_video(
            mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb), instante)
        gesto = None
        if resultado.gestures:
            mejor = resultado.gestures[0][0]                      # el gesto más probable de la mano
            if mejor.category_name != "None" and mejor.score > self.UMBRAL:
                gesto = mejor.category_name
        self._procesar(gesto)

    def _procesar(self, gesto):
        """Emite el gesto solo cuando se repite CONFIRMAR fotogramas y es distinto del anterior."""
        if gesto == self._candidato:
            self._repeticiones += 1
        else:
            self._candidato, self._repeticiones = gesto, 1
        if self._repeticiones == self.CONFIRMAR:
            if gesto is not None and gesto != self._ultimo:
                self.gestoDetectado.emit(gesto)
            self._ultimo = gesto


if __name__ == "__main__":
    # Prueba del detector solo, sin ventana: escribe en la terminal cada gesto nuevo (Ctrl + C para salir)
    import signal
    import sys

    from PySide6.QtCore import QCoreApplication

    signal.signal(signal.SIGINT, signal.SIG_DFL)     # Ctrl + C termina el programa
    app = QCoreApplication(sys.argv)
    detector = DetectorGestos()
    detector.gestoDetectado.connect(lambda g: print(f"Gesto: {NOMBRES.get(g, g)} ({g})"))
    detector.error.connect(print)
    if detector.iniciar():
        sys.exit(app.exec())
```

   </details>

3. Crea `ventana_gestos.py`: una ventana que **hereda** de `VentanaPrincipal` y le añade el detector, la opción del menú y lo que hace cada gesto:

   <details><summary><code>ventana_gestos.py</code></summary>

```python
"""La ventana de valora con gestos de la mano.

VentanaConGestos hereda de VentanaPrincipal: es la misma ventana, con todo lo que ya hace,
y le añade los gestos. ventana.py no se toca. Los gestos los reconoce DetectorGestos (gestos.py).

Gestos, sobre la categoría que tiene el foco:
    pulgar arriba  → una estrella más
    pulgar abajo   → una estrella menos
    victoria       → la categoría siguiente
    palma abierta  → guardar la valoración, si están las tres notas
Para repetir el mismo gesto, se baja la mano y se vuelve a hacer.
"""
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QMessageBox

import gestos
from modelo import CATEGORIAS, NOMBRES
from ventana import VentanaPrincipal


class VentanaConGestos(VentanaPrincipal):
    def __init__(self):
        super().__init__()          # lo primero: la ventana de siempre, con su diseño y sus conexiones
        self.crear_detector()
        self.crear_accion_gestos()

    def crear_detector(self):
        # El detector, hijo de la ventana: avisa con una señal de cada gesto nuevo
        self.detector = gestos.DetectorGestos(self)
        self.detector.gestoDetectado.connect(self.aplicar_gesto)
        self.detector.error.connect(self.avisar_error)

    def crear_accion_gestos(self):
        # Una opción marcable en el menú: marcada, la cámara está encendida; desmarcada, apagada
        self.accion_gestos = QAction("Gestos de la &mano", self)
        self.accion_gestos.setCheckable(True)
        self.accion_gestos.setShortcut("Ctrl+G")
        self.accion_gestos.toggled.connect(self.activar_gestos)
        self.ui.menuValora.insertAction(self.ui.actionSalir, self.accion_gestos)   # antes de «Salir»

    # ── Encender y apagar la cámara ──────────────────────────────────────
    def activar_gestos(self, activar):
        if not activar:
            self.detector.detener()
            self.ui.statusbar.showMessage("Gestos desactivados", 3000)
        elif self.detector.iniciar():
            self.ui.statusbar.showMessage(
                "Gestos activados: pulgar arriba o abajo, victoria para cambiar de categoría "
                "y palma abierta para guardar")
        else:
            # No se ha podido: se desmarca, y eso vuelve a llamar a este método con False
            self.accion_gestos.setChecked(False)

    def avisar_error(self, mensaje):
        QMessageBox.warning(self, "Gestos de la mano", mensaje)

    # ── Qué hace cada gesto ──────────────────────────────────────────────
    def categoria_activa(self):
        """La categoría cuyas estrellas tienen el foco; si no lo tiene ninguna, la primera."""
        foco = self.focusWidget()
        for categoria in CATEGORIAS:
            if self.selectores[categoria] is foco:
                return categoria
        return CATEGORIAS[0]

    def aplicar_gesto(self, gesto):
        categoria = self.categoria_activa()
        selector = self.selectores[categoria]
        if gesto == "Thumb_Up":
            selector.nota = max(1, selector.nota + 1)       # como la flecha derecha
        elif gesto == "Thumb_Down":
            selector.nota = max(1, selector.nota - 1)       # como la flecha izquierda
        elif gesto == "Victory":
            # La categoría siguiente; después de la última, vuelve a la primera (%)
            categoria = CATEGORIAS[(CATEGORIAS.index(categoria) + 1) % len(CATEGORIAS)]
            selector = self.selectores[categoria]
            selector.setFocus()
        elif gesto == "Open_Palm":
            if self.ui.btnGuardar.isEnabled():
                self.guardar()                              # dice «Valoración guardada»
            else:
                self.ui.statusbar.showMessage("Palma abierta: faltan notas para guardar", 3000)
            return
        else:
            return                                          # los demás gestos no hacen nada
        # Lo que ha entendido la aplicación, para que se vea que el gesto ha llegado
        nota = f"{selector.nota} de 5" if selector.nota else "sin nota"
        self.ui.statusbar.showMessage(f"{gestos.NOMBRES[gesto].capitalize()}: {NOMBRES[categoria]}, {nota}", 3000)

    # ── Al cerrar la ventana, la cámara se apaga ─────────────────────────
    def closeEvent(self, evento):
        self.detector.detener()
        super().closeEvent(evento)          # la de VentanaPrincipal: guarda los pesos y el tamaño
```

   </details>

4. En `main.py`, la ventana es ahora `VentanaConGestos`:

   <details><summary><code>main.py</code></summary>

```python
"""valora: valoraciones anónimas de un módulo.

Se ejecuta desde la carpeta del proyecto, con el entorno virtual activado:
    python main.py
"""
import sys

from PySide6.QtWidgets import QApplication

import almacen
from ventana_gestos import VentanaConGestos


def main():
    # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
    almacen.crear_bd()
    app = QApplication(sys.argv)
    ventana = VentanaConGestos()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

   </details>

5. Crea las pruebas, sin cámara: las del detector, con una cámara y un modelo falsos, y las de la ventana, llamando a `aplicar_gesto` como si el gesto llegara del detector:

   <details><summary><code>test_gestos.py</code></summary>

```python
"""Pruebas del detector de gestos, sin cámara ni modelo: se le dan resultados inventados.

El detector solo avisa de un gesto cuando el modelo lo ve con confianza suficiente,
en varios fotogramas seguidos, y es distinto del anterior. Eso es lo que se prueba.

Se ejecutan desde la carpeta del proyecto:  python -m pytest -v
"""
from types import SimpleNamespace

import numpy as np

from gestos import DetectorGestos


def crear(qtbot):
    """Un detector y la lista de los gestos de los que va avisando."""
    detector = DetectorGestos()
    avisos = []
    detector.gestoDetectado.connect(avisos.append)
    return detector, avisos


def ver(detector, gesto, veces):
    """Como si el modelo viera el mismo gesto (o ninguno, None) en varios fotogramas seguidos."""
    for _ in range(veces):
        detector._procesar(gesto)


def test_un_gesto_cuenta_al_quinto_fotograma(qtbot):
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 4)
    assert avisos == []
    ver(detector, "Thumb_Up", 1)
    assert avisos == ["Thumb_Up"]


def test_mantener_el_gesto_cuenta_una_sola_vez(qtbot):
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 30)            # dos segundos con el pulgar arriba
    assert avisos == ["Thumb_Up"]


def test_para_repetirlo_hay_que_bajar_la_mano(qtbot):
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 5)
    ver(detector, None, 5)                   # sin gesto: la mano baja
    ver(detector, "Thumb_Up", 5)
    assert avisos == ["Thumb_Up", "Thumb_Up"]


def test_un_fotograma_suelto_no_cuenta(qtbot):
    # Mientras la mano pasa de un gesto a otro, el modelo puede ver otro gesto en un fotograma
    detector, avisos = crear(qtbot)
    ver(detector, "Thumb_Up", 3)
    ver(detector, "Victory", 1)
    ver(detector, "Thumb_Up", 3)
    assert avisos == []


class CamaraFalsa:
    """Hace de cv2.VideoCapture: cada read() da una imagen negra."""

    def read(self):
        return True, np.zeros((48, 64, 3), dtype=np.uint8)


class ReconocedorFalso:
    """Hace del modelo: ve siempre el mismo gesto, con la confianza que se le diga."""

    def __init__(self, gesto, confianza):
        self.categoria = SimpleNamespace(category_name=gesto, score=confianza)

    def recognize_for_video(self, imagen, instante):
        return SimpleNamespace(gestures=[[self.categoria]])


def con_confianza(qtbot, confianza):
    """Los gestos de los que avisa el detector tras diez fotogramas con esa confianza."""
    detector, avisos = crear(qtbot)
    detector._captura = CamaraFalsa()
    detector._reconocedor = ReconocedorFalso("Victory", confianza)
    detector._inicio = 0
    for _ in range(10):
        detector._leer_fotograma()
    return avisos


def test_con_poca_confianza_no_cuenta(qtbot):
    assert con_confianza(qtbot, 0.5) == []


def test_con_confianza_suficiente_cuenta(qtbot):
    assert con_confianza(qtbot, 0.9) == ["Victory"]
```

   </details>

   <details><summary><code>test_ventana_gestos.py</code></summary>

```python
"""Pruebas de los gestos, sin cámara: se llama a aplicar_gesto como si el gesto lo hubiera
enviado el detector.

Se ejecutan desde la carpeta del proyecto:  python -m pytest -v
"""
import pytest
from PySide6.QtCore import QSettings

import almacen
from ventana_gestos import VentanaConGestos


@pytest.fixture
def ventana(qtbot, tmp_path, monkeypatch):
    # Una base de datos y unos ajustes nuevos, en una carpeta temporal: los de verdad no se tocan
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    monkeypatch.setattr("ventana.abrir_ajustes",
                        lambda: QSettings(str(tmp_path / "ajustes.ini"), QSettings.Format.IniFormat))
    almacen.crear_bd()
    v = VentanaConGestos()
    qtbot.addWidget(v)
    return v


def test_pulgar_arriba_y_pulgar_abajo(ventana):
    ventana.aplicar_gesto("Thumb_Up")
    ventana.aplicar_gesto("Thumb_Up")
    assert ventana.ui.selDocente.nota == 2
    ventana.aplicar_gesto("Thumb_Down")
    assert ventana.ui.selDocente.nota == 1


def test_palma_abierta_guarda_solo_con_las_tres_notas(ventana):
    ventana.aplicar_gesto("Open_Palm")
    assert almacen.leer_valoras() == []
    for selector in (ventana.ui.selDocente, ventana.ui.selMateriales, ventana.ui.selClases):
        selector.nota = 4
    ventana.aplicar_gesto("Open_Palm")
    assert len(almacen.leer_valoras()) == 1


def test_la_opcion_del_menu(ventana):
    assert ventana.accion_gestos in ventana.ui.menuValora.actions()
    assert ventana.accion_gestos.isCheckable()
    assert ventana.accion_gestos.shortcut().toString() == "Ctrl+G"
```

   </details>

6. Ejecuta `python -m pytest -v` y `python main.py`.

**Qué cambia y por qué.**

- **`ventana.py` no se toca.** `VentanaConGestos` hereda de `VentanaPrincipal`: es la misma ventana, con su diseño, sus conexiones y sus ajustes, y le añade solo lo de los gestos. Su `closeEvent` apaga la cámara y llama al de `VentanaPrincipal`, que guarda los ajustes.
- **El detector solo avisa.** `DetectorGestos` no sabe nada de valoraciones: emite `gestoDetectado("Thumb_Up")`. Por eso se prueba solo, y se podría usar en otra aplicación.
- `_procesar` cuenta fotogramas seguidos con el mismo gesto: un fotograma suelto mientras la mano cambia de gesto no cuenta, y mantener el gesto lo cuenta una vez.
- La cámara se lee cada 66 ms con un `QTimer`: entre lectura y lectura, Qt atiende la ventana. Con un `while`, la ventana se quedaría congelada.
- La cámara no es de Qt: `detener()` la suelta con `release()`, al desmarcar la opción y al cerrar la ventana, para que otros programas puedan usarla.
- **Cada gesto hace lo mismo que una tecla:** pulgar arriba es la flecha derecha, pulgar abajo la izquierda, victoria es `Tab` entre categorías y la palma abierta es «Guardar valoración». Los gestos van a la categoría con el foco, la del marco, y la barra de estado dice qué se ha entendido (retroalimentación).
- La opción del menú es **marcable**: marcada, la cámara está encendida. Si la cámara o el modelo fallan, `error` llega a `avisar_error`, que lo dice con un mensaje, y la opción se desmarca.
- `insertAction(self.ui.actionSalir, …)` pone la opción antes de «Salir» sin tocar `ventana.ui`.
- Las pruebas no necesitan cámara: la cámara y el modelo falsos dan siempre lo mismo, y la prueba es igual cada vez.

**Comprueba que…**

- `python -m pytest -v` dice `22 passed`.
- `python gestos.py`, con la cámara, escribe una línea por gesto nuevo, por ejemplo «Gesto: pulgar arriba (Thumb_Up)», y no la repite mientras se mantiene el gesto.
- El menú «Valoración» tiene «Gestos de la mano» (`Ctrl+G`) entre el separador y «Salir». Al marcarla, la barra de estado dice «Gestos activados: …».
- Con el cursor en docente sin nota, pulgar arriba lo pone en 1 y la barra de estado dice «Pulgar arriba: Docente, 1 de 5»; victoria pasa el marco a materiales.
- Con las tres notas, la palma abierta guarda: «Valoración guardada» y una fila más en la tabla. Sin las tres notas, dice «Palma abierta: faltan notas para guardar».
- `Ctrl + G` otra vez apaga la cámara: «Gestos desactivados».
- Con `gesture_recognizer.task` renombrado, al marcar la opción sale un aviso que empieza por «No se ha podido cargar el modelo de gestos», y la opción queda desmarcada. Después, se le devuelve su nombre.

**Hazlo tú.** Haz que el **puño** quite la nota de la categoría que tiene el foco, y apúntalo en el *docstring* de `ventana_gestos.py`.

<details><summary>Solución</summary>

En `aplicar_gesto`, de `ventana_gestos.py`, antes de la palma abierta:

```python
        elif gesto == "Closed_Fist":
            selector.limpiar()                              # vuelve a «sin nota»
```

Y en el *docstring*, en la lista de gestos: `puño → quitar la nota de esa categoría`. La barra de estado dice «Puño: Docente, sin nota», porque el mensaje del final ya trata la nota 0. Solo cambia `ventana_gestos.py`: el detector ya reconocía el puño (`Closed_Fist`), y `limpiar()` es parte de la interfaz de `SelectorNota`.

</details>

## Semana 12 · Pruebas de integración, manual y datos

**Qué se consigue.** Pruebas de integración que prueban valora entera: la ventana, el modelo, el almacén, los ajustes y los gestos, juntos. Sirven de **pruebas de regresión**: si un cambio rompe algo que funcionaba, fallan. Y la documentación: `MANUAL.md`, para quien usa valora, y `DATOS.md`, para quien la mantiene. Es la aplicación terminada.

**Lo que hay que saber.**

- Esta semana, las actividades [A43 · La voz](../../UD4-interfaces-naturales/actividades/A43-la-voz.md), [A44 · El cuerpo](../../UD4-interfaces-naturales/actividades/A44-el-cuerpo.md) y [A45 · Realidad aumentada](../../UD4-interfaces-naturales/actividades/A45-realidad-aumentada.md) prueban y documentan cada una su interfaz natural; valora hace lo mismo con la suya. Repasa [UD4, apartado 7](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación) y [apartado 9](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural).
- Una **prueba unitaria** prueba una pieza sola (el modelo, el selector); una **prueba de integración**, varias piezas juntas, como las usa la aplicación. Una **prueba de regresión** es cualquier prueba que se vuelve a pasar después de un cambio, para ver que no se ha roto nada. Repasa [UD3, apartado 3](../../UD3-componentes-reutilizables/apuntes.md#3-pruebas-unitarias).
- Un *fixture* de pytest prepara lo que necesita cada prueba. Con `tmp_path` y `monkeypatch`, cada prueba usa una base de datos y unos ajustes nuevos, en una carpeta temporal, y los de verdad no se tocan.
- El **manual de usuario** explica cómo se instala y se usa, con las tareas, los problemas frecuentes y una guía de referencia; la **descripción de los datos**, qué se guarda, dónde y con qué estructura.

**Qué hay que hacer.**

1. Crea `test_integracion.py`:

   <details><summary><code>test_integracion.py</code></summary>

```python
"""Pruebas de integración: la ventana, el modelo, el almacén y los ajustes, juntos, con una base
de datos y unos ajustes temporales; y los gestos, emitiendo la señal del detector como si llegara
de la cámara.

Se ejecutan desde la carpeta del proyecto:  python -m pytest -v
"""
import pytest
from PySide6.QtCore import QSettings, Qt, QTimer
from PySide6.QtWidgets import QApplication, QSpinBox

import almacen
from modelo import Valora, resumir
from ventana_gestos import VentanaConGestos


@pytest.fixture
def ventana(qtbot, tmp_path, monkeypatch):
    # Una base de datos y unos ajustes nuevos, en una carpeta temporal: los de verdad no se tocan
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    monkeypatch.setattr("ventana.abrir_ajustes",
                        lambda: QSettings(str(tmp_path / "ajustes.ini"), QSettings.Format.IniFormat))
    almacen.crear_bd()
    v = VentanaConGestos()
    qtbot.addWidget(v)
    return v


def valorar(qtbot, ventana, docente, materiales, clases):
    """Una valoración entera, con el teclado y un clic: las tres notas y «Guardar valoración»."""
    qtbot.keyClick(ventana.ui.selDocente, Qt.Key.Key_0 + docente)
    qtbot.keyClick(ventana.ui.selMateriales, Qt.Key.Key_0 + materiales)
    qtbot.keyClick(ventana.ui.selClases, Qt.Key.Key_0 + clases)
    qtbot.mouseClick(ventana.ui.btnGuardar, Qt.MouseButton.LeftButton)


def test_lo_que_se_guarda_en_la_ventana_llega_a_la_base_de_datos(ventana, qtbot):
    valorar(qtbot, ventana, 4, 3, 5)
    assert almacen.leer_valoras() == [Valora(4, 3, 5)]


def test_intro_en_las_estrellas_guarda(ventana, qtbot):
    ventana.ui.selDocente.nota = 4
    ventana.ui.selMateriales.nota = 3
    qtbot.keyClick(ventana.ui.selClases, Qt.Key.Key_5)
    # Intro no es del selector: lo pasa a super() y llega a la ventana, que guarda
    qtbot.keyClick(ventana.ui.selClases, Qt.Key.Key_Return)
    assert almacen.leer_valoras() == [Valora(4, 3, 5)]


def test_el_resumen_y_la_tabla_son_los_de_lo_guardado(ventana, qtbot):
    valorar(qtbot, ventana, 4, 3, 5)
    valorar(qtbot, ventana, 2, 3, 3)
    # Lo que calcula el modelo con lo que hay en la base de datos...
    esperado = resumir(almacen.leer_valoras(), ventana.pesos)
    # ...es lo que se ve en la ventana
    assert ventana.ui.lblTotal.text() == esperado.total == "2 valoraciones"
    assert ventana.ui.lblMediaClases.text() == f"Clases: {esperado.medias['clases']}" == "Clases: 4.0"
    assert ventana.ui.lblGlobal.text() == f"Nota global: {esperado.nota_global}" == "Nota global: 3.3"
    assert ventana.ui.tblValoraciones.model().rowCount() == 2


def test_los_pesos_del_dialogo_cambian_la_nota_global_y_se_recuerdan(ventana, qtbot):
    valorar(qtbot, ventana, 4, 3, 5)
    valorar(qtbot, ventana, 2, 3, 3)

    def rellenar_y_aceptar():
        # Se ejecuta con el diálogo ya abierto: exec() espera a que se cierre
        dialogo = QApplication.activeModalWidget()
        for campo, peso in zip(dialogo.findChildren(QSpinBox), (60, 20, 20)):
            campo.setValue(peso)
        dialogo.accept()

    QTimer.singleShot(0, rellenar_y_aceptar)
    ventana.ui.actionPesos.trigger()
    assert ventana.ui.lblGlobal.text() == "Nota global: 3.2"     # (3.0 · 60 + 3.0 · 20 + 4.0 · 20) / 100
    ventana.close()                                              # closeEvent guarda los ajustes
    otra = VentanaConGestos()                                    # los mismos ajustes temporales
    qtbot.addWidget(otra)
    assert otra.ui.lblPesos.text() == "Pesos: Docente 60 % · Materiales 20 % · Clases 20 %"
    assert otra.ui.lblGlobal.text() == "Nota global: 3.2"


def test_lo_guardado_sigue_al_volver_a_abrir(ventana, qtbot):
    valorar(qtbot, ventana, 5, 4, 3)
    ventana.close()
    otra = VentanaConGestos()                                    # la misma base de datos temporal
    qtbot.addWidget(otra)
    assert otra.ui.lblTotal.text() == "1 valoración"
    assert otra.ui.lblGlobal.text() == "Nota global: 4.1"       # (5 · 40 + 4 · 30 + 3 · 30) / 100


def test_un_gesto_de_la_camara_cambia_la_nota_y_guarda(ventana):
    ventana.ui.selMateriales.nota = 3
    ventana.ui.selClases.nota = 3
    # El detector avisa como lo haría con la cámara: emite su señal con el nombre del gesto
    ventana.detector.gestoDetectado.emit("Thumb_Up")
    assert ventana.ui.selDocente.nota == 1
    assert ventana.ui.btnGuardar.isEnabled()                     # notaCambiada → actualizar_guardar
    assert ventana.ui.statusbar.currentMessage() == "Pulgar arriba: Docente, 1 de 5"
    ventana.detector.gestoDetectado.emit("Open_Palm")
    assert almacen.leer_valoras() == [Valora(1, 3, 3)]
```

   </details>

2. Ejecuta `python -m pytest -v`.
3. **Una regresión a propósito.** En `selector_nota.py`, en `keyPressEvent`, cambia la última línea, `super().keyPressEvent(evento)`, por `pass`, y vuelve a ejecutar las pruebas. Mira cuál falla y por qué. Después, deshaz el cambio y comprueba que vuelven a pasar todas.
4. Crea `MANUAL.md`:

   <details><summary><code>MANUAL.md</code></summary>

````markdown
# valora · Manual de usuario

valora recoge valoraciones **anónimas** de un módulo: cada persona da de 1 a 5 estrellas al **docente**, a los **materiales** y a las **clases**. Con todas las valoraciones guardadas, muestra la media de cada categoría y una **nota global**, en la que cada categoría cuenta según su peso.

Se maneja con el ratón, con el teclado o con gestos de la mano ante la cámara, y las tres formas hacen lo mismo.

## Contenido

- [Instalar y abrir](#instalar-y-abrir)
- [La ventana](#la-ventana)
- [Valorar](#valorar)
- [Valorar con gestos de la mano](#valorar-con-gestos-de-la-mano)
- [Cambiar los pesos](#cambiar-los-pesos)
- [Problemas frecuentes](#problemas-frecuentes)
- [Guía de referencia](#guía-de-referencia)

## Instalar y abrir

Hace falta Python 3.12 y, para los gestos, una cámara. La carpeta de valora tiene que estar en una ruta corta y sin ñ, tildes ni espacios, por ejemplo `C:\dam\di\valora`.

1. En PowerShell, en la carpeta de valora, la primera vez:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Para los gestos, descarga también el modelo que los reconoce (unos 8 MB), en la misma carpeta:

   ```powershell
   Invoke-WebRequest https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/latest/gesture_recognizer.task -OutFile gesture_recognizer.task
   ```

3. Para abrirla, con el entorno activado (la línea empieza por `(.venv)`):

   ```powershell
   python main.py
   ```

La primera vez se crea `valora.db`, el archivo donde se guardan las valoraciones, en la misma carpeta.

## La ventana

| Zona | Qué tiene |
|---|---|
| Menú **Valoración** | Guardar valoración, Pesos…, Gestos de la mano y Salir |
| Barra de herramientas | «Guardar valoración» y «Pesos», con su icono y su texto |
| **Nueva valoración** | Una fila de cinco estrellas por categoría y el botón «Guardar valoración» |
| **Resumen** | Cuántas valoraciones hay, la media de cada categoría, los pesos y la nota global |
| **Valoraciones** | Una tabla con todas las valoraciones guardadas, una por fila |
| Barra de estado, abajo | Qué acaba de pasar: «Valoración guardada», el gesto que se ha entendido… |

Si todavía no hay ninguna valoración, el resumen dice «Aún no hay valoraciones», las medias salen con una raya y la tabla está vacía.

## Valorar

1. Da una nota a cada categoría:
   - **con el ratón**, un clic en la estrella: la cuarta estrella es un 4;
   - **con el teclado**, `Tab` (o `Alt + D`, `Alt + M` y `Alt + C`) lleva a cada categoría, y en ella las teclas `1` a `5` dan esa nota, las flechas suben o bajan una estrella, `Inicio` pone 1 y `Fin` pone 5.
2. «Guardar valoración» se activa cuando las tres categorías tienen nota. Púlsalo, o pulsa `Intro` o `Ctrl + S`.
3. La barra de estado dice «Valoración guardada», las estrellas se vacían para la siguiente persona, y el resumen y la tabla cuentan una valoración más.

Solo se guardan las tres notas: nada dice quién ha valorado.

En la tabla, un clic en una cabecera ordena por esa columna, y otro, al revés. «Nº» es el orden en que se guardaron.

## Valorar con gestos de la mano

1. Menú **Valoración → Gestos de la mano** (`Ctrl + G`). Se enciende la cámara y la opción sale marcada.
2. Ponte a unos 50 cm de la cámara, con luz, y haz el gesto con la mano entera a la vista:

   | Gesto | Qué hace, en la categoría que tiene el foco |
   |---|---|
   | Pulgar arriba | Una estrella más |
   | Pulgar abajo | Una estrella menos |
   | Victoria (índice y corazón en V) | Pasa a la categoría siguiente; después de clases, vuelve a docente |
   | Puño | Deja la categoría sin nota |
   | Palma abierta | Guarda la valoración, si las tres categorías tienen nota |

3. La barra de estado dice qué ha entendido: «Pulgar arriba: Docente, 4 de 5».
4. Para repetir el mismo gesto, baja la mano y vuelve a hacerlo: mantener el gesto cuenta una sola vez.
5. Para apagar la cámara, otra vez `Ctrl + G`: la barra de estado dice «Gestos desactivados». También se apaga al cerrar valora.

El ratón y el teclado siguen funcionando con los gestos encendidos.

## Cambiar los pesos

Los pesos dicen cuánto cuenta cada categoría en la nota global, en %. Al principio son 40 % docente, 30 % materiales y 30 % clases, y el resumen dice siempre cuáles se están usando.

1. «Pesos…» o `Ctrl + P`.
2. Cambia los tres pesos: con las flechas suben y bajan de 5 en 5. Tienen que **sumar 100**: si no, el diálogo dice cuánto falta o sobra y «Aceptar» está desactivado.
3. «Aceptar» (o `Intro`) los cambia, y la nota global se recalcula con todas las valoraciones. «Cancelar» (o `Esc`) no cambia nada.

valora recuerda los pesos y el tamaño de la ventana: al volver a abrirla, siguen como se dejaron.

## Problemas frecuentes

| Qué pasa | Qué hacer |
|---|---|
| «Guardar valoración» está en gris | Falta la nota de alguna categoría |
| «No se ha podido abrir la cámara.» | Cierra los otros programas que usan la cámara. En Windows, en *Configuración → Privacidad y seguridad → Cámara*, tienen que estar activados el acceso a la cámara y el de las aplicaciones de escritorio |
| «No se ha podido cargar el modelo de gestos» | Falta `gesture_recognizer.task` en la carpeta de valora, o la descarga se cortó: descárgalo otra vez, como en [Instalar y abrir](#instalar-y-abrir) |
| Un gesto no hace nada | Tiene que verse la mano entera, con luz. Para repetir un gesto, baja la mano antes. Mira en la barra de estado qué ha entendido |
| El gesto va a otra categoría | Los gestos van a la categoría que tiene el foco (la que tiene el marco). Cámbiala con victoria, con `Tab` o con un clic |
| Empezar de cero | Con valora cerrada, borra `valora.db`: al abrirla se crea vacía |

## Guía de referencia

**Teclado**

| Tecla | Qué hace |
|---|---|
| `Tab` y `Mayús + Tab` | Pasa a la categoría, al botón o a la tabla siguiente o anterior |
| `Alt + D`, `Alt + M` y `Alt + C` | Van a docente, materiales y clases |
| `1` a `5` | Esa nota, en la categoría que tiene el foco |
| Flecha derecha y flecha izquierda | Una estrella más o una menos (entre 1 y 5) |
| `Inicio` y `Fin` | Nota 1 y nota 5 |
| `Intro` o `Ctrl + S` | Guarda la valoración, si están las tres notas |
| `Ctrl + P` | Abre los pesos |
| `Ctrl + G` | Enciende o apaga los gestos de la mano |
| `Ctrl + Q` | Cierra valora |

**Gestos**

| Gesto | Qué hace |
|---|---|
| Pulgar arriba y pulgar abajo | Una estrella más o una menos |
| Victoria | La categoría siguiente |
| Puño | Sin nota |
| Palma abierta | Guarda la valoración |

**El resumen**

| Dato | Cómo se calcula |
|---|---|
| Media de una categoría | La suma de sus notas entre el número de valoraciones, con un decimal |
| Nota global | Cada media por su peso, sumadas, y entre 100. Con medias 4.0, 3.0 y 5.0 y pesos 40, 30 y 30: (160 + 90 + 150) / 100 = 4.0 |
````

   </details>

5. Crea `DATOS.md`:

   <details><summary><code>DATOS.md</code></summary>

````markdown
# valora · Los datos guardados

Para quien mantiene valora: qué se guarda, dónde y con qué estructura. Lo que se guarda sigue ahí al cerrar la aplicación: es su **información persistente**.

## Dónde se guarda

| Dónde | Qué es | Quién lo crea |
|---|---|---|
| `valora.db` | La base de datos SQLite, con las valoraciones | `almacen.crear_bd()`, al abrir valora la primera vez. Está junto a `almacen.py` (`RUTA_BD`) |
| Los ajustes (`QSettings`) | Los pesos y el tamaño y la posición de la ventana | `closeEvent` de `ventana.py`, al cerrar la ventana. En Windows, en el registro, en `HKEY_CURRENT_USER\Software\DAM2\valora` |
| `gesture_recognizer.task` | El modelo ya entrenado de MediaPipe. No son datos de la aplicación: se puede borrar y volver a descargar | La orden `Invoke-WebRequest` de la instalación (`MANUAL.md`). `gestos.py` lo lee de su misma carpeta (`MODELO`) |

Todo el SQL está en `almacen.py`; ningún otro archivo abre `valora.db`. Los ajustes solo los leen y escriben `restaurar_ajustes` y `closeEvent`, en `ventana.py`, con `abrir_ajustes()`.

## La tabla `valora`

Una fila por valoración. Es anónima: no hay ninguna columna que diga quién valoró ni cuándo.

| Columna | Tipo | Restricciones | Qué guarda |
|---|---|---|---|
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Un número distinto para cada fila, que pone SQLite |
| `docente` | `INTEGER` | `NOT NULL`, `CHECK (docente BETWEEN 1 AND 5)` | La nota del docente, de 1 a 5 |
| `materiales` | `INTEGER` | `NOT NULL`, `CHECK (materiales BETWEEN 1 AND 5)` | La nota de los materiales, de 1 a 5 |
| `clases` | `INTEGER` | `NOT NULL`, `CHECK (clases BETWEEN 1 AND 5)` | La nota de las clases, de 1 a 5 |

Con `CHECK`, SQLite rechaza una nota fuera de 1 a 5 (`sqlite3.IntegrityError`), aunque el código intentara guardarla. «Sin nota» (0) solo existe en la ventana: una valoración se guarda con las tres notas.

## Los ajustes

| Clave | Tipo | Qué guarda | Si no está |
|---|---|---|---|
| `ventana/geometria` | Bytes (`saveGeometry()`) | El tamaño y la posición de la ventana | La ventana abre con el tamaño de `ventana.ui` |
| `pesos/docente` | Número entero | El peso del docente, en % | 40 |
| `pesos/materiales` | Número entero | El peso de los materiales, en % | 30 |
| `pesos/clases` | Número entero | El peso de las clases, en % | 30 |

Los pesos se leen con `type=int`, porque pueden volver como texto. Que sumen 100 lo comprueba el diálogo con el modelo (`Pesos.validos`) antes de aceptarlos.

## Lo que no se guarda

| Dato | Por qué no |
|---|---|
| Las medias y la nota global | Se calculan cada vez con `modelo.resumir()`: no pueden quedar desactualizadas, y al cambiar los pesos se recalculan solas |
| Quién valoró y cuándo | Las valoraciones son anónimas |
| El orden de la tabla | Se ordena al hacer clic en una cabecera; al abrir, sale en el orden en que se guardaron |
| Si los gestos estaban encendidos | La cámara solo se enciende cuando se pide |

## Un ejemplo

Con dos valoraciones y los pesos cambiados a 60, 20 y 20:

| `valora`: `id` | `docente` | `materiales` | `clases` |
|---|---|---|---|
| 1 | 4 | 3 | 5 |
| 2 | 2 | 3 | 3 |

| Ajuste | Valor |
|---|---|
| `pesos/docente` | 60 |
| `pesos/materiales` | 20 |
| `pesos/clases` | 20 |

## Consultar los datos

Con valora cerrada, en la carpeta del proyecto:

```powershell
python -c "import sqlite3; c = sqlite3.connect('valora.db'); print(c.execute('SELECT * FROM valora').fetchall())"
python -c "from PySide6.QtCore import QSettings; a = QSettings('DAM2', 'valora'); print([(k, a.value(k)) for k in a.allKeys() if k.startswith('pesos')])"
```

Con el ejemplo de arriba, la primera sale `[(1, 4, 3, 5), (2, 2, 3, 3)]`, y la segunda, los tres pesos: `[('pesos/clases', 20), ('pesos/docente', 60), ('pesos/materiales', 20)]` (en Windows, el registro los ordena por su nombre).
````

   </details>

**Qué cambia y por qué.**

- Las pruebas de integración usan valora como alguien de verdad: `valorar` pulsa las teclas de las tres notas y hace clic en el botón. Después comprueban lo que ha llegado a la base de datos y lo que enseña la ventana.
- `test_el_resumen_y_la_tabla_son_los_de_lo_guardado` compara la ventana con lo que calcula el modelo con lo guardado: si una capa dejara de hablar bien con otra, fallaría.
- Para probar que los ajustes se recuerdan, la prueba cierra la ventana (y `closeEvent` guarda) y crea otra, con el mismo archivo de ajustes temporal.
- `QTimer.singleShot(0, rellenar_y_aceptar)`: `exec()` del diálogo espera a que se cierre, así que lo que rellena el diálogo tiene que estar programado antes de abrirlo.
- El gesto se prueba emitiendo la señal del detector, `gestoDetectado.emit("Thumb_Up")`, como haría la cámara: se prueba toda la cadena, de la señal a la base de datos, sin cámara.
- En el paso 3 falla `test_intro_en_las_estrellas_guarda`: con `pass`, el selector se queda con `Intro` y la ventana nunca lo recibe. Es una línea de otro archivo, que no parecía tener que ver con guardar: para eso sirve una prueba de regresión.
- `MANUAL.md` habla de tareas («Valorar», «Cambiar los pesos»), no de clases; `DATOS.md` dice qué es persistente (la tabla `valora` y los ajustes) y qué no se guarda, y por qué.

**Comprueba que…**

- `python -m pytest -v` dice `28 passed`: 6 de integración, 6 del modelo, 7 del selector, 6 del detector y 3 de la ventana con gestos.
- Con `pass` en lugar de `super().keyPressEvent(evento)`, dice `1 failed, 27 passed`, y la que falla es `test_intro_en_las_estrellas_guarda`. Al deshacerlo, otra vez `28 passed`.
- `MANUAL.md` tiene su contenido enlazado, la instalación, la ventana, cómo valorar con el teclado, el ratón y los gestos, los pesos, los problemas frecuentes y la guía de referencia con todos los atajos.
- `DATOS.md` describe la tabla `valora`, las cuatro claves de los ajustes y lo que no se guarda; con dos valoraciones guardadas, su primera orden de consulta enseña las dos filas.

**Hazlo tú.** Escribe una prueba de regresión de la documentación, `test_manual.py`: cada atajo del menú «Valoración» tiene que aparecer en `MANUAL.md`, escrito como allí (`Ctrl + S`, entre comillas invertidas). Comprueba que falla si en el manual se borra `Ctrl + G`.

<details><summary>Solución</summary>

```python
"""Regresión de la documentación: cada atajo del menú tiene que estar en MANUAL.md."""
from pathlib import Path

import pytest
from PySide6.QtCore import QSettings

import almacen
from ventana_gestos import VentanaConGestos


@pytest.fixture
def ventana(qtbot, tmp_path, monkeypatch):
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    monkeypatch.setattr("ventana.abrir_ajustes",
                        lambda: QSettings(str(tmp_path / "ajustes.ini"), QSettings.Format.IniFormat))
    almacen.crear_bd()
    v = VentanaConGestos()
    qtbot.addWidget(v)
    return v


def test_cada_atajo_del_menu_esta_en_el_manual(ventana):
    manual = Path(__file__).with_name("MANUAL.md").read_text(encoding="utf-8")
    for accion in ventana.ui.menuValora.actions():
        atajo = accion.shortcut().toString()          # "Ctrl+S"; el separador no tiene
        if atajo:
            # En el manual se escribe con espacios: «Ctrl + S»
            assert f"`{atajo.replace('+', ' + ')}`" in manual, f"Falta {atajo} en MANUAL.md"
```

Recorre las acciones del menú, también «Gestos de la mano», que añade `VentanaConGestos`: si mañana se añade una opción con atajo y no se documenta, la prueba lo dice. Con todo en orden, `29 passed`; sin `Ctrl + G` en el manual, falla con «Falta Ctrl+G en MANUAL.md».

</details>


## Semana 13 · El proyecto integrado en equipo

**Qué se consigue.** Por equipos de 2 o 3, valora ampliada con una **interacción natural propia**, sin solución previa: diseñada con criterio, con su alternativa de teclado y ratón, repartida, probada con pruebas automáticas y con usuarios, y documentada. Se defiende en la semana 14.

**Lo que hay que saber.**

- Todo lo necesario ya se ha hecho: el detector que solo emite una señal y la ventana que hereda (semana 11), las pruebas con un detector falso (semanas 11 y 12) y la documentación (semana 12). La nueva interacción sigue el mismo camino. Repasa [UD4, apartado 8](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#8-una-interfaz-natural-dentro-de-una-aplicación-de-qt).
- Una interfaz natural se decide con los siete criterios del [apartado 6 de UD4](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio): para quién, alternativa, retroalimentación, errores, entorno, privacidad y esfuerzo.
- Las interacciones de las actividades de UD4 sirven de punto de partida: un modelo propio de [Teachable Machine](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#10-entrenar-un-modelo-propio-con-teachable-machine) (A41), [órdenes de voz con Vosk](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#12-órdenes-de-voz-con-vosk) (A43), [puntos del cuerpo](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#13-puntos-del-cuerpo-un-ángulo-un-umbral-y-repeticiones) (A44) o [marcadores ArUco](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#14-marcadores-aruco-realidad-aumentada-con-opencv) (A45).
- Se prueba como en [UD4, apartado 9](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#9-probar-una-aplicación-con-interfaz-natural): pruebas automáticas sin el sensor, y una prueba con personas, con el sensor.

**Qué hay que hacer.**

1. **El equipo y su valora.** Elegid la valora de un miembro, que pase sus 28 pruebas, y copiadla en `C:\dam\di\valora-equipo`, sin `.venv` ni `valora.db`; ahí se hace la ampliación, con su propio entorno virtual. La `valora` de cada estudiante no se toca: es la que se comprueba como instalada.
2. **La interacción.** Elegid para quién y para qué situación es (por ejemplo, «quien no puede usar las manos valora con la voz»), qué órdenes tendrá y qué hace cada una, con su equivalente de teclado y ratón.
3. **El plan.** En `diseno.md` de `valora-equipo`, añadid `## Proyecto integrado` con la tabla de los siete criterios (el **Hazlo tú** de esta semana), la tabla de órdenes y sus equivalentes, y el reparto: qué hace cada miembro (el detector, la ventana, las pruebas, la documentación, la prueba con usuarios) y para qué sesión.
4. **La construcción.** Cumplid estos requisitos mínimos:

   | Nº | Requisito mínimo |
   |---|---|
   | PI1 | La nueva interacción va en archivos nuevos: un detector y una ventana que hereda de `VentanaConGestos`. `ventana.py`, `ventana.ui` y `gestos.py` no cambian |
   | PI2 | El detector es un `QObject` que lee el sensor con un `QTimer`, aplica un umbral o una confirmación y **solo emite una señal** con lo reconocido |
   | PI3 | Cada orden tiene su equivalente con el teclado y con el ratón, y lo que no se reconoce no hace nada |
   | PI4 | Una opción marcable en el menú «Valoración», con su atajo, enciende y apaga el sensor; se apaga también al cerrar, y si no se puede abrir, se avisa y la opción se desmarca |
   | PI5 | La barra de estado dice qué se ha entendido en cada orden |
   | PI6 | Pruebas con pytest-qt y un detector falso: al menos una por orden y una del error. Pasan todas, también las 28 de antes |
   | PI7 | `MANUAL.md` explica cómo instalar y usar la nueva interacción, con su tabla de órdenes, y `DATOS.md` dice si guarda algo nuevo y dónde. `requirements.txt` tiene las librerías nuevas |
   | PI8 | Una prueba con dos personas de otro equipo, con sus resultados y al menos una mejora aplicada, en `diseno.md` |

5. **La prueba.** Probad con dos personas de otro equipo, como en la semana 6: el guion, las tareas sin palabras de botones, una tabla por persona y la lista de problemas por prioridad. Aplicad la mejora más urgente.

**Comprueba que…** cada miembro del equipo tiene `valora-equipo` en su ordenador y se cumple esta lista:

| Nº | Comprobación |
|---|---|
| 1 | `python -m pytest -v` pasa entero, con las pruebas nuevas, en `C:\dam\di\valora-equipo` |
| 2 | Con el sensor, una valoración entera se hace solo con la nueva interacción, y la misma valoración, solo con el teclado |
| 3 | La barra de estado dice lo entendido en cada orden; una orden no reconocida no cambia nada |
| 4 | La opción del menú enciende y apaga el sensor, y sin el sensor (o sin su modelo) sale el aviso y la opción se desmarca |
| 5 | `ventana.py`, `ventana.ui` y `gestos.py` son iguales que los de `pasos/semana12` (con **Compare Selected**, sin diferencias) |
| 6 | `MANUAL.md` y `DATOS.md` cuentan la nueva interacción |
| 7 | `diseno.md` tiene los siete criterios, el reparto y la prueba con usuarios con su mejora |

**Hazlo tú.** Antes de programar, rellenad la tabla de los siete criterios para vuestra interacción: cada criterio con su respuesta concreta para valora y lo que haréis en el código para cumplirlo.

<details><summary>Solución (el ejemplo de los gestos de la semana 11)</summary>

| Criterio | Respuesta para los gestos de valora | En el código |
|---|---|---|
| Para quién | Quien valora desde lejos o tiene dificultades con el ratón | — |
| Alternativa | Cada gesto tiene su tecla: flechas, `Tab` entre categorías, `Intro` | `aplicar_gesto` hace lo mismo que `keyPressEvent` del selector y que «Guardar valoración» |
| Retroalimentación | Se ve qué ha entendido y en qué categoría | La barra de estado: «Pulgar arriba: Docente, 1 de 5»; el marco del foco |
| Errores | Un gesto mal entendido se corrige con otro (pulgar abajo, puño); guardar exige las tres notas | Umbral 0,6 y 5 fotogramas de confirmación; la palma no guarda si falta una nota |
| Entorno | Con poca luz o la mano a medias, no reconoce | No hace nada si no está seguro; el manual pide luz y la mano entera |
| Privacidad | La cámara solo se enciende cuando se pide, y las imágenes no salen del equipo ni se guardan | Opción marcable; `detener()` la suelta al desmarcar y al cerrar |
| Esfuerzo | Levantar la mano cansa en sesiones largas | Pocos gestos por valoración; el teclado siempre disponible |

</details>

## Semana 14 · La defensa

**Qué se consigue.** La defensa del proyecto integrado de cada equipo ante la clase: una demostración, cómo está hecho y las preguntas, que contesta cualquier miembro.

**Lo que hay que saber.**

- La defensa enseña que la ampliación **funciona** (la lista de la semana 13, en vivo) y que el equipo **la entiende**: dónde está cada cosa y qué habría que tocar para cambiarla.
- Se explica con lo que ya hay: el camino de una orden, del sensor a la base de datos (detector → señal → ventana → almacén), los siete criterios y la prueba con usuarios. Repasa [UD4, apartado 7](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación) y [apartado 6](../../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).

**Qué hay que hacer.** Preparad una defensa de **10 minutos**, seguida de **5 minutos de preguntas**, en este orden:

1. **Para quién y por qué** (1 minuto): la situación y los siete criterios, en una frase cada uno.
2. **La demostración** (4 minutos), con `valora.db` vacía: una valoración entera con la nueva interacción y la misma con el teclado; una orden no reconocida; apagar el sensor.
3. **Cómo está hecho** (3 minutos): qué archivo hace qué, y el camino de una orden en el código, de la señal del detector a la barra de estado.
4. **Las pruebas** (2 minutos): `python -m pytest -v` en vivo, y qué se cambió tras la prueba con usuarios.

Cada miembro presenta al menos una parte. En las preguntas, cualquier miembro contesta sobre cualquier parte, también las que hizo otro.

**Comprueba que…**

- El ensayo dura 10 minutos como mucho, y la demostración funciona en el ordenador en que se va a presentar, desde `valora.db` vacía.
- Cada miembro sabe contestar, sin mirar el código, qué archivo y qué método habría que tocar para cambiar el umbral, añadir una orden nueva o cambiar el texto de la barra de estado.

**Hazlo tú.** Ensayad la defensa ante otro equipo, que os haga tres preguntas de «qué habría que tocar para…» sobre valora, y contestadlas.

<details><summary>Solución (tres preguntas sobre valora, con su respuesta)</summary>

| Pregunta | Respuesta |
|---|---|
| ¿Qué habría que tocar para que el pulgar arriba suba dos estrellas? | Solo `aplicar_gesto`, en `ventana_gestos.py`: `selector.nota + 2`. El detector no cambia: solo dice qué gesto ve |
| ¿Y para que el detector acepte gestos con menos confianza? | `UMBRAL`, en `DetectorGestos` (`gestos.py`). Con menos umbral reconoce más, pero se equivoca más |
| ¿Y para añadir una cuarta categoría, «Exámenes»? | `CATEGORIAS` y `NOMBRES` y los campos de `Valora` y `Pesos`, en `modelo.py`; la columna en `crear_bd` y en las dos consultas, en `almacen.py`; un selector y su etiqueta en `ventana.ui`, y en `agrupar_controles`; y las pruebas con los números nuevos. Los bucles de la ventana, el resumen y el diálogo de pesos recorren `CATEGORIAS`, así que no cambian |

</details>

## Si algo falla

| Síntoma | Qué mirar |
|---|---|
| Al activar el entorno sale «la ejecución de scripts está deshabilitada» | Se permite una vez para tu usuario con `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, y se vuelve a activar |
| `ModuleNotFoundError: No module named 'PySide6'` | El entorno no está activado: la línea tiene que empezar por `(.venv)` |
| `ModuleNotFoundError: No module named 'recursos_rc'` | Falta generarlo: `pyside6-rcc recursos.qrc -o recursos_rc.py`, en la carpeta `valora` |
| `ModuleNotFoundError: No module named 'ui_ventana'` | Falta generarlo: `pyside6-uic ventana.ui -o ui_ventana.py` |
| `ModuleNotFoundError: No module named 'selectornota'` | La cabecera de la promoción tiene que ser `selector_nota.h`: en Designer, *Edit* → **Promoted Widgets…**, corrígela, guarda y regenera |
| Windows bloquea Designer («Una directiva de Control de aplicaciones…») | Se abre con `& ".venv\Lib\site-packages\PySide6\designer.exe"` y se genera con `& ".venv\Lib\site-packages\PySide6\uic.exe" -g python ventana.ui -o ui_ventana.py`, como en A26 |
| `sqlite3.OperationalError: no such table: valora` | `main.py` tiene que llamar a `almacen.crear_bd()` antes de crear la ventana |
| `sqlite3.OperationalError: database is locked` | Otro programa tiene abierto `valora.db`: ciérralo |
| Los iconos no salen | Que estén en `recursos.qrc`, que se haya regenerado `recursos_rc.py` y que la ruta del código empiece por `:/` |
| Un cambio en Designer no se ve | Guardar en Designer (`Ctrl + S`) y regenerar `ui_ventana.py` |
| `Intro` en las estrellas no guarda | `keyPressEvent` del selector tiene que pasar a `super()` las teclas que no usa |
| La tabla ordena 1, 10, 11, 2 | El dato se guarda como número, con `setData(dato, Qt.ItemDataRole.DisplayRole)`, no como texto |
| pytest da errores en archivos de `pasos/` | Falta `pytest.ini` en la carpeta `valora`, o pytest se ejecuta desde otra carpeta |
| Después de las pruebas, valora tiene otros pesos | La prueba no cambia `abrir_ajustes` por un archivo temporal: el *fixture* tiene que hacerlo con `monkeypatch` |
| `TypeError` con los pesos al abrir | Los pesos se leen con `type=int` |
| «No se ha podido abrir la cámara.» | Otro programa la está usando, o Windows no da permiso: *Configuración → Privacidad y seguridad → Cámara* |
| «No se ha podido cargar el modelo de gestos» | Falta `gesture_recognizer.task` en la carpeta `valora`, o la descarga se cortó |
| Un gesto mantenido no se repite | Es lo esperado: para repetirlo, se baja la mano y se vuelve a hacer |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\valora` tiene `.venv`, el código de la semana 12, `diseno.md`, `MANUAL.md`, `DATOS.md` y `gesture_recognizer.task`, y `python main.py` abre valora |
| 2 | `python -m pytest -v` dice `28 passed` (más las de los Hazlo tú) |
| 3 | `diseno.md` tiene los perfiles, las tareas, los requisitos con su heurística, el diseño con el enlace al prototipo y la prueba con usuarios |
| 4 | Sin valoraciones, el resumen dice «Aún no hay valoraciones»; con 4, 3, 5 y 2, 3, 3, «2 valoraciones» y «Nota global: 3.3» |
| 5 | «Guardar valoración» solo se activa con las tres notas, y guardar vacía las estrellas y actualiza el resumen y la tabla |
| 6 | Con los pesos 60, 20 y 20 %, «Nota global: 3.2»; unos pesos que no suman 100 no se pueden aceptar |
| 7 | Al cerrar y volver a abrir, valora conserva las valoraciones, los pesos y el tamaño de la ventana |
| 8 | Todo se hace con el teclado, con los atajos del menú, y cada nota tiene su nombre accesible |
| 9 | La tabla se ordena por cualquier columna con un clic en la cabecera |
| 10 | Con «Gestos de la mano», los cinco gestos hacen lo que dice el manual |
| 11 | Sabes decir en qué archivo y en qué método está cada cosa, y qué habría que tocar para añadir una categoría o un gesto |

## Calificación

valora es una actividad más: cuenta en la nota de actividades (**A**), como las demás.

- **Instalada:** valora está en `C:\dam\di\valora`, se ejecuta y cumple la lista final de comprobaciones. Se comprueba en el ordenador de cada estudiante en la semana 14: no se entrega ningún archivo.
- **Entendida:** los cuestionarios de cada unidad, C1 a C4, tienen preguntas sobre lo que se ha añadido a valora en sus semanas.
- **El proyecto integrado:** la ampliación en equipo de la semana 13 está en el ordenador de cada miembro y se defiende en la semana 14, con la lista de comprobaciones de la semana 13.
- Los exámenes parciales preguntan por valora: el **P1**, por lo hecho hasta la semana 6; el **P2**, por todo. La prueba práctica del examen final (**F**) es una ampliación de valora.
