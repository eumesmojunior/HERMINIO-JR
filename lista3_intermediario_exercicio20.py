from array import array

placares = array('i', [150, 320, 480, 900])

pontuacao = int(input("Digite a nova pontuação: "))

placares.append(pontuacao)

print("Pontuações registradas:")

for pontos in placares:
    print(pontos)
    