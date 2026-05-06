# J.A.R.V.I.S — Just A Rather Very Intelligent System

A Python-based voice-activated personal assistant inspired by Iron Man's AI. Authenticate with your face, then control your computer hands-free using natural voice commands.

---

## Features

| Feature | Voice Command Example |
|---|---|
| **Face Recognition Auth** | *(automatic on startup)* |
| **Wikipedia Search** | "Who is Nikola Tesla" |
| **Weather Report** | "Weather" |
| **Top News Headlines** | "News" |
| **YouTube Search** | "Search YouTube for lo-fi music" |
| **YouTube Download** | "Download YouTube video" |
| **Local Music Playback** | "Play music" |
| **Open Websites** | "Open github.com" |
| **Google Maps Navigation** | "Navigate to Eiffel Tower" |
| **Take Screenshot** | "Take a screenshot" |
| **Tell a Joke** | "Tell me a joke" |
| **CPU & Battery Info** | "CPU" / "Battery" |
| **Dictionary Lookup** | "Define serendipity" |
| **To-Do List** | "Add task buy groceries" / "Read my tasks" |
| **Send Email** | "Send email" |
| **Word Translation** | "Translate hello" |
| **Google / Amazon Search** | "Search for Python tutorials" |
| **Voice Gender Toggle** | "Change voice to female" |

---

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/J.A.R.V.I.S.git
cd J.A.R.V.I.S
```

### 2. Install dependencies (requires Python 3.10)
```bash
py -3.10 -m pip install -r requirements.txt
py -3.10 -m pip install pyaudio opencv-python opencv-contrib-python
```

> **Windows note:** If PyAudio fails to install, download the matching `.whl` from [Gohlke's page](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio) and install it manually.

---

## Setup Face Recognition (Optional)

Face authentication is optional — JARVIS runs without it. To enable it:

**Step 1 — Capture face samples** (opens your webcam, collects 50 images):
```bash
py -3.10 "Face recognition\sample_generator.py"
```

**Step 2 — Train the model:**
```bash
py -3.10 "Face recognition\model_trainer.py"
```

**Step 3 — Test recognition:**
```bash
py -3.10 "Face recognition\face_recognition.py"
```

---

## Running JARVIS

```bash
py -3.10 jarvis.py
```

Or double-click **`run.bat`**.

---

## Configuration

### Email (optional)
Set environment variables to enable the email feature:
```bash
set JARVIS_EMAIL=your_email@gmail.com
set JARVIS_EMAIL_PASS=your_gmail_app_password
```
> Use a [Gmail App Password](https://support.google.com/accounts/answer/185833), not your regular password.

### News API (optional)
Replace `YOUR_NEWSAPI_KEY_HERE` in `news.py` with a free key from [newsapi.org](https://newsapi.org).  
Without a key, JARVIS falls back to BBC RSS headlines automatically.

---

## Project Structure

```
J.A.R.V.I.S/
├── jarvis.py                          # Main entry point
├── helpers.py                         # speak(), listen, weather, CPU, screenshot, jokes
├── news.py                            # News headlines
├── youtube.py                         # YouTube search
├── youtube_downloader.py              # YouTube video downloader
├── diction.py                         # Dictionary lookup
├── data.json                          # Word translation data
├── requirements.txt                   # Python dependencies
├── run.bat                            # One-click launcher (Windows)
├── setup.bat                          # Dependency installer (Windows)
└── Face recognition/
    ├── sample_generator.py            # Capture face images
    ├── model_trainer.py               # Train LBPH model
    ├── face_recognition.py            # Test face recognition
    └── haarcascade_frontalface_default.xml
```

---

## Requirements

- Python 3.10+
- Microphone
- Webcam *(for face recognition)*
- Windows 10/11

---

## License

MIT License — free to use, modify, and distribute.
