from flask import Blueprint, request, jsonify
import json
import os
import tempfile
import threading

user_bp = Blueprint("users", __name__)

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
USERS_FILE = os.path.join(BASE_DIR, "users.json")
_users_lock = threading.Lock()


def _load_users():
    if not os.path.exists(USERS_FILE):
        return []

    try:
        with open(USERS_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def _save_users(users):
    fd, tmp_path = tempfile.mkstemp(dir=BASE_DIR, prefix="users_", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as file:
            json.dump(users, file, indent=4)
        os.replace(tmp_path, USERS_FILE)
    except Exception:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


@user_bp.route("/save-user", methods=["POST"])
def save_user():
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "No valid JSON data received."}), 400

        name = str(data.get("name", "")).strip()
        email = str(data.get("email", "")).strip()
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

        with _users_lock:
            users = _load_users()

            # Update existing user if the same email is already registered
            existing_index = next(
                (
                    i for i, existing in enumerate(users)
                    if isinstance(existing, dict)
                    and str(existing.get("email", "")).strip().lower() == email.lower()
                ),
                None,
            )

            if existing_index is not None:
                users[existing_index] = user
                message = "Alert preferences updated successfully."
            else:
                users.append(user)
                message = "User saved successfully."

            _save_users(users)

        print("✅ User saved:", user)

        return jsonify({
            "message": message,
            "user": user,
        }), 200

    except Exception as e:
        print("❌ Error saving user:", e)
        return jsonify({"error": "Failed to save user preferences."}), 500