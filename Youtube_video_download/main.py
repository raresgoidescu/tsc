"""YouTube Video Downloader GUI using tkinter and pytube."""

import tkinter as tk
from tkinter import messagebox
from pytube import YouTube  # Install with: pip install pytube
from typeguard import typechecked
 
@typechecked
def download_video():
    """Download the YouTube video from the entered URL."""
    url = link_var.get().strip()
    if not url:
        messagebox.showwarning("Empty URL", "Please paste a YouTube link.")
        return

    # Update status label
    status_label.config(text="Downloading...", fg="blue")
    root.update_idletasks()  # Force GUI update

    try:
        yt = YouTube(url)
        video = yt.streams.get_highest_resolution()
        video.download()
        status_label.config(text="Downloaded!", fg="green")
    except Exception as e:
        status_label.config(text="Error!", fg="red")
        messagebox.showerror("Download Failed", f"Something went wrong:\n{e}")


# GUI setup
root = tk.Tk()
root.geometry("450x300")
root.title("Youtube Video Downloader")
root.resizable(False, False)

# Title label
tk.Label(root, text="Youtube Video Downloader", font="arial 15 bold").pack(pady=10)

# Link input
tk.Label(root, text="Paste Link Here:", font="arial 13 bold").place(x=160, y=50)
link_var = tk.StringVar()
link_entry = tk.Entry(root, width=45, textvariable=link_var)
link_entry.place(x=50, y=90)

# Download button
tk.Button(
    root, text="Download", font="arial 15 bold", padx=2, command=download_video
).place(x=180, y=150)

# Status label
status_label = tk.Label(root, text="", font="arial 13")
status_label.place(x=180, y=210)

root.mainloop()

# from tkinter import *
# from pytube import YouTube
#
# root = Tk()
# root.geometry('450x300')
# #root.resizable(0, 0)
# root.title("Youtube Video Downloader")  # Title of the program
#
# Label(root, text='Youtube Video Downloader',
#       font='arial 15 bold').pack()  # Title of the program
#
# link = StringVar()  # Variable for save link of video
# filename = StringVar()  # Variable for save link of video
#
# Label(root, text='Paste Link Here:', font='arial 13 bold').place(x=160, y=40)
# link_enter = Entry(root, width=45, textvariable=link).place(
#     x=50, y=90)  # Input for add the link
#
# def Download():  # Function for download video
#
#     Label(root, text='Downloading', font='arial 13').place(x=180, y=210)
#
#     url = YouTube(str(link.get()))
#
#     video = url.streams.get_highest_resolution()
#
#     video.download()
#
#     Label(root, text='Downloaded', font='arial 15').place(x=180, y=210)
#
#
# Button(root, text='Download', font='arial 15 bold',
#        padx=2, command=Download).place(x=180, y=150)
#
# root.mainloop()
