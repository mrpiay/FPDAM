# PMDM · Repaso · simulacro del P2

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares ni del resto del examen. Conviene contestar aunque haya dudas: compensa en cuanto se acierta más de una de cada tres veces.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.
- Para practicar más, el [banco de preguntas](banco-preguntas.md), con sus [soluciones](banco-preguntas-solucion.md).

---

## UD3 · Persistencia, conectividad y servicios del dispositivo móvil

**1.** Une cada cosa con dónde se guarda.

| | Qué se guarda | | Dónde |
|---|---|---|---|
| 1 | El peso de una nota, que tiene que seguir al cerrar la app | a | En un servidor, con un POST |
| 2 | Las valoraciones de todos los módulos | b | En un archivo |
| 3 | Una foto | c | En las preferencias (shared_preferences o DataStore) |
| 4 | La nota que se está eligiendo, mientras se usa la pantalla | d | En el estado de la pantalla, en memoria |
| | | e | En una base de datos (sqflite o Room) |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* Las preferencias, para unos pocos valores sueltos con su clave; la base de datos, para muchos registros con la misma forma; los archivos, para fotos y documentos. Lo que no tiene que seguir al cerrar la app basta con tenerlo en memoria. *([UD3, apartado 1](../UD3-persistencia-y-servicios/apuntes.md#1-lo-que-se-guarda-en-el-móvil).)*

**2.** Una app de Flutter guarda notas en SQLite con `sqflite` y dibuja la lista con lo que lee de la base de datos. Si después de `insertar` no se vuelven a leer las notas, la nota no se guarda en la base de datos.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Se guarda, pero **no se ve** hasta que se vuelve a leer (al abrir otra vez la app sale `leer: [Comprar pan]`). El flujo es escribir, volver a leer y dibujar con lo leído. *([UD3, apartado 2](../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room).)*

**3.** En Room, la entidad (`@Entity`) es la tabla, el DAO (`@Dao`) tiene las operaciones y la base de datos (`@Database`) los une, con una sola instancia para toda la app.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Room escribe el SQL (*Structured Query Language*) repetitivo a partir de esas tres piezas, y genera su código al compilar con KSP (*Kotlin Symbol Processing*). *([UD3, apartado 2](../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room).)*

**4.** Una consulta de Room que devuelve un `Flow` avisa con la lista nueva cada vez que cambia la tabla, sin que haya que volver a llamarla.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En el ViewModel, `stateIn` lo convierte en un `StateFlow` que la pantalla lee con `collectAsState()`. En sqflite, en cambio, se vuelve a leer a mano. *([UD3, apartado 2](../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-sqflite-y-room).)*

**5.** Una app lee la clave `peso` de `shared_preferences` y, si no está, usa `?? 1`. La primera vez que se abre la app la clave `peso` todavía no existe, y la lectura da el valor por defecto: 1.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La lectura da `null` y la app usa `?? 1`. Al cerrar y volver a abrir, la clave ya existe y se lee lo guardado. *([UD3, apartado 3](../UD3-persistencia-y-servicios/apuntes.md#3-preferencias-shared_preferences-y-datastore).)*

**6.** Llamar a una función `suspend` de Room desde una función normal del ViewModel compila, pero congela la pantalla mientras espera.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* **No compila**: una función `suspend` solo se puede llamar desde una corrutina u otra función `suspend` (`can only be called from a coroutine or another suspend function`). Se llama dentro de `viewModelScope.launch { … }`. *([UD3, apartado 4](../UD3-persistencia-y-servicios/apuntes.md#4-lo-que-tarda-asincronía).)*

**7.** Una app descarga de un servidor el JSON de una evaluación. Mientras espera muestra `Cargando…`; con los datos, cuántas valoraciones hay y su media; y si algo falla, `Error:` y el motivo. Une cada situación con lo que muestra la pantalla.

| | Situación | | Lo que muestra |
|---|---|---|---|
| 1 | El servidor responde 200 con el JSON (*JavaScript Object Notation*) de la 1ª evaluación | a | `Error: sin conexión` |
| 2 | Se pide el JSON de la 3ª evaluación, que no existe | b | La app se cierra |
| 3 | El emulador está en modo avión | c | `Cargando…` |
| 4 | La respuesta todavía no ha llegado | d | `13 valoraciones, media 3.8` |
| | | e | `Error: código 404` |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* Son los tres estados de una descarga: cargando, datos y error. La app no se cierra en ninguno. *([UD3, apartado 5](../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json).)*

**8.** Una app de Flutter descarga con `http` el JSON de cada evaluación. Si la respuesta no es 200, `descargarNotas` lanza el motivo, y un `FutureBuilder` dibuja los datos o el error. Al pedir la 3ª evaluación, que no existe, la app se cierra con una excepción.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El servidor responde con el código 404, `descargarNotas` lanza el motivo y `FutureBuilder` dibuja el error: `Error: código 404`. *([UD3, apartado 5](../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json).)*

**9.** Retrofit necesita que la URL (*Uniform Resource Locator*) base termine en `/`; si no, lanza una excepción al crear el servicio, antes de hacer ninguna petición.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* `IllegalArgumentException: baseUrl must end in /`. La URL base es la parte común de todas las direcciones, a la que se añade el archivo. *([UD3, apartado 5](../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json).)*

**10.** El permiso `INTERNET` es peligroso: la app lo pide con un diálogo la primera vez que descarga.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Es un permiso **normal**: se declara en el manifiesto y se concede al instalar, sin preguntar. *([UD3, apartado 6](../UD3-persistencia-y-servicios/apuntes.md#6-permisos).)*

**11.** Con el móvil quieto encima de la mesa, el módulo de la aceleración vale 0, porque no se mueve.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Quieto, el acelerómetro mide la **gravedad**: el módulo vale unos 9,8 m/s², 1 gravedad. *([UD3, apartado 7](../UD3-persistencia-y-servicios/apuntes.md#7-sensores).)*

**12.** Con esta función, `esSacudida(20, 10, 10)` es verdadero: el módulo pasa de 2,7 gravedades.

```dart
const umbral = 2.7;

bool esSacudida(double x, double y, double z) =>
    sqrt(x * x + y * y + z * z) / 9.80665 > umbral;
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* `√(400 + 100 + 100) = √600 ≈ 24,5`, que entre 9,8 son unas 2,5 gravedades: no llega a 2,7. `esSacudida(20, 15, 10)` sí lo pasa (unas 2,74). *([UD3, apartado 7](../UD3-persistencia-y-servicios/apuntes.md#7-sensores).)*

**13.** En una pantalla de Flutter que muestra los valores del acelerómetro, la suscripción al acelerómetro se cancela en `dispose`, para dejar de escuchar al salir de la pantalla y no gastar batería.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Se empieza a escuchar en `initState` y se cancela en `dispose`; en Compose, `DisposableEffect` registra al entrar y quita en `onDispose`. *([UD3, apartado 7](../UD3-persistencia-y-servicios/apuntes.md#7-sensores).)*

**14.** Une cada permiso con lo que es.

| | Permiso | | Qué es |
|---|---|---|---|
| 1 | `INTERNET` | a | La ubicación con la app cerrada |
| 2 | `ACCESS_COARSE_LOCATION` | b | Peligroso desde Android 13: avisar a la persona fuera de la app |
| 3 | `POST_NOTIFICATIONS` | c | Normal: se concede solo al instalar |
| 4 | `BLUETOOTH_SCAN` | d | Buscar dispositivos Bluetooth cercanos |
| | | e | Peligroso: la ubicación con una precisión de cientos de metros |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **d**

*Por qué:* La ubicación con la app cerrada es `ACCESS_BACKGROUND_LOCATION`, que se pide aparte y solo si hace falta. *([UD3, apartado 6](../UD3-persistencia-y-servicios/apuntes.md#6-permisos).)*

**15.** Desde Android 12, aunque la app pida la ubicación precisa y la aproximada, la persona puede dar solo la aproximada, y la app tiene que funcionar igual.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Por eso `ubicacion` comprueba solo el permiso de la aproximada: para medir la distancia al centro basta. *([UD3, apartado 8](../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación).)*

**16.** `adb emu geo fix -8.5446 42.8806` (adb, *Android Debug Bridge*) pone el emulador en la plaza del Obradoiro: primero va la longitud y después la latitud.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Es el centro de `ubicacion` y de `valora`: latitud 42,8806 y longitud −8,5446. *([UD3, apartado 8](../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación).)*

**17.** Una app solo deja enviar una valoración desde el centro: calcula la distancia de la posición al centro y se queda con un sí o un no. Su tabla tiene el módulo, las tres notas y el comentario. Así, guarda en cada valoración la posición desde la que se envió, para poder comprobar después que se hizo desde el centro.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La posición no sale de `ComprobarCentro`: se calcula la distancia y se queda con un sí o un no. La tabla solo tiene el módulo, las tres notas y el comentario. Es la minimización de datos. *([UD3, apartado 8](../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación).)*

**18.** Una notificación programada con WorkManager llega aunque la app se haya cerrado, porque Android ejecuta el trabajo en segundo plano cuando toca.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Si la app estaba cerrada, Android la arranca sin pantalla, solo para ejecutar el trabajo (`doWork`). *([UD3, apartado 9](../UD3-persistencia-y-servicios/apuntes.md#9-notificaciones-y-segundo-plano).)*

**19.** Para que la música siga sonando con la app fuera de la vista, lo adecuado es WorkManager.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Algo largo que la persona **ve** que sigue es un **servicio de primer plano**, con su notificación visible. WorkManager es para lo que tiene que hacerse, aunque sea más tarde, como el recordatorio. *([UD3, apartado 9](../UD3-persistencia-y-servicios/apuntes.md#9-notificaciones-y-segundo-plano).)*

**20.** Una app calcula la media global de las valoraciones con un peso para cada una de las tres notas: cada nota cuenta tantas veces como su peso. Con una sola valoración de 4, 5 y 3 y los pesos 2, 1 y 1, la media global es 4,0.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Cada nota cuenta tantas veces como su peso: `(4·2 + 5 + 3) / 4 = 16 / 4 = 4,0`. Con los pesos 1, 1 y 1 también saldría 4,0; con 1, 3 y 1, 4,4. *([UD3, apartado 3](../UD3-persistencia-y-servicios/apuntes.md#3-preferencias-shared_preferences-y-datastore).)*

**21.** Una app que usa Bluetooth se puede probar entera en el emulador de Android Studio.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El emulador **no tiene Bluetooth**: para probarlo hacen falta dos dispositivos reales. *([UD3, apartado 10](../UD3-persistencia-y-servicios/apuntes.md#10-bluetooth).)*

**22.** Una pulsera de actividad, que envía pocos datos y tiene que gastar poca batería, usa Bluetooth de baja energía (BLE, *Bluetooth Low Energy*).

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **BLE** es para pocos datos con poco consumo (pulseras, sensores); el **clásico**, para mucho tráfico continuo, como el audio de unos auriculares. *([UD3, apartado 10](../UD3-persistencia-y-servicios/apuntes.md#10-bluetooth).)*

**23.** Une cada pieza de Bluetooth en Android con lo que es.

| | Pieza | | Qué es |
|---|---|---|---|
| 1 | `BluetoothAdapter` | a | Un dispositivo encontrado |
| 2 | `BluetoothDevice` | b | El permiso para buscar dispositivos |
| 3 | `BluetoothSocket` | c | El Bluetooth del móvil: si existe, si está encendido y cuáles están vinculados |
| 4 | `BLUETOOTH_SCAN` | d | El permiso para hacerse visible |
| | | e | El canal para enviar y recibir datos |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* Desde Android 12, buscar pide `BLUETOOTH_SCAN`, conectar con los vinculados `BLUETOOTH_CONNECT` y hacerse visible (la d) `BLUETOOTH_ADVERTISE`. *([UD3, apartado 10](../UD3-persistencia-y-servicios/apuntes.md#10-bluetooth).)*

**24.** Para mostrar un mapa en una app hace falta siempre una clave de API de Google.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La clave la pide el mapa de **Google** (Maps SDK for Android o `google_maps_flutter`). Hay alternativas libres con **OpenStreetMap**, como `osmdroid` (Android) o `flutter_map` (Flutter), sin clave de Google. *([UD3, apartado 11](../UD3-persistencia-y-servicios/apuntes.md#11-mapas).)*

**25.** Para instalar la app con ▶ en un móvil real conectado por USB (*Universal Serial Bus*), hay que activar en él las opciones de desarrollador y la depuración USB.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Las **opciones de desarrollador** se activan tocando siete veces el número de compilación, en los ajustes. Con la **depuración USB** activada, el móvil aparece en la lista de dispositivos de VS Code y de Android Studio. *([UD3, apartado 12](../UD3-persistencia-y-servicios/apuntes.md#12-instalar-la-app-en-un-móvil-real).)*
