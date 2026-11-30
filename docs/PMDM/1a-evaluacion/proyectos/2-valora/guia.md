# PMDM · Proyecto 2 · valora

**Para descargar:** la [plantilla](valora-2-plantilla.zip), con los dos proyectos de partida y lo que hace falta en todos los pasos, y el [proyecto terminado](valora-2-terminado.zip), para compararlo con el propio al final.

## Introducción

**`valora`** es la app del [proyecto 1](../1-valora/guia.md): la lista de los cuatro módulos y, en cada uno, el resumen y el formulario para valorarlo. Este proyecto parte de esa app terminada y le añade lo que se ha hecho en las miniapps de la UD3:

- las valoraciones **se guardan en el móvil**: al cerrar la app y volver a abrirla, siguen ahí;
- cada nota tiene un **peso**, que se cambia en la pantalla **Pesos** y se recuerda, y el resumen muestra la media **Global** con esos pesos;
- encima de la lista salen las **valoraciones publicadas** de cada evaluación, descargadas de Internet;
- al **agitar el móvil** (o con **Recargar**), se vuelven a descargar;
- solo se puede **valorar desde el centro**: **Enviar** se activa después de comprobar que el móvil está a 1 km o menos;
- el botón **Recordar** programa una notificación para recordar que hay que valorar, que llega aunque la app esté cerrada.

| `valora-flutter`: la lista, con las publicadas | `valora-android`: el detalle de SI, valorado desde el centro, con Materiales en 3 |
|---|---|
| ![valora-flutter en el emulador: la barra con Recordar y Pesos, la tarjeta Publicadas con las tres evaluaciones y la lista de módulos](img/valora-flutter.png) | ![valora-android en el emulador: el detalle de SI con «Valoraciones: 1», las medias, «Global: 4.4», «En el centro» y el formulario vacío](img/valora-android.png) |

Este proyecto **no explica nada nuevo**: cada pieza de las miniapps se usa **tal cual**, en su archivo, y lo que se escribe para `valora` tiene la misma forma que lo que ya se ha hecho en ellas.

| Pieza | De dónde viene | Para qué se usa en `valora` |
|---|---|---|
| La base de datos (`NotasBd`) | [`almacen`](../../UD3-persistencia-y-servicios/miniapps/01-almacen.md) | `ValoracionesBd` y `ValoraBd` tienen su misma forma, con las columnas de una valoración |
| `leerPeso`, `guardarPeso` y `FilaPeso` | [`ajustes`](../../UD3-persistencia-y-servicios/miniapps/02-ajustes.md) | Los pesos de docente, materiales y clases, en la pantalla **Pesos** |
| `descargarNotas` (y, en Android, `Estado`) | [`descarga`](../../UD3-persistencia-y-servicios/miniapps/03-descarga.md) | Las valoraciones publicadas de las tres evaluaciones |
| La detección de sacudidas | [`sensores`](../../UD3-persistencia-y-servicios/miniapps/04-sensores.md) | Agitar para recargar las publicadas |
| El permiso, la posición y `kmAlCentro` | [`ubicacion`](../../UD3-persistencia-y-servicios/miniapps/05-ubicacion.md) | Comprobar que se está en el centro antes de valorar |
| Pedir el permiso, programar y mostrar el aviso | [`aviso`](../../UD3-persistencia-y-servicios/miniapps/06-aviso.md) | El recordatorio |

Lo que se escribe para `valora` son las piezas que las juntan: la base de datos de las valoraciones, la pantalla **Pesos** y la media global, la tarjeta **Publicadas**, el botón **Comprobar ubicación** (`ComprobarCentro`) y el botón **Recordar** (`BotonRecordatorio`). Se hace dos veces, como siempre: **`valora-flutter`** (pasos 1 a 5) y **`valora-android`** (pasos 6 a 10), y al final se comparan (paso 11).

### La ubicación, sin guardarla

Para valorar hay que estar en el centro, pero la app **no necesita saber dónde está nadie**: solo si está a 1 km o menos. Por eso `ComprobarCentro` pide la posición, calcula la distancia y avisa con un **sí o un no**. La posición no sale de ese componente, no se guarda en la base de datos ni en ningún otro sitio, y la valoración sigue siendo anónima: en la tabla solo están el módulo, las tres notas y el comentario. Es la **minimización de datos**: pedir y conservar solo lo imprescindible para lo que se hace ([UD3, apartado 8](../../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación)).

El centro es el punto fijo de la miniapp `ubicacion`, la plaza del Obradoiro. En el emulador, la posición se pone con `adb emu geo fix` (adb, *Android Debug Bridge*).

Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), sqflite 2.4.6, shared_preferences 2.5.6, http 1.6.0, sensors_plus 7.1.1,
  geolocator 14.1.2, workmanager 0.10.10, flutter_local_notifications 23.0.4
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Lifecycle 2.11.0, Navigation Compose 2.10.2,
  Room 2.8.4, KSP 2.3.4, DataStore 1.2.1, Retrofit 3.0.0, kotlinx.serialization 1.9.0,
  play-services-location 21.2.0, WorkManager 2.11.2
Emulador Pixel 9 con Android 17 (API 37), con Google Play
```

### El flujo

Al abrir la app y valorar SI desde el centro pasa esto, en este orden:

1. **Se abre la app.** Se descargan las valoraciones publicadas de las tres evaluaciones (`cargando…` y después los datos) y empieza a escucharse el acelerómetro.
2. **Se toca SI.** Se leen los **pesos** guardados y se abre el detalle, que lee de la **base de datos** las valoraciones de SI y muestra el resumen con la media global.
3. **Se eligen las notas y el comentario**, como en el proyecto 1. **Enviar** sigue desactivado.
4. **Se pulsa Comprobar ubicación.** Se pide el permiso si hace falta, la posición y la distancia: `En el centro`. Ahora **Enviar** se activa.
5. **Se pulsa Enviar.** `validarComentario` lo comprueba y la valoración se **inserta** en la base de datos.
6. **Se vuelve a leer** y el resumen cambia: `Valoraciones: 1`. Al cerrar la app y abrirla, sigue igual.

```
abrir ──► descargar publicadas (1ª, 2ª, 3ª) ──► datos o error           agitar ──► descargar otra vez
SI ──► leer pesos ──► detalle: leer valoraciones de SI ──► Resumen (con Global)
Comprobar ubicación ──► permiso ──► posición ──► ¿≤ 1 km? ──► sí ──► Enviar activo   (la posición se olvida)
Enviar ──► validarComentario ──► insertar ──► leer ──► Resumen (1 valoración)
```

En la consola, al valorar SI con 4, 5 y 3 desde el centro, salen, en este orden,

```
lista: toque en SI
detalle: SI, valoraciones 0
centro: permiso concedido
centro: a 0.0 km
enviar: SI 4 5 3
validación: correcto
detalle: SI, valoraciones 1
```

Entre ellas salen más líneas `detalle` (una cada vez que se vuelve a dibujar) y, al abrir la app, las de `publicadas`.

### Cómo se trabaja con la plantilla

La [plantilla](valora-2-plantilla.zip) tiene las dos apps del proyecto 1 terminadas, con una carpeta `pasos`, como entonces:

```
valora-flutter        valora-flutter del proyecto 1, terminado
└── pasos
    ├── paso2         los archivos que cambian, tal como quedan al final del paso 2
    ├── paso3         … del paso 3
    ├── paso4         … del paso 4
    └── paso5         … del paso 5: la app terminada
valora-android        valora-android del proyecto 1, terminado
└── pasos
    ├── paso7 … paso10
