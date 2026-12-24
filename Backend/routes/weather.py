from flask import Blueprint, request, jsonify

from services.weather_service import fetch_weather


weather_bp = Blueprint(
    "weather",
    __name__
)


@weather_bp.route("/weather")
def weather():
    city = (request.args.get("city") or "").strip()

    if not city:
        return jsonify({"error": "City name is required."}), 400

    data, error, status_code = fetch_weather(city)

    if error or not data:
        return jsonify({"error": error or "Weather data unavailable."}), status_code

    return jsonify(data), 200