# Cola: módulos e POO

## Módulos

| O quê | Sintaxe |
|---|---|
| Importar o módulo | `import math` → `math.sqrt(9)` |
| Importar só o que precisa | `from math import sqrt, pi` |
| Apelido | `import datetime as dt` |
| Seu próprio módulo | arquivo `geometria.py` → `from geometria import area_circulo` (mesma pasta) |
| Rodar só direto | `if __name__ == "__main__":` |
| Úteis | `math` · `random` · `datetime` · `json` · `csv` · `pathlib` · `os` · `collections` |
| Sorteio | `random.randint(1, 6)`, `random.choice(lista)`, `random.shuffle(lista)` |
| Data de hoje | `date.today().strftime("%d/%m/%Y")` |

## Classes

```python
class Pessoa:
    def __init__(self, nome, idade):   # construtor
        self.nome = nome               # atributo
        self.idade = idade

    def apresentar(self):              # método (sempre recebe self)
        return f"{self.nome}, {self.idade} anos"

    def __str__(self):                 # o que o print() mostra
        return self.nome

ana = Pessoa("Ana", 30)                # cria o objeto
ana.apresentar()
```

| O quê | Sintaxe |
|---|---|
| Herança | `class Cachorro(Animal):` |
| Chamar o construtor da mãe | `super().__init__(nome)` |
| Sobrescrever método | redefinir o mesmo nome na classe filha |
| Texto para o `print` / para depuração | `__str__` / `__repr__` |
| Atributo de classe (compartilhado) | declarado fora do `__init__`, direto na classe |
| Tipo de um objeto | `type(obj)`, `isinstance(obj, Animal)` |

**Cuidados**
- Esquecer o `self` na definição do método dá `TypeError` na chamada.
- Dentro da classe, atributos e métodos se acessam com `self.`.
- Um arquivo com o mesmo nome de um módulo da biblioteca (ex.: `random.py`) atrapalha o `import`.
