# PMDM · Proyecto 3 · valora

**Para descargar:** la [plantilla](valora-3-plantilla.zip), con los dos proyectos de partida y lo que hace falta en todos los pasos, y el [proyecto terminado](valora-3-terminado.zip), para compararlo con el propio al final.

## Introducción

**`valora`** es la app del [proyecto 2](../2-valora/guia.md): las valoraciones guardadas en el móvil, los pesos, las publicadas de cada evaluación, valorar solo desde el centro y el recordatorio. Este proyecto parte de esa app terminada, le añade lo que se ha hecho en las miniapps de la UD4 y cierra el ciclo de una app:

- al **enviar** una valoración, suena el «ding» de `sonido`;
- el botón **Enviar crece un poco** cuando se activa (con las tres notas y desde el centro), con la animación de `animacion`, y vuelve a su tamaño al enviar;
- se genera el **APK de depuración** (APK, *Android Package*), se instala con `adb` (*Android Debug Bridge*) como en un móvil real y se sigue el flujo en **Logcat**;
- cada proyecto lleva su **documentación**, un `README.md`.

| `valora-flutter`: SI, desde el centro, con **Enviar** activo y más grande | `valora-android`: lo mismo |
|---|---|
| ![valora-flutter en el emulador: el detalle de SI con 4, 5 y 3, «Buenos ejemplos», «En el centro» y el botón Enviar, centrado y más grande](img/valora-flutter.png) | ![valora-android en el emulador: el detalle de SI con 4, 5 y 3, «Buenos ejemplos», «En el centro» y el botón Enviar, más grande](img/valora-android.png) |

