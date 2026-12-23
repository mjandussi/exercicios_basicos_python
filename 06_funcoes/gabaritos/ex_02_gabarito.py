def calcular_preco_final(preco, desconto=0, imposto=10):
    com_desconto = preco * (1 - desconto / 100)
    final = com_desconto * (1 + imposto / 100)
    return round(final, 2)


print(calcular_preco_final(100))                         # 110.0
print(calcular_preco_final(100, desconto=20))            # 88.0
print(calcular_preco_final(100, imposto=0, desconto=50)) # 50.0
