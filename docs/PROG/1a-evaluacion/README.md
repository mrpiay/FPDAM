# PROG · 1ª evaluación

Las unidades UD1 a UD4: los fundamentos de Java, el control de flujo y las excepciones, las funciones, y los arrays, las cadenas y las expresiones regulares. Suman el 33 % del módulo.

## Cómo se trabaja

- **Programas guiados.** Cada tema se aprende con programas pequeños, paso a paso, que se compilan y se prueban en cada paso («Comprueba que…»). Cuando un paso necesita una explicación, enlaza al apartado de los apuntes que la tiene: a los apuntes se llega desde los programas.
- **Proyectos.** Al terminar un bloque de temas, un proyecto más grande los combina, sin nada nuevo que explicar: lo que hace falta está en los programas guiados y en los apuntes. Son las actividades guiadas (**A**) que se califican.
- **Cuestionarios.** Uno por unidad (**C1** a **C4**), sobre sus apuntes y sus programas.
- **Exámenes.** Un examen parcial a mitad de la evaluación (**P1**, UD1 y UD2), otro al final (**P2**, UD3 y UD4) y el examen final (**F**), con todo.
- **Repaso.** Para cada examen parcial hay un **simulacro**, del mismo tamaño que el examen y con las respuestas debajo de cada pregunta, y el [banco de preguntas](repaso/banco-preguntas.md), con sus [soluciones](repaso/banco-preguntas-solucion.md), tiene más preguntas del mismo tipo para practicar; en el plan, junto a cada examen parcial, se enlazan su simulacro y las preguntas del banco que le corresponden.

## Cómo se califica

| Parte | Qué es | Peso |
|---|---|---|
| **P** · Exámenes parciales | Uno a mitad de la evaluación (**P1**, UD1 y UD2) y otro al final (**P2**, UD3 y UD4) | 40 % |
| **A** · Actividades guiadas | Los proyectos: **A1** `cafeteria` y **A2** `valora-java` | 20 % |
| **F** · Examen final | Toda la evaluación | 30 % |
| **R** · Autoevaluación | Una hoja de cálculo por estudiante con su nivel en cada tema, el tipo de fallo, los hábitos de estudio y qué mejorar. Se entrega la semana del examen final | 10 % |

- **Cada A** se califica una vez terminada:
  - la mitad es la **implementación**: cada una de las 12 comprobaciones de su lista final que sale bien suma por sí misma;
  - la otra mitad es la **comprensión**: 4 preguntas sobre su diseño, de 2,5 puntos cada una.
- **Los exámenes P y F** duran 1 hora y 30 minutos y tienen 25 preguntas de verdadero o falso y de unir pares, de 1 punto cada una. Con 20 puntos se obtiene un 10: la nota es puntos × 10 / 20 y no pasa de 10.
  - en verdadero o falso, un acierto suma 1, un fallo resta 0,5 y en blanco es 0;
  - en unir pares, cada par vale 0,25;
  - una pregunta nunca baja de 0.
- **Los cuestionarios (C)** son obligatorios, pero no tienen nota propia. Si falta alguno, la autoevaluación (R) es un 0.
- Para aprobar hace falta al menos un 4 en la media de los P, en la de las A y en el F. Si no se llega, la nota de la evaluación es, como mucho, un 4.
- Los C y la R se entregan en la tarea de Teams de cada uno. Las A no se entregan: cada una se califica en el ordenador de cada estudiante, al terminarla, con su lista final de comprobaciones y sus 4 preguntas.
- Los C se entregan al terminar la semana en que aparecen en el plan.
- La autoevaluación (R) se hace en esta plantilla: [`autoevaluacion.xlsx`](autoevaluacion.xlsx). Tiene un tema por cada apartado de los apuntes que aparece en la columna Temas del plan.

## Plan semanal

Las semanas van desde el principio del curso hasta el cierre de la evaluación. El mes es orientativo: sirve para comprobar que el plan va en plazo. PROG tiene 9 sesiones por semana.

