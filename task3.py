import tkinter as tk
import tkinter as ttk

w = tk.Tk()
w.title("Решатель задач")
w.resizable(False,False)
dist_help = ttk.Label(w,text="расстояние")
dist = ttk.Entry(w)

velo_help = ttk.Label(w,text="скорость")
velo = ttk.Entry(w)
def solve():
    S = int(dist.get())
    V = int(velo.get())
    t= S/V
    time['text'] = "ответ" + str(t)
    
enter = ttk.Button(w,text="решить",width=20, command=solve)
time = ttk.Label(w, text="ответ:")

dist_help.grid(column=0, row=0)
dist.grid(column=0, row=1)
velo_help.grid(column=1, row=0)
velo.grid(column=1, row=1)
enter.grid(column=0, row=2, columnspan=2)
time.grid(row=3, column=0, columnspan=2, sticky="W")

w.mainloop()