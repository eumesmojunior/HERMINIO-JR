import tkinter as tk

def calcular_dias():
    if campo_nome.get() == "" or campo_idade.get() == "":
        resultado.config(text="Preencha todos os campos!")
    else:
        nome = campo_nome.get()
        idade = int(campo_idade.get())
        dias = idade * 365

        resultado.config(text=f"{nome}, você já viveu aproximadamente {dias} dias!")

janela = tk.Tk()
janela.title("Calculadora de Dias Vividos")
janela.geometry("450x250")

tk.Label(janela, text="Nome:").pack()
campo_nome = tk.Entry(janela)
campo_nome.pack()

tk.Label(janela, text="Idade:").pack()
campo_idade = tk.Entry(janela)
campo_idade.pack()

tk.Button(janela, text="Calcular", command=calcular_dias).pack(pady=10)

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
