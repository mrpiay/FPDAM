# PMDM · A12 · Tecnologías móviles: `dispositivo`

**Para descargar:** el [proyecto `dispositivo`](A12-tecnologias-moviles.zip), terminado, con la carpeta `dispositivo`. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`dispositivo`** es una app de una pantalla que dice cómo es el dispositivo donde se ejecuta: si es un móvil o una tableta, el tamaño de su pantalla, su densidad, su versión de Android y su memoria RAM. La app ya está hecha: en esta actividad no se escribe código. Lo que se hace es crear **emuladores con perfiles distintos** y ejecutar en cada uno **la misma app**, para ver qué cambia de un dispositivo a otro.

El concepto es uno: un dispositivo móvil se describe por unas pocas **características** (pantalla, densidad, versión de Android, memoria), y una app tiene que funcionar en todas las combinaciones. Al final queda una **tabla comparativa** de los tres emuladores, rellenada con lo que muestra la app.

Se da por hecho el flujo de trabajo de [`hola`](A11-hola.md): abrir un proyecto, ejecutarlo en el emulador y leer los errores. Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emuladores Pixel 9 y Pixel Tablet con Android 17 (API 37), y Small Phone con Android 11 (API 30)
```

### El flujo

Con cada emulador se repite esto, en este orden:

1. **Se crea el AVD** en el *Device Manager*: un perfil de hardware (la pantalla), una imagen del sistema (la versión de Android) y unos ajustes (la RAM).
2. **Se arranca** y se elige en la lista de dispositivos de Android Studio.
3. **Se ejecuta `dispositivo`** con ▶: la misma app se instala en ese emulador.
4. **La app pregunta al sistema** cómo es el dispositivo y lo muestra.
5. **Se anota** lo que muestra en la tabla comparativa.

```
crear el AVD ──► arrancarlo ──► ▶ dispositivo ──► la app lee la pantalla, la API y la RAM ──► una fila de la tabla
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Abrir `dispositivo` y ejecutarlo en el Pixel 9

**Qué se consigue.** `dispositivo` funcionando en el Pixel 9 de la A11, y la primera fila de la tabla comparativa.

**Lo que hay que saber.**

