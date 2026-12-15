import sqlite3
from flask import Flask, jsonify, render_template, request, redirect, url_for

app = Flask(__name__)
DB = "sargazo.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/api/sargazo")
def api_sargazo():
    conn = get_db()
    filas = conn.execute("""
    SELECT nombre, municipio, estado, lat, lon, nivel_sargazo, fecha_reporte, toneladas_estimadas
    FROM reportes
""").fetchall()
    conn.close()

    features = []
    for p in filas:
        features.append({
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
        })

    return jsonify({"type": "FeatureCollection", "features": features})


@app.route("/agregar", methods=["GET", "POST"])
def agregar():
    if request.method == "POST":
        nombre = request.form["nombre"]
        municipio = request.form ["municipio"]
        estado = request.form ["estado"]
        lat = float(request.form["lat"])
        lon = float(request.form["lon"])
        nivel_sargazo = request.form["nivel_sargazo"]
        fecha_reporte = request.form["fecha_reporte"]
        toneladas_estimadas = float(request.form["toneladas_estimadas"])

        conn = get_db()
        conn.execute(
            """
            INSERT INTO reportes (nombre, municipio, estado, lat, lon, nivel_sargazo, fecha_reporte, toneladas_estimadas)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (nombre, municipio, estado, lat, lon, nivel_sargazo, fecha_reporte, toneladas_estimadas),
        )
        conn.commit()
        conn.close()

        return redirect(url_for("inicio"))
    return render_template("agregar.html")

def init_db():
    conn = get_db()
    conn.execute("""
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
    conn.commit()
    conn.close()

init_db()

if __name__ == "__main__":
    app.run(debug=True)
