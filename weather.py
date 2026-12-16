"""Weather lookup using the free Open-Meteo API (no API key needed)."""
from datetime import datetime

import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

# WMO weather codes -> (description, emoji)
CODES = {
    0: ("Clear sky", "☀️"), 1: ("Mainly clear", "🌤️"), 2: ("Partly cloudy", "⛅"), 3: ("Overcast", "☁️"),
    45: ("Fog", "🌫️"), 48: ("Freezing fog", "🌫️"),
    51: ("Light drizzle", "🌦️"), 53: ("Drizzle", "🌦️"), 55: ("Heavy drizzle", "🌦️"),
    61: ("Light rain", "🌧️"), 63: ("Rain", "🌧️"), 65: ("Heavy rain", "🌧️"),
    71: ("Light snow", "🌨️"), 73: ("Snow", "🌨️"), 75: ("Heavy snow", "❄️"),
    80: ("Light showers", "🌦️"), 81: ("Showers", "🌧️"), 82: ("Heavy showers", "⛈️"),
    95: ("Thunderstorm", "⛈️"), 96: ("Thunderstorm with hail", "⛈️"), 99: ("Severe thunderstorm", "⛈️"),
}


class WeatherError(Exception):
    """A problem that can be shown to the user."""


def describe(code):
    return CODES.get(code, ("Unknown", "❓"))


def get_weather(city, units="metric", days=5):
    city = (city or "").strip()
    if not city:
        raise WeatherError("Please enter a city name.")
    imperial = units == "imperial"
    try:
        geo = requests.get(GEO_URL, params={"name": city, "count": 1, "language": "en"}, timeout=10)
        geo.raise_for_status()
        results = geo.json().get("results")
        if not results:
            raise WeatherError(f'Could not find a city named "{city}".')
        place = results[0]
        resp = requests.get(FORECAST_URL, timeout=10, params={
            "latitude": place["latitude"], "longitude": place["longitude"], "timezone": "auto", "forecast_days": days,
            "temperature_unit": "fahrenheit" if imperial else "celsius",
            "wind_speed_unit": "mph" if imperial else "kmh",
            "current": "temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,weather_code",
            "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        })
        resp.raise_for_status()
    except requests.RequestException:
        raise WeatherError("Could not reach the weather service. Check your internet connection and try again.")

    data = resp.json()
    cur, daily = data["current"], data["daily"]
    desc, icon = describe(cur["weather_code"])
    forecast = []
    for i, day in enumerate(daily["time"]):
        d_desc, d_icon = describe(daily["weather_code"][i])
        forecast.append({
            "weekday": "Today" if i == 0 else datetime.strptime(day, "%Y-%m-%d").strftime("%a"),
            "description": d_desc, "icon": d_icon,
            "max": round(daily["temperature_2m_max"][i]), "min": round(daily["temperature_2m_min"][i]),
            "rain": daily["precipitation_probability_max"][i] or 0,
        })
    return {
        "place": {"name": place["name"], "region": place.get("admin1", ""), "country": place.get("country", "")},
        "units": {"temp": "°F" if imperial else "°C", "wind": "mph" if imperial else "km/h"},
        "current": {
            "temp": round(cur["temperature_2m"]), "feels_like": round(cur["apparent_temperature"]),
            "humidity": cur["relative_humidity_2m"], "wind": round(cur["wind_speed_10m"]),
            "description": desc, "icon": icon,
        },
        "forecast": forecast,
    }
