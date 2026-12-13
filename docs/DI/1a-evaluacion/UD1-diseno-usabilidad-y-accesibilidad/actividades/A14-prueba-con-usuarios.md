# DI · A14 · Rediseño accesible con una prueba con usuarios

## Introducción

Quien diseña una aplicación ya sabe cómo funciona, y por eso no ve muchos de sus problemas. La forma de encontrarlos es una **prueba con usuarios**: personas que no la conocen hacen tareas concretas, sin ayuda y pensando en voz alta, mientras alguien observa y apunta. Junto a una revisión de **accesibilidad** con los criterios de las WCAG 2.2 (*Web Content Accessibility Guidelines*), da la lista de lo que hay que cambiar.

Esta actividad se hace **por parejas**. La pareja toma el prototipo de **Biblio** de la [A13](A13-del-wireframe-al-mockup.md) de uno de sus miembros, decide para quién es, revisa su accesibilidad, lo prueba con dos personas de otra pareja y hace en Penpot una versión mejorada. Es el mismo procedimiento que sirve para probar cualquier prototipo, como el del proyecto `valora` en esta misma semana.

El flujo, de principio a fin:

```text
el prototipo de Biblio ──→ para quién es y qué necesita
        │
        ├──criterios de WCAG 2.2──→ la revisión de accesibilidad
        └──guion + 2 personas──→ lo observado en la prueba
                  │
                  └──gravedad y frecuencia──→ los problemas, por prioridad
                            │
                            └──Penpot──→ la versión mejorada, probada otra vez
```

Son seis pasos: el punto de partida y sus usuarios, la revisión de accesibilidad, el guion, la prueba, los problemas y la versión mejorada. Todo se escribe en `C:\dam\di\a14\prueba.md`, en el equipo de quien aporta el prototipo.

## Paso 1 · El punto de partida y para quién es

**Qué se consigue.** Una copia del prototipo de Biblio para rediseñar, y dos perfiles de las personas que lo van a usar, con lo que necesita cada una.

**Lo que hay que saber.**

