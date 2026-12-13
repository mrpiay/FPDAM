# DI · Modelo de examen del F

Las soluciones, con su explicación: [soluciones del modelo de examen del F](modelo-F-solucion.md).

- El examen final tiene dos pruebas, las dos en clase y de la mitad de la nota cada una: la **prueba práctica**, en el ordenador, y la **prueba en papel**. La nota del F es la media de las dos.
- En el examen real, la prueba práctica no tiene solución previa: amplía o cambia [valora](../proyectos/valora/guia.md), tal como queda en la semana 12, con algo nuevo. Este modelo de examen le añade una exportación a CSV.

## Prueba práctica

- **Duración:** 50 minutos, en el ordenador.
- Se parte de valora tal como queda en la semana 12, que ya está instalada en `C:\dam\di\valora`. Para no tocarla, se trabaja en una copia, sin su base de datos ni el archivo de la exportación, en PowerShell:

```powershell
Copy-Item -Recurse C:\dam\di\valora C:\dam\di\final-valora
cd C:\dam\di\final-valora
Remove-Item valora.db, valoraciones.csv -ErrorAction SilentlyContinue
```

- Se ejecuta con el Python del entorno virtual de la copia, desde esa carpeta: `.venv\Scripts\python main.py`. Qt Designer se abre con `Start-Process .venv\Scripts\pyside6-designer.exe -WindowStyle Hidden`, y `ui_ventana.py` se regenera con `.venv\Scripts\pyside6-uic ventana.ui -o ui_ventana.py`.
- Al terminar, se hacen las cinco comprobaciones de abajo, en orden. Cada una que sale bien vale 2 puntos.

### Lo que hay que hacer

Añadir a valora la opción **«Exportar a CSV»** (`Ctrl+E`), en el menú «Valoración», detrás de «Pesos…», que escribe todas las valoraciones guardadas en `valoraciones.csv`, en la carpeta del proyecto: una cabecera, `numero;docente;materiales;clases`, y una fila por valoración, en el orden en que se guardaron, con las columnas separadas por `;`. Cada exportación escribe el archivo de nuevo entero. Al terminar, la barra de estado dice «Valoraciones exportadas a valoraciones.csv (N)» durante 3 segundos, con N el número de valoraciones. Sin valoraciones guardadas, la opción está desactivada.

- En `ventana.ui`, con Qt Designer, la acción `actionExportar`: `text` &Exportar a CSV, `shortcut` Ctrl+E y `enabled` desmarcado; en el menú `menuValora`, detrás de `actionPesos`.
- En `almacen.py`, la ruta del archivo, `RUTA_CSV` (`valoraciones.csv`, junto a `almacen.py`, como `RUTA_BD`), y la función `exportar_csv(valoras)`, que recibe la lista de `Valora` y escribe el archivo.
- En `ventana.py`, el método `exportar`, conectado a `actionExportar`, y, al final de `actualizar_resumen`, la línea que activa la opción solo si hay valoraciones.

### Comprobaciones

| Nº | Qué se hace | Qué tiene que salir |
|---|---|---|
| 1 | Se abre valora, sin valoraciones, y se despliega el menú «Valoración» | «Exportar a CSV», con `Ctrl+E`, detrás de «Pesos…» y antes de la línea de separación, desactivada. `Ctrl + E` no crea ningún archivo |
| 2 | Se guarda la valoración `4`, `3`, `5` (Docente, Materiales, Clases) y se pulsa `Ctrl + E` | La opción se ha activado, y la barra de estado dice «Valoraciones exportadas a valoraciones.csv (1)» |
| 3 | En otra terminal, en `C:\dam\di\final-valora`: `Get-Content valoraciones.csv` | Dos líneas: `numero;docente;materiales;clases` y `1;4;3;5` |
| 4 | Se guardan `2`, `3`, `3` y `5`, `1`, `4`, se hace clic en la cabecera «Docente» de la tabla y se pulsa `Ctrl + E`; después, otra vez `Get-Content valoraciones.csv` | La tabla pone primero la valoración 2, y la barra de estado dice «Valoraciones exportadas a valoraciones.csv (3)». El archivo tiene cuatro líneas, en el orden en que se guardaron: la cabecera, `1;4;3;5`, `2;2;3;3` y `3;5;1;4` |
| 5 | Se cierra valora y, en la terminal de la copia, `.venv\Scripts\python -m pytest -q` | Pasan todas las pruebas, sin ningún `failed`: las mismas que antes del cambio (`28 passed` con las de la guía) |

