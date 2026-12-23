def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Divisão por zero")
        return None


print(dividir(10, 2))   # 5.0
print(dividir(1, 0))    # aviso + None
