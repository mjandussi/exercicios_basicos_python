class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        return f"Olá, eu sou {self.nome} e tenho {self.idade} anos."

    def fazer_aniversario(self):
        self.idade += 1

    def eh_maior_de_idade(self):
        return self.idade >= 18


ana = Pessoa("Ana", 17)
bruno = Pessoa("Bruno", 30)

print(ana.apresentar())
print(ana.eh_maior_de_idade())   # False
ana.fazer_aniversario()
print(ana.apresentar())
print(ana.eh_maior_de_idade())   # True
print(bruno.idade)               # 30: não mudou
