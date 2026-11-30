# PMDM · Proyecto 1 · valora

**Para descargar:** la [plantilla](valora-1-plantilla.zip), con los dos proyectos de partida y lo que hace falta en todos los pasos, y el [proyecto terminado](valora-1-terminado.zip), para compararlo con el propio al final.

## Introducción

**`valora`** es una app para valorar los módulos del ciclo de forma anónima. Tiene la lista de los cuatro módulos (PROG, SI, DI y PMDM). Al tocar uno se abre su detalle: arriba, el **resumen**, con cuántas valoraciones tiene y la media de cada nota; debajo, el **formulario** para valorarlo, con tres filas de estrellas (docente, materiales y clases), un comentario y el botón **Enviar**. Al enviar, la valoración se suma y el resumen cambia. Las valoraciones duran mientras la app está abierta: guardarlas en el móvil es lo que se hace en la UD3.

| `valora-flutter`, tras una valoración de SI | `valora-android`, tras una valoración de SI |
|---|---|
| ![valora-flutter en el móvil: el detalle de SI con «Valoraciones: 1», las medias, las tres filas de estrellas vacías, el comentario y Enviar](img/valora-flutter.png) | ![valora-android en el móvil: el detalle de SI con «Valoraciones: 1», las medias, las tres filas de estrellas vacías, el comentario y Enviar](img/valora-android.png) |

Este proyecto **no explica nada nuevo**: junta las piezas de las miniapps de la UD2, que ya se han entendido por separado, y cada una se usa **tal cual**, en su archivo:

| Pieza | De dónde viene | Qué recibe | Qué avisa |
|---|---|---|---|
| `Estrellas` | [`estrellas`](../../UD2-aplicaciones-e-interfaces/miniapps/01-estrellas.md) | La nota | `onChanged`, con la estrella tocada |
| `validarComentario` y `CampoComentario` | [`formulario`](../../UD2-aplicaciones-e-interfaces/miniapps/03-formulario.md) | El texto (y, en Compose, el error) | El error, o `null`; en Compose, `onTextoChange` |
| `ListaModulos` | [`navegacion`](../../UD2-aplicaciones-e-interfaces/miniapps/04-navegacion.md) | Nada: los módulos los tiene dentro | `onElegido`, con el módulo tocado |
| La navegación entre la lista y el detalle | [`navegacion`](../../UD2-aplicaciones-e-interfaces/miniapps/04-navegacion.md) | — | — |
| El estado que sobrevive al giro | [`giro`](../../UD2-aplicaciones-e-interfaces/miniapps/02-giro.md) | — | — |

Lo que se escribe para `valora` son las piezas que las juntan: `Valoracion` (los datos), `Resumen` (el resumen de un módulo), `DetalleValora` (el resumen y el formulario) y la pantalla principal. Se hace dos veces, como las miniapps: **`valora-flutter`** (pasos 1 a 4) y **`valora-android`** (pasos 5 a 8), y al final se comparan (paso 9).

Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0)
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Lifecycle 2.11.0, Navigation Compose 2.10.2
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al valorar un módulo en el móvil pasa esto, siempre en este orden:

1. **Se toca SI en la lista.** `ListaModulos` avisa con `onElegido('SI')`, y la pantalla principal abre el detalle de SI encima de la pila.
2. **Se dibuja el detalle.** `DetalleValora` pide las valoraciones de SI y `Resumen` muestra cuántas hay y sus medias; debajo, el formulario vacío.
3. **Se eligen las tres notas.** Cada `Estrellas` avisa con `onChanged`, y `DetalleValora` guarda su nota y se vuelve a dibujar. **Enviar** se activa cuando las tres tienen nota.
4. **Se escribe el comentario y se pulsa Enviar.** `validarComentario` lo comprueba: si hay error, sale junto al campo y no se guarda nada.
5. **Si es correcto, la valoración se guarda** donde viven todas las valoraciones de la app: en Flutter, un objeto `Valoraciones` que crea la pantalla principal; en Android, el `ValoraViewModel`. El formulario se vacía.
6. **El detalle se vuelve a dibujar** con las valoraciones nuevas, y el resumen cambia: `Valoraciones: 1` y las medias.

```
toque en SI ──► onElegido ──► detalle de SI ──► Resumen (0 valoraciones) + formulario
estrellas ──► onChanged ──► DetalleValora guarda la nota ──► Enviar activo
Enviar ──► validarComentario ──► error ──► mensaje junto al campo
                             └─► null  ──► se guarda la Valoracion ──► Resumen (1 valoración), formulario vacío
```

Al girar, nada de esto se pierde: en Flutter porque la actividad no se vuelve a crear, y en Android porque las valoraciones están en el ViewModel y el formulario en `rememberSaveable`.

En la consola, al valorar SI con 4, 5 y 3 y un comentario correcto, salen, en este orden,

```
lista: toque en SI
detalle: SI, valoraciones 0
enviar: SI 4 5 3
validación: correcto
detalle: SI, valoraciones 1
```

Entre ellas salen más líneas `detalle`: una cada vez que se vuelve a dibujar, por ejemplo al tocar una estrella.

### Cómo se trabaja con la plantilla

La [plantilla](valora-1-plantilla.zip) tiene dos carpetas:

```
valora-flutter        el proyecto que crea flutter create, ya preparado como en las miniapps
└── pasos
    ├── paso2         los archivos de lib y test tal como quedan al final del paso 2
    └── paso3         … del paso 3: la app terminada
valora-android        el proyecto que crea el asistente de Android Studio (Empty Activity)
└── pasos
    ├── paso6         los archivos de app y gradle que cambian, tal como quedan al final del paso 6
    └── paso7         … del paso 7: la app terminada
```

