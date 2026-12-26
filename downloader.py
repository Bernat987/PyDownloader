from pathlib import Path
import yt_dlp
import certifi


def descargar(url, tipo, carpeta):

    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    opciones = {
        "outtmpl": str(carpeta / "%(title)s [%(id)s].%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "ca_certs": certifi.where(),
    }

    if tipo == "video":

        opciones["format"] = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"
        opciones["merge_output_format"] = "mp4"

    elif tipo == "musica":

        opciones["format"] = "bestaudio/best"

        opciones["postprocessors"] = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }]

    with yt_dlp.YoutubeDL(opciones) as ydl:
        ydl.download([url])
