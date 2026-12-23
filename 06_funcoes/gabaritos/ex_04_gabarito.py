def fatorial_laco(n):
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado


def fatorial_rec(n):
    if n <= 1:          # caso base
        return 1
    return n * fatorial_rec(n - 1)


for n in range(0, 11):
    assert fatorial_laco(n) == fatorial_rec(n)
    print(f"{n}! = {fatorial_laco(n)}")
