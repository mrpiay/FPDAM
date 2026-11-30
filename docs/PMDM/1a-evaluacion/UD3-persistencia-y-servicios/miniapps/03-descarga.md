# PMDM · Miniapp · descarga

**Para descargar:** los [proyectos terminados](descarga.zip), con las carpetas `descarga-flutter` y `descarga-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`descarga`** descarga de Internet las **valoraciones publicadas** de una evaluación y muestra cuántas son y su media. Arriba hay tres botones, **1ª**, **2ª** y **3ª**: al tocar uno, se descarga esa evaluación. Mientras llega, la pantalla dice `Cargando…`; después, `13 valoraciones, media 3.8`, o el error si no se ha podido. Se hace dos veces: **`descarga-flutter`**, con el paquete http, y **`descarga-android`**, con Retrofit.

| `descarga-flutter`, con la 1ª evaluación | `descarga-android`, con la 3ª evaluación, que no existe |
|---|---|
| ![descarga-flutter en el emulador: los botones 1ª, 2ª y 3ª, «1ª evaluación» y «13 valoraciones, media 3.8»](../img/descarga-flutter.png) | ![descarga-android en el emulador: los botones 1ª, 2ª y 3ª, «3ª evaluación» y «Error: código 404»](../img/descarga-android.png) |

El concepto es uno: **pedir datos a un servidor con HTTP** (*Hypertext Transfer Protocol*) y mostrar los **tres estados** de la petición: cargando, error y datos. Las valoraciones están publicadas en el repositorio del módulo en GitHub, un archivo JSON (*JavaScript Object Notation*) por evaluación ([apartado 5](../apuntes.md#5-datos-de-internet-http-y-json)):

```
https://raw.githubusercontent.com/mrpiay/NTFOR_DAM2627_PMDM/main/valora/ejemplo/  ← URL base
                                                                                      valora1.json
```

Cada archivo es una lista de valoraciones anónimas, con un número (`id`) y la nota de 1 a 5 (`nota`). Hay `valora1.json` y `valora2.json`, con 13 valoraciones cada uno y medias 3.8 y 4.4; `valora3.json` no existe, y así se ve qué pasa cuando el servidor responde con un error. Para ver uno, abre [valora1.json](https://raw.githubusercontent.com/mrpiay/NTFOR_DAM2627_PMDM/main/valora/ejemplo/valora1.json) en el navegador:

```json
[
  { "id": 1, "nota": 4 },
  { "id": 2, "nota": 5 },
  { "id": 3, "nota": 3 }
]
```

La pieza, en su propio archivo, es `descargarNotas`: recibe el número de la evaluación y devuelve sus notas, o lanza el error. La pantalla solo la usa y muestra el estado.

Se da por hecho lo visto en [`almacen`](01-almacen.md) sobre lo que tarda. Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), http 1.6.0
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Retrofit 3.0.0, kotlinx.serialization 1.9.0
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al tocar una evaluación pasa esto, siempre en este orden:

1. **Empieza la descarga** de su archivo, sin bloquear la pantalla ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)), y la pantalla se dibuja con el estado **cargando**: `Cargando…`.
2. **Llega la respuesta del servidor**, con su código. Con **200**, el JSON se convierte en la lista de notas; con otro código (**404**, no existe), es un error; si no llega nada (sin conexión), también.
3. **La pantalla se vuelve a dibujar** con los **datos** (cuántas y la media) o con el **error**.

```
toque en 1ª ──► GET valora1.json ──► Cargando…
                      │
                      ├─► 200 + JSON ──► datos:  13 valoraciones, media 3.8
                      ├─► 404 ─────────► error:  código 404
                      └─► sin respuesta ► error:  sin conexión
```

Al abrir la app, se descarga la 1ª evaluación. En la consola salen, en este orden,

```
pantalla: Cargando…
pantalla: 13 valoraciones, media 3.8
```

y al tocar **3ª**, `pantalla: Cargando…` y `pantalla: Error: código 404`.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `descarga-flutter` y su permiso

**Qué se consigue.** El proyecto `descarga-flutter`, con el paquete **http** y el permiso de Internet.

**Lo que hay que saber.**

- **http** es el paquete de pub.dev que hace peticiones HTTP desde Dart ([apartado 5](../apuntes.md#5-datos-de-internet-http-y-json)).
- Para usar la red, Android exige el permiso **`INTERNET`** en el manifiesto. Es un permiso **normal**: se concede al instalar, sin preguntar ([apartado 6](../apuntes.md#6-permisos)). `flutter create` lo pone en el manifiesto de depuración (`android/app/src/debug`), pero no en el principal, que es el de la app de verdad: se añade ahí.

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name descarga_flutter --platforms android descarga-flutter
   cd descarga-flutter
   flutter pub add http
   code .
   ```

