from flask import Flask, jsonify, render_template, request

from weather import WeatherError, get_weather

app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/weather")
def weather_api():
    try:
        return jsonify(get_weather(request.args.get("city", ""), request.args.get("units", "metric")))
    except WeatherError as e:
        return jsonify(error=str(e)), 400


if __name__ == "__main__":
    app.run(debug=True)
