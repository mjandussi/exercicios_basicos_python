"""
Exercício 09: Mini-projeto - relatório de vendas (pandas + openpyxl)
Enunciado:
  Gere "relatorio_vendas.xlsx" combinando as duas bibliotecas:
    1) pandas: calcule "total" (qtd * preco) e o resumo por região
       (faturamento, quantidade de vendas e ticket médio = faturamento / vendas)
    2) pandas: grave duas abas ("Detalhe" e "Resumo") com ExcelWriter
    3) openpyxl: reabra o arquivo e formate as DUAS abas:
         - cabeçalho em negrito com fundo colorido
         - colunas de dinheiro com formato "R$ #,##0.00"
         - largura das colunas ajustada ao maior texto de cada coluna
         - cabeçalho congelado
    4) mostre no terminal o caminho do arquivo e o faturamento total
  Desafio extra: na aba "Resumo", acrescente uma linha "TOTAL" com fórmula =SUM(...)
  na coluna de faturamento.
Dica: um fluxo comum é "pandas faz a conta, openpyxl faz o acabamento".
      Ajuste automático de largura: max(len(str(c.value)) for c in coluna) + 2
      for col in ws.columns: ... col[0].column_letter dá a letra da coluna.
"""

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

# sua solução aqui
