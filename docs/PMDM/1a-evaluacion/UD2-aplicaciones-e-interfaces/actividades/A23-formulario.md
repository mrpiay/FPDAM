# PMDM · A23 · `formulario`

**Para descargar:** el [proyecto terminado](A23-formulario.zip), la carpeta `formulario`, para compararlo con el propio al final. No trae lo que se crea al compilar o al abrirlo (`build`, `.gradle`, `.idea`).

## Introducción

**`formulario`** es un buzón de sugerencias anónimo: un campo de texto para escribir un comentario de hasta 280 caracteres y un botón **Enviar**. Al pulsarlo, se comprueba el comentario: si está vacío, o si parece un correo o un teléfono, no se acepta y el motivo sale en rojo, debajo del campo. El buzón es anónimo: un comentario con un correo o un teléfono diría quién lo ha escrito. Si es correcto, se acepta, el campo se vacía y debajo pone `Enviado:` con el texto.

El concepto es uno: **validar al enviar**. La comprobación está en una función, `validarComentario`, que recibe el texto y devuelve el mensaje de error, o `null` si es correcto. El campo es un componente, `CampoComentario`, en el mismo archivo: muestra el texto y el error que recibe.

Se da por hecho lo visto en [`estrellas`](A21-estrellas.md): un componente que recibe datos y avisa, y el estado de la pantalla. Esta guía está probada con estas versiones, en Windows 11:

```
Android Studio 2026.2.2, Android Gradle Plugin 9.5.0, Kotlin 2.2.10
Emulador Pixel 9 con Android 17 (API 37)
```

### El flujo

Cuando se pulsa **Enviar** pasa esto, siempre en este orden:

1. **Se pulsa Enviar.** Lo escrito ya está en el estado de la pantalla: cada letra que se teclea lo cambia.
2. **Se valida.** `validarComentario` recibe el texto y devuelve el error (`Sin correos: el buzón es anónimo`) o `null`.
3. **Se muestra el resultado.** Con error, el campo se pone en rojo y el mensaje sale debajo; el texto se queda, para corregirlo. Sin error, el comentario se acepta, el campo se vacía y sale `Enviado:` con el texto.

```
pulsar Enviar ──► validarComentario(texto) ──► error ──► campo en rojo y mensaje debajo
                                         └──► null  ──► se acepta: «Enviado: …» y campo vacío
```

Los pasos van de lo grande a lo pequeño: primero, la **pantalla** con el campo y el botón, que de momento acepta cualquier cosa; después, la **validación**, que es el detalle que decide qué se acepta.

**El código de los pasos no lleva los `import`.** Android Studio los escribe: al pegar un nombre que el archivo aún no conoce, sale en rojo, y con el cursor encima **Alt + Intro** › **Import** añade la línea. Si propone varias con el mismo nombre, se elige la que empieza por `androidx`. Los `import` que sobran salen en gris y se quitan con **Ctrl + Alt + O**.

**Usa la IA (*inteligencia artificial*) como guía, no para que lo haga por ti.** Pídele que te explique lo que no entiendas; **el código lo pones tú en tu proyecto**, aunque sea copiando y pegando, sabiendo **dónde** lo pones y **para qué**. El objetivo es que lo que hagas **funcione y cumpla los requisitos** de cada paso («Comprueba que…») y que sepas **dónde está cada cosa y qué habría que tocar para cambiar o añadir algo**.

---

## Paso 1 · Crear `formulario`

**Qué se consigue.** El proyecto `formulario`, creado con el asistente como `estrellas`.

**Lo que hay que saber.**

