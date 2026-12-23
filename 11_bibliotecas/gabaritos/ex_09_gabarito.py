from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

caminho = Path(__file__).parent / "relatorio_vendas.xlsx"

df = pd.DataFrame({
    "data": ["2026-01-05", "2026-01-07", "2026-01-12", "2026-01-15", "2026-01-20", "2026-01-22"],
    "produto": ["caderno", "caneta", "mochila", "lápis", "caderno", "mochila"],
    "regiao": ["Sul", "Sul", "Norte", "Norte", "Norte", "Sul"],
    "qtd": [3, 10, 1, 25, 2, 4],
    "preco": [12.5, 3.0, 89.9, 1.5, 12.5, 89.9],
})

# 1) pandas faz a conta
df["total"] = df["qtd"] * df["preco"]
resumo = df.groupby("regiao").agg(
    faturamento=("total", "sum"),
    vendas=("total", "count"),
).reset_index()
resumo["ticket_medio"] = (resumo["faturamento"] / resumo["vendas"]).round(2)

# 2) duas abas
with pd.ExcelWriter(caminho, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Detalhe", index=False)
    resumo.to_excel(writer, sheet_name="Resumo", index=False)

# 3) openpyxl faz o acabamento
wb = load_workbook(caminho)
colunas_dinheiro = {
    "Detalhe": {"preco", "total"},
    "Resumo": {"faturamento", "ticket_medio"},
}

for ws in wb.worksheets:
    # cabeçalho
    for celula in ws[1]:
        celula.font = Font(bold=True, color="FFFFFF")
        celula.fill = PatternFill(fill_type="solid", start_color="305496")

    # formato de dinheiro nas colunas certas
    for celula_cab in ws[1]:
        if celula_cab.value in colunas_dinheiro[ws.title]:
            for linha in range(2, ws.max_row + 1):
                ws.cell(row=linha, column=celula_cab.column).number_format = '"R$" #,##0.00'

    # largura ao maior texto da coluna
    for coluna in ws.columns:
        maior = max(len(str(c.value)) for c in coluna if c.value is not None)
        ws.column_dimensions[coluna[0].column_letter].width = maior + 4

    ws.freeze_panes = "A2"

# Desafio extra: linha TOTAL com fórmula na aba Resumo
resumo_ws = wb["Resumo"]
ultima = resumo_ws.max_row
resumo_ws.append(["TOTAL", f"=SUM(B2:B{ultima})", f"=SUM(C2:C{ultima})"])
resumo_ws.cell(row=ultima + 1, column=2).number_format = '"R$" #,##0.00'
for celula in resumo_ws[ultima + 1]:
    celula.font = Font(bold=True)

wb.save(caminho)

# 4) resultado no terminal
print(f"Arquivo: {caminho}")
print(f"Faturamento total: R$ {df['total'].sum():.2f}")
