
import tkinter as tk

root = tk.Tk()
root.title("Simple Drawing Package")
root.geometry("700x500")

canvas = tk.Canvas(root, bg="white")
canvas.pack(fill="both", expand=True)

shapes = []
selected = None

def draw():
    global selected
    selected = canvas.create_rectangle(
        100, 100, 200, 200, fill="skyblue"
    )
    shapes.append(selected)

def move():
    if selected:
        canvas.move(selected, 50, 30)

def copy():
    if selected:
        coords = canvas.coords(selected)
        new_shape = canvas.create_rectangle(
            coords[0]+30, coords[1]+30,
            coords[2]+30, coords[3]+30,
            fill="skyblue"
        )
        shapes.append(new_shape)

def delete():
    global selected
    if selected:
        canvas.delete(selected)
        if selected in shapes:
            shapes.remove(selected)
        selected = None

def rotate():
    if selected:
        coords = canvas.coords(selected)
        x1, y1, x2, y2 = coords
        cx = (x1+x2)/2
        cy = (y1+y2)/2
        canvas.coords(
            selected,
            cx-(y2-y1)/2, cy-(x2-x1)/2,
            cx+(y2-y1)/2, cy+(x2-x1)/2
        )

def select_shape(event):
    global selected
    item = canvas.find_closest(event.x, event.y)
    if item and item[0] in shapes:
        selected = item[0]

canvas.bind("<Button-1>", select_shape)

frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="Draw", command=draw).pack(side="left", padx=5)
tk.Button(frame, text="Move", command=move).pack(side="left", padx=5)
tk.Button(frame, text="Copy", command=copy).pack(side="left", padx=5)
tk.Button(frame, text="Delete", command=delete).pack(side="left", padx=5)
tk.Button(frame, text="Rotate", command=rotate).pack(side="left", padx=5)

root.mainloop()
