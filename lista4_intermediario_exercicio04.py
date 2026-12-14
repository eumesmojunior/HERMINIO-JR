import tkinter as tk

def atacar():
    if campo_ataque.get() == "" or campo_dano.get() == "":
        resultado.config(text="Preencha todos os campos!")
    else:
        ataque = campo_ataque.get()
        dano = int(campo_dano.get())
        dano_total = dano * 3

        resultado.config(text=f"O golpe {ataque} causou {dano_total} de dano crítico!")

janela = tk.Tk()
janela.title("Golpe Crítico da Estrela Ninja")
janela.geometry("450x250")

tk.Label(janela, text="Nome do ataque:").pack()
campo_ataque = tk.Entry(janela)
campo_ataque.pack()

tk.Label(janela, text="Dano base:").pack()
campo_dano = tk.Entry(janela)
campo_dano.pack()

tk.Button(janela, text="Atacar Chefão", command=atacar).pack(pady=10)

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()