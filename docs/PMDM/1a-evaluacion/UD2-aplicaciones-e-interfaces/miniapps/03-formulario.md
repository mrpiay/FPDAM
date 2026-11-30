# PMDM · Miniapp · formulario

**Para descargar:** los [proyectos terminados](formulario.zip), con las carpetas `formulario-flutter` y `formulario-android`, para compararlos con los propios al final. No traen lo que se crea al compilar o al abrirlos (`build`, `.gradle`, `.dart_tool`, `.idea`).

## Introducción

**`formulario`** tiene un campo de texto para escribir un comentario de hasta 280 caracteres y un botón **Enviar**. Al pulsarlo, se comprueba el comentario: si está vacío, o si parece un correo o un teléfono, no se acepta y el motivo sale en rojo, debajo del campo. Las valoraciones de `valora` son anónimas: un comentario con un correo o un teléfono diría quién lo ha escrito. Si es correcto, se acepta, el campo se vacía y debajo pone `Enviado:` con el texto. Se hace dos veces: **`formulario-flutter`** y **`formulario-android`**.

| `formulario-flutter`, con un correo | `formulario-android`, con un correo |
|---|---|
| ![formulario-flutter en el emulador: el campo Comentario con un correo, en rojo, y debajo «Sin correos: la valoración es anónima»](../img/formulario-flutter.png) | ![formulario-android en el emulador: el campo Comentario con un correo, en rojo, y debajo «Sin correos: la valoración es anónima»](../img/formulario-android.png) |

El concepto es uno: **validar al enviar**. La comprobación está en una función, `validarComentario`, que recibe el texto y devuelve el mensaje de error, o `null` si es correcto. El campo es un componente, `CampoComentario`, en el mismo archivo: muestra el texto y el error. Los dos están pensados para usarlos tal cual en `valora`.

Se da por hecho lo visto en [`estrellas`](01-estrellas.md): un componente que recibe datos y avisa, y el estado de la pantalla. Esta guía está probada con estas versiones, en Windows 11:

```
Flutter 3.50.1 (Dart 3.14.0)
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Cuando se pulsa **Enviar** pasa esto, siempre en este orden:

1. **Se pulsa Enviar.** Lo escrito ya está en el estado de la pantalla: cada letra que se teclea lo cambia.
2. **Se valida.** `validarComentario` recibe el texto y devuelve el error (`Sin correos: la valoración es anónima`) o `null`.
3. **Se muestra el resultado.** Con error, el campo se pone en rojo y el mensaje sale debajo; el texto se queda, para corregirlo. Sin error, el comentario se acepta, el campo se vacía y sale `Enviado:` con el texto.

```
pulsar Enviar ──► validarComentario(texto) ──► error ──► campo en rojo y mensaje debajo
                                         └──► null  ──► se acepta: «Enviado: …» y campo vacío
