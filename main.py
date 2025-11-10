import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import json
import os


class HalalMenuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Halal Foods Menu")
        self.root.geometry("900x650")
        self.root.configure(bg="white")

        # Load data
        try:
            with open("menu_data.json", "r", encoding="utf-8") as f:
                self.menu_items = json.load(f)
        except Exception as e:
            messagebox.showerror("Error", f"Cannot load menu_data.json:\n{e}")
            self.menu_items = []

        # Keep images alive
        self._photos = {}

        # Search bar
        top = tk.Frame(self.root, bg="white")
        top.pack(fill="x", pady=(10, 0), padx=10)
        tk.Label(top, text="Search:", bg="white").pack(side="left")
        self.search_var = tk.StringVar()
        entry = tk.Entry(top, textvariable=self.search_var)
        entry.pack(side="left", padx=(5, 10))
        entry.bind("<Return>", lambda e: self.display_items())
        tk.Button(top, text="Search", command=self.display_items,
                  bg="#0b8043", fg="white", padx=10).pack(side="left")

        # Categories
        self.categories = ["All"] + sorted({i.get("category", "Other")
                                            for i in self.menu_items})
        cat_frame = tk.Frame(self.root, bg="white")
        cat_frame.pack(fill="x", padx=10, pady=10)
        self.cat_buttons = []
        for cat in self.categories:
            b = tk.Button(cat_frame, text=cat,
                          command=lambda c=cat: self.set_category(c),
                          bg="#efefef", padx=8, pady=4)
            b.pack(side="left", padx=4)
            self.cat_buttons.append(b)
        self.current_category = "All"
        self._highlight_category()

        # Scroll area
        container = tk.Frame(self.root, bg="white")
        container.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        canvas = tk.Canvas(container, bg="white")
        scrollbar = ttk.Scrollbar(container, orient="vertical",
                                  command=canvas.yview)
        self.items_frame = tk.Frame(canvas, bg="white")
        self.items_frame.bind(
            "<Configure>", lambda e: canvas.configure(
                scrollregion=canvas.bbox("all"))
        )
        canvas.create_window((0, 0), window=self.items_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.display_items()

    # ---------- functions ----------

    def set_category(self, cat):
        self.current_category = cat
        self._highlight_category()
        self.display_items()

    def _highlight_category(self):
        for b in self.cat_buttons:
            if b.cget("text") == self.current_category:
                b.configure(bg="#0b8043", fg="white")
            else:
                b.configure(bg="#efefef", fg="black")

    def display_items(self):
        for w in self.items_frame.winfo_children():
            w.destroy()

        q = self.search_var.get().lower().strip()
        for item in self.menu_items:
            if self.current_category != "All" and \
               item.get("category") != self.current_category:
                continue
            if q and q not in (item.get("name", "").lower() +
                               item.get("description", "").lower()):
                continue

            frame = tk.Frame(self.items_frame, bg="#fbfbfb",
                             bd=1, relief="solid")
            frame.pack(fill="x", pady=6)

            # Image
            img_path = item.get("image", "")
            if os.path.exists(img_path):
                try:
                    im = Image.open(img_path)
                    im.thumbnail((120, 120))
                    photo = ImageTk.PhotoImage(im)
                    self._photos[img_path] = photo
                    tk.Label(frame, image=photo, bg="#fbfbfb").pack(
                        side="left", padx=10, pady=10)
                except Exception:
                    tk.Label(frame, text="[Image error]",
                             bg="#fbfbfb").pack(side="left", padx=10, pady=10)
            else:
                tk.Label(frame, text="[No Image]",
                         bg="#fbfbfb").pack(side="left", padx=10, pady=10)

            # Info area
            info = tk.Frame(frame, bg="#fbfbfb")
            info.pack(side="left", fill="both", expand=True, padx=10, pady=10)
            tk.Label(info, text=item.get("name", "Unnamed"),
                     font=("Helvetica", 14, "bold"), bg="#fbfbfb").pack(anchor="w")
            tk.Label(info, text=item.get("description", ""),
                     wraplength=540, justify="left", bg="#fbfbfb").pack(anchor="w", pady=(4, 6))
            bottom = tk.Frame(info, bg="#fbfbfb")
            bottom.pack(fill="x")
            tk.Label(bottom,
                     text=f"${item.get('price', 0):.2f}",
                     font=("Helvetica", 12, "bold"),
                     fg="#0b8043", bg="#fbfbfb").pack(side="left")
            tk.Button(bottom, text="Details",
                      command=lambda it=item: self.show_details(it),
                      bg="#0b8043", fg="white", padx=8).pack(side="right")

    def show_details(self, item):
        text = (
            f"{item.get('name')}\n\n"
            f"Category: {item.get('category')}\n"
            f"Price: ${item.get('price', 0):.2f}\n\n"
            f"{item.get('description')}"
        )
        messagebox.showinfo("Item Details", text)


if __name__ == "__main__":
    root = tk.Tk()
    HalalMenuApp(root)
    root.mainloop()
