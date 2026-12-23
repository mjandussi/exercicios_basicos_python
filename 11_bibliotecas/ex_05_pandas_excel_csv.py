"""
Exercício 05: pandas - ler e gravar Excel e CSV
Enunciado:
  a) Grave o DataFrame abaixo em "vendas.xlsx" (aba "vendas") SEM a coluna de índice.
  b) Leia o arquivo de volta com pd.read_excel e mostre o resultado.
  c) Grave em "relatorio.xlsx" DUAS abas: "detalhe" (o DataFrame) e "por_regiao"
     (o total por região, com a região como coluna).
  d) Leia TODAS as abas de "relatorio.xlsx" de uma vez e mostre o nome de cada aba
     e o número de linhas dela.
  e) Grave também em "vendas.csv" (sem índice) e leia de volta com pd.read_csv.
Dica: df.to_excel(caminho, sheet_name="vendas", index=False)
      with pd.ExcelWriter(caminho, engine="openpyxl") as writer:
          df.to_excel(writer, sheet_name="detalhe", index=False)
      pd.read_excel(caminho, sheet_name=None) devolve um dicionário {nome_da_aba: DataFrame}
      Os arquivos devem ficar ao lado do script: Path(__file__).parent / "vendas.xlsx"
"""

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

# sua solução aqui
