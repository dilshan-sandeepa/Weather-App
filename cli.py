"""Terminal version:  python cli.py Colombo   |   python cli.py "New York" --units imperial"""
import argparse

from weather import WeatherError, get_weather

parser = argparse.ArgumentParser(description="Show the weather forecast for a city.")
parser.add_argument("city", nargs="+", help="City name")
parser.add_argument("--units", choices=["metric", "imperial"], default="metric")
args = parser.parse_args()

try:
    w = get_weather(" ".join(args.city), args.units)
except WeatherError as e:
    raise SystemExit(f"Error: {e}")

u, c, p = w["units"], w["current"], w["place"]
print(f"\n{p['name']}, {p['region']}, {p['country']}".replace(", ,", ","))
print(f"{c['icon']}  {c['temp']}{u['temp']}  {c['description']}")
print(f"Feels like {c['feels_like']}{u['temp']} | Humidity {c['humidity']}% | Wind {c['wind']} {u['wind']}\n")
for d in w["forecast"]:
    print(f"{d['weekday']:<6}{d['icon']}  {d['min']:>3}{u['temp']} / {d['max']:>3}{u['temp']}   rain {d['rain']}%   {d['description']}")
