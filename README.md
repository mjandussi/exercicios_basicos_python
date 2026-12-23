# Exercícios de Python (treino)

Repositório para treinar e lembrar comandos básicos do Python, organizado por tópico.

## Como usar

1. Abra o exercício da pasta do tópico (ex.: `01_basico/ex_01_variaveis.py`).
2. Leia o enunciado no topo, escreva sua solução embaixo de `# sua solução aqui` e rode:
   `python 01_basico/ex_01_variaveis.py`
3. Só depois confira o gabarito em `<tópico>/gabaritos/ex_XX_gabarito.py`.
4. Esqueceu uma sintaxe? Consulte o `cola.md` da pasta.

## Tópicos

- [x] [01_basico](01_basico/): variáveis, tipos, operadores, input, f-string (6 exercícios)
- [x] [02_condicionais](02_condicionais/): if/elif/else, comparações, and/or (6 exercícios)
- [x] [03_lacos](03_lacos/): for, while, range, break/continue (7 exercícios)
- [x] [04_listas_tuplas](04_listas_tuplas/): listas, tuplas, fatiamento, métodos (7 exercícios)
- [x] [05_dicionarios_sets](05_dicionarios_sets/): dict, set, iteração (6 exercícios)
- [ ] [06_funcoes](06_funcoes/): def, parâmetros, `*args`/`**kwargs`, escopo, lambda (6 exercícios; `exemplo_01_funcoes.py` + `exemplo_01_uso.py` mostram um módulo e o arquivo que o usa)
- [ ] [07_strings](07_strings/): métodos de str, fatias, split/join, formatação (7 exercícios)
- [ ] [08_arquivos](08_arquivos/): open, with, csv, json (5 exercícios)
- [ ] [09_erros](09_erros/): try/except, else/finally, raise (5 exercícios)
- [ ] [10_modulos_poo](10_modulos_poo/): módulos, classes, herança (6 exercícios)
- [ ] [projetos_mini](projetos_mini/): calculadora, forca, lista de tarefas, caixa eletrônico (4 projetos)
- [ ] [11_bibliotecas](11_bibliotecas/): pandas e openpyxl, com Excel e CSV (9 exercícios; precisa de `pip install -r requirements.txt`)

## Convenções

- Um arquivo por exercício: `ex_NN_nome.py`, com o enunciado em docstring no topo.
- Gabaritos separados em `gabaritos/ex_NN_gabarito.py`, dentro da pasta de cada tópico.
- `cola.md` em cada pasta com a sintaxe que mais se esquece.
- Em módulos reutilizáveis, exemplos de teste ficam em `if __name__ == "__main__":`.
- Os exercícios de `08_arquivos` e `11_bibliotecas` criam `.txt`, `.csv`, `.json` e `.xlsx` ao lado do script; eles estão no `.gitignore`.
- Bibliotecas externas e suas versões ficam em `requirements.txt` (`pip install -r requirements.txt`).
- Exceções à regra do gabarito: `10_modulos_poo/gabaritos/` tem também o `geometria.py` (módulo usado no ex. 02),
  e `projetos_mini/gabaritos/` usa os nomes `proj_NN_gabarito.py`.
