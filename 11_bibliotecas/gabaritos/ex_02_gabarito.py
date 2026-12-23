import pandas as pd

df = pd.DataFrame({
    "produto": ["caderno", "caneta", "mochila", "lápis", "caderno", "mochila"],
    "regiao": ["Sul", "Sul", "Norte", "Norte", "Norte", "Sul"],
    "qtd": [3, 10, 1, 25, 2, 4],
    "preco": [12.5, 3.0, 89.9, 1.5, 12.5, 89.9],
})

print(df[["produto", "qtd"]])                                   # a) colunas
print(df[df["regiao"] == "Norte"])                              # b) filtro
print(df[(df["qtd"] >= 3) & (df["preco"] > 10)])                # c) duas condições (use & e parênteses)
print(df.query("regiao == 'Norte'"))                            # d) query
print(df.sort_values("preco", ascending=False))                 # e) ordenar
print(df.loc[2])                                                # f) linha de índice 2 (por rótulo)
print(df.iloc[:2, [0, 3]])                                      #    2 primeiras linhas, colunas 0 e 3 (por posição)