- `pasos\pasoN\` tiene **todos los archivos que se han tocado hasta el paso N, tal como quedan al final de ese paso**, completos y en sus carpetas. Nada se escribe desde cero: en cada paso se copian a su sitio con una orden de PowerShell, que sustituye los que ya había.
- **El proyecto se recorre en orden: cada paso parte de cómo queda el anterior, y cada carpeta `pasos\pasoN` acumula todo lo anterior de su app.** Cada app empieza con la plantilla recién descomprimida, en su primer paso. Para retomarla en otro paso (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), basta copiar la carpeta de `pasos` más reciente anterior a ese paso: desde la carpeta de esa app, `Copy-Item pasos\pasoK\* . -Recurse -Force`, con K el número de esa carpeta, y después `flutter pub get` en Flutter o **Sync Now** en Android. Por ejemplo, para retomar en el paso 4 se copia `pasos\paso3`, y en el paso 8, `pasos\paso7`. Si esa app no tiene ninguna carpeta anterior a ese paso, se parte de la plantilla recién descomprimida. Los pasos 1, 4, 5, 8 y 9 no tienen carpeta: no cambian código. Desde ahí se hace ese paso y los siguientes, en orden.
- Los archivos **nuevos** de cada paso están en los desplegables, para leerlos: cada uno lleva sus comentarios y una tabla con sus piezas. Las piezas de las miniapps no se repiten: son las mismas.
- `pasos` no se compila: `valora-flutter` lo excluye en `analysis_options.yaml`, y Android Studio solo compila lo que hay en `app`.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Abrir `valora-flutter`

**Qué se consigue.** La plantilla descomprimida y `valora-flutter` abierto en VS Code, con la app de ejemplo funcionando.

**Lo que hay que saber.**

- `valora-flutter` es lo que deja `flutter create --org dam --project-name valora_flutter --platforms android valora-flutter`, con el `settings.json` de VS Code, el nombre `valora-flutter` en el manifiesto y `pasos` fuera del análisis ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter)).
- La app de ejemplo es el contador de `flutter create`: se sustituye en el paso 2.

**Qué hay que hacer.**

1. Descarga [`valora-1-plantilla.zip`](valora-1-plantilla.zip) en *Descargas* y, en PowerShell:

   ```powershell
   Expand-Archive $HOME\Downloads\valora-1-plantilla.zip -DestinationPath C:\dam\pmdm
   cd C:\dam\pmdm\valora-flutter
   code .
   ```

2. En la terminal de VS Code, `flutter analyze` y `flutter test`.
3. Arranca el Pixel 9 y pulsa **Run** encima de `void main()`.

**Comprueba que…** existen `C:\dam\pmdm\valora-flutter` y `C:\dam\pmdm\valora-android`, `flutter analyze` dice `No issues found!`, `flutter test` termina con `All tests passed!` y en el emulador sale el contador de ejemplo.

**Si falla…** Si `Expand-Archive` dice que ya existen las carpetas, es que se descomprimió antes: bórralas o trabaja con las que hay.

---

## Paso 2 · La lista y el detalle

**Qué se consigue.** La lista de los cuatro módulos y, al tocar uno, su detalle en otra pantalla, con tres filas de estrellas: docente, materiales y clases.

**Lo que hay que saber.**

- `lista_modulos.dart` y `estrellas.dart` son los de `navegacion-flutter` y `estrellas-flutter`, tal cual ([apartado 2 de la UD2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)).
- La navegación es la de `navegacion-flutter`: `Navigator.push` con el módulo en el constructor de `PantallaDetalle` ([apartado 8](../../UD2-aplicaciones-e-interfaces/apuntes.md#8-navegación-entre-pantallas)).
- `DetalleValora` es un `StatefulWidget`: las tres notas son su estado, y cada `Estrellas` las cambia con `setState`, como en `estrellas`. Va dentro de un `ListView` para poder desplazarlo si no cabe ([apartado 3](../../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado)).

**Qué hay que hacer.**

1. En la terminal de VS Code, en `C:\dam\pmdm\valora-flutter`:

   ```powershell
   Copy-Item pasos\paso2\* . -Recurse -Force
   ```

   Copia a `lib` los archivos `lista_modulos.dart`, `estrellas.dart`, `detalle_valora.dart` y `main.dart`, y a `test`, `widget_test.dart`.
2. Lee los dos archivos nuevos:

<details>
<summary><code>pasos\paso2\lib\detalle_valora.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'estrellas.dart';

// El detalle de un módulo: tres filas de estrellas para valorarlo
class DetalleValora extends StatefulWidget {
  const DetalleValora({super.key, required this.modulo});

  final String modulo;

  @override
  State<DetalleValora> createState() => _DetalleValoraState();
}

class _DetalleValoraState extends State<DetalleValora> {
  int _docente = 0;
  int _materiales = 0;
  int _clases = 0;

  @override
  Widget build(BuildContext context) {
    debugPrint('detalle: ${widget.modulo}');
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        Text(widget.modulo, style: const TextStyle(fontSize: 32)),
        const Text('Docente'),
        Estrellas(nota: _docente, onChanged: (n) => setState(() => _docente = n)),
        const Text('Materiales'),
        Estrellas(nota: _materiales, onChanged: (n) => setState(() => _materiales = n)),
        const Text('Clases'),
        Estrellas(nota: _clases, onChanged: (n) => setState(() => _clases = n)),
      ],
    );
  }
}
```

</details>

<details>
<summary><code>pasos\paso2\lib\main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'detalle_valora.dart';
import 'lista_modulos.dart';

// valora-flutter: valorar los módulos y ver el resumen de cada uno
void main() {
  runApp(const MaterialApp(
    title: 'valora-flutter',
    home: PantallaValora(),
  ));
}

