"""
Projeto 04: Caixa eletrônico com classes
Usa: classes, herança, exceções próprias, menu, f-string.
Enunciado:
  a) Crie a exceção SaldoInsuficienteError.
  b) Crie Conta(titular, saldo=0) com depositar, sacar e extrato.
     Guarde o histórico das operações em uma lista (tuplas ("deposito", valor)).
  c) Crie ContaPoupanca herdando de Conta, com o método render_juros(taxa)
     que soma ao saldo saldo * taxa.
  d) Menu em laço para uma ContaPoupanca: 1 depositar, 2 sacar, 3 extrato (com
     histórico), 4 render juros de 1%, 0 sair.
  Regras: valores inválidos (texto, negativo, zero) e saque acima do saldo
  mostram mensagem de erro, sem quebrar o programa.
"""

# sua solução aqui
