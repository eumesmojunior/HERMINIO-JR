from array import array

notas = array('f', [])

for i in range(4):
    nota = float(input(f"Digite a nota do {i + 1}º bimestre: "))
    notas.append(nota)

media = sum(notas) / len(notas)

print(f"Média final: {media:.2f}")

if media >= 7:
    print("Aprovado")
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado")
    