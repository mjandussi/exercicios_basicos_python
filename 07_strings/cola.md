# Cola: strings

| O quê | Sintaxe |
|---|---|
| Tamanho | `len(s)` |
| Tirar espaços das pontas | `s.strip()` (também `lstrip`, `rstrip`) |
| Maiúsculas / minúsculas | `s.upper()`  `s.lower()`  `s.title()` |
| Trocar trecho | `s.replace("a", "b")` |
| Começa / termina com | `s.startswith("x")`  `s.endswith("x")` |
| Contar / achar posição | `s.count("a")` / `s.find("a")` (`-1` se não achar) |
| Quebrar em lista | `s.split()` ou `s.split(",")` |
| Juntar lista em texto | `" ".join(lista)` |
| Índice e fatia | `s[0]`, `s[-1]`, `s[:4]`, `s[::-1]` |
| Testes | `s.isdigit()`  `s.isalpha()`  `s.isalnum()`  `s.isupper()` |
| Está dentro? | `"py" in s` |
| Letra para número e volta | `ord("a")` → 97 / `chr(97)` → `"a"` |
| Repetir | `"-" * 20` |

## Formatação (f-string)

| O quê | Sintaxe |
|---|---|
| Valor | `f"{nome}"` |
| 2 casas decimais | `f"{x:.2f}"` |
| Milhar | `f"{x:,.2f}"` |
| Alinhar à esquerda / direita | `f"{s:<10}"` / `f"{s:>10}"` |
| Centralizar | `f"{s:^10}"` |
| Completar com zeros | `f"{n:05d}"` → `00042` |
| Porcentagem | `f"{0.256:.1%}"` → `25.6%` |

**Cuidados**
- Strings são **imutáveis**: `s.upper()` devolve uma nova, não altera `s`. Faça `s = s.upper()`.
- `"5" + 3` dá erro; converta com `int("5") + 3`.