2. Crea `.vscode/settings.json` como en `hola-flutter` y recarga VS Code.
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="descarga_flutter"` por `android:label="descarga-flutter"`, y añade el permiso justo debajo de la primera línea, `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.INTERNET" />
   ```

**Comprueba que…** `http:` está en `pubspec.yaml`, el permiso está en el manifiesto de `main`, antes de `<application`, y `flutter analyze` dice `No issues found!`.

---

## Paso 2 · La pieza `descargarNotas`

**Qué se consigue.** La función que descarga una evaluación, en `lib/descarga.dart`.

**Lo que hay que saber.**

- `http.get(Uri.parse(…))` hace la petición **GET** y devuelve un `Future` con la respuesta: su código (`statusCode`) y su contenido (`body`, el texto del JSON) ([apartado 5](../apuntes.md#5-datos-de-internet-http-y-json)).
- Si no hay conexión, `http.get` no devuelve respuesta: lanza una `ClientException`. Si hay respuesta, pero el código no es 200, el archivo no está. En los dos casos, `descargarNotas` **lanza** el motivo con `throw`, y quien la llama recibe el error.
- `jsonDecode` convierte el texto en una lista de mapas (`{'id': 1, 'nota': 4}`), y la función se queda con las notas.
- `final http.Response respuesta;` se declara sin valor y se le da dentro del `try`: así se usa también fuera.

**Qué hay que hacer.**

En `lib`, crea `descarga.dart` con el contenido del desplegable.

<details>
<summary><code>lib/descarga.dart</code></summary>

```dart
import 'dart:convert';

import 'package:http/http.dart' as http;

// Dónde están publicadas las valoraciones, un archivo por evaluación (termina en /)
const urlBase =
    'https://raw.githubusercontent.com/mrpiay/NTFOR_DAM2627_PMDM/main/valora/ejemplo/';

