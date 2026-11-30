# Buscador

Componente de PySide6 para buscar: una etiqueta, una caja de texto y un botón «Limpiar». Avisa con una señal cada vez que cambia el texto, para filtrar con él una tabla, una lista o lo que haga falta. Solo depende de PySide6.

## Uso

```python
from buscador import Buscador

buscador = Buscador()
buscador.busquedaCambiada.connect(lambda texto: print("Buscando", texto))
layout.addWidget(buscador)
```

Para colocarlo en Qt Designer: un *Widget* donde tiene que ir, clic derecho → *Promote to…*, con la clase `Buscador` y la cabecera `buscador.h`.

## Interfaz

| Tipo | Nombre | Qué hace |
|---|---|---|
| Constructor | `Buscador(parent=None, etiqueta="&Buscar:")` | Crea el componente. `etiqueta` es el texto de la etiqueta, con `&` delante de la letra del atajo |
| Propiedad | `texto` (`str`) | El texto que se busca; se lee y se cambia como un atributo. Valor por defecto: `""` |
| Método | `limpiar()` | Borra el texto y devuelve el foco a la caja |
| Señal | `busquedaCambiada(str)` | Se emite cada vez que cambia el texto, con el texto nuevo |

## Accesibilidad

- `Alt` más la letra de la etiqueta (`Alt + B`, por defecto) lleva el foco a la caja.
- La caja y el botón tienen nombre accesible: la caja, el texto de su etiqueta sin `&` ni dos puntos («Buscar» con la etiqueta por defecto), y el botón, «Limpiar búsqueda».
- «Limpiar» solo está activado si hay algo escrito.

## Pruebas

En `test_buscador.py`, con pytest y pytest-qt: `python -m pytest -v`.

## Instalarlo en otro proyecto

`python -m build`, en la carpeta de `pyproject.toml`, crea `dist\buscador_dam-0.1.0-py3-none-any.whl`. En el otro proyecto, con su entorno activado: `pip install` y la ruta de ese archivo.
