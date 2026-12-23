frase = "aprender python é muito divertido"

palavras = frase.split()
print(len(palavras))
print(" ".join(palavras[::-1]))
print("".join(p[0] for p in palavras).upper())
print("-".join(palavras))
print(max(palavras, key=len))
