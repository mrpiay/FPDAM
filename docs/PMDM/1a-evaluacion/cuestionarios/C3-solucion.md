# PMDM · Cuestionario C3 · soluciones

Las salidas son las reales: las de Flutter 3.50.1 y `flutter test` al hacer cada cambio sobre la copia del proyecto terminado, y los errores de compilación de Android Studio (Kotlin 2.2.10). En los mensajes de error, la ruta de cada archivo es la de la copia. Lo demás sale del código de la copia y de los apuntes.

## Cuestiones sobre las miniapps

### `almacen`

**1.** Parte de **`almacen-flutter`**. En `lib/main.dart`, quita la última línea de `_anadir`:

```dart
    await _leer();
```

Pulsa **Run**, escribe `Comprar pan` y pulsa **Añadir**. Copia lo que sale en la *Debug Console*. ¿Aparece la nota en la lista? Cierra la app (deslízala hacia arriba en las recientes) y vuelve a pulsar **Run**: ¿qué sale ahora? ¿Se había guardado?

**Respuesta.** Al añadir:

```
leer: []
insertar: Comprar pan
```

y la nota **no aparece** en la lista, aunque el campo se vacía. Al volver a abrir la app sale `leer: [Comprar pan]`, y la nota está. Sí se había guardado: `insertar` escribe la fila en `notas.db`, pero la pantalla dibuja `_notas`, la lista que leyó al abrirse, y nadie la ha vuelto a leer. El flujo habitual es **escribir → volver a leer → dibujar con lo leído**: sin el segundo paso, lo que se ve deja de ser lo que hay guardado ([apuntes, apartado 2](../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)).

**2.** Parte de **`almacen-android`**. En `NotasViewModel.kt`, guarda la nota sin la corrutina:

```kotlin
    fun anadir(texto: String) {
        Log.d("almacen", "insertar: $texto")
        dao.insertar(Nota(texto = texto))
    }
```

Pulsa ▶ (o *Build > Make Project*) y copia el error de la ventana **Build**. ¿Por qué no compila? ¿Qué hace `viewModelScope.launch { … }`, y por qué Room no deja usar la base de datos desde el hilo principal?

**Respuesta.** ```
e: file:///C:/dam/pmdm/c3/almacen/almacen-android/app/src/main/java/dam/almacen/NotasViewModel.kt:27:13 Suspend function 'suspend fun insertar(nota: Nota): Unit' can only be called from a coroutine or another suspend function.
```