| Semana | Mes | Unidad | Temas | Actividades | Cuestionario | Entregas y calificación | Examen |
|---|---|---|---|---|---|---|---|
| 1 | Septiembre | [UD1](UD1-fundamentos-de-java/README.md) | Cómo se organiza un programa en Java; Compilar y ejecutar | [Preparar el equipo: Ubuntu, WSL (*Windows Subsystem for Linux*), Java y VS Code](../../SI/1a-evaluacion/UD2-sistemas-operativos-instalacion/practicas/01-ubuntu-wsl-java-y-vscode.md) · [Paquetes, carpetas y compilación](UD1-fundamentos-de-java/programas/01-paquetes-y-compilacion.md) | — | — | — |
| 2 | Septiembre | [UD1](UD1-fundamentos-de-java/README.md) | Tipos, variables y constantes; Operadores y expresiones; Conversiones de tipo; Entrada y salida por consola; Métodos que ya vienen hechos: `Math` y `String` | [Tipos, operadores y consola](UD1-fundamentos-de-java/programas/02-tipos-operadores-y-consola.md) · [Conversiones y formatos](UD1-fundamentos-de-java/programas/03-conversiones-y-formatos.md) | [C1](cuestionarios/C1.md) | C1 | — |
| 3 | Septiembre | [UD2](UD2-control-de-flujo-y-excepciones/README.md) | Decidir: `if` y `switch` | [Decidir con `if` y `switch`](UD2-control-de-flujo-y-excepciones/programas/01-seleccion.md) | — | — | — |
| 4 | Septiembre-octubre | [UD2](UD2-control-de-flujo-y-excepciones/README.md) | Repetir: `while`, `do-while` y `for`; Saltar: `break`, `continue` y `return` | [Repetir: bucles y saltos](UD2-control-de-flujo-y-excepciones/programas/02-bucles-y-saltos.md) | — | — | — |
| 5 | Octubre | [UD2](UD2-control-de-flujo-y-excepciones/README.md) | Excepciones: `try-catch`; Probar un programa | [Excepciones y pruebas](UD2-control-de-flujo-y-excepciones/programas/03-excepciones-y-pruebas.md) | [C2](cuestionarios/C2.md) | C2 | — |
| 6 | Octubre | [UD1](UD1-fundamentos-de-java/README.md) y [UD2](UD2-control-de-flujo-y-excepciones/README.md) | Operadores y expresiones; Conversiones de tipo; Entrada y salida por consola; Decidir: `if` y `switch`; Repetir: `while`, `do-while` y `for`; Saltar: `break`, `continue` y `return`; Excepciones: `try-catch`; Probar un programa | **Proyecto 1** `cafeteria`: [pasos 1 a 6](proyectos/proyecto-1-menu-y-calculos/guia.md#paso-1--crear-el-proyecto-y-mostrar-la-carta) y [paso 7, probar](proyectos/proyecto-1-menu-y-calculos/guia.md#paso-7--probar-el-programa) | — | **A1** ([calificación](proyectos/proyecto-1-menu-y-calculos/guia.md#calificación)) | — |
| 7 | Octubre | [UD3](UD3-funciones/README.md) | Qué es una función (método); Parámetros y valor de retorno; Paso por valor y ámbito | [Métodos](UD3-funciones/programas/01-metodos.md) | — | — | **P1** (UD1 y UD2; [simulacro](repaso/simulacro-P1.md) y [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |
| 8 | Octubre | [UD3](UD3-funciones/README.md) | Sobrecarga y recursividad; Cómo se ejecuta una función recursiva | [Sobrecarga y recursividad](UD3-funciones/programas/02-sobrecarga-y-recursividad.md) | [C3](cuestionarios/C3.md) | C3 | — |
| 9 | Noviembre | [UD4](UD4-arrays-cadenas-y-regex/README.md) | Arrays; Matrices (arrays de dos dimensiones) | [Arrays: las ausencias de la semana](UD4-arrays-cadenas-y-regex/programas/01-arrays-ausencias.md) · [Matrices](UD4-arrays-cadenas-y-regex/programas/02-matrices.md) | — | — | — |
| 10 | Noviembre | [UD4](UD4-arrays-cadenas-y-regex/README.md) | Cadenas (`String`) y la clase `Character`; Datos en formato CSV (*Comma-Separated Values*); La clase `Arrays`: ordenar y buscar | [Cadenas y caracteres](UD4-arrays-cadenas-y-regex/programas/03-cadenas-y-caracteres.md) · [Ordenar y buscar](UD4-arrays-cadenas-y-regex/programas/04-ordenar-y-buscar.md) | — | — | — |
| 11 | Noviembre | [UD4](UD4-arrays-cadenas-y-regex/README.md) | Qué es una expresión regular; La sintaxis básica; Comprobar antes de usar y limpiar lo que se escribe; Matrices (arrays de dos dimensiones) | [Expresiones regulares](UD4-arrays-cadenas-y-regex/programas/05-expresiones-regulares.md) · **Proyecto 2** `valora-java`: [introducción y diseño](proyectos/proyecto-2-valora-java/guia.md#introducción), [paso 1, el proyecto y el menú](proyectos/proyecto-2-valora-java/guia.md#paso-1--crear-el-proyecto-y-el-menú) y [paso 2, una valoración](proyectos/proyecto-2-valora-java/guia.md#paso-2--una-valoración-con-la-entrada-validada) | [C4](cuestionarios/C4.md) | C4 | — |
| 12 | Noviembre | [UD3](UD3-funciones/README.md) y [UD4](UD4-arrays-cadenas-y-regex/README.md) | Entrada y salida por consola; Arrays; Matrices (arrays de dos dimensiones); Paso por valor y ámbito | **Proyecto 2** `valora-java`: [paso 3, el resumen](proyectos/proyecto-2-valora-java/guia.md#paso-3--el-resumen-notas-medias-y-estrellas), [paso 4, los pesos](proyectos/proyecto-2-valora-java/guia.md#paso-4--los-pesos-y-la-valoración-global) y [paso 5, la mejor valoración](proyectos/proyecto-2-valora-java/guia.md#paso-5--la-mejor-valoración) | — | — | — |
| 13 | Diciembre | [UD2](UD2-control-de-flujo-y-excepciones/README.md) y [UD3](UD3-funciones/README.md) | Paso por valor y ámbito; Probar un programa | **Proyecto 2** `valora-java`: [paso 6, valoraciones al azar](proyectos/proyecto-2-valora-java/guia.md#paso-6--valoraciones-al-azar) y [paso 7, probar](proyectos/proyecto-2-valora-java/guia.md#paso-7--probar-el-programa) | — | **A2** ([calificación](proyectos/proyecto-2-valora-java/guia.md#calificación)) | — |
| 14 | Diciembre | — | Repaso de UD1 a UD4 | — | — | — | **P2** (UD3 y UD4; [simulacro](repaso/simulacro-P2.md) y [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |
| 15 | Diciembre | — | Repaso de UD1 a UD4 | — | — | **R** ([autoevaluación](autoevaluacion.xlsx)) | **F** (UD1 a UD4; [banco de preguntas](repaso/banco-preguntas.md#qué-entra-en-cada-examen)) |

## Unidades

| Unidad | Peso en el módulo | Semanas |
|---|---|---|
| [UD1 · Fundamentos de Java](UD1-fundamentos-de-java/README.md) | 6 % | 1 y 2 |
| [UD2 · Control de flujo y excepciones](UD2-control-de-flujo-y-excepciones/README.md) | 10 % | 3 a 5 |
| [UD3 · Funciones](UD3-funciones/README.md) | 7 % | 7 y 8 |
| [UD4 · Arrays, cadenas y regex](UD4-arrays-cadenas-y-regex/README.md) | 10 % | 9 a 11 |

Los proyectos (semanas 6 y 11 a 13) y el repaso (semanas 14 y 15) juntan varias unidades.
