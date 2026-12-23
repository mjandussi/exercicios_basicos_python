def soma_tudo(*numeros):
    return sum(numeros)


def mostrar_perfil(**dados):
    for chave, valor in dados.items():
        print(f"{chave}: {valor}")


print(soma_tudo(1, 2, 3))   # 6
print(soma_tudo())          # 0

mostrar_perfil(nome="Ana", idade=30, cidade="Recife")

lista = [10, 20, 30]
print(soma_tudo(*lista))    # 60
