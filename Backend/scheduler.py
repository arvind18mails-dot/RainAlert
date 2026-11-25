import json
import os
import time
import scheduler
from datetime import datetime


from services.weather_service import get_forecast
from services.air_quality_services import (
    get_coordinates,
    get_air_quality
)
from email_service import send_email


ALERT_FILE = "sent_alerts.json"


# ==================================================
# CREATE ALERT FILE
# ==================================================

def create_alert_file():

    if not os.path.exists(ALERT_FILE):

        with open(ALERT_FILE, "w") as file:
            json.dump([], file)


# ==================================================
# CHECK IF ALERT WAS ALREADY SENT TODAY
# ==================================================

def already_sent(email, city, alert_type):

    create_alert_file()

    today = datetime.now().strftime("%Y-%m-%d")

    try:

        with open(ALERT_FILE, "r") as file:
            alerts = json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):

        alerts = []

    for alert in alerts:

        if (
            alert.get("email") == email
            and alert.get("city") == city
            and alert.get("alert_type") == alert_type
            and alert.get("date") == today
        ):

            return True

    return False


# ==================================================
# SAVE ALERT
# ==================================================

def save_alert(email, city, alert_type):

    create_alert_file()

    today = datetime.now().strftime("%Y-%m-%d")

    try:

        with open(ALERT_FILE, "r") as file:
            alerts = json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):

        alerts = []

    alerts.append({
        "email": email,
        "city": city,
        "alert_type": alert_type,
        "date": today
    })

    with open(ALERT_FILE, "w") as file:

        json.dump(
            alerts,
            file,
            indent=4
        )


# ==================================================
# SEND ALERT EMAIL
# ==================================================

def send_alert(user, alert_type, subject, message):

    email = user.get("email", "")
    city = user.get("city", "")

    if already_sent(
        email,
        city,
        alert_type
    ):

        print(
            f"✅ {alert_type} alert already sent today "
            f"to {email}"
        )

        return

    success = send_email(
        subject=subject,
        body=message,
        receiver=email
    )

    if success:

        save_alert(
            email,
            city,
            alert_type
        )

        print(
            f"✅ {alert_type} email sent to {email}"
        )

    else:

        print(
            f"❌ Failed to send {alert_type} "
            f"email to {email}"
        )


# ==================================================
# CHECK WEATHER
# ==================================================

