# valora-qt · Manual de usuario

`valora-qt` recoge valoraciones **anónimas** de un módulo: cada persona da de 1 a 5 estrellas al **docente**, a los **materiales** y a las **clases**. Con todas las valoraciones guardadas, muestra la media de cada categoría y una **nota global**, en la que cada categoría cuenta según su peso.

Se maneja con el ratón, con el teclado o con gestos de la mano ante la cámara, y las tres formas hacen lo mismo.

## Contenido

- [Instalar y abrir](#instalar-y-abrir)
- [La ventana](#la-ventana)
- [Valorar](#valorar)
- [Valorar con gestos de la mano](#valorar-con-gestos-de-la-mano)
- [Cambiar los pesos](#cambiar-los-pesos)
- [Problemas frecuentes](#problemas-frecuentes)
- [Guía de referencia](#guía-de-referencia)

## Instalar y abrir

Hace falta Python 3.12 y, para los gestos, una cámara. La carpeta de `valora-qt` tiene que estar en una ruta corta y sin ñ, tildes ni espacios, por ejemplo `C:\dam\di\valora-qt`.

1. En PowerShell, en la carpeta de `valora-qt`, la primera vez:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Para los gestos, descarga también el modelo que los reconoce (unos 8 MB), en la misma carpeta:

   ```powershell
   Invoke-WebRequest https://storage.googleapis.com/mediapipe-models/gesture_recognizer/gesture_recognizer/float16/latest/gesture_recognizer.task -OutFile gesture_recognizer.task
   ```

3. Para abrirla, con el entorno activado (la línea empieza por `(.venv)`):

   ```powershell
   python main.py
   ```

La primera vez se crea `valora.db`, el archivo donde se guardan las valoraciones, en la misma carpeta.

## La ventana

| Zona | Qué tiene |
|---|---|
| Menú **Valoración** | Guardar valoración, Pesos…, Gestos de la mano y Salir |
| **Nueva valoración** | Una fila de cinco estrellas por categoría y el botón «Guardar valoración» |
| **Resumen** | Cuántas valoraciones hay, la media de cada categoría, la nota global y el botón «Pesos…» |
| Barra de estado, abajo | Qué acaba de pasar: «Valoración guardada», el gesto que se ha entendido… |

Si todavía no hay ninguna valoración, el resumen dice «Aún no hay valoraciones» y las medias salen con una raya.

## Valorar

1. Da una nota a cada categoría:
   - **con el ratón**, un clic en la estrella: la cuarta estrella es un 4;
   - **con el teclado**, `Tab` (o `Alt + D`, `Alt + M` y `Alt + C`) lleva a cada categoría, y en ella las teclas `1` a `5` dan esa nota, las flechas suben o bajan una estrella, `Inicio` pone 1 y `Fin` pone 5.
2. «Guardar valoración» se activa cuando las tres categorías tienen nota. Púlsalo, o pulsa `Intro` o `Ctrl + S`.
3. La barra de estado dice «Valoración guardada», las estrellas se vacían para la siguiente persona y el resumen cuenta una valoración más.

Solo se guardan las tres notas: nada dice quién ha valorado.

## Valorar con gestos de la mano

1. Menú **Valoración → Gestos de la mano** (`Ctrl + G`). Se enciende la cámara y la opción sale marcada.
2. Ponte a unos 50 cm de la cámara, con luz, y haz el gesto con la mano entera a la vista:

   | Gesto | Qué hace, en la categoría que tiene el foco |
   |---|---|
   | Pulgar arriba | Una estrella más |
   | Pulgar abajo | Una estrella menos |
   | Victoria (índice y corazón en V) | Pasa a la categoría siguiente; después de clases, vuelve a docente |
   | Puño | Deja la categoría sin nota |
   | Palma abierta | Guarda la valoración, si las tres categorías tienen nota |

3. La barra de estado dice qué ha entendido: «Pulgar arriba: Docente, 4 de 5».
4. Para repetir el mismo gesto, baja la mano y vuelve a hacerlo: mantener el gesto cuenta una sola vez.
5. Para apagar la cámara, otra vez `Ctrl + G`: la barra de estado dice «Gestos desactivados». También se apaga al cerrar `valora-qt`.

El ratón y el teclado siguen funcionando con los gestos encendidos.

## Cambiar los pesos

Los pesos dicen cuánto cuenta cada categoría en la nota global, en %. Al principio son 40 % docente, 30 % materiales y 30 % clases.

1. «Pesos…» o `Ctrl + P`.
2. Cambia los tres pesos: con las flechas suben y bajan de 5 en 5. Tienen que **sumar 100**: si no, el diálogo dice cuánto falta o sobra y «Aceptar» está desactivado.
3. «Aceptar» (o `Intro`) los guarda, y la nota global se recalcula con todas las valoraciones. «Cancelar» (o `Esc`) no cambia nada.

## Problemas frecuentes

| Qué pasa | Qué hacer |
|---|---|
| «Guardar valoración» está en gris | Falta la nota de alguna categoría |
| «No se ha podido abrir la cámara.» | Cierra los otros programas que usan la cámara. En Windows, en *Configuración → Privacidad y seguridad → Cámara*, tienen que estar activados el acceso a la cámara y el de las aplicaciones de escritorio |
| «No se ha podido cargar el modelo de gestos» | Falta `gesture_recognizer.task` en la carpeta de `valora-qt`, o la descarga se cortó: descárgalo otra vez, como en [Instalar y abrir](#instalar-y-abrir) |
| Un gesto no hace nada | Tiene que verse la mano entera, con luz. Para repetir un gesto, baja la mano antes. Mira en la barra de estado qué ha entendido |
| El gesto va a otra categoría | Los gestos van a la categoría que tiene el foco (la que tiene el marco). Cámbiala con victoria, con `Tab` o con un clic |
| «No se ha podido leer la base de datos» o «No se ha podido guardar…» | El mensaje dice el motivo. Si `valora.db` está abierta en otro programa, ciérralo |
| Empezar de cero | Con `valora-qt` cerrada, borra `valora.db`: al abrirla se crea vacía, con los pesos de partida |

## Guía de referencia

**Teclado**

| Tecla | Qué hace |
|---|---|
| `Tab` y `Mayús + Tab` | Pasa a la categoría o al botón siguiente o anterior |
| `Alt + D`, `Alt + M` y `Alt + C` | Van a docente, materiales y clases |
| `1` a `5` | Esa nota, en la categoría que tiene el foco |
| Flecha derecha y flecha izquierda | Una estrella más o una menos (entre 1 y 5) |
| `Inicio` y `Fin` | Nota 1 y nota 5 |
| `Intro` o `Ctrl + S` | Guarda la valoración, si están las tres notas |
| `Ctrl + P` | Abre los pesos |
| `Ctrl + G` | Enciende o apaga los gestos de la mano |
| `Ctrl + Q` | Cierra `valora-qt` |

**Gestos**

| Gesto | Qué hace |
|---|---|
| Pulgar arriba y pulgar abajo | Una estrella más o una menos |
| Victoria | La categoría siguiente |
| Puño | Sin nota |
| Palma abierta | Guarda la valoración |

**El resumen**

| Dato | Cómo se calcula |
|---|---|
| Media de una categoría | La suma de sus notas entre el número de valoraciones, con un decimal |
| Nota global | Cada media por su peso, sumadas, y entre 100. Con medias 4.0, 3.0 y 5.0 y pesos 40, 30 y 30: (160 + 90 + 150) / 100 = 4.0 |
