import sqlite3
from pathlib import Path
from typing import List, Dict, Any, Optional

DB_PATH = Path("zonify_data/zonify.db")

def get_connection():
    return sqlite3.connect(DB_PATH)

# --------------------- PROPIEDADES ---------------------

def guardar_propiedad(data: Dict[str, Any]) -> None:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT OR REPLACE INTO propiedades (
                id, titulo, descripcion, direccion, zona, ciudad,
                precio, m2, habitaciones, banos, fecha_extraccion,
                fuente, url, last_seen_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data.get("id"),
            data.get("titulo"),
            data.get("descripcion"),
            data.get("direccion"),
            data.get("zona"),
            data.get("ciudad"),
            data.get("precio"),
            data.get("m2"),
            data.get("habitaciones"),
            data.get("banos"),
            data.get("fecha_extraccion"),
            data.get("fuente"),
            data.get("url"),
            data.get("last_seen_at")
        ))
        conn.commit()

def obtener_propiedades(filtros: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        query = "SELECT * FROM propiedades"
        params = []

        if filtros:
            clauses = []
            for key, value in filtros.items():
                clauses.append(f"{key} = ?")
                params.append(value)
            query += " WHERE " + " AND ".join(clauses)

        cursor.execute(query, params)
        rows = cursor.fetchall()

        return [dict(row) for row in rows]

# --------------------- IMÁGENES ---------------------

def guardar_imagen(propiedad_id: str, url_imagen: str, ruta_local: str) -> None:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO imagenes (propiedad_id, url_imagen, ruta_local)
            VALUES (?, ?, ?)
        """, (propiedad_id, url_imagen, ruta_local))
        conn.commit()

def obtener_imagenes(propiedad_id: str) -> List[Dict[str, Any]]:
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM imagenes WHERE propiedad_id = ?", (propiedad_id,))
        rows = cursor.fetchall()
        return [dict(row) for row in rows]

# --------------------- HISTÓRICO ---------------------

def guardar_precio_historico(propiedad_id: str, precio: int, timestamp: str, fuente: str) -> None:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO historico_precio (propiedad_id, precio, timestamp, fuente)
            VALUES (?, ?, ?, ?)
        """, (propiedad_id, precio, timestamp, fuente))
        conn.commit()

# --------------------- PREDICCIONES ---------------------

def guardar_prediccion(propiedad_id: str, tipo: str, valor: float, fecha: str, modelo: str) -> None:
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO predicciones (propiedad_id, tipo_prediccion, valor_predicho, fecha_prediccion, modelo)
            VALUES (?, ?, ?, ?, ?)
        """, (propiedad_id, tipo, valor, fecha, modelo))
        conn.commit()