Este proyecto **no explica nada nuevo**: las piezas de las miniapps se usan **tal cual**, en su archivo; generar el APK, instalarlo y leer Logcat se hacen como en el [paso 8 de `sonido`](../../UD4-multimedia/miniapps/01-sonido.md#paso-8--el-apk-de-depuración-y-logcat), y documentar está en los apuntes.

| Pieza | De dónde viene | Para qué se usa en `valora` |
|---|---|---|
| `reproducirSonido` y `ding.wav` | [`sonido`](../../UD4-multimedia/miniapps/01-sonido.md) | El sonido al enviar |
| `Crecer` | [`animacion`](../../UD4-multimedia/miniapps/02-animacion.md) | **Enviar**, que crece al activarse |
| El APK de depuración | [`sonido`, paso 8](../../UD4-multimedia/miniapps/01-sonido.md#paso-8--el-apk-de-depuración-y-logcat) | Instalar la app sin **Run**, como en un móvil real |
| Logcat | [`sonido`, paso 8](../../UD4-multimedia/miniapps/01-sonido.md#paso-8--el-apk-de-depuración-y-logcat) | Seguir el flujo de la app instalada |
| El `README.md` | [UD4, apartado 10](../../UD4-multimedia/apuntes.md#10-documentar) | La documentación de cada proyecto |

Lo que se escribe para `valora` es poco: una línea en el detalle para el sonido, el componente **`BotonEnviar`** (el botón **Enviar** dentro de `Crecer`) y la documentación. Se hace dos veces, como siempre: **`valora-flutter`** (pasos 1 a 5) y **`valora-android`** (pasos 6 a 10), y al final se comparan (paso 11).

### Sin foto ni vídeo

La foto de [`camara`](../../UD4-multimedia/miniapps/03-camara.md) y el vídeo de [`video`](../../UD4-multimedia/miniapps/04-video.md) no entran en `valora`. Las valoraciones son **anónimas**: en la tabla solo están el módulo, las tres notas y el comentario. Una foto del aula o un vídeo podrían mostrar a personas o decir quién ha valorado, y guardarlos iría contra la **minimización de datos** del proyecto 2: pedir y conservar solo lo imprescindible ([UD3, apartado 8](../../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación)).

Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), las del proyecto 2 y audioplayers 6.8.1
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, las del proyecto 2
Emulador Pixel 9 con Android 17 (API 37), con Google Play
```

### El flujo

Al valorar SI desde el centro pasa lo mismo que en el proyecto 2, con dos cosas más:

1. **Se tocan las notas y se comprueba la ubicación**, como en el proyecto 2. En cuanto están las tres notas y `En el centro`, **Enviar** se activa y **crece** en medio segundo; al terminar, `Crecer` avisa.
2. **Se pulsa Enviar.** Se valida, se inserta en la base de datos y se vuelve a leer, como en el proyecto 2; **suena el «ding»**, y las notas vuelven a 0.
3. Con las notas a 0, **Enviar** se desactiva y **vuelve a su tamaño**, y `Crecer` avisa otra vez. El aviso del sonido llega cuando acaba, después.

```
3 notas y En el centro ──► Enviar activo ──► crece (medio segundo) ──► aviso: activo
Enviar ──► validar ──► insertar ──► leer ──► Resumen (1 valoración)
       └─► sonar ─ ─ ─ (medio segundo) ─ ─ ─► aviso: sonido terminado
       └─► notas a 0 ──► Enviar inactivo ──► encoge ──► aviso: inactivo
```

En la consola, al valorar SI con 4, 5 y 3 desde el centro, salen, en este orden,

```
lista: toque en SI
detalle: SI, valoraciones 0
centro: permiso concedido
centro: a 0.0 km
animación: Enviar activo
enviar: SI 4 5 3
validación: correcto
detalle: SI, valoraciones 1
animación: Enviar inactivo
sonido: terminado
```

Entre ellas salen más líneas `detalle` (una cada vez que se vuelve a dibujar) y, al abrir la app, las de `publicadas`.

### Cómo se trabaja con la plantilla

La [plantilla](valora-3-plantilla.zip) tiene las dos apps del proyecto 2 terminadas, con una carpeta `pasos`, como entonces:

```
valora-flutter        valora-flutter del proyecto 2, terminado
└── pasos
    ├── paso2         los archivos que cambian, tal como quedan al final del paso 2
    ├── paso3         … del paso 3
    └── paso5         … del paso 5: la app terminada, con su README.md
valora-android        valora-android del proyecto 2, terminado
└── pasos
    ├── paso7, paso8
    └── paso10        la app terminada, con su README.md
```

- `pasos\pasoN\` tiene **todos los archivos que se han tocado hasta el paso N, tal como quedan al final de ese paso**. En cada paso se copian a su sitio con una orden de PowerShell, que sustituye los que había.
- **El proyecto se recorre en orden: cada paso parte de cómo queda el anterior, y cada carpeta `pasos\pasoN` acumula todo lo anterior de su app.** Cada app empieza con la plantilla recién descomprimida, en su primer paso. Para retomarla en otro paso (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), basta copiar la carpeta de `pasos` más reciente anterior a ese paso: desde la carpeta de esa app, `Copy-Item pasos\pasoK\* . -Recurse -Force`, con K el número de esa carpeta, y después `flutter pub get` en Flutter o **Sync Now** en Android. Por ejemplo, para retomar en el paso 5 se copia `pasos\paso3`, y en el paso 10, `pasos\paso8`. Si esa app no tiene ninguna carpeta anterior a ese paso, se parte de la plantilla recién descomprimida. Los pasos 1, 4, 6, 9 y 11 no tienen carpeta: no cambian código (el 4 y el 9 generan el APK y leen Logcat). Desde ahí se hace ese paso y los siguientes, en orden.
- En cada paso, los desplegables muestran los archivos nuevos y los que más cambian; las piezas de las miniapps no se repiten: son las mismas.
- Si ya están en `C:\dam\pmdm` las carpetas del proyecto 2, cámbiales el nombre antes de descomprimir (por ejemplo, `valora-flutter-a2`).

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Abrir `valora-flutter`

**Qué se consigue.** La plantilla descomprimida y `valora-flutter` funcionando como al final del proyecto 2.

**Lo que hay que saber.**

- Es la app del proyecto 2, sin cambios ([proyecto 2, paso 5](../2-valora/guia.md#paso-5--valorar-desde-el-centro-y-el-recordatorio)). Al enviar no suena nada, y **Enviar** no cambia de tamaño al activarse: es lo que añaden el sonido y la animación ([UD4, apartados 3](../../UD4-multimedia/apuntes.md#3-reproducir-un-sonido) y [4](../../UD4-multimedia/apuntes.md#4-animaciones)).

**Qué hay que hacer.**

1. Descarga [`valora-3-plantilla.zip`](valora-3-plantilla.zip) en *Descargas* y, en PowerShell:

   ```powershell
   Expand-Archive $HOME\Downloads\valora-3-plantilla.zip -DestinationPath C:\dam\pmdm
   cd C:\dam\pmdm\valora-flutter
   flutter pub get
   code .
   ```

2. En la terminal de VS Code, `flutter analyze` y `flutter test`.
3. Ejecuta la app en el Pixel 9 y pon el emulador en el centro, desde la terminal de VS Code:

   ```powershell
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu geo fix -8.5446 42.8806
   ```

   En SI, elige 4, 5 y 3, escribe `Buenos ejemplos` y pulsa **Comprobar ubicación**.

**Comprueba que…** `flutter analyze` dice `No issues found!`, `flutter test` termina con `All tests passed!`, y **Enviar** se activa sin cambiar de tamaño y, al pulsarlo, no suena nada: es lo que cambia en los pasos 2 y 3.

---

## Paso 2 · Un sonido al enviar

**Qué se consigue.** Al enviar una valoración, suena el «ding».

**Lo que hay que saber.**

- `sonido.dart` y `assets/ding.wav` son los de `sonido-flutter`, tal cual ([UD4, apartado 3](../../UD4-multimedia/apuntes.md#3-reproducir-un-sonido)). `pubspec.yaml` añade audioplayers y declara el sonido en `assets`.
- En `_enviar`, después de insertar la valoración, una línea llama a `reproducirSonido`: suena solo si la valoración se ha guardado. `_enviar` no espera al sonido: sigue con la lectura, y el aviso de `sonido: terminado` llega después.

**Qué hay que hacer.**

1. En la terminal de VS Code, en `C:\dam\pmdm\valora-flutter`:

   ```powershell
   Copy-Item pasos\paso2\* . -Recurse -Force
   flutter pub get
   ```

   Añade `lib/sonido.dart` y `assets/ding.wav`, y cambia `detalle_valora.dart` y `pubspec.yaml`.
2. Lee el detalle:

<details>
<summary><code>pasos\paso2\lib\detalle_valora.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'comentario.dart';
import 'comprobar_centro.dart';
import 'estrellas.dart';
import 'resumen.dart';
import 'sonido.dart';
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
      reproducirSonido(() => debugPrint('sonido: terminado')); // el «ding» de enviado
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
| `import 'sonido.dart';` | La pieza de `sonido` |
| `reproducirSonido(() => debugPrint('sonido: terminado'));` | Suena después de guardar; al acabar, escribe el mensaje |

3. `flutter analyze` y `flutter test`, y ejecuta la app (**Stop** y **Run**: hay un paquete nuevo).
4. Valora SI desde el centro, como en el paso 1, y pulsa **Enviar**.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al pulsar **Enviar** se oye el «ding», el resumen pasa a `Valoraciones: 1`, y en la *Debug Console* salen `enviar: SI 4 5 3`, `validación: correcto`, `detalle: SI, valoraciones 1` y `sonido: terminado`, en ese orden;
- si el comentario no es válido (por ejemplo, con un correo: `ana@correo.es`), sale su error, no se guarda nada y no suena.

---

## Paso 3 · Enviar crece al activarse

**Qué se consigue.** **Enviar** crece un poco (1,2 veces) en cuanto se puede pulsar, y vuelve a su tamaño al desactivarse.

**Lo que hay que saber.**

- `crecer.dart` es el de `animacion-flutter`, tal cual ([UD4, apartado 4](../../UD4-multimedia/apuntes.md#4-animaciones)).
- `BotonEnviar` es el botón **Enviar** dentro de `Crecer`, como la estrella en `animacion`: recibe `activo` (las tres notas y en el centro) y lo usa dos veces, para activar el botón y como `grande`. Con `escala: 1.2`, crece un 20 %.
- En el `ListView` del detalle, un botón ocupa todo el ancho, y al crecer se saldría de la pantalla: `Center` lo deja con su ancho.
- El detalle cambia una sola cosa: el `FilledButton` de **Enviar** pasa a ser `BotonEnviar(activo: completo && _enCentro, onPressed: _enviar)`.

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso3\* . -Recurse -Force
   ```

   Añade `crecer.dart` y `boton_enviar.dart`, y cambia `detalle_valora.dart`.
2. Lee el archivo nuevo:

<details>
<summary><code>pasos\paso3\lib\boton_enviar.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'crecer.dart';

// El botón Enviar: crece un poco al activarse, para que se note que ya se puede pulsar
class BotonEnviar extends StatelessWidget {
  const BotonEnviar({super.key, required this.activo, required this.onPressed});

  final bool activo; // si se puede pulsar: las tres notas y en el centro
  final VoidCallback onPressed;

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Crecer(
        grande: activo,
        escala: 1.2,
        alTerminar: () => debugPrint('animación: Enviar ${activo ? 'activo' : 'inactivo'}'),
        child: FilledButton(
          onPressed: activo ? onPressed : null,
          child: const Text('Enviar'),
        ),
      ),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Crecer(grande: activo, escala: 1.2, …)` | Crece un 20 % cuando está activo |
| `alTerminar: () => debugPrint('animación: Enviar …')` | Al terminar de crecer o de encoger, lo escribe |
| `onPressed: activo ? onPressed : null` | Activo solo con las tres notas y en el centro |
| `Center(child: …)` | El botón con su ancho, para que al crecer no se salga |

3. `flutter analyze` y `flutter test`, y ejecuta la app.
4. Valora SI desde el centro y pulsa **Enviar**.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- **Enviar** está gris y de su tamaño hasta tener las tres notas y `En el centro`; entonces se activa, crece poco a poco, como en la imagen de la introducción, y en la *Debug Console* sale `animación: Enviar activo`;
- al pulsar **Enviar**, suena, las notas vuelven a 0, el botón encoge y sale `animación: Enviar inactivo`.

---

## Paso 4 · El APK y Logcat

**Qué se consigue.** El APK de depuración de `valora-flutter`, instalado en el emulador con `adb` y leído en Logcat, sin VS Code de por medio.

**Lo que hay que saber.**

- Se genera, se instala y se lee como en el [paso 8 de `sonido`](../../UD4-multimedia/miniapps/01-sonido.md#paso-8--el-apk-de-depuración-y-logcat): `flutter build apk --debug`, `adb install -r` y `adb logcat -d -s flutter`. Cambia solo la carpeta, `valora-flutter`, y lo que pesa el APK: unos 200 MB ([UD4, apartados 8](../../UD4-multimedia/apuntes.md#8-generar-el-apk) y [9](../../UD4-multimedia/apuntes.md#9-depurar-logcat)).

**Qué hay que hacer.**

1. Para la app en VS Code (**Stop**). En la terminal:

   ```powershell
   flutter build apk --debug
   [math]::Round((Get-Item build\app\outputs\flutter-apk\app-debug.apk).Length / 1MB)
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
   & $adb install -r build\app\outputs\flutter-apk\app-debug.apk
   & $adb logcat -c
   ```

   La segunda orden escribe lo que pesa el APK, en MB: apúntalo para el paso 5.
2. En el emulador, abre **valora-flutter** desde su icono (en la lista de apps) y valora SI desde el centro con 4, 5 y 3.
3. En la terminal:

   ```powershell
   & $adb logcat -d -s flutter
   ```

**Comprueba que…**

- `flutter build apk --debug` termina con `Built build\app\outputs\flutter-apk\app-debug.apk`, y pesa unos 200 MB;
- `adb install -r` termina con `Success`;
- `adb logcat -d -s flutter` muestra, entre otras, las líneas del flujo de la introducción, en el mismo orden, desde `lista: toque en SI` hasta `sonido: terminado`, y también `publicadas: 3ª evaluación: error (código 404)`: un error que la app trata y muestra sin cerrarse.

**Si falla…** Si `adb install` dice `INSTALL_FAILED_UPDATE_INCOMPATIBLE`, la app que hay está firmada con otra clave: desinstálala (`& $adb uninstall dam.valora_flutter`) y vuelve a instalar.

---

## Paso 5 · La documentación

**Qué se consigue.** El `README.md` de `valora-flutter`: qué hace, cómo se ejecuta, cómo se genera el APK, su estructura, sus permisos, cómo se depura y cómo se ha probado.

**Lo que hay que saber.**

- El `README.md` que deja `flutter create` no dice nada de la app. Se sustituye por la documentación del proyecto, en Markdown ([UD4, apartado 10](../../UD4-multimedia/apuntes.md#10-documentar)).
- La tabla de la estructura dice qué hace cada archivo y de qué miniapp viene; la de los permisos, para qué se usa cada uno.
- Una línea se completa a mano: lo que pesa el APK, medido en el paso 4.

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso5\* . -Recurse -Force
   ```

   Sustituye `README.md`.
2. Ábrelo y léelo. En la línea `Tamaño del APK de depuración: ___ MB.`, cambia `___` por el número del paso 4.
3. Pulsa `Ctrl + Mayús + V` para ver el `README.md` como se verá en GitHub.

<details>
<summary><code>pasos\paso5\README.md</code></summary>

```
# valora-flutter

App para valorar los cuatro módulos (PROG, SI, DI y PMDM) con tres notas (docente, materiales y clases) y un comentario. Las valoraciones son anónimas, se guardan en el móvil y solo se pueden enviar desde el centro. Muestra también las valoraciones publicadas de cada evaluación, descargadas de Internet. Es la versión en Flutter; `valora-android` hace lo mismo con Kotlin y Compose.

## Cómo se ejecuta

Con el emulador Pixel 9 en marcha, en la carpeta del proyecto, `flutter pub get` y `flutter run`; o, en VS Code, **Run** encima de `void main()` en `lib/main.dart`.

## Cómo se genera el APK

En la carpeta del proyecto, `flutter build apk --debug`. Deja `build\app\outputs\flutter-apk\app-debug.apk`, firmado con la clave de depuración. Se instala con `adb install -r build\app\outputs\flutter-apk\app-debug.apk`.

Tamaño del APK de depuración: ___ MB.

## Estructura

| Archivo (`lib/`) | Qué hace | De dónde viene |
|---|---|---|
| `main.dart` | Arranca la app, abre la base de datos y tiene la lista y el detalle | Proyecto 1 |
| `lista_modulos.dart`, `estrellas.dart`, `comentario.dart`, `resumen.dart` | La lista de módulos, las estrellas, el comentario con su validación y el resumen | UD2 |
| `valoracion.dart`, `valoraciones_bd.dart` | Una valoración, las medias y la base de datos (sqflite) | Proyectos 1 y 2 |
| `ajustes.dart`, `fila_peso.dart`, `pantalla_pesos.dart` | Los pesos de cada nota (shared_preferences) y su pantalla | UD3 · `ajustes` |
| `descarga.dart`, `sacudidas.dart`, `publicadas.dart` | Las publicadas de Internet (http) y agitar para recargarlas | UD3 · `descarga` y `sensores` |
| `ubicacion.dart`, `comprobar_centro.dart` | Comprobar que se está a 1 km o menos del centro | UD3 · `ubicacion` |
| `aviso.dart`, `boton_recordatorio.dart` | El recordatorio, con workmanager y una notificación | UD3 · `aviso` |
| `sonido.dart` | El sonido al enviar (`assets/ding.wav`, con audioplayers) | UD4 · `sonido` |
| `crecer.dart` | La animación de **Enviar** al activarse | UD4 · `animacion` |
| `detalle_valora.dart` | El detalle de un módulo: resumen, formulario y envío | Proyectos 1 a 3 |

## Permisos

| Permiso | Para qué |
|---|---|
| `INTERNET` | Descargar las valoraciones publicadas |
| `ACCESS_FINE_LOCATION` y `ACCESS_COARSE_LOCATION` | Comprobar que se está en el centro. Se pide al pulsar **Comprobar ubicación**; la posición no se guarda: solo si se está a 1 km o menos |
| `POST_NOTIFICATIONS` | El recordatorio. Se pide al pulsar **Recordar** |

## Cómo se depura

Cada paso del flujo escribe un mensaje con `debugPrint`, con la etiqueta `flutter` en Logcat: se leen con `adb logcat -s flutter`.

Al valorar un módulo salen, en orden, `lista:`, `detalle:`, `centro:`, `enviar:`, `validación:` y `sonido:`; además, `publicadas:`, `sensor:`, `pesos:`, `recordatorio:` y `animación:`.

## Cómo se ha probado

- `flutter analyze`, sin avisos, y `flutter test`: la base de datos guarda y lee las valoraciones de un módulo, y la media global tiene en cuenta los pesos.
- A mano, en el emulador Pixel 9 con Android 17: valorar SI desde el centro (4, 5 y 3) suma una valoración y suena el «ding»; desde Madrid no se puede enviar; **Enviar** crece al activarse; las publicadas se descargan y se recargan al agitar; en modo avión dan error sin cerrar la app; los pesos y las valoraciones siguen al cerrar la app; el recordatorio llega a los 10 segundos con la app cerrada.
```

</details>

**Comprueba que…** la vista previa muestra el título `valora-flutter` y las secciones **Cómo se ejecuta**, **Cómo se genera el APK**, **Estructura**, **Permisos**, **Cómo se depura** y **Cómo se ha probado**, con sus tablas, y que la línea del tamaño tiene el número del paso 4.

---

## Paso 6 · Abrir `valora-android`

**Qué se consigue.** `valora-android` abierto en Android Studio y funcionando como al final del proyecto 2.

**Lo que hay que saber.**

- Es la app del proyecto 2, sin cambios ([proyecto 2, paso 10](../2-valora/guia.md#paso-10--valorar-desde-el-centro-y-el-recordatorio)): sin el sonido ni la animación de **Enviar** ([UD4, apartados 3](../../UD4-multimedia/apuntes.md#3-reproducir-un-sonido) y [4](../../UD4-multimedia/apuntes.md#4-animaciones)).

**Qué hay que hacer.**

1. En Android Studio, *File > Open* → `C:\dam\pmdm\valora-android` → **OK**, y espera a que termine el *Gradle sync*. Si pregunta si confías en el proyecto, **Trust Project**.
2. Pulsa ▶ con el Pixel 9 y valora SI desde el centro.

**Comprueba que…** la app es la del proyecto 2: **Enviar** se activa sin cambiar de tamaño y, al pulsarlo, no suena nada.

---

## Paso 7 · Un sonido al enviar

**Qué se consigue.** Lo mismo que en el paso 2, en Compose.

**Lo que hay que saber.**

- `Sonido.kt` y `res/raw/ding.wav` son los de `sonido-android`, con `package dam.valora` ([UD4, apartado 3](../../UD4-multimedia/apuntes.md#3-reproducir-un-sonido)). `MediaPlayer` es de Android: los archivos de Gradle no cambian.
- `DetalleValora` pide el contexto (`LocalContext.current`) y, en **Enviar**, después de `onEnviar`, llama a `reproducirSonido`: solo suena si el comentario es válido.

**Qué hay que hacer.**

1. En la terminal de Android Studio, en `C:\dam\pmdm\valora-android`:

   ```powershell
   Copy-Item pasos\paso7\* . -Recurse -Force
   ```

   Añade `Sonido.kt` y `res/raw/ding.wav`, y cambia `DetalleValora.kt`.
2. Lee el detalle:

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
import androidx.compose.ui.platform.LocalContext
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
    val context = LocalContext.current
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
                    reproducirSonido(context) { Log.d("valora", "sonido: terminado") } // el «ding» de enviado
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
| `val context = LocalContext.current` | El contexto, que necesita `MediaPlayer` |
| `reproducirSonido(context) { Log.d("valora", "sonido: terminado") }` | Suena después de enviar; al acabar, escribe el mensaje |

3. Pulsa ▶, abre **Logcat** con el filtro `tag:valora` y haz lo mismo que en el paso 2, desde el punto 4.

**Comprueba que…**

- al pulsar **Enviar** se oye el «ding» y el resumen suma una valoración; en Logcat, `enviar: SI 4 5 3`, `validación: correcto`, `detalle: SI, valoraciones …` y `sonido: terminado`, en ese orden;
- con un comentario no válido, no se guarda nada y no suena.

---

## Paso 8 · Enviar crece al activarse

**Qué se consigue.** Lo mismo que en el paso 3, en Compose.

**Lo que hay que saber.**

- `Crecer.kt` es el de `animacion-android`, con `package dam.valora` ([UD4, apartado 4](../../UD4-multimedia/apuntes.md#4-animaciones)).
- `BotonEnviar` es el `Button` de **Enviar** dentro de `Crecer`, con `escala = 1.2f`. En la `Column` del detalle, el botón ya tiene su ancho: no hace falta centrarlo.
- En `DetalleValora`, `Button(enabled = …, onClick = { … }) { Text("Enviar") }` pasa a ser `BotonEnviar(activo = …, onClick = { … })`: lo de dentro de `onClick` no cambia.

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso8\* . -Recurse -Force
   ```

   Añade `Crecer.kt` y `BotonEnviar.kt`, y cambia `DetalleValora.kt`.
2. Lee el archivo nuevo:

<details>
<summary><code>pasos\paso8\app\src\main\java\dam\valora\BotonEnviar.kt</code></summary>

```kotlin
package dam.valora

import android.util.Log
import androidx.compose.material3.Button
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable

// El botón Enviar: crece un poco al activarse, para que se note que ya se puede pulsar
@Composable
fun BotonEnviar(activo: Boolean, onClick: () -> Unit) {
    Crecer(
        grande = activo,
        escala = 1.2f,
        alTerminar = { Log.d("valora", "animación: Enviar ${if (activo) "activo" else "inactivo"}") }
    ) {
        Button(enabled = activo, onClick = onClick) {
            Text("Enviar")
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `Crecer(grande = activo, escala = 1.2f, …)` | Crece un 20 % cuando está activo |
| `alTerminar = { Log.d("valora", "animación: Enviar …") }` | Al terminar de crecer o de encoger, lo escribe |
| `Button(enabled = activo, onClick = onClick)` | Activo solo con las tres notas y en el centro |

3. Pulsa ▶ y haz lo mismo que en el paso 3, desde el punto 4.

**Comprueba que…**

- **Enviar** está gris y de su tamaño hasta tener las tres notas y `En el centro`; entonces crece poco a poco, como en la imagen de la introducción, y en Logcat sale `animación: Enviar activo`;
- al pulsar **Enviar**, suena, el botón encoge y sale `animación: Enviar inactivo`.

---

## Paso 9 · El APK y Logcat

**Qué se consigue.** El APK de depuración de `valora-android`, instalado con `adb`, y el flujo leído en la ventana Logcat, filtrando por etiqueta y por nivel.

**Lo que hay que saber.**

- Se genera, se instala y se lee como en el [paso 8 de `sonido`](../../UD4-multimedia/miniapps/01-sonido.md#paso-8--el-apk-de-depuración-y-logcat): `.\gradlew.bat assembleDebug`, `adb install -r` y la ventana Logcat, ahora con `tag:valora` y `tag:valora level:error`. El APK pesa unos 14 MB ([UD4, apartados 8](../../UD4-multimedia/apuntes.md#8-generar-el-apk) y [9](../../UD4-multimedia/apuntes.md#9-depurar-logcat)).

**Qué hay que hacer.**

1. Para la app (■). En la terminal de Android Studio:

   ```powershell
   .\gradlew.bat assembleDebug
   [math]::Round((Get-Item app\build\outputs\apk\debug\app-debug.apk).Length / 1MB)
   $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"
   & $adb install -r app\build\outputs\apk\debug\app-debug.apk
   ```

   La segunda orden escribe lo que pesa el APK, en MB: apúntalo para el paso 10.
2. En el emulador, abre **valora-android** desde su icono y valora SI desde el centro con 4, 5 y 3.
3. En **Logcat**, con el filtro `tag:valora`, lee los mensajes. Después cambia el filtro a `tag:valora level:error`.

**Comprueba que…**

- `assembleDebug` termina con `BUILD SUCCESSFUL`, y el APK pesa unos 14 MB;
- `adb install -r` termina con `Success`;
- con `tag:valora`, Logcat muestra las líneas del flujo de la introducción, en el mismo orden, cada una con la `D` de su nivel;
- con `tag:valora level:error`, no sale ningún mensaje: la app no ha escrito ningún error.

---

## Paso 10 · La documentación

**Qué se consigue.** El `README.md` de `valora-android`, con las mismas secciones que el de Flutter.

**Lo que hay que saber.**

- El asistente de Android Studio no crea ningún `README.md`: se añade en la raíz del proyecto, junto a `settings.gradle.kts` ([UD4, apartado 10](../../UD4-multimedia/apuntes.md#10-documentar)).

**Qué hay que hacer.**

1. En la terminal:

   ```powershell
   Copy-Item pasos\paso10\* . -Recurse -Force
   ```

   Añade `README.md`.
2. Ábrelo (en la vista **Project** del panel, o con *File > Open*) y, en la línea `Tamaño del APK de depuración: ___ MB.`, cambia `___` por el número del paso 9. Android Studio muestra a la derecha cómo queda.

<details>
<summary><code>pasos\paso10\README.md</code></summary>

```
# valora-android

App para valorar los cuatro módulos (PROG, SI, DI y PMDM) con tres notas (docente, materiales y clases) y un comentario. Las valoraciones son anónimas, se guardan en el móvil y solo se pueden enviar desde el centro. Muestra también las valoraciones publicadas de cada evaluación, descargadas de Internet. Es la versión en Kotlin con Jetpack Compose; `valora-flutter` hace lo mismo con Flutter.

## Cómo se ejecuta

Se abre la carpeta del proyecto en Android Studio (*File > Open*), se espera al *Gradle sync* y se pulsa ▶ con el emulador Pixel 9.

## Cómo se genera el APK

En la terminal de Android Studio, en la carpeta del proyecto, `.\gradlew.bat assembleDebug`. Deja `app\build\outputs\apk\debug\app-debug.apk`, firmado con la clave de depuración. Se instala con `adb install -r app\build\outputs\apk\debug\app-debug.apk`.

Tamaño del APK de depuración: ___ MB.

## Estructura

| Archivo (`app/src/main/java/dam/valora/`) | Qué hace | De dónde viene |
|---|---|---|
| `MainActivity.kt` | La actividad, la navegación (`NavHost`) y las pantallas de la lista y del detalle | Proyecto 1 |
| `ListaModulos.kt`, `Estrellas.kt`, `Comentario.kt`, `Resumen.kt` | La lista de módulos, las estrellas, el comentario con su validación y el resumen | UD2 |
| `Valoracion.kt`, `ValoraBd.kt`, `ValoraViewModel.kt` | La entidad, el DAO y la base de datos (Room), y el ViewModel | Proyectos 1 y 2 |
| `Ajustes.kt`, `FilaPeso.kt`, `PantallaPesos.kt` | Los pesos de cada nota (DataStore) y su pantalla | UD3 · `ajustes` |
| `Descarga.kt`, `Sacudidas.kt`, `Publicadas.kt` | Las publicadas de Internet (Retrofit) y agitar para recargarlas | UD3 · `descarga` y `sensores` |
| `Ubicacion.kt`, `ComprobarCentro.kt` | Comprobar que se está a 1 km o menos del centro | UD3 · `ubicacion` |
| `Aviso.kt`, `BotonRecordatorio.kt` | El recordatorio, con WorkManager y una notificación | UD3 · `aviso` |
| `Sonido.kt` | El sonido al enviar (`res/raw/ding.wav`, con `MediaPlayer`) | UD4 · `sonido` |
| `Crecer.kt` | La animación de **Enviar** al activarse | UD4 · `animacion` |
| `DetalleValora.kt` | El detalle de un módulo: resumen, formulario y envío | Proyectos 1 a 3 |

## Permisos

| Permiso | Para qué |
|---|---|
| `INTERNET` | Descargar las valoraciones publicadas |
| `ACCESS_FINE_LOCATION` y `ACCESS_COARSE_LOCATION` | Comprobar que se está en el centro. Se pide al pulsar **Comprobar ubicación**; la posición no se guarda: solo si se está a 1 km o menos |
| `POST_NOTIFICATIONS` | El recordatorio. Se pide al pulsar **Recordar** |

## Cómo se depura

Cada paso del flujo escribe un mensaje con `Log.d`, con la etiqueta `valora`: se leen en la ventana **Logcat** con el filtro `tag:valora`, o en la terminal con `adb logcat -s valora`.

Al valorar un módulo salen, en orden, `lista:`, `detalle:`, `centro:`, `enviar:`, `validación:` y `sonido:`; además, `publicadas:`, `sensor:`, `pesos:`, `recordatorio:` y `animación:`.

## Cómo se ha probado

- *Build > Make Project*, sin errores.
- A mano, en el emulador Pixel 9 con Android 17: valorar SI desde el centro (4, 5 y 3) suma una valoración y suena el «ding»; desde Madrid no se puede enviar; **Enviar** crece al activarse; las publicadas se descargan, se recargan al agitar y no se vuelven a descargar al volver del detalle; en modo avión dan error sin cerrar la app; los pesos y las valoraciones siguen al cerrar la app; el recordatorio llega a los 10 segundos con la app cerrada; en el **Database Inspector**, la tabla `valoraciones` no tiene la posición.
```

</details>

**Comprueba que…** la vista previa muestra el título `valora-android` y las seis secciones, con sus tablas, y que la línea del tamaño tiene el número del paso 9.

---

## Paso 11 · Comparar las dos versiones

**Qué se consigue.** Ver dónde está cada cosa nueva en las dos apps y en qué se diferencian.

**Lo que hay que saber.**

- Las piezas son las mismas que en las miniapps, en los mismos archivos; lo que cambia es cómo se genera el APK y dónde se leen los mensajes ([UD4, apuntes](../../UD4-multimedia/apuntes.md)).

**Qué hay que hacer.**

1. Abre a la vez `boton_enviar.dart` y `BotonEnviar.kt`, y los dos `README.md`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `valora-flutter` | `valora-android` |
|---|---|---|
| El sonido | `reproducirSonido(…)` en `_enviar`, después de insertar | `reproducirSonido(context) { … }` en el `onClick`, después de `onEnviar` |
| Dónde está `ding.wav` | `assets/`, declarado en `pubspec.yaml` | `res/raw/` |
| **Enviar**, animado | `BotonEnviar`: `Crecer` con un `FilledButton`, dentro de `Center` | `BotonEnviar`: `Crecer` con un `Button` |
| Generar el APK | `flutter build apk --debug` | `.\gradlew.bat assembleDebug` |
| Dónde queda | `build\app\outputs\flutter-apk\app-debug.apk` | `app\build\outputs\apk\debug\app-debug.apk` |
| Lo que pesa | Unos 200 MB | Unos 14 MB |
| Los mensajes en Logcat | Etiqueta `flutter`, nivel I | Etiqueta `valora`, nivel D |
| La documentación | `README.md`, en lugar del de `flutter create` | `README.md`, nuevo |

**Comprueba que…** en las dos apps, la misma valoración de SI da los mismos mensajes, en el mismo orden, con el sonido y la animación de **Enviar**.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `Copy-Item` no encuentra `pasos\pasoN` | La terminal no está en la carpeta del proyecto: `cd C:\dam\pmdm\valora-flutter` o `cd C:\dam\pmdm\valora-android` |
| `Expand-Archive` dice que ya existen las carpetas | Están las del proyecto 2: cámbiales el nombre y vuelve a descomprimir |
| `MissingPluginException` en Flutter | Hay un paquete nuevo: **Stop** y **Run**, no basta el *hot reload* (paso 2) |
| En Flutter, `Unable to load asset: "assets/ding.wav"` | Falta `flutter pub get` después de copiar el paso 2, o `pubspec.yaml` no es el del paso |
| No se oye nada, pero sale `sonido: terminado` | El sonido se ha reproducido: sube el volumen del emulador y del ordenador |
| **Enviar** no crece | No está activo: faltan notas o comprobar la ubicación desde el centro: `$adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu geo fix -8.5446 42.8806` (paso 1) |
| En Flutter, **Enviar** se sale de la pantalla al crecer | Falta el `Center` de `BotonEnviar` (paso 3) |
| `adb` no se reconoce | Falta definir `$adb` en esa terminal (pasos 4 y 9) |
| `INSTALL_FAILED_UPDATE_INCOMPATIBLE` | La app instalada tiene otra firma: `& $adb uninstall dam.valora_flutter` (o `dam.valora`) y vuelve a instalar |
| `adb logcat -d -s flutter` no muestra nada | Se borró Logcat después de usar la app, o la app no se ha usado: repite el punto 2 del paso 4 |
| Logcat de Android Studio no muestra los mensajes | Arriba de la ventana tiene que estar el Pixel 9; borra el filtro y escribe `tag:valora` |

---

## Lista final de comprobaciones

Con `valora-flutter` igual que `pasos\paso5` y `valora-android` igual que `pasos\paso10`:

| Nº | Comprobación | Paso |
|---|---|---|
| 1 | En `valora-flutter`, `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!` | 5 |
| 2 | En `valora-android`, `assembleDebug` termina con `BUILD SUCCESSFUL` | 9 |
| 3 | Al enviar una valoración válida suena el «ding», y la consola escribe `sonido: terminado` después de `validación: correcto` | 2 y 7 |
| 4 | Con un comentario no válido no se guarda nada y no suena | 2 y 7 |
| 5 | **Enviar** está gris y de su tamaño hasta tener las tres notas y `En el centro`; entonces crece, con `animación: Enviar activo` | 3 y 8 |
| 6 | Al enviar, las notas vuelven a 0 y **Enviar** encoge, con `animación: Enviar inactivo` | 3 y 8 |
| 7 | `sonido.dart`, `crecer.dart`, `Sonido.kt` y `Crecer.kt` son los de las miniapps (en Kotlin, salvo la línea `package`) | 2, 3, 7 y 8 |
| 8 | `flutter build apk --debug` y `.\gradlew.bat assembleDebug` dejan su `app-debug.apk`, de unos 200 MB y unos 14 MB | 4 y 9 |
| 9 | Los dos APK se instalan con `adb install -r` (`Success`), y cada app se abre desde su icono | 4 y 9 |
| 10 | `adb logcat -d -s flutter` y Logcat con `tag:valora` muestran el flujo de valorar SI en el orden de la introducción | 4 y 9 |
| 11 | Cada proyecto tiene su `README.md` con las secciones **Cómo se ejecuta**, **Cómo se genera el APK**, **Estructura**, **Permisos**, **Cómo se depura** y **Cómo se ha probado** | 5 y 10 |
| 12 | Cada `README.md` dice lo que pesa su APK, el número medido en los pasos 4 y 9 | 5 y 10 |

---

## Calificación

No se entrega ningún archivo: el proyecto se califica en el ordenador de cada estudiante, al terminarlo.

- **Qué se comprueba:** las dos apps terminadas, `C:\dam\pmdm\valora-flutter` y `C:\dam\pmdm\valora-android`, con su `README.md`: se ejecutan en el emulador y se hacen las 12 comprobaciones de la [lista final](#lista-final-de-comprobaciones) (la mitad de la nota de la A3).
- **Cuándo:** en la semana 13 del [plan](../../README.md#plan-semanal).
- **Preguntas:** después, se responden por escrito 4 preguntas sobre el diseño de la app (la otra mitad de la nota). Tratan de cuándo se crea y se libera el reproductor del sonido, de qué hace la animación de **Enviar** y qué la pone en marcha, de qué es el APK de depuración y cómo se instala, y de cómo se sigue en Logcat el flujo de una valoración.
