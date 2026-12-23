secreto = 7
tentativas = 0

while True:
    palpite = int(input("Seu palpite: "))
    tentativas += 1

    if palpite == secreto:
        print(f"Acertou em {tentativas} tentativas!")
        break
    elif palpite < secreto:
        print("O número secreto é maior")
    else:
        print("O número secreto é menor")
