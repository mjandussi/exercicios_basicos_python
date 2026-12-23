votos = ["python", "java", "python", "go", "python", "java", "rust", "go"]

print(votos.count("python"))      # 3
print("java" in votos)            # True
print(votos.index("go"))          # 3
print(sorted(set(votos)))         # ['go', 'java', 'python', 'rust']
