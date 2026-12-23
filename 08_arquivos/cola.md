# Cola: arquivos

| O quê | Sintaxe |
|---|---|
| Abrir (fecha sozinho) | `with open(caminho, "r", encoding="utf-8") as f:` |
| Modos | `"r"` ler · `"w"` escrever (APAGA o conteúdo) · `"a"` acrescentar |
| Ler tudo | `texto = f.read()` |
| Ler linhas | `for linha in f:` ou `linhas = f.readlines()` |
| Escrever | `f.write("texto\n")` (o `\n` é por sua conta) |
| Tirar o `\n` | `linha.strip()` |
| Caminho ao lado do script | `Path(__file__).parent / "arquivo.txt"` |
| Existe? | `caminho.exists()` |

## CSV

| O quê | Sintaxe |
|---|---|
| Abrir | `open(caminho, "w", newline="", encoding="utf-8")` |
| Escrever linha | `csv.writer(f).writerow(["a", 1])` |
| Ler como dict | `for linha in csv.DictReader(f): linha["coluna"]` |

## JSON

| O quê | Sintaxe |
|---|---|
| Salvar | `json.dump(dados, f, indent=2, ensure_ascii=False)` |
| Carregar | `dados = json.load(f)` |

**Cuidados**
- Tudo que se lê de CSV ou TXT vem como texto: converta com `int()` ou `float()`.
- `"w"` apaga o arquivo existente. Use `"a"` para não perder o que já tem.
- Sempre passe `encoding="utf-8"` para preservar acentos no Windows.
- JSON só aceita chaves de texto e converte tuplas em listas.
