import tkinter as tk

ouro = 50

def comprar():
    if campo_item.get() == "" or campo_preco.get() == "":
        resultado.config(text="Preencha todos os campos!")
    else:
        item = campo_item.get()
        preco = int(campo_preco.get())

        if ouro >= preco:
            resultado.config(text=f"Você comprou {item}! Ouro restante: {ouro - preco}")
        else:
            resultado.config(text=f"Ouro insuficiente para comprar {item}!")

janela = tk.Tk()
janela.title("Loja da Taverna")
janela.geometry("450x250")

tk.Label(janela, text="Ouro disponível: 50").pack(pady=5)

tk.Label(janela, text="Nome do item:").pack()
campo_item = tk.Entry(janela)
campo_item.pack()

tk.Label(janela, text="Preço do item:").pack()
campo_preco = tk.Entry(janela)
campo_preco.pack()

tk.Button(janela, text="Comprar", command=comprar).pack(pady=10)

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
