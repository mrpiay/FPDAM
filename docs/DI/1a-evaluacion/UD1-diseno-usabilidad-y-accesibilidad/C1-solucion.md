# DI · Cuestionario C1 · soluciones

Las salidas son las reales: las de valora en una copia de la semana 6, con el cambio que pide la pregunta. Los contrastes son los que da el comprobador de WebAIM, que usa la fórmula de las WCAG (*Web Content Accessibility Guidelines*).

## Cuestiones sobre las actividades y el proyecto

### Las actividades

**1.** De [A11, paso 2](actividades/A11-heuristicas-de-nielsen.md#paso-2--las-diez-heurísticas) y [paso 4](actividades/A11-heuristicas-de-nielsen.md#paso-4--la-conclusión), al evaluar el Bloc de notas y Notepad++:

> Una misma cosa puede cumplir una heurística e incumplir otra: muchos botones a la vista ayudan a reconocer (6) y estorban al minimalismo (8). Se apuntan las dos.

> La usabilidad depende de **quién** usa la aplicación: lo que ayuda a quien empieza (pocas opciones, todo a la vista) puede frenar a quien la usa a diario, que agradece atajos y opciones avanzadas. Por eso las heurísticas 7 (flexibilidad) y 8 (minimalismo) a menudo tiran en sentidos contrarios.

- a) ¿Qué quiere decir que las heurísticas 7 y 8 tiran en sentidos contrarios? Explícalo con las dos aplicaciones de la A11.
- b) ¿Por qué la conclusión del paso 4 pide una recomendación para quien solo toma notas rápidas y otra para quien programa todos los días, en lugar de decir cuál es mejor?
- c) En el [paso 1](actividades/A11-heuristicas-de-nielsen.md#paso-1--las-mismas-tareas-en-las-dos-aplicaciones) se apunta «para reemplazar hay que entrar en un menú y no hay atajo a la vista», y no «es incómodo». ¿Por qué?

**Respuesta.**

- a) La heurística 7 pide atajos y opciones para quien usa mucho la aplicación; la 8, que en pantalla haya solo lo necesario. Cada opción que se añade para ganar eficiencia es una cosa más que se ve y distrae. Notepad++ tiene muchas órdenes, menús largos y una barra de herramientas llena de iconos: gana en la 7 y pierde en la 8. El Bloc de notas casi no tiene nada a la vista: gana en la 8 y pierde en la 7. Mejorar una suele empeorar la otra, y por eso se apuntan las dos.
- b) Porque la usabilidad no es una propiedad de la aplicación sola, sino de la aplicación **con quien la usa** y para qué. Para tomar notas rápidas sobra todo lo que no sea escribir y guardar, y el Bloc de notas se entiende sin aprender nada. Para programar a diario, los atajos y las opciones avanzadas de Notepad++ ahorran tiempo, y el esfuerzo de aprenderlos se recupera. Cada recomendación se justifica con las tareas (T1…T6) y los problemas (P1…) de las tablas.
- c) Porque lo que se ve se puede comprobar y repetir, y lleva directamente a una mejora: si falta un atajo a la vista, la mejora es ponerlo. «Es incómodo» es una opinión: no dice dónde está el problema ni qué heurística incumple (aquí, la 6 y la 7), y otra persona no podría comprobarlo.

([A11, pasos 1, 2 y 4](actividades/A11-heuristicas-de-nielsen.md#paso-1--las-mismas-tareas-en-las-dos-aplicaciones) y [UD1, apartado 2](apuntes.md#2-las-heurísticas-de-nielsen).)

**2.** En el [Hazlo tú de la A11](actividades/A11-heuristicas-de-nielsen.md#hazlo-tú) se valoran dos problemas con la escala de Nielsen. El primero sale con gravedad **4** y el segundo con gravedad **2**:

> 1. Al cerrar un editor con cambios sin guardar, se cierra sin preguntar y se pierde lo escrito.
> 2. En la barra de herramientas hay un botón que solo tiene un icono, sin texto y sin ayuda al pasar el ratón.

- a) ¿De qué tres cosas sale la gravedad, según el [paso 3](actividades/A11-heuristicas-de-nielsen.md#paso-3--la-tabla-de-problemas)? Aplícalas a los dos problemas para explicar por qué uno es un 4 y el otro un 2.
- b) El primer problema incumple la heurística 5 y también la 3. ¿Por qué las dos?
- c) La mejora del primero es «Al cerrar, preguntar “¿Guardar los cambios de prueba.txt?” con “Guardar”, “No guardar” y “Cancelar”». ¿Por qué es una buena mejora, según lo que pide el paso 3, y para qué sirve el tercer botón?

**Respuesta.**

- a) De la **frecuencia** (¿pasa a menudo?), el **impacto** (¿cuesta superarlo o impide terminar la tarea?) y la **persistencia** (¿se aprende a evitarlo o molesta cada vez?). El primero le puede pasar a cualquiera, hace perder el trabajo y no tiene arreglo: impacto máximo, y por eso es una catástrofe, un 4. El segundo obliga a probar o adivinar qué hace el botón, pero no impide nada y se supera en cuanto se descubre: es menor, un 2.
- b) Incumple la 5, **prevención de errores**, porque la aplicación no evita el error antes de que pase: debería preguntar antes de perder algo. Y la 3, **control y libertad**, porque no hay vuelta atrás: una vez cerrado, no se puede deshacer ni cancelar.
- c) Es un cambio concreto en la interfaz, que se podría dibujar, y no un deseo como «que sea más seguro». Cada botón es una salida clara: «Guardar» y «No guardar» terminan de cerrar de dos formas, y «Cancelar» deja volver al editor sin cerrar, por si se ha pulsado cerrar sin querer (control y libertad).

