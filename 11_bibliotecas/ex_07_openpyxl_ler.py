"""
Exercício 07: openpyxl - ler e editar uma planilha existente
Enunciado:
  O código abaixo já cria "pedidos.xlsx" para você (não mexa nessa parte).
  Depois dele, faça:
    a) abra o arquivo com load_workbook e mostre o nome das abas
    b) mostre quantas linhas e colunas a aba tem (ws.max_row, ws.max_column)
    c) percorra as linhas de DADOS (pule o cabeçalho) e mostre cada uma como tupla
    d) some a coluna "Valor" percorrendo as linhas (sem pandas)
    e) altere o valor da célula B3 para 999, adicione uma linha ("Diego", 75.0) no fim
       e salve como "pedidos_editado.xlsx" (o original fica intacto)
Dica: from openpyxl import load_workbook; wb = load_workbook(caminho); ws = wb.active
      ws.iter_rows(min_row=2, values_only=True) | ws["B3"].value = 999 | ws.append([...])
      wb.save(outro_caminho)
"""

from pathlib import Path

from openpyxl import Workbook, load_workbook

caminho = Path(__file__).parent / "pedidos.xlsx"

# --- preparação (não altere) ---
_wb = Workbook()
_ws = _wb.active
_ws.title = "Pedidos"
for linha in [("Cliente", "Valor"), ("Ana", 120.5), ("Bruno", 80.0), ("Carla", 200.0)]:
    _ws.append(linha)
_wb.save(caminho)
# --- fim da preparação ---

# sua solução aqui
