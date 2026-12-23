numeros = [4, 10, 1, 20, 7, 3, 9, 6]

total = 0
for n in numeros:
    total += n

media = total / len(numeros)
print(f"Soma: {total} | Média: {media} | Maior: {max(numeros)} | Menor: {min(numeros)}")

# Conferência com sum():
print(sum(numeros) == total)
