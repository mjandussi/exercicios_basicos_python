# Cola: funções e módulos

| O quê | Sintaxe |
|---|---|
| Definir função | `def nome(a, b): return a + b` |
| Valor padrão | `def f(x, y=10):` (os com padrão vão por último) |
| Chamar com nome | `f(1, y=5)` |
| Número livre de argumentos | `def f(*args):` (chega como tupla) |
| Argumentos nomeados livres | `def f(**kwargs):` (chega como dict) |
| Espalhar uma lista na chamada | `f(*lista)` / `f(**dicionario)` |
| Sem `return` | devolve `None` |
| Devolver vários valores | `return a, b` (uma tupla) |
| Docstring | `"""Descrição"""` logo abaixo do `def` |
| Função anônima | `lambda x: x * 2` |
| Ordenar por critério | `sorted(lista, key=lambda p: p[1], reverse=True)` |
| Importar funções | `from arquivo import funcao` |
| Código que só roda direto | `if __name__ == "__main__":` |

**Regras**
- `import` executa o arquivo inteiro. Por isso, `print` de teste num módulo deve ficar dentro do `if __name__ == "__main__":`.
- Variável criada dentro da função só existe nela (escopo local). Prefira receber por parâmetro e devolver com `return`.
- Recursão precisa de um caso base, senão dá `RecursionError`.

Exemplo no repo: `exemplo_01_funcoes.py` (módulo com as funções) + `exemplo_01_uso.py` (importa e usa).
