import tkinter as tk

def gerar_cracha():
    nome = campo_nome.get()
    classe = campo_classe.get()

    if nome == "" or classe == "":
        resultado.config(text="Preencha todos os campos!")
    else:
        resultado.config(text=f"Herói: {nome} | Classe: {classe}")

janela = tk.Tk()
janela.title("Crachá Digital do Herói")
janela.geometry("350x250")

tk.Label(janela, text="Nome do herói:").pack()
campo_nome = tk.Entry(janela)
campo_nome.pack()

tk.Label(janela, text="Classe:").pack()
campo_classe = tk.Entry(janela)
campo_classe.pack()

tk.Button(janela, text="Gerar Crachá", command=gerar_cracha).pack(pady=10)

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
