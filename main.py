
import customtkinter as ctk
from downloader import descargar
import threading


# CONFIGURACIÓN
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


# FUNCIONES


def descargar_video():
    url = url_entry.get().strip()

    if not url:
        status_label.configure(text="Introduce un enlace primero.")
        return

    status_label.configure(text="Descargando vídeo...")
    iniciar_descarga(url, "video")


def descargar_musica():
    url = url_entry.get().strip()

    if not url:
        status_label.configure(text="Introduce un enlace primero.")
        return

    status_label.configure(text="Descargando música...")
    iniciar_descarga(url, "musica")



def iniciar_descarga(url, tipo):

    def trabajo():
        try:
            descargar(url, tipo, "downloads")

            app.after(
                0,
                lambda: status_label.configure(
                    text="¡Descarga completada!"
                )
            )

        except Exception as error:
            print("Error:", error)

            app.after(
                0,
                lambda: status_label.configure(
                    text="No se pudo completar la descarga."
                )
            )

    hilo = threading.Thread(
        target=trabajo,
        daemon=True
    )

    hilo.start()


# VENTANA PRINCIPAL
app = ctk.CTk()

app.title("PyDownloader")
app.geometry("600x500")
app.resizable(False, False)


# TÍTULO
title = ctk.CTkLabel(
    app,
    text="PyDownloader",
    font=("Arial", 28, "bold")
)
title.pack(pady=30)


# DESCRIPCIÓN
description = ctk.CTkLabel(
    app,
    text="Descarga vídeos y música fácilmente",
    font=("Arial", 14)
)
description.pack(pady=10)


# CAMPO URL
url_entry = ctk.CTkEntry(
    app,
    width=400,
    height=40,
    placeholder_text="Pega aquí el enlace..."
)
url_entry.pack(pady=20)


# BOTÓN VÍDEO
video_button = ctk.CTkButton(
    app,
    text="Descargar vídeo",
    width=200,
    height=40,
    command=descargar_video
)
video_button.pack(pady=10)


# BOTÓN MÚSICA
audio_button = ctk.CTkButton(
    app,
    text="Descargar música",
    width=200,
    height=40,
    command=descargar_musica
)
audio_button.pack(pady=10)


# MENSAJE DE ESTADO
status_label = ctk.CTkLabel(
    app,
    text="Esperando una acción...",
    font=("Arial", 12)
)
status_label.pack(pady=20)


# INICIAR APLICACIÓN
app.mainloop()
