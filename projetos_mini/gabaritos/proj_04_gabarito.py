class SaldoInsuficienteError(Exception):
    pass


class Conta:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo
        self.historico = []

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("O valor deve ser positivo")
        self.saldo += valor
        self.historico.append(("deposito", valor))

    def sacar(self, valor):
        if valor <= 0:
            raise ValueError("O valor deve ser positivo")
        if valor > self.saldo:
            raise SaldoInsuficienteError(f"Saldo atual: R$ {self.saldo:.2f}")
        self.saldo -= valor
        self.historico.append(("saque", valor))

    def extrato(self):
        linhas = [f"{self.titular} - saldo: R$ {self.saldo:.2f}"]
        for tipo, valor in self.historico:
            linhas.append(f"  {tipo}: R$ {valor:.2f}")
        return "\n".join(linhas)


class ContaPoupanca(Conta):
    def render_juros(self, taxa):
        juros = self.saldo * taxa
        self.saldo += juros
        self.historico.append(("juros", juros))


def ler_valor():
    try:
        return float(input("Valor: "))
    except ValueError:
        raise ValueError("digite apenas números") from None


conta = ContaPoupanca("Ana")

while True:
    print("\n1 - Depositar | 2 - Sacar | 3 - Extrato | 4 - Render juros | 0 - Sair")
    opcao = input("Opção: ").strip()

    try:
        if opcao == "1":
            conta.depositar(ler_valor())
        elif opcao == "2":
            conta.sacar(ler_valor())
        elif opcao == "3":
            print(conta.extrato())
        elif opcao == "4":
            conta.render_juros(0.01)
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida")
    except SaldoInsuficienteError as e:
        print(f"Saldo insuficiente. {e}")
    except ValueError as e:
        print(f"Valor inválido: {e}")
