"""
Exercício 02: Tipos de dados
Enunciado:
  Crie 4 variáveis: um int, um float, uma str e um bool.
  Mostre o valor de cada uma e o seu tipo, no formato:
  "10 -> <class 'int'>"
Dica: use a função type().
"""

# sua solução aqui
ano = 2024
temperatura = 23.5
nome = "Ana"
estudando = True

print(f'{ano} -> {type(ano)}')
print(f'{temperatura} -> {type(temperatura)}')
print(f'{nome} -> {type(nome)}')
print(f'{estudando} -> {type(estudando)}')