import json

# Datos de ejemplo: lugares en México donde se reporta sargazo
puntos = [
    {"nombre": "Cancún", "lat": 21.1619, "lon": -86.8515, "estado": "Quintana Roo"},
    {"nombre": "Puerto Morelos", "lat": 20.8483, "lon": -86.8753, "estado": "Quintana Roo"},
    {"nombre": "Playa del Carmen", "lat": 20.6296, "lon": -87.0739, "estado": "Quintana Roo"},
    {"nombre": "Tulum", "lat": 20.2114, "lon": -87.4654, "estado": "Quintana Roo"},
    {"nombre": "Mahahual", "lat": 18.7167, "lon": -87.7167, "estado": "Quintana Roo"},
]

# Guardar la lista en un archivo JSON
with open("puntos.json", "w", encoding="utf-8") as f:
    json.dump(puntos, f, ensure_ascii=False, indent=2)

# Leer el archivo JSON
with open("puntos.json", "r", encoding="utf-8") as f:
    cargados = json.load(f)

for p in cargados:
    print(p["nombre"], p["lat"], p["lon"], "-", p["estado"])