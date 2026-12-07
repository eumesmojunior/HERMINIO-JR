carrinho = []

while True:
    produto = input("Digite o produto ou 'fim' para sair: ")

    if produto == "fim":
        break

    carrinho.append(produto)

print("Produtos comprados:")

for produto in carrinho:
    print(produto)
    