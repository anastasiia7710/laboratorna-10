# laboratorna-10
## ТЕМА:Python. Проєктування програм з графічним інтерфейсом користувача за допомогою модуля tkinter. Віджети та їх властивості. Опрацювання подій.
## МЕТА: навчитися опрацьовувати події
## Завдання_1. Проект «Функція». Метод grid()
```javascript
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
```
## Завдання_2. Проект «Трикутник». Розробити проект для обчислення значень вказаних елементів трикутника, заданого величинами його сторін. Дано сторони a, b, і c. Метод place()
```javascript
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
```
## Завдання_3. Проект «Сума». Метод grid()
```javascript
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
```
    e.bind("<FocusOut>", remove_highlight)

root.mainloop()
