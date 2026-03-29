from flask import Flask, jsonify
from flask_cors import CORS
import fastf1

app = Flask(__name__)
CORS(app)

fastf1.Cache.enable_cache('cache')

session = fastf1.get_session(2026, 'China', 'R')
session.load()

@app.route("/drivers")
def drivers():
    drivers = session.laps['Driver'].unique().tolist()
    return jsonify(drivers)

@app.route("/telemetry/<driver>")
def telemetry(driver):

    lap = session.laps.pick_driver(driver).pick_fastest()
    tel = lap.get_telemetry()

    data = {
        "distance": tel["Distance"].tolist(),
        "speed": tel["Speed"].tolist(),
        "throttle": tel["Throttle"].tolist(),
        "brake": tel["Brake"].tolist()
    }

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)