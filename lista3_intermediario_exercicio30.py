from array import array

OURO_INICIAL = 100
ouro = OURO_INICIAL

heroi = ("Aventureiro", "Guilda de Bronze")

produtos = ["Espada de Aço", "Escudo", "Poção de Vida"]
precos = array('f', [45.50, 30.00, 15.25])

mochila = []

while True:
    print("\n--- LOJA DA TAVERNA ---")
    print(f"Ouro disponível: {ouro:.2f}")

    for i in range(len(produtos)):
        print(f"{i} - {produtos[i]}: {precos[i]:.2f} moedas")

    print("-1 - Sair")

    escolha = int(input("Escolha um produto: "))

    if escolha == -1:
        break

    elif 0 <= escolha < len(produtos):
        if ouro >= precos[escolha]:
            ouro -= precos[escolha]
            mochila.append(produtos[escolha])
            print("Compra realizada!")
        else:
            print("Ouro insuficiente!")

    else:
        print("Opção inválida!")

print("\n--- FICHA DO HERÓI ---")
print("Classe:", heroi[0])
print("Guilda:", heroi[1])
print("Itens comprados:", mochila)
print(f"Ouro restante: {ouro:.2f}")
