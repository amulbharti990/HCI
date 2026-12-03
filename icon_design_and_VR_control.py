
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Icon Design and VCR Remote Control")
root.geometry("500x450")
root.config(bg="lightgray")

# Heading
tk.Label(root, text="ICON DESIGN",
         font=("Arial", 18, "bold"),
         bg="lightgray").pack(pady=10)

# Icon Design
frame = tk.Frame(root, bg="lightgray")
frame.pack()

icons = [
    ("📁", "Open"),
    ("💾", "Save"),
    ("🗑️", "Delete"),
    ("✏️", "Edit")
]

for icon, name in icons:
    tk.Button(frame, text=icon + "\n" + name,
              font=("Arial", 14),
              width=8, height=3).pack(side="left", padx=5)

# VCR Remote Control
tk.Label(root, text="VCR REMOTE CONTROL",
         font=("Arial", 18, "bold"),
         bg="lightgray").pack(pady=20)

def control(action):
    messagebox.showinfo("VCR Control", action + " Button Pressed")

remote = tk.Frame(root, bg="lightgray")
remote.pack()

buttons = [
    ("▶ Play", "Play"),
    ("⏸ Pause", "Pause"),
    ("⏹ Stop", "Stop"),
    ("⏪ Rewind", "Rewind"),
    ("⏩ Forward", "Fast Forward")
]

for text, action in buttons:
    tk.Button(remote, text=text, width=15,
              command=lambda a=action: control(a)).pack(pady=4)

root.mainloop()
