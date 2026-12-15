import sqlite3

conn = sqlite3.connect("sargazo.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS reportes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    municipio TEXT,
    estado TEXT,
    lat REAL,
    lon REAL,
    nivel_sargazo TEXT,
    fecha_reporte TEXT,
    toneladas_estimadas REAL
)
""")

puntos = [
    ("Playa Delfines", "Benito Juárez", "Quintana Roo", 21.0596, -86.7790, "alto", "2026-12-14", 120.5),
    ("Puerto Morelos - Ventana al Mar", "Puerto Morelos", "Quintana Roo", 20.8483, -86.8753, "medio", "2026-12-14", 45.0),
    ("Playa Fundadores", "Solidaridad", "Quintana Roo", 20.6213, -87.0747, "alto", "2026-12-14", 98.2),
    ("Tulum Zona Costera", "Tulum", "Quintana Roo", 20.2114, -87.4654, "bajo", "2026-12-14", 12.0),
    ("Mahahual", "Othón P. Blanco", "Quintana Roo", 18.7167, -87.7167, "medio", "2026-12-14", 30.0),
]

cur.executemany(
    """
    INSERT INTO reportes (nombre, municipio, estado, lat, lon, nivel_sargazo, fecha_reporte, toneladas_estimadas)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """,
    puntos,
)

conn.commit()

for fila in cur.execute("SELECT id, nombre, municipio, nivel_sargazo FROM reportes"):
    print(fila)

conn.close()
