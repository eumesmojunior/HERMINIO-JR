import tkinter as tk

def calcular_troco():
    if campo_dinheiro.get() == "" or campo_preco.get() == "":
        resultado.config(text="Preencha todos os campos!")
    else:
        dinheiro = float(campo_dinheiro.get())
        preco = float(campo_preco.get())
        troco = dinheiro - preco

        resultado.config(text=f"Troco: R$ {troco:.2f}")

janela = tk.Tk()
janela.title("Calculadora de Troco")
janela.geometry("350x250")

tk.Label(janela, text="Dinheiro entregue:").pack()
campo_dinheiro = tk.Entry(janela)
campo_dinheiro.pack()

tk.Label(janela, text="Preço do lanche:").pack()
campo_preco = tk.Entry(janela)
campo_preco.pack()

tk.Button(janela, text="Calcular Troco", command=calcular_troco).pack(pady=10)

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()

