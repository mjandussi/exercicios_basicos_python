def eh_primo(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


primos = [n for n in range(1, 51) if eh_primo(n)]
print(primos)
