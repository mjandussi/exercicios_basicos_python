ponto = (3, 7)

# a) desempacotamento
x, y = ponto
print(f"x = {x}, y = {y}")

# b) tuplas não podem ser alteradas (descomente para ver o TypeError)
# ponto[0] = 10


# c) função que usa uma tupla
def distancia_origem(p):
    x, y = p
    return (x ** 2 + y ** 2) ** 0.5


print(f"Distância: {distancia_origem(ponto):.2f}")


# d) função que devolve duas coisas (na verdade, uma tupla)
def min_max(lista):
    return min(lista), max(lista)


menor, maior = min_max([5, 2, 9, 1])
print(f"Menor: {menor}, Maior: {maior}")