([A11, paso 3 y Hazlo tú](actividades/A11-heuristicas-de-nielsen.md#paso-3--la-tabla-de-problemas) y [UD1, apartado 9](apuntes.md#9-la-gravedad-de-un-problema-de-usabilidad).)

**3.** De la tabla de criterios de [A12, paso 1](actividades/A12-auditoria-de-accesibilidad.md#paso-1--los-criterios-y-a-quién-protegen) y de las tareas de [A12, paso 3](actividades/A12-auditoria-de-accesibilidad.md#paso-3--solo-con-el-teclado), con Notepad++:

| Criterio de WCAG 2.2 | Nivel | Qué pide |
|---|---|---|
| 2.1.1 Teclado | A | Todo se puede hacer con el teclado |
| 2.1.2 Sin trampas para el foco del teclado | A | Con el teclado se puede salir de cualquier control |
| 2.4.7 Foco visible | AA | Siempre se ve qué control tiene el foco |

| Tarea con el teclado |
|---|
| K2 · En el diálogo de reemplazar, recorrer todos los controles con `Tab` hasta volver al primero |

- a) Di qué barrera evita cada uno de los tres criterios y a qué tipo de discapacidad protege, con una persona concreta.
- b) ¿Por qué K2 pide recorrer el diálogo **hasta volver al primero**, y no solo pulsar `Tab` unas cuantas veces? ¿Qué criterios se comprueban con esa tarea?
- c) ¿Por qué estas tres cosas se comprueban a mano, con las manos solo en el teclado, y no con una herramienta automática?

**Respuesta.**

- a) **2.1.1:** que haya algo a lo que no se llega sin ratón. **2.1.2:** quedarse atrapado en un control del que no se sale con el teclado (una trampa). **2.4.7:** no saber dónde está el foco, y por tanto qué recibirá lo que se teclee. Los tres protegen sobre todo a quien tiene una discapacidad **motriz** (por ejemplo, una persona con temblores que no puede usar el ratón y lo hace todo con el teclado). El teclado también lo necesita quien es ciego y usa un lector de pantalla.
- b) Porque volver al primero demuestra que `Tab` pasa por **todos** los controles (2.1.1) y que **ninguno retiene el foco** (2.1.2): si un control no dejara salir, la vuelta nunca llegaría. Al recorrerlo se mira también, en cada parada, si se ve el foco (2.4.7), que es la columna «¿Se ve siempre el foco?» de la tabla.
- c) Porque son cosas de **uso**: si se llega a todo, si se sale de cada control y si se ve dónde está el foco solo se sabe usando la interfaz con el teclado. La herramienta automática detecta nombres que faltan o contrastes bajos, pero no recorre la interfaz como una persona.

([A12, pasos 1 y 3](actividades/A12-auditoria-de-accesibilidad.md#paso-3--solo-con-el-teclado), [UD1, apartado 8](apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22) y [Auditoría de accesibilidad](apuntes-prototipos-y-auditoria.md#2-auditoría-de-accesibilidad).)

**4.** En el [Hazlo tú de la A12](actividades/A12-auditoria-de-accesibilidad.md#hazlo-tú) se mide, con el comprobador de WebAIM, el contraste del texto blanco (`#ffffff`) sobre dos azules: con `#2196f3` da **3,12:1**, y con `#1976d2`, **4,60:1**. Y en el «Si algo falla» de la actividad:

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| Color Contrast da una cifra distinta de WebAIM | El cuentagotas ha cogido un píxel del borde de la letra, de un color intermedio | Amplía con `Ctrl` + rueda del ratón en Notepad++ y vuelve a elegir el color en el centro de una letra gruesa |

- a) ¿Sirve cada azul para el texto de un botón de 16 píxeles? ¿Y para un título de 24 píxeles? ¿Por qué el mismo color puede servir para uno y no para el otro?
- b) ¿Qué criterio de WCAG 2.2 se está comprobando, y de qué nivel? ¿Por qué `#1976d2` cumple «por poco»?
- c) ¿Por qué un píxel del borde de la letra da otra cifra, y por qué ampliar lo arregla?

**Respuesta.**

- a) `#2196f3` (3,12:1) no sirve para el botón de 16 píxeles, que es texto normal y necesita 4,5:1, pero sí para el título de 24 píxeles, que es texto grande y necesita 3:1. `#1976d2` (4,60:1) sirve para los dos. El texto grande (desde 18 puntos, unos 24 píxeles, o 14 en negrita) se lee bien con menos contraste, y por eso su umbral es más bajo.
- b) El **1.4.3 Contraste mínimo**, de nivel **AA**. 4,60:1 apenas pasa de 4,5:1: un azul un poco más claro ya no cumpliría. Para tener holgura se baja el brillo del azul sin cambiar su matiz.
- c) Los bordes de las letras se suavizan mezclando el color del texto con el del fondo, así que un píxel del borde tiene un color intermedio, más parecido al fondo, y da un contraste menor que el real. Al ampliar, las letras son más gruesas y es fácil coger un píxel del centro, que tiene el color de verdad.

