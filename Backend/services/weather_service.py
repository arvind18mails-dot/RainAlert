import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")


def _fetch_openweather(url, city, label):
    if not city or not city.strip():
        return None, "City name is required.", 400

    if not API_KEY:
        print(f"{label} API Error: OPENWEATHER_API_KEY is missing.")
        return None, "Weather service API key is not configured.", 503

    params = {
        "q": city.strip(),
        "appid": API_KEY,
        "units": "metric",
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 404:
            return None, f"City '{city.strip()}' not found.", 404

        if response.status_code == 401:
            print(f"{label} API Error: Invalid OPENWEATHER_API_KEY.")
            return None, "Weather service authentication failed.", 502

        response.raise_for_status()
        return response.json(), None, 200

    except requests.exceptions.Timeout:
        print(f"{label} API Error: Request timed out.")
        return None, "Weather service timed out. Please try again.", 504

    except requests.exceptions.RequestException as e:
        print(f"{label} API Error:", e)
        return None, "Unable to fetch weather data right now.", 502


def fetch_weather(city):
    return _fetch_openweather(
        "https://api.openweathermap.org/data/2.5/weather",
        city,
        "Weather",
    )


def fetch_forecast(city):
    return _fetch_openweather(
        "https://api.openweathermap.org/data/2.5/forecast",
        city,
        "Forecast",
    )


def get_weather(city):
    data, _, _ = fetch_weather(city)
    return data


def get_forecast(city):
    data, _, _ = fetch_forecast(city)
    return data