import tkinter as tk
from tkinter import messagebox

def validar_parenteses(texto):
    pilha = []
    # Dicionário que mapeia o fechamento com sua respectiva abertura
    mapeamento = {')': '(', ']': '[', '}': '{'}

    for caractere in texto:
        if caractere in mapeamento.values():
            # Se for abertura, empilha
            pilha.append(caractere)
        elif caractere in mapeamento.keys():
            # Se for fechamento, verifica se a pilha está vazia ou se o topo não combina
            if not pilha or pilha.pop() != mapeamento[caractere]:
                return False
        # Ignora outros caracteres (como espaços)
    
    # Se a pilha estiver vazia ao final, todos foram fechados corretamente
    return len(pilha) == 0

def verificar_ui():
    """ Captura a entrada da UI e atualiza os elementos visuais. """
    string_teste = entry_texto.get().strip()
    
    if not string_teste:
        label_status.config(text="Insira uma sequência!", fg="#7f8c8d")
        return

    e_valido = validar_parenteses(string_teste)

    if e_valido:
        label_status.config(text="✓ Sequência Válida", fg="#27ae60")
        card.config(highlightbackground="#27ae60", bg="#f0fff4")
        label_status.config(bg="#f0fff4")
    else:
        label_status.config(text="✗ Sequência Inválida", fg="#e74c3c")
        card.config(highlightbackground="#e74c3c", bg="#fff5f5")
        label_status.config(bg="#fff5f5")

# --- Configuração da Interface ---
root = tk.Tk()
root.title("Validator Pro")
root.geometry("450x350")
root.configure(bg="#ffffff")

# Título Principal
tk.Label(root, text="Validador de Parênteses", font=("Helvetica", 14, "bold"), 
         bg="#ffffff", fg="#2c3e50").pack(pady=20)

# Input
tk.Label(root, text="Exemplo: {[()]} ou {[(])}", font=("Helvetica", 9), 
         bg="#ffffff", fg="#95a5a6").pack()
entry_texto = tk.Entry(root, font=("Consolas", 14), justify='center', bd=0, 
                        bg="#f2f2f2", highlightthickness=1)
entry_texto.config(highlightbackground="#dcdcdc")
entry_texto.pack(pady=10, ipady=8, ipadx=30)
entry_texto.insert(0, "{[()]}")

# Botão com efeito "Clean"
btn = tk.Button(root, text="VERIFICAR ESTRUTURA", command=verificar_ui, bg="#3498db", 
                fg="white", font=("Helvetica", 10, "bold"), bd=0, cursor="hand2", 
                padx=20, pady=10)
btn.pack(pady=20)

# Card de Feedback
card = tk.Frame(root, bg="#f9f9f9", highlightthickness=2, highlightbackground="#dcdcdc")
card.pack(pady=10, padx=50, fill="x")

label_status = tk.Label(card, text="Aguardando análise...", font=("Helvetica", 12, "bold"), 
                        bg="#f9f9f9", fg="#bdc3c7")
label_status.pack(pady=15)

root.mainloop()