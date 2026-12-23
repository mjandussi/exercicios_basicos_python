# Cola: tratamento de erros

```python
try:
    ...                      # código que pode falhar
except ValueError:           # erro específico
    ...
except (KeyError, IndexError) as e:   # vários de uma vez, guardando o erro em e
    print(e)
else:
    ...                      # só roda se NÃO houve erro
finally:
    ...                      # roda sempre (fechar recursos, avisos finais)
```

| Erro | Quando acontece |
|---|---|
| `ValueError` | `int("abc")` |
| `TypeError` | `"5" + 3`, ou chamar com argumentos errados |
| `ZeroDivisionError` | `10 / 0` |
| `IndexError` | `lista[99]` |
| `KeyError` | `d["chave_inexistente"]` |
| `FileNotFoundError` | `open("nao_existe.txt")` |
| `AttributeError` | `None.upper()` |

| O quê | Sintaxe |
|---|---|
| Levantar um erro | `raise ValueError("mensagem")` |
| Exceção própria | `class MeuErro(Exception): pass` |
| Pegar tudo (evite) | `except Exception as e:` |

**Boas práticas**
- Capture o erro **específico**. Um `except:` solto esconde bugs.
- Coloque no `try` só a linha que pode falhar.
- Para repetir até acertar: `while True:` com `try` e `return`/`break` quando der certo.
- Leia o final da mensagem de erro do Python: o nome do erro e a linha indicam o problema.
