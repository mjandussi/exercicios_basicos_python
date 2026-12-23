import csv
from pathlib import Path

caminho = Path(__file__).parent / "vendas.csv"

with open(caminho, "w", newline="", encoding="utf-8") as f:
    escritor = csv.writer(f)
    escritor.writerow(["produto", "quantidade", "preco"])
    escritor.writerow(["caderno", 3, 12.5])
    escritor.writerow(["caneta", 10, 3.0])
    escritor.writerow(["mochila", 1, 89.9])

total_geral = 0
with open(caminho, "r", newline="", encoding="utf-8") as f:
    for linha in csv.DictReader(f):
        total = int(linha["quantidade"]) * float(linha["preco"])
        total_geral += total
        print(f"{linha['produto']}: R$ {total:.2f}")

print(f"Total geral: R$ {total_geral:.2f}")
