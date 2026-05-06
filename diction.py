import json
import os
from difflib import get_close_matches
from helpers import speak


def get_definition(word):
    data_path = os.path.join(os.path.dirname(__file__), "dict_data.json")

    try:
        with open(data_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        # Fallback to free dictionary API
        _api_definition(word)
        return
    except Exception:
        speak("Dictionary data could not be loaded.")
        return

    word = word.lower()
    if word in data:
        definitions = data[word]
        if isinstance(definitions, list):
            speak(f"{word}: {definitions[0]}")
        else:
            speak(f"{word}: {definitions}")
    else:
        # Suggest close matches
        matches = get_close_matches(word, data.keys(), n=3, cutoff=0.6)
        if matches:
            speak(f"Did you mean: {', '.join(matches)}?")
        else:
            # Try online API
            _api_definition(word)


def _api_definition(word):
    try:
        import requests
        url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
        res = requests.get(url, timeout=5).json()
        if isinstance(res, list) and res:
            meanings = res[0].get("meanings", [])
            if meanings:
                defs = meanings[0].get("definitions", [])
                if defs:
                    speak(f"{word}: {defs[0].get('definition', 'No definition found.')}")
                    return
        speak(f"No definition found for '{word}'.")
    except Exception:
        speak(f"Could not look up '{word}' at this time.")
