import tkinter as tk
from tkinter import messagebox
import math


def calculate(event=None):
    try:
        a = float(entry_a.get().replace(",", "."))
        b = float(entry_b.get().replace(",", "."))
        c = float(entry_c.get().replace(",", "."))

        # f = ctg(c) + sqrt(c/b + a)
        f = 1 / math.tan(c) + math.sqrt(c / b + a)
        result.set("%.4f" % f)
    except ValueError:
        messagebox.showerror("Помилка", "Введіть числові значення a, b, c, "
                                        "причому c/b + a має бути ≥ 0!")
    except ZeroDivisionError:
        messagebox.showerror("Помилка", "Ділення на нуль (b = 0 або tg c = 0)!")


def highlight_active(event):
    event.widget.configure(bg="yellow")


def remove_highlight(event):
    event.widget.configure(bg="white")


root = tk.Tk()
root.title("Функція (варіант 5)")
root.geometry("380x260")

result = tk.StringVar()

tk.Label(root, text="f = ctg c + √(c/b + a)", font="Arial 12 bold").grid(
    row=0, column=0, columnspan=2, padx=10, pady=10)

tk.Label(root, text="a =").grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_a = tk.Entry(root)
entry_a.grid(row=1, column=1, padx=10, pady=5)
entry_a.insert(0, "4")

tk.Label(root, text="b =").grid(row=2, column=0, padx=10, pady=5, sticky="e")
entry_b = tk.Entry(root)
entry_b.grid(row=2, column=1, padx=10, pady=5)
entry_b.insert(0, "3.2")

tk.Label(root, text="c =").grid(row=3, column=0, padx=10, pady=5, sticky="e")
entry_c = tk.Entry(root)
entry_c.grid(row=3, column=1, padx=10, pady=5)
entry_c.insert(0, "0.1")

button = tk.Button(root, text="Обчислити")
button.grid(row=4, column=0, columnspan=2, padx=10, pady=10)

tk.Label(root, text="f =").grid(row=5, column=0, padx=10, pady=5, sticky="e")
entry_f = tk.Entry(root, textvariable=result)
entry_f.grid(row=5, column=1, padx=10, pady=5)

button.bind("<Button-1>", calculate)
root.bind("<Return>", calculate)
for e in (entry_a, entry_b, entry_c):
    e.bind("<FocusIn>", highlight_active)
    e.bind("<FocusOut>", remove_highlight)

root.mainloop()
