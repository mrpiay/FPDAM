# DI · A11 · Las heurísticas de Nielsen: evaluar dos aplicaciones

## Introducción

Una interfaz es buena cuando quien la usa consigue lo que quiere **sin explicaciones**, sin equivocarse y sin esfuerzo. Eso es la **usabilidad**, y se puede revisar con método: las **diez heurísticas de Nielsen** son diez reglas generales que, aplicadas una a una, sacan a la luz los problemas de una interfaz. Revisar así una aplicación se llama **evaluación heurística**.

En esta actividad se evalúan dos editores de texto gratuitos para Windows, que hacen lo mismo de forma muy distinta: el **Bloc de notas**, que viene con Windows, y **Notepad++**, que se descarga gratis. Se hacen las mismas tareas en los dos, se revisan con las diez heurísticas y se termina con una tabla de problemas, cada uno con su heurística y su gravedad.

El flujo, de principio a fin:

```text
las mismas tareas en las dos aplicaciones ──→ lo que se ha visto, tarea a tarea
        │
        └──las 10 heurísticas──→ qué cumple y qué incumple cada una
                  │
                  └──gravedad 0 a 4──→ la tabla de problemas, del más grave al menos grave
```

Son cuatro pasos: las tareas, las heurísticas, la tabla de problemas y la conclusión. Todo se escribe en un único archivo, `C:\dam\di\a11\evaluacion.md`.

## Paso 1 · Las mismas tareas en las dos aplicaciones

**Qué se consigue.** Las dos aplicaciones abiertas y usadas para lo mismo, con lo que ha pasado en cada tarea apuntado en `evaluacion.md`.

**Lo que hay que saber.**

