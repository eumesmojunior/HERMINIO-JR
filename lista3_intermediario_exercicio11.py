fila = ["Ana", "Pedro", "João"]

nome = input("Digite o nome do novo aluno: ")
fila.append(nome)

atendido = fila.pop(0)

print("Aluno atendido:", atendido)
print("Fila atual:", fila)