from flask import Blueprint, request, jsonify

from services.weather_service import fetch_forecast


forecast_bp = Blueprint(
    "forecast",
    __name__
)


@forecast_bp.route("/forecast")
def forecast():
    city = (request.args.get("city") or "").strip()

    if not city:
        return jsonify({"error": "City name is required."}), 400

    data, error, status_code = fetch_forecast(city)

    if error or not data:
        return jsonify({"error": error or "Forecast data unavailable."}), status_code

    return jsonify(data), 200