## Prueba en papel

- **Duración:** 1 hora y 30 minutos.
- **Contexto:** las preguntas son sobre las actividades de UD1 a UD4 y sobre [valora](../proyectos/valora/guia.md), las valoraciones anónimas de un módulo: `modelo.py` hace los cálculos, `almacen.py` guarda en SQLite, `ventana.ui` y `ventana.py` son la ventana, `selector_nota.py` es el componente de las estrellas y `gestos.py` y `ventana_gestos.py` añaden los gestos de la mano.
- **Verdadero o falso** (1 punto): se marca V o F. Cada acierto suma 1 punto, cada error resta 0,5 y una pregunta en blanco vale 0. Los errores solo restan dentro de esta parte, que nunca baja de 0: no quitan puntos de unir pares.
- **Unir pares** (1 punto): cada elemento de la izquierda va con uno de la derecha. La derecha tiene una opción de más, que no va con ninguno. Cada pareja bien unida vale 0,25, y las mal unidas no restan. La letra de cada pareja se escribe en la línea de debajo de la tabla.
- En total, 25 preguntas de 1 punto. **Con 20 puntos se obtiene un 10**: la nota, de 0 a 10, es puntos obtenidos × 10 / 20, y no pasa de 10.
- Cada pregunta trae el trozo de código o de diseño al que se refiere. No hay que escribir código.

---

**1.** Así se describe el diseño de valora en Penpot, en la semana 2. Une cada pieza del diseño con lo que decide o enseña.

```text
«Principal · vacía»: el menú, la barra de herramientas, «Nueva valoración» con las tres categorías y el botón,
«Resumen» con «Aún no hay valoraciones», la tabla vacía y la barra de estado;
«Principal · con datos»: lo mismo con dos valoraciones guardadas;
«Pesos»: el diálogo con los tres pesos, el aviso de cuánto falta o sobra, «Aceptar» y «Cancelar».
```

| | Pieza | | Qué decide o enseña |
|---|---|---|---|
| 1 | El wireframe | a | Cómo se ve: los colores de la paleta, la tipografía y los iconos |
| 2 | El mockup | b | La prueba de la aplicación con dos personas que no la conocen |
| 3 | El prototipo | c | Lo que se ve antes de que haya ningún dato: «Aún no hay valoraciones» y el botón de guardar desactivado |
| 4 | El tablero «Principal · vacía» | d | Qué hay en cada pantalla y dónde, en gris |
| | | e | Las pantallas enlazadas, para probar la navegación en el View mode |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**2.** En esta tabla de A11, el segundo problema, «Un botón con solo un icono», debería tener gravedad 4, igual que el primero, porque los dos obligan a probar qué pasa.

```markdown
| Problema | Heurística | Gravedad |
|---|---|---|
| 1. Se pierde lo escrito al cerrar | 5. Prevención de errores (y 3. Control y libertad: no hay vuelta atrás) | 4: pasa a cualquiera, impide recuperar el trabajo y no tiene arreglo |
| 2. Un botón con solo un icono | 6. Reconocer mejor que recordar y 10. Ayuda y documentación | 2: molesta y obliga a probar, pero no impide nada y se aprende |
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**3.** Con esta introducción del guion, si durante la prueba la persona pregunta «¿y ahora qué pulso?», quien facilita le indica el botón, para que pueda terminar la tarea y la prueba siga.

```text
INTRODUCCIÓN (se lee en voz alta)
Gracias por participar. Esto es una prueba de una aplicación para valorar un módulo:
se prueba la aplicación, no a ti. Di en voz alta lo que piensas y lo que buscas.
No vas a recibir ayuda. Puedes dejarlo cuando quieras.
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**4.** Son cuatro criterios de WCAG 2.2 de la auditoría de A12. Une cada criterio con lo que pide.

```markdown
| Criterio de WCAG 2.2 | Nivel | Se comprueba en |
|---|---|---|
| 1.4.3 Contraste mínimo | AA | Paso 2 |
| 2.1.1 Teclado | A | Paso 3 |
| 2.4.7 Foco visible | AA | Paso 3 |
| 4.1.2 Nombre, función, valor | A | Paso 4 |
```

