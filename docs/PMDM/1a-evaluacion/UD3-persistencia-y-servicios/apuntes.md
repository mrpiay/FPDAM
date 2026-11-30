# PMDM · UD3 · Persistencia, conectividad y servicios del dispositivo móvil

Lo mínimo que hace falta para las miniapps de la unidad: qué se guarda en el móvil y dónde ([`almacen`](miniapps/01-almacen.md) y [`ajustes`](miniapps/02-ajustes.md), apartados 1 a 3); por qué lo que tarda no se hace en el hilo principal (4); cómo se descargan datos de Internet ([`descarga`](miniapps/03-descarga.md), 5); qué es un permiso y cómo se pide (6); cómo se leen los sensores ([`sensores`](miniapps/04-sensores.md), 7) y la ubicación ([`ubicacion`](miniapps/05-ubicacion.md), 8), y cómo llega una notificación aunque la app esté cerrada ([`aviso`](miniapps/06-aviso.md), 9). Bluetooth (10), los mapas (11) y la instalación en un móvil real (12) se estudian solo aquí.

---

## 1. Lo que se guarda en el móvil

**En una frase:** lo que tiene que seguir ahí al cerrar la app se guarda en el almacenamiento del móvil; lo que está solo en memoria se pierde.

- El estado de la UD2 (`setState`, `remember`, el ViewModel) vive en la **memoria** de la app: al cerrarla, desaparece.
- Lo que se guarda en el **almacenamiento** del móvil sigue ahí al volver a abrirla. Cada app tiene su propia carpeta privada: las demás no la ven, y se borra al desinstalarla.
- Hay tres formas, según lo que se guarda:

| | Preferencias | Base de datos | Archivos |
|---|---|---|---|
| Qué guarda | Unos pocos valores sueltos, cada uno con su **clave** | Muchos **registros** con la misma forma, en tablas | Fotos, documentos, datos sin estructura |
| Ejemplo | El peso de una nota | Las notas, las valoraciones | Una foto |
| Consultas | No: se lee el valor de una clave | Sí, con SQL (*Structured Query Language*) | No |
| Flutter | `shared_preferences` | `sqflite` | `dart:io` |
| Android | DataStore | Room | `File` |

---

## 2. Una base de datos en el móvil: sqflite y Room

**En una frase:** las dos guardan los registros en **SQLite**, una base de datos que es un solo archivo dentro de la carpeta de la app.

- **SQLite** es una base de datos relacional que no necesita servidor: la app abre el archivo (`notas.db`) y le habla en SQL. Android la trae de serie.
- **Una tabla, una fila por registro:** la tabla `notas` tiene dos columnas, `id` y `texto`. El `id` lo pone la base de datos (`AUTOINCREMENT`, `autoGenerate = true`): cada nota nueva tiene el siguiente.
- **sqflite** (Flutter): se abre la base de datos con `openDatabase`, que la primera vez ejecuta `onCreate` para crear la tabla (`CREATE TABLE …`). Después, `insert` añade una fila y `query` devuelve las filas como mapas (`{'id': 1, 'texto': 'Comprar pan'}`).
- **Room** (Android) escribe el SQL repetitivo por ti a partir de tres piezas:
  - la **entidad** (`@Entity`): la tabla. Cada objeto de la clase es una fila;
  - el **DAO** (`@Dao`, *Data Access Object*): las operaciones, con anotaciones (`@Insert`, `@Query("SELECT …")`);
  - la **base de datos** (`@Database`): une las entidades y los DAO. Hay **una sola** instancia para toda la app: se crea la primera vez y después se devuelve la misma.
