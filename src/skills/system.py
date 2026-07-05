# this will give information about the system and battery status
import psutil


def get_battery():
    battery = psutil.sensors_battery()
    percent = int(battery.percent)
    return f"Battery is at {percent} percent"

def get_system_info():
    cpu_percent = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    memory_percent = memory.percent
    return f"CPU usage is at {cpu_percent} percent and memory usage is at {memory_percent} percent"