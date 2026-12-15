# PROG · Proyectos no guiados · CSV notas

**Para descargar:** la [plantilla](01-csv-notas-plantilla.zip), la carpeta `csv-notas` con lo que ya está hecho: leer del teclado, escribir en la terminal y generar los datos.

## Introducción

**CSV notas** es un **proyecto no guiado**: aquí está lo que tiene que hacer el programa y cómo se comprueba, pero no los pasos. Sirve para practicar sin guía, como en la prueba práctica del examen final.

El programa carga las notas de una clase de 25 estudiantes en los tres trimestres, en formato CSV (*Comma-Separated Values*, valores separados por comas), y responde, con un menú, a preguntas sobre ellas: quién está en la lista, qué media tiene, quién es el mejor de cada trimestre y quién ha aprobado.

Está fuera del plan de la evaluación y no se califica. Se puede hacer al terminar la semana 12 del plan, con las funciones de la UD3 y los arrays, las cadenas y las expresiones regulares de la UD4 ya vistos.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas o por qué falla algo, no el programa entero. El objetivo es que el programa cumpla los requisitos y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Los datos

La plantilla trae `generarLineas(estudiantes, semilla)`, en `src/dam/notas/Notas.java`. Devuelve un array de `String`: la cabecera y una línea por estudiante, con los campos separados por `;`. `generarLineas(25, 2627)` empieza así:

```
nombre;t1;t2;t3
Nombre01;11;60;16
Nombre02;9;46;19
Nombre03;6;64;43
```

`t1`, `t2` y `t3` son las notas de los tres trimestres, de 0 a 100. Las notas son al azar, pero con la semilla `2627` salen las mismas en todos los ordenadores: por eso las pruebas de abajo tienen que dar exactamente lo que dicen.

## Los requisitos

| Nº | Requisito |
|---|---|
| R1 | Al arrancar, **carga los datos** de `generarLineas(25, 2627)`: los nombres en un array y las notas en una matriz, con una fila por estudiante y una columna por trimestre |
| R2 | Antes de cargarlas, **comprueba cada línea** con una expresión regular: `Nombre` y dos cifras, y tres notas de 1 a 3 cifras, separado todo por `;`. Si alguna no vale, dice cuál es y cuántas hay, y termina sin cargar nada |
| R3 | Muestra un **menú** que se repite hasta elegir 0. Si la opción no existe, avisa |
| R4 | **Opción 1:** pide un nombre y dice si está en la lista y en qué posición. La primera posición es la 0 |
| R5 | **Opción 2:** pide un nombre y muestra sus tres notas y su media, con un decimal |
| R6 | **Opción 3:** pide un trimestre y dice quién tiene la mejor nota en él. Si el trimestre no existe, avisa |
| R7 | **Opción 4:** muestra el mejor de cada trimestre y quién tiene la mejor media del curso |
| R8 | **Opción 5:** pide un trimestre y muestra quién tiene 50 o más en él y cuántos son. Si el trimestre no existe, avisa |
| R9 | En las opciones 1 y 2, entiende el nombre **aunque se escriba de otra forma**: «nombre 7», «NOMBRE07» o « Nombre07 » son `Nombre07`. Si lo escrito no tiene forma de nombre, avisa y no busca |
| R10 | Si se pide un número y se escribe otra cosa, avisa y **vuelve a preguntar**, sin romperse |
| R11 | **Un método para cada cosa:** los que buscan o calculan van en `Notas` y devuelven el resultado, sin escribir nada; los que preguntan y escriben van en `Principal`, uno por opción del menú |

Al arrancar, tiene que salir esto:

```
=== CSV notas ===
Estudiantes: 25

1. ¿Está en la lista?
2. Notas de un estudiante
3. Mejor de un trimestre
4. Mejores de cada trimestre y del curso
5. Aprobados de un trimestre
0. Salir
Opción:
```

## Con qué se empieza

| Archivo | Qué trae |
|---|---|
| `src/dam/Auxiliar.java` | `print`, `getInt` y `getString`. `getInt` se rompe si lo escrito no es un número: hay que mejorarlo (R10) |
| `src/dam/notas/Notas.java` | `generarLineas`. Aquí van los métodos que buscan y calculan |
| `src/dam/Principal.java` | El `main`, que llama a `actividad()`, donde va el programa |

La plantilla se descomprime en `~/dam/prog`. `<tu-usuario>` es el nombre de tu carpeta en `C:\Users`, sin `<` ni `>`:

```bash
cd ~/dam/prog
unzip /mnt/c/Users/<tu-usuario>/Downloads/01-csv-notas-plantilla.zip
cd ~/dam/prog/csv-notas
code .
```

Se compila y se ejecuta desde la carpeta `csv-notas`:

```bash
javac -d bin src/dam/*.java src/dam/notas/*.java
java -cp bin dam.Principal
```

## Dónde repasar

