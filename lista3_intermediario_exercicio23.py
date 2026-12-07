from array import array

volta1 = float(input("Tempo da primeira volta: "))
volta2 = float(input("Tempo da segunda volta: "))
volta3 = float(input("Tempo da terceira volta: "))

tempos = array('f', [volta1, volta2, volta3])

print("Tempos registrados:")

for tempo in tempos:
    print(f"{tempo:.2f} segundos")