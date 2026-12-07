fases = ["Floresta", "Caverna", "Castelo", "Vulcão"]

concluidas = [True, True, False, False]

for i in range(len(fases)):
    if concluidas[i]:
        print(fases[i], "- Concluída")
    else:
        print(fases[i], "- Bloqueada")
        