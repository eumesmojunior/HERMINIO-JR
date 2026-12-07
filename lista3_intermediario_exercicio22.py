from array import array

golpe1 = int(input("Dano do primeiro ataque: "))
golpe2 = int(input("Dano do segundo ataque: "))
golpe3 = int(input("Dano do terceiro ataque: "))

danos = array('i', [golpe1, golpe2, golpe3])

total = 0

for dano in danos:
    total = total + dano

print("Dano total do combo:", total)
