
from datetime import datetime


def get_current_datetime():

    current_time = datetime.now()

    return {
        "date": current_time.strftime("%Y-%m-%d"),
        "time": current_time.strftime("%H:%M:%S"),
        "day": current_time.strftime("%A")
    }
