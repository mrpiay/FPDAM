# PMDM · Proyecto guiado · valora

**Para descargar:**

- La [plantilla](valora-plantilla.zip): la carpeta `valora-pasos`, con el proyecto tal como queda al terminar cada semana, en `semana01`, `semana02`… (ver [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)).
- El [proyecto terminado](valora-terminado.zip), para compararlo con el propio al final: es el código de la semana 12, en una carpeta `valora`. Para no pisar la propia, va aparte: `Expand-Archive "$HOME\Downloads\valora-terminado.zip" C:\dam\pmdm\terminado`.

Ninguno de los dos zips trae lo que se crea al compilar o al abrir el proyecto (`build`, `.gradle`, `.idea`, `local.properties`): Android Studio lo crea en el ordenador de cada estudiante.

## Introducción

**valora** es el proyecto de la 1ª evaluación: una app de Android, en Kotlin con Jetpack Compose, que recoge valoraciones **anónimas** de un módulo. Cada valoración da de 1 a 5 estrellas al **docente**, a los **materiales** y a las **clases**, con un comentario. La app guarda las valoraciones en el móvil y muestra un resumen: cuántas hay, la media de cada categoría y una **media global** en la que cada categoría cuenta según su **peso**, de 1 a 5. También muestra las valoraciones **publicadas** de cada evaluación, que descarga de Internet, y solo deja guardar desde el centro.

Se presenta entera en la semana 1, con lo que tiene que hacer y sus requisitos, y **se construye semana a semana**: cada semana, después de las actividades de su tema, se añade a valora lo que esas actividades enseñan, escrito como allí. En la semana 1 se crea el proyecto; en la 2 es una pantalla fija con sus recursos; en la 3 tiene estrellas y un ViewModel; en la 4, dos pantallas, un comentario, un diálogo y su tema; en la 5, el resumen se adapta a una tableta y se comparte; la 6 es de repaso; en la 8 guarda en Room y en DataStore; en la 9 descarga las publicadas, se recarga al agitar el móvil y comprueba en un mapa que se está en el centro; en la 10 recuerda con una notificación y avisa si no hay conexión; en la 11 suena y se anima al guardar; y en la 12 tiene su APK, sus mensajes de Logcat y su documentación. En la semana 13, cada equipo la amplía con una función multimedia propia, y en la 14 la defiende.

Cada semana dice **qué se consigue**, **lo que hay que saber** (con el enlace a los apuntes y a las actividades de esa semana) y **qué hay que hacer**, con el código en desplegables. Las semanas con código explican **qué cambia y por qué**. Después, **Comprueba que…** dice qué tiene que pasar en el emulador, con datos concretos, y **Hazlo tú** propone un cambio pequeño para hacer sin ayuda, con su solución en un desplegable, para mirarla **después** de intentarlo.

