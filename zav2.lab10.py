import tkinter as tk
from tkinter import messagebox


def calculate_triangle(event=None):
    try:
        a = float(entry_a.get().replace(",", "."))
        b = float(entry_b.get().replace(",", "."))
        c = float(entry_c.get().replace(",", "."))

        if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
            p = (a + b + c) / 2                                # півпериметр
            s = (p * (p - a) * (p - b) * (p - c)) ** 0.5       # площа (Герон)
            r = s / p                                          # радіус вписаного кола
            m_b = 0.5 * (2 * a ** 2 + 2 * c ** 2 - b ** 2) ** 0.5  # медіана до сторони b

            entry_r.delete(0, tk.END)
            entry_r.insert(0, "%.4f" % r)
            entry_m.delete(0, tk.END)
            entry_m.insert(0, "%.4f" % m_b)
        else:
            messagebox.showerror("Помилка", "Трикутник із заданими сторонами не існує!")
    except ValueError:
        messagebox.showerror("Помилка", "Введіть числові значення для сторін трикутника!")


def highlight_active(event):
    event.widget.configure(bg="yellow")


def remove_highlight(event):
    event.widget.configure(bg="white")


root = tk.Tk()
root.title("Трикутник (варіант 5)")
root.geometry("400x280")

label_a = tk.Label(root, text="Сторона a, см:")
label_a.place(x=20, y=20)
entry_a = tk.Entry(root)
entry_a.place(x=160, y=20)
entry_a.insert(0, "17.7")

label_b = tk.Label(root, text="Сторона b, см:")
label_b.place(x=20, y=50)
entry_b = tk.Entry(root)
entry_b.place(x=160, y=50)
entry_b.insert(0, "15.8")

label_c = tk.Label(root, text="Сторона c, см:")
label_c.place(x=20, y=80)
entry_c = tk.Entry(root)
entry_c.place(x=160, y=80)
entry_c.insert(0, "12.1")

button_calculate = tk.Button(root, text="Обчислити", bg="#030ffc", fg="white")
button_calculate.place(x=160, y=120)

label_r = tk.Label(root, text="Радіус вписаного r:")
label_r.place(x=20, y=170)
entry_r = tk.Entry(root)
entry_r.place(x=160, y=170)

label_m = tk.Label(root, text="Медіана m_b:")
label_m.place(x=20, y=200)
entry_m = tk.Entry(root)
entry_m.place(x=160, y=200)

button_calculate.bind("<Button-1>", calculate_triangle)
button_calculate.bind_all("<Return>", calculate_triangle)
for e in (entry_a, entry_b, entry_c):
    e.bind("<FocusIn>", highlight_active)
    e.bind("<FocusOut>", remove_highlight)
entry_a.focus()

root.mainloop()
