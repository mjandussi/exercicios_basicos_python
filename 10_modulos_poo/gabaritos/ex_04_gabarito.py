class ContaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("O depósito deve ser positivo")
        self.saldo += valor

    def sacar(self, valor):
        if valor > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= valor

    def extrato(self):
        return f"{self.titular}: R$ {self.saldo:.2f}"


conta = ContaBancaria("Ana", 100)
conta.depositar(50)
conta.sacar(30)

try:
    conta.sacar(500)
except ValueError as e:
    print(f"Erro: {e}")

print(conta.extrato())   # Ana: R$ 120.00
