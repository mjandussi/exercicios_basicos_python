entrada = input("Digite um número inteiro: ")

try:
    numero = int(entrada)
except ValueError:
    print("Isso não é um número inteiro")
else:
    print(f"O dobro é {numero * 2}")
