from pathlib import Path

caminho = Path(__file__).parent / "texto.txt"

with open(caminho, "w", encoding="utf-8") as f:
    f.write("o gato subiu no telhado\n")
    f.write("o rato fugiu do gato\n")
    f.write("o telhado ficou vazio\n")

with open(caminho, "r", encoding="utf-8") as f:
    conteudo = f.read()

palavras = conteudo.lower().split()
contagem = {}
for p in palavras:
    contagem[p] = contagem.get(p, 0) + 1

print(f"Linhas: {len(conteudo.splitlines())}")
print(f"Palavras: {len(palavras)}")
mais_comum = max(contagem, key=contagem.get)
print(f"Mais comum: '{mais_comum}' ({contagem[mais_comum]}x)")
