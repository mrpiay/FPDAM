# valora-qt · Los datos guardados

Para quien mantiene `valora-qt`: qué se guarda, dónde y con qué estructura. Lo que se guarda sigue ahí al cerrar la aplicación: es su **información persistente**.

## Dónde se guarda

| Archivo | Qué es | Quién lo crea |
|---|---|---|
| `valora.db` | La base de datos SQLite, con las valoraciones y los pesos | `almacen.crear_bd()`, al abrir `valora-qt` la primera vez. Está junto a `almacen.py` (`RUTA_BD`) |
| `gesture_recognizer.task` | El modelo ya entrenado de MediaPipe. No son datos de la aplicación: se puede borrar y volver a descargar | La orden `Invoke-WebRequest` de la instalación (`MANUAL.md`). `gestos.py` lo lee de su misma carpeta (`MODELO`) |

Todo el SQL está en `almacen.py`; ningún otro archivo abre `valora.db`.

## La tabla `valora`

Una fila por valoración. Es anónima: no hay ninguna columna que diga quién valoró ni cuándo.

| Columna | Tipo | Restricciones | Qué guarda |
|---|---|---|---|
| `id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Un número distinto para cada fila, que pone SQLite |
| `docente` | `INTEGER` | `NOT NULL`, `CHECK (docente BETWEEN 1 AND 5)` | La nota del docente, de 1 a 5 |
| `materiales` | `INTEGER` | `NOT NULL`, `CHECK (materiales BETWEEN 1 AND 5)` | La nota de los materiales, de 1 a 5 |
| `clases` | `INTEGER` | `NOT NULL`, `CHECK (clases BETWEEN 1 AND 5)` | La nota de las clases, de 1 a 5 |

Con `CHECK`, SQLite rechaza una nota fuera de 1 a 5 (`sqlite3.IntegrityError`), aunque el código intentara guardarla. «Sin nota» (0) solo existe en la ventana: una valoración se guarda con las tres notas.

## La tabla `pesos`

Una sola fila, con los pesos de la nota global, en %.

| Columna | Tipo | Restricciones | Qué guarda |
|---|---|---|---|
| `id` | `INTEGER` | `PRIMARY KEY`, `CHECK (id = 1)` | Siempre 1: no puede haber otra fila |
| `docente` | `INTEGER` | `NOT NULL` | El peso del docente |
| `materiales` | `INTEGER` | `NOT NULL` | El peso de los materiales |
| `clases` | `INTEGER` | `NOT NULL` | El peso de las clases |

Mientras nadie cambia los pesos, la tabla está vacía y `almacen.leer_pesos()` devuelve los de partida, `Pesos(40, 30, 30)`, de `modelo.py`. `almacen.guardar_pesos()` usa `INSERT OR REPLACE`: la primera vez inserta la fila 1 y después la sustituye. Que sumen 100 lo comprueba el modelo (`Pesos.validos`), no la base de datos.

## Lo que no se guarda

| Dato | Por qué no |
|---|---|
| Las medias y la nota global | Se calculan cada vez con `modelo.resumir()`: no pueden quedar desactualizadas, y al cambiar los pesos se recalculan solas |
| Quién valoró y cuándo | Las valoraciones son anónimas |
| Si los gestos estaban encendidos | La cámara solo se enciende cuando se pide |

## Un ejemplo

Con dos valoraciones y los pesos cambiados a 60, 20 y 20:

| `valora`: `id` | `docente` | `materiales` | `clases` |
|---|---|---|---|
| 1 | 4 | 3 | 5 |
| 2 | 2 | 3 | 3 |

| `pesos`: `id` | `docente` | `materiales` | `clases` |
|---|---|---|---|
| 1 | 60 | 20 | 20 |

## Consultar los datos

Con `valora-qt` cerrada, en la carpeta del proyecto:

```powershell
python -c "import sqlite3; c = sqlite3.connect('valora.db'); print(c.execute('SELECT * FROM valora').fetchall()); print(c.execute('SELECT * FROM pesos').fetchall())"
```

Con el ejemplo de arriba, sale `[(1, 4, 3, 5), (2, 2, 3, 3)]` y `[(1, 60, 20, 20)]`.
