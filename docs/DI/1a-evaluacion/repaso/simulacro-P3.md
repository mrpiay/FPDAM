# DI · Repaso · simulacro del P3

- **Duración:** 1 hora y 30 minutos.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares ni del resto del examen. Conviene contestar aunque haya dudas: compensa en cuanto se acierta más de una de cada tres veces.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Debajo de cada pregunta, la respuesta correcta marcada y su porqué.
- Para practicar más, el [banco de preguntas](banco-preguntas.md), con sus [soluciones](banco-preguntas-solucion.md).

---

**1.** Una aplicación de rehabilitación tiene que contar cuántas veces una persona levanta el brazo por encima del hombro. Basta con el reconocedor de gestos de la mano, porque la mano sube con el brazo.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El reconocedor de gestos dice **qué forma tiene la mano** a partir de sus 21 puntos, pero no sabe dónde está el **hombro**. Para saber si la muñeca está por encima del hombro hace falta el **modelo de postura**, con los 33 puntos del cuerpo. *(En los apuntes: [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**2.** Para contar sentadillas con el modelo de postura, se suma una sentadilla cada vez que una imagen de la cámara muestra la rodilla doblada.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Una sentadilla dura **muchas imágenes** con la rodilla doblada, así que cada una contaría decenas de veces. Hay que contar el **cambio de estado**: de pie, agachado y otra vez de pie. Es lo mismo que hace el detector de gestos, que solo emite cuando cambia el gesto confirmado (`_ultimo`). *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación) y [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**3.** `keyPressEvent` y `closeEvent` se conectan con `connect`, igual que las señales.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Son **eventos**: Qt los manda al widget, que los trata en esos métodos de nombre fijo, **sobrescribiéndolos** en la clase. No se conectan. *(En los apuntes: [UD2, apartado 4, «Señales, slots y eventos, paso a paso»](../UD2-pyside6-y-qt-designer/apuntes.md#señales-slots-y-eventos-paso-a-paso).)*

**4.** Una aplicación de realidad aumentada usa un marcador impreso para saber dónde dibujar las instrucciones de montaje sobre una pieza. Si una mano tapa el marcador, la aplicación puede perder el sitio donde dibujarlas.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **marcador** es la referencia que reconoce la cámara para colocar el dibujo **en el sitio correcto**: si no lo ve, no sabe dónde está la pieza. La realidad aumentada **sin marcadores** reconoce superficies, caras o manos, pero le pasa lo mismo si deja de verlas. *(En los apuntes: [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**5.** El manual de usuario explica también cómo se instala y cómo se abre la aplicación, y no solo cómo se hace cada tarea.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El manual es para quien **usa** la aplicación, y lo primero que necesita es tenerla en marcha: qué hace, cómo se instala y se abre, cómo se hace cada tarea paso a paso y qué hacer ante los problemas frecuentes. *(En los apuntes: [UD4, apartado 7](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#7-documentar-y-probar-una-aplicación).)*

**6.** Une cada necesidad con la tecnología que la resuelve.

| | Necesidad | | Tecnología |
|---|---|---|---|
| 1 | Contar las repeticiones de un ejercicio de brazos | a | Reconocimiento de gestos de la mano |
| 2 | Escribir la descripción de un registro hablando, con las manos ocupadas | b | Realidad aumentada |
| 3 | Ver en la imagen de la cámara, sobre cada caja del almacén, qué contiene | c | Síntesis de voz |
| 4 | Pasar al registro siguiente con el pulgar arriba | d | Modelo de postura |
| | | e | Reconocimiento de voz, para dictar |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* Escribir hablando es **reconocimiento** de voz, de la voz al texto; la **síntesis** hace lo contrario. Los brazos necesitan los puntos del **cuerpo**, y el pulgar, los de la **mano**. Dibujar sobre la imagen real, en su sitio, es **realidad aumentada**. *(En los apuntes: [UD4, apartado 3](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#3-la-voz) y [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**7.** Al ejecutar la última línea, la nota cambia a 5.

```python
@dataclass
class Registro:
    nota: int

r = Registro(4)
r.nota = 5
```

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Sin `frozen=True`, el objeto se puede cambiar, y la nota pasa a 5. Con `@dataclass(frozen=True)` sería **inmutable** y la última línea daría un error. En los dos casos, `@dataclass` escribe el `__init__`, el `__repr__` y el `__eq__`. *(En los apuntes: [UD2, apartado 17, «Organizar la aplicación: capas, lista recargada y dataclass»](../UD2-pyside6-y-qt-designer/apuntes.md#organizar-la-aplicación-capas-lista-recargada-y-dataclass).)*

**8.** El selector empieza con la nota a 0. Con este setter, `selector.nota = 8` emite `notaCambiada` con el valor 8.

```python
def _set_nota(self, valor):
    valor = max(0, min(5, valor))
    if valor == self._nota:
        return
    self._nota = valor
    self._dibujar()
    self.notaCambiada.emit(valor)

nota = Property(int, _get_nota, _set_nota, notify=notaCambiada)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Escribir en la **propiedad** ejecuta el **setter**, que **recorta** el valor antes que nada: `max(0, min(5, 8))` da 5. La nota queda en 5 y se emite **5**, no 8, así que quien escucha nunca recibe un valor fuera de 0 a 5. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**9.** Con el setter de la pregunta 8 y la nota ya en 5, `selector.nota = 9` no emite `notaCambiada`.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El 9 se recorta a 5, que es **el valor que ya tenía**, y el setter termina con `return` antes de emitir. Solo se avisa cuando la nota **cambia de verdad**. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**10.** Une cada ejemplo con el concepto que muestra.

| | Ejemplo | | Concepto |
|---|---|---|---|
| 1 | `SelectorNota` hereda de `QFrame` para aprovechar su marco | a | `notify` |
| 2 | El `Buscador` junta una etiqueta, una caja de texto y un botón | b | Encapsulación |
| 3 | `selector.nota = 4` ejecuta `_set_nota(4)` | c | Herencia |
| 4 | La señal que se indica en `Property(…, notify=…)` avisa de que la propiedad ha cambiado | d | Composición |
| | | e | `Property` |

1 → **c** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **e** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* La herencia es **ser** un widget que ya existe y añadirle cosas; la composición, **juntar** varios. Una `Property` se usa como un atributo, pero ejecuta su getter y su setter, y `notify` dice qué señal avisa de sus cambios. *(En los apuntes: [UD3, apartado 2, «Componentes: API pública, propiedades y señales propias»](../UD3-componentes-reutilizables/apuntes.md#componentes-api-pública-propiedades-y-señales-propias).)*

**11.** `media` divide entre `3` en lugar de entre `len(registros)`, y todas las pruebas pasan. Por tanto, `media` está bien.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Si las pruebas usan siempre **tres registros**, el error **no se nota**. Hay que **variar los datos** (uno, dos, ninguno): una prueba que pasa no demuestra que el código esté bien. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**12.** Las pruebas usan la base de datos de verdad, que al principio está vacía. Una prueba guarda dos registros y comprueba que se leen exactamente esos dos: pasa la primera vez y falla la segunda.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La primera vez se leen 2; la segunda ya están **los de la vez anterior** y se leen 4. Cada prueba tiene que estar **aislada** y empezar **desde cero**. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**13.** Una media ponderada se compara con `pytest.approx(3.7)` y no con `== 3.7` porque los decimales se guardan de forma aproximada.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* En binario, `0.1 + 0.2` da `0.30000000000000004`. **`approx`** compara con un **margen** muy pequeño. *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*

**14.** Para reconocer tres signos de la lengua de signos que no están entre los gestos de un modelo ya entrenado, hay que entrenar un modelo propio.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* Un **modelo ya entrenado** solo reconoce lo que decidió quien lo entrenó. Hay que entrenar uno **propio**, con muchos ejemplos de cada signo, por ejemplo con Teachable Machine. *(En los apuntes: [UD4, apartado 2](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo).)*

**15.** El detector acepta un gesto con una confianza mayor que 0,6. Une cada situación con el concepto que la describe.

| | Situación | | Concepto |
|---|---|---|---|
| 1 | El modelo da «Thumb_Up» con 0,58 | a | Modelo propio, con Teachable Machine |
| 2 | El 0,6 a partir del cual se acepta un gesto | b | Falso positivo |
| 3 | Mientras la mano pasa del puño a la victoria, el modelo ve un instante «Thumb_Up» | c | Confirmación durante varias imágenes seguidas |
| 4 | Hay que reconocer tres signos que el modelo no conoce | d | Umbral |
| | | e | Confianza |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **d** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **a**

*Por qué:* El 0,58 es la **confianza** del modelo, que no llega al **umbral**. Ver un gesto que nadie ha hecho es un **falso positivo**; la **confirmación** lo evita, pero no lo describe. Para signos nuevos hace falta un modelo **propio**. *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**16.** Para dictar las notas de los pacientes de un hospital, el reconocimiento de voz en el propio equipo protege más la privacidad que en la nube.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* La voz, con **datos de salud**, **no sale del ordenador**, y funciona sin conexión. En la nube puede acertar más, pero envía la voz fuera. *(En los apuntes: [UD4, apartado 2](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#2-cómo-reconoce-un-ordenador-la-voz-los-gestos-y-el-cuerpo).)*

**17.** Con este código, si el gesto más probable es `Thumb_Up` con 0,55, `gesto` vale `"Thumb_Up"`.

```python
gesto = None
if mejor.category_name != "None" and mejor.score > 0.6:
    gesto = mejor.category_name
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* 0,55 **no supera el umbral** de 0,6: `gesto` sigue siendo `None`. La aplicación solo acepta lo que supera el umbral de **confianza**. *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**18.** Con el código de la pregunta 17, si el resultado es `"None"` (la clase del modelo para una mano sin ningún gesto conocido) con 0,9, la aplicación lo toma como un gesto, porque supera el umbral.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* La condición descarta `"None"` **aunque el modelo esté muy seguro**: `gesto` vale `None`, «sin gesto». *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**19.** Subir el umbral de confianza de 0,6 a 0,9 hace que, con poca luz, se reconozcan más gestos reales.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* Al revés: con un umbral más alto hay menos falsos positivos, pero **más gestos reales sin reconocer**, sobre todo con poca luz. Ajustar el umbral es un **equilibrio**. *(En los apuntes: [UD4, apartado 8, «Reconocer gestos: confianza, umbral y confirmación»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#reconocer-gestos-confianza-umbral-y-confirmación).)*

**20.** Leer la cámara con un bucle `while` que no para, en lugar de con un `QTimer`, deja la ventana sin responder.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El `while` **bloquea el bucle de eventos**. Con el **`QTimer`**, se lee una imagen cada poco tiempo y, entre una y otra, la ventana sigue atendiendo clics y teclas. *(En los apuntes: [UD2, apartado 9](../UD2-pyside6-y-qt-designer/apuntes.md#9-cómo-arranca-una-aplicación-qapplication-y-el-bucle-de-eventos).)*

**21.** El detector de gestos tiene que heredar de `QWidget` para tener señales propias.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* El detector **no se ve**: con **`QObject`** basta para tener señales propias y un `QTimer`. Si se crea con la ventana como **padre**, se destruye con ella. *(En los apuntes: [UD4, apartado 8, «La ventana con gestos: detector, herencia, acción marcable y nota»](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#la-ventana-con-gestos-detector-herencia-acción-marcable-y-nota).)*

**22.** Une cada pregunta que se hace una aplicación con lo que necesita para responderla.

| | Pregunta | | Lo que necesita |
|---|---|---|---|
| 1 | ¿Tiene la persona los brazos levantados? | a | Un marcador o una superficie reconocida en la imagen |
| 2 | ¿Es un pulgar arriba? | b | El ángulo entre la cadera, la rodilla y el tobillo |
| 3 | ¿Dónde se dibuja la etiqueta del objeto? | c | El texto que ha reconocido el modelo de voz |
| 4 | ¿Está la rodilla doblada? | d | La posición de las muñecas respecto a los hombros, con el modelo de postura |
| | | e | La forma de la mano, con sus 21 puntos |

1 → **d** &nbsp;&nbsp;&nbsp; 2 → **e** &nbsp;&nbsp;&nbsp; 3 → **a** &nbsp;&nbsp;&nbsp; 4 → **b**

*Por qué:* El modelo de postura da 33 puntos del cuerpo, con los que se comparan posiciones, como la muñeca y el hombro, o se calculan ángulos, como el de la rodilla. La forma de la mano la da el reconocedor de gestos. La realidad aumentada necesita una referencia en la imagen para dibujar en el sitio correcto. *(En los apuntes: [UD4, apartado 5](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#5-el-cuerpo-y-la-realidad-aumentada).)*

**23.** Una aplicación de escritorio que se maneje solo con gestos, sin teclado, es más accesible.

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☒

*Por qué:* No todo el mundo puede hacer gestos, y el reconocimiento se equivoca: siempre tiene que haber una **alternativa**, y todo debe poder hacerse **con el teclado**. *(En los apuntes: [UD4, apartado 6](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#6-diseñar-una-interfaz-natural-con-criterio).)*

**24.** En un almacén ruidoso conviene usar órdenes de voz cortas, pocas y distintas entre sí, y pedir confirmación antes de eliminar.

**V** ☒ &nbsp;&nbsp;&nbsp; **F** ☐

*Por qué:* El **ruido** provoca errores de reconocimiento, y con pocas órdenes distintas es más fácil acertar. Antes de algo **irreversible**, se confirma diciendo cuál; si no entiende la respuesta, no hace nada. *(En los apuntes: [UD4, apartado 3](../UD4-interfaces-naturales/apuntes-reconocer-disenar-y-probar.md#3-la-voz).)*

**25.** Une cada prueba con su tipo.

| | Prueba | | Tipo |
|---|---|---|---|
| 1 | Tras cambiar el orden de los parámetros del `Buscador`, se vuelven a pasar todas las pruebas | a | Unitaria |
| 2 | Se comprueba que `media([4, 2])` da 3, sin ventana ni base de datos | b | De integración |
| 3 | Se escribe un registro en la ventana y se comprueba que queda en la base de datos | c | De usabilidad |
| 4 | Una persona que no conoce la aplicación intenta añadir y eliminar un registro sin ayuda | d | De humo |
| | | e | De regresión |

1 → **e** &nbsp;&nbsp;&nbsp; 2 → **a** &nbsp;&nbsp;&nbsp; 3 → **b** &nbsp;&nbsp;&nbsp; 4 → **c**

*Por qué:* El tipo depende de **qué** se comprueba: una pieza sola (unitaria), varias piezas juntas (integración), que lo que funcionaba sigue funcionando tras un cambio (regresión) o que las personas consiguen usarla (usabilidad). *(En los apuntes: [UD3, apartado 3, «Pruebas que no engañan»](../UD3-componentes-reutilizables/apuntes.md#pruebas-que-no-engañan).)*
