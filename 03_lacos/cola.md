# Cola: laços

| O quê | Sintaxe |
|---|---|
| for com contagem | `for i in range(5):` (0 a 4) |
| range com início e fim | `range(1, 11)` (1 a 10, o fim não entra) |
| range com passo | `range(2, 21, 2)`, ou `range(10, 0, -1)` para regressivo |
| for em uma lista | `for item in lista:` |
| while | `while condicao:` |
| Laço infinito | `while True:` (precisa de `break`) |
| Sair do laço | `break` |
| Pular para a próxima volta | `continue` |
| Acumular | `total += i` (comece com `total = 0`) |
| Imprimir na mesma linha | `print(i, end=" ")` |
| Soma rápida | `sum(range(1, 101))` |

**Cuidados**
- No `while`, algo dentro do laço precisa mudar a condição, senão ele nunca termina (Ctrl+C interrompe).
- `range(1, 10)` vai até 9.
