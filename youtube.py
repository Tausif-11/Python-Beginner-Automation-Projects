import tkinter as tk
from tkinter import filedialog
from pytube import YouTube


def download_video(url, save_path):
    try:
        yt = YouTube(url)
        # Filters for progressive streams (contains both video and audio in one file)
        streams = yt.streams.filter(progressive=True, file_extension="mp4")
        highest_res_stream = streams.get_highest_resolution()
        highest_res_stream.download(output_path=save_path)
        print("Video downloaded successfully!")
    except Exception as e:
        print(f"An error occurred: {e}")

def open_file_dialog():
    folder = filedialog.askdirectory()
    if folder:
        print(f"Selected folder: {folder}")
    return folder

if __name__ == "__main__":
    # Hide the main Tkinter window framework so only the folder-picker dialog shows
    root = tk.Tk()
    root.withdraw()

    video_url = input("Please enter a YouTube URL: ")
    # Open a file dialog to select the save directory
    save_dir = "path/to/your/download/folder"
   
    if save_dir:
        print("Started download...")
        download_video(video_url, save_dir)
    else:
        print("Invalid save location. Download canceled.")