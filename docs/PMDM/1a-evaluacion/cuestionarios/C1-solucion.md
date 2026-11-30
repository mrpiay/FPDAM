# PMDM · Cuestionario C1 · soluciones

Las salidas son las reales: las que dan `flutter analyze` y `flutter test` con Flutter 3.50.1 al hacer cada cambio sobre la copia del proyecto terminado. Lo que se ve en el emulador sale del código de la copia y de los apuntes.

## Cuestiones sobre la miniapp

### `hola-flutter`

**1.** Parte de **`hola-flutter`**. En `lib/main.dart`, quita el `;` del final de esta línea:

```dart
  runApp(const HolaApp());
```

Sin ejecutar la app, escribe `flutter analyze` en la terminal de VS Code y copia lo que sale. ¿Qué quieren decir `lib\main.dart:5:25` y `Expected to find ';'`? Si la app estuviera en marcha en el emulador, ¿qué se vería en él después de guardar?

**Respuesta.** ```
  error - Expected to find ';' - lib\main.dart:5:25 - expected_token

1 issue found.
```

El mensaje tiene la forma de todos los errores de compilación: **archivo, línea y columna**, y qué espera el compilador. En `lib\main.dart`, en la línea 5 y la columna 25 (justo detrás del último paréntesis), el compilador esperaba un `;`. `flutter analyze` lo encuentra sin ejecutar nada. Mientras el código tiene un error, no compila: en el emulador sigue la **última versión que compiló bien**, y el *hot reload* no se aplica hasta que se corrige ([apuntes, apartado 6](../UD1-tecnologias-y-entornos/apuntes.md#6-leer-un-error)).

**2.** Parte de **`hola-flutter`**. En `lib/main.dart`, escribe mal el nombre del widget del texto:

```dart
          child: Txt('Hola, Flutter'),
```

Ejecuta `flutter analyze` y copia lo que sale. Salen dos errores en la misma línea y la misma columna: ¿cuál es la causa y por qué aparece el otro?

**Respuesta.** ```
  error - Invalid constant value - lib\main.dart:17:18 - invalid_constant
  error - The method 'Txt' isn't defined for the type 'HolaApp'. Try correcting the name to the name of an existing method, or defining a method named 'Txt' - lib\main.dart:17:18 - undefined_method

2 issues found.
```

La causa es el segundo: `Txt` no existe, ni como widget ni como función (`undefined_method`). El primero es una **consecuencia**: el texto está dentro de `const MaterialApp(…)`, y todo lo que va dentro de algo `const` tiene que poder crearse una sola vez al compilar; algo que no se sabe qué es no puede serlo (`Invalid constant value`). Al corregir el nombre desaparecen los dos. Por eso se busca el error que explica los demás, que suele ser el primero: aquí los dos están en el mismo sitio y la causa es el nombre ([apuntes, apartado 6](../UD1-tecnologias-y-entornos/apuntes.md#6-leer-un-error)).

**3.** Parte de **`hola-flutter`**. En `lib/main.dart`, quita la palabra `const` de esta línea:

```dart
    return const MaterialApp(
```

Ejecuta `flutter analyze` y pulsa **Run**. ¿Es un error? ¿Qué cambia en la app? ¿Para qué sirve `const` delante de un widget?

**Respuesta.** `flutter analyze` dice `No issues found!` y la app se ve igual: `Hola, Flutter`. No es un error: `const` dice que ese widget **no cambia nunca**, y Flutter lo crea una sola vez en lugar de cada vez que se ejecuta `build`. Es una forma de ahorrar trabajo, no algo que cambie lo que se ve. Sin él, `MaterialApp` y todo lo que lleva dentro se vuelven a crear en cada `build`, con el mismo resultado ([apuntes, apartado 3](../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter)).

**4.** Parte de **`hola-flutter`**. En `lib/main.dart`, cambia el texto `'Hola, Flutter'` por `'Hola, DAM'`, sin tocar `test/widget_test.dart`. Ejecuta `flutter test` y copia las líneas `Expected` y `Actual`. ¿Qué comprueba la prueba? ¿Qué está mal, la app o la prueba?

**Respuesta.** ```
Expected: exactly one matching candidate
  Actual: _TextWidgetFinder:<Found 0 widgets with text "Hola, Flutter": []>
   Which: means none were found but one was expected
```

y al final `Some tests failed.` La prueba dibuja `HolaApp` sin emulador y comprueba que hay **exactamente un** texto `Hola, Flutter`; ahora no hay ninguno. La app hace lo que dice su código; la prueba describe lo que **debería** hacer. Si el cambio es el que se quería, se cambia también la prueba (`find.text('Hola, DAM')`); si no, la prueba ha detectado un cambio que no se quería. `flutter test` ejecuta las pruebas de la carpeta `test` ([apuntes, apartados 2 y 3](../UD1-tecnologias-y-entornos/apuntes.md#2-las-herramientas)).

### `hola-android`

**5.** Parte de **`hola-android`**. En `MainActivity.kt`, dentro de `Greeting`, quita el `$` del texto:

```kotlin
        text = "Hola, name",
```

Pulsa ▶. ¿Qué sale en el emulador? ¿Qué hace el `$` en un texto de Kotlin? ¿Cambia también la vista previa (*Split*)?

**Respuesta.** Sale **`Hola, name`**: sin el `$`, `name` es texto normal. En Kotlin, `$name` dentro de un texto entre comillas pone **el valor** de la variable (es una plantilla de texto); con el `$`, la misma función muestra `Hola, Android` o lo que reciba en `name`. La vista previa también dice `Hola, name`, porque `GreetingPreview` llama a la misma función `Greeting`: el cambio está en el composable, no en quien lo llama ([apuntes, apartado 4](../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android)).

**6.** Parte de **`hola-android`**, **sin ejecutar**. En `build.gradle.kts (Module :app)` está `applicationId = "dam.hola"`. Si se cambiara por `"dam.hola_flutter"` (el de `hola-flutter`) y se pulsara ▶ con `hola-flutter` instalada en el emulador, ¿cuántas apps habría después en el emulador? ¿Por qué?

**Respuesta.** Una sola: `hola-android`. El `applicationId` **identifica la app en el móvil**, y no puede haber dos instaladas con el mismo: al instalar `hola-android` con el identificador de `hola-flutter`, Android la toma como una versión nueva de la misma app y **sustituye** a la que había. Con identificadores distintos (`dam.hola` y `dam.hola_flutter`), las dos conviven ([apuntes, apartado 4](../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android)).

## Cuestiones sobre los apuntes

**7.** ¿Qué diferencia hay entre una app nativa de Android y una de Flutter? Di, para cada una, el lenguaje, cómo se escribe la interfaz y en qué sistemas funciona. ¿Por qué una app de Flutter se ve igual en Android y en iOS?

**Respuesta.** *([apuntes, apartado 1](../UD1-tecnologias-y-entornos/apuntes.md#1-nativo-y-multiplataforma))* La **nativa** se escribe en **Kotlin**, con la interfaz en funciones `@Composable` de **Jetpack Compose**, y sirve solo para Android; a cambio, tiene acceso directo a todo el sistema en cuanto sale y el mejor rendimiento. La de **Flutter** se escribe en **Dart**, con la interfaz hecha de **widgets** unos dentro de otros, y con el mismo código salen apps para Android, iOS, web y escritorio. Se ve igual en todos porque **Flutter dibuja él mismo** la pantalla con su motor gráfico, en lugar de usar los controles de cada sistema.

**8.** ¿Qué es Gradle y qué hace cada vez que se pulsa ▶ en Android Studio? ¿Por qué la primera ejecución de un proyecto tarda unos minutos y las siguientes, segundos? ¿Lo usa también Flutter?

**Respuesta.** *([apuntes, apartados 2 y 5](../UD1-tecnologias-y-entornos/apuntes.md#2-las-herramientas))* **Gradle** es la herramienta que **construye** la app de Android: compila el código, descarga las bibliotecas que faltan y genera el instalable (el APK [*Android Package*]), que después se instala en el emulador y se abre. La primera vez compila todo el proyecto y descarga lo que le falta; después solo compila lo que ha cambiado. Flutter también lo usa: la carpeta `android` de un proyecto de Flutter es un proyecto de Android, y Gradle lo construye con el código de Flutter dentro.

**9.** En un proyecto de Flutter, ¿qué hay en `lib/main.dart`, en `pubspec.yaml`, en `test/`, en `android/` y en `build/`? ¿Cuál de ellas no se toca nunca, y por qué?

**Respuesta.** *([apuntes, apartado 3](../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter))* `lib/main.dart` tiene el código de la app, con `main()`, que llama a `runApp` con el widget raíz; `pubspec.yaml`, el nombre del proyecto y las bibliotecas que usa; `test/`, las pruebas automáticas; `android/`, un proyecto de Android completo con su `AndroidManifest.xml`, en el que se mete el código de Flutter al compilar; y `build/`, lo compilado. `build/` no se toca: se vuelve a generar en cada compilación.

**10.** En `hola-android`, ¿qué hacen `onCreate` y `setContent`? ¿Qué es un composable y para qué sirve `@Preview`?

**Respuesta.** *([apuntes, apartado 4](../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android))* `MainActivity` es el punto de entrada: Android la crea al abrir la app y llama a su `onCreate`, que con `setContent { … }` dice qué se dibuja. Un **composable** es una función marcada con `@Composable` que describe un trozo de pantalla, como `Greeting(name)`, que muestra un `Text`. `@Preview` dibuja un composable en Android Studio, en *Split* o *Design*, sin ejecutar la app.

**11.** ¿Qué diferencia hay entre el *hot reload* de Flutter, el *hot restart* y volver a pulsar ▶ en Android Studio? ¿En cuál de los tres la app no se cierra?

**Respuesta.** *([apuntes, apartado 5](../UD1-tecnologias-y-entornos/apuntes.md#5-el-flujo-de-trabajo))* El ***hot reload*** (al guardar) compila solo lo que ha cambiado, lo mete en la app que ya está funcionando y vuelve a dibujar la pantalla **sin cerrarla**. El ***hot restart*** vuelve a arrancar la app desde `main`, con el código nuevo. En **Android Studio**, el cambio se ve volviendo a pulsar ▶: Gradle compila lo que ha cambiado, instala la app otra vez y la abre. La app sigue abierta solo con el *hot reload*.

**12.** ¿Qué diferencia hay entre un error de compilación y uno de ejecución? Di dónde se ve cada uno en Flutter y en Android, y qué pasa con la app en cada caso.

**Respuesta.** *([apuntes, apartado 6](../UD1-tecnologias-y-entornos/apuntes.md#6-leer-un-error))* Un error de **compilación** impide que el código compile: el editor lo subraya en rojo (en VS Code, la pestaña **Problems**) y, al compilar, sale con `archivo:línea:columna` y lo que se esperaba, en la consola de VS Code o en la ventana **Build** de Android Studio; la app no cambia, y en el emulador sigue la última versión que compiló. Un error de **ejecución** sale con el código ya compilado, mientras la app funciona: la app falla y, en Android, se ve en **Logcat** como `FATAL EXCEPTION`, con la línea donde ocurrió.

**13.** ¿Qué son el `applicationId` y el `minSdk` de `build.gradle.kts`? ¿Qué quiere decir `minSdk = 24`?

**Respuesta.** *([apuntes, apartado 4](../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android))* El `applicationId` (`dam.hola`) **identifica la app** en el móvil: no puede haber dos instaladas con el mismo. El `minSdk` es la **versión de Android más antigua** en la que se puede instalar, dada por su nivel de API (*Application Programming Interface*): `minSdk = 24` es Android 7.0, y en un móvil con una versión anterior no se puede instalar.

**14.** ¿Para qué sirve `flutter doctor` y qué quieren decir `[✓]`, `[!]` y `[✗]`? ¿Qué es un AVD (*Android Virtual Device*) y dónde se crea?

**Respuesta.** *([apuntes, apartado 2](../UD1-tecnologias-y-entornos/apuntes.md#2-las-herramientas))* `flutter doctor` revisa el equipo y dice qué falta para usar Flutter: `[✓]`, bien; `[!]`, falta algo; `[✗]`, no está. Un **AVD** (*Android Virtual Device*) es un emulador: un móvil Android que funciona dentro del ordenador. Se crea en el **Device Manager** de Android Studio, eligiendo un modelo (el Pixel 9) y una versión de Android.