- Room genera el código al compilar con **KSP** (*Kotlin Symbol Processing*), un plugin de Gradle. Un plugin se **declara** en el `build.gradle.kts` de la raíz (`apply false`) y se **aplica** en el de `app`.
- Una consulta de Room que devuelve un **`Flow`** avisa con la lista nueva cada vez que cambia la tabla. En el ViewModel, **`stateIn`** lo convierte en un `StateFlow` que la pantalla lee con `collectAsState()`, como en `giro`. `SharingStarted.WhileSubscribed(5_000)` mantiene la escucha mientras alguna pantalla lo lee, y 5 segundos más, para no cortarla al girar.
- Abrir la base de datos necesita la aplicación (el **contexto**): por eso el ViewModel de `almacen-android` es un **`AndroidViewModel`**, que la recibe.

| | sqflite | Room |
|---|---|---|
| La tabla | `CREATE TABLE notas (…)`, en `onCreate` | `@Entity data class Nota(…)` |
| Guardar | `bd.insert('notas', {'texto': …})` | `@Insert suspend fun insertar(nota: Nota)` |
| Leer | `bd.query('notas')`, cuando se pide | `@Query("SELECT …") fun todas(): Flow<…>`, que avisa sola |
| Cuándo se vuelve a dibujar | Al leer otra vez y llamar a `setState` | Al cambiar la tabla: el `Flow` emite y Compose recompone |

**Flujo habitual:** escribir en la base de datos → volver a leer → dibujar con lo leído. Lo que se ve en la pantalla es siempre lo que hay guardado.

---

## 3. Preferencias: shared_preferences y DataStore

**En una frase:** las preferencias guardan valores sueltos con un nombre (la **clave**), como un diccionario que no se borra al cerrar la app.

- Cada valor se guarda y se lee con su clave: `'peso'` → `3`. Si la clave todavía no existe, la lectura da `null`, y la app usa un valor por defecto (`?? 1`).
- **shared_preferences** (Flutter): `SharedPreferences.getInstance()` da el almacén; `getInt('peso')` lee y `setInt('peso', 3)` guarda. En Android, por debajo, usa las preferencias del sistema.
- **DataStore** (Android, *Preferences DataStore*): el archivo se declara una vez con `preferencesDataStore(name = "ajustes")`. Cada clave tiene tipo (`intPreferencesKey("peso")`). Se lee con **`data`**, un `Flow` que avisa cada vez que cambia algo, y se guarda con **`edit { }`**, que es `suspend`.
- No sirven para muchos registros ni para buscar entre ellos: para eso, la base de datos del apartado 2.

| | shared_preferences | DataStore |
|---|---|---|
| El almacén | `SharedPreferences.getInstance()` | `Context.ajustes`, con `preferencesDataStore` |
| La clave | Un texto: `'peso'` | `intPreferencesKey("peso")` |
| Leer | `getInt('peso')`, cuando se pide | `data.map { it[clave] }`, un `Flow` que avisa solo |
| Guardar | `setInt('peso', 3)` | `edit { it[clave] = 3 }` |

---

## 4. Lo que tarda: asincronía

**En una frase:** guardar, leer o descargar puede tardar, y mientras tanto la pantalla tiene que seguir respondiendo; por eso esas operaciones son **asíncronas**.

- El **hilo principal** dibuja la pantalla y atiende los toques. Si se queda esperando a la base de datos o a la red, la app se congela; si son unos segundos, Android muestra el aviso «La aplicación no responde» (ANR, *Application Not Responding*).
- **En Dart**, una operación que tarda devuelve un **`Future`** (un resultado que llegará). En una función **`async`**, **`await`** espera ese resultado sin bloquear el hilo: mientras tanto, Flutter sigue dibujando.
- **En Kotlin**, una función **`suspend`** puede pausarse mientras espera sin bloquear el hilo. Se llama desde una **corrutina**: `viewModelScope.launch { … }` en un ViewModel, `rememberCoroutineScope().launch { … }` o `LaunchedEffect` en un composable. La corrutina se cancela sola si el ViewModel o la pantalla desaparecen.
- Room no deja usar la base de datos desde el hilo principal (*Cannot access database on the main thread*), y Android no deja usar la red desde él (`NetworkOnMainThreadException`).

