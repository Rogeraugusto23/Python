import tkinter as tk
from tkinter import messagebox

# ======================
# DADOS
# ======================
restaurantes = [
    {'nome': 'Praça', 'categoria': 'Japones', 'ativo': False},
    {'nome': 'PizzaHut', 'categoria': 'Pizza', 'ativo': True},
    {'nome': 'Cantina', 'categoria': 'Italiano', 'ativo': False}
]

# ======================
# FUNÇÕES
# ======================

def abrir_cadastro():
    janela_cadastro = tk.Toplevel(janela)
    janela_cadastro.title("Cadastrar Restaurante")
    janela_cadastro.geometry("300x220")

    tk.Label(janela_cadastro, text="Nome do Restaurante").pack(pady=5)
    entry_nome = tk.Entry(janela_cadastro)
    entry_nome.pack()

    tk.Label(janela_cadastro, text="Categoria").pack(pady=5)
    entry_categoria = tk.Entry(janela_cadastro)
    entry_categoria.pack()

    def salvar():
        nome = entry_nome.get()
        categoria = entry_categoria.get()

        if nome == "" or categoria == "":
            messagebox.showwarning("Atenção", "Preencha todos os campos!")
            return

        restaurantes.append({
            'nome': nome,
            'categoria': categoria,
            'ativo': False
        })

        messagebox.showinfo("Sucesso", f"Restaurante {nome} cadastrado!")
        janela_cadastro.destroy()

    tk.Button(janela_cadastro, text="Salvar", command=salvar).pack(pady=15)


def abrir_lista():
    janela_lista = tk.Toplevel(janela)
    janela_lista.title("Lista de Restaurantes")
    janela_lista.geometry("450x300")

    lista = tk.Listbox(janela_lista, width=60)
    lista.pack(pady=10)

    lista.insert(tk.END, "NOME | CATEGORIA | STATUS")
    lista.insert(tk.END, "-" * 50)

    for restaurante in restaurantes:
        status = "Ativo" if restaurante['ativo'] else "Inativo"
        lista.insert(
            tk.END,
            f"{restaurante['nome']} | {restaurante['categoria']} | {status}"
        )


def abrir_alternar_estado():
    janela_alt = tk.Toplevel(janela)
    janela_alt.title("Ativar / Desativar Restaurante")
    janela_alt.geometry("320x200")

    tk.Label(janela_alt, text="Nome do Restaurante").pack(pady=5)
    entry_nome = tk.Entry(janela_alt)
    entry_nome.pack()

    def alternar():
        nome = entry_nome.get()
        encontrado = False

        for restaurante in restaurantes:
            if restaurante['nome'].lower() == nome.lower():
                restaurante['ativo'] = not restaurante['ativo']
                status = "ativado" if restaurante['ativo'] else "desativado"
                messagebox.showinfo(
                    "Sucesso",
                    f"O restaurante {restaurante['nome']} foi {status}"
                )
                encontrado = True
                break

        if not encontrado:
            messagebox.showerror("Erro", "Restaurante não encontrado!")

        janela_alt.destroy()

    tk.Button(janela_alt, text="Alternar Estado", command=alternar).pack(pady=15)


def sair():
    janela.destroy()

# ======================
# JANELA PRINCIPAL
# ======================

janela = tk.Tk()
janela.title("Sistema de Restaurantes")
janela.geometry("400x350")

tk.Label(
    janela,
    text="🍽️ Sistema de Restaurantes",
    font=("Arial", 16, "bold")
).pack(pady=20)

tk.Button(
    janela,
    text="Cadastrar Restaurante",
    width=30,
    command=abrir_cadastro
).pack(pady=5)

tk.Button(
    janela,
    text="Listar Restaurantes",
    width=30,
    command=abrir_lista
).pack(pady=5)

tk.Button(
    janela,
    text="Ativar / Desativar Restaurante",
    width=30,
    command=abrir_alternar_estado
).pack(pady=5)

tk.Button(
    janela,
    text="Sair",
    width=30,
    command=sair
).pack(pady=20)

janela.mainloop()
