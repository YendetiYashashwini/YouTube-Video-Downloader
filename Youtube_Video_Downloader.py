#  ------>  YouTube Video Downloader  <------
# Input : YouTube Channel Link
# Output : Downloads all the videos in that YouTube Channel

from pytubefix import Playlist, YouTube
from pytubefix.cli import on_progress

def Download(playlist_url):
    playlist = Playlist(playlist_url)
    for url in playlist.video_urls:
        try:
            video = YouTube(url, on_progress_callback=on_progress)
            print("Downloading......")
            video.streams.get_highest_resolution().download()
            print("YouTube Video Downloaded Sucessfully!")
            print("Thank You for using this YouTube Video Downloader.")
        except:
            print("Error: Invalid URL or Video not found.")
   
url = input("Enter the YouTube Video Link : ")
Download(url)



