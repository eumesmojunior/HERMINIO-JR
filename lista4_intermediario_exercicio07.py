import tkinter as tk

def verificar_acesso():
    if campo_nome.get() == "" or campo_idade.get() == "":
        resultado.config(text="Preencha todos os campos!", fg="black")
    else:
        nome = campo_nome.get()
        idade = int(campo_idade.get())

        if idade >= 14:
            resultado.config(text=f"Acesso liberado, {nome}!", fg="green")
        else:
            resultado.config(text=f"Acesso negado, {nome}! Idade mínima: 14 anos.", fg="red")

janela = tk.Tk()
janela.title("Catraca da Guilda de Robótica")
janela.geometry("450x250")

tk.Label(janela, text="Nome:").pack()
campo_nome = tk.Entry(janela)
campo_nome.pack()

tk.Label(janela, text="Idade:").pack()
campo_idade = tk.Entry(janela)
campo_idade.pack()

tk.Button(janela, text="Verificar Acesso", command=verificar_acesso).pack(pady=10)

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
