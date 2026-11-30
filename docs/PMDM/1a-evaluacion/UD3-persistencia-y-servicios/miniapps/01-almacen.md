# PMDM · Miniapp · almacen

**Para descargar:** los [proyectos terminados](almacen.zip), con las carpetas `almacen-flutter` y `almacen-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`almacen`** es una lista de notas: se escribe una, se pulsa **Añadir** y aparece debajo. Las notas se guardan en una **base de datos del móvil**: al cerrar la app y volver a abrirla, siguen ahí. Se hace dos veces: **`almacen-flutter`**, con sqflite, y **`almacen-android`**, con Room.

| `almacen-flutter`, con dos notas, tras cerrarla y abrirla | `almacen-android`, con dos notas, tras cerrarla y abrirla |
|---|---|
| ![almacen-flutter en el emulador: el campo Nota, el botón Añadir y debajo las notas «Comprar pan» y «Llamar a Ana»](../img/almacen-flutter.png) | ![almacen-android en el emulador: el campo Nota, el botón Añadir y debajo las notas «Comprar pan» y «Llamar a Ana»](../img/almacen-android.png) |

El concepto es uno: la **persistencia en una base de datos**. Lo que está en el estado de la pantalla (UD2) se pierde al cerrar la app; lo que se guarda en la base de datos, no. La base de datos es una pieza en su propio archivo, `NotasBd`, que sabe guardar una nota y leerlas todas; la pantalla solo la usa. No se borran ni se editan notas: solo se añaden y se leen.

Se da por hecho lo visto en la UD2: el estado, los componentes y, en Android, el ViewModel de [`giro`](../../UD2-aplicaciones-e-interfaces/miniapps/02-giro.md). Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0), sqflite 2.4.6
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10, Room 2.8.4, KSP 2.3.4
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Al añadir una nota pasa esto, siempre en este orden:

1. **Se pulsa Añadir.** La pantalla pide a la base de datos que **inserte** la nota: una fila nueva en la tabla `notas`. Como tarda, se hace sin bloquear la pantalla ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)).
2. **Se vuelven a leer las notas.** En Flutter, la pantalla las lee otra vez; en Android, la consulta de Room avisa sola de que la tabla ha cambiado.
3. **La pantalla se vuelve a dibujar** con lo leído: lo que se ve es siempre lo que hay guardado.

Al abrir la app, solo pasan los pasos 2 y 3: se leen las notas guardadas y se dibujan.

```
Añadir ──► insertar en notas.db ──► leer las notas ──► se vuelve a dibujar
abrir la app ─────────────────────► leer las notas ──► se vuelve a dibujar
```

Cada momento escribe un mensaje en la consola. Al abrir la app por primera vez y añadir `Comprar pan` salen, en este orden,

```
leer: []
insertar: Comprar pan
leer: [Comprar pan]
```

y al cerrar la app y volver a abrirla, `leer: [Comprar pan]`.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `almacen-flutter`

**Qué se consigue.** El proyecto `almacen-flutter`, preparado como `estrellas-flutter`, con el paquete **sqflite**.

**Lo que hay que saber.**

- Es el mismo flujo de `hola` ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter)).
- **sqflite** es el paquete de pub.dev que da acceso a SQLite desde Flutter ([apartado 2](../apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)). `flutter pub add` lo apunta en `pubspec.yaml`, en `dependencies`, y lo descarga.
- **sqflite_common_ffi** solo se usa en la prueba: en el ordenador no hay sqflite, y este paquete usa el SQLite de escritorio. Va en `dev_dependencies` (`dev:`), porque la app no lo lleva.

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name almacen_flutter --platforms android almacen-flutter
   cd almacen-flutter
   flutter pub add sqflite dev:sqflite_common_ffi
   code .
   ```

