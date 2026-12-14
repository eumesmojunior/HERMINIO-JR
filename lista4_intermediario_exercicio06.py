import tkinter as tk

pontos = 0

def adicionar():
    global pontos
    pontos += 1
    resultado.config(text=f"Pontos de XP: {pontos}")

def diminuir():
    global pontos
    pontos -= 1
    resultado.config(text=f"Pontos de XP: {pontos}")

janela = tk.Tk()
janela.title("Contador de XP")
janela.geometry("300x200")

resultado = tk.Label(janela, text="Pontos de XP: 0")
resultado.pack(pady=15)

tk.Button(janela, text="+", command=adicionar, width=10).pack(pady=5)

tk.Button(janela, text="-", command=diminuir, width=10).pack(pady=5)

janela.mainloop()