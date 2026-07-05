# this file gives the current time and date
from datetime import datetime

def get_time():
    now = datetime.now()
    time_str = now.strftime("%I:%M %p")
    return f"The current time is {time_str}"
    

def get_date():
    now = datetime.now()
    date_str = now.strftime("%A, %B %d, %Y")
    return f"Today's date is {date_str}"