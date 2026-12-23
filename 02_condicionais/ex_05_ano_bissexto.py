"""
Exercício 05: Condições compostas (and / or)
Enunciado:
  Peça um ano e diga se ele é bissexto.
  Regra: é bissexto se for divisível por 4 e NÃO divisível por 100,
  ou se for divisível por 400.
  Exemplos: 2024 -> bissexto | 1900 -> não | 2000 -> bissexto
Dica: use parênteses para deixar a lógica clara: (A and B) or C
"""

# sua solução aqui
input_ano = input("Digite um ano: ")
ano = int(input_ano)

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print(f"O ano {ano} é bissexto.")
else:
    print(f"O ano {ano} não é bissexto.")