2. Crea `.vscode/settings.json` con el mismo contenido que en `hola-flutter` y recarga VS Code (**Developer: Reload Window**).
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="almacen_flutter"` por `android:label="almacen-flutter"`.

**Comprueba que…** en `pubspec.yaml` están `sqflite:` en `dependencies` y `sqflite_common_ffi:` en `dev_dependencies`, y que `flutter analyze` dice `No issues found!`.

---

## Paso 2 · La base de datos `NotasBd`

**Qué se consigue.** La pieza que guarda y lee las notas, en su propio archivo, `lib/notas_bd.dart`.

**Lo que hay que saber.**

- `openDatabase('notas.db', …)` abre el archivo de la base de datos, en la carpeta privada de la app. La primera vez no existe: se crea y se ejecuta `onCreate`, que crea la tabla con SQL (*Structured Query Language*; [apartado 2](../apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)).
- La tabla `notas` tiene dos columnas: `id`, que pone la base de datos (`AUTOINCREMENT`), y `texto`.
- `insert` añade una fila a partir de un mapa (`{'texto': …}`), y `query` devuelve las filas como una lista de mapas.
- Las tres funciones son `async` y devuelven un `Future`: trabajan con el archivo y tardan. Quien las usa espera el resultado con `await` ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)).
- `NotasBd._(this._bd)` es un constructor privado: la única forma de tener una `NotasBd` es `NotasBd.abrir()`, que antes abre la base de datos.

**Qué hay que hacer.**

En `lib`, crea `notas_bd.dart` con el contenido del desplegable.

<details>
<summary><code>lib/notas_bd.dart</code></summary>

```dart
import 'package:sqflite/sqflite.dart';

// La base de datos de las notas: el archivo notas.db, con la tabla «notas»
class NotasBd {
  NotasBd._(this._bd);

  final Database _bd;

  // Abre la base de datos; la primera vez, crea la tabla
  static Future<NotasBd> abrir() async {
    final bd = await openDatabase(
      'notas.db',
      version: 1,
      onCreate: (bd, version) => bd.execute(
        'CREATE TABLE notas (id INTEGER PRIMARY KEY AUTOINCREMENT, texto TEXT)',
      ),
    );
    return NotasBd._(bd);
  }

  // Guarda una nota: una fila nueva; el id lo pone la base de datos
  Future<void> insertar(String texto) => _bd.insert('notas', {'texto': texto});

  // Todas las notas, en el orden en que se guardaron
  Future<List<String>> leer() async {
    final filas = await _bd.query('notas', orderBy: 'id');
    return [for (final fila in filas) fila['texto'] as String];
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `openDatabase('notas.db', version: 1, onCreate: …)` | Abre el archivo; si no existe, lo crea y ejecuta `onCreate` |
| `CREATE TABLE notas (id INTEGER PRIMARY KEY AUTOINCREMENT, texto TEXT)` | La tabla, con su clave (`id`) y el texto |
| `_bd.insert('notas', {'texto': texto})` | Una fila nueva; el `id` lo pone la base de datos |
| `_bd.query('notas', orderBy: 'id')` | Todas las filas, en el orden en que se guardaron |
| `[for (final fila in filas) fila['texto'] as String]` | De cada fila, solo el texto |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla de las notas

**Qué se consigue.** La pantalla que usa `NotasBd`: el campo, el botón **Añadir** y la lista. Al cerrar la app y volver a abrirla, las notas siguen.

**Lo que hay que saber.**

- La base de datos se abre **una sola vez**, en `main`, antes de `runApp`, y se pasa a la pantalla. `WidgetsFlutterBinding.ensureInitialized()` hace falta para usar un plugin antes de `runApp`.
- La pantalla guarda en su estado la lista que ha **leído** (`_notas`). `_leer` la pide a la base de datos y la guarda con `setState`, como en `estrellas` ([apartado 2](../apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)).
- `_anadir` inserta la nota y vuelve a llamar a `_leer`: la pantalla muestra lo que hay en la base de datos, no lo que se acaba de escribir.
- `initState` se ejecuta una vez, al crear la pantalla: ahí se leen las notas guardadas.
- **Añadir** está desactivado (`onPressed: null`) mientras el campo está vacío; `onChanged` vuelve a dibujar en cada letra para comprobarlo.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'notas_bd.dart';

// almacen-flutter: notas que siguen ahí al cerrar la app
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized(); // para usar sqflite antes de runApp
  final bd = await NotasBd.abrir(); // una sola base de datos para toda la app
  runApp(MaterialApp(
    title: 'almacen-flutter',
    home: PantallaNotas(bd: bd),
  ));
}

class PantallaNotas extends StatefulWidget {
  const PantallaNotas({super.key, required this.bd});

