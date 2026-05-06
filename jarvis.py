import os
import sys
import time
import datetime
import webbrowser
import smtplib
import random

try:
    import cv2
    OPENCV_AVAILABLE = True
except ImportError:
    OPENCV_AVAILABLE = False

import colorama
from colorama import Fore, Style

from helpers import speak, takeCommand, weather, cpu_info, take_screenshot, tell_joke, translate_word, toggle_voice
from news import get_news
from youtube import search_youtube
from youtube_downloader import download_youtube
from diction import get_definition

colorama.init()

BANNER = f"""
{Fore.BLUE}
  ╔══════════════════════════════════════════════════╗
  ║         J . A . R . V . I . S   v 2 . 0         ║
  ║   Just A Rather Very Intelligent System          ║
  ║               Powered by Python                  ║
  ╚══════════════════════════════════════════════════╝
{Style.RESET_ALL}"""


class Jarvis:
    def __init__(self):
        self.user_name = "Sir"
        self.todo_file = os.path.join(os.path.dirname(__file__), "data.txt")
        self.authenticated = False

    # ──────────────────────────────────────────────
    # Authentication
    # ──────────────────────────────────────────────

    def authenticate_face(self):
        if not OPENCV_AVAILABLE:
            print(f"{Fore.YELLOW}[JARVIS] OpenCV not available – skipping face auth.{Style.RESET_ALL}")
            self.authenticated = True
            return True

        trainer_path = os.path.join(os.path.dirname(__file__), "Face recognition", "trainer", "trainer.yml")
        cascade_path = os.path.join(os.path.dirname(__file__), "Face recognition", "haarcascade_frontalface_default.xml")

        if not os.path.exists(trainer_path):
            print(f"{Fore.YELLOW}[JARVIS] No trained model – skipping face auth.{Style.RESET_ALL}")
            self.authenticated = True
            return True

        try:
            recognizer = cv2.face.LBPHFaceRecognizer_create()
            recognizer.read(trainer_path)
            face_cascade = cv2.CascadeClassifier(cascade_path)
        except Exception:
            self.authenticated = True
            return True

        cap = cv2.VideoCapture(0)
        speak("Initiating facial recognition. Please look at the camera.")

        authenticated = False
        for _ in range(60):
            ret, frame = cap.read()
            if not ret:
                break
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            for (x, y, w, h) in faces:
                id_, confidence = recognizer.predict(gray[y:y + h, x:x + w])
                color = (0, 255, 0) if confidence < 50 else (0, 0, 255)
                label = "Authenticated" if confidence < 50 else "Unknown"
                cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
                cv2.putText(frame, label, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
                if confidence < 50:
                    authenticated = True
            cv2.imshow("JARVIS – Authentication", frame)
            if cv2.waitKey(1) == 27 or authenticated:
                break

        cap.release()
        cv2.destroyAllWindows()

        if authenticated:
            speak(f"Identity confirmed. Welcome back, {self.user_name}!")
            self.authenticated = True
            return True
        else:
            speak("Authentication failed. Access denied.")
            return False

    # ──────────────────────────────────────────────
    # Greeting
    # ──────────────────────────────────────────────

    def greet(self):
        hour = datetime.datetime.now().hour
        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"
        speak(f"{greeting}, {self.user_name}! I am J.A.R.V.I.S. How can I assist you today?")

    # ──────────────────────────────────────────────
    # To-Do helpers
    # ──────────────────────────────────────────────

    def _read_todos(self):
        if not os.path.exists(self.todo_file):
            speak("Your to-do list is empty.")
            return
        with open(self.todo_file, "r") as f:
            todos = [l.strip() for l in f.readlines() if l.strip()]
        if not todos:
            speak("Your to-do list is empty.")
        else:
            speak(f"You have {len(todos)} items on your to-do list.")
            for i, task in enumerate(todos, 1):
                speak(f"Item {i}: {task}")

    def _add_todo(self, task):
        with open(self.todo_file, "a") as f:
            f.write(task.strip() + "\n")
        speak(f"Added '{task}' to your to-do list.")

    # ──────────────────────────────────────────────
    # Email
    # ──────────────────────────────────────────────

    def _send_email(self, to_email, subject, message):
        # Set JARVIS_EMAIL and JARVIS_EMAIL_PASS environment variables,
        # or replace the strings below with your Gmail address + App Password.
        gmail_user = os.environ.get("JARVIS_EMAIL", "your_email@gmail.com")
        gmail_pass = os.environ.get("JARVIS_EMAIL_PASS", "your_app_password")

        if "your_email" in gmail_user:
            speak("Email credentials are not configured. Please set the JARVIS_EMAIL and JARVIS_EMAIL_PASS environment variables.")
            return
        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(gmail_user, gmail_pass)
            server.sendmail(gmail_user, to_email, f"Subject: {subject}\n\n{message}")
            server.close()
            speak("Email sent successfully!")
        except Exception as e:
            speak(f"Failed to send email. Error: {e}")

    # ──────────────────────────────────────────────
    # Command dispatcher
    # ──────────────────────────────────────────────

    def execute_query(self, query):
        q = query.lower().strip()

        # ── Time & Date ──
        if "time" in q and "what" in q or q == "time":
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The current time is {now}")

        elif "date" in q:
            today = datetime.datetime.now().strftime("%A, %B %d, %Y")
            speak(f"Today is {today}")

        # ── Wikipedia ──
        elif any(kw in q for kw in ("wikipedia", "who is", "what is", "tell me about")):
            import wikipedia
            term = (q.replace("wikipedia", "").replace("who is", "")
                     .replace("what is", "").replace("tell me about", "").strip())
            if not term:
                speak("What would you like to know about?")
                term = takeCommand()
            try:
                speak(f"Searching Wikipedia for {term}")
                result = wikipedia.summary(term, sentences=3)
                speak(result)
            except wikipedia.exceptions.DisambiguationError as e:
                speak(f"There are multiple results. Try being more specific: {e.options[:3]}")
            except Exception:
                speak("Sorry, I couldn't find that on Wikipedia.")

        # ── Weather ──
        elif "weather" in q:
            weather()

        # ── News ──
        elif "news" in q:
            get_news()

        # ── YouTube download ──
        elif "download" in q and "youtube" in q:
            speak("What video would you like to download?")
            video_query = takeCommand()
            download_youtube(video_query)

        # ── YouTube search / play ──
        elif "youtube" in q or ("play" in q and "music" not in q):
            term = (q.replace("youtube", "").replace("search", "")
                     .replace("play", "").replace("on", "").strip())
            if not term:
                speak("What should I search on YouTube?")
                term = takeCommand()
            search_youtube(term)

        # ── Local music ──
        elif "music" in q or "play music" in q or "play song" in q:
            music_dir = os.path.expanduser("~/Music")
            songs = [f for f in os.listdir(music_dir) if f.lower().endswith((".mp3", ".wav", ".flac", ".m4a"))] if os.path.exists(music_dir) else []
            if songs:
                song = random.choice(songs)
                os.startfile(os.path.join(music_dir, song))
                speak(f"Playing {song}")
            else:
                speak("No music files found in your Music folder.")

        # ── Maps ──
        elif any(kw in q for kw in ("map", "navigate to", "directions to", "location of")):
            place = (q.replace("map", "").replace("navigate to", "")
                      .replace("directions to", "").replace("location of", "").strip())
            if not place:
                speak("Where would you like to navigate?")
                place = takeCommand()
            webbrowser.open(f"https://www.google.com/maps/search/{place.replace(' ', '+')}")
            speak(f"Opening Google Maps for {place}")

        # ── Open website ──
        elif q.startswith("open "):
            site = q[5:].strip()
            if site:
                if "." not in site:
                    site += ".com"
                if not site.startswith("http"):
                    site = "https://" + site
                webbrowser.open(site)
                speak(f"Opening {site}")

        # ── Screenshot ──
        elif "screenshot" in q:
            take_screenshot()

        # ── Joke ──
        elif "joke" in q:
            tell_joke()

        # ── System info ──
        elif any(kw in q for kw in ("cpu", "battery", "system info", "processor")):
            cpu_info()

        # ── Dictionary ──
        elif any(kw in q for kw in ("define", "definition", "meaning of", "what does")):
            word = (q.replace("define", "").replace("definition of", "")
                     .replace("meaning of", "").replace("what does", "")
                     .replace("mean", "").strip())
            if not word:
                speak("Which word would you like me to define?")
                word = takeCommand()
            get_definition(word)

        # ── To-Do list ──
        elif any(kw in q for kw in ("to do", "todo", "task list", "my tasks", "add task")):
            if any(kw in q for kw in ("add", "new", "create", "remember")):
                task = q
                for kw in ("add task", "add to do", "add todo", "add", "new task", "create task", "remember to"):
                    task = task.replace(kw, "").strip()
                if not task:
                    speak("What task would you like to add?")
                    task = takeCommand()
                self._add_todo(task)
            else:
                self._read_todos()

        # ── Email ──
        elif any(kw in q for kw in ("send email", "send mail", "email")):
            speak("Who should I send the email to?")
            recipient = takeCommand()
            speak("What is the subject?")
            subject = takeCommand()
            speak("What should the email say?")
            message = takeCommand()
            self._send_email(recipient, subject, message)

        # ── Translate ──
        elif "translate" in q:
            word = q.replace("translate", "").strip()
            if not word:
                speak("What word would you like to translate?")
                word = takeCommand()
            translate_word(word)

        # ── Amazon search ──
        elif "amazon" in q:
            term = q.replace("amazon", "").replace("search", "").strip()
            url = f"https://www.amazon.com/s?k={term.replace(' ', '+')}" if term else "https://www.amazon.com"
            webbrowser.open(url)
            speak(f"Opening Amazon{f' search for {term}' if term else ''}")

        # ── Google search ──
        elif any(kw in q for kw in ("search", "google", "look up")):
            term = (q.replace("search for", "").replace("search", "")
                     .replace("google", "").replace("look up", "").strip())
            if term:
                webbrowser.open(f"https://www.google.com/search?q={term.replace(' ', '+')}")
                speak(f"Searching Google for {term}")
            else:
                webbrowser.open("https://www.google.com")
                speak("Opening Google")

        # ── Voice change ──
        elif "voice" in q:
            gender = "female" if "female" in q else "male"
            toggle_voice(gender)

        # ── Help ──
        elif any(kw in q for kw in ("help", "what can you do", "capabilities")):
            speak("Here is what I can do:")
            caps = [
                "Tell you the current time and date",
                "Search Wikipedia for information",
                "Get the current weather",
                "Read top news headlines",
                "Search YouTube videos",
                "Download YouTube videos",
                "Play local music",
                "Open websites by name",
                "Navigate using Google Maps",
                "Take a screenshot",
                "Tell you a joke",
                "Report CPU and battery status",
                "Look up word definitions",
                "Manage your to-do list",
                "Send emails",
                "Translate words",
                "Search Google or Amazon",
            ]
            for cap in caps:
                speak(cap)

        # ── Exit ──
        elif any(kw in q for kw in ("quit", "exit", "bye", "shutdown", "goodbye", "shut down")):
            speak(f"Goodbye, {self.user_name}! Have a great day!")
            sys.exit(0)

        else:
            speak("I'm not sure how to help with that. Say 'help' to hear what I can do.")

    # ──────────────────────────────────────────────
    # Main loop
    # ──────────────────────────────────────────────

    def run(self):
        print(BANNER)

        if not self.authenticate_face():
            sys.exit(1)

        self.greet()

        while True:
            try:
                query = takeCommand()
                if query and query != "None":
                    self.execute_query(query)
            except KeyboardInterrupt:
                speak(f"Goodbye, {self.user_name}!")
                sys.exit(0)
            except Exception as e:
                print(f"{Fore.RED}[Error]: {e}{Style.RESET_ALL}")


if __name__ == "__main__":
    jarvis = Jarvis()
    jarvis.run()
