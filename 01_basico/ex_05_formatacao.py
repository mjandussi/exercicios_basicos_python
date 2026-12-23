"""
Exercício 05: Formatação com f-string
Enunciado:
  Um produto custa 49.9 e você compra 3 unidades.
  Mostre: "Total: R$ 149.70" (sempre com 2 casas decimais).
Dica: f'{valor:.2f}'
"""

preco = 49.9
quantidade = 3

# sua solução aqui

compra = preco * quantidade
print(f'Total: R$ {compra:.2f}')
