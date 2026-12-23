"""
Exercício 05: Levantar erros (raise) e exceção própria
Enunciado:
  a) Crie validar_idade(idade) que levanta ValueError("Idade não pode ser negativa")
     se idade < 0, e ValueError("Idade irreal") se idade > 130. Senão, devolve a idade.
  b) Crie a exceção SaldoInsuficienteError (herda de Exception).
  c) Crie sacar(saldo, valor): se valor > saldo, levanta SaldoInsuficienteError
     com uma mensagem; senão devolve o novo saldo.
  d) Chame as duas funções dentro de try/except e mostre a mensagem de cada erro.
Dica: raise ValueError("mensagem"); except ValueError as e: print(e)
"""

# sua solução aqui
