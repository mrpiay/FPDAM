# PMDM · Repaso · Puertas lógicas · práctica en Flutter

**puertas-logicas-flutter** es una calculadora de puertas lógicas: dos entradas, A y B, que valen 0 o 1, una puerta que se elige deslizando y, abajo, la operación con su resultado.

| Al abrir la app | Con A = 1 y la puerta XOR | Con la puerta NOT |
|---|---|---|
| ![Al abrir](img/inicio.png) | ![XOR](img/xor.png) | ![NOT](img/not.png) |

Es una app pequeña, de siete archivos, pero tiene todo lo que tiene una app de Flutter bien hecha:

- un **modelo** con clases de Dart;
- un **ViewModel** que guarda el estado;
- una **pantalla** de widgets que solo dibuja.

Esta práctica sirve, sobre todo, para entender **cómo se conectan esas tres capas**: qué pasa, pieza a pieza, desde que se pulsa un panel hasta que cambia lo que se ve.

## Con qué se hace

| Herramienta | Para qué |
|---|---|
| [Visual Studio Code](teoria.md#visual-studio-code) con la extensión [Flutter](teoria.md#la-extensión-flutter) | El editor: se escribe el código, se ejecuta la app y se ven los errores |
| [Dart](teoria.md#2-dart) | El lenguaje en el que está escrita la app |
| [Flutter](teoria.md#3-flutter) y [Material 3](teoria.md#material-3-y-materialapp) | La forma de hacer la pantalla, con widgets de Dart, y sus componentes |
| La [terminal](teoria.md#la-terminal-y-la-orden-flutter) y la orden `flutter` | Crea el proyecto, descarga los paquetes, analiza el código y genera el APK |
| El [emulador](teoria.md#el-emulador) | Un móvil Android dentro del ordenador, para probar la app |

## Cómo se lee esta práctica

La **Parte 1** cuenta qué hace la app y cómo está pensada, sin programar nada. Conviene leerla entera antes de empezar: los pasos de la Parte 2 tienen sentido cuando se sabe adónde se va.

Cada paso de la **Parte 2** explica lo mismo:

- **Qué se quiere:** el requisito que cumple el paso.
- **Dónde:** en qué archivo o en qué ventana se trabaja.
- **Cómo:** el código o lo que se hace y, debajo, **lo importante**.
- **Comprueba que…:** cómo se sabe que el paso está bien.

Cada palabra técnica enlaza, la primera vez que aparece, con su explicación en la [teoría](teoria.md). Aquí se explica **por qué se usa**; allí, **qué es**.

**El código de los pasos no lleva los `import`.** Nadie se los sabe de memoria: VS Code los escribe a medida que hacen falta. Al escribir o pegar un nombre que el archivo aún no conoce, como `Puerta`, `Container` o `ChangeNotifier`, sale en rojo. Con el cursor encima se pulsa **Ctrl + .** › **Import library…**, y VS Code añade la línea al principio del archivo ([librerías e import](teoria.md#librerías-e-import)). Para los widgets, se elige `package:material_ui/material_ui.dart`. Los `import` que sobran salen subrayados y se quitan con **Mayús + Alt + O**.

## Índice

- [Parte 1 · Diseño](#parte-1--diseño)
  - [1. Qué hace la app](#1-qué-hace-la-app)
  - [2. Qué necesita cada requisito](#2-qué-necesita-cada-requisito)
  - [3. Las capas: quién sabe qué](#3-las-capas-quién-sabe-qué)
  - [4. La conexión entre capas](#4-la-conexión-entre-capas)
  - [5. Decisiones de diseño](#5-decisiones-de-diseño)
- [Parte 2 · Implementación](#parte-2--implementación)
  - [Paso 0 · Crear el proyecto](#paso-0--crear-el-proyecto)
  - [Paso 1 · Preparar el proyecto](#paso-1--preparar-el-proyecto)
  - [Paso 2 · Las puertas](#paso-2--las-puertas)
  - [Paso 3 · El circuito](#paso-3--el-circuito)
  - [Paso 4 · El panel](#paso-4--el-panel)
  - [Paso 5 · El carrusel de puertas](#paso-5--el-carrusel-de-puertas)
  - [Paso 6 · La pantalla, con setState](#paso-6--la-pantalla-con-setstate)
  - [Paso 7 · El ViewModel](#paso-7--el-viewmodel)
  - [Paso 8 · Probar la app](#paso-8--probar-la-app)
  - [Paso 9 · Generar el APK](#paso-9--generar-el-apk)
- [Si algo falla](#si-algo-falla)
- [Los archivos del proyecto](#los-archivos-del-proyecto)

---

# Parte 1 · Diseño

## 1. Qué hace la app

La pantalla tiene, de arriba abajo, el título y tres paneles de color:

1. **El título**, «Puertas lógicas», en negro y sin panel.
2. **Las entradas A y B**, una al lado de la otra. Cada una muestra 0 o 1; al pulsarla, cambia.
3. **Las puertas** AND, OR, NOT y XOR, una al lado de otra. Se deslizan con el dedo, y la que cuenta es la que queda en el centro, en azul.
4. **La operación y su resultado**, por ejemplo «1 XOR 0 = 1».

Los colores dicen el valor de un vistazo: **verde es 1 y rojo es 0**.

Una puerta lógica recibe valores de 0 o 1 y da otro ([operadores lógicos](teoria.md#operadores-lógicos)):

| A | B | A AND B | A OR B | A XOR B | NOT A |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 |

- **AND** da 1 solo si las dos son 1.
- **OR** da 1 si alguna es 1.
- **XOR** da 1 si son distintas.
- **NOT** solo mira A y le da la vuelta.

Lo que tiene que hacer la app son sus [requisitos](teoria.md#requisitos-y-decisiones-de-diseño):

| | Requisito |
|---|---|
| **R1** | Al abrir la app, A y B valen 0 y la puerta es AND: abajo se lee «0 AND 0 = 0» |
| **R2** | Al pulsar A o B, su valor cambia de 0 a 1 o de 1 a 0. El panel se ve verde si vale 1 y rojo si vale 0 |
| **R3** | Las puertas se deslizan horizontalmente; la del centro se ve en azul y es la que se usa |
| **R4** | Abajo se ve la operación con su resultado, en verde o en rojo según el resultado. Con NOT, que no usa B, el panel de B se ve gris y la operación no lleva B: «NOT 1 = 0» |
| **R5** | Al girar el móvil no se pierde nada: ni las entradas ni la puerta |
| **R6** | La app se puede instalar en cualquier móvil Android sin el entorno de desarrollo |

## 2. Qué necesita cada requisito

Antes de programar, cada requisito se dice en palabras técnicas, y de ahí sale qué pieza lo hace.

| Requisito | Qué necesita, en palabras técnicas | Con qué se hace | Paso |
|---|---|---|---|
| R1, R4 | Saber qué puertas hay y cómo calcula cada una | Un [`enum`](teoria.md#enum) con una función que usa [`switch`](teoria.md#el-operador--y-switch-como-expresiones) | 2 |
| R1, R2, R4 | Un objeto con todo lo que hay que dibujar: A, B, la puerta, la salida y la operación | Una [clase](teoria.md#clases-y-constructores) con [getters](teoria.md#getters-propiedades-calculadas) y `copyWith` | 3 |
| R2, R4 | Un rectángulo de color con un texto, que se pueda pulsar | Un [`StatelessWidget`](teoria.md#statelesswidget) con [`Container`](teoria.md#container-y-boxdecoration) y [`GestureDetector`](teoria.md#gesturedetector) | 4 |
| R3 | Paneles que se deslizan y saber cuál queda en el centro | [`PageView`](teoria.md#pageview-y-pagecontroller) y su `PageController`, en un [`StatefulWidget`](teoria.md#statefulwidget-y-setstate) | 5 |
| R1 a R4 | El título y tres filas de paneles que se reparten el alto | [`Column`, `Row`](teoria.md#column-row-y-center) y [`Expanded`](teoria.md#expanded) | 6 |
| R2 a R4 | Que la pantalla se redibuje sola cuando cambian los datos | El [estado](teoria.md#el-estado-y-la-reconstrucción): [`setState`](teoria.md#statefulwidget-y-setstate) | 6 |
| R5 | Que el giro no borre el estado | En Flutter, el [giro no destruye la pantalla](teoria.md#el-giro-de-pantalla-en-flutter) | 6 |
| R2 a R4 | Sacar el estado de la pantalla, a su propia capa | El [ViewModel](teoria.md#el-viewmodel), con [`ChangeNotifier`](teoria.md#changenotifier-y-notifylisteners) y [`ListenableBuilder`](teoria.md#listenablebuilder) | 7 |
| R6 | Un archivo instalable | El [APK](teoria.md#el-apk) | 9 |

## 3. Las capas: quién sabe qué

El código se reparte en tres [capas](teoria.md#las-capas). Cada una tiene un solo trabajo y **solo conoce la de debajo**.

```
┌──────────────────────────────────────────────────────────────┐
│ PANTALLA (widgets de Flutter)                   pasos 4 a 7  │
│   main.dart               arranca la app                     │
│   pantalla_puertas.dart   coloca el título y los paneles     │
│   selector_puerta.dart    el carrusel de puertas             │
│   panel.dart              un rectángulo de color con texto   │
└───────────────┬─────────────────────────────▲────────────────┘
                │ avisa: cambiarA(),          │ entrega el circuito
                │ cambiarB(), elegirPuerta()  │ (getter circuito)
                │                             │ y avisa de cada cambio
┌───────────────▼─────────────────────────────┴────────────────┐
│ VIEWMODEL                                       paso 7       │
│   circuito_view_model.dart   guarda el circuito y lo cambia  │
└───────────────┬──────────────────────────────────────────────┘
                │ crea copias de Circuito
┌───────────────▼──────────────────────────────────────────────┐
│ MODELO (Dart, sin Flutter)                      pasos 2 y 3  │
│   puerta.dart     las puertas y cómo calcula cada una        │
│   circuito.dart   A, B y la puerta; la salida y la operación │
└──────────────────────────────────────────────────────────────┘
```

Lo que sabe y lo que no sabe cada pieza:

| Pieza | Capa | Lo que sabe | Lo que **no** sabe |
|---|---|---|---|
| `Puerta` | Modelo | Qué puertas hay, si usan B y cómo calcula cada una | Que hay una pantalla, colores o paneles |
| `Circuito` | Modelo | Cuánto valen A y B, qué puerta hay, la salida y cómo se escribe la operación | Quién lo cambia ni cómo se dibuja |
| `CircuitoViewModel` | ViewModel | Cuál es el circuito ahora, cómo cambiarlo y que tiene que avisar | Que se dibuja con paneles o qué colores hay |
| `PantallaPuertas` | Pantalla | Dónde va cada panel, de qué color y qué hace al pulsarlo | Cómo calcula una puerta: lo pregunta al circuito |
| `SelectorPuerta` | Pantalla | Cómo se deslizan las puertas y cuál queda en el centro | Qué pasa cuando se elige una: solo avisa |
| `Panel` | Pantalla | Dibujar un rectángulo de color con un texto | Qué es un circuito o una puerta: recibe el texto hecho |

Los `import` que VS Code va añadiendo a cada archivo lo confirman:

- `puerta.dart` no importa nada, y `circuito.dart` solo importa `puerta.dart`: son Dart puro, sin Flutter.
- `circuito_view_model.dart` importa el modelo y `material_ui`, pero solo para `ChangeNotifier`: no usa ningún widget.
- Solo los archivos de la pantalla usan widgets.

Por eso **el modelo se puede cambiar sin tocar la pantalla**, y al revés. Por ejemplo, para añadir la puerta NAND basta con una línea más en la lista de `Puerta` y otra en su `switch`: el carrusel, los colores y la operación la incluyen solos.

## 4. La conexión entre capas

Es la parte más importante de la práctica. Se sigue, pieza a pieza, qué pasa en tres momentos: al pulsar un panel, al deslizar una puerta y al girar el móvil.

### Al pulsar el panel A (R2)

Se parte del inicio: A = 0, B = 0, puerta AND.

**1 · `Panel` recibe el toque.** El panel A se creó en `PantallaPuertas` con `onTap: viewModel.cambiarA`. `Panel` se lo pasa a su [`GestureDetector`](teoria.md#gesturedetector), que lo llama al pulsar. `Panel` no sabe qué hace esa función.

```dart
GestureDetector(
  onTap: onTap,
```

**2 · El ViewModel cambia el circuito y avisa.** `cambiarA()` no modifica el circuito que hay: crea una **copia** con `a` cambiado, la pone en su lugar y avisa con `notifyListeners()`.

```dart
_circuito = _circuito.copyWith(a: !_circuito.a);
//   antes:    Circuito(a: false, b: false, puerta: Puerta.and)
//   la copia: Circuito(a: true,  b: false, puerta: Puerta.and)
notifyListeners();
```

**3 · `ListenableBuilder` recibe el aviso.** La pantalla escucha al ViewModel con un [`ListenableBuilder`](teoria.md#listenablebuilder): cada vez que el ViewModel avisa, vuelve a ejecutar su `builder`.

```dart
ListenableBuilder(
  listenable: viewModel,
  builder: (context, child) {
    final circuito = viewModel.circuito;
```

**4 · Flutter vuelve a construir los paneles.** El `builder` lee el circuito nuevo y crea los paneles otra vez: es la [reconstrucción](teoria.md#el-estado-y-la-reconstrucción). Cada valor se calcula de nuevo:

| Lo que se calcula | Antes | Después |
|---|---|---|
| `circuito.a.comoBit()` | `'0'` | `'1'` |
| `colorDe(circuito.a)` | `rojo` | `verde` |
| `circuito.salida`, es decir, `Puerta.and.calcular(true, false)` | `false` | `false` |
| `circuito.operacion` | `'0 AND 0 = 0'` | `'1 AND 0 = 0'` |
| `colorDe(circuito.salida)` | `rojo` | `rojo` |

**5 · Se ve el cambio.** El panel A se pone verde con un 1, y abajo se lee «1 AND 0 = 0».

Nadie ha dicho «pon el panel A en verde». La pantalla **siempre dibuja lo que dice el circuito**: para cambiar lo que se ve, se cambia el circuito.

### Al deslizar hasta otra puerta (R3, R4)

**1 · El carrusel cambia de página.** `SelectorPuerta` tiene un [`PageView`](teoria.md#pageview-y-pagecontroller). Cuando otra puerta pasa a estar en el centro, más de la mitad, ejecuta su `onPageChanged` con el número de esa página:

```dart
onPageChanged: (pagina) => widget.onPuerta(puertas[pagina]),
```

**2 · El ViewModel cambia el circuito.** `onPuerta` es `viewModel.elegirPuerta`, que pone una copia con la puerta nueva, `_circuito.copyWith(puerta: puerta)`, y avisa.

**3 · La pantalla se reconstruye.**

- `SelectorPuerta` recibe la puerta nueva en `widget.puerta`, y pinta de azul la página de esa puerta: `esta == widget.puerta ? azul : gris`.
- Si la puerta es NOT, `circuito.puerta.usaB` es `false`: el panel B se ve gris, y `circuito.operacion` se escribe sin B, «NOT 1 = 0».

El carrusel tiene **su propio estado**, la página en la que está, en su `PageController`. Pero **no decide** qué puerta usa el circuito, ni siquiera cuál se pinta de azul: solo avisa. Quien lo decide es el ViewModel.

### Al girar el móvil (R5)

**1 · Flutter no destruye la pantalla.** En Android, una app de Compose destruye la ventana al girar y la vuelve a crear. Una app de Flutter, no: su manifiesto le dice a Android que ella misma se encarga del giro ([el giro en Flutter](teoria.md#el-giro-de-pantalla-en-flutter)).

**2 · Flutter reconstruye con el nuevo tamaño.** Los widgets se vuelven a construir para el ancho y el alto nuevos, pero los objetos que guardan el estado siguen siendo los mismos:

- el `CircuitoViewModel`, creado en `main`, con el circuito;
- el estado de `SelectorPuerta`, con su `PageController` en la misma página.

**3 · Se ve lo mismo, en horizontal.** `Expanded` reparte el nuevo alto en la misma proporción.

### El dibujo completo: el flujo unidireccional

Los tres recorridos tienen la misma forma, el [flujo unidireccional de datos](teoria.md#el-flujo-unidireccional-de-datos):

```
               ┌──────────────────────────┐
               │  CircuitoViewModel       │
               │  _circuito: Circuito     │
               └───▲──────────────────┬───┘
  los eventos      │                  │   el estado
  SUBEN            │                  │   BAJA
  cambiarA()       │                  │   notifyListeners()
  cambiarB()       │                  │   → ListenableBuilder
  elegirPuerta()   │                  │
               ┌───┴──────────────────▼───┐
               │  PantallaPuertas         │
               │  Panel · SelectorPuerta  │
               └──────────────────────────┘
```

- **El estado baja**: el ViewModel entrega el circuito y la pantalla lo dibuja.
- **Los eventos suben**: la pantalla no cambia el circuito; avisa al ViewModel, que lo cambia.

Lo mismo pasa dentro de la pantalla: `PantallaPuertas` da a `Panel` y a `SelectorPuerta` lo que tienen que mostrar, y ellos avisan con `onTap` y `onPuerta`. Es [elevar el estado](teoria.md#elevar-el-estado).

## 5. Decisiones de diseño

| Decisión | Por qué |
|---|---|
| La salida es un **getter** (`get`), no un valor guardado | Se calcula cada vez a partir de A, B y la puerta, así que nunca puede quedar desfasada |
| La operación («1 XOR 0 = 1») también se calcula en `Circuito` | Solo depende de los datos del circuito. La pantalla recibe el texto hecho y no hace cuentas |
| `Circuito` tiene sus propiedades **`final`**, y cada cambio es una copia con **`copyWith`** | Nadie puede cambiar un circuito por dentro. Dart no escribe `copyWith` solo, así que se escribe a mano: es una función corta |
| Las puertas son un **`enum`**, y `usaB` va en su **constructor** | Cada puerta es un valor fijo con sus datos. Para añadir una puerta basta con añadirla a la lista y al `switch`. Si falta en el `switch`, la app no compila: no se puede olvidar |
| `_circuito` es **privado**, y hacia fuera solo se ve el getter `circuito` | Solo el ViewModel puede cambiar el circuito. La pantalla puede leerlo, pero no cambiarlo |
| **Un solo widget `Panel`** para las entradas, las puertas y la operación | Los tres son lo mismo: un rectángulo de color con un texto. `Panel` no guarda nada: recibe lo que muestra y, si se puede pulsar, qué hacer. El título no es un panel: es solo un texto |
| El alto se reparte con **`Expanded`** (`flex` 1, 2, 2 y 2) | El título y cada fila de paneles ocupan una parte del alto, sea cual sea el tamaño de la pantalla, también en horizontal |
| Los colores, **en constantes**, en un solo sitio | Si cambia un color, se cambia en una línea, y se ve qué significa cada uno |
| El ViewModel se crea **en `main`**, una sola vez | Así hay un solo circuito para toda la app, y ninguna reconstrucción crea otro |
| Con NOT, B **se puede seguir pulsando**, aunque se vea gris | B conserva su valor, y al volver a otra puerta se usa. NOT simplemente no la mira |

---

# Parte 2 · Implementación

Se construye **de abajo arriba**: primero el modelo, que no depende de nada; después la pantalla; al final, el ViewModel. La pantalla se hace primero con [`setState`](teoria.md#statefulwidget-y-setstate), guardando ella misma el circuito. El paso 7 lo saca de ella, a un ViewModel.

## Paso 0 · Crear el proyecto

**Qué se quiere.** Un proyecto nuevo de Flutter, que se ejecute en el emulador.

**Dónde.** En una [terminal](teoria.md#la-terminal-y-la-orden-flutter), dentro de la carpeta donde se guardan los proyectos ([el proyecto y sus carpetas](teoria.md#el-proyecto-y-sus-carpetas)).

**Cómo.**

1. Crea el proyecto:

   ```
   flutter create --project-name puertas_logicas --org com.example --platforms android puertas-logicas-flutter
   ```

2. Ábrelo en VS Code: *File > Open Folder* y la carpeta `puertas-logicas-flutter`.
3. Elige el emulador como dispositivo:
   - Abajo a la derecha, en la barra de estado, se ve el dispositivo elegido. Al pulsarlo se abre la lista: elige el emulador. Si está apagado, al elegirlo arranca.
   - Si no hay ninguno, se crea en el *Device Manager* de Android Studio ([el emulador](teoria.md#el-emulador)).
4. Ejecuta la app con *Run > Start Debugging* (**F5**). La primera vez tarda: Flutter compila y la app se instala.
   - La app se ve en la ventana del emulador.
   - Arriba aparece una barra pequeña con los botones de la app en marcha: recargar, reiniciar y parar.

**Lo importante.**

- **La carpeta y el nombre del paquete no son iguales.** El nombre de un paquete de Dart solo admite minúsculas, cifras y `_`, así que es `puertas_logicas`; la carpeta es `puertas-logicas-flutter`, como el programa.
- **`--org com.example`** forma el identificador de la app en Android, `com.example.puertas_logicas`, y **`--platforms android`** crea solo la parte de Android.
- **Mientras la app está en marcha, basta con guardar**: el cambio llega solo al emulador (se ve en el paso 6). **Mayús + F5**, o el cuadrado rojo de la barra, para la app.
- El código está en `lib/`. La plantilla trae un único archivo, `main.dart`, con una app de ejemplo: un contador.

**Comprueba que…** en el emulador sale la app de ejemplo, con un contador y un botón **+** que lo aumenta.

## Paso 1 · Preparar el proyecto

**Qué se quiere.** Dejar el proyecto listo: saber qué paquetes trae, quitar lo que no se va a usar y darle a la app su nombre.

**Dónde.** En tres sitios del proyecto:

| Archivo o carpeta | Qué se hace |
|---|---|
| `pubspec.yaml` | Se mira: no hay que añadir nada |
| `test/` | Se borra |
| `android/app/src/main/AndroidManifest.xml` | Se cambia el nombre de la app |

**Cómo.**

**1.1 · Los paquetes.** Abre [`pubspec.yaml`](teoria.md#pubspecyaml-y-los-paquetes). En `dependencies` ya está `material_ui`, el paquete con los widgets de Material. **No hay que añadir nada**: `ChangeNotifier` y `ListenableBuilder`, que hacen falta en el paso 7, vienen con Flutter.

**1.2 · La carpeta `test`.** Bórrala (clic derecho > *Delete*). Tiene una prueba del contador de la plantilla, que va a desaparecer.

**1.3 · El nombre de la app.** En `AndroidManifest.xml`, cambia `android:label="puertas_logicas"` por:

```xml
android:label="puertas-logicas-flutter"
```

**Lo importante.**

- **`pubspec.yaml` es el archivo de configuración del proyecto**: su nombre, la versión de Dart y los paquetes que usa.
- Si se añadiera un paquete, habría que ejecutar `flutter pub get`, o guardar el archivo en VS Code, que lo hace solo.
- **`android:label`** es el nombre que se ve debajo del icono de la app en el móvil.

**Comprueba que…** en la pestaña **Problems** de VS Code (*View > Problems*) no hay errores.

## Paso 2 · Las puertas

**Qué se quiere.** Saber qué puertas hay, si usan la entrada B y cómo calcula cada una su salida (R1, R4).

**Dónde.** En un archivo nuevo, `lib/puerta.dart`: clic derecho en la carpeta `lib` > *New File*, y escribe `puerta.dart`.

**Cómo.**

```dart
// Las puertas lógicas. Cada una se crea diciendo si usa la entrada B (por defecto, sí),
// y sabe calcular su salida a partir de las dos entradas
enum Puerta {
  and,
  or,
  not(usaB: false),
  xor;

  const Puerta({this.usaB = true});

  final bool usaB;

  // El nombre que se ve en la pantalla: AND, OR, NOT o XOR
  String get nombre => name.toUpperCase();

  bool calcular(bool a, bool b) => switch (this) {
    Puerta.and => a && b,
    Puerta.or => a || b,
    Puerta.not => !a,
    Puerta.xor => a != b,
  };
}
```

**Lo importante.**

- **Un [`enum`](teoria.md#enum) es una lista cerrada de valores**: hay cuatro puertas, ni una más. Cada una es un objeto que ya existe, y se usa con su nombre: `Puerta.and`.
- **Los valores van en minúscula**, como manda el estilo de Dart, y `nombre` los da en mayúsculas para la pantalla: `Puerta.xor.nombre` es `'XOR'`.
- **El enum tiene un [constructor](teoria.md#clases-y-constructores)**, `const Puerta({this.usaB = true})`, y una propiedad, `final bool usaB`. Cada puerta se crea con su valor:
  - `and`, `or` y `xor` no dicen nada, así que usan el [valor por defecto](teoria.md#parámetros-con-nombre-required-y-valor-por-defecto), `true`;
  - `not(usaB: false)` lo cambia, con un argumento con nombre.
- **El `;` después de `xor`** separa la lista de puertas de lo que viene después.
- **`calcular` usa `switch (this)`**: `this` es la puerta con la que se llama. En `Puerta.xor.calcular(true, false)`, `this` es `xor`, y se ejecuta `a != b`.
- **El `switch` devuelve un valor** ([`?:` y `switch` como expresiones](teoria.md#el-operador--y-switch-como-expresiones)), que es el que devuelve la función: por eso va después de `=>`, sin llaves ni `return`.
- **`&&`, `||`, `!` y `!=`** son los [operadores lógicos](teoria.md#operadores-lógicos) de Dart. XOR no tiene operador propio, pero «distintas» es justo `a != b`.
- **El `switch` tiene que cubrir todas las puertas.** Si se añade una puerta a la lista y no al `switch`, la app no compila.

**Comprueba que…** `puerta.dart` no tiene nada subrayado en rojo.

## Paso 3 · El circuito

**Qué se quiere.** Un objeto con todo lo que hay que dibujar: cuánto valen A y B, qué puerta hay, la salida y la operación escrita (R1, R2, R4).

**Dónde.** En un archivo nuevo, `lib/circuito.dart`.

**Cómo.**

```dart
// El circuito: dos entradas y una puerta. Es todo lo que hay que saber para dibujar la pantalla
class Circuito {
  const Circuito({this.a = false, this.b = false, this.puerta = Puerta.and});

  final bool a;
  final bool b;
  final Puerta puerta;

  // La salida no se guarda: se calcula cada vez, a partir de las entradas y la puerta
  bool get salida => puerta.calcular(a, b);

  // La operación escrita, por ejemplo «1 XOR 0 = 1» o «NOT 1 = 0»
  String get operacion => puerta.usaB
      ? '${a.comoBit()} ${puerta.nombre} ${b.comoBit()} = ${salida.comoBit()}'
      : '${puerta.nombre} ${a.comoBit()} = ${salida.comoBit()}';

  // Una copia del circuito, cambiando solo lo que se indique
  Circuito copyWith({bool? a, bool? b, Puerta? puerta}) =>
      Circuito(a: a ?? this.a, b: b ?? this.b, puerta: puerta ?? this.puerta);
}

// Un bool escrito como 1 o 0
extension Bit on bool {
  String comoBit() => this ? '1' : '0';
}
```

**Lo importante.**

- **`Puerta` está en otro archivo**: sale en rojo hasta que **Ctrl + .** añade `import 'puerta.dart';` ([`import`](teoria.md#librerías-e-import)).
- **El constructor tiene [parámetros con nombre](teoria.md#parámetros-con-nombre-required-y-valor-por-defecto)**, entre llaves, y los tres tienen valor por defecto. Así, `Circuito()` es el circuito del inicio: 0, 0 y AND (R1), y `Circuito(a: true)` cambia solo A.
- **`this.a` en el constructor** guarda el argumento en la propiedad `a`, sin escribir nada más.
- **Las tres propiedades son [`final`](teoria.md#var-final-y-const)**: un circuito no se puede cambiar. Para «cambiarlo», se hace una copia.
- **`const` delante del constructor** permite crear circuitos constantes, como `const Circuito()`, que Dart crea una sola vez.
- **`salida` y `operacion` son [getters](teoria.md#getters-propiedades-calculadas).** No guardan nada: su `get` se ejecuta cada vez que se leen. Si cambia A, la salida ya es otra.
- **`operacion` usa [interpolación](teoria.md#interpolación-de-texto)**: `${…}` mete un valor dentro de un `String`. El operador `? :` elige entre dos textos: con B o sin ella.
- **`copyWith` hace la copia.** Recibe lo que cambia, todo opcional y [con `?`](teoria.md#tipos-que-admiten-null): si no se da, es `null`, y `a ?? this.a` usa entonces el valor de ahora. `circuito.copyWith(a: true)` es otro circuito, igual salvo A.
- **`comoBit` es un [método de extensión](teoria.md#métodos-de-extensión)**: se escribe fuera de la clase, en `extension Bit on bool`, pero se usa como si fuera de `bool`. Por eso se puede escribir `circuito.a.comoBit()`, y dentro `this` es ese `bool`.
- **`Circuito` no sabe nada de Flutter**: es la misma clase que se usaría en un programa de Dart por consola. Hace de **estado de la pantalla**: con él se sabe todo lo que se ve.

**Comprueba que…** `circuito.dart` no tiene nada subrayado en rojo.

## Paso 4 · El panel

**Qué se quiere.** Un rectángulo de color, con las esquinas redondeadas y un texto en el centro, que se pueda pulsar o no. Con él se hacen las entradas, las puertas y la operación (R2, R4).

**Dónde.** En un archivo nuevo, `lib/panel.dart`.

**Cómo.**

```dart
// Los colores de la app
const verde = Color(0xFF2E7D32); // 1
const rojo = Color(0xFFC62828); // 0
const azul = Color(0xFF1565C0); // la puerta elegida
const gris = Color(0xFF607D8B); // las demás puertas y la entrada que no se usa

// El color de un valor: verde si es 1, rojo si es 0
Color colorDe(bool valor) => valor ? verde : rojo;

// Un rectángulo de color con un texto en el centro.
// No guarda nada: recibe lo que tiene que mostrar y, si se puede pulsar, qué hacer al pulsarlo
class Panel extends StatelessWidget {
  const Panel({
    super.key,
    required this.texto,
    required this.color,
    this.onTap,
  });

  final String texto;
  final Color color;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        alignment: Alignment.center,
        decoration: BoxDecoration(
          color: color,
          borderRadius: BorderRadius.circular(16),
        ),
        child: Text(
          texto,
          style: const TextStyle(
            color: Colors.white,
            fontSize: 36,
            fontWeight: FontWeight.bold,
          ),
        ),
      ),
    );
  }
}
```

**Lo importante.**

- **Los widgets vienen de `material_ui`**: el primero que se escribe sale en rojo, y **Ctrl + .** añade `import 'package:material_ui/material_ui.dart';`, que trae todos los de Flutter y Material. Lo llevan todos los archivos de la pantalla.
- **Los colores son constantes**, escritos en [hexadecimal](teoria.md#los-colores): `0xFF2E7D32` es opaco (`FF`) y luego rojo, verde y azul. `colorDe` decide el color de un valor en un solo sitio.
- **`Panel` es un [`StatelessWidget`](teoria.md#statelesswidget)**: un trozo de pantalla que no guarda nada que cambie. Su método `build` dice cómo se dibuja.
- **Las propiedades dicen todo lo que el panel necesita**:
  - `texto` y `color`, obligatorios: [`required`](teoria.md#parámetros-con-nombre-required-y-valor-por-defecto);
  - `onTap`, qué hacer al pulsarlo. Es de tipo [`VoidCallback?`](teoria.md#funciones-anónimas-y-tipos-función), una función sin parámetros que puede ser `null`, y `null` significa que no se puede pulsar.
- **[`GestureDetector`](teoria.md#gesturedetector)** detecta el toque y llama a `onTap`. Si `onTap` es `null`, no hace nada.
- **[`Container`](teoria.md#container-y-boxdecoration)** dibuja el rectángulo:
  - `decoration: BoxDecoration(…)` le da el color y las esquinas redondeadas, `BorderRadius.circular(16)`;
  - `alignment: Alignment.center` pone el texto en el centro y hace que el `Container` ocupe todo el sitio que se le da.
- **El tamaño lo decide quien usa el panel**: `Panel` ocupa todo el sitio que le dan.
- **El texto se mide en [píxeles lógicos](teoria.md#los-tamaños-píxeles-lógicos)**: `fontSize: 36`.

**Comprueba que…** `panel.dart` no tiene nada subrayado en rojo. El panel se verá en el paso 6, cuando haya una pantalla que lo use.

## Paso 5 · El carrusel de puertas

**Qué se quiere.** Las puertas, una al lado de otra, que se deslizan con el dedo. La del centro se ve en azul, y cuando otra pasa al centro se avisa de cuál es (R3).

**Dónde.** En un archivo nuevo, `lib/selector_puerta.dart`.

**Cómo.**

```dart
// Las puertas, una al lado de otra, desplazables. Cuenta la que queda en el centro
class SelectorPuerta extends StatefulWidget {
  const SelectorPuerta({
    super.key,
    required this.puerta,
    required this.onPuerta,
  });

  final Puerta puerta;
  final ValueChanged<Puerta> onPuerta;

  @override
  State<SelectorPuerta> createState() => _SelectorPuertaState();
}

class _SelectorPuertaState extends State<SelectorPuerta> {
  // Dónde está el carrusel. Empieza en la puerta que se recibe,
  // y cada puerta ocupa el 40 % del ancho, así que a los lados se ven las vecinas
  late final PageController carrusel = PageController(
    initialPage: widget.puerta.index,
    viewportFraction: 0.4,
  );

  // El carrusel es del estado: al quitar el widget, se libera
  @override
  void dispose() {
    carrusel.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    const puertas = Puerta.values;
    return PageView.builder(
      controller: carrusel,
      itemCount: puertas.length,
      // Cada vez que otra puerta pasa a estar en el centro, se avisa de cuál es
      onPageChanged: (pagina) => widget.onPuerta(puertas[pagina]),
      itemBuilder: (context, pagina) {
        final esta = puertas[pagina];
        return Padding(
          padding: const EdgeInsets.symmetric(horizontal: 6),
          child: Panel(
            texto: esta.nombre,
            color: esta == widget.puerta ? azul : gris,
          ),
        );
      },
    );
  }
}
```

**Lo importante.**

- **Recibe la puerta y avisa con `onPuerta`; no guarda qué puerta hay.** `onPuerta` es de tipo `ValueChanged<Puerta>`, una función que recibe una `Puerta`. Lo que se haga con ella lo decide quien use `SelectorPuerta`.
- **Es un [`StatefulWidget`](teoria.md#statefulwidget-y-setstate)**, porque guarda algo que tiene que durar entre una reconstrucción y la siguiente: el `PageController`, que sabe en qué página está el carrusel. Son dos clases:
  - `SelectorPuerta`, con lo que recibe: `puerta` y `onPuerta`;
  - `_SelectorPuertaState`, con lo que guarda, el carrusel, y el `build`. Dentro, `widget.puerta` es la puerta que recibe `SelectorPuerta`.
- **`Puerta.values`** es la lista de las cuatro puertas, en el orden en que se escribieron, y **`puerta.index`** es la posición de una puerta en esa lista: `and` es 0 y `xor` es 3 ([`enum`](teoria.md#enum)). Así se pasa de una puerta a una página del carrusel y al revés.
- **[`PageView.builder`](teoria.md#pageview-y-pagecontroller)** pone las páginas en fila y las desliza.
  - `itemCount` dice cuántas hay, e `itemBuilder` dibuja cada una: recibe su número (`pagina`) y devuelve un `Panel` con el nombre de su puerta.
  - `onPageChanged` se ejecuta cuando otra página pasa a estar en el centro.
- **El `PageController`** dice en qué página empieza (`initialPage`) y cuánto ocupa cada una: con `viewportFraction: 0.4`, el 40 % del ancho, y se ven las vecinas.
- **`late final`** crea el `PageController` la primera vez que se usa, cuando ya existe `widget` ([`late`](teoria.md#late)).
- **`dispose`** se ejecuta cuando el widget desaparece: libera el `PageController`.
- **El azul sale de `widget.puerta`**, la puerta del circuito, y no de la página del carrusel. Así, lo que se ve en azul es siempre la puerta que se usa.

**Comprueba que…** `selector_puerta.dart` no tiene nada subrayado en rojo.

## Paso 6 · La pantalla, con setState

**Qué se quiere.** El título y los paneles, uno debajo de otro, que cambien al pulsar y al deslizar (R1 a R5). De momento, la pantalla guarda ella misma el circuito, con `setState`.

**Dónde.** En un archivo nuevo, `lib/pantalla_puertas.dart`, y en `lib/main.dart`, que ya existe.

**Cómo.**

**6.1 · La pantalla.**

```dart
// La pantalla: el título y tres paneles, uno debajo de otro. De momento guarda ella misma el circuito
class PantallaPuertas extends StatefulWidget {
  const PantallaPuertas({super.key});

  @override
  State<PantallaPuertas> createState() => _PantallaPuertasState();
}

class _PantallaPuertasState extends State<PantallaPuertas> {
  Circuito circuito = const Circuito();

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            spacing: 16,
            children: [
              // 1 · El título: el 1/7 del alto, sin panel, con el texto en el centro
              const Expanded(
                flex: 1,
                child: Center(
                  child: Text(
                    'Puertas lógicas',
                    style: TextStyle(fontSize: 28, fontWeight: FontWeight.bold),
                  ),
                ),
              ),

              // 2 · Las entradas A y B: el 2/7 del alto, la mitad del ancho cada una
              Expanded(
                flex: 2,
                child: Row(
                  spacing: 16,
                  children: [
                    Expanded(
                      child: Panel(
                        texto: circuito.a.comoBit(),
                        color: colorDe(circuito.a),
                        onTap: () => setState(
                          () => circuito = circuito.copyWith(a: !circuito.a),
                        ),
                      ),
                    ),
                    Expanded(
                      child: Panel(
                        texto: circuito.b.comoBit(),
                        color: circuito.puerta.usaB
                            ? colorDe(circuito.b)
                            : gris,
                        onTap: () => setState(
                          () => circuito = circuito.copyWith(b: !circuito.b),
                        ),
                      ),
                    ),
                  ],
                ),
              ),

              // 3 · Las puertas: el 2/7 del alto
              Expanded(
                flex: 2,
                child: SelectorPuerta(
                  puerta: circuito.puerta,
                  onPuerta: (puerta) => setState(
                    () => circuito = circuito.copyWith(puerta: puerta),
                  ),
                ),
              ),

              // 4 · La operación y su resultado: el 2/7 del alto
              Expanded(
                flex: 2,
                child: Panel(
                  texto: circuito.operacion,
                  color: colorDe(circuito.salida),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
```

**6.2 · El arranque.** Sustituye todo el contenido de `main.dart` por:

```dart
void main() {
  runApp(
    const MaterialApp(
      title: 'puertas-logicas-flutter',
      debugShowCheckedModeBanner: false,
      home: PantallaPuertas(),
    ),
  );
}
```

**Lo importante.**

- **La pantalla es un [`StatefulWidget`](teoria.md#statefulwidget-y-setstate)**, y su estado, `_PantallaPuertasState`, guarda el circuito: `Circuito circuito = const Circuito();`.
- **Cada toque cambia el circuito dentro de `setState`**: `setState(() => circuito = circuito.copyWith(a: !circuito.a))`. `setState` avisa a Flutter de que el estado ha cambiado, y Flutter vuelve a ejecutar `build`. Sin `setState`, el circuito cambiaría pero la pantalla no se enteraría.
- **`(puerta) => setState(…)`** es una [función anónima](teoria.md#funciones-anónimas-y-tipos-función) que recibe la puerta que avisa el carrusel.
- **El alto se reparte con [`Expanded`](teoria.md#expanded).** Los `flex` son 1, 2, 2 y 2, que suman 7: el título ocupa 1/7 del alto y los demás, 2/7 cada uno. En la fila de A y B, cada panel va en un `Expanded` sin `flex`, que vale 1: la mitad del ancho.
- **[`Column` y `Row`](teoria.md#column-row-y-center)** ponen sus `children` en columna y en fila, y `spacing: 16` deja 16 píxeles lógicos entre ellos.
- **El título es un [`Text`](teoria.md#text-y-textstyle) dentro de un `Center`**, sin fondo, y es `const`: nunca cambia.
- **[`Scaffold`](teoria.md#scaffold-y-safearea)** es el armazón de la pantalla, con el fondo del tema, y **[`SafeArea`](teoria.md#scaffold-y-safearea)** aparta el contenido de la barra de estado y de la de navegación. **`Padding`** deja 16 de margen alrededor.
- **`main`** es lo primero que se ejecuta. `runApp` arranca la app con un [`MaterialApp`](teoria.md#material-3-y-materialapp), que le da el tema de Material 3, y `home` es la pantalla que se ve. `debugShowCheckedModeBanner: false` quita la etiqueta «DEBUG» de la esquina.

**Comprueba que…** al ejecutar la app con **F5**:

1. Al abrir se ve «0 AND 0 = 0» (R1).
2. Al pulsar A, se pone verde con un 1, y abajo «1 AND 0 = 0» (R2).
3. Al deslizar hasta OR, abajo se lee «1 OR 0 = 1», en verde (R3, R4).
4. **Al girar el emulador, todo sigue igual: A en 1 y la puerta OR** (R5).

¿Por qué no se pierde nada al girar, si el circuito está en la pantalla?

- En Android, una app de Compose destruye la pantalla al girar, y lo que guardaba con `remember` se pierde.
- **Una app de Flutter no**: su manifiesto le dice a Android que no destruya la ventana al girar, y Flutter solo reconstruye los widgets con el nuevo tamaño. El objeto de estado, `_PantallaPuertasState`, es el mismo, y con él el circuito ([el giro en Flutter](teoria.md#el-giro-de-pantalla-en-flutter)).

Entonces, ¿para qué el paso 7? Porque ahora **la pantalla hace dos trabajos**: dibuja y, además, guarda y cambia el circuito. El paso 7 los separa.

**Un truco: la recarga en caliente.** Con la app en marcha, cambia en `panel.dart` el `fontSize` de 36 a 20 y guarda. En un segundo se ve el cambio en el emulador, **sin perder el estado**: A sigue en 1. Es la [recarga en caliente](teoria.md#la-recarga-en-caliente). Vuelve a dejarlo en 36.

## Paso 7 · El ViewModel

**Qué se quiere.** Sacar el circuito de la pantalla a **su propia capa**: una pieza que lo guarda, lo cambia y avisa. La pantalla se queda solo con dibujar.

**Dónde.** En un archivo nuevo, `lib/circuito_view_model.dart`, y en `lib/pantalla_puertas.dart` y `lib/main.dart`.

**Cómo.**

**7.1 · El ViewModel.**

```dart
// Guarda el circuito fuera de la pantalla, y avisa a quien escuche cada vez que cambia
class CircuitoViewModel extends ChangeNotifier {
  // Solo el ViewModel lo cambia; la pantalla lo lee con el getter circuito
  Circuito _circuito = const Circuito();

  Circuito get circuito => _circuito;

  // Lo que puede pedir la pantalla. Cada cambio pone una copia nueva del circuito y avisa
  void cambiarA() {
    _circuito = _circuito.copyWith(a: !_circuito.a);
    notifyListeners();
  }

  void cambiarB() {
    _circuito = _circuito.copyWith(b: !_circuito.b);
    notifyListeners();
  }

  void elegirPuerta(Puerta puerta) {
    _circuito = _circuito.copyWith(puerta: puerta);
    notifyListeners();
  }
}
```

**7.2 · La pantalla, con el ViewModel.** `pantalla_puertas.dart` queda así:

```dart
// La pantalla: el título y tres paneles, uno debajo de otro. Dibuja el circuito y avisa al ViewModel
class PantallaPuertas extends StatelessWidget {
  const PantallaPuertas({super.key, required this.viewModel});

  final CircuitoViewModel viewModel;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16),
          // Cada vez que el ViewModel avisa, se vuelve a ejecutar builder
          child: ListenableBuilder(
            listenable: viewModel,
            builder: (context, child) {
              final circuito = viewModel.circuito;
              return Column(
                spacing: 16,
                children: [
                  // 1 · El título: el 1/7 del alto, sin panel, con el texto en el centro
                  const Expanded(
                    flex: 1,
                    child: Center(
                      child: Text(
                        'Puertas lógicas',
                        style: TextStyle(
                          fontSize: 28,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                    ),
                  ),

                  // 2 · Las entradas A y B: el 2/7 del alto, la mitad del ancho cada una
                  Expanded(
                    flex: 2,
                    child: Row(
                      spacing: 16,
                      children: [
                        Expanded(
                          child: Panel(
                            texto: circuito.a.comoBit(),
                            color: colorDe(circuito.a),
                            onTap: viewModel.cambiarA,
                          ),
                        ),
                        Expanded(
                          child: Panel(
                            texto: circuito.b.comoBit(),
                            color: circuito.puerta.usaB
                                ? colorDe(circuito.b)
                                : gris,
                            onTap: viewModel.cambiarB,
                          ),
                        ),
                      ],
                    ),
                  ),

                  // 3 · Las puertas: el 2/7 del alto
                  Expanded(
                    flex: 2,
                    child: SelectorPuerta(
                      puerta: circuito.puerta,
                      onPuerta: viewModel.elegirPuerta,
                    ),
                  ),

                  // 4 · La operación y su resultado: el 2/7 del alto
                  Expanded(
                    flex: 2,
                    child: Panel(
                      texto: circuito.operacion,
                      color: colorDe(circuito.salida),
                    ),
                  ),
                ],
              );
            },
          ),
        ),
      ),
    );
  }
}
```

**7.3 · El arranque.** `main.dart` queda así:

```dart
// El ViewModel se crea una sola vez, al arrancar, y se da a la pantalla
void main() {
  final viewModel = CircuitoViewModel();
  runApp(
    MaterialApp(
      title: 'puertas-logicas-flutter',
      debugShowCheckedModeBanner: false,
      home: PantallaPuertas(viewModel: viewModel),
    ),
  );
}
```

Los cambios en la pantalla y en `main` son solo estos:

| Con `setState` (paso 6) | Con el ViewModel (paso 7) |
|---|---|
| `class PantallaPuertas extends StatefulWidget`, con su clase de estado | `class PantallaPuertas extends StatelessWidget` |
| `Circuito circuito = const Circuito();` en el estado | `final CircuitoViewModel viewModel;`, que se recibe en el constructor |
| `Column(…)` directamente | `ListenableBuilder(listenable: viewModel, builder: …)`, que devuelve la `Column` |
| `onTap: () => setState(() => circuito = circuito.copyWith(a: !circuito.a))` | `onTap: viewModel.cambiarA` |
| `onTap: () => setState(() => circuito = circuito.copyWith(b: !circuito.b))` | `onTap: viewModel.cambiarB` |
| `onPuerta: (puerta) => setState(…)` | `onPuerta: viewModel.elegirPuerta` |
| `home: PantallaPuertas()` | `final viewModel = CircuitoViewModel();` y `home: PantallaPuertas(viewModel: viewModel)` |

Los paneles, el carrusel y los `Expanded` no cambian. **Cambia quién guarda el circuito**, no cómo se dibuja.

**Lo importante.**

- **`class CircuitoViewModel extends ChangeNotifier`** [hereda](teoria.md#herencia) de [`ChangeNotifier`](teoria.md#changenotifier-y-notifylisteners): una clase que sabe **avisar** a quien la escuche. Viene con Flutter, sin paquetes extra.
- **Dos nombres para el mismo circuito**:
  - `_circuito` es la propiedad que se cambia. Empieza por `_`, así que es [privada](teoria.md#privado-el-guion-bajo): solo se ve dentro de `circuito_view_model.dart`.
  - `circuito` es un [getter](teoria.md#getters-propiedades-calculadas) que la devuelve. Es lo que ve la pantalla, y no tiene forma de cambiarla.
- **Cada función cambia y avisa**: pone una copia nueva con `copyWith` y llama a **`notifyListeners()`**. Si se olvida `notifyListeners()`, el circuito cambia pero la pantalla no se entera.
- **Las funciones públicas son lo que la pantalla puede pedir**: `cambiarA()`, `cambiarB()` y `elegirPuerta(puerta)`. Fuera del ViewModel no hay otra forma de cambiar el circuito.
- **[`ListenableBuilder`](teoria.md#listenablebuilder)** escucha al ViewModel: cada vez que avisa, vuelve a ejecutar su `builder`, que lee `viewModel.circuito` y construye la `Column`. Hace el trabajo que antes hacía `setState`.
- **La pantalla ahora es un `StatelessWidget`**: ya no guarda nada. Recibe el ViewModel por su constructor, con `required`.
- **El ViewModel se crea en `main`**, una sola vez, y se da a la pantalla. Si se creara dentro de `build`, cada reconstrucción crearía un circuito nuevo.
- **`viewModel.cambiarA`, sin paréntesis**, es una [referencia a la función](teoria.md#referencias-a-funciones): se pasa la función sin llamarla, y `Panel` la llamará al pulsarse. Es lo mismo que `() => viewModel.cambiarA()`.

**Comprueba que…** la app hace lo mismo que en el paso 6: al pulsar A, deslizar hasta una puerta y girar el emulador, **todo sigue igual** (R5):

![La app girada, con A = 1 y XOR](img/girado.png)

## Paso 8 · Probar la app

**Qué se quiere.** Comprobar cada requisito, uno por uno.

**Dónde.** En el [emulador](teoria.md#el-emulador).

**Cómo.** Para la app (*Run > Stop Debugging*), vuelve a ejecutarla con **F5** y sigue este orden:

| Nº | Qué se hace | Qué tiene que pasar | Requisito |
|---|---|---|---|
| 1 | Abrir la app | A y B en rojo con un 0, AND en azul, «0 AND 0 = 0» en rojo | R1 |
| 2 | Pulsar A | A en verde con un 1; «1 AND 0 = 0» | R2 |
| 3 | Pulsar B | B en verde con un 1; «1 AND 1 = 1», en verde | R2, R4 |
| 4 | Deslizar hasta XOR | XOR en el centro, en azul; «1 XOR 1 = 0», en rojo | R3, R4 |
| 5 | Deslizar hasta NOT | B en gris; «NOT 1 = 0» | R4 |
| 6 | Pulsar B | B sigue en gris, y la operación no cambia: NOT no usa B | R4 |
| 7 | Girar el emulador con los botones de girar de su barra | Se ve lo mismo, NOT incluida | R5 |
| 8 | Volver a girarlo y deslizar hasta OR | B vuelve a tener color, con el valor que tenía | R4, R5 |

## Paso 9 · Generar el APK

**Qué se quiere.** Un archivo que instale la app en cualquier móvil Android, sin el entorno de desarrollo (R6).

**Dónde.** En la terminal de VS Code (*Terminal > New Terminal*), en la carpeta del proyecto.

**Cómo.**

1. Genera el [APK](teoria.md#el-apk):

   ```
   flutter build apk --debug
   ```

2. Al terminar, la terminal dice dónde está: `build\app\outputs\flutter-apk\app-debug.apk`.
3. Desinstala la app del emulador.
4. Arrastra `app-debug.apk` a la ventana del emulador. Sale un aviso de que se está instalando.
5. Abre la app desde la lista de apps del emulador.

**Comprueba que…** la app instalada desde el APK hace todo lo del paso 8.

---

## Si algo falla

| Lo que pasa | Lo que suele faltar |
|---|---|
| `flutter create` dice que el nombre no es válido | `--project-name puertas_logicas`, con `_`: el nombre de un paquete de Dart no admite `-` |
| `Undefined class 'Puerta'` o `Undefined name 'Puerta'`, u otra clase en rojo | Su `import`: **Ctrl + .** › **Import library…** |
| `The type 'Puerta' is not exhaustively matched by the switch cases` | Una puerta de la lista sin su línea en el `switch` (paso 2) |
| `'a' can't be used as a setter because it's final` | Asignar una propiedad `final`: hay que hacer una copia con `copyWith` |
| El proyecto no compila por `test/widget_test.dart` | Borrar la carpeta `test` (paso 1.2) |
| Al pulsar no cambia nada | Con `setState`, que el cambio esté dentro de `setState(…)`; con el ViewModel, `notifyListeners()` al final de la función, o el `ListenableBuilder` |
| Al pulsar, el circuito vuelve siempre al inicio | El ViewModel se crea dentro de un `build`, y no en `main` (paso 7.3) |
| Un cambio en el código no se ve | Guardar el archivo. Si es un cambio en `main` o en lo que se crea al arrancar, hace falta reiniciar la app: **Ctrl + Mayús + F5** |

## Los archivos del proyecto

El proyecto terminado está en [`puertas-logicas-flutter.zip`](puertas-logicas-flutter.zip). Para abrirlo, descomprímelo, abre la carpeta `puertas-logicas-flutter` en VS Code y ejecuta `flutter pub get` en la terminal, o abre `pubspec.yaml` y guárdalo.

| Archivo | Capa | Paso | Qué contiene |
|---|---|---|---|
| `pubspec.yaml` y `AndroidManifest.xml` | — | 1 | Los paquetes y el nombre de la app |
| `lib/puerta.dart` | Modelo | 2 | Las puertas y cómo calcula cada una |
| `lib/circuito.dart` | Modelo | 3 | El circuito, su salida, su operación y `copyWith`, y `comoBit` |
| `lib/panel.dart` | Pantalla | 4 | Los colores y el panel |
| `lib/selector_puerta.dart` | Pantalla | 5 | El carrusel de puertas |
| `lib/pantalla_puertas.dart` | Pantalla | 6 y 7 | La pantalla: el título y los paneles |
| `lib/main.dart` | Pantalla | 6 y 7 | El arranque de la app |
| `lib/circuito_view_model.dart` | ViewModel | 7 | El ViewModel |