- **Usabilidad** es lo fácil que es usar una aplicación para conseguir algo. La norma ISO 9241 (de la Organización Internacional de Normalización) la mide con tres cosas: **eficacia** (¿se consigue?), **eficiencia** (¿con cuánto esfuerzo: pasos, tiempo?) y **satisfacción** (¿resulta cómodo?). [UD1, apartado 1](../apuntes.md#1-usabilidad-accesibilidad-y-experiencia-de-usuario) y [apartado 4](../apuntes.md#4-estándares).
- La **interfaz de usuario** (UI, *user interface*) es lo que se ve y se toca; la **experiencia de usuario** (UX, *user experience*), todo lo que siente la persona al usarla.
- Para comparar dos aplicaciones, se hacen en las dos **las mismas tareas** y se apunta lo que se ve, no lo que se opina: «para reemplazar hay que entrar en un menú y no hay atajo a la vista», no «es incómodo».

**Qué hay que hacer.**

1. Descarga Notepad++ de [notepad-plus-plus.org](https://notepad-plus-plus.org/downloads/) (la última versión, el instalador de 64 bits) e instálalo con las opciones que trae.
2. Crea la carpeta `C:\dam\di\a11` y, dentro, el archivo `evaluacion.md` (con VS Code o con el propio Bloc de notas).
3. Haz estas seis tareas, primero en el **Bloc de notas** y después en **Notepad++**, y copia y rellena la tabla. En «Cómo se hace», los clics o teclas que han hecho falta; en «Qué se ha visto», lo que ha ayudado o ha estorbado.

   | Tarea | Aplicación | ¿Se consigue? | Cómo se hace | Qué se ha visto |
   |---|---|---|---|---|
   | T1 · Escribir dos líneas y guardarlas como `prueba.txt` en el Escritorio | Bloc de notas | | | |
   | T1 | Notepad++ | | | |
   | T2 · Cambiar todas las veces que sale una palabra por otra | Bloc de notas | | | |
   | T2 | Notepad++ | | | |
   | T3 · Deshacer el último cambio | Bloc de notas | | | |
   | T3 | Notepad++ | | | |
   | T4 · Hacer más grande la letra del texto | Bloc de notas | | | |
   | T4 | Notepad++ | | | |
   | T5 · Ir a la línea 2 sin usar el ratón | Bloc de notas | | | |
   | T5 | Notepad++ | | | |
   | T6 · Escribir algo más y cerrar la aplicación sin guardarlo | Bloc de notas | | | |
   | T6 | Notepad++ | | | |

**Comprueba que…** la tabla tiene las doce filas rellenas, cada «Cómo se hace» dice los clics o las teclas concretas (por ejemplo, «menú Editar → Reemplazar» o «`Ctrl + H`»), y cada «Qué se ha visto» describe algo que se ha visto en la pantalla.

## Paso 2 · Las diez heurísticas

**Qué se consigue.** Las dos aplicaciones revisadas con cada una de las diez heurísticas de Nielsen.

**Lo que hay que saber.**

- Las **diez heurísticas de Nielsen** son reglas generales para encontrar problemas de usabilidad. Cada una, con su idea y un ejemplo, en [UD1, apartado 2](../apuntes.md#2-las-heurísticas-de-nielsen):

  | Heurística | Pregunta que hay que hacerse |
  |---|---|
  | 1. Visibilidad del estado del sistema | ¿Dice siempre qué está pasando (guardado o no, en qué línea estoy)? |
  | 2. Relación con el mundo real | ¿Usa las palabras de quien la usa, no las de quien la programó? |
  | 3. Control y libertad | ¿Se puede deshacer, cancelar o salir de lo que se ha empezado? |
  | 4. Coherencia y estándares | ¿Los menús, los nombres y los atajos son los de siempre (`Ctrl + S`, `Ctrl + Z`)? |
  | 5. Prevención de errores | ¿Evita el error antes de que pase (pregunta antes de perder algo)? |
  | 6. Reconocer mejor que recordar | ¿Las opciones están a la vista, o hay que acordarse de ellas? |
  | 7. Flexibilidad y eficiencia de uso | ¿Hay atajos para quien la usa a menudo? |
  | 8. Diseño estético y minimalista | ¿Hay solo lo necesario, o sobran cosas que distraen? |
  | 9. Ayudar a reconocer y corregir errores | ¿Los mensajes de error dicen qué ha pasado y qué hacer? |
  | 10. Ayuda y documentación | ¿Hay ayuda fácil de encontrar (menú *Ayuda*, textos al pasar el ratón)? |

- Una misma cosa puede cumplir una heurística e incumplir otra: muchos botones a la vista ayudan a reconocer (6) y estorban al minimalismo (8). Se apuntan las dos.

**Qué hay que hacer.** Con lo visto en el paso 1, y volviendo a las aplicaciones cuando haga falta, copia y rellena esta tabla en `evaluacion.md`. En cada celda, algo concreto que **cumple** o **incumple** la heurística, empezando por «Cumple:» o «Incumple:».

| Heurística | Bloc de notas | Notepad++ |
|---|---|---|
| 1. Visibilidad del estado del sistema | | |
| 2. Relación con el mundo real | | |
| 3. Control y libertad | | |
| 4. Coherencia y estándares | | |
| 5. Prevención de errores | | |
| 6. Reconocer mejor que recordar | | |
| 7. Flexibilidad y eficiencia de uso | | |
| 8. Diseño estético y minimalista | | |
| 9. Ayudar a reconocer y corregir errores | | |
| 10. Ayuda y documentación | | |

**Comprueba que…** las veinte celdas están rellenas, cada una empieza por «Cumple:» o «Incumple:» y nombra algo que se puede señalar en la pantalla (un menú, un botón, un mensaje, un atajo), y ninguna dice solo «bien», «mal» o «regular».

## Paso 3 · La tabla de problemas

**Qué se consigue.** La lista de los problemas encontrados, cada uno con su heurística, su gravedad y una mejora, ordenada del más grave al menos grave.

**Lo que hay que saber.**

- Cada problema se describe con **qué pasa**, **dónde**, **qué heurística incumple**, **cómo de grave es** y **qué mejora** lo resolvería. [UD1, apartado 7](../apuntes.md#7-evaluar-la-usabilidad-y-la-accesibilidad).
- La **gravedad** se da con la escala de Nielsen, de 0 a 4, según la **frecuencia**, el **impacto** y la **persistencia** del problema: 1 solo estético, 2 menor, 3 grave, 4 catástrofe. [UD1, apartado 9](../apuntes.md#9-la-gravedad-de-un-problema-de-usabilidad).
- La mejora es un cambio concreto en la interfaz («un botón *Reemplazar* en la barra»), no un deseo («que sea más fácil»).

**Qué hay que hacer.** Pasa cada «Incumple:» del paso 2 a esta tabla, en `evaluacion.md`, y ordénala de mayor a menor gravedad:

| Nº | Problema | Aplicación | Dónde | Heurística | Gravedad (0–4) | Mejora |
|---|---|---|---|---|---|---|
| P1 | | | | | | |

**Comprueba que…** la tabla tiene al menos seis problemas, con al menos dos de cada aplicación; cada uno tiene una heurística (por su número y nombre), una gravedad entre 1 y 4 y una mejora que se podría dibujar; y las filas están ordenadas de mayor a menor gravedad.

## Paso 4 · La conclusión

**Qué se consigue.** Un párrafo que dice qué aplicación es más usable y para quién, justificado con las tablas.

**Lo que hay que saber.**

- La usabilidad depende de **quién** usa la aplicación: lo que ayuda a quien empieza (pocas opciones, todo a la vista) puede frenar a quien la usa a diario, que agradece atajos y opciones avanzadas. Por eso las heurísticas 7 (flexibilidad) y 8 (minimalismo) a menudo tiran en sentidos contrarios. [UD1, apartado 2](../apuntes.md#2-las-heurísticas-de-nielsen).
- Una conclusión se apoya en lo apuntado: el número del problema (P1, P2…) o la tarea (T1, T2…).

**Qué hay que hacer.** Escribe al final de `evaluacion.md` un apartado «Conclusión» con tres frases: qué aplicación recomendarías a una persona que solo quiere tomar notas rápidas, cuál a una que programa todos los días, y cuál es el problema más grave de cada una.

**Comprueba que…** cada una de las tres frases cita al menos una tarea (T1…T6) o un problema (P1…) de las tablas anteriores.

## Si algo falla

| Lo que pasa | Por qué | Qué hacer |
|---|---|---|
| Windows avisa de que Notepad++ puede ser peligroso al instalarlo | Es un programa descargado de internet | Descárgalo solo de [notepad-plus-plus.org](https://notepad-plus-plus.org/downloads/) y permite la instalación |
| Las celdas del paso 2 salen todas parecidas («Cumple: está bien») | Se ha opinado en lugar de describir | Vuelve a la aplicación y apunta qué se ve: el nombre del menú, el texto del mensaje, el atajo |
| No se sabe qué heurística poner a un problema | Muchos problemas tocan a varias | Pon la que más se ajusta a la pregunta de la tabla del paso 2; si son dos, las dos |
| Todas las gravedades salen 4 | Se valora lo molesto, no el impacto | Pregúntate si impide terminar la tarea (3 o 4) o solo la hace más lenta o fea (1 o 2) |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\di\a11\evaluacion.md` existe y tiene las tres tablas y la conclusión |
| 2 | La tabla de tareas tiene las seis tareas en las dos aplicaciones, con los clics o las teclas concretas |
| 3 | La tabla de heurísticas tiene las veinte celdas rellenas, cada una con «Cumple:» o «Incumple:» y algo que se ve en pantalla |
| 4 | La tabla de problemas tiene al menos seis, dos o más de cada aplicación, cada uno con heurística, gravedad (1 a 4) y mejora |
| 5 | La tabla de problemas está ordenada de mayor a menor gravedad |
| 6 | La conclusión cita tareas o problemas de las tablas |

## Hazlo tú

Da la heurística y la gravedad (0 a 4) de estos dos problemas, que no son de ninguna de las dos aplicaciones, y una mejora para cada uno:

1. Al cerrar un editor con cambios sin guardar, se cierra sin preguntar y se pierde lo escrito.
2. En la barra de herramientas hay un botón que solo tiene un icono, sin texto y sin ayuda al pasar el ratón.

<details>
<summary>Solución</summary>

| Problema | Heurística | Gravedad | Mejora |
|---|---|---|---|
| 1. Se pierde lo escrito al cerrar | 5. Prevención de errores (y 3. Control y libertad: no hay vuelta atrás) | 4: pasa a cualquiera, impide recuperar el trabajo y no tiene arreglo | Al cerrar, preguntar «¿Guardar los cambios de prueba.txt?» con «Guardar», «No guardar» y «Cancelar» |
| 2. Un botón con solo un icono | 6. Reconocer mejor que recordar y 10. Ayuda y documentación | 2: molesta y obliga a probar, pero no impide nada y se aprende | Un texto de ayuda (*tooltip*) con el nombre de la orden y su atajo, y la misma orden en un menú |

La gravedad sale de la frecuencia, el impacto y la persistencia ([UD1, apartado 9](../apuntes.md#9-la-gravedad-de-un-problema-de-usabilidad)): el primero es grave por el impacto; el segundo, leve porque se supera en cuanto se descubre qué hace el botón.

</details>

## Más práctica

Evalúa la **Calculadora** de Windows con las heurísticas 2 (relación con el mundo real), 4 (coherencia y estándares) y 7 (flexibilidad y eficiencia): haz una suma con el ratón y la misma suma solo con el teclado numérico, y apunta qué cumple o incumple cada heurística.

<details>
<summary>Solución</summary>

- **2. Relación con el mundo real:** cumple. Los botones están colocados como en una calculadora de bolsillo (los números del 7 al 9 arriba, la operación a la derecha, el igual abajo), así que se usa sin aprender nada nuevo.
- **4. Coherencia y estándares:** cumple. El teclado numérico escribe los números y las operaciones, e `Intro` da el resultado, como en cualquier calculadora y en una hoja de cálculo.
- **7. Flexibilidad y eficiencia:** cumple. Quien la usa a menudo hace la suma entera con el teclado, sin tocar el ratón; quien empieza, con el ratón.

Una buena respuesta dice, en cada heurística, qué se ha visto o hecho para afirmarlo (la colocación de los botones, la tecla que se ha pulsado), como en la tabla del paso 2.

</details>

## Para ampliar

- **Las diez heurísticas**, explicadas por su autor, en inglés: [10 Usability Heuristics for User Interface Design](https://www.nngroup.com/articles/ten-usability-heuristics/), de Nielsen Norman Group.
- **En el libro:** Síntesis, *Desarrollo de interfaces*, cap. 7, apartados 7.1 «Usabilidad» y 7.4.1 «Método por inspección. Evaluación heurística»; y McGraw-Hill, *Desarrollo de interfaces*, U1 «Introducción a las interfaces gráficas» (usabilidad y pautas de diseño).
