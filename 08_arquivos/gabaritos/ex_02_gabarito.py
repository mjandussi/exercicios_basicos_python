from pathlib import Path

caminho = Path(__file__).parent / "log.txt"

with open(caminho, "w", encoding="utf-8") as f:
    f.write("inicio\n")

with open(caminho, "a", encoding="utf-8") as f:
    for i in range(1, 4):
        f.write(f"evento {i}\n")

with open(caminho, "r", encoding="utf-8") as f:
    linhas = f.readlines()

print(f"Linhas: {len(linhas)}")
print(f"Última: {linhas[-1].strip()}")
