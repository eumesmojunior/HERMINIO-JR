servidor = ("192.168.0.1", 8080, "Brasil")

print("Servidor original:", servidor)

# servidor[1] = 9090
# Não é possível alterar um item de uma tupla,
# porque ela é imutável.

servidor_atualizado = ("192.168.0.1", 9090, "Brasil")

print("Servidor atualizado:", servidor_atualizado)