([A12, paso 2 y Hazlo tú](actividades/A12-auditoria-de-accesibilidad.md#paso-2--el-contraste) y [UD1, apartado 8](apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22).)

**5.** De [A12, paso 4](actividades/A12-auditoria-de-accesibilidad.md#paso-4--los-nombres-para-el-lector-de-pantalla) y [paso 5](actividades/A12-auditoria-de-accesibilidad.md#paso-5--el-informe):

> Un **lector de pantalla** no ve la pantalla: lee el **nombre accesible** de cada control y su tipo («Reemplazar, botón»). Si un botón solo tiene un icono y no tiene nombre, quien lo usa oye «botón» y no sabe qué hace (incumple 1.1.1 y 4.1.2).

> Una herramienta automática no lo detecta todo: un nombre puede existir y no decir nada útil («button1»), y eso solo se ve leyéndolo.

- a) ¿Qué es el nombre accesible de un control, dónde se ve en Accessibility Insights for Windows y quién lo necesita?
- b) Un botón de la barra de herramientas cuyo nombre es «button1»: ¿por qué no lo marca una herramienta automática como problema, y por qué sí lo es? ¿Cómo se detecta en la A12?
- c) En el informe del paso 5, ¿qué cuatro cosas se dicen de cada problema? Dilas para el botón «button1».

**Respuesta.**

- a) Es el texto con el que el control se presenta a las tecnologías de apoyo: lo que el lector de pantalla dice al llegar a él, junto con su tipo. En Accessibility Insights for Windows se ve en **Live Inspect**, en la propiedad **Name**. Lo necesita sobre todo quien es ciego o tiene muy baja visión y usa un lector de pantalla, como el Narrador.
- b) Porque la herramienta automática solo comprueba que el nombre **existe**, y «button1» existe. Pero no dice qué hace el botón: quien usa el lector oye «button1, botón» y está igual que sin nombre (incumple 1.1.1 y 4.1.2). En la A12 se detecta **leyendo** la propiedad Name en Live Inspect y **escuchando** el Narrador: es la revisión manual, que comprueba que los nombres dicen algo útil.
- c) **Qué ocurre:** el botón tiene el nombre «button1», que no dice qué hace. **Cómo se ha detectado:** con Live Inspect (propiedad Name) o con el Narrador. **A quién afecta:** a quien usa un lector de pantalla (discapacidad visual). **Cómo se corrige:** con un nombre accesible que diga la orden, por ejemplo «Guardar», con el criterio 4.1.2 Nombre, función, valor.

([A12, pasos 4 y 5](actividades/A12-auditoria-de-accesibilidad.md#paso-5--el-informe) y [Auditoría de accesibilidad](apuntes-prototipos-y-auditoria.md#2-auditoría-de-accesibilidad).)

**6.** De [A13, paso 3](actividades/A13-del-wireframe-al-mockup.md#paso-3--el-color), la paleta de Biblio:

| Uso | Color | Sobre |
|---|---|---|
| Fondo | `#ffffff` | — |
| Texto | `#212121` | Fondo |
| Texto secundario (autor, año) | `#616161` | Fondo |
| Principal (fondo de «Buscar», «Reservar» y «Volver a buscar») | `#1565c0` | Texto blanco `#ffffff` |
| Error | `#c62828` | Fondo |

Y el punto 1 del paso: «escribe `#ffffff` como texto y `#2196f3` como fondo. Después, en el selector de color de Penpot, escribe `#2196f3`, pasa a **HSB**, baja el brillo hasta 75 sin tocar el matiz y mira el hexadecimal que sale».

- a) ¿Qué se consigue al bajar el brillo sin tocar el matiz? ¿Qué color sale y qué contraste tiene con el blanco, frente a los 3,12:1 de `#2196f3`?
- b) ¿Por qué se decide la paleta y se comprueba su contraste **antes** de pintar el mockup, y por qué en el mockup no puede haber ningún color que no esté en ella?
- c) El color de error, `#c62828`, da 5,62:1 sobre el blanco. ¿Por qué no basta con ese color para marcar un error, y qué se le añade en el [paso 6](actividades/A13-del-wireframe-al-mockup.md#paso-6--los-estados-y-los-mensajes)?

**Respuesta.**

- a) El color sigue siendo el mismo azul (mismo matiz), pero más oscuro, y por eso contrasta más con el texto blanco. Sale un azul alrededor de `#1b75bf`, con unos **4,8:1** con el blanco: pasa de no servir para texto normal (3,12:1) a cumplir el 4,5:1.
- b) Porque así cada color se elige una vez, con su contraste ya medido, y todo el mockup cumple el 4,5:1 sin tener que medir cada texto. Un color fuera de la paleta no está comprobado: podría no tener contraste suficiente, y además rompe la coherencia del aspecto.
- c) Porque nada se indica **solo con el color** (WCAG 1.4.1): quien no distingue bien el rojo, o ve la pantalla en gris, no sabría que hay un error. En el paso 6, el error lleva el icono `error` y un texto que dice qué ha pasado y qué hacer; el rojo solo lo refuerza.

