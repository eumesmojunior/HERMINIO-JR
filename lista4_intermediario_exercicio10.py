import tkinter as tk

fila = []

def entrar_na_fila():
    nome = campo_nome.get()

    if nome == "":
        resultado.config(text="Preencha o campo!")
    else:
        fila.append(nome)
        campo_nome.delete(0, tk.END)

        resultado.config(
            text=f"Total de pessoas: {len(fila)}\nFila: {', '.join(fila)}"
        )

janela = tk.Tk()
janela.title("Fila da Cantina")
janela.geometry("450x250")

tk.Label(janela, text="Nome do aluno:").pack()

campo_nome = tk.Entry(janela)
campo_nome.pack()

tk.Button(janela, text="Entrar na Fila", command=entrar_na_fila).pack(pady=10)

resultado = tk.Label(janela, text="Total de pessoas: 0", wraplength=400)
resultado.pack()

janela.mainloop()
