"""
HCI Assignment: Full-Page Word Processor
Version A: Direct Manipulation Interface
Version B: Command-Driven Interface

Requirements: Python 3.x; Tkinter (included with most Python installations)
Run: python hci_word_processor.py
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import os


class WordProcessor:
    def __init__(self, root, mode="A"):
        self.root = root
        self.mode = mode.upper()
        self.filename = None
        self.current_font_size = 12
        self.base_family = "Arial"
        self.bold_on = False
        self.italic_on = False
        self.underline_on = False

        self.root.title(
            "Version A — Direct Manipulation Word Processor"
            if self.mode == "A"
            else "Version B — Command-Driven Word Processor"
        )
        self.root.geometry("1200x780")
        self.root.minsize(850, 600)
        self.root.configure(bg="#edf1f5")

        self._build_menu()
        self._build_header()

        if self.mode == "A":
            self._build_direct_toolbar()
        else:
            self._build_command_panel()

        self._build_document_area()
        self._build_statusbar()
        self._bind_shortcuts()
        self._update_status()
        self.text.focus_set()

    # ---------- Shared interface ----------

    def _build_menu(self):
        menubar = tk.Menu(self.root)
        file_menu = tk.Menu(menubar, tearoff=False)
        file_menu.add_command(label="New", command=self.new_document, accelerator="Ctrl+N")
        file_menu.add_command(label="Open…", command=self.open_document, accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.save_document, accelerator="Ctrl+S")
        file_menu.add_command(label="Save As…", command=self.save_as)
        file_menu.add_separator()
        file_menu.add_command(label="Switch Version…", command=self.switch_version)
        file_menu.add_command(label="Exit", command=self.root.destroy)
        menubar.add_cascade(label="File", menu=file_menu)

        edit_menu = tk.Menu(menubar, tearoff=False)
        edit_menu.add_command(label="Undo", command=self.undo, accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=self.redo, accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Find…", command=self.find_text, accelerator="Ctrl+F")
        edit_menu.add_command(label="Replace…", command=self.replace_text, accelerator="Ctrl+H")
        menubar.add_cascade(label="Edit", menu=edit_menu)

        help_menu = tk.Menu(menubar, tearoff=False)
        help_menu.add_command(label="About this version", command=self.show_about)
        help_menu.add_command(label="Shneiderman evaluation", command=self.show_evaluation)
        menubar.add_cascade(label="Help", menu=help_menu)
        self.root.config(menu=menubar)

    def _build_header(self):
        header = tk.Frame(self.root, bg="#23364d", height=58)
        header.pack(fill="x")
        header.pack_propagate(False)

        title = "WORD STUDIO  |  VERSION A: DIRECT MANIPULATION" if self.mode == "A" else \
                "WORD STUDIO  |  VERSION B: COMMAND-DRIVEN"
        tk.Label(
            header, text=title, bg="#23364d", fg="white",
            font=("Arial", 15, "bold")
        ).pack(side="left", padx=18, pady=15)

        self.version_badge = tk.Label(
            header, text="VISUAL TOOLS" if self.mode == "A" else "COMMAND MODE",
            bg="#375a7f", fg="white", font=("Arial", 9, "bold"), padx=10, pady=5
        )
        self.version_badge.pack(side="right", padx=18, pady=12)

    def _build_document_area(self):
        outer = tk.Frame(self.root, bg="#edf1f5")
        outer.pack(fill="both", expand=True, padx=22, pady=(12, 8))

        # Simulated white paper surrounded by a neutral workspace.
        page = tk.Frame(outer, bg="white", bd=1, relief="solid")
        page.pack(fill="both", expand=True, padx=50, pady=4)

        self.text = tk.Text(
            page, wrap="word", undo=True, autoseparators=True,
            maxundo=-1, font=(self.base_family, self.current_font_size),
            bg="white", fg="#20252b", insertbackground="#20252b",
            padx=68, pady=48, spacing1=2, spacing3=4,
            relief="flat", borderwidth=0, selectbackground="#b9d8ff",
            selectforeground="#172334"
        )
        scrollbar = ttk.Scrollbar(page, orient="vertical", command=self.text.yview)
        self.text.configure(yscrollcommand=scrollbar.set)
        self.text.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Formatting tags.
        self.text.tag_configure("bold", font=(self.base_family, self.current_font_size, "bold"))
        self.text.tag_configure("italic", font=(self.base_family, self.current_font_size, "italic"))
        self.text.tag_configure("underline", underline=True)
        self.text.tag_configure("align_left", justify="left")
        self.text.tag_configure("align_center", justify="center")
        self.text.tag_configure("align_right", justify="right")
        self.text.tag_configure("find_match", background="#fff19c", foreground="#20252b")

        self.text.insert(
            "1.0",
            "Welcome to Word Studio\n\n"
            "This is an editable document. Select some text and use the controls to format it. "
            "You can also create a new document, open an existing text file, save your work, "
            "undo or redo changes, and find or replace words.\n\n"
            "Assignment task: compare this direct manipulation interface with the "
            "command-driven version using Shneiderman's Eight Golden Rules.\n\n"
            "Try selecting this paragraph and applying bold, italic, underline, or alignment."
        )
        self.text.edit_reset()
        self.text.edit_modified(False)
        self.text.bind("<<Modified>>", self._on_modified)
        self.text.bind("<KeyRelease>", lambda event: self._update_status())
        self.text.bind("<ButtonRelease-1>", lambda event: self._update_status())

    def _build_statusbar(self):
        bar = tk.Frame(self.root, bg="#dce3eb")
        bar.pack(fill="x", side="bottom")
        self.status = tk.Label(bar, text="Ready", bg="#dce3eb", fg="#334155",
                               anchor="w", font=("Arial", 9), padx=12, pady=5)
        self.status.pack(side="left", fill="x", expand=True)
        self.file_status = tk.Label(bar, text="Untitled document", bg="#dce3eb",
                                    fg="#334155", font=("Arial", 9), padx=12)
        self.file_status.pack(side="right")

    def _bind_shortcuts(self):
        self.root.bind_all("<Control-n>", lambda e: self.new_document())
        self.root.bind_all("<Control-o>", lambda e: self.open_document())
        self.root.bind_all("<Control-s>", lambda e: self.save_document())
        self.root.bind_all("<Control-z>", lambda e: self.undo())
        self.root.bind_all("<Control-y>", lambda e: self.redo())
        self.root.bind_all("<Control-f>", lambda e: self.find_text())
        self.root.bind_all("<Control-h>", lambda e: self.replace_text())

    def _on_modified(self, event=None):
        if self.text.edit_modified():
            self._update_status()
            self.text.edit_modified(False)

    # ---------- Version A: direct manipulation toolbar ----------

    def _build_direct_toolbar(self):
        toolbar = tk.Frame(self.root, bg="#f8fafc", bd=1, relief="solid")
        toolbar.pack(fill="x", padx=22, pady=(10, 0))

        def tool(label, command, width=7):
            return tk.Button(
                toolbar, text=label, command=command, width=width,
                bg="white", fg="#26374a", activebackground="#dcecff",
                relief="groove", bd=1, font=("Arial", 9), cursor="hand2"
            )

        tool("New", self.new_document, 6).pack(side="left", padx=(7, 3), pady=6)
        tool("Open", self.open_document, 6).pack(side="left", padx=3, pady=6)
        tool("Save", self.save_document, 6).pack(side="left", padx=3, pady=6)
        ttk.Separator(toolbar, orient="vertical").pack(side="left", fill="y", padx=6, pady=5)

        tool("B  Bold", self.toggle_bold, 8).pack(side="left", padx=3, pady=6)
        tool("I  Italic", self.toggle_italic, 8).pack(side="left", padx=3, pady=6)
        tool("U  Underline", self.toggle_underline, 10).pack(side="left", padx=3, pady=6)

        tk.Label(toolbar, text="Size", bg="#f8fafc", fg="#26374a").pack(side="left", padx=(8, 3))
        self.size_box = ttk.Combobox(toolbar, values=["8", "9", "10", "11", "12", "14", "16", "18", "20", "24", "28", "32"],
                                     width=4, state="readonly")
        self.size_box.set("12")
        self.size_box.pack(side="left", padx=3, pady=6)
        self.size_box.bind("<<ComboboxSelected>>", lambda e: self.set_font_size(self.size_box.get()))

        ttk.Separator(toolbar, orient="vertical").pack(side="left", fill="y", padx=6, pady=5)
        tool("Left", lambda: self.set_alignment("LEFT"), 5).pack(side="left", padx=2, pady=6)
        tool("Center", lambda: self.set_alignment("CENTER"), 7).pack(side="left", padx=2, pady=6)
        tool("Right", lambda: self.set_alignment("RIGHT"), 6).pack(side="left", padx=2, pady=6)
        tool("Find", self.find_text, 6).pack(side="left", padx=(8, 3), pady=6)
        tool("Replace", self.replace_text, 7).pack(side="left", padx=3, pady=6)
        tool("Undo", self.undo, 6).pack(side="left", padx=3, pady=6)
        tool("Redo", self.redo, 6).pack(side="left", padx=3, pady=6)

    # ---------- Version B: command-driven controls ----------

    def _build_command_panel(self):
        panel = tk.Frame(self.root, bg="#f8fafc", bd=1, relief="solid")
        panel.pack(fill="x", padx=22, pady=(10, 0))

        tk.Label(panel, text="COMMAND CONSOLE", bg="#f8fafc", fg="#26374a",
                 font=("Arial", 9, "bold")).pack(anchor="w", padx=10, pady=(7, 2))

        row = tk.Frame(panel, bg="#f8fafc")
        row.pack(fill="x", padx=10, pady=(0, 7))
        self.command_entry = tk.Entry(row, font=("Consolas", 11), relief="solid", bd=1)
        self.command_entry.pack(side="left", fill="x", expand=True, ipady=5)
        self.command_entry.insert(0, "Type a command, e.g. BOLD or FONT 16")
        self.command_entry.bind("<FocusIn>", self._clear_command_placeholder)
        self.command_entry.bind("<Return>", lambda e: self.execute_command())
        tk.Button(row, text="Run Command", command=self.execute_command,
                  bg="#375a7f", fg="white", activebackground="#284663",
                  relief="flat", padx=12, pady=5, cursor="hand2").pack(side="left", padx=(8, 0))

        self.command_help = tk.Label(
            panel,
            text="Commands: BOLD | ITALIC | UNDERLINE | FONT 16 | ALIGN LEFT/CENTER/RIGHT | "
                 "FIND word | REPLACE old | new | NEW | OPEN | SAVE | UNDO | REDO | HELP",
            bg="#f8fafc", fg="#526273", font=("Arial", 8), anchor="w", justify="left",
            wraplength=1100
        )
        self.command_help.pack(fill="x", padx=10, pady=(0, 7))

    def _clear_command_placeholder(self, event=None):
        if self.command_entry.get().strip() == "Type a command, e.g. BOLD or FONT 16":
            self.command_entry.delete(0, "end")

    def execute_command(self):
        raw = self.command_entry.get().strip()
        if not raw or raw == "Type a command, e.g. BOLD or FONT 16":
            return
        parts = raw.split(maxsplit=1)
        command = parts[0].upper()
        argument = parts[1].strip() if len(parts) > 1 else ""

        try:
            if command == "BOLD":
                self.toggle_bold()
            elif command == "ITALIC":
                self.toggle_italic()
            elif command == "UNDERLINE":
                self.toggle_underline()
            elif command == "FONT":
                self.set_font_size(argument)
            elif command == "ALIGN":
                self.set_alignment(argument.upper())
            elif command == "FIND":
                if not argument:
                    self.find_text()
                else:
                    self.find_text(argument)
            elif command == "REPLACE":
                if "|" not in argument:
                    raise ValueError("Use: REPLACE old text | new text")
                old, new = [part.strip() for part in argument.split("|", 1)]
                self.replace_text(old, new)
            elif command == "NEW":
                self.new_document()
            elif command == "OPEN":
                self.open_document()
            elif command == "SAVE":
                self.save_document()
            elif command == "SAVEAS":
                self.save_as()
            elif command == "UNDO":
                self.undo()
            elif command == "REDO":
                self.redo()
            elif command == "HELP":
                messagebox.showinfo(
                    "Command Help",
                    "BOLD, ITALIC, UNDERLINE\nFONT 16\nALIGN LEFT/CENTER/RIGHT\n"
                    "FIND word\nREPLACE old text | new text\nNEW, OPEN, SAVE, SAVEAS, UNDO, REDO"
                )
            else:
                raise ValueError(f"Unknown command: {command}. Enter HELP to see commands.")
            self.status.config(text=f"Command executed: {raw}")
        except (ValueError, tk.TclError) as exc:
            messagebox.showerror("Command Error", str(exc))
        finally:
            self.command_entry.focus_set()
            self.command_entry.selection_range(0, "end")

    # ---------- Editing functions shared by both versions ----------

    def _selection(self):
        try:
            return self.text.index("sel.first"), self.text.index("sel.last")
        except tk.TclError:
            return None

    def _toggle_tag(self, tag):
        selection = self._selection()
        if not selection:
            messagebox.showinfo("Select text", f"Select some text before applying {tag}.")
            return
        start, end = selection
        if tag in self.text.tag_names(start):
            self.text.tag_remove(tag, start, end)
        else:
            self.text.tag_add(tag, start, end)
        self.text.focus_set()
        self._update_status()

    def toggle_bold(self):
        self._toggle_tag("bold")

    def toggle_italic(self):
        self._toggle_tag("italic")

    def toggle_underline(self):
        self._toggle_tag("underline")

    def set_font_size(self, size):
        try:
            size = int(size)
            if not 6 <= size <= 72:
                raise ValueError
        except (ValueError, TypeError):
            messagebox.showerror("Invalid font size", "Choose a font size between 6 and 72.")
            return
        selection = self._selection()
        if not selection:
            self.current_font_size = size
            self.text.configure(font=(self.base_family, size))
            self.status.config(text=f"Default font size set to {size}; select text to format a specific range.")
        else:
            start, end = selection
            tag = f"size_{size}"
            self.text.tag_configure(tag, font=(self.base_family, size))
            self.text.tag_add(tag, start, end)
            self.status.config(text=f"Selected text font size set to {size}.")
        self.text.focus_set()
        self._update_status()

    def set_alignment(self, alignment):
        alignment = alignment.upper()
        tags = {"LEFT": "align_left", "CENTER": "align_center", "RIGHT": "align_right"}
        if alignment not in tags:
            raise ValueError("Alignment must be LEFT, CENTER, or RIGHT.")
        try:
            line_start = self.text.index("sel.first linestart")
            line_end = self.text.index("sel.last lineend")
        except tk.TclError:
            line_start = self.text.index("insert linestart")
            line_end = self.text.index("insert lineend")
        for tag in ("align_left", "align_center", "align_right"):
            self.text.tag_remove(tag, line_start, line_end)
        self.text.tag_add(tags[alignment], line_start, line_end)
        self.status.config(text=f"Paragraph alignment: {alignment.title()}")
        self.text.focus_set()

    def new_document(self):
        if self.text.get("1.0", "end-1c").strip():
            if not messagebox.askyesno("New document", "Create a new document? Unsaved text may be lost."):
                return
        self.text.delete("1.0", "end")
        self.filename = None
        self.file_status.config(text="Untitled document")
        self.text.edit_reset()
        self._update_status()

    def open_document(self):
        path = filedialog.askopenfilename(
            title="Open document",
            filetypes=[("Text documents", "*.txt"), ("All files", "*.*")]
        )
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as file:
                content = file.read()
            self.text.delete("1.0", "end")
            self.text.insert("1.0", content)
            self.filename = path
            self.file_status.config(text=os.path.basename(path))
            self.text.edit_reset()
            self.status.config(text="Document opened successfully.")
        except OSError as exc:
            messagebox.showerror("Open error", str(exc))

    def save_document(self):
        if not self.filename:
            return self.save_as()
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                file.write(self.text.get("1.0", "end-1c"))
            self.file_status.config(text=os.path.basename(self.filename))
            self.status.config(text="Document saved successfully.")
            messagebox.showinfo("Saved", "Document saved successfully.")
        except OSError as exc:
            messagebox.showerror("Save error", str(exc))

    def save_as(self):
        path = filedialog.asksaveasfilename(
            title="Save document as",
            defaultextension=".txt",
            filetypes=[("Text documents", "*.txt"), ("All files", "*.*")]
        )
        if not path:
            return
        self.filename = path
        self.save_document()

    def undo(self):
        try:
            self.text.edit_undo()
            self.status.config(text="Last action undone.")
        except tk.TclError:
            self.status.config(text="Nothing to undo.")

    def redo(self):
        try:
            self.text.edit_redo()
            self.status.config(text="Action redone.")
        except tk.TclError:
            self.status.config(text="Nothing to redo.")

    def find_text(self, term=None):
        if term is None:
            term = simpledialog.askstring("Find", "Enter text to find:", parent=self.root)
        if not term:
            return
        self.text.tag_remove("find_match", "1.0", "end")
        start = "1.0"
        count = 0
        while True:
            pos = self.text.search(term, start, stopindex="end", nocase=True)
            if not pos:
                break
            end = f"{pos}+{len(term)}c"
            self.text.tag_add("find_match", pos, end)
            start = end
            count += 1
        if count:
            first = self.text.tag_ranges("find_match")[0]
            self.text.mark_set("insert", first)
            self.text.see(first)
            self.status.config(text=f"Found {count} occurrence(s) of '{term}'.")
        else:
            messagebox.showinfo("Find", f"No matches found for '{term}'.")
        self.text.focus_set()

    def replace_text(self, old=None, new=None):
        if old is None:
            old = simpledialog.askstring("Replace", "Text to find:", parent=self.root)
            if old is None or old == "":
                return
            new = simpledialog.askstring("Replace", "Replace with:", parent=self.root)
            if new is None:
                return
        if old == "":
            messagebox.showerror("Replace", "Search text cannot be empty.")
            return
        content = self.text.get("1.0", "end-1c")
        # Case-insensitive replacement while preserving a simple document workflow.
        import re
        updated, count = re.subn(re.escape(old), lambda m: new, content, flags=re.IGNORECASE)
        if count:
            self.text.delete("1.0", "end")
            self.text.insert("1.0", updated)
            self.status.config(text=f"Replaced {count} occurrence(s).")
            messagebox.showinfo("Replace", f"Replaced {count} occurrence(s).")
        else:
            messagebox.showinfo("Replace", f"No matches found for '{old}'.")
        self.text.focus_set()

    def _update_status(self):
        try:
            content = self.text.get("1.0", "end-1c")
            words = len(content.split())
            chars = len(content)
            line, col = self.text.index("insert").split(".")
            self.status.config(text=f"Words: {words}   Characters: {chars}   Line: {line}, Column: {int(col)+1}")
        except tk.TclError:
            pass

    def switch_version(self):
        if not messagebox.askyesno(
            "Switch version",
            "Switching versions will open a new window. Save your document first if needed."
        ):
            return
        new_root = tk.Toplevel(self.root)
        WordProcessor(new_root, "B" if self.mode == "A" else "A")

    def show_about(self):
        if self.mode == "A":
            description = (
                "Version A: Direct Manipulation\n\n"
                "Users select text and click visible formatting tools. Actions are immediate, "
                "and the document remains visible during editing."
            )
        else:
            description = (
                "Version B: Command-Driven\n\n"
                "Users type commands into a command console. The same editing operations are "
                "available, but users must remember command names and syntax."
            )
        messagebox.showinfo("About Word Studio", description)

    def show_evaluation(self):
        text = (
            "SHNEIDERMAN'S EIGHT GOLDEN RULES — HCI EVALUATION\n\n"
            "1. Strive for consistency\n"
            "A: Strong — consistent toolbar buttons and familiar formatting symbols.\n"
            "B: Partial — commands follow a consistent syntax, but actions are less visible.\n\n"
            "2. Seek universal usability\n"
            "A: Partial/strong — visible controls help beginners; keyboard shortcuts help experienced users.\n"
            "B: Partial — efficient for command-familiar users, less discoverable for beginners.\n\n"
            "3. Offer informative feedback\n"
            "A: Strong — status bar and visible formatting changes give feedback.\n"
            "B: Partial/strong — status messages confirm command execution; the user must inspect the document.\n\n"
            "4. Design dialogs to yield closure\n"
            "A: Strong — save/open dialogs and completion messages confirm file operations.\n"
            "B: Strong — file dialogs and command status messages provide closure.\n\n"
            "5. Prevent errors\n"
            "A: Stronger — users can choose visible options; invalid font sizes are rejected.\n"
            "B: Weaker — command spelling or syntax errors are possible, though error messages are shown.\n\n"
            "6. Permit easy reversal of actions\n"
            "A: Strong — Undo and Redo controls and shortcuts are available.\n"
            "B: Strong — UNDO and REDO commands are available.\n\n"
            "7. Keep users in control\n"
            "A: Strong — direct selection and visible tools give users control over the document.\n"
            "B: Moderate — users control actions through commands, but must recall syntax.\n\n"
            "8. Reduce short-term memory load\n"
            "A: Strong — formatting options remain visible on screen.\n"
            "B: Weaker — users must remember commands; the command reference helps reduce this burden.\n\n"
            "CONCLUSION\n"
            "Version A is the stronger direct-manipulation interface because it provides visible objects, "
            "incremental actions, immediate feedback, and reversible operations. Version B is command-driven "
            "and therefore does not fully qualify as direct manipulation, even though it offers the same features."
        )
        messagebox.showinfo("Shneiderman Evaluation", text)


def launch():
    root = tk.Tk()
    root.withdraw()

    choice = messagebox.askquestion(
        "Choose interface version",
        "Open Version A (Direct Manipulation)?\n\n"
        "Choose 'Yes' for Version A.\nChoose 'No' for Version B (Command-Driven).",
        icon="question"
    )
    root.deiconify()
    WordProcessor(root, "A" if choice == "yes" else "B")
    root.mainloop()


if __name__ == "__main__":
    launch()
