inventario = ["Espada", "Poção de Cura", "Bomba de Fumaça", "Elixir"]

print("Inventário:", inventario)

indice = int(input("Escolha o índice do item (0 a 3): "))

if 0 <= indice <= 3:
    item = inventario.pop(indice)
    print("Item consumido:", item)
    print("Inventário restante:", inventario)
else:
    print("Índice inválido!")
    