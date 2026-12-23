import pandas as pd

df = pd.DataFrame({
    "produto": ["caderno", "caneta", "mochila", "lápis"],
    "qtd": [3, None, 1, 25],
    "preco": [12.5, 3.0, None, 1.5],
})

# a) nulos por coluna
print(df.isna().sum())

# b) coluna calculada: onde há nulo, o resultado também é NaN
df["total"] = df["qtd"] * df["preco"]
print(df)

# c) preencher nulos (atribuindo de volta, sem inplace)
df["qtd"] = df["qtd"].fillna(0)
df["preco"] = df["preco"].fillna(df["preco"].mean())

# d) recalcular e arredondar
df["total"] = (df["qtd"] * df["preco"]).round(2)
print(df)

# e) remover linhas com qualquer nulo, em outro DataFrame
original = pd.DataFrame({
    "produto": ["caderno", "caneta", "mochila", "lápis"],
    "qtd": [3, None, 1, 25],
    "preco": [12.5, 3.0, None, 1.5],
})
sem_nulos = original.dropna()
print(f"Linhas que sobraram: {len(sem_nulos)}")   # 2
