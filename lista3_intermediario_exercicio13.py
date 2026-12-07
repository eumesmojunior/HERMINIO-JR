convidados = ["Ana", "Pedro", "João", "Lucas", "Maria"]

nome = input("Digite seu nome: ")

if nome in convidados:
    print("Entrada liberada!")
else:
    print("Entrada barrada!")

print("Total de convidados:", len(convidados))
