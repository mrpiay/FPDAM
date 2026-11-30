# PMDM · Miniapp · camara

**Para descargar:** los [proyectos terminados](camara.zip), con las carpetas `camara-flutter` y `camara-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`camara`** hace una foto con la **cámara del sistema** y la muestra. Al pulsar **Hacer foto** se abre la app Cámara del móvil; se dispara, se acepta con ✓ y se vuelve a la miniapp, que muestra la foto y, debajo, su formato, su tamaño en píxeles y lo que pesa: `JPEG de 640 × 853 píxeles, 7 KB`. Se hace dos veces: **`camara-flutter`**, con el paquete image_picker, y **`camara-android`**, con un lanzador de Compose.

| `camara-flutter`, tras hacer la foto | `camara-android`, tras hacer la foto |
|---|---|
| ![camara-flutter en el emulador: la foto de la escena virtual (una casa verde) y «JPEG de 640 × 853 píxeles, 7 KB»](../img/camara-flutter.png) | ![camara-android en el emulador: la misma foto, más pixelada, y «JPEG de 180 × 240 píxeles, 3 KB»](../img/camara-android.png) |

El concepto es uno: **capturar una imagen y convertirla**. La miniapp no maneja la cámara: se la pide a la app Cámara del sistema, que hace la foto y se la devuelve. Con ella hace lo que hace cualquier app con una foto: la **convierte a JPEG** (*Joint Photographic Experts Group*) con una calidad, la **guarda** en su carpeta y la **lee** de ese archivo para mostrarla ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)). La pieza, en su propio archivo, es la que convierte y guarda; la pantalla pide la foto y la muestra.

Las dos versiones reciben fotos distintas: en Flutter, image_picker recibe la foto entera y la **reduce** a 640 píxeles de ancho; en Android, la cámara devuelve una **miniatura** (180 × 240 en el emulador). Por eso la foto de Android se ve más pixelada.

En el emulador, la cámara trasera es una **escena virtual**: un escenario en 3D, que sale en la foto (en las imágenes de arriba, una casa verde).

Se da por hecho lo visto en la UD2 y en la UD3 (el lanzador de `ubicacion`). Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), image_picker 1.2.4
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al pulsar **Hacer foto** pasa esto, siempre en este orden:

1. **Se pulsa Hacer foto.** La miniapp pide una foto a Android y espera.
2. **Android abre la app Cámara.** Se dispara y se acepta con ✓ (o se vuelve con «atrás», y no hay foto).
3. **La foto vuelve a la miniapp y se convierte:** en Flutter, image_picker la reduce y la guarda en JPEG; en Android, la miniatura llega como `Bitmap` (un mapa de bits en memoria), y la pieza la guarda en JPEG.
4. **Se lee el JPEG del archivo y se muestra**, con su tamaño en píxeles y lo que pesa.

```
Hacer foto ──► Android abre la Cámara ──► disparar y ✓ ──► foto ──► convertir a JPEG ──► archivo ──► leerlo ──► mostrarlo
                                     └─► «atrás» ──► sin foto (la anterior sigue)
```

En la consola, al abrir la app y hacer una foto en `camara-flutter`, salen, en este orden,

```
pantalla: Sin foto
toque: hacer foto
cámara: foto de 640 × 853, 7 KB
pantalla: JPEG de 640 × 853 píxeles, 7 KB
```

Lo que pesa cambia un poco de una foto a otra (unos 7 u 8 KB en Flutter, 3 en Android): depende de lo que haya en la imagen.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `camara-flutter`

**Qué se consigue.** El proyecto `camara-flutter`, con el paquete **image_picker**.

**Lo que hay que saber.**

- **image_picker** abre la cámara del sistema (o la galería) y devuelve la foto elegida ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).
- No hace falta ningún permiso: quien usa la cámara es la app Cámara, no la miniapp. Por eso el manifiesto no cambia.

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name camara_flutter --platforms android camara-flutter
   cd camara-flutter
   flutter pub add image_picker
   code .
   ```

