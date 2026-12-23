# Cola: mini-projetos

## Esqueleto de menu

```python
while True:
    print("1 - ... | 0 - Sair")
    opcao = input("Opção: ").strip()
    if opcao == "1":
        ...
    elif opcao == "0":
        break
    else:
        print("Opção inválida")
```

## Receitas que aparecem em vários projetos

| Precisa de | Use |
|---|---|
| Número digitado sem quebrar | `try: int(input()) except ValueError:` |
| Ligar texto a uma função | dicionário: `{"+": somar}` → `d[op](a, b)` |
| Contagem começando em 1 | `for i, item in enumerate(lista, start=1):` |
| Persistir dados | `json.dump` / `json.load` (ver `08_arquivos/cola.md`) |
| Arquivo ao lado do script | `Path(__file__).parent / "dados.json"` |
| Letras já tentadas | `tentativas = set()` |
| Várias regras de negócio | classe com métodos que levantam `ValueError` |

**Como atacar um projeto**
1. Escreva em português o que o programa faz, passo a passo.
2. Faça a versão mínima (um caminho feliz) e rode.
3. Só então trate os erros e os casos de borda.
4. Quando o arquivo crescer, separe em funções (e depois em classes).
