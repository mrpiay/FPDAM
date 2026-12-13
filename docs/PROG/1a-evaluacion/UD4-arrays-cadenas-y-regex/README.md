# PROG · UD4 · Arrays, cadenas y regex

Semanas 10 a 12 de la 1ª evaluación · 10 % del módulo.

Cómo se guardan muchos datos del mismo tipo (arrays y matrices), cómo se trabaja con texto (`String` y `Character`), cómo se ordena y se busca, y cómo se comprueba un formato y se limpia un texto con expresiones regulares.

## Qué se consigue

Los resultados de aprendizaje (RA) y los criterios de evaluación (CA) de la programación que trabaja esta unidad:

**RA6.** Escribe programas que manipulen información, para lo que selecciona y utiliza tipos avanzados de datos.

- **CA6.1** Se han escrito programas que utilicen matrices (arrays).
- **CA6.7** Se han utilizado expresiones regulares en la búsqueda de patrones en cadenas de texto.

## Dónde se trabaja

| Semana | Actividad | Qué se aprende | Criterios |
|---|---|---|---|
| 10 | [A41 · Arrays: las ausencias de la semana](actividades/A41-arrays-ausencias.md) | Un array de nombres y una matriz de `boolean` unidos por sus posiciones, en una clase de datos y otra de operaciones; el array no crece: copiarlo con `Arrays.copyOf` | CA6.1 |
| 10 | [A42 · Matrices: crear, recorrer y sumar](actividades/A42-matrices.md) | Una tabla de dos dimensiones: crearla, rellenarla con fórmulas, imprimirla y sumar una fila, una columna y la tabla entera | CA6.1 |
| 11 | [A43 · Cadenas y caracteres](actividades/A43-cadenas-y-caracteres.md) | Los métodos de `String` y de `Character`: recorrer un texto, contar, transformar y comparar; partir una línea CSV (*Comma-Separated Values*, valores separados por comas) con `split(";")` y generar notas al azar con `Random` y una semilla | CA6.1 |
| 11 | [A44 · Ordenar y buscar](actividades/A44-ordenar-y-buscar.md) | Ordenar un array a mano y con `Arrays.sort`, y buscar en él: búsqueda secuencial y binaria | CA6.1 |
| 12 | [A45 · Expresiones regulares: comprobar y limpiar](actividades/A45-expresiones-regulares.md) | Comprobar un formato con `matches` y cambiar trozos con `replaceAll`; buscar trozos con `Pattern` y `Matcher` y sacar sus partes con grupos; validar líneas campo a campo | CA6.7 |

## Apuntes

- [Apuntes de la UD4](apuntes.md): arrays, matrices, la clase `Arrays`, ordenar y buscar, cadenas, la clase `Character` y datos en formato CSV.
- [Apuntes de expresiones regulares](apuntes-expresiones-regulares.md): qué es una expresión regular, su sintaxis básica, `Pattern` y `Matcher`, y comprobar antes de usar y limpiar lo que se escribe.

## Después

- El [cuestionario C4](C4.md), al terminar la unidad, sobre sus actividades. Se entrega por Teams y cuenta en la nota de actividades.
- Cada semana, después de sus actividades, se añade al [proyecto valora](../proyectos/valora/guia.md) lo que permite hacer la unidad: las notas en una matriz (semana 10); la mejor valoración, valoraciones al azar, ordenar y exportar en CSV (11); e importar en CSV con expresiones regulares (12). En la semana 13 se prueba entero.
- La unidad entra en el examen parcial **P2**, junto con la UD3.
