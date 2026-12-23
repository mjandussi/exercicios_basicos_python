import json
from pathlib import Path

caminho = Path(__file__).parent / "config.json"
config = {"usuario": "ana", "tema": "escuro", "idioma": "pt-BR"}

with open(caminho, "w", encoding="utf-8") as f:
    json.dump(config, f, indent=2, ensure_ascii=False)

with open(caminho, "r", encoding="utf-8") as f:
    lido = json.load(f)
print(lido["tema"])

lido["idioma"] = "en"
lido["versao"] = 2
with open(caminho, "w", encoding="utf-8") as f:
    json.dump(lido, f, indent=2, ensure_ascii=False)

with open(caminho, "r", encoding="utf-8") as f:
    print(json.load(f))