`insertar` es una función `suspend`: puede pausarse mientras espera a la base de datos, y solo se puede llamar desde una **corrutina** u otra función `suspend`; `anadir` no es ninguna de las dos. `viewModelScope.launch { … }` empieza una corrutina, que espera a la base de datos **sin bloquear** el hilo principal y se cancela sola si el ViewModel desaparece. El hilo principal dibuja la pantalla y atiende los toques: si se quedara esperando, la app se congelaría y, con unos segundos, Android mostraría «La aplicación no responde» (ANR). Por eso Room lo prohíbe ([apuntes, apartado 4](../UD3-persistencia-y-servicios/apuntes.md#4-lo-que-tarda-asincronía)).

### `ajustes`

**3.** Parte de **`ajustes-flutter`**. En `lib/main.dart`, cambia la clave con la que se guarda, en `_cambiar` (con un cero en lugar de la `o`):

```dart
    await guardarPeso('pes0', nuevo);
```

Pulsa **Run** y pulsa **+** dos veces. Copia lo que sale en la *Debug Console*. ¿Qué peso se ve? ¿Se ha guardado algo? ¿Por qué el peso no pasa de 1?

**Respuesta.** ```
leer: peso 1
guardar: peso 2
leer: peso 1
guardar: peso 2
leer: peso 1
```

y se ve `Peso: 1` todo el rato. Sí se guarda algo: el valor 2 con la clave `pes0`. Pero `_leer` lee la clave `peso`, que no existe, y la lectura da el valor por defecto (`?? 1`). Como se dibuja siempre lo leído, el peso vuelve a 1, y la segunda vez se vuelve a guardar 2, porque `FilaPeso` avisa con el peso que muestra más uno. En las preferencias, cada valor es de su **clave**: se guarda y se lee con la misma ([apuntes, apartado 3](../UD3-persistencia-y-servicios/apuntes.md#3-preferencias-shared_preferences-y-datastore)).

### `descarga`

**4.** Parte de **`descarga-flutter`**. En `lib/descarga.dart`, quita la `/` del final de `urlBase`:

```dart
    'https://raw.githubusercontent.com/mrpiay/NTFOR_DAM2627_PMDM/main/valora/ejemplo';
```

Pulsa **Run**. ¿Qué se ve y qué sale en la consola? ¿Qué dirección se ha pedido? ¿Se cierra la app?

**Respuesta.** Se ve `Error: código 404`, y en la consola:

```
pantalla: Cargando…
pantalla: Error: código 404
```

La dirección se forma pegando `urlBase` y el archivo: sin la `/`, se pide `…/valora/ejemplovalora1.json`, que no existe, y GitHub responde con el código **404**. La app no se cierra: `descargarNotas` lanza el motivo (`código 404`) y `FutureBuilder` dibuja el estado de **error**, uno de los tres estados de una descarga ([apuntes, apartado 5](../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json)).

**5.** Parte de **`descarga-android`**. En `Descarga.kt`, haz el mismo cambio: quita la `/` del final de `URL_BASE`. Pulsa ▶ y mira Logcat sin filtro de etiqueta. ¿Qué pasa ahora? ¿Qué dice la línea `Caused by` que explica el problema? ¿Por qué aquí no sale `Error: código 404`?

**Respuesta.** La app **se cierra** al abrirse, y en Logcat sale un `FATAL EXCEPTION`; entre sus causas (`Caused by:`) está

```
java.lang.IllegalArgumentException: baseUrl must end in /: https://raw.githubusercontent.com/mrpiay/NTFOR_DAM2627_PMDM/main/valora/ejemplo
```

Retrofit comprueba la **URL base** (URL, *Uniform Resource Locator*) al crear el objeto `Retrofit` y la rechaza si no termina en `/`, porque es la parte común a la que se añade `valora1.json`. El error no llega a ser una petición: salta al crear el servicio, la primera vez que `descargarNotas` lo usa, y no es ni una `HttpException` ni una `IOException`, que son los dos únicos casos que recoge `PantallaDescarga`. Una excepción que nadie recoge cierra la app ([apuntes, apartado 5](../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json), y [UD1, apartado 6](../UD1-tecnologias-y-entornos/apuntes.md#6-leer-un-error)).

### `sensores`

**6.** Parte de **`sensores-flutter`**, **sin ejecutar la app**. Crea en la copia `test/sacudidas_test.dart` con este código y ejecútalo con `flutter test test/sacudidas_test.dart`. Copia lo que sale. Calcula el módulo de `20, 10, 10` y de `20, 15, 10` en gravedades y explica por qué uno es una sacudida y el otro no. ¿Por qué cuenta también `0, 0, -30`?

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:sensores_flutter/sacudidas.dart';

void main() {
  test('sacudidas', () {
    print('quieto: ${esSacudida(0, 0, 9.8)}');
    print('20, 10, 10: ${esSacudida(20, 10, 10)}');
    print('20, 15, 10: ${esSacudida(20, 15, 10)}');
    print('0, 0, -30: ${esSacudida(0, 0, -30)}');
  });
}
```

**Respuesta.** ```
quieto: false
20, 10, 10: false
20, 15, 10: true
0, 0, -30: true
```

El módulo es `√(x² + y² + z²)`, dividido entre 9,8 para pasarlo a gravedades. Quieto, mide la gravedad: 1. Con `20, 10, 10`, `√600 ≈ 24,5`, unas **2,5** gravedades: no llega al umbral de **2,7**. Con `20, 15, 10`, `√725 ≈ 26,9`, unas **2,74**: lo pasa. Con `0, 0, -30`, el módulo es 30, unas 3,06: el signo solo dice el sentido, y al elevar al cuadrado desaparece. Lo que cuenta es lo **fuerte** que es la aceleración, no hacia dónde ([apuntes, apartado 7](../UD3-persistencia-y-servicios/apuntes.md#7-sensores)).

**7.** Parte de **`sensores-android`**. En `Sacudidas.kt`, borra la última línea de `DisposableEffect`:

```kotlin
        onDispose { gestor.unregisterListener(oyente) }
```

Pulsa ▶ y copia los errores de la ventana **Build**. ¿Qué exige `DisposableEffect` y por qué? ¿Qué pasaría con la batería si el sensor no se dejara de escuchar?

**Respuesta.** ```
e: file:///C:/dam/pmdm/c3/sensores/sensores-android/app/src/main/java/dam/sensores/Sacudidas.kt:45:9 Return type mismatch: expected 'DisposableEffectResult', actual 'Unit'.
e: file:///C:/dam/pmdm/c3/sensores/sensores-android/app/src/main/java/dam/sensores/Sacudidas.kt:46:13 Type mismatch: inferred type is 'Boolean', but 'DisposableEffectResult' was expected.
```

El bloque de `DisposableEffect` tiene que **terminar** con `onDispose { … }`: lo que se hace al salir de la pantalla. Sin él, lo último del bloque es el `if` que registra el sensor, y el compilador encuentra `Unit` y `Boolean` (lo que devuelve `registerListener`) donde esperaba ese resultado: los dos errores tienen la misma causa. Compose obliga a decir cómo se deshace lo que se hace al entrar. Un sensor que se sigue escuchando al salir manda valores aunque no se vean y **gasta batería**: se escucha solo mientras se ve la pantalla ([apuntes, apartado 7](../UD3-persistencia-y-servicios/apuntes.md#7-sensores)).

### `ubicacion`

**8.** Parte de **`ubicacion-flutter`**, **sin ejecutar la app**. Crea en la copia `test/distancias_test.dart` con este código y ejecútalo con `flutter test test/distancias_test.dart`. Copia lo que sale. ¿Desde cuáles de esos sitios se podría valorar en el proyecto 2 de `valora`? ¿Qué orden de `adb` (*Android Debug Bridge*) pondría el emulador en A Coruña?

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:ubicacion_flutter/ubicacion.dart';

void main() {
  test('distancias', () {
    print('Obradoiro: ${kmAlCentro(42.8806, -8.5446).toStringAsFixed(1)} km');
    print('Praza de Galicia: ${kmAlCentro(42.8758, -8.5442).toStringAsFixed(1)} km');
    print('A Coruña: ${kmAlCentro(43.3713, -8.3960).toStringAsFixed(1)} km');
    print('Puerta del Sol: ${kmAlCentro(40.4168, -3.7038).toStringAsFixed(1)} km');
  });
}
```

**Respuesta.** ```
Obradoiro: 0.0 km
Praza de Galicia: 0.5 km
A Coruña: 55.9 km
Puerta del Sol: 487.1 km
```

En `valora` solo se puede valorar a **1 km o menos** del centro: desde el Obradoiro (el propio centro) y desde la Praza de Galicia. La distancia se calcula sin permiso ni emulador, porque solo es una cuenta con dos puntos; lo que necesita el permiso es saber la posición del móvil. En el emulador, `adb emu geo fix -8.3960 43.3713`: **primero la longitud** y después la latitud ([apuntes, apartado 8](../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación)).

**9.** Parte de **`ubicacion-flutter`**. En `lib/ubicacion.dart`, cambia la última línea de `pedirPermisoUbicacion`:

```dart
  return permiso == LocationPermission.always;
```

Pulsa **Run**, pulsa el botón y responde **While using the app** en el diálogo. ¿Qué dice la pantalla y qué sale en la consola? ¿Qué permiso ha dado la persona y qué comprueba ahora la app?

**Respuesta.** La pantalla dice `Sin permiso de ubicación` y la consola, `permiso: denegado`, aunque se ha concedido. **While using the app** concede la ubicación mientras se usa la app, y geolocator la devuelve como `LocationPermission.whileInUse`; ahora la app solo acepta `always`, que es la ubicación **en segundo plano** (con la app cerrada), un permiso aparte que no se ha pedido ni hace falta. La app tiene que aceptar lo que basta para lo que hace: para medir una distancia con la app abierta, `whileInUse` ([apuntes, apartados 6 y 8](../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación)).

### `aviso`

**10.** Parte de **`aviso-android`**, **sin ejecutar**. Lee `Aviso.kt` y `MainActivity.kt`. ¿Qué hace cada pieza: `AvisoWorker`, `programarAviso` y `mostrarAviso`? Si se pulsa el botón y se cierra la app enseguida, ¿quién ejecuta `doWork` a los 10 segundos, y qué líneas salen en Logcat (`tag:aviso`), en orden, desde que se pulsa el botón con el permiso concedido?

**Respuesta.** `programarAviso` le encarga a **WorkManager** un trabajo de una vez (`OneTimeWorkRequestBuilder<AvisoWorker>()`) con un retraso de 10 segundos (`setInitialDelay`), y ahí termina lo que hace la app. `AvisoWorker` es el trabajo: su `doWork` llama a `mostrarAviso` y devuelve `Result.success()`. `mostrarAviso` crea el canal «Avisos» y muestra la notificación «Recordatorio». A los 10 segundos, **Android** ejecuta `doWork` en segundo plano, aunque la app esté cerrada: si hace falta, la arranca sin pantalla, solo para eso. En Logcat:

```
permiso: concedido
programar: aviso en 10 s
segundo plano: aviso
```

la última, a los 10 segundos ([apuntes, apartado 9](../UD3-persistencia-y-servicios/apuntes.md#9-notificaciones-y-segundo-plano)).

**11.** Parte de **`aviso-flutter`**, **sin ejecutar**. En `lib/aviso.dart`, ¿por qué `alLlegarLaHora` lleva `@pragma('vm:entry-point')`? ¿Por qué `mostrarAviso` llama a `prepararAvisos()` si `main` ya lo hace al arrancar?

**Respuesta.** Porque `alLlegarLaHora` es la función que ejecuta Android en segundo plano cuando llega la hora, con la app **cerrada**: no la llama ningún código de la app, y `@pragma('vm:entry-point')` hace que se conserve al compilar y exista cuando Android la despierte. Y `mostrarAviso` llama a `prepararAvisos()` porque, en segundo plano, la app **no ha arrancado**: `main` no se ha ejecutado, y las notificaciones no están preparadas. Con la app abierta, prepararlas otra vez no cambia nada ([apuntes, apartado 9](../UD3-persistencia-y-servicios/apuntes.md#9-notificaciones-y-segundo-plano)).

## Cuestiones sobre el proyecto 2 de `valora`

**12.** Parte de **`valora-flutter`** del proyecto 2 terminado (descomprime `valora-2-terminado.zip` en `C:\dam\pmdm\c3\valora`), **sin ejecutar la app**. Crea en la copia `test/medias_test.dart` con este código y ejecútalo con `flutter test test/medias_test.dart`. Copia lo que sale y comprueba a mano la primera línea y la última.

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:valora_flutter/valoracion.dart';

void main() {
  test('medias', () {
    const a = Valoracion(modulo: 'SI', docente: 4, materiales: 5, clases: 3, comentario: 'x');
    const b = Valoracion(modulo: 'SI', docente: 2, materiales: 2, clases: 2, comentario: 'y');
    print('a, pesos 2 1 1: ${mediaGlobal([a], [2, 1, 1])}');
    print('a, pesos 1 1 5: ${mediaGlobal([a], [1, 1, 5])}');
    print('a y b, pesos 1 1 1: ${mediaGlobal([a, b], [1, 1, 1])}');
    print('docente de a y b: ${media([a, b].map((v) => v.docente))}');
    print('a y b, pesos 1 3 1: ${mediaGlobal([a, b], [1, 3, 1])}');
  });
}
```

**Respuesta.** ```
a, pesos 2 1 1: 4.0
a, pesos 1 1 5: 3.4
a y b, pesos 1 1 1: 3.0
docente de a y b: 3.0
a y b, pesos 1 3 1: 3.2
```

En cada valoración, cada nota cuenta **tantas veces como su peso**, y se divide entre la suma de los pesos; después se hace la media de todas las valoraciones. Con `a` y los pesos 2, 1 y 1: `(4·2 + 5 + 3) / 4 = 16 / 4 = 4,0`. Con `a` y `b` y los pesos 1, 3 y 1: `a` da `(4 + 15 + 3) / 5 = 4,4` y `b`, `(2 + 6 + 2) / 5 = 2,0`; su media, `(4,4 + 2,0) / 2 = 3,2`. Los pesos se guardan en las preferencias (`ajustes`) y las valoraciones, en la base de datos (`almacen`): la media global junta las dos.

**13.** Parte de **`valora-flutter`** del proyecto 2 terminado, **sin ejecutar**. En `lib/comprobar_centro.dart`, alguien cambia `km <= 1` por `km <= 500`. Con el emulador en la Puerta del Sol, ¿qué diría el botón **Comprobar ubicación** y podría enviarse una valoración? ¿Qué se guardaría de la ubicación en la base de datos, con el cambio y sin él?

**Respuesta.** Diría `En el centro`, porque 487,1 km es menos de 500, y **Enviar** se activaría con las tres notas. De la ubicación **no se guarda nada**, ni con el cambio ni sin él: `ComprobarCentro` pide la posición, calcula la distancia y avisa con un **sí o un no** (`onComprobado(enCentro)`); la posición no sale de ese widget, y la tabla `valoraciones` solo tiene el módulo, las tres notas y el comentario. Es la **minimización de datos**: para saber si se está en el centro basta con la distancia, y la valoración sigue siendo anónima ([apuntes, apartado 8](../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación)).

**14.** Parte del proyecto 2 terminado, **sin ejecutar**. Al pulsar **Enviar** en el detalle, la valoración se inserta en la base de datos y el resumen pasa a `Valoraciones: 1`. ¿Qué hace que el resumen cambie en `valora-flutter`? ¿Y en `valora-android`? ¿En cuál de las dos hay que volver a leer a mano?

**Respuesta.** En **`valora-flutter`**, `_enviar` inserta con `await widget.bd.insertar(…)` y después llama a `_leer()`, que vuelve a consultar las valoraciones del módulo y las guarda con `setState`: se vuelve a leer **a mano**, como en `almacen-flutter`. En **`valora-android`**, `enviar` del ViewModel solo inserta, en una corrutina; la consulta del DAO (*Data Access Object*), `todas()`, devuelve un **`Flow`** que avisa solo cada vez que cambia la tabla, el ViewModel lo convierte con `stateIn` en el `StateFlow` `uiState`, y la pantalla, que lo lee con `collectAsState()`, se vuelve a dibujar. En las dos se cumple el mismo flujo: escribir, leer y dibujar con lo leído ([apuntes, apartado 2](../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room)).

## Cuestiones sobre los apuntes

**15.** ¿Dónde guardarías cada una de estas cosas, en las preferencias, en una base de datos o en un archivo: el peso de cada nota, las valoraciones de todos los módulos, una foto, y si se ha elegido el modo oscuro? ¿Qué pasa con el estado de la UD2 (`setState`, `remember`, el ViewModel) al cerrar la app?

**Respuesta.** *([apuntes, apartado 1](../UD3-persistencia-y-servicios/apuntes.md#1-lo-que-se-guarda-en-el-móvil))* El **peso** y el **modo oscuro**, en las preferencias: son valores sueltos, cada uno con su clave. Las **valoraciones**, en una base de datos: muchos registros con la misma forma, en una tabla, que se pueden consultar (las de un módulo). La **foto**, en un archivo. El estado de la UD2 vive en la **memoria** de la app, y al cerrarla desaparece; lo guardado en el almacenamiento sigue ahí al volver a abrirla, en la carpeta privada de la app, hasta que se desinstala.

**16.** ¿Qué es el hilo principal y qué pasa si se queda esperando a la red? ¿Cómo se espera algo que tarda sin bloquearlo, en Dart y en Kotlin?

**Respuesta.** *([apuntes, apartado 4](../UD3-persistencia-y-servicios/apuntes.md#4-lo-que-tarda-asincronía))* El **hilo principal** dibuja la pantalla y atiende los toques. Si se queda esperando, la app se congela y, con unos segundos, Android muestra «La aplicación no responde» (ANR); además, Android no deja usar la red desde él (`NetworkOnMainThreadException`). En **Dart**, lo que tarda devuelve un `Future`, y en una función `async` se espera con `await` sin bloquear. En **Kotlin**, lo que tarda es una función `suspend`, que se llama desde una corrutina: `viewModelScope.launch { … }`, `rememberCoroutineScope().launch { … }` o `LaunchedEffect`.

**17.** ¿Qué diferencia hay entre un permiso normal y uno peligroso? Clasifica `INTERNET`, `ACCESS_FINE_LOCATION`, `POST_NOTIFICATIONS` y `CAMERA`. ¿Qué tiene que hacer la app si la persona deniega un permiso peligroso?

**Respuesta.** *([apuntes, apartado 6](../UD3-persistencia-y-servicios/apuntes.md#6-permisos))* Todos se **declaran** en `AndroidManifest.xml`. Los **normales** se conceden solos al instalar: `INTERNET`. Los **peligrosos** se **piden** además mientras se usa la app, con el diálogo del sistema, justo cuando hacen falta: `ACCESS_FINE_LOCATION`, `POST_NOTIFICATIONS` (desde Android 13) y `CAMERA`. Si la persona lo deniega, la app **tiene que seguir funcionando**: dice que no tiene el permiso (`Sin permiso de ubicación`) y sigue, sin cerrarse.

**18.** ¿Qué diferencia hay entre `ACCESS_COARSE_LOCATION` y `ACCESS_FINE_LOCATION`? ¿Qué puede hacer la persona desde Android 12? ¿Qué es la minimización de datos y cómo la cumple `valora`?

**Respuesta.** *([apuntes, apartado 8](../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación))* `COARSE` es la ubicación **aproximada** (cientos de metros) y `FINE`, la **precisa** (unos metros). Desde Android 12, aunque la app pida las dos, la persona puede dar solo la aproximada, y la app tiene que funcionar igual (por eso `ubicacion` comprueba solo la aproximada). La **minimización de datos** es pedir la ubicación solo cuando hace falta, con la precisión necesaria, decir para qué se usa y **no guardarla ni enviarla** si no hace falta. `valora` la usa solo para calcular la distancia al centro y se queda con un sí o un no.

**19.** ¿Cuándo se usa una corrutina (o un `Future`), un servicio de primer plano y WorkManager? ¿Qué le pasa a cada uno si se cierra la app? Pon un ejemplo de cada uno.

**Respuesta.** *([apuntes, apartado 9](../UD3-persistencia-y-servicios/apuntes.md#9-notificaciones-y-segundo-plano))* Una **corrutina** o un `Future`, para lo que tarda mientras se usa la pantalla, como descargar las valoraciones: si se cierra la app, se cancela. Un **servicio de primer plano**, para algo largo que la persona **ve** que sigue, como la música: sigue con la app cerrada, con su notificación visible. **WorkManager**, para algo que **tiene que hacerse**, aunque sea más tarde, como el recordatorio para valorar: se hace igualmente cuando toca, aunque la app se cierre o el móvil se reinicie, y se le pueden poner condiciones.

**20.** ¿Qué diferencia hay entre Bluetooth clásico y BLE (*Bluetooth Low Energy*)? ¿Qué pasos se dan para comunicar dos dispositivos, y qué permisos hacen falta desde Android 12? ¿Por qué no se prueba en el emulador?

**Respuesta.** *([apuntes, apartado 10](../UD3-persistencia-y-servicios/apuntes.md#10-bluetooth))* El **clásico** es para mucho tráfico continuo (audio, auriculares); **BLE** (*Bluetooth Low Energy*), para pocos datos con poco consumo (pulseras, sensores). Un dispositivo se hace **detectable**, el otro lo **busca** y le pide conexión; al aceptarla se **vinculan** (se guardan las claves) y, después, cada vez se **conectan** y abren un canal (`BluetoothSocket`; RFCOMM [*Radio Frequency Communication*] en el clásico). Los permisos son `BLUETOOTH_SCAN`, `BLUETOOTH_CONNECT` y `BLUETOOTH_ADVERTISE`, que se piden mientras se usa la app. El emulador no tiene Bluetooth: hacen falta dos dispositivos reales.

**21.** ¿Qué diferencia hay entre un APK (*Android Package*) y un AAB (*Android App Bundle*), y entre la versión de depuración y la de publicación? ¿Qué hay que activar en un móvil real para instalar la app desde Android Studio o VS Code? Para un mapa de Google, ¿qué hace falta además del permiso y la posición?

**Respuesta.** *([apuntes, apartados 11 y 12](../UD3-persistencia-y-servicios/apuntes.md#12-instalar-la-app-en-un-móvil-real))* El **APK** es el archivo que se instala; el **AAB** es el formato para publicar en Google Play, que genera un APK a medida de cada móvil. La de **depuración** se firma con una clave de prueba; la de **publicación**, con una clave propia que hay que guardar, porque sin ella no se puede actualizar la app. En el móvil se activan las **opciones de desarrollador** (tocando siete veces el número de compilación) y la **depuración USB** (*Universal Serial Bus*): al conectarlo, aparece en la lista de dispositivos y ▶ instala la app. Un mapa de Google necesita una **clave de API** (*Application Programming Interface*), restringida al paquete y a la huella de la app, que va en el manifiesto y no se sube a un repositorio público.
