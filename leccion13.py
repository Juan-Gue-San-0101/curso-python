import sqlite3
import json

conn = sqlite3.connect("sargazo.db")
conn.row_factory = sqlite3.Row  # permite acceder a columnas por nombre: fila["nombre"]
cur = conn.cursor()

filas = cur.execute(
    """
    SELECT nombre, municipio, estado, lat, lon, nivel_sargazo, fecha_reporte, toneladas_estimadas
    FROM reportes
    """
).fetchall()

features = []
for p in filas:
    feature = {
        "type": "Feature",
        "properties": {
            "nombre": p["nombre"],
            "municipio": p["municipio"],
            "estado": p["estado"],
            "nivel_sargazo": p["nivel_sargazo"],
            "fecha_reporte": p["fecha_reporte"],
            "toneladas_estimadas": p["toneladas_estimadas"],
        },
        "geometry": {
            "type": "Point",
            "coordinates": [p["lon"], p["lat"]],  # GeoJSON usa [lon, lat]
        },
    }
    features.append(feature)

geojson = {
    "type": "FeatureCollection",
    "features": features,
}

with open("sargazo_desde_db.geojson", "w", encoding="utf-8") as f:
    json.dump(geojson, f, ensure_ascii=False, indent=2)

conn.close()

print(f"Se guardaron {len(features)} puntos en sargazo_desde_db.geojson")
