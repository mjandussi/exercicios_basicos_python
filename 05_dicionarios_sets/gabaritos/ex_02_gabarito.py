precos = {"arroz": 25.5, "feijão": 8.9, "café": 18.0, "sal": 3.2}

for produto, preco in precos.items():
    print(f"{produto}: R$ {preco:.2f}")

print(f"Total: R$ {sum(precos.values()):.2f}")

mais_caro = max(precos, key=precos.get)
print(f"Mais caro: {mais_caro}")

acima_de_10 = {p: v for p, v in precos.items() if v > 10}
print(acima_de_10)
