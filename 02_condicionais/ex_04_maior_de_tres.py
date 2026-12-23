"""
Exercício 04: Comparações e operadores lógicos
Enunciado:
  Peça três números e mostre qual é o maior.
  Exemplo: 4, 9, 2 -> "O maior é: 9"
Dica: tente com 'and' (a >= b and a >= c). Depois compare com a função max().
"""

# sua solução aqui
input_num1 = input("Digite o primeiro número: ")
input_num2 = input("Digite o segundo número: ")
input_num3 = input("Digite o terceiro número: ")
num1 = float(input_num1)
num2 = float(input_num2)
num3 = float(input_num3)

# Forma curta, usando a função max():
print(f"O maior é: {max(num1, num2, num3)}")

## Forma longa, usando if/elif/else:
# if num1 >= num2 and num1 >= num3:
#     maior = num1
# elif num2 >= num1 and num2 >= num3:
#     maior = num2
# else:
#     maior = num3
# print(f"O maior é: {maior}")
