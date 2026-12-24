from flask import Blueprint, request, jsonify

from services.weather_service import fetch_forecast


rain_alert_bp = Blueprint(
    "rain_alert",
    __name__
)


@rain_alert_bp.route("/rain-alert")
def rain_alert():
    city = (request.args.get("city") or "").strip()

    if not city:
        return jsonify({"error": "City name is required."}), 400

    forecast, error, status_code = fetch_forecast(city)

    if error or not isinstance(forecast, dict):
        return jsonify({"error": error or "Forecast data unavailable."}), status_code

    forecast_items = forecast.get("list")
    if not isinstance(forecast_items, list):
        return jsonify({"error": "Forecast data unavailable."}), 502

    rain_conditions = {
        "Rain",
        "Drizzle",
        "Thunderstorm",
    }

    for item in forecast_items:
        weather_entries = item.get("weather") or []
        if not weather_entries:
            continue

        weather = weather_entries[0].get("main", "")

        if weather in rain_conditions:
            return jsonify({
                "rain": True,
                "time": item.get("dt_txt", "Forecast time unavailable"),
                "weather": weather,
                "message": "Carry Umbrella ☔",
            }), 200

    return jsonify({
        "rain": False,
        "message": "No rain expected in next few hours ☀️",
    }), 200