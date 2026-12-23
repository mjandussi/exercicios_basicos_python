"""
Exercício 04: Arquivos CSV
Enunciado:
  a) Crie "vendas.csv" com o cabeçalho produto,quantidade,preco e estas linhas:
       caderno,3,12.5
       caneta,10,3.0
       mochila,1,89.9
  b) Leia o arquivo e mostre o total de cada produto (quantidade * preco).
  c) Mostre o total geral.
Dica: import csv; csv.writer(f).writerow([...]); csv.DictReader(f) lê cada linha como dicionário.
      Ao abrir para CSV, use newline="" (open(caminho, "w", newline="", encoding="utf-8")).
      Os valores lidos são texto: converta com int() e float().
"""

# sua solução aqui
