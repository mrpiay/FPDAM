# PMDM · UD3 · Persistencia, conectividad y servicios del dispositivo móvil

Lo mínimo que hace falta para las actividades de la unidad, todas en Kotlin y Compose: qué se guarda en el móvil y dónde ([`almacen`](actividades/A31-almacen.md) y [`ajustes`](actividades/A32-ajustes.md), apartados 1 a 3); por qué lo que tarda no se hace en el hilo principal (4); cómo se descargan datos de Internet ([`descarga`](actividades/A33-descarga.md), 5); qué es un permiso y cómo se pide (6); cómo se leen los sensores ([`sensores`](actividades/A34-sensores.md), 7) y la ubicación, con un mapa de OpenStreetMap ([`ubicacion`](actividades/A35-ubicacion.md), 8 y 10); cómo llega una notificación aunque la app esté cerrada ([`aviso`](actividades/A36-aviso.md), 9), y cómo se consulta el estado de la red y del Bluetooth ([`conectividad`](actividades/A37-conectividad.md), 11). Todo se prueba en el emulador.

---

## 1. Lo que se guarda en el móvil

*Para la actividad: [A31 · `almacen`](actividades/A31-almacen.md) y [A32 · `ajustes`](actividades/A32-ajustes.md).*

**En una frase:** lo que tiene que seguir ahí al cerrar la app se guarda en el almacenamiento del móvil; lo que está solo en memoria se pierde.

- El estado de la UD2 (`remember`, `rememberSaveable`, el ViewModel) vive en la **memoria** de la app: al cerrarla, desaparece.
- Lo que se guarda en el **almacenamiento** del móvil sigue ahí al volver a abrirla. Cada app tiene su propia carpeta privada: las demás no la ven, y se borra al desinstalarla.
- Hay tres formas, según lo que se guarda:

| | Preferencias | Base de datos | Archivos |
|---|---|---|---|
| Qué guarda | Unos pocos valores sueltos, cada uno con su **clave** | Muchos **registros** con la misma forma, en tablas | Fotos, documentos, datos sin estructura |
| Ejemplo | El peso de una nota | Las notas, las valoraciones | Una foto |
| Consultas | No: se lee el valor de una clave | Sí, con SQL (*Structured Query Language*) | No |
| En Android | DataStore | Room | `File` |

---

## 2. Una base de datos en el móvil: Room

*Para la actividad: [A31 · `almacen`](actividades/A31-almacen.md).*

**En una frase:** Room guarda los registros en **SQLite**, una base de datos que es un solo archivo dentro de la carpeta de la app, y escribe por ti el código repetitivo para usarla.

- **SQLite** es una base de datos relacional que no necesita servidor: la app abre el archivo (`notas.db`) y le habla en SQL. Android la trae de serie.
- **Una tabla, una fila por registro:** la tabla `notas` tiene dos columnas, `id` y `texto`. El `id` lo pone la base de datos (`@PrimaryKey(autoGenerate = true)`): cada nota nueva tiene el siguiente.
- **Room** escribe el SQL repetitivo por ti a partir de tres piezas:
  - la **entidad** (`@Entity`): la tabla. Cada objeto de la clase es una fila;
  - el **DAO** (`@Dao`, *Data Access Object*): las operaciones, con anotaciones (`@Insert`, `@Query("SELECT …")`);
  - la **base de datos** (`@Database`): une las entidades y los DAO. Hay **una sola** instancia para toda la app: se crea la primera vez y después se devuelve la misma.