([A13, pasos 3 y 6](actividades/A13-del-wireframe-al-mockup.md#paso-3--el-color) y [El color y la tipografía](apuntes-prototipos-y-auditoria.md#7-el-color-y-la-tipografía).)

**7.** De [A13, paso 6](actividades/A13-del-wireframe-al-mockup.md#paso-6--los-estados-y-los-mensajes), los tres tableros nuevos del mockup de Biblio:

| Tablero nuevo | Sale de | Qué cambia |
|---|---|---|
| Buscar · vacío | Buscar | Sin lista de resultados. En su lugar, en `#616161`: «Escribe el título o el autor de un libro y pulsa Buscar.» |
| Buscar · cargando | Buscar | El campo con «Quijote» escrito y, en lugar de la lista, un círculo (un indicador de carga) y el texto «Buscando…» |
| Ficha · error | Ficha | Encima de «Reservar», el icono `error` y el texto, en `#c62828`: «No se ha podido hacer la reserva. Comprueba la conexión y vuelve a intentarlo.»; el botón «Reservar» pasa a decir «Reintentar» |

- a) ¿Por qué una pantalla se dibuja también vacía, cargando y con error, y no solo con datos de ejemplo? ¿Qué heurística cumple cada uno de los tres tableros?
- b) En el mensaje de error, señala qué parte dice qué ha pasado y cuál qué hacer. ¿Por qué el botón pasa de «Reservar» a «Reintentar»?
- c) ¿Qué pasaría, para quien abre Biblio por primera vez, si «Buscar · vacío» fuera solo un hueco en blanco donde irá la lista?

**Respuesta.**

- a) Porque son situaciones que se van a dar: la primera vez no hay resultados, mientras busca hay que esperar y una reserva puede fallar. Si no se diseñan, quien programe improvisará cómo se ven. **Vacío:** 1, visibilidad del estado, y 10, ayuda (dice qué hacer). **Cargando:** 1, visibilidad del estado (se ve que está trabajando). **Error:** 9, ayudar a reconocer y corregir errores, con WCAG 1.4.1 y 3.3.1 (palabras e icono, no solo rojo).
- b) «No se ha podido hacer la reserva» dice **qué ha pasado**; «Comprueba la conexión y vuelve a intentarlo», **qué hacer**. El botón pasa a «Reintentar» porque ahora la acción es volver a intentar lo que falló: el texto del botón dice lo que hace en ese momento, y el mensaje y el botón cuentan lo mismo.
- c) No sabría si la aplicación funciona, si está esperando algo o qué tiene que hacer: el hueco no dice nada. El mensaje explica por qué está vacía y cómo dejar de estarlo («Escribe el título o el autor de un libro y pulsa Buscar»).

