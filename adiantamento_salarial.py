from datetime import date


class Adiantamento:
    def __init__(self, valor):
        self.__valor = valor
        self.__data = date.today()

    def consultar_valor(self):
        return self.__valor

    def consultar_data(self):
        return self.__data


class Funcionario:
    def __init__(self, nome, matricula, salario):
        self.nome = nome
        self.matricula = matricula
        self.__salario = salario
        self.__adiantamentos = []

    def limite_de_adiantamento(self):
        return (round(self.__salario * 100) // 2) / 100

    def total_adiantado(self):
        total = 0
        hoje = date.today()

        for adiantamento in self.__adiantamentos:
            data = adiantamento.consultar_data()

            if data.month == hoje.month and data.year == hoje.year:
                total += adiantamento.consultar_valor()

        return round(total, 2)

    def limite_restante(self):
        return round(self.limite_de_adiantamento() - self.total_adiantado(), 2)

    def solicitar_adiantamento(self, valor):
        valor = round(valor, 2)

        if not 0 < valor <= self.limite_restante():
            print("Adiantamento recusado.")
        else:
            self.__adiantamentos.append(Adiantamento(valor))
            print("Adiantamento aprovado!")

        print(f"Limite restante: R$ {self.limite_restante():.2f}")


print("TECHNOVA - Adiantamento salarial")

nome = input("Nome do funcionario: ")
matricula = int(input("Matricula: "))
salario = float(input("Salario mensal: "))

funcionario = Funcionario(nome, matricula, salario)

while True:
    print("\n1 - Solicitar adiantamento")
    print("2 - Consultar total adiantado")
    print("3 - Consultar limite restante")
    print("0 - Sair")

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        valor = float(input("Valor solicitado: "))
        funcionario.solicitar_adiantamento(valor)

    elif opcao == "2":
        print(f"Total adiantado: R$ {funcionario.total_adiantado():.2f}")

    elif opcao == "3":
        print(f"Limite restante: R$ {funcionario.limite_restante():.2f}")

    elif opcao == "0":
        print("Programa encerrado.")
        break

    else:
        print("Opcao invalida.")
        