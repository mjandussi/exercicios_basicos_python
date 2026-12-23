"""
Exercício 03: Vários except, else e finally
Enunciado:
  Crie ler_item(lista, posicao_texto) que:
    - converte posicao_texto para int (pode dar ValueError)
    - devolve lista[posicao] (pode dar IndexError)
  Trate cada erro com uma mensagem diferente:
    ValueError  -> "Posição inválida"
    IndexError  -> "Posição fora da lista"
  Use else para mostrar "Leitura ok" quando não houver erro e
  finally para SEMPRE mostrar "Fim da leitura".
  Teste com ("3", "abc", "10") numa lista de 5 itens.
Dica: try / except A / except B / else / finally
"""

# sua solução aqui
