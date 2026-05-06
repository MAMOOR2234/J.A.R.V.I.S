import os
import webbrowser
from helpers import speak

try:
    import yt_dlp as ytdlp
    YTDLP_AVAILABLE = True
except ImportError:
    YTDLP_AVAILABLE = False


def download_youtube(query):
    if not query or query == "None":
        speak("No video specified.")
        return

    if not YTDLP_AVAILABLE:
        speak("YouTube downloader is not installed. Opening YouTube search instead.")
        webbrowser.open(f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}")
        return

    try:
        download_path = os.path.join(os.path.expanduser("~"), "Downloads", "JARVIS_Downloads")
        os.makedirs(download_path, exist_ok=True)

        search_url = f"ytsearch1:{query}"
        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": os.path.join(download_path, "%(title)s.%(ext)s"),
            "quiet": True,
            "noplaylist": True,
        }

        speak(f"Downloading '{query}' from YouTube. This may take a moment.")
        with ytdlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(search_url, download=True)
            if "entries" in info:
                info = info["entries"][0]
            title = info.get("title", "video")
        speak(f"Download complete: {title}")
    except Exception as e:
        speak(f"Download failed: {str(e)}")