- Una interfaz se diseña para quien la va a usar, no para quien la programa: antes de cambiar nada se decide **para quién** es y **qué necesita**. [UD1, apartado 1](../apuntes.md#1-usabilidad-accesibilidad-y-experiencia-de-usuario).
- Entre esas personas hay también quien tiene una discapacidad **visual**, **auditiva**, **motriz** o **cognitiva**, o una limitación temporal. Pensar en ellas desde el principio es lo que hace **accesible** un rediseño. [UD1, apartado 8](../apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22).
- En Penpot, desde la tarjeta de un archivo en **Drafts** se puede **duplicar** y cambiar el nombre. [Penpot, paso a paso](../apuntes-prototipos-y-auditoria.md#10-penpot-paso-a-paso).

**Qué hay que hacer.**

1. Elige con tu pareja el prototipo de Biblio que se va a rediseñar. En la cuenta de Penpot de quien lo hizo, duplica el archivo `biblio` desde su tarjeta y cambia el nombre de la copia a `biblio-rediseno`.
2. Crea la carpeta `C:\dam\di\a14` y, dentro, `prueba.md`. Escribe arriba quiénes forman la pareja y de quién es el prototipo.
3. Copia estos dos perfiles y completa la columna «Qué necesita de Biblio» con tres necesidades concretas de cada persona:

   | Perfil | Quién es | Qué necesita de Biblio |
   |---|---|---|
   | U1 | Lucía, 16 años. Usa el móvil a diario y el ordenador poco. Nunca ha reservado un libro en la biblioteca | |
   | U2 | Andrés, 45 años, conserje del centro. Tiene baja visión: usa la ampliación de Windows al 200 % y no distingue bien el rojo del verde | |

**Comprueba que…** `biblio-rediseno` aparece en **Drafts**, y cada perfil tiene tres necesidades que se pueden comprobar en el prototipo (por ejemplo, «entender si un libro está disponible sin fijarse en el color»).

## Paso 2 · La revisión de accesibilidad

**Qué se consigue.** El prototipo revisado con ocho criterios de WCAG 2.2, cada uno con «cumple» o «no cumple» y cómo se ha comprobado.

**Lo que hay que saber.**

- En un prototipo de Penpot todavía no se puede probar el teclado ni el lector de pantalla, pero sí lo que se ve: el **contraste**, el **tamaño** de lo que se pulsa, que nada dependa **solo del color**, que haya **etiquetas** y que los **errores** se expliquen con palabras. [UD1, apartado 3](../apuntes.md#3-accesibilidad) y [apartado 8](../apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22).
- El contraste se mide con el [comprobador de WebAIM](https://webaim.org/resources/contrastchecker/): 4,5:1 para el texto normal y 3:1 para el texto grande y para los bordes, los iconos y la marca del foco. [El color y la tipografía](../apuntes-prototipos-y-auditoria.md#7-el-color-y-la-tipografía).
- El **foco** (el control que recibe el teclado) también se diseña: si el mockup no tiene un estado con foco, quien programe la aplicación no sabrá cómo dibujarlo.

**Qué hay que hacer.** Revisa los seis tableros de la página «Mockup» de `biblio-rediseno` y copia y rellena esta tabla en `prueba.md`:

| Criterio de WCAG 2.2 | Qué se mira en el prototipo | ¿Cumple? | Cómo se ha comprobado |
|---|---|---|---|
| 1.4.3 Contraste mínimo (AA) | Cada texto con su fondo: 4,5:1 (3:1 si es de 24 píxeles o más) | | |
| 1.4.11 Contraste no textual (AA) | El borde del campo y los iconos con su fondo: 3:1 | | |
| 1.4.1 Uso del color (A) | «Disponible» y «Prestado», y el error, se distinguen sin el color | | |
| 1.4.4 Cambio de tamaño del texto (AA) | Ningún texto menor de 14 píxeles, y sitio para que crezca | | |
| 1.1.1 Contenido no textual (A) | Cada icono tiene un texto al lado | | |
| 2.5.8 Tamaño del objetivo (AA) | Todo lo que se pulsa mide al menos 24 × 24 | | |
| 2.4.7 Foco visible (AA) | Hay un tablero o una nota que muestra cómo se ve el control con el foco | | |
| 3.3.1 Identificación de errores (A) | El error dice con palabras qué ha pasado y qué hacer | | |

**Comprueba que…** los ocho criterios tienen «Sí» o «No», y cada «Cómo se ha comprobado» da una medida (un contraste con dos decimales, un tamaño en píxeles) o señala el tablero y el elemento revisados.

## Paso 3 · El guion de la prueba

**Qué se consigue.** El guion de la prueba: lo que se lee al empezar, cuatro tareas y las preguntas del final.

**Lo que hay que saber.**

- Las **tareas** son cosas que la persona querría hacer de verdad, escritas **sin decir cómo** ni usar las palabras de los botones: si la tarea dice «pulsa Reservar», ya no se prueba si se encuentra el botón. [UD1, apartado 10](../apuntes.md#10-la-prueba-con-usuarios-paso-a-paso).
- El **guion** se lee igual a todas las personas, para que lo observado se pueda comparar.

**Qué hay que hacer.** Copia el guion en `prueba.md` y completa la T4 con una tarea tuya que cumpla las mismas reglas:

```text
INTRODUCCIÓN (se lee en voz alta)
Gracias por participar. Esto es una prueba del diseño de una aplicación para reservar
libros de la biblioteca: se prueba la aplicación, no a ti. No hay respuestas buenas ni
malas. Es un prototipo: algunas cosas no funcionan, y eso es normal. Di en voz alta lo
que piensas, lo que buscas y lo que esperas que pase. Durante la prueba no vas a recibir
ayuda, porque lo que interesa es ver cómo se usa sin explicaciones. Puedes dejarlo
cuando quieras.

TAREAS (se leen una a una)
T1. Quieres leer El Quijote. Busca si la biblioteca lo tiene.
T2. Consigue que te lo guarden para recogerlo.
T3. Ha aparecido un problema. Consigue terminar lo que estabas haciendo.
T4. …

PREGUNTAS FINALES
1. ¿Qué ha sido lo más difícil?
2. ¿Ha habido algo que no esperabas?
3. Del 1 (muy difícil) al 5 (muy fácil), ¿cómo de fácil te ha resultado?
```

**Comprueba que…** ninguna tarea contiene el texto de un botón del prototipo («Buscar», «Reservar», «Reintentar», «Volver a buscar»), y la T4 se puede hacer con lo que hay en el prototipo.

## Paso 4 · La prueba

**Qué se consigue.** La prueba hecha con dos personas de otra pareja, con lo observado en cada tarea apuntado tal cual.

**Lo que hay que saber.**

- Hay dos papeles: quien **facilita** lee el guion y da las tareas; quien **observa** apunta. Ninguno ayuda, señala la pantalla ni explica nada: si alguien se atasca más de un minuto, la tarea cuenta como no conseguida y se pasa a la siguiente. [UD1, apartado 10](../apuntes.md#10-la-prueba-con-usuarios-paso-a-paso).
- Se apunta lo que la persona **hace y dice**, no lo que se piensa de ello: «busca un botón de reservar en la lista de resultados», no «no se ha fijado».
- El prototipo se prueba en el **View mode** de Penpot (▶, arriba a la derecha), empezando por su tablero de inicio. [Penpot, paso a paso](../apuntes-prototipos-y-auditoria.md#10-penpot-paso-a-paso).

**Qué hay que hacer.**

1. Acuerda con otra pareja que cada una prueba su prototipo con los dos miembros de la otra, por turnos y sin que la otra persona vea la prueba de su compañero o compañera.
2. Abre `biblio-rediseno` en el View mode, en «Buscar · vacío». Con la primera persona, un miembro de la pareja facilita y el otro observa; con la segunda, al revés.
3. Quien observa rellena esta tabla, una por persona, en `prueba.md`, y apunta al final sus respuestas a las preguntas finales:

   | Tarea | ¿Lo consigue? (sí / con dudas / no) | Tiempo | Qué hace o dice, y dónde duda |
   |---|---|---|---|
   | T1 | | | |
   | T2 | | | |
   | T3 | | | |
   | T4 | | | |

**Comprueba que…** hay dos tablas, una por persona, con las cuatro tareas y su tiempo en segundos; cada «Qué hace o dice» describe acciones o cita palabras (entre comillas); y las tres preguntas finales tienen respuesta en las dos.

## Paso 5 · Los problemas, por prioridad

**Qué se consigue.** Una sola lista con los problemas de la prueba y de la revisión de accesibilidad, cada uno con su gravedad, ordenada de más a menos urgente.

**Lo que hay que saber.**

- Cada problema lleva su **heurística de Nielsen** o su **criterio de WCAG**, su **gravedad** de 0 a 4 (según frecuencia, impacto y persistencia) y **a cuántas personas** les ha pasado. [UD1, apartado 9](../apuntes.md#9-la-gravedad-de-un-problema-de-usabilidad) y [apartado 2](../apuntes.md#2-las-heurísticas-de-nielsen).
- **Priorizar** es ordenar por gravedad y, con la misma gravedad, por el número de personas afectadas. [Del análisis al rediseño](../apuntes-prototipos-y-auditoria.md#3-del-análisis-al-rediseño).

**Qué hay que hacer.** Pasa cada «no» o «con dudas» de la prueba y cada «No» de la revisión a esta tabla en `prueba.md`, y ordénala:

| Nº | Problema | Tablero | Visto en | Heurística o criterio | Gravedad (0–4) | Personas (de 2) | Mejora |
|---|---|---|---|---|---|---|---|
| H1 | | | Prueba / Revisión | | | | |

**Comprueba que…** cada tarea no conseguida o con dudas y cada «No» del paso 2 tiene al menos una fila; cada fila tiene heurística o criterio, gravedad y una mejora que se puede dibujar; y la tabla está ordenada por gravedad y, a igual gravedad, por personas.

## Paso 6 · La versión mejorada

**Qué se consigue.** En `biblio-rediseno`, una página «Rediseño» con los problemas más graves resueltos, el prototipo de nuevo enlazado y la tarea más problemática probada otra vez.

**Lo que hay que saber.**

- Se empieza por lo más grave, y cada cambio se **justifica** con el problema que resuelve. Después, se vuelve a probar la tarea en la que salió el problema: si ya no pasa, el cambio funciona. [Del análisis al rediseño](../apuntes-prototipos-y-auditoria.md#3-del-análisis-al-rediseño) y [UD1, apartado 10](../apuntes.md#10-la-prueba-con-usuarios-paso-a-paso).
- En Penpot, los tableros se copian a otra página con `Ctrl + C` y `Ctrl + V`; las interacciones se vuelven a crear en el modo **Prototype**, y el enlace nuevo se crea en el View mode con **Share** y **Get link**. [Penpot, paso a paso](../apuntes-prototipos-y-auditoria.md#10-penpot-paso-a-paso).

**Qué hay que hacer.**

1. En `biblio-rediseno`, añade la página «Rediseño» y copia en ella los seis tableros de «Mockup».
2. Aplica las mejoras de los tres primeros problemas de la tabla del paso 5 (H1, H2 y H3) y de todos los «No» de la revisión de accesibilidad.
3. Revisa que las conexiones del prototipo funcionan en «Rediseño» (vuelve a crear las que falten), crea el enlace con **Share** → **Get link** y apúntalo en `prueba.md`.
4. Añade a `prueba.md` la tabla de cambios:

   | Nº | Cambio | Problema que resuelve | Heurística o criterio que se cumple ahora |
   |---|---|---|---|
   | C1 | | H1 | |

5. Pide a una persona que no haya hecho la prueba que haga, con el guion, la tarea en la que salió H1, y apunta el resultado debajo de la tabla de cambios.

**Comprueba que…** «Rediseño» tiene los seis tableros con los cambios C1 en adelante, cada uno con su problema; los ocho criterios del paso 2 se cumplen en «Rediseño»; el enlace nuevo abre «Rediseño» en el View mode; y la tarea repetida se consigue sin dudas.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| La persona pregunta «¿y ahora qué pulso?» | Busca ayuda: es normal | Responde solo «¿Qué harías tú?» y apunta la pregunta: es un dato de la prueba |
| Quien facilita acaba explicando cómo se hace | La costumbre de ayudar | Para la tarea, apúntala como no conseguida y pasa a la siguiente |
| Una tarea no se puede hacer porque el prototipo no tiene esa conexión | El prototipo solo enlaza lo que se dibujó | Apúntalo como problema del prototipo, no de la persona, y crea la conexión antes de la siguiente prueba |
| El View mode muestra «Mockup» en lugar de «Rediseño» | Las páginas tienen flujos distintos | Cambia de página en el menú de páginas del View mode, o crea el flujo en «Rediseño» |
| Las dos personas fallan en lo mismo | Es el problema más claro de todos | Gravedad alta y 2 de 2 en la tabla: será H1 |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `biblio-rediseno` existe en Penpot, con las páginas «Mockup» y «Rediseño» |
| 2 | `prueba.md` tiene los dos perfiles, cada uno con tres necesidades |
| 3 | La revisión de accesibilidad tiene los ocho criterios, cada uno con una medida o un elemento señalado |
| 4 | El guion tiene la introducción, cuatro tareas que no contienen textos de botones y las preguntas finales |
| 5 | Hay dos tablas de prueba, una por persona, con las cuatro tareas, su tiempo y lo que hace o dice |
| 6 | La tabla de problemas está ordenada por gravedad y personas, con heurística o criterio y mejora |
| 7 | La tabla de cambios une cada cambio a su problema, y «Rediseño» cumple los ocho criterios |
| 8 | El enlace del prototipo mejorado abre «Rediseño», y la tarea de H1 repetida se consigue sin dudas |

## Hazlo tú

Estas tareas son de un guion mal escrito. Di qué falla en cada una y escríbela bien:

1. «Escribe "Quijote" en el campo de búsqueda y pulsa el botón azul.»
2. «Mira la aplicación y dime qué te parece.»
3. «Reserva un libro y después cancela la reserva, cambia la fecha de recogida y avisa a la biblioteca.»

<details>
<summary>Solución</summary>

| Tarea | Qué falla | Bien escrita |
|---|---|---|
| 1 | Dice cómo hacerlo, y por el color: ya no se prueba si se encuentra la búsqueda | «Quieres leer *El Quijote*. Busca si la biblioteca lo tiene.» |
| 2 | No es una tarea: no tiene un objetivo que se consiga o no | «Averigua si *El Quijote* se puede llevar a casa hoy.» |
| 3 | Son cuatro tareas en una, y tres no existen en el prototipo | Una sola: «Consigue que te guarden *El Quijote* para recogerlo.» |

Una tarea es un objetivo realista, sin pistas sobre cómo conseguirlo, y que se puede hacer con el prototipo ([UD1, apartado 10](../apuntes.md#10-la-prueba-con-usuarios-paso-a-paso)).

</details>

## Más práctica

Ordena por prioridad estos problemas de una prueba con dos personas, y da a cada uno su gravedad (0 a 4):

- A. Las dos personas pulsan «Reservar» dos veces porque no ven que la reserva se ha hecho.
- B. Una persona comenta que el título «Biblio» le parece pequeño.
- C. Ninguna de las dos encuentra cómo volver a la lista desde la Ficha, y una no termina la tarea.
- D. «Prestado» se distingue de «Disponible» solo porque está en rojo.

<details>
<summary>Solución</summary>

| Prioridad | Problema | Gravedad | Por qué |
|---|---|---|---|
| 1 | C | 4 | Impide terminar la tarea y les pasa a las dos (heurística 3, control y libertad) |
| 2 | D | 3 | Quien no distingue el rojo del verde no sabe si puede llevarse el libro; incumple el criterio 1.4.1, uso del color. No salió en la prueba, pero afecta a una tarea básica |
| 3 | A | 3 | Les pasa a las dos y puede dar dos reservas, pero acaban la tarea (heurística 1, visibilidad del estado) |
| 4 | B | 1 | Es estético, lo dice una persona y no estorba a ninguna tarea |

C va antes que A porque impide terminar; D, antes que A porque deja fuera a un grupo de personas en algo básico, aunque nadie de la prueba tuviera esa discapacidad. Cualquier orden está bien justificado si se apoya en la frecuencia, el impacto y a quién afecta ([UD1, apartado 9](../apuntes.md#9-la-gravedad-de-un-problema-de-usabilidad)).

</details>

## Para ampliar

- **En el libro:** Síntesis, *Desarrollo de interfaces*, cap. 7, apartados 7.4.2 «Método de test con usuarios» y 7.5 «Análisis y verificación del proceso de desarrollo de interfaces» (las fases, de la planificación al mantenimiento).