```

- `pasos\pasoN\` tiene **todos los archivos que se han tocado hasta el paso N, tal como quedan al final de ese paso**. En cada paso se copian a su sitio con una orden de PowerShell, que sustituye los que había.
- **El proyecto se recorre en orden: cada paso parte de cómo queda el anterior, y cada carpeta `pasos\pasoN` acumula todo lo anterior de su app.** Cada app empieza con la plantilla recién descomprimida, en su primer paso. Para retomarla en otro paso (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), basta copiar la carpeta de `pasos` más reciente anterior a ese paso: desde la carpeta de esa app, `Copy-Item pasos\pasoK\* . -Recurse -Force`, con K el número de esa carpeta, y después `flutter pub get` en Flutter o **Sync Now** en Android. Por ejemplo, para retomar en el paso 4 se copia `pasos\paso3`, y en el paso 9, `pasos\paso8`. Si esa app no tiene ninguna carpeta anterior a ese paso, se parte de la plantilla recién descomprimida. Los pasos 1, 6 y 11 no tienen carpeta: no cambian código. Desde ahí se hace ese paso y los siguientes, en orden.
- En cada paso, los desplegables muestran los archivos nuevos y los que más cambian; las piezas de las miniapps no se repiten: son las mismas.
- `pasos` no se compila: `valora-flutter` lo excluye en `analysis_options.yaml`, y Android Studio solo compila lo que hay en `app`.
- Si ya están en `C:\dam\pmdm` las carpetas del proyecto 1, cámbiales el nombre antes de descomprimir (por ejemplo, `valora-flutter-a1`).

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Abrir `valora-flutter`

**Qué se consigue.** La plantilla descomprimida y `valora-flutter` funcionando como al final del proyecto 1.

**Lo que hay que saber.**

- Es la app del proyecto 1, sin cambios ([proyecto 1, paso 4](../1-valora/guia.md#paso-4--la-app-completa-y-el-giro)). Las valoraciones todavía viven en memoria: al cerrar la app, se pierden ([UD3, apartado 1](../../UD3-persistencia-y-servicios/apuntes.md#1-lo-que-se-guarda-en-el-móvil)).

**Qué hay que hacer.**

1. Descarga [`valora-2-plantilla.zip`](valora-2-plantilla.zip) en *Descargas* y, en PowerShell:

   ```powershell
   Expand-Archive $HOME\Downloads\valora-2-plantilla.zip -DestinationPath C:\dam\pmdm
   cd C:\dam\pmdm\valora-flutter
   code .
   ```

2. En la terminal de VS Code, `flutter analyze` y `flutter test`.
3. Ejecuta la app en el Pixel 9, valora SI y, después, pulsa **Stop** y **Run**.

**Comprueba que…** `flutter analyze` dice `No issues found!`, `flutter test` termina con `All tests passed!`, y al volver a ejecutarla SI tiene otra vez `Valoraciones: 0`: es lo que cambia en el paso 2.

---

## Paso 2 · Las valoraciones, en la base de datos

**Qué se consigue.** Las valoraciones se guardan en una base de datos del móvil, con la forma de `almacen`: al cerrar la app y volver a abrirla, siguen ahí.

**Lo que hay que saber.**

- `ValoracionesBd` es `NotasBd` de `almacen-flutter` con otra tabla: `valoraciones`, con una columna por campo de `Valoracion` ([UD3, apartado 2](../../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)). `de(modulo)` lee solo las de un módulo: `where: 'modulo = ?'` con `whereArgs: [modulo]` pone el módulo en el hueco.
- La clase `Valoraciones` del proyecto 1, que las guardaba en memoria, desaparece de `valoracion.dart`.
- Como en `almacen`, la base de datos se abre una vez en `main` y se pasa a las pantallas. `DetalleValora` guarda en su estado la lista **leída** (`_lista`): la lee en `initState` y, al enviar, inserta y vuelve a leer.
- `pubspec.yaml` añade sqflite y, para la prueba, sqflite_common_ffi. La prueba comprueba la base de datos en el ordenador.

**Qué hay que hacer.**

1. En la terminal de VS Code, en `C:\dam\pmdm\valora-flutter`:

   ```powershell
   Copy-Item pasos\paso2\* . -Recurse -Force
   flutter pub get
   ```

   Añade `lib/valoraciones_bd.dart` y cambia `valoracion.dart`, `detalle_valora.dart`, `main.dart`, `test/widget_test.dart` y `pubspec.yaml`.
2. Lee el archivo nuevo y los dos que más cambian:

<details>
<summary><code>pasos\paso2\lib\valoraciones_bd.dart</code></summary>

```dart
import 'package:sqflite/sqflite.dart';

import 'valoracion.dart';

// La base de datos de las valoraciones: el archivo valora.db, con la tabla «valoraciones».
// Es como NotasBd, de almacen, con las columnas de Valoracion
class ValoracionesBd {
  ValoracionesBd._(this._bd);

  final Database _bd;

  // Abre la base de datos; la primera vez, crea la tabla
  static Future<ValoracionesBd> abrir() async {
    final bd = await openDatabase(
      'valora.db',
      version: 1,
      onCreate: (bd, version) => bd.execute(
        'CREATE TABLE valoraciones (id INTEGER PRIMARY KEY AUTOINCREMENT, modulo TEXT, '
        'docente INTEGER, materiales INTEGER, clases INTEGER, comentario TEXT)',
      ),
    );
    return ValoracionesBd._(bd);
  }

  // Guarda una valoración: una fila nueva; el id lo pone la base de datos
  Future<void> insertar(Valoracion v) => _bd.insert('valoraciones', {
        'modulo': v.modulo,
        'docente': v.docente,
        'materiales': v.materiales,
        'clases': v.clases,
        'comentario': v.comentario,
      });

  // Las valoraciones de un módulo: las filas con ese módulo, convertidas en Valoracion
  Future<List<Valoracion>> de(String modulo) async {
    final filas = await _bd.query('valoraciones', where: 'modulo = ?', whereArgs: [modulo]);
    return [
      for (final fila in filas)
        Valoracion(
          modulo: fila['modulo'] as String,
          docente: fila['docente'] as int,
          materiales: fila['materiales'] as int,
          clases: fila['clases'] as int,
          comentario: fila['comentario'] as String,
        ),
    ];
  }
}
```

</details>

<details>
<summary><code>pasos\paso2\lib\detalle_valora.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'comentario.dart';
import 'estrellas.dart';
import 'resumen.dart';
import 'valoracion.dart';
import 'valoraciones_bd.dart';

// El detalle de un módulo: su resumen y el formulario para valorarlo
class DetalleValora extends StatefulWidget {
  const DetalleValora({super.key, required this.modulo, required this.bd});

  final String modulo;
  final ValoracionesBd bd;

  @override
  State<DetalleValora> createState() => _DetalleValoraState();
}

class _DetalleValoraState extends State<DetalleValora> {
  final _formKey = GlobalKey<FormState>();
  final _comentario = TextEditingController();
  int _docente = 0;
  int _materiales = 0;
  int _clases = 0;
  List<Valoracion> _lista = []; // las valoraciones del módulo, leídas de la base de datos

  @override
  void initState() {
    super.initState();
    _leer();
  }

  // Lee las valoraciones del módulo y vuelve a dibujar con ellas
  Future<void> _leer() async {
    final lista = await widget.bd.de(widget.modulo);
    setState(() => _lista = lista);
  }

  Future<void> _enviar() async {
    debugPrint('enviar: ${widget.modulo} $_docente $_materiales $_clases');
    final correcto = _formKey.currentState!.validate();
    debugPrint('validación: ${validarComentario(_comentario.text) ?? 'correcto'}');
    if (correcto) {
      await widget.bd.insertar(Valoracion(
        modulo: widget.modulo,
        docente: _docente,
        materiales: _materiales,
        clases: _clases,
        comentario: _comentario.text,
      ));
      setState(() {
        _docente = 0;
        _materiales = 0;
        _clases = 0;
      });
      _comentario.clear();
      await _leer();
    }
  }

  @override
  void dispose() {
    _comentario.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    debugPrint('detalle: ${widget.modulo}, valoraciones ${_lista.length}');
    final completo = _docente > 0 && _materiales > 0 && _clases > 0;
    return Form(
      key: _formKey,
      child: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text(widget.modulo, style: const TextStyle(fontSize: 32)),
          Resumen(valoraciones: _lista),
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
<summary><code>pasos\paso2\lib\main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'detalle_valora.dart';
import 'lista_modulos.dart';
import 'valoraciones_bd.dart';

// valora-flutter: valorar los módulos y ver el resumen de cada uno
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized(); // para usar los plugins antes de runApp
  final bd = await ValoracionesBd.abrir(); // una sola base de datos para toda la app
  runApp(MaterialApp(
    title: 'valora-flutter',
    home: PantallaValora(bd: bd),
  ));
}

// La primera pantalla: la lista de módulos
class PantallaValora extends StatelessWidget {
  const PantallaValora({super.key, required this.bd});

  final ValoracionesBd bd;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Valora')),
      body: ListaModulos(
        onElegido: (elegido) {
          debugPrint('lista: toque en $elegido');
          Navigator.push(
            context,
            MaterialPageRoute(builder: (context) => PantallaDetalle(modulo: elegido, bd: bd)),
          );
        },
      ),
    );
  }
}

// La pantalla del detalle
class PantallaDetalle extends StatelessWidget {
  const PantallaDetalle({super.key, required this.modulo, required this.bd});

  final String modulo;
  final ValoracionesBd bd;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(modulo)),
      body: DetalleValora(modulo: modulo, bd: bd),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `'CREATE TABLE valoraciones (… modulo TEXT, docente INTEGER, …)'` | La tabla: una fila por valoración |
| `_bd.query('valoraciones', where: 'modulo = ?', whereArgs: [modulo])` | Las filas de un módulo |
| `Valoracion(modulo: fila['modulo'] as String, …)` | Cada fila, convertida en una `Valoracion` |
| `final bd = await ValoracionesBd.abrir();` | Una sola base de datos, abierta en `main` |
| `List<Valoracion> _lista = [];` y `_leer()` | El estado del detalle: lo leído de la base de datos |
| `await widget.bd.insertar(Valoracion(…));` y después `_leer()` | Guarda y vuelve a leer, como en `almacen` |

3. `flutter analyze` y `flutter test`, y ejecuta la app. Valora SI con 4, 5 y 3 y `Buenos ejemplos`.
4. Pulsa **Stop** y **Run**, y entra otra vez en SI.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al enviar, el resumen pasa a `Valoraciones: 1`, y en la *Debug Console* salen `enviar: SI 4 5 3`, `validación: correcto` y `detalle: SI, valoraciones 1`;
- después de **Stop** y **Run**, SI sigue con `Valoraciones: 1` y `Docente: 4.0`; DI, con `Valoraciones: 0`.

**Si falla…** Si `flutter analyze` dice que no encuentra `package:sqflite`, falta `flutter pub get` después de copiar.

---

## Paso 3 · Los pesos y la media global

**Qué se consigue.** La pantalla **Pesos**, con un peso de 1 a 5 para cada nota que se recuerda al cerrar la app, y la media **Global** en el resumen.

**Lo que hay que saber.**

- `ajustes.dart` y `fila_peso.dart` son los de `ajustes-flutter`, tal cual. Cada peso se guarda con su clave: `docente`, `materiales` y `clases` ([UD3, apartado 3](../../UD3-persistencia-y-servicios/apuntes.md#3-preferencias-shared_preferences-y-datastore)).
- `PantallaPesos` es la pantalla de `ajustes-flutter` con tres `FilaPeso`: lee los tres pesos en `initState` y, al cambiar uno, lo guarda y vuelve a leer. Se abre con el botón **Pesos** de la barra, con `Navigator.push`.
- `mediaGlobal`, en `valoracion.dart`, cuenta cada nota tantas veces como su peso. Con 4, 5 y 3 y los tres pesos en 1, da 4.0; con el de materiales en 3, (4 + 5 × 3 + 3) / 5 = 4.4.
- Al tocar un módulo, la lista lee los pesos (`leerPesos`) y se los pasa al detalle, que se los pasa a `Resumen`, como el módulo. `context.mounted` comprueba que la pantalla sigue ahí después de esperar, antes de navegar.

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso3\* . -Recurse -Force
   flutter pub get
   ```

   Añade `ajustes.dart`, `fila_peso.dart` y `pantalla_pesos.dart`, y cambia `valoracion.dart`, `resumen.dart`, `detalle_valora.dart` (recibe `pesos` y se los pasa a `Resumen`), `main.dart`, la prueba y `pubspec.yaml`.