def check_weather():

    print("\n🌦 Checking weather...")

    try:

        # ------------------------------------------
        # READ USERS
        # ------------------------------------------

        with open("users.json", "r") as file:

            users = json.load(file)

        # ------------------------------------------
        # CHECK EACH USER
        # ------------------------------------------

        for user in users:

            name = user.get("name", "")
            email = user.get("email", "")
            city = user.get("city", "")

            print("\n--------------------------------")
            print(f"👤 User: {name}")
            print(f"📧 Email: {email}")
            print(f"📍 City: {city}")
            print("--------------------------------")

            # --------------------------------------
            # USER PREFERENCES
            # --------------------------------------

            rain_enabled = user.get(
                "rain",
                False
            )

            thunderstorm_enabled = user.get(
                "thunderstorm",
                False
            )

            air_quality_enabled = user.get(
                "airQuality",
                False
            )

            temperature_enabled = user.get(
                "temperature",
                False
            )

            humidity_enabled = user.get(
                "humidity",
                False
            )

            wind_enabled = user.get(
                "wind",
                False
            )

            print("🔔 Preferences:")
            print(f"🌧 Rain: {rain_enabled}")
            print(f"⛈ Thunderstorm: {thunderstorm_enabled}")
            print(f"🌍 Air Quality: {air_quality_enabled}")
            print(f"🌡 Temperature: {temperature_enabled}")
            print(f"💧 Humidity: {humidity_enabled}")
            print(f"💨 Wind: {wind_enabled}")

            # ======================================
            # WEATHER FORECAST
            # ======================================

            forecast = get_forecast(city)

            if forecast is None:

                print(
                    f"❌ Could not get forecast for {city}"
                )

                continue

            if "list" not in forecast:

                print(
                    "❌ Forecast data not found"
                )

                continue

            # ======================================
            # RAIN ALERT
            # ======================================

            if rain_enabled:

                rain_found = False

                for item in forecast["list"]:

                    weather = item["weather"][0]["main"]

                    if weather in [
                        "Rain",
                        "Drizzle"
                    ]:

                        rain_found = True

                        rain_time = item["dt_txt"]

                        message = f"""
🌧️ RAIN ALERT

Hello {name},

Rain is expected in {city}.

Time:
{rain_time}

Weather:
{weather}

Temperature:
{item["main"]["temp"]}°C

Humidity:
{item["main"]["humidity"]}%

Please carry an umbrella ☔

Regards,
Rain Alert System
"""

                        send_alert(
                            user,
                            "rain",
                            "🌧️ Rain Alert",
                            message
                        )

                        break

                if not rain_found:

                    print(
                        f"☀ No rain expected in {city}"
                    )

            # ======================================
            # THUNDERSTORM ALERT
            # ======================================

            if thunderstorm_enabled:

                thunderstorm_found = False

                for item in forecast["list"]:

                    weather = item["weather"][0]["main"]

                    if weather == "Thunderstorm":

                        thunderstorm_found = True

                        storm_time = item["dt_txt"]

                        message = f"""
⛈️ THUNDERSTORM ALERT

Hello {name},

A thunderstorm is expected
in {city}.

Time:
{storm_time}

Please stay indoors and
avoid unnecessary travel.

Regards,
Rain Alert System
"""

                        send_alert(
                            user,
                            "thunderstorm",
                            "⛈️ Thunderstorm Alert",
                            message
                        )

                        break

                if not thunderstorm_found:

                    print(
                        f"⛅ No thunderstorm expected "
                        f"in {city}"
                    )

            # ======================================
            # TEMPERATURE ALERT
            # ======================================

            if temperature_enabled:

                for item in forecast["list"]:

                    temperature = item["main"]["temp"]

                    if temperature >= 40:

                        temp_time = item["dt_txt"]

                        message = f"""
🌡️ HIGH TEMPERATURE ALERT

Hello {name},

High temperature is expected
in {city}.

Temperature:
{temperature}°C

Time:
{temp_time}

Stay hydrated and avoid
unnecessary outdoor activity.

Regards,
Rain Alert System
"""

                        send_alert(
                            user,
                            "temperature",
                            "🌡️ High Temperature Alert",
                            message
                        )

                        break

            # ======================================
            # HUMIDITY ALERT
            # ======================================

            if humidity_enabled:

                for item in forecast["list"]:

                    humidity = item["main"]["humidity"]

                    if humidity >= 85:

                        humidity_time = item["dt_txt"]

                        message = f"""
💧 HIGH HUMIDITY ALERT

Hello {name},

High humidity is expected
in {city}.

Humidity:
{humidity}%

Time:
{humidity_time}

Stay hydrated and keep
yourself comfortable.

Regards,
Rain Alert System
"""

                        send_alert(
                            user,
                            "humidity",
                            "💧 High Humidity Alert",
                            message
                        )

                        break

            # ======================================
            # WIND ALERT
            # ======================================

            if wind_enabled:

                for item in forecast["list"]:

                    wind_speed = item["wind"]["speed"]

                    if wind_speed >= 15:

                        wind_kmh = wind_speed * 3.6

                        wind_time = item["dt_txt"]

                        message = f"""
💨 HIGH WIND ALERT

Hello {name},

Strong winds are expected
in {city}.

Wind Speed:
{wind_kmh:.1f} km/h

Time:
{wind_time}

Please be careful outdoors.

Regards,
Rain Alert System
"""

                        send_alert(
                            user,
                            "wind",
                            "💨 High Wind Alert",
                            message
                        )

                        break


              # ======================================
            # AIR QUALITY ALERT
            # ======================================

            if air_quality_enabled:

                print("🌍 Checking Air Quality...")

                coordinates = get_coordinates(city)

                if coordinates:

                    lat, lon = coordinates

                    air_data = get_air_quality(
                        lat,
                        lon
                    )

                    if (
                        air_data
                        and "list" in air_data
                        and len(air_data["list"]) > 0
                    ):

                        air_info = air_data["list"][0]

                        aqi = air_info["main"]["aqi"]

                        components = air_info["components"]

                        pm25 = components.get(
                            "pm2_5",
                            0
                        )

                        pm10 = components.get(
                            "pm10",
                            0
                        )

                        print(
                            f"🌍 AQI: {aqi}"
                        )

                        print(
                            f"PM2.5: {pm25}"
                        )

                        print(
                            f"PM10: {pm10}"
                        )

                        # ----------------------------------
                        # AQI 4 or 5 = ALERT
                        # ----------------------------------

                        if aqi >= 4:

                            if aqi == 4:

                                quality = "Poor"

                            else:

                                quality = "Very Poor"

                            message = f"""
🌍 AIR QUALITY ALERT

Hello {name},

Air quality in {city}
is {quality}.

AQI:
{aqi}

PM2.5:
{pm25} µg/m³

PM10:
{pm10} µg/m³

Please reduce prolonged
outdoor activity.

Regards,
Rain Alert System
"""

                            send_alert(
                                user,
                                "airQuality",
                                "🌍 Air Quality Alert",
                                message
                            )

                        else:

                            print(
                                f"✅ Air quality is acceptable "
                                f"in {city}"
                            )

                    else:

                        print(
                            "❌ Air Quality data not found"
                        )

                else:

                    print(
                        f"❌ Could not find coordinates "
                        f"for {city}"
                    )

        print("\n✅ Weather checking completed.")

    except json.JSONDecodeError:

        print(
            "❌ users.json contains invalid JSON."
        )

    except Exception as e:

        print(
            f"❌ Scheduler Error: {e}"
        )


# ==================================================
# OLD FUNCTION NAME
# ==================================================

def check_rain():

    check_weather()


# ==================================================
# START SCHEDULER
# ==================================================

if __name__ == "__main__":

    print("Rain Alert Scheduler Started")

    # Check immediately
    check_weather()

    # Check every hour
    scheduler.every(1).hours.do(
        check_weather
    )

    while True:

        scheduler.run_pending()

        time.sleep(60)