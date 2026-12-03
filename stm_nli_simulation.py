"""
HCI Assignment:
1) Short-Term Memory (STM) simulation inspired by Miller's 7 +/- 2,
   STM decay, rehearsal, and transfer to Long-Term Memory (LTM).
2) Natural Language Interface (NLI) for a small book database.

Run:
    python stm_nli_simulation.py

Uses only Python's standard library plus Tkinter for the graphical interface.
The STM model is a simplified educational simulation, not a clinical model of memory.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import re
import random
import time
import difflib
import string


# ============================================================
# PART 1: STM / LTM SIMULATION
# ============================================================

class MemorySimulator:
    def __init__(self, parent):
        self.parent = parent
        self.parent.title("STM and LTM Simulation")
        self.parent.geometry("900x650")
        self.parent.configure(bg="#f2f5f9")

        self.stm = {}  # item -> {"strength": float, "last": time}
        self.ltm = set()
        self.decay_rate = tk.DoubleVar(value=0.08)
        self.transfer_threshold = tk.DoubleVar(value=0.90)
        self.rehearsal_count = {}
        self.capacity = tk.IntVar(value=7)
        self._build_ui()
        self._refresh()

    def _build_ui(self):
        header = tk.Frame(self.parent, bg="#23364d")
        header.pack(fill="x")
        tk.Label(header, text="SHORT-TERM MEMORY LAB", bg="#23364d", fg="white",
                 font=("Arial", 17, "bold")).pack(anchor="w", padx=18, pady=(14, 3))
        tk.Label(header, text="Explore capacity, decay, rehearsal and transfer to LTM",
                 bg="#23364d", fg="#d9e5f2", font=("Arial", 10)).pack(anchor="w", padx=18, pady=(0, 14))

        controls = ttk.LabelFrame(self.parent, text="Simulation controls", padding=10)
        controls.pack(fill="x", padx=14, pady=10)

        row1 = ttk.Frame(controls)
        row1.pack(fill="x", pady=4)
        ttk.Label(row1, text="STM capacity (Miller: 5–9 chunks):").pack(side="left")
        ttk.Spinbox(row1, from_=5, to=9, width=5, textvariable=self.capacity,
                    command=self._refresh).pack(side="left", padx=8)
        ttk.Button(row1, text="Set capacity", command=self._set_capacity).pack(side="left", padx=4)

        row2 = ttk.Frame(controls)
        row2.pack(fill="x", pady=4)
        ttk.Label(row2, text="Decay rate:").pack(side="left")
        ttk.Scale(row2, from_=0.01, to=0.30, variable=self.decay_rate,
                  orient="horizontal", length=180).pack(side="left", padx=8)
        ttk.Label(row2, text="Transfer threshold:").pack(side="left", padx=(16, 0))
        ttk.Scale(row2, from_=0.50, to=1.0, variable=self.transfer_threshold,
                  orient="horizontal", length=180).pack(side="left", padx=8)

        entryrow = ttk.Frame(controls)
        entryrow.pack(fill="x", pady=6)
        ttk.Label(entryrow, text="Information chunk:").pack(side="left")
        self.item_entry = ttk.Entry(entryrow, width=30)
        self.item_entry.pack(side="left", padx=8)
        self.item_entry.bind("<Return>", lambda e: self.add_chunk())
        ttk.Button(entryrow, text="Add to STM", command=self.add_chunk).pack(side="left", padx=4)
        ttk.Button(entryrow, text="Rehearse selected", command=self.rehearse_selected).pack(side="left", padx=4)
        ttk.Button(entryrow, text="Advance time (5 sec)", command=self.advance_time).pack(side="left", padx=4)
        ttk.Button(entryrow, text="Reset", command=self.reset).pack(side="left", padx=4)

        body = ttk.Frame(self.parent, padding=(14, 0, 14, 10))
        body.pack(fill="both", expand=True)

        left = ttk.LabelFrame(body, text="Short-Term Memory (STM)", padding=8)
        left.pack(side="left", fill="both", expand=True, padx=(0, 6))
        self.stm_tree = ttk.Treeview(left, columns=("strength", "rehearsals"), show="headings", height=12)
        self.stm_tree.heading("strength", text="Strength")
        self.stm_tree.heading("rehearsals", text="Rehearsals")
        self.stm_tree.column("strength", width=90, anchor="center")
        self.stm_tree.column("rehearsals", width=90, anchor="center")
        self.stm_tree.pack(fill="both", expand=True)
        ttk.Label(left, text="Strength falls with time; rehearsal refreshes it.",
                  wraplength=350).pack(anchor="w", pady=(6, 0))

        right = ttk.LabelFrame(body, text="Long-Term Memory (LTM)", padding=8)
        right.pack(side="left", fill="both", expand=True, padx=(6, 0))
        self.ltm_list = tk.Listbox(right, height=12)
        self.ltm_list.pack(fill="both", expand=True)
        ttk.Label(right, text="Items move here when strength reaches the threshold.",
                  wraplength=350).pack(anchor="w", pady=(6, 0))

        self.feedback = tk.StringVar()
        ttk.Label(self.parent, textvariable=self.feedback, relief="sunken",
                  anchor="w", padding=8).pack(fill="x", side="bottom")

    def _set_capacity(self):
        cap = int(self.capacity.get())
        if not 5 <= cap <= 9:
            messagebox.showerror("Capacity", "Choose a capacity from 5 to 9 chunks.")
            self.capacity.set(7)
            return
        # If capacity is reduced, keep the most recently refreshed chunks.
        while len(self.stm) > cap:
            oldest = min(self.stm, key=lambda x: self.stm[x]["last"])
            del self.stm[oldest]
        self._refresh()
        self.feedback.set(f"STM capacity set to {cap} chunks.")

    def _decay(self):
        now = time.time()
        rate = self.decay_rate.get()
        for item in list(self.stm):
            elapsed = now - self.stm[item]["last"]
            self.stm[item]["strength"] *= (1 - rate) ** elapsed
            self.stm[item]["last"] = now
            if self.stm[item]["strength"] < 0.10:
                del self.stm[item]
        self._transfer_eligible()

    def _transfer_eligible(self):
        threshold = self.transfer_threshold.get()
        for item in list(self.stm):
            if self.stm[item]["strength"] >= threshold and self.rehearsal_count.get(item, 0) >= 3:
                self.ltm.add(item)
                del self.stm[item]

    def add_chunk(self):
        item = self.item_entry.get().strip()
        if not item:
            self.feedback.set("Enter an information chunk first.")
            return
        self._decay()
        if item in self.ltm:
            self.feedback.set(f"'{item}' is already stored in LTM.")
            return
        if item not in self.stm and len(self.stm) >= int(self.capacity.get()):
            self.feedback.set(
                f"STM is full ({self.capacity.get()} chunks). Rehearse an item or increase capacity."
            )
            return
        self.stm[item] = {"strength": 1.0, "last": time.time()}
        self.rehearsal_count.setdefault(item, 0)
        self.item_entry.delete(0, "end")
        self.feedback.set(f"Added '{item}' to STM with strength 1.00.")
        self._refresh()

    def rehearse_selected(self):
        selection = self.stm_tree.selection()
        if not selection:
            self.feedback.set("Select a chunk in STM to rehearse.")
            return
        selected_values = self.stm_tree.item(selection[0], "values")
        item = selected_values[0] if selected_values else ""
        if item not in self.stm:
            return
        self.stm[item]["strength"] = 1.0
        self.stm[item]["last"] = time.time()
        self.rehearsal_count[item] = self.rehearsal_count.get(item, 0) + 1
        count = self.rehearsal_count[item]
        self._transfer_eligible()
        self.feedback.set(f"Rehearsed '{item}' ({count}/3 or more). Strength refreshed to 1.00.")
        self._refresh()

    def advance_time(self):
        # Deterministic demonstration: apply five seconds of decay to each chunk.
        rate = self.decay_rate.get()
        for item in list(self.stm):
            self.stm[item]["strength"] *= (1 - rate) ** 5
            self.stm[item]["last"] = time.time()
        self._transfer_eligible()
        self._refresh()
        self.feedback.set("Advanced simulation by 5 seconds; STM strength has decayed.")

    def reset(self):
        self.stm.clear()
        self.ltm.clear()
        self.rehearsal_count.clear()
        self._refresh()
        self.feedback.set("Simulation reset.")

    def _refresh(self):
        self._decay()
        for row in self.stm_tree.get_children():
            self.stm_tree.delete(row)
        for index, (item, data) in enumerate(self.stm.items()):
            self.stm_tree.insert("", "end", iid=f"stm_{index}",
                                 values=(f"{data['strength']:.2f}",
                                         self.rehearsal_count.get(item, 0)),
                                 text=item)
        # Show item text as the tree row's hidden first field isn't visible, so use item in iid and add as values.
        # Reconfigure the tree to include a visible chunk column.
        if self.stm_tree["columns"] != ("chunk", "strength", "rehearsals"):
            self.stm_tree.configure(columns=("chunk", "strength", "rehearsals"))
            self.stm_tree.heading("chunk", text="Chunk")
            self.stm_tree.heading("strength", text="Strength")
            self.stm_tree.heading("rehearsals", text="Rehearsals")
            self.stm_tree.column("chunk", width=180)
            self.stm_tree.column("strength", width=90, anchor="center")
            self.stm_tree.column("rehearsals", width=90, anchor="center")
        # Refresh rows with visible chunk names.
        for row in self.stm_tree.get_children():
            self.stm_tree.delete(row)
        for index, (item, data) in enumerate(self.stm.items()):
            self.stm_tree.insert("", "end", iid=f"stm_{index}",
                                 values=(item, f"{data['strength']:.2f}",
                                         self.rehearsal_count.get(item, 0)))
        self.ltm_list.delete(0, "end")
        for item in sorted(self.ltm):
            self.ltm_list.insert("end", item)


# ============================================================
# PART 2: NATURAL LANGUAGE INTERFACE (NLI) FOR A BOOK DATABASE
# ============================================================

BOOKS = [
    {"title": "The Design of Everyday Things", "author": "Don Norman", "year": 2013, "city": "New York", "category": "Design"},
    {"title": "Don't Make Me Think", "author": "Steve Krug", "year": 2014, "city": "Berkeley", "category": "Usability"},
    {"title": "Designing the User Interface", "author": "Ben Shneiderman", "year": 2016, "city": "Boston", "category": "HCI"},
    {"title": "Interaction Design", "author": "Jenny Preece", "year": 2015, "city": "Chichester", "category": "HCI"},
    {"title": "Human-Computer Interaction", "author": "Alan Dix", "year": 2004, "city": "Harlow", "category": "HCI"},
    {"title": "Universal Principles of Design", "author": "William Lidwell", "year": 2010, "city": "Beverly", "category": "Design"},
    {"title": "About Face", "author": "Alan Cooper", "year": 2014, "city": "Indianapolis", "category": "Interaction Design"},
    {"title": "The Inmates Are Running the Asylum", "author": "Alan Cooper", "year": 2004, "city": "Indianapolis", "category": "Interaction Design"},
    {"title": "Emotional Design", "author": "Don Norman", "year": 2004, "city": "New York", "category": "Design"},
    {"title": "Designing with the Mind in Mind", "author": "Jeff Johnson", "year": 2014, "city": "San Francisco", "category": "Cognition"},
]


SYNONYMS = {
    "writer": "author", "written by": "author", "who wrote": "author",
    "publication date": "year", "published": "year", "date": "year",
    "place": "city", "town": "city", "location": "city",
    "book name": "title", "name": "title", "called": "title",
    "show": "find", "display": "find", "list": "find", "search": "find",
    "books": "book", "titles": "title", "authors": "author",
    "recent": "latest", "newest": "latest", "new": "latest",
    "how many": "count", "number of": "count", "total": "count",
    "help me": "help", "commands": "help", "what can you do": "help",
}

TYPO_FIXES = {
    "desgin": "design", "everydayy": "everyday", "norman": "norman",
    "auther": "author", "athor": "author", "publshed": "published",
    "interacion": "interaction", "usabilty": "usability",
    "shneidermann": "shneiderman", "bostn": "boston",
    "berkely": "berkeley", "interation": "interaction",
}


def normalise(text):
    """Lowercase, fix common typos, map synonyms, and remove punctuation."""
    text = text.lower().strip()
    # Correct known misspellings before punctuation removal.
    for wrong, right in TYPO_FIXES.items():
        text = re.sub(r"\b" + re.escape(wrong) + r"\b", right, text)
    # Preserve apostrophe contents but remove punctuation.
    text = text.translate(str.maketrans("", "", string.punctuation.replace("'", "")))
    text = text.replace("'", "")
    # Map longer phrases first to avoid partial replacements.
    for phrase in sorted(SYNONYMS, key=len, reverse=True):
        replacement = SYNONYMS[phrase]
        text = re.sub(r"\b" + re.escape(phrase) + r"\b", replacement, text)
    # Fuzzy-correct tokens against known typo fixes and useful entities.
    known = list(TYPO_FIXES.keys()) + list(TYPO_FIXES.values())
    corrected = []
    for token in text.split():
        match = difflib.get_close_matches(token, known, n=1, cutoff=0.84)
        corrected.append(TYPO_FIXES.get(match[0], match[0]) if match else token)
    return " ".join(corrected)


def recognise_intent(text):
    """Return an intent label using transparent rule-based pattern matching."""
    t = text
    if any(word in t for word in ["help", "example", "what can you do"]):
        return "help"
    if "count" in t or "how many" in t:
        return "count"
    if "latest" in t or "newest" in t:
        return "latest"
    if any(word in t for word in ["find", "book", "title", "author", "year", "city", "design", "interaction", "usability", "hci", "norman", "krug", "shneiderman", "preece", "dix", "cooper", "johnson", "lidwell", "boston", "berkeley", "new york"]):
        return "search"
    return "clarify"


def extract_entities(text):
    """Extract year, city, author, title keyword, and category."""
    entities = {}
    year_match = re.search(r"\b(19\d{2}|20\d{2})\b", text)
    if year_match:
        entities["year"] = int(year_match.group(1))

    for city in sorted({b["city"].lower() for b in BOOKS}, key=len, reverse=True):
        if city in text:
            entities["city"] = city

    for book in BOOKS:
        if book["author"].lower() in text:
            entities["author"] = book["author"]
        if book["title"].lower() in text:
            entities["title"] = book["title"]
        if book["category"].lower() in text:
            entities["category"] = book["category"]

    # Partial title matching and author surnames.
    if "title" not in entities:
        for book in BOOKS:
            for token in re.findall(r"\b[a-z]+\b", book["title"].lower()):
                if len(token) > 4 and re.search(r"\b" + re.escape(token) + r"\b", text):
                    entities["title_keyword"] = token
                    break
            if "title_keyword" in entities:
                break

    if "author" not in entities:
        for book in BOOKS:
            surname = book["author"].split()[-1].lower()
            if re.search(r"\b" + re.escape(surname) + r"\b", text):
                entities["author"] = book["author"]
                break
    return entities


def run_nli(query):
    """Normalise input, recognise intent, extract entities, and respond."""
    cleaned = normalise(query)
    intent = recognise_intent(cleaned)
    entities = extract_entities(cleaned)

    if intent == "help":
        return (
            "You can ask things like:\n"
            "• Find books by Don Norman\n"
            "• Show HCI books published in 2016\n"
            "• Which books are from Boston?\n"
            "• Find Design of Everyday Things\n"
            "• How many books are in the database?\n"
            "• Show the latest book\n"
            "Try synonyms such as writer for author, place for city, or display for find."
        )

    if intent == "count":
        if entities:
            matches = filter_books(entities)
            return f"I found {len(matches)} matching book(s)." if matches else "No books match those details."
        return f"There are {len(BOOKS)} books in the database."

    if intent == "latest":
        latest_year = max(book["year"] for book in BOOKS)
        matches = [b for b in BOOKS if b["year"] == latest_year]
        return "Latest publication(s):\n" + format_books(matches)

    if intent == "clarify":
        return (
            "I’m not sure what you want to do yet. Would you like to search for a book, "
            "find an author, filter by year or city, count books, or see help?"
        )

    if intent == "search":
        if not entities:
            return (
                "I can search the database, but I need one more detail. "
                "Please provide a title, author, year, city, or category. "
                "For example: 'Find books by Don Norman'."
            )
        matches = filter_books(entities)
        if matches:
            return f"I found {len(matches)} matching book(s):\n\n{format_books(matches)}"
        return (
            "No matching books were found. Check the spelling or try a broader query. "
            "You can type HELP to see examples."
        )

    return "I could not understand that request. Type HELP for examples."


def filter_books(entities):
    results = BOOKS[:]
    for key, value in entities.items():
        if key == "title_keyword":
            results = [b for b in results if value in b["title"].lower()]
        elif key == "title":
            results = [b for b in results if b["title"].lower() == value.lower()]
        elif key == "author":
            results = [b for b in results if b["author"].lower() == value.lower()]
        elif key == "year":
            results = [b for b in results if b["year"] == value]
        elif key == "city":
            results = [b for b in results if b["city"].lower() == value.lower()]
        elif key == "category":
            results = [b for b in results if b["category"].lower() == value.lower()]
    return results


def format_books(books):
    if not books:
        return "No books found."
    lines = []
    for b in books:
        lines.append(
            f"• {b['title']} — {b['author']} ({b['year']}); "
            f"City: {b['city']}; Category: {b['category']}"
        )
    return "\n".join(lines)


class BookNLI:
    def __init__(self, parent):
        self.parent = parent
        self.parent.title("Natural Language Interface — Book Database")
        self.parent.geometry("900x620")
        self.parent.configure(bg="#f2f5f9")

        header = tk.Frame(parent, bg="#23364d")
        header.pack(fill="x")
        tk.Label(header, text="BOOK FINDER", bg="#23364d", fg="white",
                 font=("Arial", 17, "bold")).pack(anchor="w", padx=18, pady=(14, 3))
        tk.Label(header, text="Ask in ordinary language — no special commands required",
                 bg="#23364d", fg="#d9e5f2", font=("Arial", 10)).pack(anchor="w", padx=18, pady=(0, 14))

        main = ttk.Frame(parent, padding=14)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="Your question:").pack(anchor="w")
        self.query_entry = ttk.Entry(main, font=("Arial", 12))
        self.query_entry.pack(fill="x", pady=(5, 8), ipady=5)
        self.query_entry.bind("<Return>", lambda e: self.ask())

        button_row = ttk.Frame(main)
        button_row.pack(fill="x", pady=(0, 10))
        ttk.Button(button_row, text="Ask", command=self.ask).pack(side="left")
        ttk.Button(button_row, text="Show all books", command=self.show_all).pack(side="left", padx=6)
        ttk.Button(button_row, text="Help / Examples", command=self.show_help).pack(side="left")

        ttk.Label(main, text="System response:").pack(anchor="w")
        self.output = tk.Text(main, wrap="word", height=18, font=("Arial", 10),
                              bg="white", fg="#20252b", padx=10, pady=10,
                              relief="solid", bd=1)
        self.output.pack(fill="both", expand=True, pady=(5, 8))
        self.output.configure(state="disabled")

        self.pipeline_label = ttk.Label(main, text="Pipeline: Normalisation → Intent → Entities → Response")
        self.pipeline_label.pack(anchor="w")

        self._write(
            "Hello! Ask me about books by author, year, city, title, or category.\n"
            "Example: “Show books written by Don Norman” or “Find HCI books from 2016.”"
        )

    def _write(self, text):
        self.output.configure(state="normal")
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text)
        self.output.configure(state="disabled")

    def ask(self):
        query = self.query_entry.get().strip()
        if not query:
            self._write("Please type a question. For example: Find books by Don Norman.")
            return
        cleaned = normalise(query)
        intent = recognise_intent(cleaned)
        entities = extract_entities(cleaned)
        response = run_nli(query)
        self.pipeline_label.config(
            text=f"Normalised: {cleaned}   |   Intent: {intent}   |   Entities: {entities or 'None detected'}"
        )
        self._write(response)

    def show_all(self):
        self._write(f"Book database ({len(BOOKS)} books):\n\n{format_books(BOOKS)}")
        self.pipeline_label.config(text="Intent: list all records | Entities: none")

    def show_help(self):
        self._write(run_nli("help"))
        self.pipeline_label.config(text="Intent: help | Entities: none")


# ============================================================
# LAUNCHER: OPEN EITHER COMPONENT
# ============================================================

def main():
    root = tk.Tk()
    root.title("HCI Assignment Launcher")
    root.geometry("560x300")
    root.configure(bg="#edf1f5")

    tk.Label(root, text="HCI SIMULATION LAB", font=("Arial", 18, "bold"),
             bg="#edf1f5", fg="#23364d").pack(pady=(25, 8))
    tk.Label(root, text="Choose a component to run", font=("Arial", 11),
             bg="#edf1f5", fg="#526273").pack(pady=(0, 18))

    def open_memory():
        win = tk.Toplevel(root)
        MemorySimulator(win)

    def open_nli():
        win = tk.Toplevel(root)
        BookNLI(win)

    ttk.Button(root, text="1. STM / LTM Memory Simulation", command=open_memory).pack(fill="x", padx=70, pady=6)
    ttk.Button(root, text="2. Natural Language Book Finder", command=open_nli).pack(fill="x", padx=70, pady=6)
    ttk.Button(root, text="Exit", command=root.destroy).pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()
