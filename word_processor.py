
import tkinter as tk
from tkinter import filedialog, messagebox

# Main window
root = tk.Tk()
root.title("Full Page Word Processor")
root.geometry("900x600")

# Heading
heading = tk.Label(root, text="My Word Processor",
                   font=("Arial", 18, "bold"))
heading.pack(pady=10)

# Text area
text_area = tk.Text(root, font=("Arial", 14),
                    wrap="word", undo=True)
text_area.pack(expand=True, fill="both", padx=10, pady=10)

# New document
def new_file():
    text_area.delete("1.0", tk.END)

# Save document
def save_file():
    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    if file:
        with open(file, "w") as f:
            f.write(text_area.get("1.0", tk.END))
        messagebox.showinfo("Success", "File Saved!")

# Open document
def open_file():
    file = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")]
    )
    if file:
        with open(file, "r") as f:
            text_area.delete("1.0", tk.END)
            text_area.insert("1.0", f.read())

# Clear document
def clear_file():
    if messagebox.askyesno("Confirm", "Clear document?"):
        text_area.delete("1.0", tk.END)

# Buttons
frame = tk.Frame(root)
frame.pack(pady=5)

tk.Button(frame, text="New", command=new_file).pack(side="left", padx=5)
tk.Button(frame, text="Open", command=open_file).pack(side="left", padx=5)
tk.Button(frame, text="Save", command=save_file).pack(side="left", padx=5)
tk.Button(frame, text="Clear", command=clear_file).pack(side="left", padx=5)

root.mainloop()