// Las notas de una evaluación (valora1.json, valora2.json…). Si falla, lanza el motivo
Future<List<int>> descargarNotas(int evaluacion) async {
  final http.Response respuesta;
  try {
    respuesta = await http.get(Uri.parse('${urlBase}valora$evaluacion.json'));
  } on http.ClientException {
    throw 'sin conexión';
  }
  if (respuesta.statusCode != 200) {
    throw 'código ${respuesta.statusCode}';
  }
  // El JSON es una lista de objetos { "id": 1, "nota": 4 }: se queda con las notas
  final lista = jsonDecode(respuesta.body) as List;
  return [for (final valoracion in lista) valoracion['nota'] as int];
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `const urlBase = 'https://…/valora/ejemplo/';` | La parte común de las direcciones, terminada en `/` |
| `await http.get(Uri.parse('${urlBase}valora$evaluacion.json'))` | La petición GET de `valora1.json`, `valora2.json`… |
| `on http.ClientException { throw 'sin conexión'; }` | Sin respuesta: el error es «sin conexión» |
| `if (respuesta.statusCode != 200) { throw 'código …'; }` | Respuesta con error: el error es su código |
| `jsonDecode(respuesta.body) as List` | El texto del JSON, convertido en una lista |
| `[for (final valoracion in lista) valoracion['nota'] as int]` | Solo las notas |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla con los tres estados

**Qué se consigue.** La pantalla con los tres botones y el estado de la descarga.

**Lo que hay que saber.**

- La pantalla guarda en su estado el **`Future`** de la descarga (`_notas`), no las notas: la descarga empieza al crearlo y termina más tarde.
- **`FutureBuilder`** dibuja según el estado de ese `Future` y se vuelve a dibujar cuando termina ([apartado 5](../apuntes.md#5-datos-de-internet-http-y-json)): `connectionState` dice si ha terminado, `hasError` si ha terminado con error (y `error` cuál), y `data` son los datos.
- Al tocar un botón, `setState` cambia el `Future` por uno nuevo: `FutureBuilder` vuelve a empezar en `Cargando…`.
- `late` deja escribir el valor inicial de `_notas` con una llamada a función: se ejecuta la primera vez que se usa.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'descarga.dart';

// descarga-flutter: las valoraciones publicadas de cada evaluación, descargadas de Internet
void main() {
  runApp(const MaterialApp(
    title: 'descarga-flutter',
    home: PantallaDescarga(),
  ));
}

class PantallaDescarga extends StatefulWidget {
  const PantallaDescarga({super.key});

  @override
  State<PantallaDescarga> createState() => _PantallaDescargaState();
}

class _PantallaDescargaState extends State<PantallaDescarga> {
  int _evaluacion = 1;
  late Future<List<int>> _notas = descargarNotas(1); // la descarga, que terminará más tarde

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  for (var n = 1; n <= 3; n++)
                    OutlinedButton(
                      onPressed: () => setState(() {
                        _evaluacion = n;
                        _notas = descargarNotas(n);
                      }),
                      child: Text('$nª'),
                    ),
                ],
              ),
              Text('$_evaluacionª evaluación'),
              // FutureBuilder: se vuelve a dibujar cuando termina la descarga
              FutureBuilder(
                future: _notas,
                builder: (context, estado) {
                  final String texto;
                  if (estado.connectionState != ConnectionState.done) {
                    texto = 'Cargando…';
                  } else if (estado.hasError) {
                    texto = 'Error: ${estado.error}';
                  } else {
                    final notas = estado.data!;
                    final media = notas.reduce((a, b) => a + b) / notas.length;
                    texto = '${notas.length} valoraciones, media ${media.toStringAsFixed(1)}';
                  }
                  debugPrint('pantalla: $texto');
                  return Text(texto);
                },
              ),
            ],
          ),
        ),
      ),
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `late Future<List<int>> _notas = descargarNotas(1);` | El estado: la descarga de la 1ª, que empieza al abrir |
| `setState(() { _evaluacion = n; _notas = descargarNotas(n); })` | Al tocar un botón: otra descarga |
| `FutureBuilder(future: _notas, builder: …)` | Dibuja según cómo vaya la descarga |
| `estado.connectionState != ConnectionState.done` | Todavía no ha terminado: `Cargando…` |
| `estado.hasError` y `estado.error` | Ha terminado con error, y cuál |
| `notas.reduce((a, b) => a + b) / notas.length` | La media de las notas |

2. Sustituye `test/widget_test.dart` por el del desplegable. La prueba no usa Internet: `MockClient` es un servidor de mentira que contesta a lo que la app pide, y `http.runWithClient` hace que `http.get` hable con él.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:http/http.dart' as http;
import 'package:http/testing.dart';
import 'package:material_ui/material_ui.dart';

import 'package:descarga_flutter/main.dart';

// Un servidor de prueba, que tarda un poco: valora1.json tiene tres notas; lo demás no existe (404)
final servidor = MockClient((peticion) async {
  await Future.delayed(const Duration(milliseconds: 100));
  if (peticion.url.path.endsWith('valora1.json')) {
    return http.Response('[{"id": 1, "nota": 4}, {"id": 2, "nota": 5}, {"id": 3, "nota": 3}]', 200);
  }
  return http.Response('', 404);
});

