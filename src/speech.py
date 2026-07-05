# two main purposes of this file is to convert text to speech and speech to text

import pyttsx3
import speech_recognition as sr
from config import SPEECH_RATE, SPEECH_LANGUAGE
import time 

def speak(text, stop_flag=None):  
    print(f"Oria: {text}")
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    if len(voices) > 1:
        engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', SPEECH_RATE)
    engine.setProperty('volume', 1.0)
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    time.sleep(0.5)  

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio, language=SPEECH_LANGUAGE)
            print(f"You said: {text}")
            return text.lower()
        except :
            print("Sorry, I didn't catch that.")
            return ""