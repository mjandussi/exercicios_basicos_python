"""
Exercício 04: pandas - agrupar e resumir (groupby)
Enunciado:
  Com as vendas abaixo (a coluna "total" já está pronta), calcule:
    a) o total vendido por região
    b) por produto: soma de qtd, soma de total e número de vendas (linhas),
       com nomes de colunas à sua escolha (named aggregation)
    c) o resultado do item (b) ordenado do produto que mais faturou para o que menos
       faturou, com o produto como coluna normal (não como índice)
    d) o produto que mais faturou (só o nome)
Dica: df.groupby("regiao")["total"].sum()
      df.groupby("produto").agg(qtd_total=("qtd", "sum"), faturamento=("total", "sum"),
                                vendas=("produto", "count"))
      .reset_index() | .sort_values("faturamento", ascending=False)
"""

import pandas as pd

df = pd.DataFrame({
    "produto": ["caderno", "caneta", "mochila", "lápis", "caderno", "mochila"],
    "regiao": ["Sul", "Sul", "Norte", "Norte", "Norte", "Sul"],
    "qtd": [3, 10, 1, 25, 2, 4],
    "preco": [12.5, 3.0, 89.9, 1.5, 12.5, 89.9],
})
df["total"] = df["qtd"] * df["preco"]

# sua solução aqui
