import pandas as pd

dados = {
    "produto": ["caderno", "caneta", "mochila", "lápis", "caderno", "mochila"],
    "regiao": ["Sul", "Sul", "Norte", "Norte", "Norte", "Sul"],
    "qtd": [3, 10, 1, 25, 2, 4],
    "preco": [12.5, 3.0, 89.9, 1.5, 12.5, 89.9],
}

df = pd.DataFrame(dados)

print(df.head(3))
print(df.shape)          # (6, 4)
print(df.dtypes)
print(df.describe())
print(df["qtd"].sum())   # 45