// La primera pantalla: la lista de módulos
class PantallaValora extends StatelessWidget {
  const PantallaValora({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Valora')),
      body: ListaModulos(
        onElegido: (elegido) {
          debugPrint('lista: toque en $elegido');
          Navigator.push(
            context,
            MaterialPageRoute(builder: (context) => PantallaDetalle(modulo: elegido)),
          );
        },
      ),
    );
  }
}

// La pantalla del detalle
class PantallaDetalle extends StatelessWidget {
  const PantallaDetalle({super.key, required this.modulo});

  final String modulo;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(modulo)),
      body: DetalleValora(modulo: modulo),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `int _docente = 0;` (y `_materiales`, `_clases`) | Las tres notas, estado de `DetalleValora` |
| `widget.modulo` | Desde el `State`, el dato que recibió el widget |
| `Estrellas(nota: _docente, onChanged: (n) => setState(() => _docente = n))` | Una fila de estrellas: su nota baja y el toque sube |
| `ListView(padding: …, children: [...])` | El detalle, que se desplaza si no cabe (en horizontal) |
| `PantallaDetalle(modulo: elegido)` | La pantalla del detalle, con `DetalleValora` dentro |

3. `flutter analyze` y `flutter test`, y ejecuta la app.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- sale la barra **Valora** y los cuatro módulos; al tocar SI, se abre su detalle con **SI** en la barra y en grande, y las tres filas de estrellas;
- cada fila cambia por separado al tocarla, y en la *Debug Console* sale `detalle: SI` cada vez;
- la flecha y el botón «atrás» vuelven a la lista, y al entrar otra vez en SI las tres filas están vacías.

**Si falla…** Si `flutter analyze` dice `Target of URI doesn't exist`, la orden de copiar se ejecutó fuera de `C:\dam\pmdm\valora-flutter`.

---

## Paso 3 · El comentario, el envío y el resumen

**Qué se consigue.** El formulario completo: las tres notas, el comentario validado y **Enviar**. Al enviar, la valoración se guarda y el resumen del módulo cambia.

**Lo que hay que saber.**

- `comentario.dart` es el de `formulario-flutter`, tal cual: `CampoComentario` dentro de un `Form`, y `validate()` al enviar ([apartado 7](../../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar)).
- `Valoracion` son los datos de una valoración; `Valoraciones`, todas, en una lista privada, con `anadir` y `de(modulo)`. La pantalla principal crea **un solo** objeto `Valoraciones` en su `State` y se lo pasa a cada detalle: todos trabajan con el mismo.
- Al enviar, `DetalleValora` añade la valoración **dentro de `setState`**: así se vuelve a dibujar, y `Resumen` recibe la lista nueva ([apartado 3](../../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado)).
- Con `onPressed: null`, el botón está desactivado: **Enviar** solo se activa con las tres notas elegidas.
- `media` calcula la media de unas notas con un decimal (`toStringAsFixed(1)`), o `—` si no hay ninguna.

**Qué hay que hacer.**

1. En la terminal de VS Code:

   ```powershell
   Copy-Item pasos\paso3\* . -Recurse -Force
   ```

   Añade a `lib` `comentario.dart`, `valoracion.dart` y `resumen.dart`, y cambia `detalle_valora.dart`, `main.dart` y `test/widget_test.dart`.
2. Lee los archivos nuevos y los que cambian:

<details>
<summary><code>pasos\paso3\lib\valoracion.dart</code></summary>

```dart
// Una valoración de un módulo: tres notas de 1 a 5 y un comentario
class Valoracion {
  const Valoracion({
    required this.modulo,
    required this.docente,
    required this.materiales,
    required this.clases,
    required this.comentario,
  });

  final String modulo;
  final int docente;
  final int materiales;
  final int clases;
  final String comentario;
}

// Todas las valoraciones enviadas mientras la app está abierta
class Valoraciones {
  final _lista = <Valoracion>[];

  void anadir(Valoracion valoracion) => _lista.add(valoracion);

  List<Valoracion> de(String modulo) =>
      _lista.where((v) => v.modulo == modulo).toList();
}

// La media de unas notas, con un decimal; «—» si no hay ninguna
String media(Iterable<int> notas) {
  if (notas.isEmpty) {
    return '—';
  }
  final suma = notas.reduce((a, b) => a + b);
  return (suma / notas.length).toStringAsFixed(1);
}
```

</details>

<details>
<summary><code>pasos\paso3\lib\resumen.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'valoracion.dart';

// El resumen de un módulo: cuántas valoraciones tiene y la media de cada nota
class Resumen extends StatelessWidget {
  const Resumen({super.key, required this.valoraciones});

