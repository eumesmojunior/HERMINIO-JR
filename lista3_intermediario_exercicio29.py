from array import array

equipes = ("Titãs", "Fênix", "Dragões")
pontos = array('i', [0, 0, 0])

for rodada in range(2):
    print(f"\nRodada {rodada + 1}")

    for i in range(len(equipes)):
        valor = int(input(f"Pontuação da equipe {equipes[i]}: "))
        pontos[i] += valor

print("\nPlacar oficial:")

for i in range(len(equipes)):
    print(f"{equipes[i]}: {pontos[i]} pontos")
    