2. Lee el archivo nuevo y los que cambian:

<details>
<summary><code>pasos\paso3\lib\pantalla_pesos.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'ajustes.dart';
import 'fila_peso.dart';

// Los tres pesos, en este orden: docente, materiales y clases
const clavesPeso = ['docente', 'materiales', 'clases'];
const nombresPeso = ['Docente', 'Materiales', 'Clases'];

// Los tres pesos guardados
Future<List<int>> leerPesos() async => [for (final clave in clavesPeso) await leerPeso(clave)];

// La pantalla de los pesos: una FilaPeso para cada nota
class PantallaPesos extends StatefulWidget {
  const PantallaPesos({super.key});

  @override
  State<PantallaPesos> createState() => _PantallaPesosState();
}

class _PantallaPesosState extends State<PantallaPesos> {
  List<int> _pesos = [1, 1, 1];

  @override
  void initState() {
    super.initState();
    _leer();
  }

  // Lee los pesos guardados y vuelve a dibujar con ellos
  Future<void> _leer() async {
    final pesos = await leerPesos();
    debugPrint('pesos: leer $pesos');
    setState(() => _pesos = pesos);
  }

  // Guarda el peso nuevo de la nota i y vuelve a leer
  Future<void> _cambiar(int i, int nuevo) async {
    debugPrint('pesos: guardar ${clavesPeso[i]} $nuevo');
    await guardarPeso(clavesPeso[i], nuevo);
    await _leer();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Pesos')),
      body: Column(
        children: [
          for (var i = 0; i < clavesPeso.length; i++)
            FilaPeso(nombre: nombresPeso[i], peso: _pesos[i], onChanged: (n) => _cambiar(i, n)),
        ],
      ),
    );
  }
}
```

</details>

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

// La media de unas notas, con un decimal; «—» si no hay ninguna
String media(Iterable<int> notas) {
  if (notas.isEmpty) {
    return '—';
  }
  final suma = notas.reduce((a, b) => a + b);
  return (suma / notas.length).toStringAsFixed(1);
}

// La media global: en cada valoración, cada nota cuenta tantas veces como su peso; «—» si no hay ninguna
String mediaGlobal(List<Valoracion> valoraciones, List<int> pesos) {
  if (valoraciones.isEmpty) {
    return '—';
  }
  final total = pesos[0] + pesos[1] + pesos[2];
  final notas = valoraciones.map((v) =>
      (v.docente * pesos[0] + v.materiales * pesos[1] + v.clases * pesos[2]) / total);
  return (notas.reduce((a, b) => a + b) / notas.length).toStringAsFixed(1);
}
```

</details>

<details>
<summary><code>pasos\paso3\lib\resumen.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'valoracion.dart';

// El resumen de un módulo: cuántas valoraciones tiene, la media de cada nota y la global
class Resumen extends StatelessWidget {
  const Resumen({super.key, required this.valoraciones, required this.pesos});

  final List<Valoracion> valoraciones;
  final List<int> pesos;

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text('Valoraciones: ${valoraciones.length}'),
        Text('Docente: ${media(valoraciones.map((v) => v.docente))}'),
        Text('Materiales: ${media(valoraciones.map((v) => v.materiales))}'),
        Text('Clases: ${media(valoraciones.map((v) => v.clases))}'),
        Text('Global: ${mediaGlobal(valoraciones, pesos)}'),
      ],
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
import 'pantalla_pesos.dart';
import 'valoraciones_bd.dart';

// valora-flutter: valorar los módulos y ver el resumen de cada uno
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized(); // para usar los plugins antes de runApp
  final bd = await ValoracionesBd.abrir(); // una sola base de datos para toda la app
  runApp(MaterialApp(
    title: 'valora-flutter',
    home: PantallaValora(bd: bd),
  ));
}

// La primera pantalla: la lista de módulos
class PantallaValora extends StatelessWidget {
  const PantallaValora({super.key, required this.bd});

  final ValoracionesBd bd;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Valora'),
        actions: [
          TextButton(
            onPressed: () => Navigator.push(
              context,
              MaterialPageRoute(builder: (context) => const PantallaPesos()),
            ),
            child: const Text('Pesos'),
          ),
        ],
      ),
      body: ListaModulos(
        onElegido: (elegido) async {
          debugPrint('lista: toque en $elegido');
          final pesos = await leerPesos(); // los pesos de ahora, para la media global
          if (!context.mounted) {
            return;
          }
          Navigator.push(
            context,
            MaterialPageRoute(
              builder: (context) => PantallaDetalle(modulo: elegido, bd: bd, pesos: pesos),
            ),
          );
        },
      ),
    );
  }
}

// La pantalla del detalle
class PantallaDetalle extends StatelessWidget {
  const PantallaDetalle({super.key, required this.modulo, required this.bd, required this.pesos});

  final String modulo;
  final ValoracionesBd bd;
  final List<int> pesos;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(modulo)),
      body: DetalleValora(modulo: modulo, bd: bd, pesos: pesos),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `const clavesPeso = ['docente', 'materiales', 'clases'];` | Las tres claves, en el orden de las notas |
| `[for (final clave in clavesPeso) await leerPeso(clave)]` | Los tres pesos guardados |
| `FilaPeso(nombre: nombresPeso[i], peso: _pesos[i], onChanged: (n) => _cambiar(i, n))` | Una fila por peso, como en `ajustes` |
| `(v.docente * pesos[0] + v.materiales * pesos[1] + v.clases * pesos[2]) / total` | La nota global de una valoración |
| `Text('Global: ${mediaGlobal(valoraciones, pesos)}')` | La media global en el resumen |
| `final pesos = await leerPesos();` y `PantallaDetalle(…, pesos: pesos)` | Los pesos de ahora, para el detalle |

3. `flutter analyze` y `flutter test`, y ejecuta la app. Entra en SI (la valoración del paso 2 sigue ahí) y mira el resumen.
4. Vuelve a la lista, pulsa **Pesos**, pon **Materiales** en 3 y vuelve. Entra otra vez en SI.
5. Pulsa **Stop** y **Run**, y abre **Pesos**.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- con los pesos en 1, el resumen de SI dice `Global: 4.0`; con **Materiales** en 3, `Global: 4.4`;
- en la *Debug Console*, al pulsar **+** en Materiales, `pesos: guardar materiales 2` y `pesos: leer [1, 2, 1]`;
- después de **Stop** y **Run**, **Pesos** sigue con `Materiales: 3`.

---

## Paso 4 · Las publicadas y agitar para recargar

**Qué se consigue.** La tarjeta **Publicadas**, encima de la lista, con las valoraciones de las tres evaluaciones descargadas de Internet; al agitar el móvil o con **Recargar**, se vuelven a descargar.

**Lo que hay que saber.**

- `descarga.dart` y `sacudidas.dart` son los de `descarga-flutter` y `sensores-flutter`, tal cual ([UD3, apartados 5](../../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json) y [7](../../UD3-persistencia-y-servicios/apuntes.md#7-sensores)).
- `Publicadas` junta las dos: guarda en su estado tres `Future`, uno por evaluación, y dibuja cada uno con un `FutureBuilder`, como `descarga`. Escucha las sacudidas desde `initState` hasta `dispose`, como `sensores`. Recargar es cambiar los tres `Future` por otros nuevos, con `setState`.
- La media de cada evaluación la calcula `media`, la de `valoracion.dart`.
- El manifiesto añade el permiso `INTERNET`, y `pubspec.yaml`, http y sensors_plus.

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso4\* . -Recurse -Force
   flutter pub get
   ```

   Añade `descarga.dart`, `sacudidas.dart` y `publicadas.dart`, y cambia `main.dart` (el cuerpo de la lista es una `Column` con `Publicadas` y la lista), el manifiesto y `pubspec.yaml`.
2. Lee el archivo nuevo:

<details>
<summary><code>pasos\paso4\lib\publicadas.dart</code></summary>

```dart
import 'dart:async';

import 'package:material_ui/material_ui.dart';

import 'descarga.dart';
import 'sacudidas.dart';
import 'valoracion.dart';

// Las valoraciones publicadas de las tres evaluaciones; se recargan al agitar el móvil o con Recargar
class Publicadas extends StatefulWidget {
  const Publicadas({super.key});

  @override
  State<Publicadas> createState() => _PublicadasState();
}

class _PublicadasState extends State<Publicadas> {
  late List<Future<List<int>>> _notas = _descargar();
  late final StreamSubscription _escucha;

  @override
  void initState() {
    super.initState();
    _escucha = escucharSacudidas(() {
      debugPrint('sensor: sacudida');
      _recargar();
    });
  }

  @override
  void dispose() {
    _escucha.cancel();
    super.dispose();
  }

  // Una descarga para cada evaluación: valora1.json, valora2.json y valora3.json
  List<Future<List<int>>> _descargar() => [for (var n = 1; n <= 3; n++) descargarNotas(n)];

  void _recargar() => setState(() => _notas = _descargar());

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              const Expanded(child: Text('  Publicadas')),
              TextButton(onPressed: _recargar, child: const Text('Recargar')),
            ],
          ),
          for (var n = 1; n <= 3; n++)
            FutureBuilder(
              future: _notas[n - 1],
              builder: (context, estado) {
                final String texto;
                if (estado.connectionState != ConnectionState.done) {
                  texto = 'cargando…';
                } else if (estado.hasError) {
                  texto = 'error (${estado.error})';
                } else {
                  texto = '${estado.data!.length} valoraciones, media ${media(estado.data!)}';
                }
                debugPrint('publicadas: $nª evaluación: $texto');
                return Text('  $nª evaluación: $texto');
              },
            ),
        ],
      ),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `late List<Future<List<int>>> _notas = _descargar();` | El estado: las tres descargas |
