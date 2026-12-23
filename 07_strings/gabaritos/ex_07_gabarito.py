def senha_forte(senha):
    return (
        len(senha) >= 8
        and any(c.isupper() for c in senha)
        and any(c.islower() for c in senha)
        and any(c.isdigit() for c in senha)
    )


def cifra_cesar(texto, deslocamento):
    resultado = ""
    for c in texto:
        if "a" <= c <= "z":
            resultado += chr((ord(c) - ord("a") + deslocamento) % 26 + ord("a"))
        else:
            resultado += c
    return resultado


print(senha_forte("Python123"))   # True
print(senha_forte("python"))      # False
print(cifra_cesar("abc xyz", 3))  # def abc
print(cifra_cesar("def abc", -3)) # abc xyz
