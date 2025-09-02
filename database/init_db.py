import sqlite3
from pathlib import Path

# Definir path y conexión inicial a la base de datos
DB_PATH = Path("zonify_data/zonify.db")
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

# Crear estructura inicial de la base de datos para Zonify
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Tabla de propiedades
cursor.execute("""
CREATE TABLE IF NOT EXISTS propiedades (
    id TEXT PRIMARY KEY,
    titulo TEXT,
    descripcion TEXT,
    direccion TEXT,
    zona TEXT,
    ciudad TEXT,
    precio INTEGER,
    m2 INTEGER,
    habitaciones INTEGER,
    banos INTEGER,
    fecha_extraccion TEXT,
    fuente TEXT,
    url TEXT,
    last_seen_at TEXT
)
""")

# Tabla de imágenes
cursor.execute("""
CREATE TABLE IF NOT EXISTS imagenes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    propiedad_id TEXT,
    url_imagen TEXT,
    ruta_local TEXT,
    FOREIGN KEY(propiedad_id) REFERENCES propiedades(id)
)
""")

# Tabla de históricos (cambios de precio, etc.)
cursor.execute("""
CREATE TABLE IF NOT EXISTS historico_precio (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    propiedad_id TEXT,
    precio INTEGER,
    timestamp TEXT,
    fuente TEXT,
    FOREIGN KEY(propiedad_id) REFERENCES propiedades(id)
)
""")

# Tabla de predicciones del modelo ML
cursor.execute("""
CREATE TABLE IF NOT EXISTS predicciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    propiedad_id TEXT,
    tipo_prediccion TEXT,
    valor_predicho REAL,
    fecha_prediccion TEXT,
    modelo TEXT,
    FOREIGN KEY(propiedad_id) REFERENCES propiedades(id)
)
""")

conn.commit()
conn.close()

"Base de datos SQLite inicializada para Zonify con estructura completa."