| `[for (var n = 1; n <= 3; n++) descargarNotas(n)]` | Una descarga por evaluación |
| `_escucha = escucharSacudidas(() { … _recargar(); });` | Al agitar, recarga |
| `void _recargar() => setState(() => _notas = _descargar());` | Tres descargas nuevas, y se vuelve a dibujar |
| `FutureBuilder(future: _notas[n - 1], builder: …)` | Cada evaluación, con sus tres estados |

3. `flutter analyze` y `flutter test`, y ejecuta la app (**Stop** y **Run**: hay paquetes nuevos).
4. Agita el emulador con la orden de `sensores`:

   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu sensor set acceleration 30:0:9.8; Start-Sleep -Milliseconds 300; & $adb emu sensor set acceleration 0:9.8:0
   ```

5. Activa el modo avión, pulsa **Recargar**, desactívalo y vuelve a pulsar **Recargar**.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al abrir, la tarjeta dice `1ª evaluación: 13 valoraciones, media 3.8`, `2ª evaluación: 13 valoraciones, media 4.4` y `3ª evaluación: error (código 404)`, como en la imagen de la introducción;
- al agitar, en la *Debug Console* sale `sensor: sacudida`, después tres líneas `publicadas: … cargando…` y otra vez los datos;
- al entrar en SI y volver, las tres siguen con sus datos y no sale ningún `cargando…`: la lista sigue debajo del detalle y no se descargan otra vez;
- en modo avión, las tres dicen `error (sin conexión)` y la app sigue funcionando; sin él, vuelven los datos.

---

## Paso 5 · Valorar desde el centro y el recordatorio

**Qué se consigue.** **Enviar** solo se activa después de comprobar que se está en el centro, y el botón **Recordar** programa la notificación.

**Lo que hay que saber.**

- `ubicacion.dart` y `aviso.dart` son los de `ubicacion-flutter` y `aviso-flutter`, tal cual ([UD3, apartados 8](../../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación) y [9](../../UD3-persistencia-y-servicios/apuntes.md#9-notificaciones-y-segundo-plano)).
- `ComprobarCentro` es la pantalla de `ubicacion-flutter` convertida en componente: un botón y un texto, que avisa con `onComprobado(true)` si se está a 1 km o menos, como `Estrellas` avisa con la nota. `DetalleValora` guarda **solo ese sí o no** (`_enCentro`) y lo añade a la condición de **Enviar**. La posición no sale del componente (ver «La ubicación, sin guardarla», en la introducción).
- `BotonRecordatorio` es el botón de `aviso-flutter`, en la barra: pide el permiso y programa el aviso. La respuesta sale abajo, en un **`SnackBar`**, un mensaje que desaparece solo; `ScaffoldMessenger.of(context)` se pide antes de esperar al permiso.
- Como en `aviso-flutter`, `main` prepara los avisos antes de `runApp`, y `android/app/build.gradle.kts` lleva `compileSdk = 37` y el desugaring. El manifiesto añade los permisos de ubicación y de notificaciones.

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso5\* . -Recurse -Force
   flutter pub get
   ```

   Añade `ubicacion.dart`, `aviso.dart`, `comprobar_centro.dart` y `boton_recordatorio.dart`, y cambia `detalle_valora.dart`, `main.dart`, el manifiesto, `android/app/build.gradle.kts` y `pubspec.yaml`.
2. Lee los archivos nuevos y el detalle:

<details>
<summary><code>pasos\paso5\lib\comprobar_centro.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'ubicacion.dart';

// El botón que comprueba si se está en el centro (a 1 km o menos) y avisa con onComprobado.
// La posición solo se usa aquí, para calcular la distancia: no se guarda ni sale de este widget
class ComprobarCentro extends StatefulWidget {
  const ComprobarCentro({super.key, required this.onComprobado});

  final ValueChanged<bool> onComprobado;

  @override
  State<ComprobarCentro> createState() => _ComprobarCentroState();
}

class _ComprobarCentroState extends State<ComprobarCentro> {
  String _texto = 'Solo se puede valorar desde el centro';

  Future<void> _comprobar() async {
    final concedido = await pedirPermisoUbicacion();
    debugPrint('centro: permiso ${concedido ? 'concedido' : 'denegado'}');
    if (!concedido) {
      setState(() => _texto = 'Sin permiso de ubicación no se puede valorar');
      widget.onComprobado(false);
      return;
    }
    setState(() => _texto = 'Buscando…');
    final posicion = await pedirPosicion();
    final km = kmAlCentro(posicion.latitude, posicion.longitude);
    final enCentro = km <= 1;
    debugPrint('centro: a ${km.toStringAsFixed(1)} km');
    setState(() => _texto = enCentro
        ? 'En el centro'
        : 'A ${km.toStringAsFixed(1)} km: solo se puede valorar desde el centro');
    widget.onComprobado(enCentro);
  }

  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        OutlinedButton(onPressed: _comprobar, child: const Text('Comprobar ubicación')),
        Text(_texto),
      ],
    );
  }
}
```

</details>

<details>
<summary><code>pasos\paso5\lib\boton_recordatorio.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'aviso.dart';

// El botón de la barra que programa el recordatorio para valorar, a los 10 segundos
class BotonRecordatorio extends StatelessWidget {
  const BotonRecordatorio({super.key});

  Future<void> _recordar(BuildContext context) async {
    final mensajes = ScaffoldMessenger.of(context); // antes de esperar al permiso
    final concedido = await pedirPermisoAvisos();
    debugPrint('recordatorio: permiso ${concedido ? 'concedido' : 'denegado'}');
    if (!concedido) {
      mensajes.showSnackBar(const SnackBar(content: Text('Sin permiso de notificaciones')));
      return;
    }
    await programarAviso(10);
    debugPrint('recordatorio: en 10 s');
    mensajes.showSnackBar(
      const SnackBar(content: Text('Recordatorio programado: llega en 10 segundos')),
    );
  }

  @override
  Widget build(BuildContext context) {
    return TextButton(onPressed: () => _recordar(context), child: const Text('Recordar'));
  }
}
```

</details>

<details>
<summary><code>pasos\paso5\lib\detalle_valora.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'comentario.dart';
import 'comprobar_centro.dart';
import 'estrellas.dart';
import 'resumen.dart';
import 'valoracion.dart';
import 'valoraciones_bd.dart';

// El detalle de un módulo: su resumen y el formulario para valorarlo
class DetalleValora extends StatefulWidget {
  const DetalleValora({
    super.key,
    required this.modulo,
    required this.bd,
    required this.pesos,
  });

  final String modulo;
  final ValoracionesBd bd;
  final List<int> pesos; // los pesos de docente, materiales y clases

  @override
  State<DetalleValora> createState() => _DetalleValoraState();
}

class _DetalleValoraState extends State<DetalleValora> {
  final _formKey = GlobalKey<FormState>();
  final _comentario = TextEditingController();
  int _docente = 0;
  int _materiales = 0;
  int _clases = 0;
  bool _enCentro = false; // lo único que se queda de la ubicación: si se está en el centro
  List<Valoracion> _lista = []; // las valoraciones del módulo, leídas de la base de datos

  @override
  void initState() {
    super.initState();
    _leer();
  }

  // Lee las valoraciones del módulo y vuelve a dibujar con ellas
  Future<void> _leer() async {
    final lista = await widget.bd.de(widget.modulo);
    setState(() => _lista = lista);
  }

  Future<void> _enviar() async {
    debugPrint('enviar: ${widget.modulo} $_docente $_materiales $_clases');
    final correcto = _formKey.currentState!.validate();
    debugPrint('validación: ${validarComentario(_comentario.text) ?? 'correcto'}');
    if (correcto) {
      await widget.bd.insertar(Valoracion(
        modulo: widget.modulo,
        docente: _docente,
        materiales: _materiales,
        clases: _clases,
        comentario: _comentario.text,
      ));
      setState(() {
        _docente = 0;
        _materiales = 0;
        _clases = 0;
      });
      _comentario.clear();
      await _leer();
    }
  }

