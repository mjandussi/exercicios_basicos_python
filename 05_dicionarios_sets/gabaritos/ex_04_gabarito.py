alunos = [
    {"nome": "Ana", "nota": 9.0},
    {"nome": "Bruno", "nota": 5.5},
    {"nome": "Carla", "nota": 7.5},
    {"nome": "Diego", "nota": 6.0},
]

for aluno in alunos:
    print(f"{aluno['nome']}: {aluno['nota']}")

media = sum(a["nota"] for a in alunos) / len(alunos)
print(f"Média: {media:.2f}")

aprovados = [a["nome"] for a in alunos if a["nota"] >= 7]
print(f"Aprovados: {aprovados}")

melhor = max(alunos, key=lambda a: a["nota"])
print(f"Maior nota: {melhor['nome']} ({melhor['nota']})")