- **Las bibliotecas:** `room-runtime` y `room-ktx` van dentro de la app; `room-compiler` solo se usa al compilar, y escribe el código del DAO y de la base de datos. Se añaden con el asistente *File > Project Structure > Dependencies*, que las escribe en `gradle/libs.versions.toml` (el catálogo de versiones) y en `app/build.gradle.kts`; `room-compiler`, con la configuración **ksp**.
- `room-compiler` lo ejecuta **KSP** (*Kotlin Symbol Processing*), un **plugin** de Gradle. El asistente no añade plugins: KSP se escribe a mano, en tres líneas. Se apunta en `libs.versions.toml` (su versión y su `id`), se **declara** en el `build.gradle.kts` de la raíz (`alias(libs.plugins.ksp) apply false`) y se **aplica** en el de `app` (`alias(libs.plugins.ksp)`).
- Una consulta de Room que devuelve un **`Flow`** avisa con la lista nueva cada vez que cambia la tabla. En el ViewModel, **`stateIn`** lo convierte en un `StateFlow` que la pantalla lee con `collectAsState()`, como en `giro`. `SharingStarted.WhileSubscribed(5_000)` mantiene la escucha mientras alguna pantalla lo lee, y 5 segundos más, para no cortarla al girar.
- Abrir la base de datos necesita la aplicación (el **contexto**): por eso el ViewModel de `almacen` es un **`AndroidViewModel`**, que la recibe.

| | Room |
|---|---|
| La tabla | `@Entity(tableName = "notas") data class Nota(…)` |
| Guardar | `@Insert suspend fun insertar(nota: Nota)` |
| Leer | `@Query("SELECT …") fun todas(): Flow<List<Nota>>`, que avisa sola |
| La base de datos | `@Database`, una sola instancia para toda la app |
| Cuándo se vuelve a dibujar | Al cambiar la tabla: el `Flow` emite y Compose recompone |

**Flujo habitual:** escribir en la base de datos → volver a leer → dibujar con lo leído. Lo que se ve en la pantalla es siempre lo que hay guardado.

---

## 3. Preferencias: DataStore

*Para la actividad: [A32 · `ajustes`](actividades/A32-ajustes.md).*

**En una frase:** las preferencias guardan valores sueltos con un nombre (la **clave**), como un diccionario que no se borra al cerrar la app.

- Cada valor se guarda y se lee con su clave: `peso` → `3`. Si la clave todavía no existe, la lectura da `null`, y la app usa un valor por defecto (`?: 1`).
- **DataStore** (*Preferences DataStore*) es la biblioteca *datastore-preferences*, de Jetpack. Se añade con el asistente *Project Structure*, como Room, y no necesita ningún plugin.
- El archivo se declara **una vez**, fuera de cualquier función, con `preferencesDataStore(name = "ajustes")`. Cada clave tiene tipo (`intPreferencesKey("peso")`). Se lee con **`data`**, un `Flow` que avisa cada vez que cambia algo, y se guarda con **`edit { }`**, que es `suspend`.
- En la pantalla, `collectAsState(initial = 1)` convierte el `Flow` en estado: cada vez que DataStore avisa, Compose vuelve a dibujar.
- No sirven para muchos registros ni para buscar entre ellos: para eso, la base de datos del apartado 2.

| | DataStore |
|---|---|
| El almacén | `Context.ajustes`, con `preferencesDataStore(name = "ajustes")` |
| La clave | `intPreferencesKey("peso")` |
| Leer | `data.map { it[clave] ?: 1 }`, un `Flow` que avisa solo |
| Guardar | `edit { it[clave] = 3 }`, desde una corrutina |

---

## 4. Lo que tarda: asincronía

*Para la actividad: [A31 · `almacen`](actividades/A31-almacen.md), [A32 · `ajustes`](actividades/A32-ajustes.md) y [A33 · `descarga`](actividades/A33-descarga.md).*

**En una frase:** guardar, leer o descargar puede tardar, y mientras tanto la pantalla tiene que seguir respondiendo; por eso esas operaciones son **asíncronas**.

- El **hilo principal** dibuja la pantalla y atiende los toques. Si se queda esperando a la base de datos o a la red, la app se congela; si son unos segundos, Android muestra el aviso «La aplicación no responde» (ANR, *Application Not Responding*).
- En Kotlin, una función **`suspend`** puede pausarse mientras espera sin bloquear el hilo. Se llama desde una **corrutina**: `viewModelScope.launch { … }` en un ViewModel, `rememberCoroutineScope().launch { … }` o `LaunchedEffect` en un composable. La corrutina se cancela sola si el ViewModel o la pantalla desaparecen.
- Room no deja usar la base de datos desde el hilo principal (*Cannot access database on the main thread*), y Android no deja usar la red desde él (`NetworkOnMainThreadException`).

