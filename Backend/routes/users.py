from flask import Blueprint, request, jsonify
from cosmos_db import save_user

user_bp = Blueprint("users", __name__)


@user_bp.route("/save-user", methods=["POST"])
def save_user_route():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "error": "No valid JSON data received."
            }), 400

        name = str(data.get("name", "")).strip()
        email = str(data.get("email", "")).strip().lower()
        city = str(data.get("city", "")).strip()

        if not name:
            return jsonify({"error": "Name is required."}), 400

        if not email:
            return jsonify({"error": "Email is required."}), 400

        if not city:
            return jsonify({"error": "City is required."}), 400

        user = {
            "name": name,
            "email": email,
            "city": city,

            # Alert preferences
            "rain": bool(data.get("rain", False)),
            "thunderstorm": bool(data.get("thunderstorm", False)),
            "airQuality": bool(data.get("airQuality", False)),
            "temperature": bool(data.get("temperature", False)),
            "humidity": bool(data.get("humidity", False)),
            "wind": bool(data.get("wind", False)),
        }

        # Save or update user in Cosmos DB
        save_user(user)

        print(f"User saved successfully: {email}")

        return jsonify({
            "message": "User preferences saved successfully.",
            "user": user
        }), 200

    except Exception as e:
        print("Error saving user to Cosmos DB:", e)

        return jsonify({
            "error": "Failed to save user preferences."
        }), 500