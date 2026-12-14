import tkinter as tk

def dobrar_tesouro():
    if campo_moedas.get() == "":
        resultado.config(text="Preencha o campo!")
    else:
        moedas = int(campo_moedas.get())
        total = moedas * 2
        resultado.config(text=f"Você agora tem {total} moedas!")

janela = tk.Tk()
janela.title("Dobrador de Moedas")
janela.geometry("350x200")

tk.Label(janela, text="Quantidade de moedas:").pack()

campo_moedas = tk.Entry(janela)
campo_moedas.pack()

tk.Button(janela, text="Dobrar Tesouro", command=dobrar_tesouro).pack(pady=10)

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