2. Crea `.vscode/settings.json` como en `hola-flutter` y recarga VS Code.
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="camara_flutter"` por `android:label="camara-flutter"`.

**Comprueba que…** `image_picker:` está en `pubspec.yaml` y `flutter analyze` dice `No issues found!`.

---

## Paso 2 · La pieza que hace la foto

**Qué se consigue.** `lib/foto.dart`: la función `hacerFoto`, que abre la cámara y devuelve la foto ya convertida.

**Lo que hay que saber.**

- `ImagePicker().pickImage(source: ImageSource.camera)` abre la app Cámara y espera: es un `Future` que se completa al volver, con la foto o con `null` si se cancela ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).
- **`maxWidth: 640`** reduce la foto a 640 píxeles de ancho como mucho, manteniendo la proporción: es **procesar** la imagen. **`imageQuality: 80`** la guarda en **JPEG** con calidad 80, de 0 a 100: es **convertirla**. image_picker deja el resultado en un archivo de la caché de la app.
- La función devuelve un **`File`** de `dart:io`, el archivo de la foto, que es lo que necesita la pantalla.

**Qué hay que hacer.**

En `lib`, crea `foto.dart` con el contenido del desplegable.

<details>
<summary><code>lib/foto.dart</code></summary>

```dart
import 'dart:io';

import 'package:image_picker/image_picker.dart';

// Abre la cámara del sistema y devuelve la foto ya reducida (640 píxeles de ancho como mucho) y
// convertida a JPEG con calidad 80, en un archivo de la carpeta de la app; null si se cancela
Future<File?> hacerFoto() async {
  final foto = await ImagePicker().pickImage(
    source: ImageSource.camera,
    maxWidth: 640,
    imageQuality: 80,
  );
  return foto == null ? null : File(foto.path);
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `ImagePicker().pickImage(source: ImageSource.camera, …)` | Abre la cámara del sistema y espera la foto |
| `maxWidth: 640` | La reduce a 640 píxeles de ancho como mucho |
| `imageQuality: 80` | La guarda en JPEG con calidad 80 |
| `foto == null ? null : File(foto.path)` | Si se canceló, nada; si no, el archivo de la foto |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla

**Qué se consigue.** La pantalla con el botón **Hacer foto**, la foto y su tamaño.

**Lo que hay que saber.**

- El estado son dos cosas: el archivo de la foto (`_foto`, `null` mientras no hay) y el texto de debajo (`_texto`).
- **`decodeImageFromList`** lee los bytes del JPEG y los convierte en una imagen en memoria, con su ancho y su alto: así se sabe el tamaño real en píxeles. `archivo.length()` da lo que pesa, en bytes; `~/ 1024` lo pasa a KB (división entera) ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).
- **`Image.file`** muestra una imagen desde un archivo; con `height: 300`, a 300 de alto, con el ancho que le toque por su proporción.
- `if (_foto != null)` dentro de la lista `children` pone la imagen solo cuando hay foto.
- La prueba solo comprueba la pantalla de partida: en el ordenador no hay cámara.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'dart:io';

import 'package:material_ui/material_ui.dart';

import 'foto.dart';

// camara-flutter: hace una foto con la cámara del sistema y la muestra
void main() {
  runApp(const MaterialApp(
    title: 'camara-flutter',
    home: PantallaCamara(),
  ));
}

class PantallaCamara extends StatefulWidget {
  const PantallaCamara({super.key});

  @override
  State<PantallaCamara> createState() => _PantallaCamaraState();
}

class _PantallaCamaraState extends State<PantallaCamara> {
  File? _foto; // el archivo JPEG de la última foto
  String _texto = 'Sin foto';

  Future<void> _hacerFoto() async {
    debugPrint('toque: hacer foto');
    final archivo = await hacerFoto();
    if (archivo == null) {
      debugPrint('cámara: cancelada');
      return;
    }
    final imagen = await decodeImageFromList(await archivo.readAsBytes()); // lee el JPEG
    final kb = (await archivo.length()) ~/ 1024;
    debugPrint('cámara: foto de ${imagen.width} × ${imagen.height}, $kb KB');
    setState(() {
      _foto = archivo;
      _texto = 'JPEG de ${imagen.width} × ${imagen.height} píxeles, $kb KB';
    });
  }

  @override
  Widget build(BuildContext context) {
    debugPrint('pantalla: $_texto');
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisSize: MainAxisSize.min,
          children: [
            if (_foto != null) Image.file(_foto!, height: 300),
            Text(_texto),
            FilledButton(onPressed: _hacerFoto, child: const Text('Hacer foto')),
          ],
        ),
      ),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `File? _foto;` | El estado: el archivo de la última foto, o `null` |
| `final archivo = await hacerFoto();` | Pide la foto y espera a que vuelva |
| `decodeImageFromList(await archivo.readAsBytes())` | Lee el JPEG para saber su ancho y su alto |
| `(await archivo.length()) ~/ 1024` | Lo que pesa, en KB |
| `if (_foto != null) Image.file(_foto!, height: 300)` | La foto, leída de su archivo, solo si hay |

2. Sustituye `test/widget_test.dart` por el del desplegable.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:camara_flutter/main.dart';