- El examen parcial **P1** pregunta por lo hecho en valora hasta la semana 6; el **P2**, por todo.
- La prueba práctica del examen final es una ampliación de valora: algo nuevo, sin solución previa, sobre este mismo código.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada semana («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

## Índice

- [Parte 1 · Qué hay que construir](#parte-1--qué-hay-que-construir)
  - [1. Qué hace la app](#1-qué-hace-la-app)
  - [2. Los requisitos](#2-los-requisitos)
  - [3. Cómo crece, semana a semana](#3-cómo-crece-semana-a-semana)
- [Parte 2 · Semana a semana](#parte-2--semana-a-semana)
  - [Cómo se trabaja con la plantilla](#cómo-se-trabaja-con-la-plantilla)
  - [Semana 1 · Qué es valora y su proyecto](#semana-1--qué-es-valora-y-su-proyecto)
  - [Semana 2 · Una pantalla fija, con sus recursos](#semana-2--una-pantalla-fija-con-sus-recursos)
  - [Semana 3 · Las estrellas y el ViewModel](#semana-3--las-estrellas-y-el-viewmodel)
  - [Semana 4 · Dos pantallas, el comentario, el diálogo y el tema](#semana-4--dos-pantallas-el-comentario-el-diálogo-y-el-tema)
  - [Semana 5 · El resumen en una tableta y compartirlo](#semana-5--el-resumen-en-una-tableta-y-compartirlo)
  - [Semana 6 · Repaso antes del P1](#semana-6--repaso-antes-del-p1)
  - [Semana 8 · Las valoraciones en Room y los pesos en DataStore](#semana-8--las-valoraciones-en-room-y-los-pesos-en-datastore)
  - [Semana 9 · Las publicadas, agitar y el centro en un mapa](#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa)
  - [Semana 10 · El recordatorio y el aviso sin conexión](#semana-10--el-recordatorio-y-el-aviso-sin-conexión)
  - [Semana 11 · El sonido y la animación al guardar](#semana-11--el-sonido-y-la-animación-al-guardar)
  - [Semana 12 · El APK, Logcat y la documentación](#semana-12--el-apk-logcat-y-la-documentación)
  - [Semana 13 · El proyecto integrado en equipo](#semana-13--el-proyecto-integrado-en-equipo)
  - [Semana 14 · La defensa](#semana-14--la-defensa)
- [Si algo falla](#si-algo-falla)
- [Lista final de comprobaciones](#lista-final-de-comprobaciones)
- [Calificación](#calificación)

---

# Parte 1 · Qué hay que construir

## 1. Qué hace la app

Así es valora al terminar la semana 12. Tiene tres pantallas; se abre en la de valorar:

```
┌ valora ─────────── Centro  Resumen ┐   ┌ ← Resumen ─────────────── Compartir ┐
│ (logo)                             │   │ ┌─────────────────────────────────┐ │
│ Valora el módulo                   │   │ │ Valoraciones: 2                 │ │
│ De 1 a 5 estrellas: el docente,    │   │ │ Docente: 3.0                    │ │  la media de cada categoría
│ los materiales y las clases. …     │   │ │ Materiales: 3.0                 │ │
│                                    │   │ │ Clases: 4.0                     │ │
│ Docente                            │   │ │ Global: 3.3                     │ │  cada nota cuenta según su peso
│ ★★★★☆                              │   │ └─────────────────────────────────┘ │
│ Materiales                         │   │ ┌─────────────────────────────────┐ │
│ ★★★☆☆                              │   │ │ Docente          −  Peso: 1  +  │ │  los pesos, de 1 a 5
│ Clases                             │   │ │ Materiales       −  Peso: 1  +  │ │
│ ★★★★★                              │   │ │ Clases           −  Peso: 1  +  │ │
│ ┌ Comentario ────────────────────┐ │   │ └─────────────────────────────────┘ │
│ │ Muy claras las clases          │ │   │ ┌ Publicadas ─────────── Recargar ┐ │  también al agitar el móvil
│ └────────────────────────────────┘ │   │ │ 1ª evaluación: 13 valoraciones, │ │
│ 21/280                             │   │ │ media 3.8                       │ │
│ [ Guardar ]  ★                     │   │ │ …                               │ │
│ [ Recordármelo en 10 segundos ]    │   │ └─────────────────────────────────┘ │
└────────────────────────────────────┘   │ Docente 4 · Materiales 3 · Clases 5 │  una fila por valoración,
                                         │ Muy claras las clases               │  con su comentario
┌ ← Centro ──────────────────────────┐   └─────────────────────────────────────┘
│ [ Comprobar la ubicación ]         │
│ Estás en el centro: ya puedes      │
│ guardar                            │
│ (mapa de OpenStreetMap con el      │
│  centro marcado)                   │
└────────────────────────────────────┘
```

- **Valorar.** Cada categoría se valora tocando una de sus cinco estrellas. Las notas no se pierden al girar el móvil. **Guardar** solo se activa con las tres notas y después de comprobar en **Centro** que se está a 1 km o menos del centro; el comentario no puede estar vacío ni llevar un correo o un teléfono, porque la valoración es anónima. Antes de guardar, un diálogo lo pregunta. Al guardar, suena un «ding», la estrella de al lado crece y vuelve a su tamaño, y las estrellas y el comentario se vacían para la siguiente persona.
- **Resumen.** Dice cuántas valoraciones hay, la media de cada categoría y la global, con un decimal; sin valoraciones, «—». La media global da a cada nota tanto valor como su peso: con 4, 3, 5 y 2, 3, 3 y los tres pesos en 1, es 3.3; con el peso del docente en 3, 3.2. En una tableta, la lista va a la derecha. **Compartir** manda el resumen a otra app.
- **Publicadas.** Las valoraciones publicadas de cada evaluación, descargadas de Internet: cuántas hay y su media. Se recargan con **Recargar** o al agitar el móvil; sin conexión, no se recarga y lo dice.
- **Lo que se recuerda.** Las valoraciones (en una base de datos Room) y los pesos (en DataStore) siguen ahí al cerrar la app.
- **Recordatorio.** «Recordármelo en 10 segundos» muestra una notificación a los 10 segundos, aunque se cierre la app.

## 2. Los requisitos

| Nº | Requisito | Semana |
|---|---|---|
| R1 | valora es un **proyecto de Android** en Kotlin con Jetpack Compose, `dam.valora`, que funciona desde la API 24 | 1 |
| R2 | La pantalla de valorar tiene una **cabecera** con el logo, el título y la descripción, sacados de los **recursos** (`res/drawable` y `strings.xml`) | 2 |
| R3 | Cada categoría se valora con **cinco estrellas**, un componente propio. Las notas están en un **ViewModel**: no se pierden al girar el móvil | 3 |
| R4 | Dos pantallas, **valorar** y **resumen**, con **navegación**. Un **comentario** que no admite correos ni teléfonos. **Guardar** solo con las tres notas y tras un **diálogo** de confirmación. Un **tema** con los colores de valora | 4 |
| R5 | El **resumen** dice cuántas valoraciones hay, la media de cada categoría y la media global con los pesos, con un decimal; sin valoraciones, «—» | 4 y 8 |
| R6 | En una **tableta**, el resumen va en dos columnas. **Compartir** manda el resumen a otra app con un intent | 5 |
| R7 | Las valoraciones se guardan en una base de datos **Room** y los **pesos** (de 1 a 5) en **DataStore**: siguen ahí al cerrar la app | 8 |
| R8 | Las valoraciones **publicadas** de cada evaluación se descargan de Internet, con su estado de carga y su error. Se recargan con un botón o **al agitar** el móvil | 9 |
| R9 | Solo se guarda **desde el centro** (a 1 km o menos), con el permiso de ubicación. Una pantalla muestra el centro en un **mapa** | 9 |
| R10 | Un **recordatorio** con una notificación a los 10 segundos. **Sin conexión**, recargar las publicadas avisa y no descarga | 10 |
| R11 | Al guardar, suena un **sonido** y una estrella se **anima** | 11 |
| R12 | valora tiene su **APK** de depuración, escribe sus pasos en **Logcat** con la etiqueta `valora` y tiene su **documentación**, `README.md` | 12 |

## 3. Cómo crece, semana a semana

| Semana | Actividades de la semana | Lo que se añade a valora |
|---|---|---|
| 1 | A11 `hola`, A12 tecnologías móviles | El proyecto `valora`, creado con el asistente, en el emulador |
| 2 | A13 Kotlin imprescindible, A14 anatomía de una app | Una pantalla fija: la cabecera con sus recursos y una valoración de ejemplo |
| 3 | A21 `estrellas`, A22 `giro` | Las estrellas de cada categoría, con las notas en un ViewModel |
| 4 | A23 `formulario`, A24 `navegacion`, A25 diálogos y Material | Las pantallas valorar y resumen, el comentario, el diálogo de guardar y el tema |
| 5 | A26 `tableta`, A27 `intents` | El resumen en dos columnas en una tableta, la lista de valoraciones y compartir |
| 6 | A28 `flutter` | Repaso del código de valora antes del P1 |
| 7 | Examen parcial P1 | — |
| 8 | A31 `almacen`, A32 `ajustes` | Las valoraciones en Room y los pesos en DataStore |
| 9 | A33 `descarga`, A34 `sensores`, A35 `ubicacion` | Las publicadas, agitar para recargar y la pantalla del centro con su mapa |
| 10 | A36 `aviso`, A37 `conectividad` | El recordatorio y el aviso sin conexión |
| 11 | A41 `sonido`, A42 `animacion`, A43 `pizarra` | El «ding» y la estrella que crece al guardar |
| 12 | A44 `camara`, A45 `video`, A46 `grabadora` | El APK, los mensajes de Logcat y `README.md` |
| 13 | Proyecto integrado; examen parcial P2 | Cada equipo amplía valora con una función multimedia propia |
| 14 | Defensa del proyecto integrado | La defensa |

---

# Parte 2 · Semana a semana

Cada semana deja una app que se ejecuta. Intenta cada semana con lo que dicen **Lo que hay que saber** y **Qué hay que hacer**; cuando se cumpla todo lo de **Comprueba que…**, compara tu código con el de `valora-pasos`. No pases a la siguiente hasta que se cumpla.

## Cómo se trabaja con la plantilla

La [plantilla](valora-plantilla.zip) es la carpeta `valora-pasos`, con esto:

```
valora-pasos
├── semana01            el proyecto valora completo, tal como queda al terminar la semana 1
├── semana02            … la semana 2
├── …
└── semana12            … la semana 12: la app terminada
```

- El proyecto de cada estudiante es `C:\dam\pmdm\valora`, creado con el asistente en la semana 1. La plantilla se descomprime al lado, en `C:\dam\pmdm\valora-pasos`, y no se abre en Android Studio: solo se lee y se copia.
- `valora-pasos\semanaNN` tiene **todo el proyecto, completo, tal como queda al terminar esa semana**. Las semanas 6, 7, 13 y 14 no tienen carpeta: no cambian el código de valora.
- Cada semana **se escribe el código en `C:\dam\pmdm\valora`**, con lo que dice «Qué hay que hacer». Los archivos de Kotlin van en `app > kotlin+java > dam.valora` (vista **Android** del panel *Project*); uno nuevo se crea con clic derecho sobre `dam.valora` → *New > Kotlin Class/File* → **File**, y su código se pega debajo de la línea `package`.
- Para comparar un archivo propio con el de la plantilla: en Android Studio, clic derecho sobre el archivo propio → *Compare With…* y se elige el de `valora-pasos`.
- **Cada semana parte de cómo quedó la anterior.** Para retomarlo en otra semana (al incorporarse más tarde, o si el código propio deja de funcionar y no se encuentra el fallo), se copia la semana anterior encima del proyecto propio, y en Android Studio *File > Sync Project with Gradle Files*. Por ejemplo, para seguir en la semana 9 se parte de la 8:

  ```powershell
  Copy-Item C:\dam\pmdm\valora-pasos\semana08\* C:\dam\pmdm\valora -Recurse -Force
  ```

  Lo que hay en el emulador (las valoraciones y los pesos guardados) no se pisa.
- **El código de la guía no lleva los `import`.** Cuando un nombre sale en rojo porque falta su `import`, con el cursor encima, **Alt + Intro** › **Import**; si propone varios, el que empieza por `androidx` (o el que diga la semana). Los archivos de `valora-pasos` sí los llevan, completos.
- **Las bibliotecas no se escriben a mano**: se añaden como en las actividades, con **Alt + Intro** › *Add dependency…* o con *File > Project Structure > Dependencies*. Solo se escribe a mano lo que las actividades también escriben: el plugin KSP de Room y los permisos del manifiesto.
- Todo se comprueba en el emulador **Pixel 9** de la A11 y, en la semana 5, en la **Pixel Tablet** de la A12. Las versiones son las de las actividades.


## Semana 1 · Qué es valora y su proyecto

**Qué se consigue.** El proyecto `valora` en `C:\dam\pmdm\valora`, creado con el asistente, funcionando en el Pixel 9 con el saludo «Hola, valora»; la plantilla en `C:\dam\pmdm\valora-pasos`; y la Parte 1 leída: qué hace valora y qué requisitos tiene.

**Lo que hay que saber.**

- Es lo de la actividad [A11 · `hola`](../../UD1-tecnologias-y-entornos/actividades/A11-hola.md): el asistente **Empty Activity** crea una app con Kotlin y Compose que ya funciona, y el flujo de trabajo es siempre el mismo: cambiar el código, ▶, compilar, instalar en el emulador y ver la pantalla. Repasa [UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android) y [apartado 4](../../UD1-tecnologias-y-entornos/apuntes.md#4-el-flujo-de-trabajo).
- El **Name** del asistente da el nombre bajo el icono y el del tema: `valora` → `ValoraTheme`. El **Package name**, `dam.valora`, es el identificador de la app y la carpeta del código.
- valora es una app **nativa** de Android: solo funciona en Android, desde su `minSdk` (la API 24). La [A12 · Tecnologías móviles](../../UD1-tecnologias-y-entornos/actividades/A12-tecnologias-moviles.md) crea los emuladores con los que se prueba: el Pixel 9 y la Pixel Tablet. Repasa [UD1, apartado 1](../../UD1-tecnologias-y-entornos/apuntes.md#1-nativo-y-multiplataforma) y [apartado 7](../../UD1-tecnologias-y-entornos/apuntes.md#7-perfiles-de-dispositivo-y-emuladores).

**Qué hay que hacer.**

1. En Android Studio, *File > New > New Project* → **Phone and Tablet** → **Empty Activity** → **Next**, y rellena así:

   | Campo | Valor |
   |---|---|
   | Name | `valora` |
   | Package name | `dam.valora` |
   | Save location | `C:\dam\pmdm\valora` |
   | Minimum SDK | **API 24 («Nougat»; Android 7.0)** |
   | Build configuration language | **Kotlin DSL (build.gradle.kts)** |

   **Finish**, y espera a que termine el *Gradle sync*.
2. En `MainActivity.kt`, dentro de `onCreate`, cambia `name = "Android",` por `name = "valora",` y, en `Greeting`, `text = "Hello $name!",` por `text = "Hola, $name",`. Elige el **Pixel 9** y pulsa ▶.

   <details>
   <summary><code>MainActivity.kt</code></summary>

```kotlin
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            ValoraTheme {
                Scaffold( modifier = Modifier.fillMaxSize() ) { innerPadding ->
                    Greeting(
                        name = "valora",
                        modifier = Modifier.padding(innerPadding)
                    )
                }
            }
        }
    }
}

@Composable
fun Greeting(name: String, modifier: Modifier = Modifier) {
    Text(
        text = "Hola, $name",
        modifier = modifier
    )
}

@Preview(showBackground = true)
@Composable
fun GreetingPreview() {
    ValoraTheme {
        Greeting("Android")
    }
}
```

   </details>

3. Descarga la [plantilla](valora-plantilla.zip) y, en PowerShell, descomprímela en `C:\dam\pmdm`:

   ```powershell
   Expand-Archive "$HOME\Downloads\valora-plantilla.zip" C:\dam\pmdm
   ```

4. Lee la [Parte 1](#parte-1--qué-hay-que-construir) entera: qué hace valora, sus requisitos y cómo crece.

**Qué cambia y por qué.**

- El proyecto es el del asistente, como `hola`: una actividad, `MainActivity`, que con `setContent` dibuja el tema, el `Scaffold` y el saludo. Cada semana cambiará lo que hay dentro del `Scaffold`; la actividad casi no cambia.
- El nombre bajo el icono no está en el código: el manifiesto lo toma de `strings.xml` (`@string/app_name`), donde el asistente escribió `valora`.

**Comprueba que…**

- en el emulador, valora dice **Hola, valora** arriba a la izquierda, y en la lista de apps del Pixel 9 hay una que se llama **valora**;
- `C:\dam\pmdm\valora-pasos` tiene diez carpetas: de `semana01` a `semana05` y de `semana08` a `semana12`;
- tu `MainActivity.kt` es igual que el de `valora-pasos\semana01` (con *Compare With…*, sin diferencias salvo, como mucho, los `import`).

**Hazlo tú.** Ejecuta valora en la **Pixel Tablet** de la A12 y di cuál es su ancho más pequeño en dp y si Android la trata como móvil o como tableta. En la semana 5, el resumen usará ese dato para decidir cómo se coloca.

<details>
<summary>Solución</summary>

En la lista de dispositivos se elige `Pixel Tablet API 37` y se pulsa ▶: la misma app, con el mismo saludo arriba a la izquierda. La Pixel Tablet tiene 2560 × 1600 px a 320 dpi: su lado corto mide 1600 × 160 / 320 = **800 dp**. Con 600 dp o más, Android la trata como una **tableta** ([UD1, apartado 7](../../UD1-tecnologias-y-entornos/apuntes.md#7-perfiles-de-dispositivo-y-emuladores)).

</details>

## Semana 2 · Una pantalla fija, con sus recursos

**Qué se consigue.** La primera pantalla de valora, fija: una cabecera con el logo, el título y la descripción, todo sacado de los recursos, y debajo una valoración de ejemplo con sus estrellas en texto. La valoración ya es una `data class`.

**Lo que hay que saber.**

- Es lo de las actividades [A13 · Kotlin imprescindible](../../UD1-tecnologias-y-entornos/actividades/A13-kotlin-imprescindible.md) y [A14 · Anatomía de una app](../../UD1-tecnologias-y-entornos/actividades/A14-anatomia-de-una-app.md).
- Los textos van en `res/values/strings.xml`, cada uno con su nombre, y las imágenes en `res/drawable`. El código los usa con `stringResource(R.string.titulo)` y `painterResource(R.drawable.logo)`: así, cambiar un texto no obliga a tocar el Kotlin. Repasa [UD1, apartado 10](../../UD1-tecnologias-y-entornos/apuntes.md#10-los-recursos).
- Una **`data class`** guarda datos, con `val` y su tipo en cada propiedad; se crea sin `new` y admite argumentos con nombre: `Valoracion(docente = 4, materiales = 3, clases = 5)`. Una función de una línea se escribe con `=`. Repasa [UD1, apartado 8](../../UD1-tecnologias-y-entornos/apuntes.md#8-kotlin-imprescindible).
- `"★".repeat(4)` repite un texto: `"★★★★"`.
- La pantalla se escribe **de arriba abajo**, como en A13 y A14: `PantallaValora` solo dice qué hay (la cabecera y el ejemplo), y cada pieza con nombre dice cómo es. `verticalScroll(rememberScrollState())` deja desplazar la pantalla con el dedo si no cabe, como en `faro`.

**Qué hay que hacer.**

1. **Los recursos.** Copia el logo, que es un dibujo vectorial, de la plantilla:

   ```powershell
   Copy-Item C:\dam\pmdm\valora-pasos\semana02\app\src\main\res\drawable\logo.xml C:\dam\pmdm\valora\app\src\main\res\drawable
   ```

   y deja `res/values/strings.xml` así:

   <details>
   <summary><code>strings.xml</code></summary>

```xml
<resources>
    <string name="app_name">valora</string>
    <string name="titulo">Valora el módulo</string>
    <string name="descripcion">De 1 a 5 estrellas: el docente, los materiales y las clases. La valoración es anónima.</string>
    <string name="docente">Docente</string>
    <string name="materiales">Materiales</string>
    <string name="clases">Clases</string>
    <string name="ejemplo">Una valoración de ejemplo</string>
</resources>
```

   </details>

2. **El dato.** Crea en `dam.valora` el archivo `Valoracion`: qué es una valoración y cómo se escriben sus estrellas.

   <details>
   <summary><code>Valoracion.kt</code></summary>

```kotlin
// Una valoración: una nota de 1 a 5 para cada categoría
data class Valoracion(val docente: Int, val materiales: Int, val clases: Int)

// Las estrellas de una nota, en texto: con un 4, «★★★★☆»
fun estrellas(nota: Int): String = "★".repeat(nota) + "☆".repeat(5 - nota)

// Una valoración de ejemplo, para la pantalla fija
val ejemplo: Valoracion = Valoracion(docente = 4, materiales = 3, clases = 5)
```

   </details>

3. **La pantalla.** Sustituye todo `MainActivity.kt`, menos la línea `package`, por el del desplegable, y añade los `import`. `Greeting` y `GreetingPreview` desaparecen.

   <details>
   <summary><code>MainActivity.kt</code></summary>

```kotlin
// valora: valoraciones anónimas de un módulo
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            ValoraTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaValora(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla, de arriba abajo: la cabecera y una valoración de ejemplo
@Composable
fun PantallaValora(modifier: Modifier = Modifier) {
    Column(modifier = modifier.padding(16.dp).verticalScroll(rememberScrollState())) {
        Cabecera()
        Ejemplo(valoracion = ejemplo)
    }
}

// La cabecera: el logo, el título y la descripción, sacados de los recursos
@Composable
fun Cabecera() {
    Image(
        painter = painterResource(R.drawable.logo),
        contentDescription = stringResource(R.string.titulo),
        modifier = Modifier.size(96.dp)
    )
    Text(text = stringResource(R.string.titulo), style = MaterialTheme.typography.headlineMedium)
    Text(text = stringResource(R.string.descripcion))
}

// Una valoración fija: su título y, por cada categoría, su nombre y sus estrellas
@Composable
fun Ejemplo(valoracion: Valoracion) {
    Text(
        text = stringResource(R.string.ejemplo),
        style = MaterialTheme.typography.titleMedium,
        modifier = Modifier.padding(top = 16.dp)
    )
    Nota(nombre = stringResource(R.string.docente), nota = valoracion.docente)
    Nota(nombre = stringResource(R.string.materiales), nota = valoracion.materiales)
    Nota(nombre = stringResource(R.string.clases), nota = valoracion.clases)
}

// Una línea: «Docente: ★★★★☆»
@Composable
fun Nota(nombre: String, nota: Int) {
    Text("$nombre: ${estrellas(nota)}")
}
```

   </details>

4. Pulsa ▶.

**Qué cambia y por qué.**

- `PantallaValora` se lee como un índice: la cabecera y el ejemplo. Para cambiar el logo se busca `Cabecera`; para cambiar cómo sale cada nota, `Nota`. Cada función, un nivel.
- Ningún texto de la pantalla está escrito en Kotlin salvo los dos puntos: los nombres de las categorías también salen de `strings.xml`, para que el resumen de la semana 4 use los mismos.
- `Valoracion` es la idea central de valora: tres notas. Ahora es un ejemplo fijo; la semana 3 la rellena con las estrellas y la semana 8 la guarda en una base de datos.
- `estrellas` es una función normal, no un composable: recibe un número y devuelve un texto. Se puede leer y probar sin pantalla.

**Comprueba que…**

- sale el logo (una estrella blanca en un círculo azul), **Valora el módulo** en grande, la descripción y, debajo de **Una valoración de ejemplo**, `Docente: ★★★★☆`, `Materiales: ★★★☆☆` y `Clases: ★★★★★`;
- con el emulador girado, la pantalla se desplaza con el dedo hasta las tres líneas;
- en `PantallaValora` y sus piezas no hay ningún texto de la pantalla escrito entre comillas, salvo `": "` y las estrellas.

**Hazlo tú.** Añade debajo de la descripción un texto nuevo, **No se guarda quién valora.**, sacado de los recursos, como el de la ubicación de `faro`.

<details>
<summary>Solución</summary>

Dos sitios, como en [A14, paso 6](../../UD1-tecnologias-y-entornos/actividades/A14-anatomia-de-una-app.md#paso-6--modificar-la-app). En `strings.xml`:

```xml
    <string name="anonima">No se guarda quién valora.</string>
```

Y en `Cabecera`, debajo del `Text` de la descripción:

```kotlin
    Text(text = stringResource(R.string.anonima))
```

Si `R.string.anonima` sale en rojo, el nombre no coincide con el de `strings.xml`, o falta compilar.

</details>

## Semana 3 · Las estrellas y el ViewModel

**Qué se consigue.** Las tres categorías se valoran tocando estrellas, con el componente `Estrellas` de la A21. Las notas están en un ViewModel, `ValoraViewModel`: al girar el móvil, no se pierden.

**Lo que hay que saber.**

- Es lo de las actividades [A21 · `estrellas`](../../UD2-aplicaciones-e-interfaces/actividades/A21-estrellas.md) y [A22 · `giro`](../../UD2-aplicaciones-e-interfaces/actividades/A22-giro.md).
- `Estrellas` es un **componente**: recibe la nota que tiene que mostrar y avisa con `onChanged` al tocar una estrella. **El estado baja y los eventos suben.** Repasa [UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan) y [apartado 3](../../UD2-aplicaciones-e-interfaces/apuntes.md#3-el-estado-y-el-redibujado).
- Al girar, Android destruye la actividad y crea otra: lo guardado con `remember` se pierde. El **ViewModel** vive fuera de la actividad: `viewModel()` devuelve el mismo después del giro. Su estado es un `StateFlow` de una `data class`, `ValoraUiState`, y la pantalla lo lee con `collectAsState()`. Repasa [UD2, apartado 4](../../UD2-aplicaciones-e-interfaces/apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla) y [apartado 5](../../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-viewmodel-el-estado-fuera-de-la-actividad).
- Para cambiar una nota, el ViewModel **copia** el estado con ese dato cambiado: `it.nueva.copy(docente = nota)` es la `copy` de las `data class` de la A13.
- La biblioteca de `viewModel()`, *lifecycle-viewmodel-compose*, se añade como en [A22, paso 4](../../UD2-aplicaciones-e-interfaces/actividades/A22-giro.md#paso-4--el-detalle-la-pantalla-lee-el-viewmodel): sobre `viewModel()`, **Alt + Intro** › *Add dependency on androidx.lifecycle…*.

**Qué hay que hacer.**

1. **La pieza.** Crea en `dam.valora` el archivo `Estrellas`, el mismo componente de la A21:

   <details>
   <summary><code>Estrellas.kt</code></summary>

```kotlin
// Cinco estrellas: muestra la nota que recibe y avisa con onChanged al tocar una
@Composable
fun Estrellas(nota: Int, onChanged: (Int) -> Unit, modifier: Modifier = Modifier) {
    Row(modifier = modifier) {
        for (i in 1..5) {
            Text(
                text = if (i <= nota) "★" else "☆",
                fontSize = 40.sp,
                modifier = Modifier.clickable { onChanged(i) }
            )
        }
    }
}
```

   </details>

2. **El dato.** En `Valoracion.kt`, deja solo la clase: `estrellas` y `ejemplo` ya no hacen falta. En `strings.xml`, borra la línea de `ejemplo`.

   <details>
   <summary><code>Valoracion.kt</code></summary>

```kotlin
// Una valoración: una nota de 1 a 5 para cada categoría (0, mientras no se ha elegido)
data class Valoracion(val docente: Int, val materiales: Int, val clases: Int)
```

   </details>

3. **El estado.** Crea en `dam.valora` el archivo `ValoraViewModel`, como el `GiroViewModel` de la A22, con la valoración que se está haciendo y una función por nota:

   <details>
   <summary><code>ValoraViewModel.kt</code></summary>

```kotlin
// El estado de la pantalla: la valoración que se está haciendo, que tiene que sobrevivir al giro
data class ValoraUiState(val nueva: Valoracion = Valoracion(0, 0, 0))

// Guarda el estado fuera de la actividad: Android lo conserva al girar
class ValoraViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(ValoraUiState())
    val uiState: StateFlow<ValoraUiState> = _uiState.asStateFlow()

    // Cada función cambia una nota: copia la valoración con ese dato cambiado
    fun cambiarDocente(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(docente = nota)) }
    }

    fun cambiarMateriales(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(materiales = nota)) }
    }

    fun cambiarClases(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(clases = nota)) }
    }
}
```

   </details>

4. **La pantalla.** En `MainActivity.kt`, sustituye `PantallaValora`, `Ejemplo` y `Nota` por la `PantallaValora` y la `FilaCategoria` del desplegable. Sobre `viewModel()`, **Alt + Intro** › *Add dependency on androidx.lifecycle…*; después, los `import` que falten (`collectAsState`, `getValue`).

   <details>
   <summary><code>PantallaValora</code> y <code>FilaCategoria</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// La pantalla, de arriba abajo: la cabecera y una fila de estrellas por categoría.
// Las notas están en el ViewModel
@Composable
fun PantallaValora(modifier: Modifier = Modifier, viewModel: ValoraViewModel = viewModel()) {
    val uiState by viewModel.uiState.collectAsState()
    Column(modifier = modifier.padding(16.dp).verticalScroll(rememberScrollState())) {
        Cabecera()
        FilaCategoria(stringResource(R.string.docente), uiState.nueva.docente, viewModel::cambiarDocente)
        FilaCategoria(stringResource(R.string.materiales), uiState.nueva.materiales, viewModel::cambiarMateriales)
        FilaCategoria(stringResource(R.string.clases), uiState.nueva.clases, viewModel::cambiarClases)
    }
}

// Una categoría: su nombre y sus cinco estrellas, que avisan con onChanged
@Composable
fun FilaCategoria(nombre: String, nota: Int, onChanged: (Int) -> Unit) {
    Text(
        text = nombre,
        style = MaterialTheme.typography.titleMedium,
        modifier = Modifier.padding(top = 16.dp)
    )
    Estrellas(nota = nota, onChanged = onChanged)
}
```

   </details>

5. Pulsa ▶. Toca la cuarta estrella de Docente y la tercera de Materiales, y gira el emulador.

**Qué cambia y por qué.**

- `PantallaValora` ya no guarda nada: recibe el ViewModel como parámetro con valor por defecto, `viewModel: ValoraViewModel = viewModel()`, lee su estado y le pasa los avisos. La nota **baja** del ViewModel a cada `FilaCategoria`, y el toque **sube** con `viewModel::cambiarDocente`.
- `FilaCategoria` está escrita una vez y se usa tres veces: las tres categorías son iguales y cambian solo en el nombre, la nota y a quién avisan.
- `ValoraUiState` tiene la valoración que se está haciendo, `nueva`, que empieza con las tres notas a 0 (ninguna estrella llena). `Valoracion` sirve igual para una valoración a medias que para una terminada.
- En `app/build.gradle.kts` hay una línea nueva con `lifecycle.viewmodel.compose`, que puso Android Studio, no tú.

**Comprueba que…**

- al abrir, las tres categorías tienen sus cinco estrellas vacías;
- al tocar la cuarta de Docente, se llenan cuatro; al tocar la tercera de Materiales, tres; Clases sigue vacía;
- al girar el emulador, Docente sigue con cuatro y Materiales con tres, y la pantalla se desplaza para ver Clases;
- en `app/build.gradle.kts` hay una línea con `libs.androidx.lifecycle.viewmodel.compose`.

**Hazlo tú.** Añade debajo de Clases un botón **Borrar** que deje las tres notas vacías. La pantalla no guarda las notas: el cambio empieza en el ViewModel.

<details>
<summary>Solución</summary>

En `ValoraViewModel`, una función que vuelve al estado del principio:

```kotlin
    fun borrar() {
        _uiState.update { ValoraUiState() }
    }
```

En `PantallaValora`, debajo de la `FilaCategoria` de Clases:

```kotlin
        TextButton(onClick = viewModel::borrar) { Text("Borrar") }
```

`ValoraUiState()` crea el estado con sus valores por defecto: las tres notas a 0. La pantalla se vuelve a dibujar sola, porque lee el estado con `collectAsState()`.

</details>

## Semana 4 · Dos pantallas, el comentario, el diálogo y el tema

**Qué se consigue.** valora tiene dos pantallas: **valorar**, con las estrellas, un comentario validado y **Guardar**, y **resumen**, con cuántas valoraciones hay y sus medias. Guardar solo se activa con las tres notas y pregunta antes con un diálogo. Las valoraciones se guardan, de momento, en memoria. Los colores son los de valora, en azul.

**Lo que hay que saber.**

- Es lo de las actividades [A23 · `formulario`](../../UD2-aplicaciones-e-interfaces/actividades/A23-formulario.md), [A24 · `navegacion`](../../UD2-aplicaciones-e-interfaces/actividades/A24-navegacion.md) y [A25 · Diálogos y Material](../../UD2-aplicaciones-e-interfaces/actividades/A25-dialogos-y-material.md).
- **El formulario** valida al enviar, como en A23: `validarComentario` devuelve el error o `null`, y `CampoComentario` lo muestra debajo del campo. En valora, un correo o un teléfono en el comentario harían que la valoración dejara de ser anónima. Repasa [UD2, apartado 6](../../UD2-aplicaciones-e-interfaces/apuntes.md#6-formularios-validar-al-enviar).
- **La navegación**, como en A24: un `NavHost` con dos destinos, `"valorar"` y `"resumen"`; `navController.navigate("resumen")` va al resumen y `popBackStack()` vuelve. Las dos pantallas tienen que ver las mismas valoraciones, así que el ViewModel se crea **una vez**, en `AppValora`, y se pasa a las dos. Repasa [UD2, apartado 7](../../UD2-aplicaciones-e-interfaces/apuntes.md#7-navegación-entre-pantallas).
- **El diálogo**, como en A25: un `AlertDialog` que se ve mientras un estado, `preguntando`, es `true`. **El tema**: los colores van en `ui.theme/Color.kt` y `Theme.kt`, con nombres por función (`primary`), y `dynamicColor = false` para que se vean los propios. Repasa [UD2, apartado 9](../../UD2-aplicaciones-e-interfaces/apuntes.md#9-diálogos-avisos-y-menús) y [apartado 10](../../UD2-aplicaciones-e-interfaces/apuntes.md#10-el-tema-de-material-3).
- **Las medias** se escriben con un decimal: `String.format(Locale.ROOT, "%.1f", 3.333)` da `"3.3"` (`Locale.ROOT`, con punto y no con coma). `notas.average()` es la media de una lista de números.
- Las bibliotecas, como en A24: sobre `rememberNavController`, **Alt + Intro** › *Add dependency on androidx.navigation…*; sobre `Icons`, **Alt + Intro** › *Add dependency on androidx.compose.material:material-icons-core*.

**Qué hay que hacer.**

1. **Los datos.** Sustituye `Valoracion.kt` por el del desplegable: la valoración tiene ahora un comentario, y debajo están los cálculos del resumen. Los pesos, de momento, son fijos: 1, 1 y 1.

   <details>
   <summary><code>Valoracion.kt</code></summary>

```kotlin
// Una valoración: una nota de 1 a 5 para cada categoría (0, mientras no se ha elegido) y un comentario
data class Valoracion(
    val docente: Int,
    val materiales: Int,
    val clases: Int,
    val comentario: String = ""
)

// ¿Tiene las tres notas? Solo entonces se puede guardar
fun completa(valoracion: Valoracion): Boolean =
    valoracion.docente > 0 && valoracion.materiales > 0 && valoracion.clases > 0

// Cuánto cuenta cada categoría en la nota global: docente, materiales y clases
val PESOS: List<Int> = listOf(1, 1, 1)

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

2. **El estado.** Sustituye `ValoraViewModel.kt`: el ViewModel guarda también las valoraciones y sabe guardar una.

   <details>
   <summary><code>ValoraViewModel.kt</code></summary>

```kotlin
// El estado de la pantalla de valorar: la valoración que se está haciendo
data class ValoraUiState(val nueva: Valoracion = Valoracion(0, 0, 0))

// El estado de las dos pantallas, fuera de la actividad: la valoración nueva y las guardadas
class ValoraViewModel : ViewModel() {
    private val _uiState = MutableStateFlow(ValoraUiState())
    val uiState: StateFlow<ValoraUiState> = _uiState.asStateFlow()

    // Las valoraciones guardadas, de momento en memoria: se pierden al cerrar la app
    private val _valoraciones = MutableStateFlow(listOf<Valoracion>())
    val valoraciones: StateFlow<List<Valoracion>> = _valoraciones.asStateFlow()

    // Cada función cambia un dato: copia la valoración con ese dato cambiado
    fun cambiarDocente(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(docente = nota)) }
    }

    fun cambiarMateriales(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(materiales = nota)) }
    }

    fun cambiarClases(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(clases = nota)) }
    }

    fun cambiarComentario(texto: String) {
        _uiState.update { it.copy(nueva = it.nueva.copy(comentario = texto)) }
    }

    // Añade la valoración nueva a las guardadas y deja la pantalla vacía para la siguiente persona
    fun guardar() {
        _valoraciones.update { it + _uiState.value.nueva }
        _uiState.update { ValoraUiState() }
    }
}
```

   </details>

3. **La pieza del formulario.** Crea en `dam.valora` el archivo `Comentario`, con `validarComentario` y `CampoComentario` de la A23 (los mensajes dicen «la valoración» en lugar de «el buzón»):

   <details>
   <summary><code>Comentario.kt</code></summary>

```kotlin
// Devuelve el error del comentario, o null si es correcto
fun validarComentario(texto: String): String? {
    val limpio = texto.trim()
    return when {
        limpio.isEmpty() -> "Escribe un comentario"
        Regex("""\S+@\S+\.\S+""").containsMatchIn(limpio) -> "Sin correos: la valoración es anónima"
        Regex("""(\d\s?){9}""").containsMatchIn(limpio) -> "Sin teléfonos: la valoración es anónima"
        else -> null
    }
}

// El campo del comentario: hasta 280 caracteres; muestra el error que recibe
@Composable
fun CampoComentario(
    texto: String,
    error: String?,
    onTextoChange: (String) -> Unit,
    modifier: Modifier = Modifier
) {
    OutlinedTextField(
        value = texto,
        onValueChange = { nuevo -> if (nuevo.length <= 280) onTextoChange(nuevo) },
        label = { Text("Comentario") },
        isError = error != null,
        supportingText = { Text(error ?: "${texto.length}/280") },
        minLines = 3,
        modifier = modifier.fillMaxWidth()
    )
}
```

   </details>

4. **Las dos pantallas.** Crea en `dam.valora` los archivos `PantallaValorar` y `PantallaResumen`. `Cabecera` y `FilaCategoria` pasan de `MainActivity.kt` a `PantallaValorar.kt`: hasta el punto 5 salen repetidas, en rojo.

   <details>
   <summary><code>PantallaValorar.kt</code></summary>

```kotlin
// La pantalla de valorar, de arriba abajo: la barra, la cabecera, las tres categorías,
// el comentario y Guardar. Encima, cuando toca, el diálogo que pregunta antes de guardar
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaValorar(viewModel: ValoraViewModel, onResumen: () -> Unit) {
    val uiState by viewModel.uiState.collectAsState()
    var error by rememberSaveable { mutableStateOf<String?>(null) } // el error del comentario, o null
    var preguntando by rememberSaveable { mutableStateOf(false) } // ¿se ve el diálogo?
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("valora") },
                actions = { TextButton(onClick = onResumen) { Text("Resumen") } }
            )
        }
    ) { innerPadding ->
        Column(
            modifier = Modifier
                .padding(innerPadding)
                .padding(16.dp)
                .verticalScroll(rememberScrollState())
        ) {
            Cabecera()
            FilaCategoria(stringResource(R.string.docente), uiState.nueva.docente, viewModel::cambiarDocente)
            FilaCategoria(stringResource(R.string.materiales), uiState.nueva.materiales, viewModel::cambiarMateriales)
            FilaCategoria(stringResource(R.string.clases), uiState.nueva.clases, viewModel::cambiarClases)
            CampoComentario(
                texto = uiState.nueva.comentario,
                error = error,
                onTextoChange = viewModel::cambiarComentario
            )
            BotonGuardar(activo = completa(uiState.nueva), onGuardar = {
                error = validarComentario(uiState.nueva.comentario)
                if (error == null) preguntando = true
            })
        }
    }
    if (preguntando) {
        DialogoGuardar(
            onConfirmar = {
                preguntando = false
                viewModel.guardar()
            },
            onCancelar = { preguntando = false }
        )
    }
}

// La cabecera: el logo, el título y la descripción, sacados de los recursos
@Composable
fun Cabecera() {
    Image(
        painter = painterResource(R.drawable.logo),
        contentDescription = stringResource(R.string.titulo),
        modifier = Modifier.size(96.dp)
    )
    Text(text = stringResource(R.string.titulo), style = MaterialTheme.typography.headlineMedium)
    Text(text = stringResource(R.string.descripcion))
}

// Una categoría: su nombre y sus cinco estrellas, que avisan con onChanged
@Composable
fun FilaCategoria(nombre: String, nota: Int, onChanged: (Int) -> Unit) {
    Text(
        text = nombre,
        style = MaterialTheme.typography.titleMedium,
        modifier = Modifier.padding(top = 16.dp)
    )
    Estrellas(nota = nota, onChanged = onChanged)
}

// El botón Guardar: solo se puede pulsar con las tres notas; avisa al pulsarlo
@Composable
fun BotonGuardar(activo: Boolean, onGuardar: () -> Unit) {
    Button(enabled = activo, onClick = onGuardar) {
        Text("Guardar")
    }
}

// El diálogo que pregunta antes de guardar
@Composable
fun DialogoGuardar(onConfirmar: () -> Unit, onCancelar: () -> Unit) {
    AlertDialog(
        onDismissRequest = onCancelar,
        title = { Text("¿Guardar la valoración?") },
        text = { Text("Después ya no se puede cambiar.") },
        confirmButton = { TextButton(onClick = onConfirmar) { Text("Guardar") } },
        dismissButton = { TextButton(onClick = onCancelar) { Text("Cancelar") } }
    )
}
```

   </details>

   <details>
   <summary><code>PantallaResumen.kt</code></summary>

```kotlin
// La pantalla del resumen: la barra con la flecha de volver y las medias de lo guardado
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaResumen(viewModel: ValoraViewModel, onVolver: () -> Unit) {
    val valoraciones by viewModel.valoraciones.collectAsState()
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Resumen") },
                navigationIcon = {
                    IconButton(onClick = onVolver) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                }
            )
        }
    ) { innerPadding ->
        Medias(valoraciones = valoraciones, pesos = PESOS, modifier = Modifier.padding(innerPadding))
    }
}

// Cuántas valoraciones hay, la media de cada categoría y la global
@Composable
fun Medias(valoraciones: List<Valoracion>, pesos: List<Int>, modifier: Modifier = Modifier) {
    Column(modifier = modifier.padding(16.dp)) {
        Text("Valoraciones: ${valoraciones.size}")
        Text("${stringResource(R.string.docente)}: ${media(valoraciones.map { it.docente })}")
        Text("${stringResource(R.string.materiales)}: ${media(valoraciones.map { it.materiales })}")
        Text("${stringResource(R.string.clases)}: ${media(valoraciones.map { it.clases })}")
        Text("Global: ${mediaGlobal(valoraciones, pesos)}", style = MaterialTheme.typography.titleMedium)
    }
}
```

   </details>

5. **La navegación.** Sustituye todo `MainActivity.kt`, menos la línea `package`, por el del desplegable. Sobre `rememberNavController`, **Alt + Intro** › *Add dependency on androidx.navigation…*; en `PantallaResumen.kt`, sobre `Icons`, **Alt + Intro** › *Add dependency on androidx.compose.material:material-icons-core*; después, los `import` que falten. Los que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

   <details>
   <summary><code>MainActivity.kt</code></summary>

```kotlin
// valora: valoraciones anónimas de un módulo
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            ValoraTheme {
                AppValora()
            }
        }
    }
}

// Las dos pantallas, cómo se pasa de una a otra y el ViewModel que comparten
@Composable
fun AppValora() {
    val navController = rememberNavController()
    val viewModel: ValoraViewModel = viewModel()
    NavHost(navController = navController, startDestination = "valorar") {
        composable("valorar") {
            PantallaValorar(viewModel = viewModel, onResumen = { navController.navigate("resumen") })
        }
        composable("resumen") {
            PantallaResumen(viewModel = viewModel, onVolver = { navController.popBackStack() })
        }
    }
}
```

   </details>

6. **El tema**, como en [A25, paso 5](../../UD2-aplicaciones-e-interfaces/actividades/A25-dialogos-y-material.md#paso-5--los-detalles-el-tema):
   - en `ui.theme/Color.kt`, añade al final:

     ```kotlin
     val Azul40 = Color(0xFF1F5FBF)
     val Azul90 = Color(0xFFD8E2FF)
     val Azul80 = Color(0xFFADC6FF)
     val Azul30 = Color(0xFF00458F)
     ```

   - en `ui.theme/Theme.kt`: en `DarkColorScheme`, cambia `primary = Purple80,` por `primary = Azul80,` y `primaryContainer = Azul30,`; en `LightColorScheme`, `primary = Purple40,` por `primary = Azul40,` y `primaryContainer = Azul90,`; y en `ValoraTheme`, `dynamicColor: Boolean = true` por `dynamicColor: Boolean = false`.
7. Pulsa ▶.

**Qué cambia y por qué.**

- **Por pantallas.** `MainActivity.kt` solo tiene la actividad y `AppValora`, que dice qué pantallas hay y cómo se pasa de una a otra. Cada pantalla, en su archivo, de arriba abajo con piezas con nombre: `PantallaValorar` → `Cabecera`, `FilaCategoria`, `CampoComentario`, `BotonGuardar`, `DialogoGuardar`; `PantallaResumen` → `Medias`.
- **Un solo ViewModel.** Si cada pantalla llamara a `viewModel()` dentro de su destino, cada una tendría el suyo, y el resumen no vería lo guardado. Por eso se crea en `AppValora` y se pasa como parámetro.
- **Quién decide qué.** El ViewModel guarda los datos y sabe guardar (`guardar` añade la nueva a la lista y deja la pantalla vacía); la pantalla decide lo que solo es de la pantalla: el error del comentario y si se ve el diálogo, en `rememberSaveable`, como en A23 y A25.
- **Guardar**, en orden: el botón solo se activa con `completa`; al pulsarlo, se valida el comentario; si no hay error, se abre el diálogo; y solo **Guardar** en el diálogo llama a `viewModel.guardar()`.
- **El resumen** no calcula en la pantalla: `media` y `mediaGlobal` están en `Valoracion.kt` y reciben listas. `mediaGlobal` hace la media de cada valoración con los pesos y después la media de todas: con los pesos a 1, es la media de las tres notas.
- **El tema.** Las piezas no dicen ningún color: los botones y la barra toman `primary` del tema. Al cambiar `Color.kt` y `Theme.kt`, cambia toda la app.
- Las valoraciones están en una lista del ViewModel, **en memoria**: sobreviven al giro, pero no a cerrar la app. La semana 8 las pasa a una base de datos.

**Comprueba que…**

- al abrir, la barra dice **valora** y, a la derecha, **Resumen**, y **Guardar** está desactivado; los botones son azules;
- con 4, 3 y 5 estrellas, **Guardar** se activa; con el comentario vacío, al pulsarlo sale «Escribe un comentario» y no se abre nada; con `escribe a ana@correo.es`, «Sin correos: la valoración es anónima»;
- con «Muy claras las clases», **Guardar** abre **¿Guardar la valoración?**; **Cancelar** lo cierra sin cambiar nada; **Guardar** lo cierra y deja las estrellas y el comentario vacíos;
- en **Resumen**, «Valoraciones: 1», «Docente: 4.0», «Materiales: 3.0», «Clases: 5.0» y «Global: 4.0»; la flecha vuelve a valorar;
- después de guardar 2, 3 y 3 con «Faltan ejemplos», el resumen dice «Valoraciones: 2», «Docente: 3.0», «Materiales: 3.0», «Clases: 4.0» y «Global: 3.3»;
- al girar el emulador en el resumen, sigue diciendo lo mismo; al cerrar la app (deslizándola fuera de las recientes) y volver a abrirla, vuelve a «Valoraciones: 0».

**Hazlo tú.** Haz que el diálogo diga qué se va a guardar: «Docente 4 · Materiales 3 · Clases 5».

<details>
<summary>Solución</summary>

`DialogoGuardar` recibe la valoración y la usa en su texto:

```kotlin
@Composable
fun DialogoGuardar(valoracion: Valoracion, onConfirmar: () -> Unit, onCancelar: () -> Unit) {
    AlertDialog(
        onDismissRequest = onCancelar,
        title = { Text("¿Guardar la valoración?") },
        text = { Text("Docente ${valoracion.docente} · Materiales ${valoracion.materiales} · Clases ${valoracion.clases}") },
        confirmButton = { TextButton(onClick = onConfirmar) { Text("Guardar") } },
        dismissButton = { TextButton(onClick = onCancelar) { Text("Cancelar") } }
    )
}
```

Y en `PantallaValorar` se le pasa la que se está haciendo: `DialogoGuardar(valoracion = uiState.nueva, onConfirmar = …, onCancelar = …)`. El diálogo no sabe de dónde sale la valoración: la recibe, como `Estrellas` recibe la nota.

</details>

## Semana 5 · El resumen en una tableta y compartirlo

**Qué se consigue.** El resumen tiene también la lista de valoraciones, con su comentario. En un móvil, las medias y la lista van una debajo de otra; en una tableta, una al lado de la otra. **Compartir** manda el resumen a otra app.

**Lo que hay que saber.**

- Es lo de las actividades [A26 · `tableta`](../../UD2-aplicaciones-e-interfaces/actividades/A26-tableta.md) y [A27 · `intents`](../../UD2-aplicaciones-e-interfaces/actividades/A27-intents.md).
- Una pantalla es de **tableta** si su lado más corto mide 600 dp o más: `LocalConfiguration.current.smallestScreenWidthDp >= 600`. No cambia al girar. Con un `if`, la misma pantalla se coloca en `Row` o en `Column`, y `Modifier.weight(1f)` reparte el ancho a partes iguales. Repasa [UD2, apartado 8](../../UD2-aplicaciones-e-interfaces/apuntes.md#8-pantallas-de-distintos-tamaños).
- Un **intent implícito** pide algo sin decir qué app lo hace: `ACTION_SEND` con un texto, y `Intent.createChooser` muestra el selector de apps. Repasa [UD2, apartado 11](../../UD2-aplicaciones-e-interfaces/apuntes.md#11-intents-abrir-otra-pantalla-y-otras-apps).
- La función `compartir` es la de la A27, tal cual. Necesita el contexto: `LocalContext.current`.

**Qué hay que hacer.**

1. **El intent.** Crea en `dam.valora` el archivo `Intents`, con `compartir`:

   <details>
   <summary><code>Intents.kt</code></summary>

```kotlin
// Intent implícito: pide compartir un texto, y Android muestra el selector de apps
fun compartir(context: Context, texto: String) {
    val intent = Intent(Intent.ACTION_SEND)
    intent.type = "text/plain"
    intent.putExtra(Intent.EXTRA_TEXT, texto)
    context.startActivity(Intent.createChooser(intent, "Compartir con"))
}
```

   </details>

2. **El texto.** Al final de `Valoracion.kt`, añade `textoResumen`:

   <details>
   <summary><code>textoResumen</code>, en <code>Valoracion.kt</code></summary>

```kotlin
// El resumen en una línea de texto, para compartirlo
fun textoResumen(valoraciones: List<Valoracion>, pesos: List<Int>): String =
    "valora: ${valoraciones.size} valoraciones" +
        " · Docente ${media(valoraciones.map { it.docente })}" +
        " · Materiales ${media(valoraciones.map { it.materiales })}" +
        " · Clases ${media(valoraciones.map { it.clases })}" +
        " · Global ${mediaGlobal(valoraciones, pesos)}"
```

   </details>

3. **La pantalla.** Sustituye `PantallaResumen.kt` por el del desplegable y añade los `import`:

   <details>
   <summary><code>PantallaResumen.kt</code></summary>

```kotlin
// La pantalla del resumen: la barra (volver y compartir), las medias y la lista de valoraciones.
// En un móvil, una debajo de otra; en una tableta, una al lado de la otra
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaResumen(viewModel: ValoraViewModel, onVolver: () -> Unit) {
    val valoraciones by viewModel.valoraciones.collectAsState()
    val context = LocalContext.current
    // Tableta: el lado más corto de la pantalla mide al menos 600 dp
    val tableta = LocalConfiguration.current.smallestScreenWidthDp >= 600
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Resumen") },
                navigationIcon = {
                    IconButton(onClick = onVolver) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                },
                actions = {
                    TextButton(onClick = { compartir(context, textoResumen(valoraciones, PESOS)) }) {
                        Text("Compartir")
                    }
                }
            )
        }
    ) { innerPadding ->
        if (tableta) {
            Row(modifier = Modifier.padding(innerPadding)) {
                Column(modifier = Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                    Medias(valoraciones = valoraciones, pesos = PESOS)
                }
                Column(modifier = Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                    ListaValoraciones(valoraciones = valoraciones)
                }
            }
        } else {
            Column(modifier = Modifier.padding(innerPadding).verticalScroll(rememberScrollState())) {
                Medias(valoraciones = valoraciones, pesos = PESOS)
                ListaValoraciones(valoraciones = valoraciones)
            }
        }
    }
}

// Cuántas valoraciones hay, la media de cada categoría y la global
@Composable
fun Medias(valoraciones: List<Valoracion>, pesos: List<Int>) {
    Card(modifier = Modifier.padding(8.dp).fillMaxWidth()) {
        Column(modifier = Modifier.padding(16.dp)) {
            Text("Valoraciones: ${valoraciones.size}")
            Text("${stringResource(R.string.docente)}: ${media(valoraciones.map { it.docente })}")
            Text("${stringResource(R.string.materiales)}: ${media(valoraciones.map { it.materiales })}")
            Text("${stringResource(R.string.clases)}: ${media(valoraciones.map { it.clases })}")
            Text("Global: ${mediaGlobal(valoraciones, pesos)}", style = MaterialTheme.typography.titleMedium)
        }
    }
}

// Una fila por valoración: sus tres notas y, debajo, su comentario. Sin ninguna, lo dice
@Composable
fun ListaValoraciones(valoraciones: List<Valoracion>) {
    Card(modifier = Modifier.padding(8.dp).fillMaxWidth()) {
        if (valoraciones.isEmpty()) {
            Text("Aún no hay valoraciones", modifier = Modifier.padding(16.dp))
        }
        for (valoracion in valoraciones) {
            ListItem(
                headlineContent = {
                    Text("Docente ${valoracion.docente} · Materiales ${valoracion.materiales} · Clases ${valoracion.clases}")
                },
                supportingContent = { Text(valoracion.comentario) }
            )
        }
    }
}
```

   </details>

4. Pulsa ▶ en el **Pixel 9**, guarda las dos valoraciones de la semana 4 y abre el resumen. Después, pulsa ▶ en la **Pixel Tablet** y repite.

**Qué cambia y por qué.**

- `PantallaResumen` decide **dónde** va cada pieza, y las piezas no saben si están en un móvil o en una tableta: `Medias` y `ListaValoraciones` son las mismas en los dos casos, como las `Caja` de la A26.
- Cada columna se desplaza con `verticalScroll`, para que todo se pueda ver aunque haya muchas valoraciones o se gire el móvil. La lista es un `for` con un `ListItem` por valoración, dentro de una `Card`.
- **Compartir** está en la barra, en `actions`: llama a `compartir` con el texto que prepara `textoResumen`. valora no sabe qué app lo recibirá; lo elige la persona en el selector.
- `textoResumen` está en `Valoracion.kt`, junto a `media` y `mediaGlobal`: es un cálculo, no una pieza de la pantalla.

**Comprueba que…**

- en el Pixel 9, sin valoraciones, el resumen dice «Valoraciones: 0», las medias «—» y, debajo, «Aún no hay valoraciones»;
- con las dos valoraciones, debajo de las medias salen «Docente 4 · Materiales 3 · Clases 5» con «Muy claras las clases» y «Docente 2 · Materiales 3 · Clases 3» con «Faltan ejemplos»;
- en la Pixel Tablet, las medias van a la izquierda y la lista a la derecha, también con la tableta girada;
- **Compartir** abre el selector de apps con el texto «valora: 2 valoraciones · Docente 3.0 · Materiales 3.0 · Clases 4.0 · Global 3.3».

**Hazlo tú.** Con una sola valoración, el texto compartido dice «1 valoraciones». Corrígelo para que diga «1 valoración». ¿En qué archivo va el cambio?

<details>
<summary>Solución</summary>

En `Valoracion.kt`, en `textoResumen`: el texto lo prepara esa función, y la pantalla solo lo manda. La primera línea queda así:

```kotlin
    "valora: ${valoraciones.size} ${if (valoraciones.size == 1) "valoración" else "valoraciones"}" +
```

`if` en Kotlin devuelve un valor, como `when`, y se puede meter en una plantilla de texto con `${…}`.

</details>

## Semana 6 · Repaso antes del P1

**Qué se consigue.** Saber explicar el código de valora de las semanas 1 a 5 sin mirarlo: qué archivo hace qué, el camino de un toque desde la estrella hasta el resumen y qué habría que tocar para cambiar algo. Es lo que pregunta el P1. valora no cambia.

**Lo que hay que saber.**

- La actividad de la semana, [A28 · `flutter`](../../UD2-aplicaciones-e-interfaces/actividades/A28-flutter.md), hace `estrellas` en Flutter y la compara pieza a pieza con la de Kotlin: componente, estado, redibujado. Las mismas ideas son las de valora, que sigue en Kotlin. Repasa [UD2, apartado 12](../../UD2-aplicaciones-e-interfaces/apuntes.md#12-flutter-la-misma-idea-en-dart).
- Las ideas que sostienen valora hasta aquí: el componente que recibe datos y avisa, el estado en un ViewModel, el flujo en un solo sentido, la navegación con un ViewModel compartido y la pantalla que se adapta. Repasa [UD2, apartado 2](../../UD2-aplicaciones-e-interfaces/apuntes.md#2-componentes-reciben-datos-y-avisan) y [apartado 5](../../UD2-aplicaciones-e-interfaces/apuntes.md#5-el-viewmodel-el-estado-fuera-de-la-actividad).

**Qué hay que hacer.**

1. **El mapa de archivos.** Sin mirar el código, escribe qué hace cada archivo de `dam.valora`. Después compáralo con esta tabla:

   | Archivo | Qué hace |
   |---|---|
   | `MainActivity.kt` | La actividad y `AppValora`: las dos pantallas, cómo se pasa de una a otra y el ViewModel que comparten |
   | `PantallaValorar.kt` | La pantalla de valorar: cabecera, tres `FilaCategoria`, el comentario, Guardar y el diálogo |
   | `PantallaResumen.kt` | La pantalla del resumen: las medias y la lista; en tableta, en dos columnas; Compartir |
   | `ValoraViewModel.kt` | El estado: la valoración nueva y las guardadas; cambiar cada dato y guardar |
   | `Valoracion.kt` | La valoración y los cálculos: `completa`, `media`, `mediaGlobal`, `textoResumen` |
   | `Estrellas.kt`, `Comentario.kt` | Los componentes: las cinco estrellas; el campo del comentario y su validación |
   | `Intents.kt` | Compartir un texto con otra app |

2. **El camino de un toque.** Sigue en el código lo que pasa al tocar la cuarta estrella de Docente, y escríbelo en orden. Después compáralo:

   ```
   toque en la 4ª estrella ──► Estrellas: onChanged(4) ──► FilaCategoria lo pasa tal cual
       ──► viewModel.cambiarDocente(4) ──► _uiState.update { … docente = 4 … }
       ──► collectAsState() avisa a PantallaValorar ──► se vuelve a dibujar ──► ★★★★☆
   ```

3. **El camino de guardar.** Igual, desde **Guardar** hasta que el resumen dice «Valoraciones: 1»: `BotonGuardar` → `validarComentario` → `preguntando = true` → `DialogoGuardar` → `viewModel.guardar()` → `_valoraciones` → `collectAsState()` en `PantallaResumen` → `Medias`.
4. **Qué habría que tocar.** Contesta, diciendo archivo y función:
   - para que las estrellas sean más grandes;
   - para que el resumen diga también cuántas valoraciones tienen un 5 en Docente;
   - para que el comentario admita 500 caracteres.

**Comprueba que…**

- tu mapa de archivos dice lo mismo que la tabla, con otras palabras;
- los dos caminos tienen los mismos pasos y en el mismo orden;
- tus respuestas del punto 4 coinciden con estas: `fontSize = 40.sp` en `Estrellas`; una línea más en `Medias`, con `valoraciones.count { it.docente == 5 }`; y el `280` de `CampoComentario` (las dos veces).

**Hazlo tú.** Di qué habría que tocar para añadir una cuarta categoría, **Exámenes**, sin escribir el código.

<details>
<summary>Solución</summary>

- `Valoracion.kt`: el campo `examenes` en `Valoracion`, y tenerlo en cuenta en `completa`, en `mediaGlobal` (con un cuarto peso) y en `textoResumen`.
- `ValoraViewModel.kt`: `cambiarExamenes`, como las otras tres.
- `strings.xml`: el texto `examenes`.
- `PantallaValorar.kt`: una cuarta `FilaCategoria`. `FilaCategoria` y `Estrellas` no cambian: por eso son piezas.
- `PantallaResumen.kt`: una línea más en `Medias` y en la fila de `ListaValoraciones`.

</details>

## Semana 8 · Las valoraciones en Room y los pesos en DataStore

**Qué se consigue.** Las valoraciones se guardan en una base de datos Room, y siguen ahí al cerrar la app. El resumen tiene los **pesos** de cada categoría, de 1 a 5, guardados en DataStore, y la media global los tiene en cuenta.

**Lo que hay que saber.**

- Es lo de las actividades [A31 · `almacen`](../../UD3-persistencia-y-servicios/actividades/A31-almacen.md) y [A32 · `ajustes`](../../UD3-persistencia-y-servicios/actividades/A32-ajustes.md).
- **Room**, como en A31: la **entidad** es la tabla (`@Entity`, con su `@PrimaryKey`), el **DAO** dice qué se puede hacer con ella (`@Insert`, `@Query`) y la **base de datos** une las dos y se abre una sola vez. Una consulta que devuelve un `Flow` avisa sola cada vez que cambia la tabla. Repasa [UD3, apartado 2](../../UD3-persistencia-y-servicios/apuntes.md#2-una-base-de-datos-en-el-móvil-room).
- **DataStore**, como en A32: pares de clave y valor en un archivo del móvil. `leerPeso` devuelve un `Flow` con el peso, y `guardarPeso` es `suspend`. Repasa [UD3, apartado 3](../../UD3-persistencia-y-servicios/apuntes.md#3-preferencias-datastore).
- Guardar en la base de datos o en DataStore **tarda**: se hace en una corrutina (`viewModelScope.launch` en el ViewModel; `rememberCoroutineScope()` en una pantalla), nunca en el hilo que dibuja. Repasa [UD3, apartado 4](../../UD3-persistencia-y-servicios/apuntes.md#4-lo-que-tarda-asincronía).
- **El plugin KSP** se escribe a mano, como en [A31, paso 3](../../UD3-persistencia-y-servicios/actividades/A31-almacen.md#paso-3--la-pieza-la-entidad-el-dao-y-la-base-de-datos). **Las bibliotecas** (las tres de Room y la de DataStore) se añaden con *File > Project Structure > Dependencies*, como en A31 y A32.

**Qué hay que hacer.**

1. **El plugin KSP**, como en A31: en `gradle/libs.versions.toml`, al final de `[versions]`, `ksp = "2.3.4"`, y al final de `[plugins]`:

   ```toml
   ksp = { id = "com.google.devtools.ksp", version.ref = "ksp" }
   ```

   En el `build.gradle.kts` de la raíz (*Project: valora*), dentro de `plugins { }`, al final, `alias(libs.plugins.ksp) apply false`; y en `app/build.gradle.kts` (*Module :app*), al final de `plugins { }`, `alias(libs.plugins.ksp)`. Pulsa **Sync Now**.
2. **Las bibliotecas.** En *File > Project Structure… > Dependencies*, módulo **app**, **+** > **Library Dependency**:
   - `androidx.room:room-runtime` y `androidx.room:room-ktx`, en la versión **2.8.4**;
   - `androidx.room:room-compiler`, en la **2.8.4** y, en *Configuration*, **ksp**;
   - `androidx.datastore:datastore-preferences`, en la **1.2.1**.

   Pulsa **OK** en *Project Structure*.
3. **La entidad.** En `Valoracion.kt`, sustituye `Valoracion` por la del desplegable y borra la línea de `PESOS`: los pesos pasan a DataStore.

   <details>
   <summary><code>Valoracion</code>, en <code>Valoracion.kt</code></summary>

```kotlin
// Una valoración: una nota de 1 a 5 para cada categoría (0, mientras no se ha elegido) y un comentario.
// Es también la entidad de Room: la tabla «valoraciones», una fila por valoración
@Entity(tableName = "valoraciones")
data class Valoracion(
    val docente: Int,
    val materiales: Int,
    val clases: Int,
    val comentario: String = "",
    @PrimaryKey(autoGenerate = true) val id: Int = 0 // el id lo pone la base de datos
)
```

   </details>

4. **La base de datos y los pesos.** Crea en `dam.valora` los archivos `ValoraBd`, `Ajustes` y `FilaPeso`. `FilaPeso` es el de la A32, tal cual.

   <details>
   <summary><code>ValoraBd.kt</code></summary>

```kotlin
// El DAO: las operaciones con la tabla «valoraciones»
@Dao
interface ValoracionDao {
    @Insert
    suspend fun insertar(valoracion: Valoracion)

    // Un Flow: avisa con la lista nueva cada vez que cambia la tabla
    @Query("SELECT * FROM valoraciones ORDER BY id")
    fun todas(): Flow<List<Valoracion>>
}

// La base de datos: el archivo valora.db, con una sola instancia para toda la app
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
   <summary><code>Ajustes.kt</code></summary>

```kotlin
// Las preferencias de la app: pares clave y valor, en el archivo «ajustes» del móvil
private val Context.ajustes by preferencesDataStore(name = "ajustes")

// El peso de una categoría («docente», «materiales» o «clases»), como Flow: avisa cada vez que cambia.
// 1 si todavía no hay ninguno
fun leerPeso(context: Context, clave: String): Flow<Int> =
    context.ajustes.data.map { it[intPreferencesKey(clave)] ?: 1 }

// Guarda el peso de una categoría
suspend fun guardarPeso(context: Context, clave: String, peso: Int) {
    context.ajustes.edit { it[intPreferencesKey(clave)] = peso }
}
```

   </details>

   <details>
   <summary><code>FilaPeso.kt</code></summary>

```kotlin
// Una fila «− Peso: 3 +»: muestra el peso que recibe y avisa con onChanged (de 1 a 5)
@Composable
fun FilaPeso(peso: Int, onChanged: (Int) -> Unit) {
    Row(verticalAlignment = Alignment.CenterVertically) {
        TextButton(enabled = peso > 1, onClick = { onChanged(peso - 1) }) { Text("−") }
        Text("Peso: $peso")
        TextButton(enabled = peso < 5, onClick = { onChanged(peso + 1) }) { Text("+") }
    }
}
```

   </details>

5. **El ViewModel.** Sustituye `ValoraViewModel.kt`: las valoraciones salen ahora de la base de datos.

   <details>
   <summary><code>ValoraViewModel.kt</code></summary>

```kotlin
// El estado de la pantalla de valorar: la valoración que se está haciendo
data class ValoraUiState(val nueva: Valoracion = Valoracion(0, 0, 0))

// El estado de las dos pantallas: la valoración nueva y las guardadas, que salen de la base de datos.
// Es un AndroidViewModel: abrir la base de datos necesita la aplicación
class ValoraViewModel(application: Application) : AndroidViewModel(application) {
    private val dao = ValoraBd.obtener(application).valoracionDao()

    private val _uiState = MutableStateFlow(ValoraUiState())
    val uiState: StateFlow<ValoraUiState> = _uiState.asStateFlow()

    // Las valoraciones guardadas, como estado para la pantalla: cambian solas cuando cambia la tabla
    val valoraciones: StateFlow<List<Valoracion>> = dao.todas()
        .stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), emptyList())

    // Cada función cambia un dato: copia la valoración con ese dato cambiado
    fun cambiarDocente(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(docente = nota)) }
    }

    fun cambiarMateriales(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(materiales = nota)) }
    }

    fun cambiarClases(nota: Int) {
        _uiState.update { it.copy(nueva = it.nueva.copy(clases = nota)) }
    }

    fun cambiarComentario(texto: String) {
        _uiState.update { it.copy(nueva = it.nueva.copy(comentario = texto)) }
    }

    // Guarda la valoración nueva en una corrutina (la base de datos no se usa desde el hilo principal)
    // y deja la pantalla vacía para la siguiente persona
    fun guardar() {
        val nueva = _uiState.value.nueva
        viewModelScope.launch { dao.insertar(nueva) }
        _uiState.update { ValoraUiState() }
    }
}
```

   </details>

6. **El resumen.** Sustituye `PantallaResumen.kt`: lee los pesos, los guarda al cambiarlos y tiene una pieza más, `Pesos`.

   <details>
   <summary><code>PantallaResumen.kt</code></summary>

```kotlin
// La pantalla del resumen: la barra (volver y compartir), las medias, los pesos y la lista de valoraciones.
// En un móvil, una debajo de otra; en una tableta, la lista a la derecha.
// Los pesos se leen de DataStore y se guardan en DataStore
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaResumen(viewModel: ValoraViewModel, onVolver: () -> Unit) {
    val valoraciones by viewModel.valoraciones.collectAsState()
    val context = LocalContext.current
    val alcance = rememberCoroutineScope()
    val pesoDocente by remember { leerPeso(context, "docente") }.collectAsState(initial = 1)
    val pesoMateriales by remember { leerPeso(context, "materiales") }.collectAsState(initial = 1)
    val pesoClases by remember { leerPeso(context, "clases") }.collectAsState(initial = 1)
    val pesos = listOf(pesoDocente, pesoMateriales, pesoClases)
    // Guarda el peso nuevo de una categoría: al cambiar en DataStore, la pantalla se vuelve a dibujar
    fun cambiarPeso(clave: String, peso: Int) {
        alcance.launch { guardarPeso(context, clave, peso) }
    }
    // Tableta: el lado más corto de la pantalla mide al menos 600 dp
    val tableta = LocalConfiguration.current.smallestScreenWidthDp >= 600
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Resumen") },
                navigationIcon = {
                    IconButton(onClick = onVolver) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                },
                actions = {
                    TextButton(onClick = { compartir(context, textoResumen(valoraciones, pesos)) }) {
                        Text("Compartir")
                    }
                }
            )
        }
    ) { innerPadding ->
        if (tableta) {
            Row(modifier = Modifier.padding(innerPadding)) {
                Column(modifier = Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                    Medias(valoraciones = valoraciones, pesos = pesos)
                    Pesos(pesos = pesos, onCambiar = ::cambiarPeso)
                }
                Column(modifier = Modifier.weight(1f).verticalScroll(rememberScrollState())) {
                    ListaValoraciones(valoraciones = valoraciones)
                }
            }
        } else {
            Column(modifier = Modifier.padding(innerPadding).verticalScroll(rememberScrollState())) {
                Medias(valoraciones = valoraciones, pesos = pesos)
                Pesos(pesos = pesos, onCambiar = ::cambiarPeso)
                ListaValoraciones(valoraciones = valoraciones)
            }
        }
    }
}

// Cuántas valoraciones hay, la media de cada categoría y la global
@Composable
fun Medias(valoraciones: List<Valoracion>, pesos: List<Int>) {
    Card(modifier = Modifier.padding(8.dp).fillMaxWidth()) {
        Column(modifier = Modifier.padding(16.dp)) {
            Text("Valoraciones: ${valoraciones.size}")
            Text("${stringResource(R.string.docente)}: ${media(valoraciones.map { it.docente })}")
            Text("${stringResource(R.string.materiales)}: ${media(valoraciones.map { it.materiales })}")
            Text("${stringResource(R.string.clases)}: ${media(valoraciones.map { it.clases })}")
            Text("Global: ${mediaGlobal(valoraciones, pesos)}", style = MaterialTheme.typography.titleMedium)
        }
    }
}

// Los pesos de las tres categorías: cada uno con su fila «− Peso: 1 +»; avisa con la clave y el peso nuevo
@Composable
fun Pesos(pesos: List<Int>, onCambiar: (String, Int) -> Unit) {
    Card(modifier = Modifier.padding(8.dp).fillMaxWidth()) {
        Column(modifier = Modifier.padding(horizontal = 16.dp)) {
            FilaPesoCategoria(stringResource(R.string.docente), pesos[0]) { onCambiar("docente", it) }
            FilaPesoCategoria(stringResource(R.string.materiales), pesos[1]) { onCambiar("materiales", it) }
            FilaPesoCategoria(stringResource(R.string.clases), pesos[2]) { onCambiar("clases", it) }
        }
    }
}

// Una categoría con su peso: el nombre a la izquierda y la fila del peso a la derecha
@Composable
fun FilaPesoCategoria(nombre: String, peso: Int, onChanged: (Int) -> Unit) {
    Row(verticalAlignment = Alignment.CenterVertically) {
        Text(nombre, modifier = Modifier.weight(1f))
        FilaPeso(peso = peso, onChanged = onChanged)
    }
}

// Una fila por valoración: sus tres notas y, debajo, su comentario. Sin ninguna, lo dice
@Composable
fun ListaValoraciones(valoraciones: List<Valoracion>) {
    Card(modifier = Modifier.padding(8.dp).fillMaxWidth()) {
        if (valoraciones.isEmpty()) {
            Text("Aún no hay valoraciones", modifier = Modifier.padding(16.dp))
        }
        for (valoracion in valoraciones) {
            ListItem(
                headlineContent = {
                    Text("Docente ${valoracion.docente} · Materiales ${valoracion.materiales} · Clases ${valoracion.clases}")
                },
                supportingContent = { Text(valoracion.comentario) }
            )
        }
    }
}
```

   </details>

7. Pulsa ▶.

**Qué cambia y por qué.**

- **La misma clase, dos usos.** `Valoracion` sigue siendo los datos de una valoración, y además es la tabla: `@Entity` y un `id` que pone la base de datos. Va al final y con valor por defecto, así que `Valoracion(0, 0, 0)` y `copy(docente = …)` siguen como estaban.
- **El ViewModel ya no guarda la lista.** `valoraciones` es lo que dice la base de datos: `dao.todas()` avisa con la lista nueva cada vez que se inserta una fila, y `stateIn` la convierte en un `StateFlow` que la pantalla lee con `collectAsState()`, igual que antes. `PantallaResumen` y `Medias` leen igual que en la semana 5.
- **`AndroidViewModel`**: abrir la base de datos necesita la aplicación, y este ViewModel la recibe. `viewModel()`, en `AppValora`, sabe crearlo: `MainActivity.kt` no cambia.
- **`guardar`** inserta en una corrutina y deja la pantalla vacía en el momento, sin esperar a la base de datos.
- **Los pesos son de la pantalla del resumen**, como el peso de la A32: se leen con `remember { leerPeso(…) }.collectAsState(initial = 1)` (el `remember`, para no abrir otro `Flow` en cada redibujado) y se guardan con `cambiarPeso`. Al guardar uno, DataStore avisa y el resumen se vuelve a dibujar con la media global nueva.
- **Las piezas no saben dónde se guarda nada.** `Pesos` avisa con la clave y el peso nuevo; `FilaPeso`, con el número. Quien guarda es `PantallaResumen`.

**Comprueba que…**

- con 4, 3, 5 y «Muy claras las clases», y 2, 3, 3 y «Faltan ejemplos», el resumen dice «Valoraciones: 2» y «Global: 3.3», con los tres pesos en 1;
- al cerrar la app (deslizándola fuera de las recientes) y volver a abrirla, el resumen sigue diciendo «Valoraciones: 2», con las dos filas;
- con el peso de Docente en 3 (dos veces **+**), «Global: 3.2»; al cerrar y volver a abrir, sigue en 3 y en 3.2;
- con un peso en 5, **+** está desactivado; en 1, **−**.

**Hazlo tú.** Añade un botón **Borrar** en la barra del resumen que borre todas las valoraciones, con una operación nueva del DAO, `borrarTodas`.

<details>
<summary>Solución</summary>

En `ValoracionDao`, una operación más; Room escribe su código, como el de las otras dos:

```kotlin
    @Query("DELETE FROM valoraciones")
    suspend fun borrarTodas()
```

En `ValoraViewModel`, quien la llama, en una corrutina:

```kotlin
    fun borrarTodas() {
        viewModelScope.launch { dao.borrarTodas() }
    }
```

Y en `PantallaResumen`, en `actions`, delante de **Compartir**:

```kotlin
                    TextButton(onClick = { viewModel.borrarTodas() }) { Text("Borrar") }
```

El resumen se vacía solo: la tabla cambia, `todas()` avisa y la pantalla se vuelve a dibujar.

</details>

## Semana 9 · Las publicadas, agitar y el centro en un mapa

**Qué se consigue.** El resumen muestra las valoraciones **publicadas** de cada evaluación, descargadas de Internet, y se recargan con **Recargar** o al agitar el móvil. Una pantalla nueva, **Centro**, comprueba con la ubicación si se está en el centro y lo muestra en un mapa: solo desde el centro se puede guardar.

**Lo que hay que saber.**

- Es lo de las actividades [A33 · `descarga`](../../UD3-persistencia-y-servicios/actividades/A33-descarga.md), [A34 · `sensores`](../../UD3-persistencia-y-servicios/actividades/A34-sensores.md) y [A35 · `ubicacion`](../../UD3-persistencia-y-servicios/actividades/A35-ubicacion.md).
- **Descargar**, como en A33: una interfaz de Retrofit con una función por petición, un `data class` con la forma del JSON y tres estados, `Cargando`, `Error` y `Datos`. Las publicadas de valora están en `valora1.json`, `valora2.json` y `valora3.json`; la 3ª evaluación aún no está publicada, así que da `404`. Repasa [UD3, apartado 5](../../UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json).
- **Agitar**, como en A34: `AlAgitar` escucha el acelerómetro mientras se muestra y avisa con `onSacudida`. En el emulador se agita con la orden de `adb` de la A34. Repasa [UD3, apartado 7](../../UD3-persistencia-y-servicios/apuntes.md#7-sensores).
- **La ubicación**, como en A35: el permiso se pide al usarlo, con un lanzador; `pedirPosicion` responde más tarde, y `kmAlCentro` calcula la distancia. La posición solo se usa para calcular la distancia: no se guarda, y la valoración sigue siendo anónima. El mapa es el `MapaOsm` de la A35. Repasa [UD3, apartado 6](../../UD3-persistencia-y-servicios/apuntes.md#6-permisos), [apartado 8](../../UD3-persistencia-y-servicios/apuntes.md#8-la-ubicación) y [apartado 10](../../UD3-persistencia-y-servicios/apuntes.md#10-mapas-de-openstreetmap-con-osmdroid).
- Los permisos se escriben en el manifiesto, como en A33 y A35; las bibliotecas, con *File > Project Structure > Dependencies*.

**Qué hay que hacer.**

1. **Los permisos.** En `app/src/main/AndroidManifest.xml`, debajo de `<manifest …>`:

   ```xml
       <uses-permission android:name="android.permission.INTERNET" />
       <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
       <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
   ```

2. **Las bibliotecas.** En *File > Project Structure… > Dependencies*, módulo **app**, **+** > **Library Dependency**: `com.squareup.retrofit2:retrofit` y `com.squareup.retrofit2:converter-gson` en la **3.0.0**, `com.google.android.gms:play-services-location` en la **21.2.0** y `org.osmdroid:osmdroid-android` en la **6.1.20**. Pulsa **OK**.
3. **Las publicadas.** Crea en `dam.valora` los archivos `Descarga`, `Publicadas` y `Sacudidas`. `Sacudidas` es el de la A34, tal cual.

   <details>
   <summary><code>Descarga.kt</code></summary>

```kotlin
// Una valoración publicada, como viene en el JSON: { "id": 1, "nota": 4 }
data class ValoracionPublicada(val id: Int, val nota: Int)

// La interfaz: cada función es una petición. Retrofit escribe el código que la hace
interface ServicioValora {
    // GET a URL_BASE + "valora1.json", "valora2.json"…
    @GET("valora{evaluacion}.json")
    suspend fun evaluacion(@Path("evaluacion") evaluacion: Int): List<ValoracionPublicada>
}

// Dónde están publicadas las valoraciones, un archivo por evaluación (termina en /)
private const val URL_BASE =
    "https://mrpiay.github.io/FPDAM/PMDM/1a-evaluacion/proyectos/valora/publicadas/"

// Un solo objeto Retrofit para toda la app, con el conversor que pasa el JSON a objetos
private val servicio: ServicioValora = Retrofit.Builder()
    .baseUrl(URL_BASE)
    .addConverterFactory(GsonConverterFactory.create())
    .build()
    .create(ServicioValora::class.java)

// Las notas de una evaluación. Si falla, lanza HttpException (404…) o IOException (sin conexión)
suspend fun descargarNotas(evaluacion: Int): List<Int> =
    servicio.evaluacion(evaluacion).map { it.nota }
```

   </details>

   <details>
   <summary><code>Publicadas.kt</code></summary>

```kotlin
// Los tres estados de una descarga
sealed interface Estado {
    data object Cargando : Estado
    data class Error(val mensaje: String) : Estado
    data class Datos(val notas: List<Int>) : Estado
}

// Descarga y convierte el resultado en un estado: los datos o el error
suspend fun cargar(evaluacion: Int): Estado =
    try {
        Estado.Datos(descargarNotas(evaluacion))
    } catch (e: HttpException) {
        Estado.Error("código ${e.code()}")
    } catch (e: IOException) {
        Estado.Error("sin conexión")
    }

// Las valoraciones publicadas de las tres evaluaciones; se recargan con Recargar o al agitar el móvil
@Composable
fun Publicadas() {
    var recargas by rememberSaveable { mutableIntStateOf(0) }
    AlAgitar(onSacudida = { recargas++ })
    Card(modifier = Modifier.padding(8.dp).fillMaxWidth()) {
        Column(modifier = Modifier.padding(horizontal = 16.dp)) {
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

// Una evaluación: se descarga al mostrarse y cada vez que cambia recargas
@Composable
fun LineaPublicada(evaluacion: Int, recargas: Int) {
    // remember(recargas): en cada recarga, el estado vuelve a empezar en Cargando
    var estado by remember(recargas) { mutableStateOf<Estado>(Estado.Cargando) }
    LaunchedEffect(recargas) {
        estado = cargar(evaluacion)
    }
    Text("${evaluacion}ª evaluación: ${textoEstado(estado)}")
}

// Lo que se dice según el estado
fun textoEstado(estado: Estado): String = when (estado) {
    Estado.Cargando -> "cargando…"
    is Estado.Error -> "error (${estado.mensaje})"
    is Estado.Datos -> "${estado.notas.size} valoraciones, media ${media(estado.notas)}"
}
```

   </details>

   <details>
   <summary><code>Sacudidas.kt</code></summary>

```kotlin
// Cuántas gravedades tiene que medir el acelerómetro para contar como sacudida
private const val UMBRAL = 2.7f

// ¿Es una sacudida? El módulo de la aceleración, en gravedades: en reposo vale 1
fun esSacudida(x: Float, y: Float, z: Float): Boolean =
    sqrt(x * x + y * y + z * z) / SensorManager.GRAVITY_EARTH > UMBRAL

// Escucha el acelerómetro mientras se muestra y avisa con onSacudida (como mucho, una por segundo)
@Composable
fun AlAgitar(onSacudida: () -> Unit) {
    val context = LocalContext.current
    val accion by rememberUpdatedState(onSacudida) // siempre la última versión de la acción
    // DisposableEffect: registra el sensor al mostrarse y lo quita al salir (onDispose)
    DisposableEffect(Unit) {
        val gestor = context.getSystemService(Context.SENSOR_SERVICE) as SensorManager
        val acelerometro = gestor.getDefaultSensor(Sensor.TYPE_ACCELEROMETER)
        var ultima = 0L
        val oyente = object : SensorEventListener {
            override fun onSensorChanged(event: SensorEvent) {
                val (x, y, z) = event.values
                val ahora = System.currentTimeMillis()
                if (esSacudida(x, y, z) && ahora - ultima > 1000) {
                    ultima = ahora
                    accion()
                }
            }

            override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) {}
        }
        // Si el móvil no tiene acelerómetro, no se registra nada
        if (acelerometro != null) {
            gestor.registerListener(oyente, acelerometro, SensorManager.SENSOR_DELAY_UI)
        }
        onDispose { gestor.unregisterListener(oyente) }
    }
}
```

   </details>

4. **Las publicadas en el resumen.** En `PantallaResumen.kt`, añade `Publicadas()` debajo de `Pesos(…)`, en las dos ramas del `if`: en la tableta, en la columna de la izquierda.
5. **El centro.** Crea en `dam.valora` los archivos `Ubicacion`, `Mapa` y `PantallaCentro`. Si `Manifest` ofrece varias, elige `android.Manifest`; si `Location`, `android.location.Location`.

   <details>
   <summary><code>Ubicacion.kt</code></summary>

```kotlin
// El punto fijo que hace de centro educativo: la plaza del Obradoiro, en Santiago de Compostela
const val CENTRO_LATITUD = 42.8806
const val CENTRO_LONGITUD = -8.5446

// Los dos permisos de ubicación: la persona elige si da la precisa o solo la aproximada
val PERMISOS_UBICACION = arrayOf(
    Manifest.permission.ACCESS_FINE_LOCATION,
    Manifest.permission.ACCESS_COARSE_LOCATION
)

// ¿Hay permiso de ubicación? Basta con la aproximada
fun tienePermisoUbicacion(context: Context): Boolean = ContextCompat.checkSelfPermission(
    context, Manifest.permission.ACCESS_COARSE_LOCATION
) == PackageManager.PERMISSION_GRANTED

// Distancia en kilómetros desde un punto hasta el centro
fun kmAlCentro(latitud: Double, longitud: Double): Float {
    val resultado = FloatArray(1)
    Location.distanceBetween(latitud, longitud, CENTRO_LATITUD, CENTRO_LONGITUD, resultado)
    return resultado[0] / 1000
}

// Pide la posición actual y avisa con ella (null si no se sabe). Hace falta el permiso: @SuppressLint
@SuppressLint("MissingPermission")
fun pedirPosicion(context: Context, alRecibir: (Location?) -> Unit) {
    LocationServices.getFusedLocationProviderClient(context)
        .getCurrentLocation(Priority.PRIORITY_HIGH_ACCURACY, null)
        .addOnSuccessListener { alRecibir(it) }
        .addOnFailureListener { alRecibir(null) }
}
```

   </details>

   <details>
   <summary><code>Mapa.kt</code></summary>

```kotlin
// Un mapa de OpenStreetMap centrado en una posición, con un marcador en ella que dice «Centro»
@Composable
fun MapaOsm(latitud: Double, longitud: Double, modifier: Modifier = Modifier) {
    AndroidView(
        // clipToBounds: el mapa no se dibuja fuera de su sitio, encima de lo que hay arriba
        modifier = modifier.clipToBounds(),
        // factory: crea la vista del mapa una vez
        factory = { context ->
            // OpenStreetMap pide que cada app se identifique al descargar los mapas
            Configuration.getInstance().userAgentValue = context.packageName
            MapView(context).apply {
                setMultiTouchControls(true) // acercar y alejar con dos dedos
                controller.setZoom(15.0)
            }
        },
        // update: cada vez que cambia la posición, mueve el mapa y el marcador
        update = { mapa ->
            val punto = GeoPoint(latitud, longitud)
            val marcador = Marker(mapa)
            marcador.position = punto
            marcador.title = "Centro"
            mapa.overlays.clear()
            mapa.overlays.add(marcador)
            mapa.controller.setCenter(punto)
        },
        // onRelease: al quitar el mapa de la pantalla, se liberan sus recursos
        onRelease = { mapa -> mapa.onDetach() }
    )
}
```

   </details>

   <details>
   <summary><code>PantallaCentro.kt</code></summary>

```kotlin
// La pantalla del centro: la barra con la flecha de volver, el botón que comprueba si se está
// en el centro y, debajo, el mapa con el centro marcado
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaCentro(viewModel: ValoraViewModel, onVolver: () -> Unit) {
    val uiState by viewModel.uiState.collectAsState()
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Centro") },
                navigationIcon = {
                    IconButton(onClick = onVolver) {
                        Icon(Icons.AutoMirrored.Filled.ArrowBack, contentDescription = "Volver")
                    }
                }
            )
        }
    ) { innerPadding ->
        Column(modifier = Modifier.padding(innerPadding)) {
            ComprobarCentro(enCentro = uiState.enCentro, onComprobado = viewModel::cambiarEnCentro)
            MapaOsm(CENTRO_LATITUD, CENTRO_LONGITUD, Modifier.fillMaxSize())
        }
    }
}

// El botón que comprueba si se está en el centro (a 1 km o menos) y avisa con onComprobado.
// enCentro es lo último que se comprobó. La posición solo se usa aquí, para calcular la distancia: no se guarda
@Composable
fun ComprobarCentro(enCentro: Boolean, onComprobado: (Boolean) -> Unit) {
    val context = LocalContext.current
    var texto by rememberSaveable {
        mutableStateOf(if (enCentro) "Estás en el centro: ya puedes guardar" else "Solo se puede valorar desde el centro")
    }

    // Con el permiso concedido: se pide la posición y se calcula la distancia al centro
    fun medir() {
        texto = "Buscando…"
        pedirPosicion(context) { posicion ->
            if (posicion == null) {
                texto = "No se sabe dónde estás"
                onComprobado(false)
            } else {
                val km = kmAlCentro(posicion.latitude, posicion.longitude)
                val distancia = String.format(Locale.ROOT, "%.1f", km)
                texto = if (km <= 1) "Estás en el centro: ya puedes guardar" else "Estás a $distancia km del centro"
                onComprobado(km <= 1)
            }
        }
    }

    // El lanzador muestra el diálogo del permiso y recibe la respuesta
    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestMultiplePermissions()
    ) { respuesta ->
        if (respuesta.values.any { it }) {
            medir()
        } else {
            texto = "Sin permiso de ubicación no se puede valorar"
            onComprobado(false)
        }
    }

    Column(modifier = Modifier.padding(16.dp)) {
        Button(onClick = {
            if (tienePermisoUbicacion(context)) medir() else pedirPermiso.launch(PERMISOS_UBICACION)
        }) {
            Text("Comprobar la ubicación")
        }
        Text(texto)
    }
}
```

   </details>

6. **El estado.** En `ValoraViewModel.kt`, sustituye `ValoraUiState` y `guardar`, y añade `cambiarEnCentro`:

   <details>
   <summary><code>ValoraUiState</code>, <code>cambiarEnCentro</code> y <code>guardar</code></summary>

```kotlin
// El estado de la pantalla de valorar: la valoración que se está haciendo y si se está en el centro
data class ValoraUiState(
    val nueva: Valoracion = Valoracion(0, 0, 0),
    val enCentro: Boolean = false
)

// … dentro de ValoraViewModel:

    fun cambiarEnCentro(enCentro: Boolean) {
        _uiState.update { it.copy(enCentro = enCentro) }
    }

    // Guarda la valoración nueva en una corrutina (la base de datos no se usa desde el hilo principal)
    // y deja las notas vacías para la siguiente persona
    fun guardar() {
        val nueva = _uiState.value.nueva
        viewModelScope.launch { dao.insertar(nueva) }
        _uiState.update { it.copy(nueva = Valoracion(0, 0, 0)) }
    }
```

   </details>

7. **La pantalla de valorar.** Sustituye `PantallaValorar` por la del desplegable: recibe `onCentro`, tiene la acción **Centro** y solo deja guardar desde el centro.

   <details>
   <summary><code>PantallaValorar</code>, en <code>PantallaValorar.kt</code></summary>

```kotlin
// La pantalla de valorar, de arriba abajo: la barra, la cabecera, las tres categorías,
// el comentario y Guardar, que solo se activa con las tres notas y desde el centro. Encima, cuando toca, el diálogo que pregunta antes de guardar
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaValorar(viewModel: ValoraViewModel, onResumen: () -> Unit, onCentro: () -> Unit) {
    val uiState by viewModel.uiState.collectAsState()
    var error by rememberSaveable { mutableStateOf<String?>(null) } // el error del comentario, o null
    var preguntando by rememberSaveable { mutableStateOf(false) } // ¿se ve el diálogo?
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("valora") },
                actions = {
                    TextButton(onClick = onCentro) { Text("Centro") }
                    TextButton(onClick = onResumen) { Text("Resumen") }
                }
            )
        }
    ) { innerPadding ->
        Column(
            modifier = Modifier
                .padding(innerPadding)
                .padding(16.dp)
                .verticalScroll(rememberScrollState())
        ) {
            Cabecera()
            FilaCategoria(stringResource(R.string.docente), uiState.nueva.docente, viewModel::cambiarDocente)
            FilaCategoria(stringResource(R.string.materiales), uiState.nueva.materiales, viewModel::cambiarMateriales)
            FilaCategoria(stringResource(R.string.clases), uiState.nueva.clases, viewModel::cambiarClases)
            CampoComentario(
                texto = uiState.nueva.comentario,
                error = error,
                onTextoChange = viewModel::cambiarComentario
            )
            BotonGuardar(activo = completa(uiState.nueva) && uiState.enCentro, onGuardar = {
                error = validarComentario(uiState.nueva.comentario)
                if (error == null) preguntando = true
            })
            if (!uiState.enCentro) {
                Text("Para guardar, comprueba en Centro que estás allí")
            }
        }
    }
    if (preguntando) {
        DialogoGuardar(
            onConfirmar = {
                preguntando = false
                viewModel.guardar()
            },
            onCancelar = { preguntando = false }
        )
    }
}
```

   </details>

8. **La ruta.** En `MainActivity.kt`, sustituye `AppValora`:

   <details>
   <summary><code>AppValora</code>, en <code>MainActivity.kt</code></summary>

```kotlin
// Las tres pantallas, cómo se pasa de una a otra y el ViewModel que comparten
@Composable
fun AppValora() {
    val navController = rememberNavController()
    val viewModel: ValoraViewModel = viewModel()
    NavHost(navController = navController, startDestination = "valorar") {
        composable("valorar") {
            PantallaValorar(
                viewModel = viewModel,
                onResumen = { navController.navigate("resumen") },
                onCentro = { navController.navigate("centro") }
            )
        }
        composable("resumen") {
            PantallaResumen(viewModel = viewModel, onVolver = { navController.popBackStack() })
        }
        composable("centro") {
            PantallaCentro(viewModel = viewModel, onVolver = { navController.popBackStack() })
        }
    }
}
```

   </details>

9. Pulsa ▶.

**Qué cambia y por qué.**

- **Cada evaluación se descarga sola.** `LineaPublicada` empieza en `Cargando`, descarga en un `LaunchedEffect` y pasa a `Datos` o a `Error`. `Publicadas` solo dice cuántas hay y cuándo recargar: al pulsar **Recargar** o al agitar, `recargas` sube, y como `remember(recargas)` y `LaunchedEffect(recargas)` dependen de él, cada línea vuelve a `Cargando` y descarga otra vez.
- **El error se cuenta.** `cargar` convierte la respuesta en un estado: un `404` es un `HttpException` y sale «error (código 404)»; sin red, un `IOException` y «error (sin conexión)». `textoEstado` dice qué escribir para cada estado, y la media es la misma `media` del resumen.
- **Dónde se está es estado de la app**, no de una pantalla: lo decide `PantallaCentro` y lo usa `PantallaValorar`. Por eso `enCentro` está en `ValoraUiState`, en el ViewModel compartido. Guardar ya no lo borra: después de una valoración, la siguiente persona sigue en el centro.
- **`ComprobarCentro`** es el botón de la A35 con otro final: en lugar de solo mostrar la distancia, avisa con `onComprobado(km <= 1)`. Si se niega el permiso, avisa con `false`.
- **El mapa no se sale de su sitio.** El mapa de osmdroid se dibuja fuera de Compose; `clipToBounds()`, en `MapaOsm`, lo recorta a su hueco para que no tape el botón.

**Comprueba que…**

- el resumen dice, en **Publicadas**, «1ª evaluación: 13 valoraciones, media 3.8», «2ª evaluación: 13 valoraciones, media 4.4» y «3ª evaluación: error (código 404)»; al pulsar **Recargar**, las tres pasan un momento por «cargando…»;
- con el resumen abierto, en la terminal de Android Studio, la línea de la [A34](../../UD3-persistencia-y-servicios/actividades/A34-sensores.md#paso-4--el-detalle-la-pantalla-escucha-y-cuenta) recarga las tres:

  ```powershell
  $adb = "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"; & $adb emu sensor set acceleration 0:9.8:30; Start-Sleep -Milliseconds 300; & $adb emu sensor set acceleration 0:9.8:0
  ```

- con las tres notas y el comentario, **Guardar** sigue desactivado y debajo dice «Para guardar, comprueba en Centro que estás allí»;
- en el emulador, *Extended controls* (los tres puntos de su barra) → **Location**, con `Puerta del Sol, Madrid` y **Set location**: en **Centro**, **Comprobar la ubicación** pide el permiso y, al darlo, dice «Estás a … km del centro», con unos 487 km; el mapa muestra el centro marcado;
- con `Praza do Obradoiro, Santiago de Compostela`, dice «Estás en el centro: ya puedes guardar»; al volver, **Guardar** se activa y guarda;
- al negar el permiso (*App info* → **Permissions** → **Location** → **Don't allow**, y otra vez en el diálogo), dice «Sin permiso de ubicación no se puede valorar» y **Guardar** vuelve a desactivarse.

**Hazlo tú.** Haz que cada evaluación publicada diga también cuántas valoraciones tienen un 5: «13 valoraciones, media 3.8, con un 5: …».

<details>
<summary>Solución</summary>

Solo cambia `textoEstado`, en `Publicadas.kt`: es la función que decide qué se escribe con los datos.

```kotlin
    is Estado.Datos -> "${estado.notas.size} valoraciones, media ${media(estado.notas)}, con un 5: ${estado.notas.count { it == 5 }}"
```

`count { … }` cuenta los elementos de la lista que cumplen la condición. Ni la descarga ni las piezas cambian.

</details>

## Semana 10 · El recordatorio y el aviso sin conexión

**Qué se consigue.** Un botón, **Recordármelo en 10 segundos**, programa una notificación que llega aunque se cierre la app. Sin conexión, recargar las publicadas no descarga nada y lo dice. Todo se comprueba en el emulador.

**Lo que hay que saber.**

- Es lo de las actividades [A36 · `aviso`](../../UD3-persistencia-y-servicios/actividades/A36-aviso.md) y [A37 · `conectividad`](../../UD3-persistencia-y-servicios/actividades/A37-conectividad.md).
- **La notificación**, como en A36: va en un canal, necesita el permiso `POST_NOTIFICATIONS` desde Android 13 (se pide al pulsar el botón) y, para que llegue más tarde aunque la app se cierre, se le encarga a **WorkManager**. `Aviso.kt` es el de la A36 con el texto de valora. Repasa [UD3, apartado 9](../../UD3-persistencia-y-servicios/apuntes.md#9-notificaciones-y-segundo-plano).
- **La red**, como en A37: `estadoRed` dice qué red usa el móvil ahora, o «Sin conexión». Necesita el permiso `ACCESS_NETWORK_STATE`, que se concede al instalar. Repasa [UD3, apartado 11](../../UD3-persistencia-y-servicios/apuntes.md#11-el-estado-de-la-red-y-del-bluetooth).
- En el emulador, el modo avión se activa en los ajustes rápidos (deslizar dos veces desde arriba → **Airplane mode**), como en A37.

**Qué hay que hacer.**

1. **Los permisos.** En el manifiesto, debajo de los de la semana 9:

   ```xml
       <uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
       <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
   ```

2. **La biblioteca.** En *File > Project Structure… > Dependencies*, módulo **app**: `androidx.work:work-runtime`, en la **2.11.2**. Pulsa **OK**.
3. **El recordatorio.** Crea en `dam.valora` los archivos `Aviso` y `BotonRecordatorio`. Si `Manifest` ofrece varias, elige `android.Manifest`.

   <details>
   <summary><code>Aviso.kt</code></summary>

```kotlin
// ¿Se pueden mostrar notificaciones? Antes de Android 13 (API 33) no hace falta pedir permiso
fun puedeAvisar(context: Context): Boolean =
    Build.VERSION.SDK_INT < 33 || ContextCompat.checkSelfPermission(
        context, Manifest.permission.POST_NOTIFICATIONS
    ) == PackageManager.PERMISSION_GRANTED

// Muestra la notificación en el canal «Avisos», que se crea si no existe. El permiso se comprueba antes
@SuppressLint("MissingPermission")
fun mostrarAviso(context: Context) {
    val gestor = NotificationManagerCompat.from(context)
    val canal = NotificationChannelCompat.Builder("avisos", NotificationManagerCompat.IMPORTANCE_DEFAULT)
        .setName("Avisos")
        .build()
    gestor.createNotificationChannel(canal)
    val notificacion = NotificationCompat.Builder(context, "avisos")
        .setSmallIcon(R.drawable.ic_launcher_foreground)
        .setContentTitle("Recordatorio")
        .setContentText("Valora el módulo de esta semana")
        .build()
    gestor.notify(1, notificacion)
}

// El trabajo que Android hace en segundo plano cuando llega la hora: mostrar el aviso
class AvisoWorker(context: Context, params: WorkerParameters) : Worker(context, params) {
    override fun doWork(): Result {
        mostrarAviso(applicationContext)
        return Result.success()
    }
}

// Encarga a WorkManager el aviso dentro de unos segundos: llega aunque se cierre la app
fun programarAviso(context: Context, segundos: Long) {
    val trabajo = OneTimeWorkRequestBuilder<AvisoWorker>()
        .setInitialDelay(segundos, TimeUnit.SECONDS)
        .build()
    WorkManager.getInstance(context).enqueue(trabajo)
}
```

   </details>

   <details>
   <summary><code>BotonRecordatorio.kt</code></summary>

```kotlin
// El botón del recordatorio y un texto que dice qué ha pasado. Pide el permiso si hace falta
@Composable
fun BotonRecordatorio() {
    val context = LocalContext.current
    var texto by rememberSaveable { mutableStateOf("") }

    // Con el permiso: se encarga el aviso para dentro de 10 segundos
    fun avisar() {
        programarAviso(context, 10)
        texto = "Recordatorio programado: llega en 10 segundos"
    }

    // El lanzador muestra el diálogo del permiso de notificaciones y recibe la respuesta
    val pedirPermiso = rememberLauncherForActivityResult(
        ActivityResultContracts.RequestPermission()
    ) { concedido ->
        if (concedido) avisar() else texto = "Sin permiso de notificaciones"
    }

    OutlinedButton(
        onClick = {
            if (puedeAvisar(context)) avisar() else pedirPermiso.launch(Manifest.permission.POST_NOTIFICATIONS)
        },
        modifier = Modifier.padding(top = 16.dp)
    ) {
        Text("Recordármelo en 10 segundos")
    }
    Text(texto)
}
```

   </details>

4. En `PantallaValorar.kt`, añade `BotonRecordatorio()` al final de la `Column`, debajo del texto «Para guardar…».
5. **La red.** Crea en `dam.valora` el archivo `Conectividad`, con `estadoRed` de la A37:

   <details>
   <summary><code>Conectividad.kt</code></summary>

```kotlin
// La red que usa ahora el móvil: Wi-Fi, datos móviles, otra o ninguna
fun estadoRed(context: Context): String {
    val gestor = context.getSystemService(ConnectivityManager::class.java)
    val capacidades = gestor.getNetworkCapabilities(gestor.activeNetwork) ?: return "Sin conexión"
    return when {
        capacidades.hasTransport(NetworkCapabilities.TRANSPORT_WIFI) -> "Conectado por Wi-Fi"
        capacidades.hasTransport(NetworkCapabilities.TRANSPORT_CELLULAR) -> "Conectado por datos móviles"
        else -> "Conectado por otra red"
    }
}
```

   </details>

6. **Recargar solo con red.** En `Publicadas.kt`, sustituye `Publicadas` por la del desplegable:

   <details>
   <summary><code>Publicadas</code>, en <code>Publicadas.kt</code></summary>

```kotlin
// Las valoraciones publicadas de las tres evaluaciones; se recargan con Recargar o al agitar el móvil.
// Sin conexión no se recarga: se avisa y se quedan los datos que había
@Composable
fun Publicadas() {
    val context = LocalContext.current
    var recargas by rememberSaveable { mutableIntStateOf(0) }
    var aviso by rememberSaveable { mutableStateOf("") }

    // Recarga solo si hay red
    fun recargar() {
        if (estadoRed(context) == "Sin conexión") {
            aviso = "Sin conexión: no se ha recargado"
        } else {
            aviso = ""
            recargas++
        }
    }

    AlAgitar(onSacudida = { recargar() })
    Card(modifier = Modifier.padding(8.dp).fillMaxWidth()) {
        Column(modifier = Modifier.padding(horizontal = 16.dp)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Text("Publicadas", modifier = Modifier.weight(1f))
                TextButton(onClick = { recargar() }) { Text("Recargar") }
            }
            for (n in 1..3) {
                LineaPublicada(evaluacion = n, recargas = recargas)
            }
            Text(aviso)
        }
    }
}
```

   </details>

7. Pulsa ▶.

**Qué cambia y por qué.**

- **El recordatorio es una pieza** con su propio estado (el texto de lo que ha pasado) y su permiso, como el botón de la A36. `PantallaValorar` solo la coloca.
- **WorkManager**, y no un temporizador de la pantalla: el trabajo lo hace Android, así que la notificación llega aunque la app se cierre a los dos segundos.
- **Antes de recargar se pregunta.** `recargar()` es una función local de `Publicadas`, la usan el botón y `AlAgitar`, y solo sube `recargas` si hay red. Sin red, las líneas no vuelven a descargar: se quedan los datos que había, y debajo sale el aviso.

**Comprueba que…**

- al pulsar **Recordármelo en 10 segundos**, sale el diálogo del permiso de notificaciones; al darlo, «Recordatorio programado: llega en 10 segundos»;
- con el botón pulsado y la app cerrada al momento (deslizándola fuera de las recientes), a los 10 segundos llega la notificación **Recordatorio**: «Valora el módulo de esta semana»;
- al negar el permiso, dice «Sin permiso de notificaciones»;
- con las publicadas cargadas y el **Airplane mode** activado, **Recargar** (o la línea de `adb` de la semana 9) dice «Sin conexión: no se ha recargado» y las tres líneas siguen como estaban;
- al quitar el modo avión, **Recargar** las vuelve a cargar y el aviso desaparece.

**Hazlo tú.** Al recargar con datos móviles, que el aviso diga «Recargado con datos móviles». En el emulador, se comprueba apagando el **Wi-Fi** en los ajustes rápidos (**Internet**).

<details>
<summary>Solución</summary>

En `recargar()`, en la rama que recarga, el aviso depende de la red:

```kotlin
        } else {
            aviso = if (estadoRed(context) == "Conectado por datos móviles") "Recargado con datos móviles" else ""
            recargas++
        }
```

`estadoRed` ya distingue el Wi-Fi de los datos móviles: solo se usa lo que devuelve.

</details>

## Semana 11 · El sonido y la animación al guardar

**Qué se consigue.** Al confirmar una valoración, suena un «ding» y la estrella de al lado de **Guardar** crece al doble y vuelve a su tamaño.

**Lo que hay que saber.**

- Es lo de las actividades [A41 · `sonido`](../../UD4-multimedia/actividades/A41-sonido.md) y [A42 · `animacion`](../../UD4-multimedia/actividades/A42-animacion.md). La tercera de la semana, [A43 · `pizarra`](../../UD4-multimedia/actividades/A43-canvas-y-gestos.md), dibuja con `Canvas` y gestos: no se añade a valora, y sirve de punto de partida en la semana 13.
- **El sonido**, como en A41: `ding.wav` va en `res/raw` y es `R.raw.ding`; `reproducirSonido` crea un `MediaPlayer`, lo hace sonar y lo libera al acabar. No necesita biblioteca ni permiso. Repasa [UD4, apartado 2](../../UD4-multimedia/apuntes.md#2-los-medios-de-la-app-assets-y-resraw) y [apartado 3](../../UD4-multimedia/apuntes.md#3-reproducir-un-sonido).
- **La animación**, como en A42: `Crecer` es una animación implícita; basta con cambiar `grande` a `true` para que su contenido crezca, y avisa con `alTerminar` al llegar. Repasa [UD4, apartado 4](../../UD4-multimedia/apuntes.md#4-animaciones).
- `Sonido.kt` y `Crecer.kt` son los de A41 y A42, tal cual.

**Qué hay que hacer.**

1. **El sonido.** En la terminal de Android Studio, en `C:\dam\pmdm\valora`, copia `ding.wav` del proyecto `sonido` de la A41:

   ```powershell
   New-Item -ItemType Directory app\src\main\res\raw
   Copy-Item C:\dam\pmdm\sonido\app\src\main\res\raw\ding.wav app\src\main\res\raw
   ```

2. **Las piezas.** Crea en `dam.valora` los archivos `Sonido` y `Crecer`, con el código de A41 y A42:

   <details>
   <summary><code>Sonido.kt</code></summary>

```kotlin
// Reproduce ding.wav, de res/raw, y llama a alTerminar cuando acaba.
// Cada vez se crea un MediaPlayer nuevo, que se libera al terminar
fun reproducirSonido(context: Context, alTerminar: () -> Unit) {
    val reproductor = MediaPlayer.create(context, R.raw.ding) // crea el reproductor y carga el archivo
    reproductor.setOnCompletionListener {
        it.release() // libera el reproductor: ya no hace falta
        alTerminar()
    }
    reproductor.start() // empieza a sonar
}
```

   </details>

   <details>
   <summary><code>Crecer.kt</code></summary>

```kotlin
// Hace crecer su contenido hasta escala (2f: el doble) cuando grande es true, en medio segundo,
// y llama a alTerminar al llegar. Es una animación implícita: basta con cambiar grande
@Composable
fun Crecer(grande: Boolean, escala: Float, alTerminar: () -> Unit, content: @Composable () -> Unit) {
    val actual by animateFloatAsState(
        targetValue = if (grande) escala else 1f, // el valor final; los intermedios los pone la animación
        animationSpec = tween(durationMillis = 500, easing = LinearEasing),
        finishedListener = { alTerminar() },
        label = "crecer"
    )
    Box(modifier = Modifier.scale(actual)) {
        content()
    }
}
```

   </details>

3. **La pantalla.** En `PantallaValorar.kt`, sustituye `PantallaValorar` y añade, al final, la pieza `Estrella`:

   <details>
   <summary><code>PantallaValorar</code> y <code>Estrella</code>, en <code>PantallaValorar.kt</code></summary>

```kotlin
// La pantalla de valorar, de arriba abajo: la barra, la cabecera, las tres categorías,
// el comentario, Guardar (que solo se activa con las tres notas y desde el centro) y el recordatorio. Encima, cuando toca, el diálogo que pregunta antes de guardar
@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun PantallaValorar(viewModel: ValoraViewModel, onResumen: () -> Unit, onCentro: () -> Unit) {
    val uiState by viewModel.uiState.collectAsState()
    val context = LocalContext.current
    var celebrando by rememberSaveable { mutableStateOf(false) } // ¿está creciendo la estrella?
    var error by rememberSaveable { mutableStateOf<String?>(null) } // el error del comentario, o null
    var preguntando by rememberSaveable { mutableStateOf(false) } // ¿se ve el diálogo?
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("valora") },
                actions = {
                    TextButton(onClick = onCentro) { Text("Centro") }
                    TextButton(onClick = onResumen) { Text("Resumen") }
                }
            )
        }
    ) { innerPadding ->
        Column(
            modifier = Modifier
                .padding(innerPadding)
                .padding(16.dp)
                .verticalScroll(rememberScrollState())
        ) {
            Cabecera()
            FilaCategoria(stringResource(R.string.docente), uiState.nueva.docente, viewModel::cambiarDocente)
            FilaCategoria(stringResource(R.string.materiales), uiState.nueva.materiales, viewModel::cambiarMateriales)
            FilaCategoria(stringResource(R.string.clases), uiState.nueva.clases, viewModel::cambiarClases)
            CampoComentario(
                texto = uiState.nueva.comentario,
                error = error,
                onTextoChange = viewModel::cambiarComentario
            )
            Row(verticalAlignment = Alignment.CenterVertically) {
                BotonGuardar(activo = completa(uiState.nueva) && uiState.enCentro, onGuardar = {
                    error = validarComentario(uiState.nueva.comentario)
                    if (error == null) preguntando = true
                })
                Estrella(grande = celebrando, alTerminar = { celebrando = false })
            }
            if (!uiState.enCentro) {
                Text("Para guardar, comprueba en Centro que estás allí")
            }
            BotonRecordatorio()
        }
    }
    if (preguntando) {
        DialogoGuardar(
            onConfirmar = {
                preguntando = false
                viewModel.guardar()
                reproducirSonido(context) {}
                celebrando = true
            },
            onCancelar = { preguntando = false }
        )
    }
}

// La estrella de Guardar: crece al doble cuando grande es true y avisa al terminar de animarse
@Composable
fun Estrella(grande: Boolean, alTerminar: () -> Unit) {
    Box(modifier = Modifier.size(80.dp), contentAlignment = Alignment.Center) {
        Crecer(grande = grande, escala = 2f, alTerminar = alTerminar) {
            Text("★", fontSize = 30.sp, color = MaterialTheme.colorScheme.primary)
        }
    }
}
```

   </details>

4. Pulsa ▶.

**Qué cambia y por qué.**

- **Al confirmar, tres cosas:** `viewModel.guardar()`, `reproducirSonido(context) {}` y `celebrando = true`. Es el mismo sitio donde ya se guardaba: el sonido y la animación celebran que se ha guardado, no que se ha pulsado.
- **`celebrando` es de la pantalla**, como `preguntando`: dice si la estrella está creciendo. Vuelve a `false` cuando `Crecer` avisa de que ha llegado, y la estrella vuelve a su tamaño.
- **`Estrella`** es una pieza con nombre: una `Box` de 80 dp, para que al crecer no empuje a **Guardar**, con una «★» del color `primary` del tema dentro de `Crecer`.
- **Al ding no le hace falta saber cuándo acaba**: `reproducirSonido` recibe `{}`, una función que no hace nada. Libera el reproductor igualmente.

**Comprueba que…**

- en `app > res > raw` (vista **Android**) está `ding.wav`;
- a la derecha de **Guardar** hay una estrella azul;
- desde el centro, al confirmar una valoración en el diálogo, suena el «ding» y la estrella crece al doble en medio segundo y vuelve a su tamaño; la valoración se guarda como antes;
- con tres valoraciones seguidas, suena y crece cada vez.

**Hazlo tú.** Que el «ding» suene también en **Centro** cuando la comprobación dice que se está en el centro.

<details>
<summary>Solución</summary>

En `ComprobarCentro`, en `PantallaCentro.kt`, dentro de `medir()`, después de calcular la distancia:

```kotlin
                if (km <= 1) reproducirSonido(context) {}
```

`reproducirSonido` es una pieza que no depende de ninguna pantalla: solo necesita el contexto, que `ComprobarCentro` ya tiene.

</details>

## Semana 12 · El APK, Logcat y la documentación

**Qué se consigue.** valora tiene su **APK** de depuración, instalado con `adb`; escribe sus pasos en **Logcat** con la etiqueta `valora`; y tiene su documentación, `README.md`.

**Lo que hay que saber.**

- Las actividades de la semana, [A44 · `camara`](../../UD4-multimedia/actividades/A44-camara.md), [A45 · `video`](../../UD4-multimedia/actividades/A45-video.md) y [A46 · `grabadora`](../../UD4-multimedia/actividades/A46-grabar-audio.md), hacen fotos, reproducen vídeo y graban audio: no se añaden a valora, y sirven de punto de partida en la semana 13.
- **El APK** es el archivo que se instala. `.\gradlew.bat assembleDebug` genera el de **depuración**, firmado con la clave de depuración que Android Studio crea en el ordenador; `adb install -r` lo instala. Repasa [UD4, apartado 8](../../UD4-multimedia/apuntes.md#8-generar-el-apk).
- **Logcat** es el registro de mensajes del móvil. `Log.d("valora", "…")` escribe uno con la etiqueta `valora`; en la ventana **Logcat** de Android Studio se filtra con `tag:valora` (o `package:mine`, toda la app), y en la terminal, con `adb logcat -s valora`. Repasa [UD4, apartado 9](../../UD4-multimedia/apuntes.md#9-depurar-logcat).
- **El `README.md`**, en la raíz del proyecto, dice qué hace la app, cómo se ejecuta y se genera el APK, su estructura, sus permisos, cómo se ha probado y cómo se depura. Repasa [UD4, apartado 10](../../UD4-multimedia/apuntes.md#10-documentar).

**Qué hay que hacer.**

1. **El APK.** En la terminal de Android Studio, en `C:\dam\pmdm\valora`, con el emulador en marcha:

   ```powershell
   .\gradlew.bat assembleDebug
   & "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" install -r app\build\outputs\apk\debug\app-debug.apk
   ```

2. **Los mensajes.** Añade estas líneas; `Log` es `android.util.Log`:
   - en `ValoraViewModel.kt`, en `guardar`, debajo de `val nueva = …`:

     ```kotlin
             Log.d("valora", "guardar: $nueva")
     ```

   - en `Publicadas.kt`, en `LineaPublicada`, dentro del `LaunchedEffect`, debajo de `estado = cargar(evaluacion)`:

     ```kotlin
             Log.d("valora", "publicadas: ${evaluacion}ª evaluación: ${textoEstado(estado)}")
     ```

     y en `recargar()`, en la rama de «Sin conexión», debajo del aviso:

     ```kotlin
                 Log.d("valora", "publicadas: sin conexión, no se recarga")
     ```

   - en `PantallaCentro.kt`, en `medir()`, debajo de `val distancia = …`:

     ```kotlin
                     Log.d("valora", "centro: a $distancia km")
     ```

   - en `BotonRecordatorio.kt`, en `avisar()`, debajo de `programarAviso(context, 10)`:

     ```kotlin
             Log.d("valora", "recordatorio: programado para dentro de 10 segundos")
     ```

3. **La documentación.** Crea `README.md` en la raíz de `C:\dam\pmdm\valora` (en la vista **Project** del panel, clic derecho sobre `valora` → *New > File*). Escríbelo con tus palabras y con lo que has probado tú; este es el de `valora-pasos\semana12`:

   <details>
   <summary><code>README.md</code></summary>

````markdown
# valora

**valora** recoge valoraciones anónimas de un módulo en un móvil Android: de 1 a 5 estrellas para el **docente**, los **materiales** y las **clases**, con un comentario. Guarda las valoraciones en el móvil, muestra su resumen con una media global según el peso de cada categoría y las valoraciones publicadas de cada evaluación. Solo se puede guardar desde el centro.

Hecha en Kotlin con Jetpack Compose. Probada en el emulador Pixel 9 con Android 17 (API 37); funciona desde Android 7.0 (API 24).

## Ejecutar y generar el APK

- **Ejecutar:** se abre la carpeta `valora` en Android Studio y se pulsa ▶ con el emulador elegido.
- **Generar el APK de depuración**, en la terminal de Android Studio, en la carpeta `valora`:

  ```powershell
  .\gradlew.bat assembleDebug
  ```

  Deja `app\build\outputs\apk\debug\app-debug.apk`, firmado con la clave de depuración de Android Studio.
- **Instalarlo** en el emulador en marcha:

  ```powershell
  & "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" install -r app\build\outputs\apk\debug\app-debug.apk
  ```

## Estructura

Todo el código está en `app/src/main/java/dam/valora`:

| Archivo | Qué hace |
|---|---|
| `MainActivity.kt` | La actividad y `AppValora`: las tres pantallas, cómo se pasa de una a otra y el ViewModel que comparten |
| `PantallaValorar.kt` | La pantalla de valorar: la cabecera, las estrellas de cada categoría, el comentario, Guardar con su estrella animada y el diálogo de confirmación |
| `PantallaResumen.kt` | La pantalla del resumen: las medias, los pesos, las publicadas y la lista de valoraciones; en una tableta, en dos columnas |
| `PantallaCentro.kt` | La pantalla del centro: comprueba si se está en el centro y lo muestra en un mapa |
| `ValoraViewModel.kt` | El estado: la valoración que se está haciendo, si se está en el centro y las valoraciones guardadas |
| `Valoracion.kt` | La valoración (también la tabla de Room) y los cálculos: las medias, la media global y el texto para compartir |
| `ValoraBd.kt` | La base de datos Room `valora.db` y su DAO |
| `Ajustes.kt` | Los pesos, en DataStore |
| `Estrellas.kt`, `FilaPeso.kt`, `Comentario.kt` | Los componentes: las cinco estrellas, la fila de un peso y el campo del comentario con su validación |
| `Descarga.kt`, `Publicadas.kt` | Las valoraciones publicadas: la petición con Retrofit y lo que se muestra |
| `Sacudidas.kt` | Agitar el móvil para recargar las publicadas |
| `Conectividad.kt` | Si hay red, antes de recargar |
| `Ubicacion.kt`, `Mapa.kt` | La posición, la distancia al centro y el mapa de OpenStreetMap |
| `Aviso.kt`, `BotonRecordatorio.kt` | El recordatorio: una notificación a los 10 segundos, con WorkManager |
| `Sonido.kt`, `Crecer.kt` | El «ding» de `res/raw/ding.wav` y la animación de la estrella al guardar |
| `Intents.kt` | Compartir el resumen con otra app |

## Permisos

| Permiso | Para qué |
|---|---|
| `INTERNET` | Descargar las valoraciones publicadas y los dibujos del mapa |
| `ACCESS_FINE_LOCATION` y `ACCESS_COARSE_LOCATION` | Saber si se está en el centro. La posición no se guarda: solo se calcula la distancia |
| `POST_NOTIFICATIONS` | Mostrar el recordatorio (desde Android 13 se pide al pulsar el botón) |
| `ACCESS_NETWORK_STATE` | Saber si hay conexión antes de recargar |

## Cómo se ha probado

A mano, en el emulador Pixel 9:

- sin valoraciones, el resumen dice «Valoraciones: 0», las medias «—» y la lista «Aún no hay valoraciones»;
- Guardar solo se activa con las tres notas y desde el centro; un comentario vacío, con un correo o con un teléfono no se guarda;
- con 4, 3, 5 y 2, 3, 3, el resumen dice «Valoraciones: 2» y «Global: 3.3»; con el peso del docente en 3, «Global: 3.2»;
- al cerrar y volver a abrir, siguen las valoraciones y los pesos;
- las publicadas dicen «13 valoraciones, media 3.8», «13 valoraciones, media 4.4» y «error (código 404)»; en modo avión, recargar avisa «Sin conexión: no se ha recargado»;
- el recordatorio llega a los 10 segundos, también con la app cerrada.

## Cómo se depura

Cada paso importante escribe un mensaje en Logcat con la etiqueta `valora`: `guardar`, `publicadas`, `centro` y `recordatorio`. Se ven con el filtro `tag:valora` en la ventana **Logcat** de Android Studio.
````

   </details>

4. Pulsa ▶ y abre la ventana **Logcat** (*View > Tool Windows > Logcat*), con el filtro `tag:valora`.

**Qué cambia y por qué.**

- **Cada paso importante deja rastro**, con la misma etiqueta y el nombre del paso delante: `guardar`, `publicadas`, `centro`, `recordatorio`. Si algo no funciona, Logcat dice hasta dónde ha llegado y en qué orden: el paso que falta es donde se corta.
- **El mensaje dice lo que se ve.** `guardar` escribe la valoración entera (un `data class` se escribe solo con sus campos), y `publicadas`, el mismo texto que la pantalla, con `textoEstado`.
- **▶ ya hacía lo mismo que `assembleDebug`**, y además lo instalaba. Con la orden queda el APK en un archivo que se puede instalar en otro emulador o en otro ordenador sin Android Studio.
- **El `README.md` no es código**, pero es parte del proyecto: es lo primero que lee otra persona, y lo que dice tiene que ser verdad para esta valora.

**Comprueba que…**

- `app\build\outputs\apk\debug\app-debug.apk` existe, y `adb install -r` dice `Success`;
- con `tag:valora`, al abrir el resumen salen tres líneas «publicadas: …», la 3ª con «error (código 404)»;
- al comprobar el centro sale «centro: a 0.0 km»; al guardar, «guardar: Valoracion(docente=4, materiales=3, clases=5, comentario=…, id=0)»; al pulsar el recordatorio, «recordatorio: …»;
- en la terminal, `& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" logcat -s valora` muestra los mismos mensajes (se para con **Ctrl + C**);
- `README.md` está en la raíz y dice lo que hace tu valora, sus permisos y lo que has probado.

**Hazlo tú.** Que el resumen escriba en Logcat cada cambio de peso: «peso: docente = 3».

<details>
<summary>Solución</summary>

En `PantallaResumen.kt`, en la función local `cambiarPeso`, que es por donde pasan todos los cambios de peso:

```kotlin
    fun cambiarPeso(clave: String, peso: Int) {
        Log.d("valora", "peso: $clave = $peso")
        alcance.launch { guardarPeso(context, clave, peso) }
    }
```

</details>

## Semana 13 · El proyecto integrado en equipo

**Qué se consigue.** Por equipos de 2 o 3, valora ampliada con una **función multimedia propia**, sin solución previa: una foto, un audio, un vídeo o un dibujo, con sus permisos, sus mensajes en Logcat, su documentación y su APK. Se defiende en la semana 14.

**Lo que hay que saber.**

- Todo lo necesario ya se ha hecho en las actividades de UD4: dibujar y gestos en [A43](../../UD4-multimedia/actividades/A43-canvas-y-gestos.md), la cámara en [A44](../../UD4-multimedia/actividades/A44-camara.md), el vídeo en [A45](../../UD4-multimedia/actividades/A45-video.md) y grabar audio en [A46](../../UD4-multimedia/actividades/A46-grabar-audio.md). Repasa [UD4, apartado 5](../../UD4-multimedia/apuntes.md#5-la-cámara-y-las-imágenes), [apartado 6](../../UD4-multimedia/apuntes.md#6-reproducir-vídeo-estados-eventos-y-errores), [apartado 11](../../UD4-multimedia/apuntes.md#11-dibujar-con-canvas), [apartado 12](../../UD4-multimedia/apuntes.md#12-la-pantalla-táctil-y-los-gestos) y [apartado 13](../../UD4-multimedia/apuntes.md#13-grabar-audio).
- La función nueva sigue el camino de valora: piezas con nombre en archivos nuevos, el estado donde toca (la pantalla o el ViewModel), el permiso pedido al usarlo y con su negativa, y un mensaje en Logcat en cada paso.
- valora es **anónima**: lo nuevo no puede identificar a nadie. Una foto, un audio o un dibujo se quedan en el móvil y no se comparten.

**Qué hay que hacer.**

1. **El equipo y su valora.** Elegid la valora de un miembro, que cumpla la lista final de comprobaciones, y copiadla en `C:\dam\pmdm\valora-equipo`, sin `build`, `.gradle` ni `.idea`. En `app/build.gradle.kts`, cambiad `applicationId = "dam.valora"` por `applicationId = "dam.valoraequipo"`, para que las dos se puedan instalar a la vez en el emulador. La `valora` de cada estudiante no se toca: es la que se comprueba como instalada.
2. **La función.** Elegid qué se añade y para qué: por ejemplo, «una foto de la pizarra del día que se valora, que se ve en el resumen», «un comentario de voz de 10 segundos que se puede escuchar» o «una firma dibujada que confirma el diálogo de guardar».
3. **El plan.** En el `README.md` de `valora-equipo`, añadid `## Proyecto integrado` con el flujo de la función (el **Hazlo tú** de esta semana) y el reparto: qué hace cada miembro (las piezas, el permiso, Logcat, la documentación, el APK) y para qué sesión.
4. **La construcción.** Cumplid estos requisitos mínimos:

   | Nº | Requisito mínimo |
   |---|---|
   | PI1 | La función nueva va en archivos nuevos, con piezas con nombre, de arriba abajo. Lo que ya había solo cambia para colocarla |
   | PI2 | Usa uno de los medios de A43 a A46: dibujar con gestos, la cámara, el vídeo o grabar audio |
   | PI3 | Cada permiso nuevo está en el manifiesto y se pide al usarlo; si se niega, la app lo dice y sigue funcionando |
   | PI4 | valora sigue siendo anónima: lo nuevo no se comparte ni identifica a nadie |
   | PI5 | Lo que ya hacía valora sigue funcionando: las valoraciones, los pesos, las publicadas, el centro, el recordatorio, el sonido y la animación |
   | PI6 | Cada paso de la función escribe un mensaje en Logcat con la etiqueta `valora` |
   | PI7 | El `README.md` cuenta la función nueva en la estructura, los permisos y cómo se ha probado, y tiene el plan y el reparto |
   | PI8 | `.\gradlew.bat assembleDebug` genera el APK, y se instala con `adb install -r` |

**Comprueba que…** cada miembro del equipo tiene `valora-equipo` en su ordenador y se cumple esta lista:

| Nº | Comprobación |
|---|---|
| 1 | En el emulador están instaladas a la vez `valora` y la de `valora-equipo` |
| 2 | La función nueva hace lo que dice el plan, de principio a fin |
| 3 | Al negar cada permiso nuevo, la app lo dice y no se cierra |
| 4 | Con `tag:valora`, Logcat muestra cada paso de la función nueva, en orden |
| 5 | Con 4, 3, 5 y 2, 3, 3, el resumen sigue diciendo «Global: 3.3» |
| 6 | El `README.md` tiene la función nueva, sus permisos, sus pruebas, el plan y el reparto |
| 7 | `app-debug.apk` se genera y se instala con `adb install -r` |

**Hazlo tú.** Antes de programar, escribid el flujo de la función nueva, como el camino de un toque de la semana 6: desde lo que hace la persona hasta lo que se ve, con el archivo y la pieza de cada paso, el estado que cambia y el mensaje de Logcat.

<details>
<summary>Solución (un ejemplo: la foto de la pizarra)</summary>

| Paso | Archivo y pieza | Estado | Logcat |
|---|---|---|---|
| Se pulsa **Foto** en la barra de valorar | `PantallaValorar.kt`, `actions` | — | — |
| Sin permiso, se pide; si se niega, «Sin permiso de cámara» | `Foto.kt`, `BotonFoto` | `texto` en `BotonFoto` | `foto: sin permiso` |
| Se abre la cámara del sistema y se hace la foto | `Foto.kt`, `BotonFoto`, con el lanzador de la A44 | — | `foto: hecha` |
| La foto se ve en pequeño debajo de la cabecera | `Foto.kt`, `MiniaturaFoto` | `foto` en `ValoraUiState` | — |
| Al guardar, la foto se queda en el móvil y no se comparte | `ValoraViewModel.kt`, `guardar` | `foto` vuelve a `null` | `guardar: …` |

</details>

## Semana 14 · La defensa

**Qué se consigue.** La defensa del proyecto integrado de cada equipo ante la clase: una demostración, cómo está hecho y las preguntas, que contesta cualquier miembro.

**Lo que hay que saber.**

- La defensa enseña que la ampliación **funciona** (la lista de la semana 13, en vivo) y que el equipo **la entiende**: dónde está cada cosa y qué habría que tocar para cambiarla.
- Se explica con lo que ya hay: el flujo de la semana 13, los mensajes de Logcat que lo siguen y el `README.md`. Repasa [UD4, apartado 9](../../UD4-multimedia/apuntes.md#9-depurar-logcat) y [apartado 10](../../UD4-multimedia/apuntes.md#10-documentar).

**Qué hay que hacer.** Preparad una defensa de **10 minutos**, seguida de **5 minutos de preguntas**, en este orden:

1. **Qué y para qué** (1 minuto): la función nueva, en una frase, y por qué sigue siendo anónima.
2. **La demostración** (4 minutos), con el APK recién instalado: la función de principio a fin, con Logcat a la vista (`tag:valora`); la negativa de un permiso; y una valoración guardada desde el centro, como antes.
3. **Cómo está hecho** (3 minutos): qué archivo hace qué, y el flujo en el código, de lo que hace la persona a lo que se ve.
4. **La documentación** (2 minutos): el `README.md`, y qué se probó y cómo.

Cada miembro presenta al menos una parte. En las preguntas, cualquier miembro contesta sobre cualquier parte, también las que hizo otro.

**Comprueba que…**

- El ensayo dura 10 minutos como mucho, y la demostración funciona en el ordenador en que se va a presentar, con el APK instalado con `adb install -r`.
- Cada miembro sabe contestar, sin mirar el código, qué archivo y qué función habría que tocar para cambiar un texto de la función nueva, quitar su permiso o cambiar su mensaje de Logcat.

**Hazlo tú.** Ensayad la defensa ante otro equipo, que os haga tres preguntas de «qué habría que tocar para…» sobre valora, y contestadlas.

<details>
<summary>Solución (tres preguntas sobre valora, con su respuesta)</summary>

| Pregunta | Respuesta |
|---|---|
| ¿Qué habría que tocar para que se pueda guardar a 2 km del centro? | Solo `ComprobarCentro`, en `PantallaCentro.kt`: el `1` de `km <= 1`, las dos veces. `kmAlCentro` no cambia: solo calcula la distancia |
| ¿Y para que el recordatorio llegue a los 30 segundos? | `programarAviso(context, 10)` en `BotonRecordatorio.kt`, y sus textos. `Aviso.kt` no cambia: recibe los segundos |
| ¿Y para que los pesos vayan de 1 a 10? | `FilaPeso.kt`: el `5` de `peso < 5`. `mediaGlobal` no cambia: divide por la suma de los pesos, sean los que sean |

</details>

## Si algo falla

| Síntoma | Qué mirar |
|---|---|
| Un nombre sale en rojo con `Unresolved reference` | Falta su `import`: con el cursor encima, **Alt + Intro** › **Import**. Si no lo ofrece, falta la biblioteca de esa semana |
| `Unresolved reference 'viewModel'` | Falta lifecycle-viewmodel-compose: **Alt + Intro** › *Add dependency on androidx.lifecycle…* (semana 3) |
| `Unresolved reference 'rememberNavController'` o `'Icons'` | Faltan navigation-compose o material-icons-core: **Alt + Intro** › *Add dependency…* (semana 4) |
| `Cabecera` o `FilaCategoria` salen en rojo, con `Conflicting overloads` | Están en `MainActivity.kt` y en `PantallaValorar.kt`: sustituye todo `MainActivity.kt` (semana 4) |
| El resumen siempre dice «Valoraciones: 0» | Cada pantalla crea su ViewModel: tiene que crearse una vez, en `AppValora`, y pasarse a las dos (semana 4) |
| Los botones siguen morados | `dynamicColor` tiene que ser `false` en `ValoraTheme` (semana 4) |
| `Plugin [id: 'com.google.devtools.ksp'] was not found` | Falta una de las tres líneas del plugin: el `toml` o uno de los dos `build.gradle.kts` (semana 8) |
| La app se cierra al abrirla con `ValoraBd_Impl does not exist` | Falta `room-compiler` con la configuración **ksp** (semana 8) |
| La app se cierra con `Room cannot verify the data integrity` | La tabla del emulador es de otra versión de `Valoracion`: desinstala valora del emulador y vuelve a pulsar ▶ |
| Las publicadas dicen «error (sin conexión)» con conexión | Falta el permiso `INTERNET` en el manifiesto (semana 9) |
| **Centro** se queda en «Buscando…» o dice «No se sabe dónde estás» | La ubicación del emulador está apagada: activa **Location** en los ajustes rápidos, y fija una en *Extended controls* → **Location** (semana 9) |
| El mapa sale gris | El emulador no tiene Internet, o falta el permiso `INTERNET` (semana 9) |
| El mapa tapa el botón | Falta `clipToBounds()` en el `modifier` del mapa, en `MapaOsm` (semana 9) |
| Agitar no recarga | La línea de `adb` se ejecuta entera, con `$adb = …` al principio, con el resumen abierto (semana 9) |
| El recordatorio no llega | Falta el permiso de notificaciones: *App info* → **Notifications**, o falta `POST_NOTIFICATIONS` en el manifiesto (semana 10) |
| No suena el «ding» | `ding.wav` tiene que estar en `app\src\main\res\raw`, y el volumen del emulador, subido (semana 11) |
| `adb` no se reconoce | Usa la ruta completa: `& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe"` (semana 12) |
| Logcat no muestra los mensajes de valora | El filtro tiene que ser `tag:valora`, con el emulador de la app elegido arriba (semana 12) |

## Lista final de comprobaciones

| Nº | Comprobación |
|---|---|
| 1 | `C:\dam\pmdm\valora` tiene el código de la semana 12 y su `README.md`, y ▶ la abre en el Pixel 9 |
| 2 | Las estrellas siguen al girar el emulador, y **Guardar** solo se activa con las tres notas y desde el centro |
| 3 | Un comentario vacío, con un correo o con un teléfono no se guarda; guardar pregunta antes con el diálogo |
| 4 | Sin valoraciones, el resumen dice «Valoraciones: 0» y «—»; con 4, 3, 5 y 2, 3, 3, «Valoraciones: 2» y «Global: 3.3»; con el peso de Docente en 3, «Global: 3.2» |
| 5 | Al cerrar y volver a abrir, siguen las valoraciones y los pesos |
| 6 | En la Pixel Tablet, el resumen va en dos columnas; **Compartir** abre el selector de apps |
| 7 | Las publicadas dicen 3.8, 4.4 y «error (código 404)», y se recargan con **Recargar** y al agitar; en modo avión, «Sin conexión: no se ha recargado» |
| 8 | **Centro** dice si se está en el centro, con su mapa, y sin permiso de ubicación no deja guardar |
| 9 | El recordatorio llega a los 10 segundos, también con la app cerrada |
| 10 | Al guardar, suena el «ding» y la estrella crece |
| 11 | `.\gradlew.bat assembleDebug` genera el APK, y Logcat, con `tag:valora`, muestra los pasos de guardar, las publicadas, el centro y el recordatorio |
| 12 | Sabes decir en qué archivo y en qué función está cada cosa, y qué habría que tocar para añadir una categoría |

## Calificación

valora es una actividad más: cuenta en la nota de actividades (**A**), como las demás.

- **Instalada:** valora está en `C:\dam\pmdm\valora`, se ejecuta en el emulador y cumple la lista final de comprobaciones. Se comprueba en el ordenador de cada estudiante en la semana 14: no se entrega ningún archivo.
- **Entendida:** los cuestionarios de cada unidad, C1 a C4, tienen preguntas sobre lo que se ha añadido a valora en sus semanas.
- **El proyecto integrado:** la ampliación en equipo de la semana 13 está en el ordenador de cada miembro y se defiende en la semana 14, con la lista de comprobaciones de la semana 13.
- Los exámenes parciales preguntan por valora: el **P1**, por lo hecho hasta la semana 6; el **P2**, por todo. La prueba práctica del examen final (**F**) es una ampliación de valora.
