import threading
import schedule
import time

from scheduler import check_weather


def run_scheduler():

    print("🌦 Rain Alert Scheduler Started")

    # run once immediately
    check_weather()


    # check every 1 hour
    schedule.every(1).hours.do(
        check_weather
    )


    while True:

        schedule.run_pending()

        time.sleep(60)



def start_scheduler():

    thread = threading.Thread(
        target=run_scheduler,
        daemon=True
    )

    thread.start()