# PMDM · Otros proyectos guiados · Puertas lógicas

**Puertas lógicas** es una calculadora de puertas lógicas. Tiene dos entradas, A y B, que valen 0 o 1, y una puerta que se elige deslizando: AND, OR, NOT o XOR. Abajo muestra la salida, 0 o 1, encendida o apagada, como un LED.

## Probar la app

[Abrir la app en el navegador](app/index.html): es la versión de Flutter compilada para web.

- Se pulsa A o B para cambiar entre 0 y 1.
- Se deslizan los nombres de las puertas para elegir una: cuenta la que queda en el marco del centro. También se pueden arrastrar con el ratón.

## Cómo es el proyecto

Está fuera del plan de la evaluación y no se califica: es para practicar más. La versión de Android se puede hacer al terminar la semana 3 del plan, con el estado y el ViewModel ya vistos; la de Flutter, al terminar la semana 6, con la actividad A28 ya hecha. Hace falta lo mismo que para las miniapps: Flutter, VS Code, Android Studio y el emulador, instalados como en el [paso 1 de A11 · `hola`](../../UD1-tecnologias-y-entornos/actividades/A11-hola.md#paso-1--android-studio-y-el-emulador) (Android Studio y el emulador) y en el [paso 1 de A28 · Flutter](../../UD2-aplicaciones-e-interfaces/actividades/A28-flutter.md#paso-1--flutter-y-vs-code) (Flutter y VS Code). Algunas piezas no salen en las miniapps (por ejemplo, `ChangeNotifier` y `PageView` en Flutter): la teoría de cada versión las explica.

La misma app está hecha dos veces, con los mismos archivos y los mismos pasos:

- en **Flutter**, con Dart;
- en **Android**, con Kotlin y Jetpack Compose.

En siete archivos reúne lo esencial de una app bien organizada:

- clases y `enum`;
- objetos que no cambian y se copian con un valor distinto;
- el estado de la pantalla;
- el ViewModel;
- cómo se conectan las capas, desde que se pulsa un panel hasta que cambia lo que se ve.

## Flutter

| Documento | Qué incluye |
|---|---|
| [Práctica](flutter/practica.md) | Qué hace la app, sus capas y cómo se conectan, y los pasos para construirla desde cero |
| [Teoría](flutter/teoria.md) | Todo lo que aparece en la práctica, en orden: herramientas, Dart, widgets, estado y arquitectura |
| [puertas-logicas-flutter-inicial.zip](flutter/puertas-logicas-flutter-inicial.zip) | El proyecto con todos sus archivos y las firmas de cada pieza, sin el código de dentro: cada hueco lleva el paso de la práctica que lo rellena |
| [puertas-logicas-flutter-final.zip](flutter/puertas-logicas-flutter-final.zip) | El proyecto terminado |

## Android

| Documento | Qué incluye |
|---|---|
| [Práctica](android/practica.md) | Qué hace la app, sus capas y cómo se conectan, y los pasos para construirla desde cero |
| [Teoría](android/teoria.md) | Todo lo que aparece en la práctica, en orden: herramientas, Kotlin, Compose, estado, Android y arquitectura |
| [puertas-logicas-android-inicial.zip](android/puertas-logicas-android-inicial.zip) | El proyecto con todos sus archivos y las firmas de cada pieza, sin el código de dentro: cada hueco lleva el paso de la práctica que lo rellena |
| [puertas-logicas-android-final.zip](android/puertas-logicas-android-final.zip) | El proyecto terminado |

## Cómo se trabaja

1. Se prueba la app en el navegador.
2. Se lee la primera parte de la práctica: qué hace la app, sus capas y cómo se conectan.
3. Se construye la app siguiendo los pasos de la práctica, en orden.
4. Se consulta la teoría cuando la práctica enlaza a ella.

Las dos versiones se pueden hacer por separado. Al hacer las dos, cada pieza de una tiene su equivalente en la otra: `enum class` y `enum`, `copy` y `copyWith`, `HorizontalPager` y `PageView`, y `StateFlow` y `ChangeNotifier`.
