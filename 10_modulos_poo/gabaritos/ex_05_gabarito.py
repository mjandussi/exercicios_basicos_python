class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def __str__(self):
        return f"{self.nome} - R$ {self.preco:.2f}"

    def __repr__(self):
        return f"Produto({self.nome!r}, {self.preco})"


produtos = [Produto("Mochila", 89.9), Produto("Caderno", 12.5), Produto("Caneta", 3.0)]

for p in produtos:
    print(p)

print(produtos)
print(sorted(produtos, key=lambda p: p.preco))