// Comprueba los tres estados: cargando, datos y error
void main() {
  testWidgets('cargando, datos y error', (tester) async {
    await http.runWithClient(() async {
      await tester.pumpWidget(const MaterialApp(home: PantallaDescarga()));
      expect(find.text('Cargando…'), findsOneWidget);
      await tester.pumpAndSettle();
      expect(find.text('3 valoraciones, media 4.0'), findsOneWidget);

      await tester.tap(find.text('3ª'));
      await tester.pump(); // se dibuja con la descarga nueva: Cargando…
      expect(find.text('Cargando…'), findsOneWidget);
      await tester.pumpAndSettle();
      expect(find.text('Error: código 404'), findsOneWidget);
    }, () => servidor);
  });
}
```

</details>

3. `flutter analyze` y `flutter test`, y ejecuta la app. Toca **2ª** y **3ª**.
4. Desliza dos veces desde arriba en el emulador y activa el **modo avión**. Toca **1ª**. Desactiva el modo avión y toca **1ª** otra vez.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al abrir la app sale un momento `Cargando…` y después `13 valoraciones, media 3.8`, como en la imagen de la introducción, y en la *Debug Console*, `pantalla: Cargando…` y `pantalla: 13 valoraciones, media 3.8`;
- con **2ª**, `13 valoraciones, media 4.4`; con **3ª**, `Error: código 404`;
- en modo avión, `Error: sin conexión`, y la app no se cierra; sin modo avión, vuelve a descargar.

**Si falla…** Si siempre sale `Error: sin conexión` con Internet, mira que el emulador navegue (abre Chrome en él) y que el permiso esté en el manifiesto de `main`.

---

## Paso 4 · Crear `descarga-android` y sus bibliotecas

**Qué se consigue.** El proyecto `descarga-android`, con **Retrofit**, **kotlinx.serialization** y el permiso de Internet.

**Lo que hay que saber.**

- **Retrofit** hace las peticiones; su **conversor** de kotlinx.serialization pasa el JSON a objetos de Kotlin; y **kotlinx.serialization** necesita un **plugin** de Gradle, que escribe al compilar el código que convierte cada clase `@Serializable` ([apartado 5](../apuntes.md#5-datos-de-internet-http-y-json)). El plugin se declara y se aplica como KSP (*Kotlin Symbol Processing*) en `almacen-android`, con la misma versión que Kotlin.
- El permiso `INTERNET` va en `app/src/main/AndroidManifest.xml`, como en Flutter ([apartado 6](../apuntes.md#6-permisos)).

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `descarga-android`, Package name `dam.descarga`, Save location `C:\dam\pmdm\descarga-android`.
2. En `gradle/libs.versions.toml`, al final de `[versions]`:

   ```toml
   retrofit = "3.0.0"
   kotlinxSerialization = "1.9.0"
   ```

   Al final de `[libraries]`:

   ```toml
   retrofit = { group = "com.squareup.retrofit2", name = "retrofit", version.ref = "retrofit" }
   retrofit-converter-kotlinx-serialization = { group = "com.squareup.retrofit2", name = "converter-kotlinx-serialization", version.ref = "retrofit" }
   kotlinx-serialization-json = { group = "org.jetbrains.kotlinx", name = "kotlinx-serialization-json", version.ref = "kotlinxSerialization" }
   ```

   Y al final de `[plugins]`:

   ```toml
   kotlin-serialization = { id = "org.jetbrains.kotlin.plugin.serialization", version.ref = "kotlin" }
   ```

3. En el `build.gradle.kts` de la raíz, dentro de `plugins { }`, al final: `alias(libs.plugins.kotlin.serialization) apply false`.
4. En `app/build.gradle.kts`, dentro de `plugins { }`, al final: `alias(libs.plugins.kotlin.serialization)`. Y dentro de `dependencies { }`, debajo de `implementation(libs.androidx.lifecycle.runtime.ktx)`:

   ```kotlin
   implementation(libs.retrofit)
   implementation(libs.retrofit.converter.kotlinx.serialization)
   implementation(libs.kotlinx.serialization.json)
   ```

5. En `app/src/main/AndroidManifest.xml`, debajo de la primera etiqueta, `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.INTERNET" />
   ```

6. Pulsa **Sync Now**.

**Comprueba que…** el *Gradle sync* termina sin errores y, al pulsar ▶, el emulador muestra **Hello Android!**.

---

## Paso 5 · La pieza `descargarNotas`

**Qué se consigue.** La misma pieza en Kotlin, en `Descarga.kt`: la clase del JSON, la interfaz de Retrofit, la función y los tres estados.

**Lo que hay que saber.**

- `ValoracionPublicada` es una valoración del JSON. Con **`@Serializable`**, kotlinx.serialization sabe convertirla; los nombres de los campos (`id`, `nota`) son los del JSON ([apartado 5](../apuntes.md#5-datos-de-internet-http-y-json)).
- `ServicioValora` es una **interfaz**: no tiene código, solo la petición. `@GET("valora{evaluacion}.json")` es la dirección, con un hueco que rellena `@Path`; Retrofit escribe el código que hace la petición.
- El objeto `Retrofit` se crea **una vez**, con la URL (*Uniform Resource Locator*) base y el conversor de JSON.
- `evaluacion` es `suspend`: espera la respuesta sin bloquear. Si el código no es 200, Retrofit lanza **`HttpException`**; si no hay conexión, **`IOException`**.
- **`Estado`** es una **`sealed interface`**: un tipo que solo puede ser uno de los tres casos que hay dentro, `Cargando`, `Error` o `Datos`. Es lo que en Flutter da `FutureBuilder`.

**Qué hay que hacer.**

En `dam.descarga`, crea `Descarga.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/descarga/Descarga.kt</code></summary>