```

En la consola sale un mensaje al pulsar y otro con el resultado. Con `Mi correo: ana@correo.es` tiene que salir, en este orden,

```
enviar: Mi correo: ana@correo.es
validación: Sin correos: la valoración es anónima
```

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `formulario-flutter`

**Qué se consigue.** El proyecto `formulario-flutter`, preparado como `estrellas-flutter`.

**Lo que hay que saber.**

- Es el mismo flujo de `hola`: `flutter create`, el `settings.json` de VS Code y el nombre en el manifiesto ([UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-flutter)).

**Qué hay que hacer.**

1. En PowerShell:

   ```powershell
   cd C:\dam\pmdm
   flutter create --org dam --project-name formulario_flutter --platforms android formulario-flutter
   code formulario-flutter
   ```

2. Crea `.vscode/settings.json` con el mismo contenido que en `hola-flutter` y recarga VS Code (**Developer: Reload Window**).
3. En `android/app/src/main/AndroidManifest.xml`, cambia `android:label="formulario_flutter"` por `android:label="formulario-flutter"`.

**Comprueba que…** en el Explorador de VS Code están `lib/main.dart`, `test/widget_test.dart` y `.vscode/settings.json`, y que `flutter analyze` dice `No issues found!`.

---

## Paso 2 · La validación y el campo

**Qué se consigue.** `lib/comentario.dart`, con la función que valida y el componente del campo.

**Lo que hay que saber.**

- **Validar** es comprobar lo escrito antes de aceptarlo. Aquí se valida **al enviar**, no mientras se escribe ([apartado 7](../apuntes.md#7-formularios-validar-al-enviar)).
- `validarComentario` devuelve un `String?`: el mensaje de error, o `null` si es correcto. Es el tipo que Flutter espera en el `validator` de un campo.
- `RegExp(…).hasMatch(texto)` dice si una **expresión regular** (un patrón de texto) aparece en el texto: `\S+@\S+\.\S+` es «algo, una arroba, algo, un punto y algo», como en un correo; `(\d\s?){9}` son nueve cifras seguidas, con un espacio entre ellas como mucho, como en un teléfono.
- `TextFormField` es un campo de texto que sabe validarse: llama a su `validator` y, si devuelve un mensaje, lo pinta en rojo debajo. `maxLength: 280` no deja escribir más y muestra el contador.
- El texto lo guarda un `TextEditingController`, que el campo recibe: así la pantalla puede leerlo y vaciarlo.

**Qué hay que hacer.**

En el Explorador de VS Code, clic derecho sobre `lib` → **New File…** → `comentario.dart`, con el contenido del desplegable.

<details>
<summary><code>lib/comentario.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

// Devuelve el error del comentario, o null si es correcto
String? validarComentario(String? texto) {
  final limpio = (texto ?? '').trim();
  if (limpio.isEmpty) {
    return 'Escribe un comentario';
  }
  if (RegExp(r'\S+@\S+\.\S+').hasMatch(limpio)) {
    return 'Sin correos: la valoración es anónima';
  }
  if (RegExp(r'(\d\s?){9}').hasMatch(limpio)) {
    return 'Sin teléfonos: la valoración es anónima';
  }
  return null;
}

// El campo del comentario: hasta 280 caracteres, validado con validarComentario
class CampoComentario extends StatelessWidget {
  const CampoComentario({super.key, required this.controller});

  final TextEditingController controller;

  @override
  Widget build(BuildContext context) {
    return TextFormField(
      controller: controller,
      maxLength: 280,
      maxLines: 3,
      decoration: const InputDecoration(labelText: 'Comentario'),
      validator: validarComentario,
    );
  }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `String? validarComentario(String? texto)` | Recibe el texto y devuelve el error o `null`. El `?` dice que puede ser `null` |
| `(texto ?? '').trim()` | Si el texto es `null`, usa `''`; `trim` quita los espacios del principio y del final |
| `RegExp(r'\S+@\S+\.\S+').hasMatch(limpio)` | ¿Hay algo con forma de correo? La `r` delante deja escribir `\` tal cual |
| `RegExp(r'(\d\s?){9}')` | ¿Hay nueve cifras seguidas, como `600123456` o `600 123 456`? |
| `TextFormField(controller: …, validator: validarComentario)` | El campo: guarda el texto en el controlador y se valida con la función |
| `maxLength: 280, maxLines: 3` | Como mucho 280 caracteres, con el contador debajo, y tres líneas de alto |

**Comprueba que…** `flutter analyze` dice `No issues found!`.

---

## Paso 3 · La pantalla del formulario

**Qué se consigue.** La pantalla con el campo y el botón **Enviar**, que valida al pulsar.

**Lo que hay que saber.**

- `Form` agrupa los campos que se validan juntos. Su `GlobalKey<FormState>` da acceso a él desde el código: `_formKey.currentState!.validate()` llama al `validator` de cada campo, pinta los errores y devuelve `true` si no hay ninguno ([apartado 7](../apuntes.md#7-formularios-validar-al-enviar)).
- El controlador se crea en el `State` y se libera en **`dispose`**, que Flutter llama al quitar la pantalla ([apartado 5](../apuntes.md#5-el-ciclo-de-vida-y-el-giro-de-pantalla)).
- `_controller.clear()` vacía el campo después de aceptar el comentario.
- `FilledButton` es un botón de Material: `onPressed` se ejecuta al pulsarlo.

**Qué hay que hacer.**

1. Sustituye todo `lib/main.dart` por el del desplegable.

<details>
<summary><code>lib/main.dart</code></summary>

```dart
import 'package:material_ui/material_ui.dart';

import 'comentario.dart';

