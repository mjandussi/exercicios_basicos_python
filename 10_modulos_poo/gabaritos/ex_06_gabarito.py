class Animal:
    def __init__(self, nome):
        self.nome = nome

    def falar(self):
        return "..."


class Cachorro(Animal):
    def falar(self):
        return "Au au!"


class Gato(Animal):
    def falar(self):
        return "Miau!"


class Passaro(Animal):
    def __init__(self, nome, pode_voar=True):
        super().__init__(nome)
        self.pode_voar = pode_voar

    def falar(self):
        return "Piu!"


animais = [Cachorro("Rex"), Gato("Mia"), Passaro("Piu-Piu"), Animal("Bicho")]

for animal in animais:
    print(f"{animal.nome} diz: {animal.falar()}")
