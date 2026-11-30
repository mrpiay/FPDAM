# DI · Proyecto 1 · listareas

**Para descargar:** la [plantilla](listareas-plantilla.zip), con la que se trabaja en todos los pasos, y el [proyecto terminado](listareas-terminado.zip), para compararlo con el propio al final.

## Introducción

**`listareas`** es una lista de tareas de escritorio, hecha con **Python**, **PySide6** (Qt para Python) y **SQLite**. Se escribe una tarea y se añade a la lista; cada tarea se puede marcar como hecha, cambiar de texto o eliminar (después de confirmarlo), y todo queda guardado en una base de datos, en el propio ordenador. Se puede usar entera con el teclado, y sus colores tienen el contraste que piden las pautas de accesibilidad.

Es una aplicación pequeña a propósito: así se ve entera, de principio a fin, cómo se construye una interfaz. Cada **funcionalidad** es el motivo para aprender la teoría que hace falta para ella, justo en ese momento: para guardar las tareas, SQLite; para eliminar una sin equivocarse, los roles de una lista y los mensajes de confirmación; para usarla sin ratón, los atajos y los nombres accesibles. Cada paso enlaza al apartado de los apuntes que lo amplía.

El proyecto tiene dos partes:

- **Parte 1 · El diseño (UD1), sin código.** Antes de programar: qué tiene que hacer y para quién, cómo será la ventana (un *wireframe*) y qué criterios de accesibilidad cumplirá.
- **Parte 2 · La aplicación (UD2).** Ocho pasos: del 1 al 7 se construye `listareas`, una funcionalidad cada vez, y en el 8 se prueba con otra persona.

### Cómo se trabaja con la plantilla

La [plantilla](listareas-plantilla.zip) es la carpeta `listareas`, con esto:

```
listareas
├── requirements.txt    las librerías del proyecto
├── pytest.ini          la configuración de pytest: no se toca
├── main.py             vacío: se rellena en el paso 1
├── ventana.py          vacío: se rellena en el paso 1
└── pasos
    ├── bd.py           vacío: se mueve a su sitio en el paso 3
    ├── estilos.py      vacío: se mueve a su sitio en el paso 7
    ├── paso1           los archivos tal como quedan al final del paso 1
    ├── paso2           … del paso 2
    ├── …
    └── paso8           … del paso 8: la aplicación terminada
```

- `pasos\pasoN\` tiene **todos los archivos del proyecto tal como quedan al final del paso N**, completos. En cada paso, la tabla «Qué cambia» dice qué archivos cambian; esos se abren en `pasos\pasoN\`, se copia todo su contenido (`Ctrl + A` y `Ctrl + C`) y se pega en el archivo del mismo nombre de la carpeta del proyecto, en lugar de lo que había (`Ctrl + A`, `Ctrl + V` y `Ctrl + S`).
- **El proyecto se recorre en orden: cada paso parte de cómo queda el anterior.** El paso 1 empieza con la plantilla recién descomprimida. Para retomarlo en otro paso (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), primero se comprueba que en la carpeta del proyecto está el entorno virtual (`.venv`): si no está, se crea y se instalan los requisitos como en el [paso 1](#paso-1--hola-qt-la-primera-ventana) (`python -m venv .venv`, `.venv\Scripts\Activate.ps1` y `pip install -r requirements.txt`). Después se parte del final del paso anterior: con la aplicación cerrada, desde la carpeta del proyecto, la orden `Copy-Item pasos\paso4\* . -Recurse -Force` deja todos los archivos como quedan al final del paso 4, para seguir en el paso 5 (con otro paso, se cambia el número). Desde ahí se hace ese paso y los siguientes, en orden.
- En la guía, el desplegable de un archivo que ya existía muestra **solo lo que cambia**, con la clase y el método donde está; `# …` marca lo que se omite porque sigue igual. El archivo completo, el que se copia, es el de `pasos\pasoN\`. Los archivos nuevos se muestran enteros.
- Los archivos **nuevos** (`bd.py` en el paso 3 y `estilos.py` en el paso 7) están **vacíos** en `pasos\`. Cuando el paso lo pide, se mueven a su sitio, la carpeta del proyecto, y se rellenan igual, con el contenido de `pasos\pasoN\`.
- La aplicación se ejecuta siempre desde la carpeta del proyecto, con `python main.py`. Los archivos de `pasos\` no se ejecutan: solo se leen y se copian.
- `pytest.ini` es la configuración de pytest, la herramienta de pruebas de los proyectos siguientes: le dice que no busque pruebas en `pasos\` ni en `.venv\`. En `listareas` no se usa ni se toca.

### Cómo es cada paso

| Parte | Qué tiene |
|---|---|
| **Qué se consigue** | La funcionalidad nueva, en una frase |
| **Lo que hay que saber** | La teoría que hace falta para ella, breve, con el enlace al apartado de los apuntes que la amplía |
| **Qué hay que hacer** | Qué archivos se copian de `pasos\pasoN\` y, desplegable, lo que cambia en cada uno |
| **Qué cambia y por qué** | Una tabla con lo que había antes y lo que hay ahora, y el motivo de cada cambio |
| **Comprueba que…** | Lo que tiene que pasar al ejecutar la aplicación. No se pasa al paso siguiente hasta que se cumple |
| **Hazlo tú** | Un cambio pequeño que se hace **sin copiar**, con una pista. La solución está en un desplegable, para comprobarla después |

El cambio de cada «Hazlo tú» ya viene incluido en los archivos del paso siguiente: si estaba bien hecho, al copiarlos no cambia nada en esa parte.

Lo importante no es que la aplicación funcione, sino **saber dónde está cada cosa, para qué sirve y qué habría que tocar para cambiarla**. Por eso cada línea del código lleva su comentario y cada paso explica sus cambios: hay que leerlos, no solo copiarlos.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · El diseño](#parte-1--el-diseño)
  - [D1 · Qué tiene que hacer y para quién](#d1--qué-tiene-que-hacer-y-para-quién)
  - [D2 · El wireframe](#d2--el-wireframe)
  - [D3 · Los criterios de accesibilidad](#d3--los-criterios-de-accesibilidad)
- [Parte 2 · La aplicación](#parte-2--la-aplicación)
  - [Paso 1 · hola-qt: la primera ventana](#paso-1--hola-qt-la-primera-ventana)
  - [Paso 2 · Añadir tareas](#paso-2--añadir-tareas)
  - [Paso 3 · Guardarlas en SQLite](#paso-3--guardarlas-en-sqlite)
  - [Paso 4 · Eliminar con confirmación](#paso-4--eliminar-con-confirmación)
  - [Paso 5 · Editar y marcar como hecha](#paso-5--editar-y-marcar-como-hecha)
  - [Paso 6 · El teclado y los mensajes](#paso-6--el-teclado-y-los-mensajes)
  - [Paso 7 · Los colores](#paso-7--los-colores)
  - [Paso 8 · La prueba de usabilidad](#paso-8--la-prueba-de-usabilidad)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Calificación](#calificación)

---

# Parte 1 · El diseño

Una interfaz se diseña para quien la va a usar, no para quien la programa. Antes de escribir una línea de código se decide qué tiene que hacer, cómo será y qué tendrá que cumplir: cambiar un dibujo cuesta minutos; cambiar una aplicación hecha, horas. Lo que se decide aquí se aplica en la parte 2 y se comprueba en el paso 8.

Cada paso de diseño produce un documento: `D1-requisitos.md`, `listareas-wireframe.drawio` (con su imagen `.png`) y `D3-accesibilidad.md`. Van en una carpeta `diseno`, dentro de la del proyecto.

## D1 · Qué tiene que hacer y para quién

**Qué se consigue.** La lista de requisitos de `listareas` y el análisis de dos listas de tareas que ya existen.

**Lo que hay que saber.**

- **Usabilidad** es lo fácil que es usar la aplicación para conseguir algo; **accesibilidad**, que la pueda usar cualquier persona, también con una discapacidad; la **experiencia de usuario** (UX, *user experience*) es todo lo que siente la persona al usarla, y la **interfaz de usuario** (UI, *user interface*), lo que ve y toca. [UD1, apartado 1](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#1-usabilidad-accesibilidad-y-experiencia-de-usuario).
- Un **requisito** dice qué tiene que hacer la aplicación (**funcional**: «se puede eliminar una tarea») o cómo tiene que hacerlo (**no funcional**: «todo se puede hacer con el teclado»). Se escriben de forma que luego se pueda comprobar si se cumplen.
- Las **diez heurísticas de Nielsen** son reglas generales para encontrar problemas de usabilidad revisando una interfaz. Una **evaluación heurística** recorre la interfaz con ellas y apunta, para cada problema, qué heurística incumple y cómo se arreglaría. [UD1, apartado 2](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen).

**Qué hay que hacer.**

1. Crea la carpeta `C:\dam\di\listareas\diseno` y, dentro, el archivo `D1-requisitos.md`. (La carpeta del proyecto se crea al descomprimir la plantilla, en el paso 1: si todavía no está, crea antes `C:\dam\di\listareas`.)
2. Escribe **para quién** es: una persona que quiere apuntar en el ordenador lo que tiene pendiente y tacharlo al terminarlo. Piensa también en quien no usa el ratón, quien ve poco o quien usa un lector de pantalla: añade a la descripción qué necesita cada una.
3. Copia y completa la lista de requisitos. Los de `listareas` son estos; añade al final los que salgan del análisis del punto 4:

   | Nº | Requisito | Tipo |
   |---|---|---|
   | R1 | Se escribe una tarea y se añade a la lista con un botón o con Intro | Funcional |
   | R2 | Las tareas se guardan: al cerrar y volver a abrir, siguen ahí | Funcional |
   | R3 | Se elimina una tarea, después de confirmarlo | Funcional |
   | R4 | Se cambia el texto de una tarea | Funcional |
   | R5 | Se marca una tarea como hecha, y se puede desmarcar | Funcional |
   | R6 | Todo se puede hacer solo con el teclado | No funcional |
   | R7 | Los textos tienen un contraste de al menos 4,5:1 con su fondo | No funcional |
   | R8 | La aplicación dice qué ha pasado después de cada acción | No funcional |

4. Elige **dos listas de tareas** que existan y que puedas usar (por ejemplo, Microsoft To Do y Google Tasks, en su versión web, o la lista de tareas de tu móvil). Haz en cada una las mismas tareas: añadir una tarea, cambiarle el texto, marcarla como hecha y eliminarla, primero con el ratón y después solo con el teclado. Copia la tabla y rellénala: en cada celda, lo que se ha visto que **cumple** o **incumple** la heurística, y en la última columna, qué se lleva a `listareas`.

   | Heurística | Lista 1: … | Lista 2: … | Para `listareas` |
   |---|---|---|---|
   | 1. Visibilidad del estado del sistema | | | |
   | 2. Relación con el mundo real | | | |
   | 3. Control y libertad | | | |
   | 4. Coherencia y estándares | | | |
   | 5. Prevención de errores | | | |
   | 6. Reconocer mejor que recordar | | | |
   | 7. Flexibilidad y eficiencia de uso | | | |
   | 8. Diseño estético y minimalista | | | |
   | 9. Ayudar a reconocer y corregir errores | | | |
   | 10. Ayuda y documentación | | | |

**Comprueba que…** `D1-requisitos.md` dice para quién es la aplicación, tiene los requisitos R1 a R8 y al menos uno más, y la tabla tiene las diez filas rellenas en las dos listas, cada celda con algo concreto que se ha visto (no «bien» o «mal»).

**Hazlo tú.** Elige el problema más grave que hayas encontrado en las dos listas y escribe un requisito nuevo para que `listareas` no lo tenga, con su número, su tipo y la heurística que lo motiva.

<details>
<summary>Solución</summary>

Un ejemplo: en una de las listas, al eliminar una tarea desaparece al momento, sin preguntar y sin poder deshacerlo (incumple la 3, control y libertad, y la 5, prevención de errores). El requisito R3 ya lo evita en `listareas`, así que el nuevo sería otro, por ejemplo: «R9 · El mensaje de confirmación dice qué tarea se va a eliminar» (no funcional; heurísticas 1 y 5). Es correcto cualquier requisito que salga de un problema visto, que se pueda comprobar y que diga su heurística.

</details>

## D2 · El wireframe

**Qué se consigue.** El *wireframe* de las dos ventanas de `listareas`: la principal y la de editar una tarea.

**Lo que hay que saber.**

- Un **wireframe** es la **estructura** de una pantalla: qué hay y dónde, con cajas y textos, **sin colores, fuentes ni imágenes**. Sirve para decidir la distribución antes de programar, cuando cambiarla es barato. [Del boceto al prototipo](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#1-del-boceto-al-prototipo).
- **Distribución:** lo relacionado, junto; el orden de lectura, de arriba abajo y de izquierda a derecha; los botones principales, donde se esperan. **El control adecuado para cada dato:** un texto corto, un campo de una línea; sí o no, una casilla; una lista de elementos, una lista. **Mensajes:** breves, que digan qué ha pasado y, si piden confirmación, qué se va a hacer. [UD1, apartado 5](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#5-distribuir-los-controles-elegirlos-y-darles-aspecto).
- **Menús:** en el orden estándar (*Archivo*, *Editar*…), con los atajos habituales (`Ctrl + Q` sale, `Supr` elimina, `F2` cambia el nombre). [UD1, apartado 6](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#6-menús-barras-de-herramientas-y-atajos).

Para `listareas`, cada dato con su control:

| Dato | Control | Por qué |
|---|---|---|
| El texto de una tarea nueva | Un campo de texto de una línea, con su etiqueta | Es un texto corto |
| Las tareas | Una lista | Son muchas, del mismo tipo, y se elige una |
| Si una tarea está hecha | Una casilla en cada fila de la lista | Es sí o no, y se ve y se cambia sin salir de la lista |
| El texto nuevo de una tarea, al editarla | Un diálogo con un campo de texto, ya relleno, y «Aceptar» y «Cancelar» | Se cambia una sola cosa, y se puede cancelar |

**Qué hay que hacer.**

1. Abre [app.diagrams.net](https://app.diagrams.net) (diagrams.net, antes draw.io) y elige guardar en **Este dispositivo**. Crea un diagrama en blanco y guárdalo como `listareas-wireframe.drawio` en la carpeta `diseno`.
2. A la izquierda, en **+ Más formas**, activa la biblioteca **Mockups**: tiene ventanas, botones, campos, listas y casillas.
3. Dibuja la **ventana principal**, de arriba abajo: el título («listareas»), la barra de menús (*Archivo* y *Editar*), una fila con la etiqueta «Nueva tarea:», el campo de texto y el botón «Añadir», la etiqueta «Tareas:», la lista (con tres tareas de ejemplo, cada una con su casilla, una de ellas marcada), una fila con los botones «Editar…» y «Eliminar» a la derecha y, abajo del todo, la barra de estado con un mensaje («Tarea añadida»).
4. Al lado de la lista, en una nota, apunta qué tiene cada menú: *Archivo* → *Salir* (`Ctrl + Q`); *Editar* → *Editar tarea…* (`F2`) y *Eliminar tarea* (`Supr`).
5. Dibuja, en otra página del mismo archivo (abajo, **+**), la **ventana de editar una tarea**: el título «Editar tarea», la etiqueta «Tarea:», el campo con el texto actual y los botones «Aceptar» y «Cancelar», abajo a la derecha.
6. Exporta cada página como imagen PNG (*Portable Network Graphics*): *Archivo > Exportar como > PNG*, con el nombre `listareas-wireframe.png` (y `listareas-editar.png` la segunda).

**Comprueba que…** las dos páginas tienen todos los elementos de los puntos 3 y 5, sin colores; los botones de la tarea seleccionada están debajo de la lista, a la derecha; «Editar…» lleva puntos suspensivos, porque abre un diálogo; y cada requisito funcional de D1 (R1 a R5) se puede hacer con algo que está dibujado.

**Hazlo tú.** Añade una tercera página con el **mensaje de confirmación** que sale al eliminar una tarea: su título, su texto y sus botones. Decide qué botón está elegido por defecto y apúntalo.

<details>
<summary>Solución</summary>

Un mensaje con el título «Eliminar tarea», un icono de pregunta, el texto «¿Eliminar la tarea «Repasar SQL»?» (con el texto de la tarea, para que se vea qué se va a borrar; SQL, *Structured Query Language*, es el lenguaje de las bases de datos) y los botones «Sí» y «No». El botón por defecto es **«No»**: si alguien pulsa Intro sin leer, no se borra nada (prevención de errores). Es lo que hace `listareas` en los pasos 4 y 5.

</details>

## D3 · Los criterios de accesibilidad

**Qué se consigue.** La lista de criterios de accesibilidad que cumplirá `listareas`, con el paso en el que se comprueba cada uno.

**Lo que hay que saber.**

- La referencia son las pautas **WCAG** (*Web Content Accessibility Guidelines*), del W3C (*World Wide Web Consortium*), que también se usan en aplicaciones de escritorio. Tienen tres niveles, **A**, **AA** y **AAA**; el que se suele exigir es el **AA**. [UD1, apartado 3](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#3-accesibilidad). Qué otras normas y guías hay (ISO 9241, de la ISO u Organización Internacional de Normalización; EN 301 549, una norma europea, EN; las guías de cada sistema) y cuándo son obligatorias: [UD1, apartado 4](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#4-estándares).
- **Contraste.** El nivel AA pide que el texto normal tenga un contraste de **al menos 4,5:1** con su fondo, y los bordes y las marcas que hacen falta para usar un control (el borde de un campo, la marca del foco), de **al menos 3:1**. El contraste se calcula con la **luminancia relativa** de cada color, *L*, que va de 0 (negro) a 1 (blanco):
  1. Cada componente del color (rojo, verde y azul, de 0 a 255) se divide entre 255. Si queda 0,04045 o menos, se divide entre 12,92; si no, se le suma 0,055, se divide entre 1,055 y se eleva a 2,4.
  2. *L* = 0,2126 · rojo + 0,7152 · verde + 0,0722 · azul (el ojo ve el verde mucho más claro que el azul).
  3. El contraste es (*L* del más claro + 0,05) / (*L* del más oscuro + 0,05). Va de 1:1 (dos colores iguales) a 21:1 (negro sobre blanco).

  No hace falta hacerlo a mano: el [comprobador de contraste de WebAIM](https://webaim.org/resources/contrastchecker/) da el resultado con los dos colores en hexadecimal. Por ejemplo, el texto blanco (`#ffffff`) sobre el rojo puro (`#ff0000`) da **4,0:1**: no llega al AA, y hay que oscurecer el rojo.
