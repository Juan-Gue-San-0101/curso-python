import json

# Puntos de monitoreo de sargazo en México (datos de ejemplo)
puntos = [
    {
        "nombre": "Playa Delfines",
        "municipio": "Benito Juárez",
        "estado": "Quintana Roo",
        "lat": 21.0596,
        "lon": -86.7790,
        "nivel_sargazo": "alto",
        "fecha_reporte": "2026-12-14",
        "toneladas_estimadas": 120.5,
    },
    {
        "nombre": "Puerto Morelos - Ventana al Mar",
        "municipio": "Puerto Morelos",
        "estado": "Quintana Roo",
        "lat": 20.8483,
        "lon": -86.8753,
        "nivel_sargazo": "medio",
        "fecha_reporte": "2026-12-14",
        "toneladas_estimadas": 45.0,
    },
    {
        "nombre": "Playa Fundadores",
        "municipio": "Solidaridad",
        "estado": "Quintana Roo",
        "lat": 20.6213,
        "lon": -87.0747,
        "nivel_sargazo": "alto",
        "fecha_reporte": "2026-12-14",
        "toneladas_estimadas": 98.2,
    },
    {
        "nombre": "Tulum Zona Costera",
        "municipio": "Tulum",
        "estado": "Quintana Roo",
        "lat": 20.2114,
        "lon": -87.4654,
        "nivel_sargazo": "bajo",
        "fecha_reporte": "2026-12-14",
        "toneladas_estimadas": 12.0,
    },
    {
        "nombre": "Mahahual",
        "municipio": "Othón P. Blanco",
        "estado": "Quintana Roo",
        "lat": 18.7167,
        "lon": -87.7167,
        "nivel_sargazo": "medio",
        "fecha_reporte": "2026-12-14",
        "toneladas_estimadas": 30.0,
    },
]

# Convertir la lista de puntos a formato GeoJSON
features = []
for p in puntos:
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

# Guardar como archivo GeoJSON
with open("sargazo.geojson", "w", encoding="utf-8") as f:
    json.dump(geojson, f, ensure_ascii=False, indent=2)

print(f"Se guardaron {len(features)} puntos en sargazo.geojson")