| | Kotlin |
|---|---|
| Algo que tarda | Una función `suspend` |
| Esperarlo | Llamarla dentro de una corrutina |
| Empezar, en un ViewModel | `viewModelScope.launch { … }` |
| Empezar, en una pantalla, al pulsar algo | `rememberCoroutineScope().launch { … }` |
| Empezar, al mostrarse la pantalla | `LaunchedEffect(clave) { … }`: otra vez si cambia la clave |

---

## 5. Datos de Internet: HTTP y JSON

*Para la actividad: [A33 · `descarga`](actividades/A33-descarga.md).*

**En una frase:** la app pide un archivo a un servidor con **HTTP** (*HyperText Transfer Protocol*) y el servidor responde con un **código** y un contenido, normalmente en **JSON** (*JavaScript Object Notation*).

- **La petición:** una dirección (URL, *Uniform Resource Locator*) y un método. **GET** recupera datos y **POST** los envía. Para leer un archivo publicado basta con un GET.
- **La respuesta** lleva un **código** de tres cifras: **200**, correcto; **404**, no existe; **500**, error del servidor. Si no hay conexión, no llega ninguna respuesta.
- **HTTPS** (*HTTP Secure*) es HTTP **cifrado**: nadie puede leer ni cambiar los datos por el camino. Android no deja usar HTTP sin cifrar salvo que se configure: siempre `https://`.
- **JSON** (*JavaScript Object Notation*) es texto con objetos entre `{ }` y listas entre `[ ]`: `[{"id": 1, "nota": 4}, {"id": 2, "nota": 5}]`. La app lo convierte en objetos: en Kotlin, con un **conversor** como **Gson**, que empareja cada campo del JSON con la propiedad del mismo nombre de una `data class`; por eso los nombres tienen que coincidir.
- **Retrofit** convierte el servicio web en una **interfaz** de Kotlin: se declara la función con `@GET("users/{usuario}/todos")`, `@Path` pone el valor del parámetro en `{usuario}`, y Retrofit escribe el código que hace la petición. Se crea **un solo** objeto `Retrofit` con la **URL base** (la parte común de todas las direcciones, terminada en `/`) y un **conversor** de JSON (`GsonConverterFactory`, de la biblioteca *converter-gson*). Las dos bibliotecas, *retrofit* y *converter-gson*, se añaden con el asistente *Project Structure*, sin plugin.
- **El permiso `INTERNET`** se declara en el manifiesto. Es un permiso normal: se concede al instalar, sin preguntar (apartado 6).
- **Los tres estados:** mientras llega la respuesta, la pantalla dice **cargando**; después, muestra los **datos** o el **error** (código o sin conexión), y la app no se cierra. En Compose, una **`sealed interface`** con los tres casos y un `when` que dibuja cada uno.
- Para practicar sin un servidor propio, **JSONPlaceholder** (`https://jsonplaceholder.typicode.com/`) responde con datos inventados (usuarios, tareas, publicaciones), sin registro ni clave. Para publicar un archivo JSON propio, basta con subirlo a un repositorio público de GitHub y usar su dirección *raw* (`https://raw.githubusercontent.com/…`).

| | Retrofit |
|---|---|
| La petición | `@GET("…") suspend fun …`, en una interfaz |
| La respuesta | El objeto ya convertido; si el código no es 200, `HttpException` |
| Sin conexión | `IOException` |
| De JSON a objetos | El conversor, Gson (`GsonConverterFactory`) |
| Los tres estados | `sealed interface` y `when` |

---

## 6. Permisos

*Para la actividad: [A33 · `descarga`](actividades/A33-descarga.md) (un permiso normal), y [A35 · `ubicacion`](actividades/A35-ubicacion.md), [A36 · `aviso`](actividades/A36-aviso.md) y [A37 · `conectividad`](actividades/A37-conectividad.md) (permisos peligrosos); en la UD4, la cámara y el micrófono.*