([A13, paso 6](actividades/A13-del-wireframe-al-mockup.md#paso-6--los-estados-y-los-mensajes) y [Los estados de una pantalla](apuntes-prototipos-y-auditoria.md#9-los-estados-de-una-pantalla-vacío-cargando-y-error).)

**8.** De [A14, paso 3](actividades/A14-prueba-con-usuarios.md#paso-3--el-guion-de-la-prueba), el principio del guion de la prueba de Biblio:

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
```

- a) ¿Para qué sirve decir «se prueba la aplicación, no a ti» y pedir que piense en voz alta?
- b) La T2 podría haberse escrito «Pulsa Reservar». ¿Qué se dejaría de probar, y por qué?
- c) Si la persona pregunta «¿y ahora qué pulso?», ¿qué se le responde, según el «Si algo falla» de la actividad, y por qué no se le ayuda?
- d) ¿Por qué el guion se lee igual a todas las personas?

**Respuesta.**

- a) La primera frase quita presión: si la persona cree que la examinan, se pone nerviosa, no se atreve a fallar y se comporta de otra forma. Pensar en voz alta deja oír lo que busca y lo que espera que pase, que es justo lo que no se ve mirando la pantalla: así se sabe por qué duda, no solo que duda.
- b) Se dejaría de probar si la persona **encuentra** cómo reservar, que es lo que se quiere averiguar. La tarea daría la respuesta (el nombre del botón). Las tareas dicen el objetivo, sin decir cómo ni usar las palabras de los botones.
- c) Solo «¿Qué harías tú?», y se apunta la pregunta, que es un dato de la prueba. Si se le ayuda, ya no se ve cómo se usa la aplicación sin explicaciones, que es lo que se está probando, y el problema que la hizo dudar queda escondido.
- d) Para que lo observado se pueda **comparar**: si a una persona se le explica más que a otra, una diferencia en el resultado podría venir de la explicación y no del diseño.

([A14, paso 3](actividades/A14-prueba-con-usuarios.md#paso-3--el-guion-de-la-prueba) y [UD1, apartado 10](apuntes.md#10-la-prueba-con-usuarios-paso-a-paso).)

**9.** En la [Más práctica de la A14](actividades/A14-prueba-con-usuarios.md#más-práctica) se ordenan por prioridad estos problemas de una prueba con dos personas:

- A. Las dos personas pulsan «Reservar» dos veces porque no ven que la reserva se ha hecho.
- B. Una persona comenta que el título «Biblio» le parece pequeño.
- C. Ninguna de las dos encuentra cómo volver a la lista desde la Ficha, y una no termina la tarea.
- D. «Prestado» se distingue de «Disponible» solo porque está en rojo.

El orden de la solución es C (gravedad 4), D (3), A (3) y B (1).

- a) ¿Cómo se prioriza, según el [paso 5](actividades/A14-prueba-con-usuarios.md#paso-5--los-problemas-por-prioridad)? ¿Por qué C va antes que A, si a las dos personas les pasan las dos cosas?
- b) ¿Por qué D va antes que A, si en la prueba nadie tenía problemas para distinguir los colores? ¿Qué criterio de WCAG incumple?
- c) ¿Por qué B es solo un 1?

**Respuesta.**

- a) Por **gravedad** (de 0 a 4, según frecuencia, impacto y persistencia) y, con la misma gravedad, por el **número de personas** afectadas. C impide terminar la tarea (una persona no la termina): es un 4. A molesta y puede dar dos reservas, pero las dos acaban la tarea: es un 3.
- b) Porque deja fuera a un grupo de personas en algo básico: quien no distingue el rojo del verde no sabe si puede llevarse el libro. Que nadie de la prueba tuviera esa discapacidad no quiere decir que no vaya a usar Biblio nadie que la tenga; por eso la prueba se junta con la revisión de accesibilidad. Incumple el **1.4.1 Uso del color**.
- c) Porque es estético, lo dice una sola persona y no estorba a ninguna tarea: no cambia lo que se consigue ni el esfuerzo.

([A14, paso 5 y Más práctica](actividades/A14-prueba-con-usuarios.md#paso-5--los-problemas-por-prioridad) y [UD1, apartado 9](apuntes.md#9-la-gravedad-de-un-problema-de-usabilidad).)

### valora

**10.** De la [semana 1 de valora](../proyectos/valora/guia.md#semana-1--para-quién-es-valora-y-qué-tiene-que-hacer): un perfil y una tarea del ejemplo de `diseno.md`, y dos de los requisitos:

| Perfil | Quién es | Cuándo y dónde usa valora | Qué necesita |
|---|---|---|---|
| U2 | Iván, 22 años, estudiante. Es ciego y usa el lector de pantalla NVDA | En el mismo momento, en el ordenador del aula con NVDA | Hacerlo todo con el teclado, y que cada control diga qué es y qué nota tiene |

| Tarea | Qué quiere conseguir | Quién | Cada cuánto |
|---|---|---|---|
| T1 | Dejar su valoración del módulo, sin que se sepa quién es | U1 y U2 | Una vez por semana |

| Nº | Requisito |
|---|---|
| R3 | Cada categoría tiene una **nota de 1 a 5**, que no admite otro valor. «Guardar valoración» está **desactivado** hasta que las tres categorías tienen nota. |
| R6 | Un **diálogo de pesos** cambia los tres pesos, que tienen que sumar 100: si no, dice cuánto falta o sobra y no deja aceptar. Al aceptar, la nota global se recalcula. |

- a) ¿Por qué `diseno.md` pide que al menos un perfil tenga una discapacidad? ¿Qué le exige a la ventana de valora lo que necesita U2?
- b) ¿Por qué T1 se escribe como «Dejar su valoración del módulo, sin que se sepa quién es», y no como «Pulsar Guardar valoración»?
- c) ¿Qué heurística de Nielsen cumple R3, y cuáles R6? ¿Por qué?

**Respuesta.**

- a) Porque una interfaz se diseña para todas las personas que la van a usar, y pensar en quien tiene una discapacidad desde el principio es lo que la hace accesible; añadirlo al final cuesta mucho más. U2 exige que todo se pueda hacer con el teclado (valorar, guardar, cambiar los pesos) y que cada control tenga un nombre accesible que el lector de pantalla diga, con su valor («qué nota tiene»).
- b) Porque una tarea es **lo que la persona quiere conseguir**, no un botón que pulsa. Escrita así, no depende de cómo sea la ventana, y sirve para decidir el diseño y para probarlo después: «Pulsar Guardar valoración» ya da por hecho un botón y no dice para qué. Además, recoge lo que importa a quien valora: que sea anónimo.
- c) R3 cumple la 5, **prevención de errores**: no se puede escribir una nota fuera de 1 a 5, y no se puede guardar una valoración a medias. R6 cumple la 9, **ayudar a reconocer y corregir errores**, porque el diálogo dice cuánto falta o sobra para 100; y también la 5, porque no deja aceptar unos pesos que no valen.

([valora, semana 1](../proyectos/valora/guia.md#semana-1--para-quién-es-valora-y-qué-tiene-que-hacer), [UD1, apartado 2](apuntes.md#2-las-heurísticas-de-nielsen) y [apartado 8](apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22).)

**11.** De la [semana 2 de valora](../proyectos/valora/guia.md#semana-2--el-diseño-wireframe-mockup-y-prototipo), tres filas de la paleta del mockup, la que usará la hoja de estilo:

| Uso | Color | Sobre | Contraste |
|---|---|---|---|
| Borde de los recuadros | `#767676` | `#f5f5f5` | 4,17:1 |
| Botón desactivado: texto y borde discontinuo | `#595959` | `#ebebeb` | 5,88:1 |
| Aviso | `#b3261e` | `#f5f5f5` | 6,00:1 |

Y en «Wireframe» se dibujan «Principal · vacía», «Principal · con datos» y «Pesos»; en «Mockup», además, «Pesos · no suman 100», «con el aviso en rojo y “Aceptar” desactivado».

- a) El gris `#767676` tiene 4,17:1 con su fondo. ¿Por qué vale para el borde de los recuadros y no valdría para un texto normal? ¿Qué criterio de WCAG 2.2 se aplica a cada caso?
- b) ¿Por qué el botón desactivado lleva el borde **discontinuo**, además del gris?
- c) ¿Para qué sirven los tableros «Principal · vacía» y «Pesos · no suman 100»? ¿Qué tiene que decir «Principal · vacía»?

**Respuesta.**

