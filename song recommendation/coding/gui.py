import tkinter as tk
import pickle

from spotify.api import get_top_tracks
from newmain import run_full_song_recommender

import os
import sys
from pathlib import Path


def login_func():
    get_top_tracks()
    file_path = Path("top_artists.pkl")

    if file_path.exists():
        with open('top_artists.pkl', 'rb') as file:
            top_artists = pickle.load(file)

        print("Your top artists: ", top_artists)

    run_full_song_recommender()

    rec_file = Path("recommendations.pkl")

    rec_list = []

    if rec_file.exists():
        with open("recommendations.pkl", 'rb') as file:
            rec_list = pickle.load(file)

        print("Recommended songs: ", rec_list)
        j = 50
        for i in range(5):
            my_canvas.create_text(w/2, 220 + j, text=rec_list[i], font=("SystemFont", 20), fill="black")
            j += 25
    
    """
    cache_file = ".cache"

    if os.path.exists(cache_file):
        os.remove(cache_file)
        print(f"File '{cache_file}' has been deleted.")
    else:
        print(f"The file '{cache_file}' does not exist.")
    """


def exit_func():
    file_path = Path("top_artists.pkl")

    if file_path.exists():
        os.remove(file_path)
    sys.exit()


w = 1100 # canvas width and height
h = 500

root = tk.Tk()
root.title("GUI")
root.geometry("1100x500")

bg = tk.PhotoImage(file="pxfuel.png")
my_canvas = tk.Canvas(root, width=400, height=400)
my_canvas.pack(fill='both', expand=True)
my_canvas.create_image(0,0, image=bg, anchor="nw")

rect_width = 500
rect_height = 400

# Calculate coordinates to center the rectangle
x1 = (w - rect_width) / 2
y1 = (h - rect_height) / 2
x2 = x1 + rect_width
y2 = y1 + rect_height

my_canvas.create_rectangle(x1, y1, x2, y2, fill="white")
my_canvas.create_text(w/2, 180, text="Spotify Recommendation", font=("SystemFont", 35), fill="black")
my_canvas.create_text(w/2, 220, text="press login to be redirected", font=("SystemFont", 20), fill="black")


loginbtn = tk.Button(root, text="login", command=login_func)
exitbtn = tk.Button(root, text="Exit", command=exit_func)

loginbtn_ = my_canvas.create_window(10,10, anchor="nw", window=loginbtn)
exitbtn_ = my_canvas.create_window(100,10, anchor="nw", window=exitbtn)




#quit.grid()

root.mainloop()