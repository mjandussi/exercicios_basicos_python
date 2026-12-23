frase = input("Digite uma frase: ").lower()

vogais = 0
consoantes = 0
for letra in frase:
    if letra in "aeiou":
        vogais += 1
    elif letra.isalpha():
        consoantes += 1

print(f"Vogais: {vogais}")
print(f"Consoantes: {consoantes}")
print(f"Letra 'a': {frase.count('a')} vezes")
