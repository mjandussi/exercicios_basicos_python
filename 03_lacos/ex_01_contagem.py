"""
Exercício 01: for com range
Enunciado:
  Mostre os números de 1 a 10, um por linha.
  Depois mostre os números pares de 2 a 20 (usando o terceiro argumento do range).
Dica: range(inicio, fim, passo). O fim NÃO é incluído.
"""

# sua solução aqui
# numeros = range(1, 11)
# for numero in numeros:
#     print(numero)


passo = 2
numeros_pares = range(2, 21, passo)
for numero in numeros_pares:
    print(numero)