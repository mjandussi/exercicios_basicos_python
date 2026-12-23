"""
Exercício 03: if / elif / else
Enunciado:
  Peça uma nota de 0 a 10 e mostre o conceito:
    nota >= 9   -> "A"
    nota >= 7   -> "B"
    nota >= 5   -> "C"
    abaixo de 5 -> "D"
Dica: o Python testa de cima para baixo e para no primeiro if verdadeiro.
"""

# sua solução aqui
input_nota = input("Digite uma nota de 0 a 10: ")
nota = float(input_nota)

if nota >= 9:
    print("A")
elif nota >= 7:
    print("B")
elif nota >= 5:
    print("C")
else:
    print("D")
