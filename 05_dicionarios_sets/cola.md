# Cola: dicionários e sets

## Dicionários (chave: valor, `{ }`)

| O quê | Sintaxe |
|---|---|
| Criar | `d = {"nome": "Ana", "idade": 30}` / vazio: `d = {}` |
| Ler (erro se não existir) | `d["nome"]` |
| Ler com valor padrão | `d.get("tel", "não informado")` |
| Criar ou alterar | `d["cidade"] = "Curitiba"` |
| Remover | `del d["idade"]` / `d.pop("idade")` |
| A chave existe? | `"nome" in d` |
| Chaves / valores / pares | `d.keys()`  `d.values()`  `d.items()` |
| Percorrer | `for chave, valor in d.items():` |
| Quantidade de itens | `len(d)` |
| Contador | `c[p] = c.get(p, 0) + 1` |
| Chave do maior valor | `max(d, key=d.get)` |
| Compreensão de dict | `{k: v for k, v in d.items() if v > 10}` |
| Lista de dicts | `alunos = [{"nome": "Ana", "nota": 9}]` e `alunos[0]["nome"]` |

## Sets (sem repetidos, sem ordem, `{ }`)

| O quê | Sintaxe |
|---|---|
| Criar | `s = {1, 2, 3}` / vazio: `set()` (`{}` cria um dict!) |
| Tirar repetidos de uma lista | `set(lista)` |
| Adicionar / remover | `s.add(x)` / `s.discard(x)` |
| Interseção (nos dois) | `a & b` |
| União (todos) | `a \| b` |
| Diferença (só em a) | `a - b` |
| Está no set? | `x in s` (muito rápido) |

**Cuidados**
- `d["x"]` dá `KeyError` se a chave não existir. Use `.get()` quando não tiver certeza.
- As chaves precisam ser imutáveis (str, int, tupla). Lista não pode ser chave.
- Set não tem índice nem ordem. Use `sorted(s)` se precisar de uma ordem.
