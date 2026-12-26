
from pathlib import Path
import yt_dlp
import certifi


def descargar(url, tipo, carpeta, progreso=None):

    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)

    # Función que recibe información del progreso
    def informar_progreso(datos):

        if datos["status"] == "downloading":

            descargado = datos.get("downloaded_bytes", 0)

            total = (
                datos.get("total_bytes")
                or datos.get("total_bytes_estimate")
            )

            if total:
                porcentaje = descargado / total

                if progreso:
                    progreso(porcentaje)

        elif datos["status"] == "finished":

            if progreso:
                progreso(1.0)

    opciones = {
        "outtmpl": str(carpeta / "%(title)s [%(id)s].%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "ca_certs": certifi.where(),
        "progress_hooks": [informar_progreso],
        "retries": 5,
        "fragment_retries": 5,
        "extractor_retries": 3,
        "retry_sleep": {
            "http": "linear=1::2",
            "fragment": "linear=1::2",
        },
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
