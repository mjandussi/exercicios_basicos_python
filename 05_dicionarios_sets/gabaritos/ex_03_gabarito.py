frase = "O gato viu o rato e o rato viu o gato"

contagem = {}
for palavra in frase.lower().split():
    contagem[palavra] = contagem.get(palavra, 0) + 1

print(contagem)

mais_frequente = max(contagem, key=contagem.get)
print(f"Mais frequente: '{mais_frequente}' ({contagem[mais_frequente]} vezes)")
