from array import array

teclas = array('u', ['W', 'A', 'S', 'D'])

direcoes = ["Cima", "Esquerda", "Baixo", "Direita"]

for i in range(4):
    print(f"Tecla {teclas[i]} -> Mover para {direcoes[i]}")
    