- Un móvil tiene una pantalla con una **resolución** (píxeles) y una **densidad** (píxeles por pulgada, dpi). Compose mide en **dp**, que miden lo mismo a la vista en cualquier pantalla: `dp = px × 160 / dpi` ([apartado 7](../apuntes.md#7-perfiles-de-dispositivo-y-emuladores)).
- El **ancho más pequeño** es el lado corto de la pantalla, en dp. Con 600 dp o más, Android lo trata como una tableta ([apartado 6](../apuntes.md#6-los-dispositivos-móviles)).
- Cada versión de Android tiene un **nivel de API**: Android 17 es la API 37 ([apartado 12](../apuntes.md#12-los-niveles-de-api)).
- La app saca cada dato de una pregunta al sistema:

| Lo que muestra | De dónde sale, en `MainActivity.kt` |
|---|---|
| Móvil o Tableta | `Tipo`: `if (anchoMinimoDp >= 600) "Tableta" else "Móvil"` |
| Pantalla, en dp | `LocalConfiguration.current`: `screenWidthDp` y `screenHeightDp` |
| Ancho más pequeño | `smallestScreenWidthDp` |
| Densidad | `densityDpi` |
| Android y su API | `Build.VERSION.RELEASE` y `Build.VERSION.SDK_INT` |
| RAM | `leerRamGb`: se lo pregunta a `ActivityManager`, el servicio de Android que conoce la memoria |

**Qué hay que hacer.**

1. Descomprime el zip en `C:\dam\pmdm`, de forma que quede `C:\dam\pmdm\dispositivo`.
2. En Android Studio, *File > Open* → `C:\dam\pmdm\dispositivo` → **OK**. Si pregunta si confías en el proyecto, **Trust Project**. Espera a que termine el *Gradle sync*.
3. Abre `MainActivity.kt` y localiza las piezas de la tabla de arriba: `PantallaDispositivo` llama a `Tipo` y a `Dato`, una vez por línea.
4. Elige el **Pixel 9** y pulsa ▶.
5. Copia la tabla comparativa en un documento tuyo y rellena la fila del Pixel 9 con lo que muestra la app.

| Emulador | Tipo | Pantalla (dp) | Ancho más pequeño (dp) | Densidad (dpi) | Android (API) | RAM (GB) |
|---|---|---|---|---|---|---|
| Pixel 9 |  |  |  |  |  |  |
| Small Phone |  |  |  |  |  |  |
| Pixel Tablet |  |  |  |  |  |  |

**Comprueba que…** la app dice **Móvil**, **Ancho más pequeño: 411 dp** (1080 px × 160 / 420 dpi), **Densidad: 420 dpi**, **API 37** y una RAM de un poco menos de 2 GB (una parte la reserva el sistema).

**Si falla…** Si Android Studio no reconoce el proyecto, se abrió la carpeta de dentro o la de fuera: tiene que ser la que contiene `settings.gradle.kts`.

---

## Paso 2 · Un móvil pequeño y antiguo: Small Phone con la API 30

**Qué se consigue.** Un segundo emulador, con una pantalla más pequeña y menos densa y una versión de Android más antigua, y la segunda fila de la tabla.

**Lo que hay que saber.**

- Un AVD tiene tres partes: el **perfil de hardware** (la pantalla), la **imagen del sistema** (la versión de Android) y los **ajustes** (la RAM, entre otros) ([apartado 7](../apuntes.md#7-perfiles-de-dispositivo-y-emuladores)).
- **Small Phone** es un perfil genérico: 720 × 1280 px a 320 dpi (xhdpi).
- Android 11 es la API 30. La app se puede instalar porque su `minSdk` es 24: funciona desde Android 7.0. Esta mezcla de versiones a la vez es la **fragmentación** de Android ([apartado 6](../apuntes.md#6-los-dispositivos-móviles)).
- La imagen del sistema de cada versión se descarga una vez: ocupa más de 1 GB.

**Qué hay que hacer.**

1. *View > Tool Windows > Device Manager* → **+** → **Create Virtual Device**.
2. En la lista de perfiles, **Phone** → **Small Phone** → **Next**.
3. En **Name**, escribe `Small Phone API 30`. En **API**, elige **API 30 («R»; Android 11.0)**, y en la lista de imágenes, la de **Google APIs** con el icono de descarga: púlsalo y espera.
4. En la pestaña **Additional settings**, en **RAM**, escribe `2048` MB. **Finish**.
5. Pulsa ▶ junto a `Small Phone API 30` y espera a la pantalla de inicio.
6. En Android Studio, elige `Small Phone API 30` en la lista de dispositivos y pulsa ▶.
7. Rellena su fila de la tabla.

**Comprueba que…** la app dice **Móvil**, **Ancho más pequeño: 360 dp** (720 × 160 / 320), **Densidad: 320 dpi**, **Android 11 (API 30)** y una RAM de un poco menos de 2 GB. Las letras se ven del mismo tamaño que en el Pixel 9, aunque la pantalla tiene menos píxeles: los tamaños de Compose van en dp y sp, no en píxeles.

**Si falla…** Si el emulador va muy lento, cierra el Pixel 9: cada emulador en marcha usa su propia RAM del ordenador.

---

## Paso 3 · Una tableta con más memoria: Pixel Tablet

**Qué se consigue.** Un tercer emulador, una tableta con 4 GB de RAM, y la última fila de la tabla.

**Lo que hay que saber.**

- **Pixel Tablet** tiene 2560 × 1600 px a 320 dpi. Su lado corto mide 1600 × 160 / 320 = 800 dp: más de 600, así que Android la trata como una tableta ([apartado 7](../apuntes.md#7-perfiles-de-dispositivo-y-emuladores)).
- La RAM de un emulador se elige al crearlo: es la memoria que verá la app, y la que toma prestada del ordenador.
- La imagen de Android 17 ya está descargada desde la A11.

**Qué hay que hacer.**

1. *Device Manager* → **+** → **Create Virtual Device** → **Tablet** → **Pixel Tablet** → **Next**.
2. En **Name**, escribe `Pixel Tablet API 37`. En **API**, elige la misma que la del Pixel 9 (**API 37**).
3. En **Additional settings**, en **RAM**, escribe `4096` MB. **Finish**.
4. Para el Small Phone (botón ■ del *Device Manager*), arranca la Pixel Tablet, elígela en la lista de dispositivos y pulsa ▶.
5. Rellena su fila de la tabla.

**Comprueba que…** la app dice **Tableta**, **Ancho más pequeño: 800 dp**, **Densidad: 320 dpi**, **API 37** y una RAM de un poco menos de 4 GB.

---

## Paso 4 · Girar el dispositivo

**Qué se consigue.** Ver qué datos cambian al girar el dispositivo y cuáles no.

**Lo que hay que saber.**

- Al girar, el ancho y el alto de la pantalla se intercambian; el **ancho más pequeño** sigue igual, y por eso es el que decide si es móvil o tableta ([apartado 7](../apuntes.md#7-perfiles-de-dispositivo-y-emuladores)).
- Al girar, Android vuelve a crear la pantalla, y la app vuelve a leer los datos ([apartado 11](../apuntes.md#11-el-ciclo-de-vida-de-una-actividad)).

**Qué hay que hacer.**

1. Con `dispositivo` abierta en la Pixel Tablet, apunta la línea **Pantalla**.
2. Gira el emulador con uno de los botones de girar de su barra lateral. Si la pantalla no gira, desliza desde arriba y activa **Auto-rotate** en los ajustes rápidos.
3. Apunta otra vez la línea **Pantalla** y la de **Ancho más pequeño**.

**Comprueba que…** los dos números de **Pantalla** se han intercambiado (el ancho pasa a ser el alto), y **Ancho más pequeño** sigue en 800 dp y el tipo sigue siendo **Tableta**.

---

## Paso 5 · ¿Nativa o multiplataforma?

**Qué se consigue.** Saber qué hace de `dispositivo` una app nativa de Android y qué haría falta para tenerla en un iPhone.

**Lo que hay que saber.**

- Una app **nativa** se escribe para un sistema con sus herramientas: en Android, Kotlin y Compose, y puede usar directamente todo lo que ofrece el sistema ([apartado 1](../apuntes.md#1-nativo-y-multiplataforma)).
- Los dos sistemas que quedan son **Android** e **iOS**, cada uno con su lenguaje, su entorno de desarrollo y su tienda ([apartado 6](../apuntes.md#6-los-dispositivos-móviles)).
- Una app **multiplataforma** (Flutter, Kotlin Multiplatform) se escribe una vez para los dos; una **web** (PWA) funciona en el navegador y llega a menos partes del dispositivo.

**Qué hay que hacer.**

1. En `MainActivity.kt`, busca las líneas que usan clases de Android para preguntar algo al sistema: `Build.VERSION`, `ActivityManager` y `LocalConfiguration`.
2. Copia esta tabla en tu documento y complétala.

| Pregunta | Respuesta |
|---|---|
| ¿En qué lenguaje está escrita `dispositivo`? |  |
| ¿Qué tres clases de Android usa para conocer el dispositivo? |  |
| ¿En qué sistemas funciona tal como está? |  |
| ¿Qué haría falta para tenerla en un iPhone, como app nativa? |  |
| ¿Y para tenerla en Android y en iPhone con un solo código? |  |

3. Compara tus respuestas con las del desplegable.

<details>
<summary>Respuestas</summary>

| Pregunta | Respuesta |
|---|---|
| ¿En qué lenguaje está escrita `dispositivo`? | Kotlin, con la interfaz en Jetpack Compose |
| ¿Qué tres clases de Android usa para conocer el dispositivo? | `Build` (la versión y la API), `ActivityManager` (la RAM) y la configuración de la pantalla (`LocalConfiguration`) |
| ¿En qué sistemas funciona tal como está? | Solo en Android, desde la API 24 (su `minSdk`) |
| ¿Qué haría falta para tenerla en un iPhone, como app nativa? | Escribirla otra vez, en Swift con SwiftUI, en Xcode y en un Mac, con las clases de iOS que dan esos mismos datos |
| ¿Y para tenerla en Android y en iPhone con un solo código? | Hacerla multiplataforma, por ejemplo con Flutter o con Kotlin Multiplatform, que llegan a esos datos a través de su propia biblioteca o de un trozo nativo para cada sistema |

</details>

**Comprueba que…** tus respuestas dicen lo mismo que las del desplegable, aunque con otras palabras.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Android Studio no reconoce el proyecto al abrirlo | Abre la carpeta que contiene `settings.gradle.kts`: `C:\dam\pmdm\dispositivo` (paso 1) |
| No aparece la imagen de la API 30 | En **API**, elige la API 30; la imagen sale con el icono de descarga hasta que se descarga (paso 2) |
| El emulador nuevo va muy lento o no arranca | Para los demás emuladores: cada uno usa su propia RAM del ordenador |
| La app sale en un emulador distinto del que quieres | En la lista de dispositivos de arriba a la derecha, elige el emulador antes de pulsar ▶ |
| La RAM sale un poco por debajo de la configurada | Es lo normal: una parte la reserva el sistema |
| La pantalla no gira | Activa **Auto-rotate** en los ajustes rápidos del emulador (paso 4) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `dispositivo` abre y funciona en el Pixel 9: Móvil, 411 dp, 420 dpi, API 37 (paso 1) |  |
| El AVD `Small Phone API 30` existe, con 2048 MB de RAM, y la app dice 360 dp, 320 dpi, API 30 (paso 2) |  |
| El AVD `Pixel Tablet API 37` existe, con 4096 MB de RAM, y la app dice Tableta y 800 dp (paso 3) |  |
| La tabla comparativa tiene las tres filas rellenas |  |
| Al girar, la pantalla intercambia ancho y alto, y el ancho más pequeño no cambia (paso 4) |  |
| La tabla de nativa o multiplataforma está completa (paso 5) |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido la tabla. Se hace **sin copiar**; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Sin crear el emulador, calcula qué diría `dispositivo` en el perfil **Medium Phone**, de 1080 × 2400 px a 420 dpi: su **ancho más pequeño** y su **tipo**. Después, crea el AVD con la API 37, ejecuta la app y comprueba tu cálculo.

**Pista.** El ancho más pequeño sale del lado corto de la pantalla: `dp = px × 160 / dpi`.

**Debe salir** en la app: el ancho más pequeño que has calculado y el tipo.

<details>
<summary>Solución</summary>

- El lado corto son 1080 px: 1080 × 160 / 420 = 411,4, que en la app sale como **411 dp**, sin decimales.
- 411 es menos de 600: **Móvil**.
- Tiene el mismo ancho en dp que el Pixel 9, aunque su pantalla es algo más corta (2400 px frente a 2424): las dos tienen 1080 px de ancho a 420 dpi.

</details>

---

## Más práctica

Tres experimentos sobre las limitaciones de un móvil, con los emuladores ya creados. Primero se hacen y se explica lo que pasa; la explicación está en el desplegable.

### 1. La batería

Con el Pixel 9 en marcha, abre los controles extendidos del emulador (**⋯** en su barra lateral) → **Battery**. Pon el nivel de carga en 10 % y el estado en **Discharging** (descargando). Mira la barra de estado del emulador.

<details>
<summary>Explicación</summary>

El icono de la batería baja, y Android avisa de que queda poca y propone el ahorro de batería. Con el ahorro activado, el sistema limita lo que las apps hacen en segundo plano: una app tiene que funcionar bien aunque el sistema le quite trabajo para ahorrar.

</details>

### 2. Sin red

En los ajustes rápidos del emulador (desliza desde arriba), activa el **Modo avión**. ¿Cambia algo en `dispositivo`? ¿Qué pasaría con una app que descarga datos?

<details>
<summary>Explicación</summary>

En `dispositivo` no cambia nada: no usa la red, todos sus datos los da el propio dispositivo. Una app que descarga datos tiene que avisar de que no hay conexión o mostrar los últimos datos guardados, porque en un móvil la red puede faltar en cualquier momento. Vuelve a desactivar el modo avión.

</details>

### 3. El tamaño de letra

En el Pixel 9, abre **Ajustes** → **Pantalla** → **Tamaño de la fuente y la pantalla** (*Display size and text*) y sube el tamaño de la fuente al máximo. Vuelve a `dispositivo`.

<details>
<summary>Explicación</summary>

Las letras de la app se ven más grandes, aunque el código no ha cambiado: los textos de Compose se miden en **sp**, que crecen con el tamaño de letra que elige la persona ([apartado 7](../apuntes.md#7-perfiles-de-dispositivo-y-emuladores)). Por eso una pantalla tiene que seguir leyéndose con letras grandes. Vuelve a dejar el tamaño como estaba.

</details>

---

## Para ampliar

- **Un móvil de verdad:** cualquier móvil Android sirve para probar las apps, con las **Opciones para desarrolladores** y la **Depuración USB** activadas. Sale en la misma lista de dispositivos que los emuladores.
- **Dónde consultar:** los [apuntes de la UD1](../apuntes.md), apartados 6 y 7, con las referencias a los libros al final.
