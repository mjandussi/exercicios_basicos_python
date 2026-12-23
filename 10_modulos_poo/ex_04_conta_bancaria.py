"""
Exercício 04: Classe com estado e regras
Enunciado:
  Crie ContaBancaria com:
    - __init__(self, titular, saldo=0)
    - depositar(valor): valor deve ser positivo, senão levanta ValueError
    - sacar(valor): se valor > saldo, levanta ValueError("Saldo insuficiente")
    - extrato(): devolve uma string como "Ana: R$ 120.00"
  Teste: crie uma conta com 100, deposite 50, saque 30, tente sacar 500 (trate o erro)
  e mostre o extrato.
Dica: guarde o saldo em self.saldo e reaproveite o try/except do tópico 09.
"""

# sua solução aqui
