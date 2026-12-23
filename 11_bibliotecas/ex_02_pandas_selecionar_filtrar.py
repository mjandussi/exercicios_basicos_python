"""
Exercício 02: pandas - selecionar, filtrar e ordenar
Enunciado:
  Com o DataFrame de vendas abaixo, mostre:
    a) só as colunas "produto" e "qtd"
    b) as vendas da região "Norte"
    c) as vendas com qtd >= 3 E preco > 10 (duas condições)
    d) o mesmo filtro do item (b), mas usando df.query(...)
    e) todas as vendas ordenadas por preco, do mais caro para o mais barato
    f) a linha de índice 2 (com .loc) e as 2 primeiras linhas com colunas
       "produto" e "preco" (com .iloc)
Dica: df[["a", "b"]] | df[df["x"] == "Norte"] | (cond1) & (cond2) | df.query("regiao == 'Norte'")
      df.sort_values("preco", ascending=False) | df.loc[2] | df.iloc[:2, [0, 3]]
"""

import pandas as pd

df = pd.DataFrame({
    "produto": ["caderno", "caneta", "mochila", "lápis", "caderno", "mochila"],
    "regiao": ["Sul", "Sul", "Norte", "Norte", "Norte", "Sul"],
    "qtd": [3, 10, 1, 25, 2, 4],
    "preco": [12.5, 3.0, 89.9, 1.5, 12.5, 89.9],
})

# sua solução aqui