  @override
  void dispose() {
    _comentario.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    debugPrint('detalle: ${widget.modulo}, valoraciones ${_lista.length}');
    final completo = _docente > 0 && _materiales > 0 && _clases > 0;
    return Form(
      key: _formKey,
      child: ListView(
        padding: const EdgeInsets.all(16),
        children: [
          Text(widget.modulo, style: const TextStyle(fontSize: 32)),
          Resumen(valoraciones: _lista, pesos: widget.pesos),
          const Divider(),
          const Text('Docente'),
          Estrellas(nota: _docente, onChanged: (n) => setState(() => _docente = n)),
          const Text('Materiales'),
          Estrellas(nota: _materiales, onChanged: (n) => setState(() => _materiales = n)),
          const Text('Clases'),
          Estrellas(nota: _clases, onChanged: (n) => setState(() => _clases = n)),
          CampoComentario(controller: _comentario),
          ComprobarCentro(onComprobado: (si) => setState(() => _enCentro = si)),
          FilledButton(
            onPressed: completo && _enCentro ? _enviar : null,
            child: const Text('Enviar'),
          ),
        ],
      ),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `final enCentro = km <= 1;` y `widget.onComprobado(enCentro);` | Avisa solo con sí o no |
| `bool _enCentro = false;` | Lo único que se queda de la ubicación |
| `ComprobarCentro(onComprobado: (si) => setState(() => _enCentro = si))` | El componente, en el detalle |
| `onPressed: completo && _enCentro ? _enviar : null` | **Enviar**, solo con las notas y desde el centro |
| `final mensajes = ScaffoldMessenger.of(context);` | Dónde se mostrarán los mensajes, pedido antes de esperar |
| `await programarAviso(10);` | El recordatorio, a los 10 segundos |

3. `flutter analyze` y `flutter test`, y ejecuta la app (**Stop** y **Run**).
4. Pon el emulador en Madrid, desde la terminal:

   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu geo fix -3.7038 40.4168
   ```

   En SI, elige 4, 5 y 3, escribe `Buenos ejemplos` y pulsa **Comprobar ubicación**; concede el permiso (**While using the app** y, si sale, **Turn on**).
5. Pon el emulador en el centro:

   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu geo fix -8.5446 42.8806
   ```

   Espera unos segundos, pulsa **Comprobar ubicación** y **Enviar**.
6. En la lista, pulsa **Recordar** y permite las notificaciones. Cierra la app desde las recientes y espera 10 segundos.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- **Enviar** está gris aunque estén las tres notas; desde Madrid, `A 487.1 km: solo se puede valorar desde el centro`, y sigue gris;
- desde el centro, `En el centro`, **Enviar** se activa y, al pulsarlo, el resumen suma una valoración; en la *Debug Console*, `centro: permiso concedido`, `centro: a 0.0 km`, `enviar: SI 4 5 3`, `validación: correcto` y `detalle: SI, valoraciones …`, en ese orden;
- con **Recordar**, sale abajo `Recordatorio programado: llega en 10 segundos`, y a los 10 segundos, con la app cerrada, llega la notificación **Recordatorio**.

**Si falla…** Si al denegar el permiso de ubicación no se puede valorar, es lo esperado: el texto dice `Sin permiso de ubicación no se puede valorar`. Para volver a pedirlo, **App info** → **Permissions** → **Location**.

---

## Paso 6 · Abrir `valora-android`

**Qué se consigue.** `valora-android` abierto en Android Studio y funcionando como al final del proyecto 1.

**Lo que hay que saber.**

- Es la app del proyecto 1, sin cambios ([proyecto 1, paso 8](../1-valora/guia.md#paso-8--la-app-completa-y-el-giro)): las valoraciones viven en el `ValoraViewModel`, en memoria, y se pierden al cerrar la app ([UD3, apartado 1](../../UD3-persistencia-y-servicios/apuntes.md#1-lo-que-se-guarda-en-el-móvil)).

**Qué hay que hacer.**

1. En Android Studio, *File > Open* → `C:\dam\pmdm\valora-android` → **OK**, y espera a que termine el *Gradle sync*. Si pregunta si confías en el proyecto, **Trust Project**.
2. Pulsa ▶ con el Pixel 9 y valora SI. Después, pulsa **Stop** (■) y ▶ otra vez.

**Comprueba que…** la app es la del proyecto 1 y, al volver a ejecutarla, SI tiene otra vez `Valoraciones: 0`.

---

## Paso 7 · Las valoraciones, en la base de datos

**Qué se consigue.** Lo mismo que en el paso 2, con Room: las valoraciones se guardan en `valora.db` y siguen al cerrar la app.

**Lo que hay que saber.**

- `Valoracion` pasa a ser también la **entidad**: `@Entity(tableName = "valoraciones")` y un `id` con `@PrimaryKey(autoGenerate = true)`, al final y con valor por defecto, para que `DetalleValora` la siga creando igual ([UD3, apartado 2](../../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)).
- `ValoraBd.kt` tiene el DAO (*Data Access Object*) y la base de datos, como `NotasBd.kt` de `almacen-android`.
- `ValoraViewModel` pasa a ser un `AndroidViewModel`, como `NotasViewModel`: su `uiState` sale del `Flow` de `todas()` con `map` y `stateIn`, y `enviar` inserta en una corrutina. `ValoraUiState` y su `de(modulo)` no cambian, y `MainActivity` tampoco: sigue leyendo `uiState`.
- Los archivos de Gradle añaden Room y el plugin KSP (*Kotlin Symbol Processing*), como en `almacen-android`.

**Qué hay que hacer.**

1. En PowerShell (o en la terminal de Android Studio):

   ```powershell
   cd C:\dam\pmdm\valora-android
   Copy-Item pasos\paso7\* . -Recurse -Force
   ```

   Cambia los tres archivos de Gradle (`libs.versions.toml` y los dos `build.gradle.kts`), `Valoracion.kt` y `ValoraViewModel.kt`, y añade `ValoraBd.kt`.
2. Pulsa **Sync Now**.
3. Lee los archivos que cambian y el nuevo:

<details>
<summary><code>pasos\paso7\app\src\main\java\dam\valora\Valoracion.kt</code></summary>

```kotlin
package dam.valora

import androidx.room.Entity
import androidx.room.PrimaryKey
import java.util.Locale

// Una valoración de un módulo: tres notas de 1 a 5 y un comentario.
// Es también la entidad de Room: la tabla «valoraciones», una fila por valoración
@Entity(tableName = "valoraciones")
data class Valoracion(
    val modulo: String,
    val docente: Int,
    val materiales: Int,
    val clases: Int,
    val comentario: String,
    @PrimaryKey(autoGenerate = true) val id: Int = 0 // el id lo pone la base de datos
)

// La media de unas notas, con un decimal; «—» si no hay ninguna
fun media(notas: List<Int>): String =
    if (notas.isEmpty()) "—" else String.format(Locale.ROOT, "%.1f", notas.average())
```

</details>

<details>
<summary><code>pasos\paso7\app\src\main\java\dam\valora\ValoraBd.kt</code></summary>

```kotlin
package dam.valora

import android.content.Context
import androidx.room.Dao
import androidx.room.Database
import androidx.room.Insert
import androidx.room.Query
import androidx.room.Room
import androidx.room.RoomDatabase
import kotlinx.coroutines.flow.Flow

// El DAO: las operaciones con la tabla «valoraciones»
@Dao
interface ValoracionDao {
    @Insert
    suspend fun insertar(valoracion: Valoracion)

    // Un Flow: avisa con la lista nueva cada vez que cambia la tabla
    @Query("SELECT * FROM valoraciones ORDER BY id")
    fun todas(): Flow<List<Valoracion>>
}

// La base de datos: el archivo valora.db, con una sola instancia para toda la app.
// Es como NotasBd, de almacen, con la entidad Valoracion
@Database(entities = [Valoracion::class], version = 1, exportSchema = false)
abstract class ValoraBd : RoomDatabase() {
    abstract fun valoracionDao(): ValoracionDao

    companion object {
        @Volatile private var instancia: ValoraBd? = null

        fun obtener(context: Context): ValoraBd =
            instancia ?: synchronized(this) {
                instancia ?: Room.databaseBuilder(context, ValoraBd::class.java, "valora.db")
                    .build()
                    .also { instancia = it }
            }
    }
}
```

</details>

<details>
<summary><code>pasos\paso7\app\src\main\java\dam\valora\ValoraViewModel.kt</code></summary>

```kotlin
package dam.valora

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

// El estado de la app: todas las valoraciones
data class ValoraUiState(
    val valoraciones: List<Valoracion> = emptyList()
) {
    fun de(modulo: String): List<Valoracion> = valoraciones.filter { it.modulo == modulo }
}

// Las valoraciones salen de la base de datos: el estado cambia solo cuando cambia la tabla.
// Es un AndroidViewModel, como el de almacen: abrir la base de datos necesita la aplicación
class ValoraViewModel(application: Application) : AndroidViewModel(application) {
    private val dao = ValoraBd.obtener(application).valoracionDao()

    val uiState: StateFlow<ValoraUiState> = dao.todas()
        .map { ValoraUiState(valoraciones = it) }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), ValoraUiState())

    // Guarda la valoración en una corrutina: la base de datos no se usa desde el hilo principal
    fun enviar(valoracion: Valoracion) {
        viewModelScope.launch { dao.insertar(valoracion) }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `@Entity(tableName = "valoraciones") data class Valoracion(…)` | La misma clase, ahora también la tabla |
| `@PrimaryKey(autoGenerate = true) val id: Int = 0` | La clave, al final, con valor por defecto |
| `@Query("SELECT * FROM valoraciones ORDER BY id") fun todas(): Flow<…>` | Todas las valoraciones, y otra vez cada vez que cambie la tabla |
| `dao.todas().map { ValoraUiState(valoraciones = it) }.stateIn(…)` | El estado de la app sale de la base de datos |
| `viewModelScope.launch { dao.insertar(valoracion) }` | Guarda en una corrutina; el `Flow` avisa solo |

4. Pulsa ▶ y abre **Logcat** con `tag:valora`. Valora SI con 4, 5 y 3 y `Buenos ejemplos`. Pulsa **Stop** y ▶, y entra en SI.

**Comprueba que…**

- *Build* termina con `BUILD SUCCESSFUL`;
- al enviar, `Valoraciones: 1`, y en Logcat `enviar: SI 4 5 3`, `validación: correcto` y `detalle: SI, valoraciones 1`;
- después de **Stop** y ▶, SI sigue con `Valoraciones: 1`;
- en *View > Tool Windows > App Inspection* → **Database Inspector**, la tabla `valoraciones` de `valora.db` tiene una fila, con las columnas `modulo`, `docente`, `materiales`, `clases`, `comentario` e `id`.

**Si falla…** Si el *sync* dice `Plugin [id: 'com.google.devtools.ksp'] was not found`, falta pulsar **Sync Now** después de copiar.

---

## Paso 8 · Los pesos y la media global

**Qué se consigue.** Lo mismo que en el paso 3, en Compose: la pantalla **Pesos** con DataStore y la media global.

**Lo que hay que saber.**

- `Ajustes.kt` y `FilaPeso.kt` son los de `ajustes-android`, con `package dam.valora` ([UD3, apartado 3](../../UD3-persistencia-y-servicios/apuntes.md#3-preferencias-shared_preferences-y-datastore)).
- `rememberPesos` lee los tres pesos como en `PantallaAjustes`: un `Flow` por clave, creado con `remember` y leído con `collectAsState`. Como en Compose los pesos llegan solos al cambiar, no hace falta leerlos al tocar un módulo: `ValoraApp` los lee y se los pasa al detalle.
- `PantallaPesos` es la tercera pantalla del `NavHost`, con la ruta `pesos`; el botón **Pesos** de la barra navega a ella.
- `mediaGlobal` y `Resumen` hacen lo mismo que en Flutter.
- Los archivos de Gradle añaden DataStore.

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso8\* . -Recurse -Force
   ```

   Añade `Ajustes.kt`, `FilaPeso.kt` y `PantallaPesos.kt`, y cambia los archivos de Gradle, `Valoracion.kt`, `Resumen.kt`, `DetalleValora.kt` (recibe `pesos` y se los pasa a `Resumen`) y `MainActivity.kt`.
2. Pulsa **Sync Now**.
3. Lee el archivo nuevo y los que cambian:

<details>
<summary><code>pasos\paso8\app\src\main\java\dam\valora\PantallaPesos.kt</code></summary>

```kotlin
package dam.valora

import android.util.Log
import androidx.compose.foundation.layout.Column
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
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import kotlinx.coroutines.launch

// Los tres pesos, en este orden: docente, materiales y clases
val CLAVES_PESO = listOf("docente", "materiales", "clases")
val NOMBRES_PESO = listOf("Docente", "Materiales", "Clases")

// Los tres pesos guardados, como estado: cambian solos cuando se guarda uno nuevo
@Composable
fun rememberPesos(): List<Int> {
    val context = LocalContext.current
    return CLAVES_PESO.map { clave ->
        remember(clave) { leerPeso(context, clave) }.collectAsState(initial = 1).value
    }
}

// La pantalla de los pesos: una FilaPeso para cada nota
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaPesos(onVolver: () -> Unit) {
    val context = LocalContext.current
    val alcance = rememberCoroutineScope()
    val pesos = rememberPesos()
    Log.d("valora", "pesos: leer $pesos")
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Pesos") },
                navigationIcon = {
                    IconButton(onClick = onVolver) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                }
            )
        }
    ) { innerPadding ->
        Column(modifier = Modifier.padding(innerPadding).padding(16.dp)) {
            for (i in CLAVES_PESO.indices) {
                FilaPeso(nombre = NOMBRES_PESO[i], peso = pesos[i], onChanged = { nuevo ->
                    Log.d("valora", "pesos: guardar ${CLAVES_PESO[i]} $nuevo")
                    alcance.launch { guardarPeso(context, CLAVES_PESO[i], nuevo) }
                })
            }
        }
    }
}
```

</details>

<details>
<summary><code>pasos\paso8\app\src\main\java\dam\valora\Valoracion.kt</code></summary>

```kotlin
package dam.valora

import androidx.room.Entity
import androidx.room.PrimaryKey
import java.util.Locale

// Una valoración de un módulo: tres notas de 1 a 5 y un comentario.
// Es también la entidad de Room: la tabla «valoraciones», una fila por valoración
@Entity(tableName = "valoraciones")
data class Valoracion(
    val modulo: String,
    val docente: Int,
    val materiales: Int,
    val clases: Int,
    val comentario: String,
    @PrimaryKey(autoGenerate = true) val id: Int = 0 // el id lo pone la base de datos
)

// La media de unas notas, con un decimal; «—» si no hay ninguna
fun media(notas: List<Int>): String =
    if (notas.isEmpty()) "—" else String.format(Locale.ROOT, "%.1f", notas.average())

// La media global: en cada valoración, cada nota cuenta tantas veces como su peso; «—» si no hay ninguna
fun mediaGlobal(valoraciones: List<Valoracion>, pesos: List<Int>): String {
    if (valoraciones.isEmpty()) return "—"
    val total = pesos.sum().toDouble()
    val notas = valoraciones.map {
        (it.docente * pesos[0] + it.materiales * pesos[1] + it.clases * pesos[2]) / total
    }
    return String.format(Locale.ROOT, "%.1f", notas.average())
}
```

</details>

<details>
<summary><code>pasos\paso8\app\src\main\java\dam\valora\MainActivity.kt</code></summary>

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
import androidx.compose.material3.TextButton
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

// El ViewModel, las tres pantallas y cómo se pasa de una a otra
@Composable
fun ValoraApp(viewModel: ValoraViewModel = viewModel()) {
    val uiState by viewModel.uiState.collectAsState()
    val pesos = rememberPesos()
    val navController = rememberNavController()
    NavHost(navController = navController, startDestination = "lista") {
        composable("lista") {
            PantallaLista(
                onElegido = { modulo ->
                    Log.d("valora", "lista: toque en $modulo")
                    navController.navigate("detalle/$modulo")
                },
                onPesos = { navController.navigate("pesos") }
            )
        }
        composable("detalle/{modulo}") { entrada ->
            val modulo = entrada.arguments?.getString("modulo") ?: ""
            PantallaDetalle(
                modulo = modulo,
                valoraciones = uiState.de(modulo),
                pesos = pesos,
                onEnviar = viewModel::enviar,
                onVolver = { navController.popBackStack() }
            )
        }
        composable("pesos") {
            PantallaPesos(onVolver = { navController.popBackStack() })
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaLista(onElegido: (String) -> Unit, onPesos: () -> Unit) {
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Valora") },
                actions = {
                    TextButton(onClick = onPesos) { Text("Pesos") }
                }
            )
        }
    ) { innerPadding ->
        ListaModulos(onElegido = onElegido, modifier = Modifier.padding(innerPadding))
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaDetalle(
    modulo: String,
    valoraciones: List<Valoracion>,
    pesos: List<Int>,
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
            pesos = pesos,
            onEnviar = onEnviar,
            modifier = Modifier.padding(innerPadding)
        )
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `remember(clave) { leerPeso(context, clave) }.collectAsState(initial = 1).value` | Cada peso, como estado que cambia solo |
| `alcance.launch { guardarPeso(context, CLAVES_PESO[i], nuevo) }` | Guarda el peso nuevo |
| `val total = pesos.sum().toDouble()` | La suma de los pesos, con decimales para dividir |
| `val pesos = rememberPesos()`, en `ValoraApp` | Los pesos de ahora, para el detalle |
| `composable("pesos") { PantallaPesos(…) }` | La tercera pantalla |
| `TextButton(onClick = onPesos) { Text("Pesos") }` | El botón de la barra |

4. Pulsa ▶ y haz lo mismo que en el paso 3, desde el punto 3.

**Comprueba que…**

- el resumen de SI dice `Global: 4.0` con los pesos en 1, y `Global: 4.4` con **Materiales** en 3;
- en Logcat, al pulsar **+** en Materiales, `pesos: guardar materiales 2` y `pesos: leer [1, 2, 1]`;
- después de **Stop** y ▶, **Pesos** sigue con `Materiales: 3`.

---

## Paso 9 · Las publicadas y agitar para recargar

**Qué se consigue.** Lo mismo que en el paso 4, en Compose.

**Lo que hay que saber.**

- `Descarga.kt` y `Sacudidas.kt` son los de `descarga-android` y `sensores-android`, con `package dam.valora` ([UD3, apartados 5](../../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json) y [7](../../UD3-persistencia-y-servicios/apuntes.md#7-sensores)).
- `Publicadas` guarda un contador, `recargas`: `AlAgitar` y el botón **Recargar** lo suben. Cada `LineaPublicada` descarga su evaluación en un `LaunchedEffect(recargas)`, como `PantallaDescarga` con su evaluación: al cambiar el contador, se vuelve a descargar.
- El texto de cada línea se guarda con `rememberSaveable(recargas)`. Al entrar en un módulo, la lista sale de la pantalla; al volver, Compose la crea otra vez y recupera el texto guardado, y si ya no dice `cargando…`, no se descarga de nuevo. Así se comporta como en Flutter, donde la lista sigue debajo del detalle. En cada recarga, el texto vuelve a empezar en `cargando…` ([UD2, apartado 5](../../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- `PantallaLista` pone `Publicadas` encima de la lista, en una `Column`.
- Los archivos de Gradle añaden Retrofit y kotlinx.serialization (con su plugin), y el manifiesto, `INTERNET`.

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso9\* . -Recurse -Force
   ```

   Añade `Descarga.kt`, `Sacudidas.kt` y `Publicadas.kt`, y cambia los archivos de Gradle, el manifiesto y `MainActivity.kt`.
2. Pulsa **Sync Now**.
3. Lee el archivo nuevo:

<details>
<summary><code>pasos\paso9\app\src\main\java\dam\valora\Publicadas.kt</code></summary>

```kotlin
package dam.valora

import android.util.Log
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Card
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import java.io.IOException
import retrofit2.HttpException

// Las valoraciones publicadas de las tres evaluaciones; se recargan al agitar el móvil o con Recargar
@Composable
fun Publicadas(modifier: Modifier = Modifier) {
    var recargas by rememberSaveable { mutableIntStateOf(0) }
    AlAgitar(onSacudida = {
        Log.d("valora", "sensor: sacudida")
        recargas++
    })
    Card(modifier = modifier.fillMaxWidth().padding(8.dp)) {
        Column(modifier = Modifier.padding(horizontal = 8.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text("Publicadas", modifier = Modifier.weight(1f))
                TextButton(onClick = { recargas++ }) { Text("Recargar") }
            }
            for (n in 1..3) {
                LineaPublicada(evaluacion = n, recargas = recargas)
            }
        }
    }
}

// Una evaluación: se descarga al mostrarse la primera vez y cada vez que cambia recargas
@Composable
fun LineaPublicada(evaluacion: Int, recargas: Int) {
    // rememberSaveable(recargas): el texto se guarda al ir a otra pantalla y vuelve al regresar,
    // así que no se descarga otra vez, como en Flutter; en cada recarga, empieza en «cargando…»
    var texto by rememberSaveable(recargas) { mutableStateOf("cargando…") }
    LaunchedEffect(recargas) {
        if (texto != "cargando…") return@LaunchedEffect // ya está descargada
        val estado = try {
            Estado.Datos(descargarNotas(evaluacion))
        } catch (e: HttpException) {
            Estado.Error("código ${e.code()}")
        } catch (e: IOException) {
            Estado.Error("sin conexión")
        }
        texto = when (estado) {
            Estado.Cargando -> "cargando…"
            is Estado.Error -> "error (${estado.mensaje})"
            is Estado.Datos -> "${estado.notas.size} valoraciones, media ${media(estado.notas)}"
        }
    }
    Log.d("valora", "publicadas: ${evaluacion}ª evaluación: $texto")
    Text("${evaluacion}ª evaluación: $texto")
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var recargas by rememberSaveable { mutableIntStateOf(0) }` | Cuántas veces se ha recargado |
| `AlAgitar(onSacudida = { … recargas++ })` | Al agitar, una recarga más |
| `LineaPublicada(evaluacion = n, recargas = recargas)` | Una línea por evaluación |
| `var texto by rememberSaveable(recargas) { … }` | El texto de la línea, que se recupera al volver del detalle |
| `LaunchedEffect(recargas) { if (texto != "cargando…") … }` | La descarga: la primera vez y en cada recarga, pero no al volver del detalle |
| `Text("${evaluacion}ª evaluación: $texto")` | El estado de esa evaluación |

4. Pulsa ▶ y haz lo mismo que en el paso 4, desde el punto 4.

**Comprueba que…**

- al abrir, `1ª evaluación: 13 valoraciones, media 3.8`, `2ª evaluación: 13 valoraciones, media 4.4` y `3ª evaluación: error (código 404)`;
- al agitar, en Logcat `sensor: sacudida`, tres líneas `cargando…` y otra vez los datos;
- al entrar en SI y volver, las tres siguen con sus datos y en Logcat no sale ningún `cargando…`: no se descargan otra vez;
- en modo avión, `error (sin conexión)` en las tres, y la app sigue funcionando.

---

## Paso 10 · Valorar desde el centro y el recordatorio

**Qué se consigue.** Lo mismo que en el paso 5, en Compose.

**Lo que hay que saber.**

- `Ubicacion.kt` y `Aviso.kt` son los de `ubicacion-android` y `aviso-android`, con `package dam.valora` ([UD3, apartados 8](../../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación) y [9](../../UD3-persistencia-y-servicios/apuntes.md#9-notificaciones-y-segundo-plano)).
- `ComprobarCentro` es `PantallaUbicacion` convertida en componente, con su lanzador del permiso; avisa con `onComprobado(true)` o `false`. `DetalleValora` guarda solo ese sí o no, en `rememberSaveable`, y lo añade a `enabled` de **Enviar**.
- `BotonRecordatorio` es el botón de `aviso-android`, en la barra de la lista (`actions`). La respuesta sale en un **`Toast`**, un mensaje corto de Android que desaparece solo.
- Los archivos de Gradle añaden play-services-location y WorkManager, y el manifiesto, los permisos de ubicación y de notificaciones.

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso10\* . -Recurse -Force
   ```

   Añade `Ubicacion.kt`, `Aviso.kt`, `ComprobarCentro.kt` y `BotonRecordatorio.kt`, y cambia los archivos de Gradle, el manifiesto, `DetalleValora.kt` y `MainActivity.kt` (`BotonRecordatorio()` en `actions`).
2. Pulsa **Sync Now**.
3. Lee los archivos nuevos y el detalle:

<details>
<summary><code>pasos\paso10\app\src\main\java\dam\valora\ComprobarCentro.kt</code></summary>

```kotlin
package dam.valora

import android.util.Log
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.layout.Column
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import java.util.Locale

// El botón que comprueba si se está en el centro (a 1 km o menos) y avisa con onComprobado.
// La posición solo se usa aquí, para calcular la distancia: no se guarda ni sale de esta función
@Composable
fun ComprobarCentro(onComprobado: (Boolean) -> Unit, modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var texto by rememberSaveable { mutableStateOf("Solo se puede valorar desde el centro") }

    fun medir() {
        texto = "Buscando…"
        pedirPosicion(context) { posicion ->
            if (posicion == null) {
                texto = "No se sabe dónde estás"
                onComprobado(false)
            } else {
                val km = kmAlCentro(posicion.latitude, posicion.longitude)
                val distancia = String.format(Locale.ROOT, "%.1f", km)
                Log.d("valora", "centro: a $distancia km")
                texto = if (km <= 1) "En el centro" else "A $distancia km: solo se puede valorar desde el centro"
                onComprobado(km <= 1)
            }
        }
    }

    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { respuesta ->
        val concedido = respuesta.values.any { it }
        Log.d("valora", "centro: permiso ${if (concedido) "concedido" else "denegado"}")
        if (concedido) {
            medir()
        } else {
            texto = "Sin permiso de ubicación no se puede valorar"
            onComprobado(false)
        }
    }

    Column(modifier = modifier) {
        OutlinedButton(onClick = {
            if (tienePermisoUbicacion(context)) {
                Log.d("valora", "centro: permiso concedido")
                medir()
            } else {
                pedirPermiso.launch(PERMISOS_UBICACION)
            }
        }) {
            Text("Comprobar ubicación")
        }
        Text(texto)
    }
}
```

</details>

<details>
<summary><code>pasos\paso10\app\src\main\java\dam\valora\BotonRecordatorio.kt</code></summary>

```kotlin
package dam.valora

import android.Manifest
import android.os.Build
import android.util.Log
import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.ui.platform.LocalContext

// El botón de la barra que programa el recordatorio para valorar, a los 10 segundos
@Composable
fun BotonRecordatorio() {
    val context = LocalContext.current

    fun programar() {
        programarAviso(context, 10)
        Log.d("valora", "recordatorio: en 10 s")
        Toast.makeText(context, "Recordatorio programado: llega en 10 segundos", Toast.LENGTH_SHORT).show()
    }

    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { concedido ->
        Log.d("valora", "recordatorio: permiso ${if (concedido) "concedido" else "denegado"}")
        if (concedido) {
            programar()
        } else {
            Toast.makeText(context, "Sin permiso de notificaciones", Toast.LENGTH_SHORT).show()
        }
    }

    TextButton(onClick = {
        // Desde Android 13 (API 33) hay que pedir el permiso; antes, no
        if (Build.VERSION.SDK_INT >= 33) {
            pedirPermiso.launch(Manifest.permission.POST_NOTIFICATIONS)
        } else {
            programar()
        }
    }) {
        Text("Recordar")
    }
}
```

</details>

<details>
<summary><code>pasos\paso10\app\src\main\java\dam\valora\DetalleValora.kt</code></summary>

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
    pesos: List<Int>,
    onEnviar: (Valoracion) -> Unit,
    modifier: Modifier = Modifier
) {
    var docente by rememberSaveable { mutableStateOf(0) }
    var materiales by rememberSaveable { mutableStateOf(0) }
    var clases by rememberSaveable { mutableStateOf(0) }
    var texto by rememberSaveable { mutableStateOf("") }
    var error by rememberSaveable { mutableStateOf<String?>(null) }
    var enCentro by rememberSaveable { mutableStateOf(false) } // lo único que se queda de la ubicación
    Log.d("valora", "detalle: $modulo, valoraciones ${valoraciones.size}")
    Column(
        modifier = modifier
            .fillMaxSize()
            .verticalScroll(rememberScrollState())
            .padding(16.dp)
    ) {
        Text(modulo, fontSize = 32.sp)
        Resumen(valoraciones = valoraciones, pesos = pesos)
        HorizontalDivider()
        Text("Docente")
        Estrellas(nota = docente, onChanged = { docente = it })
        Text("Materiales")
        Estrellas(nota = materiales, onChanged = { materiales = it })
        Text("Clases")
        Estrellas(nota = clases, onChanged = { clases = it })
        CampoComentario(texto = texto, error = error, onTextoChange = { texto = it })
        ComprobarCentro(onComprobado = { enCentro = it })
        Button(
            enabled = docente > 0 && materiales > 0 && clases > 0 && enCentro,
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

| Pieza | Qué hace |
|---|---|
| `onComprobado(km <= 1)` | Avisa solo con sí o no; la posición se queda en la función |
| `var enCentro by rememberSaveable { mutableStateOf(false) }` | Lo único que se queda de la ubicación |
| `ComprobarCentro(onComprobado = { enCentro = it })` | El componente, en el detalle |
| `enabled = docente > 0 && materiales > 0 && clases > 0 && enCentro` | **Enviar**, solo con las notas y desde el centro |
| `Toast.makeText(context, "…", Toast.LENGTH_SHORT).show()` | El mensaje corto de la respuesta |

4. Pulsa ▶ y haz lo mismo que en el paso 5, desde el punto 4.

**Comprueba que…**

- **Enviar** está gris hasta comprobar la ubicación; desde Madrid, `A 487.2 km: solo se puede valorar desde el centro`;
- desde el centro, `En el centro` y **Enviar** activo, como en la imagen de la introducción; en Logcat, `centro: permiso concedido`, `centro: a 0.0 km`, `enviar: SI 4 5 3`, `validación: correcto` y `detalle: SI, valoraciones …`, en ese orden;
- con **Recordar**, `Recordatorio programado: llega en 10 segundos` y, con la app cerrada, la notificación a los 10 segundos;
- en el **Database Inspector**, la tabla `valoraciones` sigue teniendo las mismas columnas: ni la posición ni la distancia.

---

## Paso 11 · Comparar las dos versiones

**Qué se consigue.** Ver dónde está cada cosa en las dos apps y en qué se diferencian.

**Lo que hay que saber.**

- Las piezas son las mismas y en los mismos archivos. Lo que cambia es lo mismo que en las miniapps: quién vuelve a leer después de guardar, cómo se piden los permisos y cómo se repite una descarga ([UD3, apuntes](../../UD3-persistencia-y-servicios/apuntes.md)).

**Qué hay que hacer.**

1. Abre a la vez `valoraciones_bd.dart` y `ValoraBd.kt`, `publicadas.dart` y `Publicadas.kt`, y `comprobar_centro.dart` y `ComprobarCentro.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `valora-flutter` | `valora-android` |
|---|---|---|
| Las valoraciones | sqflite: `ValoracionesBd`, abierta en `main` | Room: la entidad `Valoracion`, `ValoracionDao` y `ValoraBd` |
| Después de enviar | `DetalleValora` inserta y vuelve a leer | El ViewModel inserta; el `Flow` avisa y el `uiState` cambia |
| Los pesos | shared_preferences; se leen al tocar un módulo | DataStore; `rememberPesos` los tiene siempre al día |
| La pantalla Pesos | `Navigator.push(… PantallaPesos())` | La ruta `pesos` del `NavHost` |
| Las publicadas | Tres `Future` y tres `FutureBuilder` | Un contador `recargas` y tres `LaunchedEffect(recargas)` |
| Al volver del detalle | La lista sigue debajo: no se descarga nada | La lista se crea otra vez y recupera el texto (`rememberSaveable`): tampoco se descarga |
| Agitar | `escucharSacudidas`, en `initState` / `dispose` | `AlAgitar`, con `DisposableEffect` |
| El permiso de ubicación | `await pedirPermisoUbicacion()` | Un lanzador con `RequestMultiplePermissions` |
| Lo que se guarda de la ubicación | `_enCentro`, un `bool` | `enCentro`, un `Boolean` |
| El recordatorio | workmanager y flutter_local_notifications; un `SnackBar` | WorkManager y `NotificationCompat`; un `Toast` |
| Al cerrar la app | Siguen las valoraciones y los pesos | Siguen las valoraciones y los pesos |

**Comprueba que…** en las dos apps, la misma valoración de SI (4, 5 y 3, `Buenos ejemplos`, desde el centro) da el mismo resumen y los mismos mensajes, en el mismo orden, y sigue ahí al cerrar y abrir la app. Solo la distancia desde fuera del centro puede cambiar una décima (desde Madrid, `487.1 km` en Flutter y `487.2 km` en Android): geolocator la calcula sobre una esfera, y `Location.distanceBetween`, sobre la forma real de la Tierra, un poco achatada, como en `ubicacion`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `Copy-Item` no encuentra `pasos\pasoN` | La terminal no está en la carpeta del proyecto: `cd C:\dam\pmdm\valora-flutter` o `cd C:\dam\pmdm\valora-android` |
| `Expand-Archive` dice que ya existen las carpetas | Están las del proyecto 1: cámbiales el nombre y vuelve a descomprimir |
| `Target of URI doesn't exist: 'package:…'` en Flutter | Falta `flutter pub get` después de copiar (pasos 2 a 5) |
| `MissingPluginException` en Flutter | Hay paquetes nuevos: **Stop** y **Run**, no basta el *hot reload* |
| Algo en rojo en Android después de copiar | Falta **Sync Now**: los archivos de Gradle han cambiado (pasos 7 a 10) |
| Las valoraciones desaparecen al cerrar la app | La app no está en el paso 2 (o 7): mira que `valoraciones_bd.dart` (o `ValoraBd.kt`) exista |
| Las publicadas siempre dan `error (sin conexión)` | El emulador está en modo avión, o falta el permiso `INTERNET` en el manifiesto (pasos 4 y 9) |
| **Enviar** no se activa | Faltan notas, o no se ha comprobado la ubicación desde el centro: `$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu geo fix -8.5446 42.8806` (paso 5) |
| Sale el diálogo **Location Accuracy** | **Turn on** (como en `ubicacion`) |
| El recordatorio no llega | Se cerró la app con **Force stop**: ciérrala desde las recientes |

---

## Lista final de comprobaciones

Con `valora-flutter` igual que `pasos\paso5` y `valora-android` igual que `pasos\paso10`:

| Nº | Comprobación | Paso |
|---|---|---|
| 1 | En `valora-flutter`, `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!` | 5 |
| 2 | En `valora-android`, *Build* termina con `BUILD SUCCESSFUL` | 10 |
| 3 | Una valoración enviada sigue en el resumen de su módulo al cerrar la app y volver a abrirla | 2 y 7 |
| 4 | Los tres pesos se cambian en **Pesos**, de 1 a 5, y siguen igual al cerrar y abrir la app | 3 y 8 |
| 5 | Con 4, 5 y 3, el resumen dice `Global: 4.0` con los pesos en 1 y `Global: 4.4` con **Materiales** en 3 | 3 y 8 |
| 6 | **Publicadas** muestra la 1ª (13, media 3.8), la 2ª (13, media 4.4) y la 3ª con `error (código 404)` | 4 y 9 |
| 7 | En modo avión, las tres evaluaciones dicen `error (sin conexión)` y la app sigue funcionando | 4 y 9 |
| 8 | Al agitar el emulador (o con **Recargar**), las publicadas se vuelven a descargar, y la consola escribe `sensor: sacudida` al agitar | 4 y 9 |
| 9 | **Enviar** está desactivado hasta comprobar la ubicación, y desde Madrid sigue desactivado, con la distancia y `solo se puede valorar desde el centro` | 5 y 10 |
| 10 | Si se deniega el permiso de ubicación, el detalle dice `Sin permiso de ubicación no se puede valorar` y la app sigue funcionando | 5 y 10 |
| 11 | Con **Recordar** y el permiso, la notificación **Recordatorio** llega a los 10 segundos con la app cerrada | 5 y 10 |
| 12 | La tabla `valoraciones` tiene solo `id`, `modulo`, las tres notas y `comentario`: ni la posición ni la distancia | 2 y 7 |

---

## Calificación

No se entrega ningún archivo: el proyecto se califica en el ordenador de cada estudiante, al terminarlo.

- **Qué se comprueba:** las dos apps terminadas, `C:\dam\pmdm\valora-flutter` y `C:\dam\pmdm\valora-android`: se ejecutan en el emulador y se hacen las 12 comprobaciones de la [lista final](#lista-final-de-comprobaciones) (la mitad de la nota de la A2).
- **Cuándo:** en la semana 10 del [plan](../../README.md#plan-semanal).
- **Preguntas:** después, se responden por escrito 4 preguntas sobre el diseño de la app (la otra mitad de la nota). Tratan de qué se guarda en la base de datos y qué en las preferencias, y por qué; de los tres estados de la descarga; de cuándo se escucha el acelerómetro y cuándo se deja de escuchar, y de los permisos que pide la app y qué hace con la ubicación.
