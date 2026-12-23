import pandas as pd

df = pd.DataFrame({
    "produto": ["caderno", "caneta", "mochila", "lápis", "caderno", "mochila"],
    "regiao": ["Sul", "Sul", "Norte", "Norte", "Norte", "Sul"],
    "qtd": [3, 10, 1, 25, 2, 4],
    "preco": [12.5, 3.0, 89.9, 1.5, 12.5, 89.9],
})
df["total"] = df["qtd"] * df["preco"]

# a) total por região
print(df.groupby("regiao")["total"].sum())

# b) resumo por produto (named aggregation: nome_da_coluna=("coluna_origem", "função"))
resumo = df.groupby("produto").agg(
    qtd_total=("qtd", "sum"),
    faturamento=("total", "sum"),
    vendas=("produto", "count"),
)
print(resumo)

# c) ordenado, com "produto" como coluna normal
resumo = resumo.reset_index().sort_values("faturamento", ascending=False)
print(resumo)

# d) o que mais faturou
print(resumo.iloc[0]["produto"])   # mochila
