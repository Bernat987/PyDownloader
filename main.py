
import customtkinter as ctk
from downloader import descargar
import threading
import os
from pathlib import Path
import subprocess
from tkinter import filedialog


# CONFIGURACIÓN
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

CARPETA_DESCARGAS = Path(__file__).resolve().parent / "downloads"
CARPETA_DESCARGAS.mkdir(exist_ok=True)
carpeta_destino = CARPETA_DESCARGAS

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

    video_button.configure(state="disabled")
    audio_button.configure(state="disabled")

    progress_bar.set(0)

    def trabajo():
        try:
            descargar(
                url,
                tipo,
                str(carpeta_destino),
                progreso=lambda porcentaje: app.after(
                    0,
                    lambda: progress_bar.set(porcentaje)
                )
            )

            app.after(
                0,
                lambda: finalizar_descarga("¡Descarga completada!")
            )

        except Exception as error:
            print("Error:", error)

            app.after(
                0,
                lambda: finalizar_descarga(
                    "No se pudo completar la descarga."
                )
            )

    hilo = threading.Thread(
        target=trabajo,
        daemon=True
    )

    hilo.start()

def finalizar_descarga(mensaje):
    status_label.configure(text=mensaje)

    video_button.configure(state="normal")
    audio_button.configure(state="normal")

    progress_bar.set(1 if mensaje == "¡Descarga completada!" else 0)

    actualizar_descargas()

def abrir_archivo(ruta):
    subprocess.Popen(["open", str(ruta)])


def actualizar_descargas():
    # Borrar los elementos anteriores de la lista
    for widget in descargas_frame.winfo_children():
        widget.destroy()

    # Buscar los archivos descargados
    archivos = sorted(
        [
            f for f in carpeta_destino.iterdir()
            if f.is_file() and not f.name.startswith(".")
        ],
        key=lambda f: f.stat().st_mtime,
        reverse=True
    )

    # Si no hay archivos, mostrar un mensaje
    if not archivos:
        etiqueta = ctk.CTkLabel(
            descargas_frame,
            text="Todavía no tienes descargas."
        )
        etiqueta.pack(pady=15)
        return

    # Crear una fila para cada archivo
    for archivo in archivos:
        fila = ctk.CTkFrame(descargas_frame)
        fila.pack(fill="x", padx=5, pady=4)

        nombre_mostrar = archivo.name

        if len(nombre_mostrar) > 40:
            nombre_mostrar = nombre_mostrar[:37] + "..."

        nombre = ctk.CTkLabel(
            fila,
            text=nombre_mostrar,
            anchor="w",
            width=300
        )
        nombre.pack(side="left", padx=10, pady=8, fill="x", expand=True)

        boton = ctk.CTkButton(
            fila,
            text="Abrir",
            width=80,
            command=lambda ruta=archivo: abrir_archivo(ruta)
        )
        boton.pack(side="right", padx=10, pady=5)

def elegir_carpeta():
    global carpeta_destino

    carpeta = filedialog.askdirectory(
        title="Elige dónde guardar tus descargas",
        initialdir=str(carpeta_destino)
    )

    if carpeta:
        carpeta_destino = Path(carpeta)
        carpeta_label.configure(
            text=f"Carpeta: {carpeta_destino}"
        )
        actualizar_descargas()


# VENTANA PRINCIPAL
app = ctk.CTk()

app.title("PyDownloader")
app.geometry("600x750")
app.resizable(False, False)


# TÍTULO
title = ctk.CTkLabel(
    app,
    text="PyDownloader",
    font=("Arial", 28, "bold")
)
title.pack(pady=15)


# DESCRIPCIÓN
description = ctk.CTkLabel(
    app,
    text="Descarga vídeos y música fácilmente",
    font=("Arial", 14)
)
description.pack(pady=5)


# CAMPO URL
url_entry = ctk.CTkEntry(
    app,
    width=400,
    height=40,
    placeholder_text="Pega aquí el enlace..."
)
url_entry.pack(pady=10)


# BOTÓN VÍDEO
video_button = ctk.CTkButton(
    app,
    text="Descargar vídeo",
    width=200,
    height=40,
    command=descargar_video
)
video_button.pack(pady=6)


# BOTÓN MÚSICA
audio_button = ctk.CTkButton(
    app,
    text="Descargar música",
    width=200,
    height=40,
    command=descargar_musica
)
audio_button.pack(pady=6)


# MENSAJE DE ESTADO
status_label = ctk.CTkLabel(
    app,
    text="Esperando una acción...",
    font=("Arial", 12)
)
status_label.pack(pady=8)

progress_bar = ctk.CTkProgressBar(
    app,
    width=400
)
progress_bar.pack(pady=10)

progress_bar.set(0)

# CARPETA DE DESTINO

carpeta_boton = ctk.CTkButton(
    app,
    text="Elegir carpeta de destino",
    command=elegir_carpeta,
    width=220
)
carpeta_boton.pack(pady=5)

carpeta_label = ctk.CTkLabel(
    app,
    text=f"Carpeta: {carpeta_destino}",
    font=("Arial", 10),
    wraplength=520
)
carpeta_label.pack(pady=3)



# SECCIÓN MIS DESCARGAS

downloads_title = ctk.CTkLabel(
    app,
    text="Mis descargas",
    font=("Arial", 18, "bold")
)
downloads_title.pack(pady=(15, 5))

descargas_frame = ctk.CTkScrollableFrame(
    app,
    width=500,
    height=140
)
descargas_frame.pack(padx=30, pady=5, fill="x")

# Mostrar los archivos que ya existen
actualizar_descargas()



# INICIAR APLICACIÓN
app.mainloop()
