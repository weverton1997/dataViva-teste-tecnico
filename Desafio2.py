import tkinter as tk
from tkinter import font

def verificar():
    palavra = entry.get().strip().lower()
    if not palavra:
        label_resultado.config(text="Digite algo...", fg="#7f8c8d")
        return
        
    # Lógica do Palíndromo
    if palavra == palavra[::-1]:
        label_resultado.config(text=f"'{palavra}' é um palíndromo! ✓", fg="#27ae60")
    else:
        label_resultado.config(text=f"'{palavra}' não é um palíndromo. ✗", fg="#e74c3c")

# Configuração da Janela
root = tk.Tk()
root.title("Clean Palindrome")
root.geometry("400x250")
root.configure(bg="#ffffff") # Fundo branco limpo

# Fontes
font_title = font.Font(family="Helvetica", size=16, weight="bold")
font_ui = font.Font(family="Helvetica", size=12)

# Elementos da Interface
tk.Label(root, text="Verificador de Palíndromo", bg="#ffffff", fg="#2c3e50", font=font_title).pack(pady=20)

entry = tk.Entry(root, font=font_ui, justify='center', bd=0, bg="#f2f2f2", highlightthickness=1, highlightbackground="#dcdcdc")
entry.pack(pady=10, ipady=8, ipadx=10)
entry.bind("<KeyRelease>", lambda event: verificar()) # Verifica enquanto você digita!

label_resultado = tk.Label(root, text="", bg="#ffffff", font=font_ui)
label_resultado.pack(pady=20)

# Iniciar
entry.focus_set()
root.mainloop()
 