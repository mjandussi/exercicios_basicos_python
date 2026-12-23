# Cola: condicionais

| O quê | Sintaxe |
|---|---|
| if / else | `if x > 0:` ... `else:` (dois pontos e indentação de 4 espaços) |
| Vários caminhos | `if ... :` / `elif ... :` / `else:` |
| Comparações | `==` `!=` `>` `<` `>=` `<=` |
| E / ou / não | `and`  `or`  `not` |
| Está em uma coleção? | `if x in [1, 2, 3]:` |
| Par ou ímpar | `n % 2 == 0` |
| If em uma linha | `texto = "sim" if x else "não"` |

**Cuidados**
- `=` atribui, `==` compara.
- O `elif` só é testado se o `if` anterior for falso.
- Misturou `and` com `or`? Use parênteses: `(A and B) or C`.