// Comprueba la pantalla de partida. La foto no se prueba aquí: en el ordenador no hay cámara
void main() {
  testWidgets('empieza sin foto', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: PantallaCamara()));
    expect(find.text('Sin foto'), findsOneWidget);
    expect(find.text('Hacer foto'), findsOneWidget);
    expect(find.byType(Image), findsNothing);
  });
}
```

</details>

3. `flutter analyze` y `flutter test`, y ejecuta la app en el Pixel 9 (**Stop** y **Run** si ya estaba abierta).
4. Pulsa **Hacer foto**. En la app Cámara, pulsa el disparador (el botón redondo grande) y después ✓.
5. Pulsa otra vez **Hacer foto** y, en la cámara, vuelve con «atrás» sin disparar.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al abrirse la app sale `Sin foto`, y en la *Debug Console* `pantalla: Sin foto`;
- tras la foto, sale la imagen de la escena virtual y `JPEG de 640 × 853 píxeles, …`, como en la imagen de la introducción; en la *Debug Console*, `toque: hacer foto`, `cámara: foto de 640 × 853, …` y `pantalla: JPEG de 640 × 853 píxeles, …`, en ese orden;
- al volver sin disparar, sale `cámara: cancelada` y la foto anterior sigue en pantalla.

**Si falla…** Si la cámara del emulador sale negra, la escena virtual todavía se está cargando: espera unos segundos antes de disparar.

---

## Paso 4 · Crear `camara-android`

**Qué se consigue.** El proyecto `camara-android`.

**Lo que hay que saber.**

- El lanzador de la cámara está en `androidx.activity`, que el asistente ya pone, y `Bitmap` es parte de Android: no hace falta ninguna biblioteca. Tampoco ningún permiso, como en Flutter ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `camara-android`, Package name `dam.camara`, Save location `C:\dam\pmdm\camara-android`.

**Comprueba que…** al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 5 · La pieza que convierte y guarda

**Qué se consigue.** `Foto.kt`: la función `guardarJpeg`, que convierte un `Bitmap` a JPEG y lo guarda en un archivo.

**Lo que hay que saber.**

- Un **`Bitmap`** es la imagen en memoria, píxel a píxel ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).
- **`compress(Bitmap.CompressFormat.JPEG, 80, salida)`** la escribe en la `salida` como JPEG, con calidad 80: es la **conversión**.
- `context.filesDir` es la **carpeta privada** de la app: solo la ve ella, y se borra al desinstalarla. `File(context.filesDir, "foto.jpg")` es el archivo `foto.jpg` dentro de ella; cada foto nueva lo sustituye.
- `outputStream().use { … }` abre el archivo para escribir y lo cierra al terminar, aunque haya un error.

**Qué hay que hacer.**

En `dam.camara`, crea `Foto.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/camara/Foto.kt</code></summary>

```kotlin
package dam.camara

import android.content.Context
import android.graphics.Bitmap
import java.io.File

// Convierte la foto a JPEG, con calidad 80, y la guarda en un archivo de la carpeta de la app
fun guardarJpeg(context: Context, foto: Bitmap): File {
    val archivo = File(context.filesDir, "foto.jpg")
    archivo.outputStream().use { salida ->
        foto.compress(Bitmap.CompressFormat.JPEG, 80, salida) // del mapa de bits al JPEG
    }
    return archivo
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `File(context.filesDir, "foto.jpg")` | El archivo, en la carpeta privada de la app |
| `archivo.outputStream().use { salida -> … }` | Lo abre para escribir y lo cierra al terminar |
| `foto.compress(Bitmap.CompressFormat.JPEG, 80, salida)` | Escribe el mapa de bits como JPEG con calidad 80 |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · La pantalla

**Qué se consigue.** La pantalla de Compose, con el lanzador que abre la cámara.

**Lo que hay que saber.**

- La cámara se pide con un **lanzador**, como el permiso en `ubicacion`: `rememberLauncherForActivityResult` lo registra con un **contrato**, **`TakePicturePreview()`**, que abre la cámara y devuelve un `Bitmap` pequeño o `null`. `launch(null)` lo pone en marcha ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).
- Cuando llega la foto: `guardarJpeg` la convierte y la guarda, y **`BitmapFactory.decodeFile`** lee ese JPEG y lo convierte otra vez en `Bitmap`, para mostrar lo que de verdad se ha guardado.
- **`Image(bitmap = it.asImageBitmap(), …)`** muestra un `Bitmap` en Compose; `Modifier.size(300.dp)` le da un cuadrado de 300 dp, y la imagen se agranda hasta llenarlo sin deformarse.
- La foto se guarda con `remember`, no con `rememberSaveable`: un `Bitmap` puede pesar demasiado para guardarlo al girar.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/camara/MainActivity.kt</code></summary>

```kotlin
package dam.camara

