def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    return a / b


operacoes = {"+": somar, "-": subtrair, "*": multiplicar, "/": dividir}

while True:
    simbolo = input("\nOperação (+ - * /) ou 's' para sair: ").strip()
    if simbolo == "s":
        print("Até logo!")
        break
    if simbolo not in operacoes:
        print("Operação inválida")
        continue

    try:
        a = float(input("Primeiro número: "))
        b = float(input("Segundo número: "))
        print(f"Resultado: {operacoes[simbolo](a, b)}")
    except ValueError:
        print("Digite apenas números")
    except ZeroDivisionError:
        print("Não é possível dividir por zero")
