import os
import datetime
import random
import json
import pyttsx3
import speech_recognition as sr
import requests
import psutil
import pyautogui
import pyjokes
import colorama
from colorama import Fore, Style

colorama.init()

# --- TTS Engine ---
engine = pyttsx3.init()
engine.setProperty("rate", 170)
voices = engine.getProperty("voices")
_voice_index = 0  # 0 = male, 1 = female (if available)
engine.setProperty("voice", voices[_voice_index].id)


def speak(text):
    print(f"{Fore.CYAN}[JARVIS]: {text}{Style.RESET_ALL}")
    engine.say(text)
    engine.runAndWait()


def toggle_voice(gender="female"):
    global _voice_index
    voices = engine.getProperty("voices")
    if gender == "female" and len(voices) > 1:
        _voice_index = 1
    else:
        _voice_index = 0
    engine.setProperty("voice", voices[_voice_index].id)
    speak(f"Voice changed to {'female' if _voice_index == 1 else 'male'}.")


def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print(f"{Fore.YELLOW}[Listening...]{Style.RESET_ALL}")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            return "None"

    try:
        print(f"{Fore.YELLOW}[Recognizing...]{Style.RESET_ALL}")
        query = r.recognize_google(audio, language="en-in")
        print(f"{Fore.GREEN}[You]: {query}{Style.RESET_ALL}")
        return query
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Could you repeat?")
        return "None"
    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return "None"
    except Exception:
        return "None"


def weather():
    try:
        # Get IP-based location
        ip_data = requests.get("https://ipinfo.io/json", timeout=5).json()
        city = ip_data.get("city", "")
        if not city:
            speak("Could not determine your location for weather.")
            return

        # Open-Meteo free API (no key required)
        loc = ip_data.get("loc", "0,0").split(",")
        lat, lon = loc[0], loc[1]
        url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}"
            f"&current_weather=true&hourly=relativehumidity_2m,windspeed_10m"
        )
        res = requests.get(url, timeout=5).json()
        cw = res.get("current_weather", {})
        temp = cw.get("temperature", "N/A")
        wind = cw.get("windspeed", "N/A")
        speak(f"Current weather in {city}: Temperature is {temp} degrees Celsius, wind speed is {wind} km/h.")
    except Exception as e:
        speak("Sorry, I couldn't fetch the weather right now.")


def cpu_info():
    try:
        cpu = psutil.cpu_percent(interval=1)
        battery = psutil.sensors_battery()
        speak(f"CPU usage is at {cpu} percent.")
        if battery:
            percent = battery.percent
            plugged = "plugged in" if battery.power_plugged else "not plugged in"
            speak(f"Battery is at {percent} percent and is {plugged}.")
        else:
            speak("Battery information is not available.")
    except Exception:
        speak("Could not retrieve system information.")


def take_screenshot():
    try:
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        path = os.path.join(os.path.expanduser("~"), "Pictures", filename)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        pyautogui.screenshot(path)
        speak(f"Screenshot saved as {filename} in your Pictures folder.")
    except Exception:
        speak("Failed to take a screenshot.")


def tell_joke():
    try:
        joke = pyjokes.get_joke()
        speak(joke)
    except Exception:
        speak("I couldn't think of a joke right now.")


def translate_word(word):
    data_path = os.path.join(os.path.dirname(__file__), "data.json")
    try:
        with open(data_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        translation = data.get(word.lower())
        if translation:
            speak(f"Translation of {word}: {translation}")
        else:
            speak(f"Sorry, I don't have a translation for '{word}'.")
    except FileNotFoundError:
        speak("Translation data file not found.")
    except Exception:
        speak("Translation lookup failed.")
