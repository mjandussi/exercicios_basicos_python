from pathlib import Path

from openpyxl import Workbook, load_workbook

caminho = Path(__file__).parent / "pedidos.xlsx"

# --- preparação ---
_wb = Workbook()
_ws = _wb.active
_ws.title = "Pedidos"
for linha in [("Cliente", "Valor"), ("Ana", 120.5), ("Bruno", 80.0), ("Carla", 200.0)]:
    _ws.append(linha)
_wb.save(caminho)
# --- fim da preparação ---

wb = load_workbook(caminho)
print(wb.sheetnames)

ws = wb.active
print(f"Linhas: {ws.max_row} | Colunas: {ws.max_column}")

total = 0
for cliente, valor in ws.iter_rows(min_row=2, values_only=True):
    print((cliente, valor))
    total += valor
print(f"Soma dos valores: {total}")

ws["B3"].value = 999
ws.append(["Diego", 75.0])
wb.save(Path(__file__).parent / "pedidos_editado.xlsx")   # o original continua intacto
