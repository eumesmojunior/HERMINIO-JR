dias_aula = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta")

numero = int(input("Digite um número de 1 a 5: "))

if 1 <= numero <= 5:
    print("Dia da semana:", dias_aula[numero - 1])
else:
    print("Número inválido!")
    