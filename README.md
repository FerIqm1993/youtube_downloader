# YouTube Playlist Downloader

A simple Python application to download YouTube playlists using `yt-dlp`. It includes both a command-line interface and a web interface built with Streamlit.

## Setup

1. **Install Python:** Ensure you have Python installed on your system.
2. **Install FFmpeg (Recommended):** To ensure best quality and formats, install `ffmpeg`. Streamlit Cloud automatically handles this if you deploy it there (using `packages.txt`). Locally, you can install it via a package manager (e.g., `winget install ffmpeg` on Windows).
3. **Install Dependencies:**
   Open a terminal in this folder and install the required library:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Option 1: Web Interface (Streamlit)
You can run the interactive web interface locally or deploy it to Streamlit Community Cloud.

To run it locally:
```bash
streamlit run app.py
```
This will open a browser window where you can input the playlist URL, select format, and download a ZIP file.

### Option 2: Command Line Interface (CLI)
Open a terminal or command prompt in this directory and run the script:

```bash
python downloader.py "URL_OF_PLAYLIST"
```

#### CLI Options
- `-o` or `--output`: Specify a different folder to save the downloads.
- `-a` or `--audio`: Download only the audio (in MP3 format). Requires `ffmpeg`.

#### CLI Examples

**Download full videos (default):**
```bash
python downloader.py "https://www.youtube.com/playlist?list=PLxyz..."
```

**Download only audio (MP3):**
```bash
python downloader.py "https://www.youtube.com/playlist?list=PLxyz..." -a
```
