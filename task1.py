import tkinter as tk
import random

def throw():
    res = random.randint(1,6)
    t.delete(0,'end')
    t.insert(0,str(res))

w = tk.Tk()
w.resizable(False,False)
w.title("Бросатель кубиков")

b = tk.Button(w, text="бросить кубик", command=throw)
b.pack()

t = tk.Entry(w, width='60')
t.pack()

w.mainloop()