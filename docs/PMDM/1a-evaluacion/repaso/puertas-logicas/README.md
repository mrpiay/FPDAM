# PMDM · Repaso · Puertas lógicas

**Puertas lógicas** es una calculadora de puertas lógicas. Tiene dos entradas, A y B, que valen 0 o 1, y una puerta que se elige deslizando: AND, OR, NOT o XOR. Abajo muestra la operación con su resultado, por ejemplo «1 XOR 0 = 1».

La misma app está hecha dos veces, con los mismos archivos y los mismos pasos:

- en **Flutter**, con Dart;
- en **Android**, con Kotlin y Jetpack Compose.

En siete archivos reúne lo esencial de una app bien organizada:

- clases y `enum`;
- objetos que no cambian y se copian con un valor distinto;
- el estado de la pantalla;
- el ViewModel;
- cómo se conectan las capas, desde que se pulsa un panel hasta que cambia lo que se ve.

## Probar la app

[Abrir la app en el navegador](app/index.html): es la versión de Flutter compilada para web.

- Se pulsa A o B para cambiar entre 0 y 1.
- Se desliza el carrusel para elegir la puerta. También se puede arrastrar con el ratón.

## Flutter

| Documento | Qué incluye |
|---|---|
| [Práctica](flutter/practica.md) | Qué hace la app, sus capas y cómo se conectan, y los pasos para construirla desde cero |
| [Teoría](flutter/teoria.md) | Todo lo que aparece en la práctica, en orden: herramientas, Dart, widgets, estado y arquitectura |
| [puertas-logicas-flutter.zip](flutter/puertas-logicas-flutter.zip) | El proyecto terminado |

## Android

| Documento | Qué incluye |
|---|---|
| [Práctica](android/practica.md) | Qué hace la app, sus capas y cómo se conectan, y los pasos para construirla desde cero |
| [Teoría](android/teoria.md) | Todo lo que aparece en la práctica, en orden: herramientas, Kotlin, Compose, estado, Android y arquitectura |
| [puertas-logicas-android.zip](android/puertas-logicas-android.zip) | El proyecto terminado |

## Cómo se trabaja

1. Se prueba la app en el navegador.
2. Se lee la primera parte de la práctica: qué hace la app, sus capas y cómo se conectan.
3. Se construye la app siguiendo los pasos de la práctica, en orden.
4. Se consulta la teoría cuando la práctica enlaza a ella.

Las dos versiones se pueden hacer por separado. Al hacer las dos, cada pieza de una tiene su equivalente en la otra: `enum class` y `enum`, `copy` y `copyWith`, `HorizontalPager` y `PageView`, y `StateFlow` y `ChangeNotifier`.
