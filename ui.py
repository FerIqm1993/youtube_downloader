import customtkinter as ctk
from tkinter import filedialog
import threading
import os
import downloader

# Set the appearance mode and default color theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class YtLogger:
    """Custom logger to capture yt-dlp output and send it to the UI text box"""
    def __init__(self, textbox):
        self.textbox = textbox

    def log(self, msg):
        # We must insert text in a thread-safe way, or at least let tkinter handle it.
        # CustomTkinter textbox insert works reasonably well from threads but better to use after() if crashes occur.
        self.textbox.insert(ctk.END, msg + "\n")
        self.textbox.see(ctk.END)

    def debug(self, msg):
        # yt-dlp uses debug for normal output
        self.log(msg)

    def warning(self, msg):
        self.log(f"WARNING: {msg}")

    def error(self, msg):
        self.log(f"ERROR: {msg}")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("YouTube Playlist Downloader")
        self.geometry("700x500")

        # Config grid layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(3, weight=1)

        # Title
        self.title_label = ctk.CTkLabel(self, text="YouTube Playlist Downloader", font=ctk.CTkFont(size=20, weight="bold"))
        self.title_label.grid(row=0, column=0, columnspan=3, padx=20, pady=(20, 10))

        # URL Input
        self.url_label = ctk.CTkLabel(self, text="Playlist URL:")
        self.url_label.grid(row=1, column=0, padx=20, pady=10, sticky="w")
        
        self.url_entry = ctk.CTkEntry(self, placeholder_text="https://www.youtube.com/playlist?list=...")
        self.url_entry.grid(row=1, column=1, columnspan=2, padx=(0, 20), pady=10, sticky="ew")

        # Directory Selection
        self.dir_label = ctk.CTkLabel(self, text="Destino:")
        self.dir_label.grid(row=2, column=0, padx=20, pady=10, sticky="w")

        self.default_dir = os.path.join(os.getcwd(), "downloads")
        self.dir_entry = ctk.CTkEntry(self, placeholder_text="Carpeta de descargas")
        self.dir_entry.insert(0, self.default_dir)
        self.dir_entry.grid(row=2, column=1, padx=(0, 10), pady=10, sticky="ew")

        self.dir_button = ctk.CTkButton(self, text="Seleccionar Carpeta", command=self.select_directory)
        self.dir_button.grid(row=2, column=2, padx=(0, 20), pady=10)

        # Output Log Textbox
        self.log_textbox = ctk.CTkTextbox(self, state="normal")
        self.log_textbox.grid(row=3, column=0, columnspan=3, padx=20, pady=10, sticky="nsew")

        # Download Button
        self.download_button = ctk.CTkButton(self, text="Descargar (MP4)", command=self.start_download, font=ctk.CTkFont(weight="bold"))
        self.download_button.grid(row=4, column=0, columnspan=3, padx=20, pady=(10, 20), sticky="ew")

    def select_directory(self):
        selected_dir = filedialog.askdirectory(initialdir=self.dir_entry.get())
        if selected_dir:
            self.dir_entry.delete(0, ctk.END)
            self.dir_entry.insert(0, selected_dir)

    def start_download(self):
        url = self.url_entry.get()
        if not url:
            self.log_textbox.insert(ctk.END, "ERROR: Por favor ingresa una URL válida.\n")
            return

        output_dir = self.dir_entry.get()
        
        # Disable button during download
        self.download_button.configure(state="disabled", text="Descargando...")
        self.log_textbox.insert(ctk.END, f"Iniciando descarga de: {url}\n")
        self.log_textbox.insert(ctk.END, f"Destino: {output_dir}\n")
        self.log_textbox.insert(ctk.END, "-"*50 + "\n")

        # Run download in a separate thread so UI doesn't freeze
        threading.Thread(target=self.download_thread, args=(url, output_dir), daemon=True).start()

    def download_thread(self, url, output_dir):
        logger = YtLogger(self.log_textbox)
        try:
            # We don't extract audio (extract_audio=False) so it downloads video as MP4
            downloader.download_playlist(url, output_dir, extract_audio=False, logger=logger)
            self.log_textbox.insert(ctk.END, "-"*50 + "\n")
            self.log_textbox.insert(ctk.END, "¡DESCARGA FINALIZADA CON ÉXITO!\n")
            self.log_textbox.see(ctk.END)
        except Exception as e:
            self.log_textbox.insert(ctk.END, f"\nERROR INESPERADO: {e}\n")
            self.log_textbox.see(ctk.END)
        finally:
            # Re-enable the button
            self.download_button.configure(state="normal", text="Descargar (MP4)")

if __name__ == "__main__":
    app = App()
    app.mainloop()
