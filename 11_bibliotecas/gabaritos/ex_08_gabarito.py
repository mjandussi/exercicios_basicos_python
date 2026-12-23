from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill

caminho = Path(__file__).parent / "orcamento.xlsx"

itens = [
    ("Notebook", 2, 3500.0),
    ("Mouse", 5, 45.9),
    ("Teclado", 3, 120.0),
]

wb = Workbook()
ws = wb.active
ws.title = "Orçamento"

# cabeçalho
ws.append(["Item", "Qtd", "Preço", "Total"])
for celula in ws[1]:
    celula.font = Font(bold=True)
    celula.fill = PatternFill(fill_type="solid", start_color="D9D9D9")

# linhas com fórmula na coluna Total
for i, (item, qtd, preco) in enumerate(itens, start=2):
    ws.append([item, qtd, preco, f"=B{i}*C{i}"])

# linha de total geral
ultima = len(itens) + 1                      # 4
ws.append(["Total geral", None, None, f"=SUM(D2:D{ultima})"])
ws.cell(row=ultima + 1, column=1).font = Font(bold=True)
ws.cell(row=ultima + 1, column=4).font = Font(bold=True)

# formato numérico (2 casas e milhar) nas colunas Preço (C) e Total (D)
for linha in ws.iter_rows(min_row=2, min_col=3, max_col=4):
    for celula in linha:
        celula.number_format = "#,##0.00"

# larguras e cabeçalho congelado
ws.column_dimensions["A"].width = 20
for letra in ("B", "C", "D"):
    ws.column_dimensions[letra].width = 12
ws.freeze_panes = "A2"

wb.save(caminho)

# Reabrir pedindo os VALORES (e não as fórmulas)
lido = load_workbook(caminho, data_only=True)
print(lido.active["D5"].value)    # None!
# Por quê: o openpyxl grava a fórmula, mas não a calcula. O valor só existe no arquivo
# depois que o Excel (ou o LibreOffice) abrir e salvar. Sem esse "cache", data_only dá None.
print(load_workbook(caminho).active["D5"].value)   # =SUM(D2:D4)
