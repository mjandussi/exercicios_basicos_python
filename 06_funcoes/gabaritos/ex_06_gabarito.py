contador = 0


# Forma 1: global (funciona, mas evite)
def incrementar_global():
    global contador
    contador += 1


# Forma 2 (melhor): recebe o valor e devolve o novo
def incrementar(valor):
    return valor + 1


incrementar_global()
print(contador)                 # 1
contador = incrementar(contador)
print(contador)                 # 2

produtos = [("caderno", 12.5), ("caneta", 3.0), ("mochila", 89.9), ("lápis", 1.5)]

print(sorted(produtos, key=lambda p: p[1]))
print(sorted(produtos, key=lambda p: p[1], reverse=True))