| | Criterio | | Qué pide |
|---|---|---|---|
| 1 | 1.4.3 Contraste mínimo (AA) | a | Siempre se ve qué control tiene el foco |
| 2 | 2.1.1 Teclado (A) | b | Todo lo que se pulsa mide al menos 24 × 24 píxeles |
| 3 | 2.4.7 Foco visible (AA) | c | Cada control da al lector de pantalla su nombre y qué es |
| 4 | 4.1.2 Nombre, función, valor (A) | d | Texto normal con al menos 4,5:1 con su fondo; texto grande, 3:1 |
| | | e | Todo se puede hacer con el teclado |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**5.** En la paleta de valora, el aviso del diálogo de pesos, `#b3261e` sobre `#f5f5f5`, da 6,00:1: vale para texto normal.

```css
#aviso {
    color: #b3261e;
}
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**6.** Cada línea es de un archivo de valora (semana 9). `RUTA_BD` es un `Path`, `valoras` una lista de `Valora`, `pesos` un `Pesos`, `c` un `str` y `resumen` un `Resumen`. Une cada línea con el archivo en el que está.

| | Línea | | Archivo |
|---|---|---|---|
| 1 | `RUTA_BD = Path(__file__).with_name("valora.db")` | a | `modelo.py`: los cálculos, sin Qt ni SQL |
| 2 | `return sum(media(valoras, c) * pesos.peso(c) for c in CATEGORIAS) / 100` | b | `ventana.py`: copia en cada etiqueta un texto ya calculado |
| 3 | `self.ui.lblGlobal.setText(f"Nota global: {resumen.nota_global}")` | c | `selector_nota.py`: el componente de las estrellas |
| 4 | `border: 2px dashed #595959;` | d | `estilos.py`: el aspecto, en QSS |
| | | e | `almacen.py`: dónde y cómo se guarda, con SQL |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**7.** Con esta tabla, después de guardar «x» y borrarla con `DELETE FROM lecturas`, el siguiente título que se guarda con `?` no recibe el `id` que tenía «x».

```python
def crear_bd():
    # Solo la crea la primera vez: si la tabla ya existe, no hace nada
    ejecutar_sql("""
        CREATE TABLE IF NOT EXISTS lecturas (
            id     INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL
        )
    """)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**8.** `titulo` es un `str` y `self.campo_titulo` un `QLineEdit`. Con la línea `conexion.commit()` comentada en `ejecutar_sql`, al añadir «Sin commit» la lectura aparece en la lista, y solo desaparece al cerrar y volver a abrir la aplicación.

```python
    def anadir_lectura(self):
        titulo = self.campo_titulo.text().strip()
        if titulo:
            bd.insertar_lectura(titulo)
            # Se recarga: la lista enseña siempre lo que de verdad está guardado
            self.cargar_lecturas()
            self.campo_titulo.clear()
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**9.** `v` es una `Valora(4, 3, 5)`. `v.docente = 5` cambia la nota de docente de esa valoración.

```python
@dataclass(frozen=True)
class Valora:
    docente: int
    materiales: int
    clases: int

    def nota(self, categoria):
        """La nota de una categoría: valora.nota("docente")."""
        return getattr(self, categoria)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**10.** `self.ui.actionGuardar` es la `QAction` «Guardar valoración», con el atajo `Ctrl+S`, y `self.selectores` un `dict` de `str` a `SelectorNota`. Mientras falte alguna nota, `Ctrl + S` no guarda nada, aunque el menú esté cerrado.

```python
    def actualizar_guardar(self):
        """«Guardar» solo se activa cuando las tres categorías tienen nota."""
        completo = all(selector.nota > 0 for selector in self.selectores.values())
        self.ui.btnGuardar.setEnabled(completo)
        self.ui.actionGuardar.setEnabled(completo)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**11.** `resumen` es un `Resumen` y `self.etiqueta_pesos` un `QLabel`. Al aceptar 60, 20 y 20 % en el diálogo de pesos, la etiqueta sigue diciendo «Pesos: Docente 40 % · Materiales 30 % · Clases 30 %» hasta que se cierra y se vuelve a abrir valora.