| Para | Apuntes |
|---|---|
| Repartir el programa en métodos (R11) | [UD3, apartado 1](../UD3-funciones/apuntes.md#1-qué-es-una-función-método) y [apartado 2](../UD3-funciones/apuntes.md#2-parámetros-y-valor-de-retorno) |
| Partir una línea y convertir sus campos (R1) | [UD4, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes.md#4-cadenas-string) y [apartado 5](../UD4-arrays-cadenas-y-regex/apuntes.md#5-datos-en-formato-csv) |
| Recorrer la matriz por filas o por columnas (R5 a R8) | [UD4, apartado 2](../UD4-arrays-cadenas-y-regex/apuntes.md#2-matrices-arrays-de-dos-dimensiones) |
| Comprobar y limpiar textos (R2 y R9) | [Expresiones regulares, apartado 4](../UD4-arrays-cadenas-y-regex/apuntes-expresiones-regulares.md#4-comprobar-antes-de-usar-y-limpiar-lo-que-se-escribe) |
| El menú (R3) | [UD2, apartado 2](../UD2-control-de-flujo-y-excepciones/apuntes.md#2-repetir-while-do-while-y-for) |
| Leer un número hasta que sea válido (R10) | [UD2, «Leer un número hasta que sea válido»](../UD2-control-de-flujo-y-excepciones/apuntes.md#leer-un-número-hasta-que-sea-válido) |

<details>
<summary>Pista: los métodos de <code>Notas</code></summary>

Es un reparto posible, con sus firmas:

| Método | Qué devuelve |
|---|---|
| `boolean lineaValida(String linea)` | Si la línea tiene el formato correcto |
| `String[] cargarNombres(String[] lineas)` | Los nombres, sin la cabecera |
| `int[][] cargarNotas(String[] lineas)` | Las notas, en el mismo orden que los nombres |
| `String normalizarNombre(String texto)` | El nombre escrito como en la lista, o `""` si no tiene forma de nombre |
| `int buscarPosNombre(String[] nombres, String nombre)` | La posición del nombre, o `-1` si no está |
| `double mediaDadasNotas(int[] notas)` | La media de una fila |
| `int mejorDelTrimestre(int[][] notas, int trimestre)` | La posición de quien tiene la mejor nota de la columna |
| `int mejorDelCurso(int[][] notas)` | La posición de quien tiene la mejor media |

</details>

## Cómo se comprueba

Se pasan todas las pruebas, una detrás de otra y sin cerrar el programa. Después de cada una vuelve a salir el menú. Según el idioma del sistema, los decimales pueden salir con coma (`70,7`): las dos formas están bien.

| Requisito | Opción | Se escribe | Tiene que salir |
|---|---|---|---|
| R4 | `1` | `Nombre07` | `Nombre07 está en la posición 6` |
| R9 | `1` | `nombre 7` | `Nombre07 está en la posición 6` |
| R4 | `1` | `nombre 99` | `Nombre99 no está en la lista` |
| R9 | `1` | `Pepe` | `Escribe un nombre como Nombre07` |
| R5 | `2` | `Nombre22` | `Nombre22:[76, 49, 87] media 70.7` |
| R9 | `2` | `NOMBRE07` | `Nombre07:[25, 24, 95] media 48.0` |
| R6 | `3` | `2` | `Trimestre 2: Nombre06 (98)` |
| R6 | `3` | `5` | `No hay trimestre 5` |
| R7 | `4` | | `Trimestre 1: Nombre14 (97)`, `Trimestre 2: Nombre06 (98)`, `Trimestre 3: Nombre07 (95)` y `Curso: Nombre22 (media 70.7)`, cada una en su línea |
| R8 | `5` | `1` | Once nombres con su nota, de `Nombre06 (64)` a `Nombre23 (95)`, y `Aprobados: 11 de 25` |
| R8 | `5` | `3` | Catorce nombres con su nota y `Aprobados: 14 de 25` |
| R8 | `5` | `7` | `No hay trimestre 7` |
| R10 | `3` | `x` y después `2` | `Eso no es un número. Prueba otra vez:` y después `Trimestre 2: Nombre06 (98)` |
| R10 | `hola` | | `Eso no es un número. Prueba otra vez:` |
| R3 | `9` | | `Opción no válida` |
| R3 | `0` | | `Hasta luego` y termina |

Para probar R2 se estropea una línea a propósito: justo después de generar los datos se añade `lineas[3] = "Nombre03;8a;50;20";` (con el nombre que tenga el array en el programa). Tiene que salir esto, y el programa termina sin romperse:

```
=== CSV notas ===
Línea no válida: Nombre03;8a;50;20
Líneas no válidas: 1. Corrige el CSV antes de seguir
```

Después se borra esa línea de prueba.

## La solución

La [solución](01-csv-notas-solucion.md) resuelve el proyecto paso a paso, con una tabla que dice qué paso corresponde a cada requisito, y trae el programa terminado. Se mira **después** de intentarlo.

Con el programa terminado, su apartado [Más práctica](01-csv-notas-solucion.md#más-práctica) propone siete ampliaciones, cada una con lo que debe salir y su solución en un desplegable.