- a) Porque a los bordes, los iconos y la marca del foco les basta **3:1** (criterio **1.4.11 Contraste no textual**), y 4,17:1 pasa de 3:1. Un texto normal necesita **4,5:1** (criterio **1.4.3 Contraste mínimo**), y 4,17:1 no llega.
- b) Para que el botón desactivado se distinga **sin depender del color** (criterio **1.4.1 Uso del color**): quien no aprecia bien la diferencia entre dos grises ve que el borde es distinto.
- c) Son **estados** de la pantalla, que también se diseñan: lo que se ve antes de que haya datos y lo que se ve cuando algo no vale. «Principal · vacía» dice «Aún no hay valoraciones» (y no enseña ceros) y tiene el botón de guardar desactivado. «Pesos · no suman 100» enseña el aviso de cuánto falta o sobra y «Aceptar» desactivado. Así, quien programe la semana 4 y la 5 ya sabe cómo tiene que verse cada caso.

([valora, semana 2](../proyectos/valora/guia.md#semana-2--el-diseño-wireframe-mockup-y-prototipo), [El color y la tipografía](apuntes-prototipos-y-auditoria.md#7-el-color-y-la-tipografía) y [Los estados de una pantalla](apuntes-prototipos-y-auditoria.md#9-los-estados-de-una-pantalla-vacío-cargando-y-error).)

**12.** De la [semana 6 de valora](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras), la mejora M1 de la prueba con usuarios («En la barra de herramientas solo hay iconos: no se sabe qué hace cada uno sin dejar el ratón encima»). En `ventana.py`, `self.accion_guardar` y `self.accion_pesos` son las dos `QAction` del menú, creadas así en `crear_acciones`:

```python
        self.accion_guardar = QAction(QIcon(":/iconos/guardar.png"), "&Guardar valoración", self)
        self.accion_pesos = QAction(QIcon(":/iconos/pesos.png"), "&Pesos…", self)
```

`self.addToolBar(titulo: str) -> QToolBar` añade a la ventana principal una barra de herramientas y la devuelve:

```python
    def crear_barra_herramientas(self):
        # Las mismas acciones que el menú: se eligen desde donde se quiera
        barra = self.addToolBar("Valoración")
        # Mejora de la prueba: el texto junto al icono, para reconocer cada botón sin adivinarlo
        barra.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
        barra.addAction(self.accion_guardar)
        barra.addAction(self.accion_pesos)
```

En una copia de la semana 6, ejecuta `python main.py` y mira la barra de herramientas. Después borra la línea `barra.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)`, vuelve a ejecutar `python main.py` y deja el ratón quieto encima de cada botón de la barra.

- a) ¿Qué se ve en la barra con la línea y sin ella? ¿Qué sale al dejar el ratón encima de cada botón sin la línea?
- b) ¿Qué heurística de Nielsen incumplía la barra antes de la mejora, y por qué el texto que sale al dejar el ratón encima no basta?
- c) ¿De dónde sale el texto que aparece junto a cada icono? ¿Por qué no hay que escribirlo en ningún otro sitio?

**Respuesta.**

- a) **Con la línea**, cada botón tiene su icono y, a su lado, su texto: «Guardar valoración» y «Pesos…». **Sin ella**, la barra solo tiene los dos iconos, cada uno en un botón pequeño, sin texto. Al dejar el ratón encima, sale el texto de la acción como ayuda: «Guardar valoración» y «Pesos», sin la `&` ni los puntos suspensivos.
- b) La 6, **reconocer mejor que recordar**: con solo iconos, hay que adivinar qué hace cada botón o acordarse de ello. La ayuda al pasar el ratón no basta porque hay que descubrirla botón a botón, esperando con el ratón quieto, y no se ve sin el ratón: con el texto a la vista, se reconoce cada orden de un vistazo.
- c) De la propia `QAction`: es el texto con que se creó, «&Guardar valoración» o «&Pesos…», el mismo que se ve en el menú *Valoración*. La barra y el menú enseñan las mismas acciones, así que el texto, el icono, el atajo y si están activas o no se definen una sola vez, en `crear_acciones`; `setToolButtonStyle` solo decide cómo se dibujan los botones de la barra.

([valora, semana 6](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras) y [UD1, apartado 6](apuntes.md#6-menús-barras-de-herramientas-y-atajos).)

**13.** De la [semana 6 de valora](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras), las mejoras M2 («“Guardar valoración” está desactivado y no dice por qué») y M3 («En T3 nadie sabe con qué pesos se ha calculado la nota global»). En `crear_controles`, de `ventana.py`, `self.boton_guardar` es un `QPushButton`:

```python
        self.boton_guardar.setEnabled(False)    # hasta que las tres categorías tienen nota
        # Mejora de la prueba: por qué está desactivado, al dejar el ratón encima
        self.boton_guardar.setToolTip("Se activa cuando las tres categorías tienen nota (Ctrl+S)")
```

En `resumir(valoras, pesos) -> Resumen`, de `modelo.py`, `valoras` es una lista de `Valora`; `pesos`, un `Pesos`, con el método `peso(categoria: str) -> int`; `CATEGORIAS` es la tupla `("docente", "materiales", "clases")`; `NOMBRES`, un diccionario de `str` a `str` (`"docente"` → `"Docente"`…); `total` es un `str`; `medias`, un diccionario de `str` a `str`; `formatear(numero: float | None) -> str` y `nota_global(valoras, pesos) -> float | None`:

```python
    texto_pesos = " · ".join(f"{NOMBRES[c]} {pesos.peso(c)} %" for c in CATEGORIAS)
    return Resumen(total, medias, formatear(nota_global(valoras, pesos)), texto_pesos)
```

Y en `actualizar_resumen`, de `ventana.py`, `resumen` es el `Resumen` que devuelve `resumir`, con el campo `pesos: str`, y `self.etiqueta_pesos` es un `QLabel`:

```python
        self.etiqueta_pesos.setText(f"Pesos: {resumen.pesos}")
```

- a) ¿Cuándo se ve el texto de `setToolTip`, si el botón está desactivado? ¿Qué explica, y por qué incluye `(Ctrl+S)`? ¿Qué heurística cumple?
- b) ¿Qué dice la etiqueta de los pesos al abrir valora? ¿Y después de aceptar 60, 20 y 20 en el diálogo de pesos? ¿Por qué cambia sola?
- c) ¿Por qué el texto de los pesos lo forma `resumir`, en el modelo, y la ventana solo lo copia en la etiqueta?