  final NotasBd bd;

  @override
  State<PantallaNotas> createState() => _PantallaNotasState();
}

class _PantallaNotasState extends State<PantallaNotas> {
  final _texto = TextEditingController();
  List<String> _notas = [];

  @override
  void initState() {
    super.initState();
    _leer();
  }

  // Lee las notas guardadas y vuelve a dibujar la pantalla con ellas
  Future<void> _leer() async {
    final notas = await widget.bd.leer();
    debugPrint('leer: $notas');
    setState(() => _notas = notas);
  }

  // Guarda la nota escrita y vuelve a leer
  Future<void> _anadir() async {
    debugPrint('insertar: ${_texto.text}');
    await widget.bd.insertar(_texto.text);
    _texto.clear();
    await _leer();
  }

  @override
  void dispose() {
    _texto.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Column(
            children: [
              Row(
                children: [
                  Expanded(
                    child: TextField(
                      controller: _texto,
                      decoration: const InputDecoration(labelText: 'Nota'),
                      onChanged: (_) => setState(() {}),
                    ),
                  ),
                  FilledButton(
                    onPressed: _texto.text.trim().isEmpty ? null : _anadir,
                    child: const Text('Añadir'),
                  ),
                ],
              ),
              Expanded(
                child: ListView(
                  children: [for (final nota in _notas) ListTile(title: Text(nota))],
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

</details>

| Pieza | Qué hace |
|---|---|
| `final bd = await NotasBd.abrir();` | Abre la base de datos antes de que haya pantalla |
| `PantallaNotas(bd: bd)` | La pantalla recibe la base de datos, como un componente recibe sus datos |
| `List<String> _notas = [];` | El estado: las notas leídas. Empieza vacía |
| `final notas = await widget.bd.leer();` | Espera a que lleguen las notas guardadas |
| `await widget.bd.insertar(_texto.text);` y después `_leer()` | Guarda y vuelve a leer: el flujo de la introducción |
| `ListView(children: [for (final nota in _notas) ListTile(…)])` | Una fila por nota |

2. Sustituye `test/widget_test.dart` por el del desplegable. La prueba añade una nota, quita la pantalla y crea otra: la nota sigue, porque sale de la base de datos. Como la base de datos trabaja de verdad, la prueba va dentro de `tester.runAsync` y espera un poco después de cada operación.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:sqflite_common_ffi/sqflite_ffi.dart';

import 'package:almacen_flutter/main.dart';
import 'package:almacen_flutter/notas_bd.dart';

// Espera de verdad (la base de datos trabaja fuera de la prueba) y vuelve a dibujar
Future<void> esperar(WidgetTester tester) async {
  await Future.delayed(const Duration(milliseconds: 300));
  await tester.pump();
}

// Comprueba el flujo: se añade una nota y sigue ahí al abrir otra vez la base de datos
void main() {
  setUpAll(() async {
    sqfliteFfiInit(); // en el ordenador no hay sqflite: se usa el SQLite de escritorio
    databaseFactory = databaseFactoryFfi;
    await databaseFactory.deleteDatabase('${await getDatabasesPath()}/notas.db');
  });

  testWidgets('la nota sigue al volver a abrir', (tester) async {
    await tester.runAsync(() async {
      await tester.pumpWidget(MaterialApp(home: PantallaNotas(bd: await NotasBd.abrir())));
      await esperar(tester);
      await tester.enterText(find.byType(TextField), 'Comprar pan');
      await tester.pump();
      await tester.tap(find.text('Añadir'));
      await esperar(tester);
      expect(find.text('Comprar pan'), findsOneWidget);

      // Se quita la pantalla y se crea otra: lee la nota de la base de datos
      await tester.pumpWidget(const SizedBox());
      await tester.pumpWidget(MaterialApp(home: PantallaNotas(bd: await NotasBd.abrir())));
      await esperar(tester);
      expect(find.text('Comprar pan'), findsOneWidget);
    });
  });
}
```

</details>

3. En la terminal de VS Code, `flutter analyze` y `flutter test`.
4. Ejecuta la app en el Pixel 9 (**Run** encima de `void main()`). Añade `Comprar pan` y `Llamar a Ana`.
5. Cierra la app del todo: pulsa **Stop** (el cuadrado rojo de la barra de depuración). Ábrela otra vez desde su icono en el emulador.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- al abrirse la app por primera vez, la lista está vacía, y en la *Debug Console* sale `leer: []`;
- **Añadir** está gris con el campo vacío; al añadir `Comprar pan`, sale en la lista, el campo se vacía y en la *Debug Console* salen, en este orden, `insertar: Comprar pan` y `leer: [Comprar pan]`;
- al abrirla otra vez desde su icono, siguen `Comprar pan` y `Llamar a Ana`, como en la imagen de la introducción.

**Si falla…** Si al abrirla desde el icono no sale nada en la *Debug Console*, es normal: la consola solo está unida a la app que arranca **Run**. Pulsa **Run** otra vez y mira el primer mensaje: `leer: [Comprar pan, Llamar a Ana]`.

---

## Paso 4 · Crear `almacen-android` y sus bibliotecas

**Qué se consigue.** El proyecto `almacen-android`, con Room, KSP (*Kotlin Symbol Processing*) y el ViewModel de Compose.

**Lo que hay que saber.**

- Room se añade como las bibliotecas de `navegacion-android`: su nombre y su versión en `libs.versions.toml`, y que la app la usa, en `app/build.gradle.kts` ([apartado 2](../apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)).
- Room genera código al compilar con **KSP**, que es un **plugin** de Gradle: se declara en el `build.gradle.kts` de la raíz, con `apply false`, y se aplica en el de `app`. `ksp(…)` (en lugar de `implementation(…)`) dice que `room-compiler` lo usa KSP al compilar y no va dentro de la app.
- `lifecycle-viewmodel-compose` es la misma biblioteca del ViewModel de `giro-android`.

**Qué hay que hacer.**

1. Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL [*Domain-Specific Language*]): Name `almacen-android`, Package name `dam.almacen`, Save location `C:\dam\pmdm\almacen-android`.
2. En `gradle/libs.versions.toml`, al final de `[versions]`:

   ```toml
   room = "2.8.4"
   ksp = "2.3.4"
   ```

   Al final de `[libraries]`:

   ```toml
   androidx-lifecycle-viewmodel-compose = { group = "androidx.lifecycle", name = "lifecycle-viewmodel-compose", version.ref = "lifecycleRuntimeKtx" }
   androidx-room-runtime = { group = "androidx.room", name = "room-runtime", version.ref = "room" }
   androidx-room-ktx = { group = "androidx.room", name = "room-ktx", version.ref = "room" }
   androidx-room-compiler = { group = "androidx.room", name = "room-compiler", version.ref = "room" }
   ```

   Y al final de `[plugins]`:

   ```toml
   ksp = { id = "com.google.devtools.ksp", version.ref = "ksp" }
   ```

3. En el `build.gradle.kts` de la raíz (*Gradle Scripts > build.gradle.kts (Project: almacen-android)*), dentro de `plugins { }`, al final:

   ```kotlin
   alias(libs.plugins.ksp) apply false
   ```

4. En `app/build.gradle.kts` (*Module :app*), dentro de `plugins { }`, al final:

   ```kotlin
   alias(libs.plugins.ksp)
   ```

   Y dentro de `dependencies { }`, debajo de `implementation(libs.androidx.lifecycle.runtime.ktx)`:

   ```kotlin
   implementation(libs.androidx.lifecycle.viewmodel.compose)
   implementation(libs.androidx.room.runtime)
   implementation(libs.androidx.room.ktx)
   ksp(libs.androidx.room.compiler)
   ```

5. Pulsa **Sync Now**.

**Comprueba que…** el *Gradle sync* termina sin errores y, al pulsar ▶, el emulador muestra **Hello Android!**.

**Si falla…** Si el *sync* dice `Plugin [id: 'com.google.devtools.ksp'] was not found`, falta una de las tres piezas del plugin: la línea de `[plugins]` del `toml` o el `alias` de uno de los dos `build.gradle.kts`.

---

## Paso 5 · La entidad, el DAO y la base de datos

**Qué se consigue.** Las tres piezas de Room, en un archivo, `NotasBd.kt`.

**Lo que hay que saber.**

- **La entidad** `Nota` es la tabla: `@Entity(tableName = "notas")`, y cada objeto es una fila. `@PrimaryKey(autoGenerate = true)` es el `AUTOINCREMENT` de Flutter: el `id` lo pone la base de datos ([apartado 2](../apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)).
- **El DAO** (*Data Access Object*) `NotaDao` son las operaciones. Room escribe su código al compilar, a partir de las anotaciones: `@Insert` guarda un objeto y `@Query` ejecuta el SQL que lleva.
- `insertar` es `suspend`: se llama desde una corrutina ([apartado 4](../apuntes.md#4-lo-que-tarda-asincronía)). `todas` devuelve un **`Flow`**: no da la lista una vez, sino cada vez que cambia la tabla.
- **La base de datos** `NotasBd` une la entidad y el DAO. `obtener` la crea la primera vez y después devuelve la misma: una sola para toda la app.

**Qué hay que hacer.**

En `dam.almacen`, crea `NotasBd.kt` (*New > Kotlin Class/File* → **File**) con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/almacen/NotasBd.kt</code></summary>

```kotlin
package dam.almacen

import android.content.Context
import androidx.room.Dao
import androidx.room.Database
import androidx.room.Entity
import androidx.room.Insert
import androidx.room.PrimaryKey
import androidx.room.Query
import androidx.room.Room
import androidx.room.RoomDatabase
import kotlinx.coroutines.flow.Flow

// La entidad: la tabla «notas»; cada objeto Nota es una fila
@Entity(tableName = "notas")
data class Nota(
    @PrimaryKey(autoGenerate = true) val id: Int = 0, // el id lo pone la base de datos
    val texto: String
)

// El DAO: las operaciones con la tabla
@Dao
interface NotaDao {
    @Insert
    suspend fun insertar(nota: Nota)

    // Un Flow: avisa con la lista nueva cada vez que cambia la tabla
    @Query("SELECT * FROM notas ORDER BY id")
    fun todas(): Flow<List<Nota>>
}

// La base de datos: el archivo notas.db, con una sola instancia para toda la app
@Database(entities = [Nota::class], version = 1, exportSchema = false)
abstract class NotasBd : RoomDatabase() {
    abstract fun notaDao(): NotaDao

    companion object {
        @Volatile private var instancia: NotasBd? = null

        fun obtener(context: Context): NotasBd =
            instancia ?: synchronized(this) {
                instancia ?: Room.databaseBuilder(context, NotasBd::class.java, "notas.db")
                    .build()
                    .also { instancia = it }
            }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `@Entity(tableName = "notas") data class Nota(…)` | La tabla `notas`: un objeto `Nota` por fila |
| `@PrimaryKey(autoGenerate = true) val id: Int = 0` | La clave; con 0, la base de datos pone la siguiente |
| `@Insert suspend fun insertar(nota: Nota)` | Guarda una nota, en una corrutina |
| `@Query("SELECT * FROM notas ORDER BY id") fun todas(): Flow<List<Nota>>` | Todas las notas, y otra vez cada vez que cambie la tabla |
| `@Database(entities = [Nota::class], version = 1, …)` | La base de datos, con su tabla |
| `instancia ?: synchronized(this) { … }` | Si ya existe, la misma; si no, la crea con `Room.databaseBuilder` |

**Comprueba que…** *Build > Make Project* termina con `BUILD SUCCESSFUL`. Si Room no entiende algo de las anotaciones, el error sale aquí, al compilar.

---

## Paso 6 · El ViewModel y la pantalla

**Qué se consigue.** El ViewModel que lee y guarda las notas, y la pantalla que lo usa.

**Lo que hay que saber.**

- `NotasViewModel` es un **`AndroidViewModel`**: recibe la aplicación, que hace falta para abrir la base de datos ([apartado 2](../apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)). `viewModel()` lo crea igual que el de `giro`.
- `notas` es el `Flow` del DAO convertido en un **`StateFlow`** con `stateIn`: siempre tiene un valor (al principio, `emptyList()`) y la pantalla lo lee con `collectAsState()`, como el `uiState` de `giro`.
- `map` se queda con el texto de cada `Nota`, y `onEach` escribe el mensaje `leer:` cada vez que llega una lista nueva.
- `anadir` inserta en una corrutina, con `viewModelScope.launch`: no vuelve a leer, porque el `Flow` avisa solo.
- El texto del campo se guarda en la pantalla con `rememberSaveable`, como en `formulario-android`.

**Qué hay que hacer.**

1. En `dam.almacen`, crea `NotasViewModel.kt` con el contenido del desplegable.

<details>
<summary><code>app/src/main/java/dam/almacen/NotasViewModel.kt</code></summary>

```kotlin
package dam.almacen

import android.app.Application
import android.util.Log
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.flow.onEach
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch

// Lee y guarda las notas. Es un AndroidViewModel: abrir la base de datos necesita la aplicación
class NotasViewModel(application: Application) : AndroidViewModel(application) {
    private val dao = NotasBd.obtener(application).notaDao()

    // Las notas guardadas, como estado para la pantalla: cambian solas cuando cambia la tabla
    val notas: StateFlow<List<String>> = dao.todas()
        .map { filas -> filas.map { it.texto } }
        .onEach { Log.d("almacen", "leer: $it") }
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    // Guarda una nota en una corrutina: la base de datos no se usa desde el hilo principal
    fun anadir(texto: String) {
        Log.d("almacen", "insertar: $texto")
        viewModelScope.launch { dao.insertar(Nota(texto = texto)) }
    }
}
```

</details>

2. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/almacen/MainActivity.kt</code></summary>

```kotlin
package dam.almacen

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.Button
import androidx.compose.material3.ListItem
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.lifecycle.viewmodel.compose.viewModel
import dam.almacen.ui.theme.AlmacenandroidTheme

// almacen-android: notas que siguen ahí al cerrar la app
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            AlmacenandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaNotas(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaNotas(modifier: Modifier = Modifier, viewModel: NotasViewModel = viewModel()) {
    val notas by viewModel.notas.collectAsState()
    var texto by rememberSaveable { mutableStateOf("") }
    Column(modifier = modifier.padding(16.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            OutlinedTextField(
                value = texto,
                onValueChange = { texto = it },
                label = { Text("Nota") },
                modifier = Modifier.weight(1f)
            )
            Button(
                enabled = texto.isNotBlank(),
                onClick = {
                    viewModel.anadir(texto)
                    texto = ""
                }
            ) {
                Text("Añadir")
            }
        }
        LazyColumn {
            items(notas) { nota -> ListItem(headlineContent = { Text(nota) }) }
        }
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `class NotasViewModel(application: Application) : AndroidViewModel(application)` | El ViewModel, con la aplicación para abrir la base de datos |
| `dao.todas().map { … }.onEach { … }.stateIn(…)` | Las notas guardadas, como estado que cambia solo |
| `viewModelScope.launch { dao.insertar(Nota(texto = texto)) }` | Guarda en una corrutina |
| `val notas by viewModel.notas.collectAsState()` | La pantalla lee el estado y se vuelve a dibujar cuando cambia |
| `Button(enabled = texto.isNotBlank(), …)` | **Añadir** activo solo con texto |
| `LazyColumn { items(notas) { … } }` | Una fila por nota, como en `navegacion-android` |

3. Pulsa ▶ y abre **Logcat** con el filtro `tag:almacen`. Añade `Comprar pan` y `Llamar a Ana`.
4. Cierra la app del todo: pulsa **Stop** (■, arriba). Ábrela otra vez desde su icono en el emulador.

**Comprueba que…**

- la primera vez, la lista está vacía y en Logcat sale `leer: []`;
- al añadir `Comprar pan`, sale en la lista y en Logcat salen, en este orden, `insertar: Comprar pan` y `leer: [Comprar pan]`;
- al abrirla desde el icono, siguen las dos notas, como en la imagen de la introducción, y en Logcat sale `leer: [Comprar pan, Llamar a Ana]`.

**Si falla…** Si la app se cierra al añadir con `Cannot access database on the main thread`, se ha llamado a `dao.insertar` fuera de `viewModelScope.launch`.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver que el flujo es el mismo en las dos tecnologías: escribir, leer y dibujar lo leído.

**Lo que hay que saber.**

- Las dos guardan en SQLite, en un archivo de la carpeta privada de la app. Lo que cambia es quién vuelve a leer: en Flutter, la pantalla; en Room, el `Flow` avisa solo ([apartado 2](../apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)).

**Qué hay que hacer.**

1. Abre a la vez `notas_bd.dart` y `NotasBd.kt`, y después `main.dart` con `NotasViewModel.kt` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `almacen-flutter` | `almacen-android` |
|---|---|---|
| La biblioteca | sqflite | Room, con KSP |
| La tabla | `CREATE TABLE notas (…)`, en `onCreate` | `@Entity data class Nota(…)` |
| La clave | `id INTEGER PRIMARY KEY AUTOINCREMENT` | `@PrimaryKey(autoGenerate = true) val id: Int = 0` |
| Guardar | `_bd.insert('notas', {'texto': texto})` | `@Insert suspend fun insertar(nota: Nota)` |
| Leer | `_bd.query('notas', orderBy: 'id')`, una vez | `@Query(…) fun todas(): Flow<List<Nota>>`, que avisa cada vez |
| Una sola base de datos | Se abre en `main` y se pasa a la pantalla | `NotasBd.obtener`, que devuelve siempre la misma |
| Esperar sin bloquear | `async` y `await` | `suspend` y `viewModelScope.launch` |
| Después de guardar | `_leer()` otra vez y `setState` | Nada: el `Flow` emite y Compose recompone |
| Probarlo sin emulador | `flutter test`, con sqflite_common_ffi | — |
| El archivo | `notas.db` | `notas.db` |

**Comprueba que…** en los dos proyectos, añadir `Comprar pan` escribe los mismos dos mensajes, en el mismo orden, y que la nota sigue al cerrar y abrir la app.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `flutter test` dice `databaseFactory not initialized` | La prueba no ejecuta `sqfliteFfiInit()` y `databaseFactory = databaseFactoryFfi`: copia la del paso 3 |
| `MissingPluginException` al ejecutar `almacen-flutter` | El plugin se añadió con la app abierta: pulsa **Stop** y **Run** (no basta el *hot reload*) |
| La nota sale en la lista, pero al cerrar y abrir desaparece | La pantalla la añade a `_notas` en lugar de guardarla con `insertar` y volver a leer (paso 3) |
| `Plugin [id: 'com.google.devtools.ksp'] was not found` | Falta el plugin en el `toml` o en uno de los dos `build.gradle.kts` (paso 4) |
| `Unresolved reference 'viewModel'` | Falta `lifecycle-viewmodel-compose` o el **Sync Now** (paso 4) |
| `Cannot access database on the main thread` | `dao.insertar` está fuera de `viewModelScope.launch` (paso 6) |
| Las notas no se actualizan en Android al añadir | `todas()` no devuelve un `Flow`, o la pantalla no usa `collectAsState()` |
| Logcat muestra demasiados mensajes | Escribe `tag:almacen` en su filtro (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `almacen-flutter` está creado, con sqflite en `dependencies` y sqflite_common_ffi en `dev_dependencies` (paso 1) |  |
| `lib/notas_bd.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: la nota sigue al crear otra pantalla (paso 3) |  |
| En el emulador, `Comprar pan` se añade con `insertar` y `leer`, y sigue al cerrar y abrir la app (paso 3) |  |
| `almacen-android` está creado con Room, KSP y el ViewModel, y el *sync* termina sin errores (paso 4) |  |
| `NotasBd.kt` compila con la entidad, el DAO y la base de datos (paso 5) |  |
| En el emulador, `Comprar pan` se añade, Logcat escribe `insertar` y `leer`, y sigue al cerrar y abrir la app (paso 6) |  |
| En los dos proyectos se localizan la tabla, guardar, leer y cuándo se vuelve a dibujar (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Añade un botón **Borrar todas**, debajo de la lista, que borre todas las notas de la base de datos. Hazlo en las dos versiones.

**Pista.** Hace falta una operación más en la base de datos. En SQL, `DELETE FROM notas` borra todas las filas. Después, el flujo es el mismo de siempre: en Flutter, volver a leer; en Room, nada más.

**Debe salir**, al pulsarlo con dos notas guardadas, la lista vacía y en la consola `leer: []`. Al cerrar y abrir la app, sigue vacía.

<details>
<summary>Solución</summary>

En `notas_bd.dart`, dentro de `NotasBd`:

```dart
  // Borra todas las notas
  Future<void> borrarTodas() => _bd.delete('notas');
```

Y en `main.dart`, después del `Expanded` de la lista:

```dart
              TextButton(
                onPressed: () async {
                  await widget.bd.borrarTodas();
                  await _leer();
                },
                child: const Text('Borrar todas'),
              ),
```

En `NotasBd.kt`, dentro de `NotaDao`:

```kotlin
    @Query("DELETE FROM notas")
    suspend fun borrarTodas()
```

En `NotasViewModel.kt`:

```kotlin
    fun borrarTodas() {
        viewModelScope.launch { dao.borrarTodas() }
    }
```

Y en `MainActivity.kt`, debajo de la `LazyColumn` (con `import androidx.compose.material3.TextButton`):

```kotlin
        TextButton(onClick = { viewModel.borrarTodas() }) { Text("Borrar todas") }
```

- En Flutter, `delete` sin `where` borra todas las filas, y `_leer` deja la pantalla como la base de datos: vacía.
- En Room, `@Query` también sirve para borrar. Al cambiar la tabla, el `Flow` de `todas()` emite la lista vacía y la pantalla se vuelve a dibujar sola: el ViewModel no tiene que avisar a nadie.

</details>

---

## Más práctica

### 1. Ver la base de datos por dentro

Con `almacen-android` en marcha, abre en Android Studio *View > Tool Windows > App Inspection* → **Database Inspector**. Abre la tabla `notas` y añade una nota en el emulador.

<details>
<summary>Explicación</summary>

Sale la tabla `notas` del archivo `notas.db`, con sus columnas `id` y `texto` y una fila por nota. Al añadir una, aparece una fila nueva con el `id` siguiente: es la misma tabla que creó Room a partir de la entidad `Nota`.

</details>

### 2. Desinstalar la app

Con dos notas guardadas, mantén pulsado el icono de `almacen-android` en el emulador → **App info** → **Uninstall**. Vuelve a ejecutarla con ▶.

<details>
<summary>Explicación</summary>

La lista sale vacía: la base de datos está en la carpeta privada de la app, y Android la borra al desinstalarla. Cerrar la app no borra nada; desinstalarla, sí.

</details>

### 3. Girar el móvil en Android

Con dos notas, escribe `A medias` en el campo sin pulsar **Añadir** y gira el emulador.

<details>
<summary>Explicación</summary>

Siguen las dos notas y `A medias`. Las notas, porque están en la base de datos y el ViewModel sobrevive al giro; el texto a medias, porque está en `rememberSaveable`. Son dos formas distintas de conservar algo: el estado de la pantalla, mientras la app está abierta, y la base de datos, para siempre.

</details>

---

## Para ampliar

- **Más operaciones:** Room tiene también `@Update` y `@Delete`, y `@Query` admite parámetros (`WHERE id = :id`). En sqflite, `update` y `delete` reciben un `where`.
- **Cambiar la tabla:** si se añade una columna, hay que subir la `version` de la base de datos y escribir una **migración**, que pasa los datos de la versión vieja a la nueva.
- **Dónde consultar:** los [apuntes de la UD3](../apuntes.md), con las referencias a los libros al final.
