import argparse
import os
import yt_dlp
import sys

def download_playlist(url: str, output_path: str = "downloads", extract_audio: bool = False, logger=None):
    """
    Download a YouTube playlist using yt-dlp.
    """
    # Create output directory if it doesn't exist
    if not os.path.exists(output_path):
        os.makedirs(output_path)
        print(f"Created directory: {output_path}")

    # yt-dlp options
    ydl_opts = {
        'outtmpl': os.path.join(output_path, '%(playlist_title)s', '%(playlist_index)s - %(title)s.%(ext)s'),
        'ignoreerrors': True, # Continue on download errors
        'quiet': False,
        'no_warnings': False,
    }
    
    if logger:
        ydl_opts['logger'] = logger

    if extract_audio:
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
    else:
        ydl_opts.update({
            # 'b' ensures we only download a single file that contains both video and audio.
            # This prevents downloading them separately and requiring ffmpeg to merge them.
            'format': 'best[ext=mp4]/b',
            'merge_output_format': 'mp4',
        })

    print(f"Starting download for playlist: {url}")
    print(f"Destination: {output_path}")
    print("="*50)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nDownload completed successfully!")
    except Exception as e:
        print(f"\nAn error occurred during download: {e}", file=sys.stderr)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Download YouTube playlists.")
    parser.add_argument("url", help="The URL of the YouTube playlist.")
    parser.add_argument("-o", "--output", default="downloads", help="Output directory path (default: 'downloads')")
    parser.add_argument("-a", "--audio", action="store_true", help="Download as audio only (MP3) - requires ffmpeg")
    
    args = parser.parse_args()

    download_playlist(args.url, args.output, args.audio)
