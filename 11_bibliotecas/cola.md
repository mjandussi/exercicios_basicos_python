# Cola: pandas e openpyxl

Versões usadas neste repo: **pandas 2.2.2** e **openpyxl 3.1.5** (ver `requirements.txt`).
Instalar: `pip install -r requirements.txt`

## pandas

```python
import pandas as pd
```

| O quê | Sintaxe |
|---|---|
| Criar DataFrame | `df = pd.DataFrame({"a": [1, 2], "b": ["x", "y"]})` |
| Olhar | `df.head(3)`  `df.tail()`  `df.shape`  `df.dtypes`  `df.info()`  `df.describe()` |
| Uma coluna (Series) / várias | `df["a"]` / `df[["a", "b"]]` |
| Filtrar | `df[df["a"] > 1]` · duas condições: `df[(c1) & (c2)]` (use `&` `\|` `~` e parênteses) |
| Filtrar com texto | `df.query("a > 1 and b == 'x'")` |
| Está em uma lista? | `df[df["b"].isin(["x", "y"])]` |
| Ordenar | `df.sort_values("a", ascending=False)` |
| Linha por rótulo / por posição | `df.loc[2]` / `df.iloc[0]` · `df.iloc[:2, [0, 3]]` |
| Coluna nova | `df["total"] = df["qtd"] * df["preco"]` |
| Arredondar | `df["total"].round(2)` |
| Nulos: contar / preencher / remover | `df.isna().sum()` · `df["a"].fillna(0)` · `df.dropna()` |
| Agrupar | `df.groupby("regiao")["total"].sum()` |
| Agrupar com nomes | `df.groupby("p").agg(soma=("total", "sum"), n=("p", "count"))` |
| Índice virar coluna | `.reset_index()` ou `groupby(..., as_index=False)` |
| Renomear colunas | `df.rename(columns={"a": "A"})` |
| Juntar tabelas | `pd.merge(df1, df2, on="chave", how="left")` |
| Excel: gravar | `df.to_excel("a.xlsx", sheet_name="aba", index=False)` |
| Excel: várias abas | `with pd.ExcelWriter("a.xlsx", engine="openpyxl") as w: df.to_excel(w, sheet_name="x", index=False)` |
| Excel: ler | `pd.read_excel("a.xlsx", sheet_name="aba")` |
| Excel: ler todas as abas | `pd.read_excel("a.xlsx", sheet_name=None)` → dict `{aba: DataFrame}` |
| CSV | `df.to_csv("a.csv", index=False)` / `pd.read_csv("a.csv")` |

## openpyxl

```python
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill
```

| O quê | Sintaxe |
|---|---|
| Novo arquivo / aba ativa | `wb = Workbook(); ws = wb.active` |
| Renomear / criar aba | `ws.title = "Nome"` / `wb.create_sheet("Outra")` |
| Escrever célula | `ws["A1"] = "texto"` ou `ws.cell(row=1, column=1, value="texto")` |
| Acrescentar linha no fim | `ws.append(["a", 1, 2.5])` |
| Salvar | `wb.save("arquivo.xlsx")` |
| Abrir existente | `wb = load_workbook("arquivo.xlsx")` |
| Abas | `wb.sheetnames`  `wb["Nome"]`  `wb.active` |
| Tamanho | `ws.max_row`  `ws.max_column` |
| Ler uma célula | `ws["B3"].value` |
| Percorrer linhas | `for linha in ws.iter_rows(min_row=2, values_only=True):` |
| Negrito | `celula.font = Font(bold=True)` |
| Cor de fundo | `celula.fill = PatternFill(fill_type="solid", start_color="D9D9D9")` |
| Formato de número | `celula.number_format = "#,##0.00"` ou `'"R$" #,##0.00'` |
| Fórmula | `ws["D2"] = "=B2*C2"` (escrita como texto, em inglês: `SUM`, `IF`...) |
| Largura da coluna | `ws.column_dimensions["A"].width = 20` |
| Congelar cabeçalho | `ws.freeze_panes = "A2"` |
| Letra da coluna | `coluna[0].column_letter` (ao percorrer `ws.columns`) |

## Cuidados

- **pandas:** `df[df["a"] > 1 and df["b"] == 2]` dá erro. Use `&` e parênteses: `df[(df["a"] > 1) & (df["b"] == 2)]`.
- **pandas:** evite `inplace=True`. Prefira atribuir de volta: `df["a"] = df["a"].fillna(0)`.
- **pandas:** `df.to_excel(...)` sem `index=False` grava uma coluna extra com o índice.
- **pandas:** ao gravar `.xlsx`, o pandas usa o XlsxWriter se ele estiver instalado. Passe `engine="openpyxl"` quando for reabrir o arquivo com openpyxl.
- **openpyxl:** ele **grava** a fórmula, mas **não calcula**. `load_workbook(..., data_only=True)` devolve `None` para fórmulas de arquivos que nunca foram abertos e salvos no Excel. Para ver o valor, calcule em Python (ou abra e salve no Excel).
- **openpyxl:** as linhas e colunas começam em **1** (não em 0 como nas listas).
- **openpyxl:** `wb.save()` em cima de um arquivo aberto no Excel dá `PermissionError`. Feche o arquivo antes.
- **openpyxl:** só lê/grava `.xlsx`/`.xlsm`. Não serve para `.xls`.
- Pandas é melhor para **analisar e transformar** dados; openpyxl é melhor para **formatar** e mexer em célula por célula.