  final List<Valoracion> valoraciones;

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text('Valoraciones: ${valoraciones.length}'),
        Text('Docente: ${media(valoraciones.map((v) => v.docente))}'),
        Text('Materiales: ${media(valoraciones.map((v) => v.materiales))}'),
        Text('Clases: ${media(valoraciones.map((v) => v.clases))}'),
      ],
    );
  }
}
```

</details>

<details>
<summary><code>pasos\paso3\lib\detalle_valora.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'comentario.dart';
import 'estrellas.dart';
import 'resumen.dart';
import 'valoracion.dart';

// El detalle de un módulo: su resumen y el formulario para valorarlo
class DetalleValora extends StatefulWidget {
  const DetalleValora({super.key, required this.modulo, required this.valoraciones});

  final String modulo;
  final Valoraciones valoraciones;

  @override
  State<DetalleValora> createState() => _DetalleValoraState();
}

class _DetalleValoraState extends State<DetalleValora> {
  final _formKey = GlobalKey<FormState>();
  final _comentario = TextEditingController();
  int _docente = 0;
  int _materiales = 0;
  int _clases = 0;

  void _enviar() {
    debugPrint('enviar: ${widget.modulo} $_docente $_materiales $_clases');
    final correcto = _formKey.currentState!.validate();
    debugPrint('validación: ${validarComentario(_comentario.text) ?? 'correcto'}');
    if (correcto) {
      setState(() {
        widget.valoraciones.anadir(Valoracion(
          modulo: widget.modulo,
          docente: _docente,
          materiales: _materiales,
          clases: _clases,
          comentario: _comentario.text,
        ));
        _docente = 0;
        _materiales = 0;
        _clases = 0;
      });
      _comentario.clear();
    }
  }

  @override
  void dispose() {
    _comentario.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final lista = widget.valoraciones.de(widget.modulo);
    debugPrint('detalle: ${widget.modulo}, valoraciones ${lista.length}');
    final completo = _docente > 0 && _materiales > 0 && _clases > 0;
    return Form(
      key: _formKey,
      child: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text(widget.modulo, style: const TextStyle(fontSize: 32)),
          Resumen(valoraciones: lista),
          const Divider(),
          const Text('Docente'),
          Estrellas(nota: _docente, onChanged: (n) => setState(() => _docente = n)),
          const Text('Materiales'),
          Estrellas(nota: _materiales, onChanged: (n) => setState(() => _materiales = n)),
          const Text('Clases'),
          Estrellas(nota: _clases, onChanged: (n) => setState(() => _clases = n)),
          CampoComentario(controller: _comentario),
          FilledButton(
            onPressed: completo ? _enviar : null,
            child: const Text('Enviar'),
          ),
        ],
      ),
    );
  }
}
```

</details>

<details>
<summary><code>pasos\paso3\lib\main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'detalle_valora.dart';
import 'lista_modulos.dart';
import 'valoracion.dart';

// valora-flutter: valorar los módulos y ver el resumen de cada uno
void main() {
  runApp(const MaterialApp(
    title: 'valora-flutter',
    home: PantallaValora(),
  ));
}

class PantallaValora extends StatefulWidget {
  const PantallaValora({super.key});

  @override
  State<PantallaValora> createState() => _PantallaValoraState();
}

class _PantallaValoraState extends State<PantallaValora> {
  final _valoraciones = Valoraciones(); // todas las valoraciones: se crea una sola vez

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Valora')),
      body: ListaModulos(
        onElegido: (elegido) {
          debugPrint('lista: toque en $elegido');
          Navigator.push(
            context,
            MaterialPageRoute(
              builder: (context) => PantallaDetalle(modulo: elegido, valoraciones: _valoraciones),
            ),
          );
        },
      ),
    );
  }
}

// La pantalla del detalle
class PantallaDetalle extends StatelessWidget {
  const PantallaDetalle({super.key, required this.modulo, required this.valoraciones});

  final String modulo;
  final Valoraciones valoraciones;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(modulo)),
      body: DetalleValora(modulo: modulo, valoraciones: valoraciones),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `class Valoracion` | Los datos de una valoración: el módulo, las tres notas y el comentario |
| `_lista.where((v) => v.modulo == modulo).toList()` | Las valoraciones de un módulo |
| `media(valoraciones.map((v) => v.docente))` | La media de las notas de docente de esa lista |
| `final _valoraciones = Valoraciones();` | En el `State` de la pantalla principal: se crea una vez y se pasa a cada detalle |
| `final completo = _docente > 0 && …;` | ¿Están las tres notas? |
| `onPressed: completo ? _enviar : null` | **Enviar** activo solo con las tres notas |
| `setState(() { widget.valoraciones.anadir(…); _docente = 0; … })` | Guarda la valoración, vacía las notas y vuelve a dibujar con el resumen nuevo |
| `Resumen(valoraciones: lista)` | El resumen de las valoraciones del módulo |

3. `flutter analyze` y `flutter test`, y ejecuta la app. En SI, elige 4, 5 y 3, escribe `Mi correo: ana@correo.es` y pulsa **Enviar**; después, cambia el comentario por `Buenos ejemplos` y vuelve a pulsar.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al abrir SI, el resumen dice `Valoraciones: 0` y `—` en las tres medias, y **Enviar** está gris hasta elegir las tres notas;
- con el correo, sale `Sin correos: la valoración es anónima` junto al campo y el resumen no cambia;
- con `Buenos ejemplos`, el resumen pasa a `Valoraciones: 1`, `Docente: 4.0`, `Materiales: 5.0` y `Clases: 3.0`, las estrellas y el comentario se vacían, y en la *Debug Console* salen `enviar: SI 4 5 3`, `validación: correcto` y `detalle: SI, valoraciones 1`;
- al volver a la lista y entrar otra vez en SI, sigue `Valoraciones: 1`; en DI, `Valoraciones: 0`.

**Si falla…** Si al enviar el resumen no cambia hasta salir y volver a entrar, `anadir` está fuera del `setState`.

---

## Paso 4 · La app completa y el giro

**Qué se consigue.** Recorrer el flujo completo de `valora-flutter` en el emulador y comprobar que al girar no se pierde nada.

**Lo que hay que saber.**