- **Teclado.** Todo se tiene que poder hacer sin ratón: un orden de tabulación lógico, el foco siempre visible, atajos con `Alt` en las etiquetas y los menús, y los atajos habituales.
- **Nombres accesibles.** El lector de pantalla lee el nombre de cada control; en Qt es su `accessibleName`. Tiene que contener el texto que se ve, para que quien usa la voz para manejar el ordenador pueda decirlo.
- **No depender solo del color.** Si dos estados (un botón activado y desactivado, una tarea hecha y pendiente) solo se distinguen por el color, quien no distingue bien los colores no los ve. Tiene que cambiar algo más: el texto, el borde, una marca.

**Qué hay que hacer.** Crea `D3-accesibilidad.md` en la carpeta `diseno` y copia esta tabla. Es lo que `listareas` se compromete a cumplir; cada criterio lleva un número, de AC1 a AC7 (AC, de **accesibilidad**), y la columna «Se comprueba» dice en qué paso:

| Nº | Criterio | Cómo se cumple en `listareas` | Se comprueba |
|---|---|---|---|
| AC1 | Contraste del texto de al menos 4,5:1 (AA) | Cada par de colores de la hoja de estilo, calculado | Paso 7 |
| AC2 | Contraste de los bordes y del foco de al menos 3:1 | El borde de los campos y la marca del foco, calculados | Paso 7 |
| AC3 | Todo se puede hacer con el teclado | `Tab` recorre los controles; Intro añade; `Espacio` marca; `F2` edita; `Supr` elimina; `Ctrl + Q` sale | Pasos 6 y 8 |
| AC4 | Las etiquetas tienen atajo y llevan a su campo | «&Nueva tarea:» (`Alt + N`) y «&Tareas:» (`Alt + T`), con su *buddy* | Pasos 6 y 8 |
| AC5 | Cada control tiene un nombre accesible que contiene el texto que se ve | `setAccessibleName` en el campo, la lista y los botones | Pasos 6 y 8 |
| AC6 | Ningún estado se distingue solo por el color | Una tarea hecha lleva la casilla marcada; un botón desactivado, el borde discontinuo | Pasos 5, 7 y 8 |
| AC7 | La aplicación dice qué ha pasado | Un mensaje en la barra de estado después de cada acción | Pasos 6 y 8 |

**Comprueba que…** `D3-accesibilidad.md` tiene los siete criterios, cada uno con su paso, y que cada uno se ve en el wireframe de D2 o se puede añadir a él (por ejemplo, las letras subrayadas de los atajos).

**Hazlo tú.** Con el comprobador de WebAIM (o con la fórmula), calcula el contraste del texto blanco sobre `#4169e1` (*royalblue*, un azul habitual en los ejemplos) y sobre `#f08080` (*lightcoral*, un rojo claro), y di si cada uno cumple el AA para texto normal.

<details>
<summary>Solución</summary>

| Colores | Contraste | ¿AA (4,5:1)? |
|---|---|---|
| Blanco sobre `#4169e1` | 4,85:1 | Sí, por poco |
| Blanco sobre `#f08080` | 2,59:1 | No |

Un rojo claro con texto blanco no se lee bien: no sirve, por ejemplo, para un botón desactivado que tenga que seguir leyéndose.

</details>

---

# Parte 2 · La aplicación

## Paso 1 · hola-qt: la primera ventana

**Qué se consigue.** El proyecto preparado (carpeta, entorno virtual y librerías) y una ventana vacía, titulada «hola-qt».

En cada tecnología nueva, el primer programa es un **«hola»**: el programa más pequeño posible, que solo sirve para comprobar que todo funciona (aquí, que Python, PySide6 y el entorno están bien instalados y que se abre una ventana). En el paso 2, ese «hola» se convierte en el proyecto, `listareas`.

**Lo que hay que saber.**

