def saudacao(nome):
    return f"Olá, {nome}!"


def quadrado(n):
    return n ** 2


def mostrar_linha():
    print("-" * 20)


print(saudacao("Ana"))
print(quadrado(7))

x = mostrar_linha()
print(x)  # None: função sem return devolve None
