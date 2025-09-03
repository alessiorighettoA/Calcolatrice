
import tkinter as tk
from tkinter import colorchooser

def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = str(eval(entry.get()))
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except Exception:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Errore")
    elif text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, text)



# Personalizzazione grafica
root = tk.Tk()
root.title("Calcolatrice Semplice")
root.geometry("350x450")  # Dimensioni finestra personalizzate
root.configure(bg="#e6f2ff")  # Colore di sfondo personalizzato

def cambia_colore_sfondo():
    colore = colorchooser.askcolor(title="Scegli il colore di sfondo")
    if colore[1]:
        root.configure(bg=colore[1])

def cambia_colore_pulsanti():
    colore = colorchooser.askcolor(title="Scegli il colore dei pulsanti")
    if colore[1]:
        for btn in lista_pulsanti:
            btn.configure(bg=colore[1])

def cambia_colore_display():
    colore = colorchooser.askcolor(title="Scegli il colore del display")
    if colore[1]:
        entry.configure(bg=colore[1])

# Menù
menubar = tk.Menu(root)
personalizza_menu = tk.Menu(menubar, tearoff=0)
personalizza_menu.add_command(label="Colore sfondo", command=cambia_colore_sfondo)
personalizza_menu.add_command(label="Colore pulsanti", command=cambia_colore_pulsanti)
personalizza_menu.add_command(label="Colore display", command=cambia_colore_display)
menubar.add_cascade(label="Personalizza", menu=personalizza_menu)
root.config(menu=menubar)

entry = tk.Entry(root, font=("Arial", 18, "bold"), bg="#f7f7f7", fg="#333333", justify="right")
entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=8, pady=8)

buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", "C", "=", "+"
]

button_colors = {
    "C": "#e41717",
    "=": "#66b3ff",
    "+": "#b3ff66",
    "-": "#b3ff66",
    "*": "#b3ff66",
    "/": "#b3ff66"
}

lista_pulsanti = []
for i, b in enumerate(buttons):
    color = button_colors.get(b, "#ffffff")
    btn = tk.Button(root, text=b, font=("Arial", 16), width=4, height=2, bg=color, fg="#222222", activebackground="#d9ead3")
    btn.grid(row=1 + i // 4, column=i % 4, sticky="nsew", padx=4, pady=4)
    btn.bind("<Button-1>", click)
    lista_pulsanti.append(btn)

for i in range(4):
    root.grid_columnconfigure(i, weight=1)
for i in range(5):
    root.grid_rowconfigure(i, weight=1)

root.mainloop()