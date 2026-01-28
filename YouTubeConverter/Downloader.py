import os
from pytube import YouTube

# Funktion zum Herunterladen des Videos mit bestimmter Auflösung und Codec
def download_video(video_url, resolution, codec):
    yt = YouTube(video_url)
    stream = yt.streams.filter(res=resolution, file_extension='mp4', only_video=True, progressive=True, type=codec).first()
    if stream:
        print(f'Downloading video with resolution {resolution} and codec {codec}...')
        stream.download(output_path='./downloads/')
        print('Video download completed!')
    else:
        print('Video not found with specified resolution and codec.')

# Eingabeaufforderung für Video-URL, Auflösung und Codec
video_url = input('Enter the YouTube video URL: ')
resolution = input('Enter the video resolution (e.g. 1080p, 720p, 480p): ')
codec = input('Enter the video codec (e.g. avc1, vp9): ')

# Erstellen eines Ordners zum Speichern der heruntergeladenen Videos, falls er nicht bereits vorhanden ist
if not os.path.exists('./downloads'):
    os.makedirs('./downloads')

# Herunterladen des Videos mit den angegebenen Parametern
download_video(video_url, resolution, codec)