```python
    texto_pesos = " · ".join(f"{NOMBRES[c]} {pesos.peso(c)} %" for c in CATEGORIAS)
    return Resumen(total, medias, formatear(nota_global(valoras, pesos)), texto_pesos)

# … (en ventana.py, al final de actualizar_resumen)

        self.etiqueta_pesos.setText(f"Pesos: {resumen.pesos}")
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**12.** `self.proxy` es el `QSortFilterProxyModel` del inventario. Con `raton`, sin tilde, en el campo de búsqueda, no queda ninguna fila: el filtro no distingue mayúsculas, pero compara letra a letra, y `o` no es `ó`.

```python
        # Sin distinguir mayúsculas («cable» encuentra «Cable») y en todas las columnas (-1)
        self.proxy.setFilterCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        self.proxy.setFilterKeyColumn(-1)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**13.** `self.ui.actionPesos` es la `QAction` «Pesos…». Para que la barra de estado diga «Cambia cuánto cuenta cada categoría en la nota global» mientras «Pesos…» está señalado en el menú, hay que conectar en `ventana.py` una señal de `actionPesos` con `showMessage`.

```python
        self.ui.actionPesos.triggered.connect(self.cambiar_pesos)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**14.** `nombre` es un `str` y `aceptado` un `bool`. Con «Ana» escrito en el diálogo y *Cancel*, el texto termina igualmente en `-- Ana`, porque `nombre` ya tiene lo escrito.

```python
    def insertar_firma(self):
        # getText devuelve dos valores: lo escrito y si se pulsó Aceptar
        nombre, aceptado = QInputDialog.getText(self, "Insertar firma", "Nombre:")
        if aceptado and nombre.strip():
            self.texto.appendPlainText(f"-- {nombre.strip()}")
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**15.** En la ventana de valora (semana 9), `selector` es un `SelectorNota` y `nombre` un `str`. Une cada uso del componente con lo que es en su API.

| | Uso | | Qué es |
|---|---|---|---|
| 1 | `selector.notaCambiada.connect(self.actualizar_guardar)` | a | Un método: vuelve a «sin nota» (0) |
| 2 | `selector.nota`, en `actualizar_guardar` | b | Las cinco estrellas de dentro, que la ventana recorre para leer la nota |
| 3 | `selector.limpiar()` | c | El nombre que dice el lector de pantalla; lo pone quien usa el componente |
| 4 | `selector.setAccessibleName(f"Nota de {nombre.lower()}")` | d | Una señal: avisa con la nota nueva cada vez que cambia |
| | | e | Una propiedad: la nota, de 0 a 5, que se lee como un atributo |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**16.** En `SelectorNota`, `self._nota` es un `int` de 0 a 5. Con esta línea, el lector de pantalla recibe el valor («4 de 5» o «Sin nota») del propio componente, y el nombre («Nota de docente») lo pone la ventana que lo usa.

```python
        # Lo que dice el lector de pantalla, además del nombre, que lo pone la ventana
        self.setAccessibleDescription(f"{self._nota} de 5" if self._nota else "Sin nota")
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**17.** `valor` es un `int` de 1 a 5 y `estrella` un `QToolButton`. Sin `valor=valor` en la `lambda`, cada estrella seguiría dando su propio número, porque cada `lambda` se crea en una vuelta distinta del `for`.

```python
        for valor in range(1, 6):
            estrella = QToolButton()
            # …
            # valor=valor: cada estrella recuerda su propio número
            estrella.clicked.connect(lambda _=False, valor=valor: self._set_nota(valor))
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**18.** `tmp_path` es un `Path` a una carpeta temporal y `monkeypatch`, la *fixture* de pytest que cambia algo solo durante una prueba. Con este *fixture*, las pruebas de integración no tocan `valora.db` ni los ajustes de verdad.

```python
@pytest.fixture
def ventana(qtbot, tmp_path, monkeypatch):
    # Una base de datos y unos ajustes nuevos, en una carpeta temporal: los de verdad no se tocan
    monkeypatch.setattr(almacen, "RUTA_BD", tmp_path / "prueba.db")
    monkeypatch.setattr("ventana.abrir_ajustes",
                        lambda: QSettings(str(tmp_path / "ajustes.ini"), QSettings.Format.IniFormat))
    almacen.crear_bd()
    v = VentanaConGestos()
    qtbot.addWidget(v)
    return v
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**19.** En la ventana de A42, `UMBRAL` es 0.6, `gesto` un `str` y `confianza` un `float` de 0 a 1. Con la palma abierta reconocida con una confianza de 0.55, la luz se enciende igualmente, porque `Open_Palm` es el gesto más probable.

```python
    def procesar(self, imagen):
        """Muestra la imagen, dice qué gesto ve el modelo y, si está seguro, lo aplica."""
        self.mostrar(imagen)
        gesto, confianza = reconocedor.reconocer(self.reconocedor, imagen)
        self.gesto.setText(f"Gesto: {gesto} ({confianza:.2f})")
        if confianza >= self.UMBRAL:
            self.aplicar_gesto(gesto)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**20.** El detector de valora lee la cámara con un `QTimer` cada 66 ms, y no con un `while`: entre una lectura y otra, Qt sigue atendiendo los clics y las teclas de la ventana.

