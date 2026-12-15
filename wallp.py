from tkinter import *
from PIL import Image, ImageTk, ImageOps
import os

folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wallpapers")

root = Tk()
root.title("Wallpaper App")
root.geometry("800x700")
root.configure(bg="black")

images = [ImageTk.PhotoImage(ImageOps.contain(Image.open(os.path.join(folder, f)).convert("RGB"), (700, 550)))
          for f in sorted(os.listdir(folder)) if f.lower().endswith((".jpg", ".jpeg", ".png"))]
i = 0

def change(step):
    global i
    i = (i + step) % len(images)
    label.config(image=images[i])

Button(root, text="Next", width=20, height=2, command=lambda: change(1)).pack(side=BOTTOM, pady=10)
Button(root, text="Previous", width=20, height=2, command=lambda: change(-1)).pack(side=BOTTOM)

label = Label(root, image=images[0], bg="black")
label.pack(expand=True)

root.mainloop()