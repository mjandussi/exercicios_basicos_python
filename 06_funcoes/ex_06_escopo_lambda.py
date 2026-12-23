"""
Exercício 06: Escopo e lambda
Enunciado:
  a) Escopo: crie contador = 0 fora de uma função. Crie incrementar() que tenta
     fazer contador += 1. Rode e veja o erro (UnboundLocalError). Depois corrija de
     duas formas: com 'global', e (melhor) recebendo o valor e devolvendo o novo.
  b) Lambda: dada a lista de tuplas abaixo, ordene por preço usando sorted com
     key=lambda. Depois ordene do mais caro para o mais barato.
Dica: variável criada dentro da função só existe dentro dela.
"""

produtos = [("caderno", 12.5), ("caneta", 3.0), ("mochila", 89.9), ("lápis", 1.5)]

# sua solução aqui
