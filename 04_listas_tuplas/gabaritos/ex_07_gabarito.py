alunos = [
    ("Ana", 8.0, 8.0),
    ("Bruno", 5.5, 6.0),
    ("Carla", 9.0, 10.0),
    ("Diego", 7.0, 6.0),
]

medias = []
for nome, n1, n2 in alunos:
    media = (n1 + n2) / 2
    medias.append((nome, media))
    situacao = "Aprovado" if media >= 7 else "Reprovado"
    print(f"{nome}: média {media} - {situacao}")

media_geral = sum(m for _, m in medias) / len(medias)
melhor_nome, melhor_media = max(medias, key=lambda item: item[1])

print(f"Média da turma: {media_geral:.2f}")
print(f"Melhor aluno: {melhor_nome} ({melhor_media})")