import android.graphics.Bitmap
import android.graphics.BitmapFactory
import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.material3.Button
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import dam.camara.ui.theme.CamaraandroidTheme

// camara-android: hace una foto con la cámara del sistema y la muestra
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            CamaraandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaCamara(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaCamara(modifier: Modifier = Modifier) {
    val context = LocalContext.current
    var foto by remember { mutableStateOf<Bitmap?>(null) } // la foto, leída del archivo JPEG
    var texto by remember { mutableStateOf("Sin foto") }
    // El lanzador abre la cámara del sistema; la foto llega a su función (null si se cancela)
    val camara = rememberLauncherForActivityResult(ActivityResultContracts.TakePicturePreview()) { recibida ->
        if (recibida == null) {
            Log.d("camara", "cámara: cancelada")
        } else {
            val archivo = guardarJpeg(context, recibida)
            val leida = BitmapFactory.decodeFile(archivo.path) // lee el JPEG
            val kb = archivo.length() / 1024
            Log.d("camara", "cámara: foto de ${leida.width} × ${leida.height}, $kb KB")
            foto = leida
            texto = "JPEG de ${leida.width} × ${leida.height} píxeles, $kb KB"
        }
    }
    Log.d("camara", "pantalla: $texto")
    Column(
        modifier = modifier.fillMaxSize(),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        foto?.let { // solo si hay foto
            Image(bitmap = it.asImageBitmap(), contentDescription = "La foto", modifier = Modifier.size(300.dp))
        }
        Text(texto)
        Button(onClick = {
            Log.d("camara", "toque: hacer foto")
            camara.launch(null)
        }) {
            Text("Hacer foto")
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `rememberLauncherForActivityResult(ActivityResultContracts.TakePicturePreview()) { recibida -> … }` | El lanzador de la cámara; la foto llega a la función |
| `guardarJpeg(context, recibida)` | La convierte a JPEG y la guarda |
| `BitmapFactory.decodeFile(archivo.path)` | Lee el JPEG guardado |
| `archivo.length() / 1024` | Lo que pesa, en KB |
| `foto?.let { Image(…) }` | La foto, solo si hay |
| `camara.launch(null)` | Abre la cámara |

2. Pulsa ▶ y abre **Logcat** con el filtro `tag:camara`.
3. Haz lo mismo que en el paso 3, desde el punto 4.

**Comprueba que…**

- al abrirse la app sale `Sin foto`, y en Logcat `pantalla: Sin foto`;
- tras la foto, sale la imagen y `JPEG de 180 × 240 píxeles, 3 KB`, como en la imagen de la introducción; en Logcat, `toque: hacer foto`, `cámara: foto de 180 × 240, 3 KB` y `pantalla: JPEG de 180 × 240 píxeles, 3 KB`, en ese orden;
- al volver sin disparar, sale `cámara: cancelada` y la foto anterior sigue en pantalla.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver qué hace cada tecnología con la foto y en qué se diferencian.

**Lo que hay que saber.**

- En las dos, la foto la hace la app Cámara; la miniapp la convierte a JPEG, la guarda en su carpeta y la lee del archivo ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).

**Qué hay que hacer.**

1. Abre a la vez `foto.dart` y `Foto.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `camara-flutter` | `camara-android` |
|---|---|---|
| Pedir la foto | `ImagePicker().pickImage(source: ImageSource.camera)` | Un lanzador con `TakePicturePreview()` |
| Qué llega | La foto entera, ya reducida y en JPEG, en un archivo | Una miniatura, como `Bitmap` en memoria |
| Reducir | `maxWidth: 640` | — (la cámara ya la da pequeña) |
| Convertir a JPEG, calidad 80 | `imageQuality: 80` | `compress(Bitmap.CompressFormat.JPEG, 80, …)` |
| Dónde se guarda | La caché de la app | `filesDir/foto.jpg`, la carpeta privada de la app |
| Leer el JPEG | `decodeImageFromList` (ancho y alto) | `BitmapFactory.decodeFile` |
| Mostrarla | `Image.file(…)` | `Image(bitmap = ….asImageBitmap(), …)` |
| Si se cancela | `pickImage` devuelve `null` | La función del lanzador recibe `null` |
| Permiso de cámara | No | No |

**Comprueba que…** en los dos proyectos, una foto da los mismos tres mensajes (con su tamaño) y cancelar da `cámara: cancelada`.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| La cámara del emulador sale negra o tarda | La escena virtual se está cargando: espera unos segundos antes de disparar |
| Al disparar no vuelve a la miniapp | Falta pulsar ✓ en la app Cámara, después del disparador |
| `MissingPluginException` en Flutter | El paquete se añadió con la app abierta: **Stop** y **Run** |
| En Android la foto sale muy pequeña | Falta `Modifier.size(300.dp)` en la `Image` (paso 6) |
| En Android, `Unresolved reference 'TakePicturePreview'` | Falta el `import androidx.activity.result.contract.ActivityResultContracts`: copia el archivo completo del desplegable |
| La app se cierra al volver de la cámara | En Android, se usa `recibida` sin mirar si es `null` (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `camara-flutter` está creado, con image_picker (paso 1) |  |
| `lib/foto.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: la pantalla empieza en `Sin foto` (paso 3) |  |
| En el emulador, la foto sale en pantalla con `JPEG de 640 × …`, y al cancelar sale `cámara: cancelada` (paso 3) |  |
| `camara-android` está creado (paso 4) |  |
| `Foto.kt` compila (paso 5) |  |
| En el emulador, la foto sale con `JPEG de 180 × 240 píxeles, …`, y en Logcat los tres mensajes en orden (paso 6) |  |
| En los dos proyectos se localizan dónde se pide la foto, dónde se convierte a JPEG y dónde se lee (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Guarda la foto en JPEG con calidad **20** en lugar de 80, en las dos versiones, y compara lo que pesa y cómo se ve.

**Pista.** La calidad es un número en una sola línea de cada pieza.

**Debe salir** el mismo tamaño en píxeles (`640 × …` en Flutter, `180 × 240` en Android) y menos KB que con calidad 80; en la foto se notan más los bloques.

<details>
<summary>Solución</summary>

En `foto.dart`: `imageQuality: 20,`. En `Foto.kt`: `foto.compress(Bitmap.CompressFormat.JPEG, 20, salida)`.

- JPEG comprime **con pérdida**: a menos calidad, descarta más detalle, y el archivo pesa menos. El tamaño en píxeles no cambia: cambia cuánta información se guarda de cada zona de la imagen.
- En una app se elige la calidad según para qué es la foto: para una miniatura basta una calidad baja; para una foto que se va a ampliar, alta.

</details>

---

## Más práctica

### 1. Dónde está la foto

Con las dos apps instaladas y una foto hecha en cada una, abre en Android Studio *View > Tool Windows > Device Explorer* y busca la carpeta `data/data/dam.camara/files` y, después, `data/data/dam.camara_flutter/cache`.

<details>
<summary>Explicación</summary>

En `dam.camara/files` está `foto.jpg`, de unos 3 KB: el archivo que escribe `guardarJpeg`. En `dam.camara_flutter/cache` está la foto reducida que deja image_picker, un archivo que empieza por `scaled_`. Las dos están en la **carpeta privada** de su app: ninguna otra app las ve, ni salen en la galería, y se borran al desinstalarla. Para que una foto salga en la galería, se guarda con `MediaStore` ([apartado 5](../apuntes.md#5-la-cámara-y-las-imágenes)).

</details>

### 2. Girar con la foto en pantalla

Haz una foto en las dos apps y gira el emulador (si no gira, activa **Auto-rotate** en los ajustes rápidos).

<details>
<summary>Explicación</summary>

En `camara-android`, la foto desaparece y vuelve `Sin foto`: al girar, Android crea otra vez la actividad, y lo guardado con `remember` se pierde. El archivo `foto.jpg` sigue en la carpeta de la app; para no perder la foto, se guardaría con `rememberSaveable` solo el texto o la ruta del archivo, y se volvería a leer. En `camara-flutter` la foto sigue: la app de Flutter no deja que Android cree otra vez su actividad al girar ([UD2, apartado 5](../../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).

</details>

---

## Para ampliar

- **La foto a tamaño completo en Android:** el contrato `TakePicture()` recibe la dirección (`Uri`) de un archivo donde la app Cámara escribe la foto entera; esa dirección se crea con un `FileProvider`, que hay que declarar en el manifiesto.
- **La cámara dentro de la app:** CameraX (Android) y el paquete camera (Flutter) muestran la vista previa en la propia pantalla y graban vídeo; necesitan el permiso `CAMERA`.
- **Dónde consultar:** los [apuntes de la UD4](../apuntes.md), con las referencias a los libros al final.