**Respuesta.**

- a) Al dejar el ratón encima del botón, también mientras está desactivado: Qt enseña la ayuda de un control desactivado. Explica la regla por la que está desactivado (que las tres categorías tengan nota), así que dice qué hacer para activarlo, y recuerda el atajo, `Ctrl+S`, para quien quiera guardar sin el ratón. Cumple la 10, **ayuda y documentación**. Además, Qt usa ese texto como descripción accesible del botón, y el lector de pantalla también lo lee.
- b) Al abrir, con los pesos de partida, «Pesos: Docente 40 % · Materiales 30 % · Clases 30 %». Después de aceptar 60, 20 y 20, «Pesos: Docente 60 % · Materiales 20 % · Clases 20 %». Cambia sola porque, al aceptar el diálogo, la ventana guarda los pesos nuevos y llama a `actualizar_resumen`, que vuelve a pedir el resumen a `resumir` con esos pesos y copia cada texto en su etiqueta. Así se ve con qué pesos se calcula la nota global (heurística 1, visibilidad del estado del sistema).
- c) Por la separación en **capas**: el modelo calcula y forma todos los textos del resumen, y la ventana solo los muestra. Así, el texto de los pesos sale de los mismos datos que la nota global, en el mismo sitio que los demás textos del resumen, y se puede comprobar sin abrir ninguna ventana. La ventana no repite ningún cálculo ni ningún formato.

([valora, semana 6](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras) y [UD1, apartado 2](apuntes.md#2-las-heurísticas-de-nielsen).)

## Cuestiones sobre los apuntes

Estas preguntas se responden con los [apuntes de la UD1](apuntes.md) y los de [prototipos y auditoría](apuntes-prototipos-y-auditoria.md), aplicados a lo hecho en las actividades y en valora.

**14.** Según el [apartado 1 de los apuntes](apuntes.md#1-usabilidad-accesibilidad-y-experiencia-de-usuario) y el [paso 1 de la A11](actividades/A11-heuristicas-de-nielsen.md#paso-1--las-mismas-tareas-en-las-dos-aplicaciones), la norma ISO 9241 (de la Organización Internacional de Normalización) mide la usabilidad con la **eficacia**, la **eficiencia** y la **satisfacción**. En la prueba de Biblio ([A14, paso 4](actividades/A14-prueba-con-usuarios.md#paso-4--la-prueba)), quien observa rellena esta tabla por persona, y al final pregunta «Del 1 (muy difícil) al 5 (muy fácil), ¿cómo de fácil te ha resultado?»:

| Tarea | ¿Lo consigue? (sí / con dudas / no) | Tiempo | Qué hace o dice, y dónde duda |
|---|---|---|---|

- a) ¿Qué mide cada una de las tres cosas de la ISO 9241, y con qué columna o pregunta de la prueba se recoge cada una?
- b) ¿Qué diferencia hay entre usabilidad y accesibilidad? Pon un ejemplo de cada una con el perfil U2 de valora (Iván, ciego, con NVDA) y con la tarea T1, valorar el módulo.

**Respuesta.**

- a) La **eficacia**, si se consigue lo que se quiere: la columna «¿Lo consigue?». La **eficiencia**, con cuánto esfuerzo (pasos, tiempo): la columna «Tiempo», y las dudas apuntadas en la última columna. La **satisfacción**, si resulta cómodo: la pregunta final del 1 al 5, y lo que dice la persona mientras la usa.
- b) La **usabilidad** es lo fácil que es usar la aplicación para conseguir algo; la **accesibilidad**, que la pueda usar **cualquier** persona, también con una discapacidad. Accesibilidad: que Iván pueda valorar con el teclado y que el lector de pantalla diga el nombre y la nota de cada campo; si no, no puede hacer T1 de ninguna forma. Usabilidad: que cualquiera, también Iván, haga T1 en poco tiempo y sin dudas, por ejemplo porque el botón de guardar dice por qué está desactivado.