| | Dart | Kotlin |
|---|---|---|
| Algo que tarda | Devuelve un `Future<T>` | Es una función `suspend` |
| Esperarlo | `await`, dentro de una función `async` | Llamarlo dentro de una corrutina |
| Empezar | Llamar a la función `async` | `launch { … }` o `LaunchedEffect` |

---

## 5. Datos de Internet: HTTP y JSON

**En una frase:** la app pide un archivo a un servidor con **HTTP** (*HyperText Transfer Protocol*) y el servidor responde con un **código** y un contenido, normalmente en **JSON** (*JavaScript Object Notation*).

- **La petición:** una dirección (URL, *Uniform Resource Locator*) y un método. **GET** recupera datos y **POST** los envía. Para leer un archivo publicado basta con un GET.
- **La respuesta** lleva un **código** de tres cifras: **200**, correcto; **404**, no existe; **500**, error del servidor. Si no hay conexión, no llega ninguna respuesta.
- **HTTPS** (*HTTP Secure*) es HTTP **cifrado**: nadie puede leer ni cambiar los datos por el camino. Android no deja usar HTTP sin cifrar salvo que se configure: siempre `https://`.
- **JSON** (*JavaScript Object Notation*) es texto con objetos entre `{ }` y listas entre `[ ]`: `[{"id": 1, "nota": 4}, {"id": 2, "nota": 5}]`. La app lo convierte en objetos: en Dart, con `jsonDecode`; en Kotlin, con **kotlinx.serialization** (`@Serializable`), y los nombres de los campos tienen que coincidir.
- **Retrofit** (Android) convierte el servicio web en una **interfaz** de Kotlin: se declara la función con `@GET("valora{evaluacion}.json")` y Retrofit escribe el código que hace la petición. Se crea **un solo** objeto `Retrofit` con la **URL base** (la parte común de todas las direcciones, terminada en `/`) y un **conversor** de JSON. En Flutter, el paquete **http** hace la petición con `http.get(Uri.parse(…))`.
- **El permiso `INTERNET`** se declara en el manifiesto. Es un permiso normal: se concede al instalar, sin preguntar (apartado 6).
- **Los tres estados:** mientras llega la respuesta, la pantalla dice **cargando**; después, muestra los **datos** o el **error** (código o sin conexión), y la app no se cierra. En Flutter, **`FutureBuilder`** dibuja según el estado del `Future`; en Compose, una **`sealed interface`** con los tres casos y un `when`.
- Las valoraciones de las miniapps están publicadas en un repositorio de GitHub, un archivo por evaluación; GitHub las sirve tal cual (*raw*) en `https://raw.githubusercontent.com/…/valora1.json`. Para publicar un archivo propio, basta con subirlo a un repositorio público y usar su dirección *raw*.

| | http (Flutter) | Retrofit (Android) |
|---|---|---|
| La petición | `http.get(Uri.parse(url))` | `@GET("…") suspend fun …`, en una interfaz |
| La respuesta | `respuesta.statusCode` y `respuesta.body` | El objeto ya convertido; si el código no es 200, `HttpException` |
| Sin conexión | `ClientException` | `IOException` |
| De JSON a objetos | `jsonDecode` | kotlinx.serialization, con el conversor |
| Los tres estados | `FutureBuilder` | `sealed interface` y `when` |

---

## 6. Permisos

**En una frase:** para usar lo delicado del móvil (ubicación, notificaciones, cámara, micrófono…) la app **declara** el permiso en el manifiesto y, además, lo **pide** a la persona justo cuando hace falta.

