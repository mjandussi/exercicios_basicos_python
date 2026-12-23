"""
Exercício 04: Entrada de dados (input)
Enunciado:
  Peça ao usuário dois números e mostre a soma deles.
  Exemplo: digitando 3 e 4.5 deve mostrar "A soma é: 7.5"
Dica: input() sempre devolve texto (str). Converta com int() ou float().
"""

# sua solução aqui
input_num1 = input("Digite o primeiro número: ")
input_num2 = input("Digite o segundo número: ")

num1 = float(input_num1)
num2 = float(input_num2)
soma = num1 + num2

print(f'A soma é: {soma}')
