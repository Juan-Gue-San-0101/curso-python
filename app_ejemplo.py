import sqlite3
from flask import Flask, jsonify, render_template

app = Flask(__name__)
DB = "sargazo.db"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row  # permite usar fila["nombre"]
    return conn


@app.route("/")
def inicio():
    # Muestra la página del mapa (templates/index.html)
    return render_template("index.html")


@app.route("/api/sargazo")
def api_sargazo():
    # Lee los reportes desde SQLite y los convierte a GeoJSON
    conn = get_db()
    filas = conn.execute(
        """
        SELECT nombre, municipio, estado, lat, lon, nivel_sargazo, fecha_reporte, toneladas_estimadas
        FROM reportes
        """
    ).fetchall()
    conn.close()

    features = []
    for p in filas:
        features.append(
            {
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
                    "coordinates": [p["lon"], p["lat"]],  # GeoJSON: [lon, lat]
                },
            }
        )

    return jsonify({"type": "FeatureCollection", "features": features})


if __name__ == "__main__":
    # debug=True recarga al guardar cambios (solo para desarrollo)
    app.run(debug=True)
