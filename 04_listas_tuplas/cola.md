# Cola: listas e tuplas

## Listas (mutáveis, `[ ]`)

| O quê | Sintaxe |
|---|---|
| Criar | `l = [1, 2, 3]` / vazia: `l = []` |
| Acessar | `l[0]` (primeiro), `l[-1]` (último) |
| Fatiar | `l[1:3]`, `l[:3]`, `l[-2:]`, `l[::2]`, `l[::-1]` (o fim não entra) |
| Adicionar no fim / numa posição | `l.append(x)` / `l.insert(i, x)` |
| Juntar outra lista | `l.extend(outra)` ou `l + outra` |
| Remover por valor / por posição | `l.remove(x)` / `l.pop(i)` (sem `i`, tira o último) |
| Ordenar | `l.sort()` (altera a lista) / `sorted(l)` (devolve uma nova) |
| Inverter | `l.reverse()` |
| Tamanho, soma, maior, menor | `len(l)`, `sum(l)`, `max(l)`, `min(l)` |
| Contar / achar posição | `l.count(x)` / `l.index(x)` |
| Está na lista? | `x in l` |
| Sem duplicatas | `sorted(set(l))` |
| Compreensão de lista | `[x ** 2 for x in l if x % 2 == 0]` |

## Tuplas (imutáveis, `( )`)

| O quê | Sintaxe |
|---|---|
| Criar | `t = (3, 7)` / com um item: `t = (3,)` |
| Desempacotar | `x, y = t` |
| Retornar vários valores | `return a, b` |
| Alterar | não pode: `t[0] = 1` dá `TypeError` |

**Cuidados**
- `l2 = l` NÃO copia. As duas variáveis apontam para a mesma lista. Para copiar, use `l.copy()` ou `l[:]`.
- `l.sort()` devolve `None`. Não faça `l = l.sort()`.
- `IndexError` quer dizer que você pediu uma posição que não existe.