- Todos los permisos se declaran en **`AndroidManifest.xml`**: `<uses-permission android:name="android.permission.…" />`. En Flutter, el de `android/app/src/main`.
- Los **normales** (como `INTERNET`) se conceden solos al instalar.
- Los **peligrosos** (`ACCESS_FINE_LOCATION`, `POST_NOTIFICATIONS`, `CAMERA`…) se piden mientras se usa la app, con el diálogo del sistema. La persona puede concederlos, concederlos solo esa vez o denegarlos, y la app **tiene que funcionar en los tres casos**: si se deniega, lo dice y sigue.
- **Cómo se piden:**
  - en Compose, con un **lanzador**: `rememberLauncherForActivityResult` se registra al dibujar la pantalla; `launch(…)` muestra el diálogo, y la respuesta llega a su función. Antes se comprueba si ya se tiene con `ContextCompat.checkSelfPermission`;
  - en Flutter, el paquete que usa el permiso trae la función que lo pide y devuelve un `Future` con la respuesta (`Geolocator.requestPermission()`, `requestNotificationsPermission()`).
- Para volver a ver el diálogo después de denegarlo: mantener pulsado el icono de la app → **App info** → **Permissions**, o desinstalar la app. Desde la terminal, `adb shell pm grant <paquete> <permiso>` (adb, *Android Debug Bridge*) lo concede y `adb shell pm revoke` lo quita.

| | Permiso normal | Permiso peligroso |
|---|---|---|
| Ejemplo | `INTERNET` | `ACCESS_FINE_LOCATION`, `POST_NOTIFICATIONS` |
| Se declara en el manifiesto | Sí | Sí |
| Se pide mientras se usa la app | No | Sí |

---

## 7. Sensores

**En una frase:** los sensores miden el mundo físico, y la app recibe sus valores cada vez que cambian mientras los escucha.

- **Tipos:** de **movimiento** (acelerómetro, giroscopio, gravedad), de **posición** (magnetómetro, proximidad) y de **entorno** (luz, presión, temperatura, humedad). No todos los móviles tienen todos: la app comprueba que el sensor existe.
- **El acelerómetro** mide la aceleración, en m/s², en los tres ejes (x, y, z). Quieto, mide solo la gravedad: el **módulo** `√(x² + y² + z²)` vale unos 9,8, es decir, 1 gravedad.
- **Detectar una sacudida:** si el módulo pasa de un **umbral** (2,7 gravedades), es una sacudida. Para no contar varias por una sola, se ignoran las que llegan en menos de un segundo.
- **Escuchar solo mientras hace falta:** se empieza a escuchar al mostrar la pantalla y se deja de escuchar al salir, porque un sensor escuchando gasta batería.
  - En Android: el **`SensorManager`** da el sensor (`getDefaultSensor(Sensor.TYPE_ACCELEROMETER)`); un **`SensorEventListener`** recibe los valores en `onSensorChanged` (`event.values`); se registra con `registerListener` y se quita con `unregisterListener`. En Compose, **`DisposableEffect`** registra al entrar y quita al salir (`onDispose`).
  - En Flutter: **sensors_plus** da los valores como un `Stream` (`accelerometerEventStream()`); `listen` empieza a escuchar y devuelve una suscripción, que se **cancela** en `dispose`.
- **La frecuencia** se elige al empezar: `SENSOR_DELAY_UI` (o `SensorInterval.uiInterval`) basta para la interfaz; más rápida, más batería.
- **En el emulador:** *Extended controls* (los tres puntos de su barra) → **Virtual sensors** mueve el móvil virtual. Desde la terminal, `adb emu sensor set acceleration x:y:z` pone una aceleración.

---

## 8. La ubicación

**En una frase:** el móvil sabe dónde está combinando GPS (*Global Positioning System*), antenas y redes Wi-Fi; la app pide permiso y recibe una latitud y una longitud.

- **De dónde sale:** el **GPS** (*Global Positioning System*), con satélites, es preciso pero no funciona bien dentro de los edificios y gasta más; la **red** (antenas y Wi-Fi cercanas) es menos precisa, funciona dentro y gasta menos. El **proveedor de ubicación combinada** (*Fused Location Provider*, de Google Play Services) elige y mezcla las fuentes: es lo recomendado en Android. En Flutter, **geolocator** lo usa por debajo.
- **Los permisos**, peligrosos:
  - `ACCESS_COARSE_LOCATION`: ubicación **aproximada** (cientos de metros);
  - `ACCESS_FINE_LOCATION`: **precisa** (unos metros). Desde Android 12, la persona puede dar solo la aproximada aunque la app pida las dos, y la app tiene que funcionar igual;
  - `ACCESS_BACKGROUND_LOCATION`: con la app cerrada. Se pide aparte y solo si de verdad hace falta.
