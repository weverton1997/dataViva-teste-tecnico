import tkinter as tk
from tkinter import ttk

def rodar_fizzbuzz(tree):
    for i in range(1, 101):
        if i % 15 == 0:
            tree.insert("", "end", values=(i, "FizzBuzz"), tags=("fizzbuzz",))
        elif i % 3 == 0:
            tree.insert("", "end", values=(i, "Fizz"), tags=("fizz",))
        elif i % 5 == 0:
            tree.insert("", "end", values=(i, "Buzz"), tags=("buzz",))
        else:
            tree.insert("", "end", values=(i, "-"), tags=("num",))

# Configuração da Janela Principal
root = tk.Tk()
root.title("FizzBuzz Clean UI")
root.geometry("400x500")
root.configure(bg="#f0f0f0")

# Estilo da Tabela
style = ttk.Style()
style.configure("Treeview", rowheight=25, font=("Segoe UI", 10))
style.configure("Treeview.Heading", font=("Segoe UI Bold", 11))

# Container da Tabela e Scrollbar
frame = ttk.Frame(root)
frame.pack(pady=20, padx=20, fill="both", expand=True)

tree = ttk.Treeview(frame, columns=("Num", "Resultado"), show="headings", height=15)
tree.heading("Num", text="Número")
tree.heading("Resultado", text="Output")
tree.column("Num", width=80, anchor="center")
tree.column("Resultado", width=200, anchor="center")

# Cores e Tags para limpeza visual
tree.tag_configure("fizzbuzz", foreground="#8e44ad", font=("Segoe UI Bold", 10)) # Roxo
tree.tag_configure("fizz", foreground="#27ae60")  # Verde
tree.tag_configure("buzz", foreground="#2980b9")  # Azul
tree.tag_configure("num", foreground="#7f8c8d")  # Cinza suave

# Scrollbar lateral
scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
tree.configure(yscroll=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Executar
rodar_fizzbuzz(tree)
root.mainloop()