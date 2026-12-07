from array import array

precos = array('f', [5.50, 3.25, 12.00, 7.80])

print("Cardápio:")
for i in range(len(precos)):
    print(f"Código {i}: R$ {precos[i]:.2f}")

codigo = int(input("Digite o código do lanche (0 a 3): "))
dinheiro = float(input("Quanto dinheiro você tem? "))

if 0 <= codigo <= 3:
    preco = round(precos[codigo], 2)

    if dinheiro >= preco:
        print(f"Troco: R$ {dinheiro - preco:.2f}")
    else:
        print(f"Faltam R$ {preco - dinheiro:.2f}")
else:
    print("Código inválido!")