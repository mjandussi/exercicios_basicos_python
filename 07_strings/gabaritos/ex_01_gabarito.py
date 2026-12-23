texto = "  python é Muito legal  "

limpo = texto.strip()
print(limpo)
print(limpo.upper())
print(limpo.lower())
print(limpo.title())
print(limpo.replace("legal", "divertido"))
print(len(limpo))
print(limpo.startswith("python"), limpo.endswith("legal"))
