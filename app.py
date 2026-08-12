import streamlit as st
import os
import shutil
import tempfile
from downloader import download_playlist

st.set_page_config(page_title="YouTube Playlist Downloader", page_icon="📹")

class StreamlitLogger:
    def __init__(self, output_container):
        self.output_container = output_container
        self.logs = []
        
    def _add_log(self, msg):
        self.logs.append(msg)
        # Mostrar solo las últimas 20 líneas para no saturar la interfaz
        display_text = "\n".join(self.logs[-20:])
        self.output_container.code(display_text, language='text')

    def debug(self, msg):
        self._add_log(msg)
        
    def warning(self, msg):
        self._add_log(f"WARNING: {msg}")
        
    def error(self, msg):
        self._add_log(f"ERROR: {msg}")

st.title("YouTube Playlist Downloader 📹")
st.markdown("Descarga listas de reproducción completas de YouTube de manera sencilla. Perfecto para desplegar en Streamlit Cloud.")

url = st.text_input("Ingresa la URL de la lista de reproducción:", placeholder="https://www.youtube.com/playlist?list=...")
formato_descarga = st.radio("Selecciona el formato de descarga:", ["Video (MP4)", "Solo Audio (MP3)"], horizontal=True)
audio_only = formato_descarga == "Solo Audio (MP3)"

if st.button("Procesar y Descargar"):
    if not url:
        st.error("Por favor, ingresa una URL válida.")
    else:
        # Creamos un directorio temporal para no guardar archivos permanentes en el servidor
        temp_dir = tempfile.mkdtemp()
        output_dir = os.path.join(temp_dir, "downloads")
        os.makedirs(output_dir, exist_ok=True)
        
        st.info("La descarga ha comenzado. Esto puede tardar varios minutos dependiendo del tamaño de la lista de reproducción.")
        
        log_container = st.empty()
        logger = StreamlitLogger(log_container)
        
        try:
            with st.spinner("Descargando... (Observa los logs abajo)"):
                download_playlist(url, output_dir, extract_audio=audio_only, logger=logger)
            
            st.success("¡Descarga completada! Preparando el archivo ZIP para descargarlo a tu computadora...")
            
            # Comprimimos la carpeta de descargas en un ZIP
            zip_path = os.path.join(temp_dir, "playlist_completa")
            shutil.make_archive(zip_path, 'zip', output_dir)
            
            with open(f"{zip_path}.zip", "rb") as f:
                st.download_button(
                    label="⬇️ Descargar Archivo ZIP",
                    data=f,
                    file_name="playlist_youtube.zip",
                    mime="application/zip",
                    type="primary"
                )
                
        except Exception as e:
            st.error(f"Ocurrió un error inesperado: {e}")
