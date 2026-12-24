import os
from flask import Flask
from flask_cors import CORS
from routes.weather import weather_bp
from routes.forecast import forecast_bp
from routes.rain_alert import rain_alert_bp
from routes.users import user_bp
from services.scheduler_service import start_scheduler


app = Flask(__name__)

# Allowed frontend origins (Render production + local development)
DEFAULT_ALLOWED_ORIGINS = [
    "https://rainalert-frontend.onrender.com",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

env_frontend_url = os.getenv("FRONTEND_URL", "")
extra_origins = [
    origin.strip().rstrip("/")
    for origin in env_frontend_url.split(",")
    if origin.strip()
]

ALLOWED_ORIGINS = list(dict.fromkeys(DEFAULT_ALLOWED_ORIGINS + extra_origins))

CORS(
    app,
    resources={r"/*": {"origins": ALLOWED_ORIGINS}},
    methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type"],
)

app.register_blueprint(weather_bp)
app.register_blueprint(forecast_bp)
app.register_blueprint(rain_alert_bp)
app.register_blueprint(user_bp)


# Start background scheduler
start_scheduler()


@app.route("/")
def home():
    return {
        "message": "RainAlert Backend Running",
        "status": "ok",
    }


@app.route("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(
        host="0.0.0.0",
        port=port,
        debug=False,
    )