- **La distancia** entre dos puntos, en metros: `Location.distanceBetween` en Android y `Geolocator.distanceBetween` en Flutter.
- **Minimización de datos:** la ubicación es un dato personal. Se pide solo cuando hace falta y con la precisión necesaria, se dice para qué se usa, y **no se guarda ni se envía** si no hace falta: para saber a qué distancia está un punto, basta con calcularla y quedarse con el resultado.
- **En el emulador:** *Extended controls* → **Location**: se elige un punto y **Set location**. Desde la terminal, `adb emu geo fix <longitud> <latitud>` (primero la longitud).

| | Aproximada (`COARSE`) | Precisa (`FINE`) |
|---|---|---|
| Precisión | Cientos de metros | Unos metros |
| Para qué basta | El tiempo, la ciudad, la distancia a un centro | Navegación, rutas a pie |

---

## 9. Notificaciones y segundo plano

**En una frase:** una **notificación** avisa a la persona fuera de la app; **WorkManager** se encarga de que un trabajo se haga más tarde, aunque la app se cierre.

- **Una notificación** sale en la barra de arriba del móvil. Va en un **canal** (desde Android 8), que la persona puede silenciar en los ajustes. En Android se construye con **`NotificationCompat.Builder`** (icono, título y texto) y se muestra con `NotificationManagerCompat.notify`. En Flutter, con **flutter_local_notifications** (`show`).
- **Su permiso:** desde Android 13 (API 33), `POST_NOTIFICATIONS` es peligroso: se pide mientras se usa la app.
- **Lo que tiene que hacerse más tarde**, aunque la app se cierre o el móvil se reinicie, se encarga a **WorkManager**: un **`Worker`** con el trabajo (`doWork`) y una petición (`OneTimeWorkRequest`, con `setInitialDelay` para el retraso). Android lo ejecuta cuando toca, en **segundo plano**, sin que la app esté abierta. Se le pueden poner condiciones (solo con Wi-Fi, solo cargando) y lo reintenta si falla.
- En Flutter, el paquete **workmanager** usa el WorkManager de Android: se le da una función de Dart (`executeTask`), marcada con `@pragma('vm:entry-point')` para que exista al despertarla Android con la app cerrada.
- **Un servicio** (`Service`) es un componente sin interfaz para un trabajo largo que la persona ve que sigue, como la música. Desde Android 8, si sigue con la app fuera de la vista tiene que ser **de primer plano**, con una notificación visible.

| | Corrutina o `Future` | Servicio de primer plano | WorkManager |
|---|---|---|---|
| Para qué | Lo que tarda mientras se usa la pantalla | Algo largo que la persona **ve** que sigue | Algo que **tiene que hacerse**, aunque sea más tarde |
| Si se cierra la app | Se cancela | Sigue, con su notificación | Se hace igualmente, cuando toca |
| Ejemplo | Descargar las valoraciones | Reproducir música | El recordatorio para valorar |

---

## 10. Bluetooth

**En una frase:** Bluetooth comunica el móvil con dispositivos cercanos (unos 10 m) por radio, después de **vincularlos** una vez.

