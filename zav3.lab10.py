import tkinter as tk
from tkinter import messagebox
import math

# Варіант 5:  S = sum_{k=1}^{9} (sin(2kx) + 0.2) / (2k + 5)

def calculate_sum(event=None):
    try:
        x = float(x_var.get().replace(",", "."))
        s = 0
        for k in range(1, 10):
            s += (math.sin(2 * k * x) + 0.2) / (2 * k + 5)
        sum_var.set("%.6f" % s)
    except ValueError:
        messagebox.showerror("Помилка", "Введіть числове значення x!")


root = tk.Tk()
root.title("Сума (варіант 5)")
root.geometry("420x220")

x_var = tk.StringVar(value="1")
sum_var = tk.StringVar()

tk.Label(root, text="S = Σ (sin(2kx) + 0.2) / (2k + 5),  k = 1..9",
         font="Arial 11 bold").grid(row=0, column=0, columnspan=2, padx=10, pady=10)

tk.Label(root, text="Введіть x:").grid(row=1, column=0, padx=10, pady=10, sticky="e")
entry_x = tk.Entry(root, textvariable=x_var)
entry_x.grid(row=1, column=1, padx=10, pady=10)
entry_x.focus()

button = tk.Button(root, text="Обчислити")
button.grid(row=2, column=0, columnspan=2, padx=10, pady=10)

tk.Label(root, text="Сума S:").grid(row=3, column=0, padx=10, pady=10, sticky="e")
entry_s = tk.Entry(root, textvariable=sum_var)
entry_s.grid(row=3, column=1, padx=10, pady=10)

button.bind("<Button-1>", calculate_sum)
root.bind("<Return>", calculate_sum)
entry_x.bind("<FocusIn>", lambda e: e.widget.configure(bg="yellow"))
entry_x.bind("<FocusOut>", lambda e: e.widget.configure(bg="white"))

root.mainloop()
