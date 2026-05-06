import webbrowser
from helpers import speak


def search_youtube(query):
    if not query or query == "None":
        speak("No search query provided.")
        return
    url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
    webbrowser.open(url)
    speak(f"Searching YouTube for {query}")