// formulario-flutter: prueba el campo del comentario y su validación
void main() {
  runApp(const MaterialApp(
    title: 'formulario-flutter',
    home: PantallaFormulario(),
  ));
}

class PantallaFormulario extends StatefulWidget {
  const PantallaFormulario({super.key});

  @override
  State<PantallaFormulario> createState() => _PantallaFormularioState();
}

class _PantallaFormularioState extends State<PantallaFormulario> {
  final _formKey = GlobalKey<FormState>(); // para validar el formulario
  final _controller = TextEditingController(); // el texto escrito
  String _enviado = ''; // el último comentario aceptado

  void _enviar() {
    debugPrint('enviar: ${_controller.text}');
    final correcto = _formKey.currentState!.validate();
    debugPrint('validación: ${validarComentario(_controller.text) ?? 'correcto'}');
    if (correcto) {
      setState(() => _enviado = _controller.text);
      _controller.clear();
    }
  }

  // Al quitar la pantalla, se libera el controlador
  @override
  void dispose() {
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16),
          child: Form(
            key: _formKey,
            child: Column(
              children: [
                CampoComentario(controller: _controller),
                FilledButton(onPressed: _enviar, child: const Text('Enviar')),
                Text('Enviado: $_enviado'),
              ],
            ),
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
| `final _formKey = GlobalKey<FormState>();` | La llave del formulario, para validarlo desde `_enviar` |
| `final _controller = TextEditingController();` | Guarda el texto del campo |
| `_formKey.currentState!.validate()` | Valida todos los campos del `Form` y pinta sus errores; `true` si no hay ninguno |
| `validarComentario(_controller.text) ?? 'correcto'` | Para el mensaje de la consola: el error o, si es `null`, `correcto` |
| `setState(() => _enviado = _controller.text);` | Guarda el comentario aceptado y vuelve a dibujar |
| `_controller.clear();` | Vacía el campo |
| `void dispose()` | Libera el controlador cuando la pantalla desaparece |
| `SafeArea(child: Padding(…))` | Deja el contenido fuera de la barra de estado y con margen |

2. Sustituye `test/widget_test.dart` por el del desplegable: escribe un correo, pulsa **Enviar** y comprueba el error; después, un comentario correcto.

<details>
<summary><code>test/widget_test.dart</code></summary>

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:formulario_flutter/main.dart';

// Comprueba la validación al enviar: un correo se rechaza y un comentario normal se acepta
void main() {
  testWidgets('rechaza un correo y acepta un comentario', (tester) async {
    await tester.pumpWidget(const MaterialApp(home: PantallaFormulario()));

    await tester.enterText(find.byType(TextFormField), 'Mi correo: ana@correo.es');
    await tester.tap(find.text('Enviar'));
    await tester.pump();
    expect(find.text('Sin correos: la valoración es anónima'), findsOneWidget);

    await tester.enterText(find.byType(TextFormField), 'Muy buenos ejemplos');
    await tester.tap(find.text('Enviar'));
    await tester.pump();
    expect(find.text('Sin correos: la valoración es anónima'), findsNothing);
    expect(find.text('Enviado: Muy buenos ejemplos'), findsOneWidget);
  });
}
```

</details>

3. En la terminal de VS Code, `flutter analyze` y `flutter test`.
4. Arranca el emulador, pulsa **Run** y prueba, en este orden: **Enviar** con el campo vacío; `Mi correo: ana@correo.es`; `Llamad al 600 123 456`; `Muy buenos ejemplos`. Para escribir en el emulador sirve el teclado del ordenador.

**Comprueba que…**

- `flutter analyze` dice `No issues found!` y `flutter test` termina con `All tests passed!`;
- vacío, sale `Escribe un comentario`; con el correo, `Sin correos: la valoración es anónima`, como en la imagen de la introducción; con el teléfono, `Sin teléfonos: la valoración es anónima`; en los tres casos, el texto se queda en el campo;
- con `Muy buenos ejemplos`, el campo se vacía y debajo pone `Enviado: Muy buenos ejemplos`;
- en la *Debug Console*, cada envío escribe `enviar: …` y, después, `validación: …` con el mensaje o `correcto`;
- el contador de debajo del campo no pasa de `280/280`.

**Si falla…** Si al pulsar **Enviar** no sale ningún error, `CampoComentario` no está dentro del `Form`, o falta `key: _formKey`.

---

## Paso 4 · Crear `formulario-android`

**Qué se consigue.** El proyecto `formulario-android`, creado con el asistente como `estrellas-android`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola`: **Empty Activity**, con Compose y Kotlin DSL (*Domain-Specific Language*; [UD1, apartado 4](../../UD1-tecnologias-y-entornos/apuntes.md#4-un-proyecto-de-android)).
- El tema se llama `FormularioandroidTheme`.

**Qué hay que hacer.**

En Android Studio, *File > New > New Project* → **Phone and Tablet** → **Empty Activity** → **Next**, y rellena así:

| Campo | Valor |
|---|---|
| Name | `formulario-android` |
| Package name | `dam.formulario` |
| Save location | `C:\dam\pmdm\formulario-android` |
| Minimum SDK (*Software Development Kit*) | **API 24 («Nougat»; Android 7.0)** (API, *Application Programming Interface*) |
| Build configuration language | **Kotlin DSL (build.gradle.kts)** |

**Finish**, y espera a que termine el *Gradle sync*.

**Comprueba que…** en el panel *Project*, vista **Android**, está `app > kotlin+java > dam.formulario > MainActivity.kt`, y que al pulsar ▶ el emulador muestra **Hello Android!**.

---

## Paso 5 · La validación y el campo

**Qué se consigue.** `Comentario.kt`, con la misma función de validación y el componente del campo, en Kotlin.

**Lo que hay que saber.**

- La función es la misma que en Dart: recibe el texto y devuelve el error o `null`. `when` prueba cada condición en orden y devuelve la primera que se cumple ([apartado 7](../apuntes.md#7-formularios-validar-al-enviar)).
- `Regex("""…""").containsMatchIn(texto)` es el `hasMatch` de Dart. Con tres comillas, la `\` se escribe tal cual.
- En Compose, el campo, `OutlinedTextField`, **no guarda nada**: muestra el `value` que recibe y avisa con `onValueChange` de cada cambio, como `Estrellas`. Por eso `CampoComentario` recibe el texto y el error, y avisa con `onTextoChange`.
- `isError` lo pone en rojo y `supportingText` es el texto de debajo: el error o, si no hay, el contador. Que no pase de 280 lo decide `onValueChange`: si el texto nuevo es más largo, no avisa.

**Qué hay que hacer.**

En el panel *Project*, clic derecho sobre `dam.formulario` → *New > Kotlin Class/File* → **File** → `Comentario` → **Intro**. Sustituye su contenido por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/formulario/Comentario.kt</code></summary>

```kotlin
package dam.formulario

import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier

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

| Pieza | Qué hace |
|---|---|
| `fun validarComentario(texto: String): String?` | La validación: el error o `null` |
| `when { condición -> valor … else -> null }` | La primera condición que se cumple da el resultado |
| `CampoComentario(texto, error, onTextoChange, …)` | El componente: recibe el texto y el error, y avisa de cada cambio |
| `onValueChange = { nuevo -> if (nuevo.length <= 280) onTextoChange(nuevo) }` | Solo avisa si el texto nuevo cabe: más de 280 no se puede escribir |
| `isError = error != null` | En rojo si hay error |
| `supportingText = { Text(error ?: "${texto.length}/280") }` | Debajo, el error o, si es `null`, el contador |

**Comprueba que…** `Comentario.kt` está en `dam.formulario` y *Build > Make Project* termina con `BUILD SUCCESSFUL`.

---

## Paso 6 · La pantalla del formulario

**Qué se consigue.** La pantalla con el campo y el botón, y el flujo visto en Logcat.

**Lo que hay que saber.**

- La pantalla guarda tres estados: el texto, el error y el último comentario aceptado. Con **`rememberSaveable`**, como se vio en `estrellas`, se conservan al girar ([apartado 3](../apuntes.md#3-el-estado-y-el-redibujado)).
- El botón hace lo mismo que `_enviar` en Flutter: valida, guarda el error y, si es `null`, acepta el comentario y vacía el texto ([apartado 7](../apuntes.md#7-formularios-validar-al-enviar)).
- El error se queda hasta el siguiente envío, como en Flutter.

**Qué hay que hacer.**

1. Sustituye todo `MainActivity.kt` por el del desplegable.

<details>
<summary><code>app/src/main/java/dam/formulario/MainActivity.kt</code></summary>

```kotlin
package dam.formulario

import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Button
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import dam.formulario.ui.theme.FormularioandroidTheme

// formulario-android: prueba el campo del comentario y su validación
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            FormularioandroidTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaFormulario(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

@Composable
fun PantallaFormulario(modifier: Modifier = Modifier) {
    var texto by rememberSaveable { mutableStateOf("") } // el texto escrito
    var error by rememberSaveable { mutableStateOf<String?>(null) } // el error, o null
    var enviado by rememberSaveable { mutableStateOf("") } // el último comentario aceptado
    Column(
        modifier = modifier.padding(16.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        CampoComentario(texto = texto, error = error, onTextoChange = { texto = it })
        Button(onClick = {
            Log.d("formulario", "enviar: $texto")
            error = validarComentario(texto)
            Log.d("formulario", "validación: ${error ?: "correcto"}")
            if (error == null) {
                enviado = texto
                texto = ""
            }
        }) {
            Text("Enviar")
        }
        Text("Enviado: $enviado")
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `var texto by rememberSaveable { mutableStateOf("") }` | El texto escrito: lo cambia `onTextoChange` con cada letra |
| `mutableStateOf<String?>(null)` | El error: un `String` o `null`, que al principio es `null` |
| `CampoComentario(texto = texto, error = error, onTextoChange = { texto = it })` | El campo: el estado baja y cada cambio sube |
| `error = validarComentario(texto)` | Valida al pulsar y guarda el resultado: el campo se vuelve a dibujar con él |
| `if (error == null) { enviado = texto; texto = "" }` | Si es correcto, lo acepta y vacía el campo |

2. Pulsa ▶, abre **Logcat** con el filtro `tag:formulario` y prueba lo mismo que en el paso 3.

**Comprueba que…**

- vacío, con el correo y con el teléfono salen los mismos tres mensajes que en Flutter, en rojo debajo del campo, como en la imagen de la introducción, y el texto se queda;
- con `Muy buenos ejemplos`, el campo se vacía y pone `Enviado: Muy buenos ejemplos`;
- en Logcat, cada envío escribe `enviar: …` y después `validación: …`;
- sin error, debajo del campo sale el contador, y no pasa de `280/280`.

**Si falla…** Si no se puede escribir en el campo, `onTextoChange` no cambia `texto`: tiene que ser `{ texto = it }`.

---

## Paso 7 · Comparar las dos versiones

**Qué se consigue.** Ver qué es igual y qué cambia al validar un campo en las dos tecnologías.

**Lo que hay que saber.**

- La función de validación es igual en las dos: recibe el texto y devuelve el error o `null` ([apartado 7](../apuntes.md#7-formularios-validar-al-enviar)).
- Lo que cambia es quién guarda el texto y pinta el error: en Flutter, el propio campo (`TextFormField`, con su controlador y su `Form`); en Compose, la pantalla, y el campo solo lo muestra.

**Qué hay que hacer.**

1. Abre a la vez `comentario.dart` y `Comentario.kt`, y después `main.dart` y `MainActivity.kt`.
2. Localiza en cada par las piezas de la tabla de abajo.

### Flutter y Kotlin, comparados

| | `formulario-flutter` | `formulario-android` |
|---|---|---|
| La validación | `String? validarComentario(String? texto)` | `fun validarComentario(texto: String): String?` |
| Buscar un patrón | `RegExp(r'…').hasMatch(texto)` | `Regex("""…""").containsMatchIn(texto)` |
| El campo | `TextFormField`, en `CampoComentario` | `OutlinedTextField`, en `CampoComentario` |
| Dónde está el texto | En un `TextEditingController` | En un estado de la pantalla, `texto` |
| Dónde está el error | Lo calcula y lo guarda el `Form` al validar | En un estado de la pantalla, `error` |
| Validar al enviar | `_formKey.currentState!.validate()` | `error = validarComentario(texto)` |
| Mostrar el error | Solo, con el `validator` | `isError` y `supportingText` |
| Límite de 280 | `maxLength: 280` | `if (nuevo.length <= 280)` en `onValueChange` |
| Vaciar el campo | `_controller.clear()` | `texto = ""` |
| Al girar | Se conserva: la actividad no se vuelve a crear | Se conserva: `rememberSaveable` |

**Comprueba que…** en los dos proyectos, el mismo comentario (`Mi correo: ana@correo.es`) da el mismo error y los mismos dos mensajes, en el mismo orden.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| `flutter analyze` da errores en `test/widget_test.dart` que hablan de `MyApp` | Sigue la prueba del contador: cámbiala por la del paso 3 |
| Al pulsar **Enviar** no sale ningún error en Flutter | `CampoComentario` no está dentro del `Form` o falta `key: _formKey` (paso 3) |
| El error sale, pero no desaparece al corregir | Es lo esperado: se valida al enviar. Pulsa **Enviar** otra vez |
| En Compose no se puede escribir | `onTextoChange` no cambia el estado `texto` (paso 6) |
| Un correo se acepta | Revisa la expresión regular: `\S+@\S+\.\S+` necesita el punto después de la arroba |
| `Unresolved reference 'FormularioandroidTheme'` | El proyecto no se llamó `formulario-android` en el asistente: deja el tema de tu `ui.theme/Theme.kt` |
| Error con `by` y `getValue` | Faltan los `import` de `getValue` y `setValue`: copia el archivo completo (paso 6) |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `formulario-flutter` está creado, con `.vscode/settings.json` y su nombre en el manifiesto (paso 1) |  |
| `lib/comentario.dart` existe y `flutter analyze` no da avisos (paso 2) |  |
| `flutter test` pasa: el correo se rechaza y el comentario normal se acepta (paso 3) |  |
| En el emulador, vacío, con correo y con teléfono sale su mensaje en rojo debajo del campo (paso 3) |  |
| `formulario-android` está creado con el asistente (paso 4) |  |
| `Comentario.kt` está en `dam.formulario` y el proyecto compila (paso 5) |  |
| En el emulador, los mismos tres errores y el comentario aceptado, y en Logcat `enviar` y `validación` (paso 6) |  |
| En los dos proyectos se localizan la validación, dónde está el texto y dónde se pinta el error (paso 7) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre los proyectos terminados; la solución está en el desplegable.

**Enunciado.** Rechaza también los comentarios de menos de 10 caracteres, con el mensaje `Escribe al menos 10 caracteres`. Un comentario vacío sigue diciendo `Escribe un comentario`. Hazlo en las dos versiones.

**Pista.** Solo cambia `validarComentario`: una comprobación más, después de la del vacío. La pantalla no cambia.

**Debe salir**, al enviar `Bien`:

```
enviar: Bien
validación: Escribe al menos 10 caracteres
```

<details>
<summary>Solución</summary>

En `lib/comentario.dart`, después del `if` del vacío:

```dart
  if (limpio.length < 10) {
    return 'Escribe al menos 10 caracteres';
  }
```

En `Comentario.kt`, una línea más en el `when`, después de la del vacío:

```kotlin
        limpio.length < 10 -> "Escribe al menos 10 caracteres"
```

- Va después de la del vacío porque se comprueba en orden: un texto vacío también tiene menos de 10 caracteres, y su mensaje es otro.
- La pantalla no cambia: muestra el error que devuelva la función, sea cual sea.

</details>

---

## Más práctica

### 1. Validar mientras se escribe

En `formulario-flutter`, añade a `TextFormField` la línea `autovalidateMode: AutovalidateMode.onUserInteraction,`. Escribe un correo letra a letra. Después quítala.

<details>
<summary>Explicación</summary>

El error sale y desaparece mientras se escribe: el campo se valida con cada cambio, y no solo al llamar a `validate`. Para un comentario, validar al enviar molesta menos: no se marca en rojo algo que todavía no está terminado.

</details>

### 2. Girar con un error

En las dos apps, escribe un teléfono, pulsa **Enviar** y gira el emulador. ¿Se conservan el texto y el error?

<details>
<summary>Explicación</summary>

Sí, en las dos. En Flutter, la actividad no se vuelve a crear al girar y el `State`, con su controlador, sigue igual. En Compose, la actividad sí se vuelve a crear, pero `rememberSaveable` guarda `texto`, `error` y `enviado` y los recupera. Con `remember` se perderían.

</details>

---

## Para ampliar

- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