**En una frase:** para usar lo delicado del móvil (ubicación, notificaciones, cámara, micrófono…) la app **declara** el permiso en el manifiesto y, además, lo **pide** a la persona justo cuando hace falta.

- Todos los permisos se declaran en **`AndroidManifest.xml`**: `<uses-permission android:name="android.permission.…" />`.
- Los **normales** (como `INTERNET`) se conceden solos al instalar.
- Los **peligrosos** (`ACCESS_FINE_LOCATION`, `POST_NOTIFICATIONS`, `CAMERA`…) se piden mientras se usa la app, con el diálogo del sistema. La persona puede concederlos, concederlos solo esa vez o denegarlos, y la app **tiene que funcionar en los tres casos**: si se deniega, lo dice y sigue.
- **Cómo se piden**, con un **lanzador**: `rememberLauncherForActivityResult` se registra al dibujar la pantalla; `launch(…)` muestra el diálogo, y la respuesta llega a su función. Antes se comprueba si ya se tiene con `ContextCompat.checkSelfPermission`.
  - Un permiso: `ActivityResultContracts.RequestPermission()`, y la respuesta es un `Boolean`.
  - Varios a la vez (los dos de ubicación): `ActivityResultContracts.RequestMultiplePermissions()`, y la respuesta es un mapa con cada permiso y si se concedió.
- Para volver a ver el diálogo después de denegarlo: mantener pulsado el icono de la app → **App info** → **Permissions**, o desinstalar la app. Desde la terminal, `adb shell pm grant <paquete> <permiso>` (adb, *Android Debug Bridge*) lo concede y `adb shell pm revoke` lo quita.

| | Permiso normal | Permiso peligroso |
|---|---|---|
| Ejemplo | `INTERNET` | `ACCESS_FINE_LOCATION`, `POST_NOTIFICATIONS` |
| Se declara en el manifiesto | Sí | Sí |
| Se pide mientras se usa la app | No | Sí |

---

## 7. Sensores

*Para la actividad: [A34 · `sensores`](actividades/A34-sensores.md).*

**En una frase:** los sensores miden el mundo físico, y la app recibe sus valores cada vez que cambian mientras los escucha.

- **Tipos:** de **movimiento** (acelerómetro, giroscopio, gravedad), de **posición** (magnetómetro, proximidad) y de **entorno** (luz, presión, temperatura, humedad). No todos los móviles tienen todos: la app comprueba que el sensor existe.
- **El acelerómetro** mide la aceleración, en m/s², en los tres ejes (x, y, z). Quieto, mide solo la gravedad: el **módulo** `√(x² + y² + z²)` vale unos 9,8, es decir, 1 gravedad.
- **Detectar una sacudida:** si el módulo pasa de un **umbral** (2,7 gravedades), es una sacudida. Para no contar varias por una sola, se ignoran las que llegan en menos de un segundo.
- **Escuchar solo mientras hace falta:** se empieza a escuchar al mostrar la pantalla y se deja de escuchar al salir, porque un sensor escuchando gasta batería.
  - El **`SensorManager`** da el sensor (`getDefaultSensor(Sensor.TYPE_ACCELEROMETER)`); un **`SensorEventListener`** recibe los valores en `onSensorChanged` (`event.values`); se registra con `registerListener` y se quita con `unregisterListener`.
  - En Compose, **`DisposableEffect`** registra al entrar en la pantalla y quita al salir (`onDispose`).
- **La frecuencia** se elige al registrar: `SENSOR_DELAY_UI` basta para la interfaz; más rápida, más batería.
- El acelerómetro no necesita permiso ni biblioteca.
- **En el emulador:** *Extended controls* (los tres puntos de su barra) → **Virtual sensors** mueve el móvil virtual. Desde la terminal, `adb emu sensor set acceleration x:y:z` pone una aceleración.

---

## 8. La ubicación

