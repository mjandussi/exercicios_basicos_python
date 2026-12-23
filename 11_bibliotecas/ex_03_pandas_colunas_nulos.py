"""
Exercício 03: pandas - colunas calculadas e valores nulos
Enunciado:
  O DataFrame abaixo tem valores faltando (None / NaN). Faça:
    a) mostre quantos valores nulos existem em cada coluna
    b) crie a coluna "total" = qtd * preco (veja o que acontece onde há nulos)
    c) preencha os nulos de "qtd" com 0 e os nulos de "preco" com a média dos preços
    d) recalcule "total" e arredonde para 2 casas
    e) em uma cópia do DataFrame original, remova as linhas que tenham
       qualquer nulo e mostre quantas linhas sobraram
Dica: df.isna().sum() | df["total"] = df["qtd"] * df["preco"]
      df["qtd"].fillna(0) | df["preco"].fillna(df["preco"].mean()) | df.dropna() | .round(2)
      Não use inplace=True: atribua o resultado de volta (df["qtd"] = df["qtd"].fillna(0)).
"""

import pandas as pd

df = pd.DataFrame({
    "produto": ["caderno", "caneta", "mochila", "lápis"],
    "qtd": [3, None, 1, 25],
    "preco": [12.5, 3.0, None, 1.5],
})

# sua solução aqui
