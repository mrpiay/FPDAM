# La base de datos de listareas: aquí está todo el SQL. No usa Qt
import sqlite3
from pathlib import Path

# El archivo de la base de datos, junto a este bd.py, se ejecute desde donde se ejecute
RUTA = Path(__file__).with_name("tareas.db")


def ejecutar_sql(sql, valores=()):
    """Ejecuta una consulta y devuelve sus filas (una lista vacía si no devuelve ninguna)."""
    # Abre la conexión (si el archivo no existe, lo crea vacío)
    conexion = sqlite3.connect(RUTA)
    try:
        # Ejecuta la consulta, con los valores en el lugar de los ?
        cursor = conexion.execute(sql, valores)
        # Lee todas las filas del resultado: una tupla por fila
        filas = cursor.fetchall()
        # Confirma los cambios: sin commit, no se guardan
        conexion.commit()
        return filas
    finally:
        # Se ejecuta siempre, haya ido bien o haya fallado: la conexión se cierra
        conexion.close()


def crear_bd():
    # Crea la tabla, si no existe: un id que pone SQLite y el texto de la tarea
    ejecutar_sql("""
        CREATE TABLE IF NOT EXISTS tareas (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            texto TEXT NOT NULL
        )
    """)


def insertar_tarea(texto):
    # El texto va en el ?, nunca pegado dentro del SQL
    ejecutar_sql("INSERT INTO tareas (texto) VALUES (?)", (texto,))


def obtener_tareas():
    # Una tupla (id, texto) por tarea, en el orden en que se añadieron: [(1, 'Repasar SQL'), ...]
    return ejecutar_sql("SELECT id, texto FROM tareas ORDER BY id")


def eliminar_tarea(id_tarea):
    # Borra solo la tarea con ese id
    ejecutar_sql("DELETE FROM tareas WHERE id = ?", (id_tarea,))
