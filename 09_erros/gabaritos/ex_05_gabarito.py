class SaldoInsuficienteError(Exception):
    """Erro levantado quando o saque é maior que o saldo."""


def validar_idade(idade):
    if idade < 0:
        raise ValueError("Idade não pode ser negativa")
    if idade > 130:
        raise ValueError("Idade irreal")
    return idade


def sacar(saldo, valor):
    if valor > saldo:
        raise SaldoInsuficienteError(f"Saldo {saldo} é menor que o saque {valor}")
    return saldo - valor


for idade in (30, -5, 200):
    try:
        print(validar_idade(idade))
    except ValueError as e:
        print(f"Erro: {e}")

try:
    print(sacar(100, 30))
    print(sacar(100, 500))
except SaldoInsuficienteError as e:
    print(f"Erro: {e}")
