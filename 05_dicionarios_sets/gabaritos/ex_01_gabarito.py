pessoa = {"nome": "Ana", "idade": 30, "cidade": "Curitiba"}

print(pessoa["nome"])

pessoa["idade"] = 31
pessoa["profissao"] = "Engenheira"

print(pessoa.get("telefone", "não informado"))

del pessoa["cidade"]
print(pessoa)
