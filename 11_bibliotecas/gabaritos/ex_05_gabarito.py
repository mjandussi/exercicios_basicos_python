from pathlib import Path

import pandas as pd

pasta = Path(__file__).parent

df = pd.DataFrame({
    "produto": ["caderno", "caneta", "mochila", "lápis"],
    "regiao": ["Sul", "Sul", "Norte", "Norte"],
    "qtd": [3, 10, 1, 25],
    "preco": [12.5, 3.0, 89.9, 1.5],
})
df["total"] = df["qtd"] * df["preco"]

# a) e b) gravar e ler de volta
df.to_excel(pasta / "vendas.xlsx", sheet_name="vendas", index=False)
print(pd.read_excel(pasta / "vendas.xlsx", sheet_name="vendas"))

# c) duas abas no mesmo arquivo
por_regiao = df.groupby("regiao", as_index=False)["total"].sum()
with pd.ExcelWriter(pasta / "relatorio.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="detalhe", index=False)
    por_regiao.to_excel(writer, sheet_name="por_regiao", index=False)

# d) ler todas as abas: sheet_name=None devolve {nome_da_aba: DataFrame}
abas = pd.read_excel(pasta / "relatorio.xlsx", sheet_name=None)
for nome, tabela in abas.items():
    print(f"{nome}: {len(tabela)} linhas")

# e) CSV
df.to_csv(pasta / "vendas.csv", index=False)
print(pd.read_csv(pasta / "vendas.csv"))
