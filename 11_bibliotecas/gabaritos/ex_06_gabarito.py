from datetime import date
from pathlib import Path

from openpyxl import Workbook

caminho = Path(__file__).parent / "estoque.xlsx"

dados = [
    ("caderno", 30, 12.5),
    ("caneta", 100, 3.0),
    ("mochila", 8, 89.9),
]

wb = Workbook()
ws = wb.active
ws.title = "Estoque"

ws.append(["Produto", "Qtd", "Preço"])
for linha in dados:
    ws.append(linha)

ws["E1"] = "Atualizado em"
ws["F1"] = date.today()

notas = wb.create_sheet("Notas")
notas["A1"] = "Planilha de treino"

wb.save(caminho)
print(f"Salvo em {caminho}")
print(wb.sheetnames)
