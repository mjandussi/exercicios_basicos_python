a = float(input("Primeiro número: "))
b = float(input("Segundo número: "))
c = float(input("Terceiro número: "))

if a >= b and a >= c:
    maior = a
elif b >= a and b >= c:
    maior = b
else:
    maior = c

print(f"O maior é: {maior}")

# Forma curta, usando a função max():
# print(f"O maior é: {max(a, b, c)}")
