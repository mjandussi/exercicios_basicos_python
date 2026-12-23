def ler_inteiro_positivo(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Digite apenas números")
            continue
        if valor <= 0:
            print("O número deve ser maior que zero")
            continue
        return valor


idade = ler_inteiro_positivo("Sua idade: ")
print(f"Idade registrada: {idade}")
