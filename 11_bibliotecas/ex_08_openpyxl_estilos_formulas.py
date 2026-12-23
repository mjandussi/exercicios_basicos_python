"""
Exercício 08: openpyxl - estilos, formatos e fórmulas
Enunciado:
  Crie "orcamento.xlsx" com o cabeçalho Item | Qtd | Preço | Total e os itens abaixo.
    a) cabeçalho em negrito, com fundo cinza-claro
    b) a coluna Total deve ser uma FÓRMULA do Excel (=B2*C2, =B3*C3, ...), não o valor calculado
    c) no fim, uma linha "Total geral" com a fórmula =SUM(D2:D4)
    d) coluna Preço e coluna Total com formato de número com 2 casas e separador de milhar
    e) largura de colunas ajustada (A = 20, as outras = 12)
    f) primeira linha congelada (cabeçalho fixo ao rolar)
  Depois reabra o arquivo com load_workbook(caminho, data_only=True) e mostre o valor
  de D5. Qual valor aparece? Por quê? (Leia a nota na cola.md)
Dica: from openpyxl.styles import Font, PatternFill
      cell.font = Font(bold=True) | cell.fill = PatternFill(fill_type="solid", start_color="D9D9D9")
      cell.number_format = "#,##0.00" | ws["D2"] = "=B2*C2"
      ws.column_dimensions["A"].width = 20 | ws.freeze_panes = "A2"
"""

from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill

caminho = Path(__file__).parent / "orcamento.xlsx"

itens = [
    ("Notebook", 2, 3500.0),
    ("Mouse", 5, 45.9),
    ("Teclado", 3, 120.0),
]

# sua solução aqui
