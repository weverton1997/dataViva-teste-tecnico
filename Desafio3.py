import tkinter as tk
from tkinter import messagebox

def encontrar_duplicado(lista):
    """
    Lógica Principal: Usa um conjunto (set) para rastrear números já vistos.
    A busca em um set tem complexidade O(1)
    """
    vistos = set()
    for num in lista:
        if num in vistos:
            return num  # Retorna o primeiro número que se repete
        vistos.add(num) # Adiciona o número ao conjunto de 'rastreados'
    return None # Retorna None se todos os números forem únicos

def processar():
    """
    Função de Interface: Faz a ponte entre o que o usuário digita e a lógica.
    """
    try:
        # 1. Captura o texto, remove vírgulas e divide em uma lista de strings
        entrada_bruta = entry_numeros.get().replace(",", " ").split()
        
        # 2. Converte as strings em números inteiros (List Comprehension)
        numeros = [int(n) for n in entrada_bruta]
        
        # 3. Chama a função lógica
        duplicado = encontrar_duplicado(numeros)
        
        # 4. Atualiza a interface visual com base no resultado
        if duplicado is not None:
            # Caso encontre duplicado: muda cores para alerta (Laranja)
            label_res.config(text=f"Duplicado encontrado: {duplicado}", fg="#e67e22", bg="#fff5e6")
            card_res.config(highlightbackground="#e67e22", bg="#fff5e6")
        else:
            # Caso não encontre: volta para o visual neutro (Cinza/Branco)
            label_res.config(text="Nenhum duplicado encontrado", fg="#7f8c8d", bg="#f9f9f9")
            card_res.config(highlightbackground="#dcdcdc", bg="#f9f9f9")
            
    except ValueError:
        # Tratamento de erro caso o usuário digite letras em vez de números
        messagebox.showerror("Erro de Entrada", "Por favor, use apenas números (ex: 1, 2, 3).")

# --- Configuração da Interface Gráfica (GUI) ---

root = tk.Tk()
root.title("Duplicate Finder Pro")
root.geometry("400x350")
root.configure(bg="#ffffff") # Fundo da janela principal

# Cabeçalho
tk.Label(root, text="Encontrar Duplicados", font=("Helvetica", 14, "bold"), 
         bg="#ffffff", fg="#2c3e50").pack(pady=20)

# Instrução e Campo de Entrada
tk.Label(root, text="Insira os números abaixo:", font=("Helvetica", 10), 
         bg="#ffffff", fg="#95a5a6").pack()

entry_numeros = tk.Entry(root, font=("Helvetica", 12), justify='center', bd=0, 
                         bg="#f2f2f2", highlightthickness=1)
entry_numeros.config(highlightbackground="#dcdcdc") # Borda cinza clara
entry_numeros.pack(pady=10, ipady=8, ipadx=20)
entry_numeros.insert(0, "1, 2, 3, 4, 2, 5") # Valor exemplo inicial

# Botão de Ação
# O comando 'command=processar' liga o clique à nossa função de lógica
btn_verificar = tk.Button(root, text="ANALISAR LISTA", command=processar, bg="#34495e", 
                          fg="white", font=("Helvetica", 10, "bold"), bd=0, 
                          cursor="hand2", padx=20, pady=10)
btn_verificar.pack(pady=15)

# Container (Card) para exibir o resultado
bg_card = "#f9f9f9" # Cor inicial do card
card_res = tk.Frame(root, bg=bg_card, highlightthickness=2, highlightbackground="#dcdcdc")
card_res.pack(pady=10, padx=40, fill="x")

# Texto dentro do card de resultado
label_res = tk.Label(card_res, text="Aguardando entrada...", 
                     font=("Helvetica", 11, "italic"), bg=bg_card, fg="#bdc3c7")
label_res.pack(pady=15)

# Mantém a janela aberta e escutando eventos
root.mainloop()