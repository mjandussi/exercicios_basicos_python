"""
Exercício 01: pandas - criar e explorar um DataFrame
Pré-requisito: pip install -r requirements.txt   (na raiz do repositório)
Enunciado:
  Crie um DataFrame com os dados de vendas abaixo e mostre:
    a) as 3 primeiras linhas
    b) o formato (linhas, colunas)
    c) os nomes das colunas e o tipo de cada uma
    d) estatísticas das colunas numéricas (média, mínimo, máximo...)
    e) a soma da coluna "qtd"
Dica: pd.DataFrame(dict) | df.head(3) | df.shape | df.dtypes | df.describe() | df["qtd"].sum()
"""

import pandas as pd

dados = {
    "produto": ["caderno", "caneta", "mochila", "lápis", "caderno", "mochila"],
    "regiao": ["Sul", "Sul", "Norte", "Norte", "Norte", "Sul"],
    "qtd": [3, 10, 1, 25, 2, 4],
    "preco": [12.5, 3.0, 89.9, 1.5, 12.5, 89.9],
}

# sua solução aqui