```python
        # Un QTimer, no un bucle: entre una lectura y otra, Qt sigue atendiendo la ventana
        self._temporizador = QTimer(self)
        self._temporizador.timeout.connect(self._leer_fotograma)

    # … (en iniciar)

        self._temporizador.start(66)       # unos 15 fotogramas por segundo
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**21.** Las líneas de la izquierda son de `DetectorGestos`, en `gestos.py` de valora. `self._temporizador` es un `QTimer` y `self._captura` un `cv2.VideoCapture`. Une cada línea con lo que significa.

| | Línea | | Qué significa |
|---|---|---|---|
| 1 | `UMBRAL = 0.6` | a | Los fotogramas seguidos con el mismo gesto para darlo por bueno |
| 2 | `CONFIRMAR = 5` | b | Cierra la ventana de valora al apagar la cámara |
| 3 | `self._temporizador.start(66)` | c | Suelta la cámara, que no es de Qt, para que otros programas puedan usarla |
| 4 | `self._captura.release()` | d | La confianza mínima, de 0 a 1, para aceptar lo que ve el modelo |
| | | e | Unos 15 fotogramas por segundo |

1 → ____ &nbsp;&nbsp;&nbsp; 2 → ____ &nbsp;&nbsp;&nbsp; 3 → ____ &nbsp;&nbsp;&nbsp; 4 → ____

**22.** Con este `Contador` de dos umbrales, los ángulos 170, 95, 89, 91, 88, 92 y 170 no cuentan ninguna repetición, y los ángulos 170, 60, 45, 165, 50 y 170 cuentan 2.

```python
    DOBLADO = 70            # grados: por debajo, pasa a doblado
    ESTIRADO = 110          # grados: por encima, pasa a estirado; entre los dos, no cambia

    def __init__(self):
        self.repeticiones = 0
        self.doblado = False

    def actualizar(self, grados):
        if grados < self.DOBLADO:
            self.doblado = True
        elif grados > self.ESTIRADO and self.doblado:
            self.doblado = False
            self.repeticiones += 1          # cambio de estado: de doblado a estirado
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**23.** `datos` son los bytes de un trozo de audio y `self.cola` una `queue.Queue`. `recibir_audio` lo llama sounddevice desde su propio hilo; por eso solo deja el audio en la cola, y `escuchar`, que se ejecuta en el hilo de la ventana con un `QTimer`, es quien lo procesa.

```python
    def recibir_audio(self, datos, muestras, instante, estado):
        # sounddevice llama a este método desde su propio hilo, no desde el de la ventana:
        # por eso no toca ningún control, solo deja el trozo de audio en la cola
        self.cola.put(bytes(datos))

    def escuchar(self):
        while not self.cola.empty():
            self.procesar_audio(self.cola.get())
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**24.** En OpenCV, `(255, 0, 0)` es rojo, igual que `#ff0000` en una hoja de estilo.

```python
VERDE = (0, 200, 0)         # en OpenCV, los colores van en orden azul, verde y rojo
NEGRO = (0, 0, 0)
BLANCO = (255, 255, 255)
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐

**25.** `otra` es una `VentanaConGestos` nueva, con la misma base de datos temporal. Con una sola valoración, 5, 4 y 3, y los pesos 40, 30 y 30, la prueba pasa: la nota global es 4.1.

```python
def test_lo_guardado_sigue_al_volver_a_abrir(ventana, qtbot):
    valorar(qtbot, ventana, 5, 4, 3)
    ventana.close()
    otra = VentanaConGestos()                                    # la misma base de datos temporal
    qtbot.addWidget(otra)
    assert otra.ui.lblTotal.text() == "1 valoración"
    assert otra.ui.lblGlobal.text() == "Nota global: 4.1"       # (5 · 40 + 4 · 30 + 3 · 30) / 100
```

**V** ☐ &nbsp;&nbsp;&nbsp; **F** ☐
