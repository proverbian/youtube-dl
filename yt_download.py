import yt_dlp
import os
import sys
import argparse

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def download_mp3(url, cookies=None):
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": f"{DOWNLOAD_DIR}/%(title)s.%(ext)s",
        "ignoreerrors": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }
        ],
    }

    if cookies:
        ydl_opts['cookiefile'] = cookies

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


def download_720p_mp4(url, cookies=None):
    ydl_opts = {
        # Best MP4 video ≤720p + AAC audio, merged
        "format": (
            "bestvideo[ext=mp4][height<=720]/"
            "best[ext=mp4][height<=720]"
        ),
        "merge_output_format": "mp4",
        "outtmpl": f"{DOWNLOAD_DIR}/%(title)s.%(ext)s",
        "ignoreerrors": True,
    }

    if cookies:
        ydl_opts['cookiefile'] = cookies

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Download YouTube videos.')
    parser.add_argument('mode', choices=['mp3', '720p'], help='Download mode')
    parser.add_argument('url', help='YouTube URL')
    parser.add_argument('--cookies', help='Path to cookies file for authentication')

    args = parser.parse_args()

    if args.mode == "mp3":
        download_mp3(args.url, args.cookies)
    elif args.mode == "720p":
        download_720p_mp4(args.url, args.cookies)
