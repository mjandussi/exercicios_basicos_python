itens = [("Caderno", 3, 12.5), ("Caneta", 10, 3.0), ("Mochila", 1, 89.9)]

print(f"{'Produto':<12}{'Qtd':>5}{'Preço':>10}")
for nome, qtd, preco in itens:
    print(f"{nome:<12}{qtd:>5}{preco:>10.2f}")

total = sum(qtd * preco for _, qtd, preco in itens)
print(f"Total: R$ {total:,.2f}")
