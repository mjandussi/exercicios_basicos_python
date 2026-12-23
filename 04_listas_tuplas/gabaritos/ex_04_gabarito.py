numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Com for + append
pares = []
quadrados = []
for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    quadrados.append(n ** 2)

print(pares)
print(quadrados)

# Com compreensão de lista (uma linha cada)
pares2 = [n for n in numeros if n % 2 == 0]
quadrados2 = [n ** 2 for n in numeros]

print(pares2 == pares, quadrados2 == quadrados)
