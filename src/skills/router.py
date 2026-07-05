from src.skills.application import open_website, open_application
from src.skills.search import search_google
from src.skills.time import get_time, get_date
from src.skills.system import get_battery, get_system_info

def route_command(command):
    command = command.lower().strip()
    
    # search check - PEHLE
    if "search" in command or "find" in command:
        return search_google(command)
    
    # time check
    if "what time" in command:
        return get_time()
    
    # date check
    if "what date" in command or "what day" in command or "today's date" in command:
        return get_date()
    
    # application check
    if "open" in command:
        result = open_website(command)
        if result:
            return result
        return open_application(command)

    # battery check
    if "battery" in command:
        return get_battery()

    # system info check
    if "system" in command or "cpu" in command:
        return get_system_info()

    return None