([UD1, apartado 1](apuntes.md#1-usabilidad-accesibilidad-y-experiencia-de-usuario), [A11, paso 1](actividades/A11-heuristicas-de-nielsen.md#paso-1--las-mismas-tareas-en-las-dos-aplicaciones) y [A14, paso 4](actividades/A14-prueba-con-usuarios.md#paso-4--la-prueba).)

**15.** Según el [apartado 8 de los apuntes](apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22), cada criterio de WCAG 2.2 quita una barrera a un grupo de personas. Estos son los criterios que valora se compromete a comprobar en la [semana 2](../proyectos/valora/guia.md#semana-2--el-diseño-wireframe-mockup-y-prototipo):

| Criterio de WCAG 2.2 | Qué se comprobará en valora | Semana |
|---|---|---|
| 1.4.3 Contraste mínimo (AA) | Cada texto de la hoja de estilo con su fondo, 4,5:1 | 5 |
| 1.4.11 Contraste no textual (AA) | Los bordes y la marca del foco, 3:1 | 5 |
| 2.1.1 Teclado (A) | Valorar, guardar y cambiar los pesos sin ratón | 5 y 6 |
| 2.4.7 Foco visible (AA) | Siempre se ve qué control tiene el foco | 6 |
| 4.1.2 Nombre, función, valor (A) | Cada nota dice su nombre al lector de pantalla | 5 y 6 |
| 1.4.1 Uso del color (A) | El botón desactivado y el aviso se distinguen sin el color | 5 |

- a) Di a qué tipo de discapacidad (visual, auditiva, motriz o cognitiva) protege sobre todo cada criterio.
- b) ¿Por qué la T1 del guion de la [semana 6](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras) termina con «Hazlo sin usar el ratón»? ¿Qué criterios de la tabla se comprueban con ella?
- c) ¿Qué quiere decir que valora aspire al nivel AA, si en la tabla hay criterios de nivel A y de nivel AA?

**Respuesta.**

- a) **Visual:** 1.4.3 y 1.4.11 (baja visión), 4.1.2 (quien usa un lector de pantalla) y 1.4.1 (quien no distingue bien los colores). **Motriz:** 2.1.1 y 2.4.7 (quien no puede usar el ratón). Quien es ciego también necesita el teclado (2.1.1), porque no puede apuntar con el ratón.
- b) Porque así la prueba comprueba con una persona real que valorar se puede hacer entero con el teclado, como necesita, por ejemplo, el perfil U2. Con ella se comprueban el **2.1.1 Teclado** (se llega a las tres notas y al botón de guardar) y el **2.4.7 Foco visible** (se ve en cada momento dónde se está).
- c) Que valora cumple **todos** los criterios de nivel A y todos los de nivel AA: cumplir el AA incluye cumplir el A. Por eso la tabla mezcla los dos niveles.

([UD1, apartado 8](apuntes.md#8-tipos-de-discapacidad-y-criterios-de-wcag-22), [valora, semana 2](../proyectos/valora/guia.md#semana-2--el-diseño-wireframe-mockup-y-prototipo) y [semana 6](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras).)

**16.** Según [Del boceto al prototipo](apuntes-prototipos-y-auditoria.md#1-del-boceto-al-prototipo), una interfaz se diseña por fases: wireframe, mockup y prototipo. En la [semana 2 de valora](../proyectos/valora/guia.md#semana-2--el-diseño-wireframe-mockup-y-prototipo) se hacen las tres en Penpot, y en la [semana 6](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras) se prueba la aplicación ya programada. En la [A14, paso 2](actividades/A14-prueba-con-usuarios.md#paso-2--la-revisión-de-accesibilidad) se dice:

> En un prototipo de Penpot todavía no se puede probar el teclado ni el lector de pantalla, pero sí lo que se ve: el **contraste**, el **tamaño** de lo que se pulsa, que nada dependa **solo del color**, que haya **etiquetas** y que los **errores** se expliquen con palabras.

- a) ¿Qué tiene y qué no tiene cada una de las tres fases en el archivo `valora` de Penpot (las páginas «Wireframe» y «Mockup», y el prototipo)? ¿Para qué sirve cada una?
- b) ¿Por qué se diseña y se prueba el prototipo antes de programar?
- c) ¿Por qué la prueba de la semana 6 se hace con la aplicación y no con el prototipo, como en la A14? ¿Qué se puede comprobar ahora que antes no?

**Respuesta.**

- a) **Wireframe** (página «Wireframe»): la estructura, qué hay en cada pantalla y dónde, en gris, sin colores, fuentes ni imágenes; sirve para decidir la estructura. **Mockup** (página «Mockup»): los mismos tableros con su aspecto final, los colores de la paleta, y un estado más («Pesos · no suman 100»), pero sin funcionar; sirve para decidir el aspecto. **Prototipo**: el mockup con las pantallas enlazadas («Pesos» abre el diálogo, y «Aceptar» y «Cancelar» vuelven a la principal), que ya se puede usar en parte en el View mode; sirve para probar la navegación con personas.
- b) Porque cambiar un dibujo cuesta minutos y cambiar una aplicación programada, horas: cuanto antes se encuentra un problema, más barato es arreglarlo.
- c) Porque en la semana 6 valora ya está programada, y en la aplicación de verdad sí se puede probar lo que el prototipo no permite: el uso **con el teclado** (la T1 sin ratón), el **foco visible** y los **nombres** que oye quien usa un lector de pantalla (con FastPass de Accessibility Insights y con el Narrador). En el prototipo solo se podía revisar lo que se ve.

([Del boceto al prototipo](apuntes-prototipos-y-auditoria.md#1-del-boceto-al-prototipo), [A14, paso 2](actividades/A14-prueba-con-usuarios.md#paso-2--la-revisión-de-accesibilidad), [valora, semana 2](../proyectos/valora/guia.md#semana-2--el-diseño-wireframe-mockup-y-prototipo) y [semana 6](../proyectos/valora/guia.md#semana-6--la-prueba-con-usuarios-y-las-mejoras).)