- Hay dos tipos: el **clásico**, para mucho tráfico continuo (audio, auriculares), y el de **baja energía** (BLE, *Bluetooth Low Energy*), para pocos datos con poco consumo (pulseras, sensores).
- **El proceso:** el dispositivo se hace **detectable**, el otro lo **busca** y le pide conexión; al aceptarla se **vinculan** (intercambian claves, que se guardan). Después, cada vez, se **conectan** y abren un canal (RFCOMM en el clásico) para enviar y recibir datos. La vinculación sigue hasta que uno la borra.
- **Las clases:** `BluetoothAdapter` (el Bluetooth del móvil: si existe, si está encendido, los vinculados con `getBondedDevices`, buscar con `startDiscovery`), `BluetoothDevice` (un dispositivo encontrado) y `BluetoothSocket` (el canal).
- **Los permisos**, desde Android 12: `BLUETOOTH_SCAN` (buscar), `BLUETOOTH_CONNECT` (conectar con los vinculados) y `BLUETOOTH_ADVERTISE` (hacerse visible), que se piden mientras se usa la app.
- El emulador no tiene Bluetooth: para probarlo hacen falta dos dispositivos reales. En Flutter se usan paquetes como `flutter_blue_plus` (BLE).

---

## 11. Mapas

**En una frase:** un mapa muestra posiciones sobre la cartografía, con **marcadores**; el de Google necesita una **clave de API**.

- **Maps SDK for Android** (SDK, *Software Development Kit*; y su biblioteca para Compose) muestra un mapa de Google con marcadores, rutas y la posición de la persona. En Flutter, `google_maps_flutter`.
- **La clave de API:** se crea un proyecto en la consola de Google Cloud, se activa Maps SDK y se obtiene una clave, que se **restringe** al paquete de la app y a la huella SHA-1 de su certificado para que nadie más la use. La clave va en el manifiesto (`com.google.android.geo.API_KEY`) y **no se sube** a un repositorio público. Google cobra a partir de cierto número de usos al mes.
- **Alternativas libres:** OpenStreetMap, con bibliotecas como `osmdroid` (Android) o `flutter_map` (Flutter), sin clave de Google.
- Un mapa necesita las mismas piezas que la miniapp `ubicacion`: el permiso, la posición y unas coordenadas fijas (el marcador del centro).

---

## 12. Instalar la app en un móvil real

**En una frase:** la app se **empaqueta** en un archivo instalable, el **APK** (*Android Package*), y se instala en el móvil por USB (*Universal Serial Bus*) o copiándolo.

- **APK** (*Android Package*): el archivo que se instala. `flutter build apk` lo deja en `build\app\outputs\flutter-apk\`; en Android Studio, *Build > Build App Bundle(s) / APK(s) > Build APK(s)*, en `app\build\outputs\apk\debug\`.
- **AAB** (*Android App Bundle*): el formato para publicar en Google Play, que genera un APK a medida de cada móvil.
- La versión de **depuración** (*debug*) se firma con una clave de prueba; la de **publicación** (*release*) se firma con una clave propia, que hay que guardar: sin ella no se puede actualizar la app.
- **En un móvil real:** se activan las **opciones de desarrollador** (tocando siete veces el número de compilación, en los ajustes) y la **depuración USB**; al conectarlo, aparece en la lista de dispositivos de VS Code y de Android Studio, y ▶ instala la app. También se puede copiar el APK al móvil y abrirlo, permitiendo instalar apps de esa fuente.
- En un móvil real se prueba lo que el emulador solo simula: agitarlo, moverse con el GPS, Bluetooth.

---

## Dónde consultar

- **Síntesis**, *Programación multimedia y dispositivos móviles*: cap. 9, apartados 9.3 «Timer, hilos y procesos» (pág. 184), 9.4 «Los servicios» (pág. 193) y 9.6.3 «Comunicación Bluetooth» (pág. 208); cap. 10, apartado 10.7 «Almacenamiento en la Red» (pág. 243); cap. 11, apartados 11.8 «Los sensores» (pág. 285) y 11.9 «La geolocalización» (pág. 290), con 11.9.2 «Google Maps» (pág. 293). El libro usa Java y vistas XML (*Extensible Markup Language*): sirve para los conceptos; el código actual, en la documentación oficial.
- **McGraw-Hill**, *Programación multimedia y dispositivos móviles*: unidad 3, apartado «El componente Room».