- No hay código nuevo: se comprueba que las piezas funcionan juntas, como en «El flujo» de la introducción.
- Al girar, la actividad de Flutter no se vuelve a crear: el `State` de la pantalla principal (con `_valoraciones`) y el de `DetalleValora` (con las notas y el comentario) siguen igual ([apartado 5](../../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).

**Qué hay que hacer.**

1. En el Pixel 9: valora SI (4, 5 y 3, `Buenos ejemplos`) y PMDM (5, 5 y 5, `Muy útil`). En DI, elige dos estrellas, escribe `A medias` sin enviar y gira el emulador.

**Comprueba que…**

- cada módulo tiene su resumen: SI con `Docente: 4.0`, PMDM con `Docente: 5.0`, y PROG con `Valoraciones: 0`;
- al girar el Pixel 9 en el detalle de DI, siguen las dos estrellas y `A medias`, y la pantalla se puede desplazar hasta **Enviar**;
- en la *Debug Console*, el envío correcto escribe `enviar`, `validación: correcto` y `detalle` con una valoración más, en ese orden.

---

## Paso 5 · Abrir `valora-android`

**Qué se consigue.** `valora-android` abierto en Android Studio y funcionando en el emulador.

**Lo que hay que saber.**

- `valora-android` es lo que deja el asistente con **Empty Activity**, Name `valora-android`, Package name `dam.valora`, API (*Application Programming Interface*) 24 y Kotlin DSL (*Domain-Specific Language*; [UD1, apartado 4](../../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android)). Su tema es `ValoraandroidTheme`.

**Qué hay que hacer.**

1. En Android Studio, *File > Open* → `C:\dam\pmdm\valora-android` → **OK**, y espera a que termine el *Gradle sync*. Si pregunta si confías en el proyecto, **Trust Project**.
2. Pulsa ▶ con el Pixel 9.

**Comprueba que…** en el panel *Project*, vista **Android**, está `app > kotlin+java > dam.valora > MainActivity.kt`, y el emulador muestra **Hello Android!**.

---

## Paso 6 · La lista y el detalle

**Qué se consigue.** Lo mismo que en el paso 2, en Compose: la lista y el detalle con tres filas de estrellas.

**Lo que hay que saber.**

- `Estrellas.kt` y `ListaModulos.kt` son los de `estrellas-android` y `navegacion-android`, con `package dam.valora` ([apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan)).
- `libs.versions.toml` y `app/build.gradle.kts` traen Navigation Compose y los iconos, como en `navegacion-android`; `MainActivity.kt` tiene su `NavHost`, como `AppModulos`, con otro nombre: `ValoraApp` ([apartado 8](../../UD2-aplicaciones-e-interfaces/apuntes.md#8-navegación-entre-pantallas)).
- En `DetalleValora`, las tres notas se guardan con `rememberSaveable`, como en `formulario-android`: así no se pierden al girar ([apartado 6](../../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad)).

**Qué hay que hacer.**

1. En PowerShell (o en la terminal de Android Studio, *View > Tool Windows > Terminal*):

   ```powershell
   cd C:\dam\pmdm\valora-android
   Copy-Item pasos\paso6\* . -Recurse -Force
   ```

   Cambia `gradle/libs.versions.toml`, `app/build.gradle.kts` y `MainActivity.kt`, y añade `Estrellas.kt`, `ListaModulos.kt` y `DetalleValora.kt`.
2. En Android Studio, pulsa **Sync Now** (o *File > Sync Project with Gradle Files*).
3. Lee los dos archivos nuevos:

<details>
<summary><code>pasos\paso6\app\src\main\java\dam\valora\DetalleValora.kt</code></summary>

```kotlin
package dam.valora

import android.util.Log
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

// El detalle de un módulo: tres filas de estrellas para valorarlo
@Composable
fun DetalleValora(modulo: String, modifier: Modifier = Modifier) {
    var docente by rememberSaveable { mutableStateOf(0) }
    var materiales by rememberSaveable { mutableStateOf(0) }
    var clases by rememberSaveable { mutableStateOf(0) }
    Log.d("valora", "detalle: $modulo")
    Column(
        modifier = modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(16.dp)
    ) {
        Text(modulo, fontSize = 32.sp)
        Text("Docente")
        Estrellas(nota = docente, onChanged = { docente = it })
        Text("Materiales")
        Estrellas(nota = materiales, onChanged = { materiales = it })
        Text("Clases")
        Estrellas(nota = clases, onChanged = { clases = it })
    }
}
```

</details>

<details>
<summary><code>pasos\paso6\app\src\main\java\dam\valora\MainActivity.kt</code></summary>

```kotlin
package dam.valora

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import dam.valora.ui.theme.ValoraandroidTheme

// valora-android: valorar los módulos y ver el resumen de cada uno
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            ValoraandroidTheme {
                ValoraApp()
            }
        }
    }
}

// Las dos pantallas y cómo se pasa de una a otra
@Composable
fun ValoraApp() {
    val navController = rememberNavController()
    NavHost(navController = navController, startDestination = "lista") {
        composable("lista") {
            PantallaLista(onElegido = { modulo ->
                Log.d("valora", "lista: toque en $modulo")
                navController.navigate("detalle/$modulo")
            })
        }
        composable("detalle/{modulo}") { entrada ->
            val modulo = entrada.arguments?.getString("modulo") ?: ""
            PantallaDetalle(modulo = modulo, onVolver = { navController.popBackStack() })
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaLista(onElegido: (String) -> Unit) {
    Scaffold(topBar = { TopAppBar(title = { Text("Valora") }) }) { innerPadding ->
        ListaModulos(onElegido = onElegido, modifier = Modifier.padding(innerPadding))
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaDetalle(modulo: String, onVolver: () -> Unit) {
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(modulo) },
                navigationIcon = {
                    IconButton(onClick = onVolver) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                }
            )
        }
    ) { innerPadding ->
        DetalleValora(modulo = modulo, modifier = Modifier.padding(innerPadding))
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var docente by rememberSaveable { mutableStateOf(0) }` | Una de las tres notas, que se conserva al girar |
| `Estrellas(nota = docente, onChanged = { docente = it })` | Una fila de estrellas: su nota baja y el toque sube |
| `.verticalScroll(rememberScrollState())` | El detalle se desplaza si no cabe, como el `ListView` de Flutter |
| `ValoraApp()` | El `NavHost` de `navegacion-android`: la lista y `detalle/{modulo}` |

4. Pulsa ▶ y abre **Logcat** con el filtro `tag:valora`.

**Comprueba que…**

- *Build* termina con `BUILD SUCCESSFUL`;
- sale **Valora** y los cuatro módulos; al tocar SI, su detalle con las tres filas, y en Logcat `lista: toque en SI` y `detalle: SI`;
- cada fila cambia por separado; la flecha y «atrás» vuelven a la lista;
- con dos notas elegidas, al girar, siguen elegidas.

**Si falla…** Si `NavHost` o `Icons` salen en rojo, falta el **Sync Now** después de copiar los archivos de Gradle.

---

## Paso 7 · El comentario, el ViewModel y el resumen

**Qué se consigue.** Lo mismo que en el paso 3, en Compose: el formulario completo y el resumen. Las valoraciones se guardan en un ViewModel.

**Lo que hay que saber.**

- `Comentario.kt` es el de `formulario-android`, con `package dam.valora`. `DetalleValora` guarda el texto y el error con `rememberSaveable`, como la pantalla de `formulario-android` ([apartado 7](../../UD2-aplicaciones-e-interfaces/apuntes.md#7-formularios-validar-al-enviar)).
- **`ValoraViewModel`** es como `GiroViewModel`: su estado, `ValoraUiState`, tiene la lista de valoraciones; `enviar` añade una con `_uiState.update { it.copy(…) }` ([apartado 6](../../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad)).
- `DetalleValora` no guarda las valoraciones: recibe las del módulo y **avisa** con `onEnviar` de la valoración nueva. Quien la guarda es el ViewModel; al cambiar su `StateFlow`, la pantalla se vuelve a dibujar con el resumen nuevo. El estado baja y los eventos suben.
- `libs.versions.toml` y `app/build.gradle.kts` añaden lifecycle-viewmodel-compose, como en `giro-android`.
- `Button(enabled = …)` desactiva el botón: **Enviar** solo se activa con las tres notas.

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso7\* . -Recurse -Force
   ```

   Añade `Comentario.kt`, `Valoracion.kt`, `ValoraViewModel.kt` y `Resumen.kt`, y cambia los archivos de Gradle, `DetalleValora.kt` y `MainActivity.kt`.
2. Pulsa **Sync Now**.
3. Lee los archivos nuevos y los que cambian:

<details>
<summary><code>pasos\paso7\app\src\main\java\dam\valora\Valoracion.kt</code></summary>

```kotlin
package dam.valora

import java.util.Locale

// Una valoración de un módulo: tres notas de 1 a 5 y un comentario
data class Valoracion(
    val modulo: String,
    val docente: Int,
    val materiales: Int,
    val clases: Int,
    val comentario: String
)

// La media de unas notas, con un decimal; «—» si no hay ninguna
fun media(notas: List<Int>): String =
    if (notas.isEmpty()) "—" else String.format(Locale.ROOT, "%.1f", notas.average())
```

</details>

<details>
<summary><code>pasos\paso7\app\src\main\java\dam\valora\ValoraViewModel.kt</code></summary>

```kotlin
package dam.valora

import androidx.lifecycle.ViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update

// El estado de la app: todas las valoraciones
data class ValoraUiState(
    val valoraciones: List<Valoracion> = emptyList()
) {
    fun de(modulo: String): List<Valoracion> = valoraciones.filter { it.modulo == modulo }
}

// Guarda el estado fuera de la actividad: Android lo conserva al girar
class ValoraViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(ValoraUiState())
    val uiState: StateFlow<ValoraUiState> = _uiState.asStateFlow()

    fun enviar(valoracion: Valoracion) {
        _uiState.update { it.copy(valoraciones = it.valoraciones + valoracion) }
    }
}
```

</details>

<details>
<summary><code>pasos\paso7\app\src\main\java\dam\valora\Resumen.kt</code></summary>

```kotlin
package dam.valora

import androidx.compose.foundation.layout.Column
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier

// El resumen de un módulo: cuántas valoraciones tiene y la media de cada nota
@Composable
fun Resumen(valoraciones: List<Valoracion>, modifier: Modifier = Modifier) {
    Column(modifier = modifier) {
        Text("Valoraciones: ${valoraciones.size}")
        Text("Docente: ${media(valoraciones.map { it.docente })}")
        Text("Materiales: ${media(valoraciones.map { it.materiales })}")
        Text("Clases: ${media(valoraciones.map { it.clases })}")
    }
}
```

</details>

<details>
<summary><code>pasos\paso7\app\src\main\java\dam\valora\DetalleValora.kt</code></summary>

```kotlin
package dam.valora

import android.util.Log
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.Button
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

// El detalle de un módulo: su resumen y el formulario para valorarlo; avisa con onEnviar
@Composable
fun DetalleValora(
    modulo: String,
    valoraciones: List<Valoracion>,
    onEnviar: (Valoracion) -> Unit,
    modifier: Modifier = Modifier
) {
    var docente by rememberSaveable { mutableStateOf(0) }
    var materiales by rememberSaveable { mutableStateOf(0) }
    var clases by rememberSaveable { mutableStateOf(0) }
    var texto by rememberSaveable { mutableStateOf("") }
    var error by rememberSaveable { mutableStateOf<String?>(null) }
    Log.d("valora", "detalle: $modulo, valoraciones ${valoraciones.size}")
    Column(
        modifier = modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(16.dp)
    ) {
        Text(modulo, fontSize = 32.sp)
        Resumen(valoraciones = valoraciones)
        HorizontalDivider()
        Text("Docente")
        Estrellas(nota = docente, onChanged = { docente = it })
        Text("Materiales")
        Estrellas(nota = materiales, onChanged = { materiales = it })
        Text("Clases")
        Estrellas(nota = clases, onChanged = { clases = it })
        CampoComentario(texto = texto, error = error, onTextoChange = { texto = it })
        Button(
            enabled = docente > 0 && materiales > 0 && clases > 0,
            onClick = {
                Log.d("valora", "enviar: $modulo $docente $materiales $clases")
                error = validarComentario(texto)
                Log.d("valora", "validación: ${error ?: "correcto"}")
                if (error == null) {
                    onEnviar(Valoracion(modulo, docente, materiales, clases, texto))
                    docente = 0
                    materiales = 0
                    clases = 0
                    texto = ""
                }
            }
        ) {
            Text("Enviar")
        }
    }
}
```

</details>

<details>
<summary><code>pasos\paso7\app\src\main\java\dam\valora\MainActivity.kt</code></summary>

```kotlin
package dam.valora

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.padding
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.automirrored.filled.ArrowBack
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.TopAppBar
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.rememberNavController
import dam.valora.ui.theme.ValoraandroidTheme

// valora-android: valorar los módulos y ver el resumen de cada uno
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            ValoraandroidTheme {
                ValoraApp()
            }
        }
    }
}

// El ViewModel, las dos pantallas y cómo se pasa de una a otra
@Composable
fun ValoraApp(viewModel: ValoraViewModel = viewModel()) {
    val uiState by viewModel.uiState.collectAsState()
    val navController = rememberNavController()
    NavHost(navController = navController, startDestination = "lista") {
        composable("lista") {
            PantallaLista(onElegido = { modulo ->
                Log.d("valora", "lista: toque en $modulo")
                navController.navigate("detalle/$modulo")
            })
        }
        composable("detalle/{modulo}") { entrada ->
            val modulo = entrada.arguments?.getString("modulo") ?: ""
            PantallaDetalle(
                modulo = modulo,
                valoraciones = uiState.de(modulo),
                onEnviar = viewModel::enviar,
                onVolver = { navController.popBackStack() }
            )
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaLista(onElegido: (String) -> Unit) {
    Scaffold(topBar = { TopAppBar(title = { Text("Valora") }) }) { innerPadding ->
        ListaModulos(onElegido = onElegido, modifier = Modifier.padding(innerPadding))
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaDetalle(
    modulo: String,
    valoraciones: List<Valoracion>,
    onEnviar: (Valoracion) -> Unit,
    onVolver: () -> Unit
) {
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text(modulo) },
                navigationIcon = {
                    IconButton(onClick = onVolver) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                }
            )
        }
    ) { innerPadding ->
        DetalleValora(
            modulo = modulo,
            valoraciones = valoraciones,
            onEnviar = onEnviar,
            modifier = Modifier.padding(innerPadding)
        )
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `data class Valoracion(…)` | Los datos de una valoración |
| `String.format(Locale.ROOT, "%.1f", notas.average())` | La media con un decimal y con punto, sea cual sea el idioma del móvil |
| `data class ValoraUiState(val valoraciones: …)` y `fun de(modulo)` | El estado: todas las valoraciones, y las de un módulo |
| `it.copy(valoraciones = it.valoraciones + valoracion)` | Una lista nueva con la valoración añadida |
| `onEnviar: (Valoracion) -> Unit` | `DetalleValora` avisa de la valoración nueva; no la guarda |
| `enabled = docente > 0 && materiales > 0 && clases > 0` | **Enviar** activo solo con las tres notas |
| `ValoraApp(viewModel: ValoraViewModel = viewModel())` | Pide el ViewModel: su estado y su `enviar` llegan al detalle |
| `valoraciones = uiState.de(modulo)` | El detalle recibe las valoraciones de su módulo |

4. Pulsa ▶ y haz lo mismo que en el paso 3.

**Comprueba que…**

- el resumen de SI empieza en `Valoraciones: 0` y `—`, y **Enviar** está gris hasta elegir las tres notas;
- con el correo, el error junto al campo; con `Buenos ejemplos`, `Valoraciones: 1`, `Docente: 4.0`, `Materiales: 5.0` y `Clases: 3.0`, y el formulario vacío;
- en Logcat, `enviar: SI 4 5 3`, `validación: correcto` y `detalle: SI, valoraciones 1`, en ese orden;
- al girar en el detalle de SI, siguen `Valoraciones: 1` y lo que hubiera en el formulario.

**Si falla…** Si `viewModel()` sale en rojo, falta el **Sync Now** después de copiar los archivos de Gradle.

---

## Paso 8 · La app completa y el giro

**Qué se consigue.** Recorrer el flujo completo de `valora-android` en el emulador y comprobar que al girar no se pierde nada.

**Lo que hay que saber.**

- Al girar, Android destruye la actividad y crea otra; `viewModel()` devuelve el mismo `ValoraViewModel`, con las valoraciones, y `rememberSaveable` recupera el formulario a medias ([apartado 6](../../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad)).
- En el móvil, la pila de pantallas también se conserva: si se gira en el detalle, se sigue en el detalle.

**Qué hay que hacer.**

1. En el Pixel 9, haz lo mismo que en el paso 4.

**Comprueba que…**

- cada módulo tiene su resumen: SI con `Docente: 4.0`, PMDM con `Docente: 5.0`, y PROG con `Valoraciones: 0`;
- al girar el Pixel 9 en el detalle de DI, siguen el detalle, las dos estrellas y `A medias`, y se puede desplazar hasta **Enviar**;
- en Logcat, el envío correcto escribe `enviar`, `validación: correcto` y `detalle` con una valoración más, en ese orden.

---

## Paso 9 · Comparar las dos versiones

**Qué se consigue.** Ver dónde está cada cosa en las dos apps y en qué se diferencian.

**Lo que hay que saber.**

- Las piezas son las mismas y en los mismos archivos; lo que cambia es **dónde viven los datos de toda la app** y cómo se entera la pantalla de que han cambiado ([apartado 6](../../UD2-aplicaciones-e-interfaces/apuntes.md#6-el-viewmodel-el-estado-fuera-de-la-actividad)).

**Qué hay que hacer.**

1. Abre a la vez `detalle_valora.dart` y `DetalleValora.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `valora-flutter` | `valora-android` |
|---|---|---|
| Los componentes de las miniapps | `estrellas.dart`, `comentario.dart` y `lista_modulos.dart`, tal cual | `Estrellas.kt`, `Comentario.kt` y `ListaModulos.kt`, con `package dam.valora` |
| Una valoración | `class Valoracion`, con campos `final` | `data class Valoracion` |
| Todas las valoraciones | Un objeto `Valoraciones`, en el `State` de `PantallaValora` | `ValoraUiState`, en el `ValoraViewModel` |
| Guardar una valoración | `DetalleValora` la añade al objeto, dentro de `setState` | `DetalleValora` avisa con `onEnviar`; el ViewModel la añade |
| Cómo se entera el resumen | `setState` vuelve a ejecutar `build` del detalle | El `StateFlow` cambia y Compose vuelve a dibujar lo que lo lee |
| Las tres notas y el comentario | En el `State` de `DetalleValora` | En `rememberSaveable`, dentro de `DetalleValora` |
| **Enviar** desactivado | `onPressed: null` | `enabled = false` |
| Al girar | La actividad sigue: no se pierde nada | La actividad se vuelve a crear: el ViewModel y `rememberSaveable` lo conservan |
| Al cerrar la app | Se pierden las valoraciones | Se pierden las valoraciones |

**Comprueba que…** en las dos apps, la misma valoración de SI (4, 5 y 3, `Buenos ejemplos`) da el mismo resumen y los mismos mensajes, en el mismo orden.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `Copy-Item` no encuentra `pasos\pasoN` | La terminal no está en la carpeta del proyecto: `cd C:\dam\pmdm\valora-flutter` o `cd C:\dam\pmdm\valora-android` |
| `flutter analyze` da avisos en archivos de `pasos` | `analysis_options.yaml` no excluye `pasos`: vuelve a descomprimir la plantilla |
| `NavHost`, `Icons` o `viewModel()` en rojo después de copiar | Falta **Sync Now**: los archivos de Gradle han cambiado (pasos 6 y 7) |
| **Enviar** no se activa | Falta elegir alguna de las tres notas |
| Al enviar, el resumen no cambia en Flutter | `anadir` está fuera del `setState` (paso 3) |
| Al enviar, el resumen no cambia en Android | El detalle recibe una lista que no sale de `uiState`, o falta `collectAsState` (paso 7) |
| Al girar en Android se pierden las valoraciones | El ViewModel se crea a mano en lugar de con `viewModel()` (paso 7) |
| Al girar en Android se pierde el formulario a medias | Las notas o el texto están en `remember` y no en `rememberSaveable` |
| La media sale con coma | `String.format` sin `Locale.ROOT` usa el idioma del móvil (paso 7) |

---

## Lista final de comprobaciones

Con `valora-flutter` igual que `pasos\paso3` y `valora-android` igual que `pasos\paso7`:

| Nº | Comprobación | Paso |
|---|---|---|
| 1 | En `valora-flutter`, `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!` | 3 |
| 2 | En `valora-android`, *Build* termina con `BUILD SUCCESSFUL` | 6 y 7 |
| 3 | Los cuatro módulos; al tocar uno se abre su detalle, y la flecha y «atrás» vuelven a la lista | 2 y 6 |
| 4 | Al salir de un detalle sin enviar y volver a entrar, las tres filas de estrellas están vacías | 2 y 6 |
| 5 | El detalle muestra el resumen (`Valoraciones: 0` y `—` al empezar) y tres filas de estrellas que cambian por separado | 3 y 7 |
| 6 | **Enviar** está desactivado hasta que las tres notas están elegidas | 3 y 7 |
| 7 | Un comentario vacío, con un correo o con un teléfono muestra su error junto al campo y no se guarda | 3 y 7 |
| 8 | Con 4, 5 y 3 y un comentario correcto, el resumen pasa a `Valoraciones: 1`, `Docente: 4.0`, `Materiales: 5.0` y `Clases: 3.0`, y el formulario se vacía | 3 y 7 |
| 9 | Cada módulo tiene su propio resumen, y se mantiene al salir del detalle y volver a entrar | 4 y 8 |
| 10 | Al girar el móvil en un detalle, se conservan el resumen, las notas elegidas y el comentario a medias | 4 y 8 |
| 11 | Con el móvil girado, el detalle se puede desplazar hasta **Enviar** | 4 y 8 |
| 12 | En la consola, un envío correcto escribe `enviar`, `validación: correcto` y `detalle` con una valoración más, en ese orden, en las dos apps | 4 y 8 |

---

## Calificación

No se entrega ningún archivo: el proyecto se califica en el ordenador de cada estudiante, al terminarlo.

- **Qué se comprueba:** las dos apps terminadas, `C:\dam\pmdm\valora-flutter` y `C:\dam\pmdm\valora-android`: se ejecutan en el emulador y se hacen las 12 comprobaciones de la [lista final](#lista-final-de-comprobaciones) (la mitad de la nota de la A1).
- **Cuándo:** en la semana 5 del [plan](../../README.md#plan-semanal).
- **Preguntas:** después, se responden por escrito 4 preguntas sobre el diseño de la app (la otra mitad de la nota). Tratan de los componentes que reciben datos y avisan, de dónde vive el estado y por qué sobrevive al giro en cada tecnología, de la validación del comentario y de cómo se pasa de la lista al detalle.
