"""
Exercício 06: openpyxl - criar uma planilha do zero
Enunciado:
  Crie "estoque.xlsx" com:
    a) a aba ativa renomeada para "Estoque"
    b) a linha de cabeçalho: Produto | Qtd | Preço
    c) as linhas de dados abaixo, adicionadas com ws.append
    d) a célula E1 com o texto "Atualizado em" e F1 com a data de hoje
       (escreva diretamente na célula, ex.: ws["E1"] = ...)
    e) uma segunda aba "Notas" com o texto "Planilha de treino" na célula A1
  Salve ao lado do script.
Dica: from openpyxl import Workbook
      wb = Workbook(); ws = wb.active; ws.title = "Estoque"
      ws.append([...]) | ws["E1"] = "texto" | wb.create_sheet("Notas") | wb.save(caminho)
"""

from datetime import date
from pathlib import Path

from openpyxl import Workbook

caminho = Path(__file__).parent / "estoque.xlsx"

dados = [
    ("caderno", 30, 12.5),
    ("caneta", 100, 3.0),
    ("mochila", 8, 89.9),
]

# sua solução aqui
