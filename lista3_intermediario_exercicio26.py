from array import array

LIMITE_VELOCIDADE = 80

registros = array('i', [65, 80, 95, 110, 72])

for velocidade in registros:
    if velocidade <= LIMITE_VELOCIDADE:
        print(velocidade, "km/h - Dentro do limite")
    elif velocidade <= 100:
        print(velocidade, "km/h - Multa leve")
    else:
        print(velocidade, "km/h - Multa grave")
        