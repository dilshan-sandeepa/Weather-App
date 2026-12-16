# Weather App (Python)

Search any city and get the current weather and a 5-day forecast. Uses the free [Open-Meteo](https://open-meteo.com) API, so **no API key is needed**.

## Features
- Current temperature, feels-like, humidity and wind
- 5-day forecast with weather icons and rain chance
- °C / °F switch, and it remembers your last city
- Web version (Flask) and terminal version

## Run
Requires Python 3.9+.

```bash
pip install -r requirements.txt
python app.py              # web app at http://127.0.0.1:5000
python cli.py Colombo      # terminal version
python cli.py "New York" --units imperial
```

## Files
- `weather.py`: fetches and formats the data (shared by both versions)
- `app.py`: Flask server with the `/api/weather?city=...&units=metric` endpoint
- `cli.py`: terminal version
- `templates/`, `static/`: the web page, styles and script

## Ideas to extend
Hourly forecast, a map, saved favourite cities, or an air-quality panel.