- Es el mismo asistente de `hola`: **Empty Activity**, con Compose y Kotlin DSL (*Domain-Specific Language*; [UD1, apartado 3](../../UD1-tecnologias-y-entornos/apuntes.md#3-un-proyecto-de-android)).
- El tema se llama `FormularioTheme`.

**Qué hay que hacer.**

Crea el proyecto con el asistente (**Empty Activity**, API [*Application Programming Interface*] 24, Kotlin DSL): Name `formulario`, Package name `dam.formulario`, Save location `C:\dam\pmdm\formulario`.

**Comprueba que…** en el panel *Project*, vista **Android**, está `app > kotlin+java > dam.formulario > MainActivity.kt`, y que al pulsar ▶ el emulador muestra **Hello Android!**.

---

## Paso 2 · La pantalla y el campo

**Qué se consigue.** La pantalla del buzón, con el campo `CampoComentario` y el botón **Enviar**, que de momento acepta cualquier comentario.

**Lo que hay que saber.**

- En Compose, el campo de texto, `OutlinedTextField`, **no guarda nada**: muestra el `value` que recibe y avisa con `onValueChange` de cada cambio, como `Estrellas` ([apartado 6](../apuntes.md#6-formularios-validar-al-enviar)). Por eso `CampoComentario` recibe el texto y el error, y avisa con `onTextoChange`; quien guarda el texto es la pantalla.
- `isError` pone el campo en rojo y `supportingText` es el texto de debajo: el error o, si no hay (`null`), el contador. `error ?: "…"` da el error si no es `null`, y si lo es, lo de la derecha.
- Que no pase de 280 lo decide `onValueChange`: si el texto nuevo es más largo, no avisa, y no se puede escribir más.
- La pantalla guarda tres estados con **`rememberSaveable`**, que se conservan al girar ([apartado 3](../apuntes.md#3-el-estado-y-el-redibujado)): el texto, el error y el último comentario aceptado. `mutableStateOf<String?>(null)` es un estado que puede ser un `String` o `null`.

**Qué hay que hacer.**

1. En el panel *Project*, clic derecho sobre `dam.formulario` → *New > Kotlin Class/File* → **File** → `Comentario` → **Intro**. Debajo de la línea `package`, pega el contenido del desplegable y añade los `import`.

<details>
<summary><code>app/src/main/java/dam/formulario/Comentario.kt</code></summary>

```kotlin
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
| `CampoComentario(texto, error, onTextoChange, …)` | El componente: recibe el texto y el error, y avisa de cada cambio |
| `onValueChange = { nuevo -> if (nuevo.length <= 280) onTextoChange(nuevo) }` | Solo avisa si el texto nuevo cabe: más de 280 no se puede escribir |
| `isError = error != null` | En rojo si hay error |
| `supportingText = { Text(error ?: "${texto.length}/280") }` | Debajo, el error o, si es `null`, el contador |
| `minLines = 3` | El campo tiene, como poco, la altura de tres líneas |

2. Sustituye todo `MainActivity.kt`, menos la primera línea (`package dam.formulario`), por el del desplegable, y añade los `import`.

<details>
<summary><code>app/src/main/java/dam/formulario/MainActivity.kt</code></summary>

```kotlin
// formulario: el buzón de sugerencias, con el comentario validado al enviar
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            FormularioTheme {
                Scaffold(modifier = Modifier.fillMaxSize()) { innerPadding ->
                    PantallaFormulario(modifier = Modifier.padding(innerPadding))
                }
            }
        }
    }
}

// La pantalla, de arriba abajo: el campo, el botón y el último comentario aceptado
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
            enviado = texto // provisional: el paso 3 valida antes de aceptar
            texto = ""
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
| `CampoComentario(texto = texto, error = error, onTextoChange = { texto = it })` | El campo: el estado baja y cada cambio sube. `it` es el texto nuevo |
| `enviado = texto` y `texto = ""` | Acepta el comentario y vacía el campo |
| `Text("Enviado: $enviado")` | El último comentario aceptado |

3. Pulsa ▶. Escribe `Muy buenos ejemplos` y pulsa **Enviar**. Después escribe `Mi correo: ana@correo.es` y pulsa **Enviar**.

**Comprueba que…**

- al escribir, debajo del campo sale el contador (`19/280`…), y no pasa de `280/280`;
- al enviar, el campo se vacía y pone `Enviado:` con el texto, **también con el correo**: de momento, se acepta todo.

**Si falla…** Si no se puede escribir en el campo, `onTextoChange` no cambia `texto`: tiene que ser `{ texto = it }`.

---

## Paso 3 · El detalle: la validación

**Qué se consigue.** `validarComentario`, y la pantalla que la usa al enviar: el error sale junto al campo.

**Lo que hay que saber.**

- La comprobación va en una **función** que recibe el texto y devuelve el **mensaje de error**, o `null` si es correcto (`String?`). Así se puede usar en cualquier pantalla ([apartado 6](../apuntes.md#6-formularios-validar-al-enviar)).
- `trim()` quita los espacios del principio y del final: tres espacios cuentan como vacío.
- `when { … }` prueba cada condición en orden y devuelve el valor de la primera que se cumple.
- Las **expresiones regulares** describen la forma de un texto: `\S+@\S+\.\S+` (algo, arroba, algo, punto, algo) parece un correo; `(\d\s?){9}` (nueve cifras, con un espacio entre ellas como mucho) parece un teléfono. `Regex("""…""").containsMatchIn(texto)` dice si esa forma aparece en el texto; con tres comillas, la `\` se escribe tal cual.
- Al enviar, la pantalla guarda el resultado en `error`: el campo se vuelve a dibujar con él, en rojo y con el mensaje. Solo si es `null` se acepta. El error se queda hasta el siguiente envío.

**Qué hay que hacer.**

1. En `Comentario.kt`, encima de `CampoComentario`, pega la función del desplegable.

<details>
<summary><code>validarComentario</code>, en <code>Comentario.kt</code></summary>

```kotlin
// Devuelve el error del comentario, o null si es correcto
fun validarComentario(texto: String): String? {
    val limpio = texto.trim()
    return when {
        limpio.isEmpty() -> "Escribe un comentario"
        Regex("""\S+@\S+\.\S+""").containsMatchIn(limpio) -> "Sin correos: el buzón es anónimo"
        Regex("""(\d\s?){9}""").containsMatchIn(limpio) -> "Sin teléfonos: el buzón es anónimo"
        else -> null
    }
}
```

</details>

| Pieza | Qué hace |
|---|---|
| `fun validarComentario(texto: String): String?` | La validación: el error o `null` |
| `val limpio = texto.trim()` | El texto sin espacios al principio ni al final |
| `when { condición -> valor … else -> null }` | La primera condición que se cumple da el resultado; si ninguna, `null` |

2. En `PantallaFormulario`, sustituye el `Button` por el del desplegable.

<details>
<summary>El botón <b>Enviar</b>, en <code>PantallaFormulario</code></summary>

```kotlin
        Button(onClick = {
            error = validarComentario(texto)
            if (error == null) {
                enviado = texto
                texto = ""
            }
        }) {
            Text("Enviar")
        }
```

</details>

| Pieza | Qué hace |
|---|---|
| `error = validarComentario(texto)` | Valida al pulsar y guarda el resultado: el campo se vuelve a dibujar con él |
| `if (error == null) { enviado = texto; texto = "" }` | Si es correcto, lo acepta y vacía el campo |

3. Pulsa ▶ y envía, uno tras otro: el campo vacío, `Mi correo: ana@correo.es`, `Llamad al 600 12 34 56` y `Muy buenos ejemplos`. Gira el emulador con un error a la vista.

**Comprueba que…**

- vacío sale `Escribe un comentario`; con el correo, `Sin correos: el buzón es anónimo`; con el teléfono, `Sin teléfonos: el buzón es anónimo`. Los tres en rojo debajo del campo, y el texto se queda;
- con `Muy buenos ejemplos`, el campo se vacía, vuelve el contador y pone `Enviado: Muy buenos ejemplos`;
- al girar con un error, el texto y el error siguen: están en `rememberSaveable`.

**Si falla…** Si un correo se acepta, revisa la expresión regular: `\S+@\S+\.\S+` necesita el punto después de la arroba.

---

## Si algo falla

| Qué pasa | Qué hacer |
|---|---|
| Un nombre en rojo (`Unresolved reference`) | Su `import`: **Alt + Intro** › **Import** |
| No se puede escribir en el campo | `onTextoChange` no cambia el estado `texto` (paso 2) |
| El error sale, pero no desaparece al corregir | Es lo esperado: se valida al enviar. Pulsa **Enviar** otra vez |
| Se acepta un comentario con un correo | El botón no llama a `validarComentario`: falta el paso 3, o la expresión regular está mal copiada |
| Error de tipos al asignar `error`, que habla de `Nothing?` | El estado del error se creó con `mutableStateOf(null)`: tiene que ser `mutableStateOf<String?>(null)` (paso 2) |
| `Unresolved reference 'FormularioTheme'` | El proyecto no se llamó `formulario` en el asistente: deja el tema de tu `ui.theme/Theme.kt` |
| Error con `by` y `getValue` | Faltan los `import` de `getValue` y `setValue`: **Alt + Intro** sobre `by` |

---

## Lista final de comprobaciones

| Comprobación | Hecho |
|---|---|
| `formulario` está creado con el asistente (paso 1) |  |
| `Comentario.kt` está en `dam.formulario`, con `CampoComentario` y `validarComentario` (pasos 2 y 3) |  |
| Al escribir sale el contador, que no pasa de `280/280` (paso 2) |  |
| Vacío, con un correo y con un teléfono sale su mensaje en rojo debajo del campo, y el texto se queda (paso 3) |  |
| Un comentario correcto se acepta: `Enviado:` con el texto y el campo vacío (paso 3) |  |
| Al girar con un error, el texto y el error siguen (paso 3) |  |

---

## Hazlo tú

Un cambio pequeño, **sin copiar**, sobre el proyecto terminado; la solución está en el desplegable.

**Enunciado.** Rechaza también los comentarios de menos de 10 caracteres, con el mensaje `Escribe al menos 10 caracteres`. Un comentario vacío sigue diciendo `Escribe un comentario`.

**Pista.** Solo cambia `validarComentario`: una comprobación más. La pantalla no cambia.

**Debe salir**, al enviar `Bien`: `Escribe al menos 10 caracteres`, en rojo debajo del campo. Al enviar el campo vacío, `Escribe un comentario`.

<details>
<summary>Solución</summary>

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

En `PantallaFormulario`, cambia `onTextoChange = { texto = it }` por `onTextoChange = { texto = it; error = validarComentario(it) }`. Escribe un correo letra a letra. Después déjalo como estaba.

<details>
<summary>Explicación</summary>

El error sale y desaparece mientras se escribe: el campo se valida con cada cambio, y no solo al enviar. Al empezar a escribir, el campo ya no está vacío y el error se va; al teclear el punto después de la arroba, sale el de los correos. Para un comentario, validar al enviar molesta menos: no se marca en rojo algo que todavía no está terminado.

</details>

### 2. Con `remember`

Cambia los tres `rememberSaveable` por `remember` (con su `import`). Escribe un teléfono, pulsa **Enviar** y gira el emulador. Después déjalo como estaba.

<details>
<summary>Explicación</summary>

Al girar, el texto y el error se pierden y el campo queda vacío: Android destruye la actividad y la vuelve a crear, y lo guardado con `remember` se pierde ([apartado 4](../apuntes.md#4-el-ciclo-de-vida-y-el-giro-de-pantalla)). `rememberSaveable` guarda los textos antes de destruirla y los devuelve a la nueva.

</details>

---

## Para ampliar

- **El teclado de cada campo:** `OutlinedTextField` admite `keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Email)`, que muestra el teclado con la arroba; hay tipos para números, teléfonos y contraseñas.
- **Dónde consultar:** los [apuntes de la UD2](../apuntes.md), con las referencias a los libros al final.