```kotlin
package dam.descarga

import kotlinx.serialization.Serializable
import kotlinx.serialization.json.Json
import okhttp3.MediaType.Companion.toMediaType
import retrofit2.Retrofit
import retrofit2.converter.kotlinx.serialization.asConverterFactory
import retrofit2.http.GET
import retrofit2.http.Path

// Una valoración publicada, como viene en el JSON: { "id": 1, "nota": 4 }
@Serializable
data class ValoracionPublicada(val id: Int, val nota: Int)

// La interfaz: cada función es una petición. Retrofit escribe el código que la hace
interface ServicioValora {
    // GET a URL_BASE + "valora1.json", "valora2.json"…
    @GET("valora{evaluacion}.json")
    suspend fun evaluacion(@Path("evaluacion") evaluacion: Int): List<ValoracionPublicada>
}

// Dónde están publicadas las valoraciones, un archivo por evaluación (termina en /)
private const val URL_BASE =
    "https://raw.githubusercontent.com/mrpiay/NTFOR_DAM2627_PMDM/main/valora/ejemplo/"

// Un solo objeto Retrofit para toda la app, con el conversor que pasa el JSON a objetos
private val servicio: ServicioValora = Retrofit.Builder()
    .baseUrl(URL_BASE)
    .addConverterFactory(Json.asConverterFactory("application/json".toMediaType()))
    .build()
    .create(ServicioValora::class.java)

// Las notas de una evaluación. Si falla, lanza HttpException (404…) o IOException (sin conexión)
suspend fun descargarNotas(evaluacion: Int): List<Int> =
    servicio.evaluacion(evaluacion).map { it.nota }

// Los tres estados de una descarga, para la pantalla
sealed interface Estado {
    data object Cargando : Estado
    data class Error(val mensaje: String) : Estado
    data class Datos(val notas: List<Int>) : Estado
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `@Serializable data class ValoracionPublicada(val id: Int, val nota: Int)` | Un objeto del JSON, convertible |
| `@GET("valora{evaluacion}.json") suspend fun evaluacion(@Path("evaluacion") …)` | La petición; `@Path` pone el número en el hueco |
| `Retrofit.Builder().baseUrl(URL_BASE).addConverterFactory(…).build()` | El objeto Retrofit, con la URL base y el conversor |
| `.create(ServicioValora::class.java)` | Retrofit escribe la clase que hace las peticiones de la interfaz |
| `servicio.evaluacion(evaluacion).map { it.nota }` | Las notas de la evaluación |
| `sealed interface Estado { … }` | Los tres estados: `Cargando`, `Error(mensaje)` y `Datos(notas)` |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · La pantalla con los tres estados

**Qué se consigue.** La pantalla con los tres botones y el estado de la descarga, en Compose.

**Lo que hay que saber.**

- **`LaunchedEffect(evaluacion)`** lanza una corrutina al mostrarse la pantalla y otra cada vez que cambia `evaluacion`: dentro, se llama a `descargarNotas` ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)).
- El estado `estado` empieza en `Cargando`. **`remember(evaluacion)`** lo vuelve a crear, otra vez en `Cargando`, cada vez que cambia la evaluación.
- `try`/`catch` convierte el resultado en `Datos` o en `Error`, según la excepción: `HttpException` trae el código (`e.code()`).
- `when` elige el texto según el caso de `Estado`: como es `sealed`, Kotlin sabe que no hay más casos.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/descarga/MainActivity.kt</code></summary>

```kotlin
package dam.descarga

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import dam.descarga.ui.theme.DescargaandroidTheme
import java.io.IOException
import java.util.Locale
import retrofit2.HttpException