- **Qt** es una librería, escrita en C++, para crear interfaces gráficas que funcionan en Windows, Linux y macOS. **PySide6** es la forma oficial de usarla desde Python. [UD2, apartado 1](../../UD2-pyside6-y-qt-designer/apuntes.md#1-herramientas-y-librerías).
- Un **entorno virtual** es una carpeta del proyecto, `.venv`, con su propio Python y las librerías de **este** proyecto, separadas de las de otros. Se crea una vez y se **activa** en cada terminal nueva; se nota porque la línea de la terminal empieza por `(.venv)`.
- `requirements.txt` dice qué librerías necesita el proyecto. Aquí, una: `PySide6-Essentials==6.12.*`, la parte básica de PySide6 (ventanas, controles…), en la versión 6.12 con la que está probado; el `*` acepta sus correcciones (6.12.1, 6.12.2…), pero no la 6.13. `sqlite3`, para la base de datos, ya viene con Python. `pip install -r requirements.txt` instala lo que dice el archivo.
- **Lo básico de Python para una ventana:** `import`, clases, herencia, `__init__`, `super().__init__()`, `self` y métodos. Está resumido, con ejemplos, en [UD2, apartado 10](../../UD2-pyside6-y-qt-designer/apuntes.md#10-lo-básico-de-python-para-una-ventana-clases-self-y-métodos).
- **`QApplication` y el bucle de eventos.** Un programa normal se ejecuta de arriba abajo y termina; una aplicación con ventanas se queda esperando clics y teclas. `QApplication(sys.argv)` crea la aplicación de Qt (una sola, y antes que cualquier ventana), `show()` muestra la ventana y `app.exec()` arranca el **bucle de eventos**, que espera un evento, ejecuta el código que le corresponde y vuelve a esperar, hasta que se cierra la ventana. `sys.exit(…)` termina el programa con el resultado de `exec()`, y el bloque `if __name__ == "__main__":` hace que todo esto solo ocurra al ejecutar `python main.py`, no al importar `main` desde otro archivo. [UD2, apartado 9](../../UD2-pyside6-y-qt-designer/apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos).
- **`QMainWindow`** es la ventana típica de una aplicación de escritorio, con sitio preparado para la barra de menús, el contenido, que es el **widget central**, y la barra de estado. [La ventana principal: `QMainWindow`](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes-prototipos-y-auditoria.md#4-la-ventana-principal-qmainwindow).

**Qué hay que hacer.** Hace falta tener instalados Python 3.12 (en el instalador de [python.org](https://www.python.org/downloads/), con la casilla **Add python.exe to PATH** marcada) y VS Code, con la extensión **Python** de Microsoft.

1. Descarga [`listareas-plantilla.zip`](listareas-plantilla.zip) en la carpeta *Descargas*. Abre una terminal **PowerShell** (menú Inicio → «Terminal») y escribe, una línea cada vez:

   ```powershell
   New-Item -ItemType Directory -Force C:\dam\di
   Expand-Archive $HOME\Downloads\listareas-plantilla.zip -DestinationPath C:\dam\di
   cd C:\dam\di\listareas
   code .
   ```

   | Orden | Qué hace |
   |---|---|
   | `New-Item -ItemType Directory -Force C:\dam\di` | Crea la carpeta `C:\dam\di` (y `C:\dam`), si no existe. Es una ruta corta y fuera de OneDrive: con rutas largas, la instalación de PySide6 falla |
   | `Expand-Archive … -DestinationPath C:\dam\di` | Descomprime la plantilla: aparece `C:\dam\di\listareas`. `$HOME\Downloads` es la carpeta *Descargas* |
   | `cd C:\dam\di\listareas` | La terminal pasa a trabajar en la carpeta del proyecto: la línea empieza por `PS C:\dam\di\listareas>` |
   | `code .` | Abre VS Code en la carpeta actual (el `.`). Si pregunta si confías en los autores, *Yes, I trust the authors* |

   Si la carpeta `diseno` de la parte 1 ya estaba creada, queda dentro de `listareas`, junto a los archivos de la plantilla.

2. En VS Code, abre su terminal (*Terminal > New Terminal*, `Ctrl + ñ`). Es PowerShell y ya está en la carpeta del proyecto. Escribe, una línea cada vez:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

   | Orden | Qué hace |
   |---|---|
   | `python -m venv .venv` | Crea el entorno virtual en la carpeta `.venv` |
   | `.venv\Scripts\Activate.ps1` | Lo activa: desde ahora, `python` y `pip` son los de `.venv`, y la línea empieza por `(.venv)` |
   | `pip install -r requirements.txt` | Instala en el entorno las librerías de `requirements.txt`. La primera vez tarda unos minutos |

   Si al activarlo sale «la ejecución de scripts está deshabilitada en este sistema», Windows no deja ejecutar scripts de PowerShell, y `Activate.ps1` lo es. Se permite **una sola vez**, solo para tu usuario, y se vuelve a activar:

   ```powershell
   Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
   .venv\Scripts\Activate.ps1
   ```

3. Elige el intérprete del entorno, para que VS Code reconozca PySide6: `Ctrl + Mayús + P` → «Python: Select Interpreter» → el que tiene `.venv` en su ruta.

Por último, copia en `main.py` y en `ventana.py`, que están vacíos, el contenido de `pasos\paso1\main.py` y `pasos\paso1\ventana.py`. Después, en la terminal:

```powershell
python main.py
```

<details>
<summary><code>pasos\paso1\main.py</code></summary>

```python
# listareas: el punto de entrada. Se ejecuta con «python main.py»
import sys

from PySide6.QtWidgets import QApplication

from ventana import VentanaListareas


def main():
    # La aplicación de Qt: solo una, y antes que cualquier ventana
    app = QApplication(sys.argv)
    ventana = VentanaListareas()
    ventana.show()
    # El bucle de eventos: espera clics y teclas hasta que se cierra la ventana
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
```

</details>

<details>
<summary><code>pasos\paso1\ventana.py</code></summary>

```python
# La ventana principal de listareas
from PySide6.QtWidgets import QMainWindow


class VentanaListareas(QMainWindow):
    """La ventana principal. De momento, vacía: es el «hola» de Qt."""

    def __init__(self):
        # Primero, el constructor de QMainWindow: crea la ventana de Qt
        super().__init__()
        # El «hola» de Qt: el programa más pequeño posible, para comprobar que todo funciona
        self.setWindowTitle("hola-qt")
        self.resize(480, 360)
```

</details>

**Qué hace cada pieza**

| Archivo | Pieza | Qué hace |
|---|---|---|
| `main.py` | `import sys` y `from … import …` | Traen lo que se usa de otros módulos: `sys`, de Python; `QApplication`, de PySide6; `VentanaListareas`, del archivo `ventana.py` |
| `main.py` | `def main():` | Una función con todo el arranque. Se llama desde el `if` del final |
| `main.py` | `QApplication(sys.argv)` | La aplicación de Qt. `sys.argv` son las opciones con las que se lanzó el programa: Qt las lee (por ejemplo, `-style`) |
| `main.py` | `sys.exit(app.exec())` | Arranca el bucle de eventos y, al cerrar la ventana, termina el programa con su resultado |
| `main.py` | `if __name__ == "__main__":` | Solo llama a `main()` si se ejecuta `python main.py`; al importar `main`, no |
| `ventana.py` | `class VentanaListareas(QMainWindow):` | Una clase nueva que **hereda** de `QMainWindow`: es una ventana principal, con todo lo que ya sabe hacer, más lo que se le añada |
| `ventana.py` | `def __init__(self):` | El **constructor**: se ejecuta al crear la ventana, `VentanaListareas()`. `self` es la propia ventana |
| `ventana.py` | `super().__init__()` | Ejecuta antes el constructor de `QMainWindow`, que crea de verdad la ventana de Qt. Va lo primero |
| `ventana.py` | `self.setWindowTitle(…)` y `self.resize(…)` | Métodos que la ventana hereda de Qt: el título y el tamaño inicial, en píxeles |

**Qué cambia y por qué.** Es el primer paso: `main.py` y `ventana.py` estaban vacíos.

| Archivo | Antes | Ahora | Por qué |
|---|---|---|---|
| `main.py` | Vacío | Crea la aplicación, la ventana y arranca el bucle | Cada archivo, una responsabilidad: `main.py` solo arranca |
| `ventana.py` | Vacío | La clase de la ventana | Todo lo que es la ventana (qué tiene y qué hace) irá en esta clase |

**Comprueba que…**

- `pip list` muestra `PySide6-Essentials` en la versión 6.12 (por ejemplo, `6.12.0`).
- `python main.py` abre una ventana vacía titulada «hola-qt», de 480 × 360 píxeles, que se puede mover, cambiar de tamaño y cerrar.
- Mientras la ventana está abierta, la terminal no deja escribir: el programa está dentro de `app.exec()`. Al cerrar la ventana, la terminal vuelve a quedar libre.

**Hazlo tú.** Haz que la ventana no se pueda hacer más pequeña de 320 × 240 píxeles, para que lo que se añada en los pasos siguientes quepa siempre.

*Pista:* las ventanas de Qt tienen un método `setMinimumSize(ancho, alto)`. ¿En qué método de la clase va, y por qué con `self`?

<details>
<summary>Solución</summary>

En el `__init__` de `ventana.py`, debajo de `resize`:

```python
        self.resize(480, 360)
        self.setMinimumSize(320, 240)
```

Va en el `__init__` porque es cómo es la ventana desde que se crea, y con `self` porque es un método de la propia ventana.

</details>

## Paso 2 · Añadir tareas

**Qué se consigue.** Un campo para escribir la tarea, un botón «Añadir» y la lista. Al pulsar el botón **o Intro** en el campo, la tarea pasa a la lista y el campo se vacía. Todavía no se guardan: al cerrar la ventana, se pierden. Con esto, el «hola» del paso 1 se convierte en el proyecto: la ventana pasa a titularse «listareas».

**Lo que hay que saber.**

- **Controles:** `QLineEdit` es un campo de texto de una línea; `QPushButton`, un botón; `QListWidget`, una lista. Se guardan en `self` (`self.campo`) para poder usarlos desde otros métodos; lo que solo se usa en el `__init__` (la distribución) va en una variable normal.
- **Layouts:** colocan los controles solos y los recolocan al cambiar el tamaño de la ventana. `QHBoxLayout` los pone uno al lado de otro; `QVBoxLayout`, uno debajo de otro; `addLayout` mete un layout dentro de otro. Una `QMainWindow` no admite un layout directamente: se pone en un `QWidget` normal, que pasa a ser el **widget central** con `setCentralWidget`. [UD2, apartado 3](../../UD2-pyside6-y-qt-designer/apuntes.md#3-controles-propiedades-y-layouts).
- **Señales y slots:** cuando pasa algo en un control, emite una **señal**, y se ejecuta el **slot**, el método conectado a ella. `clicked` es la del botón; `returnPressed`, la de pulsar Intro en el campo. Las dos se conectan al **mismo método**, así lo que hace «añadir» está escrito una sola vez. El método se pasa **sin paréntesis**: `connect(self.anadir_tarea)` lo guarda para llamarlo en cada clic; `connect(self.anadir_tarea())` lo ejecutaría una vez, ahora, y daría un error. [UD2, apartado 4](../../UD2-pyside6-y-qt-designer/apuntes.md#4-señales-y-slots).
- **`strip()`** quita los espacios del principio y del final de un texto. **`if texto:`** se cumple si el texto no está vacío: en Python, un texto vacío cuenta como falso. Juntos, evitan añadir una tarea vacía o de solo espacios (prevención de errores).

**Qué hay que hacer.** Copia `pasos\paso2\ventana.py` en `ventana.py`. `main.py` no cambia.

<details>
<summary><code>pasos\paso2\ventana.py</code>: lo que cambia</summary>

```python
# La ventana principal de listareas
from PySide6.QtWidgets import (
    QHBoxLayout, QLineEdit, QListWidget, QMainWindow, QPushButton, QVBoxLayout, QWidget,
)


class VentanaListareas(QMainWindow):
    """La ventana principal: escribir una tarea y añadirla a la lista."""

    def __init__(self):
        # Primero, el constructor de QMainWindow: crea la ventana de Qt
        super().__init__()
        self.setWindowTitle("listareas")
        self.resize(480, 360)
        self.setMinimumSize(320, 240)

        # Los controles, en self para usarlos desde los otros métodos
        self.campo = QLineEdit()
        self.boton_anadir = QPushButton("Añadir")
        self.lista = QListWidget()

        # La distribución: el campo y el botón en una fila; debajo, la lista
        fila = QHBoxLayout()
        fila.addWidget(self.campo)
        fila.addWidget(self.boton_anadir)
        capa = QVBoxLayout()
        capa.addLayout(fila)
        capa.addWidget(self.lista)
        # Una QMainWindow no admite un layout: se pone en un widget, que pasa a ser el central
        central = QWidget()
        central.setLayout(capa)
        self.setCentralWidget(central)

        # Las señales: el botón y la tecla Intro en el campo llaman al mismo método
        self.boton_anadir.clicked.connect(self.anadir_tarea)
        self.campo.returnPressed.connect(self.anadir_tarea)

    def anadir_tarea(self):
        # El texto escrito, sin espacios al principio ni al final
        texto = self.campo.text().strip()
        # Solo si queda algo escrito
        if texto:
            self.lista.addItem(texto)
            self.campo.clear()
```

</details>

**Qué cambia y por qué** (en `ventana.py`)

| Antes (paso 1) | Ahora (paso 2) | Por qué |
|---|---|---|
| `from PySide6.QtWidgets import QMainWindow` | Importa también `QHBoxLayout`, `QLineEdit`, `QListWidget`, `QPushButton`, `QVBoxLayout` y `QWidget`, entre paréntesis para repartirlos en varias líneas | Son los controles y layouts nuevos |
| `self.setWindowTitle("hola-qt")` | `self.setWindowTitle("listareas")` | El «hola» se convierte en el proyecto: la ventana ya es la de `listareas` |
| Solo el título y el tamaño | `self.setMinimumSize(320, 240)` | El «Hazlo tú» del paso 1 |
| — | `self.campo`, `self.boton_anadir` y `self.lista` | Los controles, en `self` porque `anadir_tarea` los usa |
| — | `fila` (campo y botón) dentro de `capa` (la fila y, debajo, la lista), en el widget `central` | El campo y su botón van juntos, en el orden de lectura; la lista ocupa el resto |
| — | `clicked` y `returnPressed` conectados a `anadir_tarea` | Dos formas de pedir lo mismo (con el ratón o con el teclado), un solo método |
| — | El método `anadir_tarea` | Lee el texto, le quita los espacios y, si queda algo, lo añade y vacía el campo |

**Comprueba que…**

- La ventana se titula «listareas» y tiene, arriba, el campo y el botón «Añadir» en la misma fila y, debajo, la lista, que crece al agrandar la ventana.
- Al escribir una tarea y pulsar «Añadir», aparece al final de la lista y el campo se vacía. Con Intro, igual.
- Con el campo vacío o con solo espacios, no se añade nada. «  Repasar SQL  » se añade como «Repasar SQL».
- Al cerrar y volver a abrir, la lista está vacía: todavía no se guarda nada.

**Hazlo tú.** Haz que en el campo no se puedan escribir más de 100 caracteres: es mejor impedir una tarea larguísima que avisar después (prevención de errores).

*Pista:* `QLineEdit` tiene un método `setMaxLength(número)`. Se aplica al campo, justo después de crearlo.

<details>
<summary>Solución</summary>

```python
        self.campo = QLineEdit()
        self.campo.setMaxLength(100)
```

Al llegar a 100 caracteres, el campo deja de admitir más, también si se pega un texto largo.

</details>

## Paso 3 · Guardarlas en SQLite

**Qué se consigue.** Las tareas se guardan en una base de datos SQLite, en el archivo `tareas.db`, y al abrir la aplicación se cargan las que había.

**Lo que hay que saber.**

- **SQLite** es una base de datos en un solo archivo, sin servidor; Python la trae (`import sqlite3`). Todo el SQL (*Structured Query Language*, el lenguaje de las bases de datos) va en un archivo aparte, `bd.py`, que no usa Qt; la ventana le pide lo que necesita y no sabe cómo se guarda. Es la **separación de responsabilidades**: si mañana se guardara de otra forma, solo cambiaría `bd.py`. [UD2, apartado 7](../../UD2-pyside6-y-qt-designer/apuntes.md#7-datos-con-sqlite).
- **Cada consulta, los mismos pasos:** abrir la conexión (`connect`), ejecutar (`execute`), leer las filas (`fetchall`), confirmar (`commit`; sin él, los cambios se pierden) y cerrar (`close`). Van una sola vez, en la función `ejecutar_sql`, y las demás la usan.
- **`try`/`finally`:** lo que va en `finally` se ejecuta siempre, haya ido bien la consulta o haya fallado. Así la conexión se cierra pase lo que pase; si quedara abierta, el archivo seguiría bloqueado.
- **`Path(__file__).with_name("tareas.db")`:** `__file__` es la ruta del propio `bd.py`, y `with_name` cambia el nombre del archivo por `tareas.db`. La base de datos queda siempre junto al código. Con una ruta relativa, `"tareas.db"`, se crearía en la carpeta desde la que se lanza el programa: lanzándolo desde otra, aparecería una base de datos nueva y vacía, y parecería que las tareas se han perdido.
- **Los valores van en `?`**, nunca pegados en el texto del SQL: así una comilla en el texto no rompe la consulta (en «Comprueba que…» se ve qué pasa si se pegan). Los valores van en una **tupla**: `(texto,)`, con la coma, es una tupla de un elemento.
- **Las filas son tuplas.** `fetchall()` devuelve una lista con una tupla por fila: `SELECT texto FROM tareas` da `[('Estudiar',), ('Repasar',)]`, y `fila[0]` es el primer (y único) valor de cada una.
- **Recargar desde la base de datos.** Después de guardar, la lista se vacía y se vuelve a llenar con lo que hay en la base de datos (`cargar_tareas`). Así la lista enseña siempre lo que de verdad está guardado.
- Todo esto, con más detalle: [UD2, apartado 11](../../UD2-pyside6-y-qt-designer/apuntes.md#11-sqlite-desde-python-ruta-conexión-y-tuplas).

**Qué hay que hacer.**

1. Mueve el archivo vacío `bd.py` de `pasos` a la carpeta del proyecto. En la terminal (con la aplicación cerrada):

   ```powershell
   Move-Item pasos\bd.py .
   ```

   El `.` es la carpeta actual, la del proyecto. En el Explorador de VS Code, `bd.py` pasa de `pasos` a la raíz.
2. Copia en él el contenido de `pasos\paso3\bd.py`.
3. Copia `pasos\paso3\ventana.py` en `ventana.py` y `pasos\paso3\main.py` en `main.py`.

<details>
<summary><code>pasos\paso3\bd.py</code></summary>

```python
# La base de datos de listareas: aquí está todo el SQL. No usa Qt
import sqlite3
from pathlib import Path

# El archivo de la base de datos, junto a este bd.py, se ejecute desde donde se ejecute
RUTA = Path(__file__).with_name("tareas.db")


def ejecutar_sql(sql, valores=()):
    """Ejecuta una consulta y devuelve sus filas (una lista vacía si no devuelve ninguna)."""
    # Abre la conexión (si el archivo no existe, lo crea vacío)
    conexion = sqlite3.connect(RUTA)
    try:
        # Ejecuta la consulta, con los valores en el lugar de los ?
        cursor = conexion.execute(sql, valores)
        # Lee todas las filas del resultado: una tupla por fila
        filas = cursor.fetchall()
        # Confirma los cambios: sin commit, no se guardan
        conexion.commit()
        return filas
    finally:
        # Se ejecuta siempre, haya ido bien o haya fallado: la conexión se cierra
        conexion.close()


def crear_bd():
    # Crea la tabla, si no existe: un id que pone SQLite y el texto de la tarea
    ejecutar_sql("""
        CREATE TABLE IF NOT EXISTS tareas (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            texto TEXT NOT NULL
        )
    """)


def insertar_tarea(texto):
    # El texto va en el ?, nunca pegado dentro del SQL
    ejecutar_sql("INSERT INTO tareas (texto) VALUES (?)", (texto,))


def obtener_tareas():
    # Una tupla por tarea, en el orden en que se añadieron: [('Repasar SQL',), ...]
    return ejecutar_sql("SELECT texto FROM tareas ORDER BY id")
```

</details>

<details>
<summary><code>pasos\paso3\ventana.py</code>: lo que cambia</summary>

```python
# …
import bd


class VentanaListareas(QMainWindow):
    """La ventana principal: escribir una tarea, añadirla y guardarla."""

    def __init__(self):
        # …
        self.campo = QLineEdit()
        self.campo.setMaxLength(100)
        self.boton_anadir = QPushButton("Añadir")
        # …
        # Las tareas guardadas, al abrir
        self.cargar_tareas()

    def cargar_tareas(self):
        # Vacía la lista y la vuelve a llenar con lo que hay en la base de datos
        self.lista.clear()
        for fila in bd.obtener_tareas():
            # Cada fila es una tupla con una sola columna, el texto: ('Repasar SQL',)
            self.lista.addItem(fila[0])

    def anadir_tarea(self):
        # …
        if texto:
            bd.insertar_tarea(texto)
            # La lista se vuelve a cargar: muestra siempre lo que hay guardado
            self.cargar_tareas()
            self.campo.clear()
```

</details>

<details>
<summary><code>pasos\paso3\main.py</code>: lo que cambia</summary>

```python
# …
import bd
from ventana import VentanaListareas


def main():
    # La tabla tiene que existir antes de crear la ventana, que la lee al abrirse
    bd.crear_bd()
    # La aplicación de Qt: solo una, y antes que cualquier ventana
    app = QApplication(sys.argv)
    # …
```

</details>

**Qué cambia y por qué**

| Archivo | Antes (paso 2) | Ahora (paso 3) | Por qué |
|---|---|---|---|
| `bd.py` | No existía | `RUTA`, `ejecutar_sql`, `crear_bd`, `insertar_tarea` y `obtener_tareas` | Todo el SQL en un solo archivo |
| `main.py` | Creaba la aplicación y la ventana | Antes, `bd.crear_bd()` | La tabla tiene que existir antes de crear la ventana, que la lee al abrirse. `CREATE TABLE IF NOT EXISTS` solo la crea la primera vez |
| `ventana.py` | — | `import bd` | La ventana usa las funciones de `bd.py` |
| `ventana.py` | — | `self.campo.setMaxLength(100)` | El «Hazlo tú» del paso 2 |
| `ventana.py` | — | El método `cargar_tareas`, llamado al final del `__init__` | Al abrir, la lista se llena con lo guardado |
| `ventana.py` | `self.lista.addItem(texto)` | `bd.insertar_tarea(texto)` y `self.cargar_tareas()` | Primero se guarda; después, la lista se recarga desde la base de datos |

**Comprueba que…**

- La primera vez, la lista está vacía y aparece `tareas.db` en la carpeta del proyecto.
- Al añadir tareas, salen en la lista como en el paso 2. Al cerrar y volver a abrir, **siguen ahí**, en el mismo orden.
- Una tarea con un apóstrofo, como «Leer l'enunciado», se guarda bien.
- Desde otra carpeta, `cd C:\dam` y `python C:\dam\di\listareas\main.py`, salen las mismas tareas y no aparece ningún `tareas.db` en `C:\dam`. Vuelve después a la del proyecto: `cd C:\dam\di\listareas`.
- **Sin `?`, el texto rompe la consulta.** Con la aplicación cerrada, cambia en `bd.py` la línea de `insertar_tarea` por esta, que pega el texto dentro del SQL:

  ```python
      ejecutar_sql("INSERT INTO tareas (texto) VALUES ('" + texto + "')")
  ```

  Al añadir `Revisar l'agenda`, la tarea no se guarda, el texto se queda en el campo y en la terminal sale `sqlite3.OperationalError: near "agenda": syntax error`. La consulta ha quedado `INSERT INTO tareas (texto) VALUES ('Revisar l'agenda')`: el apóstrofo **cierra el texto** antes de tiempo, y `agenda')` no es SQL. El texto de quien usa la aplicación ha pasado a formar parte de la orden, así que un texto preparado a propósito podría cambiar lo que hace la consulta (por ejemplo, borrar tareas): es la **inyección SQL** ([UD2, apartado 16](../../UD2-pyside6-y-qt-designer/apuntes.md#16-la-inyección-sql)). Con `?`, la orden y el dato viajan por separado: para SQLite, el texto es solo un valor, contenga lo que contenga.

  Vuelve a copiar `pasos\paso3\bd.py` en `bd.py`: `Revisar l'agenda` se guarda tal cual.

**Hazlo tú.** Haz que el título de la ventana diga cuántas tareas hay, por ejemplo «listareas (3)», y que cambie al añadir una.

*Pista:* `self.lista.count()` devuelve el número de filas de la lista. ¿En qué método se pone, para que el número esté siempre al día? Para meter un número dentro de un texto, una **f-string**: `f"Hay {n} tareas"` sustituye `{n}` por el valor de `n`.

<details>
<summary>Solución</summary>

Al final de `cargar_tareas`, que se ejecuta al abrir y después de cada cambio:

```python
        # El número de tareas, en el título
        self.setWindowTitle(f"listareas ({self.lista.count()})")
```

Si se pusiera en `anadir_tarea`, el título no tendría el número al abrir la aplicación.

</details>

## Paso 4 · Eliminar con confirmación

**Qué se consigue.** Un botón «Eliminar», debajo de la lista, que borra la tarea seleccionada después de preguntarlo. Solo está activado si hay una tarea seleccionada.

**Lo que hay que saber.**

- **Se borra por `id`, no por texto.** Puede haber dos tareas que se llamen igual: `DELETE … WHERE texto = ?` las borraría las dos. El `id` lo pone SQLite al guardar cada tarea y no se repite.
- **Cada fila de la lista guarda varios datos, cada uno con un rol.** Una fila es un `QListWidgetItem`. En el rol `DisplayRole` va el texto que se ve; en `UserRole`, lo que necesite la aplicación, sin que se vea: aquí, el `id`. Se escribe con `setData(Qt.ItemDataRole.UserRole, id_tarea)` al cargar y se lee con `data(Qt.ItemDataRole.UserRole)` al eliminar. Por eso hay que recargar la lista después de añadir: la fila nueva tiene que llegar con su `id`. [UD2, apartado 12](../../UD2-pyside6-y-qt-designer/apuntes.md#12-las-filas-de-una-lista-roles-y-casillas).
- **`for id_tarea, texto in …`:** cada fila llega como una tupla `(id, texto)`, y al poner dos variables, el `for` la reparte: el primer valor en `id_tarea` y el segundo en `texto`.
- **La selección:** `selectedItems()` devuelve las filas seleccionadas (una lista vacía si no hay ninguna), y la señal `itemSelectionChanged` avisa cada vez que cambia. Conectándola con `actualizar_botones`, el botón se activa o se desactiva solo, con `setEnabled`. Un botón que no se puede usar está desactivado: mejor que dejar pulsarlo y dar un error (prevención de errores).
- **Confirmar antes de borrar:** `QMessageBox.question` muestra un mensaje con botones y espera la respuesta. El último argumento es el botón por defecto, **«No»**: si se pulsa Intro sin leer, no se borra nada (control y libertad, prevención de errores). Para que sus botones digan «Sí» y «No», y no «Yes» y «No», `main.py` carga la traducción al español de Qt, `qtbase_es`, que viene con PySide6. [UD2, apartado 13](../../UD2-pyside6-y-qt-designer/apuntes.md#13-diálogos-estándar-confirmar-y-pedir-un-texto).

**Qué hay que hacer.** Copia `bd.py`, `ventana.py` y `main.py` de `pasos\paso4\`.

<details>
<summary><code>pasos\paso4\bd.py</code>: lo que cambia</summary>

```python
# …
def obtener_tareas():
    # Una tupla (id, texto) por tarea, en el orden en que se añadieron: [(1, 'Repasar SQL'), ...]
    return ejecutar_sql("SELECT id, texto FROM tareas ORDER BY id")


def eliminar_tarea(id_tarea):
    # Borra solo la tarea con ese id
    ejecutar_sql("DELETE FROM tareas WHERE id = ?", (id_tarea,))
```

</details>

<details>
<summary><code>pasos\paso4\ventana.py</code>: lo que cambia</summary>

```python
# La ventana principal de listareas
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QHBoxLayout, QLineEdit, QListWidget, QListWidgetItem, QMainWindow, QMessageBox,
    QPushButton, QVBoxLayout, QWidget,
)
# …
class VentanaListareas(QMainWindow):
    """La ventana principal: añadir, guardar y eliminar tareas."""

    def __init__(self):
        # …
        self.lista = QListWidget()
        self.boton_eliminar = QPushButton("Eliminar")
        # …
        fila.addWidget(self.boton_anadir)
        # Debajo de la lista, los botones de la tarea seleccionada, a la derecha
        botones = QHBoxLayout()
        botones.addStretch()
        botones.addWidget(self.boton_eliminar)
        capa = QVBoxLayout()
        capa.addLayout(fila)
        capa.addWidget(self.lista)
        capa.addLayout(botones)
        # Una QMainWindow no admite un layout: se pone en un widget, que pasa a ser el central
        central = QWidget()
        # …
        self.campo.returnPressed.connect(self.anadir_tarea)
        self.boton_eliminar.clicked.connect(self.eliminar_tarea)
        # Cada vez que cambia la selección, se activan o desactivan los botones
        self.lista.itemSelectionChanged.connect(self.actualizar_botones)
    # …
    def cargar_tareas(self):
        # …
        self.lista.clear()
        # Cada tarea llega como una tupla (id, texto), que se reparte en dos variables
        for id_tarea, texto in bd.obtener_tareas():
            # Una fila con el texto que se ve (DisplayRole)...
            elemento = QListWidgetItem(texto)
            # ...y el id guardado en un rol que no se ve (UserRole)
            elemento.setData(Qt.ItemDataRole.UserRole, id_tarea)
            self.lista.addItem(elemento)
        # El número de tareas, en el título
        self.setWindowTitle(f"listareas ({self.lista.count()})")
        # Después de cargar no hay ninguna tarea seleccionada
        self.actualizar_botones()

    def actualizar_botones(self):
        # selectedItems() devuelve las filas seleccionadas: una lista vacía si no hay ninguna
        hay_seleccion = len(self.lista.selectedItems()) > 0
        self.boton_eliminar.setEnabled(hay_seleccion)

    def anadir_tarea(self):
            # …
            bd.insertar_tarea(texto)
            # La lista se vuelve a cargar: la fila nueva llega con el id que le ha dado SQLite
            self.cargar_tareas()
            self.campo.clear()

    def eliminar_tarea(self):
        # La fila seleccionada (siempre hay una: si no, el botón estaría desactivado)
        elemento = self.lista.selectedItems()[0]
        # Antes de borrar, se pregunta. El botón por defecto es «No»
        respuesta = QMessageBox.question(
            self,
            "Eliminar tarea",
            "¿Eliminar la tarea seleccionada?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if respuesta == QMessageBox.StandardButton.Yes:
            bd.eliminar_tarea(elemento.data(Qt.ItemDataRole.UserRole))
            self.cargar_tareas()
```

</details>

<details>
<summary><code>pasos\paso4\main.py</code>: lo que cambia</summary>

```python
# …
from PySide6.QtCore import QLibraryInfo, QTranslator
from PySide6.QtWidgets import QApplication
# …
def main():
    # …
    app = QApplication(sys.argv)
    # Los textos de Qt en español: «Sí», «No», «Cancelar»… en los diálogos
    traductor = QTranslator()
    traductor.load("qtbase_es", QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath))
    app.installTranslator(traductor)
    ventana = VentanaListareas()
    # …
```

</details>

**Qué cambia y por qué**

| Archivo | Antes (paso 3) | Ahora (paso 4) | Por qué |
|---|---|---|---|
| `bd.py` | `SELECT texto FROM tareas` | `SELECT id, texto FROM tareas` | La ventana necesita el `id` de cada tarea |
| `bd.py` | — | `eliminar_tarea(id_tarea)`, con `DELETE … WHERE id = ?` | Borrar solo la tarea elegida |
| `main.py` | — | `QTranslator` con `qtbase_es`, instalado en la aplicación | Los botones de los diálogos, en español |
| `ventana.py` | `from PySide6.QtWidgets import …` | Además, `Qt` (de `QtCore`), `QListWidgetItem` y `QMessageBox` | Los roles, las filas hechas a mano y el mensaje |
| `ventana.py` | — | `self.boton_eliminar`, en una fila `botones` debajo de la lista, empujado a la derecha con `addStretch()` | Los botones de la tarea seleccionada, debajo de ella, donde se esperan |
| `ventana.py` | `self.lista.addItem(fila[0])` | Un `QListWidgetItem` con el texto y el `id` en `UserRole` | Cada fila sabe qué tarea es |
| `ventana.py` | — | El título con el número de tareas, al final de `cargar_tareas` | El «Hazlo tú» del paso 3 |
| `ventana.py` | — | `itemSelectionChanged` → `actualizar_botones`, también al final de `cargar_tareas` | El botón, activado solo si hay selección; después de recargar no hay ninguna |
| `ventana.py` | — | El método `eliminar_tarea`: lee el `id`, pregunta y, si la respuesta es «Sí», borra y recarga | Borrar, sin equivocarse de tarea y sin borrar por error |

**Comprueba que…**

- Al abrir, «Eliminar» está desactivado. Al hacer clic en una tarea, se activa.
- Al pulsarlo, sale el mensaje «¿Eliminar la tarea seleccionada?» con «Sí» y «No», y «No» elegido. Con «No» (o `Esc`), no se borra nada. Con «Sí», la tarea desaparece, el botón se desactiva y el título baja en uno.
- Con dos tareas que se llaman igual, se elimina **solo la seleccionada**. Al cerrar y volver a abrir, sigue sin estar.

**Hazlo tú.** Haz que el mensaje diga qué tarea se va a eliminar, por ejemplo: «¿Eliminar la tarea «Repasar SQL»?». Así se ve antes de confirmar si es la que se quería.

*Pista:* `elemento.text()` es el texto de la fila; una f-string lo mete en el mensaje.

<details>
<summary>Solución</summary>

En `eliminar_tarea`, el tercer argumento de `QMessageBox.question`:

```python
            f"¿Eliminar la tarea «{elemento.text()}»?",
```

</details>

## Paso 5 · Editar y marcar como hecha

**Qué se consigue.** Cada tarea tiene una casilla para marcarla como hecha, y un botón «Editar…» le cambia el texto. Las dos cosas se guardan.

**Lo que hay que saber.**

- **`UPDATE … SET … WHERE id = ?`** cambia una columna de la tarea con ese `id`. Los `?` se rellenan **en orden** con los valores de la tupla: en `SET texto = ? WHERE id = ?`, la tupla es `(texto, id_tarea)`; al revés, no cambiaría nada, sin dar error. [UD2, apartado 7](../../UD2-pyside6-y-qt-designer/apuntes.md#7-datos-con-sqlite).
- **Una columna nueva, `hecha`**, con 0 (pendiente) o 1 (hecha); `DEFAULT 0` hace que las tareas nuevas empiecen pendientes. Python guarda `True` como 1 y `False` como 0. **`CREATE TABLE IF NOT EXISTS` no cambia una tabla que ya existe**: la `tareas.db` de los pasos anteriores no tendría la columna, y las consultas fallarían. Por eso, en este paso, se borra `tareas.db` y la aplicación la vuelve a crear con la tabla nueva.
- **Filas marcables.** Con la marca `Qt.ItemFlag.ItemIsUserCheckable`, quien usa la aplicación puede cambiar la casilla de la fila; `setCheckState` le da su estado (`Checked` o `Unchecked`) y hace que se vea. Al cambiar la casilla, la lista emite `itemChanged` con la fila que ha cambiado. La fila se prepara entera **antes** de `addItem`: mientras no está en la lista, cambiarla no emite `itemChanged`, y al cargar no se guarda nada por error. [UD2, apartado 12](../../UD2-pyside6-y-qt-designer/apuntes.md#12-las-filas-de-una-lista-roles-y-casillas).
- **Al marcar, no se recarga la lista:** la casilla ya se ve marcada (la dibuja Qt), y vaciar la lista mientras emite su señal borraría la fila que está cambiando.
- **Pedir un texto:** `QInputDialog.getText` abre un diálogo con un campo, ya relleno con el texto actual, y «Aceptar» y «Cancelar». Devuelve dos valores: el texto y si se aceptó. [UD2, apartado 13](../../UD2-pyside6-y-qt-designer/apuntes.md#13-diálogos-estándar-confirmar-y-pedir-un-texto).
- **Los puntos suspensivos** de «Editar…» avisan de que el botón abre un diálogo antes de hacer nada.

**Qué hay que hacer.**

1. Cierra la aplicación y borra la base de datos de los pasos anteriores:

   ```powershell
   Remove-Item tareas.db
   ```

2. Copia `bd.py` y `ventana.py` de `pasos\paso5\`. `main.py` no cambia.

<details>
<summary><code>pasos\paso5\bd.py</code>: lo que cambia</summary>

```python
# …
def crear_bd():
    # Crea la tabla, si no existe: un id que pone SQLite, el texto y si está hecha (0 o 1)
    ejecutar_sql("""
        CREATE TABLE IF NOT EXISTS tareas (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            texto TEXT NOT NULL,
            hecha INTEGER NOT NULL DEFAULT 0
        )
    """)
# …
def obtener_tareas():
    # Una tupla (id, texto, hecha) por tarea, en el orden en que se añadieron: [(1, 'Repasar SQL', 0), ...]
    return ejecutar_sql("SELECT id, texto, hecha FROM tareas ORDER BY id")
# …
def editar_tarea(id_tarea, texto):
    # Cambia el texto de la tarea con ese id. Los ? se rellenan en orden: texto, id
    ejecutar_sql("UPDATE tareas SET texto = ? WHERE id = ?", (texto, id_tarea))


def marcar_tarea(id_tarea, hecha):
    # Guarda si la tarea está hecha: True se guarda como 1 y False, como 0
    ejecutar_sql("UPDATE tareas SET hecha = ? WHERE id = ?", (hecha, id_tarea))
```

</details>

<details>
<summary><code>pasos\paso5\ventana.py</code>: lo que cambia</summary>

```python
# …
from PySide6.QtWidgets import (
    QHBoxLayout, QInputDialog, QLineEdit, QListWidget, QListWidgetItem, QMainWindow,
    QMessageBox, QPushButton, QVBoxLayout, QWidget,
)
# …
class VentanaListareas(QMainWindow):
    """La ventana principal: añadir, editar, marcar y eliminar tareas."""

    def __init__(self):
        # …
        self.lista = QListWidget()
        self.boton_editar = QPushButton("Editar…")
        self.boton_eliminar = QPushButton("Eliminar")
        # …
        botones.addStretch()
        botones.addWidget(self.boton_editar)
        botones.addWidget(self.boton_eliminar)
        # …
        self.campo.returnPressed.connect(self.anadir_tarea)
        self.boton_editar.clicked.connect(self.editar_tarea)
        self.boton_eliminar.clicked.connect(self.eliminar_tarea)
        # Cada vez que cambia la selección, se activan o desactivan los botones
        self.lista.itemSelectionChanged.connect(self.actualizar_botones)
        # Cada vez que cambia una fila (por ejemplo, al marcar su casilla)
        self.lista.itemChanged.connect(self.marcar_tarea)
    # …
    def cargar_tareas(self):
        # …
        self.lista.clear()
        # Cada tarea llega como una tupla (id, texto, hecha), que se reparte en tres variables
        for id_tarea, texto, hecha in bd.obtener_tareas():
            # Una fila con el texto que se ve (DisplayRole)...
            elemento = QListWidgetItem(texto)
            # ...y el id guardado en un rol que no se ve (UserRole)
            elemento.setData(Qt.ItemDataRole.UserRole, id_tarea)
            # La fila se puede marcar, y su casilla empieza como está en la base de datos
            elemento.setFlags(elemento.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            if hecha:
                elemento.setCheckState(Qt.CheckState.Checked)
            else:
                elemento.setCheckState(Qt.CheckState.Unchecked)
            # Se añade a la lista ya preparada: así, prepararla no emite itemChanged
            self.lista.addItem(elemento)
    # …
    def actualizar_botones(self):
        # …
        hay_seleccion = len(self.lista.selectedItems()) > 0
        self.boton_editar.setEnabled(hay_seleccion)
        self.boton_eliminar.setEnabled(hay_seleccion)
    # …
    def editar_tarea(self):
        # La fila seleccionada (siempre hay una: si no, el botón estaría desactivado)
        elemento = self.lista.selectedItems()[0]
        # Un diálogo que pide un texto, con el actual ya escrito. Devuelve el texto y si se aceptó
        texto, aceptado = QInputDialog.getText(
            self, "Editar tarea", "Tarea:", QLineEdit.EchoMode.Normal, elemento.text()
        )
        texto = texto.strip()
        # Solo si se pulsa «Aceptar» y queda algo escrito
        if aceptado and texto:
            bd.editar_tarea(elemento.data(Qt.ItemDataRole.UserRole), texto)
            self.cargar_tareas()

    def marcar_tarea(self, elemento):
        # itemChanged pasa la fila que ha cambiado: se guarda si su casilla está marcada
        hecha = elemento.checkState() == Qt.CheckState.Checked
        bd.marcar_tarea(elemento.data(Qt.ItemDataRole.UserRole), hecha)

    def eliminar_tarea(self):
        # La fila seleccionada (siempre hay una: si no, el botón estaría desactivado)
        elemento = self.lista.selectedItems()[0]
        # Antes de borrar, se pregunta, con el texto de la tarea. El botón por defecto es «No»
        respuesta = QMessageBox.question(
            self,
            "Eliminar tarea",
            f"¿Eliminar la tarea «{elemento.text()}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            # …
```

</details>

**Qué cambia y por qué**

| Archivo | Antes (paso 4) | Ahora (paso 5) | Por qué |
|---|---|---|---|
| `bd.py` | La tabla con `id` y `texto` | Y `hecha INTEGER NOT NULL DEFAULT 0` | Guardar si cada tarea está hecha |
| `bd.py` | `SELECT id, texto` | `SELECT id, texto, hecha` | La ventana necesita saber cómo está cada casilla |
| `bd.py` | — | `editar_tarea(id_tarea, texto)` y `marcar_tarea(id_tarea, hecha)`, con `UPDATE` | Cambiar el texto y la casilla de una tarea |
| `ventana.py` | — | `QInputDialog` en la importación | El diálogo de editar |
| `ventana.py` | — | `self.boton_editar`, a la izquierda de «Eliminar», y su conexión con `editar_tarea` | Editar la tarea seleccionada |
| `ventana.py` | `actualizar_botones` activaba «Eliminar» | Activa también «Editar…» | Los dos necesitan una tarea seleccionada |
| `ventana.py` | `for id_tarea, texto in …` | `for id_tarea, texto, hecha in …`, con la marca `ItemIsUserCheckable` y `setCheckState` antes de `addItem` | Cada fila, con su casilla como está guardada |
| `ventana.py` | — | `itemChanged` → `marcar_tarea` | Guardar la casilla en cuanto cambia |
| `ventana.py` | «¿Eliminar la tarea seleccionada?» | Con el texto de la tarea, en una f-string | El «Hazlo tú» del paso 4 |
| `ventana.py` | — | Los métodos `editar_tarea` y `marcar_tarea` | Lo que hacen el botón y la casilla |

**Comprueba que…**

- Después de borrar `tareas.db`, la aplicación arranca con la lista vacía y vuelve a crear el archivo.
- Cada tarea nueva tiene su casilla, sin marcar. Al marcarla con un clic (o con `Espacio`, con la tarea seleccionada), se ve marcada; al cerrar y volver a abrir, sigue marcada. Al desmarcarla, igual.
- Con una tarea seleccionada, «Editar…» abre el diálogo «Editar tarea» con su texto. Con «Aceptar», la tarea cambia, también al volver a abrir; con «Cancelar», o dejando el texto vacío, no cambia nada.
- «Editar…» y «Eliminar» están desactivados si no hay ninguna tarea seleccionada.

**Hazlo tú.** Haz que un **doble clic** en una tarea también la edite, como en el Explorador de Windows (flexibilidad y eficiencia de uso).

*Pista:* la lista emite la señal `itemDoubleClicked` al hacer doble clic en una fila. ¿Hace falta un método nuevo?

<details>
<summary>Solución</summary>

No hace falta ningún método nuevo: se conecta la señal al mismo `editar_tarea`, junto a las otras conexiones.

```python
        self.boton_editar.clicked.connect(self.editar_tarea)
        self.lista.itemDoubleClicked.connect(self.editar_tarea)
```

`itemDoubleClicked` pasa la fila en la que se ha hecho doble clic, pero `editar_tarea` no tiene parámetros: PySide6 llama al método sin ese valor. El doble clic ya ha seleccionado la fila, así que `selectedItems()[0]` es la buena.

</details>

## Paso 6 · El teclado y los mensajes

**Qué se consigue.** `listareas` se puede usar entera con el teclado (criterios AC3, AC4 y AC5 de D3), cada control tiene un nombre para el lector de pantalla y la barra de estado dice qué ha pasado después de cada acción (AC7). Hay dos menús, *Archivo* y *Editar*, con sus atajos.

**Lo que hay que saber.**

- **Atajos con `&`:** en el texto de una etiqueta o de un menú, la `&` delante de una letra la subraya y hace que `Alt` más esa letra lleve a ese control. En una etiqueta, el atajo lleva el foco a su ***buddy***, el control que se le asocia con `setBuddy`: `Alt + N` lleva al campo y `Alt + T`, a la lista. Cada atajo de la ventana necesita una letra distinta. [UD2, apartado 14](../../UD2-pyside6-y-qt-designer/apuntes.md#14-el-teclado-en-el-código-atajos-buddy-y-nombres-accesibles).
- **Acciones:** una `QAction` es una orden con su texto, su atajo (`setShortcut`) y su estado; se pone en un menú con `addAction`, y su señal `triggered` se conecta al mismo método que el botón. Si la acción está desactivada, su atajo tampoco funciona. Atajos habituales: `Supr` (en el código, `"Del"`) elimina, `Ctrl + Q` sale. Mientras se escribe en el campo, `Supr` borra letras: el campo se queda con la tecla, y el atajo solo funciona con el foco fuera de él. [UD2, apartado 5](../../UD2-pyside6-y-qt-designer/apuntes.md#5-acciones-menús-y-barras-de-herramientas).
- **Nombres y ayudas:** `setAccessibleName` es lo que lee el lector de pantalla, y tiene que contener el texto que se ve («Editar tarea» para el botón «Editar…»); `setToolTip`, la ayuda que sale al dejar el ratón encima, donde también se dice el atajo; `setPlaceholderText`, un texto de ejemplo dentro del campo vacío, que desaparece al escribir (no sustituye a la etiqueta).
- **La barra de estado:** `self.statusBar().showMessage("Tarea añadida", 3000)` muestra un mensaje durante 3000 milisegundos (visibilidad del estado del sistema).
- **El teclado de la lista:** con el foco en ella, las flechas cambian de tarea y `Espacio` marca o desmarca la casilla. `Tab` y `Mayús + Tab` pasan de un control a otro, en el orden en que se crearon.

**Qué hay que hacer.** Copia `pasos\paso6\ventana.py`. `main.py` y `bd.py` no cambian.

<details>
<summary><code>pasos\paso6\ventana.py</code>: lo que cambia</summary>

```python
# …
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction
from PySide6.QtWidgets import (
    QHBoxLayout, QInputDialog, QLabel, QLineEdit, QListWidget, QListWidgetItem, QMainWindow,
    QMessageBox, QPushButton, QVBoxLayout, QWidget,
# …
class VentanaListareas(QMainWindow):
    """La ventana principal: añadir, editar, marcar y eliminar tareas, también con el teclado."""

    def __init__(self):
        # …
        # Las etiquetas: la & marca el atajo (Alt+N, Alt+T) y setBuddy, a qué control lleva
        etiqueta_campo = QLabel("&Nueva tarea:")
        etiqueta_campo.setBuddy(self.campo)
        etiqueta_lista = QLabel("&Tareas:")
        etiqueta_lista.setBuddy(self.lista)

        # Las ayudas: un texto de ejemplo, los nombres para el lector de pantalla y los tooltips
        self.campo.setPlaceholderText("Escribe una tarea y pulsa Intro")
        self.campo.setAccessibleName("Nueva tarea")
        self.lista.setAccessibleName("Lista de tareas")
        self.boton_anadir.setAccessibleName("Añadir tarea")
        self.boton_editar.setAccessibleName("Editar tarea")
        self.boton_eliminar.setAccessibleName("Eliminar tarea")
        self.boton_anadir.setToolTip("Añade la tarea escrita (Intro)")
        self.boton_editar.setToolTip("Cambia el texto de la tarea seleccionada")
        self.boton_eliminar.setToolTip("Elimina la tarea seleccionada (Supr)")
        self.lista.setToolTip("Espacio marca o desmarca la tarea seleccionada")

        # La distribución: la etiqueta, el campo y el botón en una fila; debajo, la lista
        fila = QHBoxLayout()
        fila.addWidget(etiqueta_campo)
        fila.addWidget(self.campo)
        # …
        capa.addLayout(fila)
        capa.addWidget(etiqueta_lista)
        capa.addWidget(self.lista)
        # …
        # Las acciones: cada orden, con su texto y su atajo, en el menú
        self.accion_salir = QAction("&Salir", self)
        self.accion_salir.setShortcut("Ctrl+Q")
        self.accion_editar = QAction("&Editar tarea…", self)
        self.accion_eliminar = QAction("E&liminar tarea", self)
        self.accion_eliminar.setShortcut("Del")
        menu_archivo = self.menuBar().addMenu("&Archivo")
        menu_archivo.addAction(self.accion_salir)
        menu_editar = self.menuBar().addMenu("&Editar")
        menu_editar.addAction(self.accion_editar)
        menu_editar.addAction(self.accion_eliminar)

        # Las señales: cada orden llama a un solo método, la pida quien la pida
        self.boton_anadir.clicked.connect(self.anadir_tarea)
        self.campo.returnPressed.connect(self.anadir_tarea)
        self.boton_editar.clicked.connect(self.editar_tarea)
        self.accion_editar.triggered.connect(self.editar_tarea)
        self.lista.itemDoubleClicked.connect(self.editar_tarea)
        self.boton_eliminar.clicked.connect(self.eliminar_tarea)
        self.accion_eliminar.triggered.connect(self.eliminar_tarea)
        self.accion_salir.triggered.connect(self.close)
        # Cada vez que cambia la selección, se activan o desactivan los botones y las acciones
        self.lista.itemSelectionChanged.connect(self.actualizar_botones)
    # …
    def actualizar_botones(self):
        # …
        self.boton_eliminar.setEnabled(hay_seleccion)
        self.accion_editar.setEnabled(hay_seleccion)
        self.accion_eliminar.setEnabled(hay_seleccion)

    def anadir_tarea(self):
            # …
            self.campo.clear()
            # Un mensaje en la barra de estado, durante 3 segundos (3000 milisegundos)
            self.statusBar().showMessage("Tarea añadida", 3000)

    def editar_tarea(self):
            # …
            self.cargar_tareas()
            self.statusBar().showMessage("Tarea modificada", 3000)

    def marcar_tarea(self, elemento):
        # …
        bd.marcar_tarea(elemento.data(Qt.ItemDataRole.UserRole), hecha)
        if hecha:
            self.statusBar().showMessage("Tarea marcada como hecha", 3000)
        else:
            self.statusBar().showMessage("Tarea marcada como pendiente", 3000)

    def eliminar_tarea(self):
            # …
            self.cargar_tareas()
            self.statusBar().showMessage("Tarea eliminada", 3000)
```

</details>

**Qué cambia y por qué** (en `ventana.py`)

| Antes (paso 5) | Ahora (paso 6) | Por qué |
|---|---|---|
| — | `QAction` (de `QtGui`) y `QLabel` en la importación | Las acciones de los menús y las etiquetas |
| — | `self.lista.itemDoubleClicked.connect(self.editar_tarea)` | El «Hazlo tú» del paso 5 |
| — | Las etiquetas «&Nueva tarea:» y «&Tareas:», con `setBuddy` | Llegar al campo y a la lista con `Alt + N` y `Alt + T`, y que el campo y la lista tengan un nombre visible |
| — | `setPlaceholderText`, `setAccessibleName` y `setToolTip` | Qué escribir, cómo se llama cada control para el lector de pantalla y qué hace cada botón, con su atajo |
| La fila era el campo y el botón | La etiqueta, el campo y el botón; y la etiqueta «Tareas:» encima de la lista | Cada control, con su etiqueta al lado o encima |
| — | `self.accion_salir` (`Ctrl+Q`), `self.accion_editar` y `self.accion_eliminar` (`Del`), en los menús «&Archivo» y «&Editar» | Las órdenes, en los menús de siempre y con los atajos de siempre (coherencia y estándares) |
| Cada botón, conectado a su método | Además, `triggered` de cada acción, al mismo método; `accion_salir` a `self.close` | Una orden, un solo método, la pida el botón, el menú o el atajo |
| `actualizar_botones` activaba los botones | Activa también `accion_editar` y `accion_eliminar` | Sin tarea seleccionada, `Supr` no hace nada |
| — | `showMessage` en `anadir_tarea`, `editar_tarea`, `marcar_tarea` y `eliminar_tarea` | Después de cada acción, un mensaje dice qué ha pasado |

**Comprueba que…** sin tocar el ratón:

- Al abrir, `Tab` pasa por el campo, «Añadir», la lista, «Editar…» y «Eliminar» (los desactivados se saltan), y siempre se ve qué control tiene el foco.
- `Alt + N` lleva al campo; se escribe una tarea, Intro la añade y la barra de estado dice «Tarea añadida».
- `Alt + T` lleva a la lista; las flechas eligen una tarea, `Espacio` la marca («Tarea marcada como hecha») y `Supr` pide confirmación para eliminarla.
- `Alt + E` abre el menú *Editar*, con «Editar tarea…» y «Eliminar tarea», que muestra su atajo; `Alt + A`, el menú *Archivo*; `Ctrl + Q` cierra la aplicación.
- Con el foco en el campo, `Supr` borra la letra de la derecha y no elimina ninguna tarea.
- Al dejar el ratón sobre «Eliminar», sale «Elimina la tarea seleccionada (Supr)»; el campo vacío muestra «Escribe una tarea y pulsa Intro».

**Hazlo tú.** Da a «Editar tarea…» el atajo `F2`, el habitual en Windows para cambiar un nombre, y añade «(F2)» al *tooltip* del botón «Editar…».

*Pista:* como `accion_eliminar`, con `setShortcut`. ¿Por qué no hace falta conectar nada más?

<details>
<summary>Solución</summary>

Debajo de la línea que crea `accion_editar`:

```python
        self.accion_editar = QAction("&Editar tarea…", self)
        self.accion_editar.setShortcut("F2")
```

Y el *tooltip*:

```python
        self.boton_editar.setToolTip("Cambia el texto de la tarea seleccionada (F2)")
```

No hay que conectar nada: el atajo dispara la acción, y su `triggered` ya está conectado a `editar_tarea`. Como la acción se desactiva sin selección, `F2` tampoco hace nada entonces.

</details>

## Paso 7 · Los colores

**Qué se consigue.** `listareas` tiene sus colores, todos con un contraste de al menos 4,5:1 (criterio AC1 de D3), y el botón desactivado se distingue también por el borde, no solo por el color (AC6).

**Lo que hay que saber.**

- **QSS** (*Qt Style Sheets*) es el lenguaje de las hojas de estilo de Qt, muy parecido al CSS de las páginas web. Una hoja son **reglas**: el **selector** dice a qué controles se aplica y, entre llaves, las **propiedades** que cambia (`background-color`, `color`, `border`, `padding`…). La hoja va en su propio archivo, `estilos.py`, y la ventana la aplica con `setStyleSheet`: vale para la ventana y para todo lo que contiene, también los diálogos que abre. [UD2, apartado 15](../../UD2-pyside6-y-qt-designer/apuntes.md#15-hojas-de-estilo-qss).
- **Selectores:** `QPushButton` se aplica a todos los botones; `#boton_eliminar`, solo al control cuyo nombre de objeto (`setObjectName`) es `boton_eliminar`; `QPushButton:disabled`, a los botones **solo mientras están desactivados** (`:disabled`, `:focus`, `:hover` son **estados**); `QListWidget::item:selected`, a la fila seleccionada de una lista.
- **Una regla con `#` pesa más** que una con el nombre de la clase, esté donde esté. Por eso los estados del botón Eliminar se escriben dos veces, `QPushButton:disabled, #boton_eliminar:disabled`: si no, al desactivarse seguiría rojo. Entre reglas que pesan lo mismo, gana la que va después.
- **Contraste calculado** (D3): cada color de texto, con su fondo, al menos 4,5:1; los bordes que hacen falta para usar un control, al menos 3:1.
- **No solo el color:** el botón activado tiene el borde **continuo** (`solid`) y el desactivado, **discontinuo** (`dashed`) y con el texto gris. Se distinguen aunque no se vea la diferencia de color.

**Qué hay que hacer.**

1. Mueve el archivo vacío `estilos.py` de `pasos` a la carpeta del proyecto:

   ```powershell
   Move-Item pasos\estilos.py .
   ```

2. Copia en él el contenido de `pasos\paso7\estilos.py`, y copia `pasos\paso7\ventana.py` en `ventana.py`. `main.py` y `bd.py` no cambian.

<details>
<summary><code>pasos\paso7\estilos.py</code></summary>

```python
# El aspecto de listareas: la hoja de estilo, en el lenguaje QSS de Qt.
# Cada regla dice a qué controles se aplica (el selector) y, entre llaves, qué propiedades cambia.
# Todos los colores de texto tienen un contraste de al menos 4,5:1 con su fondo (nivel AA).
ESTILO = """
QMainWindow {
    background-color: #f5f5f5;
}
QLabel {
    color: #1a1a1a;
}
QLineEdit, QListWidget {
    background-color: #ffffff;
    color: #1a1a1a;
    border: 1px solid #767676;
    padding: 4px;
}
QLineEdit {
    placeholder-text-color: #595959;
}
QLineEdit:focus, QListWidget:focus {
    border: 2px solid #1f5fbf;
}
QListWidget::item:selected {
    background-color: #1f5fbf;
    color: #ffffff;
}
QPushButton {
    background-color: #1f5fbf;
    color: #ffffff;
    border: 2px solid #1f5fbf;
    padding: 6px 12px;
}
#boton_eliminar {
    background-color: #b3261e;
    border-color: #b3261e;
}
QPushButton:focus, #boton_eliminar:focus {
    border-color: #1a1a1a;
}
QPushButton:disabled, #boton_eliminar:disabled {
    background-color: #ebebeb;
    color: #595959;
    border: 2px dashed #595959;
}
"""
```

</details>

<details>
<summary><code>pasos\paso7\ventana.py</code>: lo que cambia</summary>

```python
# …
import bd
import estilos
# …
class VentanaListareas(QMainWindow):
    # …
    def __init__(self):
        # …
        self.boton_anadir.setToolTip("Añade la tarea escrita (Intro)")
        self.boton_editar.setToolTip("Cambia el texto de la tarea seleccionada (F2)")
        self.boton_eliminar.setToolTip("Elimina la tarea seleccionada (Supr)")
        # …
        # El aspecto: la hoja de estilo de estilos.py vale para la ventana y todo lo que contiene.
        # El botón Eliminar lleva un nombre de objeto para que la hoja le dé su propio color
        self.boton_eliminar.setObjectName("boton_eliminar")
        self.setStyleSheet(estilos.ESTILO)
        # …
        self.accion_editar = QAction("&Editar tarea…", self)
        self.accion_editar.setShortcut("F2")
        self.accion_eliminar = QAction("E&liminar tarea", self)
        # …
```

</details>

**Los contrastes.** Calculados con la fórmula de D3, con los colores de `estilos.py`:

| Dónde | Texto o borde | Fondo | Contraste | Mínimo | ¿Cumple? |
|---|---|---|---|---|---|
| Etiquetas | `#1a1a1a` | `#f5f5f5` (ventana) | 15,96:1 | 4,5:1 | Sí |
| Texto del campo y de la lista | `#1a1a1a` | `#ffffff` | 17,40:1 | 4,5:1 | Sí |
| Texto de ejemplo del campo | `#595959` | `#ffffff` | 7,00:1 | 4,5:1 | Sí |
| Tarea seleccionada | `#ffffff` | `#1f5fbf` | 6,09:1 | 4,5:1 | Sí |
| Botones «Añadir» y «Editar…» | `#ffffff` | `#1f5fbf` | 6,09:1 | 4,5:1 | Sí |
| Botón «Eliminar» | `#ffffff` | `#b3261e` | 6,54:1 | 4,5:1 | Sí |
| Botón desactivado | `#595959` | `#ebebeb` | 5,88:1 | 4,5:1 | Sí |
| Borde del campo y de la lista | `#767676` | `#ffffff` / `#f5f5f5` | 4,54:1 / 4,17:1 | 3:1 | Sí |
| Borde del foco (campo y lista) | `#1f5fbf` | `#ffffff` / `#f5f5f5` | 6,09:1 / 5,59:1 | 3:1 | Sí |
| Borde del foco (botones) | `#1a1a1a` | `#f5f5f5` (ventana) | 15,96:1 | 3:1 | Sí |
| Borde discontinuo del botón desactivado | `#595959` | `#f5f5f5` (ventana) | 6,42:1 | 3:1 | Sí |

Para comparar: el texto blanco sobre el rojo puro (`#ff0000`) da 4,00:1 y no llegaría.

**Qué cambia y por qué**

| Archivo | Antes (paso 6) | Ahora (paso 7) | Por qué |
|---|---|---|---|
| `estilos.py` | No existía | `ESTILO`, la hoja de estilo, en un texto de varias líneas (`"""`) | El aspecto, en un solo sitio: para cambiar un color se toca un solo archivo |
| `ventana.py` | — | `import estilos` | La ventana usa la hoja |
| `ventana.py` | — | `self.accion_editar.setShortcut("F2")` y «(F2)» en el *tooltip* | El «Hazlo tú» del paso 6 |
| `ventana.py` | — | `self.boton_eliminar.setObjectName("boton_eliminar")` | Para que la regla `#boton_eliminar` lo encuentre |
| `ventana.py` | — | `self.setStyleSheet(estilos.ESTILO)` | Aplica la hoja a la ventana y a todo lo que contiene |

**Comprueba que…**

- La ventana es gris muy claro; el campo y la lista, blancos con borde gris; «Añadir» y «Editar…», azules con texto blanco; «Eliminar», rojo oscuro.
- Sin tarea seleccionada, «Editar…» y «Eliminar» son grises con el **borde discontinuo**; al seleccionar una, recuperan su color y el borde continuo.
- Al pasar con `Tab`, el campo y la lista tienen un borde azul más grueso, y cada botón, un borde oscuro: siempre se ve dónde está el foco.
- La tarea seleccionada se ve en azul con el texto blanco, y su casilla se sigue viendo.
- Todo lo demás funciona igual que en el paso 6.

**Hazlo tú.** Haz que los botones azules se oscurezcan al pasar el ratón por encima, con `#174a94`, y comprueba con la fórmula o con el comprobador de WebAIM que el texto blanco sigue teniendo al menos 4,5:1.

*Pista:* el estado es `:hover`. ¿Dónde se pone la regla para que no tape el borde del foco, ni el aspecto del botón desactivado?

<details>
<summary>Solución</summary>

Justo debajo de la regla `QPushButton`:

```python
QPushButton:hover {
    background-color: #174a94;
    border-color: #174a94;
}
```

El blanco sobre `#174a94` da **8,59:1**. La regla va **antes** de las de `:focus` y `:disabled`: pesan lo mismo, así que gana la que va después, y el foco y el desactivado se siguen viendo aunque el ratón esté encima. Al botón «Eliminar» no le afecta: su regla `#boton_eliminar` pesa más.

</details>

## Paso 8 · La prueba de usabilidad

**Qué se consigue.** `listareas` terminada se prueba con otra persona, se revisa con las heurísticas y los criterios de D3, y se apuntan los problemas y sus mejoras.

**Lo que hay que saber.**

- Una **prueba con usuarios** se hace con alguien que **no conoce** la aplicación: hace tareas concretas, sin ayuda, mientras **piensa en voz alta**, y quien observa apunta si lo consigue, cuánto tarda y dónde duda. Encuentra problemas que quien la ha hecho no ve, porque ya sabe cómo funciona. [UD1, apartado 7](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#7-evaluar-la-usabilidad-y-la-accesibilidad).
- Una **evaluación heurística** revisa la interfaz con las diez heurísticas de Nielsen ([UD1, apartado 2](../../UD1-diseno-usabilidad-y-accesibilidad/apuntes.md#2-las-heurísticas-de-nielsen)) y, en accesibilidad, con criterios como los de D3.
- Cada problema se describe con **qué pasa**, **en qué tarea**, **qué heurística o criterio incumple**, **cómo de grave es** (impide terminar, molesta, es un detalle) y **qué mejora** lo resolvería.

**Qué hay que hacer.** Primero, copia `pasos\paso8\estilos.py` en `estilos.py`: trae la regla `QPushButton:hover` del «Hazlo tú» del paso 7, y lo demás no cambia. Con eso, la carpeta del proyecto tiene lo mismo que `pasos\paso8\`: es `listareas` terminada. Después:

1. **Prepara la prueba.** Con la aplicación abierta y unas cuantas tareas, cada una con su texto, apunta estas tareas en un papel o en pantalla aparte:

   | Nº | Tarea para la persona que prueba |
   |---|---|
   | T1 | Añade la tarea «Comprar pilas» |
   | T2 | Marca como hecha «Comprar pilas» |
   | T3 | Cambia el texto de una tarea por otro |
   | T4 | Elimina una tarea |
   | T5 | Añade otra tarea y elimínala **sin usar el ratón** |
   | T6 | Cierra la aplicación sin usar el ratón |

2. **Haz la prueba** con un compañero o compañera que no haya visto tu `listareas`. Explícale solo que es una lista de tareas y que diga en voz alta lo que piensa. No le ayudes ni le digas dónde está nada: si se atasca más de un minuto, la tarea cuenta como no conseguida y se pasa a la siguiente. Apunta cada tarea en esta tabla, en `diseno\prueba-usabilidad.md`:

   | Tarea | ¿Lo consigue? | Tiempo | Dónde duda o qué dice |
   |---|---|---|---|
   | T1 | | | |

3. **Revisa tu aplicación** con los criterios AC1 a AC7 de D3 (cada uno, cumple o no, y cómo se ha comprobado) y con las diez heurísticas.
4. **Apunta los hallazgos** de los puntos 2 y 3, ordenados de más a menos grave:

   | Nº | Qué pasa | Dónde | Heurística o criterio | Gravedad | Mejora |
   |---|---|---|---|---|---|
   | H1 | | | | | |

**Qué cambia y por qué**

| Archivo | Antes (paso 7) | Ahora (paso 8) | Por qué |
|---|---|---|---|
| `estilos.py` | — | La regla `QPushButton:hover` | El «Hazlo tú» del paso 7 |
| `diseno\prueba-usabilidad.md` | No existía | Las tareas de la prueba, la revisión con D3 y las heurísticas, y los hallazgos | Comprobar con otra persona lo que se decidió en la parte 1 |

**Comprueba que…** `prueba-usabilidad.md` tiene las seis tareas con su resultado, los siete criterios de D3 revisados y al menos tres hallazgos, cada uno con su heurística o criterio y una mejora concreta.

**Hazlo tú.** Aplica en tu código la mejora del hallazgo más grave (si es pequeña) o de otro que se resuelva con pocas líneas, y repite con otra persona la tarea en la que salió, para comprobar que ya no pasa.

<details>
<summary>Solución</summary>

Un ejemplo: en la T2, quien prueba no sabe que `Espacio` marca la tarea y busca una opción en los menús (heurística 6, reconocer mejor que recordar). Una mejora de pocas líneas es añadir al menú *Editar* una acción «&Marcar como hecha», con el atajo `Ctrl+M`, que cambie la casilla de la tarea seleccionada:

```python
        self.accion_marcar = QAction("&Marcar como hecha", self)
        self.accion_marcar.setShortcut("Ctrl+M")
        menu_editar.addAction(self.accion_marcar)
        self.accion_marcar.triggered.connect(self.cambiar_casilla)
```

```python
    def cambiar_casilla(self):
        elemento = self.lista.selectedItems()[0]
        if elemento.checkState() == Qt.CheckState.Checked:
            elemento.setCheckState(Qt.CheckState.Unchecked)
        else:
            elemento.setCheckState(Qt.CheckState.Checked)
```

Y en `actualizar_botones`, para que solo funcione con una tarea seleccionada:

```python
        self.accion_marcar.setEnabled(hay_seleccion)
```

Como cambiar la casilla emite `itemChanged`, se guarda y sale el mensaje sin más código. Cualquier mejora vale si resuelve un hallazgo apuntado y la repetición de la prueba lo confirma.

</details>

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Al activar el entorno sale «la ejecución de scripts está deshabilitada en este sistema» | Windows no deja ejecutar scripts de PowerShell, y `Activate.ps1` lo es: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, una sola vez, y se vuelve a activar ([paso 1](#paso-1--hola-qt-la-primera-ventana)) |
| `pip install -r requirements.txt` falla al instalar las librerías | La carpeta del proyecto tiene que ser `C:\dam\di\listareas`: con rutas largas o dentro de OneDrive, la instalación falla |
| `ModuleNotFoundError: No module named 'PySide6'` | El entorno no está activado en esa terminal: la línea no empieza por `(.venv)`. Desde la carpeta del proyecto, `.venv\Scripts\Activate.ps1` |
| Se ha perdido el hilo o el código propio ya no funciona | Con la aplicación cerrada, desde la carpeta del proyecto, `Copy-Item pasos\pasoN\* . -Recurse -Force`, con el número del paso anterior al que se va a hacer, y desde ahí se sigue en orden |
| VS Code subraya los `import` de PySide6, aunque la aplicación arranca | VS Code usa otro intérprete: `Ctrl + Mayús + P` → «Python: Select Interpreter» → el que tiene `.venv` en su ruta |
| `can't open file '…\main.py'` | La terminal no está en la carpeta del proyecto: `cd C:\dam\di\listareas` |
| Los cambios no se notan | El archivo no está guardado (`Ctrl + S`: mientras no lo está, su pestaña de VS Code lleva un punto), se ha pegado en el archivo de `pasos\` en lugar del de la carpeta del proyecto, o la aplicación seguía abierta: ciérrala y vuelve a ejecutar `python main.py` |
| `ModuleNotFoundError: No module named 'bd'` (o `'estilos'`) | El archivo sigue en `pasos\`: se mueve a la carpeta del proyecto con `Move-Item` ([paso 3](#paso-3--guardarlas-en-sqlite) y [paso 7](#paso-7--los-colores)) |
| La terminal no deja escribir | La aplicación está abierta: el programa está dentro de `app.exec()`. Al cerrar la ventana, la terminal vuelve a quedar libre |
| Estorban las tareas de pruebas anteriores | Están en `tareas.db`, junto a `bd.py`. Con la aplicación cerrada, `Remove-Item tareas.db`: al volver a abrirla, la base de datos se crea vacía |

## Lista final de comprobaciones

Con la aplicación terminada (la carpeta del proyecto igual que `pasos\paso8\`) y la carpeta `diseno`:

| Nº | Comprobación | Paso |
|---|---|---|
| 1 | `diseno` tiene `D1-requisitos.md`, el wireframe (`.drawio` y sus `.png`), `D3-accesibilidad.md` y `prueba-usabilidad.md` | D1, D2, D3 y 8 |
| 2 | `python main.py`, con el entorno activado, abre la ventana «listareas (n)», con n el número de tareas | 1 y 3 |
| 3 | Se añade una tarea con «Añadir» y con Intro; vacía o con solo espacios, no; más de 100 caracteres, no se pueden escribir | 2 |
| 4 | Al cerrar y volver a abrir, las tareas siguen ahí, también lanzando la aplicación desde otra carpeta | 3 |
| 5 | «Editar…» y «Eliminar» solo están activados con una tarea seleccionada | 4 y 5 |
| 6 | Eliminar pregunta, con el texto de la tarea y «No» por defecto; solo se borra la elegida | 4 |
| 7 | Editar (botón, doble clic o `F2`) cambia el texto, y cancelar no cambia nada | 5 y 6 |
| 8 | Marcar la casilla de una tarea la deja hecha, y sigue marcada al cerrar y volver a abrir | 5 |
| 9 | Todo se hace con el teclado: `Tab`, `Alt + N`, `Alt + T`, Intro, `Espacio`, `F2`, `Supr`, `Alt + A`, `Alt + E` y `Ctrl + Q`; el foco siempre se ve | 6 y 7 |
| 10 | Cada acción (añadir, editar, marcar y eliminar) deja un mensaje en la barra de estado | 6 |
| 11 | Cada botón tiene su *tooltip* y cada control (el campo, la lista y los botones), su nombre accesible | 6 |
| 12 | Los colores son los de `estilos.py`, con los contrastes de la tabla del paso 7; los botones desactivados tienen el borde discontinuo | 7 |

## Calificación

No se entrega ningún archivo: el proyecto se califica en el ordenador de cada estudiante, al terminarlo.

- **Qué se comprueba:** la aplicación terminada, en `C:\dam\di\listareas`, con la carpeta `diseno` y sus documentos: se ejecuta y se hacen las 12 comprobaciones de la [lista final](#lista-final-de-comprobaciones) (la mitad de la nota de la A1).
- **Cuándo:** en la semana 6 del [plan](../../README.md#plan-semanal).
- **Preguntas:** después, se responden por escrito 4 preguntas sobre el diseño de la aplicación (la otra mitad de la nota). Tratan de las capas de la aplicación (quién importa a quién), las señales y los slots que activan y desactivan los botones, por qué los valores van en `?` y por qué el `id` de cada tarea va en `UserRole`, y la accesibilidad (teclado, nombres accesibles y contraste).
