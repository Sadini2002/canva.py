import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
#create a window
root = tk.Tk()
root.title("Canvas")

# run the wiindow loop

root.geometry("500x500")
root.resizable(False, False)
canvas = tk.Canvas(root, width=400, height=400, bg="lightblue")
canvas.pack(pady=20)

def draw(event):
    x, y = event.x, event.y
    r = 5
    canvas.create_oval(x - r, y - r, x + r, y + r, fill="red", outline="")

canvas.bind('<Motion>', draw)


root.mainloop()