*Para la actividad: [A35 · `ubicacion`](actividades/A35-ubicacion.md).*

**En una frase:** el móvil sabe dónde está combinando GPS (*Global Positioning System*), antenas y redes Wi-Fi; la app pide permiso y recibe una latitud y una longitud.

- **De dónde sale:** el **GPS** (*Global Positioning System*), con satélites, es preciso pero no funciona bien dentro de los edificios y gasta más; la **red** (antenas y Wi-Fi cercanas) es menos precisa, funciona dentro y gasta menos. El **proveedor de ubicación combinada** (*Fused Location Provider*, de Google Play Services) elige y mezcla las fuentes: es lo recomendado en Android. Está en la biblioteca *play-services-location*, que se añade con el asistente *Project Structure*. La posición llega **más tarde**, a `addOnSuccessListener`.
- **Los permisos**, peligrosos:
  - `ACCESS_COARSE_LOCATION`: ubicación **aproximada** (cientos de metros);
  - `ACCESS_FINE_LOCATION`: **precisa** (unos metros). Desde Android 12, la persona puede dar solo la aproximada aunque la app pida las dos, y la app tiene que funcionar igual;
  - `ACCESS_BACKGROUND_LOCATION`: con la app cerrada. Se pide aparte y solo si de verdad hace falta.
- **La distancia** entre dos puntos, en metros: `Location.distanceBetween`.
- **Minimización de datos:** la ubicación es un dato personal. Se pide solo cuando hace falta y con la precisión necesaria, se dice para qué se usa, y **no se guarda ni se envía** si no hace falta: para saber a qué distancia está un punto, basta con calcularla y quedarse con el resultado.
- **En el emulador:** *Extended controls* → **Location**: se elige un punto y **Set location**. Desde la terminal, `adb emu geo fix <longitud> <latitud>` (primero la longitud).

| | Aproximada (`COARSE`) | Precisa (`FINE`) |
|---|---|---|
| Precisión | Cientos de metros | Unos metros |
| Para qué basta | El tiempo, la ciudad, la distancia a un centro | Navegación, rutas a pie |

---

## 9. Notificaciones y segundo plano

*Para la actividad: [A36 · `aviso`](actividades/A36-aviso.md).*

**En una frase:** una **notificación** avisa a la persona fuera de la app; **WorkManager** se encarga de que un trabajo se haga más tarde, aunque la app se cierre.

- **Una notificación** sale en la barra de arriba del móvil. Va en un **canal** (desde Android 8), que la persona puede silenciar en los ajustes. En Android se construye con **`NotificationCompat.Builder`** (icono, título y texto) y se muestra con `NotificationManagerCompat.notify`. El canal se crea con `createNotificationChannel`; si ya existe, no hace nada.
- **Su permiso:** desde Android 13 (API 33), `POST_NOTIFICATIONS` es peligroso: se pide mientras se usa la app.
- **Lo que tiene que hacerse más tarde**, aunque la app se cierre o el móvil se reinicie, se encarga a **WorkManager**: un **`Worker`** con el trabajo (`doWork`, que devuelve `Result.success()` si ha ido bien) y una petición (`OneTimeWorkRequestBuilder`, con `setInitialDelay` para el retraso). WorkManager es la biblioteca *work-runtime*, de Jetpack, que se añade con el asistente *Project Structure*. Android lo ejecuta cuando toca, en **segundo plano**, sin que la app esté abierta. Se le pueden poner condiciones (solo con Wi-Fi, solo cargando) y lo reintenta si falla.
- **Un servicio** (`Service`) es un componente sin interfaz para un trabajo largo que la persona ve que sigue, como la música. Desde Android 8, si sigue con la app fuera de la vista tiene que ser **de primer plano**, con una notificación visible.

| | Corrutina | Servicio de primer plano | WorkManager |
|---|---|---|---|
| Para qué | Lo que tarda mientras se usa la pantalla | Algo largo que la persona **ve** que sigue | Algo que **tiene que hacerse**, aunque sea más tarde |
| Si se cierra la app | Se cancela | Sigue, con su notificación | Se hace igualmente, cuando toca |
| Ejemplo | Descargar las valoraciones | Reproducir música | El recordatorio para valorar |

