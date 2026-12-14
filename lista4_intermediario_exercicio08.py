import tkinter as tk

def verificar_resultado():
    if campo_nota1.get() == "" or campo_nota2.get() == "":
        resultado.config(text="Preencha todos os campos!")
    else:
        nota1 = float(campo_nota1.get())
        nota2 = float(campo_nota2.get())

        media = (nota1 + nota2) / 2

        if media >= 7:
            status = "Aprovado"
        elif media >= 5:
            status = "Recuperação"
        else:
            status = "Reprovado"

        resultado.config(text=f"Média: {media:.2f} - {status}")

janela = tk.Tk()
janela.title("Boletim Escolar")
janela.geometry("350x250")

tk.Label(janela, text="Nota 1:").pack()
campo_nota1 = tk.Entry(janela)
campo_nota1.pack()

tk.Label(janela, text="Nota 2:").pack()
campo_nota2 = tk.Entry(janela)
campo_nota2.pack()

tk.Button(janela, text="Ver Resultado", command=verificar_resultado).pack(pady=10)

resultado = tk.Label(janela, text="")
resultado.pack()

janela.mainloop()
