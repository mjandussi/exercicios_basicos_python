from pathlib import Path

caminho = Path(__file__).parent / "nomes.txt"

with open(caminho, "w", encoding="utf-8") as f:
    f.write("Ana\n")
    f.write("Bruno\n")
    f.write("Carla\n")

with open(caminho, "r", encoding="utf-8") as f:
    print(f.read())

with open(caminho, "r", encoding="utf-8") as f:
    for linha in f:
        print(linha.strip().upper())
