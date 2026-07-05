# this file is part of the program that handles the application skills for the assistant
import webbrowser  # For opening web pages
import subprocess  # for opening applications 

WEBSITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "github": "https://www.github.com",
    "linkedin": "https://www.linkedin.com",
    "leetcode": "https://www.leetcode.com"
}

APPS = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "file explorer": "explorer.exe",
    "camera": "camera.exe",
    "word": "winword.exe"
}

def open_website(command):
    for name, url in WEBSITES.items():
        if name in command:
            webbrowser.open(url)
            return f"Opening {name}"
    return ""

def open_application(command):
    for name, app in APPS.items():
        if name in command:
            subprocess.Popen(app)
            return f"Opening {name}"
    return ""