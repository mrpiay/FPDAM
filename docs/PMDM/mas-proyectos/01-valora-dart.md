# PMDM · Más proyectos · ValoraDart: las valoraciones publicadas, en la consola y en Dart

**Para descargar:** el [proyecto terminado](01-valora-dart.zip), con la carpeta `valora-dart` (`bin`, `lib`, `pubspec.yaml`, `analysis_options.yaml` y `.gitignore`), para compararlo con el propio al final. No trae lo que se crea al descargar los paquetes o al ejecutar (`.dart_tool` y `pubspec.lock`): se vuelve a crear con `dart pub get`. Para no pisar la carpeta propia, se descomprime aparte, por ejemplo en `C:\dam\pmdm\terminado`.

## Introducción

Está fuera del plan de la evaluación y no se califica: es para practicar más. Se puede hacer al terminar la semana 7 del plan, con la asincronía y los datos de Internet ya vistos.

**ValoraDart** (el programa **`valora-dart`**) es un programa de **consola** escrito en **Dart**: descarga de Internet las valoraciones anónimas de cada evaluación y muestra cuántas hay, su media, sus estrellas y cuántas veces se ha dado cada nota. Son las mismas valoraciones, en los mismos archivos JSON, que salen como «publicadas» en el [proyecto valora, semana 9](../1a-evaluacion/proyectos/valora/guia.md#semana-9--las-publicadas-agitar-y-el-centro-en-un-mapa).

No tiene pantallas a propósito: así se ve **el lenguaje Dart solo**, sin widgets, con lo que después usa cualquier app de Flutter: variables y tipos, *null safety*, listas y mapas, funciones, clases, y `Future`, `async` y `await` para descargar. Al final, en **Para ampliar**, están los mismos tipos de datos en Kotlin, Dart y Java, lado a lado.

Al ejecutarlo, en la terminal sale esto:

```
=== valora-dart ===

Evaluación 1: 13 valoraciones
  Media: 3.8  ****-
  5 | ###           3
  4 | ######        6
  3 | ###           3
  2 | #             1
  1 |               0

Evaluación 2: 13 valoraciones
  Media: 4.4  ****-
  5 | ######        6
  4 | ######        6
  3 | #             1
  2 |               0
  1 |               0

Evaluación 3: sin archivo (404)
```

| Nº | Requisito |
|---|---|
| R1 | Descarga las valoraciones de la 1ª, la 2ª y la 3ª evaluación, una detrás de otra |
| R2 | De cada evaluación con valoraciones, muestra cuántas hay, la **media** con un decimal y sus **estrellas**: un `*` por estrella y un `-` por cada una que falta, hasta 5. Las estrellas son la media redondeada: 3.8 da `****-` |
| R3 | Debajo, de la nota 5 a la 1, cuántas veces se ha dado cada una, con una barra de `#` tan larga como las veces |
| R4 | Si el archivo de una evaluación no existe (404), lo dice y pasa a la siguiente |
| R5 | Si la descarga falla (sin conexión, error del servidor), escribe el motivo y sigue: el programa no se cierra |

**Los datos.** Hay un archivo JSON por evaluación, `valora1.json`, `valora2.json`…, en la misma carpeta de GitHub (la **URL base**). Cada uno es una lista de valoraciones anónimas, con un número (`id`) y la nota de 1 a 5 (`nota`): `[{"id": 1, "nota": 4}, {"id": 2, "nota": 5}, …]`. Hay `valora1.json` y `valora2.json`, con 13 valoraciones cada uno; `valora3.json` no existe, y así se ve qué pasa con un 404. Para ver uno, abre [valora1.json](https://raw.githubusercontent.com/mrpiay/NTFOR_DAM2627_PMDM/main/valora/ejemplo/valora1.json) en el navegador.

**Los archivos.** El código se reparte en tres, cada uno con un trabajo:

| Archivo | Qué contiene | Paso |
|---|---|---|
| `lib/valoracion.dart` | Los **datos y los cálculos**: las clases `Valoracion` y `Evaluacion` y la función `estrellas`. No descarga ni escribe nada | 3 |
| `lib/servicio_valora.dart` | La **descarga**: la URL base y la función `descargar`, con el paquete `http` | 4 |
| `bin/valora_dart.dart` | El **programa**: `main`, que descarga y escribe, y `mostrar` | 5 |

En un proyecto de Dart, `bin` guarda lo que se ejecuta y `lib`, la **biblioteca**: el código que se usa desde otros archivos con `import 'package:valora_dart/…';`.

Esta guía está probada con estas versiones, en Windows 11:

```
Dart 3.14.0 (el que trae Flutter 3.50.1), paquete http 1.7.0
```

### El flujo

Cada vez que se ejecuta `dart run` pasa esto, en este orden:

1. **`main` recorre las evaluaciones** 1, 2 y 3 con un `for`.
2. **Para cada una, llama a `descargar(numero)` y espera** (`await`) su resultado.
3. **`descargar` pide el archivo** (`urlBase` + `valora1.json`) con `http.get` y espera la respuesta del servidor.
4. **Según el código de la respuesta:** con **404** devuelve `null`; con otro que no sea **200**, lanza una excepción; con 200, `jsonDecode` convierte el texto en una lista de mapas, y cada mapa se convierte en una `Valoracion`.
5. **De vuelta en `main`:** si es `null`, escribe «sin archivo (404)»; si no, crea una `Evaluacion` con la lista y la escribe con `mostrar`, que le pide su `total`, su `media` y su `recuento`.
6. **Si algo lanza una excepción** (sin conexión, error del servidor), el `catch` de `main` la recoge, escribe el motivo y el `for` sigue con la siguiente evaluación.

```
main ──► descargar(1) ──► http.get(valora1.json) ──► 200 ──► jsonDecode ──► List<Valoracion> ──► mostrar
     ──► descargar(2) ──► …
     ──► descargar(3) ──► http.get(valora3.json) ──► 404 ──► null ──► «sin archivo (404)»
                                    │
                                    └─► sin conexión o error ──► excepción ──► catch de main ──► el motivo, y sigue
```

Los «Comprueba que…» de cada paso comprueban este flujo con `dart run`: cada paso termina con un programa que funciona y enseña algo en la consola.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear el proyecto `valora-dart`

**Qué se consigue.** El proyecto `valora-dart`, creado con `dart create` y ejecutando su ejemplo.

**Lo que hay que saber.**

- El SDK de Flutter de `C:\dam\flutter` trae **Dart**: con `C:\dam\flutter\bin` en el `Path` ya funcionan `flutter` y `dart` ([UD2, apartado 12](../1a-evaluacion/UD2-aplicaciones-e-interfaces/apuntes.md#12-flutter-la-misma-idea-en-dart)). Si no está instalado, se instala como en el [paso 1 de A28 · Flutter](../1a-evaluacion/UD2-aplicaciones-e-interfaces/actividades/A28-flutter.md#paso-1--flutter-y-vs-code).
- `dart create -t console` crea un programa para la **terminal**, sin pantallas: para eso está Flutter, que es el *framework* de interfaces que se programa en Dart. **Dart** es el lenguaje; **Flutter**, lo que se usa con él para hacer interfaces.
- El nombre del paquete de Dart va en minúsculas y con `_`: si la carpeta es `valora-dart`, `dart create` llama al paquete `valora_dart`, igual que `estrellas_flutter` en la carpeta `estrellas-flutter` ([UD2, apartado 12](../1a-evaluacion/UD2-aplicaciones-e-interfaces/apuntes.md#12-flutter-la-misma-idea-en-dart)).
- `dart run`, en la carpeta del proyecto, ejecuta `bin/valora_dart.dart`. La primera vez lo compila y tarda unos segundos.

**Qué hay que hacer.**

1. En PowerShell, una línea cada vez:

   ```powershell
   dart --version
   New-Item -ItemType Directory -Force C:\dam\pmdm
   cd C:\dam\pmdm
   dart create -t console valora-dart
   code valora-dart
   ```

   | Orden | Qué hace |
   |---|---|
   | `dart --version` | Muestra la versión de Dart: comprueba que está en el `Path` |
   | `New-Item -ItemType Directory -Force C:\dam\pmdm` | Crea la carpeta de los proyectos, si no existe (si existe, no hace nada) |
   | `dart create -t console valora-dart` | Crea el proyecto en la carpeta `valora-dart`, con la plantilla `console` |
   | `code valora-dart` | Abre la carpeta en VS Code |

   La primera vez que se usa `dart` sale un aviso largo sobre el envío de estadísticas de uso (*analytics*): es informativo, no hay que hacer nada. Si VS Code pregunta si confías en los autores de la carpeta, **Yes, I trust the authors**.
2. En VS Code, abre la terminal (`Ctrl + ñ`) y ejecuta el ejemplo de la plantilla:

   ```powershell
   dart run
   ```

**Comprueba que…**

- `dart --version` empieza por `Dart SDK version: 3.14.0` (o una versión posterior);
- `dart create` termina con `Created project valora_dart in valora-dart!`;
- en el Explorador de VS Code están `bin/valora_dart.dart`, `lib/valora_dart.dart`, `test/valora_dart_test.dart` y `pubspec.yaml`, y en `pubspec.yaml` pone `name: valora_dart`;
- `dart run` escribe `Hello world: 42!`.

**Si falla…** Si `dart` no se reconoce, falta `C:\dam\flutter\bin` en el `Path`, o la terminal se abrió antes de añadirlo: ciérrala y abre otra.

---

## Paso 2 · La librería `http`

**Qué se consigue.** El paquete `http` apuntado en `pubspec.yaml` y descargado, para pedir los archivos al servidor.

**Lo que hay que saber.**

- Lo que no trae Dart se busca en [pub.dev](https://pub.dev), el catálogo de paquetes de Dart y Flutter, y se apunta en `pubspec.yaml`, en `dependencies` ([UD2, apartado 12](../1a-evaluacion/UD2-aplicaciones-e-interfaces/apuntes.md#12-flutter-la-misma-idea-en-dart)).
- `dart pub add nombre` lo apunta y lo descarga en un solo paso; `dart pub remove nombre`, lo quita.
- El paquete **`http`** hace la petición GET con `http.get` y da el código de la respuesta y su contenido ([UD3, apartado 5](../1a-evaluacion/UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json)). Para convertir el JSON no hace falta ningún paquete: `jsonDecode` viene con Dart, en `dart:convert`.

**Qué hay que hacer.**

1. En la terminal de VS Code, en `C:\dam\pmdm\valora-dart`:

   ```powershell
   dart pub add http
   dart pub remove path
   dart run
   ```

   `dart pub remove path` quita un paquete que la plantilla apunta y que este programa no usa. `pubspec.yaml` queda así:

   ```yaml
   name: valora_dart
   description: A sample command-line application.
   version: 1.0.0
   # repository: https://github.com/my_org/my_repo

   environment:
     sdk: ^3.14.0

   # Add regular dependencies here.
   dependencies:
     http: ^1.7.0
   dev_dependencies:
     lints: ^6.0.0
     test: ^1.25.6
   ```

   | Parte | Qué es |
   |---|---|
   | `name` | El nombre del paquete: el que va en los `import 'package:valora_dart/…'` |
   | `environment: sdk:` | Las versiones de Dart con las que funciona: `^3.14.0` es «3.14.0 o posterior, pero 3.x» |
   | `dependencies` | Las librerías que usa el programa: `http` |
   | `dev_dependencies` | Las que solo se usan al programar: `lints` (avisos de estilo) y `test` (pruebas) |

**Comprueba que…** `dart pub add http` termina con `+ http 1.7.0` (o una versión posterior) y `Changed 1 dependency!`, en `pubspec.yaml` está `http` en `dependencies` y no `path`, y `dart run` sigue escribiendo `Hello world: 42!`.

---

## Paso 3 · Las clases

**Qué se consigue.** `lib/valoracion.dart`, con los datos y los cálculos, probado con tres valoraciones escritas a mano, sin descargar nada.

**Lo que hay que saber.**

- Una clase de Dart se escribe como en Java, sin `new` al crear el objeto. Los campos `final` no cambian después de crearlo, como los de un widget ([UD2, apartado 12](../1a-evaluacion/UD2-aplicaciones-e-interfaces/apuntes.md#12-flutter-la-misma-idea-en-dart)).
- **Constructores.** `Valoracion({required this.id, required this.nota})` tiene **argumentos con nombre** (se crea con `Valoracion(id: 1, nota: 4)`), los que más usa Flutter. `Evaluacion(this.numero, this.valoraciones)` es el **constructor simplificado**: los argumentos van directos a los campos. Dart no tiene sobrecarga de constructores; en su lugar hay **constructores con nombre**, como `Valoracion.fromJson(…)`, que crea el objeto a partir de un mapa (un objeto del JSON ya leído).
- Un **getter** (`get`) es un método que se usa como un campo, sin paréntesis: `evaluacion.total`. Se calcula cada vez que se pide, así que nunca queda desactualizado.
- ***Null safety*.** Una variable no puede valer `null`, salvo que su tipo lleve `?`, como la función de validar del formulario, que devuelve `String?` ([UD2, apartado 6](../1a-evaluacion/UD2-aplicaciones-e-interfaces/apuntes.md#6-formularios-validar-al-enviar)). Sin valoraciones no hay media: por eso `media` es `double?`. Y `!` dice «aquí no es `null`, seguro».
- En Dart, `/` siempre da un `double`, aunque los dos números sean `int` (la división entera es `~/`), y un texto por un número lo repite: `'*' * 4` es `'****'`.

**Qué hay que hacer.**

1. En el Explorador, clic derecho sobre `lib` → **New File…** → `valoracion.dart`, con el contenido del desplegable.

<details>
<summary><code>lib/valoracion.dart</code></summary>

```dart
// Las clases de valora-dart: una valoración y las valoraciones de una evaluación.
// Aquí no se descarga ni se escribe nada: solo datos y cálculos.

/// Una valoración: un número para distinguirla y una nota del 1 al 5.
/// Es lo que hay en cada elemento de los archivos JSON: { "id": 1, "nota": 4 }
class Valoracion {
  final int id;
  final int nota;

  // Constructor con argumentos con nombre y obligatorios (required)
  Valoracion({required this.id, required this.nota});

  // Constructor con nombre: crea la valoración a partir de un mapa, el JSON ya leído.
  // Las propiedades se inicializan después de los dos puntos, separadas por comas
  Valoracion.fromJson(Map<String, dynamic> json)
      : id = json['id'] as int,
        nota = json['nota'] as int;

  // Lo que se escribe al hacer print(valoracion)
  @override
  String toString() => 'Valoración $id: $nota';
}

/// Las valoraciones de una evaluación y lo que se calcula con ellas
class Evaluacion {
  final int numero;
  final List<Valoracion> valoraciones;

  // Constructor simplificado: los argumentos van directamente a las propiedades
  Evaluacion(this.numero, this.valoraciones);

  // Getter: se usa como una propiedad (evaluacion.total), pero se calcula
  int get total => valoraciones.length;

  // La media, o null si no hay valoraciones: por eso el tipo es double? (nullable)
  double? get media {
    if (valoraciones.isEmpty) {
      return null;
    }
    // map convierte cada valoración en su nota; reduce las suma de dos en dos
    final suma = valoraciones.map((v) => v.nota).reduce((a, b) => a + b);
    return suma / total;
  }

  // Cuántas veces se ha dado cada nota, de la 5 a la 1: {5: 3, 4: 6, 3: 3, 2: 1, 1: 0}
  Map<int, int> get recuento {
    final veces = {5: 0, 4: 0, 3: 0, 2: 0, 1: 0};
    for (final valoracion in valoraciones) {
      veces[valoracion.nota] = veces[valoracion.nota]! + 1;
    }
    return veces;
  }
}

/// Cinco caracteres: un * por cada estrella y un - por cada una que falta.
/// Las estrellas son la media redondeada a un entero: 3.8 → "****-"
String estrellas(double media) {
  final llenas = media.round();
  return '*' * llenas + '-' * (5 - llenas);
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `final int id;` | Un campo que no cambia después de crear el objeto |
| `Valoracion.fromJson(Map<String, dynamic> json)` | Constructor con nombre que recibe un mapa. `dynamic` es «de cualquier tipo»: en un JSON, los valores pueden ser números, textos… |
| `: id = json['id'] as int, nota = …` | La inicialización, después de los dos puntos. `json['id']` lee del mapa el valor de la clave `id`, y `as int` dice que es un entero |
| `@override String toString() => …` | Lo que escribe `print(valoracion)`. Con `=>`, una **función flecha**: una sola expresión, sin llaves ni `return` |
| `int get total => valoraciones.length;` | Un getter: se usa como `evaluacion.total` |
| `valoraciones.map((v) => v.nota)` | Saca la nota de cada valoración: de `[Valoración 1: 4, …]` a `(4, 5, 3)`. `(v) => v.nota` es una función sin nombre |
| `.reduce((a, b) => a + b)` | Junta los elementos de dos en dos sumándolos: `4 + 5 = 9`, `9 + 3 = 12`. Con una lista vacía falla (`Bad state: No element`): por eso antes se mira `isEmpty` |
| `{5: 0, 4: 0, 3: 0, 2: 0, 1: 0}` | Un **mapa** de nota a veces, todas a 0. Guarda el orden en que se escriben las claves: de la 5 a la 1 |
| `veces[valoracion.nota]! + 1` | Leer de un mapa da `int?` (la clave podría no estar), y `!` dice que aquí está seguro |
| `media.round()` | Redondea al entero más cercano: 3.8 → 4 |

2. Abre `bin/valora_dart.dart` y sustituye todo su contenido por esta prueba, que crea una evaluación con tres valoraciones escritas a mano y escribe lo que calcula:

<details>
<summary><code>bin/valora_dart.dart</code> (prueba del paso 3)</summary>

```dart
import 'package:valora_dart/valoracion.dart';

// Prueba de las clases, sin descargar nada: tres valoraciones escritas a mano
void main() {
  final evaluacion = Evaluacion(1, [
    Valoracion(id: 1, nota: 4),
    Valoracion(id: 2, nota: 5),
    Valoracion(id: 3, nota: 3),
  ]);
  print(evaluacion.valoraciones);
  print('total: ${evaluacion.total}');
  print('media: ${evaluacion.media}');
  print('recuento: ${evaluacion.recuento}');
  print('estrellas: ${estrellas(evaluacion.media!)}');
}
```

</details>

3. Borra el ejemplo de la plantilla, que ya no se usa: en el Explorador, clic derecho sobre `lib/valora_dart.dart` → **Delete**, y lo mismo con la carpeta `test`.
4. En la terminal:

   ```powershell
   dart analyze
   dart run
   ```

**Comprueba que…** `dart analyze` dice `No issues found!` y `dart run` escribe:

```
[Valoración 1: 4, Valoración 2: 5, Valoración 3: 3]
total: 3
media: 4.0
recuento: {5: 1, 4: 1, 3: 1, 2: 0, 1: 0}
estrellas: ****-
```

La primera línea la escribe `toString` de cada valoración; `media` es `12 / 3`, que en Dart da `4.0`, un `double`.

**Si falla…** Si sale `A value of type 'int?' can't be assigned…` o algo parecido en `recuento`, falta el `!`: sin él no compila, porque a un `int?` no se le puede sumar 1. Si `dart analyze` da errores en `test/valora_dart_test.dart`, falta borrar la carpeta `test`.

---

## Paso 4 · La descarga

**Qué se consigue.** `lib/servicio_valora.dart`, que pide cada archivo JSON al servidor y lo convierte en una lista de `Valoracion`, probado con la 1ª y la 3ª evaluación.

**Lo que hay que saber.**

- Pedir un archivo a un servidor tarda, y no se sabe cuánto. La función devuelve un **`Future`**, un resultado que llegará, y dentro de una función **`async`**, **`await`** lo espera sin bloquear el programa ([UD3, apartado 4](../1a-evaluacion/UD3-persistencia-y-servicios/apuntes.md#4-lo-que-tarda-asincronía) y [UD2, apartado 12](../1a-evaluacion/UD2-aplicaciones-e-interfaces/apuntes.md#12-flutter-la-misma-idea-en-dart)).
- La respuesta trae un **código**: 200, correcto; 404, no existe; otros, error. Si no hay conexión, no llega respuesta y `http.get` lanza un `ClientException` ([UD3, apartado 5](../1a-evaluacion/UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json)).
- `jsonDecode` convierte el texto JSON en objetos de Dart: una lista (`List`) de mapas (`Map<String, dynamic>`). Cada mapa se convierte en una `Valoracion` con `fromJson`.
- `descargar` devuelve `Future<List<Valoracion>?>`: el `Future` porque la lista llega más tarde, y el `?` porque, con un 404, no hay lista (`null`). Un 404 no es un error: la 3ª evaluación todavía no tiene archivo.
- `http.get` pide un `Uri`, no un texto: `Uri.parse` convierte la dirección y la separa en sus partes (`https`, el servidor y la ruta). Toda URL (*Uniform Resource Locator*) es un URI (*Uniform Resource Identifier*), y Dart tiene una sola clase, `Uri`, para los dos.

**Qué hay que hacer.**

1. Crea `lib/servicio_valora.dart` con el contenido del desplegable. Los `import` de paquetes van escritos en el código: el de `dart:convert`, el de `http` con el prefijo `http` y el de las clases del paso 3.

<details>
<summary><code>lib/servicio_valora.dart</code></summary>

```dart
// La descarga de las valoraciones, con el paquete http.
import 'dart:convert';

import 'package:http/http.dart' as http;

import 'valoracion.dart';

/// La carpeta de GitHub con los archivos valora1.json, valora2.json…
/// Son las mismas valoraciones de ejemplo que usa la miniapp descarga de la UD3
const urlBase =
    'https://raw.githubusercontent.com/mrpiay/NTFOR_DAM2627_PMDM/main/valora/ejemplo/';

/// Descarga las valoraciones de una evaluación.
/// Es asíncrona: devuelve un Future, que se resuelve cuando llega la respuesta.
/// El resultado es la lista de valoraciones, o null si el archivo no existe (404)
Future<List<Valoracion>?> descargar(int evaluacion) async {
  final url = Uri.parse('${urlBase}valora$evaluacion.json');
  // await: espera a que llegue la respuesta del servidor antes de seguir
  final respuesta = await http.get(url);

  if (respuesta.statusCode == 404) {
    return null; // esa evaluación aún no tiene archivo
  }
  if (respuesta.statusCode != 200) {
    throw Exception('error del servidor (${respuesta.statusCode})');
  }

  // jsonDecode convierte el texto JSON en objetos de Dart: aquí, una lista de mapas
  final lista = jsonDecode(respuesta.body) as List;
  // Cada mapa se convierte en una Valoracion con el constructor fromJson
  return lista
      .map((elemento) => Valoracion.fromJson(elemento as Map<String, dynamic>))
      .toList();
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `import 'dart:convert';` | La biblioteca de Dart con `jsonDecode`. Las que empiezan por `dart:` vienen con Dart |
| `import 'package:http/http.dart' as http;` | El paquete `http`, con el prefijo `http`: sus funciones se escriben `http.get(…)` |
| `const urlBase = '…';` | La URL base: un valor fijo desde que se compila |
| `Future<List<Valoracion>?> descargar(int evaluacion) async` | Una función asíncrona: su `Future` dará la lista o `null` |
| `'${urlBase}valora$evaluacion.json'` | **Interpolación**: `$evaluacion` mete el valor en el texto; con llaves, `${urlBase}`, cuando lo que sigue podría confundirse con el nombre |
| `await http.get(url)` | Pide el archivo y espera la respuesta |
| `throw Exception('…')` | Lanza una excepción: la función termina ahí, y quien la llamó la recibe en su `catch` |
| `jsonDecode(respuesta.body) as List` | `respuesta.body` es el texto del archivo; `jsonDecode` lo convierte en una lista |
| `.map(…).toList()` | Convierte cada mapa en una `Valoracion`; `map` da un `Iterable`, y `toList` lo pasa a lista |

2. Sustituye todo el contenido de `bin/valora_dart.dart` por esta prueba, que descarga la 1ª evaluación, que existe, y la 3ª, que no:

<details>
<summary><code>bin/valora_dart.dart</code> (prueba del paso 4)</summary>

```dart
import 'package:valora_dart/servicio_valora.dart';

// Prueba de la descarga: la 1ª evaluación, que existe, y la 3ª, que no
Future<void> main() async {
  print(await descargar(1));
  print(await descargar(3));
}
```

</details>

3. En la terminal, `dart analyze` y `dart run`.

**Comprueba que…** `dart analyze` dice `No issues found!` y `dart run` escribe las 13 valoraciones de la 1ª evaluación, cada una con su `toString`, y después `null`, porque `valora3.json` no existe:

```
[Valoración 1: 4, Valoración 2: 5, Valoración 3: 3, Valoración 4: 4, Valoración 5: 2, Valoración 6: 5, Valoración 7: 4, Valoración 8: 3, Valoración 9: 4, Valoración 10: 5, Valoración 11: 3, Valoración 12: 4, Valoración 13: 4]
null
```

**Si falla…** Si sale `Target of URI doesn't exist: 'package:http/http.dart'`, falta el paquete: `dart pub add http` en la carpeta del proyecto (paso 2).

---

## Paso 5 · El programa principal

**Qué se consigue.** `valora-dart` terminado: descarga las tres evaluaciones y escribe el resumen de cada una (R1 a R5).

**Lo que hay que saber.**

- `main` también puede ser `async`, y entonces devuelve `Future<void>`: así puede esperar con `await` a cada descarga, una detrás de otra ([UD3, apartado 4](../1a-evaluacion/UD3-persistencia-y-servicios/apuntes.md#4-lo-que-tarda-asincronía) y [UD2, apartado 12](../1a-evaluacion/UD2-aplicaciones-e-interfaces/apuntes.md#12-flutter-la-misma-idea-en-dart)).
- `try { … } catch (e) { … }` recoge cualquier excepción del `try` (la de `descargar` o la de `http.get` sin conexión): el programa escribe el motivo y el `for` sigue ([UD3, apartado 5](../1a-evaluacion/UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json)).
- El **ternario** `condición ? a : b`, como en Java. En `media == null ? '-' : media.toStringAsFixed(1)`, la segunda parte solo se ejecuta si `media` no es `null`, y Dart lo sabe: ahí `media` ya es `double` y no hace falta `!` (*promoción de tipos*).
- `forEach((nota, veces) { … })` recorre un mapa: para cada pareja, una función sin nombre recibe la clave y el valor.

**Qué hay que hacer.**

1. Sustituye todo el contenido de `bin/valora_dart.dart` por el del desplegable.

<details>
<summary><code>bin/valora_dart.dart</code></summary>

```dart
// valora-dart: descarga las valoraciones de cada evaluación y muestra
// su media, sus estrellas y el recuento de cada nota, en la consola.
import 'package:valora_dart/servicio_valora.dart';
import 'package:valora_dart/valoracion.dart';

// main es async porque espera (await) a cada descarga
Future<void> main() async {
  print('=== valora-dart ===');

  for (var numero = 1; numero <= 3; numero++) {
    try {
      final valoraciones = await descargar(numero);
      if (valoraciones == null) {
        print('\nEvaluación $numero: sin archivo (404)');
      } else {
        mostrar(Evaluacion(numero, valoraciones));
      }
    } catch (e) {
      // Sin conexión, o con un error del servidor, el programa avisa y sigue
      print('\nEvaluación $numero: no se ha podido descargar ($e)');
    }
  }
}

/// Escribe el resumen de una evaluación
void mostrar(Evaluacion evaluacion) {
  final media = evaluacion.media;
  print('\nEvaluación ${evaluacion.numero}: ${evaluacion.total} valoraciones');

  // El operador ternario: si no hay media, una raya
  final textoMedia = media == null ? '-' : media.toStringAsFixed(1);
  final textoEstrellas = media == null ? '' : estrellas(media);
  print('  Media: $textoMedia  $textoEstrellas');

  // Una barra de # por cada nota, tan larga como las veces que se ha dado
  evaluacion.recuento.forEach((nota, veces) {
    final barra = '#' * veces;
    print('  $nota | ${barra.padRight(evaluacion.total)} $veces');
  });
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `import 'package:valora_dart/…';` | Los archivos de `lib`, con el nombre del paquete (el `name` de `pubspec.yaml`) |
| `for (var numero = 1; numero <= 3; numero++)` | Las tres evaluaciones. `var` deduce el tipo: `int` |
| `final valoraciones = await descargar(numero);` | Espera la descarga. `final`: no se vuelve a asignar |
| `final media = evaluacion.media;` | Pide la media una sola vez: el getter calcula cada vez que se usa |
| `media.toStringAsFixed(1)` | La media como texto, con un decimal: `3.8` |
| `barra.padRight(evaluacion.total)` | Rellena la barra con espacios hasta ese ancho: así los números de la derecha quedan en columna |

2. En la terminal, `dart analyze` y `dart run`.

**Comprueba que…** `dart analyze` dice `No issues found!` y `dart run` escribe lo mismo que la salida de la introducción: la 1ª evaluación con 13 valoraciones, media **3.8**, `****-` y las barras 3, 6, 3, 1 y 0; la 2ª, con media **4.4** y 6, 6, 1, 0 y 0; y `Evaluación 3: sin archivo (404)`.

**Si falla…** Si sale `Target of URI doesn't exist: 'package:valora_dart/…'`, el archivo no está en `lib` o el `name` de `pubspec.yaml` no es `valora_dart`.

---

## Paso 6 · Probar los errores

**Qué se consigue.** Ver que `valora-dart` no se cierra cuando la descarga falla (R4 y R5) y leer qué escribe en cada caso.

**Lo que hay que saber.**

- Sin conexión, o con un servidor que no existe, no llega respuesta: `http.get` lanza un `ClientException`, con el motivo (`Failed host lookup`: no se encuentra el servidor) ([UD3, apartado 5](../1a-evaluacion/UD3-persistencia-y-servicios/apuntes.md#5-datos-de-internet-http-y-json)).
- Con un archivo que no existe, el servidor sí responde, con un 404: `descargar` devuelve `null` y no hay excepción.
- `$e`, dentro del texto, escribe la excepción con su `toString`: el tipo y el motivo.

**Qué hay que hacer.**

1. **Un servidor que no existe.** En `lib/servicio_valora.dart`, cambia en `urlBase` `githubusercontent.com` por `githubusercontent.cmo` y ejecuta `dart run`.
2. **Una carpeta que no existe.** Deja otra vez `githubusercontent.com`, cambia `valora/ejemplo/` por `valora/ejemplos/` y ejecuta `dart run`.
3. Deja la URL base como estaba y ejecuta `dart run` otra vez.

**Comprueba que…**

- con el servidor mal escrito, en las tres evaluaciones sale `no se ha podido descargar` con un `ClientException`, y el programa termina normalmente. La primera queda así (en una sola línea):

  ```
  Evaluación 1: no se ha podido descargar (ClientException with SocketException: Failed host lookup: 'raw.githubusercontent.cmo' (OS Error: No such host is known, errno = 11001), uri=https://raw.githubusercontent.cmo/mrpiay/NTFOR_DAM2627_PMDM/main/valora/ejemplo/valora1.json)
  ```

  Sin conexión a Internet sale el mismo tipo de mensaje, `ClientException`, porque tampoco se llega al servidor;
- con la carpeta mal escrita, las tres evaluaciones dicen `sin archivo (404)`: el servidor responde, pero los archivos no existen;
- con la URL base correcta, vuelve a salir la salida de la introducción.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `dart` no se reconoce | Falta `C:\dam\flutter\bin` en el `Path`, o la terminal se abrió antes de añadirlo: abre otra (paso 1) |
| `Target of URI doesn't exist: 'package:http/http.dart'` | Falta el paquete: `dart pub add http` en la carpeta del proyecto (paso 2) |
| `Target of URI doesn't exist: 'package:valora_dart/…'` | El `name` de `pubspec.yaml` no es `valora_dart`, o el archivo no está en `lib` (paso 5) |
| `dart analyze` da errores en `test/valora_dart_test.dart` o en `lib/valora_dart.dart` | Es el ejemplo de la plantilla: bórralo (paso 3) |
| `The method '…' isn't defined` o algo en rojo | Un nombre mal escrito: Dart distingue mayúsculas de minúsculas. Compara con el código del desplegable |
| `A value of type 'int?' can't be assigned…` o `can't be unconditionally invoked because the receiver can be 'null'` | Es *null safety*: falta un `!` o comprobar el `null` (paso 3 y paso 5) |
| Sale `Instance of 'Future<…>'` en lugar de la lista | Falta el `await` delante de `descargar` |
| Sale «no se ha podido descargar» con conexión | La URL base está mal escrita: ábrela en el navegador con `valora1.json` al final (paso 6) |
| Las tildes salen mal («EvaluaciÃ³n») | La terminal no está en UTF-8. En la terminal de VS Code se ven bien; en otra, ejecuta antes `chcp 65001` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `dart --version` da 3.14.0 o posterior, y el ejemplo de `dart create` escribe `Hello world: 42!` (paso 1) |  |
| `http` está en `dependencies` de `pubspec.yaml`, y `path` no (paso 2) |  |
| La prueba de las clases escribe `media: 4.0` y `estrellas: ****-` (paso 3) |  |
| La prueba de la descarga escribe las 13 valoraciones de la 1ª evaluación y `null` (paso 4) |  |
| `dart run` escribe las medias 3.8 y 4.4 y `Evaluación 3: sin archivo (404)` (paso 5) |  |
| Con la URL mal escrita, sale `ClientException` o `sin archivo (404)` y el programa termina normalmente (paso 6) |  |
| `dart analyze` dice `No issues found!` con el proyecto terminado |  |

---

## Hazlo tú

Un cambio pequeño para comprobar que se ha entendido el código. Se hace **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable, para comprobarla después.

**Enunciado.** Añade a `Evaluacion` un getter `aprobadas`, con cuántas valoraciones tienen un 3 o más, y haz que `mostrar` lo escriba debajo de la media.

**Pista.** Es como `total`, pero contando solo algunas: en Dart, filtrar una lista es `where`, que recibe una función que dice si cada elemento se queda, y `.length` cuenta los que quedan.

**Debe salir**, con `dart run`, en la 1ª evaluación `  Con 3 o más: 12 de 13`, y en la 2ª, `  Con 3 o más: 13 de 13`:

```
Evaluación 1: 13 valoraciones
  Media: 3.8  ****-
  Con 3 o más: 12 de 13
  5 | ###           3
```

<details>
<summary>Solución</summary>

En `lib/valoracion.dart`, dentro de `Evaluacion`, debajo de `total`:

```dart
  // Cuántas valoraciones tienen un 3 o más
  int get aprobadas => valoraciones.where((v) => v.nota >= 3).length;
```

En `bin/valora_dart.dart`, en `mostrar`, debajo del `print` de la media:

```dart
  print('  Con 3 o más: ${evaluacion.aprobadas} de ${evaluacion.total}');
```

- `where` deja las valoraciones con `v.nota >= 3`; en la 1ª evaluación sobra solo la del 2.
- Es un getter, como `total` y `media`: se calcula cuando se pide, y `mostrar` no sabe cómo.

</details>

---

## Más práctica

Tres ejercicios cortos sobre el proyecto terminado. Primero se hacen sin mirar; la respuesta está en el desplegable. Después, se deja el código como estaba.

### 1. Sin `await`

En `main`, antes del `for`, añade `print(descargar(1));` y ejecuta `dart run`. ¿Qué escribe esa línea, y por qué no es la lista?

<details>
<summary>Respuesta</summary>

Escribe `Instance of 'Future<List<Valoracion>?>'`. Sin `await`, `descargar(1)` devuelve el `Future` al momento, antes de que llegue la respuesta, y `print` escribe ese objeto, no la lista. Con `print(await descargar(1));` sale la lista, como en la prueba del paso 4.

</details>

### 2. Una evaluación sin valoraciones

En `main`, antes del `for`, añade `mostrar(Evaluacion(4, []));` y ejecuta `dart run`. ¿Qué sale en la media y en las barras, y qué parte del código lo decide?

<details>
<summary>Respuesta</summary>

```
Evaluación 4: 0 valoraciones
  Media: -  
  5 |  0
  4 |  0
  3 |  0
  2 |  0
  1 |  0
```

Con la lista vacía, `media` devuelve `null` (por eso es `double?`) y el ternario de `mostrar` escribe `-` y ninguna estrella. Sin el `if (valoraciones.isEmpty)`, `reduce` fallaría con `Bad state: No element`. Las barras están vacías porque todas las veces son 0.

</details>

### 3. Un ejecutable

En la terminal, en la carpeta del proyecto:

```powershell
dart compile exe bin/valora_dart.dart
.\bin\valora_dart.exe
```

¿Qué crea la primera orden, y qué diferencia hay con `dart run`?

<details>
<summary>Respuesta</summary>

Crea `bin\valora_dart.exe` (termina con `Generated: …\bin\valora_dart.exe`), y al ejecutarlo sale lo mismo que con `dart run`. `dart run` compila y ejecuta en la máquina virtual de Dart cada vez; `dart compile exe` compila **antes**, a código nativo de Windows, y el `.exe` funciona en otro ordenador sin Dart instalado. Después, borra el `.exe`: no forma parte del código.

</details>

---

## Para ampliar

### Kotlin, Dart y Java, lado a lado

Los tres lenguajes de los proyectos `valora`: **Java**, el de `valora` de PROG; **Kotlin**, el de `valora` de PMDM ([su guía](../1a-evaluacion/proyectos/valora/guia.md)); y **Dart**, el de [A28 · Flutter](../1a-evaluacion/UD2-aplicaciones-e-interfaces/actividades/A28-flutter.md) y de este programa. Cada tabla pone lo mismo en los tres, también cuando coincide: así se ve qué se puede dar por sabido y dónde hay que tener cuidado.

**Tipos básicos y división**

| | Java | Kotlin | Dart |
|---|---|---|---|
| Entero, decimal, verdadero o falso, texto | `int`, `double`, `boolean`, `String` | `Int`, `Double`, `Boolean`, `String` | `int`, `double`, `bool`, `String` |
| Un carácter | `char` | `Char` | No tiene: un `String` de una letra |
| ¿Los números son objetos? | No: son primitivos, y en una lista va su clase (`List<Integer>`) | Sí: `7.toDouble()` | Sí: `media.round()` |
| `7 / 2` | `3` | `3` | **`3.5`** |
| División con decimales | `(double) 7 / 2` | `7.toDouble() / 2` | `7 / 2` |
| División entera | `7 / 2` | `7 / 2` | `7 ~/ 2` |

**Variables**

| | Java | Kotlin | Dart |
|---|---|---|---|
| Con el tipo escrito | `int total = 3;` | `var total: Int = 3` | `int total = 3;` |
| Con el tipo deducido | `var total = 3;` | `var total = 3` | `var total = 3;` |
| No se puede reasignar | `final int total = 3;` | `val total = 3` | `final total = 3;` |
| Fija desde que se compila | `static final` | `const val` | `const total = 3;` |

El tipo va delante del nombre en Java y en Dart (`int total`), y detrás en Kotlin (`total: Int`). El `;` es obligatorio en Java y en Dart; en Kotlin no se pone.

**Valores nulos**

| | Java | Kotlin | Dart |
|---|---|---|---|
| Qué puede valer `null` | Cualquier objeto | Solo un tipo con `?`: `String?` | Solo un tipo con `?`: `String?` |
| Llamada segura | No tiene | `nombre?.length` | `nombre?.length` |
| Un valor por si es `null` | `if (nombre == null) …` | `nombre?.length ?: 0` | `nombre?.length ?? 0` |
| «No es `null`, seguro» | No hace falta decirlo | `nombre!!.length` | `nombre!.length` |
| Si al final era `null` | `NullPointerException` | `NullPointerException` | `Null check operator used on a null value` |

En Java, el error salta al ejecutar. En Kotlin y en Dart, el compilador no deja usar un `String?` como un `String` (*null safety*): por eso la media es `Double?` en Kotlin y `double?` en Dart.

**Listas**

| | Java | Kotlin | Dart |
|---|---|---|---|
| Que no cambia | `List.of(4, 5, 3)` | `listOf(4, 5, 3)` | `const [4, 5, 3]` |
| Que cambia | `new ArrayList<>(List.of(4, 5, 3))` | `mutableListOf(4, 5, 3)` | `[4, 5, 3]` |
| Tipo | `List<Integer>` | `List<Int>` y `MutableList<Int>` | `List<int>` |
| Cuántos elementos | `notas.size()` | `notas.size` | `notas.length` |
| El primero | `notas.get(0)` | `notas[0]` | `notas[0]` |
| Añadir a una que no cambia | Al ejecutar: `UnsupportedOperationException` | Al compilar: una `List` no tiene `add` | Al ejecutar: `Unsupported operation: Cannot add to an unmodifiable list` |
| Filtrar | `notas.stream().filter(n -> n >= 4).toList()` | `notas.filter { it >= 4 }` | `notas.where((n) => n >= 4).toList()` |
| Transformar | `notas.stream().map(n -> n * 2).toList()` | `notas.map { it * 2 }` | `notas.map((n) => n * 2).toList()` |

Lo que más cambia es qué lista se puede modificar: en Dart, `[…]` cambia y `const […]` no; en Kotlin, al revés, `listOf` no cambia y `mutableListOf` sí. En Dart, `where` y `map` dan un `Iterable`, que se escribe entre paréntesis, `(4, 5)`; con `.toList()`, `[4, 5]`.

**Mapas y conjuntos**

| | Java | Kotlin | Dart |
|---|---|---|---|
| Crear un mapa | `new LinkedHashMap<>()` y un `put` por pareja | `mutableMapOf(5 to 3, 4 to 6)` | `{5: 3, 4: 6}` |
| Tipo | `Map<Integer, Integer>` | `Map<Int, Int>` | `Map<int, int>` |
| Leer y guardar | `recuento.get(5)` y `recuento.put(5, 4)` | `recuento[5]` y `recuento[5] = 4` | `recuento[5]` y `recuento[5] = 4` |
| Con un valor por defecto | `recuento.getOrDefault(1, 0)` | `recuento[1] ?: 0` | `recuento[1] ?? 0` |
| Recorrerlo | `for (Map.Entry<Integer, Integer> e : recuento.entrySet())` | `for ((nota, veces) in recuento)` | `recuento.forEach((nota, veces) { … })` |
| Se escribe | `{5=3, 4=6, 3=3}` | `{5=3, 4=6, 3=3}` | `{5: 3, 4: 6, 3: 3}` |
| Un conjunto | `new HashSet<>(List.of(4, 5, 4, 3))` → `[3, 4, 5]` | `setOf(4, 5, 4, 3)` → `[4, 5, 3]` | `{4, 5, 4, 3}` → `{4, 5, 3}` |

- Leer una clave da un tipo que puede ser `null` en Kotlin y en Dart (`Int?`, `int?`), aunque la clave esté: por eso `recuento` lleva `!`.
- Los mapas de Kotlin y de Dart guardan el orden en que se añaden las parejas; en Java, un `LinkedHashMap` también, pero un `HashMap` no: con las mismas parejas escribe `{3=3, 4=6, 5=3}`.
- En Dart, las llaves sirven para los dos: con elementos sueltos es un conjunto, con parejas un mapa, y vacías, `{}`, **un mapa**. Un conjunto vacío es `<int>{}`.

**La media, en los tres**

Java, como en `valora-java`: se suma con un bucle y hace falta `(double)` para que la división tenga decimales.

```java
static double media(List<Integer> notas) {
    int suma = 0;
    for (int nota : notas) {
        suma += nota;
    }
    return (double) suma / notas.size();
}
```

Kotlin, como en `valora`: la lista ya tiene `average()`.

```kotlin
val media: Double? = if (notas.isEmpty()) null else notas.average()
```

Dart, como en `valora-dart`: no hay `average`; se suma con `reduce`, y `/` ya da un `double`.

```dart
double? media(List<int> notas) {
  if (notas.isEmpty) {
    return null;
  }
  return notas.reduce((a, b) => a + b) / notas.length;
}
```

Con `[4, 5, 3, 4]`, los tres dan `4.0`. Con una lista vacía, Kotlin y Dart dan `null`; en Java, un `double` no puede ser `null`, y `(double) 0 / 0` da `NaN` (*not a number*): hay que comprobar antes que haya notas.

### Dónde consultar

- **McGraw-Hill**, *Programación multimedia y dispositivos móviles*: unidad 4, apartado 2 «El lenguaje de programación Dart» (variables y *null safety*, colecciones, funciones, clases y programación asíncrona). Sus ejemplos (`listas.dart`, `maps.dart`, `funciones_asincronas.dart`…) se ejecutan con `dart nombre.dart`.
- [DartPad](https://dartpad.dev), un editor en el navegador que ejecuta Dart sin instalar nada: sirve para probar trozos sueltos.
- La documentación oficial, en inglés: [el lenguaje Dart](https://dart.dev/language), [colecciones de Dart](https://dart.dev/language/collections) y [colecciones de Kotlin](https://kotlinlang.org/docs/collections-overview.html).
- Los [apuntes de la UD3](../1a-evaluacion/UD3-persistencia-y-servicios/apuntes.md), apartados 4 y 5, para la asincronía y HTTP, y los [de la UD2](../1a-evaluacion/UD2-aplicaciones-e-interfaces/apuntes.md), apartado 12, para Dart y Flutter.
