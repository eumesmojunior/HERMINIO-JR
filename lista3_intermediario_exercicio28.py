fila = []

while True:
    print("\n1 - Adicionar pessoa")
    print("2 - Chamar próximo")
    print("3 - Mostrar fila")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome da pessoa: ")
        fila.append(nome)
        print("Pessoa adicionada!")

    elif opcao == "2":
        if len(fila) > 0:
            pessoa = fila.pop(0)
            print("Pessoa chamada:", pessoa)
        else:
            print("A fila está vazia!")

    elif opcao == "3":
        print("Fila atual:", fila)

    elif opcao == "4":
        print("Atendimento encerrado!")
        break

    else:
        print("Opção inválida!")
        