def eh_palindromo(texto):
    limpo = "".join(c for c in texto.lower() if c.isalnum())
    return limpo == limpo[::-1]


print(eh_palindromo("arara"))                       # True
print(eh_palindromo("Ame o poema"))                 # True
print(eh_palindromo("Anotaram a data da maratona")) # True
print(eh_palindromo("python"))                      # False