// descarga-android: las valoraciones publicadas de cada evaluación, descargadas de Internet
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            DescargaandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaDescarga(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaDescarga(modifier: Modifier = Modifier) {
    var evaluacion by rememberSaveable { mutableIntStateOf(1) }
    // remember(evaluacion): al cambiar la evaluación, el estado vuelve a empezar en Cargando
    var estado by remember(evaluacion) { mutableStateOf<Estado>(Estado.Cargando) }
    // Cada vez que cambia la evaluación, se descarga en una corrutina
    LaunchedEffect(evaluacion) {
        estado = try {
            Estado.Datos(descargarNotas(evaluacion))
        } catch (e: HttpException) {
            Estado.Error("código ${e.code()}")
        } catch (e: IOException) {
            Estado.Error("sin conexión")
        }
    }
    val texto = when (val e = estado) {
        Estado.Cargando -> "Cargando…"
        is Estado.Error -> "Error: ${e.mensaje}"
        is Estado.Datos -> "${e.notas.size} valoraciones, media " +
            String.format(Locale.ROOT, "%.1f", e.notas.average())
    }
    Log.d("descarga", "pantalla: $texto")
    Column(modifier = modifier.padding(16.dp)) {
        Row {
            for (n in 1..3) {
                OutlinedButton(onClick = { evaluacion = n }) { Text("${n}ª") }
            }
        }
        Text("${evaluacion}ª evaluación")
        Text(texto)
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var estado by remember(evaluacion) { mutableStateOf<Estado>(Estado.Cargando) }` | El estado de la descarga; con cada evaluación, vuelve a `Cargando` |
| `LaunchedEffect(evaluacion) { estado = try { … } catch … }` | La descarga, en una corrutina, y su resultado |
| `catch (e: HttpException) { Estado.Error("código ${e.code()}") }` | Respuesta con error: su código |
| `catch (e: IOException) { Estado.Error("sin conexión") }` | Sin respuesta |
| `when (val e = estado) { … }` | El texto de cada estado |
| `OutlinedButton(onClick = { evaluacion = n })` | Al tocar, cambia la evaluación, y con ella la descarga |

2. Pulsa ▶ y abre **Logcat** con el filtro `tag:descarga`. Toca **2ª** y **3ª**.
3. Activa el modo avión, toca **1ª**, desactívalo y toca **2ª**.

**Comprueba que…**

- al abrir, `Cargando…` y después `13 valoraciones, media 3.8`, y en Logcat `pantalla: Cargando…` y `pantalla: 13 valoraciones, media 3.8`;
- con **2ª**, `13 valoraciones, media 4.4`; con **3ª**, `Error: código 404`, como en la imagen de la introducción;
- en modo avión, `Error: sin conexión`, y la app no se cierra.

**Si falla…** Si la app se cierra al abrirla con `Serializer for class 'ValoracionPublicada' is not found`, falta `@Serializable` o el plugin de kotlinx.serialization (paso 4).

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que los tres estados son los mismos en las dos tecnologías.

**Lo que hay que saber.**

- En las dos, la pieza descarga y **lanza** el error; la pantalla lo recoge y lo muestra. Así, un error de red no cierra la app ([apartado 5](../apuntes.md#5-datos-de-internet-http-y-json)).

**Qué hay que hacer.**

1. Abre a la vez `descarga.dart` y `Descarga.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `descarga-flutter` | `descarga-android` |
|---|---|---|
| La biblioteca | http | Retrofit, con kotlinx.serialization |
| El permiso | `INTERNET`, en el manifiesto de `main` | `INTERNET`, en el manifiesto |
| La petición | `http.get(Uri.parse(url))` | `@GET("valora{evaluacion}.json")`, en una interfaz |
| La URL base | `urlBase`, que se junta con el nombre | `baseUrl(URL_BASE)`, en el objeto Retrofit |
| De JSON a datos | `jsonDecode`, a mano | El conversor, con `@Serializable` |
| Código distinto de 200 | Se mira `statusCode` y se lanza el error | Retrofit lanza `HttpException` |
| Sin conexión | `ClientException` | `IOException` |
| Esperar la respuesta | Un `Future` | Una función `suspend`, en `LaunchedEffect` |
| Los tres estados | `FutureBuilder` (`connectionState`, `hasError`, `data`) | `sealed interface Estado` y `when` |
| Otra descarga | `setState` con un `Future` nuevo | Cambia la clave de `LaunchedEffect` y `remember` |
| Probarlo sin Internet | `flutter test`, con `MockClient` | — |

**Comprueba que…** en los dos proyectos, la misma evaluación da el mismo texto y los mismos mensajes.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Siempre `Error: sin conexión` | El emulador no tiene Internet (modo avión) o falta el permiso `INTERNET` en el manifiesto de `main` (pasos 1 y 4) |
| La app Android se cierra con `SecurityException: Permission denied (missing INTERNET permission?)` | Falta el permiso en el manifiesto (paso 4) |
| `flutter test` falla con `código 404` sin pantalla de error | `MockClient` contesta antes de que se dibuje: falta el `Future.delayed` de la prueba (paso 3) |
| `Serializer for class … is not found` | Falta `@Serializable` o el plugin de kotlinx.serialization (pasos 4 y 5) |
| `Unresolved reference 'serialization'` o `'asConverterFactory'` | Falta una biblioteca o el **Sync Now** (paso 4) |
| `NetworkOnMainThreadException` | La petición se ha hecho fuera de una corrutina |
| Al tocar otra evaluación, se queda un momento el texto de la anterior | En Compose, el estado no se crea con `remember(evaluacion)` (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `descarga-flutter` está creado, con http y el permiso `INTERNET` en el manifiesto de `main` (paso 1) |  |
| `lib/descarga.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: cargando, datos y error, sin Internet (paso 3) |  |
| En el emulador, la 1ª y la 2ª dan sus medias, la 3ª `Error: código 404` y el modo avión `Error: sin conexión` (paso 3) |  |
| `descarga-android` está creado con Retrofit, kotlinx.serialization y el permiso (paso 4) |  |
| `Descarga.kt` compila con la clase, la interfaz, la función y los estados (paso 5) |  |
| En el emulador, los mismos tres estados, y en Logcat los mismos mensajes (paso 6) |  |
| En los dos proyectos se localizan la petición, la conversión del JSON y los tres estados (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Además de cuántas son y su media, muestra la **nota más alta** de la evaluación: `13 valoraciones, media 3.8, máxima 5`. Hazlo en las dos versiones.

**Pista.** La pieza ya devuelve todas las notas: el cambio va solo en el texto de los datos.

**Debe salir**, con la 1ª evaluación, `13 valoraciones, media 3.8, máxima 5`, y en la consola `pantalla: 13 valoraciones, media 3.8, máxima 5`.

<details>
<summary>Solución</summary>

En `main.dart`, la última línea del caso de los datos:

```dart
                    texto = '${notas.length} valoraciones, media ${media.toStringAsFixed(1)}, '
                        'máxima ${notas.reduce((a, b) => a > b ? a : b)}';
```

En `MainActivity.kt`, el caso `Datos` del `when`:

```kotlin
        is Estado.Datos -> "${e.notas.size} valoraciones, media " +
            String.format(Locale.ROOT, "%.1f", e.notas.average()) + ", máxima ${e.notas.max()}"
```

- La pieza no cambia: devuelve los datos, y la pantalla decide cómo mostrarlos.
- `reduce` en Dart y `max()` en Kotlin recorren la lista y se quedan con la mayor.

</details>

---

## Más práctica

### 1. El estado cargando, despacio

En el emulador, *Extended controls* (los tres puntos de su barra) → **Cellular** → **Network type**: **GSM** (*Global System for Mobile Communications*), y **Signal strength**: **Poor**. Toca **1ª** y **2ª** varias veces. Después, déjalo como estaba (**Full** y la red que hubiera).

<details>
<summary>Explicación</summary>

Con una red lenta, `Cargando…` se ve más tiempo: es el primer estado, mientras la respuesta no llega. Mientras tanto, la pantalla sigue respondiendo a los toques, porque la descarga no bloquea el hilo principal.

</details>

### 2. Sin el permiso

En `descarga-android`, quita la línea del permiso `INTERNET` del manifiesto, pulsa ▶ y mira Logcat (sin filtro de etiqueta). Después, vuelve a ponerla.

<details>
<summary>Explicación</summary>

Sale `Error: sin conexión` y en Logcat un aviso de que el permiso falta (`Permission denied (missing INTERNET permission?)`): sin el permiso, Android no deja abrir ninguna conexión, y la app lo ve como si no hubiera red. Como el error se recoge con `catch (e: IOException)`, la app no se cierra.

</details>

---

## Para ampliar

- **Un archivo propio:** para publicar otras valoraciones, basta con subir un JSON con la misma forma a un repositorio público de GitHub y cambiar la URL base por la de su carpeta *raw* (`https://raw.githubusercontent.com/<usuario>/<repositorio>/main/<carpeta>/`).
- **Enviar datos:** con **POST** se envían datos al servidor; en Retrofit, `@POST` y el objeto como `@Body`; en http, `http.post(url, body: jsonEncode(…))`.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
