"""
Exercício 02: Par ou ímpar
Enunciado:
  Peça um número inteiro e mostre se ele é "Par" ou "Ímpar".
Dica: use o operador % (resto da divisão). Um número é par quando numero % 2 == 0.
"""

# sua solução aqui
input_num = input("Digite um número inteiro: ")
num = int(input_num)

if num % 2 == 0:
    print("Par")
else:
    print("Ímpar")