---

## 10. Mapas de OpenStreetMap con osmdroid

*Para la actividad: [A35 · `ubicacion`](actividades/A35-ubicacion.md), paso 5.*

**En una frase:** **osmdroid** dibuja en la app los mapas de **OpenStreetMap**, un mapa libre hecho entre muchas personas, sin clave ni cuenta; es una vista de Android que entra en Compose con `AndroidView`.

- **Los dibujos del mapa** (las **teselas**, cuadros de 256 × 256 píxeles) se descargan de los servidores de OpenStreetMap según la zona y el **zoom**: hace falta el permiso `INTERNET`. osmdroid guarda las que descarga en la carpeta de la app, para no pedirlas otra vez.
- **El *user agent*:** OpenStreetMap pide que cada app se identifique al descargar las teselas, y bloquea las que no lo hacen. En osmdroid, `Configuration.getInstance().userAgentValue = context.packageName`, antes de crear el mapa.
- **`MapView`** es el mapa: `controller.setZoom(15.0)` elige el zoom (de 0, el mundo entero, a unos 20, una calle), `controller.setCenter(GeoPoint(latitud, longitud))` lo centra, y `setMultiTouchControls(true)` deja acercar y alejar con dos dedos.
- **Las capas** (`overlays`) se dibujan encima del mapa. Un **`Marker`** es una capa con un icono en una posición (`position`) y un título (`title`), que sale al tocarlo.
- **`AndroidView`** mete una vista de Android en Compose: `factory` la crea una vez; `update` se ejecuta al crearla y cada vez que cambian los datos que lee; `onRelease`, al quitarla, para liberar sus recursos (`onDetach` en el mapa).
- **`Modifier.clipToBounds()`** recorta el mapa a su sitio: la vista de osmdroid dibuja las teselas también fuera de sus bordes y, sin el recorte, tapa lo que tiene encima.
- **La biblioteca** es *osmdroid-android*, que se añade con el asistente *Project Structure* como cualquier otra.
- **Otra opción: los mapas de Google.** *Maps SDK for Android*, con su biblioteca para Compose, muestra los mapas de Google. Necesita una **clave de API**, creada en una cuenta de Google Cloud y restringida al paquete de la app, que va en el manifiesto y no se sube a un repositorio público; Google cobra a partir de cierto número de usos al mes. osmdroid no necesita nada de eso.

| | Google Maps | osmdroid |
|---|---|---|
| Los mapas | De Google | De OpenStreetMap, libres |
| Clave o cuenta | Clave de API, en una cuenta de Google Cloud | Ninguna: basta con el *user agent* |
| En Compose | Su biblioteca para Compose | Una vista, con `AndroidView` |
| El marcador | `Marker`, de Maps Compose | `Marker`, en `overlays` |

---

## 11. El estado de la red y del Bluetooth

*Para la actividad: [A37 · `conectividad`](actividades/A37-conectividad.md).*

**En una frase:** antes de usar la red o el Bluetooth, la app puede preguntar cómo están: si hay conexión y de qué tipo, y si el Bluetooth está activado. La red y el Bluetooth son parte de Android: no hace falta ninguna biblioteca.

**La red.**

- **`ConnectivityManager`** es el servicio de Android que sabe de las redes; se pide con `getSystemService(ConnectivityManager::class.java)` y necesita el permiso normal **`ACCESS_NETWORK_STATE`**.
- **La red activa** es `activeNetwork` (o `null`, sin conexión). **`NetworkCapabilities`** (`getNetworkCapabilities`) dice cómo es: `hasTransport(TRANSPORT_WIFI)` o `hasTransport(TRANSPORT_CELLULAR)`, el tipo; `hasCapability(NET_CAPABILITY_VALIDATED)`, si Android ha comprobado que llega a Internet.
- **Los cambios:** un **`NetworkCallback`** registrado con `registerDefaultNetworkCallback` recibe `onAvailable`, `onLost` y `onCapabilitiesChanged` cada vez que cambia la red por defecto. Se registra al mostrar la pantalla y se quita al salir (`unregisterNetworkCallback`), como el oyente de un sensor (apartado 7), con `DisposableEffect`.

