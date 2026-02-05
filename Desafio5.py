import tkinter as tk
from tkinter import ttk

def agrupar_transacoes(lista):
    """
    Lógica de Agrupamento:
    Cria um dicionário para acumular os valores.
    """
    resumo = {}
    for item in lista:
        cat = item["categoria"]
        val = item["valor"]
        
        # Se a categoria já existe no dicionário, soma o valor.
        # Caso contrário, cria a chave com o valor inicial.
        if cat in resumo:
            resumo[cat] += val
        else:
            resumo[cat] = val
    return resumo

def atualizar_ui():
    """ Processa os dados e atualiza a tabela visual. """
    # Dados de exemplo simulando uma entrada de API ou Banco de Dados
    transacoes = [
        {"categoria": "Alimentação", "valor": 10},
        {"categoria": "Transporte", "valor": 5},
        {"categoria": "Alimentação", "valor": 20},
        {"categoria": "Lazer", "valor": 50},
        {"categoria": "Saúde", "valor": 100},
        {"categoria": "Transporte", "valor": 15}
    ]
    
    # Executa a lógica de soma
    resultado = agrupar_transacoes(transacoes)
    
    # Limpa a tabela antes de inserir novos dados
    for i in tree.get_children():
        tree.delete(i)
        
    # Insere os dados agrupados na interface
    for categoria, total in resultado.items():
        tree.insert("", "end", values=(categoria, f"R$ {total:.2f}"))

# --- Configuração da Interface ---
root = tk.Tk()
root.title("DataViva - Agrupador de Dados")
root.geometry("400x450")
root.configure(bg="#ffffff")

# Cabeçalho Estilizado
header = tk.Frame(root, bg="#2c3e50", height=60)
header.pack(fill="x")
tk.Label(header, text="RESUMO DE GASTOS", font=("Helvetica", 12, "bold"), 
         bg="#2c3e50", fg="white").pack(pady=15)

# Container Principal
main_frame = tk.Frame(root, bg="#ffffff")
main_frame.pack(pady=20, padx=20, fill="both", expand=True)

# Configuração da Tabela (Treeview)
style = ttk.Style()
style.configure("Treeview", font=("Helvetica", 10), rowheight=30)
style.configure("Treeview.Heading", font=("Helvetica", 10, "bold"))

tree = ttk.Treeview(main_frame, columns=("Categoria", "Total"), show="headings", height=8)
tree.heading("Categoria", text="CATEGORIA")
tree.heading("Total", text="VALOR TOTAL")
tree.column("Categoria", anchor="w", width=180)
tree.column("Total", anchor="e", width=120)
tree.pack(fill="both", expand=True)

# Botão para Simular Processamento
btn_processar = tk.Button(root, text="AGRUPAR TRANSAÇÕES", command=atualizar_ui, 
                          bg="#27ae60", fg="white", font=("Helvetica", 10, "bold"), 
                          bd=0, cursor="hand2", padx=20, pady=10)
btn_processar.pack(pady=20)

root.mainloop()