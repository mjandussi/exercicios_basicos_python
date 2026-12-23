lista_a = ["Ana", "Bruno", "Carla", "Ana", "Diego"]
lista_b = ["Carla", "Elisa", "Diego", "Fábio"]

a = set(lista_a)
b = set(lista_b)

print(sorted(a))        # sem repetidos
print(sorted(a & b))    # nas duas
print(sorted(a | b))    # todos
print(sorted(a - b))    # só na lista_a
