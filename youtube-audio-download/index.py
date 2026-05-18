import yt_dlp

url = "https://www.youtube.com/watch?v=GH2ZsLlziIE"

opciones = {
    "format": "bestaudio/best",
    "outtmpl": "%(title)s.%(ext)s",
    "js_runtimes": {"deno": {}},
    "remote_components": {"ejs": "github"},
    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "mp3",
        "preferredquality": "192",
    }],
}

with yt_dlp.YoutubeDL(opciones) as ydl:
    ydl.download([url])