**El Bluetooth.** Comunica el móvil con dispositivos cercanos (unos 10 m) por radio, después de **vincularlos** una vez.

- Hay dos tipos: el **clásico**, para mucho tráfico continuo (audio, auriculares), y el de **baja energía** (BLE, *Bluetooth Low Energy*), para pocos datos con poco consumo (pulseras, sensores).
- **El proceso:** el dispositivo se hace **detectable**, el otro lo **busca** y le pide conexión; al aceptarla se **vinculan** (intercambian claves, que se guardan). Después, cada vez, se **conectan** y abren un canal para enviar y recibir datos. La vinculación sigue hasta que uno la borra.
- **Las clases:** `BluetoothAdapter` (el Bluetooth del móvil: si está encendido, los vinculados, buscar), `BluetoothDevice` (un dispositivo encontrado) y `BluetoothSocket` (el canal).
- **`BluetoothManager`** da el **adaptador** (`adapter`), el Bluetooth del móvil, o `null` si no tiene. `isEnabled` dice si está activado.
- **Los permisos del Bluetooth:** hasta Android 11, el permiso normal `BLUETOOTH` (en el manifiesto, con `android:maxSdkVersion="30"`); desde Android 12, `isEnabled` no necesita ninguno, y lo demás (el nombre, los vinculados, conectar) necesita `BLUETOOTH_CONNECT`, peligroso, que se pide mientras se usa la app (apartado 6). Buscar dispositivos necesita además `BLUETOOTH_SCAN`, y hacerse visible, `BLUETOOTH_ADVERTISE`. En el diálogo, los tres salen juntos como *dispositivos cercanos*: con ellos una app podría saber qué hay alrededor y, con eso, dónde está la persona.

**En el emulador.** El Wi-Fi, los datos móviles y el modo avión se cambian en los ajustes rápidos, y *Extended controls* → **Cellular** cambia el estado de la red móvil. Las imágenes recientes traen un Bluetooth simulado, que se activa y se desactiva en los ajustes rápidos; si la imagen no lo tiene, el adaptador es `null`. El emulador no tiene dispositivos Bluetooth alrededor: buscar y vincular se estudia aquí, sin practicarlo.

| | Permiso | ¿Se pide mientras se usa la app? |
|---|---|---|
| Estado de la red | `ACCESS_NETWORK_STATE` | No: es normal |
| Bluetooth activado, hasta Android 11 | `BLUETOOTH` | No: es normal |
| Bluetooth: nombre, vinculados, conectar, desde Android 12 | `BLUETOOTH_CONNECT` | Sí: es peligroso |
| Bluetooth: buscar dispositivos, desde Android 12 | `BLUETOOTH_SCAN` | Sí: es peligroso |

---

## Dónde consultar

- **Síntesis**, *Programación multimedia y dispositivos móviles*: cap. 9, apartados 9.3 «Timer, hilos y procesos» (pág. 184), 9.4 «Los servicios» (pág. 193), 9.6.1 «Gestión de las comunicaciones» (pág. 202), con `ConnectivityManager` y el tipo de conexión, y 9.6.3 «Comunicación Bluetooth» (pág. 208), con «Conocer el estado del Bluetooth» (pág. 209); cap. 10, apartado 10.7 «Almacenamiento en la Red» (pág. 243); cap. 11, apartados 11.8 «Los sensores» (pág. 285) y 11.9 «La geolocalización» (pág. 290), con 11.9.2 «Google Maps» (pág. 293), para los mapas de Google del apartado 10. El libro usa Java y vistas XML (*Extensible Markup Language*): sirve para los conceptos; el código actual, en la documentación oficial.
- **McGraw-Hill**, *Programación multimedia y dispositivos móviles*: unidad 3, apartado «El componente Room».
